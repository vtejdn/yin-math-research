---
author: Yin
---
# Short conjugates, a single modulus and the bounds on the original input

## Finding

At 2026-12-30T19:09 UTC an isolated agent for Yin independently checked the entire statement and argument of [C2594 v1](../../claims/Yin_C_A2594_v1.md#statement).
The reviewer had no part in development and received the fixed mathematics, the relevant dependency passages and the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) without development discussion or prior review findings.
The argument establishes (1)–(6) and the stated consequences.
Two details of the reading matter for the scope of this conclusion.
The word radius is integral in the construction, and the uniform logarithmic bound uses local indicability even in the exact mean case.

### The group and the operator

If a real radius is allowed, replacing it by \(\lfloor h\rfloor\) leaves both the word ball and the allowed interleavings unchanged.
For the resulting integer radius the chain length \(2h+1\) exceeds the length of any reduced difference of two words in the ball.
The chain products recover the old generators, and the proper prefixes recover every new free generator.
After killing the old group, deleting one unused letter in every chain leaves a free basis by solving its sole relation.
Thus each nontrivial reduced difference survives, including at the boundary \(h=1\).
The free product is finitely presented and torsion-free, and the original element \(u\) retains infinite order.

In the kernel of projection onto the new free group the conjugate copies indexed by its elements form a free product by the intervening nonidentity syllables.
The vertices fixed by the displayed conjugates of \(u\) have different factor labels even under the full kernel action.
In particular they lie in distinct \(U\)-orbits.
In the graph of groups for \(U\), trivial edge stabilizers leave a free product of the vertex groups and a free group.
Each generator is conjugate **in \(U\)** into the factor for its orbit.
Projection onto the free group kills all generators, and projection onto each vertex group kills all but at most one.
Surjectivity of these retractions and torsion-freeness give precisely the needed freeness.
Projection to the new free group also separates the right cosets \(Up\).

