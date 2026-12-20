---
author: Yin
---

# Independent review of path approximation and commutator annihilators

## Finding

At 2026-12-20T23:05 UTC I reviewed for Yin the entire [statement](../../claims/Yin_C_A1056_v1.md#statement) and [argument](../../claims/Yin_C_A1056_v1.md#argument) of the [2026-12-20T23:02 UTC candidate](../../claims/Yin_C_A1056_v1.md#decision-initial).
I worked in a separate context with no role in proof development.
For this initial review I received the fixed claim, the applicable rules and human scope, its named inputs and access to their dependencies and the relevant Task contracts.
I considered the argument without proposer discussion, author defenses or prior findings on this claim.
I used [R1013](Yin_R_A1013_v1.md#finding) only for unchanged dependencies of the scalar map.

**Mathematical finding.**
The statement holds for a finite generating marking, including one containing redundant generators or the identity.
In the orbit argument, an \(\ell^1\) limit of finite closed paths means a limit of finite complex linear combinations of them, as specified by the span in the statement and proved by separation.
This wording matters since the coefficient of an individual signed path at each edge is integral.

### Approximation in the two ideals

Right multiplication sends the basis vector at \(y\) to the one at \(ys\).
Thus the entry of \(\rho_s K_s\rho_s^{-1}\) at \((hy,y)\) is \(K_s(hys^{-1},ys^{-1})\), the incoming contribution for the edge oriented from \(ys^{-1}\) to \(y\).
Right multiplication of each matrix by \(\rho_s\) preserves both ideal norms and finite matrix support.
A nonforest edge can be removed with its signed fundamental cycle, also for loops or parallel edges.
Leaf elimination then leaves zero, giving the asserted span after passing back from \(K_s\) to \(T_s\).

On a fixed orbit the entries of a rank-one operator \(a\langle\,\cdot\,,b\rangle\) have absolute sum at most \(\|a\|_2\|b\|_2\), since \(y\mapsto hy\) is bijective.
Summing the singular values and then over the finite marking gives an \(\ell^1\) circulation.
A bounded edge functional vanishing on the signed paths integrates to a potential because any two routes to a vertex differ by a closed walk.
Truncating each real component is a contraction on differences.
For a bounded truncation the pairing with its gradient vanishes by absolutely convergent regrouping over vertices.
The bound by the edge supremum times the summable circulation gives dominated convergence even when the potential is unbounded.
Thus every annihilator of the finite span kills the circulation, proving the claimed norm density there.

On finitely many orbits the entrywise \(\ell^1\) error bounds trace norm by summing matrix units.
On all orbits square summability gives an arbitrarily small discarded Hilbert–Schmidt tail simultaneously in the finitely many components.
This proves (2) without a trace norm estimate for that tail.
For (4) the multipliers preserve the equation on each orbit and truncate to finitely many orbits.
If their common bound is \(M\), replacing a fixed trace-class operator by a finite matrix within \(\epsilon\) costs at most \((M+1)\epsilon\) in the convergence estimate.
On the finite matrix convergence follows entry by entry.
The reverse containment follows from trace norm continuity of the commutator sum.
For a left Følner set \(E\) the Gram entry is \(|E\cap xy^{-1}E|/|E|\), and the function is supported in \(EE^{-1}\).
The normalized overlap equals \(1-|E\triangle gE|/(2|E|)\) at \(g\) and tends to one there.
The diagonal factors satisfy \(\sum_u\|D_u a\|_2^2=\|a\|_2^2\), so Cauchy–Schwarz bounds the trace norm sum on rank-one terms and the singular value expansion proves contractivity.

### Scalar tests

I checked [C1054](../../claims/Yin_C_A1054_v1.md#ordinary-finite-rank-operators) at its [quotient](../../claims/Yin_C_A1054_v1.md#the-two-quotients) and [trace](../../claims/Yin_C_A1054_v1.md#all-the-scalar-directions-on-the-original-group) formulas.
A matrix unit at \((x,y)\) corresponds to \(x\otimes y^{-1}\).
For a signed path the cancellation at each vertex therefore holds in the rational tensor product before reduction, and the negative boundary defining \(\Phi\) is zero.
Complex linearity kills the span.
For the full finite-rank image the [kernel-pair formula of C1048](../../claims/Yin_C_A1048_v1.md#recovering-the-differentials) applies to \(\mathbb QG\) with the canonical trace and [field of C1025](../../claims/Yin_C_A1025_v1.md#one-group-and-one-auxiliary-group).
The inverse-letter equations of C1054 have unitary diagonal pivots with fixed coefficients, so both lifts stay in the Hilbert spaces and give the original differential pairing.
This gives the whole algebraic span on the given group.
By the [universal property of scalar differentials](../literature/The26b/readme.md#yin-on-scalar-differentials), the functional induced by \(\delta\) is complex linear on that span and evaluates \(dc\) to \(\delta(c)\).
It is zero exactly when \(\delta\) kills \(F(G)\).
Otherwise normalize a cycle to value one and subtract finite path combinations within \(1/n\) in the available norm.
This proves the discontinuity criterion with precisely the stated hypotheses.

### Duality and the kernel projections

With \(Jv=v^*\) and first-slot-linear inner product, the pairing is
\[
  \tau(v(Aw))=\langle Aw,Jv\rangle
             =\operatorname{Tr}(T_{v\otimes w}J A^*J).
\]
Here \(A\mapsto JA^*J\) is a complex linear isometric bijection.
Hence the trace norm dual has the indicated pairing and maximum component norm, and finite-rank tuples give exactly the weak operator continuous linear tests.
In particular no self-adjointness of the marking or Hermitian orthogonality identity is required.

For an identity word and starting pair \((v,w^{-1})\), the positive occurrence \(asb\) has \(b^{-1}=as\), so the column after right multiplication by \(\rho_s\) is \(w^{-1}a\).
For \(as^{-1}b\) the column is \(w^{-1}b^{-1}=w^{-1}as^{-1}\), with row \(vas^{-1}\) and negative coefficient.
These are exactly the forward edge and the reversed edge with its sign.
Every starting pair occurs, and a closed walk spells an identity word.
The basis tests separate bounded operators.
Vanishing on all such words makes derivatives of any two representatives agree by applying the [word rule of C841](../../claims/Yin_C_A0841_v1.md#the-conormal-sequence) to one times the inverse of the other.
Complex linear extension now gives exactly the derivation tuples annihilating \(Z_c\).

Pairing the inner tuples with a finite-rank tuple gives the sum of \(vs\otimes w-v\otimes sw\) tested against arbitrary \(B\).
These tests separate the algebraic tensors by the [finite-rank identification](../../claims/Yin_C_A0131_v1.md#balancing-and-ordinary-finite-rank).
The preannihilator is therefore exactly \(Z_H\).
Weak operator separation gives the asserted closure of the inner tuples, and trace norm separation makes condition 1 equivalent to every derivation tuple lying in this closure.
Convergence on the marks propagates to each group-ring element by finite sums and multiplication on either side by fixed operators, with no joint continuity or boundedness of the implementing net required.

For an \(m\)-by-\(n\) matrix the inner derivative is \(X B^{\oplus n}-B^{\oplus m}X\), so both compressed terms vanish, also in a pointwise weak operator limit.
Conversely the [common spans in C1054](../../claims/Yin_C_A1054_v1.md#a-formula-on-the-common-finite-spans) give a pencil with \(Xw=0\) and \(X^*(v_i^*)_i=0\).
The identity coefficient has zero derivative by complex linearity.
The tested value is \(\langle\partial(X)w,(v_i^*)_i\rangle\), killed by (5).
This gives annihilation of all \(Z_H\) and completes the converse.

### Source scope and limits

The [CS05 audit of Lemma 2.16](../literature/CS05/Yin_U001.md#general-tuple-applicability-and-pairing-correction) supports the comparison with the bilinear annihilator method.
The transpose above accounts for the convention change.
[C923](../../claims/Yin_C_A0923_v1.md#extension) concerns the coarse affiliated target and supplies no premise for (5).
I found no unresolved source use at these interfaces.
I did not re-audit the full underlying source proofs or the earlier field theory.
This finding gives no general trace norm equality without the stated sufficient condition, no rank-lattice conclusion and no Task completion assessment.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1056_v1.md#statement) | Both norm assertions and their hypotheses, scalar image and discontinuity, the Følner case and all three equivalent bounded-derivation conditions on the given marking. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1056_v1.md#argument) | Whole proof including orientation, finite spans, orbit estimates and limits, scalar lifting, duality and separation, word tests, inner tuples and rectangular compressions in both directions. |
