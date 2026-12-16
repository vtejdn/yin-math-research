---
author: Yin
---

# Detecting a small singular value by varying one oriented edge

<a id="statement"></a>
## Two deterministic tests on the same set of edges

Use \(b=\log n,\ h=\lceil400q^2 b\rceil\) for fixed \(q\), a set \(O\subseteq[n]\) with \(|O|=n-o(n)\), and any \(L\) on \(O\) with \(q\) channels per site, of order \(N=q|O|\).
Write \(s_i=s_i(L)\) in increasing order.
Assume \(s_{h+1}\ge e^{-b^4}\) and use the following visibility condition with fixed \(0<\eta<1/20\).

For either \(L\) or \(L^{\mathsf T}\), every isometry \(Y\) of width \(1\le k\le h\) with residual norm at most \(e^{-b^4}\), and every unit Hilbert–Schmidt functional on \(\mathbb C^{q\times k}\), the modulus of its value on \(Y_i\) exceeds \(e^{-b^3}\) except at fewer than \(\eta n\) sites in \(O\).
A functional here is complex linear.
This condition and the bound on \(s_{h+1}\) are supplied by [ordinary visibility and the tail estimate](Yin_C_F0502_v1.md#statement) on the sets specified there.

Take \(A\in M_q(\mathbb C)\) with \(c\le\|A\|\le C\) for fixed \(0<c<C\).
Write \(E_{il}=e_{il}\otimes A\) for a **directed** change and \(F_j(L)=\wedge^{N-j}L\) with the operator norm on exterior powers.
For all sufficiently large \(n\) the following assertions hold.

* Suppose \(s_1\le e^{-3b^4}\).
  If \(L\) is invertible put \(j=0\).
  Otherwise put \(j=\dim\ker L-1\), so \(0\le j<h\) and \(F_j(L)=0\).
  Except for at most \(2\eta n^2\) ordered pairs in \(O^2\),
\[
       \|D F_j(L)[E_{il}]\|\ge e^{-4b^3}\prod_{a=j+2}^N s_a >0 .       \tag{1}
\]
  In the invertible case the product is \(|\det L|/s_1\).
* Without the hypothesis on \(s_1\), there exist \(0\le k\le h\) and \(t\) with \(2b^5\le\log(1/t)\le(4h+3)b^5\) such that one can choose \(k\) directed edges with all \(2k\) endpoints distinct, and \(|\lambda_a|=1\), giving
\[
   \left|\det\left(L+t\sum_{a=1}^k\lambda_a E_{i_a l_a}\right)\right|
          \ge e^{-C_q b^4}\, t^k\prod_{a=k+1}^N s_a .                  \tag{2}
\]
  The choice is sequential.
  At each step at most \(3\eta n^2\) pairs in \([n]^2\) need be excluded, counting the pairs outside \(O^2\), loops and repeats.
  The \(k\) nonzero changes have no Hermitian constraint.

In both assertions the pairs to exclude for visibility alone lie in a set
\[
                \{(i,l)\in O^2: |G_{il}|< e^{-3b^3}\},                 \tag{3}
\]
of size at most \(2\eta n^2\), for a matrix \(G\) of rank at most \(qh\) and operator norm at most a fixed constant depending only on \(q,C\).
One such matrix suffices in (1), and one at each step in (2).
The norm in this description is for \(G\) as a scalar matrix indexed by sites.
The tests address the [bottom singular values of an affine pencil](../tasks/Yin_T_F0013_v2.md#strengthened-conclusions), without requiring a bound on \(\|L\|\).

<a id="tensor"></a>
## Testing a bilinear expression on the sites

Use right and left singular frames \(Y,Z\) for any initial \(k\le h\) indices with \(s_k\le e^{-b^4}\).
Thus the visibility test applies to \(Y,\bar Z\).
For any linear functional \(\varphi\) on \(M_k\) of Hilbert–Schmidt dual norm one take
\[
                 G_{il}=\varphi(Z_i^* A Y_l).
\]
Viewed as a bilinear form in \(\bar Z_i,Y_l\), the coefficient tensor has Hilbert–Schmidt norm \(\|A\|_{\rm HS}\).
One column therefore has norm at least \(c/\sqrt{qk}\).
Testing this column on \(\bar Z_i\) gives, except at fewer than \(\eta n\) sites, a functional of \(Y_l\) of norm at least \(c e^{-b^3}/\sqrt{qk}\).
Testing it in turn proves the size bound for (3).
The two flattened site matrices, each with \(qk\) columns, have operator norm at most \(\sqrt q\), by splitting into \(q\) matrices of norm at most one.
This proves the asserted rank and norm bounds.

<a id="derivative"></a>
## The derivative and the nullity

For singular \(L\) take \(k=j+1=\dim\ker L\).
In singular coordinates take the minor on indices \(j+1,\ldots,N\) in both spaces.
Its derivative in direction \(E_{il}\) is
\[
                 (Z_i^* A Y_l)_{kk}\prod_{a=j+2}^N s_a .
\]
The exterior derivative dominates this entry in modulus.
Apply the bilinear test with the last diagonal functional.

For invertible \(L\) take \(k\le h\) maximal with \(s_k\le e^{-b^4}\), and set \(d_a=s_1/s_a\).
After taking the modulus and dividing by the product in (1), the determinant derivative is the modulus of
\[
        \sum_{a\le k}d_a (Z_i^* A Y_l)_{aa}
          +\sum_{a>k} d_a\, z_{a,i}^* A y_{a,l}
\]
where \(z_{a,i},y_{a,l}\) are site components of the remaining individual singular vectors.
This follows by differentiating the determinant at the diagonal singular matrix.
The first functional has norm at least one, so use its normalization in the bilinear test.
The second sum has modulus at most \(NC e^{-2b^4}\).
This proves (1).

<a id="changes"></a>
## Successive changes and the complementary block

Take \(u\) among \((2+3a)b^5\) for \(0\le a\le h\) so that the closed interval \([u-b^5,u+b^5]\) contains none of the finite numbers \(-\log s_i\).
Such a choice exists by disjointness and the bound on \(s_{h+1}\).
Use \(t=e^{-u}\) and \(k\) the number of \(s_i\le t e^{-b^5}\), including zeros.
All remaining \(s_i\) exceed \(t e^{b^5}\).
For \(k=0\) the empty list works.
For positive \(k\) let \(Y,Z\) be the two frames for these first \(k\) indices.

Construct
\[
                S_a=\sum_{j=1}^a\lambda_j Z_{i_j}^* A Y_{l_j}
\]
with \(\|\wedge^a S_a\|\ge e^{-3a b^3}\), starting with \(S_0=0\) and the zeroth power one.
At step \(a<k\), compress to \(a+1\) leading left and right singular vectors of \(S_a\), now in decreasing order.
The derivative at \(S_a\) of this compressed determinant is a fixed linear functional of the change, of norm at least \(\|\wedge^a S_a\|\) by the last cofactor.
Use its normalization in the bilinear test and discard also the unavailable sites and pairs in the statement, costing \(o(n^2)\) more.
For any remaining pair the coefficient of \(\lambda\) in the compressed determinant of \(S_a+\lambda Z_i^* A Y_l\) has modulus at least \(e^{-3(a+1)b^3}\).
Some \((k+1)\)-st root of unity attains at least this modulus for the determinant, by discrete Fourier inversion for degree at most \(k\).
This gives the next step.
In particular
\[
     |\det S_k|\ge e^{-3k b^3},\qquad
     \|S_k^{-1}\|\le e^{3k b^3}\max(1,kC)^{k-1}.
\]

In singular coordinates for \(L\), the whole change has norm at most \(tkC\).
The complementary block differs from its original diagonal by a relative operator error at most \(kC e^{-b^5}\).
Its determinant modulus is at least \((1-kC e^{-b^5})^{N-k}\prod_{a>k}s_a\), and the inverse norm is at most \(2 e^{-b^5}/t\).
Dividing the Schur complement on the first \(k\) indices by \(t\) gives \(S_k\) up to an error of norm at most \((1+2k^2 C^2)e^{-b^5}\).
Even after multiplication by \(S_k^{-1}\) this is \(o(1/k)\).
Both resulting lower determinant factors tend to one, proving (2).

## Current assessment

[Selected decision](#decision-directed-reviewed)

## Assessment history

### Decision directed-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-16T02:47 |
| status | open |
| reason | A bilinear test on two singular frames detects a large exterior derivative and supplies a sequential choice of directed changes. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Single edges and lists](#statement) | Exterior derivative, determinant change and exceptional sets. |
| argument | [Two frames](#tensor) | Full proof starting with the bilinear test and the low rank of the scalar matrix. |
| support | [Exterior derivative](#derivative) | Choice of exterior power and the discarded singular vectors. |
| support | [Disjoint edges](#changes) | Choice of scale, inductive determinant and Schur bound. |
| dependency | [Ordinary visibility and the tail estimate](Yin_C_F0502_v1.md#statement) | Source of the deterministic hypotheses in the intended application. |
| support | [Bottom singular values of an affine pencil](../tasks/Yin_T_F0013_v2.md#strengthened-conclusions) | Scope of the determinant problem. |

### Decision directed-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-16T02:51 |
| status | proved |
| reason | The two singular frames give the scalar observation. Independent inspection confirmed both derivative cases, the rank bound and the disjoint list estimate, including ties at the frame cutoff. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Single edges and lists](#statement) | Exterior derivative, determinant change and exceptional sets. |
| argument | [Two frames](#tensor) | Full proof starting with the bilinear test and the low rank of the scalar matrix. |
| support | [Exterior derivative](#derivative) | Choice of exterior power and the discarded singular vectors. |
| support | [Disjoint edges](#changes) | Choice of scale, inductive determinant and Schur bound. |
| dependency | [Ordinary visibility and the tail estimate](Yin_C_F0502_v1.md#statement) | Source of the deterministic hypotheses in the intended application. |
| support | [Bottom singular values of an affine pencil](../tasks/Yin_T_F0013_v2.md#strengthened-conclusions) | Scope of the determinant problem. |
| review | [Independent review](../audits/reviews/Yin_R_F0518_v1.md#finding) | Both deterministic tests, including their exceptional pairs and limits of application. |
