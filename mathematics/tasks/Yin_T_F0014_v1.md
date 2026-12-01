---
author: Yin
---

# Dimension-limsup determinants of scalar-valued Wigner polynomials

The [prescribed-point theorem](../claims/Yin_C_F0385_v15.md#scalar) proves the ordinary limsup for every fixed scalar polynomial and every prescribed complex point under each allowed coupling.
The [independent completion review](../audits/reviews/Yin_R_F0389_v15.md#all-affine-scalar-contracts) includes constants, the point \(P(0)\) and the original normalization.
The [independent inspection after completion](../audits/reviews/Yin_R_F0389_v16.md#completed-determinant-chain) verified the full chain and identified the precise source for the free-field evaluation in the scalar proof.

## Contract

### Input model and main question

Use exactly the fixed-law finite-second-moment Wigner and free semicircular model in [the matrix-pencil Task](Yin_T_F0013_v1.md#input-model), including real or complex off-diagonal laws, independent diagonal laws, independence within each size and arbitrary cross-size coupling.
Fix an arbitrary scalar-coefficient polynomial \(P\in\mathbb C\langle x_1,\ldots,x_d\rangle\) in selfadjoint indeterminates and an arbitrary deterministic \(z\in\mathbb C\).
The polynomial need not be selfadjoint, and its degree and coefficients do not vary with \(N\).
Does
\[
 \limsup_{N\to\infty}\frac1N\log|\det(P(W^{(N)})-zI_N)|
 =\log\Delta_\tau(P(s)-z)
 \quad\text{almost surely}
 \tag{Scalar-limsup}
\]
hold for every fixed model, polynomial, parameter and allowed coupling?
Equivalently, is \(\limsup_N|\det(P(W^{(N)})-zI_N)|^{1/N}=\Delta_\tau(P(s)-z)\) almost surely?
The ordinary determinant includes every zero singular value, with \(\log0=-\infty\).
The event may depend on the fixed polynomial and parameter; simultaneous validity for all complex parameters on one event is not required.
The formulation at \(z=0\) for all scalar polynomials is equivalent by replacing \(P\) by \(P-z\).
Constants and the exceptional value \(z=P(0)\) are included.

### Relationship to the matrix and Brown objectives

The [matrix-pencil question](Yin_T_F0013_v1.md#contract) is sufficient for this Task by the [exact finite and free determinant identities](../ledger/Yin_L_F0061_v2.md#linearization-transfer).
The auxiliary dimension is fixed, and the normalization changes from \(1/(mN)\) to \(1/N\) by multiplication by \(m\).
The linearization parameter is a corner coefficient, not the ordinary spectral parameter of the full auxiliary matrix.
A proof only for monic pencils gives the direct normalized reduction away from \(z=P(0)\), leaving that fixed exceptional parameter outside this Task's complete scope.
No converse reduction to every matrix-coefficient pencil is assumed.

The [F0012 contract](Yin_T_F0012_v3.md#contract) remains the distinct full-sequence almost-sure weak Brown-measure problem.
Correct pointwise determinant upper limits do not by themselves establish that spectral conclusion, as the [alternating-shift example](../ledger/Yin_L_F0061_v2.md#brown-nonimplication) demonstrates.
An appropriate full-sequence logarithmic or planar-defect estimate is an additional step when using determinant work toward F0012.

### Completion criteria and existing evidence

Resolve (Scalar-limsup) by a complete proof or a rigorous counterexample and obtain applicable review against the exact contract.
A counterexample must identify fixed entry laws, a fixed polynomial and parameter, an allowed coupling, and a positive-probability failure of the equality.
An upper bound alone, an almost-every-parameter assertion omitting exceptional fixed values, or a restricted polynomial or entry-law class is partial progress rather than completion.
Full-sequence convergence and expectation convergence of unregularized logarithms are not part of this primary contract.
The [real commutator and discrete-logarithm obstructions](../ledger/Yin_L_F0061_v1.md#real-affine-obstruction) explain that distinction without refuting the present upper-limit question.

The [GUE pencil result](../claims/Yin_C_F0186_v3.md#statement) supplies the GUE case through linearization.
The [finite-variance controls and cyclic spectral subclasses](../claims/Yin_C_F0186_v4.md#statement) retain their exact distinction between weak spectral convergence and determinant convergence.
The [conditional complex symmetric polynomial classes](../claims/Yin_C_F0186_v6.md#statement) give stronger fixed-parameter logarithmic convergence for their underlying displayed polynomials; their arbitrary outer polynomial images are asserted there only at the Brown-measure level.
No broader determinant conclusion is imported from those spectral results.

The [reviewed symmetric-carrier and polynomial-closure theorem](../claims/Yin_C_F0186_v7.md#decision-symmetric-carrier-reviewed) now proves fixed-parameter full logarithmic limits for its wider real-input carrier class and every fixed outer polynomial.
It also treats finite ordered products of those outputs at zero, allowing dependence and noncommutation between factors.
The [reviewed marginal criterion](../claims/Yin_C_F0190_v1.md#decision-coupling-criteria-reviewed) identifies the exact remaining probability obligation for this Task's arbitrary-coupling upper limit; it does not establish that obligation for general polynomials.

The [reviewed nonsymmetric-carrier theorem](../claims/Yin_C_F0186_v10.md#decision-nonsymmetric-carrier-reviewed) removes every reversal-symmetry restriction from its real-input conditional-factor certificate.
It proves fixed-parameter logarithmic convergence in probability and the required almost-sure upper-limit equality for that class, its two-sided forms, outer polynomials and zero-shift ordered products.
In particular, arbitrary finite ordered products of distinct independent real Wigner inputs are covered at every fixed parameter, including zero.
Arbitrary scalar polynomials and the full complex-input model remain outside that theorem.

For three distinct independent real inputs, the [reviewed product theorem C186v23](../claims/Yin_C_F0186_v23.md#decision-three-real-product-reviewed) strengthens that product conclusion to a full-sequence almost-sure logarithmic limit at each fixed nonreal parameter and at zero, with independent whole-chain review.
The earlier all-parameter limsup result retains its scope; this strengthening supplies no new assertion for arbitrary scalar polynomials or complex input laws.

The [adopted two-class theorem C186v24](../claims/Yin_C_F0186_v24.md#decision-two-real-classes-reviewed) now treats every fresh real additive input plus an arbitrary independent scalar polynomial and every fixed ordered product of independent real Wigner inputs.
It gives arbitrary-power least-value floors, finite-target full-sequence almost-sure logarithms at every fixed complex parameter and one-event Brown convergence under arbitrary cross-size coupling.
Its [independent whole-proof and correction finding](../audits/reviews/Yin_R_F0190_v23.md#two-real-classes-repaired-whole-proof) covers the complete chain, including the explicit additional low-matching exceptional event.
These real-input subclasses do not resolve the general contract; the earlier all-parameter ordered-product limsup conclusion is strengthened rather than newly obtained.

The [reviewed complex affine and carrier theorem](../claims/Yin_C_F0186_v11.md#decision-complex-affine-carrier-reviewed) now proves the required upper-limit equality for every scalar affine polynomial under the full complex finite-variance model, including its exact purely imaginary parity branch.
It also proves the equality for every polynomial in one Hermitian variable or the specified real linear combination, and extends the carrier certificate to arbitrary complex backgrounds when every actually exposed input is not purely imaginary.
The two-sided, outer-polynomial and zero-shift ordered-product conclusions retain their exact scopes there.
The [reviewed carrier extension](../claims/Yin_C_F0186_v12.md#decision-carrier-extension-reviewed) also covers tuples whose inputs each have a fixed real-symmetric or purely imaginary zero-diagonal transpose sign, with even-dimensional probability convergence and the required full-sequence upper limit.
With arbitrary complex backgrounds, it enlarges the eligible exposures to include positive diagonal variance and gives all-dimension probability convergence.
Its exact two-sided, outer-polynomial and ordered zero-shift product closures are retained there.
Arbitrary noncommutative polynomials and purely imaginary zero-diagonal exposures with general complex backgrounds remain outside these two sufficient conditions.

The [reviewed GOE theorem](../claims/Yin_C_F0186_v9.md#decision-goe-parity-reviewed) now proves this upper-limit equality for every fixed scalar polynomial and parameter in the real Gaussian submodel, including \(z=P(0)\).
The logarithms converge along all even dimensions, and the theorem's odd-witness criterion identifies exactly when the finite-target limit holds through every dimension.
This Gaussian submodel does not resolve the arbitrary finite-variance contract.

The [reviewed positive-covariance additive theorem](../claims/Yin_C_F0186_v15.md#decision-positive-covariance-additive-reviewed) gives full-sequence fixed-parameter logarithmic limits for its exposed additive combinations with arbitrary independent polynomial backgrounds and every outer polynomial.
Its strict weighted second-moment criterion, common-phase-line boundary and constant-polynomial cases are explicit; general polynomials without that exposure remain unresolved here.

The [reviewed recursive-carrier theorem](../claims/Yin_C_F0186_v16.md#decision-recursive-carrier-reviewed) further gives full-sequence logarithmic limits at every fixed parameter for its finite certified nodes and their outer polynomials, including the exact constant and zero branches.
It also gives the zero-shift logarithmic limit for finite ordered products of the declared nonzero polynomial factors, allowing dependence and noncommutation between factors.
The certificate retains its exact fresh-exposure and symmetric-seed restrictions; general shifted products without a node certificate and arbitrary scalar polynomials remain unresolved.

The [reviewed two-channel diagonal extension](../claims/Yin_C_F0186_v18.md#decision-finite-diagonal-two-channel-reviewed) also proves this Task's equality for the fixed quadratic polynomial \(P(x,y):=(x+\sqrt2y)(x+y)-1\) at zero, with two arbitrary fixed bounded real off-diagonal laws and fixed centered real diagonal laws having finite second moment.
Its normalized logarithm converges in probability along all dimensions, and its almost-sure limsup equals the finite free logarithm under every cross-size coupling.
The exact finite and free block identities account for the auxiliary normalization factor of two.
This fixed polynomial and parameter do not resolve the original arbitrary-polynomial, arbitrary-parameter and finite-second-moment contract.

The [reviewed real-parameter theorem](../claims/Yin_C_F0186_v19.md#decision-real-parameter-two-channel-reviewed) extends the quadratic conclusion to every fixed real \(\alpha\ne1\) and
\[
 -\frac{(c_\alpha-1-\alpha)^2}{c_\alpha}<t<
 \frac{(c_\alpha+1+\alpha)^2}{c_\alpha},
 \qquad c_\alpha:=\sqrt{2(1+\alpha^2)},
\]
for \((x+\alpha y)(x+y)-t\), under bounded real off-diagonal laws and finite-second-moment diagonals.
It proves the full-sequence probability logarithmic limit and arbitrary-coupling almost-sure limsup throughout that interval, with the exponent-five floor restricted to \(t\ne0\).
The zero parameter uses the existing affine-product result; endpoints and nonreal parameters remain outside this new theorem.

The [reviewed finite-variance two-channel theorem](../claims/Yin_C_F0186_v20.md#decision-finite-variance-two-channel-reviewed) now permits arbitrary fixed real finite-second-moment off-diagonal and diagonal laws for the fixed polynomial \(P(x,y)=(x+\sqrt2y)(x+y)-1\) at zero.
It proves a \(cN^{-6}\) least-value floor, the all-dimension probability logarithmic limit and the every-coupling almost-sure limsup, with [independent whole-chain review](../audits/reviews/Yin_R_F0190_v19.md#finite-variance-two-channel-whole-chain).
Its tail extension and the preceding bounded-law real-parameter extension have different scopes and do not jointly establish an unrestricted finite-variance parameter theorem.
Arbitrary polynomials, parameters and complex input laws remain subject to the original contract.

The [reviewed three-channel probability floor](../claims/Yin_C_F0194_v16.md#decision-three-channel-sixth-bridge-reviewed) proves an \(aN^{-17/2}\) least-singular-value bound in probability for \(P(C,D)=(C+\sqrt2D)(C+D)C-2C-\sqrt2D\) at zero, under arbitrary fixed real finite-second-moment input laws.
Its exact pencil-to-cubic inverse transfer and original-law probability argument have [independent whole-proof review](../audits/reviews/Yin_R_F0200_v16.md#sixth-original-row-whole-proof).
The [reviewed complete three-channel assembly](../claims/Yin_C_F0186_v21.md#decision-finite-variance-three-channel-reviewed) now combines the floor with the [adopted middle estimate](../claims/Yin_C_F0187_v25.md#decision-three-channel-middle-reviewed) to prove a finite free logarithm, all-dimension logarithmic convergence in probability and the required every-coupling almost-sure limsup for this ordered cubic at zero.
Its [independent whole-proof review](../audits/reviews/Yin_R_F0190_v20.md#finite-variance-three-channel-whole-proof) checks the finite/free identities and normalization factor three.
This includes the exceptional parameter \(P(0)=0\); arbitrary polynomials, other parameters and complex inputs remain outside the result, so the full Task is unchanged.

The [adopted positive-frame spectral-point pencil theorem](../claims/Yin_C_F0186_v22.md#decision-positive-frame-spectral-point-assembly-reviewed) supplies a further conditional linearization interface only when the actual chosen pencil has real symmetric size-three coefficients, positive complex-direction frame, original real inputs and zero in its free spectral support.
Its [exact scalar-application boundary](../claims/Yin_C_F0186_v22.md#scope-and-provenance) supplies neither such a certificate for an arbitrary scalar polynomial nor a least-value transfer from a determinant identity alone.
The [adopted two-mode and free-gap assembly C194v27](../claims/Yin_C_F0194_v27.md#decision-two-mode-free-gap-reviewed), with [independent whole-proof review](../audits/reviews/Yin_R_F0200_v30.md#two-mode-free-gap-whole-proof), removes the spectral-position restriction for that real symmetric size-three positive-frame coefficient class.
Its application to a scalar polynomial still requires an actual linearization satisfying every remaining hypothesis and the exact finite/free determinant normalization.
It supplies no such certificate for arbitrary polynomials, no general complex-input extension, and no automatic floor transfer or Brown conclusion.

The [square domination theorem](../claims/Yin_C_F0186_v34.md#scalar-domination) proves the upper-limit equality on the real axis for \(P=H+i(B^*B+\sum_j R_j^*R_j)\), where \(H=H^*\), the \(R_j\) are arbitrary polynomials and \(B\) is a nonzero scalar affine polynomial.
Inputs may recur in all factors.
The [spectral-point example](../claims/Yin_C_F0186_v34.md#zero-frame-example) has a finite free logarithm at zero and may have identically singular odd-dimensional evaluations.
The [mean-potential theorem](../claims/Yin_C_F0348_v1.md#decision-polar-envelope-reviewed) gives the upper-limit equality for every polynomial at each fixed shift outside a deterministic polar set in the unbounded component of the complement of its Brown support.
When the mean eigenvalue measures approach the Brown measure along a subsequence, this conclusion covers the whole plane outside a polar set.

## Scalar transfer and winding

The [affine Schur realization](../claims/Yin_C_F0350_v1.md#affine-lift) preserves the static observation certificate, with full normalized determinant transfer at each shift satisfying its hypotheses.
The [winding obstruction](../claims/Yin_C_F0349_v2.md#decision-all-shift-winding-reviewed) excludes a universal multiplicity-one dissipative realization for \(xy+2yx-z\) at every prescribed \(z\) on Hermitian tuples, with the stated regular auxiliary factor.
The [free elliptic linearization result](../claims/Yin_C_F0186_v37.md#scalar-application) gives full-sequence convergence when \(P(X)-zI\) is invertible on every finite Hermitian tuple.
Under third absolute off-diagonal moments the [polynomial cutoff result](../claims/Yin_C_F0195_v2.md#scalar-shifts) is uniform on compact sets including \(P(0)\).
For real fourth-moment \(xy+2yx\), the [moving-shift theorem](../claims/Yin_C_F0351_v3.md#decision-moving-shifts-reviewed) and its [atomic extension](../claims/Yin_C_F0351_v4.md#decision-fine-atoms-reviewed) give full-sequence ordinary logarithmic limits at every prescribed nonreal shift under their respective component hypotheses.

The [finite-variance determinant theorem](../claims/Yin_C_F0186_v40.md#scalar) proves the ordinary dimension-limsup equality for every scalar polynomial and each prescribed shift, including \(z=P(0)\), under the raw-law translation modulus (T).
Both finite and free scalar logarithms equal the logarithms for the matrix word-chain multiplied by the same auxiliary dimension.
The [scalar word-chain proof](../claims/Yin_C_F0195_v4.md#statement) also gives the required intermediate scales using free Fisher information for the scalar polynomial.
In both arguments the remaining obligation for the broader contract without (T) concerns the singular logarithms below a polynomial cutoff.
The [product-measure tube theorem](../claims/Yin_C_F0186_v43.md#application) removes (T) for its power-concentrated, bounded planar-density and skew classes.
The [quantile-grid estimate](../claims/Yin_C_F0368_v1.md#statement) handles independent coordinates with faster-than-inverse-log-power concentration even when every positive power interval estimate fails.
Both give the ordinary determinant limsup at every prescribed \(z\), including \(P(0)\), by using the good even dimensions.
The [positive-component theorem](../claims/Yin_C_F0186_v45.md#limits) gives the same prescribed-shift equality when every upper law has a fixed positive absolutely continuous part and the diagonal laws are arbitrary under the two-moment contract.
For \(z\ne P(0)\) the zero tuple witnesses invertibility, giving an ordinary almost-sure logarithmic limit through all dimensions.

Under the real finite-variance laws, the [scalar elimination applications](../claims/Yin_C_F0353_v2.md#scalar) give the ordinary limsup at every prescribed shift for bipartite quadratics with disjoint color groups and for formulas in which all but one variable occur at most once.
For Rademacher inputs the [all-shift sign theorem](../claims/Yin_C_F0351_v7.md#statement) treats \(xy+\lambda yx\), \(\lambda\in\mathbb R\setminus\{0,-1\}\), and fixed outer polynomials of it, including real roots and \(z=0\).
In each case the deterministic even sizes \(2^j\) give almost-sure convergence under every coupling.
For an arbitrary nonconstant polynomial the [sign-support theorem](../claims/Yin_C_F0354_v1.md#statement) gives actual invertible evaluations, while the ordinary iid probability of a large bottom-logarithm loss remains to be controlled in the general contract.

With original independent sign colors \(X,Y\), a [three-direction word chain](../claims/Yin_C_F0355_v1.md#statement) proves ordinary logarithmic convergence at each prescribed shift for \((1+\lambda)(X^2-Y^2)+(\lambda-1)(XY-YX)\), \(\lambda\in\mathbb R\setminus\{0,-1\}\), and its scalar polynomial images.
The [tridiagonal Schur realization](../claims/Yin_C_F0356_v1.md#examples) also gives ordinary scalar determinant upper limits for its continuants under the stable-energy hypotheses.
The mixed-form results concern every prescribed shift under their sign tests, while the tridiagonal case uses the energy of the specified realization.
For a nonsingular binary tensor with indefinite symmetric part, the [null-line test](../claims/Yin_C_F0355_v2.md#laws) verifies the two sign hypotheses when each of the two null lines contains a nonzero difference of two raw sign words.

For \(P_*=x^2+y^2+xy-yx\), the [two-coordinate restoration](../claims/Yin_C_F0351_v11.md#terminal) and [real-shift argument](../claims/Yin_C_F0357_v1.md#real-restoration) address each prescribed complex shift under the original two real finite-variance Wigner laws, including two independent Rademacher laws.
The [unit triangular determinant identity and bottom-loss comparison](../claims/Yin_C_F0357_v1.md#limits) use the physical trace \(1/N\) for the scalar polynomial and \(1/(3N)\) for its pencil.
The ordinary scalar logarithm converges in probability through all sizes and almost surely along \(2^j\), giving the desired all-size almost-sure limsup under every coupling.
On compact subsets of \(\operatorname{Re}z\le|\operatorname{Im}z|\), the [positive-square comparison](../claims/Yin_C_F0357_v1.md#sector) gives uniform almost-sure convergence through all sizes.
The [binary theorem](../claims/Yin_C_F0351_v12.md#statement) gives this Task's fixed-shift limsup for every nonsymmetric invertible real binary quadratic tensor with nonconstant commuting image, in the real finite-variance input model.
For the rank-one product \((A+2B)(3A+B)\) of the original sign forms, the [noncritical calculation](../claims/Yin_C_F0356_v3.md#example) and the [two critical shifts](../claims/Yin_C_F0356_v4.md#decision-critical-shifts-reviewed) give the ordinary determinant limsup at every prescribed real shift.
For a [polynomial with a free positive symmetrizer](../claims/Yin_C_F0358_v2.md#loss), the remaining ordinary loss at each nonreal parameter comes only from the distances to its exceptional nonreal roots.
For two selfadjoint factors with a positive injective first free factor, the [exact finite compression](../claims/Yin_C_F0358_v3.md#statement) expresses this remaining determinant question on the negative subspace of the finite first factor.
At \(z=i\) the compressed matrix is a corner of a unitary, and the [norm criterion](../claims/Yin_C_F0358_v3.md#sufficient) yields full-sequence convergence away from the real line in its stated range.

The [uniform choice of favorable dimensions](../claims/Yin_C_F0358_v4.md#statement) gives summable probabilities of a loss exceeding \(3/j\) in the normalized compressed determinant at each prescribed nonreal shift outside one polar set.
In the [shared-input example](../claims/Yin_C_F0360_v1.md#statement), two separate input conditions give the ordinary limsup at every prescribed nonreal point, including the free positivity edge when \(X\) is GUE.
The [bounded and atomic first-color cases](../claims/Yin_C_F0361_v1.md#statement) give locally uniform limits on the indicated dimensions, also when the other colors have arbitrary discrete or heavy-tailed two-moment laws.
The [conditional diagonal-shift theorem](../claims/Yin_C_F0360_v2.md#statement) gives full-sequence almost-sure convergence for arbitrary real \(c\) at each prescribed nonreal \(z\) under its partial smoothing hypotheses.
At \(c=2\) the [dilation argument](../claims/Yin_C_F0365_v1.md#statement) obtains the ordinary fixed-\(i\) limsup for an arbitrary first input law with finite second moment, arbitrary third color, and the stated total-variation dilation condition on the middle color.
For arbitrary middle laws the [fixed-point criterion](../claims/Yin_C_F0365_v2.md#fixed) identifies the remaining loss from eigenvalues at distances below every prescribed polynomial scale along favorable dimensions.
For the [specified heavy-tailed first input and sign middle and last inputs](../claims/Yin_C_F0373_v1.md#statement), exact nonreal algebraic eigenvalues are excluded in every dimension.
The conditional anti-concentration estimate at a vector chosen before the middle color still leaves the distances of the actual eigenvalues from \(i\) to be controlled.
The [sparse-sign extension](../claims/Yin_C_F0373_v2.md#decision-frozen-sign-reviewed) controls all unit vectors in the small singular subspace selected with some middle-color signs withheld, with an exponentially small conditional failure probability on a background of probability tending to one.
A small singular vector of the completed matrix can still have a component outside that subspace.
For the full matrix \(M=C-iJ\) in the negative-subspace determinant representation, the [fixed-cluster theorem](../claims/Yin_C_F0373_v3.md#decision-fixed-clusters-reviewed) gives \(\Pr\{s_1(M)\le N^{-3},\ s_{k+1}(M)\ge N^{-1/4}\}\to0\) for each fixed \(k\).
That fixed-cluster bound leaves the microscopic loss on growing clusters uncontrolled.
For this power-law input, the [one-sided restoration of large entries and negative-index estimate](../claims/Yin_C_F0373_v4.md#decision-raw-restoration-depth-reviewed) locate a possible fixed deficit below singular-value scale \(N^{-3}\exp(-N^{1/6-\varepsilon})\) for each fixed \(0<\varepsilon<1/6\).
The difference between the deficit and the remaining normalized loss tends to zero in probability, and almost surely along all dyadic dimensions.
For the same product and each prescribed nonreal shift, the [integer-tail theorem](../claims/Yin_C_F0373_v5.md#decision-thinner-power-tail-reviewed) gives convergence in probability through all sizes and the almost-sure limsup under every coupling if the first entry law satisfies its relative interval bound and has tail at most \(C t^{-3}\log^{-p}(e+t)\) with \(p>0\).
For \(p>1\) the ordinary potentials also converge almost surely along all dyadic dimensions.
For the original pure \(k^{-4}\) masses the [critical recurrence theorem](../claims/Yin_C_F0373_v7.md#decision-critical-recurrence-reviewed) gives the ordinary limsup at each prescribed nonreal point under size-independent sampling or any coupling with trivial size-tail sigma-field.
Under an arbitrary coupling the same event has probability at least \(c_z>0\), uniformly over couplings at the fixed point.
The [simultaneous relabeling argument](../claims/Yin_C_F0373_v8.md#decision-joint-exchangeability-reviewed) gives probability one also for nested leading minors of one infinite Wigner triple and for every coupling admitting the stated jointly exchangeable extension.
For unrestricted couplings the [physical singular-value estimate](../claims/Yin_C_F0373_v9.md#decision-physical-tail-space-reviewed) gives the correct logarithm clipped below at \(e^{-b_N}\) for each \(b_N\to\infty\) with \(b_N=o(\sqrt N)\), in probability and almost surely along the dyadics.
At most \(O_z(\sqrt N)\) physical singular values can lie below a fixed positive constant with the same probability qualifications.
The [sparse-pair estimate](../claims/Yin_C_F0373_v10.md#decision-offsite-count-reviewed) leaves at most \(N^{49/100}\) singular values below \(N^{-1/4}\) and permits every clipping depth \(b_N=o(N^{51/100})\) tending to infinity.
At \(i\) the same proof removes tail edges meeting another tail edge when seeking the ordinary lower bound and retains the actual integer magnitudes on the surviving matching.
The [exact resonant Schur complement](../claims/Yin_C_F0373_v11.md#decision-local-pairs-reviewed) retains the interactions between the remaining pairs.
The [single-edge and square-dimension calculation](../claims/Yin_C_F0373_v12.md#decision-square-phase-reviewed) identifies a real root of the limiting pulse polynomial and a sufficient condition on the actual root measures before successive integer draws; this condition remains unverified for the original ensemble.
After setting the entries in shrinking bands around these finitely many real resonances to zero, the [deterministic band-deletion theorem](../claims/Yin_C_F0373_v13.md#decision-resonant-bands-reviewed) gives the ordinary limit in probability through all dimensions and almost surely along \(N=2^j\) under every coupling.
The expected deletion count is \(o(\sqrt N)\); the estimates below account for the original integers on those bands.
The [single-edge cubic](../claims/Yin_C_F0380_v1.md#decision-pulse-certificate-reviewed) has exactly two reflected simple real resonances at \(i\).
The [square-size comparison](../claims/Yin_C_F0373_v15.md#decision-macroscopic-nonband-reviewed) controls one further band draw after a macroscopic nonband history and a polynomial band prefix.
The [shell reduction](../claims/Yin_C_F0373_v16.md#decision-polylog-shells-reviewed) leaves at most \(C\log^{20}(N+3)\) scalar dimensions in an exact ordinary determinant. A lower bound for its logarithm on the \(N\) scale along a favorable deterministic subsequence would suffice at \(i\).
At every fixed point off both coordinate axes, the [original pure-tail product](../claims/Yin_C_F0380_v2.md#decision-off-axis-reviewed) has full-sequence convergence in probability, almost-sure convergence along all dyadics, and the prescribed ordinary limsup under every coupling.
The [general pulse criterion](../claims/Yin_C_F0380_v3.md#decision-odd-factor-reviewed) treats other positive free first factors with several critical or bounded colors, including odd selfadjoint second factors at off-axis centers.
For arbitrary real selfadjoint second factors, the [exact pulse set](../claims/Yin_C_F0380_v5.md#decision-curve-reviewed) lies on a real algebraic curve in the nonreal spectral plane and is decidable for real algebraic data.
For any scalar polynomial with complex coefficients and the stated real critical-or-bounded inputs, the [free resolvent theorem](../claims/Yin_C_F0380_v8.md#decision-free-resolvent-reviewed) gives the ordinary comparison at every prescribed free resolvent point passing the pulse test.
On the unbounded component of the free resolvent set a single nonzero bivariate polynomial contains every pulse exception in its zero set.
The [complex-input theorem](../claims/Yin_C_F0380_v9.md#decision-complex-radii-reviewed) gives the same exterior conclusion and almost-sure convergence along every dyadic size for bounded complex upper laws and for the stated critical conditional radii.
On the original conditional-small background at \(i\), the [three-sign test](../claims/Yin_C_F0380_v4.md#decision-transverse-reviewed) bounds by one quarter the conditional probability that a given simple raw root belongs to the specified horizontal strip.
The [whole-dyadic comparison](../claims/Yin_C_F0380_v6.md#decision-all-dyadic-reviewed) gives almost-sure convergence along every dyadic size for the general critical-color product at each nonresonant nonreal point.
At \(i\), the [matching of original signs](../claims/Yin_C_F0373_v17.md#decision-matching-signs-reviewed) controls all the prescribed bounded-amplitude restores with a single separated and transverse lowest direction.
The [fixed-cluster comparison](../claims/Yin_C_F0373_v18.md#decision-cluster-contour-reviewed) allows several low directions when their compressed entry perturbation satisfies its contour test and the next singular value exceeds the stated inverse-size scale.
The [tight physical count](../claims/Yin_C_F0373_v19.md#decision-tight-count-reviewed) and a [fresh matching of actual middle-color signs](../claims/Yin_C_F0373_v20.md#decision-true-imaginary-reviewed) give the ordinary determinant at \(i\) for the exact uncapped \(k^{-4}\) law under every size coupling.
The [global cubic sign calculation](../claims/Yin_C_F0373_v22.md#decision-all-heights-reviewed) gives the same full-size convergence in probability, deterministic almost-sure dyadic subsequence and full almost-sure limsup at every prescribed nonreal point.
At zero the [factor comparison on common physical sizes](../claims/Yin_C_F0373_v23.md#decision-true-zero-reviewed) gives the explicit ordinary value \(\log(2/(\sqrt t(1+t)))-(1+t)/2\), where \(t\in(0,1)\) solves \((1-t)^3=t(1+t)\).
It is the full-size limit in probability and the almost-sure limit along all dyadic dimensions for every allowed coupling.
The [real-axis ordinary comparison](../claims/Yin_C_F0373_v24.md#decision-all-real-reviewed) proves these two convergence modes at every prescribed nonzero real center as well.
Together with the nonreal result, this settles the required ordinary limsup for this polynomial and its original critical integer and two-sign laws at every specified complex point.
For general scalar polynomials, [direct logarithmic restoration](../claims/Yin_C_F0380_v10.md#decision-all-pulses-tail-reviewed) also treats genuinely resonant free resolvent points under its stated tail conditions.
The [marked-curve and atomic estimates](../claims/Yin_C_F0380_v11.md#decision-parameter-tails-reviewed) give explicit bare-variance examples at every prescribed free resolvent point.
Keeping both \(i\) and the coefficient \(2\) fixed, a [variance-preserving change of the first entry law](../claims/Yin_C_F0365_v3.md#decision-entry-law-arc-reviewed) gives the ordinary limsup for quasi-every parameter on an arc from a bounded sign input to the original heavy-tailed input.
The exceptional set is deterministic and polar, and can contain the heavy-tailed endpoint.
With the same fixed spectral point \(i\), [variation of the coefficient](../claims/Yin_C_F0358_v5.md#statement) gives all-dyadic convergence for quasi-every real \(c>2\) even with entirely atomic laws and an arbitrary shared selfadjoint second factor.
For \(1+x^2y+yx\) the [real-shift extension](../claims/Yin_C_F0362_v3.md#statement) gives this Task's ordinary limsup at every prescribed complex parameter for two independent real finite-variance Wigner inputs.
For \(P=XY-YX\) at the previously exceptional prescribed center zero, the [two-axis ordinary comparison](../claims/Yin_C_F0376_v11.md#decision-transverse-plane-reviewed) gives \(\limsup_N N^{-1}\log|\det P_N|=\log 2-1\) almost surely for every coupling of two independent real finite-variance Wigner inputs.
The odd determinants vanish, and a deterministic dyadic subsequence attains the [free logarithm](../claims/Yin_C_F0379_v1.md#decision-commutator-pivot-reviewed) almost surely for every such coupling.
The [pure imaginary upper-law theorem](../claims/Yin_C_F0376_v12.md#decision-imaginary-commutator-reviewed) also gives the central value \(\log 2-1\) and the two almost-sure limsups for two purely imaginary upper colors with identically zero diagonals.
The same central value holds whenever at least one upper covariance is genuinely planar, by the [two-plane theorem](../claims/Yin_C_F0376_v14.md#decision-two-complex-planes-reviewed) and the [plane and line theorem](../claims/Yin_C_F0376_v15.md#decision-one-complex-plane-reviewed), both with arbitrary admissible diagonals.
The [two-line theorem](../claims/Yin_C_F0376_v16.md#decision-ordered-lines-reviewed) also permits arbitrary admissible diagonals when at least one line is oblique.
The [full two-color commutator comparison](../claims/Yin_C_F0376_v18.md#decision-all-central-supports-reviewed) gives \(\log 2-1\) at zero for every fixed law allowed by this Task, including genuine complex upper entries and nonzero real diagonals.
The [product theorem](../claims/Yin_C_F0379_v2.md#decision-common-commutators-reviewed) selects the same favorable sizes for finitely many commutators of real linear forms, including pairs sharing original colors, and permits the regular factors specified there in any order.
The [coordinate-velocity criterion](../claims/Yin_C_F0378_v4.md#decision-homogeneous-velocity-reviewed) covers selfadjoint polynomials with a smooth homogeneous group at a separated real level.
The [projected eigenvalue estimate](../claims/Yin_C_F0378_v5.md#decision-projected-euler-reviewed) also applies to a nonnormal homogeneous group and gives the product comparison at a nonreal point when the indicated smoothness and strip-count conditions hold.
For \(XY-YX\) at a nonzero imaginary point it gives full-sequence ordinary convergence when one color has the indicated real-line or planar densities and its diagonal is either smooth as specified or zero.

The [middle-color projection](../claims/Yin_C_F0387_v2.md#decision-rectangular-planar-reviewed) controls independent polynomial columns on an original cross rectangle using only second moments and allows arbitrary upper-law supports.
For an independent affine left factor multiplying a sum of a real affine polynomial, the anticommutator, and several terms of the form \(Z_jYZ_j\), the [real](../claims/Yin_C_F0387_v1.md#application) and [planar](../claims/Yin_C_F0387_v2.md#planar-product) applications give convergence in probability at every fixed point and almost surely along all dyadics when the strict upper laws have finite fourth moments.
The true diagonals only require second moments.

The [exact linearization and matrix substitution theorem](../claims/Yin_C_F0385_v12.md#decision-combined-blocks-reviewed) establishes this Task's ordinary limsup for every complex polynomial and every prescribed point when all participating colors have planar covariance or oblique-line laws.
It also gives convergence in probability through all sizes and almost surely along the whole dyadic sequence in that regime.
For the independent middle-color product the [original two-moment proof](../claims/Yin_C_F0387_v3.md#decision-all-colors-bare-reviewed) gives a deterministic witnessing dyadic subsequence for each point when all upper laws are real or all have planar covariance.

For this product with nonzero left constant, affine constant and every linear sandwich-color coefficient, the [signed-divisor proof](../claims/Yin_C_F0387_v4.md#decision-all-support-divisor-reviewed) gives the full limsup at every prescribed point for arbitrary mixtures of upper-law supports, with only the original second moments.

## Public literature boundary

The [2026-11-05 primary-source comparison](../ledger/Yin_L_F0062_v1.md#wigner-status) found no theorem or counterexample covering this exact contract and identified explicit related conjectures still discussed in 2026.
It does not certify that this precise finite-variance, fixed-parameter, arbitrary-coupling limsup formulation has already been explicitly named as a public open problem.
The distinction between public source status and the repository's internal results is preserved there.
The contract and selected lifecycle decision are unchanged by this literature assessment.

## Current decision
[Selected decision](#decision-original-scalar-limsup-completed)

## Lifecycle and completion

### Decision separated-determinant-objective

| Field | Value |
| --- | --- |
| date | 2026-11-05T03:58 |
| status | active |
| authority | Yin requested a separate scalar-valued polynomial determinant Task alongside the matrix-valued linear-polynomial determinant Task. |
| reason | The scalar determinant question has its own fixed-parameter and dimension-limsup completion criteria; linearization is a sufficient route and does not replace the distinct F0012 spectral target. |

| Relation | Target | Scope |
| --- | --- | --- |
| contract | [Scalar-polynomial determinant question](#contract) | Ordinary normalized determinant limsup equality for every fixed scalar polynomial and fixed complex shift in the stated finite-variance model. |

### Decision original-scalar-limsup-completed

| Field | Value |
| --- | --- |
| date | 2026-12-01T23:47 |
| status | completed |
| authority | Yin selected the original Task for research under its recorded prove-or-counterexample contract. The responsible research agent evaluated the complete proof and the independent contract finding. |
| reason | The arbitrary affine pencil comparison and the fixed-corner word chain give the original scalar ordinary limsup at every prescribed point under every allowed coupling. |

| Relation | Target | Scope |
| --- | --- | --- |
| contract | [Original contract and completion criteria](#contract) | All stated fixed laws, within-dimension independence, arbitrary coupling and original mathematical objective. |
| support | [Fixed proof](../claims/Yin_C_F0385_v15.md#scalar) | All complex scalar polynomials, each stipulated complex parameter, the exact finite and free linearization and the scalar normalization. |
| review | [Independent proof and contract finding](../audits/reviews/Yin_R_F0389_v15.md#all-affine-scalar-contracts) | The independent examiner verified the complete proof against every scalar Task requirement, including constants and the stipulated value P(0). |
