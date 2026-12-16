---
author: Yin
---

# Finite equations for observing a pencil on a positive fraction of sites

<a id="statement"></a>
## Retaining expansion after a partial observation

Let \(F\) be a finite extension of \(\mathbb C(z)\).
Let \(A_0,\ldots,A_g\in M_q(F)\) have [strict expansion](Yin_C_F0424_v1.md#statement) on all sheets off a finite exceptional set, with some \(A_j\ne0\) for \(j>0\).
Use \(A_0\) as drift and \(A_j\), \(j>0\), as noise.
Take \(q\) copies on the diagonal to give \(C_j=I_q\otimes A_j\) of size \(p=q^2\).
Write \(b\in\mathbb C^{1\times p}\) for the row sending \(x=(x_1,\ldots,x_q)\), \(x_i\in\mathbb C^q\), to \(\sum_i (x_i)_i\).
Fix \(0<\rho<1/2\).

There are finite-dimensional complex inner product spaces \(V,H,L\), complex linear maps
\[
            D,B_1,\ldots,B_g:V\to H,\qquad T:V\to L,
\]
and matrices over \(F\) giving linear maps \(Y:F^p\to V_F,\ Z:F^p\to H_F\) and a column \(u\in L_F\).
Subscripts \(F\) denote scalar extension, suppressed on the fixed maps.
They satisfy
\[
             D Y=Z C_0,\qquad B_j Y=Z C_j,\qquad T Y=u b .             \tag{1}
\]
Define
\[
           K=\bigcap_j\ker B_j,\quad V_0=K^\perp,\quad V_1=\ker T ,
\]
where intersections and sums indexed by noise run from \(1\) through \(g\).
Then \(D\) is injective on \(K\), \(V_1\cap K=0\), and \(\pi_{V_0}Y\) has a left inverse over \(F\).
In particular \(Y\) and \(\pi_{V_0}Y\) have uniformly bounded left inverses on compact sets of regular evaluations on all sheets off a fixed further finite set.

Set \(P_0=\pi_{(D K)^\perp}\) on \(H\), \(P_1=I_H\).
For any subspaces \(E_0\subseteq V_0,\ E_1\subseteq V_1\), not both zero, put
\[
                  G_s=P_s\left(D E_s+\sum_j B_j(E_0+E_1)\right)
                                        \quad (s=0,1).
\]
Then for every \(\rho\le v\le1-\rho\),
\[
         (1-v)(\dim G_0-\dim E_0)+v(\dim G_1-\dim E_1)>0 .             \tag{2}
\]
An individual difference may be negative.

For [the triangular-array problem](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg), (1) allows one to use the **same** complex equations for every parameter.
Observe \(T\) on a fraction \(v\) of the sites.
At such sites exact zero observations restrict inputs to \(V_1\).
At all other sites discarding \(K\) in the input leaves all outgoing noise terms unchanged.
Project the full equation at each such site by \(P_0\) to remove the drift of that discarded part.
This explains the two types in (2).
The measured scalar \(b x\) can encode an adaptive linear combination by including the coefficients in the vectors \(x_i\).
This develops the idea of [keeping finitely many multiples of an equation](../ledger/Yin_L_F0080_v14.md#tests) and the [adaptive trace observation](Yin_C_F0490_v1.md#density).
Here the proof uses subspaces of rows over the function field and does not require any inverse in a tensor product.

<a id="minimum"></a>
## A minimum over finite spaces of rows

Write \(\mathcal A=F^{1\times p}\), viewed first as a complex vector space.
For a finite-dimensional complex subspace \(Q\subset\mathcal A\) put
\[
   R(Q)=\{r\in\mathcal A:r C_j\in Q,\ 0\le j\le g\},\qquad
                 \partial Q=\dim Q-\dim R(Q).
\]
All unmarked dimensions in this proof are over \(\mathbb C\).
The map \(r\mapsto(r C_j)_{0\le j\le g}\) is injective, since the coefficient images span at regular specializations and hence over \(F\).
Thus \(R(Q)\) is finite-dimensional.
We have
\[
 \partial Q\ge0,\quad
 \partial(f Q)=\partial Q\ (f\in F^\times),\qquad
 \partial(Q+Q')+\partial(Q\cap Q')\le\partial Q+\partial Q'.            \tag{3}
\]
For the first assertion take a fixed complex tuple \(U_j\) of some common size \(h\) with
\(C_0\otimes I_h+\sum_{j=1}^g C_j\otimes U_j\) invertible over \(F\).
Existence follows as in the [generic evaluation test](Yin_C_F0488_v1.md#observable) by specializing at one good point first, and taking copies.
Right multiplication maps \(h\) copies of \(R(Q)\) injectively into \(h\) copies of \(Q\).
The middle assertion uses commutation with scalars in the field.
For the last, \(R\) preserves intersections and the sum of the two \(R\) spaces is contained in the \(R\) space of the sum.

There is a fixed upper bound on the minimum of \(\partial Q\) for \(Q\) containing any prescribed finite list.
Indeed choose a basis of \(\mathcal A\) over \(\mathbb C(z)\), of size \(s\).
In this basis all \(C_j\) act by rational matrices.
Use one fixed common polynomial denominator \(a\ne0\) and an integer \(d\) bounding all numerator degrees.
Take the space of coordinates with numerator degrees at most \(m\) and common polynomial denominator \(a'\) chosen to include the prescribed list for sufficiently large \(m\).
As inputs to \(R\) one can take coordinates with the same denominator \(a'\) and numerators \(a\) times polynomials of degrees at most \(m-d\).
Thus \(\partial Q\le s d\) for these choices.


<a id="saturation"></a>
## Retaining a proportional gain

For finite-dimensional complex spaces \(U\subset F\), consider the integers
\[
          \min_{Q\supseteq U b}\partial Q .
\]
By the preceding bounds they have a largest value \(b_*\).
Choose \(U_*\) realizing this value, including \(1\) by enlargement, and put \(U'=U_*+z U_*\).
Choose \(Q_*\) of smallest dimension among \(Q\supseteq U'b\) with \(\partial Q=b_*\).
The minimum defining the integer for \(U'\) is still \(b_*\).
Set \(h_*=\dim Q_*>0\) and put
\[
               Q_m=\sum_{i=0}^m z^i Q_*,
         \qquad S_m=\sum_{i=0}^m z^i U'b\subseteq Q_m .
\]
Then \(\partial Q_m=b_*\).
Indeed when adding \(z^i Q_*\) to \(Q_{i-1}\), their intersection contains \(z^i U_* b\), so has boundary at least \(b_*\) by (3).
The sum still contains \(U_* b\), so (3) gives the claim inductively.

For any \(W\) with \(S_m\subseteq W\subseteq Q_m\),
\[
                   \partial W-b_*\ \ge\
                        (\dim Q_m-\dim W)/h_* .                        \tag{4}
\]
Add to \(W\) any missing translates \(z^i Q_*\) one at a time until the space equals \(Q_m\).
At each strict addition the intersection is a proper subspace of the translate and contains \(z^i U'b\).
It has boundary at least \(b_*+1\) by the minimum dimension choice and scaling.
By (3) the addition decreases the boundary by at least one, while the dimension increases by at most \(h_*\).
This proves (4).

For each fixed positive integer \(t\), if \(m+1>t\dim U_*\), we also have
\[
 \partial W\ge b_* \quad
 \text{when } W\subseteq Q_m,\quad \dim S_m-\dim(S_m\cap W)\le t .      \tag{5}
\]
There is a nonzero polynomial \(f\) of degree at most \(m\) with \(f U_* b\subseteq W\).
Indeed one needs at most \(t\dim U_*\) linear conditions on the coefficients by mapping a basis times \(f b\) into \(S_m/(S_m\cap W)\).
Use scaling once more.

<a id="noise"></a>
## Bounding the dimension missed by the noise

Write \(k=\mathbb C(z)\).
Let \(Q_\infty\) be the \(k\)-span of \(Q_*\), and \(R_\infty\) the \(k\)-span of the increasing union of \(R(Q_m)\).
Every \(C_j\), including the drift, maps \(R_\infty\) into \(Q_\infty\) by right multiplication.
By the same invertibility test as in (3), \(\dim_k R_\infty\le r:=\dim_k Q_\infty\).
In fact
\[
       \dim Q_m=r(m+1)+O(1),\qquad
       \dim R(Q_m)=\dim Q_m-b_*,\qquad \dim_k R_\infty=r .              \tag{6}
\]
For the first estimate choose a \(k\)-basis in \(Q_*\) and use its first \(m+1\) translates for the lower bound.
For the upper bound clear fixed denominators of all coordinates of a complex basis of \(Q_*\) in the chosen \(k\)-basis.
The resulting numerators for \(Q_m\) have degrees at most \(m+O(1)\).
For the last assertion choose matrices \(H_j\) over \(F\) with \(\sum_{j=0}^g C_jH_j=I_p\), using the spanning images.
Then \(R(Q_m)\) is contained in the first \(m+1\) translates summed from \(\sum_{j=0}^g Q_* H_j\).
Use a \(k\)-basis of \(\mathcal A\) adapted to \(R_\infty\), clear denominators as above and keep only the coordinates for \(R_\infty\).
This gives the upper bound \((m+O(1))\dim_k R_\infty\) on \(\dim R(Q_m)\), proving (6).

We claim
\[
                  \sum_{j=1}^g R_\infty C_j=Q_\infty,
               \qquad \operatorname{span}_F Q_\infty=\mathcal A .      \tag{7}
\]
Use a [power basis on the curve](Yin_C_F0423_v1.md#curve) to write the row actions over \(k\).
At a generic base point they are simultaneously equivalent to the direct sum of the actions at the sheets, by the invertible Vandermonde matrix of the distinct roots.
Specialize bases of \(R_\infty,Q_\infty\), avoiding the finitely many poles and rank drops, also keeping all the inclusions and \(b\in Q_\infty\).
In these coordinates \(b\) has the trace row in every sheet.

On one sheet transpose the rows and arrange their \(q\) parts as columns.
By [transpose expansion](Yin_C_F0424_v1.md#pairs) and [amplification](Yin_C_F0424_v1.md#amplification), the joint coefficient images of any subspace span a space at least as large.
In equality both spaces consist of all matrices with rows in a fixed subspace.
The noise images alone span the same space, since the transpose noise images span \(\mathbb C^q\).
If the output contains the identity matrix, corresponding to \(b\), it must be the whole space.

For the direct sum of sheets, given an input subspace and a target subspace containing all its images, project both to one sheet and restrict both to the kernel of that projection.
The inclusions still hold for both pairs.
Induction on the number of sheets gives the same dimension inequality by addition and in equality both pairs have equality.
In this case the noise images alone span the target, by spanning its projection and containing its kernel part.
Also every one-sheet projection of the target containing the trace row is full, by starting with that sheet.
Apply this to the specialized spaces of equal dimension in (6).
The noise span gives the first part of (7) by a nonvanishing minor over \(k\).
The full projection on one sheet gives a nonvanishing \(p\)-row minor over \(F\), proving the second part.

Put \(N_m=\sum_{j=1}^g R(Q_m) C_j\).
By (7) a \(k\)-basis of \(Q_\infty\) is contained in \(N_{m_0}\) for some fixed \(m_0\).
Its translates through degree \(m-m_0\) lie in \(N_m\).
Thus for all \(m\ge m_0\),
\[
          \dim Q_m-\dim N_m\le c_0,\qquad
                           \operatorname{span}_F N_m=\mathcal A        \tag{8}
\]
for a fixed \(c_0\), by (6) and (7).

<a id="dual"></a>
## Combining the two types of sites

Use the complex linear duals of \(Q_m,R(Q_m),S_m\) for \(V,H,L\), respectively, with any inner products.
Use the duals of right multiplication by \(C_0,C_j\) from \(R(Q_m)\) to \(Q_m\) for \(D,B_j\), and restriction to \(S_m\) for \(T\).
Take \(Y x\) to be evaluation \(r\mapsto r x\) on \(Q_m\), and \(Z x\) the same on \(R(Q_m)\), with values in \(F\).
On \(S_m\) use \(u:f b\mapsto f\).
This gives (1).
The annihilator of \(N_m\) is \(K\), of dimension at most \(c_0\).
By (8), \(Y x\) in \(K_F\) forces \(x=0\).
Thus \(\pi_{V_0}Y\) has the asserted left inverse.
Remove the finitely many additional poles of these fixed field entries for the uniform bounds.

For \(E\subseteq V\) put \(W=\{r\in Q_m:e(r)=0\ (e\in E)\}\).
The annihilator in \(R(Q_m)\) of \(D E+\sum_j B_j E\) is \(R(W)\), so
\[
             a(E):=\dim(D E+\textstyle\sum_j B_j E)-\dim E
                               =\partial W-b_* .
\]
We have \(a(E)\ge-b_*\).
For \(E\subseteq V_1\), (4) gives \(a(E)\ge\dim E/h_*\).
For \(\dim T E\le t\), (5) gives \(a(E)\ge0\) once \(m+1>t\dim U_*\), since \(\dim T E=\dim S_m-\dim(S_m\cap W)\).
In particular \(K\cap V_1=0\), since a line killed by all noise maps cannot have positive gain.
Take \(t\ge\max(1,c_0)\).
The inequality on \(K\) implies injectivity of \(D\) there.

For the pair in (2) write \(U=E_0+K,\ e_s=\dim E_s,\ d_s=\dim G_s-e_s\).
Since \(P_0\) drops exactly the drift of \(K\) from \(D U+\sum_j B_j U\), and adding the noise images of \(E_1\) can only increase the dimension,
\[
                d_0\ge a(U),\qquad
                d_1\ge \max(e_1/h_*,\,e_0/g-e_1) .
\]
Indeed the combined noise map on \(E_0\) is injective into \(g\) copies of the noise image span.
In particular \(d_1>0\) for every nonzero pair and \(d_1\ge e_0/(g(h_*+1))\).
Choose the fixed integer \(t>c_0+g(h_*+1)b_*/\rho\), also at least one, and then fix \(m\) large enough for (5) and (8).
If \(\dim U\le t\), then \(d_0\ge0\).
Otherwise \(\rho d_1>b_*\) while \(d_0\ge-b_*\).
Both cases give (2).

## Current assessment

[Selected decision](#decision-partial-reviewed)

## Assessment history

### Decision partial-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-16T01:03 |
| status | open |
| reason | The finite system and the two weighted dimension gains have a direct construction. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Partial observation](#statement) | Identities, recovery and dimension inequality (2). |
| argument | [Finite row spaces](#minimum) | Full proof starting with the bounded minimum. |
| support | [Translates](#saturation) | Proportional and bounded-loss inequalities. |
| support | [Noise span](#noise) | Rank estimates over both fields. |
| support | [Two types](#dual) | Dual construction and final weighted inequality. |
| dependency | [Strict expansion](Yin_C_F0424_v1.md#statement) | Definition and tuple convention. |
| dependency | [The triangular-array problem](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Application only. |
| dependency | [Keeping finitely many multiples of an equation](../ledger/Yin_L_F0080_v14.md#tests) | Motivation for finite equations only. |
| dependency | [Adaptive trace observation](Yin_C_F0490_v1.md#density) | Motivation for the observation only. |
| dependency | [Generic evaluation test](Yin_C_F0488_v1.md#observable) | Existence of a fixed invertible evaluation. |
| dependency | [Power basis on the curve](Yin_C_F0423_v1.md#curve) | Field coordinates and regular specializations. |
| dependency | [Transpose expansion](Yin_C_F0424_v1.md#pairs) | Duality and full noise images. |
| dependency | [Amplification](Yin_C_F0424_v1.md#amplification) | Classification of equality for copies. |

### Decision partial-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-16T01:10 |
| status | proved |
| reason | The translates give proportional gain for the observed type, and the bounded joint noise kernel permits the combined estimate. Independent inspection verified the construction on all sheets. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Partial observation](#statement) | Identities, recovery and dimension inequality (2). |
| argument | [Finite row spaces](#minimum) | Full proof starting with the bounded minimum. |
| support | [Translates](#saturation) | Proportional and bounded-loss inequalities. |
| support | [Noise span](#noise) | Rank estimates over both fields. |
| support | [Two types](#dual) | Dual construction and final weighted inequality. |
| dependency | [Strict expansion](Yin_C_F0424_v1.md#statement) | Definition and tuple convention. |
| dependency | [The triangular-array problem](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Application only. |
| dependency | [Keeping finitely many multiples of an equation](../ledger/Yin_L_F0080_v14.md#tests) | Motivation for finite equations only. |
| dependency | [Adaptive trace observation](Yin_C_F0490_v1.md#density) | Motivation for the observation only. |
| dependency | [Generic evaluation test](Yin_C_F0488_v1.md#observable) | Existence of a fixed invertible evaluation. |
| dependency | [Power basis on the curve](Yin_C_F0423_v1.md#curve) | Field coordinates and regular specializations. |
| dependency | [Transpose expansion](Yin_C_F0424_v1.md#pairs) | Duality and full noise images. |
| dependency | [Amplification](Yin_C_F0424_v1.md#amplification) | Classification of equality for copies. |
| review | [Independent review](../audits/reviews/Yin_R_F0497_v1.md#finding) | Full finite-space argument, both field ranks and the two projection conventions. |
