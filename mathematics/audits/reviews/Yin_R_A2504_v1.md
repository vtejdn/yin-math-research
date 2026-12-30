---
author: Yin
---
# Tensor correction rates from integer rank gains

## Finding

At 2026-12-30T09:04 UTC an isolated agent who took no part in developing the proof independently checked the entire statement and argument of C2526 v1.
The initial inputs were the mathematical text, the five fixed mathematical dependencies below, the A0006 v2 contract and the applicable rules.
No earlier review, assessment, development discussion or author defense entered the finding.

**Mathematical conclusion.**
The argument establishes (1)–(11) with the stated quantifiers, including both finite endpoints and the empty case.
I found no gap in the proof or in the use of the specified inputs.

### Integer targets and cuts

A witness for a row gain extends by zero off its cut component.
After the uncounted rows are suppressed, restricting the witness to the new component preserves its pairing with the current row and its vanishing on earlier rows.
Every uncounted row of \(EB\) is zero.
The component tests are measurable by finite witnesses and countability, including the test for a site to occur in a component larger than a fixed size.

For \(V=EB\) and \(H=I+uVV^*\), the minimizing vector at \(i\) is \(\delta_i\) minus the inverse past compression of \(H\) applied to the past part of \(H\delta_i\).
This formula gives covariance, measurability and locally uniform derivative bounds because the compression dominates the past identity.
The normalized images under \(H^{1/2}\) are orthonormal even for a dense order.
Faithfulness of the finite stationary trace makes the resulting isometry unitary.
Differentiating each log minimum drops the past derivative by orthogonality and yields the corresponding conjugated diagonal of \(H^{-1}VV^*\).
Integration from zero therefore gives the trace identity for jointly random entries and order.
Projection onto the earlier kernel leaves the adjoint of the restricted row and the identity term contributes at least one.

On a rank gain the old integer kernel lattice has covolume equal to the new covolume times \(j/d_i\), since a lift of the positive generator \(j\) completes a basis and has that perpendicular length.
Rationality ensures that the generator exists.
A nonzero coordinate restriction at a deletion gives the same formula with norm at most one, and a zero restriction leaves the covolume unchanged.
Thus the row log norm bounds the charge increase above, and column changes are nonpositive.
With bounded sizes the finitely many inclusion and exclusion conditions for a nontrivial component give both endpoints of its lifetime.
Stationarity balances the charges at these endpoints with finite expectations.
Compactness of initial segments and local finiteness give a finite maximum size at each site under the all-cuts hypothesis.
After deleting edges at sites with large maxima, the component at a fixed insertion eventually stabilizes.
The log norms, extended by zero at zero gains, are bounded above by \(\log^+\|B\|\) using a deterministic norm bound.
Reverse Fatou gives the second part of (6), including integrability, so conditional Jensen gives (5) for positive density.
Zero density is immediate.

Trace monotonicity on \(Y^*EY\) and the product spectral law give (1).
The positive-spectrum moment has value \(r\) at zero from the right and derivative \(rL\), allowing \(-\infty\) by monotone convergence below one.
For triangular blocks, earlier rows vanish on later columns and all unselected columns leave first.
During the insertions in one block the gains telescope to its actual rank, including deficient blocks.
Redistributing these nonnegative bits on the finite block preserves their expected sum without a block size moment.

### The upper rates

For \(H,J\ge0\), the derivative of \(\tau\log(I+H+sJ)\) is \(\tau(J^{1/2}(I+H+sJ)^{-1}J^{1/2})\).
Inversion reverses the positive order, so omitting \(H\) increases this derivative weakly even without commutation.
The two-square bound and Jensen on the \(E\) corner leave a gap at least \(-\gamma\log(1-\eta/4)\ge\eta\gamma/4\) in (7).
At each \(n\) the norm alternative gives \(W_1=0\), while the mean alternative bounds its support trace by \(\gamma/J_n\) and gives \(\|EUYW_1\|_2^2\le\|T\|^{2n}\gamma H_n\).
Jensen on that support and monotonicity of \(x\log(1+c/x)\) bound the loss relative to \(\eta\gamma\) by \(O(n\eta e^{-\sqrt n})\), also allowing zero support.
The alternatives may switch with \(n\).
The remaining argument of the logarithm uses \(u_n=e^{-an+o(n)}\) since \(\log(1/\eta)=o(n)\).
This proves (8) without independence assumptions.

For arbitrary contractions, the derivative of the log conditional moment at zero is \(L\).
For \(a>L\) one fixed positive moment therefore contradicts (8) exponentially along the given sequence, also when \(L=-\infty\).
With \(U=I\) the truncated contraction on \(E\) has \(\rho\ge\eta/(Cn)\) for some fixed \(C>0\) by the scalar logarithm estimate.
C2525 (3) at \(c=\rho/4\) gives (9) on a stationary extension.
The Gram inverse then gives simultaneous columns of squared norm at most \(4u_n/\rho\) with the identity output on \(F\).
Putting \(F\) first, finite approximation at each fixed \(n\) and renormalization at the chosen site give earlier error at most one and squared norm at most \(8u_n/\rho\).
C2483 only asks for existence at a successful site.
The order thus has success density at least \(\gamma\rho/4\ge r^n e^{-o(n)}\), with parameters \((-\log r,0)\), including \(r=1\).
This is precisely the upper bound by \(A_*\).

