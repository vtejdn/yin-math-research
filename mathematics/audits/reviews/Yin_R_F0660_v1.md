---
author: Yin
---

# Independent review of the four power traces for three copies

<a id="finding"></a>
## Finding on the determinant bound and its application

At 2026-12-26T19:53 UTC an isolated agent acting for Yin checked the entire statement and argument of the [candidate dated 2026-12-26T19:47](../../claims/Yin_C_F0656_v1.md#decision-four-candidate).
The reviewer took no part in development and received the fixed candidate, its specified mathematical inputs and the review instructions.
The review used the applicable rules and the linked source facts identified below, without development discussions, author defenses or prior review findings.

**Verdict.** The proof establishes the coefficient bounds and (1) for every fixed rank, including the conclusion at \(H=0\).
The examples establish both stated limitations on power-trace tests.
The sufficient condition for the single nonconstant type of multiplicity three follows at the stated cutoff, with the common projection and uniformity specified below.
I found no mathematical gap requiring repair.
The four trace estimates on the arrays remain an input to that implication.

### Fixed dimension and changes of variables

Factorizing \(F=UV\) through \(r\) dimensions preserves the determinant polynomial in the scalar by the rectangular determinant identity.
The compressed trace with \(D\) is the original trace with \(UDV\) at each power, and neither the norm nor the rank of the test increases.
Thus even when the physical dimension varies, failure after division by \(H>0\) would give a sequence in dimension \(3r\) satisfying (2) with diverging maximum coefficient.
For \(H=0\) arbitrary rescalings still satisfy (2), forcing every positive-degree coefficient to vanish by homogeneity.
Summing up to degree \(3r\) gives (1).

In the second trace, the two cross terms for \(D=syx'+ty'x\) have the same trace by cyclicity.
In (3) the single visit to the second row has \(j\) cyclic placements and forces the factors \(A(y),A(x)^{j-2},Z'(x)\) in that order.
Small fixed circles for \(s,t\) keep both tests contractive even with repeated indices.
This yields uniform estimates on the full row and column balls.

A common similarity leaves all the tests unchanged.
Transposition replaces \(D\) by its transpose, and physical multipliers \(R,T\) replace it by \(TDR\).
Homogeneity and the bounded inverse changes give both directions of boundedness.
In (4) the analytic test has the same rank and norm at most two on a fixed small disk for bounded \(S\).
The term of degree \(k\) in the second determinant carries \(t^k\), so bounds through degree \(j\) suffice for the coefficient of \(t^j\), by Cauchy's estimates on the analytic coefficient functions.
Newton's identities work through order four even with zero determinant coefficients above the dimension.
Using \(-S\) gives the converse, including for all coefficients on unrestricted contractions.
The first trace controls the initial subtraction of \(\operatorname{tr}(C_{ij})I_3/3\) from each block.

### Classification at the limiting scale

A diverging coefficient forces \(L\to\infty\) in the nearly minimizing bases since the dimension is fixed.
A strictly triangular limit could be reduced below \(1/4\) in maximum block norm by one fixed similarity, giving the contradiction \(1\le 1/L+2(1/4+o(1))\).
Rank-one traces through degree three imply nilpotence of each bilinear value, and the second trace pairs the whole span to zero.
If all values square to zero their ranks are at most one.
For any nonzero value \(P=uv\), each entry of \((Qu)(vQ)\) vanishes identically since \(QPQ=\operatorname{tr}(PQ)Q\).
One nonzero polynomial component of either factor forces all components of the other to vanish.
Every triple of values therefore vanishes by taking its middle factor as \(P\), and the filtration by product images gives the excluded triangularity.

For a value with nonzero square take \(P=J\).
The slices obtained by fixing \(x_0\) or \(y_0\) in \(J=C^0(x_0,y_0)\) consist of nilpotents, so expansion along each line gives \(h=0\) and makes both expressions in (6) vanish.
When \(d\ne0\), conjugation by \(I+uJ\) changes the diagonal by \(ud(1,-2,1)\) with \(d,h\) unchanged for \(h=0\).
Killing the diagonal forces \(b=f\) and then \(-d^2c=0\), giving \(Y\) in the transformed span.
Pairing with \(Y\) forces \(b=f\) on both slices, and a member with \(d\ne0\) now has \(3a^2=0\) and \(c=0\).
The \(d=0\) members are strictly upper triangular by nilpotence.

If \(d\) vanishes throughout both slices the mixed traces vanish by triangularity.
Otherwise multiplication on the three generators \(J,Y,E_{13}\) gives \(\operatorname{tr}(JUV)=\operatorname{tr}(JVU)=0\) on the slices.
Thus the mixed coefficient of the cubic trace leaves just \(3\operatorname{tr}(J^2 C^0(x,y))\).
Repeating for every such \(P\) proves (5) without assuming nilpotence of an arbitrary element of the span.
For every value \(Z'\), applying (5) to \((J,Z')\) and \((Z',J)\) now gives \(h=0\) and \(d(2a+e)=0\), respectively.
The same diagonal calculation applies globally.
The polynomial \(d(x,y)\) cannot vanish identically because that would give simultaneous triangularity.
Its nonvanishing set is therefore dense.
This removes the possible extra \(E_{13}\) direction and proves (7).

### Physical support and sharpness

In the order \(1,3,2\) the off-diagonal factors are \(\begin{pmatrix}DU\\-DV\end{pmatrix}\) and \((DV\ \ DU)\), giving the fourth trace \(2\operatorname{Tr}([DV,DU]^2)\).
An invertible recombination scales the commutator by a nonzero determinant.
If a combination has rank at least two, take it as \(U\).
Both \(\det(PUQ)\) and a minor witnessing independence of the flattened compressed pair are nonzero polynomials on the same unrestricted \(P,Q\).
Their product is nonzero as a polynomial, so both conditions can hold at once.
Cyclicity with \(D=QL'P\) then yields the squared-commutator test in order two for arbitrary \(L'\), by homogeneity.
For the swap \(A\) in a Jordan basis of \(B\), the bracket \([B,A]\) is either a nonzero multiple of \(E_{12}-E_{21}\) or \(E_{11}-E_{22}\).
Thus \([AB,A]=A[B,A]\) is invertible and traceless, with second trace equal to minus twice its nonzero determinant.
This contradiction leaves two independent rank-one matrices with a common row or column line, since independent factors on both sides give a rank-two sum.
Transposition followed by the indicated diagonal similarity exchanges the roles of \(J,Y\), so bounded physical changes give (8).

For (8) the only potentially nonzero diagonal block lies in the nilpotent plane for every insertion.
Scaling leaves every determinant equal to one while the word trace scales as \(-t^4\).
For \(U=E_{12},V=E_{21}\), rank-one insertions again reduce to that plane, and all insertions have zero odd traces and zero second trace.
At the identity insertion the commutator is \(E_{22}-E_{11}\), giving \(1-t^4\).
Already at target rank two this defeats both proposed weakenings.
This necessity concerns a criterion valid across fixed ranks and does not assert that a rank-one target needs fourth-order data.

### Quantitative control near the exceptional pair

At \((J,Y)\) the two trace functionals on the odd space are independent, giving the three quadratic differentials on pairs.
Common scaling annihilates these three and differentiates the fourth-order invariant to \(-4\).
On an even displacement with first block \(B\) the quadratic form governing the cubic differential is
\[
 d(c)Bc=B_{21}p^2+(B_{11}-B_{22})pq-B_{12}q^2,\qquad c=(p,-q)^{\mathsf T}.
\]
It ranges over all quadratics, so the two displacements with multipliers \(p,q\) give all cubics.
Parity separates the two groups of four differentials.
Commuting with \(JY\) and \(J\) forces a scalar, so the eight-dimensional orbit tangent exhausts their joint kernel.
The inverse function theorem applies both to conjugation of the affine complement and to the invariant map on that complement.
The fourth root for normalizing the last invariant can be taken near one.
The local inverse first gives displacement \(O(L^{-2})\).
The cubic remainder is then \(O(L^{-4})\), forcing even displacement \(O(L^{-3})\) before multiplication by \(L\).

The two leading columns in the upper right form an invertible frame with inverse \(O(L^{-1})\).
The row eliminations therefore use coefficients \(o(1)\).
For a remaining first-column block of norm \(b=o(L)\), pairing costs \(O(b/L)\) beyond the leading terms and bounds its lower left by \(O(L^{-1})\).
The cubic coefficient tests the first diagonal block against the three independent traceless matrices of the square with error \(O((1+b)/L^2)\) after normalization.
The second trace then gives \(6a_i^2+o(1)=O(1)\), hence bounded \(a_i\) even over the complex numbers.
This bounds \(b\) and gives (9).

In each other column the shear kills \(f_1(e_1^{\mathsf T})\) with coefficient \(o(1)\).
Pairing the odd part with \(J(c)\) reads \((h-d(f))c\).
The leading fourth-order expression reads only \(f\), since \(J_yJ_x^2\) has just the lower left row \((d_yc_x)d_x\).
Here \(d_x f(x)=x_2f_1(x)+x_1f_2(x)\) has kernel precisely the constant multiples of \(c_x\) among linear vector polynomials.
Multiplication by the nonzero polynomial \(d_yc_x\) preserves the kernel, and the shear excludes it.
Inversion on the image in fixed dimensions gives (11) without division at any particular \(x,y\).

In the cubic test the term of order \(L\) is odd, so its trace contribution is \(O(1+M)\) by (11).
The even leading term is \(d_x(B-eI_2)c_y\) after normalization by \(L^2\).
The same kernel calculation applied to each column gives one row \(v_j\) independent of \(x\).
Writing \(u=v_jc_x\), the second trace has leading expression \(3e^2+2eu+u^2\), with \(u=-3e+O((1+M)/L^2)\) by tracelessness.
The total error is \(O((1+M)^2/L^2)=o(1)\).
This bounds \(e\), then \(v_j\) since \(c_x\) fills the unit ball, and finally \(M\).

Subtracting the now bounded scalar column preserves (3) by (4).
The \(L^2\) term of (10) kills \(Z_0\) because \(d_xc_x=0\), and the even residual costs \(L^2O(L^{-2})\).
The odd remainder costs \(O(L)O(L^{-1})\) in the trace.
Thus \(L^3(d_yc_x)d_x f(x)=O(1)\), giving \(f=O(L^{-3})\) by the same injectivity.
This verifies the additional cancellation needed for (13).

### Uniform determinant bound

After the last similarity, all columns of \(B\) except the first are \(O(L^{-4})\).
Their contribution to \(BRD'\) is \(O(L^{-2})\) on a fixed small disk because \(E\) is uniformly bounded and \(D'=O(L^2)\).
The first row of \(RD'\) is \(L^2\kappa q+w\) with \(w\) bounded by the inverse perturbation estimate.
Consequently (15) keeps the entire order-one correction in the form \(cw+\kappa bq\) up to \(O(L^{-2})\).
Since \(qc=0\) and \(qA=a_1q+O(L^{-2})\), the bounded Schur remainder satisfies
\[
 qM_0=(1+ta_1-t^2\kappa qb)q+O(L^{-2}).
\]
Iteration through \(2r-1\) powers gives \(q\operatorname{adj}(M_0)c=O(L^{-2})\) by the characteristic polynomial, even for singular \(M_0\).
The rank-one determinant expansion absorbs the factor \(L^2\).
All constants on this disk are uniform over contractions in the chosen subsequence, which suffices for the contradiction by Cauchy's coefficient estimate.

### Application and source scope

For two copies the traceless anticommutator identity and the alternating triple trace give control of arbitrary fixed word traces from the individual traces and pairings.
The three-copy proof uses only the symmetrized tests.
The local calculations use elementary linear algebra, Cauchy's estimates and the finite-dimensional inverse function theorem with the invertible differentials verified above.
I found no missing substantive external input or attribution in this proof.

For the array implication I checked the interfaces of the fixed results below, taking their underlying cutoff and potential theorems as inputs.
With one nonconstant type occurring three times the fixed cutoff permits replacing the growing-width log maximum by \(\log K_r\) at \(r=3(d_0-1)\) up to \(o(n)\) in local \(L^1\).
Further compression uses one level-independent projection of codimension \(o(n)\) shared by the copies, under the same array, flag and kernel exclusions.
An almost sure \(e^{o(n)}\) upper bound uniform over the tested contractions and sheets off vanishing area on regular compacts gives \(0\le n^{-1}\log K_r\to0\) locally in area by (1).
The level-independent restriction preserves the determinant norm representation of degree \(O(n)\).
The centered exponential bounds for the log maximum follow by subtracting the base log determinant from the log norm and dividing by \(n\).
Convergence in area bounds the centering constants, so uniform integrability gives local \(L^1\) convergence and vanishing oscillation after subtracting the unit disk mean.
This invokes the weak convergence criterion with the fixed cutoff in place of the original growing width.
The review does not reprove the upstream array theorems or establish the trace hypothesis or completion of Axis B.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0656_v1.md#statement) | All ranks, coefficients, zero case, limitations on power-trace tests and conditional array implication. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0656_v1.md#argument) | Whole proof from the rectangular reduction through the final uniform bound. |
| [Finding](#finding) | [Changes](../../claims/Yin_C_F0656_v1.md#changes) | Reversibility of the coefficient comparisons and choice of scale. |
| [Finding](#finding) | [Limiting space](../../claims/Yin_C_F0656_v1.md#nil) | Square-zero case, the two slices, (5) and classification of all values. |
| [Finding](#finding) | [Fourth trace](../../claims/Yin_C_F0656_v1.md#exceptional) | Compression of the commutator, physical support and both examples. |
| [Finding](#finding) | [Pair](../../claims/Yin_C_F0656_v1.md#pair) | Differential, orbit and different orders of the two residuals. |
| [Finding](#finding) | [First column](../../claims/Yin_C_F0656_v1.md#firstcolumn) | Row changes, bounded diagonal and (9). |
| [Finding](#finding) | [Other columns](../../claims/Yin_C_F0656_v1.md#other) | Uniform polynomial estimates, scalar subtraction and (10)–(13). |
| [Finding](#finding) | [Last estimate](../../claims/Yin_C_F0656_v1.md#last) | Similarity, (14)–(15), singular Schur remainder and coefficient bound. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Moore–Penrose convergence as motivation and scope of the conditional implication. |
| [Finding](#finding) | [Two copies](../../claims/Yin_C_F0646_v1.md#two) | Comparison using traces and pairings of order-two matrices. |
| [Finding](#finding) | [Fixed cutoff](../../claims/Yin_C_F0639_v1.md#statement) | Hypotheses, rank and persistence under common compression. |
| [Finding](#finding) | [Fixed rank comparison](../../claims/Yin_C_F0639_v1.md#return) | Replacement of the logarithmic rank by the fixed rank. |
| [Finding](#finding) | [Common criterion](../../claims/Yin_C_F0628_v1.md#statement) | Repeated perturbation, normalized logarithm and weak convergence criterion. |
| [Finding](#finding) | [Joint maximum](../../claims/Yin_C_F0628_v1.md#joint) | Determinant norm representation and centered bounds. |
| [Finding](#finding) | [Array application](../../claims/Yin_C_F0646_v1.md#arrays) | Common projection and passage from local area to centered oscillation. |
| [Finding](#finding) | [Projection convention](../../claims/Yin_C_F0632_v1.md#statement) | Level-independent common spaces and width comparison used by the cutoff. |
| [Finding](#finding) | [Logarithmic cutoff](../../claims/Yin_C_F0632_v1.md#assembly) | How the common determinant criterion transfers to a smaller width. |
| [Finding](#finding) | [Area estimate](../../claims/Yin_C_F0506_v1.md#statement) | Uniform centered exponential bound for algebraic norms at degree of order \(n\). |
| [Finding](#finding) | [Area convergence](../../claims/Yin_C_F0506_v1.md#limit) | Uniform integrability under the fixed positive exponent. |
