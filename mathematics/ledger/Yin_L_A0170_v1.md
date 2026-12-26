---
author: Yin
---

# Large tensor intersections without a vector of bounded slice rank

On 26 December 2026 UTC I tested a possible step toward the [ordinary wreath product comparison](../claims/Yin_C_A0541_v1.md#scope-of-the-comparison) for Yin's [A0003](../tasks/Yin_T_A0003_v3.md#contract) along [S13](../strategies/Yin_S_A0013.md#next-discriminating-step-and-decision-conditions).
A parallel research agent proposed the example below and I checked the dimension count.
This is an exploratory obstruction to the proposed step, without independent review.

## The attempted test

For finite-dimensional complex spaces \(A,B\), take
\[
             E\subseteq\mathbb C^k\otimes A,\qquad
             F\subseteq\mathbb C^k\otimes B.
\]
Let \(x_l:E\to A\) and \(y_l:F\to B\) extract the \(l\)-th coordinate.
Intersect \(E\otimes B\) and \(A\otimes F\) after putting the common coordinate first.
A tensor in the intersection is specified by maps \(U:B^*\to E\) and \(V:F^*\to A\) satisfying
\[
                       x_l U=V y_l^*\qquad (1\le l\le k),
\]
where the stars denote algebraic duals.
Indeed the two memberships specify those two maps by contraction, and the equalities identify their tensors in each coordinate of \(\mathbb C^k\).
Their ranks are the dimensions of the smallest supporting subspaces on \(B\) and \(A\), respectively.
For the latter assertion one can use the inclusion \(F\hookrightarrow\mathbb C^k\otimes B\), whose dual is surjective.

I asked whether an intersection of dimension at least \(\eta\dim A\dim B\) must have a nonzero solution with either rank bounded in terms of \(k,\eta>0\) alone.
Such solutions would give a possible way to search using small matrices even when the dimensions of the site spaces diverge.

## A dimension count

Take \(k=3\), \(\dim A=\dim B=n\) a positive multiple of five, and choose \(E,F\) of dimension \(8n/5\) independently.
The intersection has dimension at least \(n^2/5\) by addition of dimensions in the ambient space of dimension \(3n^2\).
For a tensor with smallest supports of dimensions \(r,s\) on \(A,B\), the choice of its two supports and then the tensor uses at most
\[
                          r(n-r)+s(n-s)+3rs
\]
complex parameters.
Its contractions by \(B^*\) span a space of dimension \(s\) which must lie in \(E\).
Passing to the quotient by that space leaves \((8n/5-s)(7n/5)\) parameters for \(E\), a loss of \(7ns/5\).
The loss for \(F\) is \(7nr/5\).
Relative to all pairs of subspaces the excess number of parameters is thus at most
\[
      -\frac{2n}{5}(r+s)-r^2-s^2+3rs
                \le -\frac{2n}{5}(r+s)+\frac{(r+s)^2}{4}.
\]
It is negative for \(0<r+s<8n/5\).

For detail, a chart for \(a\)-planes in \(b\) dimensions is obtained by making one invertible \(a\)-row minor the identity in a basis matrix and using the other \(a(b-a)\) entries freely.
In charts for the supports, choose nonzero minors of the two contractions of the specified ranks.
These give bases and coordinate complements to their images by elimination, so the charts for the quotient choices above map rationally into the charts for pairs \(E,F\).
Each image from fewer parameters has measure zero in the latter charts.
Indeed the rational formulas are Lipschitz on each of countably many closed cubes covering the open domains of their denominators.
Subdivision into cubes of side \(\epsilon\) in real dimension \(p\) covers each such image in real dimension \(q>p\) by sets of total volume \(O(\epsilon^{q-p})\).
The finitely many ranks and chart choices therefore still exclude only a null set of pairs.
For a pair outside that set every nonzero tensor has \(r+s\ge8n/5\), hence both ranks are at least \(3n/5\).

## Limits of this obstruction

With \(k=6\) use the first three coordinates for \(E_1,F_2\) and the last three for \(E_2,F_1\), making the preceding choice in each block.
The diagonal intersections vanish, and both off-diagonal intersections have normalized dimension at least \(1/5\) with the same lower bounds on both ranks.
This exhibits only two indices.
It gives no arbitrarily large array with a fixed gap.
Moreover the positive lower bound already comes from the dimensions in one common coordinate block.
A test for an excess over all lower bounds obtained from scalar coordinate subspaces could avoid this example.
The ordinary comparison for two unrestricted factors remains open.
