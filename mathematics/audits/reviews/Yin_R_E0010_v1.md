---
author: Yin
---
# Ordinary graph ranks, vacuum compression and strict finite rank

## Finding

At 2026-12-29T15:22 UTC I found the full [statement](../../claims/Yin_C_E0010_v1.md#statement) supported by the [argument](../../claims/Yin_C_E0010_v1.md#argument), including (1)–(8), the domain restrictions and the examples.
This verifies a foundational Claim for [E0003](../../tasks/Yin_T_E0003_v1.md#contract).
The open alternatives in the contract require further results.

I reviewed the Claim for Yin in a separate agent context with no role in its development or repair.
I received the fixed locators, the scope of review and the human instruction, without development dialogue, author defenses or a prior verdict.
The inspected Git blobs were `679763856151f71e4f0b6c22714b49db4503b47e` for the Claim and `d066b5fd3586aaf939fa828160e7105bd2741b6e` for the Task.
I first checked the contract, statement, argument and necessary mathematics, then checked the six dependency decisions and their prior independent findings.
I used each earlier review only for the stated input below.

### Quotients, domains and elimination

For \(W=\ker F\), the map \(x\mapsto(I-E)JD^{(q)}x\) on \(W\) kills the kernel there of \(FD^{(q)}\).
Its image is therefore a quotient of the image of the restricted commutator, whose other term vanishes on \(W\).
Coordinate selection intertwines the diagonal actions, so this is precisely the test on \(JW\).
For bounded \(D\) a finite-dimensional test image contains the limits of all tested sequences from \(JW\), which proves the upper bound even when \(JW\) is not closed.
The lower matrix factors through the tested range by pairing with the \(y_i\).
The quotient by a closed graph is injective on the vertical space, since two outputs at a common input must coincide.
Only the bounded graph calculation uses the everywhere defined quotient map \((x,y)\mapsto y-Tx\).

On the invariant test space the same calculation uses actual lifts in \(W\cap\mathcal E^q\).
The graph-norm condition gives convergence of both the visible vectors and their \(D^{(m)}\) images.
Hilbert norm density alone would leave the latter convergence unjustified.
For (3) both \(x\) and \(Tx\) must be in the respective diagonal domains.
The generator commutator changes sign when the order is reversed, preserving its rank.
An adjoint letter or a larger domain requires its own hypotheses.

I checked [the elimination step](../../claims/Yin_C_E0007_v1.md#regularity-and-exact-linear-elimination) against [R7](Yin_R_E0007_v1.md#finding).
The relevant passage agrees with the earlier inspected blob.
The right support complement \(I-F^\dagger F\) gives the full kernel, and the left support of \(J(I-F^\dagger F)\) gives both the closure of the Hilbert space image and the exact affiliated module image.
For an affiliated \(T\), spectral calculus gives \(\operatorname{ran}(I+T^*T)^{-1/2}=\operatorname{dom}T\).
Writing this bounded transform as \(v\), the column with blocks \(v,Tv\) has squared modulus \(I\) and maps onto the closed graph.
Invertibility of \(v\) in the affiliated ring gives the entire algebraic graph with the same projection.
This justifies elimination with hidden coordinates even when successive applications on arbitrary Hilbert vectors would be undefined.
The two kernel equations give both inclusions by multiplication on the affiliated module.

A free row contributes zero, and each multiplication row contributes at most the rank of its own commutator.
Interchanging input and output implements an actual inverse without another row of multiplications.
For the relative inverse, \(z=T^*u\) fixes row support and \(T^*(Tz-y)=0\) fixes the image component.
The two copies of \(T^*\) and one of \(T\) multiply the charge by at most three at each level, giving \(3^d k_0N\) with the stated count of applications.
This is an upper bound on the cost of a presentation, with no inference of a minimum inversion depth.

### The two traces and tensor ranks

The ordinary trace of \((EJ_0)(EJ_0)^*\) is the sum of the \(m\) diagonal vacuum coefficients, exactly the summed tracial dimension.
This positive operator need not be a projection.
The image of \(J_0^*E\) equals the range of \(C\), since \(C=(J_0^*E)(J_0^*E)^*\) on a finite-dimensional space.
The map \((I-E)J_0\) kills precisely the one-eigenspace there, since its squared modulus is \(I-C\).
Thus the ordinary rank counts the eigenvalues in \((0,1)\), with multiplicity.
In \(C\oplus(I-C)\) every endpoint contributes one positive eigenvalue equal to one, and every interior eigenvalue contributes two positive eigenvalues below one.
In their tensor power a product eigenvalue is one exactly when each factor eigenvalue is one.
Subtracting the two resulting counts gives \((m+f)^r-(m-f)^r\), increasing in \(f\), including \(f=0,m\).
Only the implication from nonintegral \(t\) to \(f\ge1\) is used.
Preimages of independent range vectors give the product and exterior ranks, with zero exterior rank for \(r\) above the finite rank.
Arbitrarily large finite independent families also give infinite tensor rank for an infinite-rank factor when the other factors are nonzero.

### Boundaries and strict failure

Projection onto \(P^\perp H\) sees \(l\) independent dimensions of the boundary range.
On \(Q^\perp H\) the image lies in \(PH\), and the adjoint of the restriction is \(-(I-Q)\sum_s D_s^*T_s^*\), of rank \(h\).
These dimensions add by rank-nullity on the range.
The reverse estimate follows by feeding one input into all graph quotients and summing their outputs.
A cycle can change the separate commutator ranks while keeping the boundary zero.
For one nonzero finite-rank operator a vanishing \(l\) or \(h\) would give a nonzero finite-dimensional invariant subspace for \(D\) or \(D^*\), respectively.
Over \(\mathbb C\) this gives an eigenvector.
Rank one for the input attains the upper bound two for the commutator.

I checked the [circle witness](../../ledger/Yin_L_A0168_v1.md#schwartz-rank-one-boundary) directly.
Disjoint compact supports remove the diagonal singularity, and the commutator cancels the denominator to leave a nonzero rank-one tensor.
Smoothness makes the output Fourier row norms summable with every polynomial weight.
Their tails bound the trace-norm error and hence the singular value after the \(2k+1\) retained rows.
This gives every positive Schatten exponent and finite-rank approximants converging in trace norm.
The multiplier and its adjoint have no eigenvectors, so the limiting rank one violates (7) for every \(r\ge1\).

### Fractional and integer examples

In the free group the last-letter test changes under the two \(a\)-moves at just one word each and is unchanged by the \(b\)-moves.
On the prescribed odd columns and even rows the semicircle Fourier coefficients give the nonzero Cauchy minors by the distinct poles and zeros argument.
The two blocks of the commutator relative to \(E\) have equal rank by taking adjoints, so \(d_D(E)=\infty\).
The infinite conjugacy classes force scalar center, and the infinite-dimensional finite factor is diffuse.
With one label, [R1310](Yin_R_A1310_v1.md#finding) applies to the infimum over projections and finite-rank corrections for \(n=0,1\).
The distance \(1/2\) excludes an exact correction at either integer even though \(EeE\) has ordinary rank one.
The infinite displacement gives the separate obstruction to a finite presentation on the prescribed letters.

For the skew pencil the common zero is null and the principal minors give rank two elsewhere.
The line \(\mathbb C x\) and its orthogonal complement each have positive definite averaged projection since the coordinate functions of \(x\) are linearly independent on every conull set.
Thus \(t=1\), \(f=3\) and the vacuum rank is \(6^r\).
The other rank stays finite with the stipulated finite letter commutators.
The projected derivative rows are finite sums of separated square-integrable factors and \((x-y)\cdot(x\times y)=0\).
At \(\alpha=\beta=0,\ p=q=3\) the strict alternative in C2238 (2) fails, excluding bounded factors by [R2203](Yin_R_A2203_v1.md#finding).
Equation (6) requires no such filling.
For the free row \([1,a,b]\), \(AA^*=3I\) gives kernel trace two.
[R1863](Yin_R_A1863_v1.md#finding) verifies both the rank-one lift of \(\delta_e-\delta_a\) and infinite rank of the least Hilbert–Schmidt norm lift.
The proof never substitutes that minimizer for a finite-rank witness.

### Group calibration

The regular trace gives the two Haar identities on the group basis.
Each off-diagonal block for \(e,\rho_g\) has singular value one when \(g\ne e_G\).
Infinite cyclic orbits rule out eigenvectors of either translation.
For the faithful nonregular trace of [R788](Yin_R_A0788_v1.md#finding), some nonidentity \(g\) has nonzero trace, and faithfulness on the group algebra excludes modulus one.
Both blocks still have rank one but each squared singular value is \(1-|\sigma(g)|^2\).
Product-trace preservation of the algebraic diagonal also fails at that word.

For the binary lamp I used [R176](Yin_R_A0176_v1.md#two-run-kernel) for the positive scalar and its kernel projection outside the division closure.
In particular \(p\) is neither zero nor the identity.
The function defining \(s=t\) is strictly positive on finite spectral values of \(a^\dagger\), and \(s a^\dagger\) is bounded.
The two displayed differences reduce to \(s(I-p)\otimes pt-sp\otimes(I-p)t\), giving the stated defect since \(p\) commutes with \(s,t\).
Equality of the two elementary tensors in the defect would make \(sp\) proportional to \(s\), impossible by affiliated invertibility.
Traciality moves a right letter across the vacuum pairing with exactly the sign in [C131 (1)](../../claims/Yin_C_A0131_v4.md#statement).
Telescoping inverse letters preserves finite rank.
At least one lamp eigenspace receives a nonzero component, and \(BB^*\) is supported on that eigenspace on both sides.
Its commutator vanishes.
The two models thus violate different parts of the joint test (8).

### Source and contract limits

The selected local findings cover the six inputs at the uses above.
The circle calculation is proved locally, C131 supplies the equation convention, and the [rational dual calculation](../../claims/Yin_C_F0107_v1.md#2-a-rational-l2-element-has-a-bounded-finite-rank-core-commutator) is a comparison.
I found no unresolved source premise for these deductions.
I did not re-audit unrelated conclusions of the input papers or make a priority determination.

The Claim gives ordinary lower bounds, tensor amplification, a finite-rank discontinuity and the indicated calibration and compatibility tests.
The bound for a single commutator does not exclude cancellation in an arbitrary tuple.
The vacuum rank does not detect integrality in both directions.
No general lift of the polynomial core to a larger dual domain, reconstruction theorem, or discrimination of every F-series countermodel follows.
The proof does not settle any of E0003 1(a)–(d), produce a counterexample under 2(a), or quantify over the competing functors and simultaneous separating models in 2(b).
This review covers the foundational result only.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [E0010 statement](../../claims/Yin_C_E0010_v1.md#statement) | All hypotheses and conclusions (1)–(8), including the restricted domains and calibrations. |
| [Finding](#finding) | [E0010 argument](../../claims/Yin_C_E0010_v1.md#argument) | Whole argument from the projected system through the strict lamp witnesses. |
| [Finding](#finding) | [E0003 contract](../../tasks/Yin_T_E0003_v1.md#contract) | Original scope, discrimination, compatibility, non-collapse and completion alternatives compared with the foundational Claim. |
| [Finding](#finding) | [E7](../../claims/Yin_C_E0007_v1.md#decision-reviewed-support-interval) | Affiliated projected modules, supports, graph composition and relative inverse equations. |
| [Finding](#finding) | [C1355](../../claims/Yin_C_A1355_v1.md#decision-reviewed-local-correction) | Factor infimum in (2) for the single-label semicircle projection. |
| [Finding](#finding) | [C2238](../../claims/Yin_C_A2238_v1.md#decision-reviewed-skew-thresholds) | Skew projection, finite-rank derivative cycles and failure of bounded-factor filling. |
| [Finding](#finding) | [C1899](../../claims/Yin_C_A1899_v1.md#decision-reviewed-diagonal-lifts) | Free group row of integer nullity and distinct ranks of two lifts of the same point difference. |
| [Finding](#finding) | [C834](../../claims/Yin_C_A0834_v1.md#decision-reviewed-amalgam-tests) | Faithful nonregular state on the torsion-free amalgam. |
| [Finding](#finding) | [C173](../../claims/Yin_C_A0173_v1.md#decision-two-run-kernel) | Positive integral scalar whose kernel projection lies outside the binary lamplighter division closure. |
| [Finding](#finding) | [L168](../../ledger/Yin_L_A0168_v1.md#schwartz-rank-one-boundary) | Disjoint arcs and the smooth solution on the circle. |
| [Finding](#finding) | [C131 v4](../../claims/Yin_C_A0131_v4.md#statement) | Fractions and commutator signs in equation (1) alone. |
| [Finding](#finding) | [F107](../../claims/Yin_C_F0107_v1.md#2-a-rational-l2-element-has-a-bounded-finite-rank-core-commutator) | The initial core commutator in the comparison. |
