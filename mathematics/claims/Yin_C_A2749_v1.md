---
author: Yin
---

# Which sums of subgroup fractions can witness a kernel at a marked limit?

For A0006 v2 on S49, [C2732](Yin_C_A2732_v1.md#statement) tests a column using rational inverses that are uniformly bounded on the sequence.
Here we can keep unbounded inverses from several kinds of subgroups simultaneously.
Only the groups at the limit have to satisfy the subgroup restrictions.

## Statement

### Marked limits

Assume complex strong Atiyah on all torsion-free groups.
Use a convergent sequence \(G_l\to G\) of torsion-free groups with generating markings of one finite length, where each word equality has eventually the same answer as at the limit.
For any subgroup \(H\le G\) choose a word for each of its elements in the given marking.
Call rank convergence on \(H\) the following requirement.
For each finite complex group-ring matrix over \(H\), evaluation of those words at the finite indices gives ranks converging to the rank at the limit.
It is independent of the choices.
Use regular left convolution, regular probability trace summed over the diagonals, affiliated algebras \(U_G\) and actual division closures \(D_G\) of \(\mathbb C G\).

Take the following list of subgroups of \(G\).

* Finitely many amenable or locally free subgroups are allowed, with no bound on their number.
* Allow also at most two locally indicable subgroups.
* In addition allow one subgroup \(L\) with rank convergence.

Locally free means every finitely generated subgroup is free, and locally indicable means that every nontrivial finitely generated subgroup maps onto \(\mathbb Z\).
The last subgroup may itself be locally indicable.
There is no assumption of embeddings of the subgroups into the \(G_l\).

Let \(V\subseteq D_G\) be the space of finite sums
\[
                        \sum_i a_i x_i,\qquad
                   a_i\in G,\quad x_i\in D_{H_i},                    \tag{1}
\]
where each \(H_i\) is on the list, with repetitions allowed.
We can always include the trivial subgroup.
To evaluate a presentation (1) at \(G_l\), use words for \(a_i\) and ordinary rational expressions for \(x_i\) over their indicated subgroups, with word lifts of those labels as above.
Use adjoints and inverses of nonzero elements as needed.

### The loss at the limit

Every such presentation is defined eventually.
Equivalent presentations on the given list agree eventually, and nonzero elements stay nonzero eventually.
In particular evaluation defines an injective additive map on \(V\) into the product of the \(D_{G_l}\) modulo eventually zero sequences.
It respects left multiplication by the lifted group ring.

Let \(A\) be a fixed complex word matrix with \(n\) inputs and let
\[
        h=\sup\big\{ \operatorname{rk} X:
                    X\in M_{n,p}(V),\ p\ge1,\ A_G X=0\big\}.          \tag{2}
\]
Then
\[
         \operatorname{rk} A_G\ \le\ \liminf_l\operatorname{rk} A_l
          \ \le\ \limsup_l\operatorname{rk} A_l\ \le\ n-h.            \tag{3}
\]
Thus if \(h\) equals the nullity at the limit, ranks are eventually equal.
In particular if \(A_l\) is injective for infinitely many \(l\), no nonzero column over \(V\) lies in the limiting kernel.
The same result for rows uses adjoints and the corresponding right translates.

Assume also [C2733, assertion 1](Yin_C_A2733_v1.md#marked-groups-and-low-mass).
If \(h\) equals the nullity for a fixed integral word matrix, its omitted-zero logarithmic integrals have a common finite lower bound on this sequence including the limit.
If uniformity fails on torsion-free groups under that assertion, there is a fixed integral square word matrix, injective on the finite indices with singular limit, for which \(h=0\) on **every** indicated list.
This latter restriction persists on every subsequence, even on adding finitely many labels with converging enlarged markings and then using any allowed list in the enlarged limiting group.

## Argument

### Maps from single subgroups

All actual division closures here are division rings by the integer rank hypothesis, as in [C2738](Yin_C_A2738_v1.md#factorization-at-the-limiting-marking).
Their matrix ranks agree with ranks by elimination, since invertible operations preserve affiliated ranks.
We have rank convergence on each allowed subgroup.
For locally indicable groups, including the locally free groups, use [C2497 (2)](Yin_C_A2497_v1.md#consequence-for-approximations) with trivial kernel subgroup in its relative maximality assertion.
Specifically take the free group on names for the subgroup elements and map it onto the subgroup, sending each name at the finite indices to the chosen word.
Each word equal to the identity at the limit eventually has identity image, and each other word eventually has zero trace.
This verifies the trace and relator tests.
Constant matrices have unchanged ranks for the trivial subgroup test, and the rank denominator is one at the limit.
The same reasoning would suffice separately on every finitely generated part of the subgroup.

For an amenable subgroup, the density of polynomial kernel columns in [C1 v2 (3)](Yin_C_A0001_v2.md#rational-kernel-localization) gives the result directly.
Indeed for each matrix choose finitely many kernel columns attaining its full nullity by their joint rank, which is possible by density, normality of the trace and integer ranks.
It suffices to do this in the subgroup generated by the finitely many labels of the matrix.
The equations on the columns persist by word convergence.
Their joint rank at the finite indices is eventually at least that at the limit.
Here and below the lower limit inequality for polynomial matrices follows by convergence of the trace moments of the Gram matrices on a common compact spectral interval and upper semicontinuity of the kernel mass.
Use integrality for the eventual inequality.
The columns give the other inequality for the original matrix.

Let \(\mathcal Q\) be the quotient of the product of the \(D_{G_l}\) by the ideal of eventually zero sequences.
Each \(D_H\) on the list has a homomorphism to \(\mathcal Q\) given by evaluation of its rational expressions.
To see this, as in [C2740](Yin_C_A2740_v1.md#one-inverse-comparison-on-the-double), write each such expression as \(w B^{-1}v\) with \(B\) an injective square over \(\mathbb C H\) and \(w,v\) over that ring.
The construction uses diagonal, triangular and bordered blocks, and adjoints can be moved through inverses.
The rank of this scalar expression is the rank of the bordered polynomial matrix with last row \([w,0]\) and last column \([v,0]^{\mathsf T}\) in blocks, minus the size of \(B\).
Thus the ranks of all denominators and of each expression or difference persist by rank convergence on \(H\).
This gives definition and preservation of equalities by induction over the expression, with any values used at finitely many undefined indices.
The maps agree on division closures of intersections because a finite expression over an intersection can be lifted by identical words.

### Three lists of translates

We need the following detail when eliminating several translates of the same locally indicable subgroup \(J\).
Take two other subgroups \(H,K\) and a relation in the ambient affiliated algebra involving three finite lists of left translates of \(U_J,U_H,U_K\), respectively.
Combine identical cosets in the \(J\)-list.
Suppose one term \(a x\) there has \(x\in D_J\).
Then \(a x\) is a sum of elements over the intersections of \(aJ\) with the individual cosets in the **other two** lists, using the corresponding division closures as in [C2748 (1)](Yin_C_A2748_v1.md#statement).

To check this, translate on the left by \(a^{-1}\), so the additional \(J\)-cosets are \(fJ\) with \(f\notin J\).
We explain why these do not affect the required expansion in C2748.
For an empty \(H\)-list, put all \(J\)-terms on one side and all \(K\)-terms on the other.
By [C1931 (2)](Yin_C_A1931_v1.md#commensurate-directions) their common value is a sum on the intersections, which all have the same direction \(J\cap K\).
Use [C1928 (2)](Yin_C_A1928_v1.md#statement) for no intersections.
Read only the term on \(J\) itself.
Such a reading is unique since coefficients on distinct left cosets of one subgroup can be made bounded by a common right multiplier invertible in its affiliated algebra, followed by Fourier restriction.
For a column \(z\) of coefficients the multiplier \((I+z^*z)^{-1/2}\) suffices.
The one-list rational refinement of C2748 now applies to \(x\).

For a nonempty \(H\)-list apply the [polynomial in C2748 (3)](Yin_C_A2748_v1.md#removing-a-whole-list-at-once) to the entire relation after translation.
Keep its notation \(M,W=M\rtimes J,t,p_l\).
The \(H\)-terms disappear, the \(K\)-terms are on their corresponding cosets of \(M\rtimes K\), and the \(fJ\)-terms are on \(fW\), since \(f\) normalizes \(M\) and \(t\in W\).
The chosen term gives \(y=\sum_l p_l x t^l\in D_W\).
Now compare all the \(W\)-cosets with all the cosets of \(M\rtimes K\) exactly as above.
The direction of their nonempty intersections is \(W\cap(M\rtimes K)\).
Reading just the term on \(W\), disjoint from each \(fW\), puts \(y\) on the list of intersections of \(W\) with the enlarged \(K\)-cosets.
The one-list rational refinement thus gives exactly C2748 (4).
The differentiation, contraction and removal of free coefficients in that proof now apply unchanged, as the extra \(fW\)-terms no longer appear in (4).
This proves the assertion, including when a whole side is zero.

### Carrying a zero relation to the sequence

Consider a finite relation \(\sum_i a_i x_i=0\) as in (1).
First remove the terms from the amenable and locally free subgroups in the first part of the list.
For each such term its negative is the sum of the others, so it decomposes over the pairwise intersections of its coset with the others.
For locally free subgroups use [C2746 (1)](Yin_C_A2746_v1.md#intersection-with-a-sum), after translating by the inverse of the representative.
For amenable subgroups take adjoints in [C2747 (3)](Yin_C_A2747_v1.md#intersection-with-one-subgroup) after the same translation.
The denominator there is one by assumption.
The resulting pieces are in the division spaces of both corresponding cosets.

Every such decomposition is respected by the subgroup maps into \(\mathcal Q\).
Indeed a piece is \(c z\) with \(c\in a_i H_i\cap a_j H_j\) and \(z\in D_{H_i\cap H_j}\).
In the two groups this gives coefficients \((a_i^{-1}c)z\) and \((a_j^{-1}c)z\), respectively.
Their lifts multiplied on the left by the two representatives agree by the common evaluation on \(z\) and the true word equalities.
Subtracting the relation given by each piece in opposite positions eliminates the chosen term, adding its pieces to the corresponding other terms.
All identities at one position are inside its own division ring after removing the representative.

There remain at most three subgroups, of which all but possibly the last are locally indicable.
Combine any terms on identical cosets in a list for one subgroup.
Eliminate each term of an ordinary locally indicable list by the three-list argument.
No piece is added to any other position of that same list.
Continue with the next such list, using empty lists when needed.
The last subgroup needs no decomposition, since a sum over distinct left cosets of one subgroup can vanish only with each coefficient zero by the same common right multiplier.
Thus the lifted relation vanishes in \(\mathcal Q\).

This proves independence of presentation for the given list, by subtraction.
Multiplying on the left by a group polynomial just translates and adds terms on this same list and therefore gives the stated compatibility.

### Retaining dimension

For any finite matrix \(X\) with entries of the form (1), the lower limit of its ranks is at least its rank at \(G\).
Indeed use the block representation above at each entry, combining the sums by a diagonal block and putting the row and column factors at the selected positions.
This gives \(W D^{-1}B\) for the matrix with one common polynomial square \(D\) invertible in all sufficiently late affiliated algebras and at the limit.
The rank is that of the bordered polynomial matrix with last block row \([W,0]\) and last block column \([B,0]^{\mathsf T}\), minus the fixed size of \(D\).
Apply the polynomial lower limit inequality.
For a nonzero scalar this proves eventual nonvanishing, giving the asserted injectivity.

Now \(A_G X=0\) implies \(A_l X_l=0\) eventually by preservation of zero relations.
Thus \(\limsup_l\operatorname{rk} A_l\le n-\operatorname{rk} X\).
This gives (3) and the kernel conclusions by integrality.
Adjoints give the row version since each subgroup ring is closed under adjoints.

Finally under the additional hypothesis of C2733, equality of \(h\) with nullity gives eventual equality of ranks, so C2733 bounds the negative logarithmic part.
If uniformity fails, the same result gives discontinuity of some integral word rank.
By the lower limit inequality and integrality there is a convergent sequence with constant rank strictly above that of the limit.
Choose a square submatrix of that constant rank invertible at infinitely many indices, using elimination in the actual division rings and the finite number of choices.
Indeed a pivot and an invertible submatrix of its Schur complement give such a submatrix of the original by including the pivot row and column.
Pass to those indices.
The submatrix is singular at the limit, yet has \(h=0\) by (3).
Under any indicated enlargement the old groups embed by agreement of the old word tests, so injectivity at the finite indices and singularity at the limit persist by right coset decomposition.
Apply (3) anew with each allowed list.

## Current assessment

[Selected decision](#decision-reviewed-fractions-at-the-limit)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T13:37 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Preservation of all linear identities for the listed families of fractions and bounds on limiting kernel dimension with the logarithm application. |
| argument | [Argument](#argument) | Subgroup evaluation, removal of other same-group cosets in the two-direction argument, intersection relations and the lower limit for bordered matrices. |
| dependency | [C2738](Yin_C_A2738_v1.md#decision-reviewed-changing-commutations) | Division closures, ranks and evaluation modulo eventual equality. |
| dependency | [C2497](Yin_C_A2497_v1.md#decision-reviewed-relative-maximality) | Rank convergence on locally indicable limiting subgroups with representatives given by any lifts. |
| dependency | [C1 v2](Yin_C_A0001_v2.md#decision-reviewed-complete-localization) | Polynomial kernel columns in an amenable subgroup. |
| dependency | [C2740](Yin_C_A2740_v1.md#decision-reviewed-nested-doubles) | Linearization by injective polynomial blocks. |
| dependency | [C1931](Yin_C_A1931_v1.md#decision-reviewed-common-direction) | Reading a single coset in an intersection of two lists with fixed respective directions. |
| dependency | [C1928](Yin_C_A1928_v1.md#decision-reviewed-finite-common-support) | The empty-intersection case of the same step. |
| dependency | [C2746](Yin_C_A2746_v1.md#decision-reviewed-free-coset-sums) | Free subgroup decomposition into rational coset pieces. |
| dependency | [C2747](Yin_C_A2747_v1.md#decision-reviewed-amenable-cosets) | Amenable subgroup decomposition after taking adjoints. |
| dependency | [C2748](Yin_C_A2748_v1.md#decision-reviewed-two-directions) | The two-direction proof starting with (3), the rational refinement leading to (4) and the rest of the argument from (4). |
| dependency | [C2733](Yin_C_A2733_v1.md#decision-reviewed-local-low-mass) | Local logarithm control and the necessity of a rank discontinuity under the additional assumption. |
| support | [C2732](Yin_C_A2732_v1.md#decision-reviewed-free-augmentation) | The earlier kernel obstruction with uniformly bounded inverses. |

### Decision reviewed-fractions-at-the-limit

| Field | Value |
| --- | --- |
| date | 2026-12-31T13:41 |
| status | proved |
| reason | The review confirms the separation of one translate in a three-list relation and the dimension inequalities. Each new list is tested in its own marking, without requiring the chosen subgroups to embed in the approximating groups. The logarithm implications retain the additional hypothesis of C2733. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Preservation of all linear identities for the listed families of fractions and bounds on limiting kernel dimension with the logarithm application. |
| argument | [Argument](#argument) | Subgroup evaluation, removal of other same-group cosets in the two-direction argument, intersection relations and the lower limit for bordered matrices. |
| dependency | [C2738](Yin_C_A2738_v1.md#decision-reviewed-changing-commutations) | Division closures, ranks and evaluation modulo eventual equality. |
| dependency | [C2497](Yin_C_A2497_v1.md#decision-reviewed-relative-maximality) | Rank convergence on locally indicable limiting subgroups with representatives given by any lifts. |
| dependency | [C1 v2](Yin_C_A0001_v2.md#decision-reviewed-complete-localization) | Polynomial kernel columns in an amenable subgroup. |
| dependency | [C2740](Yin_C_A2740_v1.md#decision-reviewed-nested-doubles) | Linearization by injective polynomial blocks. |
| dependency | [C1931](Yin_C_A1931_v1.md#decision-reviewed-common-direction) | Reading a single coset in an intersection of two lists with fixed respective directions. |
| dependency | [C1928](Yin_C_A1928_v1.md#decision-reviewed-finite-common-support) | The empty-intersection case of the same step. |
| dependency | [C2746](Yin_C_A2746_v1.md#decision-reviewed-free-coset-sums) | Free subgroup decomposition into rational coset pieces. |
| dependency | [C2747](Yin_C_A2747_v1.md#decision-reviewed-amenable-cosets) | Amenable subgroup decomposition after taking adjoints. |
| dependency | [C2748](Yin_C_A2748_v1.md#decision-reviewed-two-directions) | The two-direction proof starting with (3), the rational refinement leading to (4) and the rest of the argument from (4). |
| dependency | [C2733](Yin_C_A2733_v1.md#decision-reviewed-local-low-mass) | Local logarithm control and the necessity of a rank discontinuity under the additional assumption. |
| support | [C2732](Yin_C_A2732_v1.md#decision-reviewed-free-augmentation) | The earlier kernel obstruction with uniformly bounded inverses. |
| review | [R2734](../audits/reviews/Yin_R_A2734_v1.md#finding) | Independent verification of the full statement and argument including the changed use of C2748 with three lists. |
