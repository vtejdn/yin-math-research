---
author: Yin
---

# Independent review of the two projections for a pencil in a cyclic extension

## Finding

At 2026-12-14T01:16 UTC I independently reviewed for Yin the entire [open C534 candidate](../../claims/Yin_C_A0534_v1.md#decision-initial) dated 2026-12-14T01:11 UTC.
Its unfiltered Git blob hash was `7af600cf8f0dee5535f7d901f557fe900ba42688`.
I worked in a separate agent context and took no part in developing the argument.
I received the locator, hash and review scope without development dialogue, defenses or prior findings on the candidate.
I formed my initial findings from the statement, proof, [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and mathematical inputs before consulting the supporting project reviews.

**Verdict.** The proof establishes (1)–(7), the conditional transfer and both examples at their stated scopes.
In particular the second projection cost can diverge for an injective pencil of determinant class under the faithful trace constructed here.
The transfer test still requires control of the limiting products for the group trace.
Neither unrestricted determinant class nor a uniform lower bound in A0006 follows.

### The two projections and the logarithms

Inverse images and closed images preserve inclusions, and the normal automorphism preserves the increasing join.
Continuity of \(B\) therefore gives \(Y=\operatorname{lp}(B\alpha(X))\).
On \(K_S-X\) the image under \(A\) lies in \(Y\), and vanishing of its \(Y-Y_j\) component forces membership in \(X_{j+1}\le X\).
Thus the trace of the excess kernel is at most \(\operatorname{tr}(Y-Y_j)\) for every \(j\), proving (8) even with nonclosed images.

Multiplying height \(i\) by \(w^i\) fixes all base matrices and sends \(t\) to \(wt\).
The two disk comparisons consequently have constant boundary laws.
Dividing by \(\tfrac12\lvert\log\epsilon\rvert\) gives lower rank bounds \(d,k-\operatorname{tr}X\), respectively.
They are sharp since \(T_sX\) lands in \(Y\) and \((I-Y)T_s\) kills \(X\).
Matching the rank corrections now preserves the inequalities for the logarithms.
The lower diagonal map is injective on \(I-X\), so the entire kernel lies in \(X\).
The first diagonal map has dense range in \(Y\), so subtracting limits of its images removes the off-diagonal contribution from the closed range.
The two polar partial isometries identify exactly the remaining input and output corners.
The ordinary triangular formula there gives (2) with the inherited sum traces because each diagonal kernel has been removed.
Empty corners contribute zero and no subtraction of infinite logarithms occurs.

In (3) the restriction of \(D\) to \(Z\) is injective and \(PE\) has dense range there.
After polar identification the product uses ordinary bounded multiplicativity on this single support corner.
Inside \(P\), the small singular subspace of \(DZ\) on \(Z\) and the large singular subspace of \(D\) have trivial intersection by the two norm inequalities at the same threshold.
Integrating yields the loss of at most \((\operatorname{rk}D-\operatorname{tr}Z)\log M\) in the lower bound.
The polar part of \(EP(I-E)\) intertwines the two complementary compressions on \((0,1)\).
The atom at zero is omitted and the atom at one has logarithm zero.
This gives precisely \(a\) for \(D=B,E=\alpha(X)\) and \(b\) for \(D=A^*,E=I-Y\).

If \(T_1\) is injective, (2) gives \(d=\operatorname{tr}X\) and injectivity for every \(s>0\).
The map \(U=Bt\) is then injective on \(X\), and \(UX_j\) has range projection \(Y_j\).
Each diagonal compression from \(E_j\) to \(H_j\) has dense range and equal input and output traces, hence zero kernel.
The \(A\) term lands one step earlier.
Finite triangular factorization therefore adds exactly \((\operatorname{tr}X_j)\log s\).
For \(D=U,T_s\), bounded strong convergence of the Gram matrices and convergence of ranks give the upper limit inequality by regularization.
Restricting \(DX\) to \(X_j\) gives \(\mathcal P(DX_j)\ge\mathcal P(DX)-\operatorname{tr}(X-X_j)\log\max(1,\|D\|)\) when the limiting logarithm is finite.
For a limit of \(-\infty\) the upper limit inequality suffices.
The same upper limit argument for the second block, together with its disk lower bound at zero, proves (4).

### Finite intervals and the group transfer

Moving \(t^i\) to the left gives the twist \(\alpha^{-i}\) on both coefficients of row \(i\).
The possible preceding coordinates have projection \(\alpha^{1-i}(X_i)\), so applying the second coefficient gives exactly the module of \(\alpha^{-i}(Y_i)\) by relative inversion.
This recovers the next inverse image without assuming a closed Hilbert space image.
The finite system with last coordinate zero has trivial Hilbert space kernel by extension by zero to the full line, hence also trivial affiliated kernel.
The last-coordinate isomorphism gives the claimed nullity, including \(N=1\).

For square sections the two missing support dimensions agree.
The similarity loss is bounded by their common value times \(-(N-1)\log s\) for \(0<s\le1\).
Only boundedly many end heights affect each fixed Gram moment, and the other diagonal traces equal the full trace by invariance.
Thus the singular laws divided by \(N\) converge, with the omitted mass tending to zero.
Taking the upper limit at fixed \(s\) gives the correction \(-d\log s\) since \(\operatorname{tr}X_N\rightarrow d\).
Taking \(s\downarrow0\) afterwards proves (5), including the implication from any unbounded subsequence with a linear lower bound.

For the group action the automorphism preserves relative inverses and the rational group ring.
The finite projection operations therefore remain in the actual regular closure, where C516 applies after zero padding and clearing denominators.
The same reasoning for the limits requires their asserted membership.
In the extension the auxiliary triangular equations give \(x_i=t^i x_0\) in this order, so elimination recovers every translated square integral polynomial with bounded invertible changes.
Padding covers rectangles.
This proves the stated sufficient condition without assuming injectivity in the transfer.

### The central variable

At \(n\ge2\) output nodes interpolation bounds the rank from above by the sum of the \(n\) ranks.
Evaluation at \(n-1\) near-maximal nodes gives the opposite bound \((n-1)(r_0-\delta)\), also for rectangular coefficients.
The resulting total deficit is at most \(r_0\), trivially so for one node.
The exceptional points are countable, so all positive-radius circles have the same integrated rank.

Above \(\|A\|\) the spectral subspace of \(|F(z)|\) misses \(\ker B\), giving the growth coefficient \(\operatorname{rk}B\) and the same bound on the Riesz masses.
For fixed \(c,s\) the disk calculation works on any sufficiently large disk, since the reflected kernel is uniformly \(O_{c,s}(1/R)\) and the harmonic difference tends to zero at fixed \(\epsilon\).
The difference of circle means is bounded, continuous and zero at infinity as a function of the pole.
The common rank correction thus gives the finiteness dichotomy before any subtraction of limiting values.
For the compactification argument the limiting cell masses are consistent under each finite refinement.
Uniform continuity bounds the error of replacing a function by sampled cell values by its oscillation at that mesh times the common mass.
This yields one subsequence for all continuous functions, hence one measure for every \(c,s\) in (6), including the zero measure when \(B=0\).
The triangle inequality gives the stated upper bound.

In the finite injective case (2) and (4) force finiteness of \(\mathcal P(R_c)\), hence of \(a_c\) by (3).
Division by the negative \(\log s\) reverses the upper estimate on \(L_c(s)\), giving \(\nu(\{c\})\ge d_c\).
Any excess atom contributes a negative divergence after removing \(d_c\log s\).
With equality, monotone convergence of the negative logarithm on the punctured disk gives exactly the remaining condition in (7).
The identification with finiteness of \(b_c\) uses determinant class of \(A+cB\), supplied at algebraic centers by C516 under the base group hypothesis.
The divergence test from \(a_c\) needs no algebraicity.

### Examples

For a regular finite square pencil the small-circle expansion and the finite constant in (4) identify the slope with the vanishing order and the constant with the logarithm of the first nonzero coefficient in absolute value.
On the lamplighter intervals the equations for \(c_i\) and then \(a_i\) have constant pivots, leaving the word polynomial up to a nonzero constant.
The first nonzero coefficient of its determinant at zero is an integer of absolute value at least one.
Summing over offsets of the origin weights each full block trace by the probability of its starting cylinder, with total dimension two.
The common norm controls the positive parts, so (10) gives the asserted nonnegative sum and both costs are finite.
Words with polynomial \(z^h\) occur for every \(h\ge1\).
The same eliminations modulo \(z^N\) leave nullity \(\min(N,h)\), giving a strict increase at every step on a positive-measure cylinder.
The polynomial recursion realizes a vanishing polynomial at every algebraic point.

For the second example \((U_i-I)^{-1}(U_i+I)=-\mathrm i S_i\).
Conjugating only the scalar coefficients before substitution leaves \(z\) fixed, so the two Schur complements are \(zI+H\) and \(zI-H^*\).
The two monic determinants have nonnegative mean logarithms and finitely many roots on the circle on each block.

The simultaneous minors of C511 admit the additional nonzero discriminant factor, since Hermitian basis coordinates complexify to all matrices and rational coordinates suffice.
The first rank-one update has monic characteristic polynomial agreeing with \(x^N\) at \(N\) distinct points.
Each Hermitian part changes by rank at most two, so the two kernel coordinate spans together cost at most \(16s_l^2\) dimensions per test.
The chosen \(uu^*\) kills their sum on both sides.
The old minors and kernel inclusions fix the two kernels locally, and the off-diagonal action on the second kernel remains unchanged.
Projection onto the lower output now shows that the rank of each entire test stays constant.
The second update changes the coefficient of \(x^{N-1}\) by \(-\eta\|u\|^2\), ensuring a nonzero \(q\) even if \(q(0)=0\).
The two lowest nonzero Schur coefficients have equal modulus \(\lvert\eta q_0\rvert\).

The separate word tests detect every nonzero complex group-ring element, and the scalar weight at least \(3/4\) forces the claimed trace discrepancy on \(g_2\).
The test bounds precede the choice of \(\eta\), so the summable costs hold for each fixed test, including \(D\).
The circle lower bound and uniformly bounded positive parts give determinant class of \(W(t)\), which is injective by the countably many finite root sets.
On each first tuple the weight on an ordinary singular value is \(w_j/N\) under the summed size-six trace.
Thus (10) contributes at most \(-1\) there, and the positive parts remain summable across all blocks.
The first logarithm in (4) is finite at \(s=1\), forcing \(\mathcal P(S)=-\infty\) and then \(b=-\infty\) by the lower bound in (3).

### Source coverage

I verified Definition 4 on p. 6 of IKQS13, arXiv v2, for the untwisted finite-dimensional recursion \(Y_{j+1}=B(A^{-1}(Y_j))\) starting at zero.
The skew and closed-image conclusions are proved locally.
I checked the cited mathematical interfaces directly and compared them with the supporting reviews below.
I reused the disk formulas checked in [R409](Yin_R_A0409_v1.md#lamp-comparison) and the substitution, algebraic basis and integration inputs checked in [R454](Yin_R_A0454_v1.md#finding).
I found no unresolved source input at these scopes.
I did not re-audit the original foundational proofs or assess novelty.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0534_v1.md#decision-initial) | The open proposal and its exact selection of inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0534_v1.md#statement) | All bounds, limits, transfer hypotheses, central tests and both examples. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0534_v1.md#argument) | Whole proof of (1)–(10) including the two perturbations, trace weights and limiting arguments. |
| [Finding](#finding) | [C509](../../claims/Yin_C_A0509_v1.md#decision-reviewed-cyclic-logarithm) | Height action, regularization and singular-value comparison on an initial subprojection, also checked in [R452](Yin_R_A0452_v1.md#finding). |
| [Finding](#finding) | [C468](../../claims/Yin_C_A0468_v1.md#a-local-logarithmic-comparison) | Rectangular mixed derivative and disk mass estimate with the source checks in [R409](Yin_R_A0409_v1.md#lamp-comparison). |
| [Finding](#finding) | [C508](../../claims/Yin_C_A0508_v1.md#averaging-the-logarithmic-kernel) | Disk kernel differences as checked in [R451](Yin_R_A0451_v1.md#finding), here on arbitrary fixed pairs of circles. |
| [Finding](#finding) | [HS07](../literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Proposition 2.24 on the identified support corners with the trace weights restored. |
| [Finding](#finding) | [FK52](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Finite tracial bounded multiplicativity including zero ordinary determinant. |
| [Finding](#finding) | [C515](../../claims/Yin_C_A0515_v1.md#cutting-the-projections) | Complementary spectral laws on the open unit interval as in [R458](Yin_R_A0458_v1.md#finding). |
| [Finding](#finding) | [C515, elimination](../../claims/Yin_C_A0515_v1.md#the-graph-cuts-and-coefficient-automorphisms) | Two-sided preservation of determinant class by bounded invertible changes. |
| [Finding](#finding) | [C516](../../claims/Yin_C_A0516_v1.md#regular-closure-and-scalar-extension) | Matrix regularity, finite expressions and scalar extension as in [R459](Yin_R_A0459_v1.md#finding). |
| [Finding](#finding) | [C453](../../claims/Yin_C_A0453_v1.md#conventions-on-modules-and-traces) | Exact images and trace dimensions for affiliated columns as in [R395](Yin_R_A0395_v1.md#tensor-differences). |
| [Finding](#finding) | [C347 v7](../../claims/Yin_C_A0347_v7.md#pseudodeterminants-under-a-change-of-metric) | Similarity cost per missing dimension as in [R241](Yin_R_A0241_v1.md#intrinsic-complementary-determinants-on-the-time-chains). |
| [Finding](#finding) | [C488](../../claims/Yin_C_A0488_v1.md#pencils-and-the-total-size-of-their-rank-drops) | Interpolation as in [R430](Yin_R_A0430_v1.md#transcendental-rank-finding), here for bounded rectangular coefficients. |
| [Finding](#finding) | [C162](../../claims/Yin_C_A0162_v1.md#the-integral-pencil-on-lamplighter-intervals) | Interval equations, exceptional parameters and trace as in [R173](Yin_R_A0173_v1.md#rational-specialization). |
| [Finding](#finding) | [C511](../../claims/Yin_C_A0511_v1.md#decision-reviewed-noncanonical-transfer) | Finite tests, simultaneous minors, kernel dimensions, free-ball separation and summability as in [R454](Yin_R_A0454_v1.md#finding). |
| [Finding](#finding) | [Luc22](../literature/Luc22/Yin_U001.md#luc22-kernel-removed-determinant) | Omitted-zero convention for bounded operators. |
| [Finding](#finding) | [IKQS13 v2](../../literature/pdf/IKQS13--arxiv-v2.pdf#page=6) | Definition 4 for the second Wong sequence, attribution only. |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Group trace, normalization and limits of the conditional result. |
