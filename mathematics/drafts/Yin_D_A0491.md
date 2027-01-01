---
author: Yin
---

# Typical singular value of a coefficient at fixed shift degree

On 1 January 2027 UTC along [S49](../strategies/Yin_S_A0049.md#route) for Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) I used the independent-site version of [C2923](../claims/Yin_C_A2923_v1.md#statement).
Let \(a_j\) be the coefficients of \(A(r)=r^{-1}\prod_i g_i(r-m)=\sum_{j\ge1}a_j r^{-j}\) at one site, \(a_1=I\).
These coefficients are positive since the ordered pivot factors use distinct copies and \(m-C_{i-1}\ge0\).
Use \(P_{n,q}=\sum_{j_1+\cdots+j_q=n}\bigotimes a_{j_i}\).
Write \(r_0=m-\inf(\sigma(H^2)\setminus\{0\})\), \(H=B^*B\), taking the infimum as zero if positive spectrum approaches zero.

For every \(t\ge1,\ n\ge q,\ n/q\to t\), I expect convergence in trace probability
\[
 q^{-1}\log P_{n,q}\ \longrightarrow\
       \inf_{r>r_0}\{\tau\log A(r)+t\log r\}.
\]
The right side uses the trace of the log, so includes no finite-order moment penalty.
The upper bound follows from \(P_{n,q} r^{-n}\le A(r)^{\otimes q}\) and concentration of the average of the independent logarithms.

For the lower bound fix \(r>r_0\) at which \(t=-\partial_{\log r}\tau\log A(r)\).
The operators \(E_j=A(r)^{-1/2}a_jr^{-j}A(r)^{-1/2}\) sum to \(I\) and their scalar trace has mean \(t\) and exponential tails.
Both \(E_1,E_2\) dominate a common nonzero \(dK\) for a projection \(K\), by the invertible \(E_1\) and nonzero \(E_2\).
Combine a copy of \(dK\) from each into \(2dK\) followed by a fair coin of lengths one and two.
Under the product trace of independent measurements, the coin count is linear with high probability and the total length with coins replaced by their means is \(tq+o(q)\).
The number of coin successes required for length \(n\) then differs from the mean by \(o(q)\).
By an elementary binomial bound this gives a factor \(\exp(-o(q))\) on a positive sum of product operators between zero and \(I\) of trace tending to one.
Thus the normalized coefficient dominates that factor times a projection of trace tending to one.
Undo the congruence by \(A(r)^{\otimes q/2}\) and intersect the corresponding preimage with the typical spectral space for \(A(r)^{\otimes q}\).

At the far endpoint, or to the right of the interval of such slopes, choose a slightly smaller interior slope and reserve \(o(q)\) sites for the excess length.
For every \(\delta>0\) some \(i\) sees the spectral bottom of \(C_{i-1}\) on the support of \(H\) within \(\delta\) through \(b_i\).
Otherwise that low projection of \(H^2\) misses each successive \(b_i\) and hence \(H\), an impossibility.
Then \(a_j\) dominates a fixed nonzero positive multiple of \((r_0-\delta)^{j-2}K'\) for all \(j\ge2\) for a projection \(K'\).
Allow any one reserved site to carry the entire excess, retaining \(a_1\) elsewhere.
Summing gives the needed bound outside a trace tending to zero.
Use the same argument when \(t=1\) starting from all first coefficients.
Pass to the endpoint using the supporting-line inequalities.
A consequence would be a typical-value test on a single integral homogeneous coefficient, including each rational slope, without an optimization over low-rank approximants.
