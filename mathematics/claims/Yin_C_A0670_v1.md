---
author: Yin
---

# Finite extensions of groups acting on two trees with bounded finite pair stabilizers

On 15 December 2026 UTC I combined the [two-family comparison](Yin_C_A0669_v1.md#statement) with a comparison across different pairs for [A0005](../tasks/Yin_T_A0005_v1.md#contract) and [A0001](../tasks/Yin_T_A0001_v1.md#contract).
The key step is that the **intersection** of the two categories of cones over the subgroup is independent of the pair of trees.
I obtained this comparison by using simple multiplicities in both directions.
A delegated researcher for Yin supplied the additional analysis of a commensurator preserving a line, including the endomorphisms used in (6) below.
This permits \(F_2\times\mathbb Z\) and a nonzero translation character on a free subgroup.

## Statement

Let \(K\le G\) be any subgroup of finite index in a discrete group.
Suppose \(K\) acts componentwise by simplicial automorphisms on two nonempty trees, with the stabilizer in \(K\) of each vertex pair finite and their orders uniformly bounded.
There is no assumption of local finiteness, cocompactness, normality or an action of \(G\) on the trees.
Use [C640 (1)–(3)](Yin_C_A0640_v1.md#rings-and-trace-groups) for \(D_G,R_G\), the rank denominator \(d(G)\), the finite-subgroup denominator \(\ell(G)\) and the center-valued conclusion.
Use left convolution, canonical group trace and unnormalized matrix trace.

Then \(D_G=R_G\) is semisimple Artinian and both maps
\[
       \bigoplus_{\substack{U\le G\\ |U|<\infty}} K_0(\mathbb CU)
          \longrightarrow K_0(\mathbb CG)
          \longrightarrow K_0(D_G)
\]
are surjective.
The center-valued conclusion holds and
\[
                          d(G)=\ell(G)<\infty .
\]
Thus every finite rectangular matrix over \(\mathbb CG\) has kernel dimension in \(\ell(G)^{-1}\mathbb Z_{\ge0}\).
When \(G\) is torsion-free this gives integrality and \(D_G\) is a division ring.

There is also a comparison over \(K\) alone for any nonempty finite collection of pairs satisfying the same bound on each pair.
In the notation specified below the common category in (5) does not depend on the pair, including for different choices of finite-index free subgroups at the vertices.
In the idempotent-completed quotient by this category the indicated generators have no negative Hom groups.
Their degree-zero maps vanish between supports that are not commensurable up to \(K\)-conjugacy, and every map \(f\) between finite sums has a reverse \(g\) with \(fgf=f\).

## Argument

### Conventions over the subgroup

Subdivide to remove inversions.
This preserves the bound up to a factor of at most four, by the permutations of the endpoint sets.
For now take the given group \(K\) and any collection as in the last assertion of the statement.
Write \(A,B\) for two trees of one pair.
Write \(P_J:=\mathbb CJ\), \(R:=P_K\), and \(D_J\) for the actual division closure of \(P_J\).
For a tree \(T\) of a pair write \(A_T\) for its vertex localization inside \(D_K\), as in [C666](Yin_C_A0666_v1.md#statement).
Use left modules.
For any free group \(J\) occurring here, use \(\mathcal E_J\) for the category of finitely presented \(P_J\)-modules killed by derived extension to \(D_J\).
Call the simples satisfying [C665 (2)](Yin_C_A0665_v1.md#a-category-over-a-single-commensurator) the selected simples.
Use \(\operatorname{Ind}\) for ordinary group ring induction.
Write \(D=D_K\) and let \(\mathcal E_{A_T}\) denote the abelian length category of finitely presented \(A_T\)-modules killed by derived extension to \(D\), as in [C667](Yin_C_A0667_v1.md#statement).
For each tree \(T\) use the matrix list and the thick category \(\mathcal T_T\subseteq\operatorname{Perf}(R)\) of the corresponding cones, with the ordinary heart \(\mathcal F_T\), as in [C669](Yin_C_A0669_v1.md#algebraic-inputs) for one pair.
Specifically choose a free subgroup of finite index at one vertex of every orbit and take all square matrices over each such free group algebra invertible over its actual division closure.
Use the first option of C669 hypothesis 3 on each tree.
It holds for one pair by the argument there, with the root condition of [C665](Yin_C_A0665_v1.md#the-graph-case) automatic for one action of \(K\).
Conjugates of the chosen free subgroups may be used.

The module generators \(\mathcal P_T\) are the inductions to \(K\) of selected simples on nontrivial finitely generated subgroups \(L\) of these free groups.
Call \(L\) the support of such a generator and use its commensurability class up to \(K\)-conjugacy.
Changing the choices at the vertices preserves the additive closure under summands of the generators and hence the thick category.
In fact one can pass to the intersection of two finite-index choices, apply [C665 on restriction and induction](Yin_C_A0665_v1.md#changing-the-subgroup-by-finite-index) to the corresponding finite-index subgroup of \(L\), and use averaging.
Opposite supports in a pair have trivial intersection after any conjugacy, since their intersection is finite and the supports are torsion-free.

For a tree \(T\) of any pair and a generator \(Y\) from any tree, the derived extension \(A_T\otimes_R^{\mathbf L}Y\) is concentrated in degree zero.
Its square differential becomes invertible over \(D\) and \(A_T\subseteq D\).
If the support fixes a vertex of \(T\) this extension vanishes by inversion in the vertex division closure.
If the support acts freely on \(T\), the unit is injective by [faithful flatness in C666](Yin_C_A0666_v1.md#faithful-flatness), since the graph ring on the support is just its group algebra.
Then the extension is semisimple in \(\mathcal E_{A_T}\) by [C667 (23)](Yin_C_A0667_v1.md#statement), and the extensions of two such generators have no common simple constituent unless the supports are commensurable up to conjugacy, by C667 (34).

### The case of an invariant line

Let \(L\) be a nonabelian support on \(A\), let \(H=\operatorname{Comm}_K(L)\) and suppose \([H:L]=\infty\).
By [C668](Yin_C_A0668_v1.md#the-two-possibilities-for-a-commensurator) either \(L\) fixes a vertex of one tree and acts freely on the other for every pair, or the line case there applies.
In the latter case use (1) and (2) of [that argument](Yin_C_A0668_v1.md#a-direct-product-of-finite-index).
In particular \(H_0:=F\times\langle z\rangle\) has finite index in \(H\), \(F\) has finite index in \(L\), both factors are normal in \(H\), and \(z\) translates on a line \(S\) of \(A\) fixed pointwise by \(F\).
If \(z\) translates on a tree \(T\), it has positive displacement \(m\) in the chosen orientation and \(F\) acts on its axis by a translation character \(\chi\).
Then \(F_1=\ker(\chi\bmod m)\) satisfies
\[
   F_1\times\langle z\rangle=F_\chi\times\langle z\rangle,\qquad
   F_\chi=\{f z^{-\chi(f)/m}:f\in F_1\},
\]
and \(F_\chi\) fixes the axis pointwise.

Assume the line case (1) and take \(M\) in the category \(\mathcal A_L\) of [C665](Yin_C_A0665_v1.md#projectives-and-finite-presentations) for the single tree \(A\).
It is the cokernel of a map between finite sums of \(\operatorname{Ind}_L^H V\) with \(V\) selected simple.
Write \(Z_L(M):=\operatorname{Ind}_H^K M\).
There is a submodule
\[
                 M_0:=\{u\in M:p(z)u=0
                     \text{ for some }0\ne p\in\mathbb C[t^{\pm1}]\}
\]
with the following properties.

1. For **every** tree \(T\) in the pairs,
   \[
                       A_T\otimes_R^{\mathbf L} Z_L(M_0)=0 .         \tag{3}
   \]
2. The quotient \(Z_L(M/M_0)\) is a summand of finite sums of \(\operatorname{Ind}_F^K V\) for selected simples \(V\) on \(F\).
   In particular its derived extension to \(A_B\) is concentrated in degree zero and is nonzero if \(M\ne M_0\).

### The Laurent polynomial calculation

Let \(H_0:=F\times\langle z\rangle\) and \(P:=\mathbb C[t^{\pm1}]\), identifying \(t\) with \(z\).
For \(h\in H\) we have \(H_0\cap h L h^{-1}=F\).
Indeed \(F\) is normal in \(H\) and lies in \(L\).
On the other hand every element of \(h L h^{-1}\) fixes a vertex of \(A\), whereas an element of \(H_0\) with nonzero \(z\)-exponent translates on \(S\).
The double cosets therefore express the restriction to \(H_0\) of each \(\operatorname{Ind}_L^H V\) as a finite sum of modules \(\operatorname{Ind}_F^{H_0} W\) for selected simples \(W\) on \(F\), by [the finite-index result of C665](Yin_C_A0665_v1.md#changing-the-subgroup-by-finite-index).
These modules are \(W\otimes_{\mathbb C}P\) with the two factors acting separately.

The endomorphism division ring of a simple \(W\) here is \(\mathbb C\).
In fact by [C435, reduction and uniqueness](Yin_C_A0435_v1.md#reduction-and-uniqueness) it acts on each intrinsic vertex space for a free action of \(F\) on a locally finite tree, for instance its Cayley tree for a finite free basis.
Some such finite-dimensional space is nonzero and the representation there is faithful since every nonzero endomorphism is invertible.
Subtracting an eigenvalue on this space proves the assertion.
Between different simple types the Hom group is zero by simplicity in the full abelian category.
Consequently maps of the restricted sums are matrices over \(P\) on each multiplicity space separately.
Indeed a map from \(W\) to the sum of the translates of an inducing module has only finitely many nonzero coordinates by finite generation, and \(H_0\)-linearity specifies all the translates by \(z\).
Taking the cokernel gives
\[
                M|_{H_0}\cong
                    \bigoplus_i W_i\otimes_{\mathbb C} N_i          \tag{4}
\]
with finitely many selected simples \(W_i\) and finitely presented \(P\)-modules \(N_i\).

Each \(N_i\) is a direct sum of a finite free module and a torsion module with a finite filtration by \(P/(t-\lambda)\), \(\lambda\in\mathbb C^\times\).
Indeed Euclidean row and column reduction gives a diagonal presentation after clearing powers of the unit \(t\), and each nonzero polynomial factors into linear factors.
The submodule \(M_0\) is exactly the sum of the torsion terms in (4), since on every free term multiplication by a nonzero Laurent polynomial is injective.
It is \(H\)-stable since \(H\) conjugates \(z\) to \(z^{\pm1}\).
Moreover one nonzero \(p\in P\) annihilates all of \(M_0\) on evaluation at \(z\), by taking the product of the finitely many nonzero diagonal relations for the torsion terms.
Multiplying by \(p(t^{-1})\) as well makes the evaluated element central in \(P_H\).
Its kernel on \(M\) is still \(M_0\), which therefore also belongs to \(\mathcal A_L\) by closure under kernels.
The restriction of \(M/M_0\) to \(H_0\) is thus a finite sum of inductions from \(F\) of selected simples.
The section of induction by averaging over \(H/H_0\) gives the summand assertion in 2.
Each of these inductions to \(K\) has a two-term finite free resolution with differential invertible over \(D_K\) by [C655](Yin_C_A0655_v1.md#the-free-group-inputs).
The differential remains injective over \(A_B\subseteq D_K\).
The unit into the extension to \(A_B\) is injective by the [single-pair argument before C669 (16)](Yin_C_A0669_v1.md#supports-occurring-in-both-families), since the intersections of the support with opposite stabilizers are trivial.
Both properties pass to summands, proving 2.

### Vanishing on a tree with a translation character

By the same averaging section, exact induction and (4), it suffices for (3) to treat
\[
             \operatorname{Ind}_{H_0}^K(W\otimes\mathbb C_\lambda)
\]
where \(W\) is a selected simple over \(F\) and \(z\) acts by \(\lambda\ne0\).
Over \(H_0\) the module is the cokernel of \(z-\lambda\) on \(\operatorname{Ind}_F^{H_0}W\).
The map is injective by the Laurent polynomial description.
If \(z\) fixes a vertex of \(T\), then \(z-\lambda\) is invertible in \(A_T\) by its inverse in \(D_{\langle z\rangle}\) in that vertex closure.
On the resolution of the induction obtained from a finite free resolution of \(W\), multiplication by this central element of \(P_{H_0}\) lifts the indicated map.
On extending to \(A_T\) it acts by right multiplication in each free coordinate and is invertible, with inverse commuting with all the \(P_F\)-coefficients of the differential.
Induction preserves free resolutions, so the cone gives the required vanishing.

If \(z\) translates on \(T\), first restrict to \(F_1\times\langle z\rangle\) of (2) and use the finite-index section again.
On \(F_\chi\), through the isomorphism \(f\mapsto f z^{-\chi(f)/m}\) from \(F_1\), the module is \(W|_{F_1}\) twisted by the character \(f\mapsto\lambda^{-\chi(f)/m}\).
This restriction and twist belong to \(\mathcal E_{F_\chi}\) under transport.
For restriction use finite index.
For the twist, on a free group the actual rank of every group ring matrix is its inner rank by [C398, conclusion 4](Yin_C_A0398_v1.md#conclusions) on a graph of trivial groups.
Any character into \(\mathbb C^\times\) gives a ring automorphism multiplying each group element by its character value.
It preserves inner ranks by transporting all factorizations in both directions.
Twisting a finite free presentation applies this automorphism or its inverse to the entries, so the differential is still invertible over the division ring.
No unitarity of the character is required.

Now \(F_\chi\) fixes a vertex in \(T\), hence the induction from \(F_\chi\) of this twisted module to \(K\) is killed by derived extension to \(A_T\), by inversion of its presentation over \(D_{F_\chi}\).
Using the second product in (2), multiplication by \(z-\lambda\) on the induction from \(F_\chi\) gives the same two-term description of the module restricted to \(F_1\times\langle z\rangle\).
Both terms after induction to \(K\) are killed by derived extension to \(A_T\), proving (3).

### Invariance of the common category

For any two pairs we claim that
\[
   \mathcal C_{A,B}:=\mathcal T_A\cap\mathcal T_B
              =\mathcal T_T\cap\mathcal T_{T'}=:\mathcal C_{T,T'}.   \tag{5}
\]
The two categories in the first intersection admit ordinary truncations, so the intersection does too.
Take \(X\) in its ordinary heart.
Use the filtration in [C665](Yin_C_A0665_v1.md#ordinary-truncations) for the action on \(A\), refining the finite sums to single components \(Z_L(M)\).
Each such component has a length-one resolution by summands of finite sums of generators \(\mathcal P_A\) on this same support, by [C665, projectives and finite presentations](Yin_C_A0665_v1.md#projectives-and-finite-presentations) followed by exact induction.
Apply \(A_B\otimes_R^{\mathbf L}-\).
Within each component this gives a complex with possible cohomology only in degrees \(-1,0\).
Its cohomology belongs to \(\mathcal E_{A_B}\) with simple constituents among those of the extensions of the relevant generators, by kernels and cokernels in that full exact abelian subcategory.
The same is true along the filtration by the cohomology exact sequences, using closure under extensions.
The alternating sum of the multiplicities of any simple of \(\mathcal E_{A_B}\) in degrees zero and \(-1\), in that order, is additive along this filtration.
The total for \(X\) is zero.
By C667 (34) the sets of possible simple constituents are disjoint for different classes of supports, since all the supports act freely on \(B\).
Thus the total is zero separately at each class.

If \([\operatorname{Comm}_K(L):L]<\infty\), each \(Z_L(M)\) is a summand of finite sums of generators \(\mathcal P_A\) on its class.
Indeed \(M|_L\) is a finite sum of selected simples by its finite cover by C665 (3) and finite index, and averaging splits off \(M\).
Every nonzero such summand has nonzero extension to \(A_B\) in degree zero by the unit injection for the generators, which passes to summands.
Thus every occurrence of this class contributes a nonnegative vector, nonzero if the factor is nonzero.
No nonzero factor of this class occurs.
It follows by [C665 (6)](Yin_C_A0665_v1.md#comparison-between-the-enlarged-categories) and the filtration that
\[
                  \operatorname{Hom}_R(Y,X)=0                    \tag{a}
\]
for each \(Y\in\mathcal P_A\) with support of finite index in its commensurator.

For a line case \(L\), each component \(Z_L(M)\) gives precisely the nonnegative multiplicities of the degree-zero extension of \(Z_L(M/M_0)\), by (3) and assertion 2.
Some multiplicity is positive if \(M/M_0\ne0\).
Only the same commensurability class up to conjugation could contribute a negative value to cancel it, and every component of that class is treated at the same representative \(L\).
Thus each such component has \(M=M_0\).
By (3) its extension to **every** tree of every pair vanishes.
Apply the argument also to the \(B\)-filtration using extension to \(A_A\).

Take a tree \(T\) of any pair.
The two filtrations of \(X\) just obtained give two lists of possible simple constituents of every cohomology module of \(A_T\otimes_R^{\mathbf L}X\).
The factors in the line cases vanish by (3).
Every remaining support is cyclic or has the branching case of C668, and therefore fixes a vertex of \(T\) or acts freely on \(T\).
The first possibility again gives zero.
In the free case the same resolutions and cohomology sequences show that all constituents must occur among extensions of generators at the free supports on that list.
But opposite supports from \(A,B\) have trivial intersection after any conjugacy, and hence by C667 (34) no constituent is possible in both descriptions.
Therefore \(A_T\otimes_R^{\mathbf L}X=0\).
The [module criterion C669 (15)](Yin_C_A0669_v1.md#arbitrary-acyclic-modules) for \(T\) puts \(X\) in \(\mathcal F_T\), since \(X\) is finitely presented.
The bounded truncations in \(\mathcal C_{A,B}\) now show \(\mathcal C_{A,B}\subseteq\mathcal T_T\).
Apply this also to \(T'\) and use symmetry among pairs to obtain (5).

### Comparing generators in the quotient

Write \(\mathcal C\) for the category in (5).
Let \(\mathcal T\) be generated thickly by all the \(\mathcal T_T\) inside \(\operatorname{Perf}(R)\), and let \(\mathcal Q\) be the idempotent completion of its quotient by \(\mathcal C\).
For a target generator \(Y\in\mathcal P_A\), choose the paired \(B\).
By the [roof argument of C669 (21)–(22)](Yin_C_A0669_v1.md#the-quotient-by-the-common-kernel), a map \(X\to Y[i]\) in \(\mathcal Q\) for any module generator \(X\) from the list vanishes if \(i<0\), and for \(i=0\) it has a roof
\[
            X\longrightarrow Z\longleftarrow Y,\qquad
            0\longrightarrow Y\longrightarrow Z\longrightarrow C_0
                                      \longrightarrow0
\]
where \(C_0\) is in the ordinary heart of \(\mathcal C\).
Indeed the argument only uses ordinary truncations in \(\mathcal C\), vanishing of maps from its heart to \(Y\) by the unit injection into \(A_B\otimes_R Y\), and that \(X\) is an ordinary module.
The middle module \(Z\) is in \(\mathcal F_A\) and its first Tor with \(A_B\) vanishes by this exact sequence.
By [C669 (18)–(19)](Yin_C_A0669_v1.md#modules-killed-by-both-localizations) the kernel under its unit into \(A_B\otimes_R Z\) belongs to \(\mathcal C\).
Thus degree-zero Hom injects into the Hom after extension to \(A_B\) for any source generator.
Indeed all these generators have derived extension concentrated in degree zero.
If the extended numerator vanishes, the original numerator factors through that common kernel.

For a source support of finite index in its commensurator, (a) holds using the pair containing the source and (5).
Every numerator then factors through \(Y\) itself, so [C656](Yin_C_A0656_v1.md#which-double-cosets-can-contribute) gives zero unless the supports are commensurable up to conjugacy.
For a source of infinite index in its commensurator with cyclic or branching support, the extension to \(A_B\) either vanishes by ellipticity or has no simple constituent in common with the extension of \(Y\), except for the same commensurability possibility.
Thus again the Hom vanishes between distinct classes.

### Morphisms out of a generator in the line case

Continue to use the line case (1) on the source pair \(A,B\).
Take any selected simple \(W\) for \(F\) and put
\[
                X:=\operatorname{Ind}_F^K W,\qquad
                \rho_p(r\otimes w):=r p(z)\otimes w
                            \quad(0\ne p\in\mathbb C[t^{\pm1}]).
\]
This \(R\)-linear map \(X\to X\) is well defined since \(z\) centralizes \(F\).
We claim
\[
 \begin{aligned}
       &\rho_p\text{ is invertible in }\mathcal Q,\\
       &\text{for every }C_0\text{ in the ordinary heart of }\mathcal C
          \text{ and every }u:X\to C_0\text{ over }R,\\
       &\hspace{35mm} u\rho_p=0\text{ for some nonzero }p .
 \end{aligned}                                                  \tag{6}
\]
Here \(p\) in the last line may depend on \(u\).

Indeed by first inducing to \(H_0=F\times\langle z\rangle\), the endomorphism \(\rho_p\) is injective and its cokernel is
\[
                   \operatorname{Ind}_{H_0}^K
                         (W\otimes_{\mathbb C}P/pP).
\]
This follows from multiplication by \(p\) on \(W\otimes_{\mathbb C}P\) and exact group induction.
The cokernel is perfect as the cone of an endomorphism of a module with a finite free resolution.
Its finite filtration by inductions of the \(W\otimes\mathbb C_\lambda\) used in [the proof of (3)](#vanishing-on-a-tree-with-a-translation-character) shows that its derived extension to each tree ring is zero.
By C669 (15) the cokernel is in \(\mathcal C\), proving the first assertion.

Filter \(C_0\) using \(A\) and the component categories in C665, choosing \(L\) as the representative for its class.
The module \(X\) is \(Z_L(\operatorname{Ind}_F^H W)\), where the inner induction belongs to \(\mathcal A_L\) by first inducing to \(L\) and using the finite-index result for selected simples.
Compose \(u\) with the projection onto the last filtration factor.
If this factor is from another class the composite is zero by [C665 (6)](Yin_C_A0665_v1.md#comparison-between-the-enlarged-categories).
For a factor \(Z_L(M)\) in the same class, the same formula says that the composite is induced from an \(H\)-linear map
\[
                    b:\operatorname{Ind}_F^H W\longrightarrow M .
\]
We proved from the alternating multiplicities that \(M=M_0\).
Choose a single nonzero \(p\) with \(p(z)M=0\) by (4).
For \(h\in H\) we have
\[
               b(hp(z)\otimes w)=h p(z)b(1\otimes w)=0 .
\]
Consequently precomposition with \(\rho_p\) puts the image of \(u\) in the penultimate term.
Using \(p=1\) for a zero composite and multiplying the resulting polynomials along the finite filtration proves (6).

Now let \(Y\) be any generator from any tree on the list, with support not commensurable up to \(K\)-conjugacy with \(L\).
The [calculation of roofs](#comparing-generators-in-the-quotient) using (5) represents a degree-zero morphism \(X\to Y\) in \(\mathcal Q\) by
\[
          X\xrightarrow{f} Z \xleftarrow{j}Y,\qquad
          0\longrightarrow Y\xrightarrow{j}Z
                \xrightarrow{\pi}C_0\longrightarrow0
\]
with \(C_0\) in the ordinary heart of \(\mathcal C\).
This part of the roof calculation only uses the chosen pair for \(Y\), its unit injection and ordinary truncations in \(\mathcal C\).
Apply (6) to \(\pi f\).
Then \(f\rho_p\) factors through \(j\) by an ordinary \(R\)-map \(X\to Y\).
That map is zero by the [double coset criterion of C656](Yin_C_A0656_v1.md#which-double-cosets-can-contribute).
Since \(\rho_p\) is invertible in the quotient, the original morphism is zero there.
Every generator \(\operatorname{Ind}_L^K V\) from this class is a summand of a finite sum of the indicated \(X\)'s by restriction to \(F\) and averaging.
Thus
\[
           \operatorname{Hom}_{\mathcal Q}
                 (\operatorname{Ind}_L^K V,Y)=0                    \tag{7}
\]
for all such \(Y\), without an assumption about the behavior of either support on the other's pair.

### Splitting and the finite extension

For one fixed class a finite collection of generators can all be realized as summands of finite sums of generators in a single \(\mathcal P_A\) by conjugation and passage to common finite-index subgroups.
Indeed fix the support of one member, conjugate all the others into its commensurability class, and use intersections with that first support, the finite-index result of C665 and the averaging section.
The calculation of Hom for this single pair is unchanged in the larger category.
A roof for its two objects can be taken inside the thick category of the pair since every cone of a denominator is in \(\mathcal C\).
Equivalently the injectivity just proved and the explicit lifts in C669 (21) give the full Hom in the larger category.
Every map between finite sums of generators in this class has a reverse \(g\) with \(fgf=f\) by semisimplicity after extension and C669 (21), extending by zero and compressing a reverse when passing to summands.
Using finitely many distinct classes and their mutual zero Hom gives the same conclusion for all finite sums.

For the assertion about \(G\), replace \(K\) by its normal core, which retains the bound and the componentwise action.
Take all transports of the original pair by representatives of \(G/K\) as in [C668](Yin_C_A0668_v1.md#a-graph-of-conjugate-tree-actions), without restrictions on the graph of these transports.
Then \(\mathcal T\) and \(\mathcal C\) are invariant under \(G\), by the independence of choices and (5).
Induction and restriction take \(\mathcal T\) and the thick category \(\mathcal T_G\) of the combined list over \(\mathbb CG\) into one another.
Indeed restriction of an induction is the sum of its finitely many transports, and each summand belongs to the prescribed category over \(K\).
The same applies to \(\mathcal C\) and the subcategory of \(\mathcal T_G\) defined by restriction into \(\mathcal C\).
Thus the [finite induction and averaging argument of C669](Yin_C_A0669_v1.md#passage-to-the-overgroup) applies verbatim with the entire collection of pairs.
In detail the restricted generators are summands of finite sums of the generators just compared.
Adjunction gives negative Hom vanishing for the inductions and the averaging section transports the reverse maps to the overgroup.
Sorting the shifts gives the bounded structure on the idempotent-completed quotient there, while the category restricting into \(\mathcal C\) has bounded ordinary truncations.
The two first negative groups vanish as in that proof, hence \(K_{-1}(\mathcal T_G)=0\).

By the [cokernel injection of C424](Yin_C_A0424_v1.md#a-localization-observation), \(K_0(\mathbb CG)\) surjects onto the projective group of the formal simultaneous localization.
The transported list has uniformly bounded finite tuple stabilizers, since it includes a complete pair.
The combined set of commensurability classes of the vertex stabilizers is preserved by conjugation by \(G\).
Hence [C666](Yin_C_A0666_v1.md#products-of-arbitrary-vertex-localizations) with [C664 (12)](Yin_C_A0664_v1.md#finite-extensions-and-the-remaining-projective-map) supplies the last hereditary surjection onto \(K_0(D_G)\).
The conclusion \(D_G=R_G\) and semisimplicity follow from [C399 v4](Yin_C_A0399_v4.md#an-iteration-and-its-consequences), including at finite index.
The finite-subgroup bound for \(G\) follows since every finite subgroup of \(K\) fixes a vertex pair and the overgroup index is finite.
Now [two-tree assembly](Yin_C_A0640_v1.md#two-tree-assembly) and the [induction and trace argument of C640](Yin_C_A0640_v1.md#from-ordinary-projective-induction-to-the-sharp-denominator) give the first surjection, the center-valued conclusion and the sharp rank denominator.
For \(G\) torsion-free the only projection traces in \(D_G\) are zero and one by the same trace calculation.
Any nonzero nonunit in the semisimple ring would give a nontrivial support projection, so \(D_G\) is a division ring.

This argument uses two tree actions in the subgroup, even for conclusions on the finite overgroup.
It does not settle the questions for arbitrary groups with bounded torsion or arbitrary torsion-free groups.

## Current assessment

[Selected decision](#decision-reviewed-finite-extensions-of-two-tree-actions)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-15T18:45 |
| status | open |
| reason | The candidate comparison across arbitrary pairs would give the sharp denominator and the center-valued conclusion for every finite overgroup. It needs evaluation of the new common category and line arguments together with the upstream comparisons. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Any finite extension, semisimplicity, both projective surjections, the two trace conclusions, the torsion-free case and the comparison of the categories for any finite collection of pairs. |
| argument | [Argument](#argument) | Classification of supports, the line case, common kernel, quotient Hom calculation, the two bounded structures, final localization and assembly. |
| dependency | [C668](Yin_C_A0668_v1.md#the-two-possibilities-for-a-commensurator) | Both alternatives, including the direct product of finite index and the tilted subgroup (2) in the line case. |
| dependency | [C665](Yin_C_A0665_v1.md#a-category-over-a-single-commensurator) | Selected simple modules, finite-index changes, projective presentations, comparison between components, the ordinary heart for one tree and the element criterion. |
| dependency | [C666](Yin_C_A0666_v1.md#statement) | Unit injection for induction, simultaneous localization at arbitrary valence and the hypothesis on the combined set of classes. |
| dependency | [C667](Yin_C_A0667_v1.md#statement) | Semisimplicity (23), disjointness (34) and the length category for any one tree. |
| dependency | [C669](Yin_C_A0669_v1.md#statement) | Single-pair comparison (14)–(22), perfect common subobjects, roofs, splitting and the transfer at finite index with invariant common category. |
| dependency | [C435](Yin_C_A0435_v1.md#reduction-and-uniqueness) | Endomorphisms on the finite-dimensional intrinsic spaces. |
| dependency | [C398](Yin_C_A0398_v1.md#conclusions) | Conclusion 4 on free groups for invariance of rank under arbitrary character twists. |
| dependency | [C655](Yin_C_A0655_v1.md#the-free-group-inputs) | Free group category, finite free resolutions and their extension to the division ring. |
| dependency | [C656](Yin_C_A0656_v1.md#which-double-cosets-can-contribute) | Vanishing over the group algebra for distinct classes of supports. |
| dependency | [C424](Yin_C_A0424_v1.md#a-localization-observation) | Injection of the cokernel on projective classes into the first negative group. |
| dependency | [C664](Yin_C_A0664_v1.md#finite-extensions-and-the-remaining-projective-map) | Last hereditary surjection at finite index, with the hypotheses of C666. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#an-iteration-and-its-consequences) | Semisimplicity, equality of the regular and division closures, and finite-index passage. |
| dependency | [C640](Yin_C_A0640_v1.md#from-ordinary-projective-induction-to-the-sharp-denominator) | Two-tree assembly at finite index, induction from finite subgroups to the ordinary group ring, the trace groups and center-valued implication. |

### Decision reviewed-finite-extensions-of-two-tree-actions

| Field | Value |
| --- | --- |
| date | 2026-12-15T19:00 |
| status | proved |
| reason | The independent review verifies the invariant common category, the Laurent polynomial argument when a commensurator preserves a line, and the full finite-extension proof. I accept all the conclusions for the stated groups. The unit on the entire induced module uses the separate double cosets in the proof of C666, as made explicit in R621. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Any finite extension, semisimplicity, both projective surjections, the two trace conclusions, the torsion-free case and the comparison of the categories for any finite collection of pairs. |
| argument | [Argument](#argument) | Classification of supports, the line case, common kernel, quotient Hom calculation, the two bounded structures, final localization and assembly. |
| dependency | [C668](Yin_C_A0668_v1.md#the-two-possibilities-for-a-commensurator) | Both alternatives, including the direct product of finite index and the tilted subgroup (2) in the line case. |
| dependency | [C665](Yin_C_A0665_v1.md#a-category-over-a-single-commensurator) | Selected simple modules, finite-index changes, projective presentations, comparison between components, the ordinary heart for one tree and the element criterion. |
| dependency | [C666](Yin_C_A0666_v1.md#statement) | Unit injection for induction, simultaneous localization at arbitrary valence and the hypothesis on the combined set of classes. |
| dependency | [C667](Yin_C_A0667_v1.md#statement) | Semisimplicity (23), disjointness (34) and the length category for any one tree. |
| dependency | [C669](Yin_C_A0669_v1.md#statement) | Single-pair comparison (14)–(22), perfect common subobjects, roofs, splitting and the transfer at finite index with invariant common category. |
| dependency | [C435](Yin_C_A0435_v1.md#reduction-and-uniqueness) | Endomorphisms on the finite-dimensional intrinsic spaces. |
| dependency | [C398](Yin_C_A0398_v1.md#conclusions) | Conclusion 4 on free groups for invariance of rank under arbitrary character twists. |
| dependency | [C655](Yin_C_A0655_v1.md#the-free-group-inputs) | Free group category, finite free resolutions and their extension to the division ring. |
| dependency | [C656](Yin_C_A0656_v1.md#which-double-cosets-can-contribute) | Vanishing over the group algebra for distinct classes of supports. |
| dependency | [C424](Yin_C_A0424_v1.md#a-localization-observation) | Injection of the cokernel on projective classes into the first negative group. |
| dependency | [C664](Yin_C_A0664_v1.md#finite-extensions-and-the-remaining-projective-map) | Last hereditary surjection at finite index, with the hypotheses of C666. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#an-iteration-and-its-consequences) | Semisimplicity, equality of the regular and division closures, and finite-index passage. |
| dependency | [C640](Yin_C_A0640_v1.md#from-ordinary-projective-induction-to-the-sharp-denominator) | Two-tree assembly at finite index, induction from finite subgroups to the ordinary group ring, the trace groups and center-valued implication. |
| support | [Etingof, Gelaki, Nikshych and Ostrik, Section 1.5](../literature/pdf/EGNO15--author.pdf#page=22) | Lemma 1.5.2, Theorem 1.5.4 and (1.6) for maps between simples and the additivity of composition multiplicities. |
| support | [Cohn, Theorem 1.4.7](../literature/pdf/Coh06.pdf#page=104) | Diagonal presentation over the Laurent polynomial principal ideal domain. |
| review | [R621](../audits/reviews/Yin_R_A0621_v1.md#finding) | Full independent assessment of the statement and argument, including the underlying single-pair deductions and the passage to the two trace statements. |
