---
author: Yin
---
# Projection tests and assembly for actions on hyperbolic graphs

## Finding

At 2026-12-21T21:46 UTC I completed an independent mathematical inspection for Yin of the statements and whole arguments of C1162 and C1163 at the inputs below.
I worked in a separate agent context, took no part in developing either proof and formed my findings before reading the two assessments.
I used the claims, their mathematical and source inputs and the applicable rules, without development dialogue or prior project verdicts on these arguments.
The inspected Git blobs were `6a2649958124db080da532b077992e4d8e91d942` and `d102e7ad6ecaf83179ebaddccc4e401b7ea36464`, respectively.

Both arguments establish their stated conclusions.
The first realizes the rank by a uniformly bounded projection test for each multiplier.
The second gives ordinary reduced assembly under rapid decay and finite vertex stabilizers.
Its integer trace conclusion applies to the untwisted torsion-free case.
This review makes no Task completion decision.

### Equivariance, rapid decay and the common kernel

In C1162 the ordered pair stabilizers are trivial, so one can transport the chosen geodesics even when an element reverses an edge.
For the three fixed lengths in (4), rounding the first split down gives the complementary split by rounding up, within the second side and with loss at most one in the product.
Each pair orbit of the prescribed length contributes once to the split kernels.
Each vertex in a test vector occurs at most \(D(4\delta+2)\) times because the nearby split vertex determines both its representative and its translating element.
The Hilbert–Schmidt product estimate thus has no factor counting orbits.
For any of the three fixed sides \(m\), each of the at most \(2m+1\) differences of the two remaining lengths pairs their shell norms one to one.
Cauchy–Schwarz gives (4), then (5) with a tail tending to zero uniformly on the weighted unit ball.
On \(oH\) the pair distance for a term \(u_g\) is \(d(og,o)\) and its phase has modulus one.
This verifies boundedness of each original row and the rapid decay assertion.

The cocycle identity gives \(R_a R_h=\sigma(h,a)R_{ha}\), as required for the proposed adjoint at \(ch\).
The common kernel reduces these translations.
Summing squared entries with one endpoint at a representative gives the same sum for either endpoint, including for the polar partial isometry.
For (6), replacing a row by its absolute value preserves all column norms, the kernel and the translated Gram forms.
This also gives the convex combination construction.
For a fixed cutoff, \(ch^{-1}\) determines \(c,h\), so only finitely many column positions occur across all representative rows.
Positivity bounds the output tails by the same estimate as the input tails.
The resulting limits satisfy (6) by finite subsums and still kill the common kernel.
Each block has only \(k\) input columns, so convergence on these finitely many positions and the uniform tail of (5) suffice for norm compactness.

The derivative in (7) uses the finite input trace.
The positive contraction \(I-A_0\) fixes the kernel, whence \(I-(I-A_0)^m\le Q\).
Each traced summand with \(D\) is nonnegative by cyclicity, so the closed constraints are nested and the resolvent series has the claimed bound.
A normalized test row at any vertex gives equality in (6).
The original adjoint rows involve inversion, which preserves orbit length, and translations cost only a finite exponential factor for each fixed translate and center.
Their closed span is the common kernel's orthogonal complement even for an arbitrary family of separately bounded rows.
Consequently the limiting Cauchy–Schwarz estimate detects the full kernel, and taking the supremum over unit vectors in the range of \(T\) gives (8) on its stated domain.

### Localization and finite tests

The chain midpoint argument costs at most \(e^{2\alpha\delta}\le2\).
Geodesic prefixes give a uniformly bounded net, and both orientations in (9) have the required separation of at least \(1/64\).
For a fixed endpoint pair, two centers in (10) have product at the distance-\(m\) endpoint at least \(m-B_*-\delta\).
The ensuing diameter bound controls the number of centers even after translating pairs to their representatives, since each translated center determines the original representative center and the translation.

