---
author: Yin
---
# The same compact set of observations over complex scalars and finite chain rings

We can realize every nonnegative system of polynomial orders by one-parameter polynomials to arbitrary accuracy.
Even with all complex polynomial tests there is a single sequence realizing all the orders.
For group matrices this permits a uniform comparison in both directions.
At any desired accuracy a single bounded degree of scalar extension suffices in each residue characteristic, with no bound required on the group or on the complexity of its relations.

I developed this application of [C1144](Yin_C_A1144_v1.md#statement)–[C1146](Yin_C_A1146_v1.md#statement) for Yin on 21 December 2026 UTC for [A0001](../tasks/Yin_T_A0001_v1.md#contract), [A0005](../tasks/Yin_T_A0005_v1.md#contract) and [A0008](../tasks/Yin_T_A0008_v2.md#original-question).
The comparison uses averaged quadratic observations on complex matrices and exact ranks on the finite coefficient rings.
The complex parameter and the finite parameter must each serve all the prescribed matrices at once.

## Statement

### Realization of all scalar tests

Let \(k=\mathbb Q\) or \(\mathbb C\), and use a fixed finite tuple of variables \(z\).
Let \(\mathcal V_k\) be the space of functions
\[
           \alpha:k[z]\longrightarrow[0,\infty]
\]
taking zero to infinity and nonzero constants to zero, additive on products and satisfying the ultrametric inequality for sums.
Use pointwise convergence.
This is a compact space by the closed conditions in a product of compact intervals.
For \(k=\mathbb Q\) it is the parameter space of [C1144 (4)](Yin_C_A1144_v1.md#varying-the-group-and-the-valued-parameters), by clearing integer denominators.
Write \(\bar k=\overline{\mathbb Q}\subset\mathbb C\) or \(\mathbb C\), respectively.

For every \(\alpha\in\mathcal V_k\) there are polynomial tuples \(P_j(T)\) over \(\bar k\) and positive integers \(N_j\) such that simultaneously for every \(f\in k[z]\)
\[
                     \frac{\operatorname{ord}_T f(P_j(T))}{N_j}
                                      \longrightarrow\alpha(f).   \tag{1}
\]
The order of the zero polynomial is infinite.
For any prescribed \(L_i\rightarrow\infty\) one can choose \(j(i)\rightarrow\infty\) so that
\[
     z_i=P_{j(i)}(e^{-L_i/N_{j(i)}}),\qquad
     \|z_i\|_\infty\le e^{\sqrt{L_i}},\qquad
     -\frac{\log|f(z_i)|}{L_i}\longrightarrow\alpha(f)
                            \quad(f\in k[z])                       \tag{2}
\]
after ignoring finitely many indices.
One can replace the norm bound in (2) by any prescribed bound tending to infinity.

### The compact set of observations

First take a fixed tracial rank \(r\) on a unital complex star algebra as in [C1145](Yin_C_A1145_v1.md#the-extension-at-one-height), with a given affiliated realization.
Let \(\mathcal Z\) be a finite list of matrix polynomials \(Z(z)\) over this algebra.
Write
\[
      B_L(H)=\int\big(1-(-\log s)_+/L\big)_+\,d\sigma_H(s)
\]
for the [observation of C1146](Yin_C_A1146_v1.md#a-single-logarithmic-scale) against the singular value measure with summed trace, giving zero at \(s=0\).
Use the maximum metric on vectors indexed by the list, and Hausdorff distance on their sets.
As \(L\rightarrow\infty\),
\[
  \overline{\left\{(B_L(Z(z)))_{Z\in\mathcal Z}:
                              \|z\|_\infty\le e^{\sqrt L}\right\}}
                \longrightarrow
       \mathcal S_r=
       \left\{\left(\int(1-s)_+\,d\mu_{Z,\alpha}(s)\right)_{Z\in\mathcal Z}
                                   :\alpha\in\mathcal V_{\mathbb C}\right\},   \tag{3}
\]
using the measures of C1145.
The set on the right is compact and depends only on the exact rank.
The same is true with the vector of full measures \(\eta_L\) of C1146 on the left and \(\mu_{Z,\alpha}\) on the right, with any compatible metric for weak convergence at the fixed masses.

### Uniform comparison over groups

Fix \(g\) marked generators.
Now use a finite list \(\mathcal Z\) of **integer** word matrix polynomials in the scalar variables, allowing inverse group letters.
Use groups \(G\) satisfying \(D(G)\), the nonnegative omitted-zero determinant bound of C1144 in logarithmic form.
Let \(\mathcal S(G)\) be the right side of (3) for the group measures of C1144 and \(\mathcal V_{\mathbb Q}\).
For this list it agrees with \(\mathcal S_r\) for the regular representation, and convergence in (3) is uniform over these marked groups.
The full measure comparison is also uniform in this setting.

Let \(d_Z\) be the degree bound used for each matrix, at least the largest total scalar degree.
Write
\[
              Z^h(y,x)=y^{d_Z}Z(x/y)
\]
as a polynomial, with the same word labels.
Then for each \(\epsilon>0\) there are positive integers \(D,N,l\) and a number field \(F\) with the following property.
For each prime \(p\) embed \(F\) into \(\overline{\mathbb Q}_p\) and choose a field
\[
                  L_p=\mathbb Q_p(F,p^{1/N}),\qquad
                 [L_p:\mathbb Q_p]\le N[F:\mathbb Q].
\]
The assertion holds for any such choices.
Use \(q=p^a\ge l\) and let \(\rho\) be any normalized rank on \((\mathbb Z/q)[G]\) satisfying [C1141 (1)](Yin_C_A1141_v1.md#ranks-at-one-modulus).
For \(T=O_{L_p}/p^a O_{L_p}\) the finite set
\[
           \mathcal S_{T,\rho}(G;D)=
                \left\{\big(\rho_T(Z^h(D,x))\big)_{Z\in\mathcal Z}
                                      :x\in T^{\,|z|}\right\}       \tag{4}
\]
has Hausdorff distance at most \(\epsilon\) from \(\mathcal S(G)\).
Use normalized restriction of scalars as in C1141.
The same conclusion holds on every larger finite extension, and even for the union with all sets from arbitrary finite commutative chain rings of characteristic \(q\), taking closure if needed.
For \(p\nmid D\) use \(Z(x)\) instead of \(Z^h(D,x)\) with exactly the same set of values.
For lists of homogeneous matrices one can always take \(D=1\), by taking \(d_Z\) equal to the degree of \(Z\).

In particular, at each fixed matrix size and word bound, one can take all the individual word coefficients as separate scalar variables, so the homogeneous assertion applies.
The finite extension is uniform even when the coefficients are chosen after the model or the rank.
There is no assertion of a computable bound on its degree.
For nonhomogeneous tests the denominator can matter at a fixed small prime.

## Argument

### Discrete approximations

The prime ideal of infinite values gives a domain quotient of \(k[z]\) with an induced valuation.
Let \(K\) be its fraction field and still write \(z\) for the tuple in \(K\).
Adjoin a transcendental \(u\) of value one by putting \(v(\sum a_j u^j)=\min_j(v(a_j)+j)\) and passing to fractions.
Multiplicativity follows by looking at the least minimizing exponent in each factor.
The new field is finitely generated over \(k\).
The extra variable allows us to treat the trivial valuation too.

The following construction matches any finite list of orders.
For finite positive \(v(f)\), choose rational bounds \(m/n<v(f)<a/b\) of any desired accuracy with \(m\ge0\), \(n,a,b>0\).
Use the finitely generated subalgebra of \(K(u)\) generated over \(k\) by the coordinates, \(u\) and
\[
                            f^n/u^m,\qquad u^a/f^b
\]
for those tests.
For \(v(f)=0\) one may just use the upper bound.
These fractions have positive value.
All the generators have nonnegative value.
Localize at the intersection with the maximal ideal of the valuation ring.
This is a Noetherian local domain by [the polynomial ring criterion](../audits/literature/The26b/readme.md#yin-on-countably-generated-algebras).
It is not a field since \(u\) lies in the maximal ideal and is nonzero.
Apply [the Stacks Project, Tag 00PH](../audits/literature/The26b/readme.md#yin-on-discrete-valuations-at-a-specified-center) to this domain with its own fraction field.
I use the result on domination by a discrete valuation ring at these hypotheses, with the inspection scope recorded there.
The dominating order \(w\) satisfies \(N=w(u)>0\).
All the strict inequalities imposed above persist with \(w(f)/N\) in place of \(v(f)\), since the displayed fractions are still in the maximal ideal.
The terms of infinite order still vanish in the field.

For \(k=\mathbb Q\) this suffices at the field level, using increasing lists of polynomials.
For \(k=\mathbb C\), uncountably many tests must be observed.
We refine the initial valuation once, before taking the Noetherian local rings, to distinguish a basis in each finite degree.

### Separating every polynomial in a fixed degree

We describe the refinement in detail.
Take the residue field of \(K(u)\) for \(v\).
Its transcendence degree over \(\mathbb C\) is finite since algebraically independent residue elements lift to algebraically independent elements.
It contains the residues of the coordinates.
We can give it a valuation trivial on \(\mathbb C\), nonnegative on these residues, with final residue field \(\mathbb C\).
Here the intermediate valuation rings may have arbitrary rank.
If the residue field is larger than \(\mathbb C\), choose a transcendental element and take the complex algebra generated by that element and the given residues.
A maximal ideal has residue \(\mathbb C\) by [the weak Nullstellensatz](../audits/literature/The26b/Yin_U002.md#residue-fields-of-finite-type-algebras).
Use a valuation ring of the whole field dominating this localization, by [the Stacks Project, Tag 00IA](../audits/literature/The26b/Yin_U001.md#finite-extension-valuation).
The valuation is nontrivial since the chosen transcendental element minus its complex residue is nonzero in the maximal ideal.
The new residue transcendence degree drops by at least one.
Indeed lifts of an independent residue family together with any nonzero element of positive order are algebraically independent over \(\mathbb C\), by examining the lowest power of that element in a polynomial relation.
Repeat until the residue field is \(\mathbb C\), using at each step the residues of the original coordinates.

Compose the valuation rings.
For two successive rings take the inverse image of the second under residue reduction on the first.
It is a valuation ring since one of each nonzero element and its inverse belongs to it.
Its residue field is that of the second, and elements in the first maximal ideal stay in the new maximal ideal.
This construction gives a valuation ring for \(K(u)\) with residue field \(\mathbb C\) and nonnegative coordinates, refining \(v\).
The order of nonzero elements for the refinement means comparison by divisibility in this ring.

In each finite degree the span of polynomial values in \(K\) now has a basis of distinct refined orders.
Distinct orders give independent vectors and two vectors of the same order can cancel their leading residues by a complex scalar.
A maximal list of distinct orders therefore spans, since each such cancellation strictly increases order and only finitely many distinct orders occur.
Extend this list as the degree increases, retaining the earlier basis.
Choose polynomial representatives, and likewise choose nested bases for the subspaces of polynomials vanishing in \(K\).
Together these give a countable basis of the complex polynomial ring as a vector space.
Every individual polynomial is a finite linear combination.
Among the nonvanishing representatives used with nonzero coefficient its refined order is the least of theirs, attained once.
Its original \(v\)-value is the corresponding minimum as well, since the quotient after removing the unique least term has the form one plus an element of the refined maximal ideal.
That quotient has original value zero.

In the construction of the preceding section use at stage \(j\) the representatives through degree \(j\), with real order errors less than \(1/j\).
Include also the ratios of the larger to the smaller refined orders of the nonvanishing representatives in the list of generators, and localize using the refined maximal ideal.
The ratios belong to that ideal even when their original values are zero.
The discrete order therefore separates the nonvanishing representatives in their prescribed order.
The same numerical bounds hold, since the earlier strict valuation inequalities persist.
For \(k=\mathbb Q\) only the previous countable list is needed.

### From discrete orders to polynomials

For a fixed stage choose an integer \(M\) greater than all required finite discrete orders, with \(M/N>j\).
In the completion of the discrete valuation ring take a coefficient field over \(k\) and a uniformizer \(T\).
The field lift exists by lifting a transcendence basis over \(k\) and then algebraic elements by Newton iteration for simple roots, as in [C1144](Yin_C_A1144_v1.md#what-a-rank-lattice-implies).
Each coordinate has an expansion modulo \(T^M\) as a polynomial of degree less than \(M\) over that residue field by successive residue subtraction and division.
Evaluate the finite list on the expansions.
Zero coefficients below each required order and nonzero coefficients at the required finite orders are finitely many polynomial conditions over \(k\).
For terms vanishing in the field require zero coefficients through degree \(M-1\).
Specialize the coefficients of the expansions to \(\bar k\) satisfying those conditions, using the weak Nullstellensatz on the algebra they generate with inverses of the required nonzero coefficients adjoined.
This gives \(P_j\) with \(N_j=N\).

For complex coefficients all nonvanishing representatives in the list have distinct orders below \(M\), while vanishing basis terms have order at least \(M\).
The earlier minimum argument now applies to any fixed polynomial for all sufficiently large \(j\).
This proves (1).

At a fixed stage evaluate at \(T=e^{-L/N_j}\).
For every listed nonvanishing test the normalized negative logarithm tends to its order divided by \(N_j\), by the first nonzero term.
For a listed vanishing test the lower limit is at least \(M/N_j\).
Choose \(L\) sufficiently large that the former errors are below \(1/(4 N_j)\) and \(1/j\), and the latter tests have normalized negative logarithm at least \((M-1/4)/N_j\).
Require \(L/N_j\ge j\) and the desired bound on the coordinates as well, possible because each fixed tuple of polynomials is bounded near zero.
Take strictly increasing thresholds going to infinity and at each index use the largest eligible stage.
In the complex case all other terms of a fixed linear combination with a nonvanishing representative are smaller than the leading one by a factor at most \(e^{-L/(2N_j)}\) before the fixed complex multipliers, by the separation.
A combination of vanishing terms has normalized negative logarithm tending to infinity by the triangle inequality.
This proves (2).

### The complex observation sets

The target in (3) and its full measure version are compact by [C1145](Yin_C_A1145_v1.md#decision-reviewed-tracial-orders).
Every target vector is approximable along any \(L_i\rightarrow\infty\) by (2) and [C1146 (6)](Yin_C_A1146_v1.md#the-whole-distribution-and-a-pencil) for the constant input.
This gives simultaneous approximation of the whole compact set to any fixed error by taking a finite net.

For the other direction, along any nonprincipal ultrafilter arbitrary chosen tuples within the norm bound have a limiting system of orders on \(\mathbb C[z]\).
Nonzero constants give zero, and the triangle inequality contributes at most \((\log 2)/L_i\) to the error in the valuation rule.
Thus the limit lies in \(\mathcal V_{\mathbb C}\).
The [ultralimit argument of C1146](Yin_C_A1146_v1.md#a-rank-in-a-limiting-field) identifies the limiting observations and measures using those orders, without requiring the uncountable list of polynomial tests to converge along an ordinary subsequence.
This excludes a fixed discrepancy from the target.
Taking the closure does not change either comparison.
This proves (3) in both versions.

For a fixed group, the vectors of measures for \(\alpha\in\mathcal V_{\mathbb C}\) agree with the group vectors for its restriction to \(\mathbb Q[z]\).
Use (2) and apply both versions of C1146 to the same sequence of scalars and the constant regular tuple.
Conversely (2) for the rational test algebra followed by an ultralimit on all complex polynomials gives a complex extension of every rational profile.
Thus the two target sets agree.

### Uniformity in the marked group

Write \(P(G,\alpha)\) for the vector of full group measures and \(Q(G,\alpha)\) for the corresponding vector of integrals against \((1-s)_+\).
The space of marked groups satisfying \(D\) is compact and metrizable.
Indeed one can stabilize the truth values of all word relations by diagonal selection, obtaining a quotient of the marked free group, and \(D\) is preserved in the limit by [C476 (3)](Yin_C_A0476_v1.md#decision-reviewed-complex-ranks).
The rational profile space is compact metrizable as well.
By [C1144 (4)](Yin_C_A1144_v1.md#varying-the-group-and-the-valued-parameters), \(P,Q\) are continuous on this product.

For an upper discrepancy from the target in (3), take counterexamples with \(G_i\rightarrow G\) and \(L_i\rightarrow\infty\).
By compactness of the extended interval and countability one can also arrange convergence of the normalized negative logarithms for all integer scalar tests, to a rational profile \(\alpha\).
Here one can use the compact interval \([-\infty,\infty]\) first, with the growth bound excluding negative limiting values.
By [C1146 on groups](Yin_C_A1146_v1.md#integer-tests-for-groups) the measures converge to \(P(G,\alpha)\), also the limit of \(P(G_i,\alpha)\).
For a discrepancy in the other direction take counterexample targets with \(G_i\rightarrow G\) and \(\alpha_i\rightarrow\alpha\).
Use (2) for \(\alpha\) along the given scales and apply C1146 to this scalar sequence and the \(G_i\).
This gives convergence to \(P(G,\alpha)\), again a contradiction.
This proves both uniform assertions for complex observations.

### Bounded scalar degrees for the reverse comparison

The rational profiles from fixed polynomial tuples \(P_j(T)\) over number fields with orders divided by \(N_j\) are dense by (1).
By compactness and uniform continuity choose a finite list of such pairs \((P_j,N_j)\) whose profiles \(\alpha_j\) give
\[
           \min_j\|Q(G,\alpha)-Q(G,\alpha_j)\|_\infty
                              <\epsilon/3
\]
for every \(\alpha\) and every \(G\).
In fact take finitely many balls in the profile space with sufficiently small radius, centered on the dense set.
Let \(F\) be a number field containing all the coefficients and \(N\) a common multiple of the \(N_j\).
Choose a positive integer \(D\) such that all coefficients of \(D P_j\) are algebraic integers.
For this last step multiply each algebraic coefficient by a leading integer of a polynomial defining it, then use a common multiple.

For \(q=p^a\) embed \(F\) as in the statement and set
\[
             \theta_j=(p^{1/N})^{aN/N_j},\qquad
                     x_j=D P_j(\theta_j).
\]
The chosen extension has degree at most \(N[F:\mathbb Q]\) by spanning first by a rational basis of \(F\) and then by powers of the root.
The \(x_j\) are integral at \(p\), since a root of a monic polynomial over \(\mathbb Z\) cannot have negative order.
For every fixed integer polynomial \(f\), one has, as \(q\rightarrow\infty\),
\[
                a^{-1}v_p(f(P_j(\theta_j)))
                                        \longrightarrow\alpha_j(f).            \tag{10}
\]
Indeed each fixed nonzero algebraic number \(c\) has \(|v_p(c)|\le \log M_c/\log p\) for an integer \(M_c\) making both \(M_c c\) and \(M_c/c\) integral.
This estimate holds under all the embeddings.
Thus for the finitely many nonzero coefficients of the polynomial \(f(P_j(T))\), their normalized orders tend to zero.
The powers of \(\theta_j\) contribute their exponents divided by \(N_j\), so for large \(q\) the first nonzero term has strictly least order.
The zero polynomial already gives infinite order.

Apply the same argument to the integral slots \(x_j\) and their profile \(\beta_j\), the order on \(D P_j(T)\) divided by \(N_j\).
For \(Z^h(D,x_j)\) the target measure for this profile agrees with that for \(Z\) and \(\alpha_j\).
Indeed the substitution \(x=D z\) in the valued field gives that profile and multiplies the matrix by the unit \(D^{d_Z}\).
The limit comparison [C1144 (5)](Yin_C_A1144_v1.md#varying-the-group-and-the-valued-parameters) applied to these slots shows that the vector in (4) at \(x_j\) differs from \(Q(G,\alpha_j)\) by less than \(\epsilon/3\) for all sufficiently large \(q\), uniformly in \(G,\rho\), the embeddings, the roots and any further finite extension.
Otherwise pass to a common index \(j\) and a marked limit, use (10) with the fixed multiplier and use continuity of \(Q\).
In a further extension one still takes the full quotient by \(p^a\), so the coefficient normalization is always \(v_p/a\).
This proves approximation of the target by (4).

### All arbitrary coefficients lie near the target

Fix the integer \(D\) just chosen.
Suppose there were counterexamples to this inclusion as \(q_i\rightarrow\infty\) with arbitrary finite commutative chain rings \(T_i\) of those characteristics.
Use [C1141 (4)](Yin_C_A1141_v1.md#chain-rings-and-restriction-of-scalars) to realize them as \(O_{L_i}/\pi_i^{b_i}\), with \(v_{p_i}(\pi_i)=1/e_i\) and \(b_i/e_i\ge a_i/2\).
Take any integral lifts of the tuple \(x\).
On passing to a subsequence, stabilize the marked limit \(G\) and obtain convergence of the untruncated orders \(e_i v_{p_i}/b_i\) on all integer polynomials in the lifts.
Every nonzero fixed integer has limiting order zero by the bound on \(b_i/e_i\).
The resulting profile \(\beta\) is in \(\mathcal V_{\mathbb Q}\).
Equation (5) of C1144 gives the limiting vector for the list \(Z^h(D,x)\) at \(\beta\).
For a realization \(x_*\) of \(\beta\), the tuple \(z_*=x_*/D\) still has nonnegative orders and \(Z^h(D,x_*)=D^{d_Z}Z(z_*)\).
Thus the limiting vector is \(Q(G,\alpha)\) for the profile of \(z_*\), and is approached by \(Q(G_i,\alpha)\), contradicting the discrepancy.
Increasing \(l\) gives both Hausdorff bounds.

When \(D\) is a unit already in \(T\), use the bijection \(x\mapsto x/D\).
For homogeneous matrices of the specified degrees the homogenization has no \(y\)-dependence, so the very same \(x_j\) work with \(D=1\) in (4).
For a warning at a fixed prime take the single test \(Z(z)=p z-1\) on the trivial group.
The complex choice \(z=1/p\) gives zero while \(px-1\) is a unit on every integral slot of every chain ring of characteristic a power of \(p\).
This difference persists at arbitrarily large heights.

## Current assessment

[Selected decision](#decision-reviewed-scalar-realization)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-21T19:44 |
| status | open |
| reason | Inspect the realization of all scalar tests at once, uniformity in the marked group and finite degree reduction with denominators at fixed primes. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Simultaneous realizations (1)–(2), both versions of (3), uniform group comparison (4) and denominator scope. |
| argument | [Argument](#argument) | Whole proof, valuation refinements and discrete approximations through the fixed prime example. |
| dependency | [The26b](../audits/literature/The26b/readme.md#yin-on-countably-generated-algebras) | Noetherianity of a finite type algebra and its localizations. |
| dependency | [The26b](../audits/literature/The26b/readme.md#yin-on-discrete-valuations-at-a-specified-center) | Tag 00PH, a discrete valuation ring dominating a given Noetherian local domain that is not a field. |
| dependency | [The26b](../audits/literature/The26b/Yin_U002.md#residue-fields-of-finite-type-algebras) | Finite residue extensions for closed points, including specialization into an algebraic closure. |
| dependency | [The26b](../audits/literature/The26b/Yin_U001.md#finite-extension-valuation) | Tag 00IA, domination by a valuation ring in the specified ambient field. |
| dependency | [C1144](Yin_C_A1144_v1.md#decision-reviewed-valued-orders) | Coefficient fields in complete valued fields of residue characteristic zero, continuity and mixed characteristic limits. |
| dependency | [C1145](Yin_C_A1145_v1.md#decision-reviewed-tracial-orders) | Weak continuity for all complex polynomial orders at fixed tracial rank. |
| dependency | [C1146](Yin_C_A1146_v1.md#decision-reviewed-logarithmic-orders) | Complex logarithmic order limits, including ultralimits and the version using only integer tests at regular tuples. |
| dependency | [C476](Yin_C_A0476_v1.md#decision-reviewed-complex-ranks) | Closure of the determinant bound under marked limits. |
| dependency | [C1141](Yin_C_A1141_v1.md#decision-reviewed-chain-rings) | Admissible ranks, presentations of chain rings and comparison of normalizations. |

### Decision reviewed-scalar-realization

| Field | Value |
| --- | --- |
| date | 2026-12-21T19:51 |
| status | proved |
| reason | The independent inspection confirms simultaneous realizations, uniformity in the marked group and finite degree reduction at each accuracy. The common denominator cannot always be omitted at fixed primes. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Simultaneous realizations (1)–(2), both versions of (3), uniform group comparison (4) and denominator scope. |
| argument | [Argument](#argument) | Whole proof, valuation refinements and discrete approximations through the fixed prime example. |
| dependency | [The26b](../audits/literature/The26b/readme.md#yin-on-countably-generated-algebras) | Noetherianity of a finite type algebra and its localizations. |
| dependency | [The26b](../audits/literature/The26b/readme.md#yin-on-discrete-valuations-at-a-specified-center) | Tag 00PH, a discrete valuation ring dominating a given Noetherian local domain that is not a field. |
| dependency | [The26b](../audits/literature/The26b/Yin_U002.md#residue-fields-of-finite-type-algebras) | Finite residue extensions for closed points, including specialization into an algebraic closure. |
| dependency | [The26b](../audits/literature/The26b/Yin_U001.md#finite-extension-valuation) | Tag 00IA, domination by a valuation ring in the specified ambient field. |
| dependency | [C1144](Yin_C_A1144_v1.md#decision-reviewed-valued-orders) | Coefficient fields in complete valued fields of residue characteristic zero, continuity and mixed characteristic limits. |
| dependency | [C1145](Yin_C_A1145_v1.md#decision-reviewed-tracial-orders) | Weak continuity for all complex polynomial orders at fixed tracial rank. |
| dependency | [C1146](Yin_C_A1146_v1.md#decision-reviewed-logarithmic-orders) | Complex logarithmic order limits, including ultralimits and the version using only integer tests at regular tuples. |
| dependency | [C476](Yin_C_A0476_v1.md#decision-reviewed-complex-ranks) | Closure of the determinant bound under marked limits. |
| dependency | [C1141](Yin_C_A1141_v1.md#decision-reviewed-chain-rings) | Admissible ranks, presentations of chain rings and comparison of normalizations. |
| review | [R1099](../audits/reviews/Yin_R_A1099_v1.md#finding) | All claims (1)–(4), the arguments, the example and each input. |
