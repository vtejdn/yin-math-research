---
author: Yin
---

# Coalescing joint eigenvalues can retain separate rank constraints

Two normal tuples can have the same limits of star moments and operator norms and agree in all the rank comparisons below.
Nevertheless, at vanishing relative rank they can admit different joint eigenvalue limits for exactly commuting perturbations.
The distinction is already visible for two coordinates, one a unitary and the other tending to zero in norm.
The potentially lost information is the distribution of the first variable on each exact eigenspace of the second, even when those eigenvalues coalesce.

## Statement

### A finite list of labels

Let \(n_j\to\infty\), and take mutually orthogonal projections \(P_{a,j}\) in \(M_{n_j}(\mathbb C)\) summing to the identity, indexed by a fixed set \(1\le a\le b\), with \(\operatorname{rank}P_{a,j}/n_j\to t_a>0\).
Let \(A_j\) be uniformly bounded and commute with these projections.
Use
\[
            C_j=\sum_a c_{a,j}P_{a,j},\qquad
                   c_{a,j}\to c_a ,
\]
where the numbers at each fixed \(j\) are pairwise distinct but their limits may coincide.
On each block suppose the restrictions of \(A_j\) converge in normalized star moments to a bounded element with Brown probability \(\mu_a\) in a von Neumann algebra with a faithful normal tracial state.

The possible weak limits of the joint eigenvalue probabilities of uniformly bounded commuting pairs \(X_j,Y_j\) with
\[
            \frac{\operatorname{rank}(X_j-A_j)
                   +\operatorname{rank}(Y_j-C_j)}{n_j}\to0          \tag{1}
\]
are **exactly**
\[
          \sum_a t_a\lambda_a\otimes\delta_{c_a},
           \qquad U_{\lambda_a}\le U_{\mu_a}
                      \ \text{everywhere for each }a,             \tag{2}
\]
where \(\lambda_a\) are compactly supported probabilities, \(U\) denotes the logarithmic potential and all lists use algebraic multiplicities.
In particular \(Y_j=C_j\) suffices for every attainable limit.

### Two partitions of the circle

Use size \(2n\), \(z_j=\exp(\pi i j/n)\), \(0\le j<2n\), \(A_n=\operatorname{diag}(z_j)\).
For any real \(\epsilon_n>0\) tending to zero, use two choices for \(C_n\), diagonal with entries \(\epsilon_n s_j\), \(s_j=\pm1\).

- In the first pair use \(+1\) for \(0\le j<n\) and \(-1\) elsewhere.
- In the second pair use \(+1\) for even \(j\) and \(-1\) for odd \(j\).

Write \(\sigma\) for uniform probability on the unit circle.
For the first pair the only possible limit in (2) is \(\sigma\otimes\delta_0\).
For the second it is **any** \(\lambda\otimes\delta_0\) with \(U_\lambda\le U_\sigma\), including \(\delta_{(0,0)}\).
Nevertheless the two original pairs have the following agreements.

1. Their star moments and all matrix star polynomial norms converge to those of the same normal pair, a Haar unitary and zero.
2. For every fixed matrix expression template using sums, products, adjoints, block matrices and Moore–Penrose inverses, with finitely many complex scalar coefficients free to vary, the normalized rank differences tend to zero uniformly in those coefficients.
   The same choice of coefficients is used in each pair at a given size.
   Ranks are divided by \(2n\).
3. For every such expression \(F\) with **fixed** coefficients, every continuous \(f:[0,\infty]\to\mathbb C\) on the compactified half-line and any positive scale \(h\), evaluate
   \[
                   {\rm tr}\, f(h|F(A_n,C_n)|)
   \]
   using the normalized site trace and summed input matrix trace.
   The differences tend to zero **uniformly** over \(h>0\).

The two kinds of uniformity in items 2 and 3 cannot be combined into one simultaneous metric assertion.
Allowing coefficient magnification in the metric test separates the tuples already on linear pencils.

