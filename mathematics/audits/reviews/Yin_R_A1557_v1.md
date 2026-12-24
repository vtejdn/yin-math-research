---
author: Yin
---

# Negative logarithms under subgroup expectations and positive elimination

## Finding

On 2026-12-24T06:38 UTC I independently checked the full statement and argument of [C1597 v1 through its initial decision](../../claims/Yin_C_A1597_v1.md#decision-initial) for Yin.
I was an isolated agent outside proof development and received the fixed proposal, its mathematical prerequisites and applicable review instructions.
I saw no proposer discussion, defense or earlier finding on this proposal.
The support formulas and both estimates pass at the stated scope.

On each central cut the restriction of the right factor to its low spectral space is bounded.
Projecting its image onto the high spectral space of the left factor costs at most the latter dimension, and on the kernel of this projection the product is defined with the asserted bound.
This proves the product comparison including a contraction on either side by taking its threshold to be one.
For the positive sum, \(W^{1/2}\) and \(P\) have the same affiliated column image, so \(XX^\dagger=(YP)(YP)^\dagger\).
Multiplying \(X(W^\dagger)^{1/2}(YP)^\dagger=XX^\dagger\) by \(X^\dagger\) on the left verifies the factorization without a commutation assumption.
After dropping the leading projection for an upper bound, the strict upper tails of the last two factors at \(t^{-1/4}\) count precisely the positive spectrum below \(\sqrt t\) of \(W,T\), respectively.
The change of variables gives twice the costs at depth \(u/2\), proving (3) by monotonicity.

For elimination put \(v=W^{1/2}(x,0)^{\mathsf T}\).
If \(Ax=0\), then \(v^*v=x^*Ax=0\), hence \(v=0\) and \(D^*x=0\).
This gives the range condition on \(D\) and removes the free kernel term in the first block equation.
Consequently the image of \(JT\) is the stated intersection, whose projection is the meet since the image of an affiliated matrix is the column module of its range projection.
Multiplication of \(T=TJ^*W^\dagger JT\) on both sides by \(T^\dagger\) gives the claimed compression.
Reciprocation excludes zero even for singular \(A,T\).
Projection and truncation have the stated costs, and the power has cost \(\alpha J^-_{Z,u/\alpha}(W)\), giving the bound also for \(\alpha<1\) by the clipped scalar formula.

For bounded \(W\) a subgroup projection \(Q\) satisfies \(QUQ=0\) exactly when \(W^{1/2}Q=0\), equivalently \(PQ=0\), by faithfulness.
Thus C1596 applies to the regular expression \(P\) itself with \(l=mB\).
It gives the common support in (4), including when \(P=0\).
The copies fix \(Z\) and preserve trace, so pairing \(FVF\) against any central cut gives the pairing with \(FUF\).
Writing \(E=\mathbf1_{(0,2t)}(V)\), we have \(FpF=F\) and \(T_Z(FEF)=T_Z(EFE)\le T_Z(E)\).
This yields \(b_U(t)\le 2b_V(2t)\).
The shift costs at most \(2m\min(u,\log 2)\), and applying (3) to the average gives the factors \(4,4l\) in (5).
The scalar \(l^{-1/2}\) enters only this comparison.
The support average needs just the relative inverse of \(l\).

Expanding previous support expressions on each finite branch permits successive unrelated subgroups.
C1596 supplies the locally indicable quotients and the unchanged central kernel gap \(1/B\) needed for C1590 (4) on the whole identity.
Its [fixed logarithmic list](../../claims/Yin_C_A1588_v1.md#two-lists) uses [polynomial word matrices](../../claims/Yin_C_A1582_v1.md#finite-data).
Folding preserves every used word in the common \(N\) and therefore preserves its matrix's conditional law.
Extra used tests add nonnegative terms and finite multiplicities can be absorbed in \(C_0\).
Normality gives the scalar and infinite-depth assertions.
For \(N=1\) a test of rank \(r>0\) at Gaussian integers has a nonzero minor of order \(r\).
This minor is an entry of the exterior power of order \(r\), so the product of positive singular values is at least one and the positive logarithms control the negative ones.
The finite polynomial degree and coefficient bounds yield (2), including empty parameters and zero rank.
This gives the asserted fixed-construction consequence for locally indicable groups.

I found no missing source input.
I checked the cited decisions at the interfaces below and used the [recorded tracial affiliated calculus](../literature/AP18/readme.md#central-spectral-variables) underlying [the dimension comparison](../../claims/Yin_C_A1311_v1.md#elementary-comparisons-and-minimality).
This review accepts those prerequisites at their invoked scopes and makes no independent finding on their full proofs or on completion of A0006.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1597_v1.md#statement) | All four operations, support rules, conditional and scalar bounds at every depth and the Gaussian integer case. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1597_v1.md#argument) | Whole proof including unbounded factors, singular elimination, bounded expectations, recursion, folded tests and constants. |
| [Finding](#finding) | [C1596](../../claims/Yin_C_A1596_v1.md#decision-reviewed-finite-support-formulas) | Common support for the projection input, effective rule, invariant center and kernel gap for the copies. |
| [Finding](#finding) | [C1590](../../claims/Yin_C_A1590_v1.md#decision-reviewed-conditional-comparisons) | Exact gap comparison at full central support for regular expressions on both groups with computable lists. |
| [Finding](#finding) | [C1585](../../claims/Yin_C_A1585_v1.md#decision-reviewed-circle-defects) | Product tail comparison by bounded spectral restrictions. |
