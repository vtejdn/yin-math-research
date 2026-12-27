---
author: Yin
---

# Retaining diagonal signals in the matrix estimate for general entry laws

<a id="statement"></a>
## One additional list with no diagonal subtraction

For [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) use [the successive matrix estimate](Yin_C_F0778_v1.md#statement).
In some of the physical column tests the final direct coefficient itself lies in a fixed-dimensional space of diagonal matrices.
Projecting this coefficient onto the allowed diagonal errors would discard the entire signal.
We add a last step, retaining the previous corrections.
The last step and the approximation of the laws were developed for Yin on 2026-12-27.

Use the same finite independent records, bounded rank changes and conditional column bounds through any fixed number \(s\) of ordinary steps.
The number of matrices is bounded.
Write \(A(c)\) for the combined corrected matrices at these steps and \(X_-=X_s,\ T_-=T_s\) at positive ridge \(\tau\).
Now take any fixed bounded number of deterministic diagonal matrices
\[
             D_\nu=\operatorname{diag}f_\nu,\qquad
                   \max_{i,\nu}\sqrt{(T_-)_{ii}}\,|f_\nu(i)|\le C .
\]
They can depend on all preceding numerical choices and thus also on \(\tau\).
Include a zero matrix if needed.
All bounds including the one just displayed are uniform in the ridge and size.
Assume the fixed-size rescaled boundedness in that estimate for the ordinary steps along the sequence of ridges in use.

Given a small trace allowance \(\zeta>0\), use the ordinary steps with loss at most \(\zeta/2\) and a [final step](#step) with a further loss at most \(\zeta/2\).
Use \(X,T\) for the new matrices with \(T_{ii}=\mathbb E X_{ii}\) and write \(|A|_2=\|A\|_{\rm HS}/\sqrt n\).
At each fixed size take limits on a subsequence common to all outcomes and the finite lists,
\[
 \begin{split}
       a_i&=\lim\sqrt{T_{ii}},&
       J&=\lim X^{1/2}T^{-1/2},\\
       \widetilde A(c)&=\lim T^{1/2}A(c),&
       \widetilde D(w)&=\lim T^{1/2}\sum_\nu w_\nu D_\nu,\\
       v(c)^2&=\lim\mathbb E|X_-^{1/2}A(c)|_2^2,&
       v_{\rm d}(w)&=|\widetilde D(w)|_2 .
 \end{split}                                                         \tag{1}
\]
In particular the first size \(v\) uses the **preceding** step.
The two seminorms and the \(a_i,\widetilde D_\nu\) are deterministic.
We have \(\sum_i(1-a_i^2)\le\zeta n\) and on every outcome
\[
      \|J\|\le C_*,\qquad \|J\widetilde A(c)\|\le C_* v(c),\qquad
                       \|\widetilde D(w)\|\le C_* v_{\rm d}(w).        \tag{2}
\]
For \(0<\alpha\le1\) write \(\ell_\alpha(L)\) for the \(\lceil\alpha n\rceil\)-th largest absolute diagonal entry of a diagonal matrix \(L\).
For any prescribed polynomial number of pairs of deterministic diagonal spaces of bounded dimension and diagonal unitary matrices \(U\), except with probability at most \(e^{-c_*n}\) one has
\[
       |J-I|_2^2\le 6\zeta,\qquad
    \#\big\{k: s_k\big(J(\widetilde A(c)U+L)\big)
             \ge c_*\max\big(v(c),\ell_\alpha(L)\big)\big\}\ge c_*n   \tag{3}
\]
simultaneously for all coefficients and for every \(L\) in its indicated space with positive maximum in (3).
For \(L=\widetilde D(w)\) one may replace the size in (3) by \(\max(v(c),v_{\rm d}(w))\) with the same type of constants, including these spaces among the prescribed ones.
The constants can depend on the fixed bounds and allowances, including \(\alpha\), and the estimates hold at sufficiently large sizes.
The numerical limits can be taken before specifying the spaces.
The assertion also has [a version for arbitrary laws](#laws) with \(J\) an existential witness and the sizes defined by limiting numerical forms.

<a id="argument"></a>
<a id="step"></a>
## A last comparison contraction

Use [the successive minimization (106)](Yin_C_F0778_v1.md#successive-choice) once more but with the new residuals prescribed to equal \(D_\nu\).
There is no projection onto earlier directions or subtraction of diagonal terms in this step.
Use parameters \(\lambda,\eta>0\) small enough as specified below, with \(b\) denoting the number of these new matrices.
Minimize the same objective over the positive definite matrices \(X\) for the outcomes and one positive definite \(b\)-square matrix \(G\).
Existence follows from the same coercivity estimate, using \(X_-^{-1}\ge I\) in the linear term in \(X\).
The unchanged first and last stationary equations are
\[
 X=(X_-^{-1}+\lambda T^{-1}+\mathcal D\mathcal D^*)^{-1},\qquad
          \tau I+\mathbb E(\operatorname{Tr}(D_j^* X D_k))_{jk}
                         =\eta n G^{-1},
 \qquad
      \mathcal D=[D_1\ \cdots\ D_b]\,(G^{1/2}\otimes I).
\]
Thus \(0<X\le X_-,\ T\le T_-\) and \(J_\tau=X^{1/2}T^{-1/2}\) has norm at most \(\lambda^{-1/2}\).
For \(D(w)=\sum w_\nu D_\nu\), the operator inequality for the concatenation \(X^{1/2}\mathcal D\) gives
\[
       \|X^{1/2}D(w)\|^2\le \|G^{-1/2}w\|^2
             =\eta^{-1}\left(|T^{1/2}D(w)|_2^2+
                                      \frac{\tau}{n}\|w\|^2\right).
\]
On each coordinate vector the expectation of the squared norm on the left before taking the operator norm is the squared modulus of that entry of \(T^{1/2}D(w)\).
Hence the same inequality holds for \(\|T^{1/2}D(w)\|^2\).
No positive ridge estimate without the last additive term is needed.

Put \(V=X^{1/2}X_-^{-1/2}\), a contraction.
By multiplying the stationary equations and taking traces,
\[
            \mathbb E\operatorname{Tr}(I-V^*V)
                                    \le(\lambda+b\eta)n .
\]
This bounds \(\operatorname{Tr}(T_--T)\) as well.
Take \(\lambda+b\eta\le\zeta/2\), with a further decrease below.
The rank changes of \(X^{-1},X\) remain bounded, since the current diagonal matrices are deterministic.
The normalized trace of \(V^*V\) concentrates about its mean with exponentially small failure for every fixed tolerance.
Indeed integrate over \(0<t<1\) the positive inertia index of \(X_-^{-1}-tX^{-1}\), which gives the trace of \(X^{1/2}X_-^{-1}X^{1/2}\).
The inertia changes by bounded rank under one record change.
Use [the bounded difference argument for normalized traces](Yin_C_F0778_v1.md#mean-concentration).

<a id="limit"></a>
## Passing both signals to the final weights

At fixed \(n\), (1) can be taken simultaneously by compactness, including limits for \(T_-,X_-\) and \(V\).
Indeed the new rescaled diagonal entries are bounded since \(T\le T_-\).
The original rescaled inputs and the earlier corrections are bounded by hypothesis and (103) of the successive estimate, and multiplication by \(T^{1/2}T_-^{-1/2}\) preserves those bounds.
Include this diagonal contraction among the convergent quantities.
The old upper bound and the new diagonal bound at the limit give (2), since
\[
             J\widetilde A(c)
                    =(\lim V)\big(\lim X_-^{1/2} A(c)\big).
\]
In particular this identity holds even when some \(a_i=0\).

For (3) first take the lower count for the projected matrices **against any prescribed diagonal** in the [old retained list argument](Yin_C_F0778_v1.md#successive-test).
At each positive ridge use the deterministic diagonal spaces for \(T^{-1/2} L U^*\).
The count is uniform for them since the number and dimensions have the stated bounds, independently of the size of their entries.
Use the retained list before its transfer to the original coefficients.
With exponentially small failure a fixed positive fraction \(\beta\) of singular values are at least \(\beta\) times the norm of the retained coefficient vector, uniformly in those directions and diagonals.
This \(\beta\) is fixed by the previous steps.
If the retained list is empty the corresponding assertion is vacuous.
Choose \(\lambda,\eta\) above so small in terms of this previous bound that, with exponentially small failure, fewer than \(\beta n/2\) singular values of \(V\) are below \(1/2\).
This follows from the trace estimate and its concentration.
Multiplication by \(V\) therefore preserves the lower count with \(\beta/2\) in place of \(\beta\), by restricting inputs to the inverse image of the good right singular subspace of \(V\).

Use now [the old approximation (107) and its limit](Yin_C_F0778_v1.md#successive-limit).
The contracted error is at most \(C\sqrt{\tau/n}\|c\|\) before and after \(V\).
The norm of the limiting retained coefficient vector is comparable to \(v(c)\) by the two inequalities following (107).
Fixing the set of successful outcomes along a further subsequence is possible at this finite size and does not change any numerical limits.
It follows by singular value continuity and right multiplication by \(U\) that
\(J(\widetilde A(c)U+L)\) has at least \(c_1 n\) singular values at least \(c_1 v(c)\) for every \(v(c)>0\).
The same set works for all \(c,L\), since every inequality at positive ridge used the entire prescribed spaces and convergence is simultaneous on the finite lists.
The relevant preimage of \(L\) was taken at positive ridge, so no inverse of a zero limiting weight is involved.

For the other signal use \(\mathbb E\|Je_i\|^2=1\) and \(\|J\|\le\lambda^{-1/2}\).
The changes of \(J^*J\) have uniformly bounded rank when one record changes, by closedness from \(T^{-1/2}X T^{-1/2}\) at positive ridge.
As in [the large set test](Yin_C_F0778_v1.md#signal), the normalized traces of \(\pi_S J^*J\pi_S\) concentrate simultaneously for all the sets \(S=\{i:|L_{ii}|\ge z\}\) in the prescribed spaces, with \(z\) free.
These sets have polynomial cardinality as a family by [the sign bound](Yin_C_F0773_v2.md#signs) in bounded dimension.
For \(|S|\ge\alpha n\), we have \(\|J\pi_S\|_{\rm HS}^2\ge |S|/2\) with the required probability.
This gives a fixed positive fraction of singular values of \(JL\) above a fixed positive multiple of \(z\) for \(z>0\), by the norm bound on \(J\) and restriction to those columns.
When \(v(c)\) is a sufficiently small multiple of \(\ell_\alpha(L)>0\), subtract the upper bound in (2) from this count's threshold.
Otherwise use the preceding retained count.
This proves the singular count of (3).
For \(L=\widetilde D(w)\) with \(v_{\rm d}(w)>0\), at least a fixed positive fraction of its diagonal entries have modulus at least \(v_{\rm d}(w)/2\).
Indeed the mean square is \(v_{\rm d}(w)^2\) and the maximum is bounded by (2).
Use a sufficiently small fixed fraction for this part of the proof.
The zero direction vanishes identically.
It follows also that a basis orthonormal in this diagonal seminorm on the quotient has bounded sup norms on the weighted profiles.

Finally \(|X^{1/2}-I|_2^2\le n^{-1}\operatorname{Tr}(I-X)\).
The limit of the right side is at most \(3\zeta/2\) with exponentially small failure by bounded rank changes and the trace loss.
With \(T_0=\operatorname{diag}(a_i^2)\), the expectation of \(|J(I-T_0^{1/2})|_2^2\) is \(n^{-1}\sum_i(1-a_i)^2\le\zeta\).
This squared norm has the same concentration bound by the bounded rank changes of \(J^*J\).
Since \(J T_0^{1/2}=\lim X^{1/2}\), the two terms in \(J-I\) prove the first estimate in (3).

<a id="laws"></a>
## Finite approximations and a limiting witness

The following version allows general independent upper laws.
At each size use finite-record approximations on a common probability space, with the hypotheses of the finite construction and constants uniform in the approximation.
Take the ridge limit first in each approximation.
Assume the numerical data admit a common converging subsequence at fixed size, including the row weights, diagonal profiles, both squared seminorm matrices and any additional bounded numerical specifications being retained.
Require also pointwise almost sure convergence along this subsequence of the raw rescaled matrices \(\widetilde A_{lj}\), on all the finitely many indices.
No convergence of \(J\) in probability is required.

Use as sizes the limits of the two numerical forms, without asserting an expectation identity for a selected limiting witness.
Then the bounds (2) and (3) hold with the same constants for a witness \(J\) on a set of probability at least \(1-e^{-c_* n}\) for each prescribed collection of deterministic spaces and unitary multipliers.
The upper bounds (2) alone admit a witness almost surely.
Indeed one can use the prescribed limiting spaces already at every approximation, including the limiting unitary multipliers and the span of the final limiting direct diagonal list.
For the direct assertion also use the direct lists at each approximation.
Take the limsup of the measurable good events, which has at least the stated probability.
At each outcome in that limsup take a converging subsequence of the bounded witnesses along the successes.
Pass to the limit at that outcome for all the inequalities with positive limiting thresholds, by continuity of singular values and of the numerical sizes.
The same subsequence works for all coefficients and prescribed diagonals.
For the upper bounds alone one can start with the whole approximating sequence.
This use as a witness is compatible with [the raw conditional test](Yin_C_F0770_v1.md#statement), which does not condition on such a choice.
If an actual measurable choice is needed at fixed size, the witness conditions for finite lists can equivalently be written with real polynomial quantifiers by [the finite-dimensional convention](Yin_C_F0583_v1.md#convention).
All discontinuous events used in the approximation are imposed on the approximating members themselves.

Here is a sufficient condition for the approximation hypotheses in the upper entry setting.
Allow finitely many site arrays \(Y_\nu\) with entries given by numerical data and functions of the individual unordered pairs, with the two orientations possibly coupled.
Require independence between the records of different unordered pairs, and
\[
                        \max_{p,\nu}\mathbb E\|Y_\nu e_p\|^2\le C .
\]
Deterministic matrices with this bound are also allowed.
Suppose the inputs at each step are sums of a bounded number of terms
\[
             \operatorname{diag}(f)Y_\nu\operatorname{diag}(g)
\]
with \(g\) bounded in sup norm and \(f\) bounded in sup norm after multiplication by the square root of the preceding \(T\).
The functions are numerical and can vary with preceding choices.
The same previous-weight bound is used for the last diagonal list.
These bounds must hold uniformly also for the approximating construction.
A fixed restriction to prescribed rows or columns can be included in the multipliers.

Quantize the finite tuple of functions on each unordered pair jointly, truncating first, with meshes tending to zero.
Use values with component moduli bounded by the original moduli plus \(1/n\), so the conditional column bounds remain uniform by the triangle inequality.
One may keep a conjugate reflection exact by defining it after the quantization.
The same procedure can keep any other required exact linear combinations by quantizing the underlying list first, provided the indicated uniform column bounds continue to hold.
Grouping by the smaller endpoint gives the bounded rank changes for all these input matrices.
The previous bound on \(\|X_-^{1/2}T_-^{-1/2}\|\) at the corresponding step gives (102) for each term.
The fixed input arrays at each finite approximation have bounded entries at that size, and the later row weights only decrease.
Thus the required rescaled boundedness for the ridge limit holds.
Also the numerical squared forms are bounded by (102), the minimizing projection and the bounded-coefficient approximation (107) in the ordinary steps, and the displayed profile bound in the final step.
At fixed size the weighted left profiles, right profiles, weighted diagonal corrections and other bounded numerical specifications all admit a common convergent subsequence.
The finite products then give the claimed pointwise convergence of the rescaled raw matrices since the underlying array entries converge.
No continuity of an indicator defining one of the original pair functions is needed when quantizing the functions themselves.

In this example any additional identity required of the physical matrices must hold on the original law or pass by the indicated limits.
The witness construction alone gives no identity on unrecorded components of an entry.

## Current assessment

[Selected decision](#decision-diagonal-signal-reviewed)

## Assessment history

### Decision diagonal-signal-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T16:25 |
| status | open |
| reason | The proposed final comparison contraction is chosen without projecting the direct diagonal onto earlier directions. The limiting witness for general laws and both singular counts await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Final diagonal list and the old costs](#statement) | Both signal counts and witness bounds after the extra step and passage to the indicated general entry laws. |
| argument | [Final step](#argument) | Relative trace loss without projecting away any new diagonal. |
| argument | [Both signals](#limit) | Lower count via the earlier retained directions, upper norm, weighted list and trace distance. |
| argument | [General laws](#laws) | Order of the limits, measurable successful sets and a sufficient column hypothesis. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular sample setting. |
| dependency | [the successive matrix estimate](Yin_C_F0778_v1.md#statement) | Ordinary finite-record steps and regularization convention. |
| dependency | [the successive minimization (106)](Yin_C_F0778_v1.md#successive-choice) | Optimization at the final step and relative trace bound. |
| dependency | [the bounded difference argument for normalized traces](Yin_C_F0778_v1.md#mean-concentration) | Finite-record concentration by changes of rank. |
| dependency | [old retained list argument](Yin_C_F0778_v1.md#successive-test) | Lower count for the preceding directions and prescribed diagonal spaces. |
| dependency | [the old approximation (107) and its limit](Yin_C_F0778_v1.md#successive-limit) | Transfer to all original coefficients at zero ridge. |
| dependency | [the large set test](Yin_C_F0778_v1.md#signal) | Large diagonal entries on prescribed sets. |
| dependency | [the sign bound](Yin_C_F0773_v2.md#signs) | Counting all large sets including equality. |
| support | [the raw conditional test](Yin_C_F0770_v1.md#statement) | Use as a witness only. |
| dependency | [the finite-dimensional convention](Yin_C_F0583_v1.md#convention) | Quantifier convention for optional measurable selections. |

### Decision diagonal-signal-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T16:30 |
| status | proved |
| reason | Independent review verifies the two consecutive contractions, large-coordinate test, distance estimate and passage to the limiting witness. I adopt the uniform count for each prescribed family separately, with the numerical limiting sizes for general laws. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Final diagonal list and the old costs](#statement) | Both signal counts and witness bounds after the extra step and passage to the indicated general entry laws. |
| argument | [Final step](#argument) | Relative trace loss without projecting away any new diagonal. |
| argument | [Both signals](#limit) | Lower count via the earlier retained directions, upper norm, weighted list and trace distance. |
| argument | [General laws](#laws) | Order of the limits, measurable successful sets and a sufficient column hypothesis. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular sample setting. |
| dependency | [the successive matrix estimate](Yin_C_F0778_v1.md#statement) | Ordinary finite-record steps and regularization convention. |
| dependency | [the successive minimization (106)](Yin_C_F0778_v1.md#successive-choice) | Optimization at the final step and relative trace bound. |
| dependency | [the bounded difference argument for normalized traces](Yin_C_F0778_v1.md#mean-concentration) | Finite-record concentration by changes of rank. |
| dependency | [old retained list argument](Yin_C_F0778_v1.md#successive-test) | Lower count for the preceding directions and prescribed diagonal spaces. |
| dependency | [the old approximation (107) and its limit](Yin_C_F0778_v1.md#successive-limit) | Transfer to all original coefficients at zero ridge. |
| dependency | [the large set test](Yin_C_F0778_v1.md#signal) | Large diagonal entries on prescribed sets. |
| dependency | [the sign bound](Yin_C_F0773_v2.md#signs) | Counting all large sets including equality. |
| support | [the raw conditional test](Yin_C_F0770_v1.md#statement) | Use as a witness only. |
| dependency | [the finite-dimensional convention](Yin_C_F0583_v1.md#convention) | Quantifier convention for optional measurable selections. |
| review | [Independent review](../audits/reviews/Yin_R_F0786_v1.md#finding) | Independent review of the last diagonal signal and the limiting matrix test for general laws. |
