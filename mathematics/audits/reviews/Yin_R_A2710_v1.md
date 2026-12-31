---
author: Yin
---

# Divided differences of kernel projections on the circle

## Finding

At 2026-12-31T10:29 UTC an isolated agent independent of proof development checked the full statement and argument of C2725 v1 for Yin.
The agent received the fixed mathematics, the specified dependency passages and the A0006 v2 contract without prior findings on the proof, development discussion or author defenses.
The proof supports all three estimates and the stated equivalences.
No mathematical gap was found.

### The two spaces and the boundary values

Right cosets preserve the coefficient systems, their evaluated range projections and their increasing limit, so restriction to the countable support subgroup preserves the chosen representative even at exceptional phases.
The initial and final spaces of the Hankel block have equal trace \(E\le hk\).
In each space restriction to the first \(m\) coordinates has squared modulus \(D_S\), which is injective by the equal-dimension comparison in C2723.
In particular its polar isometry embeds that space in \(mk\) coordinates, justifying the common finite corner.
Reflection reverses the compressed interval up to translation, so the same \(b_X\) works on both sides.
Polar decomposition gives the identical defect law for \(D'_S\).
When \(E=0\) the nonconstant Fourier coefficients vanish, hence so do all the differences.

If either shift had an eigenvector with eigenvalue of modulus one, \(D_S\) would annihilate that vector.
The same argument for the adjoint uses \(D'_S\).
The inverses therefore exist as affiliated operators, with continuity in measure at each phase.
The damped expansions of the two blocks give precisely the positive and negative Poisson sums.
The trace Hilbert norm limit at every point agrees with the unique measure limit, establishing (5) without assigning the larger exceptional kernel to that point.

The entry \(P_{i+j+2}\) results from increasing either index of the full block.
Compression to the initial space on the right is legitimate because the block kills its orthogonal complement.
This proves the intertwining used to move the last inverse in each product.
The first difference of \(z(I-zS)^{-1}\) gives two resolvents, and each further difference contributes one resolvent and one \(S\).
For \((zI-S)^{-1}\) each difference contributes one resolvent and a minus sign.
This verifies (6) and (7), including \(q=1\).
Continuity of finite products in measure gives the unique extension from distinct lists for every positive integer order, with no node separation condition.

### Uniform bounds

The bound \(3\sqrt m\) for \(B R(D'_S)^{1/2}\) survives radial limits since any positive trace spectral excess by a fixed margin would contradict convergence in measure on a sufficiently large projection.
On \(D'_S>\delta\) the inverse square root costs at most \(\delta^{-1/2}\).
The other end has the same tail by adjunction and conjugation of the phase.
On \(D_S>\delta\) the telescoping factor for \(I-\zeta^m S^m\) has norm at most \(m\), giving the lower bound \(\delta/(2m)\) for \(I-\zeta S\) there.
Thus the inverse tail above \(2m/\delta\) is at most \(b_X(\delta)\), with the strict threshold in the correct direction.

Each product has two outside factors and \(q-1\) middle factors subject to truncation.
The bounded part has norm at most \(9m(2m)^{q-1}\delta^{-q}\) and the discarded rank is at most \((q+1)b_X(\delta)\).
Adding the two products doubles both bounds.
For \(L_+\), integration above the respective cutoffs contributes at most \(L_-(X)/2\) per end and \(L_-(X)\) per middle factor.
Below each cutoff the rank bound is \(E\).
C927 applies after zero extension and trace rescaling when these integrals are finite.
The block row and its adjoint each have singular value \(\sqrt2\) with trace multiplicity \(k\), giving exactly the extra \(k\log 2\) in (1).
For (2), \(2e^{-s}\cdot18m/\delta=1/\sqrt2\) at \(\delta=36\sqrt2\,m e^{-s}\).
The bound \(4b_X(\delta)\) holds for every admissible pair before taking the supremum.
Integrating gives at most \(4L_-(X)\) in addition to the initial interval's bound \(k\log(36\sqrt2\,m)\).

### Graph and scope of the reduction

At \(\sigma=0\) the representative uses the constant graph even at \(-1\).
At \(\sigma>0\) the two endpoint singular values exceed \(1/\sqrt2\) exactly for \(0\le s<-2\log\sigma\).
The doubled first repeated quotient has both singular values \(\sigma^{-2}\).
Both integrations therefore give \(4L_-(A)\), allowing infinity.
For order \(q\) the upper entry comes from the rational function \(t+(1-t^2)/(z+t)\) divided by two.
Its divided difference has modulus \((1+\sigma^2)^{q-1}/(2^q\sigma^{2q})\) at the repeated endpoint.
This yields (3) after integrating over the positive spectrum of trace at most \(k_0\).
Pointwise convergence there and the constant zero-spectrum contribution suffice for convergence in measure.

Integral inputs give graph rows of cost at most \(4(k_0+\|A\|_{\ell^1}^2)\).
The endpoint path lies inside the moving distance bound, and (3) recovers the negative logarithm from either order test.
Conversely the graph compression has two eigenvalues with product \(\sigma^2/(1+\sigma^2)^2\) for \(\sigma>0\) and eigenvalues \(1,0\) at zero.
Even if only the graph row is required to be integral, \(A^*A=D-I\) is integral with \(\|A\|^2\le\|A^*A\|_{\ell^1}\le k_0+\|L\|_{\ell^1}\) and \(L_-(A^*A)=2L_-(A)\).
Thus the graph-only assertion works on every base.

For general integral polynomial matrices C1396 at subgroup order one gives the required contrapositive separately in each torsion-free class.
A nonintegral rank would yield an integral Gram matrix with divergent negative logarithm in the same class, preserving finite presentation when required.
For a single base the integer rank hypothesis is explicit.
C2210 then gives a bounded-cost square input on the original base with \(m=\max(1,h)\), so passing to the support subgroup imposes no finite presentation condition on that subgroup.
Dividing (1) by \(q\) gives a uniform bound even over all orders and nodes.
The positive logarithm is bounded by the order times the logarithm of one plus the coefficient sum, so effective bounds transfer with the contract's unnormalized trace and omitted zeros.
These are equivalences of the indicated individual and bounded-complexity tests, leaving the lower-bound questions open.

The cited input passages supply the interfaces used above.
The recorded FK86 source covers closed algebra operations in finite trace, and C938 supplies continuity of inversion separately.
No missing direct source was identified within this scope.
This review uses the established inputs at their stated scopes and does not re-audit the original source proofs, the full upstream chains or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2725 statement](../../claims/Yin_C_A2725_v1.md#statement) | All quantifiers, nodes, constants, graph identities and equivalences. |
| [Finding](#finding) | [C2725 argument](../../claims/Yin_C_A2725_v1.md#argument) | Whole proof, including both finite corners, boundary limits, estimates and transfers. |
| [Finding](#finding) | [C158 v3](../../claims/Yin_C_A0158_v3.md#subgroup-and-cyclic-coordinates) | Right-coset amplification and subgroup inclusion. |
| [Finding](#finding) | [C2722](../../claims/Yin_C_A2722_v1.md#a-projection-on-the-whole-plane) | Continuous representative and finite solution systems. |
| [Finding](#finding) | [C2210 compression](../../claims/Yin_C_A2210_v1.md#a-finite-compression) | Height conventions and rank bound. |
| [Finding](#finding) | [C2210 spaces](../../claims/Yin_C_A2210_v1.md#the-two-spaces-of-initial-segments) | Equal dimensions and compression comparison. |
| [Finding](#finding) | [C2723 supports](../../claims/Yin_C_A2723_v1.md#both-spaces-at-the-cut) | Hankel entries, reflection and both defect laws. |
| [Finding](#finding) | [C2723 factor estimate](../../claims/Yin_C_A2723_v1.md#two-bounded-factors) | Interior norm constant on both spaces. |
| [Finding](#finding) | [FK86](../literature/FK86/Yin_U001.md#measure-topology-interface) | Accepted finite-trace interface in §§1.2 and 1.4–1.5. |
| [Finding](#finding) | [C938](../../claims/Yin_C_A0938_v1.md#exceptional-points-continuity-and-necessity) | Inversion on affiliated units. |
| [Finding](#finding) | [C927](../../claims/Yin_C_A0927_v1.md#what-a-single-power-sequence-can-force) | Inequality (3) for the positive logarithm. |
| [Finding](#finding) | [C2721 graph](../../claims/Yin_C_A2721_v1.md#a-variance-on-each-arc-pair) | Scalar graph projection and zero atom. |
| [Finding](#finding) | [C2721 costs](../../claims/Yin_C_A2721_v1.md#any-exponentially-small-input-commutator) | Integral graph coefficient bound. |
| [Finding](#finding) | [C1396](../../claims/Yin_C_A1396_v1.md#statement) | Contrapositive at subgroup order one in the two classes. |
| [Finding](#finding) | [C2210 integral comparison](../../claims/Yin_C_A2210_v1.md#returning-to-integral-coefficients-on-the-base) | Same-base input and effective cost with integer ranks. |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Lower-bound normalization and scope of the reductions only. |
