---
author: Yin
---

# Exceptional input columns tested by averaging over physical directions

<a id="statement"></a>
## A seminorm on each column and an integrated singular count

For [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) consider the case where a small fixed fraction of input sites cannot be discarded from the possible changes.
For the direct term of a column, a single prescribed phase can then miss a direction of positive physical mass.
We use the entire [weighted difference law](Yin_C_F0772_v1.md#statement) of an entry.
A development agent for Yin obtained the integrated calculation and the Gaussian addition argument on 2026-12-27.

Use \(n\) receiving sites \(i\) and a polynomial number of input labels \(p\), allowing a fixed number of letters in the labels.
For each \(i,p\) let \(\pi_{ip}\) be a probability on the unit circle.
Use prescribed rows \(x_{ip}(q)^*\) of dimension \(d\) depending affinely on the complex unit \(q\), with \(d\) bounded.
The star denotes adjoint, so the **row** is affine in \(q\).
They can vanish at any specified sites.
All these data are numerical, independent of the records to be sampled.
Use a fixed small \(0<\alpha<1/(4d)\).
There are deterministic seminorms \(w_p\) given by positive semidefinite Gram matrices such that
\[
 \begin{split}
      \sum_i\pi_{ip}\{q:\exists u,\ |x_{ip}(q)^*u|>2w_p(u)\}
                                    &\le2d\alpha n ,\\
      \sum_i\int\min(1,|x_{ip}(q)^*u|^2/w_p(u)^2)\,d\pi_{ip}(q)
                                    &\ge\alpha n\qquad(w_p(u)>0).
 \end{split}                                                         \tag{1}
\]
In particular a weighted mass at most \(\alpha n/2\) of positions above threshold \(t\ge0\) implies \(w_p(u)\le\sqrt{2/\alpha}\,t\).

Take [the matrix test with a last diagonal list](Yin_C_F0782_v1.md#statement) with its numerical sizes \(v(c)\), raw matrices \(\widetilde A(c)\) and left witness \(J\).
Include its general-law version with the approximation hypotheses there.
The rows and direction laws above may be specified using the limiting numerical data.
For each \(p\) let \(\mathbb P_p\) be the product law of \(q=(q_i)_i\) with the marginals \(\pi_{ip}\).
Use
\[
          M_p(q;c,u)=
              \widetilde A(c)\operatorname{diag}q
                         +\operatorname{diag}_i(x_{ip}(q_i)^*u).
\]
Except with probability \(e^{-\beta n}\) on the sampled records, there is a single witness \(J\) satisfying the upper and distance bounds of that test and
\[
  \mathbb P_p\left\{q:\#\{k:s_k(JM_p(q;c,u))
             \ge\beta\max(v(c),w_p(u))\}\ge\beta n\right\}\ge\beta    \tag{2}
\]
simultaneously for all labels and coefficients with positive maximum, for a fixed \(\beta>0\) and sufficiently large \(n\).
One can retain alongside this estimate any prescribed polynomial number of the fixed diagonal-space tests of the same matrix assertion.
The successful direction lists in (2) may depend on the coefficients and the sample.
The [conditional test below](#rectangle) uses their measure, without selecting a list by conditioning the physical column.
We give also [the use after Gaussian addition](#gaussian) and [the cost of changing entries](#changes) under the eligibility rule in (1).

<a id="argument"></a>
## Constructing the numerical forms

Fix \(p\).
First approximate each \(\pi_{ip}\) weakly by equal-weight lists of \(m\) points with a common \(m\to\infty\), allowing repetitions.
One can partition the circle into increasingly small arcs, approximating the cell probabilities by multiples of \(1/m\) with the number of cells \(o(m)\).
Write \(x_{ir}\) for the corresponding columns for \(1\le r\le m\).
Apply [the left matrix restriction](Yin_C_F0763_v1.md#statement) at size \(nm\) to the diagonal matrices with entries \(x_{ir}^*u\), using identity as initial projection and parameter \(\alpha\).
With \(b_{ir}\) the lengths of the columns of the resulting contraction,
\[
   \sum_{i,r}(1-b_{ir}^2)\le d\alpha nm,\qquad
   b_{ir}^2 |x_{ir}^*u|^2\le
               w_{p,m}(u)^2:=\frac1{\alpha nm}
                        \sum_{i,r}b_{ir}^2|x_{ir}^*u|^2 .
\]
Indeed each column norm is bounded by the operator norm and the operator norm by the indicated normalized Hilbert–Schmidt quantity.
If any \(u\) violates the first bound of (1) at a draw in the sense \(|x_{ir}^*u|>2w_{p,m}(u)\), then \(b_{ir}^2<1/4\).
This gives an exceptional mass at most \(4d\alpha n/3\).
For \(w_{p,m}(u)>0\) the clipped ratio is at least \(b_{ir}^2 |x_{ir}^*u|^2/w_{p,m}(u)^2\).
Averaging proves the second estimate on the discrete list.

The Gram matrices are bounded at this fixed \(n\), since the profiles are bounded on the circle at each size.
Pass to a convergent subsequence.
The first exceptional mass bound passes by lower semicontinuity on the open set of pairs of a direction and a Gram matrix where a strict violation exists.
Indeed it is a union of open sets for fixed witnesses \(u\).
Use the product of the approximating direction measure with the point mass at its Gram matrix.
The second inequality passes by uniform convergence of the integrands on the circle at fixed \(u\) of positive limiting size and weak convergence of the measures.
This proves (1).
The threshold consequence follows by bounding that integral by \(\alpha n/2+n t^2/w_p(u)^2\) when the size is positive.
All limiting statements here use the numerical lists alone.

<a id="signal"></a>
## A common witness before integration in the directions

Start with finite records.
In (1) use the second bound for a fixed \(p,u\) with \(w_p(u)>0\).
The expected fraction of entries of \(L(q,u)=\operatorname{diag}_i(x_{ip}(q_i)^*u)\) of modulus at least \(\sqrt{\alpha/2}\,w_p(u)\) is at least \(\alpha/2\), by the unit cap.
Consequently
\[
           \mathbb P_p\{\ell_{\alpha/4}(L(q,u))
                          \ge\sqrt{\alpha/2}\,w_p(u)\}\ge\alpha/4 .
\]
This follows from the bound of one on the fraction, with the integer threshold understood as in the matrix test.

For each fixed direction list use (3) of that test with \(U=\operatorname{diag}q\), the linear space of \(L(q,u)\) over all \(u\), and \(\alpha/4\) there.
For finite records the choice of \(J\) in [the final contraction construction](Yin_C_F0782_v1.md#limit) is already made **before** specifying these diagonal spaces.
The estimate is uniform over \(c,u\) for the fixed list and has exponential failure with fixed constants independent of that list.
All the singular value and membership conditions for the universal coefficient test are measurable by [the real quantifier convention](Yin_C_F0583_v1.md#convention).
Integrate its failure probability over the directions.
By Markov's inequality, except with exponentially small failure on the records, the measure of unsuccessful lists is at most \(\alpha/8\), simultaneously for all the polynomially many \(p\)'s.
Intersect also with the other prescribed tests.
For \(w_p(u)>0\) the preceding lower bound leaves measure at least \(\alpha/8\) where the singular count holds at the required size, with a decrease of the constant.
For \(w_p(u)=0\) use the count at \(v(c)>0\) on the successful lists directly.
This proves (2) with one witness.

For [the general entry laws](Yin_C_F0782_v1.md#laws) use the same numerical \(x,\pi,w_p\) of the limiting problem on **every** finite approximation, together with the other prescribed spaces.
Apply the finite result before passing to the limsup of the good events.
At each outcome there take one converging subsequence of the successful \(J\)'s.
The coefficient matrices and numerical forms converge as stipulated in that result.
At fixed \(p,c,u\) with positive limiting size, a direction list successful infinitely often on this subsequence has the required count at the limit by continuity of singular values and the closed inequalities.
The limsup of these sets of directions has measure at least \(\beta\).
The same subsequence of matrices works for every fixed choice, proving the existential assertion on this measurable set.
No choice depending on the direction list is involved in the limit.
In particular the argument does not integrate a witness selected separately for each direction under a general entry law.

<a id="rectangle"></a>
## The conditional rectangle with the integrated test

Use the hypotheses and notation of [the conditional calculation for both orientations](Yin_C_F0780_v1.md#rectangle), including the density lower bound at each independent good position.
Here take \(\pi_{ip,j}\) for the actual weighted difference law at the good positions of the original entries.
Keep the same allowance for exceptional positions and the same conditional specification of the combined spaces of \(T_{pj}^{(1)},T_{pj}^{(2)}\) and their offsets.
One may replace the pointwise singular count at the deterministic phase in (5) there by the following premise on at least a fixed positive multiple of \(h\) tested columns \(p\).
For some letter \(j\) at each such column, with direction measure at least \(\beta>0\),
\[
             K_0(T_{pj}^{(1)}
                      +T_{pj}^{(2)}\operatorname{diag}_i q_i)        \tag{4}
\]
has at least \(\beta n\) singular values at least \(\beta\).
The product measure here uses the corresponding marginals \(\pi_{ip,j}\) over the receiving sites.
Use one \(K_0\) for all these tests at the witness with the original bounds in (80).
Other tested columns may use the former pointwise premise instead.
The conclusion for (80) still holds with any prescribed fixed exponential rate, choosing the other tolerances accordingly.

In fact in [the selection of the projected rows](Yin_C_F0770_v1.md#adaptive-rows) use the good singular value premise after the same transfer from \(K_0\) to \(H=(U U^*)^{-1/2}\).
The projection on each row uses the combined spaces for the two terms in (4), fixed independently of \(q\).
The clipped energy lower bound after projection off the common space of the selected rows holds for every successful direction list at the corresponding column.
Integrate before summing the expectations over columns.
The additional factor \(\beta\) preserves the positive expected proportion, with the same rank deletions taken sufficiently small.
In particular the excluded rows and bad triples still cost at most their numbers before the row inclusion factor.
Take a common row set and basis coordinate by averaging exactly as there, using the bounded number of coordinates in the joint space.
This yields (82) with the energy per incidence
\[
                   \int\min(1,|A+q B|^2)\,d\pi_{ip,j}(q)
\]
for the corresponding two coefficients of the output row.
The pointwise version uses \(\min(1,|A+q^0_{ip,j}B|^2)\) as before.

Under the conditional laws the contribution of the actual difference to [the independent sum estimate](Yin_C_F0419_v1.md#direction) at radius \(R>0\) is at least
\[
        \frac{c'}{n(R^2+4\gamma_n^2)}
                            \int\min(1,|A+q B|^2)\,d\pi_{ip,j}(q).
\]
Pay the lower density twice, restrict to the weighted cutoff, reduce the multiplier to \(\min(1,|A+q B|)\) and use the defining normalization.
The integrated premise is continuous in the two scalar coefficients and is used only for the small disk bound on selected rows at a witness.
The copied rows use the actual values and their reflections, so [the parameter count for passing rows](Yin_C_F0770_v1.md#adaptive-count) is unchanged.
In particular one can select a first witness with the relaxed clipped energy on the indicated rows and enlarged passing thresholds from the same countable dense sets.
The sparsification of restoration coefficients and the union over row choices apply as in the original test.
This proves the extension.

When (2) is used for (4), it is a preliminary assertion on the sampled records.
The conditional calculation does not condition on this assertion or on \(J\).
One uses only the existence in (4) after including all needed raw coefficients in the prescribed spaces.
The rank loss of restricting both sides of a map to a complementary square and projecting off the images of excluded rows is charged as in [the restoration estimate](Yin_C_F0770_v1.md#restore).

<a id="gaussian"></a>
## Adding violations before testing the final rectangle

Here is a deterministic sufficient condition for retaining the premise on adding violations as in [the short-range selection](Yin_C_F0764_v1.md#choice).
Assume a set of at least \(\beta_1 h\) and at most \(6h\) designated sites.
For each site choose one letter.
Form a common scalar combination of the compared columns using a standard complex Gaussian vector \(G\) with independent coordinates, before sampling the virtual directions.
The map (4) at that site is complex linear in \(G\), allowing also a constant term.
Suppose at each designated site there is a unit direction of the Gaussian coefficient space in which the linear part \(M(q)\) has at least \(\beta n\) singular values at least \(\beta\) on a set of direction measure at least \(\beta\).
The unit direction may vary with the site and is specified independently of \(G\).
The singular count at this site uses the **same** left operator and the same final restrictions as in the other summands.
There is no bound on the other summands.

For this site, write the resulting matrix as \(M_0(q)+g M(q)\), conditioning on all directions of \(G\) orthogonal to the specified one.
The scalar \(g\) is standard circular Gaussian.
For a good \(q\), if two values \(g,g'\) both give fewer than \(\beta n/3\) singular values at least \(\beta/4\), then \(|g-g'|\le1/2\).
Indeed subtract the two approximations of rank below \(\beta n/3\) at norm error at most \(\beta/4\).
The difference has rank below \(\beta n\) at error at most \(\beta/2\), forcing the assertion.
Two independent standard complex Gaussians have distance above \(1/2\) with fixed positive probability.
Thus a fixed positive probability of \(g\)'s gives the decreased count, uniformly in \(M_0(q)\).
After integration in \(q\), the direction measure of a successful count exceeds a fixed positive threshold with fixed positive probability in \(G\), by the upper bound of one on that measure.
Summing these probabilities over the designated sites and using their upper number shows that with fixed positive probability in the common \(G\), at least a fixed positive multiple of \(h\) sites meet (4) with decreased constants.
The proof also works on the sites with a pointwise test by using a point mass for that argument.
This observation requires no independence between the designated sites.

<a id="changes"></a>
## Retaining candidate directions on exceptional inputs

Use [the joint draw of both endpoints](Yin_C_F0783_v2.md#sampling) at an exceptional input \(p\) against a receiving pool disjoint from the exceptional inputs.
On each good position require
\[
                        |x_{ip}(q)^*u|\le2w_p(u)
                                  \quad\text{for every }u .          \tag{5}
\]
This test uses the actual candidate direction and is fixed before the choice of its bit.
By (1), at each input the sum of conditional rejection probabilities given selection is at most \(2d\alpha n\), besides the original bad positions and any further restrictions.
In particular the number of good positions at that input with rejection probability greater than \(1/2\) is at most \(4d\alpha n\).
For a bounded number of such tests on the same pair use the sum of these bounds, including tests on the reversed ratio with the conjugate laws.
The original \(o(n^2)\) bad positions cost at most an arbitrarily small fixed fraction per input off \(o(n)\) inputs.
This gives a fixed positive conditional probability of acceptance at all but the stated number of positions.
It need not give a vanishing fraction of rejected incidences at a fixed \(\alpha\).

If the surviving graph has maximum degree \(4b_n\) and changes \(d_{ip}\) have modulus at most \(2\gamma_n\), then for arbitrary coefficients \(u_p\)
\[
 \left(\sum_i\left|\sum_p d_{ip}x_{ip}(q_{ip})^*u_p\right|^2\right)^{1/2}
                  \le16 b_n\gamma_n
                             \left(\sum_p w_p(u_p)^2\right)^{1/2}.
\]
Indeed use the matrix of absolute changes with the row and column sums each at most \(8 b_n\gamma_n\), and (5).
This bound also adds in squared norms across several columns.
It is simultaneous over all surviving changes and uses no inverse of a possibly zero seminorm.
It concerns the change in the tested direct term alone.
Common terminal readings, availability of actual supports and a choice of omission independent of the remaining bits require their own proofs.

## Current assessment

[Selected decision](#decision-integrated-inputs-reviewed)

## Assessment history

### Decision integrated-inputs-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T16:45 |
| status | open |
| reason | The full direction law enters the signal bound and the change cost at exceptional inputs. Independence of the matrix witness from the auxiliary direction list and the conditional count await review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Direction seminorms and singular counts](#statement) | Column sizes and a single witness including the general-law version, the conditional rectangle, Gaussian addition and change costs. |
| argument | [Numerical sizes](#argument) | Equal-weight approximation of the direction laws and the integrated bound. |
| argument | [Order of integration](#signal) | A high-probability witness with a lower measure of acceptable direction lists. |
| argument | [Conditional estimate](#rectangle) | Clipped row energies integrated on the given marginals. |
| argument | [Gaussian combinations](#gaussian) | Survival of the singular signals under addition of other violations. |
| argument | [Changes](#changes) | Per-input eligibility costs and a simultaneous norm bound. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular sample setting. |
| dependency | [weighted difference law](Yin_C_F0772_v1.md#statement) | Weighted measures on actual physical differences. |
| dependency | [the matrix test with a last diagonal list](Yin_C_F0782_v1.md#statement) | Two singular signal estimates with the specified costs. |
| dependency | [the left matrix restriction](Yin_C_F0763_v1.md#statement) | Apply the left restriction at the larger number of sites. |
| dependency | [the final contraction construction](Yin_C_F0782_v1.md#limit) | Single witness before selecting a diagonal test space. |
| dependency | [the real quantifier convention](Yin_C_F0583_v1.md#convention) | Measurability of finite-rank coefficient conditions. |
| dependency | [the general entry laws](Yin_C_F0782_v1.md#laws) | Common approximations and limiting witness. |
| dependency | [the conditional calculation for both orientations](Yin_C_F0780_v1.md#rectangle) | The two orientations, conditional domination and scales. |
| dependency | [the selection of the projected rows](Yin_C_F0770_v1.md#adaptive-rows) | The row spaces and clipped energies before testing the fresh entries. |
| dependency | [the independent sum estimate](Yin_C_F0419_v1.md#direction) | Small disk bound for independent sums. |
| dependency | [the parameter count for passing rows](Yin_C_F0770_v1.md#adaptive-count) | Counting with fixed real dimension for the matrix of restoring columns. |
| dependency | [the restoration estimate](Yin_C_F0770_v1.md#restore) | Restriction at excluded indices and corresponding rank charges. |
| dependency | [the short-range selection](Yin_C_F0764_v1.md#choice) | Use of the same Gaussian multipliers on all designations. |
| dependency | [the joint draw of both endpoints](Yin_C_F0783_v2.md#sampling) | Law of a candidate given selection. |

### Decision integrated-inputs-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T16:52 |
| status | proved |
| reason | Independent review verifies both numerical bounds, the common witness before integration, the conditional rectangle, the Gaussian sum and the costs of allowed changes. I adopt these results with the stated order of sampling and the fixed loss for each input. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Direction seminorms and singular counts](#statement) | Column sizes and a single witness including the general-law version, the conditional rectangle, Gaussian addition and change costs. |
| argument | [Numerical sizes](#argument) | Equal-weight approximation of the direction laws and the integrated bound. |
| argument | [Order of integration](#signal) | A high-probability witness with a lower measure of acceptable direction lists. |
| argument | [Conditional estimate](#rectangle) | Clipped row energies integrated on the given marginals. |
| argument | [Gaussian combinations](#gaussian) | Survival of the singular signals under addition of other violations. |
| argument | [Changes](#changes) | Per-input eligibility costs and a simultaneous norm bound. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular sample setting. |
| dependency | [weighted difference law](Yin_C_F0772_v1.md#statement) | Weighted measures on actual physical differences. |
| dependency | [the matrix test with a last diagonal list](Yin_C_F0782_v1.md#statement) | Two singular signal estimates with the specified costs. |
| dependency | [the left matrix restriction](Yin_C_F0763_v1.md#statement) | Apply the left restriction at the larger number of sites. |
| dependency | [the final contraction construction](Yin_C_F0782_v1.md#limit) | Single witness before selecting a diagonal test space. |
| dependency | [the real quantifier convention](Yin_C_F0583_v1.md#convention) | Measurability of finite-rank coefficient conditions. |
| dependency | [the general entry laws](Yin_C_F0782_v1.md#laws) | Common approximations and limiting witness. |
| dependency | [the conditional calculation for both orientations](Yin_C_F0780_v1.md#rectangle) | The two orientations, conditional domination and scales. |
| dependency | [the selection of the projected rows](Yin_C_F0770_v1.md#adaptive-rows) | The row spaces and clipped energies before testing the fresh entries. |
| dependency | [the independent sum estimate](Yin_C_F0419_v1.md#direction) | Small disk bound for independent sums. |
| dependency | [the parameter count for passing rows](Yin_C_F0770_v1.md#adaptive-count) | Counting with fixed real dimension for the matrix of restoring columns. |
| dependency | [the restoration estimate](Yin_C_F0770_v1.md#restore) | Restriction at excluded indices and corresponding rank charges. |
| dependency | [the short-range selection](Yin_C_F0764_v1.md#choice) | Use of the same Gaussian multipliers on all designations. |
| dependency | [the joint draw of both endpoints](Yin_C_F0783_v2.md#sampling) | Law of a candidate given selection. |
| review | [Independent review](../audits/reviews/Yin_R_F0790_v1.md#finding) | Independent review of the test integrated over the actual angular laws at exceptional inputs. |
