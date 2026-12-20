---
author: Yin
---

# Independent review of the normal logarithm and the ranks of truncated power series

## Finding

At 2026-12-20T01:24 UTC an isolated Codex reviewer for Yin checked the full statement and argument of [Yin_C_A0832_v1](../../claims/Yin_C_A0832_v1.md#statement) as registered in its [initial decision](../../claims/Yin_C_A0832_v1.md#decision-initial) of 2026-12-20T01:20 UTC.
The reviewer had no part in proof development and received no prior findings, development discussion or author defense.
After reading the claim, the reviewer consulted the [A0009 contract](../../tasks/Yin_T_A0009_v1.md#contract) for scope and checked the cited source against the journal edition.

The proof establishes (1)–(6) and both reconstructions with the unnormalized matrix trace.
The orders in (3)–(6) cover all real \(\alpha\ge 0\).
The finite expansion clause applies to the limits at a fixed scale, with the coefficient spaces computed from the expansion polynomial.
This review makes no completion finding for A0009.

### Relative logarithms

Polar decomposition matches the traces off the two kernels and leaves precisely \((m-n)\log\epsilon\) in the difference between the dilation logarithm and \(2F_\epsilon\).
Trace cyclicity in the locally convergent logarithm series gives the derivative along the bounded invertible path in (7).
With \(K=P\oplus Q\), spectral calculus gives
\[
 |R_\epsilon+iK|^2=(P_\epsilon-P)\oplus(Q_\epsilon-Q).
\]
The two summands have equal trace, tending to zero by normality.
In (7) the difference of the two integrands before taking the trace contains \(D_B(R_\epsilon+iK)\) between inverses of norm at most \(1+M\).
The trace contributes at most \(\sqrt{m+n}\) times the \(L^2\) norm.
Together with the factor \(1/2\) this gives exactly the stated bound.
For each fixed derivative order, inverse differentiation leaves finitely many uniformly bounded products on the specified balls.
Subtracting the products at the two resolvents introduces the same \(L^2\) defect, also when the changed factor is an inverse.
The bounds are uniform in \(s\) and in unit directions, justifying differentiation and convergence under the integral.

In the limit the off-diagonal block across \(K\) has zero trace.
The two corners of \((KD_BK)^2\) contribute equal traces to \(\log(I+(KD_BK)^2)\), giving the factor in (1).
The \(\bar z\) derivative of the inverse in the displayed first derivative subtracts precisely the term with \(A(A^*A+\epsilon^2 I)^{-1}A^*\), leaving \(Q_\epsilon\).
Thus the factor \(2\epsilon^2\) in (2) gives the asserted trace, with limit \(\mathrm t_n(PB^*QBP)\).
These computations also cover zero and rectangular pencils without any integrability assumption at zero.

### Coefficients and scales

The image of the initial-coordinate map is taken with closure.
Deleting a zero initial coordinate identifies its kernel with \(\ker T_p(A)\), so polar decomposition gives the increment in (3) even for a nonclosed range.
Truncation gives the slope ordering.

For the self-adjoint dilation the chain space has dimension \(b_p+\ell\), where \(\ell=n+m\) and \(b_p=b_p(D)\).
Deleting the zero initial coordinate in the kernel of the pair map leaves \(b_p\) dimensions.
The coefficient pairing gives \(J\mathcal R_p\subseteq\mathcal R_p^\perp\), and both have dimension \(\ell\).
Faithfulness gives equality since the projections belong to the matrix algebra by commutant invariance.
Consequently the vertical part is exactly \(0\oplus E_p^\perp\).
On \(E_p\oplus E_p\) the remaining graph has dense domain and the same orthogonality identity identifies it with the graph of its adjoint.
Its graph projection lies in the amplified corner, giving affiliation.
Changing the last coefficient acts by the bounded invertible shear \((x,y)\mapsto(x,y+D_Bx)\) before closure, so the domain is preserved and the operator changes by \(C_p\).

At integer order the images \(y+ix_0\) are dense by surjectivity of \(S_p+iI\) on the corner and the vertical summand.
The scaled resolvents are contractions, so convergence on these images suffices, including \(p=0\) where \(S_0=D(0)\).
Between integers the zero-output chains give \(R_\alpha(t)i x_0=x_0+O(t^{p+1-\alpha})\).
The arbitrary outputs are killed in the limit by the factor \(t^{\alpha-p}\) and the \(O(t)\) error.
Their closed span is orthogonal to \(E_{p+1}\) and has its full complementary dimension \(\ell+b_p-b_{p+1}\).
This verifies both strong limits and hence the trace \(L^2\) limits by testing the coordinate trace vectors.
The upper corner of \(-\Im R_\alpha(t)\) is \(t^{2\alpha}(A(t)^*A(t)+t^{2\alpha}I)^{-1}\).
Its trace is bounded by \(n\), so dominated integration from zero recovers (3) at both endpoints as well as in each open interval.

At integer order the inverse in (7) at the limit is \(I-sD_B(S_p+sC_p+iI)^{-1}K_p\).
Bounded self-adjoint perturbation preserves self-adjointness, giving the uniform bound \(1+\|B\|\).
Compression in the trace and the resolvent identity give (6), without subtracting potentially divergent logarithms.
At fractional orders the projection limit gives (1) on the stated pair of spaces.
A norm error \(o(t^{\lceil\alpha\rceil})\) divided by \(t^\alpha\) tends to zero, which controls the scaled resolvent by the resolvent identity and each regularized logarithm by (7).
At \(\alpha=p\) this does not assert an \(O(t^{p+1})\) condition on the original nonpolynomial path.
For instance \(A(t)=t^{p+1/2}\) has zero polynomial through order \(p\), but only zero initial vectors satisfy that higher order condition for the path itself.

### Reconstruction and sources

Sufficiently many unused target rows realize every positive \(Z=B^*B\) on the original source columns.
The trace powers are complex polynomials uniquely determined on the open positive definite cone in the Hermitian real form.
The cyclic block product has one contribution for each start, giving the stated \(j\) times the ordered moment, including \(j=1\).
Arbitrary indices recover all mixed moments since \(P_{ab}^*=P_{ba}\).
The graph projection has final diagonal entry \((I+\sum x_j^*x_j)^{-1}\), bounded below for each tuple, so the inverse series used to recover the generators converges in norm.

For the zero-pencil Taylor series the selected monomial forces the matching row in each pair and hence a single cyclic order.
The \(r\) starts cancel the denominator \(r\), leaving \((-1)^{r+1}/2\) with the unnormalized trace, including the coinciding positions for \(r=1\).
Independent scalar variables also allow repeated letters and identities.
The polynomial correspondence preserves the tracial inner product, extends by density and intertwines the generators in faithful normal representations.
It therefore identifies the generated algebras and preserves the other data by functional calculus.

In the [journal edition of de la Salle](../../literature/pdf/dlS10--journal.pdf#page=2), p. 266 uses normalized matrix traces.
[Equation (1.3)](../../literature/pdf/dlS10--journal.pdf#page=6) and [Lemmas 2.1–2.2](../../literature/pdf/dlS10--journal.pdf#page=7), pp. 270–274, support the attribution of cyclic coefficient extraction.
[Theorem 0.3](../../literature/pdf/dlS10--journal.pdf#page=3), pp. 267–268, concerns translated matrix \(L_p\) data for positive \(p\) outside the even integers.
[Lemma 3.3](../../literature/pdf/dlS10--journal.pdf#page=24), p. 288, states the same bounded joint-law implication for faithful normal tracial states as the claim's final paragraph proves directly.
The source check covers these statements and the coefficient mechanism.
The logarithmic formulas are derived directly and require no extension of that \(L_p\) theorem.
The paper as a whole was outside the review.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0832_v1.md#statement) | All hypotheses and conclusions, including uniform real derivatives, all nonnegative scales, fixed-order expansions and both reconstructions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0832_v1.md#argument) | Trace differentiation and (7), the closed relation, resolvent and slope limits, the two moment extractions, generated algebras and source attribution. |
