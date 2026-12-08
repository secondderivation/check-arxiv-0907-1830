# A finite-endpoint test of model A at λ = 1.5606 × 10¹²

**Result.** The sign of |Δy| − 10⁻¹⁴ is undetermined. Here Δy is the model prediction minus GR on the same idealised Earth–spacecraft–Earth trajectory. The exact radial equations retain curvature data absent from the printed perturbative solution. An exterior solution may exist and its transfer may be insensitive to these data, but the frozen inputs give neither the solution nor a bound on that sensitivity. No physical model-A frequency, observational fit or replacement limit follows. This is a supplemental theory result following the review of the printed expansion.

The observable has a quantitative target. At the paper's geometry, in its leading transverse-motion approximation and a common time normalization, a **6.830 m** change in the conserved optical impact parameter relative to GR produces a shift of magnitude 10⁻¹⁴. A **0.683 m** error alone exhausts the allowed 10⁻¹⁵ error budget. The impact parameter here is set by the two endpoints. It differs from the photon's minimum areal radius.

## Exact exterior and the inner limit

Use length units for time in the field equations, let primes denote derivatives with respect to dimensional areal radius r, set N = √A, and put x = G/G*, where G is the Gauss–Bonnet invariant. Model A is f = λ√G* [x arctan x − ln(1+x²)/2 − α]. Its exact scalar representation is

    ξ = f_G = (λ/√G*) arctan x
    U = ξG − f = λ√G* [α + ln(1+x²)/2]
    U_ξ = G,      U_ξξ = 1/f_GG,      f_GG = λ/[G*^(3/2)(1+x²)].

The inverse is single-valued at finite G because f_GG > 0. In areal gauge the GB density per unit solid angle is a radial derivative,

    (Nr²/√B) G = −8 [(1−B)√B N′]′.

For Schwarzschild, the identity gives 12 r_s²/r⁶. For N² = B = 1−H²r² it gives 24 H⁴. Up to boundary terms and a constant angular factor, the exact reduced action R/2 + ξG − U therefore has integrand

    L = N(1−B−rB′−r²U)/√B + 8 ξ′(1−B)√B N′.

Define z = ξ′, q = 1−B, W = q−r²U, D = r+4(1−3B)z and h = N′/N. Variations in N and B, followed by the ξ equation, give

    D B′ + 8Bq z′ = W,                h = W/(2BD),
    F′ + hF = −r²G(ξ)/(8√B),          F = q√B h,           ξ′ = z.       (1)

These are the unexpanded equations on an interval with B > 0 and D ≠ 0. They use the full f and are equivalent there to the static spherical equations following from the paper's vacuum action. Substituting B = N² = 1−r_s/r into the geometry of (1) recovers its GB invariant; Schwarzschild is the zeroth-order metric, not an asserted exact solution at this λ. arXiv:0907.1830v1, action, Eqs. (2), (10)–(16), §§ II–III and VI

An inner normalization check also tests signs and coefficients. Put ρ = r/r_s and β = λε/√12. On the high-curvature Schwarzschild reference, ξ = constant − β r_s²ρ⁶ to leading varying order. Thus z = −6β r_s ρ⁵. In the first equation of (1) the two derivative-source terms give (240−48)βρ³ on the right of (r δB)′, at the highest power of ρ. Their integral gives δB = 48βρ³. The h equation then gives r δA′ = −96βρ³ and δA = −32βρ³. These are precisely the printed +8√3 λε ρ³ and −(16√3/3)λε ρ³. The suppressed r²U terms contain α and logarithms. This check is local to the same hierarchy used by the paper.

## Which data survive mass and time normalization?

The first and third equations of (1) determine the derivatives B′, z′ from rows (D, 8Bq) and (F_B, F_z), where the partials hold r and ξ fixed. In the inner Schwarzschild limit (z/r and r²U/q small), F = q²/(2√B r) at zeroth order, while its z derivative must be taken **before** setting z to zero. The determinant becomes

    D F_z − 8Bq F_B  ≃  12 √B q²/r.

It is nonzero at an ordinary near-Schwarzschild exterior point with q ≠ 0. Thus the local full system has data (N, B, ξ, z). One constant sets time units. The measured mass fixes the mass normalization when matching the radial metric. Neither operation fixes the two local curvature data, equivalently G and its radial derivative since f_GG > 0. This rank test addresses local initial data. It does not imply multiple globally admissible solar solutions.

