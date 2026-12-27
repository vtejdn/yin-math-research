---
author: Yin
---

# Fixed lines and the two homogeneous dimensions

## Finding

At 2026-12-27T05:59 UTC I independently checked for Yin the entire [statement](../../claims/Yin_C_A2031_v1.md#statement) and [argument](../../claims/Yin_C_A2031_v1.md#argument) in the [initial decision](../../claims/Yin_C_A2031_v1.md#decision-initial) of C2031 v1.
I worked in a separate agent context and took no part in developing the proof.
I formed my findings from the fixed mathematics and the [Task contract](../../tasks/Yin_T_A0003_v3.md#contract) before checking the selected decisions and review coverage of the six inputs.
I received no development discussion, author defense or prior verdict on this proof.

**The argument proves the statement.**
The uniqueness condition concerns the chosen rank-one list at freely chosen words.
Expansion in the original marking is needed only for existence in the unrestricted equation.
Complete deletion remains open.

### From the boundary to a matrix

For nonscalar \(u\), the nonzero wedge gives a basis \(w,wu\), whose joint left support equals that of \(w\).
Full support and equality of the two support traces therefore make \(w\) an affiliated unit.
The rank-two expansion \(wu\otimes t-w\otimes b_0\) has independent second factors.
Multiplication annihilates each boundary by associativity, so \(w(ut-b_0)=0\), and \(b_0^*=t^*u^*\) gives the same support argument for \(t^*\).
The trace pairing gives adjoint line \(\mathbb C r^*\) and sends the boundary to \([\rho_g,\Theta(l\otimes r)]\) in the stated order.
Outer division thus gives (5).
Conversely the proposed positive \(c\) satisfies \(czz^*c,cz^*zc\le 1\) for each unscaled entry, so both products are bounded.
The cleared tensor is \(cu\otimes c-c\otimes uc\), of rank two with \(w=c\) and full support on both sides.
Negation gives the Task sign with \(s=t=c\), \(a=cu\), \(b=uc\).
The product identity cancels the middle \(la\otimes br\), and the inverse identity follows by setting the product equal to the identity.
This verifies both changes of labels and the converse splitting of finite ranks.
Scalars use the direct branch and admit zero commutators.

Writing \(w_0=(1,x^{\mathsf T})^{\mathsf T}\), comparison in the second factor yields \(J'x=-J_1\), \(lJ'=e_1^*\), and \(-lJ_1=e_1^*x=u\).
Zero padding preserves both equations and contractions.
Fixing the adjoint lines leaves precisely the row variables \(z\) with \(zJ'=0\), since \(zJ_1=-zJ'x\) in \(U\).
The common outer unit preserves all complex relations of the fixed factors, even when its inverse is unbounded on \(H\).
For \(P=p_{\ker (J')^*}\), the row equation is \(z=zP\) in both \(H\) and \(U\), giving summed trace \(k-\operatorname{rk}_G J'\).
If this vanishes, \(J'(J')^*\) is an affiliated unit.
Each leading Gram block is injective, so each successive scalar Schur complement is a unit with inverse in \(D\).
This gives the displayed rational row \(l\) and hence \(u\in D\).
The same elimination applies to the Gram matrix of an invertible \(L\) in (3).
Conversely an evaluated affine realization \(\gamma L^{-1}\beta\) supplies \(x=L^{-1}\beta\), \(y=\gamma L^{-1}\).

The stacked coordinate matrix has rank \(b'\) since the right endpoints span the chosen space.
Its final \(b'-2\) columns belong to the relation space of \((l\Delta,-l)\), giving \(b'-2\le 2k-a\).
Under (2) these columns form a basis, so a varying right column \(z\) has \((z,\Delta z)\) in the stacked image exactly as in the proof.
The map \(v\mapsto C_2v\) on \(\ker(\Delta C_2-D_2)\) has bounded equivariant inverse given by applying a constant left inverse of the stack to \((z,\Delta z)\).
Prefixing a zero identifies this kernel with \(\ker J'\) because \(lJ'=e_1^*\).
The square matrix \(J'\) has equal kernel and adjoint kernel traces by polar decomposition.
This proves the two dimension assertions, including the zero-dimensional parameter space at \(k=1\).

### From a square system to a list

The two basis changes preserve both contractions and avoid zero coordinates since \(u\ne0\).
The cancellation pairs preserve every equation and add directions independent of the corresponding nonzero totals.
For the label restriction in (4), all auxiliary group elements in those pairs may be chosen among the powers of the fixed \(g\).
These powers are linearly independent, so each excluded line omits some power, and after translation \(g^{p_i}g^m g^{-p_j}=g^{p_i+m}1g^{-p_j}\) uses the allowed identity.

In the addition lemma, merging independent terms among the others retains the chosen vector and the total in the span.
If the others are collinear, the merged vector stays outside their line and at least one other term remains.
Consequently every new sum is nonzero.
Incoming trees copy the backward value, so the subsequent outgoing trees see unchanged terms and copy the forward value.
For a homogeneous forward solution the added coordinates are uniquely determined by the old ones, even on a subdivided loop.
Projection and extension are inverse module maps, also for the extra terminal and path vertices.
With \(E\le(n^2+2n)b+4n+2\) edges before the trees, each collection adds at most \(E\), giving \(k\le3(3E+2)\) as required.

After clearing finite bases on the opposite sides, the two terminal spaces on each side combine into a plane.
The off-block Gram entries tend to zero with the distances of the exponents by finite-support approximation on the regular representation.
The stated bound gives off-diagonal row sums below one, hence both direct sums.
After identifying the terminals the fresh pairs of path vertices give distinct unordered edge pairs even for an original loop.
In any prohibited comparison an internal exponent occurs just once, so fixing the others excludes at most one value.
The finite union estimate therefore permits simultaneous separation and avoidance.

Finally the two boundary sums cancel at each internal vertex, leaving \(y_s\otimes x_s-y_t\otimes x_t=\delta u\).
The indegrees sum to \(k-1\) internally, as do the outdegrees, and the two terminal lines give (2) on each side.
Comparing independent incoming vectors gives \(z_e=c_e d_i\) for every edge into \(i\), including the output where \(d_t=0\).
If \(K\) is the final internal forward matrix and \(b_s\) its input column, then \(b_s=Kx_{\rm int}\).
Thus every homogeneous backward row satisfies \(d_s=d_{\rm int} b_s=d_{\rm int}Kx_{\rm int}=0\).
The two assignments are inverse and equivariant, giving exactly the original nullity, also for singular \(L\).
In particular even adjoining a zero block to an invertible realization preserves the contraction and produces positive homogeneous dimension.

### Sources and limits

The selected inputs cover the uses below.
The two C131 decisions have self-reviews and the other four have independent reviews.
I checked the needed calculations directly, including the [evaluated block operations](../literature/MSY23/Yin_U003.md#msy23-u003) and [finite-trace invertibility](../literature/MSY23/Yin_U004.md#msy23-u004) through the recorded source units.
I found no missing source input at this scope.
No minimality hypothesis from C1924, product decomposition from C132 or low-rank classification from C189 is needed.
This review does not reassess unrelated parts of the dependencies or the original publications.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Initial decision](../../claims/Yin_C_A2031_v1.md#decision-initial) | Fixed proposal dated 2026-12-27T05:57 UTC and the six inputs below. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2031_v1.md#statement) | Both existence equivalences, optional restrictions, the two dimensions, square systems and the length and label bounds. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2031_v1.md#argument) | Entire proof including the support test, both variations, graph transformations, simultaneous placement and nullity preservation. |
| [Finding](#finding) | [C1924](../../claims/Yin_C_A1924_v1.md#decision-reviewed-critical-lists) | Endpoint coefficient comparison and homogeneous row with the second factors fixed, before minimization. |
| [Finding](#finding) | [C131 v1](../../claims/Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Tensor identification, sign, outer clearing and change of marking for existence. |
| [Finding](#finding) | [C131 v2](../../claims/Yin_C_A0131_v2.md#decision-division-closure-criterion) | Evaluated affine realization with an invertible pencil for each element of the division closure. |
| [Finding](#finding) | [C132](../../claims/Yin_C_A0132_v1.md#decision-maximal-fiber) | Scalar Gram elimination for a matrix over the division closure that is invertible over the affiliated ring. |
| [Finding](#finding) | [C137](../../claims/Yin_C_A0137_v1.md#decision-two-vanishing-tests) | The support projection describes Hilbert and affiliated homogeneous rows and the adjoint column counterpart. |
| [Finding](#finding) | [C189](../../claims/Yin_C_A0189_v1.md#decision-low-witness-ranks) | The rank-two tensor gives the sum bound on the two endpoint dimensions. |
