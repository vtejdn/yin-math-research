---
author: Yin
---
# When the order of a logarithmic realization doubles

At a character of a free group, finite modules with two-dimensional layers admit a test without the complete reducibility assumption in [C1244](Yin_C_A1244_v1.md#a-complete-test).
For \(q\) equal layers there are just two models to test, matrices of size two at order \(q\) and scalars at order \(2q\).
In particular, if the operators on the module do not commute, only the first test is needed.

I obtained the result for Yin on 22 December 2026 UTC for the comparison of ranks and logarithmic precision in [A0008](../tasks/Yin_T_A0008_v2.md#contract).
The reason for the second model is that a scalar in the realizing net can force every layer to split into two successive parts of equal size.
This also gives a test at odd orders under a weaker condition on the endomorphism algebra, with no bound on layer size.

## Statement

Let \(A=\mathbb C F_d\) with free generators \(u_1,\ldots,u_d,\ d\ge1\) finite, \(u_i^*=u_i^{-1}\), augmentation ideal \(J\) and \(h_i=(u_i-u_i^{-1})/(2\mathrm i)\).
Take a nonzero finite-dimensional left module \(M\), let \(N=\dim M,\ E=\operatorname{End}_A M\), and assume
\[
                        J^q M=0,\qquad J^{q-1}M\ne0,\qquad q\ge2.
\]
Write \(W_j=J^jM/J^{j+1}M\), \(0\le j<q\).
Use \(r_M,\mathcal L,\mathcal C\) as in [C1244](Yin_C_A1244_v1.md#statement).
Thus \(r_M\) is ordinary matrix rank on \(M\) divided by \(N\).
The limits in \(\mathcal L\) use the observations \((1-L^{-1}\log^-s)_+\) integrated against the singular value laws of all matrices in varying unitary representations in finite tracial von Neumann algebras as \(L\rightarrow\infty\).
Use the summed trace on the input diagonal and value zero at \(s=0\).
The pointwise closed convex hull is \(\mathcal C\).

Say that \(M\) has a realization of order \(n\) if \(n\) divides \(N\) and in some coordinates on \((\mathbb C[t]/t^n)^{N/n}\) all \(h_i\) act as
\[
                H_i(t)=\sum_{j=1}^{n-1}t^j H_{ij},
                     \qquad H_{ij}=H_{ij}^*\in M_{N/n}(\mathbb C).    \tag{1}
\]
This can be tested using finite matrices, including a change of basis.
As in C1244, (1) gives a limit in \(\mathcal L\) by unitaries of size \(N/n\) tending to the identity for the full range of \(L\).

### Layers of dimension at most two

Suppose \(N=pq\) and \(\dim M/JM=p\), where \(p\in\{1,2\}\).
Then the following are equivalent.

* \(r_M\in\mathcal C\).
* \(M\) has a realization of order \(q\) or \(2q\).
* \(r_M\in\mathcal L\).

If \(2q\) is needed, \(p=2\), the realization is scalar and \(M\) is indecomposable.
The second case occurs for \(h_1=s^2,\ h_2=s^3\) on \(\mathbb C[s]/s^6\) in [C1221](Yin_C_A1221_v1.md#dimensions-without-definiteness).
For \(p=2\) and noncommuting actions the criterion therefore reduces to the shift and positivity test of C1244, even without complete reducibility.

### Higher dimensions

Suppose \(M\) is indecomposable, and write \(D\) for the ideal of nonunits of \(E\).
If \(r_M\in\mathcal C\) and \(D M\subset JM\), all the \(W_j\) have dimension \(N/q\) and \(M\) has a realization of order \(q\).
In general if \(r_M\in\mathcal C\), then
\[
                      q\dim\big(M/(DM+JM)\big)\le N .
\]
Moreover once \(D W_j=0\), the dimensions \(\dim W_i\) are nonincreasing from \(i=j\) on.

Now let \(q\) be odd and \(N=pq,\ \dim M/JM=p\), with no restriction on \(p\).
Assume
\[
                         D M\not\subset JM,\qquad D^2 M\subset JM.    \tag{2}
\]
Then \(r_M\in\mathcal C\) if and only if \(M\) has a realization of order \(2q\).
In particular \(p\) must then be even, and each \(D W_j\) must equal the common kernel of \(D\) on \(W_j\), of dimension \(p/2\).

## Argument

### Transferring a scalar between subquotients

Use the [product ring and dimension convention of C1244](Yin_C_A1244_v1.md#passing-to-an-algebra-with-a-variable-scalar), always assuming \(r_M\in\mathcal C\) for the necessary conditions.
Thus \(z^a\) stands for the family \(e^{-aL/q}\), with \(z^q=0\) in the ring.
On its variable module \(V\) we have in dimension
\[
                 d(z^a V)=1-a/q,\qquad \ker z^a=z^{q-a}V
                                     \qquad(0\le a\le q).             \tag{3}
\]
The word rows from [C1244, (8)](Yin_C_A1244_v1.md#the-extremal-dimensions-force-translations) give subgroups \(U_j\) representing \(J^jM\), with \(U_0=V,\ U_{j+1}\subset zU_j\).
All \(E\)-invariant subspaces of finite powers of \(M\) have positive primitive formulas over \(A\), that is, systems of homogeneous equations with witnesses.
Their dimensions on the product ring are the ordinary dimensions on \(M\) divided by \(N\).

In particular, if two subquotients of such subspaces are isomorphic as \(E\)-modules, then the scalar images on them have equal dimensions for each \(z^a\).
Indeed the inverse image of the graph of the isomorphism in the two numerator spaces is \(E\)-invariant.
Its projections are onto both quotients and one-to-one there, all in dimension, by the dimension of each projection and its kernel.
The graph is preserved by the central scalar, and dimension additivity gives the assertion.
To spell this out, restricting the relation to the scalar image on either side projects onto that image in dimension on the same side.
The image obtained by applying the scalar simultaneously to both coordinates already projects onto both scalar images in dimension, with zero kernel on either projection.
This proves their equality of dimensions.
Direct sums in dimension likewise give sums for the scalar images.

For an indecomposable \(M\) the nonunits form a nilpotent ideal \(D\) with \(E/D=\mathbb C\).
Indeed [C990](Yin_C_A0990_v1.md#a-finite-pair-of-formulas) gives the ideal and a finite-dimensional division algebra, necessarily scalar by existence of eigenvalues over \(\mathbb C\).
The ideal annihilates each simple \(E\)-module since a maximal left ideal contains no unit and must therefore equal \(D\).
A composition series of the regular module now gives nilpotence.

Every simple \(E\)-subquotient is thus isomorphic to a simple submodule of \(J^{q-1}M\).
The latter is killed in dimension by \(z\) since \(U_{q-1}\subset z^{q-1}V\).
As \(M/(DM+JM)\) is a sum of simple modules, the corresponding quotient of \(V\) is killed by \(z\), giving the asserted bound by (3).
If \(DM\subset JM\), we have \(zV=U_1\) in dimension.
This gives the equal layers of [C1244, (2)](Yin_C_A1244_v1.md#necessary-conditions-on-layers-and-on-their-subspaces), and the \(W_j\) are all killed by \(D\) by commutation, so C1244 gives (1) at \(n=q\).

If just \(D W_j=0\), then also \(D W_i=0\) for \(i\ge j\), since \(W_{i+1}\) is an \(E\)-linear quotient of a sum of copies of \(W_i\).
The scalar \(z\) kills all the corresponding quotients in dimension.
It follows that \(U_{i+1}=zU_i\) in dimension for \(i\ge j\), so multiplication by \(z\) maps each layer from there onto the next in dimension.
This proves the assertion on layer sizes.

### What forces a second subdivision

For now assume indecomposability, \(N=pq,\ \dim M/JM=p\) and (2), allowing both parities.
By C1244, \(U_j=z^j V\) in dimension and all layers have dimension \(p\) on \(M\).
Fix a nonsingular invariant Hermitian form \(G\) from that result and write \(\#\) for the corresponding adjoint.
We have
\[
             (J^jM)^\perp=J^{q-j}M,\qquad
             I=\{R\in E: RM\subset JM\}=\ker(E\rightarrow\operatorname{End} W_j).
                                                                         \tag{4}
\]
The two ideals \(D\) and \(I\) are stable under \(\#\), and \(D^2\subset I\subset D\).
Write
\[
              K_j=D W_j,\qquad S_j=\{w\in W_j:Dw=0\}.
\]
Thus \(0\ne K_j\subset S_j\), and \(S_j\) is the annihilator of \(K_{q-1-j}\) under the perfect pairing of the two layers from \(G\).

We first show that if \(z^{1/2}\) kills **one** simple \(E\)-subquotient in dimension, then (1) holds at \(n=2q\).
By the graph argument it kills every such subquotient, and hence both \(S_j\) and \(W_j/K_j\) in dimension.
But on \(U_j/U_{j+1}\) its kernel and image are both \(z^{j+1/2}V/z^{j+1}V\) in dimension by (3).
The image lies in the space representing \(K_j\), and the kernel contains the space representing \(S_j\).
This gives
\[
                          S_j=K_j,\qquad \dim K_j=p/2 .
\]
On \(M\) form the \(A\)-submodules
\[
     F_{2j}=J^j M,\qquad F_{2j+1}=D J^j M+J^{j+1}M,\qquad F_{2q}=0
                       \quad (0\le j<q).
\]
They are \(E\)-invariant.
They correspond to \(z^{i/2}V\) for \(F_i\) in dimension and satisfy
\[
        F_i^\perp=F_{2q-i},\qquad D F_i\subset F_{i+1}\quad(i<2q).   \tag{5}
\]
Use the pairing for the odd indices and \(D^2\subset I\) for the inclusion.

As in the isomorphism argument of C1244, \(F_1\simeq M/F_{2q-1}\) over \(A\).
Indeed the matrix ranks on the two subquotients agree since multiplication by \(z^{1/2}\) induces an isomorphism in dimension commuting with all the matrices, by (3).
The dimensions agree, so [C990](Yin_C_A0990_v1.md#a-weight-exposed-by-finitely-many-matrices) applies.
The resulting endomorphism \(T\) has image \(F_1\) and kernel \(F_{2q-1}\).
It belongs to \(D\) by noninvertibility.
As \(T^\#\) has the same image and kernel by (5), some selfadjoint phase combination \(T_0\) has those properties too.
It carries \(F_i\) onto \(F_{i+1}\) for each \(i<2q\), since it belongs to \(D\) and drops dimension by exactly \(p/2\) there.

We need positivity on the layer \(F_{q-1}/F_q\).
Consider \(G(v,Rw)\) on that layer with \(R\in D,\ R^\#=R\), well defined by (5).
If this real linear space of forms has no positive definite member, [the separation in C1244](Yin_C_A1244_v1.md#obtaining-positivity-on-one-layer) gives a tuple \(v\in F_{q-1}^l\) with nonzero class modulo \(F_q^l\) and \(G(v,Rv)=0\) for every \(R\in D\).
Use the sum form for tuples.
For \(P=Ev\) this gives
\[
                          P\cap F_q^l=Dv\subset P^\perp,             \tag{6}
\]
since every endomorphism is scalar modulo \(D\).

We record the exact part of the [orthogonality argument of C1244](Yin_C_A1244_v1.md#an-obstruction-from-orthogonality) used here.
For a flag represented in dimension by \(y^j V\), where \(y=e^{-L/n}\), write \(m=\lfloor(n-1)/2\rfloor,\ b=n-1-2m\).
If \(P\) is \(E\)-invariant in a power of step \(m\) and its intersection with the power of step \(m+b\) is orthogonal to \(P\), then \(y^{1/2}\) kills its image on layer \(m\) in dimension.
Indeed \(y^bP\) lies in the adjoint formula in dimension.
The bounded image matrix \(Y\) from that argument satisfies \(r(y^b Y^*Y)=0\), hence \(r(y^{(n+b)/2}Y)=0\).
Thus \(P\) lies in the power of \(y^{m+1/2}V\) in dimension.
Only the representation of the indicated steps as scalar images and the adjoint formula are used.

Apply this to (6) at \(n=2q,\ y=z^{1/2}\).
The nonzero image of \(P\) on layer \(q-1\) is killed by \(y^{1/2}\) in dimension.
It splits there over \(E\) since \(D\) kills the whole layer.
This is impossible, by equality in dimension of the kernel and image of \(y^{1/2}\) on that layer and on its direct summands as in C1244.
This proves positivity for some selfadjoint \(R\in D\).
Perturbing by a small real multiple of \(T_0\), keep positivity and arrange the same image and kernel as \(T_0\) by the nonzero leading determinant on \(M/F_{2q-1}\rightarrow F_1\).
The resulting shift carries every step onto the next.

Finally, using this shift for \(t\), a lifted basis of \(M/F_1\) gives a free basis over \(\mathbb C[t]/t^{2q}\).
The [coefficient calculation of C1244](Yin_C_A1244_v1.md#realizing-the-positive-form) makes \(G\) the last coefficient of \(x^*y\) by a polynomial change of basis, since \(G(v,tw)\) is positive definite on \(F_{q-1}/F_q\).
The \(h_i\) act by Hermitian polynomials with zero constant terms because \(JM\subset F_1\).
This proves (1).

If \(q\) is odd, set \(m=(q-1)/2\) and take the preimage \(P\) of \(K_m\) in \(J^mM\).
It is orthogonal to itself by \(K_m\subset S_m\) and (4).
The same orthogonality argument at \(n=q,\ y=z\) kills the nonzero \(K_m\) by \(z^{1/2}\) in dimension.
This supplies the simple subquotient and proves the assertion at odd order.

### Two-dimensional layers at even order

It remains to justify the first test.
For \(p=1\) every layer under consideration is simple by C1244, which gives order \(q\).
For \(p=2\), if \(M\) decomposes into nonzero summands, each summand has top dimension one since \(J^q M=0\).
Each has nonzero \((q-1)\)-st power of \(J\), by the common annihilator identity (4) for \(J\) and existence of a nonzero vector killed by \(J\) in each summand.
Thus there are two summands, each with a one-dimensional layer at each index.
Any map of summands nonzero on the top is onto, since its image plus \(J\) times the target is the target and \(J^q=0\) there.
It is an isomorphism by dimension.
Consequently \(E\) acts on the top by the diagonal algebra or by the full matrix algebra, according as the two summands are nonisomorphic or isomorphic.
By (4) the image algebra is the same on the middle layer.
It acts completely reducibly there, so C1244 gives order \(q\).

Let \(M\) be indecomposable with \(p=2\).
If \(DM\subset JM\) we have the first model already.
Otherwise the action of \(D\) on \(W_0\) is nonzero and nilpotent, so in a basis adapted to the subspace \(D W_0\) it consists of all strictly upper triangular matrices.
This proves (2), and we are done at odd \(q\).

Suppose therefore \(q=2k\), and set \(m=k-1\).
There is a \(G\)-selfadjoint \(Q\in D\) nonzero modulo \(I\) by using the two Hermitian parts.
We have
\[
                  D=\mathbb C Q+I,\qquad
                  Q_j:=Q|_{W_j},\qquad \operatorname{im}Q_j=\ker Q_j=K_j,
\]
where the notation for \(Q_j\) means the induced action.
All these images are lines by (4).
Choose \(x\in J^mM\) for which \(v=Qx\) has nonzero class on \(W_m\).

If \(G(v,Rv)\ne0\) for any \(R\in I\), there is a realization of order \(q\).
Indeed take a selfadjoint part and sign so that the value is positive.
The form \(G(w,Rw)\) on \(W_m\) is positive on the line \(K_m\).
The form for \(QRQ\in I\) is positive semidefinite with kernel exactly \(K_m\), since it evaluates the preceding form at \(Q_m w\).
Adding a large positive multiple gives a positive definite form by the two-by-two determinant test.
Now [C1244, (6)](Yin_C_A1244_v1.md#a-complete-test) supplies the realization.
For the rest assume
\[
                              G(v,Iv)=0 .                          \tag{7}
\]

The operator \(Q^2\in I\) induces maps \(B_j:W_j\rightarrow W_{j+1}\) for \(j<q-1\).
If \(B_m\) is invertible then all these maps are invertible.
In fact for the arrows \(A_{i,j}:W_j\rightarrow W_{j+1}\) of \(u_i-1\), one has
\[
                       B_{j+1} A_{i,j}=A_{i,j+1} B_j
                          \quad(0\le j<q-2).
\]
The images of the arrows at each step span the next layer.
Their common kernel is zero since \(Jw\subset J^{j+2}M\) for \(w\in J^j M\) implies \(J^{q-1-j}w=0\), hence \(w\in J^{j+1}M\) by (4).
The equations propagate surjectivity forward and injectivity backward.
In particular \(Q^2 M=JM\) by surjectivity of \(B_0\) and iteration with \(J\).
As \(Q_0\) has rank one, \(QM\) then has codimension one.
Thus \(Q\) is a single nilpotent block of size \(2q\).
It is selfadjoint for \(G\), so use \(t=Q\) and a cyclic vector to get a free module of rank one over \(\mathbb C[t]/t^{2q}\).
The \(h_i\) commute with \(Q\), hence are polynomials in \(Q\), with real coefficients by selfadjointness and zero constant terms by nilpotence.
This gives (1) at \(n=2q\).

Finally suppose \(B_m\) is singular.
It intertwines \(Q_m,Q_{m+1}\), since \(Q^2\) commutes with \(Q\).
Thus its image lies in \(K_{m+1}\), as any invariant line of the nonzero nilpotent \(Q_{m+1}\) is its kernel.
Hence
\[
                          G(v,Qv)=G(Qx,Q^2x)=0
\]
by the pairing of \(K_m\) with \(S_{m+1}=K_{m+1}\) and (4).
Combining this with (7) gives \(G(v,Dv)=0\).
For \(P=Ev\) we have
\[
                        P\cap J^{m+1}M=Dv\subset P^\perp .
\]
The orthogonality argument at \(n=q,\ y=z\) therefore kills the simple image of \(P\) on \(W_m\) by \(z^{1/2}\) in dimension.
This is the remaining case of the second subdivision, completing the proof.

## Current assessment

[Selected decision](#decision-reviewed-doubled-order)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T06:27 |
| status | open |
| reason | Simple subquotients transfer the scalar test to every layer. The proposed second subdivision and both classifications await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both tests, all bounds, indecomposability when doubling is needed, and the example. |
| argument | [Argument](#argument) | Transfer of scalar images, second subdivision, positivity, propagation and the two-dimensional case. |
| dependency | [C1244](Yin_C_A1244_v1.md#decision-reviewed-positive-layer) | Ring and scalar dimension formulas, saturation, adjoint, orthogonality and separation arguments, shift and analytic realization. |
| dependency | [C990](Yin_C_A0990_v1.md#decision-reviewed-finite-weights) | Nonunits for indecomposables, and isomorphism of equal-dimensional modules with the same ranks. |
| dependency | [C1221](Yin_C_A1221_v1.md#decision-reviewed-three-layers) | The six-dimensional scalar example at three layers. |

### Decision reviewed-doubled-order

| Field | Value |
| --- | --- |
| date | 2026-12-22T06:37 |
| status | proved |
| reason | The scalar images transfer to all simple subquotients of an indecomposable module. The second subdivision gives a positive realization and the two-dimensional argument covers both parities. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both tests, all bounds, indecomposability when doubling is needed, and the example. |
| argument | [Argument](#argument) | Transfer of scalar images, second subdivision, positivity, propagation and the two-dimensional case. |
| dependency | [C1244](Yin_C_A1244_v1.md#decision-reviewed-positive-layer) | Ring and scalar dimension formulas, saturation, adjoint, orthogonality and separation arguments, shift and analytic realization. |
| dependency | [C990](Yin_C_A0990_v1.md#decision-reviewed-finite-weights) | Nonunits for indecomposables, and isomorphism of equal-dimensional modules with the same ranks. |
| dependency | [C1221](Yin_C_A1221_v1.md#decision-reviewed-three-layers) | The six-dimensional scalar example at three layers. |
| review | [R1196](../audits/reviews/Yin_R_A1196_v1.md#finding) | Both classifications, including the indecomposability and logarithmic membership assumptions of the higher-dimensional assertions, and all their inputs. |
