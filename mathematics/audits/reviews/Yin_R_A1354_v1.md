---
author: Yin
---
# A spectral quantile for marked rank continuity

## Finding

At 2026-12-23T10:41 UTC I found the full statement and argument of [C1398 v1 through its initial decision](../../claims/Yin_C_A1398_v1.md#decision-initial) valid.
I performed the initial independent review for Yin as a separate agent with no role in developing the proof.
I read the fixed proposal and then the mathematical inputs at their invoked scopes, without development dialogue, author defenses or prior findings on the submission.

The number of input columns minus the nullity is the regular rank, and the torsion-free marked class contains every product required by C449.
The compactness argument of C447 applies for each fixed integral pattern since a torsion violation has a finite word witness.
For fixed \(l\) the moment integrand is at least \(1/2\) on \((0,u]\) once \(u\) is small enough.
Uniform convergence when nullity is continuous therefore controls the punctured mass.
There are finitely many patterns because integral coefficients of total absolute sum at most \(r\) require at most \(\lfloor r\rfloor\) labels, with bounded entries and sizes.
Right cosets preserve the regular spectral measure.
The identity of size one belongs to every test, and the normalized suprema lie in \([0,1]\) and decrease as \(u\) decreases.
This proves the forward quantile implications.

For a jump, the strict bound at each approximant is witnessed by a single moment below \(a\).
Adding its finite tests to the growing ball still gives a realizable pattern.
The recursive torsion-free quotient maps onto the marking, preserving all required inequalities, and C413 embeds it in a finitely presented torsion-free group which embeds in any \(U\) of the statement.
Thus each fixed moment agrees eventually with the limit moment while \(\nu(Y_i)<a\).
For fixed \(0<u<\sqrt D\), subtracting \(N(1-u^2/D)^l\) before taking the lower limit in \(i\), then increasing \(l\), gives the claimed lower bound on the closed interval including zero.

If the integral nullities on \(U\) are integers, \(d=\lfloor a\rfloor\) works even for \(d=0\) or \(\nu(Y_i)=d\).
Otherwise C1394 (2) at the trivial subgroup gives the injective stack on a finitely presented torsion-free group.
The two Schur eliminations give the bounded positive scalar with nullity \(\beta\).
In a finite direct power the kernel projection of the sum is the product of the independent kernel projections of trace \(\beta\), hence has trace \(\beta^h\).
The auxiliary system in C347 v3 uses only actual affiliated units and rational entries here.
Its kernel equality follows by block elimination independently of the sofic hypothesis of its Brown measure theorem.
Clearing denominators preserves that equality.
Taking \(\beta^h<\nu(Y(Q))-a\) makes the first multiple strictly above \(N-\nu(Y(Q))\) strictly below \(N-a\), even if the lower endpoint is zero.
This gives one fixed finite supplement.

The \(N\) fresh rows in C248 v2 leave nullity \(\max(0,\nu(Y_i)-d)=0\).
Their kernels cost at most \(N\) dimensions on the indicated sum of subspaces.
On the intersection the output norm is at most \(u\) times the input norm, so its intersection with the singular subspace above \(u\) is zero.
This proves (6) by dimension comparison, including the equality case of (5).
Only this comparison from C461 is needed, independently of its other failure hypotheses.
Finite products and the finitely many free cyclic extensions preserve finite presentation and torsion-freeness.

At \(t=2\) the complementary support of C560 has trace one, so the first reducing part copies the measure of \((A_i^*A_i)^2\) once.
The other part is injective by the positive scalar term for \(\lambda>0\), \(\lambda\ne1\), and the identity at \(\lambda=1\).
Thus any \(0<\epsilon<(\nu(Y(Q))-d)/n_{B_i}\) works with the fixed size here.
The tensor trace gives the product law for normalized measures, with no atom at zero.
For each fixed \(m\), the union of the \(m\) independent events at threshold \(u/R^{m-1}\) gives the stated lower bound for every \(u>0\).
Choosing \(m\) so that \(1-(1-\epsilon)^m>\alpha\) fixes size and coefficient bounds before \(u\) varies.
Taking the Gram matrix after lifting the stacked blocks and forming ordered products ensures formal positivity and identity augmentation, with the tensor evaluation on the commuting copies.
The direct power embeds in \(U\).
This proves the dichotomy, failure of condition 3 in the jump case, and the fixed template assertion even for the Gram restriction.
For the special universal group of C561 each finite-dimensional complex representation acts through augmentation.

Under failure of finitely presented integrality, C1396 at \(k=1\) allows \(1-p<\gamma<10^{-9}\), including when \(p=1\).
After C560 the copied tail at \(e^{-t}\) is at least \(a(t/2)^{-1+\gamma}\) for large \(t\).
Integrating \(p t^{p-1}\) up to \(-\log s\) and reversing the nonnegative integrals gives a lower bound proportional to the divergent integral of \(t^{p+\gamma-2}\) at infinity.
Estimate (3) gives decay in every bounded family and finite individual moments at \(1-10^{-9}<q<\min(p,1)\), since the integral near zero is bounded by the total mass times \(\int_0^1 q t^{q-1}\,dt\) and the tail is bounded by a constant times \(\int_1^\infty t^{q-p-1}\,dt\).
With continuity, integer ranks on the approximating tuples in \(U\) remain integers in the limit, and right cosets give the arbitrary-group conclusion.

I found no missing substantive source at the cited interfaces.
I used the established project results at the scopes below without reauditing the entire chains behind them or their external originals.
The review establishes the reductions and sufficient conditions, leaving the hypotheses of the tests and the underlying Task questions undecided.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1398_v1.md#statement) | All four conditions, dichotomy, fixed templates, Gram restriction, special universal group and both sufficient tests. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1398_v1.md#argument) | Whole proof including (1)–(6), the two supplement cases, amplification and the moment exponents. |
| [Finding](#finding) | [C449](../../claims/Yin_C_A0449_v1.md#decision-reviewed-products-with-the-limit) | Marked continuity for integral and complex rectangular matrices on a product-closed class. |
| [Finding](#finding) | [C447](../../claims/Yin_C_A0447_v1.md#word-tests-and-traces) | Compactness, finite tests and uniformity of decreasing moments for continuous limits. |
| [Finding](#finding) | [C561](../../claims/Yin_C_A0561_v1.md#decision-reviewed-linear-representations) | Finite patterns and the two-generator universal group with trivial linear images. |
| [Finding](#finding) | [C413](../../claims/Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | Recursive torsion-free quotients and embedding through a finitely presented torsion-free group. |
| [Finding](#finding) | [C1394](../../claims/Yin_C_A1394_v1.md#an-actual-half-projection) | Equation (2) and the first scalar formula for the trivial central subgroup, keeping finite presentation. |
| [Finding](#finding) | [C347 v3](../../claims/Yin_C_A0347_v3.md#an-actual-linear-system-and-its-spectral-comparison) | Rational block realization and equality at zero for actual inversions. |
| [Finding](#finding) | [C248 v2](../../claims/Yin_C_A0248_v2.md#removing-one-dimension-and-passing-to-a-scalar) | Formula (8) iterated with fresh cyclic factors down to zero. |
| [Finding](#finding) | [C461](../../claims/Yin_C_A0461_v1.md#any-jump-and-an-injective-matrix-of-determinant-zero) | Dimension loss and singular threshold comparison in (2). |
| [Finding](#finding) | [C560](../../claims/Yin_C_A0560_v1.md#decision-reviewed-identity-augmentation) | Size doubling, integral Gram realization, augmentation, injectivity, norm control and reducing spectral part. |
| [Finding](#finding) | [C1396](../../claims/Yin_C_A1396_v1.md#decision-reviewed-endpoint-circuits) | Equation (1) for the finitely presented torsion-free case throughout the open exponent range. |
