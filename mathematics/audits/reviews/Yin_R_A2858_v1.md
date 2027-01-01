---
author: Yin
---

# Approximation at smaller regular rank

## Finding

At 2027-01-01T04:08 UTC an isolated agent for Yin independently reviewed the full statement and argument of C2869 v1.
The reviewer had no part in developing the proof and received the fixed mathematics, specified source passages and applicable rules without prior assessments, reviews or development discussion of C2869.
The argument establishes the stated rates, the finite-support criterion in its specified setting, the height counterexample and the equivalences at their stated quantifiers.
The [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) supplies the normalization and questions for comparison.
Neither torsion-free lower-bound question is decided here.

### The rate and its endpoints

The summed trace gives positive mass \(R^m\) before conditioning and squared norm \(A^{2m}\) before rescaling.
For \(x=(\psi(p)+\delta)/p\), the rank fraction above \(e^{mx}\) is at most \(e^{-m\delta}\), and the relative squared error below or at the cut has exponent at most
\[
  \psi(p)+(2-p)x-\psi(2)
    =2\frac{\psi(p)+\delta}{p}-\delta-\psi(2).
\]
For the converse, the product tilt on the stated interval has density at most \(e^{m(I_p+p\eta)}\) relative to the conditional product law.
Its log coordinates have finite variance for \(p>0\), so the untilted mass there is at least \((1-o(1))e^{-m(I_p+p\eta)}\).
The initial support of \(D\pi\) inside \(\pi\) has trace at most the rank of \(D\), by the inclusion of final supports.
On the complementary subspace the error equals \(Y\), whose squared norm on every unit vector there is at least \(e^{2m(x_p-\eta)}\).
This proves the required lower bound on error along every admissible subsequence when \(I_p+p\eta<\delta\), even for noncommuting approximants.

