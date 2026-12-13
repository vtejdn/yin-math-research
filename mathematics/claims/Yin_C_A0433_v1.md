---
author: Yin
---

# Rank denominators for extensions of groups virtually acting on a tree with free vertex stabilizers

A research agent for Yin developed this argument on 2026-12-13 in the nonsplit case of [C428](Yin_C_A0428_v1.md#the-kernel-detected-by-unipotent-representations).
The proof uses the projective modules in [C407](Yin_C_A0407_v1.md#decision-reviewed-simultaneous-localization) and a formal action constructed from the tree.

## Statement

Let
\[
             1\longrightarrow A\longrightarrow G
                       \xrightarrow{\pi} Q\longrightarrow1
\]
be an extension of discrete groups with \(A\) torsion-free abelian.
Suppose the conjugation action of \(Q\) on \(A\) has finite image.
Assume some finite-index subgroup of \(Q\) acts without inversions on a tree with free vertex stabilizers.
Equivalently this subgroup is the fundamental group of a graph of free groups with injective edge maps, by the [tree presentation](Yin_C_A0399_v2.md#inputs-and-the-induction).
Neither freeness of the whole subgroup nor a finite quotient graph is required.

Use [the additive group of kernel dimensions and its denominator](Yin_C_A0399_v4.md#rings-rank-groups-and-filtrations) with the canonical group trace and unnormalized matrix trace.
Then
\[
                    \Lambda(G)\subseteq\Lambda(Q),\qquad
                    d(G)\mid d(Q)<\infty .                      \tag{1}
\]
The extension need not split.
There is no soficity hypothesis on any group or quotient.
For infinite cyclic \(A\) the finite image hypothesis is automatic.
If \(Q\) is torsion-free and satisfies [complex strong Atiyah](../tasks/Yin_T_A0001_v1.md#contract), then \(G\) is torsion-free by exactness and satisfies complex strong Atiyah by (1).
In this case the actual division ring gives the [domain conclusion](../tasks/Yin_T_A0002_v1.md#contract) and [deletion of the local test](Yin_C_A0131_v1.md#which-rationality-is-detected) on each finitely generated subgroup.

In particular the hypothesis on \(Q\) holds if a torsion-free finite-index subgroup acts componentwise on two trees with trivial vertex pair stabilizers, including the case of a finite extension exchanging the factors.
Subdivide the trees to remove inversions.
Each stabilizer of a new pair acts by permutations of the endpoint pairs with trivial kernel, hence is finite and thus trivial.
Each first-coordinate vertex stabilizer acts freely on the second tree and is free by the same tree presentation.
For [the arithmetic exchange groups of C410](Yin_C_A0410_v1.md#conclusions), (1) confines the denominator of every such extension to a divisor of the original denominator, which is one or two.
The proof does not decide which value holds for that quotient.

## Argument

### The finite-index rings and their dimensions

Replace the given subgroup by its normal core intersected with the kernel of the action on \(A\).
The resulting \(K\trianglelefteq Q\) still has finite index and acts on the same tree with free vertex stabilizers, since a subgroup of a free group acts freely on the Cayley tree of that free group.
Put
\[
               N=\pi^{-1}K,\qquad F=Q/K=G/N,\qquad m=|F|.
\]
Thus \(A\) is central in \(N\).
Write \(D_J\) for the actual division closure of \(\mathbb CJ\) in \(L^0(\mathcal N(J))\), and use the [actual subgroup inclusions](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients).
We first treat countable \(A\).

Let \(N\) act on the tree through \(K\).
Its vertex and edge groups are the full preimages of the respective groups for \(K\).
Every vertex or edge subgroup \(H\) of \(K\) is free.
Choosing lifts of a free basis gives a splitting over \(H\), so \(\widetilde H=\pi^{-1}H\cong A\times H\).
We also use such splittings over conjugates by elements of \(Q\).
These choices need not agree on the edge groups.
The groups \(H,\widetilde H\) are locally indicable, since a nontrivial finitely generated subgroup either projects nontrivially to a free group or is a nontrivial finitely generated torsion-free abelian group.

By [C399 v4, graph conclusions and applications](Yin_C_A0399_v4.md#an-iteration-and-its-consequences), \(K,N\) are torsion-free with denominator one, their graph rings of vertex division rings have the conclusions of [C398](Yin_C_A0398_v1.md#conclusions), and \(D_K,D_N\) are division rings by [the division criterion](../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface).
Torsion-freeness also follows directly from vertex stabilizers and the finite subgroup fixed point property on the tree.
For \(H\) and \(\widetilde H\) these same conclusions apply to their presentations as graphs with one vertex and one loop for each free generator, using respectively the trivial group and \(A\) at the vertex and all edges with identity maps.
For \(A\), the actual division ring is the ordinary field of fractions of \(\mathbb CA\), since the group is torsion-free abelian with denominator one.
It is the universal localization at the matrices invertible over this field, since these include all nonzero elements of \(\mathbb CA\) as one-by-one matrices and the ordinary fraction field inverts the entire set.
Thus [the last application of C398](Yin_C_A0398_v1.md#applications), first on these one-vertex graphs and then on the original tree, shows that each of
\[
                       D_H,\quad D_{\widetilde H},\quad D_K,\quad D_N
\]
is the universal localization of its complex group ring at all square matrices invertible over that division ring.
Here the edge support hypothesis at each use follows from [C399 v4, part 1](Yin_C_A0399_v4.md#the-two-operations) with the stated locally indicable vertices.
Over these division rings matrix invertibility is equivalent to invertibility over the affiliated ring, by elimination.

Choose representatives \(u_f\in G\) for \(f\in F\), with \(u_1=1\), and put \(v_f=\pi(u_f)\).
The [finite-index formulas](Yin_C_A0399_v4.md#coset-matrices-and-finite-index) give
\[
                 D_G=\bigoplus_f D_N u_f,\qquad
                 D_Q=\bigoplus_f D_K v_f .                         \tag{2}
\]
The multiplication uses actual conjugation and the factors \(c(f,g)=u_fu_g u_{fg}^{-1}\in N\) or \(\pi(c(f,g))\in K\), respectively.
Both rings equal their actual regular closures, with denominators dividing \(m\), and are semisimple Artinian by [C399 v4](Yin_C_A0399_v4.md#dimension-groups-for-regular-closures).
For \((J,L)=(G,N)\) or \((Q,K)\), the image of
\[
           K_0(D_J)\longrightarrow\mathbb Z,\qquad
                       [P]\longmapsto\dim_{D_L}P
\]
is exactly
\[
                              \frac{m}{d(J)}\mathbb Z .             \tag{3}
\]
Use finitely generated projective left modules.
For an idempotent on left rows, taking adjoints identifies its image with the right column image of the adjoint, reversing the coefficient action and preserving dimension.
The coset matrix multiplies the actual rank by \(m\), and over \(D_L\) this rank is the ordinary division ring rank.
Idempotents over the regular closure have the ranks of their range projections there.
The projection traces generate exactly \(\Lambda(J)\) by the dimension group calculation just cited.
This proves (3) and does not require simplicity of \(D_J\).

### The projective modules to be lifted

Let \(\mathcal H\) consist of all vertex stabilizers of \(K\) and their conjugates by \(Q\).
Define
\[
  S=\langle\mathbb CN,D_{\widetilde H}\ (H\in\mathcal H)\rangle_{\rm ring}
        \subseteq D_N,\qquad B=\bigoplus_{f\in F} S u_f\subseteq D_G .
\]
Let \(\Delta\) be the union of the square matrices over \(\mathbb C\widetilde H\) invertible in \(D_{\widetilde H}\), for \(H\in\mathcal H\).
We need the following two facts.
\[
       K_0(S)\xrightarrow{\sim}K_0(D_N)\cong\mathbb Z,\qquad
       K_0(B)\twoheadrightarrow K_0(D_G).                         \tag{4}
\]
Also, a homomorphism on \(\mathbb CN\) into a division ring inverting \(\Delta\) extends uniquely to \(S\).

We spell out the use of [C407](Yin_C_A0407_v1.md#the-graph-ring-before-adjoining-the-other-denominators) here, since \(N\) need not act freely on pairs of vertices.
The graph ring \(S_0\) generated by \(\mathbb CN\) and its original vertex division rings is embedded in \(D_N\), actual rank on it equals inner rank, and \(K_0(S_0)=\mathbb Z\) with generator its unit, by C398 as applied above.
The [graph resolution of C398](Yin_C_A0398_v1.md#a-flat-resolution-for-graph-rings) gives heredity on both sides, since the incident rings are division rings and the resolution splits on the tensoring side.
By [the vertex localization argument](Yin_C_A0398_v1.md#division-rings-and-the-applications), \(S_0\) is the universal localization of \(\mathbb CN\) at the original vertex denominators.
Conjugation transports the vertex localization description to all other members of \(\mathcal H\).

These are precisely the inputs to [the simultaneous localization proof of C407](Yin_C_A0407_v1.md#passing-to-the-actual-simultaneous-ring), with \(S_0,S,D_N\) in place of its \(A,S,D\).
In particular the map \(S_0\rightarrow S\) is the injective universal localization at the square matrices over \(S_0\) invertible in \(S\).
For a target division ring the same proof extends a map inverting \(\Delta\) to \(S\).
Indeed a zero fraction \(aP^{-1}b\) has the rank of the bordered matrix equal to the size of \(P\).
Factoring the border over \(S_0\) at that inner rank factors \(P\) into two square matrices which are invertible wherever \(P\) is invertible in a stably finite ring.
The lower right block of the factorization then forces the evaluated fraction to be zero.
The necessary \(P\) for the extension uses just triangular blocks with the given denominators and identity matrices on the diagonal.

Apply [the hereditary localization and averaging argument of C407](Yin_C_A0407_v1.md#hereditary-rings-and-the-two-maps-on-projective-classes) to \(S_0\rightarrow S\).
It gives heredity and the surjection onto \(K_0(S)\), whose composite to \(K_0(D_N)\) sends the generator to one.
The crossed product \(B\) is hereditary by averaging over \(F\), since it is free on both sides over \(S\) and the factors \(c(f,g)\) are units of \(S\).
Finally \(B\rightarrow D_G\) is an injective universal localization at the images of the square matrices over \(\mathbb CN\) invertible in \(D_N\).
For an inverting map, extend its restriction uniquely to \(D_N\).
This agrees on \(S\) by generation and respects conjugation by the \(u_f\) by uniqueness, so (2) gives the desired extension.
The same hereditary localization argument now gives the second map in (4).

### A ring with a central parameter

Take a complex vector space of linear forms with independent commuting variables \(x_f\) for \(f\in F\), permuted by left translation.
Write \(x=(x_f)_{f\in F}\), \(Y=\mathbb C(x)\), and let \(z\) be a further central formal variable fixed by \(F\).
Use an injective homomorphism \(\chi:A\rightarrow(\mathbb C,+)\).
It exists since the rational vector space spanned by the countable torsion-free abelian group has at most countable dimension and embeds in \(\mathbb C\) as a rational vector space.
Write the law in \(A\) multiplicatively and \(f\cdot a\) for its \(F\)-action.
Define
\[
           \ell(a)=\sum_{f\in F}\chi(f^{-1}\cdot a)x_f,\qquad
                  E_a=\exp(z\ell(a))\in Y[[z]]^\times .          \tag{5}
\]
Then \(\ell(ab)=\ell(a)+\ell(b)\) and \(E_{ab}=E_a E_b\).
The coefficient at the identity detects \(a\), and \(\ell(g\cdot a)=g\cdot\ell(a)\) by changing \(f\) to \(gf\).

For a division ring \(D\) with central complex scalars, write \(D(x)\) for the division ring of fractions of \(D[x]\) in commuting central indeterminates.
The polynomial ring is a domain by the largest monomial.
For two nonzero polynomials, the right multiples obtained with multipliers of degree at most \(h\) have a nonzero common member for large \(h\).
Each image has right dimension \(\binom{h+m}{m}\) inside dimension \(\binom{h+c+m}{m}\) for a fixed degree shift \(c\).
The left argument is identical.
This is the [Ore fraction calculation](../audits/literature/Lin06/Yin_U001.md#amenable-domain-localization) applied here to polynomial supports.
Set \(E=D_K(x)\).
For \(J=K\) or any free subgroup used above, \(D_J(x)\) is the universal localization of \(YJ\) at its square matrices invertible over \(D_J(x)\).
Indeed an inverting map extends on \(\mathbb CJ\) to \(D_J\).
The image of \(Y\) commutes with the extension by generation from matrix inverses, giving the map on \(D_J[x]\).
For a nonzero polynomial \(P\) there, write \(P=aM^{-1}b\) using a matrix \(M\) over \(\mathbb CJ\) invertible in \(D_J\) and a row and column over \(YJ\).
Such expressions result from entries of inverses by block direct sums and triangular products, as in [C407](Yin_C_A0407_v1.md#passing-to-the-actual-simultaneous-ring).
The border with first row \((M,b)\) and last row \((a,0)\) is invertible over \(D_J(x)\), so its image is invertible and elimination gives an inverse for the image of \(P\).
This gives the unique extension to fractions.

Form the algebra
\[
        T=Y[[z]][N]/(a-E_a:\ a\in A)
\]
and its [universal localization](../audits/literature/Lin06/Yin_U001.md#matrix-localization-and-fixed-ambient-closures) \(U\) at all square matrices whose reductions modulo \(z\) are invertible in \(E\).
Here \(T/zT=YK\) by setting \(a=1\) for \(a\in A\).
All square matrices over \(YK\) lift.
Consequently \(U/zU=E\) by the preceding universal property and reduction of the defining inverse relations.
The parameter \(z\) remains central, since it commutes also with inverse matrix entries.
The conjugation action of \(G\) on \(N\) together with its permutation action on \(Y\) preserves the relations of \(T\) by (5).
It extends to \(U\), since conjugation preserves the invertibility tests on \(E\) by [automorphism invariance](../audits/literature/LL18/Yin_U001.md#normal-crossed-product).
On \(N\) this action is inner.

### A representation detecting all powers of the parameter

We construct a homomorphism
\[
                  T\longrightarrow\operatorname{End}_Y(E)[[z]]
                                                                    \tag{6}
\]
whose constant term is the left regular action of \(YK\) on the division ring \(E\) by multiplication.
It will invert all the matrices defining \(U\).
The nonvanishing of every successive quotient \(z^jU/z^{j+1}U\) will follow.

Present \(K\) and \(N\) by the same quotient graph and a common spanning tree, using their given actions and the [tree presentation](Yin_C_A0399_v2.md#inputs-and-the-induction).
Choose splittings \(s_v:H_v\rightarrow N\) over the vertex groups \(H_v\le K\).
Use [the incidence convention of C398](Yin_C_A0398_v1.md#coefficients-and-edge-supports).
Write \(c_1\in H_v,c_2\in H_w\) for corresponding elements of an edge group \(C\).
For its letter \(b_e\in K\) choose a lift \(\widetilde b_e\in N\), taking both to be the identity for tree edges.
Then
\[
        b_e c_2 b_e^{-1}=c_1,\qquad
        \widetilde b_e s_w(c_2)\widetilde b_e^{-1}
                     =a_e(c)s_v(c_1).
\]
The discrepancy \(a_e:C\rightarrow A\) is a homomorphism since \(A\) is central in \(N\).
Together with the common central copies of \(A\) these are all edge relations, since every edge preimage is generated by its copy of \(A\) and a lift of the edge subgroup.

For \(d\in E\) write \(L_d\) for left multiplication.
On \(C_1\subseteq H_v\) the rule \(c_1\mapsto E_{a_e(c)} c_1\) extends to a \(Y\)-algebra map
\[
                     \theta_e:D_{C_1}(x)\rightarrow D_{C_1}(x)[[z]]
\]
congruent to the identity modulo \(z\).
Indeed the edge group is free, so its universal localization just proved applies, and the prescribed matrices are invertible by their constant terms.
Choose a left \(D_{C_1}(x)\)-basis of \(E\).
For an element expressed in that basis, apply \(\theta_e\) to the finitely many coefficients and read the resulting powers of \(z\) in \(E\).
This gives \(P_e\in\operatorname{End}_Y(E)[[z]]\) with constant term the identity, hence a unit.
It satisfies
\[
                 P_e L_{c_1}=E_{a_e(c)} L_{c_1} P_e .
\]
Thus \(W_e=P_e L_{b_e}\) conjugates \(L_{c_2}\) to \(E_{a_e(c)}L_{c_1}\).

Choose units \(Z_v\) with identity constant terms so that \(Z_v W_e Z_w^{-1}=1\) on every tree edge.
Start with the identity at a root and use \(Z_w=Z_v W_e\) or the reverse equation along the unique finite paths in the spanning tree.
This is possible since \(b_e=1\) there.
Now send
\[
 s_v(h)\longmapsto Z_v L_h Z_v^{-1},\qquad
 a\longmapsto E_a,\qquad
 \widetilde b_e\longmapsto Z_v W_e Z_w^{-1}.
\]
The preceding conjugation and the common central action verify every relation, giving (6).
Each defining matrix of the localization has invertible constant term acting by left multiplication on columns over \(E\).
The inverse series thus exists by recursion and (6) extends to \(U\).
Its reduction on \(U/zU=E\) is left multiplication by uniqueness of the extension from \(YK\).
In particular, if \(z^j u\in z^{j+1}U\), the coefficient of order \(j\) in the image of \(z^j u\) gives \(u\bmod z=0\).
Thus multiplication by \(z^j\) identifies each successive quotient with \(E\).

### The completion and the vertex denominators

Let
\[
                       O=\varprojlim_k U/z^k U,\qquad
                       L=O[z^{-1}].
\]
Choose set-theoretic lifts in \(U\) of elements of \(E\), with zero lifted to zero.
Every element of \(O\) has a unique series in \(z\) with these lifts as coefficients.
Indeed at each step one reads the difference from the previous truncation in the successive quotient just identified.
Hence \(O/zO=E\), multiplication by \(z\) is injective, and every nonzero element of \(O\) is a power of \(z\) times a unit.
An element with nonzero constant term is a unit by lifting its inverse on both sides and summing the geometric series in the complete ring.
Consequently \(L\) is a division ring.
The \(G\)-action extends on \(O,L\) and fixes \(z\).
We have not asserted injectivity of \(U\rightarrow O\).

For \(H\in\mathcal H\) choose a splitting \(s:H\rightarrow\widetilde H\).
The map on \(s(H)\) to \(O\) extends to \(D_H(x)\), since the matrices in its localization have invertible constant terms over \(E\).
Reduction gives the actual inclusion of \(D_H(x)\) in \(E\).
Use this embedding into \(O\) for the coefficients of \(D_H[A]\), and use \(a\mapsto E_a\) on \(A\).
This maps \(D_H[A]\) injectively into \(O\).
Indeed a finite relation on distinct \(a_1,\ldots,a_r\) with coefficients \(d_i\in D_H\) gives a power series with coefficients in the lifted \(D_H(x)\)
\[
                     \frac1{j!}\sum_{i=1}^r d_i\,\ell(a_i)^j
                             \qquad(j\ge0).
\]
Each nonzero such coefficient is a unit of \(O\), so the first nonzero coefficient would preclude vanishing.
The first \(r\) coefficients in the residue division ring force all \(d_i=0\) by the Vandermonde matrix on distinct elements of the central field \(Y\).

In the actual division ring \(D_{\widetilde H}\), the same \(D_H[A]\) embeds by [normal subgroup independence](../audits/literature/LL18/Yin_U001.md#normal-crossed-product) for the split subgroup \(s(H)\trianglelefteq\widetilde H\).
It has a division ring of fractions by [Lin06, Theorem 2.6](../audits/literature/Lin06/Yin_U001.md#amenable-domain-localization), since \(A\) is abelian and this ring is a domain.
Its fractions in \(D_{\widetilde H}\) exhaust that division ring, since they form a division subring containing the group algebra.
Our map therefore extends to \(D_{\widetilde H}\rightarrow L\).
This inverts all of \(\Delta\), so by (4) and the extension property we have a homomorphism \(S\rightarrow L\).
It respects conjugation by \(G\) by uniqueness, since \(\Delta\) is invariant under it.

### Reduction of projective modules

Form the crossed products
\[
           B_O=\bigoplus_{f\in F}O w_f,\qquad
           B_L=\bigoplus_{f\in F}L w_f .
\]
Use the conjugation action of \(u_f\) and the images in \(O^\times\) of the factors \(c(f,g)\) of (2).
They satisfy the crossed product identities because they do in \(N\) and elements of \(N\) act by the corresponding inner automorphisms.
There is a map \(B\rightarrow B_L\) taking \(u_f\) to \(w_f\), by the equivariance just proved.
Although the vertex inverses can use negative powers of \(z\), the reduction of \(B_O\) is
\[
             \overline B=B_O/z B_O=\bigoplus_{f\in F} E v_f .
                                                                    \tag{7}
\]
The right side uses the factors \(\pi(c(f,g))\), since \(N\) reduces to its projection to \(K\).
Conjugation by \(v_f\) acts on \(D_K\) as in (2) and on the variables by the permutation \(f\).
In particular \(\overline B\) contains the original \(D_Q\).
This does not treat the variables as central over \(D_Q\).

Let \(P\) be a finitely generated projective left \(B\)-module.
Its restriction to \(S\) is finitely generated projective, since \(B\) is finite free over \(S\).
Write
\[
       r=\dim_{D_N}(D_G\otimes_B P).
\]
Then \(\dim_L(B_L\otimes_B P)=r\).
Indeed the two extensions after restriction to \(S\) use the multiplication isomorphisms
\[
               D_N\otimes_S B\cong D_G,\qquad
               L\otimes_S B\cong B_L
\]
on the coset bases as bimodules with right action of \(B\).
Both dimension maps on \(K_0(S)\) send its generator to one by (4).

Take an \(L\)-basis of \(B_L\otimes_B P\), and let \(M\) be its span under \(B_O\).
This module is finitely generated over \(O\), spans the given \(L\)-space and is free over \(O\) of rank \(r\).
For the last assertion write a finite set of generators in coordinates and multiply by a common power of \(z\) to put the resulting rows in \(O^r\).
An entry of smallest order is a power of the central \(z\) times a unit and divides every other entry on either side.
Integral invertible row and column operations therefore split off this entry, and induction gives a diagonal form.
The number of nonzero entries is \(r\) by the span over \(L\), and their row span is free because \(O\) embeds in \(L\).
Thus \(M/zM\) is a left \(\overline B\)-module of dimension \(r\) over \(E\).

### The dimension over the rational function division ring

We show that every left \(\overline B\)-module \(W\) of finite dimension \(r\) over \(E\) satisfies
\[
                             \frac{m}{d(Q)}\ \big|\ r .             \tag{8}
\]
This adapts [the polynomial coefficient argument of C393](Yin_C_A0393_v1.md#polynomial-coefficients-with-a-finite-action) to arbitrary finite modules and the possibly nonsimple \(D_Q\).
Take an \(E\)-basis \(w_1',\ldots,w_r'\) and put \(R=D_K[x]\).
Use the left \(D_K\)-spaces
\[
                  W_n=\sum_{i,f} R_{\le n}\,v_f w_i',\qquad
                  b(n)=\dim_{D_K} W_n ,
\]
where the filtration is by total polynomial degree.
Each \(W_n\) is stable under the left action of \(D_Q\) since conjugation preserves degree and the factors in (7) are in \(D_K\).
It is a finitely generated projective \(D_Q\)-module by semisimplicity, so \(m/d(Q)\) divides \(b(n)\) by (3).

The function \(b(n)\) is eventually polynomial of degree at most \(m\).
Indeed use the map from the free left \(R\)-module to \(W\) on the \(mr\) indicated generators.
Its kernel is a submodule of \(R^{mr}\).
Order monomials by total degree, exponent vector in lexicographic order and then component.
In each component the exponent set of leading terms in the kernel is upward closed and hence a finite union of translates of \(\mathbb N_0^m\) by [the finite-minima argument in C393](Yin_C_A0393_v1.md#polynomial-coefficients-with-a-finite-action).
The number of these leading terms of degree at most \(n\) gives the kernel dimension at that order by successive elimination.
Each intersection of translates contributes a binomial polynomial for sufficiently large \(n\).
Inclusion-exclusion, followed by subtraction from \(mr\binom{n+m}{m}\), proves the assertion.

The terms with \(f=1\) give the lower bound in
\[
                r\binom{n+m}{m}\le b(n)\le r\binom{n+c+m}{m}
\]
for a fixed \(c\).
For the upper bound express all the generators in the chosen left basis and multiply their coordinate rows on the right by a common nonzero right denominator in \(R\).
This is an injective left \(D_K\)-linear map.
The resulting finitely many polynomial rows have some common degree bound \(c\), proving the estimate.
It follows that the \(m\)-th forward difference of \(b(n)\) is eventually \(r\).
Divisibility of all its values proves (8).

Applying (8) to \(M/zM\) gives \(m/d(Q)\mid r\).
By the second map in (4), these dimensions \(r\) generate the image in (3) for \(G,N\).
Hence \(m/d(Q)\mid m/d(G)\), proving (1).

For arbitrary \(A\), any finite matrix over \(\mathbb CG\) is supported on a finitely generated subgroup \(G'\).
Apply the result to \(A'=A\cap G'\), \(Q'=\pi(G')\) and \(K'=K\cap Q'\).
Then \(A'\) is countable and the action on it still has finite image.
The restricted tree action for \(K'\) has free stabilizers, and the index in \(Q'\) is finite.
Subgroup restriction gives \(\Lambda(G')\subseteq\Lambda(Q')\subseteq\Lambda(Q)\) by the preceding proof and actual subgroup ranks.
The denominator of \(Q\) is finite already by (2) and finite index, independently of \(A\).
This proves (1) at the stated scope.

### Comparison

For quotients in [the class \(\mathcal Q^+\) of C399 v3](Yin_C_A0399_v3.md#conclusions), its extension theorem already yields integrality without any restriction on the action here.
The new comparison concerns the finite extension of the group acting on the tree.
The [ordinary index bounds](Yin_C_A0399_v4.md#the-two-operations) show that \(d(G)\) and \(d(Q)\) both divide \(m\).
They do not give (1).
The formal representation (6) deals with possibly incompatible vertex splittings.
It is used only to evaluate the simultaneous vertex inverses and reduce projective modules.
No assertion that the full \(D_N\) embeds in \(L\) is needed.

On 2026-12-13 a bounded search for central extensions, strong Atiyah, universal localization and graphs of free groups led back to the existing graph literature and the local [C398](Yin_C_A0398_v1.md#applications) and [C407](Yin_C_A0407_v1.md#decision-reviewed-simultaneous-localization) arguments.
These suffice for the localization inputs.
The search did not settle the finite-extension comparison and supplies no priority claim.

## Assessment history

### Decision virtual-tree-quotients

| Field | Value |
| --- | --- |
| date | 2026-12-13T03:58 |
| status | open |
| reason | The denominator comparison, including the projective lifts and the deformation without a splitting, awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All groups and finite-image actions, the two denominator assertions, torsion, integrality, deletion and the two-tree case. |
| argument | [Proof](#argument) | Whole proof through (1)–(8), all module conventions, localization, deformation and lattice arguments and passage to arbitrary cardinalities. |
| dependency | [Simultaneous localization](Yin_C_A0407_v1.md#decision-reviewed-simultaneous-localization) | Proof of the hereditary and projective class comparisons with the specified replacements for the tree inputs. |
| dependency | [Tree presentation](Yin_C_A0399_v2.md#inputs-and-the-induction) | Bass–Serre descriptions, restriction and stabilizer conventions. |
| dependency | [Rank groups and graph formula](Yin_C_A0399_v4.md#the-two-operations) | Incidence conditions, integer ranks for the acting subgroups, finite-index crossed products, dimensions and denominators. |
| dependency | [Graph localization](Yin_C_A0398_v1.md#conclusions) | Embedding, inner ranks, projective classes, hereditary graph rings and universal localizations at group and vertex matrices. |
| dependency | [Actual subgroup inclusion](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Preservation of supported ranks and inclusions of division closures. |
| dependency | [Division criterion](../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) | LL18 Theorem 2.3(3) with complex coefficients. |
| dependency | [Normal subgroup coefficients](../audits/literature/LL18/Yin_U001.md#normal-crossed-product) | Automorphisms and independence over the normal free subgroup for a split vertex preimage. |
| dependency | [Fractions](../audits/literature/Lin06/Yin_U001.md#amenable-domain-localization) | Theorem 2.6 for the twisted group rings with abelian group and the central polynomials used here. |
| dependency | [Polynomial coefficients](Yin_C_A0393_v1.md#polynomial-coefficients-with-a-finite-action) | Filtered dimensions and leading exponent sets, adapted to arbitrary finite modules in (8). |
| dependency | [Unrestricted equation](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Complete deletion on finitely generated torsion-free groups under the division property. |
| dependency | [Arithmetic examples](Yin_C_A0410_v1.md#conclusions) | Tree exchange, index and scope of the comparison. |
| support | [Prior extensions](Yin_C_A0399_v3.md#conclusions) | Scope of the previously treated quotient class. |

### Decision reviewed-virtual-tree-quotients

| Field | Value |
| --- | --- |
| date | 2026-12-13T04:06 |
| status | proved |
| reason | The independent review verifies the simultaneous localization with these vertex groups, nondegeneration of the completion, the equivariant lattice and the exact direction of denominator divisibility. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All groups and finite-image actions, the two denominator assertions, torsion, integrality, deletion and the two-tree case. |
| argument | [Proof](#argument) | Whole proof through (1)–(8), all module conventions, localization, deformation and lattice arguments and passage to arbitrary cardinalities. |
| dependency | [Simultaneous localization](Yin_C_A0407_v1.md#decision-reviewed-simultaneous-localization) | Proof of the hereditary and projective class comparisons with the specified replacements for the tree inputs. |
| dependency | [Tree presentation](Yin_C_A0399_v2.md#inputs-and-the-induction) | Bass–Serre descriptions, restriction and stabilizer conventions. |
| dependency | [Rank groups and graph formula](Yin_C_A0399_v4.md#the-two-operations) | Incidence conditions, integer ranks for the acting subgroups, finite-index crossed products, dimensions and denominators. |
| dependency | [Graph localization](Yin_C_A0398_v1.md#conclusions) | Embedding, inner ranks, projective classes, hereditary graph rings and universal localizations at group and vertex matrices. |
| dependency | [Actual subgroup inclusion](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Preservation of supported ranks and inclusions of division closures. |
| dependency | [Division criterion](../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) | LL18 Theorem 2.3(3) with complex coefficients. |
| dependency | [Normal subgroup coefficients](../audits/literature/LL18/Yin_U001.md#normal-crossed-product) | Automorphisms and independence over the normal free subgroup for a split vertex preimage. |
| dependency | [Fractions](../audits/literature/Lin06/Yin_U001.md#amenable-domain-localization) | Theorem 2.6 for the group ring with abelian group, and the finite-dimensional common multiple argument adapted to central polynomials. |
| dependency | [Polynomial coefficients](Yin_C_A0393_v1.md#polynomial-coefficients-with-a-finite-action) | Filtered dimensions and leading exponent sets, adapted to arbitrary finite modules in (8). |
| dependency | [Unrestricted equation](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Complete deletion on finitely generated torsion-free groups under the division property. |
| dependency | [Arithmetic examples](Yin_C_A0410_v1.md#conclusions) | Tree exchange, index and scope of the comparison. |
| support | [Prior extensions](Yin_C_A0399_v3.md#conclusions) | Scope of the previously treated quotient class. |
| review | [Whole independent finding](../audits/reviews/Yin_R_A0375_v1.md#virtual-tree-quotients) | Whole statement, all arguments including (1)–(8), the finite-index application and the source scope. |

## Current assessment

[Selected decision](#decision-reviewed-virtual-tree-quotients)
