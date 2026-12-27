---
author: Yin
---

# Rank and positive singular tails on a forest of blocks

## Finding

At 2026-12-27T16:48 UTC I independently reviewed for Yin the entire statement and argument of [C2103 v1 as submitted at 2026-12-27T16:45 UTC](../../claims/Yin_C_A2103_v1.md#decision-initial).
I had no part in developing the proof.
I worked in a separate context and based my findings on the fixed text, the three Task contracts and the necessary mathematical inputs.
I received no development discussions, author defenses or previous findings on C2103.
I then checked the selected dependency decisions and the scope of their reviews.

**The argument proves (1)–(3), recovery at any one minimizing cut satisfying the rationality hypothesis, and the reductions at lifted cut vertices.**
The conclusions hold with summed traces and exclude zero from every logarithmic loss.
These reductions alone do not decide the three general questions.

### From incidences to ranks

Each global edge orbit meets exactly one representative block, up to translation, and the translations relating any two of its edges in that representative stabilize the block.
At a fixed site type translating a coordinate back to the identity gives its unique incident block there for that incidence orbit.
Thus the local degrees sum to the original degree, even for repeated types in one coordinate list.
Left multiplication by \(x_i^{-1}g x_j\) on \(H_b z\) gives the original edge after the coordinate maps.
The copy containing the identity computes the group trace, with no factor from the number of copies.

The deterministic data satisfy the stationarity and degree assumptions of C2102.
Removing a block separates its sites, so the compressed inverse with that block removed is diagonal even for an infinite block.
Restoring the block by C2102 (8) gives the graph of the weighted matrix, since the column multiplier of \(Y\) has inverse \(e^{s/4}D_{b,c}^{1/2}\).
The column diagonal is \(1-p_i\) and the row diagonal is \(p_i\).
The resolvents are strictly positive and the defect at an incident coordinate has positive trace because the corresponding column or adjoint row is nonzero.
C2102 (1) gives (4), including the two totals \(r_t\).
An isolated type has \(\epsilon_v=1\).

The compression of \(\Pi\) is a positive contraction supported on the closed image of \(Y_S\).
This gives \(h\ge0\), with equality on the whole list because the scaled identity rows give full column rank.
For submodularity the sum of the two adjoint row spaces is taken with closure.
Their join is the space for the union, and their meet contains the space for the intersection.
The dimension formula for projections therefore applies without assuming closed algebraic sums.

### The two estimates for an allowed pair

The row shear using the identity pivots in (5) preserves the kernel and has norm at most \(1+\|M\|\le K\).
In the common initial support, the original positive spectral space through \(u/K\) has zero intersection with the new spectral space strictly above \(u\).
Their dimensions thus sum to at most the initial rank.
As \(u<1\), the identity contributes nothing to the new positive tail, proving (8) also for empty complementary pieces.

Across a gap of \(8a\), the lower bound \(u/K\) on the high spectral space for \(X_S\) and the upper bound \(K\) on \(X\) give the squared norm ratio \(K^4 e^{-6a}\) in the proof.
The image under \(Y\) preserves dimension and is closed because the scaled identity rows bound \(Y\) below at fixed \(s\).
The two trace losses are at most \(\delta\) from spectral truncation and \(dK^4e^{-6a}\le u\) from projection off \(S\).
Thus \(h(S)\le2\delta\).

Take \(S\) above the first such gap above \(i\), or empty if there is no gap.
Condition (6) excludes \(j\) from \(S\).
The rank increment on adjoining \(j\) is at least \(2\delta+q_j\).
Intersecting the high spectral space for the enlarged set with \(\ker X_S\) loses at most \(f(S)\) in dimension after the spectral loss of at most \(\delta\).
On that intersection only \(j\) contributes to the enlarged restriction.
The trace at \(j\) is consequently at least \(\delta e^{\lambda_j-\lambda_i-8da}u^2K^{-4}\), giving (9) since \(-\log\delta\le a\) and \(4\log K\le a\).

The oppositely scaled adjoint graph is orthogonal to the first graph and the dimensions add to the full length.
Its identity pivot gives \(f'(S)=|S|-f(\mathrm{all})+f(S^c)\), hence \(h'(S)=h(S^c)\).
Adjoints preserve the positive singular tails including atoms at the threshold.
Applying (9) to the reversed pair and averaging leaves exactly \(\frac12\log((1-q_j)q_i)\le0\) after the correction in (7).
No lower bound on a nonzero rank difference enters this argument.

### The directed path and the loss

Taking the complement of \(i\) and the singleton \(j\) in (6) bounds \(q_i\) and \(1-q_j\) below by \(4\delta\).
At an intermediate row with different incidences the ratio in the proof is at least \(p_i\) because \(1-p_i\ge p_j\).
At a column the reciprocal ratio is at least \(p_j\) because \(1-p_j\ge p_i\).
These are the outgoing and incoming lower bounds respectively, and equal incidences cancel.
The endpoint contribution is at least \(s-2a\), and \(100(d+1)^2>2+d/2+d(8d+4)\) rules out a simple path.
If \(4\delta>1\) there are no marked sites.

Across the reachable cut each forbidden pair supplies a separating set of cost below \(4\delta\).
Nonnegativity and submodularity bound both intersection and union costs by sums, giving (10) with at most \(d^2\) pairs.
Summing (5) over blocks gives the local ranks plus the outside column mass minus the outside row mass for the sum of the \(h_b\).
Substituting (4) gives (11) for every cut.
Thus \(r_t\le\min_A R(A)\le r_t+4(d^2+d)\delta\).
For each fixed matrix the finitely many strictly positive tails vanish at zero and \(r_t\) increases to the rank.
This proves (1) without fixing a cut along the limit and yields the upper bound in (2) at each admissible \(s\).
The lower bound follows by restricting the integral of \(1/(1+e^s x^2)\) to \(0<x\le e^{-s/2}\), where the integrand is at least \(1/2\).

Putting \(v=s/2\) gives \(a=v/[50(d+1)^2]\).
The bounded initial interval and a linear change of variables give (3) also for infinite integrals.
For uniform integrability the endpoint contribution \(v b_T(e^{-v})\) is bounded by twice the integral over \([v/2,v]\) by monotonicity.
The number of local tests is bounded in terms of \(d\), so the integrated estimate controls this term and the remaining tail uniformly.
A common exponent \(\alpha>0\) gives exponent \(\min(1,\alpha)/[50(d+1)^2]\).

### Rationality and the two minimizations

In \(T=LPR\) each surviving term is recovered exactly once by \(x_i(x_i^{-1}g x_j)x_j^{-1}=g\).
The initial support of \(LP\) and final support of \(PR\) are dominated by \(P\) and have trace at least \(\operatorname{rk}T=\mathrm t(P)\).
Faithfulness gives equality in both cases.
Thus \(LP\) is injective on the image of \(PR\), and \(PRR^*P+I-P\) has full support.
Polar decomposition now gives (12) in the affiliated ring, without a bounded inverse assumption.
For an invertible rational matrix the leading Gram blocks have zero kernel by column injectivity.
Scalar Schur pivots are therefore affiliated units, so inversion stays in the actual division closure.
Replication on right cosets preserves these units.

For [A0003 v3](../../tasks/Yin_T_A0003_v3.md#contract), C131 v1 identifies the existential equation for the same \(u\) with membership in the regular closure.
Closure under scalar kernel projections gives closure under relative inverses by the Gram formula there.
Conversely matrix regularity gives all the matrix kernel projections when the closures agree.
In the Schur realization the auxiliary variables are uniquely determined, so \(H\) on the bordered kernel is injective and has image the scalar kernel on affiliated columns.
The displayed compression using \(PH^*HP+I-P\) is therefore the desired range projection.
This verifies the reduction to group-ring witnesses without a residue hypothesis.

The finite-cycle equivalence is translation invariant and each class is connected by finite paths.
An incidence cycle would give a finite closed trail with no repeated edges, whose decomposition into simple cycles forces even degree in each class at each site.
This contradicts the two odd endpoints of the chosen path in each visited class.
At a cut vertex each edge belongs to one side of the punctured component, and every generating cycle stays on one side.
The degree consequently splits into at least two positive parts.
This strictly decreases the total squared degree over the local lists, while translating labels preserves coefficients and term counts before restriction.
Every local test is therefore smaller in the stated lexicographic order.

For [A0001](../../tasks/Yin_T_A0001_v1.md#contract), nullity is column count minus rank, and (1) forces a nonintegral local rank in a failure.
For rationality one minimizing cut suffices by contraposition of (12).
For [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract), zero padding preserves the positive singular spectrum and (3) transfers divergence.
Under bounded integral complexity the number of terms is bounded by the coefficient sum.
Thus both minimization parameters range over finite sets, and a largest local loss on a subsequence of cut vertices must diverge with uniformly bounded size and coefficient sum.
The positive logarithmic part is uniformly bounded there.
This proves the sequence reduction for bounded complexity without requiring the same formal word template after restriction.

### Dependency scope

I checked [R2071](Yin_R_A2071_v1.md#finding), [R2066](Yin_R_A2066_v1.md#finding) and [R1952](Yin_R_A1952_v1.md#finding) for independent coverage of the diagonal identities, support calculations and Schur operations respectively.
The selected [R165 v1](Yin_R_A0165_v1.md#group-algebra-criterion) is a self-review of C131 v1.
I checked the application of its existential criterion and the scalar kernel equivalence, taking the established regular-ring inputs there at their recorded scope.
This review makes no separate assessment of the original external proofs or of Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2103_v1.md#statement) | All hypotheses and conclusions (1)–(3), one minimizing cut, uniformity and the reductions for the three questions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2103_v1.md#argument) | Entire proof through (4)–(12), including the two graph estimates, path, varying cuts, logarithmic tails and both minimizations. |
| [Finding](#finding) | [C2102 v1](../../claims/Yin_C_A2102_v1.md#decision-reviewed-incidence-forest) | Deterministic specialization of (1) and (8) on possibly infinite blocks, graph diagonals and incidence sums. |
| [Finding](#finding) | [C2095 v2](../../claims/Yin_C_A2095_v2.md#decision-reviewed-numbered-embedding) | Actual matrix inversion, support identities on affiliated columns and matrix regularity. |
| [Finding](#finding) | [C131 v1](../../claims/Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Unrestricted equation and regular closure, scalar kernel criterion on finitely generated torsion-free groups. |
| [Finding](#finding) | [C1985 v1](../../claims/Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Schur realization with invertible auxiliary pivot and projection onto the original input. |
| [Finding](#finding) | [C1274 v1](../../claims/Yin_C_A1274_v1.md#statement) | Comparison only with the free sum estimates under stabilization of ranks along a sequence. No implication uses those estimates. |
