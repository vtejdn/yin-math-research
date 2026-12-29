---
author: Yin
---

# Sparse tensor selections with logarithmic loss invisible to large singular values in all tracial representations

There is a fixed boundedly invertible negative input on a torsion-free group for which large singular values cannot explain the addition cost of the constant construction of [C2372](Yin_C_A2372_v1.md#statement) at small density.
Indeed the regular logarithmic loss divided by the ambient size can grow like a positive power of the number of copies while the **positive** logarithmic integral divided by the same size tends to zero in **every** finite tracial representation, uniformly.
Here the input is boundedly invertible in the regular representation.
Other representations may have kernels.

I developed this comparison on 29 December 2026 UTC for Yin on [S49](../strategies/Yin_S_A0049.md#route) for [A0006](../tasks/Yin_T_A0006_v2.md#contract).
The positive-density estimate of [C2375](Yin_C_A2375_v1.md#statement) and the periodic input estimate of [C2380](Yin_C_A2380_v1.md#statement) suggested distinguishing the integral on all positive singular values from its positive part.
The proof estimates triangular factors after restricting their generators to the selected coordinates.
This keeps the size in the estimates equal to the selected width.

## Statement

Take a square integral group-ring matrix \(A\) of positive size over a discrete group \(J\).
Use the constant matrices of [C2372](Yin_C_A2372_v1.md#a-principal-block-of-a-unimodular-change-of-coordinates).
In particular \(B=B(0)\) has size \(m\), its first block has size \(a\), \(p=a/m\), and
\[
           H=B_{11}=\begin{pmatrix}0&A\\A^*&0\end{pmatrix}.
\]
In \(B^{\otimes n}\) over \(J^n\) retain all tensor coordinates having at least \(r\) positions in the first block, with \(np\le r\le n\) an integer.
Write \(X\) for the resulting principal matrix, so \(X=Y_1=R_1^*\Pi_1 R_1\) in the constant construction, and put
\[
           h=r-np,\quad N=m^n,\quad
           f=\Pr\{\operatorname{Bin}(n,p)\ge r\},\quad w=Nf .
\]
Thus \(w\) is the size of \(X\).
A tracial representation means a unitary representation into a finite von Neumann algebra with a faithful normal tracial state.
We sum the trace on matrix diagonals.
Use \(\mathcal P\) for the omitted-zero logarithm and \(L_+\) for its positive contribution, integrating \(\log^+ x\) with value zero at zero.

**Regular representation.**
If \(A\) is boundedly invertible in the regular representation and \(\mathcal P_J(A)<0\), then \(X\) is boundedly invertible there and for \(u\ge0\)
\[
 \mathrm t\,\mathbf1_{\{|\log |X|+b h|\ge u\}}
       \ \le\ Cw\exp(-cu^2/n),\qquad
                  b=\frac{-2\mathcal P_J(A)}{m p(1-p)}>0 .          \tag{1}
\]
The projection denotes the indicated spectral event.

**All tracial representations.**
Suppose for some \(\delta,\gamma>0\) that
\[
     \mathrm t\log (|A|\vee\delta I)\le-\gamma                        \tag{2}
\]
in every tracial representation of \(J\), using the spectral maximum with a scalar.
Then there is a \(\beta>0\) such that in every tracial representation of \(J^n\)
\[
 \begin{split}
 \mathrm t\,\mathbf1_{[\exp(-\beta h+u),\infty)}(|X|)
       &\le Cw\exp(-cu^2/n) \qquad(u\ge0),\\
 L_+(X)&\le Cw\sqrt n\,\exp(-c h^2/n).                              \tag{3}
 \end{split}
\]
All constants in these estimates may depend on the input and the stated hypotheses, independently of \(n,r\) and of the representation in (3).
No product assumption on its trace is needed.

There is a single finitely presented torsion-free \(J\) and one integral \(A\) satisfying both sets of hypotheses.
For this input one can choose an \(\epsilon>0\) and thresholds \(r=r(n)\) so that for all large \(n\)
\[
       \boxed{\quad
       -\mathcal P_{J^n}(X)\ge n^\epsilon N,\qquad
       \sup_{\text{tracial representations of }J^n} L_+(X)
                    \ \le\ n^{-\epsilon}N .\quad}                    \tag{4}
\]
In particular even allowing all these representations in the positive logarithm estimate of [C2375 (8)](Yin_C_A2375_v1.md#signed-additions-and-inverse-moments) cannot give a lower bound of order the loss for the additions in a direct computation with signed group translates.
The estimate gives no small circuit.
Computing \(R_1\) separately still has the cost in [C2380 (3)](Yin_C_A2380_v1.md#statement).
The sizes grow.

## Argument

### Triangular factors at the selected width

We first estimate products of elementary shears.
For each copy \(i\) let \(I+T_i\) be a lower shear for the split into first block and complement, so \(T_i\) maps the first block into the complement and is zero on the complement.
Use separate matrix coordinates and commuting coefficient algebras for the copies, as supplied by any representation of \(J^n\).
Assume \(\|T_i\|\le M\).
Let \(P\) be the selection projection.
The compression \(L\) of the product to \(P\) has
\[
             L=\exp Z,\qquad Z=P\left(\sum_i T_i\right)P
\]
on the selected space.
Indeed the shears commute and each is the exponential of its off-diagonal part.
The discarded space is invariant under every such part, so powers compress to powers.
For upper shears the selected space is invariant and the same formula holds.
Negating the off-diagonal parts gives the corresponding inverses.

Set \(D=(Z+Z^*)/2\).
For real \(s\)
\[
                       \mathrm t e^{sD}\le w\exp(M^2ns^2/2).        \tag{5}
\]
To see this, expand a moment of \(D\) in the \(n\) compressed summands of norm at most \(M\).
Each summand changes membership in the first block at its own position, or kills the vector.
A word contributing to a diagonal block must therefore use every position an even number of times.
Odd moments vanish.
For length \(2j\) we may pair equal occurrences and assign a position to each pair, giving at most \((2j)!n^j/(2^j j!)\) words.
Their individual traces have absolute value at most \(w M^{2j}\).
Summing proves (5).

For \(v\ge0\), let \(Q=\mathbf1_{[e^v,\infty)}(|L|)\) have trace \(d>0\).
Let \(Q_t\) project onto the image of \(e^{tZ}Q\) for \(0\le t\le1\).
Then
\[
     dv\le\tfrac12\mathrm t\log_Q(Q L^* L Q)
                       =\int_0^1\mathrm t(Q_t D)\,dt .
\]
The logarithm is in the corner.
Indeed differentiating the compressed Gram logarithm by [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) inserts the inverse Gram matrix between \(e^{tZ}Q\) and its adjoint, producing \(Q_t\).
By scalar Jensen on the spectral measure of \(D\) under \(\mathrm t(Q_t\,\cdot)/d\), followed by Jensen in \(t\), we have \(d e^{sv}\le\mathrm t e^{sD}\) for \(s>0\).
Optimizing gives
\[
                  \mathrm t\mathbf1_{[e^v,\infty)}(|L|)
                                   \le w\exp(-c v^2/n) .             \tag{6}
\]
One may increase \(M\) to at least one.
The same bound holds for the upper factor and both inverses.

### The two diagonal pivots

Write \(P_1\) for the single-copy first block projection.
We use invertible matrices \(B_i\) of the indicated size in the single-copy algebras, with bounded inverses, and first pivots \(H_i\) also boundedly invertible, all bounds uniform.
Assume the full logarithm is zero and
\[
                           \lambda_i=\mathrm t\log|H_i|\le-\eta<0
\]
under every faithful normal tracial state on the respective coefficient algebra, with matrix traces summed.
For the regular product case below only the actual single-copy states are required.
We continue to write \(\mathrm t\) when the particular state is clear.
The remaining pivot \(K_i\) has logarithm \(-\lambda_i\) by [C2372 (6)](Yin_C_A2372_v1.md#a-principal-block-of-a-unimodular-change-of-coordinates), and it and its inverse are uniformly bounded by that formula.
The selected compression factors as
\[
                        L\,D_*\,U .
\]
Here \(L,U\) are the compressed shear products just estimated and \(D_*\) has on a retained set \(S\) of first-block positions the tensor product of \(H_i\) for \(i\in S\) and \(K_i\) otherwise.
Indeed the upper factor preserves the selected space and the lower factor preserves the discarded space, including for the inverse shears.
The same computation applies to commuting copies even without a product trace.

For \(0\le s\le1\) let \(M_i^1(s)\) be the normalized matrix trace of \(|H_i|^s\), with values in the coefficient algebra, and \(M_i^0(s)\) that of \(|K_i|^s\).
Write
\[
                    g_s(S)=\tau\left(\prod_i M_i^{\mathbf1_{i\in S}}(s)\right)
\]
for the given tracial state on the coefficients.
The normalized exponential moment \(\mathrm t |D_*|^s/w\) equals the conditional expectation of \(g_s(S)\) for independent Bernoulli positions of parameter \(p\), given \(|S|\ge r\).
This follows by multiplying absolute values in separate commuting copies and counting matrix dimensions.

Let \(b_0=\eta/(mp(1-p))\).
For any tracial state \(\sigma\) on the single-copy algebra to which the hypotheses apply, Taylor expansion with uniformly bounded logarithms gives
\[
 \begin{split}
 \frac{\sigma(M_i^1(s))}{\sigma(M_i^0(s))}
       &\le\exp(-b_0 s+C_0s^2),\\
 \sigma\big(p e^{t(1-p)} M_i^1(s)+(1-p)e^{-tp} M_i^0(s)\big)
       &\le\exp(C_1 s^2) \qquad (|t|\le (b_0+C_0)s).                 \tag{7}
 \end{split}
\]
The first logarithmic derivative is \(\lambda_i/a+\lambda_i/(m-a)\).
In the second line the linear terms cancel for both variables.
The estimates apply when the state is weighted by any product of the positive invertible factors from the other positions, including the positive sums in the second line.
Indeed each such product commutes with the given copy, so normalizing the weighted trace gives a faithful normal tracial state on that copy.
In the regular product case the weighting leaves the marginal unchanged.

Put \(t=b_0s-C_0s^2\) and restrict \(s\) to a fixed interval \([0,s_0]\) with \(t\ge0\).
By the first line of (7) the function
\[
                        g_s(S)e^{t(|S|-np)}
\]
is decreasing under inclusion.
Its conditional average given \(|S|\ge r\) is at most its unconditional average, since its averages at fixed cardinality decrease by coupling with the initial segments of a uniform permutation.
The unconditional average is at most \(\exp(C_1 n s^2)\) by successively applying the second line of (7) to the product of those weighted sums.
On the selection \(|S|-np\ge h\).
This gives
\[
                       \mathrm t |D_*|^s/w
                             \le\exp(-b_0 s h+C_2 n s^2).            \tag{8}
\]
Consequently the upper tail of \(\log |D_*|\) at \(-b_0 h+v\), \(v\ge0\), is at most \(Cw\exp(-cv^2/n)\).
Indeed the logarithms have norm at most a constant times \(n\), and on the possible range \(v\le C_3 n\) use the exponential bound with \(s=c_3 v/n\) for sufficiently small \(c_3>0\).

For products, [C1311](Yin_C_A1311_v1.md#elementary-comparisons-and-minimality) bounds the tail above a product of thresholds by the sum of the tails above those thresholds.
One can take limits from below for closed thresholds.
Using (6) at \(v/3\) for each shear and the diagonal bound at \(-b_0 h+v/3\) proves
\[
     \mathrm t\mathbf1_{[\exp(-b_0 h+v),\infty)}(|L D_* U|)
                            \le Cw\exp(-cv^2/n) .                    \tag{9}
\]

### The regular lower tail

Take all \(B_i=B\) in the regular copies, so \(\lambda_i=2\mathcal P_J(A)\) and \(b_0=b\).
This gives the upper tail in (1).
For the opposite tail the product trace permits direct conditioning.
Given a set \(S\), the logarithms in its diagonal product have the distribution of a sum of independent, uniformly bounded variables of mean sum \(-b(|S|-np)\).
Their centered sum has both tails bounded by \(C\exp(-cv^2/n)\), by multiplying their exponential moments bounded by \(\exp(C s^2)\) after centering for \(|s|\le1\) and optimizing as above.

For \(j\ge0\) an integer the conditional probability of \(|S|\ge r+j\) given \(|S|\ge r\) is at most \(C\exp(-c j^2/n)\).
Indeed at \(k\ge r\) each consecutive binomial mass ratio at \(k+i\) is
\[
          \frac{(n-k-i)p}{(k+i+1)(1-p)}
              \le \exp\left(-\frac{i}{n+1}\right)
\]
up to the last mass.
Multiply for \(0\le i<j\) and sum over \(k\ge r\), using zero beyond the last mass.
It follows by splitting a deviation between the centered sum and \(b(|S|-r)\) that \(\log |D_*^{-1}|\) has upper tail at \(bh+v\) bounded by \(Cw\exp(-cv^2/n)\).
The same is true of the inverse product by (6) and the product comparison.
Inversion reverses the logarithms with sign change and all pivots are boundedly invertible.
This proves (1).

### Removing the invertibility requirement on the represented pivot

Assume (2).
For each represented copy let \(E_i=\mathbf1_{[0,\delta/3]}(|H|)\) in its first block.
In that copy replace \(H\) by
\[
                       H_i(z)=H+(2\delta/3) z E_i
\]
and change nothing else in \(B\).
Use the same complex variable \(z\) in all copies.
Since \(P_1 B^{-1}P_1=0\) by direct multiplication in [C2372](Yin_C_A2372_v1.md#a-principal-block-of-a-unimodular-change-of-coordinates), multiplying the modified matrix on the left by \(B^{-1}\) gives a lower shear.
Hence the modified full matrix and its inverse are uniformly bounded for \(|z|\le1\) with zero logarithm in every trace.

For \(|z|=1\) the pivot is bounded below in absolute value by \(\delta/3\), since \(H\) is selfadjoint.
On the small spectral block its absolute value is at most \(\delta\), and on the complement it is unchanged.
Thus under each of the single-copy traces used in (7) its logarithm is at most
\[
              \mathrm t\log(|H|\vee \delta I)
                    =2\mathrm t\log(|A|\vee\delta I)\le-2\gamma .
\]
The equality uses the common singular distribution of \(A,A^*\).
The coefficient algebra for each copy can be taken to be the von Neumann algebra generated by that copy.
Changing its trace as in (7) still gives a tracial representation of \(J\).
Thus the selected polynomial \(X(z)\) obeys (9) on the unit circle with \(\beta=b_0=2\gamma/(mp(1-p))\).

For any real \(y\),
\[
                  F_y(z)=\tfrac12\mathrm t\log(I+e^{-2y}X(z)^*X(z))
\]
is subharmonic.
For example, writing \(W=e^{-y}X(z)\), the mixed complex derivative is
\[
       \tfrac12\mathrm t\big((I+W^*W)^{-1}(W')^*
                         (I+WW^*)^{-1}W'\big)\ge0
\]
by the traced derivative of FK52 and the inverse rule as in [C468](Yin_C_A0468_v1.md#a-local-logarithmic-comparison).
It follows by the circle mean inequality that \(F_y(0)\) is bounded above by the circle average.

For \(u\ge\sqrt n\) put \(y=-\beta h+u/2\).
On the boundary, write \(x\) for the logarithms of the positive singular values.
The integral of \((x-y)_+\) is bounded by \(Cw\sqrt n\,e^{-cu^2/n}\) by (9) integrated from \(u/2\).
The difference between \(\tfrac12\log(1+e^{2(x-y)})\) and \((x-y)_+\) is bounded by \(\tfrac12\log 2\) everywhere and by \(e^{-u/2}\) below \(x=-\beta h+u/4\).
The remaining mass is bounded by (9) at \(u/4\).
Thus \(F_y(0)\le Cw\sqrt n\,e^{-cu^2/n}\) for \(\sqrt n\le u\le C_4 n\) with any fixed \(C_4\), adjusting constants.
Each singular value at least \(\exp(-\beta h+u)\) contributes at least \(u/2\) to \(F_y(0)\), and a zero contributes nothing.
Taking \(C_4\) large enough for the norm bound \(\|X\|\le C_5^n\) in every representation, and using the size bound for \(u<\sqrt n\), proves the first part of (3).
Integration from \(u=\beta h\) gives the second part.

### One fixed input and the thresholds

Use the integral two-copy block matrix in [C1222 (7)](Yin_C_A1222_v1.md#an-invertible-output-with-a-small-pivot-cost), before concatenating copies or linearizing.
For a sufficiently large admissible parameter \(P\), its group \(J=G_P*G_P\) is finitely presented and torsion-free and this matrix \(A\) is boundedly invertible in the regular representation.
To see the uniformity of (2), denote its outer size by \(d\), keeping the notation \(B_0,D_0,Q,C,\zeta_i\) of that calculation locally.
The matrix factors into integral or rational group-ring shears on the left and right of
\[
                 \operatorname{diag}(B_0,Z),\qquad
                 Z=D_0(2-\zeta_1-\zeta_2) C/Q .
\]
This is an algebraic identity.
In every representation \(\|Z\|\le z_*=4D_0\|C\|/Q\).
By [C1222 (5)–(7)](Yin_C_A1222_v1.md#an-invertible-output-with-a-small-pivot-cost),
\[
       \log\det B_0+d\log z_*
                =-d\log Q+O(dP^{1-10^{-9}})<0 .
\]
Fix such a parameter.
Extend the polar partial isometry of the represented \(A\) to a unitary in the finite matrix algebra, as in the [finite tracial adaptation of FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation).
Replace the absolute value by its maximum with \(\delta I\).
The resulting invertible matrix differs from the original by at most \(\delta\) in norm.
Undo the two shears, which preserves its logarithm, to get an invertible perturbation of \(\operatorname{diag}(B_0,Z)\) of norm error at most \(C_6\delta\).
The constant is uniform since the inverse shears have fixed finite group-ring entries.
By the norm perturbation comparison of singular values in [C1311](Yin_C_A1311_v1.md#elementary-comparisons-and-minimality), the logarithm is at most
\[
           \log\det(B_0+C_6\delta I)+d\log(z_*+C_6\delta).
\]
Indeed each decreasing singular value increases by at most \(C_6\delta\), and \(B_0\) is positive diagonal.
The displayed bound stays strictly negative for sufficiently small \(\delta>0\), proving (2).
It also bounds the regular logarithm of this invertible input from above.

Choose an exponent \(q\in[1/4,1/2)\) and let \(r\) be the smallest threshold with \(f\le n^{-q}\).
Uniformly in this interval for large \(n\),
\[
             \tfrac13 n^{-q}\le f\le n^{-q},\qquad
             c_7\sqrt{n\log n}\le h\le C_7\sqrt{n\log n}.            \tag{10}
\]
For the upper bound on \(h\) use the centered exponential moment estimate for the binomial as above.
For the lower bound the mode has mass at least \(c/\sqrt n\) by Chebyshev and lies within one of \(np\) by the consecutive ratios.
In the range from the mode to \(np+j+\sqrt n\), \(0\le j\le C_7\sqrt{n\log n}\), every consecutive ratio is at least \(\exp(-C(j+\sqrt n)/n)\) by its explicit formula.
Thus summing over an interval of length comparable to \(\sqrt n\) above \(np+j\) gives probability at least \(c\exp(-C'(1+j^2/n))\).
This exceeds \(n^{-1/4}\) at \(j=c_7\sqrt{n\log n}\) for small enough \(c_7>0\).
The ratio at \(r-1\) is at least \(1/2\), so the probability at the preceding threshold is at most \(3f\).
This proves (10).

By (1) the mean logarithm differs from \(-bh\) by at most \(C\sqrt n\) in the regular representation.
Consequently
\[
      -\mathcal P_{J^n}(X)/N\ge c n^{1/2-q}\sqrt{\log n},\qquad
      L_+(X)/N\le C n^{1/2-q-c c_7^2}
\]
where the second estimate follows from (3) and is uniform in the representation.
Choosing \(q\) sufficiently close to \(1/2\) and then \(\epsilon>0\) sufficiently small proves (4).

## Current assessment

[Selected decision](#decision-reviewed-all-traces)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T16:31 |
| status | open |
| reason | Independent verification is pending for the concentration estimates, the comparison over all traces, the input and the choice of thresholds. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two-sided regular estimate, uniform one-sided estimate, simultaneous separation on one torsion-free input and scope for circuit comparisons. |
| argument | [Argument](#argument) | Moment estimates after compression, trace changes, perturbation of the represented pivots, uniform clipped logarithm and thresholds. |
| dependency | [C2372](Yin_C_A2372_v1.md#decision-reviewed-tensor-selection) | Construction, shears and selected tensor factorization. |
| dependency | [C1311](Yin_C_A1311_v1.md#decision-reviewed-coset-minimality) | Spectral comparisons for products and perturbations. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Traced derivative, polar extension, product formula and corner adaptation. |
| dependency | [C468](Yin_C_A0468_v1.md#decision-reviewed-lamp-comparison) | Smooth subharmonic trace comparison. |
| dependency | [C1222](Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | Two-copy matrix and group, algebraic Schur identity, pivot cost and invertibility on the regular space. |
| support | [C2375](Yin_C_A2375_v1.md#decision-reviewed-signed-additions) | Positive logarithms in the circuit test. |
| support | [C2380](Yin_C_A2380_v1.md#decision-reviewed-cyclic-inputs) | Separate cost of the selector and distinction from the section construction. |

### Decision reviewed-all-traces

| Field | Value |
| --- | --- |
| date | 2026-12-29T16:35 |
| status | proved |
| reason | Independent review supports both concentration bounds, including the weighted traces and the perturbation at kernels, and confirms the uniform separation for a fixed torsion-free input. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two-sided regular estimate, uniform one-sided estimate, simultaneous separation on one torsion-free input and scope for circuit comparisons. |
| argument | [Argument](#argument) | Moment estimates after compression, trace changes, perturbation of the represented pivots, uniform clipped logarithm and thresholds. |
| dependency | [C2372](Yin_C_A2372_v1.md#decision-reviewed-tensor-selection) | Construction, shears and selected tensor factorization. |
| dependency | [C1311](Yin_C_A1311_v1.md#decision-reviewed-coset-minimality) | Spectral comparisons for products and perturbations. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Traced derivative, polar extension, product formula and corner adaptation. |
| dependency | [C468](Yin_C_A0468_v1.md#decision-reviewed-lamp-comparison) | Smooth subharmonic trace comparison. |
| dependency | [C1222](Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | Two-copy matrix and group, algebraic Schur identity, pivot cost and invertibility on the regular space. |
| support | [C2375](Yin_C_A2375_v1.md#decision-reviewed-signed-additions) | Positive logarithms in the circuit test. |
| support | [C2380](Yin_C_A2380_v1.md#decision-reviewed-cyclic-inputs) | Separate cost of the selector and distinction from the section construction. |
| review | [R2351](../audits/reviews/Yin_R_A2351_v1.md#finding) | Independent verification of the full statement and argument, all declared inputs at the specified interfaces and the limitation of the circuit test. |
