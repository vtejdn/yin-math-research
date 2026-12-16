---
author: Yin
---

# Ordinary sites for strict pencils with summable failure and arbitrary corrections

<a id="statement"></a>
## Visibility outside any fixed positive fraction and a logarithmic cutoff

Use the [independent Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) \(W_j\) with (L-off) and (D-trunc), arbitrary coupling across sizes and \(b=\log n\).
Use one [strictly expanding tuple \(A_0,\ldots,A_g\) over a finite extension](Yin_C_F0493_v1.md#statement) of \(\mathbb C(z)\), of order \(q\), with some noise coefficient nonzero.
Set
\[
                    M=I_n\otimes A_0+\sum_j W_j\otimes A_j ,
\]
using values at a sheet point \(\omega\).
There is a deterministic initial interval \(A\) of \(o(n)\) sites and a set \(T\) determined from the diagonals and the edges touching \(A\).
One can require it to contain any prescribed fixed initial interval and the sites with any diagonal entry of modulus above one.
Except with probability \(O(n^{-B})\) for every fixed \(B\), \(|T|=o(n)\) with a deterministic rate.
These sets work for every fixed choice of the tuple.

Put \(O=T^c,\ \mathcal J=\sum_j\operatorname{ran} W_{j,O,T}\).
Allow
\[
            L=M_{O,O}-K,\qquad
       \operatorname{ran}K,\operatorname{ran}K^*
                                \subseteq \mathcal J\otimes\mathbb C^q .
\]
The following assertions concern the ordinary matrix \(L\), including its Schur complement instance when \(M_{T,T}\) is invertible.
They hold also for its transpose, with the conjugated range space in that orientation.

1. For every fixed \(0<\eta<1\), outside a finite exceptional set of base points, on each compact set of regular evaluations, the following holds almost surely eventually for all such matrices \(K\), points and ordinary isometries \(Z\) of any width \(h\) simultaneously.
   If \(J\subseteq O\setminus A\) contains at most a fixed number of sites and
\[
                          \|(LZ)_{O\setminus J}\|\le e^{-b^4},
\]
   then for every \(u\in\mathbb C^{q\times h}\) of Hilbert–Schmidt norm one, fewer than \(\eta n\) sites in \(O\) have
\[
                              |\operatorname{Tr}(u^{\mathsf T}Z_l)|\le e^{-b^3} .          \tag{1}
\]
   The finite set may depend on \(\eta\).
   Here no measurability assumption is imposed on \(K\).

2. For the tail estimate let \(K\) be determined by \(\omega\), the diagonals and edges touching \(A\cup T\), measurably.
   Put \(h_n=\lceil 400 q^2 b\rceil\) and \(\ell_k=\log^-s_k(L)\) in increasing order of singular values.
   Off a fixed finite set, on any compact regular chart, almost surely eventually except on a set of area at most \(n^{-10}\),
\[
       \ell_k\le C\log(2e q n/k)+C'+C_n\log^+(8q m_n/k)
                                      \qquad(k>h_n),                   \tag{2}
\]
   for fixed \(C,C'\) and deterministic \(m_n\to\infty,\ C_n\le C b,\ C_n m_n/n\to0\).
   The null or small-area exceptions need not have any log bound.
   In particular on the remaining set \(\ell_{h_n+1}=O(b^2)\), and
\[
             \lim_{H\to\infty}\limsup_n
              \sup_{\text{remaining points}}\frac1n
                          \sum_{k>h_n}(\ell_k-H)^+=0 .                 \tag{3}
\]
   For a single deterministic point the estimate holds there eventually almost surely with no area exclusion.
   Empty sums give zero and indices beyond the size need no test.

This narrows the loss in the [almost-sure comparison](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) to the first logarithmically many indices.
In particular it does not assert integral control across the exceptional sets.

<a id="ordinary"></a>
## Choosing sites before fixing the coefficients

Use [the two ranges of the exterior estimate](Yin_C_F0416_v1.md#choice) with the [summable schedule](Yin_C_F0450_v1.md#choice).
Use all \(g\) zero-diagonal arrays \(X_j=W_j^\circ\) in the estimate for arbitrary stacked inputs.
Initially include the prescribed interval and all the large diagonal sites in the statement.
Their count is at most \(m_n/2\) except with exponentially small probability for each fixed choice of fractions, by (D-trunc) and independent bounded concentration.
No scalar linear combination of the colors is needed in the initial test.
More explicitly, take \(A=[\lfloor\sigma n\rfloor]\) and \(m_n=\lfloor\theta n\rfloor\) with \(\theta\) sufficiently small in terms of \(\sigma\) in each step.
Use the first admissible enlargement \(T\) of size at most \(2m_n\) for the first range, with fallback to the initial set on failure.
This uses only the indicated data.
The second range of the estimate holds simultaneously over the sets of that size.
For any stacked matrices \(Y_j\) the estimate, for \(E\subseteq O,\ l\le|E|\le4l\) and \(F=T\cup E\), reads
\[
       \sum_j\|(Y_j)_{F^c}\|_{\rm HS}^2+
          \Big\|\pi_{U_l\setminus F}\sum_j X_jY_j\Big\|_{\rm HS}^2
                                                 \ge c_l l r_l^2,     \tag{4}
\]
where \(r_l\) is the \(l\)-th largest stacked site norm on \(E\).
For \(1\le l\le m_n\) use \(U_l=A,\ c_l=c_\sigma>0\).
For \(m_n<l\le\lfloor\xi_* n\rfloor\) use all rows and absolute \(c_l=c_*>0\), with \(\xi_*>0\) fixed.
Both estimates transfer to the conjugated inputs by conjugation.
The cited proofs at fixed fractions have exponentially small failure, with \(c_\sigma\) independent of the smaller \(\theta\).
Let \(\sigma\downarrow0\) in steps with \(\theta(1+c_\sigma^{-1})\to0\), making the steps start late enough that \(1+c_\sigma^{-1}\le b\), \(m_n\to\infty\) and failure in the \(j\)-th step is bounded by \(n^{-j}\).
Also impose an upper bound tending to zero on the mean over \(n\) sites of the sum over colors of diagonal squared moduli truncated at one, with the same probability convention by (D-trunc) and bounded concentration.
This selection is independent of the coefficient tuple.

<a id="spread"></a>
## An arbitrary linear functional on an entire frame

On fixed compact regular sets the active noise has a uniformly injective stacked map in both orientations by [duality](Yin_C_F0424_v1.md#pairs).
Let \(v\) be any unit combination of columns of \(Z\).
With \(r_1',r_2',\ldots\) the decreasing ordinary site norms of \(v\), take
\[
                      f(l)=\sum_{i>l}(r_i')^2+ e^{-2b^4}.
\]
Use (4) with ordinary input \(A_j v_i\) at each site \(i\), and choose the values on \(T\) to represent \(-Kv\) on \(O\), possible by the range assumption.
On the tested ordinary rows off \(J\) the output is \(L v\) minus the drift and diagonal terms, the latter bounded by a constant times the site norms.
Use the \(l\) largest sites for \(E\), adding the sources \(J\) in the second range only, possible since \(m_n\to\infty\).
In the first range \(J\cap A=\varnothing\).
The [ordinary recurrence with drift](Yin_C_F0417_v2.md#spread) therefore gives
\[
                 f(l-1)\le\big(1+C(1+c_l^{-1})/l\big)f(l)
                                     \quad(1\le l\le\lfloor\xi_*n\rfloor).
\]
The product of these factors is at most \(e^{C' b^2}\).
Thus after omitting **any** \(\lfloor\xi_*n\rfloor\) or fewer ordinary sites, the norm of \(v\) is at least \(e^{-C''b^2}\) eventually.

Suppose (1) held at at least \(\eta n\) sites.
Form \(q\) copies \(x_i=Z u_i^{\mathsf T}\), where \(u_i\) is row \(i\) of \(u\), and restrict all copies to \(O\setminus J\).
Their scalar trace on sites is the stated observation.
The combined residual is at most \(e^{-b^4}\) modulo the correction range for omissions \(T\cup J\).
Indeed the original correction is allowed, the ordinary columns removed on \(J\) add only terms through \(W_{j,O\setminus J,J}\), and the squared coefficient norms sum to one.
On at least \(\eta n/2\) remaining sites the observation norm is at most \(\sqrt n e^{-b^3}\) in total.
Apply [partial recovery (2)](Yin_C_F0495_v1.md#statement) at fraction \(\eta/2\) with zero observation space, any fixed dimension exponent and its coordinate parameter small enough that its enlarged set has size below \(\xi_* n/2\).
Include the required finite base point exclusions.
The combined norm outside that set and \(J\) is at most
\[
                          e^{C b^2}(e^{-b^4}+\sqrt n e^{-b^3}).
\]
But the preceding lower bound for unit combinations implies at least \(e^{-C''b^2}\) there by summing over the copies.
This is impossible for large \(n\).
No estimate depends on \(h\).
Apply the same argument to transposed coefficients on the conjugated inputs to prove the other orientation.

<a id="tail"></a>
## Summing the deletion probabilities beyond the cutoff

Use the [dimension-sensitive visibility estimate (7)–(10)](Yin_C_F0416_v1.md#visibility) in its [arbitrary drift form](Yin_C_F0417_v2.md#spread).
We specify the probabilities and constants because (1) alone would only test very small residuals.
For \(J=\varnothing\) and an isometry of width \(d\) and residual at most \(e^{-t}\), apply (4) to the stacked site matrices of the images under \(A_j\), using \(d e^{-2t}\) as the residual term in \(f\).
The squared site norms are now at most \(q\), leaving \(f(\lfloor d/(2q)\rfloor)\ge d/2\).
Iteration or monotonicity to \(\lfloor\xi_0 n\rfloor\), for sufficiently small fixed \(\xi_0\le\xi_*\), gives the lower bound in (8) there with
\[
           C_n=C_2(1+c_\sigma^{-1})
\]
for a fixed sufficiently large \(C_2\).
In particular (9) there uses the threshold
\[
                        C\log(e q n/d)+C_n\log^+(4q m_n/d).
\]
Here \(C\) is independent of the two shrinking fractions.
The schedule gives the asserted bounds on \(C_n\).
At and above this threshold, increasing \(C,C_2\) if necessary, every output unit direction sees a projected noise coefficient norm at least \(e^{-t/(16(q+1))}\) on at least \(\beta n\) ordinary sites outside \(A\), as in (10) there, for fixed \(\beta>0\).
This holds for the left and right tests.

For clarity, the mass and cap used for this last step come from the fixed last fraction \(\xi_0\), where (4) has constant \(c_*\).
The Gaussian argument of the visibility proof uses just these bounds after normalization and the compact joint noise margins to choose \(\beta\).
The additional omission of \(A\) costs a vanishing fraction.
The diagonal terms on \(O\) are bounded and their normalized sum of squares tends to zero on the scheduled events, so on a capped vector their contribution is below the required fixed tolerance eventually.
The [rectangular comparison with erased columns and arbitrary drift](Yin_C_F0417_v2.md#flat) at width one has exponentially small failure at each deterministic point uniformly in the compact coefficient bounds.
Indeed in the [projection and covariance proof](Yin_C_F0399_v1.md#flat) and [comparison on new rows](Yin_C_F0399_v1.md#cross) the fixed meshes, rank margins and all positive exponents are uniform by compactness.
The additional unrestricted inputs on \(T\) and erasures use the same fixed small erasure allowance, their column ranges projected away as in the [added terms test](Yin_C_F0411_v1.md#flat).
No conditioning on the random choice of \(T\) or correction is needed for these uniform erasure tests.

Use [reverse restoration (11)–(13)](Yin_C_F0416_v1.md#deletion) with \(I=O\), conditioning first on the diagonals, edges touching \(A\), then edges touching \(T\).
The correction is frozen and the remaining interior edges have their original independent laws.
At each deterministic point and each \(k>h_n\), test
\[
                    t_k=C\log(2e q n/k)+C'+C_n\log^+(8q m_n/k).
\]
This is above the visibility threshold for every width at least \(k/2\) by at least \(C'\).
The restoration proof only uses that threshold, a sufficiently large fixed additive constant and \(k\ge l_q\) there, eventually automatic here.
In detail, the steps number \(j_k=\lfloor k/(4q)\rfloor\) for \(q>1\) and \(\lfloor k/2\rfloor\) otherwise.
The original left isometry loses at most \(q j_k\) dimensions by vanishing constraints.
The right one loses at most \(q j_k+q^2+q\le k/2\) for \(q>1\) and at most \(j_k\) otherwise.
Thus each step on a violation \(\ell_k>t_k\) has at least \(\beta n/2\) good choices producing the two tests (12)–(13) there.
For a fixed list, upon reverse exposure the probability of the two tests together is at most \(\beta/4\) per step, by the same row concentration argument with \(C'\) sufficiently large and then \(n\) large.
Only coefficients on the new edges enter that argument, with the same compact bounds and projection thresholds.
The drift does not occur in an off-site block.
The comparison of expected counts bounds the probability of a violation together with the simultaneous tests by \(2^{-j_k}\).
In particular this argument does not condition the row laws on visibility.

The sum over \(k>h_n\) is \(O_q(n^{-60})\) since \(h_n\ge400 q^2\log n\).
Adding the scheduled and exponential failures once gives \(O(n^{-40})\) at each deterministic point, uniformly on the fixed compact chart.
This proves (2) by summability at a fixed point or by integration followed by Markov at area \(n^{-10}\) and summability.
The conclusion applies to the transpose by identity of singular values.
Finally the first two terms in \(t_k\) have uniformly vanishing normalized excess by integrability of \(\log(1/x)\) on \((0,1]\), and the normalized sum of the third term is \(O_q(C_n m_n/n)=o(1)\) by the same integral.
This gives (3) and the stated bound at \(h_n+1\).

## Current assessment

[Selected decision](#decision-cutoff-reviewed)

## Assessment history

### Decision cutoff-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-16T01:42 |
| status | open |
| reason | The two-range exterior schedule and partial recovery give simultaneous visibility. Starting reverse restoration beyond a logarithmic cutoff makes the exceptional probabilities summable. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Ordinary matrices](#statement) | Site construction, simultaneous spread with sources and the two forms of the tail test. |
| argument | [Exterior bounds](#ordinary) | Full argument beginning with the schedule and allowed information. |
| support | [All frame widths](#spread) | Applying zero-space recovery with additional omissions. |
| support | [Reverse exposure](#tail) | Visible dimensions, probabilities, area exception and excess. |
| dependency | [Independent Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Array assumptions and independence. |
| dependency | [Strictly expanding tuple \(A_0,\ldots,A_g\) over a finite extension](Yin_C_F0493_v1.md#statement) | Strict expansion on regular sheets. |
| dependency | [Almost-sure comparison](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Intended application. |
| dependency | [The two ranges of the exterior estimate](Yin_C_F0416_v1.md#choice) | Two ranges and measurable construction. |
| dependency | [Summable schedule](Yin_C_F0450_v1.md#choice) | Failure schedule for the exterior tests. |
| dependency | [Duality](Yin_C_F0424_v1.md#pairs) | Uniform joint kernel estimates. |
| dependency | [Ordinary recurrence with drift](Yin_C_F0417_v2.md#spread) | Recurrence and restoration with arbitrary drift. |
| dependency | [Partial recovery (2)](Yin_C_F0495_v1.md#statement) | Recovery modulo the correction range. |
| dependency | [Dimension-sensitive visibility estimate (7)–(10)](Yin_C_F0416_v1.md#visibility) | Dimension-sensitive cap and detection threshold. |
| dependency | [Rectangular comparison with erased columns and arbitrary drift](Yin_C_F0417_v2.md#flat) | Erased inputs and general drift projection. |
| dependency | [Projection and covariance proof](Yin_C_F0399_v1.md#flat) | Uniform rank and mesh bounds. |
| dependency | [Comparison on new rows](Yin_C_F0399_v1.md#cross) | Uniform row comparison and failure exponents. |
| dependency | [Added terms test](Yin_C_F0411_v1.md#flat) | Removal of unrestricted columns. |
| dependency | [Reverse restoration (11)–(13)](Yin_C_F0416_v1.md#deletion) | Left and right tests, linear concentration and count of lists. |

### Decision cutoff-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-16T01:47 |
| status | proved |
| reason | The summable schedule leaves exponential precision for the omission argument and enough independent rows for the tail. Independent inspection verified the arbitrary-width observation and area estimate. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Ordinary matrices](#statement) | Site construction, simultaneous spread with sources and the two forms of the tail test. |
| argument | [Exterior bounds](#ordinary) | Full argument beginning with the schedule and allowed information. |
| support | [All frame widths](#spread) | Applying zero-space recovery with additional omissions. |
| support | [Reverse exposure](#tail) | Visible dimensions, probabilities, area exception and excess. |
| dependency | [Independent Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Array assumptions and independence. |
| dependency | [Strictly expanding tuple \(A_0,\ldots,A_g\) over a finite extension](Yin_C_F0493_v1.md#statement) | Strict expansion on regular sheets. |
| dependency | [Almost-sure comparison](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Intended application. |
| dependency | [The two ranges of the exterior estimate](Yin_C_F0416_v1.md#choice) | Two ranges and measurable construction. |
| dependency | [Summable schedule](Yin_C_F0450_v1.md#choice) | Failure schedule for the exterior tests. |
| dependency | [Duality](Yin_C_F0424_v1.md#pairs) | Uniform joint kernel estimates. |
| dependency | [Ordinary recurrence with drift](Yin_C_F0417_v2.md#spread) | Recurrence and restoration with arbitrary drift. |
| dependency | [Partial recovery (2)](Yin_C_F0495_v1.md#statement) | Recovery modulo the correction range. |
| dependency | [Dimension-sensitive visibility estimate (7)–(10)](Yin_C_F0416_v1.md#visibility) | Dimension-sensitive cap and detection threshold. |
| dependency | [Rectangular comparison with erased columns and arbitrary drift](Yin_C_F0417_v2.md#flat) | Erased inputs and general drift projection. |
| dependency | [Projection and covariance proof](Yin_C_F0399_v1.md#flat) | Uniform rank and mesh bounds. |
| dependency | [Comparison on new rows](Yin_C_F0399_v1.md#cross) | Uniform row comparison and failure exponents. |
| dependency | [Added terms test](Yin_C_F0411_v1.md#flat) | Removal of unrestricted columns. |
| dependency | [Reverse restoration (11)–(13)](Yin_C_F0416_v1.md#deletion) | Left and right tests, linear concentration and count of lists. |
| review | [Independent review](../audits/reviews/Yin_R_F0506_v1.md#finding) | All statements with their separate restrictions on the information determining the correction. |
