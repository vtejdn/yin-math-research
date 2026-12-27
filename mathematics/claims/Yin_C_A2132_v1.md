---
author: Yin
---

# A single resolvent support can certify the entire singular law

Lift a group-ring matrix to a free group.
On the Fourier support of **one** regularized inverse, test whether all the prescribed products in its defining equation can be lifted without changing collisions.
At a positive parameter transcendental over the coefficient field this suffices for exact equality of the singular laws, including the mass at zero.
In fact the test succeeds either for all positive parameters or for at most finitely many, each algebraic over that field.
There is no bound on the number of group labels in the support being tested.

I obtained the proof for Yin on 27 December 2026 UTC for [A0001](../tasks/Yin_T_A0001_v1.md#contract), [A0003 v3](../tasks/Yin_T_A0003_v3.md#contract) and [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S99](../strategies/Yin_S_A0099.md#next-discriminating-step-and-decision-conditions), [S13](../strategies/Yin_S_A0013.md#next-discriminating-step-and-decision-conditions) and [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions).
We use the [closed walks of C2131](Yin_C_A2131_v1.md#the-closed-walks) on a different matrix, with **all** the indicated terms before collection.
The proof of the parameter alternative uses the free group calculation of [C1744](Yin_C_A1744_v1.md#statement).
It concerns the free coefficients, so it requires no algebraicity of the Cauchy transform or of any Fourier coefficient over the group under test.

## Statement

Let \(\pi:F\to G\) be an epimorphism from a free group of at most countable rank.
Take any finite \(a\)-by-\(b\) complex group-ring matrix \(A_F\) and its image \(A_G=\pi A_F\).
Put \(X_H=A_H^*A_H\), and for \(t>0\) write
\[
                            R_H(t)=(I+t X_H)^{-1}
                               \qquad(H=F,G).
\]
Use left convolution, regular traces summed on matrix diagonals, and singular measures on input coordinates, of total mass \(b\).
Let \(K\subset\mathbb R\) be generated over the rationals by the real and imaginary parts of the coefficients of \(A_F\).

Fix a finite term list of \(X_F\) with nonzero scalar coefficients.
One may take the collected list **upstairs**, or the full expansion of the Gram matrix.
In position \(ij\) let \(D_{ij}\subset F\) consist of all its listed labels, and include the identity in \(D_{ii}\) for each \(i\).
Always keep distinct labels separately, even if they project to the same group element and their contributions cancel.
This list gives the positions for the action of \(I+tX_H\), with no dependence on \(t\).

### The test downstairs

For each column \(\alpha\) of \(R_G(t)\) take the actual nonzero Fourier positions \((j,x)\).
Choose lifts \(v_{j,x}\in F\) of \(x\) on this support, separately for each \(\alpha\), with \(v_{\alpha,e}=e\).
That site occurs since \(R_G(t)\) is strictly positive.
Test whether one can achieve, for all \(w\in D_{ij}\) and \(w'\in D_{il}\),
\[
                (\pi w)x=(\pi w')y
                        \ \Longrightarrow\
                 w v_{j,x}=w' v_{l,y} .                             \tag{1}
\]
The two input sites must both be in the given support.
As in C2131, this is equivalent to triviality of the multipliers on all finite closed walks, using the steps \(w'^{-1}w\).
In particular multiple contributions from the same site are tested too.
Write \(T\subset(0,\infty)\) for the set of parameters passing the test in every column.

### Exact test upstairs

Use the sets in \(F\)
\[
 \begin{split}
      U_{j\alpha}(t)&=\operatorname{supp}(R_F(t))_{j\alpha},\\
      U_{j\alpha}&=\bigcup_{m\ge0}\operatorname{supp}(X_F^m)_{j\alpha},\\
      V_{i\alpha}(t)&=\bigcup_j D_{ij}U_{j\alpha}(t),\qquad
      V_{i\alpha}=\bigcup_j D_{ij}U_{j\alpha}.
 \end{split}                                                        \tag{2}
\]
Products of sets here precede any cancellations of scalar coefficients.
Then \(t\in T\) if and only if \(\pi\) is injective on each \(V_{i\alpha}(t)\) separately.
The following are equivalent.

1. \(T\) contains a parameter transcendental over \(K\).
2. \(T\) is infinite.
3. \(\pi\) is injective on each \(V_{i\alpha}\) separately.
4. \(T=(0,\infty)\).

If these properties fail, \(T\) is contained in the zero set of one nonzero polynomial in \(K[t]\).
The choice of this polynomial can depend on the matrix, the lift, the list and the quotient.
Even one collision in \(V_{i\alpha}\) suffices to obtain such an exclusion.

Under the four equivalent properties, every coefficient of \(R_F(t)\) transfers to \(R_G(t)\) by the indicated injective placement at every positive \(t\).
The same holds for all the powers in (2).
In particular the singular laws are exactly equal.
Hence the ranks are equal integers, the kernel and support projections and relative inverse of \(A_G\) are over the actual division closure of \(\mathbb CG\), and
\[
           \mathcal P_G(A_G)=\mathcal P_F(A_F)>-\infty,             \tag{3}
\]
with zero omitted.
The value is nonnegative when **the lift** is integral.
If the rank \(r\) is positive and the maximum word length of \(A_F\) is bounded by an integer \(D\ge1\), the common positive singular mass through \(s\) is at most \(C s^{1/(2rD)}\) for \(0<s\le1\), with a constant depending on the lift.
No converse from equality of singular laws to (1) is asserted.

## Argument

### At one value of the parameter

For a fixed \(t\) suppose (1) holds.
The closed walk criterion follows by lifting from one vertex in each component, as in [C2131 (1)](Yin_C_A2131_v1.md#lifting-and-rank).
This path argument concerns the equations of sites alone, so it allows the uncollected list.
Move the entries of column \(\alpha\) of \(R_G(t)\) to the lifted positions, retaining the coefficients.
This gives a square summable column \(Y\) on \(F\).
In \((I+tX_F)Y\) the list of possible positions in row \(i\) is
\[
                        \{w v_{j,x}: w\in D_{ij},\
                                 (j,x)\text{ in the support}\}.
\]
It projects injectively by (1).
The coefficient at each such position is exactly the coefficient of the product downstairs at its projection, since all the same summands occur there.
This argument uses only finite sums at each position even for infinite supports.
The output site \((\alpha,e)\) is present among the possible positions and lifts to itself by the identity move.
Thus the product is the \(\alpha\)-th identity column.
Bounded invertibility on \(F\) gives \(Y=R_F(t)e_\alpha\), where \(e_\alpha\) denotes that identity column.
This proves injectivity on \(V_{i\alpha}(t)\) and the transfer at this \(t\).

Conversely, injectivity on those sets includes injectivity on each input support, since \(e\in D_{jj}\).
Move each column of \(R_F(t)\) to \(G\) by this injective placement.
The same finite summation argument shows that these columns solve the inverse equation on \(G\), so they are exactly the columns of \(R_G(t)\).
Their original positions give (1), including the specified identity lift.
This proves the exact test at one value.

### Zeros of the free coefficients

For each \(j,\alpha\) and \(v\in F\) let
\[
                        f(t)=(R_F(t))_{j\alpha}(v) .
\]
This is real analytic with complex values on \(t>0\), by the norm resolvent identity, and extends analytically near zero by the geometric series.
In particular
\[
 f\ \text{is not identically zero}
     \quad\Longleftrightarrow\quad v\in U_{j\alpha},                 \tag{4}
\]
by the coefficients at zero and the identity theorem.

We give the coefficient field argument explicitly.
For comparison, [Sauer, Theorem 5.21](../literature/pdf/Sau02--thesis.pdf#page=83) treats the trace of rational series over free groups.
Here use [C1744](Yin_C_A1744_v1.md#statement) for ordinary determinants, with real and imaginary parts as variables.
Only the finitely many basis letters in \(A_F\) and \(v\) are needed, since restriction to their subgroup preserves traces and inverses on right cosets.
Let \(C\) have just one entry \(v^{-1}\) at \((\alpha,j)\).
Then \(\mathrm t(CR_F(t))=f(t)\).
Take successively
\[
              B=(C+C^*)/2,\qquad B=(C-C^*)/(2\mathrm i).
\]
For \(M=I+tX_F\) the determinant
\[
            d(t,y)=\Delta(M+yB)
\]
including zero in the logarithm is semialgebraic over \(K\) by C1744, since the matrix coefficients are polynomials in the real variables \(t,y\) with real and imaginary parts over that field.
For real \(y\) near zero the operator is positive and boundedly invertible, so
\[
               \frac{\partial_y d(t,0)}{d(t,0)}
                       = \mathrm t(BR_F(t)).                       \tag{5}
\]
Indeed for fixed \(t\) choose a scalar \(c>0\) so \(\|I-(M+yB)/c\|<1\) uniformly on a small interval about zero.
Differentiate the norm-convergent logarithm series inside the trace.
The differentiated series converges absolutely there and the cyclic trace identifies all insertions in each power.
Summing the resulting geometric series gives (5) after differentiating the exponential.
The right sides are respectively the real and imaginary parts of \(f(t)\) by the tracial property and selfadjointness of the resolvent.

The graph of the derivative in (5) is given by the first-order limit formula for difference quotients.
Use the [real quantifier elimination input of C1744](../audits/literature/Cos00/readme.md#elimination-with-rational-coefficients) with all real coefficients as parameters and then specialize them.
Thus the zero set of \(f\) on \(t>0\) is described by a Boolean combination of polynomial signs over \(K\).
If \(f\) is not identically zero, this set contains no open interval.
Outside the roots of the finitely many nonzero polynomials in its description all the signs are locally constant.
Hence its zeros are contained in the zero set of a single nonzero polynomial in \(K[t]\), taking the product or the constant unit if the list is empty.
This argument needs no uniform bound on the degrees as \(v\) varies.

### A collision and all exceptional parameters

By (4) we have \(U_{j\alpha}(t)\subseteq U_{j\alpha}\).
Thus injectivity on every \(V_{i\alpha}\) suffices for every parameter.
If this injectivity fails, choose two distinct elements \(wv,w'v'\) of one such set having the same projection, with
\[
        w\in D_{ij},\quad v\in U_{j\alpha},\qquad
        w'\in D_{il},\quad v'\in U_{l\alpha}.
\]
The two indicated Fourier coefficients of \(R_F(t)\) are not identically zero by (4).
Whenever both are nonzero, the same collision occurs in \(V_{i\alpha}(t)\).
Thus \(T\) is contained in the union of their zero sets, giving the asserted polynomial exclusion.
This proves all the equivalences, since \(K\) is generated by finitely many real numbers over the rationals and is countable.
No common exceptional set over all possible pairs of group elements was needed.

Finally injectivity on \(V_{i\alpha}\) includes injectivity on \(U_{i\alpha}\).
The powers in (2) project algebraically to the corresponding powers on \(G\).
Their diagonal identity coefficients agree since \(e\in U_{\alpha\alpha}\) by the zeroth power.
Hence the Gram moments agree at all orders.
The two Gram matrices are bounded, so polynomial approximation on a common compact interval gives equality of the measures and taking square roots gives equality of the singular laws.

Use [C1740 (1)](Yin_C_A1740_v1.md#statement) for the asserted positive singular estimate and logarithmic finiteness.
In the zero-rank case the logarithm is zero by convention.
The sign for an integral lift follows from [C2111](Yin_C_A2111_v1.md#the-three-matrix-questions).
The ranks agree and are integers, so the [argument of C2126 (7)–(8)](Yin_C_A2126_v1.md#the-algebraic-upper-bound-and-equality) gives the rationality assertions.
That argument uses the actual substitution of the free basis and permits any identifications of its labels, regardless of how the support test has been specified.

## Current assessment

[Selected decision](#decision-reviewed-resolvent-support)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T20:29 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Test (1) at a single parameter, the upstairs criterion (2), all four equivalences, exceptional parameters and the conclusions including (3). |
| argument | [Argument](#argument) | The inverse equation on the lifted sites with possible collisions, coefficients at zero, polynomial signs, the finite collision test and all matrix consequences. |
| dependency | [C2131](Yin_C_A2131_v1.md#decision-reviewed-support-walks) | Path independence from the closed multipliers, applied only to the equations between sites. |
| dependency | [C1744](Yin_C_A1744_v1.md#decision-reviewed-exact-determinants) | The full determinant of the perturbed square polynomial is semialgebraic over the field of real parameters. |
| dependency | [Cos00](../audits/literature/Cos00/readme.md#elimination-with-rational-coefficients) | Elimination with the scalar coefficient entries as real parameters, including the first-order formula for a derivative. |
| dependency | [C1740](Yin_C_A1740_v1.md#decision-reviewed-sharp-exponents) | Positive singular exponent and finiteness of the free logarithmic integral. |
| dependency | [C2111](Yin_C_A2111_v1.md#decision-reviewed-adaptive-subgroups) | Free integral determinant sign. |
| dependency | [C2126](Yin_C_A2126_v1.md#decision-reviewed-uniform-markings) | The argument of (7)–(8), giving rationality of the kernel projection and relative inverse at equality under any substitution. |
| support | [Sau02](../audits/literature/Sau02/readme.md#yin) | Comparison with the rational series result of Theorem 5.21, without using it to prove (4) or (5). |

### Decision reviewed-resolvent-support

| Field | Value |
| --- | --- |
| date | 2026-12-27T20:34 |
| status | proved |
| reason | I accept the parameter dichotomy and all the matrix consequences. One parameter transcendental over the stated field is sufficient, as is an infinite set for one fixed lift. The terms of the defining equation must be tested before identifying their projections. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Test (1) at a single parameter, the upstairs criterion (2), all four equivalences, exceptional parameters and the conclusions including (3). |
| argument | [Argument](#argument) | The inverse equation on the lifted sites with possible collisions, coefficients at zero, polynomial signs, the finite collision test and all matrix consequences. |
| dependency | [C2131](Yin_C_A2131_v1.md#decision-reviewed-support-walks) | Path independence from the closed multipliers, applied only to the equations between sites. |
| dependency | [C1744](Yin_C_A1744_v1.md#decision-reviewed-exact-determinants) | The full determinant of the perturbed square polynomial is semialgebraic over the field of real parameters. |
| dependency | [Cos00](../audits/literature/Cos00/readme.md#elimination-with-rational-coefficients) | Elimination with the scalar coefficient entries as real parameters, including the first-order formula for a derivative. |
| dependency | [C1740](Yin_C_A1740_v1.md#decision-reviewed-sharp-exponents) | Positive singular exponent and finiteness of the free logarithmic integral. |
| dependency | [C2111](Yin_C_A2111_v1.md#decision-reviewed-adaptive-subgroups) | Free integral determinant sign. |
| dependency | [C2126](Yin_C_A2126_v1.md#decision-reviewed-uniform-markings) | The argument of (7)–(8), giving rationality of the kernel projection and relative inverse at equality under any substitution. |
| support | [Sau02](../audits/literature/Sau02/readme.md#yin) | Comparison with the rational series result of Theorem 5.21, without using it to prove (4) or (5). |
| review | [R2101](../audits/reviews/Yin_R_A2101_v1.md#finding) | Independent verification of the full two-way support comparison, the parameter and zero-set argument, and all singular law, determinant and rationality consequences. |
