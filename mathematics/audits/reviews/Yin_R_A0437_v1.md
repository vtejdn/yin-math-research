---
author: Yin
---

# Independent review of the counterexample to the determinant converse

## Finding

At 2026-12-13T21:20 UTC I found the full [statement of C495 v1](../../claims/Yin_C_A0495_v1.md#statement) proved and the counterexample criterion of [A0007 v1](../../tasks/Yin_T_A0007_v1.md#completion-criteria) met.
The same finitely generated discrete group \(G\) fails soficity and satisfies the required integral determinant inequality in every matrix size.
The proof gives the same inequality on all its positive finite direct powers, a low word problem and an element of order two.
The nonsofic group arises as a quotient selected by compactness.
Neither a particular finite presentation of that quotient nor a torsion-free example is obtained.

I reviewed the whole [argument](../../claims/Yin_C_A0495_v1.md#argument) in a separate Codex context for Yin, with no role in developing the project proofs.
I received the task, candidate, supporting claim locators and instructions without development dialogue, defenses or prior review conclusions.
I checked the selected proofs and primary source passages before consulting R410 and R434–R436.
I also compared the BCV24 source note produced after I raised the endpoint question below.
The following are unfiltered Git blob hashes of the inspected inputs.

| Input | Blob |
| --- | --- |
| [A0007](../../tasks/Yin_T_A0007_v1.md#decision-approved) | 1b19f874fc0fecd7d2322b990685a762073278bf |
| [C495](../../claims/Yin_C_A0495_v1.md#decision-initial) | 12ac7d629ca8c0698b256676724a69923f4206db |
| [C466](../../claims/Yin_C_A0466_v1.md#decision-reviewed-finite-tests) | 75a85bb1718e5c4f6a7c101e46cc8079b73e6dd5 |
| [C492](../../claims/Yin_C_A0492_v1.md#decision-reviewed-local-coloring) | 57bfebdd535a980e2f5f2fc230b151d82c44152c |
| [C493](../../claims/Yin_C_A0493_v1.md#decision-reviewed-row-separation) | c353017cdee35f782655d0e0891fbbd9144211c2 |
| [C494](../../claims/Yin_C_A0494_v1.md#decision-reviewed-binary-table) | 6c342618b70b566957271787ea502bfc92431e29 |
| [BCV24 source note](../literature/BCV24/Yin_U001.md#bcv24-u001) | 0b9c25633c688d2140b0f6ce4d1ac745465b6873 |

For each of C466 and C492–C494, the initial selector and the history through the initial decision reproduce the candidate hash in its earlier review.
I checked the proofs at their actual uses here, including the extraction that R436 assumed when checking C494.
No conditional algorithm in C492, hypothesis about a bound on displacements or affirmative answer to A0007 occurs in this chain.

### The external game theorem

I accept BCV24 v1, Theorem 2.31, for a computable reduction of empty-input halting to perfect Z-aligned signed permutation play with edge commutation versus synchronous quantum value **at most** \(1/2\).
In particular, the dimensions in the supremum are arbitrary finite dimensions.
I checked the game and strategy definitions on pp. 14–18, the theorem on p. 20 and the encoding and its application on pp. 24–33.
The output includes the sampler, answer length calculator and processor of controlled linear constraints for a well-defined game.
Every branch of the bounded sampler terminates, so exhaustive traversal finds the whole positive support without testing arbitrary probabilities for positivity.
The other machines halt on the necessary finite input lists.
In Definition 2.48 malformed encodings giving certain rejection are represented by the singleton constraint on \(J\).
Questions of zero marginal mass can be omitted since a strategy on the remaining questions extends by trivial measurements.

There is an endpoint issue in the source.
Theorem 2.31 states a strict bound, but the last implication on p. 33 from \(E(G_M,1/2)=\infty\) directly excludes attainment at or above \(1/2\) and allows supremum \(1/2\).
In the nonhalting case (11) identifies each game with its compression.
By (12) one may iterate \(n\mapsto 2^n\) from a sufficiently large fixed starting index and bound the required dimension below by arbitrarily large numbers.
In the halting case the checks become empty beyond the halting time, and perfect play passes back down the same finite chain.
These deductions use the verifier construction and the compression theorem, with the level-five version specified in Remark 4.35.

I compared the selected estimates in §§4–7 with [the source note](../literature/BCV24/Yin_U001.md#constants-in-the-final-compression-estimate).
The proof on p. 129 explicitly preserves edge commutation for perfect ZPC inputs.
For (225) the bounded verifier is the input to question reduction.
The answer reduction uses its own time and size hypotheses on the output of that reduction.
The answer-reduced type graph includes the self-loops in Figure 17.
For (226) the cutoff must allow \(c_2(n\lambda)^{-1/c_2}\le\epsilon_1/2\).
In (228) the exponent on \(2c_2(n\lambda)^{c_2}/\epsilon_1\) in \(c_3\epsilon_2^{-c_3}\) is \(c_2c_3\).
With those two adjustments the required repetition count is bounded by a fixed polynomial times a logarithm, so (221) can make (228) hold even with right side \(-2\).
These checks justify the stated use of the weak threshold given the external compression inputs.
C495 needs only the exclusion of values tending to one.
I do not infer strictness for the original construction from nonattainment, or claim a full audit of compression and its underlying game theorems.

### The simultaneous test

In the perfect strategy each observable is a signed permutation of square one on a common basis.
The signed action is faithful, the sign flip is central and free, and the readable signs of each basis vector give one assignment for every incident check.
At each sampled edge the joint answer projections exist by commutation.
Perfect play forces every losing projection to vanish since its trace is nonnegative, the edge weight is positive and the matrix trace is faithful.
For fixed readable signs, the corresponding joint subspace contains the basis vector and every prescribed parity word acts identically there.
This proves the global square and centrality requirements of the perfect input to C494 as well as passage at every point.

Conversely, no global relation is assumed on a sequence of finite actions with passing fractions tending to one.
Duplication preserves the fraction, and replacing \(J\) off its two-cycles changes only a vanishing fraction of any fixed set of paths, also for inverse letters.
For each question the full multiplication table of its elementary abelian group follows on almost all vertices by a fixed finite set of translated tests.
At a vertex satisfying the table, both \(\rho(c)\rho(d)\rho(e)\) and \(\rho(c+d)\rho(e)\) give \(\rho(c+d+e)\) there.
This proves invariance of that set, and commutation preserves the condition that each readable letter acts there as identity or sign flip at the point.
Keeping \(J\) and making the other letters trivial on the complement therefore gives an exact action for each question.
The only common letter is \(J\), so all repairs coexist.

The antisymmetric basis has one vector per pair.
Readable projections \(P,Q\) are diagonal in it.
For one selected parity equation, expanding the projective measurements gives the signed expectation in C495 (3).
Moving \(Q\) past \(V\) and cycling the trace puts \(QP\) first, with no commutation assumed between the two general measurements.
On a pair selected by \(QP\) containing a passing point, freeness of \(J\) forces the readable signs and the corresponding word fixes both points since it commutes with \(J\).
Its signed diagonal entry is one.
The absolute trace error is at most twice the fraction of pairs containing no passing point.
Half the discrepancy is the probability of that assignment and a violated equation.
For a repeated question only equal answers have positive probability, so combining repeated coefficients modulo two gives the same test.
The finite union bound gives values tending to one, contrary to the nonhalting case.
This verifies the limiting implication directly, including empty lists of equations, without a quantitative estimate from BCLV24.

### The finite presentations and their detecting images

I checked both arrows of C492 (2) independently of the promise problem.
An empty pattern list has no exact model, and the proposed trivial presentation kills its word.
In the other cases, the scalar Laurent generators, middle blocks and elementary off-diagonal blocks generate the unital ring (3) by addition and multiplication.
EJZ10, Theorem 6.9 applies over \(\mathbb Z\) with \(n=7\), \(x_0=1\) and relations (E1)–(E6).
This gives a computable presentation of a finitely presented Kazhdan cover.
The three-index commutator multiplies coefficients in order.
For opposite indices the reverse block product \(VU\) vanishes, leaving only \(UV=Z\) in the selected diagonal position beyond the identity.
The scalar \(Z\)-blocks are central since the two outer diagonal coefficients are the same central scalar.
Commutation of the lifts is imposed separately.
Conjugation in both directions on the generating set ensures normalization, without needing inverse substitutions on the unspecialized algebra.
In a quotient of the presentation where the image of the cover is finite, equality of orders under doubling forces all \(a_\alpha\) to have odd order.
The difference of the commuting odd-order elements \(a+j\) and \(a\) then has odd order and is killed by two.
Thus an image detecting \(j\) contains the required infinite Kazhdan quotient of the cover.

For an exact model, the cycle and coordinate projection produce every matrix unit, including in dimension one.
The pattern projections are disjoint and sum to \(I_m\).
In (5) the second evaluation \(I_m/2\) has order two modulo integral matrices.
Transporting the second triangular matrix in (6) by the first permutation gives the lower-left coefficient \(ft^{\pi h}+\pi e\).
The left multiplier takes \(uv\) to the transformed \(u\) times \(v\), and the permutation acts on entries by conjugation, so products of the blocks are preserved.
The additive subgroup in (5) is invariant since its first coordinate vanishes after evaluation and conjugation by a permutation preserves integral entries.
The substitutions specialize to automorphisms, with the indicated inverses.
Each dilation multiplies its own projection by \(t\), hence by two at evaluation, and the shear adds precisely \(j\) to the sum.
Transport by \(s\) takes the points with color \(i\) at \(ws\) to those with color \(i\) at \(w\).
This verifies the presentation, including its relators \(R(g_s)\).

For each finite multiplication table, reduction modulo \(t^d-1\) with \(d>2N\) separates the tested exponents.
A common large \(M_0\) preserves the failed block equalities and exceeds every tested absolute first-coordinate evaluation.
For \(-N\le i\le N\) the integer \(2^NM_0 2^i\) belongs to \(M_0\mathbb Z\), so the additive map on both reduced coordinates is well defined.
Its kernel on the tested central elements implements (5) exactly.
Centrality permits the group quotient without requiring multiplicativity of this map.
Tests on differences and product discrepancies now give an injective partial multiplication table in a finite group.

For fixed \(m\) the translated exponent vectors lose \(O(1/n)\) of the box in the other factor.
Conditional on the vector, only a bounded number of coefficients change by bounded amounts inside the allowed exponent range.
This also costs \(O(1/n)\).
All translated products required by (7) form one finite table for each \(n\), since acting by \((gg'u)^{-1}\) takes \(g\cdot h'\) to \((g'u)^{-1}\cdot h'\).
The partial permutations compose correctly on the interior, and the two coordinates detect respectively a nontrivial second factor and a nontrivial kernel element by regular translation.
Arbitrary completions lose a vanishing boundary fraction for every fixed product.
This proves soficity of the target and hence of the detecting image, with no simultaneous action required on the finite kernel models.

### Recovering approximate colorings

For the reverse arrow the restriction of the sofic approximation to the infinite Kazhdan image satisfies AT26, Theorem 2.5.
Edits of the generator permutations cost vanishing error on fixed words.
For a normalizer, label a point by the component of its image.
Only a vanishing fraction of edges cross labels, by the conjugation tests.
Expansion summed over all but a largest label bounds the minority mass.
Applying the same argument to the inverse gives mutual matches of total vertex mass \(1-o(1)\).
Both overlap losses are negligible, and vertex-weighted averaging localizes all the required errors on a common retained family.

I checked the repair and transport in BJ26, Lemmas 2.1–2.2, including the scale choice using AT26 and KT26.
The component tests are finite in number before the scale is chosen.
Thus one may take \(\delta_n=o(\varepsilon_n)\) on a subsequence and a fixed repair factor exceeding the word-length sums and the composition and inverse constants.
The central words have defect \(O(\delta_n)\), and multiplication and repair preserve their specified identities by agreement on \(1-o(1)\) of each good component.
In particular \(j\) has order two there by its square and movement tests.
On a matched pair the pullback of a map on \(C'\) costs at most the sum of the conjugate word lengths times \(\varepsilon_n |C'|\), plus \(O(\delta_n |C|)\) for overlap and label failures.
Uniform size ratio \(1+o(1)\) permits repair on \(C\).
Agreement of representatives changes by \(o(1)\), and intermediate points omitted in products cost \(o(1)\) by injectivity.
The agreement dichotomy therefore gives an injective homomorphism in the indicated direction \(H_{C'}\rightarrow H_C\), proving equality of orders in (8).
This argument needs expansion of the restricted group only.

In (8) use \(h=d_\alpha^{-1}\) and \(x=2a_\alpha\).
Off negligible mass \(p_\alpha\) becomes \(\max(p_\alpha-1,0)\) and all the other entries stay fixed.
For thresholds \(1\) and \(\max(p_\beta,1)\) with \(\beta\ne\alpha\), strict inequality after this change is weak inequality before it.
Equality in law therefore excludes value one and all ties at a positive maximum with probability tending to one.
No uniform upper bound on the orders is needed.
At a unique positive maximum \(p\), multiplying a subset sum by the product of odd parts and \(2^{p-1}\) leaves a nonzero term exactly when the subset includes the maximizer.
Hence \(k_C(a)=1\) has negligible probability.
If every \(p_\alpha=0\), then \(k_C(a+j)=1\), excluded by (8) with \(h=b_0^{-1}\) and \(x=a+j\).
This argument includes a single allowed pattern.
Thus (9) holds simultaneously for the finite collection of subsets.
Summing (4) over the colors gives \(g_s\cdot a=a\).
The order comparison for each color subset gives (10), and changing the vertex gives its inverse step.
For \(ws\) the prefix \(w\) acts at \(\sigma_n(s)v\), so the root colors realize the selected allowed pattern throughout the fixed ball outside a vanishing union of translated exceptions.
The relators already have vanishing error.

### Encoding and extracting the point stabilizers

For C494, EJZ10 Theorem 1.1 applies to the free unital associative ring over \(\mathbb Z\) and elementary matrix size three.
The group is infinite, and a finite Kazhdan set has bounded word lengths in the fixed symmetric generating set, yielding the displacement constant of C493.
Ring multiplication decides all relations.
Truncating by degree and reducing coefficients modulo a large integer preserves a selected nonzero coefficient for each member of any finite list of nonidentity matrices.
This produces one separating finite quotient.

The shift and projection in \(u^i v u^{a-j}\) transfer just coordinate \(j\) to \(i\).
For two distinct coordinates in one block the commutator through another block gives their elementary addition in the specialized coordinate action.
This remains true with multiplier \(T_b\) on the first factor.
Elimination over \(\mathbb F_2\) yields all \(t_M\).
The first three factors in the two-coordinate formula give the matrix \(\left(\begin{smallmatrix}0&U\\-U^{-1}&0\end{smallmatrix}\right)\), and multiplication by the last three gives the displayed diagonal.
Since \(3a\) is even and \(T_b^2=I\) on the perfect input, the words \(h_b\) can be prescribed in advance.
The global involution pairs the points, so opposite bits on each pair give \(d(f)=1\).
Centrality preserves \(d\) under \(T_b\), and the induced elementary operations on the difference vector preserve its being nonzero.
Thus the product set in C494 is nonempty and invariant.
Evaluation on it satisfies every rule, including the inverse letters by \(b^{-1}x=bx\) and the inequality for \(J\) at every root.

Conversely the fixed group and generating set are independent of \(a\), and \(2/(2^{2a}+2^a+1)\) tends to zero.
One sufficiently large even \(a\) works for all prefixes.
At prefix length \(l\) choose a model with error below \(1/l\).
The extra finite regular factor separates all nonidentity words of length at most \(l\) without changing relator, commutator or color errors.
This yields the sofic approximation required in C493, with the signed letters represented by inverse permutations.
The group being approximated here is the auxiliary elementary group.

In C493 the radii of AT26 Lemma 3.2 can grow in the diagonal selection of Lemma 3.4, giving uniform errors tending to zero on retained components for each fixed relation.
Completing the other permutations after deletion of components costs at most the deleted mass per letter before renormalization.
For composable arrows the distance from the chosen product representative to the raw product is at most \(r_n+q_n\), counting undefined points.
This follows by improvement in Lemma 3.4 and the equivalence bound of Lemma 4.2.
In particular any two objects in one connected family admit a single arrow whose domain and range give uniform size ratios \(1+o(1)\).
Proposition 4.5(c) applies to each asymptotically centralizing generator.
Part (a) and the identity bisection control the inverse and each fixed word by addition of the letter and product errors.
This gives (5) in vertex average.

Markov's inequality for the fixed tests and averaging over connected families give a family with negligible bad vertex fraction.
The size comparison converts it to a negligible bad object fraction.
Composition gives equal sizes of the sets of arrows from one good base to each target.
Expansion on a good target bounds its minority color fraction by \(|S|\delta_n/h\).
If the error fraction on a target \(C\) is \(\delta\), injectivity bounds its pullback fraction by \(\delta |C|/|C_0|\) in addition to the missing domain.
Together with intertwining and (4) this proves (6)–(7) uniformly, with a common precomposition for each signed letter.
No ergodicity of a centralizer is assumed.

For two such rows, approximate invariance under the fixed finite linear group distributes their nonzero differences uniformly up to \(o(1)\).
At most \(2^a-1\) nonzero vectors can be supported on the coordinates changed by one generator.
Since exits and entries have equal mass, this gives the factor two in (8).
In the Hilbert space ultraproduct the bounded translates of the centered indicator obey every relation by the uniform relation tests on the base.
For (9) the two parts about a median have level sets of size at most half.
Integrating expansion and applying Cauchy–Schwarz to the difference of squares gives \(2\sqrt{|S|}\) before squaring.
The squared increments of both parts sum to at most the squared original increment, and mean zero minimizes the squared norm among constant shifts.
The inequality passes to the closed span and excludes nonzero invariant vectors there.
Consequently the limiting distance \(p\) obeys
\[
     \kappa^2 p(1-p)\le 2p(2^a-1)/(2^r-1).
\]
If \(p>0\), then \(p>3/4\).
Maximizing over pairs at distance at most \(3/4\) proves their uniform vanishing distance.
The triangle inequality now gives the equivalence classes.

Common precomposition preserves distances up to vanishing errors, so the gap makes the signed letter maps well-defined partial bijections with the stated inverses.
All finitely many intermediate paths permute the arrows.
The weight of classes without a witness for every path is therefore negligible.
One witness in each remaining class suffices for one simultaneous choice of color, even when the class has several target colors.
Indeed the paths for this witness have endpoints \([wu]\), and (7) gives row distance \(o(1)\) for each required loop and \(1-o(1)\) for each required move.
For a step \(i\mapsto j\), injectivity gives \(d_i\le\min(m_i,m_j)\), so the total loss over thresholds is \((m_i-m_j)_+\le m_i-d_i\).
For an undefined step the loss is \(m_i\) and \(d_i=0\).
Summing also the unwitnessed weights and dividing by \(\sum_t|Q_t|=|P_0|\) gives one nonempty threshold set controlling all signed steps and witnesses.
Completing the bijections respects the inverse restrictions.
Preimages under already traversed steps have the same size, so all prescribed paths survive together outside a vanishing fraction.
This proves the unrestricted finite permutation conclusion for every positive tolerance.

### Nonsoficity and the determinant bound on the same quotient

The list of C494 instances is effective, since one can enumerate all even lengths and positive prefixes, including every finite word ball and every admissible pattern.
The positive case yields a detecting sofic quotient separately for each presentation.
In the negative case, detection for every presentation would give all the approximations needed at the single length chosen above, contradicting the nonhalting bound.
Thus at least one distinguished word is killed by all sofic quotients.
Every presentation imposes the square relation, adding it also for the trivial group.
A recognizer on just these inputs could be run over the whole sequence by dovetailing to recognize nonhalting, and ordinary simulation recognizes halting.
The diagonal contradiction in C495 applies since arbitrary inputs can be hardcoded.
No effective choice of the failing index, tolerance or Kazhdan constant is needed.

For a uniformly effectively closed family \(\mathcal K\), existence of a detecting marked quotient is satisfiability of the normality axioms, positive relator bits, a negative word bit and exclusion of every forbidden cylinder.
Compactness of the binary product makes failure equivalent to finite inconsistency.
Each finite truth table is decidable, hence the \(\mathcal K\) radical is uniformly computably enumerable.
Including every sofic marking puts this radical inside the sofic radical.
The inclusion must be strict already on the squared-word domain.
Fix a triple in the difference.
Every detecting \(\mathcal K\)-quotient of that presentation is nonsofic and has an element of order exactly two.

For the family in C495, Cartesian products of finite permutation models add at most the individual multiplication errors and multiply the fixed fractions.
A nonidentity tuple has at least one nonidentity coordinate.
Thus all positive finite powers of a sofic marking are sofic.
ES05, §1.5 and Theorem 5 apply to \(B^*B\) for each integral square \(B\) on such a power.
The source starts its logarithmic integral at \(0^+\) and sums diagonal traces.
For \(A=B^*B\), Proposition 6.1(b) uses \(A^*A=|B|^4\), giving four times the desired integral.
The absolute value of the lowest nonzero coefficient of each finite integral Gram matrix's characteristic polynomial is a positive integer, including the empty product one.
Only the lower bound is used.

For effective closedness, every integral matrix on \(G^l\) lifts to a finite integral matrix on word tuples.
I read the coefficient bound as in C466, namely \(M_0\ge\max(1,(\sum|c|)^2)\) over the formal coefficients of all entries.
Each matrix unit times a group element has norm one.
Taking an absolute value only after cancellation would not suffice.
In C466 (2) the second upper bound for \(\log M_0\) drops by \(M_0s^{j+2}/((j+1)(j+2))\) on increasing the truncation index \(j\).
The cap \(H_{M_0}\) still dominates \(\log M_0\) and ensures each new polynomial term is nonpositive.
For \(x=t/M_0>0\), summing the harmonic numbers by first fixing the denominator gives \(x\sum_i H_i(1-x)^i=-\log x\).
At \(x=1\) this sum is zero.
At \(t=0\) every polynomial is zero, also for \(M_0=1\).
Subtracting each majorant from the first gives a nonnegative increasing sequence for a finite spectral measure of mass \(k\).
Monotone convergence thus handles even a possible integral of \(-\infty\), while the positive part is bounded.
The limiting Gram integral is twice that of \(|B|\), including the entire kernel and the zero matrix.

In the left regular representation, the diagonal coefficient at the identity of a word tuple is \(\prod_{i=1}^l\mathbf1_N(g_i)\).
Every polynomial trace is therefore an exact rational comparison on finitely many bits of the same \(N\).
The enumeration over all \(l,k,B,j\) is uniform in \(d\).
This proves the required effective closedness for all powers at once, with the regular group trace on the selected quotient.
At \(l=1\) the trace on words is \(\mathbf1_N\), \(\operatorname{Tr}_k(I_k)=k\), and exponentiation gives the threshold one for all \(k\ge1\) and all \(B\in M_k(\mathbb ZG)\).

Finally the nonempty closed class at the fixed triple has an ordinary effective index.
The oracles on which a given machine halts on its own index form a computably enumerable union of finite cylinders, since each halting computation makes only finitely many queries.
At each finite stage one can use \(0'\) to decide emptiness of the current class intersected with the complement of this union, using its ordinary index determined by the finitely many previous choices.
If the intersection is empty the computation halts throughout the previous class.
Otherwise the restriction forces divergence.
Compactness gives one member whose entire jump is computed by these choices, and machines ignoring the oracle give the reverse reduction.
Free reduction identifies these bits with the word problem.
The same member still detects the word and satisfies every determinant test.
This verifies both properties of the counterexample and all additional conclusions of C495.

### Source coverage

I found the external inputs sufficient at the scopes below.
I checked EJZ10 at statement and parameter level, the strategy and halting interfaces and selected compression steps in BCV24, and the normalization and positive integral input in ES05.
I accept the labeled expander decomposition of AT26 as an external theorem.
I checked the subsequent component, scale, product and bisection estimates through Proposition 4.5, including the proof of the pullback in BJ26.
I compared the local boundary estimate in KT19 and Kun16 with the independent check in R435.
In the latter check a zero limiting boundary ratio lets the original set serve, while at a positive ratio projection onto invariants and averaging thresholds give the required estimate with a fixed constant.
No particular numerical coefficient from Kun16 Proposition 11 is required.
I did not reprove the full external theorems, audit all their references or perform proof-assistant verification.
There is no unresolved source premise at the indicated uses, and the stricter supremum inference discussed above is unnecessary.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [A0007 contract](../../tasks/Yin_T_A0007_v1.md#contract) | Entire original question, scope and completion by a nonsofic discrete group satisfying the bound in every matrix size. |
| [Finding](#finding) | [Completion criteria](../../tasks/Yin_T_A0007_v1.md#completion-criteria) | Full logical chain, both properties of one group, left regular trace and kernel convention. |
| [Finding](#finding) | [C495 statement](../../claims/Yin_C_A0495_v1.md#statement) | All powers and sizes, nonsoficity, involution, low word problem, general effective obstruction and squared-word restriction. |
| [Finding](#finding) | [C495 argument](../../claims/Yin_C_A0495_v1.md#argument) | Whole proof as proposed support for A0007, including every interface from the game through the quotient and its determinant tests. |
| [Finding](#finding) | [C495 decision](../../claims/Yin_C_A0495_v1.md#decision-initial) | Open candidate of 2026-12-13T21:11 UTC and the exact declared inputs before assessment. |
| [Finding](#finding) | [C466 decision](../../claims/Yin_C_A0466_v1.md#decision-reviewed-finite-tests) | Rational logarithm approximation, finite inconsistency and low basis construction only. |
| [Finding](#finding) | [C466 statement](../../claims/Yin_C_A0466_v1.md#statement) | Effective closedness and low word problem at the uses in C495. |
| [Finding](#finding) | [C466 argument](../../claims/Yin_C_A0466_v1.md#argument) | Equation (2), Boolean constraints and jump choices, adapted to the same quotient in every power. |
| [Finding](#finding) | [C492 decision](../../claims/Yin_C_A0492_v1.md#decision-reviewed-local-coloring) | Conclusion 1 alone, including both implications in (2). |
| [Finding](#finding) | [C492 statement](../../claims/Yin_C_A0492_v1.md#statement) | Exact models, arbitrarily small joint error, detection and finite images. |
| [Finding](#finding) | [C492 argument](../../claims/Yin_C_A0492_v1.md#argument) | Presentation, detecting semidirect product, order transport and pattern recovery through (10). |
| [Finding](#finding) | [C493 decision](../../claims/Yin_C_A0493_v1.md#decision-reviewed-row-separation) | Selected extraction theorem and its application at one fixed length. |
| [Finding](#finding) | [C493 statement](../../claims/Yin_C_A0493_v1.md#statement) | All hypotheses and the simultaneous fixed and moved point conclusion. |
| [Finding](#finding) | [C493 argument](../../claims/Yin_C_A0493_v1.md#argument) | Whole argument including uniform transport, spectral estimates and removal of weights. |
| [Finding](#finding) | [C494 decision](../../claims/Yin_C_A0494_v1.md#decision-reviewed-binary-table) | Both reductions and the sequence of presentations used in C495 (4). |
| [Finding](#finding) | [C494 statement](../../claims/Yin_C_A0494_v1.md#statement) | Perfect input with global relations and unrestricted approximating test value. |
| [Finding](#finding) | [C494 argument](../../claims/Yin_C_A0494_v1.md#argument) | Effective words, table on the product, separating factor, all lengths and relator prefixes. |
| [Finding](#finding) | [BCV24](../../literature/pdf/BCV24.pdf#page=20) | ArXiv v1, Theorem 2.31 at the weak threshold, strategy and verifier definitions on pp. 14–18 and 24–28, and the deduction on pp. 29–33. |
| [Finding](#finding) | [BCV24 source note](../literature/BCV24/Yin_U001.md#bcv24-u001) | Effective game data, accepted external inputs and the distinction between nonattainment and a strict bound on the supremum. |
| [Finding](#finding) | [BCV24 estimates](../literature/BCV24/Yin_U001.md#constants-in-the-final-compression-estimate) | Parameter adjustments for (226)–(229) on pp. 202–203 assuming the three compression ingredients. |
| [Finding](#finding) | [BCLV24](../../literature/pdf/BCLV24.pdf#page=38) | ArXiv v1, Definition 7.1 and Theorems 7.3–7.4 on pp. 38–39 for comparison with the direct limiting argument. |
| [Finding](#finding) | [ES05](../literature/ES05/Yin_U001.md#es05-u001) | ArXiv v2, §1.5, Proposition 6.1, Lemma 6.4 and Theorem 5 for sofic powers and the omitted-zero convention. |
| [Finding](#finding) | [JZ19](../literature/JZ19/Yin_U001.md#rank-and-approximation-definitions) | Simultaneous free-word tests, with inversion converting right actions to left actions. |
| [Finding](#finding) | [EJZ10 cover](../../literature/pdf/EJZ10--arxiv-v2.pdf#page=39) | ArXiv v2, Theorem 6.9 on pp. 39–40, size seven over an associative integral algebra. |
| [Finding](#finding) | [EJZ10 elementary group](../../literature/pdf/EJZ10--arxiv-v2.pdf#page=1) | Theorem 1.1 at size three over the finitely generated unital free associative ring. |
| [Finding](#finding) | [AT26 decomposition](../../literature/pdf/AT26.pdf#page=4) | ArXiv v1, Definition 2.1 and Theorem 2.5 for the Kazhdan image and auxiliary group. |
| [Finding](#finding) | [AT26 partial bijections](../../literature/pdf/AT26.pdf#page=7) | Lemmas 3.2 and 3.4 and Proposition 3.3, uniform estimates and improvement at a common scale. |
| [Finding](#finding) | [AT26 groupoid](../../literature/pdf/AT26.pdf#page=11) | Definitions 4.1 and 4.3 and Lemma 4.2, representative comparison and composition. |
| [Finding](#finding) | [AT26 bisections](../../literature/pdf/AT26.pdf#page=14) | Lemma 4.4 and Proposition 4.5(a),(c), approximation of centralizing generators and fixed words. |
| [Finding](#finding) | [BJ26](../../literature/pdf/BJ26.pdf#page=4) | ArXiv v1, Lemmas 2.1 and 2.2, pp. 4–6, simultaneous repair and order comparison under the prescribed normalizers. |
| [Finding](#finding) | [KT26](../../literature/pdf/KT26--arxiv-v3.pdf#page=8) | ArXiv v3, Lemma 4.2 and overlap estimates of Lemma 4.3, supporting the scale choice in BJ26. |
| [Finding](#finding) | [KT19](../../literature/pdf/KT19--arxiv-v3.pdf#page=6) | ArXiv v3, Proposition 3.3, comparison of the local boundary estimate. |
| [Finding](#finding) | [Kun16](../../literature/pdf/Kun16.pdf#page=6) | ArXiv v5, Theorem 1 and Proposition 11, comparison with the labeled form and local improvement used in AT26. |
| [Finding](#finding) | [C467](../../claims/Yin_C_A0467_v1.md#finite-local-models-of-the-kernel) | Antecedent of the Laurent reduction, whose matrix version is checked in C492. |
| [Finding](#finding) | [ES05 closure](../../literature/pdf/ES05.pdf#page=3) | Comparison for products and the extension proved directly in C492. |
| [Finding](#finding) | [Hir14](../../literature/pdf/Hir14--author.pdf#page=30) | Author manuscript, Proposition 3.9 and Theorem 3.10, identification of the effective emptiness and low basis arguments. |
| [Finding](#finding) | [Man25](../literature/Man25/Yin_U001.md#finite-word-tests) | Fixed-interval polynomial comparison only. |
| [Finding](#finding) | [R410](Yin_R_A0410_v1.md#finding) | Cross-check of the unchanged C466 polynomial, compactness and low basis steps. |
| [Finding](#finding) | [R434](Yin_R_A0434_v1.md#finding) | Cross-check of the unchanged C492 presentation and both implications of conclusion 1. |
| [Finding](#finding) | [R435](Yin_R_A0435_v1.md#finding) | Cross-check of the unchanged C493 proof and local boundary estimate in the permutation convention. |
| [Finding](#finding) | [R436](Yin_R_A0436_v1.md#finding) | Cross-check of the unchanged C494 proof and its invocation of C493. |
