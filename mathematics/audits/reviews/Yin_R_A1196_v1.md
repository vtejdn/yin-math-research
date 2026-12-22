---
author: Yin
---
# Independent review of doubling the order of a logarithmic realization

## Finding

At 2026-12-22T06:30 UTC I found that the [argument of C1245 v1](../../claims/Yin_C_A1245_v1.md#argument) establishes its full [statement](../../claims/Yin_C_A1245_v1.md#statement) at Git blob `1e0a363d5c2a73614f656cd608563d11db69e582`.
The higher-dimensional assertions concern indecomposable modules, and the monotonicity assertion retains the hypothesis \(r_M\in\mathcal C\).
I reviewed the claim for Yin in a separate agent context with no role in proof development or repair.
I received the scope, human requirements, applicable rules and access to the mathematical inputs without proposer discussion or defense.
I formed my initial findings from the statement, argument and relevant input mathematics before consulting assessments or prior reviews.
This finding gives no Task completion verdict.

### Scalars on subquotients

The finite generators and their inverses give the presentations used in C990 and C1244.
Evaluating endomorphisms on tuples and taking sums therefore realizes every \(E\)-invariant subspace by projected equations.
The product rank of C1244 pulls their dimensions back to ordinary dimensions divided by \(N\).
This applies also to the inverse image of an \(E\)-linear graph between subquotients.
Modulo the denominators its two projections are onto with zero kernel in dimension.
Simultaneous multiplication by a central scalar preserves the graph, so the two projections still have zero kernel on its scalar image.
They cover the respective scalar images in dimension since projection commutes with the scalar and taking an image preserves equality in dimension.
The same calculation with complementary subspaces gives additivity for direct sums.

For indecomposable \(M\), C990 gives the nonunit ideal \(D\).
Every endomorphism differs from a scalar by a singular map, so \(E/D=\mathbb C\).
Every maximal left ideal equals \(D\), and multiplication by \(D\) lowers a composition series of the regular module, proving nilpotence.
The nonzero last layer contains a simple submodule killed in dimension by \(z\) since \(U_{q-1}\subset z^{q-1}V\).
Graph transfer therefore kills the semisimple quotient \(M/(DM+JM)\) in dimension.
Its normalized dimension is at most \(1-d(zV)=1/q\).
If \(DM\subset JM\), this gives \(zV\subset U_1\) in dimension, and the word row gives the converse.
Thus C1244 gives equal layers and its test applies since \(D\) kills every layer.
More generally the arrow images span each successive layer and hence propagate annihilation by \(D\).
On each such layer the vanishing of \(z\) gives \(zU_i\subset U_{i+1}\) in dimension, and the word rows give the converse.
Thus multiplication by \(z\) is onto the following layer in dimension, proving monotonicity.

### The refined flag and positivity

The top dimension \(N/q\) gives saturation in C1244.
The adjoint preserves both \(D\) and the common kernel \(I\) on the layers.
Consequently (2) gives \(0\ne K_j\subset S_j\), and the pairing identifies \(S_j\) with the annihilator of \(K_{q-1-j}\).
If \(y=z^{1/2}\) kills one simple subquotient in dimension it kills \(S_j\) and \(W_j/K_j\) there.
On the full layer its image and kernel agree and have half the layer dimension by (3).
The image lies in \(K_j\) and the kernel contains \(S_j\) in dimension, forcing equality throughout and \(\dim K_j=p/2\).
This identifies all the \(F_i\) with \(y^iV\) in dimension.
The paired annihilators give (5) at odd indices, and \(D^2\subset I\) gives the lowering property there.

Multiplication by \(y\) has kernel \(F_{2q-1}\) and image \(F_1\) in dimension and commutes with every rectangular test.
The ordinary ranks on the quotient and image therefore agree, and equal total dimensions turn the weights of C990 into equal multiplicities.
The induced endomorphism and its adjoint have the same kernel and image by (5).
Their phase combination has invertible induced map for a generic phase by its leading determinant coefficient.
It lies in \(D\) and loses exactly the common last step of dimension \(p/2\) on each nonzero \(F_i\), hence maps onto \(F_{i+1}\).

The forms on \(F_{q-1}/F_q\) are independent of lifts by (5).
If the space contains no positive definite form, separation from the open cone gives a nonzero positive semidefinite witness, whose rank-one decomposition gives the tuple in the proof.
Taking both Hermitian parts extends vanishing to all \(R\in D\).
Since \(E/D\) acts by scalars on the layer, \(Ev\cap F_q^l=Dv\), and \(S^\#D\subset D\) for \(S\in E\) gives (6).

The orthogonality calculation of C1244 uses only the indicated steps of the flag and the common cutoff \(e^{-L}\).
Indeed \(y^n=e^{-L}\) before quotienting for either choice of length and scalar.
The orthogonality hypothesis places \(y^bP\) in the adjoint formula in dimension, so the bounded image matrix \(Y\) satisfies \(r(y^bY^*Y)=0\).
On each singular value \(0\le s\le1\) the observation of \(y^{(n+b)/2}s\) is half that of \(y^bs^2\).
The kernel formula then places \(P\) in step \((n-b)/2=m+1/2\) in dimension.
At \(n=2q\) this kills the image of \(Ev\) on the middle layer by \(y^{1/2}\).
That nonzero image splits because \(D\) kills the layer.
On each summand the scalar has square zero in dimension, so its image has at most half the summand dimension.
Equality on the full layer forces equality on each summand, contradicting vanishing.
Thus a positive form exists, and the determinant perturbation preserves positivity and supplies all the required images.
The lifted basis is free by dimension, and \(2(q-1)+1=2q-1\) gives the positive constant coefficient needed for the Hermitian congruences of C1244.
For odd \(q\), \(K_m\subset S_m\) makes its preimage isotropic, so the same calculation at length \(q\) kills a nonzero subquotient by \(z^{1/2}\), as required to start the refinement.

### Layers of dimension one or two

A one-dimensional layer is simple.
In the decomposable case with \(p=2\), each summand has nonzero top and nonzero socle, which lies in \(J^{q-1}M\) by C1244.
Thus both summands have dimension at least \(q\), forcing equality and one dimension at each step.
A map nonzero on the top is onto by iteration with the nilpotent ideal, hence invertible by dimension.
The diagonal or full matrix image on the top is therefore semisimple, and the common kernel \(I\) gives the same conclusion on the middle layer.

For indecomposable \(M\) with \(p=2\) and \(DM\not\subset JM\), the nonzero action of the nilpotent ideal \(D\) on the top has a common image line which it kills.
Its action is the full one-dimensional space of maps from the quotient to that line.
For even \(q\) the selfadjoint \(Q\) thus spans \(D\) modulo \(I\).
If (7) fails, a Hermitian part and sign give a selfadjoint \(R\in I\) whose form is positive on \(K_m\).
Then the form from \(QRQ\) is positive semidefinite with kernel \(K_m\).
Adding a large positive multiple makes the determinant positive while preserving positivity on that line, so the feasibility test applies.

For invertible \(B_m\), the spanning arrow images propagate surjectivity forward and the common zero kernel propagates injectivity backward.
The kernel assertion follows from \(J^{q-1-j}w=0\) and the annihilator identity of C1244.
This includes \(q=2\), where \(B_m=B_0\).
Then \(Q^2M=JM\) by iteration, and \(Q_0\) of rank one makes \(QM\) of codimension one.
The single nilpotent block has polynomial commutant by evaluation at a cyclic vector, and selfadjointness forces real coefficients for the \(h_i\).
For singular \(B_m\), its image is zero or the unique invariant line of \(Q_{m+1}\), which pairs trivially with \(K_m\).
Together with (7) this gives \(G(v,Dv)=0\), so the orthogonality calculation kills the simple image of \(Ev\) and the refinement applies.

For \(p\le2\), doubling can therefore be necessary only in the indecomposable case with \(p=2\), where the doubled model is scalar.
Noncommuting actions exclude that model.
In an order-\(q\) model \(JM=tM\) by inclusion and codimension, and the last-coefficient form gives the positive shift test.
For either order \(n\), the analytic unitary germs of C1244 give the prescribed truncated action.
Each pivot of order \(j\) contributes \((n-j)_+/N=(1-j/n)_+/(N/n)\), with the same tuple throughout the limit for every test.
In the example of C1221 the powers of \(J\) give \((s^2),(s^4),0\), and the order-six scalar model works.
At order three, \(h_2^2=0\) forces its Hermitian linear coefficient to vanish, contradicting \(h_1h_2=s^5\ne0\).

### Evidence and limits

I checked the three input arguments at their stated uses and compared the coverage of [R1195](Yin_R_A1195_v1.md#finding), [R948](Yin_R_A0948_v1.md#finding) and [R1171](Yin_R_A1171_v1.md#finding).
Restoring the initial selectors and omitting the later decisions in memory reproduced the reviewed blobs of C1244 and C1221.
I checked the [projection calculus](../../claims/Yin_C_A0982_v1.md#dimension-calculus-on-all-modules), [tail hypothesis](../../claims/Yin_C_A1212_v1.md#a-necessary-inequality-for-logarithmic-limits) and [formal coordinates](../../claims/Yin_C_A1213_v1.md#a-formal-unitary-identification) at these interfaces.
I reused the source evidence for [rectangular ranks](../literature/JZLA20/Yin_U001.md#rank-and-closures) and the [bounded determinant calculation](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) without re-auditing the original papers.
I found no unresolved source issue in the inspected uses.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1245_v1.md#statement) | Both tests, higher-dimensional bounds and layer restrictions, necessity of doubling, noncommuting case and example. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1245_v1.md#argument) | Whole proof including scalar transfer, refinement, positivity, both parities, decompositions, propagation and analytic realization. |
| [Finding](#finding) | [C1244](../../claims/Yin_C_A1244_v1.md#decision-reviewed-positive-layer) | Product rank and projected equations, scalar images, saturation, pairing, orthogonality at both lengths, separation, shift test and analytic realization. |
| [Finding](#finding) | [C990](../../claims/Yin_C_A0990_v1.md#decision-reviewed-finite-weights) | Nonunit ideal and recovery of isomorphism by equal matrix ranks and total dimensions over the finitely generated algebra. |
| [Finding](#finding) | [C1221](../../claims/Yin_C_A1221_v1.md#decision-reviewed-three-layers) | Six-dimensional scalar example, exclusion of order three and analytic pivot normalization after (15). |
