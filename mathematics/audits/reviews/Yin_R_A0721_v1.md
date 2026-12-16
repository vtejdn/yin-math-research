---
author: Yin
---

# Independent review of a height for a linear determinant bound

## Finding

At 2026-12-16T11:44 UTC I independently reviewed for Yin the entire [C769 v1 candidate](../../claims/Yin_C_A0769_v1.md#decision-initial) at Git blob `158beb8c44010167c0ba8024314ed569ca740291`.
I worked in a separate agent context and took no part in development or repair.
I received the fixed candidate and scope without the proposer's discussions, defenses or prior verdicts.
I formed and reported my initial findings from the candidate, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the necessary mathematical inputs before consulting the dependency reviews or the definition in S49.

**The proof establishes the equivalence with the same \(\kappa\), submodularity for every such height and the estimate (3).**
For the specified finite symmetric \(S\), the infimum defining \(h_{\mathrm{pot}}(G;S)\) is precisely that of \(\mathcal P(A)/k\) over the pencils in condition 1 with \(k\ge1\).
The identity pencil gives zero, so a finite infimum gives the claimed least nonnegative \(\kappa\), even if no pencil attains the infimum.
The proof supplies no general finiteness of this constant or uniform control of the word costs in terms of matrix size and coefficient norm alone.
This is a Claim review only.

### Circuit cost and singular elimination

An integer basis of the column subgroup has cardinality equal to rational rank and gives the two integral scalar factors in (3).
Applying a word from right to left between those factors costs its length times that rank, including zero cost for an empty word or rank zero.
The attainable costs form a nonempty set of nonnegative integers.
When reversing a computation, a coordinate used several times receives the sum of all adjoint contributions and an unused coordinate receives zero.
These are free operations.
Pairing the result with an arbitrary input verifies the adjoint identity, and symmetry of \(S\) permits each adjoint pencil at the same width.
Reversal twice gives equality of the minimum costs.

On \(\ker Y\) the shift contributes one copy of this kernel and has positive singular values all equal to one.
On its reducing complement the triangular matrix is injective and gives \(l\) copies of the logarithm of the diagonal, allowing \(-\infty\).
Polar decomposition gives the same positive singular measure for \(T,T^*\), proving the factor \(2l\) with the summed trace.
Introducing outputs for the paid steps gives exactly \(2la\) auxiliary variables.
Their equations use only integral scalar combinations followed by one pencil, so no product of letters occurs in the enlarged pencil.

Only the original block contains the shift.
The pivot and the off-diagonal blocks are repetitions, and the pivot is unit lower triangular.
The two elimination shears have logarithm zero and uniformly bounded norms and inverse norms in \(l\) at fixed computation.
Both multiplications preserve nullity, which equals \(\nu(Y)\) by the Schur complement.
Thus C726 (4) bounds the total absolute metric error by \(\nu(Y)\) times the sum of the two fixed logarithmic norm bounds.
The pencil hypothesis first rules out \(-\infty\) and division by \(2l\) then gives (4).
With no paid steps the auxiliary block is absent, and zero-dimensional matrices have logarithm zero.

### Finite sections and the two limits

Boundedness and (4) give integral determinant class.
By C516 this controls both tails for every finite matrix over the actual regular closure, including support inverses, without a determinant sign assumption.
For a projection \(P\), the output selector on its graph realizes the entire affiliated image of \(P\) even with nonunique auxiliary lifts.
Thus \(\overline{J(\ker D)}=\operatorname{ran}P\) on Hilbert spaces.

I checked the identities in C675 before its sign estimates.
For two successive sections with inverse pole bounds \(d_1,d_2\), the first image contains the second kernel once \(N>d_1+d_2\).
The discarded preimages in the first map are confined to the last \(d_1+d_2\) positions by the order bound for its inverse.
Reversal and adjoints do the same for the other correction in C675 (5).
Both logarithms are therefore finite and eventually constant at fixed series.
The induction removing one negative degree on the kernel of the constant term gives existence, and division by \(N\) gives additivity.

After the common padding and permutation, \(A\) has kernel \(\bigoplus_i K_i\) within \(P\).
The copy by \(B\) maps this kernel isometrically onto the blocks orthogonal to the image of \(A|_P\) in \(P\).
At step \(j\), division on the kernel loses at most \(e_j=2^{s-j}\) degrees from a remainder of order at least \(2e_j\).
This leaves the same invertible constant term on \(P\) at every step, of logarithm \(L=\sum_i\mathcal P(T_iP_{W_i})\).
The kernel shifts contribute zero, giving \(sL\) for the compression.

The coefficients of the larger polynomial and their adjoints annihilate \(\ker D^*\oplus(\ker D\cap\ker J)\).
On the remaining support the lower right block of the leading inverse is zero, so the Schur complement is \(C^*(PZP)C\).
The two shears have zero limiting logarithm by their constant terms.
This proves the displayed limit with fixed contribution \(2\mathcal P(D)+2\mathcal P(C)\).

The bound (4) applies before removing the zero summand.
The size is \(Nb\) and the two fixed systems cost at most \(2Nc_S(D)\).
Each factor uses \(N\) copies of \(A\) with only scalar shifts and additions for \(B\), at total cost at most \(Na\) per factor for \(a=\sum_i c_S(T_i)\).
Multiplication modulo \(t^N\) preserves the ordered product.
Thus for each fixed \(s\), taking \(N\) to infinity gives
\[
  s(L+\kappa a)\ge
  -2\mathcal P(D)-2\mathcal P(C)-\kappa\bigl(b+2c_S(D)\bigr).
\]
The right side is independent of \(s\).
This gives (5) without any uniform bound on the pole orders as \(s\) grows.

### Height and converse

Finite elimination uses rational multipliers on the variable coefficients even for real right sides.
Clearing denominators gives the repeated list of (5), since equality in the group completion permits a common stabilizing summand.
For normalization one first includes the required decompositions of full spaces into copies of \(H\).
Subtracting a multiple of trace dimension preserves every map inequality by rank and nullity.

Set \(K=\ker(T|_W)\) and \(V=\overline{T(W)}\).
The image of the row \((I,T^*)\) on \(W^\perp\oplus H^m\) has closure \(K^\perp\), and its kernel is the graph of \(-T^*\) over \(V^\perp\).
The first diagonal block on its support has logarithm equal to that of the graph embedding by the equal positive singular laws of \(T^*|_{V^\perp}\) and its adjoint.
The remaining block is adjoint to \(T\) on \(W\ominus K\).
Projection to the graph parameter cancels the graph logarithm and height.
Only the row incurs a charge, at most \(\kappa c_S(T^*)=\kappa c_S(T)\).
Thus a finite enlargement followed by averaging gives complement symmetry.

For arbitrary \(W,V\) in the same ambient space, write \(I=W\cap V\) and let \(d\) denote trace dimension.
The antidiagonal embedding of \(I\) and its inverse projection force the height increment \(d(I)\log(2)/2\).
This cancels the contribution from addition on \(I\oplus I\).
Addition on the two remaining summands is injective with Gram trace equal to its initial dimension, giving logarithm at most zero.
All these maps have cost zero, proving submodularity and hence nonnegativity by complementation.
The two inequalities for \(D,J\) then bound each height as claimed because \(J\) is free.
Each bound needs only finitely many further constraints, so the closed conditions have the finite intersection property in the product of the resulting compact intervals.
On the full domain, nonnegativity gives (1), and one application of a pencil costs at most its size.

### Sources and scope of reuse

Restoring the initial selectors and omitting the later decisions reproduced the candidate hashes in [R687](Yin_R_A0687_v1.md#finding), [R677](Yin_R_A0677_v1.md#finding), [R459](Yin_R_A0459_v1.md#finding), [R626](Yin_R_A0626_v1.md#finding) and [R627](Yin_R_A0627_v1.md#finding).
I checked their independent bindings and reuse their coverage only for the unchanged parts of C736, C726, C516, C675 and C676 specified below.
I checked the source units for [bounded multiplicativity](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation), [triangular determinants](../literature/HS07/Yin_U001.md#bounded-triangular-factorization), [affiliated products](../literature/HS07/Yin_U001.md#affiliated-logarithms) and [matrix regularity](../literature/JZ19/Yin_U001.md#regular-closure-definitions).
Ordinary products apply on identified supports, with the original trace masses restored.
I accept these inputs and the recorded checks of integer diagonalization in R687 and of elimination, stabilization and product compactness in R627 without a fresh audit of the original proofs.

For attribution, [Bostan, Lecerf and Schost, BLS03, §§2–3, Proposition 2, pp. 38–39](https://cs.uwaterloo.ca/~eschost/publications/p33-bostan.pdf#page=3) use the same reversal principle for scalar registers over a commutative ring.
The pencil cost equality follows directly from the adjoint calculation above and uses no theorem from that paper.
I found no unresolved mathematical or source input at these uses.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0769_v1.md#decision-initial) | Fixed proposal and declared inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0769_v1.md#statement) | All quantifiers, equivalence, optimal constant, submodularity and (3). |
| [Finding](#finding) | [First bound](../../claims/Yin_C_A0769_v1.md#an-initial-bound-with-the-ambient-dimensions) | Cost, adjoints, auxiliary equations, nullity, metric correction, (3) and (4). |
| [Finding](#finding) | [Cancellation](../../claims/Yin_C_A0769_v1.md#a-sum-of-inequalities-with-cancelling-subspaces) | Fixed compression, costs at each truncation and both limits in (5). |
| [Finding](#finding) | [Height](../../claims/Yin_C_A0769_v1.md#construction-of-the-height) | Finite systems, complement cost, submodularity, compactness and both converse implications. |
| [Finding](#finding) | [C736](../../claims/Yin_C_A0736_v1.md#eliminating-the-word-variables) | Integer rank factorization, (6) and elimination independently of the free product bound. |
| [Finding](#finding) | [C726](../../claims/Yin_C_A0726_v1.md#changes-of-metric) | Both products in (4) with singular matrices and summed trace. |
| [Finding](#finding) | [C516](../../claims/Yin_C_A0516_v1.md#regular-closure-and-scalar-extension) | Both logarithmic tails under integral determinant class. |
| [Finding](#finding) | [C516 graph](../../claims/Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | Integral system and output selector for each projection. |
| [Finding](#finding) | [C675 maps](../../claims/Yin_C_A0675_v1.md#maps-between-subspaces) | Support isomorphisms, products and triangular logarithms. |
| [Finding](#finding) | [C675 sections](../../claims/Yin_C_A0675_v1.md#a-limit-on-finite-sections) | (3)–(5) and both boundary terms under finiteness of the two tails. |
| [Finding](#finding) | [C675 compression](../../claims/Yin_C_A0675_v1.md#compression-with-a-fixed-cost) | Equality for (7) before the use of the sign. |
| [Finding](#finding) | [C675 products](../../claims/Yin_C_A0675_v1.md#separating-successive-operations-by-their-degrees) | Ordered factorization and logarithm before applying (6). |
| [Finding](#finding) | [C675 padding](../../claims/Yin_C_A0675_v1.md#combining-several-subspaces) | Integral maps on the common ambient space and kernel isometry. |
| [Finding](#finding) | [C676 systems](../../claims/Yin_C_A0676_v1.md#finite-systems-of-linear-inequalities) | Integer cancellation, common stabilization and normalization with the new right sides. |
| [Finding](#finding) | [C676 complements](../../claims/Yin_C_A0676_v1.md#complementing-the-height-inequalities) | Identity (7), graph projection and averaging with one charge. |
| [Finding](#finding) | [C676 existence](../../claims/Yin_C_A0676_v1.md#submodularity-and-existence) | Scalar maps, finite bounds with the penalty for the integral system and product compactness. |
