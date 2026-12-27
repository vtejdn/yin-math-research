---
author: Yin
---

# Proper subgroups of bounded rank and generating tuples in the matching law

## Finding

At 2026-12-27T19:24 UTC I independently reviewed for Yin the full statement and argument of [Yin_C_A2122_v1 at its initial decision](../../claims/Yin_C_A2122_v1.md#decision-initial) of 2026-12-27T19:21 UTC.
I worked in a separate context and took no part in developing the proof.
I formed my mathematical judgment from the fixed text, the relevant Task contracts and the necessary mathematical inputs, without drafts, development discussion, author defenses or previous findings on this claim.
I then checked the selected decisions and review coverage of the eight direct dependencies.

**The argument proves the statement for every fixed positive integer \(r\).**
One event covers all the indicated proper subgroups, generating tuples and matrices at that bound.
The proof gives neither a single event for unbounded \(r\) nor a bound on the automorphisms relating generating tuples.

### The two uses of the graph alternative

The exceptional graphs form a finite list up to labelled isomorphism since \(m_r\) and the alphabet are fixed.
C2121 gives generation on their simultaneous event, including at \(\lambda=1\).
Every other graph used for a language excludes all such subgraphs by a deterministic condition.
Immersed paths are closed under taking nonempty subpaths and reversal, and counting distinct words only decreases the sum over paths.
Thus C2121 (4) gives \(B_r\epsilon L\theta_r^h\le L^2\theta_r^h\) for large \(L\).
The degree excess bounds the number of chains in terms of \(r\), counting one per circle component.
The polynomial subdivision factor fits the family bound when \(\epsilon\log(16516)<\kappa\) for C2115 with \(B=2,\theta=\theta_r\).
This uses the general substitution theorem, independently of its example through rank 62.

### The Nielsen class and the marking

Changing the basepoint conjugates the image by an element of \(G\).
For a generating tuple lift that element to the free group on \(d\) generators and use its inner automorphism.
Changes of basis on the first \(s\) generators extend over the padding.
A fold with distinct terminal vertices induces an isomorphism by the triangle expansion and collapse in C2114.
For parallel nonloop edges with equal terminals, placing one in a tree makes the generator from the other die, with the remaining generators mapping to a tree basis.
For two loops the based generators have the same image, so multiplying the second by the inverse of the first gives the same reduction.
An empty loop also gives a basis element with identity image.
Each rank loss would therefore give a smaller admissible rank after padding, even if \(s\) exceeds the minimum number of generators of \(G\).

For a singly used interval the two complementary paths avoid its interior.
Sending it to \(P_1^{-1}EP_2^{-1}\) and the new edge back to \(P_1IP_2\) preserves the endpoint maps, composes to the identity after cancellation and respects values in \(G\).
Appending a loop off the interval is inverted by appending its inverse, also when the replacement word has been reduced.
Contraction and pruning therefore leave the required class intact.
If an exceptional subgraph occurs, extending its tree exhibits its loop group as a free factor in the carrier.
Its image generates \(G\), so each additional generator can be multiplied by a word on this factor to kill its image.
These substitutions are invertible since they fix the factor.
A smaller factor contradicts minimality, and equality of ranks gives a listed tuple.
A proper image excludes the same subgraph at any basepoint.

The pairs of total rank and component count have at most \((r+1)^2\) values and improve monotonically with the budget.
The equal adjacent optima give a positive lower bound for \(\eta\) depending only on \(r,\epsilon\).
The graph maps preserve independent marked cycles in first homology.
After pruning, a merger would improve the component count at equal rank, an edge loss would improve marked size, and a vertex identification within a surviving component with no edge loss would increase rank.
Hence the marking embeds and a fold of the minimizer would decrease carrier size.
For the short path properties I use immersed paths as specified in C2116.
A repeated directed unmarked edge gives a cyclically immersed loop using it, and an excursion between marked vertices joins components or adds rank.
Either enlargement fits the larger budget, also in a relabelled portion before pruning.
Only the original marking needs the language estimate.

### Uniform path estimates

For a bounded component \(Z\) of rank \(k\) with \(c\) roots and marked rank \(a\), a rooted forest leaves \(b=k+c-1-a\) external generators.
Here \(a\ge c\) when the marking is present and \(c=1\) otherwise, so \(b\le r\).
Folding preserves path classes between every pair of roots and fixes the marked generators.
Thus C2116 (2) applies with exponent \(4b\) for \(b>0\), with the identity map for \(b=0\).
On lengths \(O(UL)\) subdivision at scale \(\eta L\) gives \(O_r(1+U)\) external occurrences with constants allowed to depend on the lower bound for \(\eta\).
Two surviving marked factors of the original spelling cannot enter the same marked product, since the intervening reduced word contains an external letter and the inverse map fixes the marked subgroup pointwise.
The loss of their intrinsic lengths is therefore bounded by the inserted marked lengths by the triangle inequality.
This gives C2116 (4)–(6) with a fixed polynomial and no extra power of \(L\).

For each fixed \(T_0\) the same subdivision gives boundedly many pieces, since a whole unmarked chain uses a directed edge and there are at most two partial chains per piece outside the single marked visit.
An empty geodesic representative for a nonempty immersed loop would contradict injectivity into \(F\) after the simultaneous substitution and folding.
For a path with geodesic representative \(V\), put \(s=|V|/L\).
The singly used end portions cost at most \(2sL\) by the shortcut.
In the overlap case the middle loop has nontrivial substituted value \(w\).
With the first budget \(M\) of C2116 (9), the displacement at \(f(u)^{-1}\) is at most \(3M\).
The axis of \(w\) lies in the lifted folded component and each vertex there is within \(M\) of a lift of the attachment.
Thus a loop from that component gives a replacement of length at most \(3M/2+M\), bounding the original overlap by \(3M\).
The second list can include it.
The two successive bounds of C2115 cost \(O_B(\log^9(2+s))\) in logarithm after dividing lengths by \(L\), even after the fixed polynomial above.
The constants are independent of \(T_0\).

On a failing subsequence for each integer carrier constant one can impose all fixed events with both system bounds up to that integer before choosing a sample.
The topology and bounded length ratios may then be selected on a subsequence.
The junction estimate starts at scale \(O(1+\log T)\) in units of \(L\), so the two uses of (3) cost \(O((1+\log\log T)^{81})=o(\log T)\) in logarithm.
Fixing \(T\) and then taking \(T_0=4T\) is consequently legitimate.
C2116 gives progress at least \(L\) per arc of length between \(TL\) and \(2TL\), yielding displacement at least \(|P|/(2T)\).
Together with short loop exclusion this gives an injective carrier.
It contradicts the diverging failed constants in the proper case and nonfreeness in the generating case.

### Sections and matrices

The immersed universal cover gives C2118 (4) with the uniform constant just obtained.
Its two conjugator arguments need only this tree inequality, thinness, the relation bound and the empty-language substitutions.
Their system bounds are fixed after \(A_r\) is fixed.
In particular the common lift on the short ball follows by comparing the two representatives at total length at most \((30B+1)\eta_r L<\gamma_0L\) in the notation of C2118.
This includes the trivial subgroup.
Restriction to \(J\le H\) preserves the hull bound.
A shortest-path tree in the coset graph bounds each basis loop used by a lifted element by that element's lifted length, giving the simultaneous short free factors.
The lifted generating paths lie within \(C_r S\) of the orbit and the chord estimate adds \(O_r(L)\).

For free \(H\), elimination over its division ring gives integral rank and the Gram projection on independent kernel columns.
Right cosets preserve the actual affiliated inverses, and the identity coset gives the summed trace and singular law.
Regularity gives deletion on \(H\).
The integral logarithm uses the kernel-omitted convention of C2111, also for rectangular matrices via the input Gram matrix.
With left action, going from the root to \(j\), crossing to \(i\) and returning gives \(x_i^{-1}g x_j\).
This equals the identity on tree edges, and inserting tree paths shows that the remaining labels generate the loop group.
The column unitary transports the projection within matrices over \(D_G\).
Disjoint blocks add ranks and logarithms, and isolated columns give identity projections.
Thus a failure requires a full image and at least 63 nontree edges in one component.
For the final bounded-support observation each occupied integral label costs at least one in the coefficient sum.
A bound on distinct complex labels gives the rank and projection assertions.

These conclusions are partial for [A0001](../../tasks/Yin_T_A0001_v1.md#contract), [A0003 v3](../../tasks/Yin_T_A0003_v3.md#contract) and [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract).

### Source scope

I checked the selected applications against [R2075](Yin_R_A2075_v1.md#finding), [R2083](Yin_R_A2083_v1.md#finding), [R2084](Yin_R_A2084_v1.md#finding), [R2085](Yin_R_A2085_v1.md#finding), [R2086](Yin_R_A2086_v1.md#finding), [R2087](Yin_R_A2087_v1.md#finding), [R2090](Yin_R_A2090_v1.md#finding) and [R2080](Yin_R_A2080_v1.md#finding) at their recorded scopes.
The finite-rank extensions of the arguments of C2116 and C2118 were checked here.
C2111 includes the Sch01 attribution identified in R2080.
I found no missing substantive source for the new deductions.
I used the accepted project inputs without a fresh audit of the papers underlying them.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2122_v1.md#statement) | All proper images at each fixed generator bound, uniform sections and geometry, finite Nielsen representatives, matrix consequences and component obstruction. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2122_v1.md#argument) | Whole proof including the deterministic family, all carrier changes, uniform path estimates, sections, tree labels and bounded support consequences. |
| [Finding](#finding) | [C2106](../../claims/Yin_C_A2106_v1.md#decision-reviewed-weighted-words) | Matching law, quotient, signed alphabet, turn products and shortest reduced relation. |
| [Finding](#finding) | [C2114](../../claims/Yin_C_A2114_v1.md#decision-reviewed-free-pairs) | Vertex thinness at scale L, junction inequalities and the fold with distinct terminals. |
| [Finding](#finding) | [C2115](../../claims/Yin_C_A2115_v1.md#decision-reviewed-literal-paths) | General deterministic families, literal pieces, shared substitutions, selected lengths independent of system bounds and empty-language systems. |
| [Finding](#finding) | [C2116](../../claims/Yin_C_A2116_v1.md#decision-reviewed-free-subgroups) | Marking, relative inverse bound, intrinsic lengths, long ends, two lists and arbitrary paths with the rank and Nielsen hypotheses checked here. |
| [Finding](#finding) | [C2117](../../claims/Yin_C_A2117_v1.md#decision-reviewed-minimum-generators) | Ambient nonfreeness and minimum of 63 for arbitrary generators. |
| [Finding](#finding) | [C2118](../../claims/Yin_C_A2118_v1.md#decision-reviewed-short-sections) | Argument from the uniform tree estimate to the section, short lifts, hull, free factors, bases and quasiconvexity. |
| [Finding](#finding) | [C2121](../../claims/Yin_C_A2121_v1.md#decision-reviewed-loop-dichotomy) | Bounded-rank subgraph alternative, decay of path sums and generation for each fixed exceptional graph including equality. |
| [Finding](#finding) | [C2111](../../claims/Yin_C_A2111_v1.md#decision-reviewed-adaptive-subgroups) | Free subgroup argument for integer rank, actual division closure, deletion on the subgroup, omitted-zero sign and transport to ambient blocks. |
