// rsearch.rs -- exact search for the residual case R of Theorem 4 (pass14_struct/NOTE.md), pass 16.
//
// SYSTEM (see SPEC.md for the reduction and its soundness argument).  p, q distinct primes, r coprime
// to pq, n = p*q*r.  H = Z_{p^2} x Z_{q^2},  G = H x Z_r.  T = {1..n}.  Find psi(l) in G for every
// prime l <= n (extended additively over exponent vectors, psi(1) = 0) with
//   (R1) psi injective on T;
//   (R2) for every k in Z_r the fibre A_k = { (psi_p(a), psi_q(a)) : a in T, psi_r(a) = k } is a
//        translate of a C-shape  C_s = {(p i + s_j, q j) : i in Z_p, j in Z_q}  (s in Z_{p^2}^q)
//        or of a D-shape         D_t = {(p i, q j + t_i)}                    (t in Z_{q^2}^p).
// Equivalently (R2'), since |T| = r*pq and injectivity:  every fibre is "C-consistent" or
// "D-consistent", where a point set X in H is
//   C-consistent  iff  all q-coordinates of X are congruent mod q, and points of X with equal
//                      q-coordinate have p-coordinates congruent mod p;
//   D-consistent  iff  the same with p and q exchanged.
// Proof of (R2) <=> (R1)+(R2') [own argument, unreviewed]:  (=>) C_s has q-coords in qZ, and the
// row with q-coord qj is s_j + pZ_{p^2}; translation preserves both properties.  (<=) a C-consistent
// set of distinct points has <= q rows (q-coord in c + qZ_{q^2}) of <= p points (in one coset of
// pZ_{p^2}), so <= pq points; there are r fibres and r*pq = n points, so every fibre has exactly pq
// points, hence q full rows each a full coset of pZ: a translate (0,c)+C_s.  Same for D.
// Every such psi is a tiling A (+) B = G with B = {0..p-1} x {0..q-1} x {0}, because C_s + B = H and
// D_t + B = H (SPEC.md §3).  P-cosets are the shapes that are both C and D.
//
// IMPLEMENTATION.  Per fibre k, counters for the C-test (#distinct q-residues; per q-coordinate,
// #distinct p-residues) and the D-test; cbad[k] / dbad[k] = number of "excess distinct classes",
// updated reversibly on place/unplace.  A placement is rejected iff afterwards cbad>0 and dbad>0
// (or cbad>0 under --onlyC, dbad>0 under --onlyD), or it collides (R1), or the fibre is full.
//
// LARGE PRIMES (2l > n): occur in T only as a = l; the search stops when all other a are placed.
// Completion always exists: a C- (D-)consistent partial fibre can be filled to a full C (D) shape
// (rows with a fixed p-residue have free slots; empty rows / empty fibres are free), the r fibres
// have r*pq = n slots, and #large primes = n - #placed.  --alllarge makes large primes variables too
// (exact enumeration, used for counting controls).
//
// SYMMETRY (default in find mode; off with --nosym, --count, --fix): Aut(G) = U(p^2) x U(q^2) x U(r)
// maps C-shapes to C-shapes (u*C_s = {(p i' + u s_j, q (w j))} up to row relabelling) and D to D, and
// fibres to fibres, so psi(2) may be an orbit representative (gcd in each coordinate), as in c22.rs.
//
// FLAGS at a leaf (w.r.t. placed points only, so conservative): a fibre is "genuine C" if it is
// C-consistent and not D-consistent; "genuine D" symmetric.  --need C|D|CD requires such fibres.
//
// TASKS / CHECKPOINT as in c22.rs: tasks = (psi(2), psi(3)); log "TASK id done ..."; --resume LOG.
//
// Usage: rsearch n p q r [--count] [--alllarge] [--nosym] [--onlyC] [--onlyD] [--need C|D|CD]
//                [--fix FILE] [--threads t] [--log F] [--resume F] [--time S] [--wit F]
//  --fix FILE: file whose tokens "l=a,b,c" force psi(l) (other tokens ignored); disables symmetry.

use std::collections::{HashMap, HashSet};
use std::fs::OpenOptions;
use std::io::Write;
use std::sync::atomic::{AtomicBool, AtomicUsize, Ordering};
use std::sync::{Arc, Mutex};
use std::time::Instant;

