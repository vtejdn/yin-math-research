---
author: Yin
---
# Local logarithmic bounds at fixed rank and varying subgroup expectations

## Finding

At 2026-12-31T11:41 UTC an isolated agent for Yin independently checked the entire statement and argument of C2733 v1 and the uses of the fixed inputs below.
The reviewer had no part in developing the proof and received the mathematical texts, the A0006 v2 contract and applicable instructions without prior findings or development discussion.
I find the equivalences and the two sequence tests valid.
The uniform equivalence concerns existence of finite bounds at each bounded complexity, equivalently uniformity for each fixed template.
The compactness argument supplies no effective rate for the explicit bound asked for in A0006 v2.
This review covers the cited interfaces without reauditing their upstream proofs or deciding the open hypotheses or the Task.

### Spectral mass and the fixed group

With \(n\) inputs the singular measure has total mass \(n\), and its atom at zero is \(n-\operatorname{rk}X\).
Fixed Gram moments stabilize by the word tests and determine weak convergence on the common compact interval, including after taking square roots.
The continuous truncations in (3) increase to the omitted-zero loss even at zero.
Testing below any \(u>0\) with a continuous function equal to one at zero gives the stated lower bound for the mass including zero.
Subtracting a constant nullity leaves the rank difference \(j\) in (2).
For \(0<u<1\) this gives a lower limit of at least \(j\log(1/u)\) for the losses.
Any positive \(j\) suffices for divergence along the selected subsequence.

The cutoff hypothesis for injective squares on \(U\) gives individual finiteness by allowing the cutoff to depend on the square.
C1397 excludes a failure of integrality on finitely presented torsion-free groups, since its injective Gram witness would have infinite loss on \(U\).
In the unrestricted torsion-free case C1603 (2) with \(n=1\) and \(\lambda=1\) gives nullity \(\theta^2\in(0,1)\) if integrality fails.
For the approximations of C1398 a single positive continuity point then bounds the mass including zero strictly below one with a common margin on a tail.
Integer nullity on \(U\) forces injectivity there, contradicting divergence with \(j=\theta^2\).
For an injective limit the same cutoff argument yields assertion 3, with finitely many earlier losses finite individually.
C2731 gives precisely both parts of assertion 3 under its single-coordinate hypothesis.

### Locality and complexity

An unbounded sequence of losses at injective squares with injective limit admits a subsequence with losses exceeding successive integers, or one can repeat an infinite-loss term with that term as the new limit.
For each term separately the two semicontinuity inequalities and integer nullities preserve injectivity and the strict loss threshold on sufficiently close approximations in \(U\).
Matching the first \(i\) word lengths at step \(i\) preserves the chosen limit.
This also tests individual injective squares by constant sequences.

Each added column increases rank by at most one, and zero increase means containment in the preceding closed range by faithfulness.
Integrality and the adjoint argument for rows thus give the claimed \(r\)-square minor for \(r>0\).
The same minor remains injective eventually.
Its input space above \(u\) embeds disjointly from the original spectral space through \(u\), since output compression can only decrease norms.
The trace dimension inequality and equal positive masses \(r\) give \(b_X(u)\le b_Y(u)\), including at atoms.
Individual selection handles exceptional indices and rank zero costs nothing.
Word balls form a countable neighborhood basis even on the subset of equal rank, proving the local assertion.

Conversely the center itself has finite loss under assertion 2.
Right cosets preserve the regular laws, so the torsion-free matrix in the conditional conclusion of C1114 would contradict this by integration of its tail.
Integer ranks therefore allow constant-rank extraction after fixing the dimensions and signed occurrence pattern.
Diagonal word tests give a quotient of the free group, torsion-free because each power implication passes to the limit.
A rank drop costs at least one unit at every positive cutoff, contradicting the fixed margin.
Equal rank invokes local boundedness.
Without a cutoff, continuity gives eventual equality by integrality, and any discontinuity yields a divergent subsequence by (2).
Zero padding preserves positive mass and the positive logarithmic part is bounded by \(n\log\max(1,\|X\|_1)\).

