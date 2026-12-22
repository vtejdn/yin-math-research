---
author: Yin
---
# An integral frame formula for the omitted-zero determinant

There is a test of the determinant bound using just the multiplication table, integers and two lists of vectors.
One list has to form a tight frame under translation.
The other is unrestricted.
The test compares their input and output volumes at all primes together.
The second term in the output
\[
                            (Bv,\ v-B^*w)
\]
accounts for a kernel, without deciding its dimension or testing an equation in an operator algebra.

I obtained the formula for Yin on 22 December 2026 UTC for [A0008](../tasks/Yin_T_A0008_v2.md#contract), also with [A0006](../tasks/Yin_T_A0006_v2.md#contract) in view.
It uses the finite measurements of [C1201](Yin_C_A1201_v1.md#measurements-one-square-and-a-spectral-cutoff), here with integral rather than arbitrary complex factors.
The proof below includes the arithmetic factorization and a separate limit argument at zero.

## Statement

### Two finite lists of columns

Let \(G\) be any discrete group and \(B\in M_{k,n}(\mathbb ZG)\), \(k,n\ge1\).
Use the canonical group trace summed on matrix diagonals, denoted \(\mathrm t\).
Write
\[
                 \mathcal P_G(B)=\int_{(0,\infty)}\log t\,
                               d\mathrm t(\mathbf1_{[0,t]}(|B|))
\]
for the unnormalized logarithm omitting zero, possibly \(-\infty\).
The involution on \(\mathbb ZG\) sends \(g\) to \(g^{-1}\).
The norm squared of an integral column is the sum of squares of all its integer coefficients.

Take any finite nonempty list of nonzero columns \(v_i\in(\mathbb ZG)^n\) and any matching columns \(w_i\in(\mathbb ZG)^k\), allowing zeros in the second list.
Require just
\[
                   \sum_i v_i v_i^*=cI_n
                  \quad\text{for an integer } c>0.                 \tag{1}
\]
Put
\[
          d_i=\|v_i\|_2^2,\qquad
          e_i=\|Bv_i\|_2^2+\|v_i-B^*w_i\|_2^2 .
\]
Then \(\sum_i d_i=nc\), all \(e_i>0\), and
\[
        \boxed{\displaystyle
          \mathcal P_G(B)=\inf\frac1{2c}\sum_i d_i\log\frac{e_i}{d_i}.}
                                                                    \tag{2}
\]
The infimum is unchanged if for each \(i\) one requires either \(w_i=0\) or \(v_i=B^*w_i\).
In particular \(D(G)\) is equivalent to the integer inequalities
\[
                    \prod_i e_i^{d_i}\ \ge\ \prod_i d_i^{d_i}        \tag{3}
\]
in all square sizes.
A failure needs just a finite multiplication table on the elements involved.
It can be detected by enumerating the tests given a word problem oracle for a marked group.
There is an explicit sequence for each \(B\) approaching the infimum, even when it is \(-\infty\).

### The rank losses at the primes

Write \([\,\cdot\,]_1\) for entrywise extraction of the identity coefficient.
Allow a list of blocks \(V_i\in M_{n,r_i}(\mathbb ZG)\), \(W_i\in M_{k,r_i}(\mathbb ZG)\), \(r_i>0\).
Use the two ordinary integral Gram matrices
\[
  \begin{split}
        P_i&=[V_i^*V_i]_1,\\
        Q_i&=[(BV_i)^*(BV_i)+(V_i-B^*W_i)^*(V_i-B^*W_i)]_1 .
  \end{split}                                                       \tag{4}
\]
Assume that the columns within each \(V_i\) are independent as rational **coefficient vectors**, and that
\[
                   \sum_i V_i P_i^{-1} V_i^*=cI_n
                     \quad\text{in }M_n(\mathbb QG),\quad c>0.      \tag{5}
\]
Here \(c=\sum_i r_i/n\).
Both Gram matrices are positive definite.
For an integral square matrix \(T\) of size \(r\), a prime \(p\) and \(a\ge1\), put
\[
  \ell_{p,a}(T)=\dim_{\mathbb F_p}\operatorname{im}
      \left(\ker(T:(\mathbb Z/p^a)^r\longrightarrow(\mathbb Z/p^a)^r)
                         \longrightarrow\mathbb F_p^r\right),       \tag{6}
\]
where the last map is reduction.
This is the dimension of the directions in the first kernel which remain in the kernel after lifting to precision \(a\).
Then
\[
       \mathcal P_G(B)
        =\inf\frac1{2c}\log\prod_i\frac{\det Q_i}{\det P_i}
        =\inf\frac1{2c}\sum_p\log p\sum_{a\ge1}\sum_i
                             (\ell_{p,a}(Q_i)-\ell_{p,a}(P_i)).       \tag{7}
\]
For each test the sums have finite support.
Thus \(D^\infty(G)\) is equivalent to nonnegativity of the weighted sum of rank losses in every test (4)–(6) on each \(G^j\), \(j\ge1\).
The test uses the integral ring and the pairings \([x^*y]_1\) modulo prime powers, which can equally be evaluated in the completed group rings of A0008.
It uses no finite-dimensional approximation of a representation of \(G\).

Individual prime comparisons need not hold even on the trivial group.
These are rank losses for Gram pairings on finite lattices of columns.
They do not give an identification of the test with faithfulness of rational evaluation over a completed group ring.

## Argument

### Compression of the squared norm

Put \(X=B^*B\), let \(\pi\) be its kernel projection, and put \(T=X+\pi\).
Now \(T\) is injective and
\[
                            \mathrm t\log T=2\mathcal P_G(B).        \tag{8}
\]
Use left convolution on \(\ell^2(G)^n\), identifying a group-ring column with its coefficient vector.
For any finite columns \(v,w\), even with complex coefficients,
\[
              \|Bv\|_2^2+\|v-B^*w\|_2^2
                      \ge\langle Tv,v\rangle,                      \tag{9}
\]
since \(\pi B^*=0\).
In particular both input and output quadratic forms in each block are positive definite.
The trace gives the asserted values of \(\sum_i d_i\) and \(\sum_i r_i\) in (1) and (5).

Normalize the columns in block \(i\) by right multiplication by \(P_i^{-1/2}\).
They now form an orthonormal list of coefficient vectors.
Use a further unitary change of these columns so that the compression of \(T\) to their span is diagonal.
Write the resulting columns as \(u_{ij}\).
Apply the same changes to \(W_i\).
Inequality (9) on all column combinations and monotonicity of the ordinary determinant on positive definite matrices give
\[
    \log\frac{\det Q_i}{\det P_i}
       \ge\sum_j \log\langle T u_{ij},u_{ij}\rangle
       \ge\sum_j\langle(\log T)u_{ij},u_{ij}\rangle .                \tag{10}
\]
The first inequality uses that a positive matrix above the identity has all its eigenvalues at least one, after congruence by the inverse square root of the smaller matrix.
The second is scalar Jensen in the spectral measure, with the right side interpreted by integration.
For every bounded function \(f\) of \(T\) the sum over the list of the corresponding vector readings is
\[
         \sum_{i,j}\langle f(T)u_{ij},u_{ij}\rangle
              =\mathrm t\left(f(T)\sum_i V_iP_i^{-1}V_i^*\right)
              =c\,\mathrm t f(T).
\]
Here the first equality is cyclicity, since a column is its convolution applied to the identity vector.
Applying it to logarithms cut below and using monotone convergence proves the lower bound in (7).
It also proves the lower bound in (2) by using \(d_i\) copies of the single column block \((v_i,w_i)\) in (5).

### Factoring a finite measurement over the rationals

Choose an integer \(r>\|B\|_1\), where the norm sums the absolute values of all coefficients in all entries, and set
\[
          L=r^2,\qquad Y=B/r,\qquad y=Y^*Y=X/L .
\]
Then \(0\le y\le I\).
For \(N\ge1\) use the positive matrices
\[
                     A_j=\binom Nj y^j(I-y)^{N-j},
                          \qquad 0\le j\le N.                       \tag{11}
\]
Their sum is \(I_n\).
We need a decomposition of each \(A_j\) into columns \(v v^*\) with \(v\) over \(\mathbb QG\), and with \(v=B^* w\) over \(\mathbb QG\) when \(j\ge1\).

Write \(Y\) as the average of \(r\) signed group elements in single matrix positions, including zero terms as necessary, denoted \(U_l\).
One has
\[
       I-Y^*Y=\frac1r\sum_l
                   \big(I-U_l^*U_l+(U_l-Y)^*(U_l-Y)\big).
\]
Each first difference is a diagonal coordinate projection, and scaling any square by \(1/r\) is accomplished by taking \(r\) copies divided by \(r\) in the factors.
The same reasoning applies to \(I-YY^*\).
The matrices \(y\) and \(y(I-y)=Y^*(I-YY^*)Y\) have the required decompositions with every column divisible on the left by \(B^*\).
Remove the even powers in (11) by conjugation by \(y^{\lfloor j/2\rfloor}(I-y)^{\lfloor(N-j)/2\rfloor}\).
The remaining factor is \(I,y,I-y\) or \(y(I-y)\).
When \(j\ge2\) the conjugating matrix already contains a left factor \(B^*\).
When \(j=1\) it commutes past \(Y^*\) by replacing \(I-Y^*Y\) with \(I-YY^*\) on the other side.
Replicate for the binomial coefficient.
This proves the required factorization.

Discard zero columns and set \(w=0\) in the group of columns for \(j=0\).
Clearing a common denominator of all \(v,w\) gives the lists in (1) with \(c\) the square of the clearing factor.
Write \(i\in I_j\) for the columns obtained from \(A_j\).
Thus \(\sum_{i\in I_j} v_i v_i^*=c A_j\).

### What the zeroth outcome contributes

Use normalized spectral law for \(y\) on \([0,1]\), writing \(U\) for the corresponding random variable.
Conditionally on \(U\), take a binomial count \(J_N\) of size \(N\) with success probability \(U\).
We can use the same \(U\) for every \(N\).
By (11) and cyclicity,
\[
 \begin{split}
         p_j:=\mathbb P(J_N=j)&=\mathrm t(A_j)/n
                                       =\sum_{i\in I_j}d_i/(nc),\\
         \frac{\sum_{i\in I_j}e_i}{\sum_{i\in I_j}d_i}
                          &=L\,\mathbb E(U\mid J_N=j)+\mathbf1_{\{j=0\}}
                                  \quad(p_j>0).                     \tag{12}
 \end{split}
\]
Indeed the second square of the output is \(d_i\) for \(j=0\), and zero otherwise.

Apply concavity of \(\log\) in each nonempty group with weights proportional to the \(d_i\).
This gives
\[
           \frac{1}{nc}\sum_i d_i\log(e_i/d_i)
             \ \le\ \mathbb E\log Z_N,\qquad
           Z_N=L\,\mathbb E(U\mid J_N)+\mathbf1_{\{J_N=0\}} .
\]
The right side uses only the grouped data (12).
The conditional expectation converges to \(U\) in \(L^2\), since the mean square error is at most that of \(J_N/N\), bounded by \(1/(4N)\).
Moreover
\[
           \mathbb P(J_N=0,\ U>0)=
                  \mathbb E\big(\mathbf1_{\{U>0\}}(1-U)^N\big)
                          \longrightarrow0 .
\]
Thus \(Z_N\) tends in probability to \(LU+\mathbf1_{\{U=0\}}\), a strictly positive variable.
Since \(Z_N\le L+1\), cutting the logarithm below first and then removing the cut yields
\[
          \limsup_N\mathbb E\log Z_N
             \le\mathbb E\log(LU+\mathbf1_{\{U=0\}})
             =2\mathcal P_G(B)/n .
\]
This holds also for value \(-\infty\).
Together with (10) it proves convergence in (2), and also in the first infimum of (7) by the repeated blocks.
In (3) the restriction on the \(w_i\) is therefore optional.
Alternatively one can group the \(e_i,d_i\) in (3) by (12), replacing the individual exponents by the corresponding sums of input sizes.
The grouped inequalities just on the constructed sequence are already equivalent to the determinant bound for \(B\).

### Computing the prime weights

For an integral square \(T\) of nonzero determinant, row and column operations over \(\mathbb Z_p\) with invertible determinants preserve (6).
They change the image there at most by an invertible linear map.
Select a nonzero entry of least valuation, move it to the first position and eliminate its row and column using divisibility.
Iterating gives diagonal entries of valuations \(b_l\ge0\).
On one entry the reduction of the kernel at precision \(a\) has dimension one if \(b_l\ge a\), zero otherwise.
It follows that
\[
                        \sum_{a\ge1}\ell_{p,a}(T)=v_p(\det T).
\]
Applying integer factorization to (7) proves its last equality.
For the failure of an individual prime comparison take \(B=\operatorname{diag}(1,2)\) on the trivial group with single-column blocks \(v_\pm=(2,\pm2)^{\mathsf T}\), \(w_\pm=(2,\pm1)^{\mathsf T}\).
These satisfy (5) with \(c=1\) and \(B^*w_\pm=v_\pm\).
The input Gram entries are 8 and the outputs are 20.
The loss decreases at 2 in both blocks, while the combined ratio is \((20/8)^2>1\).
The trivial group satisfies \(D\) since the product of nonzero eigenvalues of an integral Gram matrix is a positive integer by the characteristic polynomial, with the empty product one.

All the tests in (3)–(7) involve finite rings of coefficients or ordinary integer arithmetic after clearing the rational denominators in (5).
Only finitely many group equalities and inequalities are needed for any given test.
This gives the enumeration assertion by listing finite words and integer coefficients.
Applying the characterization on every power gives the stated test for \(D^\infty\).
The [separation in C755](Yin_C_A0755_v1.md#statement) already shows that all-power stable finiteness alone cannot ensure (3).
The formula does not decide whether evaluation faithfulness on all powers suffices, or whether the inequality for two groups separately forces it for their product.

## Current assessment

[Selected decision](#decision-reviewed-integral-frames)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T02:32 |
| status | open |
| reason | I submit both exact infima, the integral certificates with and without a separate kernel term, the rank-loss test and its limitations. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All matrix sizes, integral frame formula, finite inequalities, completed-ring readings and all-power consequences. |
| argument | [Argument](#argument) | Compression, integral factorization, convergence including divergence at zero, prime weights, example and separation. |
| dependency | [C755](Yin_C_A0755_v1.md#decision-reviewed-hyperbolic-examples) | All-power stable finiteness need not imply the determinant bound, used only for the final separation. |

### Decision reviewed-integral-frames

| Field | Value |
| --- | --- |
| date | 2026-12-22T02:37 |
| status | proved |
| reason | Compression of the kernel-corrected square gives the lower bound. Integral measurements recover the spectral integral even at a kernel or an infinite logarithmic tail, and the Gram pairings give a finite sum of losses on reduction at each prime power. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All matrix sizes, integral frame formula, finite inequalities, completed-ring readings and all-power consequences. |
| argument | [Argument](#argument) | Compression, integral factorization, convergence including divergence at zero, prime weights, example and separation. |
| dependency | [C755](Yin_C_A0755_v1.md#decision-reviewed-hyperbolic-examples) | All-power stable finiteness need not imply the determinant bound, used only for the final separation. |
| review | [R1154](../audits/reviews/Yin_R_A1154_v1.md#finding) | Independent inspection of both infima, the convergence and rank-loss formulae, their scope and the separation input. |
