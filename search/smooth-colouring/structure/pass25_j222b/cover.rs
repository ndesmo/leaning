// cover.rs -- pass 25: an independent second solver for (J_{2,2,2}) written from the definition
//   find psi: primes <= n -> G = Z_{N1} x Z_{N2} x Z_{N3} (N_i = p_i^{e_i}), extended multiplicatively,
//   such that the translates psi(m) + Q (m = 1..n), Q = [0,w1) x [0,w2) x [0,w3), w_i = p_i^{e_i - 1},
//   are pairwise disjoint (then they tile G since n * |Q| = |G| when n = p1 p2 p3).
//
// Search (deliberately NOT prime-MRV):
//   task  : psi(2), psi(3) fixed to an orbit representative under U = prod (Z_{N_i})^* (see README).
//   phase1: the remaining primes l with l*l <= n, assigned in a STATIC DECREASING order
//           (13, 11, 7, 5 at n = 195), each by a full scan of G with fit/placement checks, plus a
//           coverability prune (every free cell lies in some free translate of Q).
//   phase2: primes l with l*l > n.  Every m <= n has at most one such prime, with exponent 1, so
//           psi(l s) = psi(l) + psi(s) with psi(s) already known.  This is an exact-cover problem:
//           pick the free cell c covered by the fewest free translates of Q, and branch on WHICH
//           (prime l, element l*s, cell offset q) covers c: psi(l) = c - q - psi(s).
//           Primes with the same k = floor(n/l) have identical constraint structure (element set
//           {l*1, .., l*k}) and are interchangeable; we branch only on the first unused prime of a
//           class (count mode multiplies by prod (class size)!).  --labeled disables this.
use std::collections::HashSet;
use std::fs::OpenOptions;
use std::io::{BufRead, BufReader, Write};
use std::sync::atomic::{AtomicUsize, Ordering};
use std::sync::{Arc, Mutex};
use std::time::Instant;

#[derive(Clone)]
struct Geo {
    p: [usize; 3],
    nn: [usize; 3],
    w: [usize; 3],
    size: usize,
    cs: Vec<[usize; 3]>,
}
impl Geo {
    #[inline]
    fn idx(&self, c: [usize; 3]) -> usize {
        (c[0] * self.nn[1] + c[1]) * self.nn[2] + c[2]
    }
    #[inline]
    fn add(&self, a: [usize; 3], b: [usize; 3]) -> [usize; 3] {
        let mut r = [0; 3];
        for i in 0..3 {
            let s = a[i] + b[i];
            r[i] = if s >= self.nn[i] { s - self.nn[i] } else { s };
        }
        r
    }
    #[inline]
    fn sub(&self, a: [usize; 3], b: [usize; 3]) -> [usize; 3] {
        let mut r = [0; 3];
        for i in 0..3 {
            r[i] = (a[i] + self.nn[i] - b[i]) % self.nn[i];
        }
        r
    }
    fn mul(&self, e: usize, a: [usize; 3]) -> [usize; 3] {
        [(e * a[0]) % self.nn[0], (e * a[1]) % self.nn[1], (e * a[2]) % self.nn[2]]
    }
    fn coord(&self, i: usize) -> [usize; 3] {
        self.cs[i]
    }
    fn coord0(&self, i: usize) -> [usize; 3] {
        let z = i % self.nn[2];
        let y = (i / self.nn[2]) % self.nn[1];
        let x = i / (self.nn[2] * self.nn[1]);
        [x, y, z]
    }
}

fn primes_upto(n: usize) -> Vec<usize> {
    (2..=n).filter(|&k| (2..k).take_while(|d| d * d <= k).all(|d| k % d != 0)).collect()
}
fn factor(mut m: usize) -> Vec<(usize, usize)> {
    let mut f = vec![];
    let mut d = 2;
    while d * d <= m {
        if m % d == 0 {
            let mut e = 0;
            while m % d == 0 {
                m /= d;
                e += 1;
            }
            f.push((d, e));
        }
        d += 1;
    }
    if m > 1 {
        f.push((m, 1));
    }
    f
}

