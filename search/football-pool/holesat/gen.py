"""Instance generator: K3(n,1) covering with prescribed uncovered set H.
Models: x_w (w in F_3^n) = 1 iff w in code.  Holes H: every word in B(h) forced 0.
Every word NOT in H must be covered (clause over the non-forced vars of B(w)).
(Note: neighbours of a hole are NOT holes; they still need covering, by words outside B(h).)
Cardinality: sum x <= M, via pysat CardEnc (encoding recorded in the cnf header comment).
Symmetry breaking: only canonical hole placement h1=0^n, h2=1^d 0^(n-d). No lex-leader."""
import itertools
from pysat.card import CardEnc, EncType

def words(n): return list(itertools.product(range(3), repeat=n))
def ball(w):
    yield w
    for i in range(len(w)):
        for a in range(3):
            if a != w[i]: yield w[:i]+(a,)+w[i+1:]

def holes_for(n, spec):
    """spec: 'none' | 'one' | 'd<k>'  (k=Hamming distance between the two holes)"""
    z = (0,)*n
    if spec == 'none': return []
    if spec == 'one': return [z]
    d = int(spec[1:]); return [z, (1,)*d + (0,)*(n-d)]

ENC = {'seq': EncType.seqcounter, 'tot': EncType.totalizer, 'card': EncType.cardnetwrk}
def build(n, M, spec, enc='seq'):
    W = words(n); idx = {w: i+1 for i, w in enumerate(W)}
    H = holes_for(n, spec); Hs = set(H)
    forced = set()
    for h in H: forced.update(ball(h))
    clauses = [[-idx[w]] for w in sorted(forced)]
    for w in W:
        if w in Hs: continue
        c = [idx[v] for v in ball(w) if v not in forced]
        clauses.append(c)          # empty clause => trivially UNSAT, left as is
    free = [idx[w] for w in W if w not in forced]
    card = CardEnc.atmost(lits=free, bound=M, top_id=len(W), encoding=ENC[enc])
    clauses += card.clauses
    return W, idx, H, clauses, card.nv

def write_cnf(path, clauses, nv, comment=''):
    with open(path, 'w') as f:
        if comment: f.write('c ' + comment + '\n')
        f.write(f'p cnf {nv} {len(clauses)}\n')
        for c in clauses: f.write(' '.join(map(str, c)) + ' 0\n')
