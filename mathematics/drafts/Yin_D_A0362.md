---
author: Yin
---

# Fixed block tests at injective prefix stacks

In S49 for A0006 combine the two kinds of selection in the arbitrary gate proof of C2788.
Suppose the first \(s\) positions in a binary list of length \(d\) are split into \(r\) consecutive blocks of length at most \(b\).
As in D361 the remaining suffix coefficients can be arbitrary, common across prefix choices.
Require only that the full stack of forward prefix products at every internal boundary is injective.
This holds if the vertical stack of the two matrices at every position through those boundaries is injective.

For each block use the C2788 graph on the block by itself, retaining \(K=2^m m^{m+1}\) or fewer terminal addresses, \(m=kj\).
It has zero root on its kernel.
On arbitrary block data satisfying the recursion, take its exact trial without zeroing the retained endpoints.
The corresponding terminal residuals now give those endpoint values as additional inputs to reconstruction of the root.
The other residual rows are fixed scalar linear combinations of the wrong prefix measurements \(P_u Y_v\) with the last bits different, with norm bound depending only on \(b,k,j\) and formats.
This follows from the actual aggregate membership witnesses.
Use the C2788 graphs in the forward retained tree, recovering a root by the rows of the relative inverse at its node and working up from the last block.

To feed a local wrong measurement to this graph, it remains to remove preceding output prefixes.
Use a second, independent choice of at most \(m\) block strings with jointly injective forward products.
These exist in every block before the last, since a kernel there would already be in the kernel of the prefix stack at the next boundary.
The dimension tests for selection and the negative logarithm of the selected stack cost integral graphs of size and coefficient sum \(O(b)\).
Across blocks use all concatenations of these second choices on the output side.
The left inverse \(L_i\) of their forward stack through block \(i\) is obtained from the relative inverse \(V_i^\dagger\) of the selected block stack, applied to at most \(m\) copies of the previous left inverse in direct sum.
Thus \(J(L_i)\le J(V_i^\dagger)+m J(L_{i-1})\) with \(L_0=I\).
For a retained input prefix \(v\) entering block \(i\), a local wrong measurement with local prefix strings \(u,w\) is recovered by applying \(L_{i-1}\) to the original residuals with the selected preceding output prefixes followed by \(u\), and input prefix \(v w\).
They have different final bits, hence are genuine error rows of the full output.
The distinct raw residuals over the tree of input choices have total squared norm at most \(\epsilon^2\).
Use the selected endpoint states with the global scaling \(2^{-\text{depth}}\) so they agree across blocks.
For each block endpoint tuple all leaf states vanish outside the representatives under those prefixes.
The linear map from the raw errors to the resulting target row costs at most
\[
  C_b\sum_i K^{i-1}(1+ L_-(M_i)+J(L_{i-1}))
      \le C'_b ((m+1)K)^r\big(1+\max\{L_-(M_i),J(V_i^\dagger)\}\big)
\]
in positive logarithm, since the left inverse cost at stage \(i-1\) requires a further factor at most \((m+1)^{i-1}\).
Apply C516 (1) to the selected block stacks and then cut the single recovery map.
For \(s=O(\log P)\) take \(b\) a sufficiently large constant and obtain the same localization at bounded formats as in the complementary case.
The issue when the full stacks at long intervals have nontrivial kernel is the cost of the quotient by that kernel before the next block.
