---
author: Yin
---

# Independent review of the two product conditions in a tracial division ring

## Finding

At 2026-12-23T00:53 UTC I independently reviewed for Yin the [statement](../../claims/Yin_C_A1340_v1.md#statement) and full [argument](../../claims/Yin_C_A1340_v1.md#argument) of C1340 v1 as [registered at 2026-12-23T00:50 UTC](../../claims/Yin_C_A1340_v1.md#decision-initial).
I worked in a separate agent context and took no part in developing the proof.
For this initial review I received the fixed claim, its mathematical inputs, the applicable rules and the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) for scope.
I read the claim and checked its uses of the inputs before consulting the findings on those inputs.
I received no development discussion, author defenses or earlier findings on C1340.
C1339 v1 was open at assignment, and I subsequently checked its [accepted decision](../../claims/Yin_C_A1339_v1.md#decision-reviewed-weyl-valuation) and [R1292](Yin_R_A1292_v1.md#finding) for the same implication.

I find that the proof establishes all four assertions in the specified representation.
The scalar identity is excluded in both division closures, yet a single element in the rational closure has unbounded ratios in each.
This finding gives no completion judgment for A0006.

### The two tracial realizations

The initial pair in C1336 has \(AB-BA=1\) and generates the first Weyl division ring over \(\mathbb C\) before adjoining adjoints.
I checked the use of (1) with [R1289](Yin_R_A1289_v1.md#finding).
The dyadic estimate controls positive small singular values as well as the upper tail, with a constant for each nonzero fraction.
Moving the lower cutoff from depth \(R\) to \(R-1\) covers the closed endpoint.

On the circle a disk of radius \(\rho\le1\) about any root meets the circle in a set of arc length \(O(\rho)\), by comparison of chords and angles from any point of the intersection.
The union for the \(d\) roots thus costs \(O_d(\eta^{1/d})\) after division by the leading coefficient.
For two variables the exceptional leading coefficient has a power bound at \(\sqrt\eta\), and elsewhere the conditional estimate costs \(O_d(\eta^{1/(2d)})\).
Nonzero constants are bounded away from zero.
This proves nonvanishing almost everywhere for each nonzero polynomial and algebraic independence in the measurable algebra.
For a nonzero fraction \(P/Q\), small modulus forces \(|P|\le\eta\|Q\|_\infty\), and large modulus is handled by \(Q/P\).
The same one-variable argument applies to every extra Haar letter, giving transcendence and power bounds.

In each case \(w=2+u\) is a bounded unit with \(1\le w^*w\le9\).
Undoing the similarity gives \(D,H^{-1}D^*H\) with \(H=w^*w\).
C1337 with [R1290](Yin_R_A1290_v1.md#finding) compares these marked factors with \(D,u^{-1}D^*u\) for matrix ranks, including rational entries and scalar restrictions.
No new adjoint is taken in this substitution.
The reversed order of the adjoint pair gives \(b^*a^*-a^*b^*=1\), while the two torus variables remain commuting and algebraically independent under simultaneous similarity.
In both constructions the first two factors generate the required ring with involution before the 45 further free factors are added.
The extra factors contain their adjoints since their letters are unitary.
The finite comparisons in C1337 (1) preserve \(O_Z(1/R)\) in \(E\) and exponential decay in the logarithmic variable in \(F\), allowing constants and exponents to depend on each matrix.

### Joint ranks and exclusion at one

The comparison factors lie in free algebras since centered alternating products from the initial algebra and its conjugate by \(u\) expand into reduced words.
For an affiliated rectangle \(L_i\), the left change \((I+L_iL_i^*)^{-1/2}\) has affiliated inverse and makes the row bounded in its own algebra.
It preserves each restricted rank, and the block diagonal change preserves the stack rank.
For a matrix over an embedded division ring, elimination by affiliated units gives its division ring rank as its summed support trace.
Indeed the initial and final supports have equal trace by polar decomposition, and invertible changes preserve the kernel or the image on affiliated columns.

The two bounded Gram matrices are free over \(M_n(\mathbb C)\) by entrywise centering.
For a scalar projection onto \(U\), the meet with each kernel has trace \(\dim U-r(L_iU)\).
Thus C515 (2), checked with [R458](Yin_R_A0458_v1.md#the-atom-and-the-logarithmic-estimate), gives the maximum of \(\dim U-\sum_i r(L_iU)\) for the two rows.
The same reasoning applies to a stack \(L\) in the preceding algebra and a new free row \(P\).
On basis columns of \(U\), the inductive formula for \(\dim U-r(LU)\) ranges over exactly the subspaces \(V\le U\).
For each \(V\), the term \(-r(PU)\) is largest at \(U=V\), also for \(V=0\).
This gives C1339 (1) at every width in both constructions, including zero rows.

The Gram column beginning with \(1\) gives \(1+\sum y_i^*y_i\ge1\) in either affiliated algebra.
Each unit of \(F\) has zero kernel and both logarithmic parts integrable by its power bounds.
Hence HS07, Propositions 2.5–2.6, gives the finite additive logarithmic determinant on \(F^\times\), with value \(\log 2\) at \(2\) by trace normalization and nonnegative value on the displayed Gram factors.
These are precisely the extra hypotheses of C1339 (3).
In its valuation the leading squares at the lowest degree cannot cancel, since division on the right by a nonzero leading entry would contradict Gram nonvanishing in \(F\).
Consequently each Gram factor in (1) has nonpositive valuation, and all must have valuation zero since the commutators and the scalar do.
Taking leading coefficients preserves even the commutators of units of nonzero valuation.
The determinant in \(F\) would give \(0\ge h\log 2\), excluding (1) throughout \(E\).

### Recovery, faithfulness and the other product condition

For skew-adjoint \(s\) the commuting factors \(1\pm s\) are nonzero adjoints of each other.
Their Cayley quotient \(v\) has both supports full and modulus one, so is a bounded unitary.
As in C1329 and [R1282](Yin_R_A1282_v1.md#fractions-and-marked-generators), \(1+v=2(1+s)^{-1}\) and the inverse transform recovers \(s\).
The scalar fifth unitary supplies \(i\), giving \(a=(s_1-i s_2)/2\) and \(b=(s_3-i s_4)/2\).
The inverse of \(1+v\) need only be affiliated here.

The original five unitaries have integral complex matrix ranks by elimination.
C1330 with [R1283](Yin_R_A1283_v1.md#finding) uses 20 Haar letters to make 25 entries whose fivefold block products recover those unitaries.
The short products in C1330 (3) have distinct degrees because a nonzero degree relation requires at least five terms, even for the block containing \(i\).
The other 25 letters form the separate free family for (4).
This supplies the two free factors needed by the reduced-word argument there, so the distinct freely reduced words in the 50 new generators and their inverses are linearly independent over \(\mathbb C\).
The substitutions in both directions use rational coefficients, with \(s_j=(h_j-1/2)(1-h_j/2)^{-1}\) and \(v_j=s_j^*g_j\) in the notation of C1330.
Thus the generators lie in \(E\), and \(a,b\) lie in \(E_{\mathbb Q}\).
The constant term of \((z+1/2)/(1+z/2)\) gives \(\tau(h_j)=1/2\) by its convergent series on the circle.
This rules out the regular trace, and the abelianization of \(F_{50}\) already gives infinitely many conjugacy classes.
The hypotheses in [C1326](../../claims/Yin_C_A1326_v1.md#statement) are not imposed here.

Each division closure is contained in \(E\), where all its nonzero elements have affiliated inverses, and is stable under adjoints by the original unitaries and reversal of products.
Thus the rank, tail and scalar exclusion conclusions restrict to it.
For \(x=(1+a^*a)(1+b^*b)\), C1335 (2) with [R1288](Yin_R_A1288_v1.md#finding) applies over \(E_{\mathbb Q}\) at size one.
The two factors are self-adjoint, so \([x^*x]=2[x]\ge(m-10)e_2\) for every positive integer \(m\).
Clearing denominators and killing the remaining torsion as in [C1325 (6)](../../claims/Yin_C_A1325_v1.md#extracting-a-positive-functional-at-one-element) and [R1278](Yin_R_A1278_v1.md#the-cone-and-the-strength-of-the-test) gives the exact finite identities at those ratios.
They remain identities in \(E_{\mathbb C}\).

### The integral matrix and logarithmic orders

The block sum, triangular product and inverse border of C1330 give \(a=fT^{-1}g\) with bounded rational group algebra entries and a square affiliated unit \(T\).
The same holds for \(b\).
For \(M\ge\max(1,\|f\|\|g\|)\), truncating \(T^{-1}\) at \(e^s/M\) leaves a product of norm at most \(e^s\).
The discarded rank is the mass of \(|T|\) strictly below \(M e^{-s}\) by the reciprocal law and absence of a kernel.
It bounds \(d_a(e^s)\) by the rank comparison in C1337.
Integrating on \(0<s<R\) gives
\[
  \tau\min(R,\log^+|a|)
  \le \mathrm t\min(R,(\log M-\log|T|)_+)
  \le \mathrm t\min(R,(-\log|T|)_+)+k\log M ,
\]
where \(k\) is the width of \(T\).
Endpoint atoms do not change this integral.
The two denominator blocks are injective, and multiplying their direct sum by a fixed positive integer clears all coefficients at bounded additive cost by the same Lipschitz estimate.
C1335 (3) applies directly to the similar Weyl pair in the tracial state, giving the lower bound \(\tfrac14\log(R/\log R)-O(1)\) for this fixed integral matrix.
The summed trace on the two blocks requires no averaging.
Its upper bound follows by integrating \(O_W(1/s)\) beyond a fixed positive depth.
For each \(Z\), finite mass near depth zero and integrability of \(s^{\gamma-2}\) at infinity give the asserted moments on positive singular values when \(0<\gamma<1\).

### Source coverage

I found the sources adequate at these uses.
The [Thom and Wang v3 model](../literature/TW26/readme.md#yin) supplies the dyadic representation in C1336, which supplies the additional singular estimates.
I used [GY19, Appendix A](../literature/GY19/readme.md#the-two-factors-and-the-common-algebra) with the [tracial construction](../../claims/Yin_C_A1299_v1.md#free-amalgamation-and-subalgebras) for the free extensions.
For C515 the [enlarged kernel argument](../../claims/Yin_C_A0007_v13.md#free-vertex-projections-with-a-common-kernel-of-full-expected-support) gives an invertible expected meet in the finite-dimensional base, as required by [BBL21, Theorem 3.5(vii)](../literature/BBL21/Yin_U001.md#general-base-algebra-and-the-a0001-strategy-interface).
I used the [affiliated logarithm inspection](../literature/HS07/Yin_U001.md#affiliated-logarithms) of the HS07 author edition, pp. 3–7, for units of \(F\).
I relied on the earlier findings and external results at their recorded scopes without reauditing the original external proofs.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1340_v1.md#statement) | All four properties, quantifiers, trace and scope. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1340_v1.md#argument) | Whole proof including both realizations, joint ranks, recovery, both product tests, integral matrix and all rates. |
| [Finding](#finding) | [C1339](../../claims/Yin_C_A1339_v1.md#statement) | Both lists, joint rank formula (1), determinant (3) and exclusion (4). |
| [Finding](#finding) | [C1336](../../claims/Yin_C_A1336_v1.md#statement) | Dyadic Weyl pair without adjoints and the two tails in (1). |
| [Finding](#finding) | [C1337](../../claims/Yin_C_A1337_v1.md#one-similarity) | Marked ranks and passage to the ring with adjoints. |
| [Finding](#finding) | [C1337 free factors](../../claims/Yin_C_A1337_v1.md#comparing-tails) | Finite iteration and both tail estimates. |
| [Finding](#finding) | [C1337 changes](../../claims/Yin_C_A1337_v1.md#elementary-changes-and-rational-expressions) | Polar truncation and rank cost for the denominators. |
| [Finding](#finding) | [C515](../../claims/Yin_C_A0515_v1.md#the-logarithm-of-a-free-sum) | Nullity formula (2) on each bounded stack. |
| [Finding](#finding) | [HS07](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Multiplicativity and finiteness of both parts for units with integrable tails. |
| [Finding](#finding) | [C1329](../../claims/Yin_C_A1329_v1.md#a-common-division-ring) | Four Cayley transforms and rational recovery with the scalar unitary. |
| [Finding](#finding) | [C1330](../../claims/Yin_C_A1330_v1.md#recovering-unitaries) | Free family sizes, injectivity, ranks and rational recovery. |
| [Finding](#finding) | [C1330 generators](../../claims/Yin_C_A1330_v1.md#a-list-with-independent-short-products) | Short products, substitutions (4) and trace. |
| [Finding](#finding) | [C1330 borders](../../claims/Yin_C_A1330_v1.md#ranks-under-free-products-and-inversion) | Rational block denominators with affiliated inverses. |
| [Finding](#finding) | [C1325](../../claims/Yin_C_A1325_v1.md#a-product-identity) | Exact identities and conventions for the supremum. |
| [Finding](#finding) | [C1335](../../claims/Yin_C_A1335_v1.md#statement) | Size one of (2) in the rational division ring and tracial bound (3) for the represented pair. |
