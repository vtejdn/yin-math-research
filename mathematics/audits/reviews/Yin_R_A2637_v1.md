---
author: Yin
---

# Independent review of the fixed ring and its changing markings in C2655

## Finding

At 2026-12-31T02:37 UTC I found the full statement of C2655 v1 supported by its argument at the interfaces checked below.
I reviewed it as a separate agent for Yin, outside proof development, with the fixed mathematical texts, the A0006 v2 contract and the applicable rules.
I received no prior findings, development discussion or defense of the argument.
The quantifier on \(b\) is existential.
The orbit list fixes \(b\), the ring \(S\) and both matrices before \(N\) varies.

### The fixed ring and the formal series

C1114 supplies its unconditional finitely presented group and positive injective scalar.
Its bound integrates to infinity since \(\int^\infty t^{-1+10^{-10}}\,dt\) diverges.
The direct product adds only torsion of exponent two, and cyclic reduction in the free products keeps this bound.
Eliminating the second copy in the extension leaves \(j^2=1\) and the two commutations with \(A,B\) as the only extra relations involving \(j\).
Thus neither free factor of the extension contains an element of order four.
Reduced words containing a syllable from either numbered copy change under the swap, so the fixed group is precisely \(F(A,B)\).
Disjoint orbit supports give the asserted orthogonal basis, and the sum of integral coefficient squares of a unitary forces a single signed fixed label.

For a primitive cycle of length \(l\), weight \(w\) and finite product order \(h\), exactly \(l\) rotations contribute at each repetition \(hj\).
The denominator \(lhj\) in the trace exponential thus gives the exponent \(1/h\) of C2652 (4).
This computation works in the ambient commutative rational algebra, even with zero divisors.
A fixed primitive class admits only a zero or half rotation under the swap, since twice that shift fixes the list.
The former gives a product in the free subgroup, while the latter gives \((gj)^2\) for the first half product \(g\).
Order two is impossible in both cases.
Hence the two equal square roots for each paired class multiply to \(1-w^2t^{2l}\).
The identity classes give \(1-wt^l\) and infinite orders contribute nothing.
Each degree uses finitely many factors and inversion preserves coefficients in \(D\) because the constant term is one.
Only the coefficients on a swap orbit in a given entry are identified.

### The two matrices

Right cosets preserve the regular laws of both copies.
The factorization \(V=z_1(1-z_1^{-1}z_2)\) reduces its singular law to \(|1-e^{i\theta}|\) for uniform angle, with zero kernel and mean logarithm zero by the integral of \(\log(2\sin(\theta/2))\).
In particular \(L^*L=2\operatorname{diag}(1,V^*V)\), giving full logarithm \(\log 2\) with the summed trace.
The polar isometry of \(L\) has full initial and final projections by finiteness and faithfulness, so \(L^*\) is injective too.
The row exchange cancels the diagonal exchange in \(M(Y)\), and compression preserves positivity.
Since the range of \(L\) is dense, the diagonal operator and its product on the right by \(L\) have the same closed image \(E\).
The restriction \(L^*|_E\) is injective, so its polar isometry identifies \(E\) with \(\overline{L^*E}\) and preserves trace dimension.
Thus the two copies of four times the subgroup average projection give rank \(2/4\).
For \(Z\) all three factors are injective and bounded, so the full determinant multiplicativity in C513 applies even when the middle logarithm is \(-\infty\).
Its sum with \(2\log 2\) is also the omitted logarithm of \(Z\).

### The free interval and the bounds

The finite orbit list covers all nonconstant terms of both matrices and recovers generators of both copies when the two labels of each pair are used separately.
Multiplication by the fixed outside words preserves orbit size two and is reversible using \(A,B\) and their inverses.
Each original sum costs \((8i-2)N+3\) letters, giving the asserted upper bound since the entries are integral linear combinations of sums and constants.

Collecting powers of \(A\) gives the height kernel decomposition by free product normal form.
For \(0\le h<N\), the indices \(jN+h\) separate the outside factors and the \(B_h\), including when \(N=1\).
At each height the replacement of \(L_i\) is invertible with all the right factors and \(\Delta_h\) fixed.
The fold is injective on each conjugate of a factor since its restriction there is the original identification followed by conjugation.
Thus the nonidentity \(k_i\) in its kernel has infinite order.
Between successive distinct indices the words \(R_iR_j^{-1}\) separate nonzero powers of the \(k_i\) in reduced form.
The resulting conjugates therefore form a free list independently of the new left letters and \(B_h\).
Multiplying each by the corresponding new left letter is an invertible free basis change.
Disjoint heights give the full list required by C2654.

Nonzero height excludes torsion.
At zero height a nonempty freely reduced word of length below \(N\) uses at most \(N\) consecutive positions, translatable into the free interval.
The collected word remains nontrivial there since the same collection in the free model represents the original reduced word.
This proves convergence of the markings.
With \(W=N\) and \(1+2b\) height-zero letters, C2654 gives all three strict thresholds and the bound \(4lr/(N-2l)\) for the input law of total mass equal to the column count, including the constant case \(l=0\).
Expansion of sums and adjoints preserves the length bound and integrality when required.
For \(r=2\), length below \(N/6\) would force both integer rank and the integral determinant sign, ruling out such an integral expression for either witness.

### Scope and sources

I found no missing substantive source input in the argument at the level of the listed dependencies.
I checked their stated uses, including the full determinant result attributed in C513 to Haagerup and Schultz, without independently auditing their upstream proofs or external editions.
The comparison to C2208 applies in particular to its integer-rank cases with trivial or infinite cyclic \(H\).
The present witnesses require growing word lengths in these markings, and the ambient group has involutions.
This finding leaves the torsion-free part of A0006 v2 open and supplies no completion review.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2655 v1 statement](../../claims/Yin_C_A2655_v1.md#statement) | All quantifiers, formal series, ring and group properties, witnesses, marking assertions and bounds. |
| [Finding](#finding) | [C2655 v1 argument](../../claims/Yin_C_A2655_v1.md#argument) | Entire proof including the swap, cycle pairing, operator construction, free interval and applications. |
| [Finding](#finding) | [C2652 v1 primitive cycles](../../claims/Yin_C_A2652_v1.md#primitive-words-and-finite-orders) | Formula (4) and its extension to the stated coefficient rings. |
| [Finding](#finding) | [C1114 v1 statement](../../claims/Yin_C_A1114_v1.md#statement) | Unconditional group, finite orders, scalar injectivity and divergent logarithm. |
| [Finding](#finding) | [C513 v1 logarithmic ring](../../claims/Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) | Full determinant multiplicativity and the injective bounded case with summed trace. |
| [Finding](#finding) | [C2654 v1 statement](../../claims/Yin_C_A2654_v1.md#statement) | Height hypothesis, rank, integral sign, singular masses and uniform distribution estimate. |
| [Finding](#finding) | [C2208 v1 simultaneous tests](../../claims/Yin_C_A2208_v1.md#the-simultaneous-tests) | Comparison with its global integer-rank cases only. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace convention, individual divergence, template and torsion-free limits only. |
