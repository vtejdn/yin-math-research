---
author: Yin
---

# Independent review of recovery in both orders for real entry vectors

## Finding

At 2026-12-27T10:18 UTC I independently reviewed the complete [candidate of 2026-12-27T10:13](../../claims/Yin_C_F0730_v1.md#decision-interior-orders-candidate) for Yin.
I was the isolated reviewing agent and took no part in developing the argument.
I received the fixed candidate, its specified mathematical inputs and the review scope, and checked the necessary linked conventions before reaching this finding.
I used no development discussions, defenses or prior review conclusions.

**Verdict.** The proof establishes (1), the force bound for \(Z=0\), the operator and identity drive consequences under their stated hypotheses, and the separate full-square estimate (2).
I found no mathematical gap requiring repair or recheck in these assertions.
The common space in (1) is for fixed ordinary data, \(J,S,Z\) and fixed bounds.
In (2) the exceptional set may depend on the input, \(Z=0\), and the translations must come from the prescribed lists.
This is an estimate for the singular comparison problem in Axis B.
These estimates alone do not decide convergence of Brown measures or eventual well-posedness of finite evaluations.

### Whole vectors and the auxiliary inverse

Write \(w_{il}=(X_{j,il})_j\) and \(h=(\log n)^{3/2}\).
The marginal tails imply \(\sum_{i<l}\mathbb E\|w_{il}\|^2\mathbf1_{\{\|w_{il}\|>\epsilon\}}=o(n)\) for every fixed \(\epsilon>0\), by bounding the norm square by \(g\) times the largest component square.
For a fixed capped net vector let \(H_{il}\) have as columns its channel images at \(l\) in the order seen from \(i\).
The scaled fresh row has covariance at least
\[
 c\sum_l H_{il}H_{il}^*-o(1)I
\]
off \(o(n)\) rows, since the \(o(n)\) lost positions per remaining row each cost \(O(M^2/n)\) at the fixed cap \(M\).
The upper covariance bound follows from the trace bound on each pair and the unit norm bound on the net vector.
The scaled summands have norm at most \(CM\|w_{il}\|\).
A slowly decreasing cutoff and removal of another \(o(n)\) rows give uniform Lindeberg tails.
Deleting those rows costs \(o(n)\) rank after projection.
The complex covariance estimate suffices because the real covariance plus its rotation by multiplication by \({\rm i}\) gives the realification of the complex one.
The fixed-accuracy coupling and the exponential Gaussian lower tail estimate therefore retain a linear count of directions.

The auxiliary source margin uses the integrated plane inequality before numerical specialization.
At equality the planes with zero observation and zero source would have zero mean dimension.
The observation projection would then be injective on the covariance ranges, killing the incoming noises.
Canceling the observation of a vector with source coordinate one by a vector with source coordinate zero gives a nonzero original component with drift \(-u\).
The resulting planes in the observation kernel would have only their drift images, violating the integrated gain.
Thus the margin precedes the cap choice.
The Gaussian rows supply the missing source dimensions and a random vector in the large intersection with their kernel supplies the cap.
This avoids any need for separate injectivity of the two numerical noise stacks in that step.
The old projection and the net errors use scalar triangle estimates followed by bounded channel maps.
For each fixed choice of sites the new Gaussian columns remain independent of the old columns and of all the pairs.

For interpolation, freeze and resample all components at a position together.
The coefficient of a linear functional there has Euclidean norm at least the largest component modulus.
The two counts in the row argument thus give the scalar estimate at a positive threshold and at radius zero, even for coefficients of arbitrary magnitude.
With derivative exponent \(8h\), a scalar correction at most \(e^{-40h}\) lies within the weighted interpolation tolerance \(e^{-32h}\).
The separation on a positive fraction of rows gives an off-diagonal bound \(e^{-c'nh}\) against fixed exponential counts.
Only the list parameters and their conjugates cost a fixed multiple of the number of fresh columns.
The old variables occur without conjugation.
The pivot determinants have polynomial degree in a fixed number of common parameters, so clearing their denominators costs \(O_L(\log n)\) in logarithmic rank at fixed interpolation degree \(L\).
The rank gap can be fixed before \(L\), the fresh column fraction after \(L\), and the two positive count fractions last.
The rank assertion on the sample only supplies a witness after exposure, so this counting argument never conditions the fresh rectangle on the rank event.

### One receiving interval and the change of row

The polynomial minimum, its annihilator inequality and the finite choice of class patterns precede all relations among numerical entries.
Ordinary mass on each interval imposes both orders there.
For a normalized transfer, the combined substitution maps the amplification of \(\ker Y_a\) into that of \(\ker Z_a\) on each class.
Invertibility gives \(\operatorname{rank}Z_a\le\operatorname{rank}Y_a\).
If all \(u_c\) vanished, the transferred ranges would contradict positive gain or normalization.
Applying the gain with zero planes only on the observed classes with \(u_c\ne0\) forces equality at some corresponding ordinary class \(a=(I,p)\), since \(1-\gamma>L\gamma\) in the notation of the minimum.

Put \(c=(I,o)\) and \(K'=\ker Y_I\).
Equality makes the amplified kernel inclusion onto, so every block of the combined ordinary inverse times a noise of either sign preserves \(K'\).
For \(x\in K'\) solve the observed substitution with one noise image of \(x\) in one auxiliary coordinate.
Intertwining puts the ordinary projections of all solution components in \(K'\).
The transfer identities at \(I\) kill both signs of their noise terms and the right side under \(Z_c\).
Hence \(D_cY_c\) and \(\pi_cY_c\) vanish on each component.
Injectivity of \(D_c\) on \(\ker\pi_c\) and \(u_c\ne0\) force its observation to vanish.
The first rows of the spanning family kill \(K'\), and invariance extends this to all the mixed rows.
Consequently \(K'=0\) and \(Z_a\) is injective.

For each pattern the maximum least stretch of the ordinary \(Z_a\)'s over intervals with an observed label has positive minimum by compactness.
Splitting at the endpoints of the observed support puts such intervals inside the observation hull up to boundary cells.
A column outside this hull uses the required sign and satisfies \(B^\sigma_{a,j,J'}Y_{J'}=Z_a A^\sigma_{p,j}\).
The auxiliary inverse gives the transferred column after restriction by \(\pi_{a'}\), so a left inverse is needed only for the chosen \(Z_a\).
Taking all classwise matrix units on the input and output of the inverse covers every choice of receiving class with dimension cost \(O(\dim Z)\).
The excluded sites come from the auxiliary inverse before choosing the numerical tuple or the additional space.

In the padded dual, the full substitution maps the amplification of the identity line \(K\) onto that of \(DK\).
It induces a boundedly invertible substitution on the orthogonal quotient spaces.
Right multiplication on rows produces the positive input list from the observed identity.
Those rows annihilate \(K\), so their later actions pass through the quotient.
The quotient list norm gives a coisometry and the last noise in each positive word bounds the joint stack below on \(K^\perp\).
Both properties survive limits at fixed dimensions.
If \(K^\perp=0\), all the tested positive products vanish.

Evaluation on a positive terminal kills \(DK\) by the drift identity.
Thus the projected image suffices for the first observation on an end.
Expanding extra copies of the idempotent and switching a repeated color by the phase identity places an opposite sign with at least two letters left.
Both required terminal prefixes are then positive.
The changed rows have forces in bounded combinations of the same full list.
The first exceptional fraction can be chosen small enough to leave \(an/2\) observation sites on that end.
The second test accepts the first error space even when it depends on all entries.
For fixed sets the prescribed translations use only independent data and omitted-site records, so the union over sets also covers the eventual choice of the omission.
Both signs are recovered on the interior, with just the outward sign required on each end.

### The ends and the uniform space

For whole-vector truncation the covariance loss is positive semidefinite and has summed trace \(o(n)\), counting also the squared means by Jensen's inequality.
The cutoff can be chosen slowly enough that the expected count of removed pairs is \(o(n)\).
In the expectation of the normalized Gram matrix for the upper products only equal increasing paths contribute.
For length \(k>0\) the good paths alone give the lower bound
\[
 \frac{\binom{\lfloor an\rfloor}{k+1}-o(n^{k+1})}{n}
                    \left(\frac{c}{2n}\right)^k I .
\]
This follows by independence along each path and the tensor product of its edge covariances.
Distinct words on that path need not be orthogonal.
The connected walks for fourth moments and for the variance use unordered edges, each repeated edge contributing \(O(1/n)\).
The normalized fourth moments satisfy a fixed bound with probability tending to one, and the Gram entries concentrate.
The rank and norm decomposition returns to the original letters.
Changing an upper row has bounded rank cost by telescoping at the fixed degrees.
The exponential lower tail for the singular count survives a union over a polynomial net.
Passing from the net to all directions uses the common triangle norm bound \(n^3\), which fails with probability \(O(n^{-5})\).
The same reasoning applies to the reflected end.

At fixed \(a\), the larger threshold \(m_2\) pays for all old parameters and supports in the end test.
The final exceptional fraction can then be chosen below \(\theta_2/2\), followed by the smaller threshold \(m_1\) for the finite inverses and initial omissions.
A failure of every sufficiently small fixed deletion fraction in the deterministic margin argument would give a contradicting sequence with vanishing deletion fraction.
The additional translation parameters consume only a fixed multiple of this fraction of the rank gap.
In the end test a fixed positive multiple of \(m_1\) large sites is sufficient because the fresh column fraction can be decreased after the degree is fixed.
Combining disjoint violations up to the first crossing of \(m_1\) keeps the end translation spaces nested and leaves large coefficients at a positive multiple of \(m_1\) distinct sites on one end with Gaussian probability bounded below.
The squared output expectation is \(O(m_1 e^{-140h})\), contradicting the end test at \(e^{-60h}\).
Orders above \(m_1\) through \(m_2\) use that test directly.
The resulting omission uses only end records and the prescribed independent data.
No sparse force touches an end and masking the additional probes there leaves this choice unchanged.

The elimination retains each exterior term before continuing on the end.
The last off-diagonal block or the last preceding opposite sign permits a root with no unknown diagonal term.
A repeated color stops the branch by switching its last occurrence, so the scalar matrices \(U_w X_{j,A_L,E}\) and their reflected counterparts form a fixed list.
The conversion between substitutions preserves bounded expressions by the invertible ratio and its characteristic polynomial, using a common amplification if the orders differ.
On unrecovered end sites the remaining controlled terms lie in the prescribed end space, including the final triangle applied to a switched child.
Omitted exterior columns are free coefficient slots.

Let \(r\) be the number of unrecovered sites and \(l=\lceil r/(32D_*)\rceil\) when \(r>0\).
For a projected exterior map \(A\), the Gaussian test of \([A^\dagger,t\pi_{\ker A}]\) has expected squared output under \(A\) equal to \(\operatorname{rank}A=O(n)\).
If \(8l\) relevant blocks exceeded \(n^2 e^{70h}\) in Hilbert–Schmidt norm, the fourth moment gives probability at least \(9/32\) per block of reaching half that size.
The count is at most \(n\), so with probability at least a constant times \(l/n\) at least \(l\) blocks do so.
The order bound would force expected squared output at least a constant times \(l n^3\).
Taking \(t\) large detects every nonzero kernel block.
For \(r\ge32D_*\), the union of exceptions has size below \(8D_*l\le r/2\).
For smaller positive \(r\), order one directly bounds every required row and kills its kernel component.

These linear recovery rows are independent of numerical coefficients.
Over \(O(\log n)\) steps the recurring scalar expansion coefficients are a fixed list, with degree \(O(\log n)\) in their products.
The initial additional space enters linearly, so summing the coefficient images costs only a polynomial in \(1+\log n\) times \(C_a\dim Z\).
The per-step norm factor \(n^C e^{70h}\) gives the claimed exponent \(C(\log n)^{5/2}\).
The last-noise identities then give (1) and the interior force estimate for \(Z=0\).
Late deterministic stage starts absorb \(C_a\), preserve the prescribed sublinear lower schedule and make the failure sums finite under arbitrary coupling across sizes.

For the operator assertion the projection off the translations on the interior has at least \(k+1\) singular values one.
The sum of squared maximal minors of the corresponding orthonormal frame gives a supported restriction of least stretch at least \(\binom n{k+1}^{-1/2}\).
Each single input group on those sites meets the good subspace in a unit vector.
The force bound with \(Z=0\) applied to \(Hp\) therefore bounds the coefficient for \(H\), since \(p\) fixes each source column.
The second use takes empty support, hence the space is common independently of the minor and \(k\).
For identity drives the projection condition separates the supported force from translations, and the assumed polynomial left inverse on the remaining support is absorbed by the same exponent.

### Observing the source itself

In the limiting plane argument \(E^0\) denotes the part with source coordinate zero.
At equality the covariance range has dimension \(\dim E^0\) and on the source sites the projection of the plane onto the source scalar is onto.
At almost every observed point, including on the source set, cyclicity gives strict gain on a nonzero \(E^0\cap\ker b_*\).
The observation of \(E^0\) contributes its rank in the separate coordinate, so this intersection must vanish.
The observation projection is then injective on the entire covariance range.
By the pairwise noise inclusions and the positive masses of the two outer observed groups, both orders kill the original components of almost every source plane.
These components lie in \(K\).
Subtracting an element of \(E^0\) from a vector with source coordinate one cancels its observation, since \(b_*E^0\) already fills the projected range.
The remaining original component is zero because \(b_*\) is injective on \(K\).
This gives \((u,0)\) in the covariance range, impossible even when the unit vector \(u\) belongs to \(DK\).

Compactness therefore gives the required uniform rank margin.
A polynomial net of mesh \(o(n^{-3})\) transfers the singular count on the full square.
Deleting the fresh column sites and corresponding rows costs \(O(|U|)\) in that count, leaving the gap after the sublinear translation parameters.
The correction uses the actual direction in the fresh span.
The exact pivot formulas keep the numerical maps as common parameters and require no net approximation of unbounded inputs.
Rescaling a violation, also at zero residual, now gives the excluded interpolation witness.
Countable exhaustion of the positive fractions yields (2) with the stated dependence of its size threshold.

I checked the cited project arguments at the interfaces below and found no unresolved source use in the candidate.
I did not re-audit all earlier results underlying those arguments or undertake a priority search.
This finding covers the fixed proof and its applications above, with no Task completion assessment.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Interior recovery](../../claims/Yin_C_F0730_v1.md#statement) | All hypotheses, simultaneity, bounds, omissions, and both applications. |
| [Finding](#finding) | [Entry vectors](../../claims/Yin_C_F0730_v1.md#vectors) | Vector covariance, whole-pair exposure, and the two uses of independent rows. |
| [Finding](#finding) | [One interval](../../claims/Yin_C_F0730_v1.md#directional) | Specialization with both orders in one substitution and a single receiving inverse. |
| [Finding](#finding) | [Cyclic dual](../../claims/Yin_C_F0730_v1.md#interior) | Quotient maps, spanning, changes of row and common additional spaces. |
| [Finding](#finding) | [End intervals](../../claims/Yin_C_F0730_v1.md#ends) | Polynomial tests, two thresholds, elimination, inverse rows, dimension and schedules. |
| [Finding](#finding) | [Operator bound](../../claims/Yin_C_F0730_v1.md#operator) | Sparse coefficient tests, identity drives and reuse with empty support. |
| [Finding](#finding) | [Full square](../../claims/Yin_C_F0730_v1.md#full) | Observation on the source, unprojected rank gain and interpolation for (2). |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular evaluation context only. |
| [Finding](#finding) | [Ordered hypotheses](../../claims/Yin_C_F0726_v1.md#scope) | Coefficients, substitutions, initial omissions, probes and translations. |
| [Finding](#finding) | [Auxiliary inverse](../../claims/Yin_C_F0729_v1.md#inverse) | Observation and equation recovery before the numerical return. |
| [Finding](#finding) | [Independent row interpolation](../../claims/Yin_C_F0726_v1.md#interpolation) | Choice of direction, correction, precision and parameter count. |
| [Finding](#finding) | [Triangle tests](../../claims/Yin_C_F0717_v1.md#cap) | Scalar clipping, singular counts and within-interval bounds. |
| [Finding](#finding) | [Fresh columns](../../claims/Yin_C_F0717_v1.md#cross) | Covariance comparison, coupling and net errors. |
| [Finding](#finding) | [Vector rows](../../claims/Yin_C_F0710_v1.md#rectangular) | Exceptional rows, projected rank loss and uniform tails. |
| [Finding](#finding) | [Auxiliary rank margin](../../claims/Yin_C_F0729_v1.md#source) | Integrated plane gain, Gaussian rows and old projection. |
| [Finding](#finding) | [Scalar test](../../claims/Yin_C_F0710_v1.md#linear) | Arbitrary coefficient rows for whole independent vectors. |
| [Finding](#finding) | [Fresh estimates](../../claims/Yin_C_F0626_v1.md#fresh) | Directional derivatives and zero-radius tests after resampling groups. |
| [Finding](#finding) | [Two labels](../../claims/Yin_C_F0729_v1.md#inputs) | Compatibility with the extra scalar and the modified spanning condition. |
| [Finding](#finding) | [Polynomial minimum](../../claims/Yin_C_F0729_v1.md#minimum) | Generic variables, support splitting and the dual gain. |
| [Finding](#finding) | [Finite patterns](../../claims/Yin_C_F0729_v1.md#uniform) | Uniformity under varying observation distributions and the discrete restriction. |
| [Finding](#finding) | [Numerical transfer](../../claims/Yin_C_F0729_v1.md#transfer) | Rank equality and kernel argument up to the first injective ordinary output. |
| [Finding](#finding) | [Numerical return](../../claims/Yin_C_F0729_v1.md#return) | Matrix units and common spaces after the auxiliary inverse. |
| [Finding](#finding) | [Padded system](../../claims/Yin_C_F0726_v1.md#transfer) | Identity line, strict gain, equality planes and the augmented rank proof. |
| [Finding](#finding) | [Cyclic rows](../../claims/Yin_C_F0695_v1.md#orbit) | Inverse action on rows and persistence of the list bound. |
| [Finding](#finding) | [Two tests](../../claims/Yin_C_F0726_v1.md#most) | Interpolation on one side, phase changes and positive prefixes. |
| [Finding](#finding) | [Through lists](../../claims/Yin_C_F0695_v1.md#lists) | Uniform finite expressions and drift and last-noise identities. |
| [Finding](#finding) | [End elimination](../../claims/Yin_C_F0726_v1.md#ends) | Root choices, switched children and exterior coefficients. |
| [Finding](#finding) | [End tests](../../claims/Yin_C_F0726_v1.md#polynomial) | Moment argument and interpolation on the independent rectangle. |
| [Finding](#finding) | [Concentration](../../claims/Yin_C_F0697_v1.md#shift) | Bounded rank effect of changing one independent row group. |
| [Finding](#finding) | [Omission](../../claims/Yin_C_F0726_v1.md#omission) | Nested spaces and disjoint violations on the two ends. |
| [Finding](#finding) | [Common inverse](../../claims/Yin_C_F0700_v1.md#inverse) | Gaussian block test and detection of the kernel. |
| [Finding](#finding) | [Dimension](../../claims/Yin_C_F0693_v2.md#array) | Monomial count with repeated scalar parameters. |
| [Finding](#finding) | [Applications](../../claims/Yin_C_F0726_v1.md#uses) | Identity drives and sparse tests on interior sites. |
