---
author: Yin
---

# A pole of the inverse Cauchy transform forces the missing variances to vanish

<a id="statement"></a>
## Arbitrarily many square terms and a neighborhood of matrix coefficients

For [Axis A.1](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) take any finite list of nonzero real \(\beta_j\), \(1\le j\le g\), and set
\[
                        P(x)=\sum_j\beta_j x_j^2 .
\]
Use the following finite test.
For each subset containing coefficients of both signs, one may multiply all its coefficients by the same sign.
Write \(a\) for the largest resulting positive coefficient on the subset and \(-b_l\) for its negative coefficients, with \(b_l>0\).
Require that some choice of sign gives
\[
                          \sum_l\frac{b_l}{a+b_l}\le1 .                \tag{1}
\]
Call the test strict when one can use \(<1\) for every such subset.
Equivalently one can successively choose a sign and discard the largest positive coefficient of that orientation under (1), with ties discarded together, until a single sign remains.
Indeed the test only gets easier on a subset containing one of the chosen largest coefficients in that orientation, since the opposite list can only shrink.
The equivalence also holds for the strict test.
In particular **one negative coefficient and any number of positive coefficients of arbitrary sizes always pass the strict test**.
Another example with a strict test has two coefficients \(-1\) and any number of positive coefficients all greater than one.

Use the [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) with centered strict upper entries of second absolute moment \(1/n\) in matrix units, any pseudovariances, and independent real diagonals satisfying (D-trunc).
Under (1), weak convergence of the mean empirical probabilities of \(P(W)\) to the free semicircular evaluation law forces (L-off) on **every** letter.
The same is true of any invertible complex affine change of the output.

For the strict test there is an \(\epsilon>0\) such that the converse also holds for all selfadjoint matrix quadratics
\[
                P'(x)=C+\sum_j L_jx_j+\sum_{j,k}B_{jk}x_jx_k,
                \qquad C=C^*,\ L_j=L_j^*,\ B_{jk}^*=B_{kj},
\]
on the same list, with
\[
              \|C\|,\ \|L_j\|,\ \|B_{jk}-\mathbf1_{\{j=k\}}\beta_j I\|
                                   \le\epsilon                         \tag{2}
\]
in operator norm.
One radius works for every fixed output order, with normalized trace and the respective free law.
The polynomial and its order stay fixed as the site size tends to infinity.

