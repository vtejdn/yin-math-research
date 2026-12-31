---
author: Yin
---

# Repeated phases and the two boundary sums of a closed walk

On 30 December 2026 UTC I continued A0006 v2 on S49.
C2470 and C2625 compare ranks with a repeated lamp, but the free logarithmic comparison in C2471 bounds the repeated logarithm only from above, even at full rank.
I ask when an independent phase on each side has the same singular law as a repeated one.
The aim is to bound the omitted negative logarithm at full rank without paying for the whole logarithms of either coefficient.

## The independent calculation

For bounded scalar convolutions \(A,B\) on \(G\) put \(M=A\oplus B\).
Use the regular trace summed on matrix diagonals.
Write \(\Phi_T(a)=\mathrm t\log(I+aT^*T)\) and let \(U,V\) be independent phase fields on the sites.
For \(D=AU-VB\) at any \(a>0\) use the positive form on two columns
\[
  \operatorname{diag}(\delta,1)+h[1,-U]^*[1,-U]+a[A,-VB]^*[A,-VB].
\]
As \(h\) increases without bound, subtracting \(\log h\) from its trace logarithm leaves \(\tau\log(1+\delta+aD^*D)\) by the change of variables \((x,y)\mapsto(x+Uy,y)\) and Schur elimination.
Take \(\delta>0\) first.
Apply C2449 (1) with two independent rows of length two.
With \(x=hs,\ s,t\in(0,1]\) the comparison infimum after subtraction is over
\[
 \log\frac{(\delta+x)(1+x)}{xt}+
 \Phi_A(at/(\delta+x))+\Phi_B(at/(1+x)).
\]
For \(0<\delta\le1,\ \lambda=t/(1+x)\le1\) this is at least \(-\log\lambda+\Phi_M(a\lambda)\).
Consequently
\[
 \Phi_D(a)\ge\int_0^1\log(1+a\mu_M(v)^2)\,dv-4\log2
\]
by integrating the pointwise lower bound with one factor of \(\lambda\).
The opposite pointwise singular value comparison \(\mu_D(v)\le2\mu_M(v)\) follows from the factorization by a row and a column of norm \(\sqrt2\).
This gives rank \(\min(1,r(M))\) and absolute integral distance at most \(4\log2\) on that interval for the decreasing logarithms.
The bound follows by taking the positive and negative differences at finite \(a\), then passing to the limit.
This treatment of both random rows in one form avoids conditioning on arbitrary background weights.

## Circulations

Use the bipartite graph on column and row copies of \(G\), with one color per coefficient and an edge \(x\to sx\) for each group element in its support.
Every closed walk defines signed integer edge counts with zero total at each row and column.
Let \(n\) be the column totals on color \(A\), and \(m\) the row totals on color \(A\).
Under repetition, the walk survives phase integration just when \(n=m\).
With independent fields it survives just when \(n=m=0\).
Thus the laws agree if within each connected component there is no nonzero common vector \(n=m\) which occurs.
This allows coefficients in a common coset \(aH\) avoiding the identity.
More generally, on the full graph, the \(n\) possible for color \(A\) alone are the kernel of
\[
   \mathbb Z^{(G)}\longrightarrow\mathbb Z^{(H\backslash G)},\qquad
       x\longmapsto[Hx]-[Ha^{-1}x],\qquad
       H=\langle S_A^{-1}S_A\rangle,\quad a\in S_A .
\]
Each monochromatic component has equal total row and column contributions, and conversely these totals suffice by finite paths.
For joint connected support the criterion is zero intersection of the two kernels.
One side vanishes when contracting the monochromatic components in the graph with additional edges \(x\to x\) gives a forest.
In particular that side can lie in \(aH\) with \(\langle a,H\rangle=\langle a\rangle*H\) and \(a\) of infinite order.
There is no condition on the other coefficient in this case.
The group and both supports are fixed as the individual coefficients vary.
For nonnegative coefficients with the sign chosen so that the two colors add, excess surviving walks have positive weight, giving necessity for equality of laws for all coefficients.

## What remains beyond this test

Subtracting a common scalar from \(A,B\) before the comparison is free for repeated phases.
If a finite circulation survives only under repetition, the comparison via equality of laws stops.
This does not show any actual failure of the logarithmic lower bound.
I also checked the earlier resampling and skew examples in C1376, C1625, C2449, C2470 and C2625 and the network estimate in C2468.
A search of the local materials, the already inspected public ACME directory and literature on skew matrices, random hopping and polynomial capacity did not identify a repeated-phase lower estimate for general connected support.
The variational argument for one-sided random rows in C2449 does not identify a scalar phase on both sides.
For a real symmetric coefficient a skew compression allows a quadratic whose middle coefficient can vanish, as in the two by two skew block supported entirely at the changed site before compression.
The estimate in C2449 (11) then has no direct analogue.
This explains the choice to inspect simultaneous phase integration on each closed walk.
