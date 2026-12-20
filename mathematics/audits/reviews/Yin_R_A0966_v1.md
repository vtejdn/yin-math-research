---
author: Yin
---

# Conditional atoms and the order on reduced tracial ranks

## Finding

At 2026-12-20T18:54 UTC an isolated agent for Yin independently checked the full [statement](../../claims/Yin_C_A1008_v1.md#statement) and [argument](../../claims/Yin_C_A1008_v1.md#argument) in the revision registered at [2026-12-20T18:50 UTC](../../claims/Yin_C_A1008_v1.md#decision-initial).
The agent took no part in proof development and received the fixed claim, its mathematical inputs, the applicable rules and the human requirements for this initial review.
No development discussion, defense or earlier conclusion about this claim entered the review.
The argument establishes greatestness, the equivalence (2) and both bounds in (3), including the claimed sharpness.
Here the conditional mass at a central value can be zero.
The comparison bears on amalgamation in axiom (A6) of the [A0009 contract](../../tasks/Yin_T_A0009_v1.md#contract).
This review does not assess Task completion.

### From scalar tests to matrix projections

Commutation with the bounded numerator and the invertible denominator extends the relation to every affiliated edge coefficient.
In particular \(x-z\) commutes with the entries of every projection and comparison map used on that edge.
The cuts need only be central in \(D\).
In [C982](../../claims/Yin_C_A0982_v1.md#dimension-calculus-on-all-modules) inclusions are tested on every left module, as required here.
Each \(pK_z^l\) is the conjunction of \(p\xi=\xi\) and \((x-z)\xi=0\).
The inverse equations of a subequivalence restrict to these solution groups, and the addition map for orthogonal pieces has zero kernel.
Thus the dimension is monotone under subequivalence and adds on these sums.
Restricting \(x-z\) to \(cL\) gives image \((x-z)cL\), so its kernel has dimension \(\tau(c)-\sigma((x-z)c)\).

Apply [C991](../../claims/Yin_C_A0991_v1.md#central-projections-and-comparison-inside-the-closure) with ambient algebra \(D\) and initial ring \(L^0(D)\), whose regular and rank closures are the same full ring.
The central dimensions on \(c_j\) satisfy \(jc_j\le m c_j d(p)\), in the direction needed to embed the scalar copies.
After summing, the floor approximation loses at most \(\tau(a_i^u(z))/m\) against the weight \(a_i^u(z)\).
This proves (4) without a continuity assumption on the competitor.

### The edge and the tree

In [C993](../../claims/Yin_C_A0993_v1.md#the-increasing-sequence) the slope is \(-B\) and the constant is \(A\).
The limiting input maps onto the limiting output under the commuting substitution, so projection onto \(I-P_0\) gives the quotient kernel with kernel dimension \(\dim P_0-\dim Q_0\) on the discarded summand.
The [quotient endomorphism](../../claims/Yin_C_A0993_v1.md#the-endomorphism-on-the-quotient) acts on one fixed corner for every central value.
By [C1007](../../claims/Yin_C_A1007_v1.md#rectangular-coefficients) its eigenspace at \(z_j\) is precisely the range of \(p_{z_j}\).
I checked the [successive removal](../../claims/Yin_C_A1007_v1.md#choosing-largest-atoms-without-a-probability-kernel) and [remainder argument](../../claims/Yin_C_A1007_v1.md#why-the-atomless-remainder-contributes-no-eigenmodule).
The cut identity for the expectation of the residual kernel gives a unitary on its support after conjugating the endomorphism there.
The residual kernel trace is then bounded by the width times the trace of the maximal residual arc weight, which tends to zero.
Earlier labels cannot agree with \(z_j\) on a nonzero part of \(c_j\), giving the full cut weight \(c_j a_i^u(z_j)=a_j\) in (5).

For any finite list, applying \(P_0\) to a dependence separates its first summand.
On each Boolean piece of the remaining supports the product of the other linear factors kills the other summands and acts on the selected one by a unit of the affiliated center on that piece.
This gives injective addition on every module even if the bounded differences approach zero.
The compressed equation kills each selected summand because \(x\) acts there as \(z_j\) and commutes with \(B\).
The whole image therefore has dimension at most \(\dim Q_0\).
C982 and (4) give the lower bound on nullity for every partial sum of (5), which suffices by numerical convergence.

Orient all tree edges from \(M\) to the leaves.
The transport of [C839](../../claims/Yin_C_A0839_v1.md#a-loop-and-a-graph) is the identity.
Projection onto \(s_1\) identifies the kernel of the stack with that of the pencil on every left module, with unique remaining coordinates.
Thus \(2gb-\sigma(S)=b-\sigma(T)\).
In [C981](../../claims/Yin_C_A0981_v1.md#the-two-extreme-optimizers) the central columns give the single joined range of \(CR\), while each leaf contributes its own restricted row.
The incidence maximum applies even to the tree edges since the auxiliary variation preserves reduced closed path traces and the edge intertwining, giving saturation for the least maximizing family.
Each leaf row is an edge pencil over \(L^0(D_i)\).
For the competitor, the complementary input costs at most \(2gb-\sum_i\dim R_i\) in rank and the restricted stack costs at most the sum of its row ranks.
The edge bounds therefore give at least the evaluated nullity at an optimizing family.
The [triangular pivots](../../claims/Yin_C_A0977_v1.md#reduction-over-the-coproduct) used by [C1003](../../claims/Yin_C_A1003_v1.md#comparison-on-the-presented-ring) stay invertible after imposing the relations, so the common rank shift cancels for every matrix of words.

The evaluated cut rank is \(\tau(c)-\tau(ca_i^u(z))\) by trace preservation.
Testing all cuts thus forces \(a_i^v(z)\ge a_i^u(z)\) when \(\rho_v\le\rho_u\), and precisely this inequality makes \(\rho_v\) admissible for greatestness.
When all masses vanish, the product bound alone supplies (1), giving the same greatest rank as for identity transports in C1003.

### Directed discrepancy

Use the labels of \(u\) also for the lower bound on the nullity for \(v\).
The constant terms cancel.
For each finite list the quotient eigenspaces cut by \(c_j\) add directly on every central piece by the same interpolation, so their summed center-valued dimension is at most \(lI\).
Pairing with the common maximum \(d\) bounds the difference by \(l\tau(d)\).
Pasting maximizers along a finite central partition preserves the two conditional masses on each piece, giving \(\tau(d)\le\delta_i\).
Only the tracial leaf rows are replaced by their adjoints.
This gives input width \(b\), and the equality projections at \(u_i,z\) and \(u_i^*,z^*\) coincide.
At a maximizing trial for \(u\), subtracting the maximum for \(v\) costs at most the sum of the leaf rank differences in the order \(v\) minus \(u\).
This bounds \(\rho_v(T)-\rho_u(T)\) by \(b\sum_i\delta_i\), and the width gives the cap \(b\).

A width-one cut on the positive part realizes each tested positive discrepancy, giving the lower bound and equality of the bounds for one letter.
In the uniform example only coordinate \(i\) contributes mass for \(u_i\) at the identity, and no coordinate contributes for \(v_i\).
The displayed sum vanishes at \(u\), while at \(v\) its restriction to each coordinate has zero kernel by Haar diffuseness.
The rank difference is \(1=\sum_i\delta_i\).
The normalization in (3) is confined to the stated pencils.

### Source coverage

I found no missing source input for these deductions.
I checked the applicable arguments of the listed claims, including the [support calculus](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns), [rank limits](../../claims/Yin_C_A0417_v1.md#operations-and-limits) and [first variation](../../claims/Yin_C_A0976_v1.md#a-first-variation) with [lower semicontinuity](../../claims/Yin_C_A0973_v1.md#the-rank-closure-as-a-borel-set).
I used the recorded [Sylvester axioms](../literature/JZLA20/Yin_U001.md#rank-and-closures), [relative inverse conventions](../literature/JZ19/Yin_U001.md#regular-closure-definitions) and [finite trace measure topology](../literature/FK86/Yin_U001.md#measure-topology-interface) within their inspected scopes.
The [Liu–Zhang comparison](../literature/LZ26/readme.md#yin) concerns the formula valuation proved directly in C982.
I did not re-audit the external proofs.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1008_v1.md#statement) | All stated data, arbitrary normalized competitors, order on words, directed comparison on pencils and sharpness. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1008_v1.md#argument) | Entire proof from central cuts through the matrix estimate, edge quotient, incidence maximum, linearization and quantitative example. |
| [Finding](#finding) | [C1007](../../claims/Yin_C_A1007_v1.md#decision-reviewed-conditional-atoms) | Enumeration, residual kernel and exact weighted nullity for commuting substitutions. |
| [Finding](#finding) | [C982](../../claims/Yin_C_A0982_v1.md#decision-reviewed-arbitrary-base) | Dimensions of finite projected equations, inclusions, images, sums and kernels of projections on all modules. |
| [Finding](#finding) | [C991](../../claims/Yin_C_A0991_v1.md#central-projections-and-comparison-inside-the-closure) | Comparison over the entire affiliated edge ring. |
| [Finding](#finding) | [C993](../../claims/Yin_C_A0993_v1.md#decision-reviewed-corner-pencil) | Saturation, quotient constraints and the common endomorphism for central eigenvalues. |
| [Finding](#finding) | [C981](../../claims/Yin_C_A0981_v1.md#decision-reviewed-incidence) | Maximum of the tree incidence formula with independent edge trials and the joined central range. |
| [Finding](#finding) | [C839](../../claims/Yin_C_A0839_v1.md#a-loop-and-a-graph) | Trace-preserving inclusions, expectations, reduced tree and identity transports. |
| [Finding](#finding) | [C1003](../../claims/Yin_C_A1003_v1.md#decision-reviewed-transports) | Greatest rank with identity transports and invertible-pivot reduction of inverse letters. |
