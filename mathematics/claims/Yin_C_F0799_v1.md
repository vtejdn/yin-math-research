---
author: Yin
---

# Nested Moore–Penrose expressions for triangular Wigner arrays

<a id="statement"></a>
## The planar limit including rectangular and singular intermediate nodes

For [Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) take any fixed \(m\)-square output \(F\) built from complex constant matrices and the selfadjoint letters by addition, multiplication, adjoints and Moore–Penrose inverses.
Allow arbitrary fixed nesting, rectangular intermediate matrices and nonzero kernels at the free tuple.
Write \(F_n=F(W)\) and \(F_\infty=F(s)\) at free standard semicirculars in a finite von Neumann algebra with a faithful normal tracial state.
Use the affiliated Moore–Penrose inverse on the free side, zero off the singular support.
Use the actual Moore–Penrose inverse at each finite node.
Take the [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) under (L-off), (D-trunc) with arbitrary coupling over the sizes.

Through all sizes the empirical eigenvalue probabilities of \(F_n\) converge **weakly in probability** to the Brown probability of \(F_\infty\), and their mean probabilities converge weakly.
Use eigenvalues with algebraic multiplicity, masses \(1/(mn)\) and normalized matrix trace in the free output.
The logarithmic potentials after subtracting their respective unit disk averages converge in probability in every local \(L^v,\ 1\le v<\infty\), and every positive finite moment of the norm error on each disk tends to zero.

We also have the following almost sure conclusions for each fixed expression and coupling.

