---
author: Yin
---

# Soficity and mixed integral ranks for the finitely presented coloring groups

The research delegate investigating finite presentations for Yin developed this argument on 14 December 2026 UTC for [S32](../strategies/Yin_S_A0032.md#mechanism) and [A0006](../tasks/Yin_T_A0006_v2.md#contract), [A0001](../tasks/Yin_T_A0001_v1.md#contract) and [A0004](../tasks/Yin_T_A0004_v1.md#contract).
The finite quotient on the additive coordinates of [C577](Yin_C_A0577_v1.md#finite-quotients-at-the-vertices) can lose commutators in the [graph product of C586](Yin_C_A0586_v1.md#the-vertex-group).
We use a truncated algebra to detect them while keeping the additive test on each clique.
The same algebra gives the representations needed for the rank calculation.
We treat all the shifted letters \(x_i\) before adjoining the doubling automorphism.

## Statement

For each index \(e\) for which [C586](Yin_C_A0586_v1.md#statement) produces groups, suppose its pruned test has an exact coloring on a nonempty finite \(\Lambda\)-set.
This holds in particular if the machine halts.
Then \(\widehat P_e\) and its torsion-free finite-index subgroup \(\widehat K_e\) are sofic.
For **any** nonempty finite list \(e_1,\ldots,e_b\) of such indices, allowing repetitions, put
\[
                       Q:=\prod_{\nu=1}^b \widehat K_{e_\nu} .
\]
Let \(H\) be any group whose every finite multiplication table embeds in some \(I+3M_d(\mathbb Z_3)\), with \(d\) allowed to depend on the table.
Use the [finite table convention of C559](Yin_C_A0559_v1.md#statement), with injections respecting the specified products.
Then \(Q\times H\) is torsion-free and sofic, and
\[
 \begin{aligned}
   \operatorname{rk}_{Q\times H} B&\in\mathbb Z
                  &&(B\in M_{m,n}(\mathbb C[Q\times H]),\ m,n\ge1),\\
   \mathcal P_{Q\times H}(A)&\ge0
                  &&(A\in M_k(\mathbb Z[Q\times H]),\ k\ge1).
 \end{aligned}                                                       \tag{1}
\]
The determinant assertion holds also for arbitrary sofic \(H\).
Use left convolution, rank given by the trace of the range projection, and the logarithmic determinant integrating over strictly positive singular values, with the group trace summed on matrix diagonals.
These conclusions require no test for deciding which machines halt.

## Argument

### Finite graphs of sites

Use the notation of [C586, (2)–(6)](Yin_C_A0586_v1.md#the-patterns-and-the-sites) for one index.
In particular \(R=\mathbb Z[1/2]\), \(C=\{1\}\cup S\) and \(*\) is the site for \(j\).
Fix an exact action on a finite set \(X\) as in the statement.
By [C585](Yin_C_A0585_v1.md#the-ambient-group-and-its-congruence-kernel), take successive finite quotients
\(\pi_n\colon\Lambda\rightarrow\Lambda_n\)
that separate \(C\), separate the ball of radius \(n\) in the ambient generators and through which the action on \(X\) factors.
Take the joint image with the action on \(X\) to obtain the last requirement.
Use sites \(\{*\}\sqcup\Lambda_n\) with the graph \(\Gamma_n\) given by the same definition with \(C_n:=\pi_n(C)\).
Write \(D_n\) for the corresponding free \(R\)-module on \(j\) and the \(g a_\alpha\) for \(g\in\Lambda_n,\ \alpha\in\mathcal A\).
Again \(M(D^\circ)=(D^\circ)^3\oplus D^\circ\).

Write \(N_n\) for the graph product of the additive groups on these sites, and put
\[
            G_n:=N_n\rtimes T,\qquad
            V_n:=G_n\rtimes\Lambda,\qquad
            G_n':=N_n\rtimes T',\qquad V_n':=G_n'\rtimes\Lambda'.    \tag{2}
\]
The group \(\Lambda\) itself is retained, acting on the graph through \(\pi_n\).
The \(T\)-action is [C586, (4)](Yin_C_A0586_v1.md#the-vertex-group).
Take the same HNN loops as for \(J\) there, using the images \(E_{h,n}\subseteq D_n\) of the additive edge subgroups with the corresponding maps \(\theta_h\).
This gives a group \(J_n\) with vertex \(V_n\).
Denote the kernel of its projection to the finite quotient \(E\) of [C586, (6)](Yin_C_A0586_v1.md#the-subgroup-and-its-presentation) by \(J_n'\).
The edges still use a clique with the original basis, since \(C\) is separated.
In particular each \(E_{h,n}\) for \(h\) other than an \(x_i\) is an \(R\)-direct summand of that clique module.
For integers \(l\ge0\), write \(J_{n,l}\) and \(J_{n,l}'\) for the corresponding group and kernel using all \(b_z,d_{z,\alpha}\) and just the \(x_i\) with \(|i|\le l\).
Their increasing unions are \(J_n,J_n'\) by HNN normal form.

The site map gives epimorphisms \(J\rightarrow J_n\).
Adjacent sites map to adjacent or equal sites, with abelian groups in case of equality.
The action and edge equations agree, and all target sites occur.
For a fixed reduced word use the finite set of positions of its vertex syllables, together with \(C\).
On this set the site map eventually preserves equality and adjacency in both directions.
For a nonedge, compare the difference of the positions with each of the finitely many elements of \(C^{-1}C\).
Thus every reduced graph list remains reduced, and containment of its support in the edge clique and the tests on its individual entries are unchanged.
The acting entries of \(T,\Lambda\) are unchanged as well.
Hence every reduced HNN word with a loop letter stays reduced and a nontrivial vertex word remains nontrivial.
The epimorphisms respect the common finite quotient, so \(J'\rightarrow J_n'\) are also epimorphisms.
Both families eventually separate each finite set, by testing all pairwise differences.
The doubling action descends to \(J_n\), since the scaling of the site vectors, the permutation \(x_i\mapsto x_{i+1}\) and all the edge prescriptions commute with the site map.
Retaining \(t\) therefore gives epimorphisms on the corresponding semidirect products, again respecting \(E\).
They still separate every prescribed finite set eventually by first testing the exponent of \(t\) and then, for exponent zero, using separation in \(J\).
The same conclusion holds on any fixed finite tuple in products of these groups, with any additional fixed factor unchanged, as the indices of approximation in all factors tend to infinity.

### A finite algebra for the graph product

Fix \(n\).
The following construction uses the coefficient of a reduced word in the graph version of the Magnus map, as in [Wade, Wad15, arXiv v2, Proposition 4.4 and Lemma 4.7, pp. 8–9](../literature/pdf/Wad15--arxiv-v2.pdf#page=8).
We impose additional zero products at a site to handle entire modules and keep their linear actions.

**Definition.**
For \(k\ge1\) and \(F=\mathbb Q\) or \(\mathbb F_p\) with \(p\) an odd prime, let \(\mathcal B_{k,F}\) be the unital associative \(F\)-algebra with a variable for every standard basis vector of \(M(D_n)\), keeping its site.
Use these relations.

* Variables on adjacent sites commute.
* The product of any two variables on one site is zero.
* Words of length greater than \(k\) vanish.

This is a finite-dimensional graded algebra.
Its basis consists of the empty word and the classes of words of length at most \(k\) under swaps of neighboring letters on adjacent sites, excluding those classes with a representative containing two consecutive letters at the same site.
Indeed quotienting first by commutations identifies precisely the indicated words in the monomial basis.
The ideal of the zero relations is spanned by classes admitting a representative with a forbidden factor.
Sending variables outside a chosen set of sites to zero gives the corresponding algebra retraction.

Identify a site vector \(w\) with its linear form \(w_F\) in these variables, reducing coefficients by \(R\rightarrow F\).
The assignments
\[
         w\longmapsto 1+w_F
\]
give a homomorphism
\[
                     \varphi_{k,F}\colon N_n\rightarrow
                                      \mathcal B_{k,F}^{\times}.    \tag{3}
\]
Indeed multiplication gives addition on each site since all its quadratic products vanish, and adjacent site images commute.
The homomorphism respects each deletion retraction.
The group \(T\times\Lambda\) acts by graded algebra automorphisms, using (4) of C586 linearly on the variables and the site permutations through \(\Lambda_n\).
These operations and their inverses preserve the three relations.
Thus (3) is equivariant, and for \(\mathbb F_p\) the \(T\)-action factors through reduction of its affine matrices modulo \(p\).

If \(w_1\cdots w_h\) is a nonempty reduced graph word and \(k\ge h\), the component of degree \(h\) of its image is
\[
                        (w_1)_F\cdots(w_h)_F .
\]
It is nonzero whenever each \((w_j)_F\) is nonzero.
Choose a variable with nonzero coefficient at each syllable.
Their word survives, because a join at one site after swaps would contradict reducedness.
There is just one way to choose the variables of the indicated class in the product.
The order of occurrences at each one site is unchanged under allowed swaps, so its ordered list of variables is determined by the class.
The coefficient is the product of the chosen nonzero coefficients.
This proves separation over \(\mathbb Q\) and, for any finite list of nonidentity elements, simultaneously for one \(k\) and all sufficiently large odd primes after clearing denominators.

For a clique, the kernel of (3) on the additive subgroup is exactly entrywise reduction to zero in \(F\).
In fact the degree-one part is the list of reduced entries, and if they vanish every individual site image is the identity.
In particular \(G_n\) is residually finite.
For any finite list of nonidentity elements use (3) over a suitable finite field and the reduction of \(T\) modulo the same prime.
Choose it large enough also to detect every nonidentity \(T\)-entry on the list.
The resulting semidirect product is finite and detects all required elements.

### Two kernels of finite quotients

Use the [kernel argument of C577](Yin_C_A0577_v1.md#the-kernel-of-the-permutation-action) with the following vertices and incidences, for fixed \(n,l\).

First project \(J_{n,l}\) to \(\Lambda_n\) using only the \(\Lambda\)-entry.
With \(\Lambda_0:=\ker\pi_n\), the kernel has vertex \(G_n\times\Lambda_0\), since \(\Lambda_0\) fixes all sites.
Index its loops by \(f=chc^{-1}\) for \(c\in\Lambda\) representing the elements of \(\Lambda_n\) and \(h\) any loop retained in \(J_{n,l}\).
Use the notation
\[
          E_f:=cE_{h,n},\qquad \theta_f:=c\theta_h c^{-1}.          \tag{4}
\]
The incident group on both sides is \(B(E_f)=M(E_f)\rtimes T\).

Second, \(J_{n,l}'\) has vertex \(V_n'\) and loops of the same form now indexed by a transversal \(c\) of \(\Lambda/\Lambda'\), with incident groups \(B'(E_f):=M(E_f)\rtimes T'\) and the maps (4).
To verify both descriptions move quotient representatives rightward through a word.
In the second case the \(L\)-parts of representatives commute with every loop and with \(c\).
Thus the indicated generators suffice in each kernel.
Between expanded opposite letters of type \(h\) a pinch requires \(c^{-1}v c'\in B(E_{h,n})\), where \(v\) belongs to the kernel vertex.
Projection to \(\Lambda_n\) or \(\Lambda/\Lambda'\), respectively, forces \(c=c'\).
The remaining condition on \(v\) is precisely membership in the indicated incident group, imposing the \(T'\) restriction in the second case.
This proves injectivity by [HNN normal form as used in C586](Yin_C_A0586_v1.md#the-loops-and-the-doubling-automorphism).

### The finite coloring and edge images

We prove soficity using the first kernel.
Let \(p_\alpha\) be the indicator on \(X\) of points of pattern \(\alpha\).
Write \(\mathbf 1\) for the constant function of value one.
As in [C577, (4)–(6)](Yin_C_A0577_v1.md#the-action-on-the-coloring-coordinates) take
\[
 P\colon D_n\rightarrow\mathcal T:=(R^X)^2,\qquad
       P(j):=(0,\mathbf 1),\qquad P(g a_\alpha):=(g p_\alpha,0),    \tag{5}
\]
using pullback by inverse and \(R\)-linearity.
Then \(P(a)=(\mathbf 1,0)\), and \(P(r_{s,w,i})=0\) by the exact pattern identity \(\alpha_{s\xi}(w)=\alpha_\xi(ws)\).
For each \(f\) of (4) there is an automorphism \(M_f\) of \(\mathcal T\) with
\[
               P\theta_f(y)=M_fP(y)\qquad(y\in E_f).
\]
Before translating by \(c\), for \(d_{z,\alpha}\) double the first coordinate on the support of \(p_\alpha\) only.
For the loop \(b_j\) indexed by the coordinate \(j\) use the shear \((y_1,y_2)\mapsto(y_1,y_2+y_1)\), and for all other \(b_z\) and every \(x_i\) use the identity.
Conjugate these maps by the permutation action of \(c\).
The equalities follow from (5), disjointness of the indicator supports and the specified edge bases.

All these maps fix \(P(j)\) and generate a subgroup of the product of triangular groups in [C557](Yin_C_A0557_v1.md#soficity-of-the-group-with-the-extra-letter).
Use finite right Følner sets \(\Omega\) in this subgroup as in C577.
For a loop \(f\), on the transitions \(m\rightarrow m':=mM_f^{-1}\) internal to \(\Omega\) we have
\[
                      m' P\theta_f(y)=m P(y)\qquad(y\in E_f).      \tag{6}
\]
For any fixed finite list of words the fraction of initial states for which some required path leaves \(\Omega\) can be made arbitrarily small, by a union bound over the finitely many partial products.

Fix the words for a finite multiplication table and its distinctions in the kernel, with complete reductions, including intermediate vertex products and both sides of each pinch.
Choose \(q\ge0\) so that all involved site coordinates lie in the lattice of denominator \(2^q\).
Write \(D^{(q)}\) for this lattice in \(D_n\), \(N_n^{(q)}\) for the graph product using the corresponding site subgroups, and
\[
               V^{(q)}:=(N_n^{(q)}\rtimes T)\times\Lambda_0 .
\]
The graph subgroup embeds by the same reduced syllable test of [C586](Yin_C_A0586_v1.md#the-vertex-group), and (4) of C586 preserves the lattice.
Thus all required vertex elements lie in \(V^{(q)}\).

Write \(\delta\colon N_n\rightarrow M(D_n)\) for the homomorphism adding the vectors at each site.
On \(N_n^{(q)}\) use, for each \(m\in\Omega\), the two homomorphisms
\[
       \varphi_{k,\mathbb F_p},\qquad
       w\longmapsto (mP)^{\oplus4}\delta(w)
                  \pmod {\,\big(2^s\mathbb Z^{2|X|}\big)^{\oplus4}},
                    \qquad s:=l+1 .                                \tag{7}
\]
Here \(k\) and the odd prime \(p\) will be chosen for separation.
The second component uses only the additive group of the quotient.
Its image is finite since the finitely many basis vectors of the lattice have dyadic images with a common bounded denominator.
Both maps are \(T\)-equivariant.
For the second this follows because the integer operations (4) of C586 on the four slots commute with applying the same additive map to each.

Reduce the affine matrices of \(T\) modulo a common multiple of \(p\) and of the exponents of all the finite second images in (7).
This reduction acts on both images by the formulas above, since inverse matrices also agree modulo the common multiple.
Increase the multiple to preserve all required nonidentity \(T\)-entries.
Use a fixed separating finite image of \(\Lambda_0\) on the list, by residual finiteness of \(\Lambda\).
Together with (7) the resulting semidirect and direct product maps give homomorphisms
\[
                         \sigma_m\colon V^{(q)}\rightarrow Q_m
\]
onto their finite images.

We check the two conditions of [the permutation construction of C577](Yin_C_A0577_v1.md#finite-quotients-at-the-vertices).

1. For a transition in (6) put
   \[
        E_f^-:=E_f\cap D^{(q)}\cap\theta_f^{-1}(D^{(q)}),\qquad
        E_f^+:=\theta_f(E_f^-)
   \]
   using the preimage on \(E_f\).
   The correspondence
   \[
      \sigma_m(g)\longmapsto\sigma_{m'}(\theta_f g)
               \qquad(g\in B(E_f^-))                              \tag{8}
   \]
   is an isomorphism of the two indicated subgroup images with target \(\sigma_{m'}(B(E_f^+))\).
   Indeed the first kernel test in (7) on these clique entries is vanishing modulo \(p\).
   For the dyadic direct summands \(E_f\), one has \(E_f\cap pD_n=pE_f\) and the automorphism preserves \(pE_f\) in both directions.
   On each translate of \(x_i\) the automorphism is the identity.
   The second kernel tests agree by (6) and the reductions of the \(T\)-entries coincide.
   Thus the kernels correspond, proving (8).
   Both sides of all required pinches were included in the lattice, so (8) covers them in either orientation.

2. Nonidentity vertex elements on the list stay nontrivial, and a tested vertex element outside \(B(E_f)\) stays outside the relevant subgroup image in (8).
   For nonidentity use the prescribed reductions of \(T,\Lambda_0\) and the separation by (3).
   For nonmembership, a nonidentity \(\Lambda_0\)-entry is already detected.
   Let \(w\) be the graph entry and \(I_f:=c(\{*\}\cup C_n)\) the clique of this edge.
   If \(w\) is outside the clique product, let \(\rho\) kill all other sites.
   Require (3) to detect the nonidentity \(w\rho(w)^{-1}\).
   The algebra deletion retraction fixes all images from the clique and takes \(\varphi_{k,\mathbb F_p}(w)\) to \(\varphi_{k,\mathbb F_p}(\rho(w))\).
   The image of \(w\) therefore cannot come from that clique.
   If \(w\) lies on the clique but outside \(M(E_f)\) for a direct summand, detect a nonzero component of one of the four entries on a free complement, using the degree-one part of (3).
   This works modulo every sufficiently large odd prime by clearing dyadic denominators.
   For an \(x_i\) do this first with the summand \(Rj\).
   The remaining case has an entry \(\lambda j\) with \(\lambda\notin 2^{i+1}\mathbb Z\).
   In the second component of (7) it gives \((0,\lambda\mathbf1)\) modulo \(2^s\mathbb Z^{2|X|}\), since \(m\) fixes \(P(j)\).
   This lies outside the image of \(2^{i+1}\mathbb Zj\), since \(X\) is nonempty and \(2^s\mathbb Z\subseteq 2^{i+1}\mathbb Z\).
   This last inclusion holds also for negative \(i\).
   The argument detects nonmembership even if the image of \(2^{i+1}\mathbb Zj\) in (7) is nonzero.
   All graph elements and complement tests required for separation form a finite list.
   Choose one \(k\) large enough for their reduced words and then one sufficiently large \(p\) for all tests.

### Soficity of the whole group

Apply [C577, (10) and the finite permutation argument](Yin_C_A0577_v1.md#the-permutation-model) to (8).
For clarity, take the auxiliary multiple HNN extension of the finite product \(\prod_{m\in\Omega}Q_m\) with a letter \(f_m\) implementing each internal correspondence (8) in its two factors.
Read the prescribed words from right to left along the states in (6).
A vertex element contributes its image in the current factor.
A forward transition contributes the indicated \(f_m\) and its reverse contributes \(f_m^{-1}\).
Vertex multiplications and pinches preserve the resulting element by (8), and every reduced word with a loop stays reduced by the nonmembership test.
A nontrivial reduced vertex is also detected.
The finite path construction in C577 therefore gives one finite image of the auxiliary group preserving all the required nonidentity readings.

Use the product of \(\Omega\) with that finite image as the permutation set, with the second coordinate multiplied on the left by the successive contributions.
Complete the partially defined loop permutations between the remaining fibers as in C577 and take the inverses for reverse steps.
On starting fibers whose paths stay inside \(\Omega\), a tested identity fixes all points and a tested nonidentity fixes none.
By the choice of \(\Omega\) this proves soficity of the first kernel.
The [finite extension argument of C555](Yin_C_A0555_v1.md#passing-to-systems-on-torsion-free-groups) gives soficity of \(J_{n,l}\).

Every finite table in \(J_n\) lies in one of these groups, and every finite table in \(J\) embeds in some \(J_n\) by the separation in (2).
It follows that \(J\) is sofic.
For the doubling automorphism \(\alpha\), embed \(J\rtimes\langle t\rangle\) into the unrestricted wreath product of \(J\) by \(\mathbb Z\) by sending
\[
                 g\longmapsto\big(\alpha^{-i}(g)\big)_{i\in\mathbb Z},
                 \qquad t\longmapsto\text{the shift}.
\]
The shift takes the entry at \(i-1\) to \(i\), implementing \(\alpha\), and the height and the entry at zero show injectivity.
Soficity follows from [C555](Yin_C_A0555_v1.md#two-generators-suffice).
This proves it for \(\widehat P_e\) and \(\widehat K_e\), and the same argument applies to the semidirect products formed from \(J_n,J_n'\).
Their finite products with sofic groups are sofic by products of permutation models.
In particular the determinant assertion follows by [the sofic determinant theorem](../audits/literature/ES05/Yin_U001.md#es05-u001).

### Filtrations at retracts and at the loop subgroups

Use the [filtrations in the rank closures of C417](Yin_C_A0417_v1.md#comparing-two-projection-lattices).
For any countable sofic group \(W\) we show equality of these filtrations at every incidence of the second kernel with \(W\) as an additional direct factor,
\[
                     B'(E_f)\times W\ \le\ V_n'\times W .           \tag{9}
\]

First, for a countable residually finite group \(G\) and a retract \(B\le G\), the filtrations are equal for
\[
                            B\times W\ \le\ G\times W .              \tag{10}
\]
To see this, write \(G=A\rtimes B\) with \(A\) the kernel of the retraction.
Take homomorphisms to finite groups separating each finite set in \(G\) eventually, and let \(A_i\) be the images of \(A\).
Conjugation by the image of \(B\) acts on \(A_i\).
Put \(B_0:=B\times W\), acting through the first factor, and
\[
                             F_i:=A_i\rtimes B_0 .
\]
The homomorphisms \(G\times W\rightarrow F_i\) given by reduction on \(A\) and the identity on \(B_0\) send an element outside \(B_0\) eventually outside \(B_0\) by its nonidentity \(A\)-component.
Each inclusion \(B_0\le F_i\) has finite index and hence equality by [C417, (6)](Yin_C_A0417_v1.md#conclusions), using the normal core and the finite quotient.

For any finite list of such groups with repetitions, the amalgam over \(B_0\) is
\[
                       \left(\mathop{*}_j A_{i_j}\right)\rtimes B_0 .
\]
Indeed the presentations impose the individual actions of the one copy of \(B_0\) and no further relations between the different factors of the free product.
Let \(\Pi\) be the finite image of \(B_0\) in the product of their automorphism groups.
The amalgam embeds in
\[
              B_0\times\left(\left(\mathop{*}_j A_{i_j}\right)\rtimes\Pi\right)
\]
by retaining \(B_0\) and mapping it to its action in the second coordinate, which still detects the free product kernel.
Here \(B_0\) is sofic and the second group is a finite extension of a free product of finite groups.
It is sofic by the [amalgam argument of C578](Yin_C_A0578_v1.md#filtrations-at-the-new-incidences), which uses [Elek and Szabó, ES10, arXiv v2, Theorem 1](../literature/pdf/ES10--arxiv-v2.pdf#page=2) on finite common subgroups.

Thus all pure and mixed finite amalgams needed in the [second transfer of C460](Yin_C_A0460_v1.md#transfer-across-amalgamated-products) are sofic.
The fixed-subgroup and nonmembership tests above give marked convergence by its normal form argument, including independently varying indices for the mixed amalgams.
Use all elements as names in the countable markings.
On every fixed finite list of names, restrict to their generated subgroups, which preserves the regular ranks by decomposition into right cosets.
By [C476, part 3](Yin_C_A0476_v1.md#statement) and the sofic determinant theorem we have rank convergence on these lists.
This proves (10) by C460.

In (2) put \(G:=G_n'\), residually finite by (3) and restriction.
If \(D^\circ\) is any \(R\)-direct summand of the module on a clique, \(B'(D^\circ)\) is a retract of \(G_n'\).
First kill all sites outside the clique and then project each of the four additive entries onto \(D^\circ\) along a complement.
These operations commute with (4) of C586, so they extend with the identity on \(T'\).
Apply (10) for every \(E_f\) from a dyadic loop and for \(D^\circ=Rj\).

For each shifted letter one further needs the comparison
\[
            B'(2^{i+1}\mathbb Zj)\times W\ \le\ B'(Rj)\times W .
\]
Rescaling \(j\) by \(2^{-i}\) identifies this pair with the case \(B'(2\mathbb Zj)\times W\le B'(Rj)\times W\) in [C578](Yin_C_A0578_v1.md#filtrations-at-the-new-incidences).
The rescaling is an automorphism of the larger group by (4) of C586.
This gives equality also for these inclusions.

Finally the \(\Lambda'\)-action on \(G_n'\) has finite image.
Let \(\Lambda_1\) be its kernel.
Then \(G_n'\times\Lambda_1\times W\) has finite index in \(V_n'\times W\).
Use [C459, (2)](Yin_C_A0459_v1.md#statement) for \(G_n'\times W\) as coefficient group and the trivial amenable subgroup of \(\Lambda_1\).
Here \(\Lambda_1\) and \(G_n'\) are residually finite, and \(W\) is sofic.
In particular the coefficient group satisfies the determinant bound on all finite powers.
This gives equality of filtrations for the coefficient group in the displayed finite-index subgroup.
Pass to the overgroup by C417, (6).
Equality is transitive by taking the maximizing projections for each fixed input outside the union of the exceptional null sets.
This finishes (9).

### Ranks on products of the vertices

For the additional factor \(H\) in (1), first restrict to a finitely generated subgroup containing the labels of the matrix in question.
The finite table hypothesis passes to subgroups.
Such a group is torsion-free since every finite cyclic subgroup embeds in a torsion-free group by taking its whole multiplication table.
It is sofic since each finite table embeds in a residually finite group by three-adic reduction.

For any finite collection of vertices \(V_n'\), potentially from different machines and with different choices of \(n\), the product with \(H\) has integral complex ranks.
To verify this, take the base
\[
                         Q_0:=\prod_\nu(T'\times\Lambda')\times H .
\]
Every finite multiplication table of \(Q_0\) embeds into one \(I+3M_d(\mathbb Z_3)\).
For \(T'\) use the injective homomorphism
\[
                     (v,\ell)\longmapsto
                     \begin{pmatrix}\ell&3v\\0&1\end{pmatrix} .
\]
For \(\Lambda'\) take the separating representations of C585 on the given finite sets.
Combine the blocks with the table embedding for \(H\) by direct sum.
This gives torsion-freeness and soficity as above.
For any finite marking use tables on successive balls in its generated subgroup, including the identity, the generators, their inverses and the prefix products.
In the target groups the images of the generators give a sequence of marked subgroups converging to the given subgroup, since each fixed word eventually has all its partial products in the table.
These target subgroups have integral complex ranks by [JZ19, Corollary 1.2(4)](../audits/literature/JZ19/Yin_U001.md#torsion-free-p-adic-analytic-pro-p-groups) as in [C557](Yin_C_A0557_v1.md#the-specified-acting-group).
They are residually finite and hence satisfy the sofic determinant bound.
Use C476, part 3, to pass integrality to the limit.
This proves the assertion on \(Q_0\).

Now use the [unipotent representation criterion of C428](Yin_C_A0428_v1.md#actions-on-finite-dimensional-spaces) on the extension of \(Q_0\) by the product of the \(N_n\).
For a nonidentity element of the kernel choose a factor detecting it and choose a rational algebra \(\mathcal B_{k,\mathbb Q}\) detecting that factor by (3).
The corresponding vertex group acts linearly on this algebra, by left multiplication by \(\varphi_{k,\mathbb Q}(w)\) for \(w\in N_n\), and by graded automorphisms for the acting entries.
Equivariance of (3) makes this a representation of the semidirect product.
Let all other factors act trivially.
Applying the action of the chosen kernel element to the unit distinguishes it from the identity.

The subspaces of degree at least \(b\) for \(0\le b\le k+1\) give an invariant rational filtration.
On each successive quotient the action factors through \(Q_0\), since the units in (3) have constant term one.
The degree-one space is a tensor product of the four-dimensional rational action in C586, (4) with the finite permutation action on the basis positions of \(D_n\).
This satisfies hypothesis (F) of C428.
Each higher homogeneous piece is a quotient of the corresponding tensor power of this space by multiplication, and degree zero is trivial.
Thus all layers satisfy (F) by [the closure under tensor products and quotients in C428](Yin_C_A0428_v1.md#operations-on-the-representations).
All hypotheses are now verified for the product extension.
The criterion gives integral complex ranks on the product of the vertices with \(H\).

### Passing to all loops and adjoining the doubling letters

For each factor first use \(J_{n,l}'\), allowing the indices \(n,l\) to vary separately.
Replace the vertices \(V_n'\) by these groups one at a time in the preceding product.
At any step the product of all remaining factors, including \(H\), is a countable sofic group \(W\) by the proved soficity and the initial restriction on \(H\).
Adjoining \(W\) as a direct factor at the vertex and each incidence, with identity on \(W\) in the loop maps, presents exactly the direct product with \(W\) since all loop letters commute with it.
Both incident subgroups for each loop therefore satisfy (9).

By induction the current vertex including \(W\) has integral ranks.
So do the incident subgroups by restriction.
Their regular closures are rank closed in the finite denominator case of [C417](Yin_C_A0417_v1.md#comparing-two-projection-lattices).
Consequently [C417, (5)](Yin_C_A0417_v1.md#conclusions) identifies the additive nullity group of this graph with that of its one vertex.
This gives integral nullities and therefore integral ranks on the product after the replacement.
It proves integrality for every finite choice of the loops in the stated intervals.

Take the increasing union over \(l\) in each factor.
Every finite matrix is supported in some such product, and subgroup inclusion preserves regular rank.
This proves the result on products of \(J_n'\) with \(H\).
For products of \(J'\) with \(H\), use the marked convergence proved after (2).
Every approximating product is sofic, so C476, part 3, applies again on each finite marking and the rank in the limit is integral.

Finally use [C586, (6)](Yin_C_A0586_v1.md#the-subgroup-and-its-presentation) to adjoin the doubling letters one after another.
Each step is a semidirect product by an infinite cyclic group.
For a finite complex group-ring matrix shift its finite interval of exponents to start at zero by right multiplication by a unitary power.
In [C509, (1)](Yin_C_A0509_v1.md#statement) the regular rank on the extension is the limit of successive differences of the ranks of the finite sections over the kernel.
Here the entries of those sections belong to the complex group ring of the kernel, since each coefficient does and the shifts apply its group automorphism.
Thus the differences are integers by the induction hypothesis.
This proves integrality after each step.
The initial restriction on \(H\) can be removed by the same finite support argument.
Torsion-freeness follows from C586 and that of \(H\), and the soficity and determinant assertions were proved above.

### Sources and limits

The search of 14 December 2026 UTC covered graph products, partially commutative Magnus expansions and residual torsion-free nilpotence.
I checked the map and the coefficient argument for right-angled Artin groups in Wad15, arXiv v2, Proposition 4.4, Definitions 4.5–4.6 and Lemma 4.7.
The proof of (3) here treats vector groups at the sites and imposes zero products there, with the indicated equivariance in both characteristics.
The determinant, three-adic rank and amalgam inputs have the inspection limits of the cited results.
The statement requires the exact coloring of the specified rules.
The finite presentation and obstruction for the opposite machine case are in C586.

## Current assessment

[Selected decision](#decision-reviewed-mixed-finite-graphs)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-14T09:26 |
| status | open |
| reason | The finite algebra, the simultaneous shifted subgroup tests, the sofic approximations and the rank transfers await review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Soficity of both groups and all mixed products and additional factors with their indicated hypotheses in (1). |
| argument | [Argument](#argument) | Whole proof including (1)–(10), the reductions, the two kernels and the cyclic extensions. |
| dependency | [C586](Yin_C_A0586_v1.md#argument) | Sites, clique subgroups, loop maps, normal forms, the semidirect product, finite-index kernel and exact model in the halting case. |
| dependency | [C585](Yin_C_A0585_v1.md#the-ambient-group-and-its-congruence-kernel) | Separating finite actions and three-adic representations of the congruence kernel. |
| dependency | [C577](Yin_C_A0577_v1.md#argument) | Kernel graph calculation, action on coloring coordinates, matched edge images and finite permutation construction. |
| dependency | [C557](Yin_C_A0557_v1.md#soficity-of-the-group-with-the-extra-letter) | Amenable triangular group actions and the [three-adic argument](Yin_C_A0557_v1.md#the-specified-acting-group). |
| dependency | [C555](Yin_C_A0555_v1.md#passing-to-systems-on-torsion-free-groups) | Extension by finite groups and [unrestricted wreath products](Yin_C_A0555_v1.md#two-generators-suffice) with the infinite cyclic group. |
| dependency | [C578](Yin_C_A0578_v1.md#filtrations-at-the-new-incidences) | Amalgams with a common action and comparison over the dyadic line. |
| dependency | [C417](Yin_C_A0417_v1.md#conclusions) | Finite index, rank closedness at finite denominator and graph transfer of nullity groups. |
| dependency | [C459](Yin_C_A0459_v1.md#statement) | Direct factor comparison with trivial amenable subgroup and sofic factors. |
| dependency | [C460](Yin_C_A0460_v1.md#transfer-across-amalgamated-products) | Second transfer for a fixed subgroup with pure and mixed amalgams. |
| dependency | [C476](Yin_C_A0476_v1.md#statement) | Marked rank convergence on every finite marking under the common sofic determinant bound. |
| dependency | [C428](Yin_C_A0428_v1.md#actions-on-finite-dimensional-spaces) | Kernel detection with filtered rational representations, and [operations on (F)](Yin_C_A0428_v1.md#operations-on-the-representations). |
| dependency | [C509](Yin_C_A0509_v1.md#statement) | Equation (1) for successive differences of section ranks in arbitrary infinite cyclic semidirect products. |
| dependency | [JZ19](../audits/literature/JZ19/Yin_U001.md#torsion-free-p-adic-analytic-pro-p-groups) | Corollary 1.2(4) for the groups of matrices congruent to identity modulo three. |
| dependency | [ES05](../audits/literature/ES05/Yin_U001.md#es05-u001) | Nonnegative omitted-zero integral logarithmic determinant for sofic groups. |
| dependency | [ES10](../literature/pdf/ES10--arxiv-v2.pdf#page=2) | Theorem 1 on amalgams over finite subgroups at the statement scope of C578. |
| support | [Wad15](../literature/pdf/Wad15--arxiv-v2.pdf#page=8) | ArXiv v2, Proposition 4.4 and Lemma 4.7 for comparison with the coefficient in (3). |
| support | [C559](Yin_C_A0559_v1.md#statement) | Finite multiplication table convention for the additional factor. |

### Decision reviewed-mixed-finite-graphs

| Field | Value |
| --- | --- |
| date | 2026-12-14T09:39 |
| status | proved |
| reason | The truncated algebra separates the required site configurations while preserving the edge kernels on cliques. The state models handle each fixed test before the cyclic extension. The two filtration comparisons then retain integral ranks with all the specified extra factors. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Soficity of both groups and all mixed products and additional factors with their indicated hypotheses in (1). |
| argument | [Argument](#argument) | Whole proof including (1)–(10), the reductions, the two kernels and the cyclic extensions. |
| dependency | [C586](Yin_C_A0586_v1.md#argument) | Sites, clique subgroups, loop maps, normal forms, the semidirect product, finite-index kernel and exact model in the halting case. |
| dependency | [C585](Yin_C_A0585_v1.md#the-ambient-group-and-its-congruence-kernel) | Separating finite actions and three-adic representations of the congruence kernel. |
| dependency | [C577](Yin_C_A0577_v1.md#argument) | Kernel graph calculation, action on coloring coordinates, matched edge images and finite permutation construction. |
| dependency | [C557](Yin_C_A0557_v1.md#soficity-of-the-group-with-the-extra-letter) | Amenable triangular group actions and the [three-adic argument](Yin_C_A0557_v1.md#the-specified-acting-group). |
| dependency | [C555](Yin_C_A0555_v1.md#passing-to-systems-on-torsion-free-groups) | Extension by finite groups and [unrestricted wreath products](Yin_C_A0555_v1.md#two-generators-suffice) with the infinite cyclic group. |
| dependency | [C578](Yin_C_A0578_v1.md#filtrations-at-the-new-incidences) | Amalgams with a common action and comparison over the dyadic line. |
| dependency | [C417](Yin_C_A0417_v1.md#conclusions) | Finite index, rank closedness at finite denominator and graph transfer of nullity groups. |
| dependency | [C459](Yin_C_A0459_v1.md#statement) | Direct factor comparison with trivial amenable subgroup and sofic factors. |
| dependency | [C460](Yin_C_A0460_v1.md#transfer-across-amalgamated-products) | Second transfer for a fixed subgroup with pure and mixed amalgams. |
| dependency | [C476](Yin_C_A0476_v1.md#statement) | Marked rank convergence on every finite marking under the common sofic determinant bound. |
| dependency | [C428](Yin_C_A0428_v1.md#actions-on-finite-dimensional-spaces) | Kernel detection with filtered rational representations, and [operations on (F)](Yin_C_A0428_v1.md#operations-on-the-representations). |
| dependency | [C509](Yin_C_A0509_v1.md#statement) | Equation (1) for successive differences of section ranks in arbitrary infinite cyclic semidirect products. |
| dependency | [JZ19](../audits/literature/JZ19/Yin_U001.md#torsion-free-p-adic-analytic-pro-p-groups) | Corollary 1.2(4) for the groups of matrices congruent to identity modulo three. |
| dependency | [ES05](../audits/literature/ES05/Yin_U001.md#es05-u001) | Nonnegative omitted-zero integral logarithmic determinant for sofic groups. |
| dependency | [ES10](../literature/pdf/ES10--arxiv-v2.pdf#page=2) | Theorem 1 on amalgams over finite subgroups at the statement scope of C578. |
| support | [Wad15](../literature/pdf/Wad15--arxiv-v2.pdf#page=8) | ArXiv v2, Proposition 4.4 and Lemma 4.7 for comparison with the coefficient in (3). |
| support | [C559](Yin_C_A0559_v1.md#statement) | Finite multiplication table convention for the additional factor. |
| support | [Wad15 U001](../audits/literature/Wad15/Yin_U001.md#wad15-u001) | The two local corrections to Lemma 4.7 affect the comparison text only. The finite algebra calculation here is independent. |
| review | [Independent finding R534](../audits/reviews/Yin_R_A0534_v1.md#finding) | The full proof under an exact finite coloring, including the graph reductions, shifted letters, the mixed rank argument, passage to all three-adic tables and the separate range of the sofic factor. |
