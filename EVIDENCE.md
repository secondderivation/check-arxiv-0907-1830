# Evidence for 0907.1830v1

For model A the one-way deflection and printed limit follow from the first-order metric. At the formal threshold λ = 1.56 × 10¹² the leading second-order metric terms at the spacecraft are about 162 and 319 times the preceding terms in magnitude. About 66% of the formal leading spacecraft-side integral accumulates beyond the radius where the expansion parameter exceeds one. The separate perihelion limit places the radio calculation within its expansion domain; the perihelion inference itself was not reanalysed. The quoted absolute and relative tolerances also differ for the representative geometry.

The sign and size of the physical Doppler correction remain unknown. The stronger perihelion constraint was taken as given.

Reviewed version: 0907.1830v1. Journal metadata identifies the published article; journal equations were not independently checked unless explicitly stated. [Original paper](https://arxiv.org/abs/0907.1830v1) · [Journal article](https://doi.org/10.1103/PhysRevD.80.063516)

Reference 36 groups Bertotti, Iess and Tortora (2003) with Iess et al. (1999). The first fits a time-dependent two-way signal to constrain the standard gravity parameter γ. An equation-by-equation validation of the velocity weighting for arbitrary model-A metrics remains open. See [the Cassini measurement](https://doi.org/10.1038/nature01997).

## Calculations

Replays the leading deflection check. The radio-limit arithmetic and supplemental transfer analysis are documented separately. The original radio script saved its result before a console-formatting error.

- [c1_deflection](reference/c1_deflection.json)
- [c2_c4_cassini](reference/c2_c4_cassini.json)

[Finite-endpoint derivation and field-equation limits](finite-endpoint.md)

## Recorded resources

[Model, reasoning, tokens and time per recorded run](PROVENANCE.json). Claude performed the first pass. Its exact model and reasoning setting were not recorded for these runs.

## Source identity and reuse

[Versioned inputs and checksums](SOURCES.json) · [Citation](CITATION.cff) · [Reuse terms](RIGHTS.md)

### Eqs. (39)–(43), absolute and relative tolerances

At the representative geometry the general-relativistic signal is 1.69 × 10⁻⁹. A fractional tolerance of 10⁻⁴ therefore gives 1.69 × 10⁻¹³; Eq. (105) uses an absolute 10⁻¹⁴.

### Eqs. (97)–(106), applicability

Eqs. (91), (93)–(95) give the second/first ratios −162 and −319 at the spacecraft. The leading outer-path weight is 1 − (R*/S)² ≈ 0.66. At the reported perihelion limit λ = 2 × 10⁵, u(S) ≈ 1.11 × 10⁻⁶ and the leading radio shift is about 1.28 × 10⁻²¹. The orbital inference was taken as given.
