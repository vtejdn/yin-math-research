---
author: Yin
---
# Independent review of the logarithmic loss at a triangular boundary

## Finding

At 2026-12-24T01:23 UTC a separate agent for Yin independently checked the whole [proposal through its initial decision](../../claims/Yin_C_A1532_v1.md#decision-initial), dated 2026-12-24T01:21 UTC.
The reviewer had no part in development and used the fixed proposal, the invoked mathematical inputs, applicable rules and a standard reference on operator compression.
No proposer dialogue, defenses or prior findings on this proposal were supplied.
The proof establishes (1), positive logarithmic integrability and the full square rank equality as stated.
This finding concerns the estimate alone.

### Moving supports

The finite logarithms make all diagonal factors units in the logarithmic ring.
For a unit \(D\) and a projection \(p\), if \(r\) is the range support of \(Dp\), then \(pD^{-1}r\) inverts \(Dp\) between the two supports.
Polar identification therefore gives an invertible element of the logarithmic ring of the initial corner.
For rectangular compositions one can put all supports in a common matrix algebra.
The identified corners have the same trace mass, so multiplying the normalized log determinant by that mass gives additivity for the summed traces.
Zero supports contribute zero.
Equation (4) remains valid when the middle factor has logarithm \(-\infty\), since both outer contributions are finite and multiplicativity includes determinant zero.
The adjoint of the right support map is \(f(D^{(k)})^{-1}\), giving the required product since \(Bf=B\).
At full square rank the two outer contributions cancel.

For (2) the Schur complement of the complementary corner of \(H+sI\) is positive and bounded above by the diagonal compression, giving the stated inverse inequality.
The integral thus has the required sign.
On the left the regularized operator is \(pD^*Dp+\epsilon p\) in the \(p\) corner.
On the right the spectral measure is weighted by the positive functional \(x\mapsto\tau(pxp)\).
Both logarithms decrease under a common upper bound for \(0<\epsilon\le1\), justifying both trace limits.

For (3) put \(S=(D^*)^{-1}p\).
Then \(S^*D(I-p)=0\), so the range support of \(S\) is under \(I-q\) and has its full trace \(\tau(p)\).
Thus \(S^*(I-q)Dp=p\), and equal support traces give the reverse inverse identity.
After polar identification, the two diagonal blocks have logarithms \(J(D,I-p)\) and \(-J((D^*)^{-1},p)\).
The off-diagonal elimination uses a shear in the logarithmic ring, hence their sum is \(\ell(D)\).
Applying (2) to \(I-p\) now gives the lower bound with the minus sign in (3).

### Boundary count

The two positive differences \(p+e_0-e\) and \(f-f_0\) have total trace \(lm\) by cancellation of the two pairs of support traces.
The upper bound \(H_s\le LI\) controls their total cost even without commutation, since each logarithm is integrable.
The mean hypothesis applies to each diagonal entry of a coefficient projection by norm approximation and trace duality with the integrable logarithm.
The discarded rows contribute \(m\sum_{j<l}c_j\ge0\) to the replacement trace.

For each final interval, the range projection of \(CQ_k(t)\) lies under both \(e_0\) and \(Q_m(t)\), so its trace is bounded by the trace of \(Q_m(t)e_0Q_m(t)\).
The kernels of \(CQ_k(t)\) and \(f_0Q_k(t)\) coincide.
The positive contraction \(Q_k(t)f_0Q_k(t)\) is bounded by its support, giving the other trace inequality.
The nonnegative successive differences of the means preserve the comparison.
This includes \(l=0\) and \(l=n\), when respectively the cost vanishes and \(C=0\).
For the introductory kernel observation, the scalar array \(B=E_{12}\) with \(D=\operatorname{diag}(1,e^a)\), \(a>0\), and \(l=1\) loses exactly \(a\) in the omitted-zero logarithm while both full logarithms are \(-\infty\).

### Source scope

The [affiliated logarithms in HS07](../literature/HS07/Yin_U001.md#affiliated-logarithms), Lemmas 2.3–2.4 and Propositions 2.5–2.6 in the inspected author edition, supply the finite tracial ring and determinant facts used here.
The [shear argument in C513](../../claims/Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) uses only sign conjugation and multiplicativity, so it applies in the present corners without group hypotheses.
I checked those interfaces using the recorded source inspection and did not re-audit the original HS07 proofs.
The regularized compression in (2) is a special case of [Hansen and Pedersen, HP03, arXiv version 1, Theorem 2.1(ii), p. 3](https://arxiv.org/pdf/math/0204049v1#page=3) for \(-\log\) on \((0,\infty)\), operators \(H,I\) and coefficients \(p,I-p\).
I checked the theorem statement for this identification.
The proposal proves the compression directly and handles the singular limit locally.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1532_v1.md#statement) | All matrix sizes, coefficient and mean hypotheses, affiliated products, bound (1) and full square rank equality. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1532_v1.md#argument) | Whole proof including (2)–(4), the extended logarithm, both support comparisons and the final interval count. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithmic ring, inverse criterion and zero logarithm of a shear in the stated tracial setting. |
| [Finding](#finding) | [HS07](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Ring operations and multiplicativity on identified finite tracial corners with summed trace and possible zero determinant. |