// erosion along one axis: out[i] = AND_{d<w} b[i + d*stride] (cyclic, within the axis line)
fn erode_axis(g: &Geo, b: &[u8], axis: usize, out: &mut [u8]) {
    let len = g.nn[axis];
    let w = g.w[axis];
    let stride = match axis { 0 => g.nn[1] * g.nn[2], 1 => g.nn[2], _ => 1 };
    if w == 1 {
        out.copy_from_slice(b);
        return;
    }
    // iterate over lines: all base indices with coordinate[axis] == 0
    for base in 0..g.size {
        let c = g.coord(base);
        if c[axis] != 0 {
            continue;
        }
        let mut z0 = usize::MAX;
        for t in 0..len {
            if b[base + t * stride] == 0 {
                z0 = t;
                break;
            }
        }
        if z0 == usize::MAX {
            for t in 0..len {
                out[base + t * stride] = 1;
            }
            continue;
        }
        let mut run = 0usize;
        for k in 0..len {
            let t = (z0 + len - k) % len;
            if b[base + t * stride] == 0 { run = 0; } else { run += 1; }
            out[base + t * stride] = (run >= w) as u8;
        }
    }
}
// box-sum along one axis: out[i] = sum_{d<w} b[i - d*stride]
fn boxsum_axis(g: &Geo, b: &[u32], axis: usize, out: &mut [u32]) {
    let len = g.nn[axis];
    let w = g.w[axis];
    let stride = match axis { 0 => g.nn[1] * g.nn[2], 1 => g.nn[2], _ => 1 };
    if w == 1 {
        out.copy_from_slice(b);
        return;
    }
    for base in 0..g.size {
        let c = g.coord(base);
        if c[axis] != 0 {
            continue;
        }
        let mut s: u32 = 0;
        for d in 0..w {
            s += b[base + ((len - d) % len) * stride] as u32;
        }
        out[base] = s;
        for t in 1..len {
            s += b[base + t * stride] as u32;
            s -= b[base + ((t + len - w) % len) * stride] as u32;
            out[base + t * stride] = s;
        }
    }
}

struct Problem {
    n: usize,
    g: Geo,
    primes: Vec<usize>,
    task_primes: Vec<usize>,        // primes fixed by the task (empty for split 0)
    p1: Vec<usize>,                 // phase-1 primes in branching order
    p1_elems: Vec<Vec<(usize, usize)>>, // for step k: (m, exponent of p1[k] in m) placed at that step
    init_elems: Vec<usize>,         // elements determined by the task primes alone (incl. 1)
    classes: Vec<(usize, Vec<usize>)>, // phase-2 classes: (k = n/l, primes)
    labeled: bool,
}

impl Problem {
    fn new(n: usize, g: Geo, split: usize, labeled: bool) -> Problem {
        let primes = primes_upto(n);
        let task_primes: Vec<usize> = if split == 2 { vec![2, 3] } else { vec![] };
        let mut p1: Vec<usize> = primes.iter().cloned().filter(|&l| l * l <= n && !task_primes.contains(&l)).collect();
        p1.sort(); // increasing (default; decreasing via COVER_P1DEC was much slower, see README)
        if std::env::var("COVER_P1DEC").is_ok() { p1.reverse(); }
        let mut order: Vec<usize> = task_primes.clone();
        order.extend(p1.iter().cloned());
        let pos = |l: usize| order.iter().position(|&x| x == l);
        let mut init_elems = vec![];
        let mut p1_elems: Vec<Vec<(usize, usize)>> = vec![vec![]; p1.len()];
        for m in 1..=n {
            let f = factor(m);
            if f.iter().any(|&(l, _)| pos(l).is_none()) {
                continue; // has a phase-2 prime
            }
            let last = f.iter().map(|&(l, _)| pos(l).unwrap()).max();
            match last {
                None => init_elems.push(m),
                Some(k) if k < task_primes.len() => init_elems.push(m),
                Some(k) => {
                    let l = order[k];
                    let e = f.iter().find(|&&(x, _)| x == l).unwrap().1;
                    p1_elems[k - task_primes.len()].push((m, e));
                }
            }
        }
        let mut classes: Vec<(usize, Vec<usize>)> = vec![];
        for &l in primes.iter() {
            if pos(l).is_some() {
                continue;
            }
            assert!(l * l > n);
            let k = n / l;
            match classes.iter_mut().find(|c| c.0 == k) {
                Some(c) => c.1.push(l),
                None => classes.push((k, vec![l])),
            }
        }
        // sanity: every m <= n accounted for exactly once
        let mut tot = init_elems.len() + p1_elems.iter().map(|v| v.len()).sum::<usize>();
        for (k, ps) in classes.iter() {
            tot += k * ps.len();
        }
        assert_eq!(tot, n, "element schedule does not cover 1..n");
        Problem { n, g, primes, task_primes, p1, p1_elems, init_elems, classes, labeled }
    }
}

