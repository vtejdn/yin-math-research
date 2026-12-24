---
author: Yin
---
# Rank and logarithm under substitution of two equally acting lifts

## Finding

At 2026-12-24T01:28 UTC I independently checked the entire [C1534 proposal](../../claims/Yin_C_A1534_v1.md#decision-initial) dated 2026-12-24T01:26 UTC for Yin.
I worked in a separate agent context and took no part in developing the proof.
I received the fixed proposal and consulted its mathematical inputs at the uses below, with no development discussion, author defense or prior verdict on this proposal.

**The argument passes at the stated interfaces.**
The rank comparison for \(n>0\) uses the one-variable polynomial conclusion of [C1533](../../claims/Yin_C_A1533_v1.md#statement).
I checked that invocation as a premise only.
Its supplied [initial decision](../../claims/Yin_C_A1533_v1.md#decision-initial) is open, so adoption of the entire result requires separate resolution of that premise.
This finding covers the proof in C1534 and makes no Task completion assessment.

### Coefficients and powers

The common left denominator is injective with affiliated inverse in either algebra.
The inequality \(EA_sA_s^*E\le I\) proves boundedness, and multiplication by \(E\) preserves the rank of the whole rectangular sum.
Only the rank argument uses this modification, so it leaves the later arithmetic hypotheses intact.
For \(u=g^{-1}h\), the common action makes \(u\) commute with \(M\), and \(\tau(pu^r)=0\) for \(r\ne0\) since \(x^{-1}y\) has infinite order.
The circle mean of \(\log|\alpha+\beta z|\) is finite even at equal moduli.
On identifying \(\sigma^i(p)\) with \(p\), each successive factor has inherited logarithm \(\tau(p)\log R\).
Taking \(p=I\) shows that the factors are logarithmic units.
The absolute square of the product commutes with \(p\), so adding the corner logarithms computes exactly the trace in (4), including \(j=0\).
This also permits clearing negative Laurent exponents by a common right power for rank comparisons.

### Cyclic degree

The relation exponents form a subgroup of \(\mathbb Z\), so a relation of exponent \(n\) exists and gives the claimed inner action.
The two variables \(S_W\) commute with \(M\).
In each normalized central corner the potential of \(S_T\) at \(w\) equals that of \(c^nS_T\) at \(c^nw\) minus \(n\log c\).
For fixed \(c\) with both rescaled moduli at least one, C1531 therefore gives a uniform finite lower bound for each \(w\), using its separate formula at zero.
For \(S_v\) every nonzero power has nonzero height, giving the Haar potential \(\log\max(1,|w|)\).
These bounds supply C1533 (3) for one variable in each algebra, which suffices for the common maximum rank of \(C\).
The locally indicable example satisfies C1526's second hypothesis by intersecting each nontrivial two-generator subgroup with the subgroup of index at most five.
The intersection is finitely generated and infinite by finite index and torsion-freeness.
Local indicability then gives a surjection onto \(\mathbb Z\).

The degree characters preserve the trace and fix all coefficients, so diagonalizing the shift multiplies the singular law by \(n\).
For \(j+s=i+ln\) the left and right changes of basis give \(\sigma^{-i}(A_s)W^{ln}\), with \(W^{ln}=a^l S_W^l\) since \(S_W\) commutes with \(a\).
This checks the order of every factor in (5) without commuting \(a\) through a coefficient.
Thus the common block rank proves (1).

For integral data these blocks retain Gaussian integer coefficients and C1531 gives the nonnegative starting logarithm.
Every term with \(l>0\) has \(i\le j+d-n\le d-1\).
The other terms have \(i\ge j\), so C1532 applies after deleting \(\min(d,n)\) rows of blocks.
Its means \(j\log R\) increase weakly from zero and its norm cost is at most \((n-1)\log(|\alpha|+|\beta|)\).
Dividing the total cost by \(n\) gives the row bound, including zero cost for \(n=1\) or \(d=0\).
The coefficient of \((T^*)^s\) on the left in the adjoint is \(\sigma^{-s}(A_s^*)\), and \(\sigma^n(a)=a\) gives \(a(T^*)^n=S_T^*\).
In each central corner the adjoint potential at \(w\) is the original one at \(\bar w\).
Thus C1530 applies with the same weight on the test \(z\), the balance at infinity and zero cost, including at the origin.
This gives the column bound without assuming that C1526's first hypothesis survives reversing both generators.
Taking the better bound gives (3), with a uniform estimate since \((n-1)\min(d,n)/n\le d\).

For a full rank square submatrix of size equal to the entire rank, (1) preserves both ranks and C1532 cancels the diagonal logarithms exactly on the square.
Compression by the row and column selections cannot increase positive singular tails.
Equality of total positive masses consequently transfers the lower bound to the entire matrix.
Rank zero gives an empty logarithmic integral.

### Integer degree

The truncated section has \(i=j+s\) and its transformed entries \(\sigma^{-i}(A_s)\) are identical for both choices of \(W\).
For the central polynomial with coefficients \(A_s W^s\), the degree character gives constant rank on the circle, hence maximum rank \(\rho_W\) there by C1512.
In one variable \(D_N=N\), so C1512 (3) and deletion of at most \(md\) scalar rows give
\[
       N\rho_W-md\le\operatorname{rk}L_{W,N}\le N\rho_W+md.
\]
This proves (1) in this case and gives convergence of the normalized kernel masses to \(k-\rho_T\).
Padding and realification double the omitted logarithm of the Gaussian integer array, and C1532 with no deleted rows preserves its nonnegative lower bound.
In each fixed moment, a shift word of nonzero displacement has zero diagonal, while a word of zero displacement loses only a bounded number of boundary sites.
Invariance under every degree character forces the group trace of each term with nonzero displacement to vanish.
Uniform norm bounds therefore give weak convergence on a common compact interval.
The integral of \(\log\max(t,\epsilon)\) less the kernel mass times \(\log\epsilon\) dominates the section logarithm and converges at fixed \(\epsilon>0\).
Decreasing \(\epsilon\) to zero proves (2) by monotone convergence after subtracting from a common upper bound.

### Source scope

I found no missing source input at the uses checked.
I used the existing Haagerup–Schultz author-edition records for logarithmic multiplicativity and the Brown potential formula at statement and applicability depth.
The corner traces become states upon division by \(\tau(p)\), and bounded inputs have integrable positive logarithm.
I did not re-audit the original source proofs or the entire proofs of the prerequisite claims.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1534 statement](../../claims/Yin_C_A1534_v1.md#statement) | All hypotheses, the subgroup example, (1)–(3) and the full rank submatrix improvement. |
| [Finding](#finding) | [C1534 argument](../../claims/Yin_C_A1534_v1.md#argument) | Whole proof in both degree cases, including (4), (5), the adjoint, compression and the limiting argument. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithmic units and multiplicativity on identified corners. |
| [Finding](#finding) | [C1503](../../claims/Yin_C_A1503_v1.md#decision-reviewed-three-term-descent) | Locally indicable example of index at most five. |
| [Finding](#finding) | [C1512](../../claims/Yin_C_A1512_v1.md#decision-reviewed-tensor-ranks) | Scalar generic rank on the circle and the one-variable coefficient list estimates. |
| [Finding](#finding) | [C1513](../../claims/Yin_C_A1513_v1.md#decision-reviewed-tensor-cost) | Positive singular tails under compression at equal rank. |
| [Finding](#finding) | [C1518](../../claims/Yin_C_A1518_v1.md#decision-reviewed-signed-polynomials) | Zero padding and realification for Gaussian integers over the kernel. |
| [Finding](#finding) | [C1519](../../claims/Yin_C_A1519_v1.md#decision-reviewed-reduced-potentials) | Circle mean including equal scalar moduli. |
| [Finding](#finding) | [C1526](../../claims/Yin_C_A1526_v1.md#decision-reviewed-fixed-weights) | Two alternatives on the original marked quotient. |
| [Finding](#finding) | [C1530](../../claims/Yin_C_A1530_v1.md#decision-reviewed-central-tests) | Single-variable zero cost test for the adjoint on all central projections. |
| [Finding](#finding) | [C1531](../../claims/Yin_C_A1531_v1.md#decision-reviewed-corner-weights) | Translated power, rescaled potentials, value at zero and Gaussian integer conclusion. |
| [Finding](#finding) | [C1532](../../claims/Yin_C_A1532_v1.md#decision-reviewed-boundary-logarithm) | Monotone means, boundary count and full square cancellation. |
| [Finding](#finding) | [C1533](../../claims/Yin_C_A1533_v1.md#decision-initial) | Statement only, using (3) and (4) for a single commuting variable as a premise. |
| [Finding](#finding) | [HS07 U001](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic ring and multiplicativity in finite tracial corners via C513. |
| [Finding](#finding) | [HS07 U002](../literature/HS07/Yin_U002.md#hs07-u002) | Theorem 2.7 for the Brown potential at every scalar with normalized traces. |
