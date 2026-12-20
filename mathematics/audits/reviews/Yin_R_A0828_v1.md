---
author: Yin
---

# The generalized Karcher equation under two-sided bounds in measure

## Finding

At 2026-12-20T05:44 UTC I independently checked the full statement and argument of [C872 v1](../../claims/Yin_C_A0872_v1.md#decision-initial) as registered at 2026-12-20T05:41 UTC.
I was the separate review agent for Yin and took no part in developing this proof.
For this initial review I received the fixed claim, its mathematical inputs, the applicable rules and the human requirements, with [A0009](../../tasks/Yin_T_A0009_v1.md#contract) for scope.
I received no proposer discussion, defense or earlier verdict on this claim.
I checked the arguments at the dependency interfaces before comparing the corresponding passages in [R718](Yin_R_A0718_v1.md#finding) and [R825](Yin_R_A0825_v1.md#finding).

I find the proof valid for every mean and every family satisfying the stated two tail conditions, including in an ambient algebra with nonseparable predual.
This finding concerns the center and its stability and leaves the broader spectral unification and strong Atiyah criteria of A0009 open.

### The mean and the interval argument

For \(Y=m_jY_j\), the defining functional on the predual has norm at most \(\sup_j\|Y_j\|\).
Composition with either bounded multiplication preserves normality, and testing positive normal functionals gives order preservation.
Testing \(\tau(xY)\) for contractions \(x\) gives the trace norm bound.
Testing \(\tau(Y^*Y)\) gives \(\|Y\|_2^2\le\|Y\|_2\sup_j\|Y_j\|_2\), including the zero case.
These uses agree with [AP18, Lemma 7.4.3, Remark 7.4.4 and Theorem 7.4.5](../../literature/pdf/AP18.pdf#page=119) in the tracial standard representation.

On \([aI,bI]\) the outer inverse acts on \([I/b,I/a]\), and the fixed point equation follows by moving the two \(H^{1/2}\) factors outside the mean.
The two inversions make the map increasing.
The monotone limit exists in this interval and the squared \(L^2\) error is bounded by the trace error times \(b-a\).
The inverse identity bounds the Lipschitz constants for the inner and outer inversions by \(1/(4a^2)\) and \(b^2\), respectively.
The fixed point follows by the uniform \(L^2\) estimate, even for a mean lacking normality.

### Rank, tails and congruence

I used the uniform tails in [C868](../../claims/Yin_C_A0868_v1.md#a-group-criterion).
The argument in [C766](../../claims/Yin_C_A0766_v1.md#families-of-affiliated-matrices) applies with fixed trace and arbitrary index set.
Each factor admits a norm cutoff with a small discarded rank, and the rank of the product error is at most the sum of those ranks by the support inequalities.
In particular the retained norm of one factor can tend to zero at a fixed cutoff for the rest.
The dimension comparison uses bounded spectral intervals followed by normality, as in the [rank argument](../../claims/Yin_C_A0698_v1.md#cost-of-a-single-approximation-in-rank).
For [C869](../../claims/Yin_C_A0869_v1.md#error-of-the-disk-cut), the subspaces \(|I+Z|\le1/2\) and \(|Z|\le1/4\) have trivial intersection by the triangle inequality.
This controls the inverse tail above two by polar decomposition and justifies inversion at units via the product estimate.

For positive contractions the difference has norm at most one, so its trace norm is bounded by its rank.
In (2) the resolvent difference factors through the single discarded tail.
After clipping above \(L\), the compression of the relative operator is bounded by \(LeH^{-1}e\le e/4\), since \(e\) commutes with \(H\).
The trace test therefore leaves \(\tau(e)/4\) to be bounded by that tail.
The relative operator for the inverse pair is the inverse of the original relative operator, giving the complementary resolvent and the second estimate at every \(L>0\).

For an affiliated unit \(V\), put \(W=H^{1/2}V\).
The displayed \(U\) is \(|W|^{-1}W^*\), the adjoint of the unitary polar factor.
This verifies the order of the conjugation and permits passage through the mean even for unbounded \(V\).
Both congruent families remain tight by the product bounds.

### Strict comparison

Clipping a proposed center changes each inverse square root on at most the two discarded tails.
The two outside factors cost at most twice this rank in the relative operator and hence in its resolvent, uniformly over the inputs.
This reduction only requires \(D\) bounded at each fixed \(n\).
The lower bound \(e^{-\|D\|}I\) on \(e^{tD}+A'_j\) and the bounded differences of these sums justify the norm derivative by the inverse identity.
The derivative of the middle inverse contributes exactly \(-Z_tDZ_t\).

For spectral projections \(p,q\) of \(D\), the joint measure on the corresponding rectangle is \(\|pZ_tq\|_2^2=\|qZ_tp\|_2^2\).
Consequently the difference in (3) integrates the symmetrization of \(|x|-\operatorname{sgn}(x)y\), which is nonnegative also when one variable vanishes.
The product bounds apply simultaneously to \(n,t,j\), since the tails of \(e^{\pm tD/2}\) are controlled by the tails of \(e^D\) and \(e^{-D}\).
Thus one \(M\) works on the whole offending subsequence, though \(f\) can vary.
For \(p=1_{(\alpha,\infty)}(|D|)\), \(\tau(pf)\ge\tau(p)-\tau(I-f)\) by positivity of the compressed complement.
Trace monotonicity against positive factors gives the claimed lower bound \(\alpha\beta M/(2(1+M)^2)\) without any commutation of \(p,f\).
Integration precedes the mean and gives this bound for every input.
The endpoint residuals can have different conjugating unitaries, but each retains its trace norm and the same contraction \(J_D\) tests both.
Their vanishing contradicts the lower bound.
The product estimates then give convergence of the differences of the centers and, by multiplication by the two tight inverses, of the inverse differences.
Undoing the clipping costs vanishing rank in each direction.

### Passage to the limit and source scope

For \(L>1\) neither simultaneous clipping nor reciprocal clipping increases an input tail above \(L\).
The residuals for the original inputs cost at most the sum of the two uniform tails above \(n\).
If either sequence failed to be Cauchy, two subsequences would violate strict comparison.
I accepted the [FK86 finite-trace interface](../literature/FK86/Yin_U001.md#measure-topology-interface) for completeness and the topological star-algebra operations.
Both products of the two limits are the identity.

I checked [BHL21, Proposition 5.7](../../literature/pdf/BHL21--arxiv-v2.pdf#page=37) with the [sequential restriction](../literature/BHL21/Yin_U001.md#separability-in-the-applications) and [AP18, Proposition 2.6.7](../../literature/pdf/AP18.pdf#page=54).
For each sequence the polar factors and countably many spectral truncations generate a tracial algebra with separable \(L^2\), preserving spectral probabilities.
Continuous calculus applies to the negative part, exponential and square root of the positive part, in particular to the already convergent sequence of inverses.
In the inspected preprint on pp. 37–38 the tail mass \(<\varepsilon\) in the proof of part (3) gives \(2R\sqrt{\varepsilon}\) in the last bound, which still tends to zero and leaves part (4) applicable.

The relative products converge uniformly in measure by subtracting one outside factor at a time with the middle factors uniformly tight.
The inverse identity preserves this uniform convergence for the contraction resolvents.
Their differences have trace norm at most any positive threshold plus the corresponding tail probability, permitting passage to the mean.
Constant sequences now give uniqueness and comparison with one constant solution gives both stability limits.
For a unital subalgebra the same equation holds in the ambient algebra by restriction of normal functionals, so uniqueness gives compatibility.

I checked [Pálfia, Theorem 1.1 and (6)](../../literature/pdf/Pal16--arxiv-v1.pdf#page=3) against the [bounded case attribution](../literature/Pal16/readme.md#yin).
The finite probability mixture with \(s=1/2\) uses \(2-4/(1+t)\) and yields (1).
The general mean and unbounded inputs are handled by the local proof.
I found no unresolved source dependency at these uses and did not re-audit the complete external proofs.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0872_v1.md#statement) | All two-sided tight families and means, existence, uniqueness, both tails, inversion, affiliated congruence, subalgebras, stability and both clipping limits. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0872_v1.md#argument) | Whole proof including the predual mean, interval iteration, rank estimates, differential inequality, uniform separation, both Cauchy limits, passage to the mean and cited interfaces. |
