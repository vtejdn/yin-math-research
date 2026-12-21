---
author: Yin
---

# Independent review of alternating chains of linear forms

## Finding

At 2026-12-21T14:59 UTC I independently inspected the full [statement](../../claims/Yin_C_A1102_v1.md#statement) and [argument](../../claims/Yin_C_A1102_v1.md#argument) for Yin in the working version with Git blob hash `39fead8a03220fab3021bda3d88df0f3bb7f13bb`.
I was a separate reviewing agent with no role in developing or repairing the proof.
I received the fixed input, review scope and human objective, without development dialogue or author defenses.
I formed my initial findings from the mathematics and necessary inputs before consulting the assessment tables or earlier project reviews of the inputs.

I find the statement proved, including the comparison for arbitrary sequences approaching the infimum, both annihilator assertions in dimension five and the filtered and nonsplit cases.
The result excludes triples in dimension five and leaves the existence of a single zero product there undecided.
This review covers no Task completion.

### Coefficients and supports

Conjugation on the group fibers introduces \(\rho_W(gh)\rho_W(h)^*=\rho_W(g)\) and multiplies the summed trace by \(\dim W\).
Inversion of a twisted denominator is legitimate over \(D\) because its affiliated inverse rules out a nonzero right kernel over the division ring.
Tensor composition and intertwining with symmetric multiplication give the same coefficient transport in both parenthesizations.
For the balanced chain each twisted column has a left inverse, and simultaneous transport of an adjacent pair commutes with the exchange.
Thus the nonzero tensor is alternating, which also handles \(r=1\).

The invariant vector \(v\) gives (2) by taking the adjoint of the twisted left action on \(v\).
The formula reverses balancing, squares to the identity on the generators and preserves their commutations under reversal.
In particular \(F^\#\) is nonzero over \(D\).
The range of \(F^\#p\) has trace \(\tau(p)\) and lies under \(\Phi_{\bar V}(q)\).
The initial projection of \(\Phi_{\bar V}(1-q)F^\#\) lies under \(1-p\), giving the complementary estimate in (3).

Trace scaling preserves the quotient ideal and gives normality by faithfulness on increasing bounded nets.
The stated common denominator \(b\) has full support and \(b x_i^*x_i b\le1\).
The further right denominator for \(c^{-1}yb\) in the product calculation reduces both products to bounded identities with full-support denominators.
Hence constant inclusions preserve the affiliated columns, their polar data and the identities used in (3), also after each finite iteration.

### The exchange and its compression

Contraction against \(v\) pairs each Fourier matrix with \(\rho(g)^*\) in the ordinary matrix trace, giving the stated adjoint pairing with \(\Phi\).
The identity coefficient gives the first trace in (4).
For the second, exchange interchanges the matrix factors and the \(g^{-1}\) coefficient supplies the adjoint, so the trace sums the squared moduli of the coefficients of \(T(P)\).
The sums converge by the tracial \(L^2\) identity for Fourier coefficients.
The bounded trace identities with \(P=ff^*\) and first trace \(\tau(f^*f)\) hold even before imposing the partial isometry condition, so passage through the quotient needs no special representatives.

Left multiplication by \(\Phi(a)\) is invertible on the \(\Phi(p)\) corner and preserves the initial support \(q\) of the column.
The next twist has initial projection \(\Phi(q)\), so its product with \(G\) has rank \(u_G(q)\).
The range is alternating and lies in \(\Phi(P)\), where \(\Phi(f)^*\) is isometric.
Removing this \(-1\) subspace of trace \(m\) leaves trace \(w+m\) on a corner of size \(rw-m>0\).
The trace of the square there is at least \((w+m)^2/(rw-m)\).
After restoring \(m\) and dividing by \(w\), the function in (5) has derivative \((r+1)^2/(r-s)^2\) at \(s=m/w\).

### Uniform cuts and variation of the multiplier

For fixed \(p\), removing the absolute value of \(\Phi(p)F\) preserves the ranks at all \(E\le p\) because it is invertible on its support in the affiliated algebra.
Failure of (8) would give a single projection \(E\) in the next ultrapower for which \(\tau(g(f_0^*\Phi(E)f_0))\le l(\tau E)-\eta\) for every continuous \(g:[0,1]\to[0,1]\) vanishing near zero.
Continuity of \(l\) and the constant inclusion of \(f_0\) justify this bound.
Monotone convergence to the support trace contradicts the defining lower bounds there.
Uniformity across different \(p\) or different numbers of iterations is unnecessary.

On the cut in (8) the compressed positive operator has quadratic form at least \(\epsilon e^{2t}\) times the squared norm.
Projection onto the closed upper spectral interval is therefore injective on the cut, including at the threshold.
The shifted trace integral in (9) starts below the spectrum and drops only a nonnegative upper tail.
For the linear bound \(\int_{-R}^R x_t\,dt=\tau H+Rh\), giving (10).
For \(p=1\) the maximum of the three affine bounds has endpoint values zero and one.
The increasing slopes \(z\) have mean one, and the common mass of the deviations on either side of one equals \(\max_t(t-l(t))\le\delta\).
Bounding their squares by the respective factors \(1-c\) and \(r-1\) gives the second variance bound, while \((z-c)(z-r)\le0\) gives the first.
The closed spectral tails give the quantile identity even at atoms, and Cauchy–Schwarz yields (11).

The arguments of the two logarithms remain positive and invertible in their respective corners along each variation.
Cyclicity in the locally convergent series gives the trace derivatives, and differentiating the range projection gives the two off-diagonal terms in the proof.
The pairing makes the first variation in direction \(-T_i\) equal to \(-\tau(T_i^2)\).
The second derivative bound \(2r^2w\) yields the remainder \(\lambda^2r^2w\) per step.
Positivity and pairing with \(1-p\) give support under \(p\), so the iterates remain invertible there.
Conjugation by the polar unitary preserves the tracial \(L^2\) norm of \(H\), and the regularized square root estimate also covers \(H=0\).
This gives (12) with the unnormalized corner traces.
For fixed \(\eta,\lambda\), the cut constant disappears after division by \(n\lambda\) and passage to the limit.
Every average bounds the infimum from above, and boundedness allows the successive limit points in the second estimate, proving (6) and (7).

### Chains and filtrations

The relative error in (6) after division by \(w\) tends to zero since \(w/h\to c_F\ge1/r\).
Thus (13) applies even to shrinking corners, while at \(p=1\) the actual ratio in (5) is one.
The increasing map in (13) takes \(j/(r+1-j)\) to \((j+1)/(r-j)\) at each admissible step.
The strict full-projection bound \(c_F<1\) gives \(2k<r+1\) for \(k\ge2\).
For \(2\le r\le4\) the required \(1+4/(r-1)\le r-2\) fails.
For \(r=5\) the two bounds give \(1/2\le c_F\le3/4\) and \(\delta_F\ge1/(5-c_F)\ge2/9\).
The bounded upper estimate excludes a limit \(m/w=5\), and inversion of (5) gives the asserted limsup with maximum \(11/31\).
Two partners linearly independent over \(D\) on the right would retain joint rank two under every invertible full multiplier, forcing a lower bound of five against an infimum at most three.
Reversal exchanges the one-dimensional right space for the reversed pair with the left space \(DF\) for the original pair.

For different highest blocks, producing the opposite order would require raising one of the block indices.
A nonzero top coefficient has invertible diagonal twist over \(D\), so the mixed component survives symmetrization.
For a common block, applying \(\sigma^{k-l-1}\) to the adjacent relation gives precisely the two consecutive rescaled columns in the proof.
On group coefficients these powers act already on \(\mathbb C Q\), and invertibility of a nonzero twisted coefficient can be tested over \(D\) using only the unitary twist there.
I checked [C425, (9)](../../claims/Yin_C_A0425_v1.md#the-first-moment-on-the-kernel-of-a-group-quotient) and [(10)](../../claims/Yin_C_A0425_v1.md#alternation-along-an-actual-zero-product) directly.
The augmentation quotient detects every nonzero first-order class, and the two zero constant terms force the degree-two part of the truncated exponential product to use just the two first moments and the constant one of the section factor.
This agrees with the [independent inspection of these formulas](Yin_R_A0367_v1.md#cosets-and-alternating-tensors) and requires no splitting.

### Sources and limits

I found the source evidence adequate for these uses.
I checked [Lück–Linnell, arXiv v3, pp. 9–10](../../literature/pdf/LL18--arxiv-v3.pdf#page=9), including Definition 2.2 and Theorem 2.3(3).
The theorem identifies \(D\) as division closure despite the [reversed names before the diagram](../literature/LL18/Yin_U001.md#closure-notation-and-the-division-ring-criterion).
Inversion on the group basis and transposition take the right multiplication convention to left convolution, preserving kernel projection trace and the quantifier over all matrices.
The equivalence is used only for torsion-free \(Q\) with complex coefficients.

In the 338-page Anantharaman–Popa draft I checked [§5.4, pp. 75–76](../../literature/pdf/AP18.pdf#page=81) and [§7.2, pp. 102–105](../../literature/pdf/AP18.pdf#page=108).
Proposition 5.4.1 gives the tracial quotient without a factor assumption.
The argument uses no projection lifting from Lemma 5.4.2.
Proposition 7.2.3 and Theorem 7.2.8 apply to the polar and spectral data and closed operations, with matrix traces rescaled to states when needed.
Unitary conjugation suffices for the polar statement, avoiding the [problem with the neighboring commutation remark](../literature/AP18/Yin_U003.md#polar-commutation).
I accept these external statements at this scope without a full review of their proofs.

I checked the [polynomial convention](../../claims/Yin_C_A0426_v1.md#the-polynomial-ring) and the [scope of the graded examples](../../claims/Yin_C_A0430_v1.md#statement) against their selected decisions and the corresponding [polynomial](Yin_R_A0368_v1.md#twisted-polynomials) and [graded rank](Yin_R_A0372_v1.md#graded-rank-tests) reviews.
The unitary twist is constructed here independently of the sofic models.
The ordinary graded examples supply context only, and the proof draws no general domain or generic rank conclusion from them.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1102_v1.md#statement) | All chain, dimension-five, filtered action and quotient assertions with their stated quantifiers. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1102_v1.md#argument) | Whole proof through (13), both rank estimates, all limiting arguments, reversal and the filtered and nonsplit applications. |
| [Finding](#finding) | [Division criterion](../../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) | LL18, Theorem 2.3(3), torsion-free complex case and trace conventions. |
| [Finding](#finding) | [Affiliated operators](../literature/AP18/readme.md#central-spectral-variables) | Polar and spectral data and closed algebra operations in finite tracial algebras. |
| [Finding](#finding) | [Tracial ultrapowers](../literature/AP18/readme.md#tracial-ultraproducts) | Bounded sequence quotient, ultralimit trace and application at each finite iteration. |
| [Finding](#finding) | [First moments](../../claims/Yin_C_A0425_v1.md#decision-reviewed-first-order-tests) | Formulas (9)–(10), nonsplit section factors and alternation of balanced products. |
| [Finding](#finding) | [Polynomial convention](../../claims/Yin_C_A0426_v1.md#decision-reviewed-twisted-polynomials) | Right coefficients and degree twists only. |
| [Finding](#finding) | [Graded rank tests](../../claims/Yin_C_A0430_v1.md#decision-reviewed-graded-rank-tests) | Comparison of the scope of ordinary examples and the remaining questions for twisted models. |
