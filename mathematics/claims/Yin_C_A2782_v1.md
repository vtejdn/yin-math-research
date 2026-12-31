---
author: Yin
---

# Eliminating subgroups from a column equation with a logarithmic error

For [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md), an inverse column may be approximated by a sum of arbitrary affiliated columns over several subgroups, with integral multipliers on the left.
A difficulty is that large terms from the different subgroups can cancel.
We transfer such cancellations to a designated subgroup one step at a time.
In particular two locally indicable subgroups can be used without any condition on their intersection or on the graph of their cosets.
Neither their join nor the ambient group is assumed locally indicable.

## Statement

### Ordered subgroups

Take subgroups \(H_1,\ldots,H_l,H_{l+1}=K\) of any discrete group \(G\), allowing \(l=0\).
For \(i\le l\) assume \(H_i\) has a locally indicable subgroup of index at most \(j\), with \(j\ge1\).
Local indicability means that each nontrivial finitely generated subgroup maps onto the infinite cyclic group.
For each such \(i\) choose a parent \(p(i)>i\) among the indices, and suppose for some integer \(d\ge1\)
\[
       [H_i\cap H_h:H_i\cap H_h\cap H_{p(i)}]\le d
                                          \qquad(h>i).                \tag{1}
\]
There is no hypothesis on \(K\).
One can always add a last subgroup containing all pairwise intersections of the first \(l\) subgroups, and use it as every parent with \(d=1\).

Write \(M_H=\mathcal N(H)\) for the group von Neumann algebra in left convolution, \(U_H\) for the affiliated algebra, \(E_H\) for Fourier restriction, and \(\mathrm t\) for the regular probability trace summed over matrix diagonals.
Use closed affiliated operations and the relative inverse \(A^\dagger\) between supports, zero on \(\ker A^*\).
Put
\[
  \begin{split}
      q_A&=A^\dagger A,\qquad
      D_s(Z)=\mathrm t\min\{1,|Z|^2/s^2\}\quad(s>0),\\
      J_T(Z)&=\mathrm t\min\{\log^+|Z|,T\}\quad(0\le T\le\infty),\\
      b_V(t)&=\mathrm t\mathbf1_{(0,t]}(|V|),\qquad
      L_-(V)=\int_0^1 b_V(t)\,\frac{dt}{t}=J_\infty(V^\dagger).
  \end{split}
\]
Both logarithmic tests omit zero.
All subgroup inclusions preserve the affiliated operations and spectral laws by decomposition on right cosets.

Let \(A=[A_1\ \cdots\ A_{l+1}]\) be an integral group-ring matrix over \(G\), of size \(m\) by \(n\), with block widths \(n_i\) summing to \(n\).
Allow empty blocks.
A trial is a stack \(Z=\operatorname{col}_i Z_i\), \(Z_i\in M_{n_i,q}(U_{H_i})\), with any common finite width \(q\ge1\).
Bound \(l,j,d,m,n\) and the number of occupied matrix position and group label pairs of \(A\).
Take \(B\ge2+\|A\|_{\ell^1}\) with total absolute coefficient sum.
Constants denoted by \(C\), allowed to increase, depend only on the indicated bounds.

### Transfer to the last subgroup

There exist an integral rectangular matrix \(A_0\) over \(K\) and a finite list \(\mathcal W\) of bounded matrices over group von Neumann algebras of locally indicable groups, chosen **before** the trial, \(q\) and the cutoffs, with
\[
  \begin{split}
      &\text{sizes, list length and number of occupied pairs of }A_0
                                  \text{ bounded by }C,\\
      &\|A_0\|_{\ell^1}\le B^C,\qquad \sum_{W\in\mathcal W}L_-(W)\le C\log B .
  \end{split}
\]
For \(s>0\), \(0<t\le1\) and every trial,
\[
   \boxed{\quad
     D_{B^C s/t^{2l+1}}(q_A Z)
          \le C\left(D_s(AZ)+b_{A_0}(t)
                         +\sum_{W\in\mathcal W} b_W(t)\right).\quad}    \tag{2}
\]
Consequently at every height \(0\le T\le\infty\),
\[
         J_T(q_A Z)\le C\big(\log B+J_T(AZ)+J_T(A_0^\dagger)\big).     \tag{3}
\]
If \(K\) also has a locally indicable subgroup of index at most \(j\), the last term can be absorbed into the logarithmic term after changing \(C\).
This includes two such subgroups with arbitrary intersection, using \(l=1\).
The input to each block can use any number of cosets within the bound on the format, since one can incorporate their representatives in the columns of \(A_i\).
The projection \(q_A\) is essential for ignoring changes inside the kernel.

