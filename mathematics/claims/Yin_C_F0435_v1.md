---
author: Yin
---

# Confining a growing family of Schur complement columns on small disks

<a id="statement"></a>
## A local estimate with a gap smaller than the singular logarithm

Use the [independent Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) with (L-off), (D-trunc) and normalized centered strict upper entries of second absolute moment \(1/n\).
Put
\[
     X=\sum_\beta c_\beta W_\beta,\quad \sum |c_\beta|^2=1,\quad
     M=X-zI,\qquad d_n=\frac1n\sum_{i=1}^n\log^+|X_{ii}|
\]
for fixed complex coefficients, dropping inactive colors.
Use increasing singular values.
Fix a disk bound \(|z|\le R\) and \(0<\eta<10^{-3}\).
For large \(n\), write
\[
     b=\log n,\quad H=\lceil b^5\rceil,\quad
          w=n/b^{30},\quad \gamma=n/b^{14},\quad h=n/b^{10}.            \tag{1}
\]

There is a random set \(T\subset[n]\) with the following conclusions outside probability \(O(n^{-8})\).
It has size at most \(\eta n\) and contains all sites with \(|X_{ii}|>1\) or any active \(|W_{\beta,ii}|>1\).
Write \(O=T^c,\ N=|O|,\ B=M_{T,T}\) and form
\[
    S=M_{O,O}-M_{O,T} B^{-1} M_{T,O},\qquad
        F_j=\log\left(|\det B|\ \|\textstyle\bigwedge^{N-j} S\|\right)
                                      -n d_n \quad(0\le j\le H+1).
\]
All pointwise tests below can omit the finite spectra of \(X\) and \(X_{T,T}\).
Use determinant one for an empty square.

Take any deterministic list of at most \(n^2\) specifications
\[
            (D,t,j,v),\qquad n/b^2\le t\le n b^2,\quad
                          2\le j\le H,\quad v\in\mathbb R ,
\]
where \(D\) is a disk of positive radius inside the indicated disk bound.
Write \(D_u\) for the concentric disk of radius multiplied by \(u\).
Use one set \(T\) and one exceptional event for the entire list.
For any specification assume
\[
              F_j\le v+w,\qquad F_{j-1}\le v-0.8t
                                                     \quad\text{on }D, \tag{2}
\]
and on at least \(1-10^{-15}\) of the area of \(D\)
\[
            F_j\ge v-w,\qquad s_j(S)/s_{j+1}(S)\le e^{-h}.              \tag{3}
\]

Then there are \(j\) vector functions \(v_a(z)\in\mathbb C^n\), \(1\le a\le j\), with the following properties.
For each pair \((1,a)\), \(2\le a\le j\), there are a set \(E\) of at most \(4\eta n\) sites containing \(T\), and a subspace \(V\subset\mathbb C^n\) of dimension at most \(n^{1/10}\), fixed on this disk.
The vectors satisfy on \(D_{1/4}\)
\[
  \|M v_a\|\le e^{-0.7t},\qquad
       \operatorname{dist}(v_a,\mathbb C^E+V)\le e^{-t/2000}              \tag{4}
\]
for each member of the pair with its associated \(E,V\).
Outside a set of relative area \(O(b^{-16})\) in \(D_{1/4}\),
\[
                 s_{\min}\big([v_1\ \ldots\ v_j]_{O,:}\big)
                                             \ge e^{-\gamma}.           \tag{5}
\]
The conclusion uses no bound on \(d_n\) or on \(\|B^{-1}\|\).
It addresses [F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg).
Relative areas here and below use ordinary planar area divided by the area of the indicated disk.

<a id="rates"></a>
## The required precision in the graph and analytic estimates

