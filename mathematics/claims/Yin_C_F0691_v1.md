---
author: Yin
---

# A simultaneous singular value estimate for coupled channel maps

<a id="statement"></a>
## The stack of active outputs

In the [singular evaluation problem](../tasks/Yin_T_F0012_v4.md#axis-b-operators) use the hypotheses and choices of [the logarithmic cutoff](Yin_C_F0632_v1.md#statement), including (L-off), (D-trunc), arbitrary coupling over the sizes and injectivity of \(Q(s)\).
The ordinary sites and \(E_0\) will be the same, with the schedule as in [the source construction](Yin_C_F0632_v1.md#sources).
Use the same transformed pencil \(\widehat H\), the extended channel system \(\mathcal H\) of (7) there and its channel dimension \(D\).
Write \(m=p'>0\) for the total number of nonconstant channels, counting all copies and coordinates.
Use \(J\) to inject them into the changed middle block, appending zeros on the two extra summands when working on \(\mathcal H\).
Let \(Z\) denote the compression of the changed \(N_z^{-1}\) in that comparison, more precisely the inverse of the changed completion compressed on both sides to the active channels on \(E_0^\perp\).

Over the fixed coefficient field let \(\mathscr I\) be the stable power of the input noise ideal of \(\mathcal H\), in the [normalization by one substitution](Yin_C_F0628_v1.md#actions).
This means the stabilized member of the descending sequence of channel ideals obtained by taking successive powers, possible by finite dimension.
Allow all matrices \(D_t\) of order \(m\) satisfying
\[
           \|D_t\|\le1,\qquad
           J D_t J^*\in\sum_{j>0}\mathcal H_j\mathscr I ,
                       \qquad 1\le t\le L .                            \tag{1}
\]
Here and below use the evaluated spaces on regular sheets and a fixed finite \(L\ge1\).
Exclude the finitely many singularities for the field bases, inversions and rank choices.
In particular (1) allows the whole active corner of the normalized space of maps from input to output, after the norm restriction.
There is no requirement that the maps be block diagonal in the flag.

For a matrix \(X\) on the \(m\) channels and a common site space put
\[
 \mathcal B(X)=\operatorname{col}_{t=1}^L (D_t\otimes I)X,\qquad
 b_d(X)=\inf_{P\in{\rm GL}_m(\mathbb C)}
    s_d^\downarrow\big((I_L\otimes P\otimes I)\mathcal B(X)
                                                (P^{-1}\otimes I)\big),
\]
continuing the decreasing singular values by zero.
Each coefficient is applied before the similarity.
Almost surely eventually on each regular compact set, off sets of area tending to zero, simultaneously on all sheets and for **every** list (1),
\[
 \log^+ b_d(Z)\le C\log(e n/d)+C_n\log^+(C m_n/d)+C
          \quad(C_0\log n\le d\le n),\qquad
          C_n=O(\log n),\qquad C_n m_n=o(n).                         \tag{2}
\]
Here \(m_n\) is the threshold of the ordinary site construction.
The same conclusion holds for any further compression by common site isometries on the two sides with equal new dimensions.
The matrices and compressions may depend on the sample and level.
Any fixed bound in place of one in (1) only changes constants.

Thus the singular value hypothesis (7) of [the rank reduction with coupled coefficients](Yin_C_F0690_v1.md#statement) holds for the two slots per perturbation with maps satisfying (1).
For that reduction the other condition, a derivative bound on the specified forms, still has to be proved.

<a id="argument"></a>
<a id="corner"></a>
## The two channel spaces used for observation

The pure input and output selectors \(e=JJ^*\) of all the active channels belong to every power of the corresponding noise ideals.
Indeed sum the pure selectors extended by zero as in [the enlarged system calculation](Yin_C_F0632_v1.md#observations).
This gives separate input and output actions on the same coordinate positions.
On the input side we will use bounded maps from the last quotient of a scalar observation.
On the output side only the pure selector will be needed.

For clarity let \(U=\sum_j\mathcal H_j\otimes U_j\), \(U_0=I\), be the invertible substitution and let \(\mathscr R_a\) be the amplified input algebra at this order \(a\).
The corresponding output algebra is \(U\mathscr R_a U^{-1}\).
The normalized space from input to output is the channel space of \(U\mathscr R_a\).
It factors with all auxiliary matrix units because this space is a bimodule for those algebras.
Its active corner at the amplified order lies in \(U\mathscr I_a\), where \(\mathscr I_a=\mathscr I\otimes M_a\), since the right selector is in that ideal and the left selector is in the output algebra.
In fact the channel space of \(U\mathscr I_a\) equals \(\sum_{j>0}\mathcal H_j\mathscr I\).
To see this use [the first-noise calculation (2)](Yin_C_F0688_v1.md#algebra) at any index where the two successive powers agree.
The calculation only replaces the normalized drift by the identity minus the normalized noises, then moves any auxiliary unit before the first noise past \(U\) using the commutator there.
It applies to the present \(\mathcal H\) without a restriction on the number of types.
This proves the assertion about the active corner.
The same corner for \(\widehat H\) alone extends by zero to the one used here.
Lift its middle word expressions in the normalized input algebra by evaluating them on the direct sum with both extra summands and then apply the two pure selectors.

For (1) we may therefore write
\[
                 J D_t J^*=\sum_{j>0}\mathcal H_j R_{tj},
                        \qquad R_{tj}\in\mathscr I,                   \tag{3}
\]
with coefficients bounded on every regular compact in a fixed field basis.
Indeed choose independent images spanning the sum and invert a fixed nonzero minor there.
Each basis action is a combination of words with arbitrarily many noise letters, using a fixed sufficiently high power.
By [the trace observation and successive quotients](Yin_C_F0623_v1.md#active), on a family of columns \(\mathbf x\) of the extended system and a row \(\rho\) of length \(D\), write \(Y_\rho\) for the final input coordinates of the minimal system on \(D\) copies with trace observation, inserting \(\rho_i\mathbf x\) in copy \(i\).
Thus the observation is \(\rho\mathbf x\), and \(Y_\rho\) is complex linear in \(\rho\).
For \(R\) in the chosen basis of \(\mathscr I\), the scalar at each site \(\rho R\mathbf x\) is a bounded linear image of \(Y_\rho\) by multiplying the trace row by this action.
The bound is independent of \(\rho,\mathbf x\).
The same applies to the transpose with the transposed output selector.
These estimates apply on column restrictions, always using the same fixed quotient maps.

<a id="balance"></a>
## Balancing rectangular frames

Suppose \(b_d(B)>2h\), \(h>0\), for some square \(B\) on \(m\) channels and \(s\) source coordinates.
In the next formulas we suppress identity factors on site or source coordinates.
There is a \(P\) such that for
\[
           B'=\operatorname{col}_t P D_t B P^{-1}
\]
the singular frames on values above \(h\), weighted as below, give \(U=\operatorname{col}_t U_t,V\) with
\[
       B'V=U\Sigma,\qquad (B')^*U=V\Sigma,\qquad
       \|U\|,\|V\|\le1,\qquad \|\Sigma^{-1}\|\le1/h .
\]
Here \(\Sigma\) is the corresponding diagonal of singular values.
There are vectors \(v_0,w_0\in\mathbb C^m\) with \(|w_0^*v_0|\ge1/2\) and for every row \(\ell\) on the \(m\) channels
\[
  \begin{split}
     \sum_t\|\ell U_t R\|_{\rm HS}^2&\ge c d|\ell v_0|^2,\\
            \|\ell V R\|_{\rm HS}^2&\ge c d|\ell w_0|^2                 \tag{4}
  \end{split}
\]
for each isometric column restriction \(R\) of codimension at most \(\delta d\), with \(c,\delta>0\) depending only on \(m,L\).

Use [the orbit minimization and row estimate (5)](Yin_C_F0632_v1.md#balance).
Minimize \(\operatorname{Tr}\varphi(B'(B')^*/h^2)\) with the same \(\varphi\) over the closure of this rectangular orbit.
The sublevels are compact as before.
At a minimum vary on the left by \(I_L\otimes\exp(tJ_1)\) and on the right by \(\exp(-tJ_1)\) for every Hermitian channel matrix \(J_1\).
With \(f(x)=x\varphi'(x)\) the derivative divided by two is
\[
     \operatorname{Tr}((I_L\otimes J_1)f(B'(B')^*/h^2))
       -\operatorname{Tr}(J_1 f((B')^* B'/h^2)).
\]
Polynomial interpolation on the two spectra, including zero, justifies differentiation as in the square case.
Hence the partial traces on the \(m\) channels agree, summing over **all** slots on the left.
The common matrix \(\Gamma\) has largest eigenvalue \(\lambda\ge3d/(4m)\), since \(f\ge3/4\) on \([4,\infty)\).
Choose a unit eigenvector \(e_1\) for \(\lambda\).
Pass to an actual orbit point with both partial traces within \(\lambda/100\) of \(\Gamma\).
Weight the two singular frames on the right by \(f(\Sigma^2/h^2)^{1/2}\).

Use the row estimate (5) there separately on \(W=[U_1\ \cdots\ U_L]\) and \(W=V\), allowing column loss \(L\lfloor\delta d\rfloor\) and \(\lfloor\delta d\rfloor\), respectively.
Its volume proof works for every linear map of rows to matrices.
The resulting common restriction has codimension at most \(mL\lfloor\delta d\rfloor\) in each case.
Its cost in partial trace norm is at most \(mL^2\delta d\), since \(\|W\|\le\sqrt L\).
Take \(\delta\le 1/(100m^2 L^2)\).
The two restricted partial traces are within \(\lambda/20\) of \(\Gamma\).
Applying them to \(e_1/\lambda\) gives \(v_0,w_0\).
Each vector is within \(1/20\) of \(e_1\).
Cauchy–Schwarz for the positive partial traces and the factor \(2m\) in that row estimate give (4), using \(L\) copies of the same restriction on the horizontal matrix.

<a id="sources"></a>
## Common scalar sources

Begin with \(s=\lfloor m_n/8\rfloor\), using the initial \(T\), its complement \(O\) and \(E_0\) of the source construction.
Use one independent pair of Gaussian matrices \(S_0,T_0\) with \(n\) rows and \(s\) columns, repeated identically on **every** active channel.
Their entries on \(O\) are independent centered circular Gaussians of absolute second moment \(1/n\) and entries on \(T\) are zero.
Denote by \(\Pi_S,\Pi_T\) the corresponding source projections for \(E_0^\perp\), also common to every channel.
Write \(S=S_0\Pi_S,T_1=T_0\Pi_T\) in the corresponding site coordinates and set \(B=T_1^* Z S\).
All channel matrices commute through these maps, with the site dimensions adjusted.

We can use (7) and (8) of the source construction without changing either physical system.
Exact solvability there uses the restrictions on the images of the sources, with no assumption that different channels are independently sampled.
In particular for \(a=\Pi_S a,\ b'=\Pi_T b'\), there are linear solutions \(\mathbf x=(x,w,\xi),\ \mathbf y=(y,\zeta,\widetilde w)\) with
\[
  T_0^* X(\mathbf x)=B a,\qquad S_0^* Y(\mathbf y)=B^* b',
  \qquad X(\mathbf x)=J^* x+\mathcal E w,\quad
         Y(\mathbf y)=J^* y+\mathcal E\widetilde w .
\]
Here \(J\) in the expressions with \(x,y\) denotes the injection before appending the two extra summands.

Suppose \(d\le s,\ b_d(B)>2e^{t_d}\), using \(t_d,\alpha_d=e^{-t_d/4}\) of (9) in the [observation argument](Yin_C_F0632_v1.md#observations) with constants to be enlarged.
Take the frames above for \(h=e^{t_d}\) and put
\[
             a=P^{-1}V\Sigma^{-1},\qquad
             b'=\sum_t D_t^* P^* U_t\Sigma^{-1}.
\]
The right and left positive singular spaces are in the ranges of \(\Pi_S\) and \(I_L\otimes\Pi_T\), respectively, since \(B=\Pi_T B\Pi_S\).
Thus the constraints hold.
We have
\[
 \|P a\|\le e^{-t_d},\qquad
 P D_t T_0^*X(\mathbf x)=U_t,\qquad
 P^{-*} S_0^*Y(\mathbf y)=V .                                        \tag{5}
\]
The formula for \(b'\) will control its contribution directly, without estimating \(\|P^{-*}b'\|\).

<a id="pairing"></a>
## A channel pairing extracted from right observations

Set \(w_*=J P^* w_0\) on the extended output space.
One needs a right witness \(v\) which pairs with \(w_*\) through a **single** noise and survives small column losses in the observation argument.
In general pulling back \(v_0\) through one of the \(D_t\) is not available.

Use \(Y_\rho\) of the right columns restricted to \(O\), retaining every quotient coordinate on these sites.
Let \(D_{\rm q}\ge1\) bound the number of these coordinates per site on either side, fixed independently of \(n\).
Take \(\gamma>0\) with \(D\gamma\le\delta/2\) and put
\[
                  g(\rho)=d^{-1/2}\min_R\|Y_\rho R\|_{\rm HS},
                        \qquad \operatorname{codim}R\le\gamma d .
\]
By the same row estimate (5) used in balancing, now on the linear map \(\rho\mapsto Y_\rho\), a single projection \(Q_1\) of codimension at most \(D\lfloor\gamma d\rfloor\) satisfies
\[
               d^{-1/2}\|Y_\rho Q_1\|_{\rm HS}\le 2Dg(\rho)
                                 \quad\text{for all }\rho .            \tag{6}
\]
It is equivalent here to use an isometry onto the range in place of a projection.

For \(j>0\) put \(\rho_j=w_*^*\mathcal H_j\).
The projected scalar test \(T_1^*\), extended by zero off \(E_0^\perp\), kills \(\mathcal E w\) and all sites in \(T\).
Since \(U_t\) already satisfies the source projection, (3) and (5) give
\[
       w_0^* U_t Q_1
          =T_1^*\left(\sum_{j>0}\rho_j R_{tj}\mathbf x\right)Q_1 .
\]
The right hand side has Hilbert–Schmidt norm bounded by \(C\sum_j\|Y_{\rho_j}Q_1\|_{\rm HS}\), on the simultaneous Gaussian norm event.
Indeed the coefficients of (3) in the fixed actions are bounded and \(T_1^*\) acts just on sites.
The sum of squared norms on the left is at least \(c d/4\) by (4).
Choose \(j_*\) for which \(\|Y_{\rho_{j_*}}Q_1\|_{\rm HS}\ge c'\sqrt d\).
Compose \(\rho\mapsto d^{-1/2}Y_\rho Q_1\) with a complex linear functional of Hilbert–Schmidt dual norm one attaining the norm at that argument.
Write the result as \(\rho v\) for a column \(v\in\mathbb C^D\).
We have
\[
                 |w_*^*\mathcal H_{j_*}v|\ge c',\qquad
                 |\rho v|\le2D g(\rho).                              \tag{7}
\]
The bounds do not require a separate estimate on the norm of either witness.

For the conjugated left columns use the corresponding coordinates \(\widetilde Y_\rho\) of the transpose system.
Its pure selector gives \(\rho JJ^{\mathsf T}\overline{\mathbf y}\) as a bounded image of these coordinates.
Applying the common \(\overline S^*\) to the scalar site column after restriction \(R\) gives
\[
          (\rho J\overline{P^*})\overline V R ,
\]
where the kernel components are killed and (5) is used on the range of \(\Pi_S\), with conjugation.
By the second inequality of (4), also valid on conjugating the data and the restriction, this gives
\[
        \|\widetilde Y_\rho R\|_{\rm HS}\ge c''\sqrt d\,
                 |\rho\overline{w_*}|\qquad
                 (\operatorname{codim}R\le\gamma d).                  \tag{8}
\]

<a id="visibility"></a>
## Many visible sites on each side

For \(R\) of codimension at most \(\gamma d/2\) let \(f(l)\) be the sum of squared site Hilbert–Schmidt norms of \(Y_\rho R\) on \(O\) after deleting the \(l\) largest.
Further require all its coordinates to vanish at the \(l_0=\lfloor\gamma d/(4D_{\rm q})\rfloor\) largest sites.
This costs at most \(D_{\rm q} l_0\) extra columns.
Use (7) on this restriction.
The result is \(f(l_0)\ge c d|\rho v|^2\), since the extra restriction can only decrease each remaining norm.
Equation (8) gives the same estimate with \(\overline{w_*}\) on the other side.

From this starting value apply the recurrence and upper implication in [the two visibility estimates](Yin_C_F0632_v1.md#observations).
In detail the distinct source columns in the exterior estimate number only \(2s\).
All right sides of the quotient equations are still in their span plus omitted ranges, with unrestricted coefficients, and the final noise maps are jointly injective.
The source groups come from two additional independent GUE colors on the omitted first \(s\) columns for the upper implication.
Repetition in the source does not introduce any extra constraint in the estimates allowing arbitrary coefficients.
Thus at the fixed small fraction \(\xi_*\), the recurrence gives
\[
  f(\lfloor\xi_* n\rfloor)\ge c d|\rho v|^2
   \exp\{-C_1\log(e n/d)-C_{1,n}\log^+(C_1m_n/d)\}
\]
with \(C_{1,n}=O(1+c_\sigma^{-1})\) for the ordinary exterior constant \(c_\sigma\).
If fewer than \(n/4\) sites in \(O\setminus A_{\rm res}\) satisfy
\[
                         \|\rho\mathbf x_i R\|\ge\alpha_d|\rho v|,       \tag{9}
\]
the vector estimate and Gaussian combination there give the upper bound \(C_2 n\alpha_d^2|\rho v|^2\).
A zero threshold already gives (9) on all those sites.
For a positive threshold the bounds contradict one another on taking the constants in \(t_d\) sufficiently large.
The same reasoning applies to \(\overline{\mathbf y},\overline{w_*}\).
All these implications hold outside the simultaneous summable exceptions there, with \(\gamma,D_{\rm q}\) fixed before the thresholds.
In particular they require no choice of the channel maps or restrictions before the array is seen.

<a id="deletion"></a>
## Row deletion with the channel maps as parameters

Use [simultaneous deletion (14)–(18)](Yin_C_F0632_v1.md#rows), with \(\delta\) there replaced by \(\gamma\).
In particular \(\Lambda\) is a uniform subset of \(\lfloor\gamma d/(8D)\rfloor\) good sites outside \(T\cup A_{\rm res}\) and \(I=[n]\setminus\Lambda\).
On the frame event, a fixed positive fraction of choices yield a fixed positive fraction of sites \(i\in\Lambda\) with a unit left combination \(\mathbf y'\) vanishing on \(\Lambda\setminus\{i\}\) and
\[
                         |(\mathbf y'_i)^*\mathcal H_{j_*}v|
                                      \ge c'\alpha_d .
\]
Indeed condition on the other positions, impose their at most \(D(|\Lambda|-1)\) constraints and apply the left version of (9) with (7).
Linearity of expectation and the upper bound \(|\Lambda|\) for the count give the two fractions.

Fix \(\varepsilon>0\) and initially require \(\varepsilon\|\mathbf x\|\le1\).
On the same domain of right equations restricted to \(I,I\), replace the squared norm (15) there by
\[
       e^{2t_d}\|P a'\|^2+\sum_t\|P D_t T_{0,I}^* X(\mathbf z)\|^2
                                    +\varepsilon^2\|\mathbf z\|^2.     \tag{10}
\]
For a successful \(i\), with left combination coefficients \(u\) of norm one, take \(\rho=(\mathbf y'_i)^*\).
The difference of the equations is the same functional (16) with value
\[
    \sum_t(U_t\Sigma^{-1}u)^*P D_t T_{0,I}^*X(\mathbf z)
                              -Y(\mathbf y')^* S_0 a' .
\]
By Cauchy–Schwarz on the stack, \(\|U\|\le1\) and (5), its dual norm is at most \(2 e^{-t_d}\).
Hence the strict test (18) holds for \(\lambda(\rho)=\rho\mathcal H_{j_*}v\) with threshold \(3e^{-t_d}/(c'\alpha_d)\).
For the revealed coefficient condition take arbitrary \(\rho\) with \(\lambda(\rho)=1\) and a dual subspace of dimension at most \(D\).
Right combinations vanishing on \(\Lambda\) and annihilated by that subspace cost at most \(D|\Lambda|+D\le\gamma d/2\) columns for \(d\ge C_0\log n\) and large \(n\).
The restricted right columns paired with their source coefficients have norm at most \(\sqrt3\) on every unit combination in (10), by (5) and the extra condition.
Thus (9) for \(\rho\mathcal H_{j_*}\) gives the coefficient distance at least \(\alpha_d/\sqrt3\) on at least \(n/8\) fresh sites.
Here the zero conditions remove the deleted sites from consideration at positive threshold.

For fixed parameter values the domain and norm use only revealed data.
Include the real and imaginary parts of the \(D_t\) along with \(P,v\) in [the uniform sign count and symmetrization](Yin_C_F0632_v1.md#uniform).
The domain basis is independent of the parameters and (10) has positive definite Gram matrix of degree at most four, still in dimension \(O(n)\).
Thus the negative eigenvalue tests after clearing the positive denominators have degree \(O(n)\) in a fixed number of variables.
One may allow arbitrary \(D_t\) in the count and restrict to the revealed coefficient condition.
The normalized threshold divided by the coefficient distance is \(O(e^{-t_d/2})\).
The same conditional comparison with independent copies of the fresh rows gives the bound \(2 n^{C_3}\exp(-c_3|\Lambda|)\) for occurrence of the required fraction of successes with any such parameters.
This uses the fixed-parameter estimate only on the revealed condition and the sign count on the rows and their copies.
Average over the subset, let \(\varepsilon\downarrow0\) and increase \(C_0\).
At a fixed level the failure probability for \(b_d(B)\le2e^{t_d}\) for all lists (1), summed over the indicated indices through \(s\), is \(O(n^{-12})\) apart from the simultaneous sample exceptions.
All existential tests including (1) use finite real polynomial descriptions as in that count, using projection matrices for restrictions.
The singular value infimum can equivalently be tested with real quantifiers.

<a id="transfer"></a>
## Transfer and the larger indices

Conditionally on the arrays and both projections, the retained scalar matrices have independent Gaussian coordinates as in [the transfer estimate (21)–(23)](Yin_C_F0632_v1.md#transfer).
The lost widths are at most \(2q\dim\ker Q=o(s)\).
The proof of (21) there applies to a matrix repeated on any fixed number of channels by using one component of norm at least the reciprocal square root of that number for a unit vector.
The upper bound follows by summing component bounds.
Thus the rational filter estimate (22) applies with \(m\) copies on the right and \(Lm\) on the left.
Apply it to
\[
                       A=\operatorname{col}_t P D_t Z P^{-1}
\]
with \(S\), then condition also on \(S\) and apply it to \((A S)^*\) with \(I_L\otimes T_1\).
These are the same bounded-degree parameter families allowed in (22) when \(P^{-1}\) and all the \(D_t\) are included as independent parameters.
In particular the test matrices chosen after seeing the Gaussians are covered.
The intertwinings yield, uniformly for the lists,
\[
                 b_d(B)\ge c(s/n)b_d(Z),\qquad 1\le d\le c_1 s ,
\]
except with probability at most \(n^{C_4} e^{-c_4s}\).
Taking the infimum is legitimate because the inequalities hold simultaneously for all \(P\).
Absorb \(\log(n/s)\) into \(\log(e n/d)\).
For every fixed \(R_*>1\) extend (2) to \(d\le R_*m_n\) by monotonicity from \(\lfloor c_1s\rfloor\), increasing the constant inside the second logarithm to keep it bounded below by a positive constant on this additional range.

Finally take \(R_*>8D_{\rm q}/\gamma\) and the [second test on larger indices](Yin_C_F0632_v1.md#large).
Use fresh sources with \(s=\lfloor\kappa_0 n\rfloor\) and \(R_*m_n<d\le s\).
Now \(l_0\ge m_n\) eventually, so only the second exterior range is needed.
Its Gaussian net cost uses \(2s\) columns.
In the upper implication for (9) only, enlarge \(T\) to \(T\cup[s]\) as in that test, using the two omitted GUE groups off this set.
First choose the same sufficiently small \(\xi_*\), then \(\kappa_0\) small relative to \(\xi_*\), the net bound and the permitted omitted fraction.
The small observations still include \(n/3\) sites and at least \(\xi_* n/2\) of the large quotient sites remain whenever that argument tests the upper bound.
This gives the same conclusions with \(t_d=C\log(e n/d)+C\).
The deletion domains still have size \(O(n)\) and the column restrictions are unchanged as fractions of \(d\).
Transfer up to \(c_1s\) and monotonicity thereafter give (2) through \(n\).

The simultaneous sample exclusions are eventually absent almost surely.
For the remaining bounds integrate over each regular compact and the finitely many sheets.
The Markov bound at area \(n^{-2}\) is summable since \(s/\log n\to\infty\) in both tests.
The finitely many singular levels at each size can be discarded.
Exhaustion gives (2) on the extension and the conclusion descends to the original arrays, since the statement uses no Gaussian tests.
Further common compression on sites intertwines both the coefficients and the similarities, so for each \(P\) every singular value can only decrease.
This completes the proof.

## Current assessment

[Selected decision](#decision-simultaneous-stack-reviewed)

## Assessment history

### Decision simultaneous-stack-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T05:15 |
| status | open |
| reason | The right observation is chosen after balancing the stacked maps, with the original left selector and a modified norm on the common restricted equations. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Simultaneous estimate](#statement) | All lists in the normalized active corner, pointwise singular values down to logarithmic index and further common compressions. |
| argument | [Proof](#argument) | Whole argument including both ranges of indices and all sheets. |
| support | [Rectangular balancing](#balance) | Common overlap after column deletion in horizontally concatenated frames. |
| support | [A visible pair](#pairing) | Right witness recovered from the observed quotient and left selector. |
| support | [Row test](#deletion) | Revealed conditions and signs for all channel maps and similarities. |
| support | [singular evaluation problem](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Use for the full-sequence Moore–Penrose comparison. |
| dependency | [the logarithmic cutoff](Yin_C_F0632_v1.md#statement) | Array and compact hypotheses, threshold and geometry of the initial compression. |
| dependency | [the source construction](Yin_C_F0632_v1.md#sources) | Extended equations (7), linear solutions (8), projections and ordinary schedule. |
| dependency | [normalization by one substitution](Yin_C_F0628_v1.md#actions) | Fixed substitution, factored input and output algebras and common coordinates. |
| dependency | [the rank reduction with coupled coefficients](Yin_C_F0690_v1.md#statement) | Singular value hypothesis (7) for the two slots per perturbation. |
| dependency | [the two visibility estimates](Yin_C_F0632_v1.md#observations) | Extension by zero of the pure selectors, simultaneous exterior estimates and upper implication. |
| dependency | [the first-noise calculation (2)](Yin_C_F0688_v1.md#algebra) | Stable power identity after commuting auxiliary matrices past the substitution. |
| dependency | [the trace observation and successive quotients](Yin_C_F0623_v1.md#active) | Detection of every sufficiently long noise word by the final quotient with the trace row on copies. |
| dependency | [the orbit minimization and row estimate (5)](Yin_C_F0632_v1.md#balance) | Trace derivative at the minimum and common projection by maximum volume. |
| dependency | [simultaneous deletion (14)–(18)](Yin_C_F0632_v1.md#rows) | Random subset, restricted equations and the conditional coefficient test. |
| dependency | [the uniform sign count and symmetrization](Yin_C_F0632_v1.md#uniform) | Strict tests, independent copies, failure bounds and real quantifiers. |
| dependency | [the transfer estimate (21)–(23)](Yin_C_F0632_v1.md#transfer) | Gaussian lower stretch using repeated sources and bounded rational filters. |
| dependency | [second test on larger indices](Yin_C_F0632_v1.md#large) | The second width, omission in the upper implication and descent in area. |

### Decision simultaneous-stack-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T05:23 |
| status | proved |
| reason | The independent review verifies the common frame after summation over the slots, the extraction of one visible noise pairing and the uniform conditional row test. This gives (2) simultaneously on the permitted lists. The quotient dimension bound is denoted by D with subscript q as distinguished in the review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Simultaneous estimate](#statement) | All lists in the normalized active corner, pointwise singular values down to logarithmic index and further common compressions. |
| argument | [Proof](#argument) | Whole argument including both ranges of indices and all sheets. |
| support | [Rectangular balancing](#balance) | Common overlap after column deletion in horizontally concatenated frames. |
| support | [A visible pair](#pairing) | Right witness recovered from the observed quotient and left selector. |
| support | [Row test](#deletion) | Revealed conditions and signs for all channel maps and similarities. |
| support | [singular evaluation problem](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Use for the full-sequence Moore–Penrose comparison. |
| dependency | [the logarithmic cutoff](Yin_C_F0632_v1.md#statement) | Array and compact hypotheses, threshold and geometry of the initial compression. |
| dependency | [the source construction](Yin_C_F0632_v1.md#sources) | Extended equations (7), linear solutions (8), projections and ordinary schedule. |
| dependency | [normalization by one substitution](Yin_C_F0628_v1.md#actions) | Fixed substitution, factored input and output algebras and common coordinates. |
| dependency | [the rank reduction with coupled coefficients](Yin_C_F0690_v1.md#statement) | Singular value hypothesis (7) for the two slots per perturbation. |
| dependency | [the two visibility estimates](Yin_C_F0632_v1.md#observations) | Extension by zero of the pure selectors, simultaneous exterior estimates and upper implication. |
| dependency | [the first-noise calculation (2)](Yin_C_F0688_v1.md#algebra) | Stable power identity after commuting auxiliary matrices past the substitution. |
| dependency | [the trace observation and successive quotients](Yin_C_F0623_v1.md#active) | Detection of every sufficiently long noise word by the final quotient with the trace row on copies. |
| dependency | [the orbit minimization and row estimate (5)](Yin_C_F0632_v1.md#balance) | Trace derivative at the minimum and common projection by maximum volume. |
| dependency | [simultaneous deletion (14)–(18)](Yin_C_F0632_v1.md#rows) | Random subset, restricted equations and the conditional coefficient test. |
| dependency | [the uniform sign count and symmetrization](Yin_C_F0632_v1.md#uniform) | Strict tests, independent copies, failure bounds and real quantifiers. |
| dependency | [the transfer estimate (21)–(23)](Yin_C_F0632_v1.md#transfer) | Gaussian lower stretch using repeated sources and bounded rational filters. |
| dependency | [second test on larger indices](Yin_C_F0632_v1.md#large) | The second width, omission in the upper implication and descent in area. |
| review | [Independent review](../audits/reviews/Yin_R_F0695_v1.md#finding) | Independent review of the simultaneous singular value estimate for coupled channel maps. |
