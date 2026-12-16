---
author: Yin
---

# Independent review of alignment at the achieved singular scale

## Finding

At 2026-12-15T18:07 UTC I checked the statement and complete argument of the [2026-12-15T18:05 candidate](../../claims/Yin_C_F0421_v2.md#decision-relative-candidate) for Yin.
I was an isolated Codex reviewer outside proof development.
I formed the initial finding from this version, the necessary mathematical inputs, the Task scope and applicable rules, without earlier review conclusions, strategy notes, development discussion or proposer defenses.
I then compared the independent findings on the inputs listed below.

**Mathematical conclusion.**
The proof establishes the symmetric exclusion and the necessary skew graph approximation with error \(\theta e^{o(n)}\), including the stated return to all ordinary sites.
The probability estimates hold for each fixed specification and each deterministic test sequence along any further subsequence of the common extraction.
The threshold may depend on the sample.
The conclusion gives neither exclusion of all skew witnesses nor a convergence or completion result for [F0012](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg).

### Preparation and normalization

The active norms satisfy \(\|K_j\|\ge\|B_j\|/\|S^{-1}\|\), so F0412 v2 applies to the rank test on all sites with the prescribed joint law and the actual constant \(H=G^{-1}SR-S\).
It requires no preliminary mean defect bound in the tested gauge.
It provides the phase estimate and both bounds in (3) there for every successful witness, without a choice of \(H\) in the site preparation.
The gauge uses only the first active color and its sign.
The spaces use the diagonals and deterministic data, and an endpoint in the reserved segment is detected from edges touching that segment.
The number of sites above one has expectation \(o(n)\) by (D-trunc).
Every finite union of added exceptional sets and finite sum of added spaces still has size or dimension \(o(n)\) in probability.
Taking sufficiently late successive size ranges allows the countable list, including the spread tests at integer widths and list bounds and rational positive exponents.
The choice uses no realized threshold or coefficient draw and preserves level independence under the stated joint independence.

In what follows let \(\delta=\theta e^{o(n)}\), allowing changes in the deterministic subexponential factor.
The residuals rotate by \(\Gamma\) and \(\lambda\bar\Gamma\) exactly because Schur complementation commutes with site conjugation.
Off the extra exceptional sites the alignment error increases by at most \(n^3p_n^2\theta\).
The channel residual is controlled by the identity
\[
 DR-G\widetilde D
 =G\left(H+\sum_j(1-\sigma_j)d_jK_j\right)
       +\sum_j d_j(K_jR-GK_j).
\]
At zero shifts \(SR=GS\) gives \(B_jR=RB_j\) for every active color.
Each eigenspace of \(R\) is then invariant, forcing \(R=G\) scalar, including for \(q=1\).
The normalization is nonzero on this line, so some square subsystem is invertible.
The finitely many determinants and positive lower bounds give the asserted countable cover, since the coefficients are bounded.
Bounded inversion persists uniformly for small shifts on each patch.

Write \(X\) for the normalized pair before averaging and \(\alpha=R_{11}\).
The selected rows give \((R,G)=\alpha X+O(\delta)\).
Since \(\|R\|\ge p_n^{-1}\), \(\|X\|\) is bounded and \(p_n\delta\to0\), one has \(|\alpha|\ge c/p_n\) eventually.
Division thus gives residual \(O(\delta)\) for every equation at \(X\).
The linear transpose interchange \(J_0\) sends the residuals to their transposes times \(-\tau\sigma_j\) and \(-\tau\), respectively.
Consequently \(J_0X=\beta X+O(\delta)\) by the same selected rows, with \(\beta\to1\) as the shifts vanish.
Applying \(J_0\) again gives \(|1-\beta^2|=O(\delta)\), so \(|1-\beta|=O(\delta)\).
The average retains all bounds and is rational in the specified variables.
After absorbing \(\alpha\), the transpose residual uses the exact identity
\[
   (C\widehat L_{I,I})^{\mathsf T}G_*^{\mathsf T}\widehat z
     =(S\widehat L_{I,I})^{\mathsf T}\widehat z .
\]
Only the alignment uses the error of the normalized pair.
For each of the finitely many \(F\), the witness tests are measurable by compact minimization, using the inverse bounds as closed lower singular value bounds.

### Ordinary square and conditioning

Put \(A_1=S\widehat M_{O,O}\) and form \(A_2\) by replacing each hatted input there by \(\sigma_j\widehat W_j^{\mathsf T}+(1-\sigma_j)d_j1\) on the same square.
By (2) and the polynomial norm on \(O\), \(A_2 R_*=G_*\tau A_1^{\mathsf T}+O(\delta)\).
Since \(R_*=G_*^{\mathsf T}\), this gives \(G_*^{-1}A_2=\tau P_1^{\mathsf T}+O(\delta)\).
Subtracting and halving gives (5).
The unrecorded edge errors cost at most a constant times \(n b_n\le n^{13}\theta\).
Restricting from \(I_0^c\) to \(O\) carries the old range into \(\pi_O\mathcal L\), and the restored edge values add outputs supported on \(P\).
For \(Q=\pi_{\mathcal D}\), conjugation invariance gives \(Q^{\mathsf T}=Q\).
The transpose sign of \(P_1-P_0\) therefore gives equal errors on projecting out of \(\mathcal D\) on either side.
Compressing the recorded expression gives \(R_0\) with polynomial norm and error \(O(\delta)\).
Hermitian reflection puts the ranges of the Schur correction and its adjoint inside \(\mathcal D\), irrespective of the eliminated inverse norm.

Returning the two hatted cross ranges to the original coordinates gives \(X_{j,O,T}\) and \(\widehat U_O^2\bar X_{j,O,T}\) up to right unitary factors.
The other two output spaces are covered by the listed image and endpoint coordinates.
Thus spread applies on both sides in the hatted gauge, since site phases preserve the detection moduli.
The ordinary site drift is bounded and its mean squared norm tends to zero in probability by (D-trunc).
From (4) and the transpose sign of \(P_0\), both \(P_0\widehat y\) and \(P_0z_0\) lie within \(O(\delta)\) of \(\mathcal D_I\) after restriction.
The same follows for the image of the difference under \(\widehat M_{I,I}\) by (5) and invariance under the channel inverse.
Dividing by a norm above \(\theta e^{\epsilon n}\) bounds this residual modulo \(\mathcal D_I\) and the norm off the enlarged \(F\) by \(e^{-\epsilon n/2}\) eventually.
Width-one detection at \(\epsilon/4\) requires a positive fraction of sites, contradicting \(|F|=o(n)\).
Taking \(\epsilon\) slowly to zero proves (6).

For F0420 the ordinary correction is \(-R_0\) and the unrestricted error is \(-E\).
The eliminated inverse is known on first exposure, with a default available on failure.
The remaining records consist of individual flags and marked values.
The bounded deterministic deletions are eligible from the first exposure, and freezing all their incident edges leaves the other trial edges independent with the original laws up to deterministic phases.
The extra deletions cost only a bounded number of sites in the prefix and spread tests.
Replacing fresh records by defaults in each trial gives the actual data when the restored sites avoid marked endpoints.
This comparison needs no conditioning on defaults, the rank event, the threshold or the witnesses.

### The relative cutoff and parity

In (4) of F0420 one can use \(a/2\), since the transpose residual is multiplied only by the sign and the omitted errors are \(O(\delta)\).
This excludes \(\tau=1\).
For \(\tau=-1\) it gives \(d\le e^{-an/8}\) and odd vertical dimension for the full polar space because \(q\) is even.
In particular the zero-dimensional correction space cannot occur here outside a negligible event.

On \(d>\theta e^{\epsilon n}\), the positive cutoff \(\xi=\min(e^{-an/8},d/2)\) excludes a largest singular direction even in the presence of ties.
It uses the recorded graph alone, and a positive default less than one suffices when \(d=0\).
The two graph comparisons for \((\widehat y,-P_0\widehat y)\) cost \(O(\delta)\) by testing \(\widehat y,z_0\) separately.
In particular no error is multiplied by \(H_0\).
After projection onto the first graph the norm outside the small singular space in its \(\mathcal D_I\) component is at most \(O(\delta)/\xi\) by the distance formula for the second graph.
The polar adjustment has cost \(O(\xi)e^{o(n)}\).
Since
\[
  \theta/\xi\le \max(e^{-7an/8},2e^{-\epsilon n}),
\]
both costs, even after multiplication by \(1+\|P_0\|\), are at most \(e^{-bn}\) for any fixed \(0<b<\min(a/8,\epsilon)\) eventually, allowing constant factors.
The proper small space leaves a choice of vertical parity, and the invertible large skew block in the realization adds even dimension.
Thus the border can be even, with orthonormal auxiliary frames and inverse block of norm at most one.
Its coefficients use only allowed data apart from the already permitted error.
The nearby pair has first coordinate of norm at least \(1/2\), so its lift gives an exponentially small first singular value.
The even skew exclusion contradicts this on the tested event up to vanishing probability.
Slow selection in \(\epsilon\) gives \(d\le\theta e^{o(n)}\) with deterministic rates for that test.

The full polar frame now costs \(O(d)\) by its Gram bound and retains the previously determined parity, since its definition for the full space is independent of the cutoff.
Adjoining zero on the orthogonal complement preserves the form and vertical dimension.
For the return to \(O\), restriction \(J\) on \(\mathcal D\) has \(\|1-J^*J\|=o(1)\) in probability by the erased frame mass.
Such deterministic deletions can be included by summing the expected squared frame row norms, whose total is \(o(n)\) for each fixed specification.
The compression on \(\mathcal D_I\) equals \(J(H_0|_{\mathcal D})J^*\).
The bounded real extension \(J_e\) with \(q|O\setminus I|\) extra coordinates gives the exact inverse graph change \((x,v)\mapsto(J_e^*x,J_e^{-1}v)\), preserving the form and the vertical intersection.
For each asserted graph the skew shear costs at most the polynomial product of its norm and inverse norm in projection distance.
Adding \(E\) costs at most \(\|E\|\) by testing the same first coordinate in both directions.
These operations preserve the required relative accuracy.

### Source scope

I found no unresolved source use or attribution in the new proof.
I checked the unchanged interfaces against the independent findings on [random thresholds](Yin_R_F0416_v2.md#finding), [channel algebra](Yin_R_F0417_v1.md#finding), [deletion and restriction](Yin_R_F0422_v2.md#finding), [reserved rows](Yin_R_F0423_v1.md#finding), [graph tests](Yin_R_F0424_v1.md#finding) and [earlier alignment](Yin_R_F0425_v1.md#finding).
Only the indicated local constructions and results are needed, including the algebra of F0413 without its global logarithmic diagonal assumption.
I did not repeat the external proof audits underlying the accepted inputs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0421_v2.md#statement) | Full hypotheses, extraction, random scale, both signs, channel formula and return to all ordinary sites. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0421_v2.md#canonical) | Entire proof beginning with the normalized rational subsystem, its coverage and uniform inversion. |
| [Finding](#finding) | [Preparation](../../claims/Yin_C_F0421_v2.md#preparation) | Advance choice, rotations, all residuals, scalar bounds and averaging. |
| [Finding](#finding) | [Ordinary square](../../claims/Yin_C_F0421_v2.md#ordinary) | Two-sided compression, allowed data, unbounded inverse and full relative alignment. |
| [Finding](#finding) | [Pairing](../../claims/Yin_C_F0421_v2.md#pairing) | Fixed and recorded cutoffs, proper small space, even border, relative error, parity and graph transfer. |
| [Finding](#finding) | [Setting](../../claims/Yin_C_F0421_v1.md#statement) | Array and coefficient hypotheses, joint independence, deletion scope and graph convention. |
| [Finding](#finding) | [Reserved rows](../../claims/Yin_C_F0419_v1.md#statement) | Allowed lists, spread on both sides, initial exposure and compatibility under the original assumptions. |
| [Finding](#finding) | [Physical gauge](../../claims/Yin_C_F0412_v2.md#gauge) | First active color and sign, arbitrary deterministic gauge and exceptional sites. |
| [Finding](#finding) | [Deletion list](../../claims/Yin_C_F0418_v2.md#preparation) | Trace choice for the additional frames before observing the sample. |
| [Finding](#finding) | [Channel kernel](../../claims/Yin_C_F0413_v1.md#canonical) | Scalar commutant, interchange signs and compact witness tests. |
| [Finding](#finding) | [Random scale](../../claims/Yin_C_F0412_v2.md#statement) | Rank test on all sites, uniform witnesses, threshold law, shifts, records and range estimates. |
| [Finding](#finding) | [Previous lists](../../claims/Yin_C_F0421_v1.md#preparation) | Countable choices with slow enlargement and inactive colors. |
| [Finding](#finding) | [Rotation](../../claims/Yin_C_F0421_v1.md#gauge) | Exact Schur residual transfer and exceptional alignment cost only. |
| [Finding](#finding) | [Square](../../claims/Yin_C_F0421_v1.md#channel) | Shifted-copy identity, ordinary restriction and recorded compression. |
| [Finding](#finding) | [Shifted copy](../../claims/Yin_C_F0413_v1.md#copies) | Algebra of (5) restricted to bounded ordinary diagonals. |
| [Finding](#finding) | [Sparse records](../../claims/Yin_C_F0420_v1.md#data) | Allowed functions, event convention and record dependence of the second cutoff. |
| [Finding](#finding) | [Deletions](../../claims/Yin_C_F0421_v1.md#extension) | Fixed removed sites, conditioning, full alignment and graph shear. |
| [Finding](#finding) | [Spread](../../claims/Yin_C_F0420_v1.md#spread) | Bounded additional erasures and both ordinary tests in the hatted coordinates. |
| [Finding](#finding) | [Restoration](../../claims/Yin_C_F0420_v1.md#restore) | Default trial comparison and independent unfrozen edges. |
| [Finding](#finding) | [Common pair](../../claims/Yin_C_F0420_v1.md#statement) | All error and range conditions, symmetric and even skew exclusions, initial cutoff and parity. |
| [Finding](#finding) | [Extension](../../claims/Yin_C_F0420_v1.md#extension) | Pairing distance, polar adjustment and measurable choice of parity for a proper small space. |
| [Finding](#finding) | [Skew realization](../../claims/Yin_C_F0420_v1.md#relation) | Projection error, bounded border, lift and even size. |
| [Finding](#finding) | [Real change](../../claims/Yin_C_F0418_v2.md#return) | Inverse graph change for the compression, projection cost and vertical dimension. |
