---
author: Yin
---

# Recovering the negative logarithmic integral from lower norms of a single list of integral rows

There are two ways to replace the negative part of the logarithmic determinant by operator norms.
The first uses inverse norms of a list of positive integral matrices of quadratic size in the number of copies.
Successive tests add one row to a rectangular matrix before taking its Gram matrix.
The second uses just one inverse norm per number of copies, over a fixed restricted wreath product.
Its matrix size is much larger.
In both constructions the row and column sums of absolute coefficients are bounded independently of the number of copies.

I obtained the estimates for Yin on 26 December 2026 UTC for torsion-free [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions).
The [single chain of C773](Yin_C_A0773_v1.md#closing-one-end-of-a-chain) recovers a logarithmic determinant from other logarithmic determinants.
Here the measurements are only spectral endpoints.
The chain length grows at the same time as the number of copies, and the number of free rows ranges across the singular distribution.

## Statement

Let \(A\in M_k(\mathbb ZG)\) for any discrete group \(G\), with \(k\ge1\) and \(\|A\|_{\ell^1}\le D\).
Use the left regular representation, group trace summed on matrix diagonals, singular measure \(\mu_A\) on the input side, and
\[
  \nu=\mu_A(\{0\}),\qquad L=\int_{(0,1]}\log(1/t)\,d\mu_A(t).
\]
Thus \(L\) omits zero and lies in \([0,\infty]\).
Use \(\log^+ x=\max(0,\log x)\) for \(x>0\).
Take
\[
        \Gamma=G*F(t,u,v),\qquad
        \Omega=\Gamma^{(\mathbb Z)}\rtimes\langle s\rangle ,
\]
where the three new letters are free, \(\Gamma\) is at site zero and \(s\) moves site \(j\) to \(j+1\).
Both groups are torsion-free for torsion-free \(G\), by free product normal form and projection to the infinite cyclic quotient.
The restricted direct sum preserves torsion-freeness by coordinates.

### A list and a single matrix

For every integer \(m\ge1\) put \(n=mk\).
There are explicitly constructed integral positive matrices \(G_{m,r}\) on \(\Gamma\), \(0\le r\le 2n+2\), of a common size \(b_m\le10 n^2\).
They increase by the Grams of successive rows.
Set
\[
 \begin{split}
       r_i&=\lfloor m\nu\rfloor+2+i,\qquad 1\le i\le n,\\
       D_i&=G_{m,r_i},\qquad
       B_m=\frac{1}{4m^2}\sum_{i=1}^{n}\log^+\|D_i^{-1}\|.
 \end{split}
\]
Every displayed inverse is bounded.
There is one integral square matrix \(T_m\) on \(\Omega\), of size \(n b_m^n\), with bounded inverse and
\[
       B_m\ \le\ \frac{1}{4m^2}\log^+\|T_m^{-1}\|
                \ \le\ B_m+\frac{\log n}{4m^2}.                   \tag{1}
\]
In each \(G_{m,r}\) and \(T_m\) every row and column has sum of absolute coefficients at most \((D^2+3)^2+1\).
The label set is fixed independently of \(m\).
In fact the only labels needed besides \(s\) are products of at most four letters from the support of \(A\), the three free letters and their inverses, including empty products and inverses of the original labels.

With \(C=32\),
\[
 \boxed{
 \lim_{m\to\infty} B_m
     =\lim_{m\to\infty}\frac{\log^+\|T_m^{-1}\|}{4m^2}=L,\qquad
 B_m\le(1+1/m)L+C\,k\,\frac{\log(2mk)}{m}.
 }                                                                  \tag{2}
\]
The limit is allowed to be infinite.
One may avoid specifying the nullity by using \(r_i=r_*+1+i\), where \(r_*\) is the smallest \(r\) with \(G_{m,r}\) boundedly invertible.
This uses a test of bounded invertibility and gives no decision procedure for that test.

Consequently the individual finiteness question of A0006 is equivalent to an upper bound \(O_A(m^2)\) for these logarithms of inverse norms of \(T_m\).
For a class with \(k,D\) fixed, a single bound \(C_{k,D} m^2\) is equivalent to a uniform lower bound for the omitted-zero logarithmic determinant.
The estimates also transfer explicit constants.
The same tests work with the sums for the quadratic-size matrices in place of the single logarithm.
The original size and coefficient constraint applies to \(A\), and the total coefficient sums of the test matrices can grow with \(m\).

## Argument

### The free rows and the chain

Use \(N=2n+2\), \(Y=(A^*A)^{\oplus m}\), and the \(N\)-by-\(n\) matrix with entries
\[
             W_{lj}=t^l u^j v t^{-l} u^{-j}
                            \quad (1\le l\le N,\ 1\le j\le n).
\]
Its entries generate a free group with this basis.
Indeed the prefixes \(t^l u^j\) before \(v\) are distinct, and the suffixes \(t^{-l}u^{-j}\) after \(v\) are also distinct.
In a reduced word in these entries any change of sign leaves a nonidentity word in \(t,u\) between consecutive occurrences of \(v^{\pm1}\).
At equal signs the occurrences can at most combine into a power of one sign.
Thus an occurrence survives.
The subgroup they generate is free from \(G\) by free product normal form.
Write \(W_r\) for the first \(r\) rows.
We have \(\|W_r\|\le\sqrt{Nn}\) by the triangle and Cauchy–Schwarz inequalities.

For \(x_1,\ldots,x_m\) of width \(n\), set \(x_{m+1}=0\).
The initial rectangular map has outputs
\[
                Y x_j-x_{j+1}\quad(1\le j\le m),
                         \qquad W_r x_1 .                           \tag{3}
\]
Write \(\sigma_r\) for its lower norm, the infimum of output norms on unit inputs.
It is positive exactly when its Gram matrix is boundedly invertible.
Put \(r_0'\) equal to the first \(r\) with \(\sigma_r>0\).
Then
\[
              m\nu\le r_0'\le\lfloor m\nu\rfloor+1 .             \tag{4}
\]
For \(r<m\nu\), the kernel of \(Y\) meets that of \(W_r\) in positive dimension by the rank bound on \(r\) rows.
Use such an \(x_1\) and set the other coordinates to zero.

For \(r>m\nu\) apply [C397 (2)](Yin_C_A0397_v1.md#statement) to the pencil with output \((Yx,W_r x)^{\mathsf T}\).
The constant coefficient is \(Y\) in the top block.
On any nonzero scalar input subspace \(V\), the coefficient images of the free letters span all \(r\) bottom rows since at least one coordinate functional is nonzero there.
Together with the top contribution they have rank at least \(\dim V-m\nu+r>\dim V\).
Thus the pencil is bounded below.
The same conclusion holds with \(Y^m\) in place of \(Y\), since the latter is positive with the same kernel.
If unit input tuples in (3) had outputs tending to zero, then \(x_j-Y^{j-1}x_1\to0\) for all \(j\) at this fixed \(m\), and \(Y^m x_1,W_r x_1\to0\).
This forces \(x_1\to0\), hence all inputs tend to zero.
Thus (4) follows.

### Measuring a positive singular quantile

Define the decreasing function
\[
 b(v)=\inf\{t\ge0:\mu_A((0,e^{-t}))\le v\},\qquad v>0 .
\]
This notation with a real argument is independent of the integer matrix size \(b_m\).
The infimum is finite by normality and is attained by right continuity.
For \(t\ge0\), \(b(v)>t\) exactly when the mass in this formula is greater than \(v\).
Consequently \(b(v)=0\) for \(v\ge k\), and \(\int_0^k b(v)\,dv=L\) by integrating those indicators in both orders.

Both choices of \(r_i\) in the statement satisfy
\[
             m\nu+1+i\le r_i\le m\nu+2+i
\]
by (4), for the second using \(r_0'\) until the sparse realization is verified.
Let \(\delta=1/(m+1)\), \(v_i=(i-\delta)/m\).
We prove
\[
  2m\, b((i+2)/m)\ \le\ \log^+(\sigma_{r_i}^{-1})\
                  \le\ 2m\,b(v_i)+C\log(2n) .                      \tag{5}
\]
We give coarse explicit bounds for the polynomial factors.

For \(0\le t<b((i+2)/m)\), the spectral space of \(Y\) below \(e^{-2t}\), including the kernel, has trace greater than \(m\nu+i+2\).
It meets \(\ker W_{r_i}\) in positive dimension.
Take a unit \(x_1\) there and \(x_j=Y^{j-1}x_1\).
The input norm is at least one, and the only possibly nonzero output is \(Y^m x_1\), of norm at most \(e^{-2mt}\).
This gives the lower bound of (5), which is automatic for \(b((i+2)/m)=0\).

For the upper bound put \(s_0=e^{-b(v_i)}\) and \(\pi=\mathbf1_{[0,s_0^2)}(Y)\).
Then \(\mathrm t(\pi)\le m\nu+i-\delta\) while \(r_i-1\ge m\nu+i\).
By [the free lower norm estimate C773 (3)](Yin_C_A0773_v1.md#a-lower-norm-estimate-using-free-letters),
\[
        \|W_{r_i}\pi x\|\ge
       \left(\sqrt{r_i-1}-\sqrt{\mathrm t(\pi)}\right)\|\pi x\|
                      \ge\frac{\delta}{2\sqrt N}\|\pi x\| .
\]
The bound persists in the bigger group by restriction to right cosets.
Let \(\epsilon\) be the output norm in (3).
Solve backwards on \(1-\pi\), where \(Y^{-1}\) on this subspace has norm at most \(s_0^{-2}\).
For every \(j\) this gives
\[
                \|(1-\pi)x_j\|\le m s_0^{-2m}\epsilon .
\]
On the first low component we get
\[
             \|\pi x_1\|\le 2\sqrt N\,\delta^{-1}
                  (1+\sqrt{Nn}\,m s_0^{-2m})\epsilon .
\]
On \(\pi\), \(Y\) is a contraction, so solving forwards gives
\(\|\pi x_j\|\le\|\pi x_1\|+m\epsilon\).
Put \(x=2n\), so \(N\le x^2,\ m,\delta^{-1}\le x\).
The bound on the first low component is at most \(4x^5 s_0^{-2m}\epsilon\le x^7s_0^{-2m}\epsilon\).
Thus the whole input tuple has norm at most \(x^9 s_0^{-2m}\epsilon\) by summing the component bounds.
This gives (5) without a factor exponential in \(m\) involving \(\|A\|\).

### Keeping a fixed label set

We replace \(W_r\) in (3) by equations with short labels, using the same variables even when \(r=0\).
For \(1\le j\le n\), write \(c_{0j}=(x_1)_j\).
Use further variables \(c_{hj}\) for \(1\le h\le j\), and \(z_{lj},a_{lj}\) for \(1\le l\le N,\ 1\le j\le n\).
Put \(z_{0j}=c_{jj}\), \(a_{l,n+1}=0\).
Keep the \(m\) block differences of (3) and include all differences in (6) among the output rows.
\[
       c_{hj}-u^{-1}c_{h-1,j},\qquad
       z_{lj}-t^{-1}z_{l-1,j},\qquad
       a_{lj}-v z_{lj}-u a_{l,j+1}.                                \tag{6}
\]
Finally take the rows \(a_{l1}\) for \(l\le r\).
Call the resulting matrix \(F_r\) and set \(G_{m,r}=F_r^*F_r\).
The input size is
\[
             b_m=mn+n(n+1)/2+2nN\le10 n^2 .
\]
Each row and column of \(F_r\) has sum of absolute coefficients at most \(D^2+3\), since the row and column sums of \(A^*A\) are at most \(D^2\).
A coordinate \(z_{lj}\) occurs at most in its own equation, the next equation of its chain and one equation for \(a\).
An \(a\) coordinate occurs at most twice, counting the last output selection.
The other added coordinates occur at most twice.
This proves the coefficient assertion for the Gram by multiplying the row and column bounds.
The labels of \(F_r\) have length at most two in the indicated alphabet without \(s\).

With the differences (6) zero we have
\[
       a_{l1}=\sum_{j=1}^n u^{j-1}v t^{-l} u^{-j}(x_1)_j ,
            \qquad t^l u a_{l1}=(W x_1)_l .
\]
Thus the low endpoint \(\widetilde\sigma_r\) of \(|F_r|\) is at most \(\sigma_r\) by using exact lifts and comparing input norms.
Conversely the equations (6) determine the auxiliary variables from \(x_1\) and their output errors by an operator of norm at most a polynomial in \(2n\).
Indeed each of the three stages is a collection of separate recursions of length at most \(N\) with unitary coefficients.
The inverse of each corresponding difference matrix is a sum of at most \(N\) powers of a contractive shift, and the intervening copying or selection maps have norm at most one.
Hence if \(\widetilde\epsilon\) is the norm of the full output, the change to the tuple of auxiliary variables on setting (6) to zero is at most \(x^9\widetilde\epsilon\).
Indeed the three successive changes are bounded in norm by \(N,2N^2,3N^3\) times \(\widetilde\epsilon\) respectively and \(6x^6\le x^9\).
The original chain input consequently has output in (3) of norm at most \((1+x^9)\widetilde\epsilon\), and the exact tuple of auxiliary variables has norm at most \(x^9\|x_1\|\) by the same recursion.
These bounds yield
\[
       \widetilde\sigma_r\ge
          \frac{\min(1,\sigma_r)}{x^{22}},\qquad
       (1+x^9)^2+x^9\le x^{22}.
\]
Thus \(r_*=r_0'\), and (5) holds also for \(\widetilde\sigma\) since \(9+22\le32\).
The added Gram for the next row is positive.

### Summing the measurements

For the selected rows, \(\log^+\|D_i^{-1}\|=2\log^+(\widetilde\sigma_{r_i}^{-1})\).
Summing (5) and using monotonicity of \(b\) gives
\[
 \int_{3/m}^{\infty} b(v)\,dv
       \le\frac1m\sum_{i=1}^{n}b((i+2)/m)
       \le B_m\le\frac1m\sum_{i=1}^{n}b(v_i)
                              +C k\frac{\log(2n)}m .                \tag{7}
\]
For the lower integral use intervals starting at the displayed sampling points and \(b=0\) after \(k\).
On each interval from \((i-1)/m\) to \(v_i\) the function is at least \(b(v_i)\), with length \((1-\delta)/m\).
Thus the last sum with its factor \(1/m\) is at most \(L/(1-\delta)=(1+1/m)L\).
The lower integral tends to \(L\) even if it is infinite.
This proves the assertions on \(B_m\).

### Combining the norms on different sites

Use an \(n\)-block upper bidiagonal matrix \(T_m\) with block width \(b_m^n\).
On its \(i\)-th diagonal use \(D_i\) at site zero acting on the \(i\)-th matrix factor of \((\mathbb C^{b_m})^{\otimes n}\), with identities on the others.
Denote this block by \(K_i\).
Take \(-s I\) in each block immediately above the diagonal.
This gives the stated size, labels and row and column sums.
Each \(K_i\) is boundedly invertible, so the whole finite triangular matrix is boundedly invertible.

For \(i\le j\) the inverse block in position \(i,j\) equals
\[
           K_i^{-1}(s I)K_{i+1}^{-1}(s I)\cdots(s I)K_j^{-1},
\]
using just \(K_i^{-1}\) for \(i=j\).
Move the group letters \(s\) to the right.
The successive factors before the final unitary now act on distinct sites \(0,\ldots,j-i\) and distinct matrix factors.
Their product has norm exactly \(\prod_{l=i}^j\|D_l^{-1}\|\), by the tensor product of regular representations on those sites and the right coset decomposition of the ambient group.
The tensor norm identity follows by using elementary tensors of nearly maximizing unit vectors for the lower bound and multiplying the individual bounds for the upper bound.

Since the \(D_i\) increase, the numbers \(\|D_i^{-1}\|\) decrease weakly.
The largest product on a consecutive interval, also allowing the empty product one, is therefore \(\prod_i\max(1,\|D_i^{-1}\|)\).
The norm of a block matrix dominates every block norm and is at most \(n\) times the largest block norm by Cauchy–Schwarz.
With the positive part of the logarithm these two comparisons prove (1).
Together with (7) this proves (2).

Finally the positive logarithmic integral of \(A\) lies between zero and \(k\log\max(1,D)\) by the norm bound.
Subtracting \(L\) gives the omitted-zero logarithm.
This proves the individual and uniform equivalences, including the zero matrix.
For example a bound \(\log^+\|T_m^{-1}\|\le C_{k,D}m^2\) for all \(m\) gives the lower bound \(-C_{k,D}/4\).
Conversely an original lower bound \(-B\) gives \(L\le B+k\log\max(1,D)\).
Inserting this upper bound in (1)–(2) gives an explicit quadratic bound since \(\log(2mk)/m\le\log(2k)+1\).

## Current assessment

[Selected decision](#decision-reviewed-inverse-norm-limit)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-26T18:30 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two explicit families of integral matrices, bounds on labels, sizes and coefficients, the alternative starting row, estimates (1)–(2), and uniform and individual equivalences. |
| argument | [Argument](#argument) | Free rows, the strict starting test, both endpoint estimates (5), fixed labels and polynomial losses in (6), the quantile sum and the wreath product construction. |
| dependency | [C397](Yin_C_A0397_v1.md#decision-reviewed-strict-free-rank) | Sufficient condition for bounded below on the augmented pencil with a separate free letter in each position. |
| dependency | [C773](Yin_C_A0773_v1.md#decision-reviewed-invertible-limit) | Free lower norm bound on a projection, and the initial chain construction being adapted. |

### Decision reviewed-inverse-norm-limit

| Field | Value |
| --- | --- |
| date | 2026-12-26T18:34 |
| status | proved |
| reason | I accept the proof of the exact limit in both constructions, including the alternative index from the first boundedly invertible Gram matrix.
The row and column budgets are uniform for the measured matrices, while their sizes grow.
A quadratic estimate for the final inverse norms in logarithmic scale remains to be proved or disproved. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two explicit families of integral matrices, bounds on labels, sizes and coefficients, the alternative starting row, estimates (1)–(2), and uniform and individual equivalences. |
| argument | [Argument](#argument) | Free rows, the strict starting test, both endpoint estimates (5), fixed labels and polynomial losses in (6), the quantile sum and the wreath product construction. |
| dependency | [C397](Yin_C_A0397_v1.md#decision-reviewed-strict-free-rank) | Sufficient condition for bounded below on the augmented pencil with a separate free letter in each position. |
| dependency | [C773](Yin_C_A0773_v1.md#decision-reviewed-invertible-limit) | Free lower norm bound on a projection, and the initial chain construction being adapted. |
| review | [R1956](../audits/reviews/Yin_R_A1956_v1.md#finding) | Independent checks of the free row test, both quantile estimates, the sparse realization and constants and the final product on independent sites. |
