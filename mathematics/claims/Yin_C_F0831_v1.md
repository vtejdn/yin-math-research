---
author: Yin
---

# Sharp rank and amplitude conditions for Gaussian corrections of low rank errors

<a id="statement"></a>
## A uniform guarantee for a reference with a Brown limit

For the [regularization question in Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) consider matrices of size \(N=mn\) for fixed \(m\), with no structure imposed on the errors.
This extends the [Gaussian comparison](Yin_C_F0828_v1.md#statement) to unequal amplitudes, rank shortage and large errors.
The necessity tests for this uniform guarantee are deterministic matrix examples with Gaussian corrections.
They do not give counterexamples for the original Wigner inputs.

Take deterministic integers \(0\le r=r_n,\ k=k_n\le N\) with \(r,k=o(n)\), a budget \(0\le B=B_n\le\infty\), and deterministic logarithmic attenuations
\[
           0\le b_1\le\cdots\le b_k\le\infty .
\]
They may vary with size.
Put \(b_i=\infty\) for \(i>k\) and \(e^{-\infty}=0\).
For a matrix \(L\) put \(J_j(L)=\sum_{i=1}^j\log^+s_i^\downarrow(L)\), using decreasing singular values, padding by zeros and taking \(\log^+0=0\).

Assume that the eigenvalue probabilities of \(A_n\) converge weakly almost surely to a probability \(\mu\) with finite positive log moment.
Assume the [resolvent condition](Yin_C_F0827_v1.md#reference), namely that almost surely on each such path for all \(h=o(n)\),
\[
             \frac1N J_h((zI-A_n)^{-1})\longrightarrow0
                             \quad\text{in local area measure}.
\]
Normal references automatically satisfy this condition.
On the sizes with \(B_n<\infty\) assume \(J_N(A_n)=O(n)\) almost surely.
There is no bound on the reference norm or this last sum on the sizes with \(B_n=\infty\).

Let \(F_n=A_n+\Delta_n\), where \(\operatorname{rank}\Delta_n\le r\) and \(J_r(\Delta_n)\le B\) eventually almost surely.
Use two independent \(N\)-by-\(k\) matrices \(G,H\) of independent centered circular Gaussian entries of variance \(1/n\), independent of the preceding data within each size.
The corrected matrix is
\[
        T_n=F_n+G\operatorname{diag}(e^{-b_1},\ldots,e^{-b_k})H^* .
\]
With mass \(1/N\) per eigenvalue according to algebraic multiplicity, the conclusion is almost sure weak convergence of the probabilities of \(T_n\) to \(\mu\).
Use any coupling across sizes under which the hypotheses hold.

**This conclusion holds for all such references, errors and couplings if and only if**
\[
       \omega_n=\max_{1\le j\le r}
                 \frac{j}{n}\min\left(b_{r-j+1},\frac{n+B}{r}\right)
                                  \longrightarrow0 .                  \tag{1}
\]
Use zero when \(r=0\).
Sufficiency is pathwise in these bounds and in (1), so it also allows random parameters measurable before drawing the Gaussian matrices.
If (1) fails for deterministic parameters, a uniformly bounded normal reference with limit the uniform probability on the unit circle suffices to violate the conclusion.
The violation holds even for convergence in probability.

For equal nonzero amplitudes \(e^{-b}\) on \(k\) directions, let \(h=(r-k)^+\).
On positive ranks (1) means
\[
                  rb/n\longrightarrow0,\qquad
                   \frac{h}{r}(1+B/n)\longrightarrow0,                \tag{2}
\]
where the second expression is zero at \(h=0\).
Indeed the maximum in (1) is the larger of that second expression and \(\min(rb/n,1+B/n)\), also for \(k=0\).
For unit amplitudes and \(B=0\) a relative shortage tending to zero is allowed.
With no restriction on the error size, missing even one direction infinitely often precludes the uniform guarantee.
If the budget is given instead by \(\|\Delta_n\|\le e^{L_n}\), \(L_n\ge0\), the same criterion with \(B=rL_n\) is sharp as well.

<a id="argument"></a>
## The contribution of each attenuation

Write \(s_i^\uparrow\) for increasing singular values and put
\[
  \ell_i(z)=\log^-s_i^\uparrow(zI-F_n),\qquad
  \log^-x=\max(0,-\log x).
\]
Ignore the finite spectrum throughout.
The sequence \(\ell_i\) is nonincreasing in \(i\).
The potential of \(T_n\), almost surely in local area measure, equals
\[
  \frac1N\left(\log|\det(zI-F_n)|+
                  \sum_{i=1}^k(\ell_i(z)-b_i)^+\right)+o(1),           \tag{3}
\]
with zero contribution for infinite attenuations.
In fact this holds for arbitrary matrices \(F_n\) independent of the two lists within each size.

Here are the changes in the [one-step comparison](Yin_C_F0627_v1.md#gaussian).
Set \(L=(zI-F_n)^{-1}\), \(D=\operatorname{diag}(e^{-b_i})\).
The determinant ratio is \(\det(I_k-H^*LGD)\).
On the event that the Gaussian norms are bounded by a fixed sufficiently large constant, the absolute value of the trace of the \(a\)-th exterior power of \(H^*LGD\) is at most
\[
         \binom{k}{a}C^a\prod_{i=1}^a s_i^\downarrow(L)e^{-b_i}.
\]
This follows from submultiplicativity of the exterior norms, whose values are the products of the largest singular values.
The maximum over \(a\) of the last product, including order zero, equals the exponential of the sum in (3).
Thus the expansion in exterior traces costs only \(O(k)\) in logarithms, except with exponentially small probability by the Gaussian net bound.

For the lower bound choose \(a\) attaining that maximum.
Work in singular bases of \(L\) and apply the phase extraction of the same proof to the first \(a\) pairs of columns and the first \(a\) rows on both sides.
The coefficient has modulus equal to the displayed maximizing product times the moduli of two independent \(a\)-square Gaussian determinants of entry variance \(1/n\).
Indeed the selected columns fix the principal minor in the \(k\)-square determinant, and the selected rows fix the term of its Cauchy–Binet expansion.
Every individual phase still acts by a rank-one change.
The negative moment bound there for the phases and the two determinants thus gives logarithmic loss at most \(C'(k\log(e n/k)+\log n)\), with failure probability \(O(n^{-12})\) at a fixed level, uniformly for \(1\le k\le n\).
Order zero needs only the constant term.
At \(k=0\) the identity is exact.
Fubini on each disk and Markov at bad area \(n^{-2}\) give summable failures, proving (3).

By [the two-level criterion](Yin_C_F0510_v1.md#centering) it suffices to compare differences at two points in product area on each fixed disk.
With unit amplitudes on exactly \(r\) directions, the right side of (3) without its error has these differences converging to those of \(U_\mu\) by [the rank comparison](Yin_C_F0828_v1.md#same-rank).
This deterministic part of that comparison uses only weak convergence of the reference, the resolvent condition and the rank bound.
In particular it needs no representation as nested expressions.
For indices \(i>r\) the contribution in (3) is bounded before division by \(N\) by \(J_{(k-r)^+}((zI-A_n)^{-1})\), since rank interlacing gives \(s_i^\uparrow(zI-F_n)\ge s_{i-r}^\uparrow(zI-A_n)\).
This is negligible in the required mode.
We are left to show that under (1)
\[
       D_n(z)=\frac1n\sum_{i=1}^r\min(\ell_i(z),b_i)
\]
has \(D_n(z)-D_n(w)\to0\) in product area on every disk.
The change between \(n\) and \(N\) here is only the fixed factor \(m\).
The argument will cancel an additive scalar that need not tend to zero.
For example choose \(r=k=\lfloor\sqrt n\rfloor\), \(b_{r-j+1}=n/(j\log r)\) for \(r\ge2\), and \(B=\infty\).
Let \(A_n=0\) and take \(r\) disjoint two-dimensional nilpotent blocks with one entry \(e^n\) in \(F_n\), zero elsewhere.
At each fixed \(z\ne0\) the inverse on each such block has norm at least \(e^n/|z|^2\).
Then \(D_n(z)\to1\) by the harmonic sum while \(\omega_n=1/\log r\to0\).

<a id="oscillation"></a>
## Two quantiles of the number of saturated terms

Work on one path with the hypotheses and one disk of positive radius, using normalized area there.
For \(0\le p\le N\) put \(S_p(z)=\sum_{i\le p}\ell_i(z)\).
Uniformly in \(F_n,p\) there is a real number \(c_p\) with
\[
                        \int |S_p-c_p|\le C N .                       \tag{4}
\]
To see this multiply \(\exp S_p=\max_{a\le p}\|\bigwedge^a(zI-F_n)^{-1}\|\) by \(|\det(zI-F_n)|\).
By the complementary minor identity the result is a maximum of norms of polynomial matrices of degree at most \(N\), including the scalar determinant.
Indeed in the exterior coordinate bases the inverse minors times the determinant are signed complementary minors with the row and column complements interchanged.
This follows also by applying \(zI-F_n\) to both factors of the pairing of complementary exterior powers, which multiplies the pairing by the determinant.
At a maximum of this new function on the closed disk, choose one order and unit vectors on either side attaining that norm.
Their scalar polynomial is bounded above in modulus by the function everywhere and has the same maximum.
For any nonzero polynomial of degree at most \(N\), the integral of the deficit of its logarithm from the log maximum on that disk is at most \(C N\).
Indeed factor it and scale the disk to the unit disk.
Each root \(\alpha\) then costs at most the integral of \(\log((1+|\alpha|)/|z-\alpha|)\), bounded by \(\log 3\) for \(|\alpha|\ge2\) and by \(\log 3+\int\log^-|z-\alpha|\) otherwise, with a uniform finite bound.
Apply this argument to the scalar polynomial just chosen and to the determinant itself.
Subtracting the log maxima gives a possible \(c_p\) and proves (4).

When \(B<\infty\), we have the additional estimate
\[
                         \int S_N\le C'n+B                             \tag{5}
\]
eventually on this path, with a possibly path-dependent constant.
Use the inequality
\[
  \prod_{i=1}^N\max(1,s_i^\downarrow(U+V))
       \le 2^N\prod_{i=1}^N\max(1,s_i^\downarrow(U))
                    \prod_{i=1}^N\max(1,s_i^\downarrow(V)).
\]
In fact write \(U+V=[I\ I]\operatorname{diag}(U,V)\binom{I}{I}\), with the last column denoting the stack of two identities.
The two outer norms are \(\sqrt2\), so taking exterior powers of any order up to \(N\) proves this inequality.
Apply it to \(zI-A_n\) and \(-\Delta_n\).
The positive log sum of the reference shift is \(O(n)\) by the assumption at zero and the bounded disk radius.
Subtracting the log determinant of \(zI-F_n\) now gives (5) by the uniform integral bound on \(\log^-|z-y|\) per eigenvalue \(y\).

Take \(r>0\) and set \(L=(n+B)/r\), permitting \(L=\infty\).
Let \(p(z)\) be the number of indices \(i\le r\) with \(\ell_i(z)\ge b_i\).
These indices form an initial segment.
Write \(C_p=\sum_{i\le p}b_i\) for the applicable finite prefix costs.
If \(p=p(z)<r\), monotonicity gives
\[
           0\le nD_n(z)-C_p
              =S_r(z)-S_p(z)
                     \le (r-p)\min(b_{p+1}, S_N(z)/r).                 \tag{6}
\]
The bound with the average holds because the last \(r-p\) terms among the first \(r\) have average at most \(S_r/r\).
At \(p=r\) the remainder is zero.
By (1), (5) and Markov, the remainder divided by \(n\) tends to zero in area.
Indeed for \(B=\infty\) use just \(b_{p+1}\), and otherwise \(S_N/(n+B)\) is bounded in measure uniformly.

Fix \(0<\delta<1/4\).
Take lower and upper quantiles \(p_-,p_+\) of \(p(z)\) at probabilities \(\delta,1-\delta\), using the smallest integer with distribution function at least the indicated probability.
They are fixed over the disk.
Outside a set of area at most \(2\delta\), \(p_-\le p(z)\le p_+\).
We claim
\[
                        C_{p_+}-C_{p_-}=o(n).                          \tag{7}
\]
Only the case \(D=p_+-p_->0\) needs proof.

Choose two points \(z_+\) with \(p(z_+)\ge p_+\) and \(z_-\) with \(p(z_-)\le p_-\).
Each condition holds on a set of area at least \(\delta\).
By (4) they may both be chosen with \(|S_p-c_p|\le C_\delta n\) at the two fixed indices \(p=p_\pm\).
By (5) we may also impose \(S_N\le C_\delta(n+B)\) there when \(B<\infty\), increasing the constant if necessary.
Removing the finite spectrum throughout costs no area.
On the intervening \(D\) indices the ordered terms at the first point are at least \(b_{p_+}\), while those at the second point are at most \(b_{p_-+1}\).
Subtracting the two interval sums, using (4) at the endpoints, gives
\[
                       D(b_{p_+}-b_{p_-+1})\le4C_\delta n .            \tag{8}
\]

We give the details when the upper budget might truncate the maximum in (1).
If \(B<\infty\) and \(p_+\ge r/2\), the choice of \(z_+\) gives \(b_{p_+}\le 2C_\delta L\).
If \(p_+<r/2\), (1) at \(i=p_+\), that is, \(j=r-p_++1\), implies \(b_{p_+}<L\) eventually since \(rL/n\ge1\).
Thus in all cases including \(B=\infty\) there is a constant \(C_\delta'\) such that
\[
           b_i\le C_\delta'\omega_n n/(r-i+1)\qquad(1\le i\le p_+).
\]
In particular \(b_{p_-+1}\le C_\delta'\omega_n n/D\), so (8) bounds \(b_{p_+}\le C_\delta'' n/D\).
In reverse order on the intervening indices this proves
\[
  \frac{C_{p_+}-C_{p_-}}n
     \le C_\delta'''\sum_{j=1}^D \min(1/D,\omega_n/j)\longrightarrow0 .
\]
For \(0<\omega_n<1\) sum up to \(\lfloor D\omega_n\rfloor\) and use the harmonic sum thereafter to get \(O(\omega_n(1+|\log\omega_n|))\), also when \(D\omega_n<1\).
At \(\omega_n=0\) the sum vanishes.
This proves (7).
By (6) and (7) the difference \(D_n(z)-D_n(w)\) tends to zero in product area since \(\delta\) is arbitrary.
This proves sufficiency without any restriction on the sum of the \(b_i\) when the budget is infinite.

<a id="sharp"></a>
## Necessity at every failed scale

Suppose along a subsequence there are integers \(1\le j\le r\) with
\[
           b_{r-j+1}\ge\eta n/j,\qquad
                   (n+B)/r\ge\eta n/j
\]
for a fixed \(0<\eta<1\).
We pass to a further infinite subsequence in one of the two cases below.
Off it take \(A_n=F_n\) a unitary cycle of length \(N\).
On it use unitary cycles of diverging minimum length and possibly \(o(n)\) extra zero coordinates for \(A_n\).
The reference is normal, with spectral probabilities converging to uniform measure on the unit circle by equal spacing.
Its potential is zero in the open unit disk.

In a cycle of length \(l\), deleting the closing edge gives the nilpotent shift \(J_l\), at the cost of one rank and unit norm.
Write \(x=-\log|z|\) on a fixed closed annulus with \(0<x_0\le x\le x_1<\infty\).
The largest log singular value of \((zI-J_l)^{-1}\) equals \(lx+O(1)\), uniformly there, and every other positive log singular value is \(O(1)\).
Indeed the corner entry has modulus \(|z|^{-l}\), and the expansion in powers of the shift gives norm at most \(|z|^{-l}/(1-|z|)\).
The inverse differs by rank at most one from that of the unitary cycle, bounded by \(1/(1-|z|)\).
All constants may depend on the annulus.
In what follows take \(x_1=\eta/(16m)\), \(x_0=x_1/4\).

### A positive fraction of the allowed rank

If \(j/r\ge\eta/2\), use \(r\) cycles of lengths differing by at most one and delete all their closing edges.
Then \(J_r(\Delta_n)=0\).
On the annulus the first \(r\) values \(\ell_i\) equal \(Nx/r+O(1)\) uniformly, and all others are bounded.
For \(i>r-j\) the attenuation exceeds \(Nx_1/r\).
Since \(k+r=o(n)\), the right side of (3) without its error equals, uniformly on the annulus,
\[
                     -x+\frac1N\sum_{i=1}^{r-j}(Nx/r-b_i)^++o(1).
\]
Here and below the determinant term is \(-x\) since all eigenvalues of \(F_n\) are zero on the chosen sizes.
When \(x\) increases by \(\Delta x>0\), the displayed main term decreases by at least \(j\Delta x/r\).
In particular its differences between the inner and outer thirds in the \(x\) coordinate stay bounded away from zero.

### A smaller fraction with large singular values

If \(j/r<\eta/2\), put \(a=r-j\) and \(L_*=\eta n/(3j)\).
Then \(B/r\ge \eta n/(2j)\).
Use \(a\) zero blocks of size two in the reference, with \(j\) cycles of lengths differing by at most one on the remaining \(N-2a\) sites.
Delete the closing edges and replace each zero block by \(e^{L_*}J_2\).
The total rank of the difference is \(r\), and \(J_r(\Delta_n)=aL_*\le B\).
This construction even has norm of the error at most \(e^{B/r}\) for a finite budget.

Each two-dimensional inverse has first log singular value \(L_*+O(1)\) uniformly on the annulus, and bounded second positive log, by its two diagonal entries \(1/z\) and one off-diagonal entry \(e^{L_*}/z^2\).
Each long block has first log singular value at most \(Nx_1/j+O(1)\), strictly smaller than the former for all large sizes.
Thus the first \(a\) indices come from the two-dimensional blocks.
All subsequent attenuations are at least \(\eta n/j\), above all remaining positive logs.
The right side of (3) without its error therefore equals
\[
                       -x+\frac1N\sum_{i=1}^a(L_*-b_i)^++o(1)
\]
uniformly on the annulus.
Again its differences between the same two subannuli stay bounded away from zero.

In either case (3) holds on almost every path, and the difference test on the two subannuli excludes weak convergence to the reference limit even on any further subsequence of these sizes.
Convergence in probability would give a further subsequence with almost sure weak convergence, a contradiction.
This proves necessity and also verifies the claim for an operator norm bound.

## Current assessment

[Selected decision](#decision-amplitude-test-reviewed)

## Assessment history

### Decision amplitude-test-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T21:25 |
| status | open |
| reason | The sharp uniform criterion, including the two quantile argument and the necessity constructions for unequal amplitudes, awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Uniform threshold](#statement) | Gaussian corrections with an ordered list of amplitudes, rank and total log budget, including the operator norm variant. |
| argument | [Conditional comparison](#argument) | Exact log contribution in area and reduction to a truncated sum up to constants. |
| argument | [Quantiles](#oscillation) | Uniform integral oscillation, two indices fixed on each disk, and the difference estimate. |
| argument | [Necessity](#sharp) | Unit norm cycle errors and the extra two-dimensional blocks at larger budgets. |
| support | [regularization question in Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Regularized convergence and its limitations. |
| support | [Gaussian comparison](Yin_C_F0828_v1.md#statement) | Prior rank criterion and relation to the specific nested models. |
| dependency | [resolvent condition](Yin_C_F0827_v1.md#reference) | Resolvent condition, including normal references. |
| dependency | [one-step comparison](Yin_C_F0627_v1.md#gaussian) | Phase comparison and Gaussian negative moment estimate. |
| dependency | [the two-level criterion](Yin_C_F0510_v1.md#centering) | Differences of potentials, tightness and convergence. |
| dependency | [the rank comparison](Yin_C_F0828_v1.md#same-rank) | Deterministic interlacing argument for unit amplitudes and whole rank. |

### Decision amplitude-test-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T21:31 |
| status | proved |
| reason | Independent review verifies the Gaussian estimate at unequal amplitudes, the comparison of the two fixed quantiles and the necessity constructions for the uniform guarantee. The lower examples are deterministic matrices before correction, outside the Wigner input restrictions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Uniform threshold](#statement) | Gaussian corrections with an ordered list of amplitudes, rank and total log budget, including the operator norm variant. |
| argument | [Conditional comparison](#argument) | Exact log contribution in area and reduction to a truncated sum up to constants. |
| argument | [Quantiles](#oscillation) | Uniform integral oscillation, two indices fixed on each disk, and the difference estimate. |
| argument | [Necessity](#sharp) | Unit norm cycle errors and the extra two-dimensional blocks at larger budgets. |
| support | [regularization question in Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Regularized convergence and its limitations. |
| support | [Gaussian comparison](Yin_C_F0828_v1.md#statement) | Prior rank criterion and relation to the specific nested models. |
| dependency | [resolvent condition](Yin_C_F0827_v1.md#reference) | Resolvent condition, including normal references. |
| dependency | [one-step comparison](Yin_C_F0627_v1.md#gaussian) | Phase comparison and Gaussian negative moment estimate. |
| dependency | [the two-level criterion](Yin_C_F0510_v1.md#centering) | Differences of potentials, tightness and convergence. |
| dependency | [the rank comparison](Yin_C_F0828_v1.md#same-rank) | Deterministic interlacing argument for unit amplitudes and whole rank. |
| review | [Independent review](../audits/reviews/Yin_R_F0835_v1.md#finding) | Independent review of the sharp ordered amplitude condition with a rank and logarithmic size bound. |
