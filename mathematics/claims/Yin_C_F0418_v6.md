---
author: Yin
---

# Brown convergence in probability for rational evaluations with injective free denominator

<a id="statement"></a>
## Arbitrary affine realizations

Use the [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) \(W=W^{(N)}\) with centered strict upper entries of second absolute moment \(1/N\) and real diagonals.
For each color assume
\[
     \frac1N\sum_{i<l}\mathbb E\big[|W_{j,il}|^2
                 \mathbf1_{\{|W_{j,il}|>\eta\}}\big]\to0
          \quad(\eta>0),\qquad
     \frac1N\sum_i\mathbb E\min(1,|W_{j,ii}|^2)\to0 .
\]
No hypothesis on entry directions, diagonal moments or coupling across sizes is needed.
Take any fixed affine blocks with \(D,Q\) square of sizes \(m,h\), and write
\[
        R=D-CQ^{-1}B,\qquad L_w=\begin{pmatrix}D-wI_m&C\\ B&Q\end{pmatrix}.
\]
Let \(s\) be a free standard semicircular tuple in a finite von Neumann algebra with faithful normal tracial state.
Assume only that \(Q(s)\) is injective.
Write \(\mu\) for the Brown probability of \(R(s)\) with normalized traces, using the affiliated inverse.
Both \(Q(0)\) and the zero-input numerator \(L_w(0)\) may be singular for **all** \(w\).

Use a bounded metric \(d_{\rm w}\) for weak convergence on the plane.
On \(E_N=\{\det Q(W)\ne0\}\) let \(\mu_N\) count eigenvalues of \(R(W)\) with algebraic multiplicities and weights \(1/(mN)\).
Then
\[
          \mathbb P\{E_N,\ d_{\rm w}(\mu_N,\mu)>\epsilon\}\to0
                                                       \quad(\epsilon>0).
                                                                         \tag{1}
\]
In particular if \(\mathbb P(E_N)\to1\), weak convergence in probability and weak convergence of the means hold with any measurable probability assignment on failures.
Along sizes with \(\liminf\mathbb P(E_N)>0\) these conclusions hold under the conditional laws given \(E_N\).
The assertion on intersections in (1) need not supply a conditional estimate if the success probabilities tend to zero.

There are also two full-sequence regularizations.

* For **every** deterministic \(a_N>0\), evaluate \(R\) exactly at \(W(a_N)=(W+a_N G)/\sqrt{1+a_N^2}\), where the \(G_j\) are additional independent normalized GUE matrices independent of \(W\).
  This is defined almost surely at every sufficiently large size.
  Its empirical eigenvalue probabilities converge weakly in probability to \(\mu\) and their means converge weakly to \(\mu\).
