---
author: Yin
---

# Even powers at one height and the dependence of the distance bound on the scale

## Finding

At 2027-01-02T08:00 UTC an isolated agent for Yin independently checked the entire statement and argument of C3049 v1, including the cited interfaces.
The agent had no role in the development and received the fixed mathematical inputs, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the applicable instructions without development discussion, assessments or earlier findings.

Equations (2)–(6), the commuting criterion and the integral comparison hold at their stated scopes.
There is one exception to a full positive verdict.
If “the same type of bound” following (3) means the right side of (3) times word length with only a change in the size constant, it fails for an allowed all-zero list.
The proof gives a word length bound with a separate additive \(d\) in the coefficient.
This distinction does not affect the height application, which allows dependence on \(d\).

### The zero index

Take \(G=\mathbb Z/3\), and let both generators act by inversion, for example through the height modulo two of the group in the second part.
Then \(c\) acts trivially.
In the scalar group algebra let \(p_0,p_1,p_2\) be the three character projections, each of trace \(1/3\), with inversion exchanging the last two.
For arbitrary \(d>0\) put
\[
 X=p_0+e^d p_1+p_2,\qquad P=aX=bX=p_0+p_1+e^d p_2,\qquad
 T=e^{-d}P^{-1}X=e^{-d}p_0+p_1+e^{-2d}p_2 .
\]
This is an injective \(X\) with the required scaled identity.
Indeed \(0<T\le I\), and
\[
 U=P^{1/2}[\,I\ \ 0\,],\qquad V=P^{1/2}[\,T\ \ (I-T^2)^{1/2}\,]
\]
give \(UU^*=VV^*=P\) and \(e^dUV^*=X\).
Take \(r=w=k=1,\ B_1=P^{1/2},\ z_1=e,\ n_1=0\).
Here \(K_c=G\), \(M=(e)\) and \(L_-(M)=0\).
The right side of (3) stays constant, whereas the logarithm of \(X^{1/2}P^{-1/2}\) takes values \(0,d/2,-d/2\), giving \(D(e,a)=d/3\) at length one.
If any \(n_j\ne0\), the separate \(d\) is absorbed by \(d\sum_j|n_j|\).
Full column rank for an all-zero list forces \(r=1\).

### Recovery and the polar loss

