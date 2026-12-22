---
author: Yin
---

# Independent review of the abelian height formula and subgroup metrics

## Finding

At 2026-12-22T17:13 UTC I independently reviewed for Yin the [initial C1286 v1](../../claims/Yin_C_A1286_v1.md#decision-initial) of 2026-12-22T17:08 UTC.
I worked in a separate agent context and took no part in development or repair.
I received the fixed proposal, scope, applicable rules and necessary inputs without proposer dialogue, defenses or prior verdicts.
I formed my findings from the proposal and mathematical dependencies before consulting the earlier reviews of those dependencies.

**The argument establishes (1)–(4) with the stated hypotheses and height choices.**
The subgroup result allows every height.
Additional real scalar blocks without (2) use one common fixed height on the ambient group.
All dimensions and logarithms use the sum of the group traces, with zero omitted for singular logarithms.
The [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) supplies the broader question.
This review concerns only the Claim under the determinant sign.

### Both height bounds

All entries of a basis and its Gram projection use finitely many group elements.
A nonzero Laurent polynomial has integrable logarithm and is nonzero almost everywhere on that torus.
Restriction preserves Haar probability by the character integrals.
This gives affiliated inverses, and the distance between distinct fractions is one.
Thus both closures equal the field and the ordinary rank is the trace dimension.
One nonzero exterior coordinate bounds the negative logarithmic tail, while compactness bounds the positive tail.

The relaxation in C731 uses ambient trials and is finite at an original trial.
For each fixed integral map, rank convergence with bounded norms gives convergence of Gram moments and kernel dimensions.
Truncating the logarithm below and subtracting the truncated value at zero times the kernel dimension gives the upper semicontinuity used in C731 (4).
Direct sums admit simultaneous approximants, and a coordinate projection gives the reverse height inequality by (4).
Thus repeated copies multiply the relaxed height exactly.

In C731 (5) take \(p=0,e=1\), so the output cost for a dense image is zero.
In (13) use the trivial finite component, \(K=\mathbb Q\) and \(D=d=1\).
Removing the minimum common exponent in each variable leaves the torus norm unchanged.
Primitivity excludes a common prime integer and, by Gauss's lemma, any remaining common polynomial factor over \(\mathbb Q\).
Thus \(\mathrm N(I)=1\).
The common rows and two independent last rows give coprime determinants, also for the empty common list at \(r=1\).
The auxiliary variables number at least two even for a point torus.
The cyclic determinant uses the two powers from (8), and the changes of basis on the companion index have the same multiplicity \(mr\) on the restricted domain and target.
The nonzero specialized determinants therefore give injective tests with dense image and normalized logarithm at most \(-\int\log\|u\|_2+o(1)\).
Dividing (5) by \(mL_0\) gives the claimed lower bound for \(\bar h\).

Each contraction belongs to \(W\) by decomposability.
For every nonzero \(u_L\), restricting the indicated columns to rows \(L\) gives a signed diagonal matrix with entries \(\pm u_L\).
This gives rank \(r\) and excludes any prime dividing all maximal minors since such a prime would divide every \(u_L^r\).
In \(\bigwedge^r T=uv^{\mathsf T}\), each reduced denominator of \(v\) must divide every coordinate of \(u\), hence is a unit.
A common prime of \(v\) would divide all the minors.
Taking adjoints gives the entrywise involution of \(v\) for the other exterior line with unchanged norm pointwise.
The single positive singular value of the exterior matrix is both the product of the \(r\) positive singular values of \(T\) and the product of the two vector norms.
C676 (1) on the full domain and complementation bound the sum of the two heights above by the sum of their individual relaxed lower bounds.
Both terms must attain both bounds, giving (1) independently of the subgroup and basis.
Rank zero gives zero on both sides.

### The minimizing projection

With \(L=C^{1/2}\) and restricted kernel \(K\subseteq W\), the map \(P_{LW\ominus LK}L\) from \(W\ominus K\) to \(LW\ominus LK\) has inverse \(P_{W\ominus K}L^{-1}\) there.
The discarded summands correspond under \(L\).
Triangular additivity gives twice the logarithm of this map as \(\ell_W(C)-\ell_K(C)\).
The test off its kernel has finite logarithm by C676 (1) and boundedness.
Polar identification on supports permits composition with the bounded metric changes even outside the regular closure.
This checks C730 (4) without any commutation hypothesis on the test or trial.

For addition the common transformed subspace is \(L(W\cap V)\).
Its doubled logarithmic contribution \(d(W\cap V)\log 2\) cancels the signed diagonal cost.
On the other summands addition is injective and its Gram trace is the domain dimension, giving a nonpositive logarithm by \(\log x\le x-1\).
This yields submodularity.
A matching block projection stays contractive, so the kernel and image objectives sum to at most the trial objective, including the dimension terms.
Direct sums give the opposite bound on the infima even for different blocks.

At differentiability the two difference quotients force all nearly optimal dimensions to approach the same derivative.
The joint error at the join and meet is at most the sum of the original errors.
The difference of their dimensions therefore tends to zero and bounds the rank distance.
C730's summable subsequence argument gives a projection in the rank closure, unique by interleaving.
Conjugation by each member of \(D\) preserves the height and fixes the metric.
Square summability first places the support in \(D\) by the finite \(A\)-orbit hypothesis, then in \(\Delta(D)\) by the finite \(D\)-orbits.
For isolated \(A\), the finite-index stabilizer contains a positive power of each \(a\in A\), and isolation and torsion-freeness give equality of the conjugate and \(a\).
For central \(A\) the orbit condition is automatic.
In both examples torsion-freeness of \(J\) supplies the second condition.

For a finitely generated subgroup of \(\Delta(D)\) the center has finite index \(k\) by intersecting the generator centralizers.
The determinant over the center in C412 kills commutators and raises central elements to their \(k\)-th powers.
Each commutator has central \(k\)-th power, hence trivial \(k^2\)-th power.
Thus \(B\) is abelian by (2), and contains \(A\).
Fourier restriction puts the entries in \(M_B\).
The complex comparison of C724 and rank invariance under \(D(J)\) in C725 justify C725 (4) over \(\mathbb Q\).
This puts the projection over the fraction field, hence among the original trials.
The operators \(QCQ+1-Q\) converge in trace square norm with a common compact positive spectral interval as \(Q\) converges in rank.
Their logarithmic traces converge by polynomial approximation.
Lower semicontinuity now applies, and (1) converts the relaxed inequality to actual attainment.

### Twists, ties and integration

The restriction of \(h\) to \(B'=AB_0\) satisfies the height axioms by the coset decomposition.
The fiber permutation implements the twist there, preserving supports and relative inverses and multiplying the trace by the degree \(m\).
Integral tests remain integral.
Thus the divided twisted height is a height on this torsion-free abelian group and agrees with the restriction by (1).
The twist fixes \(M_A\) up to amplification, so both projections attain the amplified infimum \(m j_C(t)\).
Differentiability gives equality of the projections.
Each nonzero Fourier coefficient forces its label to act trivially.
Finite quotients separate the finitely generated abelian quotient \(B'/A\), leaving support in \(A\).
C725 (4) applies again.
No extension of a permutation representation to \(J\) enters this argument.

Both envelopes are \(n\)-Lipschitz and hence agree everywhere by density.
Integer dimensions give at most \(n+1\) candidate slopes on the field side.
An attaining trial inside a linear interval has its slope and so attains on the closure.
Choosing the same adjacent side at ties gives an ambient-independent family by (1) and preservation of the subgroup trace.
Testing the join at \(t\) and the meet at \(s>t\) saves at least \((s-t)d(W\ominus(V\cap W))\) for the later minimizer \(W\) and earlier minimizer \(V\), forcing nesting.
Nonnegativity and the lower metric bound give the cutoff.
Block sums retain these properties, using C731 (1) for the exceptional scalar blocks.

Integration of the slopes up to the cutoff gives \(-j_C(0)=\int_0^\infty d(S_t)\,dt\), which dominates \(-\ell(C)\) by the full trial.
For the infimum below \(W\), intersection with \(S_t\) can only decrease a trial's objective by submodularity.
The resulting upper bound \(a\,d(W\cap S_t)\) on the increment over length \(a\) gives the stated lower bound on \(J_C(W)\) by summation.
Conjugating the extended inverse compression by \(C^{1/2}\) gives a projection, so the Gram identity with \(I+TC^{-1}T^*\) yields the compression comparison.
Pivoting on \(K=S_0\cap\ker T\) leaves the Gram operator on \(S_0\ominus K\) plus the positive metric Schur complement.
Regularization on that injective part is legitimate by finiteness of the restricted logarithm.
C676 (1) gives \(2\mathcal P(TP_{S_0})\ge 2h(K)-2h(S_0)\).
The resulting lower bound \(J_C(K)-J_C(S_0)\) dominates the integral of ranks since \(S_t\subseteq S_0\) for \(t\ge0\).
The zero test and zero corners give the same comparisons with zero contributions.

### Dependencies and source scope

I checked the applicable arguments and independent bindings of [C566 in R511](Yin_R_A0511_v1.md#finding), [C676 in R627](Yin_R_A0627_v1.md#finding), [C724 in R675](Yin_R_A0675_v1.md#finding), [C725 in R676](Yin_R_A0676_v1.md#finding), [C730 in R681](Yin_R_A0681_v1.md#finding) and [C731 in R682](Yin_R_A0682_v1.md#finding).
I matched their recorded candidate hashes in memory by restoring the initial selections and omitting later decisions, with LF line endings and the original introductory wording for C724.
The C412 calculation above uses only the center argument also checked in [R354](Yin_R_A0354_v1.md#comparison-of-block-ranks).

I found no outstanding source issue at these uses.
I accept the recorded [Fourier conventions](../literature/Den09/Yin_U001.md#group-fourier-convention), [logarithmic integrability](../literature/Den09/Yin_U001.md#mahler-measure), [matrix regularity](../literature/JZ19/Yin_U001.md#regular-closure-definitions) and [multiplicativity](../literature/HS07/Yin_U001.md#affiliated-logarithms) on the nonzero supports with the inherited trace.
I reuse the checks of Hungerford II.2.1 and III.6.11–14 in R511 for finitely generated abelian quotients, content and factorization, and of Anantharaman and Popa §9.1 in R675 and R676 for subgroup expectation.
These checks do not constitute fresh audits of the original external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A1286_v1.md#decision-initial) | Dated open proposal, selected statement, argument and inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1286_v1.md#statement) | All of (1)–(4), examples, height quantifiers, minimizer family and block exceptions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1286_v1.md#argument) | Whole proof including both height bounds, operator metrics, rank limits, subgroup twists, ties, blocks and integration. |
| [Finding](#finding) | [C676](../../claims/Yin_C_A0676_v1.md#statement) | Existence, complement, direct sums, integral inequality, conjugations and restrictions. |
| [Finding](#finding) | [C566](../../claims/Yin_C_A0566_v1.md#logarithms-on-finitely-generated-subgroups) | Laurent factorization, full support and integrable logarithms. |
| [Finding](#finding) | [C731](../../claims/Yin_C_A0731_v1.md#decision-reviewed-arbitrary-groups) | Relaxation and (5), two powers and (13) for the trivial component, and (1) for the scalar exception. |
| [Finding](#finding) | [C730](../../claims/Yin_C_A0730_v1.md#changing-the-inner-product) | Change of metric, submodularity and block infima extended to bounded invertible positive metrics. |
| [Finding](#finding) | [C730 limits](../../claims/Yin_C_A0730_v1.md#almost-minimizing-projections) | Rank convergence and uniqueness at differentiability. |
| [Finding](#finding) | [C730 twists](../../claims/Yin_C_A0730_v1.md#the-center-and-finite-twists) | Permutation action restricted to the indicated subgroup. |
| [Finding](#finding) | [C730 integration](../../claims/Yin_C_A0730_v1.md#the-integral-inequalities) | Restricted infimum, inverse compression, kernel pivot and ranks. |
| [Finding](#finding) | [C675](../../claims/Yin_C_A0675_v1.md#maps-between-subspaces) | Logarithms between supports and triangular additivity. |
| [Finding](#finding) | [C412](../../claims/Yin_C_A0412_v1.md#the-fourier-support-of-a-central-projection) | Torsion of commutators from a finite-index center. |
| [Finding](#finding) | [C724](../../claims/Yin_C_A0724_v1.md#statement) | Complex comparison for the two abelian subgroups. |
| [Finding](#finding) | [C725](../../claims/Yin_C_A0725_v1.md#statement) | Rank invariance and rational intersection in (4) for both subgroups. |
