---
author: Yin
---
# A finite list of polynomial orders for the whole measure

The [degree bound of C1150](Yin_C_A1150_v1.md#when-a-degree-bound-suffices) allows every coefficient vector in a finite-dimensional polynomial space.
For a tracial rank with a common denominator we can choose just finitely many vectors in advance.
The same tests work at every scalar parameter, even where an intermediate denominator vanishes.
The relevant condition on a rank-closed regular algebra is that it be semisimple Artinian.
Its simple factors can have incommensurable trace weights.

For groups with the integral determinant bound the tests can have integer coefficients.
With the denominator fixed, one finite list works for all the marked groups in question.
Only finitely many word relations enter the answer.
This applies the [spectrum of finite systems](Yin_C_A1078_v1.md#definition) to the rank hypotheses of [A0001](../tasks/Yin_T_A0001_v1.md#contract) and [A0005](../tasks/Yin_T_A0005_v1.md#contract) and the comparison with finite rings in [A0008](../tasks/Yin_T_A0008_v2.md#original-question).

## Statement

### Complex coefficients

Use a unital complex star algebra \(R\) with a unital star representation by affiliated operators in a finite von Neumann algebra with a faithful normal tracial state, allowing a kernel of the representation.
Write \(r\) for the trace rank, summed on matrix diagonals, and \(E\) for the rank closure of the star-regular closure of the image.
Take an \(m\)-by-\(n\) matrix polynomial \(Z(z)\) over \(R\) in a finite tuple of commuting scalar variables, with \(m,n\ge1\).
Use the [measure of orders](Yin_C_A1145_v1.md#a-measure-from-the-ranks) \(\mu_{Z,\alpha}\) of mass \(n\) on \([0,\infty]\) for a nonnegative real semivaluation \(\alpha\) of \(\mathbb C[z]\), allowing infinite values and trivial on nonzero constants.

Suppose that \(E\) is a finite product of matrix rings over division rings.
This holds in particular if all matrix ranks on \(R\) belong to \(h^{-1}\mathbb Z\) for a positive integer \(h\).
There is a finite list \(\mathcal P\subset\mathbb C[z]\) depending on the rank and the matrix, with the following rule valid for every \(\alpha\).

* Test \(\alpha(P)=\infty\) and compare \(\alpha(P)\le\alpha(Q)\) for members of the list.
* For each outcome give a fixed finite sum of point masses with fixed weights.
  Each location is either infinity or
  \[
                          \alpha(P)-\alpha(Q)                      \tag{1}
  \]
  with both values finite and \(P,Q\in\mathcal P\).

One may take the weights to be ranks of primitive idempotents of \(E\).
In the lattice case one may use \(nh\) weights of \(1/h\).
The statement concerns existence of a finite table and gives no effective bound on the list or its degrees.

Conversely, take \(R=E\) with its given inclusion in the affiliated algebra.
If the measures for each \(a-z\), \(a\in E\), are determined by finitely many polynomial orders depending on \(a\), then \(E\) has the stated product structure.
Here one variable suffices and there is no restriction on the rule for reading the finitely many values.

### Integer coefficients and finitely many word relations

Fix \(g,h\ge1\) and let \(\mathcal G_{g,h}\) consist of groups on \(g\) marked generators satisfying both of the following conditions.

* The group satisfies \(D(G)\), meaning that the omitted-zero logarithmic Fuglede–Kadison determinant is nonnegative on every square integral group matrix.
* All complex group matrix ranks in the regular representation, with summed trace, belong to \(h^{-1}\mathbb Z\).

Let \(Z(z)\) be a fixed integer word matrix polynomial, allowing inverse letters.
Use the [group measure of C1144](Yin_C_A1144_v1.md#varying-the-group-and-the-valued-parameters) for a semivaluation on \(\mathbb Z[z]\) trivial on nonzero integers, equivalently one on \(\mathbb Q[z]\).
One can choose a **single finite list** \(\mathcal P\subset\mathbb Z[z]\) and a **single finite set of words** \(\mathcal W\) for this class.
The same rule applies, with \(nh\) weights of \(1/h\) and the additional tests \(w=_G1\) for \(w\in\mathcal W\).
In both statements the resulting measure depends continuously on the attainable vectors of listed values and relation bits, with weak convergence of measures.

For example, consider the comparison of logarithmic singular values and finite chain rings in [C1146 (8)](Yin_C_A1146_v1.md#integer-tests-for-groups).
Take any \(G_i,H_i\in\mathcal G_{g,h}\) agreeing on \(\mathcal W\) eventually.
Use the regular tuples of \(G_i\), scales \(L_i\rightarrow\infty\) and complex scalars \(z_i\) with \(\log(1+\|z_i\|)=o(L_i)\).
For \(H_i\) use the rings \(T_i=O_{K_i}/\pi_i^{b_i}\), ranks \((\rho_i)_{T_i}\), integral scalar lifts \(y_i\) and hypotheses of [C1144 (5)](Yin_C_A1144_v1.md#varying-the-group-and-the-valued-parameters) on the rings and ranks.
Thus \(K_i/\mathbb Q_{p_i}\) has ramification index \(e_i\), the characteristics \(p_i^{a_i}\rightarrow\infty\) and \(1/2\le b_i/(e_i a_i)\le1\).
Suppose only that for each \(P\in\mathcal P\) the two numbers
\[
           -L_i^{-1}\log|P(z_i)|,\qquad
                   (e_i/b_i)v_{p_i}(P(y_i))
\]
approach each other in the compact extended real line.
Use the orders before truncation.
Then with \(B_L(A)=\int (1-(-\log s)_+/L)_+\,d\sigma_A(s)\) for the summed singular value measure, giving zero at \(s=0\),
\[
 B_{L_i}\big(Z_{G_i}(z_i)\big)
      -(\rho_i)_{T_i}\big(Z_{H_i}(y_i\bmod\pi_i^{b_i})\big)
                           \longrightarrow0.                       \tag{2}
\]
Neither convergence of the two groups to the same group nor convergence of the listed orders is required.

## Argument

### Fractions with a valuation

Write
\[
         E=\prod_j M_{d_j}(D_j),\qquad
         r(X)=\sum_j w_j\operatorname{rk}_{D_j}(X_j),
                         \qquad \sum_j d_jw_j=1.
\]
Here \(X_j\) is the expanded matrix on block \(j\), and \(w_j>0\) is the rank of one diagonal unit there.
The formula follows by ordinary invertible changes over the division rings and equivalence of the diagonal units.
In the lattice case the ranks on \(E\) still belong to that lattice by [C1145](Yin_C_A1145_v1.md#compatibility-and-the-endpoints).
The [splitting argument of C1144](Yin_C_A1144_v1.md#what-a-rank-lattice-implies) then gives the decomposition with \(hw_j\) integral.
Indeed each nonminimal nonzero summand of the regular module splits further by regularity, and the rank bound allows at most \(h\) nonzero summands.
Taking endomorphisms of a finite direct sum of simple modules gives the displayed product.

For an algebraically closed field \(F\), a division algebra \(D\) over \(F\) and a field extension \(L/F\), use
\[
                      D_L=\operatorname{Frac}(D\otimes_F L).
\]
The [domain and Ore argument of C783](Yin_C_A0783_v1.md#traces-and-scalar-specializations) applies to these fields.
Indeed a proposed zero product of nonzero tensors uses just finitely many scalar coefficients, which one can specialize to \(F\) keeping one coefficient per factor nonzero in an \(F\)-basis of \(D\).
For common multiples, the spans over \(D\) of monomials through degree \(s\) in the finitely many scalars grow at most polynomially.
At a step with growth factor less than two the two multiplication maps into the next span have overlapping nonzero images.
One can use either side since these scalars commute with \(D\).

If \(L\) carries a real valuation trivial on \(F\), assign
\[
         v_D\left(\sum_a u_a\otimes c_a\right)
                    =\min_a v(c_a)                                \tag{3}
\]
for \(F\)-independent \(u_a\in D\).
The rule is basis independent by the valuation inequality and applies also with value infinity at zero.
It is multiplicative in additive notation.
Divide each nonzero tensor by one scalar attaining its minimum.
Their reductions are nonzero and multiply in the domain \(D\otimes_F k\) for the residue field \(k\) of \(L\).
Thus the valuation extends by differences to \(D_L\), using common right denominators for equality and addition of fractions and common multiples for their products.

### Identifying the rank at every height

Use (3) with \(F=\mathbb C\), \(D=D_j\) and \(L=K\) realizing \(\alpha\) at \(z_*\) as in [C1145](Yin_C_A1145_v1.md#the-extension-at-one-height).
Write \(O\) for its valuation ring and \(A_t=O/\{v\ge t\}\) for \(t>0\).
Choose a section of \(k\) over \(\mathbb C\).
There is a homomorphism
\[
          \{x\in D_K:v_D(x)\ge0\}\longrightarrow D_k\otimes_k A_t  \tag{4}
\]
extending the natural map on \(D\otimes_{\mathbb C}O\).
In fact every tensor of order zero maps to a unit.
Its reduction is a nonzero element of \(D_k\), and the difference from the lift belongs to the ideal generated by finitely many positive-order scalars.
That ideal is nilpotent at height \(t\).

Write an integral fraction as \(a b^{-1}\) and scale the two tensors by the same scalar so \(v_D(b)=0\), \(v_D(a)\ge0\).
Send it to the quotient of their images.
A common right denominator for two such fractions can also be scaled to order zero, making both right multipliers have order zero.
This proves independence and additivity.
For multiplication by \(c d^{-1}\), \(v_D(d)=0\), \(c\ne0\), write \(c u=b x\) with \(u\) scaled to order zero, so \(v_D(x)=v_D(c)\ge0\).
The product is \(a x(d u)^{-1}\) and the images satisfy the same formula.
This proves (4).

Take \(J=\prod_j M_{d_j}((D_j)_k)\) with the same weights \(w_j\) on division-ring ranks.
By [C1136 (1) and (4)](Yin_C_A1136_v1.md#disjoint-intervals-in-the-valuation) its rank extends to \(J\otimes_k A_t\) with scalar values \((1-v(c)/t)_+\), multiplying the rank of each idempotent over \(J\) by this factor for its scalar multiple.
Use the valuation divided by \(t\).
The pullback to \(E\otimes_{\mathbb C} A_t\) agrees with \(r\) on \(E\) and satisfies the central tests of [C1145 (2)](Yin_C_A1145_v1.md#the-extension-at-one-height) on the section.
Indeed a sum of central coefficients against independent scalars in \(k\) is a scalar matrix in each block, with entry nonzero in \((D_j)_k\) precisely when some coefficient on the block is nonzero.
It therefore has rank equal to the joint support rank.
By uniqueness and restriction in C1145 we have obtained exactly the prescribed rank for \(R\).

In each expanded block of \(Z(z_*)\) take a nonzero pivot of least order in \((D_j)_K\) and clear its row and column.
The multipliers are integral, so these changes and their inverses pass through (4).
Repeat on the remaining rectangle.
A pivot of order \(s\) is a scalar of order \(s\) times a unit of the integral ring and therefore contributes \(w_j(t-s)_+\) to \(t\) times the rank at height \(t\).
By [C1145 (3)](Yin_C_A1145_v1.md#a-measure-from-the-ranks) the measure counts exactly these orders with weights \(w_j\), padding each block to \(nd_j\) places by infinity.

### Finitely many formulas for all specializations

Fix \(D=D_j\).
On any specified sequence of pivot choices the entries needed during elimination are obtained by addition, subtraction, multiplication and inversion.
For a tuple \(z_*\) put \(\mathfrak p=\{f\in\mathbb C[z]:f(z_*)=0\}\).
The field \(L_{\mathfrak p}=\operatorname{Frac}(\mathbb C[z]/\mathfrak p)\) embeds in \(K\), and \(D_{L_{\mathfrak p}}\) embeds in \(D_K\) by the tensor inclusion and inversion of nonzero denominators.
Thus definedness and zero tests at all stages of this sequence can be checked over \(L_{\mathfrak p}\), without the valuation.

At each prime ideal compute the full finite tree allowing **every** nonzero pivot in a remaining rectangle, stopping on a zero matrix or an empty side.
Keep each entry and multiplier as a right fraction of polynomials in \(D[z]\) evaluated modulo \(\mathfrak p\).
This is possible since every tensor over \(L_{\mathfrak p}\) has a central polynomial denominator.
For addition take a common right multiple of the denominators and for multiplication use the equation \(c u=b x\) from the proof of (4), now with no order normalization.
Clear any scalar denominators in the common multiple equations by multiplying both sides on the right by a common nonzero scalar polynomial.
Record the polynomial identities used, every nonvanishing needed, and all entry zero tests, including the vanishing terminal rectangles.
These are finitely many membership and nonmembership tests in \(\mathfrak p\) after expanding the finitely many \(D\)-coefficients in a complex basis of their span.
Where the tests agree, the very same right fractions give the entries and multipliers for every indicated choice, by the recorded identities.

Such neighborhoods cover \(\operatorname{Spec}\mathbb C[z]\) and a finite number suffice by [constructible compactness in C1034](Yin_C_A1034_v1.md#description-of-the-closed-face).
For each of their fractions \(a b^{-1}\), expand its numerator and denominator separately in lists in \(D\) linearly independent over \(\mathbb C\).
For a nonzero entry the order is the difference of the minima of the polynomial orders in these expansions by (3).
Thus finitely many scalar tests select the formulas, detect zero entries and implement the least-order pivot rule at every step.
A comparison of differences of finite orders is a comparison of two polynomial orders by taking cross products.
Adjoining the finitely many needed products gives (1).
In particular the formulas for the fractions themselves apply also to ordinary complex tuples, with a choice among all nonzero pivots.
The proof uses a realization of \(r\), but the rule obtained works for every realization with that rank by C1145.

For the converse, if \(E\) lacks the product structure, its unit cannot be a finite orthogonal sum of projections generating minimal right ideals, by the endomorphism argument above.
Any projection still lacking such a decomposition splits into two nonzero orthogonal projections by [regular splitting in C1139](Yin_C_A1139_v1.md#subspaces-and-comparison).
At least one piece still lacks the decomposition.
Retaining the other pieces gives infinitely many mutually orthogonal nonzero projections \(\pi_j\).
The bounded operator \(a=\sum_{j\ge1}j^{-1}\pi_j\) belongs to \(E\) by rank closure since the tail supports have trace tending to zero.
At the semivaluation given by evaluation at \(\lambda\) with trivial valuation the mass at infinity for \(a-z\) is the nullity of \(a-\lambda\).
This follows from [C1145 (4)](Yin_C_A1145_v1.md#a-measure-from-the-ranks) at constant scalars.
It is positive at all \(1/j\) and zero off \(\{0\}\cup\{1/j:j\ge1\}\) by the orthogonal decomposition.
A finite list of univariate polynomials has constant order vector away from a finite set at such evaluations, a contradiction.

### Passing from complex tests to algebraic coefficients

For a fixed \(G\) in the stated class, use the regular representation of \(\mathbb C[G]\).
By [C1148](Yin_C_A1148_v1.md#the-complex-observation-sets) every rational semivaluation \(\alpha\) has a complex extension, and the measure for the integer word matrix is the same at every such extension.
Here rational and complex refer to the polynomial coefficient fields.
Choose the restriction \(\beta\) of one extension to \(F[z]\), \(F=\overline{\mathbb Q}\).
Let \(L\) be the valued fraction field after quotienting \(F[z]\) by the ideal of infinite values.
Use (3) with \(D=\mathbb C\) over \(F\).
The order of the image in \(\mathbb C\otimes_F L\) gives a complex extension, and on a polynomial
\[
           P=\sum_a u_a f_a,\qquad
       u_a\in\mathbb C\text{ independent over }F,\quad f_a\in F[z],
\]
its value is \(\min_a\beta(f_a)\).
Consequently a finite list \(f_1,\ldots,f_b\) over \(F\) suffices for every lift \(\beta\) of the rational parameter.
We include \(1\) in the list.

### Recovering simultaneous values from integer orders

Take a finite Galois number field \(B\) containing all the coefficients, with group \(\Gamma\) of size \(N\).
For any polynomial \(f\in B[z]\) we first recover the sorted list of the \(N\) values \(\beta(\sigma f)\), \(\sigma\in\Gamma\), by finitely many rational polynomial orders.
For \(1\le j\le N\), form all products
\[
                H_J=\prod_{\sigma\in J}\sigma f,
                    \qquad J\subseteq\Gamma,\quad |J|=j .
\]
Expand \(H_J\) in a rational basis of \(B\), with coordinate polynomials \(H_{J,a}\in\mathbb Q[z]\).
Then
\[
     \min_{J,a}\alpha(H_{J,a})
        =\min_{J}\min_{\tau\in\Gamma}\beta(\tau H_J)
        =\text{sum of the first }j\text{ sorted values}.            \tag{5}
\]
Indeed at each \(J\) the embedding matrix on the basis is invertible over \(B\).
One can use a [primitive element](../audits/literature/The26b/readme.md#yin-on-finite-field-extensions) and the Vandermonde matrix at its distinct conjugates.
The matrix and its inverse preserve the minimum order because all nonzero constants have order zero.
Left translation permutes the subsets, giving the second equality.
Differences of successive finite sums, starting at zero, recover the finite values.
The first infinite sum marks the start of the infinite values.

We need the orders of all the \(f_i\) for **one and the same** \(\sigma\).
Among subsets \(S\) of the list indices choose a maximal one such that some conjugate of \(\prod_{i\in S} f_i\) has finite order.
The test (5) decides this and \(S\) is nonempty since \(1\) was included.
Any such conjugation gives infinite orders at every omitted index.
Write \(S=\{i_1,\ldots,i_s\}\).
Form the Cartesian product of the lists of possible finite orders on these \(s\) indices, removing repetitions.
It has at most \(N^s\) elements.
For one integer \(q\) between \(1\) and \(1+(s-1)N^{2s}\), the function
\[
                          x\longmapsto\sum_{a=1}^s q^{a-1}x_a
\]
separates all these elements.
Indeed every distinct pair excludes at most \(s-1\) choices by the polynomial root bound.
Use (5) for \(\prod_a f_{i_a}^{q^{a-1}}\).
Its least conjugate order is finite and identifies a unique element of the Cartesian product.
This element, padded by infinity, is an actual simultaneous list of orders.
Such a list suffices since \(\sigma\) extends to an automorphism of \(F\), so \(\beta\circ\sigma\) is also a lift of \(\alpha\).
For the extension one may successively adjoin the algebraic numbers and choose roots of the transported minimal polynomials in \(F\).
The resulting embedding is onto since it permutes each finite set of roots of a rational polynomial.

Every subset and integer exponent choice here ranges over a finite set fixed in advance.
Clear rational denominators of the coordinate polynomials, which does not change any order.
All remaining comparisons of integer linear combinations of finite values reduce to comparing orders of two products, by moving negative terms to the other side.
Every finite output difference is likewise a difference of two orders of products.
This proves the integer rule for the fixed group, including ties and zeros.

### Uniformity in the group

The space \(\mathcal G_{g,h}\) is compact by [C1148](Yin_C_A1148_v1.md#uniformity-in-the-marked-group) and [C476 (3)](Yin_C_A0476_v1.md#decision-reviewed-complex-ranks).
The determinant bound passes to marked limits, and each fixed complex word matrix rank is continuous there, so the common lattice requirement is closed.

For fixed bounds on the matrix size and word length, **all** regular ranks of complex matrices within those bounds agree for two groups of this class agreeing on some fixed finite set of word relations.
To see this take a word matrix template with separate scalar variables for all coefficients, allowing zero padding.
Apply [C1144 (4)](Yin_C_A1144_v1.md#varying-the-group-and-the-valued-parameters) to parameters taking only values zero and infinity.
These form a closed subset of the compact rational parameter space.
At such parameters the measures are supported on zero and infinity by realization in a coefficient field.
Indeed embed the fraction field of the quotient by the ideal of infinite orders in \(\mathbb C\) and use constant parameters.
The mass at zero is the rank and is continuous on this subspace, for instance by integrating \((1-s)_+\).
Its values are in a finite subset of \(h^{-1}\mathbb Z\).
Thus the function is constant on each of finitely many covering neighborhoods specified by finitely many word and scalar bits.
Taking the union of the word tests and using the same scalar evaluation in both groups proves the assertion.

For the given \(Z\), choose the degree \(\ell\) in [C1150 (4)](Yin_C_A1150_v1.md#when-a-degree-bound-suffices) large enough for \(nh(1-H_\ell/H_{\ell+d})<1\) at all complex parameters.
For example take \(\ell=(knh-1)d\) for \(k\ge1\) scalar slots and a positive degree bound \(d\), adding a dummy slot if necessary.
The row stacks there have uniformly bounded sizes since \(H_{\ell+d}\le\binom{k+\ell+d}{k}\).
Their entries are complex linear combinations of the fixed word labels and the identity.
At the same complex parameter one can use identical bases and scalar multiplication matrices for both groups.
Thus the finite word comparisons just proved give equality of every row increment at every threshold.
The exact formula in C1150 gives equality of the measures.
This applies at every rational parameter by using a common complex lift as above.
There are only finitely many outcomes of the word tests.
For each occurring outcome use the integer rule for one representative group, then take the union of these lists.

In each setting the map from the full parameter space, including groups where appropriate, to the measure is continuous by C1145 or C1144.
By the rule it factors through the indicated finite coordinates.
The induced map is continuous since the original domain is compact and its projection is Hausdorff, so the images of closed sets are closed.

### Comparison at moving coefficients

Along any subsequence in (2), extract a further subsequence on which both marked groups converge and the two systems of orders converge separately on all integer polynomials.
This uses countability and compactness of the extended real line.
The limiting groups are in \(\mathcal G_{g,h}\).
The limiting orders are nonnegative semivaluations trivial on nonzero integers.
For the complex side use the growth bound and the triangle inequality with error \((\log 2)/L_i\).
For the finite ring side use the valued lifts, since \(e_i/b_i\le 2/a_i\) and the normalized order of a fixed nonzero integer tends to zero as \(p_i^{a_i}\rightarrow\infty\).

The two limits have the same listed orders and relation bits and hence give the same measure.
The complex observations tend to its integral against \((1-s)_+\) by [C1146 (6) for groups](Yin_C_A1146_v1.md#integer-tests-for-groups).
The finite ring ranks tend to the same integral by [C1144 (5)](Yin_C_A1144_v1.md#varying-the-group-and-the-valued-parameters).
This gives (2) on every such further subsequence and proves the assertion.
The argument assumes the rank lattice and gives no bound on a logarithmic tail beyond this comparison.

## Current assessment

[Selected decision](#decision-reviewed-finite-parameters)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-21T20:16 |
| status | open |
| reason | Check the specialization of all pivot choices, the rank at every height, simultaneous integer descent and uniformity under the stated group hypotheses. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finite complex tests, the converse, uniform integer and word tests, continuity and (2). |
| argument | [Argument](#argument) | Whole proof including (3)–(5) and the restriction to attainable test vectors. |
| dependency | [C1145](Yin_C_A1145_v1.md#decision-reviewed-tracial-orders) | Tracial extension by central tests, passage to the rank closure, the measure formula, constant evaluations and continuity. |
| dependency | [C1144](Yin_C_A1144_v1.md#decision-reviewed-valued-orders) | Splitting in the rank lattice, regular ranks at trivial orders, continuity and the mixed characteristic comparison. |
| dependency | [C783](Yin_C_A0783_v1.md#traces-and-scalar-specializations) | Field specialization, domain and Ore fractions at the stated algebraically closed bases. |
| dependency | [C1136](Yin_C_A1136_v1.md#decision-reviewed-valuation-product) | Product rank on the residue division rings with truncated coefficients and the formula for a scalar times an idempotent. |
| dependency | [C1034](Yin_C_A1034_v1.md#description-of-the-closed-face) | Compactness of the prime spectrum with the constructible topology. |
| dependency | [C1139](Yin_C_A1139_v1.md#subspaces-and-comparison) | Splitting into projections over the regular algebra in the converse. |
| dependency | [C1148](Yin_C_A1148_v1.md#decision-reviewed-scalar-realization) | Restricting complex orders to rational orders, existence of lifts and compactness of parameter spaces. |
| dependency | [The26b](../audits/literature/The26b/readme.md#yin-on-finite-field-extensions) | Primitive element and distinct embeddings for a finite Galois number field in (5), using the recorded statement checks. |
| dependency | [C476](Yin_C_A0476_v1.md#decision-reviewed-complex-ranks) | Closure of the determinant bound and convergence of ranks for fixed complex word matrices. |
| dependency | [C1150](Yin_C_A1150_v1.md#decision-reviewed-finite-orders) | The uniform polynomial dimension estimate and exact lattice formula from ranks of row stacks. |
| dependency | [C1146](Yin_C_A1146_v1.md#decision-reviewed-logarithmic-orders) | Logarithmic singular value convergence using integer polynomial tests for marked limits of regular tuples. |
| support | [C1078](Yin_C_A1078_v1.md#definition) | Exact observation by increments on row stacks. |

### Decision reviewed-finite-parameters

| Field | Value |
| --- | --- |
| date | 2026-12-21T20:23 |
| status | proved |
| reason | The independent inspection confirms the finite list, the converse on the rank closure and both uniform lists for marked groups with the stated denominator and determinant bounds. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finite complex tests, the converse, uniform integer and word tests, continuity and (2). |
| argument | [Argument](#argument) | Whole proof including (3)–(5) and the restriction to attainable test vectors. |
| dependency | [C1145](Yin_C_A1145_v1.md#decision-reviewed-tracial-orders) | Tracial extension by central tests, passage to the rank closure, the measure formula, constant evaluations and continuity. |
| dependency | [C1144](Yin_C_A1144_v1.md#decision-reviewed-valued-orders) | Splitting in the rank lattice, regular ranks at trivial orders, continuity and the mixed characteristic comparison. |
| dependency | [C783](Yin_C_A0783_v1.md#traces-and-scalar-specializations) | Field specialization, domain and Ore fractions at the stated algebraically closed bases. |
| dependency | [C1136](Yin_C_A1136_v1.md#decision-reviewed-valuation-product) | Product rank on the residue division rings with truncated coefficients and the formula for a scalar times an idempotent. |
| dependency | [C1034](Yin_C_A1034_v1.md#description-of-the-closed-face) | Compactness of the prime spectrum with the constructible topology. |
| dependency | [C1139](Yin_C_A1139_v1.md#subspaces-and-comparison) | Splitting into projections over the regular algebra in the converse. |
| dependency | [C1148](Yin_C_A1148_v1.md#decision-reviewed-scalar-realization) | Restricting complex orders to rational orders, existence of lifts and compactness of parameter spaces. |
| dependency | [The26b](../audits/literature/The26b/readme.md#yin-on-finite-field-extensions) | Primitive element and distinct embeddings for a finite Galois number field in (5), using the recorded statement checks. |
| dependency | [C476](Yin_C_A0476_v1.md#decision-reviewed-complex-ranks) | Closure of the determinant bound and convergence of ranks for fixed complex word matrices. |
| dependency | [C1150](Yin_C_A1150_v1.md#decision-reviewed-finite-orders) | The uniform polynomial dimension estimate and exact lattice formula from ranks of row stacks. |
| dependency | [C1146](Yin_C_A1146_v1.md#decision-reviewed-logarithmic-orders) | Logarithmic singular value convergence using integer polynomial tests for marked limits of regular tuples. |
| support | [C1078](Yin_C_A1078_v1.md#definition) | Exact observation by increments on row stacks. |
| review | [R1104](../audits/reviews/Yin_R_A1104_v1.md#finding) | The whole argument, (1)–(2), both coefficient reductions, uniformity, all named comparisons and inputs. |
