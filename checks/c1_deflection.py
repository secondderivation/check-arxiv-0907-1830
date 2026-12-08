"""C1 with controls K1 (GR part = 2/rho0) and K2 (Schwarzschild-de Sitter: no first-order term).

Amendment 2026-12-01 (coordinator RETURN): the turning-point difference
Q(rb) = A(r0) rb^2 - A(rb) r0^2 is factored as (rb - r0) P(rb) symbolically before quadrature;
the substitution rb = r0 + t^2 removes the endpoint singularity, and the finite endpoint limit
of the regularised integrand is supplied explicitly. C1 is `unresolved` unless K1 and K2 pass.
"""
import sympy as sp
import mpmath as mp
from common import write_out

mp.mp.dps = 50
rb, r0, eps, c1, c2, t = sp.symbols("rb r0 eps c1 c2 t", positive=True)


def parts(pv, C1, C2):
    """Return G0, G1: integrand = (r0/rb) * G(rb, eps) / sqrt(rb - r0); G0 = G at eps = 0, G1 = dG/deps at eps = 0."""
    A = lambda x: 1 - 1 / x + eps * C1 * x ** pv
    B = lambda x: 1 - 1 / x + eps * C2 * x ** pv
    Q = A(r0) * rb ** 2 - A(rb) * r0 ** 2
    num = sp.expand(sp.together(Q * rb) * 1)  # rb * Q is a polynomial in rb (p integer)
    Pq, rem = sp.div(sp.Poly(sp.expand(sp.numer(sp.together(num))), rb), sp.Poly(rb - r0, rb))
    den = sp.denom(sp.together(num))
    assert sp.simplify(rem.as_expr()) == 0, "turning-point factor did not divide exactly"
    P = sp.simplify(Pq.as_expr() / (den * rb))   # Q = (rb - r0) P
    assert sp.simplify(P * (rb - r0) - Q) == 0
    G = sp.sqrt(A(rb) / (B(rb) * P))
    return sp.simplify(G.subs(eps, 0)), sp.simplify(sp.diff(G, eps).subs(eps, 0))


def integrate(G, R0, R):
    """int_{r0}^{R} (r0/rb) G / sqrt(rb - r0) drb = int_0^{sqrt(R - r0)} 2 (r0/rb) G dt with rb = r0 + t^2."""
    h = 2 * (r0 / rb) * G
    h_t = h.subs(rb, r0 + t ** 2).subs(r0, sp.Integer(int(R0)))
    endpoint = sp.limit(h_t, t, 0)                     # finite endpoint limit, supplied explicitly
    f0 = sp.lambdify(t, h_t, "mpmath")
    e0 = mp.mpf(sp.N(endpoint, 60))
    f = lambda x: e0 if x == 0 else f0(x)
    T = mp.sqrt(R - R0)
    pts = [mp.mpf(0), mp.mpf(1)]
    while pts[-1] * 10 < T:
        pts.append(pts[-1] * 10)
    pts.append(T)
    return mp.quad(f, pts), endpoint


R0, R = mp.mpf(1000), mp.mpf(10) ** 6
res = {"rho0": str(R0), "rho": str(R), "regularisation": "Q = (rb - r0) P factored symbolically; rb = r0 + t^2; endpoint limit supplied", "cases": []}
C1v, C2v = sp.Rational(13, 10), sp.Rational(-7, 10)
for pv in (2, 3, 4):
    G0, G1 = parts(pv, C1v, C2v)
    J, end = integrate(G1, R0, R)
    lead = (C1v - C2v) / (pv - 1)
    pred = mp.mpf(str(float(lead))) * R0 * R ** (pv - 1)
    ratio = 2 * J / pred
    res["cases"].append({"p": pv, "endpoint_limit": str(end), "theta_eps_coeff": mp.nstr(2 * J, 15), "printed_leading": mp.nstr(pred, 15),
                         "ratio": mp.nstr(ratio, 15), "within_1pct": bool(abs(ratio - 1) < mp.mpf("0.01"))})
# K1: GR part (eps = 0), rho = 1e9
G0, _ = parts(2, C1v, C2v)
J0, end0 = integrate(G0, R0, mp.mpf(10) ** 9)
gr = 2 * J0 - mp.pi
res["K1"] = {"theta_GR": mp.nstr(gr, 15), "2_over_rho0": mp.nstr(2 / R0, 15), "endpoint_limit": str(end0),
             "passed": bool(abs(gr / (2 / R0) - 1) < mp.mpf("0.01"))}
# K2: SdS c1 = c2, p = 2: the first-order integrand vanishes identically
cc = sp.symbols("cc", positive=True)
_, G1s = parts(2, cc, cc)
k2 = sp.simplify(G1s)
res["K2"] = {"first_order_integrand_SdS": str(k2), "passed": k2 == 0}
if not (res["K1"]["passed"] and res["K2"]["passed"]):
    res["C1_outcome"] = "unresolved"
else:
    res["C1_outcome"] = "reproduced" if all(c["within_1pct"] for c in res["cases"]) else "differs"
write_out("c1_deflection.json", res, __file__)
print(res["C1_outcome"], res["K1"]["passed"], res["K2"]["passed"])
