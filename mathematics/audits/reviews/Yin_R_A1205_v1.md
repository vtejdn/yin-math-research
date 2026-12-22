---
author: Yin
---

# Independent review of normal extensions from finite corners

## Finding

At 2026-12-22T07:57 UTC I found that the [argument of C1254 v1](../../claims/Yin_C_A1254_v1.md#argument) establishes its full [statement](../../claims/Yin_C_A1254_v1.md#statement).
I checked the working file with Git blob hash `2b470109fc3ed16b7d9e472109a42f69ecba38c7`.
I worked for Yin as an isolated reviewer with no role in developing the proof.
I formed my findings from the statement, argument, mathematical inputs and source passages before reading assessments and earlier reviews of the inputs.
This review makes no Task completion judgment.

### The bounded functionals and the greatest weight

Passing to a common upper index puts any finite collection from \(E\) in one left ideal \(\mathcal M p_i\).
Compatibility identifies the forms there, and the bound for left multiplication passes to the quotient even if some data vanish.
The coefficient \(\varphi_i(b^* h b)\) is normal for \(b=bp_i\), and the uniform norm bound on an increasing net with a supremum lets one approximate any vector coefficient by these.
Thus \(\pi\) is normal.

Since \(\pi(p_i)T^{1/2}\xi_j=T^{1/2}\xi_i\) for \(j\ge i\), the squared distance for comparable indices is the increment of the squared norms.
For finite \(T\) this gives convergence through a common upper index, and \(\pi(a)\eta_T=T^{1/2}\Lambda(a)\) for \(a=ap_i\).
Consequently (5) determines \(\omega_T\) on every corner and then on the algebra by bounded strong compression.
It gives additivity and order preservation, while testing on \(\Lambda(E)\) gives order reflection.
Conversely the diagonal bound for \(\omega\in D\) yields a positive contraction on the quotient completion, commuting with left multiplication by the adjoint identity.
Its mass bound is \(\omega(1)\), so (5) recovers \(\omega\).

For a positive strict contraction \(T\), the bound \(T(I-T)^{-1}\le T/(1-\|T\|)\) preserves finiteness, and the same applies to \(S\).
Inversion reverses \(I+Z\ge (I-T)^{-1}\), giving the common upper bound \(U\) without commutation between \(T\) and \(S\).
The scalar bounds for \(t/(1+t)\) give finiteness and strict contractivity.
Scaling up to one therefore recovers the full supremum from a single increasing net.
This gives additivity even at infinity, and the two suprema for normality commute.
Every bounded normal positive functional dominated by a competing weight lies in \(D\), so Hiai's supremum formula gives maximality.
Each corner has finite mass, making the complement test for equality valid.
Every extension has all \(\mathcal M p_i\) in its finite left ideal, whose \(\sigma\)-weak density follows from bounded strong convergence of \(a p_i\).

### Common kernel and arbitrary resolutions

The strict tests \(nT(I+nT)^{-1}\) increase strongly to the support of each finite \(T\).
The supremum \(P\le I\) thus fixes the closed span of all their ranges and vanishes on the common kernel.
The mass equalities make \(P\) fix every \(\xi_i\), hence all of \(\Lambda(E)\) by commutation, and the converse follows from (5).
This also covers \(H=0\).

For an extension, each finite subsum in Hiai's decomposition is dominated by that extension.
By (5) the corresponding partial operator sum is bounded by \(I\) on the dense form domain and hence everywhere.
The strong supremum agrees with \(I\) in quadratic form on that domain.
In the reverse direction, (5) and the strong sum in (4) give exactly the prescribed values at corner squares.
The supremum over finite subsums gives normality for any index set.
Increasing positive spectral steps then justify testing independence of the resulting weight on projections.

### Trace uniqueness and the examples

In the tracial case the off-diagonal terms vanish in every larger corner, so the compressed functionals increase and stabilize on each fixed corner.
Cycling \(p_j a p_i\) against its adjoint in the larger corner bounds the limiting value at \(a^*a\) by that at \(aa^*\).
Applying the same argument to the adjoint gives the trace identity.
Bounded strong compression applied to each \(\omega\in D\) identifies this trace with \(\Phi\).
Thus for an arbitrary normal extension \(\psi\), subtraction is legitimate on the finite trace cone, where the difference is monotone by additivity.
The trace of the complementary compression tends to zero there, so the two-compression bound forces equality.
For general \(h\ge0\), the increasing approximants \(h^{1/2}p_i h^{1/2}\) have trace at most \(\|h\|m_i\), which justifies the final normality argument and independence of the exhaustion.

In the first example, corner domination forces \(\omega(\theta_v)=0\) for each finite vector of coordinate sum zero.
Spreading a correction of sum \(c\) over \(r\) fresh coordinates costs \(|c|/\sqrt r\) in norm.
Continuity of \(v\mapsto\omega(\theta_v)\) therefore forces zero at \(e_1\) despite the prescribed unit mass.
The same density gives the second exhaustion.
For finite support the tails of the two vector sums on \(\theta_v\) are summable, and the cross term at index \(j\) is \(4(|s_j|^2-|s_{j-1}|^2)\).
The difference vanishes on the zero-sum subspaces and equals four at \(e_1\).
Finite-dimensional diagonalization gives finite common restrictions, hence semifiniteness, while the usual trace supplies faithfulness and the sums preserve normality.

### Inputs and source checks

I checked [C1253 (3)](../../claims/Yin_C_A1253_v1.md#recognition-and-finite-approximations), its argument and the corresponding [independent finding](Yin_R_A1204_v1.md#finding).
Removing only the later decision and restoring the initial selector reproduces the hash recorded in that finding.
On either side the complement block of the ambient inverse annihilates the corner marks, and the inverse observation at \(h^{1/2}\) recovers the positive functional, including its mass at \(p_i\).
The normality, projection and finite ideal tests apply with the corner unit.

I checked the cited passages in the original editions below and found no outstanding attribution issue.
I verified the statements and their applicability and accepted them without auditing their foundational proofs.
[Hia20, arXiv v1](../../literature/pdf/Hia20--arxiv-v1.pdf#page=63), pp. 4–5 and 63–64, gives the conventions and Theorem 7.2 for arbitrary weights.
Its normality equivalences use positive predual functionals and require neither faithfulness nor semifiniteness.
Example 7.3 includes the usual trace.
The AP18 draft gives the required spectral facts and monotone convergence, with Riesz representation invoked in the proof of Theorem 2.4.1.
In Blackadar's 8 February 2017 revision, III.2.1.4 applies to bounded linear functionals on bounded sets, and II.3.1.9 (iii) applies in the commutant.
[III.2.2.21–22](../../literature/pdf/Bla06--author-2017-02-08.pdf#page=279) give the comparison with Combes and the finite ideal criterion.
The directedness argument in C1254 uses no pre-existing normal extension.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1254_v1.md#statement) | All conclusions for compatible finite normal data on increasing nets of corners, including the two failures. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1254_v1.md#argument) | Whole proof of maximality, both existence tests, all resolutions, tracial uniqueness, examples and transfer to observations. |
| [Finding](#finding) | [C1253](../../claims/Yin_C_A1253_v1.md#decision-reviewed-weights) | Formula (3) on corners, finite left ideal, normality and agreement on projections. |
| [Finding](#finding) | [Hia20 U001](../literature/Hia20/Yin_U001.md#dominated-normal-functionals) | Theorem 7.2 (i), (iv) and (v) on suprema and sums for arbitrary normal weights. |
| [Finding](#finding) | [AP18 Section 2.2](../../literature/pdf/AP18.pdf#page=37) | Draft pp. 31–34, bounded spectral calculus, increasing positive approximations and support projections. |
| [Finding](#finding) | [AP18 Theorem 2.4.1](../../literature/pdf/AP18.pdf#page=42) | Draft p. 36, bounded increasing nets and representation of bounded sesquilinear forms used in the proof. |
| [Finding](#finding) | [Blackadar III.2.1.4](../../literature/pdf/Bla06--author-2017-02-08.pdf#page=270) | Normal functionals on bounded strongly convergent nets, p. 262. |
| [Finding](#finding) | [Blackadar II.3.1.9](../../literature/pdf/Bla06--author-2017-02-08.pdf#page=75) | Order reversal for inversion in part (iii), p. 67. |
