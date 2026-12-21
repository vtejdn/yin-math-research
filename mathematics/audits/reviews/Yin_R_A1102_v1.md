---
author: Yin
---
# Independent review of first moments on curves and a tower of lamplighter quotients

## Finding

At 2026-12-21T20:06 UTC I found that the [argument of C1149 v1](../../claims/Yin_C_A1149_v1.md#argument) establishes its full [statement](../../claims/Yin_C_A1149_v1.md#statement), including both cluster sets for the same tower and the moving-parameter assertion.
I checked the working file with Git content hash 4633d775890274a3d74668f80c5bd19396ee5269 for Yin as a separate reviewing agent with no role in proof development or repair.
I received the fixed claim, the applicable rules and human scope, with access to the named inputs and no development discussion or author defense.
I formed my initial findings from the mathematics and declared inputs before consulting assessment outcomes or earlier project reviews.
This finding concerns C1149 alone.
The group has torsion and the complex evaluations of (2) need not be integral.

### The curve bound

Under trivial valuation, the lift of the embedded field extends to a residue section by the first paragraph of C1144 on sections.
This lifting argument needs no cardinality bound.
By C1145 (1), (3) and (4) the rank at every height then equals the full limiting rank.
Otherwise \(t\) is transcendental and finite generation in transcendence degree one makes \(F/\mathbb C(t)\) finite separable.
The splitting in C1028 gives all \(e\) blocks simultaneously, since the changes of coordinates are scalar.
Each embedding extends over a transcendence basis to an automorphism of \(K\) fixing \(\mathbb C(t)\), as \(K\) is an algebraic closure over either resulting field.
Greatestness is preserved by permutation of the rank extensions, so all conjugate blocks are full even if their valuations differ.
Restriction of that rank to \(\mathbb C(t)\) is dominated by the natural rank there, hence \(Y\) has full generic rank.

The height \(b\) prescription for \(v/v(t)\) is exactly the height \(bv(t)\) prescription for \(v\).
In these rescaled units summing the first \(m\) tails in C1145 (5) gives \(mne-r(T_m(Y))\).
The degree-one place \(t=0\) in C1052 (5) bounds this by \(ne\deg Y\) uniformly in \(m\).
Projecting the entries of \(Y\) onto individual coefficient coordinates gives polynomial multiplication matrices for the cleared scalars.
Their monic characteristic polynomials force all conjugates to be integral.
Thus the product rule applies after clearing both changes of basis by \(g\), and their combined contribution is exactly \(2ne\,v(g)\) by their product.
It cancels the same finite contribution on the direct sum.
All remaining summands are nonnegative and the original embedding contributes \(d(X)+nv(h)\), proving (1).

### Traces, tails and logarithms

The factor four clears the denominators in (2), including the extra half in \(zS/2\).
The quotients \((C_2\times C_2)\wr C_q\) separate fixed words, so C1146 gives \(D(G)\) from finite permutation tuples.
Along the arc the scalars stay bounded and each nonzero analytic germ has a leading power times a unit.
The identically zero germs give infinite order.
The constant-tuple and integer versions of C1146 (6) therefore give the same weak limit for each group, identifying the two profiles used here.

The expected diagonal kills nontrivial shifts and nontrivial lamp characters.
Bounded Gram matrices thus yield the regular spectral law, with the two matrix diagonals summed.
On an interval the inverse triangular block sends the initial vector to the powers of \(z/2\).
The cofactors of the remaining first column after elimination are \(2^i\), giving (8), and deleting the indicated row and column leaves determinant one even for \(n=1\).
Consequently only one singular value can have positive or infinite order.
The first unequal digit dominates the remaining series for \(|z|<1/2\), giving (9) and (10).
For each word the start probability is \(2^{-(n+1)}2^{-n}\), and summing over positions of the origin gives the ordinary block trace with this weight.
The total weight is \(1/2\) and its length moment is one, sufficient for dominated convergence of bounded tests.

The long words contribute \(4^{-m}\) to \(T_m\), and the shorter matching words contribute \((4^{-l_m}-4^{1-m})/6\).
Their sum gives (3), including \(m=1\) and either initial bit.
For \(i\ge1\) equality \(T_{i+1}=4^{-(i+1)}\) detects precisely \(l_{i+1}=i\).
The limiting tail is the atom at infinity, which vanishes exactly for infinitely many ones.
The unit minor and positive weights give the same injectivity test at every point in the punctured disk.
Grouping the tails gives (4), and the recursive choice satisfies both the divergent gap bound and the stated lower bound on the ratios at \(s_{j+1}\).
Any algebraic relation of germs would give a relation in the realized field, contradicting (1) at full rank when the sum diverges.

For \(r_0=|z|\), the larger absolute logarithmic error in (9) is \(\log((1-r_0)/(1-2r_0))\) since \((1-r_0)^2\ge1-2r_0\).
The weight and length sums give the factor \(1/2\) and the constant \(2\log4\) in (5).
The uniform norm controls the positive parts even when the negative integral diverges.
For finitely many ones the finite mismatch indices grow at most linearly in the length, and the minor of size \(2n-1\) on singular blocks bounds the product of positive singular values below by \(4^{2n-1}\).
This justifies the omitted-zero conclusion separately.

### The common tower

The proposed lists satisfy \(1/j\le c_j\le j\) and approximate every nonnegative number, with an unbounded subsequence.
The rounding in (11) gives \(0\le q_{j+1}-c_j2^{q_j}<q_j\).
The lower bound implies \(q_{j+1}\ge4q_j\) and \(q_{j+1}/q_j\to\infty\), while the upper bound makes both weighted gap series summable.
For any proposed polynomial relation the degrees after substitution of \(w_j\) grow at most linearly in \(q_j\), whereas the orders grow faster and only finitely many substitutions can vanish identically.
The countable union argument then applies to the zeros for rational polynomials.
The two new shifts coincide modulo the preceding period and cancel.
The cyclic separation of \(q_j-q_{j-1}-1\) from all other shifts and zero tends to infinity, so a fixed nonzero second lamp polynomial has an isolated surviving translate.
Together with the fixed first lamp and height tests this proves nestedness and residuality.

For \(q=q_j\), \(p=q_{j-1}\), the fresh indices in (13) lie in \([p+1,2p]\) and the others in \([1-p,p]\) for \(m\le p\).
They remain disjoint modulo \(q\), giving the exact conditional law of the labels and hence the tails through \(p\).
Every interval shorter than \(q\) fails by the digit at \(q-p-1\) or the toggled last digit.
The event with a single marker at zero has weight \(2^{-q}\) after cyclic trace normalization and first mismatches at \(s_{2j+1}\).
The unmarked cycle contributes order zero by its displayed determinant.
These cases give invertibility on the punctured disk and finite first moments on the quotients.
Beyond \(p\), the shorter intervals contribute at most \(q4^{-p}\to0\) for \(j\ge2\), and the full interval contributes \(2^{-q}(s_{2j+1}-p)=c_j+o(1)\).
This verifies (14).

C1144 (4) applies to the fixed profile and C1146 (6) to every moving sequence because the marked groups converge and the regular quotient tuples are finite permutations.
For the logarithmic errors the fixed-length weights eventually agree and the remaining weight is at most \(2^{-N}\) beyond length \(N\).
Together with (9) and the unmarked cycle error \(O(2^{-q})\) this gives uniform convergence for \(0<|z|\le r<1/2\).
The negative multiplier \(\log|z|\) sends the cluster set in (14) to the asserted logarithmic range after adding the converging terms, with a common subsequence for divergence.
For moving \(z_j\), the bounded integral of the positive logarithms leaves an additive \(O(1/L_j)\) error independently of \(d_j\), proving (7).

### Evidence and limits

I checked the inputs at their uses and compared the applicable independent findings [R987](Yin_R_A0987_v1.md#finding), [R1011](Yin_R_A1011_v1.md#finding), [R1095](Yin_R_A1095_v1.md#finding), [R1096](Yin_R_A1096_v1.md#finding), [R1098](Yin_R_A1098_v1.md#finding), [R585](Yin_R_A0585_v1.md#finding) and [R584](Yin_R_A0584_v1.md#finding).
For the last five, restoring the initial selector and omitting the later decision in memory reproduced the recorded claim hashes.
I reused [R987's field references](Yin_R_A0987_v1.md#source-coverage) for separability, bases and algebraic closures and [Luc22, Definition 14.14](../literature/Luc22/Yin_U001.md#luc22-kernel-removed-determinant) with the recorded spectral convention.
The earlier pencil and the comparisons in L62 have distinct coefficients and supply no first-moment estimate here.
I used the [Kam26 inspection](../literature/Kam26/readme.md) of Theorem 2, Definition 4 and Proposition 9 for the Heisenberg comparison only, without auditing its proof.

I checked [Lück's Example 13.69](../../literature/pdf/Luc02--book-manuscript.pdf#page=498) on printed pp. 485–486 of the retained manuscript.
The first upper sum after (13.71) starts at \(l=k+1\) and drops the term at \(k\).
This indexing slip affects the printed intermediate estimate.
The bounds (13.70)–(13.71) still imply (13.72) since \(\sum_{l\ge k}2^{-l}\le1\) for \(k\ge1\).
The cited unit-circle comparison is accurate, and the proof of C1149 is independent of this example.
I found no unresolved mathematical or attribution issue affecting C1149.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1149_v1.md#statement) | All hypotheses and assertions (1)–(7), binary recovery, both independence claims, finite support and simultaneous subsequence. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1149_v1.md#argument) | Whole proof including (8)–(14), both order profiles, cyclic trace weights, truncation errors and moving scales. |
| [Finding](#finding) | [C1028](../../claims/Yin_C_A1028_v1.md#decision-reviewed-maximal-extension) | Splitting the finite separable representation and greatestness over the complex ground field. |
| [Finding](#finding) | [C1052](../../claims/Yin_C_A1052_v1.md#decision-reviewed-divisor) | Uniform bound (5) at the origin for the full polynomial matrix. |
| [Finding](#finding) | [C1144](../../claims/Yin_C_A1144_v1.md#decision-reviewed-valued-orders) | Section through a lifted subfield and weak continuity (4) for marked groups. |
| [Finding](#finding) | [C1145](../../claims/Yin_C_A1145_v1.md#decision-reviewed-tracial-orders) | Height uniqueness and scaling, measure, endpoints, products, realization and one-variable tails. |
| [Finding](#finding) | [C1146](../../claims/Yin_C_A1146_v1.md#decision-reviewed-logarithmic-orders) | Constant and finite permutation tuples, determinant bound, integer and complex profiles and weak limits. |
| [Finding](#finding) | [C634](../../claims/Yin_C_A0634_v1.md#decision-reviewed-exact-lamplighter-series) | Earlier interval decomposition, block trace and determinant comparison. |
| [Finding](#finding) | [C635](../../claims/Yin_C_A0635_v1.md#decision-reviewed-canonical-dichotomy-and-liberation) | Category and Haar assertions for the earlier pencil only. |
| [Finding](#finding) | [L62](../../ledger/Yin_L_F0062_v1.md#reduced-determinants) | Reduced determinant convention and cyclic comparison in Example 13.69. |
| [Finding](#finding) | [L62 on the Heisenberg group](../../ledger/Yin_L_F0062_v1.md#finite-quotient-counterexample) | Deterministic integral example and finite invertibility at the recorded inspection depth. |
