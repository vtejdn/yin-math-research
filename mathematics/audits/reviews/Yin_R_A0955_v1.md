---
author: Yin
---

# Mixed trace pairing and finite indecomposable weights for quivers

## Finding

At 2026-12-20T17:45 UTC I completed an independent initial review for Yin of the full [statement](../../claims/Yin_C_A0997_v1.md#statement) and [argument](../../claims/Yin_C_A0997_v1.md#argument) of [C997 v1 registered at 2026-12-20T17:41 UTC](../../claims/Yin_C_A0997_v1.md#decision-initial).
**The argument establishes (1)–(4) and the scalar diagonal example.**
I worked in a separate agent context and took no part in developing the proof.
I received the candidate, its necessary mathematical inputs, the applicable rules and human requirements, with the [A0009 contract](../../tasks/Yin_T_A0009_v1.md#contract) available for scope.
I saw no earlier finding on C997, proposer discussion or defense.
I read the claim and the relevant dependency arguments before consulting the reviews of those dependencies.

### The two systems and the rank normalization

The two trace-preserving copies extend to affiliated entries by truncation.
The opposite operation preserves convergence in measure since the positive spectral tails of \(|b|\) and \(|b^*|\) have equal trace by polar decomposition.
The [FK86 continuity statements](../literature/FK86/Yin_U001.md#measure-topology-interface) therefore preserve the commutation of the two copies and the reversed order of multiplication in the second.
In particular the changes of coordinates in C997 carry both arrow terms in \(\partial S\) at vertex \(i\) to their old values multiplied by \(G_i\) on the left and \(H_i^{-1}\) on the right.
The same check for \(\delta\) uses the target of \(X_a\) and source of \(Y_a\).
These remain valid for loops and for separate copies of parallel arrows.

For an affiliated matrix \(B\), the identities for \(B^\dagger B\) and \(BB^\dagger\) in [C837](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns) give the kernel and exact image summands.
Polar decomposition equates the traces of the two supports on every central cut, hence also with bounded complex central weights.
The lower equation in the block kernel of (2) reads \(T=\partial S\).
Projection onto \(T\) has kernel \(\ker\partial\) and image \(\ker\delta\cap\operatorname{im}\partial\).
Subtracting the dimension of this image from \(\dim\ker\delta\) gives (2) without assuming \(\delta\partial=0\).

For \(Y=C\), after balancing the vertex projections, a source vector \(x\) and a functional \(f\) at the target of \(a\) give the relation
\[
               (f C_a)\otimes x-f\otimes X_a x .
\]
This is exactly the column of \(\partial\) for the corresponding elementary array.
The arrows and vertex projections generate the unital path algebra when \(n>0\), so successive balancing suffices even for paths around cycles.
The equations of \(\delta\) are the remaining intertwining conditions after imposing the vertices.

For the indecomposable \(C\), generalized eigenspaces of an endomorphism are subdiagrams.
Its unique eigenvalue is the scalar residue modulo the ideal of nonunits, so the residue dimension in [C990](../../claims/Yin_C_A0990_v1.md#a-finite-pair-of-formulas) is one.
Ordinary trace restricts to \(d_C\) times this residue and gives the basis dual functionals in C990 (3).
Thus the two formulas \(K,H\) there evaluate to \(\ker\delta\) and \(\ker\delta\cap\operatorname{im}\partial\) on the affiliated module.
The [witness subtraction in C982](../../claims/Yin_C_A0982_v1.md#dimensions-of-projected-equations) divides each of these dimensions by \(n\), since each free module variable is a column of length \(n\) and the rank of the identity is normalized to one.
Consequently C990 (4) gives \(w_C=d_Cm_C/n\).

Both presentations required by C990 exist by finite generation.
Its [residual rank argument](../../claims/Yin_C_A0990_v1.md#residual-positivity-and-uniqueness) applies to this rank, including zero residual mass.
The decomposition gives the bound in (4) and countable positive support.
For a finite complex diagram each copy of \(C\) contributes \(d_C/n\) to the weight, so \(m_C\) counts copies.
A positive finite module component supplies a positive indecomposable component by its finite decomposition.
The estimate by \(\|h\|_\infty m_C(X)\) follows by tracing the image projection, and the sum of absolute products in (3) is bounded by \(\|h\|_\infty\|k\|_\infty nm\).
A zero total dimension on either side makes (3) zero directly, including the empty quiver.

### The opposite algebra and the two radicals

For bounded arrows the separable reduction preserves every relevant kernel projection by normal spectral calculus, with the weights included among the generators.
On the conjugate trace space the unitary \(\bar x\mapsto(x^*)^{\rm op}\) sends \(\overline{b^*x}\) to \((x^*b)^{\rm op}\).
Thus precomposition on Hilbert–Schmidt maps uses \(b^{\rm op}\) with transposed matrix indices, and its trace is \(\tau_N(b)\).
For a vertex array \(T\),
\[
                (\partial^*T)_a=T_iY_a^*-X_a^*T_j
                               =(\delta_{Y,X}(T^*)_a)^* ,
\]
where \(\delta_{Y,X}\) denotes the equation with the two representations reversed.
Hence \(Q_0\) projects onto \(\ker\partial^*\).
Here “closed image” means \(\overline{\operatorname{ran}\partial}\) on Hilbert space.
The ordinary range can fail to be closed.
Its closure has projection \(I-Q_0\), which gives the exact image on affiliated columns by the relative inverse.
The trace pairing with the reverse space is the Hilbert inner product against its adjoints, so its left radical is \(\operatorname{ran}P\cap\ker Q_0\).
The initial support of \(Q_0P\) therefore represents the dimension in (2).

For a finite label, the projection from \(U_C(Y)\) onto \(V_C(Y)^*\) has support spaces \(U_C^0(Y)\) and \((V_C^0(Y))^*\).
Its polar isometry preserves central traces.
Under the adjoint swap the weighted trace of a projection \(p\) becomes \(\overline{\mathrm{t}(k^*p)}=\mathrm{t}(kp)\), with \(\mathrm t\) the summed matrix trace.
This gives \(m_C^k(Y)\) for the second tensor factor and explains the absence of conjugation in (3).
For \(Y=X\), replacing \(h\) by \(h^*\) conjugates each weighted multiplicity.

### Detection and exhaustion by products

For \(T:Y\to X\) and \(S:X\to Y\) with nonzero pairing, \(ST\) on the finite direct sum of source spaces is trace class with that nonzero trace.
Lidskii's formula gives a nonzero eigenvalue.
The common contour for the finite collection of vertex blocks gives a finite-rank Riesz projection \(E\) intertwining all arrows, with zero blocks allowed.
The trace of \(EST\) is the eigenvalue times its positive algebraic multiplicity.
Thus \(ES\) detects \(T\) and factors through its finite image diagram, which splits by induction on dimension.
Interchanging the diagrams gives the other radical test.

Cyclic permutation of finite factors places the trace of two products on \(C\).
A unit composition through a different indecomposable would split off \(C\), so the trace there vanishes.
For equal labels the residue is multiplicative and gives precisely \(d_C\chi_C(vu')\chi_C(v'u)\).
These tests and radical detection show that every product with a radical input projects to zero.
Contraction at vertex \(i\) sums \(\dim C_i\) diagonal tensor components, with norm at most \(\sqrt{\dim C_i}\), and discards cross-vertex components.
It therefore extends to the Hilbert tensor product.
On each radical complement the reverse tests have zero common annihilator, hence dense linear span in the Hilbert dual.
Elementary products of these functionals separate completed tensors, and the cross-class vanishing separates the summands of every finite direct sum.

The projected contraction is a matrix of scalar contractions and projections over the product algebra.
Its injectivity identifies the weighted dimension of its closed image by polar decomposition with the sum of products of the two factor traces.
Normality on the increasing finite spans gives \(\dim Z=\dim Z'\) at unit weights.
The adjoint swap preserves this dimension and carries the reversed projection into the original product algebra.
A vector in \(\operatorname{ran}\Pi\) orthogonal to the adjoints of \(Z'\) pairs to zero with every reverse product, since projection removes only reversed radical terms.
Detection makes the vector zero.
Consequently the projection to those adjoints gives \(\dim\operatorname{ran}\Pi\le\dim Z\).
The inclusion \(Z\subseteq\operatorname{ran}\Pi\) and faithfulness in the finite ambient module give equality.
Normality with bounded central weights now gives (3).

### Doubling and the classical example

The new identity arrows identify the two kernel coordinates and contribute exactly \((S,-S)\) to the relations.
Summation gives the old quotient and sends the diagonal kernel map to twice the original map, preserving its image dimension over \(\mathbb C\).
After the change at the plus vertices,
\[
           \sum_{a:i\to j}(G_jX_a)(G_jX_a)^*=I-G_j^2 .
\]
This bounds every transformed arrow, and \(G_j\) has full support with an affiliated inverse.
The same holds for \(Y\).

Positive multiplicity in a bounded diagram gives a pair of maps with nonzero trace of the composition on the finite label.
That endomorphism is invertible, giving a bounded splitting.
Each new arrow restricts injectively to the summand, and the retraction carries the dense full range to a dense range there.
Finite dimension makes the restricted arrow invertible, including the zero-to-zero case.
Identifying the two copies then gives an old diagram, with precisely the old endomorphisms and isomorphisms because of the identity arrows.
This preserves and reflects indecomposability.
All labels contributing a nonzero weighted term thus come from old labels, whose multiplicities are unchanged by doubling and the coordinate changes.

For the scalar loop the opposite coordinate is \(w\), so both systems vanish on \(z=w\) and have zero kernel off it.
Pointwise finite matrix supports are measurable and the only summand of a scalar fiber is its one-dimensional label.
This yields the common atom sum even for unbounded coordinate functions.
In particular an atomless law has zero diagonal with full residual mass.

### Source coverage and limits

I checked the cited arguments at these uses and the corresponding coverage in [R948](Yin_R_A0948_v1.md#finding), [R791](Yin_R_A0791_v1.md#finding) and [R392](Yin_R_A0392_v1.md#trace-pairing).
For the trace and spectral inputs I accept the [source checks in R392](Yin_R_A0392_v1.md#source-completeness-and-limits) for Loreaux and Weiss, Theorem 2, p. 146, Simon, Corollary 4.3, p. 258, and Kato, III, Theorems 6.17 and 6.26, pp. 178–181 and 185.
The separable trace-class product and its nonzero compact spectral value meet those hypotheses without normality.
The FK86 inspection of §§1.2 and 1.4–1.5 applies to both finite tracial algebras and their product.
I found no unresolved source issue at these uses.
I did not re-audit the external proofs or assess completion of A0009.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0997_v1.md#statement) | All finite quivers, affiliated arrows, weighted systems (1)–(3), rank normalization (4), residual mass and finite multiplicities. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0997_v1.md#argument) | Whole proof including both radicals, completed tensors, opposite weights, unbounded reduction and the scalar example. |
| [Finding](#finding) | [C990](../../claims/Yin_C_A0990_v1.md#decision-reviewed-finite-weights) | Projected formulas, residue dimension, finite weights, maximality, countable decomposition and residual positivity. |
| [Finding](#finding) | [C450](../../claims/Yin_C_A0450_v1.md#decision-reviewed-trace-pairing) | Trace pairing (2)–(5), trace and compact spectral inputs, radical detection, tensor separation and dimension comparison. |
| [Finding](#finding) | [C837](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Relative inverses, exact affiliated images and projected solution dimensions. |
| [Finding](#finding) | [FK86](../literature/FK86/Yin_U001.md#measure-topology-interface) | Finite trace, truncation and continuity of multiplication and adjoint in measure. |
