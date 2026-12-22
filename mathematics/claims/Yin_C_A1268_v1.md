---
author: Yin
---
# Which scalar geometries admit the two kinds of valuation

Suppose comparison of two matrices means that the first sends every vector to one of smaller or equal size.
Compatibility with direct sums forces a power law for this size, even before imposing a triangle inequality.
The two valuation problems then separate.
The marked problem needs the same finite power on both sides.
The unmarked problem needs the Hilbert power, even for one direction of comparison.

I developed this test on 22 December 2026 UTC for Yin's [Banach calibration of A0009](../tasks/Yin_T_A0009_v2.md#flexible-milestones-for-calibration).
For norms compare [Aubrun and Nechita, Theorem 1.1](../audits/literature/AN11/readme.md#unaudited-discovery-overview) on tensor multiplicativity for real sequences.
Here comparison of direct sums allows blocks of different sizes to be replaced independently.
The resulting proof uses no characterization theorem for norms.

## Statement

### Gauges and matrix comparison

For each \(m\ge0\) take two finite nonnegative functions \(N_m,M_m\) on \(\mathbb C^m\) with
\[
        N_m(t x)=|t|N_m(x),\qquad M_m(t x)=|t|M_m(x),\qquad
        N_1(1)=M_1(1)=1.
\]
Use the appropriate length subscript implicitly.
On the scalar ring \(\mathbb C\), at \(e=1\), put
\[
 \begin{aligned}
 A\preceq_{\mathrm c} B
       &\ \Longleftrightarrow\ N(Ax)\le N(Bx)\quad\text{for all columns }x,\\
 A\preceq_{\mathrm r} B
       &\ \Longleftrightarrow\ M(A^{\mathsf T}x)\le M(B^{\mathsf T}x)
                                         \quad\text{for all columns }x .
 \end{aligned}                                                        \tag{1}
\]
The two matrices have equal numbers of columns in the first line and equal numbers of rows in the second.
Use [C1258 v2, Definitions 1–3](Yin_C_A1258_v2.md#compatible-spaces-examples-and-streamlined-valuations).
Write \(\|x\|_p=(\sum_i|x_i|^p)^{1/p}\) for \(0<p<\infty\), and use the maximum for \(p=\infty\), zero on the empty vector.

1. Compatibility holds exactly for \(N=\|\cdot\|_p,\ M=\|\cdot\|_q\) with \(0<p,q\le\infty\).
   Each exponent is unique and the triangle inequality for that gauge is equivalent to its exponent being at least one.
2. On these compatible spaces the bilateral spectrum is nonempty exactly for \(p=q<\infty\), when it consists of one point.
   Writing \(B=(b_1\ \cdots\ b_k)\), put
   \[
    d_{p,A}(b)=\inf_x\left\|\binom{x}{Ax+b}\right\|_p .
   \]
   Then
   \[
       V_{\mathrm L}(A,B)=\sum_{j=1}^k d_{p,A}(b_j)^p,\qquad
       V_{\mathrm R}(A',B')=V_{\mathrm L}((A')^{\mathsf T},(B')^{\mathsf T}).   \tag{2}
   \]
   For \(p\ge1\) this uses distance to the graph of \(A\) in the \(\ell^p\) sum.
   In particular the unmodified affine substitutions, central mark comparisons, additive splitting and difference coupling all hold.
3. The tracial spectrum is nonempty exactly for \(p=q=2\), with unique point
   \[
                              V(A)=\log_2\det(I+A^*A).                 \tag{3}
   \]
   Already the column comparison of increments, with \(V(1)=1\) and vanishing on zero matrices, forces \(p=2\) and (3), independently of the row preorder.
4. For the matrix norms on scalars induced by \(\ell^p\rightarrow\ell^p\), \(1\le p\le\infty\), the stabilized preorders of C1258 v2 are (1) with \(q=p'\), the conjugate exponent.
   Thus both spectra are empty there unless \(p=2\).
   In contrast (2) works for every finite \(p\) with the same gauge on the two sides.
   At \(p=1\) the fitted value for \(A=B=1\) is \(1\), and for \(1<p<\infty\) it is \(2^{1-p}\).
   In the latter range the identity of complementary values
   \(V_{\mathrm L}(1,1)+V_{\mathrm R}(1,1)=1\) holds only for \(p=2\).

## Argument

### Grouping coordinates

Treat \(N\) first.
On a one-column matrix, comparison is precisely comparison of \(N\) by homogeneity.
Replace each column \(x_j\) in a block diagonal sum by the one-entry column \(N(x_j)\).
The two matrices compare in both directions by direct-sum compatibility.
Multiplying on the right by a column of ones gives
\[
          N((x_j)_j)=N\big((N(x_j))_j\big),                           \tag{4}
\]
where the left side means concatenation.
The same reasoning with inequalities gives coordinatewise monotonicity on absolute values.
Here singleton blocks remove all phases.
Zero length blocks cause no difficulty since their size is zero.
Partial permutations acting by left multiplication are contractions, so one may also permute coordinates or add zeros without changing the answer.

Set \(h(n)=N(1,\ldots,1)\) on \(n\) entries for \(n\ge1\).
It is nondecreasing, at least one, and (4) gives \(h(mn)=h(m)h(n)\).
Comparing \(n^k\) between powers of two with exponents \(\lfloor k\log_2 n\rfloor\) and \(\lfloor k\log_2 n\rfloor+1\) and taking \(k\)-th roots gives \(h(n)=n^\alpha\) for \(\alpha=\log_2 h(2)\).
For \(\alpha=0\) the largest coordinate and the constant vector of that size give the maximum rule.
Otherwise take \(p=1/\alpha\).
Grouping blocks of \(n_j\) ones and using homogeneity gives
\[
            N\big(((n_j/m)^{1/p})_j\big)
                           =\left(\sum_j n_j/m\right)^{1/p}
\]
for nonnegative integers \(n_j\) and positive \(m\).
Squeeze each coordinate power between rationals to obtain the formula on all inputs.
The same proof works for \(M\).
Conversely these formulas make multiplication, direct sums and partial permutations compatible.
The triangle inequality holds for the usual norm range by Hölder's inequality and fails below one on the first two coordinate vectors.

By [C1258 v2, Item 1](Yin_C_A1258_v2.md#decision-reviewed-compatible-spaces-and-minimal-valuations), zero marks have zero cost, values are nonnegative, the right unit is normalized, tracial points vanish on all zero matrices, and the definitions agree with [C1186 v2](Yin_C_A1186_v2.md#bilateral-valuations-and-the-spectrum), since negation preserves both gauges.
At \(e=1\) the splitting (11) gives additivity in the list of marks.
Indeed appending zero fitting columns changes no value, by inclusion and projection on the variables in (9), and likewise in (10).

### Coupling forces the common exponent

A function \(H\) on \([0,\infty)\) satisfying \(H(|1+t|)=H(|t|)\) for every \(t\in\mathbb C\) is constant.
Indeed for \(|t|=1\) the left argument runs over \([0,2]\), and any larger argument can be reduced by steps of one.

At empty fitting let \(f(r),g(r)\) be the costs of a scalar mark \(r\ge0\) on the left and right.
By (1) and the empty comparisons a single column \(b\) has value \(f(\|b\|_p)\), and a row \(a\) has value \(g(\|a\|_q)\).
Both scalar functions are nondecreasing, vanish at zero and equal one at one.
Coupling (12) in size one makes \(f-g\) constant by the preceding observation, so \(f=g\).

For \(s\ge0\) put \(H_{p,s}(r)=f(\|(r,s)\|_p)-f(r)\) and similarly with \(q\).
Apply (12) to
\[
                             \begin{pmatrix}t&0\\s&u\end{pmatrix}.
\]
After splitting the marks, the equality is
\[
 H_{p,s}(|1+t|)-H_{p,s}(|t|)
   =H_{q,s}(|1+u|)-H_{q,s}(|u|).
\]
Setting \(u=-1/2\), then \(t=-1/2\) in the separate tests, makes both functions constant in their argument.
The constants are their values \(f(s)\) at zero.
Thus
\[
       f(\|(r,s)\|_p)=f(r)+f(s)=f(\|(r,s)\|_q).
\]
The maximum rule is impossible at \(r=s=1\).
For a finite \(p\), \(t\mapsto f(t^{1/p})\) is nondecreasing and additive on \([0,\infty)\).
It equals the identity by normalization, first on rationals and then by squeezing.
This forces \(f(r)=r^p=r^q\), hence \(p=q\).

### All fits

The single mark cost is forced by two comparisons.
For any \(x\), substitution into the pencil gives
\[
 V_{\mathrm L}(A,b)\ \le\
 V_{\mathrm L}\left(\varnothing,\binom{x}{Ax+b}\right)
   =\left\|\binom{x}{Ax+b}\right\|_p^p .
\]
This is (9) with no variables on the right, and \(L=x\).
Conversely if \(A\) has width \(n\) and \(d=d_{p,A}(b)\), then
\[
                   |d t|\le\left\|\binom{x}{Ax+bt}\right\|_p
                         \qquad(x\in\mathbb C^n,\ t\in\mathbb C),
\]
by scaling for \(t\ne0\) and trivially for \(t=0\).
Thus the empty fitting with mark \(d\), ignoring the variables on the other side, is a lower comparison in (9).
This proves (2) by splitting and transposition.

For existence, an affine comparison in (9) bounds each cost after substituting the corresponding column of variables into the right pencil and using its mark coordinate vector.
Take the infimum and sum.
If \(U\preceq_{\mathrm r} I_k\), \(U^{\mathsf T}\) is contractive on \(\ell^p\).
For any matrix \(X\) of fitted columns use \(XU\) to fit \(BU\).
The entrywise \(p\)-power sum of
\[
                          \binom{X}{AX+B}U
\]
is bounded by that of the unmultiplied matrix by applying this contraction to each row.
Taking infima column by column gives the mark comparison, including for \(p<1\).
The right tests follow by transposition.
Splitting holds directly and at empty fitting both sides give the sum of the \(p\)-th powers of all absolute entries, proving the coupling and normalization.

### A potential for adding rows

Assume only the stated vanishing and normalization and the column comparison (13) of C1258 v2.
At a zero background this comparison makes \(V(A)\) monotone for (1) on fixed widths, by taking the identity map between variables.
In particular rows may be permuted and \(V\) on one column equals \(f(\|\cdot\|_p)\) for the nondecreasing scalar function \(f(r)=V(r)\).
For a background \(A\) of positive width and a single row \(b\) of that width define
\[
              \lambda_A(b)=\max_{x\ne0}\frac{|bx|}{\|(x,Ax)\|_p}.
\]
The maximum exists by continuity on a Euclidean sphere.
Then
\[
                   V\binom{A}{b}-V(A)=f(\lambda_A(b)).                \tag{5}
\]
Indeed for \(\lambda=\lambda_A(b)>0\) use the row map \(X=b/\lambda\) to compare with the empty scalar background and mark \(\lambda\).
For the reverse use a maximizing column normalized to graph size one, mapping a scalar variable to the original variable space.
These meet both premises of (13) by (1).
For \(b=0\) use \(X=0\) in both directions.

On two scalar rows \(a,b\ge0\) this gives
\[
                  f(\|(a,b)\|_p)=f(a)+f(b/\|(1,a)\|_p).
\]
For \(p=\infty\), take \(a=b=1\) to get a contradiction.
For finite \(p\), \(g(s)=f((s-1)^{1/p})\) on \(s\ge1\) satisfies \(g(st)=g(s)+g(t)\) by setting \(s=1+a^p,\ t=1+b^p/s\).
It is nondecreasing and \(g(2)=1\), hence \(g(s)=\log_2 s\) by rational approximation of \(\log_2 s\).

Take now two rows \(a=(\alpha,1),\ b=(r,0)\), with \(\alpha>0,\ r\ge0\).
Compute \(2^{V}\) for the stack in both orders, with \(t=1+r^p\).
Adding \(b\) last in (5) gives an affine function of \(t\), namely
\[
                  2^{V(a)}\big(1+(t-1)\lambda_a((1,0))^p\big).
\]
Adding \(a\) last uses the denominator \((t|x_1|^p+|x_2|^p)^{1/p}\).
For \(p>1\) the norm of the row relative to this denominator is the \(\ell^{p'}\) norm of \((\alpha t^{-1/p},1)\), by equality in Hölder.
Thus with \(\alpha=1\) the other answer is
\[
                       t+(1+t^s)^{1/s},\qquad s=1/(p-1).
\]
The second derivative of the last term is
\((s-1)t^{s-2}(1+t^s)^{1/s-2}\), so compatibility requires \(s=1\).
For \(0<p\le1\) the row norm is the maximum of the two absolute coefficients after rescaling, since the \(\ell^p\) gauge dominates the one-norm and coordinate vectors give equality.
With \(\alpha=2\) we get \(t+\max(2^p,t)\), again not affine on \([1,\infty)\).

It remains to check \(p=2\).
Then \(\lambda_A(b)^2=b(I+A^*A)^{-1}b^*\) by Cauchy–Schwarz after changing variables.
The determinant after adding the row is multiplied by \(1+\lambda_A(b)^2\), by factoring out the positive square root of \(I+A^*A\) on both sides.
Formula (5) now forces (3), row by row.
For existence, put \(G_A=I+A^*A\) and similarly \(G_C\).
In a comparison of increments \(B\preceq_{\mathrm c}DX,\ C_1^{\mathrm c}X\preceq_{\mathrm c} A_1^{\mathrm c}\), one has \(B^*B\le X^*D^*DX\) and \(X^*G_C X\le G_A\).
Thus
\[
 \det(I+G_A^{-1/2} B^*B G_A^{-1/2})
 \le\det(I+D X G_A^{-1}X^*D^*)
 \le\det(I+D G_C^{-1}D^*).
\]
Indeed \(G_C^{1/2}XG_A^{-1/2}\) is contractive.
The two matrices of the forms \(Y^*Y,YY^*\) have the same nonzero eigenvalues with multiplicity, and determinant is monotone on positive definite matrices by factoring out the smaller one.
Taking logarithms gives (13).
The row comparison is its transpose, forcing \(q=2\) for any two-sided solution and holding at \(q=2\) since (3) is invariant under transpose.

### Operator norms and the scalar fit

In the stabilized column comparison for the induced operator norms, tests with one input vector and no stabilization give precisely the first line of (1).
Conversely this line persists after adjoining identity summands and applying to each input vector following any matrix multiplier.
For the row comparison transpose everything, since the \(\ell^p\) operator norm equals the \(\ell^{p'}\) operator norm of the transpose by duality of finite-dimensional norms.
This proves the assertion about the stabilized preorders.
Finally \(|x|+|1+x|\ge1\) gives the answer at \(p=1\), and convexity gives the minimum \(2^{1-p}\) at \(x=-1/2\) for \(p>1\) finite.

## Current assessment

[Selected decision](#decision-reviewed-gauge-rigidity)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T09:53 |
| status | open |
| reason | The proposed proof uses only a triangular square at empty fitting for the common exponent, and two rows for rigidity of the unmarked potential. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All pointwise gauges, existence and uniqueness for the two spectra, one-sided rigidity, stabilization and complementarity. |
| argument | [Argument](#argument) | Grouping, difference coupling, two fit comparisons, mark substitution, row increments and scalar calculations. |
| dependency | [C1258 v2](Yin_C_A1258_v2.md#decision-reviewed-compatible-spaces-and-minimal-valuations) | Compatible spaces, both definitions, automatic normalizations, stabilization and equivalence in Item 1. |
| dependency | [C1186 v2](Yin_C_A1186_v2.md#decision-reviewed-symmetric-spaces-and-valuations) | Bilateral and tracial conventions for the equivalent definitions. |

### Decision reviewed-gauge-rigidity

| Field | Value |
| --- | --- |
| date | 2026-12-22T09:56 |
| status | proved |
| reason | I accept R1219 on compatible scalar gauges, the two distinct exponent criteria and the comparison with the multiplicative characterization of norms. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All pointwise gauges, existence and uniqueness for the two spectra, one-sided rigidity, stabilization and complementarity. |
| argument | [Argument](#argument) | Grouping, difference coupling, two fit comparisons, mark substitution, row increments and scalar calculations. |
| dependency | [C1258 v2](Yin_C_A1258_v2.md#decision-reviewed-compatible-spaces-and-minimal-valuations) | Compatible spaces, both definitions, automatic normalizations, stabilization and equivalence in Item 1. |
| dependency | [C1186 v2](Yin_C_A1186_v2.md#decision-reviewed-symmetric-spaces-and-valuations) | Bilateral and tracial conventions for the equivalent definitions. |
| review | [R1219](../audits/reviews/Yin_R_A1219_v1.md#finding) | Independent inspection of both directions for each spectrum, the one-sided test, stabilization, all endpoint cases and both dependencies. |
