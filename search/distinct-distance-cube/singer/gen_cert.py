from cyc import *
out = open("certs_algebraic.txt", "w")
for q in [3,5,7,9,11,13,17,19,23,25,27,29,31,37,41,43,47,49]:
    A, M = bose(q); assert is_sidon_mod(A, M)
    P = to_points(A, M); out.write(f"bose_q{q} {len(A)} {M//2} {' '.join(P)}\n")
for p in [5,7,11,13,17,19,23,29,31]:
    A, M = ruzsa(p); assert is_sidon_mod(A, M)
    P = to_points(A, M); out.write(f"ruzsa_p{p} {len(A)} {M//2} {' '.join(P)}\n")
for A, M in [([0,1,4,6],14), ([0,1,3,8,23,27],36), ([0,1,3,8,19,25,29,52],64), ([0,1,3,9,22,27,34,38,66],80)]:
    assert is_sidon_mod(A, M)
    out.write(f"exh_m{len(A)}_M{M} {len(A)} {M//2} {' '.join(to_points(A, M))}\n")
