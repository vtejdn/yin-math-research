---
author: Yin
---

# Tensor averages at small relative lattice cost retain the entire logarithmic loss

On 1 January 2027 UTC for Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions), agent-S proposed the shared binary choices of [C2960](Yin_C_A2960_v1.md#lattices-on-the-full-product) and established the limiting obstruction for identical factors and equal weights.
I checked the argument and allowed different column spaces, multiplication tables at different precisions on the same labels, unequal regularizations and arbitrary probability weights.
Conditioning on the nonidentity eigenvalues before using the width gives an error linear in the normalized index cost divided by the log precision.

The question comes from the one-point formula, the switch of arrays and tensor centering in [Ope26k, pp. 28–30](../literature/pdf/Ope26k.pdf#page=28) and [pp. 39–40](../literature/pdf/Ope26k.pdf#page=39).
The regular gain below is measured in each individual factor.
Only the ordinary comparison and the sums of lattices may use correlated choices in the tensor product.
No limiting valuation theorem or approximation of all groups by finite matrices is assumed.

## Statement

### Arithmetic cost

Use the fixed group and table \(S,T,s=\zeta\) of [C2951 (2)](Yin_C_A2951_v1.md#a-fixed-table-of-products), writing \(J=|S||T|\).
Take \(N\ge1\) and a family \(0^N\in\Omega\subseteq\{0,1\}^N\), with support function \(h\) and normalized width \(w\) as in C2960.
In position \(i\) take any orthogonal assignment \(\phi_i\) on this table of size \(D_i\), with \(\phi_i(e)=I\).
For \(u\in S,v\in T\), abbreviating this pair by \(a\), set
\[
  M_{ai}=\phi_i(uv)^{-1}\phi_i(u)\phi_i(v),\qquad
  r_{ai}=D_i^{-1}\operatorname{rank}(M_{ai}-I),\qquad
  \Delta_i=\sum_a r_{ai}.
\]
All tensor products have dimension \(D=\prod_i D_i\).
For each pair \(a\) choose an arbitrary full lattice \(\Lambda_a\) in that dimension and use
\[
   \mathcal L=\frac1{ND}\sum_a\log
       \left[\sum_{\omega\in\Omega}
              \left(\bigotimes_i M_{ai}^{\omega_i}\right)\Lambda_a:
                                                       \Lambda_a\right]. \tag{1}
\]
As in C2960 assume \(m_{ai}=D_i^{-1}\operatorname{Tr} M_{ai}>0\) at every active position.
Write \(d_{ai}=-\log m_{ai}\) there and zero elsewhere.
Require
\[
               \max_a h((d_{ai})_i)\le N\epsilon^2,\qquad
                             0<\epsilon<1.
\]
It suffices that every normalized Hilbert–Schmidt multiplication error be at most \(\epsilon\).

### Real volume

Use the input \(Y\) of size \(m\), \(X=Y^*Y\), \(R=1+\|Y\|^2\) and regularizations \(K_j\) of [C2951 (4)](Yin_C_A2951_v1.md#comparing-the-volumes) with a fixed choice of scale.
In particular
\[
   K_j\downarrow K=X+\pi_{\ker Y},\qquad
           v(K_j)\downarrow\mathcal P(Y)/m,
           \qquad v(X+s^{-1}Xs)\ge0
\]
where the last inequality is the assumed C2951 (5).
Here \(v\) is the regular trace of the logarithm divided by \(2m\), using the summed group trace, and \(v_d=(2d)^{-1}\log\det\) on ordinary positive invertible matrices of size \(d\).
Write \(\|B\|_{2,d}=\|B\|_{\rm HS}/\sqrt d\) for \(d\) columns.

In position \(i\) take any integer \(n_i\ge1\) and two balanced ordinary arrays \(W_i,W_{s,i}\) with \(D_i\) columns as in C2951.
Suppress the direct copies within each position.
Set
\[
 \begin{split}
       A_i&=W_i^* K_{n_i} W_i,\qquad
       B_i=W_{s,i}^*s^{-1}K_{n_i}s W_{s,i},\\
       \xi_i&=\|sW_{s,i}-W_i\phi_i(s)\|_{2,D_i},\qquad
       \bar\xi=N^{-1}\sum_i\xi_i.
 \end{split}
\]
The two inputs can use different subspaces as in [C2952](Yin_C_A2952_v1.md#separate-input-spaces), whose auxiliary permutation action alone supplies no table on these labels.
For \(A_{i,0}=A_i,\ A_{i,1}=B_i\) and any probabilities \(\lambda_\omega\) on the same \(\Omega\), define
\[
 \begin{split}
   g_\Omega&=\frac1N\left[
        v_D\left(\sum_{\omega\in\Omega}\lambda_\omega
                              \bigotimes_i A_{i,\omega_i}\right)
                        -\sum_i v_{D_i}(A_i)\right],\\
   d_\Omega&=\frac1N\sum_i
      \left[v\left(\frac{K_{n_i}+s^{-1}K_{n_i}s}{2}\right)
                    - v(K_{n_i})\right]-g_\Omega .                   \tag{2}
 \end{split}
\]
For uniform weights, averaging subtracts exactly \((\log|\Omega|)/(2N)\) from the ordinary gain of the unweighted sum.
For the full cube with uniform weights the tensor sum factors, and \(d_\Omega\) is the mean of the differences in C2951 (6).

### Error and limit

For every \(t>0\) put \(H_t=\tfrac12\log((R+t)/t)\) and
\[
           \bar\delta(t)=\frac1N\sum_i
                           \big(v(K_{n_i}+tI)-v(K_{n_i})\big).
\]
Then
\[
 \boxed{\quad |g_\Omega|\le \bar\delta(t)
              +\frac{R\bar\xi}{t}
              +12H_t\,\frac{\mathcal L+5J}{\log(1/\epsilon)}.\quad}   \tag{3}
\]
If all active multiplication errors are zero, the last term can be taken to be zero.

For a fixed input let \(\epsilon,\bar\xi\to0\) and \(\mathcal L=o(\log(1/\epsilon))\).
Let \(n_i\) tend to infinity in the sense that the fraction of positions with \(n_i\le j\) tends to zero for each fixed \(j\).
There is no other condition connecting the length \(N\), dimensions, paths, weights, lattices, errors and spectral precisions.
Then
\[
     \boxed{\quad d_\Omega\longrightarrow
           v\left(\frac{K+s^{-1}Ks}{2}\right)-\mathcal P(Y)/m.\quad}  \tag{4}
\]
This includes limit \(+\infty\) for infinite loss.
When the loss is finite, \(g_\Omega\to0\).
Thus the upper-bound test using even one admissible sequence per input has the same implications for both questions as C2951.
No small single-position index is required.

## Argument

### Small cost without small ranks

For example, take just the two constant strings of length \(N\) and a single pair \(U,V\) of orthogonals with finite index on a full lattice \(\Lambda\).
In a basis of \(\Lambda\), \(M=V^{-1}U\) is rational.
At a prime \(p\) let \(Y_p\) be the log absolute value, with \(|p|_p=p^{-1}\), of a uniform diagonal entry of its rational Smith form, obtained by clearing and then restoring a denominator.
Its mean is zero since \(|\det M|=1\).
On \(\Lambda^{\otimes N}\) the log index of adjoining \(M^{\otimes N}\Lambda^{\otimes N}\), divided by \(Nd^N\) for matrices of size \(d\), is
\[
   \frac1N\sum_p\mathbb E(Y_{p,1}+\cdots+Y_{p,N})_+
       \le \frac1{\sqrt N}\sum_p(\mathbb E Y_p^2)^{1/2},
\]
using independent copies at each prime.
Indeed the two unimodular basis changes in Smith form tensor to unimodular changes and the denominators of the resulting diagonal entries give the index.
Only finitely many primes enter for each given pair.
Thus one can make this cost arbitrarily small even on a changing finite table of pairs with finite indices by choosing \(N\) last.
For instance use a rational rotation tending to the identity but different from it, so the normalized rank of the difference stays one.
The width \(w(\mathbf1)\) of the two constant paths is at most \(1/(2\sqrt N)\), since it equals the mean positive part of the sum of \(N\) independent signs divided by \(N\).
The full cube has width \(1/2\).
We need to control the real comparison while allowing every intermediate family.

### Keeping the nonidentity eigenvalues in the width

For \(r\in[0,1]^N\) let \(I_i\) be independent indicators of means \(r_i\) and put
\[
                          W(r)=\mathbb E w((I_i)_i).
\]
For each pair \(a\), write \(r_a=(r_{ai})_i\).
We claim
\[
           W(r_a)\log(1/\epsilon)\le L_a+5,                           \tag{5}
\]
where \(L_a\) is the summand of \(\mathcal L\) in (1), including its normalization.
We adapt [C2960 (2)](Yin_C_A2960_v1.md#different-orthogonals) by keeping the indicators inside the width and using coefficient one for all parities.
We give details, since convexity only gives \(W(r_a)\ge w(r_a)\).

Assume \(L_a\) finite and drop the subscript \(a\) temporarily.
Use the active positions, conjugates and the nonnegative \(b_i\) of [C2960 (4)](Yin_C_A2960_v1.md#diagonalizing-the-choices).
In C2960 (1) at each prime and each field automorphism, condition on the indicators \(I_i\) that the squares of the sampled eigenvalues differ from one.
Their means are \(r_i'=D_i^{-1}\operatorname{rank}(M_i^2-I)\) and they are independent.
Conditionally the finite-place log moduli are still independent and symmetric, since eigenvalues outside \(\{1,-1\}\) pair by inversion.
At \(I_i=0\) this variable vanishes.
The conditional sign argument of C2960, followed by averaging over the field automorphisms and summing over primes, gives
\[
                  L_a\ge\mathbb E w\big((I_i b_i/r_i')_i\big).          \tag{6}
\]
Use zero in a coordinate with \(r_i'=0\).
Indeed the indicators have the same product law at every prime and embedding, so all conditional estimates can use this one law.
Convexity and subadditivity are applied at each fixed indicator vector before the final expectation.
The index in (1) is at least the minimum of C2960.

In the proof of [C2960 (7)](Yin_C_A2960_v1.md#a-product-at-each-position) use the ordinary square in **every** active position.
For \(r_i'>0\) the mean square deviation in each complex embedding \(\gamma\) is at most \(8d_i^\gamma\) as in C2960 (6).
Here \(d_i^\gamma\) denotes the negative log modulus of the conjugate of the mean eigenvalue.
The arithmetic-geometric mean estimate before discarding the factor \(r_i'\) gives, by averaging and concavity of the logarithm,
\[
      \log(1/\epsilon)
             \le b_i/r_i'+\tfrac12\log(1/r_i')+
                    \tfrac12\log 8+
                    \tfrac12\log(\bar d_i/\epsilon^2),                \tag{7}
\]
where \(\bar d_i\) averages \(d_i^\gamma\) over the field automorphisms.
Each path sum of \(\bar d\) agrees with that of \(d\) by C2960 (5).
In (7) multiply by \(I_i\), taking zero when \(r_i'=0\), and use coordinate monotonicity and subadditivity of the width after replacing the last term by \(\bar d_i/(2\epsilon^2)\).
The term with \(b_i\) costs at most \(L_a\) in expected width by (6).
For the term with \(\log(1/r_i')\) use the sum over all coordinates divided by \(N\) and \(r_i'\log(1/r_i')\le1/e\).
For the last two terms use \(I_i\le1\), \(w(\mathbf1)\le1/2\) and \(w(\bar d)\le h(\bar d)/N\le\epsilon^2\).
Consequently
\[
           W(r')\log(1/\epsilon)
                   \le L_a+1/(2e)+(\log8)/4+1/2 .
\]

It remains to count the occurrences of \(-1\).
Their probabilities \(q_i=r_i-r_i'\) satisfy \(q_i\le d_i/2\) on active positions.
On positions with \(d_i\ge\epsilon\) every path has at most \(N\epsilon\) such positions since \(h(d)\le N\epsilon^2\).
On positions with \(d_i<\epsilon\) the expected total count on active positions is at most \(N\epsilon/2\).
Thus \(W(q)\le 3\epsilon/2\), using the maximum path count on the first set and the total count on the second.
The indicators of nonidentity eigenvalues are the sums of these two disjoint types of indicators.
Subadditivity of \(w\) gives \(W(r)\le W(r')+W(q)\).
Since \(\epsilon\log(1/\epsilon)\le1/e\), this proves (5).

### Shifted real volumes

Write \(g_\Omega(t)\) for (2) with \(A_i,B_i\) replaced throughout the ordinary gain by \(A_i+tI,B_i+tI\).
Write \(g_\Omega^0(t)\) for the corresponding quantity after replacing \(B_i\) by
\[
                            B_i^0=\phi_i(s)^*A_i\phi_i(s) .
\]
By the definition of \(\xi_i\) and the upper bound \(R\),
\[
                         \|B_i-B_i^0\|_{2,D_i}\le2R\xi_i.
\]
We claim
\[
           |g_\Omega(t)-g_\Omega^0(t)|\le R\bar\xi/t.                 \tag{8}
\]
Change one position at a time, permuting it to the front.
At that step interpolate its second matrix \(B_i(u)\) linearly between \(B_i^0\) and \(B_i\).
The full matrix in the ordinary volume has the form
\[
               C(u)=(A_i+tI)\otimes P+(B_i(u)+tI)\otimes Q
\]
for fixed positive semidefinite \(P,Q\) on the other positions, including their weights.
This is positive definite since at least one path has positive weight.
We have \(C(u)\ge t I\otimes Q\).
Thus the norm of
\[
               (I\otimes Q^{1/2}) C(u)^{-1}(I\otimes Q^{1/2})
\]
is at most \(1/t\), by first conjugating the order inequality by \(C(u)^{-1/2}\).
Trace differentiation, cyclic permutation and Cauchy–Schwarz bound the absolute derivative of \(v_D(C(u))\) by \(\|B_i-B_i^0\|_{2,D_i}/(2t)\).
Summing and dividing by \(N\) proves (8).
The same differentiation in one position gives
\[
       |v_{D_i}(B_i+tI)-v_{D_i}(A_i+tI)|\le R\xi_i/t.                \tag{9}
\]

Now use independent random variables \(Z_i\) given by half the log of a uniform eigenvalue of
\[
                      (A_i+tI)^{-1/2}(B_i^0+tI)(A_i+tI)^{-1/2}.
\]
They have absolute value at most \(H_t\) and mean zero by equality of the two determinants.
A tensor congruence by the inverse square roots followed by diagonalization in each position gives
\[
   g_\Omega^0(t)=\frac1{2N}\mathbb E\log\left(
            \sum_{\omega\in\Omega}\lambda_\omega
                             \exp\left(2\sum_i\omega_i Z_i\right)\right).
\]
Indeed the half log determinant removed by the congruence, normalized by \(D\), is \(\sum_i v_{D_i}(A_i+tI)\).
Jensen's inequality and the maximum exponent give
\[
                 0\le g_\Omega^0(t)\le N^{-1}\mathbb E h(Z).
\]

Put \(q_i=\Pr(Z_i\ne0)\).
Condition on the independent indicators of the nonzero outcomes.
On the nonzero outcomes the conditional mean of each \(Z_i\) is still zero.
Replace each such variable by an independent randomized endpoint of \([-H_t,H_t]\) with its given value as conditional mean, leaving the others at zero.
After averaging the original values, these endpoints are unbiased and independent given the indicators.
Convexity of \(h\) therefore gives \(g_\Omega^0(t)\le H_t W(q)\).

The probability \(q_i\) is the normalized rank of \(B_i^0-A_i\).
It is at most twice the normalized rank of \(\phi_i(s)-I\), by expanding the conjugation difference.
By [C2485 (1)](Yin_C_A2485_v1.md#a-finite-rank-inequality) at the [fixed table](Yin_C_A2484_v1.md#statement) as in C2951, this gives
\[
                                 q_i\le12\sum_a r_{ai}.
\]
To compare the widths, take independent uniform variables on the unit interval, one per position.
At position \(i\) cover \([0,q_i]\) up to endpoints by at most twelve intervals of length at most \(r_{ai}\) for each pair \(a\), assigning the intervals consecutively and using empty intervals as needed.
For each fixed pair and interval number the indicators of membership are independent across \(i\) with probabilities bounded by \(r_{ai}\).
Their expected width is at most \(W(r_a)\) by coordinate monotonicity and coupling with larger indicators.
The indicators for \([0,q_i]\) are bounded by the sum of those families.
Thus
\[
              W(q)\le12\sum_a W(r_a)
                 \le12\frac{\mathcal L+5J}{\log(1/\epsilon)}
\]
by (5).
For exact multiplication on every active position \(q_i=0\) there, so \(W(q)=0\).
Together with (8) this proves the required shifted upper bound.

### Removing the shifts

Set \(\delta_i(t)=v(K_{n_i}+tI)-v(K_{n_i})\).
By [C2951 (9)](Yin_C_A2951_v1.md#controlling-the-change-under-regularization) using [the balanced trace identity of C2933](Yin_C_A2933_v1.md#what-the-full-translation-equations-supply), each volume increment for \(A_i,B_i\) lies in \([0,\delta_i(t)]\).
Every positive tensor summand increases under the shift by successively shifting one factor at a time.
It follows that
\[
                        g_\Omega\le g_\Omega(t)+\bar\delta(t).
\]
For the lower bound apply the scalar log sum calculation directly to \(A_i,B_i\) at zero shift.
All finite matrices are invertible since the regularizations use finite \(n_i\).
The means are \(v_{D_i}(B_i)-v_{D_i}(A_i)\), each at least \(-R\xi_i/t-\delta_i(t)\) by (9) and the two increment bounds.
Jensen's inequality gives
\[
                        g_\Omega\ge -R\bar\xi/t-\bar\delta(t)
\]
since each position is selected with total weight between zero and one.
This proves (3).

For a fixed \(t>0\), \(g_\Omega(t)\to0\) under the hypotheses, by (8) and the bound on \(W(q)\).
The limits of \(v(K_j+tI)\) and \(v((K_j+s^{-1}K_js)/2)\) are finite by C2951.
Indeed the second expression stays above \(-(\log2)/2\) by the hypothesis there.
Averages at the \(n_i\) therefore tend to the respective limits, since only a vanishing fraction of positions may use a bounded precision.
For finite \(\mathcal P(Y)\) the same holds for \(v(K_j)\).
Thus in this case
\[
              \limsup |g_\Omega|\le v(K+tI)-v(K)
\]
which tends to zero as \(t\downarrow0\).
This gives (4).
For \(\mathcal P(Y)=-\infty\), instead use the upper bound on the unshifted gain to cancel the initial regular volume in each position.
It gives
\[
      d_\Omega\ge-\tfrac12\log2-N^{-1}\sum_i v(K_{n_i}+tI)-g_\Omega(t).
\]
The lower limit is at least \(-(\log2)/2-v(K+tI)\), which tends to \(+\infty\), as claimed.

### The two original questions

For arbitrary \(B_0\in M_k(\mathbb ZG)\) use the [block shear of C2951](Yin_C_A2951_v1.md#preserving-the-size-dependence-by-a-shear), with \(m=2k\) and coefficient sum \(\|B_0\|_{\ell^1}+2k\).
This preserves torsion-freeness and uses a fixed extension for each fixed group.
As there, an upper bound \(E\ge0\) on the limit in (4) yields
\[
       \mathcal P_G(B_0)\ge -2k(E+\tfrac32\log2).
\]
Conversely a lower bound for \(\mathcal P_G(B_0)\) bounds that limit above using the shear error \(2k\log2\) and \(v((K+s^{-1}Ks)/2)\le\tfrac12\log R\).
The trivial table with \(W_s=s^{-1}W\) supplies admissible data, so even asking for such an upper bound along some sequence has the original difficulty.
A uniform bound must hold after the separate limit for every input, depending only on the two original budgets.
No Hilbert–Schmidt approximation of an arbitrary group is assumed.

This rules out obtaining a small cost by correlating binary choices in this comparison while keeping the full single-copy gain.
It leaves open a signed cancellation against a separate term of order \(\log(1/\epsilon)\) or larger, or a mechanism using different choices at the two kinds of places with a proved comparison between them.
Either would need additional information beyond the shared family and its index.

## Current assessment

[Selected decision](#decision-reviewed-shared-paths)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-01T21:15 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Lattice sums with shared tensor choices, a linear bound on the ordinary gain and the exact limiting difference at all relative rates, including unequal factors and infinite loss. |
| argument | [Argument](#argument) | Conditioning the width on nonidentity squares, comparing indicator counts over the fixed table, shifted tensor volumes, balanced regularization and the block shear. |
| dependency | [C2960](Yin_C_A2960_v1.md#decision-reviewed-tensor-width) | Finite-place formula and arithmetic-geometric mean argument over all embeddings. |
| dependency | [C2951](Yin_C_A2951_v1.md#decision-reviewed-relative-index) | The fixed table, balanced selections, regularizations, limit of the averaged term and shear with its bounds. |
| support | [C2952](Yin_C_A2952_v1.md#decision-reviewed-separate-selections) | Comparison with separate subspaces for an auxiliary free group action. |
| dependency | [C2484](Yin_C_A2484_v1.md#decision-reviewed-fixed-labels) | Choice of fixed supports and torsion-free table at one prime. |
| dependency | [C2485](Yin_C_A2485_v1.md#decision-reviewed-linear-sofic) | Rank estimate for the image of the distinguished label. |
| dependency | [C2933](Yin_C_A2933_v1.md#decision-reviewed-output-volume) | Balanced trace identity. |
| support | [Ope26k](../literature/pdf/Ope26k.pdf#page=39) | Motivation from the one-point formula, the switch of arrays and tensor centering. |

### Decision reviewed-shared-paths

| Field | Value |
| --- | --- |
| date | 2027-01-01T21:23 |
| status | proved |
| reason | The conditioned width retains the probabilities of nonidentity squares and yields (3) without enforcing any tensor structure on the lattices. R2951 verifies that estimate, the independent changes of one position at a time, arbitrary probabilities, low-precision exceptions and both limiting cases in (4). The real gain itself is asserted to vanish only in the finite-loss case. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Lattice sums with shared tensor choices, a linear bound on the ordinary gain and the exact limiting difference at all relative rates, including unequal factors and infinite loss. |
| argument | [Argument](#argument) | Conditioning the width on nonidentity squares, comparing indicator counts over the fixed table, shifted tensor volumes, balanced regularization and the block shear. |
| dependency | [C2960](Yin_C_A2960_v1.md#decision-reviewed-tensor-width) | Finite-place formula and arithmetic-geometric mean argument over all embeddings. |
| dependency | [C2951](Yin_C_A2951_v1.md#decision-reviewed-relative-index) | The fixed table, balanced selections, regularizations, limit of the averaged term and shear with its bounds. |
| support | [C2952](Yin_C_A2952_v1.md#decision-reviewed-separate-selections) | Comparison with separate subspaces for an auxiliary free group action. |
| dependency | [C2484](Yin_C_A2484_v1.md#decision-reviewed-fixed-labels) | Choice of fixed supports and torsion-free table at one prime. |
| dependency | [C2485](Yin_C_A2485_v1.md#decision-reviewed-linear-sofic) | Rank estimate for the image of the distinguished label. |
| dependency | [C2933](Yin_C_A2933_v1.md#decision-reviewed-output-volume) | Balanced trace identity. |
| support | [Ope26k](../literature/pdf/Ope26k.pdf#page=39) | Motivation from the one-point formula, the switch of arrays and tensor centering. |
| review | [R2951](../audits/reviews/Yin_R_A2951_v1.md#finding) | Independent review of the entire statement and argument, including unequal factors, limit order, group table and the shear transfer. |
