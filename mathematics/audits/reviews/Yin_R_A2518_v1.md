---
author: Yin
---
# Independent review of the costs of a Bernoulli bit and simultaneous models

## Finding

At 2026-12-30T11:37 UTC I found the full [statement](../../claims/Yin_C_A2539_v1.md#statement) and [argument](../../claims/Yin_C_A2539_v1.md#argument) of C2539 v1 mathematically sound at their stated scopes.
I was an isolated reviewing agent for Yin and took no part in developing the proof.
I used the fixed mathematical text, the original contract and the specified mathematical inputs, without prior review findings, development discussions or author defenses.
I checked the direct uses of the inputs below, taking their indicated results as premises.
This review covers neither a fresh proof of their entire dependency chains nor completion of [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract).

### Height and stability

In (1) the polynomial replacements of \(P\) keep the all-one specialization exactly \(I\).
Clipping a selfadjoint approximant cannot increase its squared trace distance since the average of \(P\) on each spectral slice is between zero and one.
The polynomials approximating these clippings can have increasing degrees in the group variables without changing the bound \(i\) on the lamp degree in row \(i\).
Thus C468 applies for the regular action of the countable group, with a bound independent of the approximation at each fixed \(n\).
Taking the trace limit at fixed regularization before removing it excludes a kernel.

The row restriction has domain height \(h(P)+h(I-P)=2h(P)\) by C676, so its logarithm is at least \(-2h(P)\).
The identity block permits cancellation of the complementary output of any vector in the kernel of the compression \(PUP\).
Injectivity therefore holds on \(P\), and the equal initial and final trace gives dense range there.
These are precisely the support hypotheses for C675.
The expectation of \(U^*PU\) is diagonal with entries \(p_i\), since distinct positive powers at one lamp cannot cancel and distinct sites cannot cancel either.
The squared singular law on the corner thus has mass \(r\) and first moment \(s\).
Its logarithmic mean gives the factor \(4\) in (1), with \(s>0\) for \(r>0\) and the zero corner immediate.

On any subsequence with bounded \((q+b_1)/n\), C2401 bounds the negative logarithmic integral off zero by \(q+b_1\).
C2423 compares the counts at each cutoff strictly between zero and one with the target rank, even for varying targets, because shifting that cutoff slightly leaves the projection count unchanged.
The missing positive mass below the cutoff is uniformly \(O(1/|\log\epsilon|)\) after normalization.
For the final projection \(P_1\) the squared distance is
\[
 \|P_1-P\|_{2,n}^2
 =\mathrm t(P_1-P)/n+2\|(I-P_1)P\|_{2,n}^2.
\]
The second term vanishes by boundedness and measure convergence, and the adjoint gives the initial projection.
The normalized squared distance bounds the mean square of the diagonal trace differences, and \(x(1-x)\) is Lipschitz on the unit interval.
Adding (1) on the two supports proves the coefficient \(1/2\) in (2).
For logarithmic convergence the positive log tends to zero after division by \(n\), as the reference is contractive.
The nearest coordinate projection has the claimed squared distance by expanding the trace of the square.

### Simultaneous tests and the single matrix

For (3), the conjugation argument works for every sequence of coordinate sets since the contractions have uniformly small logarithmic tails and C2423 controls the products with the approximants.
Taking maximizing sets before averaging is therefore legitimate.
The Bernoulli average of \(a_i(1-a_i)\) is \((1-\sum_j w_{ij}^2)/4\).
The sum of deficits of the row maxima is \(o(n)\), so the rows with maximum at most half also number \(o(n)\).
The column sums force the other choices to be disjoint.
After completing the permutation, the total squared entry mass outside it is \(o(n)\).
The retained matrices are contractions, and on every wrong product position the entire retained entry of \(B_{gl}\) is lost.
Adding its total deficit from unit mass gives \(o(n)\) wrong columns.
The coordinate commutator counts only moved columns, with each contribution at most one.
The lower limit \(1/2\) thus suffices by choosing the Cartesian power before taking the approximation limit for a finite test.
Conversely the copies indexed by all binary labelings give disagreement on exactly half the copies for each moved point.
The required larger group for the trivial coefficient group is cyclic and has the sign by C2535.
Common repetitions in C2423 preserve all normalized tests and permit simultaneous approximation of finitely many admissible entries.

For the displayed \(T\), the inverse is the finite alternating sum of powers of \(N\) through degree three.
The elementary factors have logarithm zero by sign conjugation and multiplicativity in the finite action algebra.
The unique length-three path gives \(E_{14}\), and each successive projected fourth column has leading surviving entry one.
Products of these columns with their adjoints yield the matrix units, hence integer star polynomials recover the three repeated entries.
Fixed words then suffice for each finite test, including all its product relations.
The normalized trace on four copies gives the original bit disagreement \(1/2\) for every nonidentity translation.

Convergence of mixed moments controls the squared defects and the sixth moments of these polynomials.
Cutting the selfadjoint part of the bit and extending the translation polar parts in the finite matrix algebra give vanishing normalized squared errors by the stated scalar inequalities.
Interpolation gives vanishing fourth norms of the errors, so trace Cauchy–Schwarz preserves products and commutators in second norm without common operator norm bounds.
For logarithmically approximable models the second moment bound gives uniform log tails, and C2423 transfers the approximation through each fixed polynomial.
The rounding acts on the moment models, while the low costs belong to the polynomial approximants.
This proves the contradiction for the two-generator nonsofic examples selected with the additional tests in C2535, which also give the tower sign and \(\mathsf B\).

### The finite metrics

In (4) and (5) C2523 supplies one height for all finite subgroups and all trial subspaces over the ambient regular closure.
The support convergence above uses only the graph inequality and the count estimates, so no extension of this chosen height is needed.
For (4) restriction with the inverse principal metric is contractive by \(SRS^*=R_{I,I}\).
The unit diagonal bounds the principal determinant by one by the Gram volume inequality, and the nonsingular integral minor has absolute determinant at least one.
Including the zero lattice gives minimum zero.
At fixed \(\delta\) all compressed metrics with the identity adjoined have a common positive lower bound and finite upper bound independent of \(n\).
The two limiting compression estimates each give half of \(\alpha\log(\delta+(1-\delta)/\alpha)\) for normalized height.
Adding them and using complement symmetry separately gives the maximum in (4).
For a fixed locally finite target the spectral cuts of the expectations converge in trace square norm and their traces stay away from both endpoints eventually.
The constants lattice has covolume \(\sqrt m\), and C2401 gives equality \(q(P)=2h(P)\) by the graph upper bound and the support lower bound.
For \(0<\alpha\le 1/2\) the first term of the maximum dominates by concavity of the difference on this interval and its zero endpoint values.
This checks attainment at \(1/m\), including the fair bit and its complement.

In (5) left translation preserves cost in both directions and puts the separated coefficient on the entire diagonal.
For each coordinate restriction the integral image is free and the kernel admits a complementary list of lifts of an image basis.
Projecting these lifts orthogonally off the kernel span preserves the joint volume with the kernel basis.
Contractivity then bounds this volume below by the product used in the proof.
The first image has rank at most \(N-|S|\), and the final one has expansion at least one.
In the middle, each diagonal pair has minimum nonzero integral length at least one and area factor \(1/(2\eta)\ge1\), covering all ranks including zero.
In the shear \(I+tB\) the matrix \(B\) has rank at most \(|S|\) and square zero, so the derivative of log volume is \(\operatorname{Tr}(\pi_t B)\) throughout.
The expected absolute loss is at most \(2\eta^{-1}p^{3/2}NM\) by the off-diagonal sampling probability \(p^2\).
Here \(0<p<1\) and this upper bound equals \(Np\log(2)/2\).
The argument averages bounds for the same arbitrary lattice.

The minimum of C2523 uses squared volume, explaining the division by \(2|K|\) for the graph estimate.
The graph isometry gives two factors \((I+X^*X)^{-1/2}\) with finite inverse logarithm.
The middle factor is bounded below by \(I/4\) and has integrable positive logarithm by C2423.
Thus HS07 applies with no kernel, subtracting exactly \(\tfrac12\mathrm t\log(I+X^*X)\) after halving the compressed log.
The constant term is \(-n\log 2\), as required in (5).

### Separating translations and scope

The binary digit identification preserves the shift and trace, including for the trivial group.
The finite sets of bit positions give subgroups of finite products with a common top label.
Finite support in both subsequent wreath products puts every determinant test inside one such stage.
This supplies \(D(\mathbb Z\wr W)\) at \(H=G\), and the larger ambient version of (7) assumes that sign directly.

Keeping the chosen Walsh label in the finite subgroups preserves its coefficient and the common norm bound.
The sets \(gB\) have distinct images in \(J\), and left multiplication by \(K\) preserves each set.
Thus the corresponding independent Haar products commute with the retained coefficients.
The Vandermonde determinant is nonzero almost everywhere with mean log modulus zero, also for the empty product when \(d=1\).
C2401 gives zero inverse cost, and its inverse singular law is fixed for fixed \(d\).
The column identity has the coefficients on the correct side because \(gz^j=z_g^jg\).
Only the \(d\) copies of the input contribute cost.
C2423 controls multiplication by the inverse with these fixed tails, and the error integrand in (5) after halving is at most \((2/\eta)\log(1+s)\) at singular value \(s\).
The indicator case uses (4) on the fixed locally finite target.
These checks give (7) with repetitions, mixing and entry selection allowed.
Integral Walsh coefficients have finite support by square summability, and conversely finite integral Walsh sums give elements of the action ring.
Inclusion preserves the expression costs in C2423, which dominate the graph cost, proving (6).

The implication to \(\mathsf B\) remains open here.
The consequence involving C2536 is conditional under its graph hypotheses, including amenable edges and injective maps.
Neither obstruction excludes singular-law comparisons or answers the unrestricted torsion-free questions.

### Source coverage

I found the direct mathematical sources adequate for these uses.
I checked the finite polar extension in C1065 and the affiliated product rule in the specified HS07 unit at their recorded scopes, without reauditing the original publications.
C2443, C2396 and C587 supply comparison arguments for specialization, sampling and interpolation, respectively.
Their additional hypotheses are unnecessary for the local calculations above.
The literature search narrative supplies no premise and I made no novelty assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2539 statement](../../claims/Yin_C_A2539_v1.md#statement) | All hypotheses, conclusions, examples and limits. |
| [Finding](#finding) | [C2539 argument](../../claims/Yin_C_A2539_v1.md#argument) | Whole argument for (1)–(7), the single matrix and all direct applications. |
| [Finding](#finding) | [A0006 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace convention and comparison of scope only. |
| [Finding](#finding) | [C676](../../claims/Yin_C_A0676_v1.md#statement) | Height inequality, complements, coordinate sums and subgroup restriction. |
| [Finding](#finding) | [C2401](../../claims/Yin_C_A2401_v1.md#adding-a-graph-to-a-system) | Graph costs, support estimates, projections and inverse costs. |
| [Finding](#finding) | [C2423 counts](../../claims/Yin_C_A2423_v1.md#singular-counts) | Measure convergence, logarithmic tails, products and compressions. |
| [Finding](#finding) | [C2423 ring](../../claims/Yin_C_A2423_v1.md#the-ring-over-one-group) | Expression costs, admissibility, common copies and inclusions. |
| [Finding](#finding) | [C468](../../claims/Yin_C_A0468_v1.md#statement) | Regularized comparison (1) and lamp specialization. |
| [Finding](#finding) | [C675](../../claims/Yin_C_A0675_v1.md#maps-between-subspaces) | Triangular maps on supports and shear calculation. |
| [Finding](#finding) | [C1065](../../claims/Yin_C_A1065_v1.md#finite-projections-and-central-cuts) | Extension of a polar partial isometry in a finite algebra. |
| [Finding](#finding) | [C2523](../../claims/Yin_C_A2523_v1.md#statement) | Single height, rational covolume and exact minimum at zero. |
| [Finding](#finding) | [C2523 lamp matrix](../../claims/Yin_C_A2523_v1.md#the-heights-and-the-minimum) | Zero logarithm from the product of lamp differences. |
| [Finding](#finding) | [C2535 definitions](../../claims/Yin_C_A2535_v1.md#definition-of-the-measured-determinant-condition) | Bernoulli shift, action ring and trace. |
| [Finding](#finding) | [C2535 conclusions](../../claims/Yin_C_A2535_v1.md#conclusions) | Cyclic sign, selected nonsofic examples and tower quantifiers. |
| [Finding](#finding) | [C2443](../../claims/Yin_C_A2443_v1.md#the-commutator-with-one-lamp) | Comparison for bounded approximants in specialization. |
| [Finding](#finding) | [C2396](../../claims/Yin_C_A2396_v1.md#recovering-one-separated-coefficient) | Comparison for principal sampling only. |
| [Finding](#finding) | [C587](../../claims/Yin_C_A0587_v1.md#interpolation-with-one-infinite-cyclic-coordinate-at-every-site) | Interpolation identity and Haar difference integral. |
| [Finding](#finding) | [C2536](../../claims/Yin_C_A2536_v1.md#statement) | Conditional consequence for graphs with the stated vertex and edge hypotheses. |
| [Finding](#finding) | [HS07](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Affiliated multiplicativity, integrability and matrix normalization. |
