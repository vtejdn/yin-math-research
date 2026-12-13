---
author: Yin
---
# A logarithmic bound on one group controls the heights of algebraic specializations

This is the main agent's argument for Yin on 13 December 2026 UTC for the [complexity question in A0006](../tasks/Yin_T_A0006_v2.md#contract) and the [coefficient comparison in S24](../strategies/Yin_S_A0024.md#route).
It adapts the independent adjoint variables of [C471](Yin_C_A0471_v1.md#statement) to a lower bound that permits negative logarithms.
The extra coordinates here are finite matrices on the same group.

## Statement

Let \(G\) be a discrete group.
Use left convolution, the group trace summed on the diagonal, the regular rank and the logarithmic Fuglede–Kadison determinant \(\mathcal P\) with zero singular values omitted.
Assume there is a constant \(C\ge0\) such that
\[
        \mathcal P(W)\ge-C N\log(2+\|W\|_{\ell^1})
                \qquad(N\ge1,\ W\in M_N(\mathbb ZG)),               \tag{1}
\]
where the norm is the sum of absolute coefficients over the entries and group labels.
Fix an integral group-ring matrix polynomial \(A(x_1,\ldots,x_n)\) of total degree at most \(a\), padded with zeros to size \(k\).
Let \(s\ge1\) bound the number of entry and group label pairs in \(A\), and \(M\ge1\) bound the sum of the absolute integer coefficients, counting the monomials separately.

Let \(\beta\in K^n\) for any number field \(K\) of degree \(d\), let \(O\) be its ring of integers, and put
\[
 J=\{u\in O:u\beta_i\in O\text{ for all }i\},\qquad
 H=\log(sM)+\frac ad\left(\log[O:J]+\sum_{\sigma:K\hookrightarrow\mathbb C}
                                 \log^+\|\sigma\beta\|_\infty\right),
\]
where \(\log^+ t=\log\max(1,t)\).
Then
\[
       \sum_{\sigma:K\hookrightarrow\mathbb C}\mathcal P(A(\sigma\beta))
                    \ge -kd\big((C+1)H+\log s\big).                \tag{2}
\]
No invariance of the ranks at different embeddings is required.
The constant \(C\) is used only on \(G\).

## Argument

### Finite shifts and the rank of the product

Write \(B=A(\beta)=\sum_{i=1}^m b_i g_i E_{u_i v_i}\), one nonzero scalar coefficient per pair of entry and group label.
We can assume \(1\le m\le s\), since the zero case is immediate.
Use commuting formal variables \(z_i\) to form
\[
           D(z)=\sum_{i=1}^m z_i g_i^{-1} E_{v_i u_i},
           \qquad T(z)=D(z)B.
\]
At the embedding \(\sigma\), write \(B_\sigma=\sigma B\) and \(r_\sigma=\operatorname{rk}_G B_\sigma\).
For a positive integer \(l\) set \(q=(l+1)^2\) and \(b=q^m\).
Let \(S_i\) be the permutation matrix of the positive unit shift in coordinate \(i\) of \((\mathbb Z/q)^m\), with columns indexed by the input sites.
Write
\[
         U_{\sigma,l}=\big(D(S)(I_b\otimes B_\sigma)\big)^l
\]
using the site coordinate first.
If \(R_{\sigma,l}\) is its rank, then
\[
                 (q-l)^m r_\sigma\le R_{\sigma,l}\le b r_\sigma .
                                                                    \tag{3}
\]
The right inequality follows from the first factor applied to an input.
For the lower bound restrict the input to polynomials of degree less than \(q-l\) in each separate variable, using their coefficients as site coordinates.
During multiplication by \((D(z)B_\sigma)^l\) no exponent reaches \(q\), so there is no wrap around.
The maximum rank of this last matrix polynomial is \(r_\sigma\).
Indeed the point with \(z_i=\overline{\sigma b_i}\) gives \((B_\sigma^*B_\sigma)^l\), and the rightmost \(B_\sigma\) bounds all ranks.
By [polynomial rank interpolation](Yin_C_A0128_v1.md#interpolation-on-the-coordinate-ring), torus points of maximum rank have full measure.
Here a countable union of proper closed subvarieties has measure zero by the one-variable root bound and Fubini.
Select \((q-l)^m\) such points at which evaluation on the input polynomial space is invertible.
They exist because no nonzero polynomial vanishes on all the maximum-rank torus points.
Evaluating the output at these same points gives the direct sum of the specialized products composed with this invertible evaluation on the input.
This proves (3).

### Upper bound on the logarithm with a small rank loss

For \(0<\epsilon<1\) put
\[
      L_\epsilon(B_\sigma)
         =\tfrac12\operatorname{tr}\log(B_\sigma^*B_\sigma+\epsilon I)
                      -\tfrac12(k-r_\sigma)\log\epsilon .
\]
Then \(L_\epsilon(B_\sigma)\downarrow\mathcal P(B_\sigma)\) as \(\epsilon\downarrow0\).
We claim
\[
 \frac{\mathcal P(U_{\sigma,l})}{bl}
      \le L_\epsilon(B_\sigma)+k\log s
              +\tfrac12(r_\sigma-R_{\sigma,l}/b)|\log\epsilon| .     \tag{4}
\]
Start with the orthogonal complement of the kernel of the product.
Follow its range closure after each successive factor, alternating \(I_b\otimes B_\sigma\) and \(D(S)\).
Each projection has trace \(R_{\sigma,l}\) because no intermediate rank can increase and the final rank equals the initial one.
Each restricted factor is therefore injective with dense range between the indicated spaces.
Identify these spaces by polar partial isometries, preserving the trace.
The [bounded multiplicative formula](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) expresses the omitted-zero logarithm as the sum of the ordinary logarithms of these restrictions, also when a summand is \(-\infty\).
Each \(D(S)\) has norm at most \(s\), so it contributes at most \(bk\log s\).

For a restriction of \(I_b\otimes B_\sigma\) let \(e\) be the corresponding input projection and let \(X=I_b\otimes(B_\sigma^*B_\sigma+\epsilon I)\).
The ordinary logarithm of this restriction is at most \(\tfrac12\operatorname{tr}_e\log(eXe)\) by the spectral calculus.
The other Schur pivot of \(X\) is the inverse of \((1-e)X^{-1}(1-e)\) on that corner, hence at least \(\epsilon(1-e)\).
The [triangular determinant formula](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) yields
\[
 \tfrac12\operatorname{tr}_e\log(eXe)
 \le \tfrac12\operatorname{tr}\log X-\tfrac12(bk-R_{\sigma,l})\log\epsilon
 = b L_\epsilon(B_\sigma)+\tfrac12(br_\sigma-R_{\sigma,l})|\log\epsilon| .
\]
Summing over \(l\) repetitions proves (4).
The error on the right tends to zero at fixed \(\epsilon\) by (3).

### A multiplier balanced at the embeddings

Set \(\rho_\sigma=sM\max(1,\|\sigma\beta\|_\infty)^a\).
The sum of absolute coefficients of \((D(z)B_\sigma)^l\), including the monomials, is bounded by \(\rho_\sigma^l\) by submultiplicativity.
In addition, each coefficient before applying \(\sigma\) carries \(J^{al}\) into \(O\).
By the [number field calculation](Yin_C_A0471_v1.md#paying-only-for-the-denominator-ideal), \([O:J^{al}]=[O:J]^{al}\).
This ideal identity uses only the Dedekind property.
The embedded ideal in the product of the real places and one copy of \(\mathbb C\) per complex pair is a full lattice of covolume \([O:J]^{al}\) times that of \(O\).

Choose \(u_l\ne0\) in this ideal with
\[
                |\sigma u_l|\,\rho_\sigma^l\le C_K e^{lH}
                         \quad\text{for all }\sigma ,              \tag{5}
\]
where \(C_K\ge1\) is independent of \(l\).
Indeed \(\rho_{\bar\sigma}=\rho_\sigma\), and the product over all \(d\) embeddings of \(e^{lH}/\rho_\sigma^l\) is \([O:J]^{al}\).
Take a box with the corresponding lengths times a common constant, using each complex length for both real directions.
For a sufficiently large constant its volume exceeds the lattice covolume.
Two points in it differ by a nonzero lattice vector by integrating the lattice count on a fundamental domain.
The factor \(\sqrt2\) for complex pairs can be included in \(C_K\).
This is [Blichfeldt's principle, VauND, Theorem 3.8](../literature/pdf/VauND.pdf#page=4).

### Applying the lower bound on the original group

Represent the coefficients of \(u_l T(S)^l\) by multiplication on one fixed integral basis of \(O\).
The resulting \(W_l\) is integral over \(G\) and has size \(N=kbd\).
The scalar matrix evaluating the basis at the embeddings diagonalizes all the multiplication maps, since the extension is separable.
This basis change repeated at each coordinate has operator norm and inverse norm bounded independently of \(l\).
By the [change of metric formula](Yin_C_A0347_v7.md#pseudodeterminants-under-a-change-of-metric), the omitted-zero logarithm differs from that of the direct sum of \((\sigma u_l) U_{\sigma,l}\) by at most \(C'_K kbd\), with a constant depending on the fixed basis.
In particular a value of \(-\infty\) in any summand would contradict (1).
The upper bound \(\log|\sigma u_l|\le lH+\log C_K\) from (5) gives
\[
          \mathcal P(W_l)
          \le \sum_\sigma \mathcal P(U_{\sigma,l})
                        +kbd(lH+\log C_K+C'_K).                     \tag{6}
\]
For the coefficient norm the same diagonalization on a single scalar bounds the sum of absolute entries of its multiplication matrix by a constant depending on the basis times the sum of the absolute values of its conjugates.
Replacing a scalar monomial in the shifts by a permutation matrix costs a factor of \(b\) in this norm.
Summing before any collection of terms, (5) gives
\[
               \|W_l\|_{\ell^1}\le C''_K b d e^{lH}.
\]
In particular \(\limsup_l l^{-1}\log(2+\|W_l\|_{\ell^1})\le H\), because \(b=(l+1)^{2m}\) with \(m\) fixed.

Use (1) on the left of (6), divide by \(bl\), and use (4) on the right.
First let \(l\to\infty\), keeping \(\epsilon\), the tuple, the field and the basis fixed.
We get
\[
                    -CkdH
             \le\sum_\sigma L_\epsilon(B_\sigma)+kd\log s+kdH .
\]
Decreasing \(\epsilon\) to zero proves (2).
All dependence on the chosen integral basis has disappeared before varying \(K\).
In particular the proof has used linear growth of the allowed loss in matrix size in (1).
It gives no such inference from individual finiteness alone.

## Current assessment

[Selected decision](#decision-reviewed-weighted-lattice)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-13T17:57 |
| status | open |
| reason | The fixed-group argument with a polynomial number of sites and a balanced multiplier awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The uniform lower bound (2) over every field and tuple under (1) on one group. |
| argument | [Argument](#argument) | No wrap on the inner box, product restrictions, loss of rank, simultaneous multiplier and coefficient norm after scalar restriction. |
| dependency | [C128](Yin_C_A0128_v1.md#interpolation-on-the-coordinate-ring) | The polynomial rank maximum outside a countable union of proper algebraic subsets. |
| dependency | [C471, ideal identity](Yin_C_A0471_v1.md#paying-only-for-the-denominator-ideal) | Only (6) and its number field hypotheses, independent of the determinant bound. |
| dependency | [Change of metric](Yin_C_A0347_v7.md#pseudodeterminants-under-a-change-of-metric) | Change of basis with an error at most a constant times the matrix size. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Ordinary logarithms of the restricted factors on their supports. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Determinant of a positive invertible block by Schur pivots. |
| support | [VauND](../literature/pdf/VauND.pdf#page=4) | Theorem 3.8 for the lattice box argument proved directly above. |
| support | [C471](Yin_C_A0471_v1.md#powers-retaining-their-full-initial-rank) | Origin of the independent variables for the adjoint, used here on finite boxes. |

### Decision reviewed-weighted-lattice

| Field | Value |
| --- | --- |
| date | 2026-12-13T18:08 |
| status | proved |
| reason | The rank estimate in a finite box and the weighted lattice bound yield (2) under (1), with a nonnegative integer degree bound and a constant independent of the number field. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The uniform lower bound (2) over every field and tuple under (1) on one group. |
| argument | [Argument](#argument) | No wrap on the inner box, product restrictions, loss of rank, simultaneous multiplier and coefficient norm after scalar restriction. |
| dependency | [C128](Yin_C_A0128_v1.md#interpolation-on-the-coordinate-ring) | The polynomial rank maximum outside a countable union of proper algebraic subsets. |
| dependency | [C471, ideal identity](Yin_C_A0471_v1.md#paying-only-for-the-denominator-ideal) | Only (6) and its number field hypotheses, independent of the determinant bound. |
| dependency | [Change of metric](Yin_C_A0347_v7.md#pseudodeterminants-under-a-change-of-metric) | Change of basis with an error at most a constant times the matrix size. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Ordinary logarithms of the restricted factors on their supports. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Determinant of a positive invertible block by Schur pivots. |
| support | [VauND](../literature/pdf/VauND.pdf#page=4) | Theorem 3.8 for the lattice box argument proved directly above. |
| support | [C471](Yin_C_A0471_v1.md#powers-retaining-their-full-initial-rank) | Origin of the independent variables for the adjoint, used here on finite boxes. |
| review | [Independent finding R417](../audits/reviews/Yin_R_A0417_v1.md#finding) | Full conditional estimate, including the sole ideal identity imported from C471 and the order of the limits. |
