---
author: Yin
---
# Successive divisions, translated supports and the arithmetic circuit in C2583

## Finding

At 2026-12-30T17:40 UTC an isolated agent for Yin independently reviewed the entire statement and argument of C2583 v1.
The reviewer had no part in developing the proof and received the fixed mathematics, the relevant portions of the dependencies below and the Task contract, without prior findings, development discussion or author defenses.
I find the argument valid, including the spacing improvement, the criterion for arbitrary translates in the original overgroup and the uniform bound for the specified circuit.

### Division and subgroup coefficients

The tree bound in C1222 gives a positive lower bound for the real part of \(h\) on every right coset of \(\Lambda\), hence bounded invertibility.
The equation \(YX=Eh^m\) makes \(YX_jh^{-b}=E_jh^{m-b}\) polynomial for \(1\le b\le m\).
Removing \(q\ge b\) subtracts \(Y\) times a polynomial, and multiplication of the next truncated sum by \(h\) restores exactly the extra term \(Yv_{jb}\) in (1).
Any allowed correction applied to a vector in \(\ell^2(J)\) lies in \(Y\mathcal F_J^k\).

For (3), right translation by \(c^{-1}\) takes the starting space to the one on \(J'=cJc^{-1}\).
The pieces \(At\) of \(J'\), with \(A=J'\cap\Lambda\), belong to disjoint right cosets \(\Lambda t\).
Each nonempty intersection of a left \(J'\)-coset with \(\Lambda t\) is a single \(uAt\).
By (2) the transitive set \(\Lambda/A\) is infinite.
From every point of a finite subset \(W\) containing \(A\), a positive word exits \(W\), since a finite forward orbit would be invariant under both permutations and their inverses.
For a common upper bound \(n\) on these exit lengths, the walk killed upon exit loses at least \(2^{-n}\) of each column's mass by step \(n\).
The inverse series converges in the matrix column norm over \(\ell^1(A)\), hence also as bounded operators.
A path from \(A\) up to its first exit from \(W\) supplies a strictly positive coefficient of an exterior block, with no negative summands.

Here nonvanishing alone would be insufficient for arbitrary square summable starting data.
The subgroup \(A\) acts freely without inversions on the locally finite free tree, so C655 supplies a division ring inside the affiliated algebra.
A kernel column over that ring for \(I-P_W\) would vanish after applying the bounded inverse in the affiliated algebra.
The finite square matrix is thus invertible over the division ring, and uniqueness puts the inverse series there.
The nonzero bounded exterior block has zero kernel projection by multiplying by its affiliated inverse.
This proves the required implication even for an infinitely generated \(A\), with the trivial group giving the scalar case.

After canceling \(Y\) by regular injectivity, the original inputs separate in each ordinary coordinate for \(J,C_{jb}\) inside \(H\).
In the product case \(c^{-1}H_e c=H_{p^{-1}}\) for \(c\) projecting to \(p\).
At fixed \(p\) distinct sites give distinct \(xp\), and for different projections the two enlarged product subgroups intersect exactly in \(J\).
Consequently only finitely many left \(J\)-cosets can interfere with the separation in (4).
On an infinite \(a\)-orbit of cosets, square summability kills both constant tails of the coset norms.
An orbit free of exceptions, even a finite orbit of cosets, gives an invariant vector on its union, necessarily zero because \(a\) has infinite order in \(G\).
This permits removal of \(a-1\).
Multiplying by \(h^{b-1}\) at the highest remaining index \(b\) leaves only the first inverse power to test modulo \(\mathcal F_J\).
Disjoint double cosets are needed only within that one \(C_{jb}\), so descending also handles repeated choices across indices and empty sets.

A kernel vector of the coefficient matrix over \(\mathcal N(J)\) would now give the forbidden relation (3).
Polar decomposition with summed diagonal trace gives (5).
The single arithmetic factor times the triangle lift meets \(\Lambda\) in the corresponding cyclic subgroup, and distinct shifts in \(U\subset P\) separate by projection with (2) tested at the inverse sites.
For the surplus bound, the added columns of \(Yx\) lie over \(B\) and their inputs over distinct cosets in \(B^-\) are independent.
In a joint relation (3) first makes the coefficients of the translated columns zero, and injectivity then makes the remaining coefficients zero.
The target has trace dimension \(k|B|\).

### Arbitrary translates

For trivial \(J\) the product intersections above have at most one point.
Thus a polynomial preimage of \(Ef\) forces \((a-1)h^{-m} f_j\) to have finite support for each \(j\), and the orbit argument gives \(f_j\in h^mR\).
The reverse implication follows from \(Eh^m=YX\).
This is a right module calculation with the powers on the left of \(f_j\).
For rational \(f_j\), C2537 (4) makes every coefficient of \(h^{-m}f_j\) rational.
Disjoint input cosets give the same conclusion over \(\mathbb C H\) in the original setting.

In (7) contraction of the matching in the full incidence graph gives the free Cayley forest.
For \(l\) independent preimages using a total of \(p\) centers in a nonempty forest with \(u\) components, there are \(2p+u\) sites.
An exterior site cannot be a leaf, by the choice of the centers.
Any dependence of exterior rows would give a forest with a leaf at a center, where the sole incident coefficient precludes the dependence.
There are at most \(p-l\) such rows.
This leaves at least \(2l+u\) sites in \(C\), with slack at least one per occupied right coset even when its preimage is zero.
For \(h^d\), each distinct leading word of a basis gives at least \(2^{d-1}\) surviving maximal-length extensions on the left.
A full positive prefix and the remaining suffix are uniquely determined there, and different leading lengths yield different output lengths.
This verifies both bounds in (7a).

Projection of a relation onto its largest occupied \(b\) lands in \(h^{b-b'}R\) by left cancellation, including \(b'=0\) for the first index.
The kernel is the shorter relation space.
The resulting dimension losses add separately for each \(j\) by the module injection.
Adding the \(k|B^-|\) independent polynomial images gives (6), the stated improvement for gaps including the initial one and zero loss under the strict cardinality threshold.
For the expansion assertion take \(C_{jb}=c_{jb}F\) for the chosen shifts and a common finite nonempty \(F\).
Right multiplication preserves membership of the corrections in \(YR^k\).
For the union \(U_0\) of the shifted and corrected supports, \(B=U_0F\) therefore gives \(k|U_0 F|\ge mD|F|/2\).

For unrestricted multipliers in the original group the sink argument uses commutation of \(a\) with \(\Lambda\).
After removing polynomial preimages, the sink's retained difference has infinite support in some \(\Lambda t\).
A nonzero coefficient at \(x\) beyond the support radius of the numerator forces \(x\) to start positively.
Prefixing by a positive word \(v\) preserves the contributing terms, and C2537 (4) gives \(2^{-|v|}\) times a polynomial in \(|v|\) nonzero at zero.
Thus all sufficiently long positive words would have to be covered.
Comparing two words in one covering set gives \(vv_0^{-1}\) in the pullback of the indicated intersection, of infinite index by the sink condition.
On each such right coset space the adjoint average has no nonzero fixed vector by equality in the Hilbert space triangle inequality and transitivity.
Telescoping on the dense range of the difference from the identity gives vanishing Cesàro probabilities, contradicting a finite cover.
This proves the stated necessary cycle condition, including loops.
In the product case the two conjugated groups at distinct sites lie in distinct coordinate groups, precluding even a single arrow.

### Actual circuit and limits

After removing the common right power at a stage, the outer variables are scalar and each diagonal pivot inverse acts within its own arithmetic copy.
The gates and copies there use only that group's labels.
The inverse diagonal translations precede the sum of the two outputs, with at most the adjacent stage added in a connecting equation.
Commuting triangle differences give at most two translates per term.
Each balanced word prefix translates a single input, and sums have boundedly many original terms by the absolute row bounds for the triangle and Gram matrix.
The fixed degree bound gives boundedly many rounds of row and column splitting.
Paths and degree blocks use boundedly many inputs, and even a growing final block has forcing from just one previous column.
These checks bound both the number of stage indices and the number of factor cosets in a row across all trial columns.
For a fixed output coordinate and coset, each support element of \(Y\) and ordinary input coordinate selects at most one such row.

In the free product forest, rotating an active edge out of the spanned subtree at an unmarked vertex would leave no second active predecessor and no forcing at the rotated edge.
Equation (1) excludes this, so every leaf is marked.
At two unmarked ends of degree two the forward rotations use the other incident edges.
Infinite order excludes both inverse rotations there, forcing \(2t_b(g)=t_{b-1}(g)\) from zero.
Thus every active edge meets a mark or a branch vertex.
The total positive excess of degrees over two is bounded by the leaf count, giving the bound \(5a_0\) in (8).
With no marks the recurrence gives zero throughout.
Otherwise a nonzero \(t_b\) must follow a nonzero \(v_i\) with \(b-i\le 2+\lfloor\log_2(5a_0)\rfloor\), by the longest word estimate on the intervening zero steps.
This proves uniformity also for pairs of indices and group elements.

The upper estimate uses exactly (1) with bounded \(k,|S|\).
Only \(O(N)\) output positions can receive forcing, and the long summands already contain the \(mD\) original coordinates for \(0\le t<m\) at the specified parameters.
There is no contradiction with the lower count and no resolution of either torsion-free assertion of A0006.

**Source scope.**
I found the direct mathematical inputs identified and applicable at the scopes below.
I used the stated free group division closure and the specified embeddings and circuit constructions as inputs, without a fresh audit of their underlying sources.
C2518 supplies a comparison only.
The search narrative contributes no theorem and was outside the verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2583 statement](../../claims/Yin_C_A2583_v1.md#statement) | All hypotheses, quantifiers, conclusions and limitations. |
| [Finding](#finding) | [C2583 argument](../../claims/Yin_C_A2583_v1.md#argument) | Whole proof, (1) through (8) including (7a), corollaries and actual circuit. |
| [Finding](#finding) | [A0006 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Comparison with both torsion-free questions only. |
| [Finding](#finding) | [C2006 statement](../../claims/Yin_C_A2006_v1.md#statement) | Original setting, parameters, free letters and triangle lift. |
| [Finding](#finding) | [C2006 columns](../../claims/Yin_C_A2006_v1.md#the-finite-input-columns) | Trial rows, right powers in (7), preserved coordinates and bounded stage count. |
| [Finding](#finding) | [C2006 module](../../claims/Yin_C_A2006_v1.md#the-right-module) | Injection over the original coefficient ring and its extension here. |
| [Finding](#finding) | [C2006 walks](../../claims/Yin_C_A2006_v1.md#closed-paths-in-the-actual-translation-graph) | Comparison of killed walks and the change to square summable data. |
| [Finding](#finding) | [C2006 exponents](../../claims/Yin_C_A2006_v1.md#recovering-the-logarithm-from-the-exponent) | Right multiplication and longest words. |
| [Finding](#finding) | [C2575 section](../../claims/Yin_C_A2575_v1.md#the-full-section) | Product, shifts and representative projections in (1). |
| [Finding](#finding) | [C655 free groups](../../claims/Yin_C_A0655_v1.md#the-free-group-inputs) | Division closure for subgroups acting freely on the tree. |
| [Finding](#finding) | [C1222 copies](../../claims/Yin_C_A1222_v1.md#an-invertible-output-with-a-small-pivot-cost) | Free factors, diagonal pivots, final translations and bounded inverse of the free operator. |
| [Finding](#finding) | [C1222 stages](../../claims/Yin_C_A1222_v1.md#connecting-successive-outputs) | Adjacent variables and gate copies. |
| [Finding](#finding) | [C1222 augmentation](../../claims/Yin_C_A1222_v1.md#identity-augmentation-and-bounded-multiplicity-of-labels) | Direct product and absolute row bounds. |
| [Finding](#finding) | [C1222 generators](../../claims/Yin_C_A1222_v1.md#one-fixed-pair-of-generators) | Embedded groups and fixed marking for the sparse construction. |
| [Finding](#finding) | [C1108 matrix](../../claims/Yin_C_A1108_v1.md#the-integral-matrix-to-be-computed) | Diagonal arithmetic pivots and labels within one copy. |
| [Finding](#finding) | [C781 pencil](../../claims/Yin_C_A0781_v1.md#a-sparse-pencil-with-the-same-kernel-dimension) | Copies, word prefixes and bounded sums per original row. |
| [Finding](#finding) | [C1483 paths](../../claims/Yin_C_A1483_v1.md#sparse-signed-equations-and-positive-paths) | Row and column splits and positive paths. |
| [Finding](#finding) | [C1483 degrees](../../claims/Yin_C_A1483_v1.md#completing-degrees-without-changing-the-equations) | Fixed completion blocks. |
| [Finding](#finding) | [C1483 replacement](../../claims/Yin_C_A1483_v1.md#an-edge-replacement-of-prescribed-girth) | One old column per final block. |
| [Finding](#finding) | [C1484 lifts](../../claims/Yin_C_A1484_v1.md#effect-on-the-whole-list) | Use of the growing edge blocks on the actual pencil. |
| [Finding](#finding) | [C2537 setup](../../claims/Yin_C_A2537_v1.md#setup) | Original stage rows and their count. |
| [Finding](#finding) | [C2537 coefficients](../../claims/Yin_C_A2537_v1.md#coefficients-on-the-free-group) | Formula (4), rationality and positive prefixes. |
| [Finding](#finding) | [C2518 comparison](../../claims/Yin_C_A2518_v1.md#the-collision-forced-by-simultaneous-divisibility) | Earlier repeated path conclusion only. |