In all these assertions (L-off) is equivalent to weak convergence in probability, almost sure weak convergence under any given coupling, or almost sure weak convergence under every coupling.
The corresponding modes for the centered potentials and their disk norm errors are as in [the weak and potential implications](Yin_C_F0537_v1.md#modes), with the ordinary potentials included under bounded average raw diagonal second moments.
Even with just (D-trunc), ordinary local \(L^1\) convergence in probability implies necessity.
These statements use no assumptions on rates or on coupling across sizes.

<a id="uniform"></a>
## A uniform finite moment assertion in the strict case

Consider arbitrary finite site sets with uniform average \(E\).
For each letter take a symmetric table \(S_j(i,l)\in[0,1]\), acting by \((S_jh)(i)=E_l S_j(i,l)h(l)\).
Write \(J\) for the all-ones table, \(D_j=J-S_j\), \(d_j=D_j\mathbf1\),
\[
                  m_j=E d_j,\qquad \delta=\sum_j m_j .
\]
For \(M_k(P;S)\) use the [tree moment](Yin_C_F0824_v1.md#argument) of \(P^k\).
For each noncrossing pairing of like colors in an expanded word, start at a uniform root site.
Each opening of a pair of color \(j\) goes from the current site to a fresh independent uniform site with weight \(S_j(i,l)\), and its closing returns along that edge with no additional weight.
Average the product of the edge weights and multiply by the word coefficient, taking the normalized matrix trace for matrix coefficients.
Sum over the pairings and words, giving one for the empty scalar word.
Use \(M_k(P;J)\) when every table is full.
This is the free semicircular moment.

Under (1), on every sequence of such models,
\[
   M_k(P;S)-M_k(P;J)\to0\ \ \text{for each }k
                     \quad\Longrightarrow\quad \delta\to0 .          \tag{3}
\]
For the strict test there are a finite \(K\) and a constant \(c>0\) depending only on the list such that
\[
           \max_{1\le k\le K}|M_k(P;S)-M_k(P;J)|\ge c\delta            \tag{4}
\]
for **all** these finite models, independently of the number of sites or variance classes.
This is an existence result for a uniform order, with no numerical value claimed.
It tests the truncated variance profiles, not convergence of untruncated moments of the original random matrices.

<a id="formal"></a>
## The site equations near infinity

Write \(G(z)\) for the column of formal series whose value at site \(i\) is \(z^{-1}\) times the tree moment series at \(z^{-1}\) with root \(i\), including the constant one.
The [path recurrence](Yin_C_F0824_v1.md#paths) specializes to
\[
           \frac1{G(z)}=z-\sum_j S_j
                   \left(\frac{\beta_j}{1-\beta_j S_jG(z)}\right),    \tag{5}
\]
with vector arithmetic other than the table actions taken pointwise.
To check the specialization, give each word \(x_j^2\) a two-edge loop from state 0 through state \(j\), with weights \(z^{-1}\beta_j,1\).
A path of even length goes between states on the same side of this bipartition, so the paired path series between the two sides vanish.
The internal block is diagonal, since a first opening from \(j\) goes to 0 and a matching step back out of 0 returns to \(j\).
The internal diagonal path series is \(1/(1-\beta_j S_jG)\) by the first pair and the remaining internal path.
The first pair out of 0 gives the base series \(zG\) by a geometric sum, yielding (5).
This is an identity of finite table models for every site count.
In particular for full tables the scalar inverse series is
\[
                 z(t)=\frac1t+\sum_j \frac{\beta_j}{1-\beta_j t},
                       \qquad G(z(t))=t\mathbf1 .                     \tag{6}
\]

Suppose (3) fails and take a sequence with \(\delta\) bounded below by a positive constant.
For a failure of (4) instead take models with \(\delta>0\) whose first \(k\) errors are each smaller than \(\delta/k\), as \(k\to\infty\).
In both cases the errors at each fixed order are \(o(\delta)\).
Take subsequences with each \(m_j/\delta\) convergent.
Let \(I\) be the indices with positive limiting ratios.
The first moment gives \(\sum_j\beta_j m_j=o(\delta)\), so \(I\) has both signs.
Choose the overall sign in (1) for \(I\), changing both the full and tested polynomial if necessary.
Use these signed coefficients in (5)–(6).

We may first set \(S_j=J\) outside \(I\).
For a fixed pairing, replacing one occurrence of an edge weight by one costs at most \(m_j\) in the averaged product by telescoping, since its endpoints are independent uniform sites and the other weights lie in \([0,1]\).
This costs only \(o(\delta)\) in any fixed moment.
Keep \(\delta\) for the original sum.
By composition with (6),
\[
                 h_{\rm old}(t)=G(z(t))/t,\qquad
                   E h_{\rm old}(t)=1+o(\delta)
\]
coefficient by coefficient, with constant term one exactly.
All the site coefficients at each fixed order are bounded in sup norm independently of the size, by the finite tree sums and (6).

For a positive index \(j\in I\) put \(p_j=\beta_j t/(1-\beta_j t)\).
For a negative index \(l\in I\) put \(q_l=b_l t/(1+b_l t)\).
Consider the following equation with \(h(0)=\mathbf1\), writing the two sums just over these two parts of \(I\):
\[
 \begin{split}
 \frac1h=\Phi_t(h)={}&1-\sum_l q_l+
       \sum_j\left[p_j d_j+p_j^2 S_j
                         \left(\frac{D_j h}{1+p_j D_j h}\right)\right]
       +\sum_l b_l t S_l\left(\frac1{1+b_l t S_l h}\right).            \tag{7}
 \end{split}
\]
Its formal solution is unique by recursion since every dependence on \(h\) on the right has a positive power of \(t\).
We claim \(E h=1+o(\delta)\) at each coefficient.
In \(t\) times (5), the terms of (6) for the full tables outside \(I\) cancel their counterparts up to coefficientwise \(o(\delta)\) because \(E h_{\rm old}=1+o(\delta)\).
For the positive terms inside \(I\), write \(S_j h_{\rm old}=1-D_j h_{\rm old}+o(\delta)\).
The contribution is then
\[
        p_j-S_j\left(\frac{p_j}{1+p_jD_j h_{\rm old}}\right)
           =p_j d_j+p_j^2 S_j\left(\frac{D_j h_{\rm old}}
                                             {1+p_jD_j h_{\rm old}}\right)
\]
up to the same error.
For negative terms keep the original action of \(S_l\).
Thus \(h_{\rm old}\) solves (7) to \(o(\delta)\) in the sup norm of each coefficient.
Induction in that recursion gives the claim.
Equation (7) has removed all possible poles at discarded coefficients.
Its use of the missing table on one side and the retained table on the other will be essential.

<a id="extension"></a>
## Positive solutions and analytic continuation of their averages

Take \(0\le t<t_*=1/a\) and put \(c_t=1-\sum_l q_l\).
By (1), \(c_t>0\) on this interval.
For each finite table model the map \(h\mapsto1/\Phi_t(h)\) on positive vectors takes its values in
\[
           M_t^{-1}\le h(i)\le c_t^{-1},\qquad
             M_t=1+\sum_j p_j+\sum_l b_l t,                            \tag{8}
\]
since \(p_j^2 u/(1+p_j u)\le p_j\) for \(u\ge0\), and \(d_j+S_j\mathbf1=1\).
In real logarithmic coordinates \(v=\log h\), the map \(v\mapsto-\log\Phi_t(e^v)\) is a contraction in sup norm.
For every direction with sup norm at most one, the absolute derivative inside \(\Phi_t\) of each positive summand involving \(h\) is bounded by
\[
                    p_j^2 S_j\left(\frac{D_j h}{(1+p_jD_j h)^2}\right)
\]
and hence by that summand.
For the negative indices the corresponding bound is
\[
             b_l t S_l\left(\frac{b_l t S_lh}{(1+b_l t S_lh)^2}\right)
                     \le b_l t S_l\left(\frac1{1+b_l t S_lh}\right).
\]
Thus dividing by \(\Phi_t\) gives derivative norm at most \(1-c_t/M_t\).
The positive solution exists and is unique by iteration, with (8).

For each fixed compact subinterval starting at zero and ending below \(t_*\), these solutions are holomorphic in a common complex neighborhood, with common bounds on their sup norms.
Here are details on uniformity as the dimension varies.
Around any real \(t_0\) of the subinterval and its real fixed point \(v_0\), the logarithmic map is holomorphic on a product of a complex disk in \(t\) and a complex sup ball in \(v\), with radii bounded below independently of size.
Indeed (8) bounds \(v_0\), each table has sup operator norm at most one, the inner denominators at real centers are at least one, and \(\Phi_{t_0}\ge c_{t_0}\) is uniformly bounded away from zero there.
Shrink the radii uniformly to retain these separations up to a factor two in real part and use the logarithm on the right half-plane.
The first and second derivatives are uniformly bounded there by the chain rule, since pointwise multiplication has norm one and the number of operations is fixed.
Shrinking again gives a derivative in \(v\) bounded by a fixed constant \(\rho<1\) throughout.
On a closed smaller ball of radius \(r\) take the disk small enough that the image of the center moves by at most \((1-\rho)r\).
Iteration from \(v_0\) converges uniformly to a holomorphic fixed point in the disk.
On overlaps use agreement on the real interval and uniqueness of analytic continuation.
In particular its Taylor expansion at zero is the solution used in (7).

Put \(H=E h\).
On this neighborhood, after a possible uniform shrinking,
\[
                               H-1=O(\delta).                         \tag{9}
\]
To see this multiply (7) by \(h\) and average, using the symmetry of all tables.
For \(u_j=D_jh\) we get exactly
\[
 1=c_tH+\sum_j\left[p_j E u_j+
       p_j^2 E\frac{(H-u_j)u_j}{1+p_j u_j}\right]
              +\sum_l E\frac{b_l t S_lh}{1+b_l t S_lh} .              \tag{10}
\]
The bound \(E|D_j h|\le m_j\|h\|_\infty\) makes the whole positive-index sum \(O(\delta)\) on the compact neighborhood.
In the last sum replace \(S_l h\) by \(H\) at cost \(O(\delta)\) by the same estimate, using the uniformly separated denominators, including \(1+b_l t H\).
The resulting equation factors as
\[
      (H-1)\left(c_t+\sum_l\frac{b_l t}{(1+b_l t H)(1+b_l t)}\right)
                              =O(\delta)
\]
because \(c_t+\sum_l q_l=1\).
The second factor is bounded below by \(c_t\) on the real subinterval and stays bounded away from zero on uniformly smaller disks by the derivative bounds or Cauchy's inequality.
This proves (9).

The functions \((H-1)/\delta\) are therefore locally uniformly bounded on a common connected neighborhood of each such real subinterval, and every Taylor coefficient at zero tends to zero.
They converge to zero at every real \(0\le t<t_*\).
Indeed every subsequence has a locally uniformly converging further subsequence by the Cauchy estimates, compactness on closed interior disks and diagonal selection.
The limit has vanishing Taylor series at zero and hence is identically zero by connectedness.
This argument takes the size limit at each fixed \(t\).

<a id="pole"></a>
## Approach to the first positive pole

Fix \(j\in I\) with \(\beta_j=a\), and let \(p=p_j\).
On the positive part of the interval the corresponding summand in (10) is
\[
           p(1+pH) E\frac{u_j}{1+p u_j}
                   \ \ge\ \frac{p(1+pH)}{M_t+p}\,m_j .                \tag{11}
\]
Indeed \(u_j\ge d_j/M_t\) by (8), and \(d_j\le1\).
Every summand in (10) is nonnegative.
In the contradiction to (3), take the size limit first.
We have \(H\to1\), while \(m_j\) is bounded away from zero.
As \(t\uparrow t_*\) we have \(p\to\infty\) and \(M_t=O(1+p)\).
This contradicts (10) and (11).

In the contradiction to (4), the strict test gives \(c_t\) bounded away from zero all the way to \(t_*\).
Compare the last sum of (10) to the same functions at \(H\).
For \(r\ge0\) the function \(r\mapsto b_l t r/(1+b_l t r)\) has derivative at most \(b_l t_*\).
Thus the error is bounded by \(C\delta\) with a constant uniform up to \(t_*\), by (8) and \(E D_l h\le\|h\|_\infty m_l\).
The resulting terms with \(c_t H\) differ from one by \(o(\delta)\) at each fixed \(t\), since \(H-1=o(\delta)\) there.
Therefore the positive-index sum divided by \(\delta\) has upper limit at most \(C\) for every fixed \(t<t_*\).
But (11) divided by \(\delta\) has lower limit at least
\[
                   \frac{p(1+p)}{M_t+p}\lim\frac{m_j}{\delta},
\]
unbounded as \(t\uparrow t_*\).
This proves (4).

<a id="transfer"></a>
## Matrix coefficients and the array converse

For \(k\le K\) the change from \(P I\) to \(P'\) in the difference of the two tree moments in (4) has absolute value at most
\[
                               C_K\epsilon\,\delta .                 \tag{12}
\]
Indeed in each product of \(k\) word coefficients, telescope the difference in operator norm for \(\epsilon\le1\) and bound the normalized trace by that norm.
Each scalar difference of paired tree averages is bounded by the sum of the \(m_j\) over its edges by the same telescoping used in passing to \(I\).
The number of terms and the edge counts are bounded in terms of \(g,K\), and the operator bounds use only the fixed list.
This proves (12) uniformly in the matrix order.
Take \(\epsilon\) small enough to retain \(c/2\) in (4) and to keep all \(B_{jj}\ne0\).

Now suppose the mean weak convergence in the statement holds.
Use [the truncation of square letters for matrix quadratics](Yin_C_F0825_v1.md#argument) up to the preservation of the weak limit, before any use of a coefficient condition.
All letters have nonzero square coefficients.
We can thus erase the diagonals and truncate and center every letter at one threshold \(\eta_n\downarrow0\).
The new inputs have entry moduli at most \(2\eta_n\), and tables of scaled entry variances \(S_j(i,l)=n\mathbb E|X_{j,il}|^2\) between zero and one, with zero diagonals.
For each fixed moment the mean trace agrees up to \(o(1)\) with the corresponding tree moment.
Indeed the [truncated tree count](Yin_C_F0837_v1.md#moments) for a fixed word of any length \(h\) bounds an equality pattern with \(v\) vertices and \(l\) distinct colored edges by \(n^{v-1-l}(2\eta_n)^{h-2l}\) when no edge occurs just once.
The bounded matrix coefficients contribute a constant at each fixed order.
The surviving trees have exactly the weights above, with the distinctness restriction removable at \(O(1/n)\) cost.
In particular higher even moments are bounded at each fixed order, so weak convergence of the means gives convergence of every fixed moment.

Apply (3) for the stated scalar polynomial or (4) and (12) for the matrix neighborhood.
This forces \(\delta\to0\).
For each letter the average of the original strict upper second moments beyond any fixed positive matrix threshold, in the (L-off) normalization, is eventually at most \(n m_j/(n-1)\) by the variance removed in truncation and centering.
This proves necessity.
The [selfadjoint matrix limits](Yin_C_F0477_v1.md#arrays), pushforward by an invertible affine map, the [centered kernel comparison](Yin_C_F0510_v1.md#centering) and the [ordinary moment bounds](Yin_C_F0393_v1.md#statement) give the converse implications with the respective diagonal conditions.
For necessity from potentials, apply the distributional Laplacian to pass to compactly supported smooth tests and then to mean weak convergence as in the cited mode argument.

## Current assessment

[Selected decision](#decision-positive-pole-reviewed)

## Assessment history

### Decision positive-pole-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T22:41 |
| status | open |
| reason | The formal site equation admits a positive contraction after using the missing and retained variance tables on opposite signs. The pole and the uniform comparison for matrix neighborhoods require independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Coefficient test](#statement) | All subsets satisfying (1), the strict version near matrix coefficients and the indicated modes. |
| argument | [Uniform moments](#uniform) | Implication for varying finite profiles and linear lower bound at finite order under strictness. |
| argument | [Formal equations](#formal) | Deletion of negligible losses and the two choices of table in (7). |
| argument | [Continuation](#extension) | Logarithmic contraction, dimension-independent neighborhoods and the normalized scalar estimate. |
| argument | [Pole](#pole) | Contradictions at fixed deficit and at the scale of the deficit. |
| argument | [Transfer](#transfer) | Perturbation bound and passage from the truncated tables to the original laws. |
| support | [Axis A.1](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Per-letter necessity. |
| support | [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Within-size law and Lindeberg condition. |
| dependency | [the weak and potential implications](Yin_C_F0537_v1.md#modes) | Mode conventions and Laplacian implication. |
| dependency | [tree moment](Yin_C_F0824_v1.md#argument) | Paired tree convention and free moments. |
| dependency | [path recurrence](Yin_C_F0824_v1.md#paths) | Formal path identity specialized to square terms. |
| dependency | [the truncation of square letters for matrix quadratics](Yin_C_F0825_v1.md#argument) | Initial band and truncation argument only. |
| dependency | [truncated tree count](Yin_C_F0837_v1.md#moments) | Walk count with bounded truncation and higher fixed moments. |
| dependency | [selfadjoint matrix limits](Yin_C_F0477_v1.md#arrays) | Selfadjoint weak law under the qualitative conditions. |
| dependency | [centered kernel comparison](Yin_C_F0510_v1.md#centering) | Centered convergence and bounded norm errors. |
| dependency | [ordinary moment bounds](Yin_C_F0393_v1.md#statement) | Ordinary potentials and disk norm moments with bounded average raw diagonal second moments. |

### Decision positive-pole-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T22:46 |
| status | proved |
| reason | Independent review verifies the formal normalization, uniform logarithmic contraction, continuation and pole comparison. Strictness yields a finite uniform order and stability for matrix coefficients, while the mean converse permits equality in the test. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Coefficient test](#statement) | All subsets satisfying (1), the strict version near matrix coefficients and the indicated modes. |
| argument | [Uniform moments](#uniform) | Implication for varying finite profiles and linear lower bound at finite order under strictness. |
| argument | [Formal equations](#formal) | Deletion of negligible losses and the two choices of table in (7). |
| argument | [Continuation](#extension) | Logarithmic contraction, dimension-independent neighborhoods and the normalized scalar estimate. |
| argument | [Pole](#pole) | Contradictions at fixed deficit and at the scale of the deficit. |
| argument | [Transfer](#transfer) | Perturbation bound and passage from the truncated tables to the original laws. |
| support | [Axis A.1](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Per-letter necessity. |
| support | [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Within-size law and Lindeberg condition. |
| dependency | [the weak and potential implications](Yin_C_F0537_v1.md#modes) | Mode conventions and Laplacian implication. |
| dependency | [tree moment](Yin_C_F0824_v1.md#argument) | Paired tree convention and free moments. |
| dependency | [path recurrence](Yin_C_F0824_v1.md#paths) | Formal path identity specialized to square terms. |
| dependency | [the truncation of square letters for matrix quadratics](Yin_C_F0825_v1.md#argument) | Initial band and truncation argument only. |
| dependency | [truncated tree count](Yin_C_F0837_v1.md#moments) | Walk count with bounded truncation and higher fixed moments. |
| dependency | [selfadjoint matrix limits](Yin_C_F0477_v1.md#arrays) | Selfadjoint weak law under the qualitative conditions. |
| dependency | [centered kernel comparison](Yin_C_F0510_v1.md#centering) | Centered convergence and bounded norm errors. |
| dependency | [ordinary moment bounds](Yin_C_F0393_v1.md#statement) | Ordinary potentials and disk norm moments with bounded average raw diagonal second moments. |
| review | [Independent review](../audits/reviews/Yin_R_F0844_v1.md#finding) | Independent review of the signed square pole argument, the uniform finite order and the matrix neighborhood with all array implications. |
