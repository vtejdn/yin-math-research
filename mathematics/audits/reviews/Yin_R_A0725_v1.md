---
author: Yin
---

# Independent review of approximation by boundedly invertible integral pencils

## Finding

At 2026-12-16T11:52 UTC I checked the entire [candidate](../../claims/Yin_C_A0773_v1.md#decision-initial) at Git blob `5cc6cf195c5d1a606e7cabaa2c1820e83a8fd739`, with the mathematical inputs below at commit `7e6fa4381dd1a0051d60825e3177473f16f68ab8`.
I was a separate agent outside proof development.
I formed my findings from the candidate, the relevant [contract](../../tasks/Yin_T_A0006_v2.md#contract) and the needed mathematical and source passages before consulting the earlier reviews of the two project inputs.
I received no development discussion or defense.

The proof passes for every discrete group, including when the omitted-zero logarithm is \(-\infty\).
It gives the same constant in the transfer for a fixed enlarged set and the asserted equivalence of linear bounds separately for all groups and for torsion-free groups.
This reduction alone gives no unconditional linear bound or decision of the individual determinant-class questions in the contract.

### The lower norm and the chain

The range of \(L_w\) is the closed span of the words beginning with \(w\), and its initial projection removes exactly the words beginning with \(w^{-1}\).
Distinct entries use distinct generators, so the range projections eliminate all off-diagonal terms in \(C^*C\), and the excluded initial projections in each column sum to at most \(I\).
In \(D^*PD\), left translation by a nonidentity element of \(G\) moves every initial inverse free letter into the subspace of words beginning in \(G\).
Compression therefore keeps only the identity coefficient, and only for two identical letters.
The compression and the identity coefficient are weak-operator continuous on the represented group algebra, the latter being a vector functional.
Thus the \(i\)-th diagonal block is
\[
 \sum_j \tau_G(P_{jj})(I-E_{w_{ij}})\le dI,
\]
and all other blocks vanish.
Taking the squared norm of \(D^*P\) uses \(P^2=P\), giving (3) without any scalar assumption on \(P\).
For the chosen conjugates \(u^i v u^{-i}\), adjacent unequal indices leave a nonzero power of \(u\) between successive nonzero powers of \(v\), proving freeness.
Right cosets give copies of the subgroup action, with the identity vector in the subgroup copy giving its trace.

The diagonal \(Y_N\) is self-adjoint, so its kernel reduces the chain and \(\ker Y_N^h=\ker Y_N\).
On the kernel copies the shift contributes only ones among its positive singular values, with the first position free.
On the complementary copies the triangular chain is injective by back substitution.
The ordinary triangular logarithm there is \(h\) times the diagonal logarithm even if the latter is \(-\infty\).
This verifies the use of C736 (6) for general self-adjoint \(Y_N\) and gives (5) with the factor \(N\).
Empty corners contribute zero.

Since \(r-1>d\), continuity of the finite trace from above gives a cut at some \(\epsilon>0\) with mass strictly less than \(r-1\).
For fixed \(N,h\), a sequence of unit vectors with \(Bx\to0\) would have both \(Fx\to0\) and \(Vx_1\to0\).
The recurrence gives \(Y_N^h x_1\to0\), so the part of \(x_1\) outside that cut tends to zero by the bound \(\epsilon^{-h}\).
Boundedness of \(V\) and (3) force the remaining part to tend to zero too.
The recurrence then contradicts the unit norm.
This proves a positive lower bound for \(B\) at each size, without requiring uniformity.

### The logarithmic limit

On \(K=\ker F\) the first pivot dominates \(c^2I_K\).
Since \(W_K\) has closed range, \(Q=I-W_K(W_K^*W_K)^{-1}W_K^*\) projects orthogonally off that range.
The extra term in the Schur complement is the Gram operator of \(QW|_{K^\perp}\).
On \(K^\perp\) the comparison operator \(F^*F\) has full support.
For positive increments the derivative of the regularized traced logarithm is nonnegative by cyclicity, and subtracting the logarithm from a fixed upper bound permits monotone convergence at zero.
Hence (6) compares the ordinary logarithms in this corner with precisely the omitted-zero logarithm of \(F^*F\).
The zero kernel case uses the whole space directly.

In (7) the two Gram operators of \(WD^{-1/2}\) have identical spectral measures on \((0,\infty)\) for the summed traces.
Additional zero mass contributes nothing to \(\log(1+t)\).
The spectral calculation for \(D\) has \(N\) repetitions and uses the ordinary trace of each scalar \(h\)-square block.
For \(|y|\ge e^{-R/4}\) the geometric inverse has at most \(h\) terms of norm at most \(e^{hR/4}\).
Regularization thus changes the logarithm per position by at most \(\log(1+h^2e^{-hR/2})\).
At zero there is exactly one zero singular value per chain, giving the term \(-R\nu\) after division by \(hN\).

With \(h=N^6\) and \(R>0\) fixed, the net contribution of this atom and the row estimate is \((r-d)R/N\) up to a vanishing error.
Indeed \(r-d\le3\), \(r\log(1+rb)/(hN)\to0\), and the lower estimate has \(d|\log c|/(hN)=O_a(\log(2+N)/h)\).
The omitted punctured interval has mass tending to zero as \(R\to\infty\), so its upper estimate by \(C_Y\) times this mass disappears.
The negative parts on the retained sets increase to the full negative part off zero, whereas the positive part is bounded and already included.
This proves (8) also for infinite loss by the upper estimate alone.

### Linearization and the sparse test

The negative identity pivot has logarithm zero and Schur complement \(B\).
Each word replacement solves a unit triangular system in application order, so the auxiliary pivots and elimination factors are invertible and contribute zero logarithm.
For \(q=rb\), the two word blocks have total length \(2q(q+2)=O_a(N^4)\).
The diagonal copies, the two shifts and the negative identity contribute at most \(2hN\|Y\|_{\ell^1}+2(h-1)Na+hNa+r\) terms before the word contributions.
The size is asymptotic to \(2hNa\), giving the excess \(3/2\) in the coefficient ratio.
The diagonal Gram blocks in the square of the self-adjoint dilation have identical spectral measures off zero, and the dilation doubles the coefficient count, giving (1) and (2).
Taking the limit in (1) transfers a lower bound per coordinate unchanged.

For an invertible matrix no row vanishes, so \(k\le m\), and a first gate using just one signed translate starts each row sum.
With \(s\le m\) gates there are at most \(2s+k\) uses including outputs.
Ordering the copies immediately after their source gives a unit triangular auxiliary block even for repeated inputs.
Each gate row has at most three terms, and each copy occurs in its defining equation, its use and at most one subsequent copy equation.
An original input or gate variable needs at most its own defining occurrence and one in its first copy equation.
The resulting size is at most \(2k+3s\le5m\).
Elimination therefore preserves bounded invertibility and the logarithm.
Permuting and removing zero rows and columns preserves the positive singular distribution, and the larger remaining count \(k'\) is at most the coefficient count of the nonzero matrix.
Thus (1) and the upper limit in (2) give the factor \(5C'(\|T\|_{\ell^1}+2k')\le15C'\|T\|_{\ell^1}\) in the loss.
The zero matrix has logarithm zero.
The reverse implication uses the count \(3k\).
A cyclically reduced word involving both factors has powers of increasing reduced length, so the free product preserves torsion-freeness when required.

### Sources and scope

I checked the shift and copy arguments directly, then compared the relevant passages of [R687](Yin_R_A0687_v1.md#elimination-and-the-kernel) and [R424](Yin_R_A0424_v1.md#elimination-and-reduction-to-five-permutations).
The graph estimates and the subsequent circuit encoding in the respective claims are unnecessary here.
The [earlier injectivity construction](../../claims/Yin_C_A0461_v1.md#any-jump-and-an-injective-matrix-of-determinant-zero) supplies context only.
I found no outstanding source issue for the argument.
I accepted the bounded determinant results at the inspected scope of FK52 and HS07 below, checking their recorded proofs and the trace conversion without reopening the original articles.
Scaling the tracial state to the summed trace restores the inherited mass on each corner.
Multiplicativity for the ordinary determinant applies to invertible eliminations, while the singular chain uses triangularity only after separating its reducing kernel copies.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0773_v1.md#decision-initial) | Whole proposal at the specified blob and all selected mathematical inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0773_v1.md#statement) | Both limits, transfer at the same rate and equivalence in each group class. |
| [Finding](#finding) | [Free letters](../../claims/Yin_C_A0773_v1.md#a-lower-norm-estimate-using-free-letters) | Projection compression, (3), conjugates and passage to the enlarged group. |
| [Finding](#finding) | [Chain](../../claims/Yin_C_A0773_v1.md#closing-one-end-of-a-chain) | Kernel, (4)–(5) and bounded invertibility at each size. |
| [Finding](#finding) | [Logarithms](../../claims/Yin_C_A0773_v1.md#the-lower-and-upper-logarithms) | Both comparisons, zero atom, order of limits and (6)–(8) including negative infinity. |
| [Finding](#finding) | [Linearization](../../claims/Yin_C_A0773_v1.md#linearization-and-the-coefficient-count) | Invertible pivots, word lengths, coefficient count and dilation. |
| [Finding](#finding) | [Sparse test](../../claims/Yin_C_A0773_v1.md#three-terms-per-row-and-column) | Both implications, trimming, constants and torsion-free scope. |
| [Finding](#finding) | [C736](../../claims/Yin_C_A0736_v1.md#eliminating-the-word-variables) | Equation (6) for the shift on a self-adjoint diagonal with inherited trace. |
| [Finding](#finding) | [FK52](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Bounded products and the traced derivative in the finite tracial setting. |
| [Finding](#finding) | [HS07](../literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Proposition 2.24 for bounded triangular operators on invariant corners, including shears. |
| [Finding](#finding) | [C482](../../claims/Yin_C_A0482_v1.md#reduction-to-three-terms-in-each-row-and-column) | Acyclic copy equations, row and column counts and the size before padding. |
