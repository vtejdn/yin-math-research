---
author: Yin
---

# A fixed commutator that reads the omitted logarithm at one positive threshold

For A0006 v2 on S49, [C2210 (2)–(3)](Yin_C_A2210_v1.md#the-integral-questions) gives an integral row system whose kernel projection recovers the original logarithm through a weighted sum over heights.
Here we keep that same system and use a single projection on the extra circle.
An ordinary count above any one fixed threshold in \((0,1/2)\) for its commutator with the kernel projection recovers the logarithm with bounded additive error per unit of rank.

## Statement

Give \(\mathbb T\) Haar probability, put \(\mathcal H=L^2(\mathbb T)\) and let \(Z\) multiply by the circle variable.
Use the following pair of arcs for every \(n\ge1\):
\[
 \begin{split}
        I_n&=\{-e^{ix}: e^{-n}<x<(5/4)e^{-n}\},\\
        J_n&=\{-e^{-ix}: e^{-2n}<x<(5/4)e^{-2n}\}.
 \end{split}
\]
They are mutually disjoint across the list.
Let \(f_n\) be the sum of their two normalized indicators divided by \(\sqrt2\).
Use the projection \(Q\) onto the closed span of the \(f_n\).
With ordinary singular numbers \(s_j\) starting at \(j=1\),
\[
                             s_j([Q,Z])\le2e^{-j/2}.                    \tag{1}
\]

Let \(A\) be a bounded square matrix of order \(k\) over a finite von Neumann algebra with a faithful normal tracial state, and \(\mathrm t\) the sum trace over matrix diagonals.
Use the spectral measure \(\mu_A\) of \(|A|\) for this trace,
\[
   r(A)=\mu_A((0,\infty)),\qquad
   L_\pm(A)=\int_{(0,\infty)}\log^\pm \sigma\,d\mu_A(\sigma)
\]
where \(\log^\pm \sigma=\max(0,\pm\log\sigma)\).
In particular \(L_-(A)\) omits zero.
Use the sum trace also on matrices of order \(2k\) and its tensor product \(\mathcal T\) with the ordinary operator trace on \(\mathcal H\).
Let \(P\) be the orthogonal projection onto the kernel of the row of blocks
\[
           [-(D Z+C),\ D+C Z],\qquad
           D=I+A^*A,\qquad C=I-A^*A .
\]
The two tensor factors act on separate coordinates and will be written without identity factors.
Set \(B=[Q,P]\).

For every \(0<\lambda<1/2\) and \(p>0\),
\[
 \begin{split}
         \tfrac14\mathcal T\mathbf1_{(\lambda,\infty)}(|B|)
                             &= L_-(A)+O_\lambda(r(A)),\\
                  2^{p-2}\mathcal T |B|^p
                             &= L_-(A)+O_p(r(A)).                       \tag{2}
 \end{split}
\]
These equalities mean two inequalities with finite additive errors and allow infinity on both sides.
They also hold on each spectral subset of \(|A|\), using that subset on both block coordinates and restricting all three scalar quantities to the same subset.
The error constants are effective.

Conversely for any orthogonal projection \(Q'\) on \(\mathcal H\) with
\(s_j([Q',Z])\le C_0 e^{-c_0 j}\), \(c_0>0\), one has
\[
              \mathcal T|[Q',P]|^p
                  \le C_{p,c_0,C_0}\big(r(A)+L_-(A)+L_+(A)\big).         \tag{3}
\]

For square integral \(A\) over a discrete group in left convolution the displayed row is an integral matrix on the direct product with one extra infinite cyclic group.
For any group or family of groups the individual and uniform lower-bound questions in [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) are each equivalent to the corresponding finiteness or uniform upper bound for **either** left side of (2) on these graphs.
One may also take the supremum over all \(Q'\) satisfying (1) in place of \(Q\), with the same constants in (1).
The uniform tests keep the order and total absolute coefficient sum of \(A\) bounded.
Effective bounds transfer in both directions.

## Argument

### A variance on each arc pair

Use the [graph identity of C2210](Yin_C_A2210_v1.md#an-exact-example-for-every-square-matrix).
At the spectral value \(\sigma\ge0\), put \(t=(1-\sigma^2)/(1+\sigma^2)\).
The projection on the two copies of \(\mathcal H\) is
\[
        P_t=\tfrac12\begin{pmatrix}1& V_t^*\\ V_t&1\end{pmatrix},
               \qquad V_t=(Z+t)(1+tZ)^{-1}.
\]
Indeed the quotient has modulus one and the scalar denominator is nonzero almost everywhere in the circle coordinate.
For \(t=1\) take the constant one, so even an atom at \(\sigma=0\) contributes nothing.
These identities use joint functional calculus of the positive matrix and the independent circle.
They give the same graph over the stated finite algebra since the verification uses only those joint scalar values.

For a unitary multiplier \(V\), on each pair of arcs the commutator of \(V\) with the rank one projection onto \(f_n\) has at most two nonzero singular numbers, both given by
\[
              d_n(V)=\big(1-|\langle V f_n,f_n\rangle|^2\big)^{1/2}.
\]
In fact the two off-diagonal blocks for this projection have rank at most one with squared norms
\(\|(1-f_n f_n^*)V^{\pm1} f_n\|^2=d_n(V)^2\), writing \(f_n f_n^*\) for the projection.
They have orthogonal inputs and outputs.
The square of \(d_n(V)\) is also the least mean squared distance of the multiplier to a constant with respect to \(|f_n|^2\).
For \(Z\) use the constant \(-1\) to obtain \(d_n(Z)\le(5/4)e^{-n}\).
The direct sum over disjoint supports gives (1), even with \(5/4\) in place of two.
For \(V_t\) put \(d_n=d_n(V_t)\).
The two off-diagonal blocks of the commutator with \(P_t\) give four copies of \(d_n/2\), counting possible zeros, and there are no other nonzero singular values.

### Counting the scales

Suppose \(0<\sigma\le1\) and set \(s=\log(1/\sigma)\).
For \(\zeta=-e^{\pm ix}\) in the arcs, \(0<x<1/2\), we have \(1-t\in[e^{-2s},2e^{-2s}]\) and
\[
 |1+t\zeta|^2=(1-t)^2+t|1+\zeta|^2 .
\]
Thus \(|1+t\zeta|\ge c((1-t)+x)\) with numerical \(c>0\), using \(|1-e^{ix}|\ge2x/\pi\) for \(t\ge1/2\) and \(1-t>1/2\) otherwise.
The identities
\[
   V_t(\zeta)-1=\frac{(1-t)(\zeta-1)}{1+t\zeta},\qquad
   V_t(\zeta)+1=\frac{(1+t)(\zeta+1)}{1+t\zeta}
\]
now give
\[
 \begin{split}
      |V_t(\zeta)-1|&\le C e^{-2s}/x,\qquad
      |V_t(\zeta)+1|\le C x e^{2s}.
 \end{split}
\]

* For \(n<s\) both arcs are close in value to one, and \(d_n\le C e^{-2(s-n)}\).
* For \(n>2s\) both are close in value to minus one, and \(d_n\le C e^{-(n-2s)}\).
* For \(s\le n\le2s\) use the first comparison on \(I_n\) and the second on \(J_n\).
  The comparison constants \(1,-1\) have mean zero because the two arc weights are equal.
  Thus
  \[
                   1-d_n^2\le C(e^{-2(2s-n)}+e^{-4(n-s)}).
  \]

There are \(s+O(1)\) positive integers in the middle interval.
The third bound has bounded sum there, so all but \(O_\lambda(1)\) indices there have \(d_n>2\lambda\).
The first two bounds allow only \(O_\lambda(1)\) such indices outside.
Also \(1-d_n^p\le \max(1,p/2)(1-d_n^2)\) for \(0\le d_n\le1\), and the outside \(p\)-powers have bounded sum.
For \(\sigma\ge1\) we have \(-1<t\le0\), so on the same arcs \(|1+t\zeta|\ge1\) by the sign of the real part.
Comparison with \(-1\) gives \(d_n\le(5/4)e^{-n}\).
Altogether for \(0<\sigma<\infty\),
\[
     \#\{n:d_n>2\lambda\}=\log^-\sigma+O_\lambda(1),\qquad
                   \sum_n d_n^p=\log^-\sigma+O_p(1).
\]
All constants can be obtained from the displayed geometric estimates, for instance using \(c=1/10\) in the denominator bound.
Sum with the multiplicities above and integrate against the restriction of \(\mu_A\) to \((0,\infty)\) to obtain (2).
For clarity, these integrals use only the abelian spectral algebra of \(|A|\) and ordinary operators on the circle with two block coordinates.
One may first take finite diagonal sums for the operator trace and then pass by monotone convergence.
This also gives the localized statements.

### Any exponentially small input commutator

For \(-1<t<1\) the bounded resolvent identity gives
\[
         [Q',V_t]=(1-t^2)(1+tZ)^{-1}[Q',Z](1+tZ)^{-1}.
\]
It follows by singular value comparison with bounded factors that
\[
       s_j([Q',V_t])
             \le\min\left(1,\frac{1+|t|}{1-|t|} C_0 e^{-c_0 j}\right)
              =\min\left(1,C_0 e^{2|\log\sigma|-c_0 j}\right).
\]
The bound one uses the two off-diagonal blocks of a unitary relative to a projection.
The estimate also follows by approximating the middle commutator by operators of rank less than \(j\) for the exponential part.
Sum the \(p\)-powers, using the bound one up to \(\lceil(2|\log\sigma|+\log^+ C_0)/c_0\rceil\) and a geometric series after that, taking \(C_0>0\) without loss of generality.
This costs at most \(C_{p,c_0,C_0}(1+|\log\sigma|)\).
The off-diagonal commutators in the two block coordinates are adjoints up to sign, and the zero singular value of \(A\) still contributes nothing.
Integration proves (3).

For the group-ring interpretation the integral of the positive logarithm is at most \(k\log(1+\|A\|_{\ell^1})\), since the coefficient sum bounds the norm.
Thus a lower bound for \(\mathcal P(A)=L_+(A)-L_-(A)\) and an upper bound for \(L_-(A)\) give each other with controlled additive cost.
The coefficients of the graph row have absolute sum at most \(4(k+\|A\|_{\ell^1}^2)\).
The fixed \(Q\) gives necessity of controlling \(L_-\) in either commutator test, and (3) gives the upper bounds even for the indicated supremum, using \(s^p\ge\lambda^p\) on \(s>\lambda\).
For an effective equivalence one can fix rational \(p>0\) and rational \(0<\lambda<1/2\).

## Current assessment

[Selected decision](#decision-reviewed-fixed-commutator)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T10:08 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | One projection with exponentially decaying singular numbers of the shift commutator. Either a positive threshold or a positive moment on the graph measures the omitted negative logarithm with bounded additive error per unit rank. |
| argument | [Argument](#argument) | Rank one variance, two angular scales, the scalar graph law, a resolvent comparison for arbitrary input projections and both uniform and individual equivalences. |
| dependency | [C2210](Yin_C_A2210_v1.md#decision-reviewed-logarithmic-crossing) | The graph in (2), its multiplication form on the circle and the identification of the original matrix input. |

### Decision reviewed-fixed-commutator

| Field | Value |
| --- | --- |
| date | 2026-12-31T10:12 |
| status | proved |
| reason | Each surviving pair contributes four singular numbers. The geometric bounds on both regions have summable errors at every positive power and at each fixed threshold below one half. The resolvent comparison gives the converse for any input projection with the stated decay. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | One projection with exponentially decaying singular numbers of the shift commutator. Either a positive threshold or a positive moment on the graph measures the omitted negative logarithm with bounded additive error per unit rank. |
| argument | [Argument](#argument) | Rank one variance, two angular scales, the scalar graph law, a resolvent comparison for arbitrary input projections and both uniform and individual equivalences. |
| dependency | [C2210](Yin_C_A2210_v1.md#decision-reviewed-logarithmic-crossing) | The graph in (2), its multiplication form on the circle and the identification of the original matrix input. |
| review | [R2706](../audits/reviews/Yin_R_A2706_v1.md#finding) | Independent check of all formulas, trace conventions, explicit error bounds and the equivalences for the graph family. |
