---
author: Yin
---
# A kernel projection whose conditional expectation has determinant zero

Can one combine logarithmic losses at infinitely many scales by averaging over one central circle?
The construction below does so for a projection specified by integral equations.
Even the conditional expectation of the full kernel projection can be injective with determinant zero.
We also compute how much of the small spectrum can survive if one replaces the average by finitely many columns.

This project deduction was developed for Yin by a delegated researcher on 21 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract).
We combine the [lamp intervals of C563](Yin_C_A0563_v1.md#reading-lengths-and-moving-a-marker) with the [output projections of C1076](Yin_C_A1076_v1.md#the-space-seen-through-a-block-of-rows).
The distinction between averaging a projection and evaluating a finite expression is essential here.

## Statement

### Conditional expectation along a central cyclic factor

Use the restricted wreath products in
\[
 H=(C_2\wr\mathbb Z)\times(C_2\wr\mathbb Z^2)\times\langle v\rangle,
 \qquad G=H\times\langle z\rangle ,
\]
where \(v,z\) have infinite order.
These groups are finitely generated and metabelian.
Use left convolution, the group trace \(\tau\) and its sum \(\mathrm t\) on matrix diagonals.
Let \(\mathbb E_H:\mathcal N(G)\rightarrow\mathcal N(H)\) take the constant Fourier coefficient in \(z\), also entrywise on matrices.
Use the [omitted-zero logarithm](../tasks/Yin_T_A0006_v2.md#upgraded-lower-bound-questions) \(\mathcal P\) on bounded matrices, integrating \(\log t\) on strictly positive singular values in this trace.

There are a finite rectangular matrix \(T\) over \(\mathbb ZG\) and a row \(J\) selecting its first input coordinate with the following properties.
Write \(\Pi=\pi_{\ker T}\), and let \(P\) project onto the closure of the image of \(\ker T\) under \(J\).
Then
\[
 \boxed{
 \begin{gathered}
   \mathbb E_H(\Pi),\quad \mathbb E_H(J\Pi J^*),\quad \mathbb E_H(P)
                      \quad\text{are injective},\\
   \mathcal P_H(\mathbb E_H(\Pi))
    =\mathcal P_H(\mathbb E_H(J\Pi J^*))
    =\mathcal P_H(\mathbb E_H(P))=-\infty .
 \end{gathered}}                                                        \tag{1}
\]
Here \(P\) belongs to \(\mathcal N(G)\) itself.
Let \(u\) be the horizontal shift in the second wreath product.
There is a projection \(R\) in the [rational regular closure](Yin_C_A0516_v1.md#statement) of \(\mathbb QH\) for which the construction has the following description.
Put
\[
 Y=(1-uz/2)^{-1}R,\qquad
 X=\mathbb E_H(YY^*)=\sum_{j\ge0}4^{-j}u^jRu^{-j}.
\]
In this construction \(P\) is the range projection of \(Y\), and
\[
          \tfrac14 X\le\mathbb E_H(P)\le\tfrac94 X,\qquad
                   \mathcal P_H(X)=-\infty .                          \tag{2}
\]
At finite scales the positive operators
\[
      A_{a,b}=\mathbb E_H\big(J(bI+aT^*T+J^*J)^{-1}J^*\big),
                  \qquad a,b>0 ,
\]
have bounded inverses.
As \(a\rightarrow\infty,\ b\downarrow0\) independently, \(A_{a,b}\rightarrow\mathbb E_H(P)\) in trace norm and \(\mathcal P_H(A_{a,b})\rightarrow-\infty\).

All integral matrices on \(H\) and \(G\) have nonnegative omitted-zero logarithm.
In particular none of the operators in (1) or \(X\) belongs to the matrix ring of the rational regular closure over \(H\).
The example leaves open the question of an integral matrix with divergent negative logarithm.

### How many directions survive in finitely many columns

Now work in any finite von Neumann algebra \(\mathcal M\) with faithful normal tracial state \(\tau\), using \(\mathrm t\) as above.
Use the closed operations in \(L^0(\mathcal M)\) for affiliated matrices, and let \(r\) be the trace of the range projection.
For a unitary \(u\) and projection \(R\) put
\[
        R_j=u^jRu^{-j},\qquad
        E_n=\bigwedge_{0\le j<n}(1-R_j),\qquad e_n=\tau(E_n)
                                      \quad(n\ge1).
\]
The meet projects onto the common kernel of the first \(n\) translates.
There is no commutativity assumption on the translates.
Take \(d\ge1\) unitaries \(z_i\) commuting with all \(R_j\), \(j\ge0\), and scalars \(0<|\lambda_i|<1\).
Form
\[
      Y_i=(1-\lambda_i u z_i)^{-1}R,\qquad
      B=[Y_1,\ldots,Y_d],\qquad K=\pi_{\ker B^*}.
\]
Then for all \(n\ge1\),
\[
 \begin{aligned}
      \|E_nY_i\| &\le |\lambda_i|^n/(1-|\lambda_i|),\\
      r(E_nY_i)&=e_n-e_{n+1},\\
      e_n-\tau(E_n\wedge K)&=r(E_n B)
                        \le \min\{e_n,d(e_n-e_{n+1})\}.               \tag{3}
 \end{aligned}
\]
The last upper bound is sharp, even simultaneously for all \(n\).
The sum of the left side in the last line is at most \(de_1\).
If \(B\) has dense range, \(e_{n+1}\le(1-1/d)e_n\).
In particular no such finite list gives dense range in (2), where \(\sum_n e_n=\infty\).
Neither correlation between markers nor free independence among the added variables changes this estimate under the stated commutations.

More generally, take affiliated matrices \(U,D,C\) with \(U\) square of size \(m\), \(I-U\) invertible in the affiliated algebra, \(D\) of height \(m\) and \(C\) of width \(m\).
Let \(P_n\) be the range projection of the Krylov matrix
\[
                 [D,UD,\ldots,U^{n-1}D].
\]
For \(n\ge1\),
\[
 \begin{aligned}
 r\big((I-P_n)(I-U)^{-1}D\big)&=\mathrm t(P_{n+1}-P_n),\\
 r\big(F_n C(I-U)^{-1}D\big)&\le\mathrm t(P_{n+1}-P_n)
       \quad\text{if } F_n C U^jD=0\quad(0\le j<n) ,                \tag{4}
 \end{aligned}
\]
where \(F_n\) is any projection on the output coordinates.
In particular the sum of the ranks in the second line is at most \(m-r(D)\), even with different \(F_n\) at each step.
This bound applies to arbitrary mixing in \(U\) provided the indicated initial outputs still vanish.

### Expressions with relative inverses

Retain \(u,R,E_n,e_n\) in the general tracial setting.
Take any further affiliated elements \(x_1,\ldots,x_s\).
Let \(Z=Z(R,u,x_1,\ldots,x_s)\) be a fixed finite matrix expression built using scalar constants, block formation, addition, multiplication, adjoints and relative inverses, and let \(Z_0\) be the same expression with \(R\) replaced by zero.
A relative inverse acts as the inverse between the supports and as zero on the orthogonal complement of the range.
Use this operation at both evaluations, even when a matrix invertible at one evaluation becomes singular at the other.

Write \(E_n^{(k)}=I_k\otimes E_n\) for the diagonal copies on the \(k\) input coordinates of \(Z\), and put
\[
              h_n=2(e_n-e_{n+1})+
                         \sum_{i=1}^s r([E_n,x_i]).
\]
There is a finite constant \(c_Z\) depending only on the expression such that
\[
                r\big((Z-Z_0)E_n^{(k)}\big)\le c_Z h_n .             \tag{5}
\]
Put \(b_W(t)=\mathrm t(1_{(0,t]}(|W|))\).
If \(ZE_n^{(k)}\) has norm at most \(t>0\), then
\[
     k e_n-\mathrm t(E_n^{(k)}\wedge\pi_{\ker Z})
          =r(ZE_n^{(k)})\le b_{Z_0}(t)+c_Z h_n .                     \tag{6}
\]
Consequently the left side is summable in \(n\) whenever
\[
  \|ZE_n^{(k)}\|\le M\lambda^n,\qquad
  \sum_n h_n<\infty,\qquad \int_0^1 b_{Z_0}(t)\,\frac{dt}{t}<\infty
\]
for some \(M>0,\ 0<\lambda<1\).
If \(Z_0=0\), summability follows from the middle condition alone.
Thus an injective expression with \(k\ge1\) cannot realize the indicated exponential decay on nonsummable \(e_n\) under the other two hypotheses.
This estimate concerns those particular subspaces of small norm and leaves open other sources of small singular values.

## Argument

### Matching two lengths

In \(H\) consider the lamp line of the first wreath product and the vertical line at horizontal coordinate zero of the second.
On each line use the averaging projection of the order-two lamp at the origin and translate it along the line.
These commuting projections have the law of independent bits with probabilities \(1/2\), by the product trace on distinct lamps.
View each bit as indicating an open edge to the next site.

For each line \(i=1,2\), let \(S_i\) be the origin projection, \(s_i\) the forward shift and \(L_i=1-s_iS_i s_i^{-1}\) the projection for a closed incoming edge.
Let \(q_j\) on line one and \(f_j\) on line two indicate a closed incoming edge, exactly \(j\) consecutive open edges starting at the origin, then a closed edge.
They partition \(L_1\) and \(L_2\), respectively, up to null events.
For both lists the probabilities are
\[
                         p_j=2^{-j-2},\qquad j\ge0 .
\]
The [endpoint calculation of C563 (7)–(8)](Yin_C_A0563_v1.md#reading-lengths-and-moving-a-marker) gives unitaries \(T_i\) in the rational regular closure by the formulas
\[
 \begin{aligned}
    D_i(w)&=(1-S_i)(1-s_iS_iw)^{-1}L_i,\qquad
    T_i=1-L_i+D_i(1)^*D_i(v),\\
    T_1&=1-L_1+\sum_{j\ge0} q_jv^j,\qquad
    T_2=1-L_2+\sum_{j\ge0} f_jv^j .
 \end{aligned}
\]
Indeed \(v\) is in a separate factor, and on an interval of \(j\) open edges just the term that goes from the first site to the last survives between the endpoint projections.
The two inverses used on each line exist in the affiliated algebra by that calculation.
The indicated sums are strong limits on orthogonal pieces.

On \(q_j f_l\) the difference \(T_1-T_2\) is \(v^j-v^l\).
For \(j\ne l\) the latter has zero kernel since \(v\) has infinite order.
Every \(q_j,f_l\) commutes with \(T_1,T_2\), so
\[
      R=1-L_1+L_1L_2\pi_{\ker(T_1-T_2)}
        =1-L_1+\sum_{j\ge0} q_j f_j
\]
is a projection given by a finite expression, using \(1-A^\dagger A\) for the kernel projection of \(A\).
Conjugation by the horizontal shift \(u\) fixes \(q_j\) and moves the second vertical line to disjoint lines at distinct powers.
Conditional on \(q_j\), all the \(R_l\) are therefore independent markers of probability \(p_j\).
On \(1-L_1\) every site is marked.
In particular
\[
      e_n=\sum_{j\ge0} p_j(1-p_j)^n\longrightarrow0,\qquad
      \sum_{n\ge1} e_n=\sum_{j\ge0}(1-p_j)=\infty .                 \tag{7}
\]
The limit follows from summability of the \(p_j\), and the sum uses only nonnegative terms.

### The scalar projection and the full kernel

The series for \((1-uz/2)^{-1}\) converges in operator norm.
In \(YY^*\) the expectation retaining just degree zero in \(z\) pairs equal powers, giving the series in (2).
It follows that \(\ker X\) is the intersection of the ranges of all the \(E_n\), hence zero by (7).
On the range of \(E_n\) the first \(n\) terms vanish and
\[
                     E_n X E_n\le \tfrac43\,4^{-n} E_n .
\]
For a bounded positive operator \(A\) and a projection \(F\) in its support with \(FAF\le t F\), one has \(b_A(t)\ge\mathrm t(F)\).
Indeed otherwise \(F\) meets \(1_{(t,\infty)}(A)\) nontrivially by dimension addition inside the support, contradicting the quadratic forms.
Thus \(b_X((4/3)4^{-n})\ge e_n\).
Integrating on disjoint intervals between consecutive thresholds and using (7) gives an infinite negative logarithmic integral.

The bounds \(\|1-uz/2\|\le3/2\) and \(\|(1-uz/2)^{-1}\|\le2\) give
\((4/9)R\le Y^*Y\le4R\).
The range of \(Y\) is closed, and polar decomposition gives
\[
                 \tfrac14 YY^*\le P\le\tfrac94 YY^*
\]
for its range projection.
Taking expectation proves the comparison in (2).
It also proves that \(\mathbb E_H(P)\) is injective and has the same infinite negative logarithmic integral, since multiplication of the thresholds by a fixed constant changes only the initial cutoff.

We now realize \(P\) by an integral kernel, ensuring injectivity after expectation on **all** the auxiliary coordinates.
Let \(S\) be a finite matrix over \(\mathbb ZH\) with \(m\) columns and \(C\) a row selecting one coordinate such that
\[
                 C\ker S=R\,L^0(\mathcal N(H))
\]
on affiliated columns.
Such a system is obtained by the [graph equations of C516 (3)](Yin_C_A0516_v1.md#a-single-graph-for-both-tails) for the expression \(R\), leaving the input free and selecting its output.
The same graph construction over \(G\) gives the same equality with \(L^0(\mathcal N(G))\), since inclusion of the subgroup preserves the supports and relative inverses by right coset decomposition.

Use coordinates \(y,b_1,\ldots,b_m,w\) and write \(t_j=z^jb_j+w\) for \(1\le j\le m\).
Set
\[
            T(y,b,w)=\binom{St}{(2-uz)y-2Ct},\qquad
            J(y,b,w)=y .
\]
The column \(t\) can be arbitrary by taking \(w=0\).
The affiliated image \(J\ker T\) is therefore exactly the image of \(Y\).
By [the image calculation of C1076](Yin_C_A1076_v1.md#dimension-and-the-upper-estimate), the left support of \(J\Pi\) is \(P\).
Equivalently \(P\) projects onto the Hilbert space closure of the corresponding coordinate image.
In particular \(0\le J\Pi J^*\le P\) with the same support.

For any projection \(q\) over \(\mathcal N(H)\) and positive bounded matrix \(A\) over \(\mathcal N(G)\) of the same size, \(q\mathbb E_H(A)q=0\) implies \(Aq=0\).
Indeed \(\mathrm t(qAq)=0\) by the trace identity for expectation, and the trace is faithful.
This proves injectivity of \(\mathbb E_H(J\Pi J^*)\) from equality of supports and injectivity of \(\mathbb E_H(P)\).

Let \(Q\) be the kernel projection of \(\mathbb E_H(\Pi)\).
We have \(Q\Pi=0\) by the same trace argument.
The column
\[
                (0,-z^{-1},\ldots,-z^{-m},1)^{\mathsf T}
\]
lies in \(\ker T\), since \(t=0\).
Applying \(Q\) to this column and comparing the distinct powers of \(z\) shows that every column of \(Q\) except possibly the first is zero.
Thus \(Q=J^*qJ\) for a projection \(q\) over \(\mathcal N(H)\).
Injectivity of \(\mathbb E_H(J\Pi J^*)\) forces \(q=0\).
Finally, on \(J^*E_nJ\) the compression of \(\mathbb E_H(\Pi)\) is bounded by \(3\cdot4^{-n}\) times this projection, by (2).
The same bound holds on \(E_n\) for its first diagonal entry.
The positive spectral count argument with (7) proves (1).

### Finite observations and integral determinants

The upper bound \(bI+aT^*T+J^*J\le(b+a\|T\|^2+1)I\) gives
\(A_{a,b}\ge(b+a\|T\|^2+1)^{-1}\) since \(JJ^*=1\).
By [C1076 (2)](Yin_C_A1076_v1.md#the-space-seen-through-a-block-of-rows) applied to \(T,J\), the operator before expectation is a positive contraction converging in trace norm to \(P\) in the stated joint limit.
Expectation is trace norm contractive on selfadjoint differences by taking their positive and negative parts.
Hence the expected contractions converge in trace norm to the injective \(\mathbb E_H(P)\).
For \(\epsilon>0\) the traces of \(\log(A_{a,b}+\epsilon)\) converge to that of \(\log(\mathbb E_H(P)+\epsilon)\), by polynomial approximation on \([0,1]\) of \(t\mapsto\log(t+\epsilon)\) and telescoping powers.
The former traces bound \(\mathcal P_H(A_{a,b})\) from above, and the limiting trace decreases to \(-\infty\) as \(\epsilon\downarrow0\).
This proves the assertion at finite scales.

Each wreath product is generated by its shifts and one lamp, with abelian base and quotient.
It admits finite quotients by reducing the shifts modulo \(N\) and adding the lamps in each residue class in \(C_2\).
Every fixed nonidentity element survives for all sufficiently large \(N\), since a fixed finite lamp support eventually has distinct residues and a fixed nonzero shift stays nonzero.
Reduce the independent cyclic factors modulo \(N\) as well.
Thus the regular permutations of these finite quotients satisfy the fixed word tests in [the integral determinant argument of C451](Yin_C_A0451_v1.md#sofic-groups-and-arbitrary-conjugacy-classes) for both groups.
This gives nonnegativity on every integral matrix.
The [two tails comparison of C516](Yin_C_A0516_v1.md#regular-closure-and-scalar-extension) now implies determinant class for every matrix over the rational regular closure on \(H\), proving the stated exclusions.

### Growth of the spaces generated by successive powers

We prove (4) first.
Use right affiliated columns and the [dimension identities of C1076](Yin_C_A1076_v1.md#dimension-and-the-upper-estimate), writing \(\operatorname{im}\) for the image on such columns.
For a projection \(P'\) and an invertible affiliated matrix \(A\) of the same size,
\[
          r((I-P')A^{-1}P')=r((I-P')AP').
\]
Indeed the kernel in \(\operatorname{im}P'\) on the left is \(\operatorname{im}P'\cap A\operatorname{im}P'\).
On the right it is \(\operatorname{im}P'\cap A^{-1}\operatorname{im}P'\).
Multiplication by \(A\) carries the second module isomorphically to the first, so the kernel dimensions agree.

Apply this equality with \(P'=P_n,\ A=I-U\).
The rank on the right is \(r((I-P_n)UP_n)=\mathrm t(P_{n+1}-P_n)\), since adding \(U\operatorname{im}P_n\) to \(\operatorname{im}P_n\) gives \(\operatorname{im}P_{n+1}\).
To compute the left side use the generating columns \(U^j D\), \(0\le j<n\).
All give the same block after applying \((I-P_n)(I-U)^{-1}\), since
\[
         (I-U)^{-1}U^j D=(I-U)^{-1}D-\sum_{l=0}^{j-1}U^l D .
\]
The image is therefore already obtained from \(D\).
This proves equality in (4).
The condition in the second line is \(F_n C P_n=0\), so one can insert \(I-P_n\) after \(F_n C\).
The product bound for rank and telescoping prove the remaining assertions there.

For each column of (3) take \(U=\lambda_i u z_i,\ D=R\).
Conjugation by \(u z_i\) takes \(R_j\) to \(R_{j+1}\), so \(P_n=1-E_n\).
The geometric series gives the norm estimate because \(E_n U^j R=0\) for \(j<n\).
The equality in (4) gives the rank of each compressed column.
Subadditivity bounds the rank of the row and dimension addition for the restriction of \(B^*\) gives the exact difference in (3).
Summation and the dense range implication follow immediately.

For sharpness take \(M_N(\mathbb C)\) with normalized trace, \(u\) the forward cyclic shift on coordinates \(0,\ldots,N-1\), and \(R\) the projection onto coordinate zero.
Take each \(z_i=1\) and distinct \(\lambda_i\in(0,1)\).
For \(1\le n<N\), \(E_n\) retains the coordinates \(n,\ldots,N-1\).
In those coordinates the only nonzero column of \(E_nY_i\) has entries \(\lambda_i^j/(1-\lambda_i^N)\), \(n\le j<N\).
The Vandermonde determinant gives joint dimension \(\min(d,N-n)\).
Dividing by \(N\) gives precisely the last upper bound in (3), and \(E_n=0\) thereafter.

### Cutting the variables before evaluating an expression

For a fixed \(n\) write \(E=E_n\) and replace every input element \(x\) by
\[
                         ExE+(1-E)x(1-E).
\]
The change has rank \(r([E,x])\), since its two off-diagonal blocks differ from those of the commutator only by a sign.
The projection \(R\) is unchanged and its \(E\) corner is zero.
For \(u\), multiplying the commutator by \(u^*\) gives \(E-uEu^*\).
The meet \(E\wedge uEu^*\) is \(E_{n+1}\).
Two projections of equal trace \(e_n\) have difference of rank twice their trace minus twice the trace of the meet, by splitting the kernel of the difference into the common range and the common kernel.
This gives the first term of \(h_n\).

Each evaluation changes by rank at most a constant times \(h_n\).
Indeed rank is subadditive under sums and block formation, multiplication obeys the product bound and adjoints preserve rank.
[The three-term identity of C417 (8)](Yin_C_A0417_v1.md#operations-and-limits) bounds the rank change under relative inversion by three times the original change.
Apply these estimates through the fixed finite expression.
On the replaced inputs the evaluations for \(Z\) and \(Z_0\) agree on the \(E\) corner, since all the operations, including relative inversion, preserve direct sums.
Adding the two costs proves (5).

We must also control the angle with the kernel of \(Z_0\).
Small norm on a subspace alone gives no bound by the positive spectral count if the subspace lies close to that kernel.
Write \(D=E_n^{(k)}\), \(K_0=I-Z_0^\dagger Z_0\) and \(\delta=r((Z-Z_0)D)\).
Apply the preceding replacement to the expression for \(K_0\).
Its changed value commutes with \(D\), so \(r([D,K_0])\le c' h_n\) by the two products in the commutator, for a constant \(c'\) depending only on the expression.
The kernel of \((I-D)K_0D\) inside \(D\) is the orthogonal sum of \(D\wedge K_0\) and \(D\wedge(I-K_0)\), since both components of a vector in that kernel under the splitting by \(K_0\) belong to \(D\).
Consequently
\[
    r(Z_0D)=\mathrm t(D)-\mathrm t(D\wedge K_0)
       \le \mathrm t(D\wedge(I-K_0))+r([D,K_0]).
\]

Let \(F=D\wedge(I-K_0)\wedge\pi_{\ker(Z-Z_0)}\).
Passing from \(D\wedge(I-K_0)\) to \(F\) costs at most \(\delta\) in dimension.
On \(F\), \(Z_0F=ZF\) has norm at most \(t\).
If \(Z_0\) is unbounded, its composition with the bounded projection \(F\) is closed and its affiliated product is bounded, so the restriction acts on the whole indicated Hilbert subspace.
Now \(F\) lies in the initial support of \(Z_0\) and meets \(1_{(t,\infty)}(|Z_0|)\) trivially.
Dimension addition there gives \(\mathrm t(F)\le b_{Z_0}(t)\).
Thus
\[
             r(ZD)\le r(Z_0D)+\delta
                    \le b_{Z_0}(t)+r([D,K_0])+2\delta .
\]
Enlarging the constant in (5) gives (6).
For all sufficiently large \(n\), the interval \([M\lambda^n,M\lambda^{n-1}]\) is contained in \((0,1]\).
The integral of \(b_{Z_0}(t)\,dt/t\) over it is at least \(b_{Z_0}(M\lambda^n)\log(1/\lambda)\).
Summation proves the assertion, with (5) alone sufficient for \(Z_0=0\).

## Current assessment

[Selected decision](#decision-reviewed-logarithm-after-averaging)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-21T11:56 |
| status | open |
| reason | The candidate gives an injective average of a kernel projection with divergent negative logarithm and bounds the directions retained by finite expressions. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both projections, the full integral kernel, finite scales, the two groups, the exact ranks, sharpness and the estimates with relative inverses. |
| argument | [Argument](#argument) | Construction and bounds (1)–(7), including the common auxiliary coordinate, growth of the spaces generated by successive powers and the restriction to the initial support. |
| dependency | [C563](Yin_C_A0563_v1.md#decision-reviewed-sampling-sections) | Endpoint maps (7)–(8) on two independent lines of order-two lamps with an independent cyclic unitary. |
| dependency | [C516](Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Integral graph equations with free auxiliary variables and the implication from integral determinant class to both logarithmic tails on the rational regular closure. |
| dependency | [C1076](Yin_C_A1076_v1.md#decision-reviewed-two-errors) | Output support on affiliated columns, dimension addition for restrictions and joint trace norm convergence with the two vanishing rank deficits. |
| dependency | [C451](Yin_C_A0451_v1.md#decision-reviewed-determinants-and-center) | Nonnegativity of the omitted-zero logarithm from permutation models applied to the displayed finite quotients. |
| dependency | [C417](Yin_C_A0417_v1.md#decision-reviewed-rank-filtrations) | Rank change under relative inverses of rectangular affiliated matrices, including matrices with nonzero kernel. |

### Decision reviewed-logarithm-after-averaging

| Field | Value |
| --- | --- |
| date | 2026-12-21T12:11 |
| status | proved |
| reason | The matching lengths give an injective average with divergent negative logarithm in all indicated coordinates. The rank identities bound finite substitutes and the independent review checks the distinction from a divergent integral matrix. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both projections, the full integral kernel, finite scales, the two groups, the exact ranks, sharpness and the estimates with relative inverses. |
| argument | [Argument](#argument) | Construction and bounds (1)–(7), including the common auxiliary coordinate, growth of the spaces generated by successive powers and the restriction to the initial support. |
| dependency | [C563](Yin_C_A0563_v1.md#decision-reviewed-sampling-sections) | Endpoint maps (7)–(8) on two independent lines of order-two lamps with an independent cyclic unitary. |
| dependency | [C516](Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Integral graph equations with free auxiliary variables and the implication from integral determinant class to both logarithmic tails on the rational regular closure. |
| dependency | [C1076](Yin_C_A1076_v1.md#decision-reviewed-two-errors) | Output support on affiliated columns, dimension addition for restrictions and joint trace norm convergence with the two vanishing rank deficits. |
| dependency | [C451](Yin_C_A0451_v1.md#decision-reviewed-determinants-and-center) | Nonnegativity of the omitted-zero logarithm from permutation models applied to the displayed finite quotients. |
| dependency | [C417](Yin_C_A0417_v1.md#decision-reviewed-rank-filtrations) | Rank change under relative inverses of rectangular affiliated matrices, including matrices with nonzero kernel. |
| review | [R1036](../audits/reviews/Yin_R_A1036_v1.md#finding) | All estimates, the exact ranks, full auxiliary kernel, sharpness and dependencies. The cited finite-dimensional comparisons are for attribution. |