struct Search<'a> {
    pr: &'a Problem,
    occ: Vec<u8>,
    psi: Vec<Option<[usize; 3]>>, // indexed by prime value
    nodes: u64,
    count: u128,
    count_mode: bool,
    found: bool,
    start: Instant,
    tlimit: f64,
    timeout: bool,
    wit: Vec<Option<[usize; 3]>>,
    n1: u64, n2: u64, leaves1: u64, maxd2: usize, primecols: bool, fwd: bool, fixv: Vec<Option<[usize; 3]>>,
}

impl<'a> Search<'a> {
    fn psi_of(&self, m: usize) -> [usize; 3] {
        let mut r = [0; 3];
        for (l, e) in factor(m) {
            let v = self.psi[l].expect("psi undefined");
            r = self.pr.g.add(r, self.pr.g.mul(e, v));
        }
        r
    }
    // place brick at a; returns false (and leaves occ unchanged) on overlap
    fn place(&mut self, a: [usize; 3]) -> bool {
        let g = &self.pr.g;
        let mut cells = Vec::with_capacity(g.w[0] * g.w[1] * g.w[2]);
        for dx in 0..g.w[0] {
            for dy in 0..g.w[1] {
                for dz in 0..g.w[2] {
                    let i = g.idx(g.add(a, [dx, dy, dz]));
                    if self.occ[i] != 0 {
                        for &j in cells.iter() { self.occ[j] = 0; }
                        return false;
                    }
                    self.occ[i] = 1;
                    cells.push(i);
                }
            }
        }
        true
    }
    fn unplace(&mut self, a: [usize; 3]) {
        let g = &self.pr.g;
        for dx in 0..g.w[0] {
            for dy in 0..g.w[1] {
                for dz in 0..g.w[2] {
                    let i = g.idx(g.add(a, [dx, dy, dz]));
                    debug_assert!(self.occ[i] == 1);
                    self.occ[i] = 0;
                }
            }
        }
    }
    // place a list of bricks; all-or-nothing
    fn place_all(&mut self, v: &[[usize; 3]]) -> bool {
        for k in 0..v.len() {
            if !self.place(v[k]) {
                for j in 0..k { self.unplace(v[j]); }
                return false;
            }
        }
        true
    }
    fn unplace_all(&mut self, v: &[[usize; 3]]) {
        for a in v { self.unplace(*a); }
    }
    // F[a] = 1 iff a + Q lies in free cells
    fn fits(&self) -> Vec<u8> {
        let g = &self.pr.g;
        let free: Vec<u8> = self.occ.iter().map(|&o| (o == 0) as u8).collect();
        let mut t1 = vec![0u8; g.size];
        let mut t2 = vec![0u8; g.size];
        erode_axis(g, &free, 2, &mut t1);
        erode_axis(g, &t1, 1, &mut t2);
        erode_axis(g, &t2, 0, &mut t1);
        t1
    }
    // cov[c] = number of a with F[a] and c in a + Q
    fn coverage(&self, f: &[u8]) -> Vec<u32> {
        let g = &self.pr.g;
        let b: Vec<u32> = f.iter().map(|&x| x as u32).collect();
        self.boxsum(b)
    }
    fn boxsum(&self, b: Vec<u32>) -> Vec<u32> {
        let g = &self.pr.g;
        let mut t1 = vec![0u32; g.size];
        let mut t2 = vec![0u32; g.size];
        boxsum_axis(g, &b, 2, &mut t1);
        boxsum_axis(g, &t1, 1, &mut t2);
        boxsum_axis(g, &t2, 0, &mut t1);
        t1
    }
    fn stop(&self) -> bool {
        self.timeout || (self.found && !self.count_mode)
    }
    fn tick(&mut self) {
        self.nodes += 1;
        if self.tlimit > 0.0 && self.nodes % 64 == 0 && self.start.elapsed().as_secs_f64() > self.tlimit {
            self.timeout = true;
        }
    }

