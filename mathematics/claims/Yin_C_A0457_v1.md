---
author: Yin
---

# Integer kernel dimensions with denominators in a subgroup

This argument for [A0001](../tasks/Yin_T_A0001_v1.md#contract) was developed for Yin by the delegated research agent on 13 December 2026 UTC.
The [finite-support calculation in C400](Yin_C_A0400_v1.md#recovering-the-bounded-coefficients-of-a-kernel) uses a direct factor and assumes torsion-freeness of the factor carrying the finite support.
Here the subgroup carrying the denominators can be central in a nonsplit extension with arbitrary quotient.
The argument must account for classes of nonidentity elements of finite order in that quotient.

The main extension is [integer trace for unipotent conjugation](#unipotent-conjugation-without-a-restriction-on-the-quotient).
The coefficient subgroup is free abelian of finite rank, the quotient is arbitrary and the shear parameters can be unbounded.
For [actions that become triangular after restriction](#a-comparison-using-the-action-on-the-successive-quotients) there is a finite collection of matrix tests on the quotient.
The [augmentation argument](#removing-the-index-when-the-denominator-survives-augmentation) dispenses with the tests when a common denominator survives at the trivial character.
The [zero-product application](#a-restriction-on-actual-zero-products) recovers a normal lattice from a condition on the support of \(a^*a+bb^*\).
The last two sections treat [non-normal subgroups](#removing-denominators-outside-a-subgroup) and [the scope of the free flag argument](#what-integrality-on-projectives-and-free-flags-alone-permit).

## Statement

Let \(G\) be torsion-free and let \(H\le G\) be abelian.
For an orthogonal projection \(P\) of finite matrix size in the group von Neumann algebra assume \(Ps\) is over \(\mathbb CG\) for some nonzero \(s\in\mathbb CH\).
For a group-ring matrix kernel this is equivalent to finite support of \(P\) modulo \(H\), as specified in (1).
The main conclusion (2) is that the unnormalized kernel trace is an integer under each of the following hypotheses.

* The subgroup is [central](#a-central-subgroup-with-arbitrary-quotient) or is [normal with either of the two indicated small actions](#noncentral-normal-abelian-subgroups).
* It is normal and free abelian of finite rank with action (6), or with the [triangular action (13)](#triangular-actions-with-signs-and-finite-index-restrictions) and the lift condition (14).
* It has the filtration of (15) and a denominator surviving [the specified character test](#removing-the-index-when-the-denominator-survives-augmentation).
* The projection meets the [support condition outside a virtually abelian subgroup](#removing-denominators-outside-a-subgroup), including the case of malnormal \(H\).

For (15) without the character test, the [comparison with a graded map](#a-comparison-using-the-action-on-the-successive-quotients) gives the denominator tests (17) and (18), including a finite bound on the degrees tested.
The [conclusions for zero products](#a-restriction-on-actual-zero-products) and the [ring example](#what-integrality-on-projectives-and-free-flags-alone-permit) have the hypotheses and scope in those sections.
These statements do not assume that an arbitrary matrix kernel has the support in (1).

## Argument

### Detecting denominators from the actual kernel

Let \(G\) be a torsion-free discrete group, \(H\le G\) abelian, \(A=\mathbb CG\), \(B=\mathbb CH\), \(K=\operatorname{Frac}B\), and \(U=L^0(\mathcal N(G))\) for the left regular representation.
Every nonzero element of \(B\) is a unit in \(U\).
In fact its support generates a free abelian subgroup of finite rank, and the zero set on the corresponding torus of a nonzero Laurent polynomial has measure zero, by induction on the number of variables and Fubini's theorem.
The decomposition into right cosets gives the assertion on \(\ell^2(G)\).
All inverses and products in \(U\) are affiliated inverses and products.
Use the unnormalized matrix trace \(\operatorname{Tr}_n\) and the canonical group trace \(\tau_G\).

Let \(X\in M_{m,n}(A)\) and let \(P\in M_n(\mathcal N(G))\) be the orthogonal projection onto \(\ker X\).
Then
\[
 \operatorname{supp}P\subseteq\bigcup_{g\in S} gH\quad
      \text{for some finite }S\subset G
 \quad\Longleftrightarrow\quad
 Ps\in M_n(A)\quad\text{for some }0\ne s\in B.                     \tag{1}
\]
The support is the union of the Fourier supports of the entries.
One can use a left denominator as well, by taking adjoints.
Here and below a scalar multiplying a matrix acts on every coordinate.

For the forward implication take a finite set \(S\) of distinct left coset representatives as on the left of (1), including the identity.
Compress the inputs to these cosets and keep all output cosets meeting \((\operatorname{supp} X)S\).
With the coordinates \(h\mapsto gh\) on each coset, the resulting matrix \(X_S\) has entries in \(B\).
Indeed a term \(v\) taking \(gH\) to \(wH\) acts by \(w^{-1}vg\in H\) in these coordinates.
The orthogonal projection onto \(\ker X_S\) has entries in \(K\).
To see this, choose a matrix \(V\) of basis columns of the kernel over \(K\), clearing denominators into \(B\).
Over the finitely generated subgroup of \(H\) generated by the supports of \(X_S,V\), nonzero minors stay nonzero almost everywhere on the torus.
The kernel projection is therefore \(V(V^*V)^{-1}V^*\), with the zero projection used for an empty basis.
This formula applies over \(H\) by the same coset decomposition.
For each coordinate vector supported at the identity, its full projection by \(P\) already belongs to the compressed kernel by the support assumption.
The difference between that vector and its projection is orthogonal to the compressed kernel.
Thus the columns for the identity coset recover all the coefficients of \(P\) on these cosets.
Equivalently each entry of \(P\) is a sum \(\sum_{g\in S}g f_g\) with \(f_g\in K\cap\mathcal N(H)\).
Equality on the vector at the identity gives equality of the convolution operators.
Taking a common denominator proves the assertion.

Conversely write \(Ps=\sum_{g\in S}g a_g\) with \(a_g\) matrices over \(B\).
The coefficient matrix of \(P\) on any coset \(gH\) is the subgroup expectation of \(g^{-1}P\), entrywise.
Right multiplication by \(s\) multiplies that matrix by \(s\), by the Fourier coefficient formula.
It therefore vanishes on the other cosets, and on \(gH\) for \(g\in S\) it equals \(a_g s^{-1}\).
This direction applies to every bounded matrix satisfying the denominator condition.

The kernel hypothesis in the forward implication is essential.
For \(G=H=\mathbb Z\), multiplication by the indicator of a semicircle in the Fourier representation is a projection of trace \(1/2\) supported on one \(H\)-coset.
It cannot agree almost everywhere with a rational function, since the latter would vanish on a set of positive measure and hence identically.
The single inverse in [C248 v3, equation (9)](Yin_C_A0248_v3.md#signed-selfadjoint-scalars-and-a-single-inverse) occurs between two group-ring factors.
That formula by itself gives no denominator as in (1).

Conversely (1) can hold even for a kernel projection with no absolutely summable Fourier expansion.
Take \(H=\mathbb Z^2=\langle x,y\rangle\) inside a group \(G\), and \(g\) normalizing \(H\).
Put \(v=(1-x,1-y)^{\mathsf T}\), \(W=\operatorname{diag}(1,g)\) and \(X=(1-y,\,-(1-x))W^*\).
The kernel projection is \(Wv(v^*v)^{-1}v^*W^*\) by the two-variable torus calculation.
Writing \(d=v^*v\), a right denominator is \(d(g d g^{-1})\) in \(\mathbb CH\).
The first diagonal entry is \(|1-x|^2/(|1-x|^2+|1-y|^2)\).
It has no continuous representative because approaching the trivial character along the two coordinate axes gives different limits.
On the punctured torus any such representative would agree everywhere with the displayed continuous function by full support of Haar measure.
Absolute summability would give a continuous representative by uniform convergence.
In particular no denominator with nonzero augmentation works here.
The example also works for \(G=H\rtimes\langle g\rangle\) with \(gxg^{-1}=x,\ gyg^{-1}=xy\), so infinite action is allowed.

### A central subgroup with arbitrary quotient

Suppose \(H\le Z(G)\).
For **every** orthogonal projection \(P\in M_n(\mathcal N(G))\) with the right-hand condition in (1),
\[
                    (\operatorname{Tr}_n\otimes\tau_G)P
                                   \in\{0,\ldots,n\}.               \tag{2}
\]
In particular (2) holds for every actual kernel as on the left of (1).
We impose no splitting condition on \(G\to G/H\), no restriction on the orders in the quotient and no finite generation condition on the original groups.

For this assertion shrink \(H\) to the subgroup generated by the support of \(s\), and \(G\) to the subgroup generated by this subgroup and the support of \(Ps\).
The affiliated expression \((Ps)s^{-1}\) belongs to this subgroup algebra of affiliated operators, and restriction preserves the projection identities and trace by the right coset decomposition.
Write \(H=\mathbb Z^r\) multiplicatively, \(K=\mathbb C(z_1,\ldots,z_r)\), and let \(Q=G/H\).
Choose lifts \(u_q\) of \(q\in Q\) with \(u_1=1\).
They multiply according to
\[
               u_xu_y=c(x,y)u_{xy},\qquad c(x,y)\in H .
\]
The coefficients in \(K\) commute with the lifts.
Their finite sums with these lifts have unique coefficients, as is seen by clearing a common denominator.
Thus \(P=\sum_q P_q u_q\) with finitely many coefficient matrices over \(K\) is an idempotent in this twisted group algebra.

#### The finite-order classes

For a conjugacy class \(C\) of elements of order \(d<\infty\) in \(Q\), fix \(q_0\in C\), \(g=u_{q_0}\) and \(z=g^d\in H\).
For \(q\in C\) take as its lift \(v_q\) any conjugate of \(g\) over \(q\).
It is unique, since two such lifts differ by some \(b\in H\) and have the same \(d\)-th power, giving \(b^d=1\).
In particular conjugation takes these lifts into one another.
Define
\[
         f_C=\sum_{q\in C}\operatorname{Tr}_n(P_q)\,u_q v_q^{-1}
                       \ \in K .                                  \tag{3}
\]
The functional on matrices defined by this formula is cyclic.
For two monomial terms, the two ordered products have conjugate group labels and the same trace on the matrix product of their central coefficients.
The ratio to the chosen lift agrees by uniqueness.

We claim \(f_{\{1\}}\) is a complex constant and \(f_C=0\) for \(d>1\).
It suffices to treat the finitely many classes meeting the support.
We use the cyclic word reduction of [C383, equation (3)](Yin_C_A0383_v1.md#exact-classical-input-and-scalar-reduction), here with a prime power on the finite-order quotient labels.
We need no linearity assumption on \(G\) and no hypothesis separating powers of conjugacy classes in \(G\).

For a contradiction suppose one of the asserted vanishings fails, or the identity coefficient is nonconstant.
Reduce the finite data to characteristic \(p\) for a prime avoiding the orders of all finite-order labels in the support.
The Laurent variables remain indeterminates.
The reduction can be chosen to keep all denominators nonzero, the chosen nonzero function nonzero, and in the nonconstant case the numerator and denominator nonproportional.
Indeed take the finitely generated subring of \(\mathbb C\) containing all scalar coefficients and the inverses of one nonzero coefficient for each required nonvanishing, using a nonzero two-by-two minor of the vectors of coefficients to preserve nonproportionality.
As in the cited reduction, pass to a maximal ideal of the algebra generated over \(\mathbb Q\) to obtain values in a number field by Zariski's lemma.
These finitely many values lie in its ring of integers with a single ordinary integer inverted.
Reduction at a prime above any \(p\) outside that integer and the excluded orders preserves the required units.
All the polynomial identities obtained by clearing denominators persist.

Choose \(N=p^l>1\) congruent to one modulo all of those finite orders.
Use bars for the images over the rational function field in characteristic \(p\).
Apply (3) to \(\bar P=\bar P^N\), expanding in matrix entries as closed paths with one quotient label at each step.
Cyclic rotation preserves each contribution by cyclicity, and the size of every nonconstant orbit is a positive power of \(p\) greater than one.
The fixed words use one diagonal entry and one label throughout.
An infinite-order label cannot give a finite-order power, and a finite-order label from the support has \(N\)-th power equal to itself in \(Q\).
For \(q\in C\) we have \(v_q^N=z^{(N-1)/d}v_q\).
The Frobenius identity on the coefficients therefore gives
\[
                       \bar f_C=z^{(N-1)/d}\bar f_C^{\,N}.         \tag{4}
\]
For \(C=\{1\}\) this makes \(\bar f_C\) constant, since a nonzero rational function of finite multiplicative order is constant by unique factorization.
For \(d>1\) write \(z=\prod_i z_i^{a_i}\).
If \(\bar f_C\ne0\), the order at \(z_i=0\) in (4) gives
\[
                  \operatorname{ord}_{z_i=0}\bar f_C=-a_i/d
                         \qquad(1\le i\le r).
\]
Hence \(z=b^d\) for some \(b\in H\).
Then \(gb^{-1}\) has \(d\)-th power one in the torsion-free group \(G\), contradicting that \(q_0\) has order \(d>1\).
Both cases contradict the chosen reduction, proving the claim.
For comparison, in \(G=H\times C_d\) with \(H\) infinite cyclic and \(d>1\), the average on \(C_d\) has trace \(1/d\).
All its lifts chosen inside \(C_d\) have power one, and (4) allows the nonzero class sums.
This identifies where torsion-freeness of the original group enters.

#### Specialization at the trivial character

The entries of every \(P_q\) have absolute value at most one almost everywhere on the torus by the expectation formula in (1).
They are rational functions with a common nonzero Laurent denominator.
Choose unitary characters tending to the trivial character outside the zero set of that denominator, where all coefficient bounds and the idempotent and adjoint identities hold.
This is possible since every nonempty open subset has positive Haar measure.
Pass to a subsequence so that the finitely many coefficient matrices have simultaneous limits.
The multiplication factors \(c(x,y)\) and the monomial factors in the adjoint rule tend to one.
The resulting finite matrix \(E\) over \(\mathbb CQ\) is an orthogonal projection.
By (3), the class sums of its diagonal trace vanish at all nonidentity finite-order classes.
The trace at the identity equals the constant \(f_{\{1\}}\), also equal to \((\operatorname{Tr}_n\otimes\tau_G)P\) by taking the Haar integral.

For all infinite-order classes the class sums of \(E\) vanish by [OpenAI, Theorem 1.1, 24 September 2026, p. 3](../literature/pdf/Ope26g.pdf#page=3), using the [source unit](../audits/literature/Ope26g/Yin_U001.md#ope26g-u001) and [independent verification of its support theorem](../audits/reviews/Yin_R_A0308_v1.md#support-theorem).
This step applies the theorem to the ordinary group algebra of the quotient, where torsion is allowed.
Summing the finitely many class contributions now gives
\[
              (\operatorname{Tr}_n\otimes\tau_G)P
                      =\operatorname{Tr}_n(\varepsilon_Q E)
                      =\operatorname{rank}_{\mathbb C}(\varepsilon_Q E).
\]
Here \(\varepsilon_Q\) is ordinary augmentation and its matrix image is idempotent.
This proves (2).
The same calculation identifies the trace with the rank for every subsequential limit of the indicated kind.

### Noncentral normal abelian subgroups

Let \(H\) be normal abelian, \(Q=G/H\), and let \(F\) be the image of the conjugation action on \(H\).
Conclusion (2) holds for the projections with a denominator in (1) under either of the following assumptions.

* The group \(F\) has at most two elements.
* The group \(F\) is a finite elementary abelian \(2\)-group and \(Q\) is torsion-free.

The extensions can again be nonsplit.
In the first case we can take \(H\) finitely generated in the proof.
Choose a finitely generated \(G\)-invariant subgroup \(H_0\le H\) containing the supports of the denominator and the numerators in the expansion from (1), by taking their finitely many \(F\)-translates.
The new quotient \(G/H_0\) could have torsion.
In the second case, if \(H\) is not finitely generated we instead keep \(Q\) unchanged and use the simultaneous specialization described below.
In the first case we can simply use \(H_0\) as the new normal subgroup, since no hypothesis on its quotient is needed and the action image still has order at most two.

#### Restriction and specialization

Put \(L=C_G(H)\) and \(d_0=[G:L]=|F|\).
Choose representatives \(w\) for the left cosets \(wL\), including the identity.
Replacing left convolution by its \(L\)-coset matrix gives a projection \(P^{L}\) of size \(nd_0\) over the central localization of \(\mathbb CL\) at \(\mathbb CH\setminus\{0\}\).
Indeed a term \(P_q u_q\) takes the \(wL\)-input to the \(w'L\)-output where \(u_q w\in w'L\).
Its coefficient is \(w'^{-1} P_q w'\) times \(w'^{-1}u_q w\), and \(w'\) normalizes \(H\).
The matrix is a projection by the unitary identification of the Hilbert spaces, and denominators can be cleared simultaneously.
In particular (3) for its identity class gives the constant
\[
        \sum_w w^{-1} \operatorname{Tr}_n(P_1)w
                   =d_0(\operatorname{Tr}_n\otimes\tau_G)P .       \tag{5}
\]
The equality follows by taking the Haar integral, which is invariant under the finite group of automorphisms.
Every nonidentity finite-order class of \(L/H\) has zero class sum in the sense of (3).
For infinitely generated \(H\), these same statements follow directly from the finite data in (3)–(4).
All rational functions, monomial factors in the finitely many idempotent equations and conjugating factors used in the finitely many class sums lie over a finitely generated free abelian subgroup.
If the lift power is not a \(d\)-th power in \(H\), it cannot become one in that subgroup.
The argument of (4) only needs the twisted multiplication identities for the finitely many products in the idempotent equation.
Equivalently, one can first enlarge that subgroup after \(N\) has been chosen to include all monomials used in the length-\(N\) expansion.
In this last argument scalar reduction can be fixed independently of the monomials.

To specialize one cyclic direction, let \(T\) be a primitive infinite cyclic subgroup of a finitely generated free abelian normal subgroup, preserved by conjugation.
In an adapted basis use \(t\) for its generator.
Each bounded rational coefficient has no pole along \(t=1\).
Otherwise, after canceling powers of \(t-1\), on an open set of values of the other unitary variables its absolute value would be unbounded as \(t\to1\), contrary to the almost everywhere bound.
Setting \(t=1\) thus gives a rational coefficient on the quotient.
It preserves the bound by continuity wherever the specialized denominator is nonzero.
The specialization commutes with the involution and the group action, since the divisor \(t=1\) is invariant.
It therefore gives a projection over the corresponding twisted group algebra with quotient labels still in \(Q\).
The cocycle factors are mapped by the same quotient on the coefficient group.
This construction works even if the group after quotienting by \(T\) has torsion.

An action by a finite elementary abelian \(2\)-group has a full invariant rational flag, by simultaneous diagonalization of the commuting involutions over \(\mathbb Q\).
Intersecting the flag with the lattice gives successive primitive cyclic subgroups.
For infinitely generated \(H\) it suffices to specialize the finite data in the twisted multiplication equations, adjoint equations and (5).
Include all the monomial factors and all numerator and denominator supports in one finitely generated \(F\)-invariant subgroup.
The coefficient bounds hold on its torus by restriction of Haar measure, or by the coset decomposition of its regular representation.
Apply the successive cyclic specializations to this subgroup, sending all the selected monomials to one.
The sum in (5) now consists of \(d_0\) equal terms because the specialization is equivariant.
Consequently the finite projection \(E\) over \(\mathbb CQ\) obtained in this way has regular trace equal to the original trace of \(P\).
For torsion-free \(Q\) this proves (2) by [the ordinary Bass trace calculation](../audits/literature/Ope26g/Yin_U001.md#ope26g-u001).

#### An involution with torsion allowed in the quotient

Assume now \(F\) has order two, denote the involution by \(\sigma\), and take \(H\) finitely generated as allowed above.
Write \(H\) additively in this paragraph.
Set \(H_- = H\cap\ker(1+\sigma)\) inside \(H\otimes_{\mathbb Z}\mathbb Q\).
It is a primitive sublattice and \(\sigma\) acts trivially on \(H/H_-\), since \((\sigma-1)H\subseteq H_-\).
Specialize the cyclic directions of \(H_-\) first.
The resulting projection is over the central localization for \(G/H_-\) with central subgroup \(H/H_-\) and quotient \(Q\).

For any \(q\in Q\setminus (L/H)\) of finite order \(d\), there is no lift of order \(d\) in \(G/H_-\).
In multiplicative notation such a lift would come from \(g\in G\) with \(g^d\in H_-\).
Conjugation by \(g\) both fixes and inverts \(g^d\), so \(g^d=1\), which is impossible.
Thus the lifting obstruction at the end of (4) applies to these classes in \(Q\).
It only requires that no lift of the indicated order exists for the particular class.
Their class sums vanish over the remaining central field, and stay zero after specializing the remaining directions as well.

For a finite-order class \(C\ne\{1\}\) contained in \(L/H\), use the original restriction \(P^L\).
Its class sums vanish for every \(L/H\)-conjugacy class inside \(C\) by (3)–(4).
Specialization sends the ratios of lifts in (3) to one.
Summing on \(C\) thus gives zero for the ordinary class sum of the specialized restriction.
By the coset formula above this sum equals \(d_0\) times the ordinary class sum of \(E\) on \(C\).
Indeed each term on \(C\) contributes once on each diagonal coset block, with conjugate label in \(C\) and unchanged specialized coefficient.
No other label contributes.
Hence every nonidentity finite-order class of \(E\) has zero sum.
Apply the ordinary Bass support theorem to the remaining infinite-order classes and then augmentation, as in (2).

### Unipotent conjugation without a restriction on the quotient

Let \(H\lhd G\) be free abelian of finite rank \(r\), with a basis \(x_1,\ldots,x_r\) such that each conjugation acts by
\[
           x_i\longmapsto x_i\prod_{j<i} x_j^{a_{ji}},
                       \qquad a_{ji}\in\mathbb Z.                  \tag{6}
\]
Then (2) holds for every orthogonal projection with a denominator in (1), in particular for every group-ring kernel projection with finite support modulo \(H\).
The image of the action can be infinite.
The quotient \(Q=G/H\) can have torsion and the extension need not split.
No soficity or rank theorem for the quotient is used.

The problem in applying (4) is that rotating a word can now act on its coefficient by a monomial transformation.
We first treat the resulting congruences modulo differences of rational functions.
Then we verify that the integral of a bounded representative is unchanged in the required passage to the quotient by \(x_1\).
The individual functions in a difference representation need not be integrable.

#### Rational functions modulo differences

For an algebraically closed field \(k\) put \(K_r(k)=k(x_1,\ldots,x_r)\).
Let \(\Gamma\) be any group of monomial automorphisms as in (6).
Write \([f]\) for the class in the additive quotient
\[
            K_r(k)_\Gamma
             =K_r(k)\big/\sum_{\gamma\in\Gamma}(\gamma-1)K_r(k).
\]
Write \(M=\mathbb Z^r\) for the exponent lattice.
A finite-order translation of the torus acts on its rational functions by \(x^a\mapsto \eta(a)x^a\), where \(\eta\) is a character of \(M\) with finite image.
Over \(\mathbb C\) allow the larger group \(\Gamma^+\) generated by \(\Gamma\) and these translations for characters trivial on the fixed lattice \(M^\Gamma\).

We need the following implication for each fixed \(f\in K_r(\mathbb C)\).
There is a finitely generated coefficient ring inside \(\mathbb C\), including finitely many necessary inverses, such that upon any specialization of this ring to an algebraically closed field \(k\),
\[
        [\bar f]=0\text{ in }K_r(k)_\Gamma
                 \quad\Longrightarrow\quad
        [f]=0\text{ in }K_r(\mathbb C)_{\Gamma^+}.                 \tag{7}
\]
The matrices of integer exponents in \(\Gamma\) are kept unchanged.
Only scalar coefficients are reduced.
The extra translations will remove Laurent terms at intermediate steps.
The proof uses partial fractions grouped by orbits, as in the one-variable scalar \(q\)-shift comparison in [Chen and Singer, equation (3), Definition 2.5 and Proposition 2.7, pp. 326–327](../literature/pdf/CS14--author.pdf#page=8).
We prove the required assertions for the varying monomial multipliers in (6) directly.

We prove (7) by induction on \(r\).
If the action is trivial, it suffices to preserve a nonzero coefficient in a numerator when \(f\ne0\), and a nonzero denominator.
This includes \(r=0\).
Otherwise choose a basis satisfying (6) in which the first vectors span the whole fixed lattice.
Indeed \(M^\Gamma\) is saturated, and the images of the original rational flag in the quotient by its span give a complete flag after repetitions are deleted.
Its successive one-dimensional actions are trivial.
Intersect with the quotient lattice and lift an adapted basis to \(M\).
In particular \(M^\Gamma\) lies in the span \(M'\) of the first \(r-1\) basis vectors.

Write \(u=x_r\), \(L=K_{r-1}(k)\) and \(\gamma u=\lambda_\gamma u\), with \(\lambda_\gamma\) a monomial in the earlier variables.
Partial fractions over \(L\) give the direct sum of the spaces \(L u^j\), \(j\in\mathbb Z\), and
\[
               V(P,m)=\{a(u)/P(u)^m:\deg_u a< b\},                \tag{8}
\]
where \(P\in L[u]\) is monic irreducible of degree \(b\) with \(P(0)\ne0\), and \(m>0\).
The Laurent spaces are invariant and \(\Gamma\) permutes the spaces (8) for each \(m\), taking \(P\) to \(\lambda_\gamma^{-b}\gamma P\).
In a direct sum over one orbit the coinvariants identify with those of one summand under its stabilizer.
Indeed transport the finitely many components to that summand and add them modulo stabilizer differences.
Changing a transporter changes the result by a stabilizer difference, and inclusion of the summand induces the inverse.

We can keep this decomposition, the orbits meeting the given support and their stabilizers under scalar reduction.
For each of the finitely many \(P\) involved over \(\mathbb C\), take a primitive irreducible Laurent representative in all variables, using unique factorization and clearing the leading coefficient.
After a monomial shift this is an irreducible polynomial with no coordinate factor.
Require its support and irreducibility to persist.
The latter is a finite condition on scalar reduction.
Indeed a nontrivial factorization uses two polynomials of positive degree at most the total degree, with a choice of a nonzero positive-degree coefficient in each.
For each such choice introduce inverses for these coefficients.
The polynomial system for the factorization has no complex solution, so one is a polynomial combination of the equations by the [weak Nullstellensatz](../audits/literature/The26b/Yin_U002.md#residue-fields-of-finite-type-algebras).
Include all coefficients in these finite certificates in the coefficient ring.
The same irreducibility then holds over \(k\).

Two Laurent representatives correspond to the same monic polynomial orbit exactly when a monomial action takes one into an associate of the other, allowing a monomial shift and scalar.
Indeed the action preserves the degree width in \(u\) and preserves Laurent irreducibility, so equality after passing to \(L[u^{\pm1}]\) is tested by these associates.
For any specified permutation between the two finite supports, the conditions on the exponent matrices and the monomial shift are independent of the scalar field.
Whether the scalar coefficients are proportional for this permutation is preserved by keeping the entries and the nonzero minors in these finitely many tests nonzero.
This works for all group elements at once, including the stabilizer test of a representative with itself.
Keep also the finitely many denominators in the partial fraction and transport identities nonzero.
Thus, after these choices, the reduced decomposition can be tested using the original orbit representatives and transporters.

All terms in \(Lu^j\) with \(j\ne0\) over \(\mathbb C\) already vanish modulo \(\Gamma^+\).
Choose a root of unity \(\xi\) with \(\xi^j\ne1\) and rotate \(u\) alone by \(\xi\).
This translation fixes \(M^\Gamma\).
For \(j=0\) apply induction to the action on \(M'\).
Its fixed lattice is \(M^\Gamma\), so every allowed lower translation extends to one allowed upstairs.

For (8) transport the terms of a fixed orbit and order to \(P\), and let \(S\) be its stabilizer.
For \(\gamma\in S\), comparison of constant terms gives \(\gamma P(0)=\lambda_\gamma^b P(0)\).
The first Laurent monomial \(v\) of \(P(0)\), using lexicographic comparison of exponents starting at \(x_{r-1}\) and going down, satisfies
\[
                           \gamma v=\lambda_\gamma^b v .
\]
For a rational function use the ratio of the first monomials of numerator and denominator, ignoring scalar factors.
This is multiplicative and independent of presentation, and (6) preserves the order.
Use the larger lower lattice \(M''=b^{-1}M'\) and set \(z=v^{1/b}\), \(w=u/z\).
Then \(S\) fixes \(w\) and the coefficients of \(\widetilde P(w)=z^{-b}P(zw)\).
All transformations of the enlarged lower lattice remain of type (6).
For a transported component write
\[
        \sum_{j=0}^{b-1} a_j u^j/P(u)^m
                  =\sum_{j=0}^{b-1} (a_j z^{j-bm}) w^j/\widetilde P(w)^m .
\]
Projection onto the coefficient \(a_j z^{j-bm}\) is \(S\)-equivariant from (8) to the lower rational function field on \(M''\).
This identity holds also after reduction.
Hence vanishing of the reduced component modulo stabilizer differences implies vanishing of each such reduced coefficient modulo the ordinary action of \(S\) on the enlarged lower field.
Apply induction to these finitely many coefficients, adjoining its finite requirements to our coefficient ring.

To multiply back by \(w^j/\widetilde P(w)^m\), we must preserve this factor under the extra translations used by induction.
Every rational function on \(M''\) fixed by \(S\) belongs to the field of the fixed lattice \((M'')^S\).
Indeed, for a nonzero such function take a relatively prime Laurent numerator and denominator.
Each group element carries them to associates with the same unit factor by unique factorization.
All exponent differences in their combined support thus have finite orbits.
An exponent with a finite orbit under a unipotent matrix is fixed by it, since \(T^l-I=(T-I)(I+\cdots+T^{l-1})\) and the second factor is invertible over \(\mathbb Q\) for \(l\ge1\).
This applies separately to every group element.
Canceling a common monomial proves the assertion.
Consequently the extra translations fix the coefficients of \(\widetilde P\), and we extend them by fixing \(w\).
On the original variables these are finite-order translations trivial on \(M^\Gamma\), since that lattice lies in \((M'')^S\).

Finally project the enlarged rational function field back to the original one by keeping the zero coset of \(M''/M'\) in the monomial decomposition with \(u\) unchanged.
The monomial summands over the original field are independent by clearing denominators and comparing exponents.
They span since their sum is a finite-dimensional domain over the original field containing all the generators.
This projection commutes with the stabilizer and the indicated translations, which preserve the zero coset and permute the others.
The resulting expression in differences proves (7).
No algorithm for deciding subgroup membership or finding orbits is required here.

#### The prime-power congruence

Take the original basis in (6), \(r\ge1\).
In characteristic \(p\) let \(N=p^l>1\), let \(d\mid N-1\), and set \(z=x_1^a\) for some \(a\in\mathbb Z\).
For a fixed rational function \(f\) consider the relation
\[
                    [f]=[z^{(N-1)/d} f^N]
                               \quad\text{in }K_r(k)_\Gamma .      \tag{9}
\]
The two cases we use are \(a=0\) and \(d\nmid a\).
For \(a=0\), (9) implies that \([f]\) is the class of a scalar, obtained by successively taking the coefficient of \(u^0\) in the Laurent part of each partial fraction decomposition starting with \(u=x_r\).
For \(d\nmid a\), (9) implies \([f]=0\).
Here \(p\) is taken larger than the degrees of the irreducible polynomials in the finitely many decompositions of \(f\) and its successive Laurent constant coefficients.
For reductions of a fixed rational function in characteristic zero, the decompositions and degree bounds can be fixed before choosing \(p\), by the argument for (7).

For \(r=1\) the action is trivial and the assertion follows from the one-variable calculation in (4), now with the variable \(x_1\).
For \(r>1\) use the decomposition (8) with \(u=x_r\), and put \(b_0=z^{(N-1)/d}\in L\).
The transformation \(f\mapsto b_0 f^N\) is additive and commutes with the action, since every group element fixes \(x_1\).
It takes a Laurent term of degree \(j\) to one of degree \(Nj\) and takes proper fractions having only nonzero finite poles to fractions of the same kind.
Hence (9) forces the classes at all nonzero Laurent degrees to vanish.
Otherwise consider a degree of least positive absolute value with nonzero class, which cannot come from an earlier nonzero class.

Suppose some proper component has nonzero class and let \(m\) be the largest such order.
Terms of zero class can be discarded before taking powers by equivariance.
At a representative \(P\) of an orbit with nonzero class at this order, transport all its order-\(m\) terms to \(P\) before taking the power.
Only that component contributes to the order \(mN\) in this orbit.
Indeed powering terms from a smaller order gives order at most \((m-1)N\), and powers do not change the underlying irreducible denominator.
For the transported numerator, passage from order \(m\) to order \(mN\) sends its residue \(a'\) in the field \(E=L[u]/(P)\) to
\[
                                  b_0 (a')^N .                    \tag{10}
\]
This follows by dividing the powered numerator by \(P\) and retaining the remainder at the highest order.
The action of the stabilizer on these residues at order \(m\) is \(a'\mapsto\lambda_\gamma^{-bm}\gamma(a')\), where \(b=\deg_u P\) and \(\gamma\) on the field is induced by \(u\mapsto\lambda_\gamma u\).

Map (10) is injective on the additive coinvariants for the respective stabilizer actions at orders \(m\) and \(mN\).
First remove the invertible invariant multiplier \(b_0\).
The monomials \(\prod_{i<r}x_i^{e_i}\) with \(0\le e_i<N\) form a basis for \(L\) over \(L^N\), by separating exponent classes and using perfection of \(k\).
They form a basis also for \(E\) over \(E^N\).
Indeed \(E/L\) is separable since \(b<p\).
The extension \(E/E^N L\) is then both separable and purely inseparable, so \(E=E^N L\).
The degrees agree by the tower law and \([E^N:L^N]=[E:L]\).
The stabilizer permutes the corresponding exponent classes modulo \(N\) and preserves the zero class, because it acts on the lower lattice by integral automorphisms.
Thus projection onto \(E^N\) followed by the unique \(N\)-th root is an additive left inverse to powering, intertwining the two actions.
The multipliers intertwine because \(\lambda_\gamma^{-bmN}=(\lambda_\gamma^{-bm})^N\).
This proves the injectivity after passing to coinvariants.
The class at order \(mN\) on the right of (9) is consequently nonzero, contradicting maximality of \(m\).
All proper classes vanish.
The remaining degree-zero term satisfies (9) in one fewer variable, proving the assertion by induction.

#### Averaging a bounded sum of rational differences

Suppose \(f\in K_r(\mathbb C)\) is essentially bounded on the unit torus and \([f]=0\) modulo \(\Gamma^+\).
Then
\[
         \int_{\mathbb T^r} f=0,\qquad
         \int_{\mathbb T^{r-1}} f(1,x_2,\ldots,x_r)=0,              \tag{11}
\]
using Haar probabilities, the specialization at \(x_1=1\) from above and evaluation at the point when \(r=1\).
We prove this without assuming that each rational function in a difference expression is integrable.

Write \(f\) as a finite sum of differences and retain just the group generated by the finitely many transformations occurring.
On the torus the resulting transformations and their inverses act triangularly, multiplying each coordinate by a monomial in earlier ones and a root of unity.
The first coordinate is fixed, because \(x_1\) belongs to the fixed lattice.
Take the finite list of nonzero denominators of \(f\) and all functions used, including their transforms in the expression.
Call an orbit of prefixes of length \(j\) admissible if the coordinates are roots of unity and none of these denominators becomes identically zero in the remaining variables at any prefix in the orbit.
Every orbit of such torsion prefixes is finite, by the common bound on the orders in the generators and the chosen prefix.
At \(j=r\) the average of \(f\) on an admissible orbit is zero by permutation of the orbit.

Induct downward on \(j\).
At each admissible orbit average over its finitely many prefixes and integrate the remaining variables against Haar probability.
The rational function \(f\) is bounded by the same essential bound wherever its chosen denominator is nonzero, by continuity and full support of Haar measure.
This applies also on all the slices under consideration, outside sets of measure zero.
Fix one prefix from the orbit.
In extending it by the next coordinate \(\zeta\), the prefixes reached above each of the original orbit points have next coordinates of the form \(\xi\zeta\) for a fixed finite set of roots of unity \(\xi\).
These sets are independent of \(\zeta\), because the multipliers use only earlier coordinates.
All have the same size, since a transformation between two base prefixes gives a bijection of their fibers.
Apart from finitely many choices of \(\zeta\), all the extended denominators are nonzero as polynomials in the remaining variables.
Indeed for each original prefix the denominators are nonzero Laurent polynomials in the next and remaining variables.
The exceptional values are among the roots of the nonzero coefficients after the finitely many indicated rotations and expansion in the remaining variables.

For all roots of unity outside these exceptions, the average over the extensions followed by the remaining integral vanishes by induction.
The same holds for all nonexceptional unitary values by density and dominated convergence.
Integration in \(\zeta\) gives the desired average at the original orbit, since multiplication by each \(\xi\) preserves Haar measure.
The empty prefix gives the first identity in (11).
At length one every orbit is a singleton, so the integral in the remaining variables is zero for all but finitely many first coordinates.
Taking these coordinates to one gives the second identity by dominated convergence, canceling any removable factor at one in the expression for \(f\).

#### Transporting a finite-order class

At any step of successive cyclic specializations use \(H,Q,G\) temporarily for the remaining lattice, the unchanged quotient and the current extension.
The current extension can have torsion.
Write \(P=\sum_q P_q u_q\) with coefficients on the left in \(K_r(\mathbb C)\).
The products use the action of \(Q\) as well as the group cocycle, so
\[
      (a u_x)(b u_y)= a\,x(b)c(x,y)u_{xy}.
\]
Such expansions are unique by clearing a common left denominator.
All coefficients remain bounded almost everywhere and each specialization gives a projection by the cyclic specialization argument above.

Fix a finite-order conjugacy class \(C\) in \(Q\), with representative \(q_0\) of order \(d\).
It acts trivially on \(H\), since a unipotent matrix of finite order is the identity.
Suppose for now that \(q_0\) has a lift \(g\) with \(g^d=z=x_1^a\), where \(a=0\) or \(d\nmid a\).
Every element of the preimage of \(C_Q(q_0)\) centralizes \(g\).
Indeed its conjugation changes \(g\) by some \(h\in H\) and fixes \(z\), so \(h^d=1\).
For \(q\in C\) take the unique conjugate \(v_q\) of \(g\) above \(q\).
Choose a lift \(b_q\) of a conjugator sending \(q\) to \(q_0\), so \(b_q v_q b_q^{-1}=g\).
Let \(\Gamma\) be the image on \(H\) of \(C_Q(q_0)\).
Use the rational function
\[
      f_C=\sum_{q\in C} b_q\big(\operatorname{Tr}_n(P_q)
                               u_q v_q^{-1}\big)b_q^{-1}.         \tag{12}
\]
This extends (3), transporting the coefficients as well as the labels.
A change of transporter changes its value only by differences under \(\Gamma\).

This class-valued functional is cyclic.
For monomial terms \(A u_x,B u_y\), the label \(xy\) is conjugated to \(yx\) by \(u_x^{-1}\) on lifts.
More precisely \(u_x^{-1}(u_xu_y)u_x=u_yu_x\), and \(u_x^{-1}v_{xy}u_x=v_{yx}\) if \(xy\in C\).
Transporting the traced coefficient of the first product by \(u_x^{-1}\) gives \(\operatorname{Tr}_n(x^{-1}(A)B)\), equal to \(\operatorname{Tr}_n(B\,y(A))\) since \(xy\) acts trivially on \(H\).
The two subsequent transports to \(q_0\) can differ only by a centralizer action.
Thus the contributions of a cyclic word are the same in the additive quotient.

Reduce the scalar data as for (4), using an algebraic closure of the finite residue field, and choose the same kind of prime power \(N\).
Cyclic rotation in \(\bar P^N\) leaves only constant diagonal words in this quotient.
For these words with label of finite order the coefficients commute with their own lift, \(v_q^N=z^{(N-1)/d}v_q\), and transport commutes with taking powers.
We obtain exactly (9) for \(\bar f_C\).
The prime can be taken sufficiently large and all additional scalar conditions from (7) and (9) can be imposed simultaneously by adjoining the finitely many coefficients and inverses before the number-field reduction.
For \(a=0\) let \(c\) be the iterated Laurent constant coefficient of \(f_C\) in the argument for (9).
For \(d\nmid a\) set \(c=0\).
We have \([\bar f_C-\bar c]=0\) in the ordinary coinvariants and hence \([f_C-c]=0\) modulo \(\Gamma^+\) by (7).
The function \(f_C\) is bounded almost everywhere since it is a finite sum of bounded coefficients transformed by unitary monomials and torus automorphisms.
By (11) its integral equals \(c\) and is unchanged by the first specialization \(x_1=1\).

#### Successive specializations and the trace

For the identity class use \(g=1\) at every step.
Formula (12) then gives the diagonal trace of the identity coefficient.
Its Haar integral, initially \((\operatorname{Tr}_n\otimes\tau_G)P\), is preserved down to the regular trace of the final projection \(E\in M_n(\mathbb CQ)\).

For any nonidentity finite-order class take a lift of \(q_0\) in the original group.
Writing its \(d\)-th power in the basis (6), at least one exponent is not divisible by \(d\).
Otherwise multiplication of the lift by an element of \(H\) could make its order \(d\), since the lift centralizes \(H\).
This would contradict torsion-freeness of the original group.
Let \(j\) be the largest index with an exponent not divisible by \(d\), and change the lift by an element of \(H\) to make all exponents of larger index zero.
After specializing \(x_1,\ldots,x_{j-1}\) to one, its power is \(x_j^a\) with \(d\nmid a\).
The current first variable is \(x_j\).
At this stage (12) has integral zero, and this zero passes to the next specialization.
Thereafter the same lift in the successive quotient groups has \(d\)-th power one.
At every stage the transports and the ratios of lifts in (12) specialize to those for their images in the new group.
Reapply (9)–(12) with \(a=0\) at each such step to preserve the zero integral.
At the end, \(f_C\) is the ordinary class sum for \(E\), so that sum vanishes.
This order of operations allows a quotient by a cyclic direction to introduce torsion.
It also avoids any assumption that evaluation at one annihilates a difference of two rational functions with poles there.

The same [Bass support theorem](../audits/reviews/Yin_R_A0308_v1.md#support-theorem) as in the central case now removes every infinite-order class of \(Q\).
The regular trace of \(E\) equals its augmented rank and proves (2) under (6).

### Triangular actions with signs and finite-index restrictions

Let \(H\lhd G\) be a free abelian group of rank \(r<\infty\), \(Q=G/H\), and \(H_i=\langle x_1,\ldots,x_i\rangle\) for an ordered basis, with \(H_0=1\).
Assume the more general action
\[
                 q(x_i)=x_i^{\varepsilon_i(q)}
                                  \prod_{j<i}x_j^{a_{ji}(q)},
                 \qquad \varepsilon_i(q)\in\{1,-1\}.              \tag{13}
\]
Equivalently the action on the rational vector space has a full invariant flag.
Indeed, intersection with \(H\) gives saturated successive sublattices whose successive rank-one quotients admit only the two indicated automorphisms.
There is no bound on the unipotent part of this action.

If \(Q\) is torsion-free then (2) holds for every projection with the denominator in (1).
For arbitrary \(Q\) the following is sufficient.
For each nonidentity finite-order \(q\) in \(Q\), with order \(d\), take
\[
               k(q)=\max\big(\{i:\varepsilon_i(q)=-1\}\cup\{0\}\big).
\]
For a lift \(g\) require
\[
             g^d H_{k(q)}
                  \notin (H/H_{k(q)})^d.                           \tag{14}
\]
This is a condition on the element of \(H/H_{k(q)}\).
Indeed \(q\) acts on that quotient by a finite-order unipotent matrix and hence trivially, so changing the lift multiplies this element by a \(d\)-th power.
The condition is invariant under conjugacy in \(Q\).
It suffices to impose it for the nonidentity finite-order classes meeting the original quotient support of \(P\).
It holds automatically if the set of negative signs of every such element forms an initial segment, including the empty segment.
In fact, failure would allow a lift with \(g^d\in H_{k(q)}\).
On this sublattice a finite-order matrix with all eigenvalues \(-1\) is minus the identity, so the only fixed element is the identity.
This would give \(g^d=1\) in \(G\).

#### Proof using the same flag for all specializations

Set the variables to one in order as before, obtaining \(E\in M_n(\mathbb CQ)\).
All steps are defined for bounded rational coefficients by invariance of each successive cyclic subgroup.
For \(0\le k\le r\) let \(Q_k\) be the common kernel of the sign characters of indices strictly larger than \(k\), and let \(G_k\) be its preimage in \(G\).
Restriction of \(P\) to \(G_k\) gives a finite coset matrix \(P^{G_k}\) with rational coefficients over the same \(H\), just as for (5).
This uses normality of \(H\), without centrality in \(G_k\).
The specialization of the restriction is exactly the corresponding restriction of the specialization.
In the coset matrix formula the terms are obtained by conjugation on the coefficient lattice and multiplication by monomials from changes of lift, and each map is compatible with every quotient by \(H_i\).

Use \(k=0\) first.
All diagonal signs on \(G_0\) are positive.
Apply the identity-class part of (6)–(12) to \(P^{G_0}\).
The regular trace before and after the specialization is multiplied by \([Q:Q_0]\) under restriction, by summing the diagonal coset blocks.
It follows that the regular trace of \(E\) equals that of \(P\).
For torsion-free \(Q\) this already gives (2) by the ordinary Bass theorem.

For a finite-order class \(C\) as in (14) take \(k=k(q)\) for its representative.
The whole class is in the normal subgroup \(Q_k\).
After the first \(k\) specializations the restriction gives a projection on the extension with group \(G_k/H_k\), coefficient lattice \(H/H_k\) and quotient \(Q_k\).
Its action is unipotent.
By (14), for each \(Q_k\)-conjugacy class inside \(C\) its lift power has an exponent not divisible by \(d\) in the remaining lattice.
The argument at (12) and the successive specializations used only this obstruction on the particular class.
Hence every such class has zero sum on the restriction of \(E\).
Summing on \(C\) gives \([Q:Q_k]\) times its class sum on \(E\), by the same coset formula as for an involution.
Thus this class sum vanishes.
The ordinary Bass support theorem and augmentation give (2).

#### What a finite-index change of group gives

If only a subgroup \(Q'\le Q\) of index \(h\) has a triangular action, restrict the projection to the preimage of \(Q'\).
When \(Q'\) is torsion-free, or the required version of (14) holds there, this proves
\[
                 h(\operatorname{Tr}_n\otimes\tau_G)P\in\mathbb Z .
\]
No normality of \(Q'\) is needed for this restriction.
The greatest common divisor of several such indices can replace \(h\).
In particular finite-index triangularity alone does not yield index one by this calculation.
For example take \(H=\mathbb Z^2\), \(Q=\mathbb Z\) and let its generator act by
\[
                         \begin{pmatrix}0&-1\\1&-1\end{pmatrix}.
\]
This matrix has order three, and both nonidentity powers have characteristic polynomial \(t^2+t+1\), irreducible over \(\mathbb Q\).
The triangularizing indices are exactly the multiples of three, even after replacing the lattice by an invariant finite-index sublattice because its rational span is unchanged.
This example tests the restriction argument only.
The semidirect product itself is torsion-free and virtually abelian.

### A comparison using the action on the successive quotients

The index loss above can sometimes be eliminated even when no rational full flag exists.
We allow arbitrary finite actions on successive quotients, retaining infinite shear actions between them.
In particular the following comparison handles the order-three example by using the quotient \(\mathbb Z\).

Let \(H\lhd G\) be free abelian of finite rank, \(Q=G/H\), and assume there is a \(Q\)-invariant filtration by saturated sublattices
\[
        0=B_0\subset B_1\subset\cdots\subset B_l=H
\]
such that the actions on all \(B_i/B_{i-1}\) factor through one homomorphism \(\beta:Q\twoheadrightarrow F\) to a finite group.
Write \(m=|F|\), \(K_0=\ker\beta\) and \(\tau(P)=(\operatorname{Tr}_n\otimes\tau_G)P\).
In this section \(K_0\) denotes the kernel group.
For \(P\) as in the right-hand side of (1) we have
\[
                            m\,\tau(P)\in\mathbb Z .                \tag{15}
\]
For a stronger conclusion let \(\delta:J\twoheadrightarrow F\) be a homomorphism of discrete groups.
Assume a unital complex algebra homomorphism
\[
     \rho:\mathbb CQ\longrightarrow M_k(\mathbb CJ),\qquad
     \operatorname{supp}\rho(q)\subseteq\delta^{-1}(\beta(q))
                                   \quad(q\in Q) .                 \tag{16}
\]
This grading condition is related to the [finite tests in C407](Yin_C_A0407_v1.md#finite-tests-on-the-vertex-groups).
Here the entries are in the group ring itself, and there is no assumption about the invertibility of a list of vertex matrices.
If \(d(J)<\infty\), in the [rank denominator notation of C399 v4](Yin_C_A0399_v4.md#rings-rank-groups-and-filtrations), then
\[
                         k\,\tau(P)\in\Lambda(J)
                                        =d(J)^{-1}\mathbb Z.       \tag{17}
\]
Taking the greatest common divisor of \(m\) and \(k\,d(J)\) consequently suffices for the denominator.
For example, (2) follows if \(\beta\) factors through a torsion-free group satisfying complex strong Atiyah, by using the induced map of group rings with \(k=1\).
This includes factorization through a free abelian group, since nonzero Laurent minors have full-measure nonvanishing sets.
Neither splitting of \(G\to Q\) nor complex strong Atiyah for \(Q\) itself is required under this factorization hypothesis.

There is a finite version with no rank hypothesis on \(J\).
For each positive integer \(d\) and data as in (16) the argument gives finitely many specified group-ring matrices over \(J\) such that
\[
        \text{all their ranks belong to }d^{-1}\mathbb Z
           \quad\Longrightarrow\quad k\,\tau(P)\in d^{-1}\mathbb Z.
                                                                    \tag{18}
\]
The size bound is computable from \(d\), the variable count, the matrix size and the polynomial degree in the construction below.
In particular take \(J=Q\), \(\rho\) the identity and \(k=d=1\).
If a kernel with the stated support has noninteger dimension, a finite matrix over the quotient with noninteger rank occurs among these tests.
When the quotient is torsion-free this gives a witness for the original Atiyah question on that quotient.
When the quotient has torsion the conclusion about the matrix rank still holds.
The test uses the given projection and exact group-ring data.
It does not provide an algorithm for finding the projection or deciding arbitrary regular ranks.

The hypothesis on the filtration holds whenever the action of some finite-index subgroup of \(Q\) is triangular over \(\mathbb Q\).
Indeed, pass to the kernel of its diagonal signs and then its normal core \(N\) in \(Q\).
The action of \(N\) has a common unipotent flag.
The rational space fixed by \(N\) is \(Q\)-invariant and is nonzero if the representation space is nonzero.
On the quotient the induced flag again has trivial successive actions by \(N\).
Iterating the fixed-space construction and intersecting with \(H\) gives the filtration with \(F=Q/N\).

#### Keeping a whole layer of directions

Restriction to the preimage of \(K_0\) gives (15) by (6) and the finite-index trace formula.
To obtain (17) we must retain equivariance for the full group.
Instead of specializing one coordinate at a time we specialize one entire layer while retaining its real directions as independent variables.
At each stage use a basis of \(B_i/B_{i-1}\) extended to the remaining lattice.
Write \(t\) for the corresponding tuple of torus variables, \(Y\) for an equally long tuple of new variables, and \(v\) for the remaining torus variables.
The substitution in this layer is
\[
                   t_j=\exp(\mathrm i uY_j),\qquad u\to0 .
\]
Use real \(Y\) in taking limits.
For any nonzero Laurent polynomial in these variables the expansion has a first nonzero coefficient as a power series in \(u\), rational in earlier parameters and polynomial in \(Y\) and Laurent in \(v\).
Indeed the finitely many distinct exponent vectors give distinct linear forms in \(Y\), so the assertion follows from the Vandermonde matrix on these forms.
Thus each nonzero rational coefficient has a well-defined order and leading coefficient.
These are its actual order and leading coefficient for generic real parameters and almost every remaining character, since nonzero polynomial conditions have null zero sets in these variables.

Boundedness of the original rational coefficients on the torus implies nonnegative order.
The same is true successively, since the finite limits still satisfy the bounds wherever their defining generic nonvanishings hold.
More explicitly, a negative order would give unbounded values along an arc with nonzero leading numerator and denominator, at points of continuity on the torus where the uniform bound holds.
The constant term thus gives a homomorphism on the rational functions of nonnegative order.
It preserves conjugation on the unitary characters, with real parameters on the successive limits.
It also intertwines the action with the linear action on the new variables and the quotient action on the remaining lattice.
Indeed monomials from this layer act on the \(Y_j\) by their exponent vectors, while the factors from this layer in transforms of later variables have constant term one.
The leading order cannot change since both the linear action and the quotient monomial action are invertible.

In the final result the group cocycle is trivial, as all original lattice monomials have been sent to one.
With \(Y\) now denoting the full tuple of \(r=\operatorname{rank}H\) real variables, we get an idempotent
\[
                  E\in M_n(\mathbb C(Y)\rtimes Q) .               \tag{19}
\]
The action on the variables is linear and factors through \(F\).
The coset matrix of (19) for \(K_0\) is a matrix \(E_0\) over \(\mathbb C(Y)\otimes_{\mathbb C}\mathbb CK_0\).
This is also the successive limit of the original restriction matrix, by the equivariance just proved.

For generic real \(Y\), the class sums of the diagonal trace of \(E_0(Y)\) over \(K_0\) are
\[
                    m\tau(P)\quad\text{at the identity},
                    \qquad 0\quad\text{elsewhere}.                \tag{20}
\]
Here is why the preceding unipotent argument works with simultaneous limits.
At every stage \(K_0\) acts trivially on the entire current layer.
For a class considered at (12), the group \(\Gamma^+\) fixes each variable of that layer.
The proof of (11) gives the same integral in the remaining variables for almost every fixed character of the entire layer, since a prefix consisting of this layer has a singleton orbit.
Indeed the admissible torsion prefixes of this length are dense outside the proper zero sets where some denominator vanishes identically in the remaining variables.
Continuity of the integral there follows by the same dominated convergence argument.
The rational specialization to a generic direction preserves that integral by dominated convergence along the arc.
One can avoid the exceptional sets on the arc for all sufficiently small nonzero \(u\) by the leading coefficient argument, applied to the finitely many nonzero polynomial conditions on the prefix.
At subsequent stages make this argument for each fixed generic earlier choice.
The integral identities pass to almost every combined choice by Fubini, since the resulting rational functions and their integrals are measurable.

For a nonidentity finite-order element of \(K_0\) choose the last layer with some lift-power exponent not divisible by its order \(d\), as in the proof following (12).
After adjustment of the lift and specialization of earlier layers, its power is in the current layer.
A basis change within this central layer writes that power as \(x_1^a\) with \(d\nmid a\), by taking the greatest common divisor of its exponents.
This only makes an invertible linear change of the directions in that layer.
Hence (9)–(12) give zero on this class for generic directions, and subsequent layers preserve the zero.
This proves the finite-order assertions of (20).
The ordinary Bass support theorem gives the others on each ordinary group-ring idempotent \(E_0(Y)\).
All class sums in (20) are rational functions in \(Y\), so the almost everywhere assertions are rational identities.

#### The graded map and the polynomial dimension

Write \(J_0=\ker\delta\).
The map (16) gives a homomorphism
\[
            \mathbb C(Y)\rtimes Q
                      \longrightarrow M_k(\mathbb C(Y)\rtimes J)
\]
by acting as scalar matrices on rational functions, since all labels of \(\rho(q)\) induce the same action on them as \(q\).
Let \(T\) be the coset matrix over \(\mathbb C(Y)\otimes\mathbb CJ_0\) of the resulting idempotent \(E'\), acting on \(N=mnk\) coordinates.
It is conjugate to the matrix obtained from \(E_0\) by applying \(\rho|_{\mathbb CK_0}\) on the group coefficients.
Indeed for representatives \(u_f\in Q\) of \(f\in F\), use the columns of \(\rho(u_f)\) as the right basis of the grade-\(f\) summand in \(k\) coordinates.
This is a basis because the inverse matrix has grade \(f^{-1}\).
The changes of basis from the ordinary \(J\)-coset representatives have entries in \(\mathbb CJ_0\).
Multiplication in this basis applies \(\rho\) to the entries of the original coset matrix, by the defining homomorphism.

By (20), for generic real \(Y\) the rank over \(J_0\) of \(T(Y)\) equals \(s=km\tau(P)\).
In fact its trace is \(s\) by cyclicity and vanishing of the nonidentity class sums in (20), since the trace composed with \(\rho|_{\mathbb CK_0}\) is constant on conjugacy classes and gives \(k\) on the unit.
The trace of a bounded idempotent is the dimension of its image.
For example if \(e\) is the idempotent and \(p\) the orthogonal projection onto its image, \(pe=e\) and \(ep=p\).
This calculation requires no involution condition on \(\rho\).

We adapt the filtered dimension argument of [C433, equation (8)](Yin_C_A0433_v1.md#the-dimension-over-the-rational-function-division-ring) with interpolation in place of a basis over a division ring.
Take an invariant common polynomial denominator \(b(Y)\) of \(E'\), by multiplying the translates of an ordinary one under \(F\).
Put \(X=b E'\) and \(Z=b T\), and choose \(c\ge1\) at least the degree of \(X\) in the variables \(Y\).
Invariance of \(b\) and linearity of the action show that \(Z\) is exactly the coset matrix of \(X\) and has degree at most \(c\).
Use \(S=L^0(\mathcal N(J_0))\) and trace dimension over \(S\).
Finite matrix images and kernels over \(S\) are the projective modules of their corresponding range and kernel projections, as in the [affiliated rank calculation of C399 v4](Yin_C_A0399_v4.md#dimension-groups-for-regular-closures).
The dimension is additive in the finite image and kernel sequences used below by splitting over the projective images.

For \(j\ge0\), take the finite group-ring matrix \(X_j\) of left multiplication by \(X\) on polynomial columns of degree at most \(j\), with outputs up to degree \(j+c\).
The input and output polynomial spaces are free right \(\mathbb CJ\)-modules with the indicated monomial bases.
In the left coset coordinates for \(J_0\), changing monomial bases by the linear action of the representatives identifies the restricted map with ordinary polynomial multiplication by \(Z\) over \(\mathbb CJ_0\).
Indeed a term \(Y^\alpha v_f\) with coset representative \(v_f\) becomes \(v_f(f^{-1}\cdot Y^\alpha)\) in the coset basis, preserving each degree.
Thus, by the [finite-index formula](Yin_C_A0399_v4.md#coset-matrices-and-finite-index),
\[
      B(j)=\dim_S Z\big(S[Y]_{\le j}^{\,N}\big)
                           =m\operatorname{rk}_J X_j .             \tag{21}
\]
For \(h_j=\binom{j+r}{r}\) we have
\[
                             s h_j\le B(j)\le s h_{j+c}.          \tag{22}
\]
Indeed the specialized rank of \(Z\) is \(s\) on a set of full measure.
For any order \(a\), choose \(h_a\) generic real points at which evaluation on polynomials of degree at most \(a\) is an isomorphism.
Indeed the evaluations on any set of full measure span the dual, since a polynomial vanishing there is zero.
This evaluation isomorphism extends to polynomial columns over \(S\) by the inverse scalar matrix.
With \(a=j\) the input evaluations are independent and arbitrary, so evaluating the outputs surjects onto the direct sum of the \(h_j\) specialized images, giving the lower bound.
With \(a=j+c\) the output evaluations are injective and land in the direct sum of \(h_{j+c}\) such images, giving the upper bound.

#### A bound for the finite collection of matrices

Set \(t=r+1\) and homogenize \(Z\) to common degree \(c\) with one more central indeterminate.
Write \(Z^h\) for this polynomial matrix and \(\mathcal M\subseteq S[Y_1,\ldots,Y_t]^N\) for its image on polynomial columns.
The variables commute with \(S\).
At degree \(a\ge c\) the homogeneous piece \(\mathcal M_a\) is the image of multiplication from homogeneous degree \(a-c\).
Its dimension is \(B(a-c)\) by setting the last variable to one, an isomorphism from a homogeneous piece onto the corresponding space of degree at most its order.
The matrix of this multiplication over \(\mathbb CJ_0\) will be denoted \(Z_a^h\).

At each degree order the output coordinates \((\alpha,i)\), with \(\alpha\in\mathbb N_0^t\) the exponent vector and \(1\le i\le N\) the row, by decreasing lexicographic exponent and then increasing row.
The first nonzero coordinate is the leading position.
Translations of the exponents preserve this ordering.
Let \(I_{\alpha,i}\subseteq S\) be the right ideal of possible coefficients at this position in \(\mathcal M_{|\alpha|}\) when all preceding coordinates are zero.
Its dimension is the rank increase between the initial segments of rows of \(Z_{|\alpha|}^h\) ending just before and just at this position.
Indeed projection from the longer image onto the shorter is onto, and its kernel is exactly this ideal in the last position.
In particular these are finitely generated right ideals, and a strict inclusion of such ideals strictly increases trace dimension by faithfulness on their generating projections.
Use zero ideals at degrees below \(c\).
Monomial multiplication gives \(I_{\alpha,i}\subseteq I_{\beta,i}\) when \(\alpha\le\beta\) componentwise.

For a degree bound \(D\ge c\), set
\[
        I^{D}_{\alpha,i}=\sum_{\substack{\beta\le\alpha\\|\beta|\le D}}
                                               I_{\beta,i}.
\]
If these sums give all the actual leading ideals through degree \(tD\), then they give them in every degree.
Here is a direct proof allowing arbitrary relations between the leading coefficients.
For a homogeneous vector in \(\mathcal M\), take an expression as a sum of monomial multiples of homogeneous vectors in \(\mathcal M\) of degrees at most \(D\).
Such expressions exist because the columns of \(Z^h\) generate the module.
Include right scalar factors inside the vectors and omit zero terms.
Choose an expression with the largest leading monomial as small as possible, using the row to break ties as above.
If the contributions at the largest position cancel, let \((\alpha,i)\) be that position and \((\beta_j,i)\) the leading positions of the corresponding vectors before multiplication by the monomials.
Take \(\gamma\) to be the componentwise maximum of the \(\beta_j\).
It satisfies \(\gamma\le\alpha\) and \(|\gamma|\le tD\).
The sum of these terms with exponents of the multipliers decreased by \(\alpha-\gamma\) still has cancellation at \((\gamma,i)\).
It is a vector of \(\mathcal M_{|\gamma|}\) with strictly smaller leading position, or zero.
By the assumed equality of the leading ideals, subtracting suitable monomial multiples of vectors of degrees at most \(D\) eliminates each successive leading position in the finite list.
This yields an expression for the decreased sum with all leading positions strictly below \((\gamma,i)\).
Multiplying back by \(Y^{\alpha-\gamma}\) contradicts the choice of the original expression.
Thus the leading coefficient lies in \(I^D_{\alpha,i}\), proving the claim.

To specify the bound independently of any group ranks, form a tree of finite sequences
\((\alpha_j,i_j,\ell_j)\), \(1\le j\le u\), with
\[
     |\alpha_j|\le c\,t^{j-1},\qquad 1\le i_j\le N,\qquad
     1\le\ell_j\le d .
\]
Forbid an earlier exponent componentwise at most a later one when both the row and the last index agree.
This tree is finite.
Every node has finitely many children, and an infinite branch would have an infinite subsequence with the same two indices, contradicting [Dickson's lemma as used in C393](Yin_C_A0393_v1.md#polynomial-coefficients-with-a-finite-action).
An infinite finitely branching tree would have an infinite branch by repeatedly taking a child with infinitely many descendants.
Thus its maximum length \(u_0\) can be computed by enumerating the levels to exhaustion.
Put
\[
                 D_* = c\,t^{u_0},\qquad j_* = tD_*+1 .
\]
Take as the first tests every initial segment of the ordered rows of \(Z_a^h\) for \(c\le a\le D_*\), regarded also as matrices over \(J\) by the subgroup rank equality.

Suppose their ranks belong to \(d^{-1}\mathbb Z\).
Then all leading ideals through degree \(D_*\) have dimensions in \(\{0,1/d,\ldots,1\}\).
If \(\mathcal M=0\) there is nothing to generate.
Otherwise choose any nonzero leading ideal at degree \(c\).
Having reached degree \(D\), if the leading ideals through degree \(D\) do not generate all later ones by the sums above, the preceding cancellation argument gives a position of degree strictly larger than \(D\) and at most \(tD\) where this generation fails.
Choose it and continue, recording the exponent, the row and \(d\) times the dimension at each chosen position.
For distinct choices in order with the same row and comparable exponents in increasing order, the later ideal strictly contains the earlier one.
Indeed it strictly contains the sum used in its test, which contains the earlier ideal.
Thus as long as we choose at most \(u_0+1\) positions all their degrees are within \(D_*\), and the sequence obeys the tree rule.
The bound on the length forces termination, proving \(I_{\alpha,i}=I^{D_*}_{\alpha,i}\) everywhere.

Consequently each \(I_{\alpha,i}\) depends, for a given row, only on the vector with entries \(\min(\alpha_j,D_*)\).
The number of exponents with any one such vector and total degree \(a>tD_*\) is polynomial in \(a\) of degree at most \(t-1\).
In fact, if no coordinate reaches the cutoff the count is zero.
Otherwise subtract the specified minima from the total and distribute the remainder among the coordinates reaching the cutoff, giving a binomial polynomial.
Summing the ideal dimensions over positions gives the dimension of \(\mathcal M_a\) by the initial-segment rank formula.
It follows that \(B(j)\) agrees with a polynomial of degree at most \(r\) for \(j\ge j_*\).
By (22) its \(r\)-th forward difference there equals \(s\).

Use the \(r+1\) matrices \(X_{j_*},\ldots,X_{j_*+r}\) as the remaining tests.
Equation (21) gives the exact identity
\[
             k\,\tau(P)=\sum_{b=0}^r(-1)^{r-b}\binom rb
                                   \operatorname{rk}_J X_{j_*+b}
\]
whenever the first tests pass.
This proves (18), and taking \(d=d(J)\) proves (17).
The tree provides a finite bound and makes no practical complexity claim.
The initial segments are required by the proof.
The ranks of whole homogeneous maps alone do not control each leading ideal, as is relevant to the [different finite-model rank problem of C430](Yin_C_A0430_v1.md#counterexamples).

### Removing the index when the denominator survives augmentation

Retain the filtration of (15), allowing torsion in \(Q\).
If we can choose \(s\) in (1) with \(\varepsilon_H(s)\ne0\), then (2) holds without any map (16).
The same conclusion holds when a unitary character of \(G\) takes \(s\) to a nonzero scalar.
Indeed twisting by that character preserves the group trace and the projection identities, and turns this case into the augmentation condition.

All coefficients now lie in the ring of rational functions regular at the trivial character, which is invariant under all lattice automorphisms.
Their evaluations at one give an ordinary idempotent \(E\in M_n(\mathbb CQ)\).
The identity coefficient trace of \(E\) equals \(\tau(P)\) by restricting to the preimage of \(K_0\) as in (15) and specializing along a unipotent flag there.
The evaluation is independent of the flag because the denominators are nonzero at one.
We show that every other finite-order class has zero sum on \(E\).
The argument will use a separate quotient of the coefficient lattice for each class, without requiring that quotient to carry an action of the whole of \(Q\).

Fix \(q\in Q\) of order \(d>1\), and first restrict the coset matrix to the preimage of \(Q'=\beta^{-1}(\langle\beta(q)\rangle)\).
We must compare the class sums even if \(Q'\) does not contain every conjugate of \(q\).
For each \(Q'\)-conjugacy class inside the \(Q\)-class of \(q\) and contained in \(Q'\), apply the argument below to its representative \(q'\).
Its image \(\beta(q')\) is conjugate to \(\beta(q)\) and has the same order, so it generates the same cyclic subgroup when it belongs to that subgroup.
Thus \(Q'=\beta^{-1}(\langle\beta(q')\rangle)\).
After evaluation, the sum on this intersection for the restriction of \(E\) is a positive integer multiple of the class sum of \(E\) on the original class.
In fact each label in the original class contributes once for each left coset of \(Q'\) fixed by it, and that positive count is constant on the class.
This follows by summing the diagonal coset blocks, with no normality assumption.
Hence it suffices to work on \(Q'\), writing \(q\) for the chosen representative there and \(P\) temporarily for the restriction.

#### The quotient relevant to the class

Write \(H\) additively and let
\[
        N_q=I+q+\cdots+q^{d-1},\qquad A_q=H/\ker N_q .
\]
The lattice \(A_q\) is free abelian since it identifies with the image of \(N_q\).
The element \(q\) acts trivially on it, and its centralizer \(C=C_{Q'}(q)\) acts by automorphisms.
The action of \(C\) on \(A_q\) has a common unipotent flag.
Indeed on each \(B_i/B_{i-1}\) every element of \(Q'\) acts by a power of \(q\).
In the images of these layers on \(A_q\) the induced actions of \(C\) are therefore trivial.
Take the images of the rational filtration and refine them to a full flag, then intersect with the lattice.

For a lift \(g\) of \(q\) write \(z=g^d\in H\).
Its image in \(A_q\) is not in \(d A_q\).
Otherwise there is \(h\in H\) with \(N_q(z-dh)=0\), giving \(z=N_q h\), since \(z\) is fixed by \(q\) and \(H\) is torsion-free.
Then \((h^{-1}g)^d=1\) in multiplicative notation, contrary to torsion-freeness of \(G\).
Changing the lift by an element of \(H\) changes the image of \(z\) in \(A_q\) by an arbitrary element of \(d A_q\).
Choose a basis \(x_1,\ldots,x_b\) of \(A_q\) adapted to the flag, as in (6).
Take the last index \(j\) with an exponent of \(z\) not divisible by \(d\), and adjust the lift to remove all later exponents there.

For \(j-1\le i\le b\) let
\[
             \pi_i:H\longrightarrow A_q/\langle x_1,\ldots,x_i\rangle
\]
be the quotient map, written also for the induced operation on rational functions regular at one.
This operation is defined since a denominator nonzero at one remains so.
The images of the bounded coefficients remain bounded almost everywhere on these tori by the original bounds at points of continuity.
For \(i<b\) the image of \(z\) is central for the \(C\)-action, equal in multiplicative notation to \(x_j^a\) with \(d\nmid a\) at \(i=j-1\) and to one thereafter.

#### Cyclicity on each restricted torus

For a class label \(v\) conjugate to \(q\) in \(Q'\), fix a lift \(b_v\) of a conjugator sending \(v\) to \(q\).
For a matrix written \(\sum_v A_v u_v\) with the original extension multiplication over \(Q'\), use the sum over that class
\[
     f_i=\sum_{v\sim q}
       \pi_i\!\left(
           b_v\big(\operatorname{Tr}(A_v)u_v\big)b_v^{-1}g^{-1}
                                               \right).            \tag{23}
\]
Each term before \(\pi_i\) is a rational coefficient on \(H\).
We claim (23) is independent of the choices and cyclic modulo differences under \(C\) on the indicated quotient lattice.
For a lift \(c\) of an element of \(C\), write \(cgc^{-1}=h g\).
Taking \(d\)-th powers gives \(N_q h=c(z)-z\) additively.
Its image under \(\pi_i\) gives \(d\pi_i(h)=0\) since \(q\) is trivial and \(\pi_i(z)\) is fixed there.
Thus \(\pi_i(h)=0\), proving the independence modulo the \(C\)-action.

For the two ordered products of \(A u_x\) and \(B u_y\), take a transporter \(b\) for \(xy\) and \(b u_x\) for \(yx\).
Their group factor in (23) is the same, namely \(b u_x u_y b^{-1} g^{-1}\).
The matrix traces to which the action by \(b\) and then \(\pi_i\) is applied are \(\operatorname{Tr}(A\,x(B))\) and \(\operatorname{Tr}(x(B)\,(xy)(A))\).
These images agree since transport by \(b\) changes \(xy\) to \(q\), acting trivially on the quotient.
This proves cyclicity, without defining any multiplication by a general element of \(Q'\) on the quotient lattice.

Apply (23) to the restricted \(P\) and reduce modulo a large prime as for (12).
Require the denominators to stay nonzero at one, so that every group transform of each denominator still admits the operation \(\pi_i\), for products of any length.
For a constant diagonal word of length \(N=p^l\) with label \(v\) as above, conjugation by \(b_v\) changes its single factor to a coefficient times \(g\).
Applying \(\pi_i\) to the coefficient of the power multiplies its \(N\)-th power by \(\pi_i(z)^{(N-1)/d}\), since \(q\) acts trivially there.
The same cyclic counting gives (9) for \(f_i\) with this image of \(z\).
Equations (7)–(11) show the integral of \(f_{j-1}\) is zero and each successive integral is preserved.
The specialization of (23) at the next variable equal to one is precisely the next (23), by regularity at one.
At \(i=b\) the value is the required ordinary class sum.
This proves its vanishing, and the transfer above and ordinary Bass theorem prove (2).

### A restriction on actual zero products

For [A0002](../tasks/Yin_T_A0002_v1.md#contract) let \(a,b\) be nonzero elements of \(\mathbb CG\) with \(ab=0\).
Put
\[
            D=a^*a+bb^*,\qquad X=bb^*,\qquad
            H=\langle\operatorname{supp} D\rangle .
\]
Suppose \(H\) is abelian, without assuming normality.
We show that this forces all of the following restrictions.

* For the power \(N\) specified below, \(D\) vanishes at some character of \(H/H^N\).
  More generally, over the restriction to \(H^N\) of each unitary character of \(L=\langle H,\operatorname{supp}X\rangle\), some extension to \(H\) annihilates \(D\).
  When \(N=1\) this forces both augmentations to vanish.
* The group of linear automorphisms of \(H\otimes_{\mathbb Z}\mathbb Q\) permuting the support of \(D\) and preserving the absolute values of its coefficients has order greater than two.
* The subgroup \(H^N\) has finite index in \(H\) and is normal in \(L\).
  The resulting finite conjugation action is subject to the restrictions from (16)–(18) above.

Indeed \(X(D-X)=(D-X)X=0\) by the zero product and its adjoint.
Both summands of \(D\) are nonzero positive elements by faithfulness, and \(D\in\mathbb CH\) is an affiliated unit.
The operator
\[
                          P=X D^{-1}
\]
is the support projection of \(X\) and the kernel projection of \(a\).
The ranges of the two positive summands are orthogonal with dense sum since \(D\) has zero kernel.
If \(p\) projects onto the closure of the range of \(X\), then \(pX=X\) and \(p(D-X)=0\), so \(pD=X\) and \(p=P\).
The same orthogonal decomposition gives \(\operatorname{ran}p=\ker(D-X)=\ker(a^*a)=\ker a\).
Thus \(0<\tau(P)<1\).

#### Recovering a normal lattice from the commutation

Put \(L=\langle H,\operatorname{supp}X\rangle\).
The projection and its trace are unchanged on passing to \(L\), by the expression \(XD^{-1}\) and restriction to the identity coset.
For \(g\in\operatorname{supp}X\), use the double coset \(HgH\), extending the [cyclic double-coset argument in C104 v3](Yin_C_A0104_v3.md#fourier-analysis-on-a-double-coset) to a lattice.
As a space with commuting left and right \(H\)-actions its complex span identifies with the group algebra of
\[
       M_g=(H\times H)/\{(h,k):h g k=g\}
\]
by mapping \((h,k)\) to the label \(h g k\).
The component of \(X\) there is nonzero and is killed by the difference of the two copies of \(D\), by \(DX=XD\).
Split \(M_g\) as a free abelian group times its finite torsion subgroup and take a character of the latter on which the component is nonzero.
Such a character exists by Fourier inversion on the finite subgroup.
In that component, a Laurent polynomial domain, the two copies of \(D\) must coincide.

Each copy of \(H\) injects even after killing the torsion subgroup, since it injects into \(M_g\) by cancellation at \(g\) and is torsion-free.
Consequently each exponent from one support matches exactly one from the other, and the absolute values of the matching coefficients agree because the character factors have modulus one.
Writing \(\lambda_g,\rho_g\) for the two embeddings into the free quotient of \(M_g\), the two images of \(H\) coincide, since the matched supports generate them.
The automorphism \(T_g=\lambda_g^{-1}\rho_g\) permutes \(\operatorname{supp}D\) with the stated weights.
If \(N_g\) kills the torsion subgroup of \(M_g\), then for every \(h\in H\) we get
\[
                         g h^{N_g}g^{-1}=T_g(h)^{N_g}.
\]
Take a common multiple \(N\ge1\) of these finitely many \(N_g\).
Thus \(H^N\) has finite index in \(H\), is normal in \(L\), and the action of \(L/H^N\) on it has finite image \(F\) inside the stated symmetry group.
That symmetry group is finite because the support spans the rational vector space.

#### Applying the denominator test

The denominator \(D\) can be replaced by a single denominator in \(\mathbb C[H^N]\).
Use
\[
       s=\prod_{\chi\in\widehat{H/H^N}}
                   \left(\sum_{h\in H}\chi(h)D_h h\right)
                    \in\mathbb C[H^N]\setminus\{0\} ,
\]
where \(D_h\) denotes the coefficient at \(h\).
Each factor is a character twist of the nonzero \(D\) in a domain, and the product is fixed by all the twists, giving the indicated support.
The trivial factor is \(D\), so \(Ps\) is finite.

If \(|F|\le2\), the involution result gives an integer trace, impossible.
The same contradiction follows from any (16) for \(Q=L/H^N\) with \(\gcd(|F|,k d(J))=1\) and finite \(d(J)\), or from the finite tests (18) with \(\gcd(|F|,kd)=1\).
In particular (18) with the identity map requires a noninteger rank over \(L/H^N\) in the stated finite collection.
This quotient can have torsion.

Finally each unitary character of \(L\) must annihilate \(s\) by the preceding augmentation test.
At least one factor therefore vanishes, and the factors are exactly the values of \(D\) at the extensions described above.
If \(N=1\), use the trivial character and \(\varepsilon D=|\varepsilon a|^2+|\varepsilon b|^2\) in the original group to obtain the assertion about the two augmentations.

### Removing denominators outside a subgroup

The following argument applies even when \(H\) is not normal.
Let \(H\) be finitely generated free abelian and let \(P\) be any orthogonal projection with \(Ps\in M_n(A)\) for \(0\ne s\in B\).
Let \(J\ge H\) with \([J:H]<\infty\).
Conclusion (2) holds if the Fourier support of \(P\) outside \(J\) is finite.
Here are three sufficient conditions, any one of which suffices.

1. For each \(g\notin J\), the intersection \(H\cap gHg^{-1}\) is trivial.
2. The commensurator of \(H\) in \(G\) is contained in \(J\), and the differences of exponents of every irreducible Laurent factor of \(s\) span \(H\otimes_{\mathbb Z}\mathbb Q\) over \(\mathbb Q\).
   The commensurator consists of \(g\) for which \(H\cap gHg^{-1}\) has finite index in both groups.
3. The subgroup \(H\) is normal and for every \(g\notin J\) the Laurent polynomials \(s^*\) and \(gsg^{-1}\) have no common nonunit factor.

In the first condition \(H\) can even be an arbitrary torsion-free abelian subgroup if \(J=H\).
In particular (2) holds for all the actual kernels from (1) for any malnormal abelian \(H\).
This argument uses finite projective resolutions in the manner of the [passage from a preserved module to projectives in C439](Yin_C_A0439_v1.md#the-index-divides-the-size).
It needs no ambient tree action.

#### A preserved module

Write \(P=P_J+D\), taking subgroup expectation for \(P_J\) and assuming \(D\) has finite support.
Then \(P_J s\) and \(s^*P_J\) are matrices over \(R=\mathbb CJ\).
As right modules put
\[
 L=R^n+P_JR^n\subseteq (s^*)^{-1}R^n,\qquad
 L_A=A^n+PA^n=A^n+P_JA^n.
\]
The last equality uses \(D\in M_n(A)\).
Multiplication identifies \(L\otimes_R A\) with \(L_A\), by left multiplication with \(s^*\) on the containing module and freeness of \(A\) as a left \(R\)-module.
The idempotent \(P\) preserves \(L_A\) since \(P^2=P\).

Choose a normal finite-index subgroup \(H'\) of \(J\) contained in \(H\) by intersecting the finitely many conjugates.
Write \(B'=\mathbb CH'\), \(K'=\operatorname{Frac}B'\).
Over \(B'\), the module \(L\) is finitely generated since it is finitely generated over \(R\) and \(R\) is finite free over \(B'\).
It has a resolution by finitely generated projectives of length at most \(\operatorname{rank} H'\).
Indeed a Laurent polynomial algebra on \(r\) generators is Noetherian and has global dimension at most \(r\), by [The Stacks Project, Lemma 10.31.1](../literature/pdf/The26b/00FM--20261101.html#00FN) and [Proposition 10.114.2](../literature/pdf/The26b/00OO--20261101.html#00OQ).
For the dimension bound restrict a module to the polynomial algebra and localize its projective resolution back.
The cited statements were checked on 13 December 2026 UTC in the retained section copies and on the official pages for [Noetherian rings](https://stacks.math.columbia.edu/tag/00FM) and [polynomial global dimension](https://stacks.math.columbia.edu/tag/00OQ).

Construct a resolution by finite free \(R\)-modules until this length, keeping the last kernel.
Every kernel is finitely generated by Noetherianity over \(B'\).
The last one is projective over \(B'\) by dimension shifting and hence over \(R\) by finite-index averaging.
Indeed for a \(B'\)-linear section \(u\) of an \(R\)-linear surjection onto the kernel, average \(v\mapsto u(vg)g^{-1}\) over the cosets \(gH'\).
The terms are independent of representatives, and left translation permutes the cosets, giving \(R\)-linearity.
This applies to \(L\) itself for length zero.

On extension to \(U\) this resolution has zero positive homology and its degree-zero multiplication map is an isomorphism onto \(U^n\).
To see this first restrict it to \(B'\) and localize to \(K'\).
The inclusions \(R^n\subset L\subset (s^*)^{-1}R^n\) become equalities because the outside two modules are free of the same finite \(B'\)-rank.
Extension further to \(U\) over the field \(K'\) remains exact.
Tensor over \(R\) is the summand of tensor over \(B'\) obtained by averaging the diagonal operators \(v\otimes w\mapsto vg\otimes g^{-1}w\) for \(gH'\in J/H'\).
Indeed the operators are well defined by normality, and the extra balancing relations for \(R\) give exactly their coinvariants, identified with invariants by averaging.
This proves the positive homology assertion.
In degree zero the isomorphism \(R^n\otimes_{B'} U\to L\otimes_{B'} U\) commutes with the averages, so it induces \(U^n=R^n\otimes_R U\simeq L\otimes_R U\), with inverse multiplication.

Induce the resolution from \(R\) to \(A\) by freeness.
It gives a finite projective resolution of \(L_A\), still exact in positive degrees after extension to \(U\), with multiplication identifying \(L_A\otimes_A U\) with \(U^n\).
These properties pass to the summand \(PL_A\), resolving \(PU^n\) after extension.
For the finiteness assertion, a summand has projective dimension at most the length of the given resolution and is finitely generated.
Choose finite free covers of both summands and add them.
The combined kernel has a finite projective resolution of length one less if the original length was positive.
Indeed the pullback of this cover and the initial projective cover from the resolution is the direct sum of either kernel and the other source, by splitting over each source.
In this comparison a finite projective summand can be removed from a resolved module by splitting off its lift from the first term.
Induction now applies to the two kernels separately, starting with direct summands of finite projectives.
The positive homology assertion passes by additivity of Tor, and multiplication intertwines \(P\).

The dimension of \(PU^n\) is thus the alternating sum of the dimensions of extensions of finite projectives over \(A\).
Each term is integral by [the torsion-free consequence of the Bass support theorem](../audits/literature/Ope26g/Yin_U001.md#ope26g-u001).
This proves (2).

#### Separation on double cosets

By (1) and the adjoint, the support of \(P\) lies in finitely many left \(H\)-cosets and also in finitely many right \(H\)-cosets.
Inside \(HgH\), an intersection of such cosets is, if nonempty, a translate of \(H\cap gHg^{-1}\), using commutativity of \(H\).
Thus condition 1 gives the required finiteness outside \(J\).
If \(H=J\) is not finitely generated, first obtain \(P=P_H+D\) with \(D\) finite by the same argument.
The expression \(P_H=(P_H s)s^{-1}\) then places \(P_H\) over the finitely generated subgroup of \(H\) generated by the supports of \(P_H s,s\), to which the preserved module argument applies.

For condition 2 fix \(g\notin J\).
The coefficient matrix \(f=\mathbb E_H(g^{-1}P)\) has \(fs\) over \(B\).
Its Fourier support in \(H\) lies in finitely many cosets of \(T=H\cap g^{-1}Hg\) because \(P\) is supported on finitely many right \(H\)-cosets.
Here \(T\) has strictly smaller rank than \(H\), as both intersecting groups have the same finite rank.
In fact if it had full rank, it would have finite index in each, putting \(g\) in the commensurator.

This same coefficient matrix has a denominator in \(\mathbb CT\).
Write it as a sum over its occupied \(T\)-cosets with unknown coefficients in \(\mathcal N(T)\).
The equation \(fs=a\) for the known finite matrix \(a\) gives a finite linear system over \(\mathbb CT\) by taking coefficients at all output cosets, including those of \(a\).
Its matrix has full column rank over \(\operatorname{Frac}(\mathbb CT)\), since a nonzero kernel column would give a nonzero element of \(K\) killed by \(s\).
Inverting a nonsingular maximal minor recovers all the unknowns in \(\operatorname{Frac}(\mathbb CT)\).
Thus the reduced denominators of entries of \(f\) divide both \(s\) and a nonzero member of \(\mathbb CT\).
Every Laurent factor of the latter has all exponent differences in the rational span of \(T\).
Indeed the width in any integral linear functional vanishing on \(T\) is additive on products by multiplication of the extreme parts in a domain, and the total width is zero.
By condition 2 the reduced denominators must be units.
So the Fourier support on \(gH\) is finite.
Only finitely many such cosets occur.

Under condition 3 write the term on \(Hg=gH\) as \(f g\), now with the coefficient on the left.
Both \(s^* f\) and \(f(gsg^{-1})\) have entries in \(B\), by applying the two denominator equations on this coset.
Unique factorization and coprimality give \(f\in M_n(B)\).
This proves the third sufficient condition.

### What integrality on projectives and free flags alone permit

The [free flag theorem](Yin_C_A0423_v1.md#square-zero-matrices) and integrality on all finite projectives do not by themselves imply (2) for arbitrary one-sided denominators in a ring.
The following algebra tests exactly these two properties together.
It is not a group algebra example.

Let \(V_j=\mathbb C[t^{1/2^j}]_{(t^{1/2^j})}\) for \(j\ge0\), \(V=\bigcup_j V_j\), and \(\mathfrak m=\{f\in V:f(0)=0\}\).
Set
\[
                   R=\mathbb C I_2+M_2(\mathfrak m)\subset M_2(V).
\]
One can evaluate the rational functions in positive real \(t\) on \((0,1)\) as measurable functions, ignoring their finitely many poles.
Use Lebesgue probability and the normalized matrix trace in size two.
Thus the embedding is in an affiliated algebra, with conjugate transpose as involution.
For every finite matrix over \(R\) the trace dimension of its image is half the generic matrix rank over \(\operatorname{Frac}V\), by the minors test in a single \(V_j\).
An idempotent over \(R\) has generic rank equal to its rank at zero, since its ordinary matrix trace is that rank as a constant rational function.
At zero each block is scalar, so the rank is even.
Consequently all finite projectives have integral dimension.

Every finite square-zero matrix \(d\) over \(R\) is a product \(UW\) over \(R\) with \(WU=0\).
Here is the factorization.
An element of \(R\) whose residue at zero is a nonzero scalar matrix is a unit by matrix inversion in \(V_j\), with scalar inverse residue.
If the residue differential is nonzero, choose a vector \(v\) whose residue and the residue of \(dv\) are independent.
Lift a completion of this pair to a basis.
The lifted columns with \(v,dv\) are a basis over \(R\) by the same inversion argument on the full block matrix.
The submodule on the pair is a differential summand.
Indeed, for the coordinate functional \(b\) equal to one on \(dv\) and zero on the other basis vectors, the map \(w\mapsto v b(dw)+(dv)b(w)\) is a retraction commuting with \(d\).
Its kernel is free on the complementary generators after subtracting their images under the retraction.
Repeat until the remaining differential \(D\) has all entries zero at zero.
On the removed pairs take \(U\) to be projection onto the \(dv\)-coordinate and \(W=d\).

Regard the remaining \(D\) as an ordinary square matrix over some \(V_j\), a localization of a principal ideal domain.
Its image is free as a submodule of a finite free module, so its kernel is a direct summand.
Take a projection \(Q\) onto that kernel, giving \(QD=D\) and \(DQ=0\).
With \(a=t^{1/2^{j+1}}\), the matrices
\[
                             U=aQ,\qquad W=a^{-1}D
\]
have entries vanishing at zero since every entry of \(D\) is divisible by \(a^2\) in \(V_j\).
Regroup the entries into two-by-two blocks.
These are matrices over \(R\) with the required products.
Taking direct sums and conjugating back gives the assertion.
The [three-level construction in C423](Yin_C_A0423_v1.md#why-the-two-variable-class-need-not-persist) now gives a free flag retraction for every such differential, uniformly in its size.

Nevertheless \(t e_{11}\) and \(t e_{22}\) are nonzero elements of \(R\) with zero product, using the ordinary matrix units \(e_{ij}\).
The kernel projection of the second is \(e_{11}=(t e_{11})(tI_2)^{-1}\), with trace dimension \(1/2\).
The model carries neither the coefficient support of a regular group representation nor the corresponding conjugacy class identities used above.
Thus a deduction from just the two stated properties would miss an essential input even if it used a bound of three on all flag lengths.

### Source scope and remaining question

On 13 December 2026 UTC the search compared the finite-support, nilpotent class trace and central fiber calculations above with the [central character computation in C354](Yin_C_A0354_v1.md#the-regular-trace-at-a-central-character).
The external search covered the Bass trace conjecture, twisted group algebras, central localization and central extensions in the Atiyah conjecture.
The usable support theorem for ordinary group algebras was already available in the cited preprint and its review.
The search did not supply the finite-order calculation (3)–(4) for this application.
The further search covered rational summability, partial fractions on orbits of poles, monomial actions and Frobenius splitting.
The [Chen–Singer comparison](https://doi.org/10.1016/j.jalgebra.2014.03.023) uses the statement and decomposition checked on printed pages 326–327 of the 2014 journal article, pages 8–9 in the author copy.
It concerns scalar shifts and supplies context for (8), with no dependence on its criteria in the proofs above.
The elementary projection in (10) is given directly on the exponent classes for the indicated finite separable extension.
No priority claim is made.
The argument does not assert that a kernel projection has finite coset support.
In particular there is no general reduction here from a single inverse between two group-ring factors to the condition in (1), or from a general scalar zero product to a projection with the denominators used above.

## Assessment history

### Decision abelian-denominators

| Field | Value |
| --- | --- |
| date | 2026-12-13T08:00 |
| status | open |
| reason | The projection, reduction, finite tests, support criteria and zero-product arguments await independent review including the precise source uses. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Projection integrality for the stated denominators and subgroups, signed and virtually triangular cases, finite tests and degree bounds, zero products and the ring example. |
| argument | [Proof](#argument) | Whole proof including (1)–(23), reduction of rational functions, cyclic transports and specialization, restriction by finite index, quotient matrices, support alternatives, lattice and model. |
| dependency | [Cyclic words](Yin_C_A0383_v1.md#exact-classical-input-and-scalar-reduction) | Reduction of powers and the finite characteristic comparison. |
| dependency | [Bass support theorem](../audits/literature/Ope26g/Yin_U001.md#ope26g-u001) | OpenAI, Theorem 1.1 at the retained edition, for ordinary complex group-ring class sums and the torsion-free projective trace consequence. |
| dependency | [Nullstellensatz](../audits/literature/The26b/Yin_U002.md#residue-fields-of-finite-type-algebras) | Weak Nullstellensatz for preservation of finite coefficient tests including irreducibility. |
| dependency | [Rank groups](Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) | Affiliated images, projection trace groups and support dimensions. |
| dependency | [Coset matrices](Yin_C_A0399_v4.md#coset-matrices-and-finite-index) | Restriction of scalars and change of the unnormalized group trace. |
| dependency | [Polynomial coefficients](Yin_C_A0393_v1.md#polynomial-coefficients-with-a-finite-action) | Dickson's lemma and finite exponent tests in the leading ideal comparison. |
| dependency | [Noetherian rings](../literature/pdf/The26b/00FM--20261101.html#00FN) | The Stacks Project, Lemma 10.31.1 for a finite polynomial extension of a field. |
| dependency | [Global dimension](../literature/pdf/The26b/00OO--20261101.html#00OQ) | The Stacks Project, Proposition 10.114.2 and localization to Laurent polynomials. |
| support | [Bass proof inspection](../audits/reviews/Yin_R_A0308_v1.md#support-theorem) | Retained inspection of the precise support theorem used above. |
| support | [Projection at a direct factor](Yin_C_A0400_v1.md#recovering-the-bounded-coefficients-of-a-kernel) | Comparison to the finite-support argument. |
| support | [Rational differences](../literature/pdf/CS14--author.pdf#page=8) | Chen and Singer, printed pp. 326–327, equation (3), Definition 2.5 and Proposition 2.7 as comparison only. |
| support | [Filtered dimensions](Yin_C_A0433_v1.md#the-dimension-over-the-rational-function-division-ring) | The earlier leading term comparison and the change to row segments here. |
| support | [Double cosets](Yin_C_A0104_v3.md#fourier-analysis-on-a-double-coset) | Comparison for the support of a zero product with an abelian sum of squares. |
| support | [Preserved modules](Yin_C_A0439_v1.md#the-index-divides-the-size) | Earlier method for projective summands. |
| support | [Square-zero matrices](Yin_C_A0423_v1.md#square-zero-matrices) | Scope of the free flag comparison, with a separate proof for the model. |

### Decision reviewed-abelian-denominators

| Field | Value |
| --- | --- |
| date | 2026-12-13T08:19 |
| status | proved |
| reason | The independent review verifies the projection, support, degree, specialization and zero-product arguments under the respective hypotheses. It checks the three-level construction used in the example and the scope of the Bass support input for ordinary complex group rings. The support premise is not automatic and the weaker filtration alone gives the stated tests. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Projection integrality for the stated denominators and subgroups, signed and virtually triangular cases, finite tests and degree bounds, zero products and the ring example. |
| argument | [Proof](#argument) | Whole proof including (1)–(23), reduction of rational functions, cyclic transports and specialization, restriction by finite index, quotient matrices, support alternatives, lattice and model. |
| dependency | [Cyclic words](Yin_C_A0383_v1.md#exact-classical-input-and-scalar-reduction) | Reduction of powers and the finite characteristic comparison. |
| dependency | [Bass support theorem](../audits/literature/Ope26g/Yin_U001.md#ope26g-u001) | OpenAI, Theorem 1.1 at the retained edition, for ordinary complex group-ring class sums and the torsion-free projective trace consequence. |
| dependency | [Nullstellensatz](../audits/literature/The26b/Yin_U002.md#residue-fields-of-finite-type-algebras) | Weak Nullstellensatz for preservation of finite coefficient tests including irreducibility. |
| dependency | [Rank groups](Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) | Affiliated images, projection trace groups and support dimensions. |
| dependency | [Coset matrices](Yin_C_A0399_v4.md#coset-matrices-and-finite-index) | Restriction of scalars and change of the unnormalized group trace. |
| dependency | [Polynomial coefficients](Yin_C_A0393_v1.md#polynomial-coefficients-with-a-finite-action) | Dickson's lemma and finite exponent tests in the leading ideal comparison. |
| dependency | [Noetherian rings](../literature/pdf/The26b/00FM--20261101.html#00FN) | The Stacks Project, Lemma 10.31.1 for a finite polynomial extension of a field. |
| dependency | [Global dimension](../literature/pdf/The26b/00OO--20261101.html#00OQ) | The Stacks Project, Proposition 10.114.2 and localization to Laurent polynomials. |
| support | [Bass proof inspection](../audits/reviews/Yin_R_A0308_v1.md#support-theorem) | Retained inspection of the precise support theorem used above. |
| support | [Projection at a direct factor](Yin_C_A0400_v1.md#recovering-the-bounded-coefficients-of-a-kernel) | Comparison to the finite-support argument. |
| support | [Rational differences](../literature/pdf/CS14--author.pdf#page=8) | Chen and Singer, printed pp. 326–327, equation (3), Definition 2.5 and Proposition 2.7 as comparison only. |
| support | [Filtered dimensions](Yin_C_A0433_v1.md#the-dimension-over-the-rational-function-division-ring) | The earlier leading term comparison and the change to row segments here. |
| support | [Double cosets](Yin_C_A0104_v3.md#fourier-analysis-on-a-double-coset) | Comparison for the support of a zero product with an abelian sum of squares. |
| support | [Preserved modules](Yin_C_A0439_v1.md#the-index-divides-the-size) | Earlier method for projective summands. |
| support | [Square-zero matrices](Yin_C_A0423_v1.md#square-zero-matrices) | Scope of the free flag comparison, with a separate proof for the model. |
| dependency | [Three-level construction](Yin_C_A0423_v1.md#why-the-two-variable-class-need-not-persist) | The three-level free flag and retraction for an arbitrary ring when the two matrix products have the specified values. |
| review | [Whole independent finding](../audits/reviews/Yin_R_A0399_v1.md#abelian-denominators) | All statements, whole proof, input checks and scope of the quotient tests and model. |

## Current assessment

[Selected decision](#decision-reviewed-abelian-denominators)
