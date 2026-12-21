---
author: Yin
---
# Skew matrices, scalar projections and the factor of two for a torus with one cone point

## Finding

At 2026-12-21T22:24 UTC I independently inspected the full statement and argument of [C1169 v1](../../claims/Yin_C_A1169_v1.md#statement) for Yin, Git content hash `9100394dc70a52bfe0dbc0148c7c66a6fabf1ada`.
I worked in a separate agent context and took no part in developing the proof.
I received the specified material and scope without the proposer's dialogue or defenses.
I formed my findings from the mathematics and necessary inputs before consulting assessments or prior project reviews.
I find all four parts proved with the stated quantifiers and the comparison valid for the specified untwisted case.
This finding concerns the Claim alone.

### The relation and its trace

In (8) the equalities \(TA=AB\) and \(CB=T\) give both the telescoping in \(DZ\) and \(LD^*=Z(AB)^{-1}\).
The identity \(1+RZ=AB\) gives the inverse on both sides in (9).
The off-diagonal entry in (10) reduces to \(A-T^{-1}C=A-B^{-1}\), with zero diagonal by unitarity.
For a torsion factor, removing the fixed vectors makes \(C^{-1}-1\) invertible on the complement, including the zero space for an identity factor.
In the lower triangular product the preceding blocks contribute \(-D_i^*P_i^*(P_i-1)\) to row \(i\) of \(WZ\).
This yields \(WZ=D^*\) with the combined \(D\), so the Schur complement in (12) is \(DW^{-1}D^*=z-1\).
In (13) the compression before multiplication by \(i\) is \((z-1)^*(z-1)/2+z-1=(z-z^*)/2\).

At \(z=1\) the invertible operations give closed range and the kernel on the retained space is the graph of \(-Z\) over the last coordinate.
Its trace dimension is one even for the empty product.
Extension by zero leaves precisely \(\dim_{\mathrm t} E\) as the nonzero spectral mass.
Conjugation interchanges the signs and preserves the summed trace, giving (3).

The length increment is uniformly bounded for each translation, so the deformation is norm holomorphic.
At each separated spectral cut the resolvent persists uniformly on the contour.
Agreement with diagonal conjugation on the imaginary axis determines all scalar matrix coefficients, including the column at the identity giving (1).
Finitely many operations allow a common positive exponent for each fixed length.
For the reverse trace comparison the two norm errors add to less than one, giving lower bounds in both directions between the two projection ranges.

The \(d/s\) cycles of length \(s\) give exactly the sign in (14).
All relations on torsion images in the abelianization arise by prefixing a product of commutators as in (2), allowing inverses.
The least-power argument for extending to the circle respects every relation on a new generator.
For even \(d\) a negative sign is equivalent to \(d/s\) odd.
If extension fails, the odd numerator over \(2d\) can be adjusted to one modulo \(2d\) by finite subgroup averages, since the integers \(d/|K|\) have greatest common divisor one.
Reducing multiplicities modulo \(|K|\) gives an actual projection and positivity ensures the integer offset is nonnegative.

### The scalar compression

Conjugation by \(AB\) sends \(A,B\) to \(AC^{-1},T\), respectively.
Thus (4) and (15) give the closed ranges of \(D^*\) and \(Z\pi\), orthogonal by \(DZ\pi=0\).
Their trace dimensions sum to \(1+1/d\), and the two positive summands defining \(p\) have a gap on their respective supports.
I checked both products in (16), in particular the cancellation of \(-T+CB\) in \(DL^*D^*\).
The skew compression and \(LZ\pi=-D^*\pi\) eliminate the \(Z\pi\) component of \(Lx\).
Applying \(DL^*\) then bounds \(\|(C^{-1}-1)h\|\) by \(\|D\|\|r\|\).
The average of the telescoping bounds has coefficient \((d-1)/2\), and \(x\perp Z\pi h\) gives precisely (17).
Selfadjointness on \(E_0\) turns this lower bound into a spectral gap.
Conjugation halves the trace \(1-1/d\) on taking the positive part.
The off-diagonal estimate bounds the norm of the first coordinate below by \(\delta\|x\|/2\), so the last scalar cut is separated and has that same half trace.

### Geometry and denominators

The semidirect product detects order \(d\), and a reduced alternating word on the two conjugate cyclic subgroups stays reduced in the free product, including for \(d=2\).
The tree estimate counts three children and one parent off the root and gives the strictly positive constant \(4-2\sqrt3\).
The cosets for the left translations are right cosets, and the two fixed words telescope with a finite length bound.

In (18) the reverse edges fit because \(ta=ab\) and \(cb=t\).
Only the first corner shifts the link index, by one, so all \(4d\) germs form a single cycle.
Changing representatives by powers of \(c\) inserts null loops, and the projected relator bounds \(d\) successive squares.
This gives simple connectivity.
Local finiteness and the free labels on edges and faces give a proper cocompact action with the stated vertex stabilizers.
The flag links give the \(\mathrm{CAT}(0)\) metric, and the absence of four-cycles gives hyperbolicity.
Finite subgroups have contractible fixed sets and lie in conjugates of \(K\), so the least common multiple is exactly \(d\).

The two disk tangents give the stated angle, hence total angle \(2\pi\) upstairs.
The Möbius stabilizer acts on tangent directions by rotations through twice the matrix angle up to sign, giving all oriented frames.
Unique continuation on chart overlaps and subdivision of a homotopy give a single developing map.
The finite half-disk cover supplies a uniform lift radius, so the map covers the simply connected plane.
The group preserves the surface orientation, and the opposite side pairings give genus one with one cone of angle \(2\pi/d\).

I checked the invoked arguments and the coverage of [R1116](Yin_R_A1116_v1.md#finding) and [R1118](Yin_R_A1118_v1.md#finding).
Restoring the initial selectors and omitting the later decisions reproduced both reviewed content hashes.
I rely on those findings for the underlying rank theorems.
The Cayley graph with left generator edges admits the free right action and has orbit length equal to word length.
The proper model has trivial two-cell stabilizers, so C1165 gives the real bound \(d\), the complex bound \(2d\) and the improvement for odd \(d\).
Polar decomposition identifies the two rank conventions.
Hyperbolicity excludes a flat, so C1167 applies to finite support at the first power.
The trace \(1/d\) forces the lower bound in every case, and for even \(d\) the scalar numerator \(d-1\) is coprime to \(2d\).
Rounding and differences of projection classes give the asserted \(K_0\) image.

### Sources and comparison

I checked the stated geometric inputs in the cited editions, including Löh's orbit and hyperbolicity corollaries 5.4.2 and 7.2.13, and accept their use without a new audit of the external proofs.
In Marcolli and Mathai, arXiv:math/9911102v1, the presentation on p. 4 allows the elliptic generator \([a,b]^{-1}\).
Page 23 gives the summed matrix trace and Theorem 2.15 includes the trivial multiplier.
With zero flux modulo integers its displayed range reduces to \(d^{-1}\mathbb Z\).
Even the literal endpoint \(2\pi\theta=1\) on p. 24 adds no rational values, since \(1/(2\pi)\) is irrational.
For even \(d\) both readings exclude the constructed scalar trace.
This checks the discrepancy in that specialization only, without diagnosing the index proof or using its range as an input.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1169_v1.md#statement) | All four parts, decay for each fixed length, coefficient classes, sharp denominators and trace image. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1169_v1.md#argument) | Equations (7)–(18), spectral cuts, characters, scalar compression, geometry, rank bounds and comparison. |
| [Finding](#finding) | [Lea13 link criterion](../literature/Lea13/Yin_U001.md#lea13-u001) | Theorems B.8 and C.9 and the universal cover implication on pp. 28 and 33. |
| [Finding](#finding) | [Lea13 fixed points](../../literature/pdf/Lea13--arxiv-v3.pdf#page=29) | Theorem B.11 for finite subgroups acting on the square model. |
| [Finding](#finding) | [KV23](../../literature/pdf/KV23.pdf#page=3) | Theorem 2.3 for the two-dimensional complex with links of length at least eight. |
| [Finding](#finding) | [Loh17](../../literature/pdf/Loh17--author.pdf#page=346) | Propositions A.3.13–14, Corollary A.3.18 and Theorem A.3.23 on geodesics, frames and oriented isometries. |
| [Finding](#finding) | [C1165](../../claims/Yin_C_A1165_v1.md#decision-reviewed-graph-ranks) | Part 3 for real and complex entries with exponential decay, including odd torsion denominator. |
| [Finding](#finding) | [C1167](../../claims/Yin_C_A1167_v1.md#decision-reviewed-square-actions) | Proper cocompact action, word-hyperbolicity and part 3 at the first power for finite support. |
| [Finding](#finding) | [Marcolli and Mathai](../../literature/pdf/MM99b--arxiv-v1.pdf#page=23) | Comparison only with the signature, trace convention and untwisted specialization of Theorem 2.15 on pp. 4 and 23–24. |
