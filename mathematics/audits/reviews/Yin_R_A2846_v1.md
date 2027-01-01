---
author: Yin
---

# Subgroup restrictions, factoriality and the cyclic test for the nine terms

## Finding

At 2027-01-01T00:35 UTC I independently reviewed the complete [statement](../../claims/Yin_C_A2857_v1.md#statement) and [argument](../../claims/Yin_C_A2857_v1.md#argument) of C2857 v1 for Yin.
I was an isolated agent outside proof development.
I received the fixed mathematics, the specified input passages and the [Task contract](../../tasks/Yin_T_A0006_v2.md#contract) for scope, without prior assessments, reviews or development discussion.
I find the claim proved on the indicated inputs.
I checked the uses of those inputs, taking their results as given.
This finding covers neither their underlying proof chains nor completion of the regular-trace questions in the contract.

### The two projections and trace restrictions

At the first projection a reduced subgroup word containing a deleted letter retains a middle \(b^{\pm1}\) by the protected runs in C1331.
If a word without such a letter mapped to \(a^j\) for \(j\ne0\), its powers in the original subgroup would violate the same run bound.
Thus each image has infinite index, since a finite coset action forces some positive power of \(a\) to fix the base coset.
The images remain finitely generated, so the second projection applies to the whole list.
The replacement \(t'\mapsto t'w^{-1}\), with \(w\) the specified image in the retained letters, is invertible by multiplication by \(w\).
Extending the second basis change by fixing the first new kernel generator gives the asserted basis and projection before any radius is chosen.
Each proper sublist of the original basis generates a subgroup of infinite index by the exponent map of an omitted letter.

In the scalar free product the centered alternating tensors have definite inner products by the adjacent-pair calculation of C2852.
This proves algebraic faithfulness, and the distinct \(K\)-coordinates remain orthogonal after tensoring.
Expanding a centered product shows that a nonempty reduced word of nonzero trace admits deletion of at least one syllable while retaining nonzero trace.
Only first-factor syllables can be deleted in such a term, and subsequent reduction preserves the projection.
Induction therefore forces trivial projection, which proves agreement on each prescribed subgroup.
For the original ball, taking an integer length bound \(D_0\) makes every nontrivial syllable centered at radius \(D_0R\).
The product trace gives both agreements for all \(K\)-coordinates.

### Centers and logarithmic integrals

For tensors containing a centered \(M\)-letter, the two outside \(N\)-coordinates can be taken from the group basis, allowing identity endpoints.
Conjugation by \(a_1^n\) eventually moves the first endpoint away from any fixed comparison endpoint and makes both endpoints nonidentity.
Orthogonality and density give weak convergence to zero on the invariant complement of \(L^2(N)\), excluding any central component there.
The nontrivial conjugacy classes in the free pair are infinite.
In \(K\), conjugating \((a,l)\) by \(x^n\) changes the translation to \(a+n(1-2^l)\), and conjugating a nonzero translation by \(t^n\) multiplies it by \(2^n\).
Square summability first forces scalar central vectors in the free product and then removes every nonidentity \(K\)-coefficient of a central vector in the tensor product.

The regular free pair meets C513 by the free subgroup argument in C2856.
For a split matrix with \(m\) rows and \(n\) columns, either block row of C2857 multiplied on the right by any projection in \(M_{n+m}(\mathbb C)\) still lies over its own complex group algebra.
These are exactly the separate determinant-class tests in C2852.
Entrywise centering gives freeness of the Gram matrices over the matrix base, and the Gram matrix of the stack is their sum.
The free-sum step thus applies to these two different algebras, with the shears and identity blocks preserving determinant class in both directions.
C2854 applies to the resulting bounded star algebra.
The trace-preserving inclusion of the first pair preserves the singular distributions in C2856 under both the product with \(K\) and finite matrix amplification with the unnormalized external trace.
This transfers injectivity, the divergent omitted-zero logarithm and the substitution-dependent inverse moments, with the separate \(K\) assertions already supplied by C2856.

### The full logarithm, the norm and the image group

The heights of \(g_0,g_1,g_2\) are \(1,1,-2\).
After multiplication by \(z^2\) the only constant coefficient is a left and right unitary multiple of \(1-q^4\).
The height character preserves all boundary singular moments under the product trace regardless of relations between \(p\) and \(q\).
For the resulting polynomial \(P\) and \(\delta>0\), the mixed derivative of the regularized half trace logarithm is
\[
 \partial_{\bar z}\partial_z\left(\tfrac12\tau\log(P^*P+\delta I)\right)
 =\frac{\delta}{2}\tau\!\left((P^*P+\delta I)^{-1}
                  (P')^*(PP^*+\delta I)^{-1}P'\right)\ge0 .
\]
Thus the submean argument in C2855 applies, and decreasing the regularization to zero preserves the inequality even at a kernel.
For Haar \(q\) the radial bound in C2857 controls the negative part by a constant plus an integrable logarithmic singularity.
This gives the lower bound zero.
More generally, finiteness off zero for \(1-q^4\) forces positive spectral mass at zero for that difference whenever the full logarithm of \(Z\) diverges to minus infinity.

Divergence excludes Haar law, so some \(c=\tau(q^k)\ne0\) with \(k>0\) exists.
For the average in C2857 the squared \(L^2\) error about \(cI\) is \((1-|c|^2)/n\) by centered freeness, while the regular squared norm is \(1/n\) by distinctness.
The rotated real parts are contractions in every unitary representation.
Taking the limit for each fixed rescaled polynomial before sending the approximation error to zero gives trace differences approaching two within the maximal unit ball, also after tensoring by the identity.
Two is the upper bound for states.

In a torsion-free image with \(x\) surviving, no nonzero dyadic translation can die, since an integral multiple would kill a nonzero power of \(x\).
The commutator with \(x\) excludes a kernel element of nonzero height.
The commuting images intersect in the trivial center of the embedded \(K\), so the image regular trace is a product.
The image of \(q\) is either trivial, giving \(Z=I\), or has infinite order, giving the Haar case.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2857 statement](../../claims/Yin_C_A2857_v1.md#statement) | All quantifiers and conclusions, including the final assertion on torsion-free images. |
| [Finding](#finding) | [C2857 argument](../../claims/Yin_C_A2857_v1.md#argument) | Whole proof and the applications of the given inputs below. |
| [Finding](#finding) | [C2856 statement](../../claims/Yin_C_A2856_v1.md#statement) | Given group, two-letter law, product evaluation, separate integrability and matrix substitutions. |
| [Finding](#finding) | [C2856 group argument](../../claims/Yin_C_A2856_v1.md#group-and-regular-law) | Local indicability of free groups only. |
| [Finding](#finding) | [C1331 projection](../../claims/Yin_C_A1331_v1.md#a-projection-injective-on-each-of-finitely-many-subgroups) | Run bounds, surviving middle letters and simultaneous subgroup injections. |
| [Finding](#finding) | [C839 statement](../../claims/Yin_C_A0839_v1.md#statement) | Part 1 for two vertices and a scalar edge. |
| [Finding](#finding) | [C513 statement](../../claims/Yin_C_A0513_v1.md#statement) | Complex matrices over the regular locally indicable free group. |
| [Finding](#finding) | [C2852 argument](../../claims/Yin_C_A2852_v1.md#argument) | First two subsections and final paragraph for splitting, the free Gram sum and algebraic faithfulness. |
| [Finding](#finding) | [C2854 graph inequalities](../../claims/Yin_C_A2854_v1.md#both-logarithmic-tails) | Transfer to both logarithmic tails on the separate closures. |
| [Finding](#finding) | [C2855 integrability](../../claims/Yin_C_A2855_v1.md#integrability-in-the-models) | Regularized submean comparison for the full logarithm. |
