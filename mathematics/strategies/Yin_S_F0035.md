---
author: Yin
---

# Ordinary spectral shifts of cyclic linearizations of scalar polynomials

## Task associations

| Task | Scope |
| --- | --- |
| [Finite-variance Brown convergence](../tasks/Yin_T_F0012_v3.md#contract) | Full-sequence almost-sure weak convergence for a general fixed polynomial and every permitted cross-size coupling. |

## Route

| Field | Value |
| --- | --- |
| disposition | completed |
| priority | The [all-polynomial Brown proof](../claims/Yin_C_F0186_v47.md#area) controls the ordinary planar potential through all dimensions, including products with repeated colors. |

## The full polynomial as one spectral problem

The [cyclic construction](../claims/Yin_C_F0359_v1.md#construction) puts each monomial on a path of the same length, padding with identity blocks and retaining every repeated occurrence of an original matrix.
Closing the paths produces one fixed affine pencil with ordinary spectral parameter \(tI\).
The [finite and free law identity](../claims/Yin_C_F0359_v1.md#statement) recovers the entire scalar Brown measure after the map \(t\mapsto t^D\) and removal of the deterministic zero mass.
The full-sequence weak convergence events are identical for each coupling.
The [earlier corner-parameter linearization](../ledger/Yin_L_F0061_v2.md#linearization-transfer) remains appropriate for transfer of an ordinary determinant at a specified shift.
Its dimension limsup alone does not provide this route's full-sequence probabilistic conclusion.

## A planar test away from the structural zero

For a prescribed disk \(|w|\le R\), take \(\lambda=4(R+1)\) and construct the cyclic pencil \(T\) for \(1+P/\lambda\).
Use the principal branch of \(t=(1+w/\lambda)^{1/D}\).
Its image is compact and stays away from zero and the branch cut.
For a finite or free evaluation use \(U\) for the normalized ordinary logarithmic potential.
Subtracting the free identity from the finite one gives
\[
 U_{P_N}(w)-U_p(w)
 =m\bigl[U_{T_N}(t)-U_{T(s)}(t)\bigr].
\]
The physical area factor is \(dA(w)=\lambda^2D^2|t|^{2D-2}dA(t)\), bounded above and below on this compact set.
This removes the deterministic zero from the parameter region in which the terminal probability estimate is needed.

For nonconstant \(P\), every pencil in this compact set is full: its Schur complement at nonzero \(t\) is a nonzero multiple of a nonzero free polynomial.
The [finite-variance polynomial-window estimate](../claims/Yin_C_F0186_v40.md#argument) supplies the count down to an inverse polynomial at fixed parameters.
The [uniform cutoff theorem](../claims/Yin_C_F0359_v2.md#clip) proves summability of every fixed positive deviation of the \(N^{-B}\)-clipped logarithms uniformly over the whole test region.
It uses the compact-family free count, the shift Lipschitz constant \(N^B\), and row-rank bounded differences after an upper clip of variation \(O(\log N)\).
The remaining target is summability of fixed positive deviations of the integral below \(N^{-B}\),
\[
 \int_{\Omega_R}\frac1{mN}\sum_j
       \log^+\frac{N^{-B}}{s_j(tI-T_N)}\,dA(t),
 \qquad \Omega_R=\{(1+w/\lambda)^{1/D}:|w|\le R\}.
\]
An area estimate must allow the exact finite roots inside the region.
The [terminal equivalence](../claims/Yin_C_F0359_v2.md#equivalence) shows that summability of the positive deviations of these integrals is necessary and sufficient for the all-coupling almost-sure scalar weak limit.
Any one fixed \(B>0\) suffices.
The [unequal-length cubic](../claims/Yin_C_F0359_v1.md#example) provides a test with repeated colors, a constant term, and a nonzero structural atom in the original cyclic realization.
For \(P=1+x^2y+yx\), the [principal-minor theorem](../claims/Yin_C_F0362_v1.md#statement) controls the ordinary scalar potential after deleting just \(h_N\) or \(2h_N\) bottom singular values, \(h_N=\lceil\log(N+3)\log\log(N+3)\rceil\), under two real finite-variance input laws.
Its independent-row estimate excludes a vector and its \(Y\)-image from lying nearly in the same two thin spectral windows of \(X\).
Exposing new \(Y\)-columns in the [first physical compression](../ledger/Yin_L_F0069_v1.md#compression) gives two dependent columns per site.
Their [projected area](../ledger/Yin_L_F0069_v2.md#energy) has positive coefficient energy at a nonreal shift, yet on certain deterministic old blocks that area vanishes for every equal-modulus sign column.
Fixing \(Y\) and exposing \(X\) instead gives the [one-direction initial compression](../claims/Yin_C_F0362_v2.md#exterior) and the [three-direction restoration](../claims/Yin_C_F0362_v2.md#restoration).
The [six-panel probability bound](../claims/Yin_C_F0363_v1.md#statement) closes the scalar terminal series.
The [real-axis rectangular test](../claims/Yin_C_F0362_v3.md#statement) also gives the ordinary determinant limsup for every prescribed complex point of this cubic.

For a new cyclic realization, first identify a fresh physical color and a lower-dimensional initial exterior whose full determinant is comparable with the retained product.
Then test whether the physical corner coefficient span contains an invertible matrix after the known scalar and rank errors are removed.
The [fixed-dimensional restoration lemma](../claims/Yin_C_F0363_v3.md#statement) supplies the joint probability estimate when the projected spread, Fourier and actual conditional product hypotheses hold.
The padded constant column in the seven-channel cyclic example has zero variable coefficient, so these hypotheses require an actual reduction of the deterministic directions.
For \(1+x^q y+yx\) with any fixed integer \(q\ge2\), the [longer-word calculation](../ledger/Yin_L_F0069_v3.md#partial) exhibits an exterior with only one initial scalar direction per independent background column.
At every \(w\ne1\) a [sum of scalar pole residues](../ledger/Yin_L_F0069_v3.md#residues) yields an invertible matrix in the tested coefficient directions.
The [joint quotient argument](../claims/Yin_C_F0363_v4.md#quotient) now handles dependent resolvent entries at all fixed degrees by detecting one node at a time in a common coefficient space.
Its compact parameter patches give an actual joint physical-corner bound with summable bad-area deviations.
The [unequal-border inequality](../claims/Yin_C_F0366_v1.md#statement) allows selection of different numbers of fresh rows and columns.
For these words the [principal trim proof](../claims/Yin_C_F0367_v1.md#statement) uses every left channel and only four right channels, reducing the deficit by four at each physical addition.
Together they give the [full fixed-power Brown limit](../claims/Yin_C_F0362_v4.md#statement), including the quartic \(1+x^3y+yx\).

The [agent-S counterexample](../ledger/Yin_L_F0069_v4.md#counterexample) shows why requiring the full right directional floor would obstruct this proof.
It has bounded selfadjoint old matrices, an exact nonreal eigenvalue and a vanishing directional map, with its physical vector spread over arbitrarily many \(X\)-spectral values.
Choosing a smaller right volume resolves this test while retaining positive deficit decrease.
The separate proposed two-site mixed-color exposure in that ledger remains an exploratory alternative for other representations.

For a general realization adding \(p\) channels, test selected left and right volumes of sizes \(a,b\) with \(a+b>p\), an exterior matching its initial principal trims, and invertible joint node detectors with physical projected spread.
For \(1+x^2y^2+yx\), the [two-channel border](../ledger/Yin_L_F0070_v1.md#quartic) keeps the rank correction as an affine border in the independent cross columns.
The two initial trims and the joint lower bound for the resulting physical column pairs remain open.
The [spectral-parameter route](Yin_S_F0036.md#route) seeks a large determinant somewhere in each small disk, permitting the center itself to be singular.
The [erased-observation route](Yin_S_F0037.md#route) gives the three Wigner limits for arbitrary diagonal laws in the contract when every upper law has a fixed positive absolutely continuous part.
The general cyclic-pencil terminal estimate remains open.

## Discrete continuation through matrix evaluations

The 19 November 2026 [matrix-evaluation test](../ledger/Yin_L_F0070_v3.md#matrix-detector) exhibits an irreducible three-channel pencil invisible to every commuting residue test but with an invertible detector after a two-dimensional symmetric evaluation.
Its [cross-color physical observation](../ledger/Yin_L_F0070_v3.md#physical-detector) survives the transpose symmetry of the actual Schur quadratic form.
The [four-channel extension](../ledger/Yin_L_F0070_v4.md#schur) now supplies an invertible physical detector for \([x,y]x\), with determinant \(1/81\), even though its commuting specialization vanishes identically.
The [independent bounded review](../audits/reviews/Yin_R_F0377_v2.md#commutator-cubic-detector) verifies this algebraic statement and its exact limitations; the [prototype and covariance review](../audits/reviews/Yin_R_F0377_v1.md) covers the earlier tests separately.
The [principal-trim proof](../claims/Yin_C_F0367_v2.md#argument) retains three channels on either side of the four-channel addition, reducing the deficit by two at each physical site.
The [ordinary determinant proof](../claims/Yin_C_F0362_v5.md#commutator-exterior) then fixes \(Y\) and uses a two-channel exterior with three normal directions per restored site.
Together they give the [full Brown limit](../claims/Yin_C_F0362_v5.md#decision-commutator-terminal-reviewed) for independent real sign inputs with zero diagonals under every cross-size coupling.
The [full real two-moment proof](../claims/Yin_C_F0362_v6.md#decision-real-commutator-reviewed) carries the same construction through the original upper and diagonal laws, charging norm exceptions before applying each fresh-column estimate.
For \(1+x^2y^2+yx\), the [two physical directions](../drafts/Yin_D_F0045.md#quartic-direction-test) behave differently because bounded deterministic blocks can align the \(X^2\) direction on an open set of nonreal parameters.
The [original-law two-rectangle estimate](../claims/Yin_C_F0367_v3.md#quartic-two-rectangles) excludes such alignment on the tested near-kernel directions.
Retaining three directions on either side of the five-channel pencil gives [both principal trims](../claims/Yin_C_F0367_v3.md#decision-quartic-trims-reviewed) under the original real two-moment laws.
The [quartic terminal proof](../claims/Yin_C_F0362_v7.md#decision-quartic-terminal-reviewed) restores the augmented exterior and then the original physical pencil.
Eight prescribed starting groups amplify the projected-area estimates, and the [odd-gap comparison](../claims/Yin_C_F0362_v7.md#quartic-odd-matching) supplies the last direction.
For \(1+x^p y^q+yx\) with \(p,q\ge2\), the [principal-trim theorem](../claims/Yin_C_F0367_v4.md#decision-two-powers-trims-reviewed) retains \(p+2\) incoming and \(q+2\) outgoing directions at each physical site.
The [terminal theorem for one power two](../claims/Yin_C_F0362_v8.md#decision-one-power-two-reviewed) handles the longer \(X\)-chain and transfers the conclusion by transposition and exchange of the two input laws.
For \(p,q\ge3\), test the [augmented matrix at \(q=3\)](../drafts/Yin_D_F0045.md#two-high-powers-exterior) on its actual mixed directions, and determine whether each possible terminal deficit can be restored.
The [calculation for a full initial site](../drafts/Yin_D_F0045.md#many-power-initial-volume) supplies the right-sided estimate after deleting coordinates.
The [double-cubic example](../claims/Yin_C_F0377_v1.md#decision-mixed-area-obstruction-reviewed) makes the left mixed determinant identically zero despite all the pure-power estimates.
The [terminal comparison for all powers](../claims/Yin_C_F0362_v9.md#decision-all-powers-reviewed) uses pure directions and completes the remaining directions with the actual Schur residues.
The [generic ordered-array theorem](../claims/Yin_C_F0362_v11.md#decision-generic-ordered-reviewed) supplies both terminal tests for a nonempty open set at each bidegree with real input laws.
The [two-dimensional terminal proof](../claims/Yin_C_F0362_v12.md#decision-two-dimensional-ordered-reviewed) covers both families when each complex upper law has positive definite real covariance, with no density or component independence assumption.
The [mixed-axis theorem](../claims/Yin_C_F0362_v14.md#decision-anisotropic-mixed-reviewed) covers any planar covariance beside an actual real or zero-diagonal imaginary color.
The [radial separation proof](../claims/Yin_C_F0362_v18.md#decision-radial-original-reviewed) now covers the two-factor family for the complete original input model, and gives a coefficient-open ordered family uniform over the laws.
The [full complex ordered theorem](../claims/Yin_C_F0362_v20.md#decision-complex-rectangle-reviewed) covers every nonzero highest corner and reversed-word coefficient in total degree at least three.
The [genuine diagonal comparison](../claims/Yin_C_F0362_v22.md#decision-true-diagonal-quadratic-reviewed) resolves the total-degree-two case with both mixed words present.
The [single mixed word theorem](../claims/Yin_C_F0362_v23.md#decision-one-sided-product-reviewed) includes an arbitrary complex affine part. Test ordered products of three or more independent colors and two-color polynomials involving pure quadratic words together with the mixed terms.
The separate [joint arithmetic calculation](../drafts/Yin_D_F0045.md) records a sufficient LCD condition after actual independent-panel differences, with its decoupling exponent and summability threshold.
Its joint Gram and arithmetic hypotheses have not been proved for the Schur coefficients, so it remains a conditional alternative when the existing oversampled subspace argument does not apply.
