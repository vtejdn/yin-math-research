---
author: Yin
---

# Successive signed squares over a nilpotent quotient

A delegated researcher obtained this argument for Yin on 27 December 2026 UTC for the torsion-free part of [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions).
It extends the rank test of [C2083](Yin_C_A2083_v1.md#statement) to successive central quotients, including a finite extension in which the image has no infinite virtually cyclic quotient.
A label in the center can escape while every real homomorphism on the nilpotent image kills it.
We first obtain an inverse with only finitely many cosets in a coarser quotient.
The dimension lost in a new central direction can then be averaged over the coarser quotient.
The proof gives a rank obstruction on the final kernel itself.
A [second result](#unitriangular-images-without-a-rank-assumption) restricts the images of the odd labels from the descending groups of C2075 in every integral unitriangular group.
Its scale depends on the superdiagonal and it needs no rank assumption.
One sequence of labels works simultaneously for every such image of every finite-index subgroup.

## Statement

Assume an infinite string as in [C2074 (1)](Yin_C_A2074_v1.md#a-fixed-negative-factor-at-every-step).
Write
\[
 A_j=I-T_j,\qquad A'_j=I+T_j,\qquad
 C_j=A'_j A_j=A_j A'_j=A_{j+1}^*D_j A_{j+1}.
\]
Use the regular trace summed on matrix diagonals.
We may take \(G=\langle\bigcup_j\operatorname{supp}T_j\rangle\) by [C2083](Yin_C_A2083_v1.md#statement), including its argument for \(D_j\).
Use the descending groups \(H_j\) of [C2075 (4)](Yin_C_A2075_v1.md#the-iteration) and put
\[
 X_j=E_{H_j}T_j,\qquad F_j=\operatorname{supp}(X_j+X_j^*).
\]
Here \(E_{H_j}\) retains just the terms in \(H_j\).
We need the nonempty sets \(F_j\subset H_j\setminus H_{j+1}\) and the inequalities [C2083 (6)](Yin_C_A2083_v1.md#propagation-and-the-constant-splittings)
\[
 \|(I-X_j)v\|\le\sqrt M\|A_jv\|,\qquad
 a\|A_{j+1}v\|^2\le L\|A_jv\|\|v\|                                  \tag{1}
\]
with fixed \(M,L,a>0\).
By [C2074](Yin_C_A2074_v1.md#consequence-of-unbounded-length) and the sign symmetry, each \(A_j,A'_j\) is injective with dense range and neither is bounded below.

Take a finite-index subgroup \(J\le G\) and a chain of subgroups normal in \(J\)
\[
 J=N_0\ge N_1\ge\cdots\ge N_s=K,\qquad
 \eta_i:N_{i-1}\longrightarrow N_{i-1}/N_i\simeq\mathbb Z^{r_i}.
\]
Each displayed quotient is central in \(J/N_i\), with \(1\le r_i<\infty\).
Choose representatives \(s_p\) of the left cosets \(p\in G/J\), taking \(s_J=e\).
Write \(\mathcal A_j\) for the matrix over \(\mathbb QJ\) obtained from \(A_j\) on the coordinates \(s_pJ\).
Thus \(x\in G\) sends coordinate \(p\) to \(xp\) by the label \(s_{xp}^{-1}x s_p\).
Suppose the following two conditions hold.

1. For every finite \(E\subset J/K\) there are arbitrarily large \(l\) such that
   \[
        s_{xp}^{-1}x s_p K\notin E\qquad (x\in F_l,\ p\in G/J).          \tag{2}
   \]
2. For each \(i\) and each finite \(Z\subset\mathbb Z^{r_i}\setminus\{0\}\) there are arbitrarily large \(j\) with the following property.
   We can put \(\mathcal A_j\) in block upper triangular form with square diagonal blocks by adjoining an identity block of any needed size and multiplying on the left and right by matrices invertible over \(\mathbb QJ\).
   Each diagonal block has its labels in a subgroup \(W\le J\) satisfying
   \[
                    \eta_i(W\cap N_{i-1})\cap Z=\varnothing.            \tag{3}
   \]
   We allow a single block and also allow leaving the original matrix unchanged.
   The choices may depend on \(i,Z,j\) and the subgroup may depend on the block.

Then for every \(\varepsilon>0\) a finite matrix over \(\mathbb Q K\) has regular rank in
\[
                    (b,b+\varepsilon)
                    \quad\text{for some integer }b\ge0.               \tag{4}
\]
Thus integer ranks for rational matrices on \(K\) already exclude the string under (2)–(3).
In particular the integer ranks in [A0001](../tasks/Yin_T_A0001_v1.md#original-question) on the given group suffice.

For instance take \(J=G\).
If \(U_j=\langle\operatorname{supp}T_j\rangle\) descend and the images of the \(U_j\) in **each** \(G/N_i\) have trivial intersection, (3) follows with \(W=U_j\).
For (2) it then suffices that \(F_l\) miss \(K\) infinitely often.
One cannot replace intersections of images by images of intersections in this argument.
Alternatively, the groups \(U_j\) need not descend if the same intersection condition holds for the \(H_j\), \(F_l\) miss \(K\) infinitely often, and for each \(i\) arbitrarily late \(j\) permit the block changes with every \(W\) mapping into the image of \(H_j\) in \(G/N_i\).
The latter containment is an extra hypothesis.
The form comparison in C2075 by itself does not give these algebraic changes.

Here is a test of (3) directly on labels, allowing the full supports to generate a much larger group.
Draw an edge \(a\rightarrow b\) labelled \(g\) for each nonzero coefficient at \(g\) of entry \((b,a)\) of \(\mathcal A_j\).
Permute the coordinates to put the strongly connected components on the diagonal in block upper triangular form.
Such an order exists since the graph of components has no directed cycle, so one can successively place components with no outgoing edges first.
In each component choose a base vertex and let \(W\) be generated by products on directed loops at that base, multiplying the labels in order of left action.
Choose products \(p_a\) on paths to each vertex from the base and \(q_b\) on paths back to the base.
For any internal edge,
\[
              p_b^{-1} g p_a=(q_b p_b)^{-1}(q_b g p_a)\in W .
\]
Thus diagonal conjugation by these group elements gives the required support condition if each such loop group satisfies (3).
For \(J=G\) the containment in the preceding paragraph can therefore be tested just on the images of these loops.

Separately we prove [the simultaneous bound (12)–(13)](#unitriangular-images-without-a-rank-assumption) for integral unitriangular images with no assumptions (2)–(3) or rank lattice.
One choice of \(g_l\in F_l\) works on all the induced coset coordinates, for all homomorphisms from finite-index subgroups to these groups.
In superdiagonal \(r\) the resulting entries are \(o(2^{rl})\), with no uniformity across homomorphisms.
The [Heisenberg examples](#a-nonabelian-example-of-the-hypotheses-on-the-images) distinguish the tests on quotient data.

## Argument

### A lattice of ranks

Suppose (4) fails.
The regular ranks of finite matrices over \(\mathbb Q K\) belong to \(d^{-1}\mathbb Z\) for some positive integer \(d\).
Indeed the residues of the ranks modulo one are closed under addition by block sums.
For an irrational residue, pigeonholing the first \(n+1\) multiples into \(n\) equal intervals gives a positive multiple of distance at most \(1/n\) from an integer.
If the signed difference is \(-\delta<0\), multiply again by \(\lfloor 1/\delta\rfloor\) to get a positive residue less than \(\delta\).
For rational residues, any finite list generates the subgroup with denominator their least common multiple, using positive multiples as well for negatives.
The gap above zero therefore bounds all such least common multiples.

Write \(\mathcal E_B=L^0(\mathcal N(B))\) for the affiliated algebra of any subgroup \(B\), with sums and products taken by affiliated closure.
On finite right columns over this algebra the image and kernel of a matrix are projection modules, by multiplying by the relative inverse, which inverts on the support and is zero on the orthogonal complement of the range closure.
Their dimensions are the traces of the projections.
Images of projection modules are obtained by precomposing with the projection.
Dimensions add by polar decomposition, and an inclusion of two such modules of the same dimension is equality by faithfulness.
For matrices of regular expressions over a rational group ring, allowing arithmetic, adjoints, blocks and relative inverses, the same rank lattice as for the group ring holds by [C1191 (7)](Yin_C_A1191_v1.md#testing-scalar-expressions).
Only the finite graph argument there is needed.

The lattice passes from a normal subgroup \(V\) to a group \(N\) with \(N/V\simeq\mathbb Z\).
For a rational group matrix \(B\) on \(N\), let \(u_n\) be the \(V\)-rank of the restriction to \(n\) consecutive input cosets.
It is the rank of a finite rational matrix over \(V\).
The rank of the restriction to any such interval is independent of its position, by right translation and conjugation on \(V\).
If \(B\) moves the integer coordinate by at most \(R\), then
\[
                  n\,\operatorname{rk}_N B\le u_n
                       \le(n+2R)\operatorname{rk}_N B .              \tag{5}
\]
For the upper bound the range lies in the indicated output interval and in the full range closure.
The compression of the full range projection to each coset has \(V\)-trace \(\operatorname{rk}_N B\), by testing at its representative.
Apply the same compression argument to the kernel projection on the input interval for the lower bound.
The ranks on two overlapping intervals of length \(n\) shifted by one give \(2u_n\ge u_{n+1}+u_{n-1}\) by the dimension of their sum and intersection, with \(u_0=0\).
The increments thus decrease in the nonnegative lattice and eventually stabilize.
By (5) their limit is \(\operatorname{rk}_N B\).
Splitting the free abelian layers into cyclic extensions proves the lattice assertion for \(J\), hence for all its subgroups by restriction to right cosets.

### Finite sums over cosets

For \(V\) normal in \(J\) put
\[
        R_V=\bigoplus_{gV\in J/V}g\mathcal E_V\subset\mathcal E_J.
\]
Only finite sums occur.
They form a ring by normality and are direct since one can multiply all coefficients on the right by a common increasing sequence of projections in \(\mathcal N(V)\) tending to the identity that makes them bounded.
Use intersections of the spectral cuts on the absolute values, whose complementary traces tend to zero.
The resulting summands have orthogonal Fourier supports.
The same reasoning applies to columns.
For a finite-index normal subgroup \(V\le N\) one has \(\mathcal E_N=\sum_{gV\in N/V}g\mathcal E_V\).
Indeed an affiliated operator on \(N\) is a quotient of two bounded ones by its bounded transform, using an injective denominator on the left.
The matrix of the denominator on these finitely many cosets is still injective, so solve for the identity column of the quotient over \(\mathcal E_V\).
Folding this column back by the representatives gives the original quotient by uniqueness.

Fix a layer and write \(N=N_{i-1}\), \(P=J/N\).
Take any nonzero integer linear form \(h\) on \(\mathbb Z^{r_i}\) and put
\[
          f=h\eta_i,\qquad V=\ker f,\qquad
          \widetilde R=R_N,\qquad R=R_V,\qquad
          S=\bigoplus_{gV\in N/V}g\mathcal E_V .
\]
Centrality makes \(f\) invariant under conjugation by \(J\), so \(V\) is normal in \(J\).
Identify \(N/V\) with \(\mathbb Z\) by dividing \(f\) by the positive generator of its image.
Choose representatives \(t_p\) of \(P\) with \(t_e=e\).
We call \(p\) the horizontal coordinate and this integer in \(N/V\) the vertical coordinate.
In particular
\[
             R=\bigoplus_{p\in P}t_p S,\qquad
             \widetilde R=\bigoplus_{p\in P}t_p\mathcal E_N .
\]

Let \(B\) be a rational group matrix of size \(u\) over \(J\) invertible over \(\widetilde R\).
For finite \(F\subset P\), let \(d_B(F)\) denote the dimension over \(\mathcal E_V\) of the image of
\[
                 \left(\bigoplus_{p\in F}t_p S\right)^u
                                   \longrightarrow R^u/BR^u .       \tag{6}
\]
First take a finite set of vertical coordinates as well.
To compute the kernel of (6) on these coordinates allow exhaustively larger finite input supports for \(Bx\).
For each finite input set the possible output columns in the prescribed coordinates form the image of the kernel of the rows outside them.
These are finite rational systems over \(V\), so the increasing modules stabilize by the rank lattice.
The corresponding quotient is represented by the complementary projection.
The dimension in (6) is the increasing limit over the finite vertical sets.
We next give a finite bound, so this second sequence of images stabilizes as well.
Indeed each inclusion preserves the dimension of its source, and all these dimensions belong to \(d^{-1}\mathbb Z\).
The dimension rules for the finite projection modules apply to their maps since maps of such right modules are matrices on precomposing with the source projection.

For \(F=\{e\}\) take a finite horizontal set \(D\) containing the support of \(B^{-1}\) in \(\widetilde R\) and the identity.
On those input coordinates \(B\) becomes a finite matrix \(Q\) over \(\mathbb Q N\), with \(a_0=u|D|\) columns, using all relevant output coordinates including the identity.
It is injective and deleting the identity output gives a matrix of rank \(a_0-u\) over \(N\).
Indeed all identity outputs over \(\mathcal E_N\) are attained by the given inverse.
If \(R_0\) bounds the vertical displacements of the entries of \(Q\), restrict input to \([-n+R_0,n-R_0]\) for \(n\ge R_0\).
The matrix after deletion then has rank at most \((2n+1)(a_0-u)\) by (5).
Thus the full matrix supplies at least \(u(2n+1)-2a_0R_0\) dimensions of identity outputs supported in \([-n,n]\).
In particular
\[
          d_B(\{e\})\le 2a_0R_0\le c_B\|h\|,\qquad
          d_B(F)\le |F|d_B(\{e\}) .                                  \tag{7}
\]
The constant depends on this horizontal system and the layer, independently of \(h\), since the labels of \(Q\) are fixed and dividing by the positive generator only reduces their absolute heights.
Right multiplication by a representative \(t_p\) carries the identity test to the test at \(p\) and twists the scalar algebra by a trace-preserving automorphism.
This gives the second inequality and completes the justification of (6).

### Averaging over the preceding quotient

The group \(P\) has a right invariant total order.
Declare a nonidentity element positive if its image in its first nonzero layer is positive in the lexicographic order.
Positive elements are closed under products, and comparison by the sign of \(pq^{-1}\) gives the order.
There are finite nonempty sets \(I_n\subset P\) with \(|pI_n\mathbin{\triangle} I_n|/|I_n|\rightarrow0\) for each fixed \(p\).
For completeness, build these sets by induction over the central extensions.
Given a finite list of translations and a tolerance, first use a finite set in the quotient with smaller relative errors.
Choose representatives above that set and multiply them on the right by a common large box in the free abelian kernel.
On all overlaps of the translated quotient sets, only finitely many kernel translations have to be absorbed by the box.
Taking the box sufficiently large and exhausting the group gives the assertion.

For countably many matrices under consideration take one subsequence along which
\[
             w(B)=\lim_n\frac{d_B(I_n)}{|I_n|},
                 \qquad \omega(B)=w(B)+w(B^*)
\]
exist, using (7).
We will use
\[
                         w(BC)=w(B)+w(C)                              \tag{8}
\]
for rational matrices of the same size invertible over \(\widetilde R\).
Indeed the quotient by \(BC R^u\) maps onto the quotient by \(B R^u\) with kernel the copy of \(R^u/C R^u\) obtained by left multiplication by \(B\).
On (6) the map still surjects onto the corresponding image for \(B\).
The kernel there contains the copy of the image for \(C\) on
\[
            F^-=\{p\in F:(\operatorname{supp}_P B)p\subset F\}
\]
and is contained in its copy on \(F^+=(\operatorname{supp}_P B^{-1})F\cup F\).
In fact the first inclusion uses the support of \(B\), and for the second apply \(B^{-1}\) to an output on \(F\) known to belong to \(BR^u\).
The dimensions for \(C\) on these two sets differ from \(d_C(F)\) by at most the numbers of changed points times \(d_C(\{e\})\).
Taking the chosen limit proves (8).
This also proves additivity of \(\omega\).
Adjoining an identity has no effect, and multiplication by a matrix invertible over \(\mathbb QJ\) has no effect since that matrix and its adjoint have zero loss.

Use calligraphic letters also for the other matrices of the string in the coordinates \(s_p J\).
At any stage where all \(\mathcal A_j,\mathcal A'_j\) for \(j\ge j_0\) are invertible over \(\widetilde R\), so are the corresponding \(\mathcal D_j\) by the two factorizations of \(\mathcal C_j\).
This holds for the first layer with \(j_0=0\) by affiliated invertibility.
The dimensions (6) agree for \(\mathcal A_j,\mathcal A'_j\) and for their adjoints.
Indeed for each finite input and output selection in (6) the relevant ranks are obtained by restricting the original matrix between finite unions of left \(V\)-cosets in \(G\).
The sign on \(\langle\operatorname{supp} T_j\rangle\) acts diagonally on the group basis, defined on each right coset using a representative, and conjugates the two matrices.
It preserves every coordinate selection and the diagonal values of the range projections at the selected coset representatives, whose sum computes the \(V\)-rank.
Thus the dimension differences defining the losses agree without extending any sign.
Consequently
\[
      2\omega(\mathcal A_j)=2\omega(\mathcal A_{j+1})+\omega(\mathcal D_j),\qquad
             \omega(\mathcal A_j)\le C_{j_0}\|h\|\quad(j\ge j_0),           \tag{9}
\]
using (7) for \(\mathcal A_{j_0}\) and its adjoint.
The constant is independent of \(h\) and the averaging subsequence.

### Detecting one coefficient

We give the lower estimate needed to pass from (9) to a finite inverse.
Let \(B\) be as in (6).
Fix a column \(x=B^{-1}e_\nu\), a row in it and one horizontal coordinate \(p\), and denote the coefficient after removing the representative \(t_p\) by \(b\in\mathcal E_N\).
If \(b\notin S\), then
\[
           \{c\in\mathcal E_V:b c\in S\}
                \quad\text{has codimension at least }1/d .           \tag{10}
\]
The coefficients here can be unbounded.
To see the discreteness for a single coefficient we eliminate the other coordinates in the horizontal system \(Qx=y\) of (7), with \(y\) the identity output in column \(\nu\).
Write this system \(Q_1 b+Q_2 x'=y\).
There is a finite matrix \(Z\) with entries in \(S\) formed from vertical shifts and regular expressions over \(\mathbb Q V\) whose columns span \(\ker Q_2^*\) over \(\mathcal E_N\).

Indeed restrict the inputs of \(Q_2^*\) to the vertical interval of length \(n\), keeping all its outputs.
Take the projection onto its kernel over \(V\), formed using its relative inverse, and fold its columns back into \(\mathcal E_N\) by the vertical shifts to obtain \(Z_n\).
Then \(Q_2^* Z_n=0\).
The \(V\)-dimension supplied on that interval is at least \(n\dim_N\ker Q_2^*-O(1)\) by (5).
It is at most \(n\operatorname{rk}_N Z_n\) by compressing the full range projection to the interval.
For this last comparison the folded images on \(V\)-columns belong to the full range closure on \(N\), since they are obtained by applying \(Z_n\) to vectors over \(V\).
The entries of \(Z_n\) are bounded regular expressions over \(\mathbb QN\), so their matrix rank belongs to the same lattice.
Thus \(\operatorname{rk}_N Z_n=\dim_N\ker Q_2^*\) for large \(n\), and one such matrix serves as \(Z\).

Now \(bc=w\in S\) is equivalent to
\[
                      Z^*(y c-Q_1 w)=0,\qquad w\in S ,
\]
where the displayed equation forces \(w=bc\).
Indeed it gives \(yc-Q_1w\in\operatorname{im}Q_2\) on affiliated columns, and the original system is injective.
For \(w\) in each finite vertical interval this is a finite system of regular expressions over \(\mathbb Q V\), since moving coefficients past a shift just conjugates them by a normalizer of \(V\).
Its projected solution module in \(c\) has dimension in \(d^{-1}\mathbb Z\).
The increasing sequence stabilizes, and the union omits \(1\) if \(b\notin S\).
This proves (10).

### A lower bound from congruences in one block

Suppose \(B\) is block upper triangular with square diagonal blocks and \(B^{-1}\) is over \(\widetilde R\).
Each diagonal block is invertible over \(\mathcal E_J\).
Indeed the first block column is injective, so the first diagonal block is invertible by equality of the two full dimensions.
Elimination proves the assertion successively.
The inverse diagonal blocks occur in \(B^{-1}\).
If \(B^{-1}\) is not over \(R\), some diagonal block \(B_0\) has inverse not over \(R\), by triangular inversion.
Suppose \(B_0\) is supported on \(W_0\le J\) and that in the vertical integer coordinate
\[
           (W_0\cap N)V/V\ \subseteq\ m\mathbb Z,\qquad m\ge1 .
\]
Then
\[
                               w(B)\ge m/d .                          \tag{11}
\]

First, every scalar coefficient of \(B_0^{-1}\) at a single horizontal coordinate, after removing \(t_p\), belongs to one coset summand \(z^a\mathcal E_{N(m)}\).
Here \(z\in N\) has vertical coordinate one and \(N(m)\) is the inverse image of \(m\mathbb Z\) in \(N\).
To verify this, solve for a column of \(B_0^{-1}\) in its finite horizontal support.
Only horizontal coordinates in the image of \(W_0\) can occur, since left multiplication by \(B_0\) preserves the right cosets of this image and is injective.
On this image choose representatives in \(W_0\) for both the inputs and outputs.
The resulting finite system has coefficients in \(\mathbb Q(W_0\cap N)\).
Its unique solution over \(\mathcal E_N\) belongs to \(\mathcal E_{W_0\cap N}\) by applying the relative inverse, which agrees in the subgroup and the ambient group by the copies on right cosets.
Returning to the given representatives multiplies the coefficient on the left by an element of \(N\), proving the assertion.

Choose a scalar entry of \(B_0^{-1}\) not in \(R\), and the greatest horizontal coordinate \(p_0\) of that entry whose coefficient \(b\) is not in \(S\), using the right invariant order.
Use the column index \(\nu\) of this entry in the full matrix.
For every \(p\in F\) and \(0\le r<m\) use the output columns
\[
                    e_\nu z^r t_p c,\qquad c\in\mathcal E_V .
\]
Their images in (6) are tested by applying \(B^{-1}\) and taking the result modulo \(R^u\).
In the chosen row the last possibly nonzero class for the columns at \(p\) is at \(p_0p\).
Right multiplication preserves \(R\), and the coordinates larger than \(p_0\) initially have coefficients in \(S\).
At \(p_0p\) their coefficients are
\[
 t_{p_0p}^{-1}t_{p_0}t_p\,(t_p^{-1}b t_p)
                      (t_p^{-1} z^r t_p)c .
\]
The first factor lies in \(N\) and does not depend on \(r\).
The \(m\) contributions thus lie in distinct coset summands modulo \(N(m)\) since conjugation by \(t_p\) preserves the vertical coordinate.
The sum lies in \(S\) exactly when each term does, by the direct decomposition over \(N(m)\) and the corresponding splitting of \(S\).
For each term this costs at least \(1/d\) by (10), since commuting \(c\) past \(z^rt_p\) just twists it by a trace-preserving automorphism of \(\mathcal E_V\).
Add the columns in order of increasing \(p_0p\).
Earlier columns vanish modulo \(S\) at the new coordinate.
Thus the dimension increases by at least \(m/d\) for each \(p\).
This proves \(d_B(F)\ge |F|m/d\) and (11), including the case of one block and \(m=1\) without any support restriction.

### Passing to the next quotient

Assume \(\mathcal A_j,\mathcal A'_j\) have inverses over \(R_N\) for all \(j\ge j_0\).
Choose \(\rho>0\) with \(C_{j_0}\rho<1/d\).
There is a finite \(Z\subset\mathbb Z^{r_i}\setminus\{0\}\) such that **every** subgroup \(\Lambda\) missing \(Z\) admits \(r_i\) independent rational linear forms \(v\) of norm \(<\rho\) integral on \(\Lambda\).
Indeed the [small rational forms argument of C2083](Yin_C_A2083_v1.md#small-rational-linear-forms) only needs the subgroup to omit a finite list.
Take the nonzero frequencies of its finitely many trigonometric polynomials for neighborhoods of independent small vectors.
Annihilators of \(\Lambda\) with rational coordinates separating each listed frequency generate a finite subgroup on which the average of each polynomial equals its torus integral.
The exterior bound there places a point in each neighborhood.

Take one \(j\ge j_0\) as in (3) for this \(Z\), and use the permitted block form \(B\) of \(\mathcal A_j\).
Fix a diagonal block and apply the forms assertion to \(\Lambda=\eta_i(W\cap N)\).
Write each form as \(v=(a_1/m)h\) with \(h\) a primitive integer form and \(a_1,m\) positive coprime integers.
Then \(h(\Lambda)\subset m\mathbb Z\) and \(\|h\|/m\le\|v\|<\rho\).
For this \(h\), the inverse of the selected block must be over \(R_{\ker(h\eta_i)}\).
Otherwise that block gives (11), while (8)–(9) give
\[
                        w(B)\le C_{j_0}\|h\|<m/d .
\]
This holds separately for each form of each block, with no common choice of forms needed.

An element in \(R_N\) belonging to all \(R_{\ker(h\eta_i)}\) for \(r_i\) independent forms belongs to \(R_{N_i}\).
To check this, take a single horizontal coefficient \(b\in\mathcal E_N\).
For the chosen forms \(h_1,\ldots,h_{r_i}\) twist its group labels by the characters
\[
                n\longmapsto
     \exp\left(\mathrm i\sum_a \theta_a h_a(\eta_i(n))\right).
\]
These trace-preserving automorphisms extend to affiliated operators by bounded transforms.
In each variable separately the orbit of \(b\) is a trigonometric polynomial with finitely many integer frequencies, by its finite coset expression for that form.
The actions commute, so each list of frequencies is valid with the other variables arbitrary.
Finite Fourier interpolation in each variable gives a simultaneous finite sum.
Each coefficient is an eigenvector for this action by uniqueness of the finite expansion.
For such an affiliated eigenvector \(y\) its bounded transform \(y(I+y^*y)^{-1/2}\) has the same character.
Ordinary Fourier coefficients therefore place that transform on a single \(N_i\)-coset, since the forms are independent.
Removing the coset representative leaves a bounded operator over \(N_i\), and undoing the bounded transform gives the required affiliated coefficient there.
This proves the assertion.

Triangular inversion and undoing the changes now give \(\mathcal A_j^{-1}\) over \(R_{N_i}\).
For every coordinate form \(h\), (6) vanishes for \(\mathcal A_j\) and its adjoint since their inverses belong to \(R_{\ker(h\eta_i)}\).
By (9) the losses vanish for \(\mathcal A_l,\mathcal A'_l\) at all \(l\ge j\).
By (11) with one block and \(m=1\), their inverses are over \(R_{\ker(h\eta_i)}\).
The simultaneous argument for these coordinate forms puts both inverses over \(R_{N_i}\).
Induction over the finitely many layers gives a fixed \(j\) with \(\mathcal A_j^{-1}\) over \(R_K\).

### The last finite set

On the original group the columns of this inverse, in the coordinates \(s_p J\), use only finitely many sets \(s_p t K\), \(t\in J\).
Let \(\Omega\) be their union.
Choose \(l>j\) in (2) with \(E\) containing all differences \(t't^{-1}K\) of the finitely many \(t\)'s.
Then \(x\Omega\) misses \(\Omega\) for every \(x\in F_l\).
Thus the real part of \(\langle X_l v,v\rangle\) vanishes for every \(v\) supported on \(\Omega\).
By (1) this bounds \(A_l\) below by \(1/\sqrt M\) there, and finitely many backward applications bound \(A_j\) below there by a positive constant.

Consequently all the coefficients of \(\mathcal A_j^{-1}\) over \(K\) are bounded.
Indeed on these finitely many input \(K\)-cosets the original \(A_j\) is a rectangular matrix over \(\mathbb Q K\), keeping all its outputs and the identity coset of each \(J\)-coordinate.
Its lower bound makes its relative inverse bounded.
The finite columns of the affiliated inverse solve this system for the identity outputs, so they equal the corresponding columns of this bounded relative inverse by injectivity.
The finite expansion now makes the whole inverse bounded, contradicting C2074.
This proves (4).

### Unitriangular images without a rank assumption

There is a separate restriction at the scale \(2^l\) with **no** condition (3) and **no** hypothesis on the ranks.
Keep an arbitrary finite-index \(J\le G\) and its representatives \(s_p\).
Take any homomorphism \(\pi:J\rightarrow Q\) into the group of upper triangular integer matrices of a fixed size \(d_0\ge3\) with ones on the diagonal.
Give the entry \(x_{ab}\), \(a<b\), weight \(w_{ab}=b-a\).
Put
\[
             \nu(x)=\max_{a<b}|x_{ab}|^{1/w_{ab}},\qquad
             D_*=\sum_{a<b}w_{ab}.
\]
Then
\[
       2^{-l}\min_{\substack{g\in F_l\\p\in G/J}}
                  \nu\big(\pi(s_{gp}^{-1}g s_p)\big)
                                      \ \longrightarrow\ 0 .          \tag{12}
\]
In fact one can choose **one sequence** \(g_l\in F_l\) such that, for every fixed \(J,\pi\) and choice of representatives,
\[
               \max_{p\in G/J}\nu\big(\pi(s_{g_l p}^{-1}g_l s_p)\big)
                                      =o(2^l).                         \tag{13}
\]
The rate may depend on the chosen data.
For \(d_0=3\) the last coordinate of the Heisenberg group enters through a square root.
The ordinary heights on this group all kill the central generator.
To detect its displacement we use the ordinary height estimates to correct boundary data on each face of a box whose side lengths have different orders.

### Interval bounds

Use the induced matrices over \(J\) as before, now of size \(u=k[G:J]\).
For a matrix \(B=\mathcal A_j\) let \(\widehat B\) act on the \(J\)-space with auxiliary coordinate \(Q\), lifting each group label \(g\in J\) by the left action of \(\pi(g)\) on \(Q\).
Let \(B_h\) be the corresponding lift for any first superdiagonal coordinate \(h\) of \(\pi\).
The unitary \(\delta_g\otimes e_q\mapsto\delta_g\otimes e_{\pi(g)q}\) conjugates the amplification to the full lift, and likewise for the integer lifts.
Hence (1) holds for the lifted induced matrices and the trace of the small spectral projection at each auxiliary coordinate is
\[
       \delta_j(t)=[G:J]\,\mathrm t\mathbf1_{[0,e^{-t}]}(|A_j|)
                      \ \ge c_0/t
\]
for all sufficiently large \(t\), uniformly in \(j\), by [C2074](Yin_C_A2074_v1.md#consequence-of-unbounded-length).
Here induction multiplies the trace by the index by summing the diagonal values at \(s_p\), and the lift leaves the diagonal traces at the identity of \(J\) unchanged.

For a finite set \(S\) of auxiliary coordinates write \(E_S\) for the corresponding coordinate space and use dimensions for the right \(J\)-action.
For an operator \(B'\) on these coordinates put
\[
    d(S,B',I)=\dim E_S-\dim(E_S\cap\overline{B'E_I}).
\]
There is a constant \(C_0\) independent of \(j\) and the interval radius \(n\) that works for all these heights.
For every interval \(D\) of radius \(n\) we can take a concentric interval \(I\) of radius \(m\ge n\) with
\[
                         d(D,B_h,I)\le C_0 .                          \tag{14}
\]
The radius \(m\) may depend on \(j,h,n\) and is independent of the center.
Indeed [C2083 (7)–(8)](Yin_C_A2083_v1.md#the-dimension-lost-on-finite-intervals) bound the limit as \(m\) increases by the sum of the initial losses for \(\mathcal A_0,\mathcal A_0^*\).
Increase that bound by one.
The argument there applies to the induced matrices too.
They have the two product identities and injective factors, and the original diagonal sign on the \(G\)-basis conjugates the two induced lifts even though it need not come from a character on \(J\).
It fixes each auxiliary coordinate and preserves all diagonal values used to compute the \(J\)-dimensions, as in (9).

### Keeping the other coordinates

Write a point in \(Q\) as \((v,t)\) with \(v\in\mathbb Z\) the selected coordinate and \(t\in\mathbb Z^{b_*-1}\) the remaining coordinates, where \(b_*=d_0(d_0-1)/2\).
We allow a different identification of each fiber.
The action of \(g\in J\) takes \((v,t)\) to \((v+h(g),\sigma(g,v)t)\) for permutations \(\sigma(g,v)\).
For a finite box \(T\subset\mathbb Z^{b_*-1}\) take \(T^+\supset T\) containing \(\sigma(g,v)T\) for all labels of \(B\) and \(v\in I\).
We have
\[
       d(D\times T,\widehat B,I\times T)
            \le |T|d(D,B_h,I)+u(|I|+|D|)|T^+\setminus T| .           \tag{15}
\]

To prove it, the loss equals the dimension of the desired output space plus the rank after deleting those rows, minus the rank before deleting them, by projecting the closed image off that space.
The last rank is \(u|I||T|\) by injectivity.
For the deleted matrix, rows outside \(D\) in the \(v\)-coordinate have rank at most
\[
               |T^+|\operatorname{rk}_J
                         (\pi_{D^{\rm c}} B_h\pi_I),
\]
where the projections select integer coordinates.
Indeed on all \(t\)-coordinates the corresponding rectangular operator is a unitary conjugate of the amplification of \(\pi_{D^{\rm c}} B_h\pi_I\).
The conjugating permutation sends
\[
        \delta_g\otimes e_v\otimes e_t
             \ \longmapsto\
        \delta_g\otimes e_v\otimes e_{\sigma(g,v-h(g))t}.
\]
It commutes with the selections in \(v\), gives the action by composition of the permutations and fixes all vectors of this basis at \(g=e\).
Thus the full range projection has the indicated rank on each \(t\)-diagonal, summed over \(v\) and the matrix coordinates.
Compress to \(T^+\) as in (5).
The remaining rows in \(D\times(T^+\setminus T)\) cost at most \(u|D||T^+\setminus T|\).
The integer lift before deletion has rank \(u|I|\), proving (15).

### Correcting faces of different weights

For a positive integer \(R\) take
\[
                   \Omega_R=\{x\in Q:\nu(x)\le R\}.
\]
Fix \(j\) for now.
Write \(P_R\) for the projection onto \(E_{\Omega_R}\).
We cover the support of \(\widehat B P_R-P_R\widehat B\) in the output coordinate by finitely many sets \(S\), each with an input set \(I_S\) contained in \(\Omega_{2R}\setminus\Omega_{\lfloor R/2\rfloor}\), such that
\[
                       \sum_S d(S,\widehat B,I_S)
                              \le C_1 R^{D_*-1}+o_j(R^{D_*-1}),        \tag{16}
\]
where \(C_1\) is independent of \(j\).
The number of sets may grow with \(R\).

Choose an integer \(n\ge1\) so large that every crossing has output in
\[
    |x_{ab}|\le R^{w_{ab}}+nR^{w_{ab}-1}\quad(a<b),\qquad
    \big||x_{ab}|-R^{w_{ab}}\big|\le nR^{w_{ab}-1}
                                     \quad\text{for some }a<b .
\]
Indeed left multiplication by a fixed matrix \(q\) changes the entry at \(a,b\) by
\[
              \Delta x_{ab}=q_{ab}+\sum_{a<c<b}q_{ac}x_{cb} .
\]
This is \(O_j(R^{w_{ab}-1})\) when the input lies in \(\Omega_R\), for the finitely many labels of \(B\) and their inverses.
Using the inverse handles an output inside \(\Omega_R\).
Choose \(m\) from (14) for this \(n\), large enough for all the heights.
Always use \(S=D\times T\), \(I_S=I\times T\) in the coordinates of (15).

For a face of weight one use \(v=x_{a,a+1}\) with \(D\) centered at \(\pm R\) of radius \(n\).
Use the other coordinates through \(R^{w_{ab}}+nR^{w_{ab}-1}\) in absolute value, with their respective weights, for \(T\).
The necessary enlargements cost \(O_j(R^{w-1})\) in an entry of weight \(w\).
Thus \(|T|=(2^{b_*-1}+o_j(1))R^{D_*-1}\) and \(|T^+\setminus T|=O_j(R^{D_*-2})\).
The input sets lie in the stated annulus for all large \(R\).

For a face at \(x_{ab}\) of weight \(w=b-a\ge2\) take \(v=x_{a,a+1}\) and cover \([-R-n,R+n]\) in \(v\) by consecutive intervals \(D\) of radius \(n\), using at most \((2R+2n+1)/(2n+1)+1\) intervals.
For the interval centered at \(b_0\), replace the face coordinate by
\[
                   \zeta=x_{ab}-(v-b_0)x_{a+1,b}.
\]
This change removes the only term of weight \(w-1\) in the displacement.
Indeed
\[
       \Delta\zeta=q_{ab}+\sum_{a+1<c<b} q_{ac}x_{cb}
                  -(v-b_0+q_{a,a+1})\Delta x_{a+1,b}.
\]
Use \(T\) given by \(|\zeta\mp R^w|\le 3nR^{w-1}\), with all the other unselected coordinates in the same enlarged ranges as before.
This covers the required output region for \(R\ge n\) since \(|v-b_0|\le n\) on \(D\).
On \(I\times T\) we have \(|v-b_0|\le m\), so \(x_{ab}\) differs from its face height by \(O_j(R^{w-1})\) and all coordinates are bounded by constants times their respective powers of \(R\).
This gives the annulus condition.
The displayed formula gives \(\Delta\zeta=O_j(R^{w-2})\) uniformly over the centers.
The ordinary bounds for the other coordinates therefore yield
\[
          |T|=(6n\,2^{b_*-2}+o_j(1))R^{D_*-2},\qquad
                 |T^+\setminus T|=O_j(R^{D_*-3}).
\]
By (14)–(15), summing both kinds of faces gives (16).
In particular the factor \(n\) for the higher faces is absorbed by the number of intervals, and all constants involving the correction radius \(m\) occur only in the error term.

### Using the disjoint translates

If (12) fails, take \(R=\lfloor\alpha 2^l\rfloor\) on a subsequence with a fixed sufficiently small \(\alpha>0\) so all the elements in (12) move \(\Omega_{2R}\) off itself.
Indeed each entry of weight \(w\) in the difference \(q' q^{-1}\) of points in this box is \(O_{d_0}(R^w)\).
Expanding the inverse as a finite geometric sum in the strictly upper triangular part gives products of total weight \(w\).
The real part in (1) therefore gives the lower bound \(1/\sqrt M\) at level \(l\) on the box, now for the full lift of the induced matrices.
Returning to any fixed \(j<l\) in (1) gives a lower bound \(\exp(-t/2)\) for \(\widehat B\) there with \(t=2C 2^{l-j}\) and fixed \(C>0\), as in [C2083 (9)](Yin_C_A2083_v1.md#removing-the-ends-of-a-long-interval).

Let \(p=\mathbf1_{[0,e^{-t}]}(|\widehat B|)\).
For vectors in \(\operatorname{ran}p\) split the output of the commutator among the covering sets \(S\), assigning overlaps to one set.
In each \(E_S\) project off \(E_S\cap\overline{\widehat B E_{I_S}}\).
The combined residuals have rank at most (16).
On their common kernel within \(\operatorname{ran}p\), the commutator on a vector \(v\) is a limit of \(\widehat B w\) with \(w\) in the annulus.
Applying the box lower bound to \(P_Rv-w\) gives
\[
              \|P_{\lfloor R/2\rfloor}v\|
                 \le e^{t/2}\|P_R\widehat Bv\|\le e^{-t/2}\|v\|
\]
after taking the limit.
The complementary subspace in \(\operatorname{ran}p\) has dimension bounded by (16) by polar decomposition of the map to the residuals.
On the common kernel, compression of its projection to the inner box is at most \(e^{-t}\) times the box projection by the last norm estimate.
Taking traces of the compression of \(p\) to the inner box yields
\[
 |\Omega_{\lfloor R/2\rfloor}|\,\delta_j(t)
      \le C_1R^{D_*-1}+o_j(R^{D_*-1})+u|\Omega_{\lfloor R/2\rfloor}|e^{-t}.
\]
The inner box has size asymptotic to a positive constant times \(R^{D_*}\).
After dividing by \(R^{D_*-1}\) and letting \(l\) tend to infinity the lower bound on \(\delta_j(t)\) gives a positive constant times \(2^j\) on the left.
The bound \(C_1\) is independent of \(j\), a contradiction.
This proves (12).

### A common sequence of labels

For one test write \(\beta_g(p)=\pi(s_{gp}^{-1}g s_p)\), so
\[
                        \beta_{gh}(p)=\beta_g(hp)\beta_h(p).
\]
Given finitely many tests, take the common kernel \(J'\) of their permutation actions.
It is normal of finite index in \(G\).
For \(n\in J'\) the maps \(n\mapsto\beta_n(p)\) are homomorphisms, one for each test and each coordinate \(p\).
Use their direct sum in one larger unitriangular group.
Its function \(\nu\) is the maximum of the block functions, since placing the blocks consecutively does not change entry weights.
With representatives \(r_c\) for \(G/J'\), apply (12) to obtain \(g_l\in F_l\) and \(c_l\in G/J'\) with all displacements for
\[
                     n_l=r_{g_l c_l}^{-1}g_l r_{c_l}
\]
of order \(o(2^l)\).
Write \(g_l=r_{g_l c_l} n_l r_{c_l}^{-1}\).
The composition formula now expresses every \(\beta_{g_l}(p)\) as one of the tested values for \(n_l\) multiplied on the two sides by elements from finite sets.
The formula for multiplying triangular matrices shows that these operations preserve \(o(2^l)\) for \(\nu\).
Thus the same sequence works for this finite list.

All \(F_l\) lie in the finitely generated \(H_0\) of C2075.
After numbering the coordinates, there are only countably many restrictions to \(H_0\) of the permutation action together with the functions \(\beta\).
Indeed they are determined by the finite lists of values on the generators through the composition formula and its consequence for inverses, and all target sets are countable.
Enumerate these restrictions.
For each \(n\) choose an increasing threshold beyond which every \(l\) admits a label satisfying the first \(n\) tests with all ratios at most \(1/n\).
Use the largest applicable \(n\), taking an arbitrary label before the first threshold.
This proves (13).

### A nonabelian example of the hypotheses on the images

Let \(Q\) be the integral Heisenberg group with generators \(x,y,z\), with \(z=[x,y]\) central.
Extend it by a cyclic group of order four whose generator sends \(x\) to \(y\), \(y\) to \(x^{-1}\) and fixes \(z\).
The extension has no infinite virtually cyclic image.
Indeed in such an image an infinite cyclic subgroup of finite index contains a normal infinite cyclic subgroup of finite index, by intersecting the finitely many conjugates.
Some common positive powers of \(x,y\) map into the latter subgroup.
Conjugation by the square of the rotation acts trivially there, but inverts these powers, so both map to the identity.
Then a positive power of \(z\) does also by the commutator identity.
Collecting words in the three generators and the rotation gives a finite image.

Suppose a homomorphism from \(G\) onto this extension has, for all sufficiently late \(j\), support groups mapping into
\[
             \Gamma_j=\langle x^{2^j},y^{2^j},z^{2^j}\rangle
\]
and no label in \(F_j\) mapping to the identity.
Use \(J\) the preimage of \(Q\), \(K\) the kernel, and the two layers given by the quotient by the center of \(Q\), then the center.
Take the representatives in \(G\) mapping to powers of the rotation.
Since \(\Gamma_j\) is rotation invariant and has all three collected exponents divisible by \(2^j\), the induced labels lie over \(\Gamma_j\).
This gives (2) and (3) without block changes.

The images can even carry the successive signs while including a central label at every positive level.
For \(j\ge1\) the parity of the collected central exponent divided by \(2^j\) is a homomorphism on \(\Gamma_j\) since the cross term in multiplication is divisible by \(2^{2j}\).
It kills \(\Gamma_{j+1}\) and is odd on the generating list
\[
                z^{2^j},\quad x^{2^j}z^{2^j},\quad y^{2^j}z^{2^j}.
\]
Every ordinary real height on \(Q\) kills the first of these labels.
For this list the central coordinate only gives order \(2^{j/2}\) in (12), illustrating why the two tests have different scope.

There is an exclusion independent of (3) and ranks if instead all sufficiently late \(F_j\) map to nonidentity elements in
\[
             \langle x^{2^{j+1}},y^{2^{j+1}},z^{4^j}\rangle .
\]
Indeed use the ordinary three-dimensional upper unitriangular realization with \(x,y\) the two adjacent elementary shears.
The subgroup is invariant under the rotation.
A nonzero first superdiagonal entry has absolute value at least \(2^{j+1}\) and otherwise a nonidentity element has central exponent of absolute value at least \(4^j\).
As the representatives map to rotations, the displacement labels are conjugates by these rotations.
Every induced displacement in (12) is therefore at least \(2^j\), a contradiction.
Even here central parity after dividing by \(4^j\) gives a sign on the displayed group killing the next one, since the cross term is divisible by \(4^{j+1}\).
This example tests the image assumptions only.
It supplies neither Gram identities nor a construction of a string.

### Why the separate quotient tests matter

Even in \(Q\), a descending chain can have trivial intersection while the images in \(Q/\langle z\rangle\) have a common infinite cyclic subgroup.
For \(j\ge1\) put \(a_j=\sum_{n\ge1,\ n!<j}2^{n!}\) and take
\[
               \langle x^{2^j},y z^{a_j},z^{2^j}\rangle .
\]
The congruence \(a_{j+1}\equiv a_j\bmod 2^j\) gives descent.
A common element has zero \(x\)-exponent and takes the form \(y^b z^c\) with \(c\equiv b a_j\bmod 2^j\) for all \(j\), since the extra commutators are powers of \(z^{2^j}\).
At \(j=(n+1)!\) we have \(|b|a_j+|c|<2^j\) for all sufficiently large \(n\), forcing equality \(c=b a_j\) and hence \(b=c=0\).
Yet every image in the first quotient contains \(y\langle z\rangle\).
Thus the first application of (3) with the full groups in this example is unavailable.

The general case still needs a way to control the support of the matrices at suitable levels, or another argument when no such quotient is available.
The intersections of [C2076](Yin_C_A2076_v1.md#statement) alone do not provide (3) here.
No unconditional resolution of either torsion-free determinant question follows.

## Current assessment

[Selected decision](#decision-reviewed-central-layers)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T13:27 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Rational ranks (4) over the final kernel under the stated escape and level conditions (2)–(3), the loop test, the simultaneous unitriangular bounds (12)–(13) independent of any rank condition, and the examples. |
| argument | [Argument](#argument) | Lifting the rank lattice, stabilization over cosets, averaged additivity and the coefficient bound (6)–(11), finite inverse and contradiction, face estimates (14)–(16), diagonal selection and the examples. |
| dependency | [C2074](Yin_C_A2074_v1.md#decision-reviewed-repeated-gram) | Signed products, injectivity, the absence of a lower bound and the uniform singular mass estimate on infinite strings. |
| dependency | [C2075](Yin_C_A2075_v1.md#decision-reviewed-subgroup-descent) | Descending groups, compression constants, odd supports and finite generation at the first level. |
| dependency | [C2083](Yin_C_A2083_v1.md#decision-reviewed-interval-loss) | Passage to the subgroup generated by the supports, propagation estimates, small rational forms, interval comparison and additive loss at a fixed height. |
| dependency | [C1191](Yin_C_A1191_v1.md#decision-reviewed-valuation-at-rank-loss) | Equation (7) for ranks of matrix expressions using relative inverses, applied over rational group rings. |
| support | [C2076](Yin_C_A2076_v1.md#statement) | Earlier conjugate intersections compared with the support hypothesis in (3). |

### Decision reviewed-central-layers

| Field | Value |
| --- | --- |
| date | 2026-12-27T13:37 |
| status | proved |
| reason | I accept the rank obstruction over the final kernel under the stated support and escape hypotheses and the unconditional restrictions on unitriangular images of any infinite string. Neither supplies the string itself. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Rational ranks (4) over the final kernel under the stated escape and level conditions (2)–(3), the loop test, the simultaneous unitriangular bounds (12)–(13) independent of any rank condition, and the examples. |
| argument | [Argument](#argument) | Lifting the rank lattice, stabilization over cosets, averaged additivity and the coefficient bound (6)–(11), finite inverse and contradiction, face estimates (14)–(16), diagonal selection and the examples. |
| dependency | [C2074](Yin_C_A2074_v1.md#decision-reviewed-repeated-gram) | Signed products, injectivity, the absence of a lower bound and the uniform singular mass estimate on infinite strings. |
| dependency | [C2075](Yin_C_A2075_v1.md#decision-reviewed-subgroup-descent) | Descending groups, compression constants, odd supports and finite generation at the first level. |
| dependency | [C2083](Yin_C_A2083_v1.md#decision-reviewed-interval-loss) | Passage to the subgroup generated by the supports, propagation estimates, small rational forms, interval comparison and additive loss at a fixed height. |
| dependency | [C1191](Yin_C_A1191_v1.md#decision-reviewed-valuation-at-rank-loss) | Equation (7) for ranks of matrix expressions using relative inverses, applied over rational group rings. |
| support | [C2076](Yin_C_A2076_v1.md#statement) | Earlier conjugate intersections compared with the support hypothesis in (3). |
| review | [R2053](../audits/reviews/Yin_R_A2053_v1.md#finding) | Independent verification of the full statement and proof, including both quotient arguments and the four dependencies. |
