---
author: Yin
---

# Large binary matrix displacements detected by a fixed regular expression

In [C682](Yin_C_A0682_v1.md#statement) a fixed expression reading the address of a binary character can give arbitrarily large logarithmic loss.
We give a sufficient condition using a single coset in a group acting on a binary matrix space.
A group element does not have to be recovered exactly, and its coefficient can be an arbitrary affiliated operator on the stabilizer of zero.
A free projection removes this coefficient at a cost proportional to its rank.
The resulting test concerns the general group case of [A0006](../tasks/Yin_T_A0006_v2.md#contract).

The starting point was a strategic investigation for Yin on 16 December 2026 UTC of the comparison between coding over one field and matrix distances over another in [Li, Li and Liu, §§3.2 and 4.2](../literature/pdf/LLL26--arxiv-v4.pdf#page=8).
Here the operators are over the complex numbers and the distances come from matrices over the field of two elements.
No network coding assertion is used.

## Statement

Let \(J\) be a discrete group, let \(V,W\) be finite-dimensional vector spaces over \(\mathbb F_2\), and take linear actions \(A_g,B_g\) of \(J\) on \(V,W\), respectively.
Suppose
\[
       c:J\to\operatorname{Hom}_{\mathbb F_2}(V,W),\qquad
       c(gh)=c(g)+B_g c(h)A_g^{-1}.                                \tag{1}
\]
Thus \(J\) acts by affine transformations on the matrix space and \(J_0=\{g:c(g)=0\}\) is the stabilizer of zero.
Use \(M_J\) for the group von Neumann algebra and \(U_J\) for its affiliated algebra.
Write \(\operatorname{rk}\) for the trace of the range projection, with the regular trace summed on matrix diagonals, and \(r_2\) for binary matrix rank.

Fix a scalar rational regular expression \(P\) in a finite list of group letters.
It may use rational scalars, addition, multiplication, adjoints and relative inverses \(T^\dagger\), the inverses on the supports extended by zero.
For a list \(s=(s_i)\) in \(J\) and a fixed integer \(b\ge1\) suppose that
\[
 \begin{gathered}
       r_2(c(s_i))\le b\quad\text{for every }i,\qquad
       c(w)=T,\quad r_2(T)=k\ge1,\\
       D\in U_{J_0},\quad \delta=\operatorname{rk}D>0,\qquad
             \operatorname{rk}\big(P(s)-wD\big)\le 2^{-30}\delta .    \tag{2}
 \end{gathered}
\]
The coset \(wJ_0\) is precisely the level set \(c=T\).
No expression for \(D\) is part of the data.

### A determinant consequence

There is one square integral word matrix \(Z\), depending only on \(P,b\), such that for every instance of (2) it has an evaluation over
\[
              (J*C_a)\times F,\qquad
              a=\lceil1/\delta\rceil,\qquad F\text{ finite},         \tag{3}
\]
satisfying
\[
                \mathcal P(Z)\le C_{P,b}-2^{-20}\delta\sqrt{k}.      \tag{4}
\]
Here \(\mathcal P\) is the integral of the logarithm over positive singular values, omitting zero, with the summed trace.
The group \(F\) and the substituted letters may vary.
The finite group \(C_a\) is cyclic and \(C_1\) is trivial.

Thus if \(\delta\sqrt k\) is unbounded for fixed \(P,b\), there is a fixed integral word matrix with unbounded loss and there is a **single injective positive integral Gram matrix with logarithm \(-\infty\)** over a finitely generated group.
On the other hand, if every integral matrix on \(J*\mathbb Z\) has nonnegative logarithm, then \(\delta\sqrt k\) is bounded in (2) by a constant depending only on \(P,b\).
For \(\delta=1\) the same conclusion requires the sign only on \(J\).
These assertions allow \(J\) to vary.
No such unbounded sequence is assumed to exist.

### Restrictions using complex ranks

For any unitary representation \(\rho:J\to\mathcal U(N)\) in a finite von Neumann algebra with faithful normal tracial state and any \(X\) affiliated with \(N\) commuting with \(\rho(J_0)\), condition (2) implies
\[
 \delta\operatorname{rk}[X,\rho(w)]
       \le C_P\max_i\operatorname{rk}[X,\rho(s_i)]
                                    +2^{-29}\delta .               \tag{5}
\]
Here and below the constants are independent of the trace algebra and of \(J\).

In particular, let \(N_r\) count elements of the orbit \(c(J)\) at binary rank at most \(r\).
For some \(\alpha_P>0\) depending only on \(P\),
\[
                  N_{r+b}\ge (1+\alpha_P\delta) N_r
                                   \qquad(0\le r< k/2).             \tag{5a}
\]
Hence \(\log |c(J)|\ge \lceil k/(2b)\rceil\log(1+\alpha_P\delta)\).
One may use any other distance invariant under the affine action on this orbit if the displacements of zero by \(s_i,w\) in that distance are at most \(b\) and exactly \(k\), respectively.

There is a further restriction without the commutation assumption on the stabilizer.
Use
\[
          V=W=\mathbb F_2^d,\qquad
          \Gamma_d=\operatorname{End}(V)\rtimes\operatorname{GL}(V)
\]
with the action by conjugation, and a homomorphism \(J\to\Gamma_d\), \(g\mapsto(c(g),L_g)\).
This gives (1) with \(A_g=B_g=L_g\).
Suppose \(T=I_d\).
If each \(L_{s_i}\) is a permutation matrix times a matrix acting only on a block of at most \(q\) coordinates, and each \(c(s_i)\) has at most \(q\) nonzero diagonal entries, then
\[
                              \delta\le C'_P q/d.                   \tag{6}
\]
In the block condition the matrix is the identity on the complementary coordinates and preserves both coordinate subspaces.
In particular, permutation matrices, a single elementary shear and the translation by \(E_{11}\) do not suffice for an unbounded sequence in (4).

### A contrasting choice of generators

For \(d=3n\) there are lists of bounded length generating \(\Gamma_d\) whose translations have binary rank at most one and whose linear parts alone generate \(\operatorname{GL}(V)\).
There is a single constant \(C\) for these lists with
\[
          \operatorname{rk}[X,\rho(g)]\le
                   C\max_i\operatorname{rk}[X,\rho(s_i)]
                           \quad(g\in\Gamma_d)                     \tag{7}
\]
for every unitary representation of \(\Gamma_d\) in any finite tracial algebra and every affiliated \(X\).
Thus a bound of the form (5) for the element \((I_d,1)\), even for arbitrary \(X\) and with no error term, does not alone rule out a rank bounded below at these markings with a sufficiently large allowed constant.
This does not supply \(P\).
In particular \(\Gamma_d\) itself is finite and cannot give unbounded loss in (4).

## From a coset to a character projection

### The finite auxiliary group

Take the [binary Heisenberg group of C682](Yin_C_A0682_v1.md#statement) on \(V\).
Write it as \(K\), with central involution \(z\), commuting shifts \(X_v\) indexed additively by \(v\in V\) and commuting modulations \(Z_f\) indexed additively by \(f\in V^*\).
The relation is \(X_v Z_f X_v^{-1}=z^{f(v)}Z_f\).
Let
\[
     e=(1-z)/2,\qquad
     e_x=\frac{e}{|V|}\sum_{f\in V^*}(-1)^{f(x)}Z_f\qquad(x\in V).
\]
The \(e_x\) are orthogonal projections summing to \(e\), with \(Z_f e_x=(-1)^{f(x)}e_x\).
Also use the finite group \(L=C_2^W\rtimes W\) of commuting lamp involutions \(c_y'\) and translations \(u_v'\), with \(u_v' c_y'(u_v')^{-1}=c_{y+v}'\).
Here the translation index \(v\) belongs to \(W\).

Form the finite group
\[
                   F_0=(K\times L)\rtimes
                          (\operatorname{GL}(V)\times\operatorname{GL}(W)).
\]
The first linear group fixes \(z\), acts naturally on shifts and by the dual action on modulations, and the second acts on the indices of the lamps and translations.
These actions preserve the indicated relations.
Embed \(F_0\) by its left regular action into \(F=\operatorname{Sym}(F_0)\).

In (3) embed \(J\) by \(g\mapsto \widetilde g=(g,(A_g,B_g))\).
For \(M:V\to W\) put
\[
                           U_M=\sum_{x\in V} e_x u_{Mx}' .
\]
These unitaries of the \(e\)-corner obey \(U_M U_N=U_{M+N}\), \(U_0=e\) and
\(\widetilde g U_M\widetilde g^{-1}=U_{B_g M A_g^{-1}}\), since the first action sends \(e_x\) to \(e_{A_g x}\).
The two maps
\[
               \theta(g)=e\widetilde g,\qquad
               \varphi(g)=U_{c(g)}\widetilde g                     \tag{8}
\]
are unitary representations in this corner by (1).
They have the regular trace when the corner trace is normalized by two.
Indeed an element with \(g\ne1\) has no identity coefficient by the first factor of (3).
Consequently they extend to normal trace-preserving embeddings into the corner and to the corresponding affiliated algebras, by identifying the trace Hilbert spaces of the generated subalgebras with the regular one.
In the ambient trace each map multiplies ranks by \(1/2\).
We also use \(\widetilde{\phantom{x}}\) for the uncut embedding on group algebras and affiliated operators, preserving rank without this factor.

For the marked letters these maps use only a fixed number of operations.
Decompose \(c(s_i)=\sum_{j=1}^b v_j f_j\) with \(v_j\in W,\ f_j\in V^*\), using zero terms when necessary.
Then
\[
               U_{v_j f_j}=
                   e\left(\frac{1+Z_{f_j}}2+
                             \frac{1-Z_{f_j}}2 u_{v_j}'\right).    \tag{9}
\]
Multiplication gives \(U_{c(s_i)}\).
When interpreting the expression in the corner its identity is \(e\), and the relative inverse there is the same as the ambient relative inverse on that input.

### Removing the coefficient

Use \(P_*=wD\) and \(E=\widetilde{P_*}\widetilde{P_*}^{\,\dagger}\), a projection of trace \(\delta\) in the uncut copy.
The two maps in (8) agree on \(U_{J_0}\).
It follows that
\[
                   \varphi(P_*)=U_T\theta(P_*),\qquad
                   \varphi(P_*)\theta(P_*)^\dagger=U_T E.          \tag{10}
\]
Here \(E\) commutes with \(e\).
There is no requirement that \(E\) commute with \(U_T\) or the lamps.

For the generator \(r\) of \(C_a\) in the first factor of (3), let \(p\) be its averaging projection.
The expression
\[
                        p=1-(1-r)^\dagger(1-r)
\]
is fixed even though \(a\) varies.
It has trace \(\gamma=1/a\) between \(\delta/2\) and \(\delta\).
The algebra generated by this cyclic group is freely independent of the uncut copy of \(M_J\), by the normal form of \(J*C_a\) in the first coordinate.
Indeed alternating centered group sums have zero trace, and separate weak continuity gives the assertion for the two von Neumann algebras.
By the [free projection formula](../audits/literature/CK14/Yin_U001.md#ck14-u001),
\(\tau(p\wedge(1-E))=\max(0,\gamma-\delta)=0\).
This also holds directly when \(a=1\) and \(E=1\).
Thus the support of \(pEp\) is \(p\).
As \(p\) commutes with \(U_T\), (10) gives
\[
             p\varphi(P_*)\theta(P_*)^\dagger p\,(pEp)^\dagger
                                  =U_T p .                         \tag{11}
\]
This is an identity in the affiliated algebra even if \(pEp\) has nonclosed range.

### A fixed expression and its error

In (11) replace \(P_*\) throughout by \(P(s)\), including in the expression for \(E\), and call the result \(Y\).
For rank distances use [C417](Yin_C_A0417_v1.md#operations-and-limits).
Addition and multiplication cost at most the sum of the input errors, the adjoint preserves error, and the relative inverse costs a factor at most three.
With \(\eta=2^{-30}\delta\) the errors in \(E\) and the second term of (10) are each at most \(4\eta\).
Thus \(\operatorname{rk}(Y-U_Tp)\le16\eta\).
The expression for \(C_0=Y c'_0Y^*\) has error at most \(32\eta\) from
\[
                        C_*=\sum_x e_x c_{Tx}' p .
\]

Choose coordinates in \(V\) so that \(T\) maps the first \(k\) basis vectors to independent vectors and the remaining ones to zero.
On \(W\) choose a bit \(\epsilon(y)\) equal to one for \(y=Tx\) with Hamming weight of the first \(k\) coordinates of \(x\) strictly below \(k/2\), and zero otherwise.
This assignment is well defined.
On \(K\times C_2^W\) there is an involutive automorphism fixing \(K\) and sending \(c_y'\) to \(z^{\epsilon(y)}c_y'\).
It can be implemented by conjugation by a permutation \(v\in F\).
For any subgroup of \(F_0\) its action on \(F_0\) is a disjoint union of regular copies, and applying the automorphism in each such copy gives the required permutation.
Only the subgroup just specified is used, without requiring compatibility with translations in \(L\).

Let \(Q\) be the sum of the \(e_x\) for the selected addresses.
Then
\[
             \tfrac12(C_* C_*^*-v C_* v^{-1} C_*^*)=Qp,
\]
since \(z\) acts as \(-1\) on \(e\), and \(v\) commutes with \(p\).
The same formula with \(C_0\) in place of \(C_*\) has rank error at most \(128\eta\).
Take its left support \(P_0\) to obtain
\[
                    \operatorname{rk}(P_0-Qp)\le512\eta
                                         \le\gamma/65536 .          \tag{12}
\]
All expressions for \(P_0\) have one fixed syntax.
In particular the bit function enters through a single added group label.

### The logarithmic loss and the sign restriction

In (12), \(Q\) is precisely the majority projection of [C682](Yin_C_A0682_v1.md#statement) for the first \(k\) binary coordinates, since summing over the other characters removes their modulations.
Let \(K_k\le K\) be the Heisenberg subgroup on those coordinates with the same \(z\).
The subgroup \(K_k\times C_a\) is a direct product in (3), with \(p\) in its second factor.
Take \(u\in F\) implementing the interchange of shifts and modulations on \(K_k\), fixing \(z\), by the same regular-copy construction.
It commutes with \(C_a\).
The [proof of C682 (3)–(4)](Yin_C_A0682_v1.md#realization-on-two-choices-of-coordinates) uses only this conjugation on the indicated subgroup.
Thus with \(L_-\) the integral of \(\max(0,-\log t)\) over positive singular values,
\[
                     L_-(P_0 u P_0 u^{-1})
                        \ge 2^{-19}\gamma\sqrt{k}
                        \ge 2^{-20}\delta\sqrt{k}.
\]
The expression inside \(L_-\) uses a fixed number of group labels, since \(b\) is fixed.
Its group elements can be substituted in a single list of formal letters independent of the dimensions.
By the [integral graph of C516](Yin_C_A0516_v1.md#a-single-graph-for-both-tails) there is a single integral word matrix \(Z\) with at least this negative logarithmic integral.
The graph uses rational coefficients cleared once on the formal expression and one can pad a rectangular matrix by zeros.
Its positive logarithmic integral is bounded uniformly by its fixed size and coefficient sum, proving (4).
The [last step of C682](Yin_C_A0682_v1.md#reading-a-subset-from-the-diagonal-labels) applies [C448](Yin_C_A0448_v1.md#individual-finiteness-forces-uniform-bounds) and [C461](Yin_C_A0461_v1.md#any-jump-and-an-injective-matrix-of-determinant-zero) to such an unbounded sequence to give the individual injective Gram matrix.

The kernel of the retraction \(J*C_a\to C_a\) is the free product of \(a\) copies of \(J\).
Indeed move all cyclic letters to the right, giving the conjugates \(r^iJr^{-i}\) for \(0\le i<a\), and use reduced words for freeness.
These copies embed together in \(J*\mathbb Z\) by using the corresponding powers of an infinite cyclic letter.
A nonnegative logarithm for all integral matrices on \(J*\mathbb Z\) restricts to this subgroup by coset decomposition.
The subgroup has index \(a|F|\) in (3).
The sign passes to the whole group by expressing an integral matrix on the cosets as a larger integral matrix over the subgroup.
The same [finite-index trace calculation as in C784](Yin_C_A0784_v1.md#statement) multiplies all spectral masses by the index, including at zero, so applies to the omitted-zero integral.
For \(a=1\) the subgroup is just \(J\).
This proves the stated bounds from (4).

## Tests by rank of commutators

### A representation and the stabilizer

We use the following elementary uniformity.
For a list \(u_i\) of unitaries in a finite tracial algebra and any affiliated \(R\),
\[
        \operatorname{rk}[R,P(u)]
                  \le C_P\max_i\operatorname{rk}[R,u_i].            \tag{13}
\]
To check it control both an expression and its adjoint, starting with the letters and their inverses.
For sums and products use the derivation rule and subadditivity.
The three block terms in the [relative inverse calculation of C540](Yin_C_A0540_v1.md#crossing-an-event-boundary) apply to an arbitrary \(R\).
Explicitly, for \(Y=X^\dagger,\ L=XY,\ D_0=YX\),
\[
 \begin{aligned}
      D_0[R,Y]L&=-Y[R,X]Y,\\
      (1-D_0)[R,Y]&=(1-D_0)[R,X^*](X^*)^\dagger Y,\\
      [R,Y](1-L)&=Y(X^*)^\dagger[R,X^*](1-L).
 \end{aligned}
\]
The lower-right corner \((1-D_0)[R,Y](1-L)\) vanishes.
Thus relative inversion costs at most three times the common bound.
All identities are in the affiliated algebra, proving (13).

For (5) embed \(M_J\) into \(M_J\bar\otimes N\) by \(\iota(g)=g\otimes\rho(g)\), using the regular trace as in (8).
The element \(1\otimes X\) commutes with \(\iota(D)\).
For bounded commuting operators this follows by weak closure, and spectral cutoffs of \(X\) commute with every \(\rho(g)\) for \(g\in J_0\), since the unitaries commute also with the adjoint.
Rank approximation gives the affiliated assertion.
Thus
\[
                  [1\otimes X,\iota(wD)]
                      =(w\otimes[X,\rho(w)])\,\iota(D).
\]
Let \(Q_1\) be the right support of \([X,\rho(w)]\) and \(E_1\) the left support of \(D\).
The product on the right has rank \(\operatorname{rk}((1\otimes Q_1)\iota(E_1))\) by inserting or removing the invertible parts on supports.
This is at least \(\delta\tau_N(Q_1)\).
Indeed the squared \(L^2\) norm of a contraction is bounded above by its rank, and here it is
\[
           (\tau_J\otimes\tau_N)((1\otimes Q_1)\iota(E_1))
                           =\tau_N(Q_1)\tau_J(E_1).
\]
The trace identity holds first on group letters and then by normality.
Now (13) and the rank error in (2) give (5), since commutation with \(1\otimes X\) increases that error by at most a factor two.

### Growth at the orbit of zero

Use the affine action on its finite orbit \(O=c(J)\) and let \(H\) be its finite image in the symmetric group.
Take \(\rho\) to be the left action on \(\ell^2(H)\).
On \(O\) use the invariant distance \(d(M,M')=r_2(M-M')\), or the indicated replacement.
Each closed ball of radius \(r\) has size \(N_r\) by transitivity.
Independently mark points of \(O\) with probability \(1-2^{-1/N_r}\).
Let \(X\) be the diagonal projection on \(H\) that selects \(h\) when the ball of radius \(r\) at \(h^{-1}0\) contains a mark.
It commutes with the image of \(J_0\).

For \(g\in J\) the commutator rank with \(X\) is the fraction of \(h\) where selection changes on multiplication on the left by the image of \(g\).
The two centers \(h^{-1}0,h^{-1}g^{-1}0\) are at distance \(d(0,c(g))\).
For \(g=w\) the balls are disjoint and each selection has probability \(1/2\), giving expected commutator rank \(1/2\).
For a marked letter \(s_i\), the union lies in a ball of radius \(r+b\).
The symmetric difference has size at most \(2(N_{r+b}-N_r)\).
The expected commutator rank is thus at most
\[
               2(\log 2)\,(N_{r+b}/N_r-1)
\]
by the union bound.
Taking expectations in (5) and bounding the maximum by the sum gives (5a), taking \(C_P\ge1\) and including the number of letters in the constant.
Iteration from \(r=0\) gives the cardinality bound.

### Sparse linear transformations

Use the representation of \(J\) by the left action of its image on \(\ell^2(\Gamma_d)\), and the normalized matrix trace.
For \(g\in\operatorname{GL}(V)\) let \(i(g)\) be the index of its lexicographically smallest row, using the standard binary coordinates.
The rows are distinct.
The index is uniform for uniform \(g\) by permutations of rows.
On the regular basis indexed by \((M,g)\) use the diagonal sign
\[
                     R(M,g)=(-1)^{M_{i(g),i(g)}} .
\]
If \(L=L_{s_i}\) is a permutation times a block on at most \(q\) coordinates, the old minimizing index lies outside the block and the new one lies outside the permuted block except on a set of proportion at most \(2q/d\).
On this event of simultaneous avoidance the minimizing index simply follows the permutation.
The corresponding diagonal coefficient of \(LML^{-1}\) is unchanged.
Adding \(c(s_i)\) changes that coefficient on at most another \(q/d\) of the group, by uniformity of the new minimizing index.
Thus the rank of the commutator with the marked permutation is at most \(3q/d\).

This sign need not commute with the image of \(J_0\).
To handle arbitrary \(D\) in (2), use the same trace-preserving embedding \(\iota\) and reindex the second factor by
\[
                              (B,g)=(g^{-1}M g,g).
\]
The sign on the fiber \(B\) is a diagonal unitary \(R_B\) on the linear group coordinate, tensored with identity on the \(J\)-coordinate.
We have \(R_{B+B'}=R_B R_{B'}\) and \(R_{B+I_d}=-R_B\).
Each element in \(J_0\) acts on the \(g\)-coordinate by left translation without changing \(B\).
The element \(w\) acts by \(B\mapsto B+I_d\) and \(g\mapsto L_w g\).
Consequently \(\iota(wD)\) acts from each fiber to the fiber at \(B+I_d\) by the **same** operator \(D_1\), of rank \(\delta\) in the normalized fiber trace.
This follows on group sums and then on affiliated operators by the diagonal copy of the von Neumann algebra of \(J_0\).

The full commutator rank is therefore the average of
\[
                      f(B)=\operatorname{rk}(D_1+R_B D_1 R_B).
\]
For all \(B,B'\),
\[
    \delta=\operatorname{rk}(2D_1)\le f(B+B')+ f(B)+ f(B').
\]
Indeed \(D_1-R_{B+B'}D_1 R_{B+B'}\) is the difference of \(D_1+R_B D_1 R_B\) and the conjugate by \(R_B\) of \(D_1+R_{B'}D_1 R_{B'}\).
Averaging over independent uniform \(B,B'\) gives a lower bound \(\delta/3\) on the commutator rank.
Comparing with \(3 C_P q/d+2^{-29}\delta\) by (13) proves (6).


## Linear transformations with a uniform gap

Fix a finite Kazhdan pair for
\[
                    \operatorname{EL}_3(\mathbb Z\langle u,v\rangle)
\]
by [Ershov and Jaikin-Zapirain, Theorem 1.1](../literature/pdf/EJZ10--arxiv-v2.pdf#page=1).
This is the elementary group on the unital free associative ring on two letters.
Its Kazhdan set generates the group.
Otherwise the action on cosets of the generated subgroup would give a nonzero fixed vector for the set on the orthogonal complement of the invariant vectors, by projecting the point mass of the identity coset.

Send \(u,v\) to an \(n\)-cycle permutation matrix and \(E_{11}\) over \(\mathbb F_2\).
This maps the ring onto the full matrix ring, since left and right powers of the permutation give all matrix units from \(E_{11}\).
Consequently the elementary group maps onto \(\operatorname{GL}_{3n}(\mathbb F_2)\).
It gives all elementary transvections between distinct blocks directly, and within a block by taking a commutator through another block.
They generate by elimination, since a row interchange is a product of three row additions and the only nonzero scalar is one.
Lift the images of the fixed set to \((0,L)\) and adjoin the translation \(a_0=(E_{11},1)\).

Write \(d=3n\).
The conjugates of \(a_0\) by the linear group are exactly the translations \(v\ell\) for nonzero \(v\) and linear functionals \(\ell\) with \(\ell(v)=1\), by choosing a basis starting with \(v\) and continuing in \(\ker\ell\).
They include all diagonal matrix units and their differences include every off-diagonal unit.
Thus the lists generate \(\Gamma_d\).

Suppose their Kazhdan constants have infimum zero.
Choose unitary representations without invariants and unit vectors with displacement tending to zero for all listed elements.
Averaging the vectors over the linear subgroup gives vectors \(\xi\) at distance tending to zero from them by the fixed Kazhdan pair.
Then \(\xi\) has displacement tending to zero uniformly under all the indicated conjugates of \(a_0\).

The characters of the translation group are indexed by matrices \(B\), via \(M\mapsto(-1)^{\operatorname{tr}(BM)}\) using ordinary matrix trace over \(\mathbb F_2\).
For \(B\ne0\) and a uniform pair \(v,\ell\) as above,
\[
                      \Pr\{\ell(Bv)=1\}\ge1/4 .
\]
Indeed \(Bv\ne0\) with probability at least \(1/2\).
Then \(Bv=v\) gives value one, and otherwise the two vectors are independent and half the eligible functionals have value one.
The mean squared displacement of \(\xi\) under these translations is therefore at least the squared norm of its component off the translation invariants, by the orthogonal character decomposition.
Its projection to the translation invariants is still fixed by the linear group since the translation subgroup is normal.
This gives invariant vectors of norm tending to one, a contradiction.

We have a common positive Kazhdan constant.
The [maximum estimate of C797](Yin_C_A0797_v1.md#a-bound-from-a-spectral-gap) proves (7) without any bound on the norm of \(X\).
For clarity the determinant sign on any finite group follows by taking its regular matrices.
For an integral matrix, the product of the nonzero eigenvalues of its Gram matrix is a nonzero integer up to sign, by the last nonzero coefficient of its characteristic polynomial.
Dividing the logarithm of this product by twice the group order proves the sign.
When \(J\) is finite, the group in (3) has the sign as well.
On any finite ball of \(J*C_a\) for the two entire factors, each factor acts by a partial regular action on each of its right cosets meeting that ball.
Complete the ball to a finite set supporting a disjoint union of regular actions of each factor, preserving all products inside the ball.
Indeed one can take the size to be a common multiple large enough to complete every partial orbit for either factor, using the new points independently in the two constructions.
The resulting homomorphism to a finite permutation group preserves nonidentity on the ball, by following successive suffixes at the identity.
Taking larger balls and keeping \(F\) gives finite images on which all fixed moments of any integral Gram matrix eventually agree with the original ones.
They give weak convergence of spectral measures by uniform polynomial approximation on a common bounded interval.
For \(0<\epsilon<1\) the test function equal to \(\log t\) above \(\epsilon\) and \((t/\epsilon)\log\epsilon\) on \([0,\epsilon]\) is continuous and dominates the logarithm with value zero at zero.
Its integral on every finite image is nonnegative, hence so is its limiting integral.
As \(\epsilon\) decreases to zero these functions decrease to the required function, giving the asserted sign by monotone convergence after subtraction from a common upper bound.
The rank estimates by themselves make no such sign assertion.

## Current assessment

[Selected decision](#decision-reviewed-binary-coset)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-16T15:10 |
| status | open |
| reason | The passage from one coset to the determinant estimate, the orbit bounds and the two families of markings await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The hypotheses, (3)–(7), and the distinction between an obstruction and a construction. |
| argument | [Coset](#from-a-coset-to-a-character-projection) | Corner representations, support calculation, free projection, extracted bit and logarithmic estimate including the sign transfer. |
| argument | [Complex ranks](#tests-by-rank-of-commutators) | Arbitrary affiliated coefficient, invariant orbit distances, and sparse linear transformations. |
| argument | [Gap](#linear-transformations-with-a-uniform-gap) | Fixed elementary group, conjugates of a translation and binary trace pairing for (7). |
| dependency | [C682](Yin_C_A0682_v1.md#decision-reviewed-character-loss) | Binary character estimates (3) and (4) applied with an independent cyclic projection and conjugation interchanging the two coordinate systems. |
| dependency | [CK14](../audits/literature/CK14/Yin_U001.md#ck14-u001) | Trace of the meet of two free projections in (11). |
| dependency | [C417](Yin_C_A0417_v1.md#operations-and-limits) | Rank inequalities, relative inversion on supports and limits for affiliated operators. |
| dependency | [C516](Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | Fixed integral realization for negative logarithmic integrals. |
| dependency | [C448](Yin_C_A0448_v1.md#individual-finiteness-forces-uniform-bounds) | From an unbounded family for one word matrix to individual failure. |
| dependency | [C461](Yin_C_A0461_v1.md#any-jump-and-an-injective-matrix-of-determinant-zero) | Positive injective Gram witness over a finitely generated group. |
| dependency | [C784](Yin_C_A0784_v1.md#statement) | Restriction of scalars and the index factor on spectral masses. |
| dependency | [C540](Yin_C_A0540_v1.md#crossing-an-event-boundary) | Three corners of the relative inverse commutator used in (13). |
| dependency | [EJZ10](../literature/pdf/EJZ10--arxiv-v2.pdf#page=1) | Theorem 1.1 on the elementary group over the specified finitely generated unital ring. |
| dependency | [C797](Yin_C_A0797_v1.md#decision-reviewed-rank-gap) | Maximum form of (2) for arbitrary affiliated commutators in finite tracial algebras. |
| support | [LLL26](../literature/pdf/LLL26--arxiv-v4.pdf#page=8) | §§3.2 and 4.2 as motivation for comparing two fields. |

### Decision reviewed-binary-coset

| Field | Value |
| --- | --- |
| date | 2026-12-16T15:17 |
| status | proved |
| reason | The free projection removes the stabilizer coefficient without commuting it past the translation. The error after taking the support fits the character estimate. I accept the two rank tests, the orbit bound and the comparison of the two choices of generators after independent review. An unbounded sequence in (2) remains to be found or excluded. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The hypotheses, (3)–(7), and the distinction between an obstruction and a construction. |
| argument | [Coset](#from-a-coset-to-a-character-projection) | Corner representations, support calculation, free projection, extracted bit and logarithmic estimate including the sign transfer. |
| argument | [Complex ranks](#tests-by-rank-of-commutators) | Arbitrary affiliated coefficient, invariant orbit distances, and sparse linear transformations. |
| argument | [Gap](#linear-transformations-with-a-uniform-gap) | Fixed elementary group, conjugates of a translation and binary trace pairing for (7). |
| dependency | [C682](Yin_C_A0682_v1.md#decision-reviewed-character-loss) | Binary character estimates (3) and (4) applied with an independent cyclic projection and conjugation interchanging the two coordinate systems. |
| dependency | [CK14](../audits/literature/CK14/Yin_U001.md#ck14-u001) | Trace of the meet of two free projections in (11). |
| dependency | [C417](Yin_C_A0417_v1.md#operations-and-limits) | Rank inequalities, relative inversion on supports and limits for affiliated operators. |
| dependency | [C516](Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | Fixed integral realization for negative logarithmic integrals. |
| dependency | [C448](Yin_C_A0448_v1.md#individual-finiteness-forces-uniform-bounds) | From an unbounded family for one word matrix to individual failure. |
| dependency | [C461](Yin_C_A0461_v1.md#any-jump-and-an-injective-matrix-of-determinant-zero) | Positive injective Gram witness over a finitely generated group. |
| dependency | [C784](Yin_C_A0784_v1.md#statement) | Restriction of scalars and the index factor on spectral masses. |
| dependency | [C540](Yin_C_A0540_v1.md#crossing-an-event-boundary) | Three corners of the relative inverse commutator used in (13). |
| dependency | [EJZ10](../literature/pdf/EJZ10--arxiv-v2.pdf#page=1) | Theorem 1.1 on the elementary group over the specified finitely generated unital ring. |
| dependency | [C797](Yin_C_A0797_v1.md#decision-reviewed-rank-gap) | Maximum form of (2) for arbitrary affiliated commutators in finite tracial algebras. |
| support | [LLL26](../literature/pdf/LLL26--arxiv-v4.pdf#page=8) | §§3.2 and 4.2 as motivation for comparing two fields. |
| review | [R750](../audits/reviews/Yin_R_A0750_v1.md#finding) | Independent review of the full argument including free projections, orbit growth, character estimates, sign restrictions, uniform constants and source scope. |
