---
author: Yin
---

# A joint measure on the prime spectrum and the ranks of the successive quotients

For one commuting operator the ranks of powers record the sizes of its finite Jordan blocks at zero in finite dimension.
For several commuting coordinates over a field there is still a joint measure obtained by taking those powers to infinity.
Over a simple complete regular coefficient ring this measure gives a rank on every noncommutative matrix.
A filtration by simultaneous generalized kernels shows which direction of comparison holds even for an abstract Sylvester rank.

## Statement

### A spectral measure

Let \(E\) be a simple unital von Neumann regular ring complete for a faithful normalized Sylvester rank and \(K=Z(E)\).
Allow \(E=K\).
Let \(A\) be any nonzero commutative unital \(K\)-algebra, \(S=E\otimes_K A\).
Give \(X=\operatorname{Spec}A\) its constructible topology with subbasis the sets
\[
              D(a)=\{\mathfrak p:a\notin\mathfrak p\},
                    \quad X\setminus D(a)\qquad(a\in A).
\]
For \(\mathfrak p\in X\) evaluate in \(E\otimes_K\kappa(\mathfrak p)\) with \(\kappa(\mathfrak p)=\operatorname{Frac}(A/\mathfrak p)\), using the unique normalized Sylvester matrix rank of [C1023](Yin_C_A1023_v1.md#statement).
Denote its pullback by \(r_{\mathfrak p}\).

For **every** normalized Sylvester matrix rank \(\rho\) on \(S\) there is a unique regular Borel probability \(\mu_\rho\) on \(X\) satisfying
\[
                   \mu_\rho(D(a))=\lim_{j\to\infty}\rho(a^j)
                                            \qquad(a\in A).        \tag{1}
\]
On every finite matrix \(T\) over \(S\) the function \(\mathfrak p\mapsto r_{\mathfrak p}(T)\) is continuous for the indicated topology.
The integral
\[
                   \mathscr S\rho(T)=\int_X r_{\mathfrak p}(T)\,d\mu_\rho(\mathfrak p)
                              \ \le\ \rho(T)                      \tag{2}
\]
defines a normalized Sylvester rank.

### Exactly when the measure suffices

The following three conditions are equivalent.
\[
 \begin{array}{ll}
 \text{(i)}   & \rho=\mathscr S\rho,\\
 \text{(ii)}  & \rho(a^2)=\rho(a)\quad\text{for every }a\in A,\\
 \text{(iii)} & \rho\text{ is an integral of the } r_{\mathfrak p}
                       \text{ against a regular Borel probability on } X .
 \end{array}                                                       \tag{3}
\]
The ranks satisfying (3) form a closed face of all normalized Sylvester ranks.
The integral map from probabilities to this face is an affine homeomorphism for the topology of convergence on continuous functions and that of pointwise convergence of matrix ranks.
Its extreme points are exactly the \(r_{\mathfrak p}\).

The assignment in (2) is affine and idempotent.
It gives the least rank among all ranks with the same measure (1), using the numerical order on every matrix.
Every extreme rank on \(S\), including those outside the face, has a point mass for (1).

In particular, suppose the rank comes from a unital representation in a finite tracial affiliated algebra with the elements of \(A\) acting by normal operators.
Then (2) is equality.
For \(E=K=\mathbb C\), \(A=\mathbb C[x_1,\ldots,x_s]\) and a commuting bounded normal tuple, the measure is characterized by assigning \(D(f)\) the joint spectral probability of the event \(f\ne0\).
For \(s\ge1\) the constructible topology differs from the ordinary topology on complex points.

## Argument

### Subquotients of systems of equations

Use [C982](Yin_C_A0982_v1.md#dimensions-of-projected-equations) on finite projected systems on arbitrary left \(S\)-modules.
Call their solution subgroups formulas, with \(d\) denoting dimension for a chosen rank \(\rho\), allowing nonnegative unnormalized ranks by scaling.
Intersection, sum, matrix image and preimage again give formulas.
Their dimensions are monotone under inclusion on all modules, additive on products, and additive for a projected image and the kernel of projection.
In particular the dimension of a sum is the sum of dimensions minus the dimension of the intersection, by applying the image rule to addition.

Take formulas \(V\subseteq W\) in one coordinate defining submodules on every module.
On their quotient define for an \(m\)-by-\(n\) matrix \(T\)
\[
                 \rho_{W/V}(T)=d(TW^n+V^m)-m\,d(V).              \tag{4}
\]
This is an unnormalized Sylvester rank of mass \(d(W)-d(V)\).
Indeed images in a power of the quotient are measured on their inverse images in powers of \(W\) by subtracting the dimension of the corresponding power of \(V\).
The resulting dimension is monotone and adds on direct products.
For a coordinate projection of a subgroup in the quotient, the dimension of its image and that of its kernel add to its dimension.
On the inverse image the usual projection gives this identity since any tuple with projected coordinates in \(V\) can be adjusted to zero there by subtracting those coordinates.
The powers of \(V\) on the two coordinate sets subtract separately.
The graph of a matrix map on one of these subgroups is given on representatives by requiring the output minus the matrix value to lie in the appropriate power of \(V\).
Projection of the graph onto the input has zero kernel in the quotient.
Projection onto the output therefore gives the image and kernel identity for the map itself.
This gives both product bounds for (4), one by inclusion and the other by applying the map to the first image.
Direct sums add, and a triangular image projects onto the lower diagonal image with kernel containing the upper diagonal image.
This proves the assertion.

If \(0=W_0\subseteq W_1\subseteq\cdots\subseteq W_l\) is such a filtration, then
\[
                        \sum_{i=1}^l\rho_{W_i/W_{i-1}}(T)
                                   \le \rho(T).                    \tag{5}
\]
Indeed \(T W_i^n\) lies in \(\operatorname{im}T\cap W_i^m\).
Its dimension modulo \(W_{i-1}^m\) is bounded by the difference of the dimensions of \(\operatorname{im}T\cap W_i^m\) and \(\operatorname{im}T\cap W_{i-1}^m\).
These differences telescope.
Only inequalities of finite formulas are required here.

### Splitting at one central function

For \(a\in A\) define the following positive linear operations on unnormalized ranks, meaning linearity under sums and nonnegative multiples:
\[
      (P_a\rho)(T)=\lim_{j\to\infty}\rho(a^j T),\qquad
                  Q_a\rho=\rho-P_a\rho .
\]
The first limit exists by monotonicity in \(j\).
Each term is a rank of mass \(\rho(a^j)\) by the rank axioms and centrality.
For example \(a^j UV\) factors both through \(a^j U\) and through \(a^j V\).
In fact \(Q_a\rho\) is a rank as well.
Take \(U_j=\ker a^j,\ V_j=\operatorname{im}a^j\), submodule formulas.
Their sum in one coordinate has codimension
\[
                     \rho(a^j)-\rho(a^{2j})
\]
by the intersection dimension, computed from the kernel of \(a^j\) on \(V_j\).
On \(n\) inputs the image of \(T\) on \(U_j^n\) has dimension at most \(\rho(T)-\rho(a^j T)\), by projecting the whole image by \(a^j\).
In the other direction
\[
             \rho(T)\le d(T U_j^n)+\rho(a^j T)
                                  +n(\rho(a^j)-\rho(a^{2j})).
\]
Indeed the image on \(V_j^n\) is the image of \(a^jT\), and the loss on restricting the input to the sum is at most its codimension.
Thus \(\rho_{U_j/0}\to Q_a\rho\) pointwise, proving positivity by closedness of the rank axioms.

The \(P_a\) commute and \(P_aP_b=P_{ab}\), since the two-index limit is the infimum in the two exponents, also attained as a limit along the diagonal.
In particular \(P_a^2=P_a\).
The complementary operations \(Q_a\) commute with them and with one another, by additivity and the splitting.
For a finite list of elements of \(A\) split \(\rho\) successively by \(P_a,Q_a\).
This gives a sum of unnormalized ranks \(\eta\).
On each term, every listed \(a\) has either
\[
      P_a\eta=\eta,\quad \eta(a^j)=\eta(I)\ (j\ge1)
           \qquad\text{or}\qquad
      P_a\eta=0,\quad\lim_j\eta(a^j)=0 .                           \tag{6}
\]

### Finite simultaneous filtrations

For a term \(\eta\) in (6) let \(a_1,\ldots,a_h\) be the functions in the second case.
Use \(W_0=0\) and for \(i\ge1\) take the submodule killed by all monomials of degree \(i\) in these \(h\) functions.
If \(h=0\), take \(W_1\) to be the full formula and stop.
Otherwise \(W_{hj}\) contains \(\bigcap_{\alpha=1}^h\ker a_\alpha^j\), since a monomial of degree \(hj\) has at least one exponent at least \(j\).
Consequently \(d_\eta(W_i)\uparrow\eta(I)\).
Each \(a_\alpha\) takes \(W_i\) into \(W_{i-1}\), so it has rank zero on the corresponding quotient.
Each listed element \(b\) from the first case has full mass on the quotient.
Indeed \(d_\eta(\ker b)=0\), whence \(d_\eta(b W_i)=d_\eta(W_i)\) by the image identity, and (4) gives the assertion.

The increasing partial sums of (5), now for \(\eta\), give in the limit a rank of the same mass as \(\eta\), bounded by \(\eta\) on every matrix.
On each listed function and its square this new rank is zero or full according to (6).
Full rank persists on squaring by the Sylvester inequality.
Adding over the finitely many terms gives a rank \(\theta\le\rho\) pointwise such that
\[
             \theta(a)=\theta(a^2)=(P_a\rho)(I)
\]
for every function in the list.
The last equality follows by applying \(P_a\) to the splitting.
Compactness of the normalized rank space and closedness of these conditions now give one \(\theta\le\rho\) satisfying them for **all** \(a\in A\).
No compatible choice of filtrations between different lists is necessary.

### Description of the closed face

Condition (ii) in (3) defines a closed face since the losses on squaring are nonnegative continuous affine functions.
If it holds then \(\rho(a^j)=\rho(a)\) for every \(j\ge1\), by iteration at powers of two and monotonicity.
At an extreme point of this face the two terms in the splitting \(P_a\rho+Q_a\rho\) are nonnegative multiples of \(\rho\).
Indeed the point is extreme in the full space since it lies in a face.
Idempotence of \(P_a\) gives a multiple zero or one.
Thus \(\rho(a)\in\{0,1\}\) for every central function \(a\).

These zero values give a proper ideal \(\mathfrak p\) of \(A\) by the rank inequalities.
Products of elements of full rank have full rank, so \(\mathfrak p\) is prime.
The rank factors through \(E\otimes_K(A/\mathfrak p)\) since all matrices in the kernel of this reduction have rank zero by subadditivity.
All nonzero elements of \(A/\mathfrak p\) have full rank.
Therefore the rank extends to the localization at these central elements by clearing denominators as in [C1020](Yin_C_A1020_v1.md#finite-matching-and-localization).
By C1023 the only possibility is \(r_{\mathfrak p}\).
This argument also proves uniqueness for **any** rank with these scalar zero and one values.

The space \(X\) is compact Hausdorff.
Its indicator coordinates \(1_{D(a)}\) identify it with a closed subspace of the product of two-point spaces, since the axioms of a proper prime ideal are finite-coordinate conditions.
The map \(\mathfrak p\mapsto r_{\mathfrak p}\) is continuous.
For any convergent net, every cluster rank has the limiting zero and one values on \(A\), which force it to be the indicated rank by uniqueness.
This uses compactness of the rank space, given by closed axioms in the product of intervals bounded by the smaller matrix size.

Integration of the continuous matrix coordinates gives a continuous affine map from regular probabilities on \(X\) into the face.
It is injective since finite intersections of the \(D(a)\) are again of this form, using products.
Their values determine all clopen cylinder masses by inclusion and exclusion, hence all continuous integrals by uniform approximation.
The probability space is compact, as in [C1032](Yin_C_A1032_v1.md#passing-to-the-limit-over-finite-fields-of-coefficients) using compatible finite distributions on clopen partitions and [Riesz representation](../audits/literature/BHV08/readme.md#regular-probability-measures).
Its image is therefore closed.
It contains every extreme point of the face by the preceding argument.
For clarity, if a point of the face were outside the compact convex image, a finite-coordinate projection would still separate it from that image by compactness.
A real linear functional in those finite coordinates would strictly separate the point from the projected convex set, by taking a closest point.
Its maximizing face has an extreme point by the compact face argument of [C1031](Yin_C_A1031_v1.md#the-average-and-restriction).
This is a contradiction.
We have proved the affine homeomorphism.
Unit masses and only these are extreme probabilities by the clopen partitions.

### The measure and its limits

Apply the homeomorphism to \(\theta\) from the finite simultaneous filtrations.
Its unique probability gives (1) by the ranks of the central functions.
Conversely (1) already specifies that probability by the clopen calculation.
Thus its integral is \(\theta\), giving (2).
For a rank satisfying (ii) the powers have the original values and the same calculation recovers the rank itself.
This proves (3).
Linearity in (1), uniqueness and (3) give affinity and idempotence.
Inequality (2) for every rank with that same measure proves leastness in the fiber.

For an arbitrary extreme rank the splitting by \(P_a\) still forces \((P_a\rho)(I)\) to be zero or one for each \(a\), even without (ii).
All cylinder probabilities are then zero or one, giving a point mass.
In the tracial situation normality gives equal kernels for the first and second powers by the spectral theorem.
For the polynomial algebra on the commuting normal tuple, spectral calculus identifies the projection off the kernel of \(f\) with the event indicated in the statement.
This specifies (1) without requiring an identification of all constructible Borel sets with ordinary Borel sets of the joint spectrum.

## Current assessment

[Selected decision](#decision-reviewed-central-measure)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T21:18 |
| status | open |
| reason | Verify the probability and the inequality for all ranks, especially when there is no tracial or regular model. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The measure, joint integral, least rank with the prescribed measure, closed face and extreme points, and the normal-operator comparison. |
| argument | [Argument](#argument) | Rank on finite subquotients, splitting by limits of powers, simultaneous monomial filtration, scalar prime values, continuity on the constructible spectrum and compactness. |
| dependency | [C1023](Yin_C_A1023_v1.md#statement) | Uniqueness over the residue field for every prime. |
| dependency | [C982](Yin_C_A0982_v1.md#dimensions-of-projected-equations) | Dimension of images, projected systems and comparison on all modules. |
| dependency | [C1020](Yin_C_A1020_v1.md#finite-matching-and-localization) | Clearing full rank central denominators. |
| dependency | [C1032](Yin_C_A1032_v1.md#passing-to-the-limit-over-finite-fields-of-coefficients) | Probability measures on inverse limits of finite sets via clopen coordinates. |
| dependency | [BHV08](../audits/literature/BHV08/readme.md#regular-probability-measures) | Riesz representation. |
| support | [C1031](Yin_C_A1031_v1.md#the-average-and-restriction) | Compact face argument for existence of extreme points. |

### Decision reviewed-central-measure

| Field | Value |
| --- | --- |
| date | 2026-12-20T21:25 |
| status | proved |
| reason | Central powers split each finite list into complementary rank functionals. Taking successive quotient ranks gives the required lower bound. Field uniqueness and compactness give precisely the square face and its probability coordinates. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The measure, joint integral, least rank with the prescribed measure, closed face and extreme points, and the normal-operator comparison. |
| argument | [Argument](#argument) | Rank on finite subquotients, splitting by limits of powers, simultaneous monomial filtration, scalar prime values, continuity on the constructible spectrum and compactness. |
| dependency | [C1023](Yin_C_A1023_v1.md#statement) | Uniqueness over the residue field for every prime. |
| dependency | [C982](Yin_C_A0982_v1.md#dimensions-of-projected-equations) | Dimension of images, projected systems and comparison on all modules. |
| dependency | [C1020](Yin_C_A1020_v1.md#finite-matching-and-localization) | Clearing full rank central denominators. |
| dependency | [C1032](Yin_C_A1032_v1.md#passing-to-the-limit-over-finite-fields-of-coefficients) | Probability measures on inverse limits of finite sets via clopen coordinates. |
| dependency | [BHV08](../audits/literature/BHV08/readme.md#regular-probability-measures) | Riesz representation. |
| support | [C1031](Yin_C_A1031_v1.md#the-average-and-restriction) | Compact face argument for existence of extreme points. |
| support | [AP18](../audits/literature/AP18/readme.md#yin-edition) | Spectral theorem attribution for the comparison with normal operators, with exact sections checked in R993. |
| review | [R993](../audits/reviews/Yin_R_A0993_v1.md#finding) | All rank axioms and limits on arbitrary rings in scope, compact spectrum and regular probabilities, and the two normal-operator statements with their source locators. |