fn gcd(a: usize, b: usize) -> usize { if b == 0 { a } else { gcd(b, a % b) } }
fn is_prime(n: usize) -> bool { n >= 2 && (2..).take_while(|d| d * d <= n).all(|d| n % d != 0) }

struct Prob {
    n: usize, p: usize, q: usize, r: usize, mp: usize, mq: usize, gsz: usize, fib: usize,
    add: Vec<u16>, ga: Vec<u16>, gb: Vec<u16>, gc: Vec<u16>,
    vars: Vec<usize>, groups: Vec<Vec<(usize, usize)>>, nlarge: usize,
    fibre_elems: Vec<Vec<u16>>, forced: Vec<Option<u16>>,
    only_c: bool, only_d: bool, need_c: bool, need_d: bool,
}

impl Prob {
    fn enc(&self, a: usize, b: usize, c: usize) -> usize { (a * self.mq + b) * self.r + c }
}

#[derive(Clone)]
struct State {
    psi: Vec<u16>, mult: Vec<u8>, fcount: Vec<u16>,
    // C-test: qres[k*q + b%q], rowc[(k*mq + b)*p + a%p], rowd[k*mq + b] distinct p-res in row b
    qres: Vec<u16>, qdist: Vec<u16>, rowc: Vec<u16>, rowd: Vec<u16>, cbad: Vec<u16>,
    // D-test: pres[k*p + a%p], colc[(k*mp + a)*q + b%q], cold[k*mp + a]
    pres: Vec<u16>, pdist: Vec<u16>, colc: Vec<u16>, cold: Vec<u16>, dbad: Vec<u16>,
}

