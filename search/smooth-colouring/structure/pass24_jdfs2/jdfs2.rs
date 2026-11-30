// jdfs2: second, independent exact solver for (J_alpha) (pass24).
// Written from pass20_descent/README.md sec. 3 and pass21_jalpha/README.md sec. 2 only.
//
// G = Z_X x Z_Y x Z_R with X = p^a, Y = q^b; B = [0,P1) x [0,Q1) x {0}, P1 = p^(a-1), Q1 = q^(b-1).
// A = psi({1..n}) must satisfy A (+) B = G (tiling form, L1), and every Z_R-fibre must be (a subset of)
// an explicit C- or D-shape (pass21 sec. 2):
//   C: all y in one class mod Q1, and on each row y all x in one class mod P1;
//   D: all x in one class mod P1, and on each column x all y in one class mod Q1.
// Both tests are applied to every partial assignment (both are necessary); at a complete assignment
// either one alone is sufficient.  Injectivity is implied by disjointness of the boxes a + B.
//
// Search: FIXED increasing prime order (no MRV).  When prime l_i gets value h, every m in T whose
// largest prime is l_i is placed at e*h + psi(s) (m = l_i^e s).  Forward check: every later prime keeps
// an explicit candidate list, filtered at each node by "e*h + psi(s) individually placeable" for every
// m = l_j^e s in T whose cofactor s is already known (all exponents e, not only e = 1).
// Large primes l > n/2 (only m = l in T) are eliminated and completed into the free slots of the shapes.
//
// Usage: jdfs2 N P A Q B R [--split 0|2] [--count] [--threads T] [--tlimit S] [--ckpt F] [--witdir D]
//               [--keys F] [--first] [--listtasks] [--order l1,l2,..]   (default: increasing primes)
use std::collections::{HashMap, HashSet};
use std::fs::OpenOptions;
use std::io::{BufRead, BufReader, Write};
use std::sync::atomic::{AtomicBool, AtomicUsize, Ordering};
use std::sync::{Arc, Mutex};
use std::time::Instant;

fn ipow(b: usize, e: usize) -> usize { (0..e).fold(1, |a, _| a * b) }

struct Prob {
    n: usize, p: usize, a: usize, q: usize, b: usize, r: usize,
    x: usize, y: usize, p1: usize, q1: usize, g: usize,
    primes: Vec<usize>,         // branched primes, increasing
    large: Vec<usize>,          // eliminated primes (empty in count mode)
    // terms[j]: (e, s, sidx, m) for m = l_j^e * s in T, l_j not | s; sidx = index of the largest prime of s (-1 if s=1)
    terms: Vec<Vec<(usize, usize, i32, usize)>>,
    act: Vec<Vec<usize>>,       // act[j][d] = number of terms of j with sidx < d (terms sorted by sidx)
    place: Vec<Vec<(usize, usize, usize)>>, // place[i]: (e, s, m) with largest prime of m = l_i
    gx: Vec<u16>, gy: Vec<u16>, gk: Vec<u16>,
}

