---
author: Yin
---

# Singular mass near zero when the cube and square coincide

## Finding

At 2026-12-25T04:30 UTC I independently checked the full statement and argument of [C1860 v1 through its initial decision](../../claims/Yin_C_A1860_v1.md#decision-initial) for Yin.
**Both strict mass bounds and the rank conclusion hold for either sign.**
I reviewed the fixed proposal, J19 and the cited mathematical inputs in an isolated agent context, with no role in proof development and no proposer discussion, defense or earlier review of this submission.
After forming my findings I checked the scope of the reviews of the prerequisite claims.

### Reduction and conditional tests

Right cosets give copies of the subgroup operator, with the regular trace evaluated at the identity in the subgroup.
If the common power is trivial then \(T\) is \(1\) or \(3\).
Otherwise \(1,a,b\) are distinct, giving second moment three.
For infinite \(G/G''\), C1858 supplies injectivity and a nonnegative ordinary logarithm.
The tangent bound for \(\tfrac12\log(s^2)\) at \(s^2=3\) is positive and integrates to \(\tfrac12\log 3\).
Replacing it on the closed interval through \(10^{-10}\) by \(-10\log 10\) subtracts at least \(10\log 10\) times the mass there.
The claimed strict comparison follows from \(3^{39}<10^{20}\).

For finite \(G/G''\), C1858 supplies exactly the \(3+9\cdot13\) distinct cosets needed in C1859.
The central phase factors leave the corresponding words conditionally orthonormal.
For columns with \(V_i^*V_j=\delta_{ij}p\) and \(AV=V\Lambda\), the conditional squared norm of \(V_iV_j^*\) is \(d\).
Its three pure power coefficients have modulus \(d\delta_{ij}\), and each of the nine coefficients for a given string has modulus \(d|H_s(i,j)|\).
This proves the same nine bounds for the polar columns used below, independently of exact exchange.
Their diagonal cases give \(1/d\ge3\) wherever \(d>0\).
The exact kernel satisfies the recursion and support restriction of C1859.
Reflection with conjugation and the coordinate swap preserves the system, so the cell bounds transfer without assuming equality of the two densities.

### Certificate on the angular cells

The tangent inequality for each square has linear term \(18w_{ij}\operatorname{Re}(\overline{L_s(i,j)}F_s(i,j))\).
In the bilinear pairing, moving the factors of the two shorter terms across gives precisely the two ordinary transpose updates in the proof.
I checked the indices in the verifier, including the two additions to a common shorter string when both deletions agree.
Processing longer strings first collects all contributions to a scalar coefficient before bounding its modulus.
The loss \(\sum_s|[M_s,R]|\) then covers every choice \(|x_s|\le1\), without any contraction hypothesis on the recursively generated matrices.

I checked the programs of J19 and ran the documented command with assertions enabled in Python 3.14.3, NumPy 2.4.4 and SciPy 1.17.1.
The search supplies integer tests and weights, with nonnegativity and total \(S\) of the weights checked before use.
The verifier's scaled square loss rounds \(9\sum w(a^2+b^2)/S^2\) up for integer inputs \(w,a,b\).
The discarded product of linear terms has norm at most \(L_1L_2\), and \(e_1D_2+e_2(D_1-e_1)\) bounds the remaining errors, counting their product once.
The four coefficient floors cost at most four units in complex one-norm.
Inversion and square root use residuals evaluated on the proposed affine functions before assigning their errors, with positive checked denominators and nonnegative radicands from the root weights.
I verified the stated enclosure of \(\pi\) by rational alternating sums with 16 and 17 terms and checked \(2S<3^{19}19!\).
The degree eighteen evaluation uses \(i\theta/6\), and the powers, conjugations and two normalized outer products give exactly \(C,R,\Lambda\) of C1859.

Each reciprocal contributes \(\lceil S^2/b\rceil\) in scaled units for a scaled lower bound \(b\ge3S\).
The two boundary cells use \(\lceil S/3\rceil\) each.
Pairing opposite angles gives normalized weight \(1/(2N)\) per cell.
All 2046 interior cells improved on one third, and I reproduced
\[
 \frac{10344920768325561467758}{409600000000000000000000}
 <\frac{253}{10000}.
\]
This bounds the kernel mass since the exceptional angles have measure zero.
I also reproduced the coarser 1024-cell comparison, approximately \(0.02549376\), which misses the target.

### Passage to a closed interval

C9 v9 applies with \(h=10^{-10}\).
Intersecting its largest-weight partition with any measurable central cut gives \(d\le1/3\) almost everywhere, and the support extends at most \(4\pi h\) beyond each end of the half-circle.
On the interior cells, equation (4) of C9 v9 bounds the compression error by \(5\sqrt2 h/3<3h\).
The sine bounds on the positive cells give \(t_0\ge2/(27N^2)\), \(t_2\ge2/(9N)\) and \(t_1\ge1/3\), with the last two indices exchanged on reflection.
Thus each \(t_j\ge1/(16N^2)>3h\), ensuring initial projection \(p\) for each polar part on the cut.
Dividing the difference of squares by at least \(1/(4N)\) gives the individual error \(12Nh\).
Orthogonality of ranges bounds the two column errors by \(12\sqrt3 Nh\) and \(24\sqrt3 Nh+h\), respectively.
Since \(B^2=1\), the exchange error on each of \(u,v\) is at most \(64Nh\).
Their Gram eigenvalues are \(1\pm\rho\), with \(\rho\le1/\sqrt2\), giving the asserted operator bound \(\eta=170Nh\).

Conditional Cauchy-Schwarz pairs the error on a unit column, of conditional squared norm at most \(\eta^2 d\), with a translated column of conditional squared norm \(d\).
Division by \(d>0\) thus costs at most \(\eta\) at either end, uniformly even for small \(d\).
The corner \(RH_sR\) supplies a scalar of modulus at most one by contractivity.
Matching this corner leaves two end errors at length zero and at most \(2\eta\) plus twice the preceding bound at each further length.
The squared coefficients \(2^2,6^2,14^2,30^2\) with multiplicities \(1,2,4,6\) sum to \(6260\).
The weighted norm comparison therefore costs at most \(3\eta\sqrt{6260}<1/120\), as checked by squaring.
Taking the maximum with \(\sqrt3\) preserves the error bound.
Since \((1-1/(120\sqrt3))^{-2}<101/100\), each reciprocal bound increases by a factor of at most \(101/100\).
The extra angular mass is at most \(4h/3\), leaving the positive margin
\[
 \frac1{39}-\frac{101}{100}\frac{253}{10000}-\frac{4h}3
 =\frac{2860829}{32500000000}.
\]
The regular rank follows by subtracting the kernel bound from one.

### Sources and limits

The invoked project inputs are covered by [R1734](Yin_R_A1734_v1.md#finding) for the common-power compression, [R1821](Yin_R_A1821_v1.md#finding) for both quotient cases and [R1822](Yin_R_A1822_v1.md#finding) for the conditional tests with that separation.
I checked their applications and found no missing mathematical source.
I did not rerun the separate group enumeration underlying C1858.
No optimality of the floating point search, general injectivity, logarithmic integrability or Task completion is certified here.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1860_v1.md#statement) | Both signs in every torsion-free ambient group, mass at zero, closed interval and rank. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1860_v1.md#argument) | Whole proof, including both quotient cases, dual bounds, integer enclosures, perturbation and angular integration. |
| [Finding](#finding) | [C9 v9](../../claims/Yin_C_A0009_v9.md#decision-reviewed-one-fifth) | Equations (3) and (4), angular support and polar decomposition on arbitrary central subsets. |
| [Finding](#finding) | [C1858 v1](../../claims/Yin_C_A1858_v1.md#decision-reviewed-central-words) | Nonnegative ordinary logarithm and injectivity in the infinite case, separation of the 120 words in the finite case. |
| [Finding](#finding) | [C1859 v1](../../claims/Yin_C_A1859_v1.md#decision-reviewed-nine-tests) | Conditional trace, root data, exchange, recursion, reflection and Bessel bounds for the stated words. |
| [Finding](#finding) | [J19](../../computations/programs/Yin_J_A0019/readme.md) | Reproduction at 2048 cells and comparison at 1024. |
| [Finding](#finding) | [Summation](../../computations/programs/Yin_J_A0019/main.py) | Strings, cells, scaled reciprocal rounding and strict comparison. |
| [Finding](#finding) | [Verifier](../../computations/programs/Yin_J_A0019/enclose.py) | Full integer arithmetic, trigonometric data, transpose updates and lower bounds on whole cells. |
| [Finding](#finding) | [Search](../../computations/programs/Yin_J_A0019/search.py) | Candidate generation and conversion to integer weights and test matrices. |
