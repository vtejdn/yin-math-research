---
author: Yin
---

# Conditional expectation by spectral localization

## Finding

At 2026-12-20T02:58 UTC an isolated agent acting for Yin independently reviewed the entire [statement](../../claims/Yin_C_A0848_v1.md#statement) and [argument](../../claims/Yin_C_A0848_v1.md#argument) of the [initial revision](../../claims/Yin_C_A0848_v1.md#decision-initial) dated 2026-12-20T02:55.
The reviewer had no part in proof development and received the claim, its mathematical inputs and the [classical test](../../tasks/Yin_T_A0009_v1.md#flexible-milestones) for scope.
The reviewer examined the argument of C847 before consulting [R802 on that dependency](Yin_R_A0802_v1.md#finding) and received no proposer discussion, defense or earlier conclusion about C848.
The proof establishes (1)–(3) and their stated consequences.
This finding concerns the localization results within the classical test and leaves completion of A0009 outside its scope.

### Heat factors and insertions

I checked the [C847 argument](../../claims/Yin_C_A0847_v1.md#argument) for the heat kernel of the given self-adjoint coordinates.
The column lower bound gives Gaussian decay, and the nonnegative scalar difference in its metric derivative yields \(M_u(0)\le1\) by comparison with the limit at zero.
The word estimate holds simultaneously in \(y\), so the comparison of trace exponentials on \(1-e\) applies before integration.
Taking \(u\to\infty\) at fixed word cutoff and then increasing the cutoff leaves zero complementary mass because the common kernel reduces every generator and is exactly the abelian central summand.
On \(e\) scalar Gaussian integration gives mass \(e\) and uniform approximation of \(f\) on the compact joint spectrum, including for diffuse measures.

For fixed \(n\), any complementary heat factor has integrated trace norm \(t_i^{-d/2}(M_{st_i}(0)-\tau(e))\), since \(e\) commutes with \(Q_y\).
The remaining factors cost at most their operator norms, so every mixed term vanishes for fixed positive times, even for insertions crossing between the two corners.
In the surviving term the adjacent projections compress each insertion to \(eB_je\).
The empty product gives \(e\), and if \(e=0\) the complementary estimate disposes of the whole expression.

In (5) density of bounded elements and self-adjointness of left minus right multiplication identify the orthogonal complement with the common kernel.
Conjugation preserves the closed convex hull, hence fixes its unique vector of least norm.
Constancy of pairings with fixed vectors identifies that vector as the orthogonal projection.
The orbit averages stay in the operator norm ball of radius \(\|B\|\), whose weak-star compactness and normal trace pairings give a bounded representative of the limit.
It commutes with the generators by differentiation, so the projection agrees on bounded elements with the conditional expectation.

For (6) the integral of the squared left heat factor with normalization \(c_s\) is \((2a)^{-d/2}e\), giving \((2a)^{-d/2}\|D\|_2^2\) after multiplication by \(D^*\) and \(D\) and taking the trace.
The right factor contributes \((2b)^{-d/2}\tau(e)\) before the square root.
Thus the error estimate is uniform in \(s\) at fixed \(a,b>0\).
For a commutator the maximum of \(r e^{-sar^2}\) on \(r\ge0\) is \((2\exp(1)sa)^{-1/2}\), and the opposite heat factor costs \(b^{-d/2}\tau(e)\), with the reversed estimate for the second term.
One may therefore first approximate in \(L^2\) and then let \(s\) increase.
Successive replacements preserve the order of the expected insertions, which only need to commute with the heat factors.
Adjoint preservation and trace continuity give the asserted squared norm.

### Exponential and iteration

The simplex integral gives each ordered word with \(n\) insertions and \(m\) heat letters coefficient \(1/(n+m)!\).
Absolute convergence at fixed \(y,s\) justifies that expansion.
For the subsequent integrations the largest time is at least \(1/(n+1)\), even on the boundary.
This gives (4) for the integral of the trace norm, hence the summable bound after multiplication by the simplex volume \(1/n!\).
The interior limit suffices since the boundary has measure zero for \(n>0\), and the constant term uses the corner identity.
For finitely many complex parameters each degree has finitely many convergent coefficients and the majorant controls the tails on every larger polydisc.
The Cauchy formula therefore gives local uniform convergence of each mixed derivative in \(L^1\), in particular the stated first variation for \(f=1\).

For a single coordinate the scalar sum of the two squared differences from \(y\) is \(2(y-(x+x')/2)^2+(x-x')^2/2\).
Integration gives the multiplier \(\exp(-s(x-x')^2/4)\) for the commuting left and right actions.
Its strong limit projects onto their equality space, agreeing with (1) since \(L^2\) convergence implies \(L^1\) convergence here.
Every fixed positive scale has this same fixed space.
Strict positivity of all weights forces every individual deficit form to vanish at a fixed vector of the average.
The average has spectrum in \([0,1]\), so its powers converge strongly to the common fixed projection without any pairwise commutation requirement.
The orbit argument applies again to identify the expectation onto \(N'\cap\mathcal M\).
For inputs in \(N\) the bounded averages remain in \(N\) and pairing commutators with central elements gives the center-valued trace.

In a commutative ambient algebra all inputs are fixed.
For commuting matrices the orthogonal block decomposition retains precisely the common eigenspace compressions, with multiplicities allowed.
For a generating self-adjoint pair in \(M_2(\mathbb C)\), the generated algebra has zero abelian summand and scalar commutant, giving respectively zero and the normalized scalar trace.

### Source scope

I checked the [Anantharaman–Popa draft](../literature/AP18/readme.md#yin-edition) directly.
I accept [Theorem 9.1.2 and Remark 9.1.3](../../literature/pdf/AP18.pdf#page=146) for the unital relative commutants in the ambient algebra and in the nonzero corner.
Dividing the restricted trace by \(\tau(e)\) preserves both orthogonality and the trace-preservation condition.
The block formula and central trace agree with [§9.1.2, example (2)](../../literature/pdf/AP18.pdf#page=147) and [Proposition 9.1.6](../../literature/pdf/AP18.pdf#page=148).
The [minimum norm argument in §6.4](../../literature/pdf/AP18.pdf#page=99) concerns a factor and the full unitary group there.
The local proof checks the subgroup argument directly.
The joint continuous calculus uses [Appendix A.1](../../literature/pdf/AP18.pdf#page=317) for the abelian algebra generated by the commuting operators, without a cyclicity assumption.
These source checks cover the statements, projection construction and applicability, without a full audit of the external proofs.
I found no unresolved source issue affecting the claim.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0848_v1.md#statement) | All quantifiers and conclusions of (1)–(3), both topologies, derivative and trace consequences, and examples. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0848_v1.md#argument) | Entire proof including the complementary summand, (4)–(6), the ordered simplex expansion and both spectral limits. |
| [Finding](#finding) | [C847](../../claims/Yin_C_A0847_v1.md#decision-reviewed-joint-mass) | Gaussian bound, total and complementary heat mass and continuous inversion on the abelian summand. |
| [Finding](#finding) | [AP18](../../literature/pdf/AP18.pdf#page=146) | Trace-preserving expectation as orthogonal projection on bounded inputs, including after normalizing a nonzero corner. |
