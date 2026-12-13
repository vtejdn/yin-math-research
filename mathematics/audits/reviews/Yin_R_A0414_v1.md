---
author: Yin
---

# Independent review of coset coefficients of modular defects

## Finding

Reviewed at 2026-12-13T17:51 UTC for Yin.
I reviewed the entire [initial candidate](../../claims/Yin_C_A0473_v1.md#decision-initial) of 2026-12-13T17:47 UTC, unfiltered Git blob `4ded351c91bc01f487531de7280bce0acf5331b6`.
I worked in a separate agent context and took no part in developing the proof.
I received the fixed input and the instruction to treat (1) as a hypothesis, without development dialogue, defenses or prior verdicts.
I formed my first findings from the candidate and mathematical inputs before consulting an unrelated review for format and comparing (1) with the newly available statement of C474.
I relied on no earlier project proof verdict.

**The argument proves all four assertions and the supplementary bounds and example under the stated hypotheses.**
The [statement of C474](../../claims/Yin_C_A0474_v1.md#statement), unfiltered Git blob `b1a0003c26ad2c9be26b7d5d803dc21fad7f4ccc`, supplies exactly the implication assumed here, including singular matrices.
The upper bound in (1) suffices for its equality since \(D(G)\) makes every integral pivot cost nonnegative.
This finding checks that application only and leaves the proof of C474 to separate review.
Part 4 requires the hypotheses on direct powers.
No deduction of those hypotheses from \(D(G)\), stable finiteness for general \(G\) from \(D(G)\) alone, or converse to the sofic determinant theorem follows here.

### Coset extraction and realization

In JZ19, §1.3, p. 469, take fixed word lifts for the finite list, with the empty word for \(e\), and act by their inverses on the right to obtain left actions.
The ball test covers all product relations and pairwise differences simultaneously.
A nontrivial cycle of length \(a\) contributes rank \(a-1\ge a/2\) in every characteristic, which gives (2) after discarding finitely many models and repeating copies if needed.
Taking adjoints in (3) exchanges \(X,Y\) and inverts the quotient value, so \(J\) is invariant under the involution.

For (5), the factor for \(t\) kills \(t\) and gives an identity on \(q\) of size at least \(\delta_L N/2\) for large \(N\).
The fixed tensor length gives both the stated positive fraction and a total rank error \(o(M)\) by telescoping.
For empty \(T\) only multiplicativity is needed.
The images of the coefficient errors for \(\widetilde X\widetilde Y-I_a\) span a space of dimension \(o(M)\) because the label set and the number of blocks are fixed.
Killing this space yields \(AB=I_m\), while \(ED\) is a projection of rank \(m\).
Every coefficient in the extra reverse product through \(I_a-ED\) has rank at most a fixed multiple of \(a-m\).
After compression the common kernel therefore loses \(o(M)\) dimensions from \(b\), giving \(d\to\infty\) and \(a-m=o(d)\).
The left inverse of its inclusion preserves the desired scalar block.
Idempotence of \(Z\) and \(AZ=ZB=0\) give all three congruences involving \(F_0,W_0\).

Eliminating \(pI_a\) in (7) leaves diagonal blocks \(-I_m/p,hI_d/p\) and both off-diagonal blocks zero, in the indicated multiplication order.
The pivot alone factors into invertible shears and \(\operatorname{diag}(pI_a,-I_m/p)\).
In FK52, pp. 522–524, the traced resolvent derivative and polar decomposition proving Theorem 1(1) for invertibles work with the matrix tracial state by cyclicity.
Multiplying the logarithm by \(a+m\) restores the sum trace.
Conjugacy of each shear to its inverse then gives zero logarithm and the pivot contributes \((a-m)\log p\).
No multiplicativity for singular factors is needed.
Repeating a realization to the common product dimension preserves its cost per copy of the output.
Only finitely many generators occur in any matrix, and lifting the multipliers in the ideal expression changes a numerator by an integral multiple of \(p\).
This checks the quantifiers for applying (1) to the entire involutive ring.

### Denominators and subgroup bounds

Faithfulness gives positive support trace for every nonzero convolution operator.
Thus norm below one would give a strictly negative logarithm, possibly \(-\infty\).
The half-open boxes give at most \(s^s\) classes, including just one when \(s=1\).
Reduction of \(p^k\) times a representative identifies \(L_F[p^k]/L_F[p^{k-1}]\) with \(V_k(F)\).
The sum in (4) equals \(\log_p|L_F|\) because the finite group is \(p\)-primary.
For finite \(H\), the trace on the full lattice forces \(p^k\mid |H|x_g\) for each coefficient of a lifted product \(x\) of length \(k\).

The right module over \(\mathbb F_p B\) is free even for nonnormal \(B\).
Reading words from the right bounds the coordinate increments, and a nonzero product gives \((2k+1)^\ell\) independent right translates in \(V_k(F_k)\).
For \(1\le j\le k\), multiplying the divided lift by \(p^{k-j}\) shows that the same translates lie in \(V_j(F_k)\).
The contradiction with (4) works also for \(\ell=0\).
Localization preserves the faithful left action since a nonzero multiplier stays nonzero on the identity vector.
Equality at any stage in the descending sequence of images would persist, so eventual vanishing gives the uniform bound \(n\), regardless of the finite list.
For (8), injectivity gives \(b_{k-j}\) independent translates in layer \(j\).
Writing \(S_i=\sum_{v=0}^i b_v\), one has \(S_i/S_{i-1}\ge1+1/\log_p b_k\) for \(1\le i<k\).
As \(b_k\to\infty\), taking logarithms yields \((k-1)\log p\le(1+o(1))(\log b_k)^2\), with the claimed constant.

### Kernels and powers

Conjugation invariance permits moving the extended ideal past group labels in (9) and likewise for \(J_H\) when \(H\) is normal.
For bounded exponent, the image of the \(p^j\)-power map on \(C_{p^a}\) is exactly the subgroup killed by \(p^{a-j}\).
Thus the character extensions respect the defining relation for each added generator.
Separating the fixed finite support subgroup gives a nilpotence bound independent of the larger finite subgroup containing the proposed ideal expression.
This proves separation in each coset, including the trivial support subgroup.
For unbounded exponents only the finitely many differences in a given matrix have to be killed by a common power.
Idempotence then places every entry in every power of the separated ideal.

The translated coset coefficients lie in \(J_H\).
The finite transition table generates the finite-index abelian subgroup in the finitely generated case.
Hungerford's Theorem II.2.1 gives a free abelian subgroup of finite index by retaining the infinite cyclic summands.
It applies also to each finitely generated abelian support subgroup, with index one in the torsion-free case.
Thus for an arbitrary abelian kernel the finitely many translated coefficients are individually nilpotent.
Frobenius groups their coefficients by cosets of \(H[p^a]\) for a common \(a\), exactly the normal subgroup needed for separation.

In part 4 the surviving coefficient over \(G/N\) gives a unit in the algebra of a finite abelian \(p\)-subgroup after translation.
Its inverse normalizes the \(N\)-component without bringing other labels into \(N\).
Zero augmentation ensures \(T\ne\varnothing\).
Each partial diagonal sends the original pair to another pair satisfying (3), including the empty diagonal.
Expanding (10) puts the result in \(J'\) because factors in disjoint coordinates commute.
The normal closure of each \(t\) maps to a nontrivial normal subgroup of \(G/N\), hence contains an element \(u(t)\) of order other than a finite \(p\)-power.
Expanding products of the two-sided multiples of \(1-t\) in separate coordinates preserves ideal membership.
Every Frobenius power of the resulting product has distinct subset labels, contradicting nilpotence in the finitely generated abelian subgroup on those coordinates.
Only \(G^{|T|}\) is used for this defect.

### Limits and source coverage

For infinite order the Haar law and Luc22, (1.2) and Theorem 2.1, give zero mean for \(\log|1-z|\).
For order \(b>1\) the omitted atom removes exactly one factor of \(1/p\), giving the stated numerator \(\log b-(b-1)\log p\).
Only \(p=b=2\) survives, and a group of exponent two is abelian, so the separation argument applies.
For the example the sign projections realize all character components, and extending characters to larger finite subgroups verifies integrality even for expressions with cancellations.
The regular trace averages the component traces, including at the spectral value zero.
Character orthogonality gives index \(s^{s/2}\), proving the stated growth for the arbitrary ideal.
The word-ball permutations separate bounded words at the identity, and regular actions turn this into sofic approximations.
ES05, Proposition 6.1(b), Lemma 6.4 and Theorem 5, apply with \(A=B^*B\), giving the nonnegative logarithm for \((B^*B)^2\) and hence for \(B\) by division by four.
For each generator, its first-letter set is a translate of the complement of the inverse generator's first-letter set.
An invariant mean would therefore give total measure two to four disjoint sets.
The example therefore works on a nonamenable group and makes no assertion that its ideal comes from a defect.

I checked the cited source units and original passages listed below.
The binding to Hungerford below supplies the locator omitted from the initial decision for the abelian structure theorem invoked in the proof.
I accept those established inputs at the stated scopes without a full review of their source proofs.
C434 and AP17 identify antecedents of calculations proved directly here.
In the AP17 author manuscript, p. 18, (3), the middle factor of the \(a_3\) term reads \(\Theta(u_2)\) where the tensor cube requires \(\Theta(u_3)\).
This slip does not affect the attribution or the independent calculation in (5).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0473_v1.md#statement) | All four parts under (1), including the separate direct-power assumptions, growth restriction and general-ideal example. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0473_v1.md#argument) | Whole argument from finite models through both limits of the ideal argument. |
| [Finding](#finding) | [Initial decision](../../claims/Yin_C_A0473_v1.md#decision-initial) | Open candidate and its declared inputs before adoption. |
| [Finding](#finding) | [Original question](../../tasks/Yin_T_A0007_v1.md#original-question) | Trace, convolution and scope of the integral determinant hypothesis only. |
| [Finding](#finding) | [Schur realization](../../claims/Yin_C_A0474_v1.md#statement) | Finite-list implication as an explicit hypothesis, including its application on each required direct power. |
| [Finding](#finding) | [FK52](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Theorem 1(1), pp. 522–524, invertible pivot and finite tracial adaptation. |
| [Finding](#finding) | [Luc22](../literature/Luc22/Yin_U001.md#the-determinant-excludes-the-kernel) | ArXiv v2, p. 3, circle logarithm with the zero atom omitted. |
| [Finding](#finding) | [ES05](../literature/ES05/Yin_U001.md#es05-u001) | ArXiv v2, pp. 17–18, sofic determinant theorem for the free group example. |
| [Finding](#finding) | [Finitely generated abelian groups](../../literature/pdf/Hun74.pdf#page=102) | Hungerford, Algebra, Theorem II.2.1, printed p. 76, free summands of finite index. |
| [Finding](#finding) | [AP17](../../literature/pdf/AP17.pdf#page=16) | Author manuscript, pp. 16–18, Theorem 7.4 and Claim 7.5, tensor separation as attribution. |
| [Finding](#finding) | [C434](../../claims/Yin_C_A0434_v1.md#integral-elimination-to-two-rows) | Origin of the ordered elimination adapted in (7). |
| [Finding](#finding) | [Sofic approximation](../literature/JZ19/Yin_U001.md#rank-and-approximation-definitions) | Journal §1.3, p. 469, permutation models and conversion to (2). |
