---
author: Yin
---

# Independent review of the recursive groups and the necessary chain height

## Finding

At 2026-12-31T22:31 UTC I found the full statement of C2833 v1 supported by its argument with the inputs specified below.
I was the isolated reviewing agent for Yin and took no part in developing the proof.
I read the fixed mathematical text and the Task contract, then checked the indicated inputs without consulting previous assessments, reviews or development discussions.
The result concerns the hypotheses of the rank tests and integrality on proper subsets of the marking.
It neither establishes a rank failure on all four marks nor settles either determinant question of A0006 v2.

### Sections, copies and the tree obstruction

The recursion gives compatible permutations on every truncation, since the maps on shorter suffixes are already bijections.
Each generator has finitely many active sections at a fixed positive depth, and products and inverses preserve this property by reindexing.
At the first level moved by a subgroup, its entire action on the preceding level is trivial.
Thus one nontrivial local translation there gives a homomorphism with nontrivial image in \(A\), also for a subgroup of \(Q_j\) since the translations in question are visible by level \(j\).
Such an image acts freely on the Cayley tree.
Lifting based loops in the quotient graph identifies their reduced loop group with the image, and a spanning tree gives a free basis from the remaining edges.
Mapping one basis element to \(1\) and the others to zero gives the required epimorphism.

The section of \(x^{-1}d_x x\) at \(e\) is \(x\), and its other active letter is \(x^{-1}\).
Together with the \(d_x\) this gives the full section image at \(e\), hence at every letter, which suffices for transitivity by induction on suffix length.
For the substitution, the centers \(a^{3i}\), \(0\le i\le4\), have mutual distances at least three, and \(2|y_s|+2|t_s|\le 6+24\).
At \(e\) one recovers the word, while at each other letter one sees a power of a single fixed section.
The root abelianization and the sum of the first-level section abelianizations read all four exponents already from level two.
The latter sum is additive because the section product rule permutes its finite support.
This proves descent through all relations and injectivity.
For an input in \(L'\) all the off-branch powers vanish.
Since \(\sigma(L)\subset L'\), one more application localizes this whole copy, and iteration on \(L'\) isolates a section at \(e^m\).
The branch copies of \(\sigma^2(L)\) are independent and the root group permutes them regularly with trivial intersection, giving the restricted wreath product.

Translation by \(a^{15}\) moves all five support balls off their union.
If \(\sigma(L)\) has no fixed vertex, finite generation and the tree argument in C1359 v2 give an axis on which the commuting conjugate acts by translations.
Its derived subgroup contains \(a^{15}\sigma^2(L)a^{-15}\) and fixes every vertex on that axis.
This gives a stabilizer containing \(L\) in either case.
The class excluding \(L\) therefore survives the tree operation of C1580 and directed unions, since a copy has only four generators.
It contains all amenable groups since \(A\le L\) is nonamenable.
Indeed, for \(x=a,b\), left translation by \(x\) takes the complement of the words starting in \(x^{-1}\) onto the words starting in \(x\).
An invariant mean would assign total mass two to four disjoint initial-letter sets.

### Quotients and radii

For the base tuple \(c_g\) of (1) the output convention gives \(c_{gh}(v)=c_g(v)c_h(g^{-1}v)\).
With \(\rho\) the identity, the permutation and these translations determine precisely the next level.
For \(d_x\), the label at the fixed path \(e^{n-1}x\) is \(p_x\) and every other label is trivial, including when \(\rho\) kills \(x\).
For surjective \(\rho\) and perfect \(P\), the isolated section on \(L'\) supplies \(\rho r(L')=P\) at \(e^n\).
Conjugation moves this entire factor to any site, even when the conjugating element has a base component.
Together with surjection onto \(Q_n\) this proves equality with the full semidirect product.
This surjection from \(L\) cannot be injective when \(P\) is nontrivial, finitely generated and perfect, since \(L\) is locally indicable.
The two groups in C561 have trivial abelianization because every nonzero finitely generated abelian group has a nontrivial finite quotient.
Their two cyclic vertex factors embed, giving infinite-order marks.
The involution in the unrestricted case survives in one coordinate, and the torsion-free case follows by extension since local indicability excludes torsion in \(Q_n\).

The commutator of the two directed generators recurs only at \(e\), so induction on word depth makes it trivial.
In a first-level section, \(q\) separated surviving directed blocks require at least \(2q-1\) original directed blocks, as only such blocks can supply the intervening root powers.
Iterating the ceiling bound \(n-2\) times leaves at most one block, including when \(n=2\).
If the root action of that section is trivial, the two distinct translated positions read both directed exponents on the next level.
This proves the stated identity tests for every \(\rho\) by the factorization \(L\to G_n\to Q_n\).
It also gives marked convergence, trivial short kernel and \(P_{2^{n-2}}=1\), since a nontrivial subgroup generated within this radius has nontrivial finitely generated image in \(Q_n\).
Successive level kernels through depth \(n\) have exactly the required quotient embeddings by reading the preceding local translations.

