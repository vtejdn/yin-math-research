---
author: Yin
---

# Planar resolvent tails and similarity to a normal affiliated operator

## Finding

At 2026-12-20T12:00 UTC I independently reviewed the full [statement](../../claims/Yin_C_A0938_v1.md#statement) and [argument](../../claims/Yin_C_A0938_v1.md#argument) of [C938 v1 as registered at 2026-12-20T11:56 UTC](../../claims/Yin_C_A0938_v1.md#decision-initial).
I was a separate review agent for Yin with no role in proof development.
For this initial review I received the fixed claim, its mathematical inputs, the applicable rules and human requirements, and the contracts of [A0009](../../tasks/Yin_T_A0009_v1.md#contract), [A0004](../../tasks/Yin_T_A0004_v2.md#contract) and [A0005](../../tasks/Yin_T_A0005_v1.md#contract) for scope.
I checked the argument and the relevant dependency proofs before comparing findings on those dependencies.
I received no proposer discussion, defense or earlier review of C938.

The proof establishes all three equivalent conditions, the bounded single disk test and the recovery formula for every permitted similarity.
The uniqueness concerns the resulting Borel calculus.
The Brown measure conclusion concerns bounded inputs.
There is no assertion of a logarithmic moment, a rank quantization result or Task completion.

### Inverses, measurability and the area bound

The [support inverse in C837](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns) becomes a two-sided inverse for a square injective affiliated element because the two support traces agree and the trace is faithful.
For finitely many distinct eigenvalues, the interpolation polynomial at one of them kills all the other kernel modules and restricts to the identity on the chosen module.
The addition map on their direct sum is therefore injective, so polar decomposition bounds the sum of their traces by one.
For each positive integer \(m\), at most \(m\) kernels have trace at least \(1/m\).
This works for \(T,A,A^{-1}\), giving the three countability conclusions.

On the spectral cut \(|X_n-I|\le1/2\), the restriction of \(X_n\) is bounded below by \(1/2\), with closed image of the same trace dimension.
Its inverse there has norm at most two.
The [rank cuts of C766](../../claims/Yin_C_A0766_v1.md#families-of-affiliated-matrices) thus give boundedness in measure of the inverses near \(I\) and convergence by the inverse identity.
For the general case fixed products are continuous by the [FK86 finite trace interface](../literature/FK86/Yin_U001.md#measure-topology-interface).

The regularized modulus \(s/(1+s^2/k)\) increases to \(s\) and is bounded by \(\sqrt{k}/2\).
For fixed \(k\) the operator approximants are continuous in measure by the preceding inverse argument.
A difference bounded by \(\sqrt k\) has trace norm at most \(h\) plus \(\sqrt k\) times the trace of its singular tail above \(h\).
This proves trace norm continuity, hence separable range on the parameter set and strong measurability of the pointwise trace norm limit wherever finite.
The [clipping formula of C937](../../claims/Yin_C_A0937_v1.md#the-two-scales) is Lipschitz in trace norm since its test multipliers are contractions.
The negative right derivative in the threshold gives the strict upper tail, including at atoms.
Monotone convergence for the regularized moduli therefore gives measurability for the full operators.
A single finite \(B_j(V,t)\) bounds the integrated trace norm by \(t\,\mathrm{area}(V)+B_j(V,t)\), which suffices locally.

Polar decomposition gives the norm bound \(s/\sqrt{1+s^2}\le1\) for the products \(dS^{-1}\) and \(Se\) at the indicated singular values.
The weights themselves are injective contractions determined by \(S\) alone.
In either normal chart a spectral point contributes precisely a disk of area \(\pi/t^2\), up to a null set.
The spectral probability has mass one even for an unbounded normal inverse.
Multiplication on the two sides by contractions preserves the threshold bound on the clipped part and can only reduce the rank of the remainder.
This gives (2) for the same pair at every admissible shift.
Integrating from \(t\) to infinity gives the bound \(\pi/t\) for (1).

### Local moments and passage to the sphere

I checked [C937](../../claims/Yin_C_A0937_v1.md#statement) at both multiplication orders and at its measure and clipping estimates, also covered by [R895](Yin_R_A0895_v1.md#finding).
With \(B=A\) or \(A^{-1}\), the right coefficient is \(e^{-1}Be\), the left coefficient is \(dBd^{-1}\), and both polynomial terms are the constant \(de\).
Cutting the coefficient on the appropriate side first makes integration against the test derivative legitimate.
The constant integrates to zero, and equality on cuts of trace tending to one gives equality in the affiliated algebra.
Iteration on the scalar tests and cancellation of the weights after integration give both identities in (6).

In C937 the polynomial moments kill the exterior Cauchy transform of a bounded row relation, and a circle around each separate disk recovers that summand.
An injective common left multiplier reduces arbitrary rows to this case.
The resulting direct sum of row modules has dimension at most one, giving the integrated rank bound \(9\delta^2\) by averaging the translated lattices.
Trace pairing against the polar factor costs \(t\) times that rank plus the clipped remainder.
Writing \(q=tB_V(t)+t^{-1}\) along a sequence realizing the liminf, the choice \(\delta=\sqrt q/(3t)\) gives \(9\delta t+B_V(t)/\delta\le6\sqrt q\), including when the liminf is zero.
A weak limit of the positive mass bounds controls all smooth tests on the interior of the compact disk by uniform convergence of the smoothed tests through first derivatives.
In C938 the two cutoff supports can be placed inside separate compact disks with larger open disks for this estimate.
Neither the charts nor different disks require a common sequence.

In the overlap the factor \(-w^{-2}\) in the resolvent and \(-\bar w^{-2}\) in the test derivative multiply to the area factor \(|w|^{-4}\).
The \(de/w\) term integrates to zero against a test derivative supported in the overlap.
For the partition of unity the two terms containing \(Y_0\) cancel, while the integral of \(-\bar\partial\psi(w)/(\pi w)\) is \(\psi(0)=1\) by the inner circle limit.
This proves (7) with the stated sign and makes \(\Phi\) unital.

Weighting the two finite controlling measures by their nonnegative cutoffs gives the single finite measure \(\sigma\).
Regularity and smoothing yield density in \(L^1(\sigma)\), so domination extends \(\Lambda\) in trace norm.
Multiplication by the fixed inverses then gives convergence in measure for \(\Phi\), in particular along uniformly bounded pointwise convergent sequences.
On each compact chart support the approximations may use a fixed compact neighborhood, where coordinate powers are bounded.
Thus (6) passes to Borel tests there.
The vanishing coordinate at infinity gives \(\Phi(1_{\{\infty\}})A^{-1}=0\), and at the finite origin gives \(\Phi(1_{\{0\}})A=0\).
Both factors are units, so these images vanish even if the controlling measure charges those points.

### Separation and the spectral integral

For the disjoint disk tests, (6) makes both products equal to \(Xp(A)Y\).
The row \((d^{-1},Xd^{-1})\) and column \((e^{-1}Y,e^{-1})^{\mathsf t}\) give bounded injective multipliers \(a,b\) by the same singular value estimate as for the original weights.
In particular the two expressions
\[
  (ad^{-1})\Lambda(pf)(e^{-1}Yb),\qquad
  (aXd^{-1})\Lambda(pg)(e^{-1}b)
\]
have bounded outside factors and depend continuously in trace norm on the uniform restriction of \(p\) to the disks.
The map \(\zeta\mapsto(z\mapsto (\zeta-z)^{-1})\) is holomorphic on the exterior with values in the continuous functions on the two disks.
Its expansion at infinity converges uniformly, hence the two expressions agree there and throughout the connected exterior by scalarization.
Integration along a circle enclosing only the first disk, divided by \(2\pi i\), selects \(aXYb\) on the left and zero on the right.
Cancelling the units gives the claimed vanishing without integrating an unbounded product.

Disjoint compact sets have positive separation when both are nonempty, so finite partitions into sufficiently small disk pieces suffice.
After dropping the zero image at infinity, inner compact approximation of disjoint Borel sets and continuity of multiplication in measure give both zero products.
Using complements and the unit gives idempotence.
Finite refinement and uniform simple approximation now give multiplicativity on bounded Borel functions.

In [C896, case 1](../../claims/Yin_C_A0896_v1.md#two-completions) take the whole unital algebra of continuous functions on the sphere as both source and completion.
Finiteness of \(\sigma\) gives norm to measure continuity.
In particular scaling the unitary image by scalars tending to zero forces that group to be bounded in measure.
The [unitarization in C894](../../claims/Yin_C_A0894_v1.md#unitarization) applies to the whole group, and writing a self-adjoint contraction as the average of a unitary and its inverse gives the star representation.
This use agrees with [R853](Yin_R_A0853_v1.md#finding) and [R851](Yin_R_A0851_v1.md#finding).

Continuous approximations between zero and one to each Borel indicator give self-adjoint contractive images after conjugation.
A measure limit retains the norm bound since a positive trace spectral part above \(1+h\) would meet the cut of a sufficiently small difference at \(h\) nontrivially.
Adjoint continuity and idempotence give projections.
For disjoint sets the increasing partial sums converge strongly to their join and in measure by normality of the trace.
The scalar indicators converge in \(L^1(\sigma)\), identifying the join with the image of the union.
The resulting projection-valued measure is concentrated on the plane.
Its bounded Borel integrals agree with the conjugated map by uniform simple approximation.
For the normal coordinate integral \(N\) the disk projections increase to the identity, giving dense domain and affiliation.
By (6) the difference \(SAS^{-1}-N\) vanishes on each such right projection and has rank at most its complementary trace, hence vanishes.

### Independence and the bounded test

In the separated disk calculation the outer inverse power is defined only on its spectral corner.
Clipping \(pDq\) at \(K\) leaves a bounded contribution of norm at most \(K(r/R)^k\) after multiplication by the scaled powers.
The remainder has rank at most \(\tau(1_{(K,\infty)}(|pDq|))\), independent of \(k\).
First sending \(k\) to infinity and then \(K\) to infinity forces \(pDq=0\).
The same bounds with the inverse power on the left give the reverse off-diagonal vanishing.
As \(R\downarrow r\) the outer projections increase to the strict complement of the closed disk, preserving boundary atoms.
The two equations give intertwining on closed disks, then on all Borel sets by products, complements and monotone limits.
Taking \(D=S_1 S_2^{-1}\) proves (5) for any two normal representatives.
Uniformly bounded smooth cutoff approximations to bounded continuous functions, continuous approximations to open set indicators and Borel generation give uniqueness under the prescribed sequential continuity.

For (3) the weighted exterior bound is \(\|d\|\|e\|/(r-\|T\|)\).
It removes the exterior tail for all large thresholds, so translation by any \(|\lambda|>\|T\|\) gives the finite chart test along the original sequence.
Near the second origin the Neumann expansion uses bounded \(A\).
On the remaining annulus, clipping \(Y_0(1/w)\) at \(t\) bounds the retained sum by \(C_1+C_2t\).
The variational formula of C937 bounds the excess by the trace norm of the remainder.
The bounded area Jacobian and \((C_1+C_2t)/t=O(1)\) preserve the finite liminf along these changed thresholds.
The converse follows from (2) by translation and integration.

For bounded \(T\) the inner projection may be the identity because \(\|T^k\|\le\|T\|^k\).
The outer normal spectral projections therefore vanish above every \(r>\|T\|\) by invertibility of the intertwiner.
This proves the bound of [C870](../../claims/Yin_C_A0870_v1.md#an-affiliated-normal-image-of-a-bounded-element-is-bounded) directly.
Now [C869 (3)](../../claims/Yin_C_A0869_v1.md#intertwiners-and-corners) applies to the bounded pair \(T,STS^{-1}=N+\lambda I\) and the affiliated unit \(S\).
For a Borel set \(B\) this gives \(E_T(B)=S^{-1}1_{B-\lambda}(N)S=\Phi(1_{B-\lambda})\).
Polar decomposition on the image module preserves the spectral projection's trace as rank, yielding the Brown probability with the original tracial state.

### Sources and limits

I found no unresolved dependency or attribution at these uses.
I checked the support and cutoff arguments against [R791](Yin_R_A0791_v1.md#finding), [JZ19, Proposition 3.2](../literature/JZ19/Yin_U001.md#regular-closure-definitions) and [R718](Yin_R_A0718_v1.md#finding).
I used the recorded FK86 inspection of §§1.2 and 1.4–1.5 and the compactness and measure representation checks in R895.
For C869, the [CDSZ20 projection and compression identities](../literature/CDSZ20/Yin_U002.md#cdsz20-u002) make the complementary spectral modules restrict to those of the invariant graph of the intertwiner as in [R825](Yin_R_A0825_v1.md#finding).
The normal case uses the ordinary spectral measure of variation one in [C860](../../claims/Yin_C_A0860_v1.md#two-tests-on-the-regularized-inverse), also in each nonzero normalized corner.
The earlier boundedness result checked in [R826](Yin_R_A0826_v1.md#finding) serves as a comparison.
I used ordinary spectral integration, scalar complex analysis and Bochner integration at the steps above and did not re-audit the original external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0938_v1.md#statement) | All quantifiers of the equivalence in both charts, the bounded single disk test, recovery and uniqueness of the Borel calculus, translated idempotents and Brown probability for bounded inputs. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0938_v1.md#argument) | Whole argument including exceptional parameters, trace norm measurability, area constants and liminf, both moments and overlap, separation with affiliated factors, projection measure, unbounded intertwiners, bounded specialization and named inputs at use. |