impl State {
    fn new(pr: &Prob) -> State {
        let (p, q, r, mp, mq) = (pr.p, pr.q, pr.r, pr.mp, pr.mq);
        let mut s = State {
            psi: vec![0; pr.n + 1], mult: vec![0; pr.gsz], fcount: vec![0; r],
            qres: vec![0; r * q], qdist: vec![0; r], rowc: vec![0; r * mq * p], rowd: vec![0; r * mq], cbad: vec![0; r],
            pres: vec![0; r * p], pdist: vec![0; r], colc: vec![0; r * mp * q], cold: vec![0; r * mp], dbad: vec![0; r],
        };
        let ok = s.place(pr, 0); assert!(ok); // a = 1
        s
    }
    #[inline]
    fn add_counts(&mut self, pr: &Prob, g: usize) {
        let (a, b, k) = (pr.ga[g] as usize, pr.gb[g] as usize, pr.gc[g] as usize);
        let (p, q) = (pr.p, pr.q);
        // C
        let i = k * q + b % q;
        if self.qres[i] == 0 { if self.qdist[k] >= 1 { self.cbad[k] += 1; } self.qdist[k] += 1; }
        self.qres[i] += 1;
        let i = (k * pr.mq + b) * p + a % p; let j = k * pr.mq + b;
        if self.rowc[i] == 0 { if self.rowd[j] >= 1 { self.cbad[k] += 1; } self.rowd[j] += 1; }
        self.rowc[i] += 1;
        // D
        let i = k * p + a % p;
        if self.pres[i] == 0 { if self.pdist[k] >= 1 { self.dbad[k] += 1; } self.pdist[k] += 1; }
        self.pres[i] += 1;
        let i = (k * pr.mp + a) * q + b % q; let j = k * pr.mp + a;
        if self.colc[i] == 0 { if self.cold[j] >= 1 { self.dbad[k] += 1; } self.cold[j] += 1; }
        self.colc[i] += 1;
        self.mult[g] += 1; self.fcount[k] += 1;
    }
    #[inline]
    fn sub_counts(&mut self, pr: &Prob, g: usize) {
        let (a, b, k) = (pr.ga[g] as usize, pr.gb[g] as usize, pr.gc[g] as usize);
        let (p, q) = (pr.p, pr.q);
        let i = k * q + b % q;
        self.qres[i] -= 1;
        if self.qres[i] == 0 { self.qdist[k] -= 1; if self.qdist[k] >= 1 { self.cbad[k] -= 1; } }
        let i = (k * pr.mq + b) * p + a % p; let j = k * pr.mq + b;
        self.rowc[i] -= 1;
        if self.rowc[i] == 0 { self.rowd[j] -= 1; if self.rowd[j] >= 1 { self.cbad[k] -= 1; } }
        let i = k * p + a % p;
        self.pres[i] -= 1;
        if self.pres[i] == 0 { self.pdist[k] -= 1; if self.pdist[k] >= 1 { self.dbad[k] -= 1; } }
        let i = (k * pr.mp + a) * q + b % q; let j = k * pr.mp + a;
        self.colc[i] -= 1;
        if self.colc[i] == 0 { self.cold[j] -= 1; if self.cold[j] >= 1 { self.dbad[k] -= 1; } }
        self.mult[g] -= 1; self.fcount[k] -= 1;
    }
    #[inline]
    fn place(&mut self, pr: &Prob, g: usize) -> bool {
        if self.mult[g] >= 1 { return false; }
        let k = pr.gc[g] as usize;
        if self.fcount[k] as usize >= pr.fib { return false; }
        self.add_counts(pr, g);
        let (cb, db) = (self.cbad[k] > 0, self.dbad[k] > 0);
        if (cb && db) || (pr.only_c && cb) || (pr.only_d && db) { self.sub_counts(pr, g); return false; }
        true
    }
    fn assign(&mut self, pr: &Prob, i: usize, g: usize) -> (bool, usize) {
        let mut placed = 0;
        for &(a, m) in &pr.groups[i] {
            let v = if m == 0 { g } else { pr.add[self.psi[m] as usize * pr.gsz + g] as usize };
            if !self.place(pr, v) { return (false, placed); }
            self.psi[a] = v as u16;
            placed += 1;
        }
        (true, placed)
    }
    fn unassign(&mut self, pr: &Prob, i: usize, placed: usize) {
        for j in (0..placed).rev() {
            let a = pr.groups[i][j].0;
            let g = self.psi[a] as usize;
            self.sub_counts(pr, g);
        }
    }
    // Candidate values g in fibre k for the variable itself: every g for which place(g) can succeed
    // (empty fibre: all of it; else the C-compatible and/or D-compatible values).  Pure filter:
    // assign() re-checks everything.
    fn cands(&self, pr: &Prob, k: usize, out: &mut Vec<usize>) {
        let (p, q, mp, mq) = (pr.p, pr.q, pr.mp, pr.mq);
        if self.fcount[k] == 0 { out.extend(pr.fibre_elems[k].iter().map(|&g| g as usize)); return; }
        let start = out.len();
        if self.cbad[k] == 0 && !pr.only_d {
            let c = (0..q).find(|&c| self.qres[k * q + c] > 0).unwrap();
            for b in (c..mq).step_by(q) {
                let rho = (0..p).find(|&a| self.rowc[(k * mq + b) * p + a] > 0);
                match rho {
                    Some(rr) => { for a in (rr..mp).step_by(p) { out.push(pr.enc(a, b, k)); } }
                    None => { for a in 0..mp { out.push(pr.enc(a, b, k)); } }
                }
            }
        }
        let mid = out.len();
        if self.dbad[k] == 0 && !pr.only_c {
            let c = (0..p).find(|&c| self.pres[k * p + c] > 0).unwrap();
            for a in (c..mp).step_by(p) {
                let rho = (0..q).find(|&b| self.colc[(k * mp + a) * q + b] > 0);
                let push = |b: usize, out: &mut Vec<usize>| { let g = pr.enc(a, b, k); if !out[start..mid].contains(&g) { out.push(g); } };
                match rho {
                    Some(rr) => { for b in (rr..mq).step_by(q) { push(b, out); } }
                    None => { for b in 0..mq { push(b, out); } }
                }
            }
        }
    }
    fn flags(&self, pr: &Prob) -> (usize, usize) {
        let mut gc = 0; let mut gd = 0;
        for k in 0..pr.r {
            if self.cbad[k] == 0 && self.dbad[k] > 0 { gc += 1; }
            if self.dbad[k] == 0 && self.cbad[k] > 0 { gd += 1; }
        }
        (gc, gd)
    }
}

struct Shared {
    stop: AtomicBool, nodes: AtomicUsize, found: Mutex<Option<String>>, log: Mutex<Option<std::fs::File>>,
    start: Instant, tlimit: f64, timed_out: AtomicBool,
}

