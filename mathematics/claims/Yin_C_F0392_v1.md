---
author: Yin
---

# Isolated stars, diagonal spikes and the odd-dimensional determinant of a perturbed skew matrix

## Statement

Use one Hermitian color in the [triangular array model](../tasks/Yin_T_F0013_v2.md#input-model).
All displayed matrix entries include the normalization \(N^{-1/2}\) unless called raw.
Write \(\sigma\) for the standard semicircle law on \([-2,2]\), \(s\) for a standard semicircular element with faithful trace, \(\mu_H\) for the empirical eigenvalue measure of an \(N\)-by-\(N\) matrix, and
\[
 U_H(z)=N^{-1}\log|\det(H-zI)|,\qquad
 \Delta_H(z)=e^{U_H(z)},\qquad U_\sigma(z)=\int\log|x-z|\,d\sigma(x).
\]
Here \(\log 0=-\infty\).
Almost-sure conclusions hold for each coupling across sizes unless a coupling is specified.

1. There are zero-diagonal real symmetric matrices \(W_N\) with independent, identically distributed strict-upper entries within each size, centered with variance \(1/N\) and supported in \([-\delta_N,\delta_N]\) for deterministic \(\delta_N\to0\), such that almost surely \(3\) is an eigenvalue for every sufficiently large \(N\).
   In a second such example with absolutely continuous strict-upper entries \(3I-W_N\) is almost surely invertible for every \(N\), yet \(U_{W_N}(3)\to-\infty\) almost surely.
   In both examples \(\Delta_{W_N}(3)\to0\) almost surely and in every finite positive moment, whereas \(e^{U_\sigma(3)}>0\).
   Nevertheless \(\mu_{W_N}\Rightarrow\sigma\) and \(U_{W_N}\to U_\sigma\) in planar \(L^q_{\rm loc}\) for every finite \(q\ge1\), almost surely.
2. The [bounded free inverse](../tasks/Yin_T_F0012_v4.md#axis-b-operators) of \(3-s\) thus permits eventual singularity at finite sizes.
   In the continuous example the empirical laws of \((3I-W_N)^{-1}\) converge weakly almost surely to the law of \((3-s)^{-1}\), but their potentials tend uniformly to \(+\infty\) on \(|z-i|\le1/2\).
   Every test \((\log^+|x|)^r\), \(r>0\), has empirical integral tending almost surely to infinity.
3. With a single infinite array of independent raw entries the same shrinking support bound after normalization is possible with \(3\) an eigenvalue eventually along \(N=2^\ell\) and zero an eigenvalue eventually through all \(N\), almost surely.
4. On a dense sign matrix, one centered independent diagonal entry satisfying both (D-trunc) and the proposed vanishing average expected logarithm can preserve weak convergence and destroy almost-sure local potential convergence.
   The outcome can depend on the coupling.
   Another example with both controls has almost-sure potential convergence but \(\mathbb E\Delta_{W_N}(i)^r\to\infty\) for every \(r>0\).
5. Let \(K_N\) be real skew-symmetric with independent strict-upper \(N(0,1/N)\) entries and let \(d_j\) be independent uniforms on \([-\sqrt3,\sqrt3]\), independent of \(K_N\).
   For any deterministic \(0<\epsilon_N\le1\), put \(H_N=iK_N+\epsilon_N\operatorname{diag}(d_j)/\sqrt N\).
   Almost surely through all sizes,
   \[
    U_{H_N}(0)=-\tfrac12+\mathbf1_{\{N\ \mathrm{odd}\}}N^{-1}\log\epsilon_N+o(1).
   \]
   Thus convergence to \(U_\sigma(0)=-1/2\) through all sizes holds exactly when \(\log\epsilon_N=o(N)\) along the odd sizes.
6. At some prescribed \(a\in(0,2)\), \(P(x)=x\) admits an array with zero diagonal and (L-off) tending to one at every positive threshold, yet \(U_{W_N}(a)\to U_\sigma(a)\) almost surely and \(\Delta_{W_N}(a)\to e^{U_\sigma(a)}\) in every finite positive moment.

The first three and last assertions test both the [affine](../tasks/Yin_T_F0013_v2.md#strengthened-conclusions) and [scalar](../tasks/Yin_T_F0014_v2.md#strengthened-conclusions) questions with \(P(x)=x\).
In particular \(3\ne P(0)\) and the free denominator has a spectral gap.
The examples concern triangular arrays and leave the fixed-law determinant questions separate.

## Argument

### Semicircle convergence used below

For the zero-diagonal examples in assertions 1–3, the unperturbed sign matrices and \(iK_N\), almost-sure weak convergence to \(\sigma\) also follows from [Chin, Theorem 1.2 and Remark 1.4, pp. 3–4](https://arxiv.org/pdf/1907.12170v1#page=3).
The row variance sums are \(1-1/N\), so (1.1) and (1.2) hold with \(C=1\), and (1.3) follows from the shrinking support or the fixed Gaussian raw law.
The cited statement and coupling remark were checked for attribution.
Here is a direct verification in the cases needed.

For each fixed integer \(r\ge2\) the upper entries satisfy \(\mathbb E|W_{ab}|^r\le C_r N^{-1}\delta_N^{r-2}\), with \(\delta_N\to0\) and \(\delta_N=N^{-1/2}\) allowed for the Gaussian and sign cases.
In the expected normalized trace of a fixed power \(h\), each contributing closed walk must use each undirected edge at least twice by centering.
For \(v\) vertices and \(e\) edges its pattern contributes \(O_h(N^{v-e-1}\delta_N^{h-2e})\), and there are only finitely many patterns.
Only trees traversed twice per edge survive.
They give the semicircle moments since each edge contributes \(1/N\) from opposite traversals and the walks in order of discovery correspond to Dyck paths by recording discoveries and returns.
Moment convergence gives weak convergence of the mean measures by tightness, uniform bounds on higher even moments and determinacy of the compactly supported limit.

For a fixed real threshold the empirical distribution function changes by at most \(2/N\) when one independent strict-upper row is resampled, by the min-max principle applied to a perturbation of rank at most two.
The successive conditional expectation differences are centered and bounded by \(2/N\).
For \(|t|\le N\) their conditional exponential moments are at most \(\exp(Ct^2/N^2)\) by Taylor expansion.
Iteration gives exponentially small deviation probabilities at every fixed positive tolerance.
Taking rational thresholds proves almost-sure weak convergence under each coupling.

For the bounded shrinking supports the empirical second moments converge almost surely to one.
Indeed they equal \(2N^{-1}\sum_{a<b}|W_{ab}|^2\), with mean \(1-1/N\), independent summands bounded by \(C/N\) and total variance \(O(1/N)\).
The same exponential estimate applies by Taylor expansion with the individual variances.
For \(iK_N\) the second moment has variance \(O(N^{-2})\), which also suffices.
Weak convergence with bounded second moments yields the asserted planar convergence.
On each fixed disk the \(L^q\)-valued map \(x\mapsto\log|x-\cdot|\) is continuous for \(1\le q<\infty\) by local integrability of every finite power of the logarithm and continuity of translations.
Its norm is \(O(1+\log^+|x|)\), so the tails vanish uniformly and on compact intervals one can approximate by piecewise linear interpolation.
Integer exponents and integer disk radii suffice on a common event.

### Isolated stars

For sufficiently large \(N\) take
\[
 k=\lfloor(\log N)^{1/3}\rfloor\ge2,\qquad p=k/(9N).
\]
Let \(W_{ab}\) for \(a<b\) independently equal \(3/\sqrt k\) or \(-3/\sqrt k\) with probabilities \(p/2\) each and zero otherwise.
Use symmetry, zero diagonal and arbitrary normalized signs for the finitely many initial sizes.
The variance is \(1/N\) and (L-off) is eventually zero at every fixed threshold.

In the graph of nonzero entries let \(X\) count components consisting of a star with \(k\) leaves.
Each contributes eigenvalues \(3,-3\), since the vector of signed edge weights has Euclidean norm \(3\).
The center is unique, hence
\[
 \mathbb EX=N {N-1\choose k}p^k(1-p)^{(k+1)(N-k-1)+{k\choose2}}
             =N^{1-o(1)}.
\]
Indeed \({N-1\choose k}p^k\ge c^k\) and the absence factor is at least \(\exp(-Ck^2)\).

For later use allow unequal edge probabilities \(p_e\) and write \(V=\sum_e p_e\) over the edges exposed.
Flipping an edge changes the count by at most two since only the components meeting its endpoints are affected.
The conditional expectation difference upon revealing its indicator \(I_e\) is \((I_e-p_e)b_e\), where \(b_e\) is determined by past observations and \(|b_e|\le2\).
For \(|t|\le1\) Taylor expansion bounds its conditional exponential moment by \(\exp(Ct^2p_e)\).
Iteration followed by the exponential Markov bound with negative parameter of magnitude \(c\mathbb EX/(V+\mathbb EX)\) gives
\[
 \mathbb P(X<\mathbb EX/2)
 \le \exp\{-c'(\mathbb EX)^2/(V+\mathbb EX)\}.
\]
Here \(V=O(Nk)\), so the bound is at most \(\exp(-N^{1/2})\) eventually.
This proves the first singularity assertion by summability.

### Smoothing and the bounded free inverse

With \(B_N\) independent, real symmetric, zero-diagonal and having independent strict-upper uniforms on \([-\sqrt{3/N},\sqrt{3/N}]\), put
\[
 \widetilde W_N=(W_N+e^{-N^2}B_N)/\sqrt{1+e^{-2N^2}}.
\]
The variance and shrinking support properties persist.
The determinant at \(3\) is a nonzero polynomial in the independent continuous upper entries, as evaluation at the zero matrix shows, so it vanishes with probability zero.
Deterministically \(\|\widetilde W_N-W_N\|\le e^{-N^2/2}\) for all large \(N\) by the entry bounds.
On the event \(X\ge\mathbb EX/2\), the min-max principle puts at least \(X\) eigenvalues within \(e^{-N^2/2}\) of \(3\).
All remaining distances are at most \(CN\), whence
\[
 U_{\widetilde W_N}(3)\le -XN/2+\log(CN).
\]
This proves the almost-sure limit.
For both examples the root is always at most \(CN\), so the exceptional probability bound also gives convergence of every positive moment to zero.

The inverse maps eigenvalues by \(x\mapsto(3-x)^{-1}\).
The discontinuity at \(3\) is outside the support of \(\sigma\), so weak convergence passes to these images by testing bounded continuous functions with a cutoff near \(3\).
For the atomic example the same reasoning applies to the pseudoinverse with value zero at \(3\).
For the smoothed example at least \(X\ge N^{1-o(1)}\) inverse eigenvalues have modulus at least \(e^{N^2/2}\) eventually almost surely.
This proves the logarithmic test assertion, and on the stated disk their log distances are at least \(N^2/2-O(1)\) while all other log distances are at least \(-\log2\).
Thus the inverse potentials diverge there despite weak convergence.

### A nested array

For \(a<b\) and \(M/2<b\le M=2^\ell\), set \(k_M=\max(2,\lfloor(\log M)^{1/3}\rfloor)\).
Independently assign the raw entry the values \(\pm3\sqrt{M/k_M}\) with probabilities \(k_M/(18M)\) each, and zero otherwise.
Every variance is one.
Normalize each leading \(N\)-by-\(N\) corner by \(1/\sqrt N\).
The largest normalized support radius tends to zero since \(M<2N\) for groups present and each fixed group is divided by \(\sqrt N\).

At \(N=M\), count stars lying entirely in the last half and isolated in the entire graph.
The expectation formula for stars now uses \((M/2){M/2-1\choose k_M}\) choices, with the same probability per choice as before.
Its order is still \(M^{1-o(1)}\).
Only edges meeting the last half matter, and the same conditional expectation bound applies.
For arbitrary large \(N\), count isolated vertices in the last half of the leading corner.
Each incident edge has probability \(O((\log N)^{1/3}/N)\), so the expected count is at least \(cN\exp(-C(\log N)^{1/3})\).
The count again changes by at most two per edge and \(V=O(N(\log N)^{1/3})\).
Both failure probabilities are summable in the respective dimensions, proving the nested assertions.

### Diagonal spikes

Let \(A_N\) be a zero-diagonal real symmetric normalized sign matrix with independent strict-upper entries.
Add \(D_N\) supported at \((1,1)\), independent of \(A_N\), with entry \(\pm e^{a_N}\) of probability \(b_N/2\) each and zero otherwise.
The raw diagonal entry is \(\sqrt N(D_N)_{11}\), so the two averages in the statement are \(b_N/N\) and \(a_N b_N/N\) when \(a_N>0\).
The empirical distribution functions differ by at most \(1/N\) by interlacing, hence weak convergence persists under every coupling.

For \(a_N\ge cN\), \(c>0\), on a spike one eigenvalue has modulus \(e^{a_N}+O(\sqrt N)\) by \(\|A_N\|\le\sqrt N\).
The others interlace the original eigenvalues.
On \([-\sqrt N,\sqrt N]\) the function \(\log|x-z|\) has supremum norm and total variation \(O(\log N)\) uniformly for \(|z-i|\le1/2\).
Pairing the interlaced eigenvalues with one endpoint of each gap costs at most that variation in the unnormalized sum.
The missing endpoint costs \(O(\log N)\).
Consequently on that disk,
\[
 U_{A_N+D_N}(z)-U_{A_N}(z)=a_N/N+O((\log N)/N)
\]
whenever a spike occurs.
The base potentials converge uniformly there by weak convergence, the bounded second moments and the common Lipschitz bound in \(z\).

Take \(a_N=cN,\ b_N=1/N\).
Both averages vanish.
Under independence across sizes there are almost surely infinitely many spikes and infinitely many absences, so even local planar \(L^1\) convergence fails.
Using a single independent uniform \(V\) on \([0,1]\) and the triggers \(V\le1/N\) gives the same marginals with almost surely only finitely many spikes.
Taking instead \(a_N=N^2,\ b_N=N^{-2}\), both averages again vanish and spikes occur only finitely often under every coupling.
In the last two finite-occurrence cases all the local potential limits of the base hold.
At \(z=i\) each real eigenvalue contributes nonnegative log distance, and the spike in the last example gives \(\Delta_{A_N+D_N}(i)\ge e^{N-o(1)}\).
The lower bound \(N^{-2}e^{rN-o(1)}\) for each fixed positive \(r\)-th moment diverges.

### Gaussian skew matrices with a positive diagonal variance

Put \(G=iK_N\), \(m=2\lfloor N/2\rfloor\).
For each even \(h\le N\) the absolute determinant \(Z_h\) of any specified principal submatrix of \(G\) has the distribution
\[
 Z_h\ \stackrel{\rm law}{=}\ N^{-h/2}\prod_{j=1}^{h/2}\chi^2_{2j-1},
 \qquad b_h:=\mathbb E Z_h=N^{-h/2}(h-1)!!,\quad b_0=1,
\]
with independent factors.
This uses the Gaussian rotation in [Dumitriu and Forrester, Section 2, (2.3)–(2.4), p. 4](https://arxiv.org/pdf/0904.2216v2#page=4), checked here for attribution.
In our normalization rotate the real first row of the corresponding minor of \(K_N\) beyond its diagonal to its length times the first coordinate.
Conditionally on that row, the remaining skew block retains its independent Gaussian law under this orthogonal conjugation because its density depends only on the squared Frobenius norm.
Expansion along the first row and column therefore removes two sites and multiplies the absolute determinant by an independent \(\chi^2_{h-1}/N\).
Iteration gives the formula.

Stirling's formula gives \(\log b_m=-N/2+O(\log N)\).
For \(t=1/4\) and \(Y\sim\chi^2_j\), integration gives
\[
 \mathbb E(Y/j)^{-t}=(j/2)^t\Gamma(j/2-t)/\Gamma(j/2)=1+O(1/j).
\]
Consequently \(\mathbb E(Z_m/b_m)^{-t}\le C N^{C}\).
For a single specified maximal even minor at each size, Markov's inequality for this inverse moment and the mean gives almost surely eventually
\[
 b_m N^{-B}\le Z_m\le b_m N^B
\]
with a sufficiently large fixed \(B\).
We take the full matrix when even and delete site one when odd.
For odd \(N\) the kernel is therefore almost surely one-dimensional, and the product of nonzero absolute eigenvalues is the sum of all maximal principal absolute determinants.
Indeed this is the linear coefficient in \(\det(G+xI)\) in absolute value, and every even skew minor of \(iK_N\) of size \(m\) has sign \((-1)^{m/2}\) when nonzero by spectral pairing.
The sum has mean \(N b_m\), giving the same polynomial upper bound after increasing \(B\).
Hence in both parities \(N^{-1}\sum_{\lambda_j(G)\ne0}\log|\lambda_j(G)|\to-1/2\) almost surely.
The semicircle integral has this value by differentiating
\[
 \int |x|^u\,d\sigma(x)=\frac{2^u\Gamma((u+1)/2)}{\sqrt\pi\,\Gamma((u+4)/2)}
\]
at zero using Gamma duplication and recurrence.

Expand \(\det H_N\) in \(\epsilon_N\).
In even size the constant term has magnitude \(Z_m\).
In odd size the linear coefficient is \(F=N^{-1/2}\sum_j d_j\det G_{\widehat j}\), with the hat denoting deletion of a row and column.
Conditioning on \(G\) and on every \(d_j\) except \(d_1\) shows
\[
 \mathbb P(|F|<N^{-3} Z_m/\sqrt N)\le C N^{-3}.
\]
Also \(\mathbb E|F|\le\sqrt{3N}b_m\).
Thus in either parity the first nonzero coefficient lies in absolute value between \(b_m N^{-B}\) and \(b_m N^B\) almost surely eventually for some common \(B\).
For the remainder of orders \(r\ge2\), the expected sum of absolute terms is bounded by
\[
 b_m\sum_{r=2}^N {N\choose r}(\sqrt3\,\epsilon_N)^r.
\]
Indeed only even \(N-r\) contribute and \(b_{N-r}\le N^{r/2} b_m\).
Choose \(A>B+6\).
When \(\epsilon_N\le N^{-A}\) this expectation is \(O(b_m N^2\epsilon_N^2)\), so the remainder is bounded by \(b_m N^4\epsilon_N^2\) almost surely eventually on these sizes.
It is negligible relative to the leading term, giving the asserted formula there.

On the remaining sizes take \(u=N^{-A-5}\).
An eigenvalue within \(u\) of zero forces some diagonal entry of \(\operatorname{Im}(H_N-iuI)^{-1}\) to be at least \(1/(2Nu)\) by taking the trace.
Conditionally on all entries except the corresponding diagonal variable \(y\), the diagonal resolvent entry is \(1/(y-w)\) with \(\operatorname{Im}w\ge u\) by the Schur complement.
Its imaginary part integrates to \(\pi\) in \(y\), and the density of \(y\) is bounded by \(C\sqrt N/\epsilon_N\).
Markov's inequality and the union bound give probability at most \(C N^{5/2}u/\epsilon_N=O(N^{-5/2})\).
Thus all eigenvalues have modulus at least \(u\) eventually almost surely on these sizes.

The negative logarithms of the nonzero eigenvalue moduli of \(G\), truncated below at zero, are uniformly integrable for the normalized counting measures on almost every path.
Indeed the positive log parts converge in integral by weak convergence and the bounded second moments.
The product calculation therefore gives convergence of the negative parts in integral to the semicircle value.
Their bounded truncations converge by weak convergence after omitting at most one zero, proving the tail assertion by subtraction.
In particular at most \(o(N/\log N)\) eigenvalues of \(G\) have modulus at most \(2\sqrt{3/N}\), counting the possible zero.
For these indices the ordered eigenvalues of \(H_N\) contribute \(o(1)\) to the normalized log by the polynomial lower bound and the perturbation norm bound \(\sqrt{3/N}\).
For the other indices the log change is bounded by \(\log 2\) and tends uniformly to zero away from any fixed neighborhood of zero by the min-max principle.
Shrinking that neighborhood and using that \(\sigma\) has no atom at zero finishes the comparison.
Here \(N^{-1}\log\epsilon_N=o(1)\), as required.
This argument uses only summable probability bounds and the stated within-size independence.

### A prescribed shift where the tail condition is unnecessary

The function \(U_\sigma(a)\) is continuous on \([0,2]\) by boundedness of the density and uniform integrability of the translated logarithmic singularity.
Near zero \(\log a-U_\sigma(a)<0\), whereas \(U_\sigma(2)<\log 2\) by strict concavity of the logarithm and the zero semicircle mean.
Choose an interior root \(a\) of the difference.
Take independent raw strict-upper entries equal to \(\pm N^3\) with probabilities \(N^{-6}/2\) each, zero otherwise, with symmetry and zero diagonal.
They are centered with variance one, all of which is eventually in each (L-off) tail.
The probability of any nonzero is \(O(N^{-4})\), so almost surely eventually \(W_N=0\) and \(U_{W_N}(a)=\log a=U_\sigma(a)\).
For the moment assertion let \(J\) count the nonzero edges.
At most \(2J\) eigenvalues differ from zero and the norm is at most \(N^{7/2}\).
Thus for every fixed \(r>0\)
\[
 \Delta_{W_N}(a)^r\le a^r(1+N^{7/2}/a)^{2rJ/N}.
\]
The right side has expectation \(a^r(1+o(1))\) by the binomial generating function since \(\mathbb EJ=O(N^{-4})\).
Its contribution from \(J=0\) tends to \(a^r\), proving \(L^r\) convergence.
Here the empirical laws converge to \(\delta_0\), so the agreement concerns the prescribed determinant alone.

## Current assessment

[Selected decision](#decision-reviewed)

## Assessment history

### Decision candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T11:18 |
| status | open |
| reason | Candidate arguments for the specified triangular arrays await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The six assertions on determinants, potentials, inverse laws, couplings and the odd-size diagonal scale. |
| argument | [Argument](#argument) | Semicircle estimates, component counts, smoothing, rank-one spikes, the two diagonal scales for the Gaussian skew model, and a prescribed shift with identical limiting potentials. |

### Decision reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T11:25 |
| status | proved |
| reason | The independent check covers the exact and smoothed star examples, nested arrays, diagonal spikes, both variance scales in the Gaussian skew calculation and the prescribed-shift example. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The six assertions on determinants, potentials, inverse laws, couplings and the odd-size diagonal scale. |
| argument | [Argument](#argument) | Semicircle estimates, component counts, smoothing, rank-one spikes, the two diagonal scales for the Gaussian skew model, and a prescribed shift with identical limiting potentials. |
| review | [Independent review](../audits/reviews/Yin_R_F0396_v1.md#finding) | All six assertions and the full argument for the stated models and couplings. |
