---
author: Yin
---

# Bounded Dyson roots for sign pencils at a spectral edge

The [two critical shifts of the correlated product](../claims/Yin_C_F0356_v4.md#decision-critical-shifts-reviewed) have a fixed proof.
The investigation below tests its isolation argument in higher channel dimension under the original sign law.

<a id="scalar-square-edge"></a>
## A scalar sum of squares

Let \(A_1,\ldots,A_g\) be fixed Hermitian \(m\)-square matrices with \(\sum_j A_j^2=vI\), \(v>0\), and assume \(\sum_jd_jA_j\ge cI\) for some \(d_j\in\{-1,0,1\}\) and \(c>0\).
Consider \(H_N=\sum_j A_j\otimes W_j\) with independent real Wigner matrices having independent fair signs on and above the diagonals before normalization.
The proposed extension gives the ordinary F0013 limsup for \(H_N-EI\) at each prescribed real energy, including both spectral edges.
Its first new test is the [three-coefficient Pauli family](../claims/Yin_C_F0356_v2.md#examples) at \(E=\pm 2\sqrt{3+2\theta^2}\).

Decompose the channel space into common irreducible reducing subspaces of the \(A_j\).
On each summand the scalar sum-of-squares identity and the positive sign difference persist.
The same input samples are used in each summand, and a union of finitely many bad events suffices for the minimum singular value of the direct sum.
Write \(S(T)=\sum_j A_j T A_j\) on one such full matrix algebra with its Hilbert--Schmidt inner product.
This map is selfadjoint, preserves the traceless subspace and satisfies \(S(I)=vI\).
For arbitrary complex \(T\),
\[
 \sum_j\|A_jT\mp T A_j\|_{\rm HS}^2
   =2v\|T\|_{\rm HS}^2\mp2\langle T,S(T)\rangle_{\rm HS}.
\]
Thus its spectrum is in \([-v,v]\), and the \(v\)-eigenspace consists of scalars by irreducibility.
A \((-v)\)-eigenvector would anticommute with every \(A_j\), hence with the positive definite sign difference.
In an eigenbasis of that difference its \((p,q)\) entry is annihilated by the sum of two strictly positive eigenvalues, so this eigenspace is zero.

The positive-imaginary-part Dyson solution is \(m(z)I\), where \(vm^2+zm+1=0\) and \(\operatorname{Im}m>0\) for \(\operatorname{Im}z>0\).
At \(|E|<2\sqrt v\) the stability operator \(I-m(E+i0)^2 S\) is invertible: in the interior the square can be real only at \(E=0\), where \(m^2=-1/v\).
At \(|E|>2\sqrt v\), \(v|m|^2<1\).
The [stable positive sign-difference theorem](../claims/Yin_C_F0356_v2.md#statement) then gives the prescribed logarithm at those energies.
For either edge, \(m_0=-E/(2v)\ne0\) and \(m_0^{-2}=v\).
On writing \(T=aI+K\) with \(\operatorname{Tr} K=0\), project the zero-height equation \(-T^{-1}-EI-S(T)=0\) onto traceless matrices.
Its derivative in \(K\) at \(m_0I\) is \(vI-S\), invertible on that subspace.
The projected equation has \(K=0\) for every \(a\) near \(m_0\).
Local uniqueness by the analytic implicit function theorem forces \(K=0\) in every nearby solution.
The remaining scalar equation has only the root \(m_0\) at the edge, with multiplicity two, proving isolation even among all complex matrices.

To carry the [bounded-block proof](../claims/Yin_C_F0356_v4.md#weak-law) through this case, index by physical sites and use the exact conditional variance \(N^{-1}\sum_{l\ne i}S(G^{(i)}_{ll})\).
Each entry of the centered row quadratic form is a centered quadratic form in \(g(N-1)\) independent real signs with coefficient Hilbert--Schmidt norm bounded by \(C_A\|G^{(i)}\|_{\rm HS}/N\), by expansion in the fixed channel indices.
The \(L^p\) decoupling estimate from that proof therefore applies to complex Hermitian channel coefficients.
Site deletion changes the resolvent by trace norm \(O_m(1/\eta)\); on an a priori bound for all physical diagonal blocks, Ward gives \(\|G^{(i)}\|_{\rm HS}^2=O_m(N/\eta)\) at \(\eta\ge N^{-31/32}\).
The comparison is simultaneous over the same \(N^{-4}\)-mesh, using the minor-measurable norm event before sampling its row and taking \(p\) of order \(\log N\).
On the compact annulus about \(m_0I\), the zero-height residual has positive minimum because isolation holds on the full algebra.
The inverse in the Dyson equation is bounded throughout a small ball about this invertible root.
At a fixed small positive height the positive-imaginary solution initializes the same continuity step.
These substitutions give the proposed \(O(1)\) bound on every physical diagonal resolvent block with arbitrary polynomial failure at the heights used in the sign flow.
With the finite-dimensional constants for each summand, the [site mass and endpoint counts](../claims/Yin_C_F0356_v2.md#negative-sites) give a candidate \(CN^{-1/4}\) failure bound for \(s_{\min}(H_N-EI)\le N^{-3}\) at both edges.
The clipped-logarithm step and direct-sum normalization then use the same fixed-energy arguments as in the two-channel case.
This extension awaits independent inspection of the full block and initialization substitutions before adoption.

<a id="ehr25-fullness"></a>
## The covariance hypothesis in the correlated cusp local law

Theorem 2.8 of Erdős, Henheik and Riabov, *Cusp Universality for Correlated Random Matrices*, assumes their fullness condition, Assumption 2.4, equation (2.9).
For a real symmetric random matrix \(H\) of dimension \(n\), that hypothesis requires a fixed \(c>0\) such that
\[
 n\,\mathbb E\big|\operatorname{Tr}((H-\mathbb EH)T)\big|^2
 \ge c\,\operatorname{Tr}(T^2)
\]
for every deterministic real symmetric \(T\), with the ordinary matrix trace on both sides.
The numbering and hypothesis agree in the [published article](https://link.springer.com/article/10.1007/s00220-025-05417-z) and the [authors' arXiv v2](https://arxiv.org/html/2410.06813v2#S2.A4).

For either [critical pencil](../claims/Yin_C_F0356_v4.md#statement) take \(n=2N\) and \(T=(E_{12}+E_{21})\otimes I_N\) with two-dimensional channel matrix units.
In the channel decomposition \(H-\mathbb EH\) is block diagonal, so \((H-\mathbb EH)T\) has zero diagonal blocks and its trace vanishes for every realization.
On the other hand \(T^2=I_{2N}\), so \(\operatorname{Tr}(T^2)=2N\).
The optimal local law in Theorem 2.8 therefore cannot be applied directly to these pencils.
The [bounded-block estimate for these two shifts](../claims/Yin_C_F0356_v4.md#weak-law) uses the isolated zero-height Dyson solution and the original independent physical rows.