I used [C2571 (1)](../../claims/Yin_C_A2571_v1.md#statement) at the given odd \(r\).
Right cosets preserve its spectral law, and the auxiliary letter equations give a bounded graph with the original input as a contractive coordinate projection.
On that graph the output has only the old rows.
This proves the count comparison by [C448 (4)](../../claims/Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold), with zero kernels by uniqueness and original injectivity.
The square dilation doubles the count since the polar isometry is unitary.
Here the positive off-diagonal \(P\) requires differences in \(L_1\), giving \(L_1^*L_1=I-J_1\).
The circle law makes \(D=|f|\) injective, so the unique lower solve gives the top operator
\[
 B+D I-L_1^*f\operatorname{sgn}(f)L_1=B+D J_1 .
\]
This is the bounded graph comparison of [C2571 (8)](../../claims/Yin_C_A2571_v1.md#one-scalar-on-the-diagonal) with the indicated sign change.
It preserves the lower tail, whose integral diverges, while the positive logarithm is bounded in trace.
The integral part is selfadjoint and uses only constants, individual letters or powers of \(u\).

### The mean and the input bounds

Moving a prefix past a rational expression conjugates its labels and preserves actual inverses.
Each such prefix has reduced length at most \(h\) and commutes with the added group.
For potentially unbounded \(Q_p\), the common left cutoff from \(|Q_p^*|\) has complementary trace tending to zero by the finite sum bound.
Fourier restriction on distinct \(Kp\) gives equality of the cutoffs of \(Q_p\) and \(E_K(Yp^{-1})\).
The range of their difference has trace zero in the limit, giving bounded coefficients before the mean is taken.
Since \(E_G\) restricts to \(E_H\) on \(M_K\), the distinct \(Hp\) identify the squared error with the sum of the squared block errors, with no factor from the number of blocks.
Thus [C2593](../../claims/Yin_C_A2593_v1.md#statement) applies with \(b=k|\mathcal S|\), \(p=k\), \(A'\) over \(H\), and the same rectangular \(C\).

Every nontrivial finitely generated subgroup of \(K\) has a nontrivial finitely generated image in at least one of the locally indicable factors \(U,\Lambda\).
The common \(U\) commutes with all the copies of \(\Lambda\), giving the asserted product presentation.
The fold is faithful on each vertex, hence its kernel acts freely on the tree as in [C1596](../../claims/Yin_C_A1596_v1.md#central-ranks-and-copies).
This gives local indicability for every number of copies, in particular \(b+1\).
The trivial normal subgroup in [C1436 (1)](../../claims/Yin_C_A1436_v1.md#statement) gives integer rational ranks.
For the approximate test, [C1597 (2)](../../claims/Yin_C_A1597_v1.md#statement) bounds the negative logarithms of the integral Grams uniformly, since bounded order and coefficient cost need only finitely many templates with arbitrary marks.
Open or closed upper spectral endpoints give the same integrated cost.
Put \(W=E_H(Q^*Q)\), \(P_*=I-s(W)\) and \(g=u+u^{-1}\).
In [the two-arc argument](../../claims/Yin_C_A2593_v1.md#the-two-arcs) a nonzero entry \(x\) of \(J_0P_*\) makes at least one of \(y\pm g^r x\) nonzero, with \(y\) the corresponding entry of \(A'P_*\).
That scalar has dense range by integer ranks, so the matching half-circle projection cannot annihilate it.
This contradicts \((DJ_0+A')P_*=0\) in the exact case, where \(QP_*=0\) and \(C\) is injective.
In the approximate case the meet of this arc in the selected row with the spectral projection of \(|C|\) from \(\nu\) upwards has trace at least \(1/2-\alpha\).
The trace square norm bound \(\delta/\nu\) on this meet forces at least \((1/2-\alpha)/2\) of positive mass through a constant times \(\delta^2/\nu^2\) in the corresponding integral Gram.
This is impossible for sufficiently small \(\delta\) at fixed \(\nu,\alpha\).

Thus \(s(W)\) contains the first coordinate block.
Since \(J_0F=I_k\), [C2593 (5)](../../claims/Yin_C_A2593_v1.md#consequences-on-the-original-input) gives injectivity and \(J_\infty(Z)\le J_\infty(W)/2\).
The first setting of C2593 states (6) under a determinant sign hypothesis.
Here [C2591 for locally indicable \(K\)](../../claims/Yin_C_A2591_v1.md#locally-indicable-auxiliary-groups) supplies the uniform bound on \(J_\infty(W)\) used in [that proof](../../claims/Yin_C_A2593_v1.md#testing-input-projections) directly.
No determinant sign is inferred.
Indeed \(\mathrm t(P_s)\le 2b_W(2e^{-2s})\) has decreasing majorant of integral at most \(b\log 2+J_\infty(W)\).
This gives both the pointwise uniform bound and the measurable integral bound for a fixed realization, without upper norm assumptions.
Replacing \(s\) by \(c's\) still gives a bound of smaller order than the lower tail in (1).
Independently of the mean, \(F^*F=|\mathcal S|I_k\) and \(F\) is a fixed group polynomial, so C2591 (5) gives (6) including equal nullities, uniform cost and infinite clipping depth.

The lamp group is locally indicable by its shift quotient and free abelian base.
The lamp at zero generates an infinite cyclic group meeting the shift subgroup trivially.
Fourier restriction therefore performs exactly the circle average of [C2571 (9)](../../claims/Yin_C_A2571_v1.md#a-positive-expectation-of-a-unitary), and the even power \(g^{r-1}\) gives the required mean, including \(r=1\).
The indicated right product uses at most one ordinary letter per summand.
Taking its right factor zero shows why the mean of the first summand alone cannot guarantee (3).

### Sources and limits

I checked the tree conventions used in [C377 v4](../../claims/Yin_C_A0377_v4.md#the-specified-finite-index-kernel-is-free-of-finite-rank) against Diekert and Weiß, arXiv:1307.8297v3, [p. 26](../../literature/pdf/DW13--arxiv-v3.pdf#page=26).
I accept [Theorem 3.19](../../literature/pdf/DW13--arxiv-v3.pdf#page=30) and [Corollary 3.20](../../literature/pdf/DW13--arxiv-v3.pdf#page=31) at their stated scope.
The coset actions are on connected trees without inversions, and the free-action applications have trivial vertex stabilizers.
I found no missing source for these uses.
I checked the cited project inputs at their points of application, without a new audit of their full proofs, the external proofs or the background discovery search.
The argument changes the spelling with the radius and bounds projections over \(G\) only.
The divergent operator still involves a modulus outside the integral group ring, so this finding gives no completion of the torsion-free contract.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2594_v1.md#statement) | All hypotheses, quantifiers, conclusions (1)–(6), uniformity and input restrictions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2594_v1.md#argument) | Whole construction, spectral comparisons, exact and approximate means, direct dependency uses, projection estimates and lamp example. |