* With just the preceding qualitative conditions, let \(A,r\) be the affine graph and its free rank from [the graph completion](Yin_C_F0798_v1.md#statement).
  On a single event of probability one the weak and centered local conclusions hold along **all sizes of that sample with \(\operatorname{rank}A(W)=rn\)**.
  These sizes can themselves be random.
  This is no assertion on a distribution conditioned on rare equality.
* The weak and centered local conclusions hold almost surely through all sizes under any one of the following additional sets of hypotheses on the original letters, including their indicated diagonal provisions.
  Use [the signed conditional fluctuation model](Yin_C_F0725_v1.md#statement), [the rotating model with power bounds](Yin_C_F0732_v1.md#statement), [the signed components with a bounded part](Yin_C_F0739_v1.md#statement) including its [one-component diagonal alternative](Yin_C_F0739_v1.md#diagonal), or [the rotating model with subpower bounds](Yin_C_F0743_v1.md#statement).
  One can also use [the mixture conditions below](#mixtures).

The almost sure assertions use one event for all bounded continuous real planar tests and all the stated disks and local powers.
An [example with two singular nodes](#example) has almost sure weak convergence, a free node identically zero, and unbounded ordinary disk averages along the odd dimensions.
The argument transferring these results through a single affine denominator was developed for Yin on 2026-12-27.

<a id="argument"></a>
## Applying the affine results

The [free division ring argument](Yin_C_F0477_v1.md#proof) gives the affiliated evaluation and integrability of \(\log^+\) of the singular values.
Take the additional free standard semicirculars and the finite auxiliary arrays of the graph completion.
If necessary realize the whole free family on a larger probability space, or take an enlarged free standard semicircular family there with the same original joint law.
The evaluation on the original subfamily and its trace data are preserved by the trace-preserving identification of their generated von Neumann algebras.
Indeed the polynomial vectors have identical inner products for the two tracial representations, hence give a unitary between their tracial \(L^2\) closures intertwining all the generators and therefore their von Neumann algebras.
The isomorphism preserves support projections, polar reciprocals and the logarithmic integrals by functional calculus.

Use the signed auxiliary version first, on an independent extension of the finite experiment.
All its strict upper entries are centered of second absolute moment \(1/n\) with uniformly bounded raw components and all its diagonals are zero.
The additional letters preserve both qualitative conditions.
The graph completion gives a fixed square affine \(Q\) injective at the enlarged free tuple and affine \(B,C\).
For \(D=0\) the free rational evaluation is exactly \(F_\infty\) and
\[
                        F_n=-C(W,G)Q(W,G)^\dagger B(W,G)
\]
almost surely through every sufficiently large size.
Consequently [the full affine comparison](Yin_C_F0797_v1.md#statement) proves the probability, mean and centered moment assertions.
For the sample sizes with \(\operatorname{rank}A(W)=rn\), (3) of the graph completion makes this inverse ordinary.
Apply [the exact finite evaluations on their successful sizes](Yin_C_F0592_v1.md#statement) on the same extended space.
For the centering, subtract the unit disk averages from the convergence in (2) there, which removes the position-independent logarithmic subtraction.
The desired properties on the rank-equality sizes and the probability conclusions depend only on the original letters.
Integration over the auxiliary array gives them on the original space.
This argument uses equality of the finite matrices themselves on a probability-one set, avoiding any transfer of eigenvalue measures by a small rank difference.

<a id="rates"></a>
## Preservation of conditional fluctuation hypotheses

For the additional almost sure claims first make any common deterministic diagonal unitary conjugation of the original letters permitted in the stated input hypotheses.
At a rectangular output the corresponding site unitaries act on the two sides with the respective channel multiplicities.
The Penrose equations give the same rule for every inverse with the two roles interchanged.
Thus at the final square output this conjugates the entire evaluation and preserves all its eigenvalues.
Add the auxiliary letters **in these coordinates**.

In the signed choice each added letter has just one real raw coordinate \(Y\) uniform on \([-\sqrt3,\sqrt3]\) and a fixed multiplier \(1\) or \({\rm i}\).
It is therefore an allowed one-component letter in any of the four models.
When the required decomposition on the original raw coordinates is \(Y_{\rm old}=b+\eta_n Z\) with the same deterministic scale for all letters and a fixed covariance lower bound on \(Z\), we have \(\eta_n\le C\) from the unit variances and conditional centering.
For an empty original list one can add a dummy old letter of this form at scale one, or use the trivial constant output directly.
To match the given scale divide the uniform interval into \(k=\max(1,\lceil1/\eta_n\rceil)\) equal intervals.
Record the interval and put \(b'\) equal to its midpoint.
Then \(Z'=(Y-b')/\eta_n\) is conditionally centered,
\[
       \mathbb E[(Z')^2]=1/(k\eta_n)^2,\qquad
                 |Z'|\le\sqrt3/(k\eta_n).
\]
Since \(1\le k\eta_n\le 1+C\), this supplies the required lower bound and size estimate even when the prescribed scale tends rapidly to zero.
Use independent auxiliary records, so the stacked covariances add as diagonal blocks.
The raw covariance bound and all marginal truncations also persist.

For the other two hypotheses with \(Y=b+Z\), take the new offset zero and \(Z=Y\).
Here \(s_n\le\log n\) in the size bound \(C\sqrt n\,e^{-s_n/2}\), so that bound holds.
The new covariance block is identity and every required eventual maximum bound holds deterministically on the extra letters.
All diagonal restrictions and counts persist with the same exceptional sites.
Each of the four cited affine theorems therefore applies to the enlarged pencil without a condition on its strict factors.
Use the finite identity and integration as before.

<a id="mixtures"></a>
## Continuous components at a positive density of positions

Here are two other sufficient conditions, using [the mixture comparison (1)–(2)](Yin_C_F0681_v1.md#statement).
After any permitted common diagonal unitary change suppose that **every original letter** meets the entry and diagonal hypotheses of its signed option 1, or every original letter meets the two-direction hypotheses of its option 3.
Use a common fixed positive lower density of designated positions per letter, the same \(v_n=o(n)\) and bounds \(q_n\) with \(\sum_n q_n^\nu<\infty\) for some \(\nu>0\), in the notation of that comparison.
Use weights at least \(a_*/n\) for a sufficiently large fixed \(a_*\) for the enlarged realization.
In particular weights with their uniform lower bound times \(n\) tending to infinity always meet the size requirement.

For option 1 the signed auxiliary entries have continuous uniform components in their own allowed directions, with zero diagonals.
For option 3 use [the complex auxiliary version](Yin_C_F0798_v1.md#complex).
At each position write the square uniform law as the sum of two identical laws of mass \(1/2\), exposing the imaginary coordinate in one and the real coordinate in the other.
This gives the two deterministic perpendicular directions and a uniform conditional law on the interval in each varying coordinate.
In either case take \(v'_n=\max(v_n,3\log n)\).
Each new component then has conditional probability at most \(C\sqrt n\, e^{-v'_n}\le n^{-1}\) in an interval of radius \(e^{-v'_n}\) at large sizes.
The new common bound \(\max(q_n,n^{-1})\) has summable powers at any exponent greater than \(\max(\nu,1)\).
The enlargements only relax the original separation and concentration requirements.
Each nonconstant strict type has a nonzero noise, so one can choose its marked letter, using the same letter on the signed transpose partner in option 1.
The prescribed density is available also on the added letters after decreasing it if necessary.
The comparison proves the almost sure conclusion.
More generally it suffices to check any of the options of that comparison directly on the enlarged tuple and its required marked types.

<a id="example"></a>
## Two inversions with a zero free intermediate value

Use two independent letters \(X,Y\), both with independent strict upper entries \({\rm i}\epsilon/\sqrt n\) for fair signs \(\epsilon\), zero diagonals except for \(Y_{11}=e^{-n^2}\).
Put
\[
             P=I-X^\dagger X,\qquad
                   F=Y+{\rm i}X+(PYP)^\dagger .
\]
This is the signed model with one exceptional diagonal site, scale one and bounded fluctuations, including both negative signs.
At the free tuple \(P=0\) by atomlessness of the semicircle and \(F_\infty=s_2+{\rm i}s_1\).
Thus the theorem gives the almost sure weak and centered conclusions.

For odd \(n\), after removing the factor \({\rm i}/\sqrt n\), the skew matrix of \(X\) has rank \(n-1\).
Every principal minor of order \(n-1\) is nonzero by reduction modulo two, since the zero-diagonal all-ones-off-diagonal matrix of even order is invertible there.
The real unit kernel vector \(u\) therefore has \(u_1\ne0\).
Here \(P=uu^{\mathsf T}\), and the imaginary skew part of \(Y\) contributes zero to \(u^{\mathsf T}Yu\).
It follows that
\[
                         (PYP)^\dagger=e^{n^2}u_1^{-2}P .
\]
The trace of \(F_n\) is at least \(e^{n^2}\), so an eigenvalue has modulus at least \(e^{n^2}/n\) on every odd sample.
By [the unit disk average formula](Yin_C_F0797_v1.md#example) the ordinary average is at least \(n-(\log n)/n-1/2\) there.
Thus the uncentered disk averages diverge on the odd sizes despite the weak almost sure conclusion.

## Current assessment

[Selected decision](#decision-nested-triangular-reviewed)

## Assessment history

### Decision nested-triangular-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T18:46 |
| status | open |
| reason | The proposed transfer uses the exact enlarged graph at the actual samples and verifies the auxiliary entry hypotheses in each almost sure application. Independent verification is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Planar limits](#statement) | Arbitrary fixed nested expressions, all sizes in probability, almost sure limits at full graph ranks and additional almost sure cases. |
| argument | [Single denominator](#argument) | Free trace data, equality of the finite matrices and transfer to the original experiment. |
| argument | [Conditional fluctuations](#rates) | Preserving the common scale, covariance and upper bounds in the four models. |
| argument | [Mixtures](#mixtures) | Signed and two-direction choices for continuous components on the new letters. |
| support | [Example](#example) | An exactly zero free input to a second inverse and divergent ordinary averages on the odd sizes. |
| support | [Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular finite evaluations and the affiliated free model. |
| support | [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Independence, moments and truncation of the original letters. |
| dependency | [the graph completion](Yin_C_F0798_v1.md#statement) | Exact finite identity through one free-injective affine denominator and the rank-equality criterion. |
| dependency | [the signed conditional fluctuation model](Yin_C_F0725_v1.md#statement) | One-component entries with the original scale and exceptional diagonal allowance. |
| dependency | [the rotating model with power bounds](Yin_C_F0732_v1.md#statement) | Rotating entries at power scales and zero diagonals. |
| dependency | [the signed components with a bounded part](Yin_C_F0739_v1.md#statement) | Bounded fluctuation of normalized signed components. |
| dependency | [one-component diagonal alternative](Yin_C_F0739_v1.md#diagonal) | One-component variant with diagonal size and count conditions. |
| dependency | [the rotating model with subpower bounds](Yin_C_F0743_v1.md#statement) | Rotating entries with the stated subpower condition and eventual maximum. |
| dependency | [free division ring argument](Yin_C_F0477_v1.md#proof) | Affiliated evaluation and logarithmic integrability. |
| dependency | [the full affine comparison](Yin_C_F0797_v1.md#statement) | Probability and centered moment statements on the actual finite model. |
| dependency | [the exact finite evaluations on their successful sizes](Yin_C_F0592_v1.md#statement) | Almost sure weak limit and centered kernels on all invertible sizes. |
| dependency | [the mixture comparison (1)–(2)](Yin_C_F0681_v1.md#statement) | Additional continuous mixture cases for affine evaluations on the enlarged tuple. |
| dependency | [the complex auxiliary version](Yin_C_F0798_v1.md#complex) | Choice of auxiliary entries in the absence of a signing condition. |
| dependency | [the unit disk average formula](Yin_C_F0797_v1.md#example) | Disk integral and the effect of one eigenvalue of large modulus. |

### Decision nested-triangular-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T18:51 |
| status | proved |
| reason | The independent review verifies the output identity, transfer back to the original experiment, all additional distributional assumptions and the odd-dimensional example. Under the qualitative conditions alone the unrestricted mode is convergence in probability. Almost sure conclusions use the stated rank-equality sizes or the additional hypotheses. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Planar limits](#statement) | Arbitrary fixed nested expressions, all sizes in probability, almost sure limits at full graph ranks and additional almost sure cases. |
| argument | [Single denominator](#argument) | Free trace data, equality of the finite matrices and transfer to the original experiment. |
| argument | [Conditional fluctuations](#rates) | Preserving the common scale, covariance and upper bounds in the four models. |
| argument | [Mixtures](#mixtures) | Signed and two-direction choices for continuous components on the new letters. |
| support | [Example](#example) | An exactly zero free input to a second inverse and divergent ordinary averages on the odd sizes. |
| support | [Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular finite evaluations and the affiliated free model. |
| support | [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Independence, moments and truncation of the original letters. |
| dependency | [the graph completion](Yin_C_F0798_v1.md#statement) | Exact finite identity through one free-injective affine denominator and the rank-equality criterion. |
| dependency | [the signed conditional fluctuation model](Yin_C_F0725_v1.md#statement) | One-component entries with the original scale and exceptional diagonal allowance. |
| dependency | [the rotating model with power bounds](Yin_C_F0732_v1.md#statement) | Rotating entries at power scales and zero diagonals. |
| dependency | [the signed components with a bounded part](Yin_C_F0739_v1.md#statement) | Bounded fluctuation of normalized signed components. |
| dependency | [one-component diagonal alternative](Yin_C_F0739_v1.md#diagonal) | One-component variant with diagonal size and count conditions. |
| dependency | [the rotating model with subpower bounds](Yin_C_F0743_v1.md#statement) | Rotating entries with the stated subpower condition and eventual maximum. |
| dependency | [free division ring argument](Yin_C_F0477_v1.md#proof) | Affiliated evaluation and logarithmic integrability. |
| dependency | [the full affine comparison](Yin_C_F0797_v1.md#statement) | Probability and centered moment statements on the actual finite model. |
| dependency | [the exact finite evaluations on their successful sizes](Yin_C_F0592_v1.md#statement) | Almost sure weak limit and centered kernels on all invertible sizes. |
| dependency | [the mixture comparison (1)–(2)](Yin_C_F0681_v1.md#statement) | Additional continuous mixture cases for affine evaluations on the enlarged tuple. |
| dependency | [the complex auxiliary version](Yin_C_F0798_v1.md#complex) | Choice of auxiliary entries in the absence of a signing condition. |
| dependency | [the unit disk average formula](Yin_C_F0797_v1.md#example) | Disk integral and the effect of one eigenvalue of large modulus. |
| review | [Independent review](../audits/reviews/Yin_R_F0803_v1.md#finding) | Independent review of the nested Moore–Penrose results for heterogeneous triangular Wigner arrays. |
