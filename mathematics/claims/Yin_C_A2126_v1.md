---
author: Yin
---

# Uniform rank, projection and logarithm estimates for arbitrary markings in the matching law

Choose the entries of a marking after sampling.
They may have arbitrary lengths and generate the entire group.
At fixed sizes and support counts, every regular rank lies just **below or at an integer**, uniformly over the marking and all complex coefficients.
If the rank is an integer, the kernel projection belongs to the actual division closure.
If the rank is not an integer, a matrix realizing its negative modulo the integers on the same group must have growing complexity.
There is also a lower bound at every logarithmic cutoff with a coefficient tending to zero.

I obtained the proof for Yin on 27 December 2026 UTC for [A0001](../tasks/Yin_T_A0001_v1.md#contract), [A0003 v3](../tasks/Yin_T_A0003_v3.md#contract) and [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S99](../strategies/Yin_S_A0099.md#next-discriminating-step-and-decision-conditions), [S13](../strategies/Yin_S_A0013.md#next-discriminating-step-and-decision-conditions) and [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions).
The starting point is [C2125](Yin_C_A2125_v1.md#statement).
A parallel investigation also observed the comparison with the free rank for fixed coefficients using a lift of the limiting marking.
The uniformity here comes from the passage to **moving** coefficients in [C972](Yin_C_A0972_v1.md#a-pointwise-criterion).
The distinction between convergence and equality at the individual sites remains essential.

## Statement

Use the original matching law, notation and events \(\mathcal E_n\) of [C2125](Yin_C_A2125_v1.md#statement), of probability tending to one.
Write \(\pi:F\to G\) for the quotient map at size \(n\).
Use the group trace \(\mathrm t\) summed on matrix diagonals, left convolution, regular rank given by the trace of the range projection and
\[
           r_t(A)=\mathrm t\big((I+t A^*A)^{-1}\big),\qquad t>0 .
\]
An expression of fixed form is made from the marked letters, complex scalars, fixed size blocks, arithmetic, adjoints and relative inverses in the affiliated algebra.
The latter invert between the two supports and vanish on the orthogonal complement of the range.
Allow the scalar slots to take **all** complex values independently, including values chosen after sampling.
A rational expression here uses only ordinary two-sided inverses of square matrices and requires them to exist in the affiliated algebra.
Write \(D_G\) for the division closure of \(\mathbb CG\) there.

### A common lift and a finite test

Fix a marking size \(d\) and a finite list of forms of expressions.
Uniformly on \(\mathcal E_n\), given any \(g\in G^d\), one can take a **single** lift \(u\in F^d\), \(\pi(u)=g\) entry by entry, so that
\[
 \begin{split}
 \big|\operatorname{rk}_G A(g)-\operatorname{rk}_F A(u)\big|&\le\epsilon_n,\\
 \sup_{t>0}\big|r_t(A(g))-r_t(A(u))\big|&\le\epsilon_n ,
                                                        \tag{1}
 \end{split}
\]
where \(\epsilon_n\to0\) is independent of the marking, the form in the list and the coefficients, which are the same in both evaluations.
Use relative inverses in these comparisons, including in an ordinary inverse slot if necessary.
For any fixed finite list of systems
\[
                 \{v:\exists w,\ Bv+Cw=0\}                         \tag{2}
\]
on affiliated columns with polynomial matrices in the letters and adjoints, and any fixed finite list of words in the entries of their orthogonal projections and adjoints, the differences of scalar traces of these words are at most \(\epsilon_n\) as well.
All these tests, and exact matching of the truth of any fixed finite list of group word identities, can be imposed on the same lift.
One can even take a slowly increasing number of tests in an enumeration of all the forms, systems, words, identities and marking sizes, with a single error tending to zero.

For a **fixed** list there is also a fixed \(R\) so that, for all sufficiently large \(n\), any tuple in any free group agreeing with \(g\) on which words of length at most \(R\) are the identity gives exactly the same ranks as \(u\) on the list, for all coefficients.
Such a tuple exists by including those identities in the comparison.
Only the rank assertion is made for this fixed radius.
There is no assertion of an effective radius or rate.

### One-sided ranks and actual rationality

For every rational expression \(A\) in the list defined at \(g\), including every word matrix, the evaluation at **any** lift through \(\pi\) is defined, and for the common lift in (1)
\[
       0\le \operatorname{rk}_F A(u)-\operatorname{rk}_G A(g)
                        \le\epsilon_n,\qquad
                   \operatorname{rk}_F A(u)\in\mathbb Z.             \tag{3}
\]
At error less than one this free rank is exactly the ceiling of the sampled rank.
If the latter is an integer, both support projections, the kernel projection and the relative inverse of \(A(g)\) have entries in \(D_G\).

In particular for **all** group-ring matrices of bounded size and bounded number of labels the conclusions are simultaneous.
A noninteger rank cannot have an opposite modulo the integers realized on \(G\) by any matrix of bounded size and bounded number of labels, even using completely different labels.
Equivalently for two prescribed bounds the exclusion holds throughout \(\mathcal E_n\) for all sufficiently large \(n\).
One can let both bounds grow sufficiently slowly.
Likewise if the relative inverse of a noninteger-rank matrix of bounded size and support has a rational expression, the size of its description must tend to infinity, counting arbitrary group elements as single letters.

### Truncated logarithms

For integral word matrices \(A\) of fixed shape, fixed word list and bounded absolute coefficient sum, let
\[
 \Phi_H(A,s)=\tfrac12\mathrm t\log(I+e^{2s}A^*A)
                     -s\operatorname{rk}_H A ,\qquad s\ge0 ,        \tag{4}
\]
where \(H\) is the evaluating group.
This decreases to the omitted-zero logarithm \(\mathcal P_H(A)\), possibly \(-\infty\).
On the same lift, enlarging \(\epsilon_n\) if necessary while retaining \(\epsilon_n\to0\),
\[
 \begin{split}
   |\Phi_G(A(g),s)-\Phi_F(A(u),s)|&\le\epsilon_n(1+s),\\
                         \Phi_G(A(g),s)&\ge-\epsilon_n(1+s)
                                   \qquad\text{for every } s\ge0.   \tag{5}
 \end{split}
\]
Thus the lower bound is \(-o(1)\) through any range \(0\le s\le S_n\) with \(\epsilon_n S_n\to0\).
The statement includes all integral matrices at fixed size and absolute coefficient sum on the sampled group, by naming their support.
It does not bound the remaining integral to infinite depth.

### Limits

Every finitely generated subgroup of an algebraic ultraproduct as in C2125 satisfies the integer rank assertion over \(\mathbb C\), complete deletion and the nonnegative sign for integral matrices of all sizes.
The rank and sign assertions and the division ring property also hold in the whole algebraic ultraproduct.
No finite generating list for this last group is required or assumed.

## Argument

### Passing to an ordinary marked limit

Take any sequence of samples as in C2125 and any \(d\)-tuples \(g_i\).
Pass to a subsequence on which each word is eventually always trivial or eventually always nontrivial, by diagonal selection over the countable word set.
The words eventually trivial form a normal subgroup of \(F_d\).
Write \(J\) for the quotient and \(v\) for its marking.

By [C2125, part 1](Yin_C_A2125_v1.md#statement), finitely many of the relations of \(J\) imply all of them on every \(G_i\).
These finitely many hold simultaneously at \(g_i\) for all sufficiently late \(i\).
Thus the assignments \(v\mapsto g_i\) are homomorphisms from the **fixed** group \(J\) then.
By part 2 they lift to homomorphisms \(J\to F\).
Write \(u_i\) for the images of \(v\).
The markings \(u_i\) converge to \(v\), since every relation in \(J\) holds in every such lift and a nonrelation at \(g_i\) stays a nonrelation at \(u_i\).

We use subgroup inclusions throughout.
Left convolution on a larger group restricts on each right coset to a copy of the subgroup operator and the trace uses the coset containing the identity.
This preserves the singular measures, ranks, actual invertibility and relative inverses, and therefore evaluations of the expressions here.
Only finitely generated free groups occur as the subgroups generated by the \(u_i\), and their integral matrices have nonnegative omitted-zero logarithm as in [C2111](Yin_C_A2111_v1.md#the-three-matrix-questions).

For each fixed complex word matrix \(P\) we have
\[
                 \operatorname{rk}_F P(u_i)\longrightarrow
                 \operatorname{rk}_J P(v)                            \tag{6}
\]
by [C476, part 3](Yin_C_A0476_v1.md#statement) with constant zero.
That result also gives the determinant sign at \(J\), using zero padding for rectangular matrices.
Free ranks are integers by [C833](Yin_C_A0833_v1.md#free-ranks-and-substitutions), so (6) is eventual equality for each fixed \(P\).
The same conclusions on \(J\) apply more generally to any finitely generated subgroup of an algebraic ultraproduct in the statement.
Indeed by C2125, part 4 we can choose homomorphisms to \(F\) injective on increasing finite balls, giving the same convergence of free markings.
Integer ranks give the division ring property by the [division-ring criterion](../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface), hence complete deletion by [C131](Yin_C_A0131_v1.md#which-rationality-is-detected).
On the whole ultraproduct use subgroup inclusion, since each matrix and each finite construction in the division closure already uses a finitely generated subgroup.
The division closure is the union over these subgroups by preservation of actual invertibility.

### The algebraic upper bound and equality

Take any tuple \(u\) projecting to \(g\).
For a rational expression defined at \(g\), its evaluation at \(u\) is defined and
\[
                        \operatorname{rk}_G A(g)
                                  \le\operatorname{rk}_F A(u).      \tag{7}
\]
Here is the argument, including the direction concerning invertibility.
Spell the entries of \(u\) as Laurent words in the positive basis of \(F\), and use the same words on their images in \(G\).
Push adjoints to the letters and coefficients, reversing products and passing through ordinary inverses.
For a rational expression already defined in both evaluations, use the [polynomial realization in C833](Yin_C_A0833_v1.md#free-ranks-and-substitutions)
\[
                     A=B-C D^{-1}E,\qquad
                   M=\begin{pmatrix} B&C\\ E&D\end{pmatrix}.        \tag{8}
\]
All blocks are polynomials in the **positive** basis before evaluation, with \(D\) of size \(l\) invertible in both evaluations.
Inverses of basis letters have invertible pivots in both groups.
Block elimination gives \(\operatorname{rk}A=\operatorname{rk}M-l\) at each evaluation.
The free rank of \(M\) equals its inner rank over the free polynomial algebra, so a polynomial factorization with that intermediate dimension gives the upper bound after substitution.
This proves (7) for every such common expression.
At each new inverse, its argument is already defined in both places by induction.
The full rank at \(g\) implies full rank at \(u\) by this bound, hence invertibility there in the affiliated algebra.
This proves definedness and (7).

Suppose now equality holds in (7).
Let \(M=UV\) be the polynomial factorization just used, of intermediate dimension \(l+\operatorname{rk}_F A(u)\).
At the sampled group, \(U\) has full column rank and \(V\) has full row rank, because their product has this rank.
Thus the kernel of \(M\) is the kernel of \(V\), with orthogonal projection
\[
                            I-V^*(VV^*)^{-1}V
\]
over \(D_G\), using the identity if the intermediate dimension is zero.
The Gram inverse is rational by [C1985](Yin_C_A1985_v1.md#linear-operations-and-rank-arithmetic).
Rational invertible row and column operations reduce \(M\) to \(A\oplus D\) in (8).
C1985 shows that such operations preserve rationality of the kernel projection, by projecting onto the invertible image of the kernel.
Removing the invertible block \(D\) gives the kernel projection of \(A\), hence the relative inverse and both support projections, all over \(D_G\).
No assumption of integer ranks for other matrices over the sampled group enters this step.

### Uniform comparison

Return to the sequence of markings.
At \(g_i\) the Gram moments of any fixed word matrix converge to those at \(v\), since each uses only finitely many word identities.
Its norms stay bounded by a fixed coefficient sum.
Thus the spectral measures of the Gram matrices converge weakly on a common compact interval, by polynomial approximation.
Testing by continuous functions increasing to the positive-spectrum indicator gives
\[
      \operatorname{rk}_J P(v)
       \le\liminf_i\operatorname{rk}_{G_i}P(g_i)
       \le\limsup_i\operatorname{rk}_{G_i}P(g_i)
       \le\operatorname{rk}_J P(v),                                 \tag{9}
\]
where the last inequality uses (7) and (6).

Apply [C972](Yin_C_A0972_v1.md#a-pointwise-criterion) to the tuples consisting of the letters and their adjoints, once at \(g_i\) and once at \(u_i\), with **the same target** \(v\) and its adjoints.
They are tuples of unitaries, have the required joint star moment convergence and satisfy convergence of every fixed affine rank by (6) and (9).
We obtain uniform comparison of affine slopes with the target for each size.
The triangle inequality and [C958](Yin_C_A0958_v1.md#a-uniform-test) now give (1) and the projection comparisons (2) along this subsequence with errors tending to zero.
For the supremum over \(t\), add a scalar slot multiplying the output by \(\sqrt t\).
All fixed forms have been treated, even when the coefficients vary without bound.

If one positive tolerance for a finite collection of these tests and word identities failed at unbounded sizes, choose such samples and violating tuples at increasing sizes, with **no** lift passing all the tests.
The subsequence argument gives passing lifts eventually, a contradiction.
Applying this for tolerance \(1/j\) and the first \(j\) tests for each of the first \(j\) marking sizes, then taking increasing thresholds, proves (1) with a single error tending to zero as asserted.
There are only countably many forms since all complex constants can be treated as slots.
For each fixed word the identity test requires agreement both on triviality and on nontriviality.

To obtain the fixed radius \(R\), first compare two arbitrary free markings of size \(d\).
If no such radius ensured equal ranks for a fixed finite list on free markings, take pairs agreeing on increasing balls but giving different ranks at some choices of coefficients.
Passing to a subsequence gives a common marked limit.
Apply (6), C972 and C958 to both free sequences as above.
The rank differences tend uniformly to zero, and these ranks are integers, including for relative inverses since the free division closure is a division ring.
This is a contradiction.
Use the resulting radius in the finite identity list in (1), which proves the assertion for \(g\).
In particular, the definition of the common lift can always include this radius when discussing a given list.

### Consequences at individual sites

Equations (7) and (1) prove (3).
At error less than one an integer rank at \(g\) forces equality in (7), giving all the rationality assertions.
Name the group labels of any bounded list of matrices as letters of one marking.
For two ranks whose sum is an integer, the two differences in (3) are nonnegative and have integer sum.
At error less than \(1/2\) both differences must vanish.
This proves the exclusion for an opposite, and the same diagonal choice allows slowly growing bounds.
If a bounded rational description of the relative inverse were available, the kernel projection \(I-A^\dagger A\) would have a bounded rational description too, using the union of the label lists.
Its rank is the column count minus the given rank.
Applying the same argument to the two rational expressions proves the last assertion concerning complexity.
Here a bound on description includes bounds on all block sizes, slot counts and numbers of operations, so there are only finitely many forms at a given bound.

For (4), each positive singular value \(x\) contributes \(\tfrac12\log(x^2+e^{-2s})\) and a zero contributes nothing.
Monotone convergence after subtracting from the integrable initial value gives the stated limit.
At \(s=0\) the two values in (5) differ by \(o(1)\) uniformly, by polynomial approximation to \(\log(1+y)\) on the common bounded Gram interval.
Indeed all Gram moments of any fixed orders agree exactly on taking sufficiently many word identities in (1), and the approximation error uses just the fixed shape and the coefficient bound.
If \(A\) has \(b\) columns, differentiation gives
\[
              \frac{d}{ds}\Phi_H(A,s)
                 = b-r_{e^{2s}}(A)-\operatorname{rk}_H A.
\]
Differentiation on any finite interval follows from the uniform bound on the derivative of each integrand.
By (1) the derivative difference is bounded by twice the error there, independently of \(s\).
Integrating and enlarging the common error proves the first inequality in (5).
For the second use \(\Phi_F(A(u),s)\ge\mathcal P_F(A(u))\ge0\), since the lifted matrix is integral.
A bound on the absolute coefficient sum bounds the number of labels for an integral matrix, so this applies without any initial word length restriction.

These comparisons allow strictly positive losses in (3) tending to zero.
Also (5) allows arbitrarily negative logarithms beyond the controlled scales.
Thus neither result settles the respective universal questions, even on each individual sampled group.

## Current assessment

[Selected decision](#decision-scope-on-the-whole-sample)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T19:56 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform comparisons (1)–(5), fixed radius, ceilings, actual rationality and complexity, limits and ultraproduct assertions. |
| argument | [Argument](#argument) | The marked subsequence, free integer ranks, (6)–(9), all projection and rational operations, the diagonal argument, opposites and the logarithmic estimates. |
| dependency | [C2125](Yin_C_A2125_v1.md#decision-reviewed-unrestricted-lifts) | Original events, finite subsystems across the family, eventual lifting from a fixed source, and fully residually free subgroups in algebraic ultraproducts. |
| dependency | [C2111](Yin_C_A2111_v1.md#decision-reviewed-adaptive-subgroups) | Free determinant sign, with the finite permutation argument, and preservation of singular measures on right cosets. |
| dependency | [C476](Yin_C_A0476_v1.md#decision-reviewed-complex-ranks) | Part 3 at constant zero, for fixed complex word matrices in convergent free markings. |
| dependency | [C833](Yin_C_A0833_v1.md#decision-reviewed-free-pair) | Free ranks, polynomial factorization and Schur realizations over the positive basis including ordinary inverses. |
| dependency | [C1985](Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Rational Gram inverses, invariance of rational kernel projections under invertible rational operations, and relative inverses. |
| dependency | [C972](Yin_C_A0972_v1.md#decision-reviewed-pointwise-uniformity) | The pointwise criterion including the summed trace convention and the bounded input case. |
| dependency | [C958](Yin_C_A0958_v1.md#decision-reviewed-uniform-slopes) | Projected solution spaces, trace words, relative inverse templates and ranks under uniform comparison of the affine slopes. |
| dependency | [C131](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Complete deletion from the division ring property for the finitely generated limit subgroups. |
| dependency | [L1](../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) | Division ring property from integer ranks over the complex group algebra. |

### Decision reviewed-uniform-markings

| Field | Value |
| --- | --- |
| date | 2026-12-27T20:02 |
| status | proved |
| reason | I accept the simultaneous estimates and the actual kernel and inverse conclusions at equality. All group labels and complex coefficients in a bounded list can vary. The comparison permits positive rank losses tending to zero and gives no integrable bound at infinite depth. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform comparisons (1)–(5), fixed radius, ceilings, actual rationality and complexity, limits and ultraproduct assertions. |
| argument | [Argument](#argument) | The marked subsequence, free integer ranks, (6)–(9), all projection and rational operations, the diagonal argument, opposites and the logarithmic estimates. |
| dependency | [C2125](Yin_C_A2125_v1.md#decision-reviewed-unrestricted-lifts) | Original events, finite subsystems across the family, eventual lifting from a fixed source, and fully residually free subgroups in algebraic ultraproducts. |
| dependency | [C2111](Yin_C_A2111_v1.md#decision-reviewed-adaptive-subgroups) | Free determinant sign, with the finite permutation argument, and preservation of singular measures on right cosets. |
| dependency | [C476](Yin_C_A0476_v1.md#decision-reviewed-complex-ranks) | Part 3 at constant zero, for fixed complex word matrices in convergent free markings. |
| dependency | [C833](Yin_C_A0833_v1.md#decision-reviewed-free-pair) | Free ranks, polynomial factorization and Schur realizations over the positive basis including ordinary inverses. |
| dependency | [C1985](Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Rational Gram inverses, invariance of rational kernel projections under invertible rational operations, and relative inverses. |
| dependency | [C972](Yin_C_A0972_v1.md#decision-reviewed-pointwise-uniformity) | The pointwise criterion including the summed trace convention and the bounded input case. |
| dependency | [C958](Yin_C_A0958_v1.md#decision-reviewed-uniform-slopes) | Projected solution spaces, trace words, relative inverse templates and ranks under uniform comparison of the affine slopes. |
| dependency | [C131](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Complete deletion from the division ring property for the finitely generated limit subgroups. |
| dependency | [L1](../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) | Division ring property from integer ranks over the complex group algebra. |
| review | [R2095](../audits/reviews/Yin_R_A2095_v1.md#finding) | Independent review of every assertion and the marked, free and algebraic inputs, including the distinction between the two limit settings and the individual samples. |

### Decision scope-on-the-whole-sample

| Field | Value |
| --- | --- |
| date | 2026-12-27T21:04 |
| status | proved |
| reason | The estimates and their proofs remain valid. The closing discussion and the earlier assessment concern only what the inequalities alone permit. I withdraw the suggestion that a small positive rank loss may remain in this model at the stated fixed bounds. C2137 excludes it by C1165 and proves exact agreement even for the relative inverse tests. The logarithmic tail remains uncontrolled by this argument. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform comparisons (1)–(5), fixed radius, ceilings, actual rationality and complexity, limits and ultraproduct assertions. |
| argument | [Argument](#argument) | The marked subsequence, free integer ranks, (6)–(9), all projection and rational operations, the diagonal argument, opposites and the logarithmic estimates. |
| dependency | [C2125](Yin_C_A2125_v1.md#decision-reviewed-unrestricted-lifts) | Original events, finite subsystems across the family, eventual lifting from a fixed source, and fully residually free subgroups in algebraic ultraproducts. |
| dependency | [C2111](Yin_C_A2111_v1.md#decision-reviewed-adaptive-subgroups) | Free determinant sign, with the finite permutation argument, and preservation of singular measures on right cosets. |
| dependency | [C476](Yin_C_A0476_v1.md#decision-reviewed-complex-ranks) | Part 3 at constant zero, for fixed complex word matrices in convergent free markings. |
| dependency | [C833](Yin_C_A0833_v1.md#decision-reviewed-free-pair) | Free ranks, polynomial factorization and Schur realizations over the positive basis including ordinary inverses. |
| dependency | [C1985](Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Rational Gram inverses, invariance of rational kernel projections under invertible rational operations, and relative inverses. |
| dependency | [C972](Yin_C_A0972_v1.md#decision-reviewed-pointwise-uniformity) | The pointwise criterion including the summed trace convention and the bounded input case. |
| dependency | [C958](Yin_C_A0958_v1.md#decision-reviewed-uniform-slopes) | Projected solution spaces, trace words, relative inverse templates and ranks under uniform comparison of the affine slopes. |
| dependency | [C131](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Complete deletion from the division ring property for the finitely generated limit subgroups. |
| dependency | [L1](../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) | Division ring property from integer ranks over the complex group algebra. |
| support | [C2137](Yin_C_A2137_v1.md#scope-correction-for-the-matching-groups) | Correction of the surrounding scope only, with no change to the proof or its selected inputs. |
| review | [R2095](../audits/reviews/Yin_R_A2095_v1.md#finding) | Independent review of every assertion and the marked, free and algebraic inputs, including the distinction between the two limit settings and the individual samples. |
