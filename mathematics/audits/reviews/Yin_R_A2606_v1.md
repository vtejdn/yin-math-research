---
author: Yin
---

# Independent review of the repeated lamp rank formula and the width six example

## Finding

At 2026-12-30T22:49 UTC an isolated agent for Yin reviewed the complete [statement](../../claims/Yin_C_A2625_v1.md#statement) and [argument](../../claims/Yin_C_A2625_v1.md#argument) of C2625 v1 in the working tree.
The reviewer had no role in proof development and received the fixed mathematics, its specified inputs and the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) without prior review findings or development discussions.
The proof establishes (1) under each alternative in (2), its consequences (3) and (4), the conditional implication for A0006 and the claimed sharpness with integral intersection dimensions.
I found no mathematical gap or unresolved source use.

### Local images and the two cases

The dimension inequality gives a lower bound for each \(D\), with equality at zero or the whole space when \(i=0\) or \(j=0\), respectively.
Passing to \(V^\perp,W^\perp,D^\perp\) adds \(d-\dim_G V-\dim_G W\) to both sides, so the positive case only needs the condition on \(i\).
In [C1376 (4)](../../claims/Yin_C_A1376_v1.md#finite-dimensional-images-of-the-kernel) the lamp at each site has one variable and the observation has \(d|F|\) outputs.
Both stacked kernels use bounded convolutions and the inverse phase, so the observation projections are rational in finitely many phases almost surely.
The finite rank tests therefore have deterministic outcomes off null sets.
The subtraction and continuity argument in [C2470](../../claims/Yin_C_A2470_v1.md#the-two-local-images) works before any use of \(d\le3\).
It gives \(a+b\le d\) simultaneously at the countably many sites.
The compression in (5) has range \(I_F\), and its expected trace uses the summed diagonal trace, with no division by \(d\).

For disjoint \(K_x,K_y\), the joint observation has the full sum of the two dimensions.
Lifting with zero at the resampled site gives inclusion of the old singleton image in the new one, hence equality by constant rank.
After removing the finitely many other variables, common phase rotation makes the remaining phase and its replacement independent, forcing a deterministic image.
For each fixed typical field, Fubini permits a different phase at each chosen site with all the singleton images still equal to \(D\).
Equation (6) then produces every column supported at that site with value in \(D\).
Its kernel is isomorphic to \(I\) by the first coordinate, giving equality by rank-nullity.

In the other case right translation carries the pair \((1,g)\) to \((x,gx)\) and shifts intervals on this orbit by right multiplication by \(x^{-1}gx\).
The intervals have arbitrarily large length by torsion-freeness.
If any increment fell below \(i\), submodularity would contradict \(l_n\ge ni\) for large \(n\).
Thus every increment after the first equals \(i=a-1>0\).
The adjoint of the singleton observation identifies its image injectively with \(K_x\), so proportionality of the two incident representatives detects precisely coincidence of the lines.
This rational rank test has constant outcome almost surely.
Coincidence would propagate to the whole orbit of the identity, making the common line invariant in law under right translation by \(g\).
Every orbit of this translation is infinite, so summability would force every expected diagonal mass to vanish, contradicting total mass one.

### From the pair equations to a fixed subspace

Ordering the endpoints makes the normalized relations covariant, and their bounded measurable coefficients give lamp multipliers in the [Fourier model](../../claims/Yin_C_A1376_v1.md#fourier-coordinates-and-rank-comparisons).
On \(I'\) the outgoing values determine the incoming ones, so retaining also the \(L_x\) components gives an injective bounded map into dimension \(1+(a-2)\).
This dimension comparison requires no uniform bound on the inverse of the map given by the two functionals on \(I_x\ominus L_x\).
Containment and faithful trace give equality of the projections almost everywhere.
Single-site solutions therefore identify \(L_x\) with the fixed single-site part of \(V\cap W\).
Independence of the two functionals on the remaining two dimensions realizes one nonzero edge value with all other values zero, including when \(a=2\).

The ratio of the two phases is Haar, and vanishing of the maximal minors gives a nonzero solution over \(\mathbb C(t)\).
Removing the common power of \(t-1\) preserves the equations and yields a nonzero pair at one.
For \(t\ne0,1\) the two endpoint coefficients separate by subtraction, giving density in \(\bar D_1\) after translations and passage to \(t=1\).
At one the common pair generates a closed invariant span of dimension one because some entry is a nonzero linear polynomial in the infinite-order \(g\).
The dimension formula and the common orthogonal summand \(\bar L_0\) give a lower bound \(1+a-2=i\) for the value at \(D\), which already has upper bound \(i\).

### Applications and sources

Restricting \(R\) to the closed image of \(uC\) gives \(i=r(C)-r(RuC)\), and the complement identity gives \(j=r(R)-r(RuC)\).
The same restriction calculation for the two scalar cuts converts the maximum to the minimum in (4).
In [C2471 (4)](../../claims/Yin_C_A2471_v1.md#ranks-and-group-coefficients) the free letter is now \(v\) and the comparison scalar is \(u\) in the trace-preserving wreath product extension.
At the common rank \(s\) the two leading integrals omit zero, and the loss is \(dH(s/d)/2\), also valid at \(s=0,d\) and for a negative infinite integral.
Under (3), positive integral \(i,j\) force \(a,b\ge3\).
Thus failure through width five for complex group-ring matrices gives nonintegral rank over \(G\) or its torsion-free wreath product.
Padding by zeros if needed, this triggers the conditional torsion-free matrix conclusion of [C1114](../../claims/Yin_C_A1114_v1.md#statement).
Its tail has divergent integral, so a single fixed integral matrix would defeat both bounds on the resulting group and its fixed word template.
The rank failure needed for that implication remains hypothetical.

I checked the skew coefficients against [Gurvits, Example 2.9, printed p. 456](../../literature/pdf/Gur04.pdf#page=9), the [source unit](../literature/Gur04/Yin_U001.md#checked-counterexample-ordinary-rank-is-a-different-problem) and [C1376](../../claims/Yin_C_A1376_v1.md#deterministic-subspaces-in-a-repeated-block).
The stated columns and rows give both outer ranks three and produce the three conjugates with the displayed signs.
The invertible two-coordinate pivot leaves zero for commuting lamps and a unitary times \(1-h\) for a nontrivial free word \(h\) of infinite order.
The latter has zero kernel and finite logarithmic integral by the circle integral of \(\log|1-e^{i\theta}|\).
Bounded invertible elimination preserves finiteness by two-sided singular value comparison.
This verifies the rank gap \(2<3\) with \(i=j=1\) and no divergent example.
The source checks cover the inputs as used here, without a new full proof audit of the earlier Claims or a completion decision for A0006.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2625 v1 statement](../../claims/Yin_C_A2625_v1.md#statement) | All hypotheses, alternatives, rank and logarithm conclusions, conditional implication and sharpness. |
| [Finding](#finding) | [C2625 v1 argument](../../claims/Yin_C_A2625_v1.md#argument) | Whole proof, including both observation cases, the deterministic subspace, applications, example and direct input uses. |
