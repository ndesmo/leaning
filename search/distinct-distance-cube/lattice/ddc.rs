// Exhaustive backtracker for PERFECT distinct-distance sets realised as m points of Z^d (l1 metric)
// inside a box [0,a1]x...x[0,ad] with a1+...+ad = n = C(m,2), corners 0 and (a1..ad) in the set.
//
// Why this is complete for the stated (d, box) case (see README in report):
//  * a cube set whose coordinates group into d thermometer chains is an l1 set in Z^d; translate so
//    each coordinate's minimum is 0, so all points lie in the box of spans a_i and n = sum a_i;
//  * in a perfect set the pair at distance n differs maximally in every coordinate, so after
//    reflecting coordinates it is {0, corner};
//  * the spans may be sorted (coordinate permutation);
//  * the other m-2 points have distinct coordinate sums s (= distance to 0), placed in increasing s;
//  * central reflection z -> corner - z swaps 0 and corner and maps s -> n - s; S and n - S are
//    disjoint, so we may assume min(S) + max(S) < n;
//  * necessary conditions used for pruning (all forced by "distances = exactly 1..n"):
//    distinct distances; parity count E*O = ceil(n/2); sum over unit thresholds of k(m-k) =
//    n(n+1)/2 (sum of all distances); coverage: missing distances that no remaining candidate can
//    realise with a fixed point must be realised by new-new pairs (<= C(r,2)).
//
// Usage: ddc m d boxes threads seconds tag [maxsol]
//   boxes = "all" or a list like "3x33,4x32" or "2x5x5x8x16" (spans in any order, sorted internally)
// Checkpoints: ckpt_<tag>.txt (one line per box: spans status watermark total nsol nodes secs).
use std::fs::{File, OpenOptions};
use std::io::{BufRead, BufReader, Write};
use std::sync::atomic::{AtomicBool, AtomicU64, AtomicUsize, Ordering};
use std::sync::{Arc, Mutex};
use std::time::Instant;

const MAXD: usize = 6;

struct Prob {
    m: usize,
    n: i32,
    d: usize,
    spans: Vec<i32>,
    coords: Vec<[i32; MAXD]>, // cells sorted by s
    s: Vec<i32>,
    full: u64,
    target_sum: i64,
    odd_target: i32,
    noprune: bool,
}

fn dist(p: &Prob, a: usize, b: usize) -> i32 {
    let (x, y) = (&p.coords[a], &p.coords[b]);
    let mut t = 0;
    for i in 0..p.d {
        t += (x[i] - y[i]).abs();
    }
    t
}

fn build(m: usize, spans: &[i32]) -> Prob {
    let d = spans.len();
    let n: i32 = spans.iter().sum();
    assert!(n <= 62 && d <= MAXD && spans.iter().all(|&a| a >= 1 && a < 64));
    let mut coords = Vec::new();
    let mut cur = [0i32; MAXD];
    loop {
        let s: i32 = cur[..d].iter().sum();
        if s >= 1 && s <= n - 1 && 2 * s != n {
            coords.push(cur);
        }
        let mut i = 0;
        while i < d {
            cur[i] += 1;
            if cur[i] <= spans[i] {
                break;
            }
            cur[i] = 0;
            i += 1;
        }
        if i == d {
            break;
        }
    }
    coords.sort_by_key(|c| (c[..d].iter().sum::<i32>(), *c));
    let s = coords.iter().map(|c| c[..d].iter().sum()).collect();
    let full = ((1u64 << (n + 1)) - 1) & !1;
    Prob {
        m,
        n,
        d,
        spans: spans.to_vec(),
        coords,
        s,
        full,
        target_sum: (n as i64) * (n as i64 + 1) / 2,
        odd_target: (n + 1) / 2,
        noprune: std::env::var("DDC_NOPRUNE").is_ok(),
    }
}

struct Ctx<'a> {
    p: &'a Prob,
    placed: Vec<usize>,
    nodes: u64,
    sols: Vec<Vec<usize>>,
    nsol: u64,
    maxsol: u64,
    stop: &'a AtomicBool,
    // scratch per level
    bufs: Vec<Vec<(u32, u64)>>,
    collect_depth: usize,
    collected: Vec<Vec<u32>>,
}

