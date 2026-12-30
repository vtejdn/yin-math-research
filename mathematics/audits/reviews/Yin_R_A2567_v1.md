---
author: Yin
---

# Independent review of the groups with no nontrivial sofic images in C2588

## Finding

At 2026-12-30T18:27 UTC an isolated agent for Yin, outside proof development, checked the entire statement and argument of C2588 v1.
The initial inputs were the fixed mathematics, the indicated dependency passages, the original Task contract and the applicable rules.
The reviewer saw no previous findings, development discussion or author defenses.
The argument establishes all the stated conclusions at the scope of the supplied results.
The checks below concern the actual uses of these results without a new audit of their full proofs.

### Normal generation and images

The group \(D\) is the group \(K\) before adjoining stable letters in [C1622](../../claims/Yin_C_A1622_v1.md#an-explicit-torsion-free-extension-of-a-finite-perfect-group).
The prime-order coordinate there excludes torsion and the lattice coinvariants vanish, so perfectness of \(A_5\) gives perfectness of \(D\).
The normal closure of a lift \(a\) of a three-cycle surjects onto \(A_5\), leaving an abelian quotient of \(D\), necessarily trivial.
In an image where \(a\) is central, its conjugates generate a cyclic perfect group.
Thus killing \(t\) in (2) kills each \(D\), then \(z=x\) in that image, and hence the generators \(r,br,cr\) of \(J\).

The exponent of \(r\) on each \(x\) is one, and \(u\) has cyclically reduced syllable length six since \(w\ne1\).
Consequently both types of edge groups embed as \(\mathbb Z^2\), with the basis change in (2) unimodular.
The [path normal form in C377 v4](../../claims/Yin_C_A0377_v4.md#tail-preservation-of-every-finite-reduced-loop) gives vertex inclusions.
Finite cyclic subgroups fix vertices by the finite subtree argument without inversions, also for the initial free product.
This proves infinitude and torsion-freeness.
The tree, vertex markings and edge generators have fixed sizes, and the two relations per edge suffice in addition to the computable vertex presentations.

In the negative case restriction to each \(H\) kills \(w\), whence \(u=r r r^{-2}=1\) in each image.
By the swap relations each \(t\) then has trivial image, so both copies of \(K\) do too.
The abelianization is then trivial since it is finitely generated abelian and sofic.
In [C658 (1)](../../claims/Yin_C_A0658_v1.md#a-homomorphism-to-a-sofic-group) the intersection of kernels is thus all of \(P(H)\), forcing abelian and hence trivial image for both metric ultraproducts with finite coordinate subgroups.
In the positive case \(D\) is virtually abelian, the direct products are sofic by product models, and every amalgamation uses a trivial or free abelian subgroup.
This includes the construction on the sofic limit.

### Uniformity of the word tests

Inverse syllables cancel in the signed count \(\psi\), and a single noninverse merger changes the count by at most three.
Thus a central multiplication adds at most six to the sum of the two costs.
For powers of \(u\) there is no cancellation between copies, even for the inverse word, giving \((\chi,\psi)=(0,n)\) on \(u^n\).
The cost \(2(|n|+|k|)\) is invariant under (3).
On \(x^nt^k\) the error from \(|n-k|+|k|\) is at most two, including pure \(r\)-powers.
At the other end the exponent of \(a\) is \(p=n-k\).
For \(p=3l+j\), \(0\le j<3\), the translation is \(l v(a^3)+v(a^j)\), so the error after division by \(\lambda\) is bounded by \(2+\max_j\|v(a^j)\|/\lambda\) for either sign of \(p\).
Here \(\lambda>0\) by torsion-freeness and the order of the permutation.

These estimates bound both exponents of every transported label by \(O(N)\) after \(O(N)\) pinches and mergers.
No bound on the length of a general element by its cost is needed.
Only transported words are replaced by explicit powers, with total inserted length \(O((1+N)^2)\).
The counts give candidate exponents even for failed membership tests, with size bounded by the current explicit length.
Checking equality by free product reduction, or removing one of three residues and testing an integral translation multiple in the fixed lattice, takes polynomial time relative to the \(H\) oracle.
The empty path uses the vertex identity test.
The [uniform algorithm and short word comparison of C590](../../claims/Yin_C_A0590_v1.md#the-two-visible-letters-on-short-words) therefore give the required polynomial in word length and binary index length.
Running the reduction on the limit for all words in a ball gives a finite computable query bound, so agreement in \(H\) up to that bound reproduces every branch.

### Selection, ranks and lower bounds

The [two overlapping positions in C590](../../claims/Yin_C_A0590_v1.md#making-the-word-uniform) give \(w=h_1\) at zero, including for the cyclic substitute, and the limit gives \([v,u]\ne1\).
Thus the new algorithms apply before the [diagonal choice](../../claims/Yin_C_A0590_v1.md#simultaneous-tests-with-finite-presentations).
The tentative groups require only machine codes.
The enlarged event retains the [C2535 tests](../../claims/Yin_C_A2535_v1.md#simultaneous-choice-of-the-family) and [C2586 tests](../../claims/Yin_C_A2586_v1.md#simultaneous-selection).
Separate label fields in the finite table calculation allow arbitrary finite lists with repeated indices.
Singletons give the integral sign by constant coefficients.
Under that sign the [C559 interval tests](../../claims/Yin_C_A0559_v1.md#polynomial-tests-for-the-two-assertions) detect failure of integral complex ranks via divisibility by the degree of the multiplication model, equality of conjugate ranks and transfer from algebraic coefficients.
The tests can run unconditionally since failure of the sign already forces rejection.

If the enlarged event held at the selected program, C590 (5) would make every encoded machine halt, excluding the previous disjuncts and giving sofic \(H\) with integral complex ranks.
Soficity of every \(P(H)\) then excludes all new product action failures by [C2586, part 2](../../claims/Yin_C_A2586_v1.md#statement).
For ranks, [C454 (2)](../../claims/Yin_C_A0454_v1.md#statement) first applies to the free product, since a Laurent matrix has constant generic rank off a finite set on the circle.
With the summed trace the rank is the number of columns minus the nullity, also for rectangular matrices.
For \(J\times\langle t\rangle\) the interval matrices of [C509 (1)](../../claims/Yin_C_A0509_v1.md#statement) have entries over \(\mathbb CJ\), so their integer rank differences converge to an integer.
For \(D\times\langle z\rangle\) use the normal lattice \(L\times\langle z\rangle\) in [C1389 (2)](../../claims/Yin_C_A1389_v1.md#coefficients-and-ranks).
Meromorphic germs are closed under \(z\mapsto z^k\) for nonzero integers \(k\) and under \(z\,d/dz\), which becomes \(d/ds\) at \(z=e^s\).
The coefficient field contains all lattice monomials.
The second application of C454 has torsion-free sofic vertices with integer ranks and free abelian edges of denominator one.
This excludes the final disjunct.
The selected event is therefore false, and [C590's detection argument](../../claims/Yin_C_A0590_v1.md#detection-with-the-fixed-word) applies with the original halting set.
The positive groups admit their nontrivial identity maps, so a recognizer for absence of nontrivial maps, even given the word algorithm, would enumerate nonhalting.

Independently of rank, [C2535](../../claims/Yin_C_A2535_v1.md#conclusions) supplies the cyclic direct factors and [C2536](../../claims/Yin_C_A2536_v1.md#statement) applies at the amenable edges.
For graph products C2586 permits adding the sofic vertices and taking one block on each finite induced graph.
Retractions identify these groups inside the directed union.
Constant coefficients give exactly the regular left trace summed on matrix diagonals, with zero omitted, including for singular and zero matrices.
The bound zero answers both [A0006 v2 questions](../../tasks/Yin_T_A0006_v2.md#contract) on the stated classes only.
The proof gives neither Task completion nor general integer ranks on the graph products.

### Source scope

The cited source passages match their uses.
I accepted [Elek and Szabó, arXiv:1010.3424v2, Theorem 1](../../literature/pdf/ES10--arxiv-v2.pdf#page=2) for amalgamation over arbitrary amenable groups after checking its statement and hypotheses.
[Rolli, arXiv:1305.0095v2, Proposition 4](../../literature/pdf/Rol13--arxiv-v2.pdf#page=7) and [Section 3.1](../../literature/pdf/Rol13--arxiv-v2.pdf#page=11) give the split construction with trivial real action, zero function on \(H\) and opposite values at \(r^{\pm2}\).
The local cancellation proof suffices for the estimate.
I did not re-audit the source proofs or the discovery searches.
[C2587](../../claims/Yin_C_A2587_v1.md#choosing-the-invisible-edges) and [C659](../../claims/Yin_C_A0659_v1.md#statement) supply comparisons only.
No conclusion about unrestricted unitary ultraproducts is used.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2588 v1 statement](../../claims/Yin_C_A2588_v1.md#statement) | All quantifiers, family properties, determinant and recognition consequences, and limits relative to A0006 v2. |
| [Finding](#finding) | [C2588 v1 argument](../../claims/Yin_C_A2588_v1.md#argument) | Whole proof, including both image cases, uniform reductions, simultaneous selection, rank and measured determinant inputs, and cited source applications. |
