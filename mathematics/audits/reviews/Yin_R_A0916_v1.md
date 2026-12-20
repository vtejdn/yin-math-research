---
author: Yin
---

# Uniform comparison of affine slopes and projected solutions

## Finding

At 2026-12-20T14:06 UTC an isolated agent for Yin independently checked the full [statement](../../claims/Yin_C_A0958_v1.md#statement) and [argument](../../claims/Yin_C_A0958_v1.md#argument) in the [initial revision of C958](../../claims/Yin_C_A0958_v1.md#decision-initial) dated 2026-12-20T14:04 UTC.
The reviewer had no part in proof development and received the claim, review scope, rules and access to its mathematical inputs and the [A0009 contract](../../tasks/Yin_T_A0009_v1.md#contract).
The reviewer read the proposed statement and proof, then checked the relevant inputs without consulting proposer discussions, defenses or prior findings on C958.

**Mathematical conclusion.**
The equivalences and the necessary condition hold as stated.
The alphabet, matrix shapes, degrees and word length or template are fixed before the sequence limit.
The estimates allow coefficients to depend on the index, with the same coefficients on both sides.
They compare differences even if neither sequence has a limiting law.
The result extends a test of the contract to affiliated inputs and gives only the indicated direction for similarities.

**Compression and uniformity.**
The scalar logarithmic derivative on bounded inputs has integrand \(\epsilon^2/(s^2+\epsilon^2)\) at singular value \(s\), bounded by one.
Zero columns add their count to the summed trace and zero rows leave it unchanged.
The [affine substitution in C837](../../claims/Yin_C_A0837_v1.md#limits) uses a finite list of intermediate products bounded in terms of the alphabet, degree and shapes.
It remains exact in the affiliated ring since the new coordinates are specified by equations for successive products.
No estimate on the norm of a substituted operator enters.

In (5), \(AG^{-1/2}\) has kernel \(G^{1/2}P H^m\) in the underlying Hilbert space, a closed image since \(G\ge I\) is invertible.
The Gram operator of \(G^{1/2}P\) on this corner is \(PGP\ge P\).
Inserting the resulting range projection between the two \(G^{-1/2}\) factors leaves the inverse in the original corner, extended by zero even for \(P=0\).
The factored resolvent identity holds in the affiliated ring and gives bounded inverses.
The middle positive contractions decrease strongly to the kernel projection, so normality applies after bounded congruence.
At each index a common \(t\) gives a difference bounded by the supremum for the stacked pencil at a fixed size.
The bound survives \(t\to\infty\) for each pair of systems and each metric.
For \(G=I+sD\) the coefficients are traces of powers of the positive contraction \(PDP\) in the corner, with alternating signs and absolute values at most \(m\).
After subtraction of the lower terms and division by \(s^a\), their differences cost \(o(1)\) for fixed \(s>0\) by induction, and the higher terms cost at most \(2ms/(1-s)\).
Taking the upper limit in the index before decreasing \(s\) proves the uniform claim at each order.

**Eliminating witnesses.**
The [support identities](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns) identify the image of any affiliated matrix with its final support on right columns, so a coordinate image of a kernel is again a summand.
With \(E=P_W\), the map \(J=-C^\dagger BE\) satisfies \(J=JE\), \(CJ=-BE\) and \(\pi_{\ker C}J=0\).
Thus the scaled graph and the kernel of \(C\) give exactly the asserted orthogonal sum, including singular \(C\).
The [graph formula](../../claims/Yin_C_A0837_v1.md#graph-coordinates) applies on \(E\) since \(E+\delta^2J^*J\ge E\) there.
Its corner inverse converges in measure to \(E\) by spectral calculus, while \(\delta J\to0\) in measure.
The resulting projections converge in measure by continuity of multiplication.
For their difference \(Z\), a projection \(p\) from a measure neighborhood gives
\[
  \|Z\|_2^2\le {\rm t}(I)\|Zp\|^2+4{\rm t}(I-p),
\]
which suffices for convergence in trace Hilbert space and, by telescoping bounded products, for all fixed trace powers.
With \(D\) supported on retained coordinates the extra kernel block contributes zero for positive orders.
Every common \(\delta>0\) is among the coefficient choices for the affine estimate at that index.
Taking its limit preserves the same bound without any uniform estimate on \(J\).

**Joint entries and expressions.**
Positive definite strict contractions contain an open set in the Hermitian real form, so the supremum there detects every complex homogeneous polynomial of fixed order in the matrix entries.
Finite-dimensional norm equivalence gives a constant depending only on order and size.
On \(a\) copies of the direct sum \(Q\) of the desired projections the [cycle in C832](../../claims/Yin_C_A0832_v1.md#constant-directions-and-the-graph-of-the-generators) uses a contraction, with one matrix unit \(E_{u_i v_i}\) in each successive block.
The \(a\) diagonal contributions have equal trace by cyclicity and yield \(a\) times the trace of \(Q_{v_a u_1}Q_{v_1 u_2}\cdots Q_{v_{a-1}u_a}\), including the one-block case.
The indices permit independently chosen entries in order and adjoints reverse their indices.
Identifying coefficients across copies restricts an already uniform estimate.
Conversely the input diagonal of the graph projection sums to the required test after tracing.

For a template the graph induction in C837 uses the additional adjoint letters explicitly.
In the relative inverse step \(y=T^*w\) specifies membership in the initial summand, and \(T^*(Ty-v)=0\) fixes \(Ty\) to be the final component of \(v\).
This gives a unique \(y\) even for a rectangular or zero \(T\).
The number of auxiliary coordinates depends only on the template.
The graph and its output image therefore give the slope and the rank comparisons, respectively, and the affine templates give the converse to (3).
No adjoint letters have been introduced into (1) for the shorter list.

**Rectangular similarities.**
Write \(k=\operatorname{rank}(AS_l-S_mB)\).
The tensor rank estimate bounds \(k/n\) by the sum of the coordinate defects divided by \(n\), each weighted by at most \(\min(m,l)\).
The map \(v\mapsto(S_lv,S_mBv)\) is injective on the kernel of this difference, giving intersection dimension at least \(ln-k\) in two graphs of dimension \(ln\).
The difference of projections thus has rank at most \(2k\) and norm at most one.
Writing \(d=\|S-U\|<1\), the two directed distances for images of the same subspace are bounded by \(d/(1-d)\) and \(d\) since \(\|S^{-1}\|\le(1-d)^{-1}\).
Compression to the input block and division by \(n\) bound the total trace error by \(2k/n+l(d/(1-d)+d)\).
Unitary conjugation preserves the input trace.
This is uniform in \(L\) and applies to an enlarged alphabet only with the assumed defects on that list.

**Source scope.**
The [bounded germ in C844](../../claims/Yin_C_A0844_v1.md#which-germs-occur) uses the [coefficient identity in C832](../../claims/Yin_C_A0832_v1.md#finite-coefficients-at-the-zero-pencil) with the same unstarred markings and summed matrix trace.
It supplies context only.
The [JZ19 inspection](../literature/JZ19/Yin_U001.md#regular-closure-definitions) matches the inverse between supports used in C837, realized here by polar decomposition.
The [FK86 inspection](../literature/FK86/Yin_U001.md#measure-topology-interface) covers the topological star algebra of measurable operators and all affiliated operators for a finite trace, including finite matrix amplifications.
I accept these source inputs at the recorded scopes without a new audit of the original proofs.
I found no missing source input or unresolved step at the uses checked.
This review makes no assessment of Task completion.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0958_v1.md#statement) | All comparisons and their quantifiers, affiliated inputs, adjoint convention, rank consequence and finite-matrix necessity. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0958_v1.md#argument) | Whole proof including both fixed-index limits, compressed inverses, uniform coefficients, joint words, graph induction and rectangular estimates. |
| [Finding](#finding) | [C837](../../claims/Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Affiliated support identities, graph systems, projection formula and affine substitution at their uses. |
| [Finding](#finding) | [C832](../../claims/Yin_C_A0832_v1.md#constant-directions-and-the-graph-of-the-generators) | Matrix cycles for joint projection entries. |
| [Finding](#finding) | [FK86](../literature/FK86/Yin_U001.md#measure-topology-interface) | Measure topology and multiplication on finite amplifications. |
| [Finding](#finding) | [C844](../../claims/Yin_C_A0844_v1.md#decision-reviewed-spectral-model) | Bounded marked germ for the introductory comparison. |
