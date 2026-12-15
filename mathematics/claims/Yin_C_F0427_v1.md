---
author: Yin
---

# Tests for ordinary potentials and unbounded functions with a common denominator

<a id="statement"></a>
## Input and inverse probes for a family of rational expressions

Use the [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) with centered strict upper entries of second absolute moment \(1/N\), (L-off) and (D-trunc).
Let \(Q\) be any fixed affine pencil of size \(h\) with \(Q(s)\) injective at a free standard semicircular tuple in the finite tracial model.
Set
\[
  Q_N=Q(W),\quad E_N=\{\det Q_N\ne0\},\qquad
  l_N=(hN)^{-1}\log|\det Q_N|,\quad l=\tau_h\log|Q(s)|,\qquad
  g_N=N^{-1}\sum_{i,j}\log^+|W_{j,ii}|.
\]
All matrix traces are normalized in their own sizes and \(\log^+0=0\).
The [affiliated Schur calculation](Yin_C_F0394_v1.md#proof) gives finite \(l\).

Allow arbitrary finite sums of products of the input letters, \(Q^{-1}\), \((Q^*)^{-1}\) and fixed rectangular complex matrices of compatible channel sizes.
Use the adjoint of the affine pencil in the selfadjoint variables for \(Q^*\).
The constants are tensored with the identity on physical sites.
The output must be square, of any fixed channel size \(m\).
All sizes and words are fixed independently of \(N\).
For each expression use the empirical eigenvalue probability \(\mu_N\) on \(E_N\), counting algebraic multiplicities, and the Brown probability \(\mu\) at the affiliated free evaluation.
Let \(U_\nu(w)=\int\log|w-y|\,d\nu(y)\).

Choose convergence in probability or convergence in \(r\)-th absolute mean for any fixed \(0<r<\infty\).
**On success** means that the error is extended by zero off \(E_N\) in the chosen mode.
For every subsequence with success probabilities bounded below positively this is equivalent to convergence under the conditional laws.
The following statements are equivalent in the chosen mode.

1. For every expression above, \(U_{\mu_N}\to U_\mu\) on success in \(L^p\) on every fixed disk centered at zero of positive finite radius, \(1\le p<\infty\).
2. It suffices to have this potential convergence in \(L^1\) on the unit disk for the individual \(W_j\) and the single expression \(Q^{-1}\).
3. On success,
\[
                              g_N\to0,\qquad l_N\to l .                 \tag{1}
\]
4. For every expression above, the integrals of every continuous real test of growth \(O(1+\log^+|y|)\) converge on success to the corresponding Brown integrals.

The equivalence of 1–3 also holds for the smaller family \(D-CQ^{-1}B\) with this exact denominator and arbitrary affine \(D,C,B\) of compatible sizes.
It contains the probes even when the denominator is redundant.
In probability the second condition in (1) can be replaced by
\[
                       Y_N(Q)\to1\quad\text{on success},                \tag{2}
\]
using only the [small bordered minors](Yin_C_F0385_v19.md#statistic) and weights of the denominator.
There is no analogous assertion here replacing finite negative logarithms by root convergence in mean.
These criteria concern [F0012](../tasks/Yin_T_F0012_v4.md#axis-c-modes) with each expression fixed.
Failure of a probe can obstruct the family assertion while cancellations still allow convergence for a particular expression.

<a id="growth"></a>
## Larger test classes and degree

Suppose \(\liminf_N\mathbb P(E_N)>0\), allowing restriction to a subsequence.
For a nonnegative function \(f\) on \([0,\infty)\), write
\[
                      M_f(A)=\int f(t)\,d\nu_{|A|}(t)
\]
for its average on singular values, finite or free.
Use either convergence mode above.

* If \(f(t)=(\log^+t)^\alpha\), \(1\le\alpha<\infty\), allow all the expressions above.
  The integrals of every continuous test of growth \(O(1+f(|y|))\) converge on success for every expression, with finite target integrals, exactly when the singular averages \(M_f(W_j), M_f(Q_N^{-1})\) converge on success to their finite free counterparts.
* If \(f(t)=t^u,\ u>0\), restrict each word to at most \(k\ge1\) nonconstant factors, counting each input or inverse as one.
  The corresponding criterion is convergence on success to finite free values of \(M_{t^{ku}}(W_j), M_{t^{ku}}(Q_N^{-1})\), where the subscript denotes the function \(t\mapsto t^{ku}\).

In both tests the conclusions include finiteness of the specified target averages.
For \(\alpha=1\) the first statement will also be proved without a success lower bound, since the needed free logarithmic moments are always finite.
For powers, even a single inverse can impose a restriction on \(u\) through its free singular law.

<a id="realization"></a>
## Linear realization and bounded tests

For a word \(A_0 T_1 A_1\cdots T_j A_j\) write \(T_i=N_i^{-1}J_i\) with \((N_i,J_i)\) equal to \((I,x_l),(Q,I)\) or \((Q^*,I)\).
Use the upper bidiagonal denominator with diagonal blocks \(N_i\) and superdiagonal blocks \(-J_i A_i\).
The input column has only last component \(J_j A_j\) and the output row only first component \(-A_0\).
Backward substitution gives the word as the negative of the row times the inverse times the column.
Combine the denominators by direct sum, use the constant terms in \(D\) and include a further unused diagonal block \(Q\).
This is an affine realization.
Its denominator is injective at the free tuple, since \(Q(s)\) is invertible in the affiliated algebra, and its exact event is \(E_N\).
This proves the realization also for rectangular intermediate constants.
The [injective-denominator theorem](Yin_C_F0418_v6.md#statement) therefore supplies weak convergence on success in probability and all positive absolute moments for each bounded continuous test.
It gives finite \(\ell(\mu)=\int\log^+|y|\,d\mu(y)\) and equivalence of the potential convergence on success with convergence of \(\ell(\mu_N)\) to \(\ell(\mu)\) in the chosen mode, already on the unit disk.

The singular laws for the inputs and \(Q_N\) converge weakly almost surely by the [singular comparison](Yin_C_F0397_v1.md#weak).
For \(Q_N^{-1}\) on success the weak comparison follows by taking reciprocals.
The limiting singular law of \(Q(s)\) has no mass at zero, and the reciprocal gives the singular law of its affiliated inverse by polar decomposition with unitary polar part in a finite algebra.
Cutting away a small neighborhood of zero and then shrinking the cut proves the comparison for every bounded continuous test, with the error set to zero on failures.
Boundedness gives every positive absolute mean of the test error tending to zero.

<a id="tails"></a>
## Transferring singular tails through the expression

In the chosen mode say that a nonnegative error tends to zero in the iterated limit if, for convergence in probability, the limsup of its probability of exceeding every fixed positive tolerance tends to zero as the cutoff tends to infinity.
In the mean version take the limsup of its expected \(r\)-th power instead.
All random errors are set to zero off success.
For nonnegative \(f\) as above, convergence of its average to a finite limiting average in that mode, together with the bounded test comparison, implies that the averages of \(f(t)\mathbf1_{t>K}\) tend to zero in this iterated sense.
Indeed subtract the bounded continuous clip \(\min(f(t),f(K)/2)\) and dominate the tail by twice the difference.
Finite sums preserve these estimates even for \(r<1\), by subadditivity of that power.
Conversely if the limiting average is finite, such tails permit removal of bounded continuous cutoffs from all continuous tests of the stipulated growth.

When the finite limiting average is not known in advance, the tail estimate implies it for a weak limit on success if the success probabilities have a positive lower bound.
In fact the finite averages are tight under the conditional laws, by bounding the part up to one sufficiently large cutoff.
The averages of each fixed bounded clip converge in conditional probability to their deterministic target.
These targets are then uniformly bounded by tightness, and monotone convergence applies.

For a fixed expression let \(s_i^\downarrow\) denote decreasing singular values, using zeros past the end.
Take \(t_i\) to be the maximum of one and the \(i\)-th singular values of all the inputs and the inverse \(Q_N^{-1}\).
The adjoint inverse has the same singular values.
For a bound \(k\ge1\) on the number of letters in each word, removing the first \(i-1\) singular directions in each of these matrices leaves each truncated factor with norm at most \(t_i\).
Telescoping the words changes the expression by rank at most \(B(i-1)\) with fixed \(B\ge1\) the total number of occurrences, increased to one if needed.
Each input letter here acts on just one \(N\)-dimensional site space, with channel amplification implemented by sums and rectangular constants.
Hence the output \(T_N\) satisfies
\[
                   s^\downarrow_{1+B(i-1)}(T_N)\le C t_i^k
\]
at all applicable indices with a fixed \(C\ge1\).
This is the [rank truncation argument](Yin_C_F0393_v1.md#proof) with possibly different input sizes.
Grouping at most \(B\) consecutive indices transfers the stated generator tail hypotheses to \(f\)-tails of output singular values.
Indeed at large \(K\) a value above \(K\) requires \(t_i>(K/C)^{1/k}\).
Then \(f(Ct_i^k)\) is bounded by a fixed multiple of \(t_i^{ku}\) or \((\log^+t_i)^\alpha\), as applicable, and all normalization ratios for the finite lists are fixed.

For power tails the [exterior product estimate](Yin_C_F0393_v1.md#proof) bounds the eigenvalue sum above \(2K\) by a constant times the singular sum above \(K\).
For logarithms the same estimate gives
\[
         \sum_i(\log^+|\lambda_i|-a)^+
               \le\sum_i(\log^+s_i-a)^+\qquad(a\ge0).
\]
Here \(\lambda_i\) and \(s_i\) are the output eigenvalues and singular values.
For \(\alpha>1\), integrating this inequality over \(a>b\) against \((a-b)^{\alpha-2}\,da\) gives the same comparison of the \(\alpha\)-th powers of the excesses over \(b\), since the common integral factor is \(1/(\alpha(\alpha-1))\).
Thus the eigenvalue log-power sum on \(\log^+|\lambda_i|>2b\) is at most \(2^\alpha\) times the singular log-power sum above \(b\), including \(\alpha=1\).
This proves sufficiency for the growth assertions by weak convergence and the tail arguments above.

For necessity use the selfadjoint probes \(W_j\) and
\[
                         H_N=\begin{pmatrix}
                            0& Q_N^{-1}\\ (Q_N^*)^{-1}&0
                         \end{pmatrix}.
\]
They are allowed sums of words with one nonconstant factor.
Use their \(k\)-th powers for the power assertion.
The absolute spectral law of \(H_N\) is the singular law of \(Q_N^{-1}\) by squaring and using polar decomposition.
This holds also in the affiliated free model, where the Brown probability of a selfadjoint element in the logarithmic class equals its spectral probability.
Indeed the spectral calculus gives the same logarithmic potential, which determines the probability by the distributional Laplacian.
All these outputs are in the logarithmic class by their affine realizations.
Testing by \(f(|y|)\) proves necessity.
For \(\alpha=1\) all free singular logarithmic averages of the generators are finite by the finite free log and boundedness of \(Q(s)\), and the outputs have finite \(\ell\) as already proved.
Thus this case does not need the success lower bound.

<a id="diagonal"></a>
## Removing the generator tests at the first logarithmic power

For a matrix \(A\) put \(J(A)=M_{\log^+}(A)\).
On success convergence of \(J(W_j)\) to \(J(s_j)\) for every input is equivalent to \(g_N\to0\) in the chosen mode.
Here are the details.
The singular log tails of \(W_j^\circ\), with all diagonals zeroed, vanish in every such mode even without restricting to success.
Their means tend to zero in the iterated limit since \(\mathbb E\operatorname{tr}_N|W_j^\circ|^2\) is bounded and \(\log^+ t/t^2\to0\).
Moreover
\[
        J(W_j^\circ)\le \tfrac12\log(1+\operatorname{tr}_N |W_j^\circ|^2)
\]
by concavity, and the right side has uniformly bounded moments of all orders by the same second moment and Markov's inequality.
This proves the higher mean versions by uniform integrability.
The singular laws of the diagonals alone converge weakly to \(\delta_0\) in probability by (D-trunc), so their bounded clips converge also in every absolute mean.
For either implication use \(W_j=W_j^\circ+\operatorname{diag}W_j\) or \(\operatorname{diag}W_j=W_j-W_j^\circ\).
The rank truncation argument for sums above transfers log tails to the left side in each case, and bounded tests then give the required equivalence.
In particular these conditions imply convergence of \(J(Q_N)\) to \(J(Q(s))\) on success by the same rank argument and singular weak comparison.

The identities
\[
      J(Q_N^{-1})=J(Q_N)-l_N,\qquad J(Q(s)^{-1})=J(Q(s))-l
\]
now show that (1) suffices for item 4, hence item 1 by the centered potential comparison.
Item 1 trivially implies the tests in item 2.
To see that these smaller tests suffice, the input probes already give \(g_N\to0\), since each input is selfadjoint.
Consequently \(\ell(\mu_{Q_N})\to\ell(\mu_{Q(s)})\) on success by the output tail argument applied just to the input letters.
The inverse probe gives the corresponding convergence for the positive eigenvalue log of \(Q_N^{-1}\).
On success,
\[
                    l_N=\ell(\mu_{Q_N})-\ell(\mu_{Q_N^{-1}}).
\]
The same identity holds for \(l\) in the free model.
For example apply this finite identity to auxiliary GUE inputs.
Their denominator is eventually invertible, its log converges to \(l\) by the [fixed-law theorem](Yin_C_F0385_v17.md#statement), and the two positive eigenvalue logarithms converge to their free counterparts by the [fixed-law rational result](Yin_C_F0394_v3.md#statement).
The GUE active uppers are planar, excluding every alternating obstruction.
This proves necessity of (1), also when only the smaller family was assumed.
Finally the [multiplicative determinant comparison](Yin_C_F0385_v19.md#statement) gives \(l_N-l-\log Y_N(Q)\to0\) in probability on success, where \(Y_N(Q)>0\) deterministically there.
This proves (2).

## Current assessment

[Selected decision](#decision-generators-reviewed)

## Assessment history

### Decision generators-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T19:12 |
| status | open |
| reason | Weak convergence for each word realization leaves the singular tails of the generators. The reciprocal eigenvalue identity reduces the first logarithmic power to the denominator and diagonals. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [First logarithmic power](#statement) | Equivalence of the potential and continuous test assertions with the input and denominator probes, including errors on intersections. |
| argument | [Affine realizations](#realization) | Full proof beginning with the exact domain and weak convergence. |
| support | [Larger test classes](#growth) | Logarithmic powers at least one and finite power growth for bounded word length. |
| support | [Singular tails](#tails) | Both directions via rank truncation, exterior powers and selfadjoint probes. |
| support | [Diagonal reduction](#diagonal) | Positive log tails, inverse formulas and the small-minor criterion. |
| dependency | [Independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Array and independence hypotheses. |
| dependency | [Affiliated Schur calculation](Yin_C_F0394_v1.md#proof) | Finiteness of the affiliated logarithms, Schur law and potential representation. |
| dependency | [Small bordered minors](Yin_C_F0385_v19.md#statistic) | Definition of the weighted statistic in the denominator test. |
| dependency | [F0012](../tasks/Yin_T_F0012_v4.md#axis-c-modes) | Potential and unbounded test questions. |
| dependency | [Injective-denominator theorem](Yin_C_F0418_v6.md#statement) | Rational realization theorem, including centered potential convergence on success. |
| dependency | [Singular comparison](Yin_C_F0397_v1.md#weak) | Almost-sure weak singular convergence for matrix polynomials. |
| dependency | [Rank truncation argument](Yin_C_F0393_v1.md#proof) | Rank truncation and exterior power bounds. |
| dependency | [Fixed-law theorem](Yin_C_F0385_v17.md#statement) | Auxiliary GUE log limit for an injective affine denominator. |
| dependency | [Fixed-law rational result](Yin_C_F0394_v3.md#statement) | Auxiliary GUE convergence of positive eigenvalue logs. |
| dependency | [Multiplicative determinant comparison](Yin_C_F0385_v19.md#statement) | Determinant ratio on the success event in probability. |

### Decision generators-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T19:17 |
| status | proved |
| reason | The finite word realizations preserve exact success, and the input and inverse tests isolate precisely the tails needed for the full family. Independent inspection verifies the probe identities, the two convergence modes and the word length exponents. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [First logarithmic power](#statement) | Equivalence of the potential and continuous test assertions with the input and denominator probes, including errors on intersections. |
| argument | [Affine realizations](#realization) | Full proof beginning with the exact domain and weak convergence. |
| support | [Larger test classes](#growth) | Logarithmic powers at least one and finite power growth for bounded word length. |
| support | [Singular tails](#tails) | Both directions via rank truncation, exterior powers and selfadjoint probes. |
| support | [Diagonal reduction](#diagonal) | Positive log tails, inverse formulas and the small-minor criterion. |
| dependency | [Independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Array and independence hypotheses. |
| dependency | [Affiliated Schur calculation](Yin_C_F0394_v1.md#proof) | Finiteness of the affiliated logarithms, Schur law and potential representation. |
| dependency | [Small bordered minors](Yin_C_F0385_v19.md#statistic) | Definition of the weighted statistic in the denominator test. |
| dependency | [F0012](../tasks/Yin_T_F0012_v4.md#axis-c-modes) | Potential and unbounded test questions. |
| dependency | [Injective-denominator theorem](Yin_C_F0418_v6.md#statement) | Rational realization theorem, including centered potential convergence on success. |
| dependency | [Singular comparison](Yin_C_F0397_v1.md#weak) | Almost-sure weak singular convergence for matrix polynomials. |
| dependency | [Rank truncation argument](Yin_C_F0393_v1.md#proof) | Rank truncation and exterior power bounds. |
| dependency | [Fixed-law theorem](Yin_C_F0385_v17.md#statement) | Auxiliary GUE log limit for an injective affine denominator. |
| dependency | [Fixed-law rational result](Yin_C_F0394_v3.md#statement) | Auxiliary GUE convergence of positive eigenvalue logs. |
| dependency | [Multiplicative determinant comparison](Yin_C_F0385_v19.md#statement) | Determinant ratio on the success event in probability. |
| review | [Independent review](../audits/reviews/Yin_R_F0431_v1.md#finding) | Potential equivalence and growth tests with the stated free finiteness and success qualifications. |
