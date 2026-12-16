---
author: Yin
---

# Maps and vanishing of strictly expanding pencil quotients

<a id="finding"></a>
## Independent finding

At 2026-12-16T00:32 UTC an isolated Codex reviewer for Yin checked the full [F0489 v1 candidate](../../claims/Yin_C_F0489_v1.md#decision-maps-candidate) dated 2026-12-16T00:28 UTC.
The reviewer took no part in proof development and formed initial findings from the candidate, its mathematical inputs and the Task scope without development discussion, defenses or prior review conclusions.
The reviewer then checked the applicable earlier findings on [row quotients](Yin_R_F0492_v1.md#finding), [strict expansion](Yin_R_F0428_v1.md#finding), [algebraic specializations](Yin_R_F0427_v1.md#finding) and [the free determinant criterion](Yin_R_F0389_v15.md#all-affine-scalar-contracts).

Both assertions hold for the algebraic tensor product in the statement.
The classification of nonzero quotients permits unequal initial sizes and different active letters.
The zero quotient criterion concerns a two-sided inverse over \(A\) and makes no prediction of invertibility at every numerical tuple or size.

### Columns and maps

For each finite list, expansion in a complex basis of the field coefficients reduces identities in \(A\) to finitely many scalar identities.
The finitely many nonempty Zariski opens of complex tuples at a fixed sufficiently large size intersect, including their inverse images under simultaneous transposition.
A square one-sided inverse there is two-sided over \(F\), so detection lifts the reverse equation.
In particular the coordinate rows belong to the row span exactly when a two-sided inverse exists.

At each ordinary scalar inverse in a rational expression the transpose of the original value at the transposed tuple is invertible on such an open set.
The already constructed reversal of the operand is therefore nonzero in \(\mathcal D\) and can be inverted.
The same evaluation checks independence of the representative, and reversing twice returns the expression.
Fixing \(F\) respects the complex tensor relations.
With matrix transposition the resulting involution carries a left inverse for the transposed pencil to a right inverse for \(N\).
Thus \(V_N\ne0\) gives a nonzero quotient for the transposed coefficients, which remain strictly expanding with active noise.
Reversing \(Nc\) puts its transpose in the corresponding row span whenever \(Nc\) has entries in \(F\).
Coordinate independence forces that row to vanish.

The image column \(h\) determines a map on the free rows, and \(Nh=0\) is exactly the descent condition.
The same finite left \(\mathcal D\)-basis of \(V_M\) represents \(h\) and \(y\).
All field actions needed in the three identities commute with \(Z\), the action of \(z\).
For a nonzero complex polynomial \(\pi\) annihilating \(Z(U)\), a homogeneous solution satisfies \(J_0\pi(Z)=\pi(Z(U))J_0=0\).
Since \(\pi(Z)\) acts invertibly, the homogeneous kernel vanishes.
Finite dimension gives a solution of \(Z(U)J-JZ=-Z_{12}\), and the same kernel test removes the mixed blocks of all the commuting field actions.
The scalar factors of \(b\) act on the left and retain their original mixed blocks.
Consequently the sign in the last line of (3) is positive, while solving the two pencil equations gives the two minus signs.

An \(F\)-linear functional annihilating all \(y_i\) kills both \(\widetilde y\) and \(b(U)\widetilde y\).
In each remaining term \(a'(s)y_i\) stays inside the functional.
Varying \(e\) over the complex basis columns gives the \(rp\)-by-\(p\) identity with the minus sign in \(c_j\) and with a single expression for each of its \(r\) entries independent of \(p,U,e\).
Multiplication by \(N(U)\) precedes detection, so no separated inverse of \(N\) is assumed.
The resulting field column \(B'_j v=Nc_j\) vanishes by (2).
Strict expansion excludes a common noise kernel line in size greater than one, and active noise suffices in size one.
Specialization preserving a nonzero entry would detect a nonzero common kernel vector over \(F\).
This proves \(v=0\) for every such functional, so separation of vector spaces over \(F\) and coordinate independence give exactly one \(S\).

Every row of \(NS\) already vanishes on \(y\), so adjoining it leaves the nonzero quotient unchanged.
The affine row assertion thus supplies \(T\) over \(F\), and the full joint coefficient image gives uniqueness.
The numerical identity test separates the constant and each letter by varying the entries independently.
Conversely (1) gives \(NSy=TMy=0\), and the correspondence is \(F\)-linear since \(F\) is central.
At a specialization preserving ranks the primed image test gives \(\operatorname{rank}S\le\operatorname{rank}T\), while the unprimed kernel test gives \(q-\operatorname{rank}S\le q-\operatorname{rank}T\).
For positive common rank, equality forces image dimension \(r\) and kernel dimension zero, hence \(q=r\).
Applying the scalar endomorphism argument on all good sheets makes the off-diagonal entries and the differences of all diagonal entries vanish over \(F\).
Composition with an inverse pair gives dimension one whenever a nonzero pair exists.

### Separated inverses and coefficient recovery

Strict expansion survives a regular specialization of both changes of basis.
For the resulting constant tuple there is no shrunk subspace, so the finite free logarithm implies injectivity and the ordinary inverse has entries in \(\mathcal D\).
Undoing the two changes gives an inverse over \(A\), including for singular drift.

Conversely the separated inverse at a large size \(p\) has a common nonzero denominator \(a_p\in\mathbb C[X]\), since the scalar rational evaluations use only complex constants.
Clearing this denominator gives a matrix \(P_p\) over \(F[X]\) with \(d_p\det P_p=a_p^{qp}\).
The identity follows on a nonempty open set and hence as a polynomial identity by comparing the finite complex coefficient span.
After specializing, the finitely many divisors up to complex scalar give finitely many possibilities for \(d_p\) normalized at a nonzero coefficient.
One normalized vector occurs at infinitely many base points, so each of its entries agrees over \(F\) with the corresponding complex constant.
This argument works separately at each size.
For \(p=p_0k\) the denominator used next is exactly \(\det(G)^k\).
The one chosen specialization avoids all its zeros and the poles of the original coefficients, regardless of the auxiliary denominators used at other sizes.

Factoring \(G\otimes I_k\) on the left gives (4).
For a word of length \(l>1\), eliminating the last \(l-1\) sites in the cycle gives successively one minus sign per eliminated site and the product in forward order.
Taking the linear term of the remaining determinant in \(t_1\cdots t_l\) gives \((-1)^{l-1}\) times the unnormalized trace.
Repeated letters occupy distinct sites, unused sites contribute identity blocks, and for \(l=1\) the linear term already gives the trace.
The empty word has trace \(qp_0\) on both sides.

For the complex tuple, an invariant subspace \(W\) has \(G^\star W\) containing every noise image with a site matrix unit and the drift image with the identity by subtraction.
Equality in amplified expansion forces \(W=\mathbb C^q\otimes W_0\).
For \(W_0\ne0\) the matrix units and the full joint noise image give the whole target.
Thus Jacobson density applies over \(\mathbb C\), and the same word determinant is nonzero before specialization.
Both word spans over \(F\) are full without assuming that \(F\) is algebraically closed.
Testing a linear relation against every word by the trace pairing transfers it in either direction, giving the claimed algebra isomorphism.
The identities \(F_{ab}F_{i1}v=\delta_{bi}F_{a1}v\) show that its matrix of basis columns implements conjugation in the stated direction.
Multiplying by \(G^\star\) recovers the noise identities for every \(H\).
Subtracting their values at \(U_j^0\) recovers the drift.
At \(H=I_{p_0}\), each matching pair of site blocks solves (1).
Some block of \(\widehat S\) is nonzero, and the rank proof above requires only strict expansion, so it still applies in the zero quotient case.
This gives the required equivalence over \(F\).
In an upper triangular presentation a unit diagonal block can be eliminated by invertible block row and column operations.

### Sources and limits

The earlier findings cover the input interfaces used here, including [Hun74, IX.1.12, pp. 420–421](../../literature/pdf/Hun74.pdf#page=446) for the full word algebra.
For attribution I checked the trace form of Brauer–Nesbitt in [AGM24, Appendix, Theorem 40(b), p. 25](https://math.colgate.edu/~integers/y46/y46.pdf#page=25).
Here the two actions of the free associative \(F\)-algebra are simple by full word span, finite-dimensional over \(F\) of characteristic zero, and their traces agree on the word basis of the free algebra.
The matrix-unit argument is the Skolem–Noether case of [The26b, Theorem 11.6.1, Tag 074Q](https://stacks.math.columbia.edu/tag/074Q) for the identity and the word isomorphism of the finite central simple algebra \(M_{qp_0}(F)\).
Both steps have direct proofs in the candidate.
I checked those two external statements for attribution without auditing their source proofs.

At 2026-12-16T00:34 UTC I also checked the added [source paragraph](../../claims/Yin_C_F0489_v1.md#attribution) against its four linked records.
The trace and conjugacy attributions agree with the statements checked above.
I verified the F0091 citation against [The26b, Lemma 10.120.10, Tag 0BC1](../../literature/pdf/The26b/0BC1--20261101.html#0BC1) and accept its polynomial ring statement without a separate proof audit.
At each fixed size there are finitely many commuting variables over \(\mathbb C\), so a divisor of the fixed nonzero polynomial is specified up to scalar by a bounded choice of exponents of its finitely many irreducible factors.
The inspected CKMYZ26 v2 source unit identifies Lemma 5.6 on pp. 45–46 as a pointwise similarity result for irreducible holomorphic tuples with locally constant word traces on a connected domain.
This comparison supplies no premise for conjugacy over \(F\) or descent to the original channel sizes.

I found no unresolved mathematical input.
This review accepts the prior determinant theorems at the indicated interfaces and does not assess convergence of finite random evaluations or completion of F0012 v4.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0489_v1.md#statement) | Both classifications, dimensions, hypotheses and application to noisy blocks. |
| [Finding](#finding) | [Columns](../../claims/Yin_C_F0489_v1.md#transpose) | Numerical detection, one-sided inverses, reversal and the field column obstruction. |
| [Finding](#finding) | [Maps](../../claims/Yin_C_F0489_v1.md#maps) | Three mixed identities, separation, affine pairs, ranks and dimensions. |
| [Finding](#finding) | [Units](../../claims/Yin_C_F0489_v1.md#unit) | Constant tuple implication, divisibility and complex proportionality at each large size. |
| [Finding](#finding) | [Cycles](../../claims/Yin_C_F0489_v1.md#cycles) | One specialization, word traces, full span, conjugation and descent to channel blocks. |
| [Finding](#finding) | [Row quotient](../../claims/Yin_C_F0488_v1.md#statement) | Algebraic tensor product, nonzero simple quotients, independent coordinates and affine rows. |
| [Finding](#finding) | [Two-sided flags](../../claims/Yin_C_F0424_v1.md#flag) | Strict expansion on all regular sheets for the indicated block application. |
| [Finding](#finding) | [Numerical identities](../../claims/Yin_C_F0488_v1.md#mixed) | Ordinary domains, detection and separated mixed terms for arbitrary columns. |
| [Finding](#finding) | [Row lifting](../../claims/Yin_C_F0488_v1.md#simple) | Finite coefficient comparison and affine factorization in nonzero quotients. |
| [Finding](#finding) | [Pairs](../../claims/Yin_C_F0424_v1.md#pairs) | Duality, joint kernels and images, specialized scalar endomorphisms. |
| [Finding](#finding) | [Module coordinates](../../claims/Yin_C_F0488_v1.md#module) | Common elimination for all central field actions. |
| [Finding](#finding) | [Coordinate argument](../../claims/Yin_C_F0488_v1.md#observable) | Generic invertibility and irreducibility of the normalized complex tuple. |
| [Finding](#finding) | [Field zeros](../../claims/Yin_C_F0423_v1.md#curve) | Good sheets, ranks, nonvanishing and constancy of finitely valued coefficients. |
| [Finding](#finding) | [Free criterion](../../claims/Yin_C_F0385_v15.md#statement) | No shrunk subspace implies a finite free logarithm. |
| [Finding](#finding) | [Finite dimension](../../claims/Yin_C_F0488_v1.md#proof) | Division-ring inverse and finite basis of the row quotient. |
| [Finding](#finding) | [Word basis](../../claims/Yin_C_F0423_v1.md#flag) | Jacobson density over the complex numbers and preservation of a basis determinant. |
| [Finding](#finding) | [Amplification](../../claims/Yin_C_F0424_v1.md#amplification) | Equality case on the invariant subspace at the chosen specialization. |
| [Finding](#finding) | [Ordinary inverses](../../claims/Yin_C_F0477_v1.md#proof) | Injectivity and membership of inverse entries in the division ring. |
| [Finding](#finding) | [Operator question](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Intended scope of the algebraic tool only. |
| [Finding](#finding) | [Established results](../../claims/Yin_C_F0489_v1.md#attribution) | Supplemental check of the four citations, their applicability and their distinct roles. |
| [Finding](#finding) | [Polynomial factorization](../../claims/Yin_C_F0091_v1.md#reuse-and-accepted-source-inputs) | The26b Tag 0BC1 for complex polynomials in finitely many commuting variables. |
| [Finding](#finding) | [Brauer–Nesbitt](../literature/AGM24/readme.md#unaudited-discovery-overview) | AGM24 Theorem 40(b) for characteristic-zero modules, attribution only. |
| [Finding](#finding) | [Skolem–Noether](../literature/The26b/readme.md#unaudited-discovery-overview) | The26b Tag 074Q for a full matrix algebra automorphism, attribution only. |
| [Finding](#finding) | [Holomorphic tuples](../literature/CKMYZ26/Yin_U001.md#v2-support-spectrum-interfaces) | CKMYZ26 v2 Lemma 5.6 in the recorded source inspection, comparison only. |
