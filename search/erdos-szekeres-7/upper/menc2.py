"""menc2: menc.build plus Schroeder Ferrers-state redundant clauses and sound reflection breaking.

All added clauses are consequences of the definitions (a real x-sorted point set, with its
orientation signotope S, satisfies them, with auxiliary variables defined functionally):
  A[u,v,r] (r=1..R, R=b-2): longest cup ending exactly with the pair (u,v) has length >= r+1.
      A[u,v,1]=True; A[u,v,r] <=> OR_{t<u} (S(t,u,v) & A[t,u,r-1])   (r>=2).
  B[u,v,s] (s=1..Q, Q=a-2): same for caps (cap triple = not S).
  d(u,v)=(r,s) with r,s the exact maxima (A true up to r, false at r+1).
  G[v][i][j] <=> OR_{u<v} (A[u,v,i] & B[u,v,j])   i.e. cell (i,j) lies in F(v) = down-closure of {d(u,v)}.
  Lemma 5.1: d(u,v) not in F(u).  Proof: if t<u had d(t,u)>=d(u,v) coordinatewise then, depending on
      the orientation of (t,u,v), a cup (resp. cap) ending at (t,u) of length r+1 (resp. s+1) extends
      to one ending at (u,v) of length r+2 (resp. s+2), contradicting exactness.
  Hence F(v) is not a subset of F(u) for u<v (cell d(u,v)); in particular states are distinct.
  Also: F(v) down-closed; F(0) empty; F(v) contains (1,1) for v>=1.
Reflection (symmetry=True): x -> -x maps a point set to one with reversed order; cups stay cups
(the middle point stays below the chord), caps stay caps, convex n-gons stay convex. So S' with
S'(i,j,k)=S(N-1-k,N-1-j,N-1-i) satisfies the same constraints for ANY (a,b) (it is asymmetric
only under the cup<->cap swap, which we do not use). Lex-leader for the order-2 group: we impose
(S(t_1),..,S(t_m)) <=lex (S(r t_1),..,S(r t_m)) on a prefix of triples; a prefix of a lex-leader
constraint is implied by the full one, and one of {S, S'} always satisfies the full one, so sound.
"""
import itertools
from menc import build


def build2(N, n, a, b, mode='M', states=True, sym=0):
    nv0, cls, S = build(N, n, a, b, mode, False)
    nv = [nv0]

    def new():
        nv[0] += 1
        return nv[0]
    if states:
        R, Q = b - 2, a - 2
        A, B = {}, {}
        for u, v in itertools.combinations(range(N), 2):
            for r in range(1, R + 1):
                A[(u, v, r)] = new()
            for s in range(1, Q + 1):
                B[(u, v, s)] = new()
            cls.append([A[(u, v, 1)]])
            cls.append([B[(u, v, 1)]])
        for (u, v, r), x in A.items():
            if r == 1:
                continue
            terms = []
            for t in range(u):
                if r == 2:
                    # t,u,v cup suffices
                    cls.append([-S[(t, u, v)], x])
                    terms.append(S[(t, u, v)])
                else:
                    y = new()
                    cls += [[-y, S[(t, u, v)]], [-y, A[(t, u, r - 1)]], [y, -S[(t, u, v)], -A[(t, u, r - 1)]]]
                    cls.append([-y, x])
                    terms.append(y)
            cls.append([-x] + terms)
        for (u, v, r), x in B.items():
            if r == 1:
                continue
            terms = []
            for t in range(u):
                if r == 2:
                    cls.append([S[(t, u, v)], x])
                    terms.append(-S[(t, u, v)])
                else:
                    y = new()
                    cls += [[-y, -S[(t, u, v)]], [-y, B[(t, u, r - 1)]], [y, S[(t, u, v)], -B[(t, u, r - 1)]]]
                    cls.append([-y, x])
                    terms.append(y)
            cls.append([-x] + terms)
        G = {}
        for v in range(N):
            for i in range(1, R + 1):
                for j in range(1, Q + 1):
                    G[(v, i, j)] = new()
        for v in range(N):
            for i in range(1, R + 1):
                for j in range(1, Q + 1):
                    g = G[(v, i, j)]
                    terms = []
                    for u in range(v):
                        p = new()
                        cls += [[-p, A[(u, v, i)]], [-p, B[(u, v, j)]], [p, -A[(u, v, i)], -B[(u, v, j)]]]
                        cls.append([-p, g])
                        terms.append(p)
                    cls.append([-g] + terms)  # v=0 -> g false
                    if i > 1:
                        cls.append([-g, G[(v, i - 1, j)]])
                    if j > 1:
                        cls.append([-g, G[(v, i, j - 1)]])
            if v >= 1:
                cls.append([G[(v, 1, 1)]])
        for u, v in itertools.combinations(range(N), 2):
            for r in range(1, R + 1):
                for s in range(1, Q + 1):
                    c = [-A[(u, v, r)], -B[(u, v, s)], -G[(u, r, s)]]
                    if r < R:
                        c.append(A[(u, v, r + 1)])
                    if s < Q:
                        c.append(B[(u, v, s + 1)])
                    cls.append(c)
            ds = []
            for i in range(1, R + 1):
                for j in range(1, Q + 1):
                    d = new()
                    cls += [[-d, G[(v, i, j)]], [-d, -G[(u, i, j)]]]
                    ds.append(d)
            cls.append(ds)
    if sym:
        tr = list(itertools.combinations(range(N), 3))[:sym]
        pairs = [(S[t], S[(N - 1 - t[2], N - 1 - t[1], N - 1 - t[0])]) for t in tr]
        # lex: x_1<=y_1 ; (x_1=y_1)->x_2<=y_2 ; ...  using equality-prefix aux e_k
        prev = None
        for x, y in pairs:
            if x == y:
                continue
            base = [] if prev is None else [-prev]
            cls.append(base + [-x, y])
            e = new()
            # e <= prev & (x==y)
            cls.append([-e, x, -y]); cls.append([-e, -x, y])
            if prev is not None:
                cls.append([-e, prev])
            # (prefix equal) -> e : needed only in direction e true when equal
            cls.append(base + [x, y, e]); cls.append(base + [-x, -y, e])
            prev = e
    return nv[0], cls, S
