---
author: Yin
---
# Missing heights in exact arithmetic constructions

## Finding

At 2026-12-31T01:03 UTC an isolated agent for Yin independently checked the full statement and argument of C2643 v1, including its applications.
The reviewer took no part in development and received the fixed mathematical inputs and the task contract without prior findings or author defenses.
The mathematical argument passes at its stated scope.

### Matching coefficients

For left multiplication, changing the coordinates at vertices by \(d_v\) changes an edge \(g\) from \(c\) to \(r\) to \(d_r^{-1}g d_c\).
Taking \(d_v\) from the tree paths makes tree labels trivial.
As in C2639, each remaining label is then a based walk product, and these labels generate all such products, with a change of basepoint acting by conjugation.
This reasoning applies component by component even when the ambient group is larger than the walk subgroup.

Two matchings of a fixed square minor have equal boundary on the entire graph, including zero incidence at omitted vertices.
The fundamental cycles give all circulations since the off-tree coordinates determine them and a forest carries no nonzero circulation.
Their images span the rationalized height group, so the kernel has dimension \(h\) after summing over components.
Projection onto \(h\) independent edge coordinates separates each fiber of matchings.
Each signed occurrence contributes separately, hence cancellations can only reduce the absolute coefficient.

Equality forces all \(2^h\) patterns with a common determinant sign.
On the full cube an affine binary function has range of width at most one, while each nonzero slope has modulus one.
At a varying vertex the incident coordinates must therefore pair a bit with its complement to keep their sum one.
This exhausts the vertex, so each bit controls vertex-disjoint alternating cycles, possibly of length two, with no vertex shared across bits.
Each selected edge ensures its change is nonempty.
The connected example has \(3h-1\) edges and \(2h\) vertices for \(h\ge1\), trivial heights and determinant \(2^h\).
For \(h=0\) the unit example has a single term and no changes, as does the empty minor.

### Exact elimination

The vertex factors cancel at internal indices in the Schur complement and appear in reverse roles on the inverse.
Augmentation forces the auxiliary row and column counts to agree in each component, since an invertible rational map respecting that direct sum is bijective on every summand.
For the full component subgroup \(H\), projection to \(\mathbb QH\) is a bimodule map over \(\mathbb QH\).
Applying it to both inverse equations gives the same inverse by uniqueness.
Thus each nonzero translated group term of the specified Schur or inverse entries lies in the corresponding subgroup by linear independence.
The componentwise Laurent maps preserve the identities, including invertibility.
The enlarged determinant is a signed monomial times the nonzero integral auxiliary determinant times \(\prod_i q_i\).
One nonzero coefficient gives (2), with auxiliary determinant one for the empty block.

For the inverse minor the row and column index sets must be exchanged when deleting indices in the original matrix.
After the indicated permutations, adding \(tI\) to the complementary block makes it invertible over the rational function field, while the whole determinant remains nonzero at \(t=0\).
Block elimination gives the complementary determinant divided by the whole determinant for the leading inverse minor.
Clearing denominators permits specialization even for a singular complementary block.
The monomial factor merely shifts coefficients, so the reduced denominator of the product divides each coefficient of the whole determinant.
For a separate block with an inverse entry \(u_i/b_i\), one height class thus contains at least \(b_i\) matchings.
Projection on independent coordinates of their difference span gives dimension at least \(\log_2 b_i\).
These spans form a direct sum by disjoint edge support even with nonzero entries between blocks, proving (3).

### Applications

* C1108 has \(JT\) copies of the pivots \(D_0Q_g\), each with multiplicity \(m_g\ge m_0\).
  The table prime sets partition the primes, giving the lower bound \(JT m_0\log_2 Q\).
  The acyclic gate equations eliminate by back substitution over the group ring even with shared inputs.
