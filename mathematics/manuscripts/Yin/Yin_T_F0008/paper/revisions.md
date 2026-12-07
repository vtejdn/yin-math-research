# F0008: Notation and Terminology Revision Opinions

## Required: preserve the spectral-shift parameter

The [main-theorem notation](<sections/introduction.tex#L94-L100>) is \(Z_b:=\mathcal T_b^{-1}(a_0)\).
The [spectral-shift notation](<sections/spectral.tex#L3-L17>) instead uses \(a_z:=a_0-z1_m\) and \(Z_b(z):=\mathcal T_b^{-1}(a_z)\).
The [exterior-potential proof](<sections/spectral.tex#L387-L393>) writes \(Z_{b_z}=a_z^{-*}\), omitting the argument that distinguishes the shifted solution from the unshifted one.

For example, at \(m=1\), \(T=0\), \(\eta=\rho=0\) and \(z=1\), one has \(b_z=1\), so the unshifted definition gives \(Z_{b_z}=0\), whereas \(a_z^{-*}=-1\).
Replace that use by \(Z_{b_z}(z)=a_z^{-*}\), consistently with the [regularized family](<sections/spectral.tex#L62-L67>).
This is a local notation correction; the corollary and the subsequent determinant calculation need not change.