impl Prob {
    fn new(n: usize, p: usize, a: usize, q: usize, b: usize, r: usize, count: bool, order: &[usize]) -> Prob {
        let x = ipow(p, a); let y = ipow(q, b);
        let p1 = ipow(p, a - 1); let q1 = ipow(q, b - 1);
        let g = x * y * r;
        let isp = |v: usize| v >= 2 && (2..v).take_while(|d| d * d <= v).all(|d| v % d != 0);
        let allp: Vec<usize> = (2..=n).filter(|&v| isp(v)).collect();
        let mut primes: Vec<usize> = allp.iter().cloned().filter(|&l| count || 2 * l <= n).collect();
        // optional fixed branching order: 2, 3 first (task split), then the primes listed in `order`, then the rest increasing.
        // m is placed when the LAST of its primes in this order is assigned; everything below uses order indices.
        if !order.is_empty() {
            let mut o: Vec<usize> = primes.iter().cloned().filter(|&l| l <= 3).collect();
            for &l in order { if l > 3 && primes.contains(&l) && !o.contains(&l) { o.push(l); } }
            for &l in &primes { if !o.contains(&l) { o.push(l); } }
            primes = o;
        }
        let large: Vec<usize> = allp.iter().cloned().filter(|&l| !count && 2 * l > n).collect();
        let pidx: HashMap<usize, usize> = primes.iter().enumerate().map(|(i, &l)| (l, i)).collect();
        // T (small part): m in 2..=n with all prime factors among `primes`
        let maxidx = |mut m: usize| -> Option<i32> {
            let mut mi: i32 = -1;
            for (i, &l) in primes.iter().enumerate() { while m % l == 0 { m /= l; mi = i as i32; } }
            if m == 1 { Some(mi) } else { None }
        };
        let np = primes.len();
        let mut terms = vec![Vec::new(); np];
        let mut place = vec![Vec::new(); np];
        for m in 2..=n {
            let mi = match maxidx(m) { Some(v) => v, None => continue };
            for (j, &l) in primes.iter().enumerate() {
                if m % l != 0 { continue; }
                let mut s = m; let mut e = 0;
                while s % l == 0 { s /= l; e += 1; }
                let si = maxidx(s).unwrap();
                terms[j].push((e, s, si, m));
                if j as i32 == mi { place[j].push((e, s, m)); }
            }
        }
        let _ = pidx;
        let mut act = vec![vec![0usize; np + 1]; np];
        for j in 0..np {
            terms[j].sort_by_key(|t| t.2);
            for d in 0..=np { act[j][d] = terms[j].iter().filter(|t| t.2 < d as i32).count(); }
        }
        let mut gx = vec![0u16; g]; let mut gy = vec![0u16; g]; let mut gk = vec![0u16; g];
        for k in 0..r { for xi in 0..x { for yi in 0..y {
            let id = (k * x + xi) * y + yi; gx[id] = xi as u16; gy[id] = yi as u16; gk[id] = k as u16;
        }}}
        Prob { n, p, a, q, b, r, x, y, p1, q1, g, primes, large, terms, act, place, gx, gy, gk }
    }
    #[inline] fn id(&self, xi: usize, yi: usize, k: usize) -> usize { (k * self.x + xi) * self.y + yi }
    #[inline] fn add(&self, u: usize, v: usize) -> usize {
        self.id((self.gx[u] as usize + self.gx[v] as usize) % self.x,
                (self.gy[u] as usize + self.gy[v] as usize) % self.y,
                (self.gk[u] as usize + self.gk[v] as usize) % self.r)
    }
    #[inline] fn mul(&self, e: usize, u: usize) -> usize {
        self.id(self.gx[u] as usize * e % self.x, self.gy[u] as usize * e % self.y, self.gk[u] as usize * e % self.r)
    }
    fn fmt(&self, u: usize) -> String { format!("{},{},{}", self.gx[u], self.gy[u], self.gk[u]) }
    fn parse(&self, s: &str) -> usize {
        let v: Vec<usize> = s.trim().split(',').map(|t| t.parse().unwrap()).collect();
        self.id(v[0] % self.x, v[1] % self.y, v[2] % self.r)
    }
}

// ---------- search state ----------
struct St<'a> {
    pb: &'a Prob,
    blocked: Vec<u16>,               // number of placed a with (g - a) in B - B (same fibre)
    c_alive: Vec<bool>, cy: Vec<u16>, cyn: Vec<u16>, cx: Vec<u16>, cxn: Vec<u16>, // C side; cx indexed f*Y+y
    d_alive: Vec<bool>, dx: Vec<u16>, dxn: Vec<u16>, dy: Vec<u16>, dyn_: Vec<u16>, // D side; dy indexed f*X+x
    trail: Vec<(u32, u8, u8)>,       // (g, c action, d action): 0 none, 1 updated, 2 killed
    psi: Vec<usize>,                 // psi[m], m = 1..n
    arena: Vec<u32>,
    nodes: u64, t0: Instant, tlimit: f64, timed_out: bool,
    count_mode: bool, count: u64, found: bool,
}

