---
author: Yin
---

# Ordered derivative tests on different site subspaces

## Finding

At 2026-12-27T16:24 UTC an isolated agent for Yin independently checked the full statement and argument of [the fixed candidate](../../claims/Yin_C_F0781_v1.md#statement), including the compressed and summed directions.
The reviewer had no part in developing the proof and examined the candidate followed by the fixed inputs below, without proposer discussion or separate review findings.
The verdict is **proved at the stated deterministic scope**.
No mathematical gap or further source obligation was found for this implication.

### Completion and ordered tests

In real orthonormal coordinates on \(U_i\), the determinant in (4) is exactly the same pairing polynomial computed on the compression \(X_i\).
If \(X_i I(e_a)\) lacked column rank \(m\) at every coordinate vector, a nonzero vector in each kernel would give \(\dim U_i\) independent null vectors of \(X_i\) supported on different sites.
Applying this argument also to the transpose gives two nonzero minor polynomials whose product is nonzero at some common \(u\) in the ball.
Then \(I(u)^{\mathsf T}\) maps \(\operatorname{ran}X_i\) onto \(\mathbb C^m\).
Put \(E=\operatorname{ran}(X_i I(u))\) and lift a basis of a complement of \(I(u)^{\mathsf T}E\) into \(\operatorname{ran}X_i\).
These at most \(m\) lifts are independent modulo \(E\).
The rank hypothesis allows extension to dimension \(2m\), even at equality.
Choosing the extra column preimages and complementary row functionals and scaling them into the balls gives positive norm without a quantitative lower bound.

In a derivative of a pairing the \(A_j\) part has terms
\[
  (x^{\mathsf T}X_{\alpha a}u)(A_j)_{ac}
  (w^{\mathsf T}X_{c\beta}y),
\]
and the \(B_j\) part exchanges \(u,w\).
Thus the unweighted polynomial after \(s\) insertions has pairing degree at most \(2m+s\), coefficient degree at most \(s\) and at most \(1+2m^2+2s\) vector variables.
Every sorted prefix of length less than \(q_0\) occurs at the next tested index, including repeated indices.
All old arguments still range over their own balls in both norms of that test.
Multiplication by the earlier weights gives (6) even for a zero weight or zero intermediate norm.
The identity \(X[R][S]=X[R+S]\) follows from \((I-SX[R])(I-RX)=I-(R+S)X\) near zero.
Consequently sorting permutes whole labeled directions with their domains and never requires containment between two balls.

### From derivatives to the determinant

The mixed coefficient in the inverse series counts each cyclic order of the \(r\) labels once with the first label fixed, by cyclicity of the ordinary trace.
Distinct labels still count separately when their matrices agree.
Taking the earliest label first permits every derivative of its completion determinant to use (6).
The two first-order determinant factors in (8) contribute \(\operatorname{Tr}(LXQ)+\operatorname{Tr}(PXR)=\operatorname{Tr}(V'_1X)\), also at singular \(LXR\).
The common \(u\) in the determinant and insertion is an allowed restriction of independent variables after the estimate.
Only \(X\) varies under differentiation.

When \(s>0\) other derivatives hit the determinant, (6) costs \(H^s\|p\|_X\) and the shorter trace costs at most \(C_{r-s}H^{r-s}\).
The left side of the differentiated identity is bounded by (6) at order \(r\), giving (9) with (8) as the base case.
With the other directions fixed, the segment joining the two maximizers stays in the product of balls and preserves both separate suprema.
On this segment the degrees are at most \(4m\) and one.
Compactness of the normalized polynomial spheres and nonvanishing of a product of nonzero polynomials give a dimension-independent lower bound for the product norm.
The identically zero trace is immediate, so cancellation is valid without dividing at a pointwise zero.

For every nonzero singular term \(\sigma u v^*\) of \(F_j\), both \(u\) and \(\bar v\) belong to \(U_j\) by support and conjugation invariance.
This gives precisely \(\sigma V_j(u,\bar v)\), including the transposed term.
Expanding the mixed trace at \(D\) in every slot and dividing by \((r-1)!\) therefore bounds \(\operatorname{Tr}((DX)^r)\) by a constant times \(H^r\).
Newton's identities have terms of total order \(r\) at coefficient \(r\), and \(\operatorname{rank}(DX)\le 2lmb\) exhausts the required orders.

### Compression and shared variables

Real isometric inclusion preserves contraction, rank and transpose, so the rectangular determinant identity transfers the estimate to \(Z\).
For a group \(J\) sharing one \(G\), take channel matrices \(\sum_{j\in J}\rho_j A_j\) and \(\sum_{j\in J}\rho_j B_j\) with group weight one.
Every admissible group tuple lifts to the tested family.
The fixed-rank bound therefore controls \(K_{2m}\) for the grouped pencil directly, with no derivative estimate on new directions required.
Since \(Z\) compresses each \(X_j\), the stated asymptotic assumptions give \(\operatorname{rank}X_j\ge mN-o(N)\) and \(\dim\ker X_j=o(N)\), sufficient for (1).

In the [rank reductions](../../claims/Yin_C_F0690_v1.md#rank) the two actions preserved by projection are those of \(G\) and \(G^{\mathsf T}\) for a single grouped coefficient.
Preserving them on the channel components of the low-rank inverse correction costs rank at most \(2m(h-1)\), and on those of a single eigenvector image at most \(2m\).
Thus the stack in (7) of that claim is needed only for the grouped coefficients multiplied into \(Z\).
Taking its size parameter \(n=N\) and site dimension \(\dim U\), the halving steps from positive \(r_0=o(N)\) cost \(O(r_0\log(eN/r_0)+C_N m_N)=o(N)\) by the geometric and dyadic sums there.
The last \(O(\log N)\) ranks cost \(O(\log N\,(1+\log H))=o(N)\) by the eigenvalue bound.
Rank zero gives determinant one.

The comparison requires all tests at the same \(X\), with preceding domains and coefficients retained.
The argument supplies no probability estimate for meeting those tests or the grouped stack bound, and leaves the convergence questions of Axis B open.
The cited project inputs cover the nontrivial prior steps used here.
The remaining identities are elementary finite-dimensional calculations.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0781_v1.md#statement) | All hypotheses and the finite-list implication (1)–(3) with different endpoint domains. |
| [Finding](#finding) | [Ordered polynomials](../../claims/Yin_C_F0781_v1.md#argument) | Completion, degrees, commutation, ordered lists and weighted mixed bounds (4)–(6). |
| [Finding](#finding) | [Mixed traces](../../claims/Yin_C_F0781_v1.md#trace) | Symmetry, product rule, norm cancellation, power traces and determinant recovery. |
| [Finding](#finding) | [Common compression](../../claims/Yin_C_F0781_v1.md#compression) | Later common space, shared variables, rank hypotheses and asymptotic conclusion. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Context of singular evaluations only. |
| [Finding](#finding) | [Coupled determinant](../../claims/Yin_C_F0690_v1.md#statement) | Rank maxima, both reductions and hypothesis (7) for the grouped pencil. |
| [Finding](#finding) | [Simultaneous restrictions](../../claims/Yin_C_F0690_v1.md#rank) | Actions of each grouped coefficient and its transpose in the inverse and eigenvalue reductions. |
| [Finding](#finding) | [Completion determinant](../../claims/Yin_C_F0690_v1.md#trace) | Nonzero completion and first-order determinant identity on one site subspace. |
| [Finding](#finding) | [Rank sequence](../../claims/Yin_C_F0690_v1.md#sequence) | Halving down to logarithmic rank and use of the grouped fixed-rank estimate. |
