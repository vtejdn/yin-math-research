---
author: Yin
---

# Normalizing two approximate kernel columns without revealing ordinary edges

<a id="statement"></a>
## A coordinate choice uniform in the disk

Use the [independent Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) with centered strict upper entries of second absolute moment \(1/n\), (L-off) and (D-trunc).
Let
\[
             X=\sum_{j=1}^g c_j W_j,\qquad \sum_j |c_j|^2=1,
                   \qquad M=X-zI,\qquad |z|\le R
\]
for fixed complex coefficients and fixed \(R<\infty\).
Drop any inactive colors.
For \(0<\kappa<1/10\), take any sufficiently small fixed \(0<\sigma<\kappa/10\) and then any sufficiently small fixed \(\theta>0\).
Write \(A=[\lfloor\sigma n\rfloor]\), \(m=\lfloor\theta n\rfloor\).
There is a set \(T\), measurable using just the diagonals and the edges touching \(A\), for which the following holds except with exponentially small probability.
It has size at most \(2m\) and contains every site with \(|X_{ii}|>1\) or some \(|W_{j,ii}|>1\).

Fix \(a>0,\ 0<\rho<a/8\).
The same exceptional probability bound allows the simultaneous assertion below for all \(z\) in the disk and \(B=M,M^*\).
Impose the tests
\[
                \|X^\circ\|\le n^2,\qquad
                       s_{\min}(M_{T,T})\ge e^{-\rho n} ,               \tag{1}
\]
where the circle means removal of the diagonal, and the second test is vacuous on \(T=\varnothing\).
For either \(s=1,2\), let \(Z\) be an \(n\)-by-\(s\) matrix with
\[
         e^{-\rho n}\le s_{\min}(Z)\le\|Z\|\le e^{\rho n},
                    \qquad \|BZ\|\le e^{-an}.                            \tag{2}
\]
Then for some invertible \(s\)-square \(C\) with \(\|C\|,\|C^{-1}\|\le e^{4\rho n}\), the rows \(t_i\) of \(ZC\) obey
\[
 \begin{split}
       \max_{i\notin T}\|t_i\|&\le n^L,\qquad
       \#\{i\notin T:\|t_i\|>L\}\le\kappa n,\\
       \#\{i\notin T:|t_i u|<c\}&\le\kappa n\qquad
                                               (\|u\|=1,\ u\in\mathbb C^s).
 \end{split}                                                           \tag{3}
\]
Here \(L<\infty,\ c>0\) are fixed independently of \(n,z,Z\).
One can use Borel choices for \(C\) with Borel input data.
No bound in (3) is needed on \(T\).
The tests in (1) are hypotheses, with no assertion of exponential probabilities for their failure.
In particular the columns can be chosen using all edges without changing the data requirements on \(T\).
This result concerns the [two-column tests](Yin_C_F0430_v1.md#statement) in [F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg).

<a id="proof"></a>
## Exterior control from the reserved rows

Include the stated diagonal sites in the initial set of the [reserved-row construction](Yin_C_F0416_v1.md#choice).
Their number is at most \(m/2\) with exponentially small failure.
Indeed at each site this event requires a fixed positive diagonal cutoff in at least one color, so the expected count is \(o(n)\), with independent site indicators.
Take the first range of the construction at the fixed fractions \(\sigma,\theta\).
In this use (6) there has exponentially small failure.
To check the rate, the copied-row estimate from those rows costs \(\exp(-c_0\sigma n)\) per pattern against \(\exp(O_g(\theta\log(1/\theta))n)\) patterns and supports.
The [uniform leakage estimate](Yin_C_F0399_v1.md#proof) costs exponentially small failure at the fixed exceptional fraction used there, and the subsequent Gaussian witness and enlargement are deterministic implications.
The inequality itself tests only rows in \(A\) and the chosen sites use no other edges.
It holds simultaneously for arbitrary vectors in each color.

For \(v=Z u\), \(u\in\mathbb C^s\), let \(b_l(v)\) denote the decreasing list of \(|v_i|\) for \(i\notin T\).
Put
\[
                F_l(v)=\sum_{i>l} b_i(v)^2+e^{-2an}\|u\|^2 .
\]
Use the largest \(l\) of these sites in the exterior inequality, applying it to the color vectors \(c_j v\) for \(M\), and \(\bar c_j v\) for \(M^*\).
The stacked coordinate norms equal \(|v_i|\).
Outside \(T\) and these sites the output of the sum of the zero-diagonal matrices is \(Bv\) minus the corresponding diagonal applied to \(v\).
The diagonal is bounded there by \(1+R\).
It follows for both choices that
\[
        l b_l(v)^2\le C_0 F_l(v),\qquad
          F_{l-1}(v)\le(1+C_0/l)F_l(v)\qquad(1\le l\le m),              \tag{4}
\]
with a fixed \(C_0\).

From (1) on the rows in \(T\),
\[
                   \|v_T\|\le e^{\rho n}
                          (e^{-an}\|u\|+n^2\|v_{T^c}\|).
\]
Together with (2), this gives \(\|v_{T^c}\|\ge e^{-2\rho n}\|u\|/(2n^2)\) for all large \(n\).
The empty-set case follows directly.
Iterating (4) from zero to \(m\) costs at most a fixed power of \(n\).
Thus, for some fixed \(C_1\), if
\[
                   t(v)=\Big(\sum_{l>m} b_l(v)^2\Big)^{1/2},
\]
then uniformly
\[
             e^{-3\rho n}\|u\|\le t(v)\le e^{\rho n}\|u\|,
                  \qquad \|v_{T^c}\|\le n^{C_1}t(v) .                 \tag{5}
\]
Indeed \(F_m(v)\ge n^{-C_0}e^{-C_0} F_0(v)\), and the residual term is negligible compared with this lower bound for nonzero \(u\).
Using (4) only from \(\lfloor m/2\rfloor\) to \(m\) gives
\[
       \sum_{l>\lfloor m/2\rfloor}b_l(v)^2\le C_2 t(v)^2,\qquad
                              b_m(v)\le C_2 t(v)/\sqrt n               \tag{6}
\]
after enlarging \(C_2\).

<a id="basis"></a>
## Balancing the trimmed norms

Take \(u_1,\ldots,u_s\) with \(t(Zu_j)\le1\) and determinant in modulus at least half the maximum possible under those constraints.
The feasible set in each column is compact by (5), contains a ball and is the closure of its interior by continuity and homogeneity.
Thus the maximum is positive, and one can use a countable dense search with strict inequalities and more than half the supremum for Borel choices.
Write \(H\) for the matrix of these columns.
Replacing one column by a vector \(u\) with \(t(Zu)\le1\) gives
\[
                  \|H^{-1}u\|_\infty\le2t(Zu)
\]
by Cramer's rule and rescaling, valid for every \(u\).
Consequently
\[
                  \|H\|\le\sqrt2 e^{3\rho n},\qquad
                  \|H^{-1}\|\le 2\sqrt2 e^{\rho n}.
\]
Use \(C=\sqrt n H\).
For all unit \(w\in\mathbb C^s\), putting \(v=ZH w\), one has
\[
                  (2\sqrt2)^{-1}\le t(v)\le \sqrt{2C_2}.
\]
For the upper bound remove the union of the first \(\lfloor m/2\rfloor\) sites outside \(T\) for each of the at most two columns of \(ZH\).
This uses at most \(m\) sites, and (6) bounds the remaining squared norm for each column.
The lower bound follows from the replacement estimate.
No triangle inequality for \(t\) is required.
Equation (5) now gives the polynomial bound in (3).
Applying the second part of (6) to the individual columns, outside at most \(2m\) further sites the row norms after multiplication by \(\sqrt n\) are bounded by a fixed constant.

<a id="spread"></a>
## Every linear combination

Use the [positive-fraction estimate](Yin_C_F0428_v1.md#statement) with permitted small fraction \(\kappa/2\), for the compact family of scalar tuples for \(M\) and \(M^*\) in the disk.
The nonzero noise gives both coefficient hypotheses.
Take \(\theta\) small enough at the outset that \(3m\) is within its exceptional allowance and \(2m\le\kappa n/2\).
For each unit \(w\), remove \(T\) and the \(m\) largest remaining sites for \(v=ZH w\).
The remaining norm equals \(t(v)\), and the normalized remaining coordinates are bounded by \(C_2/\sqrt n\).
Also \(\|Bv\|/t(v)\to0\) uniformly by (2) and the norm bound for \(H\).
The positive-fraction estimate allows arbitrary values of the full \(v/t(v)\) on the removed sites.
It proves (3) after choosing \(c\) small enough, using \(t(v)\ge(2\sqrt2)^{-1}\).
Finally increase \(L\) to accommodate both upper bounds.

## Current assessment

[Selected decision](#decision-basis-reviewed)

## Assessment history

### Decision basis-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T19:46 |
| status | open |
| reason | The reserved rows control trimmed norms, and a determinant-maximizing basis balances all linear combinations before the uniform visibility test. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Coordinate normalization](#statement) | One or two columns with either orientation, under the specified tests. |
| argument | [Reserved rows](#proof) | Full proof starting with the exponential statement at fixed fractions and the exterior recurrence. |
| support | [Balanced basis](#basis) | Trimming, determinant maximization and Borel choices. |
| support | [All combinations](#spread) | Order of choices for the positive-fraction test. |
| dependency | [Independent Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Array hypotheses. |
| dependency | [Two-column tests](Yin_C_F0430_v1.md#statement) | Intended application only. No graph result is used in the estimates. |
| dependency | [F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Task scope. |
| dependency | [Reserved-row construction](Yin_C_F0416_v1.md#choice) | Reserved-row construction up to its first fixed fraction, including simultaneous testing of all color vectors. |
| dependency | [Uniform leakage estimate](Yin_C_F0399_v1.md#proof) | Exponentially small failure at fixed fractions for the clipped output bound. |
| dependency | [Positive-fraction estimate](Yin_C_F0428_v1.md#statement) | Uniformity over tuples, exceptional sites and capped restrictions. |

### Decision basis-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T19:51 |
| status | proved |
| reason | Reserved rows fix the exceptional sites without seeing ordinary edges. Independent inspection confirms the trimmed norm comparison and the common change of basis for both columns. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Coordinate normalization](#statement) | One or two columns with either orientation, under the specified tests. |
| argument | [Reserved rows](#proof) | Full proof starting with the exponential statement at fixed fractions and the exterior recurrence. |
| support | [Balanced basis](#basis) | Trimming, determinant maximization and Borel choices. |
| support | [All combinations](#spread) | Order of choices for the positive-fraction test. |
| dependency | [Independent Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Array hypotheses. |
| dependency | [Two-column tests](Yin_C_F0430_v1.md#statement) | Intended application only. No graph result is used in the estimates. |
| dependency | [F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Task scope. |
| dependency | [Reserved-row construction](Yin_C_F0416_v1.md#choice) | Reserved-row construction up to its first fixed fraction, including simultaneous testing of all color vectors. |
| dependency | [Uniform leakage estimate](Yin_C_F0399_v1.md#proof) | Exponentially small failure at fixed fractions for the clipped output bound. |
| dependency | [Positive-fraction estimate](Yin_C_F0428_v1.md#statement) | Uniformity over tuples, exceptional sites and capped restrictions. |
| review | [Independent review](../audits/reviews/Yin_R_F0436_v1.md#finding) | Coordinate bounds for both orientations given the extra norm and principal tests. |