impl<'a> St<'a> {
    fn new(pb: &'a Prob, count_mode: bool, tlimit: f64) -> St<'a> {
        let r = pb.r;
        St { pb, blocked: vec![0; pb.g],
            c_alive: vec![true; r], cy: vec![0; r], cyn: vec![0; r], cx: vec![0; r * pb.y], cxn: vec![0; r * pb.y],
            d_alive: vec![true; r], dx: vec![0; r], dxn: vec![0; r], dy: vec![0; r * pb.x], dyn_: vec![0; r * pb.x],
            trail: Vec::new(), psi: vec![0; pb.n + 1], arena: Vec::new(),
            nodes: 0, t0: Instant::now(), tlimit, timed_out: false, count_mode, count: 0, found: false }
    }
    #[inline] fn c_ok(&self, g: usize) -> bool {
        let pb = self.pb; let f = pb.gk[g] as usize; let (xi, yi) = (pb.gx[g] as usize, pb.gy[g] as usize);
        self.c_alive[f] && (self.cyn[f] == 0 || self.cy[f] as usize == yi % pb.q1)
            && (self.cxn[f * pb.y + yi] == 0 || self.cx[f * pb.y + yi] as usize == xi % pb.p1)
    }
    #[inline] fn d_ok(&self, g: usize) -> bool {
        let pb = self.pb; let f = pb.gk[g] as usize; let (xi, yi) = (pb.gx[g] as usize, pb.gy[g] as usize);
        self.d_alive[f] && (self.dxn[f] == 0 || self.dx[f] as usize == xi % pb.p1)
            && (self.dyn_[f * pb.x + xi] == 0 || self.dy[f * pb.x + xi] as usize == yi % pb.q1)
    }
    #[inline] fn allowed(&self, g: usize) -> bool { self.blocked[g] == 0 && (self.c_ok(g) || self.d_ok(g)) }
    fn mark(&mut self, g: usize, delta: i32) {
        let pb = self.pb; let f = pb.gk[g] as usize; let (xi, yi) = (pb.gx[g] as usize, pb.gy[g] as usize);
        for dxv in 0..(2 * pb.p1 - 1) {
            let xx = (xi + pb.x + dxv + 1 - pb.p1) % pb.x;
            let base = (f * pb.x + xx) * pb.y;
            for dyv in 0..(2 * pb.q1 - 1) {
                let yy = (yi + pb.y + dyv + 1 - pb.q1) % pb.y;
                let c = &mut self.blocked[base + yy];
                *c = (*c as i32 + delta) as u16;
            }
        }
    }
    fn put(&mut self, g: usize) -> bool {
        if !self.allowed(g) { return false; }
        let pb = self.pb; let f = pb.gk[g] as usize; let (xi, yi) = (pb.gx[g] as usize, pb.gy[g] as usize);
        let co = self.c_ok(g); let dok = self.d_ok(g);
        let ca = if self.c_alive[f] { if co {
                self.cy[f] = (yi % pb.q1) as u16; self.cyn[f] += 1;
                self.cx[f * pb.y + yi] = (xi % pb.p1) as u16; self.cxn[f * pb.y + yi] += 1; 1 } else { self.c_alive[f] = false; 2 } } else { 0 };
        let da = if self.d_alive[f] { if dok {
                self.dx[f] = (xi % pb.p1) as u16; self.dxn[f] += 1;
                self.dy[f * pb.x + xi] = (yi % pb.q1) as u16; self.dyn_[f * pb.x + xi] += 1; 1 } else { self.d_alive[f] = false; 2 } } else { 0 };
        self.mark(g, 1);
        self.trail.push((g as u32, ca, da));
        true
    }
    fn undo_to(&mut self, len: usize) {
        while self.trail.len() > len {
            let (g, ca, da) = self.trail.pop().unwrap(); let g = g as usize;
            let pb = self.pb; let f = pb.gk[g] as usize; let (xi, yi) = (pb.gx[g] as usize, pb.gy[g] as usize);
            self.mark(g, -1);
            match ca { 1 => { self.cyn[f] -= 1; self.cxn[f * pb.y + yi] -= 1; } 2 => self.c_alive[f] = true, _ => {} }
            match da { 1 => { self.dxn[f] -= 1; self.dyn_[f * pb.x + xi] -= 1; } 2 => self.d_alive[f] = true, _ => {} }
        }
    }
    // domains for primes d..np are stored in arena[off[j-d]..off[j-d+1]]
    fn dfs(&mut self, d: usize, offs: &[usize]) {
        let pb = self.pb; let np = pb.primes.len();
        if self.found || self.timed_out { return; }
        if d == np { if self.count_mode { self.count += 1; } else { self.found = true; } return; }
        let (lo, hi) = (offs[0], offs[1]);
        for ii in lo..hi {
            let h = self.arena[ii] as usize;
            self.nodes += 1;
            if self.tlimit > 0.0 && self.nodes & 255 == 0 && self.t0.elapsed().as_secs_f64() > self.tlimit { self.timed_out = true; return; }
            let mark = self.trail.len();
            let mut ok = true;
            for &(e, s, m) in &pb.place[d] {
                let v = pb.add(pb.mul(e, h), self.psi[s]);
                if !self.put(v) { ok = false; break; }
                self.psi[m] = v;
            }
            if ok {
                // filter later domains
                let base = self.arena.len();
                let mut noffs = vec![base];
                let mut dead = false;
                for j in (d + 1)..np {
                    let (a0, a1) = (offs[j - d], offs[j - d + 1]);
                    let na = pb.act[j][d + 1];
                    for t in a0..a1 {
                        let hh = self.arena[t] as usize;
                        let mut good = true;
                        // newly active terms (sidx == d) first, they are the most likely to fail
                        for k in (0..na).rev() {
                            let (e, s, _, _) = pb.terms[j][k];
                            if !self.allowed(pb.add(pb.mul(e, hh), self.psi[s])) { good = false; break; }
                        }
                        if good { self.arena.push(hh as u32); }
                    }
                    if self.arena.len() == *noffs.last().unwrap() { dead = true; break; }
                    noffs.push(self.arena.len());
                }
                if !dead { self.dfs(d + 1, &noffs); }
                if self.found { return; } // keep the SAT leaf state for witness()
                self.arena.truncate(base);
            }
            self.undo_to(mark);
            if self.found || self.timed_out { return; }
        }
    }
    // run one task; fixed: values for the first primes (2, 3)
    fn run(&mut self, fixed: &[usize]) {
        let pb = self.pb; let np = pb.primes.len();
        self.t0 = Instant::now();
        assert!(self.put(0)); self.psi[1] = 0;
        let mut offs = vec![0usize];
        self.arena.clear();
        for j in 0..np {
            let na = pb.act[j][0];
            let cands: Vec<usize> = if j < fixed.len() { vec![fixed[j]] } else { (0..pb.g).collect() };
            for hh in cands {
                let good = (0..na).all(|k| { let (e, s, _, _) = pb.terms[j][k]; self.allowed(pb.add(pb.mul(e, hh), self.psi[s])) });
                if good { self.arena.push(hh as u32); }
            }
            offs.push(self.arena.len());
            if offs[j + 1] == offs[j] { return; }
        }
        self.dfs(0, &offs);
    }
}

