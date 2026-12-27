import sympy as sp


def coefficients():
    x = sp.symbols("x", real=True)
    p = sp.pi
    m = sp.Rational(5, 2)
    u = sp.Rational(1, 10)
    w = sp.Rational(4, 5)
    lam = sp.sqrt(m) * p * m / w
    b = (1 + sp.cos(p * x)) / 2
    rho = -m * (
        u**2 / 2
        + u * w * x
        + w**2
        * (
            3 * x**2 / 16
            + (1 - sp.cos(p * x)) / (2 * p**2)
            + (1 - sp.cos(2 * p * x)) / (32 * p**2)
        )
    )
    assert sp.simplify(sp.diff(rho, x, 2) + m * w**2 * b**2) == 0

    def avg(expr):
        return sp.simplify(sp.integrate(expr, (x, 0, 1)))

    assert 2 * (u + w * avg(b)) == 1
    assert m * (u + w * avg(b**2)) == 1
    lead = m**4 * avg(b.diff(x) ** 2) / w
    assert sp.simplify(lead - lam**2 * (m - 2) / 2) == 0
    terms = [
        m**3 * avg(rho * b.diff(x) ** 2) / w,
        lam**2 * m * u**3 / 6,
        2 * m**4 * (u + w * avg(b**4)),
    ]
    for name, val in zip(
        ["K", "height", "contact", "quartic", "J"],
        [lead, *terms, sp.simplify(sum(terms))],
    ):
        print(name, val, sp.N(val, 22))
    return lead, sp.simplify(sum(terms))


def width_check():
    x, w = sp.symbols("x w", real=True)
    p = sp.pi
    m = 2 / (1 - w / 4)
    u = (1 - w) / 2
    b = (1 + sp.cos(p * x)) / 2
    rho = -m * (
        u**2 / 2
        + u * w * x
        + w**2
        * (
            3 * x**2 / 16
            + (1 - sp.cos(p * x)) / (2 * p**2)
            + (1 - sp.cos(2 * p * x)) / (32 * p**2)
        )
    )

    def avg(expr):
        return sp.integrate(sp.expand(expr), (x, 0, 1))

    c = -m * (-m * u**3 / 6 + w * avg(rho * b**2))
    L = m**4 * avg(b.diff(x) ** 2) / w
    A = 4 * m**3 * avg((c + rho) * b.diff(x) ** 2) / w + 3 * m**4 * (u + w * avg(b**4))

    def at(val):
        return sp.simplify(val.subs(w, sp.Rational(4, 5)))

    for name, val in [
        ("L0", L),
        ("L1", L.diff(w)),
        ("L2", L.diff(w, 2)),
        ("A0", A),
        ("A1", A.diff(w)),
    ]:
        print(name, at(val), sp.N(at(val), 20))
    print("shift", sp.N(at(-A.diff(w) / L.diff(w, 2)), 18))
    return at(L), at(A)


if __name__ == "__main__":
    main_terms = coefficients()
    other_terms = width_check()
    if other_terms != main_terms:
        raise ArithmeticError("inconsistent expansions")
