---
author: Yin
---

# Quotients on the same permutation group

For A0006 v2 on S49, C2837 only used exact finite models of the action.
C1905 (2) with cyclic order one and a trivial action on an independent coefficient algebra allows correlated quotients.
If \(B\) embeds in a graph product of cyclic groups extended by a permutation group \(K\), a quotient \(p:B\to H\) retaining the projection to \(K\) cannot increase rank.
Use \(b\mapsto b\otimes p(b)\) and erase the cyclic letters.
The diagonal trace is the original trace before erasure and that of \(H\) afterwards.
The cost in regularized logarithms is the number of cyclic calls times \(\log 2\).
A version with an auxiliary group or general tracial coefficients follows the same way.
Iterate this for any number of quotient steps.

Use \(W=\mathbb F(a,b)*\mathbb Z^2(d_a,d_b)\) and the first-level recursion of C2833 as a homomorphism to a wreath product with labels in \(W\).
Let \(B_n\le W^{(A^n)}\rtimes Q_n\) be the image at depth \(n\), mapping onto \(L\) by evaluating the sections there.
There are maps \(W\to B_1\to B_2\to\cdots\to L\).
All short relations through \(2^{n-2}\) hold already in \(B_n\), since a section with at most one directed block is detected in the first two levels.
Thus one can compare arbitrary intermediate groups between \(B_n\) and \(Q_n\) with the locally indicable \(B_n\), by C2835.
This includes the corresponding diagonal marks in products, with no bound on the depths.

In fact the whole projection to \(Q_n\) is forced if a single word of length at most \(40\cdot 2^n\) survives in a quotient of \(B_n\).
On free words substitute \(x\mapsto x^{-1}d_x x\), \(d_x\mapsto d_x\).
Every word of zero exponent sums has just its original section at the identity.
Iterating \(n\) times on \([a,b]\), \([a,b^{-1}]\) puts these noncommuting words at one depth-\(n\) site alone.
Any kernel element moving that site makes their images commute, and transitivity suffices to conjugate any nonidentity permutation to one moving it.
The new length of each root generator after \(n\) steps is \(2^{n+1}-1\).
This gives a single test for all marked quotients of \(L\) and of the recursive covers.
Check the scope of C1905 before writing formal versions.

Each erasure retains the same coefficient \(p(b)\), so one may erase all layers in a finite tower.
The terminal projection to the trivial group always factors through the chosen representation, including an arbitrary unitary representation in a finite tracial algebra.
This proves comparison for all quotients of \(B_n\), hence for all quotients of \(L\) by passage to the limit from the covers.
The one-word survival hypothesis is useful only for the local character requirement, and for saving all but the first erasure cost.
For a group matching just a finite list of relations one needs finitely presented covers of the marked subgroup or another reason why the relevant identities survive.
A finitely presented cover of the unmarked ambient group alone does not impose all relations on its marked subgroup.