fn witness_string(pr: &Prob, st: &State) -> String {
    let mut s = st.clone();
    let mut out = String::new();
    let mut lp: Vec<usize> = (2..=pr.n).filter(|&l| is_prime(l)).collect();
    lp.sort();
    for &l in &lp {
        let g: usize;
        if pr.vars.contains(&l) { g = s.psi[l] as usize; }
        else {
            // greedy completion: any value that keeps the fibre valid (always completable, see header)
            let mut chosen = None;
            for h in 0..pr.gsz { if s.place(pr, h) { chosen = Some(h); break; } }
            g = chosen.expect("completion failed");
            s.psi[l] = g as u16;
        }
        out += &format!(" {}={},{},{}", l, pr.ga[g], pr.gb[g], pr.gc[g]);
    }
    let (gc, gd) = s.flags(pr);
    out += &format!(" # genuineC_fibres={} genuineD_fibres={}", gc, gd);
    out
}

fn dfs(pr: &Prob, st: &mut State, i: usize, sh: &Shared, count_mode: bool, nodes: &mut usize, sols: &mut u128) {
    if sh.stop.load(Ordering::Relaxed) { return; }
    *nodes += 1;
    if *nodes & 0xFFFFF == 0 {
        sh.nodes.fetch_add(0x100000, Ordering::Relaxed);
        if sh.start.elapsed().as_secs_f64() > sh.tlimit { sh.timed_out.store(true, Ordering::Relaxed); sh.stop.store(true, Ordering::Relaxed); return; }
    }
    if i == pr.vars.len() {
        if pr.need_c || pr.need_d {
            let (gc, gd) = st.flags(pr);
            if (pr.need_c && gc == 0) || (pr.need_d && gd == 0) { return; }
        }
        *sols += 1;
        if count_mode { return; }
        let w = witness_string(pr, st);
        let mut f = sh.found.lock().unwrap();
        if f.is_none() { *f = Some(w); }
        sh.stop.store(true, Ordering::Relaxed);
        return;
    }
    let l = pr.vars[i];
    let cands: Vec<u16> = if let Some(g) = pr.forced[l] { vec![g] } else { vec![] };
    let iter: Box<dyn Iterator<Item = usize>> = if pr.forced[l].is_some() { Box::new(cands.iter().map(|&g| g as usize)) } else {
        let mut v: Vec<usize> = Vec::new();
        for k in 0..pr.r { if (st.fcount[k] as usize) < pr.fib { st.cands(pr, k, &mut v); } }
        Box::new(v.into_iter())
    };
    for g in iter {
        if st.mult[g] != 0 { continue; }
        let (ok, placed) = st.assign(pr, i, g);
        if ok { dfs(pr, st, i + 1, sh, count_mode, nodes, sols); }
        st.unassign(pr, i, placed);
        if sh.stop.load(Ordering::Relaxed) { return; }
    }
}

