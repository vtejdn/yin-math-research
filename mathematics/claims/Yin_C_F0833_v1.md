---
author: Yin
---

# Exactly one possible small singular value in the longer centered chain

<a id="statement"></a>
## A test on the unmodified matrix and a rank-one regularization

For [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) take the [twenty-five original letters](Yin_C_F0821_v1.md#statement) with \(X=W_1\), \(Z=W_3-W_4\), \(Y=\sum_{j=1}^{24}W_j-24W_{25}\).
Thus each real symmetric letter has independent centered Bernoulli entries \(a(M-p)\) on strict upper pairs, zero diagonal, \(p\asymp(\log n)/n\) and \(a=(np(1-p))^{-1/2}\).
Keep independence between letters within each size and any cross-size coupling.
For every fixed \(t>0\) put \(F_n=R_t=W_9-C(S_tQ)^\dagger S_t B\), including the unscaled choice \(t=1\).
Write \(\mu\) for the common free Brown probability and \(U_\mu\) for its potential with kernel \(\log|z-y|\).
For \(s_i(z)=s_i^\uparrow(zI-F_n)\) in increasing order define, off the finite spectrum,
\[
  U_n(z)=\frac1n\log|\det(zI-F_n)|,\qquad
  e_n(z)=\frac1n\log^-s_1(z),\qquad \log^-x=\max(0,-\log x).
\]
Then almost surely in every finite local \(L^q\), \(q\ge1\),
\[
                U_n+e_n\ \longrightarrow\ U_\mu .                     \tag{1}
\]
Moreover, for every \(h=o(n)\) on each such path,
\[
                 \frac1n\sum_{i=2}^{h+1}\log^-s_i\to0                 \tag{2}
\]
in all these local norms.
These estimates concern area, allowing exceptional spectral levels.
In particular the uncorrected almost sure weak Brown limit is equivalent to \(e_n\to0\) almost surely in local area measure.
At the original weight one can therefore test the smallest singular value of the actual output directly.

Let \(g_n\) have independent centered circular Gaussian entries of variance \(1/n\), independent of the original data at each size.
For any deterministic \(0<\alpha_n\le1\) set
\[
           F_n'=F_n+\alpha_n g_n g_n^*,\qquad b_n=\log(1/\alpha_n).
\]
With \(U_n'\) the ordinary potential of \(F_n'\), almost surely in the same local norms,
\[
              U_n'+\min(e_n,b_n/n)\longrightarrow U_\mu .             \tag{3}
\]
Thus every \(b_n=o(n)\) suffices for almost sure convergence of the corrected probabilities and ordinary potentials, including choices with \(\alpha_n\to0\).
The correction has norm tending to zero in the latter case.
Every continuous spectral test of polynomial growth then converges almost surely as well.
If \(\liminf b_n/n>0\), almost sure weak convergence of the corrected matrices is equivalent to that of the originals.
This last equivalence leaves the uncorrected limit open.
For all the indicated amplitudes the errors \(U_n'-U_\mu\) and the original \(e_n\) converge to zero in every positive finite moment of each finite disk norm.

The final construction implements (3) by a [single fixed affine realization](#realize) and three additional Hermitian letters, with the original free value even when the sequence of amplitudes tends to zero arbitrarily slowly.

<a id="argument"></a>
## A reference differing in one direction

Use the [kernel columns and solution maps](Yin_C_F0821_v1.md#reference), with \(K\) an orthonormal basis of \(\ker Q\) and \(L_1=K+V\) a basis of \(\ker Q^*\).
Here \(V\) occupies only the last three channels, and \(L_t=K+tV\).
Use the [sparse version of the columns](Yin_C_F0822_v1.md#argument) to put
\[
        \widehat L_t=K+t\widehat V,\qquad
        H_t=L_1^*L_t,\qquad \widehat H_t=L_1^*\widehat L_t .
\]
Thus \(L_t-\widehat L_t\) has rank at most one and norm \(O_t(n^{-\delta/2}\sqrt{\log n})\) eventually almost surely for some fixed \(\delta>0\).
Indeed the common term is \(tap\, f b\) there, and the basis of the kernel of the difference stack uses at most \(2n^{1-\delta}\) sites by [the column count](Yin_C_F0820_v1.md#columns) and [injectivity on the rest](Yin_C_F0820_v1.md#singular).
The letter norms and the four lists above are bounded on those paths, \(H_t=I+tV^*V\succeq I\), and \(\|\widehat H_t^{-1}\|\le2\) eventually for nonempty lists.

Define the reference
\[
      A_n=W_9-C T_0\big(I-\widehat L_t\widehat H_t^{-1}L_1^*\big)B ,
\]
using any value on exceptional sizes without the inverse.
Here \(T_0\) solves the reference equation with residual in \(\operatorname{ran} K\).
Using \(L_t,H_t\) instead gives the exact \(F_n\), since the projected right side in each formula belongs to \(\operatorname{ran}Q\).
The identity
\[
 L_t H_t^{-1}-\widehat L_t\widehat H_t^{-1}
   =(I-\widehat L_t\widehat H_t^{-1}L_1^*)
                         (L_t-\widehat L_t)H_t^{-1}
\]
and the [inverse estimates and formulas](Yin_C_F0826_v1.md#tests) give
\[
      \operatorname{rank}(F_n-A_n)\le1,\qquad
             \|F_n-A_n\|\le n^{-\delta/2+o(1)}                         \tag{4}
\]
eventually almost surely.
Indeed \(\|T_0\|\le n^{o(1)}\) by the last three triangular equations and the bound on \(A^\dagger\) for the leading block of \(Q\).
This use of the letter \(A_n\) for the output reference is separate from that block \(A\).

The eigenvalue probabilities of \(A_n\) tend weakly almost surely to \(\mu\), with convergence of the ordinary potentials in every finite local power.
At \(t=1\) this is [the sparse border limit (14)](Yin_C_F0822_v1.md#principal).
Here are the changes for any fixed \(t>0\).
Use \(\widehat L_t\) in the upper right border with the same insertion into the numerator, retaining \(K^*\) in the lower left border after extraction of the denominator channels.
The complementary square is invertible by the preceding corrected-source equation, and its Schur complement is \(A_n-zI\).
Its determinant has modulus \(\det_+(\Gamma^*\Gamma)|\det\widehat H_t|\) by the [complementary column calculation](Yin_C_F0821_v1.md#polynomial).
The normalized log of this modulus has the same limit as before since the list width is \(o(n)\) and both \(\widehat H_t\) and its inverse are bounded.
The [exposure of the support](Yin_C_F0822_v1.md#exposure) determines both lists on exactly the same data.
The nonzero entries of the last three channels of the new list are multiplied by a fixed scalar.
The cross blocks, the strict ordinary pencil and its letter twenty-four increments are unchanged.
All extra entries are still in the principal block, independent of the remaining marks conditionally, bounded eventually on the actual paths and constant in the spectral variable.
Thus the small invertibility change on the principal block can be made anew on the finite sample space.
The two projection bounds, degree estimates on bordered minors and regularization comparison of the cited proof use only those properties.
They give the same weak limit and then the same ordinary limit by the complementary determinant and upper estimate.

<a id="loss"></a>
## Passing from the reference to the smallest singular value

For a matrix \(M\) of order \(n\), write \(P_M(z),D_M(z)\) for the normalized sums of the positive and negative logarithms of the singular values of \(zI-M\), respectively.
Here the negative logarithm means \(\log^-\).
The ordinary potential equals \(P_M-D_M\).
For \(F_n,A_n\) all positive singular moments are bounded along almost every path by the inverse moment estimates and (4).
For \(A_n\) this also follows from the singular value perturbation inequality.
Hence the positive logarithms are uniformly integrable on each such path for shifts on a fixed disk, and the functions \(P_M\) are uniformly bounded there.
By [weak singular convergence](Yin_C_F0477_v1.md#arrays) for \(F_n\) and interlacing for \(A_n\), both have the same weak singular limit for almost every level on almost every path, that of the corresponding free shift.
Thus the two functions \(P_M\) converge to its positive log integral in every finite local power.

The ordinary limit for \(A_n\) shows that \(D_{A_n}\) converges locally in these norms to the free negative log integral by the Brown identity.
Consequently
\[
           n^{-1}J_h((zI-A_n)^{-1})\longrightarrow0
                       \quad\text{in every finite local power}
\]
for every \(h=o(n)\), with \(J_h\) the sum of the \(h\) largest positive log singular values.
Indeed truncate \(\log^-\) at a fixed height \(j\), using its continuous extension with value \(j\) at zero.
This part costs at most \(jh/n\).
The full normalized excess beyond \(j\) converges in each local norm by the preceding limit and bounded convergence on the truncated terms.
The limiting excess tends to zero as \(j\) increases by domination by the free negative log integral, which belongs to every finite local power by the same argument.
By rank-one interlacing (4), the sum in (2) divided by \(n\) is at most the last displayed quantity.
Also
\[
 D_{A_n}(z)-n^{-1}J_2((zI-A_n)^{-1})
                     \le D_{F_n}(z)-e_n(z)\le D_{A_n}(z).
\]
Indeed each increasing singular value of the original shift after the first lies between the reference values one index before and one index after, using only the lower comparison at the last index.
This proves (1) and (2).

The [correlated comparison](Yin_C_F0832_v1.md#statement) with identical Gaussian lists, \(k=1\) and \(d_1=\alpha_n\), gives
\[
                U_n'-U_n-(e_n-b_n/n)^+\to0
                            \quad\text{in local area measure}
\]
almost surely.
Thus (3) follows first in that mode.
On almost every path \(\|g_n\|\) is eventually bounded by Gaussian concentration, for example by exponential Markov on the sum of its squared coordinates.
The output \(F_n'\) therefore also has bounded singular moments of each fixed order along that path.
For all three matrices these bounds give bounded eigenvalue moments of each fixed positive order by the [even-power trace inequality](Yin_C_F0826_v1.md#tests) and Hölder.
Thus all their ordinary potentials have bounded disk norms at every finite exponent by the [centered kernel](Yin_C_F0510_v1.md#centering) and the eigenvalue positive logarithmic moments.
The functions \(e_n\le D_{F_n}=P_{F_n}-U_n\) have the same boundedness.
This upgrades (3) to all the asserted norms by applying the bounds with higher exponents.
A countable exhaustion in radii and integer exponents suffices.

Weak convergence to \(\mu\) here implies ordinary potential convergence since the positive logarithmic moments converge by the higher eigenvalue bounds on each path.
The reverse implication follows by the distributional Laplacian and the unit mass of the limit.
This proves the equivalences in the statement, since when \(b_n/n\) is bounded below away from zero, vanishing of the clipped loss in area is equivalent to vanishing of \(e_n\) in area.
For \(b_n=o(n)\) the clipped loss tends to zero uniformly.
The higher eigenvalue bounds also give convergence against polynomially growing continuous functions on every weakly convergent path by truncation.

<a id="expectations"></a>
## Moments with respect to the sample law

The [ordinary moment result](Yin_C_F0821_v1.md#moments) for \(U_n\) and (1) imply \(e_n\to0\) in probability in each disk norm, and then (3) gives \(U_n'\to U_\mu\) in probability there.
For uniform integrability at all powers we give the required estimates separately.

On the event used for (14) of that ordinary moment proof, with failure probability \(O(n^{-2})\), the letters have bounded norms and \(n^{-1}\log\det_+(\Gamma^*\Gamma)\ge-C\).
On all samples the letter norms are \(O(n)\) and the integer minor estimate gives \(n^{-1}\log\det_+(\Gamma^*\Gamma)\ge-O(\log n)\).
It follows that the sum of positive log singular values of \((\Gamma^*\Gamma)^\dagger\) divided by \(n\) is \(O(1)\) on the first event and \(O(1+\log n)\) without restriction.
Indeed subtract the log product from the positive log sum of the Gram matrix.
The same two bounds hold for \(P_{F_n}\) on bounded disks by the formulas for \(A^\dagger,T_0,T_t\) and \(F_n\).
In these formulas \(I_k+tV^*V\) has inverse norm at most one, the kernel bases use isometric columns for \(\ker\Gamma\), and all other factors are obtained by a fixed number of sums and products.
For a product use submultiplicativity of the exterior powers to bound the unnormalized positive log sum by the sum of those of the factors, with order zero included.
For a sum use the block factorization
\[
                        M+N=[I\ I]\operatorname{diag}(M,N)\binom{I}{I}
\]
at a cost of \(O(n)\) in the unnormalized sum from the two fixed norm factors.

Consequently \(e_n\le P_{F_n}-U_n\) has bounded moments of every positive order in each disk norm.
For \(P_{F_n'}\) add at most a fixed constant and \(n^{-1}\log^+\|g_n\|^2\) by the same factorization.
These terms have bounded moments of all positive orders since \(n\|g_n\|^2\) is a sum of \(n\) mean-one exponentials.
The eigenvalue positive logarithmic moment of \(F_n'\) is bounded by \(P_{F_n'}(0)\), by taking the spectral radius of the exterior power at the number of eigenvalues outside the unit disk.
The uniform centered kernel bound gives the required bounds on \(U_n'\).
Taking powers larger than the ones tested proves the claimed convergence in moments.

<a id="realize"></a>
## Fixed affine realization of the rank-one change

Take three new independent Hermitian letters, independent also of the original letters within each size.
For the first use the [prescribed kernel construction](Yin_C_F0827_v1.md#realization) of size one.
Thus for \(L_0=3-W_{26}\), \(\pi=\pi_{\ker L_0^*}=e_1e_1^*\) except with probability \(O(n^{-3})\) and \(\pi=0\) at the free tuple.
For \(W_{27}\) take centered circular complex Gaussians of variance \(1/n\) on the strict upper edges.
Take the first diagonal entry distributed as an independent fair sign times the modulus of a centered circular Gaussian of variance \(1/n\), with all other diagonal entries zero.
For \(W_{28}\) take independent real fair signs divided by \(\sqrt n\) on strict upper pairs, the first diagonal equal to \(\alpha_n\) and all others zero.
These choices have (L-off) and (D-trunc).
Use the fixed additional term
\[
                        W_{27}\pi W_{28}\pi W_{27}.
\]
It is nonnegative of rank one almost surely eventually.
When \(\pi=e_1e_1^*\), it equals \(\alpha_n W_{27} e_1 e_1^* W_{27}\).
Multiplying the first column by an independent uniform phase produces exactly \(g_n\) in law.
Indeed given the phase, its first modulus and sign, all other entries still have the original independent circular laws, and the first coordinate now has uniform angle independent of its modulus.
The outer product is unchanged.
The law comparison therefore holds on the original samples by extension with these phases, with summable exceptions for the projection.
The moment assertions persist as well.
On those exceptions the added norm is at most \(\|W_{27}\|^2\|W_{28}\|\), hence its positive logarithm is \(O(1+\log n)\) in every fixed positive moment norm by the Frobenius bounds and the Gaussian moments.
The positive log estimate for sums above and Hölder on the exceptional event give uniform integrability at every fixed power.

Use the [two projection equations](Yin_C_F0830_v1.md#application) twice, with the input and output letters both \(W_{27}\) and the intermediate letter \(W_{28}\).
In direct sum with the original weighted denominator this is a single affine realization of fixed order.
The new free block is injective and contributes zero.
The choice of \(\alpha_n\) enters only through one diagonal law.
No additional letter changes the original twenty-five input laws.
This gives a regularized convergence assertion, with no transfer to the uncorrected spectrum solely from a vanishing perturbation norm.

## Current assessment

[Selected decision](#decision-one-singular-value-reviewed)

## Assessment history

### Decision one-singular-value-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T21:35 |
| status | open |
| reason | The all-weight rank-one reduction, clipped loss, norm moments and fixed realization await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [One singular value](#statement) | All positive weights, local norm criterion, error moments and rank-one positive correction. |
| argument | [Reference](#argument) | Weighted sparse border, its limit and a difference of rank at most one. |
| argument | [Singular losses](#loss) | Ordinary limits after omitting the smallest singular value and clipping its loss at a prescribed amplitude. |
| argument | [Moments](#expectations) | Uniform integrability in the array law for the local norms. |
| support | [Realization](#realize) | Single fixed realization with three added letters including the amplitude on one diagonal. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Regularized convergence and actual singular samples. |
| dependency | [twenty-five original letters](Yin_C_F0821_v1.md#statement) | Input laws, original chain and free output. |
| dependency | [kernel columns and solution maps](Yin_C_F0821_v1.md#reference) | Kernel and solution formulas for the reference. |
| dependency | [sparse version of the columns](Yin_C_F0822_v1.md#argument) | Rank-one common mean term. |
| dependency | [the column count](Yin_C_F0820_v1.md#columns) | Number of exceptional sites. |
| dependency | [injectivity on the rest](Yin_C_F0820_v1.md#singular) | Support of the whole kernel. |
| dependency | [even-power trace inequality](Yin_C_F0826_v1.md#tests) | Operator bounds, inverse formulas and transfer to spectral powers. |
| dependency | [the sparse border limit (14)](Yin_C_F0822_v1.md#principal) | Original auxiliary determinant comparison and strict projection estimates. |
| dependency | [complementary column calculation](Yin_C_F0821_v1.md#polynomial) | Absolute determinant identity for a changed left list. |
| dependency | [exposure of the support](Yin_C_F0822_v1.md#exposure) | Adaptive omissions and independence. |
| dependency | [weak singular convergence](Yin_C_F0477_v1.md#arrays) | Original shifted singular limits. |
| dependency | [correlated comparison](Yin_C_F0832_v1.md#statement) | Identical Gaussian columns on one dimension. |
| dependency | [centered kernel](Yin_C_F0510_v1.md#centering) | Local bounds, continuity and Laplacian test. |
| dependency | [ordinary moment result](Yin_C_F0821_v1.md#moments) | All finite moments, norm tails and integer volume bound. |
| dependency | [prescribed kernel construction](Yin_C_F0827_v1.md#realization) | Projection on the first site with summable exceptions. |
| dependency | [two projection equations](Yin_C_F0830_v1.md#application) | One fixed affine implementation of the intermediate Hermitian letter between projections. |

### Decision one-singular-value-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T21:41 |
| status | proved |
| reason | Independent review verifies the sparse comparison at every fixed weight, the single remaining log loss in area, its clipping under a positive rank-one correction, the moment assertions and the fixed realization. No pointwise lower bound is inferred from area convergence. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [One singular value](#statement) | All positive weights, local norm criterion, error moments and rank-one positive correction. |
| argument | [Reference](#argument) | Weighted sparse border, its limit and a difference of rank at most one. |
| argument | [Singular losses](#loss) | Ordinary limits after omitting the smallest singular value and clipping its loss at a prescribed amplitude. |
| argument | [Moments](#expectations) | Uniform integrability in the array law for the local norms. |
| support | [Realization](#realize) | Single fixed realization with three added letters including the amplitude on one diagonal. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Regularized convergence and actual singular samples. |
| dependency | [twenty-five original letters](Yin_C_F0821_v1.md#statement) | Input laws, original chain and free output. |
| dependency | [kernel columns and solution maps](Yin_C_F0821_v1.md#reference) | Kernel and solution formulas for the reference. |
| dependency | [sparse version of the columns](Yin_C_F0822_v1.md#argument) | Rank-one common mean term. |
| dependency | [the column count](Yin_C_F0820_v1.md#columns) | Number of exceptional sites. |
| dependency | [injectivity on the rest](Yin_C_F0820_v1.md#singular) | Support of the whole kernel. |
| dependency | [even-power trace inequality](Yin_C_F0826_v1.md#tests) | Operator bounds, inverse formulas and transfer to spectral powers. |
| dependency | [the sparse border limit (14)](Yin_C_F0822_v1.md#principal) | Original auxiliary determinant comparison and strict projection estimates. |
| dependency | [complementary column calculation](Yin_C_F0821_v1.md#polynomial) | Absolute determinant identity for a changed left list. |
| dependency | [exposure of the support](Yin_C_F0822_v1.md#exposure) | Adaptive omissions and independence. |
| dependency | [weak singular convergence](Yin_C_F0477_v1.md#arrays) | Original shifted singular limits. |
| dependency | [correlated comparison](Yin_C_F0832_v1.md#statement) | Identical Gaussian columns on one dimension. |
| dependency | [centered kernel](Yin_C_F0510_v1.md#centering) | Local bounds, continuity and Laplacian test. |
| dependency | [ordinary moment result](Yin_C_F0821_v1.md#moments) | All finite moments, norm tails and integer volume bound. |
| dependency | [prescribed kernel construction](Yin_C_F0827_v1.md#realization) | Projection on the first site with summable exceptions. |
| dependency | [two projection equations](Yin_C_F0830_v1.md#application) | One fixed affine implementation of the intermediate Hermitian letter between projections. |
| review | [Independent review](../audits/reviews/Yin_R_F0837_v1.md#finding) | Independent review of the one singular value criterion and rank-one positive regularization at all fixed weights. |
