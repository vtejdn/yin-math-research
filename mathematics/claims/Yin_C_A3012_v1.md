---
author: Yin
---

# A coefficient criterion for logarithmic integrability on the independent powers

For Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions), agent-S proposed on 2 January 2027 UTC a weighted series of ordinary coefficient norms of the powers in [C2935](Yin_C_A2935_v1.md#a-single-positive-coefficient) after a partial augmentation.
The proposal used a shear with one central marker per original row and a comparison between its two sets of rows.
I use a separate central variable on every row and insert a factor with logarithm zero that vanishes in every finite-dimensional group representation.
This makes the augmentation estimates numerical and independent of the original matrix.

## Statement

### Preparing the integral matrix

Let \(G\) be any discrete group, \(k,b\ge1\) integers and \(B\in M_k(\mathbb Z G)\) with \(\|B\|_{\ell^1}\le b\).
Allow \(B=0\).
Use the fixed finitely presented torsion-free group \(V\) and its first generator \(v\) in [C2964](Yin_C_A2964_v1.md#a-single-presentation).
Write
\[
  \begin{split}
     h&=2k,\qquad J=G\times V\times\mathbb Z^h,\\
     p(z)&=1-z-z^2,\qquad
       L=\operatorname{diag}(p(z_i))_{1\le i\le k},\quad
       R=\operatorname{diag}(p(z_i))_{k<i\le h},\\
     X&=\begin{pmatrix} B(1-v)&L\\0&R\end{pmatrix},
                  \qquad D=XX^*,\qquad H=X^*X,\qquad b'=2b+6k .
  \end{split}
\]
Here \(z_1,\ldots,z_h\) are the standard central generators of the last factor.
Then \(X\in M_h(\mathbb Z J)\) has coefficient sum \(\|X\|_{\ell^1}\le b'\) and
\[
       \mathcal P_G(B)-h\log 7
             \le\mathcal P_J(X)\le \mathcal P_G(B)+h\log 7,            \tag{1}
\]
including simultaneous divergence.
The nullities in summed trace agree.
Every finite-dimensional group representation of \(J\) over any field takes \(X\) to the same matrix as for \(B=0\), for the same representation.

### Coefficients and their norms

Take an integer \(m\ge (b')^4+(b')^2\).
For \(1\le i\le h\), put row \(i\) of \(X\) first, with the remaining rows in a fixed order.
Use the independent copies of [C2923](Yin_C_A2923_v1.md#two-choices-of-sites) for this row order and denote by \(W^{(i)}_{n,q}\) the coefficient of [C2935 (1)](Yin_C_A2935_v1.md#a-single-positive-coefficient), \(n\ge q\ge1\).
Thus the matrix of size \(h^2+2\) is raised to the power \(n+1\), one takes the entry from its extra input to its previous last coordinate at shift degree \(q\), and removes the shift on the left.
Each of the \(q\) sites has group \(J^h\).
Let \(\pi:J^h\to J\) retain only the first copy and use the same notation for its integral group-ring map.
Define
\[
 \begin{split}
    V^{(i)}_{n,q}&=\pi^{\otimes q} W^{(i)}_{n,q},\qquad
    F_{i,q}=\left\|m^{q-q^2} V^{(i)}_{q^2,q}\right\|_2,\\
    \mathcal S(B)&=\sum_{r=1}^\infty \frac{r}{2^r}
                              \sum_{i=1}^{h} F_{i,2^r}^{\,2/2^r} .
 \end{split}
\]
The norm in \(F\) is the Euclidean norm of all group coefficients after collection, with no division by the support size.

Use the regular trace \(\mathrm t\) summed on matrix diagonals.
For integers \(q\ge2\) put \(Z_q=D(mI/q+D^2)^{-1}\).
With positive computable comparison constants depending only on \(k,b,m\),
\[
 \begin{split}
       \sum_{i=1}^{h} F_{i,q}^{\,2/q}
          &\asymp h+\mathrm t Z_q^2,\\
       \mathcal S(B)&\asymp
          h+\int_{(0,\infty)}(1+\log(m/x^2))\,d\mu_D(x),              \tag{2}
 \end{split}
\]
where \(\mu_D\) has mass \(h\) and the displayed integral omits the atom at zero.

Consequently
\[
           \mathcal P_G(B)>-\infty
                \quad\Longleftrightarrow\quad \mathcal S(B)<\infty .    \tag{3}
\]
At fixed \(k,b,m\), a common upper bound on the **whole sum** is equivalent to the corresponding common lower bound on \(\mathcal P_G(B)\), with explicit bounds transferable both ways.
No common rate of convergence of the tails is required.
The same assertions apply on one fixed input group and on the evaluations of a fixed template.
Torsion-free inputs use only torsion-free groups in these constructions.

## Argument

### The extra factors

The infinite-order \(v\) has Haar spectral law and commutes with the entries of \(B\), with product trace by the choice of group.
Thus \(B(1-v)\) has the same nullity and omitted-zero logarithm as \(B\).
Use the product of the singular law of \(B\) with the law of \(|1-v|\).
The latter has no atom at zero and integrable log of mean zero by the [circle calculation of C2426](Yin_C_A2426_v1.md#logarithms-on-the-translates).
This is valid at infinite loss since the added log is absolutely integrable.

On the unit circle,
\[
                 |1-z-z^2|=|z^{-1}-1-z|\in[1,\sqrt5] .
\]
Thus the multiplier on the left in
\[
           X=\begin{pmatrix}I&L\\0&R\end{pmatrix}
                         \operatorname{diag}(B(1-v),I_k)
\]
and its inverse have norm at most seven.
Indeed the off-diagonal entry of the inverse is \(-LR^{-1}\), of norm at most three.
The Gram matrices before and after the change have the same kernel and compare in order by factors \(7^{\pm 2}\).
Integrating the log on the complementary support gives (1), as in the [shear comparison of C2951](Yin_C_A2951_v1.md#preserving-the-size-dependence-by-a-shear), with the adjoint taken to put the multiplier on the left.
The coefficient budget follows by counting the two copies of \(B\) and the \(2k\) trinomials.
By C2964 (2) the two generators of \(V\) act trivially in every finite-dimensional linear representation over a field, since the rank errors of the relators vanish.
Hence the first column block of \(X\) maps to zero there.

### Positive coefficients after forgetting some factors

Let the ordered row indices for \(i\) be \(i_1=i,i_2,\ldots,i_h\).
Use the columns \(\beta_j=X^*e_{i_j}\) and write
\[
    C_0=H^2,\qquad C_j=H^2+\sum_{a=1}^j\beta_a\beta_a^*,\qquad C_h=H^2+H\le m I.
\]
At one site let \(a_{i,\ell}\), \(\ell\ge0\), be the coefficient of \(t^\ell\) in
\[
    \prod_{j=1}^h\left(1+\sum_{l\ge1}
                 \beta_j^*(mI-C_{j-1})^{l-1}\beta_j\,t^l\right).      \tag{4}
\]
The entire \(j\)-th parenthesis uses copy \(j\) of \(J\), including the contributions of previous rows in \(C_{j-1}\).
Write \(c_{i,\ell}=\pi(a_{i,\ell})\), so \(a_{i,0}=c_{i,0}=1\).
By the [power expansion of C2932](Yin_C_A2932_v1.md#positive-coefficients-at-a-fixed-shift-degree) and [C2935 (5)](Yin_C_A2935_v1.md#independent-sites-and-a-change-of-weights), with \(N=n-q\),
\[
 \begin{split}
       W^{(i)}_{n,q}
          &=\sum_{\ell_j\ge0,\ \sum_j\ell_j\le N}
                 m^{N-\sum_j\ell_j}\bigotimes_{j=1}^q a_{i,\ell_j},\\
       V^{(i)}_{n,q}
          &=\sum_{\ell_j\ge0,\ \sum_j\ell_j\le N}
                 m^{N-\sum_j\ell_j}\bigotimes_{j=1}^q c_{i,\ell_j}.
 \end{split}                                                         \tag{5}
\]
In fact (4) removes the leading delay \(t\) in the single-site series there, so \(q\) compulsory steps have already been counted.
The shift sites are independent on taking the product trace.

The first factor has coefficient at \(t^l,\ l\ge1\),
\[
                     [D(mI-D^2)^{l-1}]_{ii} ,
\]
using \(X H=D X\).
This is positive.
All other factors after \(\pi\) use the ordinary augmented matrix
\[
                          X_{\rm aug}=\begin{pmatrix}0&-I\\0&-I\end{pmatrix}.
\]
It has Gram \(\operatorname{diag}(0,2I_k)\), and every augmented column \(\beta_j\) is a negative coordinate vector on its last \(k\) coordinates.
On that part each augmented \(C_{j-1}\) is diagonal with entries between four and six.
Thus each such factor has nonnegative integer coefficients and its sum at \(t=1/m\) is at most \(1+1/4\) by a geometric series.
This proves positivity of the \(c_{i,\ell}\) in the regular algebra by the explicit expansion.
There is no use of continuity or preservation of positivity by augmentation on a completed algebra.

### Comparing the norms at length \(q^2\)

For \(q\ge2,\ N=q^2-q\), denote the normalized coefficient in \(F_{i,q}\) by \(Y_{i,q}\).
Use just the first factor of (4), keeping the constant terms of the other factors and allowing lengths at most \(q-1\) at each site.
Then (5) gives
\[
           Y_{i,q}\ \ge\
                 \left(1+[f_q(D)]_{ii}\right)^{\otimes q},\qquad
           f_q(x)=\frac{1-(1-x^2/m)^{q-1}}x,\qquad f_q(0)=0 .
\]
Indeed the total length used is at most \(N\).
For \(y=x^2/m\in[0,1]\) the inequality
\[
                1-(1-y)^{q-1}\ge
                \frac{(q-1)y}{1+(q-1)y}\ge\frac{q y}{2(1+q y)}
\]
follows by the binomial theorem applied to \(1/(1-y)\), with the endpoint immediate.
Thus \(f_q(D)\ge Z_q/2\).

For an upper bound multiply each positive term of (5) after normalization by \(\exp((N-\sum\ell_j)/q)\ge1\), then drop the total length restriction.
This evaluates the individual series at \(t=e^{-1/q}/m\), with total scalar prefactor \(e^{N/q}\).
In the first factor we get the diagonal entry of
\[
     I+D\big(m(e^{1/q}-1)I+D^2\big)^{-1}\ \le\ I+Z_q .
\]
The remaining scalar series at this smaller argument are each bounded by \(5/4\).
All series converge in norm since \(\|mI-C_{j-1}\|\le m\), also for the augmented numerical choices.
We obtain
\[
    \left(1+\tfrac12(Z_q)_{ii}\right)^{\otimes q}
       \le Y_{i,q}\le
            e^{q-1}(5/4)^{(h-1)q}\left(1+(Z_q)_{ii}\right)^{\otimes q}.
\]
Order of positive elements orders their trace square norms, since the trace of the difference of the squares is the trace of the product of the difference and the sum.
The trace square norm of a group-ring scalar is its Euclidean coefficient norm.
Take squared norms and \(q\)-th roots using product traces.
For \(Z=Z_q\) this gives
\[
  1+\tfrac14\tau_J(Z_{ii}^2)
      \le F_{i,q}^{\,2/q}
      \le 2 e^2 (5/4)^{2(h-1)}\left(1+\tau_J(Z_{ii}^2)\right).
\]
The diagonal sum of squares is at most \(\mathrm t Z^2\), and
\[
               \mathrm t Z^2\le h\sum_i\tau_J(Z_{ii}^2).
\]
Indeed write \(Z_{ij}=u_i^* u_j\) with \(u_i\) the columns of \(Z^{1/2}\).
Cyclicity and Cauchy–Schwarz against \(u_i u_i^*,u_j u_j^*\) bound \(\tau_J(Z_{ij} Z_{ji})\) by the geometric mean of \(\tau_J(Z_{ii}^2)\) and \(\tau_J(Z_{jj}^2)\).
Summing proves the comparison and the first line of (2).

### Summing the scales

At \(x>0\) in the spectrum of \(D\) put \(a=x^2/m\in(0,1]\).
The weighted square of the multiplier at \(q=2^r\) is
\[
     \frac{r}{2^r}\left(\frac{x}{m/2^r+x^2}\right)^2
                  =\frac{r}{m}\frac{2^r a}{(1+2^r a)^2}.
\]
Let \(j\ge1\) be the least index with \(2^j a\ge1\).
Then \(1\le 2^j a\le2\), and that term alone is at least \(2j/(9m)\).
At \(r\le j\) bound the fraction on the right by \(2^{1+r-j}\), and at \(r>j\) by \(2^{j-r}\).
The sum is at most \((5j+2)/m\).
Since \(j\) is comparable to \(1+\log(m/x^2)\) with absolute computable factors, this proves the second line of (2) by nonnegative integration and \(\sum_{r\ge1}r2^{-r}=2\).
At \(x=0\) every summand vanishes.

In the notation of (2) the integral is exactly
\[
        (h-\dim_{\mathrm t}\ker X)(1+\log m)-4\mathcal P_J(X)
\]
because the nonzero spectrum of \(D\) is the square of the positive singular list with its trace multiplicity.
This is valid at infinite loss.
The first term belongs to \([0,h(1+\log m)]\).
Together with (1) and the explicit comparisons above this proves (3) and both uniform transfers.
The new groups at fixed \(G,k\) are fixed, including the wreath product on \(J^h\).
For a formal template the original formal coefficient sum supplies \(b\).
Products preserve torsion-freeness here, and a torsion element in the wreath product would have to be in its base and be torsion at each site.
This calculation supplies a criterion and no general bound on the series.

## Current assessment

[Selected decision](#decision-reviewed-coefficient-series)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-02T03:18 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A determinant criterion by one series of ordinary coefficient norms of partially augmented integer powers. Explicit transfers with kernels and varying or fixed original groups. The prepared input is indistinguishable from the zero-input preparation in all finite-dimensional group representations. |
| argument | [Argument](#argument) | Insert an independent factor of log integral zero, use the positive single-site polynomials, compare the length truncation above and below by tensor powers of resolvent expressions and sum the dyadic scales. |
| dependency | [C2935](Yin_C_A2935_v1.md#decision-reviewed-single-median) | Choice of coefficient in the integer power and formula (5). |
| dependency | [C2932](Yin_C_A2932_v1.md#decision-reviewed-exponential-copies) | Positive single-site polynomials and the independent factors at fixed shift degree. |
| dependency | [C2923](Yin_C_A2923_v1.md#decision-reviewed-shrinking-moments) | The independent matrix using each full preceding row update. |
| dependency | [C2964](Yin_C_A2964_v1.md#decision-reviewed-universal-matrix-tests) | The infinite-order element in a finitely presented torsion-free group with only trivial finite-dimensional linear representations. |
| dependency | [C2426](Yin_C_A2426_v1.md#decision-reviewed-torus-laws) | Circle logarithm for the independent factor. |
| support | [C2951](Yin_C_A2951_v1.md#decision-reviewed-relative-index) | Comparison on the complementary kernel support for a bounded change of variables. |

### Decision reviewed-coefficient-series

| Field | Value |
| --- | --- |
| date | 2027-01-02T03:23 |
| status | proved |
| reason | The independent-site expansion after the specified partial augmentation has positive coefficients in operator order. The upper and lower tensor bounds reduce the sum to a dyadic integral vanishing at the kernel. The whole sum gives both uniform transfers. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A determinant criterion by one series of ordinary coefficient norms of partially augmented integer powers. Explicit transfers with kernels and varying or fixed original groups. The prepared input is indistinguishable from the zero-input preparation in all finite-dimensional group representations. |
| argument | [Argument](#argument) | Insert an independent factor of log integral zero, use the positive single-site polynomials, compare the length truncation above and below by tensor powers of resolvent expressions and sum the dyadic scales. |
| dependency | [C2935](Yin_C_A2935_v1.md#decision-reviewed-single-median) | Choice of coefficient in the integer power and formula (5). |
| dependency | [C2932](Yin_C_A2932_v1.md#decision-reviewed-exponential-copies) | Positive single-site polynomials and the independent factors at fixed shift degree. |
| dependency | [C2923](Yin_C_A2923_v1.md#decision-reviewed-shrinking-moments) | The independent matrix using each full preceding row update. |
| dependency | [C2964](Yin_C_A2964_v1.md#decision-reviewed-universal-matrix-tests) | The infinite-order element in a finitely presented torsion-free group with only trivial finite-dimensional linear representations. |
| dependency | [C2426](Yin_C_A2426_v1.md#decision-reviewed-torus-laws) | Circle logarithm for the independent factor. |
| support | [C2951](Yin_C_A2951_v1.md#decision-reviewed-relative-index) | Comparison on the complementary kernel support for a bounded change of variables. |
| review | [R3006](../audits/reviews/Yin_R_A3006_v1.md#finding) | Independent review of the entire criterion and constants, including the zero input, finite-dimensional representations, the power indexing, the two matrix norms and uniformity. |

Use the positive budget \(b=1\) if the formal template has no nonzero coefficient, as specified in [R3006](../audits/reviews/Yin_R_A3006_v1.md#the-two-comparisons).
That review also records explicit choices for both comparison constants in (2).
