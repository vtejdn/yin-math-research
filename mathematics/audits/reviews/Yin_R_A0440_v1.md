---
author: Yin
---
# A counterexample to the converse of the determinant bound

## Finding

At 2026-12-13T21:23 UTC I found that [C495 v1](../../claims/Yin_C_A0495_v1.md#statement) proves the negative answer to [A0007 v1](../../tasks/Yin_T_A0007_v1.md#contract).
The same group works for all positive finite powers and all square matrix sizes, contains an involution and has low word problem.
The proof also gives the stated result for uniformly effectively closed families and the non-enumerability assertion on presentations containing the square relator.
I found no unresolved premise needed for these conclusions.
Two qualifications below concern the coefficient bound and the endpoint in the external game theorem.

I was a separate Codex reviewer for Yin, with no role in developing the proofs.
I received the task, candidate hash, relevant claim numbers and scope of the adversarial review.
I inspected the statements, arguments and original source passages before consulting previous findings.
I received no proof-development dialogue or defenses.
After reaching my findings I compared the relevant passages of R410 and R434–R436 and checked the new BCV24 source note, including its estimates against the paper.
This review makes its own checks of the project arguments.
The task and claims are the versions at commit `3954a5a33398d6bd7b390ef19d643eb4473ed555`, including the initial C495 blob `12ac7d629ca8c0698b256676724a69923f4206db`.
I also checked the subsequent source note update through BCV24 U001 blob `8e7a24bd1a41662bd6d3ec55cbcb81d9a35ad968`.
The external editions and scope are specified below.

### Why the determinant tests apply to the selected group

The marked quotient map \(F_d\rightarrow F_d/N\) gives the product quotient on every finite power.
The coefficient of its identity tuple is tested on each formal tuple \((g_i)\) by \(\prod_i\mathbf 1_N(g_i)\).
This is exactly the trace of left convolution at the identity vector, with no averaging over subgroups.
Every matrix downstairs lifts term by term.

I read the size bound in C495 in the precise sense of [C466, (2)](../../claims/Yin_C_A0466_v1.md#a-rational-logarithm-approximation).
For formal matrix coefficients \(c_{ij,g}\) take an integer \(M\ge\max(1,(\sum_{i,j,g}|c_{ij,g}|)^2)\).
Each matrix unit times a group translation has norm one, so this bounds the Gram spectrum in every quotient.
Taking the absolute value after signed summation would fail already for \(1-g\) with \(g\) an involution.
C466 explicitly takes absolute values first.

The geometric tail bound in C466 decreases by \(Ms^{j+2}/((j+1)(j+2))\) before taking the minimum with \(H_M\).
For \(j\ge M\) the added harmonic term has nonpositive coefficient.
The identity \(x\sum_i H_i(1-x)^i=-\log x\) for \(0<x\le1\) thus gives the decreasing limit \(\log t\) at \(x=t/M>0\), while every polynomial vanishes at zero.
This includes \(M=1\) and a zero matrix.
Applying monotone convergence to \(p_M-p_j\) with the finite spectral measure of mass \(k\) permits a limiting integral of \(-\infty\).
Nonnegativity of every rational trace is equivalent to nonnegativity of that limit.
The Gram integral is twice (1) even at the kernel.

The ES05 convention is explicit on p. 5.
Theorem 5 applies to \(B^*B\), and the approximation proof with positive input \(A=B^*B\) uses \(\Delta=(B^*B)^2\), giving four times (1).
The product of the nonzero eigenvalues of an integral positive semidefinite matrix is the absolute value of the lowest nonzero coefficient of its characteristic polynomial, including the empty product.
Division by vertex count leaves the matrix trace unnormalized.
Cartesian products preserve the sofic approximation since errors add and fixed fractions multiply.
Thus every sofic marking passes the tests for every finite power.
No convergence of finite logarithmic determinants to the target is needed.

### From machines to finite permutation tests

I checked [BCV24](../../literature/pdf/BCV24.pdf#page=20), arXiv:2501.00173v1, Theorem 2.31 and the definitions on pp. 15–18 and 25–27.
The verifier in its construction gives a finite tree of sampler computations, with guaranteed termination for the needed length and constraint inputs.
For the level-five version, Remark 4.32 on p. 103 explicitly gives the uniform finite seed and the two outputs.
Enumeration does not test whether an arbitrary verifier is bounded.
Malformed constraint outputs mean certain rejection, encoded by the lone equation on \(J\).
Repeated questions use a single answer and coefficients add modulo two.
The local proof covers empty bit sets and uses no quantitative bound from BCLV24.

The perfect signed permutation strategy supplied by Theorem 2.31 has commuting observables on each edge, and its losing joint answer projections vanish by faithfulness of normalized matrix trace.
The readable signs of each basis vector select the appropriate parity equations on all edges at once.
On the signed copies the parity products therefore fix the point, all letters square to the identity and the sign flip is central and free.
Conversely a sequence of passing fractions tending to one allows a free involution after doubling and repairing only a vanishing fraction of points.
For each question, all products in its fixed finite elementary abelian group agree with the multiplication table on a common set of relative size tending to one.
The three products for \(d,e\), \(c,d+e\) and \(c+d,e\) at the same point give the table at its translate by \(e\).
Readability is invariant there by commutation, including with \(J\).
Changing the remaining question letters to identities on the complement preserves \(J\) and costs a vanishing fraction for each fixed word.

In the resulting antisymmetric space the readable projections \(P,Q\) are diagonal.
Commuting \(Q\) with its own parity operator \(V\) and cyclically moving \(Q\) gives \(\tau(PUQV)=\tau(QPUV)\) without assuming commutation across questions.
On each selected pair with a passing point, the unique readable signs force the parity product including the sign of \(J\) to fix the difference vector.
The exceptional pairs have vanishing relative mass.
The assignment probability minus the signed expectation equals twice the probability of this assignment and a parity violation.
Its absolute value is bounded by twice the exceptional fraction.
The finite union bound gives a vanishing total failure probability.
These are finite-dimensional synchronous strategies in the precise sense of BCV24.

I use only \(\operatorname{val}^*(G_M)\le1/2\) for nonhalting.
Theorem 2.31 prints the strict inequality reported in C495.
The last inference on p. 33 from \(E(G_M,1/2)=\infty\) excludes attainment at or above \(1/2\), leaving the supremum possibly equal to \(1/2\).
The weaker conclusion already contradicts the preceding strategies.
I checked the [source note](../literature/BCV24/Yin_U001.md#bcv24-u001) on this distinction and the sufficient choices of \(C\) and \(K\) in (226)–(229).
In particular \(A=c_3\epsilon_2^{-c_3}\) grows at most polynomially in \(n\lambda\) for fixed level, so \(K\ge(2+\log_2 A)AT\) is available in (221).

For the threshold comparison (225), the bounded verifier is the input \(V\).
The transformation uses it at \(2^n\) for \(n\ge2\), in accord with Definition 2.50 and footnote 28 despite the unrestricted index printed in Definition 4.33.
The bounds required on the output for Theorem 5.1 are supplied directly on p. 105.
The argument on p. 129 explicitly preserves commutation along edges.
For the dimension estimate there, Corollary 4.43 followed by Theorem 4.24(3) with bounded \(k/d\) gives the factor \(2^k(1-O_h(\sqrt{\epsilon_1}))\), where \(k=2^{\lambda n}\), and a threshold \(1-O_h(\epsilon_1^{1/16})\).
The intermediate display on p. 129 omits this factor, and this calculation alone does not give the linear error in the factor printed on p. 105.
Taking \(\epsilon_1>0\) fixed sufficiently small makes the factor at least \(2^{k-1}\) and the threshold at least \(1/2\), precisely the comparison needed in (225).
These checks concern the use of the stated game result and the indicated source estimates.
I accept the external reduction results at the needed scope without certifying the full compression proof.

### The presentation and the two directions of C492

Only conclusion 1 is needed.
The empty pattern list gives a killed generator and no exact model.
Otherwise the two outer diagonal blocks of \(\mathcal T\) use the same central scalar.
Consequently \(Z\) is central, and the reverse product \(VU\) vanishes.
In the opposite-root commutator the single surviving cross term is \(Z(u)E_{ii}\) with the stated positive sign.
Multiplication over the seven indices gives \(z(u)\).
The displayed ring generators produce the independent middle block, both columns and the corner by multiplication.
EJZ10, Theorem 6.9 with \(R_0=\mathbb Z\), \(n=7\), gives exactly the finite Kazhdan cover with (E1)–(E6).
A third index implements products of ring entries, so all required lifts are computable.
Centrality is imposed on the specified lifts, and the conjugation relations in both directions force normalization of the cover image.
No inverse substitutions on the free ring are assumed.

For a finite exact model, powers of the cycle and the coordinate projection generate all matrix units, even for one point.
The pattern projections are orthogonal and sum to the identity.
On specialization the two \(q\)'s for a letter become inverse permutation matrices.
The dilations become invertible diagonal operators, and the shear acts by adding \(t^{-1}\) times the first coordinate to the second.
The law (6) is the product of those triangular matrices with permutation of the coordinates.
Left multiplication on the two columns respects the cross term \(uv\) by associativity, even over the noncommutative middle algebra.
Evaluation at \(2\) sends the first coordinate of the kernel to zero, so the shear preserves integrality of the second, also for the inverse.
The image of \(j\) has second coordinate \(I_m/2\) modulo integral matrices and order two.
The dilation doubles its designated pattern element modulo the kernel and fixes the other pattern elements.
The shear adds \(I_m/2\) in the second coordinate of the sum because the pattern projections sum to \(I_m\).
Conjugating the diagonal projection for the color at \(ws\) transports its support by \(s\) to that for \(w\).
These verify (4) and all cover conjugations in the same target.

For the finite multiplication table, \(d>2N\) prevents collisions of the tested Laurent exponents, and a sufficiently large modulus preserves every failed scalar-block equality.
The additive test on a cyclic basis is well defined since \(2^NM_0 2^i\) is a multiple of \(M_0\) for \(i\ge-N\).
The tested first evaluations have absolute value below \(M_0\), and the second ones are compared modulo integers.
The kernel therefore gives exactly the required central equalities on the differences and multiplication tests.
It need only be additive because its image under \(z\) is central.
There is no requirement that the normalizers act on these finite quotients.

For each fixed left multiplier of (6), the exponent boxes lose \(O(1/n)\) of their points.
Conditional on an admissible exponent vector, only boundedly many coefficients change by bounded amounts inside the larger exponent interval.
This gives the required vanishing boundary.
In (7) the two kernel translations multiply to the translation by \((gg'u)^{-1}\cdot(h(g\cdot h'))\) on the common interior.
A nontrivial kernel element acts there by a nonidentity regular translation, and a nontrivial second coordinate moves the first index.
Completing partial bijections thus proves soficity and gives a detecting image of the presentation.

Conversely, in any detecting quotient the Kazhdan image is infinite.
A finite image would force every \(a_\alpha\) to have odd order by conjugacy to its double.
Then \(a\) and its conjugate \(a+j\) would both have odd order, impossible for commuting elements differing by an involution.
Restrict the approximation to this Kazhdan image, using inversion to convert right actions to left actions.
The AT26 edits cost a vanishing fraction for each fixed word.
For a normalizer permutation \(\tau\), the component labels of \(\tau v\) change along only a vanishing fraction of edited edges by the conjugation words.
Expansion bounds the mass outside each most frequent label after summation.
Applying the same argument to the inverse gives mutual matches with total symmetric-difference loss \(o(|V_n|)\).
Weighted Markov estimates apply simultaneously to both relative overlap losses and all finitely many relation tests.

In BJ26, Lemma 2.1 the repair scale can dominate this common error \(\delta_n\) for any fixed repair factor.
Let \(w_s\) represent the conjugate of generator \(s\) by this normalizer.
For \(C\) matched to \(C'\), pulling back an allowed map costs at most
\[
  \frac{|C'|}{|C|}\varepsilon_n\sum_s |w_s|+O(\delta_n)
\]
in defect, since each omitted point costs at most one preimage per occurrence.
The size ratio tends uniformly to one on the retained pairs.
One factor larger than all the length sums and the composition and inversion bounds suffices.
Restriction and repair change agreement fractions by \(o(1)\).
The agreement dichotomy thus gives injectivity on classes, and loss of intermediate points in the overlap is negligible for composition.
This verifies the use of Lemma 2.2 for the whole finite list.
The map \(H_{C'}\rightarrow H_C\) sends the class of \(h\cdot x\) to that of \(x\).
The classes of the prescribed central words commute, and \(j\) has order exactly two by movement and squaring.

In particular it is transport by \(d_\alpha^{-1}\) that replaces \(p_\alpha\) by \((p_\alpha-1)_+\) and fixes the others with probability \(1-o(1)\).
The array has the same law at a uniformly permuted point.
Testing strict inequality against \(1\) and against \(\max(p_\beta,1)\) eliminates exponent one and all positive maximum ties, even for unbounded orders.
At a unique positive maximum \(p\), multiplying a sum by the odd parts of the orders and \(2^{p-1}\) detects exactly the presence of the top term.
Thus the exponent of \(a\) equals one with vanishing probability.
If every exponent were zero then \(a+j\) would have exponent one, and transport by \(b_0^{-1}\) would give that exponent for \(a\) at the image point.
This eliminates the all-zero case, even for a single pattern.
Summing the transport relations over colors fixes \(a\), so comparison of subset sums at the two ends of an edge yields (10).
Changing variables handles inverse letters, and iterating for the finitely many prefixes gives the required colors and relators with vanishing error.

### The two auxiliary actions

In C494 the free associative ring has a fixed finite generating set independent of \(a\).
EJZ10, Theorem 1.1 therefore gives a fixed positive Kazhdan constant for the generating set of \(\operatorname{EL}_3\), using bounded word lengths of a finite Kazhdan set.
The group is infinite by the integral root subgroup.
Truncating degrees above the witness degrees and reducing coefficients modulo a large integer preserves every chosen nonzero entry in one finite ring.
This supplies the separating quotients.

Under the finite specialization \(u^iv u^{a-j}\) acts as the matrix unit from \(j\) to \(i\).
Commutators through a different block give all within-block additions.
Over \(\mathbb F_2\) these additions and swaps give every required linear map.
The two triples in the formula for \(h_b\) have product \(\operatorname{diag}(U,U^{-1})\).
The equality \(U=U^{-1}\) is used only in the perfect model, where \(r=3a\) is even.
Since \(J\) is central and free there, the constant difference map on binary functions is onto and is preserved by each pullback \(T_b\).
The induced block additions on the difference vector are invertible, so its nonzero locus is invariant and nonempty.
Evaluation at \(x\) gives the required rules, including the signed steps since \(b^{-1}x=bx\), and detects \(J\) everywhere.

For the converse, choose one sufficiently large even \(a\) before taking increasing prefixes.
This is possible since the ratio in C493 (1) tends to zero with the group and generators fixed.
The computable list needs no effective choice of \(a\).
Using a model with error below \(1/l\) at prefix \(l\) gives all fixed relations asymptotically.
The extra regular quotient factor separates nonidentity words up to length \(l\) while the other letters act trivially on that factor.
Colors pulled back from the first factor have identical errors.
This supplies precisely the sofic approximation and asymptotic commutation required by C493.
It imposes no approximation hypothesis on the final group.

### From C493 to unweighted permutations

The AT26 scale choice allows the radii in Lemma 3.2 to grow, so all retained components satisfy each fixed relation uniformly up to a vanishing error.
Deleting the excluded components costs vanishing mass for each fixed path.
The loss in composing representatives is bounded by the improvement error plus the distance within a class.
Proposition 4.5(a),(c) gives the bisection approximations for generators and hence fixed words, with inverse errors controlled by multiplication with the inverse bisection.
These are initially estimates in vertex weight.
Inside a connected family any two objects admit an arrow, so their sizes are uniformly comparable with ratio tending to one.
One can select a family with vanishing bad weight and then a good source.
The sets of arrows from it to each target are equinumerous.

Errors at a good target pull back along any one arrow with only the size ratio and the uniform domain loss.
This proves uniform row comparisons without a union bound over the growing number of arrows.
For two rows, approximate invariance of their difference under the fixed general linear group splits its nonzero mass \(p\) equally up to \(o(1)\).
Only vectors supported on the exceptional block can leave its nonzero set, apart from the row errors.
Entering and leaving counts match under a permutation, giving the factor two in (8).

The translates of the centered indicator are uniformly bounded, so the fixed relations act trivially on their closed span in the Hilbert space ultraproduct.
Expansion excludes invariant vectors there by (9), obtained by integrating the squared positive and negative parts after subtracting a median.
The squared norm in the limit is \(p_*(1-p_*)\).
The Kazhdan bound gives \(\kappa^2 p_*(1-p_*)\le 2p_*(2^a-1)/(2^r-1)\), forcing \(p_*=0\) or \(p_*>3/4\).
Maximizing among distances at most \(3/4\) gives uniform vanishing diameter and transitivity.
Common precomposition in (7) gives well-defined partial bijections of classes with the correct inverses.
A single witness with all intermediate targets good suffices for all words at a class, even with mixed colors.

For a signed letter the number of lost thresholds at a class \(i\) is at most \(m_i-d_i\), since surviving arrows inject into the target class.
Their sum counts at most the arrows lost to bad targets.
Adding the unwitnessed mass and averaging with weights \(|Q_t|\) yields one nonempty threshold set with vanishing total missing fraction.
Extending by inverse-compatible permutations costs at most the sum of those fractions along the fixed finite paths.
An ultrafilter limit of zero thus gives actual finite models at every positive tolerance.

### The quantifiers and the final marking

For a halting machine every listed presentation admits its own detecting sofic quotient.
If a nonhalting machine had such quotients for all indices, C492 would give arbitrary accuracy separately at every index, and the preceding argument would give permutation test value one.
Hence at least one index belongs to the sofic radical.
Dovetailing a putative recognition procedure over those indices would recognize nonhalting, contradicting the diagonal argument in C495.
The square relator can be included even in the trivial case.

For any family in C495 the existence of a marked quotient detecting the distinguished word is the consistency of the enumerable Boolean conditions on one normal subgroup.
Compactness and finite truth tables semidecide inconsistency uniformly.
The family radical is contained in the sofic radical, strictly so on the square-relator inputs by non-enumerability.
Fixing a triple in the difference gives a nonempty effectively closed class of markings, all nonsofic and all detecting the involution.
The determinant tests above are uniform in rank and enumerate all powers, lifts, sizes and polynomial indices on these same membership bits.
A divergence requirement on a diagonal oracle computation is effectively closed since halting uses finitely many bits.
Keep each such requirement exactly when it preserves nonemptiness.
The halting oracle decides emptiness at each finite stage, so the requirements determine the jump using that oracle.
Compactness supplies a common member, and its jump also computes the ordinary halting set by ignoring the oracle.
Taking power one finishes the original contract.

I accept the stated EJZ10, ES05, AT26 and BJ26 inputs at the scopes below after checking the original statements and their applicability.
I found the source evidence adequate for these uses.
This conclusion excludes the strict game endpoint, a full audit of external proofs, the other assertions of C492 and the other degree and model bounds of C466.
Neither the conditional algorithm of C492 nor a displacement bound, a decision about a particular nonhalting index or a torsion-free example enters this chain.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [A0007 v1 contract](../../tasks/Yin_T_A0007_v1.md#contract) | Complete counterexample criterion with the left regular trace, unnormalized matrix trace, zero singular values omitted and torsion allowed. |
| [Finding](#finding) | [A0007 approval](../../tasks/Yin_T_A0007_v1.md#decision-approved) | Selected version and original question at review. |
| [Finding](#finding) | [C495 statement](../../claims/Yin_C_A0495_v1.md#statement) | All conclusions, including every power, low degree, the involution and the general effective obstruction. |
| [Finding](#finding) | [C495 argument](../../claims/Yin_C_A0495_v1.md#argument) | Whole chain with the nonhalting bound at most one half and the coefficient bound of C466. |
| [Finding](#finding) | [C495 initial decision](../../claims/Yin_C_A0495_v1.md#decision-initial) | Exact proposed support and dependencies before adoption. |
| [Finding](#finding) | [C466 statement](../../claims/Yin_C_A0466_v1.md#statement) | Effective closedness, enumerable radical and low member at the needed scope. |
| [Finding](#finding) | [C466 argument](../../claims/Yin_C_A0466_v1.md#argument) | Polynomial (2), finite compactness and low basis construction. |
| [Finding](#finding) | [C466 decision](../../claims/Yin_C_A0466_v1.md#decision-reviewed-finite-tests) | These three steps with the tuple trace extension in C495. |
| [Finding](#finding) | [C492 statement](../../claims/Yin_C_A0492_v1.md#statement) | Definition and conclusion 1 only. |
| [Finding](#finding) | [C492 argument](../../claims/Yin_C_A0492_v1.md#argument) | From the cover through both directions of (2), including (3)–(10). |
| [Finding](#finding) | [C492 decision](../../claims/Yin_C_A0492_v1.md#decision-reviewed-local-coloring) | Finite presentations and both model implications independent of the converse under investigation. |
| [Finding](#finding) | [C493 statement](../../claims/Yin_C_A0493_v1.md#statement) | All hypotheses and simultaneous point stabilizer tests. |
| [Finding](#finding) | [C493 argument](../../claims/Yin_C_A0493_v1.md#argument) | Groupoid comparisons, spectral estimate, witnesses and unweighted action. |
| [Finding](#finding) | [C493 decision](../../claims/Yin_C_A0493_v1.md#decision-reviewed-row-separation) | Complete result as applied to the auxiliary group of C494. |
| [Finding](#finding) | [C494 statement](../../claims/Yin_C_A0494_v1.md#statement) | Both implications and the computable list of presentations. |
| [Finding](#finding) | [C494 argument](../../claims/Yin_C_A0494_v1.md#argument) | Fixed group, word choices, perfect finite model, separating factor and extraction. |
| [Finding](#finding) | [C494 decision](../../claims/Yin_C_A0494_v1.md#decision-reviewed-binary-table) | Both directions at the stated, different model hypotheses. |
| [Finding](#finding) | [JZ19 definition](../literature/JZ19/Yin_U001.md#rank-and-approximation-definitions) | Right actions and simultaneous finite word tests. |
| [Finding](#finding) | [JZ19 original](../../literature/pdf/JZ19.pdf#page=6) | Section 1.3, printed p. 469, conversion by inversion. |
| [Finding](#finding) | [ES05 source unit](../literature/ES05/Yin_U001.md#es05-u001) | Integral determinant bound for sofic markings with the stated kernel convention. |
| [Finding](#finding) | [ES05 original](../../literature/pdf/ES05.pdf#page=5) | ArXiv v2, Section 1.5 and pp. 16–18, Proposition 6.1(b), Lemma 6.4 and Theorem 5. |
| [Finding](#finding) | [ES05 closure](../../literature/pdf/ES05.pdf#page=3) | Amenable quotient and product closure for comparison with the direct constructions. |
| [Finding](#finding) | [Man25 comparison](../literature/Man25/Yin_U001.md#finite-word-tests) | Lemma 3.5 on p. 10 for the fixed-interval approach only. |
| [Finding](#finding) | [Hir14](../../literature/pdf/Hir14--author.pdf#page=30) | Proposition 3.9 and Theorem 3.10 for compactness and low basis attribution. |
| [Finding](#finding) | [C467 comparison](../../claims/Yin_C_A0467_v1.md#finite-local-models-of-the-kernel) | Finite Laurent table construction adapted and proved in C492. |
| [Finding](#finding) | [EJZ10, Theorem 6.9](../../literature/pdf/EJZ10--arxiv-v2.pdf#page=39) | ArXiv v2, pp. 39–40, the integer presentation with matrix size seven. |
| [Finding](#finding) | [EJZ10, Theorem 1.1](../../literature/pdf/EJZ10--arxiv-v2.pdf#page=1) | Property (T) at size three over the unital free associative ring. |
| [Finding](#finding) | [AT26, Theorem 2.5](../../literature/pdf/AT26.pdf#page=4) | ArXiv v1, pp. 3–4, labeled expansion for both auxiliary Kazhdan groups. |
| [Finding](#finding) | [AT26, Lemmas 3.2 and 3.4](../../literature/pdf/AT26.pdf#page=7) | Pages 6–10, good components, scale and repair estimates including Proposition 3.3. |
| [Finding](#finding) | [AT26, Definitions 4.1 and 4.3](../../literature/pdf/AT26.pdf#page=11) | Pages 11–12, Lemma 4.2, arrow products, representatives and bisections. |
| [Finding](#finding) | [AT26, Proposition 4.5](../../literature/pdf/AT26.pdf#page=14) | Pages 12–15, weighted approximation and multiplicativity in parts (a) and (c). |
| [Finding](#finding) | [BJ26, Lemmas 2.1 and 2.2](../../literature/pdf/BJ26.pdf#page=4) | ArXiv v1, pp. 4–6, simultaneous repair and pullback under the finite list of normalizers. |
| [Finding](#finding) | [BCLV24](../../literature/pdf/BCLV24.pdf#page=38) | ArXiv v1, Definition 7.1 and Theorems 7.3–7.4 on pp. 38–39 for comparison with the simultaneous test and its limiting argument. |
| [Finding](#finding) | [BCV24, Theorem 2.31](../../literature/pdf/BCV24.pdf#page=20) | ArXiv v1, machine to tailored game, perfect signed commuting strategy on edges and nonhalting value at most one half. |
| [Finding](#finding) | [BCV24 strategies](../../literature/pdf/BCV24.pdf#page=15) | Pages 15–18, Definitions 2.16–2.27, synchronous quantum value, readable variables and signed permutations. |
| [Finding](#finding) | [BCV24 encoding](../../literature/pdf/BCV24.pdf#page=25) | Pages 25–29, 32–33 and 103–105, finite sampler, lengths, equations, threshold dimension and the level-five version. |
| [Finding](#finding) | [BCV24 source note](../literature/BCV24/Yin_U001.md#bcv24-u001) | Endpoint, dimension factor and final constant choices through the source note revision specified above. |
| [Finding](#finding) | [BCV24 threshold estimates](../../literature/pdf/BCV24.pdf#page=199) | Pages 199–203, (225)–(229), with the comparison of Theorem 4.24, Corollary 4.43, pp. 105 and 129–131 and Theorem 6.1 at the stated limited scope. |
