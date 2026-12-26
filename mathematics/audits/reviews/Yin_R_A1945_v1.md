---
author: Yin
---
# Independent review of the singular spaces and vertex orbits of C1978

## Finding

At 2026-12-26T16:51 UTC I found the full [C1978 v1 proposal](../../claims/Yin_C_A1978_v1.md#decision-initial) of 2026-12-26T16:49 UTC correct with the stated restriction \(h\le m\) applying to **both** error bounds (3) and (4).
This condition matters for (4) too, since otherwise the index-one restriction of \(Y=C\) at \(k=n\) would give \(b=0\).
The exact orbit bound (2) holds independently of \(h\).
I reviewed the proposal as a separate agent for Yin with no role in its development.
I formed my findings from the fixed mathematics, the relevant [A0006 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the necessary inputs before checking the selected decisions and review findings of the dependencies.
I received no development discussion, defense or earlier review of this proposal.

### Distribution and size of the small spaces

On the unit interval the measure where the prescribed list is at most \(1/2\) is at most twice its integral error.
The strict tail in C1484 thus already gives \(Np\ge D/2\), so \(Lp\gg L^{\eta/2}\).
The polar unitary identifies the two singular laws.
One circuit of the stages acts on each digit once and on the bit by \(J\), hence two circuits give \(-I\).
The geometric sum for \(A^{-1}\) follows by multiplying by \(I-S\).
The two disjoint level blocks in a row or column of \(A\) are flat after division by two because \(U_0\) and \(U_0H\) are flat.
The unique opposite-bit return in the inverse uses \(HU_0^*=HFH\) on the starting digit and \(H\) on every other digit.
This gives modulus \(1/(4\sqrt M)\) throughout that block.

The endpoints prescribe the intermediate copy, its two old indices and therefore at most one old edge by simplicity.
Thus all 192 paths from each vertex give distinct positions, with unit coefficients in modulus.
The norm bounds follow from the unitary factors, the \(2m\) summands in the inverse and the cubic degree.
The inverse image under \(A_2^*\) of the small space of \(B_0\) has trace dimension \(np\) by polar decomposition on that space.
On the inverse image \(C\) has norm at most \(16e^{-L/2}\), so projection to the asserted spectral interval is injective there, giving the trace lower bound.
Integrating with the remaining mass bounded in spectral value by 48 gives the claimed logarithmic estimate since all factors are invertible.
In fact the reverse comparison using \(B_0=A_1^{-1}C(A_2^*)^{-1}\) bounds the decrease of the normalized logarithmic integral by \(2\log(m/2)\) relative to \(B_0\), by the same spectral comparison at every threshold.
This is negligible against \(DL/N\) because \(m=O(\log L)\).

For \(C^*\) the opposite-bit return in \(A_1^{-1}e\) places each summand in a different copy, and projection by \(\pi\) keeps them orthogonal.
The row permutations see every old diagonal at least \(\lfloor M/N\rfloor\) times, giving squared norm at least \(Np\lfloor M/N\rfloor/(16M)\ge p/32\).
For \(C\) the identical calculation uses the second index and column permutations.
In either case the part of \(Z\) outside the indicated low space has norm at most \(4e^{-L/4}\) by the bound on \(TZ\).
Eventually this is at most \(\sqrt{p/32}/2\), so \(\|Z\|\le m/2\) gives (1) including its constant.
For \(Tw=e\), the projection for \(|T^*|\) applied to \(Tw\) has norm at most \(e^{-L/4}\|w\|\) by polar decomposition, giving the asserted cost on each side.

### Recovery and the local translation argument

The cover inherits absence of four-cycles from the growing base girth because a simple cycle projects without immediate reversals.
Two distinct old vertices on one side therefore cannot have equal cubic neighborhoods.
Projecting an output neighborhood to the two outer indices gives \(S_i,T_j\).
The two consecutive levels determine their order even for \(m=2\), and the two different free digits of \(T_j\) determine all of \(j\).
Fixing a predecessor index in \(S_i\) then recovers \(y,u\) by the old neighborhood test, leaving exactly four twins.
Sign changes at a neighboring input preserve its line, and sign changes and permutations within the class act by a common orthogonal map.
The two orthonormal bases have mutual inner products of modulus \(1/2\), so the eight lines split intrinsically into two sets of four.
Each line has \(8\cdot3\) neighbors with one fixed intermediate first index.
Equality of their sets recovers that index, \(T_j\) and the same old row, so exactly the two successive classes reached from the intermediate index share the set.
Transposition exchanges the two indices and replaces the old graph by its transpose.
Each expanded edge identifies its two intermediate ends by these tests, and every old edge expands, recovering precisely the old copies by connectivity.

An auxiliary step frees the digit omitted at its starting level.
On an interval of \(h\le m\) levels, a walk visiting both ends and ending at a chosen level can prescribe each other digit in the interval on its last departure from the corresponding level.
This yields \(4^{h-1}\) classes per level and \(h4^h\) vertices in total.
On the full cycle the same freedom gives one component per fixed \(j,y,u\) with \(2m4^m\) vertices.
Any element moving a vertex within such an intrinsic finite set permutes it, so some positive power fixes a vertex, impossible for a nonidentity element of a free torsion-free action.
This argument works across disjoint copies and on either side.

Locally any other occurrence of a neighbor set or line subset shares a neighbor, hence lies within distance two.
Its class members and their incident signs require at most another three steps.
The radius-eight hypothesis therefore recovers all incident auxiliary edges with their two groups even at an endpoint.
A translation between middle vertices chooses a preservation or reversal of the level directions there.
At each subsequent vertex the incoming edge lies in the opposite group from its group at departure, forcing the same choice along the path.
Induction keeps the signed offsets unchanged or simultaneously negated, so every path within the interval maps inside it.
Thus the translation permutes the finite set, including when \(h=1\) and only the twin class is needed.
Shared neighbors keep the set in a single ambient copy, where right translations connect all vertices of a given type.
This forces \(4^h\) middle types locally and gives (2) from the full components.

### Windows, errors and inputs

Each label permutes the cosets, and the target coset and subgroup label at a fixed input recover the original label.
Injectivity on any subset of input types forces at least as many neighboring output types by equality of the two support traces, giving the matching by the finite criterion in C1416.
The matched surpluses and all unmatched row counts sum to \(q\).
If \(b+q<cn/k^2\) for small enough \(c\), the excluded intervals have total length at most \(kq<n/(4k)\).
The threshold therefore exists and retains at least half the inputs.
No edge from a retained type can reach a discarded output type because the latter has fewer positions than the threshold while the edge transports more than that many positions injectively.
Each retained input type has an unchanged column, so its full degree is \(\Delta\) with unit terms.
At most \(\Delta(q+b)\) slots are missing, fewer than the number of rows of each retained type.
One saturated row per type forces full degrees at least \(\Delta\) from retained inputs, hence exactly \(\Delta\) by equality of the two type counts.
For full restrictions the same argument applies to all types with \(n/k>\Delta b\), independently of matching.

Unmarked selected vertices now have all incidences accounted for in the selected graph, so leaving it along a reference path first requires a mark.
There are at least \(n/3\) possible unmarked output centers for sufficiently small \(c\).
The radius-ten balls about the marks have total size \(O_\Delta(q+b)\) before lifting.
For any affected output the center has at most \(h\) possible levels and \(4^h\) choices of digits, with the other data fixed.
Since \(4^h\le16k\) and \(h\le 2+\log_4 k\), the excluded count is \(O_\Delta((q+b)k(1+\log k))\).
This is less than \(n/3\) if either proposed lower bound fails with sufficiently small absolute \(c\), using \(1+\log k\le k\) in (3) and \(q=0\) in (4).
Shared-neighbor paths and the required radius-eight balls then stay in the selected graph.
The coset lift \(v\mapsto u_cv\) embeds this window in the full group graph.
Extension to the common group takes disjoint copies, and the signed coordinate operations transport these identifications consistently.
The local requirement of \(4^h>k\) types is impossible.

Integral coefficients charge each changed column and separately each occupied padding row at least one.
At a fixed output coset each original row term has at most one source coset, so the error has at most \(\Delta+R\) terms per row.
Column normalization preserves range, gives summed squared trace norm \(b\) and bounds squared operator norm by \(\Delta+R\) by rowwise Cauchy–Schwarz, proving the rank substitution.
For a full restriction each diagonal trace repeats by the index, preserving the logarithmic integral per coordinate.

I checked the relevant graph and list estimates against [R1441](Yin_R_A1441_v1.md#finding) and the coset, matching and rank arguments against [R1373](Yin_R_A1373_v1.md#finding) at their unchanged inputs.
These sources suffice for the uses here, including the matching criterion.
C1947 supplies the earlier comparison only.
I found no missing substantive source or unresolved mathematical premise in this scope.
The review leaves arbitrary changes of basis, realizations on general invariant subspaces and resolution of A0006 outside its conclusions.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Initial proposal](../../claims/Yin_C_A1978_v1.md#decision-initial) | Fixed proposal of 2026-12-26T16:49 UTC and its selected inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1978_v1.md#statement) | Entire construction, both singular spaces, logarithmic integral, recovery, orbit count and error bounds with the common condition on \(h\) for (3) and (4). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1978_v1.md#argument) | Whole graph reconstruction, finite components, local direction propagation, matching and degree counts, lifting and rank comparison, including the spectral calculations in the statement. |
| [Finding](#finding) | [C1484](../../claims/Yin_C_A1484_v1.md#decision-reviewed-logarithmic-girth) | Invertibility, connected simple cubic cover, growing girth, prescribed list for the unit interval, summed trace, size and depth. |
| [Finding](#finding) | [C1416](../../claims/Yin_C_A1416_v1.md#decision-reviewed-coset-realization) | Coset transport, signed coordinate changes, matching for injective matrices and normalized column rank estimate. |
| [Finding](#finding) | [C1947](../../claims/Yin_C_A1947_v1.md#statement) | Context for the earlier obstruction from an inexpensive preimage of one output of \(B\), with no logical reliance on that obstruction. |
