---
author: Yin
---
# Sixteen translates and the rank of the coefficient matrix

## Finding

At 2026-12-24T02:43 UTC I independently reviewed [C1552 v1 through its initial decision](../../claims/Yin_C_A1552_v1.md#decision-initial) of 2026-12-24T02:40 UTC for Yin.
I was the isolated reviewing agent and took no part in developing this proof.
I read the submission, then the mathematical prerequisites and their recorded checks at the invoked scopes, without proposer discussions, defenses or prior findings on this submission.
The full statement and argument pass.

### Two uses of the identity pivots

For rectangular \(X,Y\) of compatible sizes the block matrix with diagonal identities and upper and lower blocks \(X,-Y\) reduces by bounded shears to either \(I+XY\) or \(I+YX\) together with an identity.
The shears induce isomorphisms of kernels and have full logarithm zero by C513.
Thus the two nullities and the two full logarithms agree, including at \(-\infty\), because the trace is summed over coordinates.
The same reductions give equality of ordinary determinants over the commuting Laurent ring.

For Gaussian integer \(A\), clearing each successive pivot column by Euclidean row operations gives \(EA=\binom{R}{0}\) with \(E\) unimodular and exactly \(h\) nonzero rows.
Taking the first \(h\) columns of \(E^{-1}\) as \(L\) gives the required integral factorization without dividing by the pivots.
With \(X=L,\ Y=RD\), the smaller matrix \(I_h+RDL\) has only ordered terms since both outside factors of \(D\) are constant.
Any dependence of its horizontal rows over \(\mathbb C(a)\) or vertical columns over \(\mathbb C(d)\) would persist in its commuting specialization over \(\mathbb C(a,d)\), contradicting determinant one.
The heights and noncommutation are precisely those in C1550, so its lower rank bound gives nullity at most \(h-\min(h,2)\).
Through rank two the compressed matrix is injective, so the positive-spectrum estimate there applies to the full logarithm as well.
At \(h=0\) the original matrix is the identity.

Subtracting \(W(a,1)+W(1,d)-W(1,1)\) from \(W(a,d)\) leaves exactly the mixed products in the argument by C1551.
For example \(a^{-2}-1=-(a^{-2}+a^{-1})(a-1)\), whereas \(a^2-1=(1+a)(a-1)\).
The same expansion in \(d\) puts the smaller powers on the right of \(d-1\).
Thus the ordered evaluation stays within the allowed range of translates and uses at most four terms per unit of absolute integral coefficient sum.
Row \(l\) of \(JC\) equals row \(q_l\) of \(C\), with entries \(t_s\) precisely at indices \(s\) satisfying \(p_s=q_l\).
This gives the row condition even for repeated terms and empty rows.
The pivots with \(X=J,\ Y=CD\) preserve the commuting determinant, nullity and full logarithm.
An empty sum gives identity matrices on both sides, so taking \(n=1,\ A=0\) retains all three quantities.

### Rank and logarithm quantifiers

For a rectangular input \(B\), the kernel of \(B^*B\) equals that of \(B\), and rank equals the column count minus nullity.
Right cosets preserve the regular spectral measure on passage to the support subgroup.
In the finitely presented case one can keep the entire original group.
C560 at \(t=2\) preserves the square nullity and gives identity augmentation, with the displayed factor two, finite error and coefficient bound.
The product with the lifted triangle group preserves torsion-freeness and finite presentation, and C1551 supplies the required pair with both generator conditions.
Thus the integer test recovers all the asserted ranks, and integer ranks imply the test by subtraction.

For injective integral inputs every intermediate kernel has zero dimension, hence vanishes by faithfulness.
Only here does the preservation of full logarithms yield (2) for the integral omitting zero.
Individual finiteness thus holds on the injective Gram matrices required in C1397 part 1 at subgroup order one, which covers singular inputs as well in each presentation class.
The converse is restriction.

For uniformity C1397 part 3 applies without a rank assumption, since failure of the rank condition itself gives a divergent injective witness on the group \(U\) of C413.
In the other case the infima agree at the same size and norm bounds.
For \(T\) on the product, the total absolute sum away from the identity is at most \(q\).
Those coefficients alone determine the expansion in differences of group elements from one.
Thus both the number of additional generators and the sum of word lengths with multiplicities are at most \(q\).
This gives \(N\le M\) even in the empty case, and \(n\le4(M+16M^3)\).
The resulting finitely presented pair group embeds in \(U\), preserving its regular trace on subgroup matrices.
Subtracting the upper bound for \(e\) from the lower bound for \(\mathcal P(P)\) and dividing by two gives exactly the asserted bound, uniformly over all sizes through \(k\) and norms through \(r\).
Conversely each diagonal difference has coefficient sum at most four, giving the stated \(n+4n^2\) bound.
For fixed \(n\) there are also only finitely many signed test templates, and each fixed integral word template has bounded coefficient sum upon substitution.
The transfer gives an explicit bound given a test bound \(F\).
The low ranks can be omitted from both tests since they have zero nullity and, in the signed case, nonnegative logarithm.

### Source scope

I found the source coverage adequate.
I used the [Gaussian division and gcd check](Yin_R_A1509_v1.md#source-check), [encoding and subgroup checks](Yin_R_A1510_v1.md#source-scope), [summed determinant conventions](../literature/HS07/Yin_U001.md#affiliated-logarithms), [lifted triangle presentation](../literature/Mil75/Yin_U001.md#lifted-triangle-presentation), [universal group construction](../literature/Chi14/readme.md#yin) and [uniform reduction check](Yin_R_A1352_v1.md#the-universal-group) at the scopes used above.
I checked the interfaces of the fixed prerequisites without a fresh audit of their entire dependency chains or the external originals.
This finding concerns the reductions and leaves the underlying global questions open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1552_v1.md#statement) | All three parts, the low rank restriction, both presentation classes and the uniform test on embedded pairs. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1552_v1.md#argument) | Whole argument including both identity pivots, arithmetic factorization, signed expansion, trace conventions, all bounds and converse implications. |
| [Finding](#finding) | [C1550](../../claims/Yin_C_A1550_v1.md#decision-reviewed-ordered-rank-two) | Ordered rank bounds, Euclidean operations and the two logarithm conclusions through rank two. |
| [Finding](#finding) | [C1551](../../claims/Yin_C_A1551_v1.md#decision-reviewed-fixed-exponents) | Pair group hypotheses, presentation, coordinate identities, ordered evaluation, trace invariants and bounds with repeated units. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Subgroup traces and full logarithms under bounded block shears, including singular matrices. |
| [Finding](#finding) | [C560](../../claims/Yin_C_A0560_v1.md#decision-reviewed-identity-augmentation) | Product group and (1) at \(t=2\), including integrality, nullity, finite error and coefficient norm. |
| [Finding](#finding) | [C1397](../../claims/Yin_C_A1397_v1.md#decision-reviewed-injective-reduction) | Part 1 for the trivial subgroup in each presentation class and part 3 for the unconditional uniform test on \(U\). |
| [Finding](#finding) | [C413](../../claims/Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | A fixed finitely presented torsion-free group containing all finitely presented torsion-free groups. |
