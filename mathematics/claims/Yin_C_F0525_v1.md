---
author: Yin
---

# Isolated first loss and the phase of a rank-one noise

<a id="statement"></a>
## A necessary phase relation and an unconditional case

Use the [normalized tuple, arrays, inverses and singular bases](Yin_C_F0524_v1.md#statement) with \(A_d=e_1e_1^{\mathsf T}\).
Let \(X=W_d^\circ\) denote that input with its diagonal removed.
For \(|p_i|=1\) and \(P_p=\operatorname{diag}(p_i)\), put
\[
      E_n(p)=\frac1n\mathbb E\|X^{\mathsf T}P_p+P_p X\|_{\rm HS}^2 .
\]
Fix any deterministic minimizing phases \(p^{(n)}\).
Use arbitrary coupling across sizes.
Write \(y=y_1,\ \widetilde y=\widetilde y_1\).
Fix \(a>0,\ 0<\tau<a/10,\ 0<\zeta<1/10,\ \epsilon>0\).
Off a finite set of base points depending on these fixed tests, take any compact region of regular evaluations on all sheets.

Almost surely eventually, on the sizes in use, there are level-independent spaces \(V,\widetilde V\) of dimension at most \(\epsilon n\) each in the ordinary coordinates such that outside a set of base area \(o(1)\) the following holds.
Whenever \(\ell_1\ge 2\ell_2+2an\), either
\[
       \operatorname{dist}(y,V),\quad\operatorname{dist}(\widetilde y,\widetilde V)
                                          \le e^{-\ell_1/2+\tau n},     \tag{1}
\]
or \(E_n(p^{(n)})<\zeta\) and for some nonzero scalar \(\mu\),
\[
             \left|\mu\frac{\widetilde y_{i1}}{y_{i1}}-p^{(n)}_i\right|
                            <\zeta \quad\text{except on at most }\zeta n
                                  \text{ ordinary sites}.             \tag{2}
\]
Zero denominators count as exceptions.
The alternatives may depend on the level.
For a single fixed regular point the same result holds there, with spaces allowed to depend on the point and no exceptional area.
In particular on sizes with \(E_n(p^{(n)})\ge\zeta\) one has (1) unconditionally in the stated range.
The question here is [almost-sure Brown convergence](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg).

<a id="failure"></a>
## A disk failure at a specified point

Use the [regular grid, heights and good points](Yin_C_F0524_v1.md#heights), including the choice of \(g,w,D,D_1,D^+\).
For one chart consider disks with at least \(1-b^{-60}\) relative area good and
\[
               t=v_1-v_0,\qquad h_2=(v_2-v_1)^+,\qquad
                                  t\ge 2h_2+an .                       \tag{3}
\]
These include all disks needed at good points of the stated gap by (4) there.
At good points of such disks the first directions are simple and
\[
       |\ell_1-t|,\ |\ell_2-h_2|\le3w,\qquad
                  s_1/s_2\le e^{-t+h_2+6w}.
\]
For each orientation test whether its first unit direction, on good points of relative area at least \(1-1/b\) of the entire disk, is at distance at most \(e^{-t/2+\tau n/2}\) from
\[
                (\mathbb C^q)^{S_*}+U,\qquad \dim U\le n^{1/5}.
\]
Use a fixed union \(S_*\) of the [ordinary recovery sets](Yin_C_F0523_v1.md#statement) for that orientation and chart at the finitely many fractions chosen below.
Take their site allowances sufficiently small that these coordinate dimensions summed over charts are at most \(\epsilon n/2\).
Use rational complex columns for \(U\), sufficient with strict slack for an arbitrary additional space, first projecting off the coordinate space.
Failure means one or both orientations fail the test.

Fix a deterministic \(z_0\in D\).
Consider the event of (3), field invertibility as required, failure on the disk, \(z_0\) good and failure there of the second alternative in the statement (including its energy requirement).
Intersect with the array tests, including the site size and force tests, specified below.
All these are Borel in the original arrays, by the cited constructions, Borel singular bases and area integration.
Existence in (2) uses only a countable dense set of nonzero scalars because the inequalities are strict.
We prove a bound \(n^{-6}\) on this event uniformly for \(D,z_0\) in use.
The argument extends the [ordered cube method for a scalar resolvent](Yin_C_F0474_v1.md#proof) to all channels of this pencil.

<a id="constants"></a>
## Ordered marks and fixed tolerances

Take the [independent marks and cut tests](Yin_C_F0441_v1.md#statement) in color \(d\) with coefficient one.
At \(z_0\) call \(i\in O\) regular if \(|y_{i1}|,|\widetilde y_{i1}|\ge e^{-b^4}\).
Use \(R_i=\widetilde y_{i1}/y_{i1}\) there and one on all remaining sites of \([n]\).
There are \(0<\beta<1\) and finitely many fixed cut and energy tests such that on their success, failure of the second alternative forces at least \(\beta b_n n\) ordered marks \(i\to l\) with
\[
                     |1+R_l d_{li}/(R_i d_{il})|>\beta,              \tag{4}
\]
provided fewer than \(\zeta n/4\) ordinary sites are irregular.
Indeed the [comparison with the deterministic minimizer](Yin_C_F0441_v1.md#comparison) applies to any sequence of configurations eventually meeting all fixed rational tests, using the median of \(|R_i|\), the cut bounds and then the phase energies.
If no such finite choice sufficed for large \(n\), use increasing sizes testing the first \(j\) rational fractions with thresholds \(\beta=1/j\).
The comparison then gives energy tending to zero and errors tending to zero off \(o(n)\) sites for the extended ratios, contradicting failure on the regular sites after allowing the irregular ones.

Take
\[
   0<\delta<\min(a,\tau)/100,\quad m=1000,\quad B_0=10,\quad
     k>4\cdot 2^m(B_0+4),\qquad B_*=(B_0+4)2^m
\]
with integral \(k\).
Choose \(0<\rho<1/100\) so small that
\[
                 12k\sqrt\rho<10^{-3},\qquad
                          \sqrt\rho<\beta/200 .
\]
Use the [ordered alternatives](Yin_C_F0523_v1.md#selection) with \(s=\rho/10\) and \(s=10^{-5}\), each with exponent \(B_*+2\).
Include their finitely many ordinary tests in both orientations with supports up to \(1+2mk\).
Include also visibility with these supports at a fraction so small that the irregular count is below
\(\min(10^{-4},\rho/100,\zeta/4,\beta/200)n\).
This follows for both directions from their unit norms and the bound \(s_1\le e^{-t+3w}\).
All these array tests hold eventually almost surely, even when their failures were given no polynomial probability bound.
Remove the finite base exclusions for them.
Impose the eligible and marked graph estimates also at \(s/100\) for both choices, \(\rho/20\) and \(\beta/40\).
Only the mark representation tests here require subtraction of a failure probability, exponentially small for these fixed fractions.

Suppose the proposed \(n^{-6}\) bound fails along some subsequence.
Use the representation of the arrays on each such size.
After intersecting with all the graph estimates, the event \(\mathcal F\) retains probability at least \(n^{-7}\).
We first give a selection applicable to any subevent \(\mathcal A\subseteq\mathcal F\) of probability at least \(n^{-8}\) on which one can designate at least \(c b_n n\) ordered marks within \(V_0\) per member for a fixed \(c>0\), each with a regular initial site.
Use either choice of \(s\) above.

<a id="cube"></a>
## Deleting just one coordinate at a site

Reveal candidates, other colors, diagonals and marks outside \(V_0\) in the order of the [conditional comparison](Yin_C_F0524_v1.md#columns).
Choose data leaving conditional mass at least \(n^{-B_0}\).
This freezes \(T,H\), the Schur correction and the eligible graph.
Use the [cube retaining designations](Yin_C_F0442_v1.md#statement) on the remaining product law.
We get a central site \(j\) with fixed choices of its star indexed by \(x\in\{0,1\}^m\).
On a set of exterior marks of probability at least \(n^{-B_*}\) under their original law, every corner belongs to \(\mathcal A\), with the changed marks present there designated at that corner.
Thus \(j\) is regular at every corner.
Choose a minimizing corner of \(t\) per exterior member with fixed tie breaks.
Restrict to one choice of this corner, retaining probability at least \(2^{-m}n^{-B_*}\), and reverse axes to put that minimum at zero.
Keep the notation \(t,h_2,v_1\) for this base in each cube, adding a subscript \(x\) for other corners.

In the following single-coordinate formulas, a site subscript means its first channel.
Delete only that channel at \(j\) in forming \(Y\), retaining the \(q-1\) other channels there.
Write
\[
 \begin{split}
   L(x)&=\begin{pmatrix}A&b(x)\\ c(x)&Y\end{pmatrix},
   & b(x)&=b^0+\sum_{p=1}^m x_p b^p,\qquad
     c(x)=c^0+\sum_{p=1}^m x_p c^p,\\
   G&=Y^{-1},\qquad f=-G c,\qquad u=-bG,
   & S(x)&=A-b(x)G c(x).
 \end{split}
\]
Here \(b(x)\) is a row and \(S(x)\) a scalar.
The row and column forms and \(A\) are common across the exterior family since the only changing entries of \(L\) lie in the first channels.
The increments \(b^p,c^p\) have pairwise disjoint site supports \(J_p=J_p^0\sqcup J_p^1\subset V_0\setminus\{j\}\) across axes, with each part nonempty and of size at most \(k\).
Their entries are \(-d_{jl},-d_{lj}\) on \(J_p^0\) and the positive versions on \(J_p^1\).
Use superscripts \(0,p\) also for the coefficients of the affine forms \(f,u\).

<a id="scale"></a>
## The height on a star and the ordered response tests

We spell out the [common scaling argument](Yin_C_F0474_v1.md#scale) for the present minor heights.
By the singular expansion at \(z_0\)
\[
 e^{-v_{1,x}}(\det H)\operatorname{adj} L(x)
       =\alpha_x y(x)\widetilde y(x)^{\mathsf T}
                                      + O(e^{-t_x+h_{2,x}+7w}),
                   \qquad e^{-w}\le|\alpha_x|\le N .
\]
Indeed the leading norm uses the first exterior height, with the maximum entry to norm factor \(N\), and the ratio to the next uses the gap.
The central entry thus has modulus at least \(e^{-2w}\) since \(j\) is regular, and at most one by the definition of the height.
This proves invertibility of \(Y\) at \(z_0\), and all \(v_{1,x}\) lie within \(2w\) of one another by the unchanged central cofactor.
At the base of each exterior member regular at \(i\ne j\), use the same reasoning for the cofactor at \(i\).
It is constant on a fiber of members agreeing off the star of \(i\), since that star changes only its first row and column.
Hence the base heights on this regular part of a fiber are within \(2w\) of one another.

Use \(B=e^{-v_{1,*}}\det H,\ D_*=B\det Y\), taking one such base height throughout a regular fiber, or the member's own base height when working on that member alone.
For every corner on \(D^+\),
\[
 \begin{split}
   |D_*|,\ \|B\operatorname{adj}L(x)\|&\le e^{5w},\qquad
                 |B\det L(x)|\le e^{-t+4w},\\
   \|B\operatorname{adj}Y\|&\le e^{h_2+5w},\qquad
                                     |D_*(z_0)|\ge e^{-4w}.
 \end{split}                                                          \tag{5}
\]
Use \(t_x\ge t\), the height bounds on all corners and the base second exterior height for the minors deleting two coordinates.
All scaled minors are polynomial expressions on the sheet of degree \(O(n)\) by bordering with \(H\).
At \(z_0\) this gives \(\|G\|\le e^{h_2+9w},\ |S(x)|\le e^{-t+8w}\).
Dividing the central column and row of the adjugate by the central entry gives, at all remaining coordinates,
\[
       f_i(x)=y_i(x)/y_j(x)+O(e^{-t/2-an/2+o(n)}),\qquad
       u_i(x)=\widetilde y_i(x)/\widetilde y_j(x)+O(e^{-t/2-an/2+o(n)}).               \tag{6}
\]
Indeed \(-t_x+h_{2,x}\le-t/2-an/2\), and the denominators from regularity at \(j\) cost only \(e^{O(b^4)}\).
The responses have norm at most \(e^{o(n)}\) at \(z_0\), and their first channels at every regular site other than \(j\) have modulus at least \(e^{-o(n)}\).

At the base call a regular \(i\in V_0\setminus\{j\}\) usable if at \(z_0\)
\[
     |G_{ii}|\ge e^{-\delta n}
       \quad\text{or}\quad |f_i^0 u_i^p-u_i^0 f_i^p|\ge e^{-t/2+\delta n}
                                   \quad\text{on at least 13 axes }p .              \tag{7}
\]
We claim there is a retained exterior member with fewer than \(sn\) usable sites.
If every member has at least \(sn\), order by \(t\) and use the [algebraic response labels](Yin_C_F0523_v1.md#labels) on the regular part of each exterior fiber with common scale \(B\).
The changing row and column at \(i\) have constant increments of polynomial norm and zero diagonal.
The common cofactor \(D_*G_{ii}\) is bounded by \(e^{h_2+5w}\le e^{(t-an)/2+5w}\) by (5).
All other bounds there follow from (5) and (6), uniformly over members, including the lower bounds at \(i\).
Thus the [two response inequalities (3)](Yin_C_F0473_v1.md#statement) on \(D_1\) hold for permitted comparisons from usable members, off at most twelve axes per comparison.
Separate irregular members by their own label.

<a id="recovery"></a>
## Recovering the unforced column

On the product law outside the central star the ordered alternatives apply since \(V_0\setminus\{j\}\) inherits the cut estimates, and the failure bound \(n^{-B_*-2}\) is smaller than the retained exterior probability.
Choose one member with the stated alternatives from its usable centers.
For this member take the scale of its own base, changing the quadratic tests from a fiber by a factor at most \(e^{4w}\).
Set
\[
              z^0=\binom{D_*}{D_* f^0},\qquad
                 z^p=\binom{0}{D_* f^p}\quad(1\le p\le m).
\]
They are polynomial expressions of degree \(O(n)\) with norm at most \(2e^{5w}\) on \(D^+\), by taking differences of scaled central adjugate columns.
At \(L=L(0)\) they have
\[
      L z^0=(B\det L)e_j,\qquad
                   (Lz^p)_{\widehat j}=-D_* c^p ,
\]
where the hat deletes one coordinate.
Outside relative area \(O(w/g)\) of \(D\), \(|D_*|\ge e^{-g/8}\) by (5) and submean at \(z_0\) with triple radius.
By the central coordinate and (1) of the ordinary tests,
\[
   \|\alpha z^0+\beta' z^p\|
       \ge |D_*|\max\{|\alpha|,n^{-4}|\beta'|\|c^p\|\} .
\]
The residual is supported on \(\{j\}\cup J_p\), and \(\|c^p\|\ge 1/(3n)\).
Thus the pair has least singular value at least \(e^{-g/4}\) there.

For each supplied mark subtract the first response tests for its two alternatives.
If \(Y_i=D_*(f_i^0,f_i^p)^{\mathsf T}\), the difference on axis \(p\) is exactly the sum of \(Y_i\wedge Y_l\) against the row difference in (3) of the ordered alternatives.
The two tests together lose at most 24 axes, and dividing by the distinguished weight costs at most \(3n\).
The second response tests give the same result with \(u^{\mathsf T}\) and the column difference on the same retained axes.
At least one axis loses at most half the supplied marks by counting.
Use that axis in the [two-column recovery](Yin_C_F0523_v1.md#recovery) with
\(\sigma=t/2-3\delta n\), absorbing the scale and weight losses.
Both orientations meet the wedge tests on \(D_1\) for at least \(\theta n b_n\) marks.
Off the sources the residuals vanish, and the first column has full residual at most \(e^{-t+4w}\).
For the transpose replace \(f^p,c^p\) by \((u^p)^{\mathsf T},(b^p)^{\mathsf T}\) throughout.
Consequently the two first columns in the respective orientations meet the distance bounds \(e^{-t/2+3\delta n+12g}\) off relative area \(O(n^{-\rho'}+w/g)\) with some \(\rho'>0\).
Each needs at most \(n^{3/20}\) additional dimensions beyond the designated axes.

At good points with the lower bound on \(|D_*|\), the normalized first column is within \(e^{-t+h_2+o(n)}\) of the first singular line in its orientation by dividing its residual by \(s_2\) and its norm.
In this last division the norm is at least \(|D_*|\).
Matching unit phases costs at most a further factor two in the line error.
Since \(t-h_2\ge t/2+an/2\) and \(3\delta<\tau/2\), this proves both disk tests with slack on relative area at least \(1-1/b\).
This contradicts failure, proving the selection of a base with fewer than \(sn\) usable sites.

<a id="pairs"></a>
## Choosing the two events of designated marks

Work at \(z_0\) and use the [two-site argument](Yin_C_F0474_v1.md#pairs), detailing the changes in counts and coordinates.
For distinct ordinary sites \(j,i\), call the ordered pair large if
\[
         e^{-v_1}|\det H\det L_{\widehat j\widehat i,\widehat j\widehat i}|
                                                            >e^{-\delta n/2}.         \tag{8}
\]
Again use each member's own height and delete only the first channels.

Suppose the members of \(\mathcal F\) with at least \(\rho n^2\) large pairs have probability at least \(n^{-8}\).
After restricting to regular endpoints in \(V_0\), at least \(\rho n/3\) initial sites have at least \(\rho n/3\) large partners there, by the irregular count and \(|V_0|=n-o(n)\).
Designate every mark from these sites to \(V_0\), giving at least a fixed positive fraction of \(b_n n\) by the cut bound.
Use the selection with \(s=\rho/10\).
At its base the chosen \(j\) has at least \(\rho n/3\) such partners.
Dividing their (8) by the scaled central cofactor of modulus at most one gives \(|G_{ii}|\ge e^{-\delta n/2}\), contradicting the selection.

On the remaining subevent, of probability at least \(n^{-8}\) for large \(n\), each member has fewer than \(\sqrt\rho n\) sites with more than \(\sqrt\rho n\) large partners.
Keep just regular sites in \(V_0\) with at most this many large partners, calling this set \(G_0\).
Fewer than \(\beta n/40\) sites in \([n]\) are discarded.
The incident mark bound at \(\beta/40\) leaves at least \(\beta b_n n/2\) ordered marks as in (4) within \(G_0\).
Designate these and apply the selection with \(s=10^{-5}\).

<a id="cancel"></a>
## Cancellation at the selected base

Every unit combination in the coefficients of \(f^0,\ldots,f^m\) has first-channel modulus at least \(e^{-o(n)}\) at \(0.9n\) or more ordinary sites other than \(j\).
Indeed adjoin the central one to \(f^0\) and zeros to the other columns.
The resulting vector has at least inverse polynomial norm by its central coordinate and the force inequality, since the \(c^p\) are disjoint with polynomial lower bounds on their norms.
Apply ordinary visibility to the normalized vector with sources \(\{j\}\cup\bigcup_p J_p\).
Likewise any unit combination of the columns \(G e_l,\ l\in J_p\), has this visibility, by adjoining central zero and using its unit force off \(j\).

Outside the irregular and usable sites, \(|G_{ii}|<e^{-\delta n}\) and at most twelve axes fail the strict upper bound opposite to (7).
Choose three distinct axes \(p,q',q''\) each losing at most \(0.02 n\) sites to this latter test, possible by \(m=1000\).
Keep sites \(i\) in \(V_0\) different from \(j\), passing all these tests and regular at the eight corners on those axes, with other axes fixed at zero.
At these sites put \(P_i=u_i^0/f_i^0\).
One has
\[
    |P_i|^{\pm1}\le e^{o(n)},\qquad
           u_i(x)=P_i f_i(x)+O(e^{-t/2+\delta n+o(n)})
\]
by the affine formulas and regularity at the base.

For each \(l\in J_p^d\), \(d=0,1\), use the three corners with \(x_p=d\) and \((x_{q'},x_{q''})=(0,0),(1,0),(0,1)\).
At each such corner \(l\in G_0\) by designation.
Remove all \(l\in J_p\) from the retained \(i\)'s and remove every large partner of every such \(l\) at these corners, costing at most \(2k+6k\sqrt\rho n\) sites.
There remain at least \(0.9 n\) sites.
At them use the [two-site identity](Yin_C_F0454_v1.md#change)
\[
 \begin{split}
  \frac{\det L(x)_{\widehat i\widehat l,\widehat i\widehat l}}{\det Y}
    ={}& S(x)(G_{ii}G_{ll}-G_{il}G_{li})\\
       &+G_{ii} f_l u_l+G_{ll} f_i u_i-G_{il} f_l u_i-G_{li} f_i u_l ,
 \end{split}
\]
with responses at the indicated corner.
Its left side is bounded by \(e^{-\delta n/2+2w}\) by (8) and the central cofactor at that corner.
The term with \(S(x)\) costs \(e^{-t+2h_2+o(n)}\), and replacing \(u_i\) by \(P_i f_i\) costs \(e^{-t/2+\delta n+h_2+o(n)}\), by (5) at the common inverse and \(t_x\ge t\).
Both are at most \(e^{-an/3}\).
Dropping the term with \(G_{ii}\) and dividing by \(P_i f_i\) gives
\[
             G_{ll} f_i=G_{il} f_l+(G_{li}/P_i) u_l
                                            +O(e^{-\delta n/2+o(n)}).              \tag{9}
\]

Take a unit combination of the three equations annihilating \(f_l,u_l\), independent of \(i\).
The resulting combination of the \(f_i\)'s has coefficient norm bounded below on the base and axes since the sum of the three weights and the last two weights occur.
Visibility on at least \(0.9n\) sites therefore gives \(|G_{ll}|\le e^{-\delta n/2+o(n)}\).
Use the first of the three corners for each \(l\), set \(R'_l=u_l/f_l\) there, and divide (9) by \(u_l\).
Thus
\[
               G_{li}/P_i=-G_{il}/R'_l+O(e^{-\delta n/2+o(n)}) .
\]
Since \(u_i^p/P_i-f_i^p=O(e^{-t/2+\delta n+o(n)})\), substituting the increments in this last difference yields
\[
       \sum_{l\in J_p}G_{il}\big((c^p)_l+(b^p)_l/R'_l\big)
                                                =O(e^{-\delta n/2+o(n)})
\]
on at least \(0.9n\) sites.
The inverse-column visibility bounds the coefficient norm by \(e^{-\delta n/2+o(n)}\).
For any \(l\in J_p^0\), the first corner was the base.
Equation (6) gives \(R'_l=R_l/R_j+O(e^{-t/2-an/2+o(n)})\) there.
Multiply the coefficient by \(R'_l\) and divide by \(d_{jl}\), using \(|d_{lj}/d_{jl}|=1\) and the polynomial reciprocal bound.
This contradicts (4) for the designated mark \(j\to l\).
The claimed probability estimate follows.

<a id="finish"></a>
## Returning to all disks

For a fixed disk the expected relative area of points in the event estimated above is at most \(n^{-6}\) by integration in \(z_0\).
Markov at \(1/b\) and summation over the \(O(n^{1/100})\) disks and all sizes give the stated almost-sure implication, using the eventual original array tests.
On each qualifying disk passing the two space tests use its additional spaces and retain the points of both successes.
On each failing disk keep the good points satisfying the phase alternative.
The discarded area on these disks is \(o(1)\) in total, as is the grid cost by the good-point estimate.
Sum all chosen additional spaces over the disks and charts, at total cost \(O(n^{1/100+1/5})\), keeping the fixed coordinate axes of each chart.
The replacement of \(t\) by \(\ell_1\) in (1) is absorbed by the slack \(\tau n/2\).
At a single fixed point one can include the two first directions themselves in their respective spaces.

## Current assessment

[Selected decision](#decision-isolated-reviewed)

## Assessment history

### Decision isolated-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-16T03:37 |
| status | open |
| reason | Testing just the changing coordinate retains a common cofactor at every corner. Ordered alternatives and force visibility reduce failure to alignment with deterministic phases. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Phase alternative](#statement) | Both conclusions, fixed tolerances, area and point scopes. |
| argument | [Disk tests](#failure) | Proof starting at a deterministic level on a failing disk. |
| support | [Parameters](#constants) | Cut tests, finite exclusions, ordering and failure budgets. |
| support | [Central cube](#cube) | Fixed exterior law and one-channel deletions. |
| support | [Heights](#scale) | Corner and fiber normalization, regularity and comparison labels. |
| support | [Two orientations](#recovery) | Shared changes, force bounds and recovery of the unforced directions. |
| support | [Designations](#pairs) | Large partners and phase-violating marks. |
| support | [Three corners](#cancel) | Inverse identities, visibility of forced columns and cancellation. |
| support | [Assembly](#finish) | Area, dimensions and point conclusion. |
| dependency | [Normalized tuple, arrays, inverses and singular bases](Yin_C_F0524_v1.md#statement) | Normalized array model, principal changes and orientations. |
| support | [Almost-sure Brown convergence](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Almost-sure question. |
| dependency | [Regular grid, heights and good points](Yin_C_F0524_v1.md#heights) | Grid, degrees and exterior heights. |
| dependency | [Ordinary recovery sets](Yin_C_F0523_v1.md#statement) | Array tests, force inequalities and fixed axes. |
| support | [Ordered cube method for a scalar resolvent](Yin_C_F0474_v1.md#proof) | Earlier single-disk method. |
| dependency | [Independent marks and cut tests](Yin_C_F0441_v1.md#statement) | Representation, weight bounds and cut tests. |
| dependency | [Comparison with the deterministic minimizer](Yin_C_F0441_v1.md#comparison) | Ratios and deterministic phase comparison. |
| dependency | [Ordered alternatives](Yin_C_F0523_v1.md#selection) | Ordered selections and simultaneous graph conclusions. |
| dependency | [Conditional comparison](Yin_C_F0524_v1.md#columns) | Product law exposure and fixed corrections. |
| dependency | [Cube retaining designations](Yin_C_F0442_v1.md#statement) | Designation on every corner of the central star. |
| dependency | [Common scaling argument](Yin_C_F0474_v1.md#scale) | Common cofactor normalization. |
| dependency | [Algebraic response labels](Yin_C_F0523_v1.md#labels) | Algebraic label extension. |
| dependency | [Two response inequalities (3)](Yin_C_F0473_v1.md#statement) | Usability, paired tests and exceptional axes. |
| dependency | [Two-column recovery](Yin_C_F0523_v1.md#recovery) | Source residuals and common dimensions. |
| dependency | [Two-site argument](Yin_C_F0474_v1.md#pairs) | Choice of designated pairs and three-corner argument. |
| dependency | [Two-site identity](Yin_C_F0454_v1.md#change) | Two-site minor identity. |

### Decision isolated-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-16T03:42 |
| status | proved |
| reason | Deleting one scalar channel keeps the central and fiber cofactors fixed. The force and visibility estimates apply at the changed positions. The independent inspection confirms the resulting alternative and both exception counts. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Phase alternative](#statement) | Both conclusions, fixed tolerances, area and point scopes. |
| argument | [Disk tests](#failure) | Proof starting at a deterministic level on a failing disk. |
| support | [Parameters](#constants) | Cut tests, finite exclusions, ordering and failure budgets. |
| support | [Central cube](#cube) | Fixed exterior law and one-channel deletions. |
| support | [Heights](#scale) | Corner and fiber normalization, regularity and comparison labels. |
| support | [Two orientations](#recovery) | Shared changes, force bounds and recovery of the unforced directions. |
| support | [Designations](#pairs) | Large partners and phase-violating marks. |
| support | [Three corners](#cancel) | Inverse identities, visibility of forced columns and cancellation. |
| support | [Assembly](#finish) | Area, dimensions and point conclusion. |
| dependency | [Normalized tuple, arrays, inverses and singular bases](Yin_C_F0524_v1.md#statement) | Normalized array model, principal changes and orientations. |
| support | [Almost-sure Brown convergence](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Almost-sure question. |
| dependency | [Regular grid, heights and good points](Yin_C_F0524_v1.md#heights) | Grid, degrees and exterior heights. |
| dependency | [Ordinary recovery sets](Yin_C_F0523_v1.md#statement) | Array tests, force inequalities and fixed axes. |
| support | [Ordered cube method for a scalar resolvent](Yin_C_F0474_v1.md#proof) | Earlier single-disk method. |
| dependency | [Independent marks and cut tests](Yin_C_F0441_v1.md#statement) | Representation, weight bounds and cut tests. |
| dependency | [Comparison with the deterministic minimizer](Yin_C_F0441_v1.md#comparison) | Ratios and deterministic phase comparison. |
| dependency | [Ordered alternatives](Yin_C_F0523_v1.md#selection) | Ordered selections and simultaneous graph conclusions. |
| dependency | [Conditional comparison](Yin_C_F0524_v1.md#columns) | Product law exposure and fixed corrections. |
| dependency | [Cube retaining designations](Yin_C_F0442_v1.md#statement) | Designation on every corner of the central star. |
| dependency | [Common scaling argument](Yin_C_F0474_v1.md#scale) | Common cofactor normalization. |
| dependency | [Algebraic response labels](Yin_C_F0523_v1.md#labels) | Algebraic label extension. |
| dependency | [Two response inequalities (3)](Yin_C_F0473_v1.md#statement) | Usability, paired tests and exceptional axes. |
| dependency | [Two-column recovery](Yin_C_F0523_v1.md#recovery) | Source residuals and common dimensions. |
| dependency | [Two-site argument](Yin_C_F0474_v1.md#pairs) | Choice of designated pairs and three-corner argument. |
| dependency | [Two-site identity](Yin_C_F0454_v1.md#change) | Two-site minor identity. |
| review | [Independent review](../audits/reviews/Yin_R_F0529_v1.md#finding) | Full proof of the two alternatives, including all choices of fixed constants, conditional comparisons, three-corner cancellation, area costs and field cases. |
