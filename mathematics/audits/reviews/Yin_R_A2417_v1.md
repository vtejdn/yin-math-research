---
author: Yin
---

# Countable unitary tuples, simultaneous rank and trace faces and the full quotient

## Finding

On 2026-12-29T20:32 UTC an isolated agent outside proof development independently reviewed the entire statement and argument of [C2446 v1](../../claims/Yin_C_A2446_v1.md#statement), working file with Git blob ID `ae3cb53687a72fc7c41cc079a32c7e0446e40b86`.
The initial review used the fixed Claim, the relevant Task contract and the mathematical inputs below, without proposer discussion, author defenses or prior findings on the Claim.
**The proof establishes all four affine identifications, their stated compatibilities and the full universal algebra.**
This covers the operator and tracial comparison in A0009 v6 at this interface only.
It gives no completion judgment on the Task.

### The two quotients

The canonical unitaries of the separable unital \(C^*(F_\infty)\) form the generating sequence required in the unitary part of C2444.
I checked the finite construction against C2428.
The short cycle gives identity after the 35th power of the product, while the other cycle has length 35 and transport conjugate to the rational marker \(W\).
Averaging the first five powers of that 35th power isolates the short label because \(W^5=1\) and \(W\) has no fixed vectors.
Unweighted paths then recover the outer matrix units.
The identity block of \(V_2\) is isolated by \((1+V_2^2)/2\), and the shifts and reflection recover the remaining units.
Thus the entries of the four rotations recover the data by division by \(3/5\), also for identity terminal inputs.
Iteration gives each repeated tail, prefix unit and coefficient generator by a finite rational expression.

On eventually constant strings the representation is isometric on every finite matrix stage with faithfully represented coefficients, hence faithful on their norm closure.
The row and column of the selected coordinate over the short label are constant in the inputs.
Each varying entry involves just one input or its adjoint, so a first occurrence of that coordinate stops both row and column recursion, including when adjoints exchange the two.
This verifies (4) and stabilization with finite support for every fixed word.
The resulting entries belong to \(\mathbb Q F_\infty\), whose group basis remains independent in the full algebra by testing on the identity vector of the regular representation.
For any finite word list only finitely many of the rational coefficient equations are needed to span the row space.
Row reduction and clearing denominators give integral kernel vectors spanning the solutions over every allowed \(k\), including \(\mathbb C\).
The set of all integral kernel elements is countable and includes the triangle relations.

A unital star representation of the algebraic image by bounded operators respects the extracted matrix units.
In the first corner the coefficient representation extends by the full group norm, giving contractivity on each prefix algebra by matrix amplification.
The repeated tails commute with the preceding units, so the same block recursion holds there after representation.
The norm of a change in the three later slots is \(3/5\) times the largest input change, by the off-diagonal rotation entries and the disjoint paired blocks.
The terminal changes, including that of the rotation, have norm at most two.
Thus the bound \(2(3/5)^m\) holds in every such representation before any continuity on the algebraic image is known.
Taking limits for each polynomial proves contractivity on the whole image.
The concrete representation realizes the reverse norm bound, and extraction makes the image norm dense in (3).
In a nonzero finite-dimensional unital representation the dimension would be divisible by every \(q^m\).

### Ranks, traces and limits

Vanishing of the scalar tests gives rank descent by the sum bound on entry errors.
For arbitrary normalized Sylvester ranks the matrix units give \(D_m\) rank \(\delta_m:=((q-1)/q)^m\) and divide the rank of the expanded matrix by \(q^m\).
Repeated amplification preserves this normalization.
Replacing inverse flips by flips and telescoping gives (5) uniformly in the initial rank.
For a kernel element the truncated right factors preserve the \(q^m\) coordinates with constant remaining tail.
After compression every summand factors over \(kF_\infty\) through the \((q-1)^m\) coordinates selected by \(D_m\), even if the exact left factors leave that subspace.
The limit therefore descends, recovers the initial rank by eventual exact extraction and is unique by (4).
For an \(a\)-by-\(b\) test the amplified smaller dimension is \(q^m\min(a,b)\), so division and passage to the limit bound the discrepancy by its original value.
Restriction gives the reverse inequality.

For a tracial state, vanishing on \(h_i^*h_i\) kills \(h_i\) in its GNS representation since \(\|h_i x\|_2\le\|x\|\|h_i\|_2\).
The normalized block traces agree on nested stages and determine the trace by density.
Their restriction to the coefficient algebra gives back the original trace and hence its matrix ranks by support calculus.
Uniqueness of rank extension proves preservation of actual pairs, and restriction proves reflection.
This applies to a pair in the matrix closure even when its trace representation is infinite dimensional.

The truncations preserve each model class under normalized amplification and satisfy (2) exactly.
Uniform convergence for each rank coordinate and norm convergence for word tests give continuous affine extensions, while inverse substitution uses finitely many rational lifts for each coordinate.
The formulas commute with coefficient restriction, class inclusion and both projections.
Density of model pairs in each defining closure therefore suffices for the forward inclusion with (2) imposed.
The approximating matrices satisfy the three triangle relations exactly, while satisfying every \(h_i=0\) exactly would contradict the dimension obstruction.

For the reverse inclusion, the summed trace of the support of \(Z^*Z\) is the supremum of the traces of \(\min(n Z^*Z,1)\) by functional calculus.
These are continuous in moments by uniform polynomial approximation on a common bounded interval for the fixed test.
Thus \(r_\tau\le r\) on joint limits, and both coordinates descend when the rank tests vanish.
Each rational lift satisfies \(L_i^*L_i-1\in\ker(kF_2\to B_k)\), so in the approximating net its evaluated defect \(X_i^*X_i-1\) tends to zero in rank.
For the kernel projection \(p\) of this defect, \(X_i p\) is a partial isometry with initial projection \(p\).
Its initial and final complements have equal trace on every central cut, so comparison and faithfulness make them equivalent even in a nonfactor.
Unitary extension changes \(X_i\) by rank at most that of the defect.
This also gives vanishing trace error since \(\|Y\|_2^2\le\|Y\|^2\operatorname{rk}(Y)\) and each fixed lift is uniformly bounded.
For trace limits alone the squared defect has trace tending to zero by moment convergence.
Extending the polar part gives error in \(2\)-norm bounded by the defect in \(2\)-norm, including at the kernel, since \(|1-t|\le |1-t^2|\) for \(t\ge0\).
The lifts can be corrected independently in each model because the target generators are free.
Each test uses finitely many indices, so telescoping works along the original net without a uniform bound over all lifts.
Projection of the joint equality gives the rank equality because the defining tests depend only on rank.

The weighted sums converge uniformly by the scalar rank bound one and the trace bound \(\|h_i\|_{\ell^1}^2\).
They expose the indicated faces by continuous affine functions on the respective compact convex spaces.
The trivial input gives nonemptiness, whereas the two-letter trivial character cannot satisfy all relations by the dimension obstruction.
Extremality thus transfers in both directions within each indicated pair of spaces by the face property.
This uses no assumption that projections preserve extreme points.

### Source coverage

I checked [Conway, second edition](../literature/Con90/readme.md#yin), Theorems VIII.4.8, VIII.5.14 and VIII.5.17, for contractivity on completed stages, the GNS construction and faithful representation.
I checked the [Anantharaman–Popa draft](../literature/AP18/readme.md#yin-edition), [Proposition 2.2.4](../../literature/pdf/AP18.pdf#page=40) and [Theorem 2.4.8](../../literature/pdf/AP18.pdf#page=44), for supports, polar parts and comparison in the stated von Neumann algebras.
I accept these inputs at the indicated scope, using the recorded rank axioms and product topology references below.
I found no unresolved source use in this proof.
This inspection did not re-audit the foundations of the external theorems or unrelated parts of the earlier Claims.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2446 statement](../../claims/Yin_C_A2446_v1.md#statement) | All four comparisons, both model classes, coefficient fields, discrepancy, actual pairs, triangle relations and full quotient. |
| [Finding](#finding) | [C2446 argument](../../claims/Yin_C_A2446_v1.md#argument) | Entire proof from finite extraction to universal norm, rank descent, limiting corrections and exposure. |
| [Finding](#finding) | [A0009 v6 contract](../../tasks/Yin_T_A0009_v6.md#contract) | Operator and tracial comparison scope only. |
| [Finding](#finding) | [C2422](../../claims/Yin_C_A2422_v1.md#decision-reviewed-joint-limits) | Model classes, joint closures, lower semicontinuity of tracial rank and isometry extension. |
| [Finding](#finding) | [C2428](../../claims/Yin_C_A2428_v1.md#decision-reviewed-universal-triangle) | Weighted permutation and marker, matrix units, quotient ranks and faces. |
| [Finding](#finding) | [C2429](../../claims/Yin_C_A2429_v1.md#decision-reviewed-simultaneous-correction) | Polar correction in a finite tracial algebra, without assuming a finite presentation here. |
| [Finding](#finding) | [C2441](../../claims/Yin_C_A2441_v1.md#decision-reviewed-countable-centralizer) | Stabilization on strings, compression of kernel relations, normalization and discrepancy. |
| [Finding](#finding) | [C2444](../../claims/Yin_C_A2444_v1.md#decision-reviewed-one-square) | Unitary recursion, rational extraction, contraction in all three tail slots, generation and block traces. |
| [Finding](#finding) | [Con90](../literature/Con90/readme.md#yin) | Chapter VIII representation and norm results and continuous functional calculus. |
| [Finding](#finding) | [AP18](../literature/AP18/readme.md#yin-edition) | Sections 2.2, 2.4 and 2.6 on polar parts, comparison and tracial representation. |
| [Finding](#finding) | [JZLA20](../literature/JZLA20/Yin_U001.md#rank-and-closures) | Section 2.4 normalized rectangular Sylvester rank axioms. |
| [Finding](#finding) | [Mun00](../literature/Mun00/readme.md#yin) | Product compactness and pointwise topologies in C2422. |
