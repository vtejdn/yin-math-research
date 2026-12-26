---
author: Yin
---
# All-size ranks and Brown limits for nested Moore–Penrose expressions

## Finding

On 2026-12-26T14:28 UTC a separate agent for Yin independently reviewed the full statement and argument of [the fixed candidate](../../claims/Yin_C_F0619_v1.md#decision-nested-candidate).
The reviewer had no part in proof development and received the candidate and the scope of its mathematical inputs without proposer discussion, defenses or prior findings.
The review checked the applicable statements, definitions and arguments at the interfaces below, taking the established input theorems at those scopes without repeating their full proofs or source audits.

**Verdict.** The argument establishes (1)–(3), both signs in the examples and the finite prescribed-level classification under the stated fixed laws.
I found no mathematical gap requiring repair.
The comparison with the one-denominator theorem concerns the convergence conclusions for that class of expressions.
Its additional estimate comparing a determinant with an even prefix is outside this claim.
This finding covers neither general triangular arrays nor completion of the rational evaluation Task.

### The finite equations

For \(H\) from \(b\) to \(a\) channels, \(v,r_0,b_0\) in (6) have \(a\) channels and \(w\) has \(b\).
The first two equations force \(Hw\) to be the projection of \(v\) onto \(\operatorname{ran}H\).
The third requires \(w\in\operatorname{ran}H^*=(\ker H)^\perp\), so the output is unique.
Conversely \(w=H^\dagger v\), \(r_0=v-Hw\) and \(b_0=(H^\dagger)^*w\) solve all three equations, including for \(H=0\).
Each copy of the child system admits a lift of its prescribed input and output by induction.
The lifts can coexist because their auxiliary variables are disjoint.
Pushing adjoints through a product reverses its order and pushing them through a pseudoinverse preserves its operation depth.
Consequently each recursive call at (6) is on a smaller expression after moving adjoints to the leaves.
Intermediate vectors in products keep all coefficients affine.

Solvability for every input gives \(AA^\dagger B=B\).
At input zero every vector in \(\ker A\) is a solution and has zero output.
Thus \(C(I-A^\dagger A)=0\), even if some auxiliary vectors are undetermined.
For \(A\) of shape \(a\times b\) the exterior factors in (7) are invertible of orders \(p+a\) and \(q+b\) in channels.
Multiplication gives bottom row \((-B,A)\) and top row \((F-CA^\dagger B,C)=(0,C)\).
The same multiplication with \(F-zI\) gives the advertised \(M_z\) in the square case.
This calculation uses only finite-dimensional ranges.

### Rank and singular estimates

The fixed upper second moment gives (L-off) by dominated convergence, and the diagonal expression in (D-trunc) is bounded by the raw diagonal second moment divided by \(N\).
The limiting rank from the expression theorem therefore applies on the even subsequence.
For \(F(s)\), rectangular polar decomposition identifies the \(\operatorname{Tr}_p\otimes\tau\) trace of the range projection with the \(\operatorname{Tr}_q\otimes\tau\) trace of the initial support.
The exact finite rank difference and the two polynomial rank formulas now give \(r=r_M-r_A\) and \(\delta=k_A-k_M\).
For the imaginary upper law with zero diagonal, the scalar pencil \(x\) is nonshrunk and its odd minimum nullity is one by alternation and the size-one substitution.
The projections onto its initial support and kernel have respective odd ranks \(N-1\) and \(1\) eventually, giving the asserted signs.

Write \(M=EDG\) in (7), with \(D=F\oplus A\).
Positive logarithms for \(A^\dagger\) come from negative logarithms on the positive singular values of \(A\).
The sum and product inequalities with equal indices, counting each index at most twice per binary operation, thus control all normalized positive log powers of \(F,E,G\).
For \(t=\operatorname{rank}D=\operatorname{rank}M>0\), \(1\le l\le t\), \(j=\lceil l/3\rceil\), the decreasing singular values satisfy
\[
 s_{t-j+1}(M)\le s_{t-l+1+2(j-1)}(M)
 \le s_j(E)s_{t-l+1}(D)s_j(G).
\]
The first inequality uses \(3j\le l+2\).
At \(l=1\) this gives \(\|F^\dagger\|\le\|D^\dagger\|\le\|E\|\|M^\dagger\|\|G\|\).
The bound also holds at rank zero.
The exceptional probabilities for the polynomial estimates remain summable under a finite union, so enlarging the deterministic exponent gives (1) under any coupling across sizes.
For negative log powers each \(j\) occurs at most three times, and the positive singular values of the direct sum include those of \(F\) with multiplicity.
Weak convergence with the domain convention and convergence of the zero masses allow continuous cutoffs away from zero, retaining weight \(1/N\).
On the countable intersection of integer power bounds, a larger integer power controls both logarithmic tails for each test in (2), also in the limit by truncated integration.

### Prescribed levels

At any fixed \(z\), the same rank difference gives \(r_z=r_{M_z}-r_A\), \(\delta_z=k_A-k_{M_z}\).
If \(r_z<m\), the domain zero mass is \(m-r_z\) and the finite deficit grows linearly.
The positive log part is integrable by (2), so the extended free log is \(-\infty\).
If \(r_z=m\), the finite rank ceiling forces \(\delta_z\le0\).
Equation (2) for the shifted expression with \(f=\log\), divided by \(m\), gives the finite free log and convergence of the sums omitting zeros.
These sums equal the normalized log determinant precisely on invertible samples.
The odd deficit \(-\delta_z\) therefore gives exactly the stated dichotomy.

The even witness exists because admissible even samples eventually have rank \(r_A N\) almost surely.
The odd minimum is attained and testable, so rank tests in successive sizes terminate for both parities.
At either witness size a nonzero minor of the required order persists on an open subset in the allowed real coordinates, taking the empty minor to equal one.
Thus enumerating rational coordinates in a basis of the spans also finds a witness once its size is known.
Outside the even witness spectrum, the universal polynomial rank bound gives \(r_{M_z}\ge r_A+m\), forcing equality since \(r_z\le m\).
If the odd witness also avoids \(z\), its rank gives \(k_{M_z}\le k_A\), forcing \(\delta_z=0\).
The two spectra supply candidates only.
Their roots and the subsequent rank tests use exact real parameters, with the finite Moore–Penrose values determined on their rank strata.

### Passage to the plane

The bound \(\tau_m\log^+|F(s)|<\infty\) puts the free evaluation in the determinant class for the faithful normal tracial state \(\tau_m=\operatorname{tr}_m\otimes\tau\).
The Brown representation used in the expression theorem gives its potential with this normalization.
Finite determinants after Moore–Penrose evaluation are jointly measurable in sample and level, and the free potential is measurable by truncation.
Outside the finite exceptional set the fixed-level failure probability vanishes.
Tonelli applied to the failure indicator on each integer disk gives a single event of convergence almost everywhere in area for the chosen expression and coupling.

On a disk of radius \(R\), the centered kernel is bounded for \(|y|>2R+2\) by comparison of \(|z-y|\) and \(|y|\).
For the remaining \(y\), translation and local integrability of every finite positive power of \(\bigl|\log |z|\bigr|\) give uniform bounds in each finite \(L^u\), \(u\ge1\).
These bounds survive integration against probabilities.
An unbounded subsequence of the centering constants tending to infinity would force the potentials to tend to infinity in measure along it, contradicting the finite almost everywhere limit.
A higher integer power gives uniform integrability at each requested power.
The distributional Laplacian then gives vague convergence, and unit limiting mass gives weak convergence.
Bounded convergence suffices for the mean probabilities.

Order \(u_i=\log^+|\lambda_i(F_N)|\) and \(v_i=\log^+s_i(F_N)\) decreasingly with zero contribution at zero.
For the first \(h\) terms, apply the exterior power bound only up to the number of strictly positive \(u_i\) among them.
This gives \(\sum_{i\le h}u_i\le\sum_{i\le h}v_i\) even for singular matrices.
Maximizing after subtracting \(h t\), including \(h=0\), compares the sums of excesses over \(t\ge0\).
Integration with weight \(k(k-1)t^{k-2}\) gives the power comparison for integers \(k\ge2\), with \(k=1\) already covered.
Equation (2) and weak convergence thus control the tails of every stated planar test on the same event using a larger integer power.
This pathwise argument makes no assertion about positive moments of random norm errors or simultaneous convergence at every prescribed level.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0619_v1.md#statement) | All hypotheses and conclusions, including the examples, level tests and probability quantifiers. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0619_v1.md#argument) | Whole proof from the finite graph through the planar limits, including solvability and output uniqueness for rectangular nodes. |
| [Finding](#finding) | [Elimination](../../claims/Yin_C_F0619_v1.md#elimination) | Block identity, ranks, both norm bounds and logarithmic tails. |
| [Finding](#finding) | [Exceptional levels](../../claims/Yin_C_F0619_v1.md#levels) | Both witnesses, finite tests and prescribed-level determinants. |
| [Finding](#finding) | [Planar limit](../../claims/Yin_C_F0619_v1.md#plane) | Almost everywhere and local convergence, weak and mean limits and simultaneous test functions. |
| [Finding](#finding) | [Fixed laws](../../claims/Yin_C_F0604_v1.md#statement) | Within-size independence, normalization and moment assumptions. |
| [Finding](#finding) | [Expressions](../../claims/Yin_C_F0477_v1.md#statement) | Permitted operations, support convention and channel dimensions. |
| [Finding](#finding) | [Array limits](../../claims/Yin_C_F0477_v1.md#arrays) | Ranks, weak singular convergence, zero masses, Brown probability and earlier size selection. |
| [Finding](#finding) | [Array conditions](../../tasks/Yin_T_F0013_v2.md#input-model) | Definitions of (L-off) and (D-trunc) used by the array result. |
| [Finding](#finding) | [Affiliated evaluation](../../claims/Yin_C_F0477_v1.md#proof) | Polar supports and finite positive logarithm at the free tuple. |
| [Finding](#finding) | [Brown representation](../../claims/Yin_C_F0394_v1.md#proof) | Established Haagerup–Schultz theorem as used for the normalized amplification. |
| [Finding](#finding) | [One denominator](../../claims/Yin_C_F0614_v1.md#statement) | Comparison of convergence conclusions. |
| [Finding](#finding) | [Rational evaluation](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Fixed-law Moore–Penrose question only. |
| [Finding](#finding) | [Odd nullity](../../claims/Yin_C_F0610_v1.md#statement) | Scalar alternating example. |
| [Finding](#finding) | [Minimum norm](../../claims/Yin_C_F0615_v1.md#argument) | Equation (5) for finite rectangular actions. |
| [Finding](#finding) | [Rectangular polynomials](../../claims/Yin_C_F0617_v1.md#statement) | Universal rank bound, tests, summable failures and positive singular limits. |
| [Finding](#finding) | [Admissibility](../../claims/Yin_C_F0612_v1.md#statement) | Real coordinate spaces used in the rank tests. |
| [Finding](#finding) | [Singular inequalities](../../claims/Yin_C_F0187_v32.md#triangular) | Sums and products with rectangular padding. |
| [Finding](#finding) | [Equal ranks](../../claims/Yin_C_F0617_v1.md#tails) | Equation (8) and transfer to the positive singular values of the middle factor. |
| [Finding](#finding) | [Planar estimates](../../claims/Yin_C_F0614_v1.md#plane) | Centering, exterior powers and truncation at larger powers. |
