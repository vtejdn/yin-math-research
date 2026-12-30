---
author: Yin
---

# A long delay and the range that survives the homogeneous step

On 30 December 2026 UTC I continued [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#route).
In a replacement for the time system of [C2619](Yin_C_A2619_v1.md#the-ordered-product-and-its-actual-positive-trace) the instructions can also use powers of the time shift.
Here I examine the largest height after separating the range of a power of the step from its orthogonal complement.
The estimate permits steps backwards by a whole period, with no bound on their coefficients in the lower estimate.
A leading step with a kernel is allowed.

## Statement

### The two degree bounds

Use \(G=J\rtimes\langle S\rangle\) with \(S\) of infinite order.
Use left convolution, regular trace summed on matrix diagonals, affiliated operators and the [logarithmic ring of C513](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero).
Write \(\ell\) for the integral of the logarithm on singular values counting a kernel as negative infinity for a square, and \(\mathcal P\) for the integral omitting the kernel.
On this ring the positive part of the logarithm is integrable.
Use finite Laurent polynomials in \(S\) with coefficients in the logarithmic ring over \(J\).
Degree means greatest exponent, with the zero polynomial of degree \(-\infty\).

Take an external block of size \(k\ge1\) and an internal block of size \(r\ge1\).
Let
\[
           T=\begin{pmatrix}A&L\\R&I-X+F\end{pmatrix},
                    \qquad X=S D,\qquad
                  D\in M_r(\mathscr L_J),                            \tag{1}
\]
where \(\mathscr L_J\) denotes the logarithmic ring.
For integers \(h,l,b\), require that \(A\) has top term \(S^h a\) with \(a\) injective, \(\deg L\le l\) and \(\deg R\le b\).
Suppose for an integer \(t\ge0\)
\[
 \operatorname{rk}X^t=\operatorname{rk}X^{t+1},\qquad
                 h\ge l+b+t,\qquad \deg F\le-t.                       \tag{2}
\]
Let \(p\) be the final support of \(X^t\) and \(q=I-p\).
Then \(p\in M_r(\mathcal N(J))\), \(Xp\) is invertible as an affiliated endomorphism of \(p\), and
\[
        \boxed{\quad T\text{ is injective},\qquad
              \ell(T)\ge \ell(a)+\mathcal P(Dp).\quad}               \tag{3}
\]
Here \(\mathcal P(Dp)=0\) when \(p=0\).
Neither degree bound in (2) can be relaxed by one in general, even over \(G=\mathbb Z\).
The estimate is attained for some inputs.

### Integral consequences

Suppose \(a,D\) have integral systems over \(J\), meaning they are Schur complements at square pivots \(K_a,K_D\) invertible in the affiliated algebra.
One may use the empty pivot with logarithm zero.
Suppose \(T\) is itself the Schur complement of an integral square \(M\) over \(G\) at such a pivot \(K_0\).
Take the three pivot logarithms finite, treating a divergent pivot separately.

* If the two degree bounds hold at \(t=r\), either a finite integral matrix over \(J\) has noninteger rank or (3) applies with \(t=r\).
  In the former alternative, torsion-freeness of \(G\) would give an individual integral divergence in the torsion-free class by [C1114](Yin_C_A1114_v1.md#statement).
  In the latter, \(M\) is injective and
  \[
               \mathcal P(M)\ge\ell(K_0)+\ell(a)+\mathcal P(Dp).      \tag{4}
  \]
  The rank alternative tests just the first \(r+1\) powers.
  The two nonpivot costs on the right can be bounded below using two integral matrices over \(J\).
  Sizes and coefficient sums of the tests are bounded in terms of \(k,r\) and the system sizes and coefficient sums for \(a,D\) alone.
* Under (2), suppose that the integral systems for \(a,D\) lie over an \(S\)-invariant subgroup of \(J\) on which all integral matrices have integer rank and all injective integral squares have nonnegative logarithm.
  Then
  \[
                  \mathcal P(M)\ge\ell(K_0)-\ell(K_a)-\ell(K_D).      \tag{5}
  \]
  No such requirement on the other coefficients in (1) is imposed.
  In particular the logarithm is nonnegative if the auxiliary pivot logarithm is at least the sum of those two pivot logarithms.

The bound (3) still involves two costs over \(J\).
There is no bound here for a general integral matrix on a torsion-free group.

## Argument

### Separating the two ranges

Work with [right modules of affiliated columns](Yin_C_A0453_v1.md#conventions-on-modules-and-traces).
The images of the powers of \(X\) are nested by inclusion, and equality of their ranks at \(t,t+1\) gives equality of the image projections by faithfulness.
Thus \(Xp\) is onto \(p\) and has no kernel inside it by dimension.
All later images remain \(p\).
Writing \(X^t=Y_t S^t\) puts \(Y_t\) over \(J\), hence so is \(p\) by the equality of final supports.
The polar part \(v\) of \(Xp\) has both supports \(p\) and is homogeneous of degree one, since it is \(S\) times the polar part of \(Dp\).

We have \(qXp=0\).
When \(t>0\), \(N=qXq\) satisfies \(N^t=qX^t q=0\).
Put \(W=(q-N)^{-1}\) in the \(q\) corner.
It is the sum of powers through \(t-1\), starting with \(q\), and \(\deg W\le t-1\).
When \(t=0\) we have \(p=I,\ q=0\) and use \(W=0\).
The multiplier \(p+W\) has logarithm zero.
Indeed it and its inverse \(I-N\) for \(N=qXq\) are polynomials of nonnegative height with identity constant term, so both have nonnegative logarithm by C513 (2).
Their logarithms add to zero by multiplicativity.

Multiply the first row block of \(T\) on the left by \(S^{-l}\) and the first column block on the right by \(S^{l-h}\).
These operations are unitary.
Denote the modified entries by \(A',L',R'\).
Then \(A'\) is of degree zero with top coefficient \(\widehat a=S^{h-l}a S^{l-h}\), \(L'\) has degree at most zero and \(R'\) has degree at most \(-t\).
Use three blocks in the order external, \(p,q\).
The internal splitting is by orthogonal projections over \(J\).
Multiply the \(q\)-row by \(W\) in its corner.
Add \(-L'q\) times this new row to the external row and \(pXq\) times it to the \(p\)-row.
These shears have logarithm zero by C513.
Multiply the \(p\)-column on the right by the unitary \(v^*\) of that corner.
The resulting matrix is
\[
\begin{pmatrix}
 A'-L'W R' & (L'p-L'W Fp)v^* & -L'W Fq\\
 pR'+pXW R' & (p-Xp+pFp+pXW Fp)v^* & pFq+pXW Fq\\
 W R' & W Fp v^* & q+W Fq
\end{pmatrix}.                                                       \tag{6}
\]
Indeed \(W(q-N)=q\), so the terms \(L'q,-pXq\) cancel in the last column.

Every entry has degree at most zero.
When \(t>0\), the multipliers \(W,pXW\) have respective degrees at most \(t-1,t\) and both \(R',F\) have degree at most \(-t\).
The \(p\)-column uses \(\deg v^*=-1\) when \(p\ne0\).
For \(t=0\) only the first two blocks remain, and the same degree conclusion follows from \(\deg R',\deg F\le0\).
At degree zero only the \(p\)-row can have entries off the diagonal.
The diagonal blocks are
\[
                         \widehat a,\quad -Xp v^*,\quad q .
\]
This triangular operator is injective by successive solution.
If both logarithms in (3) are finite then the diagonal entries are units in their logarithmic rings, using the corner identity on each complement.
The constant matrix therefore has logarithm \(\ell(a)+\mathcal P(Dp)\) by shear elimination, since \(S\) and \(v\) preserve the positive singular values in the indicated multiplications.
Apply C513 (2) with the generator \(S^{-1}\) to (6), interpreted as one matrix in the original coordinates.
All previously used multipliers are units of logarithm zero in the logarithmic ring, giving (3).

If either cost is negative infinity, only injectivity needs proof.
For any polynomial in \(S^{-1}\) with affiliated coefficient matrices \(A_i\) on the left, the common injective multiplier \((I+\sum_i A_i A_i^*)^{-1/2}\) on the left makes all coefficients bounded.
The constant matrix stays injective.
The finite lower triangular interval matrices in [C509 (1)](Yin_C_A0509_v1.md#statement) have full rank by solving successively from the diagonal.
Their rank increments thus give full rank for the polynomial itself, and the affiliated changes of variables preserve injectivity.

### Sharpness of the two bounds

For \(t\ge1\) take \(G=\langle S\rangle\cong\mathbb Z\), \(r=t\), and \(D e_i=e_{i+1}\) for \(i<t,\ D e_t=0\).
Use \(k=1,\ l=b=0\).
For \(h=t-1\) take \(A=S^{t-1}, L=e_t^*, R=e_1,\ F=0\).
The Schur complement at \(I-X\) is zero since \(L(I-X)^{-1}R=S^{t-1}\).
For the other failure take \(h=t,\ A=S^t,\ L=R=0,\ F=-S^{1-t}e_1 e_t^*\).
The internal block kills the column with entries \(1,S,\ldots,S^{t-1}\).
Each example respects the other degree bound.
For equality in (3) take the latter diagonal system with \(F=0\).
Then \(p=0\) and \(\ell(I-X)=0\) by the polynomial inverse as above.

### Testing powers and the logarithmic costs

Set \(Y_j=X^j S^{-j}\) for \(j\ge0\).
These are products of the conjugates \(S^i D S^{-i}\) for \(1\le i\le j\), in order of increasing \(i\).
The ranks \(r_j\) of \(X^j\) are the ranks of \(Y_j\) over \(J\).
If all \(r_j\) through \(r+1\) are integers, some two consecutive ones agree, since \(r_0=r\).
The range calculation then gives \(r_r=r_{r+1}\).

Realize \(Y_j\) by \(j\) copies of the given integral system for \(D\) conjugated by the powers of \(S\).
At each step retain the output equations defining the intermediate variables with coefficient \(I\) on the new output.
The auxiliary pivot is block triangular with the \(j\) conjugates of \(K_D\) and identity blocks on the diagonal.
Thus its logarithm is \(j\ell(K_D)\).
The affiliated rank of the integral system is \(r_j\) plus the size of that pivot.
A noninteger value gives the rank alternative in the statement, with the implication from C1114 using the torsion-free subgroup \(J\).

When (2) holds, restoring \(K_0\) uses only elimination by shears over the logarithmic ring, giving (4).
For \(t=r\) we have \(p=Y_rY_r^\dagger\) by the relative inverse.
Both \(Dp\) and \(a\) are given by fixed expressions in the integral systems with arithmetic, adjoints and relative inverses.
Apply [C516 (1)](Yin_C_A0516_v1.md#regular-closure-and-scalar-extension) over \(\mathbb Q\) to each, using the matrix called \(B_y\) there.
The integral of the negative logarithm on its positive singular spectrum bounds the corresponding negative part for the expression.
The sizes and coefficient sums in those graph constructions have bounds from the expression sizes and input costs alone, since each step uses fixed blocks, conjugation permutes group elements and only finitely many copies are used.
This proves the finite cost assertion.

### Charging one pivot per input system

Assume now the subgroup hypothesis of (5).
For \(a\) invert the pivot in its system.
The whole integral matrix is injective, so by the sign hypothesis and elimination
\[
                                \ell(a)\ge-\ell(K_a).
\]
For \(Y_j\) as above, every submatrix has integer rank because the corresponding integral system uses the same pivot, restricting just the external rows and columns.
All of these systems belong to the indicated subgroup by its invariance under \(S\).
Choose an injective \(r_j\)-square submatrix of \(Y_j\) by retaining columns successively when they increase the rank, then rows in the selected columns by the same rule.
Each increase is one and a skipped column lies in the preceding image by equality of image projections.
The same reasoning applies to rows by adjoints.
If \(r_j>0\), the full integral system on these rows and columns is injective and has nonnegative logarithm.
Eliminating the pivot gives a lower bound \(-j\ell(K_D)\) for the logarithm of the selected square.
By [the contraction comparison in C2423](Yin_C_A2423_v1.md#singular-counts), restricting at unchanged rank does not increase the omitted logarithm.
Consequently
\[
                     \mathcal P(X^j)=\mathcal P(Y_j)\ge-j\ell(K_D).    \tag{7}
\]
For \(r_j=0\) use \(\ell(K_D)\ge0\).
All positive logarithmic parts are finite by the ring property, so each power is an isomorphism in the logarithmic ring between its supports.

For \(j\ge t\), \(X^{j+1}=(Xp)X^j\) with equal final supports.
The initial supports also agree, by nested kernels of equal dimension.
Therefore \(Xp=X^{t+1}(X^t)^\dagger\) and it is an isomorphism of \(p\) in the logarithmic ring, using the reverse composition for its inverse.
When \(p\ne0\), [additivity on matching supports in C2452 (6)](Yin_C_A2452_v1.md#changing-a-logarithm-by-composition) gives
\[
              \mathcal P(X^j)=\mathcal P(X^t)+(j-t)\mathcal P(Dp)
                              \qquad(j\ge t).
\]
For \(p=0\) both sides are zero.
Divide (7) by \(j\) and take the limit to obtain \(\mathcal P(Dp)\ge-\ell(K_D)\), proving (5).

### Backward periods in the time instructions

Consider the square in [C2619](Yin_C_A2619_v1.md#the-ordered-product-and-its-actual-positive-trace) before the additional equations, with a final identity instruction in each color.
Multiply the first row by \(S^{m-1}\).
On the selected time spaces the upper right blocks can be written \(e^*Q\) since \(Q\) selects the last time there and the evaluated instructions are the identity at that time.
Here \(e=(1,0,0)^{\mathsf T}\), and one may use the mark \(p_0\) of [C2619 (1)](Yin_C_A2619_v1.md#reading-the-position-by-two-finite-sums) and its translate for the two selectors on those spaces.
Indeed on \(\Pi_j\) the unique marked \(y\)-position is \(j\).
There is no assertion of injectivity for the measured square after dropping equations.

For a replacement consider the following whole system with \(m\ge16\), without imposing any of those extra equations.
Use the clock of C2619 with a separate data group and take \(J\) to be the subgroup of time height zero, allowing all clock powers of \(V\).
Take \(P\) given by an integral system over the height zero part of the clock alone with invertible affiliated pivot, and \(Q=S^{-1}PS\).
Set
\[
  A=S^{m-1}(1-P),\qquad L=(e^*Q)_{\nu=1}^5,\qquad
  R=(Pe)_{\nu=1}^5
\]
as a block row and column, respectively.
In the internal block take
\[
 \bigoplus_{\nu=1}^5 (I-S R_\nu(I-Q)),\qquad
            R_\nu=R_{\nu,0}+\sum_{j=1}^d S^{-jm}R_{\nu,j},
             \qquad R_{\nu,j}\in M_3(\mathscr L_J) .
\]
Thus \(r=15\), \(D=\bigoplus_\nu R_{\nu,0}(I-Q)\), and \(\deg F\le1-m\).
If \(P\ne I\), the scalar \(a=1-P\) is injective by the clock rank calculation in [C2623](Yin_C_A2623_v1.md#the-value-of-the-stack-and-integrality-of-its-systems), applied to its integral system with the selector pivot.
The bounds in (2) hold at \(t=15\) for \(l=b=0\) as far as degrees are concerned.
Thus with the integral systems required for (4) the rank and cost alternatives apply to this replacement.
The cost tests for \(a,D\) do not use any \(R_{\nu,j}\) with \(j>0\).

In particular suppose the systems for \(a,D\) are over the time height zero subgroup of the clock.
It is invariant under \(S\) and has the rank and sign properties in (5) by C2623, which also give the required equality of ranks at \(t=15\).
If \(K_0\) has finite logarithm at least \(\ell(K_a)+\ell(K_D)\), the whole integral square has nonnegative logarithm.
This condition on \(K_0\) holds, for example, with separate copies of the two indicated pivots and nonnegative logarithms on all other blocks of a block triangular pivot.
The terms using negative periods can still involve the data.
For \(P=I\) the internal matrix is the identity, and the Schur complement there is \(-5\).
Hence \(\ell(M)=\ell(K_0)+\log 5\) for that case, with no hypothesis on \(D\) needed beyond the displayed form of the internal block.

For a bounded-size bounded-coefficient integral realization, nonnegative logarithm bounds the negative logarithmic integral by the bounded positive part.
This precludes the product of arbitrarily large logarithmic depth and trace of a small singular space required by the measured construction.
At general \(D\) the additional term in (4) can still have unbounded loss.
The two sharpness examples also show why moving a perturbing degree across the indicated threshold can change injectivity.

I compared the interval rule of C509 and the height, corner and finite test calculations in [C1437](Yin_C_A1437_v1.md#statement), [C1440](Yin_C_A1440_v1.md#statement) and [C1587](Yin_C_A1587_v1.md#statement).
I also checked the local literature and public ACME directory and searched for leading coefficients of twisted group determinants, delay systems and multiplicative cocycles.
The argument here uses the polynomial estimate of C513 after a finite separation of the two ranges.
The upper degree bound on the perturbation makes the comparison independent of its logarithmic cost, even if its coefficients use the data group.

## Current assessment

[Selected decision](#decision-reviewed-backward-periods)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T23:41 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Upper degree test for rectangular couplings, the surviving range, sharpness, finite integral tests, the two pivot costs and backward periods in the time instructions. |
| argument | [Argument](#argument) | Nilpotent elimination, the homogeneous polar part, the reversed degree zero matrix, power realizations, logarithms between supports and the clock application. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | The logarithmic ring, constant coefficient bound (2) in either direction and determinant-preserving operations. |
| dependency | [C453](Yin_C_A0453_v1.md#conventions-on-modules-and-traces) | Image projections and dimensions for affiliated modules. |
| dependency | [C509](Yin_C_A0509_v1.md#decision-reviewed-cyclic-logarithm) | Interval rank limit in (1). |
| dependency | [C516](Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Fixed integral graph matrices for relative-inverse expressions and the negative logarithmic bound in (1). |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Torsion-free consequence of a noninteger rank. |
| dependency | [C2423](Yin_C_A2423_v1.md#singular-counts) | Contractions at unchanged rank for the selected minor. |
| dependency | [C2452](Yin_C_A2452_v1.md#decision-reviewed-scalar-pivots) | Additivity for maps between matching supports in (6). |
| dependency | [C2619](Yin_C_A2619_v1.md#decision-reviewed-geometric-clock) | Time selectors and the ordered product on the selected spaces. |
| dependency | [C2623](Yin_C_A2623_v1.md#decision-reviewed-geometric-guard) | Clock subgroup rank and determinant sign. |
| support | [C1437](Yin_C_A1437_v1.md#decision-reviewed-corner-logarithms) | Comparison with the formal height calculation. |
| support | [C1440](Yin_C_A1440_v1.md#decision-reviewed-uniform-kernel) | Comparison with finite logarithmic tests under a rank denominator hypothesis. |
| support | [C1587](Yin_C_A1587_v1.md#decision-reviewed-linear-loss) | Comparison with finite tests allowing rank error. |

### Decision reviewed-backward-periods

| Field | Value |
| --- | --- |
| date | 2026-12-30T23:47 |
| status | proved |
| reason | The lower right compression on the complementary range is nilpotent. Its finite inverse permits the degree reduction in (6). The stable range contribution is controlled by one pivot cost via (7), with the stated subgroup and rank requirements. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Upper degree test for rectangular couplings, the surviving range, sharpness, finite integral tests, the two pivot costs and backward periods in the time instructions. |
| argument | [Argument](#argument) | Nilpotent elimination, the homogeneous polar part, the reversed degree zero matrix, power realizations, logarithms between supports and the clock application. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | The logarithmic ring, constant coefficient bound (2) in either direction and determinant-preserving operations. |
| dependency | [C453](Yin_C_A0453_v1.md#conventions-on-modules-and-traces) | Image projections and dimensions for affiliated modules. |
| dependency | [C509](Yin_C_A0509_v1.md#decision-reviewed-cyclic-logarithm) | Interval rank limit in (1). |
| dependency | [C516](Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Fixed integral graph matrices for relative-inverse expressions and the negative logarithmic bound in (1). |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Torsion-free consequence of a noninteger rank. |
| dependency | [C2423](Yin_C_A2423_v1.md#singular-counts) | Contractions at unchanged rank for the selected minor. |
| dependency | [C2452](Yin_C_A2452_v1.md#decision-reviewed-scalar-pivots) | Additivity for maps between matching supports in (6). |
| dependency | [C2619](Yin_C_A2619_v1.md#decision-reviewed-geometric-clock) | Time selectors and the ordered product on the selected spaces. |
| dependency | [C2623](Yin_C_A2623_v1.md#decision-reviewed-geometric-guard) | Clock subgroup rank and determinant sign. |
| support | [C1437](Yin_C_A1437_v1.md#decision-reviewed-corner-logarithms) | Comparison with the formal height calculation. |
| support | [C1440](Yin_C_A1440_v1.md#decision-reviewed-uniform-kernel) | Comparison with finite logarithmic tests under a rank denominator hypothesis. |
| support | [C1587](Yin_C_A1587_v1.md#decision-reviewed-linear-loss) | Comparison with finite tests allowing rank error. |
| review | [R2613](../audits/reviews/Yin_R_A2613_v1.md#finding) | Independent review of both degree bounds, injectivity at infinite cost, finite integral estimates, sharpness and the full-period application. |
