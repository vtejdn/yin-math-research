---
author: Yin
---
# Independent review of the trace bound from even cell stabilizers

## Finding

At 2026-12-23T12:24 UTC I found that the [proposal of 2026-12-23T12:21 UTC](../../claims/Yin_C_A1409_v1.md#decision-initial) proves all three assertions and the additional normalization (4).
I reviewed the whole proposal in a separate agent context for Yin, without participating in its development or receiving proposer discussion, defenses or prior findings on this submission.
I first checked the argument against the mathematical inputs, then checked the applicable reviews of those inputs and the two standard constructions identified below.
The estimates supply common denominators, with no assertion of minimality for (2) or (3).

### Prime by prime

At a stabilizer \(F\) the normalized regular character detects just the identity.
Since \(|F|\mid d\), a power prime to \(d\) preserves this test, so uniqueness in C1403 fixes the rational idempotent on the whole skeleton.
On the relative group one only needs the coefficient operation to fix the representation rings of the cells just attached.
For these \(F\), the congruence modulo \(h_j\) fixes each element under the power map, leaving the Bott factor \(k^j\).
The localized obstruction vanishes because it is rationally zero in a torsion-free group.
At an odd step the relative degree-zero group vanishes.
At an even step the error in a lift comes from the rational relative group, so the difference operator kills it and multiplies the desired rational class by \(k^j-1\).
The prime-to-\(p\) part of that multiplier is invertible locally.

For \(p\mid h_j\) in the first case of (1), the first binomial term alone has lowest valuation on taking a \(p\)-th power, including at two since the starting valuation there is at least two.
For odd \(p\nmid h_j\) the generator has order \(p-1\) modulo \(p\), and varying the lift by \(p\) changes its \((p-1)\)-st power by \(p\) times a unit modulo \(p^2\).
Thus the nonzero cost is \(1+v_p(j/(p-1))=1+v_p(j)\).
When \(p=2\) and \(4\nmid h_j\), the choice \(3\) satisfies the required congruence modulo \(2^{v_2(h_j)}\).
For even \(j\) its cost is \(3+v_2(j/2)\), and for odd \(j\) it is one.
Prescribing one digit beyond the resulting valuation and imposing the other congruences away from \(p\) gives a positive \(k>1\) in every case.
This works even if \(h_j\) has factors outside \(d\).

The vertex cost is \(v_p(d)\), including when there are no positive even steps.
C1403 excludes primes outside \(d\) and converts the integral multiple to the summed trace by the integer index pairing.
This uses only isotropy orders on a finite proper complex.
For a model, the bound is uniform before passing to the assembly colimit.
In particular \(d=1\) gives integrality.
The introductory comparison with C1406 holds, for example when \(d=2\), \(m=2\) and all higher cells are free.
The two-adic exponent from (2) with \(h_j=1\) is \(1+1+3=5\), whereas C1406 gives \(1+2=3\).

### Groups and models

Each \(K_T\) acts by translation on the Cayley graph of its hyperbolic overgroup.
This gives precisely the free vertex action on a bounded-valence hyperbolic graph used for rank representatives and assembly surjectivity in C1403.
Restriction of a model preserves the relevant fixed sets and replaces stabilizers by intersections with conjugates.
Thus common bounds by divisibility for all \(K_T\) pass through C1356 (1), even for uncountable \(K\).
Uniform numerical bounds alone also give common multiples by taking least common multiples over the finite ranges.

The Bass–Serre action has no inversions, so every finite subgroup fixes a vertex and its fixed subtree is connected.
Over a finite fixed subtree, adding a leaf gives a homotopy pushout along a contractible fixed edge space with a contractible new vertex space.
The resulting fixed space is contractible by induction.
Every sphere in the full fixed CW complex meets only finitely many cells and therefore lies over a finite subtree.
This proves the model assertion without local finiteness.
For a finite graph one can bound all dimensions by using the finitely many vertex models and their restrictions to incident groups.
In part 3 the extra vertices contribute at most one dimension and an edge cylinder at most two.
Every stabilizer in dimension at least two consequently has order dividing \(h\), while the fixed vertex property makes the common multiple \(d\) sufficient throughout.
For a matrix over the actual regular closure, matrix regularity gives its range projection over the same ring.
C399 v4 (8) at the identity expresses its trace as a difference of group-ring nullities.
The summed trace makes each nullity the number of columns minus rank.
Right coset decomposition preserves the ranks on subgroups, where the same projection argument applies.

For the infinite virtually cyclic group the core is infinite cyclic of finite index.
The transfer on its centralizer multiplies the core coordinate by the index of the core in that centralizer.
Its kernel injects into the finite quotient by the core.
A reversing element negates the transfer by transporting the coset representatives, so its square has height zero.
This verifies the dihedral relation even if the lift of the reflection has order greater than two.
The subdivided line has finite isotropy and finite subgroups fix either a point or the whole line.
For an extra vertex the finite subgroup bound used here can be \(d\).
Conjugation by \(a^{h!}\) fixes the kernel \(F\) pointwise, so a second power \(h!\) removes the kernel factor from every conjugate.
Since \(C\cap F=1\), the exact index is \(|F|N\) or \(2|F|N\) according to the quotient, proving (4) also for \(h=1\).

### Sources and limits

I checked the cited project interfaces and their coverage in [R1360](Yin_R_A1360_v1.md#finding), [R1311](Yin_R_A1311_v1.md#finding), [R341 v4](Yin_R_A0341_v4.md#regular-graph-filtrations) and, for the comparison alone, [R1362](Yin_R_A1362_v1.md#finding).
Two standard facts proved locally merit attribution.
The induced cylinders are the construction in [Lück, Luc05, arXiv:math/0312378v2, §4.5, pp. 20–21, Theorem 4.9](https://arxiv.org/pdf/math/0312378v2#page=20), where compact open subgroups of a discrete group are exactly finite subgroups.
The finite-kernel quotient for infinite virtually cyclic groups is in [Lück and Steimle, LS16b, arXiv:1501.02602v2, p. 3, Lemma 1.1(i), (iii)–(v)](https://arxiv.org/pdf/1501.02602v2#page=3).
The power and index in (4) are checked separately above.
I verified these source statements for attribution and found no unresolved proof dependency.
This review covers C1409 v1 alone and does not re-audit the complete proofs of the prerequisites or assess Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1409_v1.md#statement) | All parts of (1)–(3), the single-complex case, uniform bounds, subgroups and the actual regular closure. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1409_v1.md#argument) | Whole proof, including the localized lifts, the tree and line models, the transfer and (4). |
| [Finding](#finding) | [C1403](../../claims/Yin_C_A1403_v1.md#decision-reviewed-assembly-bound) | Fiber uniqueness, relative Adams action, trace pairing, prime support, finite dimensions and rank representatives. |
| [Finding](#finding) | [C1356](../../claims/Yin_C_A1356_v1.md#decision-reviewed-finite-subtrees) | Finite-subtree hypotheses, embedding and denominator formula (1) for every subgroup. |
| [Finding](#finding) | [C399 v4](../../claims/Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Summed matrix trace, subgroup ranks and the projection calculation (8) for the actual regular closure. |
| [Finding](#finding) | [C1406](../../claims/Yin_C_A1406_v1.md#decision-reviewed-permutation-bound) | Comparison with (2) for free cells above dimension one. |
