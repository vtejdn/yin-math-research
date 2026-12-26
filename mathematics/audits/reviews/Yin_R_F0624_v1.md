---
author: Yin
---

# Ordinary disk moments for nested Moore–Penrose expressions

## Finding

At 2026-12-26T14:33 UTC an isolated agent independent of proof development reviewed the complete [criterion and proof](../../claims/Yin_C_F0620_v1.md#statement) submitted at 2026-12-26T14:30 UTC, including the continuous tests and sharpness examples.
The reviewer received the fixed candidate, its mathematical inputs and the review instructions, without development discussion, author defenses or prior review findings.

**Verdict.** The argument establishes all three equivalences and the table at the stated scopes.
I found no mathematical gap requiring repair.
For general arrays the deterministic condition leaves weak convergence as a separate hypothesis in the forward estimates.
The proof gives neither a general weak limit for nested evaluations on singular arrays nor completion of F0012.

### The finite test and the target

In the graph equations for each inverse, the residual lies in the orthogonal complement of the range and the output lies in the orthogonal complement of the kernel.
This determines the output even when the auxiliary variables are nonunique.
Stacking the equations gives a consistent affine system on every finite input, so choosing the solution of least norm realizes exactly \(C_*A_*^\dagger B_*\).
The substitution \(D=0,\ C=-C_*,\ Q=A_*,\ B=B_*\) preserves the output order, every spectral radius and the full set of decompositions \(X=A+Y\).
The finite test supplies an attained least exponent for this set, or a witness sequence at a single bounded size if the test fails.
The rectangular estimate applies on all ranks and division by \(mn\) gives (3) with the stated multiplicities.

The only free evaluation needed here is that of the original expression.
Its Brown probability has finite positive log moment even if the radius test fails.
For the support assertion the fair signs and zero diagonals are admissible fixed laws.
The bounded entry estimate gives summable probabilities of exceeding one fixed norm bound in any color.
Taking \(A=0\) in (2) therefore puts the auxiliary spectra eventually in one fixed closed disk almost surely.
The all-size weak limit puts the same Brown probability in that disk.
At \(\gamma=0\) the finite bound itself is uniform over all inputs, so weak convergence handles every continuous test by restriction to a common compact disk.

### From weak convergence to moments and back

For the first two models the expected sum of squared normalized diagonal entries per color is bounded.
In the third model the dense-set choice is measurable even for nonclosed \(\mathcal A\), since distance is continuous and the first qualifying index is selected by countably many Borel tests.
With \(y_i\) the normalized diagonal vector, the squared residual per color is bounded by \(2\operatorname{dist}(y_i,\mathcal A)^2+2/n^2\).
Thus its expected sum is \(o(n)\).
Sitewise selection preserves independence between sites and from the strict uppers, which suffices for each singular list separately.
No independence between residual colors is used.
The Hermitian matrix obtained by reflecting the truncated centered strict uppers and setting the diagonal to zero has bounded expected normalized trace of its fourth power.
The remainder, including the residual diagonal, has expected normalized squared Hilbert–Schmidt norm \(o(1)\).
This gives vanishing second-power tails in mean.
The independent entry argument for almost sure tails uses total expected squared mass \(O(n)\) and mass above modulus one of order \(o(n)\), both valid with this residual.
The fixed-law first-power argument uses the original fixed raw laws with \(A=0\).

For \(\gamma>0\) put \(x_{jl}=\log^+s_l(Y_j)\) and \(y=\gamma^{-1}\log^+(|z|/C_1)\).
At \(u=e^t\) the estimate is
\[
 \int (y-t)_+\,d\nu_X
 \le \frac{C_2}{m\gamma n}\sum_{j,l}(x_{jl}-t)_+,\qquad t\ge0.
\]
Nonnegative combinations and interpolation on each finite pair of lists give the comparison for \((G-G(t))_+\) with \(G\) increasing and convex.
For \(G(y)=e^{py}\) the excess dominates \((1-e^{-p})e^{py}\) on \(y\ge t+1\), giving the powers \(p/\gamma\) for \(p=1,2\) in the respective modes.
For the array pathwise bound, substitution \(v=C_1u^\gamma\) gives a finite integral of \(b(C_1u^\gamma)^2u^{-3}\) over \(u\ge1\).
The dyadic majorant \(A_0(u)\) for this transformed envelope has scaling powers \(1/2,3/2\).
Hence \(G(y)=\int_0^y A_0(e^s)\,ds\) is convex, bounded above by \(2A_0(e^y)\), and its excess for \(y\ge t+1\) dominates \(e^{-3/2}A_0(e^y)\) by the last unit interval.
The input tail estimates thus suffice without a regularity assumption on the growth rate of \(b\).

Under weak convergence in probability the bounded cutoff errors converge in every positive finite moment.
The mean tails give convergence in absolute mean and justify integration against the mean probabilities.
For \(r\ge1\) Jensen bounds the \(r\)-th power of a tail integral by the integral of the \(r\)-th power against the empirical probability.
For \(0<r<1\) absolute mean convergence suffices by concavity.
For almost sure tests, fixing the envelope, the weak and tail events work for every dominated test on the same event.
All these arguments allow arbitrary coupling across sizes.

The centered kernel is norm continuous for finite \(q\) by local translation continuity and tends uniformly to zero on \(D_a\) as the center tends to infinity.
Uniform approximation on the compactified plane by finite sums of fixed vectors times continuous scalar functions gives norm convergence of its integrals under weak convergence.
Their bounded errors therefore converge in all positive finite moments under weak convergence in probability.
Restoring the scalar positive log moment is justified by the table for each \(r\), using subadditivity below one.
Integer radii and norm exponents suffice by restriction and Hölder for the simultaneous pathwise conclusion.

Conversely, assume (1) on every disk at one pair of exponents.
From any subsequence, Markov's inequality permits choosing successive terms with probability below \(2^{-k}\) of norm error exceeding \(1/k\) on \(D_k\).
This gives almost sure local \(L^1\) convergence on the resulting subsequence.
Testing against \(\Delta\varphi/(2\pi)\) for smooth compactly supported \(\varphi\) gives vague convergence, and the unit mass of the limit gives tightness and weak convergence.
The subsequence criterion now gives weak convergence in probability.
The same deterministic implication works pathwise.
One disk alone is used for the fixed-law universal criterion only because necessity already holds there and the fixed-law weak theorem is available independently.

### Necessity and the law quantifiers

All allowed operations respect orthogonal direct sums and common unitary conjugation of the sites.
Thus zero padding preserves a witness eigenvalue even at a singular inverse node.
When (2) fails, let \(d\) denote a fixed witness size and \(t\) the corresponding perturbation bound.
For any prescribed unbounded envelope \(b\), the first two classes admit the fixed common upper and diagonal laws from the atomic construction.
At size \(n\ge d\) and witness level \(l\) each prescribed raw coordinate has modulus at most \(t\sqrt n\).
The symmetric masses \(\epsilon 2^{-n-l}/n^4\) per coordinate have summable costs in every positive power, with room to complete the upper variance to one and the diagonal mass at zero.
This is one centered pair for all colors, sizes, disks and exponents, allowed to depend on \(b\).
It also meets (L-off) and the bounded average raw diagonal second moment.
At fixed \(n\) the negative log probability of matching the witness is \(O_n(1+l)\).
On a match, the positive log moment and the \(b\)-integral are each at least \(e^{l^2}/(mn)\), and the \(\alpha\)-th log power integral is at least \(e^{\alpha l^2}/(mn)\).
The disk inequality below therefore gives a lower bound growing as \(e^{l^2}\) at fixed \(n,a,q\), and every positive power still dominates the reciprocal probability.
This proves infinite moments at every such size without a disjointness assumption.

In the third class, diagonalizing the commuting part bounds each normalized strict upper coordinate by \(t\).
The deterministic diagonals on at most \(d\) sites cost at most \(d/n\) in each truncated average and \(gdt^2/n\) in the squared distance average, irrespective of their magnitudes.
The symmetric upper atoms again define a single centered raw law of second absolute moment one.
The cost of matching all upper entries is at most \(gn^2\log(n^4 2^n/\epsilon)=O(n^3)\) in negative log probability.
In either construction, with \(\ell(\lambda)=\int\log^+|z|\,d\lambda\), the centered kernel bound gives
\[
 \|U_{\mu_n}-U_\mu\|_{L^q(D_a)}
 \ge |D_a|^{1/q}\big(\ell(\mu_n)-\ell(\mu)\big)-C_{a,q}.
\]
Here the third-class witness gives \(\ell(\mu_n)\ge e^{n^5}/(mn)\), so every fixed \(r>0\) beats the probability cost.
This proves divergence as \(n\to\infty\), sufficient to disprove even a single universal disk moment.
The assertions about \(b\) under failure concern finite sample integrals and require no integrability of \(b\) at the target.
These counterexamples establish necessity for the universal statements, with no necessity claim for a preassigned single law.

### Sharpness and sources

For each attainable positive exponent \(\gamma=a/d\), taking the \(d\)-th power of the one-color cyclic matrix gives \(d\) copies of \(X_1^a\).
Thus the radial statistic is exactly \(n^{-1}\sum_i b(|\lambda_i(X_1)|^\gamma)\), including zero multiplicities.
The exponent is attained already on scalars.
The scalar examples of the growth theorem at degree one apply to \(B(T)=b(T^\gamma)\).
Their power ratios give the stated power bounds, and the array integral satisfies
\[
 \int_1^\infty B(T)^2 T^{-3}\,dT
 =\frac1\gamma\int_1^\infty b(v)^2v^{-1-2/\gamma}\,dv.
\]
In particular the fixed-law examples for the probability and moment rows also belong to the second class.

For the unrestricted third class the two-color example controls \(\|H\|\) by \(1/2+4\|Y\|\) because the commuting part of \(Z\) is normal.
On the two-site nilpotent \(Z=2T E_{12}\) in an orthonormal basis, \(H=Z^*\) and both eigenvalue moduli of \(R_0\) are \(2\sqrt2\,T\).
This realizes the exponent and contributes at least \(2B(T)/n\) per isolated edge after cycling.
The exceptional sites occupy \(o(n)\) positions, so the exceptional edges occupy \(o(n^2)\) positions and retain raw second moment one.
Both qualitative hypotheses hold.
With \(l\) sites in each set the mean edge count is \(\lambda=l^2/(nT^2)\), its variance is at most \(\lambda\), and the expected number of nonisolated edges is at most \(2\lambda l/(nT^2)\).
Choosing \(\lambda\to\infty\) and \((l/n)^2B(T)/T^2\to\infty\) as in the example gives failure in probability and mean when \(B(T)/T^2\) is unbounded.
The single pair gives the moment lower bound \(B(T)^r/(2n^{r+1}T^2)\) for the stated large \(T\).
For the integral endpoint, summing the levels \(n\) reached by \(B(T)/K_0\) and integrating against \(T^{-3}\,dT\) gives \(\sum_n n/T_n^2=\infty\).
When \(B(T)=O(T^2)\), thinning the site fraction as in the example keeps the sum of edge means divergent while those means tend to zero.
Independent sizes then give infinitely many violations, enough to refute a guarantee over arbitrary couplings.

The polynomial and the two-color realization have invertible denominators at every finite tuple and bounded inverses at the free tuple.
The exact array theorem therefore supplies the almost sure weak premise throughout these examples.
Sharpness is uniform over realizations at the given exponent, with at least two colors for the unrestricted third class.
No optimality for every individual expression or every restricted joint set follows.

The fixed project results below supply the substantive inputs with matching hypotheses.
I found no missing source for the deductions in this claim.
This review checks the uses of those results and the indicated constructions, without a new full-chain audit of their underlying literature or antecedent proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Criterion](../../claims/Yin_C_F0620_v1.md#statement) | All three input classes, universal and individual assertions, all disk parameters and coupling quantifiers. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0620_v1.md#argument) | Whole argument from the finite graph reduction and compact support through sharpness. |
| [Finding](#finding) | [Continuous tests](../../claims/Yin_C_F0620_v1.md#tests) | Every row, the zero exponent and the respective weak hypotheses. |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_F0620_v1.md#transfer) | Residuals, tails, centered kernels and converse. |
| [Finding](#finding) | [Necessity](../../claims/Yin_C_F0620_v1.md#necessity) | Fixed common atoms, diagonal arrays and moment lower bounds. |
| [Finding](#finding) | [Sharpness](../../claims/Yin_C_F0620_v1.md#sharpness) | Uniformity by exponent, example classes and weak premises. |
| [Finding](#finding) | [F0012 Axis C](../../tasks/Yin_T_F0012_v4.md#axis-c-modes) | Ordinary disk norms, moments and continuous tests only. |
| [Finding](#finding) | [Array definitions](../../tasks/Yin_T_F0013_v2.md#input-model) | Independence, scaling, upper Lindeberg and diagonal conditions. |
| [Finding](#finding) | [Fixed laws](../../claims/Yin_C_F0604_v1.md#statement) | Entry conventions used in the nested theorem. |
| [Finding](#finding) | [Nested theorem](../../claims/Yin_C_F0619_v1.md#statement) | All-size fixed-law evaluation, free probability and log integrability. |
| [Finding](#finding) | [Graph equations](../../claims/Yin_C_F0619_v1.md#argument) | Rectangular realization on all finite inputs. |
| [Finding](#finding) | [Planar limit](../../claims/Yin_C_F0619_v1.md#plane) | Auxiliary bounded-law weak limit and positive log moment. |
| [Finding](#finding) | [Finite test](../../claims/Yin_C_F0615_v1.md#statement) | Both size reductions, failure at one size and attained exponent. |
| [Finding](#finding) | [Rectangular estimate](../../claims/Yin_C_F0618_v1.md#statement) | All ranks, same commuting set, norm, exponent and multiplicities. |
| [Finding](#finding) | [Bounded inputs](../../claims/Yin_C_F0581_v1.md#edge) | Summable norm estimate for fair signs. |
| [Finding](#finding) | [Residual lists](../../claims/Yin_C_F0613_v1.md#transfer) | Measurable choice and sufficiency of within-color independence. |
| [Finding](#finding) | [Convex comparison and cycles](../../claims/Yin_C_F0593_v1.md#transfer) | Transfer for finite lists and realization of positive rational powers. |
| [Finding](#finding) | [Mean tails](../../claims/Yin_C_F0393_v1.md#mean) | Second powers of individual input singular lists. |
| [Finding](#finding) | [Sample paths](../../claims/Yin_C_F0393_v1.md#paths) | Fixed-law first-power endpoint. |
| [Finding](#finding) | [Majorant](../../claims/Yin_C_F0581_v1.md#argument) | Dyadic construction at degree one. |
| [Finding](#finding) | [Entry bound](../../claims/Yin_C_F0581_v1.md#entries) | Almost sure tails of residual singular lists. |
| [Finding](#finding) | [Centered kernel](../../claims/Yin_C_F0510_v1.md#centering) | Norm continuity, Laplacian and tightness. |
| [Finding](#finding) | [Atoms](../../claims/Yin_C_F0616_v1.md#atoms) | Fixed common pair for a bounded witness sequence. |
| [Finding](#finding) | [Array witnesses](../../claims/Yin_C_F0613_v1.md#necessity) | Deterministic diagonal choice and probability cost adapted to atoms. |
| [Finding](#finding) | [Scalar array examples](../../claims/Yin_C_F0581_v1.md#triangular) | Degree-one integral threshold with transformed envelope. |
| [Finding](#finding) | [Scalar fixed examples](../../claims/Yin_C_F0581_v1.md#fixed) | Degree-one pathwise, probability, mean and moment obstructions. |
| [Finding](#finding) | [Two-color realization](../../claims/Yin_C_F0613_v1.md#sharpness) | Commuting part bound, exact denominators and two-site spectra. |
| [Finding](#finding) | [Sparse edges](../../claims/Yin_C_F0613_v1.md#many) | Mean, probability and positive absolute moments. |
| [Finding](#finding) | [Pathwise example](../../claims/Yin_C_F0613_v1.md#paths) | Integral threshold with independent sizes. |
| [Finding](#finding) | [Exact array theorem](../../claims/Yin_C_F0592_v1.md#statement) | All-size almost sure weak convergence for the sharpness realizations. |
