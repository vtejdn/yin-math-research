---
author: Yin
---
# Polynomial potential tests for the determinant inequality

A monic Gaussian integer polynomial gives a test on the logarithmic potential of a tensor variable.
The substitution in the matrix sections is multiplication by a root in the monomial basis, which preserves Gaussian integrality.
At infinity one can clear a negative power without changing the reduced bound.
At zero cost these tests preserve the determinant inequality for every rectangular matrix polynomial over an independent group satisfying it.

I obtained the result on 24 December 2026 UTC for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It combines [C1524](Yin_C_A1524_v1.md#statement) with the alternating products of [C1523](Yin_C_A1523_v1.md#two-sets-of-variables).

## Statement

Take a discrete group \(H\) satisfying \(\mathcal P_H(X)\ge0\) for every square integral group matrix.
Use regular traces summed on matrix diagonals, \(\ell\) for the full logarithm of the absolute value and \(\mathcal P\) for the logarithm omitting zero singular values.
Take commuting bounded \(T_1,\ldots,T_b\), \(b\ge1\), in an independent tensor factor with faithful normal tracial state, of joint Brown probability \(\nu=\bigotimes_i\mu_i\).

For each \(i\) take finitely many monic Gaussian integer polynomials \(p\) of positive degree \(m_p\) with positive weights \(\theta_{i,p}\) of total at most one, allowing the empty set, and \(c_i\ge0\).
Suppose for every \(w\in\mathbb C\)
\[
      \int\log|z-w|\,d\mu_i(z)
        \ge \sum_p\frac{\theta_{i,p}}{m_p}\log^\#|p(w)|-c_i,           \tag{1}
\]
where \(\log^\#0=0\) and \(\log^\#\) agrees with \(\log\) elsewhere.
For every rectangular Gaussian integer group matrix polynomial \(P\) over \(H\) in \(b\) central variables of respective degrees at most \(d_i\),
\[
 \begin{split}
         \operatorname{rk}P(T)&=\rho:=\max_{z\in\mathbb C^b}
                                                     \operatorname{rk}P(z),\\
         \mathcal P(P(T))&\ge-\rho\sum_i d_i c_i .                    \tag{2}
 \end{split}
\]
In particular \(\mathcal P(P(T))\ge0\) if each marginal admits (1) at arbitrarily small cost, even with different polynomials for each cost.
The coefficients in the group algebra need not commute with each other.

## Argument

### A square corner with integral rectangular coefficients

The compact support of the marginal Brown measures follows from boundedness as in [C1521](Yin_C_A1521_v1.md#coefficients-in-a-separate-algebra).
Condition (1) excludes atoms.
Any product of atomless probabilities charges no proper algebraic hypersurface, by induction in the number of variables applied to a nonzero polynomial coefficient in the last variable.
Hence [C1512](Yin_C_A1512_v1.md#statement) gives the rank in (2).

First consider a rectangular polynomial \(B\) of the stated coefficient type and degree bounds.
Suppose \(B=eBf\) coefficientwise, for projections \(e,f\) of the same trace \(h>0\) over \(\mathcal N(H)\), and let \(V\) be a fixed partial isometry with \(V^*V=e,\ VV^*=f\).
Suppose \(D=BV\) has maximum scalar rank \(h\) on \(e\).
We prove
\[
             \int \ell_e(D(z))\,d\nu(z)\ge -h\sum_i d_i c_i ,         \tag{3}
\]
using inherited trace.
As in [C1521](Yin_C_A1521_v1.md#testing-integral-directions), \(F(z)=\ell_e(D(z))\) is Borel, bounded above on compacts and has slices in the classes of C1524 with mass bounds \(h d_i\).
This uses the scalar companion formula at a point of finite logarithm for each slice admitting one.
For each coordinate add the test at infinity with the remaining weight if positive.
This turns (1) into [C1524 (2)](Yin_C_A1524_v1.md#statement).

### Realizing one integral direction

Fix one test \(p_i\) for each coordinate, with the symbol \(\infty\) allowed, and a nonzero \(v\in\mathbb Z_{\ge0}^b\).
Use the central Haar coordinates \(u_i\) of \(H\times\mathbb Z^b\).
For \(p_i\ne\infty\) let \(M_i(\xi)\) be multiplication by \(x\) on the quotient by
\[
                              p_i(x)-u_i\xi^{v_i},
\]
using the basis \(1,x,\ldots,x^{m_{p_i}-1}\).
In particular its entries are polynomials in \(\xi\) with Gaussian integer group coefficients in the central factor.
For \(p_i=\infty\) put \(M_i(\xi)=u_i\xi^{-v_i}\), a scalar Laurent monomial.
Use the finite matrices on separate tensor positions, with product size
\[
                  m=\prod_{p_i\ne\infty}m_{p_i},
            \qquad a=\sum_{p_i=\infty}d_i v_i .
\]
Then
\[
   \widehat B(\xi)=\xi^a B(M_1(\xi),\ldots,M_b(\xi)),\qquad
   \widehat D(\xi)=\widehat B(\xi)(V\otimes I_m)
\]
are polynomials.
The first has Gaussian integer group coefficients over \(H\times\mathbb Z^b\) since the power clears all negative exponents.
The second acts on the amplified corner of trace \(mh\).

For each \(0<|\xi|=e^{-t}\le1\), outside a Haar null set in \(u\), the finite polynomial equations have distinct roots since each polynomial has only finitely many critical values.
In such a fiber the matrices of multiplication are simultaneously diagonalized by evaluating at the roots in their respective tensor positions.
Indeed a polynomial of degree less than the number of roots which vanishes on all roots must vanish identically.
The resulting similarity preserves full logarithms and ranks by multiplicativity and invertibility.
It uses only a finite scalar matrix at each fixed \(u,\xi\).
We need no uniform control of its inverse.

It follows that
\[
           \ell(\widehat D(\xi))
               =m f_{\mathbf p}(tv)-mha t ,                          \tag{4}
\]
where the trace is on the amplified corner and \(f_{\mathbf p}\) uses \(F\) as in C1524.
In fact the diagonal blocks are \(\xi^a D(z)\) with \(z_i\) running through all the indicated roots or the scalar at infinity.
Haar phase invariance absorbs all phases of \(\xi\).
Spectral integration for the original bounded fiber matrices follows by taking moments of their absolute squares and then continuous logarithmic clippings from below.
This permits divergence to minus infinity.
The same reasoning gives integration of ranks by the kernel masses.
At \(\xi=1\) every coordinate law in (1) of C1524 is atomless, since a fixed point in a polynomial fiber specifies the Haar coordinate, and the expanding-circle test at time zero is Haar.
Thus \(D(z)\) has rank \(h\) almost everywhere by C1512.
The diagonalizations give \(\widehat D(1)\) rank \(mh\).

All length \(n\) lower triangular Toeplitz sections of \(\widehat B\) are Gaussian integral over \(H\times\mathbb Z^b\).
They have nonnegative omitted-zero logarithms by [C1515](Yin_C_A1515_v1.md#integrality-of-the-sections) on cyclic permanence and [C1518](Yin_C_A1518_v1.md#argument) on realification.
Right multiplication by the fixed diagonal copies of \(V\otimes I_m\) preserves the output Gram matrix by the support \(f\otimes I_m\).
Thus the sections of \(\widehat D\) have exactly the same positive singular laws and logarithms.

Apply [C1514 (1)](Yin_C_A1514_v1.md#statement) to \(\widehat D\) with any degree bound at least one.
For some \(\alpha\ge0\), its circular mean at radius \(e^{-t}\) plus \(\alpha t\) decreases to a finite nonnegative limit.
By (4),
\[
                       f_{\mathbf p}(tv)+(\alpha/m-ha)t
\]
therefore decreases to a finite nonnegative limit.
This proves (3) of C1524 with slope parameter \(\alpha/m-ha\), including the finiteness and nonnegativity at time zero.
Every test tuple and direction has been covered, so C1524 gives (3).

### Removing the corner

Use the construction of [C1523](Yin_C_A1523_v1.md#two-sets-of-variables).
Suppose \(\rho>0\), since rank zero is immediate.
Enlarge \(H\) by a central copy of \(\mathbb Z^b\) for \(A=P(u)\), independently of any coordinates used in the proof of (3).
The enlarged group still satisfies the determinant inequality by cyclic permanence.
Write \(A=V|A|\), \(e=V^*V,\ f=VV^*\).
With \(P^\sharp(w)=\sum_\beta P_\beta^* w^\beta\) and \(j\ge1\) use
\[
                   B(z,w)=A^*(P(z)P^\sharp(w))^j P(z)A^* .
\]
This polynomial satisfies the hypotheses of (3) for the enlarged group with \(h=\rho\).
Indeed \(B=eBf\), and \(BV\) attains rank \(\rho\) at the central substitution \(z=u,\ w=u^*\), hence has full generic corner rank by C1512.
Use the product of \(\nu\) and its coordinatewise conjugate law for the \(2b\) variables.
Reflection replaces each polynomial \(p\) by \(\overline{p(\bar z)}\) without changing the costs, and the two degree bounds for coordinate \(i\) are \((j+1)d_i,jd_i\).

Let \(Z,W\) be independent normal tuples with these two laws.
The integral in (3) is the full corner logarithm of \(B(Z,W)V\), so the latter has full corner rank.
By the equal-rank product estimate [C1523 (2)](Yin_C_A1523_v1.md#products-of-equal-rank) applied to \(B(Z,W)\),
\[
        -(2j+1)\rho\sum_i d_i c_i
                \le 2\mathcal P(A)+(2j+1)\mathcal P(P(Z)).
\]
Here \(P^\sharp(W)\) and \(P(Z)\) have the same positive singular law, and all factors have rank \(\rho\) by C1512.
The lower bound excludes divergent negative parts on the right.
Divide by \(2j+1\), let \(j\) tend to infinity and use [C1521 (2)](Yin_C_A1521_v1.md#statement) at equal ranks to pass from \(P(Z)\) to \(P(T)\).
This proves (2), and sending the costs to zero gives the last bound.

## Current assessment

[Selected decision](#decision-reviewed-polynomial-tests)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T00:56 |
| status | open |
| reason | The fiber determinant formula, clearing powers, arithmetic hypotheses and passage from the corner await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Polynomial tests on marginal Brown potentials preserve rank and give the additive degree bound for all Gaussian integer rectangular matrices over a determinant-inequality group. |
| argument | [Argument](#argument) | Evaluate fiber means by integral multiplication matrices, clear powers at infinity, apply the section test and repeat alternating products to remove the corner cost. |
| dependency | [C1512](Yin_C_A1512_v1.md#decision-reviewed-tensor-ranks) | Ranks for atomless products and the upper bound at the dependent central substitution. |
| dependency | [C1514](Yin_C_A1514_v1.md#decision-reviewed-substitution-sections) | Directional section limits in the amplified corner. |
| dependency | [C1515](Yin_C_A1515_v1.md#decision-reviewed-square-test) | Cyclic permanence of the determinant bound. |
| dependency | [C1518](Yin_C_A1518_v1.md#decision-reviewed-signed-polynomials) | Gaussian integer blocks. |
| dependency | [C1521](Yin_C_A1521_v1.md#decision-reviewed-directional-sections) | Slice classes, bounded support and comparison with normal variables. |
| dependency | [C1523](Yin_C_A1523_v1.md#decision-reviewed-alternating-products) | Alternating products and the equal-rank product bound. |
| dependency | [C1524](Yin_C_A1524_v1.md#decision-initial) | Product integration from the fiber directions and expanding circles. |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic multiplicativity for similarity by scalar matrices. |

### Decision reviewed-polynomial-tests

| Field | Value |
| --- | --- |
| date | 2026-12-24T01:00 |
| status | proved |
| reason | I accept the bounds after checking the scalar diagonalizations on the fibers, the sign of the correction from negative exponents and the product estimate with the independent inspection. The polynomial means used here have also passed their own inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Polynomial tests on marginal Brown potentials preserve rank and give the additive degree bound for all Gaussian integer rectangular matrices over a determinant-inequality group. |
| argument | [Argument](#argument) | Evaluate fiber means by integral multiplication matrices, clear powers at infinity, apply the section test and repeat alternating products to remove the corner cost. |
| dependency | [C1512](Yin_C_A1512_v1.md#decision-reviewed-tensor-ranks) | Ranks for atomless products and the upper bound at the dependent central substitution. |
| dependency | [C1514](Yin_C_A1514_v1.md#decision-reviewed-substitution-sections) | Directional section limits in the amplified corner. |
| dependency | [C1515](Yin_C_A1515_v1.md#decision-reviewed-square-test) | Cyclic permanence of the determinant bound. |
| dependency | [C1518](Yin_C_A1518_v1.md#decision-reviewed-signed-polynomials) | Gaussian integer blocks. |
| dependency | [C1521](Yin_C_A1521_v1.md#decision-reviewed-directional-sections) | Slice classes, bounded support and comparison with normal variables. |
| dependency | [C1523](Yin_C_A1523_v1.md#decision-reviewed-alternating-products) | Alternating products and the equal-rank product bound. |
| dependency | [C1524](Yin_C_A1524_v1.md#decision-reviewed-polynomial-means) | Product integration from the fiber directions and expanding circles. |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic multiplicativity for similarity by scalar matrices. |
| review | [R1484](../audits/reviews/Yin_R_A1484_v1.md#finding) | Independent inspection of the full statement and argument with the fiber integration comparison as a stated premise. |