## Argument

### Each exact label has a large invariant space

Let \(E_{a,j}=\ker(Y_j-c_{a,j}I)\) and write \(Q_{a,j}\) for its orthogonal projection.
The dimension of \(E_{a,j}\) differs from \(\operatorname{rank}P_{a,j}\) by at most \(\operatorname{rank}(Y_j-C_j)\).
Intersecting the original eigenspace with the kernel of that difference shows that \(E_{a,j}\cap P_{a,j}\mathbb C^{n_j}\) has codimension at most that same rank in the original eigenspace.
Thus \(\operatorname{rank}(Q_{a,j}-P_{a,j})=o(n_j)\), by the common subspace and the orthogonal complement of the sum.
No gap bound for the numbers \(c_{a,j}\) is involved.

Each \(E_{a,j}\) is invariant for \(X_j\) by exact commutation.
The compressed matrices \(Q_{a,j}X_jQ_{a,j}\) and \(P_{a,j}A_jP_{a,j}\) on the whole space differ by rank \(o(n_j)\).
Since both are uniformly bounded, telescoping gives the same limits for traced star words.
In the two corners the traces of nonempty words are the ambient traces divided by the respective normalized dimensions, both tending to \(t_a>0\).
For the constant word the corner traces are always one.
This proves convergence of star moments on the new corner, including adjoints of the restriction, which use the orthogonal compression.

