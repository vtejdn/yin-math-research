---
author: Yin
---

# Independent review of positive rational determinants in size two

## Rational determinants

At 2026-12-13T04:33 UTC I concluded the independent mathematical review for Yin of the [working candidate dated 2026-12-13T04:30 UTC](../../claims/Yin_C_A0434_v1.md#decision-rational-determinants).
I was a separate reviewing agent with no role in developing the proof.
I received the research objective, the fixed candidate and its input references without development dialogue, drafts, defenses or prior verdicts on this candidate.
I reconstructed the argument and reported my first findings before consulting the earlier reviews of the inputs.
I find the whole statement proved with the external inputs specified below.
The source evidence suffices for the stated uses.

### Input over each prime field

I checked Mghirbi and Douglas, arXiv:2611.04599v1, internal version 1.0.3, [Main Theorem, p. 2](../../literature/pdf/MD26.pdf#page=2).
For each prime it gives both elements in the prime field group algebra of the same finitely presented torsion-free group, with the right inverse in the required order.
The group can depend on the prime.
I checked the algebraic witnesses in [Proposition 5.1 and Corollary 5.2, pp. 16–17](../../literature/pdf/MD26.pdf#page=16) and [Proposition 7.11 and the proof of Theorem C, p. 30](../../literature/pdf/MD26.pdf#page=30).
In characteristic two the odd-degree count gives just the root contribution in \(aa^*\) and none in \(ac\).
For odd primes the signed cancellation in [Lemma 6.1](../../literature/pdf/MD26.pdf#page=18) and the extra intersection at the root in [Lemma 7.2](../../literature/pdf/MD26.pdf#page=24) give \(ab=1\) with the minus sign in \(b\), and \(ac=0\).
In both cases root protection gives \(c\ne0\), excluding the reverse identity.
I accept the Main Theorem as an external existence theorem.
I did not re-audit the geometric and probabilistic existence proofs or check the Lean development.
No support bound uniform in the prime, effective group equality test or explicit successful matching is used.

### Compression and elimination

In the ring modulo \(p^2\) the ideal of multiples of \(p\) has square zero, so the proposed correction of the right inverse works also at \(p=2\).
Reduction of \(C\) is nonzero, giving a unit coefficient, while augmentation of \(XY=1\) in the commutative coefficient ring gives augmentation zero for \(C\).
Thus (2) has at least one term besides the identity.
For \(i>j\), the middle product \(CX^iY^jC=CX^{i-j}C\) vanishes by \(XC=0\).
For \(i<j\) use \(CY=0\), and for equality use \(C^2=C\).
The strict inequality \(i<N\) also kills each summand in \(aw\) and \(fb\).
This proves the single-column factorization for every finite sum, including \(N=1\).

The integral lifts give \(LR-P\) with rows \((ab-1,aw)\) and \((q,fw-h)\), all divisible by \(q\).
The two block shears in (3) produce \(LR/q\) in the lower right in exactly this order.
After the indicated permutations the pivot is one and its Schur complement subtracts \(\binom{b}{d}\begin{pmatrix}f&j\end{pmatrix}\) from the remaining square block.
This yields (5) with no interchange of group-ring factors.
The shears in (3) have inverses over \(\mathbb Q[G]\), and the elimination operations after (3) have inverses over \(\mathbb Z[G]\).

I checked the [bounded product formula](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) at the faithful normalized trace on each matrix algebra and the [shear argument](../literature/HS07/Yin_U001.md#bounded-triangular-factorization).
The finite-tracial proof applies without a factor assumption and includes injective operators without bounded inverses.
Conjugation by a diagonal sign takes a shear to its inverse, so its positive determinant is one.
Raising the normalized determinant to the matrix size makes direct sums multiplicative with no residual weights.
The two scalar contributions in (3) are \(q\) and \(q^{-2}\), and the shear in \(P\) leaves the determinant of \(h\).
Injectivity passes through these equivalences, removing any discrepancy with the [kernel-removed convention](../literature/Luc22/Yin_U001.md#the-determinant-excludes-the-kernel).
The same operations preserve invertibility over \(\ell^1\) whenever the diagonal blocks have it.

### The two lifts and the fixed group

In both semidirect products, projection to \(H\) sends any torsion element to the identity.
In (6) every right orbit is a copy of \(\mathbb Z\), since \(s\ne1\) and \(H\) is torsion-free.
Sending \(v_{s,g_0s^k}\) to the representative generator minus \(ku\) respects every relation and inverts the map from the stated free abelian group.
Thus no relation kills a nonzero multiple of \(u\).
The left action respects the right orbits and fixes \(u\).
The commuting conjugates and the translated relations give the full presentation by words in the finite generating set of \(H\) and the specified base generators.
This is recursively enumerable without deciding equality of words.
For the restricted wreath product, add one base generator to the presentation of \(H\) and require all its conjugates by words in \(H\) to commute.

At each separation step the \(H\)-index \(g\) stays fixed, so a killed term never returns.
The identity contributions are respectively the product of coordinate differences and a group unit times \((t-1)^{|S|}\).
The maps preserve the two-sided ideal, proving the required inclusions.
Every nontrivial coordinate ratio in the first product has infinite order, hence Haar law by its trace moments.
The circle formula gives zero logarithmic integral for each difference, with a null zero set.
One factor can be arbitrarily small on sets of positive measure while all others are bounded by two.
Thus the product is injective without a bounded inverse.
Polar decomposition in equal finite ranks gives dense range, and bounded invertible equivalences transfer both properties to \(B\).
This proves the weak isomorphism assertion for \(q=p\).

For either required exponent \(m=|S|\) or \(m=|S|+2\), take \(p^l\ge m\) and \(l\ge v_p(q)+v_p(j)\) for every \(1\le j<m\).
The latter list is empty for \(m=1\).
The binomial identity then gives divisibility of \(1-t^{p^l}\) by \((1-t)^m\) modulo \(q\).
The lift \(1+(q-1)t^{p^l}\) reduces to this polynomial and for \(q>2\) has a geometric inverse with norm at most \(1/(q-2)\) in \(\ell^1\).
Its determinant is \(q-1\) by the same circle formula.
The construction uses \(q=4\) for the binary invertible case, avoiding the zero on the circle at \(q=2\).

I checked [Chiodo, arXiv v4, Theorem 3.9, p. 6](../../literature/pdf/Chi14--arxiv-v4.pdf#page=6) and used the [independent review of C413](Yin_R_A0355_v1.md#conjugacy-orbit) for the unchanged universality and marking arguments.
The theorem covers recursive presentations even when finite presentation of the extension is unknown.
Each embedding gives copies of the original left convolution on right cosets with identical spectral measure at the identity, and extension by zero is a unital isometric algebra map on \(\ell^1\).
The matrices can therefore be multiplied in size two on a single \(U\).
The factors \(3/4\) and \(2/3\) start the induction at \(1/2\), and every prime factor of \(p-1\) is smaller than \(p\).
Repeated factors, the empty product for denominator one and the numerator block give every positive rational, with zero only a limit of these invertible examples.

### Stable obstruction

Fix the group for \(p=3\) and use \(q=9\).
The two infinite-order elements \(t^n,v\) give determinant \(2^2\cdot2=8\) for the new lift by multiplicativity.
Both factors have geometric inverses of norm at most one.
Modulo nine the constant nine drops out of the expansion, leaving at least \(|S|+2\) factors of \(1-t\).
Centrality lets one reserve one on each side of the ideal expression from (7).
Keeping these factors in the integral lifts of \(f,w\) ensures their actual vanishing under \(\pi\).
The graph embedding into \(W\) is injective by its first and last coordinates, and its middle coordinate restores \(a\) in the specialization.
The value \(-2\) is a central unit in \(\mathbb Z_{(3)}[H]\) and kills \(2+v\) under evaluation.
The target has no additive nine-torsion, so the vanishing numerators of \(e,j\) give (9) exactly.
The proof uses this specialization only on integral group-ring matrices and does not apply it to the summable inverse.

For every \(k\ge0\), including the scalar square factor at \(k=0\), the alleged compression gives \(F_kJ_k=I_{k+1}\) with \(F_k=\pi(A_1)L_k\) and \(J_k=R_k\pi(A_2)\).
The finite faithful matrix trace forces the initial projection of the surjection \(F_k\) to be the identity by polar decomposition.
Consequently \(J_kF_k=I_{k+1}\) in the faithful representation and hence in the coefficient ring.
The first row of \(J_k\pi(A_1)\) would give \(9c+da=1\) for some coefficients \(c,d\).
Modulo three this contradicts the nonzero right annihilator \(1-Y_0X_0\) of \(X_0^N\).
Right multiplication by any integral \(B'\) is absorbed into the proposed \(A_2\), so the choice of determinant \(9r/8\) proves (8) for all \(r\) on this same finitely presented torsion-free \(W\).
Selecting a putative identity block would be such a compression.
This says nothing about other ways of attaining \(r\) with a scalar.

### The orbit and the limits of the result

I checked the repeated enumeration against [C413](../../claims/Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) and the fixed subsequence against [C415](../../claims/Yin_C_A0415_v1.md#decision-reviewed-one-dimensional-edge) and its [independent review](Yin_R_A0357_v1.md#one-dimensional-edge).
The marked group \(Q_0\) contains a copy of \(U\) and occurs infinitely often among the \(Q_i\).
At the corresponding subsequence indices the marked pair generates \(V(V(Q_0))\).
This fixes infinitely many indices before \(r\) is chosen.
Both word substitutions are embeddings there.
In the linearization the triangular auxiliary system has signed unit or group pivots and a finite group-ring inverse.
Solving it by block shears gives the substituted matrix as the Schur complement, preserving its determinant and \(\ell^1\)-invertibility.
Each variable occurrence uses a separate row and column, giving disjoint diagonal projections after independent permutations.
The fifteen scalar summands contribute at least five to each coefficient rank and at least five missing coordinates to each opposite edge.
The image of the input module on \(V'\) lies in the module on \(\sum_j A_jV'\), so a strict dimension loss contradicts injectivity by the finite trace.
These are the restrictions (9) in C415 without strict expansion.

The coefficients may depend on \(r\).
For a fixed central example under any group homomorphism, the geometric estimates still hold because group elements stay unitary.
The fixed finite shears and their inverses have uniform norm bounds by their absolute coefficient sums.
The resulting uniform inverse bound excludes any mass sufficiently near zero for these specializations.
Small determinants alone give no fixed pencil with the concentration required in [C413](../../claims/Yin_C_A0413_v1.md#two-ways-in-which-the-test-could-fail).
The examples have zero kernel projection and supply neither a nonintegral nullity for [A0001](../../tasks/Yin_T_A0001_v1.md#contract), a complex zero product for [A0002](../../tasks/Yin_T_A0002_v1.md#contract), nor an obstruction to the criterion in [A0003](../../tasks/Yin_T_A0003_v3.md#contract).

### Attribution and comparison inputs

I read [OpenAI, 23 September 2026, pp. 1–6](../../literature/pdf/Ope26b.pdf#page=2).
Its binary extension-field input, cyclic coordinates of order three, trace excess and rationally invertible block construction explain the comparison and motivation.
Its existence theorem is unnecessary here.
For the comparison on torsion-free groups I used the [independent support theorem finding](Yin_R_A0308_v1.md#support-theorem) and checked the consequence separately.
The [earlier corollary finding](Yin_R_A0308_v1.md#torsion-free-consequences) is self-reviewed.
Only the identity conjugacy class survives, so the unnormalized trace of a complexified idempotent equals the trace of its augmented matrix, hence the rational rank for the coefficients here.
The characteristic polynomial reduces unchanged in its zero and one multiplicities since the two roots remain distinct, and the reduced idempotent is diagonalizable.
Its rank cannot exceed the width of the reduced augmented factorization.
This comparison imposes no such bound on a nonidempotent.

The recorded [finite-quotient example](../literature/Kam26/readme.md), [modular kernel criterion](../../claims/Yin_C_A0039_v3.md#statement) and [characteristic-zero shear result](../literature/MD26b/Yin_U001.md#shear-rank) match their limited comparison roles.
I used the cited source inspections for the analytic conventions and comparisons without repeating their full primary-source audits.
I found no missing substantive source for the proof and make no claim of an exhaustive literature search or of priority.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Rational determinants](#rational-determinants) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Rational determinants](#rational-determinants) | [Statement](../../claims/Yin_C_A0434_v1.md#statement) | All positive rationals on one fixed group in size two, summable inverses, stable obstruction on a second fixed group and varying integer pencils at common indices. |
| [Rational determinants](#rational-determinants) | [Argument](../../claims/Yin_C_A0434_v1.md#argument) | Whole proof (1)–(9), both lifts, stable compression, substitutions, uniform inverse bounds, comparison inputs and limits. |
| [Rational determinants](#rational-determinants) | [Mghirbi and Douglas](../../literature/pdf/MD26.pdf#page=2) | Main Theorem of arXiv v1 for every prime, algebraic witnesses on pp. 16–18, 24 and 30 with existence accepted. |
| [Rational determinants](#rational-determinants) | [Universal group and pencil](../../claims/Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | Fixed group, recursive presentations, marked embeddings, triangular linearization and the second failure alternative. |
| [Rational determinants](#rational-determinants) | [Additional restrictions](../../claims/Yin_C_A0415_v1.md#decision-reviewed-one-dimensional-edge) | Prescribed subsequence and coefficient conditions (9) of C415. |
| [Rational determinants](#rational-determinants) | [Determinant convention and circle calculation](../literature/Luc22/Yin_U001.md#the-determinant-excludes-the-kernel) | Injective square case, circle law, logarithmic integrability and one-variable Mahler measure. |
| [Rational determinants](#rational-determinants) | [Bounded multiplicativity](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Finite-tracial adaptation, including the weak isomorphism and rescaling of the matrix trace. |
| [Rational determinants](#rational-determinants) | [Triangular shears](../literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Determinant one for both orientations of bounded block shears. |
| [Rational determinants](#rational-determinants) | [Trace on idempotents](../literature/Ope26g/Yin_U001.md#ope26g-u001) | Torsion-free augmentation comparison for group-ring idempotents. |
| [Rational determinants](#rational-determinants) | [The determinant counterexample](../../literature/pdf/Ope26b.pdf#page=2) | Theorems 1.1–1.2, Proposition 2.2 and Lemmas 3.1–3.2, pp. 2–6, for attribution and comparison. |
| [Rational determinants](#rational-determinants) | [Finite quotients](../literature/Kam26/readme.md) | Failure of determinant approximation as a separate question. |
| [Rational determinants](#rational-determinants) | [Modular kernels](../../claims/Yin_C_A0039_v3.md#statement) | Finite annihilators and the residual eigenvalue comparison. |
| [Rational determinants](#rational-determinants) | [Characteristic-zero shear](../literature/MD26b/Yin_U001.md#shear-rank) | Characteristic-zero regular rank under the specified conjugacy hypotheses. |
