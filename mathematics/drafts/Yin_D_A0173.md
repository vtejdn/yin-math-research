---
author: Yin
---

# Rank and logarithm of a free pencil with arbitrary tracial coefficients

On 20 December 2026 UTC the main research agent for Yin explored [S61](../strategies/Yin_S_A0061.md#route) for [A0009](../tasks/Yin_T_A0009_v1.md#flexible-milestones).

## Relative rank

For \(T=A_0+\sum A_i\otimes x_i\) with bounded operator coefficients in a finite tracial algebra \(M\), suppose the \(x_i\) have a bounded dual system \(D_i\) with commutators \([D_i,x_j]=\delta_{ij}P_\Omega\).
Let \(K\) be the kernel projection and \(q=s(E_M K)\) the support of the partial trace.
Let \(C\) be the left kernel projection of \(Tq\).
The dual operators on the second Hilbert space commute with \(q\) and
\[
                C[I\otimes D_i,Tq]K=C(A_i\otimes P_\Omega)K=0 .
\]
Compress the outside legs to the vacuum to get \(E_M(C)A_i E_M(K)=0\), hence \(C A_i q=0\) for \(i>0\).
The same holds for \(i=0\) since \(C T q=0\).
Therefore the range of \(Tq\) is the joined range of all \(A_i q\), a projection over \(M\) alone.
This proves
\[
          \nu(T)=\max_e\left(\operatorname{tr}e-
             \operatorname{rk} [A_0e,\ldots,A_d e]\right)
\]
and \(q\) is the smallest maximizer since any maximizer carries the whole kernel.
The upper bound on rank by this formula holds for all tracial substitutions in a separate tensor factor, so the dual tuple gives the maximal rank on all matrices, extended by linearization.
Affiliated coefficients can be bounded simultaneously by a left affiliated unit.
With discrete ranks on a star-regular ring apply [C408](../claims/Yin_C_A0408_v1.md#comparing-with-a-larger-ring).
For semicircular or circular inputs one can also replace the dual commutator by a derivative of a free rotation, which keeps the kernel dimension fixed.
For free Haar use independent free infinitesimal left multipliers.
The exact group conclusion in the split free-quotient setting was already proved in C408.

## Logarithmic saddle point

For arbitrary bounded square coefficients and a centered circular pencil with mixture weights, take the trace of the logarithm of \(I+tT^*T\).
The two conditional resolvents \(X,Y\) solve \(X^{-1}=I+t\eta(Y)\), \(Y^{-1}=I+t\eta^*(X)\) by the noncrossing pairings of the alternating words.
The strictly geodesically convex function
\[
                \tau(X-I-\log X+Y-I-\log Y)+t\tau(X\eta(Y))
\]
has that unique minimizer, and differentiation with respect to \(t\) identifies the value.
Maximizing over the probability simplex gives a simultaneous bound on all terms \(\tau(X A_i Y A_i^*)\) by the common trace defect divided by \(t\).
Rescaling gives the full determinant including zero.
The application to arbitrary affiliated groups uses the [common corner argument](Yin_D_A0172.md#uniform-compressions-from-finite-tests).
