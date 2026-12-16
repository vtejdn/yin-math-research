---
author: Yin
---

# Ranks of cocycles on powers of a central element

In the [coset test for A0006](Yin_C_A0798_v1.md#statement) one needs a target with unbounded displacement in binary matrix rank and marked inputs with bounded displacements.
A strategic investigation for Yin on 16 December 2026 UTC used the modular compression in [C765](Yin_C_A0765_v1.md#one-determinant-level-with-the-compression) to rule out the central powers of that group.
The investigation also suggested using a tensor over a Laurent polynomial ring.
Here a finite calculation over a rational function field gives a bound with no compression assumption.
The only condition needed on the central element is that its image in the abelianization have finite order.
We include the shorter linear estimate available with a compression.

## Statement

Let \(H\) have a finite nonempty generating set \(S\), let \(z\in Z(H)\), and use any field \(k\).
Let \(A_g,B_g\) be linear representations on vector spaces \(V,W\) over \(k\) of arbitrary dimension.
Consider a cocycle of finite-rank maps
\[
       c(gh)=c(g)+B_g c(h)A_g^{-1},\qquad c(g):V\longrightarrow W .
                                                                    \tag{1}
\]
Use ordinary algebraic rank.
The following are equivalent.

1. The image of \(z\) in \(H_{\rm ab}\) has finite order.
2. For each positive integer \(b\), there is a bound depending only on \(H,S,z,b\) for
   \[
                  \sup_{j\in\mathbb Z}\operatorname{rank}c(z^j)
         \quad\text{if}\quad \max_{s\in S}\operatorname{rank}c(s)\le b.
   \]
   This bound works over all fields and in all dimensions.
3. The same assertion holds for finite-dimensional binary matrices only.

For an explicit bound choose
\[
        z^l=\prod_{i=1}^s [g_i,h_i],\qquad l\ge1,\quad
                      [g,h]=ghg^{-1}h^{-1}.                         \tag{2}
\]
Let \(\Gamma\) consist of the identity, \(z\), the \(g_i,h_i\), and their inverses.
Set
\[
    a=\max\{1,b\max_{g\in\Gamma}|g|_S\},\quad
    L=\max(l,4s),\quad N=1+aL,\quad M=a|\Gamma|^{N+1}.
\]
Then one may take
\[
                            2M+aM^2 .                              \tag{3}
\]
In fact (2), centrality relative to \(\Gamma\), and the bound \(a\) on \(\Gamma\) suffice.
Thus the bound also works on every image with the same marked data.

If over \(kH\) there is a factorization
\[
          (1-z)I_n=UV',\qquad U\text{ of size }n\times m,\quad m<n,
\]
there is the separate estimate
\[
 (n-m)\operatorname{rank}c(z^j)
       \le nb|z|_S+2mb\sum_{g\in\operatorname{supp}V'} |g|_S          \tag{4}
\]
for every \(j\).
The support is the union over entries.
Here scalar extension to the field of the factorization is allowed when it contains the original field of (1).

## Argument

### Passing a bounded list of relations to one indeterminate

Write \(Y=V^*\) for the algebraic dual with action \(C_g f=f\circ A_g^{-1}\).
Finite-rank maps identify with \(W\otimes_k Y\).
For example, choosing a basis for the image gives a decomposition into that many simple tensors, and contraction on the second factor gives exactly that image.
Write
\[
       x=c(z),\qquad Z=B_z,\qquad D=C_z^{-1},\qquad
                           T=Z\otimes C_z.
\]
Word length bounds ranks by subadditivity of (1), since inverses have the same rank.
In particular \(c(g)\) has rank at most \(a\) for \(g\in\Gamma\).
Centrality gives
\[
             (B_g\otimes C_g)x=x+(T-I)c(g).                        \tag{5}
\]

Take \(W_0\subset W,\ Y_0\subset Y\) spanned by the first and second factors, respectively, of decompositions of all \(c(g)\), \(g\in\Gamma\), using at most \(a\) terms per decomposition.
For \(r\ge1\) put \(W_r=\sum_{g\in\Gamma}B_gW_{r-1}\) and \(Y_r=\sum_{g\in\Gamma}C_gY_{r-1}\).
These spaces increase and each has dimension at most \(a|\Gamma|^{r+1}\).
Over \(F=k(t)\) form
\[
 \begin{split}
    E_r&=(F\otimes_k W_r)/\operatorname{span}_F\{t u-Zu:u\in W_{r-1}\},\\
    J_r&=(F\otimes_k Y_r)/\operatorname{span}_F\{t v-Dv:v\in Y_{r-1}\}.
 \end{split}                                                       \tag{6}
\]
Write \(x_r\) for the image of \(x\) in \(E_r\otimes_F J_r\).
For \(g\in\Gamma\) the maps \(B_g,C_g\) induce maps from stage \(r\) to \(r+1\) because they commute with \(Z,D\), respectively.
In particular the identity gives transition maps, which need not be injective.
For \(r\ge1\) each pair of induced maps carries \(x_r\) to \(x_{r+1}\) by (5).
Indeed on \(W_0\otimes Y_0\) the factors \(Z,C_z\) act in stage \(r+1\) as \(t,t^{-1}\) when applied before passage to that stage.
For the second use \(C_zY_0\subseteq Y_1\) and \(D C_z=I\).

Let \(d_r\) be the tensor rank of \(x_r\), equivalently the dimension of its first-factor support \(P_r\subset E_r\), the image of contraction by \(J_r^*\).
These ranks are nonincreasing and at most \(a\).
If \(d_N>0\), among the \(aL\) successive steps beginning at stage 1 there are \(L\) consecutive steps of constant positive rank.
Indeed divide them into \(a\) blocks of \(L\) steps and there are at most \(a-1\) strict drops.

### A determinant on the constant-rank interval

On each such step every induced \(B_g\) carries \(P_r\) isomorphically onto \(P_{r+1}\).
Its image contains the latter space by the tensor equality, and dimensions agree.
Identify these spaces by the identity transitions.
The resulting invertible matrix for \(g\) is independent of the step, since the maps commute with transitions on every two successive steps.
Moreover the matrices of \(g,g^{-1}\) are inverses.
When \(s>0\) this follows by composing them in two steps, and \(z\) already acts by \(tI\) by (6).

Compute (2) on the first support in this interval, using one step per letter and padding by identities.
Composition in the order of the word as a product of operators is legitimate since each map is induced from the original representation.
The two sides agree by the word identity in \(H\).
If the common positive dimension is \(d\), taking determinants gives
\[
                              t^{ld}=1
\]
in \(F\), impossible.
For \(s=0\) only the power of \(z\) and identity steps are needed.
Thus \(x_N=0\).

### A polynomial identity before taking powers

In bases of \(W_N,Y_N\) the vanishing means \(x\) lies over \(F\) in the span of the columns
\[
        (t u-Zu)\otimes v,\qquad w\otimes(t y-Dy),                 \tag{7}
\]
with \(u\in W_{N-1},\ v\in Y_N,\ w\in W_N,\ y\in Y_{N-1}\).
This follows by tensoring the two quotient maps in (6), or by extending bases of their kernels.
Use basis vectors in each range of choices.
Take independent columns spanning this column space and a square nonsingular minor on them.
Its determinant \(p(t)\ne0\) has degree at most \(M^2\), the bound on the number of rows.
By Cramer's rule \(p(t)x\) is a polynomial combination of (7), with \(p=1\) sufficient for the zero column space.

Evaluate each polynomial on the first factor by \(t=Z\) in the original tensor space.
The first type of column vanishes, and the second gives
\[
        Zw\otimes y-w\otimes Dy=(T-I)(w\otimes Dy).
\]
Since \(Z\otimes I\) commutes with \(T\), we have
\[
              (p(Z)\otimes I)x=(T-I)q,\qquad q\in W\otimes D Y_{N-1}.
                                                                    \tag{8}
\]
In particular \(\operatorname{rank}q\le M\) regardless of the coefficients of the polynomial combinations.
Summing translates under \(T\) gives
\[
                    p(Z)c(z^j)=(T^j-I)q \quad(j\ge1),
\]
where the right side is viewed as a finite-rank map.
Its rank is at most \(2M\).

For any operator \(Z\) and a subspace \(E\) of dimension \(a_0<\infty\), the kernel of a nonzero polynomial \(p(Z)\) on \(\sum_{i\ge0}Z^i E\) has dimension at most \(a_0\deg p\).
Indeed put \(E_r'=\sum_{i=0}^r Z^i E\) and \(d=\deg p\).
The quotient \(E_{r+d}'/p(Z)E_r'\) is generated by the images of \(Z^iE\), \(0\le i<d\), by eliminating successively the highest powers using the leading coefficient.
Thus the kernel on \(E_r'\) has dimension at most \(a_0 d\) and the same bound holds on the union.
Apply this to the image of \(x\), since (1) puts the image of \(c(z^j)\) in the indicated span for \(j\ge1\).
This proves (3), including negative powers by inversion.

### Finite binary witnesses when the image has infinite order

If the image in the abelianization has infinite order, some homomorphism \(\psi:H\to\mathbb Z\) has \(\psi(z)\ne0\).
Indeed the rational vector space obtained by tensoring the finitely generated abelianization with \(\mathbb Q\) keeps that element nonzero, and a rational functional nonzero there has a common denominator on the finite generating set.

On \(k^d\) for \(k=\mathbb F_2\) let \(U\) be a cyclic shift of a coordinate basis.
Take \(A_g=B_g=U^{\psi(g)}\) and
\[
                 c(g)=P-B_g P B_g^{-1}
\]
for the coordinate projection onto the first half, with \(d\) even.
The displacement by a unit shift has rank two, so the bound on \(S\) is independent of \(d\).
For \(d=2j|\psi(z)|\), \(j\ge1\), the two half intervals are interchanged by \(z^j\) and the rank is \(d\).
This proves the equivalence.

### A linear bound from a modular compression

Extend scalars if needed, retaining the ranks by extension of bases.
Write \(E=\operatorname{im}c(z^j)\), \(r=\dim E\), and take \(j>0\).
By (5) with \(z^j\) in place of \(z\),
\[
                     \dim(E+B_g E)\le r+2b|g|_S .
\]
Apply the factorization in (4) in the representation \(B\), on \(E^n\).
The intermediate image is contained in \(m\) copies of \(E+\sum_{g\in\operatorname{supp}V'}B_g E\), so its dimension is at most
\(m(r+2b\sum_{g\in\operatorname{supp}V'}|g|_S)\).
The final image has dimension at least \(n(r-b|z|_S)\) by the polynomial kernel estimate for \(1-t\) on the span of the nonnegative translates of \(\operatorname{im}c(z)\).
This gives (4), again with inversion for negative powers.

### Scope for the central extensions

For a fixed level \(C_h\) with \(n_h\ge32m_h\) in [C765](Yin_C_A0765_v1.md#one-determinant-level-with-the-compression), the central \(\zeta\) has finite order in the abelianization by [C777, part 1](Yin_C_A0777_v1.md#the-group-and-its-finite-images), since an infinite image would give a nontrivial scalar character there.
Thus (3) applies on that level and all its quotients with a fixed marking.
For binary cocycles on a level constructed in characteristic two, (4) also applies by extension to the finite field of the construction.
Allowing infinite dimensions in (1) cannot yield unbounded displacement of the central powers with bounded generator ranks.
This rules out those targets for [C798, (2)](Yin_C_A0798_v1.md#statement) for these groups and marked quotients when all the marked generators have bounded displacement.
The binary example for an infinite image in the abelianization supplies only the displacement condition, with no rational expression or logarithmic conclusion.

## Current assessment

[Selected decision](#decision-reviewed-central-ranks)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-16T16:11 |
| status | open |
| reason | The finite calculation over a function field, the converse and the direct compression bound await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equivalence for arbitrary representations and finite binary tests, explicit bound (3) and compression estimate (4). |
| argument | [Argument](#argument) | Finite stages, determinant obstruction, polynomial identity, rank recovery, converse and application to central quotients. |
| dependency | [C765](Yin_C_A0765_v1.md#decision-reviewed-determinant-levels) | The one-level central extension and its compression over the finite coefficient field for the application. |
| dependency | [C777](Yin_C_A0777_v1.md#decision-reviewed-common-traces) | Finite-dimensional representations kill the central generator in that application. |
| support | [C798](Yin_C_A0798_v1.md#decision-reviewed-binary-coset) | The displacement hypothesis that motivates the bound. |

### Decision reviewed-central-ranks

| Field | Value |
| --- | --- |
| date | 2026-12-16T16:20 |
| status | proved |
| reason | On a constant interval the transition maps identify all the first supports. The word identity forces the tensor to vanish, and polynomial elimination bounds all powers, also in infinite dimensions. Finite binary shifts prove the converse. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equivalence for arbitrary representations and finite binary tests, explicit bound (3) and compression estimate (4). |
| argument | [Argument](#argument) | Finite stages, determinant obstruction, polynomial identity, rank recovery, converse and application to central quotients. |
| dependency | [C765](Yin_C_A0765_v1.md#decision-reviewed-determinant-levels) | The one-level central extension and its compression over the finite coefficient field for the application. |
| dependency | [C777](Yin_C_A0777_v1.md#decision-reviewed-common-traces) | Finite-dimensional representations kill the central generator in that application. |
| support | [C798](Yin_C_A0798_v1.md#decision-reviewed-binary-coset) | The displacement hypothesis that motivates the bound. |
| review | [R755](../audits/reviews/Yin_R_A0755_v1.md#finding) | The full equivalence, both quantitative bounds and the application to a fixed marked central extension and its marked quotients. |
