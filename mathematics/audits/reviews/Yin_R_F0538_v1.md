---
author: Yin
---

# Independent review of the variance profile counterexamples to Lindeberg necessity

<a id="profile"></a>
## Finding

At 2026-12-26T02:17 UTC an isolated agent outside proof development reviewed the entire argument of [Yin_C_F0535_v1](../../claims/Yin_C_F0535_v1.md#statement) as submitted on 2026-12-26 at 02:14 UTC.
The reviewer worked from the fixed text, the original task and input model, and the mathematical inputs below, without development dialogue, author defenses or other reviewers' findings.
The argument establishes the stated counterexamples and modes of convergence.
The construction answers the universal necessity question negatively for each degree at least three, with a choice of polynomial in that degree.
It gives neither a classification of all individual polynomials nor a conclusion on sufficiency under (L-off).

### Selection of the lists

In the tridiagonal reduction, the unitary chosen from the exposed column preserves the conditional law of the independent Gaussian corner at variance scale \(1/n\).
At step \(j\) there are \(n-j\) complex Gaussian coordinates contributing to the squared length.
For \(0<t<1\) the upper tail at length \(1+\epsilon\) is at most
\[
 \exp\{n[-t(1+\epsilon)^2-\log(1-t)]\}.
\]
The exponent is negative for small positive \(t\), and the union over positions, including diagonal Gaussian deviations above \(\epsilon\), is summable.
Hence the maximum absolute row sum is eventually at most \(2+3\epsilon\) for each positive rational \(\epsilon\).
This suffices both for the support margin and for deterministic eventual output bounds.

The auxiliary GUE tuple meets the fixed-law assumptions even on the real diagonal.
For the identity polynomial the Brown target is the spectral semicircle law.
For every composite \(P_H\) the chain for each term \(c_w x_w\) of length \(k\ge2\) has \(k-1\) auxiliary sites and contributes \(-c_w x_w\) to the block product subtracted in the Schur complement.
The direct sum has a polynomial inverse on every tuple, so no odd size is lost.
The exact fixed-law theorem applies with mass \(1/(mn)\) per eigenvalue for output size \(m\), including constant or reducible outputs.
I checked these applications and the passage to the plane at the indicated fixed inputs, taking the existing scalar Brown and affine determinant theorems as established without re-auditing their full chains.

The symmetry of \(g_j\) on a real square gives \(c^{(j)}_{ab}=\overline{c^{(j)}_{ba}}\) by polynomial identity.
After diagonalizing \(G_0\) the same similarity works for all outputs, with the auxiliary identity on the coefficient space.
Conditional on \(G_0\), the conjugated remaining inputs still have their joint product law.
Consequently the joint spectral statistics at one size have the claimed law in (2), and independence of the auxiliary sizes gives equality of the sequence laws.
These are measurable events since the eigenvalue multiset depends continuously on matrix entries and the translated logarithmic kernel is continuous in every finite disk norm.
Intersecting countably many tests, integer disks and integer exponents before taking a full-measure section fixes one sequence for the given list.
The finitely many replacements preserve all limits.
The lists enter only as deterministic parameters of the entry distributions.

### Variances and tails

With the lists fixed, distinct upper positions, diagonals and colors use disjoint independent variables.
At each upper position of \(Y_j\) the two centered raw terms have second absolute moments \(|a|^2\) and \(1-|a|^2\) and zero cross term, including at \(|a|=0,1\).
For \(X_n\) the raw second moment is \(\rho_n\rho_n^{-1}=1\).
The diagonal multiplier is real of modulus at most one.
At size one zero diagonals suffice.
The probability of any nonzero spike is bounded by \((d+1)n(n-1)n^{-5}/2\).
Once spikes cease, \(X_n=0\) and \(g_j(0,0)=1\) gives the exact output in (2) for every \(j\).

For \(Y_j\) the absolute error of the truncated raw second moment from \(|a|^2\) is bounded by
\[
 \rho_n+\mathbb E[|Z|^2\mathbf1_{\{|Z|>\eta\sqrt n\}}]+\eta^2 n\rho_n .
\]
This bound is uniform even when the spike coefficient approaches zero.
For \(X_n\) the nonzero raw modulus \(n^{5/2}\) eventually exceeds every fixed \(\eta\sqrt n\).
Symmetry of \(|g_j|^2\) converts the strict-upper average to the ordered distinct-pair average, which differs from the product empirical integral by \(O(1/n)\).
The semicircle product has full support on \([-2,2]^2\), so zero loss would force modulus one there by continuity and then everywhere on the real plane by polynomial identity.
The real and imaginary parts would both be constant.

### Transfer and moments

For the product coupling of the constructed laws, each error event depends on a single size.
Almost-sure eventual success forces summability of its probabilities by the independent half of Borel--Cantelli, also for the indicator of exceeding the fixed spectral disk.
The other half applies to every coupling of these same marginals.
Rational tolerances for a weak metric and the integer norm tests give a common event per coupling by countable intersection, restriction and Hölder.
Bounded convergence gives the mean weak assertion.

The rank bound at singular index \(1+B(i-1)\) controls a block of at most \(B\) terms, with \(B\ge m\).
Raising to \(2/k\) and summing gives a constant times \(1+\sum_j\operatorname{tr}_n |W_j|^2\) after normalization.
The exterior-power estimate integrated from zero transfers this bound to eigenvalue moduli even for \(2/k<1\).
Each input contributes at most \((n-1)/n+1/n=1\) in expectation.
This uses only the deterministic part of the cited argument and the actual second moments.
Jensen's inequality then bounds the \(b\)-th moment of the positive log integral for every \(b\ge1\).
Adding the bounded centered kernel and the fixed target in the disk norm, and taking \(b>\max(1,r)\), gives uniform integrability of its error to power \(r>0\).
Constant polynomials have zero error.

### Examples and limits of the finding

The cubic and the two-sided factor both satisfy the modulus restriction on \([-5/2,5/2]^2\).
Freeness gives \(\tau(A s_1 B s_1 C)=\tau(AC)\tau(B)\) for polynomials in \(s_0\), yielding the displayed double integral for the second moment.
The cubic gives \(1-4/8+6/64=19/32\), hence loss \(13/32\), and deletion of either color changes the selfadjoint target law.
For the two-sided factor the retained fraction is \((1-2/4+2/16)^2=25/64\), hence loss \(39/64\).
For degree \(k\) the multiplier of \(c\) in \(1-f_k\) is nonnegative and bounded on the stated interval, and the coefficient of \(x^{k-1}y\) in \(Z\) is \(-c/(2\cdot4^{k-3})\).
These examples lie outside the asserted universal necessity regime for the specified positive factors.

All three letters in the nonnormal example occur in nonzero words and all three tails fail.
The commutator survives setting \(x=0\) as a formal polynomial, and the top homogeneous words give independent tensors on the Fock vacuum, so it remains nonzero at the free tuple.
Thus \([Z_1+iZ_2,(Z_1+iZ_2)^*]=-2i[Z_1,Z_2]\ne0\).
Activity here means actual dependence of the polynomial on the letters.
The stronger assertion that deleting each letter separately changes the Brown measure of the nonnormal output is outside this finding.

For the cubic the maximum erased diagonal tends to zero by the summable bound \(2n\exp(-n\epsilon^2/2)\).
For the explicit lists the inverse semicircle distribution function is continuous up to the endpoints.
Weak convergence brackets any interior convergent sequence of ranks divided by \(n\), and the norm bound supplies the missing outer inequalities at ranks approaching zero or one in those units.
Thus the maximum ordered eigenvalue error tends to zero.
On the common bounded inputs the polynomial norm difference tends to zero by telescoping.
Hermitian eigenvalue comparison applies to both changes, and eventual compact support gives convergence of the positive log integral along with weak convergence.
The same second-moment bound applies after erasure, so the potential and coupling assertions persist.
No eigenvalue stability under small norm changes of nonnormal matrices is used.

### Source check

The submitted tridiagonal calculation is self-contained.
For attribution I verified [Dumitriu and Edelman, Matrix Models for Beta Ensembles, arXiv:math-ph/0206043v1, Table 1 and §2.1, Corollary 2.3](https://arxiv.org/pdf/math-ph/0206043).
Their \(\beta=2\) matrix divided by \(\sqrt n\) has squared subdiagonal \(\chi^2_{2(n-j)}/(2n)\), exactly the sum of exponentials used here.
The submitted text lacks this attribution.
This is a bibliographic correction, with no unresolved mathematical reliance on the external proof.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Profile](#profile) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Profile](#profile) | [Statement](../../claims/Yin_C_F0535_v1.md#statement) | Entire family, tail limits, convergence modes and examples. |
| [Profile](#profile) | [Argument](../../claims/Yin_C_F0535_v1.md#argument) | Whole construction and its interfaces with the fixed-law inputs. |
| [Profile](#profile) | [Spectrum](../../claims/Yin_C_F0535_v1.md#spectrum) | Gaussian reduction, common similarity and choice of a deterministic section. |
| [Profile](#profile) | [Entries](../../claims/Yin_C_F0535_v1.md#entries) | Independence, sitewise moments, spike removal and every fixed threshold. |
| [Profile](#profile) | [Modes](../../claims/Yin_C_F0535_v1.md#modes) | All couplings, weak limits, spectral bounds and moments of disk errors. |
| [Profile](#profile) | [Examples](../../claims/Yin_C_F0535_v1.md#examples) | Free moments, nonnormality, zero diagonals and explicit quantiles. |
| [Profile](#profile) | [Axis A](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Necessity question only. |
| [Profile](#profile) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Fixed matrix size and normalized traces. |
| [Profile](#profile) | [Axis C](../../tasks/Yin_T_F0012_v4.md#axis-c-modes) | Ordinary disk norms and positive moments. |
| [Profile](#profile) | [Input laws](../../tasks/Yin_T_F0013_v2.md#input-model) | Array independence, normalization and (L-off). |
| [Profile](#profile) | [Scalar Brown theorem](../../claims/Yin_C_F0186_v47.md#statement) | Identity polynomial for the auxiliary GUE spectrum. |
| [Profile](#profile) | [Fixed-law realization](../../claims/Yin_C_F0394_v3.md#statement) | Exact all-size weak and local potential conclusions. |
| [Profile](#profile) | [Planar passage](../../claims/Yin_C_F0394_v3.md#proof) | Exact determinant input and centered norms on the polynomial branch. |
| [Profile](#profile) | [Affine theorem](../../claims/Yin_C_F0385_v17.md#statement) | GUE hypotheses and unobstructed dimensions at the affine interface. |
| [Profile](#profile) | [Schur identity](../../claims/Yin_C_F0394_v1.md#proof) | Trace weights in the bounded triangular case. |
| [Profile](#profile) | [Matrix realization](../../claims/Yin_C_F0394_v1.md#planar) | Direct sum over words and matrix entries. |
| [Profile](#profile) | [Word chains](../../claims/Yin_C_F0385_v15.md#linearization) | Finite triangular inverse, order and sign. |
| [Profile](#profile) | [Power estimate](../../claims/Yin_C_F0393_v1.md#proof) | Deterministic rank and exterior-power bounds alone. |
| [Profile](#profile) | [Centered kernel](../../claims/Yin_C_F0393_v1.md#kernel) | Continuity, uniform disk bounds and scalar log correction. |
| [Profile](#profile) | [Positive factors](../../claims/Yin_C_F0397_v2.md#statement) | Comparison of scope only. |
