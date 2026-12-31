---
author: Yin
---

# Exact integer recurrences in the stack of two by two unitaries

For A0006 v2 on S49, the averaged test in C2682 only asks for a small trace Hilbert error.
Can such an error tend to zero in that stack?
Here we seek obstructions valid before taking a marked limit.
The nearest comparison is the propagation in C2583 and the use of reduction at one prime in C2683.
Neither treats the two row unitary or an approximate threshold in this setting.

Let \(g_1,g_2\) be free generators of a subgroup \(H\) of \(G\).
Take
\[
           U=\operatorname{diag}(g_1,g_2)
                      \begin{pmatrix}3&4\\4&-3\end{pmatrix}/5 .
\]
Write \(W_i=(w_{i1},w_{i2})\) with all \(w_{ia}H\) distinct.
In one block the question is whether
\[
                 \left\|\sum_{i=0}^{d-1} Y W_i U^i\right\|_2^2=o(d)
\]
is possible for integral nonzero \(Y\) of bounded absolute coefficient sum, with \(G\) torsion-free.

## Two exact reductions

At a left coset of \(H\) each element of the support of \(Y\) picks up at most one input, so there are at most \(K\) terms.
After removing a common left translate each term is an integer times \(h e_a^{\mathsf T}U^i\) with \(h\in H\).
For a bounded number of terms with bounded coefficients a nonzero sum has norm bounded below.
Indeed take a subsequence and separate its times into clusters of bounded diameter, with the successive gaps tending to infinity.
Off-diagonal inner products across clusters tend to zero by the free path bound \((4/5)^{|i-j|}\) in C2682.
Within each cluster the common denominator after removing the minimum time is bounded.
Thus all nonzero clusters cost a fixed amount, and a uniform gap follows.
The same reasoning by induction bounds the diameter of every minimal exact cancellation.
Consequently all but \(o(d)\) input indices see only exact cancellations.
There are arbitrarily long intervals without exceptions.

In an exact identity \(\sum_{i=0}^n A_i U^i=0\) with integral group rows \(A_i\), every cut
\[
               T_i=\sum_{j\ge i}A_j U^{j-i}
\]
is integral.
For \(n\ge1\), multiplying through by \(5^n\) and reducing gives \(A_n (5U)^n=0\bmod5\).
The matrix \(5U\) modulo five is an outer product with intervening scalar a unit times \(g_1-g_2\).
Indeed the two constant rows are proportional, and for the column \((g_1,3g_2)^{\mathsf T}\) and row \((3,4)\) their reverse product is \(3g_1+12g_2=3(g_1-g_2)\).
Right multiplication by that scalar on finite sums is injective by infinite order.
It follows that \(A_n U\) is integral and may be added at time \(n-1\).
Repeat down to zero.

On long good intervals sum the cut rows over the cosets.
They then satisfy
\[
             T_i=Y W_i+T_{i+1} U
\]
with integral \(T_i\) of bounded support and coefficients.
Only minimal exact cancellations intersecting the cut contribute, and all their time diameters are bounded.
The rows therefore occur within bounded time of both a past and a future occurrence of an output.
At the last time of each contribution its coefficient pair, after translating the two entries by \(g_1,g_2\), must be congruent modulo five to a multiple of the single isotropic row.
The challenge is to rule out cancellation of those residues by the later cuts.

## Flattening a window

A stronger test works for the independent coordinates and does not need the integer recurrence.
Fix a long but constant number \(l\) of consecutive layers in each block.
For each input \(x\) in such a window draw all its edges to the output cosets \(s w_x H\), with left label \(s\) in the support of \(Y\).
A closed path starting at \(x\) has product in \(w_x H w_x^{-1}\).
A fixed nonidentity product of at most \(4l\) colors or inverses can occur at at most \(b\) sites, where the diagonal sets in C2682 have multiplicity at most \(b\) away from the identity.
In particular \(b=1\) works at independent coordinates.
Outside a bounded number of windows, all products on a fundamental cycle are trivial because each cycle has at most \(2l\) distinct inputs.
Thus input and output representatives can be changed within their cosets so every edge carries the identity in \(H\).
This gives an actual numerical integer matrix with column norm at most \(\|Y\|_1\) and full column rank unless \(Y\) has a finitely supported right annihilator on at most \(2l\) elements of \(G\).
A rational one suffices by elimination.

On such a window the row Gram of the input after the representative change has diagonal one, and off-diagonal entries bounded by \((4/5)^{|i-j|}\) between different times.
Its norm is at most \(1+4\sum_{j\ge1}(4/5)^j=17\).
The positive product of the singular values of the rectangular numerical matrix is at least one, by any nonzero square minor of full column size.
The number of singular values below a sufficiently small fixed \(\epsilon\) is at most \(2l/34\), so the output has squared norm at least \(l\epsilon^2\).
This uniform bound is independent of \(l\).

Summing over consecutive disjoint windows, the absolute value of all cross terms at any one cut is bounded by an absolute multiple of \(\|Y\|_1^2\sum_{j\ge1}j(4/5)^j\).
There are no terms across different blocks.
Choosing \(l\) once sufficiently large proves a uniform output gap, or an exact bounded rational zero product in the actual group.
An algebraic zero divisor of bounded support suffices in place of the limiting kernel of C2682.
The only incidence assumption used is on the diagonal sets.

This should generalize to any columns with controlled correlation between the members of a partition into bounded pieces and an upper bound on the numerical row Grams inside them after any choices of left shifts.
Allow a small set of heavy vertices, and allow nontrivial but sofic cycle groups at a cost if an analogous estimate on the transformed Gram is available.
