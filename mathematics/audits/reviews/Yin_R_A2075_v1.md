---
author: Yin
---

# Weighted counts of trivial words in random graphical presentations

## Finding

I independently reviewed the full [statement](../../claims/Yin_C_A2106_v1.md#statement) and [argument](../../claims/Yin_C_A2106_v1.md#argument) of Yin_C_A2106_v1 for Yin at 2026-12-27T17:21 UTC, with the inputs of its [initial decision](../../claims/Yin_C_A2106_v1.md#decision-initial).
I was a separate agent outside proof development.
I formed my mathematical findings from the fixed text, the [Task contract](../../tasks/Yin_T_A0001_v1.md#contract), the directly relevant mathematical materials and the primary papers, without development dialogue, drafts, author defenses or prior verdicts on this proof.
I then checked the input selections and the scope of the existing review of C44.

**Conclusion.** The argument establishes (3) simultaneously at all lengths for each fixed admissible weight, the total mass and length consequences, the exclusion under (4), and the stated matching example.
The order of choices allows a fixed finite collection of these conclusions on the same event.
This gives no conclusion about arbitrary complex matrices in the Task.

### The bounded systems

I checked the image and comparison estimates against OpenAI, 23 September 2026, pp. 7–14, including (3.2)–(3.12).
For closed paths the image has no leaves and every circle component has a start mark.
On suppressing the degree-two vertices elsewhere, uniform directed edges remain stationary under uniform nonbacktracking continuation, since each predecessor at a vertex of degree \(q\) contributes \(1/(q-1)\) of its mass.
With \(a\) edges after suppression, the number of short walks exceeds \((2a)^2\) for a suitable \(k=O(\log(a+1))\).
Two distinct expansions with the same endpoints force a cycle, so \(a\le 4Ck\).
The gap bound for repeated directed traversals then bounds both the number of chain traversals and the number of stages.
Every incidence on a most used half-edge pairs with one on a different half-edge, giving \(2\sum_j v_j\le 2H\), while \(\sum_j e_j=H\).
In particular no saving at a prescribed root is needed.

For the simultaneous grid, \(L/N^{d'+1/2}\le s\le L/R\) and the relative offset error is at most \(R/N\).
Using the same grid on all traversals is essential.
Each matching uses more than half of either occurrence, and only boundedly many blocks meet the neighborhoods of cuts or ends.
This gives (7) with error \(O(s+L/s)\), including the newly specified exposures.
Along a spanning tree every link fixes all but \(o(s)\) target letters, even when the words are read backwards.
A translation loop has nonzero shift and imposes a forest with \(o(s)\) components.
For a reflection loop the overlapping central interval is invariant, forcing either a self-inverse letter or cancellation.
Thus the propagation errors sum to \(o(L)\) with the fixed system bounds.

Replacing \(b\) by the indicated maximum preserves submultiplicativity, and its extra squared mass at length \(h\) is at most \((|T|e^{-2B})^h\).
In the other calculation subword closure gives submultiplicativity of the indicator.
A zero block value of \(p\) forces a zero chain value and hence zero expected realizations.
For positive values, the lower bounds in the bins are \(e^{-d_i-1}\) and \(e^{-t_i-1}\).
The squared sums give (8) and the analogous exposed weight bound with a common small \(\delta\), whereas (4) gives the exposed count \(e^{d_i-\delta s}\) by a first moment.
All bins together cost \(O((L/s)\log(s+1))=o(L)\) in logarithms.

For a component without a loop, at least \(z-e'_{i_0}-r_U\) occurrences of a most used block must have different partners among the \(S-z\) other occurrences.
If \(2z\le S\), the saving in (10) is at least \((S-2z)\delta s+z\delta s\ge S\delta s/2\).
If \(2z>S\), the term \(z\delta s\) suffices once the excess is covered.
If the chosen block has no exposed occurrence, the excess is at most \(A_0sr_U\).
If it has an exposed occurrence in the calculation for (3), the better of the two root estimates bounds the excess by
\[
 (2z-S)\min(d_U,t_{i_0})\le e'_{i_0}t_{i_0}+A_0sr_U .
\]
The first term is included with its full multiplicity in \(E_U\).
For (4) the root count instead cancels at most \(z d_{i_0}\) from the cost, leaving the same saving \(z\delta s\).
A loop already gives the saving from the \(d_i\)'s alone.

The stage estimate (11) applies (2) to whole active chains.
Restriction of complete string assignments bounds the number of stage strings even for an inactive root.
No extension of a partial embedding is assumed.
Markov's inequality with multiplier \(\exp(a_L+\sqrt L)\) gives total failure probability at most \(e^{-\sqrt L}\).
On the complementary event, each feasible pattern has \(X_j\ge1\) at every stage and each first-stage realization fixes one exposed list.
Thus its list count is bounded by \(\prod_j X_j\) on this same sample.
Multiplying the simultaneous bounds charges each \(d_i\) exactly \(m_i\) times and each root allowance \(z_U\) times, with nonpositive total power of \(n\).
The exposed weight contributes \(-\sum_U E_U+o(L)\) in logarithms because the leftover exposed length is \(o(L)\).
This proves (5) after summing the subexponentially many patterns, with \(\alpha,A_0\) independent of the later choices \(K,C,I\).

### Arbitrary lengths

I checked Mghirbi and Douglas, arXiv:2611.04599v1, §§3–4 and Appendix A, including the use of §4 outside its standing pattern-free hypothesis.
The cone group in §3.1 kills just the normal closure in the statement.
The capped-picture construction in Lemma 4.2(a) uses this presentation.
In case (F) of Lemma 4.3, tightening, merging opposite traversals of a common edge and splitting along such a pair on a single disk preserve the outer word and decrease the complexity.
An empty inner family would freely trivialize the reduced outer word.
These steps give (R1) and (R2) without (P3).
A shortest language witness is cyclically reduced since deleting inverse end letters would give a shorter nonempty witness.
An outer self-arc then bounds a picture for the intervening substring, which is nonempty by reduction and lies in the language by inversion and subword closure.
Minimality excludes it.

The degree and size hypotheses allow the two short detours in Lemma 3.6, and the diameter bounds the connecting geodesic.
Lemma 3.8 applies before closure since the original boundaries are cyclically reduced, including the free outer boundary.
Its bound \(6(k+1)\) counts interval pairs even when arcs return to the same disk.
Cutting at a prescribed start and the piece boundaries fits the stated \(20H_0/L\) allowance.
Lemma 3.7 applies to the planar graph drawn on the original pieces, with \(K\) large enough for \(C_{\rm sep}/\sqrt K\le\eta\).
The removed pieces account for at most \(\eta U H_0\) original letters and at most that many lost partners.
The added length costs at most \(2D_0H_0/U\).
Discarding whole remaining components with too many intervals loses at most \(40K(U+D_0)H_0/I\) letters and creates no further lost partners.
These bounds give the stated \(\xi\) and unpaid total.
Choosing \(U,\eta,K,I\) in that order gives the strict exponential bound, including components with no exposures, whose only possible list is empty.
This already excludes the shortest language witness.

For (3) each outer self-pair costs at most \(D_b\theta_b^h\) by inversion symmetry.
The number of pairs is \(O(H_0/L)\), so (12) follows.
The retained components can be drawn disjointly by joining original arcs in separate sectors of each inner disk.
The added closures have no role in this drawing.
Alternating outer endpoints in different parts would force an intersection in the complementary disk.
Hence the two flags per interval determine a noncrossing partition by closing the most recent open arc first.
Each local specification costs only a fixed power of \(L\), including the bounded bijection of exposures.
Components with exposures are ordered by the outer word, and at most \(H_0/L\) further slots suffice for those without exposures.
The cut positions cost at most \(m\log(e\ell/m)=O((H_0+\ell)\log(L)/L)\) in logarithms.
Consequently the counting error is uniformly negligible since \(H_0+\ell\le2H_0+a\).
Summing the remaining exponential over \(H_0\ge L\) proves (3) on one event for all lengths.
Removing the maximal conjugator costs at most \(1+\sum_{u\ne\varnothing} b(u)^2<\infty\) in the sum over words.
For the exponential test weight, \(B\ell\ge c(L+\ell)\) for any nonempty cyclically reduced relation, giving the asserted linear lower bound.

### Matching law and sources

I checked the type counts, weights, switching and diameter arguments in OpenAI, §2, pp. 3–7.
The two row bounds for the squared-turn matrix relative to the indicated vector are
\[
 128/129+3\rho^2+12/129^2,\qquad
 (2+(16513+12)\rho^2)/5 ,
\]
both below \(149/150\).
All positive turns are at least \(1/129\).
Conditions (2.5) give a sublinear expected number of edges on short cycles and a sublinear bound on the number of edges excluded by distance in the switch.
The inverse switch is unique given the output and the prescribed pair.
Thus the uniform conditional denominator \(n\rho-s-o(n)\) yields (2.7) for \(O(L)\) prescriptions and permits the small-set doubling estimate in Lemma 2.3.
For \(a\) chains the \(e-a\) interiors contribute the factors \(\rho w(t,u)\) relative to \(n\) choices per vertex.
Distinct edges of a feasible embedding prescribe distinct matches, giving (2) with the bounded factor at most \(2^a\rho^{-a}\).
The ordinary-pair ratio for (4) is at most \(127/129\), and only finitely many subsets occur.

I checked the selected [C44 review](Yin_R_A0075_v1.md#whole-argument-finding) against its bound version and used only the original-law specialization.
For the trivial quotient the matching block size, admissible \(n\), girth conditions and conditional law agree exactly.
The high-probability assertion follows from [C44's probability argument](../../claims/Yin_C_A0044_v1.md#girth-conditioning-and-bounded-patterns) and OpenAI, Proposition 4.5, Proposition 5.1, Corollary 5.3 and §6, beyond the existence formulation of C44's statement.
Root separation makes the two identity coefficients one, and odd degrees in the simultaneous-step graph give the zero product by parity.
A finite intersection suffices.
L54 supplies the comparison with an unweighted length bound only.

The cited natural-language sources support the uses above.
I accepted the planar separator and standard picture inputs at the stated applications and checked the indicated local adaptations.
The review excludes a full audit of either paper, their background references and any formalization.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2106_v1.md#statement) | Graph and weight hypotheses, simultaneous lengths, total mass, shortest relation, languages and ordinary free subgroups. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2106_v1.md#argument) | Whole proof, including block comparisons, excess multiplicity, all-stage bounds, arbitrary pictures, summation and matching specialization. |
| [Finding](#finding) | [Ope26f](../../literature/pdf/Ope26f.pdf#page=4) | 23 September 2026, §§2–3, Lemmas 2.1–2.3, (2.7) and the adaptation of (3.2)–(3.12). |
| [Finding](#finding) | [MD26](../../literature/pdf/MD26.pdf#page=12) | ArXiv v1, Lemmas 3.6–3.8, Definition 4.1, Lemmas 4.2(a) and 4.3(F), and the cutting argument of Proposition 4.4. |
| [Finding](#finding) | [C44](../../claims/Yin_C_A0044_v1.md#decision-prescribed-finite-quotient) | Trivial quotient and simultaneous torsion-free and characteristic-two events in the last paragraph. |
| [Finding](#finding) | [L54](../../ledger/Yin_L_A0054_v1.md#the-geometric-input-and-its-application-to-the-planted-laws) | Comparison with the earlier filling estimate only. |
