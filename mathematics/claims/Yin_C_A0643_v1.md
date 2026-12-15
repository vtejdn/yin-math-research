---
author: Yin
---

# Factoring homomorphisms through groups with the integral determinant bound

A delegated researcher and the main researcher for Yin developed this argument on 15 December 2026 UTC for [A0007](../tasks/Yin_T_A0007_v4.md#contract), [A0008](../tasks/Yin_T_A0008_v2.md#contract) and [S33](../strategies/Yin_S_A0033.md#route).
The main researcher supplied the power argument for finite kernels.
The delegate developed the rational lifting criterion, the use of the successive commutator maps and the passage to the hypercenter.
The question arose from attempts to map the [incidence group of Jaikin-Zapirain](../audits/literature/JZ26/Yin_U001.md#the-group-before-the-stable-letters) into central quotients of sofic groups.
We give sufficient conditions for such a map to factor through a group satisfying the bound, allowing noninjective maps throughout.

## Statement

For a discrete group \(E\), let \(D(E)\) mean nonnegativity of the [omitted-zero logarithmic determinant](../tasks/Yin_T_A0008_v2.md#contract) for all square matrices over \(\mathbb ZE\).
Use left convolution, regular trace summed on matrix diagonals and rank equal to the trace of the range projection.
For a group \(\Lambda\) the condition \(H^2(\Lambda,\mathbb Q)=0\) used here means that every normalized rational cocycle for the trivial action is a coboundary.
Thus \(c(g,1)=c(1,g)=0\) and
\[
 c(g,h)+c(gh,k)=c(h,k)+c(g,hk)
\]
must imply \(c(g,h)=b(g)+b(h)-b(gh)\) for some \(b:\Lambda\to\mathbb Q\).
This holds for the colimit in groups of any diagram of finite groups, in particular the incidence presentations in [JZ26](../audits/literature/JZ26/Yin_U001.md#the-group-before-the-stable-letters).

### An abelian kernel

Let \(D(E)\) hold and let \(M\triangleleft E\) be abelian.
Suppose its torsion subgroup \(T\) is a directed union of finite normal subgroups of \(E\).
Write \(A=M/T\), \(E_0=E/T\), \(H=E/M\) and \(V_{\mathbb Q}=\mathbb Q\otimes_{\mathbb Z}A\), identifying \(A\) with its image in this vector space.
Conjugation on \(A\) factors through \(H\) since \(M\) is abelian.
Let \(\psi:\Lambda\rightarrow H\) be a homomorphism and choose \(s(g)\in E_0\) lifting \(\psi(g)\), with \(s(1)=1\).
Set \(c(g,h)=s(g)s(h)s(gh)^{-1}\in A\), using additive notation for this subgroup.
Suppose the rational extension class pulled back to \(\Lambda\) vanishes, meaning that for some \(b:\Lambda\rightarrow V_{\mathbb Q}\)
\[
 c(g,h)=b(g)+\psi(g)b(h)-b(gh).
 \tag{6}
\]
Assume either \(M\) is central, or \(\dim_{\mathbb Q} V_{\mathbb Q}<\infty\).
Then \(\psi\) factors as \(\Lambda\rightarrow E'\rightarrow H\) with \(D(E')\).
In particular, an injective \(\psi\) forces \(D(\Lambda)\).
The same conclusion holds when every finite subset of \(V_{\mathbb Q}/A\) generates, together with all its translates by \(E_0\), a finite subgroup.
For central \(M\), the hypothesis on its torsion always holds, and \(H^2(\Lambda,\mathbb Q)=0\) suffices for (6).

### A kernel in the upper central series

Let \(\Lambda\) be any group with \(H^2(\Lambda,\mathbb Q)=0\) for the trivial action.
Let \(D(E)\) hold and let \(M\triangleleft E\) satisfy \(M\le Z_c(E)\) for some finite \(c\ge1\), where \(Z_0(E)=1\) and \(Z_{j+1}(E)/Z_j(E)=Z(E/Z_j(E))\).
Every homomorphism \(\psi:\Lambda\rightarrow E/M\) factors as
\[
 \Lambda\twoheadrightarrow B\longrightarrow E/M,\qquad D(B).
 \tag{7}
\]
If \(\Lambda\) is finitely presented, one can take \(M\) inside the entire hypercenter, allowing transfinite upper central terms with unions at limit ordinals.
In particular the latter variant applies to a finite incidence presentation.
An injective \(\psi\) gives \(D(\Lambda)\), and the factorization itself does not require injectivity.
Only the single-group bound on \(E\) is used.
Furthermore if \(\Lambda=F/R\) is any free presentation with \(H^2(\Lambda,\mathbb Q)=0\), the \(c\)-nilpotent multiplier
\[
       (R\cap\gamma_{c+1}F)/R_{c+1},
        \qquad R_1=R,\qquad R_{i+1}=[F,R_i]
\]
is torsion for every finite \(c\ge1\), and is finite for a finite presentation.
Here \(\gamma_1F=F\) and \(\gamma_{i+1}F=[F,\gamma_i F]\).
We use the numbering (6)–(11) common to this argument and the incidence comparison.

## Argument

### The permanence facts needed here

The bound \(D\) passes to subgroups by decomposing the regular representation into copies on right cosets.
It passes to a group \(E'\) containing a subgroup \(E\) of index \(a<\infty\) with \(D(E)\).
Indeed, in left cosets \(x_iE\), left convolution by \(g\in E'\) becomes a block permutation with entries \(x_j^{-1}g x_i\in E\) when \(g x_i E=x_j E\).
The trace of its matrix over \(E\) is \(a\) at the identity and zero elsewhere.
The same representation on an integral matrix multiplies the spectral measure of its absolute value by \(a\), first on all moments of the positive square and hence on all bounded Borel functions by compact support.
This preserves the sign of the kernel-removed logarithm, including the case of an infinite negative value.

Suppose \(T\triangleleft E\) is finite.
The average \(e_T=|T|^{-1}\sum_{t\in T}t\) is a central projection and the rule \(gT\mapsto e_T g\) is a unital star homomorphism to the corner with identity \(e_T\).
Its trace is \(1/|T|\) times the trace on \(E/T\), by the identity coefficient.
For \(A\in M_n(\mathbb Z[E/T])\) lift \(A^*A\) to any integral matrix \(L\) over \(E\).
For \(j\ge1\) the matrix \(|T|e_T L^j\) is integral and vanishes on the complementary summand.
In the corner it represents \(|T|(A^*A)^j\), so
\[
 \mathcal P_E(|T|e_T L^j)
 =|T|^{-1}\left(\operatorname{rk}_{E/T} A\log |T|+2j\,\mathcal P_{E/T}(A)\right).
\]
Thus \(D(E)\) implies \(D(E/T)\), since a negative right-hand logarithm would make the expression negative for some \(j\).
The same implication holds when \(T\) is a directed union of finite normal subgroups of \(E\).
For a matrix with fixed integral lifts, every finite collection of moments of its positive square over the quotient is eventually the same over the finite-kernel quotients.
This follows by testing the finitely many words in the traces for membership in \(T\).
The common norm bound is the sum of absolute coefficients of the lifts.
Apply [the upper semicontinuity argument of C451](Yin_C_A0451_v1.md#sofic-groups-and-arbitrary-conjugacy-classes) on that compact interval.
Equivalently apply each polynomial test of [C466](Yin_C_A0466_v1.md#a-rational-logarithm-approximation) separately.
In detail the function equal to zero at zero and to \(\log t\) for \(t>0\) is bounded above and upper semicontinuous on the common compact interval.
Approximating it from above by decreasing continuous functions, or using the polynomial bounds just cited, gives an integral at the limit at least the limsup of the integrals.
This requires no separate convergence of the zero atoms.

### Lifting through an abelian kernel

In the notation of [the abelian case](#an-abelian-kernel) use
\[
 E'=(V_{\mathbb Q}\rtimes E_0)/\{(-a,a):a\in A\},
\]
where the action factors through \(H\).
The indicated subgroup is normal because \(A\) acts trivially on \(V_{\mathbb Q}\) and the two copies transform by the same conjugation action.
Both \(V_{\mathbb Q}\) and \(E_0\) inject and their intersection is \(A\).
Projection to \(H\) factors through \(E'\).
Equation (6) makes \(g\mapsto[-b(g),s(g)]\) a homomorphism lifting \(\psi\), by the semidirect product multiplication rule.

We have \(D(E_0)\) by the torsion quotient argument.
If \(M\) is central, any finitely many vectors in \(V_{\mathbb Q}\) generate a finite subgroup modulo \(A\), since each has a multiple in \(A\).
Adjoining those vectors to \(E_0\) therefore gives a finite-index overgroup of \(E_0\).
For finite rational rank \(r\), any finite list of vectors lies in \(d^{-1}A\) for some integer \(d\ge1\).
The latter subgroup is invariant under \(E_0\) and \(d^{-1}A/A\cong A/dA\) is finite.
Indeed for a prime \(u\), any \(r+1\) elements of \(A\) have a rational dependence which can be made integral with relatively prime coefficients, so they are dependent modulo \(uA\).
Hence \(|A/uA|\le u^r\), and factoring \(d\) into primes gives \(|A/dA|\le d^r\) by successive multiplication, using torsion-freeness.
The subgroup generated by \(d^{-1}A\) and \(E_0\) again contains \(E_0\) with finite index.
In both cases every finite subset of \(E'\) lies in a subgroup satisfying \(D\), proving \(D(E')\).
For noncentral kernels the same proof works whenever the \(E_0\)-orbits of all finite lists in \(V_{\mathbb Q}/A\) generate finite subgroups.
Vanishing of the class in (6) and this finiteness of the denominators under the action are distinct conditions.

For central \(M\) the torsion hypothesis is automatic.
If \(H^2(\Lambda,\mathbb Q)=0\) with trivial coefficients then (6) holds for every \(\psi\) and every central \(M\), without a generation or presentation hypothesis on \(\Lambda\).
Indeed the required linear equations prescribe \([g]+[h]-[gh]\mapsto c(g,h)\) in the rational vector space freely generated by the symbols \([g]\).
Each scalar linear functional applied to \(c\) is a rational cocycle by associativity, hence a coboundary by hypothesis.
Thus every linear relation among the displayed vectors is respected by the prescribed values, because scalar linear functionals separate points of \(V_{\mathbb Q}\).
Extend the resulting linear map to the whole free vector space and take its values on \([g]\) as \(b(g)\).
This is the rational extension test used here, related to the nonvanishing obstruction in [C261](Yin_C_A0261_v1.md#the-rational-class-on-finite-index-subgroups).

For the incidence group \(N\) in the statement one has \(H^2(N,\mathbb Q)=0\).
In fact take any normalized rational cocycle \(c\) with trivial action and construct its extension with multiplication \((u,g)(v,h)=(u+v+c(g,h),gh)\).
On a finite group \(K\) mapped into \(N\) pull back \(c\) and set \(b_K(g)=|K|^{-1}\sum_{h\in K}c(g,h)\), with the pullback understood.
Averaging \(c(g,g')+c(gg',h)=c(g',h)+c(g,g'h)\) over \(h\) gives (6) on \(K\).
The correction is unique since the difference of two corrections would be a homomorphism \(K\rightarrow(\mathbb Q,+)\).
Hence the lifts on the \(K_v\) agree on the \(L_f\), by uniqueness applied to each \(L_f\).
The colimit presentation now gives a splitting over \(N\), so the cocycle is a coboundary.
For a colimit of any diagram of finite groups, uniqueness likewise gives a compatible family of homomorphisms from the objects into the extension.
The induced homomorphism on the colimit is a section by agreement on all the object maps.
Additional independent relators in a further quotient would require their own checks.
In all these factorizations one can restrict the intermediate group to the image of \(\Lambda\) by subgroup permanence.

### The group of relations

Present \(\Lambda=F/R\) with \(F\) free on a possibly infinite set.
Use the descending sequences
\[
 G_1=F,\qquad G_{i+1}=[F,G_i],\qquad R_1=R,\qquad R_{i+1}=[F,R_i]
\]
and the inclusion-induced maps of rational vector spaces
\[
 \partial_i:(R_i/R_{i+1})\otimes\mathbb Q
       \longrightarrow (G_i/G_{i+1})\otimes\mathbb Q .
\]
We prove that every \(\partial_i\) is injective.

For \(i=1\), \(F/[F,R]\) is a central extension of \(\Lambda\) by \(C=R/[F,R]\).
Take a normalized section \(s\) and map its cocycle into \(C\otimes\mathbb Q\).
Equation (6) holds by the linear functional argument above.
Consequently \(z s(g)\mapsto z\otimes1+b(g)\) is a homomorphism \(F/[F,R]\rightarrow C\otimes\mathbb Q\).
The sign is fixed by \(c(g,h)+b(gh)=b(g)+b(h)\).
Since this homomorphism factors through \(F/[F,F]\) and agrees with rationalization on \(C\), it gives a left inverse to \(\partial_1\) after rationalization.

Here are the commutator details for the higher steps.
All \(R_i,G_i\) are normal in \(F\), and \(R_i\le G_i\).
We use \([x,y]=xyx^{-1}y^{-1}\) and
\[
 [G_j,R_i]\le R_{i+j}.
 \tag{8}
\]
For \(j=1\) this is the definition.
Suppose it holds at \(j\) for every \(i\).
For \(x\in F,\ y\in G_j,\ r\in R_i\), write \(xrx^{-1}=u r,\ yry^{-1}=v r\), where \(u\in R_{i+1}, v\in R_{i+j}\).
Modulo \(R_{i+j+1}\) conjugation by \(xy\) sends \(r\) to \(v u r\), and conjugation by \(yx\) sends it to \(u v r\) by the induction hypothesis on \(R_{i+1}\).
These are equal since \(v\) is central in the quotient.
The two automorphisms therefore agree on \(R_i/R_{i+j+1}\), proving (8) at \(j+1\).
The same calculation with \(R=F\) gives \([G_j,G_i]\le G_{i+j}\).
In particular \([x,r]\) induces a bilinear map from the abelianization of \(F\) and \(R_i/R_{i+1}\) onto a generating set for \(R_{i+1}/R_{i+2}\).
Indeed splitting either argument of a commutator of a product introduces conjugations which disappear modulo \(R_{i+2}\), and (8) kills commutators in the first argument.
The same assertions hold with \(G_i\) in place of \(R_i\).

Fix \(i\) and a vector \(z\) in the domain of \(\partial_i\).
It is a finite rational sum of iterated commutators
\[
 [u_1,[u_2,\ldots,[u_{i-1},r]\ldots]],\qquad u_j\in F,\quad r\in R ,
 \tag{9}
\]
with the expression interpreted as \(r\) for \(i=1\).
Choose a free factor \(F_0\) on finitely many original basis elements containing all the words \(u_j,r\) in the chosen expression (9).
Write \(G_j^0\) for its lower central series.
The inclusion of \(F_0\) into \(F\) induces injections on the lower central factors, by the retraction killing the other basis elements.
Let
\[
 U=\operatorname{im}\partial_1\ \cap\ ((F_0/[F_0,F_0])\otimes\mathbb Q).
\]
Choose a free basis \(x_1,\ldots,x_s\) of \(F_0\) with the classes of the first \(b\) elements spanning \(U\).
Indeed the integral points of this rational subspace are a saturated subgroup of the free abelianization, hence a direct summand by integral row and column reduction.
The corresponding integral basis change lifts to free generators, since permutations, sign changes and additions of one basis vector to another lift by permuting, inverting and multiplying the generators.
Choose a common positive integer \(a\) and \(r_j\in R\) with abelianization \(a[x_j]\) in \(F/[F,F]\) for \(1\le j\le b\).
These lifts may use generators outside \(F_0\).
Let \(P:F_0\rightarrow F_0\) kill the first \(b\) generators and fix the others.
Define \(\theta:F_0\rightarrow F\) by \(\theta(x_j)=r_j\) for \(j\le b\) and \(\theta(x_j)=x_j^a\) for \(j>b\).

For \(w\in G_i^0\) the difference \(\delta(w)=\theta(w)\theta(Pw)^{-1}\) belongs to \(R_i\).
At level one the two homomorphisms agree modulo \(R\).
Assuming the assertion for \(G_j^0\), compare the commutators of \(\theta(x),\theta(y)\) and of \(\theta(Px),\theta(Py)\) for \(x\in F_0,\ y\in G_j^0\).
Modulo \(R_{j+1}\) a change in the second argument by \(R_j\) is central.
A change in the first argument by \(R\) commutes with the second argument and with the resulting commutator by (8), as both belong to \(G_j\).
Hence these commutators coincide modulo \(R_{j+1}\).
They generate the next level, proving the assertion.
On \(G_i^0\) the product rule for \(\delta\) is additive modulo \(R_{i+1}\), since \(R_i/R_{i+1}\) is central.
Thus \(\delta\) induces a rational linear map
\[
 \Delta_i:(G_i^0/G_{i+1}^0)\otimes\mathbb Q
      \longrightarrow (R_i/R_{i+1})\otimes\mathbb Q .
\]
With \(P_i\) induced by \(P\) and \(\iota_i\) by inclusion, we have
\[
 \partial_i\Delta_i=a^i\iota_i(1-P_i),\qquad \Delta_iP_i=0.
 \tag{10}
\]
The first formula follows from multilinearity of the iterated brackets in the ordinary lower central factors, since \(\theta\) acts by \(a\) times inclusion on the abelianization.
The second follows from \(P^2=P\).

The chosen vector \(z\) belongs to the image of \(\Delta_i\).
Indeed each innermost \(r\) in (9) is, modulo \(R_2\) and after rationalization, a linear combination of the \(r_j\) with \(j\le b\).
Its abelianization lies in \(U\) and \(\partial_1\) is injective.
Each outer argument in (9) can be replaced linearly in the abelianization by the \(\theta(x_j)\), since these span the rational abelianization of \(F_0\) inside that of \(F\).
By the bilinearity proved after (8), \(z\) is therefore a sum of images under \(\theta\) of iterated commutators ending in one of the first \(b\) generators.
Those commutators have trivial image under \(P\), so their images are also images under \(\Delta_i\).
Now if \(z=\Delta_i v\) and \(\partial_i z=0\), (10) and the injectivity of \(\iota_i\) give \(v=P_i v\), hence \(z=0\).
This proves the claim without requiring finite abelianization.

It follows that
\[
 J_c=(R\cap G_{c+1})/R_{c+1}
 \quad\text{is torsion and central in }G_{c+1}/R_{c+1}.
 \tag{11}
\]
For \(w\in R\cap G_{c+1}\), some positive power lies in \(R_2\) by injectivity at level one.
Once a positive power lies in \(R_i\), for \(i\le c\), its class maps to zero in \(G_i/G_{i+1}\), so a further positive power lies in \(R_{i+1}\).
This uses that an element of an abelian group vanishes under rationalization precisely when it is torsion.
Centrality in (11) follows from \([G_{c+1},R]\le R_{c+2}\).
For a finite presentation \(R_1/R_2\) is finitely generated by the defining relators and all \(R_i/R_{i+1}\) are finitely generated by the bilinear commutator description.
Then \(J_c\) is finite by intersecting with this finite filtration of \(R/R_{c+1}\), whose factors are finitely generated abelian.

### Descent from the lower central subgroup

Choose an arbitrary lift to a homomorphism \(\phi:F\rightarrow E\) of the composite \(F\rightarrow\Lambda\xrightarrow{\psi}E/M\), using freeness.
The images of \(R\) lie in \(M\), so \(\phi(R_{c+1})=1\).
Put
\[
 H_0=\phi(G_{c+1}),\qquad T_0=\phi(R\cap G_{c+1}).
\]
By (11), \(T_0\) is a central torsion subgroup of \(H_0\), so \(D(H_0/T_0)\) holds by the permanence facts above.
There is a surjection
\[
 \gamma_{c+1}\Lambda=G_{c+1}R/R\longrightarrow H_0/T_0,\qquad
 wR\longmapsto\phi(w)T_0\quad(w\in G_{c+1}).
\]
The quotient by \(T_0\) gives exactly the needed independence of the representative.
Its kernel \(K\) is normal in all of \(\Lambda\) because \(T_0\) is normal in \(\phi(F)\).
Indeed \(R\cap G_{c+1}\) is normal in \(F\).
Also \(K\subseteq\ker\psi\) since \(T_0\le M\).
Thus \(B=\Lambda/K\) maps to \(E/M\) as in (7).
It has normal subgroup \((\gamma_{c+1}\Lambda)/K\cong H_0/T_0\) with nilpotent quotient \(\Lambda/\gamma_{c+1}\Lambda\).

For completeness the determinant bound passes across such an extension by taking preimages of successive terms of the lower central series of the quotient.
Each step has an abelian quotient.
Any finite support projects to a finitely generated abelian subgroup, and adjoining its generators one by one reduces to cyclic quotients.
Finite cyclic quotients have already been treated by finite index.
For an infinite cyclic quotient of \(B_1\) by a normal subgroup \(B_0\) with \(D(B_0)\), take a generator lift \(t\) and the left cosets \(t^j B_0\), \(j\in\mathbb Z\).
Compress a fixed integral matrix over \(B_1\) to the cosets with \(|j|\le n\).
The result is an integral matrix over \(B_0\) by the coset calculation and has norm bounded by the same coefficient sum.
Each fixed product of the matrix and its adjoint has finite displacement in the integer index at every intermediate step.
Away from a boundary of bounded width its compressed diagonal therefore has the same \(B_0\)-trace as the uncompressed one, equal to the original \(B_1\)-trace by taking identity coefficients after conjugation by \(t^j\).
The boundary contributes \(o(1)\) after division by \(2n+1\), by the common norm bound.
Applying the moment and upper semicontinuity argument above proves \(D(B_1)\).
This is the normal cyclic case of the extension method in [Sch01 with its erratum](../audits/literature/Sch01/Yin_U001.md#sch01-u001).
It completes the proof of (7).

For the hypercenter variant take a finite presentation, so that \(\phi(F)\) is finitely generated and \(\phi(R)\) is normally generated in it by finitely many relator values.
An element of a finitely generated group in any upper central term belongs to some finite upper central term.
Indeed use transfinite induction, taking unions at limit ordinals.
At a successor stage the commutators of the element with each of finitely many generators belong to the preceding term, so by induction all belong to a common finite term.
Modulo that finite term the element commutes with the generating set and is central.
Intersecting upper central terms of \(E\) with \(\phi(F)\) gives subgroups of the corresponding terms of \(\phi(F)\), by the same transfinite recursion.
Thus the finitely many relator values belong to a common \(Z_c(\phi(F))\) for finite \(c\), and normality gives \(\phi(R_{c+1})=1\) as needed.
This proves (7) for this case too.

### Sources and limits

On 15 December 2026 UTC we compared the relation quotient in (11) with published formulations of the higher multipliers.
The search for nilpotent multipliers and the Schur–Baer theorem led to [Donadze and García-Martínez, arXiv:2008.09423v2, Theorem 4.1(i), pp. 8–9](../literature/pdf/DG21--arxiv-v2.pdf#page=8).
Their \(c\)-nilpotent multiplier has the quotient formula in (11).
Their Corollary 4.3 for finite groups and Theorem 4.4 for perfect groups with trivial Schur multiplier do not give the rational statement for general \(\Lambda\) used here.
The proof of (11) above is independent of that source.
The result does not imply the integral bound on an arbitrary central quotient of a group satisfying \(D\).
In particular, (7) by itself gives no implication from hyperlinearity to \(D\).

## Current assessment

[Selected decision](#decision-reviewed-central-lift)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-15T14:39 |
| status | open |
| reason | The finite-kernel power calculation and the rational injectivity of the relative commutator maps give the proposed factorizations. The argument awaits review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Vanishing for colimits, abelian lift, factorization through finite upper central levels and the hypercenter, and the nilpotent multiplier. |
| argument | [Argument](#argument) | Permanence, rational extension, relative commutator calculation, powers of relations and descent. |
| dependency | [C451](Yin_C_A0451_v1.md#sofic-groups-and-arbitrary-conjugacy-classes) | Upper semicontinuity on a common compact interval. |
| support | [C466](Yin_C_A0466_v1.md#a-rational-logarithm-approximation) | Alternative polynomial tests for passage to a limit. |
| support | [Sch01](../audits/literature/Sch01/Yin_U001.md#sch01-u001) | Comparison with the normal cyclic extension argument, proved directly here. |
| support | [DG21, Theorem 4.1(i)](../literature/pdf/DG21--arxiv-v2.pdf#page=8) | Identification of the nilpotent multiplier and scope of the comparison. |
| support | [JZ26](../audits/literature/JZ26/Yin_U001.md#the-group-before-the-stable-letters) | Example of the unsupplemented colimit presentation. |

### Decision reviewed-central-lift

| Field | Value |
| --- | --- |
| date | 2026-12-15T15:01 |
| status | proved |
| reason | The relative commutator maps are rationally injective in each finite degree. For a finite presentation the torsion of the corresponding multiplier is finite, and the finitely many relators bound the central heights. The abelian lifting argument also applies under its separate orbit and splitting hypotheses. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Vanishing for colimits, abelian lift, factorization through finite upper central levels and the hypercenter, and the nilpotent multiplier. |
| argument | [Argument](#argument) | Permanence, rational extension, relative commutator calculation, powers of relations and descent. |
| dependency | [C451](Yin_C_A0451_v1.md#sofic-groups-and-arbitrary-conjugacy-classes) | Upper semicontinuity on a common compact interval. |
| support | [C466](Yin_C_A0466_v1.md#a-rational-logarithm-approximation) | Alternative polynomial tests for passage to a limit. |
| support | [Sch01](../audits/literature/Sch01/Yin_U001.md#sch01-u001) | Comparison with the normal cyclic extension argument, proved directly here. |
| support | [DG21, Theorem 4.1(i)](../literature/pdf/DG21--arxiv-v2.pdf#page=8) | Identification of the nilpotent multiplier and scope of the comparison. |
| support | [JZ26](../audits/literature/JZ26/Yin_U001.md#the-group-before-the-stable-letters) | Example of the unsupplemented colimit presentation. |
| support | [Lück, Remark 4.2 (1), (2), (4), (5)](../literature/pdf/Luc22.pdf#page=5) | Attribution for permanence of the determinant bound, including passage to a quotient by a finite normal subgroup. The power argument is given above. |
| review | [R594](../audits/reviews/Yin_R_A0594_v1.md#finding) | Independent review of the statement, argument, input scopes, source comparison and passage to the hypercenter. |