    fn phase1(&mut self, k: usize) {
        if self.stop() { return; }
        self.tick(); self.n1 += 1;
        if k == self.pr.p1.len() {
            self.leaves1 += 1;
            let mult: u128 = if self.pr.labeled { 1 } else {
                self.pr.classes.iter().map(|c| (1..=c.1.len() as u128).product::<u128>()).product()
            };
            let before = self.count;
            let mut next = vec![0usize; self.pr.classes.len()];
            let mut used: Vec<Vec<bool>> = self.pr.classes.iter().map(|c| vec![false; c.1.len()]).collect();
            self.phase2(&mut next, &mut used);
            if self.count_mode {
                self.count = before + (self.count - before) * mult;
            }
            return;
        }
        let pr = self.pr; let g = &pr.g;
        let f = self.fits();
        // coverability prune
        let cov = self.coverage(&f);
        for i in 0..g.size {
            if self.occ[i] == 0 && cov[i] == 0 { return; }
        }
        // forward check: every unassigned prime (phase-2 primes per class) must keep enough values v
        // with e*v + psi(s) + Q free for all of its elements l^e s whose cofactor s is already known.
        if self.fwd {
            let mut cand: Vec<(usize, usize)> = self.pr.p1[k..].iter().map(|&l| (l, 1)).collect();
            for (_, ps) in self.pr.classes.iter() { cand.push((ps[0], ps.len())); }
            for &(l, need) in cand.iter() {
                let mut el: Vec<(usize, [usize; 3])> = vec![];
                let mut pw = l; let mut e = 1;
                while pw <= self.pr.n {
                    for s in 1..=self.pr.n / pw {
                        if s % l == 0 { continue; }
                        if factor(s).iter().all(|&(x, _)| self.psi[x].is_some()) { el.push((e, self.psi_of(s))); }
                    }
                    pw *= l; e += 1;
                }
                let mut got = 0;
                for vi in 0..g.size {
                    let v = g.coord(vi);
                    if el.iter().all(|&(e, s)| f[g.idx(g.add(g.mul(e, v), s))] != 0) { got += 1; if got >= need { break; } }
                }
                if got < need { return; }
            }
        }
        let l = self.pr.p1[k];
        let elems: Vec<(usize, usize, [usize; 3])> = self.pr.p1_elems[k].iter().map(|&(m, e)| {
            let mut s = m; for _ in 0..e { s /= l; }
            (m, e, self.psi_of(s))
        }).collect();
        for vi in 0..g.size {
            if self.stop() { return; }
            let v = g.coord(vi);
            if let Some(fv) = self.fixv[l] { if fv != v { continue; } }
            let mut ok = true;
            let mut bricks = Vec::with_capacity(elems.len());
            for &(_, e, s) in elems.iter() {
                let a = g.add(g.mul(e, v), s);
                if f[g.idx(a)] == 0 { ok = false; break; }
                bricks.push(a);
            }
            if !ok { continue; }
            if !self.place_all(&bricks) { continue; }
            self.psi[l] = Some(v);
            self.phase1(k + 1);
            self.psi[l] = None;
            self.unplace_all(&bricks);
        }
    }

