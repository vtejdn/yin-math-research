---
author: Yin
---

# A unique height on torsion-free abelian subgroups and minimizers for subgroup metrics

The determinant sign on a group gives a compact family of subspace heights.
They can all be evaluated explicitly on every torsion-free abelian subgroup.
The lower bound comes from the two powers in [C731](Yin_C_A0731_v1.md#realizing-the-rows-over-the-original-group).
For the opposite bound one integral matrix will supply both a subspace and its complementary cost.
I use the resulting uniqueness to apply finite permutation twists confined to a subgroup.

I developed this argument on 22 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It permits a positive metric with entries in a group von Neumann algebra on an edge, in place of the scalar metric of [C730](Yin_C_A0730_v1.md#statement).

## Statement

### Value of every height on an abelian subgroup

Use left convolution of a discrete group \(J\), \(M_J=\mathcal N(J)\) with group trace summed on matrix diagonals, \(U_J=L^0(M_J)\), and let \(R_J,E_J\) be the actual star-regular closure of \(\mathbb QJ\) and its rank closure in \(U_J\).
For a subspace \(W\) write \(P_W\) for its orthogonal projection, and \(d(W)=\mathrm t P_W\) for its trace dimension.
Use closed images and sums.
A subspace over a ring means its projection has entries there.
Use the omitted-zero logarithm \(\mathcal P\) with the summed trace.

Assume \(D(J)\), nonnegativity of \(\mathcal P\) for every integral square group matrix.
Let \(h\) be **any** [height of C676, condition 2](Yin_C_A0676_v1.md#statement) on the subspaces over \(R_J\), and \(\bar h\) its lower semicontinuous extension by rank approximation as in [C731](Yin_C_A0731_v1.md#heights-in-the-rank-closure).
These heights exist by C676.

For any torsion-free abelian \(B\le J\) one has \(R_B=E_B=\operatorname{Frac}(\mathbb QB)\).
For a subspace \(W\) over this field choose a finitely generated subgroup \(B_0\le B\) on which it is defined and use free abelian coordinates \(X\) on \(B_0\).
For \(r=\dim W\) over the field, take exterior coordinates \(u\) of a basis, rescaled to a primitive vector of integral Laurent polynomials.
This means that its entries have no common nonunit factor in \(\mathbb Z[X^{\pm1}]\).
Take \(u=1\) for the zero subspace.
Then with Haar probability on the torus of \(X\),
\[
                   \boxed{\quad \bar h(W)=h(W)=
                                   \int\log\|u(x)\|_2\,dx .\quad}     \tag{1}
\]
In particular the value does not depend on the ambient group or height, or on the chosen finitely generated subgroup \(B_0\).

### Metrics over a subgroup

Now let \(A\le J\) be torsion-free abelian.
Write \(D=C_J(A)\) for its centralizer, and \(B=\Delta(D)\) for the subgroup of members with finite conjugacy class in \(D\).
Assume
\[
 \begin{split}
 &\text{every element of }J\text{ with finite }A\text{-conjugacy orbit commutes with }A,\\
 &B\text{ is torsion-free}.
 \end{split}                                                         \tag{2}
\]
In particular for torsion-free \(J\) this applies when \(A\) is central, and also when \(A\) is isolated, meaning \(g^m\in A\) for \(m>0\) implies \(g\in A\).
For the latter assertion, if \(g\) centralizes a finite-index subgroup of \(A\), then for every \(a\in A\) some power of \(gag^{-1}\) equals the same power of \(a\).
Isolation places \(gag^{-1}\) in \(A\), and torsion-freeness there gives equality.

Take a positive boundedly invertible \(C\in M_n(M_A)\), with \(n\ge1\).
Write \(\ell=\mathrm t\log\) and \(\ell_W(C)=\mathrm t_W\log(P_W C P_W|_W)\), with inherited trace.
Set \(J_C(W)=2h(W)+\ell_W(C)\).
Then at every real \(t\)
\[
 \inf_{W\ {\rm over}\ R_J}\big(J_C(W)+t d(W)\big)
      =\min_{S\ {\rm over}\ \operatorname{Frac}(\mathbb QA)}
                         \big(J_C(S)+t d(S)\big).                   \tag{3}
\]
Use on the right the common height (1).
There is a decreasing family \(S_t\) of such minimizers determined on \(A\) alone, with finitely many distinct members, zero for \(t>\max(0,\log\|C^{-1}\|)\).
The same family works in every ambient group satisfying the hypotheses with the given inclusion.
One has
\[
 \begin{split}
   \int_0^\infty d(S_t)\,dt&\ge-\ell(C),\\
   \ell(T^*T+C)-\ell(C)&\ge
             \int_0^\infty r(TP_{S_t})\,dt
 \end{split}                                                         \tag{4}
\]
for every rectangular integral matrix \(T\) over \(J\) with these inputs, with \(r\) denoting regular rank.

The same assertions (3)–(4) hold for a block diagonal metric whose separate diagonal blocks are of the indicated form for possibly different subgroups \(A\) satisfying (2) in \(J\).
On the right use block sums of trials, taking a minimizer separately in each block.
Also allowed are blocks with \(A\) trivial and a real symmetric scalar metric, without (2) on that block, using the common fixed height of [C731](Yin_C_A0731_v1.md#statement) for \(J\) when this exception is used.

## Argument

### Both sides of the height formula

For a torsion-free abelian group the Fourier representation sends a nonzero group polynomial to a Laurent polynomial on the dual of a finitely generated free abelian subgroup.
It has zero set of Haar measure zero, and integrable logarithm of its modulus, by [the circle calculation of C566](Yin_C_A0566_v1.md#logarithms-on-finitely-generated-subgroups).
The restriction of Haar measure here is Haar by the vanishing integrals of all nonidentity monomials.
Thus the fraction field embeds, is a star-regular ring and is rank closed since distinct elements have distance one.
This proves the assertion about \(R_B,E_B\), with matrix dimensions computed by ordinary elimination.
The subspaces are exactly those given over the fraction field, since the Gram inverse of a column basis gives its orthogonal projection.

In (1) the logarithm is integrable by a nonzero coordinate and the upper bound on the torus.
By [C731 (13)](Yin_C_A0731_v1.md#realizing-the-rows-over-the-original-group), \(\bar h(W)\) is at least the displayed integral.
More precisely, take the component with trivial finite group, number field \(\mathbb Q\), \(e=1\) and previous projection zero in [C731 (5)](Yin_C_A0731_v1.md#conditioning-on-disjoint-projections).
Multiply by a Laurent monomial to make the exterior vector polynomial with no common variable factor.
Its content ideal is the unit ideal and the coordinates have no common nonconstant factor over \(\mathbb Q\), by primitivity and Gauss's lemma.
The tests in (13) on repeated copies have logarithm per copy at most \(-\int\log\|u\|_2+o(1)\).
Apply (5) with \(\bar h(1)=0\), using \(\bar h(W)\le h(W)<\infty\), and pass to the limit.
The zero case is immediate.

Suppose \(r\ge1\).
Form an integral matrix \(T\) over \(B_0\) with columns the contractions of \(u\) by every coordinate exterior \((r-1)\)-form.
In the row at coordinate \(j\) and column for the index set \(I\) its entry is zero if \(j\in I\) and otherwise \(\pm u_{I\cup\{j\}}\), with the exterior sign.
Its image is \(W\).
Indeed the contractions of a decomposable vector belong to that subspace, and for each \(r\)-set \(L\) with \(u_L\ne0\) the columns indexed by \(L\setminus\{j\}\), \(j\in L\), on the rows in \(L\) give determinant \(\pm u_L^r\).
Thus the matrix of all maximal minors has no common nonunit divisor.
Since the \(r\)-th exterior matrix has rank one with image the line of \(u\), write it as
\[
                                u v^{\mathsf T}.
\]
The entries of \(v\) are integral Laurent polynomials by primitivity of \(u\), clearing each reduced denominator in the unique factorization domain.
They too are primitive by the minors just found.
Applying the involution to the entries of \(v\) gives exterior coordinates for the image of \(T^*\), still primitive.
At almost every character the product of the positive singular values of \(T\) is the norm of the exterior matrix, hence \(\|u\|_2\|v\|_2\).
Consequently
\[
 \begin{split}
   h(W)+h(\operatorname{im} T^*)&=
          h(\operatorname{im} T)+h(\ker T)\\
       &\le\mathcal P(T)=
                 \int\log\|u\|_2+\int\log\|v\|_2 .
 \end{split}
\]
The equality on the left uses complementation and the inequality is [C676 (1)](Yin_C_A0676_v1.md#statement) on the full input.
By the lower bound for \(\bar h\) already proved, both contributions must attain equality separately.
This proves (1).

### Locating a minimizing projection

Use the [change of inner product and submodularity of C730 (4)–(5)](Yin_C_A0730_v1.md#changing-the-inner-product) with positive boundedly invertible metrics in matrices over \(M_J\).
The proof there applies unchanged.
It uses only the bounded metric isomorphisms in the ambient von Neumann algebra, the logarithm of their restrictions computed by compression, and additivity on compositions and triangular maps on the indicated supports.
For addition with source metric \(C\oplus C\) and target metric \(C\) the transformed map is still addition on the two transformed subspaces.
For projection onto a coordinate block with matching block metrics the transformed map is contractive.
In particular \(J_C\) is submodular, and the infimum on the left of (3) for a block diagonal metric is the sum of those for its blocks.
For the lower bound project onto the first block, using (4) of C730 on the trial and adding the dimension terms for the image and the kernel.
Proceed on the remaining blocks.
For the upper bound take direct sums of trials.
In particular \(m\) identical blocks multiply the infimum by \(m\).

Write \(j_C(t)\) for the left side of (3).
At a point of differentiability of this finite concave Lipschitz function, every minimizing sequence has the same limit projection \(P\) in rank distance over \(E_J\).
This is [C730, almost minimizing projections](Yin_C_A0730_v1.md#almost-minimizing-projections), using just submodularity, the dimension formula and the metric bounds.
The height is invariant under every inner automorphism by [C676](Yin_C_A0676_v1.md#invariance-and-restrictions).
Conjugation by each member of \(D\) preserves the metric since it fixes \(A\) pointwise.
Thus \(P\) commutes entrywise with \(D\).

As \(A\le D\), the Fourier coefficients of each entry are constant on the conjugacy orbits under \(A\).
Square summability and (2) put their support in \(D\).
Commutation with \(D\) then puts the support in \(B=\Delta(D)\).
This is an abelian group.
Indeed each finitely generated subgroup of \(B\) has finite-index center and its commutators have finite order by [the finite-index center calculation of C412](Yin_C_A0412_v1.md#the-fourier-support-of-a-central-projection).
Use the second condition in (2).
It contains \(A\), central in \(D\).

Now [C725 (4)](Yin_C_A0725_v1.md#statement) using [C724](Yin_C_A0724_v1.md#statement) for \(D(J)\) and the abelian subgroup \(B\) gives
\[
                       E_J\cap U_B=E_B=\operatorname{Frac}(\mathbb QB).
\]
Thus \(P\) is already a trial over \(R_J\).
The metric term at a projection \(Q\) is the trace logarithm of \(QCQ+1-Q\).
It is continuous for rank convergence of projections by their uniform norm bound, convergence in trace square norm and uniform polynomial approximation to the logarithm on the common compact positive interval.
The dimension is continuous as well.
Definition of \(\bar h\) gives \(2\bar h(P)+\ell_P(C)+t d(P)\le j_C(t)\), identifying a projection with its range.
By (1), \(h(P)=\bar h(P)\), so \(P\) actually minimizes.

### Twisting inside the abelian subgroup

Choose finitely generated \(B_0\le B\) carrying the entries of \(P\), and work in the abelian subgroup \(B'=A B_0\).
Here \(B'/A\) is finitely generated abelian.
Take any permutation representation \(\pi\) of this quotient of degree \(m\).
On \(B'\) use \(b\mapsto b\otimes\pi(bA)\), writing \(\Delta_\pi\) for the corresponding map of operators.
By [the permutation twist of C730](Yin_C_A0730_v1.md#the-center-and-finite-twists), applied just on \(B'\), \(m^{-1}h\circ\Delta_\pi\) is a height on \(B'\).
In fact the permutation on the fiber at \(x\) given by \(\pi(xA)\) implements the map on the regular amplification, so traces multiply by \(m\), and integral matrices still have integral entries.
Here \(h\) restricts to \(B'\) by C676.
Equation (1) shows that there is only one possible height on \(B'\).
It follows that
\[
                        h(\Delta_\pi P)=m h(P).
\]
No extension of \(\pi\) to \(J\) is required.

The metric \(C\) is carried to \(C\otimes I_m\) because \(\pi\) is trivial on \(A\).
Thus the metric term also multiplies by \(m\), and both \(\Delta_\pi P\) and \(P\otimes I_m\) minimize in the amplified problem over \(J\).
The amplified infimum function is \(m j_C\), so differentiability at the same \(t\) gives equality of the two projections by uniqueness.
Fourier coefficients now put the support of \(P\) in the preimage of \(\ker\pi\).
The regular permutations of finite quotients of \(B'/A\) separate its elements, by reduction modulo integers on the free abelian part and projection to the finite part.
Thus \(P\) is over \(U_A\), and [C725 (4)](Yin_C_A0725_v1.md#statement) for \(A\) puts it over \(\operatorname{Frac}(\mathbb QA)\).

### Common minimizers and integration

This proves equality of the two infima in (3) at every differentiability point.
Those points are dense and both functions are Lipschitz, giving equality for every \(t\).
On the smaller field the dimensions are integers between zero and \(n\), so the lower envelope of the infima by dimension is piecewise linear with finitely many slopes.
On each open linearity interval a trial attaining at an interior differentiability point attains throughout the closed interval, by the slope there.
At a breakpoint use either adjacent trial.
Submodularity gives nesting for two distinct parameters.
Indeed for minimizers \(V,W\) at \(t<s\), test \(V+W\) at \(t\) and \(V\cap W\) at \(s\).
The sum of their objectives is at most the original sum minus \((s-t)(d(W)-d(V\cap W))\).
Minimality forces \(W\subseteq V\).
This gives a decreasing family \(S_t\) independent of the ambient group by (1) and the metric compression on the subgroup.
The bound for its vanishing follows from nonnegativity of the height and the inverse norm of \(C\).

For block sums take the individual families and their direct sums using the block infimum identity.
For the scalar exception use [C731 (1)](Yin_C_A0731_v1.md#statement) with its common fixed height, for which the other arguments still hold.
We have in all these cases, by integrating the slopes,
\[
                 J_C(S_0)=j_C(0)=-\int_0^\infty d(S_t)\,dt .
\]
The full input trial gives \(j_C(0)\le\ell(C)\).
For a subspace \(W\) over \(R_J\), [the integral argument of C730](Yin_C_A0730_v1.md#the-integral-inequalities) gives
\[
                     J_C(W)\ge-\int_0^\infty d(W\cap S_t)\,dt .
\]
Indeed in the infimum over trials below \(W\), intersection with \(S_t\) cannot increase the objective by submodularity and optimality.
Thus the increase in that infimum from \(t\) to \(t+a\) is at most \(a\,d(W\cap S_t)\) for \(a>0\).
Sum the differences up to the interval on which the infimum is zero.

Finally set \(K=S_0\cap\ker T\).
The compression of \(T^*T+C\) to \(S_0\), followed by the Schur pivot on \(K\), gives as in the same argument
\[
           \ell(T^*T+C)-\ell(C)\ \ge\
                     \ell_K(C)+2\mathcal P(TP_{S_0})-\ell_{S_0}(C)
                      \ \ge\ J_C(K)-J_C(S_0).
\]
The compression comparison uses that the inverse of the compressed metric, extended by zero, is at most \(C^{-1}\).
The remaining Schur complement dominates the Gram operator of the restriction off \(K\), and the last inequality uses C676 (1) and the nonnegative image height.
Since \(S_t\subseteq S_0\) for \(t\ge0\), the difference \(d(S_t)-d(K\cap S_t)\) is \(r(TP_{S_t})\).
This proves (4).

## Current assessment

[Selected decision](#decision-reviewed-abelian-metrics)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T17:08 |
| status | open |
| reason | The primitive exterior matrix, the restriction of heights, the minimization with twists and the integrated block estimates await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Common value and lower semicontinuous extension in (1), the examples and all metric and block assertions in (2)–(4). |
| argument | [Argument](#argument) | The two bounds on height, location and attainment of the minimum, permutation twists within the abelian subgroup and integration. |
| dependency | [C676](Yin_C_A0676_v1.md#statement) | Existence, restriction, invariance, additivity and the height inequality. |
| dependency | [C566](Yin_C_A0566_v1.md#logarithms-on-finitely-generated-subgroups) | Nonzero Laurent polynomials and integrability of the logarithm on the torus. |
| dependency | [C731](Yin_C_A0731_v1.md#decision-reviewed-arbitrary-groups) | Extension by rank approximation, the lower bound from (5) and (13) on the trivial finite component, and the scalar exception. |
| dependency | [C730](Yin_C_A0730_v1.md#changing-the-inner-product) | Metric changes and submodularity, the near-minimum argument, permutation action and integral comparisons with the indicated substitutions. |
| dependency | [C412](Yin_C_A0412_v1.md#the-fourier-support-of-a-central-projection) | Torsion of commutators in a finitely generated group with finite-index center. |
| dependency | [C724](Yin_C_A0724_v1.md#statement) | Complex filtration comparison for both abelian subgroups. |
| dependency | [C725](Yin_C_A0725_v1.md#statement) | Descent in the rational rank closure for the same two subgroups. |

### Decision reviewed-abelian-metrics

| Field | Value |
| --- | --- |
| date | 2026-12-22T17:14 |
| status | proved |
| reason | The primitive contraction matrix supplies both equalities in (1). R1237 also checks that the actual minimum allows twisting inside the abelian subgroup and verifies the common families for the block inequalities. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Common value and lower semicontinuous extension in (1), the examples and all metric and block assertions in (2)–(4). |
| argument | [Argument](#argument) | The two bounds on height, location and attainment of the minimum, permutation twists within the abelian subgroup and integration. |
| dependency | [C676](Yin_C_A0676_v1.md#statement) | Existence, restriction, invariance, additivity and the height inequality. |
| dependency | [C566](Yin_C_A0566_v1.md#logarithms-on-finitely-generated-subgroups) | Nonzero Laurent polynomials and integrability of the logarithm on the torus. |
| dependency | [C731](Yin_C_A0731_v1.md#decision-reviewed-arbitrary-groups) | Extension by rank approximation, the lower bound from (5) and (13) on the trivial finite component, and the scalar exception. |
| dependency | [C730](Yin_C_A0730_v1.md#changing-the-inner-product) | Metric changes and submodularity, the near-minimum argument, permutation action and integral comparisons with the indicated substitutions. |
| dependency | [C412](Yin_C_A0412_v1.md#the-fourier-support-of-a-central-projection) | Torsion of commutators in a finitely generated group with finite-index center. |
| dependency | [C724](Yin_C_A0724_v1.md#statement) | Complex filtration comparison for both abelian subgroups. |
| dependency | [C725](Yin_C_A0725_v1.md#statement) | Descent in the rational rank closure for the same two subgroups. |
| review | [R1237](../audits/reviews/Yin_R_A1237_v1.md#finding) | All height, twist, projection and integral assertions including the height choice for exceptional scalar blocks. |
