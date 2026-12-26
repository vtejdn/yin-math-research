---
author: Yin
---

# Common perturbations for repeated simple factors

## Finding

At 2026-12-26T15:47 UTC an isolated agent working for Yin independently checked the full statement and argument of [the common perturbation comparison](../../claims/Yin_C_F0628_v1.md#statement), version 1 as proposed at 2026-12-26T15:38 UTC.
The reviewer had no part in developing the proof and received the fixed candidate, its listed mathematical inputs and the Axis B scope.
No development discussion, author defense or prior review was consulted.

**Verdict.** The argument establishes (2), its weak convergence criterion, the two-copy example, (9), (10) and the realization (13) with the stated middle solution.
I found no mathematical gap requiring repair.
I checked the interfaces to the fixed inputs below and used the accepted Carbery–Wright statement in CW01 U001 without reviewing its original proof.
This finding does not re-audit the entire proof chains of the cited Claims or decide Axis B.
In particular, the comparison leaves the oscillation of the joint test on general original arrays open.

### The common maximum

The two-sided compression kills every correction from \(N_z-M_z\) because its terms either vanish on the physical complement of \(E\) or have range in physical copies of \(E\).
In the determinant expansion each minor of the added block matrix is zero unless its row and column counts agree separately in each copy.
Identifying variables leaves this condition intact.
The complementary permutation has zero total column-block minus row-block displacement.
Only entries incident to exceptional axes can step down, so at most \(2u(b-1)\) entries step up.
Together with the at most \(2u\) exceptional entries this accounts for every free row and every level-dependent entry.
Jacobi's identity gives (3) with total inverse degree at most \(d=2bu\).
The degree bound \(m_a\) on each rank-one line follows because each minor is affine on that line.
Cancellations are taken inside \(G\), and \(G=0\) would force \(P\) to vanish also at the possibly singular \(D^0\).
This contradicts \(\det A_0\ne0\) off the exceptional levels.

For the upper bound, each inverse diagonal variable in singular bases has exponent at most \(m_a\).
After multiplication by the determinants all exponents are nonnegative, so the estimate extends to zero singular values.
The coefficient bound uses the whole unit torus in the rotated coordinates, on which the arguments of \(G\) are contractions.
Shifting the indices past the first \(r_a\) leaves only high singular values.
Counting multiplicities, the retained product can omit at most \(d+\sum_a m_a(r_a-l_a)\) factors of \(\Sigma\).
The negative logarithmic tail on high indices controls these omissions, and the positive tail controls the first \(r_a\) entries.
Both costs and the logarithm of the monomial count are \(o(n)\).

For the lower bound the first Boolean restriction uses one variable for both sides of each paired axis, hence degree at most \(2d\).
The second uses degree at most \(d\) and estimates evaluations by inclusion-exclusion regardless of the sizes of the inserted reciprocals.
The two costs have logarithm \(o(n)\) since \(d=o(n)\) and the number of variables is \(O(n)\).
Counting the low indices once per type gives
\[
  |S|\le 3d+\sum_a l_a\le (6b+1)u+h\le\min_a r_a
\]
when \(\mathcal A\ne\varnothing\).
On this support \(\|t(W_0-I)\|\le1/2\) for \(|t|=1/4\).
The circle estimate therefore allows inversion with a loss of at most \((d+1)4^d\) in the value of \(G\), and only \(\exp(o(n))\) in the determinant comparison by the positive tail.
In (8) the coefficients along fixed singular directions vary independently on their unit circles while the rank stays within the budget.
The cost uses the sum of the positive singular logarithms on \(S\), so there is no need to multiply the largest one by the rank.
This proves both bounds in (5).
When \(\mathcal A=\varnothing\), \(G\) is constant in its empty list of variables and (5) holds directly.

### Centering and the example

The norm of \(G\) uses fixed adapted bases before any level-dependent singular decompositions.
Its expression degree is \(O(d)\), whereas the maximum of the perturbed determinant uses degree \(O(n)\) in the normed space of restrictions to the allowed perturbations.
The zero perturbation witnesses nonvanishing of this latter vector over the field.
Thus (4) and the centered exponential bounds use one normalization across sheets for each norm.
The same basis term enters the two identities
\[
 \frac1n\log|\det A_0|
  =-\beta+\frac{\log|\det(Q+F_0)|+\log|\det(R-z)|}{n},
 \qquad
 \sum_i p_i l(M_i(s))=mU_\mu+q\,l(Q(s))-\beta ,
\]
where \(\beta=-\log|\det U|-\log|\det V|\).
Subtracting gives exactly the stated \(c_n\), counting constant blocks with multiplicity.
The ordinary product estimates apply to each repeated single-copy compression.
The centered exponential bounds turn convergence in area into convergence in every finite local power.
With eigenvalue weights \(1/(mn)\), subtracting the disk mean removes the scalar in the centered logarithmic kernel argument.
The distributional Laplacian recovers vague convergence in the converse direction and the limiting probability has mass one.

For one copy the restriction to the range of \(F\) and the inverse alignment of singular vectors give the two bounds in terms of \(J_r\).
For two copies the active Schur complement of \(\widehat N_z\) is \(R-z\).
The matrix \(u_t v_t\) squares to zero, and the common perturbation commutes with the change of copy basis even when the input and output complements differ.
This proves the determinant square and the integrable estimate \(2r\log(1+|\operatorname{Im} z|^{-1})\).
The large separate tests concern the initial inverse, as in the first-test obstruction.
In the displayed flag both diagonal spike coefficients are nonzero for \(t=3\).
No lower bound after an earlier independent addition is needed.

### Gaussian sampling and successive additions

The estimate (10) is uniform in the sense of a bound for each fixed polynomial, including after conditioning on data preceding the draw.
The upper bound follows from (8) on the Gaussian norm event.
For (11), completing the two isometries to unitaries leaves independent omitted coordinates in \(S,\overline T\).
Holomorphy in these variables makes their conditional integration exactly the indicated restriction.
The resulting space of products of square minors is invariant under separate left and right unitaries, with log dimension \(O(\sum_a r_a)\).
The squared norm of point evaluation is constant on each orbit and has mean equal to the dimension.
Markov's inequality and the square determinant estimate, using \(r!\ge(r/e)^r\), provide an orbit with the stated simultaneous bounds on point evaluation, matrix norms and determinants.
The independent diagonal phases then bound every coefficient.
The product of inverse radii above one is at most \(\exp(C\Lambda)\), and each radius occurs to power at most \(m_a\).
The diagonal tuple \((D_a,I)_a\) evaluates to the chosen maximum in modulus.
This verifies (11) even for a maximizer of smaller rank.

The factorial weights in the tensor-square estimate sum with factor \(2^{|\nu|}\le4^M\).
The resulting lower bound on \(\mathbb E\|h\|^{1/M}\) supplies exactly the moment in Carbery–Wright Theorem 8 at \(q=1\).
Real Gaussian coordinates are log-concave and the complex Hilbert target is allowed.
Integration of the sublevel bound requires \(\alpha<1/M\).
During iteration each remaining column still has degree at most \(m_a\), with coefficients in a finite-dimensional Gaussian \(L^2\) space.
Thus a fixed \(\alpha=1/(2\max_a m_a)\) works throughout for a nonempty list.
Zero conditional polynomials pose no issue in the extended nonnegative integrals, whose final bound is finite by (11).
The negative moment bound gives failure at most \(O(n^{-12})\) by choosing the constant in (10) sufficiently large.

Both the final determinant and each ratio have the required product-of-minors expansions, with earlier additions fixed for the latter.
The determinant ratios telescope on the same Gaussian draws.
The data, including the coordinates and widths, are fixed across levels before these draws.
The integrated failure estimate with area threshold \(n^{-2}\) costs \(O(n^{-10})\) in probability on each disk, so arbitrary coupling across sizes is allowed.
The random width restrictions hold eventually and \(\Lambda/n\to0\) even for slowly sublinear widths.
Each ratio maximum is the norm of the restricted determinant divided by the preceding determinant modulus.
Both logarithms admit the centered bounds used above, giving (9) in the asserted norms.

### Channel actions and the middle component

A Hermitian substitution invertible for \(Q\) works for \(Q^*\) and makes \(M_z\) invertible over the field by its leading determinant coefficient.
The auxiliary matrix units isolate all channel entries in both algebras and in their noise ideals.
On strict diagonal quotients the amplified actions are irreducible.
An input intertwiner commutes with the auxiliary units.
Conjugating it by the two substitutions gives an output intertwiner commuting with those units on the spanning coefficient images.
This recovers precisely two-sided equivalence.
Simultaneous density and linear descent therefore separate distinct types.
The noise ideals still surject on each nonconstant type because a nonzero matrix generates the full matrix algebra as a two-sided ideal there.

The generalized eigenspace projectors are polynomials with zero constant term in the ideal lift.
Their action on the old coordinate vectors changes the basis by an upper triangular matrix with identity diagonal blocks.
The spaces \(\operatorname{ran}P_i\) and \(\operatorname{ran}P_1\) joined by \(A_i,B_i\) have the same dimension \(m_a\), and the corner product has unit diagonal.
Its finite geometric inverse gives genuine common matrix units.
Insertion of the corner idempotent puts them in every ideal power, as needed for repeated noise quotients.
Input and output changes act separately on their algebras.
The further input factor \(c_*C_*^{-1}\) commutes with the units and gives \(C_*(c_*C_*^{-1})=c_*I\) on the selected coordinates, even for interlaced copies.
Transposition reverses the order of the amplified generators as required.
This establishes (13) for the stated pairing without assuming a splitting of the triangular extensions.

Write \(\mathcal U,\mathcal V\) for the two full triangular changes and \(D_F=\kappa\mathcal D(F)\iota^*\).
The added block in original row \(i\) and column \(j\) is
\[
  (\mathcal U^{-1})_{i2}\,D_F\,(\mathcal V^{-1})_{2j},
  \qquad i\le2,\quad j\ge2.
\]
Every channel component of \(r'\in L\) lies in \(E\), so the terms with \(j=3\) vanish on solutions.
The first row correction belongs to \(\operatorname{ran}Q^*=K^\perp\).
Consequently solvability there still means \(P_0 c\perp K\), and the second row has exactly the displayed \(\Delta\).
Eliminating \(r'\) projects that equation onto \((J_0 L)^\perp\).
The complementary summand of \(N_z+\Delta\) maps \(P_0^*K\) onto \(J_0L\) by \(F_0\).
Its inverse contribution is precisely \(P_0^*F_0^*J_0^*\), which must be subtracted and vanishes under the specified compression because channel changes preserve physical copies of \(E\).
This also checks partial additions.
One can include extra constant direct summands in the initial diagonal prescription with value zero, so the selector polynomials vanish on them by the congruence modulo \(x^D\).
No probabilistic independence of the prescribed spaces from exposed rows follows from this calculation.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0628_v1.md#statement) | Array and free hypotheses, common subspaces and widths, (2), weak convergence criterion and the further conclusions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0628_v1.md#argument) | Whole proof from (3) through the middle solution, including both bounds in (5) and the norm limits. |
| [Finding](#finding) | [Example](../../claims/Yin_C_F0628_v1.md#example) | Single-copy bounds and cancellation in the two-copy determinant. |
| [Finding](#finding) | [Successive tests](../../claims/Yin_C_F0628_v1.md#successive) | Conditional Gaussian laws, simultaneous compression of all copies and telescoping in (9). |
| [Finding](#finding) | [Gaussian estimate](../../claims/Yin_C_F0628_v1.md#random) | Uniformity of (10), orbit evaluation (11) and the column iteration of (12). |
| [Finding](#finding) | [Channel actions](../../claims/Yin_C_F0628_v1.md#actions) | Simultaneous actions and the construction of (13) for nonsplit extensions. |
| [Finding](#finding) | [Middle solution](../../claims/Yin_C_F0628_v1.md#middle) | Pullback through both changes and the subtraction for the completed inverse. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Moore–Penrose evaluation on singular samples and the eigenvalue normalization only. |
| [Finding](#finding) | [Completed matrix](../../claims/Yin_C_F0627_v1.md#comparison) | Array model, completion, Schur determinant and prescribed spaces. |
| [Finding](#finding) | [Repeated factors](../../claims/Yin_C_F0627_v1.md#repetition) | Three-line array, exceptional kernels and scope of the first-test obstruction. |
| [Finding](#finding) | [Free flag](../../claims/Yin_C_F0592_v1.md#assembly) | Two-sided strict flag and trace normalization of the free identity. |
| [Finding](#finding) | [Ordinary sites](../../claims/Yin_C_F0502_v1.md#ordinary) | Choice of omitted sites for the ordinary compressions. |
| [Finding](#finding) | [Centered kernel](../../claims/Yin_C_F0510_v1.md#centering) | Disk mean subtraction and recovery of weak convergence. |
| [Finding](#finding) | [Balance](../../claims/Yin_C_F0627_v1.md#balance) | Exceptional axes and count of upward steps in complementary minors. |
| [Finding](#finding) | [Complementary minors](../../claims/Yin_C_F0506_v1.md#inverse) | Signed Jacobi identity including the empty and full orders. |
| [Finding](#finding) | [Algebraic norms](../../claims/Yin_C_F0506_v1.md#statement) | Uniform centered exponential bounds for the polynomial norms and scalar determinants. |
| [Finding](#finding) | [Signed minors](../../claims/Yin_C_F0425_v1.md#statement) | Context for cancellation only. |
| [Finding](#finding) | [Skew perturbations](../../claims/Yin_C_F0544_v1.md#statement) | Context for the comparison with signed ratios only. |
| [Finding](#finding) | [Ordinary products](../../claims/Yin_C_F0627_v1.md#ordinary) | Cutoffs, uniform logarithmic tails and limit in area on regular compact sets. |
| [Finding](#finding) | [Subtraction](../../claims/Yin_C_F0627_v1.md#assembly) | Basis determinants and the scalar from the completed denominator. |
| [Finding](#finding) | [Norm convergence](../../claims/Yin_C_F0506_v1.md#limit) | Fixed exponent criterion for finite sums of centered logarithms. |
| [Finding](#finding) | [Shifted inverse](../../claims/Yin_C_F0627_v1.md#all-flags) | Active Schur complement and nilpotent correction in the example. |
| [Finding](#finding) | [Gaussian inputs](../../claims/Yin_C_F0627_v1.md#gaussian) | Operator norm tails and the square determinant negative moment with variance 1/n. |
| [Finding](#finding) | [CW01 U001](../literature/CW01/Yin_U001.md#theorem-eight-q-one) | Accepted Theorem 8, printed page 13, at q equal to one for Hilbert-valued polynomials. |
| [Finding](#finding) | [Noise quotients](../../claims/Yin_C_F0623_v1.md#active) | Amplified generators, repeated removal of noise kernels and transpose convention. |
| [Finding](#finding) | [Middle equations](../../claims/Yin_C_F0623_v1.md#statement) | The three groups of equations and the middle source only. |
| [Finding](#finding) | [Generic substitution](../../claims/Yin_C_F0418_v6.md#generic) | Invertible Hermitian evaluation of the denominator and the free identities. |
| [Finding](#finding) | [Strict factors](../../claims/Yin_C_F0424_v1.md#flag) | Absolute irreducibility for the amplified strict diagonal tuples. |
| [Finding](#finding) | [Simultaneous density](../../claims/Yin_C_F0490_v1.md#density) | Finite interpolation argument on pairwise nonisomorphic simple modules. |
| [Finding](#finding) | [Auxiliary equations](../../claims/Yin_C_F0623_v1.md#certificates) | Form of the additional constant direct summands only. |
