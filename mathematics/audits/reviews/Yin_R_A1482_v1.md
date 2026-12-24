---
author: Yin
---
# Independent review of the degree bound for rectangular polynomials

## Finding

At 2026-12-24T00:52 UTC I find the full statement and argument of [C1523 v1](../../claims/Yin_C_A1523_v1.md#decision-initial) valid, including the signed pair application.
I reviewed the proposal through its initial decision in a separate agent context with no role in proof development.
I read the fixed proof and the mathematical inputs below without proposer discussion, defenses or prior review conclusions on this proposal.
I used C1522 through its initial decision only for the cited hypotheses, group application and section construction.

For (2), put \(pVq=J|pVq|\).
Factorization bounds the rank of \(pVq\) below by \(r\), and each of \(p,q\) has trace \(r\).
Faithfulness thus gives \(J^*J=q\) and \(JJ^*=p\), even in a nonfactor.
On the initial space \(q\) one has
\[
       XY=UJ\,(J^*|X|J)\,|pVq|\,|Y|.
\]
The leading isometry preserves singular values there, and the remaining product has full rank on \(q\).
For \(r>0\), normalize the corner trace by \(r\), apply determinant multiplicativity and restore the factor \(r\).
The middle contraction contributes at most zero to the logarithm.
All positive logarithmic parts are finite, so this also proves the inequality when a determinant vanishes.
For \(r=0\) the omitted integrals vanish.
Every consecutive subproduct in the proposed iteration has rank at least that of the whole product and at most that of any one of its factors.

The finite scalar lower bounds exclude atoms, including at the test centers.
By conditioning on successive coordinates, each product law gives zero mass to proper polynomial zero sets.
Thus C1512 gives rank \(\rho\) at \(T\), at \(u\) and at the normal model, including the almost everywhere scalar equality.
Rank zero settles both conclusions directly.
For positive rank the central coordinates compressed to \(e\) commute with the coefficients of \(D_m\).
Since \(P^\sharp(u^*)=A^*\), the evaluation is \(A^*(AA^*)^m A A^*V=|A|^{2m+3}\) on \(e\).
The universal upper bound on substitution ranks in C1512 therefore forces scalar maximum \(\rho\) in the inherited trace.
This use of dependent coordinates requires no diffuseness of their joint law.

For the directional test the two normal tuples are independent, with the second set of test points conjugated and the same weights and costs.
The \(2b\) fresh Haar coordinates and the original \(b\) give Gaussian integral sections over \(H\times\mathbb Z^{3b}\) in every direction, including directions with zero components.
Iteration of C1515 and the two real blocks of C1518 give nonnegative omitted logarithms for the rectangular sections.
For any such section \(S\) of \(B_m\), writing \(V_n\) for the diagonal copies of \(V\), one has \(SV_nV_n^*S^*=SS^*\) since \(S\) has right support bounded by the diagonal copies of \(f\).
This proves the required comparison without any integrality assumption on \(V\).
The two degree bounds add to \((2m+1)d_i\) for each pair, also when \(d_i=0\).
With trace \(\rho\) and lower bound zero, C1521 gives (3).

The finite full logarithm in (3) forces rank \(\rho\) on the corner, hence also for the rectangular product by the same support identity.
The \(m\) adjoint factors have the positive singular law of \(P(Z)\) by conjugation of the second law, giving \(2m+1\) identical contributions together with the other \(m+1\) factors.
Boundedness above and (3) exclude divergent negative parts on the right of the product estimate.
Only \(2\mathcal P(A)/(2m+1)\) remains as an error after division, and it tends to zero.
The normal model integrates the scalar singular laws, so the rank equality already checked permits the final comparison in C1521 (2).
For the signed pairs, C1517 gives cost \(\log 2\) at Gaussian integer points under the stated group hypotheses.
The coordinate projections in separate tensor positions have meet of product trace by C1510 (1), giving the required product law.
Right coset decomposition preserves the singular laws under ambient inclusion.

I found no missing source input at this scope.
I used the recorded inspection of Haagerup and Schultz, Proposition 2.5, for multiplicativity on bounded elements, including zero determinant.
I checked the cited interfaces without reauditing that source proof or the full prerequisite chains.
This finding covers C1523 alone and makes no Task completion assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1523 statement](../../claims/Yin_C_A1523_v1.md#statement) | All hypotheses, rank and omitted logarithm conclusions, including independent signed pairs. |
| [Finding](#finding) | [C1523 argument](../../claims/Yin_C_A1523_v1.md#argument) | Whole proof from the equal-rank product estimate through the corner test, limit and transfer. |
| [Finding](#finding) | [C1522 initial](../../claims/Yin_C_A1522_v1.md#decision-initial) | Scalar tests (1), comparison with (4), group inputs and integral section construction only. |
| [Finding](#finding) | [C1512](../../claims/Yin_C_A1512_v1.md#decision-reviewed-tensor-ranks) | Diffuse tensor and scalar ranks and universal upper bound for the correlated corner substitution. |
| [Finding](#finding) | [C1515](../../claims/Yin_C_A1515_v1.md#decision-reviewed-square-test) | Permanence under adjoining a central infinite cyclic factor. |
| [Finding](#finding) | [C1518](../../claims/Yin_C_A1518_v1.md#decision-reviewed-signed-polynomials) | Gaussian integer blocks and zero padding. |
| [Finding](#finding) | [C1521](../../claims/Yin_C_A1521_v1.md#decision-reviewed-directional-sections) | Directional test (3)–(5) with inherited trace and comparison (2) at equal ranks. |
| [Finding](#finding) | [C1517](../../claims/Yin_C_A1517_v1.md#decision-reviewed-signed-points) | Signed pair marginal tests and the required hypotheses on the groups. |
| [Finding](#finding) | [C1510](../../claims/Yin_C_A1510_v1.md#decision-reviewed-joint-flags) | Coordinate projections and meets for the product law in the group application. |
| [Finding](#finding) | [HS07 U001](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Determinant multiplicativity in the normalized support corner, allowing zero determinant. |
