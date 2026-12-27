---
author: Yin
---

# Changes in an oblique direction for dependent real and imaginary parts

<a id="statement"></a>
## A conditional variance test on the upper entries

For [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) use the fixed affine realization, orders \(m,q\), freely injective denominator and [finite and free inverse conventions](Yin_C_F0709_v1.md#statement).
At each size, possibly after a common deterministic diagonal unitary conjugation, write the letters in law as
\[
       W_j=\sum_{\varepsilon\in I_j}c_{j\varepsilon} X_{j\varepsilon},
          \qquad
       I_j\subseteq\{+1,-1\},\qquad
       c_{j\varepsilon}\in\mathbb R,\qquad
                      \sum_{\varepsilon\in I_j}c_{j\varepsilon}^2=1 .    \tag{1}
\]
The sets are fixed and nonempty and the coefficients are deterministic and may vary with size.
Use Hermitian components \(X_{j\varepsilon}\) each satisfying [the marginal array conditions](../tasks/Yin_T_F0013_v2.md#input-model) with centered strict upper entries of second absolute moment \(1/n\), (L-off) and (D-trunc).
Assume independence across the different \(j\), independence of upper vectors on distinct unordered pairs and independence of the strict upper data from the diagonal data.
For \(i<l\) write
\[
       (X_{j\varepsilon})_{il}=\chi_\varepsilon y_{il,\varepsilon}^j,
                  \qquad \chi_+=1,\quad \chi_-={\rm i},
                       \qquad y_{il}^j\in\mathbb R^{I_j}.
\]
Within one pair in one letter the two coordinates can be dependent.
On each component of negative sign require that its diagonal takes at most \(h\) real values off \(o(n)\) sites in probability, for some fixed \(h\).
This means that the minimum fraction of exceptions after choosing up to \(h\) values tends to zero in probability.
There is no such condition at positive sign.

For each \(j\) choose a deterministic real unit vector \(v=v_{j,n}\) in these component coordinates.
Put
\[
        \zeta_j=\sum_{\varepsilon\in I_j}
                           c_{j\varepsilon}\chi_\varepsilon v_\varepsilon .
\]
For a constant \(c>0\) suppose \(|\zeta_j|\ge c\) and for all but \(o(n^2)\) strict upper positions, writing \(y=y_{il}^j\),
\[
 \mathbb E yy^{\mathsf T}\succeq(c/n)I,\qquad
 \Pr\big\{\operatorname{Var}(v^{\mathsf T}y\mid
               (I-vv^{\mathsf T})y)\ge c/n\big\}\ge c .               \tag{2}
\]
Only one such direction per letter is required.
For a single component (2) is automatic.

Then, with \(R_n=D(W)-C(W)Q(W)^\dagger B(W)\) and \(R_\infty=D(s)-C(s)Q(s)^{-1}B(s)\), the empirical eigenvalue probabilities of \(R_n\) with masses \(1/(mn)\) and algebraic multiplicities converge weakly in probability to the Brown probability of \(R_\infty\) for the normalized output trace.
This holds under arbitrary coupling over the sizes and includes all sizes of singular \(Q(W)\).
The means converge weakly.
The logarithmic potentials centered by their respective unit disk means converge in probability in local \(L^p\) for each \(1\le p<\infty\), and every positive finite moment of each such centered disk norm error tends to zero.

We give a [finite-support consequence and an example](#example) with only three points at every position of the changing letter.
These include arbitrarily small nonzero coefficients in (1).

<a id="argument"></a>
<a id="record"></a>
## A record changing the whole vector at one pair

After fixing the diagonal data on the probability-one paths specified below, the actual letters \(W_j\) meet the independent array hypotheses.
Only the strict upper vectors need this joint independence across different unordered pairs before conditioning.
At an upper position their second absolute moments add with the squared coefficients since the two scalar components are perpendicular over the reals.
The two truncation conditions follow from the finite-sum bounds in [the reference argument](Yin_C_F0709_v1.md#reference), which use no independence.
The two-coordinate vector in complex channels has covariance bounded below as in (2) since the phases \(\chi_\varepsilon\) form a diagonal unitary.
The joint covariance for all components is block diagonal across \(j\).

We construct the analog of [the weighted two-candidate representation](Yin_C_F0441_v1.md#sampling).
Use a separate construction for each marked letter \(j\), on an extension with the other letters unchanged.
Write \(T=v^{\mathsf T}y,\ H=(I-vv^{\mathsf T})y\).
For a common cutoff \(u_n\downarrow0\) slowly, with \(u_n\ge n^{-1/4}\), take
\[
       n\mathbb E[T^2\mathbf1_{\{|T|>u_n\}}]\longrightarrow0
\]
uniformly off \(o(n^2)\) pairs, by the vector tail estimate from (L-off).
On each remaining pair a set of \(H\)'s of probability at least \(c/2\) has conditional variance at least \(c/n\) and conditional tail in the last display at most a common \(o(1)\), by Markov's inequality and (2).
Given any such \(H\) let \(T'\) be a conditionally independent copy and put
\[
      L=\mathbb E\big[(T-T')^2
             \mathbf1_{\{1/n\le |T-T'|\le2u_n\}}\mid H\big]\ge c/n
\]
for large \(n\).
Indeed the full conditional second moment of the difference is at least \(2c/n\).
The lower deletion costs at most \(n^{-2}\) and the upper one is at most eight times the conditional tail second moment by using the larger modulus.
The conditional mean need not vanish.

Use the conditional law of \((T,T')\) weighted by this truncated square divided by \(L\) and take a uniformly chosen endpoint for \(T^1\).
Its law \(\mu^1\) is bounded by \(4u_n^2\mu/L\) for the conditional law \(\mu\) of \(T\).
Thus for common \(b_n\to\infty,\ b_n\le\log n\), chosen so that \(b_n/n\le c/(4nu_n^2)\), we can take an independent candidate \(T^0\) of law \((\mu-(b_n/n)\mu^1)/(1-b_n/n)\) given \(H\).
Use \(T^1\) with probability \(b_n/n\) by an independent mark and \(T^0\) otherwise.
Reinsert the same \(H\) with either candidate, using \(y=H+Tv\).
On all unselected pairs and values of \(H\) take the original law.
All decisions use local records, which are independent on different unordered pairs.
The distribution on the actual vectors is exact.

Use as eligible those constructed pairs with \(|T^1-T^0|\ge 1/(3n)\) and both \(|T^0|,|T^1|\le n^2\).
A ball of radius \(1/(3n)\) has \(\mu^1\)-mass at most \(1/2\).
The upper cutoff loses \(o(1)\) conditionally, by the tail bound and the stated domination of the two laws.
Thus outside \(o(n^2)\) pairs each position has eligibility probability at least \(c/5\) for large \(n\).
For the change of the upper entry of \(W_j\) write
\[
            d=\zeta_j (T^1-T^0),\quad
            \bar d=\rho_j d,\qquad
            \rho_j=\bar\zeta_j/\zeta_j,\qquad
                 c/(3n)\le |d|\le 2n^2 .                              \tag{3}
\]
The ratio also holds for a removal.
By the same independent indicator estimates as for the two-candidate representation, every cut between disjoint sets of fixed positive proportions has at least \(c/10\) times the product of their sizes in eligible edges, off exponentially small probability.
Indeed the missing \(o(n^2)\) pairs are negligible on each such cut, and a fixed-fraction lower deviation costs \(e^{-\Omega(n^2)}\) before the union over at most \(4^n\) cuts.

<a id="reference"></a>
## Reference signs and the two factors for the chosen direction

Take an arbitrary subsequence.
The [selection of classes](Yin_C_F0701_v1.md#choice) may be used separately on each marginal letter with its prescribed sign.
Indeed the off-diagonal defect is identically zero, and the negative-sign assumption is exactly the required finite diagonal test because the diagonal defect is minus twice the diagonal.
Thus the exceptional sites, apart from classes of vanishing proportions, need only be the \(o(n)\) diagonal exceptions.
Use [conditional subsequences](Yin_C_F0701_v1.md#reduction) jointly by fixing the diagonal data, retaining their probability-one marginal conclusions for all components and passing to a further subsequence with convergent joint proportions.
Equivalently, on each negative diagonal choose the \(h\) most frequent values, breaking ties in increasing numerical order, and omit uncovered sites.
The proportion uncovered tends to zero almost surely by bounded differences on the independent diagonal entries of that component and the hypothesis in probability.
Every selected value on a class of positive lower proportion tends to zero by the truncated diagonal bound.
The upper vector laws are unchanged on these conditional paths.

Use the [reference construction (2)–(4)](Yin_C_F0709_v1.md#reference) on these components, numbering one coefficient of largest modulus first in each letter and passing to fixed sign choices.
It gives fixed coefficients \(A_j\), active channels, fixed reference signs \(\tau_j\), shifts \(t_{s,j\varepsilon}\) and combined noise coefficients
\[
 N_{j\varepsilon}=c_{j\varepsilon}
                  \operatorname{diag}(A_j,\varepsilon A_j^{\mathsf T}),
           \qquad
 N_j^{\rm ref}=\operatorname{diag}(A_j,\tau_j A_j^{\mathsf T}).
\]
Use the empty comparison there if there are no active channels.
The unbordered equation on the shifted components \(V_{j\varepsilon}\) and the original physical one differ in the transposed block by (4) there, now supported on the exceptional diagonal axes on that block.
The whole construction through the [common active spaces](Yin_C_F0709_v1.md#algebra) is deterministic on the channels.
There is just one change in the repeated marker.
Instead of \(N_{j1}\) in that notation put
\[
     P_j=\operatorname{diag}(A_j,\rho_j^{-1} A_j^{\mathsf T})
           =\sum_{\varepsilon\in I_j}
                \frac{\bar\chi_\varepsilon v_\varepsilon}{\bar\zeta_j}
                                  N_{j\varepsilon}.                 \tag{4}
\]
Indeed the two scalar sums on the right are \(1,\zeta_j/\bar\zeta_j\).
This is a bounded local expression even if a coefficient in (1) vanishes.
The flip of the whole enlarged alphabet still preserves the input and output path descriptions.
We will not require the flip of \(P_j\) to be proportional to \(P_j\).

Here are the details giving an invertible direction with both markers equal to \(P_j\) in each term.
In the [reference construction (5)](Yin_C_F0694_v1.md#words) use one designated \(j\) for each combined class of copies, for every channel coordinate in that class.
At zero shifts, keep the same three multipliers and change the two occurrences of \(N_j^{\rm ref}\) to \(P_j\).
The three multipliers preserve the two physical orientations and are supported on the indicated class of copies.
On the plus part each summand is unchanged.
On the minus part the whole summand is multiplied by \((\rho_j^{-1}/\tau_j)^2\).
This scalar is common to that class and has modulus one.
The sum is thus still invertible on the numerical active subspaces, uniformly on regular compacts and over the phase choices.
This argument can be made before the optional individual normalization and transported through it.

At a designated site class \(\lambda\) now use the same local reference words for the multipliers at the current shifts, with their selectors on both sides, and insert (4).
All changes from the zero-shift calculation at the same phases tend uniformly to zero as the shifts vanish.
The reverse map at zero from the reference construction also retains an invertible evaluation between the two selected spaces.
Correct that reverse by the inverse of its product with the new direction on the input corner.
In the active coordinates this product is invertible with uniformly bounded inverse.
Its characteristic polynomial therefore supplies a bounded expression for that inverse, using the corner identity.
The coefficients are rational in the same fixed field generators with degrees bounded independently of the size and denominators uniformly away from zero on each regular compact.
The phases are numerical and independent of the level.
This proves the two inverse identities needed in [the class factorization (5)–(7)](Yin_C_F0707_v1.md#directions).

Use the full input list through the selector as in the sum construction.
All listed maps still factor in the physical coordinates as
\[
           \widehat C_{st}=\sum L_{s\lambda}P_j K_{\lambda\lambda}
                                               P_j R_{\lambda t}.     \tag{5}
\]
Here the middle and exterior factors and the force maps belong to the same bounded spaces as in that proof.
In particular multiplying the whole map at class 1 by the local reverse and the transport maps before this factorization absorbs any additional input word in the final factor.
For the reversed endpoints, first take the flip of the **whole** direction and express it in the same fixed finite list on the enlarged space.
This is possible with bounded coefficients since the path flip uses only the signed \(N_{j\varepsilon}\), their substitution blocks and the bounded compositions.
Then apply (5) to that list.
No sample change with reciprocal phase has to be found.

The [center calculation and the volume comparison](Yin_C_F0709_v1.md#center) are unchanged with these lists.
They use the exact signs of the individual shifted components on the final real complement and the upper tail bound for each of those components separately.
The original retained copies and the completion are on \(W\).
All list expansions have uniform bounds by (4), the inverse construction and the finite word argument on the full alphabet.
Additional denominators from the corner inverse have bounded degrees and the common nonvanishing just verified.
This gives (6) of that calculation and its level bounds.

<a id="sample"></a>
## Prescribing a response for a change of the upper vector

Use the [original inverse calculation](Yin_C_F0709_v1.md#sample) with the following sampling and observation changes.
The full list \(V_{j\varepsilon}\) has independent unordered pairs with (1) of the [entry vector estimates](Yin_C_F0710_v1.md#statement), by (2) here.
On each component the exact signs hold off the diagonal.
Thus the [class-restricted exterior tests](Yin_C_F0710_v1.md#ordinary), the finite systems and the [positive observation and interpolation arguments](Yin_C_F0710_v1.md#observation) apply with whole entry vectors resampled.
Use the translations and actual transverse border in the original inverse calculation.
The error on the transposed block is covered by the excluded axes, including in the ordinary equations.
The unbordered nullity schedule uses the original independent letters \(W\) and this rank error.
The identity drives on the enlarged tuple use scalar multiples of the identity on the two orientations and the same polynomial least stretch.
The force and product memberships are those established after (5).

Keep both cuts within the designated class.
In the [four pools of sites](Yin_C_F0703_v2.md#sites) take consecutive parts in the original increasing order **within that class**, using availability as there.
The reserved interval can first be chosen by the prescribed balanced order, which preserves the within-class order.
Take each center pool before its leaf pool so every forward difference uses (3) and never its conjugate in that order.
The retained class has fixed positive proportion.
The cut bounds for the records provide a fixed positive multiple of \(n\) centers with at least a fixed positive multiple of \(n\) eligible neighbors in each cut.
Indeed failure at a small fixed fraction of centers contradicts the eligible lower bound on their cut to the available leaves.
Conditional binomial degrees then give the lower and upper bounds by fixed multiples of \(b_n\) on a fixed positive fraction of centers with probability tending to one.
The actual counts are tests on the sample before selecting a positive section.
For this exposure reveal full records on the omitted pairs, the other letters and the candidate data including \(H\) on the changing pairs, and resolve the discarded marks.
The axes of the diagonal exceptions and their corrections were fixed before this exposure.
The retained marks remain independent and have the common probability \(b_n/n\).

We spell out the change to the reverse test since (3) may change both components at one pair.
For a fixed choice of leaves the actual increment of the inverse system uses only \(d A_j\) and \(\bar d A_j\) in the two orders.
The corresponding two additional leaf rows are linear conditions on the full solutions with coefficients from those records and the fixed channel data.
The prescribed-assignment part of the entry vector interpolation applies before taking any reverse average.
In fact the [old equations and variable count](Yin_C_F0696_v1.md#count) only use boundedly supported identity drives and extra rows determined off the cross rectangle.
The drives can use \(\bar d\), since (3) gives the polynomial lower bound even on a single nonempty disjoint group.
The rank and interpolation argument uses independent vectors in the rectangle, untouched by the selected records.
To pass from this fixed test to the [reverse distribution](Yin_C_F0696_v1.md#reverse), the probability weight of each specified ordered pair at a row is at most \(C/(n b_n)\) times the indicator of the original present mark.
Both candidates and the single mark belong to the same vector record.
For the selected rows these present indicators belong to distinct unordered pairs, of expectations at most \(b_n/n\).
Dropping the remaining requirements, their total factor after summing choices is at most \((n^2 C b_n/(n b_n n))^k=C^k\) on \(k\) rows.
The conditional interpolation estimate has arbitrary fixed exponential rate before the set counts.
This proves the same reverse average and relative area version when a single mark changes both components.
It uses no conditional small probability on a fresh component given the other one.
The conditioning in (2) is used only to construct the candidate records.

<a id="phase"></a>
## The phases of the two ordered responses

Use the notation of [the resolvent calculation (5)–(7)](Yin_C_F0698_v1.md#observation), with initial slots as in the original inverse calculation.
Write \(A=A_j,\ \rho=\rho_j\) and \(K=K_{\lambda\lambda}\).
For primary increments \(d_l\) from a center \(h\) use the scalar drives \(\bar d_l\) with the grouped parameters \(y\).
At the alternative \(t'\) prescribe \(K^+,K^-\) on these drives for the forward and transposed physical inverses respectively.
As in that calculation the prescribed identity columns are the two block diagonal lists of physical solutions, with the original error (4) of the reference construction in the permitted translations.
Using the notation \(I_i,\pi_i\) for site insertion and extraction, the resulting two targets are
\[
           \alpha_0(y)G_{t'} I_i=\rho^{-1} A(K^-)^{\mathsf T},
                  \qquad
           \pi_i G_{t'}\beta_0(y)=K^+ A .
\]
Indeed the first primary row uses \(d_l=\rho^{-1}\bar d_l\) and the second primary column uses \(\bar d_l\).
The two additional matrix equations are zero as before.
At a secondary change at \(i\) use its forward weights \(d_{il}\) and \(\bar d_{il}=\rho d_{il}\).
The two terms left by the two orders of the resolvent identity, in units of \(d_{il}\), are
\[
 \rho^{-1} y_{\alpha,h}^{\mathsf T} A(K^-)^{\mathsf T} A x_{\alpha,l}
   +\rho\, y_{\alpha,l}^{\mathsf T} A K^+ A x_{\alpha,h}
                =\rho\, z_{\alpha,l}^{\mathsf T}\mathcal J
                                      P_j K P_j z_{\alpha,h} .
\]
Here \(z_{\alpha,l}=(x_{\alpha,l},y_{\alpha,l})^{\mathsf T}\) denotes the stacked physical columns for one occurrence, with exchange matrix \(\mathcal J\).
The second diagonal block of \(P_j K P_j\) contributes \(\rho^{-2}\).
Thus the same Boolean derivative estimate holds with (4) here as the repeated factor and scalar phase \(\rho\).

In the [disk and probe calculation](Yin_C_F0703_v2.md#disk) use these scalars after multiplication by the partial derivatives \(p_\alpha\) and summation over occurrences.
The primary selection uses the full rows and the exterior factors in (5).
On the leaves take
\[
       \Theta_{\alpha,h}=
         \rho\,\sigma_p^{-1}p_\alpha
                      (\mathcal J P_j K P_j z_{\alpha,h})^{\mathsf T}.
\]
All phases are fixed before the marks.
The relative estimates are unchanged since \(|\rho|=1\), and the ratio of the two changed weights on a row is still prescribed by the candidate records.
Both occurrences of \(P_j\) preserve orientation groups.
In the [coefficient calculation](Yin_C_F0703_v2.md#derivative) multiply each contraction by \(\rho^{-1}\) and sum over (5), using the separate factorization of the flipped direction for the other endpoint.
This gives the derivative bound on the same initial unit balls, since the finite list expansions have uniformly bounded coefficients.
The new scalar factors introduce no additional spectral degree or probe variables.
Use [the stack and both rank estimates on the actual letters](Yin_C_F0709_v1.md#limit).
The fixed individual algebras are unchanged and all the directions, including their flipped versions, have the required individual corner memberships by (4)–(5).
The application to \(W\) uses only its own array conditions.
The center and degree bounds proved above therefore give the same limit up to the scalar in local area.
The rest of that argument proves the weak and centered assertions by conditional subsequences and the centered kernel bound.

<a id="example"></a>
## A discrete consequence and a three-point test

Suppose in each letter the vectors \(y\) have a common law over the strict upper positions at each size, of finite support with all atom masses at least \(\kappa>0\).
The support and its masses may vary with size.
Under the other hypotheses of the statement it suffices to check only the first inequality in (2).
Indeed write \(L y=\sum_\varepsilon c_{j\varepsilon}\chi_\varepsilon y_\varepsilon\), a real linear map of norm at most one.
The variance of \(L y\) is \(1/n\) and its mean is zero, so some two atoms \(a,b\) have \(|L(a-b)|\ge1/\sqrt n\) by independent differencing.
Their distance is at most \(2\sqrt{2/(\kappa n)}\) by the second moment bound.
Take \(v=(a-b)/\|a-b\|\), so \(|\zeta_j|\ge\sqrt{\kappa/8}\).
Both atoms have the same perpendicular projection, an event of probability at least \(2\kappa\).
Their conditional probabilities on that event are each at least \(\kappa\), so the conditional variance in this direction is at least \(\kappa^2/n\) by the pair formula for variance.
This gives (2) with a possibly smaller constant.

For one letter take independent uniform indices \(k\in\{1,2,3\}\) over its strict upper positions and use the real vector
\[
           y=\frac1{\sqrt n}\left(\frac{u_k}{\sqrt{14/3}},
                                  \frac{w_k}{\sqrt{14}}\right),
            \qquad u=(1,2,-3),\quad w=(4,-5,1).
\]
The two coordinates are centered of variance \(1/n\).
The vectors \(u,w\) are linearly independent, giving the fixed lower covariance bound.
Use \(c_+=e^{-n^2}\), \(c_-=\sqrt{1-e^{-2n^2}}\) and zero diagonals, giving a letter \(W_1\).
Both real coordinates of the displayed pairs take three distinct values.
A second independent letter \(W_2\) can be the single negative component with fair strict upper entries \(\pm{\rm i}/\sqrt n\) and zero diagonal.
Take the [realization with repeated factors](Yin_C_F0709_v1.md#example) with \(Q=x_2\).
All hypotheses hold, and the denominator is singular at every odd size.

There can be no representation of \(W_1\) by the independent summands of the earlier theorem, even allowing common deterministic diagonal conjugations.
To prove this, suppose such a representation is possible along a subsequence.
By the [individual median necessity](Yin_C_F0701_v1.md#off), choose deterministic signs for those summands and an upper pair at each large size where the sum of the probabilities of failure of their respective off-diagonal median equalities tends to zero.
Indeed the summands are fixed in number and one can average off the union of the sublinear omitted sets.
At that pair, for each positive summand replace the imaginary part by the constant specified by its median equality, retaining the real part.
For each negative summand replace the real part by its corresponding constant.
The sum with the original real coefficients is unchanged except with probability \(o(1)\).
By independence across summands this modified sum has independent real and imaginary parts.
Consequently the law of the conjugated entry must be within \(o(1)\) in total variation of some product law on the two real coordinates.

Yet the three equiprobable values of the entry are noncollinear even after any phase rotation, because both coefficients are nonzero and the centered vectors in the example span the plane.
Each coordinate thus has at least two distinct values.
At least one coordinate pair missing from the support has mass at least \(1/9\) under the product of the actual marginals.
If the law were within \(\delta\) in total variation of any product, it would be within \(3\delta\) of the product of its actual marginals by contraction to the two coordinates and the triangle inequality.
Thus the distance to every product is at least \(1/27\), a contradiction.
This separates the two sets of hypotheses irrespective of the area of the triangle.

## Current assessment

[Selected decision](#decision-oblique-reviewed)

## Assessment history

### Decision oblique-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T07:22 |
| status | open |
| reason | The two occurrences use the same oblique phase, and the opposite endpoint uses a fresh expansion of the flipped direction. The comparison and the three-point example await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Conditional variance](#statement) | All probability conclusions, the discrete consequence and the three-point separation. |
| argument | [Proof](#argument) | Whole proof for a common direction in each letter and independent records across pairs. |
| support | [Phase](#reference) | Both marked occurrences use the same oblique direction and the reversed endpoint uses a new expansion. |
| support | [Changes](#sample) | Prescribed assignments and the two leaves when a mark changes two components at once. |
| support | [Resolvent](#phase) | The two scalar factors in the derivative. |
| support | [Three values](#example) | Finite support and impossibility of the independent summand representation. |
| support | [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Full-size evaluation including singular denominators. |
| dependency | [finite and free inverse conventions](Yin_C_F0709_v1.md#statement) | Realization, inverse and trace conventions. |
| support | [the marginal array conditions](../tasks/Yin_T_F0013_v2.md#input-model) | Individual entries, independence and truncation conditions. |
| dependency | [reference construction (2)–(4)](Yin_C_F0709_v1.md#reference) | The fixed physical tuple, combination drifts and original transpose error. |
| dependency | [the weighted two-candidate representation](Yin_C_F0441_v1.md#sampling) | Conditional two-candidate construction and cut estimates. |
| dependency | [selection of classes](Yin_C_F0701_v1.md#choice) | Individual diagonal labels. |
| dependency | [conditional subsequences](Yin_C_F0701_v1.md#reduction) | Combining the conditional paths and retaining large classes. |
| dependency | [common active spaces](Yin_C_F0709_v1.md#algebra) | Reference selectors and the enlarged coefficient list. |
| dependency | [reference construction (5)](Yin_C_F0694_v1.md#words) | The repeated marker on each combined class of copies. |
| dependency | [the class factorization (5)–(7)](Yin_C_F0707_v1.md#directions) | The inverse identities and the factorization using a local direction. |
| dependency | [center calculation and the volume comparison](Yin_C_F0709_v1.md#center) | Paired algebra comparison and level bounds. |
| dependency | [original inverse calculation](Yin_C_F0709_v1.md#sample) | Border, physical inverse and sampling conventions. |
| dependency | [entry vector estimates](Yin_C_F0710_v1.md#statement) | Covariance condition for whole unordered pairs. |
| dependency | [class-restricted exterior tests](Yin_C_F0710_v1.md#ordinary) | Restricted output and omitted columns. |
| dependency | [positive observation and interpolation arguments](Yin_C_F0710_v1.md#observation) | First inverse, operator recovery and interpolation at prescribed assignments. |
| dependency | [four pools of sites](Yin_C_F0703_v2.md#sites) | Counts on the designated class and the order of exposure. |
| dependency | [old equations and variable count](Yin_C_F0696_v1.md#count) | Costs of the prescribed supports and extra rows. |
| dependency | [reverse distribution](Yin_C_F0696_v1.md#reverse) | Averaging with one original mark per row. |
| dependency | [the resolvent calculation (5)–(7)](Yin_C_F0698_v1.md#observation) | Targets and both orders of the resolvent identity. |
| dependency | [disk and probe calculation](Yin_C_F0703_v2.md#disk) | Full rows, positive sections and transfer. |
| dependency | [coefficient calculation](Yin_C_F0703_v2.md#derivative) | Shared probe coefficients in both orientations. |
| dependency | [the stack and both rank estimates on the actual letters](Yin_C_F0709_v1.md#limit) | Stack, final common compression, rank estimates and convergence. |
| dependency | [realization with repeated factors](Yin_C_F0709_v1.md#example) | Test at every odd size. |
| dependency | [individual median necessity](Yin_C_F0701_v1.md#off) | Deterministic signs and the necessary concentration of entry defects. |

### Decision oblique-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T07:29 |
| status | proved |
| reason | The independent review verifies conditional resampling, both resolvent phases, the factorization of the flipped whole direction and the three-point separation. The proof explicitly uses independence of the full letters after fixing their diagonal data. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Conditional variance](#statement) | All probability conclusions, the discrete consequence and the three-point separation. |
| argument | [Proof](#argument) | Whole proof for a common direction in each letter and independent records across pairs. |
| support | [Phase](#reference) | Both marked occurrences use the same oblique direction and the reversed endpoint uses a new expansion. |
| support | [Changes](#sample) | Prescribed assignments and the two leaves when a mark changes two components at once. |
| support | [Resolvent](#phase) | The two scalar factors in the derivative. |
| support | [Three values](#example) | Finite support and impossibility of the independent summand representation. |
| support | [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Full-size evaluation including singular denominators. |
| dependency | [finite and free inverse conventions](Yin_C_F0709_v1.md#statement) | Realization, inverse and trace conventions. |
| support | [the marginal array conditions](../tasks/Yin_T_F0013_v2.md#input-model) | Individual entries, independence and truncation conditions. |
| dependency | [reference construction (2)–(4)](Yin_C_F0709_v1.md#reference) | The fixed physical tuple, combination drifts and original transpose error. |
| dependency | [the weighted two-candidate representation](Yin_C_F0441_v1.md#sampling) | Conditional two-candidate construction and cut estimates. |
| dependency | [selection of classes](Yin_C_F0701_v1.md#choice) | Individual diagonal labels. |
| dependency | [conditional subsequences](Yin_C_F0701_v1.md#reduction) | Combining the conditional paths and retaining large classes. |
| dependency | [common active spaces](Yin_C_F0709_v1.md#algebra) | Reference selectors and the enlarged coefficient list. |
| dependency | [reference construction (5)](Yin_C_F0694_v1.md#words) | The repeated marker on each combined class of copies. |
| dependency | [the class factorization (5)–(7)](Yin_C_F0707_v1.md#directions) | The inverse identities and the factorization using a local direction. |
| dependency | [center calculation and the volume comparison](Yin_C_F0709_v1.md#center) | Paired algebra comparison and level bounds. |
| dependency | [original inverse calculation](Yin_C_F0709_v1.md#sample) | Border, physical inverse and sampling conventions. |
| dependency | [entry vector estimates](Yin_C_F0710_v1.md#statement) | Covariance condition for whole unordered pairs. |
| dependency | [class-restricted exterior tests](Yin_C_F0710_v1.md#ordinary) | Restricted output and omitted columns. |
| dependency | [positive observation and interpolation arguments](Yin_C_F0710_v1.md#observation) | First inverse, operator recovery and interpolation at prescribed assignments. |
| dependency | [four pools of sites](Yin_C_F0703_v2.md#sites) | Counts on the designated class and the order of exposure. |
| dependency | [old equations and variable count](Yin_C_F0696_v1.md#count) | Costs of the prescribed supports and extra rows. |
| dependency | [reverse distribution](Yin_C_F0696_v1.md#reverse) | Averaging with one original mark per row. |
| dependency | [the resolvent calculation (5)–(7)](Yin_C_F0698_v1.md#observation) | Targets and both orders of the resolvent identity. |
| dependency | [disk and probe calculation](Yin_C_F0703_v2.md#disk) | Full rows, positive sections and transfer. |
| dependency | [coefficient calculation](Yin_C_F0703_v2.md#derivative) | Shared probe coefficients in both orientations. |
| dependency | [the stack and both rank estimates on the actual letters](Yin_C_F0709_v1.md#limit) | Stack, final common compression, rank estimates and convergence. |
| dependency | [realization with repeated factors](Yin_C_F0709_v1.md#example) | Test at every odd size. |
| dependency | [individual median necessity](Yin_C_F0701_v1.md#off) | Deterministic signs and the necessary concentration of entry defects. |
| review | [Independent review](../audits/reviews/Yin_R_F0715_v1.md#finding) | Independent review of the oblique phase argument, conditional changes of a whole record and the three-point example. |
