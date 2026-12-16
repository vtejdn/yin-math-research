---
author: Yin
---

# Almost-sure rational Brown convergence from sparse components of the entry laws

<a id="statement"></a>
## One active color per noisy diagonal block

Take the [independent Hermitian arrays and any fixed affine realization](Yin_C_F0418_v6.md#statement), with (L-off), (D-trunc) and arbitrary coupling across sizes.
Write \(n\) for site count, \(m\) for output size,
\[
                R=D-CQ^{-1}B,\qquad
                L_z=\begin{pmatrix}D-zI_m&C\\ B&Q\end{pmatrix},
                  \qquad \mu=\mu^{\rm Br}_{R(s)}.
\]
An absent denominator has determinant one.
Require \(Q(s)\) injective in the free semicircular model, using its affiliated inverse.
Use any one [strict algebraic block decomposition](Yin_C_F0418_v6.md#generic) of the numerator pencil \(L_z\).
In every noisy diagonal block of order \(q\) in channels, require the [single-entry direction tests (1)–(3)](Yin_C_F0515_v1.md#statement) in one active color with
\[
                               a_n=o(n).                               \tag{1}
\]
This permits a different color for each block and size.
The single-entry test is only through degree \(2q\), on a component of weight \(p_n\) on at least \(c n^2\) positions, where \(np_n/(\log n)^2\to\infty\).
There is no extra test on the denominator.
If every color satisfies the tests for every fixed degree, this applies to every fixed realization separately.

Almost surely, on all sizes with \(P_n(z)=\det L_z(W)\ne0\) as a polynomial, its root probability in degree \(mn\), counting missing roots at infinity, converges weakly on the sphere to \(\mu\).
In particular, on all exact sizes \(\det Q(W)\ne0\), the empirical eigenvalue law of \(R(W)\) converges weakly on the plane to \(\mu\).
There is no assumption on the probability of these events.
If the denominator is invertible with probability tending to one, assigning any probability on failures gives weak convergence in probability and weak convergence of the means.
Eventual almost-sure success gives the almost-sure limit for such assignments.

There are also two conclusions through all sufficiently large sizes.

* For **any** deterministic \(t_n>0\), use \(W(t_n)=(W+t_n G)/\sqrt{1+t_n^2}\), with an independent normalized GUE tuple \(G\) at each size.
  Almost surely these evaluations are eventually exact and their empirical laws converge weakly to \(\mu\) on the plane.
* The [first nonzero Taylor form](Yin_C_F0418_v5.md#projective) of the homogeneous numerator determinant under \(W(t)\) at \(t=0\) gives a root probability converging almost surely on the sphere to \(\mu\).
  The limit holds also for its conditional mean given the size-\(n\) input.
  The mass at infinity tends to zero, and moving that mass to zero gives planar weak limits.
  On the original nonzero polynomial event the Taylor probability is the original projective one almost surely.

The joint data still allow arbitrary coupling across sizes.
All the almost-sure conclusions include convergence of the centered potentials
\[
       V_\nu(z)=\int_{\mathbb C}
                           (\log|z-y|-\log^+|y|)\,d\nu(y)
\]
in every finite \(L^v_{\rm loc}\), \(1\le v<\infty\).
On each disk all positive finite moments of the norm error tend to zero.
For a conclusion on selected sizes only, set the norm error to zero off the indicated event.
For ordinary potentials with finite positive log moment, convergence in each of those modes is equivalent to convergence in that mode of the scalar \(\int_{\mathbb C}\log^+|y|\,d\nu(y)\).
Use the same event convention and integrate only the finite part.

This proves almost-sure convergence for the indicated arrays in all [denominator tiers](../tasks/Yin_T_F0012_v4.md#axis-b-operators) on exact sizes.
The [examples of permitted components](Yin_C_F0515_v1.md#examples) include two separated line directions mixed at each eligible position, even with sufficiently fine discrete parameters, or a single parabola.
The result leaves open the general almost-sure question under the two array conditions alone.

<a id="polynomials"></a>
## Matrix polynomials and an input example

For any fixed matrix polynomial use an [affine word-chain realization](Yin_C_F0394_v1.md#planar).
Under the direction hypothesis on its noisy numerator blocks the unperturbed limit is almost sure through **all** sizes, with weak convergence of the mean measures.
If additionally the raw diagonal second moments have bounded average in each color, for degree \(k\ge1\) one obtains ordinary potential convergence in all the stated norms, almost surely and in all positive finite moments of each disk norm error.
On one event the empirical integrals converge for every continuous real test of growth \(O(1+|z|^r)\) with \(0<kr<1\).
Mean absolute convergence holds for every such test with \(0<kr\le2\).
Constant polynomials have the same probability at every size.

For example start with **any** arrays satisfying just the two original array conditions.
Independently at each strict upper in each color, with probability \(p_n\) as above, replace the entry by an independent centered circular Gaussian of second absolute moment \(1/n\), retaining Hermitian reflection.
There is no diagonal change.
This gives all the preceding conclusions for the new inputs, with the extra diagonal hypothesis still required for the indicated polynomial stronger modes.
When \(p_n\to0\) only a vanishing fraction of the entries are replaced almost surely.
This example concerns the law with replacements.

<a id="proof"></a>
## Removing the residual functions

We use the [block identities](Yin_C_F0510_v1.md#comparison), valid under the two original array conditions.
The free measure has finite positive log moment.
On every size in the nonzero polynomial event each diagonal block is invertible over the field.
In each noisy block apply [the strict determinant comparison (3)](Yin_C_F0516_v1.md#statement), with a common sheet throughout.
Every block without noise contributes exactly its free value after normalizing by \(n\), and the basis factors agree in the two identities.
Consequently on these sizes
\[
       \frac1n\log|P_n(z)|-m U_\mu(z)=c_n+o(1)
\]
with real numbers \(c_n\), absorbing the fixed weighted free denominator log.
Here \(U\) is the ordinary potential and the errors tend to zero in every stated local norm almost surely.
Factoring the finite polynomial and subtracting the log modulus of its actual leading coefficient divided by \(n\) leaves \(mU_{\nu_n}\), with \(\nu_n\) the indicated projective probability.
This is valid even for a nonzero constant polynomial.

Thus \(V_{\nu_n}-V_\mu\) differs from a real scalar by a term tending to zero in these norms.
Its distributional Laplacian gives \(2\pi(\nu_n|_{\mathbb C}-\mu)\), so the finite parts converge vaguely to the probability \(\mu\).
By [the centered kernel and cutoff argument](Yin_C_F0510_v1.md#centering) this proves weak convergence on the sphere, and on the plane for planar measures.
The exact assertion follows from the finite Schur identity.
Finite initial terms and null events can be assigned arbitrarily where needed.
For arbitrary extensions on failures of exactness with vanishing probability, convergence on the exact events gives convergence in probability for a bounded weak metric and convergence of the expectations of bounded continuous tests.

<a id="perturbations"></a>
## Preserving the direction condition

For \(0<t_n\le1\), on a distinguished component condition also on the added Gaussian in the entry.
Composing a test polynomial with the resulting translation and positive real scaling preserves its degree.
The directional derivative on the new coordinates costs at most a factor \(\sqrt2\), and the unit \(\gamma\) is unchanged.
Thus the same weight and \(a_n+\log 2\) work, with the other constants unchanged.
For \(t_n>1\) condition instead on the original input and use the Gaussian component, of real coordinate standard deviation at least \(1/(2\sqrt n)\).
The two-coordinate test gives \(a_n=O_q(1+\log n)\) with weight one.
One can decrease the weight by thinning and take common smaller positive constants in the probability tests.
This verifies (1) along every sequence.
The [input noise argument](Yin_C_F0418_v6.md#limits) gives the original array conditions and eventual almost-sure exactness.
This proves the first assertion through all large sizes.

For the Taylor form use [the summable approximation](Yin_C_F0510_v1.md#noise) with a deterministic sufficiently small positive sequence.
It applies under the original input conditions and gives the second almost-sure assertion, including agreement on the original nonzero polynomial event.
To obtain the conditional mean, on the given coupling of the inputs realize fresh independent Gaussian tuples also independent of the full sequence of inputs.
The almost-sure limit applies on that extension.
For almost every sequence of inputs, integrate in the Gaussian variables by bounded convergence for each continuous spherical test, using a countable uniformly dense family.
These averages are versions of the conditional means given the individual inputs, with the same one-size laws as for any allowed coupling.
The vanishing mass at infinity and planar assertion follow by continuous cutoffs.

<a id="modes"></a>
## Norms and examples

The centered kernel is bounded and continuous from the sphere into each of the indicated disk spaces, taking value zero at infinity.
Weak convergence thus gives norm convergence there with a uniform bound on the errors for each disk and exponent.
Use bounded convergence for every finite positive moment, and integer radii and exponents for simultaneity, by restriction and Hölder's inequality.
Adding the scalar log moment gives the ordinary equivalence in both directions by the triangle inequality and the norm of a constant function, also for moments below one by subadditivity of those powers.
The word-chain realization for matrix polynomials is exact at every input.
In the faithful normalized matrix amplification the free polynomial is bounded, so its Brown probability has compact support by [MS17, Chapter 11, Theorem 5 and Definition 6, p. 268](../audits/literature/MS17/Yin_U001.md#ms17-u001).
Apply the [polynomial power and potential estimates](Yin_C_F0393_v1.md#statement) under the additional second moment hypothesis to obtain the claimed modes.

Finally, independent replacements preserve independence within a size, the prescribed first two strict-upper moments and (D-trunc).
Their Lindeberg sum is bounded by the sum of the original one and the Gaussian one, which tends to zero by integrability of the squared raw Gaussian.
On replacements the two-coordinate test applies with \(a_n=O_q(1+\log n)\).
The replaced fraction concentrates around \(p_n\) almost surely by the variance \(O(n^{-2})\), Chebyshev and summability for each fixed tolerance.

## Current assessment

[Selected decision](#decision-sparse-reviewed)

## Assessment history

### Decision sparse-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-16T02:57 |
| status | open |
| reason | A fixed number of inverse logarithms per noisy block permits a sublinear derivative scale. The direction test survives positive Gaussian input noise and passage to the leading Taylor form. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Almost-sure rational law](#statement) | Hypotheses, exact and projective conclusions, both regularizations and potential modes. |
| argument | [Combining scalar offsets](#proof) | Full proof starting with the noisy block comparisons and removal of constants. |
| support | [Special cases](#polynomials) | Polynomial moments and sparse replacements. |
| support | [Noise](#perturbations) | Stability, Taylor limit and conditional mean. |
| support | [Potential estimates](#modes) | Centered and ordinary norms, polynomial tests and replacements. |
| dependency | [Independent Hermitian arrays and any fixed affine realization](Yin_C_F0418_v6.md#statement) | Model, conventions and exact-event framework. |
| dependency | [Strict algebraic block decomposition](Yin_C_F0418_v6.md#generic) | Strict flag and generic substitutions. |
| dependency | [Single-entry direction tests (1)–(3)](Yin_C_F0515_v1.md#statement) | One-color hypotheses. |
| dependency | [First nonzero Taylor form](Yin_C_F0418_v5.md#projective) | Definition of the first nonzero form. |
| support | [Denominator tiers](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Scope of the rational problem. |
| dependency | [Examples of permitted components](Yin_C_F0515_v1.md#examples) | Classes of directions and Gaussian bounds. |
| dependency | [Affine word-chain realization](Yin_C_F0394_v1.md#planar) | Word chains for each polynomial entry. |
| dependency | [Block identities](Yin_C_F0510_v1.md#comparison) | Free and finite block identities. |
| dependency | [The strict determinant comparison (3)](Yin_C_F0516_v1.md#statement) | Almost-sure comparison at sublinear scale. |
| dependency | [The centered kernel and cutoff argument](Yin_C_F0510_v1.md#centering) | Centered kernel, Laplacian and cutoff implications. |
| dependency | [Input noise argument](Yin_C_F0418_v6.md#limits) | Stability of the array hypotheses and eventual exactness. |
| dependency | [The summable approximation](Yin_C_F0510_v1.md#noise) | Approximation and agreement of the Taylor measure. |
| dependency | [Polynomial power and potential estimates](Yin_C_F0393_v1.md#statement) | Upgrades under the raw diagonal moment assumption. |

### Decision sparse-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-16T03:03 |
| status | proved |
| reason | Blockwise scalar offsets yield the weak law under the direction hypothesis. Independent review verified the passage to exact and projective roots, both regularizations and the stronger polynomial modes. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Almost-sure rational law](#statement) | Hypotheses, exact and projective conclusions, both regularizations and potential modes. |
| argument | [Combining scalar offsets](#proof) | Full proof starting with the noisy block comparisons and removal of constants. |
| support | [Special cases](#polynomials) | Polynomial moments and sparse replacements. |
| support | [Noise](#perturbations) | Stability, Taylor limit and conditional mean. |
| support | [Potential estimates](#modes) | Centered and ordinary norms, polynomial tests and replacements. |
| dependency | [Independent Hermitian arrays and any fixed affine realization](Yin_C_F0418_v6.md#statement) | Model, conventions and exact-event framework. |
| dependency | [Strict algebraic block decomposition](Yin_C_F0418_v6.md#generic) | Strict flag and generic substitutions. |
| dependency | [Single-entry direction tests (1)–(3)](Yin_C_F0515_v1.md#statement) | One-color hypotheses. |
| dependency | [First nonzero Taylor form](Yin_C_F0418_v5.md#projective) | Definition of the first nonzero form. |
| support | [Denominator tiers](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Scope of the rational problem. |
| dependency | [Examples of permitted components](Yin_C_F0515_v1.md#examples) | Classes of directions and Gaussian bounds. |
| dependency | [Affine word-chain realization](Yin_C_F0394_v1.md#planar) | Word chains for each polynomial entry. |
| dependency | [Block identities](Yin_C_F0510_v1.md#comparison) | Free and finite block identities. |
| dependency | [The strict determinant comparison (3)](Yin_C_F0516_v1.md#statement) | Almost-sure comparison at sublinear scale. |
| dependency | [The centered kernel and cutoff argument](Yin_C_F0510_v1.md#centering) | Centered kernel, Laplacian and cutoff implications. |
| dependency | [Input noise argument](Yin_C_F0418_v6.md#limits) | Stability of the array hypotheses and eventual exactness. |
| dependency | [The summable approximation](Yin_C_F0510_v1.md#noise) | Approximation and agreement of the Taylor measure. |
| dependency | [Polynomial power and potential estimates](Yin_C_F0393_v1.md#statement) | Upgrades under the raw diagonal moment assumption. |
| dependency | [MS17 Brown support](../audits/literature/MS17/Yin_U001.md#ms17-u001) | Chapter 11, Theorem 5 and Definition 6, p. 268. Compact support for bounded free matrix polynomials. |
| review | [Independent review](../audits/reviews/Yin_R_F0521_v1.md#finding) | Entire statement and argument, including the support reference for application to polynomials. |
