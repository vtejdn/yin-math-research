---
author: Yin
---

# A circle test and simultaneous translations give one spectrum for rings and operator algebras

Which observations must be simultaneous to recognize a product?
On 29 December 2026 UTC I combined the tests of [S116](../strategies/Yin_S_A0116.md#route) for the [unified reconstruction question](../tasks/Yin_T_A0009_v6.md#contract).
Two suffice when addition is given.
Three suffice even to recover addition.
In the complex analytic case, fixing the values of the same observations on scalar matrices produces the state and Bloch tests.

## Statement

### The base definition

Let \(\mathbb T=\mathbb R/\mathbb Z\).
Use a nonempty compact Hausdorff space \(X\), a continuous function \(e:X\to\mathbb T\) and a preorder on triples, with principal lower sets \(P(v)\).
The points are \(X_\bullet=\{e\ne0\}\) with subspace topology.
The following rules give the structure on them.

* Form the continuous selfmaps \(T\) taking every triple \(v\) into \(P(v)\), acting entrywise.
  Call this family \(\mathscr T\).
  Require the functions \(eT\) to separate \(X\), and \(eS=eT\) to imply \(S=T\).
* Read \(x+y=z\) when \(e(u)+e(v)=e(w)\) for every \((u,v,w)\in P(x,y,z)\).
  Require sums to exist for every \(x,y\) and each lower set to be closed under coordinatewise sums.
* Require \(P(v)=\overline{\{Tv:T\in\mathscr T\}}\).

Arrows from \(Y_\bullet\) to \(X_\bullet\) are restrictions of continuous maps \(f:Y\to X\) with
\[
           e_X f=e_Y,\qquad P_X(fv)\subseteq f^{\times 3}P_Y(v).
 \tag{1}
\]
Use ordinary composition.
Sections are the functions \(a=eT_a\) restricted to \(X_\bullet\).
They have unique extensions of that form.
Their ring operations are
\[
             (a+b)(x)=a(x)+b(x),\qquad 1=e,\qquad
             (ab)(x)=a(T_b x).
 \tag{2}
\]
Here and below evaluation in the envelope uses the extension.

For a unital associative ring \(A\), form the dual of its discrete additive group and set
\[
 \begin{split}
 X&=\operatorname{Hom}_{\mathbb Z}(A,\mathbb T),\quad e(x)=x(1),\\
 (T_b x)(a)&=x(ab),\qquad
                   P(v)=\overline{\{T_b v:b\in A\}} .
 \end{split}
 \tag{3}
\]
Use pointwise convergence and retain only the data in the definition.
This is \(\operatorname{Spec}_{\rm uni}(A)\).

**Reconstruction theorem.**
The spaces just defined, with (1), are contravariantly equivalent to all unital associative rings and unital homomorphisms.
Evaluation gives natural isomorphisms
\[
 A\ \cong\ \Gamma_{\rm adm}(\operatorname{Spec}_{\rm uni}(A)),
 \qquad X\ \cong\ \widehat{\Gamma_{\rm adm}(X_\bullet)_{\rm add}} .
 \tag{4}
\]
The right identification recovers the function and comparison as well.
The zero ring has the unique empty spectrum up to isomorphism.
If the compact group law is given, use just the projection of \(P\) to two slots and the [binary axioms of C2346](Yin_C_A2346_v1.md#spaces-sections-and-arrows).
In that presentation require additive envelope maps satisfying the two-slot version of (1).
These arities are sharp for the simultaneous orbit construction.

### Independent choices on the same space

Use the recovered compact group.
Write \(\mathscr L\) for the commutant of \(\mathscr T\) among continuous group endomorphisms and \(L_a\) for the unique member with \(eL_a=a\).
The following additions give contravariant equivalences for the corresponding enriched rings.
Choose any compatible combination.
Arrows still satisfy (1) and preserve the chosen data as specified below.

1. For a commutative unital ring \(k\) take a unital ring action \(\lambda\mapsto c_\lambda\in\mathscr T\cap\mathscr L\).
   It recovers \(k\)-algebras, with \(\lambda a=a\circ c_\lambda\).
2. For involutive rings take a continuous additive involution \(j\) fixing \(e\) by pullback with \(j\mathscr T j=\mathscr L\).
   It gives \(a^*=a\circ j\).
   Combine with scalars with prescribed involution by requiring \(jc_\lambda j=c_{\lambda^*}\).
   The associated matrix preorders have sums of Hermitian squares as their minimum.
   Larger cones and their properness can be prescribed by [C2351, structural choices](Yin_C_A2351_v1.md#structural-choices).
3. For unit balls choose subsets \(K_{p,n}\subset X^{pn}\), at size one or at all rectangular sizes.
   With circle pairing \(\langle A,x\rangle=\sum a_{ij}(x_{ij})\), take polars on either side by testing membership of all pairings in the closed arc \([-1/4,1/4]\bmod\mathbb Z\).
   Require \(K_{p,n}=K_{p,n}^{\circ\circ}\).
   For the normed choices over \(\mathbb R\) or \(\mathbb C\), require \(K_{p,n}^\circ\) to be convex, balanced, absorbing and the closed unit ball of its definite gauge.
   The precise norm tests are given below.

Arrows intertwine the chosen scalar operators and reversals.
Pullback takes specified cones into specified cones.
For each selected ball require \(f\) to send \(K^Y_{p,n}\) into \(K^X_{p,n}\) entrywise.
These are respectively linearity, preservation of adjoints, preservation of order and contractivity at the chosen sizes.
None of the algebraic choices requires a norm.
Complex norms require the complex action and can be used without a reversal.

### Norms and normalized observations

Use \(\|1\|=1\) for the nonzero normed cases.
Require submultiplicativity for all products of the chosen sizes and norm at most one for rectangular partial permutation matrices at those sizes.
This gives unital normed and matrix-normed algebras.
Completeness in size one gives the Banach condition there.
For unital complex operator algebras take all sizes, completeness and
\[
           \|A\oplus B\|=\max(\|A\|,\|B\|),\qquad
           \|S1\|\le\|S\|_{2\to2}
                  \quad\text{for scalar matrices }S.
 \tag{5}
\]
The arrows give precisely unital completely contractive complex algebra homomorphisms.
Empty matrices have norm zero.
For the \(C^*\) case require also a reversal conjugating complex scalars and
\(\|a^*a\|=\|a\|^2\).
In fact the complete algebra norm in size one and this identity already force all the compatible matrix norms and the canonical positive cones.

For the operator algebra choice, write \(F_n\) for the part of \(K_{n,n}\) satisfying
\[
       \langle S1,x\rangle=\frac{\operatorname{Re}\operatorname{Tr} S}{4n}
                            \pmod{\mathbb Z}\quad(S\in M_n(\mathbb C)),
                     \qquad n\ge1 .
 \tag{6}
\]
Here \(\operatorname{Tr}\) is unnormalized.
Each \(x\in K_{n,n}\) gives a unique complex functional \(\varphi_x\) of norm at most one with
\(\langle A,x\rangle=\operatorname{Re}\varphi_x(A)/4\bmod\mathbb Z\).
Give the sets their resulting affine structures.
The maps
\[
                       \Phi_x(a)_{ij}=n\varphi_x(E_{ij}a)
 \tag{7}
\]
for \(x\in F_n\) are exactly the unital completely contractive linear maps to \(M_n(\mathbb C)\), with pointwise topology.
The whole family on the unital vector space determines even the product and the minimal generated \(C^*\)-cover.

On the \(C^*\) specialization keep just
\[
   K=F_1,\qquad
   \mathcal G=\{\rho\mapsto[a\mapsto\operatorname{Tr}(\rho\Phi_x(a))]:
                     x\in F_2\},\qquad \rho\in B^3=S(M_2(\mathbb C)).
 \tag{8}
\]
Use density matrices of trace one.
This pair alone determines the entire enriched space.
Its exact intrinsic image is that of [C1281 v2](Yin_C_A1281_v2.md#decision-reviewed-bloch-ball-noncommutative-gelfand) with axioms (G1), (G2), (G3a), (G3b).
For continuous complex affine functions on \(K\), with pointwise conjugation as adjoint, write \(Q(f)\) for the least real continuous affine \(h\) such that
\[
                    \Phi(h)\ge\Phi(f)^*\Phi(f)
                          \quad\text{for every probe}.
\]
Here \(\Phi(f)\) is the matrix representing the pullback of \(f\) to \(B^3\) in the trace pairing.
With \(\widehat a(\varphi)=\varphi(a)\) we have
\[
 Q(\widehat a)=\widehat{a^*a},\qquad
 \frac14\sum_{j=0}^3\mathrm i^j Q(\widehat b+\mathrm i^j\widehat{a^*})
                                      =\widehat{ab}.
 \tag{9}
\]
In particular this is the ordered product in (2).

The equivalence has two versions for arrows.

* A continuous affine map on the state spaces carrying probes to probes by composition represents exactly a unital complex-linear \(2\)-positive map in the reverse direction.
  On the compact envelopes use continuous **additive** maps preserving \(e\), intertwining complex scalars and carrying \(F_1,F_2\) into the corresponding sets entrywise.
  The inclusion in (1) is relaxed in this category.
* Requiring pullback to preserve \(Q\) gives exactly the unital \(*\)-homomorphisms.
  This amounts to reinstating (1).

For conventions allowing the zero algebra, adjoin the singleton envelope with its unique choices, all gauges zero, \(F_n=\varnothing\) and pair \((\varnothing,\varnothing)\).
Use the norm-one and nonempty Bloch axioms only on the other objects.

### Forgetful comparisons

On the base spaces the kernels of rectangular arrays of \(\mathscr T\) give the compact convex space of normalized Sylvester matrix ranks \(\mathbb P(A)\).
On the \(C^*\) spaces the normalized set \(F_1\) and the equalities of left and right translations on its paths give the states \(S(A)\) and tracial states \(T(A)\).
The formulas below identify the corresponding scale-zero and scale-one spectra of [C1258 v2](Yin_C_A1258_v2.md#decision-reviewed-compatible-spaces-and-minimal-valuations).
The comparisons are functors on spaces with (1), with the corresponding enrichments for the analytic comparisons.
For the larger \(2\)-positive category the state comparison persists.
Trace and rank restriction need not persist.

## Argument

### Rigidity and the extent of reconstruction

By [C2448](Yin_C_A2448_v1.md#statement), the sum test embeds \(X\) as a closed additive subset of a product of circles via the functions \(eT\).
It is a group by compactness.
Every member of \(\mathscr T\) preserves the sums by transitivity.
Every lower set is a subgroup, so pointwise differences and composition make \(\mathscr T\) a ring.
The unit test identifies this ring additively with the entire continuous character group, by the two separations.
Evaluation and the density axiom recover exactly (3).
In particular all auxiliary maps used here are defined by the data.

For the other direction, the projection of (3) onto a pair is independent of the last entry by compactness.
For \(L_a x\) given by \((L_a x)(b)=x(ab)\), the orbit of \((x,L_a x)\) lies in the closed graph of \(L_a\).
Consequently every admissible map commutes with every \(L_a\).
The unit value \(eT\) then forces \((Tx)(a)=eT(L_a x)\).
This is the [binary rigidity argument of C2346](Yin_C_A2346_v1.md#from-a-ring-to-a-space), which also identifies the entire commutant with the \(L_a\).
Thus the functions \(eT\) are exactly the evaluations by ring elements.
This proves (4), including the reverse construction when the compact group and binary axioms are used.
For \(e\ne0\) each point in its kernel is a difference of two visible points, explaining uniqueness of extensions.
For \(e=0\) separation gives a singleton.

The inclusion in (1) transports the test for sums, so every such \(f\) is additive.
The projected inclusion gives a unital ring map by [C2346](Yin_C_A2346_v1.md#why-arrows-use-an-inclusion).
Conversely, for a unital homomorphism \(h:A\to B\), \(f(x)=x\circ h\) satisfies \(T_a f=f T_{h(a)}\).
Compactness gives (1).
These are inverse operations, respecting composition and evaluation, even for the unique map from a ring to the zero ring.
Equality in (1) characterizes surjections.
Requiring equality would lose proper field inclusions.

This also verifies the absence of input coordinates from the axioms.
The only target for individual section functions is the same circle for all rings.
Neither a system of coordinates indexed by \(A\) nor a multiplication table is furnished.
The observers \(T\) arise by comparing triples before we have a group law.
All the ball data are subsets of finite powers of this space.
The operations in the structural choices act on it.
Only the prescribed scalar ring, where used, is an external coefficient choice.

For clarity the following tests distinguish maximality of the ring class from minimality of the observations.

* Exchanging \(\mathscr T\) and \(\mathscr L\) in (3) gives the opposite ring.
  Isomorphism after exchange is equivalent by (4) to an anti-isomorphism of the ring to itself.
  In the algebra over \(\mathbb F_2\) of diagonal entries and positions \(12,13\) in size three, the nilpotents form a square-zero ideal whose left and right annihilators have dimensions four and three.
  Thus forgetting the orientation can lose the ring.
* By [C2346](Yin_C_A2346_v1.md#independence-and-information-lost-by-weaker-tests), singleton orbit closures coincide under an additive unit-preserving isomorphism of \(\mathbb Q(t)\) with \(\mathbb Q(\mathrm i)(t)\), although only the latter has a square root of \(-1\).
  By [C2448](Yin_C_A2448_v1.md#why-three-entries-matter), on the square-zero extension of \(\mathbb F_2\) by \(\mathbb F_2^3\), the binary relation without the group law admits all permutations of the seven nonzero linear forms, including nonadditive permutations.
* The [ideal and inverse tests in C2346](Yin_C_A2346_v1.md#ideals-poles-and-finite-tests) apply to every ring of sections.
  They recover the Jacobson radical by maximal left ideals and the Artinian conditions by descending chains.
  They distinguish the dual numbers over \(\mathbb F_p\) from \(\mathbb F_p\times\mathbb F_p\), retain simple matrix rings with no unital maps to fields, and distinguish the simple Noetherian domain \(A_1(\mathbb C)\) from \(D_1(\mathbb C)\) by the failure of the coordinate \(t\) to be a unit in the former.
  A square matrix is a unit exactly when its translation array is an automorphism.
  In the endomorphism ring of a countably infinite dimensional vector space, even \(I_2\) factors through a single column by splitting the basis in two.
  No normalized rank exists there and direct finiteness fails by the two shifts.
  Evaluation still separates every pair of sections.
* Commutativity means \(\mathscr T=\mathscr L\).
  For commutative rings, taking kernels of the section maps to fields and localizing on basic opens recovers the [ordinary affine scheme](Yin_C_A2346_v1.md#commutative-specialization), including its nilpotents in the structure sheaf.
  A circle-valued point itself need not define a prime ideal.

Thus none of these obstructions to smaller observations excludes a unital associative ring from the equivalence.

### Centrality, reversal and positivity

The unit test gives \(aT_b=bL_a\) as compositions, by (2).
It identifies \(\mathscr T\cap\mathscr L\) with the center.
The additive order of \(e\) under addition gives the characteristic, with infinite order read as zero characteristic.
This distinguishes a polynomial ring over \(\mathbb C\) from one over a field of characteristic two before any scalar choice.
Each central action gives exactly the chosen unital map \(k\to Z(A)\).
Conjugating by \(j\) interchanges the two families, so \(T_a\) goes to \(L_{a^*}\).
The latter compose in reverse order.
Conversely an involution gives \(jx=x\circ *\).
These claims, including exact intertwining under (4), are [C2351](Yin_C_A2351_v1.md#reading-the-operations).
An order choice there means additive monoids of Hermitian matrices containing the identities and closed under direct sums and rectangular congruences.
The involution and the two operations already read all these tests.
Requiring trivial intersection with the negative cone specifies properness.

Here are the classification tests even in the absence of a norm.
Use bare real-valued additive states or real-linear or complex-linear states in the respective scalar cases, Hermitian, normalized and nonnegative on squares.
For bare rings pass to \(B=\mathbb R\otimes_{\mathbb Z}A\), allowing a kernel, and for real or complex algebras put \(B=A\), using conjugation for complex scalars.
For each finite-valued \(r:B\to[0,\infty)\) put
\[
 P_r=\operatorname{cone}_{\mathbb R_+}
             \{x^*x,\ r(a)^2 1-a^*a:x,a\in B\}.
\]
By [C2351](Yin_C_A2351_v1.md#two-orders-of-testing-a-bound), statelessness is equivalent to \(-1\in P_r\) for **every** \(r\).
Replacing the second generators by all their congruences \(x^*(r(a)^21-a^*a)x\) tests bounded unital Hilbert space representations with the given bounds by exclusion of \(-1\).
When positivity on larger specified cones is desired it must be imposed in addition to positivity on squares.

For bounded indefinite representations adjoin \(s^2=1\) freely to \(B\), with \(s^\dagger=s,\ a^\dagger=s a^*s\).
By [C2388](Yin_C_A2388_v1.md#tests-and-consequences), exclusion of \(-1\) from sums of congruences in the enlarged algebra of
\[
             1,\qquad r(a)^2 1-a^\dagger a,\qquad
                          r(a)^2 1-a a^\dagger \quad(a\in B)
\]
is necessary and sufficient for a nonzero bounded representation with that symmetry and bounds, allowing definite cases.
The represented \(s\) gives the symmetry \(J\) in \(\pi(a^*)=J\pi(a)^\dagger J\).
Vary \(r\) for existence without fixed bounds.
Without boundedness every nonzero involutive ring has a faithful algebraic realization on \(A\oplus X\) with pairing \(y(a)+x(b)\) on \((a,x),(b,y)\).
Over either field one can instead use the algebraic antilinear dual and a nondegenerate indefinite Hermitian form, by [C2351](Yin_C_A2351_v1.md#what-positivity-can-miss).

The choices have genuine losses on omission.

* On the same ring \(\mathbb F_p\) the actions evaluating the scalar indeterminate in \(\mathbb F_p[t]\) at zero and at one are inequivalent.
  Conjugation of the complex field is a ring automorphism failing complex linearity.
* On \(M_2(\mathbb Z)\) transpose and the symplectic adjoint have fixed subgroups of ranks three and one, respectively.
  The latter makes \(-1\) a Hermitian square while the former has a normalized trace state.
  Omitting exchange of the translation families would even allow the identity on this noncommutative ring.
* In the real polynomial ring with trivial involution, adjoining \(t\) or \(-t\) to the squares as a positive generator gives distinct preorderings.
  In \(\mathbb R((z))\) the cone of squares is proper, but the squares \(z^{-2}-n\) for every positive integer \(n\) preclude any state.
  Thus properness alone cannot enforce the state condition.
* The complex algebra with \(u^*u=-1\) is nonzero and stateless.
  In [C2388](Yin_C_A2388_v1.md#two-different-obstructions) the unilateral shift with alternating symmetry gives even a faithful bounded indefinite representation.
  By contrast \(He_n=ne_n,\ Ue_n=e_{n+1}\) on finite sequences indexed by \(\mathbb Z\), with \(U^{-1}\) included, give an involutive algebra with vector states but no nonzero bounded indefinite representation.
  Indeed \([H,U^m]=mU^m\) contradicts \(m\le2\|\pi(H)\|\) after division by \(\|\pi(U)^m\|>0\).

These examples and the cone criteria use the separate scalar conventions of C2351.
They require no multiplication by \(\mathrm i\) in the real or bare cases.

### From the arc to Bloch probes

By [C2353](Yin_C_A2353_v1.md#reading-the-compact-sets) every chosen norm has exactly one such polar set, the real dual unit ball evaluated at one quarter scale modulo the integers.
Testing along an entire real line removes the ambiguity from reduction modulo one.
For complex scalars \(\ell=\operatorname{Re}\varphi\) gives \(\varphi(a)=\ell(a)-\mathrm i\ell(\mathrm i a)\).
The dual unit ball correspondence is a homeomorphism for pointwise convergence.
Polarity reverses inclusions, and
\(\langle h(A),x\rangle=\langle A,f^{\times pn}(x)\rangle\)
for section pullback \(h\).
This proves the assertion for contractive arrows in both directions.

The [representation argument in C2353](Yin_C_A2353_v1.md#representation-by-an-order-on-formal-tensors) gives unital completely isometric realizations as norm-closed operator algebras from (5) with the other norm hypotheses.
Every such concrete algebra satisfies the tests by operator multiplication and Hilbert direct sums.
In particular the upper triangular matrix algebras are included without requiring them to be closed under adjoints.
The [normalized subset calculation](Yin_C_A2353_v1.md#the-normalized-subset-reads-exactly-the-matrix-maps) gives precisely (6)–(7) with all their indicated maps.
In [C2357](Yin_C_A2357_v1.md#generated-covers) these maps recover the original product via the minimal generated cover.
The cover is natural under unital surjective complete linear isometries.
There is no assertion of extension to covers for arbitrary completely contractive homomorphisms.

The [norm examples of C2353](Yin_C_A2353_v1.md#what-the-norm-assumptions-detect) are important for the converse.

* On the same dual numbers \(z+wd\), the norm \(|z|+|w|\) and the representation \(d=E_{12}\) give inequivalent Banach algebra norms, only the latter an operator algebra norm.
* Matrix norms of scalar matrices acting between coordinate \(\ell^p\) spaces violate the Hilbert scalar bound for \(p\ne2\) by the two-entry row or column of ones.
  On the dual numbers \(\|Z\|_{2\to2}+\|W\|_{\rm HS}\) for \(Z+Wd\) violates the direct sum rule.
  Pulling back the matrix norms on the span of \(I,E_{12}\) by \(t\mapsto E_{12}/2\) on \(\mathbb C[t]/(t^2-1)\) violates the product bound.
  The polynomials on \([0,1]\) with supremum matrix norms lack completeness.
* For every \(N\ge1\) even the same unital algebra can have two [operator algebra structures](Yin_C_A2353_v1.md#no-bound-on-the-levels-is-universal) agreeing through level \(N\), with no completely isometric isomorphism.
  Their norms already differ at \(N+1\).
  Thus the two-level conclusion below needs its additional hypothesis.
* The isometric reversal \(a\mapsto Ja^*J\) for \(J=\operatorname{diag}(1,-1)\) on \(M_2(\mathbb C)\) fails the \(C^*\)-identity on a nonzero matrix with range in the line spanned by \((1,1)\).

In the compatible case [C2357](Yin_C_A2357_v1.md#the-selfadjoint-specialization) gives the unique operator matrix norms from the complete \(C^*\)-norm.
Each \(F_n\) consists exactly of unital completely positive maps into \(M_n(\mathbb C)\), equivalently unital \(n\)-positive maps there.
In particular \(F_1\) is the state space.
The domain of every map in (8) is itself (6) at size one for the matrix algebra of size two.
By [C2357](Yin_C_A2357_v1.md#reduction-to-two-sizes) this operation extracts the full pair of C1281 v2, including the pointwise topology.
The block Gram inequality bounds the square in (9) from above by \(\widehat{a^*a}\).
Compression to the span of \(\xi,a\xi\) in a faithful representation forces every affine majorant to dominate \(\|a\xi\|^2\) at the vector state for each unit \(\xi\).
A one-dimensional compression may be padded by a state.
This yields the least majorant and polarization gives (9).

Conversely [C1281 v2, Theorems 1 and 2](Yin_C_A1281_v2.md#decision-reviewed-bloch-ball-noncommutative-gelfand) recover the \(C^*\)-algebra of continuous complex affine functions with this product, the supremum of the probe norms and exactly the original states and probes.
Applying (3), the central action, reversal and polar rules therefore restores all the data.
By the [arrow comparison of C2357](Yin_C_A2357_v1.md#why-the-two-arrow-tests-differ) the two affine arrow tests correspond to the envelope tests in the statement, using additivity in the larger category and (1) in the smaller.
Transpose on \(M_2(\mathbb C)\) preserves the convex state space but fails the probe test because its second amplification takes the positive matrix \((E_{ij})\) to the flip, negative on antisymmetric tensors.
A vector state is completely positive and fails multiplicativity.
In particular the orientation and the arrow distinction both persist in size two.

The optional zero object has no normalized states, probes or ranks.
All the named algebra categories have a unique map from every object to the zero algebra, and no maps from it to nonzero objects.
The empty pair and singleton envelope give precisely the reversed arrows.
The zero vector space of functions on the empty state space recovers the zero algebra directly.

### Ranks, states and traces

For an array \(T_A:X^n\to X^p\) of translations, add the entries in each output coordinate.
On the kernels use [the three conditions of C2361](Yin_C_A2361_v1.md#equations-on-the-compact-group) for the normalized codimensions \(d_n\).
They impose normalization, reversed inclusion, product additivity and the inequalities for inverse images and block splittings.
The affine homeomorphism with \(\mathbb P(A)\) and transport along (1) are
\[
 r(A)=d_n(\ker T_A),\qquad
 f^\sharp N=\bigcap_{L\in\mathscr L_Y}((fL)^{\times n})^{-1}N,\qquad
 d^X_n(N)=d^Y_n(f^\sharp N).
\]
Here the matrix argument in \(r(A)\) ranges over all rectangular matrices of sections.
Indeed \(f^\sharp\ker T_A=\ker T_{h(A)}\).
At scale zero with exact factorization comparisons the tracial valuation is \(r\), and the bilateral pair is
\[
   V_{\rm L}(B,C)=r([B\ C])-r(B),\qquad
   V_{\rm R}(B',C')=r\binom{B'}{C'}-r(B').
\]

For a state \(\varphi\) take the path \(p(t)(a)=t\operatorname{Re}\varphi(a)\bmod\mathbb Z\).
The slopes, with the complex formula above, recover \(\varphi\).
By [C2351](Yin_C_A2351_v1.md#paths-and-state-tests) equality \(T_a p=L_a p\) for every \(a\) characterizes traces among these paths.
The path maps by \(f\circ p\).
At scale one on the \(C^*\) specialization with Hermitian-square comparisons use
\[
 \begin{split}
 V_{\rm L}(B,C)&=\sum_j\varphi(c_j^*(I+BB^*)^{-1}c_j),\\
 V_{\rm R}(B',C')&=V_{\rm L}((B')^*,(C')^*),\\
 V_\tau(A)&=(\operatorname{Tr}\otimes\tau)\log_2(I+A^*A)
 \end{split}
\]
for the columns \(c_j\) of \(C\), respectively for the tracial state \(\tau\).
By [C2361](Yin_C_A2361_v1.md#the-two-scales) these comparisons exhaust the indicated valuation spaces of C1258 v2 by natural affine homeomorphisms for the pointwise topologies.
For the \(C^*\) case the stabilized multiplier comparisons there give the same preorders.
This gives explicit functors on the enriched spaces, without any requirement that every point of the original spectrum itself be a state or rank.

Finally, by [C2361](Yin_C_A2361_v1.md#from-paths-and-ranks-to-scalar-valuations) the first vector state \(M_2(\mathbb C)\to\mathbb C\) pulls the scalar trace back to a nontracial state and takes equivalent rank-one projections to \(1,0\).
Direct entrywise substitution also misses the value of \(V_{\rm L}\) for the empty baseline and \(E_{21}\).
For \(2\)-positive arrows the action on bilateral observations at scale one proceeds through the state, explaining the stated limit on functoriality.

## Current assessment

[Selected decision](#decision-reviewed-unified-spectrum)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T20:44 |
| status | open |
| reason | The synthesis and the complete reconstruction chain for A0009 v6 await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Single definition, two arities, composable additions, analytic and scalar specializations with specified arrows. |
| argument | [Argument](#argument) | Evaluation, classification, necessity examples, equivalences, preservation and limits of each comparison. |
| dependency | [C2346](Yin_C_A2346_v1.md#decision-reviewed-pair-reconstruction) | Binary axioms, character and graph arguments, all arrows, ideals, localization, commutative specialization and boundary tests. |
| dependency | [C2448](Yin_C_A2448_v1.md#decision-reviewed-ternary-reconstruction) | Ternary presentation without a given additive group and its sharpness for these comparisons. |
| dependency | [C2351](Yin_C_A2351_v1.md#decision-reviewed-central-order-and-state-tests) | Central and involutive equivalences, orders, paths, state tests, algebraic realizations and separation examples. |
| dependency | [C2388](Yin_C_A2388_v1.md#decision-reviewed-bounded-krein) | Bounded indefinite representation criterion and two examples. |
| dependency | [C2353](Yin_C_A2353_v1.md#decision-reviewed-polar-balls-and-probes) | Polar balls, norm conditions, concrete representation, normalized maps and omission counterexamples. |
| dependency | [C2357](Yin_C_A2357_v1.md#decision-reviewed-bloch-and-generated-cover) | Product and cover, compatible adjoint, reduced pair and both arrow tests. |
| dependency | [C1281 v2](Yin_C_A1281_v2.md#decision-reviewed-bloch-ball-noncommutative-gelfand) | Theorems 1 and 2 for the nonzero unital complex case, least majorants, recognition and the two arrow categories. |
| dependency | [C2361](Yin_C_A2361_v1.md#decision-reviewed-equations-and-trace-ranks) | Equation kernels, paths and restriction formulas for both scalar scales with the arrow limitations. |
| dependency | [C1258 v2](Yin_C_A1258_v2.md#decision-reviewed-compatible-spaces-and-minimal-valuations) | Compatible-space conventions and valuation comparisons in the two specializations via C2361. |

### Decision reviewed-unified-spectrum

| Field | Value |
| --- | --- |
| date | 2026-12-29T20:55 |
| status | proved |
| reason | I accept the unified reconstruction in both presentations. The two positive arrow tests have different domains, and rank and trace pullback use the multiplicative category. The zero case uses the stated separate convention. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Single definition, two arities, composable additions, analytic and scalar specializations with specified arrows. |
| argument | [Argument](#argument) | Evaluation, classification, necessity examples, equivalences, preservation and limits of each comparison. |
| dependency | [C2346](Yin_C_A2346_v1.md#decision-reviewed-pair-reconstruction) | Binary axioms, character and graph arguments, all arrows, ideals, localization, commutative specialization and boundary tests. |
| dependency | [C2448](Yin_C_A2448_v1.md#decision-reviewed-ternary-reconstruction) | Ternary presentation without a given additive group and its sharpness for these comparisons. |
| dependency | [C2351](Yin_C_A2351_v1.md#decision-reviewed-central-order-and-state-tests) | Central and involutive equivalences, orders, paths, state tests, algebraic realizations and separation examples. |
| dependency | [C2388](Yin_C_A2388_v1.md#decision-reviewed-bounded-krein) | Bounded indefinite representation criterion and two examples. |
| dependency | [C2353](Yin_C_A2353_v1.md#decision-reviewed-polar-balls-and-probes) | Polar balls, norm conditions, concrete representation, normalized maps and omission counterexamples. |
| dependency | [C2357](Yin_C_A2357_v1.md#decision-reviewed-bloch-and-generated-cover) | Product and cover, compatible adjoint, reduced pair and both arrow tests. |
| dependency | [C1281 v2](Yin_C_A1281_v2.md#decision-reviewed-bloch-ball-noncommutative-gelfand) | Theorems 1 and 2 for the nonzero unital complex case, least majorants, recognition and the two arrow categories. |
| dependency | [C2361](Yin_C_A2361_v1.md#decision-reviewed-equations-and-trace-ranks) | Equation kernels, paths and restriction formulas for both scalar scales with the arrow limitations. |
| dependency | [C1258 v2](Yin_C_A1258_v2.md#decision-reviewed-compatible-spaces-and-minimal-valuations) | Compatible-space conventions and valuation comparisons in the two specializations via C2361. |
| review | [R2422](../audits/reviews/Yin_R_A2422_v1.md#finding) | Independent verification of the full statement, proof and supporting chain against all four criteria of A0009 v6, with the specified source coverage. |
