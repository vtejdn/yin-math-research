---
author: Yin
---
# A shift denominator contradicts the averaged logarithm bound in C1561

## Finding

At 2026-12-24T03:15 UTC I independently inspected the full statement and argument of [C1561 v1](../../claims/Yin_C_A1561_v1.md#decision-initial) through the initial decision of 2026-12-24T03:13 UTC.
I worked in a separate agent context and took no part in developing the proof.
I received the fixed proposal and its mathematical prerequisites without proposer discussions, defenses or prior findings on the proposal.
I formed the counterexample from the definitions before consulting the reviews of the prerequisites.

The weight assertions in (1) and the rank comparison (2) pass.
The full rank inequality (3) is false, even in size one over the base field.

### Counterexample

Take \(K=\mathbb Q(i)\), \(G=\Lambda\) with the identity quotient, \(u=X_0\) and
\[
                         Z=[(1-2v)^{-1}].
\]
The group is torsion-free since both the shift quotient and the abelian kernel are torsion-free.
The entry has the required order with \(f=1\).
The shift is unitary and \(|1-2z|\ge1\) on the unit circle, so the analytic inverse is bounded and the matrix has rank one.
In the series ring the same rational expression is \(\sum_{j\ge0}2^j v^j\), with first coefficient \(1\).
Consequently \(b_K(\overline Z)=0\).
The regular trace gives \(v\) Haar law since every nonzero power has trace zero.
By the [scalar circle formula](../../claims/Yin_C_A1519_v1.md#circular-means),
\[
              \ell_G(Z)=-m(1-2z)=-\log 2<0.
\]
This disproves (3) with \(d=1\).

The failed step is the equality of costs in the first paragraph of [the size three comparison](../../claims/Yin_C_A1561_v1.md#the-comparison-in-size-three).
For a right denominator \(q(v)=\sum_{j\ge h}a_j v^j\) with \(a_h\ne0\), its formal cost per diagonal entry is \(\beta_K(a_h)\), while its averaged analytic cost is \(d^{-1}\sum_\sigma m(\sigma q)\).
The one-coordinate formula in (1) applies to \(X_j\) in the coefficient field.
The shift \(v\) indexes the degrees of the series, so that formula gives no equality for these two costs.
In the example clearing the denominator produces the identity and loses precisely \(\log 2\).

### Weight and averaged coefficient estimates

Clearing indeterminate denominators preserves linear independence of a scalar basis by coefficient comparison.
The power basis calculation in C516 thus gives the product of the embeddings as the norm over the rational function field, using only finitely many indeterminates at a time.
Each embedding repeats with multiplicity equal to the further extension degree, canceled by the normalization.
Shift invariance passes through the norm, so the shifted first coefficient product gives the homomorphism required by C1554.
Elimination over the initial division ring remains valid after extension, and the same constant term argument applies.
For a single \(X_j\), taking the circle mean of the norm adds the conjugate means, including for rational fractions.

After removing all factors in \(x\) alone, expand in monomials of the other variables.
The coefficients in \(K[x^{\pm1}]\) have unit gcd.
Their Bézout identity persists under each embedding, excluding every nonunit linear factor in \(x\) from the conjugate product over \(\mathbb C\).
The lowest degree in the norm comes uniquely from taking the lowest term in each conjugate.
Thus C1555 (3) applies to this norm and yields (4).
In the row or column calculation the remainder determinant stays zero and the first nonzero coefficient determinant retains its index under every embedding.
In the ordered scalar calculation the first nonzero coefficient of the residual polynomial also retains its index.
These facts justify averaging both inductions with (4), including the exact circle costs for rational functions of the individual coordinates.

### Ranks and terminal matrices

The separate denominators are units on both sides of the rank comparison, and identity padding adds the same rank on each side.
For the cleared square the two coefficient ranks and the successive kernel and leading row choices of C1556 use minors over the coefficient field or its rational function fields.
Proportionality of coefficient lists detects the constant ratios, so the common line and the first differing degree are preserved by every embedding.
If every degree agrees in constants, the normalized initial entry one allows specialization outside the finitely many coefficient poles without introducing any further exceptional values in the formal division.
This gives the same zero rectangle test in each embedding.
C1556 applies also to \(\Lambda\) itself, and C567 identifies its complex analytic and series ranks since the kernel is torsion-free abelian and the shift quotient is ordered cyclic.
Elimination over \(D_K\) retains rank under the embedding into complex series, giving (2) in all cases.

For the cleared full square the operations of C1556 use rational matrices in \(u\), constant changes, shift powers, permutations and shears.
Their averaged and formal costs agree.
The conjugates \(v^{-j}uv^j\) for distinct indices \(j\) have independent heights by projection to the base coordinates.
The first terminal determinant therefore admits the row estimate with any repeated coordinate placed last.
In the other case right multiplication by \(p_2(u)\) restores the pivot cost and leaves \(D_3p_2(u)-D_2p_3(u)\) in the required order on three distinct coordinates.
The ordered scalar estimate applies, and the invertible commuting constant matrix gives the formal weight in both cases.
The height zero argument hence checks for the cleared matrix.
The obstruction occurs when passing back to the original rational shift dependence.

### Source scope

I checked the cited interfaces against the fixed arguments and used the prerequisite findings [R459](Yin_R_A0459_v1.md#finding), [R512](Yin_R_A0512_v1.md#finding), [R1513](Yin_R_A1513_v1.md#finding), [R1514](Yin_R_A1514_v1.md#finding) and [R1515](Yin_R_A1515_v1.md#finding) only within the scopes below.
I found no missing source identification for those inputs.
No cited input supplies the disputed shift cost equality.
I did not recheck the original publications or assess Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1561 proposal](../../claims/Yin_C_A1561_v1.md#decision-initial) | The initial decision of 2026-12-24T03:13 UTC and its five declared dependencies at the scopes below. |
| [Finding](#finding) | [C1561 statement](../../claims/Yin_C_A1561_v1.md#statement) | All hypotheses, the weight properties and all ranks through size three, with a full rank counterexample to (3). |
| [Finding](#finding) | [C1561 argument](../../claims/Yin_C_A1561_v1.md#argument) | Whole argument including (4), both averaged inductions, embedding tests, clearing and both terminal computations. The right denominator cost equality fails. |
| [Finding](#finding) | [C516](../../claims/Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Simultaneous splitting of scalar multiplication by evaluation on the power basis. |
| [Finding](#finding) | [C567](../../claims/Yin_C_A0567_v1.md#decision-reviewed-quotient-divisibility) | Regular and series ranks for the shifted abelian group over the complex numbers. |
| [Finding](#finding) | [C1554](../../claims/Yin_C_A1554_v1.md#decision-reviewed-first-weight) | Coordinate weight, shifted coefficient multiplication, pivot independence and invertible constant term. |
| [Finding](#finding) | [C1555](../../claims/Yin_C_A1555_v1.md#decision-reviewed-factor-costs) | Coefficient inequality, division and rank of the remainder, and ordered scalar rational induction. |
| [Finding](#finding) | [C1556](../../claims/Yin_C_A1556_v1.md#decision-reviewed-ordered-three) | Rank tests, choice of operations over the coefficient field, height zero matrices and costs on Laurent polynomial input. |
| [Finding](#finding) | [C1519](../../claims/Yin_C_A1519_v1.md#circular-means) | Circle mean for the linear factor in the counterexample. |
