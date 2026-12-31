---
author: Yin
---

# Divergent compressions for simultaneous coset representatives

## Finding

At 2026-12-31T14:42 UTC I found the full statement and argument of C2758 v1 valid under the stated restriction identity, \(q\ge d\) and failure of bounded invertibility.
I performed this initial review as a separate agent for Yin with no role in developing the proof.
I used the fixed mathematical texts below and the original Task contract, without prior findings, development discussions or author defenses.

**Initial law and tests.**
The left coset coordinates multiply nullity by \(d\), while the invertible factors preserve it and the alternating power has the original kernel.
This proves injectivity since \(d>1\).
In a finite tracial algebra the two support projections of a square matrix have equal trace by polar decomposition, so each \(A_i^*\) is injective too.
The dilation bounds in C2756 (5) iterate with bounded additive error in the argument of \(F\) and with multiplier \(d^n\) comparable to \(t^\beta\) at \(n=\lfloor\log_q(t/t_0)\rfloor\).
Failure of bounded invertibility gives positive mass below every positive cutoff, so the spectral trace of \(A^*A\) through \(e^{-t}\) is \(F(t/2)\ge c t^{-\beta}\) for all large \(t\).
For \(M=(X\oplus I_a)V\), the left \(J\)-coset parts of \(M\) have Gram matrices summing to \(T\), so Cauchy–Schwarz gives \(P\le hT\) for their number \(h\).
The forward test map uses \(T\le cP\).
In reverse, writing \(Vw=(u,z)\), both \(\|Xu\|\) and \(\|z\|\) are bounded by \(\sqrt h\,s\|w\|\), leaving \(\|u\|\ge(\|V^{-1}\|^{-1}-\sqrt h\,s)\|w\|\).

**Transport and dimension.**
The coordinate for \(\alpha^i(g_l)h\) is \((l,h)\) with \(h\in H_{i+1}\), which gives (2) and leaves right multiplication by \(H_{i+1}\) unchanged.
On descent the discarded block is \(O(s)\) relative to the input by the inverse bounds on \(L,D\).
Thus the lower bound on \(R\) gives \(\|v\|\ge c_0\|u\|\) for small \(s\), and the moment inequality for \(|A_{i+1}|^q\) changes the scale to \(O(s^{1/q})\).
On ascent the rightmost \(A_{i+1}\) bounds the power at \(O(s)\), controlling both the output error and the discarded identity block.
The transporting maps preserve finite support because \(D^{-1}\) enters only the estimate.
For even \(q\) the adjoint identity uses \(R^*,D^*,L^*\) with the same power, so each change of adjoint costs one descent and preserves right \(H_{i+1}\)-equivariance at level \(i\).

Writing \(K_0=xK'x^{-1}\), the two chains intertwine right \(K_0\) and \(K'\) through \((h x z x^{-1})x=(hx)z\) for \(z\in K'\).
Both level constraints have finite index in the ambient group, so \(m=[K:K_0]\) is finite.
The images of the finitely many basis columns over \(K_0\) give fixed finite coset support over \(K'\).
Each old diagonal projection coefficient is counted \(m\) times on restriction, giving dimension \(m\delta(t)\) after conjugation and polar decomposition onto the closed image.
The image is closed by the successive lower norm bounds for large \(t\).
For either compression the squared norm under its square root is exactly the ambient quadratic form on the embedded vector.
Thus C448 (4) applies on the image at \(Ce^{-\epsilon t}\), with \(\epsilon=1/(2q^N)\) for the fixed number \(N\) of descents.
Squaring the threshold gives the stated positive-slope affine change of parameter.

**Intersections.**
A nonzero compressed entry requires \(f^{-1}J'f'\cap K'\ne\varnothing\), so the trace splits over finitely many double cosets and some fixed block has positive scaled limsup.
Replacing \(f\) by \(fk\) with \(k\in K'\) is a unitary coordinate change.
With representatives in \(J'y\) the retained coefficients lie in \(K''=K'\cap y^{-1}J'y\), and distinct \(K'\)-cosets remain distinct over \(K''\).
Decomposition on right cosets preserves the law even for infinite index, since the group trace samples the identity copy.
There is no further index factor.

The new representative \(pxy^{-1}\) lies in the prescribed left coset and conjugates \(J'\) to a group containing \(pxK''(px)^{-1}\), itself contained in \(pKp^{-1}\).
No earlier choice changes.
For a nonempty finite set take the stage of its largest index and include that conjugated compression into the requested intersection.
It stays integral, positive and injective with unchanged law.
The disjoint intervals in the tail argument contribute at least \(ct^{1-\beta}/2\) each, including when \(\beta=1\).
The positive logarithmic part is finite by boundedness and finite matrix size.

The cited local inputs supply the steps used here.
C2113 supplies context only.
External bibliographic verification, existence of the initial data, divergence on an infinite intersection and completion of A0006 v2 lie outside this finding.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2758 v1 statement](../../claims/Yin_C_A2758_v1.md#statement) | All hypotheses, tests, simultaneous representatives and both conclusions for every nonempty finite subset. |
| [Finding](#finding) | [C2758 v1 argument](../../claims/Yin_C_A2758_v1.md#argument) | Entire proof including both directions of transport, equivariance, dimension, compression and iteration. |
| [Finding](#finding) | [C2756 v1](../../claims/Yin_C_A2756_v1.md#the-restriction-identity) | Identity (1), coordinates and alternating powers. |
| [Finding](#finding) | [C2756 v1 dilation](../../claims/Yin_C_A2756_v1.md#dimension-and-dilation) | Injectivity and the initial spectral estimate (2) via (5). |
| [Finding](#finding) | [C2075 v1](../../claims/Yin_C_A2075_v1.md#restricting-positive-matrices) | Least admissible subgroup and the finite Gram comparison (1)–(2). |
| [Finding](#finding) | [C399 v4](../../claims/Yin_C_A0399_v4.md#coset-matrices-and-finite-index) | Summed projection trace under restriction to a finite index subgroup. |
| [Finding](#finding) | [C448 v1](../../claims/Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold) | Closed invariant subspace comparison (4) including the endpoint. |
| [Finding](#finding) | [C2113 v1](../../claims/Yin_C_A2113_v1.md#a-compression-that-can-be-used-repeatedly) | Comparison with the earlier signed construction only. |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Trace and omitted-zero conventions and scope of the conditional result only. |
