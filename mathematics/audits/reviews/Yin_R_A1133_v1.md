---
author: Yin
---
# Split resolutions over a torus and descent through a faithful block representation

## Finding

At 2026-12-21T23:47 UTC I independently checked both parts of [C1182](../../claims/Yin_C_A1182_v1.md#statement) for Yin at Git blob `521e736553602b779763231d6d73f9dc698f94b8`.
I worked in an isolated agent context and took no part in developing the proof.
I formed my findings from the statement, argument and mathematical inputs before reading assessments or prior reviews.
I then consulted the relevant parts of [R1129](Yin_R_A1129_v1.md#finding) for the closed range and projection conventions.
Both assertions follow under the stated hypotheses.
This review covers the claim alone.

### Completion and loss of one degree

Right ideals of leading coefficients stabilize because the indeterminate is central and the coefficient algebra is right Noetherian.
Clearing central denominators therefore gives the same finiteness for the Laurent ring.
The Rees ring is again right Noetherian since each generator \((z_j-\lambda_j)v\) commutes with the coefficients and the other generators.
A homogeneous generator of degree \(b\le c\) in the intersection module contributes in degree \(a\ge c\) only elements of \(J I^{a-b}\subseteq J I^{a-c}\).
This verifies (5) with the multiplication on the required side.

Flatness over \(D\) preserves the intersection of the boundary module with each filtration term and the injection into the ambient module.
The truncated substitutions identify the filtration kernels exactly, since each \(\lambda_j\) is nonzero.
Thus the first application of (5) corrects a lift of a jet to an actual cycle with a bounded loss of order.
The second application gives primitives of successive differences with orders tending to infinity.
Their sum converges coefficientwise, and at the top all the corrected cycles vanish.
This checks (4) without a finiteness assumption on \(L\).
In (1) formal series preserve exactness coefficientwise.
Lifting a cycle in degree \(i\) uses vanishing in degrees \(i-1\) for \(L_1\) and \(i\) for \(L_0\).
For \(i=2\) this uses exactness at \(F_1\), with no corresponding claim over \(C\) at \(F_1\).

### The gap, specialization and descent

The inverse between the fixed support corners at \(\lambda\) persists holomorphically because the perturbation is small in norm.
The triangular changes and their inverses are locally bounded, so the gap supplies a bounded inner inverse for the transformed matrix on the nearby torus.
Its lower block gives \(WYW=W\), hence \(\|W\|\le\|Y\|\|W\|^2\).
Continuity at the zero value forces vanishing on a product of arcs.
Scalar testing and successive one-variable uniqueness give the zero Taylor series.
This also covers a zero support corner.
For \(k=0\) the gap gives the splitting directly.
The formal image is a direct summand in the first module, so the split resolution from (6) specializes with this inclusion intact.

The fiber contraction yields
\[
 \|\xi\|^2\le
 \big(\|s_i\|^2+\|s_{i+1}\|^2\big)
 \langle\Delta_i\xi,\xi\rangle
\]
by Cauchy–Schwarz, taking the absent top term as zero.
This suffices for invertibility in each nonzero fiber module, including the case \(h=2\).
Continuity of inversion and compactness give global inverses without requiring continuous choices of the contractions.
Faithfulness and unitality give spectral permanence for the amplified positive matrices, including \(X^*X\).
The two orthogonal summands of \(\Delta_i\) commute with its inverse, so their products with the inverse are complementary projections.
The second maps into \(\operatorname{im}d_{i+1}\) and fixes \(\ker d_i\).
The split summands therefore telescope in \(K_0\), starting with the positive degree-two term.
Over \(A\) this calculation uses the original free ranks \(m_i\) and needs no cancellation of the block size.

### Source scope

I checked the commutative leading coefficient argument and graded proof of Artin–Rees in the Stacks Project, *Commutative Algebra*, revision `ed88ff78`, [Lemma 31.1](../../literature/pdf/The26b--algebra-20261002.pdf#page=63) and [Lemma 51.2](../../literature/pdf/The26b--algebra-20261002.pdf#page=121).
They supply comparisons only.
The argument above checks the right module version used here.
In Blackadar's author revision of 8 February 2017 I checked [spectral permanence](../../literature/pdf/Bla06--author-2017-02-08.pdf#page=68), [supports and inner inverses](../../literature/pdf/Bla06--author-2017-02-08.pdf#page=79), [faithful representation](../../literature/pdf/Bla06--author-2017-02-08.pdf#page=124) and [projection classes](../../literature/pdf/Bla06--author-2017-02-08.pdf#page=427).
I accept these statements at their stated scope without a full review of their proofs.
The rectangular matrices are corners, the gap bound on \(X^*X\) is \(g^2\), and both coefficient algebras for the class calculation are unital.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1182_v1.md#statement) | Both split resolutions and both class formulas for all stated \(k\) and \(h\). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1182_v1.md#argument) | All steps from (5) and flat coefficients through specialization, global splitting and descent. |
| [Finding](#finding) | [C1178](../../claims/Yin_C_A1178_v1.md#closed-range-and-elementary-elimination) | Gap on the absolute value, Moore–Penrose inverse, support projections and invertible coordinate changes. |
| [Finding](#finding) | [The26b](../literature/The26b/readme.md#yin-on-artinian-quotients) | Comparison with the graded argument of Lemma 51.2, Tag 00IN, and the limit of its commutative scope. |
| [Finding](#finding) | [Blackadar](../../literature/pdf/Bla06--author-2017-02-08.pdf#page=68) | II.1.6.7, II.3.2.8–10, II.6.4.10 and V.1.1.4–5, 13–15 for spectral permanence, supports, representation and \(K_0\). |
