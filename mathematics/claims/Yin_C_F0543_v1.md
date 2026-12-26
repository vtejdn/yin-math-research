---
author: Yin
---

# Four values per upper entry suffice to test Brown convergence and its Lindeberg converse

<a id="statement"></a>
## Criteria with finite polynomial inequalities

Use the [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) of size \(n\ge2\) with \(d\) colors.
The strict upper entries in raw units \(\xi_{j,il}\) are independent and centered with second absolute moment one.
Use \(W_{j,il}=\xi_{j,il}/\sqrt n\) for \(i<l\), conjugate reflection, and independent real diagonals in normalized units, independent also of all strict uppers.
Write
\[
 \begin{split}
   L_j&=\frac{2}{n(n-1)}\sum_{i<l}
         \mathbb E\big[|\xi_{j,il}|^2\min(1,|\xi_{j,il}|^2/n)\big],\\
   D&=\frac1n\sum_{j,i}\mathbb E\min(1,|W_{j,ii}|^2),\qquad
   D_2=\sum_{j,i}\mathbb E|W_{j,ii}|^2,\qquad
   \Gamma=D+\sum_j L_j .
 \end{split}
\]
Here \(L_j\to0\) is exactly (L-off) on that color.
Indeed \(L_j\) is bounded by \(\eta^2\) plus the tail average at threshold \(\eta>0\), and bounds that tail average times \(\min(1,\eta^2)\) from below.
Thus \(D\to0\) is (D-trunc), \(\Gamma\to0\) imposes both conditions, and \(D_2=O(1)\) means bounded average raw diagonal second moments.

A finite experiment at size \(n\) has **deterministic** real diagonal values and for each strict upper entry at most four complex values with nonnegative weights of sum one, weighted mean zero and weighted squared modulus one, in raw units.
Different positions and colors may use different data.
In all finite tests compute expectations by summing over the Cartesian product with product weights.
This finite sum is part of the specified polynomial test, regardless of its size.

