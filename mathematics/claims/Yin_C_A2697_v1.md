---
author: Yin
---

# Separating pairs of sites when stabilizers lie in a free factor

For A0006 v2 on S42, the quotient tests of [C2696](Yin_C_A2696_v1.md#the-finite-test) involve both double cosets and transports in the site groups.
A common quotient can accommodate these two requirements when the stabilizers lie in a free factor.
We give both finite graph constructions needed for this assertion.

## Statement

Use the graph and transport conventions of [C2696](Yin_C_A2696_v1.md#graph-and-transport-data) for \(G=K\rtimes P\).
Suppose \(\mathcal C\) has the product condition of [C2586 (1)](Yin_C_A2586_v1.md#statement) for all finite nonempty lists, allowing repetitions.
This means MDC for the product of the separate Bernoulli orbit relations on independent uniform labels.
One can first close the class under the operations of [C2694](Yin_C_A2694_v1.md#closure-under-graph-actions), in particular adding all countable sofic groups and taking graph products.
Use countable groups throughout.

Let \(P=U*F\) with \(U\) in this class and \(F\) a free group.
Suppose one can choose a representative \(v_i\) in each orbit so that its stabilizer \(H_i\) is a finitely generated subgroup of \(F\).
Put \(A_i=A_{v_i}\), and write \(\alpha_i\) for the action of \(H_i\) on this group.
For each \(i\) assume either of the following.

* \(A_i\) belongs to the class and the image of \(\alpha_i\) is amenable.
* \(A_i\) is finitely generated and residually finite, with arbitrary \(\alpha_i\).

More generally, for each finite subset of \(A_i\) suppose there is a homomorphism \(f_i:A_i\to D_i\) to a member of the class injective on that set, intertwining \(\alpha_i\) with an action \(\rho_i\) of \(H_i\) on \(D_i\) of amenable image.
The data can vary with the finite set.

Then one may adjoin all these \(G\) while retaining the same product condition on all finite lists.
In particular both lower bounds of A0006 hold with the common bound zero, with the regular trace summed on matrix diagonals and zero omitted.
No separability or amenability hypothesis is imposed on \(U\).
The graph on the sites can be arbitrary subject to invariance under \(P\).

## Argument

### Retaining the transports

Use a free basis of \(F\) and read paths of right multiplications from left to right, using inverse traversals for inverse letters.
Let \(H\le F\) be finitely generated and \(\rho:H\to M\) a map of groups with amenable image, replacing \(M\) by this image.
There exists a homomorphism of \(F\) to an amenable group whose kernel on \(H\) is contained in \(\ker\rho\).

Indeed in the graph on the right cosets \(H\backslash F\), keep the root \(H\) and the finite union of the paths spelling fixed generators of \(H\) from that root.
Each basis letter gives a partial injection on this finite vertex set.
Choose representatives \(r_x\) with the identity at the root.
For a retained edge \(x\to y\) with letter \(s\) use the label
\[
                            \rho(r_x s r_y^{-1}).
\]
The product inside is in \(H\) since \(H r_x s=H r_y\).
On a reverse step use the inverse label.
Complete each partial injection to a permutation by pairing the remaining domains and ranges, assigning the identity label to every new forward step.
The completed data give a homomorphism of \(F\) to the group of labelled permutations.
Here the product of two such permutations follows the first and then the second, multiplying the two labels in path order.
This group is an extension of a finite power of \(M\) by a finite group, hence amenable.

At the root, a retained generator loop has label its image by \(\rho\), by cancellation of the representatives.
The same is true of products of these loops and their reverses.
Consequently any element of \(H\) in the kernel of the completed representation has trivial \(\rho\) image.

### Separating products of two subgroups

Take finitely generated \(H,J\le F\) and \(g\notin H J\).
We construct a finite quotient separating \(g\) from \(H J\).
In the graph of \(H\backslash F\) keep the root \(x_0\), the paths of generators of \(H\) and also the path from the root spelling \(g\), ending at \(x_1\).
Call the finite graph \(X\).
In the graph of \(J\backslash F\) keep the root \(y_0\) and the paths of generators of \(J\), giving \(Y\).

In the graph of pairs \(X\times Y\), use an edge for a letter when it is present at both coordinates, moving both by that letter.
The component of \((x_0,y_0)\) misses \((x_1,y_0)\).
Otherwise a path word \(w\) would satisfy \(H w=H g\) and \(J w=J\), giving \(g\in H J\).
For \(x\in X\) use the bit vector
\[
             b_x(y)=\mathbf1_{\{(x,y)\text{ in that component}\}}
                                       \quad(y\in Y).
\]
On each simultaneous step \(s\) we have \(b_x(y)=b_{x s}(y s)\).

Enlarge the vertex set of \(X\) by adding vertices with assigned bit vectors until all \(2^{|Y|}\) vectors occur with the same multiplicity.
For a basis letter \(s\), let \(D\to R\) be its partial permutation on \(Y\).
For every bit pattern on \(D\) there are equally many vertices of the enlarged \(X\) with that restriction and vertices with the transported pattern on \(R\).
Indeed the sizes of \(D\) and \(R\) agree and the full vectors have equal multiplicities.
The old \(s\)-edges in \(X\) give partial matchings within precisely these pairs of sets.
Complete them to bijections there.
Over all patterns this gives one permutation of the enlarged \(X\) for \(s\).
Do this independently for every basis letter, using inverse permutations for reverse steps.
The bit equality is preserved on every simultaneous path with the original \(Y\).

In the resulting finite permutation image, \(H\) fixes \(x_0\).
Every element of \(J\) can be read using its retained generator loops and their reverses at \(y_0\).
It therefore carries \(x_0\) to a vertex whose bit at \(y_0\) is one.
The element \(g\) still carries \(x_0\) to \(x_1\), where that bit is zero.
This proves separation, using the right action convention.

For \(b\notin H a J\), use \(b a^{-1}\notin H(a J a^{-1})\).
This gives separation from any double coset, also for single cosets and for inequality of two elements by using trivial subgroups.
All finite sets of such requirements can use one finite quotient by taking the joint image.

### Keeping the other factor unchanged

Fix the finite data of C2696.
There are finitely many double coset exclusions \(b\notin H_i a H_j\) in \(P\) needed to separate edges from nonedges, by choosing one representative for each tested site.
Different sites in a single orbit also require finitely many exclusions from \(H_i\).

A finite quotient of \(F\) suffices for all these exclusions under the induced homomorphism on \(P\) keeping \(U\) as a free factor.
Indeed write a reduced expression containing \(U\)-syllables as
\[
                        r_0 u_1 r_1\cdots u_t r_t ,
\]
where \(t\ge1\), the \(u_l\) are nontrivial in \(U\), the \(r_l\) are in \(F\) and only the two end \(r_l\) may be trivial.
Keep all internal \(F\)-syllables nontrivial in the quotient.
By the free product normal form the double coset then retains the ordered list of \(U\)-syllables, all internal \(F\)-syllables in the quotient, and the end cosets of \(r_0,r_t\) under left \(H_i\) and right \(H_j\).
Conversely these data specify the double coset.
Inequalities of the required internal elements and end cosets can all be retained by the finite tests just proved.
Words in \(F\) alone use the double coset test in \(F\), and remain distinct from words containing \(U\)-syllables.

Choose the \(f_i,D_i,\rho_i\) in the general hypothesis for the prescribed finite sets of elements at the representatives.
Take the joint image \(M_*\) of \(F\) under the finite quotient just constructed and the finitely many amenable representations retaining the \(\rho_i\).
This is amenable as a subgroup of a finite product of amenable groups.
The common quotient
\[
                         P\longrightarrow U*M_*
\]
retains all the exclusions, since it maps further to the separating free product quotient.
The image of each \(H_i\) is amenable, and its action on \(D_i\) via \(\rho_i\) factors through this image by the kernel condition.
Thus the same kernel in \(P\) can be used as every \(N_i\) of C2696.

Countable amenable groups are sofic, as seen by extending left partial translations on a finite Følner set to permutations.
For each fixed word the proportion starting where all its successive steps stay inside tends to one by the boundary estimates, and the translations there give its actual fixed point test.
Free groups are sofic by the finite separations above, using the regular permutations of the separating quotient.
Thus \(P\) and \(U*M_*\) belong to the initial enlargement by sofic groups and graph products.
All hypotheses of C2696 now hold.

### The two choices of site groups

In the amenable image case use the identity homomorphism on \(A_i\).
For a finitely generated residually finite \(A_i\), choose a finite index subgroup separating the finite set by taking the intersection of kernels separating its unequal pairs.
Intersect all subgroups of at most this index.
There are finitely many, since the finite permutation actions of each such degree are specified by finitely many generator images and each subgroup occurs as a point stabilizer.
The resulting characteristic finite index subgroup is contained in the chosen subgroup.
The finite quotient therefore separates the set and admits the induced action of \(H_i\) with finite image.
This proves the remaining assertion.

## Current assessment

[Selected decision](#decision-reviewed-free-factor)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T07:36 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Twisted graph products with finitely generated stabilizers in a free factor and the indicated site group tests. |
| argument | [Argument](#argument) | Labelled permutations for the stabilizer maps, finite completion preserving bits for pairs of paths, free product normal forms and the common quotient. |
| dependency | [C2586](Yin_C_A2586_v1.md#decision-reviewed-product-actions) | Definition of the product condition. |
| dependency | [C2694](Yin_C_A2694_v1.md#decision-reviewed-graph-wreath) | Enlargement by sofic groups and graph products. |
| dependency | [C2696](Yin_C_A2696_v1.md#decision-reviewed-orbit-transports) | Sufficient quotient conditions for the graph product action and the resulting determinant sign. |

### Decision reviewed-free-factor

| Field | Value |
| --- | --- |
| date | 2026-12-31T07:43 |
| status | proved |
| reason | The two finite graph completions retain the stabilizer actions and the required exclusions on the free factor. The free product normal form then preserves all tested separations while leaving the other factor unchanged. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Twisted graph products with finitely generated stabilizers in a free factor and the indicated site group tests. |
| argument | [Argument](#argument) | Labelled permutations for the stabilizer maps, finite completion preserving bits for pairs of paths, free product normal forms and the common quotient. |
| dependency | [C2586](Yin_C_A2586_v1.md#decision-reviewed-product-actions) | Definition of the product condition. |
| dependency | [C2694](Yin_C_A2694_v1.md#decision-reviewed-graph-wreath) | Enlargement by sofic groups and graph products. |
| dependency | [C2696](Yin_C_A2696_v1.md#decision-reviewed-orbit-transports) | Sufficient quotient conditions for the graph product action and the resulting determinant sign. |
| support | [GR16, Theorem, arXiv v1 p. 1](../literature/pdf/GR16--arxiv-v1.pdf#page=1) | Attribution for the free group double coset separation proved here with a finite bit vector at each vertex. |
| review | [R2681](../audits/reviews/Yin_R_A2681_v1.md#finding) | Independent review of the statement and argument, including both constructions and the special cases. The source attribution has been checked separately below. |

The unnumbered theorem of [Gitik and Rips](../literature/pdf/GR16--arxiv-v1.pdf#page=1) gives profinite closedness of \(H a J\) for any two finitely generated subgroups of a free group and any \(a\).
An element of its complement thus has a coset of a normal subgroup of finite index through it disjoint from \(H a J\), exactly the finite quotient separation above.
Their [Remark 2](../literature/pdf/GR16--arxiv-v1.pdf#page=2) also identifies the broader finite product theorem mentioned in R2681.
This verifies the attribution for the two-subgroup result.
The proof here supplies its own separation by completing permutations while preserving the bits on pairs of vertices.
The extension to a common quotient retaining the stabilizer actions uses the separate labelled permutations as well.
