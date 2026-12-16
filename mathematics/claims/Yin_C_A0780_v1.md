---
author: Yin
---

# Small positive nullities at bounded torsion and in one central character

A positive nullity below the expected lattice spacing need not come with a small matrix.
For [A0005](../tasks/Yin_T_A0005_v1.md#contract) we give two ways to keep the matrix size fixed once a failure is available.
For general groups the group and its torsion bound vary, while the matrix over two formal generators is fixed.
For a finite central kernel over a torsion-free group, one may keep the group, torsion bound and support fixed and vary a single scalar.
The analysis also separates what can be achieved by substitutions within one twisted group algebra from what uses a change of group.
These are project deductions for Yin on 16 December 2026 UTC.

## Statements

Use complex group rings, left convolution, the [group trace and von Neumann dimension](../audits/literature/Luc22/Yin_U001.md#luc22-von-neumann-dimension), and the sum of traces on matrix diagonals.
Write \(\nu_G(A)\) for the trace of the kernel projection of a finite rectangular matrix \(A\), and \(\ell(G)\) for the least common multiple of orders of finite subgroups.
In a subgroup inclusion the ambient regular representation decomposes over right cosets, preserving the trace seen at the identity, so matrix nullities do not change.
Positive matrices below can always be taken of the form \(A^*A\).

### One fixed matrix on two generators

The complex strong Atiyah assertion asks for \(\ell(G)\nu_G(A)\in\mathbb Z\) for every finite matrix when \(\ell(G)<\infty\).
For all groups together this is equivalent to the following lower bound.
For every fixed rectangular matrix \(T\) over \(\mathbb C F_2\) and every \(\varepsilon>0\), for all sufficiently large finite \(\ell(G)\),
\[
          \nu_G(T^*T)>0
              \quad\Longrightarrow\quad
          \nu_G(T^*T)\ge\ell(G)^{-1-\varepsilon} .                  \tag{1}
\]
Here the two letters map to an ordered generating pair of \(G\).
It suffices to use groups having no nontrivial finite-dimensional linear representation over any field.

More precisely, suppose an input over \(G\) has
\[
        \ell=\ell(G)<\infty,\qquad \ell\,\nu_G(A)=r+\beta,
        \qquad r\in\mathbb Z_{\ge0},\quad 0<\beta<1 .
\]
Put \(l=\max(2,\ell)\).
One can choose a single \(T\) and, for each \(m\ge1\), a group \(V_m\) as in the test with
\[
       \ell(V_m)=m l^m,\qquad
       \ell(V_m)\,\nu_{V_m}(T^*T)=\beta^m .                         \tag{2}
\]
If \(G\) is finitely presented, so are all \(V_m\).
If the input is integral, \(T\) can be taken integral.
This last implication only concerns the conversion of a given witness.

### On one twisted group algebra

For a countable group \(Q\) and a normalized circle-valued two-cocycle \(\omega\), use the twisted regular operators
\[
              U_g\delta_x=\omega(g,x)\delta_{gx},\qquad
              U_gU_h=\omega(g,h)U_{gh}.
\]
The vector state at \(\delta_1\) is tracial by the cocycle identity.
It is faithful on the generated von Neumann algebra since the commuting right multiplications on these basis vectors generate all \(\delta_x\) from \(\delta_1\).
Use the same summed trace convention for \(\nu_\omega\).
Let \(R\subseteq\mathbb C\) be any conjugation-closed unital subring containing the values of \(\omega\), and let \(N_\omega\) be the set of nullities of finite matrices over \(R_\omega Q=\sum_g R U_g\) using finite sums.

Suppose \(Q\) is [mixed identity free](../audits/literature/HO16/Yin_U001.md#mixed-identities-and-simultaneous-substitution).
This means that for every nonidentity word in \(Q*F_s\) some substitution of the \(s\) free generators by elements of \(Q\), fixing \(Q\), keeps it nonidentity.
Then
\[
        N_\omega=q^{-1}\mathbb Z_{\ge0}\text{ for some integer }q\ge1,
        \quad\text{or}\quad
        \overline{N_\omega}=[0,\infty).                              \tag{3}
\]
If an input of nullity \(a\) has \(a>j\ge1\) with \(j\) integral, one can append \(j\) rows to get nullities at least \(a-j\) and arbitrarily close to it.
One can use just sums of \(N\) translates \(U_g\) in each new entry for any fixed integer \(N>1/(a-j)\).
In the discrete alternative \(a-j\) is attained by such an augmentation.

Thus a nonintegral nullity gives arbitrarily small positive ones in this same algebra if some nullity is irrational or the rational denominators are unbounded.
The mixed identity hypothesis by itself cannot eliminate a discrete nonintegral lattice, even for a nontrivial multiplier.
We give an example with torsion in \(Q\).

### A prescribed finite central subgroup

Fix a finite abelian group \(C\) of order \(l\), possibly trivial.
Consider \(H\) with a central subgroup \(C\) such that \(Q=H/C\) is torsion-free, so \(\ell(H)=l\).
Use a character \(\chi:C\to\mathbb T\) and the twisted regular algebra of \(Q\) in which \(c\in C\) acts by the scalar \(\chi(c)\).
Denote its normalized nullity by \(\nu_\chi\).
The rank assertion for all matrices over \(\mathbb C H\) is equivalent to integrality of all the \(\nu_\chi\).

If a matrix over this one twisted algebra of finite sums has a nonintegral nullity, the following hold.

1. Some square submatrix of the very same matrix has nullity \(b\) with \(0<b<1\).
   On the central product
   \[
       H^{[m]}=H^m/\{(c_i)\in C^m:\prod_i c_i=1\}
   \]
   there is a positive group-ring matrix of nullity \(b^m/l\), with size and sum of absolute coefficients \(O(m)\).
   The group has the same central subgroup \(C\) and torsion-free quotient \(Q^m\).
   All these matrices occur together in one finitely generated group with the same central torsion after restricting to finitely many original group labels if necessary.
2. In a single finitely generated group \(J\) with the same central torsion there is a fixed Hermitian group-ring matrix \(B\) with injective complementary principal block after deleting the first row and column.
   The pencil
   \[
                           B-\xi E_{11}                             \tag{4}
   \]
   is injective for real \(\xi\) outside a countable subset of \([-2,2]\).
   For some \(\delta>0\), every integer pair \(0<a<d\) gives
   \[
              \nu_J(B-2\cos(\pi a/d)E_{11})\ge\delta^d/l,
             \qquad
              \sum_{\xi\in\mathbb R}\nu_J(B-\xi E_{11})\le1/l .      \tag{5}
   \]
   For a finitely generated recursively presented input \(H\), the group \(J\) containing both constructions can be taken finitely presented.

Consequently in the class of all such central extensions, and separately within the finitely presented ones, each of the following conditions is equivalent to the rank assertion throughout that class.

* On each finitely generated group in the class, positive matrices of each fixed size supported in each fixed finite set have a positive lower bound on their **nonzero** nullities, allowed to depend on all three data.
* On each such group every pencil (4) with the stated complementary block has only finitely many real singular parameters, where singular means having nonzero kernel.

These central conclusions use no mixed identity hypothesis.
At the [determinant level of C765](Yin_C_A0765_v1.md#one-determinant-level-with-the-compression) both conclusions apply, and (3) holds within each single character.
We explain below which of the groups retain property \((T)\).

## Comparing two subspaces with free letters

The [free-letter estimate of C773](Yin_C_A0773_v1.md#a-lower-norm-estimate-using-free-letters) uses a projection on one side.
Using two projections will allow subtraction of a noninteger dimension.

Let \(P,E\) be orthogonal projections of sizes \(n,j\), respectively, over the twisted von Neumann algebra of \(Q\), of traces \(p,e\).
Adjoin \(njN\) free letters \(w_{iku}\), \(1\le i\le n,\ 1\le k\le j,\ 1\le u\le N\), by free product.
Use the cocycle pulled back by the retraction onto \(Q\).
In particular free letters act by ordinary translations, while the original algebra embeds with its original trace.
For this embedding one can decompose over right cosets using right twisted multiplications to identify the copies.
Suppose \(p>e\) and \(N(p-e)>1\).
For
\[
                 W_{ik}=\sum_{u=1}^N U_{w_{iku}}
\]
one has
\[
       \|PW\eta\|\ \ge\
                \big(\sqrt{Np-1}-\sqrt{Ne}\big)\|\eta\|
                               \qquad(\eta\in\operatorname{im}E).    \tag{6}
\]

For a letter or inverse \(w\), denote by \(F_w\) the projection onto reduced words starting with \(w\), reading free syllables letter by letter.
Write
\[
        L_w=U_w(1-F_{w^{-1}}),\qquad
        U_w=L_w+L_{w^{-1}}^*,\qquad
        W=X+Y^* ,
\]
where \(X_{ik}=\sum_u L_{w_{iku}}\) and \(Y_{ki}=\sum_u L_{w_{iku}^{-1}}\).
For every original operator \(a\) in the twisted von Neumann algebra and all such letters \(v,w\),
\[
       L_v^*a L_w=\delta_{vw}\tau(a)(1-F_{w^{-1}}).
\]
Indeed a nonidentity element of \(Q\) puts a \(Q\)-syllable first, regardless of its phase, and weak continuity gives the formula for \(a\).
Consequently \(X^*PX\) is diagonal with \(k\)-th entry
\[
                  Np-\sum_{i,u}\tau(P_{ii}) F_{w_{iku}^{-1}}
                                  \ \ge\ Np-1
\]
by orthogonality and \(0\le\tau(P_{ii})\le1\).
Likewise \(Y^*EY\le Ne\), hence \(\|Y^*E\|\le\sqrt{Ne}\).
This proves (6).

For \(P\) the kernel projection of \(A\), the map \(EW^*P\) is onto \(\operatorname{im}E\) since its adjoint on that subspace is bounded below.
By the trace identity between initial and final projections of a polar decomposition,
\[
                         \nu\binom{A}{EW^*}=p-e .                    \tag{7}
\]
With \(P=1\) instead and \(E\) a kernel projection of trace less than one, (6) gives a single row injective on that kernel by choosing \(N\) large enough.

## Identification of a single input

We record how a single input coordinate can enforce a tensor product of kernel conditions.
Let \(A\) be a matrix in a finite tracial von Neumann algebra in its trace representation, and let a row \(Y\) be injective on \(\ker A\).
Then the closure \(D\) of \(Y(\ker A)\) has trace \(a=\nu(A)\) by polar decomposition of \(Y\) times the kernel projection.
Use \(m\) independent tensor copies with the product trace.
Subscripts \(i\) now indicate the tensor position.
Impose on separate column variables \(y_i\) the equations
\[
                  A_i y_i=0,\qquad
                  Y_1y_1=Y_2y_2=\cdots=Y_m y_m .                    \tag{8}
\]
The solution space has trace \(a^m\).

Indeed the map to the common output is injective, as tensor amplification preserves injectivity on the indicated kernels.
The image lies in the intersection of the amplifications of \(D\), namely \(D^{\bar\otimes m}\).
It contains every elementary tensor with all entries in \(Y(\ker A)\), by lifting just the \(i\)-th entry in the \(i\)-th equation.
Such tensors span a dense subspace of \(D^{\bar\otimes m}\).
Polar decomposition on the solution space proves the assertion.
If \(Y\) is already a coordinate projection, one may simply use one common input coordinate and separate private coordinates, with the same proof.
This argument does not require the image of \(Y\) on the kernel to be closed.

## Cyclic permutation of finitely many copies

We prove (1)–(2).
First suppose \(\ell\ge2\) and put \(l=\ell\).
We may take \(G\) finitely generated by restricting to the labels of \(A\) and a finite list of finite subgroups whose orders have least common multiple \(\ell\).
For a finitely presented input keep \(G\) itself.
If \(\ell=1\), after the same finite generation reduction use \(G\times C_2\) with \(l=2\) and \(A\) replaced by the column of blocks
\[
                      \binom{A(1+u)}{(1-u)I}
\]
for the generator \(u\) of \(C_2\).
On its two central eigenspaces this has respectively the kernel of \(A\) and zero, so \(l\) times the new nullity is \(r+\beta\) as required.
We use \(G,A\) for these new inputs also.

Take the free product with a cyclic group \(C_l\) of order \(l\).
For \(r>0\), let \(E\) be the \(r\)-fold direct sum of the averaging projection of \(C_l\), so \(e=r/l\).
In (7) use \(p=(r+\beta)/l\) and multiply the appended rows by \(l\).
They now have integral coefficients, and the resulting matrix \(A'\) has nullity \(\beta/l\).
When \(r=0\) take \(A'=A\).
Adjoin fresh free letters for (6) with output projection \(1\) to obtain an integral row \(Y\) injective on \(\ker A'\).
The finitely generated group \(K\) so obtained has \(\ell(K)=l\).
Every finite subgroup of a free product is conjugate into a factor by the [tree action](Yin_C_A0746_v1.md#the-hnn-extension-and-its-kernel) without inversions.
In fact the finite convex hull of an orbit has invariant center, and an invariant edge has fixed endpoints.
The included \(C_l\) will ensure that the torsion bound for the next group is exact.

Form
\[
          J_m=K^m\rtimes\langle t:t^m=1\rangle ,
                    \qquad tK_i t^{-1}=K_{i+1}
\]
with indices modulo \(m\).
Every finite subgroup meets the base in a subgroup of a product of \(m\) finite subgroups of \(K\), so its order divides \(m l^m\).
The subgroup \(C_l^m\rtimes C_m\) realizes this order.
Place \(A',Y\) at site zero.
Use the same words for every \(m\) in
\[
                              T_0=\binom{A'}{(1-t)Y}.               \tag{9}
\]
Over the base, identify the \(m\) copies of its Hilbert space by left multiplication by \(t^{-i}\).
On the \(i\)-th copy the site-zero coefficients now act at site \(i\), and \(t\) permutes the copies cyclically with no additional twist.
Thus the kernel equations are exactly (8).
The summed base trace of a matrix in this representation is \(m\) times the group trace, by evaluating its diagonal on the \(m\) vectors \(\delta_{t^{-i}}\) and using right translation invariance.
Consequently
\[
       \nu_{J_m}(T_0)=\frac{1}{m}\left(\frac{\beta}{l}\right)^m .
\]

The generating list for \(K\) at zero together with \(t\) has fixed length.
By [C561](Yin_C_A0561_v1.md#statement), \(J_m\) embeds in a two-generator group \(V_m\) with the same least common multiple and no nontrivial finite-dimensional linear representations over any field.
The recovery words for the generators of \(J_m\) depend only on the marking length.
Substitute these words in (9) to obtain \(T\) over \(\mathbb C F_2\).
This gives (2), including integrality if present initially.
All intermediate groups preserve finite presentability for a finitely presented input, by finite free products, finite direct products, the displayed finite cyclic action on the finite generating list, and C561.
Taking \(\varepsilon>0\) with \(\beta l^\varepsilon<1\) gives \(m^\varepsilon(\beta l^\varepsilon)^m\rightarrow0\), contradicting (1).
The converse is immediate since the rank lattice gives \(\nu_G\ge1/\ell(G)\) whenever positive.

## What substitutions can do in a single group

Use (7) on the kernel of a matrix over \(R_\omega Q\) with \(p=a\), \(E=I_j\).
For a mixed identity free group use [Hull and Osin, Proposition 5.3](../audits/literature/HO16/Yin_U001.md#mixed-identities-and-simultaneous-substitution).
One substitution can keep every word in a given finite list of nonidentity words nonidentity.
View \(w_{iku}^{-1}\) as the free variables and substitute \(U_g\) for \(U_{w_{iku}^{-1}}\) and \(U_g^*\) for its inverse.
In the new rows every summand therefore has coefficient \(+1\) before equal labels are combined.

All moments of the Gram matrix of the augmented input converge to those in the free product if we avoid the finitely many nonidentity words occurring up to each successive degree.
In fact each monomial in the original and free unitaries reduces by multiplying adjacent original letters with their original phases and cancelling adjacent inverse free letters.
If the word reduces to the identity its final scalar is unchanged by substitution, since those operations are respected.
Otherwise its trace stays zero under the indicated avoidance, regardless of the resulting phase.
This argument does not require a homomorphism respecting the chosen cocycle on arbitrary group elements.

The sums of the absolute coefficients before combining labels give a common norm bound.
Polynomial approximation of continuous functions on the resulting compact Gram interval gives convergence of spectral integrals.
Approximating the indicator of zero from above by continuous functions decreasing to it gives upper limit of the nullities at most \(a-j\).
They are all at least \(a-j\) because the added rows have at most rank \(j\).
This proves the approximation, including the claimed entry count.

The set \(N_\omega\) contains all nonnegative integers and is additive by direct sums.
Every fractional part of an element of \(N_\omega\) belongs to its closure by the approximation.
The closure of the residues modulo one is a subgroup of the circle.
Indeed positive multiples of any residue approach zero along an unbounded sequence by pigeonholing on the circle, so the inverse belongs to the closed additive semigroup as well.
An infinite closed subgroup has positive representatives arbitrarily close to zero and hence is the whole circle by taking multiples.
Then the fractional parts are dense in \([0,1]\) and the full closure is \([0,\infty)\).
Otherwise the residues form the finite subgroup of order \(q\) for some \(q\ge1\).
Every fractional part in that subgroup occurs in the closure and \(N_\omega\) lies in the discrete set \(q^{-1}\mathbb Z_{\ge0}\), so all these values are attained.
This proves (3).

### A genuinely twisted discrete example

Let \(K=C_2\times C_2\) and \(Q=K*\langle t\rangle\) with \(t\) of infinite order.
The kernel \(L\) of the retraction onto \(K\) is freely generated by \(k t k^{-1}\), \(k\in K\), by free product normal form and by moving all \(K\)-letters to the right.
The group \(K\) permutes this basis regularly.
The action of \(Q=L\rtimes K\) on the Cayley tree of \(L\) by translations and these permutations is acylindrical.
In fact there are uniformly boundedly many elements moving any one vertex by a prescribed bounded distance, since stabilizers have order four and balls of fixed radius have bounded size.
Passing to a nearest vertex costs at most two in the displacement bound.
Orbits are unbounded and \(Q\) is not virtually cyclic, since \(L\) is free of rank four.
Thus the [acylindrical hyperbolicity condition of Hull and Osin, p. 3](../literature/pdf/HO16--arxiv-v1.pdf#page=3) holds.
A finite normal subgroup commutes with \(L\), since the commutators lie in its trivial intersection with \(L\).
Its projection to \(K\) therefore acts trivially on the abelianization of \(L\) and must be trivial by the regular permutation action.
Hence the finite radical is trivial, and [Corollary 5.10](../audits/literature/HO16/Yin_U001.md#mixed-identities-and-simultaneous-substitution) gives the mixed identity hypothesis.

Use the multiplier on \(K\) from the two matrices
\[
         X=\begin{pmatrix}1&0\\0&-1\end{pmatrix},
       \qquad Y=\begin{pmatrix}0&1\\1&0\end{pmatrix},
            \qquad (u,v)\longmapsto X^u Y^v .
\]
Their products introduce just the signs from \(YX=-XY\).
Pull the multiplier back to \(Q\).
It is not a coboundary, since rephasing cannot make the two matrices commute.
The twisted unitary for the first generator of \(K\) is an involution of trace zero, so its difference from the identity has nullity \(1/2\).

All complex matrix nullities here belong to \(\tfrac14\mathbb Z_{\ge0}\).
Indeed, using the four cosets \(kL\) gives matrices over \(\mathbb C L\) with summed trace four times the original one.
The entries are ordinary translations on \(L\) times scalar signs since the multiplier factors through \(K\).
The trace comparison follows by evaluating on the four \(\delta_k\), each giving the twisted regular trace by the commuting right multiplications.
Free groups have integral matrix nullities by the [graph assertion of C399 v4](Yin_C_A0399_v4.md#the-two-operations) with trivial vertex and edge groups, where the filtration condition is automatic.
The positive lower bound of \(1/4\) suffices to rule out density here.
The base group \(Q\) in this example has torsion.

## Passing to a finite central character

Let \(C\le H\) be as in the central statement, and choose a normalized section \(s:Q\to H\).
The projections
\[
            e_\chi=\frac1l\sum_{c\in C}\overline{\chi(c)}\, c
\]
are central, orthogonal, sum to one and have trace \(1/l\) by finite abelian Fourier orthogonality.
The vectors \(\sqrt l\, e_\chi\delta_{s(x)}\), \(x\in Q\), form an orthonormal basis of the corresponding summand.
There the lifts \(s(g)\) act by the twisted unitaries with multiplier
\[
            \omega(g,x)=\chi(s(g)s(x)s(gx)^{-1}).
\]
The trace on the summand is normalized by multiplication by \(l\).
Consequently \(l\nu_H(A)=\sum_\chi \nu_\chi(A_\chi)\) for every matrix, using the images \(A_\chi\).
Conversely each finite twisted matrix lifts to a group-ring matrix by using the section.
To test just its nullity take the Gram matrix of the lift on \(e_\chi\) and the identity on \(1-e_\chi\).
Its full nullity is \(1/l\) times the prescribed one, proving the equivalence for the original group.

### A square submatrix

In the chosen twisted algebra let \(A\) have noninteger nullity and hence noninteger rank.
Choose an injective square submatrix \(D\) of greatest size \(k\), allowing size zero.
Its rank is \(k\) and its range is dense.
Some extension by one row and one column has rank strictly above \(k\).
Indeed, if every such extension has rank \(k\), fix one added column.
The \(k\) rows through \(D\) already have rank \(k\) in these \(k+1\) columns, and adjoining any other row does not shrink their kernel, by equality of dimensions and faithfulness.
Adjoining all the rows therefore still gives rank \(k\).
The first \(k\) columns already have this rank, so the extra column has image contained in the closure of their range.
Doing this for every additional column forces rank \(k\) for \(A\), a contradiction.
There are both additional columns and additional rows since the original rank exceeds \(k\).
Maximality of \(k\) now gives a square submatrix
\[
                      M=\begin{pmatrix}a&v\\ u&D\end{pmatrix},
             \qquad b=\nu_\chi(M)\in(0,1).                         \tag{10}
\]
Its first input coordinate is injective on the kernel.
This argument does not rely on a division ring.

### Products retaining the same finite subgroup

In \(H^{[m]}\), the identified copies of \(C\) give exactly the kernel over \(Q^m\).
Indeed \(C^m\) maps to \(C\) by multiplication with kernel the displayed subgroup in the statement.
Different sites commute and each \(H\) embeds.
The product section gives the product of the multipliers on the \(m\) coordinates.
Hence in the \(\chi\)-summand the site actions are independent Hilbert space tensor copies with product trace.
Apply (8) to (10) identifying the first coordinates.
This gives \(m(k+1)\) equations with \(1+mk\) inputs of nullity \(b^m\) in the summand.
Use a fixed lift of the entries site by site, take the Gram matrix and isolate the summand by \(e_\chi\), with identity on its complement.
The resulting positive matrix has nullity \(b^m/l\).
Each row before taking the Gram matrix has bounded sum of absolute coefficients, so its contribution to the total coefficient sum of the Gram matrix is bounded by the square of that bound.
This proves the linear estimate, including the fixed projection and the added identity.

One group containing every \(H^{[m]}\) can be formed by taking copies of \(H\) at integer sites, commuting across sites and identifying \(C\), and adjoining the shift \(t\).
Precisely, divide the restricted direct sum by the finitely supported lists in \(C\) whose product is one, then take the semidirect product by the shift.
Any finite set of sites embeds as the corresponding central product by this definition.
The quotient by \(C\) is \(Q\wr\mathbb Z\), torsion-free since the shift coordinate and the individual site groups are torsion-free.
The group is finitely generated by one site's generators and \(t\) when \(H\) is finitely generated.
For an arbitrary input one can first restrict \(H\) to the subgroup generated by \(C\) and the finitely many needed lifts, without changing the selected nullity.
One can also use a larger site group containing \(H\) with the same central subgroup, as in the next construction.

### The determinant level

Use \(H=C_h/\langle\zeta^l\rangle\), \(Q=Q_h\) for a [level of C765 with the compression](Yin_C_A0765_v1.md#one-determinant-level-with-the-compression).
The finite central subgroup generated by the image of \(\zeta\) has order exactly \(l\).
The group \(Q\) is torsion-free and word-hyperbolic.
It is not virtually cyclic by the [independent abelianization classes in a subgroup](Yin_C_A0765_v1.md#independence-in-the-free-kernel), since a subgroup of a virtually cyclic group is virtually cyclic.
The action on its Cayley graph is acylindrical by the finite ball argument used for the tree above.
It has unbounded orbits, and no nonidentity finite normal subgroup is possible.
Thus [Hull and Osin, Corollary 5.10](../audits/literature/HO16/Yin_U001.md#mixed-identities-and-simultaneous-substitution) applies, proving applicability of (3).

Every \(H^{[m]}\) is finitely presented and has property \((T)\), since \(H\) has these properties and the product is factored by a finite central subgroup.
For the property \((T)\) step, in a unitary representation of the direct product the projections onto the fixed spaces of the factors commute.
The distance to each fixed space is bounded by the maximal displacement on that factor's Kazhdan set divided by its positive Kazhdan constant, by restriction to the orthogonal complement.
The sum of these distances bounds the distance to the simultaneous fixed space by telescoping the product of projections.
This gives a finite test for the direct product and hence for each quotient.

Every finite image of these products kills the common center \(C\).
It suffices to check one factor.
If \(\zeta\) has order \(j\) in a finite image \(D_0\), multiplication by \(1-\zeta\) on the regular module of \(D_0\) over the field of C765 has rank \((1-1/j)|D_0|\) by counting the cycles of the permutation.
The factorization of \((1-\zeta)I_{n_h}\) through \(m_h\le n_h/32\) columns gives \(1-1/j\le1/32\), forcing \(j=1\).
The property \((T)\) conclusion concerns the products with finitely many sites.
The group with a shift maps onto \(\mathbb Z\).

## One pencil at the same central order

The [two endpoint atoms and the path argument of C246](Yin_C_A0246_v1.md#constructing-two-endpoint-atoms-in-one-inverse-layer) apply in a single character after changing the product of the site groups.
We give the construction to track the operator algebra, the other characters and the group class.

### Two atoms in the chosen summand

Use the actual affiliated algebra of the finite tracial von Neumann algebra at \(\chi\).
In this algebra an injective square matrix has dense range by equality of the two support traces and hence has an affiliated inverse.
Elimination by such a pivot preserves nullity in the Schur complement.
Indeed each affiliated matrix \(Z\) has a partial inverse given by polar decomposition and inversion on the positive support of \(|Z|\).
Its two products with \(Z\) give the two support projections.
Thus on columns over the affiliated ring the algebraic kernel is exactly the module of the Hilbert space kernel projection.
An invertible change of variables identifies these modules, and the polar part of that identification between their supports equates their traces.

The scalar
\[
                         S=a-vD^{-1}u
\]
from (10) has nullity \(b\), using \(S=a\) for \(k=0\).
The bounded positive contraction \(Z=S^*S(1+S^*S)^{-1}\) has rank \(\alpha=1-b\in(0,1)\).
Adjoin an infinite cyclic generator \(x\) commuting with \(C\) by
\[
                      K=H*_{C}(C\times\langle x\rangle).
\]
Here \(H\) embeds, \(C\) is central and the quotient is \(Q*\langle x\rangle\), torsion-free by free product normal form.
All operations defining \(Z\) remain valid on the \(\chi\)-summand for \(K\) by decomposition over right cosets.
The conjugate copies \(x^i H x^{-i}\) at distinct positions give free independence in this summand with its normalized trace.
Indeed centered finite sums can be written on nonidentity quotient labels.
An alternating product from successively different copies has nonidentity quotient label by reducing in \(Q*\langle x\rangle\).
This gives the vanishing trace, which passes to the von Neumann algebras by separate weak continuity and centering in each position.

Put
\[
        h=\lceil 1/(2\alpha)\rceil,\qquad \delta=1-h\alpha .
\]
Then \(0<\delta\le1/2\), since \(h=1\) for \(\alpha\ge1/2\) and \(1/2\le h\alpha<1/2+\alpha\) otherwise.
Take \(A_1\) the sum of the conjugates of \(Z\) for \(1\le i\le h\) and \(A_2\) the sum for \(h<i\le2h\).
Both have rank \(h\alpha\) and their kernels intersect trivially.
The kernel of a sum of positive operators is the intersection of their kernels.
The [free projection formula](../audits/literature/CK14/Yin_U001.md#ck14-u001) gives intersection trace \(\max(s+t-1,0)\) at traces \(s,t\).
Apply it successively using the free algebra of the preceding terms, with trivial intersections thereafter if the trace becomes zero.

The column \(D_0=(A_1,A_2)^{\mathsf t}\) is injective.
Let
\[
       P=D_0(D_0^*D_0)^{-1}D_0^*,\qquad w=P_{11}.
\]
By polar decomposition \(P\) is the orthogonal projection onto the closure of the column range and has trace one.
The first and second coordinate maps on that range have ranks \(h\alpha\), since taking their image closures gives exactly \(\overline{\operatorname{im} A_1},\overline{\operatorname{im} A_2}\).
The first map times its adjoint is \(w\), so \(w\) has zero atom of mass \(\delta\).
The kernel of the second map on the range of \(P\) has trace \(\delta\).
It consists exactly of \((\xi,0)\) with \(w\xi=\xi\), by taking the quadratic form of \(1-P\).
Thus \(w\) is a positive contraction with mass \(\delta\) at each endpoint.

### The path spectrum and the other summands

Take the group \(J\) formed above with \(K\) at integer sites and shift \(t\).
On the chosen summand the copies of \(w\) commute and their joint law is the product of the individual laws, by the finite central product calculation.
A nonzero shift power times any element of the von Neumann algebra of the sites has trace zero, first on finite sums by the group trace, then by weak continuity.
Consequently the scalar
\[
                             T=w t+t^{-1}w
\]
with \(w\) at the origin has the spectral law of the independently weighted bilateral path, taking expectation of the diagonal at zero.
Indeed expanding powers and commuting the shifts past the site coefficients gives exactly the closed walks at zero with the corresponding edge moments.
Both operators have norm at most two, so these moments determine the measures.

On \(d-1\) consecutive vertices require the two outer edge weights to be zero and all \(d-2\) internal weights to be one.
The event has probability \(\delta^d\) and the isolated path has eigenvalues \(2\cos(\pi a/d)\), \(1\le a<d\), by the sine eigenvectors.
As in [C246](Yin_C_A0246_v1.md#isolated-intervals-in-the-regular-wreath-product), distinct such intervals of that length are disjoint.
For a fixed frequency the sum of their normalized eigenline projections is dominated by the corresponding spectral projection.
Taking expectation at the origin gives at least \(\delta^d\), since the sum of the squared coordinates of a normalized path eigenvector over the possible positions of the origin is one.
The distinct spectral atoms have total mass at most one and form a countable set.

All inverses defining \(T\) are actual affiliated inverses.
Use [the block realization in C129](Yin_C_A0129_v1.md#a-positive-matrix-over-the-original-group-ring) to write \(T=D_1-U A^{-1}V\) with all four matrices over the finite twisted sums and \(A\) a square affiliated unit.
The construction is algebraic in this summand.
In particular an entry of the initial inverse \(D^{-1}\) has a coordinate row and column with pivot \(D\).
Sums use block diagonal pivots, products use triangular pivots and an allowed scalar inverse uses the block matrix whose last Schur pivot is that scalar.
Use the Hermitian linearization
\[
       B_\chi-\xi E_{11}=
       \begin{pmatrix}
           (D_1+D_1^*)/2-\xi & V^*/\sqrt2 & U/\sqrt2\\
           V/\sqrt2 & 0 & A\\
           U^*/\sqrt2 & A^* & 0
       \end{pmatrix}.
\]
The complementary block is an affiliated unit.
Its Schur complement is \(T-\xi\) by selfadjointness, so the nullity is the mass at \(\xi\).

Lift \(B_\chi\) to the group ring on \(e_\chi\), and on \(1-e_\chi\) use the diagonal matrix with first entry \(x+x^{-1}\) and all other entries one, with \(x\) in the site at zero.
The element \(x\) has infinite order modulo \(C\).
Its nonzero powers have trace zero in every summand, so its spectral law there is uniform on the circle and \(x+x^{-1}\) has no atom.
The combined Hermitian matrix \(B\) now uses the same \(E_{11}\) in all summands.
Its complementary block is injective and its pencil has just the selected nullities divided by \(l\).
This proves (4)–(5).

### Retaining the central subgroup in a finite presentation

If \(H\) is finitely generated and recursively presented, so are \(K\) and the group \(J\) with the shift.
Indeed, adjoin \(x\) commuting with the finitely many elements of \(C\).
For \(J\) use the generators of \(K\) at zero and the shift, impose its commutation with \(C\), and enumerate all commutations of generators at zero with generators at nonzero sites.
These relations give the defining central product at the sites, since commuting copies define the map out of the direct sum and identification kills exactly the indicated relations on \(C\).
The shift then has the prescribed action, giving inverse maps on the generators.

We adapt [the finite presentation construction in C746](Yin_C_A0746_v1.md#reaching-finite-generation-and-finite-presentation) to \(J\).
Use its data for \(J=F/B_0\) with \(F\) finitely generated free.
There is a torsion-free finitely presented group \(D_2\) with a finitely generated subgroup
\[
                A_0=\langle F,t_0^{-1}Ft_0\rangle
                      =F*_{B_0}t_0^{-1}Ft_0
\]
and homomorphism \(\theta:A_0\to J\) equal to the quotient on the first copy and trivial on the second.
Here \(t_0\) is the auxiliary letter of C746, unrelated to the shift.
The two copies agree on \(B_0\).
These are exactly the data from C746 (6) and its subsequent normal form calculation, prior to its final HNN extension.

Take the HNN extension with vertex \(D_2\times J\), edge \(A_0\times C\) and maps
\[
              (a,c)\longmapsto(a,c),\qquad
              (a,c)\longmapsto(a,\theta(a)c).
\]
Both are injective homomorphisms by the first coordinate and centrality of \(C\).
The [HNN normal form](Yin_C_A0746_v1.md#the-hnn-extension-and-its-kernel) embeds the vertex.
The stable letter \(s_0\) centralizes \(C\), making this same subgroup central in the whole group.
Setting \(C=1\) in the presentation gives the HNN extension on \(D_2\times (J/C)\) with edge \(A_0\) and the two maps induced by the displayed ones, still injective by the first coordinate.
This is exactly the quotient by \(C\), since its normal closure was already \(C\).
The quotient is torsion-free by the tree action, as all finite subgroups are conjugate into its torsion-free vertex.

For finite presentability take the finite presentation of \(D_2\), the symbols of \(J\) and \(s_0\).
Impose commutations of the generators of \(D_2\) with the symbols of \(J\), the two lists of conjugacy equations on the generators of the two copies of \(F\), and commutations of \(s_0\) with words for generators of \(C\).
No infinite list of relators of \(J\) is needed.
For \(v\in B_0\), the first equations give \(s_0^{-1}v s_0=v\bar v\) with \(\bar v\) the corresponding word in the symbols of \(J\).
The second equations give \(s_0^{-1}v s_0=v\) because \(v=t_0^{-1}vt_0\) in \(D_2\).
Thus all relators of \(J\) already hold, so the finite equations imply the whole edge presentation.
The larger group contains the same pencil and all the same central products, with unchanged nullities and injectivity of the complementary block.

### Consequences for the two tests

A failure in the chosen class passes to a finitely generated input when necessary by adjoining \(C\) to the finitely many group labels.
For the finitely presented class we simply start with the finitely presented input.
The pencil just constructed violates the finite-parameter test.
Its squares are positive matrices of fixed size supported in one finite set, and by (5) their nonzero nullities tend to zero along any sequence of distinct indicated cosines.
Conversely the rank assertion gives a lower bound \(1/l\) for each nonzero nullity.
For any Hermitian pencil with injective complementary block, Schur elimination gives a selfadjoint affiliated scalar minus \(\xi\).
Distinct real singular parameters give orthogonal spectral atoms of total trace at most one.
There can therefore be at most \(l\) of them.
This proves both equivalences.

## Inputs and limits

The [two-generator embedding](Yin_C_A0561_v1.md#decision-reviewed-linear-representations) is used for a fixed length of marking, with no requirement on the word problem.
For the finite presentation step I use the [auxiliary data of C746](Yin_C_A0746_v1.md#decision-reviewed-embedding) and the normal form and tree input at its [inspected scope](Yin_C_A0746_v1.md#sources-and-scope).
The modified central edge and the finite presentation after modification are checked here.
For the action criterion I checked the definitions in [Hull and Osin, arXiv v1, p. 3](../literature/pdf/HO16--arxiv-v1.pdf#page=3).
I use their two results at the [inspected scope](../audits/literature/HO16/Yin_U001.md#mixed-identities-and-simultaneous-substitution) without a new proof audit.
The [affiliated algebra conventions](../audits/literature/MSY23/Yin_U004.md#ambient-algebra-domains-and-foundational-inputs) include the use of closures for sums and products and polar decomposition in matrix amplifications.

The estimate (6) modifies a free-letter comparison developed for logarithms.
No determinant sign or lower bound is assumed.
The path argument carries the [torsion-free test of C246](Yin_C_A0246_v1.md#statement) to finite central characters with their own normalized traces.
The cyclic groups in (9) instead let the torsion bound increase and keep every coefficient of the final matrix fixed.
We have neither proved (1) nor obtained an input violating the rank assertion.
In particular the discrete nonintegral case in (3) for torsion-free \(Q\) at the determinant level has not been excluded or exhibited.

## Current assessment

[Selected decision](#decision-reviewed-small-nullities)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-16T12:48 |
| status | open |
| reason | The proposed comparisons require review of the two trace normalizations, simultaneous substitutions, the fixed matrix and the central extension constructions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statements](#statements) | The [fixed matrix](#one-fixed-matrix-on-two-generators) in (1)–(2), [twisted nullities](#on-one-twisted-group-algebra) in (3), and the [central extension tests](#a-prescribed-finite-central-subgroup) in (4)–(5), including the indicated coefficient, torsion and presentation conditions. |
| argument | [Two projections](#comparing-two-subspaces-with-free-letters) | Twisted words and compression (6)–(7). |
| argument | [Common input](#identification-of-a-single-input) | Product traces, injectivity and density for (8). |
| argument | [Cyclic permutation](#cyclic-permutation-of-finitely-many-copies) | Exact scaling, the group marking, (9) and the exponent contradiction. |
| argument | [Substitutions](#what-substitutions-can-do-in-a-single-group) | Moment matching, upper limit and closed residues. |
| argument | [Discrete example](#a-genuinely-twisted-discrete-example) | The action, nontrivial multiplier and index-four bound. |
| argument | [Characters](#passing-to-a-finite-central-character) | Trace normalization, lifts and equivalence. |
| argument | [Minor](#a-square-submatrix) | The maximal injective square and (10). |
| argument | [Products](#products-retaining-the-same-finite-subgroup) | Linear size, coefficient cost, torsion and the shift. |
| argument | [Level](#the-determinant-level) | Mixed identities, property (T) and finite images. |
| argument | [Atoms](#two-atoms-in-the-chosen-summand) | Affiliated elimination, free copies and endpoint masses. |
| argument | [Pencil](#the-path-spectrum-and-the-other-summands) | Weighted paths, linearization and the diffuse complementary summands. |
| argument | [Presentation](#retaining-the-central-subgroup-in-a-finite-presentation) | Recursive description, enlarged HNN edge, embedding and torsion-free quotient. |
| argument | [Consequences](#consequences-for-the-two-tests) | Exact class of each equivalence and the finite parameter bound. |
| dependency | [C561](Yin_C_A0561_v1.md#statement) | Embedding with fixed words, preservation of the least common multiple and of finite presentability, and trivial linear images. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#the-two-operations) | The graph assertion for a bouquet with trivial vertex and edge groups. |
| dependency | [C765 level](Yin_C_A0765_v1.md#one-determinant-level-with-the-compression) | The cyclic groups, central order, torsion-free quotient, geometry, property (T) and the compression over a finite field. |
| dependency | [C765 independence](Yin_C_A0765_v1.md#independence-in-the-free-kernel) | A subgroup with infinitely many independent rational abelianization classes. |
| dependency | [C746 construction](Yin_C_A0746_v1.md#reaching-finite-generation-and-finite-presentation) | The auxiliary finitely presented group, subgroup, two copies and homomorphism for a finitely generated recursive input. |
| dependency | [DW13](../literature/pdf/DW13--arxiv-v3.pdf#page=22) | Normal form, embedding of vertex groups and tree actions without inversions on pp. 22–27, at the scope in C746. |
| dependency | [HO16](../audits/literature/HO16/Yin_U001.md#mixed-identities-and-simultaneous-substitution) | Proposition 5.3 on simultaneous avoidance and Corollary 5.10 with trivial finite radical. |
| dependency | [CK14](../audits/literature/CK14/Yin_U001.md#ck14-u001) | Trace of the intersection of two freely independent projections in a faithful tracial von Neumann algebra. |
| dependency | [MSY23](../audits/literature/MSY23/Yin_U004.md#ambient-algebra-domains-and-foundational-inputs) | Actual affiliated algebra, amplified operators, partial inverses and support traces. |
| support | [Luc22](../audits/literature/Luc22/Yin_U001.md#luc22-von-neumann-dimension) | Projection dimension and summed trace, with left convolution used here. |
| support | [HO16 definition](../literature/pdf/HO16--arxiv-v1.pdf#page=3) | Acylindrical action and acylindrical hyperbolicity. |
| support | [C773](Yin_C_A0773_v1.md#a-lower-norm-estimate-using-free-letters) | Initial word projections in the one-sided estimate, reworked in (6). |
| support | [C246](Yin_C_A0246_v1.md#constructing-two-endpoint-atoms-in-one-inverse-layer) | Earlier endpoint and path argument for torsion-free groups, adapted in the selected summand. |
| support | [C129](Yin_C_A0129_v1.md#a-positive-matrix-over-the-original-group-ring) | The algebraic block operations realizing finite expressions with actual inverses. |

### Decision reviewed-small-nullities

| Field | Value |
| --- | --- |
| date | 2026-12-16T13:01 |
| status | proved |
| reason | The cyclic permutation gives the exact trace factor for one matrix in all powers. The substitution argument uses only the normalized trace of a single character, and the central product keeps this normalization while the full trace retains the factor from the order of the center. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statements](#statements) | The [fixed matrix](#one-fixed-matrix-on-two-generators) in (1)–(2), [twisted nullities](#on-one-twisted-group-algebra) in (3), and the [central extension tests](#a-prescribed-finite-central-subgroup) in (4)–(5), including the indicated coefficient, torsion and presentation conditions. |
| argument | [Two projections](#comparing-two-subspaces-with-free-letters) | Twisted words and compression (6)–(7). |
| argument | [Common input](#identification-of-a-single-input) | Product traces, injectivity and density for (8). |
| argument | [Cyclic permutation](#cyclic-permutation-of-finitely-many-copies) | Exact scaling, the group marking, (9) and the exponent contradiction. |
| argument | [Substitutions](#what-substitutions-can-do-in-a-single-group) | Moment matching, upper limit and closed residues. |
| argument | [Discrete example](#a-genuinely-twisted-discrete-example) | The action, nontrivial multiplier and index-four bound. |
| argument | [Characters](#passing-to-a-finite-central-character) | Trace normalization, lifts and equivalence. |
| argument | [Minor](#a-square-submatrix) | The maximal injective square and (10). |
| argument | [Products](#products-retaining-the-same-finite-subgroup) | Linear size, coefficient cost, torsion and the shift. |
| argument | [Level](#the-determinant-level) | Mixed identities, property (T) and finite images. |
| argument | [Atoms](#two-atoms-in-the-chosen-summand) | Affiliated elimination, free copies and endpoint masses. |
| argument | [Pencil](#the-path-spectrum-and-the-other-summands) | Weighted paths, linearization and the diffuse complementary summands. |
| argument | [Presentation](#retaining-the-central-subgroup-in-a-finite-presentation) | Recursive description, enlarged HNN edge, embedding and torsion-free quotient. |
| argument | [Consequences](#consequences-for-the-two-tests) | Exact class of each equivalence and the finite parameter bound. |
| dependency | [C561](Yin_C_A0561_v1.md#statement) | Embedding with fixed words, preservation of the least common multiple and of finite presentability, and trivial linear images. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#the-two-operations) | The graph assertion for a bouquet with trivial vertex and edge groups. |
| dependency | [C765 level](Yin_C_A0765_v1.md#one-determinant-level-with-the-compression) | The cyclic groups, central order, torsion-free quotient, geometry, property (T) and the compression over a finite field. |
| dependency | [C765 independence](Yin_C_A0765_v1.md#independence-in-the-free-kernel) | A subgroup with infinitely many independent rational abelianization classes. |
| dependency | [C746 construction](Yin_C_A0746_v1.md#reaching-finite-generation-and-finite-presentation) | The auxiliary finitely presented group, subgroup, two copies and homomorphism for a finitely generated recursive input. |
| dependency | [DW13](../literature/pdf/DW13--arxiv-v3.pdf#page=22) | Normal form, embedding of vertex groups and tree actions without inversions on pp. 22–27, at the scope in C746. |
| dependency | [HO16](../audits/literature/HO16/Yin_U001.md#mixed-identities-and-simultaneous-substitution) | Proposition 5.3 on simultaneous avoidance and Corollary 5.10 with trivial finite radical. |
| dependency | [CK14](../audits/literature/CK14/Yin_U001.md#ck14-u001) | Trace of the intersection of two freely independent projections in a faithful tracial von Neumann algebra. |
| dependency | [MSY23](../audits/literature/MSY23/Yin_U004.md#ambient-algebra-domains-and-foundational-inputs) | Actual affiliated algebra, amplified operators, partial inverses and support traces. |
| support | [Luc22](../audits/literature/Luc22/Yin_U001.md#luc22-von-neumann-dimension) | Projection dimension and summed trace, with left convolution used here. |
| support | [HO16 definition](../literature/pdf/HO16--arxiv-v1.pdf#page=3) | Acylindrical action and acylindrical hyperbolicity. |
| support | [C773](Yin_C_A0773_v1.md#a-lower-norm-estimate-using-free-letters) | Initial word projections in the one-sided estimate, reworked in (6). |
| support | [C246](Yin_C_A0246_v1.md#constructing-two-endpoint-atoms-in-one-inverse-layer) | Earlier endpoint and path argument for torsion-free groups, adapted in the selected summand. |
| support | [C129](Yin_C_A0129_v1.md#a-positive-matrix-over-the-original-group-ring) | The algebraic block operations realizing finite expressions with actual inverses. |
| review | [R733](../audits/reviews/Yin_R_A0733_v1.md#finding) | Independent review of the free letters, cyclic construction, substitutions, discrete example, character products, path spectrum and finite presentations. |