Take any fixed scalar or \(m\)-square matrix polynomial \(P\) in the selfadjoint letters, with no normality assumption, and the Brown probability of \(P(s)\) for free standard semicirculars.
Fix a letter \(j_*\).
Use either the weak error \(E_n^{\rm w}\) or the ordinary potential error \(E_n^{\rm u}\) [defined below](#errors).
Both take values in \([0,1]\).
The following coefficient criterion applies separately to the two errors.

**Necessity fails under (D-trunc) if and only if** there is a rational \(0<e<1\) such that for every positive integer \(a\) there is an integer \(n\ge\max(2,a)\) for which the finite experiment satisfies
\[
              L_{j_*}\ge e,\qquad D\le 1/a,\qquad
                                  \mathbb E E_n\le 1/a.                \tag{1}
\]
For each fixed \(n,a,e\), existence in (1) is a finite semialgebraic condition on the real and imaginary parts of the coefficients alone.
Thus one takes a countable union in \(e\), intersection in \(a\), and union in \(n\) of those coefficient sets.
Their complement gives the polynomials forcing (L-off) in the selected color.
This criterion has an unbounded size search.
In contrast, the [tree tests for selfadjoint polynomials](Yin_C_F0538_v1.md#statement) have a prescribed finite size at each fixed \(e,a\).
Neither criterion asserts a terminating decision procedure for the whole classification.

For the weak error the convergence required in this converse is weak convergence of the empirical eigenvalue probabilities to the target in probability.
For the ordinary error it is convergence of ordinary logarithmic potentials in local \(L^1\) in probability.
In both cases the answer is unchanged on requiring almost-sure convergence under one coupling or **every** coupling, including simultaneous convergence on all bounded continuous tests in the weak case and all finite local \(L^q\), \(1\le q<\infty\), in the potential case.
The weak criterion also applies to the centered potentials.
In these equivalences failure of necessity means that there exists an array violating (L-off) in the selected letter with the specified convergence.
No implication from convergence of the mean probabilities alone is used.

For the input class \(D_2=O(1)\), replace the bound on \(D\) in (1) by \(D_2\le B\) for some one positive integer \(B\) across all \(a\).
For zero diagonals simply require them in the experiment.
In either of these two input classes the weak and ordinary criteria agree, even on requiring convergence of all finite positive moments of the local norm errors together with almost-sure convergence.
In each case a failure witnessed by the criterion can be realized using finite experiments in **every** size.

<a id="summability"></a>
## A uniform fixed-tolerance condition for qualitative sufficiency

For the weak error allow also any [fixed affine realization](Yin_C_F0418_v6.md#statement)
\[
                 R=D_0-CQ^{-1}B,\qquad
           L_z=\begin{pmatrix} D_0-zI_m&C\\ B&Q\end{pmatrix}
\]
with injective free denominator \(Q(s)\).
The denominator size is \(h\), with zero allowed.
For exact evaluation set the error to zero off the event that \(Q(W)\) is invertible.
For the projective version use the root probability of \(\det L_z(W)\) in degree \(mn\), counting missing degree at infinity, and set the error to zero off the event that the polynomial is nonzero.
The corresponding convergence assertions are along the indicated events, not assertions about their probabilities.
Matrix polynomials may be used directly, with no restriction on the sizes.

For fixed real \(\epsilon,\delta>0\) use the finite experiments to define
\[
             b_n(\delta,\epsilon)
                =\sup_{\Gamma\le\delta}
                           \mathbb P\{E_n^{\rm w}>\epsilon\},          \tag{2}
\]
taking zero for an empty class.
Each strict threshold on \(b_n\) is again given by a finite semialgebraic test.
Then qualitative (L-off) and (D-trunc) give the specified almost-sure weak convergence for every array under every coupling **if and only if**
\[
        \text{for every rational }\epsilon>0
        \text{ some rational }\delta>0\text{ satisfies }
                         \sum_n b_n(\delta,\epsilon)<\infty .           \tag{3}
\]
The same conclusion holds for the ordinary error of a polynomial on replacing the error in (2) and the desired convergence mode in the assertion.
In particular, when (3) fails there are finite experiments with \(\Gamma\to0\) and **independent sizes** violating the proposed almost-sure conclusion.
For the weak error, the exact, projective and all-deterministic-positive-input-noise universal assertions are equivalent.
They also imply the almost-sure weak Taylor conclusions of the [projective comparison](Yin_C_F0510_v1.md#noise).
For each weak test (2) always satisfies
\[
                        \lim_{\delta\downarrow0}\limsup_n
                                     b_n(\delta,\epsilon)=0.          \tag{4}
\]
These criteria concern [F0012, Axis A](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg).
They do not infer (3) from (4) or give an unconditional resolution of weak almost-sure sufficiency.

<a id="errors"></a>
## Calculating the two errors from coefficients

Enumerate the compactly supported planar tests
\[
        \phi_j(z)=\big(1-|z-c_j|^2/r_j^2\big)_+^3,\qquad
                    c_j\in\mathbb Q+i\mathbb Q,\quad r_j\in\mathbb Q_{>0}.
\]
Use value zero at infinity.
They are \(C^2\), take values in \([0,1]\), and convergence of their integrals to those of a planar probability implies weak convergence.
Indeed after normalization by area integral, the radial functions at zero form an approximate identity for radii decreasing to zero.
Convolution against a compactly supported continuous function at a fixed such radius is uniformly approximable by finite sums of translates at rational centers by Riemann sums.
This proves vague convergence, and the limiting mass one gives weak convergence also for probabilities on the sphere when the limit is planar.

Write \(H_z=P-zI_m,\ h=0\) for polynomials and \(H_z=L_z\) for rational realizations.
Use the ordinary channel trace \(\operatorname{Tr}_{m+h}\).
Choose a positive polynomial \(C_j\) in the real coefficient coordinates with
\[
              \|H_z(s)\|^2<C_j\qquad(|z-c_j|\le r_j).
\]
For example represent the matrix as a sum of scalar coefficients \(a\) times matrix units times words of lengths \(k\), together with the spectral term.
One can take
\[
          C_j=1+\Big(1+|\operatorname{Re}c_j|+|\operatorname{Im}c_j|
                           +r_j+\sum_a 2^k(1+|a|^2)\Big)^2
\]
using \(\|s_l\|=2\) and including all positions in a fixed coefficient list.
Define
\[
  t_{n,j}=
   -\frac1{4\pi m}
       \sum_{v=1}^n\frac1v
       \int_{\mathbb C}\Delta\phi_j(z)\,
        (\operatorname{Tr}_{m+h}\otimes\tau)
              \left(I-\frac{H_z(s)^*H_z(s)}{C_j}\right)^v\,dA(z).
                                                                         \tag{5}
\]
The notation in (5) takes the trace of the \(v\)-th matrix power.
Let \(b_{n,j}\) be \(t_{n,j}\) clipped into \([0,1]\).
These constants use only finite expansions.
Compute the traces by noncrossing pairings of like letters, and translate to the disk center before integrating.
In complex coordinates the integral of \(z^a\bar z^b\) on the radius-\(r_j\) disk at zero is zero for \(a\ne b\) and \(\pi r_j^{2a+2}/(a+1)\) otherwise.
The factor \(\pi\) cancels.
Clipping and all denominators in (5) are therefore semialgebraic with rational data.

Use the eigenvalue or root probability \(\nu_n\) on the event in question.
Take
\[
      E_n^{\rm w}=\sum_{j=1}^n 2^{-j}
                            \left(\int\phi_j\,d\nu_n-b_{n,j}\right)^2 .
\]
For the ordinary polynomial error choose \(R>1+\|P(s)\|\) by the same coefficient bound, for example \(R=3+\sum_a2^k(1+|a|^2)\).
Use the \(mn\) finite eigenvalues counted with algebraic multiplicity and set
\[
 E_n^{\rm u}=\min\left(1,E_n^{\rm w}
           +\left(\prod_{\lambda}\max(1,|\lambda|/R)\right)^{1/(mn)}-1\right).
                                                                         \tag{6}
\]
For fixed sizes all the required tests are finite.
Represent complex variables by pairs of real variables.
Recover the finite root lists by coefficient comparison with a product of monic linear factors times the leading coefficient, splitting off the actual degree by finite cases.
The list order has no effect on the sums.
Root moduli and nonnegative real roots of fixed integral orders are specified by polynomial constraints.
Use the event conventions before making these comparisons.
The finite number of product outcomes and the finite experiment constraints give first-order real formulas, using separate cases for an indicator in (2).
For example a positive strict lower threshold for the supremum is exceeded exactly when some admissible experiment exceeds it.
The [real projection theorem](../audits/literature/Cos00/readme.md#ordered-real-field), Theorem 2.6 in the October 2002 text, gives the semialgebraic assertions.

<a id="argument"></a>
<a id="target"></a>
## Identification of the errors, including atoms

Write \(\mu\) for the corresponding free Brown probability and \(U_\mu\) for its ordinary potential.
The [Brown potential formula](../audits/literature/HS07/Yin_U002.md#hs07-u002), HS07, Theorem 2.7 in the author edition, applies directly for the bounded matrix polynomial.
For the affiliated case use the [free Schur identity (2)](Yin_C_F0418_v6.md#generic).
In both cases
\[
  \frac1{2m}(\operatorname{Tr}_{m+h}\otimes\tau)
                     \log(H_z(s)^*H_z(s))=U_\mu(z)+c
\]
for a finite constant \(c\), zero for the polynomial convention.
These functions are locally integrable in planar area.
In particular the logarithmic singularity has bounded integral on each translated unit disk, and the target has finite positive log moment.
On the support of \(\phi_j\) the matrix inside the power in (5) is a positive contraction.
The partial sums of the negative scalar logarithm series increase to \(-\log(H_z^*H_z/C_j)\) in spectral calculus, with the appropriate infinite value at zero.
After trace they converge in local \(L^1\) on this disk by monotone convergence and the preceding integrability.
The constant terms drop out against \(\Delta\phi_j\).
Since \(\Delta U_\mu=2\pi\mu\) in distributions, (5) tends to \(\int\phi_j\,d\mu\), also after clipping.
Testing against these \(C^2\) compact functions follows by smooth approximation in that norm.
This argument needs no continuity of a determinant at any prescribed level.

For any sequence of size outcomes on the events in use, the vanishing of \(E_n^{\rm w}\) is now exactly weak convergence, by testing one summand at a time in one direction and bounding the residual geometric series in the other.
For polynomials the limiting probability is supported in the radius-\(R\) disk.
For completeness, outside \(\|P(s)\|\) its potential is harmonic since there
\[
           U_\mu(z)=\log|z|-\operatorname{Re}
                       \sum_{v\ge1}\frac{\tau_m(P(s)^v)}{v z^v}.
\]
Indeed along \(B(u)=I-uP(s)/z,\ 0\le u\le1\), differentiate
\(\tau_m\log(B^*B)/2\) to obtain \(\operatorname{Re}\tau_m(B^{-1}B')\).
The positive matrices along this path are uniformly bounded and bounded below, so expansion about a large positive scalar permits termwise differentiation under trace and cyclic permutation of each differentiated factor.
Integrate the norm-convergent inverse series from zero to one.

Under weak convergence the positive log moment therefore converges exactly when \(\int\log^+(|x|/R)\,d\nu_n(x)\to0\), since subtracting this integrand from \(\log^+|x|\) leaves a bounded continuous test agreeing with the latter on the limiting support.
This tail integral is the log of the geometric mean in (6).
The [centered kernel](Yin_C_F0393_v1.md#kernel) gives convergence of the centered potentials in every finite local norm under weak convergence.
Conversely local \(L^1\) convergence of either potential gives convergence of each \(\phi_j\) integral by the distributional Laplacian.
Thus \(E_n^{\rm u}\to0\) is equivalent to local \(L^1\) convergence of ordinary potentials and then implies all finite local powers.
For convergence in probability the same equivalences follow by the subsequence criterion, using integer disks and integer norm exponents.
All pathwise assertions use one event, with no restriction on the coupling.

<a id="mixture"></a>
## Preserving a test while reducing the support

Fix a size and one Borel statistic \(0\le T\le1\) of the entire array.
In particular it may be one of the errors or the indicator of an error exceeding a threshold, including the event convention on exceptional sizes.
We produce a random choice of finite experiments, with choices independent across positions, such that
\[
        \mathbb E_{\rm choice}\mathbb E_{\rm experiment} T
                                 =\mathbb E_{\rm original}T             \tag{7}
\]
and the \(L_j,D\) of the experiment have means the original \(L_j,D\).
The same is true for \(D_2\) when finite.
We match the listed observations and do not claim a finite representation of an arbitrary measure itself.

For each strict upper marginal in succession, keep the current laws at the other positions and integrate \(T\) over them as a Borel function of this raw entry \(x\).
Match the integral of that function and of
\[
                   1,\quad\operatorname{Re}x,\quad\operatorname{Im}x,
                         \quad|x|^2,\quad |x|^2\min(1,|x|^2/n)
\]
by a finite positive atomic measure.
All integrals are finite.
This uses the [finite integration argument](Yin_C_A0835_v1.md#exact-integrals-and-a-missing-kernel) of [BT06, Corollary 2 and Remark 2, author p. 3](../literature/pdf/BT06--author.pdf#page=3).
The expectation lies in the closed convex hull by separation.
A relative supporting hyperplane at the expectation forces the vector into it almost surely by integration of a nonnegative affine functional, reducing the affine dimension.
In the relative interior approximate the vertices of a surrounding simplex in the closure by finite convex combinations to retain the expectation in the simplex.
This gives an actual finite combination, with the constant coordinate ensuring total mass one.
After all replacements the expectation of \(T\) and every prescribed entry loss are unchanged.

Each resulting finite probability vector of weights is a finite mixture of probability vectors on the same points with at most four positive weights and the same mean and second moment.
Indeed if more than four weights are positive, the columns \((1,\operatorname{Re}x,\operatorname{Im}x,|x|^2)\) are linearly dependent on the positive support.
Move along a nonzero real dependence in both directions until a weight first vanishes and express the original vector as the convex combination of the two endpoints.
Iterate on the shorter supports.
Choose such a vector independently for every upper position.
Independently draw each diagonal entry under its original law and use it as its deterministic value in the experiment.
Averaging these product experiments gives the post-replacement product law and hence (7).

For each fixed \(\rho>0\), with choice probability at least \(1-C_{\rho,d} e^{-c_{\rho,d}n}\), every \(L_j\) and \(D\) differs from its original value by at most \(\rho\).
For a color the loss is the average of \(n(n-1)/2\) independent numbers in \([0,1]\) since **every** component retains second moment one.
The diagonal statistic is \(1/n\) times a sum of \(dn\) independent numbers in \([0,1]\).
The bounded variable exponential estimate applies directly.
For instance a centered summand \(X\) with \(|X|\le1\) has \(\mathbb E e^{vX}\le e^{2v^2}\) for \(|v|\le1\) by Taylor expansion, and using small fixed \(v\) of each sign gives the stated rates.
When \(D_2\) is bounded in expectation one can also impose twice a common positive upper bound on the chosen \(D_2\) at cost at most \(1/2\) in probability by Markov.

<a id="necessity"></a>
## The coefficient domain and its witnesses

If the converse fails, along a subsequence \(L_{j_*}\ge2e\) for some rational \(0<e<1/2\) while the expected bounded error tends to zero.
Use (7) for this error.
For fixed \(a\), choose the loss and diagonal tolerances small compared with \(e,1/a\) and use a sufficiently large size in the subsequence.
The choices meeting \(L_{j_*}\ge e\) and \(D\le1/a\) have probability tending to one.
The version with \(D_2\le B\) for a fixed sufficiently large integer has choice probability at least \(1/3\) together with the loss test for large sizes, and zero diagonals are unchanged.
By (7) there is a choice obeying also the error bound in (1).
This proves necessity of the finite witnesses, including from convergence in probability without path assumptions.

Conversely, assuming (1), choose levels \(a_l\ge2^l\) increasing with each \(a_l\) greater than the last selected size, and take a successful size for each.
The errors tend to zero almost surely on the selected sizes under every coupling by Markov and summability.
The loss stays at least \(e\) on these sizes.
On the other sizes take independent real symmetric signs of raw magnitude one in each strict upper and zero diagonals.
These obey both input conditions and the [fixed-law matrix polynomial theorem](Yin_C_F0394_v3.md#statement), using the [everywhere invertible triangular realization](Yin_C_F0394_v1.md#planar).
Hence on the other sizes there is almost-sure weak and ordinary potential convergence in every coupling.
One can extend a coupling of those sizes by fresh fixed-law inputs on the missing sizes to see the assertion.
This gives the required full-sequence counterexample in the appropriate input class, with at most four values per strict upper at every size.

For the bounded \(D_2\) assertion we include the relevant moment details since the counterexamples need not satisfy (L-off).
On the assumptions of that assertion each color has \(\mathbb E\operatorname{tr}_n W_j^2=O(1)\).
Almost surely the normalized sum of the **one-half power** of its singular values is bounded.
Indeed follow the [sample argument](Yin_C_F0393_v1.md#paths) in normalized units.
Entries of modulus at most one give an almost surely bounded normalized squared Hilbert–Schmidt norm by the bounded summands and Bernstein's inequality.
For the entries above one, let \(Y\) denote one independent upper or diagonal entry with multiplicity \(h_Y=2\) or one.
The sum
\[
                 n^{-1}\sum_Y h_Y |Y|^{1/2}\mathbf1_{\{|Y|>1\}}
\]
has bounded mean by the summed second moments.
The probability of any entry above \(n^{3/2}\) is \(O(n^{-2})\).
After dropping those entries the summands are at most \(2n^{-1/4}\) with total variance \(O(1/n)\), so Bernstein's inequality gives summable upper deviations by one.
As in the cited proof, concavity on the diagonal of the product with the adjoint, then subadditivity, bounds the normalized singular half-power sum of the large part by this entry sum.
Singular value addition combines the two bounds.
This reasoning needs only a bounded mean of the large part, without using a vanishing tail above one.

For \(k=\max(1,\deg P)\) the [rank grouping and log-majorization estimate](Yin_C_F0393_v1.md#proof) gives almost-sure bounded empirical \(1/(2k)\)-moments and uniformly bounded mean \(2/k\)-moments.
The former gives uniform integrability on paths of positive logs against the empirical measures, so weak convergence implies ordinary potential convergence there.
For every \(b\ge1\) the latter bounds the \(b\)-th moments of the positive log integrals, by Jensen and \((\log^+ t)^b\le C_{b,k}(1+t^{2/k})\).
The centered kernel is uniformly bounded in each disk norm.
Thus the constructed weak counterexamples with bounded \(D_2\) have convergence of ordinary potentials also in all finite positive moments of those norms.
The reverse implication from the ordinary to the weak error has already been proved.
This yields the identical classifications in these input classes.

<a id="uniform"></a>
## Exchanging slow decay for one fixed tolerance

For a fixed \(\delta>0\), if an arbitrary input product law has \(\Gamma\le\delta/2\), apply (7) to \(T=\mathbf1_{\{E_n>\epsilon\}}\) and impose the simultaneous tolerances \(\rho=\delta/(2(d+1))\).
The chosen laws have \(\Gamma\le\delta\) outside exponentially small probability.
Thus
\[
           \mathbb P_{\rm original}\{E_n>\epsilon\}
                \le b_n(\delta,\epsilon)+C_{\delta,d} e^{-c_{\delta,d}n}
                                                                         \tag{8}
\]
for the corresponding error.
Condition (3) implies summability on every input sequence with \(\Gamma\to0\), at every positive rational tolerance.
The first Borel–Cantelli lemma gives the asserted almost-sure convergence under every coupling.

If (3) fails there is one rational \(\epsilon>0\) for which each series with \(\delta=1/l\) diverges.
Choose disjoint consecutive intervals of sizes going to infinity on which the sums at the respective tolerances are at least four, starting sufficiently late at each stage that the experiment classes are nonempty.
Indeed independent real signs and zero diagonals give \(\Gamma=d/n\).
More explicitly choose the start of each interval after the preceding end and beyond \(dl\), fill any gaps with the sign model, and choose its end by divergence of the tail.
Use on the interval finite experiments attaining at least half the supremum whenever positive.
Then \(\Gamma\to0\) but \(\sum_n\mathbb P\{E_n>\epsilon\}=\infty\), and independent sizes give infinitely many failures almost surely.
This proves (3)'s equivalence.

For the weak error with exact rational evaluations, (4) follows by contradiction from the [array probability theorem](Yin_C_F0418_v6.md#statement).
If (4) failed one could choose increasing sizes and admissible finite experiments with \(\Gamma\to0\) there and uniformly positive bad probabilities.
Extend by the sign model elsewhere.
Convergence in probability on the size events gives convergence in probability of the errors there by the test characterization, a contradiction.
For the projective case use the Taylor probability in that theorem, which agrees with the projective root law whenever the numerator polynomial is nonzero.
Polynomials are covered in particular.

Finally, universal weak convergence on the exact events implies the weak assertion through all sufficiently large sizes for every deterministic positive sequence of normalized independent GUE input noises, by preservation of both array conditions and eventual exactness in the [noise comparison](Yin_C_F0510_v1.md#noise).
Conversely that universal noisy assertion gives the pathwise Taylor limit by the deterministic summably accurate sequence of the same comparison.
The Taylor root probability agrees with the original projective one whenever the latter is defined.
On exact sizes the finite Schur identity gives the eigenvalue probability in turn.
For an arbitrary coupling of the original inputs one may append independent Gaussian inputs, and the resulting almost-sure projective or exact statement involves only the original data on those events.
These implications prove the asserted equivalence without interchanging an uncountable set of almost-sure events.

## Current assessment

[Selected decision](#decision-experiments-reviewed)

## Assessment history

### Decision experiments-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T03:45 |
| status | open |
| reason | A finite list of marginal observations permits independent reductions to four points with exponentially concentrated losses. The resulting coefficient domains and uniform summability equivalence await independent checking. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Coefficient domains](#statement) | Weak and ordinary converses, diagonal alternatives and four-valued witnesses. |
| argument | [Error identification](#argument) | Target calculation at every fixed coefficient tuple, singular logarithms and potentials. |
| support | [Uniform condition](#summability) | Almost-sure sufficiency criterion, probability limit, events and noise equivalences. |
| support | [Finite errors](#errors) | First-order real conditions, normalization and compact tests. |
| support | [Mixtures](#mixture) | Matching one statistic, then independent support reduction with bounded losses. |
| support | [Witnesses](#necessity) | Deterministic subselection, all sizes, coupling and moment assertions. |
| support | [Uniformity](#uniform) | Fixed tolerance, exponential cost and converse by independent sizes. |
| support | [Input model](../tasks/Yin_T_F0013_v2.md#input-model) | Array independence, normalization and tail conditions. |
| support | [Task](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Polynomial necessity and unmodified qualitative sufficiency. |
| support | [Tree criterion](Yin_C_F0538_v1.md#statement) | Distinction between the two size quantifiers. |
| dependency | [Real formulas](../audits/literature/Cos00/readme.md#ordered-real-field) | Coste, Theorem 2.6 in the October 2002 text. |
| dependency | [Brown formula](../audits/literature/HS07/Yin_U002.md#hs07-u002) | HS07, Theorem 2.7 in the author edition. |
| dependency | [Schur identity](Yin_C_F0418_v6.md#generic) | Normalization with injective free denominator. |
| dependency | [Finite integration](Yin_C_A0835_v1.md#exact-integrals-and-a-missing-kernel) | Convexity proof for finitely many integrable functions under a probability. |
| dependency | [Centered kernel](Yin_C_F0393_v1.md#kernel) | Continuity, boundedness and scalar correction. |
| dependency | [Matrix fixed laws](Yin_C_F0394_v3.md#statement) | Filling all other sizes with real signs. |
| dependency | [Realization](Yin_C_F0394_v1.md#planar) | Everywhere invertible unit triangular denominator. |
| dependency | [Sample argument](Yin_C_F0393_v1.md#paths) | Bounded half-power on paths without assuming vanishing large-entry mass. |
| dependency | [Power comparison](Yin_C_F0393_v1.md#proof) | Deterministic rank grouping and log-majorization. |
| dependency | [Probability theorem](Yin_C_F0418_v6.md#statement) | Exact success events and Taylor roots. |
| dependency | [Noise comparison](Yin_C_F0510_v1.md#noise) | Deterministic noise sequence and original projective and exact events. |

### Decision experiments-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T03:52 |
| status | proved |
| reason | The independent review verifies the finite Brown tests, marginal replacements, concentration and the two changes of quantifiers. This proves an exact criterion for each converse and an equivalence for summability. It leaves universal summability itself undecided. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Coefficient domains](#statement) | Weak and ordinary converses, diagonal alternatives and four-valued witnesses. |
| argument | [Error identification](#argument) | Target calculation at every fixed coefficient tuple, singular logarithms and potentials. |
| support | [Uniform condition](#summability) | Almost-sure sufficiency criterion, probability limit, events and noise equivalences. |
| support | [Finite errors](#errors) | First-order real conditions, normalization and compact tests. |
| support | [Mixtures](#mixture) | Matching one statistic, then independent support reduction with bounded losses. |
| support | [Witnesses](#necessity) | Deterministic subselection, all sizes, coupling and moment assertions. |
| support | [Uniformity](#uniform) | Fixed tolerance, exponential cost and converse by independent sizes. |
| support | [Input model](../tasks/Yin_T_F0013_v2.md#input-model) | Array independence, normalization and tail conditions. |
| support | [Task](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Polynomial necessity and unmodified qualitative sufficiency. |
| support | [Tree criterion](Yin_C_F0538_v1.md#statement) | Distinction between the two size quantifiers. |
| dependency | [Real formulas](../audits/literature/Cos00/readme.md#ordered-real-field) | Coste, Theorem 2.6 in the October 2002 text. |
| dependency | [Brown formula](../audits/literature/HS07/Yin_U002.md#hs07-u002) | HS07, Theorem 2.7 in the author edition. |
| dependency | [Schur identity](Yin_C_F0418_v6.md#generic) | Normalization with injective free denominator. |
| dependency | [Finite integration](Yin_C_A0835_v1.md#exact-integrals-and-a-missing-kernel) | Convexity proof for finitely many integrable functions under a probability. |
| dependency | [Centered kernel](Yin_C_F0393_v1.md#kernel) | Continuity, boundedness and scalar correction. |
| dependency | [Matrix fixed laws](Yin_C_F0394_v3.md#statement) | Filling all other sizes with real signs. |
| dependency | [Realization](Yin_C_F0394_v1.md#planar) | Everywhere invertible unit triangular denominator. |
| dependency | [Sample argument](Yin_C_F0393_v1.md#paths) | Bounded half-power on paths without assuming vanishing large-entry mass. |
| dependency | [Power comparison](Yin_C_F0393_v1.md#proof) | Deterministic rank grouping and log-majorization. |
| dependency | [Probability theorem](Yin_C_F0418_v6.md#statement) | Exact success events and Taylor roots. |
| dependency | [Noise comparison](Yin_C_F0510_v1.md#noise) | Deterministic noise sequence and original projective and exact events. |
| review | [Independent review](../audits/reviews/Yin_R_F0546_v1.md#finding) | Independent review of the polynomial converses and uniform four-point criteria for Brown convergence. |