    fn phase2(&mut self, next: &mut Vec<usize>, used: &mut Vec<Vec<bool>>) {
        if self.stop() { return; }
        self.tick();
        let pr = self.pr; let g = &pr.g;
        let nclass = self.pr.classes.len();
        let remaining: usize = (0..nclass).map(|c| self.pr.classes[c].1.len() - next[c]).sum();
        self.n2 += 1;
        let depth: usize = next.iter().sum(); if depth > self.maxd2 { self.maxd2 = depth; }
        if remaining == 0 {
            assert!(self.occ.iter().all(|&o| o == 1), "all primes placed but G not covered");
            if !self.found { self.wit = self.psi.clone(); } self.found = true;
            self.count += 1;
            return;
        }
        let f = self.fits();
        // exact option counts: real[c] = number of (class, value v, element s) with v feasible for the
        // class (every element brick v + psi(s) + Q free) and c in v + psi(s) + Q.  (times #labels)
        let mut acc = vec![0u32; g.size];
        let mut dsize = vec![u32::MAX; nclass];
        let mut doms: Vec<Option<Vec<u8>>> = vec![None; nclass];
        let mut offsv: Vec<Vec<[usize; 3]>> = vec![vec![]; nclass];
        for ci in 0..nclass {
            let (kk, ref ps) = self.pr.classes[ci];
            if next[ci] == ps.len() { continue; }
            let offs: Vec<[usize; 3]> = (1..=kk).map(|s| self.psi_of(s)).collect();
            let mut dom = vec![0u8; g.size];
            let mut any = false;
            for vi in 0..g.size {
                let v = g.coord(vi);
                if offs.iter().all(|&o| f[g.idx(g.add(v, o))] != 0) { dom[vi] = 1; any = true; }
            }
            if !any { return; } // this prime has no feasible value
            let mult = if self.pr.labeled { (ps.len() - next[ci]) as u32 } else { 1 };
            let mut dsz = 0u32;
            for vi in 0..g.size {
                if dom[vi] == 0 { continue; }
                let v = g.coord(vi);
                dsz += 1;
                for &o in offs.iter() { acc[g.idx(g.add(v, o))] += mult; }
            }
            dsize[ci] = dsz;
            if (dsz as usize) < ps.len() - next[ci] { return; } // distinct primes of a class need distinct values
            doms[ci] = Some(dom);
            offsv[ci] = offs;
        }
        let real = self.boxsum(acc); // linear, so one box-sum for all classes
        let mut best = u32::MAX;
        let mut bc = 0;
        for i in 0..g.size {
            if self.occ[i] == 0 && real[i] < best {
                best = real[i];
                bc = i;
                if best == 0 { return; }
            }
        }
        let c = g.coord(bc);
        // options: (class, prime index in class, v)
        let mut opts: Vec<(usize, usize, [usize; 3])> = vec![];
        let mut pcol = usize::MAX;
        if !self.pr.labeled && self.primecols {
            for ci in 0..nclass {
                if self.pr.classes[ci].1.len() - next[ci] == 1 && dsize[ci] < best { best = dsize[ci]; pcol = ci; }
            }
        }
        if pcol != usize::MAX {
            let dom = doms[pcol].as_ref().unwrap();
            for vi in 0..g.size { if dom[vi] != 0 { opts.push((pcol, next[pcol], g.coord(vi))); } }
        }
        for ci in 0..nclass {
            if pcol != usize::MAX { break; }
            let (kk, ref ps) = self.pr.classes[ci];
            if next[ci] == ps.len() { continue; }
            let dom = doms[ci].as_ref().unwrap();
            let offs = &offsv[ci];
            let labels: Vec<usize> = if self.pr.labeled {
                (0..ps.len()).filter(|&j| !used[ci][j]).collect()
            } else { vec![next[ci]] };
            let mut seen: HashSet<usize> = HashSet::new();
            for si in 0..kk {
                for dx in 0..g.w[0] { for dy in 0..g.w[1] { for dz in 0..g.w[2] {
                    let a = g.sub(c, [dx, dy, dz]); // brick corner of element l*(si+1)
                    let v = g.sub(a, offs[si]);
                    let vi = g.idx(v);
                    if dom[vi] == 0 || seen.contains(&vi) { continue; }
                    seen.insert(vi);
                    for &lab in labels.iter() { opts.push((ci, lab, v)); }
                }}}
            }
        }
        for (ci, lab, v) in opts {
            if self.stop() { return; }
            let kk = self.pr.classes[ci].0;
            let l = self.pr.classes[ci].1[lab];
            let bricks: Vec<[usize; 3]> = (1..=kk).map(|s| g.add(v, self.psi_of(s))).collect();
            if !self.place_all(&bricks) { continue; }
            self.psi[l] = Some(v);
            if self.pr.labeled { used[ci][lab] = true; next[ci] += 1; } else { next[ci] += 1; }
            self.phase2(next, used);
            if self.pr.labeled { used[ci][lab] = false; }
            next[ci] -= 1;
            self.psi[l] = None;
            self.unplace_all(&bricks);
        }
    }
}

