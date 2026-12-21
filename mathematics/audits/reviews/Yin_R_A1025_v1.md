---
author: Yin
---

# Independent review of the interval of extensions at one inverse

## Finding

At 2026-12-21T10:54 UTC I found that the [argument of C1069 v1](../../claims/Yin_C_A1069_v1.md#argument) establishes its full [statement](../../claims/Yin_C_A1069_v1.md#statement).
I checked the working file with Git blob hash `5f303a5651baa4431ab533a8117417c1edd45056`.
Both localizations give the exact interval \([0,2]\) at \(X\), even for the adjoint symmetric examples.
This finding concerns the Claim alone.

I reviewed the mathematics for Yin in an isolated agent context and took no part in developing or repairing the argument.
I received the human objective, the fixed Claim, the scope of its inputs and the applicable rules.
I formed my initial findings from the mathematics before consulting the assessments and prior reviews.
I received no proof-development discussion, author defense or prior verdict on C1069.

### Growth on the localizations

Each evaluation preserves the involution and the two relations on \(b,c\).
In every matrix size the evaluated \(I+Y^*Y\) dominates the identity, so both universal extensions exist and agree on the image of the first localization in the second.
The normalized trace in C1059 gives \(L(F_N)/(N\log 2)\) because the amplification trace sums over the input coordinates.
In C1064 (4) the base \(I\) and \(k=1\) give the stated product bound after rescaling.
For sums the square bound and subadditivity of the gain cost at most an additional \(2m\log 2\), with \(m\) the evaluated input width.

Each inverse entry is a compression of a contraction, so it contributes \(O(N)\) for fixed size, regardless of earlier stages.
The rank-one terms contribute \(2N^2+O(1)\) each.
Every expression uses finitely many stages and operations, giving the required coordinatewise bound.
The common free ultrafilter therefore gives finite limits and preserves each comparison and direct sum simultaneously.
The identity value tends to zero, and rescaling changes the numerator by only \(O_F(N)\) at each fixed positive scale.
Adjoints preserve all nonzero singular values, and zero rows or columns contribute nothing to \(L\).

### Common polynomial limits

The sum estimate used in both directions controls the deletion of the bounded part even in the presence of cancellation.
For fixed degree \(k\), eventually both arcs between the sites have length greater than \(2k\), including when \(\lambda=0\).
Every contributing path through a site starts and ends in its radius \(k\) neighborhood.
Translation therefore gives two blocks whose coefficients are independent of \(N,\lambda\), with no requirement that the blocks coincide.

For each block \(D\), the eigenvalues of \(D^*D\) give \(L(D)=\log\det(I+D^*D)\).
Positivity for both signs of real \(t\) forces even leading degree \(h\) and positive leading coefficient wherever that coefficient is nonzero.
If the coefficient vanishes to order \(r\) at zero, its logarithm at \(q_N\) is \(-4rN+O(1)\).
The lower powers are thus negligible against the leading term, with relative error at most \(O(\exp(-N^2+4rN))\) when present.
The limit \(h/2\) includes constant determinants and empty blocks.
Adding the two limits gives the same integer for every \(\lambda\), and the generator estimates give \(0,1,1\) in the order \(s,b,c\).

### Range and continuity

The geometric series converges since \(2q_N<a_N\).
One shortest walk gives the lower bound even for antipodal sites, and the geometric tail starting at \(d_N\) bounds all walks from above.
Thus \(\log(t_N^2u_N)/N^2\) tends to \(2-4\lambda\).
The logarithmic estimate in C1069 bounds the error after taking the positive part by \(\log 2/(2N^2)\), including at \(\lambda=1/2\).
These ordinary limits cover the closed interval.

For \(P=(1-s)^*(1-s)\), the difference \(H^2-I=2P+P^*P\) supplies both lower bounds in C1064 and the contraction inequality after congruence by \(H^{-1}\).
Monotonicity and zero normalization force every invariant extension to vanish on this inverse.
The substitution by the right factor in C1062 gives the product inequality without adjoint symmetry, so nonnegativity and the two generator values exclude every value outside the interval.
The decomposition in C1062 commutes with restriction since the limit at zero is taken on each matrix.
It requires no inverse hypothesis.
Uniqueness in C1064 applies to the continuous scalar part on both localizations, where its value at \(X\) is zero.
Conversely adding that part to each constructed term gives a normalized extension.

For total dimension \(M_N=\lceil 2N^2/\log 2\rceil\), the actual trace weight \(N/M_N\) divided by the proposed weight tends to one.
The boundedness of each rescaled observation makes the rounding error tend to zero.
Finite intersections in the ultrafilter give pointwise closure on the localizations, while convergence on \(A\) is ordinary for every coordinate.
The finite-dimensional points satisfy continuity at scale zero individually, so uniqueness identifies their images with the indicated evaluations.
Already \(\lambda=0\) and \(\lambda=1/2\) give sequences with the same limit on \(A\) and different ordinary limits at \(X\), which rules out a continuous extension of the map.

### Input and source coverage

I rechecked the relevant arguments against [R1018](Yin_R_A1018_v1.md#finding), [R1020](Yin_R_A1020_v1.md#finding) and [R1022](Yin_R_A1022_v1.md#finding).
For each input I reproduced the reviewed hash by restoring the initial selector and omitting the later decision in memory.
The finite-dimensional trace formula, the decomposition and the uniqueness estimate C1064 (15) suffice at their stated scopes.
I found the source evidence adequate, including the [Lin06 inspection of §3](../literature/Lin06/Yin_U001.md#matrix-localization-and-fixed-ambient-closures) for the universal property.
The argument uses the usual choice of a free ultrafilter on the integers.
I did not re-audit external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1069_v1.md#statement) | Integer values on every rectangle, both exact ranges on both localizations, symmetry, closure and discontinuity. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1069_v1.md#argument) | Whole construction, bounds, polynomial limits, inverse entry, upper bound, decomposition and finite-dimensional approximations. |
| [Finding](#finding) | [C1059 definition](../../claims/Yin_C_A1059_v1.md#definition-of-the-spectrum-of-finite-systems) | Quadratic comparison, empty sizes, normalization, boundedness and pointwise topology. |
| [Finding](#finding) | [C1059 recognition](../../claims/Yin_C_A1059_v1.md#recognition) | Bounded quadratic points from normalized finite-dimensional traces, including the amplification factor. |
| [Finding](#finding) | [C1062 decomposition](../../claims/Yin_C_A1062_v1.md#the-limit-at-zero) | Invariant terms, unique splitting on arbitrary unital complex involutive algebras, converse and restriction. |
| [Finding](#finding) | [C1062 product inequality](../../claims/Yin_C_A1062_v1.md#subtracting-the-limit-preserves-comparison) | Product bound without adjoint symmetry. |
| [Finding](#finding) | [C1064 localizations](../../claims/Yin_C_A1064_v1.md#definition-of-the-extensions-and-continuity-at-scale-zero) | Inverse relations, both lower bounds and iteration. |
| [Finding](#finding) | [C1064 comparison](../../claims/Yin_C_A1064_v1.md#comparison-on-forms-bounded-below) | Gain subadditivity and product bound for the unnormalized logarithms. |
| [Finding](#finding) | [C1064 extension](../../claims/Yin_C_A1064_v1.md#the-extension-theorem) | Universal maps and uniqueness for the scalar and finite-dimensional points on both localizations. |
