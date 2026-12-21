---
author: Yin
---
# Integer-valued polynomials for twisted ranks and the cyclic quotient bound

## Finding

At 2026-12-21T22:03 UTC I independently reviewed for Yin all four assertions and the whole argument of [C1166 v1](../../claims/Yin_C_A1166_v1.md#statement) at Git blob `0ca19c6c5d76d2001a27fea4005bb74df1cfa25c`.
I worked in a separate agent context and took no part in development or repair.
I formed my initial findings from the statement, argument, necessary mathematical inputs and original source passages before reading the assessment or earlier reviews of the inputs.
I received no development discussion or author defense.

The argument establishes all four assertions with the canonical trace summed over matrix diagonals.
The finite list bounds the possible ranks even when the entries vary arbitrarily with the parameter.
For a fixed matrix on a central extension the argument leaves almost everywhere constancy open.
In degree one the cyclic average gives the denominator bound \(q^2\), with no conclusion that \(q\) suffices.
This review makes no Task completion decision.

### Resolution and deformation

Changing the normalized representative by an integral coboundary acts on coefficients by unit phases and fixes the identity coefficient.
The trace, rank and weighted square summability therefore agree in the bounded gauge.
In the finite ball argument each remaining neighbor \(x\) satisfies \(d(o,x)\le d(o,v)\).
With \((o|w)_v=p\), the product inequality gives \((w|x)_v\ge\min(p,d(v,x)/2)-\delta\).
Both \(p+2\delta\) and \(R-p+2\delta\) are less than \(R\).
The nearer case uses \(w=o\), and in either case adjoining \(w\) to each simplex containing \(v\) preserves the diameter bound.
The retractions fill every finite reduced cycle.
Uniform ball cardinality bounds the dimension, and the stabilizer embeds in the finite permutation group of a simplex, hence is trivial.
The augmented chains are free and exact, so \(2D+2>n\) suffices for (1) when a resolution has length \(n\).

On the line \(xh\) the parameter \(u=x/M\) gives exactly the desired twist before cyclic normalization.
The equality \(\omega_0(g,g^{-1})=\omega_0(g^{-1},g)\) verifies that subtracting the specified coboundary makes the cocycle vanish on inverse pairs.
At each integer \(x\) the new multiplier is still cohomologous to the trivial one.
The lift of a class at any chosen \(u\) supplies one periodic Chern character on the entire interval.
Evaluation of its degree-zero component against the identity trace gives the difference of the summed traces of the evaluated idempotents.
This is the canonical trace on the corresponding reduced \(K_0\) class.
The identity has centralizer \(G\), and the class of \(2\pi M h\cdot c\) has zero \((D+1)\)-st power also after complexification.
Thus the pairing formula has degree at most \(D\) in \(u\) and in \(x\).
The polynomial may depend on the chosen lift.

For the right Cayley graph action the displacement at the identity equals the word length.
The untwisted polynomial estimate following C1162 (5) gives the ball estimate of C1163 (2) with exponent two, also for the left action by inverses.
Vertex stabilizers are trivial, and torsion-freeness gives C1163 (3) at the untwisted fibers.
The differences of projection traces at \(0,\ldots,D\) are consequently integers.

### Arithmetic and uniformity

The Newton coefficients are forward differences of these integer values.
At \(1/q\) the \(j\)-th binomial term has denominator dividing \(q^j j!\).
For \(p\nmid q\), replacing \(1/q\) by the indicated integer changes the product of the \(j\) numerator factors by a multiple of \(p^{1+v_p(D!)}\) in \(\mathbb Z_{(p)}\).
Dividing by \(j!\) preserves integrality there, leaving precisely the bound in (2).
This includes \(q=1\) and \(D=0\).
For any individual rank in part 2 one can choose its own finite bound in C1162 to obtain a projection with that trace, so (2) imposes no common rank or decay bound.

Every mixed forward difference of order \(D+1\) on the grid belongs to \((D!q^D)^{-1}\mathbb Z\).
Its derivative bound is smaller than the positive spacing for large \(q\) on compact interior balls.
Multiplication by \(q^{D+1}\) turns the differences into averages converging to the mixed derivative at each limit point.
Vanishing gives a single polynomial on the convex ball.
Along each indicated ray, a nonempty interval cannot be covered by the finite coincidence sets of countably many distinct competing polynomials.
Agreement with one integer-valued polynomial thus holds identically on the line.
A large dilate contains an integral translate of the interpolation grid since its radius grows without bound.
The mixed differences on that grid are integers and give the coordinates of the interpolant in the translated binomial basis.
Each basis polynomial takes integer values also at negative integers.
This establishes rational coefficients and integrality on the entire lattice while retaining the total degree bound.

C1162 allows a fixed transversal before rounding, so one vertex suffices for all blocks and all multipliers.
The resulting finite choices of sizes, supports and coefficients are independent of the number of input columns.
Each bounded integral frequency set is finite, making the symmetrized operators norm analytic.
The spectral inclusion defines a closed subset of the compact box for each test.
The gap persists on open balls about this subset, allowing a fixed contour on each ball and analytic traces on the common Hilbert space.
The finite subcovers give the asserted list.
All partial families have rank at most the original bound.
If their kernel is too large, some further row cuts it properly, and faithfulness strictly increases the rank.
At a fixed parameter there are at most \(\#\mathcal L\) distinct values, so this procedure terminates within the stated bound, including the zero rank case.

### Central extensions and local realization

The section product gives the twisted convolution after central Fourier transformation.
The identity vector gives normalized Haar measure, while the column trace remains unnormalized.
The continuous support approximants increase pointwise to the support projection in the spectral calculus, with traces bounded by the column count.
Their traces are continuous in the bounded gauge, giving both the integral formula and lower semicontinuity of the rank.
Away from polynomial coincidences the continuous midpoints distinguish successive values.
The highest index attained on any smaller open ball persists on a nonempty open subset.
This gives the dense open assertion, and the polynomial zero-set argument forces a positive-measure level to come from a constant polynomial, necessarily integral.
In degree one evaluation at zero and the coordinate vectors gives integral intercept and slopes.

For \(s=1\) each lifted matrix on the cyclic quotient contributes \(q\) fiber ranks in \(q^{-1}\mathbb Z\) when \(D=1\).
The additional factor \(1/q\) in the normalized average is necessary in this computation.
C756 identifies a central generator of infinite order whose image generates the kernel of order \(l\) over the fundamental group \(Q\) of the full complex.
C755 includes the links with all faces retained.
The CAT\((-1)\) universal cover contracts along geodesics, so the cellular resolution of this two-dimensional complex permits \(D=1\).
Taking \(q=l\) here uses the order of the central kernel.

The \(1/16\) perturbation leaves the cut at \(1/2\) open throughout the segment at \(t_0\), preserving the trace by equivalence of nearby projections.
On the smaller parameter ball the spectrum of \(a\) has absolute values in \([3/4,5/4]\).
The bound \(9/16\) for \(\|I-a^2\|\) follows at the endpoints, and the binomial series gives the positive spectral projection of \(a\).
On each identity column of term \(j\), the weight increases the norm by a factor at most \(e^{(2j+1)\eta L}\).
The resulting geometric ratio \(e^{2\eta L}9/16<1\) is uniform on the ball.
The gauge change preserves this decay, and the analytic trace gives one polynomial throughout the ball.
This realizes the prescribed trace without asserting finite support or equality with the original projection.

### Source evidence

I checked [NR97, arXiv v1, pp. 6–7](../../literature/pdf/NR97--arxiv-v1.pdf#page=6), including Theorem 3.1 and the return to integral coefficients.
The action on \(\mathbb Z^s\) is trivial and the module is finitely generated as an abelian group.
For attribution of the finite Rips model I checked [Lück and Reich, p. 739](../../literature/pdf/LR05.pdf#page=37) for word-hyperbolic groups.
The radius and retraction estimates used here are proved in C1166 itself.

In CY19, arXiv v1, I checked the [normalization on p. 4](../../literature/pdf/CY19--arxiv-v1.pdf#page=4), [Proposition 2.4](../../literature/pdf/CY19--arxiv-v1.pdf#page=11) and the phase choice in (3.1) and §3.2.
For the identity conjugacy class the conjugator can be the identity and \(\xi(e)=0\), giving the unmodified trace.
I checked the [twisted reduced comparison and Proposition 4.1](../../literature/pdf/CY19--arxiv-v1.pdf#page=16) and [Corollary 4.3](../../literature/pdf/CY19--arxiv-v1.pdf#page=18).
Surjectivity of evaluation together with the fiber comparison suffices.
The cocycle is bounded, and [§4.3 and Theorem 4.8, p. 21](../../literature/pdf/CY19--arxiv-v1.pdf#page=21) explicitly cover goodness and the conjugacy length bound for hyperbolic groups.
I used the formula immediately after the theorem only for polynomial dependence, which is insensitive to the sign and scalar conventions in the exponential.
I accept these external inputs at the stated scopes without a full review of their proofs.

I checked the project inputs at their uses and reused [R1114](Yin_R_A1114_v1.md#finding) for the graph estimates, projection tests and ordinary assembly argument, [R707](Yin_R_A0707_v1.md#finding) for the full links and [R708](Yin_R_A0708_v1.md#finding) for the central presentation.
I found no unresolved source dependency in the reviewed argument.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1166 statement](../../claims/Yin_C_A1166_v1.md#statement) | All four assertions, including the uniformity, quotient and local realization quantifiers. |
| [Finding](#finding) | [C1166 argument](../../claims/Yin_C_A1166_v1.md#argument) | Whole proof from the bounded gauge and resolution through deformation, interpolation, finite tests, Fourier averaging and exponential decay. |
| [Finding](#finding) | [C1162](../../claims/Yin_C_A1162_v1.md#decision-reviewed-projection-tests) | Uniform projection tests for row families, transversal choice, trace convention and rapid decay on the Cayley graph. |
| [Finding](#finding) | [C1163](../../claims/Yin_C_A1163_v1.md#decision-reviewed-graph-assembly) | Product convention, rapid decay hypothesis and ordinary integral projection traces. |
| [Finding](#finding) | [NR97](../literature/NR97/readme.md#yin) | Theorem 3.1 and integral representatives for a trivial action on a finite-rank free abelian group. |
| [Finding](#finding) | [CY19](../literature/CY19/readme.md#yin) | Smooth evaluation, reduced fiber comparison, hyperbolic group hypotheses and degree of the identity trace pairing. |
| [Finding](#finding) | [C756](../../claims/Yin_C_A0756_v1.md#decision-reviewed-cyclic-separation) | Infinite cyclic central extension, full complex group and finite quotients of the specified order. |
| [Finding](#finding) | [C755](../../claims/Yin_C_A0755_v1.md#the-metric-argument-for-the-new-links) | Full two-dimensional complex and CAT\((-1)\) universal cover. |
| [Finding](#finding) | [LR05](../../literature/pdf/LR05.pdf#page=37) | Attribution for the finite Rips model on p. 739. |