## Argument

### Approximation on a covering list

We first detail the part of [C2066](Yin_C_A2066_v1.md#an-auxiliary-cover) needed here.
For two finite lists of left cosets let \(\mathcal S_1,\mathcal S_2\) be the sums of the corresponding translated affiliated spaces \(gU_H\), allowing different subgroups within each list.
Use these spaces entrywise.
Suppose the intersection of the unions is covered by \(h\) distinct left cosets of one subgroup \(L\), and let \(\mathcal B\) be their analogous sum.
For \(X\in\mathcal S_1,\ Y\in\mathcal S_2\), at each \(s>0\) there is \(X'\in\mathcal B\) with
\[
                         D_s(X-X')\le C D_s(X-Y),                     \tag{4}
\]
where the constant here depends only on the list lengths and \(h\).
We need a correction on the covering list, which can be larger than the actual intersection.
In particular \(L\) need not be abelian.
If a given list is empty, take \(X'=0\) in the applicable zero space or use \(Y=0\).

Here are the scope and amplification details.
Use [C1928 (4)–(8)](Yin_C_A1928_v1.md#one-independent-coordinate-per-tuple-and-list) with the two given lists.
For each pair \(I\) with nonempty intersection \(F_I\), take a fresh set of order-two lamps on each of the two left coset spaces, with \(G\) acting by translation.
The product of the lamps at the specified positions on the left and of the inverse lamps at the base positions on the right gives an involution \(T_I\).
On group labels from the group without these lamps the two-sided translation leaves the new lamps empty precisely over \(F_I\).
The commuting product \(\Lambda=\prod_I(1-T_I)\) satisfies \(D_s(\Lambda X)\le C D_s(X-Y)\) by those equations.
In fact the first list has zero error and the second uses \(Y\).
The proof uses the finite expansion, the sum and contraction bounds of C1928 (3), and removal of empty pairs by [C1931 (3)](Yin_C_A1931_v1.md#a-choice-for-conditional-cancellation).
They work on the whole square amplification, using normalized matrix trace and multiplying back by its size.
For rectangular inputs pad by zeros and afterwards compress to the original corner.

For the \(h\) covering cosets take a product \(R\) of independent differences of the same kind with just one lamp space per coset.
The argument to [C2066 (10)](Yin_C_A2066_v1.md#an-auxiliary-cover) gives \(D_s(RX)\le C D_s(X-Y)\).
Explicitly start with \(R\Lambda X\) and remove each factor \(1-T_I\).
With that factor removed let \(V\) denote the current expression, still containing \(R\).
It uses no lamps of index \(I\), and \(RV=2^h V\).
By the [single lamp argument](Yin_C_A2066_v1.md#one-independent-lamp-and-arbitrary-coefficients) there is a correction \(V_0\) in the translated affiliated space of the inverse image of \(F_I\) in the group without these lamps, with
\(D_s(V-V_0)\le C D_s(V-T_I V)\).
Indeed the two matrix algebras there have commuting Fourier restrictions and the intersection in the upper right corner gives precisely this coset.
The simultaneous cancellation estimate C1931 (3) has constants independent of matrix size.
Since the covering cosets cover \(F_I\), \(RV_0=0\), first on bounded right cutoffs by Fourier coefficients and then by convergence in measure.
Applying \(R\) to \(V-V_0\) proves the step.
This includes the empty cover with \(R\) the identity.

For \(h>0\) use [C1931 (13)](Yin_C_A1931_v1.md#a-bound-at-a-single-scale-for-the-union-of-cosets) on the single list of covering cosets, with index bound one and product \(R\).
This gives (4) as an infimum.
Its proof also works in the whole square amplification.
Indeed the orthogonality identity (11) sums entrywise, and (12) is the same restriction calculation with the matrix expectation, here with subgroup \(L\) itself in each nonempty symmetric difference.
The minimization uses the penalty in the matrix algebra over \(L\), varies by all self-adjoint contractions there and uses normalized trace.
The translated right cuts thus obey (15) with the same constants.
The join, trace tangent and final square completion in (16) and the following argument use only that trace, \(2^h\) terms and the operator bounds.
The correction \(\sum_j a_j E_L(a_j^{-1}Z_0)\) for the bounded cut in that proof still belongs to the matrix space on the covering list.
Hence neither the positive error bound nor passage to unbounded inputs by the rank of the discarded part involves the size after undoing trace normalization.
For a positive right side double the bound to obtain a choice.
For zero right side the list space is closed in measure by C1931 (8), entrywise for each finite matrix, so one can take \(X'=X\).

### One elimination

We will repeatedly cut a relative inverse.
For bounded \(V\), the part of \(V^\dagger\) of norm above \(1/t\) has rank at most \(b_V(t)\) by polar decomposition.
After multiplication on either side its contribution still has at most this rank.
Removing a summand of rank \(\rho\) changes \(D_s\) by at most \(\rho\), by intersection with its kernel and integration of the tail comparison.
Also \(D_s\) cannot increase under left or right contraction, and for a sum of \(r\) terms it is bounded by \(r^2\) times the sum of the \(D_s\)'s.
We use these [elementary comparisons](Yin_C_A1928_v1.md#elementary-scale-comparisons) throughout.

Suppose \(l\ge1\).
First replace \(H_1\) by its chosen locally indicable subgroup \(H\) of index at most \(j\).
Every affiliated entry over \(H_1\) expands on the left cosets of \(H\) there with entries in \(U_H\).
Indeed the bounded cutoffs have this expansion by Fourier restriction and the coefficient bound of [C1931 (8)](Yin_C_A1931_v1.md#coefficient-recovery-on-one-finite-list-of-d-cosets) permits passage in measure.
Write \(Z=F\widehat Z\), using a matrix \(F\) of translates for this expansion, identity on the later blocks.
The trial \(\widehat Z\) has first block over \(H\).
For \(\widehat A=AF\) we have
\(q_A Z=q_A F q_{\widehat A}\widehat Z\), since \(F\) takes the kernel of \(\widehat A\) into the kernel of \(A\).
All size and coefficient bounds change by bounded factors.
Also (1) persists for \(H\) by injection of coset sets.
Thus we may work from the start with \(H_1=H\) locally indicable and absorb \(\|F\|\) in the final threshold.

Write \(A=[D\ R_1]\), \(Z=\operatorname{col}(x,z)\) for the first block and all remaining blocks.
Let \(P=H_{p(1)}\), \(L=H\cap P\).
Use the left coset expansion
\[
           D=W D_0,\qquad W=[\,u_i I_m\,]_i,\qquad
                  D_0\text{ integral over }H
\]
with distinct \(u_i H\).
Zero blocks that contribute nothing can simply be dropped, since \(q_A\) vanishes there.
For \(D x\) use the covering list \(u_i H\), and for \(-R_1 z\) use the list of all cosets \(g H_h\) from the respective labels and later blocks.
Each nonempty intersection \(u_iH\cap g H_h\) is a left coset of \(H\cap H_h\).
By (1) it is covered by at most \(d\) cosets of \(L\) inside \(u_i H\), by first splitting over \(H\cap H_h\cap P\).
Collect these cosets \(f_j L\) without duplication.
For \(f_j L\subseteq u_i H\) put \(u_i^{-1}f_j I_m\) at block \((i,j)\) of the insertion matrix \(J\), using zero elsewhere.
Thus \(J\) is over \(\mathbb ZH\).
Equation (4) gives a stack \(y\) over \(U_L\) with
\[
      E=D_0 x-J y,\qquad
      D_s(E)+D_s(WJ y+R_1 z)\le C D_s(A Z).                            \tag{5}
\]
Indeed (4) controls \(W E\), and the second term follows by subtraction.
For the first use the distinct cosets in \(W\).
The polar and spectral argument of [C2770 (7)](Yin_C_A2770_v1.md#separating-cosets) gives the bound on the stack, with the column of polar factors now in blocks of \(m\) rows.
Its sum against the representatives has squared norm bounded by the number of blocks and its Gram has expectation equal to the initial projection.
Thus the proof of (7) there and integration of the upper tails work with no dependence on \(q\).

### Passing the remaining constraint to the parent

Put
\[
                 V=(I-D_0 D_0^\dagger)J,\qquad
                 Q=s(E_L(V^\dagger V)),
\]
using \(s(\cdot)\) for positive support in this formula.
For a nonempty insertion take \(a\) to be the number of columns of \(J\).
Use \(a\) copies of \(H\) freely amalgamated over \(L\), and stack the copies of \(V\) as \(S\).
As in [C2517 v2 (9)](Yin_C_A2517_v2.md#recovering-one-equation-over-the-intersection), [C1596 (2)](Yin_C_A1596_v1.md#statement) for \(V^*\) with trivial normal subgroup, coefficient ring \(\mathbb Z\) and index bound one gives
\[
                         Q=S^\dagger S,\qquad VQ=V.                   \tag{6}
\]
Indeed the initial support of the stack is the join of the initial supports and \(Q\) is in the common subgroup.
Part 2 of C1596 expresses \(Q\) by one of finitely many expressions over \(L\) using words there, integer parameters, arithmetic, adjoints and matrix relative inverses.
The formats are bounded by the prescribed data alone.
The amalgam is locally indicable by the fold with free kernel in C1596.
Apply [C1597 (2)](Yin_C_A1597_v1.md#statement) to each of \(S^*S,D_0^*D_0\) in its own group, using the identity weight.
The parameters are integers of size at most \(B^C\), and the two losses for the positive forms are twice those for the matrices.
This proves
\[
                   L_-(S)+L_-(D_0)\le C\log B .
\]
When there is no shared coset omit the variables \(y\), \(S,Q\) and their equations entirely.

Now \(Vy=-(I-D_0D_0^\dagger)E\).
Since \(y\) belongs to the actual intersection \(L\), every copied product with \(y\) has the original singular law there.
Thus \(D_s(S y)\le C D_s(E)\) by the sum bound applied to the embedded blocks.
Cutting \(S^\dagger\) in (6) gives
\[
                     D_{s/t}(Q y)\le b_S(t)+C D_s(E).                 \tag{7}
\]
The left side is computed entirely over \(L\).

Use as next equations \(WJ y+R_1 z=0\) and \(Qy=0\).
The latter can be written as integral equations by the [graph construction of C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns).
Keep exact graph equations and require the output variable to vanish in its own row.
For instance to represent \(v=X^\dagger w\) use \(v=X^*u\), \(X^*(Xv-w)=0\), introducing the intermediate variables for products.
The former equation puts \(v\) on the initial support and the latter uniquely prescribes its image there.
The graph of the adjoint can be formed by moving adjoints inwards, since \((X^\dagger)^*=(X^*)^\dagger\).
All new variables, including \(y\), are assigned to the parent block over \(P\).
For the trial take the graph variables over \(L\), where the values and witnesses exist by that construction.
For an exact kernel in the ambient affiliated algebra the same equations still enforce \(Qy=0\).
We obtain a new integral matrix \(A'\) and trial \(Z'\) on the remaining list with
\[
                D_{s/t}(A' Z')\le C\big(D_s(AZ)+b_S(t)\big),          \tag{8}
\]
by (5) and (7).
Its sizes and occupied pairs have bounds depending only on the fixed data.
The coefficient sum is bounded by \(B^C\), since a bounded number of operations on the original integer parameters costs at most a fixed power and words are single group elements.
These choices of equations do not use \(x,z,y\) or the cutoffs.

### Returning from the kernel

Let \(U\) send a new trial to \(\operatorname{col}(D_0^\dagger J y,z)\), ignoring the other auxiliary variables.
For any element of the kernel of \(A'\), (6) gives \(Vy=0\), even though this element need no longer be over the prescribed subgroups.
Hence \(D_0 D_0^\dagger J y=J y\) there, and the other equation gives \(A U=0\) on that kernel.
Consequently
\[
           q_A Z=q_A\binom{D_0^\dagger E}{0}+q_A U q_{A'} Z'.           \tag{9}
\]
Indeed the remaining part of \(x\) lies in \(\ker D_0\subseteq\ker D\).
For any \(w\ge s\), cutting \(D_0^\dagger\) above \(1/t\) in both terms gives
\[
       D_{C w/t}(q_A Z)\le
             C\big(D_s(AZ)+b_{D_0}(t)+D_w(q_{A'} Z')\big).              \tag{10}
\]
Use (5) for the first error and \(\|J\|\le C\) for the retained part of \(U\).
A bounded rescaling of the threshold also covers the initial finite-index expansion.

### Ending the induction

With just \(K\) left, decompose the remaining matrix on distinct left \(K\)-cosets as \(W_0 A_0\).
The stack \(A_0\) is over \(\mathbb ZK\).
Its output at the trial is controlled in \(D_s\) by that of \(W_0 A_0\) by the same coset separation used in (5).
Since \(\ker A_0\subseteq\ker(W_0 A_0)\), applying \(A_0^\dagger\) to this output and cutting above \(1/t\) proves (2) for \(l=0\).
For a zero matrix take a padded zero test, and the same convention applies if a system becomes empty.

At a general step use (2) for the later list at input threshold \(s/t\) in (8).
Its output threshold is at most \(B^C(s/t)/t^{2(l-1)+1}\), increasing \(C\) to cover the new coefficient bound.
Use this number as \(w\) in (10), and include \(S,D_0\) from this step in \(\mathcal W\).
This gives (2) with exponent \(2l+1\) and the stated bounds on the list.
An omitted first block costs no cut and the larger threshold still applies.

For any matrix with at most \(a\) rows, scalar integration gives
\[
        J_T(V)\le\int_0^T D_{e^u}(V)\,du\le J_T(V)+a/2 .
\]
Each positive singular value contributes its clipped positive logarithm and at most the integral of a decreasing exponential of rate two.
Integrate (2) with \(s=e^u,\ t=e^{-u}\), \(0\le u\le T\), first for finite \(T\).
The output log threshold is \(C\log B+(2l+2)u\), so omitting the initial interval in the variable of integration costs at most \(n C\log B\) before division by \(2l+2\).
This gives (3), since the integral of each \(b_V(e^{-u})\) is \(J_T(V^\dagger)\) by scalar integration.
Let \(T\) increase to infinity for the last case.
For a root with a locally indicable subgroup of the stated index use [C1271 (3)](Yin_C_A1271_v1.md#statement) for \(A_0\) and the bound on its positive logarithm from its norm and size.
This proves the last assertion.

## Current assessment

[Selected decision](#decision-reviewed-subgroup-elimination)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T17:42 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The ordered subgroup condition (1), the comparison (2) in arbitrary finite width, the same-height bound (3) and its stated specialization. |
| argument | [Argument](#argument) | Approximation on an enlarged intersection cover, relative inverse cuts, an integral graph over the parent and kernel recovery through every elimination. |
| dependency | [C2066](Yin_C_A2066_v1.md#decision-reviewed-ambient-correction) | Single lamp correction and argument through (10), stopped at the covering list. |
| dependency | [C1928](Yin_C_A1928_v1.md#decision-reviewed-finite-common-support) | Summed trace tail comparisons and mixed tuple differences through (8). |
| dependency | [C1931](Yin_C_A1931_v1.md#decision-reviewed-common-direction) | Cancellation (3), coset coordinates (8) and the one-list estimate (13), with the amplification argument given here. |
| dependency | [C2770](Yin_C_A2770_v1.md#decision-reviewed-logarithmic-splitting) | Distinct coset separation in (7), with the same argument for rectangular blocks. |
| dependency | [C1596](Yin_C_A1596_v1.md#decision-reviewed-finite-support-formulas) | Expectation support by copies and bounded regular expressions on the intersection, including local indicability of the amalgam. |
| dependency | [C1597](Yin_C_A1597_v1.md#decision-reviewed-positive-expectations) | Logarithmic bounds at (2) for positive Grams of regular expressions on locally indicable groups. |
| dependency | [C837](Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Finite graph systems for regular expressions on affiliated columns. |
| dependency | [C1271](Yin_C_A1271_v1.md#decision-reviewed-coefficient-heights) | Integral bound (3) for the last subgroup under the additional index hypothesis. |
| support | [C2517 v2](Yin_C_A2517_v2.md#decision-reviewed-unrestricted-stabilizers) | Comparison with (9) through (12) on double cosets. Here the shared variables belong to the actual intersection. |

### Decision reviewed-subgroup-elimination

| Field | Value |
| --- | --- |
| date | 2026-12-31T17:48 |
| status | proved |
| reason | R2768 verifies the estimates at arbitrary trial width, the correction on a covering list, the auxiliary graph equations and recovery of the original kernel. I corrected the nonmathematical locator for those equations in C837 as indicated there. The last subgroup requires its own loss estimate unless it too satisfies the index bound. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The ordered subgroup condition (1), the comparison (2) in arbitrary finite width, the same-height bound (3) and its stated specialization. |
| argument | [Argument](#argument) | Approximation on an enlarged intersection cover, relative inverse cuts, an integral graph over the parent and kernel recovery through every elimination. |
| dependency | [C2066](Yin_C_A2066_v1.md#decision-reviewed-ambient-correction) | Single lamp correction and argument through (10), stopped at the covering list. |
| dependency | [C1928](Yin_C_A1928_v1.md#decision-reviewed-finite-common-support) | Summed trace tail comparisons and mixed tuple differences through (8). |
| dependency | [C1931](Yin_C_A1931_v1.md#decision-reviewed-common-direction) | Cancellation (3), coset coordinates (8) and the one-list estimate (13), with the amplification argument given here. |
| dependency | [C2770](Yin_C_A2770_v1.md#decision-reviewed-logarithmic-splitting) | Distinct coset separation in (7), with the same argument for rectangular blocks. |
| dependency | [C1596](Yin_C_A1596_v1.md#decision-reviewed-finite-support-formulas) | Expectation support by copies and bounded regular expressions on the intersection, including local indicability of the amalgam. |
| dependency | [C1597](Yin_C_A1597_v1.md#decision-reviewed-positive-expectations) | Logarithmic bounds at (2) for positive Grams of regular expressions on locally indicable groups. |
| dependency | [C837](Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Finite graph systems for regular expressions on affiliated columns. |
| dependency | [C1271](Yin_C_A1271_v1.md#decision-reviewed-coefficient-heights) | Integral bound (3) for the last subgroup under the additional index hypothesis. |
| support | [C2517 v2](Yin_C_A2517_v2.md#decision-reviewed-unrestricted-stabilizers) | Comparison with (9) through (12) on double cosets. Here the shared variables belong to the actual intersection. |
| review | [R2768](../audits/reviews/Yin_R_A2768_v1.md#finding) | Isolated independent review of the entire statement and argument. The reviewer saw neighboring mathematical text while locating the specified passages but used only the assigned inputs. |
