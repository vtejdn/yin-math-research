---
author: Yin
---

# Observing an entire polynomial by prescribing only linear differences

<a id="statement"></a>
## Directions at the scale of the actual observations

In the [two orientations of a Wigner pencil](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) the positive differences in two lists of observations can agree up to a very small error.
This argument uses two kinds of linear prescriptions, one for equal outputs and one for the much smaller discrepancy.
It uses no polynomial lower bound on both lists together.
The angular comparison below is needed only at the points where a direction is tested.
The [common prescription on a truncated frame](Yin_C_F0580_v1.md#statement) is a related test.

Fix positive integers \(r,b,R,s\) with \(b\le R\), a nonnegative integer \(d\) and a positive integer \(m\).
Use \(p\) Boolean axes \(x\) and let \(E\) be the space of functions of degree at most \(2d+1\) on their cube, with the Euclidean norm of the square-free coefficients.
Thus evaluation and coefficient norms are equivalent with constants allowed to depend on \(p\).
Take a common \(m\)-vector \(S(x)\) of polynomials of degree at most two and \(2r\) common matrices \(U_a(x),V_a(x):\mathbb C^s\to\mathbb C^R\), \(1\le a\le r\), polynomial in \(S(x)\) of degree at most \(d\).
At each site \(i\) of a set \(\mathcal I\subseteq[n]\) take two \(r\)-by-\(R\) affine matrices \(F_i(x),G_i(x)\) whose linear parts vanish in the last \(R-b\) columns.
The first \(b\) coordinates are called active, with restriction \(\pi_b\).
Set
\[
           (T_i c)(x)=\sum_{a=1}^r\big[(F_i(x))_{a,:}U_a(x)c+
                                 (G_i(x))_{a,:}V_a(x)c\big],
           \qquad T_i:\mathbb C^s\to E.
\]
Write \(F_i^+,G_i^+\) for the linear parts restricted to the active columns.

Let \(h\ge1\) be an integer, \(K\ge1,\ 0<e\le1,\ 0\le\zeta\le1\), and \(0<\eta<1\).
Assume the following two tests.

1. For **every** fixed subspace of the axes of dimension at least \(h\), off fewer than \(\eta n\) sites in \(\mathcal I\), the map
\[
                       y\longmapsto (F_i^+(y),G_i^+(y))
\]
   on that subspace attains
\[
                       (W,W),\qquad(\zeta W,0),\qquad(0,\zeta W)        \tag{1}
\]
   at arguments of norm at most \(K\), for each \(r\)-by-\(b\) matrix unit \(W\).
   The exceptions can depend on the subspace, which is common to the tested sites.
2. On every corner and for every \(i\in\mathcal I,\ c\in\mathbb C^s\),
\[
 \begin{split}
      |(T_i c)(x)|&\le K\big(\|C(x)c\|+e\|c\|\big),\\
       C(x)c&=\big(\pi_b(U_a+V_a)c,\ \zeta\pi_b U_a c,\
                                \zeta\pi_b V_a c\big)_{a=1}^r ,
 \end{split}                                                           \tag{2}
\]
   suppressing \(x\) on the last line.

Use
\[
      L_i=\bigwedge_{j=1}^s(T_i e_j,e e_j),\qquad
       \Gamma_i=\|L_i\|>0,\qquad
               B_i P=L_i\wedge(P,0)\qquad(P\in E) ,
\]
where \(e_j\) are the coordinate columns of \(\mathbb C^s\).
There is an integer \(C_0\) depending only on \(m,r,b,R,d\) such that, for \(p\ge C_0(h+C_0)\), the following bounds hold with a constant \(C_1\) also allowed to depend on \(p,s\).
\[
 \begin{split}
          &\|B_i\|\le\Gamma_i,\qquad
       \|B_i(T_i c+z)\|\le\Gamma_i(\|z\|+e\|c\|),\\
          &\|B_i P\|\ge\Gamma_i/(C_1 K^2)
       \quad\text{off at most }C_0\eta n+1\text{ sites for each unit }P\in E .
 \end{split}                                                           \tag{3}
\]
The two upper bounds hold everywhere for arbitrary matrices \(T_i\), even without (1)–(2).
In particular no comparison between determinants at different sites is required.

The [analytic form](#analytic) gives one polynomial row per site for the [marked observation test](Yin_C_F0522_v1.md#statement).
For that test and the [ordered packet selection](Yin_C_F0523_v1.md#selection), the [order of constants](#fractions) below permits fixing \(\eta\) before \(h,p\) when \(m\), the degree \(d\) and matrix sizes are prescribed.
We give both assertions as part of the result.

<a id="argument"></a>
## Comparing two approximations at a single corner

The upper bounds follow by taking the norm after wedging and by subtracting \((T_i c,e c)\) inside the last slot.
For the lower bound we use the identity
\[
        \Gamma_i^{-1}\|B_i P\|
                    =\inf_c\big(\|P-T_i c\|^2+e^2\|c\|^2\big)^{1/2}
\]
by orthogonal projection off the augmented columns.

Take a unit \(P\) and a corner \(x_*\) maximizing \(|P|\), which there has a fixed positive lower bound.
Suppose one site \(i_0\) admits an approximation \(T_{i_0} c_0\) giving this infimum below \(\rho\).
For any other such site \(i\) using \(c\), the difference \(T_i c-T_{i_0}c_0\) has norm below \(2\rho\).
Reverse axes to place \(x_*\) at zero.
This operation preserves corner norms and replaces positive linear coefficients by signed ones for the affine lists.
Write the recentered \(S\) as a constant, a linear vector and a square-free homogeneous quadratic vector.

Apply the [Boolean first derivative estimate](Yin_C_F0570_v1.md#statement) to the difference.
Use \(m\) quadratic entries and at most \(m+4rR\) linear entries from \(S\) and the two pairs of affine lists.
The weighted degree bound is \(2d+1\).
The estimate gives an excluded list of at most \(2dm\) linear forms determined by the common quadratic entries, and at most \(M\) further coordinate deletions, with \(M\) fixed before \(h,p\).
Enlarge the list of excluded forms by the \(m\) linear entries of \(S\) and the at most \(2rb\) nontrivial linear entries of the pair at \(i_0\).
These choices are independent of \(i\).
The coordinate deletions may depend on \(i\).
They leave the derivative bound on the resulting kernel unchanged.

Take \(M+1\) disjoint groups of axes of size at least \(h+(2d+1)m+2rb\), using \(C_0\) large enough.
On each group impose the common list and use (1) on the resulting subspace with the recentering signs transferred to its coordinates.
Except at fewer than \((M+1)\eta n\) sites these prescriptions are available for every group.
At least one group avoids all deletions for the current site.
On its kernel the derivative takes just the linear variation of \(F_i,G_i\), multiplying the values of \(U_a,V_a\) at \(x_*\).
Indeed the quadratic arguments have no first variation, the linear entries of \(S\) vanish on that kernel, and the remaining variations from \(i_0\) have also been excluded.
Thus prescribing each of (1) there gives
\[
                        \|C(x_*)c\|\le C K\rho .
\]
This bound holds for every indicated approximation at that site, even when the deleted axes depend on its coefficients.
Together with \(e\|c\|<\rho\) and (2) we have
\[
                         |P(x_*)|\le C' K^2 \rho .
\]
This is impossible for \(\rho=1/(C_1K^2)\) with \(C_1\) sufficiently large.
If the initial site did not exist the assertion is immediate.
Taking \(C_0\ge M+1\) proves (3).
The same proof uses (1) on only \(M+1\) common subspaces for this \(P\) once the comparison site is chosen.
The simultaneous hypothesis on (1) allows this choice to depend on \(P\) and all the data.

<a id="analytic"></a>
## A scalar row on each finer disk

Take the preceding fixed data dimensions and work on a disk \(D\) in one of the [regular algebraic charts](Yin_C_F0492_v1.md#statement), with its double in the chart.
Suppose \(T_i\) have entries polynomial of degree \(O(n)\) in the fixed field generators, and \(e\) is fixed on the disk.
The other hypotheses in the statement are needed only on a measurable set \(H\subseteq D\) of points where all the tests hold, with a common upper bound \(K\) satisfying \(\log K=O(n)\).
All data determining the finite tests are measurable.
One may use a fixed subset \(\mathcal I\) and use only its centers, counting all omitted indices separately.
Put \(g_0=n/(\log n)^6\).
Use a bounded-overlap grid of disks \(E_0\) of relative radius \(n^{-1/100}\) with \(E_0^+=n^{2/2500} E_0\subseteq D\).
Write
\[
                       G_{i,E_0}=\sup_{E_0^+}\Gamma_i
\]
on each grid disk.
Fix any \(0<\kappa<1\) and use \(C_0\eta<\kappa/8\).

On each such disk there are scalar rows \(a_i^{\mathsf T}\), polynomial of degree \(O(n)\) in the same generators, such that
\[
       |a_i^{\mathsf T}(T_i c+z)|
                       \le C K^2\big(\|z\|+e\|c\|\big)                \tag{4}
\]
everywhere on \(E_0^+\).
On \(H\cap E_0\), apart from sets of total area \(o(|D|)\) summed over these disks, each unit \(P\in E\) has \(|a_i^{\mathsf T}P|>e^{-g_0/2}\) off fewer than \(\kappa n\) of the sites in \(\mathcal I\).
No growth restriction is imposed on the coefficients of the polynomials, nor any positive lower bound independent of \(n\) on \(e\).

Indeed apply the [local oscillation estimate](Yin_C_F0500_v1.md#oscillation) on \(D\) with relative radius \(3n^{-1/100+2/2500}\) at each site to the polynomial vector \(L_i\).
The integral of the upper log oscillation divided by \(g_0|D|\) is \(O((\log n)^6 n^{-1/200+1/2500})=o(1)\) uniformly.
By averaging over sites and Markov's inequality, outside area \(o(|D|)\), at all but fewer than \(\kappa n/8\) sites we have \(G_{i,E_0}\le e^{g_0/16}\Gamma_i\) for **every** grid disk containing the point.
Bounded overlap permits the asserted summed loss.

For each disk use independent random rows \(\omega_i^{\mathsf T}\) of independent uniform real entries in \([0,1]\) on the exterior coordinates and set
\[
                        a_i^{\mathsf T}=C_1K^2 G_{i,E_0}^{-1}\omega_i^{\mathsf T}B_i .
\]
This gives (4) and \(\|a_i\|\le C K^2\) by (3), for every choice.
At each passing point and fixed unit \(P\), the lower bound in (3) and the oscillation estimate show that before random contraction the vector has norm at least \(e^{-g_0/16}\) outside at most \(\kappa n/4+1\) sites.
On any of the other sites condition on all terms of the contraction except one with largest coefficient modulus.
By the length of an interval, the probability of modulus at most \(e^{-g_0/4}\) is at most \(C e^{-3g_0/16}\).
Thus the chance of at least \(\lceil\kappa n/4\rceil\) additional failures is at most
\[
                 2^n(C e^{-3g_0/16})^{\lceil\kappa n/4\rceil}.
\]
Test a net on the unit sphere of mesh \(e^{-g_0/4}/(2 C K^2)\).
Its log cardinality is \(O(1+g_0+\log K)=O(n)\), absorbed by this estimate for the fixed dimensions.
The upper norm bound extends the result to every unit \(P\), using \(\tfrac12 e^{-g_0/4}>e^{-g_0/2}\) eventually.
Integration over passing points gives a deterministic choice of all rows with the stated total exceptional area.
They may be chosen after all data for a member are fixed.
The rows themselves use only the analytic columns of \(T_i\), the scalar \(e\) and constant coefficients on each disk.
This proves the analytic assertion.

<a id="cofactor"></a>
## Using a changing column combination

For example take the [rank-one cofactor](Yin_C_F0576_v1.md#columns)
\[
                     A(x)=a(x) h(x) h'(x)^{\mathsf T}
\]
polynomial in the central \(S\) of the statement.
Assume the factors are uniformly bounded by \(K_0\ge1\) and the same is true of the two lists \(F_i,G_i\).
Take \(c=(v_a,v'_a)_{a=1}^r\) independent on each row, and
\[
                         U_a c=A v_a,\qquad V_a c=A^{\mathsf T}v'_a .
\]
A common scalar factor polynomial in \(S\) can be included in \(A\).
With \(K\) enlarged by a fixed polynomial in \(K_0\), (2) holds in either case below.

* If \(h_j=h'_l=1,\ h_l=h'_j=0\) at two different active positions, the active sum controls both scalar coefficients of \(h,h'\) separately.
* If \(h_j=h'_j=1\) at one active position, suppose at each site and corner
\[
            \|F_i h-G_i h'\|
                    \le K_0\big(\|\pi_b(h-h')\|+\zeta+e\big).
\]
  For two scalar coefficients \(u,v\) from \(A v_a=u h,\ A^{\mathsf T}v'_a=v h'\), the active sum controls \(u+v\), and hence \(v\,\pi_b(h-h')\) up to a factor \(1+K_0\).
  The remaining terms of \(C(x)c\) control \(\zeta v\) by the active coordinate one.
  Also \(|v|\le K_0^2\|v'_a\|\), which handles the \(e\) term.
  This proves (2) by writing the oriented sum as \((u+v) F_i h-v(F_i h-G_i h')\) and reading row \(a\).

More generally multiply the observed columns by any fixed number of scalar functions \(b_l(x)\) polynomial in \(S\), each bounded by \(K_0\) on the corners, summing the products.
Use a separate \(c_l\) for each term and replace \(U_a c,V_a c\) by
\[
           A\sum_l b_l(x)v_{a,l},\qquad A^{\mathsf T}\sum_l b_l(x)v'_{a,l}.
\]
The same proof at that corner uses just these two sums of coefficient columns, with the extra fixed cost in the \(e\) term.
Use the increased fixed degree and number of columns in (1)–(4).
In particular with \(h_j=h'_j=1\), if a sum of two observed matrices has the form
\[
                     u h'^{\mathsf T}+v h^{\mathsf T}
\]
on the active columns, combining columns \(l,j\) with coefficients \(p,-p h_l\) isolates \(p(h'_l-h_l)u\).
Use \(p,-p h'_l\) to isolate the other term.
It suffices that \(p,p h_l,p h'_l\) are the indicated bounded polynomials.
This isolates the two terms at every corner, without assuming that their leaf weights agree.
The nonzero size of the surviving factor at the corner used for recovery must be checked separately.

<a id="fractions"></a>
## Prescribing the fractions before the widths

In the ordered packet selection take a fixed fraction \(s_0\) of centers.
One may take the required lower bound on the number of ordered marks to be \(s_0 n b_n/1000\) irrespective of the fixed failure exponent, with a larger fixed packet length \(k\) if necessary.
Here \(b_n/n\) is the mark probability.
The pool of leaves may have size at most \(n^\xi\) for any fixed \(0<\xi<1\).
Each individual difference uses at most \(2k\) other positions as in that selection.
No joint replacement of different distinguished positions is asserted.

To prove this use the one-part, one-packet case of the [word construction](Yin_C_F0497_v1.md#fiber).
In its [cell argument](Yin_C_F0497_v1.md#cell) increase \(k\) so that \(k>2(A+2+\gamma)/\gamma+2\) in that notation.
Every cell has at least \(k/2\) free positions.
Use each of them as a distinguished position for a **separate** pair of replacements.
The marginal and two upper-tail failures have total mass \(O(k n^{-\gamma})=o(1)\) by a union bound.
Given a surviving base word, draw the pair of replacements independently for each such position by the same conditional laws.
Record all new symbols, omitting the retained distinguished symbol in the first choice of each pair.
There are at most \(2k^2\) recorded coordinates.
The bound \(n^{-(1-4\gamma)r'}\) for any specified \(r'\) coordinates follows within a draw as there and across different draws by conditional independence.
The additional collision restrictions among all new symbols and against base symbols lose \(o(1)\) by the same estimates.
Only one pair at a time is used and all replacements belong to the same cell with the required order.
The [common base](Yin_C_F0497_v1.md#base) and [common pool](Yin_C_F0497_v1.md#pool) proofs thus apply unchanged, since the total record length is fixed before the large size limit.
Use \(\gamma<\xi/40\).
The [random labels and degree estimates](Yin_C_F0523_v1.md#packets) remain valid since the number of changes per comparison is unchanged.
At least \(s_0 n/4\) centers in one direction have at least \(b_n/(40k)\) complete packets.
Using at least \(k/2\) positions in each gives at least \(s_0 n b_n/320\) distinguished marks, proving the bound.

Use \(\theta=s_0/1000\) in the marked observation test with its own dimension and menu size.
The fraction \(\kappa\) in the [count of missing coordinates](Yin_C_F0522_v1.md#count) can be chosen from this fraction alone.
Indeed the [word count](Yin_C_F0498_v1.md#words) chooses \(\beta=1/(2M)\) from the exponential rate alone.
The fixed dimension and polynomial degree affect only when the log monomial count is negligible compared with the word length.
The [subsequent sampling](Yin_C_F0522_v1.md#bases) uses one direction per center, so the count hypothesis there holds eventually for each resulting fixed dimension and menu exponent once \(b_n\to\infty\).
Thus one may fix \(\kappa\), then \(\eta\) in (1), then \(h,p\) and all resulting fixed exponents.
The finite data of each experiment still have to be fixed before taking its large size limit.

## Current assessment

[Selected decision](#decision-observations-reviewed)

## Assessment history

### Decision observations-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T10:11 |
| status | open |
| reason | An approximation at one site can be subtracted from all others at one common corner. The derivative then estimates the full observed value, with no division by the discrepancy scale. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Observation test](#statement) | All bounds and quantifiers in (1)–(3) with the analytic use, cofactor cases and order of choices below. |
| argument | [Single corner](#argument) | Whole proof beginning with the comparison of two approximations and the common exclusions. |
| support | [Analytic rows](#analytic) | Site-dependent volume scales, random scalar rows, area and uniformity. |
| support | [Cofactors](#cofactor) | Inactive columns, angular estimate and changing column combinations. |
| support | [Ordered marks](#fractions) | Fraction independent of the width, number of changes, pool size and order of constants. |
| support | [two orientations of a Wigner pencil](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Scope of the planar problem. |
| dependency | [common prescription on a truncated frame](Yin_C_F0580_v1.md#statement) | Related two-list estimate with residual error. |
| dependency | [marked observation test](Yin_C_F0522_v1.md#statement) | Analytic marked-direction requirement. |
| dependency | [ordered packet selection](Yin_C_F0523_v1.md#selection) | Ordered comparisons with a pool of leaves. |
| dependency | [Boolean first derivative estimate](Yin_C_F0570_v1.md#statement) | Uniform derivative, exclusions and bounded deletions. |
| dependency | [regular algebraic charts](Yin_C_F0492_v1.md#statement) | Analytic coefficient convention. |
| dependency | [local oscillation estimate](Yin_C_F0500_v1.md#oscillation) | Area loss for each polynomial vector on finer disks. |
| dependency | [rank-one cofactor](Yin_C_F0576_v1.md#columns) | The form of the gradient and its two active components. |
| dependency | [word construction](Yin_C_F0497_v1.md#fiber) | One-part, one-packet experiment. |
| dependency | [cell argument](Yin_C_F0497_v1.md#cell) | Simultaneous use of free distinguished positions. |
| dependency | [common base](Yin_C_F0497_v1.md#base) | Laws of records on all groups. |
| dependency | [common pool](Yin_C_F0497_v1.md#pool) | One pool hitting the replacement records. |
| dependency | [random labels and degree estimates](Yin_C_F0523_v1.md#packets) | Probability and cross-edge counts. |
| dependency | [count of missing coordinates](Yin_C_F0522_v1.md#count) | Choosing the site loss from the mark fraction. |
| dependency | [word count](Yin_C_F0498_v1.md#words) | Parameter-independent fraction in the polynomial product count. |
| dependency | [subsequent sampling](Yin_C_F0522_v1.md#bases) | Direction count with one functional per center. |

### Decision observations-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T10:21 |
| status | proved |
| reason | The single-corner comparison removes the approximation at a reference site. The independent review confirms the relative exterior bound, analytic rows and a mark fraction chosen before the widths. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Observation test](#statement) | All bounds and quantifiers in (1)–(3) with the analytic use, cofactor cases and order of choices below. |
| argument | [Single corner](#argument) | Whole proof beginning with the comparison of two approximations and the common exclusions. |
| support | [Analytic rows](#analytic) | Site-dependent volume scales, random scalar rows, area and uniformity. |
| support | [Cofactors](#cofactor) | Inactive columns, angular estimate and changing column combinations. |
| support | [Ordered marks](#fractions) | Fraction independent of the width, number of changes, pool size and order of constants. |
| support | [two orientations of a Wigner pencil](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Scope of the planar problem. |
| dependency | [common prescription on a truncated frame](Yin_C_F0580_v1.md#statement) | Related two-list estimate with residual error. |
| dependency | [marked observation test](Yin_C_F0522_v1.md#statement) | Analytic marked-direction requirement. |
| dependency | [ordered packet selection](Yin_C_F0523_v1.md#selection) | Ordered comparisons with a pool of leaves. |
| dependency | [Boolean first derivative estimate](Yin_C_F0570_v1.md#statement) | Uniform derivative, exclusions and bounded deletions. |
| dependency | [regular algebraic charts](Yin_C_F0492_v1.md#statement) | Analytic coefficient convention. |
| dependency | [local oscillation estimate](Yin_C_F0500_v1.md#oscillation) | Area loss for each polynomial vector on finer disks. |
| dependency | [rank-one cofactor](Yin_C_F0576_v1.md#columns) | The form of the gradient and its two active components. |
| dependency | [word construction](Yin_C_F0497_v1.md#fiber) | One-part, one-packet experiment. |
| dependency | [cell argument](Yin_C_F0497_v1.md#cell) | Simultaneous use of free distinguished positions. |
| dependency | [common base](Yin_C_F0497_v1.md#base) | Laws of records on all groups. |
| dependency | [common pool](Yin_C_F0497_v1.md#pool) | One pool hitting the replacement records. |
| dependency | [random labels and degree estimates](Yin_C_F0523_v1.md#packets) | Probability and cross-edge counts. |
| dependency | [count of missing coordinates](Yin_C_F0522_v1.md#count) | Choosing the site loss from the mark fraction. |
| dependency | [word count](Yin_C_F0498_v1.md#words) | Parameter-independent fraction in the polynomial product count. |
| dependency | [subsequent sampling](Yin_C_F0522_v1.md#bases) | Direction count with one functional per center. |
| review | [Independent review](../audits/reviews/Yin_R_F0588_v1.md#finding) | Independent review of the derivative at a common corner, analytic observations and the order of the mark fractions. |
