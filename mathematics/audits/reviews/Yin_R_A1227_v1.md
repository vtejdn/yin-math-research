---
author: Yin
---

# Independent review of intersection sums with weights at the starting vertex

## Finding

At 2026-12-22T14:51 UTC I independently reviewed for Yin the whole [C1276 v1 candidate](../../claims/Yin_C_A1276_v1.md#decision-initial) registered at 2026-12-22T14:48 UTC.
I worked in a separate agent context and took no part in developing the proof.
I received the fixed locator, review scope and applicable requirements without proposer discussion, author defenses or prior findings on this candidate.
I formed my findings from the candidate, the relevant parts of C610 and C605, the A0006 contract and the MD26 source unit before consulting the independent findings R560 and R554 on the inputs.

The argument proves (2)–(5), the sharp order in (4) and the least common multiple bound under the stated hypotheses.
The group application is conditional on the paired steps and the specified coefficient identities.
I found no mathematical gap or unresolved source issue at these uses.

### Probability and rank

The inverse symmetry in (1) gives the diagonal similarity in C605, (9), with reversal on the row index.
The nonnegative series for \(f\) converges since \(\rho(M)<1\).
The weighted square estimate leaves a gap of at least \(\sum_t b_t^2/f_t\) for the nonzero vector \(b_t=\pi_t w_t\).
Only positivity of that gap is used.
For \(s=\sum_t\pi_t^2\), the right side of C610, (6), is at most \(s(1+2C/d-s)/4\).
The upper bound on each \(s\) and \(1-D/d\le\sqrt{s_A s_B}\) give \(s=1+O(1/d)\) on both sides.
In C610 each discarded letter costs at least a constant times \(1/m\) for large \(m\), and each retained off-diagonal covariance square has multiplier at least \(c^2/(16m)\).
The diagonal squared errors sum to at most \(s\).
This gives (6) of C1276 and at most \(O(d)\) covariance eigenvalues below \(1/2\) on the retained columns.
The Gram matrix dominates the covariance, and positive row probabilities preserve rank even with repeated types.
Real and complex ranks agree by minors.
These inputs require no modular hypotheses from C610.

Independence gives \(\mathbb E N=\sum_t\pi_{A,t}\pi_{B,t}\le\sqrt{s_A s_B}\).
Subtracting \(\Pr(N>0)\) leaves \(\mathbb E(N-1)_+\), and \(N\le2(N-1)\) on \(N\ge2\).
In the bad count each conditional denominator costs at most \(d/c\), with multiplicity \(N\) on multiple intersections and one on exceptional singletons.
The \(O(1)\) bound averages over both the sampled row and the representatives.
For the good count the weight \(\pi_{B,t}\) cancels the denominator exactly, so the singleton probability on \(I\times J\) outside the exceptions contributes at least \(p\eta-O(1/d)\).
The excluded columns cost \(O(d)C^2/m\).
For a discard event \(L\) depending on the row and representatives, the lost weight is at most
\(\Pr(L)+\mathbb E(N-1)_+\) in expectation by the rowwise bound on \(\mathbb E_y N\).
This avoids any assumption of independence between row size and the bad count.

For \(p>0\), \(K_0/p\le k\le(K_0+1)/p\) absorbs the \(O(1/k)\) loss into \(p\eta/2\) for large fixed \(K_0\).
Conditional on the representatives, inclusion of a good column leaves probability at least \(1-k/(2k)\) of excluding every bad column in that row.
The expected trace of the retained Gram matrix is therefore at least
\[
 \frac{m}{4k C^2}\big(p\eta/2-O(1/d)\big)
 \ge c' m p^2-O(d).
\]
Using the original row weights makes deletion a positive semidefinite decrease.
On the retained range the rank-one term costs at most \(\sum_t\pi_{A,t}\le Cd\), and the error contributes at most \(\sqrt r\,\|F\|_{\rm F}\le r+\|F\|_{\rm F}^2/4\).
This gives (8), also trivial for \(p=0\).

### Fixed right coefficients

Singletons force each incident weight of the minor, and zero extension fixes every other entry.
For the complex target all selected diagonal entries are nonzero.
Restricting \(W\) to the image of \(X_B^{\mathsf T}\) loses at most \(m-r_{\mathbb C}(X_B)\) dimensions and leaves rank at most one.
Hence \(mp^2=O(d)\), as in (2).

An undetermined letter is bad for every representative.
Also \(|A_x|>2d/c\) implies \(\mathbb E_y(N-1)_+>1\).
These two exclusions and (2) give the claimed exceptional probability.
Outside it, membership of \(w\) in the complex span of \(D_x\) would extend the chosen singleton coefficients to a solution of (2).
Thus the augmented rank is \(r+1\), and a nonzero minor using \(w\) has absolute value at most \((r+1)!(1+2d/c)H\).
Choosing it before any modular solution gives the same positive \(g_x\) for all moduli.
Multilinearity and the integral vanishing of every enlarged minor of \(D_x\) imply \(\alpha g_x=0\bmod n\), also for nonunits and for \(r=0\), when a single nonzero entry of \(w\) suffices.
Choosing \(k\) and then \(m\) makes the discarded mass smaller than \(\delta\).

For the projective example the extra letter remains in the lists at frequency \(\nu=(q+1)/(q^2+q+1)\), equal to the ordinary frequencies.
The test vector of C610 gives ratio \(m\nu^2/2<1\) at its distinguished point and at most \(1-q/(q+1)^2+\nu^2<1\) elsewhere for large odd primes.
All lines meet.
Giving the extra letter weight zero leaves sums \(H\) and \(H(q+1)\), congruent modulo \(Hq\).
The multiplier one has additive order \(Hq\) on every row.

### Varying residues and simultaneous moduli

The common representatives avoid the support of \(E\) at every selected incidence, so the integral incidence minor acquires exactly the two diagonal factors modulo \(n\).
The integral cokernel has order \(|\Delta_A|\) by the unimodular triangular reduction in C610.
Reduction modulo \(n\) takes its quotient, yielding image size at least \(n^r/|\Delta_A|\).
The right diagonal restricts inputs to index at most \(n^{(1-\mu)r}\), and the left kernel has size at most \(n^{(1-\lambda)r}\).
A subgroup of index \(b\) maps to a subgroup of index at most \(b\) in the full image.
Thus the two losses leave exponent \((\lambda+\mu-1)r\), and the image of \(X_B^{\mathsf T}\) costs a further factor at most \(n^{m-s}|\Delta_B|\).
These counts include empty minors and use no field rank modulo \(n\).
The sum of the outer product image and the error image has size at most \(n^{1+Dd}\).
Bounding both determinants by \(m!\) gives
\(mp^2=O(d+m\log(2m)/\log n)\) by (8) and the margin \(\eta\).
This proves (5) and the polynomial bound for fixed positive \(p\ge\delta\).

For each maximal prime power in a finite subcollection, unit normalization and zero extension preserve all required equations outside the common exceptional pair.
For a power \(a\) and common multiple \(n\) equal to the least common multiple, \(n/a\) is invertible modulo \(a\).
Multiplying it by that inverse selects the corresponding component in the combined residues.
The right entries remain units, and each left order is the product of its admitted powers.
The variable \(\log\operatorname{ord}_n(\alpha_x)/\log n\) lies in \([0,1]\) with mean at least \(\delta\), so mass at least \(\delta/(2-\delta)\) reaches \(\delta/2\).
A specified left position has mass at most \(C/d\) if nonempty and at most \(D/d\) otherwise.
The single error has image size at most \(n\), so increasing \(D\) suffices for (5) with \((\lambda,\mu,\eta)=(\delta/2,1,\delta/2)\).
The uniform bound on finite least common multiples bounds every individual integer, leaving only finitely many distinct moduli.

### Group implication and source scope

On complete components the reverse step preserves \((g_xt)(h_yt)^{-1}=g_xh_y^{-1}\) and negates the weight.
The pairing is fixed-point-free since the reverse letter is different.
If the sum at each pair equals \(\alpha_x\beta_y+E_{xy}\) and the error is confined to the indicated pair, the identity gives
\[
 \left(\sum_x\alpha_x g_x\right)\left(\sum_y\beta_y h_y^{-1}\right)
 =-E_{x_*y_*}g_{x_*}h_{y_*}^{-1}.
\]
Thus a prescribed multiple requires the corresponding opposite discrepancy.
This implication uses the equations on all pairs and does not assert existence of such weights or nonvanishing of collected factors.
The separate row normalizations in the least common multiple argument need no reversal property.

With distinct right labels and unit entries, every common integral right lift has coefficient norm at least \(m-O(d)\).
For the pairwise coprime moduli of C605 its product \(q\) is the least common multiple, so \(\log q=O_\delta(\log m)\) on the same lists.
The cost logarithm in C605, (3), is at least \(\log(m-O(d))\) and cannot be \(o(\log q)\) as \(q\to\infty\).
This gives no general determinant estimate or Task completion verdict.

I used the existing MD26 inspection and the source checks in R560 and R554 for the squared-turn convention and the signed pairing in arXiv:2611.04599v1, pp. 32–33, 18–19 and 30.
I checked the weighted pairing and all project deductions used here directly.
No graph existence theorem or determinant construction is needed for these implications.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A1276_v1.md#decision-initial) | Open decision of 2026-12-22T14:48 UTC and its selected inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1276_v1.md#statement) | All hypotheses, (2)–(5), sharp order, variable residues, common lists and one exceptional pair. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1276_v1.md#argument) | Whole proof including (6)–(8), simultaneous divisor, image counts, least common multiple and group application. |
| [Finding](#finding) | [C610 v1](../../claims/Yin_C_A0610_v1.md#decision-reviewed-balanced-composite) | Selected input at the uses covered by [R560](Yin_R_A0560_v1.md#finding) and specified in the next three rows. |
| [Finding](#finding) | [C610 covariance](../../claims/Yin_C_A0610_v1.md#concentration-of-the-weighted-covariance) | Both frequency sums, normalized Gram error, lost columns and rank before modular assumptions. |
| [Finding](#finding) | [C610 images](../../claims/Yin_C_A0610_v1.md#image-counts-for-the-composite-modulus) | Integral cokernel and reduction of a minor at arbitrary modulus. |
| [Finding](#finding) | [C610 example](../../claims/Yin_C_A0610_v1.md#sharpness-for-two-columns) | Projective lists, inverse pairing, frequencies and strict spectral inequality. |
| [Finding](#finding) | [C605 frequency estimate](../../claims/Yin_C_A0605_v1.md#proof-of-the-frequency-bound) | Positive vector and weighted inequality (9) in the covariance estimate, also covered by [R554](Yin_R_A0554_v1.md#finding). |
| [Finding](#finding) | [C605 paired steps](../../claims/Yin_C_A0605_v1.md#application-to-signed-cancellations-and-limits) | Complete components, simultaneous right multiplication, reversal and coefficient collection. |
| [Finding](#finding) | [C605 common row](../../claims/Yin_C_A0605_v1.md#a-common-row) | Coprime product, common integral lift and the logarithmic cost in (3). |
| [Finding](#finding) | [MD26 convention](../literature/MD26/Yin_U001.md#type-incidence-and-squared-turn-matrix) | Section 8 conventions and positive vector in the adjoining proof check. |
| [Finding](#finding) | [MD26 pairing](../literature/MD26/Yin_U001.md#what-the-existing-constructions-supply) | Section 6 signed sum, Section 7 root exception and distinction between occurrences and collected supports. |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Coefficient norm and scope of the logarithmic lower-bound question only. |
