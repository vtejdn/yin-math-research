---
author: Yin
---

# Independent review of spellings in 65 ordinary inverse pairs

## Finding

At 2026-12-27T19:11 UTC I completed an independent review for Yin of the full statement and argument in [C2119 v1, initial decision](../../claims/Yin_C_A2119_v1.md#decision-initial), dated 2026-12-27T19:08 UTC.
I was a separate agent outside proof development.
I formed my first findings from the fixed mathematics, the relevant contracts and primary sources, without development dialogue, drafts, strategy material or a prior review of this claim.
I then checked the selected decisions and review coverage of the inputs.
I find (1)–(3), the simultaneous assertions and the simple cycle witnesses correct as stated.

### Prescribing edges

In the second graph the number of vertices carrying both outgoing slots of a reduced turn is exactly \(Nw(t,u)\).
On the first side this is an upper bound.
Both assertions follow from the common pool size and the conditional frequencies on page 4 of Ope26f.
In particular \(w\ge 1/129\) on reduced turns in the second graph, including turns involving the three extras.
With \(\eta=1-2c_0\log132>0\), the ball error in Lemma 2.2 divided by \(N\) is \(O(n^{-\eta})\).
Multiplication of the successive upper bounds costs a relative \(O(Ln^{-\eta}+L^2/n)\) for \(O(L)\) prescriptions, with zero probability if a prefix fails.

For the converse, a path of length at most \(L\) in the preceding list between the next endpoints would close a cycle of length at most \(L+1\) in the full list.
In the exploration every history of positive probability fixes just the revealed pairs when the next slot is chosen deterministically from the history.
The lemma still gives \(O(1/n)\) per forbidden vertex since the number of additional pairs is \(O(132^{L+1})=o(n)\).
Absent a forbidden reveal, the newly explored edges form trees attached to the old graph, including the two endpoints among the old vertices.
This proves (5) with a polynomial saving in \(n\).

If \(d(x,y)>L\), the two old pairs have four distinct endpoints by the distance and girth conditions.
Slot compatibility leaves both pairs available for exchange.
After deletion a short cycle using only \(vu\) would give a path from \(x\) to \(y\) of length at most \(L\) by adjoining \(xu\) and \(vy\).
The edge \(xy\) alone is excluded directly by distance.
With both new edges, the two complementary paths either replace the two deleted edges separately, each requiring length at least \(L-1\), or one joins \(x\) to \(v\) and the other \(u\) to \(y\).
In the latter case either path of a short cycle can be extended by one old edge to contradict the distance.
Specifying the other output pair in its fixed orientation determines the inverse exchange.
Thus at least a fraction \(1-O((s+2+132^{L+1})132^{L+1}/n)\) of the prefix space maps into the desired subset with multiplicity at most \(N\).
This gives feasibility inductively and the stated lower bound after multiplication with a smaller positive exponent.

### Counting the witnesses

For \(a=|W|\) and \(b=h-a\ge2\), the number of permitted words \(P\) lies between \(129\cdot129^{b-2}\cdot128\) and \(130\cdot129^{b-1}\).
Their internal weight is \(129^{1-b}\), and the other \(a+1\) factors lie in \([1/129,1]\).
The total for one length is between \((128/129)129^{-a}\) and \(130\).
The distinct vertex restriction costs relative \(O(h^2/n)\) because every pool has at least \(N/129\) choices.
Cyclic reduction separates the two slots at each vertex.
The prescriptions themselves form a simple cycle of length at least \(L+2\), so the lower estimate applies.
There are \(\lceil\sqrt L\rceil-1\) lengths, giving (6).

The gap outside the span of the missing letters contains at least \(h-a\) edges in \(S\) and exceeds every other gap.
Even for one missing letter this specifies the first such occurrence in each direction and hence the start by its offset in \(W\).
Opposite readings would identify the nonempty reduced span with its inverse, impossible by the middle letter or middle pair.
This justifies a diagonal contribution of exactly \(\mathbb E X\).
Disjoint cycles use the joint upper estimate, giving at most \((1+O(n^{-\delta}))Z^2\) after decreasing \(\delta\) if needed.

Distinct meeting cycles give independent binary cycle vectors, so their connected union has \(v'-e\le-1\).
Its girth and total size bound the number of chains by C2114 (1).
Marking the prescribed endpoints leaves boundedly many chains, and each simple walk uses a bounded list of whole oriented chains.
Lengths and marks therefore cost only a fixed power of \(L\).
For \(k\) chains the \(e-k\) interior choices and (4) leave the factor \(n^{v'-e}\rho^{-k}\) times the internal weights and a bounded error, also allowing a bounded number of side choices in (7).
A chain traversed by a prescribed interval has at most one possible word in a fixed orientation.
On every other chain of positive length \(j\) the weight sum is exactly \(130\cdot129^{j-1}129^{1-j}=130\).
This proves the intersecting pair bound.
The diagonal divided by the squared mean costs \(O(129^a/\sqrt L)\).
After the union bound the corresponding power of \(L\) is at most \(\log(16516\cdot129)/100-1/2<0\), and the other errors still vanish since \(L=O(\log n)\).
The number of choices of \(S\) is independent of \(n\).

### Excluding shorter spellings

Only lengths at most \(L\) require consideration in (1).
Free and cyclic reduction remove common ends and possibly conjugating ends of one surviving string.
Distinctness in \(F\) ensures a nonempty cyclic word, still with at most the two indicated intervals, also after inversion on the outer disk.
On the geometric event the reduced picture has inner length at most \(2D_0L\), hence boundedly many inner disks and arc intervals.
The image graph has minimum degree at least two by cyclic immersion and contains a cycle, so \(L\le E\le2D_0L\).
Two visits to the same directed edge in one immersed walk give a nonempty closed nonbacktracking segment between their starts, of length at least \(L\).
After marking starts, C2114 (1) therefore bounds the number of traversals as well as chains.
Their data and the interval pairings have polynomially many specifications, independently of the constant sought in (1).

Reduction (R2) applies also to an arc within a single inner disk.
Consequently the singleton edge positions are exactly those outside the projections of all inner-to-inner arc ends.
Projecting the ends after splitting at traversals and outer interval boundaries requires boundedly many cuts.
Transitive identifications cannot change singleton status for any edge outside those projections.
Each singleton consumes a distinct outer occurrence.
At most \(a'\) singletons meet the unrestricted interval.
The remaining singletons number at most \(h'\) and have letters in \(S\) by inverse closure.
Outer-to-outer arcs only reduce the available occurrences.
Dropping all unused outer constraints gives an upper bound without summing arbitrary outer labels.

The unrestricted singleton cost is at most \(16516^{a'}\), and the remaining singleton intervals cost at most \(130\) apiece.
On deleting these whole singleton classes every remaining signed class has at least two members.
C2115 (4) applies to the residual strings with zero singletons, including strings shorter than \(L\), independently of any language contraction.
In the underlying calculation the loss from the exceptional turns and isolated variables is at most \(0.0012+10^{-5}\) per position against \(\log(129/\sqrt{16516})>0.0037\), sufficient for \(0.002\).
The factor \(n^{v'-E}\) in (7) is at most one.
If a violation exists then \(h'<L-C(a'+\log L)\).
For a specification count \(O(L^K)\) the expected count of possible image embeddings is consequently bounded by a constant times
\[
 L^{K-0.002C}\max_{0\le a'\le L}
 \exp\big((\log 16516-0.002(C-1))a'\big).
\]
One fixed \(C>\max\{500K,1+500\log16516\}\) suffices.
These expectations use the original conditioned law, and the geometric exceptional event adds only \(o(1)\) to the probability bound.

### Scope and source checks

The cycle spells \(\pi(W)\) by \(P^{-1}\), and the presence of a missing letter ensures that any reduced \(S\)-spelling differs from \(W\) in \(F\).
This proves both sides of (2).
Taking \(W\) empty in (1) gives the relation bound.
Single letters give generation once \(m\ge1\), and partitioning a shortest \(T\)-word into blocks gives (3), including the identity with zero blocks.
Intersection with the event of C2116 uses only the union bound.

For [A0001](../../tasks/Yin_T_A0001_v1.md#contract), [A0003 v3](../../tasks/Yin_T_A0003_v3.md#contract) and [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract), rewriting leaves each group-ring entry and hence its convolution operator unchanged on the sampled group.
It supplies neither a fixed word template across samples nor a resolution of the three contracts.
C2117 identifies the omitted table entry only.

I found no missing source input at this scope.
I checked the 23 September 2026 Ope26f model, (2.5) and the proof of Lemma 2.2 on pages 4–6.
In MD26, arXiv v1, I checked the free picture definitions and the reduction moves on pages 13–14, including splitting at two occurrences on one disk.
I accept the geometric and interval inputs at statement and application depth from Lemmas 3.5 and 3.8 and Proposition 4.4 in the original model.
I checked the selected scope of [R2075](Yin_R_A2075_v1.md#finding), [R2083](Yin_R_A2083_v1.md#finding), [R2084](Yin_R_A2084_v1.md#finding) and [R2085](Yin_R_A2085_v1.md#finding) for the corresponding dependencies below.
This review covers the new argument and its uses of those inputs, without a fresh full audit of the earlier theorems or either paper.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2119_v1.md#statement) | All quantifiers in (1)–(3), the cycle witnesses, generation, relation length and simultaneous events. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2119_v1.md#argument) | Whole proof including (4)–(7), the reverse exchange, both moments, the count on distinct image edges and the metric conclusions. |
| [Finding](#finding) | [C2106](../../claims/Yin_C_A2106_v1.md#decision-reviewed-weighted-words) | Matching law, marked chains, weights and free pictures with distinct inner matches. |
| [Finding](#finding) | [C2114](../../claims/Yin_C_A2114_v1.md#decision-reviewed-free-pairs) | Cycle rank (1), bounded traversals, geometric event and linear cone length for the same quotient. |
| [Finding](#finding) | [C2115](../../claims/Yin_C_A2115_v1.md#decision-reviewed-literal-paths) | Weight calculation (4) on residual signed classes with zero singletons. |
| [Finding](#finding) | [C2116](../../claims/Yin_C_A2116_v1.md#decision-reviewed-free-subgroups) | Simultaneous high probability event for subgroups generated by at most 62 arbitrary elements. |
| [Finding](#finding) | [Ope26f](../../literature/pdf/Ope26f.pdf#page=4) | Section 2, both sides, exact second-side frequencies, (2.5) and Lemma 2.2 under feasible adaptive reveals. |
| [Finding](#finding) | [MD26](../../literature/pdf/MD26.pdf#page=13) | Definition 4.1, Lemma 4.2(a) and Lemma 4.3(F), including (R2) on one inner disk. |
| [Finding](#finding) | [C2117](../../claims/Yin_C_A2117_v1.md#statement) | Comparison only with the omitted case of 65 ordinary pairs in the table. |
