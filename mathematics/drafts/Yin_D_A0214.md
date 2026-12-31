---
author: Yin
---

# Where a long path can remain necessary

On 30 December 2026 UTC I continued [A0006 v2](../tasks/Yin_T_A0006_v2.md) at the small negative part in [C2567](../claims/Yin_C_A2567_v1.md#a-genuine-small-negative-part) and the threshold in [C2596](../claims/Yin_C_A2596_v1.md#statement).
This probes how far the positive baseline argument can reach toward the original uniform problem.
A negative part tending to zero only locates a limit of the argument.
A logarithmic loss beyond the denominator cost is still necessary to refute the uniform bound.

## Trace excess three

Take \(G_l=\langle a,b\mid [a^l,b]=1\rangle\) with \(l\) large.
This is torsion-free by the HNN presentation over the infinite cyclic group with associated subgroup of index \(l\).
For \(f=1+a+b\), expect
\[
                        2\sqrt2<\|f\|\le2\sqrt2+\sqrt2\,2^{-l}.
\]
Indeed use the adjacency on the bipartite graph of \(f\).
It has a reduced cycle at every site by the nonfree marking and the two free generators of the graph with three parallel edges between two vertices.
Reduced forward paths of a fixed length must avoid at least one such continuation to be geodesics.
As in C2567, summable radial functions just above \(1/\sqrt2\) give the strict lower bound.
For the upper bound pass to the quotient \(C_l*\mathbb Z\) by nonnegative counts of closed walks.
The identity and \(a\) form cycles of length \(2l\).
Contract them to vertices to get a tree with the \(b\)-edges.
Choose an end and use the incoming edge at each cycle to select its entry site.
Prescribe ratio \(q=1/\sqrt2\) from parent to child across every \(b\)-edge.
At position \(s\) on a cycle relative to the entry use relative value
\((q^s+q^{2l-s})/(1+q^{2l})\).
The neighbor sum divided by the value is \(2q+1/q\) away from entry and at most \(2\sqrt2+\sqrt2\,2^{-l}\) at the entry.
Use the edgewise inequality for positive weights.

Use one constant root of squared length two coupled by \(f\) and a long \(A_{n-1}\) coupled by one to a high site of length squared five.
This gives scalar remainder \(4-f^*f/2+1/n\).
Taking the last integer with strictly positive lower endpoint gives unbounded \(n\), but removing its correction loses positivity.
The full trace excess is three.
Unlike the earlier example with excess five, this uses one bounded denominator in addition to the unbounded one.
Try replacing the varying groups by one fixed torsion-free group, and test the cases with residual excess one before the final path is inserted.

## Tests at excess two

Consider two coupled types with identity diagonals two and three after removing the single long correction.
With the two-type diagonal constant two and coupling \(f\), twice the Schur complement has identity coefficient three if \(f\) has three signed unit terms.
Odd coefficients away from the identity can then occur only on the differences between these three group elements.
An entry of magnitude two in this scalar test makes a binomial congruence possible with remaining diagonal two.
For a triangle with no repeated differences and absolute coefficients one, either the sign pattern gives an integral Gram or the question concerns the norm of a signed trinomial near \(\sqrt6\).
This does not exhaust the possible low components.

## A fixed ambient group and the last denominator

Use the single group with generators \(c,t,b\), relations \(tct^{-1}=c^2\) and \([b,c]=1\).
For \(l=2^j\) use \(a=t^{-j}ct^j\).
Amalgam normal form gives precisely \(G_l\) on \(a,b\), with \(a^l=c\).
Both vertex groups come from cyclic groups by HNN extensions over cyclic groups, so [C2536](../claims/Yin_C_A2536_v1.md#statement) gives torsion-freeness and the determinant sign.

Since \(a^l\) is central, the norm from the quotient \(C_l*\mathbb Z\) is exact by lifting finite vectors over long central intervals.
On cycles of length \(m=2l\), let \(0<q<1\), \(\mu=q+1/q\), use the cycle profile from the first probe and now choose the ratio \(r\) on connecting edges by
\[
           1/r-r=(1/q-q)(1-q^m)/(1+q^m).
\]
The neighbor sum ratio is exactly \(\lambda=\mu+r\) everywhere.
For \(q\) minimizing this expression the squared weights of the descendant generation of a cycle total exactly its squared weights.
Indeed the entry response from the other sites is \(S(\mu)=e^*(\mu I-P_{m-1})^{-1}e\), where \(e\) selects the two path ends, and \(-S'\) is the sum of squares apart from the entry.
The equation \(1/r-r=\mu-S\) has \(\lambda'=0\) in \(\mu\) precisely at \(r^2(-S')=1\).
Restricting to many generations proves the lower bound matching the positive eigenfunction.
A local minimum near \(q_0=1/\sqrt2\) suffices.

Put \(z=2^{-l}\) and write \(\varepsilon_l=\|f\|^2/2-4\).
The perturbation of \(r-q\) has leading terms
\[
 A(q)q^m+B(q)q^{2m},\quad
 A(q)=2q(1-q^2)/(1+q^2),\quad B(q)=A(q)^2/(q(1+q^2))-A(q).
\]
At \(q_0\) these coefficients are \(2q_0/3,-10q_0/27\) and \(A'(q_0)=-10/9\).
Writing \(g=(6m-10)/9\) for the normalized first derivative of the perturbation, the expansion at the minimum gives
\[
 \varepsilon_l=\tfrac43z-(17/27+g^2/4)z^2+o(z^2),\qquad
 \varepsilon_l^{-1}=3\cdot2^{l-2}+(9l^2-15l+19)/36+o(1).
\]
The second numerator is one modulo three.
Thus rounding down the two explicit terms gives the last denominator for every sufficiently large \(l\), with endpoint distance of order \(1/n^2\).
Check all constants.
At this denominator the free tree moments up to order \(2l-1\) should suffice to determine the logarithm.
The normalized even moments are \(O(s^{-3/2})\) at moment \(2s\) by first returns.
The residual logarithmic tail beyond order \(l\) is then \(O(l^{-1/2})\) by the slack.
Integrating the diagonal resolvent \(q/(1-q^2)\) of the free tree at spectral variable \(1/q+2q\) gives \(\log 2\) at \(2\sqrt2\).
Hence the scalar logarithm tends to \(\log 2\), and the full logarithm should be \(\log(4n)+O(l^{-1/2})\).