fn parity_ok(p: &Prob, e: i32, o: i32, r: i32) -> bool {
    if p.noprune {
        return true;
    }
    for x in 0..=r {
        if (e + x) * (o + r - x) == p.odd_target {
            return true;
        }
    }
    false
}

// deficit / sum-of-distances bound using candidate histograms
fn sum_bound_ok(p: &Prob, placed: &[usize], cands: &[(u32, u64)], r: i32) -> bool {
    if p.noprune {
        return true;
    }
    let m = p.m as i32;
    let mut lo_sum: i64 = 0;
    let mut hi_sum: i64 = 0;
    let f = |k: i32| -> i64 { (k * (m - k)) as i64 };
    for i in 0..p.d {
        let a = p.spans[i] as usize;
        let mut hp = [0i32; 64];
        let mut hc = [0i32; 64];
        for &q in placed {
            hp[p.coords[q][i] as usize] += 1;
        }
        for &(q, _) in cands {
            hc[p.coords[q as usize][i] as usize] += 1;
        }
        let total_c: i32 = cands.len() as i32;
        let mut cp = 1; // the origin
        let mut cc = 0;
        for t in 0..a {
            cp += hp[t];
            cc += hc[t];
            let kmin = cp + (r - (total_c - cc)).max(0);
            let kmax = cp + r.min(cc);
            if kmin > kmax {
                return false;
            }
            // concave f: min at endpoints, max at clamp(m/2)
            lo_sum += f(kmin).min(f(kmax));
            let mid = (m / 2).clamp(kmin, kmax);
            let mid2 = ((m + 1) / 2).clamp(kmin, kmax);
            hi_sum += f(mid).max(f(mid2));
        }
    }
    lo_sum <= p.target_sum && p.target_sum <= hi_sum
}

fn dfs(cx: &mut Ctx, k: usize, used: u64, e: i32, o: i32, limit: i32) {
    // cands for this level are in cx.bufs[k]
    let p = cx.p;
    let total_inner = p.m - 2;
    let r_after = (total_inner - k - 1) as i32;
    let ncand = cx.bufs[k].len();
    if k == cx.collect_depth {
        cx.collected.push(cx.placed.iter().map(|&x| x as u32).collect());
        return;
    }
    cx.nodes += 1;
    if cx.stop.load(Ordering::Relaxed) {
        return;
    }
    for j in 0..ncand {
        let (pq, mp) = cx.bufs[k][j];
        let pq = pq as usize;
        let sp = p.s[pq];
        if sp >= limit {
            break;
        }
        let (e2, o2) = if sp % 2 == 0 { (e + 1, o) } else { (e, o + 1) };
        let nu = used | mp;
        if r_after == 0 {
            if nu == p.full {
                cx.nsol += 1;
                if (cx.sols.len() as u64) < cx.maxsol {
                    let mut v = cx.placed.clone();
                    v.push(pq);
                    cx.sols.push(v);
                }
            }
            continue;
        }
        if !parity_ok(p, e2, o2, r_after) {
            continue;
        }
        let lim2 = if k == 0 { p.n - sp } else { limit };
        // build next candidate list
        let mut next = std::mem::take(&mut cx.bufs[k + 1]);
        next.clear();
        let mut union: u64 = 0;
        {
            let cur = &cx.bufs[k];
            for jj in (j + 1)..ncand {
                let (q, mq) = cur[jj];
                let qq = q as usize;
                if p.s[qq] >= lim2 {
                    break;
                }
                if mq & mp != 0 {
                    continue;
                }
                let dq = dist(p, pq, qq);
                let b = 1u64 << dq;
                if (nu | mq) & b != 0 {
                    continue;
                }
                let m2 = mq | b;
                union |= m2;
                next.push((q, m2));
            }
        }
        let ok = (next.len() as i32) >= r_after && {
            let missing = p.full & !nu;
            let unc = (missing & !union).count_ones() as i32;
            p.noprune || unc <= r_after * (r_after - 1) / 2
        };
        if ok {
            cx.placed.push(pq);
            let ok2 = sum_bound_ok(p, &cx.placed, &next, r_after);
            if ok2 {
                cx.bufs[k + 1] = next;
                dfs(cx, k + 1, nu, e2, o2, lim2);
                next = std::mem::take(&mut cx.bufs[k + 1]);
            }
            cx.placed.pop();
        }
        cx.bufs[k + 1] = next;
        if cx.stop.load(Ordering::Relaxed) {
            return;
        }
    }
}

