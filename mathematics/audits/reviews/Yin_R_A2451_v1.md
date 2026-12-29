---
author: Yin
---

# Independent review of exponential scalar recovery on commuting copies

## Finding

At 2026-12-29T23:17 UTC I checked the whole statement and proof of [C2479 v1 at its initial decision](../../claims/Yin_C_A2479_v1.md#decision-initial) in an isolated agent context for Yin.
I had no role in the proof's development and received the fixed proposal and its necessary inputs without development discussion, author defenses or prior findings on the proposal.
The proof establishes both equalities in (1), all four equivalences and the quantitative passage from (2) to (3).

I checked the module calculations against [C453](../../claims/Yin_C_A0453_v1.md#conventions-on-modules-and-traces) and the [JZ19 source unit, Sections 3–4, pp. 476–481](../literature/JZ19/Yin_U001.md#regular-closure-definitions).
Finite kernels, images, sums and intersections split over the affiliated ring, and the projections and relative inverses used in the constructions lie in the stated matrix rings.
Group inclusions preserve the trace and these operations.
The trace is summed over matrix indices, so a tensor product multiplies dimension fractions, whereas the meet in (4) uses one common set of \(N\) indices.

For (4), \(p p_i p\) dominates the meet projection.
After averaging the signs and permutations and tracing out the fresh group coordinate, \(p_i\) gives \(\delta I\).
Iteration bounds the common range dimension by \(N\delta^h\).
The equalizer has codimension at most \(Nh\delta\) by the common kernel bound, and the errors on it take values in the common range.
The chosen positive diagonal contraction has support trace at least its trace, so the support loss is at most \(h\delta\) and right multiplication by its relative inverse cannot increase the compressed error rank.

In the majority step every intersection of a strict majority of error kernels lies in the corresponding equalizer module.
Thus \(1-PP^\dagger\) has dimension fraction at most the binomial tail \(a_l\).
The image of \(D-\alpha P\) lies in the sum of the majority intersections of the error images, also of fraction \(a_l\).
The two estimates use separate commuting families and require no commutation between an input and an output test.
For \(0<\rho<1/2\) every pattern with a majority of errors has probability at most \((\rho(1-\rho))^{l/2}\).
Thus both bases \(b\) and \(nb^h\) in the final estimate are strictly below one, and \(l>d/h-2\) suffices for the claimed dependence of the constants.
The finitely many \(d<h\) cost at most one each, and zero initial error gives an exact diagonal entry.
The kernel of \(v_d-\alpha\) has dimension \(1-r(v_d-\alpha)\), giving the asserted exact agreement.

For a nonempty finite sublevel the rational shift avoids all its points.
The [singular pencil calculation](../../claims/Yin_C_A2476_v1.md#a-singular-pencil) gives strictly positive kernel dimension for each required reciprocal shift using this one \(T\).
The [atomic quotient in C2478 (4)](../../claims/Yin_C_A2478_v1.md#an-operator-covered-in-dimension-by-its-eigenspaces) preserves positive mass at each of them.
Zero extension completes the total mass without changing those weights.
The product defining \(Q\) acts by a nonzero scalar precisely on the admissible tuple spaces.
Its range contains those spaces and has no excess dimension since the inadmissible spaces lie in its kernel.
Each \(S_i\) preserves the range and maps every admissible space onto itself, giving full rank and thus invertibility in the corner.
Consequently \(X\) has the prescribed scalar action on all correct tuples, of positive total mass \(p\).

After clearing rational denominators, [C488 (2)](../../claims/Yin_C_A0488_v1.md#pencils-and-the-total-size-of-their-rank-drops) bounds the number of parameters below the proposed midpoint, so the nullity cut has a uniform positive gap.
For each fixed \(l\), restricting (5) to finite direct sums of admissible spaces loses at most the omitted dimension per kernel.
The restricted sums and intersections lie in the full ones, and additivity bounds their losses by the sum of the operand losses.
Thus (6) computes the limiting fractions even for nonorthogonal spaces, before taking \(l\) large.
The variance bound costs at most \(m/(4l\eta^2)\) on a correct tuple and at most \(1/(4l\eta^2)\) for acceptance of any incorrect tuple.
This gives both limits in (7), since the correct part contributes zero error rank.
For fixed \(q\) the omitted fraction tends to \((1-p)^q<1/4\) and the summed errors tend to zero.

The coefficients tested generate \(F\) by [C2478 (1)](../../claims/Yin_C_A2478_v1.md#statement).
Common powers of product groups preserve exponential bounds under field operations, including inversion because \(\ker V\) has dimension at most \(r(V-\alpha)\) for nonzero \(\alpha\).
Every finite expression and finite support fit in a finite subproduct of \(H\).
The [graph equations](../../claims/Yin_C_A0516_v1.md#a-single-graph-for-both-tails) use adjoints only on fixed coefficients over conjugation-stable \(L\).
Hence the [rank sublevels over \(LF\)](../../claims/Yin_C_A2478_v1.md#rank-over-the-common-field) give equal error ranks for \(W\) and \(\sigma W\) against the same approximant.
The difference \(W-\sigma W\) has arbitrarily small rank, forcing coefficientwise equality and then membership of each coefficient in \(LF\) by the [fixed-field argument](../../claims/Yin_C_A0007_v10.md#scalars-in-the-division-closure-on-a-sofic-group).
A kernel of dimension greater than half excludes any second such eigenvalue, and [graph linearization](../../claims/Yin_C_A2478_v1.md#which-scalars-can-occur) changes rank by a constant.
Conversely the singleton is invariant over \(LF\), giving the same fixed-field conclusion.

I found no missing source input in this proof.
[C1025](../../claims/Yin_C_A1025_v1.md#one-group-and-one-auxiliary-group) supplies the stated free product comparison only.
I checked the cited results at their uses and relied on the recorded source inspection for JZ19.
This finding does not re-audit the underlying source proofs or certify completion of a Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2479_v1.md#statement) | Both intersections, four equivalent tests, the fixed group and constants in exponential recovery, and the exact module interpretation. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2479_v1.md#argument) | Whole proof, including averaging, majority amplification, nonorthogonal tuple selection, finite supports, field descent and all declared input interfaces. |
