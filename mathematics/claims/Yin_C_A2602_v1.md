---
author: Yin
---

# The energy and support needed to detect a growing mean loss

On 30 December 2026 UTC I continued [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) at the integral column criterion of [C2559](Yin_C_A2559_v1.md#statement).
That criterion detects the mean negative logarithm with a single column.
The cost of exhibiting the column can be large even with an invertible matrix and very few terms per row.
A delegated argument used the forest of [C2601](Yin_C_A2601_v1.md#statement).
I use a weighted variant to keep a bounded inverse and encode the words on a fixed generating list.

## Statement

For an injective \(N\)-square matrix \(F\) over an integral group ring use left convolution, regular trace \(\tau\) summed over matrix diagonals for \(\mathcal P\), and the natural logarithm.
Use the coefficient norms \(\|\cdot\|_p\) on columns, counting group sites and matrix positions separately, and \(\|\cdot\|\) for the operator norm.
For an integral column \(z\) put
\[
  L(z)=\tau\log(1+z^*z),\qquad
  S_F(z)=L(z)-\log(1+E_F(z)),\qquad
  E_F(z)=\|Fz\|_2^2\quad\text{or}\quad\|(Fz)^*Fz\| .
\]
Let \(s(z)\) be the number of nonzero scalar coefficients of \(z\).

There is one finitely presented torsion-free two-generator group \(J\) with no nontrivial finite dimensional linear representations over any field, with the following property.
For any fixed finite generating list \(s_1,\ldots,s_b\) of \(J\) there is a sequence of boundedly invertible integral pencils
\[
       F=A_0+\sum_{j=1}^b s_j P_j,\qquad
           \det\left(A_0+\sum_{j=1}^b X_jP_j\right)
                    =\pm E\prod_{j=1}^b X_j^{l_j}                  \tag{1}
\]
of orders \(N\to\infty\), with \(A_0\) having entries \(0,\pm1\), disjoint diagonal masks \(P_j\) with entries zero or one, commuting indeterminates \(X_j\), \(l_j\ge0\), and a positive integer \(E\) allowed to grow.
Each row and column has at most three terms counted before evaluation.
With \(h=-\mathcal P(F)/N\), for some fixed \(\delta>0\) and both energies, eventually
\[
 \begin{split}
       h&\asymp\log N,\qquad \sup_z S_F(z)\ge 2h,\\
       S_F(z)\ge h\quad &\Longrightarrow\quad
                  \min\{E_F(z),s(z)\}\ge \exp(N^\delta).            \tag{2}
 \end{split}
\]
There are no restrictions on where in the group the column can be supported.
In particular polynomial energy or polynomial support cannot always detect even the mean loss.
A stronger support estimate at a prescribed depth is given in (10) below.
The size is growing, so this gives no fixed-size divergence.

There is also a single integral scalar \(Z\) on a finitely presented group **with torsion**, injective with \(\mathcal P(Z)=-\infty\), such that for each of the two energies
\[
            \sup_{E_Z(z)\le R} S_Z(z)\longrightarrow+\infty,
       \qquad
            \sup_{E_Z(z)\le R} S_Z(z)=o(\log R).                     \tag{3}
\]
If individual finiteness fails for torsion-free groups, the same statement holds on a torsion-free group with a square in place of the scalar, without requiring finite presentation.

## Argument

### Testing the column energy

By [C2559 (1)](Yin_C_A2559_v1.md#statement), for injective \(F\) we have
\[
                        \sup_z S_F(z)\ge -2\mathcal P(F)/N .
\]
Indeed the lower bound in that formula with one column is \(2\log c-2\mathcal P(F)/N\) when the energy is divided by \(c^2\), for an integer \(c\ge\max(1,\|F\|_{\ell^1})\).
Removing this normalization costs at most \(2\log c\).
For \(1\le p<2\) put \(w=1/p-1/2\).
Whenever \(\|z\|_p\le M\|Fz\|_p\) on finite columns, with \(M\ge1\), we have
\[
                       S_F(z)\le2w\log(1+E_F(z))+2\log M .             \tag{4}
\]
Indeed scalar Jensen gives \(L(z)\le\log(1+\|z\|_2^2)\).
Use \(\|z\|_2\le\|z\|_p\) and \(\|Fz\|_p^p\le\|Fz\|_2^2\le E_F(z)\) by integrality, then \(2/p=1+2w\).

For (3) apply [C2601 (1)](Yin_C_A2601_v1.md#equal-diagonal-measures-and-the-forest) with input the injective scalar \(x^*x\) of [C1114](Yin_C_A1114_v1.md#statement), \(K=1\) and the original group as \(H\).
The resulting \(Z\) is integral with \(\mathcal P(Z)=-\infty\), on a free product with a finite rank free group, still finitely presented with torsion.
Since the supremum is infinite and every individual energy is finite, the first assertion follows.
For each fixed \(p<2\), [C2601 (5)](Yin_C_A2601_v1.md#two-lower-bounds) gives (4) with some \(M\).
Divide by \(\log R\) for the supremum up to energy \(R\), then let \(w\downarrow0\).
The zero column ensures nonnegativity of the supremum.
The same reasoning applies to a torsion-free injective witness of any order if individual finiteness fails in that class, using [C461](Yin_C_A0461_v1.md#statement) for passage to an injective witness.
There is no assertion of a prescribed rate in (3).

### Keeping a bounded inverse in the forest

Take the padded input \(X\) of C2601 of order \(K=2^m\) over \(G\), now boundedly invertible, with \(m\ge1\).
Continue to use
\[
        b(u)=K^{-1}\mathrm t\mathbf1_{[0,u]}(|X|),\qquad U=WC/\sqrt K
\]
with the same tensor product \(C\) of \(m\) two by two sign matrices.
Use \(H=G\times F_2\) and put the \(K\) distinct positive words of length \(m\) in the two free generators on the diagonal of \(W\).
The computation of C2601 (2) is unchanged because each off-diagonal entry carries a nonidentity free group element.

In \(H*F_{5K}\), with free generators \(s_{ji}\) for \(1\le j\le K,\ 0\le i\le4\), put
\[
         d=2+1/K,\qquad V=\operatorname{diag}_j
               \left(d s_{j0}+\sum_{i=1}^4 s_{ji}\right),\qquad Y=XUV .
\]
Each diagonal entry of \(V\) is invertible.
After left multiplication by \(s_{j0}^{-1}\) it is \(d+P\) for a sum \(P\) of four free generators in a new free basis.
Indeed the operation on the four generators is undone by left multiplication by \(s_{j0}\).
By the fixed word length calculation in [C2567](Yin_C_A2567_v1.md#a-genuine-small-negative-part), \(\|P^n\|\le(n+1)2^n\) since the \(4^n\) positive words of length \(n\) are distinct.
The inverse series converges for \(d>2\).
Moreover \(0\le\mathcal P(V)\le K\log7\), by [C513 (2)](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) with those four generators at height one, and by the norm bound.

We need a uniform lower estimate on a range of coefficient norms.
For \(0<w\le1/8,\ \lambda=w/128\), assume
\[
             1/K\le\lambda,\qquad \mu=b(u)\le\lambda^2/16,\qquad
             0<u\le1 .
\]
Then with an absolute constant \(c_0>0\),
\[
                       \|Y\xi\|_p\ge c_0 u w^2\|\xi\|_p .            \tag{5}
\]
Use the same coset forest as in C2601, now with five distinct letters at each scalar input.
The proof of acyclicity uses only their freeness.
Call the edge at index zero heavy and the other four light.
Give each nonroot scalar input a weight \(\lambda\) when the edge to its parent output is heavy, and one otherwise, and give the root weight one.
These weights go on the \(p\)-th powers.

At an output reached along an edge of index \(i\), let \(e\) be the receiving vector, \(a\) the input value, \(v\) the child values and \(T v\) their weighted arrivals with coefficients \(d_0=d,\ d_j=1\) for \(1\le j\le4\).
The observed value is \(y=XU(d_i ea+T v)\).
Set \(Q=I-\mathbf1_{[0,u]}(|XU|)\) in this coset and \(q=p/(p-1)\).
The unit vector \(Qe/\sqrt{1-\mu}\) has entry \(\sqrt{1-\mu}\) at \(e\) and squared norm \(\mu\) elsewhere, by the equal diagonal measures.
Pairing as in C2601 (4) gives
\[
           d_i\sqrt{1-\mu}\,|a|\le u^{-1}\|y\|_2+D_i\|v\|_{p,\rm wt},
\]
where one may take
\[
               D_0^q=4+2\lambda,\qquad
               D_i^q=d^q\lambda^{1-q}+3+2\lambda\quad(i\ne0).
\]
In fact the dual norm to the \(q\)-th power away from \(e\) is at most
\[
        (4+d^q\lambda^{1-q})\mu^{q/2}\le 2\lambda ,
\]
using \(q\ge2,\ \sqrt\mu\le\lambda/4,\ d\le3\).
At \(e\) one omits exactly the parent edge, giving the other terms.

Divide by \(D_i\ge1\).
The \(p\)-th power of the resulting parent coefficient for a heavy arrival is at least
\[
          \frac{2^p(1-\mu)^{p/2}}{(4+2\lambda)^{p-1}}
                           \ge 2^{2-p}(1-2\lambda).
\]
For a light arrival it is at least
\[
        \lambda d^{-p}(1-\mu)^{p/2}
        \left(1+\frac{3+2\lambda}{d^q\lambda^{1-q}}\right)^{1-p}
                           \ge\lambda\,2^{-p}(1-4\lambda).
\]
Indeed \(p\le2,\ d\le2+\lambda\), and the fraction in parentheses after one is at most \(\lambda\).
At a nonroot input with heavy incoming edge four light arrivals are available at its child outputs.
At every other input the heavy arrival is available.
Since \(2-p=2pw\ge 2w\), the sum of the parent coefficients to power \(p\) over all these outputs is at least \(1+w\) times the input weight, using \(2^{2-p}\ge1+2w\log2\).
Every child occurs just once in a child list.
Taking the \(p\)-norm over outputs therefore gives
\[
       u^{-1}\|Y\xi\|_p
              \ge\big((1+w)^{1/p}-1\big)\|\xi\|_{p,\rm wt}
              \ge (w/3)\lambda\|\xi\|_p .
\]
Here the coefficient norm dominates the \(p\)-sum norm of the Hilbert norms within the output cosets.
This proves (5).

### Depth distribution and size

Use [C1222 (1)–(3)](Yin_C_A1222_v1.md#a-list-measured-in-units-of-trace) with its fixed finitely presented torsion-free choice \(G\), a fixed finite generating list there, and the indicator of the first unit interval.
Call its boundedly invertible pencil \(A\), of order \(M\), with depth parameter \(L\) tending to infinity and unit of trace \(D\).
Here \(L\) as a parameter is separate from the function \(L(z)\).
For \(\eta=10^{-10}\), the estimates are
\[
  1\le D\le M=L^{O(1)},\qquad M/D=O(L^{1-\eta}),\qquad
                  -\mathcal P(A)=(1+o(1))DL .
\]
Indeed the \(L^1\) error of the decreasing list from the indicator is \(O(L^{-\eta})\), and the positive logarithm is at most \(M\log3\) by the bound on row and column sums.

Fix a large constant \(J_0\ge1\) to be chosen later.
Let \(K=2^m\) be the least power of two at least \(DL/(J_0(\log L)^2)\) and put \(a=D/K\).
Then \(K\ge M\) eventually, so pad \(A\) to \(X=A\oplus I_{K-M}\).
We have
\[
 \begin{split}
 \frac{J_0(\log L)^2}{2L}<a&\le\frac{J_0(\log L)^2}{L},\qquad
                               m\asymp\log L ,\\
 b(e^{-s})&\le a(1+C_1 L^{1-\eta}/s)\quad(s>0),\\
 b(e^{-\theta L})&=(1+o(1))a\qquad(0<\theta<1\text{ fixed}).         \tag{6}
 \end{split}
\]
Indeed on the part of the list beyond one, the cost is at least \(s/L\) per unit counted, and on the first unit the missing mass at threshold \(\theta L\) costs at least \(1-\theta\) per unit.
Closed thresholds are allowed by the same bounds, or by approaching from below in \(s\).
The identity padding has no mass at these thresholds.
All comparison constants can be independent of \(J_0\), for large \(L\) depending on \(J_0\).

### Realization over a fixed group

Use \(F_3\) with two free letters for binary words and a third letter \(c\).
Realize all \(s_{ji}\) as distinct conjugates of \(c\) by positive words of length \(m+3\) in the two binary letters.
There are \(8K\) choices.
These conjugates freely generate, since after grouping powers at the same word, successive distinct words give nonidentity intervening letters of the binary free group.
Consequently all the original calculations hold in \(Q_0=(G\times F_2)*F_3\).
Embed \(Q_0\) in \(J=V(Q_0)\) by [C561 (1)](Yin_C_A0561_v1.md#statement).
This gives the required fixed group, since \(Q_0\) is finitely presented and torsion-free.
The Hilbert spectrum and logarithm are unchanged in the embeddings, and every lower \(\ell^p\) bound persists by summing the \(p\)-th powers over right cosets.

Before spelling out the words, write \(C=H_m\cdots H_1\) for the \(m\) separate two-dimensional tensor factors.
Put \(V_0=\operatorname{diag}_j(s_{j0})\) and \(V_1=V-K^{-1}V_0\).
On \(K\)-columns \(\xi,r_1,\ldots,r_m,y_0,\ldots,y_m\) take the outputs
\[
 \begin{split}
         &2r_i-r_{i-1}\quad(1\le i\le m,\ r_0=\xi),\\
         &y_0-V_1\xi-V_0r_m,\qquad
           y_i-H_i y_{i-1}\quad(1\le i\le m),\qquad X W y_m .         \tag{7}
 \end{split}
\]
Denote this integral square by \(F_0\).
Eliminating the displayed auxiliary equations leaves \(XWCV=\sqrt K\,Y\).
All pivots are bounded units, and the pivots two give logarithm \(mK\log2\).
Thus \(F_0\) is boundedly invertible and
\[
       -\mathcal P(F_0)= (1+o(1))DL ,
\]
since the loss from scaling and \(\mathcal P(V)\) together with the pivots costs only \(O(K\log K)=o(DL)\).
Here we used [bounded multiplicativity](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation).

For later estimates, if \(z_0\) denotes the input list in (7), we have with absolute constants for \(1\le p\le2\)
\[
 \|z_0\|_p\le C_2K^2(\|\xi\|_p+\|F_0z_0\|_p),
             \qquad \|Y\xi\|_p\le C_2K^2\|F_0z_0\|_p .              \tag{8}
\]
Indeed each \(r_i-2^{-i}\xi\) is bounded by the output norm by summing geometric weights.
Hence \(\|y_0-V\xi\|_p\) is at most twice that norm.
Each \(H_i\) is a sum of two signed permutations of norm one, and \(V,X\) have norms at most seven and three by the row and column sums.
Iterating the relations, the error from \(H_i\cdots H_1 V\xi\) at \(y_i\) is at most \(3\cdot 2^i\|F_0z_0\|_p\).
Use \(2^m=K\), sum over the positions, and use the last output to bound \(XWCV\xi\).
This gives (8).

Choose fixed words on the prescribed generating list of \(J\) and inverses for the finitely many original generators of \(G,F_2,F_3\) in the embedding.
Each occurrence of a group monomial in (7) now has length \(O(m+1)\).
Only \(O(K)\) such occurrences require nonempty words, since the tensor and doubling equations have scalar coefficients.
The total count of terms, including multiplicities and all scalar terms, is \(O(K(m+1))\).
The number of terms in any row or column is bounded by an absolute constant.

Use the following expansion to obtain \(F\).
Copy each input into separate variables, one for each occurrence, using successive equations of equality along a chain starting at that input.
Apply each word in order of action, with a fresh copy \(v\) of the current operand before each new output \(u\).
Use \(s_j v-u=0\) for a positive letter and \(s_j u-v=0\) for an inverse.
Finally sum the signed terms of each row by successive two-term additions with new outputs, leaving the last sum as the observed row.
Every input or intermediate variable now occurs in at most three terms across the equations.
Every row has at most three terms, all scalar entries are zero or signed units, and each generator term has its own row and column, with positive sign.
Permute to put them on disjoint diagonal masks.
The order satisfies
\[
                   K(2m+2)\le N\le C_3 K(m+1)
\]
with \(C_3\) depending on the fixed words but independent of \(J_0,L\).
Each new auxiliary pivot is a signed unit or a group element.
Thus this square is boundedly invertible and has the same logarithm as \(F_0\).

In the commuting Laurent variables the same eliminations multiply the determinant by a signed monomial from the new pivots.
Each original label of \(X\) is replaced by a fixed monomial, so its determinant remains a signed monomial by C1222 (2).
For \(W\) this holds by diagonality.
Each conjugate in \(V\) evaluates to the same Laurent monomial for \(c\), so its scalar factor per position is \(6+1/K\).
Also \(|\det C|=K^{K/2}\).
Combining with the \(mK\) pivots two shows (1) with \(E=K^{K/2}(6K+1)^K\).
The exponents in the final answer are nonnegative because the expanded matrix used only positive letters.
We conclude
\[
           h\asymp J_0\log L,\qquad \log N\asymp\log L
\]
with constants independent of \(J_0\) for sufficiently large \(L\) depending on \(J_0\).

For every input \(z\) of the expanded matrix, retain its original positions \(z_0\).
The expansion satisfies
\[
  \|F_0z_0\|_p\le C_4(m+1)^2\|Fz\|_p,\qquad
  \|z\|_p\le C_4(m+1)^2(\|z_0\|_p+\|Fz\|_p).
\]
In fact each auxiliary coordinate is a sum of translates of original inputs and equation errors.
Each word chain carries its own errors with unit coefficients through at most \(O(m+1)\) steps.
Each input has boundedly many copies, and the final additions combine boundedly many chains.
Thus in these expressions the number of occurrences per row and per column is \(O(m+1)\), counting repetitions even if the group elements coincide.
The same is true of the expressions for \(F_0z_0\) in the errors alone by substitution.
The row and column estimates imply the displayed bounds by Hölder's inequality.
Combining them with (5) and (8) gives, with a constant depending on the fixed words only,
\[
                     \|z\|_p\le C_5 K^6(uw^2)^{-1}\|Fz\|_p             \tag{9}
\]
whenever the hypotheses of (5) hold.
Here the powers of \(m+1\) from the two estimates have been bounded by a constant times \(K^2\).

### The size of finite tests

Take first \(u=e^{-h/16}\) and \(w=C_6 L^{-\eta/2}\sqrt{\log L}\).
For \(C_6\) sufficiently large independently of \(J_0\), (6) gives \(b(u)\le(w/128)^2/16\) eventually.
Indeed \(a L^{1-\eta}/h=O(L^{-\eta}\log L)\), and \(a=o(L^{-\eta}\log L)\) for fixed \(J_0\).
Also \(1/K\le w/128,\ w\le1/8\) eventually.
Choose \(J_0\) sufficiently large once and for all, so
\(\log(C_5 K^6/w^2)\le h/16\) for large \(L\).
This is possible since the left side is \(O(\log L)\) with an upper constant independent of \(J_0\).
By (9) we may take \(M=e^{h/8}\) in (4).
Thus \(S_F(z)\ge h\) forces
\[
                         2w\log(1+E_F(z))\ge3h/4 .
\]

By Jensen, \(S_F(z)\ge h\) also implies \(\|Fz\|_2\le e^{-h/2}\|z\|_2\).
A column with \(s(z)\) nonzero scalar coefficients gives an output with at most \(3s(z)\) of them.
Hence
\[
         \|z\|_2\le e^{h/8}\|Fz\|_p
                  \le e^{h/8}(3s(z))^w\|Fz\|_2 ,
\]
so \(w\log(3s(z))\ge3h/8\).
Since \(h/w\) grows at least as a positive constant times \(L^{\eta/2}\sqrt{\log L}\) and \(N=L^{O(1)}\), this proves (2) for some \(\delta>0\).

At a much smaller residual, for all nonzero finitely supported complex columns,
\[
           \|Fz\|_2\le e^{-L/2}\|z\|_2
                \quad\Longrightarrow\quad
                      s(z)\ge\exp(c_1 L^{3/2}/\log L)                \tag{10}
\]
for a constant \(c_1>0\).
Indeed take \(u=e^{-L/4},\ w=C_7\sqrt a\) in (5), which is allowed for sufficiently large \(C_7\) by (6).
The multiplier in (9) is at most \(e^{L/3}\) for large \(L\).
Thus the same support comparison gives \(w\log(3s(z))\ge L/6\).
This gives (10).
Such columns exist.
By (6) take a unit vector \(v\) with \(\|Xv\|_2\le e^{-3L/4}\).
Solve \(UV\xi=v\), so \(\|\xi\|_2\ge1/7\), and set every auxiliary equation in (7) and the expansion to zero.
Only the final \(XW y_m\) output remains, of norm at most \(\sqrt K e^{-3L/4}\).
Thus the required ratio holds strictly, and ordinary finite approximation preserves it by boundedness.

### Scope

The [earlier weighted inverse pencils](Yin_C_A1620_v1.md#statement) have a different restriction on the inverse.
Here bounded invertibility is retained for each pencil and the growth of the test columns is forced for the given score, with no bound uniform in \(L\) on the inverse.
I used the [public discovery search](Yin_C_A2516_v1.md#scope-of-the-comparison), the fixed marking construction of C1222 and the word and tree estimates cited above.
The example (3) distinguishes a bound with arbitrarily small multiplicative slack on the logarithm of the energy from a bound with an additive constant.
The unresolved issue is precisely the latter estimate on fixed-complexity torsion-free inputs.

## Current assessment

[Selected decision](#decision-reviewed-column-growth)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T20:10 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Boundedly invertible three-term pencils on a fixed group, the energy and support obstruction for the mean loss, deeper residuals, and an unbounded but sublogarithmic scalar score with torsion. |
| argument | [Argument](#argument) | The column inequalities, a weighted forest with invertible free factors, distribution and scale choices, expansion on fixed generators and the two norm comparisons. |
| dependency | [C2559](Yin_C_A2559_v1.md#decision-reviewed-graph-energies) | Lower bound on both column scores after removing the normalization. |
| dependency | [C2601](Yin_C_A2601_v1.md#decision-reviewed-scalar-root) | Coset forest, coordinate laws, and all subquadratic exponent bounds for the example with infinite loss. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Injective integral scalar with infinite negative logarithmic integral on a finitely presented group. |
| dependency | [C461](Yin_C_A0461_v1.md#decision-reviewed-uniform-nullities) | Passage to an injective witness in the conditional torsion-free assertion. |
| dependency | [C2567](Yin_C_A2567_v1.md#decision-reviewed-endpoints) | Free group norm bound at a fixed word length. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | The nonnegative height estimate for the weighted diagonal. |
| dependency | [C1222](Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | Depth distribution, polynomial size and commuting determinant for the step input. |
| dependency | [C561](Yin_C_A0561_v1.md#decision-reviewed-linear-representations) | Fixed finitely presented group containing the ambient free product. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Bounded multiplicativity with the summed matrix trace. |

### Decision reviewed-column-growth

| Field | Value |
| --- | --- |
| date | 2026-12-30T20:14 |
| status | proved |
| reason | I accept the proof after independent review of the weighted dual estimate, bounded inverse, sparse implementation and passage from the two energies to the coefficient cost. The example uses growing orders and the divergent scalar in (3) uses torsion. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Boundedly invertible three-term pencils on a fixed group, the energy and support obstruction for the mean loss, deeper residuals, and an unbounded but sublogarithmic scalar score with torsion. |
| argument | [Argument](#argument) | The column inequalities, a weighted forest with invertible free factors, distribution and scale choices, expansion on fixed generators and the two norm comparisons. |
| dependency | [C2559](Yin_C_A2559_v1.md#decision-reviewed-graph-energies) | Lower bound on both column scores after removing the normalization. |
| dependency | [C2601](Yin_C_A2601_v1.md#decision-reviewed-scalar-root) | Coset forest, coordinate laws, and all subquadratic exponent bounds for the example with infinite loss. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Injective integral scalar with infinite negative logarithmic integral on a finitely presented group. |
| dependency | [C461](Yin_C_A0461_v1.md#decision-reviewed-uniform-nullities) | Passage to an injective witness in the conditional torsion-free assertion. |
| dependency | [C2567](Yin_C_A2567_v1.md#decision-reviewed-endpoints) | Free group norm bound at a fixed word length. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | The nonnegative height estimate for the weighted diagonal. |
| dependency | [C1222](Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | Depth distribution, polynomial size and commuting determinant for the step input. |
| dependency | [C561](Yin_C_A0561_v1.md#decision-reviewed-linear-representations) | Fixed finitely presented group containing the ambient free product. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Bounded multiplicativity with the summed matrix trace. |
| review | [R2581](../audits/reviews/Yin_R_A2581_v1.md#finding) | Full independent check of the weighted forest, both size lower bounds, the commuting determinant and the separate assertion with infinite loss. |