A local short-wavelength check clarifies the difference from the discarded homogeneous mass shift in the order-reduced equations. Eliminating the leading derivative δB′ between the two rows gives a coefficient (D F_z − 8Bq F_B)/D for δξ″. The leading nonderivative response on the right is −r²δξ/(8√B f_GG). Freezing the slowly varying background gives δξ″ + k² δξ ≃ 0 with

    k² ≃ r⁴/(96 B q² f_GG),       (kr)² ≃ √3/(4B u),
    u = λε ρ⁴.

The second expression uses the high-curvature Schwarzschild reference. At ρ = 2.35 × 10⁵, u = 4.76 × 10⁻¹³ and kr ≈ 9.54 × 10⁵. These are locally oscillatory solutions in the short-wavelength approximation. This derives their leading derivative balance only. Their amplitudes, their global admissibility and their continuation to u ≳ 1 are unspecified. In particular there is no inference of exponential outward growth.

**Strongest branch-selection arguments.** The clean inner hierarchy is real. It gives accurate leading *candidate* data on the slowly varying branch. Smoothness at a finite solar surface poses no extra condition on a nonsingular local ODE there. A precisely specified, convergent all-orders branch with differentiable remainder bounds, or a proof that every allowed inner mismatch has negligible transfer, could suffice. The paper calculates through second order. It supplies neither such bounds for (ξ,z) nor a selection rule for the short-wavelength solutions. Regularity at the centre of a material Sun is an interior problem. Extending the exterior vacuum to r = 0 would impose different physics. The paper estimates small environmental matter contributions to G outside the Sun but gives no matched interior curvature data. At the spacecraft u = 8.635, and the checked second/first ratios in A and B have magnitudes 162 and 319. Truncating at either printed order cannot certify an outer solution. [Source paper, Eqs. (91)–(106)](https://arxiv.org/abs/0907.1830v1)

For a cosmological de Sitter endpoint at x₁ = 24 H₁⁴/G*, the model requires λ[α + ln(1+x₁²)/2] = √(3x₁/8), as follows from 3H₁² = U. The cosmological stability inequality constrains parameters there. Neither algebraic statement supplies G and its gradient at a solar matching radius. The primary source designates G* as an approximate scale and uses ε ≈ 10⁻⁴⁶ in its numerical estimate. It specifies α > 0 without choosing a calibrated value for the exact exterior. Even granting ε = 10⁻⁴⁶ exactly and a modest fixed α, the matching and error-control problem persists. A global boundary-value solution or an insensitivity theorem could close it; their impossibility has not been shown. arXiv:0907.1830v1, §§ II–III

## The transfer at fixed finite endpoints

For each one-way ray let E and S be the two finite radii in units r_s, Φ their positive angular separation, j = cL/(energy × r_s) the dimensionless conserved impact parameter, and ρ_t the turning point, so j = ρ_t/√A(ρ_t). With integration over both segments from ρ_t to E and S, define

    W_opt(j) = Σ ∫ [1−A j²/ρ²]^(1/2) dρ / √(AB),
    Φ = −∂W_opt/∂j,        T = (r_s/c)[W_opt + jΦ].

The lower-limit term in ∂W_opt vanishes. The two integrals recover the primary source's angular and time-of-flight integrals. In particular ∂T/∂Φ at fixed endpoint radii is exactly (r_s/c)j for a differentiable family of rays. A model and its GR comparison must solve for their own j at the **same Φ**. Merely integrating time to the same prescribed turning radius generally picks different endpoints. arXiv:0907.1830v1, Eqs. (22)–(26) and § IV.D

Take an instantaneous coherent turnaround with the transponder ratio divided out. In general the frequency ratio is (dτ_emit/dt_emit)/(dτ_receive/dt_receive) times dt_emit/dt_receive. On each retarded leg t_r−t_e = T(x_e,x_r), the exact coordinate-time Jacobian is (1−∇_rT·v_r)/(1+∇_eT·v_e). The two leg Jacobians multiply. For the paper's leading conjunction idealisation hold both radii fixed, prescribe slowly changing Φ, and use the same angular rates in the two theories, with the time normalization fixed by A(E) = A_GR(E). The Earth station on a circular path at constant speed has the same constant dτ/dt at emission and reception in each metric. Its ratio cancels, and the proper-time clock of an instantaneous coherent relay cancels too. Evaluating the two legs at a common geometry, to first order in the velocities, gives

    Δy = −2 (r_s/c) Φ̇ (j_model − j_GR).                                (2)

The sign convention here is received/transmitted frequency minus one. Reversing the conjunction motion reverses this sign while leaving the threshold test unchanged. The open question concerns the *magnitude relative to the printed prediction*, even after the orientation is chosen.

Choose the reference ray to graze at ρ_t = 2.35 × 10⁵ in Schwarzschild, E = 5.08 × 10⁷ and S = 4.85 × 10⁸. Let ℓ be the Euclidean chord impact parameter joining these *same* endpoints. Then Φ = acos(ℓ/E)+acos(ℓ/S), with −dΦ/dℓ = K = Σ(R²−ℓ²)^(−1/2). Adopt (r_s/c) ℓ̇ = +9.93 × 10⁻⁵ as the paper's transverse-motion approximation. The Schwarzschild angular integral evaluated with ρ = ρ_t/cos θ gives

| Transfer or control | Value |
|---|---:|
| ℓ, j_GR, both in units r_s | 234609.153, 235000.500 |
| GR minus flat two-way shift, both lapses matched at Earth | +1.6902098 × 10⁻⁹ |
| Paper's leading GR approximation, 4v/ρ_t | +1.6902128 × 10⁻⁹ |
| Absolute frequency response per unit difference in j, Eq. (2) | 4.3189751 × 10⁻¹² |
| Absolute optical impact-length difference giving 10⁻¹⁴ | 0.00231536 r_s, or 6.830 m |
| Error in the relative optical impact length giving 10⁻¹⁵ | 0.000231536 r_s, or 0.683 m |

The GR shift changes by 5.4 × 10⁻¹⁹ between 128 and 512 Simpson panels per segment. For the flat control the matched lapse gives j_flat = ℓ/√A_GR(E). With the conventional unit flat lapse its value is ℓ and the GR control becomes 1.6902197 × 10⁻⁹. This difference illustrates the importance of specifying common clocks and trajectories when comparing values at the 10⁻¹⁴ scale. Both numbers are controls on geometry only. Equation (2) is exact in the metric at this order in the chosen motion. The individual j values use the common lapse normalization. Rounding in the representative geometry and the difference between the assumed transverse speed and the actual projected velocities have no assigned observational uncertainty here. [Numerical values](geometry.json)

One can also quantify outer-path sensitivity without constructing a test exterior. In the flat, weak-perturbation kernel, a variation δB confined to R* = (λε)^(−1/4) < ρ < S, with δA = 0, contributes at fixed j a change −½ ∫ δB j dρ/[ρ√(ρ²−j²)] to the endpoint angle. Solving for j at fixed Φ and inserting it into (2) gives the magnitude factor v[asin(j/R*)−asin(j/S)] per unit kernel-weighted mean δB. Using the paper's grazing value j ≈ 2.35 × 10⁵ gives 3.44 × 10⁻⁸. A mean change of about 2.91 × 10⁻⁸ in this single direction would use 10⁻¹⁵ of transfer. This is a derivative of the optical functional. It neither supplies an allowed model-A perturbation nor bounds cancellations between A and B.

## Input that would permit a verdict

A concrete route is a regular solar-interior and environmental matching calculation for specified (λ, α, G*) returning B, G and the outward normal derivative of G, with joint uncertainties, at one near-Schwarzschild exterior radius. The time normalization and solar mass convention must accompany it. A justified branch-selection rule with equivalent derivative and remainder bounds could substitute. Propagate that admissible set through (1), solve the fixed-endpoint angles, and bound the induced interval for (2) together with the other transfer errors. In this idealisation the total propagated error must be below 10⁻¹⁵ and the interval for |Δy| must exclude 10⁻¹⁴ to distinguish larger from smaller. The 0.683 m number is an error ceiling, and alone would leave no room for any other uncertainty. The frozen inputs cannot establish this separation. The attempt ended at the branch/error gate, without integrating arbitrary exterior data.

[Geometry and error scales](geometry.json) · [arXiv v1](https://arxiv.org/abs/0907.1830v1)
