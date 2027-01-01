---
author: Yin
---

# Cyclic dyadic denominators and the difference of two tensor lattice indices

## Finding

At 2027-01-01T21:24 UTC an isolated agent for Yin independently checked the entire statement and argument of C2962 v1.
The reviewer had no part in developing the proof and received the fixed mathematics, the A0006 v2 contract and the cited inputs without prior findings, assessments or development discussion.
The argument establishes all three assertions at their stated scope.

### The two indices

The normalization from C2960 is \(1/(Nd^N)\) on the same integer lattice for both families.
The sum for the two constant paths lies between the original lattice and the full sum, so subtraction of the normalized logarithms gives exactly \(e_N\).
In Smith coordinates the left unimodular maps preserve the identity choices and the right maps preserve the domain lattices.
Clearing denominators and taking a gcd in each coordinate allows a different maximizing path at each prime.
Uniform tensor coordinates therefore give independent draws of the Smith entries even when the orthogonal is repeated.
The full cube gives \(\mathbb E X^+\) at that prime and the constant paths give \(N^{-1}\mathbb E(\sum_i X_i)^+\), as in C2961 with \(U=M,V=I\).
Only finitely many primes enter.

In the original orthonormal integer coordinates transposition preserves the Smith entries and inversion reverses and reciprocates them, so the signed law is symmetric.
This uses more than the zero mean in a general lattice basis.
Each denominator contributes one cyclic summand and the number divisible by \(p\) equals the dimension modulo \(p\).
Consequently \(\Pr(X\ne0)\le 2k(M)/d\) and each strictly positive magnitude has mass at least \(2/d\).
The difference at \(p\) is half the decrease in expected absolute value upon averaging \(N\) draws.
The average of the leave-one-out means is the full mean, giving monotonicity of the difference by convexity.
At \(N=2\) opposite signs yield \(\mathbb E\min(|X_1|,|X_2|)/4\) after averaging, at least \(\mathbb E|X|/(2d)\) by matching magnitudes.
For the upper bound each term of the smaller sign sum is covered by its minima with the opposite list.
The \(\binom N2\) unordered pairs each contribute at most \(\Pr(X\ne0)\mathbb E|X|/2\) before division by \(N\).
Summing gives (1) since \(c(M)=\sum_p\mathbb E|X|/2\).
The bounds coincide at \(N=2\) for a nontrivial cyclic group, and both costs vanish for a trivial group.

### Products, insertions and uniformity

In \(H=(\Lambda+U\Lambda+UV\Lambda)/\Lambda\), the map \(x+\Lambda\mapsto Ux+(\Lambda+U\Lambda)\) from \(\mathcal D(V)\) onto \(H/\mathcal D(U)\) is well defined since \(U\Lambda\) vanishes in the target.
Surjectivity follows because the classes of \(UV\Lambda\) generate the target.
Orders multiply in this extension and generating sets lift after adjoining generators of the kernel.
Passing to \(\mathcal D(UV)\) cannot increase the maximum dimension of the subgroups killed by a prime, which equals the generator number by the cyclic decomposition.
Transposition preserves the denominator data for inverses of orthogonals.
Each reflection costs a factor two in order, and odd intersections make every intermediate scalar in the reduced product nonzero modulo two.
The end vectors and signed permutation then give an odd entry after scaling by \(2^h\), forcing a column of order \(2^h\) and saturating the order bound.

The two normals in C2870 have inner product \(1/4\), so a rational multiple of \(\pi\) for their angle would make \(1/2\) an algebraic integer.
The resulting dense rotation circle, the exponential product limit and the signed average isolating a skew coordinate pair give every coordinate rotation in the closure in dimension at least five.
Diagonal signs supply the remaining orthogonal factors.
Moving permutations to the end preserves the allowed signed normals.
The exchange graph is connected and a triangle changes walk parity, even for coincident endpoints.
An odd walk leaves an even number of internal vertices.
Repeating each consecutive internal pair a positive number of times preserves the first and last supports and the three-point intersections at all new joins.
Compactness gives such positive powers arbitrarily near the identity, with errors summable over this fixed finite insertion.

Take \(a=\lceil 5/m\rceil\), \(m_0=am\) and \(q=ak\).
An initial word with \(h>0\) reflections and a fixed insertion with \(s\) reflections at each join give \(kh+(k-1)s\) reflections, hence \(c\le(h+s)\log 2/m_0\).
Only original block diagonal factors conjugate the insertions when their order is retained.
Thus each \(y_i\) is supported on blocks \(i,i+1\), and among the later changes only \(y_{i+1}\) can meet these blocks.
Writing \(Y^2=\sum_i\|y_i\|^2\), the displayed recursion gives \(Y\le\tau(\sqrt 2\|x\|+Y)\).
The overlap bound \(\|\sum_i y_i\|\le\sqrt 2 Y\) yields the claimed \(2\tau/(1-\tau)\) error independently of \(k\).
The direct sum of the initial errors has norm below \(\epsilon/2\).
For \(k=1\) there is no join, and a signed permutation needs no insertions for any \(k\).
Taking the largest bound over distinct entries, keeping the identity fixed and applying subadditivity to words gives (2) uniformly in \(q,l,N\), including the empty word.

### Different factors and source scope

The rotation in C2951 is the special case \(t=1/N\) of the displayed formula.
Direct substitution of \(t=\tan(\theta/2)\) verifies the general form, with the missing half-turn integral.
Rounding \(r\) gives parameter error at most \(b/(2(bn+1))\) and the displayed denominator is \(1\) modulo each forbidden prime.
The initial empty product \(b=1\) is allowed.
Finite products approximate the desired orthogonals by continuity, with signs alone sufficient in dimension one.
Products and transposes preserve the prime exclusions for words of arbitrary length.
At each prime every factor except possibly one is invertible over the local integers because its inverse is its transpose.
The two maxima thus agree in every tensor coordinate, and equality of the finite indices implies equality of the nested sums.

The cited project passages supply the stated conventions and constructions at the scopes below.
The review found no missing substantive source input and used ordinary integer matrix reduction and finite abelian group arithmetic as background.
It did not audit unrelated upstream results or minimize either index over lattices.
The assertion of arbitrarily small differences concerns prescribed finite length and tensor order, without asserting small individual indices or exact preservation of relations.
This finite-dimensional result resolves neither the determinant-class nor the uniform lower-bound questions of A0006 v2.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2962 v1 statement](../../claims/Yin_C_A2962_v1.md#statement) | All bounds, approximation quantifiers and exact equality for different factors. |
| [Finding](#finding) | [C2962 v1 argument](../../claims/Yin_C_A2962_v1.md#argument) | Whole proof including product arithmetic, density, uniform operator norm and prime exclusions. |
| [Finding](#finding) | [C2960 v1 product lattices](../../claims/Yin_C_A2960_v1.md#lattices-on-the-full-product) | Fixed-lattice index and normalization for the two path families. |
| [Finding](#finding) | [C2961 v1 constant paths](../../claims/Yin_C_A2961_v1.md#small-cost-without-small-ranks) | Rational Smith calculation on the integer tensor lattice. |
| [Finding](#finding) | [C2870 v2 plane rotations](../../claims/Yin_C_A2870_v2.md#realizing-plane-rotations-with-the-fixed-four-coordinate-operation) | Ordinary real generators and density for dimension at least five. |
| [Finding](#finding) | [C2951 v1 rotation](../../claims/Yin_C_A2951_v1.md#an-index-and-a-coefficient-of-a-polynomial) | Special rotation and its use in the rational parametrization. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Comparison of scope only, without a completion review. |