// ---- orbits of pairs (a, b) in Z_N^2 under multiplication by units of Z_N ----
fn gcd(a: usize, b: usize) -> usize { if b == 0 { a } else { gcd(b, a % b) } }
fn pair_orbits(nn: usize) -> Vec<((usize, usize), usize)> {
    let units: Vec<usize> = (1..=nn).filter(|&u| gcd(u % nn, nn) == 1).map(|u| u % nn).collect();
    let units = if nn == 1 { vec![0] } else { units };
    let mut seen = vec![false; nn * nn];
    let mut out = vec![];
    for a in 0..nn {
        for b in 0..nn {
            if seen[a * nn + b] { continue; }
            let mut orb = HashSet::new();
            for &u in units.iter() {
                let p = ((u * a) % nn, (u * b) % nn);
                orb.insert(p.0 * nn + p.1);
            }
            for &x in orb.iter() { seen[x] = true; }
            // representative = lexicographically smallest, which is (a,b) itself since we scan in order
            out.push(((a, b), orb.len()));
        }
    }
    out
}
fn canon_pair(nn: usize, a: usize, b: usize) -> (usize, usize) {
    let mut best = (a % nn.max(1), b % nn.max(1));
    for u in 1..nn {
        if gcd(u, nn) != 1 { continue; }
        let p = ((u * a) % nn, (u * b) % nn);
        if p < best { best = p; }
    }
    best
}

struct Task { id: usize, p2: [usize; 3], p3: [usize; 3], weight: u128 }

fn make_tasks(g: &Geo, split: usize) -> Vec<Task> {
    if split == 0 {
        return vec![Task { id: 0, p2: [0; 3], p3: [0; 3], weight: 1 }];
    }
    let o: Vec<Vec<((usize, usize), usize)>> = (0..3).map(|i| pair_orbits(g.nn[i])).collect();
    let mut tasks = vec![];
    let mut id = 0;
    for a in o[0].iter() { for b in o[1].iter() { for c in o[2].iter() {
        tasks.push(Task { id, p2: [a.0 .0, b.0 .0, c.0 .0], p3: [a.0 .1, b.0 .1, c.0 .1],
                          weight: (a.1 * b.1 * c.1) as u128 });
        id += 1;
    }}}
    tasks
}

fn fmt(c: [usize; 3]) -> String { format!("{},{},{}", c[0], c[1], c[2]) }

fn run_task<'a>(pr: &'a Problem, t: &Task, count_mode: bool, tlimit: f64) -> (Search<'a>, f64) {
    let mut s = Search {
        pr, occ: vec![0; pr.g.size], psi: vec![None; pr.n + 1], nodes: 0, count: 0, count_mode,
        found: false, start: Instant::now(), tlimit, timeout: false, wit: vec![], n1: 0, n2: 0, leaves1: 0, maxd2: 0, primecols: std::env::var("COVER_NOPRIMECOLS").is_err(), fwd: std::env::var("COVER_NOFWD").is_err(),
        fixv: { let mut fx = vec![None; pr.n + 1];
                // COVER_FIX="5=x,y,z;7=x,y,z" restricts phase-1 primes (positive-control testing only)
                if let Ok(s) = std::env::var("COVER_FIX") { for t in s.split(';') { let (a, b) = t.split_once('=').unwrap();
                    let c: Vec<usize> = b.split(',').map(|x| x.parse().unwrap()).collect();
                    fx[a.parse::<usize>().unwrap()] = Some([c[0], c[1], c[2]]); } }
                fx },
    };
    if !pr.task_primes.is_empty() {
        s.psi[2] = Some(t.p2);
        s.psi[3] = Some(t.p3);
    }
    let bricks: Vec<[usize; 3]> = pr.init_elems.iter().map(|&m| s.psi_of(m)).collect();
    if s.place_all(&bricks) {
        s.phase1(0);
    }
    let el = s.start.elapsed().as_secs_f64();
    (s, el)
}

