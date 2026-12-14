---
author: Yin
---

# Independent review of coefficient recovery and modular reduction of subgroup inverses

## Finding

At 2026-12-14T08:42 UTC I independently reviewed for Yin the entire [C582 v1 candidate](../../claims/Yin_C_A0582_v1.md#decision-initial) dated 2026-12-14T08:34 UTC.
The unfiltered Git blob hash was `29681e3d76f8fce0a557c13e219bc2a5bdda698d`.
I worked in a separate agent context and took no part in developing the proof.
I received the locator, hash and scope without development dialogue, author defenses or prior findings on the candidate.
I formed my findings from the candidate, the two relevant Task contracts and the mathematical inputs before consulting the supporting project reviews and a format example.

The proof establishes (1)–(7), both classes of examples, passage to subgroups and finite-index overgroups, the adjoint variant and the obstruction for every positive error power.
I found no unresolved mathematical dependency.
The determinant hypothesis supplies (1) and, for ICC groups, (2).
The prime comparison (3) remains a separate hypothesis in the general modular argument.
This result settles neither unrestricted integrality in A0001 nor the individual or uniform lower bounds in A0006.

### Affiliated operations and coset coordinates

Conjugation stability makes the starting ring closed under adjoints, and the positive definite involution passes to its regular closure.
Matrix regularity followed by an off-diagonal embedding gives relative inverses also for rectangles.
In C417 (8) every summand has rank at most the rank of the difference, including when either matrix is singular.
Coordinate compression bounds each entry rank by matrix rank, and the sum of the entry ranks bounds matrix rank.
Thus the finite matrix operations used in (11) preserve the rank closure.

Right cosets carry copies of the smaller regular representation, preserving supports, inverses and the trace at the identity.
This gives inheritance of \(D(L)\) with the same omitted-zero convention.
For the left cosets of \(L_0\) the matrix entry at \(s,t\) sends the input basis label \(h\) to \(s^{-1}gth\) when \(gt\in sL_0\).
In a projection the trace at each representative equals the trace at the identity by right translation, giving the factor \([L:L_0]\) with the sum trace.
The representation respects spectral calculus and relative inversion, and that fixed factor preserves convergence in rank.
It is injective over any coefficient ring by reading the column at the identity coset.
These parts of C373 and C382 require neither normality nor the division-ring hypotheses of their further conclusions.

### Central coefficients

The support generates a finitely generated abelian group, so the cyclic decomposition in Hun74 gives exactly the factors \(\mathbb Z^d\) and \(F\).
The character projections in the proof have trace \(1/|F|\) and multiplication by \(h\in F\) on the \(\chi\) summand is by \(\chi(h)\).
Fourier inversion has algebraic entries, so transcendence of a coefficient survives in at least one summand.
If the resulting Laurent polynomial were algebraic over \(\mathbb Q(Z)\), clearing denominators and evaluating at tuples of nonzero algebraic numbers off the common zero set would give algebraic values.
The evaluation rows there span the coefficient space since a nonzero Laurent polynomial cannot vanish on that dense set.
An invertible minor would recover algebraic coefficients, a contradiction.
For \(d=0\) this reduces to the single scalar.

In (8) substitution is injective and the exponent box grows only linearly in each of the \(d\) directions, including negative exponents.
The logarithm of the number of boxes is at most \(4C_1 c n^{d+2}+O(n^{d+1})\), whereas the logarithm of the number of inputs is at least \((\log 2)n^{d+2}\).
The difference of two inputs in one box has the required height and nonzero value of norm at most \(\sqrt{2}C_1 n^d e^{-2cn^2}\).
This argument uses the counting idea of C488 without needing irreducibility.

The two kernel projections cost at most \(2\operatorname{rk}(T-q)\) in trace altogether.
The equalities \((T-q)P=P(T-q)=0\) and centrality of \(q\) make \(P\) reducing for \(T\) in the affiliated algebra.
The same fixed projection works for every \(n\).
On its character summand the Laurent polynomial from (8) acts by a multiplier bounded by its coefficient norm.
For \(d>0\), off the null set where all coefficients in the last variable vanish, its zeros in that variable form a finite set.
Induction and integration give a null zero set, and the nonzero constant case is immediate.
The right coset decomposition preserves injectivity there.
Thus (9) counts only strictly positive singular values even if the complementary summand has kernel.

### The graph and the logarithmic estimates

The relative inverse equations in C516 put the graph output on the initial support and prescribe its image on the final support.
Fresh witnesses for successive copies therefore realize every input and force \(x_j=T^j x_0\).
The appended equation determines \(y\) without restricting \(x_0\).
For the projection onto the system kernel, the output compression is dominated by the output block of the graph projection with the same support.
The latter transports positive singular values by \(t\mapsto t/\sqrt{1+t^2}\) after taking square roots.
Appending the selector retains the full kernel of the stacked matrix on restriction to the system kernel.
Subtracting this common zero mass gives (10) even with nonunique witnesses.

Only the fixed graph contributes nonintegral coefficients, so a single number field, denominator and evaluation matrix work throughout.
For a bounded invertible left multiplier \(S\) with \(\|S\|\le C\) and \(C\ge1\), the singular subspace through \(u\) for \(B\) meets the space above \(Cu\) for \(SB\) trivially.
Subtracting equal nullities and integrating gives \(L_-(B)\le L_-(SB)+\operatorname{rk}(B)\log C\).
Adjoints give the right multiplier estimate with the same positive counts.
Applying these bounds from the direct sum of conjugates to \(W_n\) costs \(O(n)\) since the scalar changes are repeated in direct sums and the matrix dimensions grow linearly.
The original embedding contributes one nonnegative summand to the negative logarithmic integral.

After deleting the \(l\) output equations, the squared input norms for all graph copies sum to at most twice the squared total input norm, and the selector has fixed norm.
The deleted rows have norm bounded by a fixed multiple of \(1+(n+1)^{d+1}2^n\).
Above the uniform bound for the remaining rows, the singular subspace injects under the deleted block and hence has trace at most \(l\).
The low part contributes at most \(O(n)\) to \(L_+\), and the high part contributes at most \(l\log^+\|W_n\|=O(n)\).
Zero padding preserves both integrals.
The bound \(D(L)\) now contradicts the quadratic lower bound on a projection of fixed positive trace.

### Field and tensor assertions

Substituting \(y=qx\) in the graph equations leaves precisely the kernel in the displayed nullity formula after (10).
Projection to \(x\) has image the full affiliated kernel of \(T-q\) and kernel the solutions of \(D_zv=0\).
Dimension additivity thus removes all free auxiliary variables.
C469 part 1 applies to both finite matrices in a number field containing the finitely many coefficients involved, even when \(k\) is infinite.
Only those matrices undergo coefficient change.
For \(\sigma\) fixing \(k\), the rank of \(q-\sigma q\) is at most \(2\operatorname{rk}(T-q)\), hence zero by rank approximation.
An algebraic coefficient outside \(k\) can be sent to a different root by separability, fixing a transcendence basis over the algebraic numbers and extending the isomorphism to algebraic closures.
For a transcendental coefficient over \(\mathbb Q\) one can instead translate that member of a transcendence basis by one.
This verifies the fixed field step of C7 for both applications.

For (11), centrality gives \(x_j h c_j=x_j c_j h\), and relative inversion gives the complement of the kernel projection on the input side.
For a group element \(a\), multiplying the inputs by the diagonal copy of \(a\) replaces each test \(h\) by \(ha\).
Thus the meet over finite tests commutes with every such diagonal unitary.
Its entries have constant Fourier coefficients on conjugacy classes, hence support in \(\mathrm{FC}(L)\) by square summability.
The identity test forces every column to vanish by disjoint cosets in the group-element case or by scalar independence in the ICC case.
Normality of the finite trace gives \(\inf_S\operatorname{tr}P_S=0\) without countability.
The rank error in each coefficient is bounded by the trace of \(P_S\), giving membership in \(E_k(L)\).
In a minimal complex dependence the preceding entries are complex-linearly independent, so each scalar coefficient belongs to \(k\) by the central case.
This contradicts independence over \(k\), which proves the algebraic tensor assertion without assuming a division ring as in the comparison with C496.

For the general support \(F\) the finite list to centralize consists of all conjugates of elements of \(F^{-1}F\cap\mathrm{FC}(L)\).
Finiteness of the subgroup index gives the stated equality of the two finite-conjugacy subgroups after intersection with \(L_0\).
If two entry labels agree modulo \(\mathrm{FC}(L_0)\), their quotient \(t^{-1}g^{-1}g't\) belongs both to \(L_0\) and to that list, hence to the centre of \(L_0\).
Grouping in this entry produces coefficients supported on central elements, precisely the case already established after applying (11).
Reading the identity column recovers every coefficient of \(y\), proving (1).

### Prime comparison and composite moduli

Any positive deficiency of \(A\equiv I\pmod p\) grows to at least two in a finite direct sum.
Bordering by one row and one column then costs at most two in rank while their product can be one, contradicting (3).
For a lift \(F\) of a modular inverse the full rank of \(AF\) implies full rank of each square factor, hence actual affiliated inverses.
In the enlarged test the Schur term is \(BF(AF)^{-1}C-D=BA^{-1}C-D=0\).
The contrapositive of (3) therefore gives \(BFC-D\equiv0\pmod p\).

Matrix regularity places all inverse entries in the actual rational regular closure.
The first condition applies once the product has finite support.
For a prime dividing both \(m\) and the least clearing denominator \(d\), reduction of the integral identity for \(dT\) forces divisibility by that prime in every coefficient, permitting the smaller denominator \(d/p\).
In (12) the order \(A^{-1}(I-AF)\) gives \(A^{-1}-F\).
The finite polynomial \((T-BFC)/m\) thus has the same type of expression with integral factors \(B,ZC\).
Applying the denominator conclusion to this polynomial proves the congruence modulo the whole \(m\), including all prime powers.

Subgroup inclusion preserves nonzero modular products and regular ranks.
In the reverse finite-index argument the product of the two enlarged border blocks has at least one nonzero entry modulo \(p\) by injectivity of the representation.
Retaining its row and column leaves a zero corner and the entire pivot, so (3) yields the strict bound \(>nl\) before division by \(l\).

### Both classes of groups

For sofic \(L\), Corollary 1.7 applies to the graph matrices with arbitrary complex coefficients and embeddings the identity and \(\sigma\).
The rational graph is fixed, so the same rank limit and fixed field argument give rationality.
For (3) the finitely many labels generate a sofic subgroup.
The column action \(x\mapsto xg^{-1}\) respects multiplication, and transposing the matrix and inverting each label gives the right action on rows with unchanged scalar coefficients.
Inversion of the regular basis labels gives the corresponding regular rank.
Thus Theorem 1.3 applies to the lifted bordered matrix with normalization by \(N\) only.

There are finitely many word replacements, each affecting \(o(N)\) columns, so their accumulated rank cost stays \(o(N)\) over \(\mathbb F_p\).
Distinct collected labels act distinctly on all but \(o(N)\) points by the same finite-ball condition.
Each good column meets \(s\) rows and each such row meets at most \(s\) columns, giving at least \(N/s^2-o(N)\) independent columns by disjointness.
Schur elimination with identity pivot and restoration of the original pivot at rank cost \(o(N)\) give modular rank at least \(nN+N/s^2-o(N)\).
The integer minor test then gives limiting normalized complex rank at least \(n+1/s^2>n\).

The hypotheses of (4) are exactly those of C567, including its twisted series law for nonsplit extensions.
The two series identifications use the same lifts and coincide on all rational expressions over \(\mathbb Q L\).
Adjoints preserve the actual division closure and relative inversion there is inversion off zero, so it equals the regular closure and has discrete rank distance.
At each quotient degree, clearing a rational denominator gives an injective multiplication map on the finite coefficient support since \(\mathbb C K\) is a domain.
The consistent rational linear system thus has a unique, rational solution.
In characteristic \(p\) the group ring embeds by distinct quotient degrees and the inclusion of \(\mathbb F_p K\) into its fraction field.
The reduced Schur complement \(-BC\) remains nonzero, giving rank \(n+1\).
C567 (4) bounds this by regular rank, and regular rank zero would already force a zero matrix.
The additional action assumptions in C568 and C572 concern the analytic logarithm and enter neither step.

### Multiple subgroups and error powers

Every retained \(A_i\) has at least one right label available.
For each such label \(c\), the representation over \(K_0=c^{-1}H_i c\cap L_j\) respects the integral matrix and its modular inverse.
Inheritance from \(L_j\) and finite-index scaling give actual invertibility before using (13).
Conjugation sends the inverse entry to \(c^{-1}(A_i^{-1})_{uv}c\), so the outside factor is \(bc\).
The identity coset column in C581 (12) gives the coefficients over \(K_0\) for the affiliated inverse and the same column construction works for the modular inverse.

Writing \(bcs=gh\) with \(h\in L_j\) multiplies the coefficient on the left by \(h\).
A block diagonal pivot therefore represents the entire combined coefficient with integral outer factors over \(L_j\), compatibly with modular inversion.
Only after merging equal cosets do the hypotheses of C581 (2) apply.
The right side has finite support and distinct \(L_j\) meet in finite groups, so each combined coefficient has finite support.
Equation (5) now permits reduction of the finite equality, proving (7).
No individual summability or separation within a single \(L_j\) is needed.
Taking adjoints replaces the right labels by \(b^{-1}\), giving the asserted conjugates \(bH_i b^{-1}\).
Normal containment gives one \(L_j\), and intersections of finite commensurability classes give the other stated example.

Finally \(XY_l=(I-Z)\sum_{j=0}^{l-1}Z^j=I-Z^l\) is over the group generated by the support of \(Z^l\), including the trivial group for empty support.
Modulo \(m\) the pivot is the identity and \(Y_l\) reduces to \(Y\).
Under (6) the right inverse \(Y_l A^{-1}\) of \(X\) would also be a left inverse since the two supports of a square affiliated matrix have equal trace.
Taking the outer factors \(Y_l,X\) in (7) would then give the excluded equality \(\bar Y\bar X=I\).
This argument works for each \(l\ge1\) and supplies no quantitative growth bound.

### Sources and limits

I verified the cited statements and their applicability in the retained JZ19 journal edition and Hun74 printing at the passages below.
I accept these external inputs without a new full audit of their proofs.
For JZ19 I also checked the [constant cases](../literature/JZ19/Yin_U001.md#constant-function-defect) and the [distinct-parameter and codomain corrections](../literature/JZ19/Yin_U001.md#lemma-910-2-completion) with the fixed C2 argument.
The latter supplies bounded chain cutoffs and injectivity in the full Hilbert tensor product for the distinct parameters needed there.
I found no outstanding source or attribution issue affecting C582.
I checked the project arguments at their invoked interfaces and compared them with the findings below.
This review makes no novelty claim or Task completion decision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0582_v1.md#decision-initial) | Open decision of 2026-12-14T08:34 UTC and its selected inputs at their actual uses. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0582_v1.md#statement) | All of (1)–(7), both classes, inheritance, adjoints, intersection hypotheses and every positive error power. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0582_v1.md#argument) | Whole proof including (8)–(13), the uniform graph estimates, field recovery, translations, finite index, both characteristic comparisons and grouping. |
| [Finding](#finding) | [C417](../../claims/Yin_C_A0417_v1.md#decision-reviewed-rank-filtrations) | Rank continuity in fixed sizes and relative inversion as in [R359](Yin_R_A0359_v1.md#rank-filtrations). |
| [Finding](#finding) | [C373 v3](../../claims/Yin_C_A0373_v3.md#decision-reviewed-subgroup-division-criterion) | Actual subgroup inclusions and preservation of supports as in [R275](Yin_R_A0275_v1.md#exact-one-sided-criterion-over-the-actual-subgroup-division-ring). |
| [Finding](#finding) | [C382 v2](../../claims/Yin_C_A0382_v2.md#decision-reviewed-tower-boundaries) | Finite-index representation without normality as in [R322](Yin_R_A0322_v1.md#whole-finding). |
| [Finding](#finding) | [C516](../../claims/Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Exact graph, positive counts at the output and scalar restriction as in [R459](Yin_R_A0459_v1.md#finding). |
| [Finding](#finding) | [C469](../../claims/Yin_C_A0469_v1.md#decision-reviewed-kernel-arithmetic) | Part 1 for both nullities under the single-group determinant bound as in [R411](Yin_R_A0411_v1.md#kernel-determinants-and-arithmetic). |
| [Finding](#finding) | [C581](../../claims/Yin_C_A0581_v1.md#decision-reviewed-coset-sums) | Equations (2) and (12) for combined cosets and the affiliated identity column as in [R526](Yin_R_A0526_v1.md#finding). |
| [Finding](#finding) | [C567](../../claims/Yin_C_A0567_v1.md#decision-reviewed-quotient-divisibility) | Series identification and the rank direction in (4) there as in [R512](Yin_R_A0512_v1.md#finding). |
| [Finding](#finding) | [JZ19](../literature/JZ19/Yin_U001.md#rank-and-approximation-definitions) | Journal pp. 469–471, right action, Theorem 1.3 and Corollary 1.7, with Corollary 1.6 for comparison only. |
| [Finding](#finding) | [JZ19 regular closure](../literature/JZ19/Yin_U001.md#regular-closure-definitions) | Journal pp. 476–479, positive definiteness, matrix regularity and Propositions 3.2 and 3.4. |
| [Finding](#finding) | [Hun74](../../literature/pdf/Hun74.pdf#page=102) | II, Theorem 2.1, p. 76 for the finitely generated abelian subgroup. |
| [Finding](#finding) | [Hun74 field extensions](../../literature/pdf/Hun74.pdf#page=286) | V, Theorem 3.8, pp. 260–261 and [VI, Corollary 1.3 and Definition 1.4](../../literature/pdf/Hun74.pdf#page=338), pp. 312–313 for extension through a transcendence basis and splitting fields. |
| [Finding](#finding) | [C7 v10](../../claims/Yin_C_A0007_v10.md#decision-boundary-field) | Fixed field and coefficient comparison as in [R20 v10](Yin_R_A0020_v10.md#whole-finding). |
| [Finding](#finding) | [C488](../../claims/Yin_C_A0488_v1.md#decision-reviewed-one-parameter) | Counting precedent for (8) as in [R430](Yin_R_A0430_v1.md#transcendental-rank-finding). |
| [Finding](#finding) | [C496](../../claims/Yin_C_A0496_v1.md#decision-reviewed-coordinate-fields) | ICC division-ring argument as a comparison only, as in [R438](Yin_R_A0438_v1.md#finding). |
| [Finding](#finding) | [C2](../../claims/Yin_C_A0002_v1.md#decision-reviewed-tensor-completion) | Corrected analytic input to JZ19 Proposition 9.9 as in [R3](Yin_R_A0003_v1.md#whole-argument-finding). |
| [Finding](#finding) | [AP18](../literature/Miy26/Yin_U004.md#miy26-u004) | Theorem 7.2.8 for closed operations in a general tracial von Neumann algebra as checked in [R350](Yin_R_A0350_v1.md#source-completeness-and-limits). |
| [Finding](#finding) | [A0001](../../tasks/Yin_T_A0001_v1.md#contract) | Sum trace and scope of the unrestricted rank question. |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Omitted-zero convention and limits of the determinant hypothesis. |
