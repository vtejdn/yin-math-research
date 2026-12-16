---
author: Yin
---

# Potential and growth tests for expressions with one common denominator

## Finding

At 2026-12-15T19:14 UTC I independently checked the complete [F0427 v1 candidate](../../claims/Yin_C_F0427_v1.md#decision-generators-candidate) dated 2026-12-15T19:12 UTC for Yin.
I worked in an isolated Codex context outside proof development.
I formed the initial findings from the candidate, the Task scope, the applicable rules and the mathematical inputs before consulting the reviews of those inputs.
I received no development discussion, strategy notes or author defenses.

The proof establishes the equivalence of the four statements, the smaller family's potential criterion, the probability test by minors and both growth criteria.
The word length bound \(k\) in the power criterion is a positive integer.
The statements concern each fixed expression and test in the chosen mode.
This review covers an intermediate result for F0012, without a Task completion assessment.

### Domain, weak limits and conditioning

In the bidiagonal system the last unknown is \(T_j A_j\) and each preceding unknown is \(T_i A_i\) times the next one.
The minus sign of the output row is canceled by Schur subtraction.
The blocks have the channel sizes of the individual letters, so this works for rectangular connecting matrices.
Every diagonal pivot is invertible in the affiliated algebra at the free tuple.
The extra unused copy of \(Q\) imposes exactly \(E_N\) even on constant words or expressions using only inputs.
Thus the affine theorem applies without a condition on \(Q(0)\), and its centered potential estimate leaves the scalar error in \(\ell\) multiplied by the disk area to power \(1/p\).
This factor is positive already for the unit disk and \(p=1\).

The singular comparison for the array applies to \(Q\) and each input.
For a bounded continuous reciprocal test the discrepancy from cutting off an interval at zero is bounded by twice the test bound times its singular mass.
Along continuity cutoffs the limiting mass tends to zero by injectivity.
The polar isometry is unitary since its initial projection is one and the trace is finite and faithful.
This identifies the reciprocal target and gives bounded test convergence on success in every positive absolute mean.

On any given subsequence with success probabilities bounded away from zero, the probability of an error event on success and the expected \(r\)-th power of a zero-extended error equal their conditional counterparts times \(\mathbb P(E_N)\).
Hence the equivalence with conditional convergence holds along that same subsequence.
There is no division by small success probabilities elsewhere in the proof.

### Growth criteria

For either specified \(f\), on \(t>K\) the excess over \(f(K)/2\) is at least \(f(t)/2\).
Subtracting the clipped means therefore controls the tails by the two convergence errors and the target excess, which tends to zero by integrability.
The finite-sum bound costs at most \(n^{\max(r-1,0)}\) for \(n\) nonnegative terms raised to \(r\).
Conversely the tails control the error of continuous cutoffs since \(f\) tends to infinity.
When target integrability is unknown, one sufficiently large cutoff and the conditional tail estimate make the full averages tight.
Each fixed clipped average is bounded above by the full average and converges in conditional probability to a constant.
All those constants must therefore be bounded by one common tightness threshold, giving finiteness by monotone convergence.
This is the use of the positive lower bound in the growth criteria.

After expanding fixed channel copies as sums, each singular truncation changes a single occurrence by rank at most \(i-1\), even inside a product.
The total rank cost is at most \(B(i-1)\) and the new norm is at most \(Ct_i^k\).
Zero padding permits the index \(i\) to exceed any one input size.
For \(K>C\), each group contributing a tail above \(K\) thus has some generator singular value \(t_i>(K/C)^{1/k}\).
Charging the group to that generator costs at most \(B\) copies and a fixed normalization ratio \(1/m\) or \(h/m\).
For large \(K\), \(f(Ct_i^k)\) costs a constant times \(t_i^{ku}\) or \((\log t_i)^\alpha\), respectively.

The exterior power of order equal to the number of eigenvalue moduli above the threshold gives the excess-log comparison, including the case of zero such values.
For the power bound the integral for a modulus \(x>2K\) contributes at least \(x^u\int_{1/2}^1 v^{u-1}\log(1/v)\,dv\), while a singular value \(s>K\) contributes at most \(s^u/u^2\).
For logarithms and \(\alpha>1\) the integral of \((x-a)^+(a-b)^{\alpha-2}\) over \(a>b\) equals \(((x-b)^+)^\alpha/(\alpha(\alpha-1))\).
On \(x>2b\) the excess is at least \(x/2\), which also gives the endpoint \(\alpha=1\) directly.

For necessity, the squared selfadjoint dilation has the two products of the inverse and its adjoint on the diagonal.
Their square roots have equal singular laws and equal trace weights, both in finite dimensions and in the free algebra.
The spectral law of each selfadjoint probe or its integer power gives the Brown potential by spectral calculus and hence the Brown probability by the Laplacian.
Their \(k\)-th powers have words of length at most \(k\) and test exactly the exponent \(ku\), including odd \(k\).
For \(\alpha=1\) the affine theorem gives finite output logarithmic moments, and boundedness and finite log determinant of the free pencil give the finite inverse singular moment.
Thus this case needs no lower bound on success.

### First logarithmic power and the minor test

The expected normalized squared Hilbert–Schmidt norm of a zero-diagonal input is \((N-1)/N\).
The ratio \(\log^+t/t^2\) gives vanishing expected logarithmic tails, and the concavity bound gives an upper tail at most \(1/(e^{2x}-1)\) for its full logarithmic average at \(x>0\).
This controls every higher moment uniformly and remains valid for the zero-extended errors.
The diagonal singular mass above any fixed positive cutoff tends to zero in probability by (D-trunc).
The two rank comparisons for addition and subtraction therefore transfer logarithmic tails in both directions.
The sum of the nonnegative diagonal averages is exactly \(g_N\), so convergence to zero is equivalent to that of each summand.

The singular identity \(J(Q_N^{-1})=J(Q_N)-l_N\) has the same free form by the reciprocal law.
This gives sufficiency from (1) using the growth criterion, with the continuous test \(\log^+|y|\) recovering all potential norms.
Conversely the input potentials give the required input singular moments by selfadjointness, so the input-only tail argument applies to \(Q_N\).
The inverse probe supplies the other positive eigenvalue logarithm.
The difference of these eigenvalue averages equals \(l_N\) on success by algebraic multiplicity.
For the free identity the auxiliary GUE tuple meets the fixed-law assumptions.
Each noisy block has a planar active upper and every constant block is invertible, so all sizes are eligible.
The fixed-law log limit and the two fixed-law rational limits hold on a common event, giving the same difference in the limit.
This use of GUE imposes no moment condition on the original inverse.
The smaller family contains each input by taking \(C=0\) and the inverse by taking \(D=0,\ C=-I,\ B=I\).

In F0385 v19 take \(a=b=h\) and any fixed permitted cutoff.
Injectivity excludes a shrunk subspace and gives \(e^l>0\).
On \(E_N\) the statistic is positive, and the two one-sided deviation probabilities for \(l_N-l-\log Y_N(Q)\) on this event are bounded by the two failure probabilities in its comparison (1).
The logarithm is continuous at one and the exponential at zero, giving the replacement in probability even when the noisy block list is empty.
The argument makes no inference from root moments to negative logarithmic moments.

### Inputs and sources

I checked applicability against the reviews of the [affiliated Schur formula](Yin_R_F0398_v1.md#finding), [affine limits](Yin_R_F0422_v6.md#finding), [singular comparison](Yin_R_F0401_v1.md#finding), [tail inequalities](Yin_R_F0397_v1.md#power-tests), [fixed-law determinants](Yin_R_F0395_v2.md#finding), [fixed-law rational tests](Yin_R_F0398_v3.md#finding) and [scaled minors](Yin_R_F0395_v4.md#finding).
I used the [affiliated logarithm rules](../literature/HS07/Yin_U001.md#affiliated-logarithms) and the Schur review's check of Haagerup and Schultz, Theorem 2.7, pp. 7–8, for finite tracial matrix amplifications.
The fixed-law rational review records Weyl's product inequality in Bhatia, Jain and Lim, arXiv:1807.00978v2, p. 15, (40)–(41), for arbitrary square matrices.
Here the exterior-power argument supplies the inequality directly.
I found no unresolved mathematical input or missing source attribution in the new proof.
I used the antecedent results at the indicated scopes without repeating every earlier proof or source audit.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Potential criteria](../../claims/Yin_C_F0427_v1.md#statement) | Whole equivalence in both modes, event convention, probes, smaller family and probability replacement. |
| [Finding](#finding) | [Growth criteria](../../claims/Yin_C_F0427_v1.md#growth) | Both exponents, integer degree, target finiteness and scope of the lower bound. |
| [Finding](#finding) | [Realization](../../claims/Yin_C_F0427_v1.md#realization) | Full argument through the minor test, including rectangular factors, exact domain and weak limits. |
| [Finding](#finding) | [Tail transfer](../../claims/Yin_C_F0427_v1.md#tails) | Clipping, conditional tightness, singular ranks, exterior powers and selfadjoint necessity. |
| [Finding](#finding) | [Diagonal reduction](../../claims/Yin_C_F0427_v1.md#diagonal) | All mean orders, both reciprocal identities, auxiliary GUE and logarithms of the statistic. |
| [Finding](#finding) | [Input model](../../tasks/Yin_T_F0013_v2.md#input-model) | Independence within sizes, normalization, (L-off) and (D-trunc). |
| [Finding](#finding) | [F0012](../../tasks/Yin_T_F0012_v4.md#axis-c-modes) | Potential and unbounded test questions for fixed expressions. |
| [Finding](#finding) | [Affiliated Schur calculation](../../claims/Yin_C_F0394_v1.md#proof) | Free log finiteness, inverse class and Brown representation. |
| [Finding](#finding) | [Small minors](../../claims/Yin_C_F0385_v19.md#statistic) | Denominator normalization, fixed cutoff, scaled weights and empty product. |
| [Finding](#finding) | [Affine theorem](../../claims/Yin_C_F0418_v6.md#statement) | Exact success, bounded tests, centered potentials and ordinary potential equivalence. |
| [Finding](#finding) | [Singular comparison](../../claims/Yin_C_F0397_v1.md#weak) | Array weak singular laws for inputs and the fixed affine pencil. |
| [Finding](#finding) | [Rank and product bounds](../../claims/Yin_C_F0393_v1.md#proof) | Deterministic singular truncation and threshold inequalities. |
| [Finding](#finding) | [Fixed-law determinants](../../claims/Yin_C_F0385_v17.md#statement) | Auxiliary GUE admissibility, eventual invertibility and log limit. |
| [Finding](#finding) | [Fixed-law rational tests](../../claims/Yin_C_F0394_v3.md#statement) | Positive eigenvalue logs of the auxiliary pencil and its inverse. |
| [Finding](#finding) | [Determinant comparison](../../claims/Yin_C_F0385_v19.md#statement) | Both bounds in (1) and deterministic positivity on success. |
| [Finding](#finding) | [Affiliated rules](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Reciprocal laws, sums and products in the logarithmic class. |
