---
author: Yin
---

# A logarithmic expected number of dispersed entries in an affine pencil

<a id="statement"></a>
## An assumption on the original marginal laws

Use the [independent Hermitian arrays, ordinary sites and strict tuple](Yin_C_F0502_v1.md#statement) of order \(q\), with (L-off), (D-trunc) and arbitrary cross-size coupling.
Use \(M\) for the full pencil, \(L=M_{O,O}-K\) with the same restrictions there on the correction, its ranges and revealed data for the tail estimate.
Write \(b=\log n,\ h=\lceil400q^2 b\rceil\).
Use regular evaluations off a fixed finite set.
Take any \(0<c<1/2,\ 0<\epsilon\le1\).
There is \(C_0=C_0(q,c,\epsilon)\) with the following property.

At each sufficiently large size, in one active color suppose at least \(c n^2\) deterministic strict-upper positions have normalized entry laws of the form
\[
                    p_n \nu_{il}+(1-p_n)\lambda_{il},\qquad
                    C_0 b/n^2\le p_n\le1 .                            \tag{1}
\]
The color can vary with size.
Require each \(\nu_{il}\) to satisfy the [two-coordinate value test (1)](Yin_C_F0528_v1.md#statement) at degree \(2q\) with \(a_n\ge0\) and exponent \(\epsilon\).
There is no test on \(\lambda_{il}\) beyond the original hypotheses on the mixed laws.
Larger weights can be reduced by thinning.

Almost surely eventually, on each fixed compact set of regular evaluations except on a set of base area tending to zero, on all sheets,
\[
                           \sum_{j=1}^h\log^- s_j(L)
                                      \le C(b^7+b a_n)                 \tag{2}
\]
in increasing singular order, with \(\log^-0=+\infty\).
It holds also at one fixed regular point with no area loss, including the numerical case with the level unused.
These conclusions concern the original entries.

For the full strict matrix use the [exposed test \(B_T\), column and row matrices \(C_T,R_T\)](Yin_C_F0516_v1.md#statement).
Almost surely eventually, invertibility over the field is equivalent to \(B_T>0\) over the field, or equivalently full ranks of \(C_T,R_T\).
If \(a_n=o(n/b)\), almost surely on the invertible sizes,
\[
                      \frac1n\log\frac{|\det M|}{B_T}
                                     \longrightarrow q\,l(M(s)) .      \tag{3}
\]
Here \(s\) denotes free standard semicirculars, \(l\) uses the normalized channel trace, and convergence is in every finite local \(L^v\), \(1\le v<\infty\), of the maximum error over sheets.
For numerical tuples use ordinary convergence.
Under the additional numerical diagonal condition (5) of the exposed test its equivalence with the two volume tests (6) there holds as well, with the same scope on subsequences.
These give [fixed determinant criteria](../tasks/Yin_T_F0013_v2.md#strengthened-conclusions).
The earlier [direction test](Yin_C_F0515_v1.md#statement) permits other component laws and scales.
Here (1) allows only order \(\log n\) distinguished positions in expectation.

<a id="base"></a>
## Quantitative costs before drawing any replacement positions

Fix a compact chart and a deterministic point in it.
Use visibility for both orientations at fixed \(0<\eta<\min(c/200,1/20)\).
The hypotheses for random pair replacement, including the singular cutoff, hold on the original \(L\) with failure \(O(n^{-3})\) uniformly at this point.
We detail the probabilities in this use of the ordinary estimates.

* The [site schedule](Yin_C_F0502_v1.md#ordinary) has failure below every fixed inverse power eventually.
  The [tail proof](Yin_C_F0502_v1.md#tail) bounds the single-level failure by \(O(n^{-40})\) and gives \(\log^-s_{h+1}=O(b^2)\) there.
* The [frame visibility proof](Yin_C_F0502_v1.md#spread) uses the site schedule and partial recovery at a fixed fraction with zero observation space.
  In partial recovery, the [lift with omitted columns](Yin_C_F0495_v1.md#omissions) and [exterior estimate](Yin_C_F0495_v1.md#exterior) use exponentially small failures at fixed fractions.
  The required large-diagonal count follows with exponentially small failure at the fixed allowance by (D-trunc) and independent bounded concentration.
  The remaining norm test for the iteration holds if all zero-diagonal norms are at most \(n^2\), with failure \(O(n^{-3})\) since their expected squared Hilbert–Schmidt norms are \(n-1\).
  This also gives the required base value bound on every strict upper.

Thus these bounds hold without conditioning on any visibility or entry events.
Take the finite exclusions for the compact chart and for the norm lower bounds of all eligible active coefficients, using finitely many colors.

<a id="comparison"></a>
## Comparing the laws by the number of successful indicators

First reveal the diagonals, then entries meeting \(A\), then those meeting \(T\), in the ordinary site order.
The remaining pairs inside \(O\setminus A\) have the original independent laws and changing them leaves the ordinary sites and correction fixed.
Of the specified pairs take those inside this set, writing \(N_0\) for their number.
Outside the site size failure \(N_0\ge c n^2/2\) eventually.
Represent each of them with an independent Bernoulli indicator of mean \(p_n\), using \(\nu_{il}\) on success.
In the following modified experiment keep the revealed data unchanged.
For \(K_0=10^4 q^2,\ m=\lceil K_0 b\rceil\), choose a uniform set of \(m\) of these \(N_0\) positions independently of the remaining arrays.
At all chosen positions set the indicator to one and replace the entry afresh from its distinguished law with Hermitian reflection.
Use the original experiment on the site size failure.

The unmodified arrays before this replacement have precisely their original laws.
Apply the random pair result to those arrays on the successful base tests, with their allowed correction \(K\).
After replacement bound the joint event that \(L'\) violates (2), with a sufficiently large fixed \(C\), and that all interior strict uppers of the chosen input have modulus at most \(n^3\).
Its probability is at most
\[
                         O(n^{-3}+b n^{-1-\epsilon})                  \tag{4}
\]
in the modified experiment.
This estimate is unconditional in the revealed data, charging the base failures just once.

To return to the original experiment, condition on the revealed data on the site size success.
Write \(S\) for the number of successful indicators on the \(N_0\) positions.
The density of the modified experiment relative to the original on indicators and resulting entries is
\[
         D=\frac{\binom S m}{\binom{N_0}m\,p_n^m}
            =\prod_{j=0}^{m-1}\frac{S-j}{(N_0-j)p_n}
                           \quad(S\ge m),
\]
with \(D=0\) for \(S<m\).
For a fixed chosen set the density is its all-success indicator divided by \(p_n^m\), since the final conditional entries on it have just their original successful laws.
Averaging proves the formula, including \(p_n=1\).

Take \(0<\delta<1/8\) so small that \(8K_0\delta<\epsilon/4\).
Choose \(C_0\) sufficiently large that on the site size success
\[
           \lambda=N_0p_n\ge c C_0 b/2,\qquad
               m\le\delta\lambda,\qquad \delta^2\lambda/2\ge 5b
\]
for all large \(n\).
The binomial lower tail gives \(S\ge(1-\delta)\lambda\) except with conditional probability at most \(n^{-5}\) in the original law.
On this event
\[
                   D\ge(1-2\delta)^m\ge e^{-4\delta m}\ge n^{-\epsilon/4}.
\]
Consequently the original probability of a violation of (2) at the specified point is at most
\[
         O(n^{-3}+n^{-5})+
                  O\big(n^{\epsilon/4}(n^{-3}+b n^{-1-\epsilon})\big).
\]
Here the original cap failure is again bounded by the zero-diagonal second moment test.
The changed-law comparison is used only for the capped event.
These bounds sum over sizes at a fixed point, and after integration on a compact chart and Markov at area \(n^{-\epsilon/4}\) they are still summable.
Use all sheets and a countable compact exhaustion to obtain the assertion for arbitrary coupling.

<a id="full"></a>
## Passing to the full pencil

Use the [auxiliary principal change and prescribed-minor norm](Yin_C_F0516_v1.md#regularize).
Here are the substitutions for that proof.
On one regular chart of positive area take \(D_n=C(b^7+b a_n)\) with \(C\) sufficient for (2) there.
Make the same deterministic change \(M_{T,T}\mapsto M_{T,T}+\delta_n I\) as in that proof with this \(D_n\).
The two continuity requirements use no upper growth bound on \(D_n\).
At a numerical tuple use the corresponding fixed-point test.
Denote the changed full matrix by \(M'\).
The correction through the changed principal inverse, zero at singular evaluations, is fixed by the revealed data and has the required ranges.
Thus (2) holds for its ordinary complement.
Where the estimate holds and the principal block is invertible, \(M'\) is invertible and the ordinary inverse block has norm at most \(e^{D_n}\) on the chosen chart.
By (7) there the square root of the sum of all squared prescribed minors of \(M'\) is at most \(e^{qn(1+D_n)}|\det M'|\).
As in that argument this contradicts the chosen small-change bound (8) if \(M\) is singular over the field and \(B_T>0\).
A regular chart of positive area suffices since the discarded area tends to zero.
Necessity and the equivalence with the two ranks are deterministic parts of the exposed test.

On invertible sizes the ordinary block of the original inverse differs from the changed one by at most one in norm outside the stated shrinking area on each bounded disk.
By (2) the sum of the first \(h\) positive inverse logs of the changed block, in decreasing singular order, is at most \(C'(b^7+b a_n)\) on each regular compact off its small area exception.
Here \(C'\) can depend on the compact.
The original sum costs at most a further \(h\log 2\) by the singular value perturbation inequality.
If \(a_n=o(n/b)\), this is \(o(n)\) on every such compact.
The [comparison at cutoff \(h\)](Yin_C_F0516_v1.md#comparison) now gives (3) by the same proof, using convergence of this normalized sum in measure, its centered exponential estimates and the replacement of the prescribed minor by \(B_T\).
Finally the [deterministic volume bounds](Yin_C_F0516_v1.md#volumes) and the same positive log tails under the numerical diagonal condition give the stated equivalence.

## Current assessment

[Selected decision](#decision-count-reviewed)

## Assessment history

### Decision count-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-16T03:54 |
| status | open |
| reason | Forcing a logarithmic number of component indicators gives a comparison law with a controlled density on the typical count event. This transfers the joint singular loss estimate to the original mixed entries. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Logarithmic count](#statement) | Law hypotheses, summed ordinary loss, exposed determinant comparison and numerical version. |
| argument | [Base tests](#base) | Full proof beginning with fixed-level probability costs. |
| support | [Indicator law](#comparison) | Exposure order, resampling, density, constants and summability. |
| support | [Principal change](#full) | Transfer of the inverse sum, rank equivalence and volume tests. |
| dependency | [Independent Hermitian arrays, ordinary sites and strict tuple](Yin_C_F0502_v1.md#statement) | Model and ordinary estimates. |
| dependency | [Two-coordinate value test (1)](Yin_C_F0528_v1.md#statement) | Value condition, sampling and logarithmic loss. |
| dependency | [Exposed test \(B_T\), column and row matrices \(C_T,R_T\)](Yin_C_F0516_v1.md#statement) | Prescribed minors and rank equivalence. |
| support | [Fixed determinant criteria](../tasks/Yin_T_F0013_v2.md#strengthened-conclusions) | Numerical application. |
| support | [Direction test](Yin_C_F0515_v1.md#statement) | Comparison with the derivative hypothesis. |
| dependency | [Site schedule](Yin_C_F0502_v1.md#ordinary) | Site sizes and uniform costs. |
| dependency | [Tail proof](Yin_C_F0502_v1.md#tail) | Quantitative singular tail. |
| dependency | [Frame visibility proof](Yin_C_F0502_v1.md#spread) | Dependence of visibility on partial recovery. |
| dependency | [Lift with omitted columns](Yin_C_F0495_v1.md#omissions) | Failure rate for omission tests. |
| dependency | [Exterior estimate](Yin_C_F0495_v1.md#exterior) | Recovery costs, large-diagonal count and norm test. |
| dependency | [Auxiliary principal change and prescribed-minor norm](Yin_C_F0516_v1.md#regularize) | Perturbation and prescribed-minor identity. |
| dependency | [Comparison at cutoff \(h\)](Yin_C_F0516_v1.md#comparison) | Cutoff comparison and upgrade from area to disk norms. |
| dependency | [Deterministic volume bounds](Yin_C_F0516_v1.md#volumes) | Volume inequalities and numerical specialization. |

### Decision count-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-16T03:58 |
| status | proved |
| reason | The conditional indicator density transfers the capped failure bound with a summable cost. The review confirms the original inputs, the principal change and the numerical scope. The volume test characterizes the unadjusted numerical determinant limit under the same scale as (3) and the extra diagonal condition. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Logarithmic count](#statement) | Law hypotheses, summed ordinary loss, exposed determinant comparison and numerical version. |
| argument | [Base tests](#base) | Full proof beginning with fixed-level probability costs. |
| support | [Indicator law](#comparison) | Exposure order, resampling, density, constants and summability. |
| support | [Principal change](#full) | Transfer of the inverse sum, rank equivalence and volume tests. |
| dependency | [Independent Hermitian arrays, ordinary sites and strict tuple](Yin_C_F0502_v1.md#statement) | Model and ordinary estimates. |
| dependency | [Two-coordinate value test (1)](Yin_C_F0528_v1.md#statement) | Value condition, sampling and logarithmic loss. |
| dependency | [Exposed test \(B_T\), column and row matrices \(C_T,R_T\)](Yin_C_F0516_v1.md#statement) | Prescribed minors and rank equivalence. |
| support | [Fixed determinant criteria](../tasks/Yin_T_F0013_v2.md#strengthened-conclusions) | Numerical application. |
| support | [Direction test](Yin_C_F0515_v1.md#statement) | Comparison with the derivative hypothesis. |
| dependency | [Site schedule](Yin_C_F0502_v1.md#ordinary) | Site sizes and uniform costs. |
| dependency | [Tail proof](Yin_C_F0502_v1.md#tail) | Quantitative singular tail. |
| dependency | [Frame visibility proof](Yin_C_F0502_v1.md#spread) | Dependence of visibility on partial recovery. |
| dependency | [Lift with omitted columns](Yin_C_F0495_v1.md#omissions) | Failure rate for omission tests. |
| dependency | [Exterior estimate](Yin_C_F0495_v1.md#exterior) | Recovery costs, large-diagonal count and norm test. |
| dependency | [Auxiliary principal change and prescribed-minor norm](Yin_C_F0516_v1.md#regularize) | Perturbation and prescribed-minor identity. |
| dependency | [Comparison at cutoff \(h\)](Yin_C_F0516_v1.md#comparison) | Cutoff comparison and upgrade from area to disk norms. |
| dependency | [Deterministic volume bounds](Yin_C_F0516_v1.md#volumes) | Volume inequalities and numerical specialization. |
| review | [Independent review](../audits/reviews/Yin_R_F0533_v1.md#finding) | All probability estimates and strict limits, precise rank, volume and growth hypotheses, fixed numerical levels and area transfer. |
