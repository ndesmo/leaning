#![allow(non_snake_case)]
// jdfs.rs -- direct DFS for the finite problems (J_alpha), pass22.
//
// Problem (pass21_jalpha/README.md sec. 2, own argument, unreviewed): G = Z_P x Z_Q x Z_r with
// P = p^ea, Q = q^eb, mp = p^(ea-1), mq = q^(eb-1).  Unknown: psi(l) in G for every prime l <= n
// (l > n/2 eliminated unless --alllarge), extended additively over exponent vectors, psi(1) = 0.
//   (R1) psi injective on T = {m <= n : all prime factors of m are search primes};
//   (R2') every Z_r-fibre (z = k) is C-consistent or D-consistent:
//     C: all y congruent mod mq, and points with equal y have x congruent mod mp;
//     D: all x congruent mod mp, and points with equal x have y congruent mod mq.
// This is exactly the constraint set of jsat.py (rsat R1 + R2'), used here directly as a
// propagation rule.  Large primes are completed into the free slots (jsat Enc.complete).
//
// Representation: G is cyclic, G = Z_N with N = P*Q*r (p, q, r pairwise coprime), the element
// i has coordinates (i mod P, i mod Q, i mod r).  Translation = cyclic rotation of a bitset.
//
// Search: variables = search primes.  psi(2), psi(3) are fixed by the task (same task list and
// ids as jsat.py --split 2/1/0).  At every node:
//   Allowed = { g : g unused, and adding g to its fibre keeps the fibre C- or D-consistent };
//   for each unassigned prime a, dom(a) = AND over elements m = a*s (a exactly once in m, every
//   prime of s assigned) of (Allowed - psi(s))  [necessary: psi(m) = psi(a) + psi(s) must be
//   placeable now].  Empty dom -> backtrack.  Branch on the unassigned prime with the smallest
//   dom (MRV); for each value, place exactly every element whose last unassigned prime is a
//   (incremental injectivity + fibre-consistency test, all exponents), recurse, undo.
// All pruning uses necessary conditions only, so --count counts are exact (no symmetry inside
// a task).
//
// Build: rustc -O -C target-cpu=native jdfs.rs -o jdfs.exe
// Run:   jdfs.exe N P EA Q EB R [--split 0|1|2] [--threads T] [--ckpt FILE] [--witdir DIR]
//        [--alllarge] [--count] [--first] [--tlimit SEC] [--only i,j,..] [--range A B]
// Checkpoint file: one line per finished task "task <id> <g2> <g3> <SAT|UNSAT|COUNT c> nodes t";
// TIMEOUT lines are not checkpoints (retried on resume).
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
// same task list (ids, order, weights) as jsat.py make_tasks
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
    n: usize, p: usize, ea: usize, q: usize, eb: usize, r: usize,
    pp: usize, qq: usize, mp: usize, mq: usize, ng: usize, w: usize,
    cx: Vec<u32>, cy: Vec<u32>, cz: Vec<u32>, // coordinates of cyclic index
    idx: Vec<u32>,                           // (x*Q + y)*r + z -> cyclic index
    vars: Vec<usize>,                        // search primes
    large: Vec<usize>,
    elems: Vec<(usize, Vec<(usize, usize)>)>, // (m, [(var, exp)]) for m in T, m >= 2
    by_var: Vec<Vec<usize>>,                 // var -> element ids containing it
}

