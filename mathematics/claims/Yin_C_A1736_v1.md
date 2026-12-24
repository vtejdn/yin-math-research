---
author: Yin
---

# Comparing a colored incidence matrix with the free tree at logarithmic accuracy

We compare the logarithmic determinant with that obtained by adding a free generator to each color.
The error per column is of order the reciprocal girth when the path condition can be used up to that length.
The free comparison matrix can have rows of smaller degree than the columns.
Completing the colors to permutations gives a lower bound by the determinant for the regular tree.

I derived this consequence of [C1735](Yin_C_A1735_v1.md#statement) for Yin on 24 December 2026 UTC for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions).
The restriction on repeated color sequences matters even for cubic graphs by [C1484](Yin_C_A1484_v1.md#statement).

## Statement

### A comparison using finitely many moments

Let \(\mu,\nu\) be probability measures on \([0,K]\), \(K>0\), with
\[
           \int s^{2j}\,d\mu(s)=\int s^{2j}\,d\nu(s)
                        \qquad(0\le j<2L)
\]
for an integer \(L\ge1\).
If \(\mu[0,s]\le C s\) for \(s\ge0\), then
\[
          \int\log s\,d\mu(s)\ \ge\ \int\log s\,d\nu(s)
                          - \frac{\pi^2 C K}{8\sqrt{2}\, L}.         \tag{1}
\]
Use \(\log 0=-\infty\).
The bound is two-sided if \(\nu\) satisfies the same estimate at zero.

### The colored matrices

Use the tracial setup of [C1735](Yin_C_A1735_v1.md#statement), including condition 1 and either condition 2 or its replacement (3), with threshold two.
Allow unnormalized nonzero complex weights \(a_i\), and set
\[
                 K=\sum_{i=1}^d |a_i|,\qquad
                 c=\left(\sum_{i=1}^d |a_i|^2\right)^{1/2}.
\]
Write \(Y=\sum a_i V_i\) with \(V_i\) the matrix of the unitaries on color \(i\), with zero elsewhere.
Let \(\lambda_i\) be the left regular generators of a free group of rank \(d\) and use the tensor product with its group trace.
Put
\[
         Y'= \sum a_i V_i\otimes\lambda_i,\qquad
         X= \sum a_i\lambda_i,\qquad
         p(B)=\frac{\mathrm t\log |B|}{\#\text{columns of }B}
\]
with summed matrix trace.
All three logarithms are integrable, all three operators are injective in the faithful tracial representation, and
\[
 \left|p(Y)-p(Y')\right|\le \frac{5\pi^2 K}{4\sqrt2\,c L},
 \qquad p(Y')\ge p(X)\ge\log\max_i |a_i|.                         \tag{2}
\]
If at least three weights have modulus at least one, then
\[
               p(X)\ge \tfrac12\log(4/3),\qquad
               p(Y)>0\quad\text{for }\,
               L>\frac{5\pi^2 K}{2\sqrt2\, c\log(4/3)} .           \tag{3}
\]
Thus for fixed integral weights of support at least three, this gives eventual positivity even for arbitrary unitary edge labels under the two path conditions with \(L\) tending to infinity.

## Argument

### Polynomial estimates for the resolvent

For \(t>0\) put \(q(s)=T_{2L}(s/K)\), where \(T_m(\cos u)=\cos(mu)\) is the Chebyshev polynomial.
The expression
\[
                    \frac{1-q(s)^2/q(it)^2}{s^2+t^2}
\]
is an even polynomial in \(s\) of degree at most \(4L-2\), by divisibility at \(\pm it\).
On \([0,K]\) it underestimates \(1/(s^2+t^2)\), with error at most
\[
           \frac1{(s^2+t^2)(1+2L^2 t^2/K^2)^2}.
\]
Indeed \(|q(s)|\le1\) on this interval and
\[
         |q(it)|=\cosh(2L\operatorname{arsinh}(t/K))
                     \ge1+2L^2t^2/K^2
\]
by \(\sinh(Lu)\ge L\sinh u\) for \(u\ge0\).
The polynomial has equal integrals in the two measures.
Thus the difference of the integrals of \(t/(s^2+t^2)\), taking \(\mu\) first, is at most
\[
             \frac{C\pi/2}{(1+2L^2t^2/K^2)^2}.
\]
Here the integral of the decreasing function \(t/(s^2+t^2)\) in \(\mu\) is at most its integral in \(C\,ds\) on the positive half-line, by integration over its level sets.
Integrate the difference in \(t\) from a positive cutoff to infinity.
An upper cutoff \(R\) contributes the difference of the integrals of \(\tfrac12\log(s^2+R^2)\), tending to zero.
Now let the lower cutoff tend to zero by monotone convergence after subtracting a constant upper bound.
This gives (1), since \(\int_0^\infty(1+u^2)^{-2}du=\pi/4\).

### Equality of the short moments

The singular laws of \(Y,Y'\), normalized by the number of columns \(n\), are supported in \([0,K]\) since every color is an isometry.
Condition 1 excludes any simple cycle of length at most \(4L\).
In fact the two halves starting at the same column would violate the condition.
Hence every closed walk of length less than \(4L\) cancels by successive immediate reversals.
Otherwise the shorter nonempty reduced closed walk would contain a simple cycle.
This applies to the walks in the expansion of the moments of \(|Y|^{2j}\) for \(j<2L\), and the free labels therefore cancel in each term.
Both laws have the bound \(10s/c\) by [C1735 (2)](Yin_C_A1735_v1.md#statement), including for \(Y'\) because the changed labels remain unitary.
Applying (1) both ways gives the first comparison in (2).

### Completing a color

Enlarge the columns to the number of rows by appending empty columns and complete each \(V_i\) to a square unitary \(W_i\) by matching the new columns to the unused rows of that color with identity entries.
Write \(Z=\sum a_i W_i\otimes\lambda_i\).
Compressing \(Z^*Z\) to the original columns gives \(Y'^*Y'\).
For any continuous function \(f\) on \([0,K^2]\), tracing out the free group in \(f(Z^*Z)\) gives \(\tau(f(X^*X))I\), where \(\tau\) is the group trace.
Indeed for monomials every surviving word has free reduction to the identity, so that its product of unitaries cancels too.
Pass to continuous functions by polynomial approximation.

For a positive invertible \(D\) and a projection \(E\), in the corner we have
\[
             \log(EDE)\ge E(\log D)E.
\]
To see this, compression of \((D+t)^{-1}\) dominates the inverse of the compression for \(t\ge0\), by the Schur complement.
Integrate the resolvent difference using the same scalar logarithm formula as in (1).
Apply this to \(Z^*Z+\epsilon I\), \(\epsilon>0\), and the original column projection.
The partial trace identity gives
\[
       \frac1{2n}\mathrm t\log(Y'^*Y'+\epsilon I)
                        \ge \tfrac12\tau\log(X^*X+\epsilon I).
\]

### Decreasing the weights

The right side is nondecreasing in each modulus separately.
Indeed replace one weight by \(z\) and write \(X=A+zB\).
Its regularized log trace is radial in \(z\), since a circle character on the corresponding generator implements phase changes by diagonal unitary conjugation preserving the group trace.
It is also subharmonic.
For \(D=X^*X+\epsilon I\), applying the two complex derivatives to \(\tau\log D\) gives
\[
            \tau\big(D^{-1}B^*(1-XD^{-1}X^*)B\big)\ge0 .
\]
The first derivative under the trace is \(\tau(D^{-1}X^*B)\), by the resolvent formula and cyclicity, with the differentiated integrand bounded locally by a constant times \((t+\epsilon)^{-2}\).
The second formula follows by the inverse rule and \(1-XD^{-1}X^*=\epsilon(XX^*+\epsilon I)^{-1}\).
A smooth radial subharmonic function is nondecreasing in radius, by integrating its Laplacian on disks.

Keeping only a largest weight gives the lower bound \(\tfrac12\log(\max_i |a_i|^2+\epsilon)\).
Letting \(\epsilon\downarrow0\) proves the remaining statements of (2) and finiteness for \(X\).
When three weights have modulus at least one, reduce them to one and the others to zero.
The selfadjoint matrix with this three-term sum and its adjoint in the two off-diagonal positions and zeros on the diagonal has the cubic tree law in normalized trace.
Indeed there are three choices of edge at each vertex and no reduced closed path by freeness.
The two diagonal laws for its absolute value agree by cyclicity on even moments.
Thus [C1484, the tree integral](Yin_C_A1484_v1.md#computing-the-tree-value) gives the first estimate in (3).
The second follows from (2).

## Current assessment

[Selected decision](#decision-reviewed-free-colors)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T18:26 |
| status | open |
| reason | The moment estimate and the free comparison await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | One-sided moment estimate, comparison with free labeling, completion to the free sum and eventual positivity. |
| argument | [Argument](#argument) | Chebyshev approximation of the resolvent, cancellation of short walks, compression inequality and monotonicity in the weights. |
| dependency | [C1735](Yin_C_A1735_v1.md#decision-initial) | The linear singular estimate under either path hypothesis. |
| dependency | [C1484](Yin_C_A1484_v1.md#decision-reviewed-logarithmic-girth) | Value of the cubic tree logarithm in (3). |

### Decision reviewed-free-colors

| Field | Value |
| --- | --- |
| date | 2026-12-24T18:29 |
| status | proved |
| reason | I accept the proof with C1735 now established. The integrated error needs only the law on the lower-bound side. I checked the compression attribution directly in HP03 v1 on page 3 in response to R1696. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | One-sided moment estimate, comparison with free labeling, completion to the free sum and eventual positivity. |
| argument | [Argument](#argument) | Chebyshev approximation of the resolvent, cancellation of short walks, compression inequality and monotonicity in the weights. |
| dependency | [C1735](Yin_C_A1735_v1.md#decision-reviewed-color-paths) | The linear singular estimate under either path hypothesis. |
| dependency | [C1484](Yin_C_A1484_v1.md#decision-reviewed-logarithmic-girth) | Value of the cubic tree logarithm in (3). |
| support | [Hansen and Pedersen, Theorem 2.1(ii), p. 3](../literature/pdf/HP03--arxiv-v1.pdf#page=3) | Attribution for the operator Jensen inequality in the compression proof. Use \(-\log\) on a positive interval, columns \(E,1-E\) and inputs \(D,I\), then take the \(E\) corner. I checked the arbitrary Hilbert space statement. The resolvent proof here is independent of the source proof. |
| review | [R1696](../audits/reviews/Yin_R_A1696_v1.md#finding) | Independent inspection of both comparisons, Chebyshev and trace calculations and numerical normalizations, with C1735 at the invoked interface. |
