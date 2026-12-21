---
author: Yin
---
# Stable classification of gapped pencils by the negative and kernel projections

## Finding

At 2026-12-21T23:11 UTC I independently inspected the [statement](../../claims/Yin_C_A1179_v1.md#statement) and [full argument](../../claims/Yin_C_A1179_v1.md#argument) of C1179 v1 for Yin at Git blob `acd6f574ab6cc2a6fe2803f87846e38a16de3877`.
I worked in a separate agent context and took no part in developing or repairing the proof.
I received the fixed input and scope without the proposer's discussion or defenses.
I formed my initial findings from the mathematics and necessary inputs before consulting assessments or prior reviews.

The argument establishes (2) and (3), the comparison maps, the compact family assertion and the examples.
The higher degrees use the parity and blocks of Proposition 20 and Theorem 21 in vS26b, with the indexing qualification below.
This finding concerns the Claim alone.

### Stable paths and the zero parameter

The positive gap separates zero and both signs in the Hermitian case.
For arbitrary \(X\) the gap separates zero in \(X^*X\) by at least \(\delta^2\).
Functional calculus therefore gives continuous projections on a path, including when a spectral part is empty.
The injection in C1178 identifies the kernel classes in the algebraic group from their equality in the ambient group.
Adjoining a positive identity changes neither class.
At \(\delta=0\) invertibility on a compact path gives a uniform inverse bound.

Subtracting the affine interpolation coefficient by coefficient leaves a polynomial whose higher coefficients vanish at both ends, even when the words satisfy relations in \(A\).
The triangular inverse has the ordered internal word as its corner entry, including \(1\) for two letters.
The minus sign in the nonsymmetric border and the two signs in the inverse auxiliary block of C1176 give the prescribed Schur complements.
In both cases C1178 (6) bounds the loss in the lower singular value by the product of the inverse shear norms, uniformly bounded on the interval.
The right shear transports the kernel isomorphically.
The vanishing border keeps the endpoint complement fixed when the other border is contracted.
Scaling the nilpotent part preserves invertibility and leaves identical auxiliary signs at the two ends.
After the scalar change of basis and permutations, the added blocks have nonzero singular values equal to one.
Thus the common rescaling and the endpoint ramps work through \(\delta=1\), also for a zero pencil.

C1176 gives the even invertible assertion.
For odd invertibles the ambient elimination contracts the two shears and the triangular auxiliary block in the identity component.
Density gives the invertible approximant for surjectivity and a finite polynomial approximation with exact ends for injectivity.
Error smaller than the reciprocal uniform inverse bound suffices throughout.
Only identity blocks remain, so the stable monoid maps bijectively to the ambient component group before completion.
The direct sum represents the group law by scalar block permutation and multiplication in separate corners.

### Matching kernels without perturbing null spaces

Equality in \(K_0(A)\) permits a common projection summand and zero padding.
Adding its complement replaces the common summand by a free one.
This requires equal zero blocks on the two positive matrices and allows different identity padding.
For equivalent resulting projections the two corner Gram errors of \(qDp\) can be made smaller than one, giving invertibility between the summands, including the trivial pair.
The row elimination in \(T\) leaves \(Dp\), and the column elimination removes \((1-q)Dp\).
The three remaining maps act between orthogonal summands with closed ranges.
For the original \(T\), projecting the second equation onto \(q\) kills the first unknown by injectivity of \(qDp\).
For \(T^*\) the same test uses \(pD^*q\) and kills the second unknown.
This yields precisely \(0\oplus q\) and \(p\oplus0\).
All inverse operations here test closed range in \(A\), while the path itself has entries over \(B\).

On the common support the lower bound along each straight segment is at least the smaller endpoint bound.
For \(W_\theta^*W_\theta\) the two endpoints are \(TT^*\) and its square.
The nonzero spectra of the two Gram matrices coincide, so the rotation keeps a uniform gap while moving the zero block between the ends.
The odd rotation starting at \(X\oplus0\) has the same estimate with \(X^*X\).
Initial identity padding to equal size allows the same zero blocks on both sides.
Their cancellation takes place in the Grothendieck group.

In (4) the negative branch first exchanges the two positions by conjugation, preserving both eigenvalues.
During the subsequent diagonal interpolation its second entry stays strictly negative since \(\epsilon<\delta\).
The positive branch stays strictly positive in both positions, and the isolated zero branch retains exactly its first kernel coordinate.
The three compact pieces give a uniform bound away from zero on the invertible parts.
The endpoint interpolation correction at most doubles the uniform error.
Subtracting the residual at zero doubles it at most once more and preserves both endpoints.
Consequently evaluation at \(X\) preserves the kernel and a uniform positive gap, possibly smaller than \(\delta\), including when zero was adjoined to the spectrum for interpolation.
The squared blocks have the original kernels and the shifted blocks have the original negative projections.
C1176 (2) supplies a common negative block for the latter.
The positive construction and the final linearization add equal zero and equal negative summands respectively, so group cancellation proves even injectivity.

### Images and examples

C1178 realizes the kernel generators by Hermitian pencils, which can be rescaled to any allowed positive gap.
For index zero the invertible differences from (2) adjust the first coordinate alone.
For \(S=A\) complements of projections realize every projection class in the kernel coordinate.
Thus inclusion acts there by \(Z\hookrightarrow K_0(A)\) and on the even negative coordinate by the identity.
Changing between positive gaps acts identically on the indicated coordinates.

Finite partitions of unity and density of \(B\) give the required generation for \(C(Y,S)\).
All lower bounds are computed in \(C(Y,A)\), so a merely pointwise gap is never used in place of a uniform one.
The extensions in C1173 are finitely generated because the surface quotient is finitely generated and the kernel finite.
Their finite generating unitaries meet Kavruk's hypothesis.
The summed matrix trace on a kernel is the number of input columns minus the rank.
Finite support bounds this trace by the lattice \(d^{-1}\mathbb Z\).
The average over the cyclic kernel has trace \(1/d\), and C1178 realizes its class using the complement over the group ring.
The graph hypothesis in C1173 gives assembly surjectivity and hence the whole trace lattice \((dt)^{-1}\mathbb Z\).
Modulo the first lattice the latter generator has order \(t\), including \(t=1\).
This yields the claimed quotient in either parity without requiring the trace to classify projection classes.

### Sources and limits

I checked the interfaces of C1176, C1178 and C1173 and used [R1127](Yin_R_A1127_v1.md#finding), [R1129](Yin_R_A1129_v1.md#finding) and [R1125](Yin_R_A1125_v1.md#finding) for the underlying results.
Restoring each initial selector and omitting later decisions reproduced the three reviewed blobs.
I checked the primary editions and passages below and accept the external inputs for the stated uses without a full review of their general proofs.
Blackadar's [I.4.1.3](../../literature/pdf/Bla06--author-2017-02-08.pdf#page=27) and [II.2.3.1–3](../../literature/pdf/Bla06--author-2017-02-08.pdf#page=71) also give the polynomial approximation and continuous calculus used on compact real spectra.
Koot's Theorem 1 applies to the closed system with the minimal tensor product and a commutative function algebra.
The path constructions use only finitely many fixed letters and continuous scalar coefficients after linearization.
For vS26c the winding intervals exhaust the integers for \(n\ge2\) since stabilization leaves the determinant unchanged.
This is a fixed-size comparison only.

In vS26b the Hermitian off-diagonal test at zero requires both \(X^*X\) and \(XX^*\) invertible.
At positive gap their nonzero spectra agree, giving (1) even in the presence of a kernel on only one side.
The asserted equality in the preprint's [equation (2)](../../literature/pdf/vS26b--arxiv-v1.pdf#page=4) is unnecessary and does not give the optimal lower bound in general.
For \(X=1,\ \delta=1,\ s=1/4\) the least absolute shifted eigenvalue is \(3/4\), whereas \(\min(s,\delta-s)=1/4\).

[Definition 19](../../literature/pdf/vS26b--arxiv-v1.pdf#page=8) prints \(\mathrm{Cl}_p\) in degree \(p\), whereas its two examples and Proposition 20 use \(\mathrm{Cl}_{p+1}\).
C1179 invokes the latter convention.
By [Appendix A, (10)–(11)](../../literature/pdf/vS26b--arxiv-v1.pdf#page=13), the odd selfadjoint blocks then have the form \((x,-x)\) with \(x=x^*\) in degree \(2m\), and the off-diagonal form with entries \(x,x^*\) in degree \(2m+1\).
These identifications preserve the path tests also at zero, where Theorem 21 applies although Proposition 20 is stated for positive gaps.
Positive identity stabilization in the \(x\) coordinate advances by \(2^m\) ordinary sizes, a cofinal sequence.
The parity conclusion uses these blocks throughout and does not identify them with the literal unshifted subscript in Definition 19.
Neither source discrepancy leaves an unresolved step under the stated conventions.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1179_v1.md#statement) | Both indices at zero and all allowed positive gaps, higher parity under Proposition 20 and Theorem 21, comparisons, compact families and examples. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1179_v1.md#argument) | Whole argument including relative linearization, stable invertibles, both rotations, exact kernel control, (4), group completion and trace quotients. |
| [Finding](#finding) | [C1176](../../claims/Yin_C_A1176_v1.md#decision-reviewed-stable-pencils) | Equations (1)–(2), (7)–(11), endpoint control and the compact function system envelope. |
| [Finding](#finding) | [C1178](../../claims/Yin_C_A1178_v1.md#statement) | Algebraic injection, Hermitian kernel generators, free stabilization, gapped elimination (6) and trace comparison (4)–(5) for the untwisted examples. |
| [Finding](#finding) | [C1173](../../claims/Yin_C_A1173_v1.md#decision-reviewed-cyclic-tests) | Parts 2 and 3, cyclic extensions, finite-support denominator, graph surjectivity and reduced trace image for every positive divisor pair. |
| [Finding](#finding) | [vS26b](../../literature/pdf/vS26b--arxiv-v1.pdf#page=3) | ArXiv v1 pp. 2–9 and 13, shifted tests, homotopies, positive inclusions, group completion, Clifford blocks and Theorem 21 under the stated indexing convention. |
| [Finding](#finding) | [Bla06](../../literature/pdf/Bla06--author-2017-02-08.pdf#page=433) | Author revision of 8 February 2017, V.1.1.1–5, 13–15 and V.1.2.1–5 on pp. 419–420, 422–423 and 425–426 for projection classes, group completion and stable invertibles. |
| [Finding](#finding) | [Koo22](../../literature/pdf/Koo22--arxiv-v1.pdf#page=2) | ArXiv v1, Theorem 1 and §2.2 for the minimal product with the compact function algebra. |
| [Finding](#finding) | [Kav14](../../literature/pdf/Kav14.pdf#page=28) | Journal p. 122, Proposition 5.6 for generating regular unitaries. |
| [Finding](#finding) | [vS26c](../../literature/pdf/vS26c--arxiv-v1.pdf#page=16) | ArXiv v1 pp. 3–4 and 16, Definition 2.6 and Theorem 4.7 for the fixed-size winding comparison. |
