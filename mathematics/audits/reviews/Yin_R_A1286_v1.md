---
author: Yin
---

# Products over two intermediate subgroups and losses on double cosets

## Finding

At 2026-12-23T00:12 UTC I independently checked the entire statement and argument of [C1333 v1 as submitted at 2026-12-23T00:09 UTC](../../claims/Yin_C_A1333_v1.md#decision-initial) for Yin.
I was an isolated agent outside proof development.
I received the fixed claim, the applicable rules and a remit to inspect its mathematical inputs and the [A0006 contract](../../tasks/Yin_T_A0006_v2.md#contract) at the scope of use.
I read the claim first and then those inputs, without proposer discussion, defenses or prior findings on this claim.

**Mathematical finding.**
The argument establishes (6) and all the consequences stated for injective parts, using [C1332 v1 (4)–(6)](../../claims/Yin_C_A1332_v1.md#a-conditional-comparison) for the loss estimate.
I found no gap in the deduction.
C1332 was an open fixed input at assignment.
I checked the estimates used here, leaving its separate assessment to its own review.
The conclusion is conditional on the product relation and supplies no example resolving A0006.

The sum over the \(n\) identity columns of the spectral second moments of \(|A|\) is \(n\|A\|_2^2\).
Thus each column is in the domain, as are its right translates.
The assumed bound on finite subgroup columns and closedness extend the restriction to the full subgroup Hilbert space.
Clipping the modulus decreases each squared norm and gives convergence on these columns, hence strong convergence of the uniformly bounded restrictions.
The compressed forms converge weakly for every bounded \(D\), retaining membership in the subgroup matrix algebra and positivity for positive \(D\).
The same reasoning applies to \(B\).

Condition (2) implies (4) since \(P,K_{00}\subset H_0\) and \(Q,K_{00}\subset V_0\).
For \(g,g'\in V_1\) a collision of the enlarged supports forces \(kg(g')^{-1}(k')^{-1}\in P^{-1}K_{00}P\cap V_1\) for \(k,k'\in K_{10}\).
Thus \(g(g')^{-1}\in K_{10}\).
The distinct ranges lie in mutually orthogonal coordinate spaces reducing the left \(K_{00}\) action.
This gives a contractive sum on finite coset sums, hence actual multiplication on all of \(\ell^2(V_1)^n\) by closedness.
Each diagonal compression identifies with \(S(D)\) since \(k_{00}=\alpha_0h_0\) and \(k_{10}=\alpha_0h_1=\beta_1v_0\).
On \(K_{11}\), the image of \(B_1\) lies in this domain, giving \(T(S(D))\).
For \(B_0\) the second inclusion gives orthogonality over \(K_{01}=\beta_0v_1(K)=\alpha_1h_0(K)\) in \(H_1\), giving \(S(T(D))\) after \(A_1\).
Both natural products are defined on every common input column there, so their closures agree with the compositions there.
The scalar in the compressed forms is \(|\lambda|^2\).
This also works for trivial \(K\) and requires no injectivity for (6).

For a selected part, right invariance gives \(F_{A'}=pF_A\) first on finite columns and then by closedness.
Left invariance makes the two components orthogonal after \(h_0(D)^{1/2}\).
Summing over the columns of \(b\) and dividing by \(n\) gives precisely C1332 (4), also for an unbounded part.
The \(B'\) comparison uses \(v_0,v_1\) in its own tracial algebra.
For injective whole factors the restrictions are injective, so the positive compressions of injective positive inputs have zero kernel.

For \(|\lambda|>1\) we have \(ST=e^{-2d}TS\) with \(d=|\log|\lambda||\), and for \(|\lambda|<1\) the order reverses.
In the [loss argument](../../claims/Yin_C_A1332_v1.md#argument) the test \(b=(S(D)+e^{-2R}I)^{-1/2}\) is bounded at fixed \(R\).
Trace square convergence justifies its use in the tangent estimate.
The Gram comparison with the modulus clipped at one and monotonicity in (7) of C1332 then give \(c_R(S)\le L_R(A')+\tfrac12\log(1+e^{-2R})\), and likewise for \(T\).
For injective parts the two losses are \(o(R)\) by bounded convergence.
Consequently the ceiling errors in the rectangle estimate are \(o(R)\), giving \(d/4\) in (7) of C1333.
The positive lower bound and sublinearity force each loss to diverge.
The other whole factor is always available to pair with a single part, and one invertible coefficient times a translation has bounded inverse.

For an injective part \(X\) in the rational regular closure, the fixed integral test \(B_y\) of [C516 v1 (1)](../../claims/Yin_C_A0516_v1.md#a-single-graph-for-both-tails) satisfies
\[
 n L_R(X)
 =\int_0^R n_X((0,e^{-s}])\,ds
 \le \int_0^R n_{B_y}((0,e^{-s}])\,ds .
\]
Here \(n_X\) uses summed trace, injectivity removes the kernel, and the test cutoff in C516 is at most \(e^{-s}\).
Zero padding preserves the positive counts.
The two tests thus retain both divergences and a positive linear product bound.

**Source scope.**
In the right coset decomposition of [C373 v3](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients), subgroup operators act by identical copies, including for spectral truncations, independently of the division ring hypothesis of that claim.
For bounded operators the compression on group labels is the Fourier projection in [AP18, Theorem 9.1.2 and Remark 9.1.3](../literature/AP18/readme.md#expectation-as-orthogonal-projection), applicable to the unital matrix inclusions with faithful normal normalized traces.
C516 uses the actual [regular closure](../literature/JZ19/Yin_U001.md#regular-closure-definitions), so its finite graph can be cleared of rational denominators before forming the test.
I reused these source inspections without a new audit of the originals.
[C1327](../../claims/Yin_C_A1327_v1.md#two-products-with-given-marginal-laws) gives context only.
I found no missing source at the checked uses.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1333 v1 statement](../../claims/Yin_C_A1333_v1.md#statement) | All hypotheses and conclusions (1)–(7), every injective pair, the single part obstruction and both integral tests. |
| [Finding](#finding) | [C1333 v1 argument](../../claims/Yin_C_A1333_v1.md#argument) | Whole proof including unbounded restrictions, both product domains, the two support conditions, trace comparisons and the named dependencies at use. |
