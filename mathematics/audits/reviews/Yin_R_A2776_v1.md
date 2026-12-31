---
author: Yin
---

# Independent review of the two block selections in C2790

## Finding

At 2026-12-31T18:29 UTC an isolated review agent for Yin, outside proof development, checked the full statement and argument of [C2790 v1](../../claims/Yin_C_A2790_v1.md#statement) against the inputs below.
The agent received the fixed mathematical texts and the review scope without development discussions, defenses or prior findings.
The argument establishes the stated alternatives and asymptotic implication.
The labels varied in \(\Theta\) are the address labels \(g_v=\lambda_v g'_v\) with one transversal.
The gates over \(H\), including their substitutions, and the partition are fixed when making the selections.
The constants \(C,C_b\) are uniform over substitutions in the prescribed formats.

### Recovering a block

In C2788 the wrong-child conditions give disjoint child submodules modulo the joint prefix kernel, and \(T_{a,e}\) induces an injection on \(D_{a,e}/N_a\) for each bit \(e\).
Their images span the parent quotient.
At equal dimensions the two images are therefore complementary and the child pair is unique in the quotients, also with the common factor two.
At a strict step both children are retained.
The grid limits the number of strict steps to \(m\), and at most \(m\) endpoint coordinates detect the starting quotient on each equality interval.
The resulting \(2^m m^{m+1}\) bound applies before any terminal labels are given.
Each membership test uses one recursive copy at equality and two at a strict step, hence at most \(2^m\) copies per depth in the compressed test.
With linear cost for each prefix kernel and quadratic cost for membership, testing boundedly many paths and recording the selected equations cost \(O(b^3)\) in both dimensions and coefficient sum.

For a depth \(a\) membership call on a sum of weighted states, let \(y_e\) be the sum of its children of bit \(e\), weighted at depth \(a+1\).
Using \(y_0+y_1\) at equality leaves exactly the correction \(-2(T_1y_0+T_0y_1)\) in the parent equation, where the gates are those at the next position.
Applying each selected prefix product to this correction gives scalar sums of (4), as does testing each wrong child separately.
The gate graphs themselves are exact, and no error enters a later gate.
Before imposing endpoint vanishing the terminal selectors read precisely \(2^{-\ell}Y_w\) for block length \(\ell\).
The root selector annihilates the kernel by backward propagation in the quotients and \(N_0=0\).
Consequently applying it after \(M_i^\dagger\) to these residuals recovers the root over the enlarged affiliated algebra, including when no endpoint survives.
The scalar map has bounded dimensions and norm at fixed \(b\), giving (5).

### Recovering the preceding factors

At each internal boundary the kernel of the full local stack lies in \(\ker\Phi_{d_i}\).
The forward chains with a common input and zero outputs measure their joint kernel by subtracting the nullity with input fixed to zero.
Auxiliary nonuniqueness cancels in this difference.
For at most \(m\) chains this uses \(O(b)\) integral equations and coefficient sum, since each gate graph clears its own denominators.
Padding changes nullity by an integer.
Each retained drop thus costs at least \(1/j\) unless a permitted grid witness exists, and the initial dimension is at most \(k\).
For the resulting injective \(V_i\), the output selector of C516 gives the small positive singular tail comparison with threshold \(t/\sqrt{1+t^2}\le t\).
Integrating yields (6) at the same linear cost.
No inverse at \(s\) is used, and for \(r=1\) this selection is absent.

For a fixed last string, \(F_{i-1}\) cancels the preceding products on the left.
Applying \(V_i^\dagger\) then recovers the common input.
Additivity of \(J\) on direct sums and the rectangular product bound give (7) with at most \(m\) copies.

### Error rows and uniformity

The reduced difference of two words with unequal final bits determines both words.
The HNN normal form separates different differences since the associated domain meets the free subgroup on \(a_0,a_1\) trivially.
The common suffix gives the same \(R_z\) on every contributing output word for that summand, with \(g'_{vwz}c_{vwz}\) commuting with the \(H\) factors.
This proves (8) by coset orthogonality and common right cuts, including \(s=d\).
In (9) the length determines the block, then the two words recover both prefixes and the local pair.
Thus no raw error row is counted twice.
Outside \(\Lambda\) the selected terminal states vanish, and \(2^{-d_{i-1}}2^{-\ell}=2^{-d_i}\) matches consecutive recoveries.
Each retained child has a unique parent, so passing its value backwards requires no duplication.

There are at most \(C_b K_0^{i-1}\) copies of the previous inverse and local recovery at stage \(i\).
The factor \(1+\sum_{h=0}^{i-2}m^h\le(m+1)^{i-1}\) also covers \(m=1\).
Summation gives the claimed cost for a common \(V\), since permutations and contractions have zero \(J\) and final addition has at most \(k\) rows.
For every finite row of target columns the right support of the discarded product has trace at most \(\mathrm t\mathbf1_{(e^{a/2},\infty)}(|V|)\).
On that support the target is contractive, and on its complement the squared error contribution is at most \(e^a e^{-2a}\).
The bound survives all the stated suprema and integrates to \(1+2J(V)\), with monotonicity giving the first inequality in (2).

The removed mass is \(O(P^{-1+\eta+\delta-\theta})\) even with repeated representatives.
Since \(\delta<\theta\), at least \(cP^{-1+\eta}/2\) remains eventually.
Taking \(a=cP\) forces \(1+L_*\gtrsim P^{\eta-\delta}\), and \(\delta<\eta\) absorbs the additive constant.
The witness may depend on \(P\).
For logarithmic \(s\), fixing \(b>C_0\log K/\delta\) before taking the limit absorbs the ceiling at cost \(K\).
The bounded positive parts then give the claimed uniform obstruction.
For torsion-free \(H\) and \(j=1\), nonintegral nullity violates complex strong Atiyah, and the tail in C1114 has divergent integral.
This implication supplies no simulation satisfying (3) and leaves the full A0006 contract open in this review.

### Source scope

The cited local passages supply the interfaces used above.
I found no missing source for the new block argument.
This review uses the stated input results at those interfaces and does not independently audit their earlier sources or certify Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2790 statement](../../claims/Yin_C_A2790_v1.md#statement) | All hypotheses, choices, alternatives, bounds and asymptotic quantifiers. |
| [Finding](#finding) | [C2790 argument](../../claims/Yin_C_A2790_v1.md#argument) | Whole proof, including both selections, arbitrary suffixes, weighted reconstruction and logarithmic costs. |
| [Finding](#finding) | [C2788 statement](../../claims/Yin_C_A2788_v1.md#statement) | Group setup, gate formats, grid and size bounds. |
| [Finding](#finding) | [C2788 argument](../../claims/Yin_C_A2788_v1.md#argument) | Coset rows, quotient and path selection, graph residuals before endpoint vanishing and the cut. |
| [Finding](#finding) | [C2787 path selection](../../claims/Yin_C_A2787_v1.md#a-bounded-selection-of-paths) | Graph equations and kernel differences as applied to forward chains. |
| [Finding](#finding) | [C516 comparison](../../claims/Yin_C_A0516_v1.md#regular-closure-and-scalar-extension) | Output comparison in (1). |
| [Finding](#finding) | [C516 graph](../../claims/Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | Graph (3), relative inverses and output selector. |
| [Finding](#finding) | [C1312 product bound](../../claims/Yin_C_A1312_v1.md#comparing-without-a-change-of-scale) | Rectangular product inequality following (4). |
| [Finding](#finding) | [C1114 implication](../../claims/Yin_C_A1114_v1.md#statement) | Torsion-free consequence and divergence from its tail (1). |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Omitted-zero normalization and distinction between individual and uniform conclusions. |
