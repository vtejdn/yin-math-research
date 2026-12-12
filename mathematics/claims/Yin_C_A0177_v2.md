---
author: Yin
---

# Two-run projections under independent commutative decorations and solvable direct factors

This project deduction for [A0003](../tasks/Yin_T_A0003_v3.md#contract) compares two ways of adjoining coefficients.
The [original spectral calculation](Yin_C_A0177_v1.md#decision-spectral-atoms) and [signed current calculation](Yin_C_A0173_v1.md#decision-two-run-kernel) give nonmembership in the intrinsic binary division closure.
The [decorated-period example](Yin_C_A0176_v1.md#decision-decorated-periods) rules out extending that proof by requiring each inverse gate to survive on words with one start and repeated circle labels.
The candidate below uses a finite number of repetitions of the bits with fresh decorations at every site.
It also exhibits a fixed torsion-free solvable direct factor allowing recovery of the same projections.
The earlier proofs and assessments retain their original scope.

## Statement

### Binary observations and the two projections

For a finite tracial von Neumann algebra \(\mathcal M\) write \(U(\mathcal M)=L^0(\mathcal M)\), with the affiliated algebra operations.
Use the [division closure](../audits/literature/MSY23/Yin_U003.md#definitions-47-and-410-two-closures-in-one-ambient-algebra) inside that ring, adjoining inverses of actual affiliated units.
For a discrete group \(J\), let \(U_J=U(\mathcal N(J))\) for the group trace, and write \(D_J,R_J\) for the division closure and the [\(*\)-regular closure](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions) of \(\mathbb CJ\) in \(U_J\).
The latter also contains the relative inverses between supports.

In a regular Bernoulli crossed product let \(p_j\) be independent copies of a binary projection of trace \(\beta\in(0,1)\) with \(p_j=S^{-j}p_0S^j\), where \(S\) advances the physical position by one.
Set \(q_j=1-p_j\), \(e=q_{-1}p_0\).
The projection \(e\) marks each transition from zero to one.
Between successive starts the edge bits form a word \(1^n0^m\) with \(n,m\ge1\).
Each cell includes its initial position and excludes the next start.
For the vertex and edge operators of [C173](Yin_C_A0173_v1.md#statement) and [C177 v1](Yin_C_A0177_v1.md#statement), use
\[
 \nabla=S^{-1}-1,\qquad g=\nabla(1-e),\qquad h=e+g^*(2p_0-1)g,
 \qquad \Pi=g(g^*g+e)^{-1}g^*,\qquad H=\Pi p_0\Pi .
\]
Write \(\pi_{\rm v}=\mathbf1_{\{0\}}(h)\) and
\(\pi_{a,c}=\mathbf1_{\{c/(a+c)\}}(H)\) for every coprime pair of positive integers \(a,c\).

### Assertions

1. Let the underlying coordinates be independent with the same law on a standard probability space.
   Each coordinate supplies its bit by the same measurable map, with arbitrary further data allowed at that site.
   Let \(\mathcal A\) consist of all finite sums of shifts with bounded measurable coefficients depending on finitely many coordinates, in the regular crossed product \(\mathcal M\) of the product space by the shift.
   Then \(\pi_{\rm v}\) and every \(\pi_{a,c}\) lie outside the division closure \(\mathcal D\) of \(\mathcal A\) in \(U(\mathcal M)\).
   It follows that for each countable discrete abelian lamp group \(K\) and any bit observation \(p\in\mathcal N(K)\) of trace strictly between zero and one, both projections lie outside \(D_{K\wr\mathbb Z}\).
   In particular the assertion holds for the entire group division closure \(D_W\) for \(W=(C_2\times\mathbb Z)\wr\mathbb Z\), using \(p_0=(1+k_0)/2\) for the order-two lamp \(k_0\).
   Here \((16h)^2\) is a positive element of \(\mathbb ZW\) with kernel projection \(\pi_{\rm v}\), and \(D_W\) is not von Neumann regular.

2. Let \(K\) be any finitely generated group and \(p\in R_K\) any projection of trace \(\beta\in(0,1)\).
   Let \(W=K\wr\mathbb Z\) use the restricted direct sum and let \(p_0\) be the copy of \(p\) at zero.
   For \(l=1,2\), \(A\subseteq\mathbb Z^l\) and \(s,t\in\mathbb Z^l\), let \(P_{A;s,t}\in\mathcal N(W)\) select exactly the starts for which \(ns+mt\in A\).
   There is a finitely generated torsion-free solvable group \(L_{l,A}\), depending only on \(l,A\), such that
   \[
        P_{A;s,t}\in R_{W\times L_{l,A}}\cap U_W,\qquad
        \tau(P_{A;s,t})
           =\beta(1-\beta)\sum_{\substack{n,m\ge1\\ns+mt\in A}}
                               \beta^n(1-\beta)^m .                \tag{1}
   \]
   If \(p\in D_K\), the same membership holds with \(D_{W\times L_{l,A}}\) in place of \(R_{W\times L_{l,A}}\).
   For fixed \(l,s,t\) the expression from the seed and group generators is independent of \(A\).
   Taking \(l=2\) allows any subset of pairs of lengths.
   For \(l=1\), varying \(A\subseteq\mathbb N_{\ge1}\) and testing the length of a bit of probability \(\max(\beta,1-\beta)\) already gives the full trace interval \([0,\beta(1-\beta)]\).
   The direct factor varies with \(A\) in this assertion.

3. For the single group \(L=L_{1,\{0\}}\), if \(p\in D_K\) as in assertion 2, both \(\pi_{\rm v}\) and all \(\pi_{a,c}\) belong to \(D_{W\times L}\cap U_W\).
   For \(K=C_2\) or \(C_2\times\mathbb Z\) with the order-two observation, each of these projections therefore witnesses
   \[
                     D_W\subsetneq D_{W\times L}\cap U_W.          \tag{2}
   \]
   If \(K\) is torsion-free, the groups in assertions 2 and 3 are torsion-free, with existence of the stated seed left as a hypothesis.
   Neither example of strict inclusion in (2) has torsion-free \(W\).

## Argument

### Binary cells in the indicated representations

In assertion 1, use \(\Omega\) for the product probability space, and the regular representation on \(L^2(\Omega)\bar\otimes\ell^2(\mathbb Z)\).
The shift acts on heights, and a local coefficient reads the corresponding translated window at each height.
Under the physical convention \((S\xi)_i=\xi_{i-1}\), \(p_j\) at height \(i\) reads the bit at \(i+j\).
The trace is integration of the zeroth shift coefficient.
In assertion 2 the projections at distinct sites are independent because they belong to distinct tensor factors in the base group, and the group trace vanishes at every nonzero shift degree.
Thus in both cases the bit projections and the shift generate a normal trace-preserving copy of the binary Bernoulli crossed product, by [the representation calculation of C164](Yin_C_A0164_v1.md#independent-projections-at-the-lamps).
Such inclusions preserve spectral projections, supports, relative inverses and actual inverses by functional calculus and polar decomposition.

Starts occur unboundedly in both directions almost surely by independent trials on disjoint adjacent pairs.
The [cell calculation for the edge contraction](Yin_C_A0177_v1.md#the-edge-projection-on-one-cell) gives the affiliated inverse of \(g^*g+e\) and identifies \(\Pi\) on each cell with the mean-zero projection.
For \(H\) the only interior eigenline on the cell has eigenvalue \(m/(n+m)\), with vector constant \(m\) on the first run and \(-n\) on the second.
For a vector in the kernel of \(h\) the vertex values at the marks vanish, and the currents \((2p_i-1)(v_{i+1}-v_i)\) on that cell must be equal.
The total increment is \((n-m)\) times the current, and it must vanish because both marked endpoints have value zero.
Hence the cell gives a nonzero kernel precisely for \(n=m\), in which case taking the current equal to one gives a generator with entry one at the vertex just after the start.
This is the [signed current argument of C173](Yin_C_A0173_v1.md#kernel-on-two-consecutive-runs) with vanishing endpoints on actual cells.

In the next three steps only the individual bits are prescribed.
The extra coordinates at distinct sites need never be identified.
In particular the proof avoids the [collision of repeated endpoint labels](Yin_C_A0176_v1.md#the-equations-on-one-return-interval).

### A square matrix with a prescribed last-coordinate support

Write \(P\) for either \(\pi_{\rm v}\) or the specified \(\pi_{a,c}\).
For C173 take \(a=c=1\) and select the position one step after the start of each cell.
For the C177 atom \(c/(a+c)\), with \(a,c\) coprime and positive, select the starting position.
Let \(E\) be the multiplication projection of the selected positions, which is \(S e S^*\) in the first case and \(e\) in the second.
Call a cell of lengths \(n,m\) successful if \(cn=am\).
The compression \(EPE\) is diagonal and strictly positive on exactly the selected positions of successful cells.
Indeed the projection on each successful cell has rank one and its spanning vector is nonzero at that position, by [the current equations](Yin_C_A0173_v1.md#kernel-on-two-consecutive-runs) and [the edge eigenvector](Yin_C_A0177_v1.md#the-edge-projection-on-one-cell).
There is only one selected position per cell.
Write \(D_{\mathrm{bad}}\) for the multiplication projection onto the selected positions of all unsuccessful cells.
Then
\[
           \ker(1-E+EPE)=D_{\mathrm{bad}}U                         \tag{3}
\]
on the right module over the ambient affiliated ring \(U=U(\mathcal M)\).

Suppose \(P\in\mathcal D\).
The [finite realization by block operations](Yin_C_A0131_v2.md#linear-pencils-for-scalar-rational-operations) gives \(P=\alpha L_0^{-1}\delta\) with entries of \(\alpha,L_0,\delta\) in \(\mathcal A\) and \(L_0\) square and injective in the regular representation.
That construction uses only sums, products and inverses of actual affiliated units, so it applies to this coefficient algebra.
Use the bounded square matrix
\[
             M=\begin{pmatrix}L_0&\delta E\\-E\alpha&1-E\end{pmatrix}
                         \in M_N(\mathcal A).
\]
For last coordinate \(v\), the first row forces the top coordinates to be \(-L_0^{-1}\delta E v\).
The remaining equation is \((1-E+EPE)v=0\).
Thus the affiliated kernel projects in the last coordinate exactly onto (3).
If \(P_M\) is the orthogonal projection onto the Hilbert kernel and \(J_0\) extracts the last coordinate, the left support of \(J_0P_M\) is therefore \(D_{\mathrm{bad}}\).
This follows from equality of their image modules over \(U\), or directly from polar decomposition.

In the regular representation on the probability space with height fiber \(\ell^2(\mathbb Z)\), all these operators are decomposable.
More explicitly, \(P_M\) is the strong limit of \((1+j M^*M)^{-1}\) as \(j\) tends to infinity, and the left support of \(J_0P_M\) is the complement of the analogous limit for \(J_0P_MJ_0^*\).
These uniformly bounded limits are taken fiberwise by spectral calculus and dominated convergence.
The same reasoning applies to the zero kernel projection of \(L_0\).
Thus for almost every configuration \(\omega\), \(L_{0,\omega}\) is injective and
\[
         \overline{J_0\ker M_\omega}
                       =D_{\mathrm{bad},\omega}\ell^2(\mathbb Z).       \tag{4}
\]
No boundedness of the affiliated inverse of \(L_0\) is required.

### A fixed number of repetitions absorbs the boundary

Choose a propagation radius \(r\) for \(M\), so entries between heights farther apart than \(r\) vanish.
Choose an integer \(b>4rN\).
For \(n,m\) sufficiently large take \(I=[0,b(n+m)-1]\) and require the bit word on it to be \((1^n0^m)^b\), with a zero immediately before and a one immediately after.
This event has positive probability.
Let \(M_{\omega,I}\) have the input columns at all heights of \(I\) and all their output rows, so it suffices to retain the rows at distance at most \(r\) from \(I\).

If \(cn=am\), the map \(M_{\omega,I}\) is injective almost surely on this event.
Extending a kernel column by zero gives a global kernel vector and (4) forces its last coordinate to vanish everywhere, since \(I\) contains no selected position of an unsuccessful cell.
Injectivity of \(L_{0,\omega}\) gives the rest.

If \(cn\ne am\), restrict the output rows first to heights at distance greater than \(r\) from the complement of \(I\).
The kernel of these rows contains all restrictions to \(I\) of global kernel vectors.
Their last coordinates restricted to the \(b\) selected positions span \(\mathbb C^b\) by (4), since density in that finite-dimensional space implies equality.
Thus these rows have nullity at least \(b\).
Restoring all the omitted rows costs at most \(4rN\), by counting the two inner and two outer strips of width \(r\).
This gives a nonzero kernel of \(M_{\omega,I}\) almost surely on the event.
Consequently
\[
 \det\left((M_\omega^* M_\omega)_{I,I}\right)\ne0
                  \quad\Longleftrightarrow\quad cn=am              \tag{5}
\]
almost surely under the prescribed finite bit conditions.
The full output in the Gram product is essential.

### Coupling the arrays without repeating the decorations

Choose representative functions for the finitely many local coefficients.
The entries of \(M^*M\) have a fixed propagation bound and use decorations within a fixed finite distance of each row height.
Choose strips at both ends of all \(2b\) runs wide enough that every entry crossing a cut, including all the coordinates it reads, is supported inside the adjacent strips.
Include the finite exterior needed near the ends of \(I\).
Take the lengths larger than twice the strip width.
For each occurrence of a run and each labelled end position, draw the decorations in these strips once, independently across the distinct positions, conditional on their prescribed bits.
Use the same strip data for every pair \(n,m\).
Draw the interiors of the one-runs separately for each \(n\), independently across the \(b\) occurrences and the distinct sites, and likewise for the zero-runs for each \(m\).
Share the exterior data in the same way, drawing the two immediately adjacent coordinates conditionally on their prescribed bits and using the ordinary law farther out.
All these draws are mutually independent before reusing them across pairs.

For each individual pair this gives exactly the distribution of its needed finite coordinates conditional on the word and its two bordering bits.
In particular no two actual sites of a word have been identified.
By countability we can fix one realization for which (5) holds for every sufficiently large \(n,m\).

Order the Gram rows and columns by putting all one-runs first, and within each of the two groups put the boundary positions first in a fixed order.
The matrix is a sum of a block diagonal matrix \(\operatorname{diag}(A_n,B_m)\) and a matrix supported on fixed labelled boundary positions with entries independent of \(n,m\).
Indeed the within-run blocks read only that run and possibly the already fixed end data of its neighbors.
A crossing entry reads only the common strip data.
Expand the determinant by minors of the second summand as in [C173](Yin_C_A0173_v1.md#a-finite-sum-of-products-for-every-rational-numerator).
Only a fixed finite number of choices of row and column sets contribute.
For each choice the minor of the boundary summand is constant after the draws have been fixed.
In the complementary minor the numbers deleted on each diagonal block must agree, so the offset from the size of the first block occurs an even number of times in the cofactor sign.
Each surviving term is a constant times one function of \(n\) and one function of \(m\).
Thus the infinite array of these scalar determinants has bounded rank on every finite subarray.
Equation (5) on \(n=ak,\ m=c\ell\) gives an arbitrarily large diagonal array with nonzero diagonal, a contradiction.

### Group consequences of the finite-interval test

This proves the nonmembership in \(\mathcal D\).
For a countable discrete abelian group \(K\), the commuting unitaries of \(K\) generate \(\mathcal N(K)\), and a countable family of their spectral projections suffices, using arcs with rational endpoints in the angular coordinate.
List these projections as \(f_j\), \(j\ge1\).
The selfadjoint element \(T=\sum_{j\ge1}2\cdot3^{-j}f_j\) generates the same von Neumann algebra.
Indeed, for each fixed number of digits the subspaces cut out by their joint zero and one values have \(T\)-spectrum in disjoint closed intervals, since the total possible tail is \(3^{-j}\) after \(j\) digits.
Each \(f_j\) is therefore a Borel function of \(T\).
The spectral theorem with the trace distribution of \(T\) represents this lamp algebra as multiplication on a standard probability space.
In this representation \(p\) is the indicator of a measurable set.
The product trace and height representation identify the wreath group von Neumann algebra with the regular shift crossed product for these coordinates.
Its group ring is contained in \(\mathcal A\), proving the claim about \(D_{K\wr\mathbb Z}\).

For \(K=C_2\times\mathbb Z\), Fourier transformation in all lamp coordinates gives independent pairs of a fair bit and a Haar circle variable with the product law.
The lamp group ring acts by local Laurent polynomials with bit coefficients.
These generate the full multiplication von Neumann algebra of the product space since the individual bit projections and circle coordinates generate its product sigma-algebra.
After adjoining the shift this identifies the two ambient von Neumann algebras and gives \(D_W\subseteq\mathcal D\).
The same reasoning applies to \(K=C_2\) with the circle coordinate omitted.
In both cases the [positive integral scalar of C173](Yin_C_A0173_v1.md#statement) remains the same operator in the copy of the binary lamplighter subgroup, and the trace-preserving inclusion carries its kernel projection to \(\pi_{\rm v}\).
The operator \(h\) belongs to the group ring and \(H\) belongs to \(D_W\) by its displayed formula.
If \(D_W\) were regular, its positive definite involution would give the relative inverse of \(h\) there, and hence its kernel projection by [the support identities](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions).
This contradicts the preceding argument.
For general measurable observations in assertion 1, membership of \(p_0\) in a particular group division closure is not asserted.

### The solvable direct factor for a prescribed set

Take \(l,A\) as in assertion 2.
Let \(w(i)=\mathbf1_A(i)\), let \(\Lambda=\mathbb Z^{(\mathbb Z^l)}\) be the free abelian group of finitely supported integer functions with basis \(\delta_i\), and define
\[
             F(a,b)=\sum_{i,j\in\mathbb Z^l}a_i b_j w(i-j).
\]
On \(\Lambda\times\Lambda\times\mathbb Z\) use the multiplication
\[
     (a,b,h)(a',b',h')=(a+a',b+b',h+h'+F(a,b')).              \tag{6}
\]
The sum defining \(F\) is finite.
Bilinearity gives associativity, as both ways of multiplying three triples add the three contributions \(F(a,b'),F(a,b''),F(a',b'')\).
The zero triple is the identity and the inverse is \((-a,-b,-h+F(a,b))\).
The last coordinate is central and the quotient by it is free abelian.
This group is therefore nilpotent of class at most two and torsion-free.

For \(k\in\mathbb Z^l\) the simultaneous translation \(\delta_i\mapsto\delta_{i+k}\) on the first two coordinates fixes \(F\).
Use the semidirect product \(L_{l,A}\) by this action of \(\mathbb Z^l\), with translating element \(u^k\) fixing the last coordinate.
Write \(y_i=(\delta_i,0,0)\), \(z_j=(0,\delta_j,0)\), \(d=(0,0,1)\), \(y=y_0,\ z=z_0\).
The \(l\) standard translations together with \(y,z,d\) generate \(L_{l,A}\).
Indeed translation supplies each \(y_i,z_j\), which generate the first two coordinates modulo the last one.
The group is solvable and projection to the torsion-free translating group shows that every finite-order element lies in the torsion-free base.
By (6),
\[
         (u^i y u^{-i}) z (u^i y^{-1}u^{-i}) z^{-1}
                               = d^{w(i)}.                      \tag{7}
\]
If \(A\ne\varnothing\) this also generates \(d\).
The element \(d\) has infinite order even for \(A=\varnothing\).
Thus \(d-1\) is an affiliated unit, since the bilateral shift on each coset of \(\langle d\rangle\) has no nonzero invariant square-summable vector.

### Weighted motion from one start to the next

In \(J=W\times L_{l,A}\), the operators from the two factors commute.
The inclusions of the lamp groups preserve the original affiliated operations by the regular representation on each right coset.
The regular closures respect these inclusions since every relative inverse is determined by the two supports and the inverse identities.
In particular \(p_0\in R_J\), and \(p_0\in D_J\) if \(p\in D_K\).
For \(s,t\in\mathbb Z^l\), set
\[
 B_{s,t}=S(p_0 u^s+q_0 u^t),\qquad
 Z_{s,t}=eB_{s,t}\bigl(1-(1-e)B_{s,t}\bigr)^{-1}e,\qquad
 V_{s,t}=Z_{0,0}^*Z_{s,t}.                                      \tag{8}
\]
The operator \(B_{s,t}\) advances by one position, applying \(u^s\) on an edge of bit one and \(u^t\) on an edge of bit zero.
The factor \(1-e\) at the output stops the advance into a new start.
In the binary Bernoulli representation tensored with the second regular representation, \((1-e)B_{s,t}\) therefore preserves each finite cell and is nilpotent on its height positions.
Thus \(1-(1-e)B_{s,t}\) has zero kernel on the orthogonal sum of the cells almost surely and is an affiliated unit by finiteness.
No uniform bound on the cell inverses is used.

On a cell \([i,i+n+m)\), apply (8) to the starting position \(i\) with vector \(\xi\) from the second factor.
The inverse distributes it to the \(n+m\) positions in that cell, using its successive weights up to the position reached.
Of these terms, \(eB_{s,t}\) retains only the last, shifting it to the next start \(i+n+m\) with vector \(u^{ns+mt}\xi\).
The \(n\) one-edges contribute \(u^{ns}\) and all \(m\) zero-edges, including the last, contribute \(u^{mt}\).
This computation of the affiliated product can be made first on inputs at starts of cells of length at most \(k\), for each finite \(k\), where the series is uniformly finite.
Their projections increase to \(e\).
The formula on that union agrees with a bounded partial isometry because each start has exactly one successor and one predecessor and the weights are unitary.
The right support of the difference from this bounded operator vanishes since it kills the increasing projections and \(1-e\).
Thus \(Z_{s,t}\) is the stated partial isometry with both support projections \(e\).
The return \(Z_{0,0}^*\) brings the vector back to \(i\) without changing the weight.
In particular \(V_{s,t}\) acts at a start by \(u^{ns+mt}\) and vanishes on \(1-e\).

Writing \(V=V_{s,t}\), it follows that
\[
             P_{A;s,t}
              =\big((V y V^*)z(V y^{-1} V^*)z^{-1}-e\big)(d-1)^{-1}.
                                                                 \tag{9}
\]
Indeed the parenthesis vanishes away from starts by the support of \(V\) and commutation of \(e\) with the second factor.
At each start (7) gives \(d^{w(ns+mt)}-1\).
Thus the parenthesis equals the bounded product of the desired projection with \(d-1\), proving (9) in the affiliated ring.
All inverse operations in (8) and (9) are of actual units, for which the relative inverse in a regular closure is the ordinary inverse.
This proves the membership in (1), including the stronger conclusion in \(D_J\) for the rational seed.
The formulas for the group words and scalar operations depend only on the indicated fixed parameters and seed.
The subset \(A\) enters through (6).

### Selecting lengths and realizing the trace interval

The event that a cell \(1^n0^m\) starts at zero requires a preceding zero and a following one.
Its probability is \(\beta(1-\beta)\beta^n(1-\beta)^m\).
Distinct pairs give disjoint events, proving the trace in (1).
For \(l=2\) take \(s=(1,0)\) and \(t=(0,1)\).
Any set of pairs of positive lengths is then realized by that choice of \(A\).

Let \(l=1\), \(\lambda=\max(\beta,1-\beta)\), and let \(A\) range over subsets of the positive integers.
For \(\beta\ge1/2\) take \((s,t)=(1,0)\), and for \(\beta<1/2\) take \((s,t)=(0,1)\).
Summing (1) over the other run length gives
\[
                  \tau(P_{A;s,t})=(1-\lambda)^2
                                         \sum_{j\in A}\lambda^j . \tag{10}
\]
The weights add to \(\lambda(1-\lambda)=\beta(1-\beta)\).
Since \(\lambda\ge1/2\), each weight is at most the sum of all later weights.
Given any desired value in the interval, start with that remainder.
At step \(j\) use the \(j\)-th term if the remainder exceeds the sum of the later terms, and otherwise omit it.
In the first case subtracting the term leaves a nonnegative remainder, since the term is no larger than the later sum.
In both cases the new remainder is at most the later sum, by induction from the total-sum bound.
The remainders tend to zero.
This establishes the entire interval, including its endpoints, with the direct factor varying.

### Recovering the vertex and edge projections

Take \(l=1,\ A=\{0\},\ s=c,\ t=-a\) and assume \(p\in D_K\).
For the edge operator put \(X=H-c/(a+c)\) and \(C=P_{A;s,t}\).
For the vertex operator take \(a=c=1\), \(X=h\) and \(C=S P_{A;1,-1}S^*\), selecting the vertex after the start.
In either case \(X=X^*\) and \(X,C\in D_{W\times L}\), since \(p_0\) is rational there, \(g^*g+e\) is an affiliated unit, and (9) applies.
The chosen \(C\) has one coordinate on each cell with nonzero kernel of \(X\) and vanishes on all other cells.
On every selected cell the one-dimensional kernel has a generator nonzero on that coordinate.

Consequently \(X^2+C\) is an affiliated unit.
Indeed any vector in its kernel must lie in the kernels of both \(X\) and \(C\), whose intersection is zero on every cell.
On a selected cell normalize the generating vector \(v\) to have entry one at the chosen coordinate, whose unit vector is \(\delta\).
Then \((X^2+C)v=\delta\).
It follows that
\[
               Y=(X^2+C)^{-1}C,\qquad
               \mathbf1_{\{0\}}(X)=Y(Y^*Y+1-C)^{-1}Y^*.           \tag{11}
\]
The first map sends \(\delta\) to \(v\) and vanishes on the complementary coordinates.
Its right support is \(C\), so the second denominator is an affiliated unit.
On each selected cell (11) gives the projection onto the line of \(v\) by division by \(\|v\|^2\), and it is zero on every other cell.
These are affiliated identities on the measurable sum of finite cells and their bounded projection outputs agree with the spectral projections in \(U_W\).
Both inverses are therefore legal in \(D_{W\times L}\).

For the two groups in (2), assertion 1 gives the nonmembership in \(D_W\) and (11) gives the membership in the intersection.
Subgroup inclusion always gives \(D_W\subseteq D_{W\times L}\cap U_W\), so the inclusion is strict.
The [constant-fiber descent for a free abelian direct factor](Yin_C_A0132_v1.md#argument) does not extend to this torsion-free solvable factor for these \(W\).
When \(K\) is torsion-free the restricted direct sum is torsion-free and so is the wreath product by the infinite cyclic quotient.
The direct product then has the same property by the proof following (6).
In that case (11) gives recovery conditional on the seed, without deciding membership in the original \(D_W\).

## Assessment history

### Decision decorated-lamps-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-12T19:27 |
| status | open |
| reason | The finite-interval nonmembership argument, the solvable direct factor and the recovery formulas await independent inspection at their stated scopes. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both projections for independently decorated bits, selection of arbitrary length pairs in an enlarged group, the trace interval over varying direct factors and recovery in one fixed direct product. |
| argument | [Argument](#argument) | Candidate proof using the last-coordinate support, finite boundary estimate and coupled Gram determinants, followed by the group law, weighted motion, commutator and projection recovery. |
| dependency | [C177 v1](Yin_C_A0177_v1.md#decision-spectral-atoms) | The actual inverse for the mean-zero projection, interior eigenvalues and eigenvectors in finite binary cells. |
| dependency | [C173](Yin_C_A0173_v1.md#decision-two-run-kernel) | Signed current, positive integral input and the boundary minor expansion, with the new coupled finite intervals proved here. |
| dependency | [C164](Yin_C_A0164_v1.md#independent-projections-at-the-lamps) | The regular binary representation from the product trace and height decomposition. |
| dependency | [C131 v2](Yin_C_A0131_v2.md#linear-pencils-for-scalar-rational-operations) | Block realization using only actual inverse gates for the bounded local coefficient algebra. |
| dependency | [JZ19](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions) | Support and relative inverse identities for regularity, and the closure containing the regular seed. |
| support | [C176](Yin_C_A0176_v1.md#decision-decorated-periods) | The earlier endpoint collision explains why identical decoration labels on repeated cells cannot be imposed on all inverse gates. |
| support | [C132](Yin_C_A0132_v1.md#decision-maximal-fiber) | The comparison with constant-fiber descent for a free abelian direct factor. |

### Decision reviewed-decorated-lamps

| Field | Value |
| --- | --- |
| date | 2026-12-12T19:40 |
| status | proved |
| reason | The independent review verifies that the coupled finite interval determinants separate the two lengths even with additional local data. The solvable direct factor recovers the stated projections for a rational seed. The strict examples have torsion. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both projections for independently decorated bits, selection of arbitrary length pairs in an enlarged group, the trace interval over varying direct factors and recovery in one fixed direct product. |
| argument | [Argument](#argument) | Candidate proof using the last-coordinate support, finite boundary estimate and coupled Gram determinants, followed by the group law, weighted motion, commutator and projection recovery. |
| dependency | [C177 v1](Yin_C_A0177_v1.md#decision-spectral-atoms) | The actual inverse for the mean-zero projection, interior eigenvalues and eigenvectors in finite binary cells. |
| dependency | [C173](Yin_C_A0173_v1.md#decision-two-run-kernel) | Signed current, positive integral input and the boundary minor expansion, with the new coupled finite intervals proved here. |
| dependency | [C164](Yin_C_A0164_v1.md#independent-projections-at-the-lamps) | The regular binary representation from the product trace and height decomposition. |
| dependency | [C131 v2](Yin_C_A0131_v2.md#linear-pencils-for-scalar-rational-operations) | Block realization using only actual inverse gates for the bounded local coefficient algebra. |
| dependency | [JZ19](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions) | Support and relative inverse identities for regularity, and the closure containing the regular seed. |
| support | [C176](Yin_C_A0176_v1.md#decision-decorated-periods) | The earlier endpoint collision explains why identical decoration labels on repeated cells cannot be imposed on all inverse gates. |
| support | [C132](Yin_C_A0132_v1.md#decision-maximal-fiber) | The comparison with constant-fiber descent for a free abelian direct factor. |
| dependency | [Abelian representation](../audits/literature/AP18/readme.md#yin-edition) | Proposition 3.1.3, Theorem 3.1.4 and Corollary 3.2.2 at the standard probability-space realization, printed pp. 51–54. |
| support | [Kakeya's criterion](../literature/pdf/Kak14.pdf#page=2) | The positive decreasing geometric case of the displayed tail inequality on p. 251. Sufficiency is proved after (10). |
| review | [Whole independent finding](../audits/reviews/Yin_R_A0176_v2.md#decorated-lamps) | All three assertions, the stated algebras and groups, both signed and edge projections, probability spaces and complete argument. |

## Current assessment

[Selected decision](#decision-reviewed-decorated-lamps)
