---
author: Yin
---
# Stable homotopy and spectral cuts of Hermitian pencils

## Finding

At 2026-12-21T22:59 UTC I found that the [argument of C1176 v1](../../claims/Yin_C_A1176_v1.md#argument) establishes its full [statement](../../claims/Yin_C_A1176_v1.md#statement), including the compact families, error bounds and coefficient restrictions.
I inspected Git blob `c250e55f9800d50f18f7af44e9de3595bf09ffa8` for Yin in a separate agent context and took no part in developing or repairing the proof.
I received the fixed input and scope without the proposer's discussion or defenses.
I formed my initial findings from the mathematics and necessary inputs before consulting the assessments and prior project reviews.
This finding concerns the Claim alone.

### Linearization with prescribed ends

The first-to-last block in the inverse of each triangular word block is the ordered product of the interior letters, including the identity for length two.
The minus signs in \(B^{-1}\) give \(A_w w+(A_w w)^*\) with the required sign in the Schur complement.
The outer factors in (9) are adjoint invertible shears even for singular \(D\).
In the tracial case the left shear maps the closure of the old range onto the closure of the new one, with equivalent projections by polar decomposition.
The right shear leaves the range unchanged.
This adds \(2q\) to rank.
For invertible \(D\), contraction of the shears takes place in the ambient algebra.
Contraction of the shifts in \(B\) stays among pencils and ends at a scalar symmetry with \(q\) signs of each kind, proving (10).
The empty list requires no auxiliary summand.
The shift norm is at most \(M\), and summing the row entries times their adjoints gives \(RR^*\le C^2 I\).
The inverse norm in (9) is therefore at most \((1+CK)^2\max(\gamma^{-1},K)\), as needed for (11).

The residual after subtracting the endpoint interpolation vanishes on both closed end faces.
The uniform gap and a finite partition of unity allow zero approximants there and a single finite word list on the whole compact product.
This uses norm generation of \(A\) and does not require \(S\) to be closed.
At both ends \(U=0\), so scaling \(W\) contributes zero to the Schur correction throughout.
This produces exactly the same \(q\) negative and \(q\) positive additions at each end of an ambient homotopy.
Positive rescaling preserves the pencil space, and the two scalar connecting paths preserve the required lower bound because the added blocks have gap one.
There is no simultaneous upper norm estimate claimed for this last rescaling.

### Passage to the group and the envelope

After adjoining a common projection \(p\) of size \(k\) and padding by zeros, equality in \(K_0\) gives a projection homotopy.
Adding \(I_k-p\) and rotating on this complement produces \(I_k\oplus0_k\) at both ends.
The sign path and \(I-2p_r\) now give the required ambient path at equal sizes.
The endpoint construction adds a further common pair, and scalar permutations place all the blocks in (2) in the stated order.
The reverse implication and injectivity use cancellation in the groups.
No cancellation of the projection or pencil monoid is required.
Approximating \(I-2p\) within \(1/2\) preserves the sign class along the segment, and subtracting the \(q\) copies of the class of \(-1\) accounts for the auxiliary negative space.
This proves surjectivity on projection generators.
Functional calculus at a common gap gives continuity and the stated naturality.

For \(A=C^*_{\rm env}(S)\), evaluation of a nonzero ideal at a suitable point is a nonzero closed ideal by the closed image property for \(C^*\)-homomorphisms.
A matrix witnessing norm loss there lifts entrywise, and multiplication by the cutoff gives strict loss in the supremum norm at that matrix level.
This verifies the envelope identification for \(Y\) and for \(Y\times[0,1]\).
Uniform piecewise linear interpolation in the interval has finite tensor form and preserves endpoints and invertibility at error below the gap.
This checks the homotopy convention in (3).
The size-one comparisons in vS26 occur before stabilization.
For \(\operatorname{span}\{1,x\}\) on the interval the endpoint restriction is completely isometric by convexity at every matrix level.
The coordinate vanishes at the midpoint and is a symmetry on the endpoints, so the two ambient algebras give different invertibility tests.

In (12) the unitary in each residual cancels against its adjoint in the diagonal square, and the cross terms are affine.
The auxiliary block is unit triangular, so the residuals and input are independent coordinates.
Zero residual gives the lower bound on \(\lambda\).
For any strict upper bound on \(\|P\|\), the displayed estimate permits the coefficient of \(\|x\|^2\) to be less than \(\lambda^2\) and the residual coefficient to be absorbed by \(a\).
This proves the infimum formula without asserting attainment.

### Trace, rank and coefficients

The summed matrix trace assigns mass \(n\) to the spectral measure.
Changing sign and adjoining a complement realizes a difference of projection traces by one positive cut modulo integers.
The rank calculation uses only algebraic words and the unit of rank one, with rectangular ranks preserved on passing to \(B^*B\) by polar decomposition.
For (5) the complementary quadratic observation is the integral of the scaled resolvent kernel.
Nonnegativity permits integration in either order, and the integrated kernel lies in \([0,1]\).
Its value at zero is exactly \(1/2\), giving the stated subtraction, also for the zero pencil.
The increasing limit of the unshifted quadratic integrands gives the support trace.

For (13) the arctangent deficit away from zero is at most \(\epsilon/(\pi g)\), and the omitted tail per unit mass is at most \(\epsilon/(\pi(R-M))\).
Writing \(u=(s-\lambda)/\epsilon\), the derivative estimate follows from \(2|u|\le(1+u^2)^2\).
The sample errors have total weight \(R/(2\pi\epsilon)\).
This verifies the error budget with exact atom correction and the finite rounding assertion for invertible pencils.
In the two-interval example the same maximal minor works almost everywhere for each fixed polynomial matrix at every indicated mixture weight.
The reflected intervals give the same squared law while the positive mass varies.

The central extensions of C1173 are finitely generated since the quotient is a surface group and the kernel is finite.
Their graph action supplies assembly surjectivity, so the trace lattice applies to the whole reduced \(K_0\).
The separate finite-support bound applies to each pencil.
Rational complex group-ring approximation, symmetrization and the finite triangular construction introduce only rational real and imaginary parts.
Clearing denominators by a positive integer preserves the positive projection.
The cyclic average has trace and rank \(1/d\), and its signed involution has positive trace \(1/d\).
The integer auxiliary contributions can be removed in both generated groups.
Realification gives the two coefficient-conjugate summands with equal positive trace because the regular permutations are real.
Thus the two numerators available over the denominator \(dt\) are \(2\) and \(t\), which generate the unit ideal for odd \(t\), including \(t=1\).
This supplies no additional assertion about the real positive trace group for even \(t\).

### Evidence and limits

I checked the interfaces of C1078 and C1173 against [R1035](Yin_R_A1035_v1.md#finding) and [R1125](Yin_R_A1125_v1.md#finding) and used their independent coverage for the underlying results.
I compared the two ancillary constructions with [R1032](Yin_R_A1032_v1.md#finding) and [R320](Yin_R_A0320_v1.md#whole-finding).
Restoring the initial selectors and omitting the subsequent decisions reproduced the reviewed blobs of C1075, C1078 and C1173.
I used the BMS17 source unit at its stated preprint scope.
The bounded polynomial inverse here follows directly from triangularity, independently of any affiliated inverse in C381.

I checked the primary editions and passages below for the other five external references and accept the cited results at their stated uses without a full review of their general proofs.
In vS24, Definition 2 on p. 4 calls the gap the smallest positive lower bound.
Such a bound has no positive minimum since every smaller positive bound also works.
For nonsingularity in (3) the proof uses only existence of a positive bound and the envelope criterion of Proposition 3.
C1176 defines its own gap by spectral distance, the greatest admissible lower bound.
This wording issue leaves no unresolved input to the proof.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1176_v1.md#statement) | All of (1)–(6), the family and gap conditions, the trace and rank distinction and the coefficient restrictions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1176_v1.md#argument) | Whole proof, (7)–(13), controlled endpoints, stable equivalence, the envelope, approximation and examples. |
| [Finding](#finding) | [C1078](../../claims/Yin_C_A1078_v1.md#decision-reviewed-intrinsic-spectrum) | Formula (2) at empty background for bounded tracial pencils, the summed trace and exact range ranks. |
| [Finding](#finding) | [C1173](../../claims/Yin_C_A1173_v1.md#decision-reviewed-cyclic-tests) | Parts 2 and 3, graph surjectivity, reduced trace image, cyclic kernel and finite-support denominator for every positive divisor pair. |
| [Finding](#finding) | [Bla06](../../literature/pdf/Bla06--author-2017-02-08.pdf#page=427) | Author revision of 8 February 2017, V.1.1.1–5 and V.1.1.13–15 on pp. 419–420 and 422–423 for stable homotopy and the common summand in group completion. |
| [Finding](#finding) | [vS24](../../literature/pdf/vS24--arxiv-v1.pdf#page=4) | arXiv v1, pp. 4–9, Definitions 2, 7 and 16, Propositions 3 and 17 and (4) for nonsingularity, interval homotopy, positive stabilization and the negative projection convention. |
| [Finding](#finding) | [Koo22](../../literature/pdf/Koo22--arxiv-v1.pdf#page=2) | arXiv v1, pp. 2–4, Theorem 1, Definitions 1–3 and §2.2 at a commutative factor with the minimal tensor norm. |
| [Finding](#finding) | [Kav14](../../literature/pdf/Kav14.pdf#page=28) | Journal p. 122, Proposition 5.6 on generating unitaries, including the regular group generators. |
| [Finding](#finding) | [vS26](../../literature/pdf/vS26--arxiv-v1.pdf#page=5) | arXiv v1, Definition 2.1, pp. 1–2 and Figure 3 and §4 on p. 5 for the comparison at size one. |
| [Finding](#finding) | [BMS17](../literature/BMS17/Yin_U001.md#anderson-selfadjoint-linearization) | Source unit on arXiv v3, Proposition 3.4 and Corollary 3.5, scalar polynomial Schur construction and doubling. |
| [Finding](#finding) | [C1075](../../claims/Yin_C_A1075_v1.md#decision-reviewed-affine-pencils) | Triangular residual equations and the shifted complementary quadratic kernel. |
| [Finding](#finding) | [C381](../../claims/Yin_C_A0381_v3.md#decision-reviewed-free-factor-descent) | Comparison with the Hermitian doubling and affiliated Schur complement in (6)–(8). |