We specify the quantitative changes to the [simultaneous changes theorem](Yin_C_F0430_v1.md#statement) and the [holomorphic compression](Yin_C_F0431_v1.md#statement).
Use the parameters
\[
       \delta=\chi=1/50,\qquad \alpha=t/(100n),\qquad \xi=10^{-6}\alpha .
\]
In the graph theorem use \(B=20\) for the probability exponent, \(\zeta=1/200\) and the present \(\eta\).
The theorems still hold uniformly with \(\alpha,\xi\) as here.
In particular the \(\lambda,\varepsilon,K\) of the graph theorem are chosen before fixing the vector bounds, and the analytic subspace has the form
\[
        \mathbb C^E+V,\qquad |E|\le n-|V_0|+3\eta n,\qquad
                         \dim V\le C_\eta n^{\delta+2\chi},             \tag{6}
\]
where \(V_0\) is the graph vertex set and \(E\) contains its complement.

In detail, in the [one-edge formulas](Yin_C_F0429_v1.md#formulas) use the same number \(H_0=\lceil10\log\log n\rceil\) of layers, \(\sigma_0=2\alpha n/H_0\) and precision \(e^{-8\alpha n}\).
For every fixed \(C\),
\[
                H_0\log(n^C)=o(\sigma_0).
\]
The [small multiplier iteration](Yin_C_F0429_v1.md#many) has error at most \((4n^{2C})^s(e^{-s\sigma_0}+e^{-8\alpha n})\) after \(s\le H_0\) operations, taking \(C\) sufficiently large.
The first step and every subsequent input therefore meet the polynomial precision requirements for line intersection, and the final error is at most \(e^{-\alpha n}\).
For [propagation from selected roots](Yin_C_F0429_v1.md#few) the bound \((2n^C e^{\sigma_0})^s e^{-8\alpha n}\) meets the extra factor \(e^{-\sigma_0}\) required for the next input at every step.
It pays also for the last intersection.
The [sign count](Yin_C_F0429_v1.md#count) has the same degrees and variable counts, and the threshold between \(e^{-\alpha n/2}\) and twice that number still absorbs polynomial factors on \(e^{-\alpha n}\).
The [validation](Yin_C_F0430_v1.md#validation) thus has the same bounds.
The [application to a successful set](Yin_C_F0430_v1.md#application) only needs the polynomial loss from the input accuracy \(e^{-10\alpha n}\) to \(e^{-8\alpha n}\).
The graph and pool estimates themselves have no precision dependence.
In the analytic theorem all polynomial factors in the [numerator](Yin_C_F0431_v1.md#proof) and [division estimates](Yin_C_F0431_v1.md#division) have logarithms \(o(\xi n)\).
The submean estimates and constant margins are unchanged.
Its construction separates the unused axes and the group spans exactly as in (6).

For later use, in any event \(\mathcal F\) of configurations, the mass of configurations **in** \(\mathcal F\) for which there is no such certificate with alternatives in \(\mathcal F\) is less than \(n^{-20}\).
Indeed otherwise apply the theorem to that failing subset.
Its successful configuration and moves work also in the original event.
The universal implication can here be required just for a specified finite list of Borel vector families at each configuration.
This version involves only measurable failures, since the graphs, configurations, moves, lists, cuts and site choices are finite, and the measures of the indicated tests can be taken by integration.
One may impose pointwise numerical prerequisites almost everywhere when using this finite version.

<a id="normal"></a>
## Normalization without a lower bound on the eliminated matrix

Take the permitted site loss \(\varepsilon\) in the graph theorem smaller than \(\eta\).
Use the [reserved rows](Yin_C_F0432_v1.md#proof) at fixed \(\kappa=\varepsilon/20\) with reserved set \(A\) of size \(\lfloor\sigma n\rfloor\), then a small fraction \(\theta\) and \(m=\lfloor\theta n\rfloor\), with \(\sigma+2\theta<\kappa\).
Take the set \(T\) in that proof, using only the diagonals and the edges touching \(A\).
Its size and inclusion conclusions and the exterior recursion there hold with exponentially small failure, together with the [spread estimate](Yin_C_F0428_v1.md#statement) for both orientations of \(M\) and all \(|z|\le R\).
Here and below a spread estimate refers to a fixed choice of constants as in that proof.

Consider a matrix \(Z\) of one or two columns on \(O\) with
\[
       e^{-\gamma}\le s_{\min}(Z)\le\|Z\|\le e^\gamma,\qquad
                           \|S Z\|\le e^{-0.7t}.                       \tag{7}
\]
The following also works with \(S^*\).
Lift to \(\widetilde Z\) by the additional rows \(-B^{-1}M_{T,O} Z\) on \(T\), using the adjoint blocks for the other orientation.
Then \(M\widetilde Z\) is \(SZ\) on \(O\) and zero on \(T\).
We claim there is an invertible change of basis \(C\) with
\(\|C\|,\|C^{-1}\|\le e^{4\gamma}\) such that the rows \(t_i=(ZC)_i\) satisfy on \(O\)
\[
 \begin{split}
                 \|t_i\|&\le n^L,\qquad
                    \#\{i:\|t_i\|>L\}\le\kappa n,\\
                  \#\{i:|t_i u|<c\}&\le\kappa n
                                             \quad(\|u\|=1)            \tag{8}
 \end{split}
\]
with fixed \(L,c>0\).

Indeed in the [exterior recursion (4)](Yin_C_F0432_v1.md#proof) use \(v=\widetilde Z u\) and residual term \(e^{-1.4t}\|u\|^2\).
It uses the full residual but just the decreasing rearrangement of moduli off \(T\).
Now \(\|v_O\|\ge e^{-\gamma}\|u\|\) is given directly.
The iteration loses at most a fixed power of \(n\), so the norm after trimming \(m\) sites of \(O\) lies between \(e^{-3\gamma}\|u\|\) and \(e^\gamma\|u\|\).
It controls \(\|v_O\|\) within a polynomial factor.
The comparison with trimming \(m/2\) sites and the resulting \(m\)-th coordinate bound there are unchanged.
Consequently the [determinant maximizing basis](Yin_C_F0432_v1.md#basis) followed by multiplication by \(\sqrt n\) gives the stated change and the upper bounds.
For clarity, with the unscaled basis the trimmed norm on every unit combination lies between a fixed positive lower bound by column replacement and a fixed upper bound by trimming \(m/2\) sites per column.
The residual is uniformly negligible after this change since \(e^{-0.7t+4\gamma}\to0\).
The [spread step](Yin_C_F0432_v1.md#spread) applied to the lifted columns therefore gives the lower tests (8), allowing arbitrary values on \(T\) and the trimmed sites.
Use the Borel choices in that proof.
This argument requires no test on the inverse of \(B\).

<a id="marks"></a>
## The event used for changes

Use \(V_0=O\setminus A\).
Reveal the diagonals and all edges touching \(A\), followed by the remaining edges touching \(T\).
Use the [independent candidate representation](Yin_C_F0433_v1.md#inputs) on the ordinary edges of one active color inside \(V_0\).
The added revelation here uses none of these edges, by the construction of \(T\).
For clarity, the representation uses independent marks of common mean \(b_n/n\), \(b_n\to\infty,\ b_n\le\log n\), on a graph fixed by the revealed candidates.
The two values differ by at least \(1/(3n)\) and each has modulus at most \(n^2\) there.
After multiplication by the fixed coefficient, the two oriented differences have polynomial upper and reciprocal bounds.
That argument gives the required graph cuts except with exponentially small probability.
All other entries are frozen.
In particular the same \(B\) and the same Schur correction are used for every configuration.

For each specification use as \(\mathcal F\) the event (2).
The countable dense tests of (2) using the continuous minor expressions below suffice.
Conditional on the frozen data, the failure mass within each such event is less than \(n^{-20}\) by the preceding graph argument.
Use (8) to fix the graph constants in advance and require its implication for the finite list of pivot and column choices below.
All corresponding families have Borel definitions on their good sets, using arbitrary defaults when undefined.
The numerical hypotheses for applying the implication will be verified on the chosen configuration.
By the union bound and the exponentially small errors we may assume the certificates whenever (2) holds and all the uniform input estimates above, at the stated probability cost.
No conditional law given (2) or (3) is used to generate the marks.

<a id="pivot"></a>
## One pivot for all pairs

Assume (2) and (3).
Write \(r=N-j\).
The entries of \(\det B\) times each exterior matrix of \(S\) are up to sign minors of \(M\) using all rows and columns of \(T\), by block elimination.
They are polynomials in \(z\).
In particular (2) extends to the whole disk in this form.

Choose \(z_*\) in \(D_{10^{-6}}\) satisfying (3).
For some \(r\)-square submatrix \(Y\) of \(S\),
\[
               |e^{-v-n d_n}\det B\det Y|(z_*)\ge e^{-2w}
\]
since \(\binom Nj\le n^H\) has logarithm \(o(w)\).
Build \(P\) on \(O\) with **all** \(j\) outside columns by the [adjugate construction](Yin_C_F0433_v1.md#columns) for \(S\) with pivot \(Y\), using the common scale \(e^{-v-n d_n}\det B\).
Thus its nonpivot coordinates form the scalar matrix with scalar \(p=e^{-v-n d_n}\det B\det Y\) in the corresponding order.
The pivot coordinates are the same scale times minus the adjugate of \(Y\) applied to the outside columns in the selected rows.
The entries in \(P,SP\) are zero or signed scaled minors of orders \(r,r+1\) respectively.
Hence \(P\) is holomorphic across all poles, and
\[
                    |p|\le e^w,\qquad
                \|P\|\le e^{2w},\qquad \|SP\|\le e^{-0.79t}.            \tag{9}
\]
Use \(v_a\) equal to the lifts of its columns from (7).

On the disk of radius \(1-10^{-6}\) times the radius of \(D\) centered at \(z_*\), submean bounds the average of \(w-\log|p|\) by \(3w\).
The area fraction where \(|p|<e^{-\gamma}\) in that disk is \(O(w/\gamma)=O(b^{-16})\).
This proves (5) on the smaller disk.
Let \(\Omega\) be the set in \(D\) where (3) holds and \(|p|\ge e^{-\gamma}\), omitting the finite spectra.
It has relative area at least \(0.999\) for large \(n\).
There \(s_{\min}(P)\ge e^{-\gamma}\).

Take a pair of columns \(P_0\) as in the statement.
Use (7) for this pair, since its smallest singular value is at least that of \(P\).
Also use the one-column tests on a unit bottom left and a unit bottom right singular vector of \(S\), valid since
\[
              s_1(S)\le s_j(S)=\exp(F_{j-1}-F_j)\le e^{-0.79t}
\]
on \(\Omega\).
For each of these two vectors all but \(\kappa n\) coordinates of \(O\) have modulus at least \(e^{-5\gamma}\), by (8) and the change of basis bound.

Use \(t_i=(P_0 C)_i\).
Take \(G_z\subset V_0\) removing the small coordinates of both singular vectors, the rows with norm above \(L\), and those with norm below \(c\) in (8).
The latter deletion is bounded by testing one fixed unit vector.
This leaves at least \((1-\varepsilon)n\) sites.
Every unit direction \(u\) has \(|t_i\wedge u|<c\) at most \(\kappa n\) times, by testing (8) on \((u_2,-u_1)^t\).
Use measurable choices as in the adjugate construction.

<a id="row"></a>
## An approximate left vector for each alternative

For any \(i\in G_z,\ z\in\Omega\), write \(Y_i\) for the principal square of \(S\) deleting \(i\).
The [projected exterior product estimate](Yin_C_F0433_v1.md#row) now gives
\[
          |\det B|\ \|\textstyle\bigwedge^r Y_i\|
                                      \ge e^{v+n d_n-12\gamma}.         \tag{10}
\]
In fact each of the two leading exterior vectors retains a factor at least \(e^{-5\gamma}\) by the coordinate bounds.
The relative error of that rank-one approximation is at most \(e^{-h}\) by (3).
Use \(w=o(\gamma)\) and \(\gamma=o(h)\).
This is the only use of the singular gap.

Take any alternative \(S'\) in a chosen move at \(i\).
The same \(Y_i\) occurs since the changes are confined to that star and the correction through \(T\) is frozen.
Let \(U\) be the isometry with columns the top \(r\) right singular vectors of \(Y_i\), extended by zero at \(i\).
The columns of \(S'U\) have \(r\)-volume \(A'>0\).
Let \(q\) be the unit vector obtained by projecting the coordinate vector \(e_i\) off their span and normalizing.
The length of this projection is
\[
           |q_i|=\|\textstyle\bigwedge^r Y_i\|/A'
                                    \ge e^{-12\gamma-w},
\]
since deleting coordinate \(i\) gives precisely that projected volume ratio, and \(A'\le\|\bigwedge^r S'\|\) is bounded using (2).
In particular the projection is nonzero.
For any unit vector \(x\), the \((r+1)\)-volume using \(S'U,S'x\) is at least \(A'|q^*S'x|\) and at most \(\|\bigwedge^{r+1} S'\|\).
Consequently
\[
           \frac{\|q^*S'\|}{|q_i|}
           \le\frac{\|\bigwedge^{r+1} S'\|}{\|\bigwedge^r Y_i\|}
                                     \le e^{-0.8t+12\gamma}.           \tag{11}
\]
Only the upper tests (2) are needed on the alternatives.

Form the vector \(u\) on \(O\) with \(u_l=t_i\wedge t_l\).
By (9) and the change of basis, \(u_i=0,\ \|u\|\le e^{6\gamma}\), and \(\|S u\|\le e^{-0.78t}\).
The difference \((S'-S)u\) is supported at \(i\).
Testing it by \(q\) and using (11) gives
\[
           |((S'-S)u)_i|
            \le e^{-0.8t+12\gamma}\|u\|+e^{12\gamma+w}\|Su\|
            \le e^{-0.7t}.                                              \tag{12}
\]
Thus the precision uses \(t\) even when \(h/t\) tends to zero.
There is no multiplication by the norm of the Schur correction.

Subtract (12) for both alternatives of a move with distinguished neighbor \(l\).
Dividing by its nonzero weight gives
\[
                       |t_i\wedge(t_l-p_{il})|\le e^{-10\alpha n}
\]
with the signed pool convention of the graph theorem, since the weights have polynomial reciprocal bounds.
This proves the input tests of the certificate.

<a id="conclusion"></a>
## Returning to the columns

Apply the certificate on \(\Omega\) with normalized area.
Every required pair of sets has at least \(n^{2-\chi}\) candidate relations with fixed polynomially bounded coefficients, each passing with precision \(e^{-\alpha n/4}\) on at least \(0.995\) of that area.
Extend \(P_0\) by zero rows on \(T\).
The [two row sets criterion](Yin_C_F0431_v1.md#panels) applies at some point of \(D_{1/16}\cap\Omega\) by its positive area and (8) on the retained sites.
Also \(2w,4\gamma=o(\xi n)\), so all the analytic hypotheses hold.
The estimate (6) gives projection error at most \(e^{-\alpha n/10}\) for \(P_0\) on \(D_{1/4}\).
Since \(E\) contains \(T\), the same distance bound holds on lifting the columns.
Here \(n-|V_0|\le\kappa n\) and \(\delta+2\chi=3/50\), which give the claimed bounds on the axes and the remaining dimension.
Together with (9) this proves (4) for each pair, completing the estimate.

## Current assessment

[Selected decision](#decision-local-reviewed)

## Assessment history

### Decision local-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T20:05 |
| status | open |
| reason | Compressing the leading exterior term supplies an approximate left vector for each successful alternative. This retains the scale of the singular logarithm on small disks. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Local Schur estimate](#statement) | A growing number of columns for every successful specification, with a separate subspace for each pair. |
| argument | [Precision and certificates](#rates) | Full argument starting with uniformity of the rates and the small probability of missing certificates. |
| support | [Schur normalization](#normal) | Lifted vectors can have arbitrary size on the eliminated axes. |
| support | [Independent marks](#marks) | Events on the star configurations and simultaneous use over a list. |
| support | [A single pivot](#pivot) | Holomorphic numerators and the common lower bound on the smaller disk. |
| support | [A left test for each change](#row) | Row transfer retaining the full logarithmic scale. |
| support | [Confinement of the lifts](#conclusion) | Use of the analytic estimate for each pair. |
| dependency | [Independent Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Independence and entry hypotheses. |
| dependency | [F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Formal scope. |
| dependency | [Simultaneous changes theorem](Yin_C_F0430_v1.md#statement) | Graph implication with parameters specified here. |
| dependency | [Holomorphic compression](Yin_C_F0431_v1.md#statement) | Analytic projection result with parameters specified here. |
| dependency | [One-edge formulas](Yin_C_F0429_v1.md#formulas) | One-step error bounds. |
| dependency | [Small multiplier iteration](Yin_C_F0429_v1.md#many) | Contraction in the small multiplier case. |
| dependency | [Propagation from selected roots](Yin_C_F0429_v1.md#few) | Propagation from roots in the other case. |
| dependency | [Sign count](Yin_C_F0429_v1.md#count) | Number and accuracy of sign tests. |
| dependency | [Validation](Yin_C_F0430_v1.md#validation) | Counting with a disjoint sample of edges. |
| dependency | [Application to a successful set](Yin_C_F0430_v1.md#application) | Graph application to vector families. |
| dependency | [Numerator](Yin_C_F0431_v1.md#proof) | Projection to the group spaces and unassigned axes. |
| dependency | [Division estimates](Yin_C_F0431_v1.md#division) | Removal of the denominators by submean. |
| dependency | [Reserved rows](Yin_C_F0432_v1.md#proof) | Reserved set construction and recurrence. |
| dependency | [Spread estimate](Yin_C_F0428_v1.md#statement) | Simultaneous visibility test on trimmed vectors. |
| dependency | [Determinant maximizing basis](Yin_C_F0432_v1.md#basis) | Basis selection by column replacement. |
| dependency | [Spread step](Yin_C_F0432_v1.md#spread) | Application of visibility to each direction. |
| dependency | [Independent candidate representation](Yin_C_F0433_v1.md#inputs) | Two candidates per edge and cut estimates. |
| dependency | [Adjugate construction](Yin_C_F0433_v1.md#columns) | Adjugate construction and measurable choices. |
| dependency | [Projected exterior product estimate](Yin_C_F0433_v1.md#row) | Principal wedge lower bound only. |
| dependency | [Two row sets criterion](Yin_C_F0431_v1.md#panels) | Two separated sets from the directional test. |

### Decision local-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T20:10 |
| status | proved |
| reason | The compressed volume gives a left vector at the changed row, retaining the singular logarithm scale even across a much smaller gap. Independent inspection confirms the uniformity and the conditioning. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Local Schur estimate](#statement) | A growing number of columns for every successful specification, with a separate subspace for each pair. |
| argument | [Precision and certificates](#rates) | Full argument starting with uniformity of the rates and the small probability of missing certificates. |
| support | [Schur normalization](#normal) | Lifted vectors can have arbitrary size on the eliminated axes. |
| support | [Independent marks](#marks) | Events on the star configurations and simultaneous use over a list. |
| support | [A single pivot](#pivot) | Holomorphic numerators and the common lower bound on the smaller disk. |
| support | [A left test for each change](#row) | Row transfer retaining the full logarithmic scale. |
| support | [Confinement of the lifts](#conclusion) | Use of the analytic estimate for each pair. |
| dependency | [Independent Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Independence and entry hypotheses. |
| dependency | [F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Formal scope. |
| dependency | [Simultaneous changes theorem](Yin_C_F0430_v1.md#statement) | Graph implication with parameters specified here. |
| dependency | [Holomorphic compression](Yin_C_F0431_v1.md#statement) | Analytic projection result with parameters specified here. |
| dependency | [One-edge formulas](Yin_C_F0429_v1.md#formulas) | One-step error bounds. |
| dependency | [Small multiplier iteration](Yin_C_F0429_v1.md#many) | Contraction in the small multiplier case. |
| dependency | [Propagation from selected roots](Yin_C_F0429_v1.md#few) | Propagation from roots in the other case. |
| dependency | [Sign count](Yin_C_F0429_v1.md#count) | Number and accuracy of sign tests. |
| dependency | [Validation](Yin_C_F0430_v1.md#validation) | Counting with a disjoint sample of edges. |
| dependency | [Application to a successful set](Yin_C_F0430_v1.md#application) | Graph application to vector families. |
| dependency | [Numerator](Yin_C_F0431_v1.md#proof) | Projection to the group spaces and unassigned axes. |
| dependency | [Division estimates](Yin_C_F0431_v1.md#division) | Removal of the denominators by submean. |
| dependency | [Reserved rows](Yin_C_F0432_v1.md#proof) | Reserved set construction and recurrence. |
| dependency | [Spread estimate](Yin_C_F0428_v1.md#statement) | Simultaneous visibility test on trimmed vectors. |
| dependency | [Determinant maximizing basis](Yin_C_F0432_v1.md#basis) | Basis selection by column replacement. |
| dependency | [Spread step](Yin_C_F0432_v1.md#spread) | Application of visibility to each direction. |
| dependency | [Independent candidate representation](Yin_C_F0433_v1.md#inputs) | Two candidates per edge and cut estimates. |
| dependency | [Adjugate construction](Yin_C_F0433_v1.md#columns) | Adjugate construction and measurable choices. |
| dependency | [Projected exterior product estimate](Yin_C_F0433_v1.md#row) | Principal wedge lower bound only. |
| dependency | [Two row sets criterion](Yin_C_F0431_v1.md#panels) | Two separated sets from the directional test. |
| review | [Independent review](../audits/reviews/Yin_R_F0439_v1.md#finding) | Every member of the finite deterministic list, with common lifted columns and pair-dependent exceptional axes and subspaces. |
