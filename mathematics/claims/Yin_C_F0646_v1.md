---
author: Yin
---

# Bounding the common determinant for two copies by testing the trace and its derivative

The [common determinant comparison](Yin_C_F0628_v1.md#statement) for the [Moore–Penrose problem](../tasks/Yin_T_F0012_v4.md#axis-b-operators) uses the same perturbation in equivalent copies of a strict factor.
Here is a sufficient test for the case of one nonconstant type of multiplicity two, including nonsplit extensions.
The estimates do not require a fixed basis controlling a similarity on the multiplicity space.

<a id="statement"></a>
## Matrix version of the criterion

Let \(n\) tend to infinity and \(\mathscr F\) be a complex Euclidean space of dimension \(d\le C n\).
Fix a positive integer \(m\), used here for **multiplicity**, and let \(B\) act on \(\mathbb C^m\otimes\mathscr F\).
Write
\[
 T=\operatorname{Tr}_m B=\sum_{\alpha=1}^m B_{\alpha\alpha},\qquad
 b_l(B)=\inf_{P\in{\rm GL}_m(\mathbb C)}
              s_l^\downarrow\big((P\otimes I)B(P^{-1}\otimes I)\big).
\]
Use decreasing singular order and padding with zeros.
Suppose
\[
      \dim\ker B<\lfloor d/m\rfloor,\quad
      \log^+ b_l(B)\le C_0(\log n)^2,\quad
                        1\le l\le C_0\log n .                         \tag{1}
\]
Put \(L=m l\) and take independent Gaussian matrices \(F\) of size \(d\)-by-\(L\) and \(G\) of size \(L\)-by-\(d\), independent of \(B\), with independent centered circular entries of variance \(1/n\).
At width \(k\) use the first \(k\) columns and rows, denoted by \(F_k,G_k\), respectively.
Define the four blocks
\[
 \begin{split}
       W_k&=(I+G_k T F_k)^{-1},\qquad
       U_k=T F_k W_k,\qquad V_k=W_k G_k T,\\
       T_k&=T-T F_k W_k G_k T .                                       \tag{2}
 \end{split}
\]
Use empty blocks and \(T_0=T\) at width zero.
These expressions are defined almost surely, since the finite determinants are nonzero at zero Gaussian data.
Use \(g_n=n/(\log n)^6\).
Except with probability \(O(n^{-12})\) there is a width \(0\le k\le L\) for which all four blocks have norm at most \(e^{g_n}\) and \(\|F_k\|,\|G_k\|\le n\).
This event uses only \(B,F,G\).

For an orthogonal projection \(\Pi\) on \(\mathscr F\), put \(Z=(I_m\otimes\Pi)B(I_m\otimes\Pi)\) viewed on the remaining space.
The following implication on the preceding event holds simultaneously for any \(\Pi\), including choices after both Gaussian draws, and any \(H\ge1\).
Assume
\[
        \max(\|\Pi T\|,\|T\Pi\|)\le H.                                 \tag{3}
\]
For \(u,w\in\mathscr F\) in the unit ball with \(\Pi w=w\), consider the derivative at \(t=0\) under
\[
                   B\longmapsto B+t B(I_m\otimes u w^*)B .            \tag{4}
\]
For all these vectors and all \(k\) assume that for each of the four blocks \(Y=T_k,U_k,V_k,W_k\),
\[
                             \|\dot Y\|\le H\max(1,\|Y\|).             \tag{5}
\]
It suffices to assume (5) at all widths where the four bounds \(e^{g_n}\) hold.
Then on unit balls in the remaining space the copy matrices
\[
                      Z(w,u)=(I_m\otimes w^*)Z(I_m\otimes u)
\]
satisfy
\[
     |\operatorname{Tr} Z(w,u)|\le H,\qquad
     |\operatorname{Tr}(Z(w,u) Z(w',u'))|
                                   \le e^{2g_n} H^3 .                 \tag{6}
\]
All traces in this result are unnormalized.

For \(m=2\), for each fixed rank \(r\ge1\) we obtain
\[
  \log K_r(Z)
    =\log\max_{\|D\|\le1,\ \operatorname{rank}D\le r}
                 |\det(I+(I_2\otimes D)Z)|
                               \le C_r(1+g_n+\log H) .                \tag{7}
\]
There are no restrictions on the size of \(B\) or on the larger individual blocks of \(Z\).
The [single determinant criterion below](#first) gives one way to verify (3).
The [application to the arrays](#arrays) is conditional on the derivative estimates.
We give no implication here from just the input laws to those estimates.

<a id="argument"></a>
## A width chosen using the original trace

For any similarity used in (1), the sum \(T\) stays the same by contraction of copy indices.
Truncate the similar matrix to rank \(l-1\).
The partial trace of the truncation has rank at most \(m(l-1)\) since each diagonal block has rank at most \(l-1\).
The trace of the error has norm at most \(m\) times the error norm.
Taking the infimum gives
\[
                           s_{L+1}^\downarrow(T)
                                      \le m b_l(B).
\]
Let \(s_j=s_j^\downarrow(T)\).
For large \(n\) choose a width as follows, **before** drawing the Gaussians.
If \(s_1\le e^{g_n}\), take \(k=0\).
Otherwise there is \(1\le k\le\min(L,d)\) with
\[
                s_k\ge n^{100}\max(1,s_{k+1}),\qquad
                 \max(1,s_{k+1})\le e^{g_n/2}.                         \tag{8}
\]
Indeed from the last index with \(s_j>e^{g_n/2}\) onward, if there were no such drop, the remaining at most \(L\) steps would permit a total factor of at most \(n^{100L}\) before the known bound at \(L+1\), less than the requisite ratio.
The argument uses \(\max(1,s_j)\) throughout.

Take a positive width as in (8) and write
\[
             T=X\Sigma Y^*+R,\qquad
          \|R\|\le a:=\max(1,s_{k+1}),\qquad \|\Sigma^{-1}\|=1/s_k ,
\]
using the first \(k\) singular columns.
Suppress width subscripts on the Gaussians for this calculation only.
Except with probability \(O(n^{-12})\) we have
\[
       \|F\|,\|G\|\le n,\qquad
       \|(G X)^{-1}\|,\|(Y^* F)^{-1}\|\le n^{10}.
\]
Indeed the two square matrices have independent circular entries of variance \(1/n\) within each matrix by the isometries.
Use the [column distance estimate](Yin_C_F0624_v1.md#pencil), which gives failure at most \(k^2 n^{-19}\) per inverse.
The other bounds follow by Gaussian tails on the entries or the Frobenius norms.

Put \(C=GX,\ E=Y^*F,\ A=I+G R F\).
We have
\[
             W_k=(C\Sigma E+A)^{-1},\qquad
        \|W_k\|\le 2n^{20}/s_k .
\]
This follows by the geometric series since \(\|A\|\le2 n^2 a\) and (8) holds.
The identities
\[
     \Sigma E W_k=C^{-1}(I-A W_k),\qquad
     W_k C\Sigma=(I-W_k A)E^{-1}
\]
give \(\|U_k\|,\|V_k\|\le 3 n^{10}\), by the formulas in (2) and the remaining contributions of \(R\).
For \(T_k\), use \(T_k=(I-U_k G)T\) and
\[
       (I-U_k G)X\Sigma
                 = X C^{-1} A W_k C\Sigma-R F W_k C\Sigma .
\]
Both terms have norm at most \(4n^{22}a\) each.
Adding the remaining term \((I-U_k G)R\) gives \(\|T_k\|\le n^{24}a\le e^{g_n}\) for large \(n\).
This estimate uses no upper bound on the leading singular values.
We include \(\|F_k\|,\|G_k\|\le n\) at the selected width in the good event, automatic at width zero.

<a id="derivative"></a>
## Recovering the derivative of the original trace

For the selected width use
\[
                    T=T_k+ U_k W_k^{-1} V_k .
\]
Differentiate, **then** use \(U_k W_k^{-1}=T F_k\) and \(W_k^{-1}V_k=G_k T\).
The result is
\[
             \dot T=\dot T_k+\dot U_k G_k T+T F_k\dot V_k
                                         -T F_k\dot W_k G_k T .       \tag{9}
\]
At width zero this reads \(\dot T=\dot T_0\).
Every undifferentiated \(T\) on the right lies at an outside end.
Therefore (3), (5) and the width choice give
\[
        \|\Pi\dot T\Pi\|\le H e^{g_n}(1+n H)^2\le e^{2g_n}H^3
\]
for large \(n\).
For (4) with \(u,w\) in the remaining space,
\[
   (w')^*\dot T u'
     =\sum_{i,j=1}^m ((w')^* B_{ij} u)(w^*B_{ji}u')
     =\operatorname{Tr}\big(Z(w',u) Z(w,u')\big)
\]
for all remaining \(u',w'\).
This allows all four choices independently and proves the second bound of (6).
The first is \( |w^* T u|\le H\).

<a id="two"></a>
## Why two copies suffice for the trace bound

Take the collection of two by two matrices in (6) and put \(J=e^{2g_n}H^3\).
For \(M\) in this collection let \(M_0=M-(\operatorname{Tr} M)I_2/2\).
Then \(|\operatorname{Tr}(M_0 N_0)|\le 2J\) for any two members.
We record bounds for arbitrary products of a fixed length without assuming a bound on the entries.
For traceless matrices \(X,Y\) of order two, the characteristic equation and polarization give
\[
              XY+YX=\operatorname{Tr}(XY)I_2 .
\]
In particular \(\operatorname{Tr}(XYZ)\) is alternating on triples of traceless matrices.
Its square is a constant multiple of the Gram determinant of the three matrices for \((X,Y)\mapsto\operatorname{Tr}(XY)\).
Indeed this pairing is nondegenerate on the three-dimensional traceless space, as seen on \(E_{11}-E_{22},E_{12},E_{21}\).
In coordinates both expressions are constant multiples of the square of the coordinate determinant.
Thus the triple trace is bounded by \(C J^{3/2}\).

For completeness a product of three traceless matrices satisfies
\[
       2XYZ=\operatorname{Tr}(XY) Z-\operatorname{Tr}(XZ)Y+
                 \operatorname{Tr}(YZ)X+\operatorname{Tr}(XYZ)I_2 .    \tag{10}
\]
Indeed commuting the last two factors and then the first two in the reversed product with the preceding identity gives
\(XYZ+ZYX=\operatorname{Tr}(XY)Z-\operatorname{Tr}(XZ)Y+\operatorname{Tr}(YZ)X\).
The adjugate of \(XYZ\) equals \(-ZYX\) by the two by two formula, so \(XYZ-ZYX=\operatorname{Tr}(XYZ)I_2\).
This proves (10).
Induction using (10) bounds the trace of each length-\(j\) product of traceless parts by \(C_j J^{j/2}\).
Splitting off the scalar parts with \(|\operatorname{Tr} M|\le H\le\sqrt J\) gives the same bound on the original products.

For a rank-at-most-\(r\) contraction \(D=\sum_{l=1}^r u_l w_l^*\) use a singular value decomposition with both vector lists in the unit ball.
Then \(\operatorname{Tr}(((I_2\otimes D)Z)^j)\) is a sum of at most \(r^j\) traces of length-\(j\) products of the matrices \(Z(w_l,u_{l'})\), by cyclic contraction of the physical indices.
Only \(j\le 2r\) are needed since the rank is at most \(2r\).
The elementary symmetric coefficients are bounded by \(C_r' J^{j/2}\) in degree \(j\) by the Newton identities, or by comparing coefficients of the formal logarithmic derivative of the determinant.
Thus the absolute determinant is bounded by \(C_r'' J^r\) uniformly on the stated contractions.
This proves (7).

<a id="first"></a>
## A test for the two outside factors

For an \(m\)-tuple of unit-ball columns \(g_i\) on the whole copy space and a single unit-ball column \(x\) on \(\mathscr F\), put
\[
        p(B;g,x)=\det\big(g_i^* B(e_j\otimes x)\big)_{i,j=1}^m,
                         \qquad M=\max_{g,x}|p(B;g,x)|.
\]
Under (1), \(M>0\).
Indeed if for each standard \(x\) there were a kernel vector of the form \(v_x\otimes x\ne0\), those \(d\) vectors would be independent.
Thus for some such \(x\) the displayed input gives full column rank and there is a nonzero determinant.

Suppose that under (4) for all the allowed \(u,w\) we have
\[
                  \max_{g,x}|\dot p(B;g,x)|\le H M .                   \tag{11}
\]
Then \(\|\Pi T\|\le C_m H\).
To see this take \(x=u\).
The differentiated matrix inside the determinant is the original matrix multiplied on the right by
\[
                    (I_m\otimes w^*) B(I_m\otimes u).
\]
Its determinant derivative is therefore \(p(B;g,u)\,w^* T u\), even at a singular compressed matrix, by multiplicativity.
Take a maximizing \(g,x_0\) for \(M\).
For a unit vector \(y\) vary \(u=(1-\delta)x_0+\delta y\) with small fixed positive \(\delta\) depending only on \(m\).
The determinant remains at least \(M/2\) in modulus.
Indeed on \(|z|\le1\) the polynomial in \(z\) obtained from \((1-z)x_0+zy\) has norm at most \(3^m M\) by homogeneity, so its positive-degree terms at \(\delta\) cost at most \(3^m M\delta/(1-\delta)\) by the circle coefficient bound.
Use (11) at this \(u\) and at \(x_0\), then subtract to obtain \(|w^* T y|\le 3H/\delta\).
The result for \(B^{\mathsf T}\) with \(\bar\Pi\) in place of \(\Pi\) gives \(\|T\Pi\|\le C_m H\).
If using these two derivative assumptions one can therefore increase \(H\) by a constant in the full criterion.

<a id="arrays"></a>
## Application to a single nonconstant type of multiplicity two

In [the joint cutoff notation](Yin_C_F0632_v1.md#statement), suppose there is just one nonconstant type and it occurs twice.
Use the [oblique inverse on the active coordinates](Yin_C_F0639_v1.md#probes) for \(B\), with \(\mathscr F\) one active copy on \(O_1\).
Here one can use the oblique maps and kernel exclusions there independently of the particular probe choices of that proof.
Condition (1) holds almost surely eventually on regular compacts off area tending to zero, uniformly in the sheets, with \(l=\lceil C'\log n\rceil\) for a sufficiently large constant.
In fact the [complementary forward kernel calculation](Yin_C_F0639_v1.md#left) gives \(o(n)\) nullity and \(d\) has order \(n\).
The same physical projection occurs in each copy.
Thus \(B\) factors through the corresponding orthogonal compression by two maps of polynomial norm intertwining every multiplicity change.
Use (2) of the joint cutoff there and increase \(C_0\) if necessary.
The oblique maps are repeated, though they can differ on the two sides.

Use common independent Gaussian lists for (2) at each size, drawn before restriction to the indicated physical sites.
If almost surely on bounded disks off sets of area tending to zero and simultaneously on the sheets, (3) and (5) hold with \(\log H=o(n)\) uniformly for a level-independent common orthogonal projection \(\Pi\) of codimension \(o(n)\), then the regularized output converges weakly almost surely to the stated free Brown measure.
The projection acts in the physical copy and must additionally remove the initial kernel exclusions on both sides.
They can be added after the estimates by intersecting with their orthogonal complements.
The assertion also holds if (3) is supplied by (11) and its transpose version.
It is enough to take (5) at all passing widths, or at every width.

Indeed conditionally on the raw matrix at a fixed level the numerical width exception is \(O(n^{-12})\).
This concerns failure of the implication on (1), with the width selected by its proof, prior to imposing any tests depending on the Gaussian lists.
The norm bounds on the selected Gaussian maps are included in this assertion.
Integrate over the bounded region and apply Markov at threshold \(n^{-2}\) in area with summability, also summing over the fixed number of sheets.
Take the intersection of the retained subspace with the [fixed common rank projection](Yin_C_F0639_v1.md#statement).
On this intersection the two oblique factors disappear on the tested vectors.
The fixed common rank comparison persists under the further sublinear enlargement by its proof.
The derivative bounds are preserved, since the permissible output rows \(w^*\) are only restricted further.
Use (7) for this fixed rank.
This gives \(n^{-1}\log K_r\to0\) locally in area.
The [centered bounds and fixed-exponent criterion](Yin_C_F0506_v1.md#limit) then give vanishing centered oscillation in local \(L^1\), as used in the fixed common rank comparison.
The conclusion descends to the original samples.
This argument imposes no rate on the size of the nullity.

## Current assessment

[Selected decision](#decision-trace-reviewed)

## Assessment history

### Decision trace-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T18:28 |
| status | open |
| reason | The four derivative blocks could remove the effect of large directions of the uncompressed trace. The conditional implication, adaptive choices and the two-dimensional trace calculation await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Criterion](#statement) | Width selection, length-one and length-two trace bounds, two-copy determinant and conditional application. |
| argument | [Width and recovery](#argument) | Whole proof for a matrix of arbitrary norm including the single determinant test and the array transfer. |
| support | [Derivative identity](#derivative) | Inversion of the four derivative blocks after an outside projection. |
| support | [Two copies](#two) | Trace identities, products of bounded length and common rank perturbations. |
| support | [First trace](#first) | Both one-sided trace estimates from a determinant and its transpose version. |
| support | [Arrays](#arrays) | Conditional result for one nonconstant type of multiplicity two, including further projections. |
| dependency | [common determinant comparison](Yin_C_F0628_v1.md#statement) | Scope of the common determinant and the use of one perturbation on both copies. |
| support | [Moore–Penrose problem](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Moore–Penrose convention on the given samples. |
| dependency | [column distance estimate](Yin_C_F0624_v1.md#pencil) | Inverse norm of a logarithmic-size Gaussian square. |
| dependency | [the joint cutoff notation](Yin_C_F0632_v1.md#statement) | Initial spaces and the pointwise similarity bound (2). |
| dependency | [oblique inverse on the active coordinates](Yin_C_F0639_v1.md#probes) | Oblique maps repeated on every copy and the original inverse being compressed. |
| dependency | [complementary forward kernel calculation](Yin_C_F0639_v1.md#left) | Initial nullity estimate. |
| dependency | [fixed common rank projection](Yin_C_F0639_v1.md#statement) | Fixed rank and its persistence under the last compression. |
| dependency | [centered bounds and fixed-exponent criterion](Yin_C_F0506_v1.md#limit) | Centered oscillation from the area estimate. |

### Decision trace-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T18:34 |
| status | proved |
| reason | The derivative of the original trace is recovered from four bounded blocks with the two uncontrolled trace factors only on the outside. The independent review verifies the Gaussian width choice, the two-copy trace identities and the conditional transfer. The required derivative bounds on the samples are separate questions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Criterion](#statement) | Width selection, length-one and length-two trace bounds, two-copy determinant and conditional application. |
| argument | [Width and recovery](#argument) | Whole proof for a matrix of arbitrary norm including the single determinant test and the array transfer. |
| support | [Derivative identity](#derivative) | Inversion of the four derivative blocks after an outside projection. |
| support | [Two copies](#two) | Trace identities, products of bounded length and common rank perturbations. |
| support | [First trace](#first) | Both one-sided trace estimates from a determinant and its transpose version. |
| support | [Arrays](#arrays) | Conditional result for one nonconstant type of multiplicity two, including further projections. |
| dependency | [common determinant comparison](Yin_C_F0628_v1.md#statement) | Scope of the common determinant and the use of one perturbation on both copies. |
| support | [Moore–Penrose problem](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Moore–Penrose convention on the given samples. |
| dependency | [column distance estimate](Yin_C_F0624_v1.md#pencil) | Inverse norm of a logarithmic-size Gaussian square. |
| dependency | [the joint cutoff notation](Yin_C_F0632_v1.md#statement) | Initial spaces and the pointwise similarity bound (2). |
| dependency | [oblique inverse on the active coordinates](Yin_C_F0639_v1.md#probes) | Oblique maps repeated on every copy and the original inverse being compressed. |
| dependency | [complementary forward kernel calculation](Yin_C_F0639_v1.md#left) | Initial nullity estimate. |
| dependency | [fixed common rank projection](Yin_C_F0639_v1.md#statement) | Fixed rank and its persistence under the last compression. |
| dependency | [centered bounds and fixed-exponent criterion](Yin_C_F0506_v1.md#limit) | Centered oscillation from the area estimate. |
| review | [Independent review](../audits/reviews/Yin_R_F0650_v1.md#finding) | Independent review of the two-copy criterion using common trace derivatives and a logarithmic-size border. |
