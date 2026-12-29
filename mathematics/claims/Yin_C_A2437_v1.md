---
author: Yin
---

# Extreme ranks in fibers of restriction to a prescribed unitary tuple

In the two tracial comparisons of [A0009 v6](../tasks/Yin_T_A0009_v6.md#flexible-working-milestones) one can ask for more than density after removing the isolated extreme ranks.
On 29 December 2026 UTC I asked along [S116](../strategies/Yin_S_A0116.md#route) for density while keeping a whole subtuple fixed in the space of observations.
The extra letter used to obtain extremality can be specified in advance.
The criteria for extremality in rank and for approximation by pairs with a factorial trace need not agree.

## Statement

### Relative density criteria

Fix integers \(1\le b<d<\infty\) and a conjugation invariant subfield \(k\subseteq\mathbb C\).
Use [C2422](Yin_C_A2422_v1.md#two-spaces-of-joint-limits), taking either all finite tracial von Neumann algebra models or only finite unitary matrices with normalized trace.
Here finite tracial means equipped with a faithful normal tracial state.
In each case \(K_l\) denotes the joint closure of pairs of word traces and ranks on matrices over \(kF_l\), and \(F_l\subseteq P(kF_l)\) denotes the projection to ranks.
Use pointwise convergence on these coordinates.
An extension is a point in the corresponding space on \(d\) letters restricting to the specified data on the first \(b\).
For a joint extension write \((\tau,r)\) for its coordinates and \((\sigma,s)\) for the prescribed ones.

Use the following two density properties of the extensions.

* For **rank density** require the extensions with \(r\) extreme in **all** of \(P(kF_d)\) to be dense.
  We use this both for extensions of a rank alone and for joint extensions with the joint topology.
* For **factor density**, used for joint extensions, require the extensions with such an extreme rank and also \(\tau\) generating a \(\mathrm{II}_1\) factor to be dense.
  Such pairs are themselves extreme in \(K_d\).
  The rank of a limiting pair need not be the rank of its trace, and the factor condition is imposed on the trace.

The following assertions hold.

1. For a prescribed pair \((\sigma,s)\in K_b\), factor density holds exactly when the tracial von Neumann algebra of \(\sigma\) is diffuse.
2. For a prescribed \(s\in F_b\) or \((\sigma,s)\in K_b\), rank density implies
   \[
                   w_L(s)=0\quad\text{for every nonzero finite dimensional
                     indecomposable }kF_b\text{-module }L ,
   \tag{1}
   \]
   using [C990](Yin_C_A0990_v1.md#a-weight-exposed-by-finitely-many-matrices).
   This condition is also sufficient **for the matrix model class over every indicated field and for both classes over \(\mathbb C\)**.
3. For either class and all the fields there is an exact criterion with one more observation.
   For an actual model with initial tuple \(X\) keep also
   \[
                   a(X)=\max_\pi w_\pi(X)/n_\pi^2
   \]
   with zero in the diffuse case.
   Here \(w_\pi(X)\) is the central trace of the matrix atom of type \(\pi\) and size \(n_\pi\) in \(W^*(X)\), as in [C2419](Yin_C_A2419_v1.md#matrix-atoms-from-the-rank-spectrum).
   Take closures including this real coordinate on the first \(b\) letters only.
   For any prescribed base data in these enriched closures, rank density among extensions keeping those data holds exactly when the prescribed extra coordinate is zero.
   Extremality still refers to the original \(P(kF_d)\).

With a zero extra coordinate in part 3, approximation can be achieved by changing **just one** of the added letters in the models by arbitrarily small rank, allowing tracial enlargements in the general class.
All observations on the other \(d-1\) letters are preserved at the limit.
The same is true for the positive conclusions of parts 1 and 2, starting with a suitable family of models realizing the desired joint or rank extension.

For instance over the rationals fix one letter at a transcendental circle scalar in the matrix class.
Rank density holds in joint extensions but factor density fails.
No general sufficiency of (1) is assumed for unrestricted tracial models over proper subfields.

## Argument

### How to force an extreme rank

Represent an extension as the limit of models along an ultrafilter with an auxiliary positive integer tending to infinity.
This can always be done as in [C2422](Yin_C_A2422_v1.md#passing-to-a-complete-regular-ring) by using shrinking neighborhoods times the positive integers.
For rank extensions one can always keep some accompanying limiting trace by compactness.
Write \(M_j\) for the ambient algebras and \(X_j\) for the base letters.

Here is the extremality test we need.
It suffices that every sequence or family of projections in the ambient models commuting up to vanishing **rank** with all \(d\) letters has limiting trace zero or one.
Indeed [the central cut argument of C2422](Yin_C_A2422_v1.md#central-cuts-suffice) applies in the complete rank product.
Every unnormalized rank between zero and the limiting rank is in the closed convex hull of restrictions of cuts by central projections of the generated rank-closed regular star ring.
These projections lift to projections in the models, commuting with all the letters up to vanishing rank.
By the stated test the restrictions are just zero and the full rank, since each projection or its complement has vanishing rank in the ultralimit.
This gives extremality in all of \(P(kF_d)\).

Suppose first that \(\lim_\omega a(X_j)=0\).
Use the algebra \(B\) of [C2432](Yin_C_A2432_v1.md#bounded-outputs-of-fixed-expressions) from the first \(b\) letters, inside the tracial ultraproduct of the ambient models.
It is diffuse.
A projection family commuting up to vanishing rank with these letters commutes in the tracial ultraproduct with \(B\), even after tracial enlargements of the models.
If the prescribed trace \(\sigma\) itself generates a diffuse algebra, we can instead use just that algebra generated by the classes of \(X_j\).
This works regardless of any extra observation, since commuting up to vanishing rank implies commuting up to vanishing \(2\)-norm on bounded sets.

Choose an arbitrarily small \(0<\eta<1\).
By [the ambient criterion](Yin_C_A2435_v1.md#testing-diffuseness-in-an-ambient-ultraproduct) take a projection \(p=[p_j]\) of trace \(\eta\) such that the only elements in the new tracial ultraproduct commuting with \(B\) and \(p\) are the scalars, using the smaller choice for \(B\) in the diffuse trace case.
For matrices we stay in the same full matrix algebras.

Take any one added unitary \(Y_j\).
Inside \(1-p_j\) extend its restriction on the kernel of \(p_jY_j(1-p_j)\) in that corner to a unitary \(V_j\).
This is possible since the restriction is isometric with range in the same corner and complementary projections are equivalent by finite comparison, as in [C2422](Yin_C_A2422_v1.md#lifting-central-cuts-in-the-models).
In the product corner choose a circle scalar \(\lambda\) with zero spectral mass for \([V_j]\), possible since only countably many atoms have positive mass.
Replace \(Y_j\) by
\[
                    Z_j=V_j+\lambda p_j .
\]
Then \(\operatorname{rk}(Z_j-Y_j)\le2\tau_j(p_j)\), counting the discarded domain and the kernel codimension.
The new letter has spectral projection \(p\) at \(\lambda\) in the tracial product.

Now a projection family as in the extremality test commutes in the tracial product with \(B\) and with this spectral projection.
It therefore gives a scalar projection, proving extremality of the new limiting rank.
When \(B\) was the ordinary diffuse algebra of \(\sigma\), the tracial algebra of the new limiting tuple contains both \(B\) and \(p\).
It is a factor by the same commutant assertion, infinite dimensional because it contains \(B\).
Its trace is extreme by [C849](Yin_C_A0849_v1.md#factorial-resolution-of-a-marked-law), so the new pair is extreme as well.

Every fixed matrix rank and every fixed word trace changes by at most a constant depending on that observation times \(\eta\) in the limit.
For ranks use telescoping, rank subadditivity and the sum bound on entries.
For traces a difference of two unitaries has norm at most two and absolute trace at most twice its rank.
Taking \(\eta\) to zero proves the desired approximations with all observations away from this letter kept exactly at the limit.
If needed, take the projections zero on the negligible set where the coordinate trace exceeds \(2\eta\) to have a uniform bound on the changed ranks.

### An open set excluding extreme extensions

Write \(Y_i\) for the added letters and set
\[
                        h(r)=\sum_{i>b} r(Y_i-1).
\]
In an actual tuple with a matrix atom \(e\) of the base of trace \(w\) and size \(n\), choose matrix units \(e_{al}\) in that summand.
Let \(f\) be the joint kernel projection inside \(e_{11}\) of all \((Y_i-1)e_{a1}\).
By the sum bound on codimensions the projection
\[
                H=\sum_a e_{a1} f e_{1a}
                \quad\text{has trace at least } w-n^2 h(r).
\tag{2}
\]
It commutes with the base and is fixed by all added unitaries.
Thus it defines a central cut of the algebra generated by the tuple, since the kernel projection belongs to that algebra.
On this cut the added letters are trivial.

In the enriched extension problem with extra value \(\gamma>0\), consider the relatively open condition
\[
                             0<h(r)<\gamma/4 .
\tag{3}
\]
This is possible over every specified point.
In approximating base models repeat the tuple on a finite direct sum with equal weights, keep all added letters trivial except one, and take that one equal to \(-1\) on a small positive rational fraction of the copies.
Pass to the limit.
Repeating a tuple does not change its base law or \(a\).
In any family approximating a point of (3) and realizing the enriched data, the largest \(w/n^2\) is eventually greater than \(3\gamma/4\) and \(h<\gamma/3\).
Hence (2) gives central cuts with mass uniformly bounded below and with the added letters trivial on them.
By compactness the limiting rank has a positive component on which \(h=0\).
Explicitly take limits of the weights and of the normalized ranks on both cuts, padding a missing cut by an arbitrary rank with coefficient zero.
Since \(h(r)>0\), this excludes extremality.
This proves part 3.

For the obstruction in part 1, use any atom of the prescribed tracial algebra of \(\sigma\), with \(\gamma=w/n^2\), and again use (3) without the added coordinate.
Apply (2) **in the representation of the limiting trace**.
The actual value \(h(r_\tau)\) there is at most \(h(r)\) by [C2422](Yin_C_A2422_v1.md#two-spaces-of-joint-limits).
On a nonzero central cut the representation is generated by a matrix algebra alone.
It cannot be a \(\mathrm{II}_1\) factor.
This finishes part 1.

### The finite weights

For an actual base tuple with rank \(s'\), fixed \(L\) of dimension \(m\), and \(c=w_L(s')>0\), one has
\[
                               a(X)\ge c/m^4 .
\tag{4}
\]
Indeed [C990](Yin_C_A0990_v1.md#a-weight-exposed-by-finitely-many-matrices) gives the component \(c\rho_L\) of \(s'\).
By [the lifting in C2422](Yin_C_A2422_v1.md#decision-reviewed-joint-limits) the actual trace has a component of weight \(c\) with trace \(\nu\) satisfying \(r_\nu\le\rho_L\).
For \(c=1\) simply take the given pair.
The representation of \(\nu\) kills the kernel of the action of \(kF_b\) on \(L\), by the rank bound and faithfulness in the tracial representation.
Its complex algebra is the linear span of the image of the \(k\)-algebra, hence has dimension at most \(m^2\).
Consequently some matrix atom has size at most \(m\) and central weight at least \(1/m^2\).
It contributes at least \(c/m^2\) of weight at the original trace.
For example apply the kernel formula of [C2419](Yin_C_A2419_v1.md#matrix-atoms-from-the-rank-spectrum) to the complex representations, where actual ranks are affine in the trace by direct sums.
The intertwiner calculation includes one letter, as checked in [C2432](Yin_C_A2432_v1.md#operations-and-the-immediate-inclusion).
This proves (4).

If (1) fails, \(w_L\) is bounded below by a positive constant on all sufficiently near approximating bases by its continuity.
Thus (4) supplies a positive lower bound \(\gamma\) on \(a\) there.
The argument for (3) now excludes rank density also in the ordinary fibers.

### Realizing zero extra value without changing the limiting extension

Suppose (1) holds and fix any joint extension of the prescribed data, attaching a trace if only ranks were requested.
It suffices to realize this extension by models with \(a(X)\) tending to zero.
Use an arbitrarily small convex neighborhood of the extension specified on finitely many coordinates, with some slack, and fix \(\epsilon>0\).

First make all the base weights \(w_L\) at most \(\epsilon\), by the averaging argument of [C2424](Yin_C_A2424_v1.md#making-all-the-matrix-atoms-small) applied to restrictions.
Choose successive models inside the smaller neighborhood.
Require each new one to have base weights below \(\epsilon/2\) wherever any preceding one had weight at least \(\epsilon/2\).
There are only finitely many such constraints by the sum bound, and continuity at the target permits the choice.
An equal mixture of sufficiently many of these models has every weight at most \(\epsilon\).
Use repetitions for equal proportions in matrices.
All the arguments here for the base also work for \(b=1\).

Any irreducible matrix atom with all word traces algebraic over \(k\) has central weight at most \(\epsilon\).
Indeed by [C2424](Yin_C_A2424_v1.md#which-atoms-are-visible-over-the-field) its rank comes from one finite dimensional indecomposable, hence its central weight is at most the corresponding \(w_L\).
The finite matrix argument there applies to any finite tuple, including a single unitary by ordinary diagonalization.
This finishes the realization over \(\mathbb C\).

In the matrix class with a smaller field, use the same coefficient variation as in C2424, now on the **entire** tuple.
We give details to ensure that no joint rank constraints are lost.
Include in the finite list of complex numbers all entries of the \(d\) matrices, the unitary change of basis separating the irreducible base blocks, and those blocks.
Keep track of the inequivalent base blocks with at least one transcendental word trace.
Produce arbitrarily many nearby specializations so that none of these blocks is equivalent to one from any earlier specialization.

More explicitly let \(L_0\) be the field of real numbers algebraic over \(k\cap\mathbb R\).
Work in the field generated over \(L_0\) by all the real and imaginary parts on the list.
Extend its embeddings to include \(\mathrm i\) fixed, so conjugation is respected and \(k\) is fixed since the real and imaginary parts of its elements belong to \(L_0\).
For a selected block choose a transcendental real or imaginary part of a word trace as a transcendence basis member.
This is possible since \(k\) contains the real parts of its elements and the squares of their imaginary parts.
Translate that member by an arbitrarily small rational amount and leave the other members fixed.
As in C2424, take a primitive element for the remaining finite extension and the nearby real root of its transported minimal polynomial, using simplicity of the root.
The resulting map is a field embedding since the transported polynomial remains irreducible over the transported field.
All entries on the finite list can be kept arbitrarily close.
The translation can avoid the finitely many trace values for this word at earlier blocks.
Repeat for each of the finitely many selected blocks while preserving strict separations already obtained.
Transcendence persists at each step.
Equivalence and irreducibility within one specialization are preserved, for instance by the dimensions of the intertwiner systems and Schur's lemma.

These operations keep all unitary equations and **all** joint ranks over \(k\) by preservation of minors.
They change any fixed finite list of trace observations arbitrarily little.
On blocks with entirely algebraic traces the word traces are fixed, so their unitary equivalence classes are unchanged by the matrix argument in C2424.
None of the moving blocks can meet those classes.
Take an equal direct sum of more than \(1/\epsilon\) specializations.
Every base atom now has central weight at most \(\epsilon\), as desired.
This proves part 2.
In the one-letter example of the statement the scalar rank is the field rank from the rational function field in one variable.
Equivalently the base tuple is an irreducible matrix tuple with a transcendental trace, so the same argument of C2424 gives zero finite weights.
The base trace is a character and therefore has an atom.

## Current assessment

[Selected decision](#decision-reviewed-density-in-fibers)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T20:00 |
| status | open |
| reason | The relative criteria and the sharpness of the obstruction in their stated scopes await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both classes, joint and rank restrictions, density with a factorial trace, finite module weights and the enriched criterion. |
| argument | [Argument](#argument) | Relative commutants, one changed letter, an open obstruction, lifting of finite components and moving the whole matrix tuple. |
| dependency | [C849](Yin_C_A0849_v1.md#decision-reviewed-factorial-resolution) | Factoriality gives extremality of the trace. |
| dependency | [C990](Yin_C_A0990_v1.md#decision-reviewed-finite-weights) | Continuous weights, module components and the sum bound. |
| dependency | [C2419](Yin_C_A2419_v1.md#decision-reviewed-rank-cost) | Central matrix summands, scaled weights and their kernel formula. |
| dependency | [C2422](Yin_C_A2422_v1.md#decision-reviewed-joint-limits) | Tracial closures, lifting and rank domination, central cuts and comparison on finite corners. |
| dependency | [C2424](Yin_C_A2424_v1.md#decision-reviewed-residual-faces) | Finite matrix atoms over the coefficient field, averaging and simultaneous field variation with the specified adaptation. |
| dependency | [C2432](Yin_C_A2432_v1.md#decision-reviewed-moving-atoms) | Commutation for the algebra of varying scalar operations and the limit of the maximal scaled weights. |
| dependency | [C2435](Yin_C_A2435_v1.md#decision-reviewed-relative-projections) | Relative commutants in the enlarged and unchanged ambient models. |
| support | [AP18](../audits/literature/AP18/readme.md#tracial-ultraproducts) | Tracial product and projection conventions. |

### Decision reviewed-density-in-fibers

| Field | Value |
| --- | --- |
| date | 2026-12-29T20:05 |
| status | proved |
| reason | I accept the proof of all three criteria. For unrestricted tracial models over proper subfields the unaugmented finite weight condition is only asserted to be necessary. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both classes, joint and rank restrictions, density with a factorial trace, finite module weights and the enriched criterion. |
| argument | [Argument](#argument) | Relative commutants, one changed letter, an open obstruction, lifting of finite components and moving the whole matrix tuple. |
| dependency | [C849](Yin_C_A0849_v1.md#decision-reviewed-factorial-resolution) | Factoriality gives extremality of the trace. |
| dependency | [C990](Yin_C_A0990_v1.md#decision-reviewed-finite-weights) | Continuous weights, module components and the sum bound. |
| dependency | [C2419](Yin_C_A2419_v1.md#decision-reviewed-rank-cost) | Central matrix summands, scaled weights and their kernel formula. |
| dependency | [C2422](Yin_C_A2422_v1.md#decision-reviewed-joint-limits) | Tracial closures, lifting and rank domination, central cuts and comparison on finite corners. |
| dependency | [C2424](Yin_C_A2424_v1.md#decision-reviewed-residual-faces) | Finite matrix atoms over the coefficient field, averaging and simultaneous field variation with the specified adaptation. |
| dependency | [C2432](Yin_C_A2432_v1.md#decision-reviewed-moving-atoms) | Commutation for the algebra of varying scalar operations and the limit of the maximal scaled weights. |
| dependency | [C2435](Yin_C_A2435_v1.md#decision-reviewed-relative-projections) | Relative commutants in the enlarged and unchanged ambient models. |
| support | [AP18](../audits/literature/AP18/readme.md#tracial-ultraproducts) | Tracial product and projection conventions. |
| review | [R2408](../audits/reviews/Yin_R_A2408_v1.md#finding) | Independent verification of the full statement and argument, both model classes, the obstruction at positive weights, coefficient variation and the prescribed single letter change. |
