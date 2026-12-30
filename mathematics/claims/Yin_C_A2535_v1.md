---
author: Yin
---

# Testing the measured determinant on a Bernoulli shift and on a nonsofic family

On 30 December 2026 UTC for Yin on [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S42](../strategies/Yin_S_A0042.md#route) and [S49](../strategies/Yin_S_A0049.md#route) I wanted a determinant bound at the vertices of a graph of groups that can handle arbitrary measurable cuts.
The Bernoulli shift supplies these cuts and permits a test by forbidden finite word patterns.
This permits selecting the **finitely presented torsion-free** examples of [C590](Yin_C_A0590_v1.md#statement) with the stronger determinant property, even after their two-generator construction.
The selection below adds tests to that construction.

## Statement

### Definition of the measured determinant condition

Use countable discrete groups and standard probability spaces.
We use the measure-theoretic determinant conjecture (MDC) of Lück, Sauer and Wegner, [LSW10, arXiv v2, Definitions 1.5–1.6](../literature/pdf/LSW10--arxiv-v2.pdf#page=2) and [Convention 2.11 and Definition 2.12](../literature/pdf/LSW10--arxiv-v2.pdf#page=6).
For a probability preserving measurable action \(J\curvearrowright(X,\mu)\), use its orbit equivalence relation \(\mathcal R\).
The integral groupoid ring consists of measurable essentially bounded integer functions on pairs in \(\mathcal R\), identified almost everywhere for the measure given by integrating counting measure on the classes.
In almost every class the numbers of nonzero entries in each row and column must be uniformly bounded, with one bound for the function.
Use ordinary kernel composition summing over the class, adjoint by conjugate transposition and the trace obtained by integrating the diagonal.
Thus the kernels act on columns on each class and are bounded by the row and column estimates.
We sum the trace on matrix diagonals.
Use the finite von Neumann algebra of the relation with this trace.

MDC for the action means
\[
            \mathcal P(T)=\int_{(0,\infty)}\log s\,
                           d\mu_{|T|}(s)\ \ge0                       \tag{1}
\]
for every finite rectangular matrix over this ring, with the positive singular values in the indicated trace.
This is the bound one on the determinant with zero omitted.
In switching from right multiplication on rows in LSW10 to left multiplication on columns we take adjoints on the Hilbert space via the conjugate-linear map from a row to the column of its adjoints.
This gives left multiplication by the adjoint matrix.
The two matrices have the same positive singular distribution by polar decomposition.

MDC for a group requires the condition for **every** essentially free probability preserving action in this setting.
Here write \(\mathsf B(J)\) for just the case of the left Bernoulli shift on
\[
          ([0,1]^J,\operatorname{Leb}^{J}),\qquad
                   (g\omega)_h=\omega_{g^{-1}h}.
\]
It is essentially free since two distinct coordinates agree with probability zero.
One may replace \([0,1]\) here by finitely or countably many independent copies with at least one copy, by distributing the binary digits of a uniform variable over these copies, with the inverse interlacing them off null sets.

For an essentially free action write
\[
          \mathcal A(X,J)=\left\{\sum_{g\in F} f_g u_g:
               F\subset J\text{ finite},\quad f_g\in L^\infty(X,\mathbb Z)\right\},
       \quad u_g f u_g^{-1}(x)=f(g^{-1}x).
\]
Here \(f_g u_g\) has entry \(f_g(x)\) from \(g^{-1}x\) to \(x\).
These are the integral crossed product and inclusion of [LSW10, Definition 2.4 and Remark 2.5](../literature/pdf/LSW10--arxiv-v2.pdf#page=4).
We will use the reduction of [Lemma 3.5, pp. 8–9](../literature/pdf/LSW10--arxiv-v2.pdf#page=8) to testing (1) on this ring, verified directly below.
The source identifications here concern the arXiv v2 conventions.

### Conclusions

1. Among groups marked by any prescribed positive number of generators, the class satisfying \(\mathsf B\) is effectively closed, uniformly in that number.
   Its complement is given by a computably enumerable union of finite patterns of word equalities and inequalities.
   The class contains the sofic groups.
   It is closed under subgroups, countable directed unions and the following monomial approximation.
2. Suppose for each finite \(F\subset J\) containing \(1\) and each \(\epsilon>0\) there is a nonempty finite set \(S\) and a countable group \(B\) with \(\mathsf B(B)\).
   Use monomial matrices \(U_g\) over \(B\) on \(S\), \(g\in F\), with one group element per row and column, \(U_1=I\), and
   \[
        \partial(U_g U_h,U_{gh})<\epsilon\quad(g,h,gh\in F),\qquad
        \partial(U_g,I)>1-\epsilon\quad(1\ne g\in F),                 \tag{2}
   \]
   where \(\partial\) is the proportion of columns differing in position or entry as in [C708](Yin_C_A0708_v1.md#column-distance).
   Then \(\mathsf B(J)\) holds.
   There is no additional condition on the entries at fixed positions.
   In particular the property passes to the direct product with any countable sofic group, and from point stabilizers of an action on a nonempty set admitting finite nonempty Følner sets for each finite test.
3. One can choose the whole family \((G_i)_{i\ge0}\) in C590 simultaneously with
   \[
                    \mathsf B(P) \quad (P\in\mathcal L),              \tag{3}
   \]
   where \(\mathcal L\) is formed from those groups by any finite iteration of nonempty finite direct products and regular restricted wreath products \(C\wr P\) with \(C\) finite cyclic or infinite cyclic.
   The conclusions in C590 are retained, including the individual finite presentations, the polynomial word algorithm, the integral ranks on the specified products and the detection criterion for the prescribed infinite-order word.
   In particular for a nonhalting index there is a two-generator finitely presented torsion-free nonsofic group with \(\mathsf B\) and with a nontrivial word killed by every sofic quotient.
   This does not claim (3) for an earlier choice made without the new tests.

Every group satisfying \(\mathsf B\) satisfies \(D\), the nonnegative omitted-zero logarithm on its integral group ring.
Thus both questions in A0006 have a lower bound of zero on these groups, uniformly in all sizes.
The result does not assume or establish MDC for all actions of the selected groups.

## Argument

### Action rings and moments

For an essentially free action discard an invariant null set so that \(g\mapsto g x\) identifies the class of \(x\) with \(J\).
Each \(f u_g\) acts in these coordinates by
\[
                            \xi(s)\longmapsto f(sx)\xi(g^{-1}s).
\]
The trace is the expected diagonal at \(s=1\).
In particular constant coefficients have exactly the regular trace laws.
This gives \(D\) under (1).

We record also the von Neumann algebra conventions.
Write \(M(X,J)\) for the action algebra with these operators and the diagonal multiplication algebra.
The coefficients of a finite sum are recovered by taking the diagonal after right multiplication by \(u_g^{-1}\).
In trace square norm the different label spaces are orthogonal with the \(L^2(X)\) norms of their coefficients.
The resulting Fourier expansion holds for the whole algebra, by density, and restriction to a subgroup gives the trace preserving expectation by deleting the other labels.
Indeed the trace Hilbert space of kernels has exactly this decomposition by the pairs \((x,g^{-1}x)\), and truncations converge there.
In particular the von Neumann algebra is the one of the orbit relation, since the finite sums include the truncations of bounded kernels of bounded row and column size, with the same uniform bounds.
The real structure is entrywise complex conjugation on the kernels.
The diagonal algebra is maximal abelian.
Commutation with a diagonal \(f\) forces the coefficient at \(g\) to vanish wherever \(f(x)\ne f(g^{-1}x)\).
Use a countable separating family on a conull standard Borel set and essential freeness.

For (1) it is enough to use \(\mathcal A(X,J)\).
In fact truncate each kernel of a matrix to finitely many labels.
Besides trace square convergence, the uniform row and column bounds give a common operator norm bound.
Thus the moments of the squared singular values converge by telescoping and trace Cauchy–Schwarz.
With a common integer spectral bound, use the decreasing rational polynomials of [C466 (2)–(3)](Yin_C_A0466_v1.md#a-rational-logarithm-approximation) majorizing the logarithm with value zero at zero.
Nonnegativity of the traces of all those polynomials passes to the limit and is equivalent to (1), including for a singular matrix.
The same reasoning will be used for other uniformly bounded moment limits.
This gives the needed case of LSW10, Lemma 3.5, without any requirement that kernel dimensions be known in advance.

### The enumerable tests

In the Bernoulli action it further suffices to take integer diagonal functions given by finite tables of finitely many bits at finitely many sites, using the binary coordinates of the uniform labels.
Each bounded measurable integer function takes finitely many values.
Approximate the level sets in measure by cylinder sets and disjointify them, keeping the values uniformly bounded.
The approximation holds since the class of sets approximable in measure by this cylinder algebra is closed under complements and countable unions, using finite partial unions first.
With finitely many translations this gives trace square convergence and a uniform norm bound as above.
This is the cylinder approximation used for Bernoulli actions in [LSW10, Section 3.7](../literature/pdf/LSW10--arxiv-v2.pdf#page=15).

Enumerate the tables, the words for the sites and translations, the matrix shapes and the indices of the polynomial tests.
Take the square of the sum of the sup norms of all the terms as a bound for the squared singular spectrum, increased to at least one.
An individual trace is rational and computed from finitely many word tests.
Indeed expand the finite products, keep only the terms with total translation equal to one, and identify coincident translated sites.
Use independent fair bits for the distinct sites and distinct bit positions there.
Each surviving expectation is just a finite average.
A negative trace is a rejection, and in the absence of rejections all matrices satisfy (1) by the two approximations.
One can enumerate all rejecting patterns by branching on every finite list of word tests involved in a calculation.
Inconsistent patterns have no realizations and may be ignored.
This proves effective closedness.

Subgroups inherit \(\mathsf B\) by restriction.
The sites for the restricted Bernoulli shift split into the orbits of left multiplication, each one regular.
There are at most countably many, giving the same base up to the bit identification in the statement.
Restriction preserves all traces of operators for the restricted action.
Conversely a finite test in a directed union uses only elements from one member, so its value is the same as there.
This argument also gives passage from all finitely generated subgroups to the group.

### Sampling the sites in a monomial approximation

A matrix \(U\) in (2) acts on \(S\times B\) as
\[
             (x,b)\longmapsto(\sigma_U x,c_U(x)b),
\]
where \(c_U(x)\) is its entry in position \((\sigma_U x,x)\).
We may take inverses, and require any prescribed finite list of products to agree with their assigned matrices on all but an arbitrarily small proportion of the columns.
Indeed include the intermediate products in \(F\) and use the bi-invariance of \(\partial\).
For a finite list of positions \(a\in J\) the points \(U_a(x,b)\) are pairwise distinct for distinct \(a\), except for an arbitrarily small proportion of \(x\).
Use the inverse product test for \(a'^{-1}a\) and the separation in (2).
All these comparisons are independent of \(b\).

On \(J\) write \(\eta_s=\omega_{s^{-1}}\), so the Bernoulli coefficient at \(s\) with table reading positions \(h\) uses the labels \(\eta_{h^{-1}s}\).
Fix a finite test matrix and one polynomial in its Gram.
Use independent labels on \(S\times B\) with the same bit law.
At \((x,b)\) use the same coefficient table, now reading the labels at
\[
                              U_{h^{-1}}(x,b)
\]
for the corresponding \(h\)'s.
Use \(U_g\) for translation by \(g\).
The result is a matrix over the integral action ring for the Bernoulli shift of \(B\) with \(|S|\) independent labels at each site.
Indeed each table at a given \(x\) only needs fixed positions in \(S\) and fixed left multiples of \(b\), exactly the preceding convention with \(B\) in place of \(J\).
The translations are group matrices over \(B\).
Adjoints use the actual inverses and transposed positions with the coefficient on the corresponding side.
Norm bounds are unchanged as bounds, since translation terms still have unitary shifts and the tables use the same finite values.

For each expanded trace term, include in the test the products locating all read sites and the endpoint, starting at the identity.
On the good columns the endpoint returns to \((x,1)\) precisely when the original path returns to \(1\), and every equality and inequality of read sites agrees with the original one.
Thus the expected contribution to the diagonal is exactly that on \(J\).
On the other columns each contribution is bounded by the fixed product of the sup norms.
Averaging over \(x\) therefore gives convergence of the polynomial traces, with the extra matrix trace divided by \(|S|\).
The approximating traces are nonnegative by \(\mathsf B(B)\).
This proves the assertion for \(J\).
Unlike the construction for free products in [C2524](Yin_C_A2524_v1.md#statement), this step has no need to identify the stabilizer entries as a finite group.

For the trivial group (1) is the integrated finite integer matrix inequality.
Pointwise the product of the positive squared singular values is the absolute value of a nonzero characteristic coefficient of the Gram matrix, with empty product one.
This proves the sofic assertion by (2) with trivial entry groups, agreeing with the case of zero lamp exponents in [C542 (3)](Yin_C_A0542_v1.md#statement).
On a product with a sofic group, use its permutation test and the unchanged other factor in the entries.
For an action with Følner sets take a finite test and a set meeting the desired error bounds for all its translations.
Use one orbit piece on which the sum of the errors is at most the original sum, starting with errors small enough for this sum.
Choose a point in the orbit, write \(B\) for its stabilizer and \(a_x\) for representatives taking that point to each site \(x\) of the finite piece.
At \(x\) such that \(gx\) stays in the piece, take the arrow to \(gx\) labeled by \(a_{gx}^{-1}g a_x\in B\).
Complete the partial permutation arbitrarily, with the identity entry on the extra columns, and take \(U_1=I\).
The intermediate representatives cancel along correct paths, and no nonidentity element can give a correct identity column.
This is (2), as in the construction of [C695](Yin_C_A0695_v1.md#permutation-matrices-with-group-entries).

### Simultaneous choice of the family

In [the selection proof in C590](Yin_C_A0590_v1.md#simultaneous-tests-with-finite-presentations) enlarge the event \(\mathcal E(x)\) by the additional disjunct that some group in the list \(\mathcal L\) for the tentative family \((G(x,i))_i\) fails \(\mathsf B\).
Here the list includes each \(G(x,i)\) itself.
The addition is made before choosing the diagonal program.
The original disjuncts, including any optional sound forbidden list, are retained.

The additional event has a uniform semidecision, since every finite product and cyclic wreath expression on the list has a uniform word algorithm at the tentative inputs by the proof of C590.
Run all the finite rejections above by dovetailing.
For the program with index \(d_*\) in that proof we still have
\[
 e(d_*,i)\text{ halts}\quad\Longleftrightarrow\quad
                     M_i\text{ halts or }\mathcal E(d_*)
\]
with this enlarged event.
If the event held, all these machines would halt.
The positive case of C590 would exclude all the original disjuncts and make every group in the tentative \(\mathcal L\) sofic.
The preceding proof of \(\mathsf B\) on sofic groups then excludes the new disjunct too.
Consequently the event does not hold.
The word algorithm and effective convergence there apply to every fixed program index and the other conclusions use precisely the retained tests and the displayed equivalence.
This proves (3) and the assertions about the selected family.

### Source scope and remaining question

The measured definitions, the finite translation reduction and the use of cylinder functions are attributed to the indicated passages of [LSW10](../audits/literature/LSW10/readme.md#yin).
They were checked on 30 December 2026 UTC for their conventions and the comparison with the local proofs.
I used [C519](Yin_C_A0519_v1.md#source-comparison-and-scope) for the earlier source comparison, the local literature records and the public ACME discovery check in [C2516](Yin_C_A2516_v1.md#argument).
An external search for measured determinants on Bernoulli actions and free products led back to LSW10.
The argument above proves the finite tests and their transfer directly.
Neither this choice of examples nor effective closedness proves that the ordinary sign implies the measured one.

## Current assessment

[Selected decision](#decision-reviewed-bernoulli-tests)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T11:02 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The measured definitions and reductions, finite patterns, monomial transfer with its consequences and simultaneous Bernoulli tests for C590. |
| argument | [Argument](#argument) | The finite translation and cylinder approximations, trace computation on labeled sites and the enlarged semidecision in the selection argument. |
| dependency | [C466](Yin_C_A0466_v1.md#decision-reviewed-finite-tests) | The decreasing rational majorants on the whole bounded interval, including the value at zero. |
| dependency | [C590](Yin_C_A0590_v1.md#decision-reviewed-finite-presentation-separation) | Uniform candidate construction, simultaneous semidecision and positive case, marker, word algorithm and convergence. |
| support | [C708](Yin_C_A0708_v1.md#column-distance) | Definition of the monomial action and bi-invariant column distance. |
| support | [C695](Yin_C_A0695_v1.md#decision-reviewed-amenable-edges) | Completing the partial maps in the action with Følner sets. |
| support | [C542](Yin_C_A0542_v1.md#decision-reviewed-mask-entropy) | Comparison with the finite-site proof in the absence of lamp exponents. |
| support | [C2524](Yin_C_A2524_v1.md#decision-reviewed-fixing-labels) | Comparison of conditions on fixed entries. |
| support | [LSW10](../audits/literature/LSW10/readme.md#yin) | Measured determinant conventions and the finite translation and Bernoulli reductions given directly above. |

### Decision reviewed-bernoulli-tests

| Field | Value |
| --- | --- |
| date | 2026-12-30T11:08 |
| status | proved |
| reason | The finite word tests capture all measurable coefficients on the shift. Their traces pass through monomial models with independent labels on the expanded sites. The extra rejection in the diagonal selection is impossible in its all-halting case. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The measured definitions and reductions, finite patterns, monomial transfer with its consequences and simultaneous Bernoulli tests for C590. |
| argument | [Argument](#argument) | The finite translation and cylinder approximations, trace computation on labeled sites and the enlarged semidecision in the selection argument. |
| dependency | [C466](Yin_C_A0466_v1.md#decision-reviewed-finite-tests) | The decreasing rational majorants on the whole bounded interval, including the value at zero. |
| dependency | [C590](Yin_C_A0590_v1.md#decision-reviewed-finite-presentation-separation) | Uniform candidate construction, simultaneous semidecision and positive case, marker, word algorithm and convergence. |
| support | [C708](Yin_C_A0708_v1.md#column-distance) | Definition of the monomial action and bi-invariant column distance. |
| support | [C695](Yin_C_A0695_v1.md#decision-reviewed-amenable-edges) | Completing the partial maps in the action with Følner sets. |
| support | [C542](Yin_C_A0542_v1.md#decision-reviewed-mask-entropy) | Comparison with the finite-site proof in the absence of lamp exponents. |
| support | [C2524](Yin_C_A2524_v1.md#decision-reviewed-fixing-labels) | Comparison of conditions on fixed entries. |
| support | [LSW10](../audits/literature/LSW10/readme.md#yin) | Measured determinant conventions and the finite translation and Bernoulli reductions given directly above. |
| review | [R2514](../audits/reviews/Yin_R_A2514_v1.md#finding) | Independent review of the entire statement and argument, including LSW10 conventions and the exact scope of the selected family. |
