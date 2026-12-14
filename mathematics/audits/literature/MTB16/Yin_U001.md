---
author: Yin
---

# Roots of a binomial factor and the scope of the heredity criterion

<a id="mtb16-u001"></a>

The independent reviewer of [C566](../../../claims/Yin_C_A0566_v1.md#statement) reported discrepancies in [arXiv v1](readme.md#yin).
The main agent for Yin checked the relevant passages on pp. 6–10 and 13 on 14 December 2026 UTC.
The reason to compare them is the factor bound for rational Laurent polynomials in one variable.
For a monic degree \(m\) factor of \(x^n-a\) over a field, the product \(c\) of its roots with multiplicity lies in the field and has \(c^n=a^m\).
This follows from the constant term and the individual root equations.
It is the calculation in [Proposition 16, p. 7](../../../literature/pdf/MTB16.pdf#page=7) and in [Lemma 21, pp. 8–9](../../../literature/pdf/MTB16.pdf#page=9), which also considers the ratios of the degrees.
The independent proof in C566 uses this calculation.
[Proposition 32(2), p. 13](../../../literature/pdf/MTB16.pdf#page=13) states the conclusion for global fields including the rationals.

## Three discrepancies

* [Example 17, p. 7](../../../literature/pdf/MTB16.pdf#page=7) asserts irreducibility of \(x^n+4\) over \(\mathbb Q\) for every \(n\).
  The case \(n=4\) fails since
  \[
                 x^4+4=(x^2-2x+2)(x^2+2x+2).
  \]
* [Definition 19, p. 8](../../../literature/pdf/MTB16.pdf#page=8) says that solutions exist for cofinitely many \(n\) in its clause concerning roots modulo torsion.
  The immediately following Remark 20 requires only finitely many proper roots in the torsion-free quotient.
  These formulations disagree already for \(a=2\) over \(\mathbb Q\).
  Its valuation at two excludes \(x^n=\zeta a\) in \(\mathbb Q\) for every \(n\ge2\) and either rational root of unity.
  To agree with the remark the clause must exclude solutions for all roots of unity at all but finitely many \(n\).
* [The proof of Theorem 24, p. 10](../../../literature/pdf/MTB16.pdf#page=10) invokes Proposition 16 to obtain hereditary irreducibility of \(x-a\) over the root field.
  Even with the reading of Remark 20, the hypothesis at that step is weaker than [Definition 14, p. 6](../../../literature/pdf/MTB16.pdf#page=6), which excludes every proper root modulo torsion.
  For \(a=4\) over \(\mathbb Q\), the valuation at two forces each permitted root degree to divide two, but \(x^2-4\) factors.
  This refutes the indicated inference.
  It does not refute the weaker conclusion of good heredity.

The inspection establishes these local issues and the stated root calculation.
It does not audit the other parts of the preprint, transfer a defect to the published edition, or use the proof of Proposition 32.
A bounded search located no separate correction used here.
