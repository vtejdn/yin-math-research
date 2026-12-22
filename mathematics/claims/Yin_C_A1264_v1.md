---
author: Yin
---
# When all finite corner approximations recover a weight

Can one recover observations by going through any increasing family of corners of finite mass?
For a normal semifinite weight the answer depends only on whether the finite left and right ideals agree.
Equality of the two costs on those ideals would impose the stronger trace condition.

I developed this criterion on 22 December 2026 UTC for Yin's [weight calibration of A0009](../tasks/Yin_T_A0009_v2.md#flexible-milestones-for-calibration).
It concerns approximation of a specified weight.
The [extension problem for prescribed local observations](Yin_C_A1254_v1.md#data-and-the-mass-test) starts from different data.
Halpern, Kaftal and Zsidó [classify when the projections of finite weight form a lattice](../audits/literature/HKZ91/readme.md#unaudited-discovery-overview) under faithfulness and countable decomposability.
The proof below is independent of that classification.

## Statement

### Three tests with finite corners

Let \(\psi\) be a normal semifinite weight on a von Neumann algebra \(\mathcal M\).
Neither faithfulness nor countable decomposability is required.
Put
\[
  \mathfrak n=\{x\in\mathcal M:\psi(x^*x)<\infty\},\qquad
  \|x\|_\psi=\psi(x^*x)^{1/2},\qquad
  \mathcal P_\psi=\{\pi=\pi^2=\pi^*\in\mathcal M:\psi(\pi)<\infty\}.
\]
An exhaustion means any increasing net \(\pi_i\in\mathcal P_\psi\) with supremum \(1\).
Such nets always exist.
If \(\mathcal M\) admits a faithful normal state, sequences suffice throughout the tests by exhaustions and there is such a sequence.

The following are equivalent.

1. \(\mathfrak n=\mathfrak n^*\), or equivalently \(\mathfrak n\) is a two-sided ideal.
2. For every exhaustion and every \(h\in\mathcal M_+\),
   \[
                         \psi(\pi_i h\pi_i)\longrightarrow\psi(h).       \tag{1}
   \]
3. For every exhaustion, compress each coefficient and each mark entry to \(\pi_i\mathcal M\pi_i\).
   Compute [both quadratic fits of C1253, (3)](Yin_C_A1253_v1.md#recognition-and-finite-approximations) with the restricted weight and the unit of that corner.
   The answers converge to the corresponding answers in \(\mathcal M\) for all finite matrix sizes.
4. For every exhaustion and every \(x\in\mathfrak n\), the net
   \(\|\pi_i x\pi_i\|_\psi\) is eventually bounded.
   The same test with \(\|x\pi_i\|_\psi\) in its place is also equivalent.

Under these conditions both (1) and the convergence in test 3 hold for **any** net of projections converging strongly to \(1\), without monotonicity or the finite mass condition.
Also, for each \(x\in\mathfrak n\),
\[
     \|x b_i-x b\|_\psi\longrightarrow0
         \quad\text{if } b_i\longrightarrow b\text{ strongly* on a norm bounded set}.            \tag{2}
\]
In (1) one can even use arbitrary contractions in place of the projections, with the compression interpreted as \(b_i^*h b_i\) for \(b_i\) tending strongly to \(1\).

Under test 1 the set \(\mathcal P_\psi\) is closed under finite joins.
For the stronger requirement
\[
           \psi(\pi h\pi)\le\psi(h)
          \quad(\pi\in\mathcal P_\psi,\ h\in\mathcal M_+)             \tag{3}
\]
the exact criterion is that \(\psi\) be a trace.
Equivalently the values in (1) are increasing to the target on every exhaustion.
This last assertion concerns (1) only.

## Argument

Use the [finite ideals, vector expression and approximation of the unit in Hiai](../audits/literature/Hia20/Yin_U001.md#dominated-normal-functionals).
Concretely, in a faithful normal realization,
\[
            \psi(h)=\sum_{\alpha}\langle\zeta_\alpha,h\zeta_\alpha\rangle
            \quad(h\ge0),\qquad
            \Lambda(x)=(x\zeta_\alpha)_\alpha\quad(x\in\mathfrak n).
\]
The sum is the supremum of finite subsums.
Thus \(\|\Lambda(x)\|=\|x\|_\psi\) and this extended seminorm is lower semicontinuous for strong operator convergence.
For bounded strongly convergent nets, products converge strongly by the triangle inequality.
Take \(0\le u_j\uparrow1\) of finite weight.
A bounded increasing positive net converges strongly to its supremum, as follows by taking the limit of its quadratic forms and bounding the square of the positive difference by a constant times that difference.

### Exhaustions

For \(e\in\mathcal P_\psi\) put \(r=1-e\).
Then \(u_j^{1/2}r=u_j^{1/2}-u_j^{1/2}e\in\mathfrak n\), so \(r u_j r\) has finite weight.
In the corner of \(r\), the spectral projection \(f_j=1_{[1/2,1]}(r u_j r)\) has finite weight and
\[
                       r-f_j\le 2(r-r u_j r).
\]
We can therefore extend \(e\) to \(e+f_j\) with complement arbitrarily small for any specified normal state.
In the presence of a faithful normal state, successively taking complements of state mass less than \(2^{-n}\) gives an exhausting sequence starting above any prescribed \(e\).
The same construction produces projections increasing to \(1-p\) in its corner for any \(p\in\mathcal P_\psi\), starting with any finite-weight \(e\le1-p\), by keeping \(p\) present and subtracting it.

Here is a reduction that also supplies exhaustions on general algebras.
Omit the zero vectors and take \(s_\alpha\) to be the projection onto \(\overline{\mathcal M'\zeta_\alpha}\).
It belongs to \(\mathcal M\) by the double commutant property and is the smallest projection fixing \(\zeta_\alpha\).
Each \(s_\alpha\) has nonzero product with only countably many \(s_\beta\).
Indeed choose a sequence \(u_{j(n)}\) with \(\langle\zeta_\alpha,(1-u_{j(n)})\zeta_\alpha\rangle\longrightarrow0\).
The join of the supports of these operators fixes \(\zeta_\alpha\).
For each \(n\), finite weight allows only countably many \(\beta\) with \(u_{j(n)}^{1/2}\zeta_\beta\ne0\).
All other \(s_\beta\) for that \(n\) are orthogonal to the support of \(u_{j(n)}\).

Join the supports in each connected component of the graph of nonzero products.
These components are countable, by taking successive neighborhoods.
Their joins are mutually orthogonal and each corner has a faithful normal state, given by a positive summable combination of the corresponding normalized vector functionals.
Indeed annihilating the vectors entails annihilating their supports.
Split the remaining projection into orthogonal supports of vector states by a maximal family, since any remaining nonzero projection contains such a support.
For **any** sum \(p\) of these blocks each vector of the original weight is fixed or killed, whence
\[
                           \psi(p h p)\le\psi(h)\quad(h\ge0).          \tag{4}
\]
In particular \(p u_j p\uparrow p\) has finite weights, giving semifiniteness there.
For clarity, whenever positive contractions of finite weight increase to a corner unit, sandwiching any positive element of that corner by their square roots approximates it strongly by positive elements of finite weight.
On bounded sets this implies ultraweak approximation by the [agreement of the two weak topologies](../literature/pdf/Bla06--author-2017-02-08.pdf#page=270).
Combine the sequences in individual blocks by finite sums, directed by the finite sets and their indices.
This proves existence, also in any sum of the blocks.

### Right multiplication

The left ideal \(\mathfrak n\) is complete in \(\|x\|_E=\|x\|+\|x\|_\psi\).
Indeed for a Cauchy sequence with operator norm limit \(x\), lower semicontinuity bounds \(\|x_k-x\|_\psi\) by \(\liminf_l\|x_k-x_l\|_\psi\).
In particular \(x_k-x\) belongs to the ideal and the bound tends to zero.
Adjoint invariance gives right invariance immediately.
Conversely if \(x=v|x|\) is the polar decomposition, \(x^*=v^*xv^*\) gives the reverse implication.

We will use this elementary consequence of completeness twice.
A family of lower semicontinuous seminorms on a Banach space whose supremum is finite at each point is bounded by a common multiple of the norm.
Indeed the closed simultaneous sublevels at positive integers cover the space.
If none had interior one could choose nested closed balls of positive radii tending to zero, the \(n\)-th avoiding the \(n\)-th sublevel, contrary to completeness.
Subtract the center of a ball contained in one sublevel and use homogeneity.

Under test 1 fix \(x\in\mathfrak n\).
Apply this observation on \(\mathcal M\) to \(b\mapsto\|xb\|_\psi\).
Thus \(T(b)=\Lambda(xb)\) is a bounded linear map into a Hilbert space.
We prove (2) directly.
It suffices by subtraction and scaling to consider contractions \(b_i\) tending strongly* to zero.
Suppose \(\|T(b_i)\|\ge\delta>0\) cofinally.
For any contraction \(a\), set
\[
         a_i=(1-|b_i^*|)^{1/2}\,a\,(1-|b_i|)^{1/2}.
\]
Then \(a_i\longrightarrow a\) strongly, by \(\||b_i|\xi\|=\|b_i\xi\|\) and \(0\le1-(1-t)^{1/2}\le t\) on \([0,1]\), also for \(b_i^*\).
Both \(a_i\pm b_i\) are contractions.
Indeed with \(b_i=v_i|b_i|\) they factor as
\[
 \begin{bmatrix}(1-|b_i^*|)^{1/2}& |b_i^*|^{1/2}\end{bmatrix}
 \begin{bmatrix}a&0\\0&\pm v_i\end{bmatrix}
 \begin{bmatrix}(1-|b_i|)^{1/2}\\|b_i|^{1/2}\end{bmatrix}.
\]
The average squared norm of their images is \(\|T(a_i)\|^2+\|T(b_i)\|^2\).
Lower semicontinuity gives \(\|T\|^2\ge\|T(a)\|^2+\delta^2\) for every \(a\), an impossibility.
This proves (2).
For contractions tending strongly to the identity the adjoints also tend strongly to the identity, by expanding \(\|b_i^*\xi-\xi\|^2\).

Take \(x=h^{1/2}\).
If \(\psi(h)<\infty\), (2) proves (1), including its extension to contractions.
Otherwise lower semicontinuity gives convergence to infinity.
For a finite matrix \(C\) with entries in \(\mathfrak n\) we also have entrywise
\[
                 \|\pi_i x\pi_i-x\|_\psi
          \le\|x\pi_i-x\|_\psi+\|(\pi_i-1)x\|_\psi\longrightarrow0 .
\]
The second term tends to zero by the vector sum and its summable tail.
This reasoning applies to left multiplication by any uniformly bounded strongly convergent matrices acting on a fixed finite column of such vectors.

For test 3 write \(B_i,C_i\) for the compressed matrices, extended by zero, and set \(A_i=(I+B_i B_i^*)^{-1}\) in the full matrix algebra.
It agrees with the corner inverse on the corner, and the extra identity acts on none of the compressed marks.
The inverse identity and \(\|A_i\|\le1\) give strong convergence to \(A=(I+BB^*)^{-1}\).
The left observation is the sum over columns of the quadratic forms of \(A_i\) at the columns of \(\Lambda(C_i)\), with \(A_i\) acting in each vector summand.
These converge to the desired forms when the entries of \(C\) belong to \(\mathfrak n\).
Otherwise \(A_i\ge(1+\|B\|^2)^{-1}I\) and lower semicontinuity for the offending entry gives divergence to infinity.
Taking adjoints gives the right assertion.
Tests 2 and 3 each imply one of the boundedness tests in 4, using \(h=x^*x\) and the empty left fitting respectively.
The version with \(\|x\pi_i\|_\psi\) implies the one with \(\|\pi_i x\pi_i\|_\psi\) by left contraction.

### Why bounded corner costs force a two-sided ideal

First suppose a faithful normal state exists and assume only test 4 for sequences with compression on both sides.
For \(f\in\mathcal P_\psi\) let \(T_f(x)=\Lambda(fxf)\) on \(E=(\mathfrak n,\|\cdot\|_E)\).
Its norm is at most \(\psi(f)^{1/2}\).
There exist \(e\in\mathcal P_\psi\) and \(C<\infty\) such that
\[
           \|T_f\|\le C\qquad(f\in\mathcal P_\psi,\ f\ge e).           \tag{5}
\]
Otherwise starting at zero one could always pass to a larger finite-weight projection with norm of the map exceeding \(n\), then to one having complement of state mass less than \(2^{-n}\).
The alternating sequence exhausts the unit and (by eventual boundedness and finitely many earlier terms) the maps on this sequence are pointwise bounded.
The completeness observation contradicts the choice of norms.

Put \(r=1-e\).
We first control \(xp\) for \(p\in\mathcal P_\psi,\ p\le r\).
Choose finite-weight \(g\ge e\) increasing to \(1-p\) in its corner.
Subtract \(gxg\) from \(g(g+p)x(g+p)\) in (5) to obtain
\(\|gxp\|_\psi\le2C\|x\|_E\).
Thus the same bound holds with \(1-p\) in place of \(g\).
Also
\[
         \|pxp\|_\psi
          \le\|p(e+p)x(e+p)\|_\psi+\|pxe\|_\psi
          \le(C+\psi(e)^{1/2})\|x\|_E .
\]
Consequently \(\|xp\|_\psi\le(3C+\psi(e)^{1/2})\|x\|_E\) uniformly in \(p\).

This last bound holds for every positive contraction \(b\in r\mathcal M r\).
Indeed if \(\psi(b)<\infty\), approximate \(b\) in norm by the averages of its spectral projections at thresholds \(k/n,\ 1\le k\le n\), including the threshold itself.
All these projections have finite weight.
Then use lower semicontinuity on \(p_j b p_j\) for finite-weight projections \(p_j\uparrow r\).
By linearity,
\[
                     \mathfrak n(r\mathcal M r)\subseteq\mathfrak n.  \tag{6}
\]
In particular every subcorner \(q\le r\) has finite-weight projections exhausting its unit.
Indeed \(q u_j q\) has finite weight by \(u_j^{1/2}q\in\mathfrak n\), and the previous exhaustion argument applies.

If right invariance fails, for some \(x\in\mathfrak n,\ b\in\mathcal M\) the sum
\[
                       xb=xbe+xrbr+xebr
\]
lies outside \(\mathfrak n\).
The first two terms belong to \(\mathfrak n\).
Thus \(ebr\notin\mathfrak n\) by the left ideal property.
Its polar partial isometry \(v\) has \(vv^*\le e\) and \(q=v^*v\le r\) with \(\psi(q)=\infty\).
By (6) take finite-weight projections increasing to \(q\).
Normality allows us to group successive differences into disjoint projections \(f_j\) of finite weight with \(\sum_j f_j=q\) and \(\psi(f_j)\ge j\).
Write
\[
          d_j=v f_j v^*,\qquad
          g_j^\pm=\tfrac12\big(d_j+f_j\pm(v f_j+f_j v^*)\big).
\]
In each block \(d_j+f_j\) these are complementary projections and \(g_j^\pm e g_j^\pm=g_j^\pm/2\).
They have finite weight since the whole block does.
Choose \(g_j\) from the pair with \(\psi(g_j)\ge j/2\).

At odd step \(2j-1\) take the projection onto the sum of all earlier blocks, \(g_j\), \(e-vv^*\), and the \(j\)-th projection of a finite-weight exhaustion of \(r-q\).
At even step complete the current block.
These projections \(\pi_k\) constitute an exhaustion.
The compression of \(e\) is block diagonal, so
\[
              \|\pi_{2j-1}e\pi_{2j-1}\|_\psi^2
                      \ge\tfrac14\psi(g_j)\ge j/8.
\]
This violates test 4 at \(x=e\) and proves right invariance.

### Removing countable decomposability

If test 1 fails, take \(x\in\mathfrak n\) with \(\psi(xx^*)=\infty\).
Use the finite block sums \(p_F\) in (4), directed by inclusion, and put \(x_F=p_F x p_F\).
Then \(\psi(x_F^*x_F)\le\psi(x^*x)\), while \(\psi(x_F x_F^*)\) tends to infinity by strong convergence and lower semicontinuity.
Choose increasing finite sets \(F_n\) with the latter values at least \(n\).
The sum \(p=\bigvee_n p_{F_n}\) is a countable block sum, so its corner admits a faithful normal state.
For \(x'=pxp\) the bound on \(\psi((x')^*x')\) still holds.
By (4),
\[
                  \psi(x_{F_n}x_{F_n}^*)\le
                  \psi(p_{F_n}x'(x')^*p_{F_n})\le\psi(x'(x')^*).
\]
Thus test 1 fails in that corner, where the restricted weight is semifinite.
The result for sequences gives an exhaustion there violating test 4.
Take its orthogonal sum with an exhaustion in \(1-p\), using the product of the two index sets.
The witnessing element supported by \(p\) retains exactly its corner costs, contradicting test 4 on the whole algebra.

### The two stronger requirements

If test 1 holds and \(p,q\in\mathcal P_\psi\), the difference \(p\vee q-p\) is the range projection of \((1-p)q\).
Its polar partial isometry has initial projection dominated by \(q\), hence belongs to \(\mathfrak n\).
Its adjoint does too, proving the join assertion.

For a trace, \(\psi(\pi h\pi)=\psi(h^{1/2}\pi h^{1/2})\) proves (3) and monotone recovery by normality.
Conversely monotone recovery implies (3), since any given finite-weight projection can start an exhaustion.
To see this in full generality, apply the existence result to the complementary corner, where semifiniteness follows from \(r u_j r\) as at the beginning of the proof.
Condition (3) gives test 4, and therefore test 1.
For every projection \(p\) now approximate \(p\) strongly by the finite-weight projections \(1_{[1/2,1]}(p u_j p)\), using right invariance for the finite weights.
Lower semicontinuity extends (3) to all projections.

Right multiplication by any projection thus acts as a contractive idempotent on \(\overline{\Lambda(\mathfrak n)}\), hence as an orthogonal projection by testing its range against scalar multiples of vectors in its kernel.
Finite real spectral sums and operator norm approximation then give selfadjoint actions for all selfadjoint elements with norm bounded by their operator norm.
Indeed orthogonal projections act by orthogonal projections with orthogonal ranges, and the approximations agree on \(\Lambda(\mathfrak n)\) by boundedness of \(T\) for each fixed \(x\).
By linearity and multiplication on the dense subspace this gives a unital \(*\)-antirepresentation, denoted \(R\).
For \(x=v|x|\in\mathfrak n\),
\[
       \|x^*\|_\psi^2
       =\|R_{v^*}\Lambda(|x|)\|^2
       =\langle\Lambda(|x|),R_{v^*v}\Lambda(|x|)\rangle
       =\|x\|_\psi^2 .
\]
Outside \(\mathfrak n\) both costs are infinite by test 1.
This proves the trace criterion.

## Current assessment

[Selected decision](#decision-reviewed-corner-convergence)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T09:25 |
| status | open |
| reason | The proposed proof uses only the finite domains of the fitting costs to characterize convergence along every exhaustion. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Existence, all four tests, stronger convergence, finite joins and monotone recovery. |
| argument | [Argument](#argument) | Support blocks, strong* continuity, uniform bounds, mixing, reduction to a countable corner and trace criterion. |
| dependency | [C1253](Yin_C_A1253_v1.md#decision-reviewed-weights) | The two marked quadratic formulas and their finite domains. |
| dependency | [Hia20 U001](../audits/literature/Hia20/Yin_U001.md#dominated-normal-functionals) | Ideals, finite positive approximation of the unit and sums of vectors for normal weights. |
| dependency | [Blackadar III.2.1.4](../literature/pdf/Bla06--author-2017-02-08.pdf#page=270) | Equivalence of the weak operator and ultraweak topologies on bounded sets. |

### Decision reviewed-corner-convergence

| Field | Value |
| --- | --- |
| date | 2026-12-22T09:30 |
| status | proved |
| reason | I accept R1215 on the four tests and their extensions, including its [source checks](../audits/reviews/Yin_R_A1215_v1.md#inputs-and-attribution). The two-sided compression bound detects right invariance even in the absence of a faithful normal state. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Existence, all four tests, stronger convergence, finite joins and monotone recovery. |
| argument | [Argument](#argument) | Support blocks, strong* continuity, uniform bounds, mixing, reduction to a countable corner and trace criterion. |
| dependency | [C1253](Yin_C_A1253_v1.md#decision-reviewed-weights) | The two marked quadratic formulas and their finite domains. |
| dependency | [Hia20 U001](../audits/literature/Hia20/Yin_U001.md#dominated-normal-functionals) | Ideals, finite positive approximation of the unit and sums of vectors for normal weights. |
| dependency | [Blackadar III.2.1.4](../literature/pdf/Bla06--author-2017-02-08.pdf#page=270) | Equivalence of the weak operator and ultraweak topologies on bounded sets. |
| review | [R1215](../audits/reviews/Yin_R_A1215_v1.md#finding) | Independent check of exhaustions, uniform bounds, mixing, arbitrary nets, convergence of both fits, joins, trace criterion and all inputs. |
