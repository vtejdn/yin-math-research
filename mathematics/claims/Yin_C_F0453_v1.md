---
author: Yin
---

# Matching both responses with half the determinant exponent

<a id="statement"></a>
## Row and column tests at the same precision

Use a sequence tending to infinity, possibly through a subsequence.
Fix \(a>0,\ \gamma>0\), an integer \(m\ge1\), and \(0<\delta<a/10\).
Take
\[
             an\le t=o(n\log n),\qquad 0\le h\le(t-an)/2 .
\]
Use a disk \(D\), a point \(z_0\in D\) and the concentric disk \(D^+\) with radius \(n^\gamma\) times that of \(D\), allowing all except \(\gamma\) to vary with \(n\).

Use the [central cubes and external row families](Yin_C_F0437_v1.md#statement) of any common size at each \(n\), with **meromorphic** entries on \(D^+\).
Recall the common center, common linear coefficients and the differences within the finite family,
\[
 M(x)=\begin{pmatrix} A&b(x)\\ c(x)&Y\end{pmatrix},\qquad
     Y'=Y+e_i u+v e_i^{\mathsf T},\qquad u_i=v_i=0 .
\]
Here \(i\) is fixed in this family, \(x=(x_0,\ldots,x_m)\), and the corners have \(x_0=1\) and the other entries zero or one.
Assume \(u,v\) are holomorphic with norms at most \(e^{o(n)}\) on \(D^+\).
For a common meromorphic multiplier \(B\), put
\[
 \begin{split}
       &d=B\det Y,\qquad J=B\operatorname{adj}Y,\qquad H=Y^{-1},\\
       &f=-Hc,\qquad g=-bH,\qquad s=A-bHc .
 \end{split}
\]
Use superscripts \(0,p\) for the coefficients of linear forms, including the column \(f\) and row \(g\).
Assume that \(d,J\), and at all corners \(B\det M,B\operatorname{adj}M\), are holomorphic on \(D^+\), with
\[
 \begin{split}
        & |d|,\ \|B\operatorname{adj}M\|\le e^{o(n)},\qquad
             \|J\|\le e^{h+o(n)},\qquad |B\det M|\le e^{-t+o(n)}
                                                     \quad\text{on }D^+,\\
        & |d|,\ |f_i^0|,\ |g_i^0|\ge e^{-o(n)}
                                                     \quad\text{at }z_0 .
 \end{split}                                                           \tag{1}
\]
Assume all bounds uniform within a size.
The entries \(b,c\) need no separate bounds.

Call a member usable if at \(z_0\)
\[
           |H_{ii}|\ge e^{-\delta n}
      \quad\text{or}\quad
          | f_i^0 g_i^p-g_i^0 f_i^p|\ge e^{-t/2+\delta n}
                      \quad\text{for at least 13 positive indices }p.  \tag{2}
\]
There is a partition into two classes, possibly with one empty.
For every usable member and every member in its class, with the second denoted by primes, the following hold off at most 12 positive axes,
\[
 \begin{split}
          \sup_D |(d f_i^0)(u\,d f^p)-(d f_i^p)(u\,d f^0)|
                                     &\le e^{-t/2+\delta n+o(n)},\\
          \sup_D |(d g_i^0)(d g^p v)-(d g_i^p)(d g^0 v)|
                                     &\le e^{-t/2+\delta n+o(n)}.       \tag{3}
 \end{split}
\]
The exceptions may depend on the pair and are common to both inequalities.
The classes can be chosen measurably for ordered Borel data.
This supplies the accuracy for the [scalar exponential losses](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) even when \(t/n\) diverges.

<a id="proof"></a>
## Products on the enlarged disk

The central column and row of \(B\operatorname{adj}M\) are \((d,d f)\) and \((d,d g)\) in block notation, by the adjugate identity.
In particular the coefficients of \(d f,d g\) are holomorphic and bounded in norm by \(e^{o(n)}\) on \(D^+\), taking differences of corners.
Also \(ds=B\det M\) there at the corners.

For clarity, use \(\preceq\) for a uniform upper bound up to a factor \(e^{o(n)}\), and \(\asymp_0\) for both bounds in this sense.
For a quotient \(P/Q\) write \([P/Q]\) for \(\sup_D|P|\) in the chosen representation, where \(P,Q\) are holomorphic on \(D^+\),
\[
            \sup_{D^+}|P|\le e^{O(t+n)},\qquad
       \sup_{D^+}|Q|\preceq1,\qquad |Q(z_0)|^{-1}\preceq1.
\]
Only fixed numbers of scalar denominators of this type are needed, drawn from \(d,d f_i^0,d g_i^0\) for the compared members.
Use the maximum over coefficients for a form.
All numerator bounds follow from (1) and the preceding identities by a bounded number of multiplications with the indicated estimates in norm, including contractions against \(u,v\).

Here are the precise conventions for using these sizes.
For **any fixed** \(C>0\) and any fixed finite list of numerators with \(\sup_D|P|\ge e^{-C(t+n)}\), there are points of \(D\) where all moduli simultaneously reach their respective suprema up to factors \(e^{o(n)}\).
In fact each does so outside an arbitrarily small fixed fraction by the [transfer estimate on smaller disks](Yin_C_F0449_v1.md#transfer).
If the log modulus dropped from the log supremum by \(c n\) on that fraction along a subsequence, for any fixed \(c>0\), the transfer estimate would give a drop of at most \(o(n)\) since \(t=o(n\log n)\).
This is uniform by the same subsequence argument.
Include denominators in the list as desired.

Consequently estimates \([F]\preceq e^L\) at any scale \(|L|=O(t+n)\) are independent of the allowed representation.
Indeed cross multiply and apply simultaneous attainment to the numerator to be bounded and the opposite denominator if the bound could fail.
For upper bounds use ordinary addition and multiplication on common denominators, with this same precision.
If \([FG]\preceq e^L\) and \([F]\) has a lower bound \(e^{-O(t+n)}\), we get
\[
                             [G]\preceq e^L/[F] .                      \tag{4}
\]
Otherwise a violating subsequence would have both numerators above \(e^{-C(t+n)}\) for some fixed \(C\), contradicting simultaneous attainment.
All such comparisons are only at these finite scales, and any identically zero factors can be used directly.

The implication (4) also holds for products of linear forms.
In fact at any point the maximum coefficient of the product of two forms controls each individual product \(p_l q_k\) of coefficients up to an absolute constant.
For \(l\ne k\), \(p_l q_k,p_k q_l\) are the roots with sum the mixed coefficient and product the product of the two diagonal coefficients.
Apply this fact after clearing common denominators and use the scalar argument on maximizing coefficients.
In particular from a product bound \(e^L\) at least one form has size \(\preceq e^{L/2}\).

Finally, for a homogeneous quadratic of symmetric rank at most four over meromorphic functions, bounds \(\preceq e^L\) at every corner give the same bounds on coefficients after removing at most four positive axes.
Indeed the [corner differences](Yin_C_F0437_v1.md#corners) bound the mixed coefficients with distinct positive indices.
If the fifth largest positive diagonal size exceeded \(e^{L+c n}\) along a subsequence for fixed \(c>0\), then after clearing common denominators all five corresponding diagonals would simultaneously dominate the off-diagonals in that principal block at some point by exponential factors.
This contradicts the rank bound by strict diagonal dominance.
Discard the four largest, or all if fewer, and use the single differences for the remaining mixed coefficients with \(x_0\).
The constant coefficient at \(x_0^2\) is already a corner value.

<a id="classes"></a>
## Preserving a common factor through the matching

Set
\[
          D_i=H_{ii},\qquad
          d_*=\max\{e^{-2(t+n)},\ \sup_D |dD_i|\},
                        \qquad \epsilon=e^{-t}d_* .
\]
The function \(dD_i\) is common to all members since row and column \(i\) are deleted, and \(d_*\preceq e^h\).
Use the [central cofactor comparison](Yin_C_F0437_v1.md#classes),
\[
            d(sD_i+f_i g_i)=d'(s'D'_i+f'_i g'_i).
\]
It holds with the common multiplier by the same identity at each corner.
Hence \(df_i g_i-d'f'_i g'_i\) has size \(\preceq\epsilon\) at the corners.
Its symmetric rank is at most four.
Away from the four discarded axes we have, with \(P=f_i/f_i^0,\ Q=g_i/g_i^0\) and their primed versions,
\[
       [P'Q'-PQ],\quad [P'+Q'-P-Q]\preceq\epsilon .
\]
Indeed \(df_i^0g_i^0,d'f_i^{\prime 0}g_i^{\prime 0}\) differ to this precision at coefficient \(x_0^2\), and both scalars, their reciprocals and the normalized forms have size \(\preceq1\).
Use the coefficients involving \(x_0\) for the sum comparison.
Expanding gives \([(P'-P)(P'-Q)]\preceq\epsilon\), so the two forms match in some order with errors \(\preceq\sqrt\epsilon\).

Take the first member as reference.
Assign to each member the matching with the smaller maximum difference in the two normalized forms after the four deletions, using fixed common denominators and a fixed rule for ties.
For the reference use the identity matching.
All operations, including sorting the four sizes and comparing the matchings, are Borel by countable dense evaluation of the holomorphic numerators.
For two members in the same class discard the union of their deleted axes, at most eight.
Then
\[
                     [P'-P],\quad [Q'-Q]\preceq\sqrt\epsilon .          \tag{5}
\]

<a id="row"></a>
## Using the two alternatives for a usable member

Use the [rank-two change identities](Yin_C_F0437_v1.md#row) with
\[
       p=u f,\qquad q=g v,\qquad \Delta=d'/d,\qquad
       A_1=1+uH e_i,\qquad B_1=1+e_i^{\mathsf T}Hv .
\]
They give
\[
 \begin{split}
       \Delta f'_i&= A_1 f_i-D_i p,\qquad
       \Delta g'_i= B_1 g_i-D_i q,\\
       \Delta(s'-s)&=B_1 g_i p-(uHv)g_i f_i-D_i q p+A_1 q f_i .        \tag{6}
 \end{split}
\]
All identities are meromorphic, and \(\Delta,\Delta^{-1}\) have sizes \(\preceq1\).
Write \(F|_P\) for substituting \(x_0=-\sum_{r>0}P_r x_r\) on the retained axes, and similarly for \(Q\).
These substitutions preserve upper bounds.
Our desired bounds are those on \(p|_P,q|_Q\) multiplied respectively by \(d^2 f_i^0,d^2 g_i^0\), of size \(\preceq1\).

If \(d_*\ge e^{-2\delta n}\), (5) and the first line of (6) give
\[
     [D_i(p|_P)],\ [D_i(q|_Q)]\preceq\sqrt\epsilon,\qquad
      [p|_P],\ [q|_Q]\preceq e^{-t/2}/\sqrt{d_*}
                                \le e^{-t/2+\delta n}
\]
by (4).
Here \(D_i\) has numerator size \(d_*\) without the floor.

Suppose \(d_*<e^{-2\delta n}\).
Then \(|D_i(z_0)|\le e^{-2\delta n+o(n)}\) by (1), so usability implies the second test.
The right side of the second line of (6) factors through four linear forms, so has symmetric rank at most four.
Its size at every corner is \(\preceq e^{-t}\) by the left side, since \(ds,d's'\) have that bound there.
Apply the corner argument on the remaining cube, discarding at most four more axes.
Using the first line of (6) after substitution gives
\[
     [(g'_i|_P)(p|_P)],\quad [(f'_i|_Q)(q|_Q)]\preceq e^{-t}.
\]
At least one of the 13 separating indices remains, so \([P-Q]\) is at least \(e^{-t/2+\delta n-o(n)}\) by evaluation at \(z_0\).
Since \(\sqrt\epsilon\le e^{-t/2-\delta n}\), (5) gives that same lower bound with \(o(n)\) error for \(Q'-P\) and \(P'-Q\).
Here a lower bound transfers by the triangle inequality in a common representation and simultaneous attainment.
The lower bound holds also for \(g'_i|_P,f'_i|_Q\) by their normalization.
Thus (4) for linear forms gives \([p|_P],[q|_Q]\preceq e^{-t/2-\delta n}\).
Returning to the holomorphic expressions proves (3).

## Current assessment

[Selected decision](#decision-matching-reviewed)

## Assessment history

### Decision matching-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T21:29 |
| status | open |
| reason | Keeping the shared cofactor in the product bound recovers half the exponent in both orientations with an arbitrarily small linear loss. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Two tests](#statement) | Simultaneous precision and common deleted axes for a row and its column. |
| argument | [Products](#proof) | Bounds after common denominators and diagonal dominance for the cube. |
| support | [Matching](#classes) | A cofactor retained in the error term and a Borel partition. |
| support | [Extraction](#row) | Two substitutions using the diagonal or the separated responses. |
| dependency | [Central cubes and external row families](Yin_C_F0437_v1.md#statement) | Family structure, axis variables and corner conventions. |
| dependency | [Scalar exponential losses](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Scalar case of the target problem. |
| dependency | [Transfer estimate on smaller disks](Yin_C_F0449_v1.md#transfer) | Uniform lower bounds on a fixed fraction by transfer of holomorphic estimates. |
| dependency | [Corner differences](Yin_C_F0437_v1.md#corners) | Mixed differences and single-axis differences under the corner evaluations. |
| dependency | [Central cofactor comparison](Yin_C_F0437_v1.md#classes) | Exact common central cofactor. |
| dependency | [Rank-two change identities](Yin_C_F0437_v1.md#row) | Exact inverse and determinant identities for an external change. |

### Decision matching-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T21:32 |
| status | proved |
| reason | Retaining the common cofactor in the comparison proves simultaneous half precision for a row and a column. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Two tests](#statement) | Simultaneous precision and common deleted axes for a row and its column. |
| argument | [Products](#proof) | Bounds after common denominators and diagonal dominance for the cube. |
| support | [Matching](#classes) | A cofactor retained in the error term and a Borel partition. |
| support | [Extraction](#row) | Two substitutions using the diagonal or the separated responses. |
| dependency | [Central cubes and external row families](Yin_C_F0437_v1.md#statement) | Family structure, axis variables and corner conventions. |
| dependency | [Scalar exponential losses](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Scalar case of the target problem. |
| dependency | [Transfer estimate on smaller disks](Yin_C_F0449_v1.md#transfer) | Uniform lower bounds on a fixed fraction by transfer of holomorphic estimates. |
| dependency | [Corner differences](Yin_C_F0437_v1.md#corners) | Mixed differences and single-axis differences under the corner evaluations. |
| dependency | [Central cofactor comparison](Yin_C_F0437_v1.md#classes) | Exact common central cofactor. |
| dependency | [Rank-two change identities](Yin_C_F0437_v1.md#row) | Exact inverse and determinant identities for an external change. |
| review | [Independent review](../audits/reviews/Yin_R_F0457_v1.md#finding) | Full deterministic argument including Borel matching, transfer of product bounds and one usable member per pair. |