In (12) the two terms containing \(Tf\) cancel by \(\pi T=T\), and \(\mathbf1_E f=0\).
On \(Z_0\), (10) controls the squared Hilbert–Schmidt norms of the commutator blocks summed over centers, with exponential gain \(e^{-tm}\) in norm.
On \(Z_1\) the same counting applies to the weighted projection blocks, since \(d(x,z)\le d(x,w)-m+2B_*\).
For the respective other factors, (4) applies with the test at distance \(m\) on either side.
Submultiplicativity of the truncated polynomial weight gives the second line of (13), and \(2t\le\alpha\) gives the exponential gain in its last line.
These estimates sum in the direct sum of Hilbert–Schmidt spaces uniformly in both cutoffs.
Monotone convergence for the squared adjoint row norms verifies the domain condition before (8) is used in (11).

The two orientations control the smaller endpoint weight in (14).
The middle-third cuts are distinct after translation because the ordered pair has trivial stabilizer.
The resulting factor of \(m/6\) for \(m\ge6\) raises the moment exponent \(p\) by \(1/2\), while shorter distances contribute \(O_p(r)\).
Four steps from \(B_0=r\) give the asserted uniform \(B_2\) bound for \(r\le b\).
For a nonzero projection its norm is one, giving the positive lower bound.
Using \(b=1\) covers all ranks below one independently of the input width.

The discarded distance tail, the Schur bound for small singular values and the total rounding error each cost less than \(1/32\).
The squared block norms bound the retained multiplicities by \(r/\gamma^2\), with at most twice as many label dimensions after taking both endpoint spans.
The paired adjoint blocks and all their translates respect this truncation.
Each lifted representative is within \((N-1)R_0\) of the root.
The projective law identifies its translated labels with regular copies, so the displacement bound is \(2(N-1)R_0+R_0\) even after changing representatives.
Freeness bounds the possible support at a root by \(D(L)\), making the rational grid uniform.
The spectral projection is within \(1/4\) of \(\pi\), hence equivalent by the polar decomposition, and the gap gives continuous functional calculus on the finite label space.
This proves (2), including equivalence after composition with the polar part of \(T\).
The zero rank admits the zero projection.
Finitely many root choices give finitely many tests at a fixed multiplier, and displacement greater than \(L\) leaves only scalar entries.
For (3) the same rounded \(A\) is symmetrized using each multiplier's own adjoint.
The weighted permutations differ by at most \(\Delta\), the contour resolvents are bounded by four, and at most \(N\) identity entries enter the trace.
This controls the projection traces without assuming continuity of the original kernel.

### The invariant metric and ordinary assembly

In C1163 the equal-depth estimate costs \(4\delta_0\le\delta\).
During a descent the candidate outer vertex is within \(4\delta\) of the chosen segment, so its product with that segment's vertex is at least \(ih-2\delta\).
This preserves the claimed \(\delta\) bound one level inward.
Every final ball contains the indicated \(6\delta\) ball.
For \(j\ge1\), once the descents reach their common depth \(jh\), the current vertices are within \(3\delta\) and their transition sets overlap at each of the \(j-1\) steps.
The uniform coupling probability gives (5) with the stated floor loss, including the trivial cases \(j=0,1\).

The decrease in distance lies in \([2\delta,18\delta]\), giving (6) and uniform initial bounds for the induction.
For \(t>100\delta\) both distances exceed \(h+1\), and (7) costs at most a constant times \((1+t)(\sqrt\lambda)^t\).
The strict slack in (9) can therefore absorb both errors with one \(A\).
A product at least \(h\) reduces \(l\) by at least one while losing at most \(18\delta\) in the exponent.
Otherwise the two depth-\(h\) vertices differ in depth from \(a\) by less than \(h\) and lie within \(11\delta\) of one another.
A nearest midpoint carries common mass at least \(1/N_{7\delta}\).
All residual pairs are within \(27\delta\) and lose at most \(36\delta\) in the exponent.
These cases close (8) without a finiteness hypothesis on triple orbits.

Symmetrization preserves exponential decay for adjacent pairs in both variables.
Single and double telescoping yield the Lipschitz bound and (10), since opposite vertices at depths \(i,j\) from a geodesic cut have distance \(i+j\).
The triangle comparison costs at most \(M(2\delta+1)+3C_1\) with the integer rounding.
Adding this off the diagonal absorbs the entire defect and changes a mixed difference only for \(d(a,b)\le2\).
First crossing along the graph geodesic proves weak geodesicity without requiring monotonicity.
The bound \(CN^2\rho^{d(a,b)-2N}\) tends to zero for fixed short-pair bound as the long-pair sum grows, as required for every tolerance in (B1).
The midpoint for (B2) is fixed before \(z\) is chosen.
Thinness, the geodesic defect and \(|P-V|\le Q\) give the stated square-root inequality with a single additive constant.

