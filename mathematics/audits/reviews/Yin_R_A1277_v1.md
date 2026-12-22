---
author: Yin
---

# Independent review of the ordered determinant classes in C1324

## Finding

At 2026-12-22T23:01 UTC I found the full [statement](../../claims/Yin_C_A1324_v1.md#statement) supported by the [argument](../../claims/Yin_C_A1324_v1.md#argument) in the [initial revision](../../claims/Yin_C_A1324_v1.md#decision-initial) of 2026-12-22T22:58 UTC.
I was the isolated reviewing agent for Yin and took no part in proof development.
For this initial review I read the fixed claim, the [A0006 contract](../../tasks/Yin_T_A0006_v2.md#contract) for scope and the necessary dependency passages, without proposer discussion, author defenses or previous findings on this claim.
Both (5) and (6) are under (4), with the further domain and invertibility conditions in (6).
The argument gives a conditional criterion and leaves existence of the required functional open.

### Algebraic comparison and partial domain

Condition (1) excludes positive characteristic and, by right normalization of a nonzero coordinate, isotropic columns in every size.
Thus a Gram matrix is invertible exactly when its factor has trivial right kernel.
In (7) the two eliminations give the classes of \(P+z^*z\) and of \(P\) plus the class of \(1+zP^{-1}z^*\).
The added scalar is one plus the squared length of \(YP^{-1}z^*\).
Iterating uses only the class preorder, so intermediate row additions need no individual values of \(\chi\).

The comparisons \(2^j\le q^k<2^{j+1}\) use rational ratios at least one, also when \(j<0\).
They put \([q]\) in \(V_b\) and squeeze its value to \(\log q\).
The sum estimate has remainder \((LX-KY)^*(LX-KY)/(KL)\).
Congruence gives the product estimate and the identity from [C1062](../../claims/Yin_C_A1062_v1.md#the-bounded-subalgebra-and-the-graph) gives the adjoint estimate after rational rescaling.
Bounds \(K,L\) for \(X,X^{-1}\) place \(X^*X\) between \(L^{-2}I\) and \(K^2I\).
Consequently all uses of \(m\) involve symmetric classes in \(V_b\), including products, inverses and block sums.
Taking adjoints reverses the order of factors, preserves elementary additions and sends each diagonal entry to its adjoint, as required in the abelianization.
In (8) the coefficient \(1-1/q<0\) gives the stated lower bound and congruence by the inverse gives the inverse bound.

### Slopes and integration

I checked the rational argument in place of importing the real parameter assumptions in [C1059](../../claims/Yin_C_A1059_v1.md#slopes-in-a-quadratic-background).
The relative error bound \(2stK^2<1/2\) gives the stated logarithmic error by (8).
Summing over \(k\) subdivisions gives an error at most \(2nsK^2(1-1/k)\) after division by \(s\).
A common subdivision therefore gives the Cauchy criterion and (9) with constants uniform on each bounded set.
The mixed product has error of order \(s^2\), giving additivity.
Conjugation by signs and permutations and block sums give the summed diagonal formula.
For a bounded positive \(P\), \((I+sP)^2\succeq I\) bounds the inverse, and halving the square class justifies evaluating \([I+sP]\) itself.

The single nonidentity value lies in \([0,1]\) by the unitary bound and the averages of distinct elements as in [C562](../../claims/Yin_C_A0562_v1.md#all-traces-on-finite-powers).
This applies to the pullback along the group ring map even with linear relations.
The test \(A=1-g\) distinguishes the two traces in (3) already at positive \(t\), since the regular Gram operator has positive spectral mass off zero and the augmentation vanishes.
Thus the coefficient is unique.

The identity for \(LB(LI-B)\) uses two positive congruences and gives \(B^2\preceq LB\).
Applied to \(I-(I+sP)/R\), it yields the claimed geometric bound throughout \([0,u]\).
After multiplication by \(P\), the inverse approximation error has bound \(K(1-1/R)^j\) in all three evaluations.
Thus (9) controls the slope error and (10) applies to each polynomial, without extending \(\chi\) by continuity.
The accumulated increment error is \(O_{n,K}(uh)\).
The scalar integrand \(\lambda/(1+s\lambda)\) is continuous and bounded by \(K\), giving (11) upon integration and (3) after adding \(n\log t\).

### Spectral limits and source checks

Under (4), the regular term for \(1-g\) is at most \(\log 5\) for \(t\le1\), forcing \(a=0\).
Infinite order makes every nonconstant Fourier moment vanish.
The Haar integral used in [C587](../../claims/Yin_C_A0587_v1.md#interpolation-with-one-infinite-cyclic-coordinate-at-every-site) through [C434](../../claims/Yin_C_A0434_v1.md#infinite-cyclic-coordinates-and-a-weak-isomorphism) agrees with [Luc22-U001](../literature/Luc22/Yin_U001.md#the-determinant-excludes-the-kernel).
I checked [Lück, arXiv:1901.00827v2, (1.1)–(1.2)](../../literature/pdf/Luc22.pdf#page=2) for \(1-z\), whose sole root has modulus one.
The integral is zero also after doubling for the Gram operator.

The kernel projection over \(D\) is selfadjoint and \(P=(I-p)P(I-p)\), including the extreme ranks.
Similarity gives the claimed multiplicities without requiring a bounded change of basis.
Dividing by \(\log t<0\) reverses the inequality.
For \(t\le e^{-1}\) the quotient of logarithms on \([0,K]\) lies between \(-\log(K+1)\) and one and tends to the zero indicator.
The resulting regular nullity is at least \(n-r\).
In (6) the finite lower bound excludes both an atom at zero and divergence of the negative part by monotone convergence after subtraction from a constant.
Faithfulness gives injectivity, and \(|A|^2=P\) then yields twice the omitted-zero logarithm.

I found the source coverage adequate at these uses.
I checked [C517](../../claims/Yin_C_A0517_v1.md#constant-matrices-and-row-operations) against [Cohn, §7.10, p. 494](../../literature/pdf/Coh06.pdf#page=518) and [pp. xvi–xvii](../../literature/pdf/Coh06.pdf#page=18) for skew fields, elementary matrices and permutation signs.
The characteristic excludes the exceptional general linear group there.
I checked [AP18](../literature/AP18/readme.md#central-spectral-variables) against [§2.2, pp. 31–34](../../literature/pdf/AP18.pdf#page=37) for bounded spectral calculus, projections and supports.
I accepted these external statements and the circle formula at their stated scopes without reauditing the original proofs.
This finding covers no Task completion decision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1324_v1.md#statement) | All hypotheses and conclusions (1)–(6), including both domain restrictions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1324_v1.md#argument) | Full proof, including (7)–(11), the two spectral limits and all declared inputs at their uses. |
