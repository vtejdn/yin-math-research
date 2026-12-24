---
author: Yin
---
# Four alternating powers and the square when \(X^3=0\)

## Finding

At 2026-12-24T03:13 UTC I independently checked the full statement and argument of [C1560 v1 at its initial decision](../../claims/Yin_C_A1560_v1.md#decision-initial).
I worked in a separate agent context and took no part in developing the proof.
I received the fixed submission and inspected the three cited mathematical inputs at their uses, without proposer discussion, defenses or prior findings on this submission.
The stated results pass.

Put \(K=\ker(G\to\mathbb Z)\) for the shift character on \(G=\langle u,v\rangle\).
Multiplication by \(v^{-d}\) on the left sends each word of height \(d=j+l\) to \(u_d^i u_l^k\).
Its exponent vector in the quotient determines this actual word because \(u_d\) comes first and at most one other index occurs.
This includes \(l=d\), when only the sum \(i+k\) matters, and \(k=0\), when the second index disappears.
Thus equal vectors combine with precisely their original coefficients and different vectors remain distinct.
In particular every lower shift height discarded in the proof really vanishes in the original group algebra.

For the first surviving height, the coordinate maps on \(K\) take the indicated \(u_h\) to the standard basis vectors.
With weights \(1,B,B^2,\ldots\) as in the proof, the first nonzero digit of a difference of exponent vectors has absolute value less than \(B\), so the weighted difference cannot vanish.
The character remains onto with the weight \(1\) even for a constant polynomial by including coordinate \(d\).
Translation by the inverse of the unique least word leaves a scalar \(c\ne0\) at zero.
Both surjections onto \(\mathbb Z\) split by choosing a lift of one, and positive homogeneous terms can be written with that lift on the right, by conjugating the kernel coefficient if needed.
Thus C513 (2) first makes the leading shift coefficient a logarithmic unit in \(K\), then bounds the full logarithm of \(v^{-d}T\) below by that of this coefficient.
The translations preserve the singular law and subgroup traces agree.
Boundedness controls the positive logarithm, so the finite lower bound excludes a kernel.
A nonzero collected Gaussian integer has modulus at least one.

For a selected entry \(E=P A I\), the coordinate projection \(P\) and inclusion \(I\) have vanishing strict upper tails at one.
Applying the product estimate of C1311 twice gives \(F_E(t)\le F_A(t)\) for \(t>0\).
Both positive spectral measures have mass one by injectivity of \(E\) and the rank assumption on \(A\).
Consequently their decreasing singular values compare on the same interval of length one, and integration of the logarithm truncated below followed by removal of the truncation gives \(\mathcal P(A)\ge\ell(E)\).

For the ordered three by three input, torsion-freeness and the specified shift quotient meet the hypotheses of C1556.
Its rank alternatives give integer rank, and \(X^3=0\) precludes injectivity.
The closure of the range of \(X^2\) lies in \(\overline{\operatorname{im}X}\cap\ker X\), so its dimension is at most \(\min(\rho(X),3-\rho(X))\le1\).
Every entry of \(X^2\) has the prescribed four powers by multiplication, with Gaussian integrality preserved when applicable.
A nonzero entry forces rank at least one by the same tail comparison, while the zero square has empty positive spectral measure.
This verifies the application.
For precision the introductory description of a nilpotent matrix should retain the explicit hypothesis \(X^3=0\) from the statement.
The argument uses \(\operatorname{im} X^2\subseteq\ker X\), and I draw no conclusion here from nilpotence of unspecified index.

The cited project results supply the needed interfaces.
I found no missing source for a further substantive step.
This inspection uses those established inputs at the scopes below and does not re-audit their underlying literature or establish completion of a wider task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1560_v1.md#statement) | All scalar, rank one and three by three conclusions, with the stated arithmetic and cube hypotheses. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1560_v1.md#argument) | Exact collection, both height bounds, singular value comparison, rank of the square and zero cases. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | [Logarithmic units and (2)](../../claims/Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) in the shift kernel and the whole group. |
| [Finding](#finding) | [C1311](../../claims/Yin_C_A1311_v1.md#decision-reviewed-coset-minimality) | [Product tails](../../claims/Yin_C_A1311_v1.md#elementary-comparisons-and-minimality) at threshold one for each coordinate contraction. |
| [Finding](#finding) | [C1556](../../claims/Yin_C_A1556_v1.md#decision-reviewed-ordered-three) | [Integer rank alternatives](../../claims/Yin_C_A1556_v1.md#statement) for the ordered input \(X\) in the torsion-free group with the specified quotient. |
