---
author: Yin
---

# Independent review of the comparison of noncommuting cyclic fractions

## Finding

At 2026-12-29T04:52 UTC I found both comparisons and the stated scaling consequences valid in [C2248 v1](../../claims/Yin_C_A2248_v1.md#statement) through the [initial decision](../../claims/Yin_C_A2248_v1.md#decision-initial) of 2026-12-29T04:49 UTC, Git blob b830a516ec436d8b31978d7ee6bfb70de03e4fd4.
I reviewed the whole proof as a separate agent who took no part in its development.
I read the fixed proposal, the relevant portions of C2246 v1 and HK26 U001, and the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) for scope.
I received no development discussion, author defenses or prior review findings.

### Cyclic division and separation

Positive height implies infinite order.
Two nontrivial intersections with one infinite cyclic subgroup have a nontrivial intersection there, so each finite class has a common power that can be oriented positively.
Collecting terms at these common powers changes numerators by finite translations and sums, preserving both the support condition and (1) with a common smaller exponent if needed.
Conjugating powers changes their heights by at most \(2D\), so moving a label across a denominator preserves the height of its generator.

For the chosen representatives, \(\phi(xk^n)=n\phi(k)+O(1)\) uniformly in \(x,n\).
The exponential weight gives uniform convergence in the coset Hilbert space on smaller closed annuli, including approximation by finite truncations in both indices.
Removing a zero of the vector at \(\beta^{-1}\) preserves this analyticity, hence an exponential weight by the two Laurent coefficient estimates.
Each coordinate has only finitely many negative powers and the removable zero allows expansion of the quotient from inside the circle.
Its coefficients are therefore the formal geometric product, which has finite support below every height by convolution.
Multiplication back by \(1-\beta k\) in \(L^2\) identifies the affiliated quotient as well.

For a pole of maximal order \(R\), each scaled summand for the same generator on the chosen coset is bounded by a constant times \((1+|l|)^{R-1}|a_{j,xk^l}|\), a summable sequence.
For distinct cyclic classes put \(d=m-n\phi(k)/\phi(k_j)\).
The scaled summands are bounded by \(C(1+|d|)^{R-1}e^{-c|d|}\), with uniformly summable tails for every translate of the integer lattice.
Within a fixed window the labels escape finite sets because a repetition at different \(n\) gives a nontrivial common power.
This proves the required vanishing before Cesàro averaging, which isolates exactly the selected phase, also for \(R=1\).

On the operator side the map stacking \(q_jp\) on the range of \(p\) has kernel projection \(P\) there and range projection of trace at most \(\sum_{j\ne i}\tau(q_j)\).
Thus the loss \(\tau(p-P)=O(\delta\epsilon)\) holds without commutativity.
Right multiplication by a subprojection of \(p\) contracts the \(L^2\) norm after restriction to \(p\).
By (6) the squared scaled norm on \(p\) is bounded below by a positive constant since \(\tau(p)\asymp\epsilon\) and the numerator is continuous and nonzero at the pole.
Uniform approximation with error \(\gamma\) costs \(O(\gamma)\) in scaled norm, and the fixed approximant loses \(O(\|b\|\sqrt\delta)\) on \(p-P\).
Choosing the approximant before \(\delta\) keeps the lower bound positive.