impl Prob {
    fn new(n: usize, p: usize, ea: usize, q: usize, eb: usize, r: usize, alllarge: bool) -> Prob {
        assert_eq!(n, p * q * r);
        let pp = p.pow(ea as u32); let qq = q.pow(eb as u32);
        let mp = pp / p; let mq = qq / q;
        let ng = pp * qq * r; let w = (ng + 63) / 64;
        let mut cx = vec![0u32; ng]; let mut cy = vec![0u32; ng]; let mut cz = vec![0u32; ng];
        let mut idx = vec![0u32; ng];
        for i in 0..ng {
            cx[i] = (i % pp) as u32; cy[i] = (i % qq) as u32; cz[i] = (i % r) as u32;
            idx[((i % pp) * qq + i % qq) * r + i % r] = i as u32;
        }
        let pr = primes_upto(n);
        let large: Vec<usize> = if alllarge { vec![] } else { pr.iter().cloned().filter(|&l| 2 * l > n).collect() };
        let vars: Vec<usize> = pr.iter().cloned().filter(|l| !large.contains(l)).collect();
        let mut elems = vec![];
        let mut by_var = vec![vec![]; vars.len()];
        for m in 2..=n {
            let mut x = m; let mut f = vec![];
            for (vi, &l) in vars.iter().enumerate() {
                let mut e = 0; while x % l == 0 { x /= l; e += 1; }
                if e > 0 { f.push((vi, e)); }
            }
            if x != 1 { continue; } // has a large prime factor (then m is that prime)
            let id = elems.len();
            for &(vi, _) in &f { by_var[vi].push(id); }
            elems.push((m, f));
        }
        Prob { n, p, ea, q, eb, r, pp, qq, mp, mq, ng, w, cx, cy, cz, idx, vars, large, elems, by_var }
    }
    fn of(&self, g: [usize; 3]) -> usize { self.idx[(g[0] * self.qq + g[1]) * self.r + g[2]] as usize }
    fn co(&self, i: usize) -> [usize; 3] { [self.cx[i] as usize, self.cy[i] as usize, self.cz[i] as usize] }
}

// incremental fibre state (all counts, so add/remove are exact inverses)
struct Fib {
    used: Vec<u64>,
    crY: Vec<u16>, nrY: Vec<u16>, cYX: Vec<u16>, nYX: Vec<u16>, badc: Vec<u16>,
    crX: Vec<u16>, nrX: Vec<u16>, cXY: Vec<u16>, nXY: Vec<u16>, badd: Vec<u16>,
}

struct St<'a> {
    pb: &'a Prob,
    f: Fib,
    val: Vec<usize>,      // var -> cyclic value (usize::MAX = unassigned)
    unas: Vec<u8>,        // element -> number of unassigned distinct vars
    pt: Vec<usize>,       // element -> point (when placed)
    nodes: u64,
    allowed2: Vec<u64>,   // scratch (2N bits)
    doms: Vec<Vec<u64>>,  // per depth: candidate bitset
    dtmp: Vec<u64>,
    count: u128,
    count_mode: bool,
    sol: Option<Vec<usize>>,
    deadline: Option<Instant>,
    timed_out: bool,
}

