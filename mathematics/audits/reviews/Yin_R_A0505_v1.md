---
author: Yin
---

# Independent review of the identity augmentation and the transfer of lower bounds

## Finding

At 2026-12-14T04:55 UTC I reviewed for Yin the entire [open candidate C560 v1](../../claims/Yin_C_A0560_v1.md#decision-initial) dated 2026-12-14T04:51 UTC.
The unfiltered Git blob was `4608cffc11615f1ecca8bbb9f4d42e74d4609a0d`.
I worked in a separate agent context and had no part in developing the proof.
I received the candidate locator and hash, the scope and the review instructions without the proposer's reasoning or defenses.
I formed my findings from the candidate, the three contracts and the mathematical inputs before consulting any earlier project reviews or sample finding.
I checked the relevant arguments directly and used no earlier verdict as a premise.

**The proof establishes the full statement**, including (1) with \(C=80\), preservation of bounded invertibility in the stated direction and the equivalences over both group classes.
The tests allow enlargement of the group and matrix size.
This finding concerns the reduction alone and makes no decision on the three Tasks.

### The group and the rank

I checked the [1975 chapter of Milnor](../../literature/pdf/Mil75.pdf#page=12), pp. 179, 182 and 185–189, against the cited source unit.
The reciprocal sum is \(41/42\), so the hyperbolic case applies.
In Lemma 3.1 the rotation circle induces an isomorphism on fundamental groups by contractibility of the plane.
The product of the three lifted rotations stays in the discrete kernel as the triangle shrinks, giving one full turn in the indicated order.
The quotient presentation in Corollary 2.5 and the infinite order of the turn identify the abstract extension with the full lift.
I accept this input after checking the hyperbolic argument and the statement of the quotient presentation.
I did not rederive the latter from the reflection group.

The line action used in C194 works here independently of its later restrictions on the third parameter.
Lifting products of paths gives composition of the lifts by uniqueness.
The boundary action detects the projected isometry, and a nonzero power of the full turn translates the line nontrivially.
An increasing map moving a point has strictly monotone iterates there, which excludes torsion.
In particular \(a^2=c\) gives infinite order.

From \(abz_0=a^2\) one gets \(z_0=b^{-1}a\) and \(z=bz_0b^{-1}\).
The identity \(zb=a\) gives the ordered difference in the second row, so the two entries of the column product are \(a^2-b^3\) and \(b^3-z^7\).
The exponent rows have determinant \(20-21=-1\), proving perfection and giving the stated integral inverse.
On the right cosets of \(\langle a\rangle\) both \(a-1\) and \(1+a\) are injective since each circle multiplier has a single zero.
By polar decomposition the closure of the image of the annihilated column has dimension one, while the first input coordinate of \(W_0\) already gives rank one.
Thus \(W_0,W,S\) all have rank one.
The row estimates give \(17\cdot5+5\cdot17=170\) for \(W\) and \(170^2<2^{16}\) for \(S\).
In fact the sum trace of \(S\) is the sum of squared coefficients of \(W\), at least two by integrality and identity augmentation, so \(S\) cannot be a projection.

### Positive spectral mass and the error

For \(x>0\) embed the \([x,\infty)\) spectral space of \(|1+a|\) in the first input coordinate.
Every nonzero vector there has output under \(W_0\) of norm at least \(x\) times its norm, so this space meets the \([0,x)\) space of \(|W_0|\) trivially.
Projection onto the complementary space is consequently injective there, giving the dimension comparison of C509 without any division ring assumption.
Both positive spectral measures have mass one, so integration of the lower truncated logarithm gives \(\mathcal P(W_0)\ge\mathcal P(1+a)\) in the limit.
The simple zeros give integrability, and rotation and squaring of circle measure give twice the same integral equal to itself, hence zero.
Applying the same comparison to \(W^*W\ge W_0^*W_0/22^2\) gives \(\mathcal P(S)\ge-2\log22\).

The product trace on the support of \(S_t\) has mass \(1^m=1\).
There the logarithm of the product is the sum of \(m\) integrable logarithms, proving (3) together with \(2^{16m}=t^{16}\).
In (4) the added square has selfadjoint root \(I_k\otimes S_t(I_t-S_t)\).
All operations preserve integrality, and killing the added group sends \(S_t\) to \(I_t\), hence \(F,T\) to \(I_{kt}\).
The coefficient norm dominates the operator norm and is submultiplicative.
Since \(\|I_t-S_t\|_{\ell^1}\le2t^{16}\), the two terms in \(T\) cost at most \(4L^2t^{32}\) and \(4kt^{64}\), respectively, with \(k\le L^2\).

On the kernel of \(S_t\) the trace factor is \(t-1\), including for the zero atom of \(A^*A\).
This gives the claimed spectral measure there and doubles the logarithm on the positive spectrum of \(|A|\).
On the support, the deviation of \((1-\lambda)A+\lambda I_k\) from \(I_k\) is at most \(|1-\lambda|L\).
In the inner interval \(\lambda\le3/2\) gives \(\lambda^2/(9L^2)\le1/4\), and at or beyond its boundary the added square alone gives \(\lambda^2/(4L^2)\).
The upper estimate follows also pointwise from \(0\le\lambda\le t^{16}\).
Thus (5) rules out any further kernel, even when zero is a limit point of positive spectrum.
For boundedly invertible \(A\), norm continuity at zero supplies the uniform lower bound near zero and (5) supplies it away from zero.

The tensor trace identity extends from polynomials to bounded Borel tests by equality of the finite spectral measures on a compact interval.
Subtracting the truncated logarithm from a constant upper bound permits monotone convergence.
The integral on the support is finite since the lower estimate integrates to \(2km\mathcal P(S)-k\log(9L^2)\).
In particular \(-e(A,t)\le k(20\log t+4\log 2+2\log L)\), using \(22<2^5\).
The upper bound is \(k(3\log 2+64\log t+2\log L)\), so both fit (1).
For \(A=0\) the first summand contributes zero to the omitted-zero logarithm.
For \(\mathcal P_G(A)=-\infty\) the finite second contribution leaves the value \(-\infty\).

### Scope of the tests

Every finite subgroup of the product lies in the original factor, preserving the full set of orders.
Padding by rows changes no nullity and padding by columns adds their number, preserving membership in each stated lattice.
At \(t=2\) the construction preserves the nullity of the resulting square matrix, and faithfulness of the trace gives the equivalence of injectivity for square inputs.

Solving (1) at \(t=2\) gives (6) with the error divided by two.
The maximum over smaller integer norms is finite, and the same product \(G\times\Gamma\) serves for every matrix over a fixed \(G\).
For fixed \(k\) the quadratic norm substitution also preserves a logarithmic bound in \(1+\|A\|_{\ell^1}\) for nonzero integral inputs, with the zero case immediate.
For a fixed template one can place the original letters before the new letters in each product defining \(F\) and then form the adjoint of the resulting word matrix.
The sum of squares and the augmentation identity hold on arbitrary markings without commutation between the two sets of letters.
The product markings generate \(G\times\Gamma\) and give exactly (4), with \(L\) bounded in terms of the original template.
For the injective test only these specializations of injective inputs need to be injective.
The reverse implications follow by restriction.
Finally the negative contribution of any fixed finite negative logarithm grows linearly in \(t-1\), dominating the logarithmic error along powers of two.
This proves the all-sizes nonnegativity test, including divergence by (1).

### Source coverage and limits

I found no missing substantive source input.
C465 supplies the relator precedent, while the rows and signs here were checked for this presentation.
C500's half-trace hypothesis plays no role.
Stable integral equivalence as in C506 preserves augmented nullity modulo each prime.
On the input \(2I_2\) the present operation changes that nullity modulo two from two to zero.
The proof gives neither a fixed-size compression nor a transfer restricted to the same group.
I did not review the other results of those Claims or the general conjectures.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Initial decision](../../claims/Yin_C_A0560_v1.md#decision-initial) | The inspected open candidate and its declared inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0560_v1.md#statement) | All hypotheses and conclusions, including (1), positivity, specialization, bounded inverse and every testing assertion. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0560_v1.md#argument) | Whole proof of (1)–(6), including rank, trace normalization, integrability, constants and quantifiers. |
| [Finding](#finding) | [Mil75](../literature/Mil75/Yin_U001.md#lifted-triangle-presentation) | Hyperbolic full lift, ordered relations and central generator in Lemma 3.1 at parameters \(2,3,7\). |
| [Finding](#finding) | [C509](../../claims/Yin_C_A0509_v1.md#stabilization-and-iteration) | Equal-rank submatrix comparison for the entry \(1+a\). |
| [Finding](#finding) | [C194](../../claims/Yin_C_A0194_v1.md#an-explicit-perfect-marking) | Faithfulness of the lifted boundary action and exclusion of torsion. |
| [Finding](#finding) | [C465](../../claims/Yin_C_A0465_v1.md#a-rank-one-matrix-with-augmentation-four-times-the-identity) | Relator and rank precedent only. |
| [Finding](#finding) | [C506](../../claims/Yin_C_A0506_v1.md#statement) | Comparison with integral stabilization and changes of basis. |
| [Finding](#finding) | [C500](../../claims/Yin_C_A0500_v1.md#statement) | Identification of the unused projection hypothesis. |
| [Finding](#finding) | [A0001](../../tasks/Yin_T_A0001_v1.md#contract) | Torsion-free class and rectangular complex nullity test. |
| [Finding](#finding) | [A0005](../../tasks/Yin_T_A0005_v1.md#contract) | Bounded finite subgroup orders and the denominator lattice. |
| [Finding](#finding) | [A0006](../../tasks/Yin_T_A0006_v2.md#contract) | Omitted-zero convention, individual, complexity and template quantifiers for each class. |
