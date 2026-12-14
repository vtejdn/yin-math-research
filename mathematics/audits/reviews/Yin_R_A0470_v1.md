---
author: Yin
---

# Independent review of finite comparisons on convex jump quotients

## Finding

At 2026-12-14T00:33 UTC I independently reviewed for Yin the entire [C527 candidate](../../claims/Yin_C_A0527_v1.md#decision-initial) of 2026-12-14T00:31 UTC.
Its unfiltered Git blob was `b559b7babd18c48aadb3b3fa9076fd0f71a1aaea`.
I worked in a separate agent context and took no part in developing the proof.
I received the locator, hash, review assignment and notice that C525 and C526 awaited adoption, without development dialogue, defenses or prior findings on the proof.
I formed my findings from the candidate, the [A0006 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the supporting mathematics before reading the reviews of the inputs.

**Verdict.** All three parts follow, including the comparison for a single orbit, the stated transfers of the bounds and the example with infinitely many conjugate dense jumps.
The map in (1) may depend on the finite test.
The proof gives neither a comparison for every bi-order nor a resolution of the general lower bounds in A0006.

### One test for all the pivots

Use the pivots before normalization as in C523.
In each finite presentation of C521, a product of positive letters dominates every one of its letters by bi-invariance.
Hence restriction of the normalized pivot to a convex subgroup retains precisely the paths using letters there, even when weights cancel.
For each retained \(s^{-1}as\in H\setminus N\) the unique jump of \(a\) is \(sNs^{-1}<sHs^{-1}\).
The stabilizer of the jump is \(J\), since \(N\) is the unique maximal proper convex subgroup of \(H\).
Thus each letter contributes to the test for at most one \(sJ\).
The finite union over all pivots suffices.
Changing \(s\) to \(sj\) conjugates the letters by \(j^{-1}\), which preserves membership in \(N\) and positivity of the tested images by equivariance.
If the test is empty the two restrictions already coincide everywhere under subgroup inclusion.

Positivity on a nonempty test forces \(B\ne0\), and equivariance gives \(N\subseteq K\lhd J\) with \(K\) proper in \(H\).
The subgroup \(H\) is normal in \(J\) by definition and convex there in the old order.
In the new order, positive factors with different first nontrivial layers have product positive in the earlier layer.
At the same layer their positive images multiply to a positive image.
Conjugation preserves all three signs by the quotient order, equivariance and the restricted old order on \(K\).
This proves bi-invariance and convexity of \(K,H\) in \(J\), including \(K=N\) and \(J=H\).
No convexity of \(K\) in the old order is needed.

### The two ordered realizations

For either order, powers of a cyclic lift have disjoint supporting cosets over the generated division ring of the kernel.
C517 therefore identifies both rational division rings of \(H\) over \(\mathbb CH\) with the same actual division closure.
Denote the resulting map from the new to the old realization by \(\iota\).
Since \(\iota\) fixes group-ring elements and respects rational operations, it identifies the two copies of \(D_K,D_N\) and intertwines conjugation by \(J\).
The logarithms are those of the same affiliated operators and are finite by C513.
This reasoning compares rational expressions without identifying their internal series supports.

Put \(\Gamma:=J/H\) and fix the same representatives \(s_\gamma\) on both sides.
The change from C526's left coefficients to C525's right coefficients is
\[
   \sum_{\gamma} a_\gamma s_\gamma
   \longmapsto
   \sum_{\gamma} s_\gamma\big(s_\gamma^{-1}\iota(a_\gamma)s_\gamma\big).
\]
The two outer supports agree in the unchanged order of \(\Gamma\).
For left coefficients the product at a pair \(\gamma,\eta\) uses conjugation by \(s_\gamma\) and the factor \(s_\gamma s_\eta s_{\gamma\eta}^{-1}\in H\).
The map respects both operations and each output coset has finitely many contributing pairs.
It is consequently a ring isomorphism, with inverse given by reversing the coefficient change and applying \(\iota^{-1}\).
It takes the coefficient subring \(D_K*B\) onto its image in the old \(D_H\), invariant under \(J\) and containing \(D_N\) and \(H\).

In the new realization least \(K\)-coset terms multiply and conjugation preserves their order.
Thus \(d\) transported to the old \(D_H^\times\) is an invariant homomorphism, zero on \(D_K^\times\) and on \(H\).
Converting a leading outer coefficient from left to right preserves its \(d\)-value.
The series isomorphism transports the right module class and its weight, preserving exact sequences and taking each matrix presentation to the corresponding presentation on columns.
Fullness over the outer division ring is preserved, and the determinant values agree by the same pivot operations.
C526 (1) therefore supplies the size required for **every** full series matrix in C525, including the finite Schur complement on exceptional orbits.
All three hypotheses of C525 (8) hold with the original \(G/H\) order, proving (5).
This step uses no extension of the new order to \(G\).

### Recovering the original restrictions

The old expression for \(x_{i,s}\) is rational over \(\mathbb CH\), so its inverse image under \(\iota\) is given by the very same finite matrix expression.
Every retained letter outside \(N\) has strictly positive \(B\)-degree, and the retained letters in \(N\) remain positive in the old order on \(K\).
The degree-zero matrix \(P_0\) thus has identity constant over the ordered group \(N\) and is invertible over \(D_N\).
Factoring \(P_0\) from the matrix leaves identity plus terms of strictly positive degree.
If any occur, their finite set of degrees has a positive minimum, so the geometric inverse has only finitely many powers contributing below each fixed bound even for dense \(B\).
Its constant is identity.
The scalar \(uP_0^{-1}w\) has coefficient \(uw\ne0\) at the group identity.
It is therefore the whole first \(K\)-coset term, and its image under \(\iota\) equals \(s^{-1}b_i[sNs^{-1}]s\) in the original order.
Subgroup inclusion and conjugation preserve the regular trace, giving exactly the summand in (2).
For finitely generated \(\Lambda\) the identity test works with the original action.

Only the jumps of the finitely many pivot letters can contribute, and C525 (2) telescopes from \(\log|c(b_i)|\) to \(\ell_G(b_i)\) for each pivot.
Permutations, shears and group multipliers have zero logarithmic cost, so summing (2) gives (3).
A strict failure forces at least one negative orbit, necessarily with infinitely generated quotient and a failed finite test.
The argument makes no assertion of negativity from a failed test alone.

### Limits, kernels and integral matrices

For a fixed complex word matrix C521 gives local constancy of fullness and of \(c(A)\) on the full locus.
The regular logarithm is the infimum of continuous regularized logarithms, so its value at a full limit dominates the upper limit of the approximating values.
For a finite chain, intersect with the finitely generated support subgroup and delete repeated subgroups.
Each proper step is still the kernel of a nonzero nondecreasing restricted character.
The bottom subgroup inherits (3) by subgroup trace preservation and inclusion of the ordered division rings, whether or not its own jumps satisfy (1).
Inducting on the remaining length, the full kernel matrices of C518 satisfy
\[
 \ell_G(A)\ \ge\ \lim_m\frac{\ell_N(A_m)}{q_m}
 \ \ge\ \lim_m\frac{\log|c(A_m)|}{q_m}
 \ =\ \log|c(A)|,
\]
where \(N\) here denotes the current kernel and both limits use the same positive \(q_m\).

For each full \(r\)-square submatrix \(A\), the spectral mass of \(|A|\) on \([x,\infty)\) for \(x>0\) is bounded by that of \(|T|\).
Indeed its spectral subspace, embedded in the selected input coordinates, meets the \([0,x)\) subspace of \(|T|\) trivially since the full output norm dominates that of the selected rows.
Subtracting from the common rank \(r\) bounds the small positive mass of \(|T|\) by that of \(|A|\).
Integration against \(dx/x\) up to a common norm bound gives \(\mathcal P_G(T)\ge\ell_G(A)\).
C517 (2) uses the modular ranks of the entire \(T\) and gives the finite prime sum in (4).
Rank zero contributes zero.
At finite index \(m\), the coset matrix over the subgroup remains integral and right translations identify the diagonal traces in all \(m\) coset coordinates.
Its omitted-zero logarithm is \(m\) times the original one, transferring the bound of one for the determinant without an order on the extension.

### Specializations and examples

Clearing denominators in the coordinates of the finite spanning list gives the claimed free ambient \(R_1\)-module, since the chosen \(v_j\) are independent over its fraction field.
For \(k_l>2\) the larger quadratic root lies between \(k_l-1\) and \(k_l\).
Taking its positive \(l\)-th root gives a root of a monic integral polynomial with constant one, and both endpoint roots tend to \(t_i\).
Algebraic independence over the algebraic numbers makes simultaneous evaluation of the Laurent variables at these units well defined.
The real basis factors \(v_j/D\) stay fixed, so only finitely many Laurent polynomial evaluations need be close to their original values to preserve positivity on the test.
In particular there is no division by a specialized value of \(D\).
The specialized generators and their inverses satisfy monic relations, giving a finite additive spanning set by reducing powers.
The image \(B\) is a subgroup of a finitely generated abelian group and hence finitely generated, as follows also by lifting to a finite free abelian group and projecting successively onto its coordinates.
Multiplication by any acting unit specializes to multiplication by its positive image, with the inverse unit preserving \(B\) as well.
The maps compose by multiplicativity, giving the required \(J\)-action on the image.

In the example, conjugating the single coordinate generator by \(u^jv^n\) gives \(t^n\) at index \(j\) for all integers \(j,n\).
These elements generate the direct sum.
Both actions preserve the sign at the largest occupied index.
The powers of a positive element there bound every element supported up to that index, and a convex subgroup missing it can contain only smaller indices.
This gives all jumps inside \(V\), with no last one below \(V\).
The shift permutes them transitively, and the stabilizer \(V\rtimes\langle v\rangle\) acts by powers of \(t\).
Transcendence gives infinite additive rank and the positive elements \(t^{-n}\) tending to zero give density.
Above \(V\) the lexicographic quotient has just the two cyclic layers.
For the failure example, the image of \(\mathbb Z[1/2]\) in a finitely generated real subgroup \(B\) lies in every \(2^nB\), whose intersection is zero by integral coordinates in a free abelian basis.

### Source coverage and adoption

I found no missing substantive source input.
I checked the arguments and recorded source inspections at the scopes below, without repeating the original foundational proofs or assessing priority.
The unfiltered C525 and C526 blobs were `859481c59e04fc6adc34f97e3ccff7c30a0244fe` and `44abea9650c59fc421ea71fdf2f147732f1a3b97`, matching R468 and R469.
C518, C521 and C523 likewise matched R461, R464 and R466 directly.
These five Claims selected their open initial decisions at inspection.
For C509, C513 and C517 I matched R452, R456 and R460 by undoing only subsequent assessment changes in memory.
I used those findings at their unchanged scopes.
The respective Claims retain the adoption decisions.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0527_v1.md#decision-initial) | Fixed proposal of 2026-12-14T00:31 UTC and declared inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0527_v1.md#statement) | All three parts, the quantifiers in (1), the failure condition, transfer scope and examples. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0527_v1.md#argument) | Whole argument including both ordered realizations, (5), recovery of (2), limits, kernel induction, specialization and the infinite orbit. |
| [Finding](#finding) | [C525](../../claims/Yin_C_A0525_v1.md#the-orbit-argument-and-its-general-hypotheses) | All three hypotheses and (8) for the original order with the transported ring, homomorphism and module weight. |
| [Finding](#finding) | [C525 restrictions](../../claims/Yin_C_A0525_v1.md#finitely-many-jumps) | Normalizer, normalized restrictions, finite support and telescoping. |
| [Finding](#finding) | [C525 transfers](../../claims/Yin_C_A0525_v1.md#choosing-the-cyclic-comparison) | Submatrix, modular and finite-index consequences. |
| [Finding](#finding) | [C526](../../claims/Yin_C_A0526_v1.md#statement) | Parts 1 and 2 for the newly ordered normalizer, including every full square matrix over the outer series ring. |
| [Finding](#finding) | [C521](../../claims/Yin_C_A0521_v1.md#statement) | Part 1 for the common finite test and parts 2 and 4 for ordered limits on the full locus. |
| [Finding](#finding) | [C517](../../claims/Yin_C_A0517_v1.md#from-ordered-series-to-the-analytic-rank) | Identification over the group ring in each order, subgroup compatibility and regular rank. |
| [Finding](#finding) | [C517 reduction](../../claims/Yin_C_A0517_v1.md#reduction-of-coefficients) | Divisibility in (2) for every full minor of equal rank. |
| [Finding](#finding) | [C523](../../claims/Yin_C_A0523_v1.md#coset-coefficients) | Conjugations, section factors, finite coefficient sums and constant inversion. |
| [Finding](#finding) | [C518](../../claims/Yin_C_A0518_v1.md#statement) | Parts 1 and 2 on each nontrivial restricted character, with summed traces. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) | Finiteness, multiplicativity, subgroup inclusion and elimination. |
| [Finding](#finding) | [C509](../../claims/Yin_C_A0509_v1.md#stabilization-and-iteration) | Equal-rank spectral subspace comparison. |
| [Finding](#finding) | [R468](Yin_R_A0468_v1.md#finding) | General orbit implication, normalized restrictions and transfers in C525. |
| [Finding](#finding) | [R469](Yin_R_A0469_v1.md#finding) | C526 on invariant weights, arbitrary cuts, the Serre class and all full presentations. |
| [Finding](#finding) | [R464](Yin_R_A0464_v1.md#finding) | C521 on positive presentations and ordered limits. |
| [Finding](#finding) | [R460](Yin_R_A0460_v1.md#finding) | C517 on the two realizations, rank, determinant and reduction. |
| [Finding](#finding) | [R466](Yin_R_A0466_v1.md#finding) | C523 on ordered coset expansions and inversion. |
| [Finding](#finding) | [R461](Yin_R_A0461_v1.md#finding) | C518 on full kernel restrictions and compatible limits. |
| [Finding](#finding) | [R456](Yin_R_A0456_v1.md#finding) | C513 on complex division closures and logarithms. |
| [Finding](#finding) | [R452](Yin_R_A0452_v1.md#finding) | C509 on full submatrices of equal rank. |
| [Finding](#finding) | [Ordered series](../literature/DR97/Yin_U005.md#malcev-neumann-foundation-and-optional-free-field-identification) | Cohn, Theorem 4.1 on well-ordered supports and finite convolution for bi-orders. |
| [Finding](#finding) | [Hughes freeness](../literature/JZLA20/Yin_U001.md#hughes-free) | Independence of powers of a cyclic lift over the kernel division ring. |
| [Finding](#finding) | [Uniqueness](../literature/JZLA20/Yin_U001.md#key-induction) | Theorem 5.2 identifying the generated division rings over the group algebra. |
| [Finding](#finding) | [Actual closure](../literature/JZLA20/Yin_U001.md#atiyah-proof) | Corollary 6.3 on locally indicable groups over complex subfields. |
| [Finding](#finding) | [Logarithms](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Ring, inverse and product statements with the summed matrix trace. |
| [Finding](#finding) | [A0006](../../tasks/Yin_T_A0006_v2.md#contract) | Omitted-zero convention, normalization and scope of this partial result. |
