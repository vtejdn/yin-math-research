---
author: Yin
---

# Separation in measure from a repeated scalar in C3036 v1

## Finding

At 2027-01-02T06:28 UTC I found the full statement and argument of C3036 v1 valid with the fixed inputs below.
I performed this initial independent review in an isolated agent context and took no part in developing the proof.
I received the fixed mathematical sections, the Task contract and the applicable rules without development discussions, assessments or prior review conclusions on C3036.
I checked the new reasoning throughout and the applicability of the cited results, taking the upstream results as given.

### The limiting projection

At bounded height one can pad the chains by equality.
Each fixed complex affine pencil eventually meets its own length bound in C3033, and its parameter cost is then constant, including at a zero of a listed polynomial.
The mass missed by a continuous cutoff rising from zero to one by \(e^{-T}\) is at most \(L_-/T\) on this tail.
Word convergence gives weak convergence on a common compact interval, so taking the limit first for each cutoff and then increasing \(T\) gives the required pointwise pencil ranks.
Right cosets preserve the regular laws, including graph projections, on restriction to the marked subgroups.

The locally indicable marked limit satisfies C3033 at height zero with zero length.
Thus each finite expression in the regular closure has integral rank, and the rank closure adds no elements since distinct elements have distance at least one.
This verifies the lattice hypothesis of C2148 with denominator one.
Its part 2 compares all fixed products of graph entries at matching, arbitrarily varying parameters.
C973 applies to the graphs on the fixed limit tuple, with adjoints available, and gives a subsequential trace Hilbert space limit over that regular closure.
Boundedness passes all moments to this limit, and its trace is \(k\) by the injective input projection with dense image on each graph.

The bounded moment construction in C726 uses just the left and right multiplication bounds for this step.
It realizes the joint limit with \(d_j\) without any determinant assumption on that enlarged tuple.
The marginal law of \(P\) transfers the integral ranks by the bounded Gram laws, while (1) transfers \(r(d)=\alpha\) by the cutoff argument.
Uniform approximation of the inverse on the spectrum of \(I+d_j^*d_j\) also transfers the joint moments with the graph projection of \(d_j I_k\).

For (5), each row adds at most one to rank and zero gain preserves the joint kernel by faithfulness.
The selected output coordinates on the intersection therefore have image dimension at most \(r'\alpha\), and their kernel injects by the selected input coordinates into \(k-r'\) copies of \(\ker d\).
This allows vertical vectors in the limiting range.
The lower spectral subspace for the difference lifts to a closed graph subspace of the same dimension since the perturbation is bounded and input projection inverts the lift there.
Adjoining the orthogonal complement of the graph gives the C448 bound for the bounded product \((I-Q_j)P_j\).
At each \(\eta>0\), weak convergence on the chosen subsequence gives the limiting law mass at least \(2k-\liminf_j\Delta_{\delta_j}(X_j-d_j I_k)\) on the closed interval \([0,\eta]\), since eventually \(\delta_j\le\eta\).
Decreasing the threshold to zero gives the kernel, which splits as the complement of \(P\) and the graph intersection.
Removing the former dimension \(k\) and using (5) yields (2).
The countersequence with both length fraction and threshold \(1/j\) respects the fixed sublevel bound, and zero as test expression attains \(k/2\) for half-trace projections.

### The quantitative bound and the systems

The finite column choices for \(X\) and \(I-XX^\dagger\) allow a common computable length fraction and polynomial cost by C3033.
The chosen columns have zero kernel by their full column ranks.
Each spectral exclusion costs at most its corresponding logarithmic integral divided by \(s\), also for image constraints by taking the kernel of the excluded projection composed with the bounded map.
The two input spaces are orthogonal even for overlapping coordinate lists by the zero and positive spectral spaces of \(|d|\).
The closed product with the coordinate inclusion gives the asserted domain on the first space, and the upper spectral cut for \(X\) gives it on the second.
Since the same \(d\) acts on each coordinate, projecting off the range of \(X\) gives \(Qw=-QFdv\).
The lower cuts on \(QF\) and \(d\) then give \(\|v\|\le e^{2s}\|w\|\).
Then \(\|u\|\le(e^s+2e^{4s})\|w\|\), yielding the strict separation at \(e^{-6s}\).
The losses sum to the error in (3), including empty column lists.
In the excluded small \(t\) range a constant at least \(12k\) suffices since \(H_X\ge1\).
Infinite \(L_-(d)\) gives a vacuous bound, and nonzero integer polynomial values have modulus at least one for integer parameters.

The comparison projection has trace one half by exchangeability and absence of ties on the two independent circle coordinates.
For both actions in C3035 the inversion has length zero and the six lamps have the fixed joint law in C2622.
Consequently \(U=Vp\) has rank one half and \(L_-(U)\le L_-(V)\) by commutation and injectivity of \(V\).
Intersection of the two lower singular subspaces gives the factor two in both threshold and count under conjugate subtraction.
This halves the bound to \(k/4\), with \(t-\log 2\) comparable to \(t\) for \(t\ge2\) and the bounded remaining range absorbed in the constant.
Subtracting \(A\) uses only a fixed number of bounded-length letters for large \(R\).
For the constructed \(Z\) with entry \(\pm p\), requiring the coordinate input to lie in the full lower singular subspace costs at most the full upper count, and output compression is contractive.
This gives the scalar bound \(1/2\) for the full comparison system.

These are separation estimates for fixed forms under the specified length conditions.
They do not resolve the determinant questions in A0006 v2 or constitute a review of the upstream proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C3036 statement](../../claims/Yin_C_A3036_v1.md#statement) | All hypotheses, parameters, thresholds, uniformity, sharpness and system conclusions. |
| [Finding](#finding) | [C3036 argument](../../claims/Yin_C_A3036_v1.md#argument) | Entire proof of (2)–(5) and the consequences for the full systems. |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Trace convention and distinction from the full determinant questions. |
| [Finding](#finding) | [C3033](../../claims/Yin_C_A3033_v1.md#a-condition-on-finite-sets) | Condition (1), estimate (2), computability and marked limits. |
| [Finding](#finding) | [C2148](../../claims/Yin_C_A2148_v1.md#discrete-limiting-ranks) | Part 2 for products of graph entries at moving common parameters. |
| [Finding](#finding) | [C973](../../claims/Yin_C_A0973_v1.md#compactness-and-approximation-by-smaller-submodules) | Parts 1–2 for graph projections over the fixed limit tuple. |
| [Finding](#finding) | [C726](../../claims/Yin_C_A0726_v1.md#uniform-control-for-fixed-systems-and-their-rank-limits) | Realization of bounded limiting moments only. |
| [Finding](#finding) | [C448](../../claims/Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold) | Closed threshold estimate (4) for a bounded operator. |
| [Finding](#finding) | [C3035 systems](../../claims/Yin_C_A3035_v1.md#statement) | Both systems, the length hypotheses and the comparison entry. |
| [Finding](#finding) | [C3035 comparison](../../claims/Yin_C_A3035_v1.md#the-interval-matrix-and-its-counts) | Choice of a separate variable giving the entry \(-p\). |
| [Finding](#finding) | [C3035 operations](../../claims/Yin_C_A3035_v1.md#smooth-input-and-remaining-group-operations) | Sign change, fixed lamp law and bounded-length integral part for both actions. |
| [Finding](#finding) | [C2622](../../claims/Yin_C_A2622_v1.md#operations-on-the-lamps) | Identity (6), the abelian factors and the logarithmic bound. |
