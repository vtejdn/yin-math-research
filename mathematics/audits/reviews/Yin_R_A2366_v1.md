---
author: Yin
---

# Matrix size and division points on a free algebra with two generators

## Finding

At 2026-12-29T17:39 UTC I independently reviewed for Yin the entire [statement](../../claims/Yin_C_A2398_v1.md#statement) and [argument](../../claims/Yin_C_A2398_v1.md#argument) of C2398 v1.
The reviewed working file had Git object ID `9d89d88ef187cf245aa3c47fc80b656c3f5b3480`.
I worked in an isolated agent context outside proof development.
I received the fixed Claim, the Task scope, applicable rules and mathematical inputs without development discussion, author defenses or a previous verdict on this Claim.
I formed my findings before consulting the reviews of the dependencies cited below.

**The argument proves the one-loop extension principle and all four assertions about the family of ranks.**
In particular, at each cutoff \(N\) the division point \(g\) and a faithful extreme rank outside the closed convex hull of division points can agree on every matrix of greatest rank at most \(N\).
This checks a limitation of finite matrix tests in the base ring comparison of [A0009 v6](../../tasks/Yin_T_A0009_v6.md#contract).
It gives no completion judgment for the Task.

### Extension and the polynomial edge

Over \(k[t]\), whenever a pivot fails to divide an entry in its row or column, division with remainder and an exchange reduce the pivot degree.
Once the pivot divides those entries its row and column can be cleared.
Iteration gives diagonal form, so counting nonzero entries bounds every normalized rank by fraction field rank.
All ranks agree on \(k\) by elimination.
Thus C982 gives an integral greatest rank \(g\) on the coproduct, since every competitor is bounded by the greatest extension of its own factor ranks and then by the extension of the two greatest factor ranks.

The full square pivots in C814 satisfy both identity rank conditions for localization.
Eliminating a full denominator in C844's border subtracts its size, so integrality persists in the faithful quotient and every nonzero scalar there is invertible at an integral rank.
For inversion of \(x\) alone, sums and products of fractions have block triangular denominators with full diagonal blocks whenever \(x\) has rank one.
Mapping into the full localization gives existence, and the same border over the original ring works for every such rank, giving uniqueness and preserving comparison.

With the specified orientation C983 gives \(x b x^{-1}=u\).
In (4) the outgoing contribution is therefore \(A C(u)\) and the incoming one is \(D C(b)\).
Domination on the two letters and the polynomial bound above force both edge restrictions to be fraction field rank.
For an edge formula, clearing basis denominators preserves its solution space over \(k(t)\).
The formula, the polynomial image and their intersection consequently have equal dimensions there and, by C982, at either endpoint.
For nested formulas of equal dimension the image and kernel identity preserves equality of image dimensions, and the sum identity of C2393 v2 preserves equality on adding any other formula.
Passing through the intersection thus justifies the substitution in the vertex sum even for a nonintegral vertex rank.
The two ends use separate variables, so this sum has precisely the concatenated rank in (4), including the zero trial.

### Extreme extensions

For \(r:=\min(h,s)>0\), selecting \(r\) independent rows of \(C(u)\) gives a nonvanishing minor of order \(r\) with indeterminates in the positions of \(Y\).
Each determinant term uses distinct rows of \(Y\), hence its monomial is squarefree.
After collecting over \(k(u)\), distinct monomials yield distinct powers of the second independent variable, in every characteristic.
This verifies the adaptation of C988 for one fixed \(Y\) and all polynomial trials.
Domination gives rank \(r\) at the vertex, while \(T_l\) on the image of \(C(b)\) loses at most \(d-l\sigma(T)\) of its dimension \(s\) to the kernel.
The two images occupy complementary output blocks.
The trial defect is therefore nonpositive for \(s\le h\) and at most \(d-l\sigma(T)-h\) otherwise.
Together with the two upper bounds this gives (5).

For a component rank \(\tau\), equality in the column bound forces \(q-\tau(T)\le h/l\), and equality in the stacking bound forces \(q-\tau(T)\ge h/l\).
Each equality at the average persists in both components by nonnegativity of the affine slack.
All positive rational thresholds, including both inequalities at a tie, determine the nullity even at zero.
Zero columns have fixed rank.
Greatestness now compares both components to their average on the whole loop ring and forces equality.

### Agreement below the first discrepancy

Each suffix assignment has a unit pivot and multiplies an earlier coordinate by just one letter, so the coefficient of \(x\) is constant.
The auxiliary triangular block survives at \(x=0\), giving \(\dim\ker P(u)\le q\) regardless of word lengths.
In (7) the identity leaf imposes the same vertex rank and permits the full trial since the gain in image dimension is bounded by the gain in trial dimension.
The equations \(y_a-y=0\) eliminate \(jl\) pivots and leave \(L\).
In the vertex sum the outgoing spaces contribute \(O'\) in the top row block, while the incoming spaces occupy their separate lower blocks.
Their dimensions cancel the loop trial dimensions.
The leaf image modulo this sum has dimension
\[
 l-\dim_F\left(P(u)^{-1}O'\cap\bigcap_a V_a(v_a)\right).
\]
Replacing the \(V_a\) by their sum preserves \(O'\) and enlarges every incoming space.
This proves (7) with a single common trial, with a maximum since the possible defects are bounded integers.

A positive final defect permits at most \(q-1\) strict drops from \(D\), since \(\dim D\le\dim O+q\).
With \(j\ge q\), a step with no drop occurs even at \(j=q\).
The preceding intersection has a basis over the field of the earlier variables and \(u\).
Polynomial annihilating rows for \(V\) evaluated at the fresh \(v_a\) kill that basis coefficient by coefficient.
The common kernel of the coefficient rows over \(k\) is \(V_0\).
Thus \(D\cap\operatorname{span}(V_0)\) already has dimension greater than \(\dim O\) over \(k(u)\), by scalar extension to \(F\).

Elimination over \(k(u)\) retains these dimensions on extending to right spaces over the division stalk of \(g\).
Left multiplication by \(x\) preserves the right span of \(V_0\) because its generators have entries in \(k\).
No commutation with \(k(u)\) is required.
Both terms of \(L\) then map the larger space into the extension of \(O\), contradicting fullness.
Independent columns followed by independent rows in the division stalk give a full square of order \(g(M)\) in any matrix of positive rank.
Restriction to that square and maximality give (6), with rank zero forced by maximality alone.

### Witnesses and the common vertex

Conjugating the first coordinate projection by the \((i+j)\)-th power of the cyclic shift gives the projection indexed by \(i+j\) modulo \(m\), starting from zero.
For each coordinate, each row and column then has exactly one nonzero entry.
This gives normalized block rank \(m\).
In the division realization of the graph rank, \(u^n s_a u^{-n}=s_a(v_a u^{-1})^n\) since \(u,v_a\) commute.
The resulting factorization through \(j\) columns and the full submatrices of order \(\min(m,j)\) give the asserted Hankel ranks.
In the Laurent evaluation the indeterminate at each subscript identifies the letter there and the shift exponent identifies the word length, proving scalar faithfulness over any field.

Identifying the \(v_a\) preserves vanishing of every minor and leaves each edge rank unchanged, exactly the hypothesis for C983's comparison.
The two diagonal evaluations after identification interchange independent variables, hence induce the same matrix rank.
The exchange matrices implement the loop relations, and their weighted sum is invertible since the sum of the independent \(c_a\) is nonzero even in positive characteristic.
Comparison passes through inversion of \(x\) by the border calculation, also for \(g\) by maximality.
Thus every \(\sigma_j\) has the required domination on \(u,b\).

The relation eliminates \(b\) as \(x^{-1}ux\), identifying the loop ring with the localization.
Rank one at \(x\) persists in convex components, which extend uniquely, so extremality survives restriction.
The countable average of the extended ranks converges on each matrix by the size bound and competes at exactly the prescribed vertex rank.
The two bounds on \(r_\mu\) now give faithfulness, (3) and \(r_{\delta_\infty}=g\).
In (8), \(xb^{j'}=u^{j'}x\) gives the displayed order of the factors, and the outside diagonals are full since \(u,x\) have rank one.
The middle matrix thus determines the rank from the vertex alone, giving (2) also at \(m=1\) with the empty predecessor.

### Topology, division points and sources

Removing the right factor \(xI_s\) from the second column block in (9) leaves \(P(u)(x^{-1}I_d)C(u)\).
Eliminating \(xI_d\) in the stated border gives this block with the correct sign because the lower left block is \(-P(u)\).
The border has \(p+d\) rows, bounding its greatest rank uniformly over all degrees of \(C\).
Consequently (6) makes every coefficient sequence constant from \(p+d\) onward, including infinity.
The remaining coefficients and the constant term after eliminating the tail mass and the auxiliary pivots range over finite sets of integers.
This gives a finite minimum of continuous affine functions for each matrix, with empty sizes immediate.

Subtracting the limiting value of a continuous function on \(J\) leaves uniformly small tails, so the closed coordinate model of the probabilities has the weak star topology.
Successive Hankel increments determine all tails and hence the measure.
Compactness and the Hausdorff rank topology give the embedding, and extremality rules out affinity.
Integral increments force a single atom, possibly at infinity, and the converse follows from integrality of each vertex rank and C983 for a point mass.
By C2393 v2 an extreme point of the ambient space in the division face must be integral.
Finally \(H_N\) detects precisely the support restriction by attainment of \(N\), and varying the mass beyond \(N\) realizes the entire next interval.
The shift fixing infinity identifies that restricted family with a copy of the original compact parameter space.

I checked the applicable arguments against [R767](Yin_R_A0767_v1.md#finding), [R798](Yin_R_A0798_v1.md#finding), [R940](Yin_R_A0940_v1.md#finding), [R941](Yin_R_A0941_v1.md#finding), [R946](Yin_R_A0946_v1.md#finding) and [R2369](Yin_R_A2369_v1.md#finding) at the scopes below.
I checked Li's Theorems 2.4 and 8.4, Liu and Zhang's Theorem C and Edwards's Proposition 2 directly at statement and applicability depth.
Liu and Zhang use the full pointwise space of normalized rectangular ranks, nonempty here by \(g\).
For countable \(k\) it is metrizable, so each extreme singleton is a closed \(G_\delta\) face and negating Edwards's function exposes it.
I found no unresolved source issue in these uses and did not re-audit the external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2398_v1.md#statement) | All four assertions over arbitrary fields with the countability condition for exposure, and the general one-loop extension principle. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2398_v1.md#argument) | Whole proof through (1)–(9), including the common trial, scalar extensions, specialization, extremality and continuity via the uniform row bound. |
| [Finding](#finding) | [A0009 v6](../../tasks/Yin_T_A0009_v6.md#contract) | Base ring comparison of rank tests with division points only. |
| [Finding](#finding) | [C814](../../claims/Yin_C_A0814_v1.md#decision-reviewed-rank-comparison) | Full square localization, triangular denominators and faithful quotient for unital rings. |
| [Finding](#finding) | [C844](../../claims/Yin_C_A0844_v1.md#decision-reviewed-spectral-model) | Border computation, uniqueness, integral ranks and division stalks. |
| [Finding](#finding) | [C982](../../claims/Yin_C_A0982_v1.md#decision-reviewed-arbitrary-base) | Transport and dimensions of formulas, images and kernels, greatest coproduct rank, fixed-base order and lattice. |
| [Finding](#finding) | [C983](../../claims/Yin_C_A0983_v1.md#decision-reviewed-graph-maximum) | Loop orientation and independent ends, full identity leaf, greatest extension, integrality and fixed-edge comparison. |
| [Finding](#finding) | [C988](../../claims/Yin_C_A0988_v1.md#decision-reviewed-free-extremes) | Binary powers and rational thresholds as adapted to polynomial edge trials. |
| [Finding](#finding) | [C2393 v2](../../claims/Yin_C_A2393_v2.md#decision-reviewed-division-face) | Formula dimensions modulo zero dimension, division face and shifted Laurent evaluation. |
| [Finding](#finding) | [Li21](../../literature/pdf/Li21--arxiv-v2.pdf#page=28) | Theorem 8.4 with Theorem 2.4 on pp. 4–5 for the square free-module maps of C814. |
| [Finding](#finding) | [LZ26](../literature/LZ26/readme.md#yin) | ArXiv v1, Theorem C on p. 2, Definition 4.1 on pp. 6–7 and the simplex conclusion on p. 13. |
| [Finding](#finding) | [Edw67](../literature/Edw67/readme.md#yin) | Prague proceedings, Proposition 2 on p. 126 for a closed singleton face that is a countable intersection of open sets. |