In the adjoint, \(c^{2n_j}(z_i^{-1})\) multiplies \(B_i^*P^{-1/2}\) on the left, as in [C2995 (7)](../../claims/Yin_C_A2995_v1.md#testing-all-rows-on-a-single-cut).
The block Gram is \(P^{-1/2}(c^{2n_j}P)P^{-1/2}\), so [C3048 (3)](../../claims/Yin_C_A3048_v1.md#the-swap-on-the-two-orbits) bounds its block's positive logarithmic integral for either sign of the index.
The affiliated left inverse costs \(wL_-(M)\) by reciprocal positive singular values and the common trace divisor.
Taking the increasing cutoff limit in [C1311 (4)](../../claims/Yin_C_A1311_v1.md#elementary-comparisons-and-minimality) gives (5) for the recovered column.

Distinct right cosets eliminate the off-diagonal pairs by bimodularity.
The inequality \(P\le rY_c\) gives injectivity of \(Y_c\) and \(\|P^{1/2}Y_c^{-1/2}\|\le\sqrt r\).
Consequently \(l(R_0)\le L_+(V_0)+(\log r)/2\).
The relative operator of [C2986 (1)](../../claims/Yin_C_A2986_v1.md#a-relative-formula-before-omitting-zero) is \((R_0R_0^*)^{-1}\), giving (3) by polar decomposition without subtracting divergent integrals.
Since \(c\) fixes \(Y_c\), \(D(b,a)\le2l(R_0)\).
The [successor comparison in C3048](../../claims/Yin_C_A3048_v1.md#the-comparison-of-successors) gives \(\eta=d\) and \(2D(e,a)\le d+\eta+D(b,a)\).
Thus \(L=\Gamma\), both generator distances are at most \(d+3l(R_0)\), and left invariance gives the corresponding word estimate.
Square factors or common initial projections give \(\eta=0\), impossible since \(d>0\).

### The two uses of commuting labels

Each pair of injections differing in the last column choice forbids at most one new index by commutativity and the infinite ratio orbit.
There are at most \((r!)^2\) pairs and at most \(r-1\) previously used indices.
The determinant therefore has \(r!\) distinct signed monomials.
A singular value at most \(s\) forces determinant modulus at most \(r^{r-1}s\).
On the torus of the finitely generated entry subgroup, [C1790 (4)](../../claims/Yin_C_A1790_v1.md#sublevel-sets-independent-of-the-frequencies) gives the power bound for small \(s\), as in [C2995 (5)](../../claims/Yin_C_A2995_v1.md#rows-over-the-center-of-the-base).
Increasing the constant covers the rest of \((0,1]\).
The bound excludes a kernel and integrates at \(s=e^{-t}\) uniformly in the labels.
For \(r=1\) the entry is unitary.
Right cosets preserve the regular law.

Conjugation gives \(H_j\) at height \(j\), so \(c\) fixes \(A\) and moves the height-one sites of \(aA\) in infinite cycles even after squaring.
A nonempty finite support on those cycles cannot be periodic.
After grouping, the fixed parts stay on the left with the coefficients, and the remaining parts meet the commuting test with at most \(m\) labels.
For the second use, \(h=c_{-j_0}\) has the same infinite-cycle property on every occupied coset site and fixes the line and \(J\).
One can choose \(j_0\) from the lower height bound alone.
The relative changes now cost at most the generator bound times \(2j_0+4|n|\) for \(h^{2n}=a^{-j_0}c^{2n}a^{j_0}\).
This use of (5) needs no second exact identity.
The two expectations retain precisely equal coset parts, since an unequal ratio already moves infinitely under \(h\).
Separate column blocks for the surviving groups give width at most \(mw\), including the case of no occupied coset sites.

### The line and the final relative loss

In a fixed weak order of the \(2q\) displacements, at most \(q\) classes have multiplicity at least two.
In decreasing order each singleton must put its last nonidentity entry at the last nonidentity coordinate of the preceding product.
An empty preceding support rules it out, since inserting a nonidentity entry into a product equal to the identity gives a nonidentity conjugate.
This works for either sign and arbitrary lamps.
Taking absolute values of phases gives the tail bound \((2q/(\delta\sqrt v))^{2q}\), at most \(4^{-q}\) for the stated positive choice of \(q\).
This proves (6) uniformly, independently of the support-dependent comparison in [C2982](../../claims/Yin_C_A2982_v1.md#singular-mass-on-one-orbit).

Normality of \(N\) makes the restriction equivariant, so right coset compression and Cauchy–Schwarz preserve the [quadratic inequality of C2980 v2](../../claims/Yin_C_A2980_v2.md#the-spectral-estimate).
Faithfulness gives injectivity of \(Y_N\).
Every site orbit is infinite, hence the finite-orbit subgroup is \(J\).
For \(m'\le m\) distinct surviving line positions, [C2987 (5)](../../claims/Yin_C_A2987_v1.md#a-positive-lower-bound-after-normalization) gives the invariant normalization with \(R^2=m'E_JY_N\) and normalized expectation \(I/m'\).
The empty word suffices.
Each nontrivial line ratio has stabilizer \(N\) by its last occupied coordinate.
For [C2994](../../claims/Yin_C_A2994_v1.md#a-finite-family-of-subgroups), the conjugation-closed family \(\{\Gamma,N\}\) contains every \(J_T\), including \(\Gamma\) for the empty set.
Taking \(L_T=J_T\) gives identity transfers and all required finite indices and orbit sizes equal one.
Equation (6) supplies the phases estimate at \(1/(4(m')^2)\).
The uniform logarithmic tail integrates, giving the second bounded loss by [C2986 (3)](../../claims/Yin_C_A2986_v1.md#changing-the-normalizing-form).

Since \(J\le K_N\), the expectations compose.
The losses telescope at equal positive regularization, and \(X\le mE_JX\) gives (4) by C2986 even at individual logarithms \(-\infty\).
Restriction deletes coefficients after multiplication, and squaring positive singular values doubles their logarithms with the summed trace.
This also covers rectangular integral \(A\) by zero padding.

### Source scope

The cited fixed inputs support the indicated uses, including the [last example of C3026](../../claims/Yin_C_A3026_v1.md#an-example-with-no-common-translate-even-at-one-point), where equal-length inverse words differ at height \(-n\) by coordinates in \(H_{-n}\).
No missing direct external input was identified.
The review checked applicability of the upstream mathematics without recertifying its complete proof chains or original literature.
The comparison leaves the individual logarithm over \(J\) unrestricted and does not settle A0006 v2.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C3049 v1 statement](../../claims/Yin_C_A3049_v1.md#statement) | Both parts, all quantifiers and uniformity, with the zero-index exception to the distance estimate above. |
| [Finding](#finding) | [C3049 v1 argument](../../claims/Yin_C_A3049_v1.md#argument) | Whole argument and cited interfaces, including the separate scale contribution in the generator estimate. |
