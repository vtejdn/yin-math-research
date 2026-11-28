---
author: Yin
---

# Simultaneous off-diagonal compressions and the size of the negative endpoint sum

## Statement

In the torsion-free group \(G=F(a,b,t)\rtimes\langle c\rangle\), let \(c\) fix \(a,b\) and send \(t\) to \(t^{-1}\).
There are pairs of identical bounded projections in matrix algebras over \(\mathcal N(G)\) for which the two off-diagonal anchor compressions vanish, the two diagonal compressions agree, and the negative diagonal return sum outside the centralizer attains the [required open coefficient](Yin_C_A0365_v1.md#a-trace-bound-on-the-centralizer).
One can also make this negative sum strictly larger than every nonzero squared open coefficient.
There are finite affine pencils over markings of this same group with the diagonal identity exact, both original stacked rank increments equal to one, both reference anchor projections zero, and this latter strict surplus persisting at all sufficiently large common heat orders.
Both off-diagonal compressions can be arbitrarily small in regular \(L^2\).
They have strictly positive norm in the finite examples.

## Exact compression at the same endpoints

Let \(p=\mathbf1_{\{\operatorname{Im}z>0\}}(t)\) and \(q=1-p\).
The infinite order of \(t\) gives its Haar law and \(cpc^{-1}=q\).
Write \(\tau\) for the canonical trace.
Fix \(0<r<1\) and put \(v(z)=(z-r)/(1-rz)\), a unitary on the circle.
In this paragraph one may also take \(v=1\).
Set \(s=1/3\) and form the isometry
\[
 \xi=(\sqrt{s}\,p,\ \sqrt{s}\,c^{-1}v(t)^*p,\ \sqrt{s}\,v(t)^*p,\ q)^{\mathsf T}.
\]
Use \(P=Q=\xi\xi^*\) with anchors one and two.
The scalar products \(\xi_i^*\xi_j\) for \(1\le i,j\le2\) are \(s p\) for both diagonals and zero for both off-diagonals, since \(p c^{-1}p=0\).
Thus \(P e_i e_j^*Q=0\) for \(i\ne j\) and \(P e_1 e_1^*Q=P e_2 e_2^*Q\).
The distinguished entries of each projection are \(D_1=s p,\ D_2=s q,\ T=s p v(t)c\).
The only possible nonzero open coefficients occur at \(h=t^j c\).
Each such \(h\) inverts \(t\), so the diagonal endpoints outside its centralizer are precisely the nonidentity powers of \(t\) having nonzero diagonal coefficients.
The same endpoints and coefficients work simultaneously on both sides.
For every subgroup \(J\) containing \(t\) the negative sum is
\[
 -\operatorname{Re}\sum_{g\in J\setminus C_G(h)}
       \overline{\widehat D_1(g)}\widehat D_2(g)
 =s^2\sum_{k\ne0}|\widehat p(t^k)|^2=s^2/4.
\]
For \(v=1,\ h=c\), this equals \(|\widehat T(h)|^2\).
For the stated nonconstant rational \(v\), \(\sup_j|\widehat {pv}(t^j)|<1/2\).
Indeed equality in the triangle inequality at any \(j\) would make \(v(z)\) a constant times \(z^j\) on the upper semicircle and hence as a rational function.
Its zero at \(r\) rules this out, and square summability makes the coefficients tend to zero.
This gives a strict surplus simultaneously at every open coefficient.
The anchor column \(P e_1\) has regular rank \(1/2\).
If \(P\) were a finite group-ring kernel projection, the increment obtained by adjoining \(e_1\) to the corresponding range matrix would be \(1/2\), which [Linnell's theorem for this free-by-cyclic group](../audits/literature/Lin93/Yin_U001.md#lin93-u001) excludes.

## Finite matrices with strict surplus and arbitrarily small errors

Let \(x(t)\) run through the Fejér means of \(p\) of increasing positive order.
Then \(0<x<1\), \(\tau x=1/2\), \(x(z^{-1})=1-x(z)\) and \(x\to p\) in \(L^2\).
These assertions follow by convolution with the positive normalized Fejér kernels, nonzero except at finitely many points, or by the triangular Fourier multipliers for convergence.
Choose ordinary complex polynomials \(a_0,b_0\) with \(|a_0|^2=x,\ |b_0|^2=1-x\) on the circle.
For a strictly positive Laurent polynomial of degree \(d\), multiplication by \(z^d\) pairs its roots as \(\alpha,1/\bar\alpha\) with matching multiplicities and none on the circle.
One root per pair gives the factor after a positive rescaling of its squared modulus.
Use the preceding column \(\xi\) with the three occurrences of \(p\) replaced by \(a_0(t)\) and the final \(q\) replaced by \(b_0(t)\).
It is still an isometry.
The entries \(D_1,D_2,T\) now equal \(sx,\ s(1-x),\ sxv(t)c\).
The two diagonal compressions agree and each off-diagonal compression has squared \(L^2\) norm \(s^2\tau(x(1-x))>0\), by \(\|P e_i e_j^*P\|_2=\|\xi_i^*\xi_j\|_2\).
Both errors tend to zero.
Their operator norms equal \(s/2\), since \(\|\xi_i^*\xi_j\|=s\|\sqrt{x(1-x)}\|_\infty\) for \(i\ne j\) and \(x(1)=1/2\).
The negative sum on the same noncommuting endpoints is \(s^2(1/4-\tau(x(1-x)))\).
All open coefficients approach those of \(s p v c\) uniformly by \(L^1\) convergence, so this sum exceeds every squared open coefficient by a common positive margin for all sufficiently advanced choices of \(x\).

Put \(d=(1-rt)(1-rt^{-1})\) and \(K=d(I-P)\).
The positive invertible \(d\) commutes with every entry and clears the denominators, so \(K\) is a finite group-ring matrix and its range complement is \(P\).
Indeed the only uncanceled rational phases in \(P\) are \(v\) or \(v^*\), possibly conjugated by \(c\).
Use the columns of \(K\) in the first pencil \(A\), and the rows of \(K^*\) in the second \(B\).
Add the shifted blocks \(K u\), respectively their adjoints, for \(u=a,b,t\), and a further shift \(K z_0\) for \(z_0=a^N b^N\) with \(N\) large.
Mark the distinct group elements in all entries separately, including the inverses needed in \(B\), and also the original generators.
Choose \(N\) large enough that the letters \(g z_0\) in this last block, with \(g\in\operatorname{supp}K\), are disjoint from earlier markings and their inverses, and from their own inverses.
Such a choice follows from the free-word normal form since the elements \(g\) involve only \(t,c\).
On an unused marking position impose a primitive relation \(d_0=w(a,b)\) with \(w\) a positive free word distinct from all the finitely many marks and their inverses.
The one-root cover \(H\) is free on the other positions.
Each polynomial block just described becomes affine by using the marked group element for each monomial.

In the original group the additional blocks preserve the range of \(K\).
In the reference group the shifted square block alone is injective with dense range.
Indeed the numerical coefficient \(K_e\) is positive definite, since \(d\) is bounded below and \(\mathbb E_G(P)\) has trace one but rank at least two by its two positive diagonal anchor entries and zero off-diagonal trace there.
Here \(\mathbb E_G\) applies the group trace entrywise.
The shifted block is \(K_e X_{z_0}+\sum_{g\ne e}K_g X_{g z_0}\) with all letter positions distinct and independent in \(H\).
Multiplying \(X_{z_0}\) by any scalar of modulus one is a trace-preserving gauge action.
After multiplying the block by \((K_e X_{z_0})^{-1}\) on the left, its rotated kernels are eigenspaces of a fixed bounded matrix for distinct eigenvalues.
The sum of any finite list of these eigenspaces is algebraically direct by the Vandermonde identity.
The bounded addition map from their Hilbert direct sum into four regular coordinates is injective, so the sum of their regular dimensions is at most four by polar decomposition.
Gauge invariance makes these dimensions equal and hence zero.
The square matrix therefore has dense range as well.
Apply the same argument with its inverse marking positions to the adjoint block on the other side.

It is possible to include the diagonal relation already on the common formal marking.
Use \(f=e_1,\ y=e_3,\ z=e_2,\ U=(f+r y)/(1-r^2),\ V=(r f+y)/(1-r^2)\) as constant four-coordinate columns.
Then \(\xi^*V=(\xi^*U)t,\ \xi^* z=(\xi^*y)c\).
Adjoin \(Ut-V,\ yc-z\) to \(A\), and \(U^*-t V^*,\ y^*-c z^*\) to \(B\).
These columns and rows preserve the original kernel projections.
The identity \(UU^*-VV^*=U(U^*-tV^*)+(Ut-V)V^*\) holds on the formal variable for \(t\), and the corresponding identity for \(yy^*-zz^*\) holds on the variable for \(c\).
Since \(ff^*-yy^*=(1-r^2)(UU^*-VV^*)\), the formal diagonal difference follows.
In both pencils the stacked rank increments are one because the two individual anchor columns have full scalar right supports, with the adjoint assertion for the row anchors. [Stacked increments](Yin_C_A0358_v1.md#reconstructing-scalar-matrix-units-on-the-same-group)
Since both off-diagonal compressions are nonzero, neither off-diagonal formal identity holds.

Constant invertible generic mixing of the column list of \(A\) and the row list of \(B\) may be used to exhibit the nonabelian loop groups.
For each anchor and each of \(1,a,b,t\), some column of \(A\) has that coefficient nonzero at the anchor, by \(K_e>0\) and the shifted blocks.
A generic mixed column has all of them nonzero at both anchors, since finitely many proper complex hyperplanes cannot cover the mixing space.
The adjoint assertion gives the corresponding inverse labels on \(B\).
Parallel edges then place \(a,b,t\) in all four loop groups.
The mixed pencil still has the same original and reference projections.
Every nonzero coefficient of \(T\) belongs to the open paths on each graph by the [heat path argument](Yin_C_A0359_v1.md#the-diagonal-difference-pairs-opposite-paths).
At increasing heat orders the two relative traced anchor matrices tend to \((s/2)I_2\) since the reference kernels vanish.
In particular both dominate \(sI_2/4\) at all sufficiently large common orders.
To check the witness-dependent cutoff, take the row \(\mathbf v=\sqrt{2/s}\,p(a_0^*)^{-1}\xi^*\) and column \(\mathbf v^*\).
They kill their respective pencils and have orthonormal first two endpoints with complementary right supports.
The dual Gram on each side is \((4/s)\tau(p/x) I_2\), with off-diagonal trace zero by the exponent of \(c\), so its inverse is at most \((s/2)I_2\).
For each fixed \(h\) with nonzero open coefficient, the signed diagonal product on \(J\setminus C_G(h)\) converges to the computed strict surplus, by \(L^2\) convergence.
Removing the equal reference lifts costs at most the product of the norms of the two reference diagonal entries, which tends to zero on each side.
These conclusions and both positive matrix cutoffs thus hold at a common finite order on the same endpoint set.
For all \(h=t^j c\) at once one may use the endpoint set \(\{t^k:k\ne0\}\) and uniform convergence of individual open coefficients from \(L^2\).
The required order depends on the marked pencils.

The operator-norm defect also yields a finite moment exclusion for each of these affine examples.
For a fixed finite coefficient map \(\mathcal F:(U,V)\mapsto AU+VB\) into the list of all affine coefficients, any representable unit anchor matrix has a solution with \(\|U\|+\|V\|\le b=\sqrt2\|\mathcal F^\dagger\|\), using numerical Hilbert--Schmidt spaces for the inverse.
At a common heat scale \(L\), either off-diagonal identity would then imply \(\|P_m e_i e_j^*Q_m\|\le b\sqrt{L/(2m+1)}\). [Heat estimate for affine identities](Yin_C_A0360_v1.md#a-finite-signed-return-beyond-the-cover)
Compression by the original kernel projections gives the exact off-diagonal operator of norm \(s/2\) at every \(m\).
Take \(m\) large enough that the proposed upper bound is strictly below \(s/2\), and that the two positive relative matrix tests and the stated signed test pass.
For either off-diagonal heat product \(V_m=P_m e_i e_j^*Q_m\), the roots of its positive moments \((\operatorname{Tr}\tau((V_m^*V_m)^{k}))^{1/(2k)}\) tend to its operator norm.
Using normalized coordinate trace in this last moment gives roots bounded above by the operator norm and with the same limit.
Thus a common sufficiently large finite \(k\) with that normalization detects both violations in the original group-ring coefficients.
These higher moments use additional products of the finite endpoint lists.

## Assessment history

### Decision analytic-equality-and-approximation-by-affine-pencils

| Field | Value |
| --- | --- |
| date | 2026-11-28T15:24 |
| status | proved |
| reason | Exact bounded compressions can attain or exceed the required mass. In finite affine pencils the two tracial errors approach zero while a positive operator norm defect persists. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact bounded compressions can attain or exceed the required mass. In finite affine pencils the two tracial errors approach zero while a positive operator norm defect persists. |
| argument | [Exact compression at the same endpoints](#exact-compression-at-the-same-endpoints) | Equality and strict surplus in the original regular algebra, and the half anchor increment. |
| argument | [Finite matrices with strict surplus and arbitrarily small errors](#finite-matrices-with-strict-surplus-and-arbitrarily-small-errors) | Finite approximations, marked reference kernels, the diagonal affine identity and detection by finite moments. |
| dependency | [A trace bound on the centralizer](Yin_C_A0365_v1.md#a-trace-bound-on-the-centralizer) | Conditional positivity and the complementary anchors on the four-way intersection. |
| dependency | [lin93-u001](../audits/literature/Lin93/Yin_U001.md#lin93-u001) | Scalar injectivity and complex matrix integrality for the free-by-cyclic group. |
| dependency | [Reconstructing scalar matrix units on the same group](Yin_C_A0358_v1.md#reconstructing-scalar-matrix-units-on-the-same-group) | The two stacked regular increments and compression of the formal identities. |
| dependency | [The diagonal difference pairs opposite paths](Yin_C_A0359_v1.md#the-diagonal-difference-pairs-opposite-paths) | Shared support projections and the two open coefficients. |
| dependency | [A finite signed return beyond the cover](Yin_C_A0360_v1.md#a-finite-signed-return-beyond-the-cover) | Uniform heat bounds on a fixed affine identity and a common scale. |
| review | [Analytic equality and approximation by affine pencils](../audits/reviews/Yin_R_A0248_v1.md#analytic-equality-and-approximation-by-affine-pencils) | Independent review of the fixed argument and its used interfaces. |

## Current assessment

[Selected decision](#decision-analytic-equality-and-approximation-by-affine-pencils)
