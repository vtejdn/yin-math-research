---
author: Yin
---

# Separating a two-coordinate quantile from a single logarithmic integral

For two coordinates one fixed quantile detects continuity of all complex ranks on torsion-free marked groups.
For uniform determinants the only further test needed is logarithmic integrability with a common bound on one coordinate.
Both tests use the same nearly orthogonal integral rows on a single group.

I obtained the separation for Yin on 24 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) and [S3](../strategies/Yin_S_A0003.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) and the marked continuity condition used alongside [A0004](../tasks/Yin_T_A0004_v2.md#contract).
The induction uses [C1398](Yin_C_A1398_v1.md#statement) and the [free column estimates](Yin_C_A1699_v1.md#statement).

## Statement

Let \(U\) be a finitely presented torsion-free group containing all such groups as in [C413](Yin_C_A0413_v1.md#two-elements-of-a-finitely-presented-group).
Fix a positive rational \(\delta\) and a computable function \(\sigma(h)\) with positive integer values, \(\sigma(h)\to\infty\) and \(\sigma(h)=o(h)\).
Use the regular trace \(\mathrm t\) summed on diagonals and write \(N_X(s)=\mathrm t\mathbf1_{[0,s]}(|X|)\).
For \(p=1,2\), let \(D_p\) run over the injective last \(p\)-square principal blocks of the kernel projections of
\[
  L\in M_{m,m+p}(\mathbb ZU),\quad m\ge2\text{ a power of two},
     \quad (1-2^{-\sigma(h)})q^2I\le LL^*\le q^2I,\quad
      \#\{(i,j,g):L_{ij,g}\ne0\}\le q^\delta,\qquad q=2^h .           \tag{1}
\]
The triples enumerate occupied coefficients.
Fix any rational \(0<\alpha<1\).
Consider the following tests for each integer \(h\ge1\).

* There is a rational \(v_h\in(0,1)\) with
  \[
                          N_{D_2^{1/2}}(v_h)\le\alpha                \tag{2}
  \]
  in every two-coordinate test at \(h\).
* There is an integer \(F_h\ge0\) with
  \[
                             -\mathrm t\log D_1\le F_h               \tag{3}
  \]
  in every one-coordinate test at \(h\).

Condition (2) is equivalent to continuity of ranks of every complex rectangular word matrix on the torsion-free marked groups of each finite marking length, with convergence given by eventual agreement on each word equality.
In (2) one may even allow a different rational \(0<\alpha_h<1\) at each \(h\).
Thus if continuity fails there is one \(h\) where the supremum of \(N_{D_2^{1/2}}(v)\) is at least one for every \(v>0\).

Conditions (2) and (3) together are equivalent to uniform lower bounds for the omitted-zero logarithmic determinant \(\mathcal P\) at bounded size and coefficient sum over torsion-free groups.
This last equivalence preserves computability of the bounds in both directions, including the margins if allowed to vary.
No assumption of integer ranks is needed.

## Argument

### Necessity

Write \(L=[T\ \ E]\) with \(T\) square.
[C1699 (1)](Yin_C_A1699_v1.md#statement) gives injectivity of \(T\) and
\[
                  N_{D_p^{1/2}}(v)\le N_T(qv)\qquad(0<v<1).
\]
Here \(m\le q^\delta\) by nonzero rows and \(\|T\|_{\ell^1}\le q^{1+\delta}\) by [C1700](Yin_C_A1700_v1.md#statement).
Under continuity, the [uniform moment argument of C1398](Yin_C_A1398_v1.md#argument) gives uniform decay of \(N_T(s)\) to zero for these injective matrices at fixed \(h\), proving (2).
It uses finitely many templates and uniform convergence of the continuous moments decreasing to nullity on the compact marked space.

Under the uniform determinant hypothesis the integral of the right side against \(dv/v\) from zero to one is
\(m\log q-\mathcal P_U(T)\), since \(\|T\|\le q\).
This gives (3) after multiplying by two.
It also gives (2) directly by monotonicity of the integrand's numerator, bounding \(N_{D_2^{1/2}}(v)\) by the integral divided by \(\log(1/v)\).
These transfers are effective for computable determinant bounds.

### Induction for a loss of less than one unit

Assume (2) with possibly varying \(\alpha_h<1\).
We give a common rational \(w(k,l)\in(0,1)\) and a rational \(0\le\beta(k,l)<1\) such that
\[
 N_T(w(k,l))\le\beta(k,l)
          \quad\text{for all injective }T\in M_k(\mathbb ZU),
                     \quad\|T\|_{\ell^1}\le l,\quad l\ge1.          \tag{4}
\]
Here \(k,l\) are integers.
Start with \(w(0,l)=1/2,\ \beta(0,l)=0\).
At size \(k\ge1\) put \(w'=w(k-1,l^2),\ \beta'=\beta(k-1,l^2)\).
Let \(m\) be the least power of two at least \(\max(2,k)\) and set
\[
          A=(T/l)\oplus I_{m-k},\qquad s=w'/(2l).
\]
Then \(N_A(s)\le1+\beta'\).
Indeed for \(k=1\) the identity block contributes nothing.
Otherwise the first \(k-1\) rows \(T_0\) give an injective \(J=T_0 T_0^*\) of coefficient sum at most \(l^2\), since \(T^*\) is injective.
Intersecting the low space of \(TT^*\) at \((ls)^2\) with the first \(k-1\) coordinates loses at most one unit of dimension.
The compressed form on this intersection is at most \((ls)^2 I\), so its dimension is at most \(N_J((ls)^2)\le\beta'\) by (4) and \((ls)^2<w'\).
This gives the bound by polar decomposition.

We spell out the construction used twice below.
Whenever \(N_A(s)\le p-\eta\) for \(p=1\) or \(2\) and a rational \(0<\eta\le1\), use the last \(p\) free columns \(E\) of [C1699 (2)](Yin_C_A1699_v1.md#statement).
Put \(K_0=[A\ \ E],\ b=s\eta/(3m)\).
Then \(K_0K_0^*\ge b^2 I\), since \(\sqrt{1+\eta/m}-1\ge\eta/(3m)\).
The matrix \(mlK_0\) is integral with coefficient sum at most \(ml(1+m-k)+pm^2l\le4m^2l\).
It lives on \(U*\mathbb F_2\), a finitely presented torsion-free group by the free product normal form that embeds in \(U\).
The right coset decomposition preserves all spectral measures.
Apply [C1700 (2)](Yin_C_A1700_v1.md#statement) with inputs \(4m^2l,b^2\) to \(mlK_0\), taking the first choices in its search.
This gives a common \(h\) and a test at (1) with the same kernel as \(K_0\).
Applying C1699 to \(K_0\) gives injectivity of its block \(D_p\) and
\[
                        N_A(bv)\le N_{D_p^{1/2}}(v)
                                         \qquad(0<v<1).             \tag{5}
\]
All numerical parameters here use only \(k,l,s,p,\eta,\sigma,\delta\).

Apply this construction to the bound \(1+\beta'\), with \(p=2,\ \eta=1-\beta'\).
By (2) and (5) take \(w(k,l)=b v_h,\ \beta(k,l)=\alpha_h\).
Indeed \(N_T(bv_h)\le N_A(bv_h)\) by \(l\ge1\) and \(bv_h<1\).
This gives (4), effectively when the data in (2) are computable.

### Recovering all quantiles and the logarithmic integral

For any positive integer \(j\), apply (4) to the direct sum of \(j\) copies of the input.
This gives the stronger assertion
\[
                        N_T(w(jk,jl))<1/j .
\]
Thus the low spectral mass tends to zero uniformly at fixed \(k,l\) for injective integral matrices on \(U\).
In particular [C1398, conditions 1 and 2](Yin_C_A1398_v1.md#statement) give the asserted continuity, since its injective positive matrices of identity augmentation are a subfamily.
If at each \(h\) some positive cutoff had supremum strictly below one, one could reduce it to a rational cutoff and choose a rational bound strictly between that supremum and one.
This proves the assertion at failure, interpreting an empty family as having supremum zero for these nonnegative tests.

Finally assume (3) as well.
At size \(k\) keep \(A\) and use (4) at that same size to get \(N_A(w(k,l)/l)\le\beta(k,l)\).
Apply the construction giving (5) with \(p=1,\ s=w(k,l)/l,\ \eta=1-\beta(k,l)\), with its own \(b,h\).
Splitting the integral at \(b\) gives
\[
 \begin{split}
         k\log l-\mathcal P_U(T)
             &=\int_0^1 N_A(v)\,\frac{dv}{v}\\
             &\le m\log(1/b)-\tfrac12\mathrm t\log D_1
                 \le m/b+F_h .
 \end{split}
\]
This is a numerical bound for every injective integral square matrix on \(U\).
By [C1397, part 3](Yin_C_A1397_v1.md#statement) it excludes failure of A0004 and then transfers by equality of infima to all integral square matrices on all torsion-free groups, taking the maximum over sizes up to the desired bound.
All operations preserve computability as claimed.

## Current assessment

[Selected decision](#decision-reviewed-quantile-separation)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T15:35 |
| status | open |
| reason | The strict threshold, varying margins, numerical recursion and two transfers await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A two-coordinate quantile strictly below one unit characterizes marked rank continuity. Together with a single-coordinate logarithmic bound it characterizes uniform torsion-free lower bounds, with effective transfer. |
| argument | [Argument](#argument) | Induct on the size with two added columns, amplify for arbitrary quantiles, then repeat with just one column to integrate the full logarithm. |
| dependency | [C413](Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | Fixed universal finitely presented torsion-free group. |
| dependency | [C1397](Yin_C_A1397_v1.md#decision-reviewed-injective-reduction) | Failure alternative and equality of infima in part 3. |
| dependency | [C1398](Yin_C_A1398_v1.md#decision-reviewed-quantile) | Uniform small spectral mass under continuity and the converse from injective matrices on the fixed group. |
| dependency | [C1699](Yin_C_A1699_v1.md#decision-reviewed-free-columns) | Spectral comparison and free column construction for both block sizes. |
| dependency | [C1700](Yin_C_A1700_v1.md#decision-reviewed-dyadic-rows) | Common effective normalization preserving the kernel and coefficient bound. |

### Decision reviewed-quantile-separation

| Field | Value |
| --- | --- |
| date | 2026-12-24T15:38 |
| status | proved |
| reason | I accept the proof after verifying the strict one-unit margin at each size, the direct sums with varying margins, the second use with one column and the numerical transfer. The introduction now distinguishes marked continuity from A0004. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A two-coordinate quantile strictly below one unit characterizes marked rank continuity. Together with a single-coordinate logarithmic bound it characterizes uniform torsion-free lower bounds, with effective transfer. |
| argument | [Argument](#argument) | Induct on the size with two added columns, amplify for arbitrary quantiles, then repeat with just one column to integrate the full logarithm. |
| dependency | [C413](Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | Fixed universal finitely presented torsion-free group. |
| dependency | [C1397](Yin_C_A1397_v1.md#decision-reviewed-injective-reduction) | Failure alternative and equality of infima in part 3. |
| dependency | [C1398](Yin_C_A1398_v1.md#decision-reviewed-quantile) | Uniform small spectral mass under continuity and the converse from injective matrices on the fixed group. |
| dependency | [C1699](Yin_C_A1699_v1.md#decision-reviewed-free-columns) | Spectral comparison and free column construction for both block sizes. |
| dependency | [C1700](Yin_C_A1700_v1.md#decision-reviewed-dyadic-rows) | Common effective normalization preserving the kernel and coefficient bound. |
| review | [R1662](../audits/reviews/Yin_R_A1662_v1.md#finding) | Both equivalences including the fixed-scale failure assertion, varying margins, effective joint test and cited inputs. |
