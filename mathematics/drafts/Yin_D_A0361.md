---
author: Yin
---

# Fixed size tests after selecting short pieces of addresses

Use the complementary gates of C2787 along S49 for A0006.
There is no sign hypothesis on the coefficient group.
Divide the \(d\) bits into \(r=\lceil d/b\rceil\) blocks of bounded length \(b\).
For each block separately use the selection in C2787 to keep at most \(m=kj\) strings with reversed products having zero common kernel.
In the failed rank case one has a bounded-size integral witness on that block.
At each prefix reached in this pruned tree, a local graph system \(D_i\) for the next block takes its starting state as input and requests all the chosen terminal values to be zero.
Its kernel has zero starting state by the block selection.
Use the C2787 trial along each selected path, with states weighted by \(2^{-\mathrm{depth}}\) globally.
The terminal rows are now outputs equal to the selected states at the next level of the pruned tree.
All other residuals over that tree have squared trace norm at most a constant depending on the block length, dimensions and denominator times \(\epsilon^2\), or even this bound per starting node.
Let \(\Lambda\) be the representatives of the at most \(m^r\) retained leaves.
For the horizontal stack outside \(\Lambda\) the last terminal rows vanish.
Thus the input is computed from all local errors by at most \(r\) layers of the operators that take the initial coordinates after \(D_i^\dagger\).
Truncate these relative inverses at \(e^s\).
Their discarded ranks add with multiplicity at most \(m^{i-1}\) at block \(i\), measured on the right, with no bound needed on intermediate variables.
The kept composition has norm at most \(\sqrt{r+1}e^{rs}\) on the sum of residual rows.
The input is a contraction.
Hence
\[
  \sum_{\lambda\notin\Lambda}\|X_\lambda\|_2^2
       \le \sum_{i=1}^r m^{i-1}b_{D_i}(e^{-s})
                           +C_b(r+1)^2 m^r e^{2rs}\epsilon^2 .
\]
Choose \(s=a/(2r)\) at accuracy \(e^{-a}\).
The integrated cost is \(O_b(r^2 m^r(1+\max_i L_-(D_i)))\).
Thus if \(d\le C\log P\), an input of trace at least \(cP^{-1+\eta}\) at depth \(a=c'P\), spread on cosets each of trace \(O(P^{-1+\eta-\theta})\) for some \(\theta>0\), forces a bounded-format rank failure or an actual uniform logarithmic failure on the coefficient groups.
Indeed choose the fixed \(b\) so large that \(m^r=O(P^\delta)\) with \(0<\delta<\min(\eta,\theta)\).
One of only \(O(\log P)\) fixed-size tests must have loss of order at least \(P^{\eta-\delta}/(1+\log P)^2\).
A single such simulation produces this localization on the actual coefficients, without a sign assumption and without assuming a lower bound to reach the conclusion.
This tests output, and does not guarantee distinct target labels in a cancellation using repeated labels.

Use the entire product of the linear reconstruction maps instead of cutting each inverse separately.
Each layer is a direct sum of selected-coordinate compressions of \(M_i^\dagger\), one per parent and an identity on the earlier errors, up to permutations.
Hence the total positive logarithm is at most \(\sum_i m^{i-1}L_-(M_i)\) by C1312.
A given residual can occur at most \(m\) times at the same prefix.
Summing the errors in C2787 (4) over the actual prefixes at each depth, the scaling pays for all of them at once.
Thus the input is reconstructed from error of squared norm at most \(C m\epsilon^2\) independently of the depth.
Cut the single product at \(e^{a/2}\).
Integrating then costs only \(C m+2\sum_i m^{i-1}L_-(M_i)\).

Moreover stop at any depth \(s\le d\), declaring all labels under the retained prefixes exceptional.
For targets of squared trace mass at most \(C 2^{-d}\) per address, their cost is at most \(C m^r 2^{-s}\) with \(r=\lceil s/b\rceil\).
It suffices to take just \(s=O(\log P)\), provided there are that many bits or the equivalent power spread in the available prefixes.
No upper bound on the full word length is then required.
Only the first \(s\) positions need rational formats or complementation, since later gates enter the starting states on the depth \(s\) frontier without any interrogation.
