---
author: Yin
---
# An integer growth term with a full interval of extensions at one inverse

A polynomial of fixed degree can see the neighborhoods of two sites on a large cycle without detecting how far apart the sites are.
One inverse can detect their distance.
This yields different limits on a localization even when all matrix observations on the original algebra have ordinary limits.

## Statement

Use [quadratic points](Yin_C_A1059_v1.md#definition-of-the-spectrum-of-finite-systems) and [scale invariant terms](Yin_C_A1062_v1.md#the-limit-at-zero).
Adjoint symmetry means \(w(F)=w(F^*)\) at all rectangular sizes.
Let \(A\) be the free unital complex \(*\)-algebra on \(s,b,c\) subject only to \(b=b^*,c=c^*\).
Put
\[
           H=1+(1-s)^*(1-s),\qquad X=cH^{-1}b .
\]
Consider both the universal localization at \(H\) alone and the [iterated localization \(A_\infty\)](Yin_C_A1064_v1.md#definition-of-the-extensions-and-continuity-at-scale-zero) at all \(I+Y^*Y\).

There is an adjoint symmetric scale invariant term \(w\) on \(A\), integer valued on every matrix, with
\[
                            w(s)=0,\qquad w(b)=w(c)=1 .
\]
For either localization the set of possible values \(\widetilde w(X)\) over all scale invariant extensions is exactly \([0,2]\).
Every value occurs with adjoint symmetry.

Let \(V_0\) be the point of scalar evaluation at \(s=b=c=0\).
The same interval is the set of values at \(X\) of all quadratic points extending \(V_0+w\) on either localization.
Each value occurs for a point in the pointwise closure of points coming from finite-dimensional representations with normalized matrix trace.
The original point \(V_0+w\) is even an ordinary pointwise limit of a sequence of such bounded points.
Consequently the [unique extension map](Yin_C_A1064_v1.md#the-extension-theorem), restricted to the points of finite-dimensional representations with normalized matrix trace, has no continuous extension to their pointwise closure.

## Argument

### Matrix evaluations and logarithmic growth

Fix \(0\le\lambda\le1/2\).
Use the cyclic shift \(U_N e_j=e_{j+1}\) on \(N\) sites numbered modulo \(N\), and the coordinate projections \(p_j\).
For \(N\ge4\) set
\[
 \begin{split}
      d_N&=\max\{\lfloor\sqrt N\rfloor,\lfloor\lambda N\rfloor\},
      \qquad t_N=e^{N^2},\qquad q_N=e^{-4N},\\
      s_N&=q_N U_N,\qquad b_N=t_N p_0,\qquad c_N=t_N p_{d_N}.
 \end{split}
\]
We have \(d_N\le N/2\), \(d_N\rightarrow\infty\) and \(d_N/N\rightarrow\lambda\).
The evaluations extend to both localizations since every complex matrix \(I+Y^*Y\) is invertible, and they agree along the induced map from the first localization to the second.
For a matrix \(F\) over any of these algebras write \(F_N\) for its evaluation and use the ordinary unnormalized trace in
\[
           L(Z)=\operatorname{Tr}\log(I+Z^*Z),\qquad
           w_{N,\lambda}(F)=\frac{L(F_N)}{2N^2}.
\]
Fix a single free ultrafilter \(\omega\) on the positive integers for all parameters and all matrices.
We will use
\[
                 \widetilde w_\lambda(F)
                       =\lim_{N\rightarrow\omega} w_{N,\lambda}(F).       \tag{1}
\]

Here are bounds verifying that (1) is finite on the entire iterated localization.
For complex matrices of input width \(m\), comparison and subadditivity in [C1064 (3)–(4)](Yin_C_A1064_v1.md#comparison-on-forms-bounded-below) give
\[
 \begin{aligned}
 L(D Z)&\le L(D)+L(Z),\\
 L(Z+Y)&\le L(Z)+L(Y)+2m\log2 .
 \end{aligned}                                                        \tag{2}
\]
For the second inequality use \((Z+Y)^*(Z+Y)\le2Z^*Z+2Y^*Y\) and \(L(\sqrt2 Z)\le L(Z)+m\log2\).
These comparisons apply to ordinary matrix traces by [C1059](Yin_C_A1059_v1.md#recognition) and positive rescaling.
The same formulas apply to the rectangular matrices after evaluation, with \(m\) then their actual input width.
Each of \(b_N,c_N\) contributes \(\log(1+t_N^2)=2N^2+O(1)\).
The shift term and fixed scalar matrices have uniformly bounded norm, hence contribute \(O(N)\) for a fixed matrix size over the algebra.
Every adjoined inverse is a contraction at evaluation, and each of its entries is a compression between coordinate blocks.
Adjoints leave \(L\) unchanged by equality of the nonzero singular values.
Thus (2) bounds \(L(F_N)\) by \(O_F(N^2)\) for any fixed expression, including a matrix assembled from finitely many entries using scalar matrix units.

All the axioms of a scale invariant term hold in (1).
Indeed each \(w_{N,\lambda}\) is a positive multiple of a quadratic point, so the comparisons pass to the limit along with direct sums and zero values.
The normalization \(w_{N,\lambda}(1)=\log 2/(2N)\) tends to zero.
For a scalar \(a>0\), \(|L(aZ)-L(Z)|\le 2m|\log a|\) by the scalar inequality on singular values.
Since \(m=O_F(N)\), this proves scale invariance.
The limit also has adjoint symmetry.

### All polynomial observations have common integer limits

Fix a polynomial matrix \(F\) of degree at most \(k\) over \(A\).
The terms with neither \(b\) nor \(c\) give matrices of bounded norm.
Removing them changes \(L(F_N)\) by \(O_F(N)\), by (2) applied in both directions.
Every remaining word travels by at most \(k\) nearest neighbor steps and must meet a prescribed site at each occurrence of \(b\) or \(c\).
For large \(N\) the two radius \(k\) neighborhoods are disjoint, and any word meeting both sites vanishes.
Both the input and the output of a word meeting just one site are supported in its neighborhood.
After permuting input and output coordinates separately, the remaining matrix therefore consists of two fixed-size rectangular blocks and zeros.
Translating the second site to the origin gives the same local coordinates at both sites.
Each block is \(D(t_N,q_N)\) for a polynomial matrix \(D(t,q)\) independent of \(N\) and \(\lambda\), since each shift contributes \(q\) and each site projection contributes \(t\).

For real \(t,q\) the polynomial \(\det(I+D(t,q)^* D(t,q))\) is real and at least one.
Write it as \(\sum_{j=0}^h a_j(q)t^j\) with \(a_h\) a nonzero polynomial.
The exponent \(h\) is even, since for fixed real \(q\) with \(a_h(q)\ne0\) both signs of large \(t\) are allowed.
For sufficiently small positive \(q\), \(a_h(q)\) is positive and its logarithm is \(O(1+|\log q|)\) in absolute value, by its first nonzero coefficient at zero.
It follows that \(\log a_h(q_N)=O(N)\).
The lower powers contribute \(o(a_h(q_N)t_N^h)\), since their coefficients remain bounded and \(t_N=e^{N^2}\).
Consequently \(L(D(t_N,q_N))/(2N^2)\rightarrow h/2\).

Summing the two blocks proves that the ordinary limit of \(w_{N,\lambda}(F)\) exists for each \(F\) over \(A\) and is an integer independent of \(\lambda\).
Denote this restriction by \(w\).
The generator values follow from the preceding bounds and the exact evaluations at \(b_N,c_N\).

### The inverse detects the distance

In the chosen evaluation,
\[
           H_N=a_N I-q_N(U_N+U_N^*),\qquad a_N=2+q_N^2 .
\]
The norm-convergent geometric series for \(H_N^{-1}\) has nonnegative entries.
No walk from \(0\) to \(d_N\) has fewer than \(d_N\) steps, there is at least one of that length, and the number of walks of length \(j\) is at most \(2^j\).
Writing \(u_N=(H_N^{-1})_{d_N,0}\) gives
\[
       \frac{q_N^{d_N}}{a_N^{d_N+1}}
                \le u_N\le \frac{(2q_N/a_N)^{d_N}}{a_N-2q_N}.
\]
Thus \(\log u_N=-4Nd_N+O(N)\).
The only nonzero singular value of \(X_N\) is \(t_N^2 u_N\).
Since \(0\le 2-4\lambda\le2\),
\[
            \widetilde w_\lambda(X)
              =\lim_{N\rightarrow\infty}
                    \frac{\log(1+t_N^4 u_N^2)}{2N^2}
              =2-4\lambda .                                           \tag{3}
\]
At the endpoint \(2-4\lambda=0\) the same limit follows from
\(0\le\log(1+e^{2a})-2\max(a,0)\le\log2\).

Conversely, \(H^2\ge I\) in the order of sums of squares already over \(A\).
Congruence by \(H^{-1}\) gives \((H^{-1})^*H^{-1}\le I\) in either localization.
Hence every scale invariant extension gives \(H^{-1}\) value zero.
By [the product inequality in C1062](Yin_C_A1062_v1.md#subtracting-the-limit-preserves-comparison) the value at \(X\) lies between zero and \(w(c)+w(b)=2\).
This bound requires no symmetry.

### Normalized points and finite-dimensional approximation

The scalar evaluation at zero extends to both localizations.
Write \(V_0\) also for the resulting point, which is continuous at scale zero and has \(V_0(X)=0\).
By [the decomposition in C1062](Yin_C_A1062_v1.md#the-limit-at-zero), any extension of \(V_0+w\) splits into a continuous point extending \(V_0\) and a scale invariant term extending \(w\).
By uniqueness in [C1064](Yin_C_A1064_v1.md#the-extension-theorem) its continuous part is the scalar evaluation point.
The range assertion for normalized extensions follows from (3).

For the approximation let \(V_{N,\lambda}(F)=L(F_N)/(N\log 2)\), the point of normalized matrix trace.
The convex combination
\[
 \left(1-\frac{\log 2}{2N}\right)V_0
                       +\frac{\log 2}{2N}V_{N,\lambda}
             =\left(1-\frac{\log 2}{2N}\right)V_0+w_{N,\lambda}
\]
converges pointwise along the same \(\omega\) to \(V_0+\widetilde w_\lambda\), with ordinary pointwise convergence to \(V_0+w\) on \(A\).
One can use a single normalized matrix trace at each stage.
Take the direct sum of the \(N\)-dimensional evaluation with copies of scalar evaluation at zero to reach total dimension \(\lceil 2N^2/\log 2\rceil\).
The ratio of the resulting weight of \(V_{N,\lambda}\) to the displayed weight tends to one, so the \(O_F(N^2)\) estimate ensures all coordinate limits stay unchanged.
These are bounded points by C1059.
Each ultralimit belongs to the pointwise closure because every finite set of coordinate neighborhoods holds simultaneously on a set belonging to \(\omega\).

Any continuous map on this closure agreeing with unique extension at the finite-dimensional points would force the same limit at \(X\) for all these approximations.
Their images are the same finite-dimensional evaluations on the localization by C1064, contradicting (3).

## Current assessment

[Selected decision](#decision-reviewed-inverse-interval)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-21T10:52 |
| status | open |
| reason | The example tests uniqueness of extension beyond continuity at scale zero even under adjoint symmetry and approximation by bounded points. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both localizations, all rectangular matrices over the original algebra, the exact intervals for extensions and pointwise closure. |
| argument | [Argument](#argument) | Growth bounds, polynomial neighborhoods, integer limits, the inverse entry, upper bound and normalized approximations. |
| dependency | [C1059](Yin_C_A1059_v1.md#recognition) | Bounded quadratic points supplied by finite-dimensional evaluations with normalized trace. |
| dependency | [C1062 decomposition](Yin_C_A1062_v1.md#the-limit-at-zero) | Continuous and invariant parts of any normalized extension, with compatibility under restriction. |
| dependency | [C1062 product inequality](Yin_C_A1062_v1.md#subtracting-the-limit-preserves-comparison) | Subadditivity under multiplication for a scale invariant term, without adjoint symmetry. |
| dependency | [C1064 comparison](Yin_C_A1064_v1.md#comparison-on-forms-bounded-below) | Gain subadditivity and the product estimate for the finite logarithmic observations. |
| dependency | [C1064 extension](Yin_C_A1064_v1.md#the-extension-theorem) | Universal maps and uniqueness for the scalar evaluation and the bounded approximations on both localizations. |

### Decision reviewed-inverse-interval

| Field | Value |
| --- | --- |
| date | 2026-12-21T10:57 |
| status | proved |
| reason | Polynomial observations see two disjoint neighborhoods, whereas an inverse entry measures the distance between them. The general upper bound and the cyclic evaluations give the entire interval. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both localizations, all rectangular matrices over the original algebra, the exact intervals for extensions and pointwise closure. |
| argument | [Argument](#argument) | Growth bounds, polynomial neighborhoods, integer limits, the inverse entry, upper bound and normalized approximations. |
| dependency | [C1059](Yin_C_A1059_v1.md#recognition) | Bounded quadratic points supplied by finite-dimensional evaluations with normalized trace. |
| dependency | [C1062 decomposition](Yin_C_A1062_v1.md#the-limit-at-zero) | Continuous and invariant parts of any normalized extension, with compatibility under restriction. |
| dependency | [C1062 product inequality](Yin_C_A1062_v1.md#subtracting-the-limit-preserves-comparison) | Subadditivity under multiplication for a scale invariant term, without adjoint symmetry. |
| dependency | [C1064 comparison](Yin_C_A1064_v1.md#comparison-on-forms-bounded-below) | Gain subadditivity and the product estimate for the finite logarithmic observations. |
| dependency | [C1064 extension](Yin_C_A1064_v1.md#the-extension-theorem) | Universal maps and uniqueness for the scalar evaluation and the bounded approximations on both localizations. |
| review | [R1025](../audits/reviews/Yin_R_A1025_v1.md#finding) | Uniform finiteness, integer limits, both localizations, all endpoint values, normalized approximations and all cited inputs. |
