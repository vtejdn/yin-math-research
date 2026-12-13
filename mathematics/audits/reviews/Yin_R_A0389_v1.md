---
author: Yin
---

# Independent review of rank jumps and failure of recovery for kernel projections

## Rank jumps

At 2026-12-13T06:21 UTC I reached the following independent finding for Yin on the [worktree candidate dated 2026-12-13T06:12 UTC](../../claims/Yin_C_A0447_v1.md#decision-rank-jumps).
I was a separate reviewing agent with no role in proof development or repair.
I received the research objective, the fixed candidate and the assignment without drafts, development discussions, author defenses or a prior review of this candidate.
I reconstructed the argument and reported my initial findings before consulting the review records of the dependencies.
The [statement](../../claims/Yin_C_A0447_v1.md#statement) follows in full from the [argument](../../claims/Yin_C_A0447_v1.md#argument) with the inputs and conventions checked below.
In particular (2) gives both reductions for the join, and the same integral expression works for every indicated degree.
Neither alternative is selected unconditionally.

### Obtaining the finite pattern or the separated sequence

For the [original complex problem](../../tasks/Yin_T_A0001_v1.md#contract), finite support permits restriction to a finitely generated subgroup even for rectangular matrices.
I used the [subgroup finding](Yin_R_A0275_v1.md#exact-one-sided-criterion-over-the-actual-subgroup-division-ring) for the actual inclusion.
Left convolution is a direct sum over right cosets, with the trace evaluated on the identity coset, so both kernel projections and defined affiliated inverses extend and dimensions agree.
The [range finding](Yin_R_A0201_v2.md#all-real-nullities) covers the passage from any noninteger complex rank, including an irrational one, to a rational failure on a finite direct power and then to a positive integral Gram matrix of nullity \(1/2\) on some marking.
This passage makes no computability assertion about that marking.

The sum of absolute coefficients bounds the norm because each matrix unit times a group element has norm one.
Taking \(D\) above the square of that bound makes the operator in (3) a positive contraction whose powers converge strongly to the kernel projection.
Normality gives the decreasing traces.
Finite expansion leaves only tests of identity words, with exact rational values for integral coefficients.
For computable complex coefficients, refining rational upper bounds on these finitely many operations and taking running minima gives the uniform upper approximation.

The forbidden patterns for normal subgroups and extraction of positive roots are enumerable.
On the computable binary tree testing the first \(m\) enumeration stages within prefixes of length \(m\), no infinite path means some level is empty by finite branching.
Thus \(0'\) decides extendibility and supplies paths in nonempty classes.
For the fixed Gram matrix some finite \(j\) works at the initial half-nullity marking since \(1/2<5/8\).
The selected \(Q\) need only satisfy \(\nu_Q(Y)\ge1/2\).
Its finite tests for \(h_j\) already force the upper bound \(5/8<3/4\) on the full cylinder.
If the first alternative fails, every refinement containing \(Q\) therefore has some realization with nullity at most \(1/4\), including the possibility of equality.
For that realization some finite moment is strictly below \(1/3\).
At each candidate moment the test is clopen with an effective description.
The prefix from \(Q\) and the original cylinder enter each query as finite constants, so no jump beyond \(0'\) is used to find the moment and select a point.
This gives (7) uniformly in \(l\) with \(1/3<5/12<1/2\).

I checked the separate use of the [low selector and projection finding](Yin_R_A0356_v1.md#fixed-word-problem).
On failure the first successful index exists and is fixed once.
The selector computes the corresponding group's word tests from \(B_\circ\) on the nonempty class, so the search for a moment below a rational threshold is decided by \(B_\circ'\equiv_T0'\).
This is the bound needed for the length choices in C414.
There the six copies yield \(4\delta<1/14<5\delta\), seven interval blocks give nullity \(1/2\), and the free compression and complementary ranks give an actual projection in \(D_{\mathbb Q}(F_e)\).
The resulting \(P:=F_e\) has word problem computable in \(0'\).
Nothing requires a uniform procedure deciding whether a successful index exists.

### The group and the matrix for a sequence

I used the [orbit finding](Yin_R_A0355_v1.md#conjugacy-orbit) for the embedded pair groups, the normal forms, the torsion and the linearization, checking the extension to arbitrary finite markings and uniform word tests.
In either projected list, grouping adjacent equal indices in a reduced word leaves nonzero separating powers between runs, proving freeness for every finite \(d\).
The prefix test is on the reduced free word.
In **both** lists the recovered lift must equal the original base element, as in the cited C413 test.
For the first list this just excludes any surviving \(Q\)-syllable in the reduced base word.
Testing only the projection would wrongly admit every element of \(Q\).
The second lift inserts the prescribed \(h_i\)'s.
The test and rewriting use only the marked word problem, also with trivial or repeated labels.
Each Britton reduction removes two stable letters.
The relations give \(a=y^{-1}xy\) and \(h_i=y^{-1}a^{-i}xa^iyx^{-i}a^{-1}x^i\).
Killing \(Q\) and sending \((a,x,y)\) to \((x,x,1)\) or \((1,1,y)\) gives the two infinite cyclic retractions.

At either new endpoint the incident factors retract onto the common cyclic subgroup.
Killing that endpoint retracts their amalgam onto the free neighbor list, and killing the opposite parity in the old interval gives the same retraction there.
In each factor membership in a retract is equality with the retracted word, which also supplies the rewriting.
Alternating normal form thus gives a terminating algorithm by induction on the number of factors and interval size.
Edge maps are injective, so each prescribed pair survives in the union.
Finite cyclic subgroups fix a vertex in the corresponding trees without inversions, giving torsion-freeness by induction.
The shift preserves order and distances, so it acts by an automorphism and the extension has torsion-free cyclic quotient.
Moving shifts to the end either detects nonzero height or leaves a single finite interval to test.
In particular \(v^jy'v^{-j}=s^{-(2j+1)}bs^{2j+1}=c_{2j+1}\) with the required order of the pair.

Substitution and linearization add one equation per new coordinate.
The inverse-letter equation \(xw=u\) determines the intended output \(x^{-1}u\), and the same check applies to \(y\).
Reconstruction and coordinate projection are bounded inverse equivariant maps on kernels, hence preserve dimension by polar decomposition.
This proves (5) with \(n\) and the three coefficient matrices fixed before choosing the sequence.

The distinct lamp sites supply commuting fair projections with product trace and nonzero shift terms have trace zero.
This gives the trace representation checked in the range finding, now with the independent regular factor \(B\).
Here \(t^{-1}\) reads site \(k+1\) and \(t p_0 t^{-1}\) reads bit \(k-1\).
Almost surely no infinite open ray occurs.
On a block \([i,i+j]\), the values of \(u,w\) propagate by \(v\), and \(w_i=y'u_i\) gives \(w_{i+j}=v^jy'v^{-j}u_{i+j}\).
The last row at the right endpoint is (5) since \(A_2\) commutes with the diagonal group action.
The parameters are exactly \(u_{i+j}\) in that kernel and the two free columns \(\lambda_i,\mu_{i+j}\), also when \(j=0\).
All other coordinates are bounded functions of these on each finite block with a bounded coordinate inverse.
The closed edge contributes zero propagation rows and couples no adjacent blocks.

Kernel projections are measurable by bounded spectral approximation, and all diagonal trace contributions are nonnegative.
For each fixed origin position the pattern has probability \(2^{-j-2}\).
Summing the \(j+1\) positions takes the whole block trace once.
Thus the free columns contribute \(2n\sum_{j\ge0}2^{-j-2}=n\), and the other term is the stated weighted sum.
The Schur block in C248 v2 (7) is invertible in affiliated matrices because the original inverse gates for \(p\) remain defined.
Triangular elimination there adds no kernel dimension, without a bounded inverse assumption on that block.
Clearing rational denominators and taking the adjoint square preserve the kernel.
The restricted lamps, shift and finite products give finitely generated torsion-free groups with the stated word algorithms.
In \(L_X\) finite arrays use only finitely many \(X\)-bits, and the commutator at \(j\ge0\) is nontrivial precisely for \(j\in X\) since the central letter has infinite order.
The additional factor therefore gives exact degree without changing the matrix or its trace.

### Both reductions and the recovery obstruction

Write \(r_j:=\nu_{Q_j}(Y)\), \(a_j:=2^{-j-2}\), and bound the \(r_j\) by the input size \(m\).
For any omitted index, truncating before \(K\) leaves a tail at most \(m2^{-K-1}\).
One algorithm with the omitted index as input takes running minima of upper estimates for the finite sum plus this bound.
They converge from above by first fixing a sufficiently small tail and then refining the finitely many remaining terms.
If \(L\) is a lower estimate for the total \(\eta\) and \(U\) an upper estimate for \(n+\sum_{i\ne j}a_i r_i\), then \((L-U)/a_j\) bounds \(r_j\) from below.
These estimates converge to \(r_j\) and can be run with its direct upper estimates to any requested precision.
No separation of digits, uniform speed of convergence or computation of the coefficients from the total is used.
The total itself is upper semicomputable in \(X\).
For rational \(q\), \(\eta<q\) holds exactly when an upper estimate drops below \(q\).
Thus \(X'\) decides the strict test and permits bisection even at equality.
Also \(X\le_T X'\) by a single-query halting program.
This is a bound for the real via approximations, independent of extraneous information one could encode in a choice of name.

A test at word index \(k\) can stop the simulation at step \(k\) since every later halting choice agrees on that word with \(Q\).
The resulting word algorithms use \(X\) uniformly in both indices.
From \(X\oplus\eta_X\) the preceding estimates distinguish the two sides of the midpoint in (7) at every program index.
The lower side means halting.
This gives the reverse reduction, and the diagonal contradiction rules out \(X\)-computability of \(\eta_X\).
The construction needs a reduction of \(0'\) to each chosen \(X\), with no uniform index for all such reductions.
All formal matrix data are independent of this choice.

I checked necessity in C446 against its [independent finding](Yin_R_A0388_v1.md#computable-traces).
At fixed supports each nonempty algebraic rank sublevel at a rational threshold is effectively closed in \(X\) and admits an \(X\)-computable Zariski dense sequence using finitely many rational chart boxes.
The descending chain condition gives a rational upper threshold isolating the desired rank from above.
Taking the supremum along such a dense sequence and then using Schur elimination gives individual lower rank approximations over the complex division closure.
Applying these to a projection and its complement computes the trace without access to the complex constants of a formula.
Any recovery in the stated \(L\) would therefore compute the unchanged trace in \(X\), a contradiction even for \(L=J_X\).
Only necessity is used.

By [matrix regularity](Yin_R_A0341_v4.md#regular-graph-filtrations) the kernel projection \(I-T_X^{[-1]}T_X\) has entries in the actual regular closure.
At least one entry is outside the division closure on \(J_X\).
I rechecked the [unrestricted criterion](../../claims/Yin_C_A0131_v1.md#decision-group-algebra-criterion) used for that entry.
Its [original review](Yin_R_A0165_v1.md#group-algebra-criterion) was a self-review, with the relevant equivalence also [independently checked](Yin_R_A0172_v2.md#whole-finding).
[JZ19, Propositions 6.1 and 4.2](../literature/JZ19/Yin_U001.md#epic-rank-linearization) give the tensor equality by epicity and its converse by the dominion property.
Balancing telescopes over generators and inverses.
Clearing the two outer lists including the same \(u\) by the [bounded denominators](../../claims/Yin_C_F0068_v1.md#2-an-affiliated-tensor-criterion) and negating the finite-rank tuple gives exactly \(sP_e b-aP_e t\).
Conversely the two \(L^2\) legs of each finite-rank tensor belong to the affiliated ring and the outer units cancel after balancing.
Thus the witness has the existential quantifiers in [A0003](../../tasks/Yin_T_A0003_v3.md#contract).

### Implications and spectral estimates

In the first alternative, close the listed equalities under normal subgroup operations and extraction of positive roots.
Finite derivations enumerate the relations and the quotient maps to the given realization, so no listed inequality is lost.
The embedding from C413 puts this subgroup in a finitely presented torsion-free group, preserving the nullity and contradicting \(\mathsf A_{\rm fp}\).
The second alternative contradicts both \(\mathsf C\) and \(\mathsf R\).
Conversely \(\mathsf A\) implies individual computability because each integer is computable, and gives a division ring by [LL18, Theorem 2.3(3)](../../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface).
Every nonzero element then has its ordinary inverse as relative inverse, giving equality with the regular closure and proving (1).

For (8) the spectral mass is \(N\) in size \(N\).
After removing the zero atom, the integrand is bounded by one up to \(r_j\) and by \((1-r_j/D)^k\) above it.
Shrinking \(r_j\) preserves the assumed estimate.
Choosing \(k\) by rational comparisons gives total error at most \(2^{1-j}\), sufficient by taking one extra bit.
The exact moment requires only the word problem.
If the asserted weight had integral at most \(C\), monotonicity would give \(C2^j\mu_X((0,t_{C2^j}])\le C\).
One fixed positive integer \(C\) suffices for this particular matrix.
Since \(-\log(2^{-2n})=2n\log 2\ge n\), (9) follows.
Taking \(X=0'\) gives the individual finiteness implication at exactly that degree.

For either continuity assertion, upper semicontinuity at a discontinuity forces a fixed positive downward gap arbitrarily near the point.
Two strict rational thresholds and all finite prefix agreements can therefore be imposed as in (7).
The Gram operation preserves the nullity for rectangular inputs.
One oracle can encode all the marked word problems and approximations of the finitely many coefficients together with \(0'\).
The resulting contradiction uses \(\mathsf R\) for complex inputs and the integral Gram realization under \(\mathsf C\) for rational inputs.
For each fixed matrix the increasing open cover by \(h_j-\nu<\epsilon\) has a finite subcover, so its largest index works everywhere.
This gives uniform convergence with no effective modulus asserted.

### Sources and limits

The source evidence suffices at the scopes used.
I reused the orbit review for Chiodo, arXiv v4, Proposition 3.8 and Theorem 3.9, and DW13 v3, pp. 22–26, for normal forms and tree actions.
I used the cited inspections of LL18 and [JZ19](../literature/JZ19/Yin_U001.md#regular-closure-definitions) at statement and applicability scope.
I did not re-audit their underlying external proofs.
The [determinant examples](Yin_R_A0376_v1.md#rational-determinants) are a comparison only.
Their summable inverses give bounded inverses, hence a positive spectral gap for each Gram matrix even as determinants tend to zero.

I directly checked Löh and Uschold, arXiv:2202.03159v4, [p. 5](../../literature/pdf/LU23--arxiv-v4.pdf#page=5), [p. 10](../../literature/pdf/LU23--arxiv-v4.pdf#page=10) and [pp. 14–18](../../literature/pdf/LU23--arxiv-v4.pdf#page=14).
Their row convention for right multiplication by \(A\) corresponds by taking adjoints to left multiplication by \(A^*\), with the same unnormalized trace in the positive square case.
Proposition 3.10, Lemma 3.11 and Theorems 4.2 and 4.5 concern the diagonal jump, computability of limits and the spectral approximation used here.
Lemma 5.5 supplies an individual rational bound and Theorem 5.7 takes it as input, consistent with Question 5.6 and Remark 5.9.
For natural logarithms the displayed denominator \(\lfloor\log k\rfloor\) on p. 17 requires starting at \(k\ge3\), with the total spectral mass bounding earlier terms.
The direct estimate here avoids this issue and uses only positive matrices.
I also checked the decreasing version of [Dini's theorem in Feld16, p. 1](https://www.math.ubc.ca/~feldman/m321/dini.pdf#page=1).
The marked space is compact metrizable by its countably many binary tests.
The finite subcover argument proves the needed specialization directly.
These attributions do not supply unproved premises.
The review certifies the conditional reductions and obstructions, leaving the universal assertions open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Rank jumps](#rank-jumps) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Rank jumps](#rank-jumps) | [Statement](../../claims/Yin_C_A0447_v1.md#statement) | All quantifiers of (1) and the two alternatives, the fixed matrix in (2), recovery, (8)–(9), the degree restriction and both continuity assertions. |
| [Rank jumps](#rank-jumps) | [Argument](../../claims/Yin_C_A0447_v1.md#argument) | Whole proof, including (3)–(7), uniform word algorithms, both Turing reductions, the general weight test and all limiting steps. |
| [Rank jumps](#rank-jumps) | [Complex trace](../../claims/Yin_C_A0446_v1.md#statement) | Individual computability for projections with arbitrary complex constants and necessity in (1) on an actual overgroup. |
| [Rank jumps](#rank-jumps) | [Half projection](../../claims/Yin_C_A0414_v1.md#decision-reviewed-fixed-word-problem) | Effective closed classes, low selection and the selected case of (4) with word problem bounded by the ordinary jump. |
| [Rank jumps](#rank-jumps) | [Range and lamps](../../claims/Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) | Unrestricted range at one half, array commutators, independent lamp representation, finite block dimensions, stationarity and Schur realization. |
| [Rank jumps](#rank-jumps) | [Orbit](../../claims/Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | Positive roots, Chiodo embedding, normal forms, both lift comparisons, interval embeddings, shift and inverse-letter linearization. |
| [Rank jumps](#rank-jumps) | [Inclusions](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Preservation of trace, support, actual inverses and kernel projections. |
| [Rank jumps](#rank-jumps) | [Regularity](../../claims/Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) | Matrix relative inverses and projections over the actual regular closure. |
| [Rank jumps](#rank-jumps) | [Deletion](../../claims/Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Regular closure and unrestricted existential witnesses, with equality of closures under complex strong Atiyah. |
| [Rank jumps](#rank-jumps) | [Determinants](../../claims/Yin_C_A0434_v1.md#decision-reviewed-rational-determinants) | The contrast with arbitrarily small positive determinants of individually invertible examples. |
| [Rank jumps](#rank-jumps) | [Computability](../../literature/pdf/LU23--arxiv-v4.pdf#page=17) | Lemma 5.5, Theorem 5.7 and Remark 5.9, pp. 17–18, with the trace, jump and spectral conventions on pp. 5, 10 and 14–16. |
| [Rank jumps](#rank-jumps) | [Dini's theorem](../../literature/pdf/Feld16.pdf#page=1) | Decreasing continuous functions with a continuous limit on a compact metric space, for attribution of the last step. |
