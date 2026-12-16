---
author: Yin
---

# A signed minor ratio in both parities

<a id="statement"></a>
## The test when the ordinary dimension may be odd

Take complex matrices of size \(d\ge1\) with
\[
            A=P+H,\qquad \|P\|\le M,\quad\operatorname{rank}H\le k,
                  \qquad M\ge1,\quad k\in\{0,\ldots,d\}.
\]
Use the [graph distance and isotropy convention](Yin_C_F0422_v1.md#statement).
For increasing lists of equal size \(r\) put \(a_{I,J}=\det A_{I,J}\), including the empty determinant one.
Set
\[
 \begin{split}
   D&=\max_{r\le k,I,J}|a_{I,J}|,\qquad
   B=\max_{r\le k+1,I,J}|a_{I,J}+(-1)^{d+r}a_{J,I}|,\qquad \rho=B/D,\\
   \eta&=\inf_{\mathcal I}\|\pi_{\operatorname{graph} A}-\pi_{\mathcal I}\|.
 \end{split}
\]
The infimum uses \(d\)-dimensional isotropic subspaces \(\mathcal I\) for the bilinear form
\(((x,v),(y,u))\mapsto x^{\mathsf T}u+v^{\mathsf T}y\) on two copies of \(\mathbb C^d\).
Require \(d+h\) **odd**, where \(h=\dim(\mathcal I\cap(0\oplus\mathbb C^d))\).
With \(s_1\) the least singular value, we have
\[
               \min(1,s_1(A))\le p(d,M)\rho,\qquad
                      \rho\le p(d,M)\eta,\qquad
                      p(d,M)=64d^3(dM)^3.                              \tag{1}
\]
In particular \(\rho>0\) for invertible \(A\), including odd sizes.

For the [area comparison of signed minors](Yin_C_F0423_v1.md#statement), equation (2) and its probabilistic conclusion hold also with this ratio, with either parity of \(q\), for a pencil
\[
                 M(w)=D_0(w)\otimes1_N+\sum_j B_j(w)\otimes W_j
\]
whose coefficients belong to the fixed finite extension there.
Use the same sets \(T,O\), rank allowance \(k\), gauge, rational multiplier \(C\) and parameter conventions.
In addition to the invertibility of \(M_{T,T}\), require \(M\) and \(C\) invertible over that field at the specialization.
No irreducibility condition is needed here.

<a id="chart"></a>
## The output determinant in the pivot coordinates

The [minor bounds and pivot chart](Yin_C_F0422_v1.md#chart) are independent of parity.
Write \(L=dM\).
Take pivot lists attaining \(D\) and normalize the graph frame by inverting its pivot row matrix as there.
Call the normalized frame \(Z=\binom{X}{Y}\).
Its maximum entry modulus is at most \(L\), and any full column minor using at most \(k+j\) output rows has modulus at most \(L^j\) for \(j\ge0\).
These bounds follow by the one-row replacement formula and the estimate on the least singular value of submatrices of order above \(k\).

For the first inequality we may assume \(A\) invertible and \(\rho\le1/4\).
Use the same pivot rows on the graph of \(-A^{\mathsf T}\), and put \(s=(-1)^d\).
The original pivot minors in the two graphs with the [frame signs](Yin_C_F0422_v1.md#chart) are \(a,a'\), with
\[
                    |a+s a'|\le \rho D,\qquad |a'|\ge(1-\rho)D .
\]
For the corresponding minors \(b,b'\) from one replacement, \(|b+s b'|\le\rho D\).
Thus \(b/a-b'/a'\) has modulus at most \((1+L)\rho/(1-\rho)\) by subtracting \(a(b+s b')\) from \(b(a+s a')\).
Writing \(Z'=\binom{X'}{Y'}\) for the second normalized frame gives \(\|Z-Z'\|\le8dL\rho\).

The two unnormalized output determinants differ by the factor \(s\), so
\[
                       \det(Y'Y^{-1})=s a/a' .
\]
This lies within \(1/3\) of \(-1\).
Now [the output comparison](Yin_C_F0422_v1.md#lower) gives \(s_1(Y)\le32d^2 L\rho\), since otherwise the determinant lies within \((1+1/(4d))^d-1<1/2\) of one.
If \(s_1(Y)\le1/2\), for a unit minimizing vector \(v\) we have \(\|Xv\|\ge1/2\) by the identity pivot rows, so \(Y=AX\) gives \(s_1(A)\le2s_1(Y)\).
Otherwise \(64d^2L\rho\ge1\).
This proves the lower comparison.

<a id="cancellation"></a>
## Vertical parity and the area estimate

For any frame \(Z_0\) of an isotropic relation with vertical dimension \(h\), the [frame identity](Yin_C_F0422_v1.md#odd) is
\[
             (-1)^r v_{J,I}(Z_0)=(-1)^h v_{I,J}(Z_0).
\]
Its proof by replacing the vertical part with a rank-\(h\) graph term works for every \(h\) including zero.
Thus \(v_{I,J}+(-1)^{d+r}v_{J,I}\) vanishes there for precisely the needed sign when \(d+h\) is odd.
Apply the [change of frame estimate](Yin_C_F0422_v1.md#upper) by projecting \(Z\) to this relation.
For distance \(\epsilon\) with \(2d^3 L^2\epsilon\le1\) the change in each minor through order \(k+1\) is at most \(4d^3L^3\epsilon\).
The pivot normalization divides by a common factor of modulus \(D\), so \(\rho\le8d^3 L^3\epsilon\).
For larger distances use \(\rho\le2L\).
This proves (1).

Finally in the [clearing formula](Yin_C_F0423_v1.md#minor) include the entries of \(D_0\) in the fixed list of generators.
The same multiplier \(h_1^{k+1}\det M_{T,T}\), with \(h_1\) a common denominator of \(C\), clears each minor in both orders with degree \(O(1+|T|)\).
The denominator family has the nonzero cleared empty minor.
For odd \(d=q|O|\) the empty term in the numerator vanishes, but the Schur complement and its transformed matrix are invertible over the field.
At any regular specialization where they remain invertible, (1) gives a nonzero member in the numerator, using a finite bound \(M\) on the ordinary part at that point.
Such a specialization exists by the [field zero test](Yin_C_F0423_v1.md#curve).
Thus the family is nonzero over the field.
The [uniform area estimate](Yin_C_F0423_v1.md#statement) for each maximum now gives the result including random inputs by conditioning exactly as for the even case.

## Current assessment

[Selected decision](#decision-parities-reviewed)

## Assessment history

### Decision parities-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T18:38 |
| status | open |
| reason | Including the sign of the output determinant handles both parities. Invertibility at a regular point replaces the empty numerator term for odd dimension. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Both parities](#statement) | Two polynomial inequalities and the area comparison with arbitrary algebraic drift. |
| argument | [Pivot](#chart) | Full argument beginning with the sign of the ratio of output determinants. |
| support | [Cancellation](#cancellation) | Upper bound and nonvanishing under the area comparison. |
| dependency | [Graph convention](Yin_C_F0422_v1.md#statement) | Distance, frame and rank hypotheses. |
| dependency | [Minor estimates](Yin_C_F0422_v1.md#chart) | Signed convention and parity-independent chart bounds. |
| dependency | [Output](Yin_C_F0422_v1.md#lower) | Determinant near the identity and singular comparison. |
| dependency | [Vertical relation](Yin_C_F0422_v1.md#odd) | Frame identity before imposing the parity. |
| dependency | [Projection](Yin_C_F0422_v1.md#upper) | Cost of changing either frame minor. |
| dependency | [Field zeros](Yin_C_F0423_v1.md#curve) | Regular specialization preserving the invertibilities. |
| dependency | [Clearing](Yin_C_F0423_v1.md#minor) | Degree and common denominator for both orders. |
| dependency | [Area](Yin_C_F0423_v1.md#statement) | Uniform area estimate and probabilistic conventions. |

### Decision parities-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T18:41 |
| status | proved |
| reason | Multiplication by the output determinant sign preserves the pivot comparison in odd size. Independent inspection verifies both inequalities and the use of the cleared nonzero family on the algebraic surface. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Both parities](#statement) | Two polynomial inequalities and the area comparison with arbitrary algebraic drift. |
| argument | [Pivot](#chart) | Full argument beginning with the sign of the ratio of output determinants. |
| support | [Cancellation](#cancellation) | Upper bound and nonvanishing under the area comparison. |
| dependency | [Graph convention](Yin_C_F0422_v1.md#statement) | Distance, frame and rank hypotheses. |
| dependency | [Minor estimates](Yin_C_F0422_v1.md#chart) | Signed convention and parity-independent chart bounds. |
| dependency | [Output](Yin_C_F0422_v1.md#lower) | Determinant near the identity and singular comparison. |
| dependency | [Vertical relation](Yin_C_F0422_v1.md#odd) | Frame identity before imposing the parity. |
| dependency | [Projection](Yin_C_F0422_v1.md#upper) | Cost of changing either frame minor. |
| dependency | [Field zeros](Yin_C_F0423_v1.md#curve) | Regular specialization preserving the invertibilities. |
| dependency | [Clearing](Yin_C_F0423_v1.md#minor) | Degree and common denominator for both orders. |
| dependency | [Area](Yin_C_F0423_v1.md#statement) | Uniform area estimate and probabilistic conventions. |
| review | [Independent review](../audits/reviews/Yin_R_F0426_v2.md#finding) | Both parities including size one and the two-level estimate with algebraic drift and invertible specializations. |
