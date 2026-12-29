---
author: Yin
---

# Integer scales on one real parameter and sharp spectral cuts without discrete ranks

I obtained this result on 29 December 2026 UTC for Yin on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [A0001](../tasks/Yin_T_A0001_v1.md#contract).
[C2148](Yin_C_A2148_v1.md#discrete-limiting-ranks) uses discrete ranks for arbitrary moving coefficients.
Here each sign may depend on one real parameter through a fixed rational curve.
We allow arbitrary limiting ranks and prove a bound for the first moment of the integer exponents carrying the singular spectrum.
The bound concerns the exponents and leaves the logarithmic integral of the exceptional spectral mass open.

In this revision for Yin on 29 December 2026 UTC I correct the output shift in the proof of (8) in the [original proposal](Yin_C_A2287_v1.md#adjacent-exponents).
The output coefficient at degree \(j\) uses the vertical space at \(j+1\).

## Statement

### Integer scales

Let \(X\) be a fixed finite tuple of affiliated operators in a finite von Neumann algebra with a faithful normal tracial state.
Include adjoints among the letters.
Use the sum \(\mathrm t\) of traces on the matrix diagonal, and dimension \(d\) given by trace rank.
Take an \(a\)-by-\(b\) matrix \(A(u)\) given by a fixed expression in the tuple using complex constants, one real parameter \(u\), arithmetic, blocks, adjoints and relative inverses.
Write a graph system over the affiliated ring \(U\)
\[
      (x,y)\in\operatorname{graph} A(u)
     \quad\Longleftrightarrow\quad
      \exists w,\quad Z(u)(x,y,w)^{\mathsf T}=0,                       \tag{1}
\]
with notation for a block column.
Use right modules and a polynomial system of degree at most \(l\) with \(D\) columns, including the coordinates of the input and output.
Put
\[
           p=\lim_{u\to0,\ u\ne0}\operatorname{rk} Z(u),
           \qquad r=\lim_{u\to0,\ u\ne0}\operatorname{rk} A(u).
\]
These limits exist.

For every integer \(k\) the trace law of \(|u|^{-k}|A(u)|\) converges weakly on the compact interval \([0,\infty]\) as real \(u\to0,\ u\ne0\).
Let \(w_k\) be the mass on \((0,\infty)\) in this limit.
Then
\[
           \sum_{k\in\mathbb Z}w_k=r,\qquad
           \sum_{k\in\mathbb Z}|k|w_k\ \le\ 2lp.                       \tag{2}
\]
In fact the graph projections of \(u^{-k}A(u)\) converge in trace square norm to projections described below by leading coefficients.
One can also take a local coordinate about any finite real point, or \(u=1/t\) at infinity, clearing scalar denominators in (1) away from zero.

### Comparison

Let \(X_j\) be tuples in possibly different such algebras with the same letter conventions.
For every fixed square affine pencil \(L\) in the letters assume
\[
   \mathrm t((I+L(X_j)^*L(X_j))^{-1})\to
                   \mathrm t((I+L(X)^*L(X))^{-1}),\qquad
   \operatorname{rk}L(X_j)\to\operatorname{rk}L(X).
                                                                         \tag{3}
\]
For uniformly bounded inputs and limit one can use joint star moments in place of the first test.

For any \(\epsilon>0\), use \(2m\) intervals where \(m\ge1\) is any integer with \(2lD/m<\epsilon\).
Their lengths can be bounded independently of the parameter and \(j\), with positions allowed to vary.
For all large \(j\) and every real parameter value they cover all but mass less than \(\epsilon\) of the logarithms of **positive** singular values in each of the two evaluations, with the same intervals on both sides.
Here use the original polynomial graph system on the whole line, with the degree bound unchanged on translating or reversing the parameter.

In a fixed trace word in entries of signs of self-adjoint forms and their adjoints, the discrepancy tends uniformly to zero.
Use zero sign at zero.
Each sign can use **its own** real parameter as above.
The word can also contain entries and adjoints of projections onto projected solutions of fixed polynomial systems in the letters with arbitrary varying coefficients, as in [C958](Yin_C_A0958_v1.md#a-uniform-test).
Use the same parameters and coefficients on both sides.
Consequently any fixed collection of self-adjoint forms with constant coefficients admits simultaneous comparison of all interval projections in such words, uniformly for arbitrary moving endpoints and endpoint conventions.
This includes singular value distribution functions.
For parameter-dependent forms one may include a threshold in the same one-parameter calculation.
We make no assertion about independent movement of several parameters within one sign.

## Argument

### Polynomial sections

A bound on the norm ratio on a subspace alone cannot locate spectral mass on that scale.
For example \(A(u)=\operatorname{diag}(1,u^2)\) sends \((u,1)\) to \((u,u^2)\) with norm ratio \(|u|\), though neither singular value stays comparable to \(|u|\).
We keep the whole limiting graph to avoid this ambiguity.

Use [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns) for (1) and for the dimension of any retained coordinates as the rank increment on adjoining their selectors to the matrix of the system.
The polynomial format uses reality of the parameter when moving adjoints inwards.
By [C1022 (2)](Yin_C_A1022_v1.md#polynomial-sublevels) each polynomial matrix rank tends to its supremum along the punctured line at zero.
Indeed the sublevel at any fixed positive distance below the supremum is finite.
This applies to both ranks in each increment, giving the asserted limits.

We use the following section calculation as in [C2282](Yin_C_A2282_v1.md#a-one-variable-obstruction-for-projected-systems).
Suppose the limiting system rank is \(p\) and the limiting dimension of certain selected coordinates is \(c\).
Among polynomial solutions in which every coordinate has degree below \(m\), the dimension of the selected coefficient lists is at least
\[
                                 mc-lp .                              \tag{4}
\]
Indeed multiplication by \(Z\) maps to columns of degree below \(m+l\).
Evaluation at \(m+l\) distinct generic real sites bounds its rank by \((m+l)p\).
For the augmented matrix, interpolation of inputs at \(m\) such sites gives rank at least \(m(p+c)\).
The simultaneous suprema are attained off a countable set by the same sublevel argument.
Subtract the two bounds.

### The limiting relation

Let \(M_k\) be the module of constant pairs \((x(0),y(0))\) for polynomial columns \(x,y\) satisfying
\[
                       Z(u)(x(u),u^k y(u),w(u))^{\mathsf T}=0         \tag{5}
\]
as an identity, with Laurent polynomial witnesses \(w\).
Write \(P_k\) for its range projection, the increasing limit of the projections for bounded degrees and pole orders.
Each bounded system is a finite system on coefficients.
By normality its limiting dimension is the supremum of the dimensions of these systems.
The same is true after projection onto either coordinate and after imposing zero on the other coordinate before projection.
For clarity, these dimensions agree with taking the corresponding operations on \(P_k U^{b+a}\).
Indeed the range of any coordinate map on the union has the same support as its range on the limiting projection by strong convergence.
Kernel dimensions then agree by subtraction.

Apply (4) to the system (5) with scalar powers cleared, selecting the pair and initially taking polynomial witnesses.
The limiting selected dimension is \(b\) by the graph property at nonzero sites.
The degree and rank in (4) here may depend on \(k\).
Filter the selected coefficient lists by requiring successive coefficients of the pair to vanish from degree zero upwards.
The dimensions of the possible next coefficients sum to the dimension of the lists, by successive kernel and image identities.
Each such coefficient belongs to \(M_k\), by dividing the whole solution by the corresponding power of \(u\), allowing poles in the witnesses.
Thus \(m\,\mathrm t P_k\ge mb-O_k(1)\), whence \(\mathrm t P_k\ge b\).

Conversely write \(P(u)\) for the actual graph projection of \(u^{-k}A(u)\) at a nonzero site.
For any projection \(Q\) from a bounded coefficient system defining \(M_k\), lift its columns to polynomial solutions of (5) by the relative inverse of the coordinate map on the solution module.
The polynomial matrix formed by the pairs is \(Q\) at zero and is fixed by \(P(u)\) on the left at every nonzero site.
Cut on the right by a projection of arbitrarily small complementary trace so the finitely many pair coefficients are bounded there, using intersections of spectral cutoffs.
On that projection the pairs converge to the cut of \(Q\) in norm, so \((I-P(u))Q\) tends to zero in trace square norm by first controlling the omitted trace using contractivity.
Taking \(Q\) increasing to \(P_k\) gives the same conclusion for \(P_k\).
Since \(\mathrm t P(u)=b\), this proves \(\mathrm t P_k=b\) and
\[
                             \|P(u)-P_k\|_2\to0                       \tag{6}
\]
by expanding the squared distance.

### Adjacent exponents

Let \(I_k\) be the input image of \(M_k\), and put \(i_k=d(I_k)\) with the limiting convention above.
The horizontal part of \(M_k\), consisting of the inputs paired with zero, is precisely \(I_{k+1}\).
Indeed in (5) a polynomial output vanishing at zero can be divided by \(u\), and conversely one multiplies by \(u\).
The vertical part has dimension \(b-i_k\) by projection to the input.

The input compression \(D_k(u)\) of \(P(u)\) is
\[
                       (I+|u|^{-2k} A(u)^* A(u))^{-1}
\]
by the graph formula in C837.
It converges in trace square norm to the input compression of \(P_k\), hence its law converges by moments on \([0,1]\).
The limiting compression has kernel dimension \(b-i_k\) by orthogonality to the projected input image, and its eigenspace at one has dimension \(i_{k+1}\) by the horizontal identity.
The homeomorphism \(s\mapsto(1+s^2)^{-1}\) from \([0,\infty]\) to \([0,1]\) therefore gives the asserted weak limit, with
\[
                               w_k=i_k-i_{k+1}.                        \tag{7}
\]
The mass at zero in the singular limit is at least \(b-r\), by the actual kernel masses.
Thus \(b-r\le i_k\le b\).

Return to the original (1), with degree and rank \(l,p\).
For degree below \(m\), filter just the input lists as above.
The possible coefficient of degree \(j\), given all earlier inputs zero, belongs to \(I_{-j}\) by dividing the input by \(u^j\) in (5) with \(k=-j\) and retaining the original output.
The input dimension in (4) has \(c=b\).
Separately filter the output lists.
Write \(X_0,Y_0,W_0\) for the original polynomial input, output and witnesses and suppose the output coefficients below \(j\) vanish.
For \(k=j+1\) in (5) take
\[
                        x=uX_0,\qquad y=u^{-j}Y_0,\qquad w=uW_0 .
\]
Then \(y\) is polynomial and \(u^k y=uY_0\), so this is precisely the original identity multiplied by \(u\).
At zero the input vanishes and the output is the original coefficient at \(j\).
It therefore belongs to the vertical part of \(M_{j+1}\).
As \(j\) runs from zero to \(m-1\), this uses each of the vertical dimensions \(b-i_h\) for \(1\le h\le m\) once.
Here \(c=r\).
Consequently
\[
       \sum_{j=0}^{m-1}(b-i_{-j})\le lp,\qquad
       \sum_{h=1}^m (i_h-b+r)\le lp .                                 \tag{8}
\]
The two endpoint limits of \(i_k\) are \(b\) and \(b-r\).
Telescoping (7) now gives the first identity in (2), and summing its negative and positive tails using (8) gives the second.

### Comparison at moving sites

By [C972](Yin_C_A0972_v1.md#a-pointwise-criterion) and C958, (3) gives uniform comparison of the traces of all fixed words of entries of projected solutions, and of ranks and slopes for each fixed expression form with arbitrary coefficients.
In particular the singular laws on the compact interval \([0,\infty]\) have asymptotically equal integrals against each fixed continuous function after any common positive dilations, even varying with \(j\) and the parameters.
Indeed powers of \((I+|A|^2)^{-1}\) after dilation use just products of graph entries, and polynomials approximate continuous functions in that compact coordinate.

Take any sequence of sites with \(j\to\infty\), passing to a constant subsequence or to a punctured sequence tending to a finite point or infinity.
In the constant case the two laws converge to the same law with convergence also of their masses at zero.
One bounded interval therefore suffices up to the prescribed loss, by exhausting the positive finite axis.
In the punctured case use the local coordinate in the statement, multiplying all equations by \(u^l\) after reversal at infinity.
This still has degree at most \(l\) and the system has the graph property at all nonzero local sites needed in the proof.
For each \(-m\le k<m\), after division by \(|u|^k\) the two laws have the same weak limit calculated above.
By (2) these finitely many interior masses sum to at least \(r-2lp/m>r-\epsilon\).
Choose \(B>1\) so the sum of the limiting masses on \((1/B,B)\) still exceeds \(r-\epsilon\).
The corresponding intervals scaled back by \(|u|^k\) are disjoint eventually.
Weak lower bounds on open intervals and convergence of both ranks to \(r\) give the desired cover on the logarithmic axis.
Failure of a common length bound for all sufficiently late \(j\) would give a sequence requiring lengths tending to infinity, contrary to this subsequence argument.

### Signs and products

For each self-adjoint form \(H\) use the identity of [C2148](Yin_C_A2148_v1.md#joint-products)
\[
       \operatorname{sgn} H=\frac2\pi\int_{\mathbb R}
                       e^s H(I+e^{2s}H^2)^{-1}\,ds .
\]
For a small prescribed mass loss take the common cover just proved, reflect it about zero and enlarge each interval by \(T>0\) at both ends.
Integrate on the resulting union.
For a nonzero spectral value with logarithmic absolute value covered, the omitted absolute integral including the prefactor is at most \(4e^{-T}/\pi\), by the two exponential tails of the scalar integrand about its center.
For other nonzero spectral values it is at most one, and zero contributes nothing.
Thus in trace norm this omission costs at most the prescribed mass loss plus \(4b e^{-T}/\pi\) for size \(b\).
The retained integral is a contraction by the scalar formula.

Use this for each sign, with the same sets on the two sides of each comparison.
The projections used as additional factors are contractions as well.
Telescoping bounds the accumulated trace error by the sum of the costs, also on entries by compression.
On the retained sets each integrand without the constant is a graph entry block of \(e^s H\).
All products of their entries with the other factors compare with uniform discrepancy tending to zero by C958.
The lengths are bounded for fixed loss and \(T\), so integrating these discrepancies still gives convergence to zero.
Now take arbitrarily small loss and large \(T\).
Apply signs to a fixed form minus a moving real scalar, together with the kernel projection to distinguish endpoint conventions.
Differences of half-line projections yield intervals, and applying this to a fixed \(A^*A\) covers singular values.

## Current assessment

[Selected decision](#decision-reviewed-integer-scales)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T07:36 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Graph limits, first moment of integer scales, simultaneous covers and joint comparisons with one real variable per sign. |
| argument | [Argument](#argument) | Leading pairs with Laurent witnesses, adjacent horizontal images, summable tails and truncated signs. |
| dependency | [C837](Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Graph presentation, projections and dimension from selectors. |
| dependency | [C1022](Yin_C_A1022_v1.md#decision-reviewed-generic-center) | Polynomial rank sublevels for a punctured parameter. |
| dependency | [C2282](Yin_C_A2282_v1.md#decision-reviewed-projected-multipliers) | Section estimate by evaluation and interpolation, detailed here. |
| dependency | [C972](Yin_C_A0972_v1.md#decision-reviewed-pointwise-uniformity) | Pointwise criterion with a common limiting tuple. |
| dependency | [C958](Yin_C_A0958_v1.md#decision-reviewed-uniform-slopes) | Uniform trace comparison of products of entries of projected solutions. |
| dependency | [C2148](Yin_C_A2148_v1.md#decision-reviewed-moving-cuts) | Sign integral and the joint product argument. |
| support | [Original proposal](Yin_C_A2287_v1.md#statement) | Same statement, corrected transfer to the vertical spaces in the argument. |

### Decision reviewed-integer-scales

| Field | Value |
| --- | --- |
| date | 2026-12-29T07:50 |
| status | proved |
| reason | At output degree j, multiplication of the original solution by the parameter gives a vertical pair at exponent j+1. Both sums in (8) now bound the required tails. R2255 verifies the entire revised argument from the limiting graphs through the joint sign test. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Graph limits, first moment of integer scales, simultaneous covers and joint comparisons with one real variable per sign. |
| argument | [Argument](#argument) | Leading pairs with Laurent witnesses, adjacent horizontal images, summable tails and truncated signs. |
| dependency | [C837](Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Graph presentation, projections and dimension from selectors. |
| dependency | [C1022](Yin_C_A1022_v1.md#decision-reviewed-generic-center) | Polynomial rank sublevels for a punctured parameter. |
| dependency | [C2282](Yin_C_A2282_v1.md#decision-reviewed-projected-multipliers) | Section estimate by evaluation and interpolation, detailed here. |
| dependency | [C972](Yin_C_A0972_v1.md#decision-reviewed-pointwise-uniformity) | Pointwise criterion with a common limiting tuple. |
| dependency | [C958](Yin_C_A0958_v1.md#decision-reviewed-uniform-slopes) | Uniform trace comparison of products of entries of projected solutions. |
| dependency | [C2148](Yin_C_A2148_v1.md#decision-reviewed-moving-cuts) | Sign integral and the joint product argument. |
| support | [Original proposal](Yin_C_A2287_v1.md#statement) | Same statement, corrected transfer to the vertical spaces in the argument. |
| review | [R2255](../audits/reviews/Yin_R_A2255_v1.md#finding) | Independent verification of the full revised proof including the corrected second filtration, the two moment bounds and the hypotheses of the comparison. |