### Attainment and the scope of the tests

A fixed tilt preserves rank and finiteness of the conditional log mean by comparison of the input Grams.
Integrability suffices for the truncated weak law on the positive product law.
The diagonal weights of the tensor support projection give the product word law of \(w\).
The trace of \((I-F)P\) is bounded by that of \((I-F)Q^{\otimes n}\) by compression, with no commutation assumption.
The type count uses continuity of entropy also at zero coordinates.
Consequently \(\rho=\tau(FPF)/f\ge\exp(n(\log r+K(w))-o(n))\).
For C2525 (3) on \(FPF\), rationalizing the square-root difference gives numerator \(\rho/n\) and denominator at most \(2\sqrt\rho\), including \(\rho=1\).
This yields (11) and relative density tending to one.
The squared diagonal entries of the tilt on these words are at most \(\exp(nw\cdot t+o(n))\), so conjugating by its inverse gives \(EYY^*E\ge v_n\rho\exp(-nw\cdot t-o(n))E/(4n^2)\).
Jensen on the positive coordinates gives \(w\cdot t-K(w)\le\log D(t)\).
The corner right inverse therefore realizes the required fixed-tilt bound.
Increasing cutoffs controlling both the relative density error and the rate error permit all large \(n\) at the supremum, even without a maximizing tilt.

With \(F=I\), the same selection bounds the compression of \(g(H)^2\) below by a positive scalar on \(E\).
Thus \(V^*V=E\), \(V=VE\) and \(Hl(H)V=V\).
The bound \(xl(x)^2\le2/v_n\) gives the rate \(L\) with a contraction on the left.
In both constructions the order of pairs makes exactly the diagonal ones of \(B=E\) count.
For integral inputs the discontinuous spectral projection is used only to select the diagonal bits.
The functions needed to construct \(U,W\) from those bits and the finite propagation input are continuous on the relevant compact spectra, using the corner gaps.
Rational polynomial approximation, retaining the right \(E\) and scaling the left approximation down when needed, permits arbitrarily small prescribed positive errors at each \(n\) with a bounded factor in squared cost.
An error below \(1/2\) in norm also suffices in (2) by its left support.

The two equal rows give \(r=1/2\) and positive tilted eigenvalue \(2D(t)\), hence the stated difference of rates.
Allowing squared error \(\gamma\) removes all rate control by the identity target with zero multiplier.
For nonzero integral inputs of coefficient sum \(m\), \(1\le\operatorname{Tr}_G(TT^*)\le krm^2\) follows from integrality and the operator norm bound.
Thus both the factor \(kr/2\) converting \(L\) to \(\mathcal P\) and its reciprocal are bounded at bounded size and coefficient sum, as is the loss \(-\log r\).
The rates characterize individual finiteness and uniform lower bounds with sequences and sublinear losses allowed to depend on the input.
Right cosets preserve the regular trace law and the zero input is separate.
This equivalence supplies no common lower bound or resolution of the original torsion-free questions.

**Source scope.**
The five cited mathematical texts supply the stated interfaces.
I found no missing substantive external input in C2526.
The review covers their use here, without a separate certification of their full upstream proofs, a literature priority search or a Task completion review.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2526 statement](../../claims/Yin_C_A2526_v1.md#statement) | All hypotheses, rates, endpoint and approximation quantifiers, examples and equivalences. |
| [Finding](#finding) | [C2526 argument](../../claims/Yin_C_A2526_v1.md#argument) | Whole proof, including integer targets, the error and cost bounds, both constructions and direct interfaces. |
| [Finding](#finding) | [C2525 positive contractions](../../claims/Yin_C_A2525_v1.md#statement) | Formula (3) on the truncated Gram and on both spectral compressions, with expected densities on stationary extensions. |
| [Finding](#finding) | [C2483 critical density](../../claims/Yin_C_A2483_v1.md#the-critical-density) | Formula (5), the tilt comparison and the finite witness test at zero error exponent. |
| [Finding](#finding) | [C2462 cut argument](../../claims/Yin_C_A2462_v1.md#argument) | Past minima, transport of component changes and passage beyond bounded sizes for random scalar entries. |
| [Finding](#finding) | [C512 stationary trace](../../claims/Yin_C_A0512_v1.md#removing-edges-by-a-phase-comparison) | Cyclicity and faithfulness for bounded covariant fields, after division by the type count. |
| [Finding](#finding) | [C2465 triangular form](../../claims/Yin_C_A2465_v1.md#the-triangular-form) | Block order, absence of forward edges and redistribution with actual block ranks. |
| [Finding](#finding) | [A0006 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Omitted-zero normalization and the scope of individual and bounded-complexity tests. |
