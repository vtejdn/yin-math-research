---
author: Yin
---

# A common space for the first singular direction on disks with an isolated loss

<a id="statement"></a>
## Half precision on each side

Use the [scalar model and notation](Yin_C_F0451_v1.md#statement), with (L-off) and (D-trunc) only, and its [cover and lattice values](Yin_C_F0451_v1.md#disks).
Use any coupling.
Fix a closed annulus \(0<r\le |z|\le R<\infty\), and constants \(a>0,\ \tau>0\) and sufficiently small \(0<\eta<10^{-4}\).
Consider the retained disks meeting this annulus with
\[
              t=v_1-v_0,\qquad h_2=(v_2-v_1)^+,\qquad
                                 t\ge 2h_2+a n .                       \tag{1}
\]
Almost surely for all sufficiently large sizes there are spaces \(U,\widetilde U\subset\mathbb C^O\), each of dimension at most \(25\eta n\), fixed over all such disks.
On a subset of each disk of relative area at least \(1-2/\log n\), unit first right singular vectors \(y,w\) of \(S,S^{\mathsf T}\), respectively, satisfy
\[
               \operatorname{dist}(y,U),\
               \operatorname{dist}(w,\widetilde U)
                                      \le e^{-\ell_1/2+\tau n}.         \tag{2}
\]
The first singular value is simple on these subsets.
One may use any one selection with the simultaneous disk estimates and \(\max |v_j|=o(n\log n)\).
This is the missing first direction for the [projected measurements](Yin_C_F0448_v1.md#statement) in [F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg).

<a id="proof"></a>
## A failure event at one deterministic disk

Write \(b=\log n\), and denote the lattice error \(n/b^{40}\) by \(w_*\).
It suffices to work with \(0<\tau<a/10\).
Use the first three disk estimates only, with the simultaneous lower and upper approximations on relative area at least \(1-b^{-60}\) and the upper bounds on \(D^+\).
Call a point of \(D\) good if all three \(|F_j-v_j|\le w_*\) hold and it avoids the two spectra.
At a good point
\[
        | \ell_1-t |,\ | \ell_2-h_2 |\le 2w_*,
          \qquad s_1/s_2\le e^{-t+h_2+4w_*}.                            \tag{3}
\]
In particular the vectors in (2) are unique up to phase.
Choose Borel representatives.

First consider any deterministic sequence of disks meeting the annulus and triples satisfying (1) with \(t=o(nb)\).
Require the disk estimates just described and \(\|X^\circ\|\le n^2\) on the zero-diagonal part.
At a single disk seek spaces of the form
\[
          \mathbb C^E+V,\qquad E\supset T,\quad |E|\le4\eta n,
                                 \qquad \dim V\le n^{1/10}
\]
in the full space, testing the ordinary vectors extended by zero.
For each orientation separately require distance at most \(e^{-t/2+\tau n/2}\) on good points of relative area at least \(1-1/b\) of the whole disk.
Allow only spans of rational complex columns for \(V\), so the event is Borel.
An estimate with slack in the exponent for a single arbitrary \(V\) suffices by approximation of orthogonal projections at each size.

We claim that the probability of meeting the requirements on the data but failing either space test is below \(n^{-5}\) eventually.
Otherwise pass to a subsequence with at least this probability.
Average over the good points in the disk on this event.
We can fix \(z_0\in D\), hence \(r/2\le|z_0|\le R+1\) for large \(n\), with probability at least \(n^{-5}/2\) of failure with all the stated data and this good point.
All center evaluations below are at \(z_0\).

Use the [ordinary normalization and force bounds](Yin_C_F0450_v1.md#statement) with radius \(R+2\).
On a further restriction of probability at least \(n^{-6}\) we have the size conclusions there and, for all but \(o(n)\) sites, regularity
\[
                             |y_i|,\ |w_i|\ge e^{-b^4}.
\]
Indeed (3) gives the small residual for both unit vectors, so (2) of the ordinary estimate gives this with any fixed small exceptional fraction and failure \(o(n^{-10})\).
Go to zero in steps slowly enough to get a deterministic \(o(n)\) exception bound with failure at most \(n^{-10}\).
Take the event with these requirements, called \(\mathcal F\).
All ordinary assertions below with fixed parameters can still be imposed with loss \(o(n^{-10})\) in the original probability.

<a id="selection"></a>
## Selection in the original product laws

Use the [independent marks](Yin_C_F0441_v1.md#statement), writing \(b_n/n\) for their probability and \(d_{il},d_{li}\) for the two increments.
We give a selection procedure for any sequence of events \(\mathcal A\subset\mathcal F\) of probability at least \(n^{-8}\).
Fix \(0<s<1\) and
\[
           0<\delta<\min\{a/100,\tau/100\},\qquad
                    u=s/2,\qquad 0<\eta'<\min(\eta,u/1000).
\]
Use the [additive graph estimate](Yin_C_F0449_v1.md#statement) with the [larger all-site bound](Yin_C_F0452_v1.md#proof), at threshold \(t/2-2\delta n\), with \(u,\eta'\) and graph parameters \(1/50,1/50,1/200\) for the two powers and the area loss.
The threshold is in range eventually.
Take its \(m_0,\lambda,\varepsilon\) first, and then fix integers
\[
       m'\ge\max(m_0,1000),\qquad B_0=10,\quad
       k>4\cdot 2^{m'}(B_0+4),\qquad r_*=1+2m' k,\quad B_*=(B_0+4)2^{m'} .
\]
On \(\mathcal A\) impose the ordinary conclusions for support bound \(r_*\), \(\kappa<\min(10^{-4},\varepsilon/20)\), and the graph conclusions for cuts at \(\lambda\) and any further fixed finite list of fractions.
This leaves probability at least \(n^{-9}\).
The choice of \(A,T,V_0\) of the ordinary estimate is unchanged.

Suppose on this intersection we can designate at least \(c b_n n\) ordered marked edges within \(V_0\), for fixed \(c>0\), with each initial site regular.
As in the [row selection under successive exposures](Yin_C_F0446_v1.md#proof), fix the candidate data and diagonals, then marks touching \(A\), those touching \(T\), then the rest outside the graph on \(V_0\).
These exposures use only previously determined sets.
Thus the unconditioned interior law is still a product on a fixed eligible graph with \(T,V_0,H=M_{T,T}\), the correction through \(T\) and the scalar
\[
                         B=e^{-n d_n-v_1}\det H
\]
fixed, allowing dependence on \(z\).
By averaging choose data for which the entire intersection has probability at least \(n^{-B_0}\) in that law.
Use the [cube retaining designations](Yin_C_F0442_v1.md#statement).
It chooses a central site \(j\), with its marks varying on a cube of \(m'\) axes.
On an event of probability at least \(n^{-B_*}\) in the original exterior product on \(V_*=V_0\setminus\{j\}\), every corner meets the preceding conditions including the designations on the retained marks.
The eligible cut condition at \(\lambda\) passes to this subgraph.

On the ordinary sites, write
\[
 S(x)=\begin{pmatrix} A_j & b_0+\sum_{p=1}^{m'}x_p b_p\\
                         c_0+\sum_{p=1}^{m'}x_p c_p & Y\end{pmatrix},
                   \qquad x\in\{0,1\}^{m'} .
\]
The central row and column, including the meromorphic terms, are fixed as functions of \(x,z\) across exterior configurations.
Both increments at axis \(p\) use the same set \(J_p=J_p^0\sqcup J_p^1\subset V_*\) of changes, at most \(2k\) sites, disjoint across axes.
At \(l\in J_p^0\) they are \(-d_{jl},-d_{lj}\), and on \(J_p^1\) the positive versions.
Both sets are nonempty, and at every corner the marks \(j\to l,\ l\in J_p^{x_p}\), are designated.
In particular \(j\) is regular at every corner.

Use the notation
\[
       d=B\det Y,\quad J=B\operatorname{adj}Y,\quad H'=Y^{-1},
       \quad f(x)=-H'c(x),\quad g(x)=-b(x)H',\quad s(x)=A_j-b(x)H'c(x).
\]
Here \(b(x),c(x)\) denote the displayed central row and column blocks and superscripts \(0,p\) on \(f,g\) their constant and linear coefficients.
All scaled minors are holomorphic by the full bordered determinant identity.
On \(D^+\), at every corner the upper estimates imply
\[
       |d|,\ \|B\operatorname{adj} S(x)\|\le e^{w_*},
        \quad\|J\|\le e^{h_2+2w_*},\qquad
                        |B\det S(x)|\le e^{-t+w_*}.
\]
For \(J\) bound each entry using \(F_2\).
At \(z_0\) the singular decomposition gives
\[
          B\operatorname{adj} S(x)
                =c_* y w^{\mathsf T}+O(e^{-t+h_2+5w_*}),
                         \qquad |\log|c_*||\le w_* ,
\]
in norm, with the vectors and scalar of that corner.
Indeed the largest singular value equals \(e^{F_1-v_1}\) and the ratio of the next to this one is \(s_1/s_2\).
By the central entry \(|d|\ge e^{-2w_*}\), so \(H'\) exists there and \(\|H'\|\le e^{h_2+4w_*}\).
By the central column and row, uniformly in the sites off \(j\),
\[
       f_i(x)=y_i/y_j+O(e^{-t+h_2+o(n)}),\qquad
       g_i(x)=w_i/w_j+O(e^{-t+h_2+o(n)}).                               \tag{4}
\]
Both responses have norms at most \(e^{o(n)}\), and at regular sites both moduli are at least \(e^{-o(n)}\).

<a id="exterior"></a>
## Few usable sites in the selected cube

At the base \(x=0\), call a regular \(i\ne j\) usable if it passes (2) of the [two-sided row test](Yin_C_F0453_v1.md#statement) with \(H'\) in place of its \(H\).
There is a configuration in the selected exterior event with fewer than \(s n\) usable sites.

To see this, suppose instead that every member of the event has at least this many, along some subsequence.
For each \(i\in V_*\) give irregular configurations at \(i\) label zero.
In each fiber fixing exterior marks off its star, apply the two-sided row test to the remaining members of the event with regular \(i\).
The upper and lower tests follow from the preceding estimates, with \(h=h_2\), \(\gamma=1/400\), and the increments between fiber members have polynomial norms and zero diagonal.
Give the two classes labels one and two.
All estimates are uniform over such finite families, since a violating sequence would also be a sequence in that result.
Use the graph certificate on the exterior event with exponent \(B_*+1\) and these labels.
The labeled version and all choices here concern finite configurations, with Borel tests by evaluation of holomorphic minors, Borel singular bases and area integration.
The probability bound gives a configuration with the certificate.
Choose \(\lfloor un\rfloor\) usable sources in \(V_*\), possible since \(|V_*|=n-o(n)\).

For this configuration form the ordinary columns at the base
\[
              p_0=\binom{d}{d f^0},\qquad p_q=\binom{0}{d f^q},
                                  \qquad 1\le q\le m'.
\]
They are holomorphic of norm at most \(2e^{w_*}\) on \(D^+\) by the central cofactor columns at the base and single changes.
In the rest of this section \(S=S(0)\).
One has
\[
           S p_0=(B\det S)e_j,\qquad (Sp_q)_{O\setminus\{j\}}=-d c_q .
\]
On the good points of \(D\) further require \(|d|\ge e^{-n/b^{10}}\).
The resulting \(\Omega\) has relative area at least \(1-O(b^{-30})\) by submean for \(w_*-\log|d|\) on the disk about \(z_0\) of twice the radius of \(D\), using \(|d(z_0)|\ge e^{-2w_*}\).

For \(P_q=[p_0,p_q]\) every combination has residual supported on \(\{j\}\cup J_q\).
For any coefficients \(\alpha,\beta\), the force bound in the ordinary estimate gives
\[
        \|\alpha p_0+\beta p_q\|\ge
             |d|\max\{|\alpha|,\ n^{-3}\|c_q\|\,|\beta|\} .
\]
Use the central coordinate and then the residual outside it.
The nonzero increments have polynomial lower bounds.
Consequently on \(\Omega\) the change of basis \(C_q\) from (3) of the ordinary estimate has both norms \(\le e^{o(n)}\).
The rows \(t_i=(P_q C_q)_i\) on \(V_*\) satisfy the larger all-site bound and the required fixed norm and directional tests, losing at most \(2\kappa n\) sites for the two norm bounds by testing a single direction for the lower bound.

For a supplied move from a chosen \(i\) to \(l\), apply the first estimate of (3) of the two-sided row test between this configuration and each alternative of that move.
Both alternatives have the same label at \(i\) and belong to the same fiber.
Subtract the estimates and divide by \(d_{il}\) as in the [wedge calculation with pool sites](Yin_C_F0445_v1.md#wedges).
Thus for all except at most 24 indices \(q\), independently of the spectral point, the wedge of row \(i\) of \(P_q\) with row \(l\) corrected by the signed pool list has modulus at most \(e^{-t/2+\delta n+o(n)}\) on \(D\).
The change of basis multiplies this by \(|\det C_q|\le e^{o(n)}\) on \(\Omega\), giving the required graph input.

Apply the [analytic conclusion](Yin_C_F0449_v1.md#analytic), with \(P_q\) extended by zero on \(T\).
Since \(t/b=o(n)\), the distance of \(p_0\) to a fixed space of the required form on all of \(D\) is at most \(e^{-t/2+2\delta n+o(n)}\), using the successful test and the stated order of constants.
On \(\Omega\), \(\|p_0\|\ge |d|\) and the distance of its unit normalization to the line of \(y\) is at most
\[
                      e^{-t+o(n)}/s_2\le e^{-t+h_2+o(n)}
\]
by the residual.
Hence \(y\) passes the single-disk test with slack, by (1) and \(2\delta<\tau/2\).
For the transpose use \(g^{\mathsf T}\), \(b_q^{\mathsf T}\), the second row estimate and the reversed increments.
All bounds are the same, with the same classes and sources.
Use a certificate valid for both families, as allowed by the universal implication, or intersect the two events at cost at most \(2n^{-B_*-1}\).
The winning indices may differ.
Thus \(w\) passes as well, contradicting failure at this base.
This proves the selection with fewer than \(s n\) usable sites.

<a id="pairs"></a>
## From typical pairs to marked pairs

We apply the selection twice.
Call an ordered pair \(j\ne i\) of ordinary sites large when, at the fixed point \(z_0\),
\[
                 |B\det S_{\widehat j\widehat i,\widehat j\widehat i}|
                                                  > e^{-\delta n/2} .  \tag{5}
\]
For each fixed \(0<\omega<1\), the event in \(\mathcal F\) with at least \(\omega n^2\) large pairs has probability below \(n^{-8}\) eventually.
Otherwise use this event for \(\mathcal A\) with \(s=\omega/10\).
As in the [large-pair selection](Yin_C_F0446_v1.md#pairs), at least \(\omega n/3\) regular rows have at least \(\omega n/3\) regular large partners, using the \(o(n)\) exceptions in both roles.
Impose cuts at \(\omega/20\) also, and designate every ordered mark in \(V_0\) from these rows.
At least \((\omega/40)b_n n\) marks are designated by the cut bound.
The selected base then has at least \(\omega n/3\) regular partners of \(j\) with
\[
                  |H'_{ii}|> e^{-\delta n/2}/|d|
                                            \ge e^{-\delta n/2-w_*}.
\]
They are usable, a contradiction.

Let \(\omega\) go to zero in steps so that on \(\mathcal F'\subset\mathcal F\) of probability at least \(n^{-6}-n^{-8}\) there are \(o(n^2)\) large pairs uniformly.
Call \(G\) the set of regular ordinary sites with at most \(o(n)\) large partners, taking the cutoff to be \(n\) times the square root of the fraction bound.
Then \(|G|=n-o(n)\).
Write \(R_i=w_i/y_i\) at regular sites, one elsewhere.
For each fixed \(0<\beta<1\), we claim that the event in \(\mathcal F'\) with at least \(\beta b_n n\) ordered marks \(j\to l\) satisfying
\[
                       \left|1+\frac{R_l d_{lj}}{R_j d_{jl}}\right|
                                                       >\beta          \tag{6}
\]
has probability below \(n^{-8}\) eventually.
If not, take this event for \(\mathcal A\), \(s=10^{-5}\), and additionally impose the graph estimates at \(\beta/40\).
Designate all these marks with both sites in \(V_0\cap G\).
This leaves at least \(\beta b_n n/2\) by the incident-edge bound.
Use the selection to obtain the cube with fewer than \(s n\) usable sites at its base.

<a id="change"></a>
## Cancellation on a group when the inverse is large

We give the details of the [three-corner argument](Yin_C_F0440_v1.md#minor) that require tracking \(h_2\).
Everything in this section is at \(z_0\).
At the base every combination of \(f^0,\ldots,f^{m'}\) with unit coefficient norm has modulus at least \(e^{-o(n)}\) on at least \(0.9n\) sites.
Indeed adjoin central entry one to \(f^0\) and zero to the others.
Their combinations have residual supported on \(j\) and the disjoint groups, with that residual off \(j\) equal to minus the corresponding combination of \(c_p,\ p\ge1\).
The central entry, the force bound and the polynomial lower bounds for the disjoint columns give at least an inverse polynomial for the ordinary norm.
Use (2) of the ordinary estimate, then drop site \(j\).
For the same reason every unit combination of \(H'e_l,\ l\in J_p\), for each \(p\) separately, has this visibility, using central entry zero and force equal to the unit combination of coordinate vectors outside \(j\).

Off at most \(s n+o(n)\) sites of the lower block we have
\[
          |H'_{ii}|<e^{-\delta n},\qquad
      \#\{p\ge1:|f_i^0g_i^p-g_i^0 f_i^p|\ge e^{-t/2+\delta n}\}\le12 .
\]
Over those sites, three distinct positive axes \(p,q,q'\) each lose at most \(0.02n\) sites from the second bound, since the number of losses summed over axes is at most \(12n\) and \(m'\ge1000\).
Use the eight corners with other coordinates zero.
Take \(I\) where all three tests pass, the diagonal bound holds, and all eight corners are regular at the site.
This leaves at least \(0.92n\) sites.
By (4), with \(P_i=g_i^0/f_i^0\), both \(P_i\) and its reciprocal are bounded by \(e^{o(n)}\), and
\[
                     g_i(x)=P_i f_i(x)+O(e^{-t/2+\delta n+o(n)})
                                                            \quad(i\in I).  \tag{7}
\]

For \(l\in J_p^d\), use the three corners with axis \(p\) fixed at \(d\), and axes \(q,q'\) equal to \((0,0),(1,0),(0,1)\), respectively.
By designation, \(l\) belongs to \(G\) in all three, so (5) fails with \(l\) and all but \(o(n)\) partners \(i\).
We may impose this simultaneously for the fixed number of positions and corners, losing also the positions themselves from \(I\).
For the resulting \(i\) and any of these corners write \(f,g,s(x)\) for the corner responses and scalar.
The exact two-site identity gives
\[
 \begin{split}
    \det S(x)_{\widehat i\widehat l,\widehat i\widehat l}/\det Y
       ={}&s(x)(H'_{ii}H'_{ll}-H'_{il}H'_{li})\\
       &+H'_{ii} f_l g_l +H'_{ll} f_i g_i-H'_{il} f_l g_i-H'_{li} f_i g_l .
 \end{split}
\]
The left side is at most \(e^{-\delta n/2+o(n)}\) in modulus, by division by \(d\).
The terms with \(s(x)\) are at most \(e^{-t+2h_2+o(n)}\), and the error of (7) times any entry of \(H'\) and a response is at most \(e^{-t/2+\delta n+h_2+o(n)}\).
Both are at most \(e^{-a n/3}\) by (1).
The term with \(H'_{ii} f_l g_l\) costs \(e^{-\delta n+o(n)}\).
Divide by \(P_i f_i\), whose reciprocal is bounded by \(e^{o(n)}\), obtaining
\[
              H'_{ll} f_i= H'_{il} f_l+(H'_{li}/P_i)g_l
                                     +O(e^{-\delta n/2+o(n)}).          \tag{8}
\]
Take a unit combination of the three equations annihilating the two lists \(f_l,g_l\).
The coefficient norm of the corresponding combination of response columns in the basis of formal coefficients \(0,p,q,q'\) is bounded below by a positive constant, since the sum and the last two of the three weights occur among its entries.
By visibility on \(0.9n\) sites it follows that \(|H'_{ll}|\le e^{-\delta n/2+o(n)}\).
Use the first of the three corners and put \(R'_l=g_l/f_l\) there.
Equation (8) gives \(H'_{li}/P_i=-H'_{il}/R'_l+O(e^{-\delta n/2+o(n)})\).

Now apply the [comparison at both ends](Yin_C_F0440_v1.md#change).
In detail, the estimate on \(g_i^p-P_i f_i^p\), together with the last relation and the polynomial norms of the **increments**, yields
\[
          \sum_{l\in J_p} H'_{il}\left((c_p)_l+(b_p)_l/R'_l\right)
                                            =O(e^{-\delta n/2+o(n)}) .
\]
The common set still has at least \(0.9n\) sites.
Use visibility for the inverse columns on this group to bound the norm of the coefficients by \(e^{-\delta n/2+o(n)}\).
For \(l\in J_p^0\) we have \(R'_l=g_l^0/f_l^0=R_l/R_j+O(e^{-t+h_2+o(n)})\) by (4), and \(|R'_l|\le e^{o(n)}\).
Multiplying by \(R'_l\) and dividing by \(d_{jl}\) contradicts (6) at the base, since \(|d_{lj}/d_{jl}|=1\).
This proves the claimed marked-pair bound.

<a id="phase"></a>
## The phase contradiction and common spaces

Use deterministic minimizers \(p^{(n)}\) of the mark energy and the [annulus exclusion](Yin_C_F0443_v1.md#statement) on \(r/2\le|z|\le R+1\).
Take its permissible deletion fraction \(\delta_0>0\).
Use (2) of the ordinary normalization with fixed \(\kappa<\min(\delta_0/10,1/100)\), so after removing the prescribed \(\lfloor\xi n\rfloor\) largest coordinates of \(y\), its remaining norm \(a(y)\) is at least \(e^{-b^3}\) and every remaining coordinate has modulus at most \(C a(y)/\sqrt n\).
Take the exclusion for \(K=\max(1,2C)\).

As in the [selection of phases](Yin_C_F0446_v1.md#phase), take one configuration per size on the subsequence in \(\mathcal F'\) with this cap, the exclusion whenever its deterministic energy prerequisite holds, the mark conclusions eventually for every fixed rational cut parameter, and (6) failing with thresholds tending to zero off \(o(b_n n)\) ordered marks.
Indeed take decreasing \(\beta\) and increasing finite lists of cuts in sufficiently slow steps.
At each step the removed probability is at most \(n^{-8}+o(n^{-8})\), smaller than \(n^{-6}-n^{-8}\).
By the [ratio conclusion](Yin_C_F0441_v1.md#ratios) the minimizing energy tends to zero, and for \(|\mu_n|=e^{o(n)}\) we have
\[
                          |\mu_n R_i-p_i^{(n)}|=o(1)
\]
uniformly off \(o(n)\) sites.
The modulus bound follows from the median choice and regularity.
Lift \(y,w\) to the original sites by using \(-H^{-1}X_{T,O}y\) for the missing entries of \(y\), and the corresponding transpose lift for \(w\).
Thus their full residuals for \(M,M^{\mathsf T}\) are at most \(e^{-t+2w_*}\).
On the capped set further remove the irregular sites and the ratio exceptions.
The remaining set \(I\) omits at most \(\delta_0 n\) sites in total including \(T\), with
\[
                         c=\|y_I\|\ge a(y)/2
\]
since the cap bounds the squared loss from the further deletions by \(o(a(y)^2)\).
The lifts scaled by \(1/c,\mu_n/c\), respectively, now contradict the exclusion, by the uniform ratio bound on \(I\) and (1).
This proves the single-disk probability claim.

It follows that for some fixed \(\alpha>0\) the bound holds at every sufficiently large size uniformly for the deterministic disk and lattice triples in (1) with \(t\le\alpha nb\).
Otherwise one can take a violating sequence through \(\alpha\downarrow0\).
The deterministic list has size \(n^{1/100+o(1)}\).
Summability gives both spaces eventually on all needed disks, since the full norm requirement holds eventually almost surely and all the chosen \(t\) are uniformly \(o(nb)\).
Here and throughout only single-size probability estimates use the independent mark representation.

Finally use the [exterior inequality](Yin_C_F0434_v1.md#random) with initial set \(T\) and parameter \(\lfloor10\eta n\rfloor\), for sufficiently small \(\eta\).
Lift each \(y\) as above, on all points passing its space test in a disk.
The lift still has the same distance bound since \(E\supset T\), and the residual is bounded by \(e^{-t+2w_*}\).
The [removal of varying exceptions](Yin_C_F0434_v1.md#statement) gives a common set of at most \(20\eta n\) axes and at most \(3(1+n)^{\log_4 3}n^{1/10}\) further dimensions per disk, in total \(o(n)\) further dimensions.
Sum and project to \(O\).
The loss \(e^{O(b^2)}\) is absorbed by the slack from \(\tau/2\) to \(\tau\) using (3).
The transpose argument gives \(\widetilde U\).
Intersect the two good regions to obtain (2).

## Current assessment

[Selected decision](#decision-first-reviewed)

## Assessment history

### Decision first-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T21:34 |
| status | open |
| reason | The two-sided row test confines both singular directions unless the marked ratios give the excluded phase on the annulus. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Isolated first loss](#statement) | Fixed left and right spaces for a prescribed annulus and arbitrarily small linear precision loss. |
| argument | [Local probability](#proof) | Good centers, measurable plane tests and uniform coordinate lower bounds. |
| support | [Central cube](#selection) | Order of exposures, designation, general normalizing multiplier and cofactor estimates. |
| support | [Usability](#exterior) | Classification and two exterior applications to the ordinary columns. |
| support | [Two applications](#pairs) | From many large minors to many violating marks. |
| support | [Changed positions](#change) | Control of the terms involving the inverse, visibility of the forced columns and the marked ratio. |
| support | [Annulus](#phase) | Contradiction, uniform summability and removal of disk-dependent axes. |
| dependency | [Scalar model and notation](Yin_C_F0451_v1.md#statement) | Model, ordinary complement, spectra and normalizations. |
| dependency | [Cover and lattice values](Yin_C_F0451_v1.md#disks) | Sizes, upper and typical values and the number of deterministic tests. |
| dependency | [Projected measurements](Yin_C_F0448_v1.md#statement) | Use of the pair of half-precision estimates. |
| dependency | [F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Scalar convergence target. |
| dependency | [Ordinary normalization and force bounds](Yin_C_F0450_v1.md#statement) | Site measurability, force, cap, basis changes, uniform rates and eventual norm bound. |
| dependency | [Independent marks](Yin_C_F0441_v1.md#statement) | Candidate graph, marked increments, cuts, incident counts and energy. |
| dependency | [Additive graph estimate](Yin_C_F0449_v1.md#statement) | Labels, simultaneous moves, loss of tests and additive threshold. |
| dependency | [Larger all-site bound](Yin_C_F0452_v1.md#proof) | Validity for the larger bound on rows outside the good set. |
| dependency | [Row selection under successive exposures](Yin_C_F0446_v1.md#proof) | Exposure procedure and selection in the unconditioned product. |
| dependency | [Cube retaining designations](Yin_C_F0442_v1.md#statement) | Preservation of designated positions over a common exterior event of at least inverse polynomial probability. |
| dependency | [Two-sided row test](Yin_C_F0453_v1.md#statement) | Borel classes, usability and common exceptional indices for opposite orientations. |
| dependency | [Wedge calculation with pool sites](Yin_C_F0445_v1.md#wedges) | Signed pools and subtraction of the two comparisons. |
| dependency | [Analytic conclusion](Yin_C_F0449_v1.md#analytic) | From the normalized rows to fixed spaces over the disk. |
| dependency | [Large-pair selection](Yin_C_F0446_v1.md#pairs) | Counting regular partners of the central site. |
| dependency | [Three-corner argument](Yin_C_F0440_v1.md#minor) | Exact two-site identity and three independent corners. |
| dependency | [Comparison at both ends](Yin_C_F0440_v1.md#change) | Testing the coefficients against the inverse column family. |
| dependency | [Annulus exclusion](Yin_C_F0443_v1.md#statement) | Exclusion with deterministic phases and no norm bound on deleted coordinates. |
| dependency | [Selection of phases](Yin_C_F0446_v1.md#phase) | Selection in steps with a fixed cap. |
| dependency | [Ratio conclusion](Yin_C_F0441_v1.md#ratios) | Near cancellation on most marks yields the minimizing phases up to a common multiplier. |
| dependency | [Exterior inequality](Yin_C_F0434_v1.md#random) | Uniform exterior inequality from initial set T. |
| dependency | [Removal of varying exceptions](Yin_C_F0434_v1.md#statement) | Quantitative reduction in dimension and loss of precision. |

### Decision first-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T21:39 |
| status | proved |
| reason | Two applications of the cube selection and the annulus exclusion give common half-precision spaces on the isolated disks. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Isolated first loss](#statement) | Fixed left and right spaces for a prescribed annulus and arbitrarily small linear precision loss. |
| argument | [Local probability](#proof) | Good centers, measurable plane tests and uniform coordinate lower bounds. |
| support | [Central cube](#selection) | Order of exposures, designation, general normalizing multiplier and cofactor estimates. |
| support | [Usability](#exterior) | Classification and two exterior applications to the ordinary columns. |
| support | [Two applications](#pairs) | From many large minors to many violating marks. |
| support | [Changed positions](#change) | Control of the terms involving the inverse, visibility of the forced columns and the marked ratio. |
| support | [Annulus](#phase) | Contradiction, uniform summability and removal of disk-dependent axes. |
| dependency | [Scalar model and notation](Yin_C_F0451_v1.md#statement) | Model, ordinary complement, spectra and normalizations. |
| dependency | [Cover and lattice values](Yin_C_F0451_v1.md#disks) | Sizes, upper and typical values and the number of deterministic tests. |
| dependency | [Projected measurements](Yin_C_F0448_v1.md#statement) | Use of the pair of half-precision estimates. |
| dependency | [F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Scalar convergence target. |
| dependency | [Ordinary normalization and force bounds](Yin_C_F0450_v1.md#statement) | Site measurability, force, cap, basis changes, uniform rates and eventual norm bound. |
| dependency | [Independent marks](Yin_C_F0441_v1.md#statement) | Candidate graph, marked increments, cuts, incident counts and energy. |
| dependency | [Additive graph estimate](Yin_C_F0449_v1.md#statement) | Labels, simultaneous moves, loss of tests and additive threshold. |
| dependency | [Larger all-site bound](Yin_C_F0452_v1.md#proof) | Validity for the larger bound on rows outside the good set. |
| dependency | [Row selection under successive exposures](Yin_C_F0446_v1.md#proof) | Exposure procedure and selection in the unconditioned product. |
| dependency | [Cube retaining designations](Yin_C_F0442_v1.md#statement) | Preservation of designated positions over a common exterior event of at least inverse polynomial probability. |
| dependency | [Two-sided row test](Yin_C_F0453_v1.md#statement) | Borel classes, usability and common exceptional indices for opposite orientations. |
| dependency | [Wedge calculation with pool sites](Yin_C_F0445_v1.md#wedges) | Signed pools and subtraction of the two comparisons. |
| dependency | [Analytic conclusion](Yin_C_F0449_v1.md#analytic) | From the normalized rows to fixed spaces over the disk. |
| dependency | [Large-pair selection](Yin_C_F0446_v1.md#pairs) | Counting regular partners of the central site. |
| dependency | [Three-corner argument](Yin_C_F0440_v1.md#minor) | Exact two-site identity and three independent corners. |
| dependency | [Comparison at both ends](Yin_C_F0440_v1.md#change) | Testing the coefficients against the inverse column family. |
| dependency | [Annulus exclusion](Yin_C_F0443_v1.md#statement) | Exclusion with deterministic phases and no norm bound on deleted coordinates. |
| dependency | [Selection of phases](Yin_C_F0446_v1.md#phase) | Selection in steps with a fixed cap. |
| dependency | [Ratio conclusion](Yin_C_F0441_v1.md#ratios) | Near cancellation on most marks yields the minimizing phases up to a common multiplier. |
| dependency | [Exterior inequality](Yin_C_F0434_v1.md#random) | Uniform exterior inequality from initial set T. |
| dependency | [Removal of varying exceptions](Yin_C_F0434_v1.md#statement) | Quantitative reduction in dimension and loss of precision. |
| review | [Independent review](../audits/reviews/Yin_R_F0458_v1.md#finding) | Entire probability argument with the allowed inverse growth, both orientations, loss counts, selection of phases and simultaneous disks. |
