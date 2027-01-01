---
author: Yin
---

# Uniform singular tails and shifted logarithms for a subgroup with finite abelianization

## Finding

At 2027-01-01T21:33 UTC an isolated agent for Yin who had no part in proof development independently checked the full statement and argument of [C2963 v1](../../claims/Yin_C_A2963_v1.md#statement).
The agent read the fixed proof and the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract), then checked the cited mathematical inputs at their uses.
No prior verdicts, development discussion or author defenses were supplied or consulted.

**Mathematical conclusion.**
The argument establishes (1)–(4) with the stated uniformity, including the phase and normal closure assertions for (2).
The estimates concern ordinary matrices at arbitrary positive shifts and do not resolve either lower-bound question for omitted-zero determinants in the regular representation.

### From the tracial assumption to a common subspace

In [C2439](../../claims/Yin_C_A2439_v1.md#testing-a-word-by-matrix-limits) take the singleton scale set \(\{2\}\) separately for each \(w_i\).
The bound \(|U-I|\le2I\) makes \(D_2(U)=\|U-I\|_2^2/4\), so summing the word bounds gives (5) with no dimension factor.
The [amplification](../../claims/Yin_C_A2439_v1.md#a-uniform-amplification) uses the same tensor exponent for the word and every relator of a given tuple.
Indeed, for word cost \(q>0\), the exponent \(\lceil1/q\rceil\le2/q\) keeps the amplified cost bounded below while relator costs of order \(o(q)\) vanish.
This would give precisely a forbidden homomorphism.
When \(H=G\), a nontrivial cyclic factor of the finitely generated abelianization gives a nontrivial scalar character, which survives in constant sequences.

Taking \(k\) to annihilate \(H_{\rm ab}\) works simultaneously for the list.
Lifting commutators to words in that list changes no exponent sum, and each resulting relation \(V_i(w)\) lies in the free normal closure of the relators.
In (6) the inverse letter contributes \(-A_j+U_j^{-1}A_j^2\).
In a cross term the square retains its whole prefix on the left, while multiplication of \(W-I\) by \(-A_j\) leaves two adjacent differences because \(W-I\) is a sum of bounded left multiples of differences.
This checks the required order without commuting different letters.

Let \(K\) be the sum of uniform bounds for all quadratic coefficients in (6).
For each pair \(s,t\) the excluded dimension is at most the rank of the high projection of \(|A_s|\), since one takes the kernel of that projection composed with \(A_t\).
Summing gives (7), even when \(A_t\) is singular.
On the intersection the total remainder is bounded by \(\theta K\sum_t\|A_t x\|\), so \(\theta K\le k/2\) suffices.
With \(N\) telescoping terms in total, the further restrictions cost at most \(N\sum_j p_{B_j}(u/C_1)\) in normalized codimension and give the norm bound in (8) with right side at most \(2Nu\|x\|/(k C_1)\).
Take \(C_1\ge\max(1,2N/k)\).
The strict high spaces have zero intersection with this common subspace, even at a threshold eigenvalue.
Summing their dimensions costs at most another factor \(m\), giving (1).

### Costs, phases and the quotient

The change of variable \(v=u/C\) in the weighted tail integral gives exactly \(D_{t/C}\) before the outside constant.
The two losses are bounded by \(C^2D_t\) and \(4D_t\) for \(0<t\le2\).
In finite dimension the limit at zero counts precisely nonzero singular values.
The [interpolation in C2439](../../claims/Yin_C_A2439_v1.md#phases-concave-costs-and-finite-order) uses a common finite spectral grid for the tuple.
Nonnegative slope drops and the final nonnegative slope give nonnegative coefficients even for a jump at zero, with the same bound for every grid.
The [product inequality](../../claims/Yin_C_A2439_v1.md#common-bounds-and-group-quotients) applies to each fixed lift of a normal closure word because the lift also allows conjugates of relators and their inverses.

The tensor tuple evaluates a word to \(U\otimes\bar U\), so its normalized trace averages two independent eigenvalues with multiplicity.
Conditioning gives the lower phase bound.
For \(a=|\lambda z-1|^2\) and \(b=|\lambda z'-1|^2\), the upper estimate follows from \(f(2a+2b)\le2f(a)+2f(b)\), by concavity at zero and monotonicity.
Taking each infimum separately after this comparison avoids any common choice of phases or interchange with interpolation.

### Rectangular matrices and logarithms

Cancellation in each quotient fiber permits subtraction of one representative, and telescoping its word differences uses just \(A_i,B_j\) with unitary multipliers.
For \(F>0\) the restriction for term \(\nu\) loses at most \(bd\,p_{L_\nu}(u/F)\) dimensions.
On the intersection that term has norm at most \(\|C_\nu\|u/F\).
After division by \(d\) the factor is \(b\), also for \(u=0\).
Summing the nonnegative increments of \(f\) over the combined squared spectra proves the trace comparison, including the first increment from zero.
Concavity absorbs \(F^2\) uniformly, and \(F=0\) gives the zero difference.

The Gram matrix \(T_A^*T_A=I+A^*A/\delta^2\) gives all \(bd\) shifted logarithms after subtracting \(\log\delta\), including zeros for the kernel of \(A\).
Their nonnegative decreasing lists have nested upper sets at each level, giving the asserted absolute tail area.
Apply [C1312 (4)](../../claims/Yin_C_A1312_v1.md#comparing-without-a-change-of-scale) to \(S T_B\) and \(S^{-1}T_A\) with right multiplier \(I\), dividing all traces by \(d\).
Its contraction step and [C1192 (4)](../../claims/Yin_C_A1192_v1.md#expansion-in-a-positive-direction) apply to these finite rectangular inputs without minimality.
For the expansion \(P=\max(I,|S|)\), the ordered tail increase over the full axis is bounded by \(\operatorname{Tr}\log P\) by regularizing the output Gram matrix with \(\epsilon I\) and taking the lower limit of the nonnegative differences.
Restricting to positive levels preserves the bound.
The same applies to \(S^{-1}\).
For each scalar shear with parameter of modulus \(x\), the Gram matrix has determinant one and trace \(2+x^2\).
Thus the larger singular value is \(\sqrt{1+x^2/4}+x/2\le1+x\), giving a contribution at most \(\log(1+x)\) to the positive log trace for either sign of the parameter.
Unmatched dimensions contribute zero.
The two directions give the factor two in (4), and \(f(x)=\log(1+\sqrt{x}/\delta)\) is increasing and concave for each \(\delta>0\), leaving the constant in (3) unchanged.

**Source scope.**
The fixed project citations supply the indicated estimates at the scales and matrix sizes used.
The reference to the structure of finitely generated abelian groups in the case \(H=G\) has no bibliographic locator in the inspected text.
The elementary character implication can also be checked directly by taking a maximal proper subgroup of a nonzero finitely generated abelian group and embedding the resulting prime cyclic quotient in the circle.
Such a subgroup exists since the union of a chain of proper subgroups cannot contain a finite generating set.
This leaves no mathematical gap, although the attribution of the structure theorem was not independently verified.
The review covers the upstream interfaces only and makes no assessment of unrelated upstream conclusions or external source proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2963 v1 statement](../../claims/Yin_C_A2963_v1.md#statement) | All hypotheses, estimates (1)–(4), extensions and constant dependencies. |
| [Finding](#finding) | [C2963 v1 argument](../../claims/Yin_C_A2963_v1.md#argument) | Entire proof, including both cited interfaces, rank, independent phases and rectangular normalization. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Comparison of scope with the two determinant questions only. |
| [Finding](#finding) | [C2439 v1 statement](../../claims/Yin_C_A2439_v1.md#testing-a-word-by-matrix-limits) | Single-scale tracial test and costs. |
| [Finding](#finding) | [C2439 v1 argument](../../claims/Yin_C_A2439_v1.md#argument) | Applicability of amplification, product estimates, phases and interpolation. |
| [Finding](#finding) | [C1312 v1 tails](../../claims/Yin_C_A1312_v1.md#rows-columns-and-parts) | Trace and positive log-tail conventions. |
| [Finding](#finding) | [C1312 v1 argument](../../claims/Yin_C_A1312_v1.md#comparing-without-a-change-of-scale) | Directed comparison (4) for the two shear products. |
| [Finding](#finding) | [C1192 v1 expansion](../../claims/Yin_C_A1192_v1.md#expansion-in-a-positive-direction) | Bounded rectangular case of (4) used in C1312. |
