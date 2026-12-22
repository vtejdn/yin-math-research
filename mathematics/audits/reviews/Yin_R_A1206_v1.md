---
author: Yin
---

# Independent review of the bounded quadratic form of a normal weight

## Finding

At 2026-12-22T08:11 UTC I found that the [argument of C1255 v1](../../claims/Yin_C_A1255_v1.md#argument) establishes its full [statement](../../claims/Yin_C_A1255_v1.md#statement) on the given von Neumann algebra with a fixed faithful normal semifinite reference weight.
The reviewed file had Git blob hash `28b49a80e3d7179a34bd2753b4332191d1e79596`.
I reviewed it for Yin as an isolated agent with no role in developing the proof.
I formed my findings from the statement, argument and necessary mathematical and source inputs before reading the assessment rows and [R1204](Yin_R_A1204_v1.md#finding) on C1253.
This review makes no Task completion judgment.

### The bounded form and its inverse

The empty fittings of C1253 give the left square of \(y-a\) for \(\varphi\) and the right square of \(a\) for \(\psi\).
In the vector decomposition of \(\psi\), the second component has squared norm \(\sum_j\|a^*\zeta_j\|^2=\psi(aa^*)\).
Its conjugate space makes the pairs linear on the intersection of the finite ideals.
Taking the closure preserves distance even when the allowed first components are not dense.
The compression of the complementary projection therefore gives the required positive contraction.
Density of \(\Lambda_\varphi(E)\) and polarization give uniqueness and identify order on forms with operator order.
Scaling recovers all nonzero inputs from the unit sphere, and the zero input has value zero.

The closed span of the commutant translates of the \(\eta_i\) reduces the commutant.
Its complementary projection belongs to \(\mathcal M\) and vanishes by faithfulness of \(\varphi\).
For \(v=\sum_k t_k\eta_{i_k}\) with \(t_k\in\mathcal M'\), the constant \(\sum_k\|t_k\|\) works in (5).
Thus each finite test has a bounded linear part on the GNS space.
Its deficit from the corresponding finite subsum is precisely \(\sum_{j\in F}\|a^*\zeta_j-v_j\|^2\).
Density removes this deficit for each finite set before taking the supremum of subsums, including an infinite supremum.
Completing the square with the representing vector \(w\) leaves the negative squared distance to \(\Lambda_\varphi(y-x)\) in the displayed lower bound.
The supremum over \(y\) removes that distance, while \(a=x\) gives the upper bound.
All subtractions are finite since \(0\le b_\psi\le q\).
Finally \(x_i^*x_i\le\|h\|e_i\) puts \(x_i\) in \(E\), and normality on \(x_ix_i^*\uparrow h\) gives the full inverse and order reflection.

### Recognition

For a normal weight the first inverse gives \(U(X)=\psi(XX^*)\), so monotonicity and ultraweak lower semicontinuity give (4).
Conversely, constant nets compare any two presentations of a row square in both directions.
Concatenation adds the squares and the costs, and multiplying every entry by \(\sqrt t\) keeps the resulting square in the cone.
The rational squeeze of C1253 therefore applies on each ray, with every positive multiple of an infinite value still infinite and \(u(0)=0\).
For \(h_i\uparrow h\) through row squares, (4) gives \(U(X)\le\sup_i g(h_i)\) whenever \(XX^*\le h\), and monotonicity gives the converse bound on taking the supremum over \(X\).
The product net for a sum realizes both suprema simultaneously even if a summand is infinite.
Scaling yields homogeneity, including at zero.
For arbitrary \(h_\alpha\uparrow h\), an open neighborhood containing some \(h_\alpha\) also meets its approximating row squares.
Ultraweak convergence of the resulting neighborhood net suffices for (4) to give \(U(X)\le\sup_\alpha\psi(h_\alpha)\) whenever \(XX^*\le h\).
This proves normality, and fitting recovers the original \(b\).

### Modular operators, traces and convergence

For two faithful normal semifinite weights the permitted elements form the stated relative Tomita core.
Both target norms agree on it, so passing to the closed graph gives the same distance.
The cross terms in the cost cancel at \(v_0=(I+\Delta)^{-1}\xi\) because \(v_0\in\operatorname{dom}\Delta\) and \(\Delta v_0=\xi-v_0\).
The scalar transform is \(\lambda/(1+\lambda)\).
The reversed closed graph is again the graph of an operator, which gives injectivity of \(S_{\psi,\varphi}\) and hence of \(\Delta\).
This excludes spectral mass at zero for \(B_\psi\), and injectivity of the resolvent excludes mass at one.
The Borel powers in (3) thus give \(\Delta_{\psi,\varphi}^{\mathrm i t}\Delta_\varphi^{-\mathrm i t}\) in that order.
The faithful representation identifies the cocycle, which conjugates the reference action to the required modular action.

For a trace the cost splits about \(y/2\) with minimum \(q(y)/2\).
Conversely, \(q(y)/2-q(y-x)=q(x)-q(y-2x)/2\).
Equality of the two squares on \(E\) then suffices by C1253, since a finite right value with infinite left value would violate the equality at \(x^*\).

Polarization gives convergence of matrix coefficients on a dense space, and the uniform contraction bound extends it to all vectors.
The examples separate convergence to a specified weight from convergence to its corresponding form.
For the basis states the summable diagonal of \(yy^*\) bounds the forms by a null sequence, while the mass at one remains one.
In the dyadic example orthogonality makes the integrals against \(r_n\) tend to zero.
The pointwise minimizer is bounded and measurable, and the two equal halves give \(7/15\) at one instead of the required \(1/2\).
This last test excludes convergence to \(b_\varphi\) without excluding another limit.

### Source verification

I found no unresolved source attribution at the stated scope.
I checked the cited editions and accepted the external statements at their indicated hypotheses without re-auditing the foundational proofs.
Blackadar's author revision of 8 February 2017, III.2.2.28, gives the reference on every von Neumann algebra.
In Hiai's lectures, arXiv v1, pp. 5 and 63–64, the finite approximants use semifiniteness of \(\varphi\), while Theorem 7.2 (iii) and (vi) apply to arbitrary normal \(\psi\) on the given space.
Example 7.3 includes both reference weights in the convergence tests.
I checked the GNS convention and the third diagonal block in (7.3)–(7.5) on pp. 65–66.
The \((2,1)\) matrix unit gives the first identity of (7.7) at \(x=1\), with the cocycle and action of Theorem 7.6 and Definition 7.7 on p. 67.
The opposite exponents in item (C) on p. 64 agree with this multiplication, avoiding the two negative exponents printed in item (B).
Appendix A.1 supplies the spectral calculus used here.
In Hiai's standard divergences, arXiv v1, Lemma 3.4, the integrand at \(s=1\) before the factor \(1+s\) agrees at the unit for bounded normal positive functionals.
The integral over step functions serves only as a comparison.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1255_v1.md#statement) | All normal weights, the order embedding and inverse, row criterion, faithful semifinite modular case, trace criterion and convergence. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1255_v1.md#argument) | Whole argument including finite tests, extension and normality, graph distance, both convergence examples and source comparison. |
| [Finding](#finding) | [C1253](../../claims/Yin_C_A1253_v1.md#decision-reviewed-weights) | Observation correspondence at scalar marks, homogeneity on rays and trace detection on the finite left ideal. |
| [Finding](#finding) | [Hia20 U001](../literature/Hia20/Yin_U001.md#dominated-normal-functionals) | Definition 7.1(c) and Theorem 7.2 (iii), (vi), including weights without a dense finite ideal. |
| [Finding](#finding) | [Hia20 U002](../literature/Hia20/Yin_U002.md#hia20-u002) | GNS convention, relative core, closure, polar decomposition, exponent signs, (7.7) and the cocycle action. |
| [Finding](#finding) | [Blackadar III.2.2.28](../../literature/pdf/Bla06--author-2017-02-08.pdf#page=281) | Existence of a faithful normal semifinite weight, printed p. 273. |
| [Finding](#finding) | [Hiai Appendix A.1](../../literature/pdf/Hia20--arxiv-v1.pdf#page=142) | Positive selfadjoint operators, spectral domains, Borel calculus and resolvent. |
| [Finding](#finding) | [Hiai Lemma 3.4](../../literature/pdf/Hia18--arxiv-v1.pdf#page=10) | Orientation and normalization of the comparison at the unit only. |
