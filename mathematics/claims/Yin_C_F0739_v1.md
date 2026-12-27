---
author: Yin
---

# Almost sure Brown convergence from a bounded part of the fluctuations

<a id="statement"></a>
## Centered variance at a changing scale

For [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) use [the affine realization, physical weights and two possible signed components](Yin_C_F0737_v1.md#statement).
Keep the fixed strict flags without any noise restriction, all independence, centering and unit variance assumptions on the upper entries there, the normalized covariance lower bound at every pair, and arbitrary coupling across sizes.
Specifically after a possible common deterministic diagonal unitary change use independent physical letters with
\[
           W_{j,il}=\frac1{\sqrt n}\sum_{\epsilon\in I_j}
                   c_{j\epsilon}\theta_\epsilon \xi_{j\epsilon,il}
             \quad (i<l),\qquad \theta_+=1,\quad\theta_-={\rm i}.
\]
The real weights at each letter and size have sum of squares one and can vary without a lower bound on their nonzero moduli.
Require the marginal (L-off) conditions on the raw components.
Use zero diagonals, or the [one-component diagonal alternative](#diagonal) below.

We replace the size bound on the full real vector \(\xi\) by [a conditional fluctuation as in (1)](Yin_C_F0738_v1.md#statement).
Thus put
\[
  \ell=\log n,\quad v=\log\ell,\quad 0<s\le\ell,\quad a_n\ge0,\quad
                (v+a_n)\ell/s^2\longrightarrow0,\quad \eta=e^{-a_n}.
\]
The independent pair records need only realize the laws at each size.
With \(\mathcal D\) the offset record on a pair require
\[
    \xi=b+Z,\qquad b=\mathbb E(\xi\mid\mathcal D),\qquad
       \mathbb E ZZ^{\mathsf T}\succeq c\eta^2 I,\qquad
                         \|Z\|\le C\sqrt n\,e^{-s/2}.                 \tag{1}
\]
In particular the conditional covariance given the record may vanish.

Then with
\[
 R_n=D_{\rm out}(W)-C(W)Q(W)^\dagger B(W),\qquad
 R_\infty=D_{\rm out}(s_{\rm free})
       -C(s_{\rm free}) Q(s_{\rm free})^{-1}B(s_{\rm free}),
\]
where \(Q(s_{\rm free})\) is injective at the free standard semicirculars and the inverse is affiliated, the empirical eigenvalue probabilities of \(R_n\) converge weakly almost surely on the full sequence to the Brown probability of \(R_\infty\).
Use the stated realization on singular samples, masses \(1/(mn)\) with algebraic multiplicity for output order \(m\), and the normalized free channel trace.
The mean probabilities converge weakly.
Logarithmic potentials after subtracting their respective unit disk averages converge almost surely in all local \(L^p\), \(1\le p<\infty\), with convergence to zero of every positive finite moment of the centered norm errors on fixed disks.

<a id="diagonal"></a>
## One component per letter

If each letter uses just one component, absorb the sign of its weight into the raw entries.
In this case allow [the independent diagonal entries and (D-trunc)](Yin_C_F0725_v1.md#statement) with the following size assumptions.
For fixed \(C_0,C_1\ge1\), outside at most a fixed number of exceptional sites almost surely eventually, the imaginary-component diagonals are zero and the real-component diagonals satisfy
\[
       |W_{j,ii}|\le\exp(\ell^{C_1}),\qquad
        \#\{i: |W_{j,ii}|>\ell^{C_0}\}=o(ns/\ell) .                   \tag{2}
\]
The count is almost sure.
All diagonal entries are independent of the upper entries and can be exposed before the marks.
The diagonals on the exceptional sites can be arbitrary subject to the array hypotheses.

For example, bounded average second moments of the raw real-component diagonals imply the two bounds in (2) for sufficiently large \(C_0,C_1\).
Indeed the sum of the expected squared matrix-scale diagonal moduli is bounded.
The maximum bound follows by Markov and summation.
At threshold \(\ell^{C_0}\) the expected count is \(O(\ell^{-2C_0})\), so the probability of at least \(n/\ell\) such entries is summable for \(C_0>1\).
This gives the required count since \(s\to\infty\).

<a id="argument"></a>
<a id="inputs"></a>
## Scalar estimates on the actual samples

Extend the given coupling by conditional records at each size as in [the signed component comparison](Yin_C_F0728_v1.md#argument).
For (2) choose a deterministic \(\rho_n\) as in (2) of the conditional fluctuation estimate, with the number of large diagonals at most \(C\rho_n n\) almost surely eventually.
Indeed the maximum over letters of the count multiplied by \(\ell/(ns)\) tends to zero almost surely.
For each successive tolerance \(1/k\) delay the start of its stage until the probability of exceeding the tolerance anywhere in the remaining sequence is at most \(2^{-k}\).
Use \(s/(k\ell)\) on that stage, taking the maximum with \(\sqrt{(v+a_n)/\ell}\).
This works by summation, and in the zero-diagonal case one can take just the latter lower bound.

In the one-component case put all the boundedly many exceptional sites into the initial omissions, choosing them by the diagonal data.
For the full unbordered equations only, set their diagonals to zero and move their effects to arbitrary right sides supported there, as in [the treatment of exceptional diagonal sites](Yin_C_F0725_v1.md#restoration).
Thus each negative-sign letter is now exactly antisymmetric and the other letters are symmetric.
Keep the actual inverse and actual border unchanged.
Write \(P\) for the union of the primary support with these sites.
The two supports are disjoint by availability.
The additional entries of \(P\) affect its length bound by only a fixed number.
Use the remaining diagonals in the real site matrices, which in the one-component case have noise coefficients including the scalar phase and weight one.

Apply [the fixed-order substitutions](Yin_C_F0737_v1.md#bounds) with [the rank estimates after removing the clipping](Yin_C_F0738_v1.md#loss).
This gives nullity \(O(\rho_n n)\) for \(Q(W)\), the unbordered square and its transpose at the required levels, since \(n/\ell^2=O(\rho_n n)\) and the additional diagonal changes cost bounded rank.
Use deterministic Gaussian prefixes of total width \(O(\rho_n n)\).
The estimates are uniform on the regular compact neighborhoods.
All choices of components, signs and largest components are fixed along the corresponding size subsequences as before.

Fix the tolerances, lengths and packet data and then the large fixed constant \(A\) in
\[
                            h=\lceil A\ell/s\rceil .
\]
Use [the two-level selector products](Yin_C_F0737_v1.md#separate) and [the scalar test for all the listed images](Yin_C_F0737_v1.md#scalar).
Only their probabilistic input needs changing.
Use [recovery on the unmodified equations](Yin_C_F0738_v1.md#exterior) for the real site matrices just described.
The additional forces on the exceptional part of \(P\) can be arbitrary in this estimate.
When reading the supported coefficients of a single-level terminal action, subtract the Gaussian part and use only the original primary sites, where those additional forces vanish.
Thus the same polynomial least stretch suffices.
The arbitrary short-word terms in the scalar estimate use all of \(P\), still with length bounded independently of \(h\).
This gives the scalar hypotheses (1) of [the conditional row count](Yin_C_F0736_v1.md#statement) for the original entries, with a possibly increased fixed exponent on \(\ell\) in the error bound.
The site words include the real diagonals as required.
The lower bound \(h b_0\) on the dimension of the target images and the exceptional product area \(o(n^{-h})\) are unchanged, since they use the reference channel maps.
If there are no active types use the empty comparison in the fixed-order argument.

<a id="table"></a>
## Row sampling after exposing the offsets

We prove the same conditional prescription by giving the changes when (1) replaces a bound on the whole entry.
In the notation of [the choices for the row count](Yin_C_F0736_v1.md#choices) use \(L=\ell,\ d_n=e^s,\ a=1/20\).
The letter \(a\) here is a fixed sampling exponent, distinct from \(a_n\).
In choosing \(\lambda_0,\delta_1\) require
\[
                        B_*[\delta_1+(2+2g)\lambda_0]<\gamma/8          \tag{3}
\]
to allow the extra cost of the old offsets.
These fractions can still be taken before \(A\).
The incidence argument and [quantile and Gram normalization (3)](Yin_C_F0736_v1.md#columns) apply as written, using all the full equations and the enlarged \(P\).
Take the same cross columns \(J\), the remaining rows \(I\) and the set of failing centers \(S\).
No primary or assigned leaf edge used in the correction is in the fresh rectangle.

Use [the real decomposition (4)](Yin_C_F0736_v1.md#table) of the normalized columns, with the same \(r,R,U,A_l,C_l\), \(p\) the largest odd integer at most \(d_n^a\), and \(M=p^R\).
For fixed sets and discrete choices first expose the old data as there, and then expose \(\mathcal D\) on every pair of \(I\times J\).
The offsets \(b_{il}\) are now fixed.
Apply the reflection signs in both \(b_{il}\) and \(Z_{il}\) from the tested row.
Write
\[
                V_{il}=\mathbb E[Z_{il}Z_{il}^{\mathsf T}\mid\mathcal D].
\]
These positive semidefinite matrices, before this last exposure, are independent over the rectangle, with
\[
   \|V_{il}\|\le C'n/d_n,\qquad
                   c\eta^2 I\preceq\mathbb E V_{il}\preceq C'I
\]
by (1) and the bounded component second moments.

Uniformly over the lists satisfying the last three conditions of (4) there, outside at most \(\delta_1 n/2\) rows we can use
\[
 \begin{split}
       c'\eta^2 I_R
           &\preceq\sum_{l\in J} A_l V_{il} A_l^{\mathsf T}\preceq C'' I_R,\\
        d_n^{4a}\sum_{l\in J}\widetilde C_l V_{il}\widetilde C_l^{\mathsf T}
           &\preceq C'' I_{2r},                                      \tag{4}
 \end{split}
\]
where \(\widetilde C_l\) stacks the real and imaginary rows.
To see this take a fixed list and test either real quadratic form in a fixed unit vector.
Each summand lies between zero and \(C'''d_n^{-6a}\) by (4) of the real decomposition, since \(-1+1/2+4a=-6a\).
The expected total is bounded above and the first expected total is at least \(c\eta^2\).
For independent \(0\le X\le b_*\), the chord estimates
\[
 \mathbb E e^{X/b_*}\le\exp((e-1)\mathbb E X/b_*),\qquad
 \mathbb E e^{-X/b_*}\le\exp(-(1-e^{-1})\mathbb E X/b_*)
\]
give tail probabilities \(\exp(-c_1 d_n^{6a}\eta^2)\) for a sufficiently large upper bound or half the first lower bound.
Use nets of unit vectors at mesh \(c_2\eta^2\), first bounding the operator norms and then the least eigenvalue by the triangle inequality for quadratic forms.
Their logarithmic size is \(O(h(1+a_n))\).
Use the same \(n^{-4}\)-net within the admissible lists as in the row count, of logarithmic size \(O(hn\ell)\).
The scaled lists have Frobenius norm \(O(\sqrt h)\).
Thus the change in either matrix of (4) from a net point is at most \(C'(n/d_n)(1+\sqrt h)n^{-4}=o(\eta^2)\).
As \(a_n=o(s)\) and \(s/v\to\infty\), \(d_n^{6a}\eta^2\) dominates every power of \(\ell\).
Independence between rows and a union over the exceptional sets and the two nets prove the assertion with probability of failure at most \(\exp(-c_3 n\ell^2)\).
Conditions for the good rows can first be imposed on the list net with fixed slack in the constants.

Given these offsets use \(M\) independent copies per row of \(Z_{il}\) from the conditional distributions, now with centered sums \(z_i,e_i\) as in the row count.
For each fixed net point work only on its rows satisfying (4).
The coordinate variances in both scaled sums are bounded above by (4) and the summand norms are \(O(d_n^{-3a})\).
Thus the coordinate bounds (5) there still hold off failure probability \(\exp(-c_4\ell^2)\) per row for all copies.
In the cube probability (6) there the characteristic function bound is now \(\exp(-c_5\eta^2\|t\|^2)\) on the same frequency ball, by the two conditional copies and (4).
The integral of this majorant gives a bound \((C_6/(\eta p))^R\) on the probability of each cube instead.
Use the occupancy threshold
\[
                         \left\lceil(C_6/\eta)^R\ell^2\right\rceil      \tag{5}
\]
with \(C_6\ge1\).
The ratio to the upper bound on the mean occupancy is at least \(\ell^2\), so the same grid and binomial proof applies.
The number of copies and grid points have logarithms \(O_A(\ell)\).
The list net still extends to every list at cost \(O(n^{-3})\) in the scaled sums by the bound in (1).
Using the other \(\delta_1 n/2\) rows for failures of the sampling tests, the conditional failure probability after the net union is at most \(\exp(-c_7n\ell^2)\).
Here \(h=o(\ell)\) exactly as before.
Thus each admissible list has its own good set of rows after the whole experiment.
The good set need not be fixed before the choice of a word.

<a id="count"></a>
## Corrections on the original rows and their probability

Keep [the complex equations and differential count](Yin_C_F0736_v1.md#equations), also using the [offset term in the old rows](Yin_C_F0725_v1.md#count).
In detail the left side of (9) in the complex equations becomes
\[
           F_i-(\mathbb H_{I,I}x'_I)_i
             -\frac1{\sqrt n}\sum_{l\in J,j} b_{il,j}\theta_j\mathbb H_j x_l ,
                   \qquad i\in I .                                   \tag{6}
\]
Here \(j\) indexes the retained components.
The site matrix on \(I\) includes all the retained diagonal values used above.
The source parameters on the additional sites of \(P\) are free.
The \(x_l,\ l\in J\), in the offset term have their own \(D |J|\) variables, with \(D=B_* h\).
The right side is \(P_0 u_i+P_1 t_i\) as in those equations.
Before correction the left side lies in the column span \(B\) there and its normalized image is \(U z_i+e_i\) for the corresponding fresh copy, because the exposed offsets were subtracted.

Correct only the chosen failed pairs on \(S\) using (8) of the complex equations.
This leaves the new offset term unchanged.
The change in (6) lies in the span of the individual listed images since the retained diagonal contributions are multiples of positive noise images.
It has normalized size \(o(n^{-N})\) for every fixed \(N\).
Indeed the original strict triangles have norm at most \(n^2\) almost surely eventually and the retained diagonal moduli are at most \(\exp(\ell^{C_1})\).
The normalization on those images, the square dimensions, and these entry bounds together cost at most an exponential of a fixed power of \(\ell\), absorbed by the inverse of \(\exp(n/\ell^7)\) in the correction.
These are tests at the original witness, with no restriction of the conditional row distributions.
Thus the same approximation (10) holds on all rows, with the same separate kernel variables.
The rank in the \(x'_I\) variables is unchanged since these are the original old coefficients on \(I\).
The additional differential variations along the targets are still absorbed in the column span \(B\), keeping the \(x_l\)'s on \(J\) fixed.
Consequently (12) of the complex equations holds, with the same loss of at most the allowed nullity and the usual row and column deletions.
The all-row relaxed test for a single word again uses no other copies of its rows.

In [the polynomial evaluation (13)–(14)](Yin_C_F0736_v1.md#rank) replace the occupancy bound by (5).
This increases the logarithmic loss by \(O(nh a_n)\), since one pays at most \(R a_n\) more per good row up to an absolute constant.
The degree at most two of the old equations is unchanged because the exposed offsets and diagonals are fixed coefficients.
The only increase in the complex variable count is \(D|J|\) as specified above, with the new bounded support size used from the start.
In [the probability bound (15)](Yin_C_F0736_v1.md#probability) the coefficient of \(|J|\) in the bracket is thus \(2D+Rg\), allowed by (3), and the outside error is
\[
                         O(nh(v+a_n))=o(nhs).
\]
Choose \(A\) as in the original count, with the word length and tolerances fixed before it.
The bound at each good tuple after all assignment choices remains \(\exp(-c_8 n\ell)\), including the probability of the two failed table tests.
The term from integrating this bound on the product chart, multiplied by \(n^h\), is summable as there.
This proves the simultaneous prescription on the original samples with the same cost and relative area at the required radii.

<a id="limit"></a>
## Spectral comparison and a test directly on each entry law

For zero diagonals now use [the fixed disk and spectral comparison](Yin_C_F0737_v1.md#limit).
The ordinary preparation and the scalar and vector candidate experiments there require the marginal (L-off) conditions and the lower bound on the full covariance, both imposed here.
The normalized real components have their original entry laws.
The offset experiment is used for testing simultaneous prescriptions, and is not conditioned upon in taking the sections of the marks.
The prescribed changes and all regular level data for the comparison are those of the original physical realization.

For the one-component diagonal alternative, use [the comparison with exceptional diagonals](Yin_C_F0725_v1.md#limit) with this simultaneous prescription.
In that comparison the positive signs allow arbitrary real diagonal entries on the retained sites, and the negative signs are exact outside the bounded exceptional set.
The [ordinary diagonal preparation](Yin_C_F0715_v1.md#levels) under (D-trunc) includes the exceptional and nonregular sites in the omissions.
The additional deterministic Gaussian prefixes fit by the width bound \(O(\rho_n n)=o(n)\).
All actual rank and determinant tests in the comparison keep the original diagonal entries.
The comparison uses fixed primary widths, the same disk cost and the same two ordered alternatives, so the number of levels enters only in the verification of the prescription.
These applications give the asserted weak, mean and centered conclusions under the original coupling.

A sufficient test for (1) can be given without specifying a mixture.
On each pair take
\[
           E=\{\|\xi\|\le\sqrt n\,e^{-s/2}\},\qquad
                  \mu=\mathbb E(\xi\mid E)
\]
when \(\Pr(E)>0\).
If
\[
             \mathbb E[(\xi-\mu)(\xi-\mu)^{\mathsf T}\mathbf1_E]
                                              \succeq c\eta^2 I,       \tag{7}
\]
reveal the event and the entire vector only on its complement.
Then \(Z=(\xi-\mu)\mathbf1_E\) has norm at most twice the threshold and meets (1).
The part on \(E^c\) can be unbounded.
A fixed constant multiplier on the threshold is also allowed.

Alternatively take one independent centered raw background variable of second moment one on each upper entry, subject just to the marginal (L-off) and the original independence.
Take another independent standardized Bernoulli variable of parameter \(e^s/n\) there, and put
\[
             \xi=\sqrt{1-\eta^2}\,\xi_{\rm bg}+\eta \xi_{\rm Bern},
            \quad s=\ell^\alpha,\quad
          \eta=e^{-\ell^\beta},\quad
              1/2<\alpha<1,\quad 0<\beta<2\alpha-1 .                  \tag{8}
\]
Use any fixed signed axes with the one-component diagonal assumptions.
The variance is one.
The Bernoulli summand divided by \(\sqrt n\) is uniformly \(o(1)\), and a tail above a fixed positive matrix-scale threshold forces the background above half that threshold eventually.
The background second moment on this tail vanishes after averaging by (L-off), and the Bernoulli part has total raw second moment \(\eta^2\to0\).
Thus the sums satisfy (L-off).
Revealing the background gives (1) with \(a_n=\ell^\beta\), so the conclusion holds even with that decreasing share of variance in the independent Bernoulli part.
The variance share in (8) is \(\eta^2\).

## Current assessment

[Selected decision](#decision-conditional-comparison-reviewed)

## Assessment history

### Decision conditional-comparison-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T11:23 |
| status | open |
| reason | The proposed comparison verifies the quantitative hypotheses for the unbounded entries, keeps the offsets in the old variables and pays for the covariance loss in the conditional table. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Variance in bounded fluctuations](#statement) | Almost sure weak and centered convergence for full laws with the indicated component and record assumptions and the one-component diagonal alternative. |
| support | [Diagonal bounds](#diagonal) | Exceptional sites, arbitrary real values under the two size tests and a sufficient moment condition. |
| argument | [Preparing the scalar tests](#argument) | Gaussian width, support adjustments, the list of site words and the joint action. |
| support | [Conditional row samples](#table) | Real covariance bounds after conditioning, cube occupancy and costs in growing dimensions. |
| support | [Counting corrected rows](#count) | Old offset columns and evaluation rank bound. |
| support | [Spectral conclusion and examples](#limit) | Original sample, direct truncated covariance test and a Bernoulli fluctuation on an arbitrary signed background. |
| support | [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular sample convention. |
| dependency | [the affine realization, physical weights and two possible signed components](Yin_C_F0737_v1.md#statement) | Normalization, realization and weights with a changed raw fluctuation condition. |
| dependency | [a conditional fluctuation as in (1)](Yin_C_F0738_v1.md#statement) | Replacement for the full size condition, including both rates. |
| dependency | [the independent diagonal entries and (D-trunc)](Yin_C_F0725_v1.md#statement) | Independent diagonal entries in the signed case. |
| dependency | [the signed component comparison](Yin_C_F0728_v1.md#argument) | Lifting a coupling and using the comparison on the original variables. |
| dependency | [the treatment of exceptional diagonal sites](Yin_C_F0725_v1.md#restoration) | Moving the effects on bounded exceptional sets only in the full equations. |
| dependency | [the fixed-order substitutions](Yin_C_F0737_v1.md#bounds) | Real auxiliary matrices and fixed-order rank tests. |
| dependency | [the rank estimates after removing the clipping](Yin_C_F0738_v1.md#loss) | Clipping loss and return to the original nullities. |
| dependency | [the two-level selector products](Yin_C_F0737_v1.md#separate) | Two-variable minors and their products across the growing tuple. |
| dependency | [the scalar test for all the listed images](Yin_C_F0737_v1.md#scalar) | Terminal images on the support and short-word representation. |
| dependency | [recovery on the unmodified equations](Yin_C_F0738_v1.md#exterior) | Growing-dimensional observation bounds with the new records and diagonal size tests. |
| dependency | [the conditional row count](Yin_C_F0736_v1.md#statement) | Order of quantifiers for the relative area conclusion and retained scalar premises. |
| dependency | [the choices for the row count](Yin_C_F0736_v1.md#choices) | Widths, fixed constants and incidence counts. |
| dependency | [quantile and Gram normalization (3)](Yin_C_F0736_v1.md#columns) | Removing the arbitrary word terms before row sampling. |
| dependency | [the real decomposition (4)](Yin_C_F0736_v1.md#table) | Real coordinate decomposition, joint samples and net mesh. |
| dependency | [the complex equations and differential count](Yin_C_F0736_v1.md#equations) | Rank on all rows, then restriction to the good ones. |
| dependency | [offset term in the old rows](Yin_C_F0725_v1.md#count) | Offset columns in the old variables, including their parameter cost. |
| dependency | [the polynomial evaluation (13)–(14)](Yin_C_F0736_v1.md#rank) | Evaluation rank with larger cube occupancy. |
| dependency | [the probability bound (15)](Yin_C_F0736_v1.md#probability) | Cost per word after fixing the assignments and relative areas on shrinking disks. |
| dependency | [the fixed disk and spectral comparison](Yin_C_F0737_v1.md#limit) | Original physical comparison under the fixed widths. |
| dependency | [the comparison with exceptional diagonals](Yin_C_F0725_v1.md#limit) | One-component prescription and comparison under exceptional diagonals. |
| dependency | [ordinary diagonal preparation](Yin_C_F0715_v1.md#levels) | Ordinary sites and Gaussian lists with the diagonal omissions. |

### Decision conditional-comparison-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T11:33 |
| status | proved |
| reason | The independent review verifies the conditional covariance and occupancy losses, the additional offset variables and the scalar and diagonal transfers. The full component covariance retains a fixed lower bound. Only the covariance of the conditional fluctuation can decrease at the stated rate. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Variance in bounded fluctuations](#statement) | Almost sure weak and centered convergence for full laws with the indicated component and record assumptions and the one-component diagonal alternative. |
| support | [Diagonal bounds](#diagonal) | Exceptional sites, arbitrary real values under the two size tests and a sufficient moment condition. |
| argument | [Preparing the scalar tests](#argument) | Gaussian width, support adjustments, the list of site words and the joint action. |
| support | [Conditional row samples](#table) | Real covariance bounds after conditioning, cube occupancy and costs in growing dimensions. |
| support | [Counting corrected rows](#count) | Old offset columns and evaluation rank bound. |
| support | [Spectral conclusion and examples](#limit) | Original sample, direct truncated covariance test and a Bernoulli fluctuation on an arbitrary signed background. |
| support | [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular sample convention. |
| dependency | [the affine realization, physical weights and two possible signed components](Yin_C_F0737_v1.md#statement) | Normalization, realization and weights with a changed raw fluctuation condition. |
| dependency | [a conditional fluctuation as in (1)](Yin_C_F0738_v1.md#statement) | Replacement for the full size condition, including both rates. |
| dependency | [the independent diagonal entries and (D-trunc)](Yin_C_F0725_v1.md#statement) | Independent diagonal entries in the signed case. |
| dependency | [the signed component comparison](Yin_C_F0728_v1.md#argument) | Lifting a coupling and using the comparison on the original variables. |
| dependency | [the treatment of exceptional diagonal sites](Yin_C_F0725_v1.md#restoration) | Moving the effects on bounded exceptional sets only in the full equations. |
| dependency | [the fixed-order substitutions](Yin_C_F0737_v1.md#bounds) | Real auxiliary matrices and fixed-order rank tests. |
| dependency | [the rank estimates after removing the clipping](Yin_C_F0738_v1.md#loss) | Clipping loss and return to the original nullities. |
| dependency | [the two-level selector products](Yin_C_F0737_v1.md#separate) | Two-variable minors and their products across the growing tuple. |
| dependency | [the scalar test for all the listed images](Yin_C_F0737_v1.md#scalar) | Terminal images on the support and short-word representation. |
| dependency | [recovery on the unmodified equations](Yin_C_F0738_v1.md#exterior) | Growing-dimensional observation bounds with the new records and diagonal size tests. |
| dependency | [the conditional row count](Yin_C_F0736_v1.md#statement) | Order of quantifiers for the relative area conclusion and retained scalar premises. |
| dependency | [the choices for the row count](Yin_C_F0736_v1.md#choices) | Widths, fixed constants and incidence counts. |
| dependency | [quantile and Gram normalization (3)](Yin_C_F0736_v1.md#columns) | Removing the arbitrary word terms before row sampling. |
| dependency | [the real decomposition (4)](Yin_C_F0736_v1.md#table) | Real coordinate decomposition, joint samples and net mesh. |
| dependency | [the complex equations and differential count](Yin_C_F0736_v1.md#equations) | Rank on all rows, then restriction to the good ones. |
| dependency | [offset term in the old rows](Yin_C_F0725_v1.md#count) | Offset columns in the old variables, including their parameter cost. |
| dependency | [the polynomial evaluation (13)–(14)](Yin_C_F0736_v1.md#rank) | Evaluation rank with larger cube occupancy. |
| dependency | [the probability bound (15)](Yin_C_F0736_v1.md#probability) | Cost per word after fixing the assignments and relative areas on shrinking disks. |
| dependency | [the fixed disk and spectral comparison](Yin_C_F0737_v1.md#limit) | Original physical comparison under the fixed widths. |
| dependency | [the comparison with exceptional diagonals](Yin_C_F0725_v1.md#limit) | One-component prescription and comparison under exceptional diagonals. |
| dependency | [ordinary diagonal preparation](Yin_C_F0715_v1.md#levels) | Ordinary sites and Gaussian lists with the diagonal omissions. |
| review | [Independent review](../audits/reviews/Yin_R_F0743_v1.md#finding) | Independent review of the singular sample comparison under conditional fluctuation bounds with unbounded offsets. |
