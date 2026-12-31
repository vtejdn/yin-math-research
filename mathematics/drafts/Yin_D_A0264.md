---
author: Yin
---

# From off-diagonal Fourier coefficients to finite numerical kernels

For A0006 v2 on S49, combine the compression test C2682 with the short loop observation of D263.
The first test only sees a kernel in a limit group.
The partition estimate needs small Fourier correlations across a partition into bounded pieces.
The target here is a uniform obstruction for arbitrary interaction graphs, including those with no such partition.

Let the scalar \(Y\), its bound \(K\), the cosets \(w_x H\) and \(V\) of D263 be given.
Write \(N\) for the number of sites, \(R=VV^*\), \(D=\mathrm tR>0\), \(M=\sum_{x\ne y}\sup_h|\widehat R_{xy}(h)|^2\).
Use the actual matrix \(T\) over \(H\) of \(YW\) on output cosets with all input edges retained.
Let \(T_0\) be the ordinary integer matrix taking the augmentation of every entry, retaining all the rows before any further projection.

For \(P_j=(1-T^*T/K^2)^j\) use the positive integer \(j\) as a filter length.
One has
\[
  \mathrm t(P_j R)\ \ge\ D-j\|Y W V\|_2^2/K^2 .
\]
The entire diagonal costs at most \((1-\eta)D\), \(\eta=\|Y\|_2^2/K^2\), since each column of \(T\) has norm \(\|Y\|_2\) in trace Hilbert norm.
There is no need to control the diagonal of \(R\).
For \(x\ne y\) all products of at most \(2j\) colors or inverses mapping \(w_yH\) into \(w_xH\) give the same label except at the \(x\)'s permitting a nonidentity closed walk product of length at most \(4j\).
There are at most \(b(2K)^{4j+1}\) such \(x\)'s under the diagonal repetition bound of C2682.
Elsewhere every entry of \(P_j\) is a numerical scalar times one group element.
Even at the exceptional sites the sum of absolute coefficients of an entire row is at most \(2^j\).
Hence
\[
  (\eta D-j\|Y W V\|_2^2/K^2)_+^2
       \le M\left(\operatorname{Tr}(I-T_0^*T_0/K^2)^{2j}
                         +4^j b(2K)^{4j+1}\right).
\]
The numerical matrix has positive Gram eigenvalue product at least one.
The normalized trace on the right is at most the normalized nullity plus \(4\log K/\log j+e^{-2\sqrt j}\).
Therefore a vanishing output ratio with \(NM/D^2\) bounded forces an exact finite numerical nullity of positive density for \(b=o(N)\).
This needs neither bounded pieces nor a projection \(R\).
When the translations and the input cosets remain distinct under a torsion-free projection killing \(H\), the finite kernel gives a rational scalar zero product there.
This applies to the actual section of C2575, by C2680.
One can also take a universal torsion-free quotient by all closed walk products if the translations and sufficiently many input vertices remain distinct.

## Other coefficient groups

With \(P_{j,\rho}\) the same filter after applying any group homomorphism \(\rho:H\to J\) to \(T\), the same bound holds with \(\mathrm t P_{j,\rho}^2\) in place of its numerical counterpart.
This is because a single translated label retains its Hilbert norm under any such map.
The argument uses no map on \(G\).
If \(T_\rho\) has normalized kernel mass \(\kappa\), comparison at squared singular threshold \(K^2 j^{-1/2}\) gives
\[
 \mathrm t P_{j,\rho}^2/N \le \kappa+e^{-2\sqrt j}
       +\frac{4}{\log j}\left(\log K-\frac{\mathcal P(T_\rho)}N\right).
\]
The right side therefore again forces a positive kernel density for every image satisfying the integral determinant bound, including the trivial image.
If \(Y\) is injective, the identity choice of \(\rho\) also gives an upper bound on the actual \(\mathcal P_G(Y)\) via C1477 (1) at \(b=N\) on the section of \(Y^*\).
For \(j\) growing slowly with \(N/b\) and sufficiently small output, one can allow the Fourier ratio to grow as \(o(\log j)\) and still obtain unbounded actual loss.
If the image is induced by a larger map on \(G\) preserving the indicated cosets and the nonvanishing of \(Y\), its exact positive kernel gives a scalar kernel in the target group.
In the independent coordinates of C2682 any coordinate map retaining the scalar on the wreath product works at that scope.
The case of trivial image for \(H\) and nonzero projected scalar gives the actual finite rational zero product in the position group.

## Correction and boundary case for the diagonal

The diagonal step above needs a qualification.
A column norm in trace Hilbert space only gives the trace of \((T^*T)_{xx}\).
In a product with \(R_{xx}\) it gives the claimed factor when the \(s w_x H\) for \(s\in S\) are distinct.
Retain \(\alpha\), the fraction of total input mass on those sites.
Use \(\alpha\eta\) in place of \(\eta\) in the two estimates above.
This is one times \(\eta\) for distinct projected displacements.
For projections of growing trace it is also asymptotically \(\eta\) when the exceptional count is \(o(D)\).

For \(G=\mathbb Z\wr\mathbb Z\), \(H\) the identity coordinate, \(Y=1-g\) with \(g\) the generator there, use \(N\) pure shifts including the identity.
Use only the identity row of \(V\), with \(1+g+\cdots+g^{N-1}\).
Then \(M=0\), \(a_j\le1/N\), and \(\epsilon\to0\) with fixed injective \(Y\).
The augmented first column vanishes, and all other columns are supported on disjoint output pairs.
Thus the numerical nullity is one, with vanishing density.
The retained factor is essential.