Uniform ball bounds pass to \(D\).
Finite vertex stabilizers give finite transporter sets between finite sets and countability of \(H\).
Shell summation in (2) costs one extra power in the weighted norm, and inversion exchanges the two convolution conventions.
This meets the assembly criterion even if some nonidentity elements have zero orbit length.
The right action in C1162 gives the same length for the left action by inverses, and its untwisted polynomial estimate implies (2) on every ball.
For torsion-free \(H\) the ring in the assembly-image theorem is \(\mathbb Z\).
Surjectivity and the unnormalized positive matrix trace give exactly (3).

### Source evidence

I verified the stated uses and found no unresolved source dependency in these arguments.
I checked CO19, pp. 22–23, including the distinction between conditions (2) and (3) of Proposition 3.3.
I used the BMM26 source unit for the original untwisted method and checked the sphere and separator passages directly on pp. 6–7 of arXiv v1.
C1078 supplies only the interpretation of exact and tracial observations for finite systems.
The estimates for arbitrary row families and twisted graph actions were checked in C1162 itself.

I checked the cited recursion, induction cases and metric construction against the relevant passages of MY02, and the graph attribution against Min05, pp. 437–440 and 447.
I checked the assembly criterion as stated in MY02, Theorem 19, and LR05, Theorem 123(ii), and verified the trace input against the BCM04 unit and its author edition, PDF pp. 9 and 19, with the LR05 trace convention.
I accept these published theorem inputs at the stated scopes.
I did not re-audit the underlying proofs of the class characterization, the assembly theorem or the assembly-image trace theorem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1162 statement](../../claims/Yin_C_A1162_v1.md#statement) | All matrix and row-family hypotheses, (1)–(3), uniform bounds, finiteness and displacement. |
| [Finding](#finding) | [C1162 argument](../../claims/Yin_C_A1162_v1.md#argument) | Whole argument, including (4)–(14), all center sums, finite tests and multiplier comparison. |
| [Finding](#finding) | [BMM26, §§2–7](../literature/BMM26/Yin_U001.md#bmm26-u001) | Original trace, geometry, variational and localization method and scope for subgroups. |
| [Finding](#finding) | [CO19, Proposition 3.3](../literature/CO19/readme.md#yin) | Characterization by bounded valence and vertex freeness, allowing inversions. |
| [Finding](#finding) | [C1078 definition](../../claims/Yin_C_A1078_v1.md#definition) | Exact and tracial interpretation for finite systems. |
| [Finding](#finding) | [C1163 statement](../../claims/Yin_C_A1163_v1.md#statement) | Invariant metric, (1), assembly under (2) and finite stabilizers, and torsion-free (3). |
| [Finding](#finding) | [C1163 argument](../../claims/Yin_C_A1163_v1.md#argument) | Whole argument from the sphere laws through both bolicity conditions, assembly and trace. |
| [Finding](#finding) | [MY02, Theorem 19](../../literature/pdf/MY02.pdf#page=25) | Proper isometric action, metric hypotheses and rapid decay for ordinary assembly. |
| [Finding](#finding) | [BCM04, Theorem 6.3](../literature/BCM04/Yin_U001.md#assembly-trace) | Countable discrete group, degree-zero reduced assembly and the ring in Definition 3.5. |
| [Finding](#finding) | [MY02, §§3–5](../../literature/pdf/MY02.pdf#page=3) | Definition 3, Proposition 7, metric construction, weak geodesicity and Definition 15. |
| [Finding](#finding) | [Min05, §6.1](../../literature/pdf/Min05.pdf#page=37) | Extension to graph vertices, ball normalization, Theorem 26 and Proposition 33. |
| [Finding](#finding) | [LR05, Theorem 123(ii)](../../literature/pdf/LR05.pdf#page=73) | Rapid decay convention and assembly criterion on pp. 775–776. |
| [Finding](#finding) | [LR05, (2.7) and Consequence 38](../../literature/pdf/LR05.pdf#page=25) | Trace normalization and torsion-free implication on pp. 727–728. |
