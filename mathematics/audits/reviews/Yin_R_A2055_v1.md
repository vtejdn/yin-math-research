---
author: Yin
---

# Independent review of the full edge and the rectangle with one resolvent

## Finding

At 2026-12-27T13:59 UTC I found the full statement and argument of the [C2088 v1 submission](../../claims/Yin_C_A2088_v1.md#decision-initial) of 2026-12-27T13:56 UTC correct under the stated hypotheses.
I worked for Yin as an isolated review agent outside proof development.
I formed my judgment from the fixed mathematics, the relevant [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the necessary inputs before checking the selected dependency decisions and their review coverage.
I used no development discussions, drafts, defenses or prior verdict on C2088.
The rectangle equivalence assumes at least one test in (2).
It leaves the case of two failed tests in general sizes undecided and gives no completion of the group-ring Task.

### Positive logarithms and the choice of row

Write \(N_A(t)\) for the summed dimension above singular value \(t\).
On the low space of \(B\), requiring the image under \(B\) to lie in the low space of \(A\) costs at most \(N_A(t)\) in dimension by the rank of the high projection times \(B\).
There \(AB\) has norm at most \(t^2\), so \(N_{AB}(t^2)\le N_A(t)+N_B(t)\).
The low spaces of two summands intersect at a cost at most the sum of their discarded dimensions.
Integration gives the factor two for products, and for sums only the additional interval from one to two, bounded by the column dimension times \(\log 2\).
A contraction on the left preserves the low-space bound at each threshold, and taking adjoints handles a contraction on the right.
For a logarithmic-ring unit \(A\), the reciprocal singular law gives \(l_+(A)=\ell(A)+l_+(A^{-1})\).
Thus the factor \(C=\max(I,|B|)\) in the polar factorization costs just \(\ell(C)=l_+(B)\), since \(C^{-1}\) is contractive.
This coefficient one is essential for the growing product in (9).

C1504 applies to \(P,qP\) even if \(Q\) has no logarithmic bound.
The annulus argument gives \(\mu_P=\delta_0\), so every denominator normalized to one at zero has logarithm zero by factoring into linear terms.
For a zero-constant polynomial at \(q^{-j}P\) each monomial tends to zero in measure and its positive logarithm is dominated by that of a fixed multiple of a power of \(P\).
The sum estimate now loses \(o(1)\) on the interval from one to two by convergence in measure.
For the denominator \(I+Z_j\), integrate the tail of \(Z_j\) against \(ds/(1+s)\), using convergence in measure below one and \(l_+(Z_j)\to0\) above one.
The inverse has the same positive logarithm.
On the cut \(e_j=\mathbf1_{[0,\epsilon]}(|Z_j|)\) the denominator is bounded below by \(1-\epsilon\) for \(0<\epsilon<1\).
On its image, of the same trace, the inverse differs from \(I\) by at most \(\epsilon/(1-\epsilon)\) in norm, proving convergence in measure.
After clearing the denominator in \(D-D(0)\), the product estimate therefore gives a difference tending to zero in both senses.
The two thresholds in (5) leave at most the column dimension times \(\log(1+\epsilon)\) plus a vanishing error in excess of \(l_+(D(0))\), since the second integral starts at \(\epsilon>0\).

For C1972 conjugation gives equal nullities at the distinct powers of \(q\), and separating the integral heights gives a unit leading coefficient and a finite bound on the sum of those nullities by companion interpolation.
This uses no rationality or group realization.
C2030 applied to the coefficients of \(F(1)\) gives (6) with a common nonnegative first coordinate \(\xi\).
The inverse change of denominator lies in the ring by finiteness of the logarithm.
On the line to \(1+Q^d\), for \(|t|\le R\) and \(|\lambda|\le1/(2R)\) the negative part of \(\log|1+t\lambda|\) is bounded by \(\log 2\).
Elsewhere its area integral on this disk is bounded uniformly in \(\lambda\) by translation of the integrable singularity at zero and the constant \(\log^+(2R)\) times the area.
The positive part is bounded by \(\log(1+R|\lambda|)\).
Integration against the Brown probability gives admissibility almost everywhere on the line, hence arbitrarily near the desired row with both endpoint coefficients nonzero.

### Inversion and the slope

The lower equations substitute \(x_i=Q^i x_0\) in the homogeneous case, giving \(Q f_a(q^{a-1}P)Q^{a-1}=Q^a f_a(P)\).
Moving \(f_0(P)\) past \(Q\) accounts for \(q^{-1}\) in (7).
The last companion coefficient at zero is \(-f_d(0)/f_0(0)\ne0\), so (5) applies to both \(H\) and its inverse.
For a source in position \(j\ge1\) the extra lower solution is \(Q^{i-j}\) for \(i\ge j\) and zero otherwise.
Subtracting the tail in the first equation therefore gives exponents \(i+a-j\) in \([i+1,d-1]\) when \(i<j\), and replacing that tail by the complementary sum gives \([i-j,i]\) when \(i\ge j\).
The relations \(Q^iF(1)^{-1}=F(q^i)^{-1}Q^i\) and \(f_a(P)Q^{-j}=Q^{-j}f_a(q^jP)\) leave only full-edge entries of (6) times polynomials.
The first column uses the right entries of (6).
This proves (8) even with missing terms away from the edge.

Moving each \(Q\) to the left gives the ordered product in (9).
Averaging (5) for its factors and their inverses proves (9) for each fixed row.
As \(X^n\) commutes with \(R\), conjugating \(R\) by \(B_n\) gives \(R_n\), whose positive logarithm divided by \(n\) has upper limit at most \(4L_0\) by two product bounds.
The same bound holds for \(R_n-I\).
In (10), \(J_n(P)Q=QJ_n(q^{-1}P)\) and \(R_n Q=(R_n-I)H(q^{-n}P)^{-1}\).
All remaining factors have bounded positive logarithm for that row.
The coefficients in the fixed number of product and sum estimates are independent of the row, as needed in (11).

The common lower equations place the image of \(Y_n^{-1}Y-I\) in the column module of \(J\).
The inverse basis change keeps the first coordinate, so the off-diagonal row remains in the ring by (10).
The first diagonal block is the inverse ratio from (6) with \(t=q^{-n}\), hence has logarithm \(+n\xi\log q\).
Both endpoints of this change of basis are now controlled and C1504 and triangular elimination give (12), also for the single block when \(d=1\).
First taking \(n\) to infinity for each row and then approaching the signed permutation gives \(\xi=0\) without uniform bounds on the fixed factors.

The face assertion of C2030 now applies to every admissible row since the original normalized sum is \(I\).
The retained ratio has logarithm zero and is a unit of the ring, proving admissibility after deletion.
Division at a nonzero root uses only the available powers through \(d-1\).
For a monomial of degree \(k\), take the adjacent exponent \(k+1\) if \(k<d\), otherwise \(k-1\).
Dilation of the resulting controlled letter gives the stated resolvent by its Brown potential and inversion of the letter exchanges complementary resolvents.
C1988 propagates any nonzero parameter to all the others.
Conversely \((1+Q)^{-d}Q^a\) is a product of the resolvent and its complement.
For \(q<1\), common left multiplication by \(Q^{-d}\) preserves the left normalized entries and the ratio in (1) exactly, reversing the edge for \(Q^{-1}\).
The test for \(Q^{-1}\) is equivalent by the complement identity.

### Rectangles and the global tests

Compression to the orthogonal range projection preserves products on operators preserving the range.
The inverses preserve it too by commutation with the idempotent.
On the inverse range for \(P\), the identity \(P^{-h}Q^aP^j=q^{ha}Q^a(P^{-1})^{h-j}\) changes normalized entries only by nonzero scalar factors after relabeling.
Thus each nonzero corner admits the full-edge argument for \(Q\).
Extending the second idempotents along the first algebraic complement gives invariant summands, with no orthogonality assumption.

For selected letters \(P^\epsilon,Q^\delta\) with signs \(\epsilon,\delta\), conjugation by \(Q^{-\epsilon}P^\delta\) contracts both by \(q^{-1}\) for \(q>1\).
The ratios to the selected monomial have nonnegative powers and only the selected entry has constant one.
C2026 (5) first applies to the polynomial \(W_{v_*}^{-1}F_b\).
Its inverse \(T_{v_*}\) is controlled, forcing \(b_{v_*}\ne0\) before the rational evaluation is used.
The addition map from the direct sum and the idempotent coordinate maps are inverse affiliated maps.
Their full supports give total weight one.
C1504 applies to the polynomial matrix on the whole module and the direct sum of its restrictions, both in the respective logarithmic rings.
Applying this also to every scalar shift gives (3) and the asserted Brown measures of total mass the matrix size, allowing singular evaluations and omitting zero ranges.

In (13), \(T_{j,a}Q=q^{-j}T_{j,a+1}\) gives coefficients \(1,q^{-j}\) at the two ends of each column, also when \(d=1\).
All positive-weight evaluations are nonzero, so the right side is a global logarithmic-ring unit by (3).
Its inverse times \(Z\) gives the global resolvent without assuming that an unbounded similarity preserves membership in the ring.
The power resolvents in C1988 restrict to the same powers on each invariant range, so their limits in measure identify exactly the simultaneous idempotents.
Interchanging the axes only inverts the scale and rescales monomials by nonzero constants.

For the converse, moving \(P^j\) to the left changes \(Q\) to \(q^jQ\), giving the displayed factors with exponents bounded by \(h,d\).
C1988 supplies the rescaled resolvent.
For a new row \(t\), the inverse of \(F_b^{-1}F_t\) belongs to the ring exactly when \(t\) is admissible, by multiplying the old tuple by this inverse or summing the new tuple with coefficients \(b\).
Equation (3) gives precisely the positive-weight test.
C2030 controls the right tuple before invoking similarity by \(F_b\).

Finally \(W^*W\ge I\) and \(V_0\) is an isometry with the same affiliated image as \(W\).
Each \(H_t=tV_0\) is a bounded affiliated unit for \(t\ne0\).
The identities \(V_0H_t^{-1}=WF_t^{-1}\) and \(V_0^*V_0=I\) give the exact finiteness test for \(\ell(H_tH_t^*)=2\ell(H_t)\).
With both tests the all-ones row is admissible, so applying (3) to \(H_tH_{\mathbf1}^{-1}\) gives (4), including divergent values.
With exactly one test there is no admissible row.

### Source scope

I checked the selected decisions and applicable independent findings [R1939](Yin_R_A1939_v1.md#finding), [R1955](Yin_R_A1955_v1.md#finding), [R1463](Yin_R_A1463_v1.md#finding), [R1993](Yin_R_A1993_v1.md#finding) and [R1997](Yin_R_A1997_v1.md#finding) for the project inputs below.
I accept the recorded HS07 author-edition inspections at statement and applicability depth, using the full logarithm, normalized nonzero corners and the summed matrix trace.
I found no missing source input at this scope.
I did not re-audit the original external proofs or the entire transitive chain.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2088 v1 submission](../../claims/Yin_C_A2088_v1.md#decision-initial) | Fixed candidate and the uses of all seven direct inputs. |
| [Finding](#finding) | [C2088 v1 statement](../../claims/Yin_C_A2088_v1.md#statement) | Full edge in both scale directions, rectangle under the first test, weights, both normalizations, matrix laws and all graph rows. |
| [Finding](#finding) | [C2088 v1 argument](../../claims/Yin_C_A2088_v1.md#argument) | Whole proof including (5)–(13), the two limits, deletion, corners, global recovery and graph comparison. |
| [Finding](#finding) | [C1972 v1](../../claims/Yin_C_A1972_v1.md#decision-reviewed-free-group-fractions) | Only the Laurent unit argument for nontrivial positive real dilations, including sparse scalar rows. |
| [Finding](#finding) | [C1988 v1](../../claims/Yin_C_A1988_v1.md#decision-reviewed-dilation-resolvents) | All nonzero resolvent parameters, complementary invariant ranges, signs, commutation and limits identifying the simultaneous ranges. |
| [Finding](#finding) | [C1504 v1](../../claims/Yin_C_A1504_v1.md#decision-reviewed-affiliated-similarity) | Similarity of controlled endpoints, all scalar shifts, and rectangular recombination with summed trace. |
| [Finding](#finding) | [C2026 v1](../../claims/Yin_C_A2026_v1.md#decision-reviewed-pairs-and-graphs) | Common contraction and rational matrix evaluation in (5), with the conjugation and graph identities checked at the new size. |
| [Finding](#finding) | [HS07 U001](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Ring operations, reciprocal singular laws, logarithmic inverse criterion and multiplicativity including zero determinant. |
| [Finding](#finding) | [HS07 U002](../literature/HS07/Yin_U002.md#hs07-u002) | Brown potential and uniqueness, positive logarithmic moment, triangular rule and corner weights. |
| [Finding](#finding) | [C2030 v1](../../claims/Yin_C_A2030_v1.md#decision-reviewed-two-rows) | General finite-set scaling, independence of slopes, equivalence of the two normalizations, minimizing face and graph calculation. |
