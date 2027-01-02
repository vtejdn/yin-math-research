---
author: Yin
---
# Divergent logarithms on one conjugation orbit

## Finding

At 2027-01-02T04:07 UTC an isolated agent for Yin independently checked the full [statement](../../claims/Yin_C_A3018_v1.md#statement) and [argument](../../claims/Yin_C_A3018_v1.md#argument) of C3018 v1.
The reviewer had no part in development and received the fixed mathematics, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the scoped inputs below, without prior findings or author defenses.
I find the claim valid at all its stated parameters.
This concerns one group with torsion for each given enumeration and does not settle the torsion-free question or constitute a completion review.

### The marked action and the finite tests

The [C2954 reduction](../../claims/Yin_C_A2954_v1.md#two-permutations-and-two-coordinates-modulo-a-power-of-two) applies with \(g=K l_j\ge8\) at each entry.
For each nonempty reduced word of length at most \(g\), its integer matrix differs from the identity by a nonzero entry of absolute value at most \(3^g+1\), strictly below the modulus.
If the index is still absent at stage \(n\), any later entry gives \(g>n\).
Thus the decision for words of length \(n\) is permanent, including for the nonpositive components.
These decisions suffice to compare positions and to apply both directions of the shift, since the origins are indexed by all of \(\mathbb Z\).

The permutations respect conjugation by \(d\) since \(c\) and \(d\) act trivially on positions and bits.
The bit rotation commutes with the position permutations.
Translating the initial lamp reaches every coordinate, and the acting group is torsion-free by successive projection to the two infinite cyclic factors and reduction in the free kernel.
Collection therefore gives a finitely generated group with decidable word problem and with torsion confined to the binary lamps.
The images of \(s,x\) are free, and the conjugate of \(c\) commutes with every lamp.
This gives the inversion formula and the commutator \(z_j\), which is the translate of \(z_0\) since \(t\) commutes with \(s\).
The ten adjacent pair sums are independent by eliminating from coordinate zero, so the two tests at one point are independent even though the pairs can share individual bits.

### Spectral measures

The factor \(32^2\) clears both projection denominators.
The quadratic form before scaling is the sum of the squared norms of \((I-P)\xi\) and \(\partial P\xi\).
In the basis \(hu\) the identity vector becomes the constant function on the lamp dual at \(h=1\).
Left action of a lamp reads its conjugate by \(h^{-1}\), so the probability space gives precisely the two root diagonals with their sum as trace.
The columns indexed by \(h\) have heads \(ah,bh\) on the free tree even when the lamp action has a finite image.
On the event that all ten conditions hold at every site of the finite component, the fiber is \(32^2\partial^*\partial\) for the full free incidence row.
Its kernel has summed dimension at least \(2-1\) by the initial and final projections of the polar decomposition.
The event probability is \(2^{-10|Q_j|}\), giving the required kernel mass.

In the free component, each distinct edge imposes an independent test of probability \(1/32\).
The traversal bound gives \(\Pr(L\ge n)\le 2^{-n}\), hence finite components almost surely by countability.
Summing the cut estimate on a tree gives \(\|\xi\|^2\le L(L+1)\|\partial\xi\|^2\) there.
Closed edges have eigenvalue \(32^2\), covering also the isolated root.
Both root measures have lower spectral bound \(32^2/(L+1)^2\) in each such fiber.
The exponential tail controls every inverse moment, and the summed log is at least \(4(\log 32-1)>0\).
The sites in the coupling ball are distinct since \(2(l_j+1)\le K l_j\).
If \(L<l_j\), the ball includes every incident boundary test and thus fixes both root measures even if the exterior has infinite clusters.
The exceptional probability costs at most \(4\,2^{-l_j}\) on the summed measure for any test bounded by one.

The independent positive scalar in [C1114 (1)](../../claims/Yin_C_A1114_v1.md#statement) has no kernel, so adding it preserves injectivity even on a nonzero kernel of \(K_j\).
The product law gives the good bounds by domination by \(K_j\), and in the finite component gives the scalar lower tail multiplied by at least \(2^{-10|Q_j|}\).
The integral of \(u^{-1+10^{-10}}\) diverges at infinity and the positive log part is bounded.
For [C3017's matrix units](../../claims/Yin_C_A3017_v1.md#common-operations) the two diagonal projections have trace \(1/4\) each.
Consequently \(W_j\) has the claimed half mass from the complement and the scaled summed law with weight \(1/4\), giving the stated log formula and preserving the test bound after integration against the scalar law.
The [two further outputs](../../claims/Yin_C_A3017_v1.md#two-forms-of-a-single-term) meet the injectivity and inversion hypotheses.
Counting \(c\) modulo two is invariant under inversion and kills all fixed labels, separating the moving term in \(Z_j\).
The copy equations leave just the indicated moving entry with the row and column bounds.
The two log identities add nonnegative constants to positive multiples of the input log.
The spectral comparisons preserve all finite inverse moments, and their fixed dilations only translate the logarithmic threshold.

### Precision and recognition

The formal constructions choose all auxiliary factors and words before \(K\) is fixed.
In the tested alphabet the third free letter \(s^jcs^{-j}\) and \(a,b\) generate a free triple, also at zero.
In a pair of prefix tests the common prefix cancels after projection to \(a,b\).
Only the intervening subword and the accumulated bit rotations matter, also for inverse occurrences.
Thus no extra factor of two is needed for the word length.
With \(K=8w\), the length \((4n-2)w\) for the odd moment of \(X_{F_j}X_{F_j}^*\) is within the guaranteed range for \(1\le n\le l_j\).
The [C3013 markers](../../claims/Yin_C_A3013_v1.md#a-single-central-variable) use only powers of the two independent infinite cyclic unitaries in these tests.
The common formal bound permits the same \(m\) throughout.

In [C3015 (2)](../../claims/Yin_C_A3015_v1.md#a-single-positive-integer) the coefficient at \(N\) uses only odd moments through \(2N-1\), with just the constant \(h\) at \(N=0\).
Thus each observation is uniformly computable, and exact agreement holds for \(0\le N\le l_j\) simultaneously for every \(q\ge2\) and every permitted \(m\).
It supplies in particular the first \(l_j\) diagonal integers to [C3016](../../claims/Yin_C_A3016_v1.md#precision-below-the-critical-length).
Its exponential estimate applies for each strict margin \(0<\epsilon<\mu\), with computable constants for rational margins.
At \(l_j=\infty\) every finite observation agrees directly.
The [representation assertion](../../claims/Yin_C_A3016_v1.md#a-single-fixed-matrix) compares each evaluation with the same zero input at fixed parameters, since both \(1-v\) and \(1-v^{-1}\) vanish there.

For \(W_j\), product trace allows averaging over the two independent circles at fixed scalar value.
The [conditional variable](../../claims/Yin_C_A3015_v1.md#an-exact-conditional-expectation) has the same law at both inputs.
For each of the two eigenvalues in \([0,\sqrt m]\) its test is bounded by \(\sqrt{N/m}\) by the geometric sum and the reciprocal bound, including the zero test when \(N=0\).
The summed test therefore costs at most \(8\,2^{-l_j}\sqrt{N/m}\), with no restriction relative to the critical length.
The shorter range follows by taking \(\sqrt N\le 2^{l_j/2}\) at finite \(l_j\).
Finally a recognizer for finiteness would enumerate the complement of diagonal halting, contradicting the [diagonal argument](../../claims/Yin_C_A2174_v1.md#the-two-recognition-obstructions) even with the two computable procedures supplied.

### Sources and limits

I checked [Chi14, arXiv v4, Theorem 2.2, p. 3](../../literature/pdf/Chi14--arxiv-v4.pdf#page=3) and accept its statement without reviewing its proof.
The product uses the decidable support subgroup of C1114, so enumerating trivial words supplies a recursive presentation.
The embedding preserves the set of torsion orders, which implies that each finite subgroup is elementary abelian by inversion.
Right cosets preserve the regular laws, and injectivity of the embedding preserves the distinct support terms.
No word algorithm for the ambient finite presentation is used.

I checked [LNW08, arXiv v2, Section 3.B, (3.3)–(3.5)](../../literature/pdf/LNW08/arxiv-v2.html#S3.SS2) and the [edge model in C402](../../claims/Yin_C_A0402_v1.md#half-edges-and-the-return-to-the-identity) as attribution for edge lamps.
The random walk result is not used to infer the incidence law.
The [C2636 comparison](../../claims/Yin_C_A2636_v1.md#statement) accurately describes the varying primes and the limiting law.
I found no missing source for the new argument.
The fixed upstream results, including the inherited marker properties and the C1114 scalar bound, were checked for applicability and taken as inputs without a recursive audit of their proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C3018 v1 statement](../../claims/Yin_C_A3018_v1.md#statement) | All four families, torsion and word problem, spectral estimates, integer observations, precision, representations and recognition. |
| [Finding](#finding) | [C3018 v1 argument](../../claims/Yin_C_A3018_v1.md#argument) | Complete proof including the action, incidence fibers, coupling, transfers, embedding, length and parameter ranges, computability and source applicability. |
