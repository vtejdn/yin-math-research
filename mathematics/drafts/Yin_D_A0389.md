---
author: Yin
---

# An augmented kernel bound inside every overgroup

On S49 for A0006 v2, can different bounded diagonal blocks escape C2814 by moving all the modular rank losses of C2815 to a separate auxiliary matrix with finite rational inverse?
Use first the original binomial weights or the equal weights and \(p\mid Q,\ p\nmid D_0\).
Every grid weight is then a unit at \(p\).
After eliminating the other tables over \(\mathbb Z_{(p)}H\) the matrix mod \(p\) has top row \((0,V_g)\) and bottom row \((U_g,*)\).
The Schur identity implies \(U_g V_g\) is a unit multiple of \((1-z)D\) modulo \(p\), so \(V_g\) is injective on finite group-ring columns.
Thus the kernel has outer coordinate zero and inner coordinate in \(\ker U_g\).
Measure the dimension of the augmentation of this finite group-ring kernel over \(\mathbb F_p\).
Embedding into any overgroup preserves that dimension by splitting input columns according to right cosets of the subgroup.
Invertible changes integral at \(p\) in both directions preserve it as well.

Suppose the auxiliary block \(B\) is a separate direct summand invertible over \(\mathbb QG\).
C2814 (5) with \(m=0\) gives \(p X^{-1}\in W_{\mathbb Z_{(p)}}(H)\).
After the changes of basis the same holds for \(p B^{-1}\), which is then integral at \(p\) by C2797.
Consequently the augmentation of the group-ring kernel of \(B\) modulo \(p\) contains the entire modular kernel of its augmentation.
Indeed the columns of \(p B^{-1}\) lie in the former kernel modulo \(p\).
Every augmented vector \(v\) with \(\epsilon(B)v=0\bmod p\) lifts from those columns since \(\epsilon(B)v/p\) is integral at \(p\) for any integral lift.
Thus the rank loss that can be charged to \(B\) is at most the dimension observed on the input side.

## Reserving one spatial coordinate

Choose the directions of C1108 and C2801 with the first spatial coordinate zero in every color and use the original choices in the other nineteen coordinates.
A short cycle has a constant first coordinate.
This costs one extra factor \(P\) in the expected deleted line estimate, still giving \(o(P^8)\).
Omit motions in this coordinate in every route.
The auxiliary positions use the same value of this coordinate as the lines they serve.
Thus one can send \(z\) and all the \(b\)-edges to zero in \(\mathbb Z\), and the \(a\)-edges to any fixed function of the block and the first spatial coordinate.
Send the line edge to the negative of that value at the left block and the auxiliary edges accordingly, using the left label for this value and zero on the right.

Using this character, the rank of \(U_g\) over \(\mathbb F_p(x)\) can be made at least \(3 S s^{21}\).
Take the first block unchanged and two other blocks, each marked by the indicator of its own disjoint interval of first coordinates of length \(2s-1\) outside the grid but below \(p\).
After shifting the outputs back to the source sheet, subtract the unmarked block from each marked block.
This selects precisely the two intervals with a nonzero scalar factor.
The degree \(2s-2\) grid polynomials are independent on each interval, and the unmarked block still has all the grid columns.
Therefore the augmented dimension of the kernel of \(U_g\) is at most \(m_g-3 S s^{21}\) by specialization of any independent augmented kernel vectors.
The ordinary rank drop is at least \(m_g-2 S s^{21}-O(SP^9)\), leaving a positive difference.
This would exclude arbitrary dissimilar bounded blocks together with a separate unrestricted rational unit even in an arbitrary overgroup.

## Many bands simultaneously on both sides

Use \(\tau(y_1)=\lfloor y_1/(2s-1)\rfloor\) and send both point edges at block \(\rho\) to \(\rho\tau(y_1)\).
Assign each auxiliary endpoint the same value as its block and frozen coordinate determine.
Every line shift is \((v-u)\tau(y_1)\).
After undoing the sheet shifts one gets a Vandermonde matrix on \(\rho\in[R]\) with nodes \(x^{\pm j}\) indexed by the bands.
There are fewer than \(R\) bands eventually since \(P/s=O(P^{10^{-9}})\).
Each full band inside \([p]\) gives \(S s^{d+1}\) independent outputs for \(U_g\) by using all the grid values in the other coordinates, and likewise for the transpose of \(V_g\) when the grid weights are units.
Consequently the finite-kernel deficit exceeds \(c (P/s) S s^{d+1}\) per copy on either side.
A rational unit in the first diagonal block of either triangular orientation is controlled by one of the two intersections, including with arbitrary couplings on its side.
