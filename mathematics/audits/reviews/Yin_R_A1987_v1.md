---
author: Yin
---
# Independent review of the derivative for one retained position

## Finding

At 2026-12-27T04:33 UTC I completed an independent review for Yin of the entire statement and argument selected in [C2020 v1, initial decision](../../claims/Yin_C_A2020_v1.md#decision-initial), dated 2026-12-27T04:31 UTC.
I worked in a separate agent context and took no part in developing the proof.
I first checked the fixed mathematics, the [A0001 contract](../../tasks/Yin_T_A0001_v1.md#contract) and the pertinent mathematical passages of the inputs, without development discussions or earlier verdicts.
I then checked the selected decisions and review coverage of the five direct dependencies.

The argument establishes (1)–(12), (T) and the accompanying assertions with their stated hypotheses.
In particular, at minimum size at least two the positive lower bound at each time for a fixed matrix is compatible with the derivative approaching zero as the coefficients vary at the same two minima.
The simultaneous quantitative bound (7) uses the separate minimum by number of translations.
These results leave the existence of a fractional kernel in A0001 open.

### Single records and the two axes

The empty record contributes \(k-1\) copies of the unrestricted trace to the negative derivative, and each singleton subtracts one trace with subgroup expectations on the two gaps.
Parseval therefore gives the sum of \(D_{p,k-p}(H)\) over \(1\le p<k\), with normalization \(1/k\) for the limit.
For a singleton \(F_j=\{H\}\) in every coordinate, half the symmetric difference is exactly the indicator of \(g\notin H\).

For general finite sets the change of variables at group coordinate \(h\) removes the permutation factor from left multiplication, while on the original space right multiplication commutes with the left action.
The conjugate-linear involution in the proof exchanges these actions with adjoints since \(\sigma((gh)^{-1})\sigma(g)=\sigma(h^{-1})\) and permutation matrices commute with conjugation.
It fixes the real diagonal vector \(V\), so the joint law of the two copies of \(A\) is symmetric.
Pairing their functional calculus differences at \(V\) gives (2) with the factor \(1/2\), and monotonicity gives the sign before any limit.

The right zero projection takes \(V\) to \(VP\), of squared norm \(m_F\).
The \(x\)-component of output row \(i\) of \(B^\sigma VP\) is \(r_{i,x}P\).
Thus \(U_F\) is the first \(s\)-moment on \(t=0\).
The limit of the product of differences is the indicator of the two axes with the origin removed.
Symmetry cancels the factor \(1/2\), leaving mass \(\eta_F\) on \(s>0,t=0\).
The coefficient formula agrees by trace square convergence and the uniform bound \(2\max_j |F_j|\) on the cardinalities.
The first moment is at most \(M^2\eta_F\).
Since \(1-f_p(s)\ge s/L\), the two axes contribute at least \(L^{-2}\int_{t=0}s^2\,d\mu\), giving (1) by Cauchy–Schwarz.
If \(m_F=0\) the axes have zero mass and the sign still follows from (2).

### Cuts and displacements

At minimum sum of sizes write the rank as \(r+\theta\) with integral \(r\) and \(0<\theta<1\).
Every one-column deletion has rank \(r\) by integrality and a loss of at most one.
Among the columns preceding the last one, retaining just the \(r\) unit rank increases preserves the closed range by faithfulness of the trace.
Restoring the last column forces width \(r+1\) by minimality, and the adjoint gives the same height.
Consequently each coordinate is injective on the kernel and no row can consist of one term.
The unchanged rows have common kernel of dimension one, including the empty list for \(n=1\).
Each shorter replacement has integer rank and if one piece vanished on that common kernel the other would have the original fractional rank.
This proves full rank for both pieces over the chosen field without requiring the complex minimum for rational data.

The squared norm on \(P\) is the same for the two pieces since their sum kills \(P\), and full rank makes it positive.
Weighting the spectral projections of \(C^*C\) by \(P\) gives a positive measure of mass \(a\) by traciality, without any commutation hypothesis.
Jensen on this measure and the upper bound \(M^2\) on the remaining spectrum give (3), also by truncation if the logarithmic integral diverges.
The weighted mass above \(t^2\) is at most \(\|r_{i,x}P\|_2^2/t^2\), with no mass at zero.
For the subgroup test the identity in each row and generation ensure a split at every proper subgroup.
Thus every time contributes strictly positively, and bounded size and \(M\), with \(a\) bounded away from zero, force both logarithmic integrals to tend to \(-\infty\) along any such tests with \(\eta_F\to0\).
Conversely the lower bound \(-K\) on either integral gives at least \(aM^2\exp(-2(K+n\log M)/a)\) in that split's contribution to \(U_F\), proving (4).

For (T) the trace of \(g_e P_{j(e)j(f)}g_f^{-1}\) selects exactly \(g_e^{-1}g_f\).
Pairing complementary subrows gives the negative real part in the formula, and the product of the two sums of absolute coefficients is at most \(M^2/4\).
The edges satisfying (T) must meet every nontrivial cut and hence contain a spanning tree.
An edge across distinct left cosets yields the stated single coefficient outside \(H\).
For this coefficient the two factors converge uniformly when both gaps exceed a sufficiently large fixed bound, and the other positions have vanishing proportion.
The same argument in trace square norm gives the full limit, which equals the sum of the individual limiting squares by Parseval.
This displacement of a prefix does not prescribe a whole word in the quotient kernel of C2001.

### Attainable values and scalar uniformity

Disconnected incidence blocks would have additive ranks with a smaller fractional block.
In the connected graph two columns sharing a row can be placed first and both edges extended to a spanning tree.
Translations normalizing that tree preserve the number of terms in each entry, and restriction to the generated group preserves the trace by right cosets.
After adjoining the free cyclic factor, the shared row recovers \(z\) from the quotient of its two tree labels.
Removing the known powers of \(z\) then recovers every old label.
The enlarged group is torsion-free by cyclic reduction, and the invertible diagonal transformations preserve nullity.

On the \(P_*\) corner the squared modulus of the new diagonal map compresses to \(P_*+(b^2-1)T\).
The function \(b^2t/(1+(b^2-1)t)\) lies in \([0,1]\) and tends to one for \(t>0\) as \(b\to\infty\).
The first coordinate is injective there, and its image has closure \(Q\) of trace \(a\).
Thus \(\|P_b-Q\|_2^2=2a-2\mathrm t(P_bE_1)\to0\), giving (5) with strict positivity from the split argument.
For \(b\downarrow0\) the complementary coordinate map is injective as well.
Each remaining individual image has the same closure before and after closing the joint image, of dimension \(a\), so each coordinate is injective on \(L_0\).
The same projection computation with the complementary coordinate projection gives the limit used in the proof.

For a nonidentity \(h\in H\), the two nonzero outer powers in \(z^{-(j-1)}h z^{l-1}\) for \(j,l>1\) prevent membership in \(H\).
Conjugating by \(z^{-1}\) makes both outer powers nonzero even for \(j,l\ge1\) in the test for \(zHz^{-1}\).
For \(h=e\) only the diagonal survives either test on the respective indices.
Balancing therefore gives endpoint squared norms \(a^2/(n-1)\) and \(a^2/n\), with rational approximation as needed.
The large \(b\) endpoints are \(a\) and \(a^2\), respectively.
Norm continuity at positive scales and density give the two intervals in the closure of the derivatives, which meet for \(n=2\) and overlap for \(n>2\).
With real positive scales the intermediate values are attained off the possible junction.
The sum of squared diagonal traces is always at least \(a^2/n\), so the closure cannot be larger.

In the scalar case a coset piece carrying at least \(1/k\) of the normalized squared coefficient mass retains a nonzero limit on a fixed proper sublist.
The eventual word relations form a normal subgroup, closed under taking roots since each approximating group is torsion-free.
Thus the limiting marked group is torsion-free and distinct labels remain distinct.
The uniformly bounded Gram laws converge by moments because each moment tests finitely many such relations.
The spectral mass estimate from (3) and \(\|C_+P\|_2\to0\) give mass at least \(a_0\) at zero in the limit by continuous cutoffs.
A nonzero scalar also has positive rank, contradicting minimality.
For a fixed rational list one may undo normalization with a fixed factor to recover rational coefficients.
The proof gives no such conclusion for variable rational lists converging to nonrational data.

### Translation minimum

C1920 supplies \(d\ge2\), independent constant rows and full column rank after any one deletion in its rank case.
Only injectivity of each separate coordinate on the kernel is needed for diagonal balancing, here and on \(L_0\).
For the determinant-one diagonal problem the compressed operator is bounded below by \(b^{1-d}\) on the corner, and its spectral subspace below \(b\delta\) is disjoint from the spectral subspace above \(\delta\) of the maximizing coordinate compression.
The dimension bound \(a/(2d)\) on the former leaves coefficient at least \(a/2\) on \(\log b\) in the lower estimate.
This proves coercivity.
The trace derivative of the logarithm follows by integrating the differentiated resolvent, dominated locally by a constant times \((1+u)^{-2}\).
Testing traceless diagonal directions equates all the weights, whose sum is \(a\).
Rational approximation then gives (6) by continuity, without requiring the approximants to have determinant one.

The map \(V/\sqrt2\) is isometric and \(MV=XT^{-1}\).
Thus the intersection defining \(Q\) is exactly the eigenspace at one of \(WEW\), and the trace of its even powers decreases to \(a<1\).
On \(H\), an omitted \(g_i\) forces both components of the corresponding pair in this intersection to vanish, since \(H\cap g_iH\) is empty.
Coordinate injectivity then rules out a nonzero vector supported on \(H\).
Compression of the positive form of \(I-R\) gives injectivity of \(I-E_H R\), so C2001 applies to this finite positive contraction and gives the jump when one additional generator suffices.

In the joint law for \(R\) the increasing powers contribute exactly one at each of \((0,1),(1,0)\) before the factor \(1/2\).
The first atom dominates the squared distance to \(\operatorname{ran}W^\sigma\) because \(R^\sigma\) vanishes on its orthogonal complement.
For an omitted label the squared distance in the pair is \(2\|q_i\|_2^2/2=w_i/2\), proving (7).
The compression \(S\) has top projection \(P\), so each indicated coefficient of \(R^{2p}\) is at least \(w_i/2\), giving the separate product bound \(w_i^2/4\).
For the residual using \(C\), scaling the constant rows leaves one unit of column sum available for each lower entry.
The two singleton contributions sum to \(w_i\), and (1) at \(L=5\) gives the denominator \(25a\).

For arbitrary unitary \(\sigma\), the commuting left and right projections give the form in (8) by subtracting \(\operatorname{Re}\langle Q^\sigma Z,ZQ\rangle\) from \(a\|u\|^2\).
The graph distance now contributes \(w_i\|u-\sigma(g_i)u\|^2/4\), giving exactly the factor \(1/2\) in (8).
If (9) failed, the dimension of the output space for the deleted adjoint on \(F\) would be strictly less than \(d|F|\).
The resulting finite vector over the test field annihilates all but one column on the left.
Scalar injectivity forces the last entry of the product to vanish as well, since the corresponding coordinate is nonzero on the kernel.
The vector would then generate a rank-one submodule of the left kernel, whose dimension is only \(a<1\).
Integration over level sets gives a lower bound \(\|f\|_2^2/(d-1)\) for the sum of squared translation differences.
The two factors \(1/2\) from (8) and the real part of a unitary give the constant \((1-\varepsilon)a/(4d(d-1))\).

### Integral sections and boundary cases

For representatives \(u,v\) the condition \(u^{-1}gv\in H\) counts exactly the ordered pairs of cosets with first member \(g\) times the second.
Thus \(\mathrm t_H(P_F-P_F^2)=\eta_F\), with no normality assumption.
Compressing \(A\le M^2(I-P)\) gives \(\mathrm t_H(P_F A_F)\le M^2\eta_F\).
The integral Gram matrix \(A_F\) has \(P_F=I\) on its kernel, so the positive spectrum weighted by \(P_F\) has mass \(b_F\).
Jensen bounds the omitted-zero logarithm by \(b_F\log(\eta_F/b_F)+2(N-k_F)\log M\).
The determinant hypothesis therefore yields (10) when \(b_F>0\).
On a single coset in all coordinates C2001 (7) gives \(k_F=0\) under the two minima and normalization.

For the trivial subgroup the determinant assertion follows from the lowest nonzero characteristic coefficient.
The closed span of finite solutions is invariant under right translations, and its compression has trace \((a-b)|F|\) and is the identity on the finite kernel.
Hence \(b_F\ge b|F|\), and \((N-k_F)/b_F=1+(n-a)|F|/b_F\le(n-a+b)/b\), giving (11) since \(M\ge1\).
At rational minimum size \(n\ge2\) finite linear algebra would turn any finite nonzero solution into a rational one whose column has positive integral rank by \(n+1<2n\).
It cannot lie in a kernel of trace less than one.
For \(n=1\) this size inequality fails and the stated annihilator exception is necessary for that argument.

The total coefficient weight is \(a\), and the sum of the weighted squared translation differences is twice the complementary product form.
Level sets in (11) and Cauchy–Schwarz give the first constant \(h^2/(2a)\) in (12).
For a general \(Y\), \(\mathrm t((I-Y)^2)\le a\) suffices for the coefficient estimate of C1893 (6) at the vector state.
The resulting squared overlaps are the coefficients at \(u\otimes\bar u\) for a direct sum of regular representations, since the diagonal orbits are free.
The second bound loses the stated factor of two.
For the order-two check, the two pieces have squared norms \(1/2\) each on \(P\), the outside squared coefficient is \(1/4\), and (T) has both sides \(1/2\).
The two graph projections commute because \(g=g^{-1}\), and the four coefficients at \(g\) of their product are \(1/4\) each, giving \(1/4=w_1/2\) in (7).

### Sources and limits

The five dependency decisions below select the checked v1 statements and arguments with independent coverage in [R1968](Yin_R_A1968_v1.md#finding), [R1938](Yin_R_A1938_v1.md#finding), [R1885](Yin_R_A1885_v1.md#finding), [R1886](Yin_R_A1886_v1.md#finding) and [R1857](Yin_R_A1857_v1.md#finding), respectively.
I checked those bindings and the uses above.
The comparisons with C1899, C2012 and C1381 require only the cited passages.
In particular [C2012 (3)](../../claims/Yin_C_A2012_v1.md#the-assertion-for-a-given-input) concerns exact division, and [its diagonal estimate](../../claims/Yin_C_A2012_v1.md#the-diagonal-products) is compatible with (12).
I found no missing substantive source at the reviewed interfaces.
This review makes no new assessment of the full supporting works or of the determinant hypothesis for a general subgroup.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2020 v1 statement](../../claims/Yin_C_A2020_v1.md#statement) | All assertions (1)–(12) and (T), the fields, minima, limits, simultaneous bounds, scalar cases and conditional hypotheses. |
| [Finding](#finding) | [C2020 v1 argument](../../claims/Yin_C_A2020_v1.md#argument) | Whole argument from the joint measure to the boundary check, including the tree, two subgroups, balancing, finite times, expansion and integral sections. |
| [Finding](#finding) | [C2001](../../claims/Yin_C_A2001_v1.md#decision-reviewed-commuting-shift) | Rational minimum (7), finite contraction and commutator jump (9)–(12), singleton formula and normalized derivative after (15). |
| [Finding](#finding) | [C1971](../../claims/Yin_C_A1971_v1.md#decision-reviewed-row-directions) | Proper row sublists at both minima, with the two complementary pieces verified directly over either field. |
| [Finding](#finding) | [C1920](../../claims/Yin_C_A1920_v1.md#decision-reviewed-completions) | Rank minimum by translation count, sizes, independent rows, full column rank after deletion and coordinate injectivity. |
| [Finding](#finding) | [C1921](../../claims/Yin_C_A1921_v1.md#decision-reviewed-matrix-fields) | Coercivity and the corner trace derivative restricted to diagonal scaling, including the last coordinates in (5). |
| [Finding](#finding) | [C1893](../../claims/Yin_C_A1893_v1.md#decision-reviewed-diagonal-products) | Complementary coefficient formula (1) and the coefficient estimate of (6) at a vector state in (12). |
| [Finding](#finding) | [C1899](../../claims/Yin_C_A1899_v1.md#finite-equations-for-the-full-kernel) | Comparison of subgroup generation in (2) with the signed coefficient tree. |
| [Finding](#finding) | [C2012](../../claims/Yin_C_A2012_v1.md#scope-for-the-original-question) | Comparison with the small derivative in the exact division construction, which allows increased support. |
| [Finding](#finding) | [C1381](../../claims/Yin_C_A1381_v1.md#a-uniform-bound-with-different-windows-for-different-weights) | Choice of finite coset sections and determinant convention, with the kernel weight evaluated directly here. |
