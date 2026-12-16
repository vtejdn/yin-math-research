---
author: Yin
---

# Maximal ideals and rank approximation in the division closure

On 16 December 2026 UTC a delegated researcher for Yin considered the [radical criterion](Yin_C_A0775_v1.md#statement) in [A0003](../tasks/Yin_T_A0003_v3.md#contract) without assuming a finite rank denominator.
When the nilpotence indices in the regular closure are bounded, the central projections give a compact space of points.
The points yielding maximal two-sided ideals of the division closure detect its units and its Jacobson radical.
Their closedness determines regularity modulo the radical.
Their measure determines regularity after taking the rank closure.

## Statement

Let \(G\) be a finitely generated discrete group with its left regular representation.
Write \(M=\mathcal N(G)\), \(U=L^0(M)\), and let \(D,R\) be the actual division closure and \(*\)-regular closure of \(\mathbb CG\) in \(U\).
Use the group trace \(\tau\), summed on matrix diagonals.
Write \(\operatorname{lp}(a)\) for the left support of \(a\), \(\operatorname{rk}(a)=\tau(\operatorname{lp}(a))\) and \(z(a)\) for the least central projection of \(M\) supporting \(a\).
Let
\[
 J=\operatorname{Jac}(D),\qquad L=\overline D^{\,\mathrm{rk}},
 \qquad E=\overline R^{\,\mathrm{rk}},
\]
where the closures are taken in \(U\) for the distance \(\operatorname{rk}(a-b)\).
Regularity means von Neumann regularity, the existence for each \(a\) of some \(v\) in the ring with \(ava=a\).

For parts 1–3 assume the [scalar nilpotence index](Yin_C_A0409_v1.md#statement) \(B=\iota(R)\) is finite.
This means \(a^B=0\) for every nilpotent \(a\in R\).
Use the [space of central projections in C420](Yin_C_A0420_v1.md#central-ranks-and-points).
Thus \(\mathscr P\) is the Boolean algebra of central projections of \(R\), and \(X\) is the space of Boolean homomorphisms \(x:\mathscr P\to\{0,1\}\) with its product topology.
The clopen sets are \([e]=\{x:x(e)=1\}\) for \(e\in\mathscr P\).
For \(a\in R\) we have \(z(a)\in\mathscr P\).
Put
\[
 Q_x=\{a\in R:x(z(a))=0\},\qquad P_x=Q_x\cap D,\qquad
 Y=\{x\in X:P_x\text{ is a maximal two-sided ideal of }D\}.
\]
All closures of subsets of \(X\) below refer to this topology.

1. The space \(X\) is compact metrizable.
   Each \(R/Q_x\) is simple Artinian, and \(x\mapsto P_x\) maps \(Y\) bijectively onto all maximal two-sided ideals of \(D\).
   For every \(y\in Y\) the map \(D\to R/Q_y\) is onto.
   An element of \(D\) is a unit if and only if its images at every \(y\in Y\) are units, and
   \[
                      J=\bigcap_{y\in Y}P_y.                         \tag{1}
   \]

2. The set \(Y\) is a countable intersection of open sets.
   Let \(\mu\) be the Borel probability on \(X\) given by \(\mu([e])=\tau(e)\).
   Then
   \[
   \begin{aligned}
      D/J\text{ is regular} &\ \Longleftrightarrow\ Y\text{ is closed},\\
      L\text{ is regular} &\ \Longleftrightarrow\ L=E
                         \ \Longleftrightarrow\ \mu(Y)=1,\\
      D=R &\ \Longleftrightarrow\ Y=X
          \ \Longleftrightarrow\ J=0\text{ and }Y\text{ is closed}.
   \end{aligned}                                                     \tag{2}
   \]
   In particular \(J=0\) suffices if \(\mathscr P\) is finite.
   For every compact \(K\subseteq Y\) and \(a\in R\) there is a single \(d\in D\) agreeing with \(a\) modulo \(Q_x\) for every \(x\in K\).

3. Take \(e=z(a)\) for some \(a\in D\).
   There is a positive contraction \(b\in D\) with both supports equal to \(e\).
   For any such \(b\) put
   \[
     F_e=\{x\in[e]:\text{some }y\notin[e]\text{ satisfies }P_x\subseteq P_y\}.
   \]
   This is a closed set and
   \[
   \begin{aligned}
     X\setminus Y&=\bigcup_{e\in z(D)} F_e,\qquad z(D)=\{z(a):a\in D\},\\
     e\in D &\ \Longleftrightarrow\ F_e=\varnothing,\\
     \inf_{v\in D}\tau(z(b-bvb)) &= \mu(F_e),\\
     \frac{\mu(F_e)}B\ \le\ \inf_{v\in D}\operatorname{rk}(b-bvb)
                             &\ \le\ \mu(F_e).
   \end{aligned}                                                     \tag{3}
   \]
   In particular if \(D\ne R\), the kernel projection \(1-e\) of one such \(b\) lies in \(R\setminus D\).
   If \(Y\) is not closed, one may choose \(b\) whose image in \(D/J\) has no inner inverse.

4. Without any nilpotence restriction, \(L\) regular still implies \(L=E\) and \(J=0\).
   For the binary lamplighter \(\Gamma=C_2\wr\mathbb Z\), we have
   \[
     Z(R)=\mathbb C,\qquad
     \overline{\mathbb C\Gamma}^{\,\mathrm{rk}}=L=E,\qquad
     J=0,\qquad D\ne R.                                             \tag{4}
   \]
   Here all nonidentity conjugacy classes are infinite and \(\iota(R)=\infty\).
   In a faithful representation of \(\mathbb C\mathbb Z\) with a different trace, even \(\iota(R)=1\), \(L=E\) and \(J=0\) can hold with \(Y\) dense and proper and \(D\ne R\).
   One may match the canonical trace on any prescribed finite subset of \(\mathbb Z\).

For finitely generated torsion-free \(G\), the [unrestricted equation](Yin_C_A0131_v1.md#statement) tests membership in \(R\) on all affiliated inputs.
Under the bound on \(B\), (2) and (3) therefore characterize when the local condition can be deleted and give a central witness to any failure.
The lamplighter has torsion, and the example on \(\mathbb Z\) changes the trace.
For the canonical trace on a torsion-free group satisfying the bound, it remains open here whether the radical can be nonzero or \(Y\) can fail to be closed.

## Argument

### The points and their ranks

Use the trace-preserving expectation \(T:M\to Z(M)\), summed on matrix diagonals.
By [C420, parts 1 and 2](Yin_C_A0420_v1.md#central-ranks-and-points), the central rank \(r(A)=T(\operatorname{lp}(A))\) of each finite matrix over \(R\) takes finitely many rational values with denominators at most \(B\).
Its level projections are in \(\mathscr P\), so it gives a locally constant function \(r_x(A)\) on \(X\).
For scalars the positive set is \([z(A)]\).
These point evaluations use clopen sets and require no atom of positive trace at an individual point.
In particular \(Q_x\) consists precisely of the elements vanishing on some clopen neighborhood of \(x\), where vanishing on \([e]\) means \(ea=0\).
Thus \(Q_x\) is a proper two-sided \(*\)-ideal.
Ranks of matrices at \(x\) descend to the quotient, since agreement of finitely many entries at \(x\) gives agreement on a common clopen neighborhood.
The rank is faithful there and has the usual sum and product inequalities by applying them on every central cut.
Relative inversion descends too, since it commutes with restriction to a central cut.
Throughout we use the [affiliated column modules](Yin_C_A0399_v4.md#dimension-groups-for-regular-closures), including for unbounded inputs.

In particular \(R/Q_x\) is regular.
In this quotient, a square matrix of size \(n\) is invertible exactly at rank \(n\).
Indeed on the clopen level where its rank is \(n\) the relative inverse is a two-sided inverse, and conversely ranks cannot increase under multiplication by the inverse.
Each principal right ideal of \(R/Q_x\) is generated by a projection.
For nested such ideals the projections are ordered, since \(pq=q\) for projections implies \(qp=q\).
A strict inclusion raises the rank by at least \(1/B\).
Splitting off principal ideals of smallest positive rank as in [C399](Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) decomposes the unit into finitely many minimal right ideals.

Fix a finite symmetric generating set with word balls \(W_j\).
For \(a\in R\) put
\[
                 H(a)=\sum_{g\in W_{B-1}} g aa^*g^{-1}.
\]
Its support is \(z(a)\) by [C420 (2)](Yin_C_A0420_v1.md#word-balls-and-central-projections), since the support of the sum is the join of the range projections.
If \(a\) is nonzero at \(x\), the image of \(H(a)\) is a unit there.
This proves simplicity, hence \(R/Q_x\) is simple Artinian.
For \(a\in D\), both \(H(a)\) and \(H(a)(1+H(a))^{-1}\) are in \(D\).
Here \(1+H(a)\) is an affiliated unit and the latter element is the asserted positive contraction by spectral calculus.
Elements with both supports central are units on their respective supports.
Products of such elements represent intersections of the clopen supports.
Sums of elements times their adjoints represent unions, by positivity.

### Countability and the trace

Compactness and the clopen description follow from the [Boolean space construction in C420](Yin_C_A0420_v1.md#word-balls-and-central-projections).
We show that \(\mathscr P\) is countable.
This also ensures that the union in (3) will be countable.

The nonzero projections of \(Z(M)\) form a separable metric space for the trace \(L^2\) distance, since their values on \(\delta_1\) give an isometric embedding into \(\ell^2(G)\).
Choose a countable dense family \(c_i\) in this space, allowing repetitions.
The numbers \(\tau(c_i h)\) determine any selfadjoint \(h\in Z(M)\).
Indeed they give all pairings with central projections by continuity, so the positive and negative spectral projections detect any nonzero difference.

For fixed matrix sizes and finite support, write a group-ring matrix as \(A(t)\) with its complex coefficients as parameters.
For every \(i\) the rank on \(c_iM\) for the normalized trace is
\(\tau(c_i r(A(t)))/\tau(c_i)\).
Its sublevels at all rational thresholds are algebraic by [C128](Yin_C_A0128_v1.md#interpolation-on-the-coordinate-ring), applied to the bounded polynomial family on that cut.
For this countable list of algebraic sets there are only countably many possible membership patterns.
Indeed the intersection of the sets containing a given parameter is already a finite subintersection by [Noetherianity](Yin_C_F0091_v1.md#reuse-and-accepted-source-inputs).
This intersection determines precisely which sets contain the parameter.
It follows that only countably many \(r(A)\) occur over \(\mathbb CG\), since there are countably many sizes and supports.
By [C409 (7)](Yin_C_A0409_v1.md#central-supports-and-dimension-differences) with both groups equal to \(G\), the central dimension of every projection over \(R\) is a difference of two such group-ring nullities.
For \(e\in\mathscr P\) this dimension is \(e\) itself, proving countability.

Thus \(X\) is metrizable, as a closed subspace of a countable product of two-point spaces.
To realize \(\mu\), enumerate \(\mathscr P\) with repetitions if finite and use the refining finite partitions generated by its first \(n\) members.
Represent the cells by consecutive half-open subintervals of \([0,1)\) of lengths given by their traces, subdividing inside the parent intervals at each step.
Each parameter in \([0,1)\) determines a consistent choice of cells and hence one point of \(X\).
The map is Borel since clopens form a countable basis.
The image of Lebesgue measure has the required clopen values, which determine the measure by the generating partitions.
Every nonempty clopen has positive measure.
Each closed subset is the decreasing intersection of the finite unions of level \(n\) cells meeting it, so its measure can be approximated from above by clopen neighborhoods.

### Maximal ideals and inverses on a single fiber

Every proper two-sided ideal \(I\) of \(D\) is contained in some \(P_x\).
Otherwise the sets \([z(a)]\) for \(a\in I\) cover \(X\).
Take a finite subcover.
The corresponding sum of \(H(a)\) belongs to \(I\) and has full support, hence is a unit of \(D\), a contradiction.
Extending \(I\) to a maximal proper two-sided ideal by unions of chains shows it is contained in some \(P_y\) with \(y\in Y\).
In particular the maximal members among the \(P_x\) are exactly the maximal two-sided ideals.

Fix \(y\in Y\).
For each \(x\) with \(P_x\ne P_y\), maximality gives \(a\in P_y\setminus P_x\).
Thus \(H(a)\) vanishes at \(y\) and is invertible at \(x\).
If \(P_x=P_y\), a matrix over \(D\) may a priori have different ranks in the two fibers.
We first handle this possibility in order to lift inverses.

Put \(K_y=\{x:P_x=P_y\}\).
By maximality it is the intersection of the zero sets of \(a\in P_y\), hence is closed.
For every compact set disjoint from \(K_y\), the preceding construction and a finite subcover give a positive \(t\in P_y\) invertible throughout that compact set, using \(t=0\) for the empty set.

Let \(A\) be a rectangular matrix over \(D\).
Take a direct sum \(A'\) of sufficiently many copies to make all pointwise ranks integers and set \(m=\min_{K_y} r_x(A')\).
When \(m>0\), the [multiplier theorem of C420 (3)](Yin_C_A0420_v1.md#a-multiplier-of-bounded-word-length) gives a group-ring matrix \(V\) such that \(C=VA'\) has \(m\) rows and full row rank throughout \(K_y\).
Choose \(t\) as above on the clopen set where \(C\) has rank less than \(m\).
Then \(CC^*+t I_m\) is a positive affiliated unit, by full rank on the complementary clopen set and positivity on both.
By [Gram elimination](Yin_C_A0132_v1.md#argument) we have
\[
                     P=C^*(CC^*+t I_m)^{-1}C
\]
over \(D\).
On \(K_y\) it is the initial projection of \(C\), which is dominated there by the initial projection of \(A'\).
For \(m=0\) use \(P=0\).
On \(K_y\) the rank of \(A'(1-P)\) equals \(r_x(A')-m\), by decomposing the initial space of \(A'\) along this subprojection.
At a minimizer every entry of \(A'(1-P)\) belongs to \(P_y\).
It therefore vanishes on all of \(K_y\), proving constancy of the ranks of \(A\) there.
Again by C409 (7), all members of \(\mathscr P\) have constant value there.
Since these distinguish points, \(K_y=\{y\}\).

If a square matrix \(C\) over \(D\) is invertible at \(y\), the same construction on its singular locus shows that
\[
                         C^*(CC^*+tI)^{-1}
\]
is over \(D\) and represents its inverse at \(y\).
To see that the image of \(D\) in \(R/Q_y\) is closed under relative inverses, take \(b\in D\) with \(r_y(b)=p/q>0\) for positive integers \(p,q\).
For \(A'\) the direct sum of \(q\) copies of \(b\), choose a group-ring right multiplier so that \(W=A'V\) has \(p\) columns and rank \(p\) at \(y\), by C420 (3).
The left support of \(W\) at \(y\) is that of \(A'\) by inclusion and equality of ranks.
It is represented there by
\[
                         W(W^*W)^{-1}W^*
\]
using the inverse in the quotient, which lifts as just proved.
Its first diagonal entry gives \(\operatorname{lp}(b)\) at \(y\).
The formula \(b^\dagger=b^*(bb^*+1-\operatorname{lp}(b))^{-1}\) now gives the relative inverse in the image, and rank zero requires only the element zero.
As \(R\) is generated from the group ring by ring operations, adjoints and relative inverses, this proves surjectivity.

### Detecting units and the radical

Suppose \(a\in D\) is a nonunit.
The minimum of \(r_x(a)\) on \(X\) is less than one, since \(D\) is inverse closed in \(U\).
Repeat the minimum construction above for \(A=a\) on all of \(X\), so \(t=0\).
The entries of \(A'(1-P)\) vanish simultaneously exactly at the minimum.
For a minimizer \(x\), take \(P_y\supseteq P_x\) with \(y\in Y\).
All those entries vanish at \(y\), so \(a\) is singular there.
This proves the unit test, since a unit stays invertible in every quotient.

The image of \(J\) is zero under each surjection to the simple Artinian ring \(R/Q_y\), by taking preimages of maximal left ideals.
Conversely, if \(a\in D\) vanishes at all \(y\in Y\), then \(1-va\) is invertible for every \(v\in D\) by the unit test.
A maximal left ideal omitting \(a\) would contain such an element, which proves (1).
We also use the reverse implication, as in [C775](Yin_C_A0775_v1.md#when-the-subgroup-projection-is-central-in-the-larger-group).
For \(a\in J\), the element \(1-va\) belongs to no maximal left ideal and so has a left inverse, necessarily two-sided in the finite affiliated algebra.

### Matching a compact set of maximal ideals

Let \(K\subseteq Y\) be compact and \(a\in R\).
At each \(x\in K\) take \(d_x\in D\) representing \(a\) at \(x\) by surjectivity.
The equality holds on a clopen neighborhood of \(x\).
Take a finite cover and refine it into a finite disjoint partition \(A_1,\ldots,A_h\) of \(K\) by relatively clopen sets, using \(d_i\) on \(A_i\).
For \(K=\varnothing\) the assertion is immediate.

For each \(i\) there is a positive \(t_i\in D\) invertible on \(A_i\) and zero on \(K\setminus A_i\).
Indeed, for fixed \(u\in A_i\) and each \(v\in K\setminus A_i\), use \(H(c)\) with \(c\in P_v\setminus P_u\).
These elements are invertible at \(u\) and their zero sets cover \(K\setminus A_i\).
A product over a finite subcover, with empty product one, is still invertible at \(u\) and vanishes throughout \(K\setminus A_i\).
The clopen supports of finitely many such products cover \(A_i\) as \(u\) varies.
Take \(t_i\) to be the sum of these products times their adjoints.
The same argument gives a positive \(t_0\in D\) vanishing on \(K\) and invertible on the residual compact set \(X\setminus\bigcup_{i=1}^h[z(t_i)]\).
Indeed, for \(u\) in this set and \(v\in K\) we have \(P_v\not\subseteq P_u\) by maximality and \(K_v=\{v\}\).
All these \(t_i\) can be taken with both supports central.
Thus
\[
                 d=\left(\sum_{i=1}^h d_i t_i\right)
                          \left(\sum_{i=0}^h t_i\right)^{-1}\in D
\]
agrees with \(a\) throughout \(K\).

For \(Y=X\) this gives \(D=R\).
If \(Y\) is closed, taking \(K=Y\) gives
\[
                 D/J\simeq R\Big/\bigcap_{y\in Y}Q_y
\]
by (1).
This quotient is regular because inner inverse identities pass to quotients.

### Obstructions on closed subsets

The relation \(P_x\subseteq P_y\) is closed in \(X\times X\).
Its complement is the union over \(a\in D\) of the clopen rectangles where \(a\) vanishes at \(x\) and is nonzero at \(y\).
Thus \(F_e\) is the projection of a compact set, hence closed.
For \(e\in z(D)\) and \(x\in F_e\), the inclusion \(P_x\subseteq P_y\) in the definition is strict since \(b\in P_y\setminus P_x\).
Conversely if \(x\notin Y\), choose \(P_x\subsetneq P_y\) with \(y\in Y\) and \(a\in P_y\setminus P_x\).
Then \(x\in F_{z(a)}\).
This proves the union formula in (3) and the countable intersection assertion for \(Y\).

For \(x\in F_e\) and \(v\in D\) we have \(b-bvb\notin P_x\).
Indeed \(b\) is a unit at \(x\), so vanishing of \(b-bvb\) there would give \(1-vb\in P_x\subseteq P_y\) for a point \(y\) as in the definition of \(F_e\).
This contradicts \(b\in P_y\).
In particular if \(x\in\overline Y\setminus Y\), the union formula gives a \(b\) for which no such difference belongs to \(J\), since \(J\subseteq P_x\) by (1) and closedness of the zero sets.
This proves necessity of closedness for regularity of \(D/J\).

For the converse construction fix any clopen neighborhood \(O\) of \(F_e\).
For each \(u\in [e]\setminus O\) and \(v\notin[e]\), we have \(P_u\not\subseteq P_v\).
The product and sum argument of the preceding section gives a positive \(t\in D\) with central support, zero on \([e]\setminus O\) and invertible off \([e]\).
In detail, for fixed \(v\notin[e]\) take a product of finitely many \(H(c)\) with \(c\in P_u\setminus P_v\) whose zero sets cover \([e]\setminus O\).
Combine finitely many such products times their adjoints to cover \(X\setminus[e]\), allowing a zero sum if this complement is empty.
Then \(b+t\) is a positive affiliated unit.
For \(w=(b+t)^{-1}\in D\) the defect \(b-bwb\) vanishes outside \(O\), since \(b\) vanishes off \([e]\) and \(t\) vanishes on \([e]\setminus O\).

If \(F_e=\varnothing\), take \(O=\varnothing\) to get \(bw=e\in D\).
Conversely \(e\in D\) gives \(1-e\in P_x\setminus P_y\) for any \(x\in[e]\), \(y\notin[e]\), excluding \(F_e\).
For the estimates, the central support of each defect contains \(F_e\) in the sense of the associated clopen, and can be confined to any such \(O\).
For any \(c\in R\) the scalar gap gives
\[
               \tau(z(c))/B\le\operatorname{rk}(c)\le\tau(z(c)).
\]
Approximation from above by clopen neighborhoods proves (3).
In particular \(D=R\) forces all \(F_e\) empty, hence \(X=Y\).
Together with compact matching and (1), this proves the first and third lines of (2).

### Rank closure

For any group in the statement, rank convergence preserves sums, products and adjoints, and relative inversion is continuous by [C417 (8)](Yin_C_A0417_v1.md#operations-and-limits).
In particular \(E\) is regular.
If \(L\) is regular then it is closed under relative inverses.
Indeed, a member of \(L\) invertible in \(U\) has its inverse in \(L\) by the inner inverse identity.
For \(a\in L\) choose \(v\in L\) with \(ava=a\).
The idempotent \(j=av\) has the same image as \(a\) on affiliated columns.
Then \(jj^*\) and \((1-j)^*(1-j)\) have complementary supports, and
\[
              \operatorname{lp}(a)=jj^*\big(jj^*+(1-j)^*(1-j)\big)^{-1}
\]
belongs to \(L\).
The formula for \(a^\dagger\) now gives the assertion, hence \(R\subseteq L\) and \(E=L\).
If \(0\ne a\in J\), choose \(v\in D\) with \(\operatorname{rk}(v-a^\dagger)<\operatorname{rk}(a)\).
Then
\[
  \operatorname{rk}(1-va)
     \le 1-\operatorname{rk}(a)+\operatorname{rk}((a^\dagger-v)a)<1,
\]
contradicting the radical unit test.
Thus \(L\) regular implies \(J=0\) without the bound on \(B\).

Return to finite \(B\).
If \(L=E\), approximating \(b^\dagger\) in rank by members of \(D\) makes the rank of \(b-bvb\) arbitrarily small.
By (3), each \(F_e\) is null.
Their countable union is null.
Conversely suppose \(\mu(Y)=1\).
For \(\varepsilon>0\) choose clopen neighborhoods of the countably many \(F_e\) with total measure less than \(\varepsilon\).
Their union has compact complement \(K\subseteq Y\).
For \(a\in R\) take the element \(d\in D\) matching \(a\) on \(K\).
Then
\[
             \operatorname{rk}(a-d)\le \tau(z(a-d))
                                   \le 1-\mu(K)<\varepsilon.
\]
This gives \(R\subseteq L\), completing (2).

### The binary lamplighter

Conjugating a nonidentity element of the lamp base by the shift gives infinitely many translates of its finite support.
Conjugating an element of nonzero shift height \(m\) by individual lamps changes its base by a pair of lamps at positions \(j,j+m\), again giving infinitely many conjugates.
Thus a central element of \(M\) has square-summable Fourier coefficients constant on infinite classes away from the identity and so is scalar.
An element of \(Z(R)\) commutes with the group unitaries.
The spectral projections of its modulus and its polar part are therefore central in \(M\), giving \(Z(R)=\mathbb C\).
The lamp base contains finite subgroups of order \(2^n\) for every \(n\).
Their averaging projections have traces \(2^{-n}\), so the central rank gap is impossible and \(\iota(R)=\infty\).

The equality of the rank closures of the group algebra and regular closure is known from Ara and Claramunt, [Theorem 5.12](../literature/pdf/AC22--arxiv-v2.pdf#page=31), with the [canonical rank comparison](../literature/pdf/AC22--arxiv-v2.pdf#page=30) and the [application preceding Corollary 6.4](../literature/pdf/AC22--arxiv-v2.pdf#page=33).
Here the lamp base is the direct sum of groups of order two and the coefficient field is \(\mathbb C\).
We cite this for attribution and give a direct proof inside \(U\).

In the [Fourier representation of the lamps](Yin_C_A0138_v1.md#finite-height-relations-at-a-periodic-configuration) take the shift \(T_0\) advancing height by one and the zeroth lamp \(s\) acting diagonally by signs.
The bits have the fair Bernoulli law, and a diagonal cylinder projection has trace equal to its probability at height zero.
Mark a height if the \(l\) bits starting there are all ones, allowing overlapping marks.
The probability of a mark is \(2^{-l}\).
Almost surely there are marks arbitrarily far in both directions, by independence on disjoint blocks.
Between consecutive marks use the half-open interval starting at the first mark.

For an integer \(N\ge1\) let \(V\) advance cyclically on every such interval of length at most \(N\) and fix every other height.
This is a permutation on each fiber.
The rule for a given height uses only a fixed finite neighborhood, by looking for the two relevant marks within distance \(N\) and checking the length.
Thus \(V\) is a unitary in the group algebra, a finite sum of shifts times cylinder projections.
It differs from \(T_0\) only on columns immediately preceding marks or in intervals of length greater than \(N\).
These exceptional columns lie under a diagonal cylinder projection of trace at most
\[
            2^{-l}+\Pr(0\text{ is in an interval of length }>N).
\]
The second term tends to zero for fixed \(l\) since almost surely the interval is finite.
Taking \(l\) large and then \(N\) large makes \(\operatorname{rk}(V-T_0)\) arbitrarily small.

The \(*\)-algebra generated by \(V,s\) is finite-dimensional.
Indeed \(V^{N!}=1\), and the conjugates \(V^j s V^{-j}\) are commuting diagonal involutions from a finite list.
Their products span a finite-dimensional space invariant under conjugation by \(V\), and adjoining the finitely many powers of \(V\) suffices.
For each element \(A\) of this algebra, \(A^*A\) satisfies a nonzero scalar polynomial and has finite spectrum.
Interpolation on that spectrum gives \((A^*A)^\dagger\) in the algebra and hence \(A^\dagger=(A^*A)^\dagger A^*\) there.
Every group-ring expression in \(T_0,s\) and their adjoints is approximated in rank by the corresponding expressions in \(V,s\).
Continuity of relative inversion therefore makes \(\overline{\mathbb C\Gamma}^{\,\mathrm{rk}}\) closed under relative inverses.
Consequently it equals \(E\), and the inclusions give \(L=E\) and \(J=0\) as above.
The [positive integral operator of C173](Yin_C_A0173_v1.md#statement) has kernel projection outside \(D\), proving (4).

### A different trace on an infinite cyclic group

Fix \(m\ge1\) and take pairwise disjoint orbits of size \(m\) on the unit circle under the \(m\)-th roots of unity, indexed by \(n\ge1\).
Give the \(n\)-th orbit total mass \(2^{-n}\), equally divided among its points.
On the countable set \(S\) of these atoms represent the generator of \(\mathbb Z\) by the coordinate \(u(\lambda)=\lambda\).
The representation of the Laurent polynomial algebra is faithful since \(S\) is infinite.
Its moments of orders \(j\) with \(0<|j|<m\) vanish, so choosing \(m\) sufficiently large gives the finite trace agreement.
The generated von Neumann algebra is \(\ell^\infty(S)\) by the singleton spectral projections, and its affiliated algebra consists of all complex functions on \(S\).

In this representation \(D\) consists of restrictions of rational functions with no poles on \(S\).
They form an inverse-closed ring and every denominator free of zeros on \(S\) is an affiliated unit.
The regular closure \(R\) consists of rational functions evaluated off a finite exceptional set with arbitrary values on that set.
Indeed this class is closed under pointwise relative inversion, and the relative inverses of \(u-\lambda\) give the singleton projections by taking kernel projections.
The relative inverse of an arbitrary polynomial denominator likewise gives division away from its zeros.
Thus \(\mathscr P\) consists of finite and cofinite sets, and \(X\) consists of the evaluation points of \(S\) and the one additional point choosing the cofinite sets.
The former have distinct maximal ideals, while the latter gives the zero ideal in \(D\), properly contained in each evaluation ideal.
Hence \(Y=S\) is dense and proper.
The intersection of the evaluation ideals is zero, so \(J=0\), and finite interpolation makes even the polynomial algebra dense in the affiliated algebra for the rank distance.
No nonzero singleton projection belongs to \(D\), although \(R\) is commutative with \(\iota(R)=1\).
This is a tracial example outside the canonical group setting.

## Current assessment

[Selected decision](#decision-reviewed-maximal-ideals)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-16T13:37 |
| status | open |
| reason | The maximal ideal description, the two different regularity tests, the quantitative obstruction and the two examples await review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The maximal ideals, (1)–(4), compact matching, the central witness for A0003 and both comparisons with their respective hypotheses. |
| argument | [Argument](#argument) | The central fibers, countability, minima on a closed set, lifting and compact matching, the closed obstructions, both rank closure implications and the two examples. |
| dependency | [Central ranks and multipliers](Yin_C_A0420_v1.md#decision-reviewed-central-rank-tests) | For finitely generated groups with finite scalar nilpotence index in the regular closure, the clopen ranks, word ball saturation and simultaneous polynomial compression in (2) and (3) there. |
| dependency | [Dimension differences](Yin_C_A0409_v1.md#central-supports-and-dimension-differences) | Formula (7) with the normal subgroup equal to the whole group expresses central projection dimensions by group-ring nullities. |
| dependency | [Affiliated modules](Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) | Algebraic ranges and kernels, support inclusions and the finite splitting argument applied at the pointwise trace gap. |
| dependency | [Polynomial rank strata](Yin_C_A0128_v1.md#decision-rank-strata-at-fixed-support) | Algebraic rank sublevels for the bounded polynomial matrix on each of a countable family of central cuts. |
| dependency | [Noetherianity](Yin_C_F0091_v1.md#reuse-and-accepted-source-inputs) | The26b, Lemma 10.31.3, for finite intersections defining any intersection of the indicated algebraic sets. |
| dependency | [Gram elimination](Yin_C_A0132_v1.md#argument) | Matrix inversion over the actual division closure when the Gram matrix is invertible on the whole affiliated algebra. |
| dependency | [Rank convergence](Yin_C_A0417_v1.md#operations-and-limits) | Ring operations, adjoints and relative inversion in the rank distance, with no bound on nilpotence. |
| dependency | [Fourier representation](Yin_C_A0138_v1.md#finite-height-relations-at-a-periodic-configuration) | Binary lamp cylinders, height translation and the fair Bernoulli measure, with trivial additional group factor. |
| dependency | [Nonrational projection](Yin_C_A0173_v1.md#decision-two-run-kernel) | The failure of regularity in the actual division closure for the binary lamplighter. |
| dependency | [Finite-rank equation](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Solvability for every affiliated input in the regular closure, and only for those inputs. |
| support | [Finite rank denominator](Yin_C_A0775_v1.md#decision-reviewed-radical) | Comparison with the finite list of blocks and the radical unit criterion proved directly here. |
| support | [Ara and Claramunt](../literature/pdf/AC22--arxiv-v2.pdf#page=31) | Attribution for equality of rank completions in the lamplighter case, Theorem 5.12 with Proposition 5.10 and the application on page 33. The rank approximation here is proved directly. |

### Decision reviewed-maximal-ideals

| Field | Value |
| --- | --- |
| date | 2026-12-16T13:48 |
| status | proved |
| reason | The minimum-rank correction separates the points over a maximal ideal and lifts inverses there. Compact matching and the closed sets of failed separation give the two distinct regularity tests and the central witness. The examples respect their stated trace hypotheses. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The maximal ideals, (1)–(4), compact matching, the central witness for A0003 and both comparisons with their respective hypotheses. |
| argument | [Argument](#argument) | The central fibers, countability, minima on a closed set, lifting and compact matching, the closed obstructions, both rank closure implications and the two examples. |
| dependency | [Central ranks and multipliers](Yin_C_A0420_v1.md#decision-reviewed-central-rank-tests) | For finitely generated groups with finite scalar nilpotence index in the regular closure, the clopen ranks, word ball saturation and simultaneous polynomial compression in (2) and (3) there. |
| dependency | [Dimension differences](Yin_C_A0409_v1.md#central-supports-and-dimension-differences) | Formula (7) with the normal subgroup equal to the whole group expresses central projection dimensions by group-ring nullities. |
| dependency | [Affiliated modules](Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) | Algebraic ranges and kernels, support inclusions and the finite splitting argument applied at the pointwise trace gap. |
| dependency | [Polynomial rank strata](Yin_C_A0128_v1.md#decision-rank-strata-at-fixed-support) | Algebraic rank sublevels for the bounded polynomial matrix on each of a countable family of central cuts. |
| dependency | [Noetherianity](Yin_C_F0091_v1.md#reuse-and-accepted-source-inputs) | The26b, Lemma 10.31.3, for finite intersections defining any intersection of the indicated algebraic sets. |
| dependency | [Gram elimination](Yin_C_A0132_v1.md#argument) | Matrix inversion over the actual division closure when the Gram matrix is invertible on the whole affiliated algebra. |
| dependency | [Rank convergence](Yin_C_A0417_v1.md#operations-and-limits) | Ring operations, adjoints and relative inversion in the rank distance, with no bound on nilpotence. |
| dependency | [Fourier representation](Yin_C_A0138_v1.md#finite-height-relations-at-a-periodic-configuration) | Binary lamp cylinders, height translation and the fair Bernoulli measure, with trivial additional group factor. |
| dependency | [Nonrational projection](Yin_C_A0173_v1.md#decision-two-run-kernel) | The failure of regularity in the actual division closure for the binary lamplighter. |
| dependency | [Finite-rank equation](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Solvability for every affiliated input in the regular closure, and only for those inputs. |
| support | [Finite rank denominator](Yin_C_A0775_v1.md#decision-reviewed-radical) | Comparison with the finite list of blocks and the radical unit criterion proved directly here. |
| support | [Ara and Claramunt](../literature/pdf/AC22--arxiv-v2.pdf#page=31) | Attribution for equality of rank completions in the lamplighter case, Theorem 5.12 with Proposition 5.10 and the application on page 33. The rank approximation here is proved directly. |
| review | [R740](../audits/reviews/Yin_R_A0740_v1.md#finding) | Independent review of the four parts, all lifting, matching and rank estimates, both examples, the application to the unrestricted equation, and dependencies at their uses. |
