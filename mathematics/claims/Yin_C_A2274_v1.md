---
author: Yin
---

# Uniform agreement at all walk times can hide a fractional rank and a divergent logarithm

How much of the [two marked walks](Yin_C_A2254_v2.md#group-coefficients-and-the-two-walks) must be used to see a failure of the rank or determinant conclusions?
Allow every time at each of finitely many probes, with arbitrarily small fixed positive errors.
Even together with exact short word tests, full prime restrictions at finitely many primes and the actual response implications at bounded sizes and multiplicities, this information can miss both failures near a single torsion-free solvable group.
For the logarithm both sequences of products can decay with divergent unweighted sum.
The difference appears in the cost of increasing multiplicity.

I derived this test on 29 December 2026 UTC for Yin's [A0001](../tasks/Yin_T_A0001_v1.md#contract) and [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S111](../strategies/Yin_S_A0111.md#route) and [S110](../strategies/Yin_S_A0110.md#route).
It combines [C2179](Yin_C_A2179_v1.md#statement) with the uniform cut estimate and the [delay sum of C2269](Yin_C_A2269_v1.md#two-finite-observations).
The comparison groups have torsion.
The result describes a limitation of stable tests in the space of **all** marked groups.

## Statement

### Two fixed sparse matrices

There are a two-generator torsion-free solvable group \(G\), two-generator groups \(H_p\) indexed by sufficiently large primes \(p\), and two fixed square templates \(B,C\) with the following properties.
Use the designated generating pairs throughout.
Both templates have at most three signed terms from the identity and the two positive letters per row and per column.
Use the summed group trace \(\mathrm t\).
Write \(\nu\) for nullity and \(\mathcal P\) for the integral of the logarithm of positive singular values omitting zero.

* On \(G\) all complex group matrices have integer rank, and \(\mathcal P\ge0\) on all integral square matrices.
  Both \(B,C\) are injective there.
* All nontrivial torsion in \(H_p\) has order \(p\), and
  \[
               \nu(C)=1/p,\qquad \nu(B)=0,\qquad \mathcal P(B)=-\infty .
                                                                        \tag{1}
  \]
  At every prime \(q\ne p\), on **all** integral square matrices \(A\) and at every \(k\ge1\),
  \[
             \mathrm t(A^{qk})\equiv\mathrm t(A^k)
                                      \pmod{q^{1+v_q(k)}} .            \tag{2}
  \]
  On \(G\) this holds at every prime.
* The pairs agree on any given finite list of word tests for all sufficiently large \(p\).
  The full spectral distributions in [C2273 (1)](Yin_C_A2273_v1.md#statement) converge in supremum distance, uniformly over all complex coefficients on each fixed word list and matrix size.
  This includes singular value distributions and all complementary Gram moments of contractions as in C2273 (2).

### Agreement of the walks

Fix any rectangular complex word matrix \(T\) contractive in \(G\) and all sufficiently late \(H_p\), and any allowed choice of the rational columns in [C2254 v2 (2)](Yin_C_A2254_v2.md#a-rational-choice-of-columns).
Use the same words for the free letters in each group.
Match the free extensions by any bijections respecting increasing marked balls, meaning that all words up to radii tending to infinity are identified by evaluation of the same words.
Then, as \(p\to\infty\), the following converge to their values for \(G\), **uniformly** over \(l\ge0\).

1. The entire group coefficient lists of \(R_l,B_l\) converge in \(\ell^2\), and those of \(L_l\) in \(\ell^1\).
   Here \(B_l\) denotes the column observation even for inputs unrelated to the template \(B\).
2. At either address the two readings \(a_l,v_l\), their product \(u_l\) in [C2257 (1)](Yin_C_A2257_v1.md#a-finite-system-and-one-coefficient), and \(S_l/(1+S_l)\) for \(S_l=\sum_{i=0}^l v_i\) converge.

Take in particular \(T=B/3\), write \(n\) for the size of \(B\) and take \(j=n-1\).
On both sides \(u_l\to0\) with divergent sum.
Yet
\[
           \sum_{l\ge0}\frac{u_l}{l+1}
           \quad\text{is finite on }G\quad\text{and infinite on every }H_p .
                                                                        \tag{3}
\]

### Agreement of the bounded tests and failure at growing multiplicity

Use [C2269](Yin_C_A2269_v1.md#two-finite-observations), with either row of readings, including all permitted choices for the perturbed row.
Use the larger list of sparse templates in the two designated letters.
For **any fixed bounds** on size and multiplicity \(M\), the following hold simultaneously for all these tests for sufficiently large \(p\).

* The exact moment law on \(G\) is admissible as a substitute on \(H_p\) at **every** degree and conversely.
* For a template singular on \(G\) there is no trigger on either group.
  For one injective on \(G\) both groups give a trigger and a response at all sufficiently large degrees, with a bound independent of \(p\) and the permitted choices.
  In particular the implication asking for a response after a trigger holds on every test in this bounded list for the actual data.

For each \(H_p\) the following two failures occur with the fixed templates in (1).

1. For \(C\), at some multiplicity \(M_i\) of C2269 with \(9p/20<M_i<3p/5\), a trigger occurs and **no degree** gives a response.
2. For \(B\), **every** \(D_i\) in C2269 is finite.
   On \(G\) they are \(O(1+\log M_i)\).
   On each \(H_p\), for one absolute \(\eta>0\) and all sufficiently large \(i\) depending on \(p\),
   \[
                D_0+\sum_{1\le r\le i}D_r/M_r
                                \ \ge\ c_p M_i^\eta,\qquad c_p>0 .   \tag{4}
   \]
   In particular the sum diverges and the individual terms \(D_i/M_i\) are unbounded.

Thus no set of conditions of the stated finite scope that accepts this \(G\) with positive tolerance on the metric comparisons can guarantee either conclusion on unrestricted marked pairs.
This includes joint conditions with a neighborhood of the indicated data and the stated exact tests.
An exact torsion-free promise, access to the full group law, discontinuous tests on the metric data and conclusions relative only to the torsion-free class lie outside this obstruction.

## Argument

### Passing to two letters

Use the six marks of [C2179](Yin_C_A2179_v1.md#statement) with the distance parameter there equal to \(p\).
Write \(K\) for the group at a finite stage or its marked limit.
Write \(z_1,\ldots,z_6\) for the marks.
The second factor includes the marked element \(g\) of order \(p\), of infinite order at the limit.

Use the two shifts and the placement at powers of two as in [Darbinyan, Section 3, p. 5](../literature/pdf/Dar15.pdf#page=5).
We give the finite-list argument, including its effect on marked convergence.
In \(K^{\mathbb Z}\rtimes\langle t\rangle\) let \(t\) shift sites up by one and define \(f_i(k)=z_i\) for \(k\ge0\), with value one otherwise.
Let \(\Lambda=\langle t,f_1,\ldots,f_6\rangle\).
With \([a,b]=aba^{-1}b^{-1}\), each \([f_i,t]\) is supported at zero with value \(z_i\).
In \(\Lambda^{(\mathbb Z)}\rtimes\langle s\rangle\) with the same shift convention put \(f(1)=t,\ f(2^i)=f_i\) for \(1\le i\le6\), with value one elsewhere.
Use the pair \(s,f\).
The words
\[
           [s^{-2^i} f s^{2^i},s^{-1} f s]
\]
have just the intended value \([f_i,t]\) at zero, with no other contribution.
Indeed nonzero ordered differences of the chosen positions are distinct by their powers of two and odd parts.
Thus these words realize a copy of the input group on its marked generators.

Take the groups generated by \(s,f\) as \(H_p,G\).
The torsion description follows since a finite-order element projects trivially to the shift at each stage and products of groups with exponent \(p\) on their torsion retain that property.
For each fixed word in the pair, moving the second shift to the right leaves finitely many coordinate words in the first system.
Moving the first shift to the right there leaves products of translated step functions.
These are constant on the pieces cut out by finitely many jumps.
Every required test is therefore a finite test on the original marking, with the list independent of the group.
This proves convergence, also after taking the free products in C2254 by the reduced word rule.
The latter groups are countably infinite, so each matching on a finite ball extends to a bijection.

The input limit \((\mathbb Z^2\wr\mathbb Z)\times((\mathbb Z\wr\mathbb Z)\wr\mathbb Z)\) and the two successive systems built on it are solvable, by the coordinatewise derived series and the cyclic quotients.
They admit two-sided invariant total orders.
Indeed start with the usual order, use lexicographic products, and compare functions of support bounded below at their first differing site.
This order is invariant under the shift, and ordering first by the shift exponent gives a two-sided invariant order on the semidirect product.
All functions used here have support bounded below.
The extreme terms of two nonzero group polynomials then have a unique extreme product.
Thus \(\mathbb CG\) is a domain.

For clarity, abelian groups have left Følner sets by taking boxes in the finitely generated subgroup required for each test.
The property passes to extensions by first taking a finite Følner set in the quotient and representatives \(t_x\) of its points.
For each translation \(a\) to be tested, use a common finite Følner set \(E\) in the kernel for the finitely many \(t_{ax}^{-1}a t_x\) with both points in the quotient set.
In the union of the \(t_x E\), each translation loses at most the sum of the two relative errors, so one can make the union of all losses as small as required.
This applies up the derived series.
Now [C2273](Yin_C_A2273_v1.md#decision-reviewed-uniform-cuts) gives all assertions on cuts and moments and the rank and determinant conclusions in \(G\).

For (2) use the cyclic counting argument of [C2208](Yin_C_A2208_v1.md#prime-powers-for-the-two-blocks).
Expand the matrix trace into closed strings of labeled entries and group cyclic shifts together.
A primitive string of length \(d\mid qk\), with coefficient product \(a\) and group product \(w\), contributes \(d a^{qk/d}\) when \(w^{qk/d}=1\), and zero otherwise.
If \(d\nmid k\) the factor \(d\) alone suffices.
If \(d\mid k\) the return condition is the same at length \(k\) by absence of \(q\)-torsion.
Then \(a^{qk/d}-a^{k/d}\) is divisible by \(q^{1+v_q(k/d)}\), by Fermat's congruence followed by raising to the power \(q\) repeatedly using the binomial theorem.
This proves (2).

### Two different small spectral masses

For \(B\) take the integral Gram word matrix of C2179, and for \(C\) take \(1-g\), using the fixed words in the pair.
Embedding preserves each trace law by restriction to right cosets.
The nullity of \(1-g\) is \(1/p\) on finite stages and zero on the limit, by the projection onto constants on each finite cyclic orbit or absence of square-summable constants on infinite orbits.

Use the [sparse construction in C2269](Yin_C_A2269_v1.md#argument) on each fixed word matrix.
This replaces each by a fixed sparse square template preserving nullity, with all auxiliary triangular pivots signed group elements.
For completeness, each new coordinate has a defining equation with at most two inputs, with copies arranged in binary trees for at most two later uses.
Inverse letters are implemented by multiplying the new coordinate by the corresponding positive letter.
Eliminating the auxiliary equations by bounded invertible row and column changes leaves the original matrix and an invertible block.
The changes, their inverses and the block inverse are uniformly bounded by the fixed list of operations.
Consequently for small \(y>0\) the trace below or at \(y\) for the new singular values is between those for the original at \(y/K_0\) and \(K_0y\), for a constant \(K_0\).
Indeed transport the respective spectral subspace by the input change, use the norm bounds on both sides, then project onto the target lower spectral subspace.
The projection is injective by comparison with the strict upper complement, and the auxiliary block contributes nothing at these scales.

For the resulting \(B\) put \(U(t)=\mathrm t\mathbf1_{[0,e^{-t}]}(B^*B/9)\).
By [C2179 (1)–(2)](Yin_C_A2179_v1.md#statement), \(B\) is injective on both sides and for large \(t\)
\[
      U_G(t)\le K_1 e^{-t/32},\qquad
      U_{H_p}(t)\ge b_p t^{-1+\gamma},\qquad b_p>0,\quad 0<\gamma<1 .
                                                                        \tag{5}
\]
Here \(\gamma\) is fixed and the second threshold may depend on \(p\).
Integrating gives (1).
Since \(T=B/3\) has full rank \(n\), (3) and the assertion about the unweighted sum follow from the \(r=N\) case of [C2257 (3)](Yin_C_A2257_v1.md#three-alternatives).

### Controlling all the coefficients at once

At any finite list of times the coefficient lists agree exactly for large \(p\) by finite expansion and the matching of balls.
For arbitrary times consider \(Q=I-Z^*Z\) and \(D=I-YY^*\) of C2254.
For \(A=Q,D\), the traces of \(A^l\) decrease to the traces of the projections at one.
These last traces converge from \(H_p\) to \(G\).
Indeed they are the matrix sizes minus \(\min(r,N)\) and \(\min(r,j)\), respectively, for \(r=\operatorname{rk}T\), by [C2257](Yin_C_A2257_v1.md#rank-spectral-gap-and-domination) and the empty-column convention.
The ranks \(r\) converge by C2273.

For \(l\ge h\) one has
\[
           \|A^h-A^l\|_2^2
                 \le\mathrm t(A^h)-\mathrm t(\mathbf1_{\{1\}}(A)),
\]
using the summed trace norm of degree two.
Choose \(h\) large in \(G\), then \(p\) large.
The right side is uniformly small on both groups.
Taking the last corner or multiplying by \(x^*,x\) on the two sides increases neither bound since \(x\) is a contraction.
The degree-two norm is the coefficient \(\ell^2\) norm.
Comparison through \(h\) and the triangle inequality prove uniform convergence at every time, including the two readings and their product.
For the Laplacian only finitely many fixed words and their inverses occur, from the support of \(x^*x\).
Its coefficients are continuous functions of the corresponding bounded readings, giving the \(\ell^1\) assertion.

For \(j>0\), [C2257 (4)](Yin_C_A2257_v1.md#quantitative-bounds) gives convergence of the total sums of \(v_l\) in \([0,\infty]\), since \(r/((m-r)(j-r))\) for \(r<j\) tends to infinity at \(j\) and the sum stays infinite above.
For \(j=0\) the \(v_l\) are the same constant at every time, eventually identical between groups.
After applying \(s\mapsto s/(1+s)\) with value one at infinity, the monotone partial sums have convergent endpoints.
Again comparison through one sufficiently late finite time bounds the entire tail.

### Uniform bounds on every fixed list of multiplicities

There are finitely many sparse patterns within the specified bounds.
Fix one pattern and one multiplicity.
Uniform agreement of all its input moments follows from C2273 (2) and the padding formula in C2269.
Hence each exact law is permitted for the other group at all degrees.
We check the stronger assertion concerning **every** permitted choice.

In the notation of C2269 write \(d\) for size after repetition and \(r\) for rank after tripling that repeated matrix.
If the original template is singular in \(G\), there \(r\le j-1\).
The exact \(S_l\) on \(G\) are at most \((j-1)/(m-j+1)<1/3\), by C2257 (4) and \(m>4j\).
There is a fixed strict margin, so the compactified convergence just proved gives the same strict threshold on all sufficiently late \(H_p\) at all times.
Also \(r\le j-3/4\) there by convergence of ranks.
By [C2260 (3), (10)](Yin_C_A2260_v1.md#why-precision-need-not-grow), the substitute \(j\)-column moment of any degree used in the sum is at least \((3/4-1/5000)/j>1/(2j)\).
Thus the substitute sum is at most \(2j/(m-j)<1\).

If the template is injective on \(G\), choose \(t\) so large that its Gram mass through \(e^{-t}\) after scaling as in C2269 is less than \(1/(8M)\).
By (1) of C2273 it is less than \(1/(4M)\) also for all sufficiently late \(H_p\).
For this cutoff the [upper time proof of C2269 (4)](Yin_C_A2269_v1.md#a-lower-and-an-upper-time-at-one-multiplicity) gives both a trigger and a response at all sufficiently large degrees on both groups.
Indeed the padded Gram projection strictly above the cutoff exceeds both column counts by at least \(1/4\) in summed trace, giving uniform positive lower bounds on both column Gram matrices.
For the sum, once the \(j\)-column moment at degree \(v\) is below \(1/(10m)\), [C2260 (11)](Yin_C_A2260_v1.md#why-precision-need-not-grow) works at **every** degree at least \(2mv\), even with changing substitutes.
The response estimate uses exponential decay and the degree-independent error in C2260 (6).
These cutoff arguments require no injectivity on \(H_p\).

### Where the failures occur

For \(C\) take the first \(M_i>9p/20\).
It is at most \(3p/5\) since the ratios are at most \(4/3\), and equality is impossible for a prime \(p>5\).
For this \(M_i\), the original Gram mass tends to \(1/p<3/(5M_i)\).
The trigger proof in C2269 (4) uses only a cutoff with mass below this last bound, so a trigger occurs.
For the response, \(M_i/p>9/20\) even at zero.
Every column is nonzero since the nullity is less than one.
For any degree \(k\) take \(t\) with \(ke^{-t}\le1/32\) and use [C2269 (5)](Yin_C_A2269_v1.md#a-lower-and-an-upper-time-at-one-multiplicity), which only needs these two facts and mass exceeding \(9/(20M_i)\).
This excludes every response in either convention.

For \(B\) use the quantile \(q(s)=|\{t\ge0:U(t)>s\}|\) of C2269.
Injectivity gives finite individual costs there.
On \(G\), (5) gives \(q(1/(4M))=O(1+\log M)\), so the upper time bounds suffice.
On \(H_p\) put \(a=9/20,\ b=3/5\).
By [C2269 (6)](Yin_C_A2269_v1.md#charging-only-the-delay), the partial cost through \(i\) is at least
\[
 q(a/3)+\sum_{r=1}^i
     \frac{q(a/M_r)-q(b/M_r)}{M_r}-O(1)
                 \ \ge\ \frac{q(a/M_i)}{M_i}-O(1).
\]
Indeed \(b/M_r\ge a/M_{r-1}\), so decreasing all the weights to \(1/M_i\) permits telescoping from below.
The error is bounded because the size is fixed and \(M_r\) grows geometrically.
By (5), \(q(a/M_i)\ge c'_p M_i^{1/(1-\gamma)}\) for all sufficiently large \(i\).
This gives (4) with \(\eta=\gamma/(1-\gamma)\).
Bounded terms would give at most linear growth in \(i\), contradicting (4).
All estimates are uniform over admissible readings.

## Current assessment

[Selected decision](#decision-reviewed-uniform-walks)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T06:47 |
| status | open |
| reason | I propose the uniform comparison and both failures for independent check, including the scope of the stable testing obstruction and the all-degree quantifiers. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two-generator comparison, uniform agreement, exact bounded tests and the two failures at larger multiplicities. |
| argument | [Argument](#argument) | Coding of the markings, spectral transfer, coefficient estimates, trigger and response bounds, growth of the partial costs. |
| dependency | [C2179](Yin_C_A2179_v1.md#decision-reviewed-prime-intervals) | Six marks, prime torsion, solvable limit, common injective Gram matrix and its two tail bounds. |
| dependency | [C2273](Yin_C_A2273_v1.md#decision-reviewed-uniform-cuts) | Coefficient-uniform cuts and moments and both conclusions for the reference group. |
| dependency | [C2254 v2](Yin_C_A2254_v2.md#decision-reviewed-two-translations) | The chosen columns, coefficient and Laplacian formulas, and signs. |
| dependency | [C2257](Yin_C_A2257_v1.md#decision-reviewed-three-ranges) | Ranks of the column matrices, sum of the second reading and endpoint alternative. |
| dependency | [C2260](Yin_C_A2260_v1.md#decision-reviewed-uniform-precision) | Compression stability and the two estimates on sums for every substitute law. |
| dependency | [C2269](Yin_C_A2269_v1.md#decision-reviewed-delay-sum) | Sparse construction, two readings, cutoff proofs at a single multiplicity and bounds for the partial costs. |

### Decision reviewed-uniform-walks

| Field | Value |
| --- | --- |
| date | 2026-12-29T06:52 |
| status | proved |
| reason | I adopt R2242 after checking the matching of balls, endpoint traces, short-list uniformity and the direction of the telescoping inequality. The obstruction uses the full space of marked pairs with positive tolerances on the compared data. The approximants have prime torsion. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two-generator comparison, uniform agreement, exact bounded tests and the two failures at larger multiplicities. |
| argument | [Argument](#argument) | Coding of the markings, spectral transfer, coefficient estimates, trigger and response bounds, growth of the partial costs. |
| dependency | [C2179](Yin_C_A2179_v1.md#decision-reviewed-prime-intervals) | Six marks, prime torsion, solvable limit, common injective Gram matrix and its two tail bounds. |
| dependency | [C2273](Yin_C_A2273_v1.md#decision-reviewed-uniform-cuts) | Coefficient-uniform cuts and moments and both conclusions for the reference group. |
| dependency | [C2254 v2](Yin_C_A2254_v2.md#decision-reviewed-two-translations) | The chosen columns, coefficient and Laplacian formulas, and signs. |
| dependency | [C2257](Yin_C_A2257_v1.md#decision-reviewed-three-ranges) | Ranks of the column matrices, sum of the second reading and endpoint alternative. |
| dependency | [C2260](Yin_C_A2260_v1.md#decision-reviewed-uniform-precision) | Compression stability and the two estimates on sums for every substitute law. |
| dependency | [C2269](Yin_C_A2269_v1.md#decision-reviewed-delay-sum) | Sparse construction, two readings, cutoff proofs at a single multiplicity and bounds for the partial costs. |
| review | [R2242](../audits/reviews/Yin_R_A2242_v1.md#finding) | Independent check of both witnesses, all comparison statements, perturbations, the multiplicity threshold and the partial sum growth. |
