---
author: Yin
---

# Recovery of the harmonic Gram matrix from input resolvents and walk averages

## Finding

At 2026-12-20T09:48 UTC I independently checked the entire [statement](../../claims/Yin_C_A0919_v1.md#statement) and [argument](../../claims/Yin_C_A0919_v1.md#argument) of C919 v1 for Yin as registered at [2026-12-20T09:44 UTC](../../claims/Yin_C_A0919_v1.md#decision-initial).
I worked in a separate agent context and took no part in proof development.
For this initial review I received the fixed proposal, its necessary inputs, the applicable rules and the authorized question.
I received no prior finding on C919, proposer discussion or defense.
I checked the underlying arguments directly, then consulted the applicable findings on the dependencies, including [C916 v2](Yin_R_A0875_v1.md#finding), [C917](Yin_R_A0874_v1.md#finding) and [C918](Yin_R_A0876_v1.md#finding).

**The proof establishes (1)–(4) and the stated qualifications.**
The datum at one positive scale in (1) is the limiting matrix with entries in \(M\).
The result concerns the specified sequences and gives no stability estimate for the inversions or quantization of arbitrary group-ring ranks.

### The two trace conventions

I checked [C918](../../claims/Yin_C_A0918_v1.md#bounded-harmonic-columns) first for bounded \(H\).
In [C916 (7)–(8)](../../claims/Yin_C_A0916_v2.md#two-covariance-operators), conditioning before the later step eliminates the off-diagonal times and symmetry identifies the two conjugation averages.
The sum of squared conjugation differences detects their fixed space, which on bounded elements is the center by generation.
The Cesàro limit therefore gives \(E_Z\).
The weighted step identity and \(HqH=H^2\) turn the limiting maps with the two multipliers into \(Y\mapsto\mathcal Z_d(WY)\) and \(X\mapsto E_Z(X)W\).
The uniform \(L^2\) bounds allow the intervening moments as inputs.

In the [first-pair expansion](../../claims/Yin_C_A0874_v2.md#the-two-resolvents), the adjoint first letter of an input moment encloses an output moment with the matching letter.
The sum over its \(l\) possible rows cancels \(1/l\), while the output recursion sums over \(k\) columns and retains \(c=k/l\).
The full input identity at order zero includes the kernel of \(H\).
The resulting input series satisfies \(R=I_d+zLWR\) with central output coefficient \(L\).
The pairing bound by \((4C_0)^r\) for any common covariance norm bound \(C_0\ge1\) gives a common compact spectral interval by faithfulness.
The limiting continuous function maps inherit norm contractivity from the bounded approximants in \(L^2\).
Consequently the resolvent identities at \(z=-t\) continue from small \(t\) to the positive ray, giving the asserted inverse with \(L(-t)=x_t\).

### The finite matrices and the affiliated limit

The [path choice](../../claims/Yin_C_A0917_v1.md#word-sums-at-increasing-sizes) controls each coefficient trace for every ordering.
The finite group detects all nontrivial reduced words through length \(2n\) by their action on the identity in the ball.
Distinct admissible pairings share at most \(m_n^{r-1}\) assignments, giving error at most \(16^r/m_n\) after normalization.
Each circular pair contributes \(p(w)\), and summing by endpoint preserves the ordered operator factors.
Using \(\|a(g_w)\|\le n/\sqrt{\min_s p(s)}\) and the same count of products as in C917, the normalized average of the \(k\) input blocks bounds the resulting matrix error in norm by \(\|H\|^{2r}/n\) for \(r\le n\).
No trace over \(d\) enters this estimate.

For a circular spectral bound \(K_0\), the limit superior of the \(h\)-th tail moment above \(K_0+1\) is at most \(K_0^{h+j}/(K_0+1)^j\) for every integer \(j>0\).
Sending \(j\) to infinity controls the squared error of each fixed polynomial on the tail.
The normalized partial trace contracts probability \(L^2\), and switching the remaining trace to the summed convention costs exactly \(d\) in its square.
This justifies passage to the resolvent without a uniform operator bound for the finite models.

Zero augmentation gives the left cutoff formula exactly.
Below the cutoff the norm error tends to zero against a family bounded in measure, and above it the normalized rank tends to zero by [C917 (6)–(7)](../../claims/Yin_C_A0917_v1.md#enforcing-the-full-norm-bound).
The remaining inner term has a contractive multiplier and a fixed repeated row scaled by \((8k+1)/\sqrt n\).
For all these errors adjunction preserves summed rank, changing the output-normalized bound by \(l/(kd)\).
In particular clipping \(H\) at \(j\) costs at most \((\operatorname{Tr}_d\otimes\tau)(1_{(j,\infty)}(H))/d\) in input-normalized rank.
In the resolvent identity a norm error \(\delta\) costs at most \(\sqrt t\,\delta\), and a rank error \(e\) costs at most \(\sqrt{2e}\) in probability \(L^2\) since the difference has norm at most one and rank at most \(2e\).
For doubled square tests inversion and reversal preserve path probabilities, and the two input products average separately with equal weight.

The central equations for the truncations have strictly increasing left sides on ordered arguments, with comparisons localized on central cuts.
Hence \(x_{t,j}\) decreases, and the summed tail bound for the clipped transform together with bounded convergence gives the limiting equation.
On any central kernel of \(x_t\) both terms on its left vanish, so \(x_t\) has full support.
The input inverses converge in \(L^2\) by bounded convergence in the commuting calculus of \(H\) and the central solutions.
Thus applying the summed \(\mathcal Z_d\) to \(I_d-Y_t\) recovers \(F(tx_t)\).
Both inverses in (1) exist in the affiliated algebra, including when \(W\) has a kernel.

### Walk increments

In the [weighted coordinates](../../claims/Yin_C_A0916_v2.md#harmonic-coordinates) each generator row is \(\sqrt{p(s)}b(s)\).
The cocycle word rule gives \(KB=B\) and \(KL=L\), and symmetry gives \(L^*B=-2\sum_s p(s)b(s)\).
The sum \(L^*L=2(I-A)\) has kernel \(e_0\), the common fixed projection since every weight is positive.
Thus \(LL^\dagger=K-P\), \(L^\dagger L=I-e_0\) and \(T=L^\dagger B\) has \(e_0T=0\).
Dividing each row of the polar part of \(PB\) by \(\sqrt{p(s)}\) gives the generator values of the normalized harmonic row \(a\).

Write \(\mathbb E_n\) for the finite sum against \(p_n\).
The mean of \(a(g)\) vanishes by conditioning the increments, and \(\mathbb E_n(a(g)^*a(g))=nq\) since each diagonal term has mean \(q\).
The two cross terms are \(H\mathbb E_n(a(g)^*(u_g-I))T\) and its adjoint.
The middle expectation is \(-\mathbb E_n(a(g^{-1})^*+a(g)^*)=0\) by inversion symmetry.
All products are in the affiliated ring and no integrability of \(H,T\) is used.
The inner square averages to \(T^*(2I-2A^n)T\).
Subtracting gives the term \(R^*A^nR\) because \(|L|\) commutes with \(A\), also for \(n=0\) where \(D_0=0\).

For \(-1\le\lambda\le1\), \(0\le1-\lambda^n\le2\) and \(1-\lambda^{2n}\le2(1-\lambda^n)\).
For \(\lambda\ge0\), the averages of \(1,\lambda,\ldots,\lambda^{n-1}\) decrease.
Congruence by \(T\) preserves the resulting inequalities as squares.
The normalized error tends to zero in measure by the norm bound \(4/n\) before congruence.
The Cesàro means of the powers converge in \(L^2\) to \(e_0\), with the same conclusion for the powers when the atom at \(-1\) vanishes.
Continuity of multiplication in measure now gives the second limit of (3).
In the cyclic example the symbol \(\cos\theta\) is unchanged by the inverse Fourier convention, and its \(n\)-th power equals one only on a Haar null set for \(n>0\).
Thus the support stays full although the cocycle is inner.

### Compression and reconstruction

In the corner with identity \(K=P+VV^*\), the two summands of \(J\) have orthogonal supporting projections.
Transport from \(I-e_0\) by \(V\) leaves no eigenprojection at one on \(VV^*\), so the spectral projection of \(J\) at one in the full \(K\) corner equals \(P\).
The identity \(J^n=P+VA^nV^*\) holds even at \(n=0\) with the specified corner convention.
Since \(V^*B=|L|T\), this gives every increment in (2).
For \(B=K\) the generator values must be the rows of \(K\) divided by \(\sqrt{p(s)}\).
They are cocycle values by the definition of \(K\), and compression then gives \(K\) and \(J\) at the first two increments.

The polar part \(U_B\) satisfies \(KU_B=U_B\) and \(U_B^*U_B=s(C)\).
Compression is normal and positive, so the spectral measure gives a weakly countably additive positive measure of total mass \(s(C)\), with bounded values in \(s(C)M_d(M)s(C)\).
Multiplying the increments on both sides by \((C^{1/2})^\dagger\) yields precisely the bounded moments since \(B(C^{1/2})^\dagger=U_B\).
Normal positive functionals reduce uniqueness to finite scalar measures on a compact interval, where polynomials are dense.
Conversely congruence by \(C^{1/2}\) restores each increment and telescoping restores the sequence.
The atom at one yields \(W\) by the same congruence, including \(C=0\).

### Sources and limits

I found the indicated sources sufficient for the uses above.
I checked AP18, printed pp. 140–142, for the tracial expectation and central cyclicity, and used the cited inspections of NS06, FK86 and Den09 for the circular normalization, finite-tracial affiliated calculus and Fourier conventions.
The [relative inverse convention](../literature/JZ19/Yin_U001.md#regular-closure-definitions) applies here by polar decomposition and measurable functional calculus.
I checked the relevant coverage of [R791](Yin_R_A0791_v1.md#finding), [R795](Yin_R_A0795_v1.md#finding), [R831](Yin_R_A0831_v1.md#finding) and [R718](Yin_R_A0718_v1.md#finding) for the unchanged underlying interfaces.
I did not re-audit the original source proofs.
The three Task contracts were used only to compare scope.
This review makes no Task completion judgment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C919 v1 statement](../../claims/Yin_C_A0919_v1.md#statement) | Every prescribed aspect and fixed positive scale, all finite affiliated rows, finite times and limits, support example, compressed measure and universal weighted family. |
| [Finding](#finding) | [C919 v1 argument](../../claims/Yin_C_A0919_v1.md#argument) | Whole proof of (1)–(4), including the doubled square case, input normalization, both mixed terms, order assertions and both reconstructions. |
| [Finding](#finding) | [C918 v1](../../claims/Yin_C_A0918_v1.md#argument) | Bounded recursion, finite transfer, rank and norm estimates, clipping and full support of the central solution. |
| [Finding](#finding) | [C917 v1](../../claims/Yin_C_A0917_v1.md#argument) | Path sums, uniform word estimates, cutoff, inner term and square reversal. |
| [Finding](#finding) | [C916 v2](../../claims/Yin_C_A0916_v2.md#argument) | Weighted modules and normalization, step means, covariance maps and alternating pairings. |
| [Finding](#finding) | [C837 v1](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Inverses on the two supports and affiliated matrix identities. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#group-algebra-and-the-exact-mahler-interface) | Group Fourier convention and Haar measure for the cyclic example. |
| [Finding](#finding) | [FK86 U001](../literature/FK86/Yin_U001.md#measure-topology-interface) | Sections 1.2 and 1.4–1.5 for finite-tracial products and adjoints in measure. |
| [Finding](#finding) | [C841 v1](../../claims/Yin_C_A0841_v1.md#why-the-regular-trace-transfers-the-whole-fox-matrix) | One-sided word rule and descent to cocycle columns. |
| [Finding](#finding) | [C874 v2](../../claims/Yin_C_A0874_v2.md#the-two-resolvents) | Ordered first-pair expansion. |
| [Finding](#finding) | [C766 v1](../../claims/Yin_C_A0766_v1.md#families-of-affiliated-matrices) | Rank cuts with a common trace divisor at each size. |
| [Finding](#finding) | [NS06 U003](../literature/NS06/Yin_U003.md#inspected-passages) | Free circular cumulants and mixed vanishing. |
| [Finding](#finding) | [AP18](../../literature/pdf/AP18.pdf#page=146) | Theorem 9.1.2, Remark 9.1.3, Lemma 9.1.4 and Proposition 9.1.6. |
| [Finding](#finding) | [A0009](../../tasks/Yin_T_A0009_v1.md#contract) | One-sided cocycles and spectral data only. |
| [Finding](#finding) | [A0004](../../tasks/Yin_T_A0004_v2.md#contract) | Comparison with the integral rank question only. |
| [Finding](#finding) | [A0005](../../tasks/Yin_T_A0005_v1.md#contract) | Comparison with the bounded-torsion question only. |