fn main() {
    let a: Vec<String> = std::env::args().collect();
    if a.len() < 8 {
        eprintln!("usage: cover n p ea q eb r ec [--split 0|2] [--count] [--labeled] [--threads T] [--tlimit S] [--ckpt F] [--witdir D] [--ids F] [--list] [--only ID] [--map F]");
        std::process::exit(1);
    }
    let n: usize = a[1].parse().unwrap();
    let pp = [a[2].parse::<usize>().unwrap(), a[4].parse::<usize>().unwrap(), a[6].parse::<usize>().unwrap()];
    let ee = [a[3].parse::<u32>().unwrap(), a[5].parse::<u32>().unwrap(), a[7].parse::<u32>().unwrap()];
    let nn = [pp[0].pow(ee[0]), pp[1].pow(ee[1]), pp[2].pow(ee[2])];
    let w = [nn[0] / pp[0], nn[1] / pp[1], nn[2] / pp[2]];
    assert_eq!(n, pp[0] * pp[1] * pp[2], "need n = p q r");
    let mut g = Geo { p: pp, nn, w, size: nn[0] * nn[1] * nn[2], cs: vec![] };
    g.cs = (0..g.size).map(|i| g.coord0(i)).collect();
    let _ = g.p;
    let mut split = 2; let mut count = false; let mut labeled = false; let mut threads = 1;
    let mut tlimit = 0.0; let mut ckpt: Option<String> = None; let mut witdir = ".".to_string();
    let mut ids: Option<String> = None; let mut list = false; let mut only: Option<usize> = None;
    let mut map: Option<String> = None;
    let mut i = 8;
    while i < a.len() {
        match a[i].as_str() {
            "--split" => { split = a[i + 1].parse().unwrap(); i += 1; }
            "--count" => count = true,
            "--labeled" => labeled = true,
            "--threads" => { threads = a[i + 1].parse().unwrap(); i += 1; }
            "--tlimit" => { tlimit = a[i + 1].parse().unwrap(); i += 1; }
            "--ckpt" => { ckpt = Some(a[i + 1].clone()); i += 1; }
            "--witdir" => { witdir = a[i + 1].clone(); i += 1; }
            "--ids" => { ids = Some(a[i + 1].clone()); i += 1; }
            "--only" => { only = Some(a[i + 1].parse().unwrap()); i += 1; }
            "--list" => list = true,
            "--map" => { map = Some(a[i + 1].clone()); i += 1; }
            x => panic!("unknown arg {}", x),
        }
        i += 1;
    }
    let pr = Arc::new(Problem::new(n, g.clone(), split, labeled));
    let tasks = make_tasks(&g, split);
    let wsum: u128 = tasks.iter().map(|t| t.weight).sum();
    eprintln!("n={} G=Z{}xZ{}xZ{} Q={}x{}x{} tasks={} weight-sum={} (|G|^2={}) phase1={:?} classes={:?}",
        n, nn[0], nn[1], nn[2], w[0], w[1], w[2], tasks.len(), wsum, g.size * g.size, pr.p1,
        pr.classes.iter().map(|c| (c.0, c.1.len())).collect::<Vec<_>>());
    if split == 2 { assert_eq!(wsum, (g.size * g.size) as u128); }
    if list {
        for t in tasks.iter() { println!("task {} {} {} weight {}", t.id, fmt(t.p2), fmt(t.p3), t.weight); }
        return;
    }
    if let Some(mf) = map {
        // map lines "task ID x,y,z x,y,z ..." of another program to our task ids
        let mut lookup = std::collections::HashMap::new();
        for t in tasks.iter() { lookup.insert((t.p2, t.p3), (t.id, t.weight)); }
        for line in BufReader::new(std::fs::File::open(mf).unwrap()).lines() {
            let line = line.unwrap();
            let f: Vec<&str> = line.split_whitespace().collect();
            if f.len() < 4 || f[0] != "task" { continue; }
            let pa: Vec<usize> = f[2].split(',').map(|x| x.parse().unwrap()).collect();
            let pb: Vec<usize> = f[3].split(',').map(|x| x.parse().unwrap()).collect();
            let mut r2 = [0; 3]; let mut r3 = [0; 3];
            for k in 0..3 { let c = canon_pair(nn[k], pa[k], pb[k]); r2[k] = c.0; r3[k] = c.1; }
            let (id, wt) = lookup[&(r2, r3)];
            println!("{} {} {}", f[1], id, wt);
        }
        return;
    }
    let mut todo: Vec<usize> = match (&ids, only) {
        (_, Some(o)) => vec![o],
        (Some(f), _) => BufReader::new(std::fs::File::open(f).unwrap()).lines()
            .map(|l| l.unwrap().trim().parse().unwrap()).collect(),
        _ => (0..tasks.len()).collect(),
    };
    let mut done: HashSet<usize> = HashSet::new();
    if let Some(cf) = &ckpt {
        if let Ok(fh) = std::fs::File::open(cf) {
            for line in BufReader::new(fh).lines() {
                let line = line.unwrap();
                let f: Vec<&str> = line.split_whitespace().collect();
                if f.len() > 5 && f[0] == "task" && f[4] == "done" { done.insert(f[1].parse().unwrap()); }
            }
        }
    }
    todo.retain(|t| !done.contains(t));
    eprintln!("todo {} tasks ({} already done in ckpt)", todo.len(), done.len());
    let tasks = Arc::new(tasks);
    let todo = Arc::new(todo);
    let next = Arc::new(AtomicUsize::new(0));
    let out: Arc<Mutex<Option<std::fs::File>>> = Arc::new(Mutex::new(ckpt.as_ref().map(|f|
        OpenOptions::new().create(true).append(true).open(f).unwrap())));
    let totals = Arc::new(Mutex::new((0u128, 0usize, 0usize, 0usize))); // weighted count, sat, unsat, timeout
    let mut hs = vec![];
    for _ in 0..threads {
        let (pr, tasks, todo, next, out, totals, witdir) =
            (pr.clone(), tasks.clone(), todo.clone(), next.clone(), out.clone(), totals.clone(), witdir.clone());
        hs.push(std::thread::spawn(move || loop {
            let k = next.fetch_add(1, Ordering::SeqCst);
            if k >= todo.len() { break; }
            let t = &tasks[todo[k]];
            let (s, el) = run_task(&pr, t, count, tlimit);
            let status = if s.timeout { "notdone TIMEOUT".to_string() }
                else if count { format!("done COUNT {}", s.count) }
                else if s.found { "done SAT".to_string() } else { "done UNSAT".to_string() };
            let line = format!("task {} {} {} {} nodes {} time {:.3} weight {} p1nodes {} p1leaves {} p2nodes {} p2maxdepth {}\n",
                t.id, fmt(t.p2), fmt(t.p3), status, s.nodes, el, t.weight, s.n1, s.leaves1, s.n2, s.maxd2);
            if s.found && !count {
                let mut wtxt = format!("{} {} {} {} {} {} {}\n", pr.n, pr.g.p[0], ee[0], pr.g.p[1], ee[1], pr.g.p[2], ee[2]);
                let parts: Vec<String> = pr.primes.iter().map(|&l| format!("{}={}", l, fmt(s.wit[l].unwrap()))).collect();
                wtxt.push_str(&parts.join(" ")); wtxt.push('\n');
                std::fs::write(format!("{}/wit_task_{}.txt", witdir, t.id), wtxt).unwrap();
            }
            {
                let mut tt = totals.lock().unwrap();
                if s.timeout { tt.3 += 1 } else if count { tt.0 += s.count * t.weight }
                else if s.found { tt.1 += 1 } else { tt.2 += 1 }
            }
            let mut o = out.lock().unwrap();
            match o.as_mut() { Some(f) => { f.write_all(line.as_bytes()).unwrap(); f.flush().unwrap(); }
                               None => { print!("{}", line); } }
        }));
    }
    for h in hs { h.join().unwrap(); }
    let tt = totals.lock().unwrap();
    if count { println!("WEIGHTED TOTAL {}", tt.0); }
    println!("SUMMARY sat {} unsat {} timeout {}", tt.1, tt.2, tt.3);
}
