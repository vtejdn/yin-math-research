---
author: Yin
---

# Independent review of the dimension bound for small overlaps

## Finding

On 2027-01-02T03:04 UTC an isolated agent for Yin independently checked the full statement and argument of C3009 v1 and found both estimates and the uniform asymptotic valid.
The agent took no part in development and received the fixed claim, the A0006 v2 contract and the relevant C3007 v1 and C3008 v1 mathematics without development discussion, assessments or prior findings.

**Weight bound.**
With the original trace normalized and the \(m\) coordinates summed, each \(U_i\) is an isometry since \(\iota_i^*P\iota_i=I-T_i\).
For \(i\ne j\), \(U_i^*U_j=-Z_i^{1/2}Z_j^{1/2}\), so the trace of the product of the two range projections is \(\sigma(Z_i Z_j)\) by cyclicity.
The diagonal formula for \(A\) gives \(A\ge P\), and the \(m\) range projections give \(A\le mP\).
Their traces sum to \(m\), and \(\mathrm t P=m-1\) since \(\mathrm t(QQ^*)=\sigma(Q^*Q)=1\).
Thus \(\mathrm t(A-P)=1\) and the ordered sum is \(\mathrm t(A(A-P))\le\|A\|\).
In ordinary size \(n\le d\), the positive excess has ordinary trace \(n\), giving \(\|A\|\le1+n\).
The bound \(m\) holds in every permitted tracial algebra, and the diagonal formula gives the additional bound \((1-\rho)^{-1}\) when applicable.

**Loss estimate.**
Positivity and \(I-C_i\le P_i\) imply \(D_i^{1/2}=D_i^{1/2}P_i=P_iD_i^{1/2}\).
The off-diagonal norms for \(G\) are at most \(\alpha\), and summing \(2xy\le x^2+y^2\) over unordered pairs gives the factor \(m-1\).
The block isometry in C3007 applies with these positive invertible contractions and normalized weights, so \(X=H-I\) has norm at most \(\gamma<1\) and zero trace by its diagonal.
C3007 (5) gives \(E=-\tfrac12\mathrm t\log H\).
On \([-\gamma,\gamma]\) the integral for \(x-\log(1+x)\) lies between \(x^2/(2(1+\gamma))\) and \(x^2/(2(1-\gamma))\), verifying the factor \(1/4\) in (3).

For \(i\ne j\), set \(K_i=D_i\otimes T_i\) and use \(K_i^{1/2}(I-K_i)^{-1/2}=B_i^{1/2}\) and its counterpart for \(j\) to obtain \(X_{ij}=-B_i^{1/2}B_j^{1/2}\).
The diagonal of \(X^2\) therefore gives exactly the ordered sum in (4), without commuting different letters.
For strict weight contractions the scalar bound on the support of \(D_i\) is \(xt/(1-xt)\le t/(1-t)\) for \(0\le x\le1\), \(0\le t<1\).
Consequently \(B_i\le P_i\otimes Z_i\), and the trace of a product of two positive factors is nonnegative by cyclicity.
Applying this comparison to each factor in turn gives the upper bound with \(b\).
For \(0<u<1\) the regularized weights still sum to \(I\) and have norm at most \(1-u+u/m<1\).
Both the mixture and every separate log argument stay above the same positive lower bound for the fixed finite tuple, so continuity at \(u=0\) covers norm-one weights without defining \(Z_i\) there.

**Attainment and scope.**
For every selected set of \(s\) letters, the compressed coordinate vectors have squared length \((s-1)/s\) and pairwise inner product \(-1/s\).
With probability trace on size \(s-1\) this gives \(\sigma(Q_iQ_j)=(s-1)^{-3}\) for distinct selected indices.
Hence each of the \(s(s-1)\) ordered terms contributes \(1/(s-1)\) in (2), attaining \(s\) within the size allowance, including \(s=2\) and \(s=m\) at infinity.
For \(r=(1-\epsilon)/(1+(s-1)\epsilon)\), the displayed formula for \(B_i\) gives \(B_i\ge r P_i\otimes Z_i\) on selected letters.
The same trace comparison gives \(\mathrm t X^2\ge s a r^2\).
This also permits \(a=0\) or \(\epsilon=1\), and at \(\gamma=0\) one has \(X=0\).
For \(a>0\), the ratio to \(sa/4\) lies between \(r^2/(1+\gamma)\) and \((b/a)/(1-\gamma)\).
Since \(1-r\le m\epsilon\), the relative error tends to zero uniformly in the size allowance under the stated assumptions.
The loss has this sharp leading term in that regime, with exact finite-parameter attainment asserted for the weight bound.

**Sources and limits.**
The C3007 formulas and compression match the trace, sign and domains used here.
C3008 (1) supplies the comparison in the introduction since its bound depends on the letters alone.
I found no missing substantive citation in the new argument.
This review uses the specified upstream results as inputs and does not re-audit their full proofs or sources.
The estimate concerns boundedly invertible letters with small overlaps and leaves the individual and uniform determinant questions in A0006 v2 open at this scope.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C3009 statement](../../claims/Yin_C_A3009_v1.md#statement) | All hypotheses, size ranges, inequalities, attainment and uniform asymptotic. |
| [Finding](#finding) | [C3009 argument](../../claims/Yin_C_A3009_v1.md#argument) | Complete proof including the trace normalization, norm-one limit and compressed weights. |
| [Finding](#finding) | [C3007 weights](../../claims/Yin_C_A3007_v1.md#positive-operator-weights) | Tracial setting, letters, weights and loss definition. |
| [Finding](#finding) | [C3007 factorization](../../claims/Yin_C_A3007_v1.md#factoring-out-the-separate-spectral-laws) | Block definitions, positive lower bounds and formula (5). |
| [Finding](#finding) | [C3007 compression](../../claims/Yin_C_A3007_v1.md#recovering-the-normalized-matrix-by-compression) | Square-root column and block compression for the norm comparison. |
| [Finding](#finding) | [C3008 spectral bound](../../claims/Yin_C_A3008_v1.md#a-bound-for-positive-operator-weights) | Independence of the bound from weight size for the introductory comparison. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Scope comparison only, without a completion review. |