fn level0(p: &Prob) -> Vec<(u32, u64)> {
    let mut v = Vec::new();
    for q in 0..p.coords.len() {
        let s = p.s[q];
        v.push((q as u32, (1u64 << s) | (1u64 << (p.n - s))));
    }
    v
}

fn parse_boxes(spec: &str, m: usize, d: usize) -> Vec<Vec<i32>> {
    let n = (m * (m - 1) / 2) as i32;
    if spec == "all" {
        let mut out = Vec::new();
        fn rec(d: usize, rem: i32, minv: i32, cur: &mut Vec<i32>, out: &mut Vec<Vec<i32>>) {
            if d == 1 {
                if rem >= minv {
                    cur.push(rem);
                    out.push(cur.clone());
                    cur.pop();
                }
                return;
            }
            let mut v = minv;
            while v * (d as i32) <= rem {
                cur.push(v);
                rec(d - 1, rem - v, v, cur, out);
                cur.pop();
                v += 1;
            }
        }
        rec(d, n, 1, &mut Vec::new(), &mut out);
        out
    } else {
        spec.split(',')
            .map(|b| {
                let mut v: Vec<i32> = b.split('x').map(|t| t.parse().unwrap()).collect();
                v.sort();
                assert_eq!(v.len(), d, "box dimension mismatch");
                assert_eq!(v.iter().sum::<i32>(), n, "box spans must sum to C(m,2)");
                v
            })
            .collect()
    }
}

fn box_name(b: &[i32]) -> String {
    b.iter().map(|x| x.to_string()).collect::<Vec<_>>().join("x")
}

// rebuild the DFS state for a prefix of placed inner points (in increasing s order)
fn rebuild(p: &Prob, l0: &[(u32, u64)], pre: &[u32]) -> (Vec<(u32, u64)>, u64, i32, i32, i32) {
    let pre: Vec<usize> = pre.iter().map(|&x| x as usize).collect();
    let mut used: u64 = 1u64 << p.n;
    for (i, &a) in pre.iter().enumerate() {
        used |= (1u64 << p.s[a]) | (1u64 << (p.n - p.s[a]));
        for &b in &pre[..i] {
            used |= 1u64 << dist(p, a, b);
        }
    }
    let mut e = 1 + (p.n % 2 == 0) as i32;
    let mut o = (p.n % 2) as i32;
    for &a in &pre {
        if p.s[a] % 2 == 0 {
            e += 1
        } else {
            o += 1
        }
    }
    let lim = p.n - p.s[pre[0]];
    let slast = p.s[*pre.last().unwrap()];
    let mut c = Vec::new();
    'q: for &(q, m0) in l0 {
        let qq = q as usize;
        if p.s[qq] <= slast || p.s[qq] >= lim {
            continue;
        }
        let mut mq = m0;
        if mq & used != 0 {
            continue;
        }
        for &a in &pre {
            let b = 1u64 << dist(p, a, qq);
            if (used | mq) & b != 0 {
                continue 'q;
            }
            mq |= b;
        }
        c.push((q, mq));
    }
    (c, used, e, o, lim)
}

#[repr(C)]
struct Ppts {
    version: u32,
    control: u32,
    state: u32,
}
#[link(name = "kernel32")]
extern "system" {
    fn GetCurrentProcess() -> isize;
    fn SetProcessInformation(h: isize, class: i32, info: *const Ppts, size: u32) -> i32;
}