// complete a SAT leaf: fill every fibre to a full C or D shape and give the free slots to the large primes.
// The search stops with the state of the leaf still in place (found = true stops before undo).
fn witness(st: &St, pb: &Prob) -> Result<Vec<(usize, usize)>, String> {
    let mut used: HashSet<usize> = (1..=pb.n).filter(|&m| is_small(pb, m)).map(|m| st.psi[m]).collect();
    let mut free = Vec::new();
    for f in 0..pb.r {
        let mut shape = Vec::new();
        if st.c_alive[f] {
            let s = if st.cyn[f] > 0 { st.cy[f] as usize } else { 0 };
            for j in 0..pb.q { let yy = s + pb.q1 * j;
                let cl = if st.cxn[f * pb.y + yy] > 0 { st.cx[f * pb.y + yy] as usize } else { 0 };
                for i in 0..pb.p { shape.push(pb.id(cl + pb.p1 * i, yy, f)); } }
        } else if st.d_alive[f] {
            let t = if st.dxn[f] > 0 { st.dx[f] as usize } else { 0 };
            for i in 0..pb.p { let xx = t + pb.p1 * i;
                let cl = if st.dyn_[f * pb.x + xx] > 0 { st.dy[f * pb.x + xx] as usize } else { 0 };
                for j in 0..pb.q { shape.push(pb.id(xx, cl + pb.q1 * j, f)); } }
        } else { return Err(format!("fibre {} dead", f)); }
        for g in shape { if !used.contains(&g) { free.push(g); } }
    }
    if free.len() != pb.large.len() { return Err(format!("free {} != large {}", free.len(), pb.large.len())); }
    let mut out = Vec::new();
    for (i, &l) in pb.primes.iter().enumerate() { let _ = i; out.push((l, st.psi[l])); }
    for (i, &l) in pb.large.iter().enumerate() { out.push((l, free[i])); used.insert(free[i]); }
    out.sort();
    // self-check: psi of 1..n via factorisation, boxes tile G exactly
    let val: HashMap<usize, usize> = out.iter().cloned().collect();
    let mut cover = vec![0u32; pb.g];
    for m in 1..=pb.n {
        let mut v = 0usize; let mut mm = m;
        for (&l, &gv) in &val { while mm % l == 0 { mm /= l; v = pb.add(v, gv); } }
        assert!(mm == 1);
        let (xi, yi, k) = (pb.gx[v] as usize, pb.gy[v] as usize, pb.gk[v] as usize);
        for i in 0..pb.p1 { for j in 0..pb.q1 { cover[pb.id((xi + i) % pb.x, (yi + j) % pb.y, k)] += 1; } }
    }
    if cover.iter().any(|&c| c != 1) { return Err("boxes do not tile G".into()); }
    Ok(out)
}
fn is_small(pb: &Prob, mut m: usize) -> bool { for &l in &pb.primes { while m % l == 0 { m /= l; } } m == 1 }

