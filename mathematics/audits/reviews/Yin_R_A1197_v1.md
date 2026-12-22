---
author: Yin
---
# Independent review of logarithmic realizations with a two-dimensional top

## Finding

At 2026-12-22T06:43 UTC I found that the [argument of C1246 v1](../../claims/Yin_C_A1246_v1.md#argument) establishes its full [statement](../../claims/Yin_C_A1246_v1.md#statement) at Git blob `9ecf873919253f410e2ac36fd154b3f507ddf158`.
I reviewed the claim for Yin in a separate agent context and took no part in developing or repairing the proof.
I received the scope, human requirements, rules and access to the mathematical inputs without proposer discussion or defense.
I formed my findings on blob `421463eec750e9f064a24ffcc41639045067ddc3` from the statement, argument and relevant input mathematics before consulting assessments or prior reviews.
The introduction initially omitted the invariant form in describing the commuting block criterion, and the converse left the truncated algebra implicit.
I checked the revised wording naming both conditions and specifying \(A/J^N\).
Reversing just these two clarifications in memory reproduced the initial blob, with the statement and proof obligations unchanged.
This review gives no Task completion verdict.

### Transfer and the first layer of dimension one

The generators and their inverses give the finite presentations needed for the weights and projected equations in C1244.
Adjoint symmetry on the closed convex hull identifies the ranks on \(M\) and its conjugate dual.
Equal dimension gives equal multiplicities by C990, and the leading determinant coefficient gives a nonsingular Hermitian intertwiner by the phase argument.
This use of C1244 precedes any need for equality in its layer bounds.
Those bounds give \(N\le 2q\), with C1245 applicable at equality since the top then has dimension \(N/q=2\).
In the strict case the nonzero last layer has dimension at most \(N/q<2\), so its orthogonal complement \(U\) has codimension one and contains \(JM\).

Indecomposability gives the nilpotent nonunit ideal \(D\) with scalar quotient by C1245.
Both \(M/U\) and \(U/JM\) are one-dimensional over \(\mathbb C\).
On the inverse image of the graph of any isomorphism of simple \(E\)-subquotients, the two projections modulo the denominators are onto with zero kernel in dimension.
The same holds onto the two scalar images after simultaneous multiplication, since the scalar is central.
Thus each simple subquotient has the same scalar image dimension as the last layer, killed by \(z\) since \(U_{q-1}\subset z^{q-1}V\).
This gives the first two inclusions in (1), and divisibility of the last letter gives the third.

If \(DW_j=0\), the layer splits as a sum of simples, hence \(U_{j+1}=zU_j\) in dimension.
Its normalized dimension is then \(d(U_j\cap\ker z)\le 1/q\).
Each layer is nonzero since equality of consecutive powers on \(M\) would persist to the last power.
Thus this layer has dimension one, and annihilation by \(D\) persists because the next layer is a quotient of a sum of copies of this one.
Conversely a one-dimensional layer is killed by \(D\).
If such a layer precedes the last, both successive intersections with \(\ker z\) have dimension \(1/N\) and are nested.
Consequently \(U_j\cap\ker y\subset zU_j\) in dimension for \(y=z^{1/2}\).
The inverse image of \(y^2U_j\) in \(U_j\) under \(y\) is \(yU_j+(U_j\cap\ker y)\), giving equality of kernel and image on this simple layer.
Transfer gives image dimension \(1/(2N)\) on each of \(H,W\), where \(y^2=0\) in dimension.

### Comparing the two top quotients

The kernel of the adjoint of the word row represents \(U\) because \(J^{q-1}\) is stable under the involution.
After the first letter each of the remaining \(q-2\) letters contributes a factor \(z\), with exponent zero allowed at \(q=2\).
Thus the indicated kernel of \(z^{q-2}B^*\) lies in \(P\).
Coordinatewise \(\|B^*K\|=\|\Delta K\|\le z^2\), including on the zero spectral space of \(\Delta\).
Dividing \(z^{q-2}B^*K\) by \(z^q\) before quotienting therefore gives a bounded family.
It follows that \(KV\subset P\) and \(zKV\subset U_1\) in dimension.
Polar decomposition gives both factorizations between \(B\) and \(\Delta\) by bounded partial isometries.
On \(\Delta\ge z^{3/2}\) the multiplier \(z^{3/2}/\Delta\) is bounded by one, and on the complementary projection \(K\ge z^{1/2}\) gives the same bound for \(z^{3/2}/(zK)\).
This proves (4) without inverting a vanishing scalar in the quotient ring.

On \(F=V/zV\) the image of \(y\) has dimension \(1/(2q)\), half the total, so it equals the kernel in dimension.
For the projection \(F\to H\), the inverse image of \(\ker y|_H=yH\) is \(B_0+yF\) in dimension.
Applying \(y\) gives \(B_0\cap yF=yB_0\), proving the same kernel and image identity on \(B_0\).
All these operations on projected equations preserve equality in dimension by the projection and kernel formulas of C1244.
By (4), \(C=zV/U_1\) lies in \(\ker y|_W=yW\).
Thus \(B_0=W/C\) gives \(d(B_0)/2=d(B_0/yB_0)=d(W/yW)=d(W)/2\).
This would force \(d(C)=0\), contrary to \((1-1/q)-(1-2/N)>0\).

### The flag, the model and the examples

The first \(q-1\) layers now contribute at least \(2(q-1)\) dimensions.
With the last line and \(N<2q\), equality follows and \(N=2q-1\).
On each two-dimensional layer (2) forces a nonzero action by \(D\), so nilpotence gives an image line killed by \(D\).
The adjoint preserves \(D\) and its selfadjoint elements span it over \(\mathbb C\).
Avoiding finitely many proper real subspaces gives one \(Q\) nonzero on every such layer.
The simple quotient \(M/U\) gives \(DM\subset U\), and the image line on the top gives \(U=DM+JM\).
Commutation with the action gives all the indicated flag steps, including \(J^{q-1}U=0\).
Since \(J^iM\) pairs trivially with \(J^{q-1-i}U\), complementary dimensions give the stated orthogonality at both parities.
The map induced by \(Q\) lowers the flag by at least one step, using \(D^2W_i=0\) on the odd steps.
The perfect pairings of graded lines identify the adjoint to step \(a\) with step \(N-2-a\).
These indices have opposite parities, so the nonzero even maps force all the odd maps to be nonzero.
Their composite gives \(Q^{N-1}\ne0\).

For any other commuting block \(T\), both \(T\) and \(T^\#\) lie in \(D\).
The nonzero leading coefficient \(T^{N-1}\) excludes only finitely many values of \(\zeta^2\) in the phase argument.
Evaluation on a cyclic vector gives unique polynomial coefficients through degree \(N-1\) for the \(h_i\), real by selfadjointness with zero constant terms by nilpotence.
In reverse, the last-coefficient form has invertible antidiagonal Gram matrix and makes real polynomials in the block selfadjoint.
The exponential and logarithm substitutions of C1213 followed by formal sine and its inverse give the \(h_i\) as coordinates in \(A/J^N\).
The form is therefore invariant for \(A\), and multiplication by \(t\) commutes with the action.
This does not require the images of the \(h_i\) to generate the scalar model algebra \(\mathbb C[t]/t^N\).

For each allowed order \(n\), the unitary germs of C1244 realize the prescribed action modulo \(t^n\).
At \(t=e^{-L/n}\), an analytic pivot of order \(j\) contributes \((1-j/n)_+/(N/n)=(n-j)_+/N\) by the elimination in C1221.
This includes pivots of order at least \(n\), and one tuple works for every fixed rectangle over the full range of large \(L\).
The converse inclusion \(\mathcal L\subset\mathcal C\) is immediate.

For \(t^2,t^3\) the powers of \(J\) give the ideals \((t^{2i})\) at step \(i\).
For \(q\ge3\), comparing degrees two and three in \(t^2R(t)=t^3R(1)\) kills the constant term of \(R(t)\) and equates its linear coefficient to the constant term of \(R(1)\).
The triangular top action of an idempotent is therefore zero or the identity.
Iteration into \(J^qM=0\) for the idempotent or its complement excludes a nontrivial splitting.
At \(q=2\) the top dimension excludes any linear term in the scalar model, so the line spanned by \(t\) splits off from the span of \(1,t^2\).

### Evidence and limits

I checked the three selected input arguments at their uses and compared [R1195](Yin_R_A1195_v1.md#finding), [R1196](Yin_R_A1196_v1.md#finding) and [R1164](Yin_R_A1164_v1.md#finding).
Restoring each initial selector and dropping the later decision in memory reproduced all three reviewed blobs.
I checked the [projection calculus](../../claims/Yin_C_A0982_v1.md#dimension-calculus-on-all-modules), [finite weights](../../claims/Yin_C_A0990_v1.md#a-weight-exposed-by-finitely-many-matrices), [tail hypothesis and adjoint symmetry](../../claims/Yin_C_A1212_v1.md#a-necessary-inequality-for-logarithmic-limits) and [analytic elimination](../../claims/Yin_C_A1221_v1.md#realization-on-equal-layers) at these interfaces.
I reused the source records for the [rectangular rank axioms](../literature/JZLA20/Yin_U001.md#rank-and-closures) and the [bounded determinant argument](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) without re-auditing the original papers.
I found no unresolved source issue at the inspected uses.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1246_v1.md#statement) | Both dimensions, equivalences, required form and block, arc sizes and examples. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1246_v1.md#argument) | Whole proof including layer dimensions, scalar images, comparison of the two quotients, paired flag, polynomial model and indecomposability. |
| [Finding](#finding) | [C1244](../../claims/Yin_C_A1244_v1.md#decision-reviewed-positive-layer) | Bounds, invariant form without equality, product rank, scalar kernel and image dimensions, divisibility of letters and analytic realization at all indicated orders. |
| [Finding](#finding) | [C1245](../../claims/Yin_C_A1245_v1.md#decision-reviewed-doubled-order) | Classification at top dimension two and total dimension \(2q\), nilpotent ideal, graph transfer and propagation on later layers. |
| [Finding](#finding) | [C1213](../../claims/Yin_C_A1213_v1.md#decision-reviewed-free-group-jets) | Free formal selfadjoint coordinates in the truncated group algebra for the model and the examples. |
