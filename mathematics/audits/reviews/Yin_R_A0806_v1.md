---
author: Yin
---

# Fixed free ranks, uniform logarithmic control and discontinuity of factorial resolution

## Finding

At 2026-12-20T03:17 UTC an isolated Codex reviewer for Yin independently checked the full [statement](../../claims/Yin_C_A0851_v1.md#statement) and [argument](../../claims/Yin_C_A0851_v1.md#argument) of C851 v1 registered in the [initial decision](../../claims/Yin_C_A0851_v1.md#decision-initial) at 2026-12-20T03:13 UTC.
The reviewer had no part in proof development and received the claim, its mathematical inputs, the applicable rules and the [A0009 scope](../../tasks/Yin_T_A0009_v1.md#flexible-milestones) without proposer discussion, defenses or prior findings on C851.
The reviewer formed initial mathematical findings before consulting the independent reviews of the inputs.

**The argument proves both assertions, including the simultaneous requirements on the path.**
The constants for the positive singular tails and the Hölder estimates may depend on the compact family.
The discontinuity concerns resolution of the trace in the indicated topology and leaves the [completion criteria of A0009](../../tasks/Yin_T_A0009_v1.md#completion-criteria) open.

### From the affine estimate to the logarithm

For \(u>0\) the spectral subspace strictly above \(u\) satisfies the strict vector inequality, even if its spectrum accumulates at \(u\).
Every larger right module meets the spectral subspace at most \(u\) by the dimension inequality.
On a nonzero test module for \(CAD\) with both outside maps contractive, \(\|A\|\|Dx\|\ge\|CADx\|>u\|x\|\) for \(x\ne0\).
Thus the image under \(D\) is closed, has the original dimension by polar decomposition and is a test module for \(A\).
This gives the large singular count comparison between different input widths with the summed traces.

The semicircular rank equality of [C844](../../claims/Yin_C_A0844_v1.md#free-and-coupled-examples) extends from square matrices by adding zero rows or columns, which preserves both inner rank and range dimension.
For \(r>0\) division-ring elimination selects \(r\) independent columns and \(r\) rows on them giving an invertible submatrix \(B\).
Lower semicontinuity of the evaluated rank suffices because the rank is integral and bounded above by \(r\) on this submatrix.
Relative compact neighborhoods inside these open sets give a finite cover.
For each selection \(r-N_A(u)\le r-N_B(u)\) at the evaluated matrices, so zero atoms of different sizes cause no error.
Rank zero gives identically zero matrices and omitted logarithms.

In the block for a word of length \(k\), the first-to-last entry of \(D^{-1}\) is the ordered product of the first \(k-1\) letters, including the empty product for \(k=1\).
The rightmost letter comes from \(C\).
The lower right entry after block multiplication is \(B-FD^{-1}C=B_0\).
Both outside factors are invertible and uniformly bounded on the selected compact set, and the block sizes remain fixed even at vanishing coefficients.
For constant matrices the border can be empty.
Fullness and the large count inequality give
\[
  \sigma_{B(S)}((0,u])
  \le \sigma_{\operatorname{diag}(D,B)(S)}((0,u])
  \le \sigma_{L(S)}((0,K_0u]).
\]
[C_F352, (1)](../../claims/Yin_C_F0352_v1.md#statement) applies to these compact full square affine families with \(K=3\) and unnormalized trace.
The total mass handles \(K_0u>1\), and the smallest exponent on the finite cover works throughout.

With \(0<\beta<1\), the integral of \(s^2/(v^2+s^2)\) over positive \(v\) is bounded by a constant times \(s^\beta(1+\sum_{j\ge0}2^{j(\beta-2)})\).
Integration against \(ds/s\) from zero to \(\epsilon\) gives (4) by Tonelli, proving finiteness since the regularized value is finite and the zero contribution is explicit.
Along an affine segment \(Y\) the [trace derivative](../../claims/Yin_C_A0832_v1.md#relative-logarithms) is
\(\Re\mathrm t_n((Y^*Y+\epsilon^2 I)^{-1}Y^*Y')\).
Its absolute value is at most \(n\|Y'\|/(2\epsilon)\) for input width \(n\), regardless of ranks inside the segment.
Only the endpoints must have equal nullities for their singular logarithmic terms to cancel.
Balancing \(h/\epsilon\) with \(\epsilon^\beta\) gives the asserted exponent, and boundedness at scale one covers large distances.
Fixed finite amplifications expand to a fixed scalar shape, with Lipschitz evaluation in the coefficients.

### One path for all polynomial matrices

The supports of the two first-coordinate entries are \([1/5,1]\) and \([-1,-1/5]\).
Unitary conjugation preserves the second marginal, and the change in its operator is bounded by \(2\|U_t-U_s\|\le2|t-s|\).
Both marginals are diffuse by the semicircular law.

The common substitution sends each expanded generator to \(x_j I_2\), since the scalar rotation commutes with the substituted second diagonal.
It sends every polynomial factorization to one of the same intermediate size for the reordered \(P\oplus P\), whose free-field rank is \(2r\).
Expansion of a minimal polynomial factorization gives the reverse bound.
Hence the expanded rank is exactly \(2r\) at every angle, with no parameter exclusions depending on \(P\).
The ambient normalized trace divides all expanded singular measures by two, leaving the external matrix trace summed.
The scalar case gives faithfulness and the [integer tracial localization of C844](../../claims/Yin_C_A0844_v1.md#ranks-and-rational-charts) identifies the same division point.

The expanded coefficients are finite sums of products of bounded coefficients and smooth trigonometric functions on the compact product.
They vary jointly Lipschitz there and have fixed expanded rank, so the first assertion gives the joint estimates.
Norm continuity gives moment convergence, and both matrices \(S,\binom{S}{C}\) in each [projected system of C837](../../claims/Yin_C_A0837_v1.md#convergence-and-the-choice-of-alphabet) have constant rank by (2).
Self-adjointness includes the adjoint letters, and each joint moment involves only finitely many fixed systems.

### Center and spectral mass

The gap between the two first-coordinate supports makes \(p\) a spectral projection, forcing a central element to be diagonal.
In the [commutant argument of C850](../../claims/Yin_C_A0850_v1.md#approximation-in-a-common-operator-norm), the optional outer letters give full left and right \(L^2(W^*(S_i))\) factors for \(i=1,2\).
The other three semicirculars generate the complementary free algebra.
Its reduced words enter only in the middle tensor space, so the weak decay of conjugation by powers of a Haar unitary in \(W^*(S_i)\) still applies.
Each diagonal entry therefore belongs to its one-coordinate algebra.
The complementary diagonal combinations have squared norm in \(L^2\) equal to \(\cos^4 t+\sin^4 t>0\).
Orthogonality of the two orders of centered letters forces each centered diagonal entry to vanish.

For \(0<t\le\pi/4\) the off-diagonal entry is nonzero since \(\|S_3-S_4\|_2^2=2\), forcing equality of the two scalars.
At zero both spectral corners are central of weight \(1/2\), and the preceding calculation exhausts the center.
Their normalized first moments \(3/5,-3/5\) distinguish the factorial laws.
By [C849](../../claims/Yin_C_A0849_v1.md#why-the-measure-is-concentrated-on-factors) their equal mixture is the resolution at zero, whereas the positive-time point masses converge weakly to the point mass of the mixed law.
By [C850, (3)](../../claims/Yin_C_A0850_v1.md#atoms-in-the-tracial-hilbert-space) the atom uses the squared norm of the center expectation in the generated algebra's tracial Hilbert space.
This is \(9/25\) at zero and zero at positive times.

### Source scope

I found no unresolved source use.
I checked the published MSY23 interfaces through the source audits of [Proposition 6.2](../literature/MSY23/Yin_U005.md#definition-61-and-proposition-62-the-dual-system-route), [Theorem 3.1](../literature/MSY23/Yin_U002.md#theorem-31-all-four-implications-reconstructed) and [Theorem 5.6](../literature/MSY23/Yin_U004.md#theorem-56-exact-equivalences).
The Fock right creation commutator has the required sign and yields injectivity of full affine matrices, hence affiliated invertibility and the polynomial rank equality.
The [full submatrix criterion](../literature/MSY23/Yin_U001.md#theorem-26-and-proposition-27) and [triangular polynomial representations](../literature/MSY23/Yin_U003.md#theorem-43-constructive-existence-of-representations) agree with the explicit selections and borders checked here.
I used [R_F360](Yin_R_F0360_v1.md#free-shift-count-whole-proof) for the unchanged affine bound, [R786](Yin_R_A0786_v1.md#finding) and [R791](Yin_R_A0791_v1.md#finding) for differentiation and projected limits, and [R798](Yin_R_A0798_v1.md#finding) for the free rank and localization inputs.
For the central measure and commutator formulas I used [R804](Yin_R_A0804_v1.md#finding) and [R805](Yin_R_A0805_v1.md#finding), including the scalar [reduced words](../../claims/Yin_C_A0839_v1.md#gluing-the-tracial-data) and [center projection](../../claims/Yin_C_A0848_v1.md#finite-scale-and-iteration) at their actual uses.
This review relies on those source checks within their recorded limits and does not repeat the external proof audits.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0851_v1.md#statement) | Both assertions with all sizes, coefficient and parameter quantifiers, fixed amplifications, convergence, central decomposition and (1)–(3). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0851_v1.md#argument) | Whole proof including the strict spectral comparison, compact reduction, (4), substitution, projected limits, commutant and atom calculation. |
| [Finding](#finding) | [C_F352](../../claims/Yin_C_F0352_v1.md#decision-free-shift-count-reviewed) | Uniform bound for full square affine families at zero shift and unit noise. |
| [Finding](#finding) | [C832](../../claims/Yin_C_A0832_v1.md#decision-reviewed-normal-logarithm) | Positive-scale trace derivative for a bounded rectangular path. |
| [Finding](#finding) | [C837](../../claims/Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Joint moment convergence of fixed projected polynomial systems. |
| [Finding](#finding) | [C844](../../claims/Yin_C_A0844_v1.md#decision-reviewed-spectral-model) | Free semicircular polynomial rank, division rank and tracial localization. |
| [Finding](#finding) | [C849](../../claims/Yin_C_A0849_v1.md#decision-reviewed-factorial-resolution) | Factor point masses, unique resolution of the mixture and moment topology. |
| [Finding](#finding) | [C850](../../claims/Yin_C_A0850_v1.md#decision-reviewed-central-continuity) | Diffuse commutant argument at each corner and standard tracial commutator atom formula. |
