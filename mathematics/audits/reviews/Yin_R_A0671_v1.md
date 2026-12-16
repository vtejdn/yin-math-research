---
author: Yin
---

# Independent review of Fourier coefficients and kernel tests on sparse intervals

## Finding

At 2026-12-16T01:05 UTC I completed the mathematical check for Yin of the [initial C720 v1](../../claims/Yin_C_A0720_v1.md#decision-initial) of 2026-12-16T01:02 UTC, Git blob `938f1e81b729ea2501bcd4b2fbdebd4ce14ec266`.
I worked in a separate agent context and took no part in developing or repairing the proof.
I received the fixed input and scope in isolation from development dialogue, drafts, proposer defenses and earlier review conclusions.
I formed and reported my initial findings from the candidate, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the mathematical inputs before consulting prior findings and checking the source attributions below.

The argument establishes all three parts, the quantitative defect bound, the growing lift bound and the stated necessary conditions on every subsequential marked limit in the application to C706.
I read subspaces measured with the group trace, including the spaces \(W_i\), as closed subspaces whose projections belong to the relevant matrix group von Neumann algebra.
The test leaves open nonamenable limits where finitely supported solutions fail to span the adjoint kernel after closure and no suitable lift bound holds.
This review makes no Task completion assessment.

### Fourier estimate and kernels

The period average of \(Q\) counts each \(P_j\) exactly \(n\) times in the sum of \(q\) translates.
Orthogonality gives \(\tau(Q)=u\tau(E)\), \(\tau(R^2)=u(1-u)\tau(E)\) and \(\tau(P_0)\le 1/q\).
Pairing the difference \(P_n-P_0\) against a group unitary costs at most \(2/q\).
The coefficient sequence on any conjugation orbit has zero mean over a period, hence also over any finite orbit by a common multiple.
For modulus \(b>0\) an orbit of length \(l\) therefore has \(b\le 2l/q\), and \(l=1\) is impossible.
The first \(\lfloor bq/4\rfloor+1\) labels are distinct even on a finite orbit and each coefficient has modulus at least \(b/2\).
Their squared moduli sum to at least \(b^3q/16\), giving (1) with room in the constant.
For \(n=q\) or \(P_0=0\) the difference vanishes.

Only diagonal entries contribute to (5), paired at inverse labels with the same bound.
For a positive \(F\), the trace of \(FE\) is between zero and \(\operatorname{tr}F\) by compression.
Eventually this last quantity is at most \(c/2\) in part 1, giving (2), also valid for infinite coefficient norm.
Finite subgroup averages have coefficient norm one and matrix products satisfy the required submultiplicative estimate.

For each fixed positive integer \(r\) the polynomial in \(B_i^*B_i\) dominates the kernel projection and has uniformly bounded coefficient norm.
Compression by \(Q_i\) preserves the trace inequality, so (5) gives (6) without commutation.
Splitting positive singular values at \(v\) costs at most \(L/|\log v|\) below the cutoff and \(a\exp(-rv^2/C)\) above it.
Zero contributes exactly the nullity.
Thus the error vanishes uniformly by first increasing \(r\) at fixed \(v\) and then decreasing \(v\).
On a marked subsequence each fixed polynomial trace converges by persistence of the finitely many word tests.
The limit powers decrease to the kernel projection, giving (7) without a logarithm bound and convergence of nullities with that bound.

Zero padding preserves positive counts, and fixed integral words give a bounded number of circuit gates in [C482 (3)](../../claims/Yin_C_A0482_v1.md#statement).
For fixed algebraic coefficients the number field, matrix of embeddings, inverse matrix and common denominator in the proof of [C698 (13)](../../claims/Yin_C_A0698_v1.md#cost-of-a-single-approximation-in-rank) are fixed.
The identity embedding alone contributes the original count, and invertible changes preserve nullity while dilating the threshold by a fixed factor \(C_1\ge1\).
Integration up to \(1/C_1\) leaves at most \(a\log C_1\) of the original negative integral unaccounted for.
Thus the uniform conclusion follows under individual integral determinant class on **all** groups, with zero omitted.

### Images and lifts

Right cosets preserve the operator laws of the word matrices, even when \(P_0,h\) are external to the marked subgroup.
On the joint kernel the coordinate map has kernel \(0\oplus\ker D_i\), so polar decomposition gives the asserted difference of nullities for its closed image.
The two convergence assumptions and vanishing trace give equality of the limit nullities.
For \(P=P_{\ker D^*}\), projecting along \(\overline{\operatorname{ran}D}\) gives \(\overline{\operatorname{ran}[T,D]}=\overline{\operatorname{ran}D}\oplus\overline{\operatorname{ran}(PT)}\).
The rank formula therefore gives \(\nu(PT)=0\), verifying (8) even with nonclosed operator images.
This agrees with the affiliated solution criterion since \(DD^\dagger=I-P\).

The rows formed from finite solutions test their pairings at the identity and against all right translates at the other labels.
Hence the decreasing intersection for the stacked tests \(CT\) is \(\ker(P_ZT)\).
Normality of the finite trace permits approximation of its dimension by one finite stack.
The cancellations in \(CD=0\) involve only finitely many word relations and persist eventually.
The resulting \(C_iT_i\) annihilates the coordinate image and its closure, so (7) bounds the upper limit by \(\nu(P_ZT)\).
On this kernel \(PT\) is injective into \(\ker D^*\ominus Z\), giving the defect estimate by polar decomposition and (4) under density.

For the lift estimate the scalar bound on \(\sqrt t(1-t/C)^r\) applies to \(D_i\) after inserting a solution for each vector separately.
Telescoping \(I-V_{i,r,k}\) then costs at most \(kL_i\sqrt{C/(rM)}\) on \(W_i\).
Taking adjoints and squaring the two summands in \(P_{W_i}\xi\) gives the displayed operator bound with factor two.
The identity term costs at most \(2ak^2L_i^2 C/(rM)\) after normalization because \(\tau(Q_i)\le u_i\).
At fixed \(r,k\) the word traces converge, and increasing \(r\) gives \(T^*PT\) in the Gram matrix by bounded strong convergence.
Increasing \(k\) last gives zero by (8).

For \(\eta_i=n_i^2/q_i\to\infty\), the stated geometric mean choice makes \(L_i^2/r_i\to0\) and \(\exp(O_k(r_i))\eta_i^{-1/3}\to0\) for each fixed \(k\).
The rectangular rank formula transfers convergence of \(\nu(D_i)\) to \(\nu(D_i^*)\).
Consequently the trace norm of \(H_i^{2r_0}-H_i^{2r_i}\) for \(r_i\ge r_0\) has upper limit bounded by the trace of \((I-DD^*/C)^{2r_0}-P\), tending to zero.
Sandwiching by \(T_i/\sqrt M\) is contractive in trace norm and telescoping costs at most \(2k\) times this error.
This justifies the moving exponent without a rate of convergence of the markings.

### Amenability and the interval in C706

The restriction space on \(L\) contains the range of the compressed kernel projection and thus has dimension at least its trace.
For \(g\in L_-\) every needed \(s^{-1}g\) belongs to \(L\), so extension by zero leaves at most \(b|SL\setminus L_-|\) scalar equations, proving (9).
This boundary is bounded by the sum of the left translation differences.
Compression of the projection onto the invariant closed span of finite solutions gives the opposite dimension bound in the Følner limit, hence equality of projections by faithfulness.
For a finite group one may take the whole group.
For any fixed finite window the same restricted matrix persists on the approximants, including distinctness of the labels of its rows and columns.
This gives the lower limit for nullities, and the fixed polynomial upper bounds give the upper limit.
Both apply with arbitrary fixed complex coefficients.

In [C516 (3)](../../claims/Yin_C_A0516_v1.md#a-single-graph-for-both-tails) the equations for a relative inverse force its output onto the initial support and prescribe its image on the final support.
Selecting only the graph output and treating the original input as auxiliary therefore realizes the image of the projection with fixed words even for nested inverses.
Equality of affiliated images identifies the Hilbert space supports without bounded auxiliary solutions.
Every sequence of markings of fixed length has a convergent subsequence by diagonal selection on words.

In [C706 (1)](../../claims/Yin_C_A0706_v1.md#statement) one has \(n_i^2/q_i\ge c n_i/d_i\to\infty\) and \(u_i<1/d_{i+1}\to0\).
The projection difference in (7) there is a contraction of rank at most \(\alpha u_i/400\).
This bounds both the absolute trace change and the change after multiplying by \(Q_i\).
Thus \(\operatorname{tr}F_i=o(1)\) while \(\operatorname{tr}(F_iQ_i)/u_i\ge399\alpha/400\) on every subsequence.
An amenable limit is impossible, and under the stated determinant and coefficient hypotheses every limit must have adjoint defect at least \(399\alpha/400\).
No trace condition on \(h^jP_0\) is needed here.

### Source coverage

I reproduced the initial candidate hashes in [R424](Yin_R_A0424_v1.md#fixed-word-matrix-finding), [R459](Yin_R_A0459_v1.md#finding), [R649](Yin_R_A0649_v1.md#finding) and [R657](Yin_R_A0657_v1.md#finding) using LF endings, the initial selectors and no later decisions.
I used those independent findings only for the unchanged inputs checked above.
For relative inverses I reused the [JZ19 journal inspection](../literature/JZ19/Yin_U001.md#regular-closure-definitions), §§3–4, pp. 476–481, Propositions 3.2 and 3.4.
The left Følner convention occurs in [C454's partition argument](../../claims/Yin_C_A0454_v1.md#finite-partitions-along-the-subgroup).
Equation (9) is the trivial-stabilizer case of [C145's coset estimate](../../claims/Yin_C_A0145_v1.md#restrictions-of-a-group-ring-kernel-to-an-edge), and [C411 (8)](../../claims/Yin_C_A0411_v1.md#finite-windows-in-an-amenable-action) gives the same density for the regular action.
For the scalar antecedent I checked the [inspection of Elek, arXiv v1, Proposition 1, pp. 3–4](../literature/Ele03/Yin_U001.md#boundary-proof) and the [matrix version in C1](../../claims/Yin_C_A0001_v1.md#matrix-boundary-estimate).
These comparisons supply attribution for the local finite window argument.
I found no unresolved substantive source input and did not repeat the external proof audits.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0720_v1.md#decision-initial) | Fixed proposal at the stated blob and all selected mathematical inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0720_v1.md#statement) | All three parts, exact hypotheses and quantifiers, every subsequential marked limit in the C706 application. |
| [Finding](#finding) | [Fourier coefficients](../../claims/Yin_C_A0720_v1.md#fourier-coefficients) | Orbit lengths, coefficient norms, amplification and (1), (2), (5). |
| [Finding](#finding) | [Kernel comparison](../../claims/Yin_C_A0720_v1.md#the-kernel-comparison) | Positive powers, logarithmic bound, coefficient field, convergence and (6)–(7). |
| [Finding](#finding) | [Coordinate images](../../claims/Yin_C_A0720_v1.md#coordinate-images) | Entire argument through the application, including (8)–(9), the defect and both lift estimates. |
| [Finding](#finding) | [Lifts](../../claims/Yin_C_A0720_v1.md#uniformly-bounded-lifts) | Both constant and growing bounds, order of limits and trace norm comparison. |
| [Finding](#finding) | [Amenable limits](../../claims/Yin_C_A0720_v1.md#amenable-limit-groups) | Finite support density and both nullity limits. |
| [Finding](#finding) | [Application](../../claims/Yin_C_A0720_v1.md#scope) | Regular expressions and required overlap on every subsequence. |
| [Finding](#finding) | [C706 periods](../../claims/Yin_C_A0706_v1.md#statement) | Period and width conditions in (1). |
| [Finding](#finding) | [C706 interval](../../claims/Yin_C_A0706_v1.md#cost-of-the-interval-projection) | Trace and rank assumptions in (6)–(7) only. |
| [Finding](#finding) | [C482](../../claims/Yin_C_A0482_v1.md#statement) | Uniform bound (3) for bounded integral circuit size under individual finiteness on all groups. |
| [Finding](#finding) | [C698](../../claims/Yin_C_A0698_v1.md#cost-of-a-single-approximation-in-rank) | Fixed number field comparison in the proof of (13). |
| [Finding](#finding) | [C516](../../claims/Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | Graph construction (3), affiliated solutions and closed coordinate images. |
| [Finding](#finding) | [C454](../../claims/Yin_C_A0454_v1.md#statement) | Amenable subgroup setting only. |
| [Finding](#finding) | [C454 convention](../../claims/Yin_C_A0454_v1.md#finite-partitions-along-the-subgroup) | Left Følner sets for a countable group. |
| [Finding](#finding) | [C145](../../claims/Yin_C_A0145_v1.md#restrictions-of-a-group-ring-kernel-to-an-edge) | Boundary estimate with trivial stabilizer. |
| [Finding](#finding) | [C411](../../claims/Yin_C_A0411_v1.md#finite-windows-in-an-amenable-action) | Density for the regular action in (8). |
| [Finding](#finding) | [Elek](../literature/Ele03/Yin_U001.md#boundary-proof) | Scalar finite window antecedent only. |
| [Finding](#finding) | [C1](../../claims/Yin_C_A0001_v1.md#matrix-boundary-estimate) | Matrix propagation estimate for comparison. |
| [Finding](#finding) | [JZ19](../literature/JZ19/Yin_U001.md#regular-closure-definitions) | Support identities and finite iteration of relative inverses. |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Omitted-zero convention, determinant hypothesis and scope comparison only. |
