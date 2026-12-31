---
author: Yin
---

# Exact recursion when the value at the root is fixed

For A0006 v2 on S49 and S110, use the tree of D331 with \(P=1+a-b\).
Measure the minimum energy \(\langle C P y,P y\rangle\) with root value one and depth bounded, where \(0\le C\le1\) is over the base subgroup \(H\).
Finite support or square summability gives the same infimum since all infinite sibling arrays are in the same Hilbert spaces and the energy is continuous.
For the scalar tests of C2212 (3), take \(C=d_i\).
The energy is then the infimum of a sum of squares against group-ring columns using the projection formula on \(\ker L_i\).
Thus the numerical tests need only finite integer inputs, with a nonzero root value used as denominator.

One branch at a site of value one costs \(u_0=\tau C\) at depth zero.
For an additional generation, the next child sites all cost \(2u\) per unit squared value before summing them into the current coset.
At its incoming point there are two children per point, elsewhere three.
For desired total output \(z\) in the coset, the least cost is therefore
\[
        \langle C z,z\rangle+u|z(1)-1|^2
                         +t\sum_{h\ne1}|z(h)|^2,\qquad t=2u/3 .
\]
The sign of the parent is absorbed by changing the variables in this branch.
At fixed \(z(1)\), the sum with \(C+t\) minimizes by the inverse vector at the identity.
The remaining scalar minimization gives
\[
              \frac{u_{n+1}}{u_n}
                     =\frac{1-r(t_n)}{1+r(t_n)/2},\qquad
       t_n=2u_n/3,\quad r(t)=\tau\frac{t}{C+t}.
\]
The total cost at the root is \(3u_n\).

When \(C\ne0\), the logarithmic decrements \(\Delta_n=\log(u_n/u_{n+1})\) are positive and decreasing.
The integral of \(r(t)\,dt/t\) from zero to \(t_0\) is between the left and right sums \(\sum \Delta_n r(t_{n+1})\) and \(\sum\Delta_n r(t_n)\), differing by at most \(\Delta_0\).
The integral is \(-\tau\log C+\log u_0+O(1)\) by the two bounds on \(\tau\log(C+t_0)\), and \(\Delta_0\le -\log u_0+O(1)\).
This gives exact finiteness through \(\sum\Delta_n^2\), with linear comparison if one uses \(\sum\Delta_n\min(1,\Delta_n)\).
In particular the root energy must decay more slowly than \(\exp(-c\sqrt n)\) for every \(c>0\) when the determinant is finite.
This is a numerical problem on finite group-ring columns with no restriction on the size of one branching layer.
