---
author: Yin
---

# One real direction at each upper position with a common phase per letter

<a id="statement"></a>
## The limit on the singular samples

In [the singular problem of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) take a fixed affine realization
\[
           M_z=\begin{pmatrix}D-zI_m&C\\ B&Q\end{pmatrix},\qquad
           R_n=D(W)-C(W)Q(W)^\dagger B(W),\qquad
           R_\infty=D(s)-C(s)Q(s)^{-1}B(s).
\]
Here \(Q\) has order \(q\), \(s\) is a free standard semicircular family in a finite von Neumann algebra with a faithful normal trace, and \(Q(s)\) is injective.
Use its affiliated inverse and the actual Moore–Penrose inverse at each finite size.
Assume every strict factor of the [upper triangular flags of \(Q^*\) and \(M_z\)](Yin_C_F0628_v1.md#actions) carries a nonzero noise coefficient.
Use the generic spectral parameter for the latter flag.
The factors may repeat, constant factors with noise are allowed and the extensions may be nontrivial.

Use [independent Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) with (L-off), (D-trunc) and arbitrary coupling across sizes.
After a common deterministic diagonal unitary conjugation suppose that
\[
                  W_{j,il}=\chi_{j,n} X_{j,il}\quad(i<l),
                   \qquad |\chi_{j,n}|=1,                            \tag{1}
\]
where the phases are deterministic and the strict upper \(X_{j,il}\) are real, centered, of variance \(1/n\), with no further law condition.
Use Hermitian reflection for \(W\) and symmetric reflection with zero diagonal for \(X\).
There is **no** rate or separation condition on the phases, nor a bound on the number of values of a diagonal.
The order of the sites is common to the letters.

Then the eigenvalue probabilities of \(R_n\) with algebraic multiplicities and masses \(1/(mn)\) converge weakly in probability to the Brown probability of \(R_\infty\) in the normalized output trace.
Their mean probabilities converge weakly.
Logarithmic potentials after subtracting their respective unit disk averages converge in probability in every local \(L^v,\ 1\le v<\infty\), with convergence to zero of every positive finite moment of the norm of the error on each disk.
This includes all sizes.
An [example below](#example) has two repeated nonconstant factors, a singular denominator on every odd size and a nonnormal sample output with a nonzero lower block.

<a id="argument"></a>
<a id="diagonal"></a>
## Choosing coordinates for the diagonal variations

Conjugation on the sites preserves the hypotheses and conjugates the finite output by the same site change on every channel.
Pass to subsequences with fixed choices of a reference sign per letter.
Use \(+\) if \(|\Re\chi_j|\ge|\Im\chi_j|\), and \(-\) otherwise, suppressing \(n\) on the phases.
Condition first on the diagonal data as in [the conditional subsequence argument](Yin_C_F0701_v1.md#reduction).
Indeed from any subsequence one can take a further deterministic subsequence on which the average of the truncated diagonal squares tends to zero almost surely by (D-trunc) and Markov's inequality.
Only the within-size laws of errors and norms enter the assertion, so one may use conditional experiments with the original independent upper entries.
On each such path outside a null set omit \(o(n)\) sites to make all remaining diagonal moduli uniformly \(o(1)\).
These omissions are initial only for the estimates.

Write \(t_i\) for the real vector of negative-reference diagonals at the retained sites, with zero coordinates on the other letters.
After further subsequences and \(o(n)\) more omissions we can assume they affinely span a space of fixed dimension \(r\), and every proper affine hyperplane therein misses at least \(\delta n\) of them for some fixed \(\delta>0\).
Indeed whenever the minimum missed fraction has a subsequence tending to zero, omit those misses and decrease dimension.
Reassign the omitted data to retained values just for this list and set the positive-reference diagonals there to zero.
Use the original data in the physical inverses.

We give the diagonal normalization explicitly.
Use orthonormal coordinates in the affine hull.
If \(r=0\) take the common value \(c\), no directions and all sites regular.
Otherwise fix a small \(\epsilon'>0\), \(r\epsilon'<\delta\), and minimize over real invertible \(M\) and centers \(c\) in that hull
\[
       \frac1n\sum_i\log(1+\|M(t_i-c)\|^2)-2\epsilon'\log|\det M| .
\]
The normalization is from the development work on many diagonal values for Yin on 2026-12-27.
A minimizer exists at each size.
For each fixed \(M\) one may project the transformed center onto the convex hull of the transformed points, decreasing the objective, so the center may be taken in the original convex hull.
At this fixed size at least \(\delta n\) projections of \(t_i-c\) along every real unit vector have absolute value bounded below by some common positive number, depending on size, by compactness and the hyperplane condition.
Use the leading right singular direction to see that the objective tends to infinity as \(\|M\|\to\infty\).
It also tends to infinity at bounded norm and vanishing determinant.
With \(v_i=M(t_i-c)\), \(\alpha_i=(1+\|v_i\|^2)^{-1/2}\), differentiation in the center and along \((I+tH)M\) gives
\[
     n^{-1}\sum_i\alpha_i^2 v_i=0,\quad
     n^{-1}\sum_i\alpha_i^2 v_i v_i^{\mathsf T}=\epsilon'I_r,\quad
     n^{-1}\sum_i\alpha_i^2=1-r\epsilon'.                              \tag{2}
\]
In particular at most \(2r\epsilon'n\) sites have \(\|v_i\|>1\).
Write \(\tau_h\) for the columns of \(M^{-1}\) in the original coordinates, so \(t_i-c=\sum_h v_{ih}\tau_h\).
Their norms tend uniformly to zero at fixed \(\epsilon'\), by multiplying the second identity on both sides by the inverse and its transpose and using the diameter bound.
No lower bound on the distances of the points was used uniformly in \(n\).
The construction is for a fixed conditional path and fixed tolerance.
All further subsequences on such a path can be used in proving convergence of the scalar conditional error probabilities there.

<a id="coefficients"></a>
## The coefficient lists in the two orders

Take [the signed reference and moving selector](Yin_C_F0694_v1.md#selectors) at \(c\), with the reference signs just chosen.
Use all the fixed strict factors of the three triangular groups \(Q^*,M_z,Q^*\) of total order \(d=m+3q\), first before and then after the channel changes for \(c\).
Work on the fixed regular compact sets and sheets in that argument.
Denote by \(A_0,A_j\) the resulting physical coefficients on the original letters in these coordinates, writing \(A_0\) before addition of the center \(c\).
Use the same notation in constructions carried through the changes by their two-sided change rules.
Write \(P\) for the pure selector on both orientations of the active part of the middle group in changed coordinates, of order \(a\) per orientation.
For \(a=0\) the [empty comparison](Yin_C_F0627_v1.md#assembly) suffices.
Assume henceforth \(a>0\).

For doubled channels set
\[
 \begin{split}
      N_0&=\operatorname{diag}(A_0+\sum c_j A_j,\
                                     (A_0+\sum c_j A_j)^{\mathsf T}),\\
      N_j^+&=\operatorname{diag}(\chi_j A_j,\bar\chi_j A_j^{\mathsf T}),\qquad
      N_j^-=\operatorname{diag}(\bar\chi_j A_j,\chi_j A_j^{\mathsf T}),\\
      N_j^{\rm ref}&=\operatorname{diag}(A_j,\sigma_j A_j^{\mathsf T}),
           \qquad R=\operatorname{diag}(I_d,-I_d),\qquad
      \Gamma_h=\sum_{j:\sigma_j=-1}\tau_{hj} N_j^{\rm ref} R .
 \end{split}                                                          \tag{3}
\]
Here \(\sigma_j\) is the reference sign and \(\tau_{hj}\) is the \(j\)-th coordinate of the \(h\)-th column above.
We can use every \(N_j^{\rm ref}\) with bounded coefficients.
Take \((N_j^++N_j^-)/(2\Re\chi_j)\) on positive-reference letters and \((N_j^+-N_j^-)/(2{\rm i}\Im\chi_j)\) on the negative ones.
The relevant absolute denominator is at least \(\sqrt2\).
Use the fixed reference auxiliary substitution, distributing its noise matrices by these formulas, with zero substitution at \(\Gamma_h\).
All coefficients, substitution matrices and inverses stay bounded.

On the ordinary sites the equation for the actual unbordered pencil and its transpose has precisely the two ordered lists on \(X\) and drift
\[
              N_0+\sum_{\sigma_j=+1} W_{j,ii} N_j^{\rm ref}
                                  +\sum_h v_{ih}\Gamma_h .             \tag{4}
\]
Indeed the involution removes the minus sign from the diagonal additions and the transpose interchanges the two edge orientations.
Use the reassigned values above on the omitted sites just to extend this system.
The unbordered nullity is still \(o(n)\) on deterministic upper schedules outside the usual summable failures.
This follows from [the ordinary singular laws and flag bound](Yin_C_F0626_v1.md#variables) applied on \(W\) to the triangular groups and their transposes, and then the \(o(n)\) diagonal changes.
One can equivalently apply the argument along further almost sure subsequences with deterministic sublinear bounds.
No inverse of the modified pencil is taken.

Use [the two product lists in the ordered drift estimate](Yin_C_F0721_v1.md#statement).
Its drift condition holds by (2)–(4) here, with \(\sum_h v_{ih}\tau_h=t_i-c\) uniformly small and the positive-reference additions uniformly small.
The two directional identities (1) there follow as follows.
On each orientation separately a single direction multiplies each nonzero noise by a scalar of modulus one.
Every strict diagonal factor remains strict with noise, including after transposition.
For fixed limiting phases and zero center there is an invertible substitution on the doubled tuple of that direction alone.
Indeed the auxiliary orders for the two individual orientations can be amplified to one common order, and the two nonempty open conditions for invertibility intersect by the [amplification argument](Yin_C_F0623_v1.md#active).
Apply the [simultaneous left multiples](Yin_C_F0643_v1.md#actions) there to this tuple.
The proof that the identity is a sum of left multiples uses the normalized generators on the strict diagonal factors, prescribing the same expression on isomorphic copies, and uses no scalar relation between the two orientations.
Use the same argument for the transposed tuple to obtain the other identity as in [the two-sided calculation](Yin_C_F0702_v1.md#words).
On a neighborhood, evaluate the same expressions and correct the resulting near-identities by their characteristic polynomials on the indicated sides.
This gives bounded expressions uniformly on a finite cover of the limiting phase and regular channel data.
The inverse blocks for the directional substitution have bounded expressions in the original terminal list using both directions.
Indeed amplify the two substitutions to a common order and take the ratio of the directional one to the reference one by multiplying by the reference inverse on the left.
It is an invertible normalized input expression with bounded inverse.
Expand that inverse by the characteristic polynomial and multiply by the reference inverse.
Taking blocks gives the assertion.
All these expressions are used only for the two identities in the ordered estimate.

<a id="algebra"></a>
## The actual directions and their reversals

Use the enlarged list of noise matrices \(N_j^\pm,\Gamma_h\) in the [single-class paired algebra](Yin_C_F0709_v1.md#algebra).
It contains the ordinary reference words with bounded expressions.
The normalized input and terminal lists of this full alphabet reduce to the sums of the two respective lists of the ordered drift estimate with bounded coefficients.
Indeed the two occurrences of \(R\) in any two extra factors can be commuted through the intervening diagonal blocks and canceled, with the remaining coefficients already in the ordinary noise span.
The converse is immediate.
The flip \(\Phi\) takes \(N_j^+\) to \(N_j^-\), fixes \(N_0,\Gamma_h\) and reverses products, so the [substitution change and flip](Yin_C_F0707_v1.md#paths) have the same bounded expansions.
On either individual orientation the enlarged noises are just bounded combinations of the original coefficients, whose span is retained by the reference list.

In [the repeated marker construction](Yin_C_F0711_v1.md#reference) use
\[
        \rho_j=\bar\chi_j/\chi_j,\qquad
        P_j=N_j^-/\bar\chi_j=\operatorname{diag}(A_j,\rho_j^{-1}A_j^{\mathsf T}).
\]
The two occurrences of \(P_j\) in the same term multiply its reverse block at zero shift by \((\rho_j^{-1}/\sigma_j)^2\) relative to the reference marker.
This has modulus one and is common to the designated class of copies, preserving the uniform invertibility there.
Consequently the construction gives mutually inverse maps \(D_*,T_*\) on the active corners at \(c\).
Use the finite generating list \(R_\nu\) for the enlarged normalized input corner, and \(C_\nu=D_*R_\nu,\ T_\nu=R_\nu T_*\) as in the paired algebra.
Every \(C_\nu\) before restriction to the active positions has a bounded expansion in terms
\[
                          L P_j K P_j R_0 .                            \tag{5}
\]
Here \(R_0,\Phi(L)\) have bounded input expressions, \(K\) has a bounded terminal expression, and the two exterior multipliers are supported on \(P\).
Indeed the original three reference multipliers work for \(D_*\), and all further input actions can be retained in the last factor.
The same is true for the flip of the **whole** direction, by expressing it first in the two-sided coefficient spaces.
In particular no reverse-phase change is required on a single upper entry.
All the direction lists used in the determinant argument have bounded lengths and bounded degrees after clearing in the fixed field generators as in that construction.
The additional real coefficients, phases and site masks are constant with respect to the level.
The finite cover for the two directional identities does not enter these determinant lists.

<a id="sites"></a>
## Sampling the inverse at a specified point

Fix a prescribed regular level and a term of (5).
Take the [actual Gaussian border and the initial inverse](Yin_C_F0698_v1.md#inverse) on \(W\) in the changed channels at \(c\).
Use the same prefixes of independent Gaussian lists for the two transverse borders of width \(k=\dim\ker Q(W)\).
For almost every level they give an invertible bordered matrix almost surely, simultaneously over the countable sizes by Fubini, since the free choice of the level avoids the finite empirical spectrum of \(R_n\) on each sample.
Take this full measure set also over every finite configuration used in a comparison by the original product law and sections.
Denote by \(G\) its inverse and by \(X^{\rm act}\) its compression to the active sites on \(O_1\).
Here and below the border lists have deterministic sublinear bounds as in that initial argument.
The full site sets \(O,O_1\) and translations are from the ordered drift estimate, including both triangular column ranges from deletions, both independent border lists and the corresponding conjugate ranges as required.
The initial omissions include the reassigned sites.
Use a switching index \(m_n\gg (\log n)^{10}\), and use the extra independent probe groups masked on the reserved set only in the primary recovery.
Take the same ordinary sets with and without those groups.
The original equations in the two orientations on \(O\) have exactly (4) and the permitted translations.
In particular arbitrary site inputs in the active positions have constant channel source coefficients there, whether inserted in the equations of \(G\) or those of \(G^{\mathsf T}\).
The [physical source identities](Yin_C_F0694_v1.md#sources) apply on the ultimate common real compression.

Use four disjoint successive intervals each of positive fixed relative size inside the middle interval \([n/4,3n/4]\).
Use the first two for primary centers and leaves and the last two for secondary centers and leaves.
Use only regular sites in \(O_1\), excluding \(o(n)\) further sites by the trace bound on the projection to the translations restricted to regular rows, without the probes.
This gives the projection condition for all required bounded support sizes.
The four available sizes have a uniform positive lower fraction for sufficiently small \(\epsilon'\).

For the letter \(j\) in (5) use the [two-candidate construction](Yin_C_F0441_v1.md#sampling) on the real \(X_j\).
The actual forward differences \(d_{il}\) in \(W_j\) on either cut then satisfy
\[
             \bar d_{il}=\rho_j d_{il},\qquad
                   1/(3n)\le |d_{il}|\le 2n^2 .                       \tag{6}
\]
The two products of marks have their common rates \(b_n/n,\ b_n\to\infty,\ b_n\le\log n\).
Use [the two-cut exposure](Yin_C_F0711_v1.md#sample) with these records.
The auxiliary data and records incident to the reserved set determine the omissions.
Exposing the omitted pairs fixes availability, and revealing other letters and the candidates fixes eligibility.
Resolve the discarded marks before using the two remaining products.
The order of the four intervals ensures the forward coefficients in (6) use only the upper triangle.
The fixed positive cut estimates and conditional binomial counts there give a positive fraction of centers with a positive fraction of eligible leaves and with degrees bounded above and below by fixed multiples of \(b_n\), with probability tending to one.
These tests and the full incidence bounds are imposed on the samples before choosing any positive section.

<a id="prescription"></a>
## Identity drives and the two orders of the resolvent identity

Use the [pointwise multilinear notation](Yin_C_F0720_v1.md#derivative) for \(X^{\rm act}\) and one tuple of probes.
On the alternative member after a secondary exchange use primary groups with scalar drives \(\bar d_l\), with the corresponding signs of the changes, in both orientations as in [the oblique response calculation](Yin_C_F0711_v1.md#phase).
The primary groups are disjoint and nonempty within each center, of bounded size.
Thus the least stretch is at least \(1/(3n)\).
The identity solutions in the two channel blocks are given at this member by \(G_{\rm alt}\) and \(G_{\rm alt}^{\mathsf T}\) on the respective scalar drives inserted in every physical coordinate.
They form a block diagonal solution list of width \(2d\) per axis.
Use the [identity prescription with the two lists](Yin_C_F0721_v1.md#use) for the matrix \(K\) of (5), using as many axes as required there beyond the common equations and deletions of the Boolean test.
The bounded homogeneous conditions include the two extra \(d\)-square matrix equations using the two secondary leaves.
Their coefficients are old in the required rectangle, since the entire pair records stay within the middle interval.
The simultaneous nullity schedule was checked after (4).

More precisely write the primary increment at \(h\) as \(I_h\alpha_0(y)+\beta_0(y)\pi_h\) and the secondary one as \(I_i u_0+v_0\pi_i\) as in [the two-site calculation (5)–(7)](Yin_C_F0698_v1.md#observation).
The four imposed equalities are
\[
 \begin{split}
   \alpha_0(y)G_{\rm alt} v_0&=0,\qquad
                                  u_0G_{\rm alt}\beta_0(y)=0,\\
   \alpha_0(y)G_{\rm alt} I_i&=\rho_j^{-1} A_j(K^-)^{\mathsf T},
                  \qquad \pi_i G_{\rm alt}\beta_0(y)=K^+ A_j .
 \end{split}
\]
The first two use the extra rows just specified, the other two the prescribed response and \(d_l=\rho_j^{-1}\bar d_l\).
The common equations are on the alternative before the secondary row and leaves are fitted.
The prescribed coefficient cost is at most \(e^{129(\log n)^3}\).
The [reverse average](Yin_C_F0718_v1.md#reverse) applies at any fixed tolerance with the regularity convention of (3).
A fixed assignment costs at most \(C/(n b_n)\) times its required old mark per row, whose independent probability is \(b_n/n\).
All tests on the ordinary sample precede the positive section.

The two orders of the resolvent identity then leave the following quantity in units of the forward edge weight on each leaf, with the partial derivatives on the common base member,
\[
       Y_{h,l}=\rho_j\sum_\alpha p_\alpha
                   z_{\alpha,l}^{\mathsf T}\mathcal J P_j K P_j z_{\alpha,h}.
                                                                         \tag{7}
\]
Indeed the reverse block contributes \(\rho_j^{-2}\) in the marked product, giving the coefficients \(\rho_j,\rho_j^{-1}\) in the two contractions of the oblique response calculation.
Formula (7) defines the same test for **every** leaf before selecting any successful edge.
In particular it is independent of the secondary center.

<a id="point"></a>
## Positive probability at one level

Write \(g_0=n/(\log n)^6\).
For a fixed finite family of polynomials and the lists above, we prove
\[
             \max_\xi |D p_{X^{\rm act}}(\xi)
                 [X^{\rm act} V_C(v,w)X^{\rm act}]|
                      \le e^{400g_0}\|p\|_{X^{\rm act}}               \tag{8}
\]
on the original unit balls for the paired directions of the list.
Here \(V_C\) is the sum with the reverse transpose as in (6) of the pointwise test.
At any desired positive probability tolerance the failure has limiting upper probability at most that tolerance, with \(\epsilon'\) sufficiently small.
There is no further exclusion of sites for (8).

For the primary choice take the full row of all \(z_{\alpha,h}\) as in [the full row representation](Yin_C_F0698_v1.md#primary), with \(h_2\) equal to its width.
Use [the selection by successive distances](Yin_C_F0643_v1.md#sites) at the point itself.
A positive fraction of ordered \(h_2\)-tuples among the good primary sites span the rows on a positive fraction of the pool with bounded coefficients.
Indeed at each step take any of the top small fixed fraction by distance to the existing span and discard that fraction from the remaining pool.
If there are fewer positive distances, discard those and stop.
Every later retained row has distance at most the selected distance at each step.
In the orthogonalized basis back substitution gives a fixed coefficient bound by subtracting the later selected rows first, since those rows also satisfied the preceding distance bounds.
There are a positive fraction of choices at each step and we can pad with arbitrary distinct sites, including in the zero rank case.
All fractions can be chosen from the pool size bound and dimension alone.

Apply (4) of the ordered drift estimate on the represented sites with zero prediction and the masked probes included in the translations.
Every row combination of the \(z_{\alpha,h}\) has its force in these translations.
Use \(R_0\) as input product and factor through the map of the selected rows, as in the full row representation.
This gives representations at all \(\mu\in O_1\) for the full rows of \(R_0 z_{\alpha,\mu}\) on the same selected sites with cost at most \(e^{g_0}\), as required in the pointwise test.
The choices of rows and all occurrences use the same representations for each \(\mu\).

Suppose (8) fails for one prescribed product (5) and one multilinear test with positive probability bounded below, using the bound in (6) of the pointwise test before the finite sums.
Intersect with the simultaneous ordinary, representation, cut, incidence, reverse, probe norm and conditional Gaussian implication events already described, at the requisite tolerances.
The [positive section argument](Yin_C_F0664_v1.md#positive) works at this point.
For clarity we describe the order.

* Retain a residue of \(k\) modulo an integer greater than \(2q(h_2+1)\).
  The [rank change on the stars](Yin_C_F0630_v1.md#dimensions) gives equal actual widths on all compared members of this residue.
  All channel data, probes, border prefixes at equal width and site insertions are fixed on the retained products.
  Average the successful primary choices over the members to fix a common ordered tuple with positive retained probability.
* Use the [positive probability cube](Yin_C_F0630_v1.md#grids) on these fixed primary rows, with any sufficiently large fixed number of positions per row.
  The degrees at these rows diverge and the available alphabets have a fixed positive fraction of all sites.
  Thus the injection replacement costs \(o(1)\), and a pair of words with distinct entries and positive common exterior mass exists at each step.
  Apply [the grouping at a point](Yin_C_F0720_v1.md#corner) to the determinant and coefficient lists of the actual inverse, then fix the common grouped strings and primary base by a further section.
  This leaves a fixed positive lower probability \(p_0\) on the secondary product.
  The rank bound uses the \(h_2\) stars only and the coefficients of the polynomial are unchanged on compared members.
* Use the [positive return with one insertion leaf](Yin_C_F0716_v1.md#argument) on that event.
  The reverse tests for the prescriptions on all \(h_2\) rows hold on the actual alternative at the required tolerance.
  At the common base of the selected exchanges the Boolean derivative bound, the grouped corner estimate, (6) here and the prescription cost give
\[
              |Y_{h,l}-c_{ilu}Y_{h,u}|
                       \le e^{10g_0}\sigma_p,\qquad
                   c_{ilu}=-d_{iu}/d_{il}.
\]
  These hold on a fixed positive multiple of \(n b_n\) distinct successful marks with one replacement \(u\), simultaneously for all the selected \(h\)'s.
  This reasoning uses only a prescribed point and no disk deficit assumption.
* Take \(u_i=1\) in [the common direction count](Yin_C_F0720_v1.md#statement) for the labels \(h\).
  The menu uses the two edge records in each ratio, and (7) gives the contraction identity on every selected leaf.
  Thus we have (2) there with a bounded dimensional \(Z\) and a positive fraction of observed leaves.
  On arbitrary probe inputs apply the operator estimate of the ordered drift result to \(\Phi(L)\) with this \(Z\), now without probe translations.
  Its hypotheses hold by the physical source calculation.
  Its codimension cost \(l_n+\dim Z=O((\log n)^9)\) fits the switching size and costs \(e^{o(g_0)}\) in the minor bound.
  It therefore gives (4) of the pointwise test.

Apply [the single probe implication](Yin_C_F0720_v1.md#probe), with \(H=\Phi(L),\ D_{a,i_0}=\rho_j P_j K P_j,\ R=R_0\).
These choices are independent of the probes.
It gives (6) there for the indicated product after removing the unit phase, contradicting the retained failure.
The conditional probe event was imposed on the original samples before choosing the section, independently of any later success.
This argument includes \(\sigma_p=0\).
Sum the fixed number of products, include the flipped list and undo the polarization to obtain (8).

Here is the tolerance convention in that proof.
First fix a failure lower bound for one test.
Use the four interval sizes with lower bounds valid for every sufficiently small \(\epsilon'\), then fix the primary selection fractions, axis counts, cube sizes and section lower bounds.
The reverse tolerance and the needed positive marked fraction and observation fraction can now be fixed from those bounds.
Choose \(\epsilon'\) small enough for all resulting uses of [the ordered estimate and its prescribed tolerances](Yin_C_F0721_v1.md#use), including the smaller fraction for its independent rectangle.
This choice precedes the moment bound from (2) and the starts of the estimates.
In particular arbitrarily small \(\epsilon'\) is allowed, and for fixed tolerance and fixed such \(\epsilon'\) the channel costs are fixed as \(n\) grows.
This proves the stated probability bound by contradiction along subsequences.

<a id="limit"></a>
## The volume comparison on the original letters

Apply the [simultaneous stack estimate](Yin_C_F0705_v1.md#statement) on the original \(W\) in the reference coordinates using its own ordinary preparation, with a single site class.
The required inclusions for \(C_\nu^+\) and \((C_\nu^-)^{\mathsf T}\) follow by [the individual algebra calculation](Yin_C_F0694_v1.md#fixed), since each extra noise is a bounded combination in each individual orientation and the shift is a linear combination there.
Use the same [common real site exclusion](Yin_C_F0703_v2.md#limit) of the stack and primary omissions, including the two denominator kernel spaces on the sites, their conjugates and the reassigned and irregular sites.
Make the remaining dimension divisible by four with at most three further real exclusions.
No spaces from (8) need to be added.
On this complement the actual inverse compresses to the active part \(Z\) of the inverse of the changed completion \(A\), as in the physical source calculation.
The estimate \(\dim\ker X^{\rm act}=o(n)\) follows from the same calculation with just the kernel spaces and the initial omissions, before the irregular exclusion, by the complementary square estimate on the fixed constant factors.

We verify the [center and volume calculation](Yin_C_F0709_v1.md#center) in these coordinates.
For a real isometry \(U\) onto the complement, take the indicated compression on both orientations of the original active square.
The drift part is the selector compression of
\[
 N_0\otimes I
    +\sum_{\sigma_j=+1} N_j^{\rm ref}
                          \otimes U^{\mathsf T}\operatorname{diag}(W_{j,ii})U
    +\sum_h\Gamma_h\otimes U^{\mathsf T}\operatorname{diag}(v_{ih})U .
\]
This follows from (4) and the site exclusions.
The diagonal site coefficients after compression have bounded norm by regularity.
Writing \(X_{j,\pm}\) for the strict triangles of \(X_j\), the noise part is the selector compression of
\[
                 \sum_{j,\pm}N_j^\pm\otimes U^{\mathsf T}X_{j,\pm}U .
\]
The two triangles are transposes, just as their channel coefficients are flips.
In particular the combined square is exactly the required pair of a matrix and its transpose.
Equivalently one can use \(X_j\) and \({\rm i}(X_{j,+}-X_{j,-})\) with the signed coefficients given by \(\Re\chi_j\) and \(\Im\chi_j\).
Both have the positive logarithmic tail bounds by [the ordinary estimates](Yin_C_F0627_v1.md#ordinary), each applied to a single Hermitian array.
Independence between these two matrices is unnecessary.
All channel terms have bounded expansions in the enlarged spaces, including the finitely many additional diagonal terms.
Thus the paired maximum volume basis, complementary minors and tail estimates there apply, with the original diagonal copies on \(W\).
The [level bounds](Yin_C_F0707_v1.md#levels) are unchanged since the new terms have finitely many level-independent scalar site matrices and bounded degree channel entries with common clearing, and the exclusion is independent of the level.
The determinant identity on this compression uses only (1) and the diagonal values, with no change made to a physical inverse.

For each fixed probability tolerance integrate the pointwise upper bound for failure of (8) over compact sets and their sheets.
One may use the reverse Fatou inequality on the bounded probabilities and then Markov's inequality for the exceptional area.
The choices of fractions and bounds on the data work across each regular compact, while taking limits in the pointwise assertions needs only almost every level.
Use decreasing tolerances and \(\epsilon'\to0\) on a sufficiently slow deterministic sequence of stages on the conditional path.
All shifts, including the finitely many \(\tau_h\), then still tend to zero.
Both the relative dimension of the exclusion and exceptional area tend to zero in probability on a compact exhaustion.
Pass to further almost sure subsequences for these conclusions.
This order uses the regular-site bound in (2) only at a fixed stage and then lets its exceptional fraction vanish.

Now [the two rank reductions and passage to the limit](Yin_C_F0709_v1.md#limit) apply with (8) on the original active balls, using both slots halved and initial rank \(2a\).
Indeed the compression is real, the stack estimate holds for the whole finite list, and the final dimension loss is sublinear.
The logarithmic cost to rank \(O(\log n)\) is \(o(n)\) by the stack estimate, and the cost at the remaining rank is \(O((1+g_0)\log n)=o(n)\).
Thus the inverse maximum has logarithm \(o(n)\) at the required sublinear ranks.
The center and level calculation gives local area convergence of \(n^{-1}\log|\det(R_n-z)|\) up to a common scalar to \(m U_{\mu^{\rm Br}_{R_\infty}}\).
Use the same [centered kernel estimate](Yin_C_F0510_v1.md#centering) for passage to local \(L^1\), the distributional Laplacian and the higher disk bounds.
The free determinant identity uses the actual realization at \(s\).
The further subsequence argument on each conditional path proves convergence of its scalar conditional failure probabilities.
Integrating them returns the assertion for the original laws, and boundedness of the centered disk norms gives all stated moments.
This uses no restriction on the coupling over the sizes.

<a id="example"></a>
## A nonzero lower block of the actual inverse on odd sizes

Take independent fair signs on the strict upper positions of two letters, divided by \(\sqrt n\).
Use \(\chi_1=e^{-n^2}+{\rm i}\sqrt{1-e^{-2n^2}}\), \(\chi_2={\rm i}\).
Use diagonal entries \((1+i/n)e^{-n^2/2}\) in row \(i\) of \(W_1\) and zero diagonal on \(W_2\), with \(i\) here the integer index.
All the hypotheses on the arrays hold.
Take
\[
         Q=\begin{pmatrix}x_2&x_1\\0&x_2\end{pmatrix},
                \qquad D=x_1 I_2,\qquad C={\rm i}I_2,\qquad B=I_2 .
\]
The free denominator is injective by the atomless semicircular law and triangularity.
The strict factors of \(Q^*\) are noisy scalar ones.
Reordering the rows and columns of \(M_z\) together gives two identical diagonal factors
\[
                \begin{pmatrix}x_1-z&{\rm i}\\1&x_2\end{pmatrix}.
\]
Each is strict.
The two noise matrices send a line off the two axes to a joint span of dimension two.
On either axis the drift supplies the other coordinate.
The two noises together fill the output on the full input.

At odd size \(W_2\) has a real unit kernel vector \(u\) and nullity one.
Indeed divide out \({\rm i}/\sqrt n\) to obtain a real skew symmetric sign matrix.
Its even principal submatrix of order \(n-1\) is invertible modulo two, since it is the identity plus the all-ones matrix modulo two and the square of the latter vanishes there.
Write \(a_n=u^{\mathsf T}W_1u\).
The imaginary skew part contributes zero, and the norm of the real off-diagonal part is at most \(\sqrt n e^{-n^2}\).
Thus eventually \(0<a_n\le 3e^{-n^2/2}\).
Solving \(Q(W)(v,w)^{\mathsf T}=(u,0)^{\mathsf T}\) gives \(w=a_n^{-1}u\), since \(W_2 w=0\) and the inner product of the first equation with \(u\) fixes its scalar.
The residual first equation is solvable because \(u-W_1w\perp u\).
Thus the same lower output holds for \(Q(W)^\dagger\) by minimum norm.
On the other hand \((u,0)^{\mathsf T}\) belongs to the kernel of \(Q(W)\), hence to that of \((Q(W)^\dagger)^*\).
The output \(R_n\) on this unit vector has norm at least \(a_n^{-1}\), while \(R_n^*\) on it has norm at most \(\|W_1\|\le 2\sqrt n\).
This proves nonnormality and the failure of the original upper triangular form, at every sufficiently large odd size.

The two real coordinates of a changing upper entry of \(W_1\) have covariance of rank one.
No common diagonal unitary can turn all its support lines into a single real or imaginary axis.
Indeed if \(\theta=\arg\chi_1\), the equations \(\theta+\psi_i-\psi_l=d\bmod\pi\) on every \(i<l\) with \(d=0\) or \(\pi/2\) imply \(\theta=d\bmod\pi\) by adding two sides of an increasing triple and subtracting the third.
Nor can two nonzero component coefficients give a positive definite normalized covariance in [the two-component criterion](Yin_C_F0713_v1.md#statement), since that real linear change of coordinates would be invertible.
This example tests the conclusion about weak convergence in probability, without a claim on the uncentered log moments.

## Current assessment

[Selected decision](#decision-single-line-reviewed)

## Assessment history

### Decision single-line-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T09:06 |
| status | open |
| reason | The proposed comparison uses ordered directions of a single real variable, a normalization of arbitrary diagonal differences and a pointwise derivative test on the actual singular samples. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [One real upper direction](#statement) | Prove the probability, mean and centered conclusions at common phase per letter with noise on every strict factor. |
| argument | [Conditional diagonals](#diagonal) | Normalize their affine hull without a lower bound on distances. |
| argument | [Both orders](#coefficients) | Verify both directional identities and the two lists for the actual unbordered equations. |
| argument | [Algebra](#algebra) | Use every additional coefficient but a fixed repeated marker for each comparison. |
| argument | [Exposures](#sites) | Keep both actual border orientations and two disjoint interior cuts. |
| argument | [Responses](#prescription) | Check the drive and the two products in the leaf formula. |
| argument | [Fixed level](#point) | Take a positive section and use one tuple before integrating the exceptional probabilities. |
| argument | [Volume](#limit) | Use the original letters in the individual estimate and the enlarged coefficient space in the paired center. |
| support | [Example](#example) | Check the odd kernel and the lower block on the actual singular samples. |
| support | [the singular problem of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Use the singular interpretation of the inverse. |
| dependency | [upper triangular flags of \(Q^*\) and \(M_z\)](Yin_C_F0628_v1.md#actions) | Specify flags of the three triangular groups. |
| support | [independent Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Use the independent arrays and two truncation conditions. |
| dependency | [the conditional subsequence argument](Yin_C_F0701_v1.md#reduction) | Pass to the conditional one-size experiments. |
| dependency | [the signed reference and moving selector](Yin_C_F0694_v1.md#selectors) | Use the pure selectors after the changes at the center. |
| dependency | [empty comparison](Yin_C_F0627_v1.md#assembly) | Apply the comparison when no active positions occur. |
| dependency | [the ordinary singular laws and flag bound](Yin_C_F0626_v1.md#variables) | Bound the unbordered nullities using the strict factors. |
| dependency | [the two product lists in the ordered drift estimate](Yin_C_F0721_v1.md#statement) | Verify both input and terminal lists with normalized additional diagonal directions. |
| dependency | [amplification argument](Yin_C_F0623_v1.md#active) | Choose a single amplified substitution for each direction. |
| dependency | [simultaneous left multiples](Yin_C_F0643_v1.md#actions) | Obtain the left multiples of the noises from the strict diagonal factors. |
| dependency | [the two-sided calculation](Yin_C_F0702_v1.md#words) | Pass to the other identity and keep bounded expressions near each limit. |
| dependency | [single-class paired algebra](Yin_C_F0709_v1.md#algebra) | Use the enlarged list at one class, including the small coefficients. |
| dependency | [substitution change and flip](Yin_C_F0707_v1.md#paths) | Convert flipped words into the ordinary lists. |
| dependency | [the repeated marker construction](Yin_C_F0711_v1.md#reference) | Keep the two marked factors at the actual phase. |
| dependency | [actual Gaussian border and the initial inverse](Yin_C_F0698_v1.md#inverse) | Insert the transverse borders with the actual width. |
| dependency | [physical source identities](Yin_C_F0694_v1.md#sources) | Compress to the inverse of the changed completion. |
| dependency | [two-candidate construction](Yin_C_F0441_v1.md#sampling) | Resample the real variable on each strict upper edge. |
| dependency | [the two-cut exposure](Yin_C_F0711_v1.md#sample) | Specify the two surviving products and the eligible rows. |
| dependency | [pointwise multilinear notation](Yin_C_F0720_v1.md#derivative) | Use common probe groups and the full physical solution rows. |
| dependency | [the oblique response calculation](Yin_C_F0711_v1.md#phase) | Compute both factors of the oblique phase. |
| dependency | [the ordered estimate and its prescribed tolerances](Yin_C_F0721_v1.md#use) | Apply the prescription and operator test at fixed tolerances. |
| dependency | [the two-site calculation (5)–(7)](Yin_C_F0698_v1.md#observation) | Prescribe the extra leaf equations for the two resolvent identities. |
| dependency | [reverse average](Yin_C_F0718_v1.md#reverse) | Weight the reverse exchange by a required present mark. |
| dependency | [the full row representation](Yin_C_F0698_v1.md#primary) | Recover the action on the right in every occurrence. |
| dependency | [the selection by successive distances](Yin_C_F0643_v1.md#sites) | Keep a fixed positive fraction of choices at the prescribed point. |
| dependency | [positive section argument](Yin_C_F0664_v1.md#positive) | Use the selected sites on every corner before the return. |
| dependency | [rank change on the stars](Yin_C_F0630_v1.md#dimensions) | Retain a common border width by a residue. |
| dependency | [positive probability cube](Yin_C_F0630_v1.md#grids) | Use two words per selected primary row. |
| dependency | [the grouping at a point](Yin_C_F0720_v1.md#corner) | Keep the two relative corner bounds at the point, including zero norm. |
| dependency | [positive return with one insertion leaf](Yin_C_F0716_v1.md#argument) | Obtain a single replacement for a positive multiple of the marked count. |
| dependency | [the common direction count](Yin_C_F0720_v1.md#statement) | Form the menu with constant center direction. |
| dependency | [the single probe implication](Yin_C_F0720_v1.md#probe) | Convert the observation and operator bounds into the derivative on the original balls. |
| dependency | [simultaneous stack estimate](Yin_C_F0705_v1.md#statement) | Use the original letters for the joint rank inequality. |
| dependency | [the individual algebra calculation](Yin_C_F0694_v1.md#fixed) | Verify membership of both enlarged direction slots. |
| dependency | [common real site exclusion](Yin_C_F0703_v2.md#limit) | Include both denominator kernels and the regularity exclusions. |
| dependency | [center and volume calculation](Yin_C_F0709_v1.md#center) | Check the signed and diagonal center with the required tail estimates. |
| dependency | [the ordinary estimates](Yin_C_F0627_v1.md#ordinary) | Use marginal logarithmic upper tails for each of the two triangular combinations. |
| dependency | [level bounds](Yin_C_F0707_v1.md#levels) | Keep the required clearing and degree bounds on the fixed spectral field. |
| dependency | [the two rank reductions and passage to the limit](Yin_C_F0709_v1.md#limit) | Apply the initial and final rank inequalities and the free identity. |
| dependency | [centered kernel estimate](Yin_C_F0510_v1.md#centering) | Return to local norms with every finite moment. |
| dependency | [the two-component criterion](Yin_C_F0713_v1.md#statement) | Distinguish a rank-one support line from the lower covariance regime. |

### Decision single-line-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T09:14 |
| status | proved |
| reason | The independent review verifies the two directional identities, both uses of the diagonal data, the prescribed point test and volume calculation, and the odd singular example. This establishes convergence in probability under a common phase per letter and noise on every strict factor, with centered potential conclusions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [One real upper direction](#statement) | Prove the probability, mean and centered conclusions at common phase per letter with noise on every strict factor. |
| argument | [Conditional diagonals](#diagonal) | Normalize their affine hull without a lower bound on distances. |
| argument | [Both orders](#coefficients) | Verify both directional identities and the two lists for the actual unbordered equations. |
| argument | [Algebra](#algebra) | Use every additional coefficient but a fixed repeated marker for each comparison. |
| argument | [Exposures](#sites) | Keep both actual border orientations and two disjoint interior cuts. |
| argument | [Responses](#prescription) | Check the drive and the two products in the leaf formula. |
| argument | [Fixed level](#point) | Take a positive section and use one tuple before integrating the exceptional probabilities. |
| argument | [Volume](#limit) | Use the original letters in the individual estimate and the enlarged coefficient space in the paired center. |
| support | [Example](#example) | Check the odd kernel and the lower block on the actual singular samples. |
| support | [the singular problem of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Use the singular interpretation of the inverse. |
| dependency | [upper triangular flags of \(Q^*\) and \(M_z\)](Yin_C_F0628_v1.md#actions) | Specify flags of the three triangular groups. |
| support | [independent Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Use the independent arrays and two truncation conditions. |
| dependency | [the conditional subsequence argument](Yin_C_F0701_v1.md#reduction) | Pass to the conditional one-size experiments. |
| dependency | [the signed reference and moving selector](Yin_C_F0694_v1.md#selectors) | Use the pure selectors after the changes at the center. |
| dependency | [empty comparison](Yin_C_F0627_v1.md#assembly) | Apply the comparison when no active positions occur. |
| dependency | [the ordinary singular laws and flag bound](Yin_C_F0626_v1.md#variables) | Bound the unbordered nullities using the strict factors. |
| dependency | [the two product lists in the ordered drift estimate](Yin_C_F0721_v1.md#statement) | Verify both input and terminal lists with normalized additional diagonal directions. |
| dependency | [amplification argument](Yin_C_F0623_v1.md#active) | Choose a single amplified substitution for each direction. |
| dependency | [simultaneous left multiples](Yin_C_F0643_v1.md#actions) | Obtain the left multiples of the noises from the strict diagonal factors. |
| dependency | [the two-sided calculation](Yin_C_F0702_v1.md#words) | Pass to the other identity and keep bounded expressions near each limit. |
| dependency | [single-class paired algebra](Yin_C_F0709_v1.md#algebra) | Use the enlarged list at one class, including the small coefficients. |
| dependency | [substitution change and flip](Yin_C_F0707_v1.md#paths) | Convert flipped words into the ordinary lists. |
| dependency | [the repeated marker construction](Yin_C_F0711_v1.md#reference) | Keep the two marked factors at the actual phase. |
| dependency | [actual Gaussian border and the initial inverse](Yin_C_F0698_v1.md#inverse) | Insert the transverse borders with the actual width. |
| dependency | [physical source identities](Yin_C_F0694_v1.md#sources) | Compress to the inverse of the changed completion. |
| dependency | [two-candidate construction](Yin_C_F0441_v1.md#sampling) | Resample the real variable on each strict upper edge. |
| dependency | [the two-cut exposure](Yin_C_F0711_v1.md#sample) | Specify the two surviving products and the eligible rows. |
| dependency | [pointwise multilinear notation](Yin_C_F0720_v1.md#derivative) | Use common probe groups and the full physical solution rows. |
| dependency | [the oblique response calculation](Yin_C_F0711_v1.md#phase) | Compute both factors of the oblique phase. |
| dependency | [the ordered estimate and its prescribed tolerances](Yin_C_F0721_v1.md#use) | Apply the prescription and operator test at fixed tolerances. |
| dependency | [the two-site calculation (5)–(7)](Yin_C_F0698_v1.md#observation) | Prescribe the extra leaf equations for the two resolvent identities. |
| dependency | [reverse average](Yin_C_F0718_v1.md#reverse) | Weight the reverse exchange by a required present mark. |
| dependency | [the full row representation](Yin_C_F0698_v1.md#primary) | Recover the action on the right in every occurrence. |
| dependency | [the selection by successive distances](Yin_C_F0643_v1.md#sites) | Keep a fixed positive fraction of choices at the prescribed point. |
| dependency | [positive section argument](Yin_C_F0664_v1.md#positive) | Use the selected sites on every corner before the return. |
| dependency | [rank change on the stars](Yin_C_F0630_v1.md#dimensions) | Retain a common border width by a residue. |
| dependency | [positive probability cube](Yin_C_F0630_v1.md#grids) | Use two words per selected primary row. |
| dependency | [the grouping at a point](Yin_C_F0720_v1.md#corner) | Keep the two relative corner bounds at the point, including zero norm. |
| dependency | [positive return with one insertion leaf](Yin_C_F0716_v1.md#argument) | Obtain a single replacement for a positive multiple of the marked count. |
| dependency | [the common direction count](Yin_C_F0720_v1.md#statement) | Form the menu with constant center direction. |
| dependency | [the single probe implication](Yin_C_F0720_v1.md#probe) | Convert the observation and operator bounds into the derivative on the original balls. |
| dependency | [simultaneous stack estimate](Yin_C_F0705_v1.md#statement) | Use the original letters for the joint rank inequality. |
| dependency | [the individual algebra calculation](Yin_C_F0694_v1.md#fixed) | Verify membership of both enlarged direction slots. |
| dependency | [common real site exclusion](Yin_C_F0703_v2.md#limit) | Include both denominator kernels and the regularity exclusions. |
| dependency | [center and volume calculation](Yin_C_F0709_v1.md#center) | Check the signed and diagonal center with the required tail estimates. |
| dependency | [the ordinary estimates](Yin_C_F0627_v1.md#ordinary) | Use marginal logarithmic upper tails for each of the two triangular combinations. |
| dependency | [level bounds](Yin_C_F0707_v1.md#levels) | Keep the required clearing and degree bounds on the fixed spectral field. |
| dependency | [the two rank reductions and passage to the limit](Yin_C_F0709_v1.md#limit) | Apply the initial and final rank inequalities and the free identity. |
| dependency | [centered kernel estimate](Yin_C_F0510_v1.md#centering) | Return to local norms with every finite moment. |
| dependency | [the two-component criterion](Yin_C_F0713_v1.md#statement) | Distinguish a rank-one support line from the lower covariance regime. |
| review | [Independent review](../audits/reviews/Yin_R_F0726_v1.md#finding) | Independent review of the common phase theorem and its nonnormal singular example. |
