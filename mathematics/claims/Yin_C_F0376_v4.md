---
author: Yin
---

# Complex three-channel alternating coefficient spaces at a prescribed determinant center

<a id="statement"></a>
## Three independent alternating directions

For \(v\in\mathbb C^3\) set \(B(v)=v_1(E_{23}-E_{32})+v_2(E_{31}-E_{13})+v_3(E_{12}-E_{21})\).
Let \(U,V\in GL_3(\mathbb C)\), and let \(z_*\in\mathbb C\) be prescribed.
Take independent real Wigner colors with the [fourth upper and second diagonal moment laws](Yin_C_F0376_v3.md#statement).
Consider a pencil \(L_N\) for which at the specified center
\[
 L_N-z_*I_{3N}=(U\otimes I_N)\Big(\sum_j B(v_j)\otimes W_{j,N}\Big)(V\otimes I_N).
\]
Assume the nonzero \(v_j\) can be divided into three nonempty groups \(I_1,I_2,I_3\) with \(v_j=a_j h_k\) for \(j\in I_k\), where \(a_j\) are real and \(h_1,h_2,h_3\) are complex-linearly independent.
In particular *any* three independent complex alternating \(3\)-by-\(3\) coefficients work with three independent real Wigner inputs.
Put \(\sigma_k=(\sum_{j\in I_k}a_j^2)^{1/2}\) and \(A=[\sigma_1h_1,\sigma_2h_2,\sigma_3h_3]\).
The ordinary \((3N)^{-1}\log|\det(L_N-z_*I)|\) converges in probability through all even sizes and almost surely along the dyadics, under every size coupling, to the free logarithm
\[
  \frac{\log 2-1}{2}+\frac13\log|\det U\,\det V\,\det A|.
\]
Its full-sequence almost-sure limsup equals the same value.
Its odd-dimensional values are all minus infinity.

There is also a singular alternative without any moment condition beyond the [original F0013 contract](../tasks/Yin_T_F0013_v1.md#contract).
If \(\dim_{\mathbb C}\operatorname{span}\{v_0,v_1,\ldots,v_g\}\le2\), the same pencil, also allowing a constant term \(B(v_0)\otimes I_N\) inside the two factors, has zero ordinary and free determinant at the prescribed center in every dimension.
Here the input colors can be arbitrary complex Hermitian matrices in the contract.
For arbitrary complex alternating triples without drift these two alternatives exhaust all coefficient ranks.

<a id="argument"></a>
## The bilinear congruence and the original laws

For \(x,y\in\mathbb C^3\), \(x^{\mathsf T}B(v)y\) is the alternating determinant with columns \(v,x,y\), with no conjugation on the vectors.
Consequently \(S^{\mathsf T}B(v)S=B((\det S)S^{-1}v)\) for every invertible complex \(S\).
Choose either square root \(d\) of the nonzero \(\det A\), and set \(S=dA^{-1}\).
Then \(\det S=d\), \((\det S)S^{-1}=A\), and \(|\det S|^2=|\det A|\).

For each nonempty group the actual matrix \(\widetilde W_k=\sigma_k^{-1}\sum_{j\in I_k}a_jW_j\) is again real symmetric Wigner.
Its raw upper entries have mean zero, variance one and a finite fourth moment, and its raw real diagonals have mean zero and finite second moment.
The three colors are independent within each size because the groups are disjoint; no independence across sizes enters this construction.
The corresponding free real linear combinations of independent standard semicirculars are independent in the free sense and standard semicircular, since their joint semicircular covariance matrix is the identity.
Thus the entire pencil is the constant left and right transform of \(\sum_{k=1}^3 B(e_k)\otimes\widetilde W_k\), with left multiplier \(US^{\mathsf T}\) and right multiplier \(SV\).
Multiplication of the canonical matrix by \(i\) leaves its determinant modulus and its absolute-value law unchanged.
At finite sizes the two determinant factors add the constant \(\log|\det U\,\det V\,\det A|/3\), with the same equality for an originally zero determinant in the extended logarithm.
In the tracial free matrix algebra, multiplicativity of the Fuglede--Kadison determinant gives the identical shift, because a constant channel matrix \(D\) has normalized logarithm \((\log|\det D|)/3\).
Apply the [canonical three-color theorem](Yin_C_F0376_v3.md#statement) with the actual grouped laws to obtain all the probability assertions.

<a id="deficient"></a>
## A common two-dimensional isotropic plane

When the span has dimension at most two, choose a complex two-plane \(F\) containing it, and put a basis for \(F\) in the first two columns of an invertible matrix \(S_0\).
For \(x,y\in F\) one has \(x^{\mathsf T}B(v_j)y=0\) for each \(j\), also for \(j=0\), by alternation on a two-plane.
Congruence by \(S_0\) therefore gives a zero \(2\)-by-\(2\) upper-left channel block, before inserting any numerical matrices or free variables.
The transformed finite pencil maps the two-coordinate input subspace into the one-coordinate output subspace, and hence has kernel dimension at least \(N\).
Invertible changes of coordinates preserve that nullity.

In the free algebra let \(p=\operatorname{diag}(1,1,0)\), \(q=1-p\), and \(T\) denote the transformed pencil.
The range support of \(Tp=qTp\) is dominated by \(q\).
By the polar decomposition its initial support has normalized trace at most \(1/3\) and lies in \(p\); the complementary projection inside \(p\) thus has trace at least \(1/3\) and is killed by \(T\).
Its free determinant vanishes, and multiplication by the fixed invertible channel matrices preserves zero determinant.
This argument uses bilinear alternation even when the coefficient matrices have no selfadjoint structure.

## Current assessment
[Selected decision](#decision-complex-triple-reviewed)

## Assessment history

### Decision complex-triple-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-01T19:20 |
| status | open |
| reason | Complex alternating congruence transfers the canonical ordinary determinant with its exact normalization, while a common isotropic plane forces both deficient-rank determinants to vanish. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Rank classification](#statement) | Any complex alternating coefficient triple, disjoint real scalar groups in the full-rank case, and the two-sided constant changes at a specified center. |
| argument | [Exact change of channel coordinates](#argument) | Complex bilinear congruence, grouped original laws, free covariance and both determinant normalizations. |
| support | [Deficient rank](#deficient) | Numerical nullity and positive free kernel trace with any number of coefficients and permitted drift in their plane. |
| dependency | [Canonical fourth-moment three-color limit](Yin_C_F0376_v3.md#statement) | Even convergence, dyadic almost-sure convergence, the parity obstruction and the free value. |

### Decision complex-triple-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-01T19:22 |
| status | proved |
| reason | Complex congruence gives the exact normalized logarithm for three independent alternating coefficient directions. A common two-plane forces the deficient alternative. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Complex alternating coefficient spaces](#statement) | Full-rank triples under real fourth-moment upper and second-moment diagonal laws, disjoint grouped colors, constant transformations and the deficient-rank alternative. |
| argument | [Bilinear congruence and original laws](#argument) | Exact shifts of the normalized ordinary and free determinant logarithms and the even and odd statements. |
| support | [Singular coefficient spaces](#deficient) | Positive-dimensional numerical and free kernels including any permitted drift in the common plane. |
| review | [Independent whole-proof review](../audits/reviews/Yin_R_F0382_v4.md#complex-alternating-whole-proof) | The complex transpose, real group coefficients, both determinant constants and the distinct input scopes. |
