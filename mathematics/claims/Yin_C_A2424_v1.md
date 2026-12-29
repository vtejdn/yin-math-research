---
author: Yin
---

# Removing isolated extreme ranks from the two tracial faces

In [A0009 v6](../tasks/Yin_T_A0009_v6.md#flexible-working-milestones) the tracial comparison of [S116](../strategies/Yin_S_A0116.md#route) gives two closed faces of the space of Sylvester ranks on a free group algebra.
On 29 December 2026 UTC I asked which points in each face can be approximated by ranks of \(\mathrm{II}_1\) factor representations.
The coefficient field affects exactly which matrix atoms are an obstruction.
Over a countable field the remaining rank space is a Poulsen simplex.
Keeping the limiting trace as well as the ranks destroys the simplex property even there.

## Statement

### Two faces and their isolated extreme points

Use [C2422](Yin_C_A2422_v1.md#two-spaces-of-joint-limits) with a finite alphabet of size \(d\ge2\) and a conjugation invariant subfield \(k\subseteq\mathbb C\).
Thus \(A=kF_d\), and \(K\) is the joint closure of pairs of tracial word moments and ranks on matrices over \(A\).
We allow either all tracial unitary models or just finite unitary matrices before taking the closure.
Write \(F\) for the corresponding rank projection, a closed face of \(P(A)\).
For each nonzero finite dimensional indecomposable \(A\)-module \(M\), let \(w_M\) be the continuous affine weight of [C990](Yin_C_A0990_v1.md#a-weight-exposed-by-finitely-many-matrices).
Take one \(M\) per isomorphism class.
Put
\[
           F_0=\{r\in F:w_M(r)=0\text{ for every }M\},\qquad
           K_0=\{(\tau,r)\in K:r\in F_0\}.
\]
These are closed faces.
In **both** choices of model class the following conclusions hold.

1. \(K_0\) is the closure of the pairs \((\tau,r_\tau)\) **in \(K\)** arising from actual \(\mathrm{II}_1\) factor laws whose pairs belong to \(K\).
   These pairs are extreme in \(K\) and their ranks are extreme even in \(P(A)\).
   For the matrix class the approximating factors can all be taken hyperfinite.
   Thus \(F_0\) is itself the closure of the corresponding extreme ranks.
2. The isolated points of \(\operatorname{ext} F\), in the relative topology of that boundary, are precisely the ranks of finite dimensional irreducible unitary tuples for which **all word traces are algebraic over \(k\)**.
   Equivalently these tuples can be unitarily conjugated to have entries algebraic over \(k\).
   Different such tuples may give the same rank.
   The rest of the extreme boundary is exactly \(\operatorname{ext} F_0\), with no isolated points.
3. \(F_0\) is a nontrivial Choquet simplex with dense extreme points and is affinely homeomorphic to the Poulsen simplex for countable \(k\).
   The compact convex set \(K_0\) also has dense extreme points but is **never** a Choquet simplex.

For example, over the rationals a one dimensional character sending the first generator to a transcendental circle scalar and the rest to one gives a point of \(F_0\).
Over the complex numbers that character gives an isolated extreme rank.
The pair closure in part 1 does not require the limiting trace to be diffuse.

## Argument

### Extreme ranks of actual factors

If \(\tau\) is factorial, its trace is extreme by [C849](Yin_C_A0849_v1.md#factorial-resolution-of-a-marked-law), applied to the real and imaginary parts of the unitaries.
Thus any proper decomposition of \((\tau,r_\tau)\) in \(K\) would have the same trace in both components.
Each component rank is at least \(r_\tau\) by [C2422](Yin_C_A2422_v1.md#decision-reviewed-joint-limits), so both equal it.
The lifting in that result then gives extremality of \(r_\tau\) in \(P(A)\).
This applies in particular to each finite dimensional irreducible unitary tuple.

A diffuse tracial representation has zero weights \(w_M\) for all finite dimensional indecomposables.
Indeed the space \(\operatorname{Hom}_A(M,L)\) on left modules \(L\) is given by a finite system on the images of a \(k\)-basis of \(M\), as in [C990](Yin_C_A0990_v1.md#a-finite-pair-of-formulas).
Its formula dimension at the rank of \(M\) is positive by the identity map.
Positive \(w_M\) would therefore give positive dimension at the tracial rank.
The formula dimension of this kernel is its kernel trace, giving a nonzero solution in the trace Hilbert space.
The complex span of the images of the basis would be a nonzero finite dimensional invariant subspace for the unitaries and their adjoints.
Any irreducible component gives a matrix summand by the normal compression argument in [C2419](Yin_C_A2419_v1.md#the-simultaneous-kernel).
This contradicts diffuseness.

### Which atoms are visible over the field?

Let \(\pi\) be an irreducible unitary tuple of size \(n\).
Write \(k_0=k\cap\mathbb R\) and let \(L\) be the field of real numbers algebraic over \(k_0\).
The real and imaginary parts of elements of \(k\) are in \(L\), since conjugation preserves \(k\) and the square of the imaginary part is in \(k_0\).
Consequently a complex number is algebraic over \(k\) exactly when its real and imaginary parts lie in \(L\).

Adjoin to \(L\) the real and imaginary parts of the entries of \(\pi\).
The resulting field has a finite transcendence basis \(t\) and is finite separable over \(L(t)\).
Write it as \(L(t)[b]\) for a [primitive element](../audits/literature/The26b/readme.md#yin-on-finite-field-extensions) with monic minimal polynomial \(f\), using degree one when necessary.
After inverting a single nonzero polynomial \(D(t)\) we have all coefficients of \(f\) and expressions for the entries' real and imaginary parts as polynomials in \(b\) over \(L[t,1/D]\).
Thus all these data live in
\[
                        L[t,1/D][x]/(f)
\]
embedded by \(x\mapsto b\), by monic division and minimality.
For real \(t'\) sufficiently close to \(t\), the polynomial with the substituted coefficients has a real root \(b'\) close to \(b\) varying continuously with \(t'\), since the root is simple, by [the real implicit function theorem](../audits/literature/dO14/Yin_U001.md#do14-u001).
Substitution therefore preserves every polynomial identity over \(L\) among these real data and preserves unitarity.
Irreducibility stays true nearby since some \(n^2\) words giving a basis of \(M_n(\mathbb C)\) retain a nonzero determinant.

If every word trace is algebraic over \(k\), take \(t'\) rational and sufficiently close, or leave an empty basis unchanged.
All word traces are then unchanged, because their two parts are constants in \(L\).
The tuple obtained has algebraic entries over \(k\).
The two tuples are unitarily equivalent.
Indeed equality of all trace inner products gives the star isomorphism taking the words to the corresponding words, which is inner on a full matrix algebra by matching matrix units.
The converse on traces is immediate.
The algebraic tuple is defined over a finite extension of \(k\).
Restrict scalars there to \(k\) to obtain the same normalized matrix rank on \(A\).
By finite direct sum decomposition into indecomposables and extremality it is an indecomposable module rank.
Thus it has a weight equal to one.

If some word trace is transcendental over \(k\), use one of its transcendental real or imaginary parts as the first member of \(t\).
Translate that member by distinct arbitrarily small rational numbers, keeping the others fixed.
Each substitution now induces an isomorphism on the rational function field fixing \(L\), and hence an embedding of the extension using the chosen nearby root, since the transported polynomial remains irreducible over the transported field.
After adjoining \(\mathrm i\) this embedding fixes \(k\).
All ranks on matrices over \(A\) are therefore exactly preserved.
We obtain arbitrarily many nearby pairwise inequivalent irreducible tuples since the chosen trace coordinate varies.
The original rank has no finite module weight.
Otherwise by extremality and C990 it would equal a finite module rank and its scalar kernel would agree with that of the finite module.
The \(k\)-algebra generated by the tuple and its inverses would be finite dimensional over \(k\).
Each word would then satisfy a nonzero polynomial over \(k\), forcing its trace to be algebraic.

It follows that in an actual tracial tuple the weight of each algebraic matrix atom, measured by its central trace, is bounded by some \(w_M\) of the whole rank.
Indeed decompose off that summand and use affinity and nonnegativity.
The assertions use no choice of unique complex tuple for a given finite module rank.

### Making all the matrix atoms small

Fix a point of \(K_0\) and a convex neighborhood specified by finitely many observations.
For every \(\epsilon>0\) it has models in the original class with every \(w_M\le\epsilon\).
Indeed choose a large number \(l\) of models successively inside a smaller convex neighborhood.
In each new model require weight less than \(\epsilon/4\) on the union of the indices with weight at least \(\epsilon/4\) in any previous model.
This union is finite by the sum bound of C990.
The required approximants exist by continuity and the zero weights at the target.
The average has each weight at most \(1/l+\epsilon/4\).
In the matrix case use direct sums with repetitions giving the exact equal weights, by taking a common multiple of the sizes.

Each remaining irreducible matrix atom with central trace greater than \(\epsilon\) has a transcendental word trace.
There are finitely many.
Replace each one by sufficiently many equally weighted, pairwise inequivalent nearby copies from the preceding construction.
Choose all new tuples distinct across these replacements and keep the original ranks over \(k\) exactly.
Any preexisting coincidences with the unchanged atoms add at most \(\epsilon\) to each new weight.
The maximum central trace of a matrix atom is now at most \(2\epsilon\), while the finite list of word moments changes arbitrarily little.
For matrix models first repeat the tuple sufficiently many times to split the multiplicities equally.
The remaining approximation argument can thus start with such small matrix atoms.

In the unrestricted class [C2419](Yin_C_A2419_v1.md#exact-costs) now gives a factor law of type \(\mathrm{II}_1\) at total coupling cost at most \(3\epsilon\).
The change of each fixed word moment and of each matrix rank is bounded by a constant depending on the words times this cost.
This proves part 1 in that class.

### A pair in the hyperfinite factor

For the matrix class we need actual factor laws still approximable by matrices in **both** sets of coordinates.
We give details of the small factor used to connect arbitrary matrix summands.

Use the tracial closure \(\mathcal R\) of the increasing full matrix algebras on bit strings of length \(m\), with the next bit added at the end and with normalized traces.
This means the von Neumann algebra in the tracial representation of the union.
Its trace is faithful and normal, and it is a hyperfinite \(\mathrm{II}_1\) factor.
Indeed the [trace conditional expectations](../audits/literature/AP18/readme.md#expectation-as-orthogonal-projection) of a central element onto the finite stages are scalar and converge in trace Hilbert space, and the dimensions are unbounded.

Interpret the first bit as least significant.
Let \(S_m\) add one cyclically on the first \(m\) bits.
The later shifts agree with \(S_m\) on the complement of the cylinder where the first \(m\) bits are all one.
Thus they converge in rank to a unitary \(S\).
Explicitly they and their adjoints are Cauchy in trace Hilbert space, so on this bounded set have strong limits by testing first on the dense algebra.
The unitary limit still agrees off that same cylinder, giving rank error at most \(2^{-m}\).
Let \(p_m\) project onto the cylinder where the first one occurs at position \(m\).
For arbitrary distinct circle values \(\lambda_m\), set \(D=\sum_{m\ge1}\lambda_m p_m\).
This is a unitary, approximable by finite stage diagonal unitaries with rank errors at most \(2^{-m}\) by truncating after \(m\) and filling the remaining block.
The pair \(D,S\) generates \(\mathcal R\).
The spectral projections \(p_m\) give by complementation the cylinders of \(m\) initial zeros.
The powers \(S^j\) for \(0\le j<2^m\) take this last cylinder to the other cylinders of length \(m\), acting there just as \(S_m^j\) since the steps have no carry beyond position \(m\).
These partial isometries give all finite stage matrix units.

For any \(r\ge1\) we obtain generators \(D',S'\) of \(M_r(\mathcal R)\).
Use \(r\) diagonal copies of \(D\) with all their countably many eigenvalues pairwise distinct and avoiding any specified finite set.
Use the cyclic shift of the \(r\) copies with \(S\) on the last step back to the first.
The spectral projections give each copy, the steps except the last supply its constant matrix units between copies and the full cycle gives \(S\).
These two generators are still simultaneously approximable in rank by unitaries over finite stages.

### Connecting the finite summands

Take the small-atom unitary model \(X\) of total size \(N\).
Write the generated algebra, with multiplicities, as
\[
                        \bigoplus_j M_{n_j}(\mathbb C)\otimes I_{m_j},
                  \qquad n_jm_j/N\le2\epsilon .
\]
Use \(r=\max_j m_j\) and a complex \(N\)-by-\(r\) matrix \(H\) of norm less than one whose range generates the whole space under this algebra.
For example map to the first coordinate in each defining factor, surjecting separately on each multiplicity space, then scale by a small positive scalar.
The generated algebra separates the summands.

In \(M_{N+r}(\mathcal R)\) take
\[
 \begin{split}
   Y_1&=\operatorname{diag}(X_1,D'),\\
   Y_2&=\begin{pmatrix}
         (1-HH^*)^{1/2}&H\\
         -H^*&(1-H^*H)^{1/2}
       \end{pmatrix}\operatorname{diag}(X_2,S'),\\
   Y_i&=\operatorname{diag}(X_i,I_r)\qquad(3\le i\le d).
 \end{split}
\]
The middle block rotation is unitary by the singular value decomposition and differs from the identity by rank at most \(2r\) in ordinary matrix units.
Use the freedom in \(D'\) to avoid the spectrum of \(X_1\).
Thus the two summand projections are recovered by spectral calculus.
The diagonal compressions of \(Y_2\) have polar parts \(X_2,S'\) since both left factors are positive invertible.
Hence we have the original algebra, the entire added corner and the off-diagonal \(H\).
Multiplying \(H\) on the left by the original algebra and on the right by the constant matrix units of the added corner gives the full constant rectangular space by the choice of its range.
Taking adjoints and products now gives the entire \(M_{N+r}(\mathcal R)\).
This is again a hyperfinite \(\mathrm{II}_1\) factor.

Finite stage substitution for \(D',S'\) gives simultaneous moment and rank approximation by matrix tuples, by telescoping in the rank metric.
In comparison to \(X\), adding a diagonal block of size \(r\) changes each observation by at most a constant times \(r/(N+r)\), since both terms are normalized.
The subsequent rotation changes the same finite observations by at most another such bound, using its rank.
Since \(r/N\le2\epsilon\), this proves part 1 in the matrix class.

### The two convex geometries

On either rank face, positive \(w_M\) at an extreme point forces equality with the corresponding module rank by C990.
Such a rank is isolated in the extreme boundary.
If it belongs to \(F\), some approximating actual tuple must have positive \(w_M\) by continuity.
Decompose its generated algebra into the at most countably many matrix summands and the diffuse part, using the central supports of minimal projections.
The diffuse part contributes no weight, and a countable sum preserves the finite affine formula for \(w_M\).
Some irreducible unitary summand therefore has that weight positive.
By the field argument it has algebraic word traces and its rank equals the module rank.
Conversely all such tuples occur in both model classes and yield isolated extreme ranks as proved above.

For nontriviality take \(g\) from C2422 and the rank \(h\) given by sending the first generator to the variable in \(k(t)\), all others to one.
They differ on the second generator minus one.
Both are extreme by C2422 and the division point assertion of [C2393 v2](Yin_C_A2393_v2.md#the-division-face), respectively.
Neither can be a finite module rank since no nonzero polynomial in the first generator vanishes in rank, unlike the characteristic polynomial on a finite module.
For \(g\) use the regular action of an infinite cyclic generator, or just faithfulness on the group algebra.

Take \(\tau_+,\tau_-\) the scalar characters giving the first generator \(1,-1\), respectively, and the rest one.
For either sign the pair with \(g\) is in \(K\) by C2422, and the pair with \(h\) is too.
For the latter take distinct circle scalars approaching the desired sign.
Each fixed Laurent polynomial matrix attains its rational function rank along this sequence eventually by its minors.
This gives four points in \(K_0\).
Each is extreme by extremality of both coordinates, and the two opposite pairs give equal midpoint.
The two distinct finitely supported probabilities on extreme points show that \(K_0\) is not a Choquet simplex.

By [Liu and Zhang, Theorem C](../literature/pdf/LZ26--arxiv-v1.pdf#page=2) the compact convex space \(P(A)\) is a Choquet simplex.
Hence so is its closed face \(F_0\).
For instance the cone over that face is hereditary, so the positive and negative parts of any difference lie in the same cone by domination by its two terms.
By part 1 extreme points are dense in \(F_0\) and in \(K_0\).
Since \(F_0\) contains two different points, no extreme point in it is isolated among the extreme points.
Indeed move a short way along a nonconstant segment from this point and then take a nearby extreme point other than the original one.
Together with the first paragraph this proves part 2.
For countable \(k\) the rank coordinates are countable, giving metrizability, so [Lindenstrauss, Olsen and Sternfeld, Theorem 2.3](../literature/pdf/LOS78--journal.pdf#page=6) gives the Poulsen identification.

## Current assessment

[Selected decision](#decision-reviewed-residual-faces)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T19:22 |
| status | open |
| reason | The two closures, field criterion and density statements await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both classes, all indicated coefficient fields, simultaneous factor approximation, isolated extreme ranks and the two convex geometries. |
| argument | [Argument](#argument) | Intertwiner equations, field specialization, spreading atoms, the hyperfinite pair and joining construction, isolation and four extreme pairs. |
| dependency | [C849](Yin_C_A0849_v1.md#decision-reviewed-factorial-resolution) | Factoriality gives trace extremality. |
| dependency | [C990](Yin_C_A0990_v1.md#decision-reviewed-finite-weights) | Finite equation systems, continuous weights, sum bound and isolation on the extreme boundary. |
| dependency | [C2393 v2](Yin_C_A2393_v2.md#decision-reviewed-division-face) | Division points are extreme normalized ranks. |
| dependency | [C2419](Yin_C_A2419_v1.md#decision-reviewed-rank-cost) | Normal compression, matrix atoms, arbitrarily small total cost above the scaled maximal weight and rank continuity estimates. |
| dependency | [C2422](Yin_C_A2422_v1.md#decision-reviewed-joint-limits) | Joint closures, rank faces, lifting of proper convex decompositions, lower bounds and the fiber over the free rank. |
| dependency | [LZ26](../literature/pdf/LZ26--arxiv-v1.pdf#page=2) | Theorem C, the Choquet simplex conclusion and vector lattice in the [checked scope](../audits/literature/LZ26/readme.md#yin). |
| dependency | [LOS78](../literature/pdf/LOS78--journal.pdf#page=6) | Theorem 2.3 and the [characterization on p. 91](../literature/pdf/LOS78--journal.pdf#page=2) for the Poulsen identification. |
| support | [The26b](../audits/literature/The26b/readme.md#yin-on-finite-field-extensions) | Primitive element theorem in characteristic zero. |
| support | [dO14 U001](../audits/literature/dO14/Yin_U001.md#do14-u001) | Real implicit function theorem applied to a simple real root. |
| support | [AP18](../audits/literature/AP18/readme.md#expectation-as-orthogonal-projection) | Trace Hilbert space and conditional expectations on finite stages. |

### Decision reviewed-residual-faces

| Field | Value |
| --- | --- |
| date | 2026-12-29T19:33 |
| status | proved |
| reason | I accept the proof for both tracial closures and all indicated fields. The Poulsen description in countably many coordinates applies to the residual rank face. The four extreme pairs prevent the analogous assertion with the trace retained. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both classes, all indicated coefficient fields, simultaneous factor approximation, isolated extreme ranks and the two convex geometries. |
| argument | [Argument](#argument) | Intertwiner equations, field specialization, spreading atoms, the hyperfinite pair and joining construction, isolation and four extreme pairs. |
| dependency | [C849](Yin_C_A0849_v1.md#decision-reviewed-factorial-resolution) | Factoriality gives trace extremality. |
| dependency | [C990](Yin_C_A0990_v1.md#decision-reviewed-finite-weights) | Finite equation systems, continuous weights, sum bound and isolation on the extreme boundary. |
| dependency | [C2393 v2](Yin_C_A2393_v2.md#decision-reviewed-division-face) | Division points are extreme normalized ranks. |
| dependency | [C2419](Yin_C_A2419_v1.md#decision-reviewed-rank-cost) | Normal compression, matrix atoms, arbitrarily small total cost above the scaled maximal weight and rank continuity estimates. |
| dependency | [C2422](Yin_C_A2422_v1.md#decision-reviewed-joint-limits) | Joint closures, rank faces, lifting of proper convex decompositions, lower bounds and the fiber over the free rank. |
| dependency | [LZ26](../literature/pdf/LZ26--arxiv-v1.pdf#page=2) | Theorem C, the Choquet simplex conclusion and vector lattice in the [checked scope](../audits/literature/LZ26/readme.md#yin). |
| dependency | [LOS78](../literature/pdf/LOS78--journal.pdf#page=6) | Theorem 2.3 and the [characterization on p. 91](../literature/pdf/LOS78--journal.pdf#page=2) for the Poulsen identification. |
| support | [The26b](../audits/literature/The26b/readme.md#yin-on-finite-field-extensions) | Primitive element theorem in characteristic zero. |
| support | [dO14 U001](../audits/literature/dO14/Yin_U001.md#do14-u001) | Real implicit function theorem applied to a simple real root. |
| support | [AP18](../audits/literature/AP18/readme.md#expectation-as-orthogonal-projection) | Trace Hilbert space and conditional expectations on finite stages. |
| review | [R2395](../audits/reviews/Yin_R_A2395_v1.md#finding) | Independent verification of all assertions, including specialization over smaller coefficient fields, simultaneous hyperfinite approximation, isolation and the distinct convex geometries. |
