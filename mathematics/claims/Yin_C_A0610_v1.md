---
author: Yin
---

# A sharp bound on composite moduli for balanced weighted intersections

The main researcher for Yin developed this deduction on 14 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [S25](../strategies/Yin_S_A0025.md#a-common-row-at-several-moduli).
The [projective calculation of C609](Yin_C_A0609_v1.md#statement) uses the precise type lists of Mghirbi and Douglas.
Here we allow arbitrary type lists with letter frequencies comparable to the inverse square root of the alphabet size.
We use the strict squared-turn condition from [Mghirbi and Douglas, arXiv v1, §8](../audits/literature/MD26/Yin_U001.md#type-incidence-and-squared-turn-matrix).
For two such lists, near coverage of all pairs forces each real incidence rank to be close to the entire alphabet size.
A count of the image of the weighted product modulo an integer then limits the modulus, including when some of the weights are zero divisors.

## Statement

Let \(T\) be an alphabet of size \(m\) with a fixed-point-free involution \(t\mapsto\bar t\).
On each of two finite lists of subsets of \(T\) put a probability distribution with positive weights.
Let \(A,B\) be independent samples from the respective lists.
Denote by \(X_A,X_B\) their zero-one incidence matrices, with a row for each list position and a column for each letter.
For either sample \(S=A,B\) write
\[
      \pi_t=\Pr(t\in S),\qquad j_{tu}=\Pr(t,u\in S),\qquad
      M_{\bar t,u}=\mathbf1_{u\ne t}\,j_{tu}^2/\pi_t^2 .
\]
For fixed constants \(0<c\le C\) require on each side
\[
           c/\sqrt m\le\pi_t=\pi_{\bar t}\le C/\sqrt m,\qquad
                            \rho(M)<1 .                                \tag{1}
\]
The two distributions may differ.
There is no uniform gap assumption on the spectral radius.

Fix constants \(D,H_0>0\).
If
\[
                        \Pr(A\cap B=\varnothing)\le D/\sqrt m ,
\]
then on each side
\[
               \operatorname{rank}_{\mathbb R}X_S=m-O(\sqrt m).          \tag{2}
\]
More precisely there are \(m-O(m^{7/8})\) independent rows each of size at most \(\sqrt m(1+m^{-1/16})\), where size counts the letters in the row.

Now let \(n\ge2\) be any integer and let \(a_t\) be arbitrary coefficients in \(\mathbb Z/n\mathbb Z\).
Define
\[
       W=X_A\operatorname{diag}(a_t)X_B^{\mathsf T}\bmod n,\qquad
       L_{A,B}=\sum_{t\in A\cap B}a_t\bmod n .
\]
Suppose \(W\) factors through \(h\) columns over this ring, so \(W=UV\) with \(U\) of width \(h\), and
\[
             h\le H_0\sqrt m,\qquad
              \mathbb E\log\gcd(n,L_{A,B})\le D\,(\log n)/\sqrt m .      \tag{3}
\]
Use any representatives for the gcd and take \(\gcd(n,0)=n\).
Then
\[
                          n\le\sqrt m\big(1+O(m^{-1/16})\big).          \tag{4}
\]
The constants and starting size in these asymptotic statements depend only on \(c,C,D,H_0\).
For instance (3) allows arbitrary nonunit entries on a set of pair probability \(O(1/\sqrt m)\) if all others are units.
There is no symmetry requirement on the \(a_t\).
The leading constant in (4) is attained in the limit even with all \(a_t=1\), every entry a unit and \(h=2\).

An application to [the signed products in C605](Yin_C_A0605_v1.md#application-to-signed-cancellations-and-limits) concerns identities of the form
\[
                   W=\alpha\beta^{\mathsf T}+u e_i e_j^{\mathsf T} ,
                                                                         \tag{5}
\]
including \(u=0\).
If (1) and the gcd bound in (3) hold, changing inverse-symmetric weights to obtain (5) at different pairwise coprime moduli on the same lists with the same exceptional position cannot yield a product modulus larger than (4), provided (3) holds for the combined entries.
In particular, suppose all \(\alpha\)-entries are units modulo the product, the lists record individual vertices, and the group labels on the first list are distinct.
For unbounded product modulus the sum of the cardinalities of the actual left supports for the separate moduli is at least \((1-o(1))n^2\) under these hypotheses with \(m\to\infty\).
Thus the small-cost requirement [C605 (3)](Yin_C_A0605_v1.md#a-common-row) fails there.
This argument imposes no lower bound on the number of distinct group labels without a condition on coincidences.
The sharpness example concerns the incidence inequality alone, without a graph existence or group-ring claim.

## Argument

### Concentration of the weighted covariance

For one side put \(z_t=\sqrt{\pi_t}\),
\[
         C_0=(j_{tu}/\sqrt{\pi_t\pi_u})_{tu},\qquad
         K=C_0-zz^{\mathsf T}.
\]
Thus \(C_0\) is the Gram matrix of the normalized indicator variables and has rank equal to that of the incidence matrix.
Positive weights on all types ensure this last equality.
The covariance \(K\) is positive semidefinite with \(K_{tt}=1-\pi_t\).

By the [calculation of C605 (9)](Yin_C_A0605_v1.md#proof-of-the-frequency-bound), there are \(w_t\in(0,1)\) with \(w_t+w_{\bar t}=1\) and for every nonzero real vector \(b\),
\[
       b^{\mathsf T} C_0^{\circ 2} b < \sum_t b_t^2/w_t ,
\]
where the square is entrywise.
Indeed, for reversal \(R\) and \(F=C_0^{\circ2}-I\), the nonnegative \(RF\) is similar to \(M\).
The positive vector \(f=(I-RF)^{-1}\mathbf1\) satisfies \(Ff=Rf-\mathbf1\).
Bounding the cross terms by \(2b_t b_u\le b_t^2 f_u/f_t+b_u^2 f_t/f_u\) gives the assertion for \(w_t=f_t/(f_t+f_{\bar t})\).
Use \(b_t=\pi_t w_t\).
Write \(s=\sum_t\pi_t^2\), so \(\sum_t b_t\pi_t=s/2\).
In
\[
       C_0^{\circ2}=\pi\pi^{\mathsf T}
              +2\operatorname{diag}(z)K\operatorname{diag}(z)
              +K^{\circ2}
\]
the middle term is positive semidefinite.
For the diagonal contribution of the last term the pairing gives
\[
        \sum_t b_t^2(1-\pi_t)^2
            =\tfrac14\sum_t\pi_t^2(1-\pi_t)^2
                      +\sum_t\pi_t^2(1-\pi_t)^2(w_t-1/2)^2 .
\]
Consequently
\[
 \begin{split}
 \sum_t\pi_t^2(1-\pi_t)^2(w_t-1/2)^2
      +\sum_{t\ne u}b_t b_u K_{tu}^2
       &< \frac{s}{2}-\frac{s^2}{4}
                     -\frac14\sum_t\pi_t^2(1-\pi_t)^2 .                \tag{6}
 \end{split}
\]
Both terms on the left are nonnegative.

For each side (6) gives \(s\le1+2C/\sqrt m\) for large \(m\), using \((1-\pi_t)^2\ge1-2C/\sqrt m\).
Restore the two subscripts on the frequencies and write
\[
        1-D/\sqrt m\le\Pr(A\cap B\ne\varnothing)
         \le\sum_t\pi_{A,t}\pi_{B,t}\le\sqrt{s_A s_B}.
\]
The upper bounds on \(s_A,s_B\) imply \(s=1+O(m^{-1/2})\) on each side.
Thus the right side of (6) is \(O(m^{-1/2})\).

Put \(T_0=\{t:w_t\ge1/4\}\) for the side presently under consideration.
The lower bound on \(\pi_t\) in (1), and \(1-\pi_t\ge1/2\) for large \(m\), give
\[
           |T\setminus T_0|=O(\sqrt m),\qquad
                \|K_{T_0}-I\|_{\mathrm F}^2=O(\sqrt m),                \tag{7}
\]
where \(K_{T_0}\) is the principal submatrix and \(\mathrm F\) denotes the Frobenius norm.
Indeed each excluded letter contributes at least a constant times \(1/m\) in the first sum of (6).
In the second sum restricted to \(T_0\) the coefficients \(b_t b_u\) are at least \(c^2/(16m)\), while the squared diagonal errors sum to at most \(s\).
All but \(O(\sqrt m)\) eigenvalues of \(K_{T_0}\) are at least \(1/2\).
The Gram matrix on these columns dominates \(K_{T_0}\), proving (2).

### Selecting rows by size

The mean size of \(S\) is at most \(\sqrt{ms}\le\sqrt m+O(1)\).
For the portion in \(T_0\),
\[
       \operatorname{Var}|S\cap T_0|
          = z_{T_0}^{\mathsf T}K_{T_0}z_{T_0}
          \le (1+\|K_{T_0}-I\|_{\mathrm F})
                          \sum_{t\in T_0}\pi_t=O(m^{3/4}).
\]
The remaining portion has expectation \(O(1)\) by (1) and (7), and size at most \(O(\sqrt m)\).
Its second moment is \(O(\sqrt m)\).
The inequality \((x+y)^2\le2x^2+2y^2\) on the centered counts therefore gives \(\operatorname{Var}|S|=O(m^{3/4})\).

Call a row large if its size exceeds \(\sqrt m(1+m^{-1/16})\).
The gap to the mean is at least \(m^{7/16}/2\) for large \(m\).
The probability of a large row is \(O(m^{-1/8})\) by the variance estimate.
Its contribution to the mean size is \(O(m^{3/8})\), since on this event the positive deviation is bounded by the square of the deviation divided by the gap.

Restrict to the columns \(T_0\) and let \(P_0\) be the orthogonal projection onto the kernel of all rows that are not large, with columns normalized by \(1/\sqrt{\pi_t}\).
Taking the trace of the compressed Gram matrix gives
\[
  \operatorname{Tr}\big(P_0(C_0)_{T_0}P_0\big)
           \le\mathbb E\left[\mathbf1_{\{S\ {\rm large}\}}
                           \sum_{t\in S\cap T_0}\pi_t^{-1}\right]
           =O(m^{7/8})
\]
by (1).
But the same trace is at least
\((\operatorname{rank}P_0-O(\sqrt m))/2\) by (7), since the exceptional spectral projection has rank \(O(\sqrt m)\).
It follows that \(\operatorname{rank}P_0=O(m^{7/8})\).
Rescaling the nonzero columns back does not affect the rank, which proves the row assertion.

### Image counts for the composite modulus

Assume (3).
The empty-intersection probability is at most \(D/\sqrt m\) since the zero entry contributes \(\log n\).
Thus the preceding estimates hold.
For \(d_t=\gcd(n,a_t)\) we have
\[
       \log n-\log\gcd(n,L_{A,B})
                   \le\sum_{t\in A\cap B}(\log n-\log d_t).
\]
Indeed the additive order of a sum divides the product of those of the terms.
Taking expectations and using \(\sum_t\pi_{A,t}\pi_{B,t}\le1+O(m^{-1/2})\) gives
\[
       \sum_t\pi_{A,t}\pi_{B,t}\log d_t
                         \le O(m^{-1/2})\log n,\qquad
                   \sum_t\log d_t\le O(\sqrt m)\log n                  \tag{8}
\]
by the lower frequency bound on both sides.

On each side choose \(r_S=m-O(m^{7/8})\) independent rows of size at most
\(L=\sqrt m(1+m^{-1/16})\) and take a nonzero minor \(\Delta_S\) of order \(r_S\) on them.
By [Hadamard's inequality](../literature/pdf/Mec19.pdf#page=58),
\[
                  |\Delta_S|\le L^{r_S/2}.
\]
This follows also by orthogonalizing the rows, which does not increase their lengths.

For an integral square matrix of nonzero determinant \(\Delta\), the cokernel after reduction modulo \(n\) has at most \(|\Delta|\) elements.
Indeed it is a quotient of the integral cokernel, whose order is \(|\Delta|\).
For the latter equality, integer row operations by the Euclidean algorithm reduce the first column to its gcd followed by zeros.
Induction in the remaining square block gives an upper triangular matrix without changing the order or the absolute determinant.
Representing cosets from the last coordinate up gives the product of the absolute diagonal entries.

It follows by restricting inputs and projecting outputs to the minor that the image of \(X_B^{\mathsf T}\) modulo \(n\) has cardinality at least \(n^{r_B}/|\Delta_B|\).
Similarly \(X_A\) has image size at least \(n^{r_A}/|\Delta_A|\), and thus kernel size at most \(n^{m-r_A}|\Delta_A|\).
The diagonal map in between has kernel size \(\prod_t d_t\).
Each map shrinks the cardinality of a subgroup by at most the size of its kernel.
Since the final image has size at most \(n^h\), we have the integral estimate
\[
                   n^{r_A+r_B-m-h}\le
                            |\Delta_A\Delta_B|\prod_t d_t .             \tag{9}
\]
This counts images at the full modulus even when different primes divide different coefficients.

Taking logarithms and using (8) gives
\[
              \big(m-O(m^{7/8})\big)\log n\le m\log L .
\]
Thus
\(\log n\le \tfrac12\log m+O(m^{-1/16}+m^{-1/8}\log m)
=\tfrac12\log m+O(m^{-1/16})\).
Exponentiation proves (4).

### Sharpness for two columns

Take any sufficiently large odd prime \(q\), and use the points of the projective plane over \(\mathbb F_q\) together with one extra letter \(e\).
Thus \(v=q^2+q+1\) is the number of ordinary points and \(m=v+1\) is even.
Pair \(e\) with one particular point \(x\) and pair the remaining points arbitrarily.
On each side choose a uniform line and, independently, include \(e\) with probability \(\lambda=(q+1)/v\).
All frequencies equal \(\lambda\), since every ordinary point lies on \(q+1\) lines among \(v\).
These counts follow from one- and two-dimensional subspaces of \(\mathbb F_q^3\).
For two distinct ordinary letters the conditional probability of the second given the first is \(1/(q+1)\), since they determine a unique line.
Between an ordinary letter and \(e\) the conditional probability in either direction is \(\lambda\).

For the matrix \(M\) of (1) use a vector \(u\) equal to two at \(x\) and one elsewhere.
At \(x\) we have \((Mu)_x=(v+1)\lambda^2<2\) for large \(q\).
Every other row has
\[
                           (Mu)_i\le v/(q+1)^2+\lambda^2<1
\]
for large \(q\), since \(1-v/(q+1)^2=q/(q+1)^2\).
Thus scaling by \(u\) yields maximum row sum strictly below one, proving strictness.
All hypotheses on frequencies hold, for example with \(c=1/2,C=2\).

Take \(n=q\) and all weights one.
Two ordinary lines meet in one point, or \(q+1\) points if equal.
Modulo \(q\), the intersection matrix is therefore the all-ones matrix plus the outer product of the two extra-letter indicators.
Every entry is one or two and hence a unit.
This gives (3) with \(h=2\), and \(q/\sqrt m\to1\).

### Application to a common row

For pairwise coprime moduli the entrywise Chinese remainder identity gives one set of letter weights and one identity (5) at their product, provided the same exceptional position is used.
The exceptional coefficient may be zero on some components.
This matrix factors through two columns, and the hypothesis on its gcd average is at the product modulus.
The [signed pairing in C609](Yin_C_A0609_v1.md#why-these-are-the-relevant-factorizations) uses inverse symmetry of the letter weights to obtain the products in the group ring.
The proof of (4) itself does not use this symmetry.

If each left coefficient \(\alpha_i\) is a unit and the vertices have distinct group labels, the signed sum defining each left factor has a nonzero coefficient at each such label.
By (2) there are at least \(m-O(\sqrt m)\) vertices on the first side.
The sum of the cardinalities in the statement is therefore at least \(m-O(\sqrt m)\), which by (4) is at least \((1-o(1))n^2\).
This gives the claimed obstruction to the small-cost test, at the exact scope of the type and label assumptions.

## Current assessment

[Selected decision](#decision-reviewed-balanced-composite)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-14T13:27 |
| status | open |
| reason | Near coverage controls the off-diagonal covariance at regular frequencies. This supplies sufficiently many short rows for the image count. The sharp leading constant and the application await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Real rank and row selection, composite bound and leading constant, and the application under the stated vertex and unit conditions. |
| argument | [Argument](#argument) | Whole proof including (6)–(9), the composite image count, the projective example and the support estimate. |
| dependency | [C605](Yin_C_A0605_v1.md#proof-of-the-frequency-bound) | The weighted squared-turn inequality (9), rederived before (6), and [the common-row cost test](Yin_C_A0605_v1.md#a-common-row). |
| support | [MD26](../audits/literature/MD26/Yin_U001.md#type-incidence-and-squared-turn-matrix) | ArXiv v1, §8, pp. 32–33, the real rank test and the convention on types and inverse letters. |
| support | [Mec19](../literature/pdf/Mec19.pdf#page=58) | Hadamard's inequality preceding Theorem 6.14, for the bound on minors, as [checked for C584](../audits/reviews/Yin_R_A0530_v1.md#finding). |
| support | [C609](Yin_C_A0609_v1.md#why-these-are-the-relevant-factorizations) | Inverse-symmetric weights in the application to signed cancellations. |

### Decision reviewed-balanced-composite

| Field | Value |
| --- | --- |
| date | 2026-12-14T13:54 |
| status | proved |
| reason | The covariance estimates provide independent short rows on both sides. Counting the image modulo the full composite modulus gives the leading constant, attained by the stated incidence example. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Real rank and row selection, composite bound and leading constant, and the application under the stated vertex and unit conditions. |
| argument | [Argument](#argument) | Whole proof including (6)–(9), the composite image count, the projective example and the support estimate. |
| dependency | [C605](Yin_C_A0605_v1.md#proof-of-the-frequency-bound) | The weighted squared-turn inequality (9), rederived before (6), and [the common-row cost test](Yin_C_A0605_v1.md#a-common-row). |
| support | [MD26](../audits/literature/MD26/Yin_U001.md#type-incidence-and-squared-turn-matrix) | ArXiv v1, §8, pp. 32–33, the real rank test and the convention on types and inverse letters. |
| support | [Mec19](../literature/pdf/Mec19.pdf#page=58) | Hadamard's inequality preceding Theorem 6.14, for the bound on minors, as [checked for C584](../audits/reviews/Yin_R_A0530_v1.md#finding). |
| support | [C609](Yin_C_A0609_v1.md#why-these-are-the-relevant-factorizations) | Inverse-symmetric weights in the application to signed cancellations. |
| review | [Independent finding R560](../audits/reviews/Yin_R_A0560_v1.md#finding) | Whole proof of (1)–(9), including the probability estimates, divisibility, sharpness and the separate coverage hypotheses on the application. |
