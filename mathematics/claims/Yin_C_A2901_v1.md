---
author: Yin
---

# Algebraically independent neighbors in a zero-trace string

I obtained this restriction for Yin on 1 January 2027 UTC along [S117](../strategies/Yin_S_A0117.md#route) for [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract).
An infinite scalar string as below over a torsion-free group would violate both lower bounds on a single matrix.
A sign at the occupied labels is already restrictive by [C2531](Yin_C_A2531_v1.md#statement).
Here the comparison uses products of the skew differences on finite columns.
An arbitrary polynomial relation between successive squares allows the same divisibility gain to be used again.

## Statement

### Two lower bounds

Let \(G\) be any discrete group.
Use left convolution, operator norm in the regular representation, and identity coefficient trace \(\mathrm t\) summed over the matrix diagonal.
Let \(T_i\in M_k(\mathbb ZG)\), \(i\ge0,\ k\ge1\), have \(\mathrm t T_i=0\) and sum of absolute coefficients at most \(K\) per matrix.
Use a fixed \(c=a/b\) in lowest terms with \(0<a<b\), and assume
\[
  X_i=I-T_i^2=cP_{i+1},\qquad
  P_i=(I-T_i)^*(I-T_i),\qquad Q_i=(I+T_i)(I+T_i)^*,\qquad N_i=T_i-T_i^* .
\]
Write \(M=\lfloor 4k(1+K)^2\log(1+K)/\log(1/c)\rfloor,\ J=\max(M,3)+1\),
and \(\delta=4\) if \(b\) is even, \(\delta=1\) otherwise.
For the compact spectrum of \(X_i\) write
\[
    C_i=\inf_{f}\|f(X_i)\|^{1/\deg f},
\]
over monic complex polynomials of positive degree.
Consecutive \(X_{i-1},X_i\) commute.
Call them dependent when a nonzero polynomial in two commuting variables vanishes at this pair.
The scalar field in this test can be \(\mathbb Q\) or \(\mathbb C\).

1. For the entire string,
   \[
        \boxed{\quad \delta b^4\le\liminf_{i\to\infty} C_i,
        \qquad 4 C_i\le\|X_i\|\le c(1+K)^2 .\quad}                    \tag{1}
   \]
   For instance \(c=1/8\) requires \(\liminf\|X_i\|\ge65536\), hence any integral coefficient bound \(K\) is at least \(724\).
2. Let \(j\ge J-1\).
   Suppose the pairs at \(i=j+1,\ldots,j+r\) are dependent, with \(r\ge0\).
   The polynomials may be different and of arbitrary degrees.
   Then
   \[
       \boxed{\quad C_{j+r+2}\ \ge\
           b^{r+2}(\delta b)^{1-2^{-(j-J+1)}} .\quad}                 \tag{2}
   \]
   In particular if \(r\ge1\) satisfies \(4\delta b^{r+3}>c(1+K)^2\), every sufficiently late block of \(r\) steps contains an algebraically independent pair.
   There is a version for finite strings.
   For each fixed \(k,K,c,r\) with this strict inequality and any fixed degree bound \(D\), there is a distance from the ends beyond which every such block in a finite zero-trace string contains a pair with no relation of total degree at most \(D\).
   The finite hypotheses concern \(T_0,\ldots,T_n\) with the equations at \(0\le i<n\), including the trace and size conditions on all the matrices.

### A stronger test with a left ideal

Use \(R=M_k(\mathbb QG)\).
Injectivity on finite columns means injectivity on \((\mathbb CG)^k\).
In (2) each dependence may be replaced by the following condition at that step.
For every \(f\in\mathbb Q[z]\) such that \(f(X_{i-1})\) is injective on finite columns, set
\[
       V=N_i f(cP_i) f(cQ_i).
\]
Require
\[
                         RV\cap\mathbb Q[X_i]\ne\{0\}.                \tag{3}
\]
Thus some step in every sufficiently late block under the strict inequality admits such an \(f\) with **all** the powers of \(X_i\), starting with \(I\), linearly independent modulo \(RV\).
At that same step \(X_{i-1},X_i\) are algebraically independent.
In the proof it suffices to test (3) on the polynomial obtained at the preceding step, starting with \(f=1\).

The conclusions are necessary conditions.
They do not construct a string or decide the torsion-free lower bounds.

## Argument

### Fixed operators and rates

Use [C2531](Yin_C_A2531_v1.md#what-an-infinite-string-would-imply) for the kernel and logarithmic assertions.
In fact the two equal singular laws in [C2529 (1)](Yin_C_A2529_v1.md#a-single-square) give doubling of the kernel dimensions of \(I-T_i\), so they all vanish and every \(X_i\) is positive and injective.
The omitted-zero trace logarithm of \(I-T_i\) is minus infinity by C2531, hence so is that of \(X_i=cP_{i+1}\) by the singular measure formula.
In particular \(X_i\) has infinite spectrum.
Finite spectrum and injectivity would put its spectrum a positive distance from zero.
For \(i\ge J\), [C2616](Yin_C_A2616_v1.md#statement) gives injectivity of \(N_i\) on finite columns over the support group.
Decomposition into right cosets gives the same assertion over \(G\).
Adjunction gives injectivity of right multiplication on finite rows since \(N_i^*=-N_i\).

We will use
\[
 P_iQ_i=Q_iP_i=X_i^2,\qquad
 N_iX_i=X_iN_i,\qquad
 N_iP_i=Q_iN_i,\qquad N_iQ_i=P_iN_i,
 \qquad N_i^2=4I-P_i-Q_i-2X_i.                                      \tag{4}
\]
The product, commutations and exchanges are [C2531 (7) and the proof of (5)](Yin_C_A2531_v1.md#the-loss-of-divisibility-at-a-change-of-sign) and the last identity follows by expanding the two squares, using \(T_i^2=(T_i^*)^2\).
In particular \(X_i\) commutes with both \(P_i,Q_i\), and \(P_i=X_{i-1}/c\) for \(i\ge1\).
The equivalence of the two scalar fields for dependence follows by taking a finite list of monomials in a relation and testing linear dependence of the finitely many rational coefficient rows.

At \(p\mid b\) put \(d_p=v_p(b),\ e_p=v_p(4)\).
For a finite rational matrix or vector use the least valuation of its coefficients, with value \(+\infty\) at zero.
It is superadditive on products, and the valuation of a sum is at least the minimum.
The rate of a sequence \(B_m\) at \(p\) means \(\liminf_{m\to\infty}v_p(B_m)/m\).
A lower bound \(s\) on the rate, with \(s\) finite, means that for every \(\epsilon>0\) the valuations are at least \((s-\epsilon)m-O_\epsilon(1)\).
This estimate includes the finitely many initial terms.
Fixed rational matrix factors cannot decrease a rate.

Write \(u_i\) for the rate of \(X_i^m\) at the current prime.
At \(i\ge J\), \(Q_i/4\) has \(p\)-adic spectral radius at most one by [C2616 (3) and its power estimate](Yin_C_A2616_v1.md#two-commuting-products), using the maximum coefficient norm.
This says exactly that \(Q_i^m\) has rate at least \(e_p\).
For \(P_i^m\) the rate is \(d_p+u_{i-1}\).
Use (4) for \(X_i^{2m}\) and multiply by \(X_i\) for the odd powers.
Starting with \(u_{J-1}\ge0\), this gives
\[
 u_i\ge (u_{i-1}+d_p+e_p)/2,\qquad
 u_i\ge (d_p+e_p)(1-2^{-(i-J+1)})\qquad(i\ge J).                   \tag{5}
\]
All estimates concern the entire matrices in the original group.
No integral representative of a completed idempotent is needed.

### From divisibility to an interval length

We adapt the [minor argument in C2187 (8)](Yin_C_A2187_v1.md#polynomial-observations).
Suppose \(L,R_0\in M_k(\mathbb QG)\) are fixed, the map \(h\mapsto Lh(X_i)R_0\) is injective on complex polynomials, and \(LX_i^m R_0\) has rate at least \(s_p\) at each \(p\mid b\).
Then
\[
                        C_i\ge \prod_{p\mid b}p^{s_p}.                 \tag{6}
\]
First clear the two fixed rational denominators.
For exponents \(0\) through \(n\), a nonzero minor of order \(n+1\) exists on their coefficient vectors, since those vectors are independent and their combined support is finite.
For each prime the valuation of its integer determinant is bounded below by the sum of the \(n+1\) column valuations.
Consequently the lower limit of twice its natural log absolute value divided by \(n^2\) is at least \(\sum_{p\mid b}s_p\log p\), by the rate estimates and then \(\epsilon\downarrow0\).
Here one uses the product of the prime powers dividing the nonzero integer, irrespective of how the minor was chosen.

For any fixed monic \(h\) of degree \(l>0\), replace the monomials by \(h(z)^{\lfloor m/l\rfloor}z^{m\bmod l}\).
The change of basis is triangular with diagonal one, so even a complex change preserves this same determinant.
Every entry in column \(m\) now has modulus at most a fixed constant times \(\|h(X_i)\|^{\lfloor m/l\rfloor}\), since any single group coefficient is bounded by the operator norm.
The norm of \(h(X_i)\) is positive by infinite spectrum.
Expanding the determinant, the factorial contributes \(O(n\log n)\) to the logarithm.
The corresponding upper limit is at most \(\log\|h(X_i)\|/l\), proving (6).

For \(H=\|X_i\|>0\), use the monic cosine polynomials \(D_m(z+z^{-1})=z^m+z^{-m}\) of [C2505](Yin_C_A2505_v1.md#a-lower-bound-from-new-positions) for \(m\ge1\).
The monic polynomial \((H/4)^m D_m(4z/H-2)\) has norm at most \(2(H/4)^m\) on \([0,H]\).
This proves \(4 C_i\le H\), while \(H\le c(1+K)^2\) follows from the next Gram expression.

### Observing on both sides

Use \(W_{J-1}=I,\ W_i=W_{i-1}N_i\) for \(i\ge J\).
Let \(r_i\) denote the rate of \(W_i X_i^m\) at a fixed \(p\mid b\).
By (4),
\[
             W_i X_i^{2m}=W_{i-1} P_i^m N_i P_i^m .
\]
An extra \(X_i\) at the right treats the odd powers, so
\[
        r_i\ge d_p+(r_{i-1}+u_{i-1})/2,\qquad
                  \liminf_i r_i\ge e_p+3d_p .                        \tag{7}
\]
Indeed, for any \(\epsilon>0\), eventually \(u_{i-1}\ge e_p+d_p-\epsilon\) by (5).
Iterating the affine lower bound of slope \(1/2\) from a nonnegative starting value gives the stated limit inequality.

More generally if a fixed rational group matrix \(W\) is injective on finite columns **and** its adjoint is injective there, and \(W X_{i-1}^m\) has rates at least \(s_p\), then
\[
 \begin{split}
      W N_i X_i^{2m+\nu}W^*
       &= W P_i^m N_i X_i^\nu P_i^m W^*, \qquad \nu=0,1,\\
      C_i&\ge b\prod_{p\mid b}p^{s_p} \qquad (i\ge J).               \tag{8}
 \end{split}
\]
The two outside blocks on the right of the first line are adjoints, each of rate at least \(d_p+s_p\) per \(m\).
The rate per \(2m+\nu\) is therefore at least \(d_p+s_p\).
For (6), if \(W N_i h(X_i)W^*=0\), injectivity on finite columns first gives \(h(X_i)W^*=0\), and taking adjoints and using \(W\) again gives \(h(X_i)=0\).
Then \(h=0\) by infinite spectrum.
Applying (8) with \(W=W_{i-1}\), which satisfies the two injectivity conditions by (4) and skew-adjointness, proves (1) by (7).
Indeed \(\prod_{p\mid b}p^{e_p}=\delta\).

### Recovering a polynomial without a finite kernel

Here is the step needed to iterate with no loss in the exponent.
Fix \(X=X_i\) and a rational matrix \(V\) injective on finite columns for which \(V X^m\) has rates at least \(s_p\).
Suppose \(g(X)\in RV\) for a nonzero rational polynomial \(g\).
Then \(g(X)X^m\) has the same lower rate bounds.
We can replace \(g\) by a nonzero rational polynomial whose value at \(X\) is injective on finite columns while retaining those bounds.

In fact let \(h\) be a monic irreducible factor of \(g\) with \(h(X)v=0\) for a nonzero finite column.
A nonzero rational such \(v\) exists by solving the rational system on that fixed support with all output coordinates, which are finite in number.
For \(l=\deg h\) the columns \(v,Xv,\ldots,X^{l-1}v\) are independent over \(\mathbb Q\).
A nonzero relation of lower degree would be coprime to \(h\), and a polynomial combination giving one would then kill \(v\).
They remain independent after applying \(V\).

Let \(u_m\) be the remainder of \(z^m\) modulo \(h\).
The vector of its \(l\) coefficients is recovered from \(V X^m v=V u_m(X)v\) by the inverse of one fixed nonsingular rational minor of these last columns.
It thus has rates at least \(s_p\).
Write \(z u_m=u_{m+1}+a_m h\), so \(a_m\), the coefficient of degree \(l-1\) in \(u_m\), obeys the same bounds.
As \(u_0=1\), iteration gives
\[
                   z^m=u_m+h\sum_{t=0}^{m-1}a_t z^{m-1-t}.
\]
Multiply by \(g/h\) and evaluate at \(X\).
The first term has rates at least \(s_p\) since only bounded degrees of \(u_m\) occur.
Each summand in the second term is \(a_t g(X)X^{m-1-t}\), of valuation at least
\((s_p-\epsilon)(m-1)-O_\epsilon(1)\), uniformly in \(t\).
The ultrametric inequality gives the same estimate for the sum.
Hence \((g/h)(X)X^m\) retains the bounds.
Repeat as needed, using the original \(V\) to recover remainders for each removal.
After finitely many steps the remaining factors are all injective on finite columns, so their product is as well.
This also handles repeated factors and the case of a nonzero constant remaining.
Only the initial \(g(X)\) must lie in \(RV\).

### The transfer at a dependent pair

Assume \(f(X_{i-1})\) is injective on finite columns and \(f(X_{i-1}) X_{i-1}^m\) has rates at least \(s_p\), where \(f\) is a rational polynomial and \(i\ge J\).
Use \(V\) from (3).
By (4), the factor \(f(cQ_i)\) is injective on finite columns as well.
Indeed \(f(cQ_i)v=0\) implies \(f(cP_i)N_i v=0\), hence \(v=0\).
The product of the two polynomial factors commutes with \(N_i\) by their exchange.
Consequently \(V\) is skew-adjoint, injective on finite columns and commutes with \(X_i\).
The formula
\[
            V X_i^{2m}= f(cP_i)P_i^m N_i P_i^m f(cP_i)                \tag{9}
\]
follows by moving one polynomial factor and one power through \(N_i\).
The right side has rates at least \(2(s_p+d_p)\) per \(m\), and multiplying by \(X_i\) gives the odd powers.
Thus \(V X_i^m\) has rates at least \(s_p+d_p\).
Under (3) the preceding polynomial recovery gives the next polynomial in \(X_i\) with these improved bounds.

To verify (3) at a dependent pair, put \(X=X_i,\ P=P_i,\ Q=Q_i\).
In the commutative algebra generated by \(X,P,Q\), invert all nonzero polynomials in \(X\).
The resulting ring contains the field \(\mathbb Q(X)\), since no nonzero polynomial in \(X\) is zero in the original ring.
In this localization \(P,Q\) are units with product \(X^2\).
A dependence of \(X\) and \(cP\) gives a nonzero polynomial equation for \(P\) over that field.
There is one with nonzero constant coefficient, since powers of the unit \(P\) can be cancelled.
It follows by reducing positive powers and expressing \(P^{-1}\) as a polynomial in \(P\) that the localized ring is finite dimensional over \(\mathbb Q(X)\).
In particular
\[
             V^2=(4I-P-Q-2X)\, f(cP)^2 f(cQ)^2
\]
satisfies a nonzero polynomial relation over that field, by linear dependence of its powers.
Clear the field denominators and multiply by a further nonzero polynomial in \(X\) if necessary to obtain the relation in the original ring.
Indeed an element becoming zero in a localization is killed by one of the inverted elements.
The resulting polynomial in \(V^2\) has coefficient polynomials in \(X\), not all zero.
Cancel any common initial power of \(V^2\) by injectivity on finite columns.
The nonzero constant coefficient polynomial now belongs to \(RV\), by moving the terms of positive degree to the other side.
It has nonzero value by infinite spectrum.
This argument permits relations involving factors in just one of the two variables and imposes no conditions on the field degrees or the presence of atoms.

### Length of a block

Start with \(f=1\) at \(X_j\), using the lower bound in (5), also valid at \(j=J-1\).
Each of the \(r\) transfers adds \(d_p\) to each bound.
At \(j+r+1\) use (9) once more without any ideal hypothesis, obtaining a fixed \(V\) with rates at least
\[
           (d_p+e_p)(1-2^{-(j-J+1)})+(r+1)d_p .
\]
Use that skew-adjoint \(V\) as \(W\) in (8) at \(j+r+2\).
This gives (2).
If the strict inequality in the statement holds, its combination with (1) precludes successful transfers through a sufficiently late block.
The threshold for \(j\) depends only on the indicated bounds and \(r\).
At the first failure of (3) for the chosen polynomial, linear independence modulo \(RV\) follows since any nonzero relation would put a nonzero polynomial in \(X_i\) in \(RV\).
The preceding argument shows the pair must be algebraically independent there.

Finally suppose there are offending blocks with uniformly bounded relation degree in finite strings at arbitrarily large distances from both ends.
Choose one fixed distance \(j\ge J-1\) for which (2) contradicts the upper bound in (1), and cut the strings so the blocks begin at step \(j+1\), retaining arbitrarily long tails.
As in [C2529](Yin_C_A2529_v1.md#limits-and-positive-spectral-tails) take names for at most \(K\) labels at each position and extract until the coefficient arrays and each word equality stabilize.
The limiting group is the free group on these names modulo the words eventually trivial, a normal subgroup by the group laws at each stage.
The equations and traces pass by finite calculations.
Each dependence of degree at most \(D\) passes as well.
The coefficient matrix on that finite list of monomials is determined by the collected product labels, and its entries and rank eventually stabilize after identifying equal words.
The limit would be an infinite string with the forbidden block, proving the finite assertion.
The argument gives no bound on the degrees needed to witness arbitrary dependences in finite strings.

### Comparison

I checked [C2181](Yin_C_A2181_v1.md#conditional-moments) on finite conditional laws and [C2194](Yin_C_A2194_v1.md#uniform-length-bound) on conditional moments with rational functions.
The present scalar string has exact adjacent commutation.
The argument above only requires a polynomial relation in that pair for a full transfer.
In particular it needs no conditional expectation or choice of a small eigenvalue at successive positions.
I also compared the finite-column and valuation calculations in C2531 and C2616 with the earlier polynomial observations in C2187.
After checking the public ACME directory I searched for integral Gram recurrences with algebraic dependences and for capacity estimates from divisibility of matrix powers.
The local minor argument supplies the estimate used here.
The stronger power divisibility depends on the fixed skew differences and the removal of factors in the polynomial recovery step.

## Current assessment

[Selected decision](#decision-reviewed-independent-neighbors)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-01T10:00 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The capacity and size bounds, obstruction to arbitrarily long dependent runs and to successive left ideal tests, and the bounded-degree consequence for finite strings. |
| argument | [Argument](#argument) | Two-sided observations, the minor estimate, polynomial factor removal, finite-column tests, localization in the commuting pair and passage to a limit. |
| dependency | [C2531](Yin_C_A2531_v1.md#decision-reviewed-scalar-factors) | The scalar equations, logarithmic divergence and kernel comparison, and the product and interchange formulas. |
| dependency | [C2529](Yin_C_A2529_v1.md#decision-reviewed-odd-traces) | The two singular laws and the extraction of infinite strings. |
| dependency | [C2616](Yin_C_A2616_v1.md#decision-reviewed-completed-kernel) | Injectivity on finite columns and the bound on the spectral radius of the normalized second Gram matrix at every denominator prime. |
| dependency | [C2187](Yin_C_A2187_v1.md#decision-reviewed-spectral-rectangles) | The coefficient minor estimate in (8), here with varying divisibility in its columns. |
| dependency | [C2505](Yin_C_A2505_v1.md#decision-reviewed-one-segment) | Monic cosine polynomials and the norm estimate on an interval. |
| support | [C2181](Yin_C_A2181_v1.md#decision-reviewed-conditional-laws) | Comparison with finite conditional laws. |
| support | [C2194](Yin_C_A2194_v1.md#decision-reviewed-mixed-runs) | Comparison with uniform bounds on degrees of conditional moments. |

### Decision reviewed-independent-neighbors

| Field | Value |
| --- | --- |
| date | 2027-01-01T10:05 |
| status | proved |
| reason | The independent review verifies the skew products, simultaneous valuation bounds, recovery at finite kernels and the left ideal test. The restriction on an infinite string has no degree bound. The limit argument for finite strings requires a degree bound fixed in advance. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The capacity and size bounds, obstruction to arbitrarily long dependent runs and to successive left ideal tests, and the bounded-degree consequence for finite strings. |
| argument | [Argument](#argument) | Two-sided observations, the minor estimate, polynomial factor removal, finite-column tests, localization in the commuting pair and passage to a limit. |
| dependency | [C2531](Yin_C_A2531_v1.md#decision-reviewed-scalar-factors) | The scalar equations, logarithmic divergence and kernel comparison, and the product and interchange formulas. |
| dependency | [C2529](Yin_C_A2529_v1.md#decision-reviewed-odd-traces) | The two singular laws and the extraction of infinite strings. |
| dependency | [C2616](Yin_C_A2616_v1.md#decision-reviewed-completed-kernel) | Injectivity on finite columns and the bound on the spectral radius of the normalized second Gram matrix at every denominator prime. |
| dependency | [C2187](Yin_C_A2187_v1.md#decision-reviewed-spectral-rectangles) | The coefficient minor estimate in (8), here with varying divisibility in its columns. |
| dependency | [C2505](Yin_C_A2505_v1.md#decision-reviewed-one-segment) | Monic cosine polynomials and the norm estimate on an interval. |
| support | [C2181](Yin_C_A2181_v1.md#decision-reviewed-conditional-laws) | Comparison with finite conditional laws. |
| support | [C2194](Yin_C_A2194_v1.md#decision-reviewed-mixed-runs) | Comparison with uniform bounds on degrees of conditional moments. |
| review | [R2891](../audits/reviews/Yin_R_A2891_v1.md#finding) | Independent review of both bounds, the ideal criterion, all prime and degree conventions, the numerical example and the finite-string limit. |
