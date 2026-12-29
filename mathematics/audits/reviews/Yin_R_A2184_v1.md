---
author: Yin
---

# Independent review of compressed powers from a persistent Gram moment

## Finding

At 2026-12-29T01:31 UTC I independently checked the full statement and argument of [C2219 v1](../../claims/Yin_C_A2219_v1.md#statement) for Yin at Git blob `21be7908315e2e26f4da2d34f863bf5ea01df70a`.
I worked in a separate agent context and took no part in developing the proof.
For this initial review I received the fixed proposal, the five fixed mathematical inputs below and the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) for scope.
I formed the finding without earlier reviews of the proposal, development discussion or author defenses.
I checked the cited arguments at their uses and treated the five proved decisions as established at those interfaces.
I found no mathematical gap in either assertion.
The run assertion is conditional on a finite run in an infinite signed string with the specified nondegenerate laws and equal multiset weights at each step.
It supplies no existence result for such strings and no resolution of the full contract.

### Single compression

Injectivity and the infinite inverse integral force positive spectral points arbitrarily close to zero.
Consequently evaluation is faithful on the algebra of rational functions in the tuple regular on the spectrum.
The nonzero polynomial \(P-cQ\) vanishes to order at least \(e\), so \(d\ge e\) and each quotient in (3) is polynomial of degree at most \(d-a\).
The terms involving \(X^{i-a}\) also have exponent below \(d\), and \(Q_0\ne0\) permits the induction over the ground field.
This proves the finite rational support assertion under the rational data assumption.
Bimodularity gives the claimed span and commutations after expectation, so taking adjoints reduces a putative dependence to real coefficients.

For the index \(j\) in the proof, divide the summands in (4) by \(x^{-j}\).
The \(j\)-th term is one, the terms with \(a<j\) are \(O(x^{j-a})\), and those with \(a>j\) are \(O(x^{e+j-a})\), with \(e+j-a\ge1\).
The joint cut lies in the range algebra of the expectation and the reciprocal test has norm at most \(\delta^{-2}\).
Trace preservation therefore gives zero for the cut integral even if other spectral points have the same tuple values.
Away from \((0,\epsilon)\) its absolute contribution is at most \(C\sum_{a=1}^e\epsilon^{-a}\), uniformly in \(\delta\).
On the punctured interval the cuts increase to the whole interval for sufficiently small \(\epsilon\), since neither of the two nonzero rational factors has another zero there.
Inequality (4) and monotone convergence would make \(x^{-j}\) integrable there, impossible since \(j\ge1\).
This argument includes \(e=1\).

Clearing denominators in a localized dependence and then multiplying by one nonzero annihilating scalar would give a nontrivial relation over the domain \(R\).
This needs no operator inverse for a general element of \(R\).
If the first \(h\) compressed powers are in \(R\), they and the identity contribute at most one dimension over its fraction field.
Thus \(e\le1+\max(0,d-1-h)\), giving (2) when \(e>1\).

### Uniform detection and selection

The sign in C2074 gives the tracial symmetry for C2190 within the support group and hence on right cosets.
The embedded positive factor gives the two Gram bounds.
Injectivity of \(I-T_{i+1}\) gives injectivity of \(X_i\).
The spectral subspace of \(|I-T_i|\) through \(e^{-t}/(1+K/q)\) intersects the complement of the low cut of \(X_i\) through \(e^{-t}\) trivially by the norm comparison.
The dimension inequality transfers the lower bound of order \(1/t\), also for the normalized trace.
It excludes every power upper bound and forces both infinite inverse integral and divergent negative logarithm.

C2190 gives all conditional moments and continuous tests, including equal probabilities for \(m_j=2\).
In C2191's linear system the unknown coefficients occur against finite rational matrices.
Rational row reduction preserves the existence of a solution with nonzero denominator, and equality on infinitely many spectral points identifies the reduced rational function.
The symmetric denominator product in C2181 stays nonzero on the next spectrum because every point of the multiset lies in the previous spectrum.
Thus the iterated deletions give regular functions over \(\mathbb Q\).

