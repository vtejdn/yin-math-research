---
author: Yin
---

# Unrestricted exterior heights and recovery starting with the second singular value

<a id="statement"></a>
## Additive noise with an independent deformation

Take the [independent additive model](Yin_C_F0460_v1.md#statement)
\[
       X=Z+B_n,\qquad Z=\sum_j c_j W_j^\circ,\quad\sum_j|c_j|^2=1
\]
under its independence, centering, variance and L-off assumptions, including independence of \(B_n\) from the strict uppers at each size.
Require only
\[
       \nu_{|B_n|}\Rightarrow\nu,\qquad
                      \ell_\nu=\int\log^+s\,d\nu(s)<\infty
\]
almost surely with a fixed limiting singular probability.
There is **no growth restriction** on \(J^+(B_n)=\sum_i\log^+s_i(B_n)\).
We allow any coupling across sizes meeting these hypotheses.
Use the [bulk splitting](Yin_C_F0460_v1.md#proof) \(B_n=A+L\) and [ordinary sites](Yin_C_F0460_v1.md#sites), writing
\[
 \begin{split}
   &M=X-zI,\quad O=T^c,\quad N=|O|,\quad H=M_{T,T},\\
   &P=(Z+A)_{O,O}-zI,\quad K=X_{O,T}H^{-1}X_{T,O}-L_{O,O},\quad S=P-K .
 \end{split}
\]
Use the empty correction for the first term of \(K\) if \(T\) is empty.
Omit the spectra of \(X,X_{T,T}\) for the singular data, taking
\[
 b=\log n,\quad h=\lceil200 b\rceil,\quad m=\lceil b^6\rceil,\qquad
              \ell_i=\log^-s_i(S),\quad s_1(S)\le\cdots\le s_N(S).
\]
All assertions are eventual almost surely on each fixed disk \(D_R=\{|z|<R\}\), \(0<R<\infty\), with the estimates valid also for any fixed larger radius.
Use \(w=n/b^{40},\ l=n/b^{25},\ G=n/b^{12}\).

Use the [grid](Yin_C_F0451_v1.md#disks) with disk radius \(n^{-1/200}\) and \(D^+=n^{1/400}D\).
On each disk put
\[
       F_j=\log\big\|(\det H)\textstyle\bigwedge^{N-j} S\big\|,\qquad
       v_j=\sup_{D^+} F_j \qquad(0\le j\le m+1) ,
\]
using the polynomial extensions and operator norms.
All heights \(v_j\) are finite real numbers.
After discarding disks of total area tending to zero, on each retained \(D\) one has
\[
    0\le v_j-F_j\le w\quad(0\le j\le m+1),\qquad
       |\ell_j-(v_j-v_{j-1})^+|\le2w\quad(1\le j\le m+1)                \tag{1}
\]
together on relative area at least \(1-b^{-60}\).
On such disks also \(\ell_{h+1}=o(n)\) and \(\ell_{m+1}=o(n/b^6)\) uniformly off one exceptional set in the enlarged fixed region of area at most \(n^{-10}\), regardless of the grid.

For each sufficiently small fixed \(\eta>0\) there are two fixed spaces in \(\mathbb C^O\), of dimensions at most \(25\eta n\) each, for \(S\) and \(S^{\mathsf T}\) respectively.
They work simultaneously on all retained disks at this size.
On each disk, on relative area tending to one uniformly where the preceding estimates hold, let \(Y_i\) be the first \(i\) right singular space for any ordered basis of \(S\), and \(U\) the corresponding fixed space.
Then
\[
    \sup_{v\in Y_i,\ \|v\|=1}\operatorname{dist}(v,U)
                    \le e^{-\ell_{\max(2,i)}+C_\eta n/b^2}
                                                  \quad(1\le i\le h) . \tag{2}
\]
Use the same estimate for \(S^{\mathsf T}\) and its own fixed space on that set.
This develops the [unrestricted height question](../ledger/Yin_L_F0080_v11.md#annuli) for [F0012](../tasks/Yin_T_F0012_v4.md#axis-b-operators).

<a id="proof"></a>
## Normalizing each exterior power separately

The splitting gives \(\|A\|\le n,\ J^+(A)/n\to\ell_\nu,\ \operatorname{rank} L=o(n)\) by the cutoff choice alone.
Consequently all [site estimates](Yin_C_F0457_v1.md#statement) apply with the changes in the ordinary sites argument cited above, except that we omit the integrated conclusion under a disk norm assumption.
Indeed that argument requires only \(J^+(A)\le M_0 n,\ \|A\|\le n\) with fixed \(M_0>1+\ell_\nu\) and a sufficiently small rank fraction for \(L\) at each fixed test.
Use the tail outside the exceptional set.
By its estimate (1) the sum of \(\ell_j\) over any \(o(n)\) indices above \(h\) is \(o(n)\) uniformly there, by fixing a cutoff then sending it to infinity.
Apply this to \(h+1\) alone and to \(h<j\le m+1\), using monotonicity for the last singular bound.

The entries of the matrix inside \(F_j\) are minors of \(M\) containing \(T\) in the two index sets, of degrees at most \(n\), by block elimination.
This matrix is nonzero as a polynomial since both factors are invertible off the two spectra.
Subtract from each \(F_j\) its own supremum on \(D_{R+4}\) before dividing by \(n\).
The resulting subharmonic functions are nonpositive and uniformly bounded in disk \(L^1\).
For the latter bound, take a norming scalar functional at a maximizing point of the closed disk and use the [mean log deficit of a polynomial](Yin_C_F0449_v1.md#transfer), at most a disk constant times its degree.
The negative part of the normalized matrix log is bounded by the corresponding scalar deficit divided by \(n\).
Subharmonicity follows from the same norming argument with submean at any point.

Apply [subharmonic smoothing](Yin_C_F0451_v1.md#mesh) at radius \(\sigma=n^{-1/1600}\).
The normalized functions increase under this convolution, and on \(D_{R+2}\) the \(L^1\) costs are \(O_R(\sigma)\), with gradients of the smoothed functions bounded by \(O_R(\sigma^{-3})\).
Their oscillations on \(D^+\) are \(O_R(\sigma)\).
By bounded overlap, disks on which any of these increases exceeds \(b^{-40}/4\) on a combined fraction above \(b^{-60}\) have total area \(O_R((m+2)b^{100}\sigma)=o(1)\).
At each of the other good points the smoothed value plus the oscillation dominates the corresponding supremum, giving (1) after restoring the constants, since \(F_j-F_{j-1}=-\log s_j(S)\).
No choices of heights are enumerated.

<a id="order"></a>
## Comparing ordered alternatives at a central point

Take the [ordered star implication](Yin_C_F0471_v1.md#statement) with \(u=1/2,\ \delta=\chi=1/50,\ \zeta=1/200\), the present \(\eta\) and \(B=20\).
Use the [ordinary normalization](Yin_C_F0450_v1.md#statement) from the site estimates with \(\kappa<\varepsilon/20\) and radius \(R+2\), relaxing its constants as necessary in the graph tests.
At a given disk and \(2\le j\le m\) write
\[
             t=v_j-v_{j-1},\quad t\ge n/b^2,\qquad
                           t-(v_{j+1}-v_j)^+\ge G .                     \tag{3}
\]
Consider an additional point \(z_*\) in the concentric half-radius disk.
For the event \(\mathcal F\) require (3), the three approximations \(0\le v_d-F_d(z_*)\le w\) for \(d=j-1,j,j+1\), and that \(z_*\) be off the two spectra.
These tests refer to each configuration's own maxima.

Condition on the deformation and use the [independent marks](Yin_C_F0441_v1.md#statement) for the noise.
As in the [conditional exposure for a deformation](Yin_C_F0459_v1.md#mesh), expose the candidate data, then marks touching \(D_0\), then those touching \(T\), and finally the remaining marks outside the graph induced by \(V_0\).
The sets at each step are fixed before that exposure.
In the remaining law \(H,K\) are fixed and the marks have the required independent law, with the inherited eligibility cuts off a summable exception and polynomial bounds on weights in both orientations.
We use the implication only when its size and graph prerequisites hold.

Give each member score \(t\).
At \(i\) use the deterministic binary label recording whether at \(z_*\) the first unit right and left singular vectors both have \(i\)-coordinates of modulus at least \(e^{-l}\), with Borel ordered bases.
Require equal labels for permission.
For a member with positive label at \(i\), let \(Y^{(i)}\) be \(S\) with row and column \(i\) deleted and put \(r'=N-j\).
The [exterior volume estimate](Yin_C_F0452_v1.md#row) at \(z_*\) gives
\[
     v_j-4l\le\log\big(|\det H|\ \|\textstyle\bigwedge^{r'}Y^{(i)}\|\big)
                                                        \le v_j .       \tag{4}
\]
Indeed \(s_j/s_{j+1}\le e^{-G+4w}\), and each leading exterior vector after projection to the deletion retains norm at least \(e^{-l}\).
The product dominates the error in the rank-one approximation to the exterior power.
For either alternative from a positive label, the middle of (4) is the same as in the original member, since only the star has changed.
Thus \(v'_j\le v_j+4l\), and \(t'\ge t\) gives \(v'_{j-1}\le v_j-t+4l\).
These upper bounds for the alternative hold for the corresponding functions throughout \(D^+\).

For each prescribed \(z_*\) the probability of membership without the required certificate is less than \(n^{-20}\) in the remaining law.
We may use the restricted Borel assertion for the finite list of pivots, pairs and choices of sources below.
Indeed the suprema use continuous polynomials on closed disks, and the sets of parameters and selected normalizations are Borel, with defaults outside the prerequisite sets.
Area and annulus tests use integration.
Use normalized area on the half-radius disk for \(z_*\) and integrate the failure estimate.
By Markov, the chance that the relative measure of failed points exceeds \(1/4\) is at most \(4n^{-20}\).
Take the union over \(O_R(n^{1/100})\) disks, both orientations and \(m\) indices.
This is summable, as are the failures of the fixed site tests on their eventual size and rank prerequisites, by the uniformity in the ordinary sites argument.
As in the [pivot argument](Yin_C_F0452_v1.md#pivot) the single-size mark representation can be used in every coupling.
We may therefore choose a point \(z_*\) with certificate and all the relevant central estimates for every retained disk and index satisfying (3), eventually almost surely.
Indeed (1) omits only \(4b^{-60}\) relative area in the half disk at most.
The site tests ensure a positive label on at least \(\lfloor n/2\rfloor\) sites of \(V_0\) there by the one-vector bound since \(s_1\le s_j\le e^{-t+2w}\).
Take these sources separately for each application.

<a id="columns"></a>
## Comparing the same rows on enlarged annuli

Use the [adjugate pivot](Yin_C_F0435_v1.md#pivot) of order \(r'\) with determinant multiplied by \(e^{-v_j}\det H\), denoting this polynomial by \(p\).
Choose it to have \(|p(z_*)|\ge e^{-2w}\), possible since \(\log\binom Nj\le m\log n=o(w)\).
Use \(\mathcal Z\) for its \(j\) columns on \(O\).
The nonpivot coordinates form \(pI_j\), and the signed minor formulas give polynomials of degree at most \(n\) with
\[
      \|\mathcal Z\|\le e^{2w},\qquad
                 \|S\mathcal Z\|\le e^{-t+2w} \quad\text{on }D^+.       \tag{5}
\]
By the [annular submean estimate](Yin_C_F0469_v1.md#statement) with exponent \(1/400\), on both the annulus law and normalized area of \(D\), after removing mass \(O(w/l)\) we have
\[
       |p|\ge e^{-l},\qquad v_d-F_d\le l\qquad(d=j-1,j,j+1).
\]
These bounds also hold at \(z_*\).
We can remove the finite spectra throughout the measured sets, also for all alternatives when necessary.
In the following use the bounds for the original member only.

For each pair \(\mathcal Z'=[\mathcal Z_1,\mathcal Z_a],\ 2\le a\le j\), the span has relative residual at most \(e^{-t+2w+l}<e^{-n/b^5}\).
The ordinary normalization gives \(t_i=(\mathcal Z'C)_i\) with \(\|C\|,\|C^{-1}\|\le e^{3l}\), the all-site bound \(e^{2b^3}\) and the good row and direction tests.
Use the same construction at \(z_*\).
As in the pivot argument remove also the sites where either first singular vector has modulus below \(e^{-l}\) at the tested point, possible by the one-vector bound since \(s_1\le e^{-t+2l}\).
The sites left in \(V_0\) still number at least \((1-\varepsilon)n\), as the two norm exceptions and the two coordinate exceptions cost at most \(4\kappa n\).

At such a site the lower volume estimate (4) now holds at the tested point by \(s_j/s_{j+1}\le e^{-G+4l}\).
For a move from the chosen sources use both upper estimates for the alternatives obtained at (4).
In the [row projection argument](Yin_C_F0435_v1.md#row) take the leading \(r'\) right singular vectors of \(Y^{(i)}\), extended by zero at \(i\).
For either alternative \(S'\), project the coordinate axis at \(i\) off their image under \(S'\) and normalize to \(q\).
The projected \(r'\)-volume is bounded below by (4), and the full \(r'\) and \(r'+1\) volumes are bounded above by the alternative maxima after inserting the same \(|\det H|\).
Consequently
\[
                |q_i|\ge e^{-8l},\qquad
                            \|q^*S'\|/|q_i|\le e^{-t+8l}.
\]
The vector \(u\) with entries \(t_i\wedge t_d\) on \(O\) has \(u_i=0,\ \|u\|\le e^{10l},\ \|Su\|\le e^{-t+10l}\) by (5).
Thus \((S'-S)u\), supported at \(i\), has norm at most \(e^{-t+20l}\) by testing with \(q\).
Subtract for the two alternatives and divide by the distinguished weight.
This gives the ordered graph input with threshold \(t-G/10\) for every move from the sources on good endpoints.
Use identical tests with no losses and the annulus law restricted as above.

Extend the pair by zero on \(T\).
The [polynomial consequence](Yin_C_F0471_v1.md#columns), with both changes of coordinates bounded as above, gives \(E\supset T,\ |E|\le4\eta n\), and a fixed \(V\) of dimension at most \(n^{1/10}\) with
\[
       \sup_D\|(1-\pi_{\mathbb C^E+V})\mathcal Z'\|\le e^{-t+G}.
\]
Here \(t-G/10\ge n/b^3\), and the loss \(2n/b^{16}+O(l)\) is \(o(G)\).

<a id="common"></a>
## Paying the gaps once

Use the [common space argument](Yin_C_F0452_v1.md#common) for all retained disks and indices satisfying (3).
Lift each column \(a\) by \(-H^{-1}X_{T,O}a\) on \(T\).
The distance bound is unchanged and (5) bounds the full residual.
Assertion 3 of the site estimates with \(\theta=10\eta\) gives common axes numbering at most \(20\eta n\) and costs \(e^{O(b^2)}\) in precision.
The remaining dimensions over all pairs are at most
\[
                  O_R(n^{1/100}m^2)(1+n)^{\log_4 3}n^{1/10}=o(n).
\]
Project this space to \(O\) to obtain \(U\), and repeat for the transpose.
In each disk keep the simultaneous set (1) and the pivot lower bounds \(|p|\ge e^{-l}\) for the at most \(2m\) chosen pivots of the two orientations.
This costs relative area \(o(1)\) uniformly since \(mw/l\to0\).
Also exclude the exceptional set for the tail, of relative area \(O(n^{-10+1/100})\) at most, and the finite spectra.

At any remaining point call \(2\le j\le m\) a jump if
\(\ell_j\ge2n/b^2,\ \ell_j-\ell_{j+1}\ge2G\).
Each jump satisfies (3) and \(|t-\ell_j|\le2w\).
Its pivot space \(B_j=\operatorname{ran}\mathcal Z\) satisfies for every unit \(x\in B_j\)
\[
         \|Sx\|\le e^{-\ell_j+4l},\qquad
           \operatorname{dist}(x,U)\le e^{-\ell_j+C_\eta G}.
\]
This uses the coefficient bound \(e^l\) from the pivot and the bound on all pairs.
Projection to \(Y_j\) is invertible there with inverse norm at most two, since the component outside \(Y_j\) has norm at most \(e^{-2G+4l}\).

For \(k=\max(2,i)\) start with \(r=v\) in (2) and process the jumps at or after \(k\) in increasing order.
At \(j\) subtract \(x\in B_j\) with the same \(Y_j\) projection as the current \(r\).
At the first jump \(\|r\|\le e^{\ell_j+2G(j-k)}e^{-\ell_k}\).
After a preceding jump \(j'\), before this subtraction we have
\(\|r\|\le e^{\ell_{j'+1}}\|Sr\|\le e^{\ell_j+2G(j-j'-1)}\|Sr\|\).
These bounds use the small drops at intervening indices.
Since \(\|x\|\le2\|r\|\), the successive upper bounds for \(\|Sr\|\) start at \(e^{-\ell_k}\) and increase by factors at most \(3 e^{4l+2Gd}\) with \(d=j-k\) first and \(d=j-j'-1\) thereafter.
The sum of the \(d\)'s is at most \(m\).
Each subtracted vector thus has distance at most \(e^{-\ell_k+O_\eta(mG)}\) from \(U\).
After the last jump the next negative log is at most \(2n/b^2+2mG\) by the absence of further jumps and the bound on \(\ell_{m+1}\).
Hence the final remainder has norm at most \(e^{-\ell_k+O(n/b^2+mG)}\).
With no jumps the same bound follows directly since \(\ell_k\le2n/b^2+2mG\).
Summing and using \(mG=o(n/b^2)\) proves (2), also for the other orientation.

## Current assessment

[Selected decision](#decision-heights-reviewed)

## Assessment history

### Decision heights-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T22:58 |
| status | open |
| reason | Separate normalizations and the common deletion compare different heights, and the ordered graph and annular bounds give an additive loss on every large gap. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Unrestricted heights](#statement) | Disks, typical values and two fixed spaces for true singular directions. |
| argument | [Separate suprema](#proof) | Site inputs, tail and smoothing without a global growth bound. |
| support | [Central comparison](#order) | Probability of certificates, ordered alternatives and the common deletion. |
| support | [Annular tests](#columns) | Polynomial pivot, alternative row bounds, input threshold and fixed pair spaces. |
| support | [Common spaces](#common) | Removal of exceptional axes and subtraction at successive gaps. |
| dependency | [Independent additive model](Yin_C_F0460_v1.md#statement) | Model with the growth hypothesis dropped here. |
| dependency | [Bulk splitting](Yin_C_F0460_v1.md#proof) | Adaptive cutoff, bulk log bound and small rank. |
| dependency | [Ordinary sites](Yin_C_F0460_v1.md#sites) | Adaptation to bulk of norm at most n. |
| dependency | [Grid](Yin_C_F0451_v1.md#disks) | Grid and enlargement. |
| dependency | [Unrestricted height question](../ledger/Yin_L_F0080_v11.md#annuli) | Proposed annular comparison. |
| dependency | [F0012](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Affiliated deformation problem. |
| dependency | [Site estimates](Yin_C_F0457_v1.md#statement) | Exterior, force, normalization, tail off the exceptional set and common axes. |
| dependency | [Mean log deficit of a polynomial](Yin_C_F0449_v1.md#transfer) | Elementary disk deficit estimate. |
| dependency | [Subharmonic smoothing](Yin_C_F0451_v1.md#mesh) | Local convolution estimates and disk removal. |
| dependency | [Ordered star implication](Yin_C_F0471_v1.md#statement) | Ordered comparison, exceptional mass and parameter uniformity. |
| dependency | [Ordinary normalization](Yin_C_F0450_v1.md#statement) | Single and pair bounds in the ordinary coordinates. |
| dependency | [Independent marks](Yin_C_F0441_v1.md#statement) | Candidate representation, weights and eligibility. |
| dependency | [Conditional exposure for a deformation](Yin_C_F0459_v1.md#mesh) | Conditional exposure of ordinary edges only. |
| dependency | [Exterior volume estimate](Yin_C_F0452_v1.md#row) | Projection onto a principal deletion using the leading directions on opposite sides. |
| dependency | [Pivot argument](Yin_C_F0452_v1.md#pivot) | Measurability and marginal extension argument. |
| dependency | [Adjugate pivot](Yin_C_F0435_v1.md#pivot) | Polynomial entries and the nonpivot rows. |
| dependency | [Annular submean estimate](Yin_C_F0469_v1.md#statement) | Deficit estimate at a central good point. |
| dependency | [Row projection argument](Yin_C_F0435_v1.md#row) | Projection of the coordinate axis and volume ratios. |
| dependency | [Polynomial consequence](Yin_C_F0471_v1.md#columns) | Pair recovery on the disk with arbitrary input precision. |
| dependency | [Common space argument](Yin_C_F0452_v1.md#common) | Lifting, dimension count and use of disjoint intervals of gaps. |

### Decision heights-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T23:02 |
| status | proved |
| reason | The separate exterior suprema are comparable after one deletion. The independent review confirms that the existing tail outside a small set suffices and that the final loss is independent of the heights. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Unrestricted heights](#statement) | Disks, typical values and two fixed spaces for true singular directions. |
| argument | [Separate suprema](#proof) | Site inputs, tail and smoothing without a global growth bound. |
| support | [Central comparison](#order) | Probability of certificates, ordered alternatives and the common deletion. |
| support | [Annular tests](#columns) | Polynomial pivot, alternative row bounds, input threshold and fixed pair spaces. |
| support | [Common spaces](#common) | Removal of exceptional axes and subtraction at successive gaps. |
| dependency | [Independent additive model](Yin_C_F0460_v1.md#statement) | Model with the growth hypothesis dropped here. |
| dependency | [Bulk splitting](Yin_C_F0460_v1.md#proof) | Adaptive cutoff, bulk log bound and small rank. |
| dependency | [Ordinary sites](Yin_C_F0460_v1.md#sites) | Adaptation to bulk of norm at most n. |
| dependency | [Grid](Yin_C_F0451_v1.md#disks) | Grid and enlargement. |
| dependency | [Unrestricted height question](../ledger/Yin_L_F0080_v11.md#annuli) | Proposed annular comparison. |
| dependency | [F0012](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Affiliated deformation problem. |
| dependency | [Site estimates](Yin_C_F0457_v1.md#statement) | Exterior, force, normalization, tail off the exceptional set and common axes. |
| dependency | [Mean log deficit of a polynomial](Yin_C_F0449_v1.md#transfer) | Elementary disk deficit estimate. |
| dependency | [Subharmonic smoothing](Yin_C_F0451_v1.md#mesh) | Local convolution estimates and disk removal. |
| dependency | [Ordered star implication](Yin_C_F0471_v1.md#statement) | Ordered comparison, exceptional mass and parameter uniformity. |
| dependency | [Ordinary normalization](Yin_C_F0450_v1.md#statement) | Single and pair bounds in the ordinary coordinates. |
| dependency | [Independent marks](Yin_C_F0441_v1.md#statement) | Candidate representation, weights and eligibility. |
| dependency | [Conditional exposure for a deformation](Yin_C_F0459_v1.md#mesh) | Conditional exposure of ordinary edges only. |
| dependency | [Exterior volume estimate](Yin_C_F0452_v1.md#row) | Projection onto a principal deletion using the leading directions on opposite sides. |
| dependency | [Pivot argument](Yin_C_F0452_v1.md#pivot) | Measurability and marginal extension argument. |
| dependency | [Adjugate pivot](Yin_C_F0435_v1.md#pivot) | Polynomial entries and the nonpivot rows. |
| dependency | [Annular submean estimate](Yin_C_F0469_v1.md#statement) | Deficit estimate at a central good point. |
| dependency | [Row projection argument](Yin_C_F0435_v1.md#row) | Projection of the coordinate axis and volume ratios. |
| dependency | [Polynomial consequence](Yin_C_F0471_v1.md#columns) | Pair recovery on the disk with arbitrary input precision. |
| dependency | [Common space argument](Yin_C_F0452_v1.md#common) | Lifting, dimension count and use of disjoint intervals of gaps. |
| review | [Independent review](../audits/reviews/Yin_R_F0476_v1.md#finding) | Both tail scales, the grid, ordered moves, pivot tests, removal of varying axes and recovery in both orientations. |