// ---------- task split: orbits of (psi2, psi3) under Aut(G) = units acting coordinatewise ----------
fn units(m: usize) -> Vec<usize> { fn gcd(a: usize, b: usize) -> usize { if b == 0 { a } else { gcd(b, a % b) } } (1..m.max(2)).filter(|&u| gcd(u, m) == 1).collect::<Vec<_>>().into_iter().map(|u| u % m.max(1)).collect() }
fn canon_pair(m: usize, a2: usize, a3: usize) -> (usize, usize) {
    if m == 1 { return (0, 0); }
    units(m).iter().map(|&u| (u * a2 % m, u * a3 % m)).min().unwrap()
}
// per coordinate: list of (rep2, orbit2 size, [(rep3, orbit3 size)])
fn coord_tasks(m: usize) -> Vec<(usize, usize, Vec<(usize, usize)>)> {
    if m == 1 { return vec![(0, 1, vec![(0, 1)])]; }
    let us = units(m);
    let mut seen2 = HashSet::new(); let mut out = Vec::new();
    for a2 in 0..m {
        let orb2: HashSet<usize> = us.iter().map(|&u| u * a2 % m).collect();
        let rep2 = *orb2.iter().min().unwrap();
        if rep2 != a2 || !seen2.insert(rep2) { continue; }
        let stab: Vec<usize> = us.iter().cloned().filter(|&u| u * a2 % m == a2).collect();
        let mut l3 = Vec::new();
        for a3 in 0..m {
            let orb3: HashSet<usize> = stab.iter().map(|&u| u * a3 % m).collect();
            if *orb3.iter().min().unwrap() == a3 { l3.push((a3, orb3.len())); }
        }
        out.push((a2, orb2.len(), l3));
    }
    out
}
struct Task { id: usize, v2: usize, v3: usize, w: u64, key: [(usize, usize); 3] }
fn tasks(pb: &Prob) -> Vec<Task> {
    let (cx, cy, ck) = (coord_tasks(pb.x), coord_tasks(pb.y), coord_tasks(pb.r));
    let mut v = Vec::new();
    for (x2, ox, lx) in &cx { for (y2, oy, ly) in &cy { for (k2, ok, lk) in &ck {
        for (x3, px) in lx { for (y3, py) in ly { for (k3, pk) in lk {
            let id = v.len();
            v.push(Task { id, v2: pb.id(*x2, *y2, *k2), v3: pb.id(*x3, *y3, *k3),
                w: (ox * oy * ok * px * py * pk) as u64,
                key: [(*x2, *x3), (*y2, *y3), (*k2, *k3)] });
        }}}
    }}}
    v
}
fn key_of(pb: &Prob, g2: usize, g3: usize) -> [(usize, usize); 3] {
    [canon_pair(pb.x, pb.gx[g2] as usize, pb.gx[g3] as usize),
     canon_pair(pb.y, pb.gy[g2] as usize, pb.gy[g3] as usize),
     canon_pair(pb.r, pb.gk[g2] as usize, pb.gk[g3] as usize)]
}

