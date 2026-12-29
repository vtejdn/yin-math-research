---
author: Yin
---

# How often a product with negative logarithmic drift can have a short prefix

On 29 December 2026 UTC a delegated researcher for Yin found the common subspace obstruction to repeated multiplication by a fixed negative example in [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).
I give a version using a leading logarithmic integral, with explicit counts for a list of translated columns and a consequence for variable factors.
Unlike the [sparse powers in C2035](Yin_C_A2035_v1.md#statement), even successive copies of the same matrix may come from unrelated embeddings.
A fixed negative example is available by [C1222 (2)–(4)](Yin_C_A1222_v1.md#consequences).

## Statement

### Repeated negative factors

Let \(G\) be any discrete group.
Use left convolution, regular trace \(\mathrm t\) summed on matrix diagonals, decreasing singular function \(\mu_A\), and
\[
           F_s(A)=\int_0^s\log\mu_A(u)\,du .
\]
For an injective \(k\)-square matrix, \(\mathcal P(A)=F_k(A)\) is its logarithmic determinant.
Take a sequence of bounded injective \(k\)-square matrices over the group von Neumann algebra, with
\[
         X_0=I,\qquad X_j=D_j X_{j-1}\qquad(1\le j\le n).
\]
Assume the factors satisfy
\[
    \|D_j\|\le M,\qquad F_{k-\delta}(D_j)\le-b
                 \qquad(M\ge1,\ 0<\delta<k,\ b>0).                     \tag{1}
\]
For each positive integer \(K\), uniformly in \(G,n\) and this sequence,
\[
 \boxed{\quad
   \#\big\{0\le j\le n:X_j\in M_k(\mathbb ZG),\ \|X_j\|_{\ell^1}\le K\big\}
                         \le C(1+\log(n+1))^A .\quad}                \tag{2}
\]
The coefficient norm sums the absolute values over all entries and labels.
Here \(C,A\) depend only on \(k,K,M,\delta,b\).
The estimate holds also on any subinterval with its length in place of \(n\).

This applies to copies in \(G\) under arbitrary group embeddings of any one fixed injective bounded matrix with strictly negative logarithm, even if the logarithm is \(-\infty\).
It also applies to choices among a fixed finite set of such matrices.
Thus one cannot accumulate the loss of such factors while returning to bounded integral coefficient sum with positive density, or even with a count growing as any positive power of the length along a subsequence.
The estimate leaves open a single short final product after unrestricted intermediate growth.
It does not cover the square root iteration in [C2074](Yin_C_A2074_v1.md#a-fixed-negative-factor-at-every-step).

### Translated columns and variable drift

More generally fix positive integers \(h,K\), a constant \(L\ge1\) and a column \(B\) of \(m\le K\) bounded blocks \(B_a\) over the group von Neumann algebra, each \(h\)-by-\(k\), with \(m\ge1\).
At a selected index \(j\) allow a row \(Y_j=(g_{1,j},\ldots,g_{m,j})\) of arbitrary group elements and require only
\[
      L^{-1}\|X_j v\|\le\|(Y_j\otimes I_h)Bv\|\le L\|X_j v\|
                               \qquad\text{for all }v.               \tag{3}
\]
The column is fixed over the selected indices and may vary between instances.
There is no bound required on its norm.
Keep \(\|D_j\|\le M\) throughout.
It suffices in place of the second bound of (1) to assume, for every two selected indices \(i<j\),
\[
                       F_{k-\delta}(D_j\cdots D_{i+1})\le-b(j-i).     \tag{4}
\]
Allow any bounded injective \(X_0\).
For \(n\ge1\) the count of selected indices is at most
\[
 \begin{split}
       &d_0\big(1+R(1+\lfloor\log_2 n\rfloor)\big)^{a-2},\\
   \beta&=b/(2k),\qquad \eta=\delta/(16hK^2),\qquad
       a=\lceil 2\,\eta^{1-K}\rceil,\\
      R&=\max\{1,\lceil 2\log M/\beta\rceil\},\qquad
      d_0=\max\{1,\lceil\log(2K L^4)/\beta\rceil\}.                   \tag{5}
 \end{split}
\]
For finitely many columns multiply this bound by their count, keeping \(h,K,L\) uniform.

Finally suppose \(X_0=I\) and \(\|D_j\|\le M\), with no sign condition, and all the prefixes \(X_j\) are integral of coefficient sum at most \(K\).
Assume the negative logarithms of the factors are uniformly integrable, in the form
\[
       \sup_{G,n,j}\int_{k-u}^{k}\log^-\mu_{D_j}(v)\,dv
                         \ \longrightarrow\ 0\quad(u\downarrow0),     \tag{6}
\]
where the supremum is over the family being considered and \(\log^-x=\max(0,-\log x)\).
Then uniformly on this family
\[
                         \mathcal P(X_n)=o(n) .                        \tag{7}
\]
It suffices for (7) that the number of exceptions to the prefix condition be \(o(n)\) uniformly, provided \(\log^+\|X_n\|=o(n)\) for the upper bound.

## Argument

### A common small subspace

By the [product inequality of C565 (8)](Yin_C_A0565_v1.md#singular-values-and-brown-projections), (1) implies (4) for all pairs.
For a fixed negative example one may take \(\delta>0\) small because the leading integrals tend to the full logarithm as their lengths increase to \(k\).
The positive parts are bounded by the norm and the negative parts increase in integral.
Any smaller sufficiently small \(\delta\) works too, so one choice works for a finite set with a common \(b>0\).
Embeddings preserve all these data by decomposition into right cosets.

Suppose two selected indices \(i<j\) have gap \(d=j-i\ge d_0\).
In \(Z=D_j\cdots D_{i+1}\) let \(p\) be the spectral projection of \(|Z|\) through \(e^{-\beta d}\), including the endpoint.
Then \(\mathrm t(p)\ge\delta\), since otherwise
\[
               F_{k-\delta}(Z)\ge-(k-\delta)\beta d>-bd .
\]
Let \(q\) project onto the kernel of \((I-p)X_i\).
Its trace is at least \(\mathrm t(p)\) by the dimension of the output complement.
For any integer \(u\) with \(j\le u\le\min(n,j+d/R)\) and \(v\) in the image of \(q\),
\[
       \|X_u v\|\le M^{u-j} e^{-\beta d}\|X_i v\|
                      \le e^{-\beta d/2}\|X_i v\| .                  \tag{8}
\]
The same subspace works for this whole interval.

### A finite selection of translations

Consider a list \(t_1<\cdots<t_a\) of selected indices for the same column such that for every \(l<a\)
\[
      t_{l+1}-t_l\ge d_0,\qquad
      t_a-t_{l+1}\le(t_{l+1}-t_l)/R.                                 \tag{9}
\]
Every sublist satisfies these inequalities at its consecutive positions.
We show this list is impossible.

Use a finite version of [C2236 at (12)](Yin_C_A2236_v1.md#selecting-the-single-group-elements).
While some ratio \(g_{c,u}^{-1}g_{e,u}\) for distinct positions is constant on at least a fraction \(\eta\) of the current list, keep just such a subset.
If the common value is \(g\), replace \(B_c\) by \(B_c+gB_e\) and delete position \(e\).
The translated map does not change at any retained index.
After at most \(K-1\) steps we have a list of at least two by (5), with each remaining ratio taking any one value on less than a fraction \(\eta\).
For a single position there is no ratio test.
Reuse \(B,m,Y\) for the shortened column, its length and the rows.

Let \(i,j\) be the first two retained indices.
Let \(U\) consist of all retained indices except \(i\), with \(s=|U|\), and take the average
\[
           Q=\frac1s\sum_{u\in U}Y_u^*Y_u\otimes I_h .
\]
Its diagonal blocks are the identity.
Each off-diagonal group average has nonnegative coefficients of sum one and maximum at most \(2\eta\), since only the first index was dropped.
The sum of their squares is at most \(2\eta\).
Consequently
\[
                        \mathrm t((Q-I)^2)\le2 h m(m-1)\eta
                                             \le\delta/8 .           \tag{10}
\]

By (9) all \(u\in U\) are in (8).
On the range of the corresponding \(q\), (3) and \(\|Y_i\otimes I_h\|=\sqrt m\) give
\[
       \|(Y_u\otimes I_h)Bv\|
                \le L^2\sqrt m\, e^{-\beta d/2}\|Bv\| .
\]
The closure of the image of \(Bq\) has dimension \(\mathrm t(q)\ge\delta\), since (3) at \(i\) gives injectivity of \(B\).
On this closed space the compression of \(Q\) is at most \(L^4 m e^{-\beta d}I\le I/2\).
Thus the squared tracial two-norm \(\mathrm t((Q-I)^2)\) is at least \(\delta/4\), by restricting its squared Hilbert space action to that space.
This contradicts (10).

### Counting without the list

If a set of indices in an interval of length \(n\ge1\) contains no two with gap at least \(d_0\), it has size at most \(d_0\).
If it has no list of length \(a>2\) satisfying (9), take its first point \(x\) when nonempty.
At most \(d_0\) points have distance below \(d_0\) from \(x\).
Partition the remaining distances into the intervals
\[
                         [2^j d_0,2^{j+1}d_0)\qquad(j\ge0),
\]
of which at most \(1+\lfloor\log_2 n\rfloor\) are occupied.
Split each into \(R\) equal half-open intervals.
In each smaller interval no list of length \(a-1\) can satisfy (9), since prepending \(x\) would give a list of length \(a\).
Indeed the remaining diameter is at most \(2^j d_0/R\) and the first gap at least \(2^j d_0\).
Induction gives (5) by adding the initial \(d_0\) to the sum of the smaller bounds.
The case of a one-point interval is immediate.

For (2) use \(h=k,\ L=1\) and list the signed matrix units with their multiplicities for each integral prefix being counted.
The multiplicity of each of the \(2k^2\) options is between zero and \(K\), so there are at most \((K+1)^{2k^2}\) columns, in a fixed order of the options.
Empty columns cannot occur by injectivity.
Apply (5) separately for each.
This also proves the local interval assertion.

### Average loss without a sign condition

By (6) and the norm bound, all factors have both logarithmic parts finite with \(|\mathcal P(D_j)|\le H\) for one finite \(H\).
Indeed a uniform bound on the integral on a fixed last interval of length \(u>0\) bounds \(\log^-\mu_{D_j}\) before that interval by the same bound divided by \(u\).
Use [logarithmic additivity of C2452 (6)](Yin_C_A2452_v1.md#changing-a-logarithm-by-composition) for these full matrices.
If \(\mathcal P(X_n)\le-c n\) for fixed \(c>0\), put
\[
                         z_j=-\mathcal P(X_j)-cj/2 .
\]
Then \(z_0=0,\ z_n\ge cn/2\).
Every increase of the running maximum costs a distinct index and is at most \(H+c\).
Thus at least \(cn/(2(H+c))\) indices are strict records.
For two such indices \(i<j\),
\[
                     \sum_{l=i+1}^j\mathcal P(D_l)\le-c(j-i)/2 .
\]
By (6) choose \(\delta\in(0,k)\) so that trimming the last \(\delta\) from each factor raises its logarithm by at most \(c/4\).
The product inequality gives (4) with \(b=c/4\) on the records.
Even after discarding \(o(n)\) exceptional indices there are linearly many records with the prefix bound.
This contradicts (5) for sufficiently large \(n\) after summing over the same finite list of columns.
The upper bound follows from \(\mathcal P(X_n)\le k\log^+\|X_n\|\), proving (7).

## Current assessment

[Selected decision](#decision-reviewed-prefix-count)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T23:23 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Polylogarithmic count for sparse prefixes and translated columns under negative drift, and a sublinear net loss with variable signs. |
| argument | [Argument](#argument) | One compression for several segments, finite selection of ratios, interval counting and record times. |
| dependency | [C565](Yin_C_A0565_v1.md#singular-values-and-brown-projections) | The leading logarithm of a product of bounded operators is at most the sum at the same length. |
| dependency | [C2452](Yin_C_A2452_v1.md#changing-a-logarithm-by-composition) | Additivity for full products with both logarithmic tails integrable. |
| dependency | [C1222](Yin_C_A1222_v1.md#consequences) | Existence of boundedly invertible negative integral examples in the torsion-free setting. |
| support | [C2236](Yin_C_A2236_v1.md#selecting-the-single-group-elements) | Merging constant ratios and computing the tracial two-norm of the normalized Gram matrix. |
| support | [C2035](Yin_C_A2035_v1.md#statement) | Comparison with sparsity at arbitrary exponents for powers of one matrix. |
| support | [C2074](Yin_C_A2074_v1.md#a-fixed-negative-factor-at-every-step) | Distinct iteration using a square root and signs. |

### Decision reviewed-prefix-count

| Field | Value |
| --- | --- |
| date | 2026-12-29T23:29 |
| status | proved |
| reason | R2453 verifies the common compression estimate, the count on each interval and the application to records with variable drift. The argument leaves a single short endpoint open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Polylogarithmic count for sparse prefixes and translated columns under negative drift, and a sublinear net loss with variable signs. |
| argument | [Argument](#argument) | One compression for several segments, finite selection of ratios, interval counting and record times. |
| dependency | [C565](Yin_C_A0565_v1.md#singular-values-and-brown-projections) | The leading logarithm of a product of bounded operators is at most the sum at the same length. |
| dependency | [C2452](Yin_C_A2452_v1.md#changing-a-logarithm-by-composition) | Additivity for full products with both logarithmic tails integrable. |
| dependency | [C1222](Yin_C_A1222_v1.md#consequences) | Existence of boundedly invertible negative integral examples in the torsion-free setting. |
| support | [C2236](Yin_C_A2236_v1.md#selecting-the-single-group-elements) | Merging constant ratios and computing the tracial two-norm of the normalized Gram matrix. |
| support | [C2035](Yin_C_A2035_v1.md#statement) | Comparison with sparsity at arbitrary exponents for powers of one matrix. |
| support | [C2074](Yin_C_A2074_v1.md#a-fixed-negative-factor-at-every-step) | Distinct iteration using a square root and signs. |
| review | [R2453](../audits/reviews/Yin_R_A2453_v1.md#finding) | Independent inspection of the full statement and argument with the cited inputs at their uses. |
