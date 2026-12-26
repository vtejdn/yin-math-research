---
author: Yin
---

# Principal deletions at the scale of the entire exterior power

<a id="statement"></a>
## No singular gap at any index

Use the [previous principal deletion setting](Yin_C_F0563_v1.md#statement) for the normalized active rank \(r\), with [separation from both types of signed transpose](Yin_C_F0561_v1.md#statement) on the **active colors** and any coupling of the independent Hermitian triangular arrays under (L-off), (D-trunc).
Keep the same ordinary operator \(L\), first \(r\) coordinates in the chosen letter, allowed corrections, evaluation conventions and site deletions \(D_i=\det L_{\widehat i,\widehat i}\).
Now take **all invertible evaluations**.
Write \(b=\log n\), \(N=q|O|\) and \(s_1\le\cdots\le s_N\) for the singular values of \(L\).
Put
\[
           H_r(L)=|\det L|\prod_{a=1}^r\max(1,s_a^{-1}).
\]
For every fixed \(0<\eta<1\), almost surely eventually
\[
         \#\left\{i\in O: |D_i|\le e^{-(r+2)b^4} H_r(L)\right\}<\eta n. \tag{1}
\]
The usual area assertion holds for algebraic coefficients, simultaneously on all sheets at retained points.
There is no gap or upper inverse bound required.
For a singular ordinary operator the [earlier result](Yin_C_F0563_v1.md#statement) retains its separate hypotheses and conclusions.

In particular on the other sites the deletion is invertible.
In the splitting into the \(r\) central coordinates of \(i\) and their complement, write
\[
         L=\begin{pmatrix}A&B\\ C&D\end{pmatrix},\qquad S=A-BD^{-1}C .
\]
Then each entry of \(D^{-1}C,BD^{-1}\) has modulus at most \(e^{(r+2)b^4}\), and for all \(1\le k\le r\), every minor of \(S\) of order \(k\) has modulus at most
\[
                     e^{(r+2)b^4}\prod_{a=r-k+1}^r\min(1,s_a).        \tag{2}
\]
These estimates still leave the smaller projected indices in the [planar question](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg).

<a id="argument"></a>
## A large exterior projection at the base

We use the [common corner argument](Yin_C_F0563_v1.md#argument) with \(h=0\), hence \(p=r\), changing both the designation test and the order for choosing a base.
At the specified point on each member put \(a=\#\{1\le l\le r:s_l\le e^{-b^4}\}\).
At this member designate the edges from available centers \(j\) for which, writing \(e\) for the insertion of the first \(r\) coordinate columns at \(j\),
\[
                \|\wedge^r (L^{-\mathsf T}e)\|
                     \ge e^{-(r+1)b^4}
                                   \prod_{l=1}^r\max(1,s_l^{-1}).     \tag{3}
\]
This holds at all but the required small fraction among available centers.
In fact the [ordinary force bound](Yin_C_F0523_v1.md#statement) gives minimum stretch at least \(n^{-4}\) for \(L^{-\mathsf T}e\), since applying \(L^{\mathsf T}\) to it gives \(e\).
For \(a>0\) the [separate polynomial estimate](Yin_C_F0539_v1.md#statement) on the first \(a\) right singular columns of \(L\) gives a determinant above \(e^{-b^3}\) in the first \(a\) channels of \(j\), with fewer than \(n/100\) exceptions at the fixed choices.
Use Borel paired bases in case of ties.
Restrict \(L^{-\mathsf T} e\) on the left to the first \(a\) right singular columns of \(L^{\mathsf T}\) in these paired bases.
The resulting first \(a\) column minor in those orthonormal coordinates has modulus at least \(e^{-b^3}\prod_{l=1}^a s_l^{-1}\) by the singular expansion.
This bounds the product of the largest \(a\) singular values of the matrix from below.
The remaining singular values are at least \(n^{-4}\), and the missing factors on the right of (3) cost at most \(e^{(r-a)b^4}\).
This proves (3), including \(a=0\) by using the empty product.

Use the same fixed-width joint tests and force hypotheses as in the earlier argument, with \(h=0\) there, and the separate tests for all \(1\le a\le r\).
Use the same [successful cube and box selection](Yin_C_F0442_v1.md#statement), now requiring (1) to fail on each member.
As before, a failure probability greater than \(n^{-6}\) together with the member tests gives a cube with one common subset of at least \(\alpha n\) bad sites away from the center and changed leaves.
This uses only the designation count, the fraction of bad sites and the same exposures.
Choose the base **maximizing \(H_r(L)\)** over the resulting corners, and take this as corner zero.
The number of axes is \(m=(r+1)(l+1)\), \(l=\sum_{s=1}^r\binom rs^2\).
Use \(E=L(0)\), with \(e\) at the common center \(j\), and set
\[
                           \Lambda=\prod_{a=1}^r\max(1,s_a(E)^{-1}).
\]
At every common bad site \(i\) and every corner we now have
\[
            |\det L(x)_{\widehat i,\widehat i}/\det E|
                                           \le e^{-(r+2)b^4}\Lambda . \tag{4}
\]

<a id="selection"></a>
## Choosing corners by a determinant of full columns

Apply the [border identity (5)](Yin_C_F0563_v1.md#border) with \(h=0\) and \(J=I_r\).
Use its \(B(x)=[\,A_*\ \ b(x)\,]\), \(B_1(x)=-B(x)E^{-1}e\) and \(d=e^{\mathsf T}E^{-1}e\).
Keep the two full matrices of \(r\) columns each
\[
                 U=-E^{-\mathsf T}e,\qquad
                 V(x)=-E^{-\mathsf T}B(x)^{\mathsf T}+e .
\]
At sites away from \(j\) their first \(r\) rows give \(T_i^{\mathsf T},Y_i(x)^{\mathsf T}\) in (5) there.
For a complex \(N\)-by-\(r\) variable matrix \(W\) put
\[
             Z_x(W)=\det\begin{pmatrix}
                    B_1(x)&V(x)^{\mathsf T}W\\
                          -d&U^{\mathsf T}W
                         \end{pmatrix}.
\]
It has degree at most \(r\) in the binary variables as only its first \(r\) rows depend on them, and those rows are affine.
At zero \(V(0)=0\), \(B_1(0)=-I_r\), so
\[
                  \sup_{W^*W=I_r}|Z_0(W)|
                            =\|\wedge^r U\|\ge e^{-(r+1)b^4}\Lambda .  \tag{5}
\]
The equality follows by taking the columns of \(W\) to be the conjugates of an orthonormal basis of the range of \(U\).
Fix a maximizing \(W\).
On each disjoint group of \(r+1\) axes choose a nonempty corner \(x^a\) supported there with
\[
                      |Z_{x^a}(W)|\ge
                            e^{-(r+1)b^4}\Lambda/(2^{r+1}-1).          \tag{6}
\]
The alternating difference vanishes as before.
In particular the corner selection is common to all the sites.
This replaces the estimate on just one block minor used for the earlier choice of corners.

<a id="elimination"></a>
## Preserving the exterior scale in the elimination

Use the [two full lists](Yin_C_F0563_v1.md#frames) for the selected corners.
The transpose list consists precisely of \(U,V(x^1),\ldots,V(x^{l+1})\).
The proof of minimum stretch at least \(1/(3n^5)\) for both lists uses just the disjoint nonempty changes and the force test.
Orthonormalize the lists as there.
Keep the notation \(P^\circ,|P^\circ|_c\) for the substitution and its coefficient norm.
For every selected corner the polynomial
\[
                        Z=\det\begin{pmatrix}
                             B_1(x^a)&Y_i(x^a)\\
                               -d&T_i
                           \end{pmatrix}
\]
now satisfies
\[
                       |Z^\circ|_c\ge c_r e^{-(r+1)b^4}\Lambda .        \tag{7}
\]
In fact write the full transpose list as \(Q R\), with \(Q\) an isometry.
In the formal \(r\)-row observation variables of this isometry substitute \(W^{\mathsf T}Q\) instead of a site restriction of \(Q\).
These variables have modulus at most one.
The substitution in \(Z^\circ\) gives exactly \(Z_{x^a}(W)\), since the columns of the list are multiplied by \(W^{\mathsf T}\) on the left before taking the transposes in the displayed expression.
The fixed number of monomials and (6) give (7).
Keeping the added term at the center in \(V(x)\) is essential for (5), and it never affects the original measurements at \(i\).

Apply the [linear table and raw derivative argument](Yin_C_F0563_v1.md#elimination).
At the site choose a maximal minor \(\Delta\) of the actual rank and one appended row \(a\).
For its appended determinant \(H\), (4) gives
\[
          |H(\text{site})|
                      \le C_r e^{-(r+2)b^4}\Lambda |\Delta^\circ|_c .
\]
On the other hand taking the \(r\) indicated derivatives in \(F_i(x^a)\) gives precisely \(\pm\Delta Z\).
Their cost is bounded by a fixed power of \(n\), since the directions use only the inverse substitution on the first list.
By the fixed-dimensional product bound and (7),
\[
             |H^\circ|_c\ge n^{-C_r} e^{-(r+1)b^4}\Lambda
                                                   |\Delta^\circ|_c .
\]
The nonzero minor at the site ensures that the right side is positive.
There are still only boundedly many polynomial choices, simultaneously tested by [joint observation](Yin_C_F0561_v1.md#statement) for the two frames.
A common bad site outside their exceptional fractions must have
\(|H(\text{site})|>e^{-b^3}|H^\circ|_c\), impossible by the last two estimates.
This proves the same specified-point probability estimate and hence (1) by [summation and the area argument](Yin_C_F0563_v1.md#area).

<a id="response"></a>
## Consequences for the central response

At a passing site \(|\det D|>e^{-(r+2)b^4}H_r(L)\).
By Cramer's rule every indicated response entry has numerator a minor of order \(N-r\) of \(L\) up to sign.
Its modulus is bounded by \(\prod_{a>r}s_a\le H_r(L)\).
Each order \(k\) minor of \(S\) times \(\det D\) is a bordered minor of \(L\) of order \(N-r+k\), by Schur complementation with exactly those \(k\) rows and columns.
Its modulus is at most \(\prod_{a>r-k}s_a\), which is at most \(H_r(L)\prod_{a=r-k+1}^r\min(1,s_a)\).
This proves (2).

## Current assessment

[Selected decision](#decision-exterior-reviewed)

## Assessment history

### Decision exterior-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T06:24 |
| status | open |
| reason | The bound on invertible evaluations is strengthened using the full exterior norm when choosing the corners. The first version also treats certain singular evaluations. Independent review of the stronger comparison is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Principal deletion](#statement) | All invertible evaluations, no gaps, full product of positive inverse singular values through the marked rank, response bounds and area. |
| argument | [Exterior projection](#argument) | Whole proof, beginning with arbitrary ties, singular planes and the choice of base. |
| support | [Corner choice](#selection) | A single exterior determinant of the full response columns on all groups. |
| support | [Elimination](#elimination) | Coefficient scale, derivatives, joint observation and exceptional probabilities. |
| support | [Responses](#response) | Cramer and Schur minors. |
| support | [Task](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Unmodified planar problem. |
| dependency | [Earlier scope](Yin_C_F0563_v1.md#statement) | Hypotheses, exposure and areas. |
| dependency | [Joint observations](Yin_C_F0561_v1.md#statement) | Separation on active colors, both orientations and normalized tests. |
| dependency | [Conditional experiment](Yin_C_F0563_v1.md#argument) | Marked graph, cube, common bad sites and costs at zero deleted channels. |
| dependency | [Force bound](Yin_C_F0523_v1.md#statement) | Available sources and minimum stretch. |
| dependency | [Leading frame](Yin_C_F0539_v1.md#statement) | Separate determinant coordinates at every fixed width through the active rank. |
| dependency | [Cube](Yin_C_F0442_v1.md#statement) | Disjoint nonempty changes and fixed central site. |
| dependency | [Border](Yin_C_F0563_v1.md#border) | Formula (5) with no initial deletion. |
| dependency | [Measurements](Yin_C_F0563_v1.md#frames) | Both full lists and inverse substitution. |
| dependency | [Raw derivatives](Yin_C_F0563_v1.md#elimination) | Linear table, maximal minor and differentiation with respect to the actual observations. |
| dependency | [Area](Yin_C_F0563_v1.md#area) | Simultaneous test measurability, summation and Fubini. |

### Decision exterior-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T06:28 |
| status | proved |
| reason | The independent review verifies the initial exterior bound at every invertible evaluation under the pointwise or area conventions and the preservation of the same inverse product through the common corners and the polynomial norm test. The gap hypothesis is absent. The earlier conclusion at singular matrices is unchanged. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Principal deletion](#statement) | All invertible evaluations, no gaps, full product of positive inverse singular values through the marked rank, response bounds and area. |
| argument | [Exterior projection](#argument) | Whole proof, beginning with arbitrary ties, singular planes and the choice of base. |
| support | [Corner choice](#selection) | A single exterior determinant of the full response columns on all groups. |
| support | [Elimination](#elimination) | Coefficient scale, derivatives, joint observation and exceptional probabilities. |
| support | [Responses](#response) | Cramer and Schur minors. |
| support | [Task](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Unmodified planar problem. |
| dependency | [Earlier scope](Yin_C_F0563_v1.md#statement) | Hypotheses, exposure and areas. |
| dependency | [Joint observations](Yin_C_F0561_v1.md#statement) | Separation on active colors, both orientations and normalized tests. |
| dependency | [Conditional experiment](Yin_C_F0563_v1.md#argument) | Marked graph, cube, common bad sites and costs at zero deleted channels. |
| dependency | [Force bound](Yin_C_F0523_v1.md#statement) | Available sources and minimum stretch. |
| dependency | [Leading frame](Yin_C_F0539_v1.md#statement) | Separate determinant coordinates at every fixed width through the active rank. |
| dependency | [Cube](Yin_C_F0442_v1.md#statement) | Disjoint nonempty changes and fixed central site. |
| dependency | [Border](Yin_C_F0563_v1.md#border) | Formula (5) with no initial deletion. |
| dependency | [Measurements](Yin_C_F0563_v1.md#frames) | Both full lists and inverse substitution. |
| dependency | [Raw derivatives](Yin_C_F0563_v1.md#elimination) | Linear table, maximal minor and differentiation with respect to the actual observations. |
| dependency | [Area](Yin_C_F0563_v1.md#area) | Simultaneous test measurability, summation and Fubini. |
| review | [Independent review](../audits/reviews/Yin_R_F0566_v2.md#finding) | Independent review of the full product estimate and response bounds, including the use of the zero-deletion case of the previous version. |
