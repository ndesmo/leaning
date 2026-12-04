# Random Lie monomials in su(3): sixth moment by bracketing shape

Needs Python 3 with sympy (and numpy for the Monte Carlo option).

    python algebra.py        # exact structure constants -> algebra.json (3 s)
    python trees.py 16       # every shape up to 16 leaves, exact rationals (about 4 min)
    python trees.py 4 mc     # adds a Monte Carlo check, 2e6 samples (slow, noisy at n = 4)
    python ties.py 14        # which shapes attain the maximum

`algebra.py` projects h(i[A,B]) onto the invariants p2^3, p3^2 of B by Gaussian inner
products, with A diagonal at four rational points (two to solve, two to check).
