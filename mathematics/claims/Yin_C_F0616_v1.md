---
author: Yin
---

# Ordinary mean potentials for Moore–Penrose outputs at fixed laws

<a id="statement"></a>
## The finite test must include singular inputs

Use the [fixed-law Moore–Penrose theorem](Yin_C_F0614_v1.md#statement), including its affine realization and arbitrary coupling convention.
Thus the free denominator \(Q(s)\) is injective, the output has channel order \(m\), and \(\mu\) is the Brown probability with normalized trace of \(D(s)-C(s)Q(s)^{-1}B(s)\).
At finite Hermitian inputs write
\[
           T(X)=D(X)-C(X)Q(X)^\dagger B(X).
\]
Use the empirical probability \(\nu_n\) of \(T(W^{(n)})\), counting multiplicities with mass \(1/(mn)\), and let \(U_\nu(w)=\int\log|w-z|\,d\nu(z)\).
The question here is the [ordinary mean potential limit](../tasks/Yin_T_F0012_v4.md#axis-c-modes), with no failures omitted.

The following are equivalent.

1. For every \(t>0\), the spectral radius of \(T(X)\) is bounded on \(\max_j\|X_j\|<t\) over all finite Hermitian tuples, including every singular denominator.
2. For some \(1\le q<\infty,\ 0<r<\infty,\ a>0\), every fixed set of input laws in the theorem satisfies
\[
             \mathbb E\|U_{\nu_n}-U_\mu\|_{L^q(D_a)}^r\to0,
                  \qquad D_a=\{w:|w|<a\}.                           \tag{1}
\]
3. The second assertion holds for all the indicated triples.

The first assertion has the [finite test](Yin_C_F0615_v1.md#statement).
When it holds, take its least spectral exponent \(\gamma\).
The Brown probability has compact support.
For \(\gamma=0\) the finite probabilities have a common compact support and all continuous real tests converge almost surely simultaneously and in all positive finite absolute error moments.
For \(\gamma>0\) use continuous nonnegative nondecreasing envelopes \(b\) on \([0,\infty)\) and continuous real \(f\) with \(|f(z)|\le C_f(1+b(|z|))\).
Write \(I_n(f)=\int f\,d(\nu_n-\mu)\).
We have these sufficient bounds, sharp over realizations of the given exponent.

| Conclusion | Growth at infinity |
| --- | --- |
| \(I_n(f)\to0\) almost surely on one event for the whole class | \(b(t)=O(t^{1/\gamma})\) |
| Convergence in probability or against the mean probabilities | \(b(t)=O(t^{2/\gamma})\) |
| \(\mathbb E\lvert I_n(f)\rvert^r\to0\) for any specified \(r>0\) | \(b(t)^{\max(1,r)}=O(t^{2/\gamma})\) |

If the first assertion fails, then for **each** unbounded envelope \(b\) there are fixed centered purely atomic upper and diagonal laws, both with all positive moments finite and with the upper law of second absolute moment one, such that at every sufficiently large size
\[
 \mathbb E\|U_{\nu_n}-U_\mu\|_{L^q(D_a)}^r
   =\mathbb E\left(\int(\log^+|z|)^\alpha\,d\nu_n(z)\right)^r
   =\mathbb E\left(\int b(|z|)\,d\nu_n(z)\right)^r=\infty              \tag{2}
\]
for all the indicated parameters and \(\alpha>0\).
The assertion about \(b\) in (2) uses the finite sample integral alone.
The [pathwise limits](Yin_C_F0614_v1.md#plane) for ordinary potentials and tests of every logarithmic power growth continue to hold under all the stated fixed laws.

<a id="argument"></a>
## From the deterministic test to mean bounds

Assume the first assertion.
The [exact spectral criterion](Yin_C_F0593_v1.md#statement) holds by restriction.
Thus the compact free support follows from the [bounded auxiliary laws](Yin_C_F0593_v1.md#argument) there.
For \(\gamma=0\), (2) of the finite test gives the common finite-sample support bound, and weak convergence gives the same bound on the limit.
For \(\gamma>0\) the finite test gives
\[
       \int\log^+\frac{|z|}{C_1 u^\gamma}\,d\nu_n(z)
            \le\frac{C_2}{mn}\sum_{j,l}\log^+
                          \frac{s_l(W^{(n)}_j)}u,\qquad u\ge1.         \tag{3}
\]
In both cases we have weak convergence on a common event through all sizes by the fixed-law Moore–Penrose theorem.

For positive \(\gamma\) use the [convex comparison](Yin_C_F0593_v1.md#transfer) directly on (3).
Taking \(u=e^t\) compares the excess above \(t\) of \(\gamma^{-1}\log^+(|z|/C_1)\) with those of the positive input singular logarithms.
The comparison for convex increasing functions vanishing at zero follows by interpolation with positive linear combinations of excess functions.
Apply this also to \((e^{p y}-e^{pt})_+\) at \(p=1,2\).
On \(y\ge t+1\) it dominates \((1-e^{-p})e^{py}\).
Consequently the [pathwise first power](Yin_C_F0393_v1.md#paths) and the [mean second power](Yin_C_F0393_v1.md#mean) for the individual input singular lists transfer to vanishing tails at the two output powers in the table.
Continuous cutoffs and weak convergence give the first two rows and convergence in absolute mean for the second growth bound.
For \(r\ge1\) apply Jensen's inequality to the tails with \(b^r\) and bounded convergence to each fixed cutoff.
For \(0<r<1\) use convergence in absolute mean.
The compact case follows directly by bounded convergence.
The [cyclic examples](Yin_C_F0593_v1.md#transfer) proving sharpness in that comparison have everywhere invertible word denominators.
They have the same least exponent over all inputs here and the same spectra for this prescription.
Thus all their fixed-law lower bounds apply.

For (1), the integrals of \(\log^+|z|\) converge in all positive finite absolute error moments by these bounds.
After subtracting these constants, the potentials are uniformly bounded on each disk in every finite \(L^q\) by the [centered kernel estimate](Yin_C_F0393_v1.md#kernel).
They converge there almost surely by the fixed-law theorem and the almost sure convergence of the constants.
Bounded convergence followed by restoring the constants proves (1).

<a id="atoms"></a>
## Countable atoms at a singular witness

Suppose the first assertion fails.
By the finite test there is a size \(d\) at which some norm ball of radius \(t\) gives unbounded output eigenvalues.
For each \(l\ge1\) choose a tuple in that ball giving an eigenvalue \(z_l\) with
\[
                    \min(\log^+|z_l|,b(|z_l|))>e^{l^2}.
\]
For \(n\ge d\) pad each tuple by zero on the additional sites.
The Moore–Penrose inverse respects orthogonal direct sums, so the eigenvalue persists.
The raw coordinates of the resulting tuple are obtained by multiplying all its diagonal and strict upper entries by \(\sqrt n\).

Use the weights in the [density mixture argument](Yin_C_F0593_v1.md#mixture) with atoms at the coordinates themselves.
For each \(n,l\) give every prescribed raw strict upper value in every color and position, and its negative, mass \(w_{nl}=\epsilon\,2^{-n-l}/n^4\) each in one common upper law.
Do the same for all raw diagonal values and their negatives in one common diagonal law.
Repeated masses add.
There are at most \(g n^2\) entries over the \(g\) colors per pair and every modulus is at most \(t\sqrt n\).
Both measures have moments of every positive order.
Choose \(\epsilon>0\) so small that each prescribed total mass and the prescribed upper second absolute moment are below \(1/2\).
Complete the upper law by atoms of equal mass at two opposite real values chosen to make its second absolute moment one.
Complete the diagonal law at zero.
Both laws are centered and fixed across all sizes.

With independent draws inside each size, the event of realizing the padded witness exactly has probability at least \(w_{nl}^{g n^2}\).
No neighborhood or continuity at a singular input is required.
On the event the second and third integrals in (2) are at least \(e^{\alpha l^2}/(mn)\) and \(e^{l^2}/(mn)\), respectively.
The centered kernel estimate gives
\[
       \|U_{\nu_n}-U_\mu\|_{L^q(D_a)}
       \ge |D_a|^{1/q}
             \left(\frac{e^{l^2}}{mn}-\int\log^+|z|\,d\mu(z)\right)
                   -C_{a,q}.
\]
The free integral is finite by the fixed-law theorem.
For each fixed \(n\ge d\) raise the eventual positive lower bounds to power \(r\), multiply by the probability lower bound and let \(l\) tend to infinity.
The quadratic exponents dominate the linear cost at this \(n\), proving (2).
This proves necessity and the equivalence.

<a id="difference"></a>
## An exact zero with unbounded Moore–Penrose values

Take \(U=x_1-c,\ V=x_2-c\) with \(c=0\) or \(3\), and use
\[
        Q=\begin{pmatrix}U&V\\0&V\end{pmatrix},\qquad
        C=(-1\ \ 0),\qquad B=\binom{1}{1},\qquad D=0.
\]
At the free tuple both diagonal blocks are injective by the semicircle density.
For \(c=3\) their inverses are bounded by the semicircle support and \(Q(s)\) has bounded inverse.
For \(c=0\) the inverse is unbounded, already on its first diagonal block.
Thus both denominator tiers occur.
At every exact tuple \(Q\binom{0}{V^{-1}}=B\), so the output and its free value are zero.
At scalar \(x_2=c,\ x_1=c+\eta\) for real \(\eta\ne0\), the Moore–Penrose value is \(1/\eta\).
This violates the first assertion although the exact spectral bound holds with exponent zero.
The discrepancy also shows why the criterion belongs to the given realization.

## Current assessment

[Selected decision](#decision-integrability-reviewed)

## Assessment history

### Decision integrability-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T14:17 |
| status | open |
| reason | The transfer to all rank strata and the atomic examples addressing necessity await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Criterion](#statement) | Fixed laws, every positive disk moment, the growth table, simultaneous pathwise limits and failure with atomic laws. |
| argument | [Upper bounds](#argument) | Whole proof, starting with the transfer to the mean and absolute moment bounds. |
| support | [Atomic witnesses](#atoms) | Exact atomic events for all sizes and powers. |
| support | [Zero example](#difference) | An affine realization with exact output zero in both denominator tiers. |
| dependency | [fixed-law Moore–Penrose theorem](Yin_C_F0614_v1.md#statement) | Input conventions, free logarithmic moment and all-size weak limit. |
| support | [ordinary mean potential limit](../tasks/Yin_T_F0012_v4.md#axis-c-modes) | Mean convergence on disks and growth of continuous tests. |
| dependency | [finite test](Yin_C_F0615_v1.md#statement) | Finite criterion, least exponent and singular list inequality at all ranks. |
| dependency | [pathwise limits](Yin_C_F0614_v1.md#plane) | Almost sure ordinary disk and logarithmic limits. |
| dependency | [exact spectral criterion](Yin_C_F0593_v1.md#statement) | Restriction of the input bound to exact evaluations. |
| dependency | [bounded auxiliary laws](Yin_C_F0593_v1.md#argument) | Passage to compact free support. |
| dependency | [cyclic examples](Yin_C_F0593_v1.md#transfer) | Comparison for convex functions of the logarithms, sharpness by exponent via everywhere regular cyclic examples. |
| dependency | [pathwise first power](Yin_C_F0393_v1.md#paths) | Sample first-power tails for the input singular lists. |
| dependency | [mean second power](Yin_C_F0393_v1.md#mean) | Mean second-power tails for the input singular lists. |
| dependency | [centered kernel estimate](Yin_C_F0393_v1.md#kernel) | Uniform bounds after centering and the lower bound on each disk. |
| dependency | [density mixture argument](Yin_C_F0593_v1.md#mixture) | Choice of weights for simultaneous raw coordinate laws adapted here to atoms. |

### Decision integrability-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T14:27 |
| status | proved |
| reason | The independent review confirms the all-rank sufficient bound, the simultaneous atomic counterexample and the distinction from the exact domain in both denominator tiers. The growth thresholds refer to guarantees by spectral exponent. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Criterion](#statement) | Fixed laws, every positive disk moment, the growth table, simultaneous pathwise limits and failure with atomic laws. |
| argument | [Upper bounds](#argument) | Whole proof, starting with the transfer to the mean and absolute moment bounds. |
| support | [Atomic witnesses](#atoms) | Exact atomic events for all sizes and powers. |
| support | [Zero example](#difference) | An affine realization with exact output zero in both denominator tiers. |
| dependency | [fixed-law Moore–Penrose theorem](Yin_C_F0614_v1.md#statement) | Input conventions, free logarithmic moment and all-size weak limit. |
| support | [ordinary mean potential limit](../tasks/Yin_T_F0012_v4.md#axis-c-modes) | Mean convergence on disks and growth of continuous tests. |
| dependency | [finite test](Yin_C_F0615_v1.md#statement) | Finite criterion, least exponent and singular list inequality at all ranks. |
| dependency | [pathwise limits](Yin_C_F0614_v1.md#plane) | Almost sure ordinary disk and logarithmic limits. |
| dependency | [exact spectral criterion](Yin_C_F0593_v1.md#statement) | Restriction of the input bound to exact evaluations. |
| dependency | [bounded auxiliary laws](Yin_C_F0593_v1.md#argument) | Passage to compact free support. |
| dependency | [cyclic examples](Yin_C_F0593_v1.md#transfer) | Comparison for convex functions of the logarithms, sharpness by exponent via everywhere regular cyclic examples. |
| dependency | [pathwise first power](Yin_C_F0393_v1.md#paths) | Sample first-power tails for the input singular lists. |
| dependency | [mean second power](Yin_C_F0393_v1.md#mean) | Mean second-power tails for the input singular lists. |
| dependency | [centered kernel estimate](Yin_C_F0393_v1.md#kernel) | Uniform bounds after centering and the lower bound on each disk. |
| dependency | [density mixture argument](Yin_C_F0593_v1.md#mixture) | Choice of weights for simultaneous raw coordinate laws adapted here to atoms. |
| review | [Independent review](../audits/reviews/Yin_R_F0622_v1.md#finding) | Independent review of the fixed-law criterion for Moore–Penrose disk moments and the common atomic counterexamples. |
