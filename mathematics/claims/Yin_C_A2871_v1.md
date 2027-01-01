---
author: Yin
---

# Equal heights and arbitrarily close local prices with unbounded loss of volume

On 1 January 2027 UTC for Yin on [S49](../strategies/Yin_S_A0049.md#route) I tested how much the arithmetic tensor comparisons could see on the finite arrays of [C2870 v2](Yin_C_A2870_v2.md#removing-all-the-elementary-divisors).
The input to the two arrays is the very same orthogonal matrix over the group ring.
Even a comparison of the two convolution maps on all vectors in any fixed range of exponents strictly below two leaves room for the following loss.

## Statement

Fix \(1<p_0<2\).
There are a fixed finitely presented torsion-free group \(J\), a finite set of group labels, a constant \(K\) and a sequence of pairs \(H,F\) of integral convolution matrices on \(J\) with the following properties.
The input size \(k\) tends to infinity.
The outputs may have different sizes.

1. \(H\) is square, positive and boundedly invertible on the regular Hilbert space.
   Both matrices use only the fixed labels and have absolute row and column sums at most \(K\), counting all group coefficients.
   Each matrix has an integral left inverse on every finite restriction to individual column sites, using the rows it touches.
   For every finitely supported complex column \(x\) on the input sites,
   \[
        \|Hx\|_p\ge\|Fx\|_p\ge\|x\|_p\quad (1\le p\le p_0),
        \qquad
        C_b(Hx)\ge C_b(Fx)\ge C_b(x)\quad (b>0),                     \tag{1}
   \]
   where \(C_b(y)=\sum_i\min(|y_i|,b)\) over individual sites.
   With summed regular traces,
   \(\mathrm t(H^*H)=\mathrm t(F^*F)\).

2. For some \(d\), take a single word \(Q\) of [C2870 v2 (1)](Yin_C_A2870_v2.md#collecting-coefficients-and-splitting-the-spectral-law) on \(N=kd\) coordinates.
   It can be chosen with a common \(q=2^\ell\) so the ordinary coefficient arrays
   \[
           S=qC(H^{\oplus d} Q),\qquad D=qC(F^{\oplus d} Q)
   \]
   are integral with primitive, pairwise disjoint columns within each array.
   Zero rows can be added to make the formats identical.
   They have equal Frobenius norms and hence equal projective heights over \(\mathbb Q\).
   Every Smith factor on either side is one.
   In particular their two-site local prices at unit separation agree at all finite places and scales.
   The norm and clipped-sum comparisons of \(S\) with \(D\) in (1) hold for every ordinary vector of \(N\) scalars.

3. For an ordinary full-column-rank array \(V\) with singular values \(s_i>0\), use the archimedean expression
   \[
     J_u(V)=(1+u/2)\log\sum_i s_i^{u/(1+u/2)},\qquad
     \Delta(u)=J_u(S)-J_u(D),\qquad u\ge0 .
   \]
   For a single sequence of pairs,
   \[
       \sup_{u>0}\frac{|\Delta(u)|}{\min(1,u^\alpha)}
                         \longrightarrow0\quad(0\le\alpha<1),
       \qquad
       \Delta'(0)=\frac{1}{2N}\log\frac{\det(S^*S)}{\det(D^*D)}
                         \longrightarrow-\infty .                    \tag{2}
   \]
   The first limit is taken separately for each fixed exponent.

For any one prescribed \(\alpha<1\) in this range, the sequence may instead be chosen so the first limit holds at that exponent and \(-\Delta'(0)\ge k^\xi\) for some \(\xi>0\).
The size in this last bound is that of the convolution input before the direct copies.
There is no uniform bound on the common absolute height.
Each individual \(H\) has finite logarithm.
This is a test of possible estimates in [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) and leaves open both questions on torsion-free groups.

## Argument

### Expansion before and after the convolution

Start with the invertible pencils \(B\) of [C1222 (2)–(4)](Yin_C_A1222_v1.md#consequences), on one fixed finitely presented torsion-free group \(G\) and one fixed generating list.
Their orders \(m\) tend to infinity and \(\mathcal P(B)/m\le-m^\gamma\) for a fixed \(\gamma>0\).
The logarithm uses the positive singular values in summed trace.
Each row and column has at most three terms of modulus one.
For \(A=B^*B\) the absolute row and column sums are at most nine.

Use \(r\) large and fixed below, put \(l=r+1\), and let \(L\) be the \(r\)-by-\(l\) matrix of distinct free letters of [C2865](Yin_C_A2865_v1.md#statement).
On the direct product of this free group with \(G\), take
\[
           H_0=L^*L\otimes I_m+I_l\otimes A,\qquad h=lm.
\]
Extend the direct product by a free product with a free group of rank two to obtain \(J\).
These operations preserve finite presentation and torsion-freeness.
The law is preserved by the extension.
The labels of \(H_0\) lie in a fixed finite set, and its row and column sums in absolute value are at most \(rl+9\).

Only the row bound on \(A\) is needed in the [signed lifting equations](Yin_C_A2865_v1.md#lifting-by-signed-copies).
Indeed each original output type uses at most nine translated terms from \(A\), the output itself and one parent term at a column.
With \(r-1\ge11\) these fit on separate child rows, and the two terms at a row fit on separate child columns.
Thus the same recursion starting with zero at the roots gives the integral signed right inverse on configurations.
For a finite set of output rows keep only their values and the input sites they touch.
Transposing the resulting integral right inverse gives the asserted left inverse since \(H_0=H_0^*\).
The argument on the subgroup extends by right cosets.

The spectral splitting uses the norm bound \(\|A\|\le9\), independent of the total coefficient sum.
Indeed \(L^*L\) has kernel of trace one and the complementary spectrum is contained in
\([(\sqrt r-\sqrt{r-1})^2,rl]\) by the tree estimate of C2865.
Consequently \(H_0\) is positive invertible and
\[
           \mathcal P(H_0)\le 2\mathcal P(B)+rm\log(rl+9).
\]
In particular
\[
                  a=-\mathcal P(H_0)/h\ \ge c\,m^\gamma              \tag{3}
\]
for a constant \(c>0\) and large \(m\).

In column \(j\) let \(K_j=\|H_0 e_j\|_2^2\).
The diagonal term from the tree is \(r\), and the \(r(l-1)\) other entries before collecting labels involve distinct free words within each matrix position.
The added identity coefficient on the diagonal from \(A\) is nonnegative.
By the triangle inequality,
\[
                 r\le\sqrt{K_j}\le \sqrt{r^2+r(l-1)}+9 .
\]
Use a tall ordinary integer matrix \(F_0\) with separate output coordinates for each input.
For coordinate \(j\) take the coefficient \(n_j=\lfloor\sqrt{K_j-1}\rfloor\) once, and \(K_j-n_j^2\) unit coefficients.
There is at least one unit, and \(K_j-n_j^2\le2n_j+1\).
Thus the absolute column sum is at most \(C r\) for a numerical \(C\).
This gives a left inverse, \(F_0^*F_0=\operatorname{diag}(K_j)\) and equality of the two summed squared norms.
Also
\[
  \|x\|_p\le\|F_0x\|_p\le Cr\|x\|_p,\qquad
  C_b(x)\le C_b(F_0x)\le Cr C_b(x).
\]
The clipped estimate uses \(\min(n|z|,b)\le n\min(|z|,b)\) for integers \(n\ge1\).

Orient each tree component of \(L\) toward an end as in [C2865 (5)](Yin_C_A2865_v1.md#argument).
For \(Lx\) the parent-column term repeats each entry \(r-1\) times, and the child sums use each entry once in groups of \(r\).
For \(L^*y\) the two counts interchange.
Hölder on each group of children and the reverse triangle inequality give
\[
 \|Lx\|_p\ge ((r-1)^{1/p}-r^{1-1/p})\|x\|_p,\qquad
 \|L^*y\|_p\ge (r^{1/p}-(r-1)^{1-1/p})\|y\|_p .
\]
These estimates include all other coordinates by summing their \(p\)-th powers when the factors are positive.
For \(1\le p\le p_0\) both factors are at least \(r^{1/p_0}/2\) for large \(r\).
The absolute row and column bounds of \(A\) give operator norm at most nine on this interval, by weighted Hölder on rows followed by the column bound.
Thus
\(\|H_0 x\|_p\ge(r^{2/p_0}/4-9)\|x\|_p\).
For \(C_b\) use subadditivity instead of Hölder.
Each group of children costs at most the sum of its individual costs, giving factors \(r-2\) and \(r-1\) in the two lower bounds.
The integral column bound on \(A\) costs at most nine, so
\[
           C_b(H_0 x)\ge ((r-2)(r-1)-9) C_b(x).
\]
Choose \(r\) large enough for both final factors to exceed \(Cr\).
This proves (1) before padding.

### Matching the arrays

By [C2870 v2 (4)](Yin_C_A2870_v2.md#the-omitted-zero-logarithm), there is a direct multiplicity \(d_0\) and a word \(Q_0\) with
\[
    -a\le \frac1{h d_0}\sum_i\log\|H_0^{\oplus d_0} Q_0 e_i\|_2
                                                   \le -a+1 .         \tag{4}
\]
The corresponding lengths for \(F_0\) are in \([1,K]\) for a fixed sufficiently large \(K\), by the diagonal Gram identity.
All \(H_0\) lengths are positive and at most \(K\).
Their two sums of squares agree by traciality.

Add identical identity summands to \(H_0,F_0\) making the input size \(k\), and write \(\theta=h/k\le1/2\).
These give \(H,F\) with all the properties in part 1, including (1) because the extra coordinates on both sides are unchanged.
Extend the word by the identity on the new coordinates of all copies.
In the [common denominator construction](Yin_C_A2870_v2.md#common-denominators-with-primitive-columns-on-both-sides) apply the same mixing to copies of this extended word.
Both maps have the finite left inverse property.
Thus each separately cleared primitive column stays primitive under either map.
In mixing the copies of one column the outputs are on disjoint summands for both maps.
The common clearing therefore keeps primitivity simultaneously and preserves the two normalized lengths of each column with their proportions.
In the final right translations avoid the finitely many forbidden positions for both images.
This gives a common word \(Q\), increased direct multiplicity \(d\), and ordinary arrays \(S,D\) as in part 2.

Disjoint supports and primitivity give integral left inverses, and hence all Smith factors one.
For the comparison on ordinary vectors apply (1) to the column \(qQv\), interpreting an ordinary scalar vector \(v\) as supported at the identity.
Coefficient lists identify the two norms and the clipped sums exactly.
The Frobenius norms are equal since both squares are \(d q^2\mathrm t(H^*H)\).
Each array has content one, so both projective heights over \(\mathbb Q\) equal the logarithm of this common norm.
Here we use the convention of [OpenAI, the arithmetic tensor curve I, §2.2](../literature/pdf/Ope26af--atc-2026-12-30.pdf#page=14).
At a finite prime the geometric and local prices both equal \(\log N\) by [Example 3.2](../literature/pdf/Ope26af--atc-2026-12-30.pdf#page=25).

### The comparison at infinity

Use the scalar and direct sum rules at unit separation from [OpenAI, Theorem A.1](../literature/pdf/Ope26k.pdf#page=6), as in [C2869](Yin_C_A2869_v1.md#the-comparison-being-tested).
We use only the explicit expression for \(J_u\).
Disjointness makes the singular values exactly the column lengths.
For the columns from the original \(h\) inputs write \(x_i,y_i\) for the corresponding lengths of \(S,D\) divided by \(q\), and use \(\mathbb E\) for their common uniform average.
All other columns have normalized length one.
Put \(p=u/(1+u/2)\).
The contributions of \(q\) and \(N\) cancel, yielding
\[
 \Delta(u)=(1+u/2)\log
       \frac{1-\theta+\theta\mathbb E x_i^p}
            {1-\theta+\theta\mathbb E y_i^p}.
\]
In particular \(\Delta(0)=0\), and
\[
      \Delta'(0)=\theta\mathbb E(\log x_i-\log y_i)
                    \le-\theta(a-1),
\]
which is the log volume ratio per column in (2).

For \(0<u\le1\) and \(0<z\le K\),
\[
         |z^p-1|\le C_K\min(1,p|\log z|).
\]
The two arguments of the separate logarithms are at least \(1/2\).
By (4) and the upper bound on the lengths we have
\(\mathbb E|\log x_i|\le a+2\log K\) and \(\mathbb E|\log y_i|\le\log K\).
Using \(p\le u\) gives
\[
           |\Delta(u)|\le C'_K\theta\min(1,u(1+a)).
\]
For \(u\ge1\) one has \(2/3\le p<2\).
The second moments agree and \(|z^v\log z|\) is bounded by a constant depending only on \(K\) for \(0<z\le K,\ 2/3\le v\le2\).
It follows that \(|\mathbb E x_i^p-\mathbb E y_i^p|\le C''_K(2-p)\).
Since \((1+u/2)(2-p)=2\), this gives \(|\Delta(u)|\le C'''_K\theta\) uniformly on the unbounded interval.
Consequently the supremum in (2) is \(O_K(\theta(1+a)^\alpha)\).

Take \(k=\lceil h a/\log a\rceil\) for large \(a\).
Then \(\theta\sim(\log a)/a\), proving both limits in (2).
For the last assertion, fix \(\alpha<\beta<1\) and use \(k=\lceil h a^\beta\rceil\).
The supremum tends to zero and \(-\Delta'(0)\) is bounded below by a fixed positive multiple of \(a^{1-\beta}\).
By (3), \(k=O(a^{1/\gamma+\beta})\).
Any \(0<\xi<(1-\beta)/(1/\gamma+\beta)\) suffices for large sizes.

Thus the same finite-place data and even equal heights leave open a large discrepancy between the initial slopes at infinity.
This construction rules out bounds in terms of just those differences with constants independent of input size, including a comparison using the extra expansion in (1).
It does not refute the cited tensor results on finite arrays, or an estimate allowed to depend on the input size and total absolute coefficient sum.

## Current assessment

[Selected decision](#decision-reviewed-equal-heights)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-01T04:24 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Fixed group, bounded row and column sums, simultaneous absolute and clipped comparisons, equal heights, identical finite prices and a divergence of archimedean slopes as order increases. |
| argument | [Argument](#argument) | Tree expansion, common denominator mixing, and comparison of the normalized moments near both endpoints. |
| dependency | [C1222](Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | The fixed group and invertible sparse pencils of (2)–(4) with unbounded negative mean logarithm. |
| dependency | [C2865](Yin_C_A2865_v1.md#decision-reviewed-signed-lifts) | The tree comparison, spectral splitting and signed lifting argument with the local degree bounds checked here. |
| dependency | [C2870 v2](Yin_C_A2870_v2.md#decision-reviewed-dyadic-transfer) | Approximation by dyadic orthogonal words and the common denominator construction. |
| support | [C2869](Yin_C_A2869_v1.md#decision-reviewed-approximation-rates) | Interpretation of the two-site archimedean expression. |
| support | [Ope26k](../literature/pdf/Ope26k.pdf#page=6) | Theorem A.1 for the scalar and direct sum conventions at infinity. |
| support | [Ope26af](../literature/pdf/Ope26af--atc-2026-12-30.pdf#page=14) | Projective height and the unit-distance example on p. 25. |

### Decision reviewed-equal-heights

| Field | Value |
| --- | --- |
| date | 2027-01-01T04:29 |
| status | proved |
| reason | The common words preserve both heights and every finite-place price while the slopes at infinity separate as the input size grows. The two comparisons on vectors remain valid. The height locator now points to p. 14. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Fixed group, bounded row and column sums, simultaneous absolute and clipped comparisons, equal heights, identical finite prices and a divergence of archimedean slopes as order increases. |
| argument | [Argument](#argument) | Tree expansion, common denominator mixing, and comparison of the normalized moments near both endpoints. |
| dependency | [C1222](Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | The fixed group and invertible sparse pencils of (2)–(4) with unbounded negative mean logarithm. |
| dependency | [C2865](Yin_C_A2865_v1.md#decision-reviewed-signed-lifts) | The tree comparison, spectral splitting and signed lifting argument with the local degree bounds checked here. |
| dependency | [C2870 v2](Yin_C_A2870_v2.md#decision-reviewed-dyadic-transfer) | Approximation by dyadic orthogonal words and the common denominator construction. |
| support | [C2869](Yin_C_A2869_v1.md#decision-reviewed-approximation-rates) | Interpretation of the two-site archimedean expression. |
| support | [Ope26k](../literature/pdf/Ope26k.pdf#page=6) | Theorem A.1 for the scalar and direct sum conventions at infinity. |
| support | [Ope26af](../literature/pdf/Ope26af--atc-2026-12-30.pdf#page=14) | Projective height and the unit-distance example on p. 25. |
| review | [R2860](../audits/reviews/Yin_R_A2860_v1.md#finding) | The full proof and source conventions, including the quantitative alternative for a fixed exponent and the corrected height locator. |
