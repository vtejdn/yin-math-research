---
author: Yin
---

# Two response tests at unrestricted ordered heights

<a id="statement"></a>
## Auxiliary labels sampled on outer annuli

Use the [meromorphic central cubes](Yin_C_F0453_v1.md#statement), with the following assumptions replacing their size and growth conditions.
Fix \(a,\gamma>0,\ 0<\delta<a/10\) and a positive integer \(m\).
Let \(D_1\) be a disk, \(z_0\in D_1\), and \(D^+=n^\gamma D_1\).
Use \(x=(x_0,\ldots,x_m)\), with corners given by \(x_0=1,\ x_p\in\{0,1\}\) for \(p>0\).
Each member of a finite family has a matrix
\[
 M(x)=\begin{pmatrix}A&b(x)\\ c(x)&Y\end{pmatrix},\qquad
   Y'=Y+e_i u+v e_i^{\mathsf T},\quad u_i=v_i=0
\]
with a common central scalar and common homogeneous linear row and column.
The differences \(u,v\) between members are constant in \(z\) with norms bounded by \(e^{o(n)}\), for one common index \(i\).
The entries of \(M\) and a common multiplier \(B\) are meromorphic on \(D^+\).
Put
\[
     H=Y^{-1},\quad d=B\det Y,\qquad
     f=-Hc,\quad g=-bH,\quad s=A-bHc,\qquad D_i=H_{ii}.
\]
Use superscripts \(0,p\) for coefficients of the linear forms.
Assume \(Y\) is generically invertible, with these expressions regular at \(z_0\) and \(Y\) invertible there.
Require \(d,\ dD_i,\ B\det M,\ B\operatorname{adj}M\) to be polynomials of degrees \(O(n)\), using the corners for the last two.
Allow each member its own score \(t\ge an\), with no upper bound.
Require
\[
 \begin{split}
       &\sup_{D^+}|d|,\ \sup_{D^+}\|B\operatorname{adj}M\|\le e^{o(n)},\\
       &\sup_{D^+}|dD_i|\le e^{(t-an)/2+o(n)},\qquad
                       \sup_{D^+}|B\det M|\le e^{-t+o(n)},\\
       & |d(z_0)|,\quad |f_i^0(z_0)|,\quad |g_i^0(z_0)|\ge e^{-o(n)} .
 \end{split}                                                           \tag{1}
\]
The estimates on \(M\) hold at all corners.
All asymptotic bounds are uniform over the family, whose cardinality is unrestricted.

Call a member usable if at \(z_0\)
\[
       |D_i|\ge e^{-\delta n}\quad\text{or}\quad
       |f_i^0 g_i^p-g_i^0 f_i^p|\ge e^{-t/2+\delta n}
                       \quad\text{for at least 13 positive indices }p. \tag{2}
\]
For an ordered comparison \(t'\ge t\) from a usable member, require, with at most 12 exceptional positive indices common to the two estimates,
\[
 \begin{split}
       \sup_{D_1}|(d f_i^0)(u\,d f^p)-(d f_i^p)(u\,d f^0)|
                                            &\le e^{-t/2+2\delta n},\\
       \sup_{D_1}|(d g_i^0)(d g^p v)-(d g_i^p)(d g^0 v)|
                                            &\le e^{-t/2+2\delta n}.
 \end{split}                                                           \tag{3}
\]
Permit the comparison exactly when (3) holds, permitting all ordered comparisons from unusable members.

There are binary labels on the family depending measurably on one draw from the [annulus law](Yin_C_F0469_v1.md#statement) for \(D_1,D^+\), such that for every nonpermitted ordered comparison the chance of equal labels is \(o(1)\) uniformly.
They can be chosen measurably for ordered Borel data.
In particular this supplies the hypothesis of the [ordered star implication](Yin_C_F0471_v1.md#statement).
The result develops the [ordering proposal](../ledger/Yin_L_F0080_v11.md#ordered) for [F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg).

<a id="proof"></a>
## Matching at one point against a maximal member

The column and row at the center of \(B\operatorname{adj}M\) give \(d f,d g\) away from the central entry.
By taking differences of corners their coefficients are polynomials with norms at most \(e^{o(n)}\) on \(D^+\).
Also \(ds=B\det M\) at each corner.
The polynomial \(dD_i\) is common throughout the family by deleting the row and column \(i\).

Choose a member of maximal score as reference, with ties resolved by the ordering.
For the proof fix an ordered pair with first score \(t\).
We work at a sampled point for this pair and the reference, outside a set of probability \(o(1)\), uniformly for each triple.
All expressions used are regular there, allowing null exceptions.
For all three members the moduli of \(d,d f_i^0,d g_i^0\) are at least \(e^{-o(n)}\).
Indeed use (2) of the annulus estimate at the central lower bounds with additional loss \(n/\log n\).
This argument needs only the three specified members, regardless of family size.

Write \(\preceq\) for a pointwise upper bound up to a uniform factor \(e^{o(n)}\) at such points, and use maximum coefficient size for a form.
We use the following two elementary estimates.

* For two linear forms the largest coefficient of their product controls the product of their coefficient norms up to an absolute factor.
  For distinct indices the two cross products are the roots with sum the mixed coefficient and product the product of the corresponding diagonal coefficients.
  The equal-index case is immediate.
* For a quadratic of symmetric rank at most four whose corner values have modulus at most \(E\), remove the four positive axes with largest absolute diagonal coefficients, or all if fewer.
  Every remaining coefficient is \(O(E)\).
  Indeed [corner differences](Yin_C_F0437_v1.md#corners) bound all off-diagonal coefficients among distinct positive indices by \(4E\).
  Five positive diagonals larger than \(20E\) would make that principal block invertible by strict diagonal dominance.
  The single differences then bound mixed coefficients with \(x_0\) on retained axes, and the base value bounds the constant term.
  This works also for \(E=0\).

Put \(D_* = |dD_i|\) at this point and \(\epsilon=e^{-t}D_*\).
By (1), \(\epsilon\preceq e^{-(t+an)/2}\).
Compare each of the pair to the reference using the [central cofactor identity](Yin_C_F0437_v1.md#classes)
\[
               d(sD_i+f_i g_i)=d_{\rm ref}
                             (s_{\rm ref}D_{i,{\rm ref}}+f_{i,{\rm ref}} g_{i,{\rm ref}}).
\]
The difference \(df_i g_i-d_{\rm ref}f_{i,{\rm ref}}g_{i,{\rm ref}}\) is \(\preceq\epsilon\) at corners because all three scores are at least \(t\).
It has symmetric rank at most four.
Use the four deletions above for each comparison to the reference.
Put \(P=f_i/f_i^0,\ Q=g_i/g_i^0\) for each member.
The coefficient of \(x_0^2\) in the scaled product and its reciprocal are bounded by \(e^{o(n)}\), and the two scaled coefficients differ by \(\preceq\epsilon\).
Thus both \(PQ\) and \(P+Q\) differ from their reference versions by \(\preceq\epsilon\) on retained axes, using also the coefficients with \(x_0\).
Expanding \((P-P_{\rm ref})(P-Q_{\rm ref})\) and using the product estimate gives a matching of \(P,Q\) to the reference pair with both differences \(\preceq\sqrt\epsilon\).

Use the matching of smaller maximum difference as the label, with fixed tie breaks, identity for the reference, and arbitrary fixed defaults where undefined.
This rule, including the four deletions, is a function of that member and the reference alone at the point.
It is Borel, and equal labels imply, after the union of at most eight deletions,
\[
                          P'-P,\ Q'-Q\preceq\sqrt\epsilon               \tag{4}
\]
in coefficient size.

<a id="responses"></a>
## Ordered estimates in both orientations

Suppose labels agree, with a usable first member.
Use the [two change identities](Yin_C_F0453_v1.md#row) for \(p_u=u f,\ q_v=g v,\ \Delta=d'/d,\ A_1=1+uH e_i,\ B_1=1+e_i^{\mathsf T}Hv\),
\[
 \begin{split}
    \Delta f'_i&=A_1 f_i-D_i p_u,\qquad
                  \Delta g'_i=B_1 g_i-D_i q_v,\\
    \Delta(s'-s)&=B_1 g_i p_u-(uHv)g_i f_i-D_i q_v p_u+A_1 q_v f_i .
 \end{split}                                                           \tag{5}
\]
Use \(|_P\) for substitution of \(x_0=-\sum_{r>0}P_r x_r\) on the retained axes, and similarly for \(Q\).
This costs at most \(e^{o(n)}\) for the bounded degrees in use.
Here \(\Delta,\Delta^{-1}\preceq1\) and the responses are \(\preceq1\).
We seek the coefficients of \(p_u|_P,q_v|_Q\) multiplied by \(d^2 f_i^0,d^2 g_i^0\) respectively.

If \(D_*\ge e^{-2\delta n}\), (4) and the first line of (5) give
\[
       |D_i|\ \max\{\|p_u|_P\|,\|q_v|_Q\|\}\preceq\sqrt\epsilon,\qquad
       \max\{\|p_u|_P\|,\|q_v|_Q\|\}\preceq e^{-t/2}/\sqrt{D_*}
                                               \le e^{-t/2+\delta n}.
\]
The norms here and below are coefficient maxima.
If the first test of (2) holds, then \(D_*<e^{-2\delta n}\) occurs only on an additional set of probability \(o(1)\), by the annulus estimate on \(dD_i\).

Otherwise, in the case \(D_*<e^{-2\delta n}\) use the thirteen indices of the second test.
Outside another set of probability \(o(1)\) all thirteen coefficients of \(P-Q\) have modulus at least \(e^{-t/2+\delta n-o(n)}\).
Indeed apply the annulus estimate to the polynomial with entries
\((d f_i^0)(d g_i^p)-(d g_i^0)(d f_i^p)\)
separately at those indices, then divide by \((d f_i^0)(d g_i^0)\).
Its central lower bound follows by (1) and (2), even at unrestricted \(t\).
The last line of (5) gives an upper bound \(\preceq e^{-t}\) at the corners.
The quadratic on the right factors through four linear forms, so away from at most four more axes the coefficient bound is also \(\preceq e^{-t}\).
By the first line after substitution, the two resulting products are
\[
             \Delta(g'_i|_P)(p_u|_P),\qquad
             \Delta(f'_i|_Q)(q_v|_Q).
\]
At least one of the thirteen indices remains.
Since \(\sqrt\epsilon\le e^{-t/2-\delta n}\), (4) gives lower bounds \(e^{-t/2+\delta n-o(n)}\) for the norms of both \(g'_i|_P\) and \(f'_i|_Q\).
Thus the linear product bound gives
\(\max\{\|p_u|_P\|,\|q_v|_Q\|\}\preceq e^{-t/2-\delta n}\).
In either case both pointwise expressions in (3) are \(\preceq e^{-t/2+\delta n}\) off at most twelve axes.
There is no division by \(D_i\) in this last case, which includes \(D_*=0\).

<a id="transfer"></a>
## Fixing the exceptional axes before using the graph

If along a subsequence an ordered nonpermitted pair had equal labels with probability at least a fixed positive constant, all the regularity tests for this triple would still leave a fixed positive probability.
Since \(m\) is fixed, some one set of at most twelve axes would suffice throughout a subset of uniformly positive probability.
Every remaining expression in (3) is a polynomial of degree \(O(n)\) since the changes are constant in \(z\).
Apply (1) of the annulus estimate to each, with height \(-t/2+\delta n+o(n)\).
This gives the same upper bound in log scale up to \(o(n)\) on \(D_1\), proving (3) there for large \(n\).
This contradiction proves the asserted uniformity, including over arbitrary families with the same quantitative bounds.

## Current assessment

[Selected decision](#decision-outer-reviewed)

## Assessment history

### Decision outer-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T23:00 |
| status | open |
| reason | A common reference of maximal score retains the cofactor bound at every ordered comparison. A positive matching probability transfers both polynomial tests to the smaller disk. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Binary labels](#statement) | Ordered selection, uniformity, two response inequalities and the exception count. |
| argument | [Pointwise matching](#proof) | Maximal reference, normalized responses and the cofactor. |
| support | [Change equations](#responses) | Two cases for the common cofactor and separation on thirteen axes. |
| support | [Fixed exceptions](#transfer) | Pigeonholing and polynomial transfer at unrestricted heights. |
| dependency | [Meromorphic central cubes](Yin_C_F0453_v1.md#statement) | Model and earlier estimates at restricted growth. |
| dependency | [Annulus law](Yin_C_F0469_v1.md#statement) | Sample law, lower bounds and polynomial transfer. |
| dependency | [Ordered star implication](Yin_C_F0471_v1.md#statement) | Target form of label comparison. |
| dependency | [Ordering proposal](../ledger/Yin_L_F0080_v11.md#ordered) | Exploratory motivation. |
| dependency | [F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Scalar matrix limit problem. |
| dependency | [Corner differences](Yin_C_F0437_v1.md#corners) | Mixed differences for quadratic forms. |
| dependency | [Central cofactor identity](Yin_C_F0437_v1.md#classes) | Principal cofactor deleting the changing site. |
| dependency | [Two change identities](Yin_C_F0453_v1.md#row) | Exact rank-two change identities and the two substitutions. |

### Decision outer-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T23:08 |
| status | proved |
| reason | The ordered triple suffices for all pointwise estimates, including vanishing common cofactor. The independent inspection confirms the exceptional axes and uniform annular transfer. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Binary labels](#statement) | Ordered selection, uniformity, two response inequalities and the exception count. |
| argument | [Pointwise matching](#proof) | Maximal reference, normalized responses and the cofactor. |
| support | [Change equations](#responses) | Two cases for the common cofactor and separation on thirteen axes. |
| support | [Fixed exceptions](#transfer) | Pigeonholing and polynomial transfer at unrestricted heights. |
| dependency | [Meromorphic central cubes](Yin_C_F0453_v1.md#statement) | Model and earlier estimates at restricted growth. |
| dependency | [Annulus law](Yin_C_F0469_v1.md#statement) | Sample law, lower bounds and polynomial transfer. |
| dependency | [Ordered star implication](Yin_C_F0471_v1.md#statement) | Target form of label comparison. |
| dependency | [Ordering proposal](../ledger/Yin_L_F0080_v11.md#ordered) | Exploratory motivation. |
| dependency | [F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Scalar matrix limit problem. |
| dependency | [Corner differences](Yin_C_F0437_v1.md#corners) | Mixed differences for quadratic forms. |
| dependency | [Central cofactor identity](Yin_C_F0437_v1.md#classes) | Principal cofactor deleting the changing site. |
| dependency | [Two change identities](Yin_C_F0453_v1.md#row) | Exact rank-two change identities and the two substitutions. |
| review | [Independent review](../audits/reviews/Yin_R_F0477_v1.md#finding) | Both ordered response inequalities, maximal reference, pointwise substitution, common exceptions and uniformity without a score ceiling. |
