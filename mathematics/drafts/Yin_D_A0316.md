---
author: Yin
---

# Differentiating a relation on several cosets

On 31 December 2026 UTC I continued A0006 v2 on S49.
C2746 treats free subgroups and D315 treats amenable ones.
For an arbitrary locally indicable \(J\), the subgroup intersection theorem and C1432 suggest differentiating in free variables indexed by the cosets.
This should retain tensor information even for unbounded entries.

## Starting with two cosets

Use \(H_1,H_2\le J\), positions \(g_iH_i\), and \(x\in D_J\).
Over \(J\) take two free groups freely generated separately at all cosets of each \(H_i\), with the two factors commuting and \(J\) acting by permutation.
The resulting semidirect product is locally indicable, as are all subgroups.
Write \(t_i\) for the generator at \(H_i\), and \(u_i=g_i t_i g_i^{-1}\).
Form \(\Delta_i(x)=u_i x-x t_i\).
The maps commute.
A sum of coset contributions is killed by \(\Delta_1\Delta_2\).

First form \(W=F_{J/H_1}\rtimes J=\langle J,t_1\mid[t_1,H_1]\rangle\).
The condition \(\Delta_2(\Delta_1 x)=0\) says that after left translation by \(g_2^{-1}\), the element \(\Delta_1 x\) is over the group \(B=F_{J/H_1}\rtimes H_2\), by the intersection of vertex stabilizers.
Thus it lies in \(D_B\) after that translation by C158 v3.
This remains true under suitable replacement of division rings by the coefficient rings of all larger torsion-free groups.

Use the derivation on \(D_W\) zero on \(D_J\) and with
\[
                 \partial t_1=1\otimes 1\quad\text{in}\quad
                    D_W\otimes_{D_{H_1}} D_W .
\]
It preserves the defining relations and extends by universal localization C398.
Consequently
\[
              \partial(\Delta_1 x)
                 =g_1\otimes g_1^{-1}x-x\otimes 1 .
\]
On \(D_B\) the derivative is in the sum of the spaces \(D_B h\otimes h^{-1}D_B\) for \(h\in J\), since the group generators are in \(H_2\) and the free letters \(h t_1 h^{-1}\).
By C1432 multiplication on \(D_B\otimes_{D_{H_2}}D_J\) and in the opposite order is injective.
Projecting the outer coefficients \(D_B\) onto \(D_{H_2}\) on the appropriate sides should give
\[
     g_1\otimes g_1^{-1}x-x\otimes1
          \in\sum_{h\in J}g_2 D_{H_2} h\otimes_{D_{H_1}} h^{-1}D_{H_2}.
\]
The right side splits according to \(H_2\backslash J/H_1\).
Analyzing the two corners of this simple tensor difference should recover \(x\in g_1D_{H_1}+g_2D_{H_2}\).
The main question is how to repeat this comparison for a finite union of more cosets without assuming independent translations of the involved overgroup coefficients.

## A single map on the second tensor factor suffices

Suppose \(J\) is locally indicable.
After translating the two cosets choose \(g_1,g_2\) in \(J\), replacing the subgroups by their intersections with \(J\).
For a coset missing \(J\), the two positions of its lamps belong to distinct \(J\)-orbits.
Putting it last forces the argument of that difference to vanish by its bounded transform, since no label can identify the two lamps.
For both nonempty intersections use the derivative calculation above.

Write \(K=D_{H_1}\), \(E=D_{H_1\cap H_2}\).
C1432 in \(W\) makes the sum \(K h^{-1}D_B\) direct by double cosets, and on the identity double coset it gives \(K D_B=K\otimes_E D_B\).
Take a left \(E\)-linear map \(D_B\to E\) fixing \(1\), and use it in the second factor to define a left \(K\)-linear retraction \(\phi:D_W\to K\) vanishing on all the other double coset summands, extending over a complement.
For every \(h\in J\) one has \(\phi(h^{-1}D_B)\subset h^{-1}D_B\), since a nonzero image requires \(h^{-1}=k b\) with \(k\in H_1,\ b\in B\), giving image in \(kE\).
Contract the derivative by \(u\otimes v\mapsto u\phi(v)\).
The result is
\[
                  g_1\phi(g_1^{-1}x)-x\in g_2 D_B\cap D_J
                                  =g_2 D_{H_2}.
\]
This handles any two cosets with arbitrary affiliated coefficients when \(x\) is rational on a locally indicable subgroup.
After free and amenable terms, two locally indicable terms and one unrestricted last term can therefore be retained in the additive relations.
For more cosets this same proof would require a retraction compatible with several subgroups simultaneously.

## Arbitrarily many translates of both subgroups

Take \(x\in D_J\) with \(J\) locally indicable, carried on \(\sum_{i=1}^r a_i U_H+\sum_{j=1}^m b_j U_K\), initially with \(G=J\).
Take the first letters \(t\) at \(H\), \(u_i\) at the distinct cosets \(a_iH\), in \(W=M\rtimes J\) for the free group \(M\) on the cosets.
Write \(B=M\rtimes K\).
Choose \(p_0=1,p_1,\ldots,p_r\in D_M\) with \(\sum p_l u_i^l=0\) for all \(i\) using invertibility of a free Vandermonde matrix.
Then
\[
                         y=\sum_l p_l x t^l\in\sum_j b_j U_B .
\]
The right side is stable under left \(D_M\) since \(J\) normalizes \(M\).
The tensor injection of C1596 gives \(y\in\sum b_j D_B\).
Apply the derivative of \(t\) to both expressions for \(y\).
Use the retraction \(\phi\) above, arranging \(\phi(t^k)=0\) for \(1\le k<r\) by independence over the intersection group.
Contract on the second factor.
The terms from differentiating \(p_l\) land in \(\sum D_M a_i D_H\), and those from differentiating \(t^l\) leave exactly \(\sum_{l\ge1}p_l x t^{l-1}\).
The right side lands in \(\sum b_j D_B\).
Multiplying on the right by \(t\) preserves the two sums, since \(a_i D_H t=u_i a_i D_H\).
Subtract from \(y\) to get
\[
                          x\in\sum_i D_M a_i D_H+\sum_j b_j D_B .
\]

## Removing the independent free coefficients

Write the first sum as \(\sum p_s z_s\), with \(p_s\) in \(D_M\), and \(z_s\in\sum a_i D_H\).
Use a complex basis of the span of the \(p_s\) together with \(1\), starting with \(1\).
Repeat the resulting relation on arbitrarily many independent copies of \(M\) over \(J\) in one free product of the lamps with the diagonal permutation action.
Only the \(p_s\) change on the left since every \(z_s\) lies in \(D_J\).
The matrix of copies of the independent basis elements has full column rank.
Indeed if the rows so far have smaller rank choose a nonzero annihilating column over their division ring.
A row in the next free copy cannot annihilate it by the tensor injection for disjoint free factors in C1432.
Invert the resulting square matrix on the left since \(\sum b_j D_{B'}\) is stable by these left coefficients.
Thus \(x-z_0\in D_J\cap\sum b_j D_{B'}\), where \(z_0\) is the coefficient at the first basis element and \(B'\) uses the enlarged lamps with \(K\).
Use C1931 and C1596 again to conclude \(x-z_0\in\sum b_j D_K\).
This gives arbitrary finite sums in the two subgroup directions.
For \(G\) larger, use the whole \(G/H\) as basis and handle those \(u_i\) in other \(J\)-orbits by assigning their stable letter derivative zero.
The intersections with the second family are always obtained by C1931 at the first stage.
