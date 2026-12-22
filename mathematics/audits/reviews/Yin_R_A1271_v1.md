---
author: Yin
---

# Small singular values across an amalgamated product

## Finding

At 2026-12-22T22:06 UTC I found that the full argument of [C1318 v1](../../claims/Yin_C_A1318_v1.md#decision-initial), registered at 2026-12-22T22:04 UTC, establishes its statement under each of the three alternatives.
I reviewed it for Yin as a separate agent with no role in proof development.
For this initial review I received the fixed claim, the applicable rules and the scope of the necessary inputs.
I examined the proof and its inputs, using the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) to check the scope of the consequences.
I received no proposer discussion, defense or earlier review of this claim.
I used [R1270](Yin_R_A1270_v1.md#finding) and [R1068](Yin_R_A1068_v1.md#finding) for the unchanged inputs from C1317 and C1114 after checking the relevant arguments and their uses here.
I found no missing mathematical step.
The positive result concerns the specified sums and leaves the general torsion-free determinant questions open.

### The two row spaces

If \(h\in H\) and \(ghg\in H\), then \((gh)^2\) belongs to both \(H\) and \((gh)H(gh)^{-1}=gHg^{-1}\), so the intersection assumption in (1) forces \(gh\) to be an involution since \(g\notin H\).
The one-edge normal form excludes membership in \(H\) for alternating products of letters outside \(H\), even after multiplication at the end by a letter in \(H\).
Centering by the normal expectation and extending separately gives freeness, which passes to the matrix algebras by entrywise centering.
Distinct cosets give \(E_H(x^*x)=\sum_{j\ge0}x_j^*x_j\).
All subgroup spectral laws use the same trace by the identical copies of the regular action on right cosets.

Each row and each proposed complementary row is surjective, and the two in each pair are orthogonal.
Their initial projections therefore have summed trace one each and add to \(I\).
The graph in (5) has a bounded inverse onto its first coordinate.
The two outputs on it are \((g+b)\xi\) and zero, so \(T\le\sum_i L_i^*L_i\) gives the claimed form bound.
The projection to the closed low spectral subspace is injective there because the complementary subspace has strictly larger form on every nonzero vector.
This works also for a cut at zero.

For (6), the equal-sign words in \(pSpS\) cannot be trivial by the second part of (1).
The opposite signs force both intervening \(H\)-letters to be trivial by the first part, also with \(g\) inverted.
This gives the two products of diagonal traces by separate normality.
The retained first moment is at least \(a(1/2-\epsilon^2)\), with the discarded part including the atom at \(\epsilon^2\).
Squaring and dividing by the second moment yields (6) for \(a>0\), and \(a=0\) is immediate.
The numerator factor is at least \(1-1/(25l)\), giving both stated estimates with denominators at most \(3/2\) and \(1+1/(8l)\), respectively.

### The second factor and the double

In (7) the truncated inverse on \(e_0\) has norm at most \(1/(4D\epsilon)\) and entries over \(M_H\).
Thus the translated rows remain orthogonal in the trace \(L^2\)-norm, and summing them costs at most \(\sqrt l\) in operator norm since the normalized stack is a partial isometry.
The split through \(1/4\) costs at most \(\mathrm t(e_0)/16\).
Right multiplication gives the strict rank bound by passing to adjoints and comparing positive singular cuts.
Also \(V=VQ_2\) gives the first comparison with cost \(D\).

After the invertible coordinate change the full stack has one identity coordinate and the column \(A_x\) on the other.
Transporting any low subspace in \(p\) through the change preserves its dimension and raises the threshold by at most \(2+M\).
The identity contributes no mass since \(C_1\epsilon<1\).
In (8) the codimensions of the two closed low subspaces inside \(p\) add as an upper bound on the codimension of their intersection.
The two copies have identical laws since the embeddings agree on \(p\).
The row subtraction and coordinate change cost at most \(2\sqrt2 D(2+M)\epsilon\) in the final threshold, covered by \(C_2\epsilon\).
The square operators \(d,d^*\) have equal laws of their moduli including zero by polar decomposition.
Individual injectivity supplies \(t_0\) by continuity at zero.
For \(a\ge1/(4l)\) the stipulated mass costs at most \(a/25\), leaving \(0.48a\) after division by two.

### The finite moments

Removal of a terminal positive \(u\) is injective on the tested basis vectors.
Left multiplication by \(H\) preserves the test and left multiplication by \(u\) changes it only at the identity, including when a single \(u^{-1}\) cancels.
Thus the diagonal contraction commutes with \(p\) and the compressed commutator is rank at most one with norm \(\|U\delta_e\|\cdot\|R(\delta_e,0)\|\).
The two summands each have norm at most \(t\) by the left and right cuts.
The common strict upper cut has trace \(a-r\), hence \(\tau U=1-a+r\ge r\).
The squared trace \(L^2\)-norms of the two rows of \(R\) add to \(r\), and the norms differ by at most \(t\sqrt r\) since \(u\) is unitary.
For \(t\le1/4\) this excludes \(\tau R_{11}<r/8\), giving \(r\le 2\sqrt8\,t\).
The remaining range uses \(r\le1\).

As \(pQp=|Vp|^2/2\), the bound in \(p\) is \(6\sqrt{2y}\le9\sqrt y\).
Integrating against \(m(1-y)^{m-1}\) accounts for both endpoints and gives at most \(9/\sqrt{m+1}\) by concavity.
The two signs give both \(Q_1\) choices after substitution.
Each monomial has at most \(m\) occurrences of \(u^{\pm1}\), since the diagonal entries of \(Q\) are constant.
Reduction can only lower this count.
Condition 3 therefore preserves the identity coefficient, and independent entries at each occurrence allow separate normal extension before specializing to \(p\).
Bernoulli's inequality includes \(y=1/(2m)\), and \(40/\sqrt m\le 0.004/l^2\le a/(4l)\) on the required range.
This proves (9).

### Thresholds, shifts and consequences

Combining (6) or (9) with (7) when the first row retains \(1-1/(4l)\) gives excess \(11/(16l)\) before the error.
The remaining two bounds \(0.64+15/32\) and \(0.64+0.48\) exceed \(1+1/(10l)\).
Thus (10) holds for both pairs, and dividing by two gives exactly the range \(\mathrm t(p)/2\le1/2\) of C1317 with \(q=2\).
The proposed \(\psi\) majorizes even the undivided error, covers the unused larger thresholds and is bounded, nonincreasing and vanishing at infinity.
This gives injectivity regardless of moment finiteness.

For \(Y_x=\log^-a_x\), the weighted ray integral of the column term from \(V>0\), multiplied by \(\beta\), is at most
\(\tau\big(((Y_x+\log C_1)^\beta-V^\beta)_+\big)\).
This follows by integrating the indicator for each singular value, and equality at a single threshold does not affect the integral.
The bound gives (3) and uniform tail control for every \(\beta>0\) under the common parameter bounds, since \((Y_x+\log C_1)^\beta\le C(1+Y_x^\beta)\).
In (5) the normalized law of \(T\) is multiplied by two and the logarithmic threshold doubles.
Hence the excess moment above \(V^\beta\) on the left is bounded by \(2^{1-\beta}\) times the normalized excess moment of \((\log^-T)^\beta\) above \((2V)^\beta\).
These excesses control uniform integrability by doubling the cutoff.
For the power estimate the fixed threshold stays strictly below the column lower bound after scaling, and (5) doubles the power exponent.
A bounded scalar shift changes only the common norm bound.

Truncation costs at most \(\int_0^\eta C t^{\gamma-1}\,dt\), and the closed-cut comparison in both directions gives the quantile Lipschitz bound even at atoms.
Balancing this cost with \(|z-w|/\eta\) yields the stated Hölder exponent.
For the bounded operator the Brown potential includes all zeros, and the bound just proved makes it finite.
The test Laplacian integrates to zero and its scaling factor \(r^{-2}\) cancels the planar area factor, so the disk bound is uniform on compact sets by working on a larger disk.

The one-coset exterior terms of \(h+b_0\) and its adjoint are unitary.
For the complex group ring consequence, normal form separates the exterior terms in the two copies.
The assumed injectivity on the double includes each nonzero coefficient over \(H\), so omitting a zero atom in its determinant costs nothing.
The inequality \(A_x^*A_x\ge x_j^*x_j\) for each exterior coefficient suffices by the threshold comparison.
For integral singleton cosets the modulus is at least one.

Bounded integral coefficient sum controls \(M,l\) and leaves only finitely many ordered coefficient lists for \(d\).
Cyclic reduction proves torsion-freeness of each double, and eventual triviality of a positive power forces eventual triviality of its root.
The limit marked quotient is therefore torsion-free.
The first moment stays positive, and weak convergence on the common compact interval gives the required lower bound on each closed interval \([0,s]\), since \(1/j^2\le s\) eventually for \(s>0\).
Continuity from above contradicts injectivity in the quotient.
This supplies a common \(t_0\) without an explicit rate.
Conversely a nonzero integral scalar with nontrivial kernel has kernel trace in \((0,1)\) by faithfulness, violating complex strong Atiyah.
The conditional torsion-free **matrix** in C1114 then has divergent first logarithmic moment on the positive spectrum, sufficient for both negative answers.

### Source completeness

I found the recorded sources adequate at the uses below.
I checked the normal-form application against the [DW13 v3 source account](../../claims/Yin_C_A0377_v4.md#source-and-limitation-boundary), the tracial operations against AP18 and the Brown measure convention against HS07.
The general-base input in C1317 uses [BBL21 (3.7)](../literature/BBL21/Yin_U001.md#upper-half-plane-subordination-without-a-kernel-hypothesis) at positive regularization with bounded free projections.
I accepted these established inputs at their recorded statements and applicable hypotheses without a new audit of the original proofs.
The proof of C1114 is reused only for its conditional matrix implication.
This review makes no Task completion decision.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1318 statement](../../claims/Yin_C_A1318_v1.md#statement) | All three alternatives, moments, uniformity, shifts, Brown measure and consequences. |
| [Finding](#finding) | [C1318 argument](../../claims/Yin_C_A1318_v1.md#argument) | Whole argument including (5)–(10), strict and closed cuts, trace conversion and applications. |
| [Finding](#finding) | [C1317](../../claims/Yin_C_A1317_v1.md#statement) | Both tests and all conclusions (1)–(4) with normalized trace over the full matrix base. |
| [Finding](#finding) | [C1311](../../claims/Yin_C_A1311_v1.md#recovering-a-stack-of-coefficients) | Orthogonal coset rows with the split changed to one quarter. |
| [Finding](#finding) | [C1292](../../claims/Yin_C_A1292_v1.md#rank-with-free-group-coefficients) | Terminal-letter contraction and commutator as adapted to the free product. |
| [Finding](#finding) | [C377 v5](../../claims/Yin_C_A0377_v5.md#the-algebraic-finite-graph-interfaces-and-their-applicability) | DW13 v3, Proposition 3.7, Corollary 3.9 and Remark 3.13(ii) for a single edge. |
| [Finding](#finding) | [C373 v3](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Subgroup regular actions and preservation of spectral laws. |
| [Finding](#finding) | [C448](../../claims/Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold) | Equation (4) for closed low cuts on graphs, restrictions and perturbations. |
| [Finding](#finding) | [C1114](../../claims/Yin_C_A1114_v1.md#statement) | Conditional torsion-free integral matrix with divergent first logarithmic moment. |
| [Finding](#finding) | [HS07](../literature/HS07/Yin_U002.md#affiliated-brown-probability) | Theorem 2.7 and (2.15), author edition, pp. 7–8, for a bounded operator. |
| [Finding](#finding) | [AP18 spectral calculus](../literature/AP18/readme.md#central-spectral-variables) | Sections 2.2 and 7.2 of the 338-page draft for spectral cuts and polar supports. |
| [Finding](#finding) | [AP18 expectation](../literature/AP18/readme.md#expectation-as-orthogonal-projection) | Theorem 9.1.2 and Remark 9.1.3, the trace-preserving conditional expectation. |
