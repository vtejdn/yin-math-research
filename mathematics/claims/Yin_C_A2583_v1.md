---
author: Yin
---

# All successive residuals and their translates in the free divisibility test

A delegated researcher for Yin on 30 December 2026 UTC tested the dispersed outputs left by [C2575](Yin_C_A2575_v1.md#consequences-for-the-actual-small-vectors) for [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
I included the spacing of the division indices in the support estimate, using the leading words separately in each right coset.

## Statement

Keep all \(m\) successive divisions even though only the last quotient was prescribed.
Modulo polynomial images of the same operator, they require \(mD\) independent output columns over each of a family of subgroups.
The estimate allows arbitrary separation of the outputs.
It already applies to the original overgroup of [C2006](Yin_C_A2006_v1.md#statement).
In the independent coordinates of [C2575 (1)](Yin_C_A2575_v1.md#the-full-section) all right translates also satisfy a simultaneous support inequality (6).
For indices separated by a gap of at least \(l\), including the gap from zero, the fraction \(1/2\) there can be replaced by \(1-2^{1-l}\) if larger.
In particular at the final division alone the loss in this fraction is exponentially small in \(m\).
A separate calculation on the actual two copies of the arithmetic circuit bounds the total number of group elements used by all these quotients at any one output coset by a constant.
These are exclusion tests for candidate arrangements.
The lower and upper estimates have room between them at the original parameters.

## Argument

### The columns at each division

Use left convolution, regular traces summed on matrix diagonals, \(R=\mathbb C G\), \(k,D\ge1\) and an injective \(Y\in M_k(R)\).
For the scalar case use exactly [the finite columns of C2006](Yin_C_A2006_v1.md#the-finite-input-columns), inside \(H=\Gamma\le G\).
One can take any larger \(H\) inside \(G\) when the required cosets below remain distinct.
Write
\[
  \Lambda=\langle\zeta_1,\zeta_2\rangle\le H,\qquad
  h=2-\zeta_1-\zeta_2,\qquad
   X=\sum_i e_{r_i}w_i V_{i,\bullet},\qquad YX=E h^m
   \quad(E\in M_{k,D}(R),\ m\ge1).
\]
Here \(V\) is a finite matrix over \(\mathbb C H\), \(w_i\in G\), \(e_r\) is the standard column in position \(r\) and for each fixed \(r_i\) the cosets \(w_iH\) are distinct.
The group \(\Lambda\) is free on the two displayed letters and \(h\) has bounded inverse by [C1222 (7)](Yin_C_A1222_v1.md#an-invertible-output-with-a-small-pivot-cost).
For each \(j\) there is a separate row \(i_j\) of \(V\) equal to \((a-1)e_j^{\mathsf T}\), where \(a\in H\) has infinite order.
Until the final argument on the supports of the actual circuit, this retained row and polynomiality of \(V\) suffice in place of the circuit construction.

For \(1\le b\le m\) put \(T_{jb}=YX_j h^{-b}\) or change this column by any element of \(YR^k\).
The initial value is \(E_j h^{m-b}\).
For the particular expansion \(X_j=\sum_q v_{jq}h^q\) obtained from [C2006 (7)](Yin_C_A2006_v1.md#the-finite-input-columns), including the representatives and ordinary coordinates in \(v_{jq}\), the useful choices are
\[
 T_{jb}=Y\sum_{q<b}v_{jq}h^{q-b},\qquad
 T_{j0}=0,\qquad T_{j,b+1}h=T_{jb}+Yv_{jb}\quad(0\le b<m).       \tag{1}
\]
Indeed the omitted terms change the answer by \(Y\) of a polynomial.
For \(b=m\) this also removes all the unused later stages from the prescribed output.

### Independence on left cosets

For \(J\le G\) write \(\mathcal F_J\) for the vectors in \(\ell^2(G)\) supported on a finite union of left \(J\)-cosets.
The number of cosets is allowed to depend on the vector.
Fix finite sets \(C_{jb}\), possibly empty, and use one of the following settings.

* In the original problem take \(J\le H\) and \(C_{jb}\subset H\).
* In [the realization of C2575 (1)](Yin_C_A2575_v1.md#the-full-section) take \(H\) at the identity of the base \(K=H^P\) and \(G=K\rtimes P\).
  Use the representatives \(w_x\) at distinct sites \(x\) in each ordinary input coordinate.
  Allow arbitrary \(C_{jb}\subset G\) and take \(J=\prod_{z\in P}J_z\le K\) for subgroups \(J_z\le H_z\).

Within each one \(C_{jb}\) require the double cosets \(\Lambda cJ\) to be distinct and require
\[
                     [\Lambda:\Lambda\cap cJc^{-1}]=\infty
                     \quad(c\in C_{jb}).                           \tag{2}
\]
There are no restrictions between the sets for different \(j,b\).
Then
\[
 \sum_{j,b}\sum_{c\in C_{jb}} T_{jb}c f_{jbc}\ \in\ Y\mathcal F_J^k,
 \qquad f_{jbc}\in\ell^2(J)
 \quad\Longrightarrow\quad f_{jbc}=0\ \text{for all }j,b,c .        \tag{3}
\]

Here is the point about infinite index.
Under (2), \(h^{-1}cf\in\mathcal F_J\) for \(f\in\ell^2(J)\) forces \(f=0\).
Right translate by \(c^{-1}\), put \(J'=cJc^{-1}\), \(A=\Lambda\cap J'\), and decompose the vector on \(J'\) into its parts on \(At\).
Left multiplication by \(h^{-1}\) preserves the spaces on \(\Lambda t\).
Within each, the left \(J'\)-cosets cut out precisely the sets \(uAt\), \(u\in\Lambda\), when nonempty.
Thus it suffices to show that \(h^{-1}f_0\) for \(0\ne f_0\in\ell^2(A)\) cannot be supported on a finite set \(W\) of left \(A\)-cosets in \(\Lambda\).
Enlarge \(W\) to contain \(A\).

Let \(P_0=(\zeta_1+\zeta_2)/2\) and let \(P_W\) be its compression to these cosets, with representatives chosen in \(\Lambda\) and the identity at \(A\).
Its blocks are sums of half-weighted left translations by elements of \(A\).
A positive word exits \(W\) from each site, since a finite forward orbit would be invariant under both generators and their inverses, contrary to (2).
For some \(n\), the maximum column sum of coefficient norms of \(P_W^n\) in \(\ell^1(A)\) is at most \(1-2^{-n}\).
The series for \((I-P_W)^{-1}\) therefore converges in that matrix norm and gives the bounded inverse.
The equation \(h u=f_0\) with \(u\) supported on \(W\) would give \(u|_W=(I-P_W)^{-1}e_A f_0/2\) and zero at each exterior output of \(P_0u\).

Take an exterior site \(z\) reached on the first exit of a positive word from \(A\).
The block
\[
                (P_0)_{z,W}(I-P_W)^{-1}e_A
\]
is nonzero, since the path contributes a positive coefficient and all summands have nonnegative coefficients.
It belongs to the division ring generated by \(\mathbb C A\) in the affiliated algebra, by [the free group inputs of C655](Yin_C_A0655_v1.md#the-free-group-inputs) applied to the subgroup \(A\) acting on the free tree.
Indeed the finite square matrix is invertible over this division ring, since a nonzero kernel column there would contradict its actual bounded inverse after multiplication in the affiliated algebra.
A nonzero block in this division ring acts injectively on \(\ell^2(A)\), as its kernel projection must vanish after multiplication by the affiliated inverse.
This contradicts the zero exterior equation.
For \(A=\{e\}\) the argument is just the strictly positive scalar first exit.
This use of the killed walk differs from [C2006 (4)](Yin_C_A2006_v1.md#closed-paths-in-the-actual-translation-graph) in allowing arbitrary square summable coefficients on the starting coset.

Now cancel \(Y\) in (3), absorbing the permitted polynomial corrections into \(\mathcal F_J^k\).
The remaining vector is
\[
                   \sum_{j,b,c} X_j h^{-b} c f_{jbc}.
\]
In the first setting the different input cosets in a fixed ordinary coordinate are disjoint, and the term on the retained row for \(j\), with its representative removed, gives
\[
                  (a-1)\sum_{b,c} h^{-b}c f_{jbc}\in\mathcal F_J .    \tag{4}
\]
In the second setting the same conclusion holds separately for each projection \(p\in P\) of \(c\), summing only over those \(c\) with that projection.
To see this, at a fixed \(p\) the sets \(w_x H_e cJ\) for different input sites project to different \(xp\).
Across distinct projections \(p,p'\) of the multipliers, two such sets meet in at most one left \(J\)-coset.
Indeed \(w_x H_e cJ=w_x c H_{p^{-1}}J\).
If the two sets meet, remove a common point on the left.
The intersection of the subgroups \(H_{p^{-1}}J\) and \(H_{(p')^{-1}}J\) is \(J\) by the product hypothesis.
Only finitely many such intersections occur, so they cannot affect membership in \(\mathcal F_J\).
Restricting to the retained row now proves (4) at that \(p\).

If \((a-1)u\in\mathcal F_J\) and \(u\in\ell^2(G)\), then \(u\in\mathcal F_J\).
On each infinite orbit of left multiplication by \(a\) on \(G/J\) the coset norms of \(u\) are constant on both tails and thus zero there.
Every orbit missing the finitely many exceptional cosets contributes zero since its restriction is invariant under the infinite order translation \(a\).
Only finitely many exceptional orbits remain, and the support on each of them meets only finitely many cosets.
Apply this observation to (4), multiply on the left by \(h^{m-1}\), and discard the terms with \(b<m\) that already lie in \(\mathcal F_J\).
At \(b=m\) use the disjoint double cosets and the first exit result on each.
This kills the top coefficients and descent gives (3).

### Counting the outputs

Let \(q\) bounded \(k\)-columns over the group von Neumann algebra of \(G\) be collected in \(Z\).
Suppose each \(T_{jb}c\) equals \(Z d_{jbc}\) modulo \(YR^k\), for \(d_{jbc}\) columns over the group von Neumann algebra of \(J\).
Then
\[
                        q\ \ge\ \sum_{j,b}|C_{jb}| .                 \tag{5}
\]
Indeed the matrix of the \(d_{jbc}\) must act injectively on the corresponding copies of \(\ell^2(J)\), by (3).
The regular trace of its initial support equals that of its range support by polar decomposition, with the latter at most \(q\).
For \(C_{jb}=\{e\}\) this requires \(mD\) columns for any \(J\le H\) meeting \(\Lambda\) in infinite index, even with no independent coordinates.
For example \(J\) may be the product of one full arithmetic factor with the commuting triangle group, by the free product in [C1222 (7)](Yin_C_A1222_v1.md#an-invertible-output-with-a-small-pivot-cost).
In the product setting take \(C_{jb}=U\subset P\) for any finite \(U\).
One can use the full groups \(H_z\) at all \(z\notin U^{-1}\) and any subgroups as in (2) at the remaining sites.
The required count is then \(mD|U|\).

For a version measuring the surplus of output locations let \(B\subset G/J\) be a finite set covering the supports of the \(T_{jb}c\) after any individual additions of \(Y\) times polynomial columns.
Write \(S\) for the group support of \(Y\) and \(B^-=\{xJ:SxJ\subseteq\bigcup B\}\).
Appending all ordinary columns of \(Yx\), for one representative \(x\) of each member of \(B^-\), keeps the map on copies of \(\ell^2(J)\) injective.
First apply (3) and then use injectivity of \(Y\) on the disjoint input cosets.
Counting in \(B\) gives \(k(|B|-|B^-|)\ge\sum_{j,b}|C_{jb}|\).
There is no bound on the lengths of any representatives.

### An inequality for unrestricted translates

In the product setting the [right module injection of C2006](Yin_C_A2006_v1.md#the-right-module) extends to the full group ring,
\[
       (R/h^mR)^D\longrightarrow R^k/YR^k,\qquad
                   [f]\longmapsto[Ef].
\]
The defining equation gives well-definedness.
To prove injectivity, take \(Ef\in YR^k\), so \(\sum_j X_j h^{-m} f_j\in R^k\).
Split each \(f_j\) on right cosets \(H_e c\).
Use the same intersection argument as for (4) with \(J\) trivial, grouping first by projection to \(P\).
For a given projection, the distinct \(H_e c\) remain disjoint after multiplication by the coefficients at a retained row.
Thus \((a-1)h^{-m}f_j\) has finite support and so does \(h^{-m}f_j\), by the orbit argument.
This proves injectivity.
For rational data the same reasoning works over \(\mathbb Q\), since a Fourier coefficient of \(h^{-m}\) on a positive word of length \(n\) equals \(2^{-m-n}\binom{n+m-1}{m-1}\), with zero elsewhere, as in [C2537](Yin_C_A2537_v1.md#coefficients-on-the-free-group).

Now let \(C_{jb}\) be any finite subsets of \(G\), dropping both double coset conditions.
Take any finite \(B\subset G\) containing the supports of the \(T_{jb}c\), after arbitrary individual additions of polynomial images under \(Y\).
Use \(B^-=\{x:Sx\subseteq B\}\).
Then
\[
              k(|B|-|B^-|)\ \ge\ \frac12\sum_{j,b}|C_{jb}|.          \tag{6}
\]
In particular the union of the supports of the \(mD\) columns in (1), even after separate right translations and changes modulo \(YR^k\), expands every finite nonempty subset of \(G\) on the left by a factor at least \(mD/(2k)\).
Here one counts actual group elements before projection to \(P\).

Here are the dimension details.
For a finite \(C\subseteq G\), denote its scalar span by \(\mathbb C[C]\).
One has
\[
                    \dim(\mathbb C[C]\cap hR)\le |C|/2.             \tag{7}
\]
Take the preimage \(U\) of this intersection under left multiplication by \(h\) on \(R\).
It has the same finite dimension \(l\) by injectivity.
Let \(A\) be the union of the supports of a basis of \(U\).
The graph on centers \(x\in A\) joined to the sites \(x,\zeta_1 x,\zeta_2 x\) is a forest by contracting the edges to \(x\) in the full graph on each right coset of \(\Lambda\).
Thus its site count is \(2|A|+u\) for \(u\) components.
Every site outside \(C\) has degree at least two, since a leaf would force the sole input coordinate to vanish identically on \(U\).
The rows of multiplication by \(h\) at all those exterior sites are independent.
A nonempty support of a dependence, with all incident edges, would have a leaf on the center side, ruling out that dependence at its unique incident row.
Hence there are at most \(|A|-l\) exterior sites.
This gives \(|C|\ge |A|+l+u\ge 2l\).

More generally for every integer \(u\ge1\) put \(a(C)\) equal to the number of right cosets \(\Lambda g\) meeting \(C\).
Then
\[
  \dim(\mathbb C[C]\cap h^uR)\le
           \min\big((|C|-a(C))/2,\ 2^{1-u}|C|\big).                    \tag{7a}
\]
Indeed \(h^uR\subset hR\), and the previous proof gives the improvement of one in \(2l\le |C|\) separately in every occupied right coset, also when the intersection there is zero.
For the other estimate again take each coset separately, removing its representative on the right.
Take a basis of the preimage in \(\mathbb C\Lambda\) with distinct leading words for an order comparing reduced length first, by ordinary elimination on the finite union of its supports.
For each leading word \(x\) there are at least \(2^{u-1}\) positive words \(v\) of length \(u\) for which \(vx\) is reduced as written.
In the product by \(h^u\) their coefficients at \(vx\) are the coefficient at \(x\) times \((-1)^u\).
Indeed only full length prefixes and words of maximal length can reach that length, without cancellation, and the decomposition at position \(u\) is unique.
Different leading lengths give disjoint output lengths and at the same length different \(x\)'s give disjoint last segments.
Thus the union of the output supports contains at least \(2^{u-1}\) elements per basis vector, proving (7a).
This is a subspace version of the longest word estimate in [C2006](Yin_C_A2006_v1.md#recovering-the-logarithm-from-the-exponent).

For each fixed \(j\) consider the relations
\[
              \sum_{b=1}^m h^{m-b} f_{jb}\in h^mR,\qquad
                              f_{jb}\in\mathbb C[C_{jb}].
\]
For any \(j\) with nonempty sets, let \(b\) be the largest occupied division index and \(b'\) the preceding occupied index, using zero if there is none.
Cancel \(h^{m-b}\) on the left.
Then \(f_{jb}\) must lie in \(h^{b-b'}R\).
On the kernel of projection to this term we have the same problem on the shorter list.
Induction using (7a) bounds the dimension of all the relations at this \(j\) by the sum, over its occupied \(b\), of
\[
           \min\big((|C_{jb}|-a(C_{jb}))/2,\
                               2^{1-(b-b')} |C_{jb}|\big),
\]
with \(b'\) always taken immediately below \(b\) in that list.
In particular the sum is at most \(\sum_b |C_{jb}|/2\).
They are precisely the relations modulo \(YR^k\) between the chosen translates, by the full injection and \([T_{jb}]=[E_j h^{m-b}]\).
Sum over \(j\) and include the independent images of all \(k|B^-|\) input coordinates as before to obtain (6) and its stated spacing improvement.
If \(|C_{jb}|<2^{b-b'-1}\) at every occupied index then there is no loss at all.
In the original overgroup the same inequality holds for arbitrary \(C_{jb}\subset H\).
Indeed the corresponding module injection over \(\mathbb C H\) follows directly from disjoint input cosets and (4) with trivial \(J\), using \((a-1)h^{-m} f_j\) on the retained row for \(f_j\in\mathbb C H\).
No assumption on \(Y\) beyond polynomiality and regular injectivity is needed for either inequality.

### When the same test works without independent coordinates

In the original overgroup assume \(a\) commutes with \(\Lambda\), as in [C2006](Yin_C_A2006_v1.md#statement).
Make a directed graph on the \(D\) columns, allowing loops.
For \(j\) put \(L_j=w_{i_j}\Lambda w_{i_j}^{-1}\).
Draw \(j\to l\) if there is another input \(i\ne i_j\) in the same ordinary coordinate and a \(u\in\operatorname{supp} V_{i,l}\) such that
\[
        [L_j:L_j\cap w_i u\Lambda u^{-1} w_i^{-1}]<\infty .
\]
On every set of columns inducing an acyclic graph the full module injection and (6) hold for arbitrary multipliers in the original overgroup, with just those columns.
Thus a violation of the growth test forces a directed cycle of these overlaps without assuming a graph automorphism or imposing any output diameter.
In the product setting no such arrow is possible, since the two groups lie at distinct coordinates.

To see this take a relation \(\sum_j E_j f_j\in YR^k\) with \(f_j\in R\) on the chosen set.
Subtract the terms for which \(h^{-m} f_j\in R\), which already have polynomial preimages under \(Y\).
If any indices remain, choose a sink \(j\) among them.
As above, \(\sum_l X_l h^{-m} f_l\) has finite support.
Yet \(h^{-m}(a-1)f_j=(a-1)h^{-m} f_j\) has infinite support by the orbit argument.

In one right coset \(\Lambda t\) this last vector has infinite support.
Remove \(t\), and write its part as \(h^{-m}p\) for \(p\in\mathbb C\Lambda\).
Choose a nonzero coefficient at \(x\) of length greater than every length in \(\operatorname{supp}p\).
For every positive word \(v\), the terms of \(p\) at \(g\) for which \(v xg^{-1}\) is positive are exactly those for which \(xg^{-1}\) is positive.
Indeed \(x\) begins positively by the nonzero coefficient and retains that first letter after right multiplication by any such \(g^{-1}\).
The [binomial coefficients of the inverse](Yin_C_A2537_v1.md#coefficients-on-the-free-group) give the value at \(vx\) as \(2^{-|v|}\) times a polynomial in \(|v|\) with nonzero constant term.
Consequently all \(w_{i_j}vxt\) for sufficiently long positive \(v\) must be covered by the finitely many sets \(w_i u\Lambda d\) from other inputs, with \(d\) a term of some remaining \(f_l\).

For each such set the possible \(v\)'s lie in a right coset of an infinite index subgroup of \(\Lambda\).
Indeed comparing with one possible \(v_0\) puts \(w_{i_j}vv_0^{-1}w_{i_j}^{-1}\) in the intersection in the arrow test, and \(j\) has no outgoing arrow.
No finite list of these cosets covers all sufficiently long positive words.
For a right coset \(Bv_0\), use the two unitary permutations of \(B\backslash\Lambda\) by right multiplication by the generators, acting on point masses, with average \(P_1\).
The adjoint average has no nonzero fixed vector, since equality of norms forces invariance under both permutations on this infinite transitive set.
Thus \(I-P_1\) has dense range, and the Cesàro means of powers of \(P_1\) tend strongly to zero by telescoping on that range and contraction elsewhere.
The entry from \(B\) to \(Bv_0\) is the corresponding average probability of hitting this coset.
Summing over the finite list contradicts the required cover.
This proves the injection, hence (6) by the same dimension calculation.

### The actual quotients use boundedly many group elements per output coset

For (1) with the actual trial columns, group the output of each \(Yv_{jq}\) by ordinary coordinate and left \(H\)-coset.
In any one such position all these vectors together have support in a bounded number of left cosets of the two groups \(G_1,G_2\) of the free product \(G_1*G_2\) in [C1222 (7)](Yin_C_A1222_v1.md#an-invertible-output-with-a-small-pivot-cost).
Here \(G_i\) is the corresponding copy of \(G_P\), and \(\zeta_i\in G_i\).
The bound is uniform in the circuit parameters for bounded \(k,|S|\).

Indeed remove the right factor \(h^q\) from a stage.
The original variables at that stage are scalar in this expansion, and the pivot variables in each of the two independent copies only use their own group.
All circuit gates within one copy preserve this assertion.
The final two terms, premultiplied separately by the inverse diagonal labels, are added and the connecting variable occurs in the next stage.
This uses a bounded number of cosets in each row across all columns and stages, also for the copy trees.
Tensoring with the triangle differences uses at most two left translates since these commute with each group.
The [balanced words](Yin_C_A0781_v1.md#a-sparse-pencil-with-the-same-kernel-dimension) copy, translate, or add boundedly many such terms since the absolute row sums of the triangle and Gram system are bounded by [C1222 (10)](Yin_C_A1222_v1.md#identity-augmentation-and-bounded-multiplicity-of-labels).
The [splittings, paths and degree corrections](Yin_C_A1483_v1.md#sparse-signed-equations-and-positive-paths) combine only boundedly many previous rows through boundedly many rounds.
As in [the final row count of C2006](Yin_C_A2006_v1.md#the-finite-input-columns), a last link of growing order takes only one previous column value.
Left translation of a coset preserves its type.
Finally each group term of \(Y\) and each ordinary input coordinate brings at most one of the distinct input cosets to the position being examined.
The number of different \(q\) occurring here is also uniformly bounded.

At that position remove the common coset representative and write \(t_b\) for the row of all \(T_{jb}\), \(v_b\) for the row of all \(Yv_{jb}\).
Both are over \(H\), since right multiplication by \(h^{-1}\) preserves the coset.
In the forest with vertices \(gG_1,gG_2\) and an edge \(g\) joining them, mark the \(a_0\) vertices accounting for the supports of all the \(v_b\).
It is a forest by the reduced word rule in the embedded free product, one tree per left coset of that product.
The rotation at \(gG_i\) sends edge \(g\) to \(g\zeta_i\).
Each rotation has infinite orbits.
Then
\[
                \left|\bigcup_{b=1}^m\operatorname{supp}t_b\right|
                                \le 5a_0 .                           \tag{8}
\]

Call an edge active if it occurs in this union.
In each component with an active edge take the finite subtree spanned by the marked vertices and the endpoints of the active edges.
At any unmarked vertex of this subtree, rotating an incident active edge must stay in the subtree.
Otherwise the rotated edge has two unmarked ends, lies outside the subtree and has no active predecessor at its exterior end.
In the equation \(t_b h=t_{b-1}+v_{b-1}\) at that edge only the original active edge could contribute, a contradiction at a time when its coefficient is nonzero.
It follows that each leaf of the subtree is marked, since an unmarked leaf would have to be an endpoint of an active edge.

If both ends of an active edge are unmarked vertices of degree two in this subtree, each rotation takes it to the other incident edge.
Neither inverse rotation can then stay in the subtree, by infinite order.
Its coefficient would satisfy \(2t_b(g)=t_{b-1}(g)\) at every time, impossible since \(t_0=0\).
Every active edge therefore meets a marked vertex or a vertex of degree at least three.
There are at most \(a_0\) branching vertices and the sum of their degrees minus two per vertex is at most \(a_0\), by the leaf count in each tree.
The sum of degrees over all marked or branching vertices is at most \(5a_0\), giving (8).

Only boundedly many \(b\) can be active at this position.
Indeed a gap of \(l\) consecutive zero rows \(v_{b-l},\ldots,v_{b-1}\) gives \(t_{b-l}=t_b h^l\).
For nonzero \(t_b\) and \(l\ge1\) the longest reduced word argument of [C2006](Yin_C_A2006_v1.md#recovering-the-logarithm-from-the-exponent) gives at least \(2^{l-1}\) distinct group elements in that product, incompatible with (8) for large \(l\).
There are boundedly many occupied stages for \(v_b\).
Thus the total number of pairs of a group element and a division index used by any column at this position is bounded as well.

### What this leaves to test

The estimates use the same \(h^m\) in all columns, beyond the repeated path test of [C2518](Yin_C_A2518_v1.md#the-collision-forced-by-simultaneous-divisibility).
They rule out a common list of fewer than \(mD\) bounded columns with the subgroup coefficients in (5), even when the words have unbounded lengths and different divisions use different polynomial corrections.
In the independent case, (6) also excludes a family with insufficient growth of its actual dispersed supports after arbitrary right shifts.
For the original overgroup, a failure on any subfamily forces a cycle of finite-index intersections on that subfamily.
The upper count in (8) applies to the explicit choices (1).
Its sum is \(O(N)\) for \(N\) original inputs, which does not contradict a lower bound of order \(mD\).
For the parameters \(0<\theta<3/4\) and \(m=\lfloor\theta r\rfloor\) in C2006 the \(mD\) original stage coordinates in [C2537](Yin_C_A2537_v1.md#setup) already fit among these \(N\) inputs.
The present argument leaves the other dispersed configurations and both torsion-free assertions unresolved.

The preparatory comparison included the local records on free group division closures, the actual circuits and the same-day public search in [C2516](Yin_C_A2516_v1.md#scope-of-the-comparison).
A further 30 December 2026 search for restriction of free group torsion modules, finite support on Schreier graphs, Green operators and free product trees returned general group ring and subgroup material at search-result level.
No external result from that search enters this argument.

## Current assessment

[Selected decision](#decision-reviewed-successive-translates)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T17:36 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Successive divisions, independence with subgroup coefficients, expansion for translated supports, the acyclic case and actual circuit supports. |
| argument | [Argument](#argument) | First exits, retained rows, forest estimates, successive module layers, directed overlaps and the two arithmetic factors. |
| dependency | [C2006](Yin_C_A2006_v1.md#decision-reviewed-free-divisibility) | Trial columns, actual group positions, retained coordinates, stage expansion and support counts. |
| dependency | [C2575](Yin_C_A2575_v1.md#decision-reviewed-independent-outputs) | Independent coordinate realization and its representatives. |
| dependency | [C1222](Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | Free product, invertible h, its two arithmetic copies, the triangle and Gram operations. |
| dependency | [C655](Yin_C_A0655_v1.md#decision-reviewed-simple-restrictions) | Division ring on a subgroup acting freely on the tree. |
| dependency | [C2537](Yin_C_A2537_v1.md#decision-reviewed-projected-rows) | Inverse coefficients and setup of the stage rows. |
| dependency | [C781](Yin_C_A0781_v1.md#decision-reviewed-fixed-sparse) | Balanced word construction. |
| dependency | [C1483](Yin_C_A1483_v1.md#decision-reviewed-cubic-covers) | Splitting rounds, paths and degree corrections. |
| support | [C2518](Yin_C_A2518_v1.md#decision-reviewed-common-transport) | Prior repeated path comparison. |

### Decision reviewed-successive-translates

| Field | Value |
| --- | --- |
| date | 2026-12-30T17:49 |
| status | proved |
| reason | R2562 verifies the successive divisions, the independence and expansion estimates, the required positions of the subgroups and the uniform counts for the actual circuit. The lower count is still consistent with its total number of entries. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Successive divisions, independence with subgroup coefficients, expansion for translated supports, the acyclic case and actual circuit supports. |
| argument | [Argument](#argument) | First exits, retained rows, forest estimates, successive module layers, directed overlaps and the two arithmetic factors. |
| dependency | [C2006](Yin_C_A2006_v1.md#decision-reviewed-free-divisibility) | Trial columns, actual group positions, retained coordinates, stage expansion and support counts. |
| dependency | [C2575](Yin_C_A2575_v1.md#decision-reviewed-independent-outputs) | Independent coordinate realization and its representatives. |
| dependency | [C1222](Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | Free product, invertible h, its two arithmetic copies, the triangle and Gram operations. |
| dependency | [C655](Yin_C_A0655_v1.md#decision-reviewed-simple-restrictions) | Division ring on a subgroup acting freely on the tree. |
| dependency | [C2537](Yin_C_A2537_v1.md#decision-reviewed-projected-rows) | Inverse coefficients and setup of the stage rows. |
| dependency | [C781](Yin_C_A0781_v1.md#decision-reviewed-fixed-sparse) | Balanced word construction. |
| dependency | [C1483](Yin_C_A1483_v1.md#decision-reviewed-cubic-covers) | Splitting rounds, paths and degree corrections. |
| support | [C2518](Yin_C_A2518_v1.md#decision-reviewed-common-transport) | Prior repeated path comparison. |
| review | [R2562](../audits/reviews/Yin_R_A2562_v1.md#finding) | Independent check of the full statement and argument, including the use of subgroup division closure and the cycle condition. |