fn main() {
    let args: Vec<String> = std::env::args().collect();
    let num = |i: usize| -> usize { args[i].parse().unwrap() };
    let (n, p, a, q, b, r) = (num(1), num(2), num(3), num(4), num(5), num(6));
    let mut split = 2; let mut count = false; let mut threads = 1; let mut tlimit = 0.0f64;
    let mut ckpt: Option<String> = None; let mut witdir = ".".to_string(); let mut keys: Option<String> = None;
    let mut first = false; let mut listtasks = false; let mut order: Vec<usize> = Vec::new();
    let mut i = 7;
    while i < args.len() {
        match args[i].as_str() {
            "--split" => { split = args[i + 1].parse().unwrap(); i += 1; }
            "--count" => count = true,
            "--threads" => { threads = args[i + 1].parse().unwrap(); i += 1; }
            "--tlimit" => { tlimit = args[i + 1].parse().unwrap(); i += 1; }
            "--ckpt" => { ckpt = Some(args[i + 1].clone()); i += 1; }
            "--witdir" => { witdir = args[i + 1].clone(); i += 1; }
            "--keys" => { keys = Some(args[i + 1].clone()); i += 1; }
            "--first" => first = true,
            "--order" => { order = args[i + 1].split(',').map(|t| t.parse().unwrap()).collect(); i += 1; }
            "--listtasks" => listtasks = true,
            o => panic!("unknown option {}", o),
        }
        i += 1;
    }
    let pb = Arc::new(Prob::new(n, p, a, q, b, r, count, &order));
    eprintln!("branching order: {:?}", pb.primes);
    let mut tl: Vec<Task> = if split == 2 { tasks(&pb) } else {
        vec![Task { id: 0, v2: usize::MAX, v3: usize::MAX, w: 1, key: [(0, 0); 3] }] };
    let wsum: u64 = tl.iter().map(|t| t.w).sum();
    eprintln!("n={} G=Z{}xZ{}xZ{} |G|={} branched primes={} large={} tasks={} weight sum={} |G|^2={} {}",
        n, pb.x, pb.y, pb.r, pb.g, pb.primes.len(), pb.large.len(), tl.len(), wsum, pb.g * pb.g,
        if split != 2 || wsum == (pb.g * pb.g) as u64 { "OK" } else { "WEIGHT MISMATCH" });
    if listtasks { for t in &tl { println!("task {} {} {} weight {}", t.id, pb.fmt(t.v2), pb.fmt(t.v3), t.w); } return; }
    if let Some(kf) = keys {
        let want: HashSet<[(usize, usize); 3]> = BufReader::new(std::fs::File::open(kf).unwrap()).lines()
            .filter_map(|l| { let l = l.unwrap(); let w: Vec<&str> = l.split_whitespace().collect();
                if w.len() < 2 { None } else { Some(key_of(&pb, pb.parse(w[0]), pb.parse(w[1]))) } }).collect();
        tl.retain(|t| want.contains(&t.key));
        eprintln!("--keys: {} tasks selected (of {} keys)", tl.len(), want.len());
    }
    let mut done: HashSet<usize> = HashSet::new();
    if let Some(c) = &ckpt { if let Ok(f) = std::fs::File::open(c) {
        for l in BufReader::new(f).lines() { let l = l.unwrap(); let w: Vec<&str> = l.split_whitespace().collect();
            if w.len() > 4 && w[0] == "task" && w[4] == "done" { done.insert(w[1].parse().unwrap()); } } } }
    let pending: Vec<Task> = tl.into_iter().filter(|t| !done.contains(&t.id)).collect();
    eprintln!("pending tasks: {} (skipped {} done)", pending.len(), done.len());
    let pending = Arc::new(pending);
    let next = Arc::new(AtomicUsize::new(0)); let stop = Arc::new(AtomicBool::new(false));
    let out = Arc::new(Mutex::new((ckpt.map(|c| OpenOptions::new().create(true).append(true).open(c).unwrap()), 0u64, 0u64, 0usize, 0usize, 0usize)));
    // (file, weighted count, total nodes, sat tasks, unsat tasks, timeouts)
    let tstart = Instant::now();
    let mut hs = Vec::new();
    for _ in 0..threads {
        let (pb, pending, next, stop, out, witdir) = (pb.clone(), pending.clone(), next.clone(), stop.clone(), out.clone(), witdir.clone());
        hs.push(std::thread::spawn(move || {
            loop {
                if stop.load(Ordering::SeqCst) { break; }
                let ti = next.fetch_add(1, Ordering::SeqCst);
                if ti >= pending.len() { break; }
                let t = &pending[ti];
                let mut st = St::new(&pb, count, tlimit);
                if t.v2 == usize::MAX { st.run(&[]); } else { st.run(&[t.v2, t.v3]); }
                let el = st.t0.elapsed().as_secs_f64();
                let res = if st.timed_out { "notdone TIMEOUT" } else if count { "done COUNT" } else if st.found { "done SAT" } else { "done UNSAT" };
                if st.found {
                    match witness(&st, &pb) {
                        Ok(w) => {
                            let s: Vec<String> = w.iter().map(|(l, g)| format!("{}={}", l, pb.fmt(*g))).collect();
                            std::fs::write(format!("{}/wit_task_{}.txt", witdir, t.id), format!("{} {} {} {} {} {}\n{}\n", pb.n, pb.p, pb.a, pb.q, pb.b, pb.r, s.join(" "))).unwrap();
                        }
                        Err(e) => eprintln!("WITNESS ERROR task {}: {}", t.id, e),
                    }
                    if first { stop.store(true, Ordering::SeqCst); }
                }
                let s2 = if t.v2 == usize::MAX { "-".into() } else { pb.fmt(t.v2) };
                let s3 = if t.v3 == usize::MAX { "-".into() } else { pb.fmt(t.v3) };
                let line = format!("task {} {} {} {} nodes {} time {:.3} weight {}{}\n", t.id, s2, s3, res, st.nodes, el, t.w,
                    if count { format!(" count {}", st.count) } else { String::new() });
                let mut o = out.lock().unwrap();
                if let Some(f) = o.0.as_mut() { f.write_all(line.as_bytes()).unwrap(); f.flush().unwrap(); }
                o.1 += st.count * t.w; o.2 += st.nodes;
                if st.timed_out { o.5 += 1 } else if st.found { o.3 += 1 } else { o.4 += 1 }
                if el > 5.0 || st.found { print!("{}", line); }
            }
        }));
    }
    for h in hs { h.join().unwrap(); }
    let o = out.lock().unwrap();
    println!("SUMMARY tasks_run={} sat={} unsat_or_count={} timeout={} nodes={} wall={:.1}s", pending.len(), o.3, o.4, o.5, o.2, tstart.elapsed().as_secs_f64());
    if count { println!("WEIGHTED {}", o.1); }
}
