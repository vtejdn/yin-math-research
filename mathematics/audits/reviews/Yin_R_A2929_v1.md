---
author: Yin
---

# Independent review of the twist degree and torsion in the output subgroup

## Finding

On 2027-01-01T18:21 UTC an isolated agent for Yin reviewed the complete [statement](../../claims/Yin_C_A2939_v1.md#statement) and [argument](../../claims/Yin_C_A2939_v1.md#argument) of C2939 v1.
The reviewer had no role in the development and received the fixed mathematics, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the specified dependencies without prior findings or development discussion.
The proof is valid at its stated scope.
It gives necessary conditions for an exact equivalence and leaves both torsion-free lower-bound questions open.

### Quotients and the inverse

For each quotient in the statement, \(\rho\) is constant on the fibres of the quotient map, so twisting commutes with combining coefficients.
The two invertible changes specialize with their inverses, independently of any coefficient cancellations.
The cyclic sum gives \((1-w)b_w=1-e_w\), so inserting \(b_w I_n\oplus I\) between the inverse changes in reversed order and taking the first block gives the required twisted inner inverse.
At \(t=1\) the cyclic block of the replacement vanishes and the identity block still has norm at most one.
For \(t\ge2\) the identity coefficient has norm at most one and the remaining coefficients contribute \((t-2)(t-1)/(2t)\).
Thus one may take \(C\) to be the larger of one and the product of the coefficient norm sums of \(U^{-1}\) and \(V^{-1}\) in (1).

For a twisted label \(s\) on the left the normalized trace cancels the conjugation by \(\rho(s)\), and on the right it cancels adjacent inverse factors.
The resulting bimodule map contracts each coefficient by unitary multiplication and averaging coordinate compressions.
Restriction to \(A\) preserves the inner inverse identity since \(a g b\in A\) for \(a,b\in A\) forces \(g\in A\).
In every unitary representation the orthogonal projection of \(BTx\) onto \((\ker T)^\perp\) equals \(x\) there, giving the asserted lower bound on this reducing subspace of \(|T|\).

### Class coefficients and the prime test

The identity \(TBT=T\) makes \(E=I-BT\) an idempotent onto the kernel, including on free right modules.
In the regular representation its trace equals that of the orthogonal kernel projection by the two absorption identities.
Both regular traces use the same sum of diagonal identity coefficients.
The twist preserves products, so \(E^\rho\oplus0\) represents the stabilized kernel, which the right change in (1) maps isomorphically to the image of \(e_w I_n\oplus0\).
The rectangular products in [C2896](../../claims/Yin_C_A2896_v1.md#divisibility-after-inducing-the-restriction) work on columns here and give equal class sums termwise by conjugacy of \(ab\) and \(ba\).
Tensor trace therefore gives (5), with each power counted even when several powers are conjugate.
At the identity this yields \(n/(Dt)\), and on every power class the nonzero sum forces a representative in \(A\).

I checked [Ope26g, equation (1.1) and Theorem 1.1](../literature/Ope26g/Yin_U001.md#ope26g-u001) against the [24 September 2026 preprint, pp. 2–3](../../literature/pdf/Ope26g.pdf#page=2).
I accept the stated theorem for the projective right module \(E(\mathbb C\Gamma)^k\) over the algebraic group ring of the discrete quotient, without rechecking the source proof.
It removes the infinite-order classes.
The other possible contributions outside the power classes have zero \(\rho\)-trace by (5) and finite support independent of \(\sigma\).
The numerical idempotent trace gives the nullity for every complex finite-dimensional \(\sigma\), since the cyclic average projects onto the fixed space even without unitarity.
This proves (3), including its augmentation consequence.

Each proposed determinant factor vanishes at its chosen image because a matrix of prime order \(l_h\) has a nontrivial \(l_h\)-th root as an eigenvalue.
The leading monomial subtraction terminates within each finite set of monomials of fixed degree and keeps integral coefficients.
Thus the product is a virtual character with integer multiplicities, trivial action of \(w\) on all constituents and dimension prime to \(p\), also for the empty product.
Equation (3) would give an integer equal to \(n/D\) times that dimension, impossible at \(p\).
Hence some \(h\in S\) has \(\rho(h)\) of \(p\)-power order, and its zero trace excludes the identity.
This order divides the \(p\)-part of the order of \(h\).
The stated congruences on the exponent kill the complementary part and preserve the image, so the element obtained lies in \(A\) itself.

### Arithmetic inputs and limits

The [Schur complement (13)](../../claims/Yin_C_A1108_v1.md#the-integral-matrix-to-be-computed), [equal weights](../../claims/Yin_C_A2801_v1.md#line-identities-and-integral-division) and [gate elimination](../../claims/Yin_C_A2814_v1.md#the-two-normalizations) justify the [rational equivalence](../../claims/Yin_C_A2819_v1.md#passing-to-cyclic-differences) with one difference per outer coordinate.
The [fixed coordinates](../../claims/Yin_C_A2938_v1.md#keeping-several-coordinates-fixed) preserve the identity, and the auxiliary unit in the [exact comparison](../../claims/Yin_C_A2938_v1.md#arithmetic-inputs-and-the-determinant-comparison) can be removed on its own block.
In the [finite quotient calculation](../../claims/Yin_C_A2938_v1.md#evaluating-the-input-kernels), the grid weights are units at the table prime and the rank of the cyclic difference for order \(t>1\) is at least half the regular dimension even in that characteristic.
The factorization through \(m_g\) regular copies would therefore contradict \(m_g<Rr/2\).
Reduction of the finitely many rational generator matrices and their inverses outside finitely many primes then forces \(\rho(z)=I\), without centrality in the overgroup.

The [central generator](../../claims/Yin_C_A0787_v1.md#a-central-element-for-prescribed-triangular-relations) has infinite order, so centrality in \(G\) gives order exactly \(m\) modulo \(\langle z^m\rangle\).
At \(m=1\) every surviving label lifts to an original label, and torsion-freeness excludes \(b=0\) in (4).
In the [cyclic example](../../claims/Yin_C_A2938_v1.md#a-central-root-at-the-required-rank-and-its-real-loss) the root has order \(d\) modulo \(\langle z\rangle\) and the repeated cyclic permutation has trace zero on each nonidentity power there.
The quotient nullity \(1/d\) is consistent with the [zero logarithm](../../claims/Yin_C_A0791_v1.md#the-grid-in-the-original-matrix) of the difference for the infinite-order root in \(G\).
I found no missing source input for these uses.
The review checks applicability of the upstream constructions and supplies no new audit of their full proofs or estimate for the logarithmic cost of the changes.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2939_v1.md#statement) | All quotient, spectral, trace, prime and arithmetic assertions with their stated hypotheses. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2939_v1.md#argument) | Complete proof including the support theorem interface, virtual characters, specialization and cyclic example. |