### Arbitrary chains

For \(j\ge3\), restriction below \(e\) recovers \(\pi_{j-1}(g)\) from \(\pi_j(\sigma(g))\).
Conversely its vanishing kills all four exponents by visibility of level two, so all other sections are trivial.
This proves equality of the two kernels and hence the claimed embedding.
In any free group image, a nontrivial image of this copy commutes with a nontrivial conjugate.
The centralizer of a nonidentity element acts by translations on its axis and acts faithfully there by freeness on vertices.
It is cyclic, so the homomorphism kills the derived subgroup of the copy, which contains the next embedded copy for \(j\ge4\).

After \(i<h\) steps we have a copy of \(G_{n-2i}\) inside \(H_i\), with \(n-2i\ge4\).
Restrict the quotient map of \(H_i\) to this group and compose with each free coordinate.
The preceding argument puts the next double substitution inside \(H_{i+1}\) by injectivity of the product embedding.
This uses only adjacent normality and also permits trivial quotients.
At \(h=0\) the copy is \(G_n\) itself.
The final copy is generated within length \(30^{2h}\), even for subadditive lengths costing at most one per mark.
Its subgroup \(P\) need not itself have short generators.
At radius \(2^{n-2}\), any \(h\le(n-2)/(2\log_2 30)\) would satisfy both numerical conditions and contradict terminal local indicability.

### Proper subsets and source scope

Part 4 applies to the two named groups and generally assumes infinite order of both labels.
Omitting a directed generator leaves just one cyclic label group.
When \(b\) is omitted, the root powers of \(a\) preserve \(\langle a\rangle\), \(\langle a\rangle b\) and their complement.
The first region allows recursion in \(M\), the second leaves a root power of \(b\) with trivial deeper sections, and the third leaves the identity.
Hence a fixed input determines one cyclic label group for every element, and for kernel elements that input equals the output.
The symmetric case follows by interchanging \(a,b\).
A nontrivial finitely generated subgroup thus maps onto the integers via its quotient image or a nontrivial cyclic coordinate.
Apply C1436 with \(k=\mathbb C\) and trivial normal subgroup of denominator one.
Right cosets preserve the regular rank in the ambient group, and left and right diagonal group unitaries preserve the summed range trace.

I checked the cited project inputs at their stated interfaces, taking the supplied results as given.
I did not re-audit their proofs or external sources.
The subgroup freeness step above is the elementary graph proof of Nielsen–Schreier.
Its bibliographic attribution was outside the supplied materials and remains unchecked separately from the mathematical conclusion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2833 statement](../../claims/Yin_C_A2833_v1.md#statement) | All four assertions, including the two families and the quantifiers on labels, radii and chains. |
| [Finding](#finding) | [C2833 argument](../../claims/Yin_C_A2833_v1.md#argument) | Whole proof and all substantive interfaces at the supplied inputs. |
| [Finding](#finding) | [C1580](../../claims/Yin_C_A1580_v1.md#a-class-of-groups) | Generating operations of the tree hierarchy. |
| [Finding](#finding) | [C1359 v2](../../claims/Yin_C_A1359_v2.md#why-every-action-on-a-tree-has-a-fixed-vertex) | Translation criterion and commuting action on the axis. |
| [Finding](#finding) | [C561 statement](../../claims/Yin_C_A0561_v1.md#statement) | Generation, embedding and absence of finite quotients. |
| [Finding](#finding) | [C561 lists](../../claims/Yin_C_A0561_v1.md#the-two-lists) | Infinite cyclic factors and embedded vertex groups. |
| [Finding](#finding) | [C561 examples](../../claims/Yin_C_A0561_v1.md#the-two-universal-groups) | Universal groups with the stated torsion properties. |
| [Finding](#finding) | [C2794](../../claims/Yin_C_A2794_v1.md#lengths-and-quotients) | Lengths, adjacent quotients and terminal condition in (1). |
| [Finding](#finding) | [C2824](../../claims/Yin_C_A2824_v1.md#short-words-in-a-kernel) | Quotient and short kernel hypothesis. |
| [Finding](#finding) | [C2829](../../claims/Yin_C_A2829_v1.md#statement) | Definition of the subgroup generated by flagged evaluations. |
| [Finding](#finding) | [C1436](../../claims/Yin_C_A1436_v1.md#statement) | Rank denominator in (1) for the trivial kernel. |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Comparison of scope only, without a completion review. |
