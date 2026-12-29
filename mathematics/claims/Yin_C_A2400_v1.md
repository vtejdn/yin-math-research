---
author: Yin
---

# Rational optimizers for measurable subspace problems and ranks of tracial graphs

How much of a tracial matrix rank can one recover using only the original rational functions?
I considered this question on 29 December 2026 UTC for [A0009 v6](../tasks/Yin_T_A0009_v6.md#flexible-working-milestones) along [S116](../strategies/Yin_S_A0116.md#route).
In [C981](Yin_C_A0981_v1.md#incidence-matrices) one can select edge spaces measurably.
In [C983](Yin_C_A0983_v1.md#incidence-formula) one uses finite systems of equations over the edge rings.
For a class of abelian inputs the optimum and even the two extreme optimal choices can be computed rationally.
The proof permits dependence between the variables and works also for several diagrams sharing the same choices.

## Statement

### A finite problem with common choices

Fix a subfield \(k\subseteq\mathbb C\).
There are finitely many types \(i\).
For each take a finite tuple \(t_i\) of indeterminates and a Borel probability \(\nu_i\) on the corresponding complex coordinate space such that each nonzero complex polynomial vanishes on a null set.
The tuple can be empty, with the point mass on the unique empty tuple.
Write \(F_i=k(t_i)\).

For each of finitely many indices \(e\) of assigned type \(i(e)\) and width \(b_e\), choose a measurable subspace
\[
           V_e(t)\ \le\ \mathbb C^{b_e},\qquad t\sim\nu_{i(e)} .
\]
Measurability means measurability of the orthogonal projection.
Use almost everywhere equality throughout.
A rational choice is a subspace of \(F_{i(e)}^{b_e}\) evaluated using any spanning columns.

Each cost \(a\) has its own finite list of slots of the above types.
Take their coordinates \(t=(t_1',\ldots,t_l')\) with any joint law having the prescribed marginals and absolutely continuous with respect to their product.
In rational calculations take disjoint tuples of indeterminates for distinct slots.
Use the following subspace over the field of all the slots, or its measurable analogue,
\[
           R_a(V)=H_a(t)+\sum_h M_{ah}(t)V_{e(h)}(t'_{s(h)}).
 \tag{1}
\]
Here \(H_a\) is the span of fixed columns and all coefficients of these columns and of the matrices \(M_{ah}\) are rational over \(k\) in the slots of the cost.
Every \(s(h)\) is a slot of the type of \(e(h)\).
The same choice and the same slot can each recur.
The sum means a sum of images, with no identification of input vectors between summands.

For arbitrary real \(c_e\) and nonnegative real \(\lambda_a\) maximize
\[
       D(V)=\sum_e c_e\,\mathbb E\dim V_e
                   -\sum_a\lambda_a\,\mathbb E\dim R_a(V).
 \tag{2}
\]
In the rational problem replace the expectations by dimensions over the respective rational function fields.

**The two maxima agree.**
In both problems there are a least and a greatest maximizing family in componentwise order.
They agree under evaluation.
In particular both extreme measurable families are rational over the specified field \(k\).
The conclusion still holds if slots of each type can also be used after measure-preserving changes of variables from a fixed finite group of birational transformations over \(k\) of that type, with the same changes made in the rational problem.
For the ordinary slots, absolute continuity cannot in general be replaced by the condition that each nonzero joint polynomial vanish only on a null set.

### A consequence for graphs

Use a finite connected graph as in [C839](Yin_C_A0839_v1.md#statement).
Associate a type with each edge and use the commutative von Neumann algebra of its law.
At each vertex take the algebra of a list of slots as above, with that vertex's joint law.
Each incidence is the pullback along a slot of the edge type, allowing the indicated finite group actions.
Extra slots and repeated use of slots are permitted.

Use the same graph with polynomial rings over \(k\), rings obtained by inverting nonzero polynomials or the full rational function fields on the respective tuples.
Require that both maps on each edge take its chosen ring into the respective vertex rings.
In the reduced tracial graph represent coefficients as affiliated multiplication operators and the edge units by the stable unitaries, equal to one on the tree.
Then the resulting rank on the algebraic graph ring is the greatest Sylvester rank extending ordinary generic rank at each vertex.
It is integral on all matrices.
For incidence matrices over these coefficients both extreme maximizing edge families from [C981](Yin_C_A0981_v1.md#the-two-extreme-optimizers) are given by projected equations over the original edge rings.

## Argument

### Coupled copies on a subspace lattice

We first prove a rounding fact.
For a finite collection of variables on finite-dimensional subspace lattices over arbitrary fields, let the objective be the sum of finitely many bounded supermodular payoffs of tuples of occurrences of these variables.
With \(+\) and \(\cap\) taken componentwise, supermodularity means
\[
               f(X)+f(Y)\le f(X+Y)+f(X\cap Y).
\]
Use any countably supported distribution for each tuple, with the same marginal for each occurrence of a given variable across all tuples and within them.
Then the total expected payoff is at most the supremum for a single deterministic value per variable.
For comparison, [Thapper and Živný](../audits/literature/TZ12/readme.md#yin) use meet and join in linear programming on finite domains.
The following argument allows infinite lattices and real payoffs.

In each tuple take two independent draws \(X,Y\) and replace its distribution by half the law of \(X+Y\) and half the law of \(X\cap Y\).
Every expected payoff increases weakly, and the same transformation acts on each occurrence marginal of a given variable.
Repeat.
For a single marginal, write \(r,u,m\) for the dimensions of two draws and their meet.
The change in the expectation of the squared dimension is
\[
      \tfrac12\mathbb E[(r+u-m)^2+m^2-r^2-u^2]
              =\mathbb E[(r-m)(u-m)] .
\]
This bounds from above the probability of incomparability of the two draws.
Since the second moments are bounded, the incomparable probabilities tend to zero.

For every variable take a common subsequence along which the masses at all dimensions converge.
At each dimension of positive limiting mass, condition on this dimension.
Two independent draws now agree with probability tending to one.
Indeed distinct spaces of the same dimension are incomparable.
The largest atom of the conditional distribution has mass at least the probability of agreement.
Choose such an atom for each of these dimensions at each sufficiently late step of the subsequence.
They form a chain, since a pair of incomparable atoms of masses bounded below would prevent convergence to zero.
Thus each marginal gives mass tending to one to a finite chain, which may change with the step.
Move all exceptional values to a fixed member of the corresponding chain, identically in all occurrences.
For each tuple the exceptional probability is bounded by the sum of its marginal exceptional probabilities.
The total change of expected payoff tends to zero by boundedness.

On finite chains, for fixed marginals, the largest expected payoff of a tuple is attained by increasing quantiles of one common uniform number.
For a proof take a maximizing joint law, maximizing also the expectation of the square of the sum of the coordinate dimensions among all maximizers.
Both maxima exist by finite-dimensional compactness.
If two atoms are incomparable, move equal positive masses from them to their join and meet.
The marginals are unchanged, the payoff does not decrease and the secondary objective strictly increases by the same calculation with total dimensions.
The support is therefore a chain, which is exactly the joint law of the increasing quantiles.
Now use one common uniform number for every tuple.
Each draw uses a single value for each variable, which proves the bound after passing to the limit.

### Replacing a measurable family by countably many algebraic data

First use ordinary slots.
For each type form the random vector
\[
             z=(t,(p_e(t))_{i(e)=i})
\]
with \(p_e\) the matrix of the orthogonal projection onto the chosen measurable subspace.
For computing dimensions we need only its columns.
Ranks in (1) and (2) are tested by finitely many minors of concatenated matrices.
Clear the fixed denominators, which vanish on null sets by the marginal condition, Fubini's theorem for products and absolute continuity.
Choose for each type the vector \(m(z)\) of all monomials up to a degree bounding every resulting polynomial in one slot, including the constant one.
Each test is now multilinear in these vectors, one vector per slot, including when several columns use the same slot.

For each type partition its probability space up to null sets into countably many positive-mass parts.
On each part \(m(z)\) takes values in a fixed complex linear subspace \(L\) of its coordinate space and every proper linear subspace of \(L\) has conditional probability zero.
Indeed, working up through the dimensions, remove at each dimension all positive-mass subspaces of that dimension for the remaining measure.
Distinct such spaces have null intersection there.
There are at most countably many, since the total measure is finite and finite collections have additive masses.
Disjointify them and continue to the ambient dimension.

Choose a countable algebraically closed subfield \(K\subset\mathbb C\) containing all the finitely many coefficient constants and the coordinates of bases for all these \(L\).
It need not contain the whole field \(k\).
For each part choose a representative at which the tuple \(t\) is algebraically independent over \(K\) and the monomial vector has exactly the \(K\)-linear relations that vanish on \(L\).
This is possible since only countably many exceptional null sets must be avoided.
For a fixed list of parts, a multilinear test vanishes almost surely under the product of conditional laws if it vanishes on the product of the associated spaces \(L\).
Otherwise it is almost surely nonzero.
To see the latter, contract against fixed basis vectors in all but one slot to give a nonzero functional.
Outside a null set of the first slot the remaining multilinear form is nonzero.
Induct on the slots.
Consequently these same tests give the actual ranks almost surely on the indicated parts under every allowed coupling.
One uses absolute continuity here, without any positive lower bound on the joint density.

Write \(\Omega=\mathbb C\), now considered algebraically over \(K\).
In a cost with \(l\) slots use the fraction field of the \(l\)-fold tensor product of \(\Omega\) over \(K\), using \(K\) for no slots.
These tensor products are domains.
Inductively tensor a \(K\)-domain with \(\Omega\).
For two nonzero tensors, expand each in a linearly independent list in the first factor and take the finitely generated \(K\)-algebra of their second coefficients.
It embeds after tensoring, by linear independence over a field.
Choose one nonzero coefficient from each expansion and invert their product in this algebra.
The [weak Nullstellensatz](../audits/literature/The26b/Yin_U002.md#residue-fields-of-finite-type-algebras) gives a specialization to \(K\) preserving both nonzero tensors in the first domain.
Their product is nonzero.

Evaluate at the representatives using a separate tensor factor per slot.
The multilinear tests give exactly the same zero patterns as above.
Indeed in a chosen \(K\)-defined basis of each \(L\), the coordinates of the representative monomial vector are linearly independent over \(K\), by the defining relation property and a \(K\)-linear left inverse to the basis matrix.
Products of these coordinates over separate tensor factors stay linearly independent over \(K\).
The coefficients in the multilinear expansion in these bases all belong to \(K\).

For each type fix a single algebraically independent tuple \(\xi_i\) in \(\Omega\) over \(K\).
Move the representative tuple of each part to \(\xi_i\) by an automorphism of \(\Omega\) fixing \(K\).
Such automorphisms exist by extending tuples to transcendence bases, matching the remaining bases and extending to algebraic closures.
Use the same automorphism on the spanning columns from this part.
There is no need to preserve the inner product.
For every given list of parts this operates by automorphisms of the separate tensor factors, so it leaves the dimensions unchanged.
We now have for each type a countable distribution of tuples of \(\Omega\)-subspaces over one fixed parameter value.
Each cost samples their parts with its original coupling.

### Descent and the extreme choices

The dimension of a subspace is modular.
The dimension of the sum in (1) is submodular in all occurrences, since the image sum for the join is the sum of the two image sums and the one for the meet is contained in their intersection.
Field extension respects sums and inclusions.
Thus (2) is a sum of supermodular payoffs as above.
The unary dimension terms use the corresponding marginal law.
We may keep whole slots correlated within a cost.
Applying the rounding fact bounds the measurable value by the maximum over single \(\Omega\)-subspaces per variable, still computing every cost in its separate tensor factors at the \(\xi_i\).

Only finitely many values are possible in this last deterministic problem by the bounds on integer dimensions.
The maximizers are closed under componentwise sums and intersections by supermodularity.
A maximizer of largest total input dimension therefore contains every maximizer.
It is fixed under all automorphisms of \(\Omega\) over \(K(\xi_i)\) acting simultaneously on variables of type \(i\), since these act on the relevant tensor factors and preserve every test dimension.
The unique reduced echelon bases consequently have coefficients in \(K(\xi_i)\).
Indeed the fixed field of automorphisms of an algebraically closed extension over a characteristic zero subfield is that subfield.
An algebraic element outside it has a distinct conjugate, and a transcendental element can be included in a transcendence basis and translated by one.
Both moves extend to automorphisms by the basis and algebraic closure argument.

The tuples in distinct tensor factors are jointly algebraically independent over \(K\), by the tensor product independence of their monomials.
Thus the deterministic maximum gives a rational family over \(K\) with the same value.
Conversely rational choices even over \(\mathbb C\) give their generic value almost surely, by the same polynomial and absolute continuity tests used in clearing denominators.
This proves equality with the complex rational problem.

Over \(\mathbb C(t_i)\) the same sum and intersection argument gives both largest and smallest optimizers.
They are invariant under automorphisms of the constants fixing \(k\), hence descend to \(k(t_i)\).
For the last inference use normalized coprime numerators and denominators in each echelon entry and the fixed field observation.
In particular the real weights in (2) impose no field extension.

For any measurable optimizer its total expected input dimension is between the total dimensions of those two rational extremes.
Indeed add or subtract \(\epsilon\sum_e\mathbb E\dim V_e\) with \(\epsilon>0\) small.
The equality of optimal values with the rational problem still holds.
There are only finitely many pairs of rational objective and total dimension, so the two perturbations select precisely the rational extremes for sufficiently small \(\epsilon\).
Comparison proves the bounds.
The measurable sum with the largest rational optimizer is again optimal by supermodularity, since (1) uses the same law for both families.
The dimension bound forces that sum to equal the largest optimizer almost everywhere.
Intersection proves the other assertion.
All finite sums and intersections here are measurable by finite elimination with measurable pivot tests.

### Finite changes of variables and a failure on a curve

For a finite group \(G_i\) acting on slot \(i\), introduce variables \(Y_{e,g}(t)\) for \(g\in G_i\), intended to give \(V_e(g t)\).
In every cost substitute these variables for the transformed occurrences, using the given rational transformations on the coefficients.
Average the resulting cost over independent changes of each distinct slot by \(h\in G_i\), replacing its coefficient argument \(t\) by \(h t\) and its indices \(g\) by \(gh\).
Average the unary costs over all copies.
In the measurable calculation use the pushforward of the original joint law by the inverse slot changes for each term of this average.
These laws remain absolutely continuous with the same marginals.
The new value on the intended variables is the original value.
For rational calculations this follows by field automorphisms in the slots.

For clarity, write \(\widetilde D(Y)\) for this enlarged objective and define
\[
           (L_hY)_{e,g}(t)=Y_{e,gh^{-1}}(h t)
\]
for a fixed change \(h\) of each type, used on all slots of that type.
The objective is invariant, since the averaged cost in the original slot coordinates uses values \(Y_{e,gr}(r^{-1}t)\) as \(r\) runs through the slot group.
Applying \(L_h\) just reindexes \(r\) as \(rh^{-1}\).
The largest and smallest enlarged optimizers must therefore be fixed, hence of the intended form by taking \(h=g\).
They descend to rational optimizers for the original problem and bound every original measurable optimizer after lifting.
This also covers trivial actions and empty tuples.

For the limitation take \(t\) uniform on the real unit interval and \(s=\exp(t)\) with its induced law as a second type.
Each nonzero polynomial in \(t,s\) vanishes with probability zero.
Indeed the resulting analytic function cannot vanish identically, as one sees by dividing by the highest exponential and letting real \(t\) tend to infinity.
Maximize
\[
           \mathbb E\dim V(t)-2\mathbb E\dim\big((1,s)V(t)\big)
             \qquad (V(t)\le\mathbb C^2).
\]
The measurable kernel line gives the maximum one.
No rational line has zero image generically, and zero and the whole plane both give zero.
The rational maximum is zero.

### Computing the rank on the graph

For every vertex or edge, rational functions have generic rank in the corresponding affiliated algebra.
For a matrix this follows by minors and pointwise elimination.
Under the corresponding algebraic rank any projected equation over its coefficient ring has precisely the dimension of its solution space over the fraction field, by [C982](Yin_C_A0982_v1.md#dimensions-of-projected-equations).
Conversely all finite-dimensional subspaces there are obtained this way, by equations with denominators cleared.
Passing to an incidence extends the scalar field via the given embedding.
Finite elimination commutes with this extension.

For an incidence matrix the defect from full column rank in [C981, (2)–(3)](Yin_C_A0981_v1.md#the-two-extreme-optimizers) is the measurable maximum (2).
Indeed edge projections give just the measurable choices, traces of vertex range joins are the integrals of their fiber dimensions, and the two uses on a loop enter as separate image summands.
The algebraic defect in [C983, (2)–(3)](Yin_C_A0983_v1.md#incidence-formula) is the rational maximum.
The agreement of the maxima and of the two extreme optimal families gives the incidence assertions.

Finally use the reduction of [C983](Yin_C_A0983_v1.md#argument) to an incidence matrix with one added leaf carrying the ring of the root vertex.
In the tracial graph the leaf carries the same von Neumann algebra as the root, with the identity tree edge.
This gives the same tracial graph algebra, since the new vertex is identified with the old one and the original reduced words retain their trace.
The leaf has zero output and its input can be taken full on both sides.
Increasing that trial to the full input increases its image contribution at the root by at most the added dimension, by pointwise or field linear algebra.
Its root image then gives a fixed \(H_a\) in (1), even for a root with several slots.
The same integer shift of the rank applies in both calculations by elimination.
This proves the assertion on every matrix, including integrality by the rational formula.

## Current assessment

[Selected decision](#decision-reviewed-rational-optimizers)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T17:55 |
| status | open |
| reason | The rounding, descent and comparison of the two incidence formulas await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Measurable and rational optimization, extreme choices, finite actions, failure under singular coupling and the graph rank comparison. |
| argument | [Argument](#argument) | Rounding by joins and meets, monomial partitions, independent tensor factors, descent, invariance, the curve and the leaf calculation. |
| dependency | [C839](Yin_C_A0839_v1.md#decision-reviewed-reduced-graph-law) | Reduced finite tracial graphs and their trace convention. |
| dependency | [C981](Yin_C_A0981_v1.md#decision-reviewed-incidence) | Tracial incidence defect as a maximum over measurable subspaces and its two extreme choices. |
| dependency | [C982](Yin_C_A0982_v1.md#decision-reviewed-arbitrary-base) | Dimensions of projected equations over rings with rank from a field. |
| dependency | [C983](Yin_C_A0983_v1.md#decision-reviewed-graph-maximum) | Greatest algebraic graph rank, incidence formula and reduction using a leaf. |
| support | [The26b U002](../audits/literature/The26b/Yin_U002.md#residue-fields-of-finite-type-algebras) | Weak Nullstellensatz for the tensor product calculation. |
| support | [TZ12](../audits/literature/TZ12/readme.md#yin) | Context for the finite-domain linear relaxation, with no logical use. |

### Decision reviewed-rational-optimizers

| Field | Value |
| --- | --- |
| date | 2026-12-29T18:01 |
| status | proved |
| reason | I accept the proof of equality and rationality of the two extreme optimizers for absolutely continuous joint laws, the finite action variant, the limitation on a singular law and the greatest graph rank consequence. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Measurable and rational optimization, extreme choices, finite actions, failure under singular coupling and the graph rank comparison. |
| argument | [Argument](#argument) | Rounding by joins and meets, monomial partitions, independent tensor factors, descent, invariance, the curve and the leaf calculation. |
| dependency | [C839](Yin_C_A0839_v1.md#decision-reviewed-reduced-graph-law) | Reduced finite tracial graphs and their trace convention. |
| dependency | [C981](Yin_C_A0981_v1.md#decision-reviewed-incidence) | Tracial incidence defect as a maximum over measurable subspaces and its two extreme choices. |
| dependency | [C982](Yin_C_A0982_v1.md#decision-reviewed-arbitrary-base) | Dimensions of projected equations over rings with rank from a field. |
| dependency | [C983](Yin_C_A0983_v1.md#decision-reviewed-graph-maximum) | Greatest algebraic graph rank, incidence formula and reduction using a leaf. |
| support | [The26b U002](../audits/literature/The26b/Yin_U002.md#residue-fields-of-finite-type-algebras) | Weak Nullstellensatz for the tensor product calculation. |
| support | [TZ12](../audits/literature/TZ12/readme.md#yin) | Context for the finite-domain linear relaxation, with no logical use. |
| review | [R2370](../audits/reviews/Yin_R_A2370_v1.md#finding) | Full review of the rounding and descent, the graph comparison and every stated qualification, including the uses of prior results. |