// Windows 11 EcoQoS throttles windowless background processes to ~1-2% CPU after ~3 s;
// opt out (ProcessPowerThrottling = 4; EXECUTION_SPEED | IGNORE_TIMER_RESOLUTION, state 0).
fn no_power_throttling() {
    unsafe {
        let s = Ppts { version: 1, control: 1 | 4, state: 0 };
        SetProcessInformation(GetCurrentProcess(), 4, &s, 12);
    }
}

fn main() {
    no_power_throttling();
    let args: Vec<String> = std::env::args().collect();
    let m: usize = args[1].parse().unwrap();
    let d: usize = args[2].parse().unwrap();
    let boxes = parse_boxes(&args[3], m, d);
    let threads: usize = args[4].parse().unwrap();
    let secs: f64 = args[5].parse().unwrap();
    let tag = &args[6];
    let maxsol: u64 = if args.len() > 7 { args[7].parse().unwrap() } else { 20 };
    let split: usize = std::env::var("DDC_SPLIT").ok().map(|v| v.parse().unwrap()).unwrap_or(3).min(m - 3);
    let ckpt_path = format!("ckpt_{}.txt", tag);
    let sol_path = format!("sols_{}.txt", tag);
    // checkpoint: last line per box wins: box status watermark ntask nsol nodes secs split=K
    let mut prev: std::collections::HashMap<String, (String, usize, u64, u64, f64, usize)> = Default::default();
    if let Ok(f) = File::open(&ckpt_path) {
        for line in BufReader::new(f).lines().flatten() {
            let w: Vec<&str> = line.split_whitespace().collect();
            if w.len() >= 8 {
                prev.insert(
                    w[0].to_string(),
                    (
                        w[1].to_string(),
                        w[2].parse().unwrap(),
                        w[4].parse().unwrap(),
                        w[5].parse().unwrap(),
                        w[6].parse().unwrap(),
                        w[7].trim_start_matches("split=").parse().unwrap(),
                    ),
                );
            }
        }
    }
    let stop = Arc::new(AtomicBool::new(false));
    {
        let stop = stop.clone();
        std::thread::spawn(move || {
            std::thread::sleep(std::time::Duration::from_secs_f64(secs));
            stop.store(true, Ordering::Relaxed);
        });
    }
    let never = AtomicBool::new(false);
    for b in boxes {
        let name = box_name(&b);
        let (mut wm, mut nsol0, mut nodes0, mut secs0) = (0usize, 0u64, 0u64, 0f64);
        let mut split_b = split;
        if let Some((st, w, ns, nd, sc, sp)) = prev.get(&name) {
            if st == "DONE" {
                println!("{} already DONE (nsol {})", name, ns);
                continue;
            }
            wm = *w;
            nsol0 = *ns;
            nodes0 = *nd;
            secs0 = *sc;
            split_b = *sp; // resume with the same deterministic task list
        }
        if stop.load(Ordering::Relaxed) {
            break;
        }
        let bstart = Instant::now();
        let p = Arc::new(build(m, &b));
        let l0 = Arc::new(level0(&p));
        // prefixes of length split_b, generated by the same DFS with all prunes (deterministic order)
        let tasks = {
            let mut cx = Ctx {
                p: &p,
                placed: vec![],
                nodes: 0,
                sols: vec![],
                nsol: 0,
                maxsol: 1000,
                stop: &never,
                bufs: vec![Vec::new(); p.m + 1],
                collect_depth: split_b,
                collected: vec![],
            };
            cx.bufs[0] = l0.to_vec();
            // first point: s < n/2 (limit = ceil(n/2)); afterwards limit = n - s1
            dfs(&mut cx, 0, 1u64 << p.n, 1 + (p.n % 2 == 0) as i32, p.n % 2, (p.n + 1) / 2);
            assert!(cx.nsol == 0);
            nodes0 += if wm == 0 { cx.nodes } else { 0 };
            cx.collected
        };
        let ntask = tasks.len();
        let tasks = Arc::new(tasks);
        let next = Arc::new(AtomicUsize::new(wm));
        let done = Arc::new(Mutex::new((vec![false; ntask], wm)));
        let nodes = Arc::new(AtomicU64::new(0));
        let nsol = Arc::new(AtomicU64::new(0));
        let sols = Arc::new(Mutex::new(Vec::<Vec<usize>>::new()));
        let mut hs = Vec::new();
        for _ in 0..threads {
            let (p, l0, tasks, next, done, nodes, nsol, sols, stop) = (
                p.clone(),
                l0.clone(),
                tasks.clone(),
                next.clone(),
                done.clone(),
                nodes.clone(),
                nsol.clone(),
                sols.clone(),
                stop.clone(),
            );
            hs.push(std::thread::Builder::new().stack_size(1 << 20).spawn(move || { let mut bufs: Vec<Vec<(u32, u64)>> = vec![Vec::with_capacity(8192); p.m + 1]; loop {
                if stop.load(Ordering::Relaxed) {
                    break;
                }
                let t = next.fetch_add(1, Ordering::Relaxed);
                if t >= tasks.len() {
                    break;
                }
                let pre = &tasks[t];
                let (c, used, e, o, lim) = rebuild(&p, &l0, pre);
                let mut cx = Ctx {
                    p: &p,
                    placed: pre.iter().map(|&x| x as usize).collect(),
                    nodes: 0,
                    sols: vec![],
                    nsol: 0,
                    maxsol: 1000,
                    stop: &stop,
                    bufs: std::mem::take(&mut bufs),
                    collect_depth: usize::MAX,
                    collected: vec![],
                };
                let k = pre.len();
                cx.bufs[k] = c;
                dfs(&mut cx, k, used, e, o, lim);
                bufs = std::mem::take(&mut cx.bufs);
                if stop.load(Ordering::Relaxed) {
                    break; // task possibly incomplete; not marked done
                }
                nodes.fetch_add(cx.nodes, Ordering::Relaxed);
                nsol.fetch_add(cx.nsol, Ordering::Relaxed);
                if !cx.sols.is_empty() {
                    sols.lock().unwrap().extend(cx.sols.drain(..));
                }
                let mut g = done.lock().unwrap();
                g.0[t] = true;
                while g.1 < g.0.len() && g.0[g.1] {
                    g.1 += 1;
                }
            }}).unwrap());
        }
        for h in hs {
            h.join().unwrap();
        }
        let g = done.lock().unwrap();
        let finished = g.1 == ntask;
        // solutions found in tasks above the watermark would be re-found on resume: count only
        // when finished; partial runs report solutions found so far separately in sols file.
        let el = bstart.elapsed().as_secs_f64();
        let ns = nsol.load(Ordering::Relaxed) + nsol0;
        let nd = nodes.load(Ordering::Relaxed) + nodes0;
        let status = if finished { "DONE" } else { "PARTIAL" };
        let line = format!("{} {} {} {} {} {} {:.1} split={}", name, status, g.1, ntask, ns, nd, el + secs0, split_b);
        println!("{}", line);
        let mut f = OpenOptions::new().create(true).append(true).open(&ckpt_path).unwrap();
        writeln!(f, "{}", line).unwrap();
        let sl = sols.lock().unwrap();
        if !sl.is_empty() {
            let mut f = OpenOptions::new().create(true).append(true).open(&sol_path).unwrap();
            for (i, sol) in sl.iter().enumerate() {
                if i as u64 >= maxsol {
                    break;
                }
                let mut pts: Vec<String> = Vec::new();
                pts.push(format!("({})", vec!["0"; d].join(",")));
                pts.push(format!("({})", b.iter().map(|x| x.to_string()).collect::<Vec<_>>().join(",")));
                for &q in sol {
                    pts.push(format!(
                        "({})",
                        p.coords[q][..d].iter().map(|x| x.to_string()).collect::<Vec<_>>().join(",")
                    ));
                }
                writeln!(f, "{} {}", name, pts.join(" ")).unwrap();
            }
        }
        if stop.load(Ordering::Relaxed) {
            break;
        }
    }
}
