---
author: Yin
---
# Rank and logarithmic determinant of ordered matrices of size three

## Finding

At 2026-12-24T02:57 UTC I independently checked the full statement and argument of [C1556 v1 through its initial decision](../../claims/Yin_C_A1556_v1.md#decision-initial) dated 2026-12-24T02:56 UTC.
I worked in an isolated agent context and took no part in developing the proof.
I received the fixed proposal and consulted its mathematical prerequisites at their invoked scope, without proposer discussions, defenses or prior findings on this submission.
The rank criterion in both directions, the finiteness assertion and the Gaussian integer bound all pass.

### Rank and preparation

The shift and coordinate sum give the two characters of C1550, and distinct coordinates distinguish \(u^k\) from \(v^{-j}u^kv^j\) for \(kj\ne0\).
Thus C1550 covers \(r\le2\), including the empty positive integral at zero, and provides an injective two by two submatrix when \(r=3\).
If the whole matrix has rank two, both positive singular distributions have mass two under the summed trace.
The two coordinate contractions decrease the singular tails, so comparison of decreasing rearrangements on that same interval transfers the finite lower bound and its arithmetic sign.

Separate denominators on the left and right clear any zero block of \(LQR\) without moving a power of \(v\) past a power of \(u\).
The one-variable changes are affiliated units and preserve rank by the [support calculation](../../claims/Yin_C_A1548_v1.md#eliminating-a-column-and-a-row).
The remaining row and column each contribute at most one to rank.
Conversely, a nonzero commuting determinant excludes both a deficient coefficient rank and a transformed zero block.

With both coefficient ranks three, every preparatory column change preserves the left relations over \(\mathbb C(a)\) and acts invertibly on the vertical stack over \(\mathbb C(b)\).
The same three rows of that stack can be retained for the minor throughout, counting absent coefficients as zero.
Its order decreases by one per division and stays nonnegative.
The filtration of the three-dimensional row space then gives independent leading vectors at each fixed order since the coefficient map there has the next filtration space as kernel.
An invertible left change preserves the common constant kernel at order zero, now trivial.

### Coincident leading directions

At distinct orders the quotient coordinates give independent variables and successive heights in any chosen order.
If the leading determinant is nonzero, at most one coordinate occurs in multiple rows, so the rational row case of C1555 (1) applies with that coordinate last.
Three rows at zero already have nonzero determinant.
With two rows at zero and vanishing determinant, each constant coefficient vector of the cleared third row lies in their plane by expansion in the third row's variable.
Two independent such vectors would make that plane constant and supply a forbidden constant kernel.
Hence the vectors span exactly one line.
After making it the first coordinate, dependence of the remaining pair \(p_2,p_3\) over constants would again give a constant kernel.

When a single row starts at zero, its three leading entries remain independent over the field of the other variables, by clearing denominators and comparing coefficients in those variables.
Vanishing of the leading determinant then forces every two-column minor of the other leading rows to vanish.
Equal orders would contradict their independence, and at different orders their common component ratios belong to the intersection of two separate rational function fields, hence are constant.
This proves (3) in both cases by changes over the coefficient field, including \(\mathbb Q(i)\) for arithmetic data.

### Ratios and the last shift

After removal of the starting power, the first entry of each normalized row has constant one.
Consequently one specialization away from the finitely many coefficient poles commutes with the entire recursion for its reciprocal.
If both ratio pairs coincide with a series over the constants, this gives rational functions of \(b\) alone and the required invertible column shear before any left shifts.

Otherwise subtraction of the common truncation leaves at relative degree \(l\) exactly the two indicated coefficient pairs.
In the left shear the discrepancy at each degree determines the multiplier there since multiplication by the leading first entry is the identity.
No positive degree of the multiplier contributes to the last two components through \(l\).
The last shift conjugates their difference by \(v^{-l}\) on the left and \(v^l\) on the right, giving indices \(k+l,j+l\).
They differ from each other and from zero even when \(j=0\).
Equality of the pair at these independent coordinates would force the same constant pair, so (3) gives a nonzero determinant in (4).

As a boundary check, take rows \((a^2,1,a)\), \(b^j(1,ab,0)\), \(b^k(1,ab,0)\) for \(0\le j<k\).
Both coefficient ranks are three, and the commuting determinant vanishes.
The identical nonconstant ratio coefficients give \(D_2=u_{k+1}-u_{j+1}\) and \(D_3=0\), so the last scalar is a difference of distinct group elements times a unit.
Replacing \(ab\) by \(b\) in both rows instead gives the constant-coefficient series and a zero block.

The Schur complement after the unit row is eliminated uses \(p_2(u)\) as the next pivot.
Right multiplication of the final pivot by \(p_2(u)\) restores its cost and gives \(D_3p_2(u)-D_2p_3(u)\) because the two \(p\) entries commute.
This keeps both \(D\) entries on the left as required for C1555 (2), with either unused variable contributing a factor one in each summand.

### Logarithms and sources

The shift splits the group over its height kernel.
All transformed coefficients lie in the logarithmic ring of that kernel after the powers of \(v\) are collected.
Changing the side of those powers in the formal calculation conjugates coefficients and fixes the degree zero matrix.
The shears are finite expressions in both calculations, so the comparison requires no map on general affiliated inverses.
For an invertible rational matrix in one infinite order generator, clearing a common scalar denominator reduces the full logarithm to the [circle mean](../../claims/Yin_C_A1519_v1.md#circular-means) of the cleared determinant minus the denominator cost once per row.
This equals the formal weight for arithmetic changes, and all other elementary costs agree.

Write \(c\) for the total change and \(\overline Z\) for the original image in the formal calculation.
In each successful branch C513 gives \(\ell(Z)+c\ge\ell(N)>-\infty\), hence injectivity and \(\mathcal P(Z)=\ell(Z)\).
For arithmetic input the invertible constant term gives formal invertibility first at the end and then at the start by reversing the changes.
Thus \(\ell(N)\ge\beta(\det N_{\rm c})=b(\overline Z)+c\), and C1554 (3) applies to the original Gaussian integral image.

I used the existing checks of [C1550](Yin_R_A1509_v1.md#finding), [C513](Yin_R_A0456_v1.md#logarithms-and-the-polynomial-inequality), [C1554](Yin_R_A1513_v1.md#finding) and [C1555](Yin_R_A1514_v1.md#finding) at the interfaces below, including the [affiliated logarithm source inspection](../literature/HS07/Yin_U001.md#affiliated-logarithms).
I found no missing source input at this scope.
This review does not re-audit the underlying publications or assess Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1556_v1.md#statement) | All ranks, both directions of the zero block criterion, the determinant implication and both positive-spectrum bounds. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1556_v1.md#argument) | Whole proof including both repeated direction cases, the formal ratios, finite left shear, ordered scalar and cost cancellation. |
| [Finding](#finding) | [C1550](../../claims/Yin_C_A1550_v1.md#decision-reviewed-ordered-rank-two) | Group hypotheses, lower ranks, singular comparison and column preparation. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithmic units, shears, summed trace and height zero inequality. |
| [Finding](#finding) | [C1554](../../claims/Yin_C_A1554_v1.md#decision-reviewed-first-weight) | Shift convention, elementary costs, invertible constant term and Gaussian integral bound. |
| [Finding](#finding) | [C1555](../../claims/Yin_C_A1555_v1.md#decision-reviewed-factor-costs) | Successive heights for rational rows and for the ordered scalar, including both weight inequalities. |