* In C1222 each of the \(t\) stages retains two pivot blocks on distinct variables before identity augmentation.
  The shared outer inputs and interstage rows disappear upon selecting the pivot rows and columns after gate elimination, giving the factor \(2t\).
  At parameter two in C560, \(a^2=z^7=c\) of infinite order gives identity coefficient \(-7\) in \(W_{11}\).
  Write \(d\) for the identity coefficient of \(S_{11}\).
  Taking diagonal identity coefficients of Gram matrices sums squared coefficients, giving successively \(d\ge49\), then at least \(d^2-d\) for \((S^2-S)_{11}\), then at least \((d^2-d)^2\) for \(((S^2-S)^2)_{11}\).
  The additional Gram term cannot lower this bound at any of the \(k_t\) positions.
  A gate with argument and result labels \(g,f\) transports by \(f^{-1}g\) after signs are removed.
  Equal products on two paths with common endpoints remain equal under vertex changes, giving a zero-height circulation.
  Separate term leaves give a private edge in each difference, so the \(k_t\) differences remain independent even with shared path segments.
* C2542 uses \(p^m I_b\) and then \(p^m I_{2b}\), with \(b>0\) already forced by the nonzero modular target \(1-h_{z,u}\).
  The forward and reverse generator steps have triangular unit pivots in solving order.
  This gives \(bm\log_2 p\) and \(2bm\log_2 p\) whenever the respective pivots survive exact elimination.
* In C1483 the side-preserving edge symmetries lift by the even-traversal criterion and the sheet translations act transitively on each fiber.
  This makes the inverse entries on reversed edges constant, hence \(1/3\) from the unit diagonal of the product and degree three.
  Removing an edge changes the port value to \((1/3)/(1-1/3)=1/2\).
  The \(3m\) edges give disjoint replacement blocks, so (3) gives \(h\ge3m\) also for the stated relabelings retaining the inverse condition.

The distinction from regular invertibility is substantive.
The element \(2-\zeta_1-\zeta_2\) in C1222 has real part bounded below by \(2-\sqrt3\) in the regular representation, yet vanishes at the trivial character.
The test gives no general estimate for the omitted-zero logarithm in the summed trace and resolves neither torsion-free question of A0006 v2.

### Source scope

The six project inputs supply the construction details used above.
This review covers those interfaces only and makes no assessment of their other results or the full task.
The complementary-minor identity is Jacobi's identity, proved locally in C2643.
I found no precise source attribution there for that identity.
Verification of a bibliographic locator remains open outside the isolated inputs and does not affect the local proof.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2643 statement](../../claims/Yin_C_A2643_v1.md#statement) | All graph, coefficient, equality, sharpness, pivot and inverse assertions and their quantifiers. |
| [Finding](#finding) | [C2643 argument](../../claims/Yin_C_A2643_v1.md#argument) | Whole proof, all four applications, limits and direct mathematical interfaces. |
| [Finding](#finding) | [C2639 tree change](../../claims/Yin_C_A2639_v1.md#necessary-rank) | Based walk subgroup, tree normalization and generation by remaining edges. |
| [Finding](#finding) | [C1108 argument](../../claims/Yin_C_A1108_v1.md#argument) | Prime partition, widths, (13), circuit convention, final scale and repetitions. |
| [Finding](#finding) | [C1222 argument](../../claims/Yin_C_A1222_v1.md#argument) | Two free copies, regular inverse example, successive stages, gate elimination, augmentation and separate term chains. |
| [Finding](#finding) | [C560 argument](../../claims/Yin_C_A0560_v1.md#argument) | Infinite-order powers, normalized relator entries and the squares in (4) at parameter two. |
| [Finding](#finding) | [C2542 argument](../../claims/Yin_C_A2542_v1.md#argument) | Nonzero modular target, widths in (8) and (9), generator chains and their pivots. |
| [Finding](#finding) | [C1483 replacement](../../claims/Yin_C_A1483_v1.md#an-edge-replacement-of-prescribed-girth) | Port entry after deletion and multiplicity of disjoint replacement blocks. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace convention, omission of zero and comparison with the two torsion-free questions only. |