fn main() {
    let args: Vec<String> = std::env::args().collect();
    let num = |i: usize| -> usize { args[i].parse().unwrap() };
    let (n, p, q, r) = (num(1), num(2), num(3), num(4));
    let mut count_mode = false; let mut sym = true; let mut alllarge = false;
    let (mut only_c, mut only_d, mut need_c, mut need_d) = (false, false, false, false);
    let mut threads = 1usize; let mut logf: Option<String> = None; let mut resume: Option<String> = None;
    let mut tlimit = 1e18f64; let mut witf: Option<String> = None; let mut fixf: Option<String> = None;
    let mut i = 5;
    while i < args.len() {
        match args[i].as_str() {
            "--count" => { count_mode = true; }
            "--alllarge" => { alllarge = true; }
            "--nosym" => { sym = false; }
            "--onlyC" => { only_c = true; }
            "--onlyD" => { only_d = true; }
            "--need" => { let v = &args[i + 1]; need_c = v.contains('C'); need_d = v.contains('D'); i += 1; }
            "--fix" => { fixf = Some(args[i + 1].clone()); i += 1; }
            "--threads" => { threads = args[i + 1].parse().unwrap(); i += 1; }
            "--log" => { logf = Some(args[i + 1].clone()); i += 1; }
            "--resume" => { resume = Some(args[i + 1].clone()); i += 1; }
            "--time" => { tlimit = args[i + 1].parse().unwrap(); i += 1; }
            "--wit" => { witf = Some(args[i + 1].clone()); i += 1; }
            s => panic!("unknown arg {}", s),
        }
        i += 1;
    }
    if count_mode || fixf.is_some() { sym = false; }
    assert!(is_prime(p) && is_prime(q) && p != q && gcd(p * q, r) == 1 && n == p * q * r);
    let (mp, mq) = (p * p, q * q);
    let gsz = mp * mq * r; assert!(gsz < 65536);
    let mut pr = Prob { n, p, q, r, mp, mq, gsz, fib: p * q, add: vec![], ga: vec![], gb: vec![], gc: vec![],
        vars: vec![], groups: vec![], nlarge: 0, fibre_elems: vec![vec![]; r], forced: vec![None; n + 1],
        only_c, only_d, need_c, need_d };
    for g in 0..gsz { let c = g % r; let t = g / r; pr.ga.push((t / mq) as u16); pr.gb.push((t % mq) as u16); pr.gc.push(c as u16); }
    let mut add = vec![0u16; gsz * gsz];
    for g in 0..gsz { for h in 0..gsz {
        add[g * gsz + h] = pr.enc((pr.ga[g] + pr.ga[h]) as usize % mp, (pr.gb[g] + pr.gb[h]) as usize % mq, (pr.gc[g] + pr.gc[h]) as usize % r) as u16;
    } }
    pr.add = add;
    for g in 0..gsz { pr.fibre_elems[pr.gc[g] as usize].push(g as u16); }
    let lpf = |a: usize| -> usize { let mut m = a; let mut best = 1; let mut d = 2; while d * d <= m { while m % d == 0 { best = d; m /= d; } d += 1; } if m > 1 { best = best.max(m); } best };
    for l in 2..=n { if is_prime(l) { if 2 * l <= n || alllarge { pr.vars.push(l); } else { pr.nlarge += 1; } } }
    for &l in &pr.vars.clone() {
        let mut gr = vec![];
        for a in 2..=n { if lpf(a) == l { let m = a / l; gr.push((a, if m == 1 { 0 } else { m })); } }
        pr.groups.push(gr);
    }
    if let Some(ff) = &fixf {
        let s = std::fs::read_to_string(ff).unwrap();
        for tok in s.split_whitespace() {
            if let Some((l, v)) = tok.split_once('=') {
                if let Ok(l) = l.parse::<usize>() {
                    let c: Vec<usize> = v.split(',').filter_map(|t| t.parse().ok()).collect();
                    if c.len() == 3 && l <= n { pr.forced[l] = Some(pr.enc(c[0] % mp, c[1] % mq, c[2] % r) as u16); }
                }
            }
        }
    }
    let pr = Arc::new(pr);
    // tasks = (psi(2), psi(3))
    let mut tasks: Vec<(usize, usize)> = vec![];
    {
        let mut st = State::new(&pr);
        let reps: Vec<usize> = if let Some(g) = pr.forced[2] { vec![g as usize] } else if sym {
            let mut set = HashSet::new();
            for g in 0..gsz { set.insert(pr.enc(gcd(pr.ga[g] as usize, mp) % mp, gcd(pr.gb[g] as usize, mq) % mq, gcd(pr.gc[g] as usize, r) % r)); }
            let mut v: Vec<usize> = set.into_iter().collect(); v.sort(); v
        } else { (0..gsz).collect() };
        let r3: Vec<usize> = if let Some(g) = pr.forced[3] { vec![g as usize] } else { (0..gsz).collect() };
        for &g2 in &reps {
            let (ok, pl) = st.assign(&pr, 0, g2);
            if ok { for &g3 in &r3 { let (ok3, pl3) = st.assign(&pr, 1, g3); if ok3 { tasks.push((g2, g3)); } st.unassign(&pr, 1, pl3); } }
            st.unassign(&pr, 0, pl);
        }
    }
    let mut done: HashSet<usize> = HashSet::new();
    let mut prev: HashMap<String, u128> = HashMap::new();
    if let Some(rf) = &resume {
        if let Ok(s) = std::fs::read_to_string(rf) {
            for line in s.lines() { let w: Vec<&str> = line.split_whitespace().collect();
                if w.len() >= 3 && w[0] == "TASK" && w[2] == "done" { done.insert(w[1].parse().unwrap()); }
                if !w.is_empty() && w[0] == "FOUND" { println!("resume log already contains FOUND"); *prev.entry("found".into()).or_insert(0) += 1; }
            }
        }
    }
    let logfile = logf.map(|f| OpenOptions::new().create(true).append(true).open(f).unwrap());
    let sh = Arc::new(Shared { stop: AtomicBool::new(false), nodes: AtomicUsize::new(0), found: Mutex::new(None),
        log: Mutex::new(logfile), start: Instant::now(), tlimit, timed_out: AtomicBool::new(false) });
    let header = format!("# rsearch n={} p={} q={} r={} |G|={} vars={} large={} sym={} count={} alllarge={} onlyC={} onlyD={} needC={} needD={} fix={:?} tasks={} already_done={}",
        n, p, q, r, gsz, pr.vars.len(), pr.nlarge, sym, count_mode, alllarge, only_c, only_d, need_c, need_d, fixf, tasks.len(), done.len());
    println!("{}", header);
    if let Some(f) = sh.log.lock().unwrap().as_mut() { writeln!(f, "{}", header).unwrap(); f.flush().unwrap(); }
    let tasks = Arc::new(tasks); let done = Arc::new(done);
    let next = Arc::new(AtomicUsize::new(0)); let total = Arc::new(Mutex::new(0u128)); let ndone = Arc::new(AtomicUsize::new(0));
    let mut hs = vec![];
    for _ in 0..threads {
        let (pr, sh, tasks, done, next, total, ndone) = (pr.clone(), sh.clone(), tasks.clone(), done.clone(), next.clone(), total.clone(), ndone.clone());
        hs.push(std::thread::spawn(move || {
            let mut st = State::new(&pr);
            loop {
                let t = next.fetch_add(1, Ordering::SeqCst);
                if t >= tasks.len() || sh.stop.load(Ordering::Relaxed) { break; }
                if done.contains(&t) { continue; }
                if sh.start.elapsed().as_secs_f64() > sh.tlimit { sh.timed_out.store(true, Ordering::SeqCst); sh.stop.store(true, Ordering::SeqCst); break; }
                let (g2, g3) = tasks[t];
                let (ok, pl) = st.assign(&pr, 0, g2); assert!(ok);
                let (ok3, pl3) = st.assign(&pr, 1, g3); assert!(ok3);
                let mut nodes = 0usize; let mut sols = 0u128;
                dfs(&pr, &mut st, 2, &sh, count_mode, &mut nodes, &mut sols);
                st.unassign(&pr, 1, pl3); st.unassign(&pr, 0, pl);
                sh.nodes.fetch_add(nodes & 0xFFFFF, Ordering::Relaxed);
                let stopped = sh.stop.load(Ordering::SeqCst);
                *total.lock().unwrap() += sols;
                if !stopped || (sols > 0 && !count_mode) {
                    ndone.fetch_add(1, Ordering::SeqCst);
                    let line = format!("TASK {} done g2={} g3={} nodes={} sols={} t={:.1}", t, g2, g3, nodes, sols, sh.start.elapsed().as_secs_f64());
                    if let Some(f) = sh.log.lock().unwrap().as_mut() { writeln!(f, "{}", line).unwrap(); f.flush().unwrap(); }
                }
            }
        }));
    }
    for h in hs { h.join().unwrap(); }
    let found = sh.found.lock().unwrap().clone();
    let el = sh.start.elapsed().as_secs_f64();
    let nd = ndone.load(Ordering::SeqCst) + done.len();
    let res = if let Some(w) = &found { format!("FOUND n={} p={} q={} r={} psi:{}", n, p, q, r, w) }
        else if sh.timed_out.load(Ordering::Relaxed) { format!("TIMEOUT tasks_done={}/{} (resume with --resume LOG)", nd, tasks.len()) }
        else if count_mode { format!("COUNT {} tasks_done={}/{}", total.lock().unwrap(), nd, tasks.len()) }
        else { format!("NONE tasks_done={}/{} complete={}", nd, tasks.len(), nd == tasks.len()) };
    let tail = format!("{} nodes~{} time={:.1}s", res, sh.nodes.load(Ordering::Relaxed), el);
    println!("{}", tail);
    if let Some(f) = sh.log.lock().unwrap().as_mut() { writeln!(f, "{}", tail).unwrap(); }
    if let (Some(wf), Some(w)) = (witf, found) {
        std::fs::write(wf, format!("{} {} {} {}\n{}\n", n, p, q, r, w.trim())).unwrap();
    }
}
