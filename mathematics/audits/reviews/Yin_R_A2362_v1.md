---
author: Yin
---

# Integer translates at fixed spectral law near a group element

## Finding

At 2026-12-29T17:23 UTC I independently checked the whole statement and argument of [C2392 v1 as proposed](../../claims/Yin_C_A2392_v1.md#decision-initial) for Yin.
I worked in a separate context, took no part in development and received the fixed proposal before inspecting the required inputs.
I used no development discussion, author defenses or prior review findings.
I found the proof valid in both conditional cases and in the unconditional case with torsion.
I checked the cited results at the interfaces used here, without re-auditing their full proofs or assessing completion of any Task.

### The integral operator

The congruence kernel in C121 is infinite and torsion-free, and finite-index induction applies twice.
An infinite finitely generated abelian quotient would give almost invariant vectors without invariants by pulling back the interval vectors from \(\mathbb Z\).
Thus the derived group \(N\) has finite index and remains infinite, finitely generated and Kazhdan.
The energy identity for \(D\) controls every generator displacement.
Without a uniform gap, a direct sum of orthogonal complements of the invariant vectors would have almost invariant vectors and no invariants.
The gap thus holds in particular on that complement in the universal representation.
With \(D=2|S|\Delta\), the strict threshold \(1/(2|S|L)\) therefore gives exactly \(D^2-D/L\) after rescaling Ozawa's certificate.
Only the regular representation is used for inversion, where the invariant subspace vanishes.
Conjugation by \(D^{-1}\) gives the claimed squares for \(1-A\), and the corresponding operation on \(D/L\) gives those for \(A\).
The identities for \(1-A^2\) and \(1-A^4\) use sums and congruences of squares with rational weights, all with bounded factors.
Separately, telescoping products of commutators expands \(s^{-1}-1\) into left multiples of \(ac-ca\), leaving the factor \(s-1\) on the right in (4).
Symmetry also gives \(D=-2\sum_{s\in S}(s^{-1}-1)\).

### Simultaneous construction and laws

C1093 and C491 give the required half projections in their respective closures under the indicated failures.
C2090 supplies the universal equivalence with complete deletion, allowing the group to change.
In the unconditional case the site groups of C2312 retain the starting group of order two.
The four-square descent works also at the endpoints of the rational data.
For odd \(1<m<p\), the reduced quaternion has nonzero norm since \(m^2\nmid mp\), and \(q\bar r\equiv q\bar q\equiv0\bmod m\) guarantees that \(q\bar r/m\) has integer coordinates.
The four numerators bounded by \(b\) preserve the growth bound, and finite search and the binary tails preserve the simultaneous computability required in the first row.

The first returns for \(1,d\) have matching output events and exponents \(j+1\) on \(b_0E_j\).
The inverse in the return formula is an actual unit by exhaustion at the next mark.
Removing one \(d\) and flipping bit zero yields the full diagonal label.
Free product reduction leaves a free pair at each index alongside \(\Gamma\), so both right changes are automorphisms of the indicated subgroup.
Their actions there commute and determine the changes of the bounded sums even though the stable letters need not commute.
The subgroup generators and their images are enumerable in the recursive case.
HNN normal form preserves injection and torsion-freeness, and the other products have the claimed properties.
C413 applies to the whole resulting recursive group.
Right cosets preserve the regular norms, traces and affiliated operations through the embedding.

For \(n\ge3\) both rational scale factors lie in \((0,1]\).
The commuting factors in (7) allow the displayed telescoping sum for \(1-b^2\), with at most four squares for the varying constant and fixed counts for the remaining terms.
The column has squared length one, and orthogonality to the extra coordinate gives squared length two for the reflection vector.
Thus one size works for both families and all \(n\).
The flips on an independent copy give matrix units by orthogonality, with trace weight \(1/M\) and faithful scalar realization.
The unused coordinates accommodate the integer part and one fractional remainder of \(M\theta\), including a zero remainder for a terminating expansion.

The signs in \(Q_p E Q_p^*\) give \((P_n-E)^2=t^2 I\) on the rotated coordinates.
The rotation distance \(2/\sqrt{n^2+1}\) bounds both conjugating and unitary perturbations as asserted.
The phase character acts before adjoining the automorphisms and fixes the entire completion, so \(\tau((xQ_u)^a)=0\) for each nonzero integer \(a\).
The two cyclic factors are independent of it.
The three arcsine variables enter with coefficient \(1/12\), giving the stated interval, mean and norm bound.
The \(L^{3/2}\) convolution estimate in C2368 gives continuity, and interior boxes give strict positivity.

### Signed operations

Since \(S_aS_k=S_{ak}\), the combination \(R_{ak}-R_a-S_aR_k\) cancels the entire adjoint term for all three sign choices.
The resulting congruence for \(J\) gives \(acJ\equiv Ja^{-1}c^{-1}\equiv caJ\) in the two-sided additive span.
Thus (4) produces the left action of \(D\) using only fixed integer operations.
For \(Z=xQ_u\) the acting copy is \(x\Gamma_0x^{-1}\), giving (8) after multiplication by \(x^{-1}\).
The constant and cyclic terms of \(24Y_n\) are fixed in this difference.
The next mixed difference kills both the reference output \(D_0\) and the projection reference \(-E\), as well as the outputs on \(1\).

Only the two opposite entries involving both lists can survive.
The partition commutes with \(b\), so the changes at \(j\) insert \(g-1\) on the left of \(A^2\) and \(h^{-1}-1\) on the right.
Only here is commutation with \(D_0\) needed for \(D_0A_0=1/L\) in both orientations.
The signs are equal for \(-P_n\) and opposite for \(D_0Q_u\).
The factors \(ct\delta_p=t\delta_u=1/n\) give (9).
The second separation uses \(u_j\Gamma u_j^{-1}\), leaving \(DA^2\) after removing the two outer letters.
The right combination gives \(DA^2D=1/L^2\), so multiplication by the integer \(L^2\) suffices.
Right multiplication by \(f_{k+1}\) leaves the first atom, its conjugates sum to one, and the \(2^{j+1}\) bit patterns partition the identity, also for \(j=0\).

All extracting words are independent of \(n\).
Ordered flips telescope in length and the extra free factor separates both label lists at logarithmic cost, also after \(n\) repetitions.
The triangle inequality on the difference from the reference forces at least \(n|r_j|/2\) terms for output \(r_j1\).
The factorials meet C2312's bound since \(1+2\cdot10^{-10}<1/(1-10^{-9})\).
Divisibility excludes every prime test, while the last half of the factors gives unbounded \(\log q_j/(n2^j)\) for each fixed \(n\).
Hence both tests fail on the same operators arbitrarily near the fixed reference under the corresponding failure hypothesis.
No conclusion about individual logarithmic finiteness follows here.

### Source scope

I checked [Ozawa v3, pp. 1–2](../../literature/pdf/Oza16--arxiv-v3.pdf#page=1) for the normalization and strict rational implication, [Shalom, Corollary 1, p. 148](../../literature/pdf/Sha99.pdf#page=5) for \(n=3\), and [Chiodo v4, Theorem 3.9](../../literature/pdf/Chi14--arxiv-v4.pdf#page=6) for the countably generated scope.
I checked [the HNN source used through C491](../../claims/Yin_C_A0377_v3.md#normal-form-source) against [DW13 v3, Proposition 3.3, Example 3.12 and Remark 3.13](../../literature/pdf/DW13--arxiv-v3.pdf#page=22) on pp. 22, 24–25.
I accept these inputs at the stated scope without a fresh proof audit.
[Sun v14, Section 1, p. 1](../../literature/pdf/Sun17--arxiv-v14.pdf#page=1) identifies the classical four-square statement proved locally.
I found no unresolved source issue in the inspected uses.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2392 statement](../../claims/Yin_C_A2392_v1.md#statement) | Both conditional rows, torsion version, four laws, uniform operations, costs, factorials and local tests. |
| [Finding](#finding) | [C2392 argument](../../claims/Yin_C_A2392_v1.md#argument) | Whole argument from the integral certificate through the ambient embedding and test implications. |
| [Finding](#finding) | [C121](../../claims/Yin_C_A0121_v1.md#decision-property-t-bending-test) | Congruence subgroup and finite-index induction. |
| [Finding](#finding) | [Ozawa U001](../literature/Oza16/Yin_U001.md#oza16-u001) | Uniform normalization and rational squares under a strict full spectral gap. |
| [Finding](#finding) | [C2368](../../claims/Yin_C_A2368_v1.md#decision-reviewed-integer-translates) | First returns, changes of labels, adjoint separation, density, growth and both test definitions. |
| [Finding](#finding) | [C1093](../../claims/Yin_C_A1093_v1.md#decision-reviewed-universal-tails) | Regular half projection and right-coset transfer. |
| [Finding](#finding) | [C491](../../claims/Yin_C_A0491_v1.md#decision-reviewed-torsion-free-circuit) | Half projection using actual inverses under universal failure. |
| [Finding](#finding) | [C2090](../../claims/Yin_C_A2090_v1.md#decision-reviewed-universal-deletion) | Equivalence of the universal assertions. |
| [Finding](#finding) | [C2312](../../claims/Yin_C_A2312_v1.md#decision-reviewed-full-partition) | Simultaneous values, bit actions, closure choices, torsion and effective cases. |
| [Finding](#finding) | [C413](../../claims/Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | Universal embedding for the recursive torsion-free construction. |
