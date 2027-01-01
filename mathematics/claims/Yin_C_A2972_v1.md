---
author: Yin
---

# Simultaneous log volumes for all binary tensor mixtures at infinite order

For Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions), I asked on 1 January 2027 UTC for a single comparison working at every choice of weights in [C2967](Yin_C_A2967_v1.md#a-bound-for-the-difference-after-subtraction).
The [multiplicative Horn theorem of Bercovici, Collins, Dykema and Li](../literature/pdf/BCDL15--arxiv-v1.pdf#page=15) gives the relative singular value list before the table or lattice condition is imposed.
It is enough to match this one list for all tensor orders at once.

## Statement

### Relative singular lists

Use the [finite table of C2966](Yin_C_A2966_v1.md#a-finite-table-and-the-order-seen-by-ordinary-matrices) and its [two regular and two ordinary matrices](Yin_C_A2966_v1.md#the-two-differences).
Write \(K_0'=K_n,\ K_1'=s^{-1}K_ns\) for the regular pair at an arbitrary fixed \(n\), with \(\kappa I\le K_i'\le R I\), \(\kappa>0\).
The regular trace \(\tau=\mathrm t/m\) and ordinary trace \(\tau_D=\operatorname{Tr}/D\) are probability traces.
Put \(v(C)=\tau(\log C)/2\), using \(v_D\) for ordinary matrices.
The regular join hypothesis is unnecessary here.
Use exact transport for the ordinary matrices \(A_0=A,\ A_1=L^*AL\), with \(L=\phi(s)\).

For an invertible operator \(T\) write \(\ell_T\) for the decreasing rearrangement of \(\log |T|\) on \((0,1)\) with the appropriate probability trace.
Compare
\[
           T=K_n^{1/2}sK_n^{-1/2},\qquad S=A^{1/2}L A^{-1/2}.
\]
Suppose \(q=\infty\) in C2966.
For every \(\eta>0\) and every prescribed integer \(N_0\ge2\) there is one dyadic orthogonal assignment with exact transport and only identity columns of admissible words such that
\[
 \begin{split}
      &\epsilon<\eta,\qquad
                  \max_{2\le N\le N_0}\mathcal I_N<\eta,\\
      &\|\ell_{A^{1/2}}-\ell_{K_n^{1/2}}\|_1<\eta,\qquad
                         \|\ell_S-\ell_T\|_1<\eta .                 \tag{1}
 \end{split}
\]
The two norms here are Lebesgue integrals.

### All binary tensor mixtures

For \(N\ge1\) and any probability distribution \(p\) on the binary strings of length \(N\), use the product trace and put
\[
 \begin{split}
       \mathcal B_N(C_0,C_1;p)&=
                  \sum_\omega p_\omega\bigotimes_{i=1}^N C_{\omega_i},\\
       b_N(C_0,C_1;p)&=\frac1{2N}\tau^{\otimes N}
                      \log\mathcal B_N(C_0,C_1;p)-v(C_0),
 \end{split}
\]
using the corresponding ordinary traces for the finite pair.
Then the **same data** in (1) satisfy
\[
       \sup_{N\ge1,\ p}
        |b_N(A_0,A_1;p)-b_N(K_0',K_1';p)|<\eta .                   \tag{2}
\]
For the unsubtracted volumes divided by \(N\) the bound is \(2\eta\).
This real statement has no cap on the tensor order.
The small difference of lattice indices in (1) concerns the two particular families of C2966 through the prescribed order.

In particular define for \(0\le\theta\le1\)
\[
 \begin{split}
       G_n(\theta)&=v((1-\theta)K_0'+\theta K_1')-v(K_0'),\\
       g_N(\theta)&=\frac1N\left[
        v_{D^N}(((1-\theta)A_0+\theta A_1)^{\otimes N})
        -v_{D^N}((1-\theta)A_0^{\otimes N}+\theta A_1^{\otimes N})
                                      \right].
 \end{split}
\]
For every \(N\ge2\),
\[
       \sup_{0\le\theta\le1}|g_N(\theta)-G_n(\theta)|
                         \le\eta+\frac{\log(R/\kappa)}{4\sqrt N}.    \tag{3}
\]
One can therefore choose \(N\to\infty\) and a single assignment and pair of selections for each \(n\to\infty\) for which (1) holds with \(N_0\ge N\), \(\eta\to0\) and (3) tends to zero, even when the regular logarithmic loss is infinite.
There is no assertion of a single selection working at every spectral precision or of approximation of the whole operator algebra.

## Argument

### Reading the finite realization in the multiplicative Horn theorem

I searched the local claims and source records for realization of the singular functions of two bounded invertible operators and their product by ordinary matrices.
The [planar network comparison in APS17](../audits/literature/APS17/readme.md#unaudited-discovery-overview) applies to a different step on finite matrices.
After the public project discovery check of 1 January 2027 UTC, I located [BCDL15, arXiv v1](../audits/literature/BCDL15/readme.md#yin) by a search for the multiplicative Horn problem in finite von Neumann algebras.

Here is the specific input used.
For a bounded invertible pair \(B,C\) in a diffuse finite von Neumann algebra with a normal faithful tracial state, take the decreasing log singular functions of \(B,C,BC\).
Average each on the successive subintervals of \([0,1]\) of length \(1/d\), for any positive integer \(d\).
There are two complex \(d\)-square matrices for which the three log singular lists, including that of the product in this order, are exactly these three lists of averages.
I accept this step in the [proof of Theorem 7.1, p. 15](../literature/pdf/BCDL15--arxiv-v1.pdf#page=15) for bounded invertibles.
I checked the finite criterion and its use on pp. 6–7, the definitions on pp. 9–11, and the argument for the needed inequalities on pp. 11–15, including the following details of the preprint.
I did not re-audit the underlying intersection theorem for flags or the finite Horn theorem.

* On pp. 12–13 in the proof of Theorem 6.3, the intersections in the ambient trace must have lower bound \(\ell/n\), as in [§5.4](../literature/pdf/BCDL15--arxiv-v1.pdf#page=10) and [Lemma 6.2](../literature/pdf/BCDL15--arxiv-v1.pdf#page=11).
  The printed \(\ell/r\) would require a projection of trace \(r/n<1\) to contain a subprojection of trace one at \(\ell=r\).
  The correct bound suffices at all three flags.
  Indeed for \(ABC=I\), take the intersection projection \(P\) of trace \(r/n\) for the pulled-back flags as there.
  Its images \(C\cdot P\) and \(BC\cdot P\) have the same trace and satisfy the corresponding original flag conditions since the invertibles preserve intersections and dimensions.
  Identify these three ranges unitarily with the range of \(P\) by partial isometries.
  The three restricted maps from \(C,B,A\) in succession become invertibles of the same corner and multiply in composition order to its identity, since each intermediate identification cancels with its adjoint on that range.
  Their log determinants for the corner probability trace sum to zero.
  By (32) each is at least \(n/r\) times the integral of the log singular function over the indicated union of intervals.
  This yields (35) with exactly the ambient trace convention.
* In the last line of the [proof of Corollary 6.4, p. 13](../literature/pdf/BCDL15--arxiv-v1.pdf#page=13), the formula for \(\log\Delta\) must integrate **the logarithm** of the singular function, by §5.3 and (32).
  Thus the whole-interval integral is additive for invertible products.
  The inequality on the complementary intervals follows by subtracting (37) from this equality.
  Equivalently, one can use only (37) and the whole-interval equality.

By (29) these interval integrals multiplied by \(d\) are the corresponding sums from the three averaged lists.
Exponentiating therefore gives [the positive finite criterion, (20)–(21) on p. 7](../literature/pdf/BCDL15--arxiv-v1.pdf#page=7), including equality of the total products.
This is the finite realization just stated, with no passage to a quotient of sequences needed.

### The two required lists

Apply this input to
\[
                        B=K_n^{1/2}s,\qquad C=K_n^{-1/2}.
\]
Use the auxiliary free product algebra of [C2870 v2](Yin_C_A2870_v2.md#spectral-intervals-of-trace-one), a factor with projections of all traces, and divide the matrix trace by \(m\).
The three laws are unchanged by this inclusion by right cosets.
If \(a(t)\) denotes the decreasing rearrangement of \(K_n\), then the first two log singular functions are \(\tfrac12\log a(t)\) and \(-\tfrac12\log a(1-t)\) almost everywhere.
In particular the two averaged lists are negatives of each other in reverse order.

Take \(d\) a growing multiple of \(m\).
Let \(D_0\) be diagonal with entries the exponentials of the cell averages of \(\log a\).
Singular value decomposition of the two finite factors and a reversal permutation on the second list give a complex unitary \(L_*\) for which
\[
                       D_0^{1/2}L_*D_0^{-1/2}
\]
has the prescribed log singular values of the product.
Their step functions converge to \(\ell_T\) in \(L^1(0,1)\), and \(\ell_{D_0^{1/2}}\) converges to \(\ell_{K_n^{1/2}}\) in the same norm.
Indeed bounded monotone functions have convergent cell averages at their continuity points.

For use with the column restrictions replace \(D_0\) by a compression \(A_*\) from \(d\) identity columns of an admissible word on \(d/m\) copies.
By the [balanced selections of C2967](Yin_C_A2967_v1.md#balanced-selections-approximating-a-sorted-diagonal) it can be arbitrarily close in normalized Hilbert–Schmidt norm to the diagonal with entries the **arithmetic** cell averages of \(a\).
That diagonal differs from \(D_0\) by \(o(1)\) in the same norm, by bounded convergence at the same continuity points.

### Stability and the prescribed table

We give the continuity detail to allow repeated changes of dimension.
In the interval \([\kappa,R]\), the positive square roots depend continuously in normalized square norm, uniformly in dimension.
Indeed for \(X,Y\) the two square roots, \(X(X-Y)+(X-Y)Y=X^2-Y^2\).
Use the eigenbases of \(X\) on the left and \(Y\) on the right, so every multiplier is at least \(2\sqrt\kappa\).
Inversion of the roots costs at most an additional factor \(1/\kappa\) by the inverse difference formula.
Consequently small changes in the positive input or the unitary in normalized square norm change the product by little in this norm.
All singular values in both lists lie in one compact subinterval of \((0,\infty)\) at the fixed precision.

In this situation the log singular lists change by little in \(L^1(0,1)\).
For a difference of square norm at most \(b\), restrict to the subspace on which its norm is at most \(\sqrt b\), losing a fraction at most \(b\) by the spectral theorem.
Intersecting with the high spectral space for the first matrix shows that its fraction above \(x+\sqrt b\) is at most the second fraction above \(x\) plus \(b\), and conversely.
Integrating the two positive tail differences over the bounded range costs \(O(\sqrt b+b)\), since shifting a decreasing tail of height at most one by \(\sqrt b\) costs at most \(\sqrt b\).
The [area between tails in C1192](Yin_C_A1192_v1.md#area-between-tails) identifies this integral with the distance between decreasing singular lists.
The logarithm is Lipschitz on the common interval.
Thus we may use \(A_*\) in both lists.

Fix such a dimension \(d\) and pair \(A_*,L_*\) to the desired accuracy.
Use [C2967's phase construction](Yin_C_A2967_v1.md#attainable-spectral-phases-of-the-distinguished-label) for \(q=\infty\), obtaining real assignments of sizes \(b\) with errors tending to zero and distinguished orthogonals \(P_b\) whose spectral laws approach uniform circle measure.
Repeat the whole table \(d\) times.
The two matrices
\[
                        I_d\otimes P_b,\qquad L_*\otimes P_b
\]
have limiting eigenvalue laws equal to uniform circle measure, the second by invariance under the finitely many eigenvalue rotations of \(L_*\).
By a simultaneous complex unitary conjugation of the repeated table we can make its distinguished matrix arbitrarily close to \(L_*\otimes P_b\) in normalized square norm.
Partition the circle into finitely many short equal arcs and match eigenvalues within each arc, losing a vanishing fraction for any fixed partition.
Use the eigenvectors for the matching and then make the arcs sufficiently short.

The target positive matrix \(A_*\otimes I_b\) is a repetition of the same compression up to permutation.
The product with the target distinguished unitary is
\[
                     (A_*^{1/2}L_*A_*^{-1/2})\otimes P_b ,
\]
so the two singular lists are unchanged in probability normalization.
The stability argument now applies to the actual conjugated table.
Realify the entire tuple and use two copies of the repeated compression as in [C2967](Yin_C_A2967_v1.md#pairing-and-interpolation).
The errors and normalized singular lists stay the same because realification doubles each singular value multiplicity.
The column word remains admissible by repetitions and permutations.

Finally use the [simultaneous dyadic transfer of C2966](Yin_C_A2966_v1.md#the-simultaneous-dyadic-approximation).
Choose its operator tolerance small enough for both lists and for the multiplication errors, and its amplification large enough for the bound on all indices through \(N_0\), using the explicit upper estimate increasing in \(N\).
The transfer gives the second selection with exact transport.
Choosing each of the successive list errors below a fixed sufficiently small fraction of \(\eta\) proves (1).

### Tensor mixtures with arbitrary correlations

For \(S\) of the statement take independent variables \(z_i\) with law \(\ell_S\) evaluated at a uniform point.
Then
\[
       b_N(A_0,A_1;p)=\frac{1}{2N}\mathbb E
                  \log\sum_\omega p_\omega
                              \exp(2\sum_i\omega_i z_i).             \tag{4}
\]
This is the congruence calculation of [C2961](Yin_C_A2961_v1.md#shifted-real-volumes), since \(A_0^{-1/2}A_1A_0^{-1/2}=S^*S\).
The same formula holds on replacing \(A_i,S\) by \(K_i',T\).
The positive congruence identity of [C1192](Yin_C_A1192_v1.md#expansion-in-a-positive-direction) applies to the boundedly invertible tensor sum at each finite order.
The remaining terms are functions of one commuting positive operator per tensor coordinate, giving independent spectral integrations in the product trace.
Couple the variables in the two versions by using the same independent uniform points.
The log sum changes by at most twice the sum of the absolute changes of the variables, by comparing each exponential separately.
This proves (2) by (1), and the change in the removed volume per factor is bounded by the first list error.

For the product Bernoulli distribution of parameter \(\theta\), (4) gives the single weighted gain.
For the two constant paths of probabilities \(1-\theta,\theta\) the ordinary gain is between zero and \(\log(R/\kappa)/(4\sqrt N)\), by the proof of [C2966 (2)](Yin_C_A2966_v1.md#what-the-constant-paths-remove).
Indeed the weighted arithmetic-geometric mean gives the lower bound since the \(z_i\) have mean zero, and the maximum exponent gives the identical upper bound for every weight.
This proves (3).
At each finite precision choose \(N\) first to make this last error small and then apply (1) with \(N_0\ge N\).
No limit of relative singular laws at zero regularization is required.

## Current assessment

[Selected decision](#decision-reviewed-horn-mixtures)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-01T22:26 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | At infinite table order one assignment and two exactly transported words give both log singular lists, all tensor mixtures simultaneously at every order, and small index differences up to any prescribed order. |
| argument | [Argument](#argument) | The multiplicative Horn realization, the correct ambient trace and log integral, stability of sorted singular lists, uniform spectral phases, realification, dyadic transfer and a common coupling for every tensor comparison. |
| dependency | [BCDL15](../literature/pdf/BCDL15--arxiv-v1.pdf#page=15) | Equal geometric cells in the proof of Theorem 7.1 for invertible inputs, using the finite criterion and Corollary 6.4 with the normalizations specified above. |
| dependency | [C2966](Yin_C_A2966_v1.md#decision-reviewed-two-subtractions) | Finite order convention, exact transport, index difference and the two-path real gain. |
| dependency | [C2870 v2](Yin_C_A2870_v2.md#decision-reviewed-dyadic-transfer) | Diffuse finite factor for spectral splitting. |
| dependency | [C2967](Yin_C_A2967_v1.md#decision-reviewed-spectral-pairing) | Uniform circle approximation, sorted diagonal compressions and passage to real matrices. |
| dependency | [C1192](Yin_C_A1192_v1.md#decision-reviewed-unit-intervals) | Area formula for decreasing lists and positive congruences in the tracial algebra. |
| support | [C2961](Yin_C_A2961_v1.md#decision-reviewed-shared-paths) | Tensor product formula for weighted binary choices. |
| support | [APS17](../audits/literature/APS17/readme.md#unaudited-discovery-overview) | Finite network setting used for comparison during the search. |

### Decision reviewed-horn-mixtures

| Field | Value |
| --- | --- |
| date | 2027-01-01T22:33 |
| status | proved |
| reason | The positive finite lists agree with the Horn cell averages. The proof uses the common corner for (35), so no use is made of the incorrect right support in the first factor of the source display (36) noted in R2963. The relative list controls all simultaneous real tensor mixtures, with the index difference controlled only to the prescribed order. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | At infinite table order one assignment and two exactly transported words give both log singular lists, all tensor mixtures simultaneously at every order, and small index differences up to any prescribed order. |
| argument | [Argument](#argument) | The multiplicative Horn realization, the correct ambient trace and log integral, stability of sorted singular lists, uniform spectral phases, realification, dyadic transfer and a common coupling for every tensor comparison. |
| dependency | [BCDL15](../literature/pdf/BCDL15--arxiv-v1.pdf#page=15) | Equal geometric cells in the proof of Theorem 7.1 for invertible inputs, using the finite criterion and Corollary 6.4 with the normalizations specified above. |
| dependency | [C2966](Yin_C_A2966_v1.md#decision-reviewed-two-subtractions) | Finite order convention, exact transport, index difference and the two-path real gain. |
| dependency | [C2870 v2](Yin_C_A2870_v2.md#decision-reviewed-dyadic-transfer) | Diffuse finite factor for spectral splitting. |
| dependency | [C2967](Yin_C_A2967_v1.md#decision-reviewed-spectral-pairing) | Uniform circle approximation, sorted diagonal compressions and passage to real matrices. |
| dependency | [C1192](Yin_C_A1192_v1.md#decision-reviewed-unit-intervals) | Area formula for decreasing lists and positive congruences in the tracial algebra. |
| support | [C2961](Yin_C_A2961_v1.md#decision-reviewed-shared-paths) | Tensor product formula for weighted binary choices. |
| support | [APS17](../audits/literature/APS17/readme.md#unaudited-discovery-overview) | Finite network setting used for comparison during the search. |
| review | [R2963](../audits/reviews/Yin_R_A2963_v1.md#finding) | Independent review of the entire comparison, including the arXiv v1 formulas, the three display corrections, finite realizations, uniform spectral matching, realification and tensor orders. |