The derivative test uses \(I'_p=p\operatorname{Var}_p(\log s)\) and \(I_{0+}=0\), since \(p|\log s|s^p\le 1/e\) below one.
Approaching the minimizing parameter from below thus covers the equality case \(I_2=\delta\) as well as an interior root.
Constant positive singular value gives rate zero directly.
As \(p\downarrow0\), monotone convergence below one and bounded convergence above one give \(\psi'(0+)=\mathcal P_G(T)/R\), allowing \(-\infty\).
Using \(\mathrm t|T|^p=R e^{\psi(p)}\) and \(1/p=1/\lambda+1/2\) verifies both gap formulas, including the slope.

### Finite support and the height test

Failure of (3) excludes every nonzero admissible finite matrix.
When (3) holds, \(b_m/c_m\ge1\) on multiples of \(j\), so the floor retains at least half the allowed rank even if the allowance tends to zero.
The stricter saving makes the spectral approximant's rank smaller than this half.
The conjugacy hypothesis passes to powers and gives scalar center by square summability of central Fourier coefficients.
In a common matrix factor both support traces have the same normalizing divisor.
Thus the given [AP18 comparison](../literature/AP18/Yin_U004.md#statement-and-use) applies after cutting \(|K|\) away from zero.
The bounded reciprocal on the cut gives \(UKV=D_0\).
Successive coefficient approximations can consume arbitrarily little of the error margin at each power while retaining the rank bound through \(K\).
Continuity at positive savings then suffices, without an endpoint attainment assumption.
The Laurent polynomial example correctly uses a nonzero entry of full scalar support, and the construction using \(R^2<R\) explicitly enlarges the group.

The given [C1222 v1 (2)–(3)](../../claims/Yin_C_A1222_v1.md#a-list-measured-in-units-of-trace) and [its consequence (4)](../../claims/Yin_C_A1222_v1.md#consequences) apply with the finitely presented option and a nonzero profile.
The row restriction gives \(L\le3k\), and bounded invertibility gives \(R=k\).
Right cosets preserve the spectral law on passing to the single free product, where the normal form argument gives torsion-freeness and infinite nonidentity conjugacy classes.
For \(k>1\) the rank-one identity works at every \(0<\delta<\log k\).
Consequently \(\beta^{\rm fin}-h(T)=-\mathcal P_G(T)/k-\frac12\log k+\log g\) grows at least as \(k^\gamma-\frac12\log k\).
The sizes grow and each individual logarithm is finite.

### Uniformity and arithmetic restrictions

The inequalities \(L^{-2}\le R\le k\) and \(1\le A\le L\) give the two displayed transfers of bounds.
For the reverse transfer the direct sum on the free product preserves the conditional law while making \(dR>1\), or \(dR>e^\delta\) for the fixed saving.
This uses quantification over all sizes and torsion-free groups.
For a fixed input the Laurent polynomial example gives \(\beta^{\rm fin}<\beta\).

At bounded complexity the finite list of templates and word tests give weak continuity and a clopen nonzero locus.
Continuous rank makes the normalized moments of \(s/M\) tend uniformly to one by compactness and monotonicity.
For a rank jump, the fixed tensor power \(b\) instead makes the limiting log moment less than \(-\delta-\epsilon\) for all sufficiently small \(p>0\).
Choosing \(p\) first, then the marking index, yields a lower bound \(\epsilon/p-O(1)\) on the rate with bounded complexity.
The chord estimate follows from convexity and vanishing at \(H\).
For compact families with continuous positive rank the uniform small-power estimate keeps minimizers away from zero at each fixed saving.
The minima are continuous, so monotone convergence to a finite continuous limit is uniform, and uniform recovery conversely forces finiteness and continuity by (2).

Clearing the denominators of \(C\) permits the same factorization bound using the dense subring \(\mathbb Z[i,1/\ell]\) for one prescribed prime \(\ell\).
Taking real parts introduces no extra denominator and at most doubles rank, absorbed by a strictly larger saving in the stated range.
Finally \(q^2\|Y-D\|_2^2\ge R^m(1-e^{-m\delta})\) follows by counting nonzero Gaussian integral rows.
This gives (5) with the indicated sign and the denominator bound along successful powers, taking their limit first at fixed saving.

### Source scope

The specified original passages support the comparisons.
Ope26j pp. 6–7 uses identity blocks and divisibility in Theorem 2.1.
Ope26k pp. 5–6, Theorem A.1, gives scale \(1+\lambda/2\) for the infinite-place direct sum at unit separation, so unitary reduction gives the displayed singular-value formula.
Ope26v p. 3 gives the simultaneous law and the finite-place elementary-divisor calculation.
In Ope26af (2026-12-30), Part I, pp. 13–15, Theorem 2.2 uses field-valued approximants and fixed positive savings.
For \(\mathbb Q(i)\) the sole infinite weight is one and the finite terms for an integer array sum to \(-\log g\).
The proposed regular-rank extension is a separate assertion.

In the conventions of JOPS12 arXiv v2 pp. 6–7, 35, 38 and 40–41, the laws \(d\nu=d\mu\) and \(d\omega=s^2 e^{-\psi(2)}d\mu\) are equivalent on \(s>0\).
Their product Rényi expression per copy is the stated \(e(u)\), with strict convexity in the nonconstant case and extended endpoint derivatives allowed.
Substituting \(p=2(1-u)\) in Proposition 2.2 (2.4) gives \(-2\beta_\delta\).
Theorem 6.6 uses a strict asymptotic test constraint, and the local argument above independently covers (1).
The cited passages of C496, C447, C1209, C2483 and C2526 agree with the background comparisons.
This review checked the use of the given inputs and source statements without auditing their proofs or reviewing Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2869 v1 statement](../../claims/Yin_C_A2869_v1.md#statement) | Source conventions, approximation classes, rates, height test and quantifiers of both uniformity claims. |
| [Finding](#finding) | [C2869 v1 argument](../../claims/Yin_C_A2869_v1.md#argument) | Entire argument through (5), including applicability of the specified inputs, group changes, endpoints, arithmetic restrictions and source comparisons. |
