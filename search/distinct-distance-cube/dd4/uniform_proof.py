"""Symbolic part of the proof that the uniform point of the two-class Delsarte system is feasible
for every m = k^2 and m = k^2 + 2 (see notes, Attack on DD4). Phi is concave in y; we check the
two endpoint values are positive rational functions of k for k >= 2 (numerator polynomial has
positive coefficients after the shift k = j + 2, denominator positive), and the concavity sign."""
import sympy as sp
k, y, j = sp.symbols('k y j', positive=True)

def positive_for_k_ge_2(expr, name):
    num, den = sp.fraction(sp.together(sp.simplify(expr)))
    pn = sp.Poly(sp.expand(num.subs(k, j+2)), j); pd = sp.Poly(sp.expand(den.subs(k, j+2)), j)
    okn = all(c > 0 for c in pn.coeffs()) or all(c < 0 for c in pn.coeffs())
    okd = all(c > 0 for c in pd.coeffs()) or all(c < 0 for c in pd.coeffs())
    sign = sp.sign(pn.coeffs()[0]) * sp.sign(pd.coeffs()[0])
    print(f"{name}: numerator coeffs (in j=k-2) single-signed={okn}, denominator single-signed={okd}, sign={sign}")
    return okn and okd and sign > 0

# family m = k^2: N = 2ab, a = k(k+1)/2, b = k(k-1)/2; t even interior; y = s - 2
m = k**2; N = m*(m-1)/2
Phi = N/2 + 1 - (y+2)/(N+2) + (m-2)*y/2 - (m-1)*y**2/(2*N)
Y = (N+1)/3 + (N+1)/(N-1) - 2
r1 = positive_for_k_ge_2(Phi.subs(y, 0), "k^2: Phi(0)")
r2 = positive_for_k_ge_2(Phi.subs(y, Y), "k^2: Phi(Y)")
r3 = positive_for_k_ge_2(Y, "k^2: Y >= 0")
# family m = k^2 + 2: N odd, a = (m+k)/2, b = (m-k)/2; y = w - 2, w = (N+1)/(j'+1), j' even in [2, N-1]
m2 = k**2 + 2; a = (m2 + k)/2; b = (m2 - k)/2; N2 = m2*(m2-1)/2
assert sp.simplify(a*b - (N2+1)/2) == 0
lam = a*(a-1)/(N2-1); mu = b*(b-1)/(N2-1)
Phi2 = (a + lam*y)*(b + mu*y) - (y+2)**2/4
# t=0 identity: Phi2(N-1) = 0
print("k^2+2: Phi2(N-1) =", sp.simplify(Phi2.subs(y, N2-1)))
conc = sp.Poly(sp.expand(Phi2), y).coeff_monomial(y**2)
r4 = positive_for_k_ge_2(-conc, "k^2+2: -(y^2 coeff) (concavity)")
ylo = (N2+1)/(N2-1+1) - 2   # j' = N-1 gives w = (N+1)/N
yhi = (N2+1)/3 - 2
r5 = positive_for_k_ge_2(Phi2.subs(y, ylo), "k^2+2: Phi2(y_lo)")
r6 = positive_for_k_ge_2(Phi2.subs(y, yhi), "k^2+2: Phi2(y_hi)")
# sign conditions s_EE, s_OO >= 0 (worst case g = -2): a - 2*lam, b - 2*mu
r7 = positive_for_k_ge_2(a - 2*lam, "k^2+2: a - 2 lam"); r8 = positive_for_k_ge_2(b - 2*mu, "k^2+2: b - 2 mu")
aa = k*(k+1)/2; bb = k*(k-1)/2
r9 = positive_for_k_ge_2(aa - (aa-1)/bb, "k^2: a - 2 lam"); r10 = positive_for_k_ge_2(bb - (bb-1)/aa + sp.Rational(0), "k^2: b - 2 mu")
print("ALL OK" if all([r1, r2, r3, r4, r5, r6, r7, r8, r9, r10]) else "SOME CHECK FAILED")
