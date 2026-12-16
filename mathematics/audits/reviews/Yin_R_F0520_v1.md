---
author: Yin
---

# Independent review of the exposed rank and volume criteria for strict pencils

## Finding

At 2026-12-16T02:56 UTC I independently checked the statement and complete argument of [Yin_C_F0516_v1](../../claims/Yin_C_F0516_v1.md#statement) in the revision of 2026-12-16T02:54 UTC.
I worked in a separate agent context outside proof development and formed my findings from the candidate, its mathematical inputs and the relevant Task contracts before consulting prior review findings.
I received no development discussion or author defense.
The rank equivalence, inverse estimate, both determinant comparisons and the numerical criterion hold under their stated hypotheses.

### Ranks and the auxiliary change

For invertible \(H\), eliminating the first \(t\) coordinates gives one minor of \(-VH^{-1}U\) per pair of additional index sets, including order zero.
The sum of squares in each order is the elementary symmetric polynomial of the squared singular values, with orders above \(t\) zero.
The Schur complement of \(H\) in (1) is \(H^*+V^*VH^{-1}UU^*\), giving the same determinant after cycling the factors.
Continuity removes invertibility of \(H\).
In the block kernel the two expressions for \(y^*Hx\) force \(U^*y=Vx=0\), then \(Hx=H^*y=0\), and these four equations suffice.
At each size nonzero field minors remain nonzero on every sheet away from finitely many base values.
This proves the field criterion without treating an adjoint as a field operation.

Changing one entry of \(D\) adds a multiple of a prescribed cofactor to every affected minor, and reversing the change gives the converse zero implication.
At \(D=0\) the rank is at most \(2t\), so \(F(M)>0\) exactly when \(B_T>0\) at each evaluation.
For invertible \(M\) the complementary minors run over all minors of the ordinary inverse block with transposed index sets, yielding (7).
At \(t=0\) the exposed determinant is one and the same argument uses all minors of \(M\).

At fixed \(n\) the field determinants of \(H'\) and, on invertible sizes, \(M'\) have only finitely many bad changes per sample.
For singular \(M\) with \(B_T>0\), at almost every evaluation the left side of (8) tends to zero and the right side tends to a strictly positive number for any finite \(a_n\).
On invertible sizes inverse continuity gives the first test.
Sizes with \(B_T=0\) need neither test.
The union of the failing sets over finitely many sheets has area tending to zero at fixed size by bounded convergence.
Thus a deterministic change outside the null set of forbidden choices from Fubini can make the probability of area above \(1/n\) at most \(n^{-3}\).
These are unconditional bounds, so summability suffices under arbitrary coupling and along the random sizes of either event.
For numerical data one uses the failure indicator directly.

Both \(V\) and \(U^*\) have range in \(\mathcal J\otimes\mathbb C^q\) by Hermitian reflection.
The correction through \(H'\) uses only the indicated exposed data and the deterministic change.
Consequently F0515 applies without conditioning on the rank event.
On the retained sets (7) for \(M'\) bounds the ratio by \((1+e^{2D_n})^{(qn-t)/2}\le e^{qn(1+D_n)}\).
This contradicts (8) wherever the Schur bound and the second test apply together.
Their retained sets eventually intersect on a fixed regular disk of positive area avoiding the finite exceptional set.
The necessary ranks follow from invertibility itself.
The first test gives \(\|\mathcal B\|\le 1+e^{D_n}\), absorbing \(\log 2\) in \(b^4\) eventually.

### Cutoffs and level dependence

The dimensions of the site spaces, even after adding both fixed spaces in F0509, sum to \(o(n)\) and their exterior representatives have degree zero.
The compressed inverse is obtained by composing \(\mathcal B\) with contractions on both sides.
The normalized positive inverse sum is bounded on the retained sets by \(k(5b^4+3a_n)/n\).
This vanishes for \(k=2r-1\) under \(a_n=o(n)\), and for \(k=h\) under \(a_n=o(n/b)\).
Exhaustion gives convergence in area with the sheet maximum on every disk.
The uniform centered exponential bound then gives all finite local powers, since convergence in area on one disk bounds the centers.
The scalar replacement in F0509 gives (3) with one center across sheets and disks.

With just the site spaces, \(d=2t=o(n)\) and \(M-P=M_*\) for \(P=0_t\oplus D\).
The two directions of the low minor comparison cost \(H_{2t}(P)=o(n)\) and a logarithmic binomial sum of order \(o(n)\), including zero cost when \(t=0\).
Here the diagonal entries of each \(W_j\) retained in \(D\) have modulus at most one.
Both minor vectors are nonzero over the field on invertible sizes and use the same fixed generators with degrees \(O(1+t)\).
Their normalized log norms therefore differ from their respective scalars by terms vanishing in every stated local norm.
The difference of the scalars tends to zero by the comparison on one regular disk, proving the replacement in (4) everywhere in those norms.
The scale \(1/n\) gives \(q l\) because the free trace uses the normalized \(q\)-dimensional trace.

### Two sides of the volume comparison

For invertible \(H\), \(Q_0=HS^{-1}\) gives \(J^{-1}=I+H^{-*}V^*VH^{-1}\) and \(c_T\det J=|\det H|^2\).
Writing \(A=U^*(J^{-1}-I)U\ge0\), the ratio \(B_T^2/c_T\) is \(\det J\det(I+A)\).
Adding \(U^*U\) in the second determinant gives \(\det(J+UU^*)\) after multiplication by \(\det J\).
This is at most \(\det(I+UU^*)\), and taking adjoints supplies the other upper bound.
The increase factor is \(\det(I+U(I+A)^{-1}U^*)\le\det(I+UU^*)\).
The top exterior power of the row factorization bounds \(r_T\) by \(\det(J+UU^*)\prod_i\max(1,s_i(C_T)^2)\).
Together these imply the lower bound in (9), with continuous positive denominator even for singular \(H\).

Under (5) each extra log factor is bounded by \(2H_t(M)=o(n)\) by compression, as are \(\log^+c_T\) and \(\log^+r_T\).
The two upper bounds therefore force both normalized Gram logs to vanish if the normalized exposed log vanishes.
Conversely the lower bound precludes a negative loss under (6) and the upper bounds control positive growth.
If singular sizes recur along a subsequence, at least one Gram determinant vanishes infinitely often there and the full log cannot converge to the finite free value.
Otherwise (4) applies eventually on that subsequence.

### Source and review limits

I checked the direct dependencies at the uses below, taking their proved conclusions as inputs.
After the initial mathematical check I reused the source checks in [R0512](Yin_R_F0512_v1.md#finding) and [R0510](Yin_R_F0510_v1.md#finding) for complex rectangular singular decomposition (Mec19, Theorem 2.1, p. 7) and the attribution of the locally proved complementary minor identity (Ayy15, arXiv v2, Theorem 3.8, p. 8).
I found no outstanding source issue for the new argument.
This review does not re-audit the source proofs or the full chains behind the input Claims.
The directional hypothesis restricts the array class, and (3) allows a scalar offset.
This finding does not certify completion of either F0013 v2 or F0012 v4.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Strict pencils](../../claims/Yin_C_F0516_v1.md#statement) | All statements, including growth scales, random subsequences, sheet maxima and numerical specializations. |
| [Finding](#finding) | [Exposed coordinates](../../claims/Yin_C_F0516_v1.md#exposed) | Complete proof beginning with (1), the kernel and the field ranks. |
| [Finding](#finding) | [Principal change](../../claims/Yin_C_F0516_v1.md#regularize) | All prescribed minors, deterministic choice, summability, information restrictions, (8) and inverse transfer. |
| [Finding](#finding) | [Two scales](../../claims/Yin_C_F0516_v1.md#comparison) | Fixed and logarithmic cutoffs, local powers, centers and explicit minor term. |
| [Finding](#finding) | [Volumes](../../claims/Yin_C_F0516_v1.md#volumes) | Both sides of (9), singular blocks and the two implications under (5). |
| [Finding](#finding) | [Sparse directions](../../claims/Yin_C_F0515_v1.md#statement) | Hypotheses and least singular value estimate (4) for the changed Schur complement. |
| [Finding](#finding) | [Ordinary sites](../../claims/Yin_C_F0502_v1.md#statement) | Size, diagonal restriction, exposed data and the two range conditions. |
| [Finding](#finding) | [Strict comparison](../../claims/Yin_C_F0509_v1.md#statement) | Normalization, eligible spaces, both cutoffs and scalar replacement. |
| [Finding](#finding) | [Fixed determinant problem](../../tasks/Yin_T_F0013_v2.md#strengthened-conclusions) | Numerical convergence criterion within the strict directional class. |
| [Finding](#finding) | [All orders](../../claims/Yin_C_F0508_v1.md#variation) | Complementary minors and formula (3) at unit weight. |
| [Finding](#finding) | [Auxiliary change](../../claims/Yin_C_F0509_v1.md#ordinary) | Field invertibility and the change on invertible sizes. |
| [Finding](#finding) | [Projected sums](../../claims/Yin_C_F0508_v1.md#statement) | Fixed-exponent bounds in (2) for the two chosen compressions. |
| [Finding](#finding) | [Area convergence](../../claims/Yin_C_F0506_v1.md#limit) | Bounded centers and passage to every finite local power. |
| [Finding](#finding) | [Low orders](../../claims/Yin_C_F0508_v1.md#separation) | Reversible comparison with the ordinary block deleted through order \(2t\). |
| [Finding](#finding) | [Positive logs](../../claims/Yin_C_F0509_v1.md#ordinary-limit) | Restricted matrix without (5), full matrix under (5) and finiteness of the free value. |
| [Finding](#finding) | [Algebraic norms](../../claims/Yin_C_F0506_v1.md#statement) | Degree and common scalar estimate for the two nonzero vectors of minors. |
| [Finding](#finding) | [Rectangular singular bases](Yin_R_F0512_v1.md#finding) | Reused source check for the singular decomposition. |
| [Finding](#finding) | [Complementary minors](Yin_R_F0510_v1.md#finding) | Reused source attribution check for Jacobi's identity. |
