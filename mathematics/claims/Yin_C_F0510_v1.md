---
author: Yin
---

# An almost-sure Brown criterion using finitely many projected singular values per block

<a id="statement"></a>
## Exact and projective evaluations of an affine realization

Use [the independent arrays and arbitrary affine realization](Yin_C_F0418_v6.md#statement) with (L-off), (D-trunc), arbitrary coupling across sizes, and injective \(Q(s)\) in the free model.
Use \(n\) for the site count, \(m\) for output size, \(h_0\) for denominator size and
\[
      R=D-CQ^{-1}B,\qquad L_z=\begin{pmatrix}D-zI_m&C\\B&Q\end{pmatrix},
      \qquad \mu=\mu_{R(s)}^{\rm Br}.
\]
An absent denominator has size zero and determinant one.
Use the polynomial
\[
                   P_n(z)=\det L_z(W),\qquad a_n=\text{its leading coefficient}
\]
on sizes where \(P_n\ne0\) as a polynomial.
Let \(\nu_n\) be its projective root probability in degree \(mn\), with missing roots at infinity.
On \(\det Q(W)\ne0\) this is the empirical eigenvalue probability of the exact evaluation.
Write \(U_\nu(z)=\int_{\mathbb C}\log|z-y|\,d\nu(y)\) using only the finite roots or the free probability.
Use \(l\) for free normalized log determinant in the appropriate size.

Use the [algebraic two-sided flag of the numerator](Yin_C_F0418_v6.md#generic) on a fixed finite extension.
For each noisy strictly expanding diagonal block \(M_\alpha\), choose a pair of spaces as in [the almost-sure strict comparison](Yin_C_F0509_v1.md#statement) satisfying its site inclusions and at least one of its additional inclusions.
Write
\[
  \begin{split}
     p_\alpha&=2r_\alpha-1,\qquad
     C_\alpha=\pi_{X_\alpha^\perp} M_\alpha^{-1}|_{Y_\alpha^\perp},\\
     \mathcal R_n&=\frac1n\sum_\alpha J_{p_\alpha}(C_\alpha),\qquad
     \mathcal A_n=\frac1n\sum_\alpha\log B(M_\alpha),\qquad
     c_n=h_0 l(Q(s))-\frac1n\log|a_n|.
  \end{split}
\]
Here \(r_\alpha\) is the least nonzero rank of a noise coefficient in the block, \(J_k\) sums the first \(k\) positive logarithms in decreasing singular order, and \(B(M_\alpha)\) is the [prescribed minor norm](Yin_C_F0508_v1.md#statement) for the chosen spaces, distinct from the realization block \(B\).
Use just the noisy blocks in both sums.
All the allowed spaces, including level-independent choices, work on one event of probability one.

Almost surely, on the sizes in use,
\[
        m(U_{\nu_n}-U_\mu)=c_n+\mathcal A_n-\mathcal R_n+o(1),\qquad
                      \mathcal A_n=b_n+o(1)                            \tag{1}
\]
for real scalars \(b_n\).
Every \(o(1)\) in functions here is in all finite \(L^v_{\rm loc}\), \(1\le v<\infty\), of the maximum absolute error over the sheets.
On each such path, along any infinite subsequence of these sizes, the following are equivalent.

1. \(\nu_n\) converges weakly on the sphere to \(\mu\).
2. For some real scalars \(u_n\), \(\mathcal R_n-u_n\to0\) in all the stated norms.
3. For every disk centered at zero, on any one common measurable choice of sheet, the difference \(\mathcal R_n(z)-\mathcal R_n(z')\) tends to zero in product area measure on that disk squared.
   One may use just disks of positive integer radii.

For the exact evaluations the first item is equivalent to weak convergence on the plane.
In the second item one may always take for \(u_n\) the mean of \(\mathcal R_n\) on the unit disk on any common sheet selection.
Under these equivalent conditions ordinary potential convergence to \(U_\mu\) in the stated norms is equivalent to \(c_n+b_n-u_n\to0\).

There is a choice using only the given arrays.
For every noisy block take \(X_\alpha=Y_\alpha=\mathcal T_\alpha\), the eliminated site coordinates of the strict comparison, and replace \(p_\alpha\) by \(h_\alpha=\lceil400q_\alpha^2\log n\rceil\) for its channel size \(q_\alpha\).
All assertions hold with these replacements throughout.
For this choice, on either the event \(P_n\ne0\) or the event \(\det Q(W)\ne0\), the weak limit along the indicated sizes almost surely under **every** coupling is equivalent to
\[
        \sum_n \mathbb P\left\{\text{indicated event},
               \ \|\mathcal R_n-u_n\|_{L^1(D_R)}>\epsilon\right\}<\infty
                                                                         \tag{2}
\]
for all positive integers \(R\) and every \(\epsilon>0\), using the unit mean and one fixed measurable sheet.
Here \(D_R\) is centered at zero.
Condition (2) uses the same one-size laws for all couplings.
No conditional probability on a rare event is used.

Finally all weak criteria above have versions on **every sufficiently large size**, either with any prescribed positive input-noise sequence or for the [first nonzero Taylor form](Yin_C_F0418_v5.md#projective).
For the Taylor form compute the test on one sufficiently small deterministic sequence of positive input noises as specified below.
This last assertion concerns weak limits, with (1) on the noisy inputs only.
The criterion leaves open whether the residual condition is automatic for the [full almost-sure question](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg).

<a id="comparison"></a>
## Combining the blocks at the same level

Use a common sheet for all coefficients and their basis changes.
Write \(\beta\) for the log of the absolute determinant of the inverse basis factors per site as in the flag argument.
That argument supplies the flag without requiring density of the current arrays.
It uses generic substitutions for \(Q\), the characteristic polynomial, the free block factorization and the [free Schur identity](Yin_C_F0394_v1.md#proof) to give
\[
 \begin{split}
      \frac1n\log|P_n|&=\beta+\sum_{\text{all }\alpha}
                                          \frac1n\log|\det M_\alpha|,\\
   m U_\mu+h_0 l(Q(s))&=\beta+\sum_{\text{all }\alpha}q_\alpha l(M_\alpha(s)).
 \end{split}
\]
The free denominator log is finite for positive denominator size, and its weighted contribution is defined as zero if absent.
The free probability has finite positive log moment.
Whenever \(P_n\ne0\), every diagonal block is invertible over the field.
The terms of a block with no noise agree exactly, since it evaluates the same coefficient at each site.
Use (1) of the strict comparison in each noisy block, with the selected cutoff and spaces, including its scalar approximation of the prescribed minor term.
The finite number of those almost-sure statements holds on one common event under any given coupling.
A block defined over a smaller extension can be evaluated on the common one since all estimates hold over every sheet.
Now
\[
                 \frac1n\log|P_n|=m U_{\nu_n}+\frac1n\log|a_n|
\]
also for a degree deficit, including a nonzero constant polynomial.
Subtracting the free formula proves (1).
In particular on exact sizes \(|a_n|=|\det Q(W)|\), so no additional denominator comparison is needed for the weak criterion.

<a id="centering"></a>
## Differences of potentials and probability measures

The [centered logarithmic kernel](Yin_C_F0393_v1.md#kernel)
\[
                 g_y(z)=\log|z-y|-\log^+|y|,\qquad g_\infty=0
\]
is bounded and continuous from the sphere into each indicated disk norm.
Consequently the centered error
\[
               Z_n=\int g_y\,d(\nu_n-\mu)(y)
\]
is uniformly bounded in each such norm and tends to zero there under weak convergence on the sphere.
It differs from \(U_{\nu_n}-U_\mu\) by a real scalar, since the finite parts have finite positive log moments.
Subtract from (1) its average on \(D_1\), using one choice of sheet to take that average and the same number on all sheets.
The errors remain small in the stated norms.
Thus the first item implies the second with the asserted mean, and the second implies the third by integration.

For the converse use the chosen sheet in (1).
The third item gives \(Z_n(z)-Z_n(z')\to0\) in product area measure on each disk squared.
By the uniform \(L^2\) bound this gives convergence in \(L^1\) there.
Averaging over \(z'\) proves convergence to zero of \(Z_n\) minus its disk mean in \(L^1\) on the disk.
As in [the two-level argument](Yin_C_F0418_v1.md#two), the distributional Laplacian against smooth compactly supported tests inside the disk gives convergence of the measure tests because
\(\Delta g_y=2\pi\delta_y\) for finite \(y\) and \(\Delta g_\infty=0\).
This proves vague convergence on the plane by uniform approximation, and the limit has full mass.
Continuous compact cutoffs with integrals arbitrarily close to one under \(\mu\) then give weak convergence on the sphere and, when all measures are planar, on the plane.
The criterion for ordinary potentials follows immediately by (1), with necessity already by integration on one disk.

In the site-only choice all tests in (2) are measurable in the single-size data by the site construction and integration, with arbitrary extension off the indicated event.
The singular logarithms are integrable on disks by the algebraic estimates in the strict comparison.
Summability gives convergence of the indicated centered errors almost surely by countable tolerances and the first Borel–Cantelli lemma.
This implies the third item along the required sizes.
Conversely, under the independent coupling of the sizes, divergence of even one series gives infinitely many violations almost surely by independence, contradicting necessity with the indicated unit mean.
Finitely many initial sizes may be ignored.

<a id="noise"></a>
## A summable approximation for the first Taylor form

Use \(W(t)=(W+tG)/\sqrt{1+t^2}\) with an independent normalized GUE tuple at each size, with arbitrary coupling across sizes of the joint data retaining their one-size law.
For any positive deterministic sequence \(t_n\) the [input noise argument](Yin_C_F0418_v6.md#limits) verifies both array conditions and almost-sure denominator invertibility at every sufficiently large size.
Thus the results apply.
In the all-couplings assertion (2), the probability is computed on the noisy inputs and the indicated event is automatic up to null sets eventually.

Fix a bounded metric for weak convergence on the sphere.
At fixed sufficiently large \(n\) the empirical probability at \(W(t)\) tends almost surely to the probability of the first nonzero Taylor form as \(t\downarrow0\), as in the cited projective construction.
Choose deterministic \(0<t_n<1/n\) so small that the probability of a distance larger than \(1/n\) is below \(n^{-3}\).
This choice uses only single-size laws.
Consequently under every coupling the two probabilities have distance tending to zero almost surely.
This transfers the pathwise equivalences for weak convergence.
It also transfers (2) under the quantifier over all couplings of the joint data since independently coupled pairs are available for necessity.
The leading form is exactly the original homogeneous form on \(P_n\ne0\).
Under the weak criterion the mass at infinity vanishes, by the same continuous cutoffs, and moving that mass to zero gives a planar weak limit.

## Current assessment

[Selected decision](#decision-residual-reviewed)

## Assessment history

### Decision residual-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-16T02:18 |
| status | open |
| reason | The free and finite basis factors cancel identically. Subtracting one disk average isolates the sum of the projected losses even on exact sizes with a degenerate principal block. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Residual criterion](#statement) | Projective and exact weak convergence, ordinary potentials, all couplings and input approximations. |
| argument | [Strict blocks](#comparison) | Proof beginning with the common flag, block determinants and the leading coefficient. |
| support | [Two levels and centering](#centering) | Equivalence on sample paths and summability in the site-only case. |
| support | [Projective approximation](#noise) | One-size probability control summable for every coupling. |
| dependency | [The independent arrays and arbitrary affine realization](Yin_C_F0418_v6.md#statement) | Input and realization conventions. |
| dependency | [Algebraic two-sided flag of the numerator](Yin_C_F0418_v6.md#generic) | Existence of the common flag and the free and finite block identities. |
| dependency | [The almost-sure strict comparison](Yin_C_F0509_v1.md#statement) | Both cutoffs, permissible spaces, local comparison and scalar approximation. |
| dependency | [Prescribed minor norm](Yin_C_F0508_v1.md#statement) | Definitions and exterior degree conventions. |
| dependency | [First nonzero Taylor form](Yin_C_F0418_v5.md#projective) | First nonzero form and fixed-size continuity. |
| support | [Full almost-sure question](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Scope of the residual question. |
| dependency | [Free Schur identity](Yin_C_F0394_v1.md#proof) | Affiliated determinant identity and positive log moment. |
| dependency | [Centered logarithmic kernel](Yin_C_F0393_v1.md#kernel) | Continuity into all finite disk norms including at infinity. |
| dependency | [The two-level argument](Yin_C_F0418_v1.md#two) | Laplacian applied to differences of centered potentials. |
| dependency | [Input noise argument](Yin_C_F0418_v6.md#limits) | Preservation of the model and eventual invertibility. |

### Decision residual-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-16T02:23 |
| status | proved |
| reason | The established strict comparison applies on every size with nonzero numerator polynomial. Basis cancellation and the continuous centered kernel give the residual criterion. The independent review checked the pathwise, projective and summability implications. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Residual criterion](#statement) | Projective and exact weak convergence, ordinary potentials, all couplings and input approximations. |
| argument | [Strict blocks](#comparison) | Proof beginning with the common flag, block determinants and the leading coefficient. |
| support | [Two levels and centering](#centering) | Equivalence on sample paths and summability in the site-only case. |
| support | [Projective approximation](#noise) | One-size probability control summable for every coupling. |
| dependency | [The independent arrays and arbitrary affine realization](Yin_C_F0418_v6.md#statement) | Input and realization conventions. |
| dependency | [Algebraic two-sided flag of the numerator](Yin_C_F0418_v6.md#generic) | Existence of the common flag and the free and finite block identities. |
| dependency | [The almost-sure strict comparison](Yin_C_F0509_v1.md#statement) | Both cutoffs, permissible spaces, local comparison and scalar approximation. |
| dependency | [Prescribed minor norm](Yin_C_F0508_v1.md#statement) | Definitions and exterior degree conventions. |
| dependency | [First nonzero Taylor form](Yin_C_F0418_v5.md#projective) | First nonzero form and fixed-size continuity. |
| support | [Full almost-sure question](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Scope of the residual question. |
| dependency | [Free Schur identity](Yin_C_F0394_v1.md#proof) | Affiliated determinant identity and positive log moment. |
| dependency | [Centered logarithmic kernel](Yin_C_F0393_v1.md#kernel) | Continuity into all finite disk norms including at infinity. |
| dependency | [The two-level argument](Yin_C_F0418_v1.md#two) | Laplacian applied to differences of centered potentials. |
| dependency | [Input noise argument](Yin_C_F0418_v6.md#limits) | Preservation of the model and eventual invertibility. |
| review | [Independent review](../audits/reviews/Yin_R_F0514_v1.md#finding) | All assertions using the strict comparison now adopted at its reviewed scope. |
