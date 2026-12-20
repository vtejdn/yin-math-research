---
author: Yin
---

# Continuity, affiliated similarity and matrix ranks

## Finding

At 2026-12-20T07:40 UTC I independently reviewed the full statement and argument of [C896 v1, registered at 2026-12-20T07:37 UTC](../../claims/Yin_C_A0896_v1.md#decision-initial).
I was a separate review agent for Yin with no part in proof development.
For this initial review I received the fixed claim, the mathematical inputs at their uses, applicable rules and human requirements, with the [A0009 contract](../../tasks/Yin_T_A0009_v1.md#contract) for scope.
I formed my findings from these arguments before consulting the full review of the group theorem.
I received no proposer discussion, defense or earlier review of C896.

I find both equivalences and all their stated consequences valid.
I read the existence of the continuous extension in each case under the equivalent continuity conditions, as used in the argument.
Without that qualification even evaluation at \(2\) on the polynomial subalgebra of \(C([0,1])\) would be a counterexample, since \((t/2)^n\) tends uniformly to zero with evaluation constantly one.
The reverse implication about sequences means reflection of convergence to zero by the entrywise maps.
This finding concerns the map theorem alone and makes no completion judgment on A0009.

### Extension and the unitary image

Each source has a countable neighborhood base at zero, using norm balls or the two measure parameters.
In case 1 a uniform bound on the measure of the tails above \(M>0\) on the unit ball gives the same bound above \(s>0\) on the ball of radius \(s/M\).
Conversely continuity applied at threshold one to small scalar multiples of that unit ball gives arbitrarily small uniform tail bounds.
In both cases additivity makes the continuous map uniformly continuous for differences.
The [FK86 finite-trace interface](../literature/FK86/Yin_U001.md#measure-topology-interface) gives a complete Hausdorff target and continuity of the algebra operations.
Thus approximating sequences give unique images independent of the approximants, and taking limits of sums, scalar multiples and products gives a unital complex algebra extension.
No closure of \(D\) under adjoints is used.

The extended map takes the whole bounded unitary group to affiliated units, since it preserves both inverse identities.
If tails stayed above some fixed positive probability along thresholds \(M_j\to\infty\), the corresponding unitaries divided by \(M_j\) would converge to zero in either source while their images retained that tail at one.
Thus [C894](../../claims/Yin_C_A0894_v1.md#decision-reviewed-stationary-metric) applies to the whole image with one similarity, including for nonseparable algebras.
I checked the passage from stationary translates to this group conclusion.
The translates step from \(w\) to \(hw\), and the return by \(u^{-1}\) takes \(A_{gu}\) to \(A_g\) by congruence.
For \(u=v_k,hv_k\) the residuals therefore refer to one fixed mean, and both returned metrics and their inverses are bounded in measure by the group tails.
[Stability in C872](../../claims/Yin_C_A0872_v1.md#stability-and-limits) identifies their limits, giving invariance under the generators.
The same group bound controls the two tails of every subgroup metric, as required for [directed unions in C873](../../claims/Yin_C_A0873_v1.md#directed-unions).
I used [R851](Yin_R_A0851_v1.md#finding) for the unchanged coverage of C894, including the common path, countable tests and source scope.

The [C868 argument](../../claims/Yin_C_A0868_v1.md#algebra-homomorphisms) is used only after extension, on \(B\) in case 1 and on \(\mathcal M\) in case 2.
The formula for a self-adjoint contraction averages a unitary and its inverse, whose images after conjugation are mutual adjoints.
Scaling and splitting into real and imaginary parts give boundedness and star preservation on this entire algebra.
Positivity on each matrix algebra follows by mapping squares, giving contractivity by the bound on \(X^*X\).

For two realizations, both continuous on the completion by the converse checked below, put \(T=S_2 S_1^{-1}\).
Then \(T\pi_1(u)=\pi_2(u)T\) for each unitary \(u\).
Taking the adjoint of the identity for \(u^{-1}\) gives \(\pi_1(u)T^*=T^*\pi_2(u)\).
Consequently \((I+T^*T)^{-1}\) commutes with \(\pi_1(u)\), and its spectral projections give the same commutation for the truncations of \(|T|\).
The polar factor is unitary because \(T\) has an affiliated inverse.
Cancelling \(|T|\) gives unitary equivalence on the unitary span, with no uniqueness assertion for \(S\).

### Normality and the estimates in every size

In case 2 fixed conjugation preserves measure convergence in both directions.
For a bounded positive increasing net the trace of the difference from its supremum tends to zero by normality, and the trace of the tail above \(s>0\) is at most that difference trace divided by \(s\).
The same reasoning applies to the image net and its own supremum, which exists by the bounded order estimate.
Uniqueness of measure limits identifies it with the image of the source supremum.
This checks normality for nets.

Conversely, faithfulness of \(\tau\) forces the decreasing joins of tails of any sequence of projections with summable traces to have infimum zero.
Normality of \(\rho\) rules out a fixed positive lower bound for their individual \(\rho\)-values.
Cutting a positive contraction at \(b>0\) costs at most \(b\) plus the projection bound at \(t/b\), proving \(\omega(t)\to0\) even for nonfaithful \(\rho\).
For a matrix projection the diagonal average is a positive contraction whose two traces are exactly the two normalized matrix traces.
There is no dependence on the matrix size in this comparison.

Normality passes to each finite amplification by testing increasing bounded nets on scalar column compressions.
The continuous calculus and monotone limits therefore identify the upper tails of bounded matrices with their images.
This gives measure continuity on bounded inputs, hence a star extension by truncation, agreeing with the conjugated extension by density.
Taking matrix corners and finite sums gives the entrywise extension at each fixed size.
For an affiliated matrix \(X\) with \(n\) columns, the tail projection of \(|X|\) above \(s\ge0\) is
\[
  1_{[0,(1+s^2)^{-1})}\big((I_n+X^*X)^{-1}\big).
\]
The bounded resolvent is carried to the corresponding bounded resolvent by the inverse identity.
This checks both the uniform tail comparison and the rectangular right support at \(s=0\).

The [C766 cuts](../../claims/Yin_C_A0766_v1.md#families-of-affiliated-matrices) work separately at each size with normalized rank.
Indeed \(XY-X_0Y_0=(X-X_0)Y+X_0(Y-Y_0)\) has normalized rank at most the sum of the two discarded normalized ranks.
The bounded product has norm at most the product of the cutoffs.
One cutoff can thus be arbitrarily small for a factor tending to zero once the other is fixed uniformly.
The two ampliated similarity factors have their original normalized tails, so this applies successively in either direction.
Together with complete contractivity in case 1 or the common modulus in case 2 this proves the varying-size test on the completion.
The scalar test follows by setting every size to one and gives continuity by the countable neighborhood bases.

### Support, closed range and isomorphisms

The null projections are killed by \(\pi\) by faithfulness of \(\sigma\).
Spectral support of a finite sum and normality then show their join is killed, and traciality makes this join invariant under all unitary conjugations.
It is \(I-z\), so the support identity gives \(\Phi(X)=0\) precisely when \(zX=0\) at size one.
For ranks the trace on the right support is the **summed** column trace against \(\rho\).
By the [affiliated columns in C837](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns), the image on columns is the full final support summand, using the relative inverse.
Right multiplication by a unit leaves this image unchanged.
Taking adjoints gives preservation of the initial support under left multiplication by a unit.
Polar decomposition equates the two summed traces for rectangular matrices, verifying (3) after similarity.

On \(z\mathcal M\), both \(\rho\) and \(\tau/\tau(z)\) are faithful normal tracial states, with \(\tau(z)>0\).
Interchanging them in the comparison reflects convergence there at all sizes.
The inverse on the image is additive and continuous, hence uniformly continuous for differences.
A convergent sequence in the image therefore lifts to a Cauchy sequence in the complete central summand, and its limit maps to the given limit.
This proves closedness since that summand has the entire image.
For \(z\ne I\), density gives a sequence from \(D\) tending to \(I-z\) and its images tend to zero.
Thus reflection fails already at size one, even if the kernel meets \(D\) trivially.

For a bijection of affiliated algebras \(z=I\), giving continuity of the inverse.
The bijective star extension has an algebraic star inverse.
Pulling back \(\|y\|^2 I-y^*y\) as a square gives \(x^*x\le\|y\|^2I\) for \(x=\widehat\pi^{-1}(y)\) and \(y\in\mathcal N\).
Thus the bounded restriction is onto, and the order isomorphism preserves bounded increasing suprema in both directions.

### Source scope

I found no unresolved mathematical dependency at the uses checked above.
I relied on the accepted finite-trace statements in FK86, §§1.2 and 1.4–1.5, pp. 271–272, and the [separability restriction](../literature/BHL21/Yin_U001.md#separability-in-the-applications) for the countable tests in C894.
I did not re-audit the original external proofs.
A possible overlap of the isomorphism corollary with work of Ayupov and Kudaybergenov on ring isomorphisms of measurable operators remains an attribution question outside the supplied sources.
I have not verified that identification or used it as an input.
This review makes no priority claim.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0896_v1.md#statement) | Both continuity equivalences, extension under those conditions, unitary uniqueness, matrix tests and reflection, kernel, ranks, closed range and affiliated algebra isomorphisms. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0896_v1.md#argument) | Whole argument and all named inputs at use, including arbitrary unitary groups, both source topologies, normality on nets, affiliated spectral projections, normalized convergence, summed rectangular ranks and the inverse on the central summand. |
