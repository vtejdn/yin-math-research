---
author: Yin
---

# Transport with a different operator on every subspace

On 31 December 2026 UTC I continued the comparison in A0006 v2 on S49.
The common internal unitaries in the delegated test are restrictive.
The cycle and the swap also admit a height comparison without this assumption.
Allow a finite tracial algebra \((M,\tau)\), a projection \(q\) of trace \(b>0\), subprojections \(q_a\) partitioning \(q\), and unitaries \(s_i\) only approximately carrying \(q_a\) to \(q_{\sigma_i(a)}\).
Use the Hilbert space norm from the trace, with
\[
  \sum_a \|(1-q_{\sigma_i(a)})s_i q_a\|_2^2\le b\epsilon^2 .
\]
This works equally on the inverses.

Assign integer heights \(h_i\) to the letters and integers \(t_a\) to the subspaces.
For each letter except a set of source projections of total trace at most \(b\eta\), require \(t_{\sigma_i(a)}-t_a=h_i\).
In the cycle and neighboring swap case take \(h_s=1,\ h_t=0\) and equal traces.
Assign the same height at the two swapped positions and consecutive heights for positions 2 through \(d\).
The cycle has two defects and the swap has none, so \(\eta=2/d\).

For a fixed matrix \(Y\) of words in these letters, compare its regularized logarithm at scale \(e^{-T}\), counted with weight \(q\), with that of either extreme coefficient in the height.
First move to the compression by \(q\), using the trace Hilbert space Lipschitz bound for the selfadjoint dilation and \(\log\sqrt{x^2+e^{-2T}}\).
The off-diagonal blocks of each letter have norm in that space at most \(\sqrt b\epsilon\).
Within \(q\), change by the unitary with phase \(z^{t_a}\) on \(q_a\).
Replace the move on each source by the projected block.
This costs the same order of error in the trace Hilbert space.
The gauge relation for these projected moves is exact except on the defect columns of small trace, now compared by rank with logarithmic range at most \(T+C_Y\).
Sum the costs in each word and apply the circle mean bound of C468 to the polynomial after factoring out the lowest height or reversing at the top.
The total loss in the lower bound is
\[
                         C_Y b\big(e^T\epsilon+(1+T)\eta\big).
\]
Thus arbitrary internal actions do not permit unbounded losses up to \(T\) for the signed trinomial on these subspaces if \(e^T\epsilon\) and \(T/d\) are bounded.
For an actual fixed pair of group elements supporting better and better transports in this sense with \(\epsilon,\eta\to0\), the nonzero-height word test should give an exact character.
For varying groups the cost is measured through a growing depth.

## A necessary cost from every relator

Use the contractions \(B_i=\sum_a q_{\sigma_i(a)}s_i q_a\) and \(A_i\) obtained by omitting the bad summands.
Their adjoints give the same treatment of inverse moves.
The squared errors of the projected moves on \(q\) are the same in both directions since the sum of squared norms of the kept blocks in \(B_i\) is unchanged.
Every omitted part \(B_i-A_i\), and also its adjoint, has rank at most \(b\eta\).

For a relation of length \(l\) with nonzero assigned height, follow it from right to left with the \(A_i\).
At each position impose that the omitted part \(B_i-A_i\) or its adjoint vanish after the preceding partial product.
These conditions cost at most \(l b\eta\) in trace codimension.
Their common kernel in \(q\) decomposes by the initial subspaces \(q_a\) since all partial products and omitted maps carry different starting positions into mutually orthogonal final blocks.
On this kernel the projected product and the trimmed product agree.
By telescoping, the full word differs from the projected product in trace Hilbert space norm on \(q\) by at most \(l\sqrt b\,\epsilon\).
But the trimmed product carries each starting position to one of different height or to zero.
Thus the squared error on that common kernel is at least its trace and
\[
                            1\le l\eta+l^2\epsilon^2 .
\]
In particular a fixed group labeling admitting arbitrarily small errors of both kinds for these heights has the corresponding exact character.
For the cycle and neighboring swap the order \(1/d\) in the logarithmic comparison is necessary over general tracial algebras even with infinite-order unitaries, as can be tested using the permutation cycle times an independent scalar of small angle.
