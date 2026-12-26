---
author: Yin
---

# Simultaneous approximation on finite unions of cosets with finite common part

Let each of several lists give a sum of arbitrary affiliated coefficients on subgroup cosets.
Within a list, even subgroups with very large but infinite-index intersections are allowed.
If the common part of the unions is a finite set \(F\), every element simultaneously approximable in measure by the lists is a finite sum supported on \(F\).
More precisely, one correction supported on \(F\) suffices for all singular-value scales, even if the approximants can change at every scale.

I obtained the result on 26 December 2026 UTC for Yin's [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions), also for [A0001](../tasks/Yin_T_A0001_v1.md#contract) and [A0003](../tasks/Yin_T_A0003_v3.md#contract) along [S13](../strategies/Yin_S_A0013.md#next-discriminating-step-and-decision-conditions).
One source of two lists is the positive equation in [C1926 (6)](Yin_C_A1926_v1.md#the-group-ring-numerator).
The [finite intersection estimate of C581](Yin_C_A0581_v1.md#traces-of-intersections-of-large-spectral-subspaces) applies to a single list of separated subgroups.
The step here introduces independent order-two lamps on coset spaces to obtain such a list from simultaneous conditions.
For empty coset intersections the corresponding subgroups may still have infinite intersection.
A two-coordinate use of [C1310 v2](Yin_C_A1310_v2.md#statement) removes just those differences first.

## Statement

Let \(G\) be any discrete group.
Use left convolution, canonical trace \(\tau\) and actual affiliated subgroup algebras \(U_H=L^0(\mathcal N(H))\subseteq U_G\).
Take finitely many nonempty finite lists of left cosets \(C_{ai}=g_{ai}H_{ai}\), with list index \(1\le a\le r\), \(r\ge1\), and \(1\le i\le n_a\).
Put
\[
  \mathcal S_a=\sum_{i=1}^{n_a}g_{ai} U_{H_{ai}},\qquad
  F=\bigcap_{a=1}^r\bigcup_{i=1}^{n_a}C_{ai}.
\]
Suppose \(F\) is finite, possibly empty.
Let \(\mathbb C[F]\) denote just the vector space of finite sums supported on \(F\).
For \(t>0\) put
\[
                 D_t(X)=\tau\min(1,|X|^2/t^2).
\]

There is a constant \(C\) depending only on the list lengths and \(|F|\) such that **for each** \(X\in U_G\) **one** \(B\in\mathbb C[F]\) satisfies
\[
        \boxed{\quad D_t(X-B)\le C\sum_{a=1}^r
                      \inf_{V\in\mathcal S_a} D_t(X-V)
                        \quad\text{for all }t>0.\quad}                \tag{1}
\]
Consequently
\[
             \bigcap_{a=1}^r\overline{\mathcal S_a}^{\,\mathrm{measure}}
                              =\mathbb C[F].                          \tag{2}
\]
With this same \(B\), inequality (1) holds with a possible change of constant when \(D_t\) is replaced by any one of
\[
          \operatorname{rk}X,\qquad
          \tau|X|^p\quad(0<p\le2),\qquad
          \tau\log(1+|X|^2/t^2).
\]
Here the notation displays the functionals on a generic argument \(X\), and the power estimate may depend on \(p\).
For example, if \(X\) differs from an element of each list sum by a term with integrable positive logarithm, then \(X\) itself has integrable positive logarithm.
For a family of such tests at bounded lengths and bounded \(|F|\), uniform logarithmic control follows after subtracting the individual corrections.
An arbitrary growing coefficient in \(\mathbb C[F]\) precludes the corresponding assertion with no subtraction when \(F\ne\varnothing\).
All statements extend to rectangular matrices of a fixed size with summed traces, allowing dependence of the constant on the size.

## Argument

### Elementary scale comparisons

Write \(F_X(t)=\tau\mathbf1_{(t,\infty)}(|X|)\).
The low spaces of finitely many operators meet in codimension at most the sum of their codimensions.
On this intersection the sum has norm at most the sum of the cutoffs, giving
\[
  F_{\sum_{i=1}^m X_i}(ms)\le\sum_i F_{X_i}(s),\qquad
  D_t(X)=\int_0^1 F_X(t\sqrt v)\,dv .
\]
Here and below codimension is trace dimension.
The first inequality follows by intersecting with the high spectral space of the sum.
In particular
\[
       D_t(\textstyle\sum_i X_i)\le m^2\sum_i D_t(X_i),\qquad
       D_t(X+Y)\le D_t(X)+\operatorname{rk}Y ,                         \tag{3}
\]
where the second comparison uses the kernel of \(Y\) and leaves the other cutoff unchanged.
Multiplication on the left or right by a contraction cannot increase \(D_t\), using the low spaces and adjoints.
The topology of [convergence in measure](../audits/literature/FK86/Yin_U001.md#measure-topology-interface) at zero is given by \(D_1\) tending to zero, equivalently \(D_t\) tending to zero at any fixed positive \(t\), by spectral calculus.
All embeddings of subgroup operators preserve their laws by [right coset decomposition](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients).
We also use (3) and its proof for summed matrix traces.

### One independent coordinate per tuple and list

Let \(\mathcal I=\prod_{a=1}^r\{1,\ldots,n_a\}\).
For \(I=(i_1,\ldots,i_r)\in\mathcal I\) set
\[
                        F_I=\bigcap_a C_{a i_a}.
\]
Thus \(F=\bigcup_I F_I\).
Form an auxiliary group \(\widetilde G=L\rtimes G\) where \(L\) is the direct sum of groups of order two indexed by
\[
               (I,a,x),\qquad I\in\mathcal I,\quad
                       1\le a\le r,\quad x\in G/H_{a i_a}.
\]
The action of \(G\) on the last coordinate is left translation.
Write \(u_{Ia}\) for the lamp at \(x=g_{a i_a}H_{a i_a}\) and \(v_{Ia}\) for that at \(x=H_{a i_a}\), identifying lamps with group unitaries.
Thus
\[
                     u_{Ia} g v_{Ia}^{-1}=g
                            \quad\Longleftrightarrow\quad
                                  g\in C_{a i_a}\qquad (g\in G).         \tag{4}
\]
The auxiliary group is only used for trace comparisons and is allowed to have torsion.

On \(U_{\widetilde G}\) let \(T_{Ia}(X)=u_{Ia}Xv_{Ia}^{-1}\).
These are commuting linear involutions, preserving all singular laws.
For each slot \((a,i)\) put
\[
 \Pi_{ai}=\prod_{I:\ i_a=i}\frac{1+T_{Ia}}2,\qquad
 R_a=\prod_i(1-\Pi_{ai}),\qquad
 T_I=\prod_a T_{Ia},\qquad
 \Lambda_0=\prod_{I\in\mathcal I}(1-T_I).
\]
Here \(1\) denotes the identity map.
All the \(\Pi_{ai}\) are idempotents.
Every \(V\in g_{ai} U_{H_{ai}}\) is fixed by \(\Pi_{ai}\).
Indeed the corresponding \(v_{Ia}\) commutes with the subgroup \(H_{ai}\), hence with its affiliated algebra, and (4) applies to \(g_{ai}\).
So \(R_a\) kills \(\mathcal S_a\).

We have the operator identity
\[
                         \Lambda_0\prod_a(1-R_a)=0 .                  \tag{5}
\]
In each term after expanding the last product using \(1-R_a=1-\prod_i(1-\Pi_{ai})\), at least one idempotent occurs for each \(a\).
Choose one per list to form \(I\).
The term is fixed by every \(T_{Ia}\) for this \(I\), so the corresponding \(1-T_I\) kills it.
It follows by expanding the complement of \(\prod_a(1-R_a)\) that \(\Lambda_0 X\) is a sum of boundedly many scalar multiples of two-sided translates of the \(R_a X\), with bounds on counts and scalars depending only on the list lengths.
Since \(R_a X=R_a(X-V)\) separately for each \(V\in\mathcal S_a\), (3) gives
\[
                 D_t(\Lambda_0 X)\le C\sum_a
                         \inf_{V\in\mathcal S_a}D_t(X-V).            \tag{6}
\]
Constants denoted by \(C\) may increase and depend only on the stated parameters.

### Removing all the empty intersections

Fix \(I\) with \(F_I=\varnothing\).
Let \(A\le\widetilde G\) be generated by \(G\) and all the lamps with tuple index different from \(I\).
Write \(u=\prod_a u_{Ia}\), \(v=\prod_a v_{Ia}\).
Then \(A\) and \(u A v^{-1}\) as sets are disjoint.
Indeed for \(x\in A\) projecting to \(g\in G\), the tuple-\(I\) lamps of \(u x v^{-1}\) vanish precisely if \(g\in F_I\).
The other lamps cannot alter them.

For \(Y\in U_A\) we claim
\[
                         D_t(Y)\le C D_t(Y-uYv^{-1}).                 \tag{7}
\]
To see this take two von Neumann subalgebras of \(M_2(\mathcal N(\widetilde G))\),
\[
                  M_1=M_2(\mathcal N(A)),\qquad
                  M'_1=\operatorname{diag}(u,v) M_1
                                   \operatorname{diag}(u,v)^*.
\]
Their trace square projections act by Fourier restriction in each entry, with translated supports for \(M'_1\).
Thus the projections commute and their product is the projection onto the intersection.
Indeed on bounded matrices each order gives the same element fixed by the two expectations, and bounded matrices are dense in trace square norm.
The intersection is block diagonal, since the two upper right supports are disjoint and the lower left supports are their inverses.
Consequently these two algebras satisfy the orthogonality assumption of [C1310 v2 (1)](Yin_C_A1310_v2.md#statement) over the intersection.

Apply the single-scale conclusion there at \(t\) to the two matrices supported in entry \((1,2)\) with entries \(Y\) and \(-uYv^{-1}\).
The correcting elements over the intersection are block diagonal, so the first upper right corner is unchanged.
Compression to this corner, and
\[
         \tfrac12\min(1,x)\le x/(1+x)\le\min(1,x)\qquad(x\ge0),
\]
give (7) with the summed matrix trace.
The bound is independent of the orders or indices of the subgroups.

All the factors other than \(1-T_I\) in \(\Lambda_0\) applied to \(X\) give such a \(Y\).
Use (7) once per empty tuple, obtaining
\[
       \mathcal J=\{I:F_I\ne\varnothing\},\qquad
       \Lambda=\prod_{I\in\mathcal J}(1-T_I),\qquad
                       D_t(\Lambda X)\le C D_t(\Lambda_0 X).         \tag{8}
\]
If \(\mathcal J\) is empty, the product is the identity and (1) follows with \(B=0\).

### The remaining translates

Suppose \(l=|F|\ge1\) and put \(n=2^{|\mathcal J|}\).
On \(L^2(\mathcal N(G))\), writing \(P_F\) for restriction of Fourier coefficients to \(F\), we have the exact identity
\[
                       \|\Lambda W\|_2^2=n\|W-P_F W\|_2^2.            \tag{9}
\]
Indeed each \(g\in F\) is killed by one factor.
If \(g\notin F\), for each \(I\in\mathcal J\) at least one of its tuple-\(I\) lamps is changed by \(T_I\) acting on \(g\).
Different subsets give \(n\) distinct group elements in the expansion, all projecting to \(g\).
Different \(g\)'s therefore give disjoint sets.
The identity follows first for finite sums and then by trace square continuity.

For \(S\subseteq\mathcal J\), let \(u_S,v_S\) be the products of the corresponding left and right lamps over all \(a\).
The terms of \(\Lambda W\) are \(\pm u_S W v_S^{-1}\).
Their right spectral projections belong to the group algebras of \(G_S=v_S G v_S^{-1}\).
For distinct \(S,S'\), the subgroup \(G_S\cap G_{S'}\) has at most \(l\) elements.
Indeed projection onto \(G\) is injective on each such group, and a common element must project to a stabilizer of \(v_S^{-1}v_{S'}\).
Choose \(I\) in the symmetric difference.
The projected element fixes all \(H_{a i_a}\) as cosets for this \(I\), so belongs to \(\bigcap_a H_{a i_a}\).
This subgroup has cardinality \(|F_I|\), since \(F_I\) is a nonempty intersection of left cosets.
This is where empty intersections would have caused a problem.

We need a uniform version of the large projection argument.
For arbitrary \(W\in U_G\) put \(p=F_W(t)\), \(Y=\Lambda W\), \(y=F_Y(t)\).
For \(S\ne\varnothing\) let \(P_S\) be the right spectral projection above \(t\) of the corresponding term, and put \(P=\mathbf1_{(t,\infty)}(|W|)\).
These projections all have trace \(p\).
Each product of two at different positions has trace at most \(lp^2\), as only the common Fourier labels can contribute and every coefficient of a projection has modulus at most its trace.
For the latter bound insert the projection on both sides of the group unitary in the trace and use its norm one.

As in [C581 (9)](Yin_C_A0581_v1.md#traces-of-intersections-of-large-spectral-subspaces) set \(A=\sum_{S\ne\varnothing}P_S\), \(J\) its support, and \(Q=J\vee\mathbf1_{(t,\infty)}(|Y|)\).
Since \(\tau J\le\tau A\) and \(AJ=JA=A\),
\[
         \tau((A-J)^2)\le\tau(A^2-A)\le n^2 l p^2,\qquad
                  J\le 2A+(A-J)^2 .
\]
Thus \(\tau(PQ)\le (2n+n^2)lp^2+y\), using \(\tau(Q-J)\le y\).
On \(1-Q\) all other terms and the sum have norm at most \(t\), hence \(\|W(1-Q)\|\le nt\).
For \(R=\mathbf1_{(2nt,\infty)}(|W|)\le P\), multiplication by the partial inverse on that cut gives \(\|R(1-Q)\|\le1/2\).
Consequently
\[
           \tfrac34 F_W(2nt)\le \tau(RQ)\le \tau(PQ)
                                       \le (2n+n^2)lp^2+y .          \tag{10}
\]

### Distance to the finite space

Set \(d_t=\inf_{B\in\mathbb C[F]} D_t(X-B)\) and \(b_t=D_t(\Lambda X)\).
First we prove a uniform estimate for the infimum.
Fix any such \(B\), put \(W=X-B\), and note that \(\Lambda W=\Lambda X\).
By (10), discarding the right spectral part of \(W\) above \(2nt\) costs rank
\[
                        h\le C\big(D_t(W)^2+b_t\big).
\]
Call the remaining bounded operator \(W_0\).
Then \(\|\Lambda W_0\|\le 2n^2t\), and \(\Lambda W_0-\Lambda X\) has rank at most \(nh\).
By (3) and (9),
\[
     t^{-2}\|W_0-P_F W_0\|_2^2
       \le 4 n^3 D_t(\Lambda W_0)\le 4 n^3(b_t+n h).
\]
Indeed on the indicated norm interval the square divided by \(t^2\) is at most \(4n^4\) times the clipped square.
Using the new candidate \(B+P_F W_0\) in (3) gives \(d_t\le C(b_t+D_t(W)^2)\).
Take the infimum over \(B\) to obtain
\[
                              d_t\le C_0 (b_t+d_t^2),                \tag{11}
\]
with \(C_0\ge1\).

Both functions are nonincreasing and continuous on \(t>0\), since for \(s\le t\) their values at \(s\) are at most \((t/s)^2\) times those at \(t\), even after taking an infimum.
Both vanish at infinity in the sense of limits, for \(d_t\) by using \(B=0\).
If \(b_t<1/(4C_0^2)\), then \(d_t<1/(2C_0)\), since otherwise at some \(s\ge t\) the latter threshold would be attained, contradicting (11).
This gives \(d_t\le2 C_0 b_t\) there.
For other \(t\) use \(d_t\le1\).
Thus \(d_t\le C_1 b_t\) for all \(t\) with \(C_1=4 C_0^2\).

### One correction at all scales

For fixed \(t\), if \(d_t\) is sufficiently small depending only on \(l\), it is attained.
Indeed for \(A\in\mathbb C[F]\) we have \(\|A\|\le\sqrt l\|A\|_2\), by the coefficient sum bound.
Thus for \(A\ne0\)
\[
                 F_A(\|A\|_2/2)\ge 3/(4l)
\]
by integrating the square on the two parts of the spectrum.
On the other hand, two corrections with \(D_t(X-B)\le\delta\) have a difference with tail above \(2t\) at most \(2\delta\).
For \(2\delta<3/(4l)\) these corrections are bounded relative to one another in the finite-dimensional space.
A convergent subsequence of a minimizing sequence therefore suffices.
Here \(D_t\) is continuous under operator norm perturbations of the argument, since the singular tails at thresholds differing by at least the perturbation norm are ordered by the low space comparison, and we integrate at continuity points of the monotone tail.

If \(\Lambda X=0\) the infimum is zero and attainment at one scale gives \(X\in\mathbb C[F]\).
Otherwise \(b_t>0\) for all \(t\).
Fix a sufficiently small \(\eta>0\) depending only on \(l,C_1\) and take a minimizer \(B_t\) for each \(t\) with \(b_t\le\eta\).
Choose \(K>0\) so large that \(2C_1/K^2<3/(4l)\), decreasing \(\eta\) so that \(K\sqrt\eta\le1\).
Then
\[
              F_{X-B_t}(K t\sqrt{b_t})\le C_1/K^2.
\]
For \(s\le t\) in this range, the preceding comparison for a nonzero difference gives
\[
               \|B_s-B_t\|_2\le2 K(s\sqrt{b_s}+t\sqrt{b_t})
                                 \le4K t\sqrt{b_t},                  \tag{12}
\]
because \(t^2 b_t\) is nondecreasing.

If the range \(b_t\le\eta\) has a least scale, take its minimizer as \(B\).
Otherwise it is all positive scales and (12) gives a limit \(B\in\mathbb C[F]\) as \(s\) decreases to zero.
In either case (12) gives \(D_t(B-B_t)\le16K^2 b_t\) in the range.
By (3), \(D_t(X-B)\le C b_t\) there, and outside it use \(D_t(X-B)\le1\le b_t/\eta\).
Together with (6) and (8) this proves (1).

### Limits, logarithms and matrices

If every list approximates \(X\) in measure, (1) at \(t=1\) gives \(X=B\).
Every group element of \(F\) belongs to every list sum, giving the reverse inclusion of (2).

Choose one approximant \(V_a\in\mathcal S_a\) per list for all scales.
Letting \(t\) decrease to zero gives the rank inequality, and multiplying by \(t^2\) and letting \(t\) increase to infinity gives the second moment inequality.
For \(0<p<2\), integrating with weight \(t^{p-1}\,dt\) on the positive half-line gives the power inequality by scalar substitution, since the integral for the scalar \(1\) is finite and positive.
For the logarithmic assertion use
\[
   \int_t^\infty \min(1,x^2/s^2)\,\frac{ds}{s}
       =
       \begin{cases}
           x^2/(2t^2)&0\le x\le t,\\
           \log(x/t)+1/2&x>t .
       \end{cases}
\]
This is comparable by absolute constants to \(\log(1+x^2/t^2)\).
Spectral integration and finally independent infima give the stated consequences.
At \(t=1\) the last logarithm lies between \(2\log^+ x\) and \(2\log^+ x+\log 2\).
A fixed finite correction is bounded, so (3) and the same integration show the individual logarithmic assertion without a correction.

For a fixed rectangle apply (1) entrywise.
Compression to an entry cannot increase \(D_t\) with the summed trace by the low space comparison, adjoining zero coordinates as needed.
Summing the single-entry embeddings back into the matrix uses (3) with a size-dependent constant.
Taking the same matrix approximants for every entry gives the matrix bound, and the preceding limiting arguments apply unchanged.
The argument controls the common element only.
It need not separate the individual summands within one list, which can even cancel identically on a repeated coset.

## Current assessment

[Selected decision](#decision-reviewed-finite-common-support)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-26T09:00 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A common correction on the finite intersection, all scales, rank, powers, logarithms and approximation in measure. |
| argument | [Argument](#argument) | The independent coordinates, empty tuples, trace estimates and the minimizations through (12), including the rectangular case. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#decision-reviewed-subgroup-division-criterion) | Subgroup inclusion and preservation of singular laws. |
| dependency | [C1310 v2](Yin_C_A1310_v2.md#decision-reviewed-conditional-tails) | Single-scale bound for two terms over their common subalgebra, in the two-coordinate removal of an empty tuple. |
| dependency | [C581](Yin_C_A0581_v1.md#decision-reviewed-coset-sums) | Large projection method with the constants and estimates proved here for the lamp translates. |
| dependency | [FK86](../audits/literature/FK86/Yin_U001.md#measure-topology-interface) | Finite tracial measure topology and affiliated operations. |
| support | [C1926](Yin_C_A1926_v1.md#the-group-ring-numerator) | Origin of the simultaneous support question in the periodic product test. |

### Decision reviewed-finite-common-support

| Field | Value |
| --- | --- |
| date | 2026-12-26T09:05 |
| status | proved |
| reason | I accept the single correction at all scales, the equality in measure and the rank, power, logarithmic and matrix comparisons. For a family the corrected logarithmic bound is uniform when the right sides are uniformly bounded, with bounded list lengths, intersection sizes and matrix sizes. Individual finiteness alone gives no such family bound. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A common correction on the finite intersection, all scales, rank, powers, logarithms and approximation in measure. |
| argument | [Argument](#argument) | The independent coordinates, empty tuples, trace estimates and the minimizations through (12), including the rectangular case. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#decision-reviewed-subgroup-division-criterion) | Subgroup inclusion and preservation of singular laws. |
| dependency | [C1310 v2](Yin_C_A1310_v2.md#decision-reviewed-conditional-tails) | Single-scale bound for two terms over their common subalgebra, in the two-coordinate removal of an empty tuple. |
| dependency | [C581](Yin_C_A0581_v1.md#decision-reviewed-coset-sums) | Large projection method with the constants and estimates proved here for the lamp translates. |
| dependency | [FK86](../audits/literature/FK86/Yin_U001.md#measure-topology-interface) | Finite tracial measure topology and affiliated operations. |
| support | [C1926](Yin_C_A1926_v1.md#the-group-ring-numerator) | Origin of the simultaneous support question in the periodic product test. |
| review | [R1894](../audits/reviews/Yin_R_A1894_v1.md#finding) | Independent review of the entire comparison with the family quantifier and C1926 as motivation. |
