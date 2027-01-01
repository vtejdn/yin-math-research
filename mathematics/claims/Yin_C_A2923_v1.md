---
author: Yin
---

# Testing the determinant by a polynomial bound on trace moments of finite powers

For Yin on 1 January 2027 UTC along [S49](../strategies/Yin_S_A0049.md#route) for [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) I tested how to recognize the Brown radius crossing in [C2922](Yin_C_A2922_v1.md#statement) using only finite powers.
At any fixed positive moment order this can ask for a negative power moment of the original singular values.
Already one scalar of logarithm zero excludes every fixed order.
The order \(1/\log(n+2)\) at power \(n\) gives a polynomial estimate equivalent to the original lower bound.
This tests actual integral matrices in the original group extended by a shift of independent copies.

## Statement

### Two choices of sites

Use any discrete group \(G\), a nonzero \(B\in M_k(\mathbb ZG)\) of total absolute coefficient sum at most \(b\), and integers \(k,b\ge1\).
Use the notation of [C2922 (1)–(4)](Yin_C_A2922_v1.md#statement), including \(H=B^*B\), \(E(B)=\exp(\mathrm t\log(I+H)-2\mathcal P_G(B))\), \(K=b^4+b^2\), with left convolution, regular trace \(\mathrm t\) summed over the diagonal, and \(\mathcal P_G\) omitting the zero singular values.
Let \(m\ge K\) be an integer.
Use the integral matrix \(T=T_m\) of size \(k^2+1\) specified by
\[
  b_i=B^* e_i,\quad C_i=H^2+\sum_{j=1}^i b_j b_j^*,\qquad
  y_i=t+\sum_{j=1}^i b_j^* x_j,\quad y_0=t,
\]
\[
     (x_1,\ldots,x_k,t)\longmapsto
     \left(\big((mI-C_{i-1})x_i+b_i y_{i-1}\big)_{i=1}^k,\ u y_k\right).
\]
Here \(x_i\) has width \(k\), \(t\) is scalar and \(u\) is the shift of the restricted wreath product by the integers.
We allow either of these conventions.

* In the original matrix all base coefficients are in \(G\) at site zero.
* For the independent copies use \(G^k\) at site zero.
  Use \(C_{i-1},b_i\) and \(b_i^*\) in the \(i\)-th factor, including that choice of \(b_i^*\) in all later \(y_j\).
  Each \(C_{i-1}\) is calculated in the original \(G\) before embedding it whole in its designated factor.

Both use torsion-free groups when \(G\) is torsion-free.
Both have the same maximum of \(m\) and the outer Brown radius \(\rho(T)\), given by C2922 (4) and its crossing equation.

Write
\[
  \|X\|_p=(\mathrm t |X|^p)^{1/p},\quad
  r_p(T)=\limsup_{n\to\infty}\|T^n\|_p^{1/n}\qquad(0<p<\infty).
\]
We use the formula also below one, where it need not be a norm.

### The decreasing exponent

For either choice, put
\[
       p_n=\frac1{\log(n+2)},\qquad
       L_n(T)=\mathrm t\left|m^{-n} T^n\right|^{p_n}
                                \quad(n\ge1).
\]
Then \(\mathcal P_G(B)>-\infty\) if and only if for some such \(m\),
\[
                         L_n(T)\le C(k,b,m)(n+2)^4\quad (n\ge1).       \tag{1}
\]
A computable choice of \(C(k,b,m)\) suffices.
The following quantitative implications hold, with \(c_b=1+\log(1+b^2)/\log3\).
\[
 \begin{split}
       \log m\ge e^{k c_b}\log E(B)&\quad\Longrightarrow\quad (1),\\
       \text{any polynomial bound on }L_n(T)
                &\quad\Longrightarrow\quad E(B)\le m .
 \end{split}                                                         \tag{2}
\]
If \(E(B)>m\), there is \(c>0\) depending on the input and \(m\) such that \(L_n(T)\ge\exp(cn/\log(n+2))\) for every sufficiently large \(n\).
Thus the original uniform equivalence holds as well, using a common \(m\) at fixed \(k,b\) and allowing an arbitrary kernel.
This applies also to the family on a single fixed original group, and explicit bounds pass both ways.
The zero input in A0006 needs no test.

More generally for every sequence \(q_n>0\) tending to zero with \(n q_n\to\infty\), for each fixed input and either choice one has
\[
         \lim_{n\to\infty}\max\big(m,\|T^n\|_{q_n}^{1/n}\big)
                                =\max(m,\rho(T)).                     \tag{3}
\]

### The price of fixing the exponent

For \(x>0\) put
\[
       g_i(x)=1+b_i^*(x+C_{i-1})^{-1}b_i,\qquad
       \Lambda_p(x)=\prod_{i=1}^k\|g_i(x)\|_p .
\]
Use the original group probability trace on these scalar operators.
For the independent copies and fixed \(p>0\) one has
\[
 \boxed{\quad r_p(T)\le m\quad\Longleftrightarrow\quad
                           \Lambda_p(0+)\le m .\quad}                \tag{4}
\]
If \(\Lambda_p(0+)>m\), then \(r_p(T)\) is exactly the unique \(r>m\) satisfying \(\Lambda_p(r-m)=r\).
For the original choice the same formula with \(\Lambda_{kp}\) gives an upper bound on \(\max(m,r_p(T))\), taking \(m\) if there is no crossing.

In the independent version, a finite \(m\) with \(r_p(T)\le m\) for all row orders of \(B\) exists precisely when
\[
                      \int_{t>0}t^{-2p}\,d\mu_{|B|}(t)<\infty .        \tag{5}
\]
The boundedness equivalence is uniform over families at fixed \(k,b,p\).
For the scalar \(B=1-(1-x_0)U\) on \(\mathbb Z\wr\mathbb Z\), with the lamp at zero and the shift \(U\), both versions coincide.
One has \(\mathcal P_G(B)=0\), \(\rho(T)\le m\), but \(r_p(T)>m\) for every \(p>0\) and every \(m\ge K\).

## Argument

### Moment comparisons

For a sum of operators use the [tail comparison in C1311](Yin_C_A1311_v1.md#elementary-comparisons-and-minimality).
If \(a_j>0\) have sum one, the upper tail at \(t\) of \(\sum_j X_j\) is at most the sum of the upper tails at \(a_j t\) of the terms.
Indeed intersect their low right spectral subspaces.
Integration with weight \(p t^{p-1}\) gives
\[
           \left\|\sum_j X_j\right\|_p^p\le
                        \sum_j a_j^{-p}\|X_j\|_p^p.                    \tag{6}
\]
This holds for every \(p>0\) and for norm convergent sums by passing to the limit in the finite inequalities with weights of sum at most one.
Bounded factors on either side cost at most their operator norms in an estimate on \(\|\cdot\|_p\), by spectral dimension comparison or polar decomposition.
The rectangular version follows by padding.
No triangle inequality for \(p<1\) is needed.

For \(k\) bounded scalar factors in the group von Neumann algebra the product bound is
\[
                        \left\|\prod_i a_i\right\|_p
                                     \le\prod_i\|a_i\|_{kp}.
\]
For a direct derivation normalize each factor to have \(kp\)-moment one, with zero factors immediate.
By [C927 (3)](Yin_C_A0927_v1.md#what-a-single-power-sequence-can-force), the positive logarithm integral of \((\prod_i a_i)/t\) is at most the sum of those of \(a_i/t^{1/k}\).
Integrate with weight \(p^2 t^{p-1}\,dt\) over \(t>0\).
The left side becomes the \(p\)-moment by scalar integration, and each right side is \(1/k\) times the \(kp\)-moment.
This proves the bound, also with contractions inserted between factors, by first absorbing them into adjacent factors.

For \(|z|=r>m\) put \(w=z-m,\ x=r-m\), and use \(g_i\) also at complex arguments.
For \(C=C_{i-1}\), \(g_i(w)\) is the compression by the column \(\binom{1}{(x+C)^{-1/2}b_i}\) of the block diagonal with entries \(1,(x+C)(w+C)^{-1}\).
The second block is a contraction since \(0\le C\le m\) and \(|z-m+t|\ge x+t\) for \(0\le t\le m\).
The squared modulus of the column is \(g_i(x)\).
Polar decomposition and the product estimate for two factors therefore give
\[
                        \|g_i(w)\|_p\le\|g_i(x)\|_p.                  \tag{7}
\]
For \(a(w)=g_k(w)\cdots g_1(w)\) in the designated base group we get
\[
          \|a(w)\|_p\le
          \begin{cases}
              \Lambda_p(x)&\text{for independent copies},\\
              \Lambda_{kp}(x)&\text{for the original choice}.
          \end{cases}                                                \tag{8}
\]
In the first case this uses the exact moment product from the independent tensor factors, with equality at \(z=r\).
For both choices the determinant calculation gives
\(\ell(a(w))=\Phi(w)\) of C2922, by the same telescoping of logarithms in the original group.
The proof of C2922 (8) thus gives the same exterior Brown potential and hence the stated common radius comparison.

### Separating powers by shift degree

Write \(e\) for the final coordinate and \(f=(b_1^*,\ldots,b_k^*,1)\).
Let \(T_0'\) be \(T\) with last row set to zero.
Thus \(T=T_0'+e u f\).
Use \(R(z)=(z-T_0')^{-1}\) for \(|z|>m\).
The triangular equations with diagonal blocks \(z-m+C_{i-1}\) give
\[
                 fR(z)e=a(z-m)/z,\qquad e^*R(z)=e^*/z .
\]
Indeed the last variable for right side \(e\) is \(1/z\), then the successive \(y_i\) multiply on the left by the ordered factors as in C2922.

For an operator polynomial in \(u\) and base elements let \([\,\cdot\,]_q\) denote the part of degree \(q\) for the homomorphism to \(\mathbb Z\) recording the shift.
It retains the entire operator of that degree, including the shift.
The term \([T^n]_q\) vanishes outside \(0\le q\le n\).
At infinity the resolvent expansion and the expansion about \(R\) give
\[
 \begin{split}
 D_q(z)&=\sum_{n\ge q}[T^n]_q z^{-n-1},\\
 D_0(z)&=R(z),\\
 D_q(z)&=R(z)e\big(u a(z-m)/z\big)^{q-1}u fR(z)\qquad(q\ge1),\\
 e^*D_q(z)e&=z^{-q-1}\big(u a(z-m)\big)^q\qquad(q\ge0).
 \end{split}                                                         \tag{9}
\]
The right sides are norm holomorphic on \(|z|>m\), so the Laurent series for each separate degree converges there in operator norm.
For instance apply the scalar Cauchy formula to pairings with bounded linear functionals, giving the same coefficient estimates in norm by duality.
Convergence of the series over all \(q\) on this domain is not assumed.

The product \((u a)^q\) has \(p\)-moment \(\|a\|_p^{p q}\) since it uses \(q\) independent shift sites, as in the one-site argument of C2922.
In particular
\[
             \|e^*D_q(z)e\|_p=r^{-1}\big(\|a(z-m)\|_p/r\big)^q .        \tag{10}
\]
If \(\|a(z-m)\|_p\le r\) on the circle, the \(p\)-moments of all \(D_q(z)\) there are bounded by
\[
       (k^2+1)\max\left(1,\|R(z)\|,\|R(z)\|^2\|f\|\right)^p             \tag{11}
\]
using (9) and the bounded factor estimate.

We give useful norm estimates for these series.
There are computable \(A\ge1,\ h\ge1\) in \(k,b,m\) such that at \(|z|=m+x,\ x>0\),
\[
 \max(1,\|R(z)\|,\|R(z)\|^2\|f\|,\|a(z-m)\|)
       \le A(1+x^{-1})^h=:L(x),\qquad
                  \|D_q(z)\|\le L(x)^{q+1}.                           \tag{12}
\]
Indeed \(\|b_i\|\le b\) and every inverse of a diagonal block costs at most \(1/x\).
After separating the last scalar coordinate, use at most \(k\) terms of the strictly lower triangular expansion with off-diagonal blocks of norm at most \(b^2\).
The final input column has entries of norm at most \(b\), and \(|z|^{-1}\le1\).
Also \(\|a(z-m)\|\le(1+b^2/x)^k\).
These finite estimates give the asserted constants by multiplication and addition, and (9) yields the second bound.

### Extracting a growth rate without convexity of the moment

First suppose \(r>m\) and that \(\|a(z-m)\|_p\le r\) on \(|z|=r\).
We bound the powers by sampling the separate degrees of (9).
For \(n\ge1,\ 0\le q\le n\), and an integer \(N>n\), average
\[
            \zeta^{n+1}D_q(r\zeta)\qquad(\zeta^N=1).
\]
The result is \([T^n]_q r^{-n-1}\) plus terms with power \(n+jN,\ j\ge1\).
By the Cauchy estimate at \(m<r'<r\) and (12), the sum of those additional terms has operator norm at most
\[
        L(r'-m)^{q+1}\frac{(r'/r)^N}{1-(r'/r)^N}.                     \tag{13}
\]
Choose \(N=(n+2)^3\).
For \(r,r'\) fixed this error is at most one for all sufficiently large \(n\).
The same is true with the moving choice
\[
                  r=m+1/n,\qquad r'=m+1/(2n),                        \tag{14}
\]
with a computable starting point depending just on \(k,b,m\).
Indeed the logarithm of the first factor in (13) is bounded by \((n+1)(\log A+h\log(1+2n))\), while \(N\log(r'/r)\le -n^2/(2(m+1))\).
One can use \(\log(1+2n)\le 2\sqrt{1+2n}\) to take an explicit starting point.

For the average, using equal weights in (6) costs at most \(N\) times the bound (11).
Subtracting the error by (6) costs at most \(2^p\) times the sum of the two moment bounds.
Using (6) once more for the \(n+1\) degrees gives
\[
       r^{-(n+1)p}\|T^n\|_p^p\le
           2^p(k^2+1)(n+1)^{1+p}\big(1+N L(r-m)^p\big)                \tag{15}
\]
when (13) is at most one.
In particular \(r_p(T)\le r\) at fixed \(p,r\) under the stated circle bound.

Conversely, for fixed \(p>0\) suppose \(r>\max(m,r_p(T))\).
Choose \(r_p(T)<r_0<r\) with \(r_0>0\).
Then \(\|T^n\|_p^p\le C r_0^{np}\) at every \(n\ge0\).
Each degree of \(T^n\) can be extracted exactly by averaging the \(n+1\) twists by roots of unity of order \(n+1\), with the corresponding phases.
These are trace preserving by diagonal unitary conjugation on the shift grading.
By (6) the \(p\)-moment of each degree is at most \((n+1)\|T^n\|_p^p\).
On \(|z|=r\) apply (6) to the series (9), with weights proportional to \((n-q+1)^{-2}\) for \(n\ge q\).
This gives
\[
        \|D_q(z)\|_p^p\le C'\sum_{n\ge q}
                        (n-q+1)^{2p}(n+1)(r_0/r)^{np}.
\]
It tends to zero as \(q\to\infty\).
By (10), \(\|a(z-m)\|_p<r\).
All uses of averaging here work for \(p<1\) because the losses are polynomial in the number of terms before taking exponential rates.

For fixed \(p>0\) the functions \(\|g_i(x)\|_p\) are continuous and nonincreasing on \(x>0\), by spectral calculus, order and spectral dimension comparison.
They tend to one at infinity, so \(\Lambda_p(0+)\) exists with infinity allowed.
For independent copies (8) attains its maximum at \(z=r\).
If \(\Lambda_p(0+)\le m\), all \(r>m\) give the upper bound.
Otherwise the unique crossing has the upper bound by (15), and no smaller exponential rate is possible by applying the converse at radii strictly between the putative smaller rate and the crossing and greater than \(m\).
This proves (4).
For the original choice (8) and (15) give the asserted upper bound with \(\Lambda_{kp}\).

### Variable exponents and the polynomial test

At each fixed \(r>m\), all \(g_i(r-m)\) are positive and bounded above and below by positive constants.
Thus as \(p\downarrow0\),
\[
             \log\Lambda_{kp}(r-m)
                   \longrightarrow\sum_i\ell(g_i(r-m))=\Phi(r-m)
\]
by differentiation of the scalar moments at zero and [C2922 (7)](Yin_C_A2922_v1.md#telescoping-the-positive-increments).
For \(r>\max(m,\rho(T))\) this limit is strictly below \(\log r\).
Choose one fixed small \(p>0\) to obtain \(r_p(T)\le r\) by (15).
For \(0<q_n\le p\), comparison in the normalized trace gives
\[
      \|T^n\|_{q_n}^{1/n}
         \le(k^2+1)^{(1/q_n-1/p)/n}\|T^n\|_p^{1/n}.
\]
The factor tends to one when \(nq_n\to\infty\).
For the reverse bound the spectral laws of \(|T^n|^{1/n}\) converge weakly to the radial Brown law by [C1505](Yin_C_A1505_v1.md#statement), rescaled to mass \(k^2+1\).
For every \(0<r'<\rho(T)\) the trace above \(r'\) is bounded below by some \(c_0>0\) for all sufficiently large \(n\).
Consequently \(\|T^n\|_{q_n}^{1/n}\ge r' c_0^{1/(nq_n)}\), proving (3).
If \(\rho(T)>m\) use \(m<r'<\rho(T)\) and \(q_n=p_n\) to obtain the stated exponential lower bound on \(L_n(T)\).
In particular any polynomial bound forces \(E(B)\le m\).

To get the upper bound (1) use (14) with \(p=p_n\).
One has
\[
             1\le g_i(1/n)\le 1+n b^2,\qquad
             0\le k p_n\log g_i(1/n)\le k c_b .
\]
For \(0\le t\le k c_b\), \(e^t\le1+e^{k c_b}t\).
Averaging and using \(\log(1+x)\le x\) for \(x\ge0\) gives
\[
          \log\Lambda_{k p_n}(1/n)
               \le e^{k c_b}\sum_i\ell(g_i(1/n))
               = e^{k c_b}\Phi(1/n)\le e^{k c_b}\log E(B).
\]
The first implication's hypothesis in (2) therefore gives the circle bound by (8), using monotonicity in the moment order for probability trace.
In (15), \((n+1)^{p_n}\), \(L(1/n)^{p_n}\), \(r^{p_n}\) and \((r/m)^{n p_n}\) all have computable bounds in \(k,b,m\).
This yields (1) since \(N=(n+2)^3\).
Use the norm of the matrix bounded by expansion of its formula for the finitely many earlier powers.
The two implications and the quantitative transfer of [C2922](Yin_C_A2922_v1.md#quantifiers-and-limits) prove the individual and uniform assertions.

### The fixed exponent and a single torsion-free example

For \(x>0\) define the \(k\)-square
\[
             F(x)=I+B(x+H^2)^{-1}B^* .
\]
In each chosen row order,
\[
                 1\le g_i(x)\le F(x)_{ii} ,
\]
since \(C_{i-1}\ge H^2\) and inversion reverses positive order, with equality in the upper bound for the first index.
Indeed inversion of an order comparison between strictly positive operators follows by conjugating by an inverse square root and using the scalar inequality on the resulting contraction.
Every diagonal entry can be tested first by permuting the rows.
The full matrix satisfies \(F(x)\le k\,\operatorname{diag}(F(x)_{ii})\) by applying Cauchy–Schwarz to the sum of the \(k\) images of the coordinate vectors under \(F(x)^{1/2}\).
A compression has upper positive spectral tails bounded by those of the full matrix by intersecting the upper subspace with the lower subspace of the full operator.
Therefore
\[
       \max_i\|F(x)_{ii}\|_p^p\le \mathrm t F(x)^p
                  \le k^p\sum_i\|F(x)_{ii}\|_p^p .
\]
Thus boundedness of the product \(\Lambda_p(0+)\) for all row orders is equivalent, with bounds, to boundedness of \(\mathrm t F(x)^p\) as \(x\downarrow0\).
Indeed the factors are all at least one.
By polar decomposition, \(\mathrm t F(x)^p\) is the integral of
\((1+t^2/(x+t^4))^p\) against \(\mu_{|B|}\), including value one at zero.
Monotone convergence and comparison of \((1+t^{-2})^p\) with \(1+t^{-2p}\) prove the equivalence with (5), uniformly by the same inequalities.

Finally take the specified wreath product and scalar.
By [C1849 (1)](Yin_C_A1849_v1.md#statement) at drift zero the input is injective with logarithm zero, and
\[
                \tau\mathbf1_{[0,e^{-t}]}(|B|)
                         \sim \frac{\pi^2}{24 t^2}.
\]
Thus every negative moment in (5) is infinite.
Here \(b\ge3\), \(E(B)\le1+b^2\le K\), and both versions are the same.
This proves the last assertion.
The example rules out any fixed positive exponent as a necessary growth test, while the actual bound (1) on general torsion-free inputs is still required.

## Current assessment

[Selected decision](#decision-reviewed-shrinking-moments)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-01T14:49 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Polynomial growth test with a prescribed decreasing exponent, recovery of the exterior Brown radius, fixed exponent thresholds and the wreath example. |
| argument | [Argument](#argument) | Resolvent expansion, degree and coefficient extraction, comparisons for moments of any positive order, uniform implications and the negative moment test. |
| dependency | [C2922](Yin_C_A2922_v1.md#decision-reviewed-radius-thresholds) | Integral matrix, determinant product and radius crossing, including the wreath shift calculation and uniform quantifiers. |
| dependency | [C1311](Yin_C_A1311_v1.md#decision-reviewed-coset-minimality) | Upper singular tail comparison for sums and for bounded factors. |
| dependency | [C927](Yin_C_A0927_v1.md#decision-reviewed-power-locality) | Positive logarithm inequality for products, integrated here to get the moment comparison. |
| dependency | [C1505](Yin_C_A1505_v1.md#decision-reviewed-inverse-gram) | Weak convergence of the singular root law to the radial Brown measure. |
| dependency | [C1849](Yin_C_A1849_v1.md#decision-reviewed-uniform-lamp) | Torsion-free scalar, its logarithm, injectivity and small singular tail at zero drift. |

### Decision reviewed-shrinking-moments

| Field | Value |
| --- | --- |
| date | 2027-01-01T14:55 |
| status | proved |
| reason | I accept (1)–(5) after R2913. The finite sampling argument controls orders below one, the fixed-order equality uses independent copies, and the zero-logarithm example excludes every fixed positive order as a necessary test. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Polynomial growth test with a prescribed decreasing exponent, recovery of the exterior Brown radius, fixed exponent thresholds and the wreath example. |
| argument | [Argument](#argument) | Resolvent expansion, degree and coefficient extraction, comparisons for moments of any positive order, uniform implications and the negative moment test. |
| dependency | [C2922](Yin_C_A2922_v1.md#decision-reviewed-radius-thresholds) | Integral matrix, determinant product and radius crossing, including the wreath shift calculation and uniform quantifiers. |
| dependency | [C1311](Yin_C_A1311_v1.md#decision-reviewed-coset-minimality) | Upper singular tail comparison for sums and for bounded factors. |
| dependency | [C927](Yin_C_A0927_v1.md#decision-reviewed-power-locality) | Positive logarithm inequality for products, integrated here to get the moment comparison. |
| dependency | [C1505](Yin_C_A1505_v1.md#decision-reviewed-inverse-gram) | Weak convergence of the singular root law to the radial Brown measure. |
| dependency | [C1849](Yin_C_A1849_v1.md#decision-reviewed-uniform-lamp) | Torsion-free scalar, its logarithm, injectivity and small singular tail at zero drift. |
| review | [R2913](../audits/reviews/Yin_R_A2913_v1.md#finding) | Independent review of both constructions, the entire proof, the equivalences for every original quantifier, the example and the use of earlier results. |
