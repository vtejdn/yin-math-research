---
author: Yin
---

# A single moving column and the sum of squared correlations

There is a test of the two lower bounds over torsion-free groups using just one moving column per trial.
The only operation subtracts a fraction of the projection of this column on a translate of itself or on a translate of one of finitely many fixed columns.
The energy never increases.
There is no kernel or rank test in the instructions, even for a singular input.
Divergence is equivalent to unbounded accumulation of squared correlations with the corresponding step weights.

I developed this reduction on 22 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It combines the [kernel correction of C1203](Yin_C_A1203_v1.md#compression-of-the-squared-norm) and the [one-column case of C1321](Yin_C_A1321_v1.md#convergence-and-the-determinant).

## Statement

### Initial data and one move

Let \(A\in M_{m,n}(\mathbb ZG)\) for a finitely marked torsion-free group \(G\).
Use the canonical trace, summed on matrix diagonals, and the omitted-zero logarithm \(\mathcal P_G\) with rectangles padded by zeros if needed.
All column entries used in the test belong to \(\mathbb QG\).
Use ordinary real inner products on the coefficient vectors, and write \(E(x)=\|x\|_2^2\).
In any chosen order of the \(n\) inputs form
\[
        b_j=\binom{A e_j}{e_j},\qquad
       B_j=\left[\ b_1\ \cdots\ b_{j-1}\quad\binom{0}{A^*}\ \right].
\]
The trial for \(j\) starts at \(x=b_j\) and keeps \(B_j\) fixed.
Choose one of
\[
      w=b g\quad(b\text{ any nonzero column of }B_j,\ g\in G),
               \qquad w=xg\quad(g\in G\setminus\{e\}).
\]
Choose any rational \(0<\lambda\le1/2\) and perform
\[
         x\ \gets\ x-\lambda\frac{\langle x,w\rangle}{E(w)}w .       \tag{1}
\]
There are no other operations.
Zero changes can be omitted.

### Energy and accumulated cost

The trial stays nonzero.
Let \(e_j'\) be the infimum of \(E(x)\) over its finite paths, including the empty one.
Then
\[
      \exp(2\mathcal P_G(A))=\prod_{j=1}^n e_j'.                     \tag{2}
\]
The individual infimum stays the same after starting from any reachable column of that trial.
One may restrict the **subsequent** moves to translations of fixed columns first and translations of the current column afterwards, with a single switch.
One may at the same time require
\[
                 \lambda=h E(w)                                    \tag{3}
\]
with a single dyadic \(h>0\) throughout the continuation, arbitrarily small.
There is an infinite path, computable relative to the word problem, along which \(E(x)\to e_j'\), with idle steps allowed.
This last assertion permits successive continuations, each with its own switch and step.

For a move using the old column let
\[
             \rho=\frac{\langle x,w\rangle}{\sqrt{E(x) E(w)}} .
\]
Equivalently (2) reads
\[
     \sum_{j=1}^n\log E(b_j)-2\mathcal P_G(A)
        =\sum_{j=1}^n\sup_{\text{finite paths for }j}
                \sum_{\text{moves}}-\log(1-\lambda(2-\lambda)\rho^2).
                                                                        \tag{4}
\]
The summand is between \(\lambda\rho^2\) and \(8\lambda\rho^2\).
Consequently failure of individual finiteness is equivalent to an infinite path at some \(j\) with \(\sum\lambda\rho^2=\infty\).
Failure of a uniform bound for a fixed integral template on any family of torsion-free markings is equivalent to unbounded \(\sum\lambda\rho^2\) on finite paths over that family at some fixed \(j\).
There is no need to take logarithms to perform the moves or to add these rational costs.

For injective \(A\) one may instead take \(b_j=Ae_j\) with only the preceding \(b_i\) as fixed columns.
In particular for a nonzero injective scalar group ring element the **only** choice of direction is a nonidentity translate of the current vector.

## Argument

### Projection away from fixed columns

Write \(\pi=\pi_{\ker A}\), \(F=(A\,;\,\pi)\) stacked vertically.
Then \(F\) is injective and
\[
             \mathrm t\log(F^* F)=2\mathcal P_G(A)                  \tag{5}
\]
by [C1203 (8)](Yin_C_A1203_v1.md#compression-of-the-squared-norm).
All projections and columns in the proof are real in the group basis by real spectral calculus.
A column over the group von Neumann algebra will also denote its coefficient vector obtained on \(\delta_e\).
Let \(p_j\) be the projection onto the closed range of \(B_j\), equivalently onto the closed span of all its column vectors translated on the right, and put
\[
                         y_j=(I-p_j)b_j .
\]
Indeed the range applied to finitely supported columns spans these translates, and the projection belongs to the matrix group von Neumann algebra by [polar decomposition and spectral calculus](../audits/literature/AP18/readme.md#central-spectral-variables).
In particular it commutes with right translations.
The range of the last block of \(B_j\) has closure \(0\oplus(1-\pi)\ell^2(G)^n\).
Projection away from this space takes the \(b_i\) to \(F e_i\).
Thus \(y_j\) is also \(F e_j\) projected away from the closed range of the preceding columns of \(F\).

That preceding space has trace dimension \(j-1\), by restriction of the injective \(F\) and polar decomposition.
Its closed sum with the new column range has dimension \(j\).
It is the orthogonal sum of the preceding space and the closure of the range of \(y_j\), so the latter has dimension one.
Hence \(y_j\) has full initial projection.
Write \(y_j=u_j|y_j|\) and put the isometries side by side as \(U\).
They have pairwise orthogonal ranges, \(U U^* F=F\), and \(U^* F\) is upper triangular with diagonal \(|y_j|\).
In particular \(F^* F=(U^*F)^*(U^*F)\), and [the triangular determinant](../audits/literature/HS07/Yin_U001.md#several-coordinate-blocks-and-normalized-traces) gives
\[
           \exp(2\mathcal P_G(A))=\prod_j d(y_j),
             \qquad d(y)=\exp(\tau\log(y^* y)).                     \tag{6}
\]
This holds also with a zero factor.
For injective \(A\) one may take \(F=A\) and omit the extra coordinates throughout.

### Reaching the infimum from any position

Fix \(j\) and use \(p=p_j,\ y=y_j\).
On projecting \(x\) by \(I-p\), a move using a fixed column has no effect.
A move using \(xg\) multiplies the projected column on the right by
\[
            1-rg,\qquad
                  r=\lambda\langle x,xg\rangle/E(x),\qquad |r|\le1/2.
\]
This factor is invertible with determinant one by the infinite order of \(g\), exactly as in [C1321](Yin_C_A1321_v1.md#each-individual-step).
Thus for every reachable \(x\), \((I-p)x\) is injective as a column operator, so \(x\ne0\), and
\[
                  E(x)\ge E((I-p)x)\ge d((I-p)x)=d(y).              \tag{7}
\]
The second inequality is Jensen and the last equality uses the regularization there.
Expanding a single step gives the new energy \(E(x)(1-\lambda(2-\lambda)\rho^2)\).
In particular all energies are at most the initial one.

Start the proposed continuation at a reachable \(x_0\).
Choose dyadic \(h_l\downarrow0\) as in C1321 for the scalar input column \(Y_0=(I-p)x_0\), taking
\(h_l E(b_j)\le1/8\) and \(h_l E(b)\le1/8\) for the finitely many fixed columns as well.
For example one may take sufficiently small multiples of \(2^{-l^2}\), since balls have at most exponential size.
Given \(\epsilon>0\), [C1321 (4)](Yin_C_A1321_v1.md#convergence-and-the-determinant) supplies a finite schedule of translates of the **current** column using one arbitrarily small such \(h_l=h\), with final energy at most \(d(y)+\epsilon\) starting from \(Y_0\).
Indeed the rule there in width one is \(z\gets z-h\langle z,zg\rangle zg\), since the coefficient is real and the trace cyclic.
The schedule means the ordered group labels and \(h\) alone.
With the coefficients recalculated during the moves, the final vector depends continuously on the starting vector in ordinary \(\ell^2\), by continuity of each individual operation.

Before applying this schedule, reach a vector as close to \(Y_0\) as required using only translates of fixed columns.
In fact \(p x_0\) is approximated by its orthogonal projection onto a finite span of such translates.
For a fixed finite span, cycle through its spanning vectors \(w\) with the same \(h\) in the rule \(z\gets z-h\langle z,w\rangle w\).
Each update fixes the orthogonal complement of the span and leaves the span invariant.
A whole cycle has operator norm strictly less than one on any nonzero such span.
Otherwise a unit vector there attaining norm one would have to keep its norm at every step, hence remain unchanged and perpendicular to every spanning vector.
This contradiction and iteration prove the approximation, also allowing the empty span.
All these steps use rational coefficients on rational inputs.

Now run the finite schedule on this new column.
Energy descent keeps (3) admissible, and by continuity we obtain energy at most \(d(y)+2\epsilon\).
All steps taken from \(x_0\) are of form (1) with rational parameters.
This proves the assertion about the infimum, including the switch, the step size and independence of the starting position along any path.
It also proves \(e_j'=d(y_j)\), giving (2) by (6).

### One infinite path

Using the word problem, enumerate finite legal paths from \(b_j\) with repetitions, including the empty path.
Let \(s_k\) be the smallest end energy seen through stage \(k\).
These rational numbers decrease to \(e_j'\).
At stage \(k\) search from the current position for a continuation as above with dyadic \(h\le2^{-k}\) and end energy less than \(s_k+2^{-k}\).
Use any exhaustive enumeration over finite lengths, group words, switch positions and allowed dyadics, checking the rational inequalities.
The preceding infimum result gives termination at each stage.
Allow an idle step at an empty continuation.
Descent and the stage bounds give convergence along the entire path.

Finally apply \(-\log\) to the energy ratios and telescope over finite paths to obtain (4).
For \(a=\lambda(2-\lambda)\rho^2\le3/4\) use \(a\le-\log(1-a)\le4a\).
The initial \(E(b_j)\) are positive integers bounded above in each fixed template, also for the injective variant on its stated domain.
This proves both failure criteria.
They concern sums along the allowed paths and do not give a uniform bound on those sums.

## Current assessment

[Selected decision](#decision-reviewed-single-column)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T22:32 |
| status | open |
| reason | The corrected columns, restriction to one move and both divergence criteria await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equations (1)–(4) including single switches, prescribed small steps, infinite paths, uniformity and injective inputs. |
| argument | [Argument](#argument) | Projection, triangular product, reachable positions, continuity, finite spans, computable search and cost. |
| dependency | [C1203](Yin_C_A1203_v1.md#compression-of-the-squared-norm) | Equation (8) for the kernel correction. |
| dependency | [C1321 update](Yin_C_A1321_v1.md#each-individual-step) | Determinant one of a single translation update and invariance for bounded inputs. |
| dependency | [C1321 convergence](Yin_C_A1321_v1.md#convergence-and-the-determinant) | Equation (4) and the limiting result for bounded real columns and sufficiently small dyadics. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#several-coordinate-blocks-and-normalized-traces) | Bounded triangular logarithms allowing divergent negative parts. |
| dependency | [AP18](../audits/literature/AP18/readme.md#central-spectral-variables) | Real functional calculus, polar decompositions and support projections. |

### Decision reviewed-single-column

| Field | Value |
| --- | --- |
| date | 2026-12-22T22:36 |
| status | proved |
| reason | Projection off the fixed translates gives the orthogonal increment for each corrected column. R1275 verifies the triangular computation, the two types of descent and the continuation and divergence conclusions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equations (1)–(4) including single switches, prescribed small steps, infinite paths, uniformity and injective inputs. |
| argument | [Argument](#argument) | Projection, triangular product, reachable positions, continuity, finite spans, computable search and cost. |
| dependency | [C1203](Yin_C_A1203_v1.md#compression-of-the-squared-norm) | Equation (8) for the kernel correction. |
| dependency | [C1321 update](Yin_C_A1321_v1.md#each-individual-step) | Determinant one of a single translation update and invariance for bounded inputs. |
| dependency | [C1321 convergence](Yin_C_A1321_v1.md#convergence-and-the-determinant) | Equation (4) and the limiting result for bounded real columns and sufficiently small dyadics. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#several-coordinate-blocks-and-normalized-traces) | Bounded triangular logarithms allowing divergent negative parts. |
| dependency | [AP18](../audits/literature/AP18/readme.md#central-spectral-variables) | Real functional calculus, polar decompositions and support projections. |
| review | [R1275](../audits/reviews/Yin_R_A1275_v1.md#finding) | Independent review of (1)–(7), the input over the full real von Neumann algebra, effective paths and both failure criteria. |
