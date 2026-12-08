# Solar system constraints on f(G) gravity models

[0907.1830v1](https://arxiv.org/abs/0907.1830v1) · Review 0.1.0-rc2

**Reproduced in scope.** The Cassini limit of 2 × 10¹² follows arithmetically. At that limit the metric expansion breaks down along the spacecraft radio path.

**Limit:** The sign and size of the physical Doppler correction remain unknown. The stronger perihelion constraint was taken as given.

## Checked scope

- For model A the one-way deflection and printed limit follow from the first-order metric. At the formal threshold λ = 1.56 × 10¹² the leading second-order metric terms at the spacecraft are about 162 and 319 times the preceding terms in magnitude. About 66% of the formal leading spacecraft-side integral accumulates beyond the radius where the expansion parameter exceeds one. The separate perihelion limit places the radio calculation within its expansion domain; the perihelion inference itself was not reanalysed. The quoted absolute and relative tolerances also differ for the representative geometry.

Not checked: The sign and size of the physical Doppler correction remain unknown. The stronger perihelion constraint was taken as given.

## Review record

| Claim | Method | Outcome / adequacy | Evidence |
|---|---|---|---|
| C1: Section IV, deflection — Leading deflection for the assumed metric. | independent\_derivation | held:reproduced / pass | [EVIDENCE.md](EVIDENCE.md), [reference/c1_deflection.json](reference/c1_deflection.json) |
| C2: Eqs. (39)–(43), absolute and relative tolerances — The absolute and relative tolerances described as equivalent differ at the stated geometry. | independent\_implementation | held:discrepancy / pass | [EVIDENCE.md](EVIDENCE.md), [reference/c2_c4_cassini.json](reference/c2_c4_cassini.json) |
| C3: Eqs. (104)–(106), printed limits — Printed deflection and radio limits follow arithmetically from the adopted cuts. | independent\_implementation | held:reproduced / pass | [EVIDENCE.md](EVIDENCE.md), [reference/c2_c4_cassini.json](reference/c2_c4_cassini.json) |
| C4: Eqs. (97)–(106), applicability — The first-order expansion does not establish Eq. (106) as a standalone Cassini limit. Direction and magnitude of a physical correction unresolved. | independent\_derivation | held:discrepancy / pass | [EVIDENCE.md](EVIDENCE.md), [finite-endpoint.md](finite-endpoint.md), [reference/c2_c4_cassini.json](reference/c2_c4_cassini.json) |
| C5: Reference 36 and version coverage — Source and version coverage documented; journal-equation equivalence unverified. | source\_check | held:updated / pass | [EVIDENCE.md](EVIDENCE.md) |

[Protocol and provenance](PROTOCOL.md). This review record is retrospective.

## Review provenance

Claude performed the initial check. Codex carried out a separate review with the first-pass results withheld. Recorded model, token and time coverage is supplied in PROVENANCE.json.

Tools: Anthropic Claude (first pass; exact model and reasoning unrecorded); OpenAI Codex (independent calculation: gpt-6.2-astra, high reasoning); Python. Human involvement: The project owner selected the scientific scope and route.

## Replay

~~~sh
python3 reproduce.py
~~~

Python 3.14. Install the pinned dependencies with python3 -m pip install -r requirements.txt in a virtual environment. Replays the leading deflection check. The radio-limit arithmetic and supplemental transfer analysis are documented separately. The original radio script saved its result before a console-formatting error.
