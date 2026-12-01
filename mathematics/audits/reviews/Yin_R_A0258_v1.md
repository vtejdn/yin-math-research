---
author: Yin
---

# Independent review of the finite row-elimination obstruction at a four-cycle core

Review performed at 2026-12-01T18:37 UTC for Yin.
The inspected target is [L_A0081 v2, Scope and conclusion](../../ledger/Yin_L_A0081_v2.md#scope-and-conclusion) and its entire [Argument](../../ledger/Yin_L_A0081_v2.md#argument), as present at this time.
The reviewer was outside development of this argument and received no draft, development discussion, proposer explanation or earlier review conclusion about it.
The fixed statement and proof were read first, followed by the necessary retained interfaces and comparison statements.
This is an independent whole-argument inspection of this failure record, not an audit of every theorem mentioned in its comparison paragraphs.

## No finite scalar row elimination at the surviving core

The stated obstruction is correct under the retained torsion-free, scalar regular-injectivity and surviving noninteger-rank four-cycle hypotheses.
No mathematical correction is required at that scope.
The new conclusion excludes the specified finite group-ring row-combination mechanism.
It neither excludes a noninteger-rank core nor supplies a proof of subgroup descent or of A0001.
The following checks establish that conclusion and its boundaries.

### Reduction, noninteger rank and the necessary free faces

C_A0266 v3 reduces a connected component with at most four independent term-graph cycles to integer-rank cases or to the displayed nine-monomial three-square core, without changing the ambient group.
Its leaf removals and binary propagation preserve the tracked equations with scalar group-monomial coordinate maps.
The surviving three-row pattern is exactly the complete bipartite graph on three row and three column vertices.
Row and column monomial gauges normalize the first row and column to ones, and the final constant pivot gives exactly the matrix (1).
The relation between ranks is \(\operatorname{rk}_G H=1+\operatorname{rk}_G C\).
Singleton reductions by general scalar affiliated inverses in the case analysis of C_A0266 dispose of integer-rank cases; they do not supply an unrecorded coordinate identification for the surviving core.

If one of the four entries of \(C\) were zero, a nonzero singleton scalar pivot or a zero row would reduce its rank to an integer under scalar injectivity.
Thus all four entries are nonzero in the case under review.
A regularly injective scalar in the finite group von Neumann algebra has dense range by equality of the traces of its initial and final support projections, and is therefore a unit in the affiliated algebra.
This is the actual hypothesis permitting the Schur inverse; torsion-freeness alone is not substituted for scalar regular injectivity.
The resulting noninteger two-square rank lies strictly between one and two, so its nullity lies strictly between zero and one.

The free-face test in C_A0273 requires both scalar injectivity and noninteger rank, exactly as retained here.
In the present normalization, the first two columns have fundamental labels \(u,w\), and the first and third columns have labels \(v,z\).
The face formed by the first two rows has labels \(u,v\).
Hence the three free-pair applications in the target have the correct directions and labels.
Nonzero complex coefficients do not change the injectivity of these face-label homomorphisms.

The invoked free-face proof was checked at this interface.
If a face pair fails to be free, C_A0166 supplies a common multiple for the weighted nonzero binomials; the trivial-label and equal-up-to-inverse cases commute and are treated separately.
Taking adjoints gives the required right multiple for a row.
The resulting group-ring kernel column has a nonzero scalar coordinate, hence an affiliated unit coordinate, and generates the full one-dimensional affiliated row kernel.
The other row evaluates on that column to a scalar group-ring element, which is zero or an affiliated unit.
The two-square nullity is then an integer, contradicting the selected case.
This confirms the necessity of the free faces, rather than assuming them merely from a visual four-cycle drawing.

### Ambient cosets and the weighted tree argument

For \(K=\langle s,t\rangle\cong F_2\), the correct decomposition for the equation \(f(\lambda s-1)+g(\mu t-1)=0\) is into left cosets \(rK\).
Both denominators multiply on the right, so every summand remains in its own coset.
The equation therefore separates into finitely many equations in \(\mathbb CK\), independently of any relations connecting other ambient labels.
This uses the embedding of the specified free subgroup and imposes no amalgamated-product normal form on \(G\).

Within \(K\), the coefficient at \(k\) contributes the edge from \(k\) to \(ks\), or from \(k\) to \(kt\), with the two endpoint coefficients \(-1,\lambda\) or \(-1,\mu\).
Freeness ensures that these occupied edges form a finite subgraph of a tree and that no distinct chosen edge is merely the same unoriented edge with an opposite parametrization.
Every nonempty finite forest has a vertex incident to exactly one occupied edge.
At this vertex the edge coefficient is nonzero and so is the applicable endpoint weight.
No other occupied edge can cancel it.
Thus the weighted boundary cannot vanish unless every edge coefficient is zero.
No restriction on the arguments or moduli of the nonzero weights is used.

This proves the stronger assertion (3), including injectivity of the pair of left coefficients, and not only that two principal left ideals have trivial intersection.
Applying it to \((u,w)\) and \((v,z)\) gives both intersections in (4).
Consequently either coordinate of \((f,g)C\) can vanish only for \(f=g=0\).
The row module intersects each coordinate axis only at zero.
A finite derivation using only left group-ring linear combinations of these two equations remains in that row module, including combinations through redundant equations.
The conclusion does not extend to an arbitrary logical deduction, division by a nonunit of the group ring, a changed set of unknowns, or an additional independent equation from the second complete pencil.

### Schur elimination and the side of kernel vectors

The affiliated pivot formula is correctly ordered:
\[
 x_2=-a^{-1}b x_3,\qquad
 S=d-ca^{-1}b,\qquad Sx_3=0.
\]
Invertible triangular operations over the affiliated algebra reduce \(C\) to \(\operatorname{diag}(a,S)\).
Thus \(\operatorname{rk}_G C=1+\operatorname{rk}_G S\) and the two kernels have the same regular dimension.
These are affiliated module statements and do not require a Hilbert-space kernel vector to belong to the domain of every separately written unbounded inverse.
The last-coordinate map is injective on the original Hilbert kernel because \(a\) is injective; its closed image has the same dimension, and its affiliated module identifies with the kernel module of \(S\).
In particular the asserted half-trace equality is valid at nullity one half.
It asserts a dimension equality, not identity with an arbitrary original distinguished support projection.

For finite row clearing, the required equality is \(fa=gc\), and the resulting one-coordinate equation would be \((fb-gd)x_3=0\).
The first intersection in (4), together with (3), forces both coefficients to vanish.
The other column gives the same obstruction after exchanging residual coordinates; row permutations and nonzero scalar weights do not remove it.
The stopping conclusion is therefore justified for this specific common-left-multiple step.

For the kernel-column assertion, the equation \(ar+bs=0\) becomes \(r^*a^*+s^*b^*=0\) after taking adjoints.
Here \(a^*=\overline\alpha u^{-1}-1\) and \(b^*=\overline\beta v^{-1}-1\).
The pair \((u^{-1},v^{-1})\) is free whenever \((u,v)\) is free, and its weights are still nonzero.
Applying (3) on the left gives \(r^*=s^*=0\), as claimed.
This side change is essential; a left-ideal intersection cannot be used directly as a statement about right kernel columns.
The absence of finite group-ring kernel columns does not imply absence of an analytic or affiliated kernel.

### Cyclic intersections and distinguished coordinates

A cyclic intersection of the row-face groups \(\langle u,v\rangle\) and \(\langle w,z\rangle\) is distinct from the original common loop intersection of two complete affine pencils in C_A0359.
Neither identification is supplied by the rank reduction.
The tree argument already allows every ambient group-ring coefficient, so additional mixed relations or an additional cyclic-intersection hypothesis do not produce the forbidden common multiple while the necessary free column faces survive.

The target correctly preserves the separate coordinate-tracking obligation.
If a binary propagation stage writes a coordinate as \(\lambda g\) times its root variable, its closed image support is conjugated by \(g\).
The final pivot gives the original first coordinate as \(-x_2-x_3\), so its image is determined by this actual map on the correlated residual kernel, not by either coordinate support separately.
Passing to the adjoint exchanges the relevant kernel and image problems.
Consequently the subgroup support of an original anchor in C_A0359 cannot be assigned to an arbitrary \(p_{\ker S}\) solely from rank preservation.

The conditional rationality remark also has the correct side.
If \(p\) lies in the von Neumann algebra of an infinite cyclic subgroup \(K\) and \(qp=r\) for finite group-ring elements with \(q\ne0\), decompose \(q,r\) into their left-coset components over \(K\).
Choose a nonzero component of \(q\).
The equality on that coset gives a nonzero Laurent polynomial times \(p\) equal to another Laurent polynomial.
The first polynomial is invertible almost everywhere for Haar measure, so \(p\) is their rational quotient in the cyclic affiliated algebra.
The target does not claim that such a relation has been obtained from the core, or that no other method could obtain one.

### Retained exclusions and comparison boundaries

The C_A0277 v6 comparison matches its hypotheses: both row faces are free, their intersection is infinite cyclic, the combined tree distance is at least fourteen, and all four moduli are one.
Its explicitly stated neighborhood is a deviation at most \(2^{-17}\) in each of those four moduli.
The separate phase criterion uses the actual endpoint colors and restricted characters and may exclude half nullity at shorter lengths.
None of these conditions is replaced by the bare assertion that the intersection is cyclic.

The C_A0277 v7 comparison retains one balanced face and its weighted intersection mass condition \(\Xi\le1/(3\cdot2^{19})\).
For an infinite cyclic intersection, distance at least twenty-two in that face suffices by the stated axis formula; the other face permits arbitrary nonzero moduli.
These are exclusions of half nullity under their own hypotheses, not a new exclusion of every noninteger nullity.
The present review checks their applicability and the accuracy of this comparison, and does not newly certify their complete earlier proofs.

The C_A0353 example is likewise only a comparison.
Its chosen four-site pencil has an affiliated-unit Schur scalar but no clearing by nonzero group-ring multipliers on both sides, as stated in its specified example section.
It is not identified with the present four-binomial core.
The current argument obtains its own obstruction from the free-face necessity and the weighted tree, rather than inferring it from that different example.
The older L_A0081 v1 remains at its original Schur-boundary and denominator scope.

### Conclusion and verification limits

The complete selected argument establishes a genuine failure of the proposed finite row-elimination step, including the ambient-group and cyclic-intersection cases actually claimed.
It does not produce a new fractional-rank exclusion, a realization of a half kernel, or a universal failure of rational methods.
The instruction to stop the selected common-multiple search is supported by a proof of nonexistence of those multipliers under its stated hypotheses.
All decisive new calculations above were checked directly; no computation or formal verification is asserted.
The retained comparison theorems are used only at their explicit statements and scope, and no new external source input or unresolved attribution was needed.

## Review relationships

| Review | Relationship |
| --- | --- |
| [No finite scalar row elimination at the surviving core](#no-finite-scalar-row-elimination-at-the-surviving-core) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [No finite scalar row elimination at the surviving core](#no-finite-scalar-row-elimination-at-the-surviving-core) | [Scope and conclusion](../../ledger/Yin_L_A0081_v2.md#scope-and-conclusion) | Entire conditional obstruction and its limits. |
| [No finite scalar row elimination at the surviving core](#no-finite-scalar-row-elimination-at-the-surviving-core) | [Argument](../../ledger/Yin_L_A0081_v2.md#argument) | Whole argument, both left-ideal intersections, finite row-module scope, affiliated pivot, adjoint kernel-column assertion and cyclic/anchor boundaries. |
| [No finite scalar row elimination at the surviving core](#no-finite-scalar-row-elimination-at-the-surviving-core) | [Four-cycle hypothesis](../../claims/Yin_C_A0266_v3.md#statement) | Torsion-free scalar-injective scope and the surviving noninteger four-binomial core. |
| [No finite scalar row elimination at the surviving core](#no-finite-scalar-row-elimination-at-the-surviving-core) | [Branch reduction](../../claims/Yin_C_A0266_v3.md#reducing-the-branch-vertices) | Leaf and binary elimination, monomial coordinate maps and possible passage to the adjoint. |
| [No finite scalar row elimination at the surviving core](#no-finite-scalar-row-elimination-at-the-surviving-core) | [Nine-monomial survivor](../../claims/Yin_C_A0266_v3.md#the-only-three-row-pattern-left) | Surviving three-square shape, row/column gauges and the constant Schur reduction. |
| [No finite scalar row elimination at the surviving core](#no-finite-scalar-row-elimination-at-the-surviving-core) | [Coordinate-image boundary](../../claims/Yin_C_A0266_v3.md#returning-to-the-two-distinguished-coordinates) | Nonzero corner entries, fractional nullity and the actual last-coordinate image dimension, without transfer of an arbitrary original subgroup support. |
| [No finite scalar row elimination at the surviving core](#no-finite-scalar-row-elimination-at-the-surviving-core) | [Binary propagation](../../claims/Yin_C_A0266_v2.md#eliminating-rows-with-two-group-terms) | Monomial propagation and free or pinned root variables in the retained reduction. |
| [No finite scalar row elimination at the surviving core](#no-finite-scalar-row-elimination-at-the-surviving-core) | [Six free faces](../../claims/Yin_C_A0273_v1.md#the-two-row-and-two-column-subgroups) | Necessity of free label pairs under scalar injectivity and noninteger rank; correct row/column orientations. |
| [No finite scalar row elimination at the surviving core](#no-finite-scalar-row-elimination-at-the-surviving-core) | [Nonfree weighted pair](../../claims/Yin_C_A0166_v2.md#a-group-relation-gives-two-binomials-a-common-left-multiple) | Actual weighted common-multiple input used by the free-face proof, including its nonzero-scalar premise. |
| [No finite scalar row elimination at the surviving core](#no-finite-scalar-row-elimination-at-the-surviving-core) | [Original pencil intersections](../../claims/Yin_C_A0359_v1.md#statement) | Comparison of original complete-pencil loop intersections and their anchor supports with the distinct single-core face data. |
| [No finite scalar row elimination at the surviving core](#no-finite-scalar-row-elimination-at-the-surviving-core) | [Retained cyclic thresholds](../../claims/Yin_C_A0277_v6.md#statement) | Statement-level applicability of the combined-distance and modulus-neighborhood half-nullity exclusions. |
| [No finite scalar row elimination at the surviving core](#no-finite-scalar-row-elimination-at-the-surviving-core) | [Retained phase criterion](../../claims/Yin_C_A0277_v6.md#the-trace-on-the-common-cyclic-subgroup) | Actual unit-modulus phase/endpoint-color criterion; no new whole-proof review of C_A0277 v6. |
| [No finite scalar row elimination at the surviving core](#no-finite-scalar-row-elimination-at-the-surviving-core) | [One balanced face](../../claims/Yin_C_A0277_v7.md#statement) | Statement-level mass condition, distance twenty-two and arbitrary nonzero moduli in the other face; no new whole-proof review. |
| [No finite scalar row elimination at the surviving core](#no-finite-scalar-row-elimination-at-the-surviving-core) | [Different no-clearing example](../../claims/Yin_C_A0353_v1.md#a-mixed-pencil-with-no-two-sided-group-ring-denominator) | Scope comparison only with its affiliated-unit four-site Schur example, not identification with the current four-binomial core. |
