---
author: Yin
---

# Separating arbitrary affiliated coefficients on two subgroups

For A0006 v2 on S49, C2752 lets us choose rational solutions on all the prescribed subgroups.
To retain the dimension of a homogeneous solution with arbitrary affiliated entries, I instead test whether relations among the entries are generated through the intersections.

Suppose \(H,K\le J\) with \(J\) locally indicable.
Want
\[
           D_J U_K\cap D_J U_H=D_J U_{K\cap H}
\]
with sums of products understood.
For \(y_a\in U_K\) left independent over \(D_K\) modulo \(D_K U_{K\cap H}\), I claim that they are left independent over \(D_J\) modulo \(D_J U_H\).
This gives also the tensor relation statement by C1596.

Indeed a putative dependence can be multiplied on the right by \(N\) new letters \(t_l\) centralizing \(H\), one in each free orbit \(J/H\).
The right side now lies in the span over \(D_W\) of the same finite list of \(U_H\) elements, where \(W=M\rtimes J\).
For \(N\) larger than its length we get a nonzero left dependence over \(D_W\) between the \(y_a t_l\).
They lie in \(U_B\) for \(B=M\rtimes K\), so use C1596 to get a dependence with coefficients in \(D_B\).
Now differentiate at each \(t_l\) in the graph for \(B\) with full vertex \(U_K\) and full affiliated edges, using C398.
The derivative of the rational coefficients has rational left factors.
Take the quotient of \(U_B\) by \(D_B U_{K\cap H}\) on the first tensor factor.
All but the derivatives of the last letters vanish.
Hence each selected coefficient combination of the \(y_a\) lies in \(D_B U_{K\cap H}\), by the tensor with the unit over the full affiliated edge.
Use regularity or a left linear retraction to see this.
By C1596 with \(K\le B\) that contradicts the independence assumption.

For multiple directions there is an obstacle to iteration.
The new right sides can involve arbitrary affiliated operators over the enlarged smaller subgroups \(M\rtimes(K\cap H_i)\), on which the derivation need not be defined.
I am testing whether several commuting families of free letters or restrictions to square summable functions can avoid this loss.
