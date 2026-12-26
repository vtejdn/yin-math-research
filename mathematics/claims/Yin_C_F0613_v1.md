---
author: Yin
---

# Ordinary mean potentials for rational outputs under diagonal truncation

For the [disk error moments](../tasks/Yin_T_F0012_v4.md#axis-c-modes) the diagonal entries can be large on a small part of the array.
We give a finite criterion with no upper bound on their individual moments.
The estimates concern a fixed affine realization, with its prescribed denominator.

<a id="statement"></a>
<a id="consequences"></a>
## Universal disk moments and growth classes

Take \(R=D-CQ^{-1}B\) of output order \(m\), with affine blocks in \(g\) selfadjoint letters.
Let \(\mathcal A\subseteq\mathbb R^g\) be semialgebraic with \(0\in\mathcal A\).
As in the [commuting part test](Yin_C_F0611_v1.md#statement), use all commuting Hermitian \(A\) with joint eigenvalues in \(\mathcal A\).
The criterion is the existence of constants \(C,\gamma\ge0\) such that at every finite Hermitian \(X=A+Y\) with \(Q(X)\) invertible,
\[
                     \rho(R(X))\le C(1+\max_j\|Y_j\|)^\gamma.         \tag{1}
\]
Equivalently the supremum \(F(T)\) of the spectral radii, with one adjoined to the set, is finite for every \(T>0\) when the perturbation norm is restricted to be less than \(T\).
In that case take \(\gamma\) to be the least exponent, a nonnegative rational number.
The deterministic result gives constants \(C_1,C_2>0\) such that
\[
  \sum_{\lambda\in\operatorname{spec}R(X)}
          \log^+\frac{|\lambda|}{C_1 u^\gamma}
     \le C_2\sum_{j,l}\log^+\frac{s_l(Y_j)}u,\qquad u\ge1,             \tag{2}
\]
counting algebraic multiplicities.

Assume \(Q(s)\) injective for a free standard semicircular tuple in a finite von Neumann algebra with faithful normal tracial state.
Use its affiliated inverse, normalized matrix trace and the Brown probability \(\mu=\mu_{R(s)}^{\rm Br}\).
The [free injectivity argument](Yin_C_F0418_v6.md#generic) supplies the required finite exact points in all sufficiently large sizes.
Use the [independent triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) satisfying (L-off) and (D-trunc) without diagonal centering or moment bounds.
The coupling across sizes is arbitrary.
For \(\mathcal A=\mathbb R^g\) there is no further assumption.
For general \(\mathcal A\) use the additional hypothesis on the normalized diagonal vectors \(y_i=(W_{j,ii})_{j=1}^g\)
\[
               \frac1n\sum_i\mathbb E\operatorname{dist}(y_i,\mathcal A)^2
                    \longrightarrow0 .
\]
This includes bounded distances under (D-trunc), since \(0\in\mathcal A\) and a bounded squared distance is dominated by a constant times \(\sum_j\min(1,|W_{j,ii}|^2)\).

On exact events put mass \(1/(mn)\) at each eigenvalue with algebraic multiplicity, setting comparison errors to zero off these events, equivalently assigning \(\mu\) there.
The other two choices of \(\nu_n\) are the [first nonzero Taylor prescription and its conditional mean](Yin_C_F0592_v1.md#statement).
These use independent normalized GUE directions at each size along \((W+tG)/\sqrt{1+t^2}\) as \(t\downarrow0\) and move any mass at infinity to zero.
Write \(U_\nu(w)=\int\log|w-z|\,d\nu(z)\).

For each convention, (1) is equivalent to the following universal guarantee over the stated arrays for even one choice of parameters,
\[
   \mathbb E\|U_{\nu_n}-U_\mu\|_{L^q(D_a)}^r\longrightarrow0
          \quad(1\le q<\infty,\ 0<r<\infty,\ 0<a<\infty),             \tag{3}
\]
where \(D_a=\{|w|<a\}\).
When (1) holds, (3) holds for all the parameters, with convergence almost surely on one event for all these disk norms.
For each fixed output, on one event the integrals of all continuous tests of any finite logarithmic power growth converge, and their errors converge to zero in all positive finite absolute moments.
The [growth table](#growth), [failure cases](#necessity), [all-sequences Gaussian assertion](#gaussian) and [sharpness by exponent](#sharpness) below are included.
These results impose no lower bound on the probability of exactness and make no claim about conditional errors given rare successes.

<a id="argument"></a>
## From the spectral bound to disk moments

Under (1) the free Brown probability has compact support and no Taylor mass escapes to infinity at any sufficiently large size.
Indeed (1) with \(A=0\) implies the bounded input hypothesis in the [support and Taylor argument](Yin_C_F0593_v1.md#argument).
Those deterministic conclusions do not use a diagonal moment assumption on the arrays at hand.
If \(\gamma=0\), the common compact spectral bound and the [weak and centered limits](Yin_C_F0592_v1.md#statement) give the test conclusions for all continuous functions.

<a id="growth"></a>
### Growth classes at a positive exponent

If \(\gamma>0\), take a continuous nonnegative nondecreasing function \(b\) on \([0,\infty)\) and continuous real tests \(|f(z)|\le C_f(1+b(|z|))\).
Write \(I_n(f)=\int f\,d(\nu_n-\mu)\).
The following bounds suffice.

| Conclusion | Sufficient growth bound |
| --- | --- |
| \(I_n(f)\to0\) almost surely on one event for the whole class | \(\displaystyle\int_1^\infty b(t)^2t^{-1-2/\gamma}\,dt<\infty\) |
| Convergence in probability or against the mean probabilities | \(b(t)=O(t^{2/\gamma})\) |
| \(\mathbb E\lvert I_n(f)\rvert^r\to0\) at \(r>0\) | \(b(t)^{\max(1,r)}=O(t^{2/\gamma})\) |

All rows are sharp as uniform guarantees over realizations at the specified exponent for \(\mathcal A=\mathbb R^g\) when at least two colors are available.
An individual realization can admit a larger growth class.

<a id="transfer"></a>
### The residual diagonal and singular lists

To see sufficiency, take \(A\) equal to the original diagonal part of the inputs in the unrestricted case.
In the restricted case choose for each \(y_i\) the first point of a fixed countable dense subset of \(\mathcal A\) at distance below \(\operatorname{dist}(y_i,\mathcal A)+1/n\).
These choices are measurable and each depends only on the site in question.
Write \(Y=W-A\), so \(\sum_i\mathbb E|Y_{j,ii}|^2=o(n)\) in every color.
Divide (2) by \(mn\) to obtain
\[
  \int\log^+\frac{|z|}{C_1 u^\gamma}\,d\nu_n(z)
       \le \frac{C_2}{mn}
                \sum_{j,l}\log^+\frac{s_l(Y_j)}u,\qquad u\ge1.        \tag{4}
\]
Enlarge \(C_1\) also to contain the free support in the disk of that radius, covering exact failures.

For the Taylor prescriptions keep the chosen \(A\) fixed along the [normalized Gaussian paths](Yin_C_F0592_v1.md#regularization).
At fixed size the input converges to \(W\) and (1) bounds the spectra along each path near zero.
Thus (2) passes to the limit by continuity of singular values and of the cutoff integrand on the bounded spectral disk.
Average over the directions to cover the conditional probability as well.
It suffices to do this at rational thresholds first and then take limits from below.

Apply the [convex comparison and transfer](Yin_C_F0593_v1.md#transfer) to (4) with the singular lists of \(Y\).
The [mean second-power estimate](Yin_C_F0393_v1.md#mean) uses the diagonal hypothesis only in the normalized expected squared Hilbert–Schmidt remainder, which is still \(o(1)\).
The [independent entry bound](Yin_C_F0581_v1.md#entries) uses, in each color, independence of the upper and diagonal entries, a total expected sum of squares \(O(n)\) and its part above modulus one of size \(o(n)\).
The unchanged strict uppers meet these two bounds by normalization and (L-off).
The entire residual diagonal contributes \(o(n)\), and within any one color its entries remain independent and independent of all strict uppers.
Thus the dyadic counting and fourth moment estimates there apply unchanged.
No independence between the residual diagonals of different colors is required.
The [weak and centered limits](Yin_C_F0592_v1.md#modes) apply to the original arrays.
Thus the three rows follow with their stated quantifiers.
In particular the positive logarithmic moment converges almost surely and in all positive finite absolute error moments.
Adding this scalar to the centered potentials gives (3) and the almost-sure conclusions.
Integer logarithmic powers, disk radii and norm exponents suffice for the simultaneous pathwise statements.

<a id="necessity"></a>
## Failure of the test precludes every universal disk moment

First take \(\mathcal A=\mathbb R^g\).

If \(F(T)=\infty\), given any continuous nonnegative nondecreasing unbounded function \(b\), there are two fixed raw laws with densities, one for all strict upper and one for all diagonal entries, giving exactness almost surely at every sufficiently large size and
\[
  \mathbb E\|U_{\nu_n}-U_\mu\|_{L^q(D_a)}^r
   =\mathbb E\left(\int(\log^+|z|)^\alpha\,d\nu_n(z)\right)^r
   =\mathbb E\left(\int b(|z|)\,d\nu_n(z)\right)^r=\infty
\]
at each such size for every \(a>0,\ 1\le q<\infty,\ r,\alpha>0\).
Here \(D_a=\{|w|<a\}\).
The strict upper law has all positive finite moments, but we impose no moment condition on the fixed diagonal law.
Thus this example lies in the array model even with identical distributions within each class of entries.
The [fixed finite-variance model](Yin_C_F0593_v1.md#statement) imposes an additional second moment condition on the raw diagonal law.
In particular the test \(F(T)<\infty\) for all finite \(T\) is necessary even for one universal disk moment.

To see this take a fixed witness size \(d\) from the finite test.
At that size each strict upper entry has modulus below \(T\).
For every sufficiently large \(n\), pad each witness by the same direct summand of size \(n-d\) with norm below one and invertible denominator.
Such points exist by [free injectivity](Yin_C_F0418_v6.md#generic) and nonvanishing of the determinant polynomial on a dense set.
Choose that summand with norm below \(1/n\), as will also be useful for the restricted case below.
For every \(l\ge1\) select a witness giving an eigenvalue \(y\) with \(\min(\log^+|y|,b(|y|))>e^{l^2}\).
By continuity, exactness and the strict inequalities persist on a product of open disks and intervals in the raw coordinates, which multiply the displayed matrix entries by \(\sqrt n\).
Take all raw radii below \(1/\sqrt n\).

Adapt the [density mixture](Yin_C_F0593_v1.md#mixture), using all the indicated sizes, colors and positions in the two laws.
For each \(n,l\) and each coordinate assign mass \(w_{nl}=\epsilon\,2^{-n-l}/n^4\) uniformly on the prescribed disk or interval and the same mass on its negative.
At each \(n,l\) there are at most \(g n^2\) coordinates.
All prescribed upper disks have moduli bounded by \(T\sqrt n+2\), so the total assigned upper mass has finite moments of every positive order.
Choose a small fixed \(\epsilon>0\) making the assigned upper second moment and both assigned masses less than \(1/2\).
Fill the remaining upper mass with a centered uniform disk chosen to give total second absolute moment one.
The upper law is centered by symmetry and satisfies (L-off) by integrability of its second power.
Fill the remaining diagonal mass with a uniform interval on \([-1,1]\).
For this fixed raw diagonal law, \(\mathbb E\min(1,|\zeta|^2/n)\to0\) by bounded convergence.
Use independent coordinates within each size.

The densities give eventual exactness almost surely, since the determinant polynomial is nonzero at each sufficiently large size.
For fixed \(n,l\) the required product has probability at least \(w_{nl}^{g n^2}\).
On this product the two test integrals are at least \(e^{\alpha l^2}/(mn)\) and \(e^{l^2}/(mn)\), respectively.
The [centered kernel bound](Yin_C_F0393_v1.md#kernel) gives
\[
 \|U_{\nu_n}-U_\mu\|_{L^q(D_a)}
 \ge |D_a|^{1/q}\left(\int\log^+|z|\,d\nu_n(z)
                       -\int\log^+|z|\,d\mu(z)\right)-C_{a,q}.
\]
The target logarithmic moment is finite by the [fixed-law theorem](Yin_C_F0394_v3.md#statement).
Raise the positive lower bounds to the desired power, multiply by \(w_{nl}^{g n^2}\) and let \(l\) tend to infinity at this fixed \(n\).
This yields the three infinities without disjointness of the product events.
All three probability prescriptions agree almost surely at these sizes.

For general \(\mathcal A\), the same padding works with one witness per size and the diagonal values of the padded tuple taken deterministically.
The normalized diagonals are within \(T+1\) in maximum norm of \(\mathcal A\).
Only a bounded number of sites can have diagonal values of modulus above \(1/n\), so (D-trunc) holds and the mean squared distances to \(\mathcal A\) tend to zero.
Use the same fixed upper density construction with one prescribed disk per size and upper position in each color, of mass \(w_n=\epsilon\,2^{-n}/n^4\), its negative and the centered remainder.
The product event has probability at least \(w_n^{g n^2}\), independently of the size of the chosen eigenvalue.
The denominator determinant is nonzero somewhere at the fixed diagonals, hence almost surely nonzero under these densities.
Choose the witnessing eigenvalue with \(\min(\log^+|y|,b(|y|))>\exp(n^5)\).
The same lower bounds give divergence to infinity of every displayed moment through all large sizes, which suffices for necessity.
This variant also gives a counterexample with deterministic diagonals in the unrestricted case.
For \(\mathcal A=\mathbb R^g\) one may instead independently randomize the signs of those diagonals.
This keeps (D-trunc) and makes each diagonal centered with every moment finite at the given size.
To maintain exactness almost surely under all signs, perturb the diagonal values by independent centered continuous errors of modulus at most \(1/n\) in normalized units, choosing their supports sufficiently small to preserve the strict witness inequalities at the original signs.
The required event loses at most a factor \(2^{-gn}\) in probability, which does not alter divergence.

<a id="gaussian"></a>
### A single positive parameter at each size

For \(\mathcal A=\mathbb R^g\) condition (1) is also equivalent to (3) as a guarantee over all input arrays and all deterministic positive Gaussian perturbation sequences \((W+t_nG)/\sqrt{1+t_n^2}\).
Sufficiency follows by applying the result to the [perturbed arrays](Yin_C_F0592_v1.md#regularization), which satisfy the same hypotheses and are eventually exact almost surely.
For necessity take the deterministic-diagonal example.
At each large size the original denominator is almost surely invertible, so the extreme eigenvalue inequality \(\log^+|y|>\exp(n^5)\) persists under sufficiently small perturbations on the indicated product event, by continuity on each such sample path.
By Fatou's lemma one can take a deterministic \(0<t_n<1/n\) so the perturbed probability of that inequality is at least \(w_n^{g n^2}/2\).
This still forces divergence of every positive disk moment.
This quantifier over all sequences leaves open what can happen at a prescribed fixed noise level.

<a id="sharpness"></a>
## Sharpness at every positive rational spectral exponent

We give one realization for each exponent \(\gamma=a/d>0\), \(a,d\) positive integers.
Use two letters and \(\mathcal A=\mathbb R^2\).
Put
\[
           Z=x_1+\mathrm i x_2,\qquad
           H=Z^*(I+Z^*Z)^{-1},\qquad R_0=H+2\mathrm i H^* .
\]
For \(X=A+Y\) write \(Z(X)=N+V\) with \(N\) normal and \(\|V\|\le2\|Y\|\).
Then \(\|Z(X)^*v\|\le\|Z(X)v\|+4\|Y\|\|v\|\), by equality of the two norms for \(N\).
Using \(\|Z(I+Z^*Z)^{-1}\|\le1/2\) gives \(\|H(X)\|\le1/2+4\|Y\|\).
The scalar bound follows by maximizing \(s/(1+s^2)\) for singular values \(s\ge0\).

Use the \(d\)-square cyclic matrix with ones on the first superdiagonal and entry \(R_0^a\) at \((d,1)\), taking \(R_0^a\) itself for \(d=1\).
Its \(d\)-th power has \(R_0^a\) in each diagonal block and zeros elsewhere.
Thus its spectral radius is \(\rho(R_0)^\gamma\).
There is a universally invertible affine realization.
Indeed \(I+Z^*Z\) is the lower Schur complement of \(\left(\begin{smallmatrix}I&Z\\-Z^*&I\end{smallmatrix}\right)\), whose inverse exists also at the free tuple.
Using the lower right block of the inverse with affine ports gives \(H,H^*\) and, by direct sum, \(R_0=C_0 Q_0^{-1}B_0\).
For a product \((C_1Q_1^{-1}B_1)(C_2Q_2^{-1}B_2)\) use the upper right inverse block of
\[
       \begin{pmatrix}Q_1&-B_1&0\\0&I&-C_2\\0&0&Q_2\end{pmatrix}
\]
with ports \(C_1,B_2\).
This gives the power by induction.
The overall sign can be absorbed in one port and the constant entries placed in the affine output block.

Take the following normalized two-site matrices, \(T>0\),
\[
        X_1=T\begin{pmatrix}0&\pm1\\\pm1&0\end{pmatrix},
        \qquad X_2=T\begin{pmatrix}1&0\\0&-1\end{pmatrix}
\]
with matching signs.
Then \(Z^2=0\) and its single nonzero singular value is \(2T\).
In an orthonormal basis it is \(2T E_{12}\), since its range is orthogonal to the range of its adjoint.
Here \(H=Z^*\), so \(R_0\) is nonnormal with both eigenvalues of modulus \(2\sqrt2\,T\).
The cyclic output has all \(2d\) eigenvalues of modulus \((2\sqrt2\,T)^\gamma\).
Taking the second input as the commuting part and the first as the perturbation proves that the least exponent is \(\gamma\).

<a id="many"></a>
### Realizing many possible two-site blocks

Reserve two disjoint sets of \(l\) sites each, \(l/n\to0\), with second-color diagonals \(+T,-T\) on them respectively and all other diagonals zero.
Use \(T\ge1\) and permit \(T,l\) to depend on \(n\).
On first-color edges between the sets use the normalized values \(\pm T\) with equal probabilities of total mass \(1/(nT^2)\), and zero otherwise.
On every other edge incident to either set in either color use the normalized values \(\pm n^3\) with equal probabilities of total mass \(n^{-7}\), and zero otherwise.
Off the two sets use symmetric raw signs.
All entries are independent within size and all strict uppers are centered with normalized second absolute moment \(1/n\).
Both input conditions hold, since the special sites have vanishing fraction and only \(O(nl)\) upper entries per color have exceptional laws.
Except with probability \(O(n^{-5})\), all entries assigned the auxiliary law on \(0,\pm n^3\) vanish.
This event is independent of the selected first-color edges.
On it each isolated nonzero selected edge produces an exact direct summand as above.
For \(f(z)=b(|z|)\) each contributes at least
\[
                          \frac{2}{n} B(T),\qquad B(T)=b(T^\gamma).
\]
The target integral \(b_0=\int f\,d\mu\) is finite by compact support.
All comparisons in these examples are exact.

If \(B(T)/T^2\) is unbounded at infinity, choose \(T_h\to\infty\) and \(\delta_h\downarrow0\) with \(\delta_h^2 B(T_h)/T_h^2\to\infty\).
Choose strictly increasing \(n_h\) so large that \(l_h=\lfloor\delta_h n_h\rfloor\) satisfies \(l_h/(\delta_h n_h)\to1\) and
\[
                         \lambda_h=l_h^2/(n_hT_h^2)\to\infty.
\]
Use these parameters at the chosen sizes, filling unused sizes with zero diagonals and symmetric raw signs.
The number of selected nonzero edges has mean \(\lambda_h\) and variance at most \(\lambda_h\), hence exceeds \(3\lambda_h/4\) with probability tending to one.
The expected number of nonisolated selected edges is at most \(2\lambda_h l_h/(n_hT_h^2)=o(\lambda_h)\) by a union bound over neighbors.
Thus with probability tending to one at least \(\lambda_h/2\) isolated edges occur and no other exceptional entries interfere.
Their total contribution diverges.
This proves failure in probability, against the mean probabilities and in every positive absolute error moment.

If \(r>1\) and \(B(T)^r/T^2\) is unbounded at infinity, one pair suffices.
At each large \(n\) choose \(T\ge1\) with \(B(T)\ge n(b_0+1)\) and \(B(T)^r/T^2\ge n^{r+2}\).
The isolated edge with no other exceptional entries occurs with probability at least \(1/(2nT^2)\).
The \(r\)-th absolute moment of the error is at least \(B(T)^r/(2n^{r+1}T^2)\), which diverges.

<a id="paths"></a>
### The almost-sure row

Suppose the integral in that row diverges.
After substitution this means \(\int_1^\infty B(T)^2 T^{-3}\,dT=\infty\).
We can assume \(B(T)=O(T^2)\), since otherwise the preceding probability counterexample suffices.
Fix \(K_0>b_0+1\).
For all sufficiently large \(n\) take the smallest \(T_n\ge1\) with \(B(T_n)\ge K_0 n\), possible by continuity, monotonicity and unboundedness.
Then \(\sum_n n/T_n^2=\infty\).
Indeed \(\sum_{n:\,T_n\le T} n\) is comparable to \(B(T)^2\) at large \(T\), and integration against \(T^{-3}\,dT\) gives the assertion by nonnegativity.
Also \(n/T_n^2\) is bounded.

Pick \(\delta_n\downarrow0\) slowly enough that \(\sum_n\delta_n^2 n/T_n^2=\infty\).
For example choose consecutive finite blocks with sum of \(n/T_n^2\) at least one, using \(\delta_n\) equal to the inverse square root of the block number for all late blocks.
Take \(l=\lceil \delta_n n\rceil\).
The mean number \(\lambda_n=l^2/(nT_n^2)\) tends to zero and has divergent sum.
The probability of exactly one selected edge and no other exceptional entries is at least \(\lambda_n/3\) eventually, by the binomial formula and independence.
With independent sizes this happens infinitely often almost surely.
The integral is then at least \(2K_0\), preventing convergence.
This proves all the sharpness assertions for the stated class of realizations.

## Current assessment

[Selected decision](#decision-moments-reviewed)

## Assessment history

### Decision moments-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T13:51 |
| status | open |
| reason | The proposed finite criterion, the residual diagonal transfer and the sharpness examples await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Criterion and conventions](#statement) | Equivalence for the specified law classes, ordinary disk error moments and all growth and example assertions below. |
| argument | [Sufficiency](#argument) | Whole proof, starting with compact support and passage to the conventions. |
| support | [Growth classes](#growth) | Three rows at a fixed spectral exponent. |
| support | [Transfer](#transfer) | Measurable residuals, independence and threshold inequalities for all three conventions. |
| support | [Necessity](#necessity) | Fixed common raw densities without diagonal moment assumptions, deterministic and centered array variants. |
| support | [Gaussian result](#gaussian) | Quantifier over all positive perturbation sequences in the unrestricted case. |
| support | [Realizations](#sharpness) | Nonconstant rational outputs at each positive rational exponent and the two-site witness. |
| support | [Growth failures](#many) | Sparse disjoint summands, probability and absolute moments. |
| support | [Almost sure necessity](#paths) | Integral comparison, size sequence and independent selections. |
| support | [disk error moments](../tasks/Yin_T_F0012_v4.md#axis-c-modes) | Question on uncentered disk moments and tests. |
| dependency | [commuting part test](Yin_C_F0611_v1.md#statement) | Finite supremum, exponent and uniform spectral tails. |
| dependency | [free injectivity](Yin_C_F0418_v6.md#generic) | Existence of finite exact substitutions. |
| support | [independent triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Independence, input scaling and the two qualitative conditions. |
| dependency | [weak and centered limits](Yin_C_F0592_v1.md#statement) | Weak comparison on successes and the two Taylor conventions. |
| dependency | [support and Taylor argument](Yin_C_F0593_v1.md#argument) | Free compact support and no escaped mass. |
| dependency | [perturbed arrays](Yin_C_F0592_v1.md#regularization) | Positive Gaussian paths and perturbations of the original array. |
| dependency | [convex comparison and transfer](Yin_C_F0593_v1.md#transfer) | Hinge comparison to all three rows. |
| dependency | [mean second-power estimate](Yin_C_F0393_v1.md#mean) | Mean tails with a negligible diagonal remainder. |
| dependency | [independent entry bound](Yin_C_F0581_v1.md#entries) | Dyadic envelope estimate using second powers within a color. |
| dependency | [weak and centered limits](Yin_C_F0592_v1.md#modes) | Centered potentials in all indicated modes. |
| dependency | [fixed finite-variance model](Yin_C_F0593_v1.md#statement) | Separate regime with average raw diagonal second moment bounds. |
| dependency | [density mixture](Yin_C_F0593_v1.md#mixture) | Density mixtures for a fixed witness size. |
| dependency | [centered kernel bound](Yin_C_F0393_v1.md#kernel) | Disk lower bound from a large logarithmic moment. |
| dependency | [fixed-law theorem](Yin_C_F0394_v3.md#statement) | Free logarithmic moment and compact cutoff consequences. |

### Decision moments-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T13:59 |
| status | proved |
| reason | The independent review verifies the full criterion for each prescription, the choice of residual diagonals and the passage to the test growth bounds. The two-site realizations and the sparse array construction give sharpness over the specified exponent classes. The Gaussian claim quantifies over all positive parameter sequences. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Criterion and conventions](#statement) | Equivalence for the specified law classes, ordinary disk error moments and all growth and example assertions below. |
| argument | [Sufficiency](#argument) | Whole proof, starting with compact support and passage to the conventions. |
| support | [Growth classes](#growth) | Three rows at a fixed spectral exponent. |
| support | [Transfer](#transfer) | Measurable residuals, independence and threshold inequalities for all three conventions. |
| support | [Necessity](#necessity) | Fixed common raw densities without diagonal moment assumptions, deterministic and centered array variants. |
| support | [Gaussian result](#gaussian) | Quantifier over all positive perturbation sequences in the unrestricted case. |
| support | [Realizations](#sharpness) | Nonconstant rational outputs at each positive rational exponent and the two-site witness. |
| support | [Growth failures](#many) | Sparse disjoint summands, probability and absolute moments. |
| support | [Almost sure necessity](#paths) | Integral comparison, size sequence and independent selections. |
| support | [disk error moments](../tasks/Yin_T_F0012_v4.md#axis-c-modes) | Question on uncentered disk moments and tests. |
| dependency | [commuting part test](Yin_C_F0611_v1.md#statement) | Finite supremum, exponent and uniform spectral tails. |
| dependency | [free injectivity](Yin_C_F0418_v6.md#generic) | Existence of finite exact substitutions. |
| support | [independent triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Independence, input scaling and the two qualitative conditions. |
| dependency | [weak and centered limits](Yin_C_F0592_v1.md#statement) | Weak comparison on successes and the two Taylor conventions. |
| dependency | [support and Taylor argument](Yin_C_F0593_v1.md#argument) | Free compact support and no escaped mass. |
| dependency | [perturbed arrays](Yin_C_F0592_v1.md#regularization) | Positive Gaussian paths and perturbations of the original array. |
| dependency | [convex comparison and transfer](Yin_C_F0593_v1.md#transfer) | Hinge comparison to all three rows. |
| dependency | [mean second-power estimate](Yin_C_F0393_v1.md#mean) | Mean tails with a negligible diagonal remainder. |
| dependency | [independent entry bound](Yin_C_F0581_v1.md#entries) | Dyadic envelope estimate using second powers within a color. |
| dependency | [weak and centered limits](Yin_C_F0592_v1.md#modes) | Centered potentials in all indicated modes. |
| dependency | [fixed finite-variance model](Yin_C_F0593_v1.md#statement) | Separate regime with average raw diagonal second moment bounds. |
| dependency | [density mixture](Yin_C_F0593_v1.md#mixture) | Density mixtures for a fixed witness size. |
| dependency | [centered kernel bound](Yin_C_F0393_v1.md#kernel) | Disk lower bound from a large logarithmic moment. |
| dependency | [fixed-law theorem](Yin_C_F0394_v3.md#statement) | Free logarithmic moment and compact cutoff consequences. |
| review | [Independent review](../audits/reviews/Yin_R_F0616_v1.md#finding) | Independent review of the universal mean potential test under diagonal truncation, including the growth bounds and sharpness. |
