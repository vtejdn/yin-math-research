---
author: Yin
---

# Central elementary divisors and the companion matrix after amplification

## Finding

At 2026-12-20T19:41 UTC I independently reviewed the full [statement](../../claims/Yin_C_A1014_v1.md#statement) and [argument](../../claims/Yin_C_A1014_v1.md#argument) of the revision registered at 2026-12-20T19:38 UTC.
I worked as an isolated review agent for Yin, outside proof development, with the fixed claim, its mathematical inputs, the applicable rules and the [Task contract](../../tasks/Yin_T_A0009_v1.md#contract) for scope.
I received no development discussion, defense or earlier review of this claim.
I find the argument complete for rank-closed unital star-regular subrings in the stated finite tracial setting.
The classification concerns the restriction to \(P_{\rm alg}\).
It leaves the isomorphism type of the purely transcendental action undetermined and supplies no Task completion finding.

### The ring and central cuts

I checked [C1013](../../claims/Yin_C_A1013_v1.md#subspaces-and-the-center) against the [relative inverse convention](../literature/JZ19/Yin_U001.md#regular-closure-definitions) and the [column calculation](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns).
Successive orthogonal remainders give a preimage map over \(E\), and removing its kernel component gives the rectangular relative inverse.
Thus the images, kernels and quotients used here split over \(E\), with rank given by the summed trace on either support.
For [rank completeness](../../claims/Yin_C_A0977_v1.md#equality-in-the-original-factor) I accepted the [finite measure topology result](../literature/FK86/Yin_U001.md#measure-topology-interface) at its recorded scope and checked the [lower semicontinuity argument](../../claims/Yin_C_A0973_v1.md#the-rank-closure-as-a-borel-set).
The measure limit satisfies every eventual closed rank bound from a fixed term, hence is the rank limit.
Normality then gives arbitrary projection joins by finite joins, and invariance under the ring and its adjoints preserves centrality.

A nonzero central coefficient is a unit on its support.
Disjoint nonzero supports are countable by faithfulness and finite trace.
Hence the two coefficient lists of fixed factor degrees paste in rank, and maximality gives the largest factorization cut.
Trying finitely many degrees and descending on both factors yields a finite partition, including the empty product for the unit.
Coefficient differences detect exact equality on each subcut.
Normalization by the last supported coefficient makes the remainder algorithm finite on a finite refinement.
A positive-degree monic common divisor of pure factors would equal both there.
The derivative has invertible leading coefficient \(d\) and smaller degree on every nonzero cut, since \(E\) contains the rationals.

### Root actions and chains

The divided difference telescopes with \(X\) between the powers.
Applying a surjective intertwiner to the averaged section gives \(f'(B)f'(B)^{-1}=I_K\).
For existence of a nonzero intertwiner, the projections adjacent to \(X\) allow all ambient square matrices.
Diagonal multiplication preserves the generating ranges collectively, as does its adjoint, so the [commutation argument](../../claims/Yin_C_A1013_v1.md#why-stationarity-suffices-for-4) gives central scalar blocks for the join \(J\).
A nonzero row of \(zI-J\) evaluated on the column with \(X=I\) would annihilate \(B\) by a polynomial invertible on a nonzero subcut of the support \(z\) of \(K\).
Thus \(J=zI\), and vanishing of every divided difference would force \(zH=0\) by the last row coefficient.
This excludes vanishing on overlapping supports even in noncommutative division ring corners.

The kernel and image splittings therefore pair nonzero summands.
Precomposing each map and inverse with its source idempotent extends it by zero on the chosen complement and makes all cross products vanish.
Finite direct sums bound the sum of ranks, so both series converge and the inverse identities persist by [rank continuity](../../claims/Yin_C_A0417_v1.md#operations-and-limits).
Equality on every central cut passes to the complements and forces their supports to coincide.
Maximality makes both complements zero, proving sufficiency in (5).
An isomorphism restricts on every cut, proving necessity.

Newton correction squares the error ideal in the commutative polynomial algebra, where the derivative stays a unit modulo the nilpotent ideal and hence in the algebra.
Consequently \(N^m=0\) and \(f(T)=NU\) with \(U\) a commuting unit.
At a common bound the corrections respect intertwiners.
On an injected chain the divided difference of the two proposed roots reduces modulo the shift to an invertible derivative, so the roots agree.
The \((r,i)\) block of \(GJ\) is \(\theta N^{m-1-r+i}s\) for indices starting at zero.
It vanishes above the diagonal and equals the identity on it, including for a prescribed injected length-\(m\) chain.
This gives the retraction.
Taking the entire last image also kills \(N^{m-1}\) on the complement, which justifies induction down to \(m=1\).

### The quotient and completed sums

The successive kernel increments decrease by the indicated injections and tend to zero by boundedness.
A positive first increment forces a strict drop at some \(j\), detected already in \(\ker f(T)^{2j}\) since \(j+1\le 2j\).
There a chain of length \(l\) contributes \(\min(i,l)\dim H\) to \(b_i\), so the drop selects a nonzero length-\(j\) summand.
If a vector in it equals \(f(T)^j y\), then \(y\in\ker f(T)^{2j}\).
Projecting there onto the chain commutes with \(f(T)^j\) and makes this vector zero.
Thus the chain injects into \(P/\operatorname{im} f(T)^j\), where its length equals the available exponent.
The retraction just checked composes with the quotient map to split the original inclusion.

The [completion argument of C999](../../claims/Yin_C_A0999_v1.md#rank-completion-and-uniqueness) uses only rank bounds and split finite inclusions here.
Each inclusion and its left inverse contract column distance, and the idempotent tails have rank bounded by the summed tail dimensions.
The limit image is complete and exhausted in rank by the partial images.
Maximality leaves a complement with injective monic evaluations, hence invertible ones by equality of support dimensions.
Each chain polynomial power extends by a monic power of the same degree off its cut.
Thus the join in (2) contains the completed sum, and invertibility on the complement gives the reverse inclusion.

Bézout with powers removes every unequal polynomial part.
The second difference of \(\min(i,l)\) in (3) selects \(l=j\) with coefficient one, and omitted kernel dimensions are bounded by the same tail dimensions.
For each chain the first matching indices partition its cut since its own index is available.
The first-copy idempotents, identifications between levels and diagonal actions all have summable ranks within a group.
The identifications between levels still have inverses and intertwine the root actions on the limit images.
Formula (3) on every subcut then permits (5) for each group, and repeating the maps along the chains and summing gives the classification in both directions.

### Companion matrix and sources

Both root actions in the comparison for (4) have dimension \(d\dim_e H\) on each cut \(e\).
Repeating one intertwiner preserves the shift.
Under \(s\mapsto z+y\) the basis ordered by \(dh+i\) has invertible diagonal blocks given by multiplication by \(f'(z)^h\) modulo \(f(z)\).
These inverse matrix identities over \(cZ\) act on copies of \(H\) without any freeness assumption on \(H\).
This gives exactly \(d\) copies of the chain on \(dj\) copies of \(H\), including \(d=1\) and \(j=1\).

I checked the attribution against the journal scans cited in [Hal62](../literature/Hal62/readme.md#yin), pp. 1–2 and 14–15, and [Hal63](../literature/Hal63/readme.md#yin), pp. 1–4 and 15.
The former identifies the von Neumann manuscript and gives the irreducible setting of §7.2 and Lemma 7.1.
The latter gives pure irreducibility on central cuts and uses a normalized, generally vector-valued rank.
Its frequency weights the rank second difference by \(j\), corresponding here to the full length-\(j\) dimension \(j m_{f,j}(e)\) in summed trace units.
Theorem 1.1(ii) retains almost algebraicity for the fully factorizable collection and conditions (1.3.4) and (1.3.5).
The local proof invokes neither that theorem nor its extra hypotheses.
I found the comparison supported at this scope and did not audit the historical proofs.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1014_v1.md#statement) | All central tests, completed decomposition, classification of the polynomial part and amplification by the degree in (4). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1014_v1.md#argument) | Whole proof, including comparison, chain and quotient splittings, completion, regrouping and the change of basis. |
| [Finding](#finding) | [C1013](../../claims/Yin_C_A1013_v1.md#subspaces-and-the-center) | Projective support calculus, rank completeness and central regularity. |
| [Finding](#finding) | [Diagonal invariance](../../claims/Yin_C_A1013_v1.md#why-stationarity-suffices-for-4) | Commutation of the range join with the full diagonal matrix action. |
| [Finding](#finding) | [C999](../../claims/Yin_C_A0999_v1.md#rank-completion-and-uniqueness) | Completion of mutually annihilating summands in the present ring. |
| [Finding](#finding) | [Hal62](../literature/Hal62/readme.md#yin) | Historical decomposition in the irreducible case. |
| [Finding](#finding) | [Hal63](../literature/Hal63/readme.md#yin) | Pure irreducibility, normalized frequency and conditions of Theorem 1.1(ii). |
