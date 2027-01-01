---
author: Yin
---

# Recovering a short test from one output on binary addresses

For A0006 along S49, D358 controls products in a general ordered address group at the cost of the positive logarithm of the full stack.
Here use the actual free binary words of C491 and complementary factors depending on the position, in the order of the word rather than its reverse.
The input \(Z_v\) may vary arbitrarily with the address as in C1371, **even with repeated labels and colliding differences**, with all label cosets of C1574.
No positive logarithm of the path products is required.

For \(u\) of length \(d\), use \(P_u=T_{1,u_1}\cdots T_{d,u_d}\) with \(T_{i,0}+T_{i,1}=I\).
Use \(Y=\sum_{u,v} h u x v^{-1} h^{-1} P_u Z_v\) and targets \(A=\sum_\lambda\lambda\pi_\lambda p\).
For a prefix \(v\) of length \(r\) let
\[
   Y_{v,\lambda}=\sum_{w:\ |w|=d-r,\ \lambda_{vw}=\lambda}
      T_{r+1,w_1}\cdots T_{d,w_{d-r}}\, g'_{vw} c_{vw} Z_{vw}.
\]
Thus the root is the corresponding coefficient of the base part, close to \(X_\lambda=\pi_\lambda p\).
For \(u,v\) of length \(r\) ending in different letters, the row at \(h(uv^{-1})h^{-1}\lambda B_0\) has coefficient \(P_u Y_{v,\lambda}\), since precisely the same arbitrary suffix cancels.
Summing on the first \(r-1\) bits of \(u\), the prefixes add to the identity.
Thus \(E_{v,\lambda}=T_{r,1-v_r}Y_{v,\lambda}\) has total squared error in \(\lambda\) at most \(2^{r-1}\epsilon^2\).
For a parent and its two children,
\[
   Y_{v,\lambda}=T_{r+1,0} Y_{v0,\lambda}+T_{r+1,1}Y_{v1,\lambda}.
\]
Therefore the sum \(S_{v,\lambda}=Y_{v0,\lambda}+Y_{v1,\lambda}\) differs from the parent by \(E_{v0,\lambda}+E_{v1,\lambda}\).
Also \(Y_{vb,\lambda}-T_{r+1,b}S_{v,\lambda}=E_{vb,\lambda}-E_{v(1-b),\lambda}\).
Both are small without multiplying errors by unbounded coefficients.

The reverse products \(R_u=T_{d,u_d}\cdots T_{1,u_1}\) sum to the identity.
At matrix width \(k\) and rank denominator \(j\) a sublist of at most \(kj\) products has zero common kernel.
Each rank check uses the graph of a stack of at most \(kj\) of these products, so a failed drop gives a short integral nullity test.
For the selected leaves build an integral system over \(H\) imposing initial value \(X\), parent equal to the intermediate sum variable, next child equal to the chosen gate applied to that variable, and last value zero.
Impose each gate by an exact rational graph with its auxiliary variables.
The exact kernel has zero initial value by injectivity of the selected stack.
On all labels outside the representatives of the selected leaves, use the actual intermediate variables above and the root comparison.
The last value is already zero on these labels.
All errors together cost \(C_{k,j} 2^d\epsilon^2\), with matrices of size and coefficient sum \(O_{k,j}(d)\) and bounded scalar entries.
Horizontally stack the inputs \(\pi_\lambda p\) outside the selected labels.
Their norm is at most one by orthogonality and their squared trace norm is at least \(\mathrm t p-\sum_{\lambda\in\Lambda}\mathrm t\pi_\lambda\).
The stack equals the initial projection of the relative inverse of the integral system applied to the error, in the sense of selecting its initial coordinates.
A single positive singular cut gives
\[
     \mathrm t p-\sum_{\lambda\in\Lambda}\mathrm t\pi_\lambda
        \le b_M(t)+C_{k,j} 2^d \epsilon^2/t^2 .
\]
This handles all labels simultaneously with the same \(M\), so the area in the logarithmic error is \(O_{k,j}(d+L_-(M))\).
The sign on the coefficient group bounds this by \(O_{k,j}(d)\).
This test needs no fixed input across addresses, bounded gates, positive moments, price on the stack, or order on the labels.
The orientation and independence from earlier bits are essential to this proof.
