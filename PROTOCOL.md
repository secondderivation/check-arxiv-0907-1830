# Prospective controls for 0907.1830v1

Excerpt from the protocol committed before the first calculation. SHA-256 of the full protocol: `323ca8a60ed53f17176806c8a4cf7f4f4c4090d7cb268809fdb47508c67ca6d0`. Later review conclusions are in [Evidence](EVIDENCE.md).

- **K1** GR part of the deflection, 2 phi - pi at rho0 = 1e3, rho = 1e9, equals 2/rho0 within 1 %.
- **K2** Schwarzschild-de Sitter (c1 = c2, p = 2): the first-order integrand simplifies to 0.
- **Deflection bound** (C3, Eq. 102 -> 104) serves as the arithmetic control for the Cassini bound.

A failed K1 or K2 makes C1 `unresolved`.

## Prospective amendments of 1 December 2026

Later revisions govern where provisions overlap. The full protocol hash above includes the amendments.

### Revision 1

1. **Regularised quadrature (C1, K1).** The turning-point difference Q(rho) = A(rho0) rho^2 - A(rho) rho0^2 is factored symbolically as (rho - rho0) P(rho) by exact polynomial division (asserted remainder 0) before any numerics, for each integer p. The integrand becomes (rho0/rho) G(rho, eps)/sqrt(rho - rho0) with G smooth at rho0 (P(rho0) = 2 rho0 - 3 > 0 in GR). The substitution rho = rho0 + t^2 removes the endpoint singularity; the finite endpoint limit of the regularised integrand at t = 0 is computed symbolically and supplied to the integrator. No unregularised difference near the turning point is evaluated.
2. **K1 and K2 enforced.** C1's reported outcome is `unresolved` unless both K1 and K2 pass, as section 2 specified; the script now encodes this.
3. **C4 geometry per bound.** Each bound is judged only at the radii of its own geometry: the deflection bound at rho0 and rho_Earth; the Cassini (radio-path) bound at rho0, rho_Earth and rho_Cass (Earth and spacecraft); the perihelion bound at the Earth perihelion radius (0.98329 rho_Earth). A spacecraft-radius result is never used for the perihelion bound.
4. **Domain flags.** With x = rho/rho_max, x^4 = |lambda eps| rho^4 estimates the next-order remainder relative to the retained first-order term. 'inside' (x < 0.1): no note. 'edge' (0.1 <= x < 1): caution only, no severity. 'outside' with x^4 >= 1 at a radius of that bound's own geometry: the expansion is not controlled there; S1 candidate local to that bound (Cassini) or S2 candidate for the headline sentence (deflection or perihelion), with impact to be confirmed. This replaces the C4 rules of section 3.

### Revision 2

1. **Perihelion radius as printed.** The perihelion control uses the explicit dimensionless radius rho_Earth_perihelion = 4.98e7 from arXiv v1 Sect. VI 'Perihelion shift' (TeX lines 1528-1536), the input of Eq. [peribound] and lambda < 2e5. The deflection and Cassini geometry keep rho_Earth = 5.08e7. Both named radii are in `conventions.json` (inputs_as_printed and input_sources) and in `checks/c2_c4_cassini.py`. The 0.98329 rho_Earth construction of addendum item 3 is withdrawn.
2. **x^4 is a scale diagnostic, not a remainder.** The leading second-order coefficients differ for the two metric functions (TeX lines 1371-1388, 1395-1432), so x^4 = |lambda eps| rho^4 only measures distance from the paper's asymptotic domain. The output fields are renamed: `scale_x4` (was remainder_x4), class `outside_stated_domain` (was outside), `outside_domain_flag` (was breakdown_supported). Decision rule replacing addendum item 4: 'inside' (x < 0.1) no note; 'edge' (0.1 <= x < 1) caution only; outside_domain_flag (x^4 >= 1) at a radius of that bound's own geometry is reported as 'the stated approximation provides no justification there'. That is a documentation statement about the bound's derivation; on its own it carries **no severity above `unknown`**, quantifies no remainder, and assigns no shifted bound or headline impact. Any severity would need separate evidence (a second-order evaluation or the authors' error estimate), which is not in this plan.
