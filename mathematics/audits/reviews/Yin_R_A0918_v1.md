---
author: Yin
---
# Independent review of the probability estimate for mixed bases

## Finding

At 2026-12-20T14:16 UTC I found the full statement of Yin_C_A0960_v1 supported by its argument, including the separate bound for singular row choices.
I was the isolated reviewing agent for Yin and took no part in developing the proof.
For this initial review I read the statement and argument as registered at 2026-12-20T14:13 UTC, then checked the listed scaling reference and the scope of the [Task](../../tasks/Yin_T_A0009_v1.md#contract).
I received no prior verdict or development discussion.
This finding covers the finite-dimensional probability estimate only and makes no assessment of Task completion.

### Probability bounds

For each prescribed row selection the earlier rows span a proper subspace even at the last draw.
The next selected row has its marginal law independently of these rows, giving the bound \(m2^m\delta\) by two finite unions.
The main estimate concerns the intersection of failure with \(E\) and needs no marginal hypothesis.
In dimension one a nonzero scalar suffices on \(E\).
In all dimensions the strict norm inequality is open in the nonzero diagonal entries on \(E\), so countably many choices suffice for measurability.

I checked the reduction of each ratio by fixing the other pairs.
Dependent fixed rows exclude \(E\), and otherwise one change of basis and row order gives the same nonzero determinant factor for all four choices, including the empty fixed list when \(m=2\).
In the quotient, the squared norm of the projection difference for nonzero images is the squared sine of their angle, since in coordinates beginning with the first line the difference has trace zero and determinant equal to minus that squared sine.
The numerator after subtracting one has the factor \(-\det(a,b)\det(c,d)\), so the four lengths cancel in (3).
Zero images and zero denominators exclude \(E\), and either zero within-pair distance excludes a positive deviation on \(E\).

For \(0<r\le s\), set \(x=D(a,c)\) and \(y=D(b,d)\).
If \(s\ge 2r\), then \(x+y\ge s-r\) gives \(\max(x,y)\ge s/4\), so \(xy<rs/t\) gives \(\min(x,y)<4r/t\).
Otherwise \(\min(x,y)<r\sqrt{2/t}\le 4r/t\).
For \(x\le 4r/t\) the two norm factors after scaling in the direction of \(a\) are at most \(5r/t\) and \(6s/t\), respectively, for unit representatives.
The determinant acquires the factor \(r\), giving the claimed lower bound \(t^2/30\).
The same estimates apply with \(b\) as center and \(d,c\) in that order when \(y\le 4r/t\).

Both tests are determined by the other pairs and pair \(i\).
The indicated orthogonalization is Borel on each pivot choice, and on excluded inputs of the conditioning variables one can use the zero map.
The untouched pair \(k\) still has the original joint law.
Thus each test has conditional expected projection difference at most \(h\), giving probability at most \(30h/t^2\) by the threshold bound.
The union is taken without conditioning on \(E\), the ordering or which center works.
Reversing \(i,k\) establishes the other two bounds, for a total of \(120h/t^2\).
No independence within pairs or between tests is needed.

### Principal minors and scaling

Expansion along the coordinate rows after multiplication by \(W^{-1}\) introduces no sign because the deleted row and column sets coincide.
Every normalized principal minor is nonzero on \(E\), and the row factors cancel in each adjacent ratio.
For each chosen recursion the number of factors is bounded by one plus the sum of the three bounds for smaller sets.
Telescoping the product with moduli at most two and errors at most \(2t\) gives a uniform \(O_m(t)\) error.
Expanding against the negative identity cancels the constant via \((1-1)^{|J|}\) for nonempty \(J\), proving (4).

I checked the attribution in [Ser13](../literature/Ser13/readme.md#yin) against [Sergeev, arXiv:1110.4598v1, Section 1, page 1](https://arxiv.org/pdf/1110.4598v1#page=1).
The non-strict criterion there applies with weights \(|N_{ik}|/b\) and potentials \(y_i=1/D_{ii}\).
Zero edges impose no constraint.
I checked the source statement and convention, and verified the proof of (5) directly in the Claim.
Deleting repeated cycles never lowers a path product, even at equality or with zero edges.
Empty paths give positive maxima and appending an edge gives the inequality in the required direction.
This works for every \(b>0\) when \(\rho=0\).

For \(\rho>0\), the diagonal factors telescope around each cycle, so dividing the scaled matrix by \(\rho\) makes some simple cycle product have modulus one.
The condition of attaining modulus one on some simple cycle is closed by finiteness.
On the resulting compact set a shortest cycle of nonzero entries has no extra internal edge, since the return arc would close a shorter cycle.
This includes loops and cycles of length two.
Its principal determinant has exactly one nonzero term, so the continuous maximum over nonempty principal minors has strictly positive minimum.
Undoing similarity and scalar normalization gives a minor of modulus at least \(c_m\rho^{|J|}\).
If \(\rho\ge\epsilon/(2m)\), this is at least \(c_m(\epsilon/(2m))^m\) since \(|J|\le m\) and the threshold is below one.

Taking \(C'_m a_m<c_m/(2m)^m\) and \(0<a_m\le 1/2\) rules out this case by (4).
The operator norm is at most \(m\) times the largest entry modulus, so the given two invertible diagonal factors achieve error at most \(\epsilon/2\).
There are at most \(\binom m2 2^{m-2}\) ratios for \(m\ge2\), giving the asserted law-independent bound with \(t=a_m\epsilon^m\).
I found no unresolved proof step or missing substantive source at this scope.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0960_v1.md#statement) | Both probability estimates for independent copies of any paired law, with the marginal hypothesis only for singular choices. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0960_v1.md#argument) | Whole proof, including quotient tests, conditional bounds, principal minors, cycle scaling and measurability. |
| [Finding](#finding) | [Scaling criterion](../literature/Ser13/readme.md#yin) | Section 1 opening statement and reciprocal potential convention for (5), with the path proof checked locally. |
