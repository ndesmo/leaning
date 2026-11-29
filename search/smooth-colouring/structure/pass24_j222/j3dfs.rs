#![allow(non_snake_case)]
// j3dfs.rs -- direct DFS for (J_alpha) with ALL THREE levels general, pass24.
// Derived from ../pass22_jdfs/jdfs.rs (task split, MRV domains, checkpoint format reused);
// the fibre C/D rule of jdfs is replaced by the brick-packing rule, which needs no fibre
// structure and so is valid for every alpha (in particular alpha = (2,2,2)).
//
// Problem (pass20_descent L1, pass24 README sec. 1): G = Z_P x Z_Q x Z_R, P = p^ea, Q = q^eb,
// R = r^ec, brick B = [0,P/p) x [0,Q/q) x [0,R/r) (the standard complement B^flat).
//   (J_alpha)  <=>  A = psi({1..n}) satisfies A (+) B = G  (A + B tiles G, sums distinct).
// Unknown: psi(l) in G for every prime l <= n (l > n/2 eliminated unless --alllarge).
// Constraint used during search (necessary): the bricks psi(m) + B, m in T, are pairwise
// disjoint (this implies injectivity).  Extra necessary prune: every uncovered cell lies in some
// brick g + B that fits entirely in the uncovered cells (else it can never be covered).
// At a leaf the large primes (one brick each, free) must exactly tile the uncovered cells: an
// exact-cover DFS decides this (completion), so SAT = genuine (J_alpha) solution.
//
// G is cyclic Z_N via CRT (i <-> (i mod P, i mod Q, i mod R)); a translate is a rotation.
// Build: rustc -O -C target-cpu=native j3dfs.rs -o j3dfs.exe
// Run:   j3dfs.exe N P EA Q EB R EC [--split 0|1|2] [--threads T] [--ckpt FILE] [--witdir DIR]
//        [--alllarge] [--count] [--first] [--tlimit SEC] [--only i,j,..] [--range A B] [--nocovprune]
// Checkpoint line: "task <id> <g2> <g3> done SAT|UNSAT|COUNT c nodes .. time .. weight .."; TIMEOUT
// lines say "notdone" and are retried on resume.  Witness header "n p ea q eb r ec".
use std::collections::HashSet;
use std::io::{BufRead, Write};
use std::sync::atomic::{AtomicBool, AtomicUsize, Ordering};
use std::sync::{Arc, Mutex};
use std::time::Instant;

fn gcd(a: usize, b: usize) -> usize { if b == 0 { a } else { gcd(b, a % b) } }
fn primes_upto(n: usize) -> Vec<usize> { (2..=n).filter(|&q| (2..q).take_while(|r| r * r <= q).all(|r| q % r != 0)).collect() }
fn units(m: usize) -> Vec<usize> { if m > 1 { (1..m).filter(|&u| gcd(u, m) == 1).collect() } else { vec![0] } }

fn coord_orbits(m: usize, us: &[usize]) -> Vec<(usize, usize)> {
    let mut seen = vec![false; m]; let mut reps = vec![];
    for g in 0..m {
        if seen[g] { continue; }
        let orb: HashSet<usize> = us.iter().map(|&u| (u * g) % m).collect();
        for &o in &orb { seen[o] = true; }
        reps.push((g, orb.len()));
    }
    reps
}
fn product3(per: &[Vec<(usize, usize)>]) -> Vec<([usize; 3], usize)> {
    let mut v = vec![];
    for a in &per[0] { for b in &per[1] { for c in &per[2] { v.push(([a.0, b.0, c.0], a.1 * b.1 * c.1)); } } }
    v
}
// identical to jdfs.rs make_tasks (so ids agree with jdfs/jsat when ec = 1)
fn make_tasks(m: [usize; 3], split: usize) -> Vec<(Vec<[usize; 3]>, usize)> {
    if split == 0 { return vec![(vec![], 1)]; }
    let per: Vec<_> = (0..3).map(|c| coord_orbits(m[c], &units(m[c]))).collect();
    let mut tasks = vec![];
    for (g2, w2) in product3(&per) {
        if split == 1 { tasks.push((vec![g2], w2)); continue; }
        let per2: Vec<_> = (0..3).map(|c| {
            let us: Vec<usize> = units(m[c]).into_iter().filter(|&u| (u * g2[c]) % m[c] == g2[c]).collect();
            coord_orbits(m[c], &us)
        }).collect();
        for (g3, w3) in product3(&per2) { tasks.push((vec![g2, g3], w2 * w3)); }
    }
    tasks
}

