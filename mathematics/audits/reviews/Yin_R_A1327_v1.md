---
author: Yin
---
# Independent review of the error estimate for one group list

## Finding

At 2026-12-23T07:04 UTC I found that the [initial C1371 v1 argument](../../claims/Yin_C_A1371_v1.md#decision-initial) of 2026-12-23T07:02 UTC proves the full statement, including both length restrictions.
I reviewed the fixed proposal for Yin in an isolated agent context with no role in its development or repair.
I received the proposal and review instructions without development discussion, author defenses or prior verdicts on C1371.
I checked its reasoning and the necessary mathematical inputs, using earlier reviews only for the supporting results at the scopes indicated below.

### Separation in the extension

In [C482 (6)](../../claims/Yin_C_A0482_v1.md#reading-a-list-of-group-elements-by-binary-addresses) the fixed subgroup here is \(H\) inside \(H\times G\times L\).
Distinct words suffice even at unequal lengths, since after combining adjacent runs of the same generator \(c_u\), every intervening \(f_u^{-1}f_v\) is nontrivial in the free factor on the two letters.
Projection onto \(F\) therefore detects both free lists and kills \(H\), which commutes with both lists.
This verifies the direct products and their isomorphism also for repeated or identity labels.
The expansion of \(hWxVh^{-1}Z\) moves the two \(H\)-coefficients past the free letters and \(h\) in the order \(P_u Q_v\), leaving \(Z\) on the right.

I used the [C377 v3 normal form](../../claims/Yin_C_A0377_v3.md#normal-form-source) with the orientation \(y=h^{-1}\) in Diekert and Weiß, arXiv:1307.8297v3, pp. 21–25, as checked in [R304 v3](Yin_R_A0304_v3.md#compatible-hnn-finding) and [R424](Yin_R_A0424_v1.md#source-coverage).
Thus \(B\) embeds and \(h b^{-1}b'h^{-1}\in B\) requires \(b^{-1}b'\in H\times\langle c_v:v\in\{0,1\}^m\rangle\).
Indeed a base coefficient on the right cannot remove the two stable letters of a reduced word.
The retraction of \(B\) onto the two free address letters kills this domain, so distinct differences give disjoint cosets even when one difference is the identity.
Within one nonidentity difference, the factors \(c_v\) lie in \(B_0\) and (1) separates the cosets by their \(L\) coordinates.
For distinct labels the second coordinate determines \(v\), and the difference then determines \(u\).
For doubled words the common suffix of distinct words has length less than \(m\), so the surviving positive part and the inverse of the negative part still begin with the original \(m\) letters on each side.

### Affiliated coefficients and path errors

For (7) the meet \(q_n\) of the finitely many right spectral cutoffs at \(n\) increases to \(I_k\), since the trace of its complement is bounded by the sum of the individual tail traces.
It preserves every required coset support after cutting and makes each coefficient bounded.
For any of the cut expressions \(Xq_n\), put \(C_j=\min(|X|^2,jI_k)\) by spectral calculus.
Then
\[
 \|Xq_n\|_2^2=\sup_j\mathrm t(C_j^{1/2}q_n C_j^{1/2})
       \ \uparrow\ \sup_j\mathrm t(C_j)=\|X\|_2^2 .
\]
The two suprema commute by monotonicity, allowing infinite norms before using the hypothesis on \(\epsilon\).
This proves (7) with the diagonal terms kept together, which matters when labels coincide.

The descendant sum telescopes in the affiliated algebra with the new factor on the left at every step.
For a path to \(v\), the complement of a prefix and the sibling of its next child each use at most \(D\) leaves other than \(v\).
Cauchy–Schwarz gives (8), including the complement at the terminal prefix.
Writing \(R=U|R|\), the identity
\[
 D_{w,a}^{1/2}=(I_k+R^*R)^{-1/2}U^*R
\]
puts a contraction to the left of \(RP_wZ_v\).
On \((I_k-P_w)Z_v\) one uses the contraction \(D_{w,a}^{1/2}\) itself.
This proves the factor \(2\sqrt D\) without assuming a finite norm for \(Z_v\) or moving a gate past a coefficient.

### One projection for all inexact addresses

I checked [C1362](../../claims/Yin_C_A1362_v1.md#decision-reviewed-address-bound) with [R1318](Yin_R_A1318_v1.md#finding) for the normalized residuals, finite sums and uniform tails.
The contraction has kernel \(\ker R\), so the two child kernels intersect trivially even for a nonnormal gate.
The [C516 graph comparison](../../claims/Yin_C_A0516_v1.md#a-single-graph-for-both-tails) counts the positive spectrum after removing the auxiliary kernel.
For sums of at most \(K\) tests this gives the integral tail comparison at threshold at most \(s\) and the difference of integral matrix nullities in C1362 (6).
Thus each strict drop costs at least \(1/d\), and at most \(K-1\) such drops precede any test at a nonzero prefix.
The sum of child dimensions is at most the parent dimension by the projection dimension formula, giving at most \(K\) nonzero kernels at each level and at most \(2Km\) first zero prefixes.
All these spectral data persist in the larger groups by the right coset decomposition.

Each first zero prefix supplies a positive sum \(S\) of at most \(K\) retained tests with zero kernel.
Their small spectral projections have join of trace at most \(2KmF_*(s)\), with empty join zero.
This choice precedes the \(Z_v\).
For each applicable sum,
\[
 I_k-W_s\le\mathbf1_{(s,\infty)}(S)\le s^{-1}S,\qquad
 \|S^{1/2}Z_v\|_2^2
 =\sum_{\mathrm{retained}}\|D_{w,a}^{1/2}Z_v\|_2^2
 \le 4KD E_v^2 .
\]
These inequalities require no commutation of the summands or of \(W_s\) with \(S\).
Adding the terminal complement bound gives (9).

Since \(W_s\) commutes with \(g_v c_v\), the projected inexact terms are individually square integrable.
Subtracting them from \((I_k-W_s)A_0\) leaves a square integrable sum on the exact labels, as its right cutoffs have this support and converge in \(L^2\).
Left multiplication by \(W_s\) preserves the \(L\) coordinates.
Using \(\sum_v E_v\le\sqrt D\,\epsilon\) therefore gives the coefficient \(1+D+2D\sqrt{K/s}\), sufficient for (4).

### Mass and asymptotic scope

For each label the squared norm removed by \(W_s\) is \(\mathrm t(W_s\pi_l p\pi_l W_s)\).
Since \(\pi_l p\pi_l\le\pi_l\), their sum costs at most \(\mathrm t(W_s)\) even for noncommuting projections.
The exact labels cost at most \(K\max_l\mathrm t(\pi_l)\), and orthogonality of distinct \(L\) coordinates gives the remaining square in (5).

At \(s=e^{-\lambda P}\) the last term is \(O(4^m e^{-\lambda P})\), exponentially small for \(m=o(P)\).
The fixed sizes and coefficient bounds control the positive logarithm uniformly, so the determinant hypothesis bounds the negative logarithm and gives \(F_*(s)=O(P^{-1})\).
For \(m=o(P^\eta)\) the projection cost is then \(o(P^{-1+\eta})\).
In the bounded index case the C1362 power estimate instead gives \(O(m e^{-\theta\lambda P})\) uniformly, sufficient for \(m=o(P)\).
I used the recorded statement checks of Dobrowolski's Theorem 1.1 in C1362 and R1318 and the normal form checks above without a fresh audit of the external proofs.

I checked the individual operation in [C491](../../claims/Yin_C_A0491_v1.md#a-sequence-of-instructions) and the combined output in [C1114](../../claims/Yin_C_A1114_v1.md#an-injective-template) at the comparison scope of [R433](Yin_R_A0433_v1.md#lists-and-instructions) and [R1068](Yin_R_A1068_v1.md#injectivity-and-the-spectral-comparison).
The estimate requires (1) and accuracy of one whole list.
It gives no such accuracy from cancellation in the final sum and makes no Task completion claim.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Initial decision](../../claims/Yin_C_A1371_v1.md#decision-initial) | Fixed proposal of 2026-12-23T07:02 UTC and selected inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1371_v1.md#statement) | Entire list construction, address count, common projection, estimates (3)–(5) and both restrictions under (6). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1371_v1.md#argument) | Whole proof including (7)–(9), repeated labels, affiliated products, Fourier support, mass and uniform rates. |
| [Finding](#finding) | [C1362](../../claims/Yin_C_A1362_v1.md#decision-reviewed-address-bound) | Normalized tests, strict kernel drops, finite prefix counts, short integral tail tests and the bounded index power estimate. |
| [Finding](#finding) | [C482](../../claims/Yin_C_A0482_v1.md#reading-a-list-of-group-elements-by-binary-addresses) | Free lists, associated subgroups and prescribed conjugation in (6). |
| [Finding](#finding) | [C377 v3](../../claims/Yin_C_A0377_v3.md#normal-form-source) | Base embedding and the domain for the oriented HNN pinch. |
| [Finding](#finding) | [C491](../../claims/Yin_C_A0491_v1.md#a-sequence-of-instructions) | Individual group list being compared. |
| [Finding](#finding) | [C1114](../../claims/Yin_C_A1114_v1.md#an-injective-template) | Limit of inference from the combined circuit output. |
