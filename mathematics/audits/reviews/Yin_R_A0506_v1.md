---
author: Yin
---

# Independent review of the two-generator embedding and its rank and determinant tests

## Finding

At 2026-12-14T05:14 UTC I independently reviewed for Yin the [initial decision of C561 v1](../../claims/Yin_C_A0561_v1.md#decision-initial) dated 2026-12-14T05:06 UTC.
The unfiltered Git blob was `cd124e2eb44f5aee6c6dd26ac7e084e175b0b3aa`.
I worked in a separate agent context and took no part in developing the proof.
I received the candidate locator and hash, the scope and the review instructions without the proposer's deliberations, defenses or prior findings on the candidate.
I checked the statement, argument, relevant contracts and mathematical inputs before consulting the earlier proof reviews and the format example.
I then compared the applicable findings for the inputs as specified below.

**The whole argument establishes the stated embedding and all the reductions and estimates at their indicated scopes.**
In particular (1) gives a forward implication for complete deletion, and (2) concerns an infimum over arbitrary tuples without an injectivity condition.
This finding makes no Claim or Task decision.

### The group and the two free lists

In (3) the first loop embeds the infinite cyclic base, so neither \(j\) nor \(j^{-1}\) belongs to \(\langle j^2\rangle\).
These are the only possible intervening elements at opposite \(x\)-letters in \(h^l\) for \(l>0\), including at the joins.
Thus every such power is reduced and nontrivial.
The two-loop tree has infinite cyclic vertex stabilizers up to conjugacy.
A finite subgroup preserves the center of the finite subtree spanned by one orbit and fixes a vertex even when the center is an edge, because inversions are excluded.
This proves torsion-freeness of \(P\).

The centralizer of \(J\) in the matrix algebra lies in that of \(J^2\), and conjugation by the image of \(s\) identifies the two vector spaces.
Equality follows by finite dimension in every characteristic, so the image of \(x\) commutes with \(J\).
Consequently both commutators \(h,h'\) have trivial image.

In each column of (4) the loops have residues \(0,3,4,\ldots,M-1\).
The remaining two residues are used only by the ordered pair \((2,1)\) and its reverse.
Since \(|i'-j|<M\), an intervening exponent \(i'-j+kM\) can vanish only for adjacent matching endpoints with no pure power between them.
A nonloop would then reverse immediately.
At a loop a freely reduced word instead collects a nonzero power of a single label.
All labels have infinite order even after projecting away \(Q\), since each \(g_i h\) becomes \(h\).
This also handles trivial and repeated marked elements.
Every freely reduced word with a label therefore retains a nonempty free product normal form, and every reduced nonempty word with no label retains a nonzero pure power.
Both edge maps are injective, including the projected map on the \(A\) side.

Amalgam normal form embeds the vertices, and the same fixed vertex argument in the amalgam and its free factors conjugates every finite subgroup into \(Q\).
In particular the finite subgroup orders agree in both directions.
For \(i=4,\ldots,m+3\) the formula is \(u_{i-3}=a^{-i}b^i a^M b^{-i}a^i\), using \(h'=a^M\).
The other family gives \(v_{i-m-3}=b^{-i}a^i b^M a^{-i}b^i\), using \(h=b^M\).
Multiplication of \(u_{3+j}\) on the right by \(b^{-M}\) recovers \(g_j\).
These identities permit substitution in all relators, retaining finite or recursively enumerable presentations as appropriate.
After the commutators disappear, rows three and four give \(a=1\) and \(b=1\) in every finite-dimensional linear image.
A finite quotient has a faithful permutation representation, so it too must be trivial.
The normalized character of any finite-dimensional representation of the amalgam over \(\mathbb C\) takes value one on \(a,b\), whereas their regular traces are zero by vertex injection.

### Filtrations and deletion

For \(p\) over the trivial subgroup the objective in C417 is bounded by \(\min(\operatorname{tr}p,\operatorname{tr}W)-t\operatorname{tr}W\).
For \(0<t<1\) its maximum forces \(\operatorname{tr}W=\operatorname{tr}p=\operatorname{tr}(p\wedge W)\), hence \(W=p\) by faithfulness.
For an infinite cyclic group the rational functions in the circle variable form the actual division and regular closures, since each nonzero function is invertible almost everywhere.
Matrix rank is constant almost everywhere by the minors, giving denominator one.
The trivial edge also has denominator one.

I checked the [C417 conclusions](../../claims/Yin_C_A0417_v1.md#conclusions) with [R359](Yin_R_A0359_v1.md#rank-filtrations).
Infinite cyclic groups are in \(\mathcal A\), and its graph rule includes \(P\), \(P*\langle a\rangle\) and \(B\).
Thus C417 part 3 supplies the cyclic incidences, and (5) there applies successively to the loops, the free products and the free edge group.
In \(A\) this gives \(\Lambda(A)=\Lambda(Q)+\mathbb Z=\Lambda(Q)\) and transfers equality of the two algebraic closures from \(Q\).
For \(N=\ker(A\rightarrow P*\langle a\rangle)\) the needed class hypothesis in C417 (6) is on \(A/N\) alone.
The projected free list gives \(C\cap N=\{1\}\), which supplies the other hypothesis by the calculation for the trivial subgroup.
The \(B\) incidence follows directly from \(B\in\mathcal A\).
As \(C\) has denominator one, its regular closure is rank closed and (5) gives \(\Lambda(V)=\Lambda(Q)\) and \(D_Q=R_Q\Longrightarrow D_V=R_V\) without any denominator hypothesis on \(Q\).

For each fixed projection over \(Q\), the union of the two exceptional sets in passing through \(A\) is null.
Thus part 2 gives the required filtration equality by composition and part 1 gives \(E_V\cap U_Q=E_Q\).
Equality of the additive nullity groups and of finite subgroup orders gives the same strong Atiyah test.
For the finitely generated torsion-free case I also checked [C131](../../claims/Yin_C_A0131_v1.md#statement).
Balancing the two tensor factors over the group algebra kills the generator commutators, and clearing the finitely many outer denominators gives the converse finite-rank witnesses.
The unrestricted equation detects \(R_G\) for each affiliated \(u\), so complete deletion is precisely \(D_G=R_G\).
The intersection for \(E\) alone supplies no converse for \(D\).

### The word problem

The rule \(r/2^i\mapsto s^{-i}j^r s^i\) is unchanged on doubling numerator and denominator.
After taking a common denominator it respects addition, and conjugation by \(s\) gives doubling.
Together with the height coordinate this gives both inverse maps for \(L_0\).
The coset construction in C557 (6) uses only the centralizing relations for the identified subgroup.
Here the inverse sends the letter at \(u\langle j^2\rangle\) to \(uxu^{-1}\), which is well defined and equivariant.
The cosets of \(u,v\) coincide exactly when \(u^{-1}v\) has height zero and first coordinate in \(2\mathbb Z\).
The identity and \(j\) cosets are distinct, so the word for \(h\) is cyclically reduced of length two.
Height and the dyadic coordinate detect powers of \(s,j\) after the free component vanishes, and free reduction detects signed powers of \(x,h\) after the base component vanishes.

In the projected list the next initial residue is the residue of the current exponent plus the preceding terminal endpoint, with zero preceding the first syllable.
Subtracting the initial endpoint and dividing by \(M\) recovers the intervening pure power.
The nonloop residue fixes even the sign, while a loop admits exactly the powers just tested.
The final adjusted exponent must be divisible by \(M\), which is also the entire test when there is no label.
Each successful parse multiplies back to the input.
Injectivity on the projected edge makes the lift unique, so comparison in \(A\) rejects exactly the spurious projected matches.

The only oracle calls come from reducing finite words in the \(Q\) factor.
A merge in the amalgam decreases the number of vertex syllables, even if the new syllable has a longer spelling.
Within a merge all subsidiary tests terminate on finite lists, with free product reductions decreasing their syllable count for either oracle reply.
This bounds the recursion on every branch, including inconsistent replies.
The finitely branching query tree can therefore be computed in full for each input and \(n\).
The recovered words give the reverse reduction, and the finite set of queries for each output word gives continuity in the marked group topology.

### Rank and determinant tests

I checked [C560](../../claims/Yin_C_A0560_v1.md#statement) at \(t=2\) and compared [R505](Yin_R_A0505_v1.md#finding) on the same initial input, unfiltered Git blob `4608cffc11615f1ecca8bbb9f4d42e74d4609a0d`.
The lifted \((2,3,7)\) group \(\Gamma\) is finitely presented and torsion-free by the cited presentation and faithful line action.
The relator matrix kills a column of rank one, has an injective entry \(1+a\), and has augmentation determinant \(-1\).
Thus the normalized Gram matrix \(S_2\) has support trace one and identity augmentation.
The equal-rank comparison with \(1+a\) and the invertible constant normalization give a finite integral of \(\log\lambda\) on its positive spectrum.

On the kernel of \(S_2\) the trace factor is \(2-1=1\), giving exactly the spectral law of \(A^*A\) there.
For \(\lambda>0\) the lower bound \(\lambda^2/(9L^2)\) in C560 (5), \(L=k+\|A\|_{\ell^1}\), excludes another kernel and controls the negative logarithm.
Bounded invertibility of \(A\) also gives a uniform lower bound near zero by norm continuity.
Consequently nullity is unchanged, and the omitted-zero logarithm becomes \(2\mathcal P(A)+e\), where \(|e|\le80k\log(4L)\), even if the first term is \(-\infty\).
The norm bound \(8\cdot2^{64}L^2\) and division of the logarithmic inequality by two give precisely the bound transfer in C560 (6).
Identity augmentation gives the identity in all finite-dimensional evaluations of the ambient group by part 1.

Right cosets preserve the regular spectral law, including its zero atom, since the trace samples the identity coset.
Square padding changes nullity only by the number of added columns.
Every finite subgroup of the product lies in the original factor, and the least common multiple for a support subgroup divides that for the original group when finite.
For A0004 the product of the given finitely presented torsion-free group with \(\Gamma\) is again finitely presented and torsion-free, hence embeds in \(U\le V_*\).
This step requires no finite presentation of the support subgroup.

For a fixed finitely generated group one embedding of the whole product works for all inputs.
If a finite bound fails at fixed size and bounded coefficient norm on any group, take a sequence with logarithms tending to \(-\infty\).
The countable union of its supports generates a countable group.
For the countable HNN lists each relation between projected basis elements uses only finitely many indices, where consecutive unequal indices leave nonzero separating powers.
Both lists are therefore free, and the stable letter and \(x\) recover \(a\) and all the \(g_i\) by C413 (6).
The tree again preserves the finite subgroup orders.
This gives a single finitely generated group for the entire sequence before applying the product and amalgam constructions.
The argument for arbitrary groups uses existence of a sequence and makes no effective selection of one.

### Fixed groups and templates

For finitely many word tests, impose just the equalities as relators.
In the torsion-free case enumerate the normal closure also under \(w^n\mapsto w\) for **positive** \(n\).
The quotient is recursively presentable and torsion-free, and still maps onto the original tuple subgroup, preserving all the tested inequalities.
Chiodo's Theorem 3.9 therefore places the tuple in \(U\), and the same theorem applies to its product group with \(\Gamma\).
Without the torsion restriction the finite presentation itself suffices.
The free product of all finite presentations on disjoint alphabets has a countably generated recursive presentation, so Theorem 2.2 puts all the groups in one finitely presented \(U_{\rm all}\).

For fixed \(Y\) the squared formal coefficient norm, enlarged to at least one, bounds \(Y^*Y\) uniformly.
The polynomials of C466 (2) vanish at zero and decrease to the logarithm on the positive interval.
Applying monotone convergence to their differences from the first polynomial gives \(\mathcal P(Y)\) as the infimum of half their summed traces.
Each trace uses finitely many word equalities and inequalities.
Every nonempty strict sublevel is thus witnessed on a tuple of the indicated fixed group, and the other inequality in (2) is by inclusion.
This proves equality of infima also at \(-\infty\), without an attainment or injectivity conclusion.

In the doubled template the specified product order and the two Gram matrices give positivity and identity augmentation for arbitrary substitutions.
Only product tuples need to realize the spectral calculation.
On them \(L\) is bounded in terms of \(Y\), so the error stays bounded as the first logarithm tends to \(-\infty\).
For tests allowing the ambient group to vary, injective inputs give injective product specializations by the nullity identity.
Unused letters can name the two ambient generators when the full marking must generate.
At a fixed size and integral norm bound there are only finitely many coefficient arrays after numbering the group labels, giving the asserted finite bound from the separate template bounds.

For (6), \(f^*f=2-z-z^{-1}\).
The six characters give the identity once, \(A^*A\) twice and three invertible blocks with the added scalar equal to \(36,144,36\).
Averaging with weight \(1/6\) gives the factors \(1/3\) for nullity and \(2/3\) for the logarithm, since squaring doubles the logarithms on positive singular values.
The other blocks contribute a nonnegative amount bounded by \(O(k\log(2L))\) by submultiplicativity of the coefficient norm.
The same Gram construction works with formal letters, and products with the cyclic group preserve finite presentability.
This proves the same-size claims with torsion allowed.

### Quantitative examples

I checked the inputs in [C480](../../claims/Yin_C_A0480_v1.md#statement) and [C478](../../claims/Yin_C_A0478_v1.md#statement) with [R422](Yin_R_A0422_v1.md#torsion-free-polynomial-loss) and [R420](Yin_R_A0420_v1.md#scalar-determinant-loss), respectively.
Their absolutely summable and rational group-ring inverses give bounded inverses in the regular representations.
For C480, \(U\times\Gamma\) itself embeds in \(U\) by Theorem 3.9.
Since \(L\le2N^{10000}\), the norm bound is at most \(2^{69}N^{20000}\le N^{20001}\) eventually.
The logarithm is at most \(-k_N N/2+O(k_N\log N)\le-k_N N/3\), giving loss at least \(N/6\ge\|T_N\|_{\ell^1}^{1/20001}/6\) per coordinate in size \(2k_N\).
For a fixed sufficiently large even \(N\), spectral calculus gives \(\mathcal P(T_N^j)=j\mathcal P(T_N)\) for every positive integer \(j\).
These powers retain positivity, integrality, invertibility and identity augmentation.
For C478 the product with the order-six group embeds in \(V_{\rm all}\).
Equation (7) gives \((2/3)(-N/50)+O(\log N)=-N/75+O(\log N)\) as an upper bound, with norm \(O((1+N^{5B+4})^2)\).
All these logarithms are individually finite.
Neither sequence proves failure of a lower bound at fixed size and bounded norm.

### Sources and limits

I found no missing substantive source input.
I checked the cited normal forms, vertex injections and tree action in Diekert and Weiß, arXiv:1307.8297v3, pp. 22–26, and the recursive presentations and embeddings in Chiodo, arXiv:1107.1489v4, pp. 3–6.
In Chiodo's proof of Lemma 3.6 the exponent search must exclude zero despite the convention in §2.1.
The rule \(n\ge1\) in C413 already does so, and the proof of Theorem 3.9 works with that enumeration.
I accept these sources at the indicated statements and applications without a new audit of the general normal form or Higman embedding proofs.
I used the existing input reviews at their recorded scopes for the deeper rank arguments, the lifted triangle group and the construction of the two loss sequences.
I did not re-audit all their underlying sources or perform a Task completion review.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Initial decision](../../claims/Yin_C_A0561_v1.md#decision-initial) | The open candidate and its declared mathematical inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0561_v1.md#statement) | All three embedding properties and all consequences, including both group classes, uniformity, injectivity restrictions and the two sequences. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0561_v1.md#argument) | Whole proof of (1)–(8), the two free lists, rank closures, word tests, fixed groups, template quantifiers and estimates. |
| [Finding](#finding) | [C417](../../claims/Yin_C_A0417_v1.md#conclusions) | Parts 1–3, including the edge hypotheses of (5), the quotient assumption of (6) and intersection in (3). |
| [Finding](#finding) | [C411](../../claims/Yin_C_A0411_v1.md#ranks-subgroups-and-quotient-classes) | The class generated from the trivial group and its graph rule. |
| [Finding](#finding) | [C131](../../claims/Yin_C_A0131_v1.md#statement) | Identification of complete deletion with equality of the algebraic closures. |
| [Finding](#finding) | [C377 v3](../../claims/Yin_C_A0377_v3.md#normal-form-source) | Amalgam and HNN embeddings and reduced words. |
| [Finding](#finding) | [C377 v5](../../claims/Yin_C_A0377_v5.md#the-algebraic-finite-graph-interfaces-and-their-applicability) | Vertex stabilizers and action without inversions. |
| [Finding](#finding) | [DW13](../../literature/pdf/DW13--arxiv-v3.pdf#page=22) | Version 3, Proposition 3.3, Corollary 3.9, Examples 3.11–3.12, Remark 3.13(ii) and the tree on p. 26. |
| [Finding](#finding) | [C557](../../claims/Yin_C_A0557_v1.md#soficity-of-the-group-with-the-extra-letter) | The coset action and inverse maps in (6) applied to the subgroup generated by the square of \(j\). |
| [Finding](#finding) | [C560](../../claims/Yin_C_A0560_v1.md#statement) | At \(t=2\), group, nullity, positivity, identity specialization, logarithm, norm and bounded inverse. |
| [Finding](#finding) | [C560 argument](../../claims/Yin_C_A0560_v1.md#the-reducing-summands) | The ordered expression in (4), the estimate in (5) and the transfer in (6). |
| [Finding](#finding) | [Mil75](../literature/Mil75/Yin_U001.md#lifted-triangle-presentation) | Full lift at parameters \(2,3,7\) and its presentation as used in C560. |
| [Finding](#finding) | [C509](../../claims/Yin_C_A0509_v1.md#stabilization-and-iteration) | Equal-rank submatrix comparison for the logarithm in C560. |
| [Finding](#finding) | [C413](../../claims/Yin_C_A0413_v1.md#recursive-torsion-free-quotients-and-two-fixed-words) | Universal group, finite patterns, free lists and countable extension of the recovery formula. |
| [Finding](#finding) | [Chi14](../../literature/pdf/Chi14--arxiv-v4.pdf#page=3) | Version 4, Theorem 2.2, Proposition 3.8 and Theorem 3.9 for countably generated recursive presentations. |
| [Finding](#finding) | [C466](../../claims/Yin_C_A0466_v1.md#a-rational-logarithm-approximation) | Decreasing polynomial tests in (2), including their value at zero. |
| [Finding](#finding) | [C478 group](../../claims/Yin_C_A0478_v1.md#one-fixed-group) | One finitely presented group containing all finitely presented groups. |
| [Finding](#finding) | [C478 sequence](../../claims/Yin_C_A0478_v1.md#statement) | Scalar input, inverse, norm and logarithm in (1). |
| [Finding](#finding) | [C480](../../claims/Yin_C_A0480_v1.md#statement) | The fixed torsion-free group, size, inverse, norm and logarithm used in (8). |
| [Finding](#finding) | [A0001](../../tasks/Yin_T_A0001_v1.md#contract) | Torsion-free groups and rectangular complex matrices. |
| [Finding](#finding) | [A0003](../../tasks/Yin_T_A0003_v3.md#contract) | Complete deletion for all affiliated elements in the finitely generated torsion-free case. |
| [Finding](#finding) | [A0004](../../tasks/Yin_T_A0004_v1.md#contract) | Finite presentation and torsion-freeness of the ambient test group. |
| [Finding](#finding) | [A0005](../../tasks/Yin_T_A0005_v1.md#contract) | Bounded finite subgroup orders and the nullity lattice. |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Omission of zero, individual finiteness, size, coefficient and template bounds in both classes. |
