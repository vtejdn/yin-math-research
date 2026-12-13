---
author: Yin
---

# Independent review of a single conjugacy orbit for the complex Atiyah question

## Conjugacy orbit

At 2026-12-13T00:41 UTC I reached the following independent finding for Yin on the whole [working candidate dated 2026-12-13T00:38 UTC](../../claims/Yin_C_A0413_v1.md#decision-conjugacy-orbit).
I was a separate reviewing agent with no role in developing the proof.
I received the fixed claim, the assignment and the human research objective, without development dialogue, drafts, defenses or prior verdicts on the candidate.
I reconstructed the argument and reported my initial findings before reading the earlier independent reviews of the inputs.
I find the full statement proved, with the two failure alternatives conditional as stated.
The source evidence suffices for the uses checked below.

### The two words and the orbit

Closing the enumerated relators under normal subgroup operations and extraction of positive integral roots gives an enumerable subgroup.
Every map respecting the relators into a torsion-free group kills that subgroup by induction on finite deductions.
The quotient itself is torsion-free, so a finite pattern is impossible exactly when some required inequality collapses there.
This is the part of [the finite certificate review](Yin_R_A0342_v1.md#controlled-trace) used here.
Taking equalities from each basic neighborhood gives density.
For a recursive presentation and any particular generating pair one can fix words representing the pair and enumerate exactly its relations by substitution and enumeration of the original normal closure.
Repeating every enumeration infinitely often gives the required odd indices, even for trivial or repeated markings.

The [two-generator finding](Yin_R_A0162_v2.md#one-free-product) and [word test](Yin_R_A0337_v1.md#powers) apply with trivial central subgroup.
Killing \(Q\) gives the two lists of distinct conjugates of free generators.
In a reduced word, grouping adjacent powers at equal indices leaves nonzero intervening powers of the other letter, proving freeness of each projected list.
This proves injectivity on each associated subgroup and permits the HNN identification.
Solving its index-zero relation gives \(a=y^{-1}xy\), and multiplying the \(j\)-th relation on the right by \(x^{-j}a^{-1}x^j\) gives (6) in the correct order.
The two abelian coordinates agree on every matched pair, giving both cyclic retractions.

For **each** list the prefix test characterizes membership in its projected image, by telescoping the conjugating powers.
The discrepancy test in the proof is essential for both lists.
For the first the lift is just the recovered free word, which must equal the original base element in \(Q*F(a,x)\).
A nontrivial element of \(Q\) alone would pass a test of the projection only.
For the second, the lift uses the \(h_j\) in the corresponding basis words.
These comparisons require only finitely many tests in \(Q\), including when the projected word is empty.
A pinch \(y^{-1}fy\) uses the first list and \(ygy^{-1}\) the second.
Every reduction branch terminates since pinches remove stable letters and intervening free product reductions shorten syllable lists.
The finitely branching query tree is therefore finite, including for inconsistent answers.
It computes a finite clopen test for each word, while (6) computes the inverse on the image.

For either new endpoint, all its neighbors have a single parity.
Killing the new generator in every incident pair defines compatible retractions onto the different cyclic neighbor groups inside their abstract free product.
This embeds that free product in the amalgam of the incident pairs.
Killing the opposite parity in the old interval embeds the same free group there.
Amalgamating along precisely these bases gives the prescribed presentation, with the original order of each pair retained even at a left endpoint.
Both sides and every incident pair inject.
The initial cyclic group and a possible empty neighbor list cause no exception.
A finite cyclic subgroup fixes a vertex in each tree action by taking the center of the hull of an orbit, since there are no inversions.
Thus each amalgam and HNN step preserves torsion-freeness.
The interval maps agree on generators, so every finite relation and every possible torsion element in the union is tested in a finite interval.

The shift preserves order and distance and has the reverse shift as inverse.
The extension by \(\mathbb Z\) is torsion-free by projection to its quotient.
All pair presentations are uniform by substitution of (6) and the uniform enumeration of the \(Q_i\).
Eliminating \(c_l\) by \(s^{-l}bs^l\) gives a recursive presentation on \(b,s\).
Chiodo's theorem embeds this group in the chosen \(U\).
Conversely the construction of (6) with a finite generating list embeds \(U\) into a recursively presented torsion-free two-generator group, which occurs among the \(Q_i\).
This gives universality inside \(\langle b,s\rangle\) with no finite presentation claim for that subgroup.
The marked space is a closed subspace of a countable product of two-point spaces, since failures of the subgroup, normality and root conditions each have finite witnesses.
Compactness and continuity identify the odd orbit closure with the image of \(Q\mapsto V(Q)\).
Every point can be approached along strictly increasing odd indices by repetition.

A scalar zero product of nonzero factors in [A0002](../../tasks/Yin_T_A0002_v1.md#contract) involves finitely many support elements.
Keeping all support distinctions and the partition of their products preserves nonvanishing and every complex coefficient sum.
The finite pattern argument gives a recursively presented torsion-free witness, so it embeds into \(U\) and into one of the two-word subgroups.
The reverse implication uses the torsion-freeness of these groups.

### One triple and the two uniform tests

A failure in [A0001](../../tasks/Yin_T_A0001_v1.md#contract) allows a complex rectangular input and arbitrary noninteger nullity.
The right cosets give orthogonal copies of the subgroup representation, and the identity coset gives the same trace, spectral measures and ranks as in [the subgroup finding](Yin_R_A0275_v1.md#exact-one-sided-criterion-over-the-actual-subgroup-division-ring).
Thus one may first restrict to the finitely generated support subgroup.
I used [the independent range review](Yin_R_A0201_v2.md#all-real-nullities) for the unchanged transfer to a finite direct power, the rational seed, the weighted interval calculation and the fixed integral template.
The [reviewed sequence construction](Yin_R_A0337_v1.md#powers) also uses that range result and in its equation (2) at \(k=0\) substitutes the identity for the third variable.
Prescribing its zeroth value arbitrarily gives the claimed two-letter square integral matrix, fixed before choosing the marked group.
Neither route needs rationality of the initial nullity.

After substituting (6), each multiplication and each copy adds one variable and one equation.
For a positive letter the fresh input copy carries the variable coefficient, and for an inverse letter \(xv-u=0\) the fresh output does.
The pivot on each new output is a signed identity or group unit.
Thus forward reconstruction and coordinate projection are bounded equivariant inverse maps of the kernels, preserving dimension by polar decomposition.
Each variable entry is \(+1\) times its letter and no two use a common row or column.
Independent row and column permutations place these entries on distinct diagonal sites.
The constant coefficients stay integral and the size stays square.

The sum of absolute coefficients bounds the norm at every marking, so (1) gives positive contractions, also for the zero triple.
I used \(h_l=\operatorname{tr}((I_n-P)^l)\) with total mass \(n\).
Each polynomial trace is a finite sum of word indicators with fixed weights.
For a continuous test function \(f\), its degree \(l\) Bernstein polynomial has uniform error at most \(\omega_f(\eta)+2\|f\|_\infty/(4l\eta^2)\) for \(\eta>0\), by splitting the expectation for the binomial proportion at distance \(\eta\) from its mean.
This proves weak continuity, with integral error at most \(n\) times the uniform error.
It realizes every prescribed mass in \([0,1]\) at a subsequential limit for one triple, without continuity of the mass at zero.

For a fixed triple and positive integer \(j\), the cut \(h_j\le3/4\) is clopen.
On the nonempty cut both continuous families in the proof decrease to the mass at zero, including the truncated logarithm with value one at zero after division by \(L\).
For each parameter the sample supremum equals the compact maximum by density.
Taking the infimum of these maxima gives the maximum of the pointwise limit by intersection of the nested closed superlevel sets at that infimum.
Integer \(L\) suffice by monotonicity.
The empty cut gives a vacuous implication and the stipulated zero supremum.
Under integrality every limiting mass on the cut is zero, hence some single \(k\) works there and (3) follows.
At failure, choose the limiting mass \(1/2\), then choose \(j\) with \(h_j\le3/4\).
The truncated logarithm supremum is at least \(1/2\) for each \(L\).
For every \(k\) the joint values of \(h_j,h_k\) at this point occur on a sample by local constancy, with \(h_k\ge1/2\).
The sample may depend on \(k\), as required to refute (2).

The finite query trees and rational moment comparisons give finitely many candidate patterns for a violation, with equality at either threshold handled on the violating side.
Dovetailing the root deductions discards all patterns exactly when the implication holds, since a surviving pattern is realized by a recursive quotient among the samples.
Dovetailing over \(k\) now gives the asserted conditional algorithm with no word problem assumption on \(U\).

### Coefficient restrictions

At a torsion-free marking satisfying (7) and mapping to the standard basis of \(\mathbb Z^2\), the restriction to any constant subspace \(V\) has rank at most \(\dim\sum_a A_a V\).
All odd samples and all their marked limits satisfy the group hypotheses because each lies in the image of \(Q\mapsto V(Q)\).
A deficit would contribute at least one to the kernel, proving (4).
For even nonzero distance the two generators are free.
With \(H\) trivial and \(k=2\), the maximum in [the free rank finding](Yin_R_A0339_v1.md#strict-free-rank) is the maximum of these deficits, hence zero.
This gives injectivity without requiring a spectral gap.

Each change of base vertex in the three terms gives a unimodular pair of differences in \(\mathbb Z^2\).
Consequently one can fix either relative letter \(x\) and twist the other \(y\) by every phase inside the generated subgroup.
If the corresponding commuting edge determinant is nonzero, \(B=A_0+xA_1\) is an affiliated unit by the adjugate formula and the absence of eigenvectors of the infinite cyclic shift.
For the edge without a constant term this test factors out the common letter and uses homogeneity.
The diagonal character unitary preserves nullity.
Thus \(B^{-1}yA_2\) has right eigenspaces over the affiliated ring at all \(-1/\lambda\) of the same positive dimension.
Interpolation polynomials acting on the left separate every finite family, so their direct sum would exceed dimension \(n\).
This argument uses affiliated modules, avoiding domain assertions for unbounded products on Hilbert space.
It excludes every nonsingular edge.

With a missing coefficient, elimination over the rational function field in one infinite-order letter gives integer rank.
For rank one of \(A_2\), the edge reduction over \(\mathbb C(x)\) leaves the third term in the order \(u y v\).
If the edge rank is at most \(n-2\), the total rank is at most \(n-1\).
Otherwise a zero final entry of \(u\) or \(v\) gives a zero row or column.
When both are nonzero, the last equation kills \(v\xi\) because \(u_n y\) is a unit.
The other rows then kill the first \(n-1\) coordinates, and the unit \(v_n\) kills the last.
These contradictions apply to all terms by permutation.
Every coefficient is also singular by specializing the edge determinants, leaving only rank two in size three and excluding smaller sizes.

In size three an equality subspace in (4) gives a block upper triangular form with smaller square diagonal blocks.
The first kernel injects into the full kernel and the second cokernel is a quotient of the full cokernel.
Square kernel and cokernel dimensions agree, so both diagonal nullities are below one and hence zero.
The blocks are affiliated units, contradicting (7).
Strict expansion therefore holds on proper nonzero subspaces, also for the adjoints by taking orthogonal complements.
Repeated right or left kernel lines would violate it on a line.
The first-order edge determinant coefficient is a nonzero multiple of \(l_i A_j k_i\) by rank two.
If the three right lines lay in a plane, its image under each \(A_j\) would be a line spanned by either of the two remaining images.
Both corresponding left functionals vanish there by (8), as does \(l_j\).
The total image would have dimension at most one, contradicting (4).
Applying the same argument to the adjoints proves independence on the left.

The resulting coordinates give exactly the two nonzero complementary entries of each coefficient.
Eliminating the last two coordinates in the displayed matrix leaves \((-ae\,yx/f-b'c\,xy/d')\xi_1=0\).
Factoring \(yx\) reduces this to a scalar combination of the identity and \((yx)^{-1}xy\).
If the latter is the identity the nullity is zero or one, and otherwise torsion-freeness makes the nonzero Laurent polynomial injective.
With disjoint projections one needs \(p,q\ge2\) and \(p+q<n\) by the edge without \(A_0\).
In size five a nonzero complementary pivot changes only constant entries on elimination and gives a full edge in size four.
For a zero pivot both \(v,w\) must be nonzero.
Restricting the first four inputs to \(\ker w\) and composing \(F\) with the quotient onto \(\mathbb C^4/\mathbb Cv\) gives a square pencil of size three.
The last coordinate is uniquely \(-\varphi F\xi\) for any row \(\varphi v=1\), giving a bounded inverse on the kernel.
This excludes size five and verifies all restrictions at the mass-\(1/2\) marking.

### Actual nullities, limiting spectra and integer ranks

If \(U\) itself has a complex failure, the finite direct power in the coefficient transfer may be taken of \(U\) itself.
The unchanged construction in C248 v2 gives \(0<\delta\le1/2\) and \(\beta=1-\delta\).
Each geometric weight is at most the sum of its successors.
The attainable interval before the extra rows is therefore \([4m\delta,5m\delta]\), with finite sums dense by truncation.
Since \(c+1\le4m\delta+2\le5m\delta\), the map \(t\mapsto\max(0,t-c)\) from appending \(c\) free rows gives values dense inside \([0,1]\) by approximating interior targets.
For the single progression \(a_0=0,b_0=1\) in C248 one can take \(\Lambda=\mathbb Z\setminus I\) for finite \(I\).
All signed differences in its bilinear law then have decidable membership, including negative differences.
The coordinate law gives a recursive presentation by enumeration of the identity words.
For finite direct products and free products the factor presentations suffice, with the additional cross commutations in the direct product.
At both restricted wreath steps commuting distinct lamp sites and moving the shift to one end give the restricted direct sum normal form.
The extra free letters and all generator lists have fixed finite size.
The HNN words for that size are independent of \(I\), and the encoded two-generator group is recursively presented.
It occurs among the \(Q_i\), so a second use of (6) and the fixed linearization realize the dense subset on actual samples.
Any one interior value justifies the restrictions for this triple.

If \(U\) has integral ranks, take the increasing subsequence for any fixed \(0<r<1\) under failure of assertion 1.
For each \(l\), the upper limit of the nullities is bounded by the limiting \(h_l\), hence by \(r\) on taking the infimum.
Integrality gives eventual injectivity.
Continuous cutoffs under \(\mathbf1_{[0,\varepsilon)}\) taking value one at zero now give the required lower limit on the punctured interval for every \(\varepsilon>0\) along this same tail.
Since \(|M_i|=(DP_i)^{1/2}\) and \(\log\varepsilon<0\) for \(0<\varepsilon<1\), the upper limit of the log determinants is at most \((n\log D+r\log\varepsilon)/2\), including possible negative infinity.
Sending \(\varepsilon\) to zero proves (5) and contradicts the conjectured lower bound for integral matrices in \(U\).
A single determinant below one supplies no such sequence by itself.

For a fixed finitely generated \(G\), all finite tuples and relations can be listed set-theoretically.
For each included tuple, one separate enumeration of its relations in that marking suffices.
Only finitely many of these enumerations enter each \(G_l\), so each quotient is recursively presentable without a uniform algorithm.
It surjects onto \(G\), retaining every inequality there.
The included tuple therefore has exactly its relations in \(G\) already at that stage and on the whole tail.
Every fixed word stabilizes, so the componentwise word map to the ultraproduct respects all relations and preserves distinctions on every finite support.

Each \(G_l\) embeds into \(U\), so its actual division closure is a division ring by the torsion-free criterion.
It is closed under adjoints by minimality and the inverse rule.
A nonzero ultraproduct class has inverses on an ultrafilter set, and the componentwise involution gives a unital \(*\)-embedding of \(\mathbb CG\).
For a fixed rectangular matrix, the finite identities for reduction to a rank diagonal and for the inverses of both multipliers hold together on an ultrafilter set.
Hence the resulting integer rank equals the ultralimit of actual ranks, since elimination in each division closure preserves affiliated rank.
The moment upper bounds on nullity for the original complex coefficients give lower semicontinuity of rank, in precisely the direction of dominance.
For any finitely generated recursively presentable subgroup its generating tuple is eventually included, so the right-coset argument gives equality on that subgroup.
The ultrafilter and maps were fixed before testing any matrix.
No intersection over all complex coefficients is required.

### Source completeness and limits

I directly checked [Chiodo, arXiv v4, pp. 3–6](../../literature/pdf/Chi14--arxiv-v4.pdf#page=3), including Theorem 2.2, the construction through Proposition 3.8 and the proof of Theorem 3.9.
The latter covers all countably generated recursively presentable torsion-free groups via the free product of the universal quotients and preservation of torsion orders.
In Lemma 3.6 the search for powers must use positive exponents, since the convention on p. 3 includes zero in \(\mathbb N\).
The candidate explicitly uses \(n\ge1\), which suffices for the enumeration.
I accept Theorem 2.2 at its statement and applicability without a separate audit of Higman's embedding theorem.

I checked [DW13, v3, pp. 22–26](../../literature/pdf/DW13--arxiv-v3.pdf#page=22), Propositions 3.3 and 3.7, Corollary 3.9, Examples 3.11–3.12, Remark 3.13(ii) and the tree action, consistently with the [normal-form](Yin_R_A0304_v3.md#compatible-hnn-finding) and [tree](Yin_R_A0304_v5.md#general-prime-finding) inspections.
The verified edge injections give vertex embeddings and reduced-word detection, and the vertex cosets give exactly the stabilizers needed above.
[Hor89, printed p. 17](../../literature/pdf/Hor89.pdf#page=25), Theorems 2.1.3–2.1.4, covers the compact product and closed image.
For the local variance argument I verified the attribution to [Bernstein approximation in VV16, arXiv v1, Theorem 1, p. 1](../../literature/pdf/VV16--arxiv-v1.pdf#page=1) for continuous functions on the unit interval.
[Cohn, Appendix C, pp. 538–539](../../literature/pdf/Coh06.pdf#page=562) gives extension of the cofinite filter and the ring quotient.
The componentwise two-sided inverse argument works for the division rings here.

I checked [Lück and Linnell, arXiv v3, pp. 9–10](../../literature/pdf/LL18--arxiv-v3.pdf#page=9), Definition 2.2 and Theorem 2.3(3), with field \(\mathbb C\), and [Lück, arXiv v2, p. 5](../../literature/pdf/Luc22.pdf#page=5), Conjecture 4.1, and [pp. 22–23](../../literature/pdf/Luc22.pdf#page=22), Definitions 14.7, 14.11 and 14.14.
Inversion of group coordinates and transposition convert the right matrix convention to left convolution, preserving the trace at the identity and integral coefficients.
The kernel projection cuts out the algebraic kernel as well, by testing columns in the trace Hilbert space.
I used the nonnegative spectral parameter and omitted-kernel convention as corrected in the cited source unit.
Injectivity removes any discrepancy at zero.
These established inputs were checked for their stated uses without a full review of their original proofs.
The determinant lower bound enters only as a conjecture.

This finding establishes neither uniform test unconditionally, selects neither failure alternative and supplies no zero-divisor witness.
The abstract division ring in the last assertion does not identify the actual division closure of an arbitrary \(G\) or settle [the local commutation question](../../tasks/Yin_T_A0003_v3.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Conjugacy orbit](#conjugacy-orbit) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Conjugacy orbit](#conjugacy-orbit) | [Statement](../../claims/Yin_C_A0413_v1.md#statement) | All group properties, A0002, both equivalent uniform tests, coefficient restrictions, effective search, both failure alternatives, (5) and simultaneous rank dominance. |
| [Conjugacy orbit](#conjugacy-orbit) | [Argument](../../claims/Yin_C_A0413_v1.md#argument) | Whole proof including (1)–(8), all interval inclusions, hypotheses, thresholds, recursive choices, source uses and limits. |
| [Conjugacy orbit](#conjugacy-orbit) | [Universal group](../../literature/pdf/Chi14--arxiv-v4.pdf#page=6) | Theorems 2.2 and 3.9 and Proposition 3.8 on pp. 3–6, preserving torsion-freeness and allowing recursive presentations on countably many generators. |
| [Conjugacy orbit](#conjugacy-orbit) | [Two generators](../../claims/Yin_C_A0124_v2.md#two-generators-for-the-supplementary-group) | Basis construction for a fixed finite list and the explicit inverse words. |
| [Conjugacy orbit](#conjugacy-orbit) | [Two-letter template and word problems](../../claims/Yin_C_A0395_v1.md#decision-reviewed-powers) | Equation (2) at index zero and both HNN membership tests with trivial central subgroup. |
| [Conjugacy orbit](#conjugacy-orbit) | [Nullity range](../../claims/Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) | Transfer of arbitrary complex failure, rational seed, geometric length law, finite truncations, integral realization and free rows. |
| [Conjugacy orbit](#conjugacy-orbit) | [Normal forms](../../claims/Yin_C_A0377_v3.md#normal-form-source) | Amalgam injections, HNN embeddings and both pinch orientations. |
| [Conjugacy orbit](#conjugacy-orbit) | [Tree action](../../claims/Yin_C_A0377_v5.md#the-algebraic-finite-graph-interfaces-and-their-applicability) | Vertex stabilizers and no inversions for the fixed point argument. |
| [Conjugacy orbit](#conjugacy-orbit) | [Subgroup inclusion](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Preservation of trace, support, actual inverses and rank by right cosets. |
| [Conjugacy orbit](#conjugacy-orbit) | [Free comparison](../../claims/Yin_C_A0397_v1.md#decision-reviewed-strict-free-rank) | Equality (1) for the trivial group and two free generators with complex matrix coefficients. |
| [Conjugacy orbit](#conjugacy-orbit) | [Compactness](../../literature/pdf/Hor89.pdf#page=25) | Theorems 2.1.3–2.1.4 for discrete finite factors and a compact image in a Hausdorff space. |
| [Conjugacy orbit](#conjugacy-orbit) | [Ultraproduct](../../literature/pdf/Coh06.pdf#page=562) | Appendix C, pp. 538–539, extending the cofinite filter and taking the algebraic quotient. |
| [Conjugacy orbit](#conjugacy-orbit) | [Division criterion](../../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) | LL18 Theorem 2.3(3) for the actual complex division closure of every approximant. |
| [Conjugacy orbit](#conjugacy-orbit) | [Determinant convention](../literature/Luc22/Yin_U001.md#the-determinant-excludes-the-kernel) | Integral over positive singular values in the injective square case with unnormalized trace. |
| [Conjugacy orbit](#conjugacy-orbit) | [Determinant Conjecture](../literature/Luc22/Yin_U001.md#four-distinct-infima) | Meaning of the conjectured lower bound for integral matrices. |
| [Conjugacy orbit](#conjugacy-orbit) | [Finite rules](../../claims/Yin_C_A0400_v1.md#a-rational-certificate-from-the-coefficient-equations) | Impossibility of a finite pattern by a finite root deduction. |
| [Conjugacy orbit](#conjugacy-orbit) | [Bernstein approximation](../../literature/pdf/VV16--arxiv-v1.pdf#page=1) | Attribution for the one-dimensional continuous approximation in the moment argument, Theorem 1. |