* At each sufficiently large \(N\), take the limit on the Riemann sphere as \(a\downarrow0\) of those empirical probabilities at \(W(a)\), holding \(W,G\) fixed.
  Almost surely this gives the [projective roots](Yin_C_F0418_v5.md#projective) of the first nonzero Taylor coefficient form in \(a\) of the homogenized numerator determinant.
  Both the resulting random probability and its conditional mean given \(W\) agree with the exact evaluation on \(E_N\).
  They converge weakly in probability on the sphere to \(\mu\), with vanishing expected mass at infinity.
  Moving any mass at infinity to the origin gives the planar conclusions, including convergence of the mean measures.
  Irrelevant finitely many smaller sizes may use any probability assignment, retaining the exact measure whenever defined.

For a planar probability \(\nu\) put
\[
       V_\nu(w)=\int(\log|w-y|-\log^+|y|)\,d\nu(y),\qquad
                       \ell(\nu)=\int\log^+|y|\,d\nu(y).
\]
For each planar convergence in probability just stated the centered potentials converge in \(L^p\) on every fixed disk of finite positive radius with every finite positive moment of the norm error tending to zero, \(1\le p<\infty\), under the same laws.
For (1) alone use an indicator of \(E_N\) in the moment assertion.
When \(\ell\) is finite for the individual probabilities, convergence of ordinary potentials \(U=V+\ell\) in any of these norms in probability or in a fixed positive moment holds exactly when the scalar \(\ell\) converges to \(\ell(\mu)\) in the corresponding mode.
For the exact-event assertion alone both errors use the event indicator.

This result for [F0012, Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) covers R1, R2 and R3 under their common free injectivity hypothesis, including \(R=x_1 x_2^{-1}\) whose numerator may be reduced to \(x_1-w x_2\).
It gives neither an assertion of almost-sure convergence under these array conditions nor an eventual invertibility test or a Moore–Penrose prescription for singular sizes.

<a id="generic"></a>
## Generic invertibility without a scalar base point

Work first with inputs whose joint law in the real space of Hermitian tuples has a density at each size, keeping all the hypotheses.
Use the [affiliated Schur identity](Yin_C_F0394_v1.md#proof).
It gives a probability \(\mu\) with finite positive logarithmic moment, finite free log of \(Q(s)\), and
\[
               m U_\mu(w)=(m+h)l(L_w(s))-h\,l(Q(s)),                   \tag{2}
\]
writing \(l\) for the log Fuglede–Kadison determinant with the trace normalized in the indicated corner.
The [Gaussian substitution argument](Yin_C_F0418_v5.md#generic) for \(Q\) uses just injectivity at \(s\).
Indeed the [fixed-law theorem](Yin_C_F0385_v17.md#statement) gives eventual almost-sure invertibility of \(Q\) on auxiliary normalized GUE tuples, since injectivity excludes a shrunk subspace and the planar laws exclude an obstructed block.
Thus for each size \(u\ge n_0\) for some fixed \(n_0\) there is a Hermitian tuple \(X^{(u)}\) with \(\det Q(X^{(u)})\ne0\).
By the polynomial null-set test, in the density model every physical principal restriction on at least \(n_0\) sites has invertible denominator almost surely.
The test is applied separately to the finitely many restrictions at each size.
Consequently all such restrictions have invertible numerator almost surely at an independent uniform level on any fixed disk, by the characteristic identity with nonzero leading coefficient.
No restriction on fewer sites is needed.

Use just one of the tuples \(X^{(u)}\) to triangularize \(L_w\).
Its evaluation has nonzero determinant over \(\mathbb C(w)\) by the same identity.
Apply [the two-sided algebraic flag](Yin_C_F0424_v1.md#flag) to the coefficient tuple of \(L_w\) including its drift.
It supplies source and target basis changes over a fixed finite extension, specializing to square diagonal pencils
\[
             M_\alpha(w)=D_\alpha(w)\otimes1+
                                  \sum_j B_{\alpha j}(w)\otimes W_j
\]
of sizes \(q_\alpha\) in channels with [strict expansion](Yin_C_F0424_v1.md#statement) on every sheet off finitely many points.
Use one common measurable sheet selection throughout, and write \(\beta(w)\) for the log absolute determinant of the one-site basis factors in the original determinant.
More explicitly if the triangular pencil is \(U L_w V\), then \(\beta=-\log|\det U|-\log|\det V|\).
The full and principal factorizations use \(\beta\) times the number of retained sites.
They imply the simultaneous invertibilities for every block at the independent level, almost surely.

At every fixed regular level the free identity is
\[
           (m+h)l(L_w(s))=\beta(w)+
                               \sum_\alpha q_\alpha l(M_\alpha(w;s)).    \tag{3}
\]
Indeed each diagonal tuple has no shrunk subspace by strict expansion, and a block without noise is scalar with nonzero constant value at that level.
The whole tuple is nonshrunk, for example by the triangular form and projecting onto the last source block followed by induction on the remaining columns.
Explicitly the image span on the kernel of that projection lies in the earlier target blocks and has at least the kernel dimension by induction.
The last target projection has dimension at least that of the last source projection by the diagonal tuple.
Apply the fixed-law theorem to auxiliary GUE evaluations at the fixed level, where all these logs are finite in the limit and no parity obstruction is present.
The finite determinant factorization gives (3) by taking these limits.

<a id="loss"></a>
## Discarding the large singular contribution at two levels

Let \(w,w'\) be independent uniform levels on one disk centered at zero, independent of the arrays.
Use the [ordinary elimination for strict blocks](Yin_C_F0417_v2.md#statement) with all colors.
Take the same \(T_0\) at both levels, using as initial sites the first \(n_0\) sites and all sites with any diagonal of modulus above one.
This initial set has negligible relative size in probability by (D-trunc).
The construction is independent jointly with the input of the two levels.
For a diagonal block write \(M=M_\alpha(w)\), \(q=q_\alpha\), \(O=T_0^c\), and
\[
      H=M_{T_0,T_0},\qquad K=M_{O,T_0}H^{-1}M_{T_0,O},\quad
      L=M_{O,O}-K,\qquad x(w)=\log^-s_1(L).
\]
Use zero for the empty loss and omit events of vanishing probability on which \(|O|<N/2\).
Then
\[
 \begin{split}
   \log|\det M|-N q\,l(M_\alpha(w;s))
     &= Y(w)-x(w)+o_{\mathbb P}(N),\\
   Y(w)&=\log|\det H|+\sum_i\log^+s_i(K),\\
                       Y(w)-Y(w')&=o_{\mathbb P}(N).                    \tag{4}
 \end{split}
\]

For a scalar block without noise, \(K=0\), and (4) follows from \(|T_0|=o_{\mathbb P}(N)\) and finiteness of the fixed level logarithms almost everywhere.
For noisy blocks we explain the application of [the comparison with the free singular logs](Yin_C_F0418_v5.md#defect).
Exhaust the disk by compact subsets of the regular levels.
On each there are compact strictly expanding coefficient bounds over all sheets, with fixed active sets and positive active norm margins, since the [surface of evaluations](Yin_C_F0423_v1.md#curve) is compact above a compact set.
The added site diagonals on \(O\) are bounded and have negligible normalized squared sum in probability by truncation.
The two range conditions on the correction follow from Hermitian reflection, and it uses only revealed data and the level.

By [weak singular convergence](Yin_C_F0397_v1.md#weak) at each fixed regular level and integration, bounded clipped log sums for the full block give the free limits in joint probability, normalized by \(N\) with weight \(q\).
The same holds for \(L\) since padding and the correction cost \(O(q|T_0|)\) in rank.
The negative clip after removing \(x(w)\) is controlled by the strict second-index estimate.
The ordinary term \(M_{O,O}\) has squared Hilbert–Schmidt norm \(O_{\mathbb P}(N)\) by boundedness of its drift and site diagonals and the off-diagonal second moments.
Thus, as in the cited comparison, its effect on the top \(q|T_0|\) positive logs after adding it to \(-K\) costs \(o_{\mathbb P}(N)\).
The remaining positive tail is controlled by rank interlacing and that square bound.
Free clips can be removed by finiteness in (3).
The determinant identity with \(H\) now gives the first line of (4).

For the last line take the family of all minors of \(K\) through order \(\min(q|T_0|,q|O|)\) multiplied by \(\det H\).
These are signed bordered minors as in the cited comparison.
They include the nonzero order-zero expression over the field by the principal invertibilities, and their degrees in a fixed list of algebraic coefficients are \(O(1+|T_0|)\), now including the drift entries.
The log maximum differs from \(Y\) by at most the log of the largest exterior dimension through those orders, \(o_{\mathbb P}(N)\).
The [area estimate on the finite extension](Yin_C_F0423_v1.md#statement) conditional on the input and sites therefore gives the last line of (4) by Markov and exhaustion.

<a id="comparison"></a>
## Signed transfer with arbitrary drift

We claim
\[
                               x(w)-x(w')=o_{\mathbb P}(N)              \tag{5}
\]
for each noisy block.
Suppose otherwise and exchange levels if necessary.
For some \(c>0\) on a subsequence we have events with positive lower probability on which
\[
                              x(w)-x(w')\ge cN .                        \tag{6}
\]
Pass further so that every physical phase distance \(d_N(\sigma)\) on this active set has a limit, possible since there are finitely many patterns and the distances are bounded.
There is a pattern with zero limit and a compatible form on the block.
Indeed if none exists then on each compact subset of regular levels the [signed first-index test](Yin_C_F0417_v2.md#signed) gives \(x(w)=o_{\mathbb P}(N)\).
For patterns with nonzero limiting distance use a fixed lower bound on that distance.
For any remaining pattern without a form, the coefficient distance is continuous and positive on every sheet by the [strict coefficient criterion](Yin_C_F0424_v1.md#statement), hence bounded below on each such compact set.
Existence of a form and its transpose sign are fixed off the finite exceptional set by the field flag.
Exhaustion would contradict (6).

Fix such a pattern and a field solution \(S\).
If several patterns were available, only one would be needed.
Exhaust by compact sets avoiding the further finite exceptions of the [basis and square subsystem](Yin_C_F0421_v3.md#basis) and the [area comparison in both parities](Yin_C_F0422_v2.md#statement) for that formula.
Choose a single such set of positive area on which imposing membership of **both** levels retains the positive lower bound at a possibly smaller constant.
Use the product law of two independent uniform levels on this set and the original inputs.
All coefficients and the form have the required bounds, including the inverse of the form, as do the rational multiplier \(C\) and its inverse for sufficiently small shifts.

Apply [relative alignment for arbitrary drift](Yin_C_F0421_v3.md#statement) at \(w\) with \(b=c,\ 0<\epsilon<c/8\).
The initial sites ensure that every needed principal block has at least \(n_0\) sites.
The result requires transpose sign \(\tau=-1\) in the compatible form and supplies another elimination \(T\), a deterministic gauge \(\widehat U\) and shifts tending to zero in probability.
On subevents of positive lower probability along a further subsequence, for
\[
    A(v)=C(v)\widehat U_{T^c}^*L(T;v)\widehat U_{T^c},\qquad
     k=\min(q|T|,q|T^c|),\qquad \rho_v=\rho(A(v),k),
\]
where \(L(T;v)\) is the new Schur complement at level \(v\), we have
\[
                              \log\rho_w\le-x(w)+\epsilon N .
\]
The minor signs use \(d=q|T^c|\) in [the ratio for arbitrary dimension](Yin_C_F0422_v2.md#statement).
All choices of physical data use the input and deterministic specifications including the threshold law.
Thus they are jointly independent with the inputs of both actual level draws, using \(w'\) only to restrict the events.

The whole block and its eliminated restriction are invertible over the field almost surely as functions of the level.
The multiplier is also invertible over the field with probability tending to one by the uniform small-shift bound.
Consequently the signed area comparison, using the same shifts, gauge, site set and input at \(w'\), gives
\[
                       \log\rho_{w'}-\log\rho_w=o_{\mathbb P}(N)
\]
in the ambient law, without conditioning on (6) or the retained events.
At \(w'\) the ordinary term of \(A(w')\) has polynomial norm outside vanishing probability and its correction has rank at most \(k\).
The universal first singular inequality for the ratio and bounded inversion of \(C(w')\) give
\(\log^-s_1(L(T;w'))\ge-\log\rho_{w'}-O(\log N)\) there.
By [the common inverse comparison](Yin_C_F0421_v3.md#preparation), equation (5) there, this left side differs from \(x(w')\) by \(o_{\mathbb P}(N)\).
Thus on the retained events after removing vanishing probability,
\[
                       x(w')\ge x(w)-\epsilon N-o(N).
\]
This contradicts (6), proving (5).

<a id="limits"></a>
## Canceling the denominator and removing the input noise

In the density model apply the finite Schur identity and triangular factorization, then (2)–(4).
We get at each of the two random levels \(v\)
\[
        mN(U_{\mu_N}(v)-U_\mu(v))
         = Nh\,l(Q(s))-\log|\det Q(W)|+
                   \sum_\alpha\big(Y_\alpha(v)-x_\alpha(v)\big)
                        +o_{\mathbb P}(N) .
\]
The basis term cancels exactly.
Subtract the two equations and use (4)–(5).
The denominator disappears and the potential difference between the levels, after subtracting the free one, converges to zero in probability.
The [two-level argument](Yin_C_F0418_v1.md#two) therefore gives weak convergence in probability.
It uses uniform boundedness of the centered disk norms at power two to pass to mean absolute error between levels, followed by disk integration, the distributional Laplacian and full mass of the free target.

The [input noise argument](Yin_C_F0418_v5.md#noise) now applies.
For every deterministic sequence \(a_N>0\) the perturbed arrays have densities and obey both negligibility conditions by the two elementary truncation bounds there, since both input multipliers have modulus at most one.
The density conclusion proves the first regularization result, including mean weak convergence by bounded tests.
For each fixed sufficiently large size the empirical probability tends almost surely on \(E_N\) to \(\mu_N\) as \(a\downarrow0\) by continuity there.
Choose a deterministic \(a_N>0\) so small that on \(E_N\) the probability of distance above \(1/N\) from that exact value is below \(1/N\) in intersection.
This and the perturbed conclusion give (1).
The conditional conclusions follow by division by the success probability, and bounded continuous tests give the means.

For the second regularization use the [projective argument](Yin_C_F0418_v5.md#projective) at sizes \(N\ge n_0\).
In these sizes the leading coefficient up to sign for the numerator at each positive rational \(a\) equals the nonzero denominator determinant almost surely.
Hence the Taylor form exists and almost surely the denominator is invertible at every sufficiently small positive \(a\) by analyticity.
The projective root multiset is continuous in the projective class of the nonzero homogeneous form, so division by the first nonzero Taylor power gives the asserted fixed-size limit.
A second deterministic choice of \(a_N\) comparing in a bounded weak metric on the sphere now works without \(E_N\).
The same bounded continuous tests and conditional expectation argument give convergence on the sphere and, by the vanishing expected tails near infinity, on the plane after the stated reassignment.

Finally the [centered kernel](Yin_C_F0393_v1.md#kernel) is bounded and continuous into each indicated disk norm, including for probabilities with infinite \(\ell\).
Apply it to the weak limits, using \(\mu\) itself as the assignment off \(E_N\) when proving the intersection assertion.
The scalar equivalences follow by the [constant comparison](Yin_C_F0418_v4.md#limits).
For \(x_1 x_2^{-1}\) use \(D=0,\ C=-x_1,\ B=1,\ Q=x_2\).
Adding \(w\) times the lower block row to the upper gives the stated numerator reduction, and \(s_2\) is injective by its semicircular law.

## Current assessment

[Selected decision](#decision-injective-reviewed)

## Assessment history

### Decision injective-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T18:50 |
| status | open |
| reason | A single matrix substitution gives the strict flag without a scalar base point. Starting the elimination above the generic invertibility cutoff allows the relative comparison with either ordinary parity. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Rational limits](#statement) | Exact evaluations on success, arbitrary positive input scales, projective roots and potential modes. |
| argument | [Generic inputs](#generic) | Full proof beginning with principal invertibility, triangularization and free logs. |
| support | [Large logarithms](#loss) | Ordinary free comparison and two-level cancellation of the bordered terms. |
| support | [Last loss](#comparison) | Signed transfer on the same algebraic branches with either parity. |
| support | [Probability limits](#limits) | Weak convergence, two orders of regularization and the exact event. |
| dependency | [Independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Independence, variance and both truncation conditions. |
| dependency | [Projective roots](Yin_C_F0418_v5.md#projective) | Homogenization, root continuity, conditional means and reassignment at infinity. |
| dependency | [F0012, Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Operator and domain terminology. |
| dependency | [Affiliated Schur identity](Yin_C_F0394_v1.md#proof) | Free determinant class, Schur formula and Brown probability. |
| dependency | [Gaussian substitution argument](Yin_C_F0418_v5.md#generic) | Generic denominator argument only, at sufficiently large sizes. |
| dependency | [Fixed-law theorem](Yin_C_F0385_v17.md#statement) | Gaussian witnesses and free block log identity by simultaneous limits. |
| dependency | [The two-sided algebraic flag](Yin_C_F0424_v1.md#flag) | Strict blocks over a fixed finite extension from a finite substitution. |
| dependency | [Strict expansion](Yin_C_F0424_v1.md#statement) | Coefficient distance, active sets and simultaneous signs. |
| dependency | [Ordinary elimination for strict blocks](Yin_C_F0417_v2.md#statement) | Common sites, spread and second-index estimates with general drift. |
| dependency | [The comparison with the free singular logs](Yin_C_F0418_v5.md#defect) | Positive-tail and bordered-minor comparison at small rank. |
| dependency | [Surface of evaluations](Yin_C_F0423_v1.md#curve) | Compactness over a regular compact set and specialization. |
| dependency | [Weak singular convergence](Yin_C_F0397_v1.md#weak) | Weak singular law for the full fixed-level block. |
| dependency | [Area estimate on the finite extension](Yin_C_F0423_v1.md#statement) | Uniform bound for maxima of algebraic minors. |
| dependency | [Signed first-index test](Yin_C_F0417_v2.md#signed) | Exclusion unless a signed form is compatible. |
| dependency | [Basis and square subsystem](Yin_C_F0421_v3.md#basis) | Single choice over the field and uniform bounds for small shifts. |
| dependency | [Area comparison in both parities](Yin_C_F0422_v2.md#statement) | Ratio through one order beyond the rank, both parities and the area estimate. |
| dependency | [Relative alignment for arbitrary drift](Yin_C_F0421_v3.md#statement) | Upper estimate on positive subevents and shared parameters. |
| dependency | [The common inverse comparison](Yin_C_F0421_v3.md#preparation) | Equation (5) for the two elimination choices. |
| dependency | [Two-level argument](Yin_C_F0418_v1.md#two) | Passage from differences of potentials to weak convergence. |
| dependency | [Input noise argument](Yin_C_F0418_v5.md#noise) | Preservation of the array conditions and exact-event approximation. |
| dependency | [Centered kernel](Yin_C_F0393_v1.md#kernel) | Bounded continuity into disk norms. |
| dependency | [Constant comparison](Yin_C_F0418_v4.md#limits) | Equivalence of ordinary potential and scalar modes. |

### Decision injective-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T18:55 |
| status | proved |
| reason | Strict flags of the affine numerator permit relative comparison at two generic levels without a scalar base point. Independent inspection verifies the free Schur formula, full density argument, exact-event estimate and the two regularizations. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Rational limits](#statement) | Exact evaluations on success, arbitrary positive input scales, projective roots and potential modes. |
| argument | [Generic inputs](#generic) | Full proof beginning with principal invertibility, triangularization and free logs. |
| support | [Large logarithms](#loss) | Ordinary free comparison and two-level cancellation of the bordered terms. |
| support | [Last loss](#comparison) | Signed transfer on the same algebraic branches with either parity. |
| support | [Probability limits](#limits) | Weak convergence, two orders of regularization and the exact event. |
| dependency | [Independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Independence, variance and both truncation conditions. |
| dependency | [Projective roots](Yin_C_F0418_v5.md#projective) | Homogenization, root continuity, conditional means and reassignment at infinity. |
| dependency | [F0012, Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Operator and domain terminology. |
| dependency | [Affiliated Schur identity](Yin_C_F0394_v1.md#proof) | Free determinant class, Schur formula and Brown probability. |
| dependency | [Gaussian substitution argument](Yin_C_F0418_v5.md#generic) | Generic denominator argument only, at sufficiently large sizes. |
| dependency | [Fixed-law theorem](Yin_C_F0385_v17.md#statement) | Gaussian witnesses and free block log identity by simultaneous limits. |
| dependency | [The two-sided algebraic flag](Yin_C_F0424_v1.md#flag) | Strict blocks over a fixed finite extension from a finite substitution. |
| dependency | [Strict expansion](Yin_C_F0424_v1.md#statement) | Coefficient distance, active sets and simultaneous signs. |
| dependency | [Ordinary elimination for strict blocks](Yin_C_F0417_v2.md#statement) | Common sites, spread and second-index estimates with general drift. |
| dependency | [The comparison with the free singular logs](Yin_C_F0418_v5.md#defect) | Positive-tail and bordered-minor comparison at small rank. |
| dependency | [Surface of evaluations](Yin_C_F0423_v1.md#curve) | Compactness over a regular compact set and specialization. |
| dependency | [Weak singular convergence](Yin_C_F0397_v1.md#weak) | Weak singular law for the full fixed-level block. |
| dependency | [Area estimate on the finite extension](Yin_C_F0423_v1.md#statement) | Uniform bound for maxima of algebraic minors. |
| dependency | [Signed first-index test](Yin_C_F0417_v2.md#signed) | Exclusion unless a signed form is compatible. |
| dependency | [Basis and square subsystem](Yin_C_F0421_v3.md#basis) | Single choice over the field and uniform bounds for small shifts. |
| dependency | [Area comparison in both parities](Yin_C_F0422_v2.md#statement) | Ratio through one order beyond the rank, both parities and the area estimate. |
| dependency | [Relative alignment for arbitrary drift](Yin_C_F0421_v3.md#statement) | Upper estimate on positive subevents and shared parameters. |
| dependency | [The common inverse comparison](Yin_C_F0421_v3.md#preparation) | Equation (5) for the two elimination choices. |
| dependency | [Two-level argument](Yin_C_F0418_v1.md#two) | Passage from differences of potentials to weak convergence. |
| dependency | [Input noise argument](Yin_C_F0418_v5.md#noise) | Preservation of the array conditions and exact-event approximation. |
| dependency | [Centered kernel](Yin_C_F0393_v1.md#kernel) | Bounded continuity into disk norms. |
| dependency | [Constant comparison](Yin_C_F0418_v4.md#limits) | Equivalence of ordinary potential and scalar modes. |
| review | [Independent review](../audits/reviews/Yin_R_F0422_v6.md#finding) | Weak probability and mean assertions for the stated exact and perturbed laws, including centered potentials. The conditional result requires a positive lower bound on success probability. |
