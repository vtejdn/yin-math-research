---
author: Yin
---

# Rank pullback and comparison over a fixed base rank

## Finding

At 2026-12-20T21:53 UTC I independently reviewed the full statement and argument of [C1040 v1](../../claims/Yin_C_A1040_v1.md#statement) as registered at 2026-12-20T21:50 UTC.
I was the isolated reviewing agent and took no part in developing the proof.
I received the fixed claim, its mathematical inputs, the applicable rules and the human requirements, with the [A0009 contract](../../tasks/Yin_T_A0009_v1.md#contract) available for scope.
I received no proposer discussion, defense or earlier review conclusion for this claim.

The argument proves the closed face criterion, both affine order isomorphisms, the difference and approximation formulas and the additive rank group assertions.
I found no missing mathematical step.
The coproduct allows any map \(R\to T\).
In the tensor specialization I read the structure map as \(a\mapsto a\otimes 1\) and restriction as pullback along \((R\to E)\otimes_k\mathrm{id}_B\), as used in the proof.
This concerns the algebraic rank spectrum and amalgamation in A0009 and leaves its completion criteria outside the review.

### Equations and the image of pullback

The tensor identity gives the required finite relation even for a noninjective epimorphism.
Indeed, for the free presentation \(F\to D\) in the claim, right exactness identifies the kernel after tensoring with the image of \(D\otimes_R\ker(F\to D)\).
In \(D\otimes_R F\) the coefficients of the free symbols in the resulting finite sum are precisely those of \(1\otimes[a]-a\otimes[1]\).
Thus the equations force the claimed output on each left \(D\)-module, and \(v_b=bx\) gives witnesses for every input, including when the two distinguished symbols coincide.
Fresh witnesses for the entries of a matrix give simultaneous graphs, so projection retains precisely the required tuples.

For two translations \(V,W\) with \(V\subseteq W\) only on \(D\)-modules, (1) gives \(d_u(V)=d_u(V\cap W)\le d_u(W)\).
This checks independence of translation in both directions and transfers monotonicity.
The formulas for products, projections and their kernels can then be translated by those operations on the original formulas.
Base matrix image formulas translate to themselves, so the resulting rank restricts to \(u\).
The two projections of a restricted graph give the dimension of the image as the domain dimension less the kernel dimension.
For \(XY\) this bounds the rank by that of \(Y\), while inclusion in the image of \(X\) supplies the other bound.
The upper triangular projection has the whole lower diagonal image as range and contains the upper diagonal image in its kernel.
Products give block additivity and the full and zero formulas give normalization.
For any extending rank, base change preserves every translated dimension by C982, which gives necessity and forces all matrix values.
The rank axioms are closed conditions in the product of the compact intervals bounded by matrix sizes.
Each difference \(d_u(W)-d_u(V)\) in (1) is continuous affine and nonnegative, so the common zero set is a closed face, possibly empty.
Compactness and continuity of restriction give the homeomorphism.

### Existence, comparison and the tensor specialization

I checked [C982's argument](../../claims/Yin_C_A0982_v1.md#argument) at both uses.
In the universal module for a formula, lifting witnesses and eliminating the resulting row combinations proves invariance under conjunction with an implied formula.
The projected dimension and kernel dimension cancel the intermediate witness rank, giving (2) of C982.
For existence of a common rank the two maps from \(R\) have exactly the same pulled back rank \(u\).
For a new assignment, the gain in test dimension is bounded by the gain in the changed block, with equality for the full additional coordinates.
Imposing a derived scalar row drops both the test dimension and the image dimension in the deriving block by the same amount, while other image dimensions cannot increase.
On the quotient of word rows by finite scalar consequences the factor actions agree on \(R\), so equality in the coproduct makes the computed outputs interchangeable by finite derivations.
Projection of tests and their kernels gives the triangular bound, products of tests give direct sums, and identifying the intermediate coordinates of a product costs at most their number.
Extension of zero-output tests by zero gives the other product bound.
The single-block formula recovers each prescribed rank.
These checks require neither injectivity nor the regular base of the predecessor construction.

Elimination of the \(b\) unit triangular assignment columns contributes \(b\) to the rank.
On \(\ker C_0\) the appended rows have image exactly \((Z_D+Z_T)L^n\) on each coproduct module \(L\), where \(n\) is the common column count of \(Z_D,Z_T\).
Any extra choices of hidden witnesses give the same output for a fixed input.
Applying C982 (2) with the full tuple of variables in \(\ker C_0\) gives the difference \(\rho(W)-u(C_0)\) before the assignment cost is removed.
Thus the subtracted matrix is \(C_0\oplus I_b\), also for \(b=0\).
All choices use the expression and the maps alone.

For a fixed \(r\), if there are \(N\) occurrences of coefficients from \(E\) across the word expansions, errors below \(\varepsilon/(N+1)\) suffice.
Telescoping, the product bounds and summation over matrix entries bound the rank error by \(\varepsilon\) for every common rank.
The same estimates give continuity of the ring operations and of each matrix rank for the completion example.
The subtracted value is fixed throughout the fiber, so comparison on \(T\) passes to each approximant and then to every matrix.
This proves uniqueness and reflection of order.
Restriction is continuous, affine and order preserving, and both fibers are closed in compact Hausdorff spaces.
For the groups generated by all finite matrix values this gives
\[
 G_\rho\subseteq G_{\widehat\rho}\subseteq\overline{G_\rho},
\]
since every \(u(C)\) is a value of \(\rho\).
The upper inclusion lands in \(G_\rho\) itself for the identity extension by exactness, or for a discrete group by closedness.

Scalar rank-zero elements form a two-sided ideal by subadditivity and the product bounds.
The entrywise estimate makes the quotient rank well defined and faithful.
Conjugation changes the upper right entry by \(b'g(a)-g(a)b'\), which vanishes on \(R\) by the canonical tensor maps and hence on \(D\) by epicity.
The commutator with any image from \(E\) has rank bounded by twice an arbitrarily small approximation error.
The resulting commuting maps into the quotient agree on \(k\) and hence induce the tensor map with the required restrictions.
The coproduct maps onto the tensor product since the images contain both generating factors.
Lifting arbitrary matrices therefore tests order and equality, and lifting the same finite expressions preserves the exact difference formula.

### Sources

I checked the cited source records and the relevant statements in the originals.
[Jaikin-Zapirain, Proposition 4.1](../literature/JZ19/Yin_U001.md#epic-rank-linearization) on p. 480 of the journal edition gives the multiplication isomorphism for every ring epimorphism.
I accept this input at statement level without re-auditing the cited proof in Stenström.
Proposition 5.11 on pp. 489–491 gives the scalar difference for an epic inclusion into a regular algebra, and Corollary 6.2 on p. 492 gives the rectangular version for a \(*\)-regular closure.
[Li, Theorems 8.1 and 8.2](../literature/Li21/readme.md#yin-on-ring-epimorphisms) on pp. 25–26 of arXiv v2 give injectivity and the extended map rank image test.
These comparisons supply the stated attribution and carry no additional proof obligation for the local finite equations.
I found no outstanding source issue at these uses.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1040_v1.md#statement) | All hypotheses and conclusions of (1)–(3), both products, uniformity at fixed rank and additive rank groups. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1040_v1.md#argument) | Entire proof from finite graph systems to the faithful quotient and matrix lifts. |
| [Finding](#finding) | [C982 statement](../../claims/Yin_C_A0982_v1.md#statement) | Projected equations, image formula and existence of a common rank over arbitrary ring maps. |
| [Finding](#finding) | [C982 argument](../../claims/Yin_C_A0982_v1.md#argument) | Dimension calculus, computation rules, independence, rank axioms and restriction to the factors. |
| [Finding](#finding) | [C820](../../claims/Yin_C_A0820_v1.md#independence-of-the-computation) | Formal word argument used in C982. |
| [Finding](#finding) | [Rank conventions](../literature/JZLA20/Yin_U001.md#rank-and-closures) | Normalized Sylvester matrix rank axioms used in C982. |
| [Finding](#finding) | [JZ19](../literature/JZ19/Yin_U001.md#epic-rank-linearization) | Proposition 4.1 as input and Proposition 5.11 and Corollary 6.2 as comparisons. |
| [Finding](#finding) | [Li21](../literature/Li21/readme.md#yin-on-ring-epimorphisms) | Theorems 8.1 and 8.2 as comparisons for general epimorphisms. |