The spaces \(E_{a,j}\) for distinct labels form an algebraic direct sum, with total dimension \(n_j-o(n_j)\) because the list is fixed.
They need not be mutually orthogonal.
Taking a common triangularization on each, then on the quotient, shows that the joint eigenvalue list of the pair contains their separate lists, with only \(o(n_j)\) other entries.
Each separate list has second coordinate \(c_{a,j}\).
Along a further subsequence extract weak limits of the first-coordinate lists by uniform boundedness.
[C947](Yin_C_A0947_v1.md#decision-reviewed-scale-zero) gives the comparisons in (2) in the normalized corners.
Conversely apply [C951](Yin_C_A0951_v1.md#decision-reviewed-original-rank-class) to each original block, using the given sizes, and take their direct sum while leaving \(C_j\) unchanged.
Finitely many such choices give (1) with common bounded norms and precisely (2).

### Why the prescribed limits differ

For the first partition the two original block laws tend to the uniform probabilities on the closed upper and lower semicircles.
Each is rigid for the order in (2).
Indeed, let \(\rho\) be either of these probabilities on an arc \(K\), and \(U_\lambda\le U_\rho\).
For every radius larger than one, circular averaging gives zero mean difference, since both laws lie in the closed unit disk by [C949](Yin_C_A0949_v1.md#disk-averages-polygons-and-the-inverse-implication).
Thus the potentials agree outside the disk by continuity there.
On the connected complement of \(K\), \(U_\lambda-U_\rho\) is nonpositive subharmonic and vanishes on the exterior.
Its zero set there is both relatively closed by upper semicontinuity and relatively open by the submean inequality.
Indeed if the average on a small disk of a nonpositive upper semicontinuous function is zero, it cannot be negative at a single point in that disk.
The complement is connected since one may pass through the other semicircle.
Thus the potentials coincide almost everywhere in area, since the arc has zero area, and their distributional Laplacians give equal probabilities.

For the second partition both block laws tend to \(\sigma\).
A convex combination of two laws below \(\sigma\) in (2) stays below it, and any allowed law can be used twice.
The scalar inequality \(\log|z|\le\log\max(1,|z|)\) gives the point mass at zero as a possible first-coordinate limit.
This proves the claimed distinction.
Both original pairs converge in all indicated moments and norms by uniform continuity of the polynomial matrices near the compact circle and the convergence and density of the uniform meshes.

### Uniformity of the algebraic comparisons

In each expression evaluate at a scalar point \((z,t)\) with \(|z|=1\) and \(t\) real.
The full matrix expression on the original pair is the direct sum of these scalar-site evaluations, including relative inverses by the orthogonal direct sum.
At fixed \(t\) and coefficients its entries are rational functions of \(z\) away from a finite exceptional set.
The degrees and size of that set are bounded by the fixed template alone.

For detail, adjoints replace \(\bar z\) by \(z^{-1}\), conjugate the coefficients and transpose.
The algebraic operations preserve the rational description and bound degrees using common denominators.
For a matrix \(D\) already so described use
\[
                        D^\dagger=\lim_{v\downarrow0}
                                    (D^*D+vI)^{-1}D^* .
\]
This pointwise identity follows by singular value decomposition.
Expand by the adjugate formula as rational functions with numerator and denominator polynomial in \(v\) after clearing denominators in \(z\).
The denominator has a first coefficient in increasing order of \(v\) that is not identically zero, since the determinant is monic before clearing.
Exclude its finitely many zeros and the previous exceptions.
Every lower numerator coefficient vanishes identically since the limit is finite at all other circle points.
The ratio of the two indicated coefficients gives the next rational description with the same type of bounds.
Each stage has a bounded number of choices of coefficients and determinants of fixed sizes.
Finally a largest minor not vanishing identically fixes the rank except at the zeros of its numerator, with the identically zero case immediate.

Apply the result separately to \(t=\epsilon_n\) and \(t=-\epsilon_n\).
Each sign occurs exactly \(n\) times in either model with distinct \(z\)'s.
The generic rank for each sign is common to its two lists.
The bounded number of exceptions thus contributes \(O_F(1/n)\) after normalization, uniformly in the chosen scalar coefficients.

### Fixed expressions at all scales

For this comparison keep the coefficients fixed and carry out the rational calculation jointly in \(z,t\), with \(t\) a real variable.
It gives rational entries outside zero sets of finitely many nonzero polynomials in \(z,t\).
Indeed the adjugate calculation still works, since the unit circle times a real interval determines polynomial identities by iteration in the two variables.
At the first nonzero coefficient only its zero set has to be removed, and the previous finitely many excluded polynomials leave a dense open part of the cylinder.

For each nonzero excluded polynomial, and for each nonzero numerator and denominator of a minor of the resulting rational matrix, take the first coefficient in powers of \(t\) that is not identically zero in \(z\).
Remove from the circle a finite set \(S\) of zeros of these coefficients.
On every compact subset of the remaining circle the rational descriptions are valid for all sufficiently small \(0<|t|\), and each generically nonzero minor has the form
\[
                      t^b c(z)(1+o(1)),\quad b\in\mathbb Z,
\]
uniformly there with \(c\) continuous and bounded away from zero.
In particular its squared modulus at \(t\) and at \(-t\) has ratio tending to one uniformly.
Identically vanishing minors need no comparison.

Write \(F_t=F(z,t)\) with \(m\) input columns and let \(a_r(t)\) be the sum of the squared moduli of all \(r\)-rowed square minors, \(a_0=1\).
By the minor product formula and expansion in principal minors,
\[
                 \det(I+v F_t^*F_t)=\sum_{r=0}^m a_r(t)v^r .
\]
The two sums for opposite signs have nonnegative terms with uniform relative errors tending to zero, for **every** \(v>0\).
The same holds for the numerator below, and hence the two values of
\[
       {\rm Tr}(I+v F_t^*F_t)^{-1}
                  =\frac{\sum_r(m-r)a_r(t)v^r}{\sum_r a_r(t)v^r}
\]
differ by \(o(1)\) uniformly over \(v>0\), since the ratio is bounded by \(m\).
The identity follows by logarithmic differentiation or diagonalization.

Take \(v=a h^2\) for any \(a>0\).
The functions \(x\mapsto(1+a x^2)^{-1}\), together with constants, linearly span a dense subspace of \(C([0,\infty])\) after uniform closure.
Indeed differentiation in \(a\) at one is uniform in \(x\) on this compactification, to every fixed order.
The derivatives give multiples of \(s(1-s)^j\) for \(s=(1+x^2)^{-1}\), \(j\ge0\), hence all polynomials in \(s\) with the constants.
Thus the same uniform difference bound tending to zero holds for the summed traces of \(f(h|F_t|)\) for every fixed continuous test.
Both lists have the same sites \(z_j\).
On the compact complement of small open arcs covering \(S\) the bound applies site by site to any switches of signs.
In the arcs the traces are bounded by \(m\|f\|_\infty\), and the upper limiting fraction of the mesh they occupy can be made arbitrarily small.
This proves item 3.

Finally
\[
     \frac1{2n}\operatorname{Tr}\big((C_n/\epsilon_n)\operatorname{Im} A_n\big)
\]
tends to \(2/\pi\) in the first case and zero in the second, by the two partitions of the sine function.
This is visible in the mean squared modulus of \(A_n+i C_n/\epsilon_n\), since the site square equals \(2+2s_j\operatorname{Im} z_j\).
One can use a bounded continuous test agreeing with the square on \([0,2]\).
Here the **relative coefficient** varies with \(n\).
A common rescaling of the output of one fixed expression does not perform this test.

## Current assessment

[Selected decision](#decision-reviewed-coalescing-labels)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T13:55 |
| status | open |
| reason | Identify an obstruction to simultaneous eigenvalue prescriptions at a fixed relative rank class, even under isolated labels whose distances vanish. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact formula for all possible laws in a finite block model, the two distinct attainable sets in the coalescing example, uniform rank tests, fixed expression metric tests at all output scales and a changing coefficient separation. |
| argument | [Argument](#argument) | Invariant eigenspaces and tracial compressions, rigidity off one arc, rank and rational description with uniform degree, leading coefficients of minors in a real parameter and the last relative coefficient test. |
| dependency | [C947](Yin_C_A0947_v1.md#decision-reviewed-scale-zero) | Scalar potential inequality for bounded inputs on variable-size invariant corners. |
| dependency | [C951](Yin_C_A0951_v1.md#decision-reviewed-original-rank-class) | All lower laws realized with the requisite rank control at each original size. |
| dependency | [C949](Yin_C_A0949_v1.md#decision-reviewed-polygon-approximation) | Disk support and circular comparison. |
| dependency | [C954](Yin_C_A0954_v1.md#consequence-for-commuting-operators) | Joint eigenvalue convention and relation to joint Brown probability. |

### Decision reviewed-coalescing-labels

| Field | Value |
| --- | --- |
| date | 2026-12-20T13:59 |
| status | proved |
| reason | The large eigenspaces remain invariant without a lower bound on the gap between the finite labels. The two partitions have different conditional spectral constraints even though fixed expressions agree at all output scales. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact formula for all possible laws in a finite block model, the two distinct attainable sets in the coalescing example, uniform rank tests, fixed expression metric tests at all output scales and a changing coefficient separation. |
| argument | [Argument](#argument) | Invariant eigenspaces and tracial compressions, rigidity off one arc, rank and rational description with uniform degree, leading coefficients of minors in a real parameter and the last relative coefficient test. |
| dependency | [C947](Yin_C_A0947_v1.md#decision-reviewed-scale-zero) | Scalar potential inequality for bounded inputs on variable-size invariant corners. |
| dependency | [C951](Yin_C_A0951_v1.md#decision-reviewed-original-rank-class) | All lower laws realized with the requisite rank control at each original size. |
| dependency | [C949](Yin_C_A0949_v1.md#decision-reviewed-polygon-approximation) | Disk support and circular comparison. |
| dependency | [C954](Yin_C_A0954_v1.md#consequence-for-commuting-operators) | Joint eigenvalue convention and relation to joint Brown probability. |
| review | [R915](../audits/reviews/Yin_R_A0915_v1.md#finding) | Exact finite list characterization, both partitions and the stated coefficient and scale quantifiers. |
