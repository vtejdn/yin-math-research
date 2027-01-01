---
author: Yin
---

# Exponentially many copies of one power and of all the shorter powers

For Yin on 1 January 2027 UTC along [S49](../strategies/Yin_S_A0049.md#route) for [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) I considered [the one-column test](Yin_C_A2925_v1.md#statement) with exponentially many copies.
For tensor powers the [change of measure in C2869](Yin_C_A2869_v1.md#computation-of-the-rate) uses an independent product law.
Ordinary powers have no such law.
Here each fixed shift degree gives a positive sum on independent sites.
Concatenating these sums also handles a corner of the moment exponent.

## Statement

### Two functions of the moment order

For integers \(k,b\ge1\) use \(0\ne B\in M_k(\mathbb ZG)\) of total absolute coefficient sum at most \(b\), an integer \(m\ge b^4+b^2\), and the **independent** matrix \(T=T_m\) of [C2923](Yin_C_A2923_v1.md#two-choices-of-sites) of size \(l=k^2+1\).
As in [C2925](Yin_C_A2925_v1.md#a-coefficient-problem-at-one-fixed-integer), enlarge a trivial base group to the integers.
Write \(\tau\) for the group probability trace, \(\mathrm t\) for its sum on matrix diagonals, \(\|X\|_p^p=\mathrm t |X|^p\), and \(A_n=m^{-n}T^n\).
For \(H=B^*B\) put
\[
  \delta=\inf(\sigma(H^2)\setminus\{0\}),\qquad r_0=m-\delta\ge b^2 .
\]
Thus \(\delta=0\) when the positive spectrum approaches zero.
Form \(b_i=B^*e_i,\ C_i=H^2+\sum_{j\le i}b_j b_j^*\) in the original group and put the entire pair \(b_i,C_{i-1}\) into copy \(i\).
For \(r>r_0\) set
\[
       g_i(r-m)=1+b_i^*(r-m+C_{i-1})^{-1}b_i,\qquad
       L_p(r)=\prod_i\|g_i(r-m)\|_p,\quad p>0 .                         \tag{1}
\]
Take the inverse on the support of \(H\) in the corresponding copy.
These formulas extend the ones for \(r>m\).
Define \(s(p)\) to be the unique \(r>r_0\) with \(L_p(r)=r\) when \(L_p(r_0+)>r_0\), and \(r_0\) otherwise.
Put
\[
             F(p)=p\log(s(p)/m),\qquad F_+(p)=\max(0,F(p)).
\]
Write \(T_{\mathrm a}\) for the restriction of \(T\) that keeps the last scalar and restricts each preceding block to the support of \(H\) in its own copy.
The complementary part, if present, acts by \(mI\).
Use the original trace on the restriction, without renormalizing it.
Then
\[
 \begin{split}
 \lim_{n\to\infty} n^{-1}\log\|m^{-n}T_{\mathrm a}^n\|_p^p &= F(p),\\
 \lim_{n\to\infty} n^{-1}\log(1+\|A_n\|_p^p)
       =\lim_{n\to\infty} n^{-1}\log\sum_{j=0}^n\|A_j\|_p^p &= F_+(p).
 \end{split}                                                          \tag{2}
\]
In particular \(F_+(p)=p\log^+(r_p(T)/m)\) in C2923 (4).

### Rates for the two tests

Take \(c>0\) and integers \(d_n=\exp(cn+o(n))\).
Use \(Z_n=A_n\) or \(Z_n=\bigoplus_{j=0}^n A_j\).
With \(s_n(t)\) the decreasing singular values of \(Z_n\) in summed trace, write
\[
   D_{n,d_n}=\inf_{X,Y} d_n^{-1/2}\|Z_n^{\oplus d_n}-XY\|_2 ,
\]
where \(X,Y\) are one column and one row over the dyadic group ring on the same wreath product.
Use the conventions and equivalent infima of C2925 (1)–(2).

For a function \(f\) equal to \(F\) or \(F_+\) set
\[
    V_f(c)=\inf_{p>0}\frac{f(p)+c}{p},\qquad
    W_f(c)=\min_{0<p\le2}\left\{\frac{f(p)+c}{p}-\frac c2\right\}.       \tag{3}
\]
Then the limits
\[
        \lim_n\frac{\log s_n(1/d_n)}n,\qquad
        \lim_n\frac{\log D_{n,d_n}}n                                   \tag{4}
\]
are as follows, in that order.

* For \(A_n\) alone they are \(V_F(c),W_F(c)\) if \(B\) is injective.
  If \(B\) has a kernel, take the maximum of each of these numbers with zero.
* For the direct sum they are \(V_{F_+}(c),W_{F_+}(c)\), with or without a kernel.

In both versions the positive parts of both limits tend as \(c\downarrow0\) to \(\log^+(\rho(T)/m)\), with \(\rho\) the outer Brown radius.
Their differences from this value are between zero and \(C(k,b,m)\sqrt c\) for \(0<c\le1\), with a computable constant.

The two error rates can have **opposite signs** at the same \(c\) already for one scalar on the integers.
Also, for the scalar \(1-(1-x_0)U\) of [C1849](Yin_C_A1849_v1.md#statement) at zero drift, the two error rates are equal and strictly positive for every \(c>0\), at every allowed \(m\).
Its omitted logarithm is zero, so both positive rates tend to zero.
Thus a fixed positive rate of replication cannot in general replace the subexponential test for an individual lower bound.

## Argument

### Positive coefficients at a fixed shift degree

The support projection of \(H\) contains each \(b_i\) in the sense that it fixes the column.
It reduces the \(C_j\) in that copy, and on its range \(\delta I\le C_j\le m I\).
The coupled blocks use only these columns and their adjoints.
This proves the asserted splitting, including for different choices of the copy in the successive rows.

For the scalar at one shift site set
\[
         A(r)=r^{-1}\prod_i g_i(r-m)=\sum_{j\ge1}a_j r^{-j}.
\]
The product uses independent copies, including the whole \(C_{i-1}\) in copy \(i\).
The coefficient of \(r^{-h}\) in the \(i\)-th factor, for \(h\ge1\), is
\[
                    b_i^*(m-C_{i-1})^{h-1}b_i\ge0 .
\]
The expansion converges in norm for \(r>r_0\), since each such column sees only the indicated support.
Consequently \(a_1=I\) and all \(a_j\) are positive, by commutation of distinct factors.
In particular \(A(r)\ge I/r\) and \(\|A(r)\|_p=L_p(r)/r\).
Monotonicity in operator order within each factor gives monotonicity of its moment by spectral dimension comparison.
This gives continuity and strict decrease of \(L_p(r)/r\) to zero on \(r>r_0\), where continuity follows from norm continuity and functional calculus.
Thus \(s(p)\) is well defined.

Let \(e\) be the last scalar column.
Write \([\,\cdot\,]_q\) for the homogeneous part of shift degree \(q\), and take \(n\ge q\ge1\).
After removing the shift on the left the scalar entry is
\[
        P_{n,q}=u^{-q} e^*[T^n]_q e
           =\sum_{j_1+\cdots+j_q=n,\ j_i\ge1}
                               a_{j_1}\otimes\cdots\otimes a_{j_q}.    \tag{5}
\]
Indeed [C2923 (9)](Yin_C_A2923_v1.md#separating-powers-by-shift-degree) gives the coefficients at infinity of \((u A(r))^q\) after canceling the extra \(r^{-1}\).
Removing \(u^q\) places the factors at \(q\) distinct consecutive sites in the order shown, starting at \(1-q\).
In particular
\[
   \sum_{n\ge q}r^{-n}P_{n,q}=A(r)^{\otimes q},\qquad
   P_{n+n',q+q'}\ge P_{n,q}\otimes P_{n',q'} .                          \tag{6}
\]
The latter inequality uses the terms with the prescribed intermediate length.
These operators need not commute for different lengths on the same sites.

### The moment exponent of the active part

We claim that
\[
           s(p)=\sup_{n\ge q\ge1}\|P_{n,q}\|_p^{1/n}.                 \tag{7}
\]
Denote the right hand side by \(s\).
It is at least one since \(P_{n,n}=I\).
For \(r>s(p)\), (6) gives \(\|P_{n,q}\|_p\le r^n\) by trace comparison, so \(s\le s(p)\).

To see \(s\ge r_0\), take \(0<\epsilon<r_0\) and work temporarily in the original group.
The projection \(Q=\mathbf1_{(0,\delta+\epsilon]}(H^2)\) is nonzero.
Some \(Q b_i\ne0\) since \(\sum_i b_i b_i^*=H\).
Use the first such \(i\).
Then \(Q\) reduces \(C_{i-1}\) and its restriction there is the one of \(H^2\).
Consequently, in that copy, for \(j\ge2\),
\[
         a_j\ \ge\ b_i^*(m-C_{i-1})^{j-2}b_i
             \ \ge\ (r_0-\epsilon)^{j-2}b_i^*Q b_i .                  \tag{8}
\]
Taking \(q=1\) and letting \(j\to\infty\), then \(\epsilon\downarrow0\), proves the lower bound.

For \(r>s\), apply [C2923 (6)](Yin_C_A2923_v1.md#moment-comparisons) with weights proportional to \((n-q+1)^{-2}\) in (6).
It gives
\[
 \left(\frac{L_p(r)}r\right)^{pq}\le
 C_p\sum_{n\ge q}(n-q+1)^{2p}(s/r)^{np}
       \le C_{p,s/r}(s/r)^{pq}.
\]
Thus \(L_p(r)\le s\) by taking \(q\)-th roots and limits.
This proves (7).

To compare (7) to powers of the whole active matrix, first note that (5) is a compression followed by removal of the shift, after extracting one degree.
A degree of \(T_{\mathrm a}^n\) is the average with phases of \(n+1\) twists on the shift grading.
Each twist sends \(u\) to \(\zeta u\) for an \((n+1)\)-st root of unity and preserves the trace and the active subspace.
The comparison of moments just used gives
\[
              \|P_{n,q}\|_p^p\le(n+1)\|T_{\mathrm a}^n\|_p^p.          \tag{9}
\]
For a fixed \(P_{j,q}\), concatenate \(\lfloor n/j\rfloor\) copies, filling any remaining length \(a\) with \(P_{a,a}=I\) if \(a>0\).
The trace of a tensor product factors on the sites.
Thus (6) and (9) give a liminf for \(\|T_{\mathrm a}^n\|_p^{1/n}\) at least \(\|P_{j,q}\|_p^{1/j}\).

For the upper bound write \(V=T_{\mathrm a}\), \(D=(I-ee^*)V\), so \(V=D+ee^*V\).
The zeroed last row makes \(D\) block triangular in the order of the scalar followed by the successive blocks.
All diagonal norms are at most \(r_0\).
Expansion along the finitely many strictly triangular steps gives
\(\|D^a\|\le C(a+1)^k r_0^a\), since \(r_0\ge1\).
First expand from the right and then from the left to get
\[
 V^n=D^n+\sum_{b=0}^{n-1}V^{n-1-b}e e^*V D^b,\qquad
 V^j e=\sum_{a=0}^j D^a e(e^*V^{j-a}e).
\]
The term \(a=j\) is the all-\(D\) term.
The entries \(e^*V^h e=e^*T^h e\) for \(h\ge1\) are the sums of \(u^q P_{h,q}\) for \(1\le q\le h\), by (5) and the zero last row at degree zero.
For \(h=0\) the entry is one.
After expansion the number of terms is polynomial in \(n\), and their \(p\)-norms are bounded by a polynomial times \(s^n\) by (7), \(s\ge r_0\), and the bounded factor estimate of C2923.
Use C2923 (6) with equal weights.
The resulting polynomial factor does not affect the rate.
This proves the first limit in (2), and summation and the inactive part give the other limits.

When \(s(p)>r_0\) one can locate the lengths giving the bound at a fixed degree.
Write \(x=\log s(p)\), \(h(y)=\log L_p(e^y)-y\) near \(x\), and \(\alpha=-h'(x)\ge1\).
These derivatives exist because the inverses vary analytically and the positive factors are bounded away from zero.
For example their powers are locally norm differentiable by the binomial series about a sufficiently large scalar.
By (6)
\[
 \|e^{-nx}P_{n,q}\|_p\le
                    \exp\{n(y-x)+qh(y)\}.
\]
For \(|n-\alpha q|>\epsilon q\), choose \(y=x\pm d\) with sign opposite to \(n-\alpha q\) and \(d>0\) so small that \(|h(y)+\alpha(y-x)|\le\epsilon d/2\).
The bound is exponentially small in \(q+|n-\alpha q|\).
The full sum at \(e^x\) has \(p\)-norm one.
With the inverse square weights above, the outside terms contribute exponentially little to the sum bounding its \(p\)-moment.
Some term inside thus has \(p\)-moment at least a negative power of \(q\).

### Concatenation and trace costs

Use pairs of real numbers \((I,x)\) with \(I\ge0\) supplied by any \(n\ge q\ge1\) through
\[
      \tau\mathbf1_{[e^{nx},\infty)}(m^{-n}P_{n,q})\ \ge\ e^{-nI}.      \tag{10}
\]
Include every weaker pair, increasing \(I\) or decreasing \(x\).
In particular \((0,-\log m)\) is available.
The values \(x\) have a common upper bound \(M\), since the coefficient is a compression of an average of twists and \(\|T^n\|\le\|T\|^n\).
For the direct sum include also \((0,0)\), taking \(M\ge0\).
Let \(\mathcal K\) be the closed convex hull in the corresponding case.

For \(f=F\) in the first case and \(f=F_+\) in the second, we have
\[
            f(p)=\sup_{(I,x)\in\mathcal K}(p x-I).                     \tag{11}
\]
Indeed each pair from (10) gives the upper bound \(p x-I\le F(p)\) by (7).
For the converse let \(g\) be the supremum for the first case.
It is finite and \(g\ge-p\log m\).
Every scalar \(X=m^{-n}P_{n,q}\) then satisfies
\[
       \tau\mathbf1_{[t,\infty)}(X)\le \min(1,e^{ng}t^{-p})
                       \qquad(t>0)
\]
by using the actual trace when positive.
Integration up to \(e^{nM}\), splitting at \(e^{ng/p}\), gives
\[
                      \tau X^p\le e^{ng}(1+n(pM-g)).
\]
Apply this to \(m^{-hn}P_{hn,hq}\) and use (6) to bound its \(p\)-moment below by \((\tau X^p)^h\).
Take \(h\)-th roots and let \(h\to\infty\).
Now (7) proves (11), and adding \((0,0)\) takes the positive part.

A finite convex combination of pairs (10) with weights \(\lambda_i\) is asymptotically realizable in a **single** coefficient at every sufficiently large total length \(n\).
For the pair supplied by length \(n_i\) use \(\lfloor n\lambda_i/n_i\rfloor\) blocks.
In the first case fill the bounded remaining length with length-one blocks.
In the second case the weight at \((0,0)\) can be left unused by taking a shorter power \(j\le n\), and the same holds for any rounding remainder.
In (6) the concatenated coefficient dominates the tensor product of the selected coefficients.
The tensor product of the spectral projections in (10) has trace at least the product of the indicated masses, and the tensor product of the operators is at least the product threshold on it.
By spectral dimension comparison the resulting normalized coefficient at length \(j\) and some degree \(q\) has mass at least
\[
              \exp(-nI-o(n))\quad\text{above or at}\quad
              \exp(nx-o(n))                                          \tag{12}
\]
for the combined pair \((I,x)\).
If nothing is used, take the initial identity block.

Pass from the coefficient to \(Z_n\) as follows.
Let \(a\) be strictly below the threshold in (12).
Split \(Z_n\) by the right spectral projection of \(|Z_n|\) on \((a,\infty)\), of trace \(t\).
One part has norm at most \(a\), the other has rank at most \(t\).
On extracting the indicated block, averaging the \(j+1\) twists with phases, compressing and removing the shift, the first part still has norm at most \(a\) and the other has rank at most \((j+1)t\).
Indeed trace rank is subadditive by taking spans of the ranges.
On the kernel of this last part the coefficient has norm at most \(a\), so \((j+1)t\) is at least the mass in (12).
The same reasoning applies to the restricted powers alone.
Thus one may use (12) also for \(Z_n\) with strict lower threshold half as large and a polynomial loss of mass.

### Computing the two limits

First use just the active part in the single power case and the full direct sum in the other case.
For either input the \(p\)-moment has rate \(f(p)\) by (2).
For the restriction alone use the singular quantile and the square root of the integral of the squared singular values from trace parameter \(1/d_n\) to the end, as in [C2925 (2)](Yin_C_A2925_v1.md#a-coefficient-problem-at-one-fixed-integer).
All comparisons for this restriction concern only these spectral quantities.
For the actual matrices C2925 identifies the latter quantity with the column error.
The moment bound for the quantile and [C2925 (7)](Yin_C_A2925_v1.md#passing-to-a-single-column) for the integral give the two upper rates (3).
In fact the quantile is at most \(d_n^{1/p}\|Z_n\|_p\), and for \(p\le2\) one uses this estimate on the power \(2-p\) in the integral.
The trace parameter lies strictly inside the available trace for large \(n\).

If \(I<c\) in (12), removing trace \(1/d_n\) leaves at least half the indicated mass after the polynomial loss, for all large \(n\).
Hence the liminf for the quantile rate is at least \(x\), and for the error rate it is at least \(x-I/2\).
By approximation this applies to every \((I,x)\in\mathcal K\) with \(I<c\).
It applies at equality by first mixing with the available pair of cost zero, since \(c>0\).

For completeness put
\[
       v_a(c)=\sup_{(I,x)\in\mathcal K,\ I\le c}(x-aI)
                              \qquad (a=0,1/2).
\]
This is finite, concave and nondecreasing on \(c\ge0\), by convex combinations.
At \(c>0\) it has a supporting slope \(t\ge0\), by the ordered right and left secant slopes.
For every \((I,x)\in\mathcal K\) this gives \(x-aI\le v_a(c)+t(I-c)\).
Conversely an upper bound on \(x-(a+t)I\) gives one on \(x-aI\) for \(I\le c\) by adding \(tc\).
It follows that
\[
        v_a(c)=\inf_{t\ge0}\left\{tc+\sup_{\mathcal K}(x-(a+t)I)\right\}.
\]
If \(a=t=0\) the same infimum results by approaching \(t=0\) from above, by testing each fixed pair.
Putting \(p=1/(a+t)\) in (11) gives exactly (3).
For \(a=1/2\) a finite supporting slope gives a minimum.
This proves the limits with the indicated restrictions.
For a nonzero inactive part, the single power adds a fixed positive mass at one.
This gives lower rates at least zero, and taking the union of the spectra cannot decrease the quantile or the remaining integral.
The quantile is at most the maximum of one and the original quantile.
For the integral one can remove the same trace in the active part and add the entire inactive contribution, which gives the needed upper bound.
This completes (4).

### The radius limit and two examples

Put \(\beta=\log^+(\rho(T)/m)\).
By [C2926 (7)](Yin_C_A2926_v1.md#upper-moments-measured-at-the-actual-radius) and (2),
\[
                  F(p)\le F_+(p)\le p\beta+C_1p^2
                                    \qquad(0<p\le1).
\]
Use \(p=\sqrt c\) for the upper estimate on both positive rates.
For the lower estimate [C2926 (6)](Yin_C_A2926_v1.md#the-threshold-and-the-column-infimum) gives at least \(\beta\) for the positive error rate.
The quantile rate is at least the error rate by \(v_0(c)\ge v_{1/2}(c)\).
This proves the claimed limit and bounds.

To distinguish the rates on the integers, take, for \(N\) a sufficiently large integer,
\[
   B=1-N(2-z-z^{-1})+(z-z^{-1})^9,\qquad
   b=4N+513,\qquad m=b^4+b^2 ,
\]
where \(z\) generates the group.
On the circle the last term is purely imaginary and vanishes only at \(1,-1\), where the real part is nonzero.
Thus there is a spectral gap at zero.
Here the sole factor at \(r=m\) is \(1+1/|B|^2\).
The logarithmic integral of \(|B|\) is nonnegative.
Indeed multiply by a monomial and use the nonzero integral leading coefficient and the circle mean \(\log^+|\alpha|\) of \(\log|z-\alpha|\) for each root, by the logarithm series inside or outside the circle.
Consequently
\[
           \lim_{p\downarrow0}L_p(m)
               =\exp(\tau\log(1+1/|B|^2))\le 1+b^2<m,
\]
where boundedness gives the limit by differentiation at zero.
Since \(r_0<m\), we have \(s(p)<m\) at some \(0<p<2\).
Thus \(W_F(c)<0\) for all sufficiently small \(c>0\).

On the other hand at \(\theta_N\in(0,\pi)\) satisfying \(2-2\cos\theta_N=1/N\), one has \(|B(e^{i\theta_N})|\le 2^9 N^{-9/2}\).
The derivative in angle is bounded by an absolute constant times \(N\).
On an interval of length \(N^{-11/2}\) about this point the same estimate holds with a larger constant.
Hence \(L_2(m)\) is at least a positive constant times \(N^{9-11/4}\), greater than \(m\) for large \(N\).
So \(F(2)>0\).
The minimum defining \(W_{F_+}(c)\) is positive for every \(c>0\), since the penalty is positive at \(p<2\) and the moment term is positive at two.
Both signs in this example are for the untruncated logarithms in (4).

Finally, for the zero drift lamp, [C2923 (4)–(5) and the scalar example](Yin_C_A2923_v1.md#the-price-of-fixing-the-exponent) give \(s(p)>m\) for every \(p>0\).
Hence \(F=F_+\) and the common error rate is positive by (3).
[C1849](Yin_C_A1849_v1.md#statement) gives injectivity and zero logarithm, so \(\exp(\tau\log(1+B^*B)-2\mathcal P_G(B))\le1+b^2\le m\).
Thus \(\rho(T)\le m\) by [C2922 (4)](Yin_C_A2922_v1.md#statement) and C2923, proving the last assertions.

## Current assessment

[Selected decision](#decision-reviewed-exponential-copies)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-01T16:38 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Independent sites, fixed-order moment limits, exponential multiplicities, quantiles and errors of single powers and direct sums, radius limit and the two examples. |
| argument | [Argument](#argument) | Positive coefficient concatenation, active restriction and moment formula, convex combinations of spectral projections, rate optimization, the radius estimates and examples. |
| dependency | [C2923](Yin_C_A2923_v1.md#decision-reviewed-shrinking-moments) | The independent matrix, shift degree coefficients, moment comparison and fixed-order tests. |
| dependency | [C2925](Yin_C_A2925_v1.md#decision-reviewed-single-column) | Spectral formula for one column and row and its moment bound. |
| dependency | [C2926](Yin_C_A2926_v1.md#decision-reviewed-integer-vector) | Uniform moment and lower error estimates at the exterior radius. |
| dependency | [C2922](Yin_C_A2922_v1.md#decision-reviewed-radius-thresholds) | Original radius threshold for the lamp example. |
| dependency | [C1849](Yin_C_A1849_v1.md#decision-reviewed-uniform-lamp) | Zero logarithm and injectivity at zero drift. |
| support | [C2869](Yin_C_A2869_v1.md#decision-reviewed-approximation-rates) | Earlier formula for tensor powers and motivation for comparing trace costs. |

### Decision reviewed-exponential-copies

| Field | Value |
| --- | --- |
| date | 2027-01-01T16:44 |
| status | proved |
| reason | Positive shift coefficients give the full moment limit and both rates for the independent construction at every fixed positive replication exponent. The direct sum and single power can have opposite error exponents. The torsion-free lamp already precludes a fixed positive replication exponent in the original test. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Independent sites, fixed-order moment limits, exponential multiplicities, quantiles and errors of single powers and direct sums, radius limit and the two examples. |
| argument | [Argument](#argument) | Positive coefficient concatenation, active restriction and moment formula, convex combinations of spectral projections, rate optimization, the radius estimates and examples. |
| dependency | [C2923](Yin_C_A2923_v1.md#decision-reviewed-shrinking-moments) | The independent matrix, shift degree coefficients, moment comparison and fixed-order tests. |
| dependency | [C2925](Yin_C_A2925_v1.md#decision-reviewed-single-column) | Spectral formula for one column and row and its moment bound. |
| dependency | [C2926](Yin_C_A2926_v1.md#decision-reviewed-integer-vector) | Uniform moment and lower error estimates at the exterior radius. |
| dependency | [C2922](Yin_C_A2922_v1.md#decision-reviewed-radius-thresholds) | Original radius threshold for the lamp example. |
| dependency | [C1849](Yin_C_A1849_v1.md#decision-reviewed-uniform-lamp) | Zero logarithm and injectivity at zero drift. |
| support | [C2869](Yin_C_A2869_v1.md#decision-reviewed-approximation-rates) | Earlier formula for tensor powers and motivation for comparing trace costs. |
| review | [R2922](../audits/reviews/Yin_R_A2922_v1.md#finding) | Independent review of both limits, the active and inactive parts, concatenation, quantiles, optimization, radius comparison, examples and dependencies. |
