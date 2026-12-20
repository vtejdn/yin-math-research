---
author: Yin
---

# Fixed ranks and fixed affine slopes control every moving coefficient

The [free field case](Yin_C_A0965_v1.md#decision-reviewed-free-uniformity) allows one to pass from fixed measurements to the comparison at all relative scales.
For a tuple with relations we show that exactly one additional requirement suffices.
All the ranks of the fixed affine matrices must converge to their actual ranks at the limiting tuple.
This assertion includes arbitrary affiliated inputs, without assumptions on the ranks or the algebraic relations in the limit.

## Statement

### A pointwise criterion

Let \(X_j\) and \(X\) be \(g\)-tuples in the affiliated algebras of finite von Neumann algebras with faithful normal tracial states, which may all be different.
Let \({\rm t}\) denote the summed trace on matrix diagonals in the corresponding algebra.
Use affine pencils \(L(x)=D_0+\sum_{i=1}^g D_i x_i\) in the letters actually listed and put
\[
                        r(A)={\rm t}((I+A^*A)^{-1}).
\]
No further letters are included unless specified.
The following conditions are equivalent.

1. For each fixed square affine \(L\) of each size,
   \[
        r(L(X_j))\to r(L(X)),\qquad
                   \operatorname{rk} L(X_j)\to\operatorname{rk}L(X),
                                                                    \tag{1}
   \]
   using the trace of the image projection for rank.
2. For every fixed rectangular shape,
   \[
                         \sup_L |r(L(X_j))-r(L(X))|\to0 ,          \tag{2}
   \]
   with complex coefficients entirely unrestricted, using the same pencil on the two tuples.

Thus (1) is also equivalent to the [uniform comparisons of projected solutions in C958](Yin_C_A0958_v1.md#a-uniform-test).
If adjoints are among the letters throughout, this includes uniform comparison of ranks and slopes for each fixed template of expressions with blocks, arithmetic, adjoints and relative inverses.
On uniformly bounded inputs convergence of the fixed slopes in (1) can be replaced by joint star moment convergence.
The target in (1) matters.
Pointwise agreement of two sequences with one another, without recovery of the ranks at a common limiting tuple, need not suffice.

### Rank tests of bounded sizes

Assume only convergence of the fixed slopes at every size.
Fix an \(a\)-by-\(b\) shape, and let \(s=(g+1)ab\).
For \(m\ge1\) set
\[
                   N=(a+b)\binom{m+s}{s}.
\]
If the ranks in (1) converge for every fixed pencil of size at most \(N\), then
\[
            \limsup_j\sup_{L\text{ of shape }a\times b}
               |r(L(X_j))-r(L(X))|\le \frac{b s}{m+s}.               \tag{3}
\]
For a family of pencils depending affinely on only \(s\) complex parameters one may use that parameter count instead in (3), restricting the supremum to the family.
The estimate bounds the sizes needed for the rank hypothesis and does not give a rate of convergence in \(j\).

### Subspaces approximating an arbitrary sequence of graphs

Under the hypotheses of (3), for any sequence \(L_j\) of pencils in the family there is a subsequence and a **fixed** projected affine system in \(a+b\) retained coordinates with projection \(Q\) at \(X\), \(Q_j\) at \(X_j\), such that
\[
 \begin{split}
       & b\ge {\rm t}(Q)\ge \frac{bm}{m+s},\qquad
                 \text{the entries of } Q_j
                      \text{ converge in joint star moments to those of }Q,\\
       & \|(I-P_j)Q_j\|_2\to0,\qquad
                            \|(I-P'_j)Q\|_2\to0.                    \tag{4}
 \end{split}
\]
Here \(P_j,P'_j\) project onto the graphs of \(L_j(X_j),L_j(X)\) respectively, on right affiliated columns, and \(\|\cdot\|_2\) uses the summed trace.
The systems are fixed on the subsequence, but can depend on the sequence and on \(m\).
There is no uniform bound required on the norms of the lifts of their projected columns.

## Argument

Condition (2) implies (1), since \(r(t L(X_j))\) tends as \(t\to\infty\) to the input width minus the rank at that index, and the same holds at \(X\).
The supremum for a fixed shape bounds the difference of these limits.
The assertions about systems and bounded inputs then follow from [C958](Yin_C_A0958_v1.md#decision-reviewed-uniform-slopes) and [C964](Yin_C_A0964_v1.md#decision-reviewed-pointwise-graphs) once we prove the converse.
For the distinction at two sequences see [C957](Yin_C_A0957_v1.md#two-partitions-of-the-circle).
There the second coordinate is invertible at every index and zero in the moment limit.
A varying relative coefficient separates the laws on a common bounded interval.
If (2) held between those models, the [graph entries in C958](Yin_C_A0958_v1.md#recovering-all-entries-together) would give convergence of all moments of \((I+L^*L)^{-1}\) for that moving pencil, and hence agreement of the squared modulus means by polynomial approximation on that interval.

We prove (4) and then (3).
Pencils of rectangular shape can be padded to square shape without increasing the larger dimension and without changing ranks, so the hypotheses cover the fixed rectangles used below.

### Ordering a finite space of scalar polynomials

Write \(L_j(x)=L(z_j,x)\) with \(z_j\in\mathbb C^s\), using the coefficients themselves for the full family.
Thus \(L\) is affine in \(x\) and separately affine in \(z\).
Take scalar polynomials in the commuting variables \(z\) of degree at most \(m\).
After extracting a subsequence we can choose polynomials \(f_1,\ldots,f_H\) such that each \(f_i(z_j)\ne0\) and
\[
                 \frac{f_l(z_j)}{f_i(z_j)}\to0
                       \quad (l>i),                                \tag{5}
\]
and their classes are a basis modulo polynomials vanishing on the whole subsequence.

In fact on the finite-dimensional space normalize the evaluation functionals to norm one and take a converging subsequence.
Choose \(f_1\) outside the kernel of the limit.
The evaluations on that kernel divided by \(f_1(z_j)\) tend to zero.
Repeat on the kernel.
If the restricted evaluations are zero infinitely often, pass to those indices and stop.
Otherwise discard any finitely many zeros and repeat the normalization and extraction.
The dimension drops at each step.
The remaining space vanishes on the selected indices, and (5) makes any combination with a first nonzero scalar coefficient eventually nonzero.
Thus these are exactly the asserted quotient and basis, also after further subsequences.

Write \(E_l\), \(0\le l\le m\), for the spaces of scalar evaluations of polynomials of degree at most \(l\) on this subsequence.
They are subspaces of \(E_m\), with \(H=\dim E_m\).
Set \(h=\dim E_{m-1}\).
We need the bound
\[
                    \frac hH\ge\frac{m}{m+s}.                       \tag{6}
\]
Order the monomials through degree \(m\) first by degree and then lexicographically.
Retain each monomial whose evaluation vector is independent of the preceding ones.
Their exponents form a set closed under decreasing a coordinate, since multiplying a discarded relation by a variable keeps the right side earlier in the order whenever the resulting degree is allowed.
For each retained exponent \(\alpha\) of positive degree distribute \(\alpha_i\) to each predecessor \(\alpha-e_i\) with \(\alpha_i>0\).
A retained \(\beta\) of degree at most \(m-1\) receives at most \(\sum_i(\beta_i+1)=|\beta|+s\).
Summing and cancelling the contributions \(|\beta|\) for the lower degrees gives \(m(H-h)\le s h\), as required.
This is the dimension comparison for polynomial sections in [C128](Yin_C_A0128_v1.md#interpolation-on-the-coordinate-ring) with an elementary bound here for the finite filtration.
No nondegeneracy or density of the sites is needed.

### A fixed coefficient system

Choose any basis of \(E_{m-1}\).
For an input tuple \(Y\) in an affiliated ring \(U\), use the right-linear map
\[
  T(Y): E_{m-1}\otimes_{\mathbb C} U^b
            \longrightarrow E_m\otimes_{\mathbb C}U^{b+a},\qquad
          v(z)\longmapsto
                          \binom{v(z)}{L(z,Y)v(z)} .                \tag{7}
\]
Multiplication by each parameter maps \(E_{m-1}\) into \(E_m\) because it is multiplication of functions on the sites.
Thus (7) is well defined.
In the chosen input basis and \(f_1,\ldots,f_H\) as output basis, \(T(Y)\) is a fixed affine matrix in \(Y\) of width \(bh\) and height \((b+a)H\).
The first component before collecting the slots is the inclusion tensored with the identity, so \(T(Y)\) is injective.
Write \(T_i(Y)\) for its output at the \(i\)-th slot of \(b+a\) rows and \(T_{<i},T_{\le i}\) for the corresponding stacks.
Define
\[
 \begin{split}
         V_i(Y)&=\{v=T(Y)u:T_{<i}(Y)u=0\},\\
         W_i(Y)&=\{v_i:v\in V_i(Y)\},\\
         q_i(Y)&=\dim W_i(Y)
                      =\operatorname{rk}T_{\le i}(Y)-
                                      \operatorname{rk}T_{<i}(Y). \tag{8}
 \end{split}
\]
The dimension formula follows from the kernel of \(T_i\) restricted to \(\ker T_{<i}\).
Use [relative inverses on affiliated columns](Yin_C_A0837_v1.md#systems-on-affiliated-columns) for all these summands.
By telescoping,
\(\sum_i q_i(X)=bh\).
Fix a slot \(i\) with \(q_i(X)\ge bh/H\), and write \(q=q_i(X)\).
Let \(Q(Y)\) project onto \(W_i(Y)\).

We verify that the orthogonal projections onto \(V_i\) and \(W_i\) have joint convergence of their entries from \(X_j\) to \(X\).
The system for \(V_i\) retains \(v\) and uses the equations
\[
                            v-Tu=0,\qquad T_{<i}u=0 .
\]
The total rank is \((a+b)H+\operatorname{rk}T_{<i}\) by eliminating \(v\).
The witness rank is \(bh\), since \(T\) is injective.
For \(W_i\) retain only \(y=T_i u\) with the equations
\[
                         y-T_i u=0,\qquad T_{<i}u=0 .
\]
The total rank is \(a+b+\operatorname{rk}T_{<i}\) and the witness rank is \(\operatorname{rk}T_{\le i}\).
These ranks converge by the hypothesis at sizes at most \(N\), since only the ranks of the stacks of \(T\) remain after these identities.
The systems themselves may have larger dimensions.
We use convergence of slopes at all fixed sizes.
The [projected system criterion of C964](Yin_C_A0964_v1.md#decision-reviewed-pointwise-graphs) now gives the joint convergence, including \({\rm t}(Q(X_j))\to q\).

### Evaluating at the moving site

Write \(R(Y)\) for the projection onto \(V_i(Y)\), \(\pi_l\) for the coordinate map at slot \(l\), and
\[
                          D(Y)=\pi_i R(Y)\pi_i^* .
\]
It is a positive contraction of support \(Q(Y)\).
Indeed it is the product of \(\pi_i R\) and its adjoint, and \(\pi_i R\) has image \(W_i\).
For \(Y=X_j\) or \(X\) the matrix
\[
                 \sum_{l\ge i} \frac{f_l(z_j)}{f_i(z_j)}\,
                                 \pi_l R(Y)\pi_i^*
\]
has image in the graph of \(L(z_j,Y)\).
This is just (7) evaluated at \(z_j\) and divided by \(f_i(z_j)\), since the preceding slots vanish on \(V_i\).
Every summand before multiplying by the scalar has norm at most one.
Writing \(P_j(Y)\) for that graph projection, we obtain
\[
         \|(I-P_j(Y))D(Y)\|\le
                       \sum_{l>i}|f_l(z_j)/f_i(z_j)|\to0             \tag{9}
\]
by (5), without selecting preimages of vectors in \(W_i\).

Put \(h_\delta(t)=t/(t+\delta)\) for \(\delta>0\).
The joint moments just proved imply, by continuous approximation on \([0,1]\), that
\[
       \|Q(X_j)-h_\delta(D(X_j))\|_2^2
       \longrightarrow q-2{\rm t}(h_\delta(D(X)))+
                                     {\rm t}(h_\delta(D(X))^2).
\]
Here \(Q(Y)h_\delta(D(Y))=h_\delta(D(Y))\).
The right side tends to zero as \(\delta\downarrow0\) by the support identity.
For fixed \(\delta\), (9) holds with \(D\) replaced by \(h_\delta(D)\) and the upper bound divided by \(\delta\).
The same reasoning applies to the constant sequence \(X\).
This gives (4) with \(Q_j=Q(X_j)\) and \(Q=Q(X)\), since \({\rm t}(P_j(Y))=b\) implies \(q\le b\) by the asymptotic inclusion, and (6) gives the other bound.

### Comparing the two input corners

Let \(E\) project to the input coordinates.
For \(Y=X_j\) or \(X\),
\[
             P_j(Y)Q(Y)P_j(Y)\le P_j(Y),\qquad
           \|P_j(Y)Q(Y)P_j(Y)-Q(Y)\|_1\to0
\]
by (4), expansion of the difference and the fixed finite trace.
Hence the lower limit of \({\rm t}(E P_j(Y))\) is at least \({\rm t}(EQ)\).
Using \(I-E\) instead gives the upper limit at most \({\rm t}(EQ)+b-q\).
Both input traces, which are exactly \(r(L_j(X_j))\) and \(r(L_j(X))\), are therefore confined in the limit to a common interval of length \(b-q\le bs/(m+s)\).

If (3) failed one could choose a subsequence and pencils violating this bound by a fixed positive margin.
The extraction just proved would contradict it.
This proves (3), and letting \(m\to\infty\) under (1) gives (2).

## Current assessment

[Selected decision](#decision-reviewed-pointwise-uniformity)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T15:13 |
| status | open |
| reason | Remove the free field assumption from the comparison with a prescribed limit by requiring convergence of the actual ranks, and bound the size of the fixed rank tests needed at a prescribed accuracy. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Pointwise equivalence with unrestricted affine comparison at every affiliated tuple, finite rank test sizes, all stated consequences and a fixed large projected system approximating the moving graphs. |
| argument | [Argument](#argument) | Asymptotic ordering of a scalar basis, dimension comparison, coefficient systems and their exact ranks, evaluating compressed lifts at moving sites, support cutoffs, and a common interval for the two input traces. |
| dependency | [C964](Yin_C_A0964_v1.md#decision-reviewed-pointwise-graphs) | Joint convergence of fixed projected systems from fixed slopes and the two ranks, and the bounded moment formulation. |
| dependency | [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Range and kernel summands, projected system dimensions and graph input blocks. |
| dependency | [C958](Yin_C_A0958_v1.md#decision-reviewed-uniform-slopes) | Equivalences and consequences for fixed templates including the case with adjoints, and graph recovery on the moving test in C957. |
| dependency | [C957](Yin_C_A0957_v1.md#decision-reviewed-coalescing-labels) | Distinguishing fixed comparisons between two sequences from rank and slope convergence to the actual limiting law. |
| support | [C128](Yin_C_A0128_v1.md#interpolation-on-the-coordinate-ring) | Polynomial section dimension comparison. A finite count on the selected sites is given here. |
| support | [C965](Yin_C_A0965_v1.md#decision-reviewed-free-uniformity) | The earlier sufficient condition with only fixed slopes at a full tuple. |

### Decision reviewed-pointwise-uniformity

| Field | Value |
| --- | --- |
| date | 2026-12-20T15:18 |
| status | proved |
| reason | Compressing the fixed coefficient systems to a single leading slot gives a common interval for the two graph traces, with length tending to zero. No assumptions on the rank group of the limiting tuple are required. The source for the finite dimension bound is identified below. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Pointwise equivalence with unrestricted affine comparison at every affiliated tuple, finite rank test sizes, all stated consequences and a fixed large projected system approximating the moving graphs. |
| argument | [Argument](#argument) | Asymptotic ordering of a scalar basis, dimension comparison, coefficient systems and their exact ranks, evaluating compressed lifts at moving sites, support cutoffs, and a common interval for the two input traces. |
| dependency | [C964](Yin_C_A0964_v1.md#decision-reviewed-pointwise-graphs) | Joint convergence of fixed projected systems from fixed slopes and the two ranks, and the bounded moment formulation. |
| dependency | [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Range and kernel summands, projected system dimensions and graph input blocks. |
| dependency | [C958](Yin_C_A0958_v1.md#decision-reviewed-uniform-slopes) | Equivalences and consequences for fixed templates including the case with adjoints, and graph recovery on the moving test in C957. |
| dependency | [C957](Yin_C_A0957_v1.md#decision-reviewed-coalescing-labels) | Distinguishing fixed comparisons between two sequences from rank and slope convergence to the actual limiting law. |
| support | [C128](Yin_C_A0128_v1.md#interpolation-on-the-coordinate-ring) | Polynomial section dimension comparison. A finite count on the selected sites is given here. |
| support | [C965](Yin_C_A0965_v1.md#decision-reviewed-free-uniformity) | The earlier sufficient condition with only fixed slopes at a full tuple. |
| support | [BS15b](../audits/literature/BS15b/readme.md#yin) | Theorem 2.1, arXiv v1 p. 4, for (6) by homogenizing at the actual sites. This identifies the estimate proved directly here. |
| review | [R930](../audits/reviews/Yin_R_A0930_v1.md#finding) | The two criteria, finite size estimate, all systems and the joint tracial limits. The Hilbert function attribution was checked separately. |
