---
author: Yin
---

# An exact tensor kernel formula for arbitrary affiliated operators

For two finite matrices the kernel of their difference on a tensor product counts the overlaps of the Jordan blocks at common eigenvalues.
The same inner product of successive nullity increments computes the whole dimension for arbitrary affiliated operators, with no hypothesis of normality or logarithmic integrability.
The proof of vanishing outside the generalized eigenmodules uses a free unitary.

[C453, (1)](Yin_C_A0453_v1.md#statement) already proves the tensor formula with central weights.
The separate result to compare here is the sharp criterion for a direct sum of consecutive images, including its realization inside the original factor.

## Statement

### Two independent tensor factors

Let \(M,N\) be von Neumann algebras with faithful normal tracial states.
Let \(T\in M_a(L^0(M))\), \(S\in M_b(L^0(N))\) be square matrices.
Use summed matrix traces and the product trace on \(M\bar\otimes N\).
Take tensor embeddings with the corresponding matrix amplifications.
For \(\lambda\in\mathbb C\), \(j\ge1\), put
\[
  k_j(T,\lambda)=\dim\ker(T-\lambda I)^j,\quad
  k_0(T,\lambda)=0,\qquad
  c_j(T,\lambda)=k_j(T,\lambda)-k_{j-1}(T,\lambda).                \tag{1}
\]
The kernels here and below are on affiliated columns, with dimensions of their projections.
Then \(c_j\) is nonnegative, decreasing in \(j\) for each \(\lambda\), and
\[
               \sum_{\lambda\in\mathbb C}\sum_{j\ge1}c_j(T,\lambda)
                                                           \le a .
\]
In particular only countably many scalar parameters contribute.
We have
\[
 \boxed{\quad
   \dim\ker(T\otimes I_b-I_a\otimes S)
      =\sum_{\lambda\in\mathbb C}\sum_{j\ge1}
                               c_j(T,\lambda)c_j(S,\lambda).
       \quad}                                                       \tag{2}
\]
The result uses two independent tracial copies even when \(S=T\).
On a corner the same calculation uses the trace of that corner as the starting dimension, without renormalizing.

### An auxiliary decomposition by successive powers

Let \(T\) act on the range of a projection \(p\) of positive dimension in any finite tracial matrix algebra.
For a fixed \(l\ge1\) suppose
\[
                 \dim\ker(T-\lambda p)\le\dim p/l
                                       \quad(\lambda\in\mathbb C),    \tag{3}
\]
where the kernel is on that range.
In a trace-preserving extension of the normalized corner there is a projection \(q'\) of dimension \(\dim p/l\) with
\[
                     pU'=\bigoplus_{j=0}^{l-1}T^j q' U'             \tag{4}
\]
in the extended affiliated corner \(U'\).
Every map \(T^j\) in (4) is injective on the initial summand \(q'U'\).
The summands need not be orthogonal.
Conversely (4) with these properties implies (3).
If the corner is a \(\mathrm{II}_1\) factor, such a projection exists inside that corner for every \(l\) satisfying (3).

## Argument

### Subspace conventions and tensoring

We use [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns) for inverse maps between supports.
Thus all equalities of sums, images and kernels are module equalities, with no closed range assertion on Hilbert space.
Each matrix variable may be treated in its amplified tracial algebra with normalized trace, multiplying dimensions by the original width to return to the statement.
In a corner the normalization factor is the trace of the corner.
For the tensor product of corners the two factors multiply.
Indeed a normal trace-preserving inclusion carries affiliated operators by spectral calculus and polar decomposition, preserving the operations, kernels and images, also by truncation and [continuity in measure](../audits/literature/FK86/Yin_U001.md#measure-topology-interface).
In independent factors the images commute, by truncation.
The tensor product of two support projections has dimension the product of the dimensions.
Thus every finite direct sum described by mutually inverse affiliated matrices on projection summands persists on the tensor product, with tensor-product dimensions.
We use this also for the inclusions induced by a tracial extension of the first factor.

### Exact successive powers

Normalize the corner to have unit \(I\) of trace one.
Use a projection \(q\) of trace \(1/l\), adjoining a tensor factor \(M_l(\mathbb C)\) first if needed.
In a \(\mathrm{II}_1\) factor such a projection exists internally.
For example choose a maximal subprojection of trace at most \(1/l\) by monotone joins.
Any shortfall is impossible since a nonzero remaining projection contains an arbitrarily small nonzero subprojection by splitting repeatedly.

Write \(C=[I\ T\ \cdots\ T^{l-1}]\) and take a unitary \(u\) free from the coefficient algebra with Haar law.
Use [C976](Yin_C_A0976_v1.md#a-pencil-with-coefficients-on-the-left) on the pencil
\[
                  \begin{pmatrix} C (I_l\otimes u)\\
                                    I_l\otimes(I-q) \end{pmatrix}.    \tag{5}
\]
For a scalar subspace \(V\subseteq\mathbb C^l\) of dimension \(r\), the two coefficient images lie in different output blocks.
The trial rank is therefore
\[
                       l-r/l+\operatorname{rk}(C e_V).
\]
For \(r>0\) the subspace contains a nonzero coefficient vector of a polynomial of degree at most \(l-r\), by imposing zero in the last \(r-1\) coordinates.
Call that polynomial \(P\).
The range of \(P(T)\) is contained in the range of \(C e_V\).
Factoring \(P\) over the complex numbers gives
\[
           \dim\ker P(T)\le\sum_{\lambda:\,P(\lambda)=0}
                         \operatorname{ord}_\lambda(P)\dim\ker(T-\lambda I)
                                    \le(l-r)/l .
\]
The first bound uses \(\dim\ker(AB)\le\dim\ker A+\dim\ker B\) by mapping the kernel with \(B\).
Thus the trial rank is at least \(l\), also for \(r=0\).
The pencil is injective.
Equivalently the first row is injective on the direct sum of \(l\) copies of the range of \(q\), of total dimension one.
It maps onto the whole affiliated module by dimension and faithfulness.
Taking \(q'=u q u^*\) gives (4).
In a factor [the internal case of C976](Yin_C_A0976_v1.md#decision-reviewed-free-factor-rank) gives the same rank for a choice of \(u\) inside the original corner using the finite list \(q,T\).
Conversely in (4) the map \(T-\lambda I\) is injective on the sum through \(j=l-2\), by looking at the last nonzero coordinate and its shifted image.
The complementary dimension gives (3).

### The case with no scalar eigenmodule

When every scalar kernel is zero take \(l\) arbitrarily large.
In the extension given by (4), transport the first variable using the isomorphism
\[
               (x_0,\ldots,x_{l-1})\longmapsto
                       \sum_{j=0}^{l-1}T^j x_j,\qquad x_j\in q'U'.
\]
It becomes a shift between consecutive copies, with only the last column unrestricted.
The independent second variable on the tensor product remains the same on every coordinate since it commutes with the maps and their inverses.
On the kernel in (2) projection onto the last coordinate is injective.
Indeed, when that coordinate is zero the last row gives \(x_{l-2}=0\), and descending gives every earlier coordinate zero.
Hence the original kernel dimension is at most \((\dim p)b/l\), in the original trace for the first corner \(p\).
Let \(l\to\infty\).

### Generalized eigenmodules and the quotient

For each \(\lambda\), let \(K_j(\lambda)=\ker(T-\lambda I)^j\).
Application of \(T-\lambda I\) induces an injection of \(K_{j+1}/K_j\) into \(K_j/K_{j-1}\), proving monotonicity of the increments.
All dimensions of quotients can be read by taking the orthogonal remainder in the ambient module.
For finitely many distinct \(\lambda\) their specified finite-level kernels form a direct sum.
Indeed scalar polynomials giving the residues one at one power of a linear factor and zero at all the others exist by the Euclidean algorithm.
Evaluation at \(T\) selects each of the summands from the sum.
Counting dimensions gives the bound in (1), including countability.

Let \(P\) be the join of all those kernels.
Take an increasing sequence \(P_i\) of finite sums of finite-level kernels with join \(P\), using countability.
The differences \(P-P_i\) have rank tending to zero.
Thus \(P\) is \(T\)-invariant by passage to the rank limit of \((I-P_i)T P_i=0\).
For any fixed \(\lambda\), the preimage of \(P_i\) under \(T-\lambda I\) lies in \(P\).
Indeed applying the polynomial annihilating the finite sum, times \(t-\lambda\), annihilates this preimage.
Its kernel is the sum of the corresponding generalized kernels by the same polynomial residues.
On the preimage of \(P\), the map \((T-\lambda I)\) followed by projection off \(P_i\) has rank at most \(\dim(P-P_i)\).
Its kernel there lies in \(P\).
Consequently the preimage of \(P\) is contained in \(P\), and equals \(P\) by invariance.
This proves that the compression to \(I-P\), representing the quotient action, has no scalar eigenmodule.

In the tensor equation project to the quotient of the first factor.
Its equation has zero kernel by the previous case, so every solution lies in the range of \(P\otimes I_b\).
The dimension of the kernel on this range is the limit of the dimensions on \(P_i\otimes I_b\), since the missed dimension is at most \(b\dim(P-P_i)\).
The latter equations split over the finite direct sums, since each summand is invariant.
This argument needs no bounded similarity to an infinite direct sum of Jordan blocks.

### A finite nilpotent calculation

For one \(\lambda\) restrict \(N_0=T-\lambda I\) to \(K_d(\lambda)\) and write \(K_j=K_j(\lambda)\) for \(0\le j\le d\), with \(K_{d+1}=K_d\) in this calculation.
For each \(1\le j\le d\) choose a complement \(H_j\) of \(K_{j-1}+N_0 K_{j+1}\) in \(K_j\).
This is possible since the indicated sum is an image of a matrix on affiliated columns.
Put \(c_{d+1}=0\) for the calculation and \(c_j=\dim K_j-\dim K_{j-1}\) for \(j\le d\).
By the injection of successive quotients \(\dim H_j=c_j-c_{j+1}\).
On \(K_i/K_{i-1}\) the images of
\[
                            N_0^{j-i} H_j,\quad i\le j\le d
\]
form a direct sum of full dimension, with each map from \(H_j\) injective in this quotient.
This follows downwards from \(i=d\), since the induced injection from the next quotient contributes all but the chosen complement.
Hence the indicated spaces over all layers together decompose \(K_d\) into chains of lengths \(j\) on the \(H_j\), via an affiliated isomorphism.
Each chain acts by the shift on the copies with last image zero.

The kernel on a chain tensored with the second factor has dimension
\((c_j-c_{j+1}) k_j(S,\lambda)\).
Indeed the equation for \(N_0\otimes I-I\otimes(S-\lambda I)\) determines every coordinate from the last by successive applications of \(S-\lambda I\), and the last coordinate is restricted precisely to the kernel of its \(j\)-th power in the second factor.
Summation by parts gives
\[
                  \sum_{j=1}^d(c_j-c_{j+1})k_j(S,\lambda)
                        =\sum_{j=1}^d c_j(T,\lambda)c_j(S,\lambda).
\]
Pass to the increasing finite sums just established.
All terms are nonnegative and their sum is finite, proving (2).

## Current assessment

[Selected decision](#decision-reviewed-tensor-eigenmodules)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T17:12 |
| status | open |
| reason | Compute the joint kernel of two independent tensor variables exactly by their pointwise generalized eigenmodule dimensions and test the absence of residual contributions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All finite tracial algebras, arbitrary affiliated square matrices, tensor nullity identity, and the sharp condition for a direct sum of consecutive images of a projection, including the internal factor conclusion. |
| argument | [Argument](#argument) | Free placement via the pencil minimum, vanishing on a quotient with no scalar eigenmodules, finite sums and interpolation, and the exact nilpotent layer computation. |
| dependency | [C976](Yin_C_A0976_v1.md#decision-reviewed-free-factor-rank) | Free Haar rank formula for affiliated coefficients and its internal factor version on the two-row pencil. |
| dependency | [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Isomorphisms on supports, dimensions and finite sums. |
| dependency | [FK86](../audits/literature/FK86/Yin_U001.md#measure-topology-interface) | Affiliated operations and preservation by truncation in the finite tracial setting. |
| support | [C488](Yin_C_A0488_v1.md#other-matrices-fields-and-eigenvalues) | Interpolation for the sum of actual eigenmodules, extended here to arbitrary finite powers of their linear factors. |

### Decision reviewed-tensor-eigenmodules

| Field | Value |
| --- | --- |
| date | 2026-12-20T17:16 |
| status | proved |
| reason | The pencil bound places a subspace with independent successive images, forcing zero tensor kernel on the quotient without eigenmodules. Primary submodules exhaust the remaining contribution, and finite nilpotent filtrations give the sum of products including every layer. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All finite tracial algebras, arbitrary affiliated square matrices, tensor nullity identity, and the sharp condition for a direct sum of consecutive images of a projection, including the internal factor conclusion. |
| argument | [Argument](#argument) | Free placement via the pencil minimum, vanishing on a quotient with no scalar eigenmodules, finite sums and interpolation, and the exact nilpotent layer computation. |
| dependency | [C976](Yin_C_A0976_v1.md#decision-reviewed-free-factor-rank) | Free Haar rank formula for affiliated coefficients and its internal factor version on the two-row pencil. |
| dependency | [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Isomorphisms on supports, dimensions and finite sums. |
| dependency | [FK86](../audits/literature/FK86/Yin_U001.md#measure-topology-interface) | Affiliated operations and preservation by truncation in the finite tracial setting. |
| support | [C488](Yin_C_A0488_v1.md#other-matrices-fields-and-eigenvalues) | Interpolation for the sum of actual eigenmodules, extended here to arbitrary finite powers of their linear factors. |
| review | [R950](../audits/reviews/Yin_R_A0950_v1.md#finding) | Arbitrary affiliated operators, corner normalization, the two placement conclusions, the quotient and the full tensor formula. |