### Varying subgroups

Each reduction of a fixed amalgam word uses finitely many original equality and membership tests, including after moving a subgroup syllable to its neighbor.
The reduced form criterion of C377 v4 gives convergence, and a cyclically reduced word of length at least two has reduced powers of unbounded length.
Thus each amalgam is torsion-free and assertion 3 supplies every integer nullity through \(k+1\) copies required in C2711.
Its comparison gives (4) with the summed trace, also for \(k=1\) and zero support.
Once \(\nu(A_i)\) stabilizes at the limiting value, the rank differences for \(B_i\) and \(T_{k,i}\) coincide, and boundedness in the equal-rank case follows from the fixed word test.

For necessity, at fixed \(l\) the squared error \(\|Q_{i,l}-P_i\|_2^2\) converges to \(\mathrm t(Q_{\infty,2l})-\nu(A_\infty)\), which decreases to zero.
Expectation contracts the trace Hilbert norm and selects terms by the prescribed membership tests.
With \(C\ge1\) bounding all \(\|J_i\|^2\), the trace error of the \(d\)-th power for \(d\ge1\) is at most \(d\sqrt{k}C^d\|Q_{i,l}-P_i\|_2\) by telescoping.
This proves moment convergence by taking the upper limit in \(i\) before letting \(l\) grow.
The common compact support gives weak convergence, so the count argument applies to \(B_i\) even though these operators need not be word matrices.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2733 statement](../../claims/Yin_C_A2733_v1.md#statement) | All quantifiers, equivalent tests, qualitative uniformity and conditional conclusions for both sequences. |
| [Finding](#finding) | [C2733 argument](../../claims/Yin_C_A2733_v1.md#argument) | Entire proof including the fixed group restriction, minor selection, compactness and varying expectations. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace, omitted zero, complexity and scope of the torsion-free questions. |
| [Finding](#finding) | [C2731 consequences](../../claims/Yin_C_A2731_v1.md#three-consequences-which-also-suffice) | First two consequences of the single-coordinate condition on the fixed group. |
| [Finding](#finding) | [C2731 limiting group](../../claims/Yin_C_A2731_v1.md#a-noninteger-rank-in-a-limiting-group) | Fractional limiting nullity and the strict cutoff argument. |
| [Finding](#finding) | [C1397 statement](../../claims/Yin_C_A1397_v1.md#statement) | Part 3 for the injective witness on the universal group in case of failure in the finitely presented class. |
| [Finding](#finding) | [C1397 minor](../../claims/Yin_C_A1397_v1.md#no-size-loss-for-the-torsion-free-uniform-question) | Integer rank selection and comparison of positive singular measures for rectangular inputs. |
| [Finding](#finding) | [C1603 two scopes](../../claims/Yin_C_A1603_v1.md#two-scopes) | Formula (2) in the all torsion-free groups case at the first positive power. |
| [Finding](#finding) | [C1398 approximation](../../claims/Yin_C_A1398_v1.md#an-injective-sequence-on-the-universal-group) | Realization of finite word tests by tuples in the prescribed group. |
| [Finding](#finding) | [C1114 statement](../../claims/Yin_C_A1114_v1.md#statement) | Conditional torsion-free integral matrix with divergent first logarithmic moment. |
| [Finding](#finding) | [C377 v4 normal form](../../claims/Yin_C_A0377_v4.md#tail-preservation-of-every-finite-reduced-loop) | Reduced word criterion and vertex inclusions for the common subgroup amalgams. |
| [Finding](#finding) | [C2711 comparison](../../claims/Yin_C_A2711_v1.md#a-finite-comparison) | Matrices in (1), integrality assumptions, support trace and logarithmic inequality in (2). |
