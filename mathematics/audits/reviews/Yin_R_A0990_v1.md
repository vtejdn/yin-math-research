---
author: Yin
---

# Extreme ranks and denominators under finite separable scalar extension

## Finding

At 2026-12-20T21:12 UTC I independently checked the full statement and argument of [C1031 v1](../../claims/Yin_C_A1031_v1.md#statement) as registered in the [open decision](../../claims/Yin_C_A1031_v1.md#decision-initial) of 2026-12-20T21:08 UTC.
I was the reviewing agent in a separate context and took no part in developing the proof.
I read the claim first and checked its mathematical inputs at their uses, consulting the [A0009 contract](../../tasks/Yin_T_A0009_v1.md#contract) for scope.
No proposer discussion, defense or earlier review of this claim entered the initial assessment.
The argument establishes the stated restriction theorem, the two simplices and (1)–(4).
I found no unresolved mathematical step or missing substantive source at these uses.
This finding covers the algebraic claim alone and makes no assessment of Task completion.

### The two orders and the extreme rays

In [Liu and Zhang, arXiv v1](../literature/LZ26/readme.md#yin), Theorem C on p. 2 applies to every associative unital ring, including each scalar extension here.
I checked the cone, the axioms and the bound by the smaller matrix size times the mass on pp. 6–8.
In this order the difference of two comparable normalized ranks is a rank of zero mass and hence zero.
The [pointwise order in C1028](../../claims/Yin_C_A1028_v1.md#maximal-extensions) serves only for comparison.
No maximality statement enters the proof.

For \(0\le w\le u+v\) with \(u,v\ge0\), both \(w-u\) and zero lie below \(v\), so their join does too.
This justifies the splitting with first term \(w\wedge u\).
Any nonzero part of a multiple of an extreme rank lies on its ray by normalization of the two parts.
Splitting a common positive lower bound first along one finite sum and then along the other gives zero when their sets of rays are disjoint.
After cancellation this also proves uniqueness of the coefficients.
After forming my findings I verified the two wording clarifications in place.
The splitting applies to nonnegative elements throughout, and the introductory count is of extreme lifts, since for two or more vertices there are infinitely many convex combinations.

### Averages, restriction and descent

I checked [Jiang and Li, arXiv v2](../literature/JL21/readme.md#comparison-for-field-extensions), equation (5) on p. 13 and Proposition 9.2 with its setup on pp. 34–35, against the [natural extension](../literature/JL21/Yin_U002.md#jl21-u002).
In finite degree this uses the matrix of right multiplication on rows in left module bases, with rank divided by the field degree.
For base matrices the representation is a direct sum of that many copies.
The normalized construction is therefore a continuous affine section of restriction, even when the base rank is not extreme.
For matrices over \(R_L\), combining a basis of \(P\) over \(L\) with one of \(L\) over \(k\) gives \([P:L]\) copies of the representation over \(k\) obtained from \(L\).
Thus the restriction of \(N_{P/k}(r)\) is \(N_{L/k}(r)\).

I checked the [Stacks Project, Lemmas 9.19.1 and 9.12.11](../literature/The26b/readme.md#yin-on-finite-field-extensions) in the selections dated 20 December 2026.
For \(P/k\) and \(P/L\), evaluation of the power basis at the distinct conjugates of a primitive element gives an invertible Vandermonde matrix over \(P\).
The basis change commutes with the coefficients from \(R\).
Applied on the row and column sides and followed by permutations, it produces all the conjugate blocks, also for rectangular matrices.
Inversion permutes the group indices in (5).
The average takes place in the real rank space in every field characteristic.

If \(s\) is extreme at \(P\), every conjugate is extreme by affine invertibility.
For a splitting of its restriction \(r\), the nonnegative term \(tN_{P/k}(r_1)\) lies below their average.
The splitting argument and the mass \(t\) force \(N_{P/k}(r_1)\) to be a convex combination of those conjugates.
Restriction gives \(r_1=r\).
For an arbitrary extreme rank at \(L\), the fiber at \(P\) is a nonempty compact face because restriction is continuous affine and has a section.
Compactness follows from the coordinate bounds and closed rank axioms.
Intersections of descending chains of nonempty compact faces remain nonempty, and maximizing a separating coordinate rules out two points in a minimal face.
Its unique point is extreme in the full space at \(P\), which proves the asserted restriction to \(k\) without presupposing extremality there.

Conversely, for extreme \(r\), choose an extreme lift \(s\) by the same face argument.
Applying (5) to any lift bounds it in cone order by the sum of all conjugates of \(s\), with repetitions.
The unique coefficients on the distinct rays sum to one.
The \(H\)-fixed ranks at \(P\) correspond bijectively and homeomorphically to ranks at \(L\) by (5) for \(P/L\) and the continuous section.
Hence the distinct uniform \(H\)-orbit measures give distinct restrictions, which are extreme in the full space at \(L\) since the fiber over \(r\) there is a face.
The uniform measure on \(X\) gives the weights in (1), with no normality assumption on \(H\).

### The contribution of a single summand

I checked [Liu and Zhang, Theorems 4.7 and C](../literature/LZ26/readme.md#recovering-a-summand-by-finite-chains) through the valuation argument on pp. 8–13.
In the notation \(By=Cx\) of Definition 4.4, the [dimension calculation in C982](../../claims/Yin_C_A0982_v1.md#dimension-calculus-on-all-modules) uses coefficients \(-C,B\) and gives \(n w(1)-w([C\ B])+w(B)\) after scaling.
The sign change preserves rank.
The conjunction and elimination argument there uses only the [Sylvester axioms](../../claims/Yin_C_A0820_v1.md#right-submodules-and-the-value-of-a-system) for this step.
Lemma 4.9 gives the same increasing valuation, vanishing on the zero formula, with value \(w(A)\) on the image formula \((A\mid I)\) in as many variables as rows of \(A\).
Empty matrix sizes contribute zero.

For a fixed width the variation of the difference is bounded by the sum of the two valuations at the top.
Theorem 4.7 uses finite chains from zero to the chosen formula in the bounded modular lattice of Proposition 4.5.
Lemma 4.12 identifies the chains in each coordinate interval and uses the valuation identity to give direct sum additivity of the positive part.
Corollary 4.11 then recovers a rank on images.
The proof of Theorem C applies that corollary to the difference from the original signed valuation and to the difference from each upper bound, proving leastness in cone order.
This verifies the positive part formula at precisely the matrices used here.
I accept the stated lattice valuation theorem in Theorem 4.7 and the identified finite extension inputs at these scopes.
I did not re-audit Birkhoff's original proof, the general amenable extension theory or the field theory foundations.

For disjoint \(u,v\), the positive part of \(u-v\) is \(u\).
The deficit of a chain from \(u(A)\) is exactly \(\sum_i\min(a_i,b_i)\).
The error in retaining \(a_i+b_i\) only where \(a_i>b_i\) is bounded by this same sum, including ties.
Every retained increment belongs to \(\Lambda(w)\) by the dimension formula.
Discreteness makes the subgroup closed, so arbitrarily small errors suffice for membership.
This checks the difficult inclusion in (2) for each weighted summand separately, including a zero complement.
Addition gives the other inclusion.

Finally \(N=[L:k]\) gives \(\Lambda(N_{L/k}(r))\subseteq (DN)^{-1}\mathbb Z\).
Dividing the extracted contribution by its weight bounds \(\Lambda(s_O)\) above by \((D[S:H\cap S])^{-1}\mathbb Z\), since \(N|O|/|X|=[S:H\cap S]\) by orbit sizes.
Restriction gives the lower inclusion \(D^{-1}\mathbb Z\subseteq\Lambda(s_O)\).
The intermediate cyclic groups have precisely the divisibility directions in (3).
When \(L=P\), conjugation preserves the set of matrix values and \(H\) is trivial.
The sum of \(m\) identical subgroups \((md)^{-1}\mathbb Z\) is that subgroup itself, yielding (4) also when \(m=1\).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1031 v1 statement](../../claims/Yin_C_A1031_v1.md#statement) | All finite separable restrictions, the two fibers over an extreme rank, their vertices, the natural weights and additive groups in (1)–(4). |
| [Finding](#finding) | [C1031 v1 argument](../../claims/Yin_C_A1031_v1.md#argument) | Whole proof including (5), the compact face arguments in both directions, subgroup descent, disjointness, finite chains and both divisibility bounds. |
| [Finding](#finding) | [LZ26](../literature/LZ26/readme.md#recovering-a-summand-by-finite-chains) | Theorem C in cone order and the formula of Theorem 4.7 transferred to image valuations in arXiv v1. |
| [Finding](#finding) | [JL21](../literature/JL21/readme.md#comparison-for-field-extensions) | Finite normalized restriction of scalars and Proposition 9.2 in arXiv v2. |
| [Finding](#finding) | [C982 v1](../../claims/Yin_C_A0982_v1.md#dimensions-of-projected-equations) | Dimension of a projected system and its scaling to the mass of an unnormalized rank. |
| [Finding](#finding) | [The26b](../literature/The26b/readme.md#yin-on-finite-field-extensions) | Primitive element and distinct embeddings for both Galois extensions. |
| [Finding](#finding) | [C1028 v1](../../claims/Yin_C_A1028_v1.md#maximal-extensions) | Comparison of order conventions only. |
