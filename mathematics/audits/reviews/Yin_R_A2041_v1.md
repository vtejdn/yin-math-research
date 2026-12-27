---
author: Yin
---
# Independent review of a fixed Gram factor in successive square identities

## Finding

At 2026-12-27T11:34 UTC I found that the [argument of C2074 v1](../../claims/Yin_C_A2074_v1.md#argument) establishes the [stated implications and tests](../../claims/Yin_C_A2074_v1.md#statement) in the [initial proposal](../../claims/Yin_C_A2074_v1.md#decision-initial), unfiltered Git blob `584313be360b11512de4063724eebca710717df7`.
The existence of arbitrarily long strings at fixed bounds remains open.
In particular the proposal gives a sufficient condition for counterexamples to both torsion-free questions of [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) and leaves the Task unresolved.

I reviewed the entire proposal for Yin in an isolated agent context with no role in developing or repairing the proof.
I received the fixed input and scope without the proposer's discussion, defenses or any earlier verdict on this proof.
I formed my mathematical findings from the proposal, contract and necessary mathematical inputs before consulting the selected decisions and reviews of the direct dependencies.

### The fixed factor and the infinite limit

In C1222 (4) the chosen indicator has integral one, so \(-\mathcal P(B)/(DL)\) tends to one in the notation of that formula.
One sufficiently large finite scale gives the required bounded inverse and strict negativity on a finitely generated torsion-free group.
Evaluating (2) there at all variables equal to one gives determinant \(\pm1\), hence the augmentation inverse is integral and its constant logarithm is zero.
The adjoint has the same singular law by polar decomposition in the finite algebra.
Squaring the singular values and duplicating the block therefore give \(4\mathcal P_J(B)\) with the summed trace.
Right cosets preserve this trace law for each embedding separately.

With \(k,q,K\) fixed there are finitely many coefficient arrays on at most \(K\) occupied labels at each level.
For lengths tending to infinity every finite set of marked levels is eventually available.
Stabilizing all word equalities leaves a normal subgroup of eventually trivial words, closed under taking roots because every ambient group is torsion-free.
The surviving inequalities retain injectivity of each marked copy of \(J\).
Every relation on a level's occupied labels has even length, counting inverse letters too, so word parity defines its character even if it has no extension.
Collecting coefficients in (1) uses only finitely many of the stabilized equalities at that level.

The character acts unitarily on the subgroup basis, fixes the identity vector and interchanges \(A=I-T_j\) and \(A'=I+T_j\).
On \(\ker(I-T_j^2)\) the two complementary idempotents give a bounded isomorphism with the direct sum of the eigenspaces, so their dimensions add without orthogonality.
The lower bound on \(D_j\) identifies this kernel with \(\ker A_{j+1}\).
Thus \(2^r\nu_j=\nu_{j+r}\le k\), giving injectivity on every infinite tail, and the same follows backwards from \(A_n=I\) at a finite zero endpoint.

Only now does the ordinary logarithm counting the kernel equal the omitted-zero logarithm.
Boundedness excludes positive infinity, so multiplication gives
\[
 \mathcal P_G(A_j)=\mathcal P_G(A_{j+r})-rb/2
\]
even with a vanishing determinant.
The upper bound \(k\log L\) at the right forces negative infinity at each infinite level.
Clearing denominators adds \(k\log q\), giving the finite formula as well.
Restriction to the finitely generated support subgroup preserves the law, and lifting the finitely many labels to free generators realizes a single integral template with this divergent specialization.

### Spectral comparison and uniformity

Write \(N_Y(s)\) for the summed singular mass on \([0,s]\) and \(C=AA'=A'A\ge0\).
For \(0<s<1\) I obtain
\[
 N_{A_{j+1}}(\sqrt{s/d})\le N_C(s)
 \le 2N_A(s)\le N_C(Ls)\le N_{A_{j+1}}(\sqrt{Ls/a}).
\]
The outer comparisons follow by intersecting the lower spectral space of one positive form with the strict upper space of the other, using the two form bounds on \(C\).
The projections for \(C\) commute with both absolute values since \(C\) is selfadjoint and commutes with both factors.
Each small singular space is therefore contained in the space for \(C\le Ls\) by the product norm estimate.
Their intersection vanishes by \(A+A'=2I\), so the dimension of their closed span is twice \(N_A(s)\).

For the reverse bound the space for \(C\le s\) splits orthogonally at \(|A|=1\).
On the part with \(|A|\ge1\), the map \(A\) preserves dimension and \(A'\) has norm at most \(s\) on the image.
On the other part \(\|A'x\|\ge2\|x\|-\|Ax\|\ge\|x\|\), so the roles reverse.
Each image projects injectively onto the corresponding small singular space since every nonzero vector in its orthogonal complement has strictly larger norm ratio.
Polar decomposition gives the dimension inequalities also at atoms.
Substitution of \(s=e^{-t}\) gives (2).

If the infimum of \(F_j(u)\) over all infinite strings for the fixed data and all starting levels vanished for a fixed \(u>0\), extraction from those tails would again give a valid infinite string.
Moments of the first Gram matrix stabilize by coefficient collection, and polynomial approximation on \([0,L^2]\) gives weak convergence of the singular laws after taking square roots.
Continuous functions supported below \(e^{-u}\) would then have zero integral in the limit, excluding any mass there and contradicting the divergent logarithm.
Let \(\delta>0\) be this infimum for \(u=1+\log d\), and set \(h=\log(L/a)\).
After the proposed lower iteration the argument is \(t/2^r+(1-2^{-r})\log d\le u\).
After the upper iteration it is \(t/2^r-(1-2^{-r})h\ge1\), with positive intermediate arguments.
Monotonicity and the two roundings give \(\delta/(2t)\le F_j(t)\le 2k(1+h)/t\) for sufficiently large \(t\).

### Trace and quotient restrictions

Expansion of the squared real part gives \(2\|S_j\|_2^2=\|T_j\|_2^2+\mathrm t(T_j^2)\) since \(T_j^2\) is selfadjoint.
The identity coefficient of each \(T_j\) with the required character vanishes because a character takes the identity to one.
Inserting these facts in (1) gives (5), with the next norm entering positively.
A skew-adjoint \(T_j\) gives \(|A_j|\ge I\), impossible on an infinite string.
Every nonzero \(2qS_j\) has squared norm at least one by the integral coefficient formula.
Telescoping loses at most \(K^2/q^2\) at the starting level, proving (3).
Since each positive summand is at most \(kL^2\), the fraction of positive summands is at least \(1/(4q^2kL^2)\) for \(r\ge4K^2\).

Apply the quotient map to the finite algebraic identities and use the regular trace of the image group afresh.
Under (4) the squared norms of the images of \(T_j\) decrease by \(2\|\overline S_j\|_2^2\) per step, including the last step with zero endpoint.
Combining the initial coefficient bound with the same integral spacing gives at most \(2K^2\) exceptions to skew-adjointness.
Consecutive skew-adjoint levels have equal squares by (1).
At a finite zero endpoint the backward argument with \(b=0\) gives logarithm zero everywhere.
At a skew-adjoint level faithfulness then forces the positive operator \(\log(I+\overline T_j^*\overline T_j)\) to vanish.
Thus all nonzero images form an initial segment, and the surviving upper right group unit at the last constructed link places every link in that segment.

### Local tests and the constant commutant

Centrality of \(z\) gives two copies of \(I-H\) on squaring, and exponent parity changes both off-diagonal entries in sign.
For identical copies \(D_0=D_1\) the upper right Gram block is \(-zH-z(I-H)H=z(H-2I)H\).
Its vanishing would force \(H=2I\), contrary to the logarithm.
This excludes the indicated common splitting only.
After normalization the augmented last \(A_1\) has diagonal \(I\), upper right \(-I\) and lower left zero.
Subtracting its ordinary Gram matrix from the identity gives the displayed matrix of determinant \((-1)^m\), independent of both embeddings.
For even \(m\), each pair of identical blocks \(P\) has the rational square root with off-diagonal entries \(I,P\) and zero diagonal.
If \(H=H_0\oplus H_0\), grouping one copy from each half of \(D_0=D_1\) duplicates the desired group-ring square, and inserting a fresh central letter and its inverse gives the sign symmetry.
General repetition by doubling increases the width.

The free product preserves torsion-freeness by cyclic reduction.
The added shear has square-zero off-diagonal part, inverse obtained by negating that part, identity augmentation and zero logarithm by sign conjugation.
Free reduction excludes every term involving a left \(g_l^{-1}\) from the coefficient at \(g_j\).
The remaining coefficient is \(ve_j^*\), with \(v_1=(H_e)_{11}>0\) by compressing the positive lower bound to the identity vector.
Products with the adjoints give \(\|v\|^2 e_j e_l^*\) for \(j,l\ge2\).
Subtracting the corresponding lower coordinates from \(ve_j^*\) then yields \(v_1 e_1 e_j^*\), completing the matrix units and proving the scalar commutant assertion.

### Scalar comparison

The two maps preserve the interval and contract by at most \(2c/\sqrt{1-4c}<1\).
Thus the terminal compositions converge uniformly at each fixed level, and flipping its leading independent sign exchanges the two factors in law.
The kernel and logarithmic recursions apply with scalar log cost \(-\log c>0\) in probability trace.

For the selfadjoint group-ring test \(0\le X_j\le I\) at every level, so \(I-T_{j+1}\ge0\) selects the stated square root uniquely.
Iteration puts \(X_n\) in the algebra generated by \(X_{j+1}\).
The subgroup character fixes that algebra pointwise and negates \(T_{j+1}\), giving zero mixed trace and zero covariance.
Only the coefficient \(-c\) survives at each step of the covariance recursion.
A scalar \(X_n\) would force two successive scalar \(T\)'s, both zero by symmetry, so (1) would require \(1=c\).
Faithfulness gives strictly positive variance bounded by one.
The normalized trace of \(X_0X_n\) has denominator dividing \(kq^4\), and the product of the two means has denominator dividing \(k^2q^4\).
The resulting discrete set excludes nonzero covariances tending to zero.

### Source coverage

I found no unresolved source issue in the uses reviewed here.
I checked the required constructions and conventions against [R1173](Yin_R_A1173_v1.md#finding) and [R456](Yin_R_A0456_v1.md#logarithms-and-the-polynomial-inequality).
I relied on the recorded [HS07 product formula](../literature/HS07/Yin_U001.md#affiliated-logarithms) and [FK52 finite tracial adaptation](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) at their bounded scope, including zero determinant, with normalized logarithms multiplied by the matrix size.
I did not re-audit the original papers or the upstream construction of the arithmetic circuits.
The three comparisons below supply context only.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Initial proposal](../../claims/Yin_C_A2074_v1.md#decision-initial) | Fixed proposal of 2026-12-27T11:31 UTC and declared inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2074_v1.md#statement) | All quantifiers, conditional divergence, terminal formula, (2)–(4) and local and scalar tests. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2074_v1.md#argument) | Whole proof including extraction, logarithms, spectral dimensions, trace, quotients, endpoint, covariance and free shear. |
| [Finding](#finding) | [C1222](../../claims/Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | One boundedly invertible pencil with negative logarithm from (2)–(4) and the unimodular augmentation. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Ordinary determinant products for bounded inputs, summed trace, injective specialization and unit shears. |
| [Finding](#finding) | [C1327](../../claims/Yin_C_A1327_v1.md#two-products-with-given-marginal-laws) | Comparison with (4) for matching marginal laws and a scalar discrepancy. |
| [Finding](#finding) | [C1922](../../claims/Yin_C_A1922_v1.md#two-equations-and-their-spectral-cost) | Comparison with the order-three automorphism in (1). |
| [Finding](#finding) | [C2006](../../claims/Yin_C_A2006_v1.md#statement) | Comparison with translated circuit inputs at growing depths. |
