---
author: Yin
---

# A finite obstruction to detecting the two dyadic involutions in the coloring groups

A delegated researcher for Yin obtained the obstruction for regular wreath products and the main agent extended the argument to arbitrary actions on 15 December 2026 UTC for [A0007](../tasks/Yin_T_A0007_v4.md#contract) along [S43](../strategies/Yin_S_A0043.md#next-step-and-decision-conditions).
The [criterion of C659](Yin_C_A0659_v1.md#the-determinant-question-on-the-common-kernel) asks for one homomorphism to a group satisfying the integral determinant bound that preserves a specified central involution.
The new [coloring groups with that bound](Yin_C_A0697_v1.md#statement) have a central line with the same quotient by the integers.
We show that no homomorphism into these groups can use this coincidence to detect the required element.

The obstruction for one source is the fixed vertex of a Kazhdan group.
For the other source a Kazhdan subgroup can itself be sofic.
The additional restriction comes from two copies of the rank-eight additive group of traceless integer matrices in that subgroup.
The linear action and the row and column coordinates at the distinguished vertex site cannot retain their commutators.
We carry this calculation through finite-index subgroups so that the obstruction includes arbitrary sizes of monomial representations.

## Statement

Take the two source groups

* \(P=\Gamma\rtimes\langle y,d\rangle\) of [C467](Yin_C_A0467_v1.md#the-group), with \(\langle y,d\rangle\) free of rank two, and
* \(K_{\mathrm{dy}}=K_0(\mathbb Z[1/2])/z(\mathbb Z)\) of [C659](Yin_C_A0659_v1.md#a-finitely-presented-hyperlinear-example), with block sizes \(1,3,3,1\).

Write \(j\) in each source for its specified central involution.
The finite residual is the intersection of kernels of all homomorphisms to finite groups.
For either source \(S\) there is a finite list of true relations in a fixed finite marking such that **every solution of those relations sends \(j\) to the identity** in each of the following targets.

1. Take every group \(Q(e)\) in either [C696, (5)](Yin_C_A0696_v1.md#the-central-line-at-the-vertex-and-at-the-edges) or [C697, (6)](Yin_C_A0697_v1.md#the-loops), at every index with nonempty pruned list.
   Also take all groups whose finite residual has no involution.
   This includes the groups \(H,K(e),W(K(e)),B\) of [C700](Yin_C_A0700_v1.md#the-finite-residual) at such indices.
   Starting with these groups one may close under groups acting without inversions on trees with vertex stabilizers already obtained, and extensions with amenable quotient and kernel already obtained.
2. Keep the preceding targets and add all sofic groups.
   One may now close under subgroups, arbitrary direct products, finite extensions, restricted permutational wreath products for arbitrary actions of one group already obtained with lamps in another such group, and groups every finite multiplication table of which embeds in a group already obtained.
   One can also take extensions with kernel containing no involution and quotient already obtained.
   One may take groups acting without inversions on trees with vertex stabilizers already obtained and all edge stabilizers amenable or from part 1.
   These conclusions include marked limits and ordinary algebraic ultraproducts.
   The finite lists of relations depend only on the two sources.

In fact for each target every homomorphism from a finite-index subgroup of \(S\) kills \(j\), which belongs to every such subgroup.
Every such homomorphism kills the whole indicated \(\mathbb Z[1/2]/\mathbb Z\).
The finite relations obstruct detection even in exact unitary matrix representations over the integral group rings of these targets, of arbitrary positive matrix size.

Consequently neither these targets with the determinant bound nor their exact local models furnish the homomorphism in C659.
There is no assertion here that every constructed target has the bound.
We also do not rule out approximate solutions in normalized matrix distances or homomorphisms to other groups with the bound.

## Two finitely presented sources for the tests

We use some consequences of property (T) for discrete groups.
The references in this paragraph are to Bekka, de la Harpe and Valette, *Kazhdan's Property (T)*, draft of 23 February 2007.

* A discrete Kazhdan group has property (FH) by [Theorem 2.12.4(i), p. 139](../literature/pdf/BHV08--draft-2007.pdf#page=145) and hence property (FA) by [Theorem 2.3.6, p. 91](../literature/pdf/BHV08--draft-2007.pdf#page=97).
  For an action without inversions a fixed geometric edge also gives fixed vertices.
* Its finite-index subgroups have property (T) by [Theorem 1.7.1, p. 65](../literature/pdf/BHV08--draft-2007.pdf#page=71), since the finite coset space has an invariant probability measure.
  Its images have property (T) by pullback of representations and amenable images are finite by [Theorem 1.1.6, p. 35](../literature/pdf/BHV08--draft-2007.pdf#page=41).
* For a given finite generating set of such a group, some finite subset of its defining relations already gives a Kazhdan group.
  Use [Shalom's theorem as proved in Theorem 3.4.5, pp. 187–188](../literature/pdf/BHV08--draft-2007.pdf#page=193).
  Its proof takes any epimorphism from a free group of finite rank, enumerates its kernel and gives property (T) at a finite initial segment.

A central involution killed by every homomorphism from a group to a sofic group belongs to every finite-index subgroup and is killed by all its maps to sofic groups.
Indeed the action on the finite coset space proves the first assertion.
For the second, take the core in the original group of the kernel of such a map.
It is an intersection of finitely many conjugates since the subgroup has finite index and the kernel is normal there.
Inside the normal core of the subgroup, quotienting by this smaller core embeds the quotient in a finite product of the sofic images, using the conjugated homomorphisms.
The quotient of the original group by the smaller core is then sofic by [the finite extension argument of C555](Yin_C_A0555_v1.md#passing-to-systems-on-torsion-free-groups).
This proves the claim.

### The block group

For \(K_{\mathrm{dy}}\) take the full finite presentation from [C659](Yin_C_A0659_v1.md#the-finite-presentation-input-and-a-correction-in-degree-two).
The group has property (T) by [de Cornulier, corrected manuscript, Proposition 2.7, p. 4](../literature/pdf/Cor07--corrected-2010.pdf#page=4).
In [Definition 2.4, p. 3](../literature/pdf/Cor07--corrected-2010.pdf#page=3) we take \(p=2\), the indicated block sizes and the second group \(\Gamma/Z\) of the proposition, dividing by the integral corner.
The correction to the compact presentation criterion discussed in C659 does not enter the application of Proposition 2.7.
The involution is killed by every map to a sofic group by [C659](Yin_C_A0659_v1.md#a-finitely-presented-hyperlinear-example).

### A finite list for \(P\)

Use the fixed generators of \(\Gamma\) from C467 and \(y,d\).
All the symbols below in \(\Gamma\) can be treated as words there.
The group \(\Gamma\) has property (T) by [C467](Yin_C_A0467_v1.md#the-group).
Choose finite true relations on its generators giving property (T), as above.
Add the conjugation relations expressing the actions of \(y,d\) and their inverses on those generators.
Also add finite true relations of \(P\) forcing every sofic image to kill \(j\).
These exist by [the compactness argument of C659](Yin_C_A0659_v1.md#a-finite-family-of-relations-killing-one-word), applied to [the calculation for \(P\)](Yin_C_A0659_v1.md#a-concrete-starting-group).
Impose \(j^2=1\) and its commutation with all generators.

Use \(\mathfrak l\) for the additive group of traceless \(3\)-by-\(3\) integer matrices.
It has a basis consisting of the six off-diagonal matrix units and two consecutive diagonal differences.
In the ring notation of C467 consider the elements
\[
      T_{ik}=I+E_{ik}\ (i\ne k),\qquad
      X_A=I+X(e_2)A,\qquad U_A=I+U(1)A\qquad(A\in\mathfrak l).
\]
Here \(e_2\) is the second column basis vector for the arguments of the ring symbol \(X\).
The two additive copies lie in the elementary group before taking the quotient.
Indeed each off-diagonal basis element gives an elementary matrix.
For a term \(r=X(e_2)\) or \(U(1)\), the multiplication of \(I+rA\) and \(I+rB\) adds the arguments because \(r^2=0\).
The diagonal differences then follow by conjugating the off-diagonal elements, since
\[
       T_{ik}E_{ki}T_{ik}^{-1}
              =E_{ki}+E_{ii}-E_{kk}-E_{ik}.
\]
Impose commutativity on the eight basis words of each copy separately.
Define the words \(X_A,U_A\) by addition in these bases.
For each \(T_{ik}\) and each basis element impose the conjugations
\[
       T_{ik}X_A T_{ik}^{-1}=X_{T_{ik} A T_{ik}^{-1}},\qquad
       T_{ik}U_A T_{ik}^{-1}=U_{T_{ik} A T_{ik}^{-1}} .              \tag{1}
\]
On the right use the displayed integer transvection on the indices, regardless of the image of the word on the left.
Consequently (1) holds for all \(A\).
Require \(y,d\) to commute with the \(T_{ik}\)'s and the \(U_A\) basis words, as they do in C467.

For each \(i\) choose one \(k(i)\ne i\).
Use the commutator convention \([g,h]=ghg^{-1}h^{-1}\), and put
\[
             r_i=[X_{E_{i k(i)}},U_{E_{k(i)i}}].
\]
Impose that the \(r_i\) commute with each other and that each commutes with the two factors in its definition.
These are true relations since in the cover \(r_i=I+Z(e_2)E_{ii}\) and the ring terms of either product with \(X(e_2),U(1)\) vanish.
Finally impose
\[
 \begin{split}
       a&=\prod_i r_i,\qquad b=yay^{-1},\qquad c=y^2 a y^{-2},\\
       [a,b]&=[a,c]=[b,c]=1,\qquad abc=j,\qquad d a^2 d^{-1}=a .
 \end{split}                                                         \tag{2}
\]
Here \(a,b,c\) are the central words in \(\Gamma\) from [C467](Yin_C_A0467_v1.md#the-group), with \(a\) the class of \(z(e_2)\).

Let \(\widetilde P\) be the resulting finitely presented group and \(D\) the subgroup generated by the marked generators of \(\Gamma\).
It is normal by the conjugation relations, and has property (T) as a quotient of the finite Kazhdan presentation chosen first.
The whole presentation maps onto \(P\), so the central word \(j\) is still nonidentity.
It is killed by every map from \(\widetilde P\) to a sofic group.
For maps defined only on a subgroup of \(D\) we will use a separate calculation.

## The restriction from traceless matrices

### The involution in the finite residual

For \(m\ge0\), put \(g_i=y^i d^m\) for \(0\le i\le2\).
By (2),
\[
             (g_i a g_i^{-1})^{2^m}=y^i a y^{-i} .
\]
It follows that for **every** \(q\ge1\), writing \(q=2^m b_0\) with \(b_0\) odd, we have
\[
                    j=j^{b_0}=\prod_{i=0}^2(g_i a g_i^{-1})^q .    \tag{3}
\]
All three bases belong to \(D\) by normality.
Taking \(q\) equal to the order of a finite image of \(D\) proves \(j\in R_f(D)\), where \(R_f\) denotes the finite residual.
In particular \(j\) belongs to every subgroup \(D'\) of finite index in \(D\) and to \(R_f(D')\).
For the latter assertion the kernel of a finite quotient of \(D'\) has finite index in \(D\), so contains \(j\) by the finite coset action.

### The possible groups at the star

Write \(R=\mathbb Z[1/2]\).
For the following argument consider the group
\[
     \mathcal B=\left((R^3\times R^3\times (R/2\mathbb Z))
                      \rtimes\mathrm{SL}_3(\mathbb Z)\right)
                                      \rtimes\langle t\rangle,       \tag{4}
\]
where the first two coordinates are a row \(u\) and a column \(v\).
The three-coordinate law is
\((u,v,c)(u',v',c')=(u+u',v+v',c+c'+uv')\), with the last term reduced modulo \(2\mathbb Z\).
The linear action is \((u,v,c)\mapsto(u\ell^{-1},\ell v,c)\).
The infinite cyclic generator \(t\) doubles the row, halves the column and fixes the last entry and the linear factor.
This convention agrees with the star in [C697](Yin_C_A0697_v1.md#the-vertex) on writing the last entry of an additive site followed by a column as \(c-uv\).
It also contains the star of C696 with integral columns and no \(t\).

We claim that every homomorphism
\[
                        f:D'\longrightarrow\mathcal B               \tag{5}
\]
from a finite-index subgroup of \(D\) kills \(j\).
Its image has zero exponent of \(t\) since \(D'\) has property (T) and \(\mathbb Z\) has no nontrivial finite subgroup.
Let \(N\ge1\) be the factorial of the index of \(D'\) in \(D\).
Then \(h^N\in D'\) for every \(h\in D\), by the action on the cosets.

Fix any \(g\in\langle y,d\rangle\) and consider either additive family
\[
                 F(A)=g X_A g^{-1}\qquad\text{or}\qquad F(A)=U_A .
\]
It lies in \(D\) and has the conjugation rule (1), since \(g\) commutes with the \(T_{ik}\).
In both cases \(F(NA)\in D'\).
With \(e_{ik}(n)=I+n E_{ik}\) for \(i\ne k\), we have in \(D'\)
\[
       T_{ik}^N F(NA)T_{ik}^{-N}
         = F\big(N e_{ik}(N) A e_{ik}(-N)\big).                     \tag{6}
\]

### The linear and additive projections

We first record that any nonzero complex linear subspace of
\(\mathfrak l_{\mathbb C}=\mathbb C\otimes\mathfrak l\) invariant under all \(A\mapsto e_{ik}(N)A e_{ik}(-N)\) and their inverses is the entire space.
Taking the difference of the two operations and dividing by \(2N\) gives invariance under \(A\mapsto E_{ik} A-AE_{ik}\).
Commuting two such operations gives the operations for diagonal differences as well.
Commutation with \(\operatorname{diag}(1,2,-3)\) has six distinct nonzero eigenvalues on the off-diagonal matrix units and eigenvalue zero on diagonal matrices.
Polynomial interpolation therefore puts an off-diagonal matrix unit in the subspace if some member has any off-diagonal entry.
Otherwise commute a nonzero traceless diagonal member with a suitable \(E_{ik}\) to obtain the same conclusion.
Commuting that matrix unit with the opposite one yields a diagonal difference with three distinct entries.
Commuting it with all the \(E_{ik}\) gives all off-diagonal units, and their commutators give every diagonal difference.
This proves the assertion.

Project \(f(F(NA))\) to its linear factor and write the resulting matrix as \(\rho(A)\).
These are commuting complex matrices in dimension three.
They admit a common triangular form, by taking a joint eigenvector for the commuting basis images and proceeding on the quotient.
For existence of that vector, successively take an eigenspace of the next operator on the nonzero invariant space retained so far.
The diagonal entries are three characters of the additive group \(\mathfrak l\), possibly repeated.
As a multiset they are invariant under each conjugation of the indices in (6).
Indeed the traces are unchanged and distinct characters are linearly independent as functions.
For this last fact a shortest nonempty relation between distinct characters, translated and then subtracted after scaling to cancel one term, would be shorter and nonempty by choosing a translation distinguishing two terms.

The sixth power of each permutation of the distinct characters is trivial.
Thus every character \(\chi\) satisfies
\[
                  \chi(e_{ik}(6N)A e_{ik}(-6N)-A)=1 .
\]
With \(p=6N\), these differences span a subgroup containing \(p\mathfrak l\).
Using \(A=E_{kj}\) with \(i,k,j\) distinct gives \(p E_{ij}\), and \(A=E_{ki}\) gives \(p(E_{ii}-E_{kk})-p^2 E_{ik}\).
Consequently \(\rho(pA)\) is upper unitriangular in the chosen basis.

The map
\[
        A\longmapsto (\rho(pA)-I)-\tfrac12(\rho(pA)-I)^2
\]
is additive.
Expand a product of the commuting unipotent matrices, using that products of three strictly upper triangular matrices in dimension three vanish.
Its complex linear extension has image of dimension at most three, and its kernel is invariant under the operations of (6), because the polynomial respects conjugation.
The kernel is nonzero since the domain has dimension eight.
It is the full domain by the preceding calculation.
For a strictly upper triangular \(B\), the equality \(B-B^2/2=0\) forces \(B=0\) by invertibility of \(I-B/2\).
Hence \(\rho(pA)=I\) for every \(A\).

The images \(f(F(NpA))\) now lie in the three-coordinate subgroup in (4).
Projecting to either the row or the column gives an additive function into a rational space of dimension three.
Conjugation on these projections depends only on the linear part, since the \(t\)-exponent vanishes and the three-coordinate subgroup acts trivially on these two projections.
Thus each complexified function again has an invariant nonzero kernel by (6) and the dimension bound.
Both functions vanish identically.
We conclude that \(f(F(6N^2 A))\) lies on the last coordinate line, for either additive family and for **every** \(g\) above.

### Recovering the involution

Put \(l=6N^2\) and \(q=l^2\).
By the commutations imposed on \(r_i\) and the fact that \(g\) fixes \(U_A\), we have
\[
     (g a g^{-1})^q
        =\prod_i
          [g X_{l E_{i k(i)}}g^{-1},\, U_{l E_{k(i)i}}] .            \tag{7}
\]
Indeed a commutator commuting with both entries has its \(l^2\)-th power as the commutator of their \(l\)-th powers, by iterating the conjugation formula.
All the entries on the right belong to \(D'\).
Their images under \(f\) lie on the last coordinate line, so every commutator on the right maps to the identity.
Use (7) for the three \(g_i\)'s from (3) at this \(q\).
It follows that \(f(j)=1\), proving the claim.
The integer \(N\) was not required to be odd, and no finite list of relations depending on it has been added.

## The target groups

### The vertices are always sofic

Use a distinct symbol \(j_*\) for the module generator at the target star.
For either \(Q(e)\) the vertex is \(\mathcal V=V/Z(2\mathbb Zj_*)\) in the respective notation of [C696, (5)](Yin_C_A0696_v1.md#the-central-line-at-the-vertex-and-at-the-edges) or [C697, (6)](Yin_C_A0697_v1.md#the-loops).
Write
\[
           C_{\mathrm{star}}=Z(Rj_*)/Z(2\mathbb Zj_*)\le \mathcal V .
\]
This central subgroup maps injectively to \(\mathcal B\) under deletion of all other sites and the action of \(\Lambda\).
Indeed the star is fixed by \(\Lambda\), its coordinate projection commutes with the column, linear and scaling actions, and the graph relations allow deletion in C697.
In C696 take the \(j_*\)-component of the additive module and the indicated integral columns.
Thus this deletion gives a homomorphism
\[
                        \pi_*:\mathcal V\longrightarrow\mathcal B .
\]
On \(C_{\mathrm{star}}\) the homomorphism is the identity on the last coordinate \(R/2\mathbb Z\).

The group \(\mathcal V/C_{\mathrm{star}}\) is residually finite.
It is the embedded vertex of \(\bar Q(e)\) by [C696](Yin_C_A0696_v1.md#two-residually-finite-groups) or [C697](Yin_C_A0697_v1.md#compatibility-on-every-loop).
The other target \(\mathcal B\) in (4) is sofic.
Without \(t\), exhaust it by the subgroups with row and column coordinates in \(2^{-m}\mathbb Z\) and last entry in \(2^{-2m}\mathbb Z/2\mathbb Z\), keeping the full linear group.
Each such subgroup is residually finite.
Multiply row and column by \(2^m\) and last entry by \(2^{2m}\), identifying that entry with \(\mathbb Z/2^{2m+1}\mathbb Z\).
The product law is preserved by these scalings.
Reduce the rows, columns and linear matrices modulo arbitrarily large multiples of \(2^{2m+1}\), retaining the finite last coordinate.
These finite homomorphisms separate the elements by testing each entry.
The union is sofic by testing each finite list in one member.
Restoring \(t\) preserves soficity by [the cyclic extension argument of C555](Yin_C_A0555_v1.md#two-generators-suffice).

It follows that \(\mathcal V\) is sofic because the two maps just given embed it into \((\mathcal V/C_{\mathrm{star}})\times\mathcal B\).
Here one uses the product of permutation approximations and restriction to a subgroup.
This argument needs no coloring, including at a nonhalting index.

### The two tests on Kazhdan groups

Consider the two requirements that every map to \(G\) from a finite-index subgroup of \(K_{\mathrm{dy}}\) or of \(D\) kill its indicated \(j\).
In both cases \(j\) belongs to the finite residual of every such subgroup, by the finite coset argument and (3).
Thus the tests hold if \(R_f(G)\) contains no involution.
This includes the groups \(H\) of C700 by [their free finite residual](Yin_C_A0700_v1.md#the-finite-residual), and the torsion-free groups \(K(e), W(K(e)),B\) of [the same construction](Yin_C_A0700_v1.md#hyperlinearity-through-the-cyclic-constructions).

Both tests hold on each vertex \(\mathcal V\) above.
For \(K_{\mathrm{dy}}\) this follows from soficity of \(\mathcal V\) and the finite-index result on sofic images.
For a map from \(D'\) as in (5), the image of \(j\) is in \(C_{\mathrm{star}}\) since \(\mathcal V/C_{\mathrm{star}}\) is residually finite.
It is killed by \(\pi_*\) by (7).
Injectivity of \(\pi_*\) on \(C_{\mathrm{star}}\) gives triviality.

The two tests are inherited by any group acting without inversions on a tree with vertex stabilizers satisfying them.
Indeed each tested source subgroup has property (T), so every homomorphism into the acting group has image in a vertex stabilizer.
The [tree action for graph groups used in C586](Yin_C_A0586_v1.md#the-subgroup-and-its-presentation) now proves the assertions on both types of \(Q(e)\).
They also pass to extensions with amenable quotient and kernel satisfying the tests.
The image in the quotient of a tested source subgroup is finite, so the kernel of that composite still has finite index in the corresponding source.
Restriction to it proves the assertion.
This verifies both tests for all the groups formed in part 1.

### The larger family of targets

Now require only that every homomorphism to the target from any finite-index subgroup of \(K_{\mathrm{dy}}\) or \(\widetilde P\) kill \(j\).
These two source groups are finitely presented.
The requirement holds on every group in part 1, by intersecting the finite-index subgroup of \(\widetilde P\) with \(D\) and using the second test above.
It holds on every sofic group by the finite-index result on sofic images.
We check the remaining closures.

* Subgroups and arbitrary direct products follow by inclusion and the coordinate maps.
  For finite extensions take the preimage of the given finite-index subgroup and restrict to that finite-index subgroup of the source.
  For extensions with no involutions in the kernel, project to the quotient first and then use \(j^2=1\).
* Take a restricted wreath product \(B^{(X)}\rtimes H\) for any \(H\)-set \(X\) and with both \(B,H\) satisfying the requirement.
  If a tested image of \(j\) is nontrivial, it lies in the base by projection to \(H\).
  Its support is finite and nonempty.
  Since \(j\) is central in the source, conjugation by the whole image preserves this support.
  Conjugating by a base element preserves the support and a shift translates it.
  Choose any point of the support and take its stabilizer under the resulting action of the source subgroup.
  This stabilizer has finite index even in the original source since the orbit is finite, and it contains \(j\) because the projected image of \(j\) in \(H\) is trivial.
  Evaluation of the base coordinate at the chosen point gives a homomorphism on the stabilizer, since neither factor of a product moves that point.
  Applying the requirement on \(B\) to this homomorphism forces the coordinate of the image of \(j\) to be trivial, a contradiction.
* For the tree action of part 2, the image of a finite-index subgroup of \(K_{\mathrm{dy}}\) fixes a vertex as before.
  For a finite-index subgroup \(L\le\widetilde P\), the subgroup \(D'=L\cap D\) is normal in \(L\) and its image fixes a vertex.
  If this vertex is unique, the image of \(L\) fixes it by normality, and the requirement holds in its stabilizer.
  Otherwise the image of \(D'\) fixes an edge along the path between two fixed vertices.
  For an amenable edge stabilizer that image is finite by property (T), so \(j\) vanishes by (3).
  For an edge stabilizer from part 1 the test on \(D'\) gives the same conclusion.
* Every finite-index subgroup of either source is finitely presented by [the coset rewriting argument of C586, (7)](Yin_C_A0586_v1.md#the-subgroup-and-its-presentation).
  For a possibly nonnormal subgroup use the finite right cosets as the states, a representative for each and right multiplication by each letter.
  The same representative relations, rewritings from every state and lifted cancellations give the proof there, since every defining relator returns each state to itself.
  A map detecting \(j\) is therefore witnessed by a finite multiplication table of the target.
  Include the generator images and their inverses, the identity, and all partial products in the finitely many relators and a word for \(j\).
  Any table embedding preserves these equations and the distinction from the identity.
  This proves the claimed closure under finite table embeddings.
  In a marked limit, any specified finite table lifts for sufficiently late indices by testing its finitely many words and distinctions.
  In an algebraic ultraproduct choose representatives for the entries, then a single coordinate in the intersection of the finitely many sets of indices giving the required equations and distinctions.

This proves part 2 with the same two finite presentations throughout.
For the original \(P\) pull a homomorphism back to \(\widetilde P\).
For a finite-index subgroup of \(P\) take its preimage of finite index in \(\widetilde P\).
The selected finite list on the marking of \(P\) consists of the relations of \(\widetilde P\), with all auxiliary words expanded.
This establishes the uniform finite obstruction, with no bound needed on the indices in the proof.
For \(S=P\) or \(K_{\mathrm{dy}}\) the [surjective doubling endomorphism in C659](Yin_C_A0659_v1.md#a-concrete-starting-group) has kernel \(\langle j\rangle\) and the union of the kernels of its powers is the indicated central \(\mathbb Z[1/2]/\mathbb Z\).
This central subgroup lies in every subgroup of finite index since it is divisible and has no nontrivial finite image.
For any finite-index subgroup \(L\le S\), a tested homomorphism on \(L\) kills \(j\), so factors through the image of \(L\) under doubling.
This image again has finite index by surjectivity on \(S\).
Iterating proves the assertion on the entire central subgroup.

## Exact matrix tests

For any target \(G\) above and finite \(n\), a unitary \(U\in M_n(\mathbb Z G)\) for the usual involution has one nonzero entry per column, a signed group element.
Indeed the identity coefficient in the corresponding diagonal of \(U^*U\) is a sum of squares of integers equal to one.
The row conclusion follows from \(UU^*=I\).
These matrices form a group isomorphic to \((\{\pm1\}\times G)^n\rtimes\mathfrak S_n\), another target by part 2.
More generally the same argument about the target works for any exact monomial tests with entries in \(\mathbb T\times G\), since the discrete circle is abelian and sofic.
For the latter fact, a finite subset lies in a finitely generated abelian subgroup with separating finite quotients.
Hence solutions of the finite relations in these unitary groups also kill \(j\).
In particular no sequence of these exact solutions can match the regular trace on that word.

## Source and scope

On 15 December 2026 UTC we checked the cited statements in the February 2007 draft of Bekka, de la Harpe and Valette, including the argument in Theorem 3.4.5 on the chosen marking.
We also checked the block sizes, integral central quotient and property (T) conclusion in the corrected author version of de Cornulier, pp. 3–4.
Those results are used at statement level, with the fixed marking as in the indicated proof.
The other external results enter through the upstream arguments in their stated scopes.
The obstruction concerns the indicated targets and exact relations only.
It leaves the determinant question on both original dyadic groups open.

## Current assessment

[Selected decision](#decision-reviewed-finite-obstruction)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-15T23:28 |
| status | open |
| reason | The two dyadic involutions give tests for the proposed use of the coloring groups. Check the finite presentation in each case, the uniformity in the subgroup index and the exact scope of the target operations. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both uniform lists of relations, the two families of targets, homomorphisms from finite-index subgroups and exact tests of arbitrary size. |
| argument | [Sources](#two-finitely-presented-sources-for-the-tests) | The finite Kazhdan presentation and the commutator relations (1)–(2). |
| argument | [Traceless matrices](#the-restriction-from-traceless-matrices) | Finite residual and the dimension argument for both additive families at all finite indices, (3)–(7). |
| argument | [Targets](#the-target-groups) | Soficity at the vertex and each closure operation, including restricted wreath products over arbitrary actions. |
| argument | [Matrices](#exact-matrix-tests) | Signed group entries and the version with phases. |
| dependency | [C467](Yin_C_A0467_v1.md#the-group) | Marking, property (T), central elements and both free actions. |
| dependency | [C659](Yin_C_A0659_v1.md#a-finite-family-of-relations-killing-one-word) | Compactness, both dyadic examples, central quotients, finite presentation and determinant criterion. |
| dependency | [C696](Yin_C_A0696_v1.md#the-central-line-at-the-vertex-and-at-the-edges) | First family of targets and [residual finiteness after deletion](Yin_C_A0696_v1.md#two-residually-finite-groups). |
| dependency | [C697](Yin_C_A0697_v1.md#the-vertex) | Second family, the star and the reductions [compatible on every loop](Yin_C_A0697_v1.md#compatibility-on-every-loop). |
| dependency | [C700](Yin_C_A0700_v1.md#the-finite-residual) | The finite residual and torsion-free examples. |
| dependency | [C555](Yin_C_A0555_v1.md#passing-to-systems-on-torsion-free-groups) | Soficity in finite and [cyclic extensions](Yin_C_A0555_v1.md#two-generators-suffice). |
| dependency | [C586](Yin_C_A0586_v1.md#the-subgroup-and-its-presentation) | Tree actions, coset rewriting and finite presentation of finite-index subgroups. |
| dependency | [Bekka, de la Harpe and Valette](../literature/pdf/BHV08--draft-2007.pdf#page=193) | Theorem 3.4.5 in the given marking, with Theorems 1.1.6, 1.7.1, 2.3.6 and 2.12.4(i) [in the indicated scopes](#two-finitely-presented-sources-for-the-tests). |
| dependency | [de Cornulier](../literature/pdf/Cor07--corrected-2010.pdf#page=4) | Proposition 2.7 in the corrected manuscript for property (T) at the integral central quotient. |

### Decision reviewed-finite-obstruction

| Field | Value |
| --- | --- |
| date | 2026-12-15T23:48 |
| status | proved |
| reason | Both lists apply uniformly to the target groups in the statement, with the finite-index argument for the second family using the subgroup from the Kazhdan presentation. Evaluation on a stabilizer gives the conclusion for arbitrary sets of sites. The result excludes the specified maps, leaving both determinant questions open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both uniform lists of relations, the two families of targets, homomorphisms from finite-index subgroups and exact tests of arbitrary size. |
| argument | [Sources](#two-finitely-presented-sources-for-the-tests) | The finite Kazhdan presentation and the commutator relations (1)–(2). |
| argument | [Traceless matrices](#the-restriction-from-traceless-matrices) | Finite residual and the dimension argument for both additive families at all finite indices, (3)–(7). |
| argument | [Targets](#the-target-groups) | Soficity at the vertex and each closure operation, including restricted wreath products over arbitrary actions. |
| argument | [Matrices](#exact-matrix-tests) | Signed group entries and the version with phases. |
| dependency | [C467](Yin_C_A0467_v1.md#the-group) | Marking, property (T), central elements and both free actions. |
| dependency | [C659](Yin_C_A0659_v1.md#a-finite-family-of-relations-killing-one-word) | Compactness, both dyadic examples, central quotients, finite presentation and determinant criterion. |
| dependency | [C696](Yin_C_A0696_v1.md#the-central-line-at-the-vertex-and-at-the-edges) | First family of targets and [residual finiteness after deletion](Yin_C_A0696_v1.md#two-residually-finite-groups). |
| dependency | [C697](Yin_C_A0697_v1.md#the-vertex) | Second family, the star and the reductions [compatible on every loop](Yin_C_A0697_v1.md#compatibility-on-every-loop). |
| dependency | [C700](Yin_C_A0700_v1.md#the-finite-residual) | The finite residual and torsion-free examples. |
| dependency | [C555](Yin_C_A0555_v1.md#passing-to-systems-on-torsion-free-groups) | Soficity in finite and [cyclic extensions](Yin_C_A0555_v1.md#two-generators-suffice). |
| dependency | [C586](Yin_C_A0586_v1.md#the-subgroup-and-its-presentation) | Tree actions, coset rewriting and finite presentation of finite-index subgroups. |
| dependency | [Bekka, de la Harpe and Valette](../literature/pdf/BHV08--draft-2007.pdf#page=193) | Theorem 3.4.5 in the given marking, with Theorems 1.1.6, 1.7.1, 2.3.6 and 2.12.4(i) [in the indicated scopes](#two-finitely-presented-sources-for-the-tests). |
| dependency | [de Cornulier](../literature/pdf/Cor07--corrected-2010.pdf#page=4) | Proposition 2.7 in the corrected manuscript for property (T) at the integral central quotient. |
| support | [The Stacks Project](../audits/literature/The26b/readme.md#linear-independence-of-characters) | Lemma 9.13.1 on independence of characters, also proved directly in the argument. |
| support | [Robinson](../literature/pdf/Rob96.pdf#page=181) | Theorem 6.1.8(i) and Exercise 6.1.6 on coset rewriting at nonnormal finite index, as compared in R658. |
| review | [R658](../audits/reviews/Yin_R_A0658_v1.md#finding) | Independent check of both lists, the uniform exponent, target operations, matrix tests, source attributions and the upstream scopes. |