struct Prob {
    n: usize, p: usize, ea: usize, q: usize, eb: usize, r: usize, ec: usize,
    m3: [usize; 3], ng: usize, w: usize,
    idx: Vec<u32>,
    boff: Vec<usize>,          // cyclic offsets of the brick cells
    axis: [Vec<usize>; 3],     // cyclic offsets of the 1-D factors of the brick
    vars: Vec<usize>, large: Vec<usize>,
    elems: Vec<(usize, Vec<(usize, usize)>)>,
    by_var: Vec<Vec<usize>>,
    covprune: bool,
    genuine: bool,
    genmask: usize,
}
impl Prob {
    fn new(n: usize, p: usize, ea: usize, q: usize, eb: usize, r: usize, ec: usize, alllarge: bool, covprune: bool, genuine: bool, genmask: usize) -> Prob {
        let m3 = [p.pow(ea as u32), q.pow(eb as u32), r.pow(ec as u32)];
        assert_eq!(n, p * q * r);
        let ng = m3[0] * m3[1] * m3[2]; let w = (ng + 63) / 64;
        let mut idx = vec![0u32; ng];
        for i in 0..ng { idx[((i % m3[0]) * m3[1] + i % m3[1]) * m3[2] + i % m3[2]] = i as u32; }
        let of = |g: [usize; 3]| idx[(g[0] * m3[1] + g[1]) * m3[2] + g[2]] as usize;
        let side = [m3[0] / p, m3[1] / q, m3[2] / r];
        let mut boff = vec![];
        for a in 0..side[0] { for b in 0..side[1] { for c in 0..side[2] { boff.push(of([a, b, c])); } } }
        assert_eq!(boff.len() * n, ng);
        let axis = [(0..side[0]).map(|t| of([t, 0, 0])).collect(), (0..side[1]).map(|t| of([0, t, 0])).collect(),
                    (0..side[2]).map(|t| of([0, 0, t])).collect()];
        let pr = primes_upto(n);
        let large: Vec<usize> = if alllarge { vec![] } else { pr.iter().cloned().filter(|&l| 2 * l > n).collect() };
        let vars: Vec<usize> = pr.iter().cloned().filter(|l| !large.contains(l)).collect();
        let mut elems = vec![]; let mut by_var = vec![vec![]; vars.len()];
        for m in 2..=n {
            let mut x = m; let mut f = vec![];
            for (vi, &l) in vars.iter().enumerate() {
                let mut e = 0; while x % l == 0 { x /= l; e += 1; }
                if e > 0 { f.push((vi, e)); }
            }
            if x != 1 { continue; }
            let id = elems.len();
            for &(vi, _) in &f { by_var[vi].push(id); }
            elems.push((m, f));
        }
        Prob { n, p, ea, q, eb, r, ec, m3, ng, w, idx, boff, axis, vars, large, elems, by_var, covprune, genuine, genmask }
    }
    fn of(&self, g: [usize; 3]) -> usize { self.idx[(g[0] * self.m3[1] + g[1]) * self.m3[2] + g[2]] as usize }
    fn co(&self, i: usize) -> [usize; 3] { [i % self.m3[0], i % self.m3[1], i % self.m3[2]] }
}

fn getb(v: &[u64], i: usize) -> bool { v[i >> 6] >> (i & 63) & 1 == 1 }
// dbl := src||src (bits i and i+N)
fn build_dbl(src: &[u64], ng: usize, dbl: &mut [u64]) {
    for wd in dbl.iter_mut() { *wd = 0; }
    let w = src.len();
    dbl[..w].copy_from_slice(src);
    let sh = ng & 63; let base = ng >> 6;
    for wd in 0..w {
        let x = src[wd];
        if sh == 0 { dbl[base + wd] |= x; } else { dbl[base + wd] |= x << sh; dbl[base + wd + 1] |= x >> (64 - sh); }
    }
}
// dst |= rot(src, s), rot(src,s)[x] = src[(x+s) mod N], given dbl = build_dbl(src)
fn or_rot(dbl: &[u64], dst: &mut [u64], s: usize) {
    let w = dst.len();
    let sh = s & 63; let base = s >> 6;
    if sh == 0 { for wd in 0..w { dst[wd] |= dbl[base + wd]; } }
    else { for wd in 0..w { dst[wd] |= (dbl[base + wd] >> sh) | (dbl[base + wd + 1] << (64 - sh)); } }
}