At a finite interval the product of the multiset sizes in C2181 gives the multiplicity factor in the integral power sums for \(q^2 X_a\).
Deletion to the intersection and augmentation give exactly the moments at its base coset after dividing the matrix trace by \(k\).
The Newton recurrence for powers of the nonzero roots bounds the denominators of every power of their product by the same factorial for that interval.
The resulting logarithmic lower bound is zero independently of that factorial.
If the initial moments are scalar through increasing orders, trace preservation identifies each fixed coset moment eventually with its corresponding regular moment.
Marked extraction of the shifted infinite strings preserves the signed equations and a common compact spectral bound suffices for convergence of both laws.
Upper semicontinuity at the omitted zero gives the lower bound for each truncated limit integral.
Subtracting each truncation from a common upper bound permits monotone convergence, contradicting the lower tail even after scaling by \(q^2\).
This gives a uniform \(h_0\) without a bound on the multiset sizes.

For \(B=kq^2+K^2\), C2200 applies to \(X_t\) with at most \(B\) labels and to tuple coordinates with at most \(B^h\) labels.
Global rational functional calculus gives commutation and analytic germs on a common small cut for each finite list.
Their bounded span dimension controls the union of supports by choosing a basis from the list, since a rational germ identity holds on the entire spectrum after removing poles.
The integral coefficient bounds then give the claimed uniform tuple count \(D\).
The stated iteration leaves a later vertex after every outgoing color choice, and \(C_0(2D+1)+1\) choices yield \(2D+2\) vertices of one color.
The last vertex receives three identical tuples among its \(2D+1\) predecessors.
For the first of those three starts the surviving positions agree at the other two, so no intermediate deletion changes the tuple.
For each of those two endpoints the intersection for deletion to the last vertex contains the subgroup generated by all surviving labels.
Deleting to that subgroup therefore gives exactly the same tuple, and the original spacing gives the required separation.

### Propagation and scope

Each \(M_l\) commutes with \(T_i\) and its adjoint by selfadjointness and the functional relation with \(X_i\).
Writing \(A_i=I-T_i\), the Gram equation gives \(A_i^*[M_l,D_{i-1}]A_i=0\).
An injective square operator in the finite algebra has dense range by polar decomposition, which justifies cancellation.
At each step the fixed tuple belongs to the subgroup algebra, so the first two conditional moments of each preceding function give zero variance everywhere by continuity.
Positive weights force equality on the same small branch for every coordinate.
The spectral accumulation identifies the analytic germs, and substitution of their common branch composition multiplies the order of every nonzero meromorphic expression by \(2^L\), even after cancellation.
The endpoint expectation and lower tail now supply every hypothesis of the single compression test.
The independent elements have support in \(J\) and commute with the tuple, which gives the asserted rank obstruction.
For a nonconstant coordinate the shifted rational function vanishes to finite positive order with no further zeros close to zero.
Its logarithm there differs from a positive multiple of \(\log x\) by a bounded term.
Omitting zeros elsewhere, passing to the regular trace on \(J\), using the summed trace and clearing denominators all preserve the divergence.

### Attribution and limits

The five cited project arguments supply the mathematical inputs used here.
I did not re-audit their full ancestry, check the illustrative comparison with C2216 or undertake a novelty search.
The homogeneous selection is a direct proof of the finite multicolour Ramsey theorem for pairs.
I verified the counting argument locally and leave bibliographic attribution of that known result to the responsible author.
This attribution limit leaves no unproved selection step.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2219 statement](../../claims/Yin_C_A2219_v1.md#statement) | Single compression, degree and rational support claims, uniform run conclusion and its limits. |
| [Finding](#finding) | [C2219 argument](../../claims/Yin_C_A2219_v1.md#argument) | Whole argument including the joint cut, uniform detection, selection, common substitution and subgroup logarithm. |
| [Finding](#finding) | [C2074](../../claims/Yin_C_A2074_v1.md#decision-reviewed-repeated-gram) | Signed data, extraction of shifted strings, injectivity and transfer of the lower spectral tail. |
| [Finding](#finding) | [C2181](../../claims/Yin_C_A2181_v1.md#decision-reviewed-conditional-laws) | Rational multiset tests, finite interval coset product and upper semicontinuity at zero. |
| [Finding](#finding) | [C2190](../../claims/Yin_C_A2190_v1.md#decision-reviewed-conditional-half) | Continuous conditional tests, positivity, equal weights for pairs and the analytic branch of order two. |
| [Finding](#finding) | [C2191](../../claims/Yin_C_A2191_v1.md#decision-reviewed-branch-length) | Rational descent for finite rational moment identities on infinite spectra. |
| [Finding](#finding) | [C2200](../../claims/Yin_C_A2200_v1.md#decision-reviewed-local-powers) | Uniform dimension bound for sparse commuting rational germs when the power estimate fails. |
