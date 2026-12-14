---
author: Yin
---

# Independent review of the finite presentation and the uniform index in C554

## Finding

At 2026-12-14T03:29 UTC I found both assertions of [C554 v1](../../claims/Yin_C_A0554_v1.md#statement) proved at their stated scopes.
I reviewed the whole candidate at its [initial decision](../../claims/Yin_C_A0554_v1.md#decision-initial) of 2026-12-14T03:26 UTC, unfiltered Git blob hash `4e9adbae456f16a5473e48f73f1c59939012e224`.
I was a separate Codex reviewer for Yin with no role in developing the proof.
I received the candidate locator, hash and review assignment without the development dialogue, a defense or a proposed verdict.
I formed my mathematical findings from the candidate, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract), the arguments used from C492 and C121 and the original cover theorem.
I then checked the intended C494 application, consulted R405 for format and compared the relevant scopes of [R434](Yin_R_A0434_v1.md#finding), [R158](Yin_R_A0158_v1.md#whole-finding) and [R436](Yin_R_A0436_v1.md#finding).
No prior verdict supplies a step in the new construction.

The index bound assumes the specified factorization through a sofic marked quotient with a normal torsion-free subgroup of index at most \(B\).
The presentation requires only the finite coloring data.
This finding concerns the implication from an exact model under that hypothesis and the unconditional relations of the presentation.
It makes no decision on the determinant questions.

### The two covers and the finite relations

For an empty pattern list the required words can all be trivial and there is no exact model on a nonempty set.
Otherwise (3) is associative by the indicated block representation with the two diagonal coordinates retained.
The common outer scalar commutes with every entry of the \(Z\)-block, which annihilates all strictly upper triangular blocks on either side.
In the initial ring the middle idempotent and its complement separate the diagonal entries.
The Laurent scalars and free symbols generate these entries.
Right multiplication of the two \(U\)-generators and left multiplication of \(V(1)\) give the full corresponding blocks, and \(UV\) gives \(Z\).

I checked [Ershov and Jaikin-Zapirain, arXiv:0809.4095v2, Theorem 6.9, pp. 39–40](../../literature/pdf/EJZ10--arxiv-v2.pdf#page=39).
Both rings are finitely generated associative unital \(\mathbb Z\)-algebras, including the smaller ring generated without the Laurent scalars.
For \(n=7\), \(x_0=1\) and sole basis element and structure constant \(1\), the theorem gives the stated Kazhdan covers with finite relations (E1)–(E6).
I accept this theorem at statement level without a full review of its proof or use of a numerical Kazhdan constant.
The three-index commutator gives the ordered product of entries and addition in a root group gives sums.
For the opposite roots in the scalar formula, the reverse product vanishes, so all alternating terms of length at least three vanish and only \(Z(u)E_{ii}\) remains beyond the identity.
Multiplication over the seven indices gives \(z(u)\).

These are identities for the elementary images.
The presentation imposes the required centrality of the lifts separately.
Substituting the smaller elementary generators by words and imposing their relators gives a homomorphism of the smaller cover into the image of the larger one.
Property (T) passes to both images and their further quotients by pullback.
Conjugation on all cover generators in both directions gives equality of the conjugate subgroup with \(\Delta\).
This only uses finite word prescriptions on the free ring.
All sums in (1) can be written in a fixed order, including empty sums.
The obstruction motivating the change from C492 also holds.
In a finite image there each \(a_\alpha\) has odd order since it is conjugate to its double.
The difference between the commuting odd-order elements \(a+j\) and \(a\) has odd order, forcing the old involution to die.
Any nontrivial involution in a virtually torsion-free image would survive the action on the finite coset space of a torsion-free subgroup.

### Realization on the exact model

The cycle and the coordinate projection generate all matrix units, also when \(m=1\).
The resulting ring surjection leaves the middle coordinate free and gives a surjection on elementary groups by lifting individual entries.
The smaller generators satisfy their cover relations through the inclusion of their initial ring followed by this map.
On the additive scalar \(Z\)-group the kernel in (5) is precisely the kernel of evaluation at two in both coordinates.
The pattern projections partition the rows of \(W_0\), so \(a\) evaluates to \((W_0,0)^t\).
The second coordinates of \(j\) and \(j_0\) evaluate to \(W_0/2\) and \(W_0\), giving the square relation with infinite order since \(X\ne\varnothing\).

In (6) permutation transport of the second factor gives lower left coefficient \(f t^{\pi h}+\pi g\).
Left multiplication on the two columns commutes with the right middle action and carries \(uv'\) to the transformed \(u\) times the unchanged \(v'\).
The inverse has the same block form and the transformations remain invertible at two, so the action descends through (5).
On a pattern projection the inverse dilation uses \(t^{-1}\), and the permutation and shear also give the prescribed inverses.
Each transformation fixes \((0,W_0/2)^t\), using the equal rows for permutations.
The first coordinate doubles on precisely the designated pattern rows, and the shear adds \(W_0/2\) to the second coordinate of \(a\).
The identity \(\sigma(ws)y=\sigma(w)\sigma(s)y\) transports exactly the selected rows on the left of (1) to those on the right, including cancellations in \(ws\).
The action satisfies \(R\) on every point.

### Torsion in the triangular quotient

Both projections in (7) ignore the central kernel and are invariant under \(M\).
For a prime-order integer matrix \(I+3^lD\) with \(D\) nonzero modulo three, the linear term in the power has valuation \(l\) for prime order different from three and \(l+1\) at order three.
The later terms have valuation at least \(2l\) in the first case and at least \(\min(2l+1,3l)>l+1\) in the second.
Thus neither diagonal evaluation of a torsion element in the kernel can have a nonidentity prime-order power.
The integer evaluations are products of elementary matrices, so the level-three calculation also fits [Morris, Mor15, version 1.0, Theorem 4.8.2, proof of Case 1, pp. 66–67](https://deductivepress.ca/IntroArithGrps-FINAL.pdf#page=82).

Clearing a common power of \(t\) reduces injectivity of expansion at \(1\) to polynomial substitution on each free word coefficient.
In the total degree filtration the leading positive-degree part of a power is the original correction times the exponent, which cannot vanish over \(\mathbb Z\).
This proves triviality of the full diagonal projections.
For a lift \(I+D\) the strict ideal now has cube zero, with its square confined to \(Z\).
Membership of a positive power in \(z(J_2)\) forces the original \(U,V\) entries to vanish by additive torsion-freeness.
Then \(D^2=0\), and the same divisibility test on off-diagonal entries, differences of diagonal entries and the common evaluation at two gives \(I+D\in z(J_2)\).
In particular the quotient has introduced no torsion in this kernel.

### Finite tables and separation of the root

The simultaneous middle image is finite and its first projection supplies the middle action in (3).
The truncated free component detects every fixed nonzero free polynomial eventually, even one killed by \(\psi\).
For each fixed list, word lengths eventually fit the truncation, Laurent exponents fit the \(2n+1\) distinct cyclic positions and nonzero coefficients survive modulo \(2^{2n}\).
This detects every failure of scalar \(Z\)-form after subtracting the identity.
For the scalar test \(2^{2n}2^i\in 2^n\mathbb Z\) throughout \([-n,n]\).
The additive map consequently descends and on fixed Laurent entries eventually agrees with evaluation modulo \(2^n\mathbb Z\).
No fixed nonzero dyadic rational is in these subgroups for all large \(n\).
The kernel gives a central subgroup because \(z\) is additive, without a ring evaluation on the cyclic quotient.
Testing differences and product discrepancies of lifts gives eventual injection and multiplicativity on each finite table.

Before that central quotient, every product of the smaller generators and their elementary inverses has entries obtained from constant integer data.
In particular the symbol \(w_0\) in the smaller generator occurs only in a column specialized to the integer matrix \(W_0\).
If such a product represented the image of \(j\), it would already be scalar of the form \(z(u)\), since the lift of \(j\) and the quotient kernel both have that form.
Its second coordinate under \(\varphi_n\) would be integral modulo \(2^n\mathbb Z\), whereas each entry for \(j\) is \(1/2\).
This excludes even products whose lengths grow with \(n\).
Every fixed element of \(\Theta_X\) has a fixed representing product, so the table test gives eventual membership.
Countability permits one diagonal subsequence for all membership bits.
Eventual multiplicativity and inversion give a subgroup \(K\) with (8), which suffices without identifying \(K\) further.

### Lamps, soficity and the final index

With left translation, \([x,j]\) is \(\delta_K-\delta_{jK}\), of infinite order, and \(\Theta_X\) fixes \(x\).
In the orbit of \(uK\) the equality \(\gamma uK=\eta uK\) is equivalent to \(\alpha_u^{-1}(\eta^{-1}\gamma)\in K\).
The corresponding finite test in \(K_n\) agrees eventually by the chosen subsequence and the multiplication tables.
Using a separate coordinate per orbit gives all prescribed translations at once, and the identity coordinate separates the tested group elements.
Include the finitely many translated supports and take the lamp modulus larger than the absolute values of all relevant coefficient differences.
This preserves all tested products and distinctions.
Thus the normal subgroup \(V\rtimes\Gamma\) has the claimed finite tables.

For fixed \(X\) a fixed left multiplier loses \(O(1/n)\) of the exponent box in (6).
Conditionally on the exponent vector, only boundedly many Laurent coefficients are shifted by bounded amounts within the allowed support, with another loss \(O(1/n)\).
In the partial action the successive translations for \((z,u)(z',u')\) compose by
\[
 ((uu'v)^{-1}\cdot z)((u'v)^{-1}\cdot z')
       =(uu'v)^{-1}\cdot\bigl(z(u\cdot z')\bigr).
\]
One finite table suffices on each chosen Følner set.
For each finite test the excluded starting points lie in a finite union of translated boundaries of vanishing relative size.
The partial permutations extend to bijections, and a nonidentity element moves each interior point by its first coordinate or a nonidentity regular translation.
Products of permutation models and restriction to the image give soficity of \(Q\).

The extra marking respects every relator and makes the permutation projection factor through the \(\Lambda_0\)-projection on all of \(Q\).
The common kernel of the two maps in the final argument is normal and has index at most \(B\lvert{\rm GL}_7(\mathbb F_3)\rvert^2\).
A torsion element there has trivial \(\Lambda_0\)-component, hence trivial permutation.
Its exponent vector and then its additive Laurent vector vanish, so its projection to \(\widetilde G\) lies in the torsion-free kernel of (7).
Only torsion-free lamps remain.
This avoids a factor of \(\lvert\Pi\rvert\) even as \(X\) varies.

### Sources and limits

I found no unresolved mathematical input.
I checked the elementary words, finite reductions and Følner formulas directly against C492 and the binomial calculation against C121.
The additional reference to Morris above identifies the classical congruence step.
[Elek and Szabó, arXiv:math/0408400v2, p. 3](../../literature/pdf/ES05.pdf#page=3) records the relevant sofic closure statements, in particular the direction with amenable quotient.
These two references supply attribution for steps proved directly here.
The commuting actions in the binary table of C494 illustrate the exact coloring input.
The bound on the index for a particular choice of \(\Lambda_0\) must still be justified in any application.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0554_v1.md#statement) | Both assertions with the exact factorization hypothesis, relations (1), uniform index (2) and infinite orders. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0554_v1.md#argument) | Whole proof through (3)–(8), both covers, actions, congruences, finite tables, subgroup limit, lamps, soficity and common kernel. |
| [Finding](#finding) | [EJZ10](../../literature/pdf/EJZ10--arxiv-v2.pdf#page=39) | ArXiv v2, Theorem 6.9, pp. 39–40, integer case at size seven for both covers. |
| [Finding](#finding) | [Local coloring](../../claims/Yin_C_A0492_v1.md#local-coloring-rules) | Exact models and left action convention. |
| [Finding](#finding) | [C492 presentation](../../claims/Yin_C_A0492_v1.md#a-finite-presentation) | Ring generators, elementary words, central lifts, normalization and the earlier finite-image obstruction. |
| [Finding](#finding) | [C492 construction](../../claims/Yin_C_A0492_v1.md#an-exact-model-supplies-a-sofic-quotient) | Specialization, Laurent tests, Følner sets and partial permutations with the changes in C554 checked directly. |
| [Finding](#finding) | [C121 congruence](../../claims/Yin_C_A0121_v1.md#the-obstruction-to-an-amenable-action) | Prime-order calculation at level three, valid at size seven. |
| [Finding](#finding) | [C494 table](../../claims/Yin_C_A0494_v1.md#the-table-of-binary-functions) | Intended type of exact model only. |
| [Finding](#finding) | [ES05](../../literature/pdf/ES05.pdf#page=3) | ArXiv v2, p. 3, comparison with sofic closure under products, subgroups and extensions with amenable quotient. |
