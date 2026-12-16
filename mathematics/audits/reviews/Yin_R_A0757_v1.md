---
author: Yin
---

# Independent review of distant cosets and determinant loss

## Finding

At 2026-12-16T16:31 UTC I independently reviewed the [C805 v1 candidate](../../claims/Yin_C_A0805_v1.md#decision-initial) for Yin at Git blob `c631df5746a8fe8c36913fd55e353f4767ea8311`.
I worked in an isolated agent context and took no part in developing or repairing the proof.
I received the fixed object and scope without development dialogue, defenses or previous findings.
I checked the statement, argument and necessary mathematical inputs and reported my first findings before consulting earlier assessments and reviews.

The complete argument establishes all three conclusions and the fixed-input bound.
The counterexamples in part 3 require a family with unbounded \(\delta\log(1+L)\), whose existence remains open here.
Thus the result supplies a criterion for [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract).

### Short relations and the kernel

If coordinates from different added letters coincide, the two prefixes in \(J\) differ by a word in \(wH\) of length at most the original word length, using the inverse segment when necessary.
Below \(L\) this is impossible, so the total exponent of the last letter in a relator vanishes even when some coordinates repeat.
Forgetting \(t\) gives the reverse inclusion of relators.
For \(L=0\) the short relation condition is vacuous.
The kernel of projection onto \(J\) is free abelian, so no torsion is introduced over a torsion-free group.

The unitary \(a_o\) centralizes the subgroup algebra and the spectral projections and polar factors of its affiliated elements.
Consequently (4) applies even to unbounded \(D\).
The absence of fixed vectors for the bilateral shift and its adjoint gives both supports of \(1-t\) equal to one.
The two error terms have total rank at most \(\delta/8\) at each marking, leaving a rank difference of at least \(3\delta/4\).
The right coset decomposition preserves traces and supports for all subgroup inclusions here.

In the graph of the relative inverse of \(a\), the equation \(y=a^*w\) forces the initial support condition and \(a^*(ay-v)=0\) fixes \(ay\) on the final support.
Every \(v\) admits a lift, and iteration therefore gives one finite rational system depending only on the expression.
Projecting the doubled kernel onto \(x\) has image the entire affiliated kernel of \(F\).
Its kernel consists of two independent copies of the auxiliary solutions with input and output zero.
Their dimensions agree between markings in the common ambient algebra.
Polar decomposition of the coordinate map on the kernel gives the asserted dimension sum, and clearing denominators and square padding preserve the difference.
This proves (2) even before excluding \(L=\infty\), which would force the marked groups and their nullities to agree.
For a sequence with \(L\) tending to infinity, diagonal extraction gives the same limiting relators on both sides, with torsion-freeness preserved by each word power test.
If \(\delta\) stays bounded below by a positive constant, the uniform separation in (2) precludes convergence of both nullities to the limit value.

### Spectral estimates and determinant consequences

Choose the word length bound \(r\) to be a positive integer.
The degree \(2m\) test uses words of length at most \(4rm<L\).
Squaring the Chebyshev residual makes it nonnegative, equal to one at zero and bounded above by one throughout the spectrum.
The denominator at \(x=(B+u)/(B-u)\) gives the stated exponential bound on \([u^2,B^2]\).
For integral \(L\ge8r\), \(m\ge L/(4r)-1\ge L/(8r)\).
Taking \(C_P\ge\max(8r,4rB)\) bounds the error by \(4q(\delta/(4q))^2\le\delta/4\).
When \(u\ge B\) the entire nonzero mass at the second marking is at least the nullity difference.
The positive logarithmic integral is uniformly bounded, and \(\delta\log\log(4q/\delta)\) tends to zero as \(\delta\) tends to zero.
This gives the uniform constant in (3), including the second estimate for small \(L\).

If the loss is unbounded, one may select evaluations with negative logarithmic parts at least \(4^j\), allowing infinite values.
In C448 (7) the weights \(2^{-j-2}\) then give divergence despite the finite scale correction.
This step permits singular matrices.
The half-trace projection comes from the order-two group in the unrestricted case and from failure of [complex strong Atiyah](../../tasks/Yin_T_A0001_v1.md#contract) in the torsion-free case.
For the resulting individual matrix of nullity \(d\) and input size \(N\), C461 supplies a supplement of nullity \(N-d\).
The \(N\) free rows remove precisely the combined nullity and leave at least the original positive spectral mass below each threshold in \((0,1]\) for the resulting Gram matrix.
Integration gives the claimed injective example over a finitely generated group in the specified class.

### Fixed letters

In the nonempty case (1) gives \(p>0\) and \(\delta\le16p/15\).
The truncation leaves \(\operatorname{rk}F_-'\le(2/15+1/16)p<p/4\).
Intersecting its kernel with the selected singular subspace of \(P_0\) leaves dimension greater than \(5p/8\).
On this intersection \(F_+'=2a_vP_0\), so the spectral projection of \(|F_+'|\) on \((c,\infty)\) is injective there.
This gives a gap greater than \(p/16\) between the trace tests.
The normalized dilation trace averages the two equal resolvent contributions from \(X^*X\) and \(XX^*\).
The resolvent identity bounds the change of each test by \(\|X-Y\|_2/c\), so the common finite sum costs less than \(p/64\) per test.
A single polynomial approximation on the common bounded interval retains a strict difference.
Beyond its finite word length, every contributing word has zero exponent sum in the last letter, so changing that sign leaves both traces equal.
All choices here depend only on the fixed expression and its evaluation on the original letters.

### Sources and review scope

I checked the cited arguments and reused the unchanged coverage of [R359](Yin_R_A0359_v1.md#rank-filtrations), [R459](Yin_R_A0459_v1.md#finding), [R390](Yin_R_A0390_v1.md#injective-determinants) and [R403](Yin_R_A0403_v1.md#uniform-nullities) for their underlying inputs.
The [JZ19 inspection](../literature/JZ19/Yin_U001.md#regular-closure-definitions) covers the relative inverse conventions in Sections 3–4 of the journal edition, and the [Luc22 inspection](../literature/Luc22/Yin_U001.md#the-determinant-excludes-the-kernel) covers Definition 14.14 in arXiv v2 with zero omitted.
The projection comparison agrees with the nonnegative parameter convention in [R390’s check of Lück](Yin_R_A0390_v1.md#sources-and-limits).
I reused these source checks without a fresh audit of the original proofs.
C349 supplies the elementary Chebyshev calculation and C798 supplies a comparison of methods only.
I found no unresolved mathematical or source issue in the reviewed scope.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0805_v1.md#decision-initial) | The fixed candidate and its selected mathematical inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0805_v1.md#statement) | All hypotheses, (1)–(3), jump, determinant consequences in both classes and the fixed-input bound. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0805_v1.md#argument) | Entire proof including the two markings, graph kernels, moments, constants, individual consequences and approximation for fixed letters. |
| [Finding](#finding) | [C417](../../claims/Yin_C_A0417_v1.md#operations-and-limits) | Subadditivity and product bounds for affiliated ranks and compatibility with subgroup inclusions. |
| [Finding](#finding) | [C516](../../claims/Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | Equation (3) for a fixed rational expression, including nonunique auxiliary lifts. |
| [Finding](#finding) | [C448](../../claims/Yin_C_A0448_v1.md#individual-finiteness-forces-uniform-bounds) | Integration in (7) from the interval construction with a half-trace projection, allowing singular evaluations. |
| [Finding](#finding) | [C461](../../claims/Yin_C_A0461_v1.md#any-jump-and-an-injective-matrix-of-determinant-zero) | Order-two projection and unrestricted construction, exact nullity supplement and injective Gram reduction in both classes. |
| [Finding](#finding) | [C349](../../claims/Yin_C_A0349_v1.md#the-size-of-a-positive-regular-gap) | Chebyshev numerator and denominator estimates only. |
| [Finding](#finding) | [C798](../../claims/Yin_C_A0798_v1.md#decision-reviewed-binary-coset) | Comparison with the two representations in (8) agreeing on the stabilizer and the distinct growth hypothesis. |
