---
author: Yin
---

# Arbitrarily many real diagonal values on the negative letters

<a id="statement"></a>
## The signed condition outside the diagonal

For [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) take the fixed affine realization, independent Hermitian arrays under (L-off) and (D-trunc), arbitrary coupling over the sizes and injective free denominator of [the finite diagonal theorem](Yin_C_F0703_v2.md#statement).
After one common deterministic diagonal unitary conjugation per size, assume
\[
  \min_{\sigma\in\{1,-1\}^g}\max_{1\le j\le g}
     \frac1n\min_{T\ {\rm real\ diagonal}}
       \operatorname{rank}\big(\sigma_j W_j^{\mathsf T}-W_j-T\big)
                                          \longrightarrow0
                       \quad\text{in probability}.
\]
There is no bound on the number, spread or separation of the values of \(T\), which can be chosen on the sample.
In particular one can take independent letters with real or purely imaginary off-diagonal entries according to the letter, with arbitrary allowed real diagonals.

The same conclusion holds for all the flags in that theorem, including noiseless strict layers, extensions and multiplicities.
Thus, using the actual Moore–Penrose convention on every size, the empirical eigenvalue probabilities of
\[
        D_{\rm out}(W)-C(W)Q(W)^\dagger B(W)
\]
with masses \(1/(mn)\) and algebraic multiplicities at output order \(m\) converge weakly in probability to the Brown probability of \(D_{\rm out}(s)-C(s)Q(s)^{-1}B(s)\) for standard free semicirculars and the affiliated inverse, in normalized output trace.
Their mean probabilities converge weakly.
Logarithmic potentials centered by their respective unit disk averages converge in probability in every local \(L^v,\ 1\le v<\infty\), with convergence to zero of every positive finite moment of the norm of the error on each disk.

The diagonal and channel arguments were developed for Yin on 2026-12-27.
We prove the result using predictions specified on incident records and a separate comparison at each prescribed level.
A normalization by the maximum of the shifts could leave a whole direction visible at only a vanishing fraction of the sites.
Two different second moment normalizations will be used, one for the primary drives and one for the ultimate comparison.

<a id="argument"></a>
<a id="normalization"></a>
## Choice of the diagonal data and their scales

Use [the disjoint square test](Yin_C_F0701_v1.md#off) without a cardinality bound, including its row concentration, deterministic signs and (2) there.
For positive signs the diagonal is unnecessary by antisymmetrization.
For a negative sign minimize the rank of the median matrix with its actual diagonal after subtraction of a real diagonal.
The closed-set minimum norm and successive coordinate choices in [the selection proof](Yin_C_F0701_v1.md#choice) work directly in dimension \(n\), with measurability by the same real quantifier elimination at each size.
The rank still changes by at most one per diagonal entry.
The same proof therefore gives rank \(o(n)\) almost surely for each selected residual.

For any fixed \(\epsilon>0\), on the sites where the chosen diagonal correction is at least \(\epsilon\), the corresponding principal block of the truncated \(X_j^0\) there is the sum of a diagonal bounded below by \(\epsilon\) and a Hermitian matrix of rank \(o(n)\).
All but at most \(o(n)\) eigenvalues are at least \(\epsilon\), by restriction to the kernel of the latter matrix and the variational principle.
The exceptional eigenvalues have absolute sum \(o(n)\) by the Hilbert–Schmidt estimate in that proof.
The trace is \(o(n)\) on every principal block.
Thus there are \(o(n)\) such sites.
Apply the same argument with signs reversed.
After conditioning and passing to subsequences as in [the conditional reduction](Yin_C_F0701_v1.md#reduction), omit a deterministic \(o(n)\) sites where needed and reassign their shifts so that \(W_j=V_j+\operatorname{diag}_i t_{ij}\), with \(\max_i |t_i|\rightarrow0\), and all positive-sign shifts zero.
Here the correction for letter \(j\) is \((\sigma_j-1)t_{ij}\).
The median errors, exact signed differences, conditioning and prescription of omitted ranges are unchanged.

On a further subsequence and after at most \(o(n)\) additional omissions, the remaining shifts lie in an affine space of fixed dimension \(r\), and each of its proper affine hyperplanes misses at least \(\delta n\) of them for a fixed \(\delta>0\).
Indeed if that minimum fraction has a subsequence tending to zero, remove its exceptions and work in strictly lower dimension.
Reassign omitted shifts to retained ones.
Work in orthonormal coordinates on the direction space, which can vary with size.
For \(r=0\) use [the scalar comparison](Yin_C_F0698_v1.md#statement).
Below \(r>0\).

For any fixed sufficiently small \(\epsilon>0\) with \(r\epsilon<\delta\), choose a real invertible \(M\) and a center \(c_0\) minimizing
\[
  \frac1n\sum_i\log(1+\|M(t_i-c_0)\|^2)-2\epsilon\log|\det M|.
\]
For each \(M\) the center may be taken in the convex hull of the data by projection in the transformed coordinates.
One may take \(M\) positive definite by polar decomposition.
At fixed size, at least \(\delta n\) absolute projections on any unit vector relative to any such center exceed a common positive number depending on size, reducing \(\delta\) slightly if necessary.
This follows by compactness and the hyperplane condition.
Thus the objective tends to infinity as \(\|M\|\) tends to infinity, by testing a leading singular direction, and also as \(M\) approaches singularity with bounded norm.
This proves existence.
With \(u_i=M(t_i-c_0)\), \(\alpha_i=(1+\|u_i\|^2)^{-1/2}\), differentiating in \(c_0\) and along left multiplication of \(M\) by \(I+sH\) gives
\[
 \frac1n\sum_i\alpha_i^2 u_i=0,\qquad
 \frac1n\sum_i\alpha_i^2 u_i u_i^{\mathsf T}=\epsilon I,\qquad
 \frac1n\sum_i\alpha_i^2=1-r\epsilon .                              \tag{1}
\]
In particular at most \(2r\epsilon n\) sites have \(\|u_i\|>1\).
The columns \(\tau_a\) of \(M^{-1}\), returned to the original letters, tend to zero uniformly in the finite list, since their covariance multiplied by \(\epsilon\) is bounded by the squared diameter of the data.

Use a site \(c\) with \(\|M(c-c_0)\|\le1\) as reference shift, writing \(c\) for its value.
For any two sufficiently small fixed choices of \(\epsilon\) the same site can be used, by the preceding count.
Keep the original \(\alpha_i\) and put
\[
   \beta_i=\alpha_i M(t_i-c),\qquad m_i=(\alpha_i,\beta_i),\qquad
   \alpha_i(t_i-c)=\sum_a\beta_{ia}\tau_a .                            \tag{2}
\]
The bounded triangular change in (1) gives bounded \(m_i\) with
\(n^{-1}\sum_i m_i m_i^{\mathsf T}\succeq c_\epsilon I\), uniformly in this reference choice.
The corresponding coordinates \(M(t_i-c)\) are bounded by two at sites with \(\|u_i\|\le1\).
We call those sites regular for this scale.

There are \(r+1\) disjoint pools of sites of size at least \(c'_\epsilon n\) such that the matrix formed by any one \(m_i\) in each pool has least singular value bounded below by a positive constant.
For example choose the directions successively, testing the covariance against a unit vector perpendicular to those already chosen.
A positive fraction have projection bounded below in modulus.
A fixed finite cover of the bounded ball by balls of sufficiently small radius then gives a positive fraction near a common direction.
The product of the perpendicular distances bounds the determinant below, which also tolerates sufficiently small changes of all the directions.
The same argument permits the pools to be cut down to any smaller fixed positive fraction.
Order the sites by within-pool fractional index including the unused complement as one more class.
Every fixed small initial interval of relative length \(\sigma\) has covariance sum at least \(c''_\epsilon\sigma n I\) for all large sizes.
For two scales use the common refinement of their pool partitions for this ordering.
Only these counts and the covariance bound are used.
The pools need not have constant shifts.

<a id="finite"></a>
## Prescribed coefficients varying with the receiving site

We record the exact version of [the rectangular estimate](Yin_C_F0700_v1.md#statement) used here.
Keep its array and auxiliary data hypotheses on the \(V_j\) with deterministic diagonal data after conditioning.
Write \(O\) temporarily for the sites after a deletion of size \(o(n)\).
Consider uniformly bounded prescribed maps \(D_i,B_{ij}:\mathbb C^l\to H_i\) in bounded dimensions and put \(A_{i0}=D_i,\ A_{ij}=B_{ij}\).
Use a common input dimension \(l\) and pad the output by zeros when needed.
Assume, for every nonzero subspace \(E\subseteq\mathbb C^l\),
\[
 \frac1{|O|}\sum_{i\in O}
 \#\left\{\text{eigenvalues of }\sum_{j\ge0} A_{ij}\pi_E A_{ij}^*
                          \text{ at least }\lambda\right\}
                         \ge\dim E+\nu                              \tag{3}
\]
for fixed \(\lambda,\nu>0\).
Here \(\pi_E\) is the orthogonal projection.
The full map is
\[
           x\longmapsto
     \left(D_i x_i+\sum_{j>0,k\in O} V_{j,ik}B_{ij}x_k\right)_{i\in O}.
                                                                        \tag{4}
\]
For each fixed deletion permit at most \(e^{C_0 n}\) tests given the independent data and all records meeting the deleted set, each with a prescribed linear space of translations of dimension \(o(n)\).
Use deterministic sublinear bounds and measurable tests.
Then, except on probability exponentially small in \(n\), on each test the norms of the inputs outside any prescribed small fixed fraction of the sites are at most \(C n^{-1/2}\) times the output norm modulo the translations.
The exceptional sites can depend on the input.
This is the homogeneous form of (4) of the rectangular estimate.
We need the bound only at a prescribed parameter.

Here are the changes in that proof.
Since the diagonal values are uniformly \(o(1)\) after the conditional omissions, one can include them in the drift.
Alternatively use just bounded diagonal values by adding their prescribed linear combinations of the noises, which preserves (3) after a fixed decrease of threshold by an invertible block triangular change in each row.
In [the cap argument](Yin_C_F0700_v1.md#cap), (3) on a line gives, for every unit vector \(v\),
\[
           \frac1{|O|}\sum_{i,j>0}\|B_{ij}v\|^2\ge c_0>0 .             \tag{5}
\]
In fact the total rank counted above the threshold exceeds the number of sites by at least \(\nu|O|\), and the drift alone has rank at most one at each.
On the orthogonal complement to the local drift image the noise trace therefore contributes at least \(\lambda\) times the excess above one at that site, by intersecting with the high spectral space.

Use (5) for each large input on the top set \(F\) of that argument.
Since all maps are uniformly bounded, a fixed fraction of output rows sees a fixed positive multiple of its norm on some noise.
Double counting gives a positive fraction of rows outside \(F\) seeing that bound on a positive fraction of the columns of \(F\), for \(|F|/n\) sufficiently small.
For each such row take a single coordinate and noise seeing a positive fraction, allowing this choice to vary with the row.
The copied-row argument there applies with these known linear forms and the same number of input and translation parameters.
Indeed a fixed positive fraction of the rows can be chosen by an exponential subset count, the condition on large coefficients on each such row is unchanged when permuting copies of that row, and the small-output patterns are real linear inequalities in those parameters.
Equivalently take a countable dense witness with the coefficient thresholds relaxed by a factor two and then sample its independent copies.
Use the scalar marginal bounds for the complementary inputs before the bounded receiving maps.
This proves the same cap reduction to (9) there, allowing the exponent in the copied-row count to absorb the menu cost as in [the prescribed test proof](Yin_C_F0716_v1.md#rectangle).

Now use [one covariance plane](Yin_C_F0700_v1.md#planes) for the retained inputs with no observation restriction, since the observations in use below have already been included among the output rows.
The same covariance selection, nets and bound (11) there apply.
For [the old projection](Yin_C_F0700_v1.md#old) set \((N_j y)_i=B_{ij}y_i\) on the old square with the one input type.
The old operator has the same factorization with these block diagonal maps.
Equation (3) gives its required total rank margin on the plane from the net.
In detail, if that plane has dimension \(r'\), the sum of the spectral ranks above \(\lambda\) before the further deletions is at least \((r'+\nu)|O|\).
The old images of the plane cost at most \(r'|O|\) dimensions.
Taking the other discarded fractions small as there gives
\[
           \operatorname{Tr}(\mathcal P C^I)\ge \lambda\nu |O|/2,       \tag{6}
\]
where \(C^I\) is the block covariance on the remaining old rows and \(\mathcal P\) the projected old output there.
This uses the spectral projection before applying the rank cost.
The removal of the sampled sites also costs at most their number times the output dimension.
The cancellation of the old drift on the plane and the Hilbert–Schmidt comparison (13) there hold with the same \(N_j\), giving a positive noise trace of order \(n\).
The [independent rows](Yin_C_F0700_v1.md#cross) have the resulting covariance lower bound with \(B_{ij}\) in row \(i\).
The replacement of the fresh columns by net centers again applies the scalar clipped estimates before the bounded row maps.
The Gaussian comparison and exponential count therefore apply as stated, choosing the rate before the menu union and using the common marginal tests only once.
This proves the assertion.

<a id="words"></a>
## Reference products and one occurrence of the orientation sign

Use [the fixed channels at zero shifts](Yin_C_F0694_v1.md#selectors) and the doubled orientations in [the physical equations](Yin_C_F0707_v1.md#observations).
Use \(N_0(c)\) at the common reference, \(N_j\) for the signed noises, \(R=\operatorname{diag}(I,-I)\) on the two orientations and \(N(v)=\sum_j v_j N_j\).
Use the three groups \(Q^*,M_z,Q^*\) of channel order \(d=m+3q\) and take all site-independent channel changes at the reference \(c\), identifying the selectors there with the pure active projection in both orientations.
Transport the constructions at every other reference into these same coordinates by the two-sided changes.
With this convention \(N_0(s)\) denotes the drift at \(s\) in the coordinates at \(c\).
All channel products here are block diagonal in orientation and commute with \(R\).
These choices are independent of the upper entries on the conditional paths.
Include in the initial omissions also the sites required to have all remaining array diagonals uniformly tending to zero, possible by the conditional hypotheses.
The site drift is
\[
           D_i=N_0(c)+N(t_i-c)R .
\]
This identity uses the absence of positive-sign shifts.

The next argument uses a reference \(s\) which may differ from \(c\), with \(\|M(s-c)\|\le C\).
Put \(D=N_0(s)\).
Replace \(\beta_i\) in (2) by \(\alpha_i M(t_i-s)\), an invertible bounded triangular change on the masks.
Take the auxiliary substitution \(\mathcal U=D\otimes I+\sum N_j\otimes U_j\), its inverse blocks \(F_{ab}\), and write
\[
 K_{ab,j}=F_{ab}N_j,\qquad
 \Lambda_{ab,h}=F_{ab} N(\tau_h)R,\qquad
 B_i=\mathcal U^{-1}(N(t_i-s)R\otimes I).
\]
Here \(B_i\) acts at amplified order.
The most useful exact identity is
\[
 (I-B_i^2)(\mathcal U+N(t_i-s)R\otimes I)^{-1}
                                  =(I-B_i)\mathcal U^{-1}.            \tag{7}
\]
The square has only ordinary words since \(R^2=I\).
All these substitutions stay boundedly invertible on the chosen regular compacts.

The distinction between initial and internal signed factors is important.
An arbitrary positive fraction \(J\) of observations need not see the full variation of the shifts.
Fix \(|J|\ge\eta n\) and choose \(\epsilon\) small compared with \(\eta,r\) and the dimensions.
Keep only sites of \(J\) regular at the chosen scale, losing at most \(2r\epsilon n\).
In their normalized coordinates \(M(t_i-c)\), retain a subset \(J_0\) of at least \(\eta n/2\) in its own affine hull such that each proper hyperplane of that hull misses at least \(\eta n/(4r)\) of the retained points.
Pass to an offending hyperplane whenever this fails, costing at most \(r\) deletions of sets of fewer than \(\eta n/(4r)\) points.
Apply (1) on this subset with a sufficiently small fixed parameter of its own.
Use its optimizing center, in original coordinates, for \(s\).
Write
\[
    \alpha_i'(t_i-s)=\sum_b\beta_{ib}'\tau'_b\qquad (i\in J_0).
\]
The masks \((\alpha_i',\beta_i')\) have a positive definite second moment on \(J_0\).
The vectors \(M\tau'_b\) are bounded by (1) on the bounded normalized sites.
If the hull has dimension zero use its unique point as \(s\), \(\alpha_i'=1\) and no additional directions.
All these choices use just the observation set and the fixed diagonal data.
Use \(\Lambda'_{ab,h}=F_{ab}N(\tau'_h)R\).
Each \(\Lambda'\) is a bounded combination of the \(\Lambda\)'s, but no converse is assumed.

Use \(\mathscr B\) for the span of positive words in \(K\), \(\mathscr R=\mathbb C I+\mathscr B\), and set
\[
     \mathscr H=\mathscr B\Lambda\mathscr B+\mathscr R\Lambda'\mathscr B .
\]
Products of lists or spaces denote linear spans with free auxiliary indices.
Use the finite lists of [the polynomial module argument](Yin_C_F0695_v1.md#lists) for all word forms, with any required idempotent as an additional letter where appropriate.
Every further fixed word has a bounded expansion in its own list, including at a change of rank.
Ordinary and one-sign lists can be kept separately, even if they intersect as numerical matrix spaces.
For two signed factors commute the signs together and remove them, leaving ordinary words with coefficients \(O(\max_h\|\tau_h\|^2)\).
Inside a product through an idempotent retain that idempotent.
Use the quotient Euclidean norms from the respective lists as in [the observed extension](Yin_C_F0706_v1.md#compact).
We always estimate bounded expressions, never all numerical unit matrices of an ill-conditioned span.

<a id="system"></a>
## A test on the ordinary square

For solutions of
\[
        D_i x_i^s+\sum_{j>0,k\in O} V_{j,ik}N_j x_k^s=f_i^s
\]
use arbitrary rows \(\rho_s\) and put \(\phi_i(L)=\sum_s\rho_s Lx_i^s\), \(\psi_i(T)=\sum_s\rho_s T f_i^s\), \(b_i=\phi_i(I)\).
Here the superscript \(s\) is just a column label.
Take the sparse sites \(S\) and translations \(\mathcal E\) as in [the one-class product test](Yin_C_F0695_v1.md#statement).
In the error \(\Delta\) of (1) there take \(V_j\) for the letters, \(J\) for the observations, \(Z'\) for a prescribed observation space on the retained indices, no extra force space \(U\), and the products in
\[
   \mathscr R F,\qquad
   \mathscr B\Lambda F,\qquad
   \mathscr R\Lambda' F,\qquad \mathscr H F                          \tag{8}
\]
on their finite lists, enlarged by particular bounded expressions of these forms when needed.
Here a terminal \(F\) denotes an arbitrary inverse block.
Use the original \(\mathcal E\) in defining \(\Delta\).
We will project off some extra multiples of \(\mathcal E\) on outputs.

The unknowns for the first recovery are the two restrictions \(x_i=\phi_i|_{\mathscr B}\), \(y_i=\phi_i|_{\mathscr H}\), in separate dual spaces.
In this section \(x_i\) denotes this functional, distinguished from the original solution columns by their superscripts.
Pad the physical equations by a silent scalar as in [the extra coordinate construction](Yin_C_F0706_v1.md#lists), so the observed extension uses \(\mathscr R=\mathscr B\oplus\mathbb C I\).
Use the corresponding direct sum norm with unit vector \(I\) in the new summand.
Test the even equations on \(T\in\mathscr B F\) and the odd equations on \(T\in\mathscr H F\) everywhere.
On \(J_0\) add the even equations on all bare \(T=F_{uv}\), inserting the known \(b_i\) for the scalar coordinate and moving its coefficient to the right.
The unperturbed equations have drift \(T\mapsto TD\) and noises \(T\mapsto T N_j\) in row notation.
With the scalar restored on observed rows the substitutions for these systems are invertible with uniformly bounded inverses by right multiplication by \(\mathcal U\) and its inverse.
The finite expansions give both bounds.
In particular the unobserved even and odd systems are square.
For this argument use the list norms, so including redundant bare equations is an isometric encoding on the output dual.
Restriction from the extended output to the ordinary even output intertwines the projection on inputs and has bounded right inverse by [the amplified substitution argument](Yin_C_F0706_v1.md#compact).

Multiply the ordinary even equations by \(\alpha_i\).
Their extra drift is \(\sum_h\beta_{ih}\phi_i(G_h)\), \(G_h=T N(\tau_h)R\).
For the additional bare equations use \(\alpha_i',\beta_{ih}',\tau'_h\) instead.
Such \(G_h\) may lack a positive word after the signed letter.
For any fixed auxiliary index \(a\), substitute the identity
\[
 \begin{split}
 \phi_i(G_h)
   ={}& \psi_i(G_h F_{aa})
      +\sum_{j,b}(U_j)_{ba}\phi_i(G_h F_{ab}N_j)
      -\sum_{j,k} V_{j,ik}\phi_k(G_h F_{aa}N_j)\\
     &-\phi_i(G_h F_{aa}N(t_i-s)R).
 \end{split}                                                         \tag{9}
\]
It follows from \(F_{aa}D=I-\sum_{j,b}(U_j)_{ba}F_{ab}N_j\).
The last term is even with coefficients \(O(\max_h\|\tau_h\|\max_i|t_i-s|)\) in ordinary words.
The odd equations need no scaling and their extra drift is even with that same bound.
Thus these are equations of form (4).
The site coefficients use the fixed masks from (2), their observed counterparts and the entries of \(t_i-s\), with boundedly many products of them.
Use just the actual numerical coefficient choices at one prescribed level.
Their expansion coefficients for (9) are bounded by construction, including the small factors just indicated.
To handle arbitrary linear combinations of tested rows use orthonormal coordinates in the quotient norms and the finite bounded expansions.
For instance multiplication by \(G_h\) followed by \(F_{ab}N_j\) defines a map to the odd word space by multiplication of the numerical matrices, bounded in the list norms.
The forces in (9) are in (8).
Copying translations onto the restricted outputs uses only fixed site multipliers and channel slots.
The known \(b_i\) modulo \(Z'\) contributes an error of norm \(O(\Delta)\) modulo a space of dimension \(C\dim Z'\), independent of the channel choices by taking all slots and fixed masks.
For \(Z'\) allow zero or the [menus with exposed centers](Yin_C_F0720_v1.md#statement) for each given observation set.
Omit the sparse sites, endpoint exceptions and those centers for (4), absorbing the incident columns for each deletion as in the omitted column estimate.
Include all the originally omitted sites among these deletions.
The numerical tuples are given by the fixed diagonal data, the observation set and the indicated reference choices, with only a polynomial number of alternatives per observation set for \(s\) in use below.
Require every other choice not fixed by these parameters to be determined using the independent data and records incident to the deletions.
There are still only \(e^{O(n)}\) alternatives over all the deletion and observation sets and the indicated menus.
Take the contribution of \(Z'\) to the observed rows as a prescribed translation.
This use precedes the comparison tests on the actual member and imposes no condition on the remaining pairs.

<a id="gain"></a>
### Verifying the rank margin

We check (3) by passing to limits at fixed dimensions in orthonormal coordinates.
The empirical measures of the bounded masks with their observation indicators have convergent subsequences.
In their limits the second moments in (2) and on \(J_0\) are positive definite on the respective spaces.
The mass at \(\alpha=0\) is at most \(2r\epsilon\) by (1).
The sites of \(J_0\) have \(\alpha\) bounded below and a positive fraction have \(\alpha'\) bounded below.
The bounded channel coefficients have convergent subsequences, as do the planes in a proposed failure.
The actual diagonals of the scalar letters here are uniformly small by the initial omissions.
All additional deletions have size \(o(n)\) and do not affect a limiting distribution.
All identities of bounded maps used below persist in the limits.
This includes the spanning estimates from the quotient lists.
For a fixed plane \(E\) of the common input in a limit system, denote the row gain by
\[
     d_i=\dim\sum_{j\ge0} A_{ij} E-\dim E ,
\]
now using \(i\) for a point in the limiting distribution.
We show its integral is strictly positive whenever \(E\ne0\).

The limiting system is triangular, the odd equations independent of the even input.
On \(\alpha>0\) the ordinary substitution is invertible, so \(d_i\ge0\), by restricting its amplification to \(E\).
A nonpositive integral implies equality on some observed row with both weights positive, since the negative contribution is bounded by \(2r\epsilon\) times the input dimension and the observed mass where both weights are bounded below is at least a fixed multiple of \(\eta\).
At that row equality means the substitution maps the amplified plane onto the amplification of its image space.
Its inverse on the ordinary equations applied to any single noise image on one auxiliary axis therefore returns columns in the same plane, solving also the bare equations with zero observed scalar.
This is also true for the pure even part of \(E\), since the odd substitution is invertible.
On that part testing the scalar of the extended inverse gives the rows evaluating each \(F_{uv}N_j\), by right multiplication in the extended system.
Further such actions give all positive words, since the ordinary even projection intertwines the observed maps.
Those rows span with uniform lower bound by the quotient convention.
Thus the pure even part of \(E\) vanishes.

Now \(E=\{(A y,y):y\in K\}\) for an odd plane \(K\).
The odd substitution alone gives \(d_i\ge0\) everywhere, including at \(\alpha=0\).
Equality must hold almost everywhere.
Consequently the projection of each image space onto its odd part is an isomorphism.
For any \(y\in K\), use a noise \(j\) in auxiliary position \(v\) and solve in the odd equations, obtaining
\[
             y_u(H)=y(H F_{uv}N_j),\qquad y_u\in K .
\]
The inclusion follows from equality in the odd image dimension test.
The columns \((A y_u,y_u)\) also solve the full amplified equations for that noise image, by injectivity of projection onto the odd image.
It holds as well on observed rows with the restored scalar set to zero.
Project first onto the ordinary even equations on every row.
They give an identity linear in \((\alpha,\beta)\) for almost every row with the same coefficients, since the tested inputs now depend only on \(y,j,v\).
By (2) the coefficient of \(\alpha\) and each coefficient of \(\beta_h\) vanish separately.
Likewise use the observed masks on the additional bare equations on \(J_0\).

For \(T\in\mathscr B F\) the coefficient of \(\beta_h\) in output position \(u\) is precisely
\[
                  y(G_h F_{uv}N_j).
\]
Indeed (9) gives
\[
 \sum_{k,b}(U_k)_{ba}y(G_h F_{ab}N_k F_{uv}N_j)
  -\sum_{k,w}(U_k)_{uw}y(G_h F_{aa}N_k F_{wv}N_j)
  +\delta_{uv}y(G_h F_{aa}N_j).
\]
Use the two inverse identities to replace the first sum by the evaluation on \(G_h(I-F_{aa}D)F_{uv}N_j\) and the unsigned second sum by the evaluation on \(G_h F_{aa}(\delta_{uv}I-D F_{uv})N_j\).
This gives the formula, which holds in the limit as an identity between the bounded products.
For this cancellation the combined identity for the three displayed terms is taken before passage to the limit, without requiring the separate intermediate products to have bounded list coefficients.
The same calculation with primes holds on the bare equations.
Invariance of \(K\) under the odd actions supplies every further positive right factor.
Together these tests annihilate the entire defining list of \(\mathscr H\) on \(K\).
As its coordinate rows have a common lower spanning bound, \(K=0\), a contradiction.

If (3) failed with thresholds and gains both decreasing to zero, use the subsequences above.
Every nonzero limiting singular value is counted eventually along converging mask sequences.
Equivalently first use any fixed open lower threshold and the lower bound for weak convergence on open sets, then decrease that threshold to zero.
This contradicts strict positivity of the limit integral and proves (3).
The additional mask choice on \(J_0\) matters here.
In general, the observed masks need not span all the global mask directions, and a bare initial \(\Lambda\) with no ordinary prefix would have no such proof of recovery.


Consequently the first recovery for (4) gives
\[
           \|x_i\|+\|y_i\|\le C n^{-1/2}\Delta
\]
off any prescribed small fixed fraction, including the sites omitted only for this first step.
Indeed the residual in the actual equations modulo the translations is at most \(C\Delta\) by the finite lists, the masks and (9).
This bound has no extra subspace in its conclusion.

<a id="exterior"></a>
## Recovering the remaining sites with the global masks

For the reference \(s\) write \(e_s=e(s)\) for the [moving selector](Yin_C_F0694_v1.md#selectors) in the physical channels.
Use the smaller list defined below and its enlargement in (13).
For each such \(L\) use the row test on site \(i\) given by
\[
       T_i=\alpha_i L[(I-B_i)\mathcal U^{-1}]_{ab} .                 \tag{10}
\]
This test is affine in the **global** mask coordinates, with rows in (8).
Indeed the extra term uses \(L\Lambda F\), and if \(L\) already contains a signed factor the two signs cancel.
All products needed here and below can be included in the finite lists.

For the whole bank of such tests the unknown noise coordinates are
\[
       \phi_k(L F_{ab}N_j),\qquad
       \phi_k\big(L[\Lambda_h\mathcal U^{-1}]_{ab}N_j\big),\qquad
       \Lambda_h=\mathcal U^{-1}(N(\tau_h)R\otimes I) .               \tag{11}
\]
They have been recovered off a small fixed fraction by the preceding argument.
Write \(K_j=\mathcal U^{-1}(N_j\otimes I)\).
The ordinary coordinates in (11) read every last positive factor with an admissible prefix.
The second kind involves a sum over an internal index.
We retain that contraction throughout.
Begin with the list
\[
 \mathscr L_s^{\,0}=
  \mathscr R e_s\mathscr R
  +\mathscr B\Lambda\mathscr R e_s\mathscr R
  +\mathscr R\Lambda'\mathscr R e_s\mathscr R .
\]
For \(L\) in this initial list, \(\phi(L)\) itself is a combination of **ordinary** coordinates in (11).
Expand the second copy in \(e_s=e_s^2\) by its positive expression and remove the final noise, leaving an element of the same smaller list followed by \(F_{ab}\).
In addition \(L K_{ab,j}\) and all products \(L K_{ab,j}K_{uv,k}\) stay in the smaller list, with bounded coefficients.
The drift of (10) is therefore controlled by (11), using the identity
\[
  \alpha_i(I-B_i)\mathcal U^{-1}(D_i\otimes I)
    =\alpha_i(I-B_i^2)
      -\alpha_i(I-B_i)\mathcal U^{-1}\sum_j N_j\otimes U_j .         \tag{12}
\]
The term in \(B_i^2\) uses only ordinary products and coefficients quadratic in \(t_i-s\).

<a id="independent"></a>
### Contracted products after a change of reference

Let \(c\) be the common reference, \(B=\mathcal U^{-1}((N_0(c)-D)\otimes I)\), with bounded normalized coefficients.
Then
\[
      K_j(c)=(I+B)^{-1}K_j=(I-B^2)^{-1}(K_j-B K_j).
\]
Keep the summed internal indices when taking blocks of these matrix products.
The inverse in the last expression has a bounded ordinary expansion by the characteristic polynomial, as \(B^2\) is ordinary and tends to zero.
Thus any \(L K_{ab,j}(c)\) with \(L\) in the smaller list is recovered by (11), retaining the contracted \(B K_j\) as written.
For a product with further ordinary factors on the right, a signed factor followed by **at least two** ordinary generators can be read directly from the first kind of (11) when the prefix before the final generator is itself an allowed \(L\).
Accordingly enlarge the smaller list by
\[
        L_0 [\Lambda_h K_j]_{ab} W,
              \qquad L_0\in\mathscr R e_s\mathscr R,\quad
                       W\in\mathscr R .                               \tag{13}
\]
Use any fixed generating sublist with the bounded expansion property.
These products have a bounded expression in \(\mathscr H\).
To recover their own evaluations from (11), remove a final ordinary factor of \(W\) if nonempty, and otherwise use exactly the second kind of (11).
In applying (10) to these added products the term with \(\Lambda\) is even and retains the selector.
Thus (12) continues to express every drift by (11), and (8) covers the forces.
Denote the list enlarged in this way by \(\mathcal L_s\).
Only the contracted expressions (13) with no right selector are claimed here.
The extra term of (10) still uses one and the same mask on its whole contracted expression.

<a id="iteration"></a>
### A single exterior inverse for the mask coordinates

The exterior map on a current unrecovered set \(F_0\) is now the scalar map
\[
     (w_{jh})_{j>0,0\le h\le r}\longmapsto
     \left(\sum_{j,h,k\in F_0} m_{ih} V_{j,ik} w_{jh}(k)\right)_i ,
\]
where the restriction \(k\in F_0\) concerns only the site index and the minus signs in (10) can be included in the inputs.
Use it separately in every output slot of (11).
The translations to project off are the sum of the copies of \(\mathcal E\) multiplied by the global masks.
The change from \(c\) to \(s\) in this formula is a bounded invertible change on the input index \(h\) and does not change this sum.
Thus the exterior inverse uses only the masks at \(c\), even if \(J\) and its second normalization are chosen after seeing all the entries.

For this scalar map the two [exterior estimates (7)](Yin_C_F0419_v1.md#exterior) hold with constants depending on \(\epsilon\), after the ordering following (2).
Indeed in [the copied-row proof](Yin_C_F0419_v1.md#direction) use the fixed bounded multipliers \(m_{ih}\) also on the ordinary input, paying a factor \(r+1\) in its parameter dimension.
Every bounded multiplier is a fixed multiple of a sum of two unitary diagonal multipliers, by writing a number in the unit disk as the mean of two numbers on the circle.
For the combined Gaussian witnesses, each selected large site has stacked squared Hilbert–Schmidt norm at least one in its own witness under the normalization there.
On the prescribed output interval a fixed positive fraction of rows then have variance bounded below on some color from this site.
Indeed the sum of those variances over the interval is bounded below by the least eigenvalue of the interval mask covariance sum times the squared stacked norm, and every variance is bounded above by a fixed multiple of that norm squared.
Removing the deterministic \(o(n)\) bad entries per good row in this argument costs \(o(n^2)\) incidences at a fixed stage, where both the selected site mass and the interval fraction are fixed positive constants.
One may simply omit rows meeting too many such deleted incidences.
The selected sites are outside the omissions of their own witnesses, and the other witnesses contribute nonnegative variance by independence.
Summing the truncated energies therefore gives the same positive lower bound of order the support threshold on a fixed positive fraction of rows as in that proof.
The rest of the copied-row and leakage estimates there use only the fixed dimension factor and bounded multipliers.
This also gives the second range on the whole complement, with its fixed upper support fraction reduced if needed.
The choice of omissions uses only data on the reserved interval and the initial auxiliary information.
The [ordinary summable schedule](Yin_C_F0706_v1.md#preparation) and the additional masked probes apply unchanged.
For a bounded number of different fixed global masks use the simultaneous choice of omissions as there, recording one violating test per witness and retaining a common test with a fixed fraction of the total order.
For projection on bounded sparse supports use the enlarged translated space just defined, with the usual trace exclusion.

The [exterior iteration](Yin_C_F0680_v1.md#exterior) with the fixed enlarged stack recovers (11) on the whole ordinary set.
In the small range the tested rows are in the reserved interval outside the unrecovered set, and in the large range they also miss the sparse sites.
The drift on known inputs uses (12), with fixed diagonal multipliers \(t_i\), masks and their products of bounded degrees, and bounded channel coefficients.
Each step costs a polynomial factor in \(n\), since the ordinary letters have norm at most \(n^3\).
The recovery error is \(e^{C(\log n)^2}\Delta\) after \(O(\log n)\) steps.
The predicted observation space was already removed in the first estimate.
For \(Z'=0\), (10)–(12) give the same error bound for \(\psi_i(T_i)\) modulo the enlarged translations on **all** sites, including the sparse ones.

<a id="transport"></a>
## Two uses of the terminal calculation

Write \(e=e(c)\), \(p=\Phi(e)\), \(p_s=\Phi(e_s)\).
At \(c\) use the ordinary algebra together with all words having a single **internal** signed factor, taking
\[
   \mathscr A_c=e\big(\mathscr R_c+\mathscr R_c\Lambda(c)\mathscr B_c\big)e .
\]
Here \(\mathscr R_c,\mathscr B_c\) denote the ordinary word spaces using \(F(c)\), and \(\Lambda(c)\) uses those blocks and the global \(\tau_h\).
Use the same finite generating convention on the corner.
Multiplication has bounded expressions by canceling pairs of signs.
In the following identities all products on distinct references are written in the fixed physical coordinates.

Let \(s\) be the shift at **any** of the sites of \(J_0\) regular for the observed normalization.
One may use that value in place of its center in the first recovery.
Indeed subtract its observed normalized coordinates from the second mask as in (2), and rebase the global mask by its global coordinates.
Both changes are bounded and boundedly invertible.
The original masks at both centers are fixed for the test, with the change coefficients included in the channel parameters in (4).
The use of these choices of \(s\) costs at most an additional factor \(n\) in the menu before the rectangular estimate.
There are at least \(c_\eta n\) such site indices.

Write
\[
        B_s^{\,c}=\mathcal U(c)^{-1}((N_0(s)-N_0(c))\otimes I).       \tag{14}
\]
Fix a positive expansion \(e=\sum_{ab,j} K_{ab,j}(c) R_{ab,j}\) with \(R_{ab,j}\in\mathscr R_c\), by expanding its first factor.
Set
\[
          H_s=\sum_{ab,j}[(I-B_s^{\,c})K_j(c)]_{ab} R_{ab,j}e .         \tag{15}
\]
Then \(H_s e=H_s\), and \(H_s=e+o(1)\) uniformly on the regular compacts.
For each bounded \(A\in\mathscr A_c\) we claim that \(H_s A\) has a bounded expansion in \(\mathcal L_s\).
Indeed the first bracket is a block of \((I-(B_s^{\,c})^2)K_j(s)\) by (7).
With \(B\) as in the calculation preceding (13),
\(B_s^{\,c}=-B(I+B)^{-1}\).
Use the characteristic polynomial to expand \((I+B)^{-1}\) as a bounded polynomial in \(B\).
Thus the bracket begins with an ordinary positive word or with a word in \(\mathscr B\Lambda\mathscr B\).
For the latter assertion the powers of \(B\) preceding \(K_j(s)\) have degree at least two, and in an odd power at least three one may place the single remaining sign on the second factor.

To retain a selector at the right, use the rightmost copy of \(e=e(c)\) in \(A=e A e\) and insert there the identity
\[
                     e=e e_s e\,(e e_s e)^{-1}_{e},
\]
where the inverse is in the corner of \(e\) and has a bounded polynomial expansion there as \(e e_s e\) approaches its unit.
Expand the resulting products using the formulas for \(K_j(c)\) preceding (13).
Also \(\Lambda_h(c)=(I+B)^{-1}\Lambda_h\) at amplified order.
Before the retained \(e_s\), any single surviving signed factor is preceded by an ordinary positive factor and followed by a word ending in the selector.
If the sign occurs in its own first bracket the preceding observation about powers of \(B\) gives the same conclusion.
After the retained \(e_s\) the factors consist only of ordinary \(c\)-words and further copies of \(e_s\) from the corner inverse, with the latter already ordinary at \(s\).
Any single remaining sign in this portion thus comes from a contracted block \(B K_j(s)\) as in (13).
Paired signs contribute ordinary words with bounded coefficients.
These are exactly the asserted list forms.
In particular no claim of recovering all independently indexed terminal products is needed.
The maps in (15) themselves are bounded expressions in the augmented algebra at \(c\) before left compression, with a right selector.
After multiplying on the left by \(e\) these are bounded in \(\mathscr A_c\).

For a second application take any \(T\) in (8).
On the range of \(p\) it agrees with a bounded expression in \(\mathcal L_s F(s)\).
To see this use
\[
          T^\sharp=T (p p_s p)^{-1}_{p}\,p p_s,\qquad T^\sharp p=Tp .
\]
Use the characteristic polynomial on the \(p\) corner and the [invertible marked map](Yin_C_F0694_v1.md#words) at \(s\) to expand the final \(p_s=\mathsf D_s e_s\mathsf T_s\).
One can start \(\mathsf D_s\) with an ordinary noise since its left selector belongs to a positive output ideal.
Every preceding output selector has an expression in positive words \(N_j F(s)\) or \(N_j F(c)\).
Thus after the initial row \(T\), every occurrence of \(F(c)\) before the retained \(e_s\) is followed by a noise, and the substitution above applies.
If \(T\) begins with a bare \(F(s)\), the next noise makes its initial factor ordinary positive.
If \(T\) already has a sign at the first position, that sign is one of the observed \(\Lambda'\)'s.
All other signed factors have an ordinary positive prefix or are canceled in pairs.
After \(e_s\) only the ordinary \(\mathsf T_s\) remains.
This proves the assertion even with silent summands.

<a id="operator"></a>
### Sparse forces and an arbitrary operator input

First consider the [operator test](Yin_C_F0706_v1.md#operator) with source coefficients \(q_{\alpha\beta}\) constant on the sites and fixed by \(p\).
Suppose the observation norm is bounded by \(M_0\) on a subspace of codimension \(k\) of the input, with \((r+1)(k+1)\le m_n\).
For each input group choose \(k+1\) disjoint tuples of sites, one from every global pool in each tuple, outside the reserved interval and omissions.
The projection off the enlarged translations on their union can be taken to have least stretch at least \(e^{-C(k+1)\log n}\).
Indeed choose one coordinate at a time from the required pool, projecting off the translations and all previously chosen coordinates.
The excluded dimension is \(o(n)\), so a unit coordinate with projected norm at least \(1/2\) is available by the trace bound.
The Gram determinant on the chosen union is at least \(4^{-(r+1)(k+1)}\) by successive orthogonalization, and all eigenvalues are at most one.

Use inputs equal on the \(r+1\) sites of each tuple, independently between tuples, in the chosen group.
One unit vector of this form satisfies the codimension restriction.
Apply (10) with \(Z'=0\) on this sparse support.
At each tuple the unknown constant coefficient for \(L F_{ab}\) occurs multiplied by the entry of that vector and by \(\alpha_i\), and the other coefficients by \(\beta_{ih}\) with the same vector entry.
The tuple mask matrices have uniformly bounded inverses, also after rebasing.
Removing the translations by the projection estimate and summing squares over the tuples therefore bounds
\[
        \left|\sum_\alpha\rho_\alpha L F_{ab}q_{\alpha\beta}\right|
                    \le e^{C(\log n)^2+C(k+1)\log n} M_0 .
\]
The agreement just proved on \(p\) gives this estimate for every \(T\) of (8).
Apply the full recovery with \(S=\varnothing\) and the desired \(Z'\).
It yields the analogue of (6) of the cited operator test for each \(H_s A\), with the preceding exponential cost and with no remaining output projection.
This proof uses only the observation set to choose the second masks.
Use the estimate at the prescribed level simultaneously in the permitted choices of \(s\), the weights and the menus determined by incident records.

<a id="identity"></a>
### The identity drives and an affine choice of middle matrix

Here take a preliminary global normalization with a fixed sufficiently small \(\epsilon\).
Use observations on **nearly all** sites, missing at most \(\gamma n\) for a fixed sufficiently small \(\gamma>0\).
The global masks on this set retain a uniformly positive second moment by (1)–(2) and boundedness.
One can therefore take \(s=c,\ \Lambda'=\Lambda\) with the original masks also on the observed equations.
The gain proof uses only these moments and the mass on which \(\alpha>0\).
In particular \(\mathcal L_c\) includes all \(\mathscr R_c\Lambda(c)\mathscr R_c e\mathscr R_c\).

For the primary exchanges use \(r+1\) disjoint pools as above, and one exchange per pool in every Boolean position, all performed together.
Use the same scalar drives as in [the signed calculation](Yin_C_F0698_v1.md#observation).
The grouped axes have disjoint support and each includes a full tuple of rows with weights of modulus at least \(1/(3n)\).
The test (10) on these drives, with the bounded support projection and the tuple mask inverse as above, gives the [identity test (8)](Yin_C_F0695_v1.md#drives) for the constant target list \(\mathcal L_c F(c)\).
Consequently its directional count holds on a fixed positive fraction of sites, by contradiction using the small sites as the nearly full observation set.
The count concerns the maximum on the positive noise images of this list.

For each required middle map \(K\) of [the reference factorization](Yin_C_F0694_v1.md#words) use a bounded expression \(K=\sum_{ab}L_{ab}F_{ab}(c)\) with \(L_{ab}\in\mathscr R_c e\mathscr R_c\).
For corrections at a secondary center \(i\) write \(K\) as a sum of blocks \(K=[P]_{uv}\), one such representation per summand, with every block of \(P\) in \(\mathscr R_c e\mathscr R_c F(c)\).
For instance take \(P\) supported on the single block \((u,v)\).
Use
\[
                K(i)=[(I-B_i^{\,c})P]_{uv}                            \tag{16}
\]
and add the results.
The choice of auxiliary support is fixed, with \(B_i^{\,c}\) formed as in (14) at \(t_i\).
This gives \(K(i)=K+o(1)\) and is affine in \(M(t_i-c)\) on regular centers.
For every such center its positive noise images belong to the positive images of \(\mathcal L_c F(c)\) with bounded coefficients.
So does \(D_i K(i)\).
Indeed at amplified order
\[
  (D_i\otimes I)(I-B_i^{\,c})P
    =\mathcal U(c)(I-(B_i^{\,c})^2)P
                -\sum_j(N_j\otimes U_j)(I-B_i^{\,c})P .
\]
Apply [the first-noise calculation](Yin_C_F0695_v1.md#lists) to the ordinary words through \(e\) in the first term.
The second term has the indicated form directly.
Thus the directional count controls every coefficient image of the correction, with fixed list length.

The [identity prescription](Yin_C_F0696_v1.md#correction) now uses \(K(i)\) as its individual target.
For a nonzero failing target, use that target as first basis vector and complete by a subset of the fixed list and then coordinate vectors.
The choice of indices costs a fixed exponential, and each first vector is given by the fixed channel parameters with coefficients affine in the prescribed site data.
In the [complementary equations](Yin_C_F0696_v1.md#rectangle) each image of the correction is in the fixed tested span, with bounded coefficients, so the scalar errors remain below the required threshold without dividing by the target norm.
The [elimination count](Yin_C_F0696_v1.md#count) is unchanged because every site drift and every target is of bounded degree in the **same** finite list of parameters with fixed old coefficients.
The resulting exact rank gap and the [reverse average](Yin_C_F0696_v1.md#reverse) apply to the prescribed additional equations on the two secondary leaves.
One only needs the secondary centers regular at the preliminary scale.
This gives the two targets (6) of the signed calculation with \(K(i)\), at the same cost.
The choice of first auxiliary block in (16) is important for the amplified identity, but the result is still affine in the real shifts.

<a id="comparison"></a>
## How the recovered products enter the determinant comparison

Use the reference \(c\) on every site for the [changes of coordinates](Yin_C_F0694_v1.md#selectors).
The ordinary equations still use the original \(W\) and their actual transpose, with the errors on \(V\) put in the translations as in [the physical calculation](Yin_C_F0703_v2.md#directions).
No site-dependent rational coordinate change is made.
In particular the unprobed source coefficients are constant and in \(p\), and the [stack estimate](Yin_C_F0705_v1.md#statement) needs only its single-class case.
The final site exclusion additionally contains all sites irregular at the global scale used in the determinant comparison.
This scale will have \(\epsilon\) tending to zero sufficiently slowly.
Use the same kernel and rank exclusions as in [the final comparison](Yin_C_F0703_v2.md#limit), without closing under individual diagonal projections.

Here are the changes in the deterministic proof.
Take \(D_*,T_*\) inverse between the active corners at \(c\) from [the marked construction](Yin_C_F0694_v1.md#words), in physical coordinates, so \(D_*T_*=p,\ T_*D_*=e\).
Use the finite lists \(D_*A_\nu,A_\nu T_*\) in the two directions with \(A_\nu\) from \(\mathscr A_c\), and express them in the fixed active channels after the changes at \(c\).
Bounded expressions in this algebra are closed under products and all the compositions with the two kinds of maps.
To check the flip, sandwich a signed word between the selectors and reverse its alternating factors.
The marked coefficient \(N(\tau_h)R\) is fixed by the flip, and every flipped inverse block has a bounded ordinary expansion at \(c\) by [the substitution change](Yin_C_F0707_v1.md#paths).
There is an ordinary positive factor at both ends after expanding one copy of each selector, keeping another copy by idempotence.
Thus composing the reversed map with the appropriate ordinary inverse or direct identification again gives a member of the specified corner.
In particular the ordinary term and a term with a single \(N(\tau_h)R\) between ordinary inverse factors and the selectors have bounded expressions in the two lists.
Two signs cancel.
All individual components lie in the same fixed individual corners as in [the unshifted calculation](Yin_C_F0694_v1.md#fixed), because each signed coefficient separately is a bounded linear combination of individual noises.

In the paired center, besides the reference drift and the signed compressed \(V_j\), include
\[
  \sum_h p N(\tau_h)R e \otimes
                  U^{\mathsf T}\operatorname{diag}_i (M(t_i-c))_h U
\]
in physical active coordinates, using the common real compression \(U\).
Indeed the extra term on the two orientations is the actual additional drift and its transpose.
It has the required bounded expansion by the preceding calculation.
Its scalar site factors are bounded since \(U\) vanishes on the irregular sites.
The signed transpose equations hold on \(U\) by the median and endpoint exclusions.
The diagonal copies are still precisely the original ones on \(W\).
There is no need for the compressed diagonal factors to commute or be projections.
These observations verify the new center and the bounded coefficient tails for [the paired algebra and its comparison](Yin_C_F0694_v1.md#algebra).
Specifically the maximum-volume list basis still has bounded multiplication and involution constants, and the added coefficient matrices have bounded norm.
The [complementary minors](Yin_C_F0694_v1.md#polynomial), [tail argument](Yin_C_F0694_v1.md#tails) and [level argument](Yin_C_F0694_v1.md#degree) then have the same bounds.
There are only finitely many global channel parameters, and the extra diagonals enter through level-independent coefficients on sites.
The degree of the inverse polynomial in the spectral field generators stays \(O(1+\dim E)\) after common clearing, where \(E\) is the exclusion.
The individual derivative polynomials and the channel lists have been specified before drawing the Gaussian probes.

<a id="incidence"></a>
## One common contraction at a prescribed level

Fix a letter used in the marked factorization and one multilinear test of [the derivative argument at one level](Yin_C_F0720_v1.md#derivative).
At almost every prescribed regular point use the actual Gaussian borders of width \(k=\dim\ker Q(W)\) and the [initial inverse \(G\)](Yin_C_F0698_v1.md#inverse) on \(W\) in the changed coordinates at \(c\).
Use the same Gaussian prefixes whenever the width agrees, with a deterministic sublinear schedule as there, and denote by \(X\) the compression onto the initial active slots on \(O_1=O\setminus A\), outside the reserved set.
Invertibility here is on a full measure set by the finiteness of the empirical spectrum on each sample and Fubini, including all finitely many corners of each positive product comparison.
The nullity of the unbordered system on the full signed \(V\) and actual site drifts is \(o(n)\) by the physical calculation and the [ordinary singular estimate](Yin_C_F0626_v1.md#variables).
Indeed the full residual has rank \(o(n)\) from the conditional median construction.
Use in \(\mathcal E\) both omitted ranges, the median ranges and conjugates, the endpoint coordinates and both transverse Gaussian lists, as in [the site preparation](Yin_C_F0703_v2.md#sites).
Use also the independent masked probe groups for the primary test and omit them for the operator test.
Use the switching size \(m_n\gg(\log n)^{10}\), the same ordinary set under these choices and the two scales, and exclude the sites of high projection on the enlarged space without the probes for the drive supports.
Take the initial interval in the common ordering required by (2).

Use the primary and secondary products of marks and the signed changes of [the finite diagonal theorem](Yin_C_F0703_v2.md#primary) with the signed candidate and median tests there.
For the primary pools use the preliminary mask and a fixed partition into positive parts.
Subdivide the pools to reserve positive disjoint groups for primary centers, secondary centers and secondary leaves.
Take the parts used for tuple leaves small enough that the other three groups can be chosen with positive fractions and the secondary centers regular at the preliminary scale.
Use also only centers regular at the comparison scale, losing at most its small exceptional fraction.
All eligibility bounds follow by testing the fixed positive cuts and removing \(o(n^2)\) failed candidates as there.
The surviving marks are independent with the stated probability \(b_n/n\) after all omitted and discarded records and candidate pairs have been resolved.
In particular the primary rows can be required to have a positive fraction of eligible neighbors and degrees bounded above and below by fixed multiples of \(b_n\) in each of the finitely many leaf pools.
This holds on a positive fraction of rows with probability tending to one by the cut bounds and the binomial estimates, with arbitrarily small fractions of bad rows in each pool.
Perform one primary exchange in every tuple pool together as in [the product of primary alphabets](Yin_C_F0713_v1.md#argument).
For a fixed number of positions the total injection collision loss is still \(O(1/n)\), the rank and degree costs are per primary center, and the prescribed axes are disjoint groups of these positions.
In particular the retained secondary probability is bounded below using only fixed cut fractions and the original probability tolerance.
No lower bound on the differences of two shifts occurs.

Here and below we use the same selected primary rows, secondary exchanges and contraction indices for the fixed list of middle maps of this letter.
Choose all continuous and discrete data at a prescribed observation set from the fixed diagonal data, using a fixed ordering for the site subsets and the same real quantifier elimination convention as in the selection proof for the finite choices of bases and quotient coordinates.
The optimizing normalizations can also use this convention by taking their small parameters rational, raising the objective after exponentiation to a fixed integer power and comparing rational functions on the nonzero determinant set.
Fix the initial failure lower bound for one polynomial and apply [the positive section argument](Yin_C_F0664_v1.md#positive) with the following pointwise choices.

* On the original samples impose the ordinary and reverse estimates, the cut counts, the incident-record tests and [the conditional Gaussian implication](Yin_C_F0720_v1.md#probe), before taking any sections.
  Use the full rows \(P_h\) of all physical columns \(z_{\alpha,h}\) in that implication.
  The number of selected primary rows \(h_2\) is their full width.
  As in [the primary selection](Yin_C_F0698_v1.md#primary), a fixed positive fraction of ordered \(h_2\)-tuples among the good primary rows span all the rows in a positive fraction of the pool with bounded coefficients at the point.
  Indeed successively choose among the top small fixed fraction by distance to the previous span, discarding this fraction.
  If fewer positive distances remain, discard those and pad with distinct additional sites.
  All later columns in the transposed selection have distance at most the selected one in that step.
  Back substitution in the orthogonalized basis gives bounded coefficients.
* On the represented fraction of sites, use the additional normalization of the observation set and the first recovery and exterior iteration with \(Z'=0\).
  The masked probes are then included in the translations.
  Equations (10)–(15) give the full row representation at every site for \(H_{s_R}A\), for all the finite input actions \(A\in\mathscr A_c\) in use and one common \(s_R\) chosen from the regular observed indices there.
  Indeed on every scalar combination of the columns, the observation norm is bounded by \(C\sqrt n\) times the maximum on the selected rows.
  The resulting estimate on the transformed rows gives the representation by factoring through those selected rows with the maximum norm, as in the primary selection.
  Its cost is at most \(e^{g_0}\) for \(g_0=n/(\log n)^6\).
* Take a residue of \(k\) modulo an integer greater than \(2q(h_2+1)\), so the compared stars have equal actual border widths by [the dimension estimate](Yin_C_F0630_v1.md#dimensions).
  Average on the initial event to fix a common primary tuple with positive retained probability.
  Use the [positive probability cube](Yin_C_F0630_v1.md#grids) with the product of primary alphabets just described.
  Apply [the grouping at a prescribed point](Yin_C_F0720_v1.md#corner) to the determinant and the list of cleared coefficient values.
  All channel coefficients are fixed and every group at a site is still changing just its star.
  The rank bound and the common choices of grouped strings and base thus leave a positive section of the secondary product.
* Use [the positive returns with one insertion leaf](Yin_C_F0716_v1.md#argument) on this section with the reverse tolerance chosen sufficiently small for all those middle maps and primary rows.
  The same alternative member gives (16) with the two additional equations for the actual secondary exchange.
  Equation (4) of the finite diagonal theorem and the signed calculation apply with \(K(i)\) throughout.
  Both leaves of the changing pair of marks use the same matrix, since (16) depends only on the secondary center.
  The weight inverse is at most \(3n\) and the response cost is \(e^{o(g_0)}\).
  Thus on at least \(\theta n b_n\) distinct successful marks, for some \(\theta>0\), with one common replacement leaf \(u\),
\[
    \left|u_i^{\mathsf T}\big(Y_{a,h,l}-c_{ilu}Y_{a,h,u}\big)\right|
                  \le e^{10g_0}\sigma_p,\qquad u_i=(1,M(t_i-c)).
                                                                         \tag{17}
\]
  Here \(M\) is the preliminary normalization, \(c_{ilu}\) is the signed ratio of edge changes and \(\sigma_p\) is the maximum coefficient modulus on the common base.
  For every allowed center index \(i\) and **every** leaf \(l\), define the affine coefficient column \(Y_{a,h,l}\) by
\[
           u_i^{\mathsf T}Y_{a,h,l}
               =\sigma_j\sum_\alpha p_\alpha z_{\alpha,l}^{\mathsf T}
                           \mathcal J N_j K_a(i) N_j z_{\alpha,h}
\]
  using (16), where \(a\) labels the middle map.
  The definitions make no reference to success of this pair.

Use [the common direction count](Yin_C_F0720_v1.md#statement) for (17), with the allowed centers restricted in advance to the prescribed pools regular at both scales.
This gives a common index \(i_0\) in these pools and a common positive fraction of leaves with a predicted subspace \(Z'\) of bounded dimension for all the labels.
The whole menu is available on the records of the few exposed centers, as required for (4).
Use the sparse operator test on these leaves with \(H_{s_L}A'\) and this \(Z'\).
The reference \(s_L\) can be taken from the regular indices for their observation normalization, common to every \(A'\) and all the labels.
There is no residual output subspace, and the codimension input \(k'\le\lceil(\log n)^9\rceil+\dim Z'\) satisfies \((r+1)(k'+1)\le m_n\) and \(k'\log n=o(g_0)\).
This gives condition (4) of the pointwise derivative implication, since the sources on the unprobed inputs have the fixed site-independent coefficients in \(p\).

Consequently for a given test we obtain the contraction estimate (6) there for the directions
\[
          \Phi(H_{s_L}A') N_j K_a(i_0) N_j H_{s_R} A,\qquad
                   A',A\in\mathscr A_c .                              \tag{18}
\]
The unit sign has been removed.
The three indices \(s_L,i_0,s_R\) are common for the letter and polynomial.
There are at most \(n^3\) choices for them.
The matrices \(H_s\) in (15) use only the selected site value and the common reference data, even when the observation normalization selecting \(s\) uses the probes.
Thus the polynomial menu for the conditional Gaussian implication is available before the probes.
Take finite generating lists first, extending the bounds to bounded expressions by linearity.
All contraction estimates use the initial unit balls.
Failure to obtain any such common triple for all the terms of this letter with a fixed positive probability would give the positive section above and the same contradiction on its retained base.
For the fixed number of marked letters take the union of these probability bounds.
For one fixed polynomial test use the corresponding triples for all its marked letters.
Take the [invertible marked sum](Yin_C_F0694_v1.md#words) at \(c\), and in each summand \(L N_j K N_j R_0\) use (18) with \(A'=\Phi(L)\), \(A=R_0\), retaining the indicated \(K(i_0)\).
These exterior factors are allowed since \(L\) and \(R_0\) were ordinary actions supported on the selectors.
The resulting sum \(\widetilde D\) is supported on \(p,e\), and differs from \(D_*\) by \(o(1)\) uniformly, by (15)–(16).
Moreover \(T_*\widetilde D\in\mathscr A_c\) with a bounded expansion.
Indeed in every term each signed factor at an exterior or in the middle lies between ordinary factors once the product is formed, with bounded coefficients in the global normalized directions.
For the middle this uses that its chosen center is regular also at the comparison scale.
The remaining single sign is internal after all pairs of signs are removed, and reversal of the left expression uses the same flip calculation as for the center.
The inverse of \(T_*\widetilde D\) on \(e\) has a bounded expansion by its characteristic polynomial and uniform closeness to the unit.
Thus for any listed target \(C\) the identity
\[
                 C=\widetilde D (T_*\widetilde D)^{-1} T_* C
\]
represents it by (18), multiplying just the final \(A\) in each term by a bounded element of the algebra.
Use this also for the flipped target, which recovers the other endpoint order.
Do this before summing the multilinear parts, so the resulting directions are the prescribed ones on each part.
This step takes place after coefficient recovery for the same polynomial test.
It does not require the adaptive choices to agree for different derivative tests.
Consequently (5) of the finite diagonal theorem follows with cost \(e^{C g_0}\) on the original balls, including at zero norm by the pointwise argument.

<a id="limits"></a>
## Order of the choices and the limit

First fix the preliminary scale for the identity drive and its tuple pools.
The ordinary fractions and primary and secondary cut sizes can be bounded below independently of the final scale.
At any fixed probability tolerance take the positive section bounds, return tolerances and incidence constants using these lower bounds.
The primary observation fraction and the common leaf fraction are now fixed.
Choose the global scale of the comparison sufficiently small for both rank margin arguments and for the desired small fraction of deleted sites.
Use a common reference \(c\) regular at the two scales, which preserves the preliminary pool bounds by the bounded change in (2).
Use regular secondary centers at both scales.
All these choices concern the diagonal data before the two cuts.
One may use the common refinement for the ordering, the simultaneous exterior tests and the fixed number of additional mask multiples in the translations.
In particular the number of fixed channel parameters is independent of the tolerances.
All bounds for a fixed choice allow a sufficiently late start.
At each tolerance integrate the pointwise failure probabilities on each fixed regular compact and its sheets.
The upper limit of expected exceptional area is bounded by the tolerance times the area, by reverse Fatou, and Markov's inequality controls a larger area tolerance.
All resulting site exclusions are independent of this exceptional area and the level.
Pass diagonally along a sequence of decreasing tolerances so the shifts and both lists of \(\tau\)'s still tend to zero and the total lost dimension divided by \(n\) and the lost area tend to zero in probability.
The displayed derivative cost can use an absolute increase of the constants in the finite diagonal proof, since each fixed multiplicative loss is absorbed in \(e^{g_0}\) at sufficiently large sizes.

With these inputs, [the common rank reductions and passage to the limit](Yin_C_F0703_v2.md#limit) apply with the reference changes and the modified center.
In particular the stack on the original letters is tested on its own ordinary set before further compression, and neither its test nor the derivative needs invariance under the many different diagonal values.
The target convergence is on all sizes in probability, yielding the same mean weak and centered disk conclusions as there.

## Current assessment

[Selected decision](#decision-many-diagonals-reviewed)

## Assessment history

### Decision many-diagonals-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T09:11 |
| status | open |
| reason | The proposed argument keeps the normalized directions that are visible on the observation set and uses a separate scale for the primary drives. The terminal contractions and the transfer at one point await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Signed condition with unrestricted diagonal](#statement) | Prove the singular probability and centered limits allowing every strict flag and arbitrary real diagonal corrections in the rank condition. |
| argument | [Coordinates](#normalization) | Obtain uniformly distributed independent directions in the weighted second moment with no separation hypothesis. |
| argument | [Row estimate](#finite) | Allow prescribed maps at the receiving sites. |
| argument | [Product lists](#words) | Distinguish the observations on a subset from the directions present globally. |
| argument | [First recovery](#system) | Prove the dimension inequality by testing the pure even part and then the odd part. |
| argument | [Exterior recovery](#exterior) | Keep the contracted inner index and restore both ranges by the same global masks. |
| argument | [Reference changes](#transport) | Recover the two exterior multipliers and terminal drives in the presence of noiseless summands. |
| argument | [Center](#comparison) | Verify the paired center and individual memberships on the original letters. |
| argument | [Common contraction](#incidence) | Fix one triple for all terms at a given letter and prove the pointwise derivative bound. |
| argument | [Limit](#limits) | Order the choices before letting the probability and area losses vanish. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Use the singular interpretation in the Task. |
| dependency | [the finite diagonal theorem](Yin_C_F0703_v2.md#statement) | Use its flag hypotheses and conventions apart from the finite label bound. |
| dependency | [the disjoint square test](Yin_C_F0701_v1.md#off) | Test rectangles unaffected by the diagonal correction. |
| dependency | [the selection proof](Yin_C_F0701_v1.md#choice) | Choose the diagonal and obtain its smallness on most sites. |
| dependency | [the conditional reduction](Yin_C_F0701_v1.md#reduction) | Use the conditional product law and the exact signed changes on the retained cuts. |
| dependency | [the scalar comparison](Yin_C_F0698_v1.md#statement) | Handle zero affine dimension. |
| dependency | [the rectangular estimate](Yin_C_F0700_v1.md#statement) | Use the Hermitian array tests at one common input dimension. |
| dependency | [the cap argument](Yin_C_F0700_v1.md#cap) | Compare the largest inputs with the clipped complement. |
| dependency | [the prescribed test proof](Yin_C_F0716_v1.md#rectangle) | Pay the fixed exponential cost of menus under conditional exposure. |
| dependency | [one covariance plane](Yin_C_F0700_v1.md#planes) | Select the input plane and a small set of columns. |
| dependency | [the old projection](Yin_C_F0700_v1.md#old) | Charge the projected ranks before estimating the fresh covariance. |
| dependency | [independent rows](Yin_C_F0700_v1.md#cross) | Use the Gaussian row comparison and net cost. |
| dependency | [changes of coordinates](Yin_C_F0694_v1.md#selectors) | Choose the fixed reference and transport the selectors. |
| dependency | [the physical equations](Yin_C_F0707_v1.md#observations) | Use the doubled physical equations before the final compression. |
| dependency | [the first-noise calculation](Yin_C_F0695_v1.md#lists) | Expand the finite lists and recover drift images through a retained selector. |
| dependency | [the amplified substitution argument](Yin_C_F0706_v1.md#compact) | Keep bounded right inverses for the observed extension. |
| dependency | [the one-class product test](Yin_C_F0695_v1.md#statement) | Use the scalar error and the terminal tests. |
| dependency | [the extra coordinate construction](Yin_C_F0706_v1.md#lists) | Separate the bare observation on the chosen subset. |
| dependency | [the common direction count](Yin_C_F0720_v1.md#statement) | Obtain the prescribed predicted spaces from incident records. |
| dependency | [exterior estimates (7)](Yin_C_F0419_v1.md#exterior) | Use both exterior ranges with the global mask. |
| dependency | [the copied-row proof](Yin_C_F0419_v1.md#direction) | Check the copied tests with the varying output multipliers. |
| dependency | [ordinary summable schedule](Yin_C_F0706_v1.md#preparation) | Use common omissions with the independent masked inputs. |
| dependency | [exterior iteration](Yin_C_F0680_v1.md#exterior) | Recover the noise coordinates in successive subsets. |
| dependency | [invertible marked sum](Yin_C_F0694_v1.md#words) | Insert the marked inverse pair for the output and the final factorization. |
| dependency | [operator test](Yin_C_F0706_v1.md#operator) | Test one supported input group at a time. |
| dependency | [the signed calculation](Yin_C_F0698_v1.md#observation) | Specify both signed drives at the current alternative. |
| dependency | [identity test (8)](Yin_C_F0695_v1.md#drives) | Use the least stretch at the source for the directional count. |
| dependency | [identity prescription](Yin_C_F0696_v1.md#correction) | Normalize the failing target before simultaneously correcting the responses. |
| dependency | [complementary equations](Yin_C_F0696_v1.md#rectangle) | Project to the complementary equations with no correction error. |
| dependency | [elimination count](Yin_C_F0696_v1.md#count) | Account for the common parameters and the corrected axes in the interpolation rank. |
| dependency | [reverse average](Yin_C_F0696_v1.md#reverse) | Weight the actual exchange on the alternative. |
| dependency | [the physical calculation](Yin_C_F0703_v2.md#directions) | Keep the median defect in the allowed translation spaces. |
| dependency | [stack estimate](Yin_C_F0705_v1.md#statement) | Use the stack estimate on the actual letters and the fixed active channels. |
| dependency | [the common rank reductions and passage to the limit](Yin_C_F0703_v2.md#limit) | Apply the final rank reductions, conditional subsequences and centered kernel. |
| dependency | [the substitution change](Yin_C_F0707_v1.md#paths) | Reverse a normalized word at the common reference. |
| dependency | [the unshifted calculation](Yin_C_F0694_v1.md#fixed) | Check both individual corners for the stack bound. |
| dependency | [the paired algebra and its comparison](Yin_C_F0694_v1.md#algebra) | Verify the variable paired algebra and its two finite lists. |
| dependency | [complementary minors](Yin_C_F0694_v1.md#polynomial) | Use the original flag in the omitted minors. |
| dependency | [tail argument](Yin_C_F0694_v1.md#tails) | Use bounded site compressions and the tails on the retained letters. |
| dependency | [level argument](Yin_C_F0694_v1.md#degree) | Clear the fixed list of channel expressions before bounding degrees. |
| dependency | [the derivative argument at one level](Yin_C_F0720_v1.md#derivative) | Use the single tuple implication with transformed left and right multipliers. |
| dependency | [initial inverse \(G\)](Yin_C_F0698_v1.md#inverse) | Use both Gaussian lists at the actual width. |
| dependency | [ordinary singular estimate](Yin_C_F0626_v1.md#variables) | Bound the sublinear nullity on the full unbordered square. |
| dependency | [the site preparation](Yin_C_F0703_v2.md#sites) | Keep all required site ranges even on large solutions. |
| dependency | [the finite diagonal theorem](Yin_C_F0703_v2.md#primary) | Use the primary and secondary change on the original letters. |
| dependency | [the product of primary alphabets](Yin_C_F0713_v1.md#argument) | Group one exchange per direction pool in each primary choice. |
| dependency | [the positive section argument](Yin_C_F0664_v1.md#positive) | Keep a common positive section throughout the primary cube. |
| dependency | [the conditional Gaussian implication](Yin_C_F0720_v1.md#probe) | Impose the filter and coefficient test before selecting a tuple. |
| dependency | [the primary selection](Yin_C_F0698_v1.md#primary) | Work with the entire row rather than separate orientations. |
| dependency | [the dimension estimate](Yin_C_F0630_v1.md#dimensions) | Preserve the actual width on all compared stars. |
| dependency | [positive probability cube](Yin_C_F0630_v1.md#grids) | Pass to a full primary cube with positive section mass. |
| dependency | [the grouping at a prescribed point](Yin_C_F0720_v1.md#corner) | Keep both polynomial height ratios at the specified level. |
| dependency | [the positive returns with one insertion leaf](Yin_C_F0716_v1.md#argument) | Use the actual reverse test to obtain a common replacement leaf. |

### Decision many-diagonals-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T09:25 |
| status | proved |
| reason | The independent review verifies the two normalizations, rank margin and contracted products, the common choices across labels and the final determinant comparison. No cardinality bound on a real diagonal in the signed rank condition remains. The limits are in probability with the stated mean and centered conclusions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Signed condition with unrestricted diagonal](#statement) | Prove the singular probability and centered limits allowing every strict flag and arbitrary real diagonal corrections in the rank condition. |
| argument | [Coordinates](#normalization) | Obtain uniformly distributed independent directions in the weighted second moment with no separation hypothesis. |
| argument | [Row estimate](#finite) | Allow prescribed maps at the receiving sites. |
| argument | [Product lists](#words) | Distinguish the observations on a subset from the directions present globally. |
| argument | [First recovery](#system) | Prove the dimension inequality by testing the pure even part and then the odd part. |
| argument | [Exterior recovery](#exterior) | Keep the contracted inner index and restore both ranges by the same global masks. |
| argument | [Reference changes](#transport) | Recover the two exterior multipliers and terminal drives in the presence of noiseless summands. |
| argument | [Center](#comparison) | Verify the paired center and individual memberships on the original letters. |
| argument | [Common contraction](#incidence) | Fix one triple for all terms at a given letter and prove the pointwise derivative bound. |
| argument | [Limit](#limits) | Order the choices before letting the probability and area losses vanish. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Use the singular interpretation in the Task. |
| dependency | [the finite diagonal theorem](Yin_C_F0703_v2.md#statement) | Use its flag hypotheses and conventions apart from the finite label bound. |
| dependency | [the disjoint square test](Yin_C_F0701_v1.md#off) | Test rectangles unaffected by the diagonal correction. |
| dependency | [the selection proof](Yin_C_F0701_v1.md#choice) | Choose the diagonal and obtain its smallness on most sites. |
| dependency | [the conditional reduction](Yin_C_F0701_v1.md#reduction) | Use the conditional product law and the exact signed changes on the retained cuts. |
| dependency | [the scalar comparison](Yin_C_F0698_v1.md#statement) | Handle zero affine dimension. |
| dependency | [the rectangular estimate](Yin_C_F0700_v1.md#statement) | Use the Hermitian array tests at one common input dimension. |
| dependency | [the cap argument](Yin_C_F0700_v1.md#cap) | Compare the largest inputs with the clipped complement. |
| dependency | [the prescribed test proof](Yin_C_F0716_v1.md#rectangle) | Pay the fixed exponential cost of menus under conditional exposure. |
| dependency | [one covariance plane](Yin_C_F0700_v1.md#planes) | Select the input plane and a small set of columns. |
| dependency | [the old projection](Yin_C_F0700_v1.md#old) | Charge the projected ranks before estimating the fresh covariance. |
| dependency | [independent rows](Yin_C_F0700_v1.md#cross) | Use the Gaussian row comparison and net cost. |
| dependency | [changes of coordinates](Yin_C_F0694_v1.md#selectors) | Choose the fixed reference and transport the selectors. |
| dependency | [the physical equations](Yin_C_F0707_v1.md#observations) | Use the doubled physical equations before the final compression. |
| dependency | [the first-noise calculation](Yin_C_F0695_v1.md#lists) | Expand the finite lists and recover drift images through a retained selector. |
| dependency | [the amplified substitution argument](Yin_C_F0706_v1.md#compact) | Keep bounded right inverses for the observed extension. |
| dependency | [the one-class product test](Yin_C_F0695_v1.md#statement) | Use the scalar error and the terminal tests. |
| dependency | [the extra coordinate construction](Yin_C_F0706_v1.md#lists) | Separate the bare observation on the chosen subset. |
| dependency | [the common direction count](Yin_C_F0720_v1.md#statement) | Obtain the prescribed predicted spaces from incident records. |
| dependency | [exterior estimates (7)](Yin_C_F0419_v1.md#exterior) | Use both exterior ranges with the global mask. |
| dependency | [the copied-row proof](Yin_C_F0419_v1.md#direction) | Check the copied tests with the varying output multipliers. |
| dependency | [ordinary summable schedule](Yin_C_F0706_v1.md#preparation) | Use common omissions with the independent masked inputs. |
| dependency | [exterior iteration](Yin_C_F0680_v1.md#exterior) | Recover the noise coordinates in successive subsets. |
| dependency | [invertible marked sum](Yin_C_F0694_v1.md#words) | Insert the marked inverse pair for the output and the final factorization. |
| dependency | [operator test](Yin_C_F0706_v1.md#operator) | Test one supported input group at a time. |
| dependency | [the signed calculation](Yin_C_F0698_v1.md#observation) | Specify both signed drives at the current alternative. |
| dependency | [identity test (8)](Yin_C_F0695_v1.md#drives) | Use the least stretch at the source for the directional count. |
| dependency | [identity prescription](Yin_C_F0696_v1.md#correction) | Normalize the failing target before simultaneously correcting the responses. |
| dependency | [complementary equations](Yin_C_F0696_v1.md#rectangle) | Project to the complementary equations with no correction error. |
| dependency | [elimination count](Yin_C_F0696_v1.md#count) | Account for the common parameters and the corrected axes in the interpolation rank. |
| dependency | [reverse average](Yin_C_F0696_v1.md#reverse) | Weight the actual exchange on the alternative. |
| dependency | [the physical calculation](Yin_C_F0703_v2.md#directions) | Keep the median defect in the allowed translation spaces. |
| dependency | [stack estimate](Yin_C_F0705_v1.md#statement) | Use the stack estimate on the actual letters and the fixed active channels. |
| dependency | [the common rank reductions and passage to the limit](Yin_C_F0703_v2.md#limit) | Apply the final rank reductions, conditional subsequences and centered kernel. |
| dependency | [the substitution change](Yin_C_F0707_v1.md#paths) | Reverse a normalized word at the common reference. |
| dependency | [the unshifted calculation](Yin_C_F0694_v1.md#fixed) | Check both individual corners for the stack bound. |
| dependency | [the paired algebra and its comparison](Yin_C_F0694_v1.md#algebra) | Verify the variable paired algebra and its two finite lists. |
| dependency | [complementary minors](Yin_C_F0694_v1.md#polynomial) | Use the original flag in the omitted minors. |
| dependency | [tail argument](Yin_C_F0694_v1.md#tails) | Use bounded site compressions and the tails on the retained letters. |
| dependency | [level argument](Yin_C_F0694_v1.md#degree) | Clear the fixed list of channel expressions before bounding degrees. |
| dependency | [the derivative argument at one level](Yin_C_F0720_v1.md#derivative) | Use the single tuple implication with transformed left and right multipliers. |
| dependency | [initial inverse \(G\)](Yin_C_F0698_v1.md#inverse) | Use both Gaussian lists at the actual width. |
| dependency | [ordinary singular estimate](Yin_C_F0626_v1.md#variables) | Bound the sublinear nullity on the full unbordered square. |
| dependency | [the site preparation](Yin_C_F0703_v2.md#sites) | Keep all required site ranges even on large solutions. |
| dependency | [the finite diagonal theorem](Yin_C_F0703_v2.md#primary) | Use the primary and secondary change on the original letters. |
| dependency | [the product of primary alphabets](Yin_C_F0713_v1.md#argument) | Group one exchange per direction pool in each primary choice. |
| dependency | [the positive section argument](Yin_C_F0664_v1.md#positive) | Keep a common positive section throughout the primary cube. |
| dependency | [the conditional Gaussian implication](Yin_C_F0720_v1.md#probe) | Impose the filter and coefficient test before selecting a tuple. |
| dependency | [the primary selection](Yin_C_F0698_v1.md#primary) | Work with the entire row rather than separate orientations. |
| dependency | [the dimension estimate](Yin_C_F0630_v1.md#dimensions) | Preserve the actual width on all compared stars. |
| dependency | [positive probability cube](Yin_C_F0630_v1.md#grids) | Pass to a full primary cube with positive section mass. |
| dependency | [the grouping at a prescribed point](Yin_C_F0720_v1.md#corner) | Keep both polynomial height ratios at the specified level. |
| dependency | [the positive returns with one insertion leaf](Yin_C_F0716_v1.md#argument) | Use the actual reverse test to obtain a common replacement leaf. |
| review | [Independent review](../audits/reviews/Yin_R_F0727_v1.md#finding) | Independent review of the signed rank theorem with arbitrary diagonal corrections and all strict factors. |
