---
author: Yin
---

# Two positive regularizations at a gapped coefficient recover the omitted logarithm

The difference of two regularized logarithms recovers the logarithmic integral off zero in a limit without measuring the mass at zero.
For an entire family, taking the infimum before this limit recovers the infimum exactly, even if it is negative infinity.
The same pencil recovers the kernel projection by a strong limit of contractions and the nullity by a logarithmic slope.

I derived the tests on 25 December 2026 UTC for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract), [A0004](../tasks/Yin_T_A0004_v2.md#contract) and [A0003](../tasks/Yin_T_A0003_v3.md#contract) along [S49](../strategies/Yin_S_A0049.md#route) and [S3](../strategies/Yin_S_A0003.md#route).
They use [C1876](Yin_C_A1876_v1.md#statement) for a constant input with at most three terms at each vertex.
The perturbation of the gapped matrix has a scalar zero-one coefficient matrix independent of the group labels.

## Statement

Take a square matrix \(B\) of size \(s\) over a discrete group \(\Gamma\), given by at most three signed group elements per row and per column.
Use its constant polynomial in [C1876](Yin_C_A1876_v1.md#the-two-sets-of-positions), with \(d=3\), \(m=7\), \(14s\le N\le20s\).
Write
\[
  H(u)=I-P-Q+(1-u)Q^2,\qquad
  G_h(X)=\tfrac12\mathrm t\log(X^* X+h^2 I),\qquad
  L_j(u)=G_{u^{2+j}/14}(H(u)) \quad(j=1,2).
\]
Here \(\mathrm t\) denotes the summed trace in each size and \(u,h>0\).
Use the constant column isometry \(F\) of C1876 onto the kernel of \(H(0)\).
Let \(\nu(B)\) be the kernel dimension and \(\mathcal P(B)\) the logarithmic integral over positive singular values in the summed trace.

As \(u\downarrow0\), for each test
\[
  \frac{L_j(u)}{\log u}\ \longrightarrow\ 2s+j\nu(B),\qquad
  D(u):=2L_1(u)-L_2(u)-2s\log u\ \longrightarrow\ \mathcal P(B).    \tag{1}
\]
Uniformly for \(0<u\le c\), with absolute constants,
\[
           |L_j(u)-2s\log u-G_{u^j}(B)|\le C s u,\qquad
           D(u)\ge\mathcal P(B)-3C s u.                             \tag{2}
\]
For every nonempty family of tests with varying groups, markings or sizes,
\[
            \lim_{u\downarrow0}\inf\frac{D(u)}s
                       =\inf\frac{\mathcal P(B)}s ,                 \tag{3}
\]
where the infima range over the family and \(-\infty\) is allowed.
No uniform convergence of the two slopes in (1) is required.

For \(a>0\) put \(K_a(X)=a^2(X^*X+a^2 I)^{-1}\).
In operator norm
\[
      \|K_{u^3/14}(H(u))-F K_u(B) F^*\|\le C u .                    \tag{4}
\]
Thus the strong limit on the left before subtraction is \(F p_{\ker B} F^*\).
The projection \(p_{\ker H(u)}\) itself tends to this value in norm with error at most \(C u\).
All assertions also hold for complex weights of modulus at most one on the input terms, allowing those weights up to signs in \(P\).

Consequently the following tests suffice and are necessary.

* For individual finiteness in A0006 test finiteness of the second limit of (1) on the signed inputs.
  For uniform lower bounds in the size and coefficient sum, test finiteness from below in (3) at each fixed \(s\) on the signed inputs.
  These equivalences hold separately for each group, for the torsion-free class and for all groups.
* For A0004 test integrality of the \(j=1\) slope in (1) just for signed inputs on finitely presented torsion-free groups.
  The same test on all torsion-free groups characterizes [A0001](../tasks/Yin_T_A0001_v1.md#contract).
* For complete deletion in A0003 on any fixed finitely generated torsion-free group, test membership of the entries of the strong limit of (4) in the division closure of \(\mathbb C\Gamma\), using the complex weights.
  Equivalently test the norm limit of the kernel projections above.
  Only the distinguished coefficient has been prescribed to be gapped.

## Argument

### Common bounds

The signed case uses the orthogonal Schur calculation of [C1876](Yin_C_A1876_v1.md#uniform-estimates-in-polynomial-degree).
Here and below identify the \(s\) coordinates with the subspace given by \(F\).
For complex weights of modulus at most one the same calculation applies for the following reasons.
The steps \(P,Q\) still have norm at most one.
In the product \(PQ\) the cycles have unchanged entries one and the other edges are isolated with weights of modulus at most one.
The latter blocks of \(I-PQ\) have full logarithm zero by triangularity and inverse norm at most two.
The two matrices \(I+P,I+Q\) are still unit triangular in their respective path orders.
On the cycles and their \(Q\)-images the two kernel lifts in [C1875](Yin_C_A1875_v1.md#the-two-kernel-volumes) are unchanged, since all the weights on these alternating edges are one.
Thus \(H(0)\) has the same two kernels, gap bound and complementary logarithm \(s\log14\) as in C1876.
The constant polynomial elimination there is valid for these weights, and the proof of its uniform bounds uses only the gap, the common isometry, the norm bounds and the exact Schur identity.
This gives, in the orthogonal decomposition by \(F\),
\[
 H(u)=M(u)\big((u^2 B/14)\oplus D_0(u)\big)R(u),\qquad
                  M(u),R(u)=I+O(u),                                \tag{5}
\]
where \(D_0(u)\) is the complementary compression of \(H(u)\) with inverse bounded by an absolute constant for small \(u\).
All errors in (5) are in operator norm.

For a left or right multiplier \(I+O(u)\), each singular value changes by a factor between \(1-C_1 u\) and \(1+C_1 u\) in decreasing singular value coordinates, by [C1867](Yin_C_A1867_v1.md#logarithms-and-singular-values) applied also to the inverse multiplier.
Zeros stay zero, so at any \(a>0\) the trace change of the regularized logarithm is \(O(Nu)\) by scalar comparison.
On the complementary block the change from \(D_0(0)\) to \(D_0(u)\) has the same bound since the gap permits a multiplier of the same form.
Regularization at \(a=u^{2+j}/14\) costs \(O(Na^2)\) there by the gap.
The first block gives exactly \(s(2\log u-\log14)+G_{u^j}(B)\).
Adding the complementary value \(s\log14\) proves the first inequality of (2).

### Keeping a zero singular value at zero cost

For \(\|B\|\le3\), \(G_{u^j}(B)/\log u\to j\nu(B)\) by bounded convergence in singular values, giving the slopes.
For the remaining limit use
\[
             \varphi_u(x)=\log\frac{x^2+u^2}{\sqrt{x^2+u^4}},
                               \qquad 0<u\le1,\quad 0\le x\le3 .
\]
For all these parameters \(\varphi_u(0)=0\), while for \(x>0\) it converges to \(\log x\) and is at least \(\log x\), by squaring and comparing the two positive expressions.
It is at most \(\log4\), since the ratio is at most \(x+1\).
Thus its integral is at least \(\mathcal P(B)\) and has upper limit at most that value by Fatou applied after subtraction from \(\log4\).
The integral is exactly \(2G_u(B)-G_{u^2}(B)\), proving (1) and (2).
For (3), taking infima in (2) gives a lower limit at least \(\inf\mathcal P(B)/s\).
The upper limit is at most the value for each fixed test by (1).

### Recovering the projection

In (5) let \(X\) denote the block diagonal matrix.
For any regularization \(a>0\),
\[
 K_a(M X R)=a^2 R^{-1}
      \big(X^* M^*M X+a^2 R^{-*}R^{-1}\big)^{-1} R^{-*}.
\]
The middle positive operator before inversion lies between \(1\pm C_2 u\) times \(X^*X+a^2 I\).
By inverse order and \(0\le K_a(X)\le I\), the displayed operator differs from \(K_a(X)\) in norm by \(O(u)\), uniformly in \(a\).
For \(a=u^3/14\) the first block gives exactly \(K_u(B)\) and the complementary block has norm \(O(a^2)\).
This proves (4), with the strong limit following by the spectral theorem.
For fixed \(u>0\) pass instead to \(a\downarrow0\) in the uniform comparison with \(K_a(X)\).
Strong convergence preserves the norm upper bound and gives the asserted estimate for the actual kernel projection.

### The three tests

For completeness the sparsity reduction works over the original group.
Split each input variable into a chain of copies, one per use and at least one, enforcing consecutive equalities.
Give each term of each row its own copy.
Compute long sums by successive additions in new variables, one defining row per variable, leaving a final equation of length at most three.
In every column each copy occurs at most once in an addition or final row and at most twice in the equality rows.
Each partial sum occurs at most twice.
For complex inputs first multiply the whole matrix by a nonzero scalar making every term have modulus at most one.
For integral inputs use unit signed terms with multiplicity.
These are the [three-term operations of C1603](Yin_C_A1603_v1.md#fixing-every-other-entry).
Every new variable has a unit pivot and is determined by the old inputs, leaving the original system on elimination.
This preserves nullity.
Use zero padding to square a rectangular system when needed, tracking added kernel coordinates explicitly.

At bounded original size and integral coefficient sum the enlarged sizes and the norms of the elimination matrices and their inverses are bounded by functions of those bounds, since only a bounded number of additions and unitary labels occur.
Thus both determinant tests transfer by [the coordinate inequality of C1192 (3)](Yin_C_A1192_v1.md#a-bound-for-changing-coordinates), while the sparse inputs themselves have coefficient sum at most \(3s\).
This gives the first assertion by (1) and (3).
For the second, the integral rank tests suffice for complex strong Atiyah separately in both classes by [C779](Yin_C_A0779_v1.md#three-equivalent-tests), and \(2s\) is integral.

For the third, membership of the limit in the matrix ring over the division closure is equivalent to membership of \(p_{\ker B}\), since \(F\) is a scalar isometry.
Membership of the kernel projection transfers both ways through the sparsity reduction by the two graph formulas of [C1876](Yin_C_A1876_v1.md#projection-and-logarithm-at-the-other-coefficients).
Indeed the lift keeps the original variables, copies them and appends their finite partial sums, so its entries are in \(\mathbb C\Gamma\) and its inverse on the kernel is coordinate restriction.
Zero padding only adds known projections.
Now use the [matrix kernel criterion of C137](Yin_C_A0137_v1.md#the-number-of-auxiliary-vectors) for complete deletion.

## Current assessment

[Selected decision](#decision-reviewed-two-regularizations)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-25T05:42 |
| status | open |
| reason | The order of the infimum and limit, the complex weighted version and the equivalences for the three tests await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The two regularizations, dimension-free errors per coordinate and the three tests including their scopes. |
| argument | [Argument](#argument) | Relative control of the small block, scalar cancellation, uniform comparison of regularized inverses and sparse reductions. |
| dependency | [C1876](Yin_C_A1876_v1.md#decision-reviewed-polynomial-splitting) | Polynomial construction, graph projections and orthogonal elimination bounds. |
| dependency | [C1875](Yin_C_A1875_v1.md#decision-reviewed-quadratic-concentration) | Kernel lifts on the unweighted cycles. |
| dependency | [C1867](Yin_C_A1867_v1.md#decision-reviewed-circle-powers) | Singular value bounds under multiplication. |
| dependency | [C1603](Yin_C_A1603_v1.md#decision-reviewed-single-moving-power) | Sparsity by chains of copies and additions. |
| dependency | [C1192](Yin_C_A1192_v1.md#decision-reviewed-unit-intervals) | Bounded changes of variables for the omitted logarithm. |
| dependency | [C779](Yin_C_A0779_v1.md#decision-reviewed-corner-transfer) | Integral rank tests in the two torsion-free classes. |
| dependency | [C137](Yin_C_A0137_v1.md#decision-two-vanishing-tests) | The matrix kernel projection criterion for complete deletion. |

### Decision reviewed-two-regularizations

| Field | Value |
| --- | --- |
| date | 2026-12-25T05:45 |
| status | proved |
| reason | I accept the proof after R1840 confirmed the uniform comparison, the family infimum including divergence and the two orders of limits for the kernel. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The two regularizations, dimension-free errors per coordinate and the three tests including their scopes. |
| argument | [Argument](#argument) | Relative control of the small block, scalar cancellation, uniform comparison of regularized inverses and sparse reductions. |
| dependency | [C1876](Yin_C_A1876_v1.md#decision-reviewed-polynomial-splitting) | Polynomial construction, graph projections and orthogonal elimination bounds. |
| dependency | [C1875](Yin_C_A1875_v1.md#decision-reviewed-quadratic-concentration) | Kernel lifts on the unweighted cycles. |
| dependency | [C1867](Yin_C_A1867_v1.md#decision-reviewed-circle-powers) | Singular value bounds under multiplication. |
| dependency | [C1603](Yin_C_A1603_v1.md#decision-reviewed-single-moving-power) | Sparsity by chains of copies and additions. |
| dependency | [C1192](Yin_C_A1192_v1.md#decision-reviewed-unit-intervals) | Bounded changes of variables for the omitted logarithm. |
| dependency | [C779](Yin_C_A0779_v1.md#decision-reviewed-corner-transfer) | Integral rank tests in the two torsion-free classes. |
| dependency | [C137](Yin_C_A0137_v1.md#decision-two-vanishing-tests) | The matrix kernel projection criterion for complete deletion. |
| review | [R1840](../audits/reviews/Yin_R_A1840_v1.md#finding) | Independent inspection of both regularizations, the projection estimates and all three applications. |
