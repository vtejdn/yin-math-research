---
author: Yin
---
# Independent review of value descent along separated cosets

## Finding

At 2026-12-22T05:44 UTC I found that the [argument of C1240 v1](../../claims/Yin_C_A1240_v1.md#argument) establishes its [statement](../../claims/Yin_C_A1240_v1.md#statement).
I inspected Git blob `04b9d8e8a75988d2ede6a53436ea086c92b47d68`.
I read “all their nonzero values” after (2) as the values of the nonzero elements among \(y\) and the entries of \((A^{-1}b)y\).
An entry can be zero, in which case \(v(0)=\infty\) lies outside the value group.
This finding concerns the Claim alone.

I reviewed the proof for Yin in a separate agent context with no role in its development or repair.
I received the objective, fixed input, review scope and applicable rules without proposer discussion, defenses or prior verdicts.
I formed my initial findings from the mathematical text of C1240 and the relevant arguments of C1191 and C1238 before consulting the assessment tables and the reviews of those inputs.

### Independence in the residue and at each degree

The marking unitaries meet the tightness requirement of C1191, and their word traces give the canonical trace on \(kG\).
In the second alternative the residue map preserves this copy of \(kG\).
Each \(b_i\) is obtained from finitely many elements of \(H\) by arithmetic over \(k\) and inversions of nonzero elements in \(E_H\).
Replacing those inversions by relative inverses gives fixed regular formulas even at indices where the operands have kernels.
For \(v(b_i)\ge0\), C1191 gives tightness and the joint degree-zero limit, including zero residues for strictly positive values and negligible rank representatives of zero.

Writing \(T_j=\sum_i b_{i,j}^*b_{i,j}\), one has \(0\le a_j=(1+T_j)^{-1}\le1\) with full support and \(\sum_i B_{i,j}^*B_{i,j}=a_j-a_j^2\le1/4\).
This bounds all normalized coordinates even for unbounded \(b_{i,j}\).
The joint tight realization carries the polynomial identities \((1+T_j)a_j=a_j(1+T_j)=1\) and \(B_{i,j}=b_{i,j}a_j\) to the limit.
Thus \(a\) is invertible in the affiliated algebra and all products used for the trace norm are bounded.
The normalized sums \(\sum_i u_{i,j}B_{i,j}\) have uniformly bounded norm, so under the hypothesis of (5) convergence of their singular laws to the point mass at zero forces the squared trace norms to tend to zero.

After cyclic permutation the mixed term is the Fourier coefficient of \(B_{l,j}B_{i,j}^*\) at \(u_l^{-1}u_i\).
This product has a fixed regular formula on a finite list in \(H\) and a uniform norm bound.
Distinct left cosets put that word outside \(L(H)=H\), exactly the hypothesis for C1238 (7).
Only finitely many terms occur.
The diagonal terms therefore have sum tending to zero, and faithfulness gives \(B_i=0\) for each \(i\).
Right cancellation of \(a\) proves (5).

When the restricted valuation is trivial, reduction embeds \(E_H\) and respects every inversion in a division expression over \(kH\).
In the tracial realization the polar factor and spectral projections of each subgroup operand belong to the subgroup von Neumann algebra.
The initial and final supports computed there agree with the ambient ones, so the inverse remains affiliated with the subgroup von Neumann algebra.
After the common normalization, \(B_i\) is a bounded subgroup operator.
Its trace vector lies in \(\ell^2(H)\) inside the canonical group trace space, since left convolution by \(H\) preserves the right coset spaces.
Left multiplication by \(\bar u_i\) then puts the vector in \(\ell^2(u_iH)\).
These spaces are orthogonal, giving (5) without a displacement estimate.

For a nonzero coefficient of minimal value, right division by it subtracts this minimum from every finite value and leaves a unit coefficient equal to one.
Equation (5) excludes cancellation in the residue, which gives (1).
When all coefficients vanish both sides have value \(\infty\).
Conversely (1) excludes a vanishing residue when all coefficients lie in the valuation ring and at least one is a unit.
It also excludes cancellation of nonzero initial terms of a fixed degree by taking representatives in \(E_H\).
The direct grading separates distinct degrees.

### Finite systems and quotients

Replacing a representative \(u\) by \(uh\) changes the right coordinate by multiplication on the left by \(h^{-1}\in E_H^\times\).
This preserves its value.
Left translation sends \(uE_H\) to \(guE_H\), and (1) makes the dimension count exact.
The domain dimension exceeds the target dimension by \(|F|-n(|KF|-|F|)>0\).
If a kernel vector had \(y=0\), then \(Ax=0\) would force \(x=0\).
The resulting \(x_i y^{-1}\) have values \(v(x_i)-v(y)\) for \(x_i\ne0\), both terms in the restricted value group.
This calculation requires neither a multiplication on cosets nor closure of the span under products.

Stacking separate systems preserves invertibility, and a final equation for a sum has last pivot one.
In the product construction the equation \(A_u x=b_u v\) puts the selected coordinate of the solution for \(v\) on the right, so the selected output is \(uv\).
With \(z\) in its place the additional equation on the output becomes \(uz=1\) after elimination, with nonzero pivot \(u\).
This verifies the order and sign for inversion.
C1191 identifies \(E\) with the generated division ring, so these operations exhaust every finite list with a single system chosen before \(H\) and \(F\).

For a fixed system, coamenability supplies (2) by making the sum of the relative translation differences for \(K\) sufficiently small.
The single kernel vector serves the whole list.
The reverse inclusions for the quotient and value assertions follow from \(\mathcal V_H\subseteq E\) and \(E_H\subseteq E\).
For a nonzero residue one has \(v(x)=v(y)\), and a common right rescaling by the inverse of a minimal coefficient of \(y\) preserves \(xy^{-1}\).
It makes both sums integral with nonzero reductions by (5).
Zero has numerator zero and denominator one.
For any nonzero homogeneous class choose a representative of its degree and use its presentation \(xy^{-1}\).
The initial form of \(y\) has inverse \(\operatorname{in}(y^{-1})\), and (1) keeps exactly the minimal terms in both initial forms.
This proves (3) and (4) with the asserted independence.

For the family assertion only the resulting finite \(K\) and its dimension bound matter, so one choice of subgroup works for the prescribed list.
The last specialization uses the pushforward of Følner probabilities and the level-set argument in C1238, together with substitution of finite displacement witnesses for idempotence.
It allows \(L(H)=G\).

### Evidence and limits

I checked the selected parts of C1191 against [R1142](Yin_R_A1142_v1.md#finding) and of C1238 against [R1188](Yin_R_A1188_v1.md#finding).
For each input, restoring the initial selector and omitting the later decision reproduced the Git blob recorded in that review.
The use of C1238 ends with the displacement estimate and subgroup properties, before its approximation of continuous tests.
I found no unresolved source dependency in this scope.
I used the recorded inspections of [relative inverses](../literature/JZ19/Yin_U001.md#regular-closure-definitions), [affiliated operations](../literature/Miy26/Yin_U004.md#miy26-u004) and [support projections and inversion](../literature/MSY23/Yin_U004.md#lemmas-51-55-finite-trace-invertibility-and-stable-finiteness) without a new audit of the original proofs.
The block operations agree with the construction in [MSY23, Section 4, Theorem 4.3](../literature/MSY23/Yin_U003.md#theorem-43-constructive-existence-of-representations).
C1240 verifies them directly in \(E\), with no free-field hypothesis.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1240 statement](../../claims/Yin_C_A1240_v1.md#statement) | Both hypotheses for (1), the finite boundary condition, (3) and (4), simultaneous lists, families and closure. |
| [Finding](#finding) | [C1240 argument](../../claims/Yin_C_A1240_v1.md#argument) | Whole proof of (1)–(5), including both normalizations, subgroup supports, dimension count, linear systems, residues and grading. |
| [Finding](#finding) | [C1191](../../claims/Yin_C_A1191_v1.md#decision-reviewed-valuation-at-rank-loss) | Scalar hypothesis and second alternative, valuation, division generation, marked group law, regular formulas, joint tight limits and residue realization. |
| [Finding](#finding) | [C1238](../../claims/Yin_C_A1238_v1.md#decision-reviewed-coset-scales) | Displacement closure, Fourier vanishing (7) for bounded regular products, idempotence and preservation of coamenability. |
