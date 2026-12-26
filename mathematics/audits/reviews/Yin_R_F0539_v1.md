---
author: Yin
---

# Independent review of the simultaneous sign test for a strict pencil

## Finding

At 2026-12-26T02:31 UTC a separate agent for Yin reviewed the complete statement and argument of [Yin_C_F0536_v1](../../claims/Yin_C_F0536_v1.md#statement) in the working revision of that date.
The reviewer had no part in developing the proof and received the fixed candidate, original contract, array model and mathematical inputs without proposer discussion, defenses or prior findings on this candidate.
Locating the cited passages also exposed assessment metadata of two established inputs, F0127 and F0525.
The review uses their mathematical content only, checks the cited interfaces and takes the established input results at their stated scopes.
It neither reaudits their complete proofs nor relies on a previous review of F0536.

**Conclusion.** The proof supports all stated conclusions with a rank-one coefficient \(A_d\) of an active random letter \(d\).
This is the meaning of the rank condition in light of the preceding sentence on colors, the affine assertion and the normalization starting the proof.
The phrase “some coefficient” before (2) should specify this explicitly.
Rank one of the drift \(A_0\) alone supplies neither the independent cross entries nor the one-channel inverse estimates.
I found no mathematical gap at the active-color scope.
This gives a sufficient condition and a class of examples imposing no further restrictions on pseudovariances within F0012.
The converse and the rest of the exploratory contract remain outside this finding.

### Ordinary equations and the dimension estimate

The change of bases takes \(SA_j\) to \(V^{\mathsf T}SA_jV\), so the signs survive normalization.
At a regular point the recurrence at \(l=\lfloor\theta n\rfloor\) lies above the shrinking cutoff and controls \(l\) times the squared last removed norm by a constant times \(a_*^2+e^{-2\log^4 n}\).
The lower bound on \(a_*\) makes this a fixed cap after division.
Transpose visibility gives a site outside the exceptions with \(|\widetilde y_{i1}|\ge e^{-\log^3 n}\), hence the claimed subexponential upper bound on \(|\mu|\).
Both scaled residuals therefore vanish modulo the indicated spaces.
The erased columns absorb the arbitrary correction inputs, and the capped diagonal error is bounded by a fixed coefficient constant times the cap and the square root of the normalized ordinary diagonal square sum.
The width-one test with drift now gives (7), independently of the size of the erased inputs.

In the second equation the first coordinate is \(g\), so replacing it by \(f\) leaves exactly the column map with blocks \(X'+a'_0,0,c'\).
The phase defect acts on \(f\) through \(P_p^{-1}(X^{\mathsf T}P_p+P_pX)\).
On \(F^c\) the first error is small by clipping and the second by leakage and (5).
For fixed set labels the removed ranges depend on \(X\) only through edges meeting \(F\).
Thus rank loss below \(\alpha n/4\) gives (8) without a bound on \(h'\).
Sampling a capped scalar column of squared mass at least \(\kappa/2\) gives the asserted \(J\).
After freezing the remaining old edges the only new term on \(H\) is \(X_{H,J}f_J\).
The projection off \(B_*V\), residuals and three sets of erased axes retains rank at least \(\alpha n/3\) for the stated small fractions.

For a fixed net center the independent scaled rows have common complex variance in \([s\kappa/4,2s]\).
The covariance trace after complex orthogonal projection is at least \(s\kappa\alpha n/12\) even for one-dimensional real row laws.
Its real operator norm is at most \(2s\), giving linearly many eigenvalues bounded below by a fixed multiple of \(s\).
The exponential lower-tail bound can therefore pay for the set labels and all erasures before \(s\) is chosen.
The net costs \(\exp(O(sn\log(1/s)))\) at mesh \(c_0s\).
The cap gives the uniform row Lindeberg comparison outside \(o(n)\) rows, and the independent coupling failures fit one erasure allowance with the required exponential probability.
Leakage for the old error and the net error uses the other two allowances.
Choosing the accuracy in (8) and then the energy tolerance is consistent with the earlier dimension bounds.
This gives summable failure without conditioning on a witness or its sets.

### Mixed law and recovery of the signs

The mixed traversal from \(i\) to \(l\) in the first family and back in the second contributes \(p_i\bar p_l\mathbb E[(W_j)_{il}^2]\).
The \(o(n)\) total absolute error in pair weights costs \(o(1)\) per normalized tree.
All diagonal removals, including that of \(d\), use only truncated negligibility.
Concentration about the original expected singular laws precedes subsequence selection, so deterministic moment convergence applies along any extracted indices on such a path.
The marginal moment bound and log convexity give bounded left and right actions in the tracial representation.
By weak convergence each closed interval \([0,r]\) has limiting-law mass at least the upper limit of the empirical masses in (6), using the same trace convention.
Letting \(r\) decrease to zero gives kernel trace at least one with the channel trace unnormalized.

In the word recursion an adjacent internal pair contributes the marginal row sum tending to one.
Inclusion–exclusion cancels every pairing with internal matches.
The reversed first word then gives the product in (9) in the displayed order.
Equality in modulus forces the rightmost factor to use asymptotically all its squared Hilbert–Schmidt norm on \(e\).
Hermitian symmetry and the extracted distances give a fixed sign, and iteration proves this for each letter.
Parseval's identity therefore confines a common bounded element to words on shared letters with the specified coefficient signs.

Strict expansion compensates for deletion of one output in both auxiliary pencils.
Their injectivity makes projection of the kernel to the first component injective, hence dense in that component by the trace bound and polar decomposition.
The affiliated sum vanishes on this dense range, so its closure is zero.
The two bounded transforms determine the common affiliated element and their word expansions transport the equality to the model with separate free letters.
For \(q=1\) the same reasoning uses the scalar sum directly.
The defect in (5) dominates the squared error for \(d\) with sign \(-1\).
Before quotienting, the restored \(d\)-image lies in the removed line.
The shrunk space thus has total image dimension at most its own.
Applying expansion to its first projection and the kernel of that projection forces equality in both dimension inequalities.
The coordinate constraint excludes a full kernel, and interchanging summands yields two invertible graphs.
A separate active letter would give a nonzero single-summand image in the output graph.
Finally \(H_0e_1=-e_1\) and \(T_0^{\mathsf T}e_1=e_1\) fix the proportionality of the transposed pair at \(-1\), giving (1).
For each other letter the squared Hilbert–Schmidt distance differs from the normalized off-diagonal error by \(1/n\).

### Planar and polynomial conclusions

The measurable compact tests, countably many tolerances and finite fibers justify the almost-everywhere implication.
Failure of (10) would give a positive-area limsup on a bounded disk and a recurring sheet contradicting (2).
The deterministic minimizing phases suffice since the implication uses those very phases for all colors.
On the isolated range both residuals together are at most \(2e^{-2an}\), and the two projected distances bound the leading inverse term by \(e^{2\tau n}\) outside the exceptional area.
The other terms, gapless range and ordinary tail have the required bounds.
Countable stages give level-independent spaces of dimension \(o(n)\), with the omitted axes and the additional comparison space included and the right space conjugated.
The auxiliary inverse error of at most one is harmless, and the centered exponential bounds upgrade convergence in area to every stated disk norm.
The two basis determinants cancel with the free normalization \(q\,l\).
The argument restricts to any prescribed deterministic subsequence and requires no independence across sizes.

Normalized GUE addition divides each pseudovariance by \(1+t_n^2\).
Approach to a sign would force \(t_n\to0\) along the offending subsequence, contradicting (2) for the original arrays.
The block factorization thus applies both on the stated original events and for each deterministic noise sequence, keeping the pathwise skew option only on original sizes.
The Laplacian removes scalars, and full mass of the limit controls missing roots.
The summable Taylor approximation and integration over independent Gaussian inputs give the asserted conditional mean limit.
Uniform bounds for centered disk kernels give every finite positive moment with the specified event convention.
Ordinary potentials still require the scalar log moment criterion.

In the word-chain realization the highest dilation coefficient is \(\det(BXC)\), generically nonzero by the common weighted shifts.
The unmarked blocks use only the fixed-divisor part of the cited argument.
Block triangularity and rank one leave a single marked block, with the column supported up to it and the row supported from it onward.
Solving with right side \(-e_3\) gives \(C(A+BxC-z)^{-1}B\) with the positive sign.
The symmetry of \(Sl_*r_*^{\mathsf T}\) makes \(Sl_*\) proportional to \(r_*\), giving negative transpose of this contraction under signed transposition.
The identity descends to the base field before setting \(x=0\).
Each coefficient at infinity gives (4) at arbitrarily large orders, hence in the free polynomial algebra by the shift test.
The constant term at \(k=0\) excludes a sign if \(B(0)C(0)\ne0\), and \(y+xy\) gives incompatible requirements at \(k=0,1\).

**Source scope.** The cited mathematical passages supply the interfaces used here.
I found no additional unresolved substantive source input in the new argument.
The proposal is provenance only.
This review covers neither bibliographic priority nor the external sources underlying the accepted chains.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0536_v1.md#statement) | All conclusions and hypotheses with an active rank-one color, including subsequences, noise, event conventions and examples. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0536_v1.md#argument) | Whole proof from normalization through the polynomial application. |
| [Finding](#finding) | [Phase](../../claims/Yin_C_F0536_v1.md#phase) | Scaled equations, corrections, cap and first-channel mass. |
| [Finding](#finding) | [Rectangle](../../claims/Yin_C_F0536_v1.md#rectangle) | Rank loss, conditioning, clipping, net comparison and summability. |
| [Finding](#finding) | [Mixed law](../../claims/Yin_C_F0536_v1.md#mixed) | Moment extraction, singular laws, word coefficients and shared letters. |
| [Finding](#finding) | [Graphs](../../claims/Yin_C_F0536_v1.md#graph) | Affiliated elimination, replacement and signed intertwining. |
| [Finding](#finding) | [Plane](../../claims/Yin_C_F0536_v1.md#plane) | Level sets, inverse projections, scalar centering, noise and assembly. |
| [Finding](#finding) | [Letter](../../claims/Yin_C_F0536_v1.md#letter) | Generic identities, specialization and reversal test. |
| [Finding](#finding) | [Contract](../../tasks/Yin_T_F0012_v4.md#contract) | Original quantifiers, modes and limits of this intermediate result. |
| [Finding](#finding) | [Axis A](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Heterogeneous arrays and coupling scope. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Polynomial and affiliated denominator scope. |
| [Finding](#finding) | [Arrays](../../tasks/Yin_T_F0013_v2.md#input-model) | Independence, scaling, L-off and D-trunc. |
| [Finding](#finding) | [Expansion](../../claims/Yin_C_F0424_v1.md#statement) | Strict tuple including drift. |
| [Finding](#finding) | [Pairs](../../claims/Yin_C_F0424_v1.md#pairs) | Transpose expansion and uniqueness. |
| [Finding](#finding) | [Flag](../../claims/Yin_C_F0424_v1.md#flag) | Specialization and sign patterns. |
| [Finding](#finding) | [Affine domain](../../claims/Yin_C_F0418_v6.md#statement) | Injective free denominator and normalization. |
| [Finding](#finding) | [Generic flag](../../claims/Yin_C_F0418_v6.md#generic) | Common algebraic bases and free identity. |
| [Finding](#finding) | [Ordinary sites](../../claims/Yin_C_F0502_v1.md#statement) | Allowed ranges, transpose visibility and tail. |
| [Finding](#finding) | [Site choice](../../claims/Yin_C_F0502_v1.md#ordinary) | Diagonal bounds and omitted fraction. |
| [Finding](#finding) | [Recurrence](../../claims/Yin_C_F0502_v1.md#spread) | Trim norm and cap. |
| [Finding](#finding) | [Fixed tests](../../claims/Yin_C_F0502_v1.md#tail) | Exponential fixed-level width-one bound. |
| [Finding](#finding) | [Width one](../../claims/Yin_C_F0411_v1.md#flat) | Unrestricted erased inputs and mass bound. |
| [Finding](#finding) | [Drift](../../claims/Yin_C_F0417_v2.md#flat) | General drift and cap-independent erasure fraction. |
| [Finding](#finding) | [Clipping](../../claims/Yin_C_F0443_v1.md#clipping) | Low-energy columns and uniform defect control. |
| [Finding](#finding) | [Leakage](../../claims/Yin_C_F0399_v1.md#proof) | Uniform row erasures for adaptive vectors. |
| [Finding](#finding) | [Sampling](../../claims/Yin_C_F0409_v1.md#test) | Cross group and old-image projection method. |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_F0409_v1.md#comparison) | Real row couplings, Gaussian covariance and entropy costs. |
| [Finding](#finding) | [Trees](../../claims/Yin_C_F0397_v1.md#weak) | Truncation, rank comparison, tree moments and concentration. |
| [Finding](#finding) | [Fock model](../../claims/Yin_C_F0127_v4.md#fock-space-realization-and-direct-power-decay-inversion) | Marginal GNS word basis only. |
| [Finding](#finding) | [Nonshrunk criterion](../../claims/Yin_C_F0385_v17.md#statement) | Free injectivity, contrapositive and auxiliary GUE limits. |
| [Finding](#finding) | [Strict comparison](../../claims/Yin_C_F0509_v1.md#statement) | Additional space, cutoff one and scalar replacement. |
| [Finding](#finding) | [Auxiliary change](../../claims/Yin_C_F0509_v1.md#ordinary) | Schur correction and inverse approximation. |
| [Finding](#finding) | [Isolated loss](../../claims/Yin_C_F0525_v1.md#statement) | Deterministic minimizing phases, paired distances and residual range. |
| [Finding](#finding) | [Two-sided bounds](../../claims/Yin_C_F0524_v1.md#statement) | Gapless estimate and indices two through the cutoff. |
| [Finding](#finding) | [Exponential bounds](../../claims/Yin_C_F0506_v1.md#statement) | Centered projected inverse estimates. |
| [Finding](#finding) | [Norm upgrade](../../claims/Yin_C_F0506_v1.md#limit) | Convergence in area to finite disk powers. |
| [Finding](#finding) | [Affine theorem](../../claims/Yin_C_F0526_v1.md#statement) | Other block options, events and all modes. |
| [Finding](#finding) | [Strict argument](../../claims/Yin_C_F0526_v1.md#strict) | Stage choices, projected inverse and normalized block limit. |
| [Finding](#finding) | [Assembly](../../claims/Yin_C_F0526_v1.md#assembly) | Root measures, noise, Taylor and potential consequences. |
| [Finding](#finding) | [Block identities](../../claims/Yin_C_F0510_v1.md#comparison) | Basis cancellation, denominator and degree deficit. |
| [Finding](#finding) | [Centering](../../claims/Yin_C_F0510_v1.md#centering) | Distributional Laplacian, full mass and kernel bounds. |
| [Finding](#finding) | [Approximation](../../claims/Yin_C_F0510_v1.md#noise) | Deterministic summably close sequence. |
| [Finding](#finding) | [Root comparison](../../claims/Yin_C_F0517_v1.md#proof) | Vague and weak convergence on the respective events. |
| [Finding](#finding) | [Perturbations](../../claims/Yin_C_F0517_v1.md#perturbations) | Other noise conditions and conditional means. |
| [Finding](#finding) | [Modes](../../claims/Yin_C_F0517_v1.md#modes) | Centered norms, positive moments and scalar criterion. |
| [Finding](#finding) | [Noisy arrays](../../claims/Yin_C_F0418_v6.md#limits) | Array conditions and eventual exactness. |
| [Finding](#finding) | [Truncation inequalities](../../claims/Yin_C_F0418_v5.md#noise) | Uniformity in the positive noise amplitudes. |
| [Finding](#finding) | [Projective form](../../claims/Yin_C_F0418_v5.md#projective) | Homogenization and fixed-size root continuity at sufficiently large sizes. |
| [Finding](#finding) | [Fixed divisors](../../claims/Yin_C_F0527_v1.md#proof) | Unmarked blocks without any energy lower bound. |
| [Finding](#finding) | [Realization](../../claims/Yin_C_F0527_v1.md#realization) | Signs of the six block rows, dilation coefficient and weighted shifts. |
