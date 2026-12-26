---
author: Yin
---

# Planar convergence with an unrestricted diagonal on a skew rank-one letter

<a id="statement"></a>
## A defect on every site of one channel

Use [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) with (L-off), (D-trunc) and any coupling across sizes.
Take a [strictly expanding block](Yin_C_F0424_v1.md#statement) of channel order \(q\) over the fixed algebraic extension of \(\mathbb C(z)\),
\[
                 M=I_n\otimes A_0+\sum_j W_j\otimes A_j,\qquad
                                 A_d=e_1e_1^{\mathsf T}.
\]
Suppose the strict upper entries in color \(d\) are purely imaginary, after a prescribed deterministic diagonal unitary conjugation common to all the arrays at each size if needed.
Work in that gauge.
Almost surely on the sizes where \(M\) is invertible over the field and
\[
           M+M^{\mathsf T}=2\Delta\otimes e_1 e_1^{\mathsf T},
                           \qquad \Delta\text{ diagonal},               \tag{1}
\]
there are real scalars \(c_n\) common to all disks and sheets such that
\[
        n^{-1}\log|\det M|-c_n\ \longrightarrow\ q\,l(M(s))              \tag{2}
\]
in every finite local \(L^v,\ v\ge1\), in planar area with maximum absolute error over the sheets.
Use normalized channel trace for the free log determinant and free standard semicirculars \(s\).
Condition (1) is tested over the field on the actual inputs, and \(\Delta\) may have rank \(n\).
In particular its entries may have arbitrarily different magnitudes.
They are determined by the diagonal inputs and the coefficients.

This extends the [sublinear rank result](Yin_C_F0546_v1.md#statement) in this direction.
It gives no conclusion about eventual invertibility or a prescribed point.
Equation (2) also applies after fixed invertible algebraic left and right channel changes that put a block in the indicated form, with the original free log determinant for the original block.
Indeed the normalized finite log determinant and \(q\) times the normalized free log determinant change by exactly the same log moduli of the channel determinants, by [multiplicativity](Yin_C_F0394_v1.md#proof).

<a id="products"></a>
## Consequences for matrix polynomials and rational products

In the [marked word test](Yin_C_F0512_v1.md#statement), use a prescribed deterministic common diagonal unitary gauge in which the inputs have the required signs almost surely.
For **one specified marked letter** require its negative sign only on the off-diagonal part.
Its diagonal is allowed to be any diagonal in the original array model satisfying (D-trunc).
Keep the other letters unchanged, as well as both coefficient tests.
Then (3) and the projective and exact conclusions of the marked word test still hold on the indicated invertible sizes.
The same is true if the existence of the simultaneous gauge with this exception is only assumed almost surely at each size.

In particular take the [polynomial and finite Hankel rank products](Yin_C_F0513_v1.md#statement)
\[
                 X Q,\qquad X=\sum_j d_j d_j^{\mathsf T} x_j,
       \qquad Q_{w^R}^{\mathsf T}=-\sigma_w Q_w
\]
with the disjoint letter lists there.
The diagonal of one specified \(x_j\) is now unrestricted subject to (D-trunc), with all other sign conditions as there.
All weak, centered and stated additional moment conclusions there hold, including the projective and signed Gaussian noise prescriptions for the rational product.
In the noise prescription keep zero added diagonal on the modified negative letter.
Thus, for example, the scalar products
\[
             x y,\qquad x(y_1 y_2-y_2 y_1),\qquad x y(1-y^2)^{-1}
\]
permit any such diagonal on \(x\), imaginary strict uppers of \(x\), a purely imaginary skew \(y\) or real symmetric \(y_1,y_2\), respectively.
For the rational expression the exact assertion is on the sizes where the denominator is invertible.
These are conclusions on the [original planar problem](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) and its [operator extension](../tasks/Yin_T_F0012_v4.md#axis-b-operators).

<a id="argument"></a>
## Freezing the unmarked colors

We prove a relative lower bound for the quadratic in the [first pivot test](Yin_C_F0546_v1.md#first).
It will replace the small-rank premise in that part of the proof.
We first describe the bound at one regular evaluation, then the simultaneous choices of tolerances and sites.

Let \(X=W_d^\circ\) be the zero-diagonal part.
Group the first coordinates together.
On (1) we have
\[
      M=\begin{pmatrix}X+K+\Delta&B\\-B^{\mathsf T}&H\end{pmatrix},
                   \quad K^{\mathsf T}=-K,\qquad H^{\mathsf T}=-H .     \tag{3}
\]
All blocks other than \(X\) on the right are specified without its entries.
In particular (1) need not be imposed by conditioning the law of \(X\).
When (1) does not hold, the test below can be discarded using the other data, since \(X\) is skew.
For \(q=1\) use the empty auxiliary blocks.

We need a bound on the number of small singular values of \(H\).
The auxiliary pencil has no shrunk subspace.
Indeed any nonzero subspace of its \(q-1\) input coordinates is proper in the full block.
The image span gains at least one dimension and deleting the first output coordinate can lose at most one.
The marked coefficient vanishes on the subspace.
By [free affine finiteness](Yin_C_F0385_v17.md#statement) the free auxiliary operator has no kernel.
The [weak singular laws](Yin_C_F0397_v1.md#weak) therefore imply that, for every fixed small \(\xi>0\), there is a fixed \(\lambda>0\) such that eventually fewer than \(\xi n\) singular values of \(H\) are below \(\lambda\), almost surely at this evaluation.
We can also bound the upper singular counts of \(K,B,\Delta\) above a sufficiently large constant by \(\xi n\) each.
For this use the same laws for the individual inputs, including their zero-diagonal versions, and the rank and norm decomposition for the diagonals by independent bounded concentration under (D-trunc).
A rectangular block is a compression of a sum of the input matrices with fixed channel factors.
These tests can be specified from the unmarked data and all diagonals.

Take a truncated inverse \(J\) of \(H\) retaining the singular values at least \(\lambda\).
It is skew, has norm at most \(1/\lambda\) and \(I-JH\) has rank at most \(\xi n\).
For instance \(J=f(H^*H)H^*\) with \(f(t)=\mathbf1_{t\ge\lambda^2}/t\) and \(f(0)=0\).
Transposition gives \(-H^*f(HH^*)=-J\) by skewness and singular value decomposition.
Thus \(K+B J B^{\mathsf T}\) is skew.
Outside an additive matrix of rank at most \(3\xi n\) it has bounded norm by substituting the bounded parts of \(K,B,B^{\mathsf T}\) in turn.
Use one such bounded part \(C\) of the entire sum, the same for the two equations.
No skewness of this chosen part is necessary.
Clip the diagonal \(\Delta\) by zeroing entries above the chosen large bound in modulus, giving \(\Delta_0\).
Define the two bounded matrices
\[
                       C_1=C+\Delta_0,\qquad C_2=C-\Delta_0 .           \tag{4}
\]

Now use any \(T\) of size at most \(\theta n\), \(O=T^c\), and any bounded set of source sites \(J_0\).
Write
\[
           L=M_{O,O}-K_0,\qquad
           \operatorname{ran}K_0,\operatorname{ran}K_0^*
                            \subseteq\mathcal J\otimes\mathbb C^q,
                  \qquad \mathcal J=\sum_j \operatorname{ran}W_{j,O,T}.
\]
Extend a solution \(v\) with \(Lv\) supported on \(J_0\) by zero to the full sites.
Then \(Mv\) belongs to the channel extension of a site space of dimension \(O_g(|T|+|J_0|)\) known on exposing the inputs at \(T\).
Take the axes of \(T\cup J_0\) together with all columns of the arrays on \(T\) and their conjugates.
The same space works for the negative transpose and a transposed solution.

Write \(v=(f,h)\) in (3) and \(Mv=(r_1,r_2)\).
The bottom equation gives
\[
          h=J B^{\mathsf T} f+Jr_2+(I-JH)h .
\]
Thus \((X+C_1)f\) lies in a fixed output space \(\mathcal S\) of dimension at most
\[
                       C_{q,g}(|T|+|J_0|+\xi n) .                      \tag{5}
\]
Indeed use the first output space above, the images under \(BJ\) of the auxiliary output space, the range of \(B(I-JH)\), and the ranges of the two discarded matrices in (4).
For \(-M^{\mathsf T}\) only the sign of \(\Delta\) in (3) changes.
Enlarging the same space by the discarded ranges if needed, the first channels of transposed solutions therefore satisfy the second equation of the [joint observation theorem](Yin_C_F0547_v1.md#statement) using \(C_2\).
In both equations the noise is exactly \(X\).
All spaces used here for prescribed \(T,J_0\) use only independent data and edges of \(X\) meeting \(T\).
This does not require the correction \(K_0\) itself to be independent of \(X\).

<a id="relative"></a>
## The relative lower bound on each disk

Fix a small fraction \(\eta>0\).
Use the joint observation theorem at \(h=4,D=2\), with a list large enough for all \(T,J_0\), for example at exponent 4.
Choose \(\xi,\theta\) sufficiently small compared with \(\eta\) and the allowance \(\delta\) of that theorem so (5) fits, with \(\xi<\eta/4\).
The allowance precedes the choice of the matrix norm bound in (4).
Use the same fixed coefficient basis for the diagonal of \(\Delta\) at all levels, writing
\[
            \Delta_{ii}=\sum_\nu b_\nu d_{\nu i},\quad
            r_i=\max_\nu |d_{\nu i}|,\qquad
            \epsilon=\text{the }(\lfloor 4\eta n\rfloor+1)
                              \text{-st largest }r_i .
\]
The numbers \(d_{\nu i}\) here denote coefficient coordinates, unrelated to mark increments.
If all diagonal entries vanish use zero coordinates.
Use any fixed basis of the span of the channel coefficient entries over \(\mathbb C\), as in the [numerical preparation](Yin_C_F0545_v1.md#statement).

On every compact regular patch, outside a set of area \(o(1)\), at most \(\eta n\) sites have
\[
                          |\Delta_{ii}|<e^{-b^2}r_i,\qquad b=\log n .
\]
Indeed normalized nonzero coefficient vectors form a compact sphere in maximum norm.
The area of the small-value set tends uniformly to zero as the threshold decreases, by compactness, continuity on the patch and the zero set of a nonzero analytic function on each sheet.
Nonzero field elements remain nonzero as germs by the [field realization](Yin_C_F0423_v1.md#curve).
Average over the sites and use Markov.
It follows, also allowing the clipped sites, that on the stated tests
\[
      s_{\lfloor\eta n\rfloor+1}^\downarrow(C_2-C_1)
                                             \ge 2e^{-b^2}\epsilon .   \tag{6}
\]
For \(\epsilon=0\) the bound is vacuous.

At the base of the [central cube for a failed disk](Yin_C_F0546_v1.md#first) take any positive axis \(p\).
Use the two columns \(x^0,x^p\) of the normalized ordinary pivot and the columns \((y')^0,(y')^p\) for the transpose in the notation there.
Use \(F,G\) for their respective first-channel matrices extended by zero.
Each original pair solves the corresponding equation off the bounded source set consisting of the pivot site and the changed leaves.
These sites belong to \(V_0\) in the [ordinary tests](Yin_C_F0523_v1.md#statement).
At the specified point the full columns have minimum stretch at least \(1/(3\sqrt2 n^5)\).
For a combination with coefficients \(a,b'\) the central coordinate is \(a\).
The residual off the central coordinate on the changed leaves is \(b'\) times a force of norm at least \(1/(3n)\), so (1) of the ordinary tests gives the other bound \(|b'|/(3n^5)\).
Apply the same reasoning to the transpose.

The [ordinary visibility estimate](Yin_C_F0502_v1.md#statement) for their two-dimensional spans at fraction \(1/10\) shows that the two first-channel pairs after any erasure of at most \(\eta n\) sites have minimum stretch at least \(e^{-b^3}/(3\sqrt2 n^5)\), for \(\eta<1/10\).
The residual is exactly zero off the sources even after orthonormalization.
By (6) and [the proportionality consequence (5)](Yin_C_F0547_v1.md#wedge), if \(\epsilon>0\), on all but fewer than \(2\eta n\) sites
\[
             |F_{i1}G_{i2}-F_{i2}G_{i1}|
                                           \ge \epsilon e^{-o(n)} .     \tag{7}
\]
In fact one can use \(e^{-4b^3}\) for the factor at all sufficiently large sizes with the fixed tests.
If \(2\eta n\) sites violated this, (5) there would give a bound strictly smaller than (6).
We will take a union over only the fixed 100 positive axes, and use (7) only for the actual base chosen in the conditional experiment.
Its independence from the tested pairs is unnecessary since the observation theorem is simultaneous.

<a id="sites"></a>
## Fitting the erasure into the site preparation

We explain the order of choices to avoid a dependence of the initial sites on the ordinary marks or a dimensional loss larger than the rank threshold.
The objective is to use the [enlarged ordinary estimates](Yin_C_F0545_v1.md#sites) with
\[
      P=\{\text{the first }\lfloor 4\eta n\rfloor
                \text{ sites in decreasing order of }r_i\},\qquad
      \mathcal D=\mathcal J+\overline{\mathcal J}+\pi_O\mathbb C^P .
\]
Use fixed tie choices.
The set \(P\) is known from the diagonal data alone.
On (1), with \(\Pi=\pi_{\mathcal D^\perp}\otimes I_q\),
\[
                         \|\Pi(L+L^{\mathsf T})\|\le C\epsilon          \tag{8}
\]
on the compact chart for every such correction, by the coefficient bound outside \(P\).
The marked color already has exactly skew increments, so no thinning or threshold test on its marks is needed.
In the [candidate representation](Yin_C_F0441_v1.md#statement) on this color both candidates have purely imaginary values almost surely since each is used with positive conditional probability.

Use a shrinking first fraction \(\sigma\) in the [ordinary schedule](Yin_C_F0502_v1.md#ordinary).
For each fixed \(\sigma\) take \(\eta\) sufficiently small first, tending to zero, then the joint observation parameters and \(\xi\), then the second fraction \(\theta_0\) in that schedule sufficiently small that \(2\theta_0\le\theta\) from (5).
In particular \(|T|\le2\lfloor\theta_0 n\rfloor\) on the site tests, whereas \(|P|\) may be much larger.
Start the construction of \(T\) only with the ordinary initial sites, including the large diagonals.
Use the [enlarged exterior proof](Yin_C_F0419_v1.md#exterior) for the identity multiplier, zero independent translation space and the above coordinate translations on \(P\).
It works in this order of choices.
Indeed in its first range the coordinate translations are ignored until the final count of detected rows, where a fraction at most \(4\eta\) of all rows is lost.
The detected fraction is at least a fixed positive multiple of \(\sigma\), independent of the smaller support fraction \(\theta_0\).
In the second range the detected fraction is bounded below by an absolute positive constant for the given number of colors.
Thus taking \(\eta\) small in terms of \(\sigma\) suffices for both.
Neither range requires \(|P|\le\theta_0 n\).
The copied-row tests and leakage bounds have the same exponential room as in the enlarged ordinary estimates.
Take the resulting schedule with \(\sigma,\eta,\theta_0\) decreasing sufficiently slowly.
Since \(|P|=o(n)\), the [polynomial site proof with this enlargement](Yin_C_F0545_v1.md#visibility) applies, including its ordinary recurrence and its simultaneous area conclusion.
The original force, recovery and singular tail estimates retain their original hypotheses.

Here are details on the simultaneous probability and area requirements for this schedule.
For fixed \(\eta,\xi,\theta\) at almost every regular point the singular count tests for (3) and (4) work almost surely eventually for some positive integer bound on the matrix norms and the inverse cutoff reciprocal.
We can use a countable list of cutoffs tending to zero and norm bounds tending to infinity.
Apply the joint observation theorem for each fixed choice with its own constants on the frozen data, discarding entries where the dimension or boundedness tests fail.
Its exponential probability of failure is summable.
The Gaussian and row constants used in (7) need not be uniform in the cutoff, since the conclusion with factor \(e^{-4b^3}\) eventually holds for every fixed choice satisfying the tests.
For example at each level use the first successful dimensional and norm cutoff in the list, ignoring the joint test in making that choice and testing its conclusion separately.
It is eventually within a fixed finite prefix at that point.
The sitewise coefficient small-value count also holds off vanishing area, uniformly in the samples.
All tests are Borel by ranks, finitely many sets and the finite-dimensional tests in the joint theorem.
By Fubini and dominated convergence on each bounded patch the other failure areas tend to zero almost surely at each fixed stage, allowing the pointwise almost-sure bounds just described.
We use here tests for all \(T\) below the size allowance and all sources of the fixed bound, independently of any actual choice of \(T\).
The source bound can also increase by countable stages.

For a given coupling take the deterministic stage endpoints sufficiently late to have these vanishing errors along the schedule.
Explicitly require that the probability of exceeding the stage area tolerance anywhere on the subsequent tail at that fixed stage is below \(2^{-j}\) at stage \(j\), using a finite exhaustion of the patches in each step.
The deterministic small-value estimate is included by increasing the endpoints.
Also meet the size and summability requirements of the ordinary schedule and let the number of source sites allowed increase sufficiently slowly.
Thus almost surely the joint test with the stated factor holds off vanishing area, and the original ordinary and enlarged tests hold as before.
This argument uses no restriction on the coupling.
It selects only deterministic specifications before each single-size proof and does not condition the marks on any of the area conclusions.

<a id="thresholds"></a>
## Recovering at the larger of the two first scales

Use the [initial grid and projection](Yin_C_F0546_v1.md#argument) and the [pivot data and rank-two estimate](Yin_C_F0546_v1.md#pivots) there with (8).
Return to the notation of that argument, in particular \(B=L^{-1}\), \(t=v_1-v_0,\ u=(v_2-v_1)^+\), \(b=\log n\), and the disk gap \(t\ge2u+100\alpha n\) for a fixed \(\alpha>0\).
Use \(d_*\) for the skew adjugate height there,
\[
           a_*=\log^+(\epsilon e^t),\qquad h_*=\max(d_*,a_*) .
\]
The right sides of (8) and the mark bounds are at least as strong as the required bounds in (4) and (13) there, using zero for the deterministic mark error.
The small cofactor and singular gap arguments have no dependence on the particular transpose error.
For the leading lines we now seek projection accuracy \(e^{-m_1+2\alpha n}\) at the following height.
\[
 m_1=
 \begin{cases}
     \min(t/2,d_*), & d_*\ge\max(u,a_*)+10\alpha n,\\
     \min(t/2,a_*), & d_*<\max(u,a_*)+10\alpha n,\quad a_*\ge u+10\alpha n,\\
     u,             & \text{otherwise}.
 \end{cases}                                                          \tag{9}
\]
In the last case the initial projections suffice at the final comparison points.
In this case do not impose a new disk test on the leading vectors.
In every case \(m_1\ge u\), and if \(m_1<t/2\) then
\[
                               h_*\le m_1+20\alpha n .                 \tag{10}
\]

In the first case of (9) the [first pivot proof](Yin_C_F0546_v1.md#first) applies directly.
In the second case require the joint test above at \(z_*\) in the failing event.
This still gives an event of the original data before the mark selection.
Apply the [conditional experiment](Yin_C_F0546_v1.md#selection) separately for each failure case, using the same fixed cuts, 100 axes and source bounds.
The determinant heights, \(m_1\) and the tests may vary with the member.
The selection by a minimal \(t\) corner and all the cofactor bounds are unchanged.
In particular the two pairs used in (7) are present at that base for each positive axis.
Since \(a_*>0\) in the second case, (7) gives
\[
                  |x_i^0(y')_i^p-(y')_i^0 x_i^p|
                           \ge e^{-t+a_*-o(n)}\ge e^{-t+m_1-o(n)}
\]
at all but \(o(n)\) sites, simultaneously over the axes.
This replaces (16) there.
The [matching proof](Yin_C_F0546_v1.md#matching) uses this last bound, \(m_1\le t/2\), the gap and the ordering by \(t\), and no further comparison of \(d_*\) to the defect.
In detail the two matched linear forms differ by at most \(e^{o(n)}\sqrt{e^{-t}D_*}\) for the common absolute cofactor \(D_*\) used there.
Above \(D_*=e^{-t+2m_1-\alpha n/2}\) division by \(D_*\) gives the needed gain.
Below it the displayed wedge dominates that matching error by an exponential factor, so the two restricted product identities give \(e^{-m_1+o(n)}\).
The same annulus transfer and wedge recovery prove the first disk improvement with this \(m_1\).
The probability bounds thus apply also in the second case of (9).

If \(m_1=t/2\) the projected inverse norm is already at most \(e^{4\alpha n+o(n)}\) by the two-sided projection on the first term and the remaining inverse bound.
Otherwise use the symmetric height \(s_*\) of (8) in the pivot data for a passing pivot.
Replace condition (11) and the target of that proof by
\[
                       s_*>2m_1+80\alpha n,\qquad m_2=s_*/2.           \tag{11}
\]
When (11) holds, \(s_*\le t\), (10) and \(m_1\ge u\) give
\[
    s_*-h_*>m_2+20\alpha n,\quad t-h_*>m_2+20\alpha n,\quad
                                u+h_*<t-60\alpha n .                  \tag{12}
\]
For clarity, the previous sufficient inequality \(t>2u+a_*+40\alpha n\) need not follow here.
The [pivot transport proof](Yin_C_F0546_v1.md#second) uses only \(u+d_*<t\) and \(u+a_*<t\) for its mixed error terms, both true by (12).
In fact the mark error vanishes exactly.
Hence (22) there bounds the transported pairing by \(e^{-t+h_*+o(n)}\) with the same score \(t-d_*\).
Upon scaling the symmetric column its wedge has modulus at most \(e^{-s_*+h_*+o(n)}\).
The enlarged residual after scaling is bounded by \(e^{-s_*+a_*+o(n)}\) by (8).
Both bounds are better than \(e^{-m_2+\alpha n}\) by (12).
The difference between the two normalized first columns costs \(e^{-t+d_*+o(n)}\), also sufficient.
Thus the [second recovery](Yin_C_F0546_v1.md#second-recovery) with the same area convention proves the projection improvement \(e^{-m_2+2\alpha n}\) under (11).

If (11) is absent, use \(m=m_1\), so \(s_*-2m\le80\alpha n\).
Otherwise use \(m=m_2\), so \(s_*-2m=0\).
In both cases \(d_*-m\le20\alpha n\).
The two terms of the rank-two bound (9) of the pivot data therefore cost at most \(84\alpha n+o(n)\) in logarithms, including the slack on the projected vectors.
On disks without the initial gap use the previous \(200\alpha n+o(n)\) bound.
The [area and principal change argument](Yin_C_F0546_v1.md#finish) now gives ordinary complementary projections removing \(o(n)\) dimensions such that
\[
               n^{-1}\log K_*\big(P_1(M^{-1})_{O,O}P_1^{\mathsf T}\big)
                                                    \longrightarrow0
\]
in area on bounded disks with all sheets, where \(P_1\) denotes these projections.
Indeed the new single-point tests cost vanishing area, the two first cases and the second recovery cost only finitely many summable failure bounds, and one takes \(\alpha\) and the dimension and area budgets to zero as there.
The auxiliary change approximates both the inverse block and its second exterior power to bounded error.
The [rank-two comparison](Yin_C_F0544_v1.md#brown) and the same centered exponential bound then give (2).

<a id="application"></a>
## Marked traces and signed products

First obtain a deterministic simultaneous gauge, if needed, by the [independence and triangle argument](Yin_C_F0513_v1.md#noise).
It concerns only strict uppers.
The required exact diagonals on the other letters are unchanged by site phases, and the specified diagonal places no restriction on the gauge.

Use the [monic decomposition](Yin_C_F0512_v1.md#extension) of the word test.
Blocks with no marked coefficient still have the [level-independent comparison](Yin_C_F0512_v1.md#constant).
Each other block has the [alternating form](Yin_C_F0512_v1.md#form) from the coefficient identities.
In that form the drift is skew and each coefficient has transpose equal to itself times the negative of its input sign.
If the specified coefficient vanishes, use the [exact skew comparison](Yin_C_F0511_v1.md#statement) as in the word test.
Otherwise that coefficient is symmetric of rank one.
By taking a nonzero diagonal pivot write it as \(a u u^{\mathsf T}\) over the field with \(a\ne0\).
A congruence carrying \(u\) by its transposed change to \(e_1\), followed by multiplication of the whole pencil by \(1/a\), normalizes the coefficient and preserves the signs.
Now (1) holds with \(\Delta\) exactly the diagonal of the specified input.
Use (2) and undo the channel changes.
The [affine comparison](Yin_C_F0510_v1.md#statement) proves the stated word criterion consequences.

The [product trace calculation](Yin_C_F0513_v1.md#trace) uses no actual sign equality of random matrices until applying the word test, so the new version gives the polynomial and rational conclusions there.
The centered kernel and polynomial power arguments there require only the same weak conclusion and their original additional integrability assumptions.
For the [noise and Taylor argument](Yin_C_F0513_v1.md#noise), the signed Gaussian strict uppers keep the off-diagonal signs and the same second moments after normalization.
The unrestricted diagonal is merely divided by \(\sqrt{1+t^2}\), preserving (D-trunc).
In the product realization the denominator uses only the \(y\)-letters, with density after noise on their signed spaces and nonzero determinant at zero.
It is therefore still invertible almost surely at each fixed positive scale.
The analytic projective approximation used there applies without any density on the modified diagonal.
This proves all asserted applications.

## Current assessment

[Selected decision](#decision-diagonal-reviewed)

## Assessment history

### Decision diagonal-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T04:41 |
| status | open |
| reason | The common scalar response uses the two frozen matrices differing only on the diagonal. Independent review is needed for the rank scale, two projection thresholds and applications. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [One defective channel](#statement) | All invertible field sizes with (1), deterministic gauges, simultaneous disk and sheet convergence. |
| argument | [Freezing](#argument) | Auxiliary singular counts, common frozen equation and dimension bounds. |
| support | [Products](#products) | Marked traces and polynomial and rational conclusions. |
| support | [Relative observation](#relative) | Recovery of the coefficient scale at the wedge on each axis. |
| support | [Site selection](#sites) | Sizes, common outputs, diagonal order statistics and almost-sure scheduling. |
| support | [Two gains](#thresholds) | New case split, relative matching, symmetric transport and area passage. |
| support | [Application](#application) | Channel changes, product signs and noise. |
| support | [Input model](../tasks/Yin_T_F0013_v2.md#input-model) | Independent triangular arrays, scaling and truncations. |
| support | [Planar question](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Almost-sure sufficiency in the original problem. |
| support | [Operator question](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Domains and realization. |
| dependency | [Strict expansion](Yin_C_F0424_v1.md#statement) | Image span after deleting one output. |
| dependency | [Multiplicativity](Yin_C_F0394_v1.md#proof) | Left and right channel changes. |
| dependency | [Free finiteness](Yin_C_F0385_v17.md#statement) | Auxiliary pencil with no shrunk space. |
| dependency | [Weak singular laws](Yin_C_F0397_v1.md#weak) | Auxiliary kernel and upper singular tails. |
| dependency | [Joint theorem](Yin_C_F0547_v1.md#statement) | Width four and degree two with frozen inputs and output spaces. |
| dependency | [Wedge](Yin_C_F0547_v1.md#wedge) | Error in terms of the singular value of the two-matrix difference. |
| dependency | [Field realization](Yin_C_F0423_v1.md#curve) | Nonzero germs on every regular sheet. |
| dependency | [Force test](Yin_C_F0523_v1.md#statement) | Sources on the pivot and changed leaves. |
| dependency | [Visibility](Yin_C_F0502_v1.md#statement) | Two-column spans and lower bounds after erasure. |
| dependency | [Schedule](Yin_C_F0502_v1.md#ordinary) | Choice of shrinking fractions. |
| dependency | [Extended exterior tests](Yin_C_F0419_v1.md#exterior) | Counting coordinate losses with separate fractions. |
| dependency | [Preparation](Yin_C_F0545_v1.md#statement) | Coefficient scale convention. |
| dependency | [Enlarged sites](Yin_C_F0545_v1.md#sites) | Summability, ordering and original correction ranges. |
| dependency | [Enlarged visibility](Yin_C_F0545_v1.md#visibility) | Common-direction residual tests. |
| dependency | [Marks](Yin_C_F0441_v1.md#statement) | Graph of the skew color. |
| dependency | [Grid](Yin_C_F0546_v1.md#argument) | Initial projections and non-gap estimates. |
| dependency | [Pivots](Yin_C_F0546_v1.md#pivots) | Heights and mixed determinant estimates. |
| dependency | [Conditional experiment](Yin_C_F0546_v1.md#selection) | Site tests and failure probabilities. |
| dependency | [First gain](Yin_C_F0546_v1.md#first) | Four columns, joint visibility and relative skew test. |
| dependency | [Matching](Yin_C_F0546_v1.md#matching) | Ordered tests with the modified wedge threshold. |
| dependency | [Transport](Yin_C_F0546_v1.md#second) | Pivot change and mixed costs. |
| dependency | [Second gain](Yin_C_F0546_v1.md#second-recovery) | Enlarged residual and area convention. |
| dependency | [Conclusion](Yin_C_F0546_v1.md#finish) | From single points to disks and the original inverse, all local norms. |
| dependency | [Rank-two comparison](Yin_C_F0544_v1.md#brown) | Replacing the leading inverse logarithm. |
| dependency | [Exact skew](Yin_C_F0511_v1.md#statement) | Marked blocks without the specified coefficient. |
| dependency | [Word criterion](Yin_C_F0512_v1.md#statement) | Scope, both word tests and realization. |
| dependency | [Monic flags](Yin_C_F0512_v1.md#extension) | Extension of finite words and block ranks. |
| dependency | [Alternating form](Yin_C_F0512_v1.md#form) | Skew normalization. |
| dependency | [Unmarked blocks](Yin_C_F0512_v1.md#constant) | Level-independent contributions. |
| dependency | [Affine criterion](Yin_C_F0510_v1.md#statement) | Adding blocks, projective and exact conclusions. |
| dependency | [Product families](Yin_C_F0513_v1.md#statement) | Precise product, moment and rational scopes. |
| dependency | [Product traces](Yin_C_F0513_v1.md#trace) | Word identities, potential and moment transfer. |
| dependency | [Gauges and noise](Yin_C_F0513_v1.md#noise) | Deterministic off-diagonal phases, denominator and Taylor approximation. |

### Decision diagonal-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T04:47 |
| status | proved |
| reason | The independent review verifies the two scalar equations with the same noise, the wedge bound at the diagonal scale, the two revised projection estimates and the product applications. No restriction on the rank of the diagonal in (1) is required. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [One defective channel](#statement) | All invertible field sizes with (1), deterministic gauges, simultaneous disk and sheet convergence. |
| argument | [Freezing](#argument) | Auxiliary singular counts, common frozen equation and dimension bounds. |
| support | [Products](#products) | Marked traces and polynomial and rational conclusions. |
| support | [Relative observation](#relative) | Recovery of the coefficient scale at the wedge on each axis. |
| support | [Site selection](#sites) | Sizes, common outputs, diagonal order statistics and almost-sure scheduling. |
| support | [Two gains](#thresholds) | New case split, relative matching, symmetric transport and area passage. |
| support | [Application](#application) | Channel changes, product signs and noise. |
| support | [Input model](../tasks/Yin_T_F0013_v2.md#input-model) | Independent triangular arrays, scaling and truncations. |
| support | [Planar question](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Almost-sure sufficiency in the original problem. |
| support | [Operator question](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Domains and realization. |
| dependency | [Strict expansion](Yin_C_F0424_v1.md#statement) | Image span after deleting one output. |
| dependency | [Multiplicativity](Yin_C_F0394_v1.md#proof) | Left and right channel changes. |
| dependency | [Free finiteness](Yin_C_F0385_v17.md#statement) | Auxiliary pencil with no shrunk space. |
| dependency | [Weak singular laws](Yin_C_F0397_v1.md#weak) | Auxiliary kernel and upper singular tails. |
| dependency | [Joint theorem](Yin_C_F0547_v1.md#statement) | Width four and degree two with frozen inputs and output spaces. |
| dependency | [Wedge](Yin_C_F0547_v1.md#wedge) | Error in terms of the singular value of the two-matrix difference. |
| dependency | [Field realization](Yin_C_F0423_v1.md#curve) | Nonzero germs on every regular sheet. |
| dependency | [Force test](Yin_C_F0523_v1.md#statement) | Sources on the pivot and changed leaves. |
| dependency | [Visibility](Yin_C_F0502_v1.md#statement) | Two-column spans and lower bounds after erasure. |
| dependency | [Schedule](Yin_C_F0502_v1.md#ordinary) | Choice of shrinking fractions. |
| dependency | [Extended exterior tests](Yin_C_F0419_v1.md#exterior) | Counting coordinate losses with separate fractions. |
| dependency | [Preparation](Yin_C_F0545_v1.md#statement) | Coefficient scale convention. |
| dependency | [Enlarged sites](Yin_C_F0545_v1.md#sites) | Summability, ordering and original correction ranges. |
| dependency | [Enlarged visibility](Yin_C_F0545_v1.md#visibility) | Common-direction residual tests. |
| dependency | [Marks](Yin_C_F0441_v1.md#statement) | Graph of the skew color. |
| dependency | [Grid](Yin_C_F0546_v1.md#argument) | Initial projections and non-gap estimates. |
| dependency | [Pivots](Yin_C_F0546_v1.md#pivots) | Heights and mixed determinant estimates. |
| dependency | [Conditional experiment](Yin_C_F0546_v1.md#selection) | Site tests and failure probabilities. |
| dependency | [First gain](Yin_C_F0546_v1.md#first) | Four columns, joint visibility and relative skew test. |
| dependency | [Matching](Yin_C_F0546_v1.md#matching) | Ordered tests with the modified wedge threshold. |
| dependency | [Transport](Yin_C_F0546_v1.md#second) | Pivot change and mixed costs. |
| dependency | [Second gain](Yin_C_F0546_v1.md#second-recovery) | Enlarged residual and area convention. |
| dependency | [Conclusion](Yin_C_F0546_v1.md#finish) | From single points to disks and the original inverse, all local norms. |
| dependency | [Rank-two comparison](Yin_C_F0544_v1.md#brown) | Replacing the leading inverse logarithm. |
| dependency | [Exact skew](Yin_C_F0511_v1.md#statement) | Marked blocks without the specified coefficient. |
| dependency | [Word criterion](Yin_C_F0512_v1.md#statement) | Scope, both word tests and realization. |
| dependency | [Monic flags](Yin_C_F0512_v1.md#extension) | Extension of finite words and block ranks. |
| dependency | [Alternating form](Yin_C_F0512_v1.md#form) | Skew normalization. |
| dependency | [Unmarked blocks](Yin_C_F0512_v1.md#constant) | Level-independent contributions. |
| dependency | [Affine criterion](Yin_C_F0510_v1.md#statement) | Adding blocks, projective and exact conclusions. |
| dependency | [Product families](Yin_C_F0513_v1.md#statement) | Precise product, moment and rational scopes. |
| dependency | [Product traces](Yin_C_F0513_v1.md#trace) | Word identities, potential and moment transfer. |
| dependency | [Gauges and noise](Yin_C_F0513_v1.md#noise) | Deterministic off-diagonal phases, denominator and Taylor approximation. |
| review | [Independent review](../audits/reviews/Yin_R_F0551_v1.md#finding) | Independent review of planar comparison with a diagonal in one skew channel and the signed product consequences. |
