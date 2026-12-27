---
author: Yin
---

# The minimum number of generators in the original matching law

## Finding

At 2026-12-27T19:02 UTC I independently reviewed for Yin the entire statement and argument of [Yin_C_A2117_v1 at its initial decision](../../claims/Yin_C_A2117_v1.md#decision-initial), dated 2026-12-27T19:00 UTC.
I was a separate agent outside proof development.
I formed my mathematical judgment from the fixed proof, the relevant Task contracts and the necessary mathematical inputs, without drafts, development discussion, author defenses or prior findings on this proof.
I then checked the selected decisions and review coverage of the direct dependencies.

**The argument establishes the simultaneous table, both length bounds and the minimum of 63 even for arbitrary generators.**
The matrix consequences hold at the indicated scopes.
The table leaves \(r=65,\ j=0\) undecided.

### The two comparisons

On side \(B\), given the presence of one ordinary point, a distinct point lies on exactly one of the 129 possible lines.
The extra letters occur together at the same fraction \(\rho\) on every line.
Thus the three rows in (3) exclude respectively a unit weight, an extra weight \(c\), and an ordinary weight \(b\) from the otherwise available successors.
For an arithmetic check put \(m=10^5,\ b'=mb,\ c'=mc\).
I compared the following numerators with the stated thresholds times their denominators by integer cross multiplication.
\[
 \frac{(om-m+jb')v+129^2 jc'}{129vm},\qquad
 \frac{129(om+jb')+(j-1)c'v}{vb'},\qquad
 \frac{(om+(j-1)b')v+129^2 jc'}{129vc'}.
\]
In table order the applicable maxima in the first four rows are respectively below \(0.98450,0.98462,0.99989,0.99899\).
The minima in the last four rows exceed \(1.00018,1.000119,1.00778,1.01550\), respectively.
The unused classes for \(j=0\) drop out, and the critical ratio is \(129/129\).

Deleting ordinary pairs at fixed \(j\) preserves the upper comparison by positivity.
For a nonempty alphabet the mass in length \(h\) is \(\mathbf 1^t W_S^{h-1}\mathbf 1\), so bounding \(\mathbf 1\) by a multiple of \(f\) gives the asserted decay.
These languages are closed under inversion and nonempty subwords.
Their fixed finite number and constant prefactors fit [C2111 (3)](../../claims/Yin_C_A2111_v1.md#a-uniform-language-estimate) for all large \(L\).
This estimate applies directly to the words, independently of the separate 61-generator bound on computations in C2111.
It gives (1) with a common constant, hence injectivity, and the empty alphabet adds only the identity.
For the lower comparison one can retain all \(j\) extra pairs and reduce the number of pairs to \(66,65,65,63\) for \(j=0,1,2,3\), respectively.
A path for an omitted letter of the larger alphabet still suffices when constructed in the smaller one.

### Exposed matchings

A uniform ordering of each pool gives a uniform partial bijection and, conditional on the exposed pairs, a uniform bijection of the unused slots.
In a fixed ball only boundedly many slots are queried.
After these queries the membership probabilities of fresh slots change by \(O(1/N)\), and a newly found partner hits a previously visited vertex with probability \(O(1/N)\).
These bounds hold for each fixed radius even when two slots at the same vertex belong to opposite pools, since the two orders are independent and an already matched edge is never sampled again.
Successive fresh endpoints therefore have the claimed limiting conditional type laws.
The derivative of the survival recursion sends \(f\) to at least \(0.99999\cdot1.0001 f>f\).
Finiteness and polynomial dependence give one small positive subsolution \(\epsilon f\) below the initial vector of ones.
Monotone iteration preserves this lower bound at every depth.

With extras the two ordinary points determine a line carrying the triple with positive frequency.
Without extras two of the other 131 points must lie on the same line through \(t_0\).
For \(D_u\) the limiting probability at such a root contains the factor
\[
 (1-\lambda)\lambda^2\,\Pr(u\text{ present}\mid\bar v_1\text{ present})\,c_*>0
\]
as a lower bound, since the two branches are independent in the limit and \(u\notin S\).
For \(D_-\) the corresponding two-slot event gives at least \((1-\lambda)\lambda c_*\) at a type carrying both slots.
A surviving tree path supplies \(M\) distinct vertices.
The type frequencies and these bounds allow one \(p_0\) before \(M\) is fixed, with the required lower cutoff on \(n\) allowed to depend on \(M\).
Changes under a transposition are confined to bounded-radius neighborhoods of its endpoints in the two graphs.
Pairing completions bounds the successive conditional expectation differences by \(B_M\).
For \(q=O(n)\) reveals the stated exponential moment bound gives lower-tail probability at most \(\exp(-p_0^2 n^2/(2q B_M^2))\).
This proves (4) simultaneously by finiteness.

### Cuts and paths

Conditional on the exposed graph, a cut with few old crossing edges is determined by the spanning forest root colors and its crossing tree edges.
The remaining random matching is independent of that description.
Choose the side containing at least \(p_0n/2\) vertices in \(D_-\).
After deleting the exceptional matches, all remaining marked slots on the opposite side must avoid these inverse slots.
Sampling without replacement only decreases the avoidance probability at each successive draw.
Including both choices of small lists, the logarithmic union bound divided by \(n\) is at most
\[
 \frac{\log 2}{M}+2\zeta\log(e/\zeta)
       +(\gamma_0-\zeta)\log(1-p_0/2)+o(1).
\]
This is strictly negative by first taking \(\zeta\) small and then \(M\) large.

At least one letter is omitted in each minimal generating row, hence (4) supplies at least \(p_0 n\) marks.
On the first removal reaching \(\gamma_0 n\) deleted marks, more than \((p_0-\gamma_0)n/2\) would remain.
Every final boundary edge of the removed union was charged at removal, giving fewer than \(\zeta n\) crossings, a contradiction.
A ball with at most half the surviving marks must therefore gain at least \(\zeta/132\) times its size in new vertices at the next step.
Within \(O(\log n)\) steps all such balls contain a strict majority of marks and hence meet pairwise.

Each possible witness carrying \(u\) is within one old edge of at most 133 surviving marks, counting the witness itself.
Thus a linear number of witnesses for each orientation remain accessible, including those outside the pruned graph.
Their sets are determined before sampling any omitted matching.
For opposite sets of sizes \(a,b\), sampling without replacement bounds the probability of no match between them by \((1-b/N)^a\), exponentially small in \(n\).
Reading the connecting path from the \(u\) endpoint to the \(\bar u\) endpoint and returning along the matched edge gives the relator \(W\bar u\).
The existence of these paths is a property of the completed tuple, so the auxiliary orders impose no extra condition.

### Conditioning, generators and matrices

I checked [Ope26f, Section 2](../../literature/pdf/Ope26f.pdf#page=4), OpenAI, 23 September 2026, pp. 4–6, including the switch in Lemma 2.2.
The two strict inequalities in (2.5) permit \(c_0\log(2|T|/\rho)<\nu<1\) and exclude only \(o(n)\) candidate edges by distance.
With probability tending to one at most \(n^\nu\) bad edges need removal.
The distant good edge prevents new short cycles even for a bad loop.
A record of at most \(n^\nu\) transpositions among \(O(n^2)\) choices per step bounds the number of preimages by \(\exp(o(n))\).
Uniformity gives the girth probability lower bound, so every exponential failure estimate for path existence survives conditioning.
As \(L\asymp\log n\), the paths give the upper bound in (2).
For a shortest reduced \(S\)-spelling of an omitted letter the final \(\bar u\) cannot cancel.
Thus the spelling length is at least the shortest relation length minus one, which still gives a fixed positive multiple of \(L\).

For [C44](../../claims/Yin_C_A0044_v1.md#connectedness-and-factorization-through-the-finite-quotient) the trivial prescribed quotient gives exactly the original matching law.
I checked the probability estimate in its proof separately from the existence statement.
A descended map to the group of order two supplies a compatible coloring of each component.
The matching entropy cost is at least \(129/2\) times the type entropy, so equality of cost and entropy forces both to vanish.
All types then have the same color by line intersection and monochromatic letter pools.
A nontrivial letter translation cannot preserve it.
Compactness gives strict exponential loss for each nontrivial assignment, and there are finitely many assignments.
Every nontrivial free group maps onto the group of order two, so the nontrivial group supplied by the shortest relation bound cannot be free.
This proves properness in every free row.
If 62 arbitrary elements generated \(G\), [C2116](../../claims/Yin_C_A2116_v1.md#statement) would force \(G\) itself to be free, even for a list chosen after sampling.
The 63-pair row with all extras supplies the opposite bound by taking one orientation per pair.

I checked the common law in [MD26, Section 3.3 and Lemma 3.5](../../literature/pdf/MD26.pdf#page=10) and the precise conclusion of [Corollary 5.3](../../literature/pdf/MD26.pdf#page=17) as used by C2114.
The two sides have size \(n\) with \(2v^2\mid n\), and the same high probability event supplies torsion-freeness, hyperbolicity and a nonzero pair with zero product in characteristic two.
All intersections needed here are finite with cardinalities independent of \(n\).

On a free image subgroup the identity right coset computes the ambient trace and singular law with the same coordinate sum.
The free division ring calculation of C2111 gives integral rank and the Gram inverse formula for the kernel projection, whose entries remain in the ambient division closure.
Complete deletion is on the subgroup itself, and the omitted-zero logarithm is nonnegative for integral matrices.
On a generating alphabet substitution preserves each actual group element and thus the collected coefficients, including the integral coefficient norm.
It need not preserve formal word length or a fixed template.
These are partial conclusions for [A0001](../../tasks/Yin_T_A0001_v1.md#contract), [A0003 v3](../../tasks/Yin_T_A0003_v3.md#contract) and [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract).

### Source coverage

I found no missing source or unresolved input at this scope.
I used [R2075](Yin_R_A2075_v1.md#finding), [R2080](Yin_R_A2080_v1.md#finding), [R2083](Yin_R_A2083_v1.md#finding), [R2085](Yin_R_A2085_v1.md#finding) and [R75](Yin_R_A0075_v1.md#whole-argument-finding) for the unchanged underlying results at their recorded scopes.
The C2111 attribution for the determinant bound and the C2114 page reference are present in the selected texts.
The source checks above cover the passages used here, without a new full proof audit of the papers or the upstream Claims.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2117_v1.md#statement) | All alphabet rows, both length bounds, properness, minimum over arbitrary generators and matrix consequences. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2117_v1.md#argument) | Whole proof including (3)–(5), order of constants, pruning, omitted-letter paths, conditioning and group and matrix deductions. |
| [Finding](#finding) | [C2106](../../claims/Yin_C_A2106_v1.md#decision-reviewed-weighted-words) | Original law, product of turn weights and lower bound on every nonempty reduced relation. |
| [Finding](#finding) | [C2111](../../claims/Yin_C_A2111_v1.md#decision-reviewed-adaptive-subgroups) | Uniform language estimate and free subgroup matrix arguments, including the scope of deletion. |
| [Finding](#finding) | [C2114](../../claims/Yin_C_A2114_v1.md#decision-reviewed-free-pairs) | Common geometric and characteristic-two event for the original law. |
| [Finding](#finding) | [C2116](../../claims/Yin_C_A2116_v1.md#decision-reviewed-free-subgroups) | Simultaneous freeness for all image subgroups on at most 62 arbitrary generators. |
| [Finding](#finding) | [C44](../../claims/Yin_C_A0044_v1.md#decision-prescribed-finite-quotient) | Girth denominator and probability of excluding maps to the group of order two with trivial prescribed quotient. |
| [Finding](#finding) | [Ope26f](../../literature/pdf/Ope26f.pdf#page=4) | OpenAI, 23 September 2026, Section 2, exact type and matching law, (2.5), cycle count and switch in Lemma 2.2. |