struct St<'a> {
    pb: &'a Prob,
    cov: Vec<u64>,
    val: Vec<usize>, unas: Vec<u8>, pt: Vec<usize>,
    nodes: u64,
    allowed2: Vec<u64>, doms: Vec<Vec<u64>>, dtmp: Vec<u64>,
    s1: Vec<u64>, s2: Vec<u64>, dbl: Vec<u64>,
    count: u128, count_mode: bool,
    sol: Option<(Vec<usize>, Vec<usize>)>,
    deadline: Option<Instant>, timed_out: bool,
    lastmask: u64,
}
impl<'a> St<'a> {
    fn new(pb: &'a Prob, count_mode: bool) -> St<'a> {
        let unas = pb.elems.iter().map(|e| e.1.len() as u8).collect();
        let w = pb.w;
        let lastmask: u64 = if pb.ng % 64 == 0 { !0 } else { (1u64 << (pb.ng % 64)) - 1 };
        let mut st = St { pb, cov: vec![0; w], val: vec![usize::MAX; pb.vars.len()], unas, pt: vec![0; pb.elems.len()], nodes: 0,
            allowed2: vec![0; (2 * pb.ng + 63) / 64 + 2], doms: vec![vec![0; w]; pb.vars.len() + 1], dtmp: vec![0; w],
            s1: vec![0; w], s2: vec![0; w], dbl: vec![0; (2 * pb.ng + 63) / 64 + 2],
            count: 0, count_mode, sol: None, deadline: None, timed_out: false, lastmask };
        assert!(st.add_pt(0));
        st
    }
    fn add_pt(&mut self, g: usize) -> bool {
        let ng = self.pb.ng;
        for &b in &self.pb.boff { let c = (g + b) % ng; if getb(&self.cov, c) { return false; } }
        for &b in &self.pb.boff { let c = (g + b) % ng; self.cov[c >> 6] |= 1 << (c & 63); }
        true
    }
    fn rem_pt(&mut self, g: usize) {
        let ng = self.pb.ng;
        for &b in &self.pb.boff { let c = (g + b) % ng; self.cov[c >> 6] &= !(1 << (c & 63)); }
    }
    fn elem_value(&self, e: usize) -> usize {
        let ng = self.pb.ng; let mut s = 0usize;
        for &(vi, ex) in &self.pb.elems[e].1 { s = (s + ex * self.val[vi]) % ng; }
        s
    }
    fn assign(&mut self, vi: usize, v: usize, placed: &mut Vec<usize>) -> bool {
        self.val[vi] = v; placed.clear(); let mut ok = true;
        for k in 0..self.pb.by_var[vi].len() {
            let e = self.pb.by_var[vi][k];
            self.unas[e] -= 1;
            if ok && self.unas[e] == 0 {
                let g = self.elem_value(e);
                if self.add_pt(g) { self.pt[e] = g; placed.push(e); } else { ok = false; }
            }
        }
        if !ok { self.unassign(vi, placed); }
        ok
    }
    fn unassign(&mut self, vi: usize, placed: &Vec<usize>) {
        for &e in placed.iter().rev() { let g = self.pt[e]; self.rem_pt(g); }
        for k in 0..self.pb.by_var[vi].len() { let e = self.pb.by_var[vi][k]; self.unas[e] += 1; }
        self.val[vi] = usize::MAX;
    }
    // s1 := Allowed = { g : (g + B) avoids cov }; returns false if coverability prune fails
    fn compute_allowed(&mut self) -> bool {
        let pb = self.pb; let ng = pb.ng; let w = pb.w;
        // D = cov - B, separably over the three axes
        let mut cur = self.cov.clone();
        for ax in 0..3 {
            for wd in self.s2.iter_mut() { *wd = 0; }
            build_dbl(&cur, ng, &mut self.dbl);
            for &t in &pb.axis[ax] { or_rot(&self.dbl, &mut self.s2, t); }
            cur.copy_from_slice(&self.s2);
        }
        for wd in 0..w { self.s1[wd] = !cur[wd]; }
        self.s1[w - 1] &= self.lastmask;
        if pb.covprune {
            // C = Allowed + B; need every uncovered cell in C
            let mut c = self.s1.clone();
            for ax in 0..3 {
                for wd in self.s2.iter_mut() { *wd = 0; }
                build_dbl(&c, ng, &mut self.dbl);
                for &t in &pb.axis[ax] { or_rot(&self.dbl, &mut self.s2, (ng - t) % ng); }
                c.copy_from_slice(&self.s2);
            }
            for wd in 0..w {
                let mut hole = !self.cov[wd]; if wd == w - 1 { hole &= self.lastmask; }
                if hole & !c[wd] != 0 { return false; }
            }
        }
        // doubled copy for and_shift
        build_dbl(&self.s1, ng, &mut self.allowed2);
        true
    }
    fn and_shift(a2: &[u64], dst: &mut [u64], s: usize) {
        let sh = s & 63; let base = s >> 6;
        if sh == 0 { for wd in 0..dst.len() { dst[wd] &= a2[base + wd]; } }
        else { for wd in 0..dst.len() { dst[wd] &= (a2[base + wd] >> sh) | (a2[base + wd + 1] << (64 - sh)); } }
    }
    // --genuine (= --genmask 7): psi is not a lift; --genmask K: only coordinates c with bit c of K
    // are required to be non-lift.  psi is not a lift from a lower level, i.e. for every coordinate c some prime value
    // is nonzero mod p_c (a lift from alpha - e_c has every psi(l)_c in p_c Z)
    fn is_genuine(&self, corners: &[usize]) -> bool {
        let pb = self.pb; let pr = [pb.p, pb.q, pb.r];
        (0..3).all(|c| (pb.genmask >> c) & 1 == 0 || pb.m3[c] == 1 || pb.m3[c] == pr[c] ||
            self.val.iter().chain(corners.iter()).any(|&g| (pb.co(g)[c]) % pr[c] != 0))
    }
    // exact cover of the uncovered cells by bricks (large primes); returns corners
    fn complete(&mut self, out: &mut Vec<usize>) -> bool {
        let pb = self.pb; let ng = pb.ng;
        let mut first = usize::MAX;
        for wd in 0..pb.w { let mut h = !self.cov[wd]; if wd == pb.w - 1 { h &= self.lastmask; } if h != 0 { first = wd * 64 + h.trailing_zeros() as usize; break; } }
        if first == usize::MAX { return !pb.genuine || self.is_genuine(out); }
        for k in 0..pb.boff.len() {
            let g = (first + ng - pb.boff[k]) % ng;
            if self.add_pt(g) {
                out.push(g);
                if self.complete(out) { self.rem_pt(g); return true; }
                out.pop(); self.rem_pt(g);
            }
        }
        false
    }
    fn dfs(&mut self, depth: usize) {
        self.nodes += 1;
        if self.nodes & 255 == 0 { if let Some(dl) = self.deadline { if Instant::now() > dl { self.timed_out = true; } } }
        if self.timed_out || (self.sol.is_some() && !self.count_mode) { return; }
        let pb = self.pb; let nv = pb.vars.len(); let w = pb.w;
        if self.val.iter().all(|&v| v != usize::MAX) {
            let mut corners = vec![];
            if self.complete(&mut corners) {
                if corners.len() != pb.large.len() { panic!("completion size mismatch"); }
                // completion consumed nothing (rem_pt undone inside complete)
                if self.count_mode { self.count += 1; } else { self.sol = Some((self.val.clone(), corners)); }
            }
            return;
        }
        if !self.compute_allowed() { return; }
        let mut best = usize::MAX; let mut bestc = u32::MAX;
        let mut cand = std::mem::take(&mut self.doms[depth]);
        let mut tmp = std::mem::take(&mut self.dtmp);
        for vi in 0..nv {
            if self.val[vi] != usize::MAX { continue; }
            for wd in 0..w { tmp[wd] = !0; }
            tmp[w - 1] &= self.lastmask;
            for &e in &pb.by_var[vi] {
                if self.unas[e] != 1 { continue; }
                let mut s = 0usize; let mut single = false;
                for &(vj, ex) in &pb.elems[e].1 { if vj == vi { single = ex == 1; } else { s = (s + ex * self.val[vj]) % pb.ng; } }
                if !single { continue; }
                St::and_shift(&self.allowed2, &mut tmp, s);
            }
            let c: u32 = tmp.iter().map(|x| x.count_ones()).sum();
            if c < bestc { bestc = c; best = vi; cand.copy_from_slice(&tmp); if c == 0 { break; } }
        }
        self.dtmp = tmp;
        if bestc > 0 {
            let mut placed = Vec::with_capacity(32);
            for wd in 0..w {
                let mut bits = cand[wd];
                while bits != 0 {
                    let b = bits.trailing_zeros() as usize; bits &= bits - 1;
                    let v = wd * 64 + b;
                    if self.assign(best, v, &mut placed) {
                        self.dfs(depth + 1);
                        self.unassign(best, &placed);
                        if self.timed_out || (self.sol.is_some() && !self.count_mode) { self.doms[depth] = cand; return; }
                    }
                }
            }
        }
        self.doms[depth] = cand;
    }
}

fn main() {
    let a: Vec<String> = std::env::args().collect();
    let num = |i: usize| a[i].parse::<usize>().unwrap();
    let (n, p, ea, q, eb, r, ec) = (num(1), num(2), num(3), num(4), num(5), num(6), num(7));
    let fl = &a[8..];
    let opt = |name: &str| fl.iter().position(|x| x == name).map(|i| fl[i + 1].clone());
    let has = |name: &str| fl.iter().any(|x| x == name);
    let split: usize = opt("--split").map(|s| s.parse().unwrap()).unwrap_or(2);
    let threads: usize = opt("--threads").map(|s| s.parse().unwrap()).unwrap_or(1);
    let tlimit: f64 = opt("--tlimit").map(|s| s.parse().unwrap()).unwrap_or(0.0);
    let alllarge = has("--alllarge"); let count = has("--count"); let first = has("--first");
    let ckpt = opt("--ckpt"); let witdir = opt("--witdir").unwrap_or(".".to_string());
    let pb = Arc::new(Prob::new(n, p, ea, q, eb, r, ec, alllarge, !has("--nocovprune"), has("--genuine") || opt("--genmask").is_some(), opt("--genmask").map(|s| s.parse().unwrap()).unwrap_or(7)));
    let tasks = make_tasks(pb.m3, split);
    let tw: usize = tasks.iter().map(|t| t.1).sum();
    let mut done: HashSet<usize> = HashSet::new();
    if let Some(c) = &ckpt {
        if let Ok(fh) = std::fs::File::open(c) {
            for line in std::io::BufReader::new(fh).lines() {
                let line = line.unwrap(); let t: Vec<&str> = line.split_whitespace().collect();
                if t.len() > 2 && t[0] == "task" && line.contains(" done ") { done.insert(t[1].parse().unwrap()); }
            }
        }
    }
    let mut todo: Vec<usize> = (0..tasks.len()).filter(|i| !done.contains(i)).collect();
    if let Some(o) = opt("--only") { let keep: HashSet<usize> = o.split(',').map(|x| x.parse().unwrap()).collect(); todo.retain(|i| keep.contains(i)); }
    if let Some(i) = fl.iter().position(|x| x == "--range") { let (lo, hi): (usize, usize) = (fl[i + 1].parse().unwrap(), fl[i + 2].parse().unwrap()); todo.retain(|&t| t >= lo && t < hi); }
    println!("j3dfs n={} (p,ea,q,eb,r,ec)=({},{},{},{},{},{}) N={} brick={} vars={} elems={} large={} alllarge={} covprune={} split={} tasks={} weightsum={} done={} todo={}",
        n, p, ea, q, eb, r, ec, pb.ng, pb.boff.len(), pb.vars.len(), pb.elems.len() + 1, pb.large.len(), alllarge, pb.covprune, split, tasks.len(), tw, done.len(), todo.len());
    let todo = Arc::new(todo); let tasks = Arc::new(tasks);
    let next = Arc::new(AtomicUsize::new(0)); let stop = Arc::new(AtomicBool::new(false));
    let out = Arc::new(Mutex::new((ckpt.map(|c| std::fs::OpenOptions::new().create(true).append(true).open(c).unwrap()), 0u128, 0usize, 0usize, 0usize)));
    let t0 = Instant::now();
    let mut hs = vec![];
    for _ in 0..threads {
        let (pb, todo, tasks, next, stop, out, witdir) = (pb.clone(), todo.clone(), tasks.clone(), next.clone(), stop.clone(), out.clone(), witdir.clone());
        hs.push(std::thread::spawn(move || {
            loop {
                if stop.load(Ordering::Relaxed) { break; }
                let k = next.fetch_add(1, Ordering::Relaxed); if k >= todo.len() { break; }
                let tid = todo[k]; let (vals, wt) = &tasks[tid];
                let ts = Instant::now();
                let mut st = St::new(&pb, count);
                if tlimit > 0.0 { st.deadline = Some(ts + std::time::Duration::from_secs_f64(tlimit)); }
                let mut ok = true; let mut pl = vec![];
                for (j, g) in vals.iter().enumerate() {
                    let prime = [2usize, 3][j];
                    let vi = pb.vars.iter().position(|&l| l == prime).expect("fixed prime not a search prime");
                    if !st.assign(vi, pb.of(*g), &mut pl) { ok = false; break; }
                }
                if ok { st.dfs(0); }
                let dt = ts.elapsed().as_secs_f64();
                let res = if st.timed_out { "TIMEOUT".to_string() } else if count { format!("COUNT {}", st.count) } else if st.sol.is_some() { "SAT".to_string() } else { "UNSAT".to_string() };
                let mut witp = String::new();
                if let Some((sol, corners)) = &st.sol {
                    let mut full: Vec<(usize, [usize; 3])> = vec![];
                    for (vi, &l) in pb.vars.iter().enumerate() { full.push((l, pb.co(sol[vi]))); }
                    for (j, &l) in pb.large.iter().enumerate() { full.push((l, pb.co(corners[j]))); }
                    full.sort();
                    witp = format!("{}/wit_task_{}.txt", witdir, tid);
                    let mut fh = std::fs::File::create(&witp).unwrap();
                    writeln!(fh, "{} {} {} {} {} {} {}", pb.n, pb.p, pb.ea, pb.q, pb.eb, pb.r, pb.ec).unwrap();
                    let s: Vec<String> = full.iter().map(|(l, g)| format!("{}={},{},{}", l, g[0], g[1], g[2])).collect();
                    writeln!(fh, "{}", s.join(" ")).unwrap();
                    if first { stop.store(true, Ordering::Relaxed); }
                }
                let vs: Vec<String> = vals.iter().map(|g| format!("{},{},{}", g[0], g[1], g[2])).collect();
                let line = format!("task {} {} {} {} nodes {} time {:.3} weight {} {}", tid, vs.join(" "), if st.timed_out { "notdone" } else { "done" }, res, st.nodes, dt, wt, witp);
                let mut o = out.lock().unwrap();
                if let Some(fh) = o.0.as_mut() { writeln!(fh, "{}", line).unwrap(); fh.flush().unwrap(); }
                if count { o.1 += st.count * (*wt as u128); }
                if st.timed_out { o.4 += 1; } else if st.sol.is_some() { o.2 += 1; } else { o.3 += 1; }
                println!("{} (elapsed {:.1}s)", line, t0.elapsed().as_secs_f64());
            }
        }));
    }
    for h in hs { h.join().unwrap(); }
    let o = out.lock().unwrap();
    if count { println!("WEIGHTED TOTAL COUNT (this run's tasks) = {}", o.1); }
    println!("SUMMARY: tasks this run SAT {} UNSAT/COUNT {} TIMEOUT {} wall {:.1}s", o.2, o.3, o.4, t0.elapsed().as_secs_f64());
}
