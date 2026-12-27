---
author: Yin
---

# Four observed labels and separation of the right translations

I obtained these arguments as a delegated researcher for Yin on 27 December 2026 UTC for [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions).
There are two ways to go beyond the three-label conclusion of [C2057](Yin_C_A2057_v1.md#decision-reviewed-centralizer-weights).
At four labels a small matrix size suffices.
At arbitrary size a condition on intersections of translates recovers the coefficients of the powers in the group ring itself.
In particular the latter argument works for two right directions having powers that freely generate, with no restriction on the centralizers.

## Statement

Take a discrete group \(G\), left convolution, regular trace \(\tau_G\) summed over matrix diagonals as \(\mathrm t_G\), and regular rank given by the trace of the projection onto the closure of the range.
Suppose \(X\in M_k(\mathbb ZG)\) and \(A\in M_{l,k}(\mathbb CG)\) are both injective on the regular Hilbert spaces, and
\[
        |\operatorname{supp} A X^{n_j}|\le b,\qquad
                   1\le n_1<n_2<\cdots ,
\]
counting distinct labels in the whole collected matrix.
There is no commutation hypothesis.
For the omitted-zero logarithm of the Task one has
\[
 \boxed{\quad b\le4,\qquad
     \big(k\le2\ \text{or}\ (k\le3\ \text{and }G\text{ is torsion-free})\big)
           \quad\Longrightarrow\quad \mathcal P_G(X)\ge0 .\quad}     \tag{1}
\]
In fact the weights of [C2057 (3)](Yin_C_A2057_v1.md#exact-ranks-and-the-two-possible-failures) agree at conjugate roots in the cases proved below.
For \(b\le4\) and any size, failure of the sign requires **one** left direction whose four labels occupy exactly two right cosets in that construction.
For either partition \(3+1\) or \(2+2\) a negative example must satisfy the obstruction [below](#an-obstruction-from-intersections-of-translates).
For \(3+1\) the size condition in (1) can be relaxed using the dimension in (3), and the torsion-free bound there only needs infinite order of the pairwise differences within the triple.
For \(2+2\) the sign holds up to \(k=4\) whenever both relative labels have infinite order.

The [intersection condition](#an-obstruction-from-intersections-of-translates), the [finite column test](#a-separate-finite-column-test) and the [norm obstruction](#a-norm-obstruction-on-a-pair-of-directions) also apply for arbitrary \(k,b\), with the same injectivity hypotheses.

The [scalar estimate](#a-strict-rank-bound-for-three-coefficients) also gives a strict endpoint beyond what is needed for (1).
Every nonzero scalar supported on at most three labels in a torsion-free group has regular rank **strictly greater than \(2/3\)**, for arbitrary complex coefficients.
The one-fifth estimate in [C9 v9](Yin_C_A0009_v9.md#statement) concerns signed coefficients.

## Argument

### Reduction to four labels

Use [C2057 (4)–(5)](Yin_C_A2057_v1.md#choosing-the-directions) and its [range splitting](Yin_C_A2057_v1.md#splitting-the-range-of-the-intertwiner).
Thus
\[
 D X^d=\left(\bigoplus_i g_i Q_i\right)D,\qquad
          d\mathcal P_G(X)=\sum_{i,\lambda}r_{i,\lambda}\log|\lambda|,
                \qquad\sum_{i,\lambda}r_{i,\lambda}=k .             \tag{2}
\]
The direct sum acts on the rows of \(D\).
Here \(D\) is injective, the \(Q_i\) are nonsingular integer matrices before the changes of basis, and the roots \(\lambda\) are nonzero algebraic integers.
The total of the label counts of the \(D_i\) is at most \(b\).
For a root of \(Q_i\) take the corresponding generalized left eigenrows of \(D_i\) and collect the coefficients on each right coset of \(H_i=\bigcup_{q\ge1} C_G(g_i^q)\), removing the representative on the right.
The horizontal concatenation has rank \(r_{i,\lambda}\).
At conjugate roots the matrices so obtained are coefficient conjugates up to invertible numerical row operations.
Equality of the ranks at conjugate roots suffices for the sign by taking the norm of each algebraic integer.

### Removing entire numerical blocks

When \(D_i\) has just one label, multiplication of its rows by the inverse label on the left makes it numerical and conjugates its direction.
Stack all these numerical blocks in a matrix \(D_0\).
Their individual weights are numerical ranks and agree under conjugation.
Their common kernel is invariant under \(X^d\) by (2).
It is the amplification of a rational subspace, using the original integral row bases.
Choose a rational basis matrix \(R\) of this subspace.
Then \(X^d R=R W\) for a matrix \(W\) over \(\mathbb QG\), by applying the invariance coefficientwise.

Suppose the only remaining block \(D_i\) lies on one right coset of \(H_i\).
Normalize one of its labels to the identity on the left as in [C2057 (12)](Yin_C_A2057_v1.md#removing-the-moving-labels-by-taking-parts-of-powers-on-right-cosets).
All its labels now commute with the corresponding direction \(u\) by the final powering there.
With \(E=D_iR\) we get
\[
                E W u^{-1}=Q_i E .
\]
The matrix \(E\) is injective since \(D\) is, and its range is dense in the full \(i\)-block range of (2).
Indeed every vector there with zero coordinates on the numerical blocks is a limit of \(D\xi_j\) by the splitting.
Since \(D_0\) is numerical, \(D_0\xi_j\to0\) implies that the distances of the \(\xi_j\) from its kernel tend to zero.
Projecting to that kernel gives the assertion.
This also handles a zero-dimensional kernel by forcing zero remaining weights.

Thus the primary idempotents of the rational group-ring matrix \(W u^{-1}\) have ranks \(r_{i,\lambda}\).
Indeed it satisfies the characteristic polynomial of \(Q_i\) by injectivity of \(E\), and applying the primary polynomials through \(E\) gives the individual ranges by density and the splitting.
Rank is unchanged on left multiplication by \(E\) since it has an affiliated left inverse.
Each idempotent has rational trace by the [Frobenius and splitting argument in C2057](Yin_C_A2057_v1.md#frobenius-congruences-for-the-laurent-polynomials) with trivial lattice.
Explicitly the trace equals the rank by cyclicity with the range projection.
For every sufficiently large prime its reduction equals its own \(p\)-th power by rotating words in the trace of the \(p\)-th power, excluding the finitely many primes for which some nonidentity support element has \(p\)-th power equal to the identity.
This works for all coefficient conjugates, which are the idempotents at the conjugate roots.
The splitting argument gives rationality and therefore equality.
We may use \(D_0\) with zero rows in this argument.

For the other cases let \(p_i\) count the occupied right cosets of \(H_i\).
When \(|S_i|-p_i\le1\) for every support \(S_i\), the subgroup \(J_i\) of relative labels in C2057 is cyclic at every index.
The individual ranks agree under conjugation by the cyclic case of that Claim.
Otherwise at least three labels are used at one index.
If those labels occupy one coset, the preceding removal applies.
The only remaining possibility at \(b\le4\) is one block with four labels on two cosets.

### A strict rank bound for three coefficients

First suppose \(G\) torsion-free.
One or two labels give rank one by Fourier transformation on the cyclic subgroup after translation.
For three labels normalize to \(1,a,b\) and use the bipartite graph of [C1773](Yin_C_A1773_v1.md#decision-reviewed-short-relations) on the generated group.
It is connected and infinite.
By that result and [C1495](Yin_C_A1495_v1.md#decision-reviewed-metabelian-quotient) we may assume its girth is at least eight, since otherwise the operator is injective for any nonzero coefficients.
Rank is unchanged on passing to the generated group by the decomposition over right cosets.

More generally, on any group where all three pairwise differences have infinite order, [C9 v2 (2)](Yin_C_A0009_v2.md#decision-reviewed-cyclic-inertia) gives rank at least \(2/3\).
Rank \(2/3\) would force the three angles in that bound to be at least \(\pi/3\) each and hence equal, giving equal coefficient moduli.
To exclude this endpoint in the torsion-free case, use the girth assumption above and scale the three coefficients to have modulus one.

Let \(\pi\) be the kernel projection on the input side, \(\delta\) the basis vector at the identity there, \(f=\pi\delta\), and \(p=\|f\|_2^2=f(e)\).
Suppose \(p>0\).
Use graph distances from this root.
The six input positions at distance two are distinct, reached along colours \(i,j\) with \(j\ne i\).
Write \(z_{ij}\) for the corresponding values of \(f\).
At the output neighbour in colour \(i\) the weighted sum is zero.
Thus the sum of the two squared moduli \(|z_{ij}|^2\) for \(j\ne i\) is at least \(p^2/2\) by Cauchy–Schwarz.
From each position \(i,j\) continue by either colour \(l\ne j\) to distance three.
These twelve output positions are distinct by the girth.
At each, the other two input neighbours have distance four and the sum of their squared values is at least \(|z_{ij}|^2/2\) by the same argument.
Each position at distance four occurs at most three times.
Consequently
\[
           p\ge p^2+\left(1+\tfrac13\right)\sum_{i\ne j}|z_{ij}|^2
                      \ge p^2+\tfrac43\cdot\tfrac32 p^2=3p^2 .
\]
Equality in the neighbour estimates would force all six \(z_{ij}\) to be nonzero.
Equality in Cauchy–Schwarz at distance three would then force both children of each such output to have nonzero values.
Some distance-four position has an edge to distance five because the connected locally finite graph is infinite.
This nonzero position was counted fewer than three times, a strict loss.
Hence \(p<1/3\) and the asserted rank bound follows.

For arbitrary groups we will need only a weaker estimate when the subgroup \(J\) generated by the two normalized labels is not virtually cyclic.
Every nonzero scalar on a subset of the three labels then has rank at least \(1/2\).
A binomial has this bound by Fourier transformation, including finite orders.
For three labels a repeated ordered difference \(g_i^{-1}g_j\), \(i\ne j\), involving three indices would put the labels in one translate of a cyclic group.
The only possible repetitions therefore come from an involution by reversing a pair.
Two such pairs would make \(J\) generated by two involutions and hence virtually cyclic, since the subgroup generated by their product is cyclic of index at most two.
For the scalar \(T\) normalize the three squared coefficient moduli \(x_1,x_2,x_3\) to sum to one.
The fourth moment is thus bounded by
\[
          \tau_G((T^*T)^2)
              \le 2-\sum_i x_i^2 + 2 x_s x_t\le2 ,
\]
using the possible reversed pair \(s,t\) and orthogonality of distinct labels.
Cauchy–Schwarz on the support of \(T^*T\) proves the bound.
If \(J\) is virtually cyclic, all the ranks over \(J\) already agree at conjugate roots by restriction to a cyclic subgroup of finite index.
Indeed on a transversal of left cosets of that subgroup the operators are matrices over its group ring and the summed regular trace increases by the index, since each root diagonal is unchanged.
Fourier transformation gives the ordinary rational function rank for an infinite cyclic subgroup or the average of the finite character ranks in the finite cyclic case.
Coefficient conjugation preserves the former and permutes the terms of the latter.

### Three labels on one coset and one on the other

Write the horizontal matrix for the root \(\lambda\) as \([B_\lambda,C_\lambda]\) with the second part numerical, using the singleton as its own representative.
Let \(V_\lambda\) be the numerical span of the columns of \(C_\lambda\) and all their iterates by the numerical Jordan matrix at \(\lambda\).
Write \(c_\lambda=\dim V_\lambda\).
The range projection in C2057 contains this amplified subspace by its invariance under the numerical nilpotent logarithm in [C2057 (6)](Yin_C_A2057_v1.md#splitting-the-range-of-the-intertwiner).
Choose a numerical surjection with kernel \(V_\lambda\) to represent the quotient map.
Its composition with \(B_\lambda\) gives a matrix \(B'_\lambda\) on at most three labels.
Thus
\[
        r_\lambda=c_\lambda+\operatorname{rk}B'_\lambda,\qquad
             \sum_\lambda\operatorname{rk}B'_\lambda
                     =k-\sum_\lambda c_\lambda=:k' .                 \tag{3}
\]
These equalities follow by first using the orthogonal complement of the numerical subspace for the quotient and then an invertible numerical change on the quotient.
The choices can be algebraic, and under coefficient conjugation the original basis change identifies the two numerical spans and induces an invertible row operation on the quotients.
In particular \(c_\lambda\) is constant on each orbit and \(k'\le k-1\) because the singleton occurs.

For arbitrary \(G\) it suffices that \(k'\le1\).
Indeed after the virtually cyclic case every nonzero matrix here has rank at least \(1/2\) by taking a nonzero entry.
Thus an orbit of two or more nonzero contributions has exactly two, both of rank \(1/2\).
Whenever the pairwise differences of the three labels have infinite order it suffices that \(k'\le2\).
The \(2/3\) bound leaves at most three nonzero contributions, and three would have to be equal.
If a conjugate pair had unequal ranks, one would have rank below one.
In that matrix each column lies on a single numerical line.
In fact any numerical row killing its first coefficient leaves at most two terms and must kill the column, since a nonzero binomial or monomial has rank one.
Two columns on independent lines would give rank at least \(4/3\), by numerical projection onto their two separate coordinates.
Thus the entire numerical span of its coefficient columns has dimension one.
The same is true at the conjugate root, so both ranks are at most one.
Having an integral sum at least \(4/3\), both have rank one after all.

### Two labels on each coset

Write the horizontal matrix as
\[
                    [B_0+B_1 h,\ C_0+C_1 j]
\]
with numerical coefficients, where \(h,j\) generate \(J\).
We may assume \(J\) is not virtually cyclic.
If only one part is nonzero, its rank agrees at conjugate roots by the cyclic computation.
Suppose both are nonzero.

On any group the rank is at least one.
Indeed choose one nonzero column from each part.
If either column has two independent numerical coefficient vectors, some numerical row gives a monomial and its rank is one.
Otherwise the columns are scalar multiples over the respective cyclic group rings of numerical vectors.
Independent vectors give rank at least \(1/2+1/2\) as before.
For a common line the sum of the two scalar ranges is dense on that line.
A vector orthogonal to both would be a simultaneous eigenvector of \(h,j\) if neither scalar is a monomial.
Its absolute values would be constant along every infinite \(J\)-orbit, forcing zero.
A monomial alone gives density as well.
Hence at \(k\le2\) any conjugate pair that could differ has both ranks one.

Now suppose \(h,j\) both have infinite order.
If the total numerical span of the coefficient columns has dimension one the rank is one, with the same conclusion for the conjugates.
Otherwise choose one column from each part whose combined numerical span has dimension at least two.
Such a pair exists since both parts are nonzero.
Each column has rank one by a scalar compression.
If their numerical spans differ, project away the smaller span, or either one for incomparable spans, retaining a nonzero projection of the other column.
The retained column has rank one by the same compression and the removed column gives rank one in the kernel of this projection on the joint range.
Thus the joint rank is two.

In the remaining case the two spans are the same plane.
In suitable numerical coordinates the columns have the form
\[
                         \binom{1}{h},\qquad \binom{a+b j}{c+d j},
                                \qquad ad-bc\ne0 .
\]
Put \(R=a+b j,\ S=c+d j\).
Elimination gives rank \(1+\operatorname{rk}(S-hR)\).
For the kernel projection \(\pi\) of \(S-hR\) we have \(\pi(S^*S-R^*R)\pi=0\).
If this Laurent polynomial is nonzero it is injective, so the closure of \((S^*S-R^*R)\operatorname{ran}\pi\) has the same dimension as \(\operatorname{ran}\pi\) and is orthogonal to it.
Hence \(\tau_G(\pi)\le1/2\).
Otherwise \(R,S\) have equal moduli on the circle and have no common root by the numerical determinant.
Then \(U=h^{-1}S R^{-1}\) is a bounded unitary with zero trace because \(h\notin\langle j\rangle\).
Its spectral mass at one is at most \(1/2\) by taking real parts in the zero mean.
Since \(R\) is invertible, this again bounds \(\tau_G(\pi)\) by \(1/2\).
Thus the rank is at least \(3/2\) at each conjugate in this remaining numerical range.
At \(k\le3\) this gives equality on any orbit of size at least two.
Even at \(k=4\), unequal ranks would require a pair, one of rank strictly below two, with their sum strictly greater than three.
Every other nonzero block has rank at least one by a scalar compression, so the pair must have sum four.
Yet each of the two parts at the smaller root has positive integral rank by the infinite cyclic computation and therefore has rank one.
At the other root these two individual ranks are unchanged, bounding the larger joint rank by two.
This contradicts the sum four.
This finishes (1).

### An obstruction from intersections of translates

Return to arbitrary \(k,b,G\) in (2).
Normalize the blocks and use the distinct right directions
\[
           \Omega_i=\{s^{-1}g_i s:s\in S_i\},\qquad
                  \Omega=\bigcup_i\Omega_i,\qquad m=|\Omega| .
\]
Use the powers chosen in [C2057](Yin_C_A2057_v1.md#choosing-the-directions), so the \(\Omega_i\) are disjoint.
For each distinct root \(\lambda\) take the maximum size \(l_\lambda\) of its Jordan blocks over all the numerical matrices in (2).
Put \(r=\sum_\lambda l_\lambda\), so \(1\le r\le kb\).
The case \(m=1\) already gives the sign.

Suppose \(m\ge2\).
For a finitely supported probability \(p=(p_t)_{t\ge0}\) on nonnegative integers define the number
\[
   q(p)=\sup_{\substack{F_u\subset G\ {\rm finite}\\\sum_u |F_u|>0}}
     \frac{\displaystyle\sum_{t\ge0}p_t
                    \sum_{\{u,v\}\subset\Omega}|F_u u^t\cap F_v v^t|}
          {\displaystyle\sum_{u\in\Omega}|F_u|},
                                                                    \tag{4}
\]
where each unordered pair of distinct directions is counted once.
Then
\[
 \boxed{\quad q(p)<\frac1{mr}\ \text{for some }p
     \quad\Longrightarrow\quad
           \sup_{n\ge0}|\operatorname{supp}X^n|<\infty,\qquad
                    \mathcal P_G(X)\ge0 .\quad}                      \tag{5}
\]
All ranks in (2) are then rational and equal at conjugate roots.
There is no assumption on a subgroup carrying the relative labels.

In particular for \(m=2\) it suffices to find \(L>2r\) distinct nonnegative exponents \(t\) for which the bipartite graph on two copies of \(G\) with edges
\[
                         (u,x)\ \sim\ (v,x u^t v^{-t})
\]
is a forest, counting parallel edges as a cycle.
Uniform \(p\) on these exponents gives \(q(p)\le1/L\) by counting the edges of every finite induced subgraph.
If \(u^a,v^a\) freely generate for some \(a>0\), use any \(L\) distinct multiples of \(a\).
A cycle without immediate reversals would give
\[
    (u^{t_1}v^{-t_1})(u^{t_2}v^{-t_2})^{-1}\cdots
    (u^{t_{2s-1}}v^{-t_{2s-1}})(u^{t_{2s}}v^{-t_{2s}})^{-1}=e .
\]
Consecutive exponents differ, so the interior alternating powers after collection all have nonzero exponents.
Even if the first or last exponent is zero this is a nonempty reduced word.

Thus a negative example at four labels, on the two cosets left by the preceding argument, must have \(q(p)\ge1/(2r)\) for **every** \(p\).
It must in particular have such a cycle on every choice of \(2r+1\) distinct times.

### The affiliated coefficients of the powers

Use \(U_G=L^0(\mathcal N(G))\), with affiliated products and sums taken with closure.
Let \(D^\dagger\) denote the inverse between the supports extended by zero, so \(D^\dagger D=I\).
For \((i,\lambda)\) and \(u\in\Omega_i\) write \(D_{i,\lambda,u}\) for the corresponding part, placed in the full row stack by zero extension.
As in [C2057 (13)](Yin_C_A2057_v1.md#interpolation-over-the-abelian-subgroup), each part satisfies \(g_i^n D_{i,\lambda,u}=D_{i,\lambda,u}u^n\).
The columns of each part are in the range of the projection \(D D^\dagger\), since that projection fixes the coefficient matrix on each separate right coset by the argument for (5) there.
That range is stable under each corresponding numerical nilpotent logarithm \(N_{i,\lambda}\).
Consequently
\[
      X^{dn}=\sum_{u\in\Omega}\sum_{\lambda,\ 0\le j<l_\lambda}
                     \lambda^n n^j A_{u,\lambda,j}u^n,\qquad
     A_{u,\lambda,j}=D^\dagger N_{i,\lambda}^j D_{i,\lambda,u}/j! .  \tag{6}
\]
Here \(i\) is the unique index for \(u\), the numerical power acts on that block, and missing terms are zero.
Use \(n^0=1\) also at zero.
We shall show that each \(A_{u,\lambda,j}\) belongs to the group ring under (5).

### Choosing the weights on a finite list of times

Write \(w_n=(\lambda^n n^j)_{\lambda,j}\) as a numerical row of length \(r\).
Every \(r\) consecutive rows form a basis.
Indeed the sequences satisfy the order \(r\) recurrence with polynomial \(\prod_\lambda(z-\lambda)^{l_\lambda}\), whose leading and constant coefficients are nonzero.
A vanishing linear combination for \(r\) consecutive indices therefore vanishes everywhere.
Applying the product of the shift factors for the other roots isolates each chosen root and acts invertibly on its polynomial coefficients, proving independence.

For \(t\in\operatorname{supp}p\) and \(0\le i<r\) use the row \(w_{t+i}\) with a separate index \(a=(t,i)\), and put \(n_a=t+i\).
For every \(\epsilon>0\) there are positive \(c_a\) and an invertible numerical matrix \(H\) such that the rows \(v_a=c_a w_{n_a}H\) satisfy
\[
                    \sum_a v_a^* v_a=I,\qquad
                        \|v_a\|^2\le(1+\epsilon)p_t .                \tag{7}
\]
Here is a direct determinant calculation for these particular rows.
For real \(x_a\) set
\[
 M(x)=\sum_a e^{x_a}w_{n_a}^*w_{n_a},\qquad
             f(x)=\log\det M(x)-\sum_{t,i}p_t x_{t,i}.
\]
This function is bounded below.
For each \(t\) the matrix \(M(x)\) dominates the positive definite partial sum on that basis, so its log determinant is at least \(\sum_i x_{t,i}\) plus the logarithm of the squared modulus of the basis determinant.
Average these bounds with weights \(p_t\).
Minimize \(f(x)+\eta\|x\|^2\) for \(\eta>0\), which is possible by continuity and coercivity.
At any minimizer \(\eta\|x\|^2\) is bounded independently of \(\eta\) by comparison with zero.
Thus \(\nabla f(x)=-2\eta x\to0\) as \(\eta\downarrow0\).
With \(H=M(x)^{-1/2}\) and \(c_a=e^{x_a/2}\), the derivative in coordinate \(a\) is \(\|v_a\|^2-p_t\).
This gives (7) for sufficiently small \(\eta\).

### Finite support of a solution

Treat one scalar matrix entry at a time in (6) and stack its \(r\) unknown coefficients at each \(u\) as a column.
Writing that column as \(H Z_u\) and multiplying the observed equation at \(n_a\) by \(c_a\) gives
\[
                  \sum_u (v_a Z_u)u^{n_a}=Y_a,\qquad
                                     Y_a\in\mathbb CG .              \tag{8}
\]
First consider the bounded map \(T\) given by this left side on columns of square summable functions, with right translations.
In Fourier coordinates a row \((a,x)\) of the output adds the \(m\) scalars
\[
                b_u=v_a z_{u,xu^{-n_a}},\qquad
                             z_{u,y}\in\mathbb C^r .
\]
The vertices are the pairs \((u,y)\) and their masses are \(W_{u,y}=\|z_{u,y}\|^2\).
The sum of \(\sum_u |b_u|^2\) over all rows is \(\sum_{u,y}W_{u,y}\) by (7).

Join the \(m\) vertices in each row by all unordered pairs, with weight \((1+\epsilon)p_t\) on each pair at \(a=(t,i)\).
Include repeated edges with their multiplicities.
For every finite vertex set \(F\) its total internal edge weight \(E(F)\) satisfies
\[
                 E(F)\le Q|F|,\qquad Q=(1+\epsilon)r q(p)<1/m,        \tag{9}
\]
choosing \(\epsilon\) small in (5).
Indeed at fixed \(i\) apply (4) to the sets \(F_u u^i\), where \(F_u=\{y:(u,y)\in F\}\).
Integrating (9) on the finite level sets \(\{W>s\}\), \(s>0\), gives
\[
       \sum_{\text{rows}}\sum_{\{u,v\}}\min(|b_u|^2,|b_v|^2)
                              \le Q\sum_{u,y}W_{u,y}.               \tag{10}
\]
This uses \(|b_u|^2\le(1+\epsilon)p_t W_{u,xu^{-n_a}}\).

In each row separate a scalar of largest modulus and let \(L\) be the sum of the squares of all the others.
Then \(L\le\sum_{\{u,v\}}\min(|b_u|^2,|b_v|^2)\).
The squared norm of the array of selected scalars is therefore at least \((1-Q)\sum W\), whereas the squared norm of the sums of all remaining scalars is at most \((m-1)Q\sum W\).
The reverse triangle inequality gives
\[
                  \|T z\|_2\ge
             \left(\sqrt{1-Q}-\sqrt{(m-1)Q}\right)\|z\|_2 .          \tag{11}
\]
This shows the affiliated solution of (8) is already bounded.
In detail, write the unknowns as a row and (8) as \(Z B=Y\), with entries of \(B\) given by the scalar coefficients times \(u^{n_a}\).
The inequality on \(L^2(\mathcal N(G))\) for right multiplication says \(B B^*\) is bounded below by the square of this positive constant.
Indeed a nonzero spectral projection strictly below that bound would violate the inequality on one of its rows after summing the row inequalities.
Thus \(B^*(BB^*)^{-1}\) is a bounded right inverse and multiplying the affiliated equality by it gives bounded entries of \(Z\).
They are in particular square summable for the finite trace.

To prove finite support, take a finite vertex set \(F_0\) containing all the vertices in rows where \(Y\) is nonzero.
Choose \(Q<Q'<1/m\).
Among finite supersets \(F\) of \(F_0\) maximize \(E(F)-Q'|F|\).
A maximum is attained since (9) forces the expression to tend to minus infinity with the cardinality, and bounded cardinalities give only finitely many possible weights by the finite degree and finite list of edge weights.
For every finite subset \(U\) of the complement,
\[
                 E(U)+E(U,F)\le Q'|U|,
\]
where the second term counts edges between the sets.
This follows by comparing \(F\cup U\) with \(F\).
Integrate this inequality on the positive level sets of \(W\) in the complement.
In the resulting bound charge the minimum of the two squared scalar moduli on pairs outside \(F\) and the squared modulus of the outside scalar on pairs crossing into \(F\).
Their total is at most \(Q'\sum_{(u,y)\notin F}W_{u,y}\) by (7).

Each row meeting the complement has zero sum.
If all its vertices are outside, the sum of its squared scalar moduli is at most \(mL\), since the largest scalar is the negative sum of the others.
If it also meets \(F\), each outside scalar is counted at least once on a crossing pair.
Summing and using (7) gives
\[
        \sum_{(u,y)\notin F}W_{u,y}\le
                         m Q'\sum_{(u,y)\notin F}W_{u,y}.
\]
Hence the outside sum vanishes.
Undoing the numerical change proves the finite support assertion for (6).
The label counts of \(X^{dn}\) are now uniformly bounded by (6), and multiplication by the finitely many remaining powers gives the same conclusion for all exponents.

### Recovering the ranks

For each \(i,\lambda\) set \(e_{i,\lambda}=\sum_{u\in\Omega_i} A_{u,\lambda,0}\).
This is a finite group-ring matrix and satisfies \(D e_{i,\lambda}=\pi_{i,\lambda}D\), with \(\pi_{i,\lambda}\) the numerical coordinate projection in (2), by the range property used in (6).
Injectivity of \(D\) gives idempotence and equality of its rank with \(r_{i,\lambda}\) as in [C2057 (19)–(20)](Yin_C_A2057_v1.md#an-idempotent-from-the-individual-summands).
The solution to that linear equation on its actual finite support is unique.
Coefficient comparison is a finite linear system over the splitting field with the basis entries adjoined, so the solution has algebraic coefficients.
Conjugating coefficients and changing the numerical rows to the basis at the conjugate root gives the corresponding equation there.
Uniqueness again identifies the idempotents.
The Frobenius argument in [the numerical block case](#removing-entire-numerical-blocks) therefore applies and proves (5).

### A separate finite column test

The rank argument only needs group-ring entries for the sums \(e_{i,\lambda}\).
It also works in a different case, without (4).
For each \(u\) let \(R_u\) be a numerical basis matrix for the common kernel of all coefficient matrices in the parts \(D_{i,\lambda,v}\) with \(v\ne u\).
The empty basis is allowed.
Use the right \(\mathbb CG\)-submodule \(\mathcal W\) of \((\mathbb CG)^k\) generated by the columns
\[
                X^{dn} R_u,\qquad u\in\Omega,\qquad 0\le n<r .
                                                                    \tag{12}
\]
Then \(\mathcal W=(\mathbb CG)^k\) implies rationality and equality of the weights at conjugate roots and the sign.
In fact each \(e_{i,\lambda}\) maps \(\mathcal W\) into \((\mathbb CG)^k\).

To see this, multiply (6) on the right by \(R_u u^{-n}\).
Only the coefficients \(A_{u,\lambda,j} R_u\) remain, and each is over the group ring by inversion of the numerical basis at \(0,\ldots,r-1\).
All \(A_{v,\lambda,j}R_u\) for \(v\ne u\) are zero by definition.
Thus \(e_{i,\lambda}R_u\) is over the group ring.
Moreover \(e_{i,\lambda}\) commutes with \(X^d\), by left multiplication by \(D\) and commutation of \(\pi_{i,\lambda}\) with the direct sum in (2).
This proves the assertion and allows the preceding rank argument.
Using all \(n\ge0\) in (12) gives exactly the same module, since the finite basis calculation expresses every \(X^{dn} R_u u^{-n}\) as a numerical linear combination of the initial \(r\) such matrices.

In particular a negative example at \(b=k=4\) on a torsion-free group could only have the partition \(3+1\) and \(\sum_\lambda c_\lambda=1\) in (3).
In the original numerical basis the singleton coefficient then has rank one and can be written \(z c\) for a numerical column and row.
The numerical line spanned by \(z\) is invariant under the original integral \(Q_i\), and its eigenvalue is a nonzero integer since the line is rational.
Let \(R\) be a basis matrix of \(\ker c\).
The entries in the finite list of rows
\[
                           cX^{dn}R,\qquad 1\le n<r ,
\]
must generate a proper right ideal of \(\mathbb CG\).
Indeed \(R\) is a choice of \(R_u\) for the direction of the triple, so the module in (12) contains the kernel of \(c\) over the group ring already at \(n=0\).
If the right ideal were the whole ring this module would also map onto \(\mathbb CG\) under \(c\), which would give the sign.
The test uses equality of modules in the group ring, with no passage to closure.

### A norm obstruction on a pair of directions

For some applications no finite sets need be chosen.
In the reduced group algebra write
\[
               B_{uv}(p)=\sum_t p_t u^t v^{-t}.
\]
Right translation and Cauchy–Schwarz bound the average pair intersection in (4) by \(\|B_{uv}(p)\| \sqrt{|F_u||F_v|}\).
Consequently \(q(p)\le(m-1)\max_{u\ne v}\|B_{uv}(p)\|/2\).
The probabilities for separate pairs can be combined by ordinary convolution on the nonnegative integers.
In fact \(B_{uv}(p*p')=\sum_t p_t u^t B_{uv}(p')v^{-t}\) has norm at most the smaller of the two separate norms, using commutativity of convolution.

Thus if the support bound on all powers fails, or if \(\mathcal P_G(X)<0\), some pair satisfies
\[
            \inf_p\left\|\sum_t p_t u^t v^{-t}\right\|
                              \ge \frac{2}{m(m-1)r}.                 \tag{13}
\]
This gives a bounded functional \(\varphi\) of norm at most one on the reduced algebra of \(\langle u,v\rangle\) with
\[
           \varphi(u a v^{-1})=\varphi(a),\qquad
                          \Re\varphi(1)\ge\frac{2}{m(m-1)r}.
\]
Indeed for the uniform averages over \(0,\ldots,N-1\), take matrix coefficients of the regular representation of this subgroup of norm at most one whose real values on the averages are within \(1/N\) of their norms.
Restriction to the subgroup preserves the norms by right coset decomposition.
Average the functionals themselves under the isometry \(a\mapsto u a v^{-1}\) over the same \(N\) indices.
Their values at the unit retain this lower bound up to \(1/N\), and their invariance defects have norm at most \(2/N\) by telescoping.
Take a diagonal convergent subsequence on the countably many group elements and extend by linearity and continuity.

The overlap restriction does not settle the cases where it holds.
For example two commuting directions give norm one in (13) by the cyclic group generated by \(u v^{-1}\).
The two-coset question at larger widths, and the original determinant-class and uniformity questions for unrestricted torsion-free inputs, remain open here.

## Current assessment

[Selected decision](#decision-reviewed-four-observed-labels)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T09:58 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The four-label sign and the necessary partitions, strict scalar rank, overlap and column tests, the free pair case and the obstruction (13). |
| argument | [Argument](#argument) | The reduction to two right cosets, graph and rank estimates, smoothing the numerical rows, finite support from the overlap bound, Galois descent, a finite module and an invariant functional. |
| dependency | [C2057](Yin_C_A2057_v1.md#decision-reviewed-centralizer-weights) | Directions after powering, integral structure, the range splitting, weights, conjugation of the rows, trace congruences and cyclic subgroups. |
| dependency | [C1773](Yin_C_A1773_v1.md#decision-reviewed-short-relations) | The short cycles forcing an infinite metabelian quotient in a torsion-free group. |
| dependency | [C1495](Yin_C_A1495_v1.md#decision-reviewed-metabelian-quotient) | Injectivity of a trinomial on such a group. |
| dependency | [C9 v2](Yin_C_A0009_v2.md#decision-reviewed-cyclic-inertia) | The angular bound on the scalar kernel for three pairwise differences of infinite order. |
| support | [C9 v9](Yin_C_A0009_v9.md#statement) | Comparison with the smaller bound for signed coefficients. |

### Decision reviewed-four-observed-labels

| Field | Value |
| --- | --- |
| date | 2026-12-27T10:06 |
| status | proved |
| reason | I accept the sign at the indicated widths, the scalar rank inequality and the additional tests and obstructions at arbitrary size, with both injectivity hypotheses for the matrix results. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The four-label sign and the necessary partitions, strict scalar rank, overlap and column tests, the free pair case and the obstruction (13). |
| argument | [Argument](#argument) | The reduction to two right cosets, graph and rank estimates, smoothing the numerical rows, finite support from the overlap bound, Galois descent, a finite module and an invariant functional. |
| dependency | [C2057](Yin_C_A2057_v1.md#decision-reviewed-centralizer-weights) | Directions after powering, integral structure, the range splitting, weights, conjugation of the rows, trace congruences and cyclic subgroups. |
| dependency | [C1773](Yin_C_A1773_v1.md#decision-reviewed-short-relations) | The short cycles forcing an infinite metabelian quotient in a torsion-free group. |
| dependency | [C1495](Yin_C_A1495_v1.md#decision-reviewed-metabelian-quotient) | Injectivity of a trinomial on such a group. |
| dependency | [C9 v2](Yin_C_A0009_v2.md#decision-reviewed-cyclic-inertia) | The angular bound on the scalar kernel for three pairwise differences of infinite order. |
| support | [C9 v9](Yin_C_A0009_v9.md#statement) | Comparison with the smaller bound for signed coefficients. |
| review | [R2030](../audits/reviews/Yin_R_A2030_v1.md#finding) | Independent review of the rank cases, numerical averaging, finite support argument, finite column test and invariant functional. |