impl<'a> St<'a> {
    fn new(pb: &'a Prob, count_mode: bool) -> St<'a> {
        let r = pb.r;
        let f = Fib {
            used: vec![0; pb.w],
            crY: vec![0; r * pb.mq], nrY: vec![0; r], cYX: vec![0; r * pb.qq * pb.mp], nYX: vec![0; r * pb.qq], badc: vec![0; r],
            crX: vec![0; r * pb.mp], nrX: vec![0; r], cXY: vec![0; r * pb.pp * pb.mq], nXY: vec![0; r * pb.pp], badd: vec![0; r],
        };
        let unas = pb.elems.iter().map(|e| e.1.len() as u8).collect();
        let mut st = St { pb, f, val: vec![usize::MAX; pb.vars.len()], unas, pt: vec![0; pb.elems.len()], nodes: 0,
            allowed2: vec![0; (2 * pb.ng + 63) / 64 + 2], doms: vec![vec![0; pb.w]; pb.vars.len() + 1], dtmp: vec![0; pb.w],
            count: 0, count_mode, sol: None, deadline: None, timed_out: false };
        assert!(st.add_pt(0)); // psi(1) = 0
        st
    }
    // add point i; returns false (and leaves state unchanged) if used or fibre inconsistent
    fn add_pt(&mut self, i: usize) -> bool {
        let f = &mut self.f;
        if f.used[i >> 6] >> (i & 63) & 1 == 1 { return false; }
        let pb = self.pb;
        let (x, y, k) = (pb.cx[i] as usize, pb.cy[i] as usize, pb.cz[i] as usize);
        let (rho, tau) = (y % pb.mq, x % pb.mp);
        f.used[i >> 6] |= 1 << (i & 63);
        let a = k * pb.mq + rho; f.crY[a] += 1; if f.crY[a] == 1 { f.nrY[k] += 1; }
        let b = k * pb.qq + y; let c = b * pb.mp + tau; f.cYX[c] += 1;
        if f.cYX[c] == 1 { f.nYX[b] += 1; if f.nYX[b] == 2 { f.badc[k] += 1; } }
        let a = k * pb.mp + tau; f.crX[a] += 1; if f.crX[a] == 1 { f.nrX[k] += 1; }
        let b = k * pb.pp + x; let c = b * pb.mq + rho; f.cXY[c] += 1;
        if f.cXY[c] == 1 { f.nXY[b] += 1; if f.nXY[b] == 2 { f.badd[k] += 1; } }
        let okc = f.nrY[k] <= 1 && f.badc[k] == 0;
        let okd = f.nrX[k] <= 1 && f.badd[k] == 0;
        if !(okc || okd) { self.rem_pt(i); return false; }
        true
    }
    fn rem_pt(&mut self, i: usize) {
        let f = &mut self.f; let pb = self.pb;
        let (x, y, k) = (pb.cx[i] as usize, pb.cy[i] as usize, pb.cz[i] as usize);
        let (rho, tau) = (y % pb.mq, x % pb.mp);
        f.used[i >> 6] &= !(1 << (i & 63));
        let a = k * pb.mq + rho; f.crY[a] -= 1; if f.crY[a] == 0 { f.nrY[k] -= 1; }
        let b = k * pb.qq + y; let c = b * pb.mp + tau; f.cYX[c] -= 1;
        if f.cYX[c] == 0 { if f.nYX[b] == 2 { f.badc[k] -= 1; } f.nYX[b] -= 1; }
        let a = k * pb.mp + tau; f.crX[a] -= 1; if f.crX[a] == 0 { f.nrX[k] -= 1; }
        let b = k * pb.pp + x; let c = b * pb.mq + rho; f.cXY[c] -= 1;
        if f.cXY[c] == 0 { if f.nXY[b] == 2 { f.badd[k] -= 1; } f.nXY[b] -= 1; }
    }
    fn can_add(&self, i: usize) -> bool {
        let f = &self.f; let pb = self.pb;
        if f.used[i >> 6] >> (i & 63) & 1 == 1 { return false; }
        let (x, y, k) = (pb.cx[i] as usize, pb.cy[i] as usize, pb.cz[i] as usize);
        let (rho, tau) = (y % pb.mq, x % pb.mp);
        let okc = f.badc[k] == 0 && (f.nrY[k] == 0 || f.crY[k * pb.mq + rho] > 0) && {
            let b = k * pb.qq + y; f.nYX[b] == 0 || f.cYX[b * pb.mp + tau] > 0 };
        if okc { return true; }
        f.badd[k] == 0 && (f.nrX[k] == 0 || f.crX[k * pb.mp + tau] > 0) && {
            let b = k * pb.pp + x; f.nXY[b] == 0 || f.cXY[b * pb.mq + rho] > 0 }
    }
    fn elem_value(&self, e: usize) -> usize {
        let ng = self.pb.ng; let mut s = 0usize;
        for &(vi, ex) in &self.pb.elems[e].1 { s = (s + ex * self.val[vi]) % ng; }
        s
    }
    // assign var vi = v; place newly completed elements; returns list on success
    fn assign(&mut self, vi: usize, v: usize, placed: &mut Vec<usize>) -> bool {
        self.val[vi] = v;
        placed.clear();
        let mut ok = true;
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
    fn compute_allowed(&mut self) {
        let ng = self.pb.ng;
        for wd in self.allowed2.iter_mut() { *wd = 0; }
        for i in 0..ng {
            if self.can_add(i) {
                self.allowed2[i >> 6] |= 1 << (i & 63);
                let j = i + ng; self.allowed2[j >> 6] |= 1 << (j & 63);
            }
        }
    }
    // dst &= (Allowed shifted: bit x <- Allowed bit (x + s mod N))
    fn and_shift(a2: &[u64], dst: &mut [u64], s: usize) {
        let sh = s & 63; let base = s >> 6;
        if sh == 0 { for wd in 0..dst.len() { dst[wd] &= a2[base + wd]; } }
        else { for wd in 0..dst.len() { dst[wd] &= (a2[base + wd] >> sh) | (a2[base + wd + 1] << (64 - sh)); } }
    }

    fn dfs(&mut self, depth: usize) {
        self.nodes += 1;
        if self.nodes & 1023 == 0 {
            if let Some(dl) = self.deadline { if Instant::now() > dl { self.timed_out = true; } }
        }
        if self.timed_out || (self.sol.is_some() && !self.count_mode) { return; }
        let pb = self.pb; let nv = pb.vars.len(); let w = pb.w;
        let lastmask: u64 = if pb.ng % 64 == 0 { !0 } else { (1u64 << (pb.ng % 64)) - 1 };
        if self.val.iter().all(|&v| v != usize::MAX) {
            if self.count_mode { self.count += 1; } else { self.sol = Some(self.val.clone()); }
            return;
        }
        self.compute_allowed();
        let mut best = usize::MAX; let mut bestc = u32::MAX;
        let mut cand = std::mem::take(&mut self.doms[depth]);
        let mut tmp = std::mem::take(&mut self.dtmp);
        for vi in 0..nv {
            if self.val[vi] != usize::MAX { continue; }
            for wd in 0..w { tmp[wd] = !0; }
            tmp[w - 1] &= lastmask;
            for &e in &pb.by_var[vi] {
                if self.unas[e] != 1 { continue; }
                let mut s = 0usize; let mut single = false;
                for &(vj, ex) in &pb.elems[e].1 {
                    if vj == vi { single = ex == 1; } else { s = (s + ex * self.val[vj]) % pb.ng; }
                }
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

// completion of large primes into free slots (as jsat Enc.complete); returns full psi as coords
fn complete(pb: &Prob, st: &St, sol: &[usize]) -> Vec<(usize, [usize; 3])> {
    let mut pts: Vec<[usize; 3]> = vec![[0, 0, 0]];
    for e in 0..pb.elems.len() {
        let mut s = 0; for &(vi, ex) in &pb.elems[e].1 { s = (s + ex * sol[vi]) % pb.ng; }
        pts.push(pb.co(s));
    }
    let _ = st;
    let used: HashSet<[usize; 3]> = pts.iter().cloned().collect();
    assert_eq!(used.len(), pts.len());
    let (mp, mq) = (pb.mp, pb.mq);
    let mut free = vec![];
    for k in 0..pb.r {
        let fp: Vec<(usize, usize)> = pts.iter().filter(|g| g[2] == k).map(|g| (g[0], g[1])).collect();
        let mut slots: Option<Vec<(usize, usize)>> = None;
        let rho = fp.first().map(|g| g.1 % mq).unwrap_or(0);
        if fp.iter().all(|g| g.1 % mq == rho) {
            let mut tau = std::collections::HashMap::new(); let mut ok = true;
            for &(x, y) in &fp { if *tau.entry(y).or_insert(x % mp) != x % mp { ok = false; } }
            if ok {
                let mut s = vec![];
                for y in 0..pb.qq { if y % mq != rho { continue; } for x in 0..pb.pp { if x % mp == *tau.get(&y).unwrap_or(&0) { s.push((x, y)); } } }
                slots = Some(s);
            }
        }
        if slots.is_none() {
            let tau0 = fp[0].0 % mp; let mut mu = std::collections::HashMap::new();
            for &(x, y) in &fp { assert_eq!(x % mp, tau0); assert_eq!(*mu.entry(x).or_insert(y % mq), y % mq); }
            let mut s = vec![];
            for x in 0..pb.pp { if x % mp != tau0 { continue; } for y in 0..pb.qq { if y % mq == *mu.get(&x).unwrap_or(&0) { s.push((x, y)); } } }
            slots = Some(s);
        }
        let s = slots.unwrap(); assert_eq!(s.len(), pb.p * pb.q);
        for (x, y) in s { if !used.contains(&[x, y, k]) { free.push([x, y, k]); } }
    }
    assert_eq!(free.len(), pb.large.len());
    let mut out = vec![];
    for (vi, &l) in pb.vars.iter().enumerate() { out.push((l, pb.co(sol[vi]))); }
    for (j, &l) in pb.large.iter().enumerate() { out.push((l, free[j])); }
    out.sort();
    out
}

fn main() {
    let a: Vec<String> = std::env::args().collect();
    let num = |i: usize| a[i].parse::<usize>().unwrap();
    let (n, p, ea, q, eb, r) = (num(1), num(2), num(3), num(4), num(5), num(6));
    let fl = &a[7..];
    let opt = |name: &str| fl.iter().position(|x| x == name).map(|i| fl[i + 1].clone());
    let has = |name: &str| fl.iter().any(|x| x == name);
    let split: usize = opt("--split").map(|s| s.parse().unwrap()).unwrap_or(2);
    let threads: usize = opt("--threads").map(|s| s.parse().unwrap()).unwrap_or(1);
    let tlimit: f64 = opt("--tlimit").map(|s| s.parse().unwrap()).unwrap_or(0.0);
    let alllarge = has("--alllarge"); let count = has("--count"); let first = has("--first");
    let ckpt = opt("--ckpt"); let witdir = opt("--witdir").unwrap_or(".".to_string());
    let pb = Arc::new(Prob::new(n, p, ea, q, eb, r, alllarge));
    let tasks = make_tasks([pb.pp, pb.qq, r], split);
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
    println!("jdfs n={} (p,ea,q,eb,r)=({},{},{},{},{}) N={} vars={} elems={} large={} alllarge={} split={} tasks={} weightsum={} done={} todo={}",
        n, p, ea, q, eb, r, pb.ng, pb.vars.len(), pb.elems.len() + 1, pb.large.len(), alllarge, split, tasks.len(), tw, done.len(), todo.len());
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
                let mut plist = vec![];
                for (j, g) in vals.iter().enumerate() {
                    let prime = [2usize, 3][j];
                    let vi = pb.vars.iter().position(|&l| l == prime).expect("fixed prime not a search prime");
                    if !st.assign(vi, pb.of(*g), &mut pl) { ok = false; break; }
                    plist.push(pl.clone());
                }
                if ok { st.dfs(0); }
                let dt = ts.elapsed().as_secs_f64();
                let res = if st.timed_out { "TIMEOUT".to_string() } else if count { format!("COUNT {}", st.count) } else if st.sol.is_some() { "SAT".to_string() } else { "UNSAT".to_string() };
                let mut witp = String::new();
                if let Some(sol) = &st.sol {
                    let full = complete(&pb, &st, sol);
                    witp = format!("{}/wit_task_{}.txt", witdir, tid);
                    let mut fh = std::fs::File::create(&witp).unwrap();
                    writeln!(fh, "{} {} {} {} {} {}", pb.n, pb.p, pb.ea, pb.q, pb.eb, pb.r).unwrap();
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