The inverse powers for other phases on this generator stay uniformly bounded on \(p\).
For different cyclic classes the bounded functions \(|f_j|^2\) and \(p\) at each fixed cutoff have orthogonal centered Fourier expansions, giving (8).
For fixed \(\delta\) this supplies the additional factor \(\epsilon^{1/2}\) for each fixed competing approximant.
The scaled error is \(O_\delta(\gamma'\epsilon^{R-r_j})\), so taking \(\epsilon\) to zero before \(\gamma'\) also treats competitors of maximal order.
The regular part vanishes in scaled norm, ruling out cancellation in the affiliated algebra.

### Common values and scaling

The preliminary powering multiplies both sides of each equation on the left by the same geometric polynomial power and leaves the quotient unchanged.
For simultaneous right Følner sets, intersecting the finitely many translated interior subspaces loses only \(o(|F|)\) dimensions.
For nonzero affiliated \(Z\), a nonzero bounded right truncation \(y\) gives rank at least \(|F|\|y\|_2^2/\|y\|^2\) for \(a\mapsto ay\) on \(\mathbb C F\), and \(aZ=0\) implies \(ay=0\).
For a nonzero series, disjoint \(sB\) give rank at least \(|F|/|B|^2\) since any collision at \(s x_0\) with \(\phi(t)\ge\phi(s)\) requires \(\phi(x)\le v+2D\) in \(t x=s x_0\).
Neither map can kill all the common multiples along the sequence, so testing the cleared differences entrywise suffices in both directions.

In the other case, a spectral value of the average of modulus one would give approximate eigenvectors by the exterior resolvent estimate.
The sum of squared deviations of the individual summands tends to zero, and the squared moduli of the vectors give almost invariant probability densities.
Integration over their finite positive superlevel sets and inversion would give the excluded simultaneous right ratios.
Thus the spectral radius is strictly below one.
The interpolation equations impose the zero of order at least \(p_i\) at one with an \(O(1/N)\) perturbation, including the trivial correction for \(p_i=1\).
A fixed strictly contracting power persists under that perturbation, also on the copies of the regular representation of \(L\) in \(\ell^2(G)\).

The positive powers in the interpolation and the increased generator heights give the linear support bounds on \(S^n\).
For \(t>6D\) and \(n\le t/(3C)\), multiplying a label of height at most \(Cn\) and at least zero by one of absolute height at most \(t/2\) cannot reach \(|\phi|>t\).
Summability of the operator norms controls the remaining input tail, and larger \(n\) give an exponentially small norm tail directly.
Summing over unit height intervals recovers (1) with a smaller exponent.
Coefficientwise finiteness identifies this \(L^2\) limit with the formal product.
The forced candidate for \(Z\) therefore gives residuals of type (2) with matching coefficients, and simultaneous vanishing is sufficient as each \(A_i\) is invertible.

Both orders in (5) fit (3), including a zero scalar multiplier.
For Laurent denominators the monomial is invertible and one can choose a common multiple of the root orders and an exponent at least the largest multiplicity.
I checked C2246's formal coefficient count and upper tests at their uses here.
For \(0<|\lambda|\ne1\) the transferred identity and nonvanishing of every mixed positive power suffice for (8) there.
The algebraicity and exponential conclusion (9) use roots of unity for both denominators, so the rewritten unbounded powers move labels without adding scalar factors.
Under condition 1 or 2, (16) there preserves nonvanishing on left multiplication by \(P\) and bounds height growth by \(Kn\) above \(v(Q^m)\), contradicting the lower bound for fixed sufficiently large \(m\) and then large \(n\).
Without such an extra hypothesis the first comparison and (5) at \(\lambda=0\) transfer nonvanishing of the first two powers of an affiliated unit, with no inference here for all higher powers.

The recorded HK26 locations support the defect and support conventions, and the finiteness argument extends unchanged to complex coefficients.
I found no missing substantive source input in this scope.
I relied on the cited source unit for those conventions and did not recheck the original publication.
This finding covers the intermediate comparison and its stated applications only.
It gives no decision on the determinant questions in A0006.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2248_v1.md#statement) | Both comparisons for the specified coefficients and finite matrices, the Laurent extension, and the scaling consequences with their nonvanishing hypotheses. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2248_v1.md#argument) | Full proof including vector division, both pole tests, common left multiples, spectral contraction, weighted convergence and the residual equations. |
| [Finding](#finding) | [HK26, Yin U001](../literature/HK26/Yin_U001.md#hk26-u001) | Homogeneity, defect and Novikov support and convolution conventions with the complex coefficient extension. |
| [Finding](#finding) | [C2246 v1](../../claims/Yin_C_A2246_v1.md#decision-reviewed-series-identities) | Two evaluation conventions, formal hypotheses and deductions for (8), (9) and the upper bound (16) under conditions 1 and 2. |
