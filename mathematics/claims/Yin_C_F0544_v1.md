---
author: Yin
---

# Measuring the projected inverse by skew perturbations of bounded rank

<a id="statement"></a>
## A determinant ratio with the parity factor removed

Let \(M\) be an invertible complex matrix in two sets of coordinates, of sizes \(k<d\), with blocks
\[
           M=\begin{pmatrix}H&R\\ S&P\end{pmatrix},\qquad
           B=(M^{-1})_{22},\qquad V=\max(1,\|P\|).
\]
There are no size or invertibility requirements on \(H\) beyond its order \(k\).
For increasing lists \(I,J\) of ordinary coordinates of equal size \(a\), take \(m_{IJ}\) to be the minor using all marked coordinates on both sides followed by \(I,J\), respectively.
Use the [signed and unsigned maxima](Yin_C_F0425_v1.md#statement) with identity multiplier and write
\[
   \rho=\frac{\max_{a\le k+1,I,J}|m_{IJ}+(-1)^{d+a}m_{JI}|}
                   {\max_{a\le k,I,J}|m_{IJ}|} .
\]
Both maxima are positive.
For a fixed positive integer \(p\) put \(b_p=2p+2\) if \(p>1\) and \(b_1=2\).
In decreasing singular order, padding with zeros, put
\[
   \Lambda=\prod_{i=1}^p\max(1,s_i^\downarrow(B)),\quad
   L=\max(1,s_{p+1}^\downarrow(B)),\qquad
   K_p(B)=\max_{\substack{F^{\mathsf T}=-F,\ \|F\|\le1\\
                            \operatorname{rank} F\le b_p}}
                   |\det(I+FB)|.
\]
This is the maximum absolute determinant ratio for adding \(F\) to \(P\) alone, by factoring out \(M\).
Then for a polynomial \(Q_p\ge1\) depending only on \(p\),
\[
             Q_p(d,V,L)^{-1}\ \le\
                   \frac{K_p(B)}{\rho\Lambda}\ \le\ Q_p(d,V,L).        \tag{1}
\]
In particular the bound involves none of the leading \(p\) singular values separately.
Both the largest of them and the reciprocal of the signed ratio can be arbitrarily large.

For \(p=1\) one can equivalently take
\[
    K_*=\max\left(1,\|B-B^{\mathsf T}\|,
       \max_{\|u\|=\|v\|=1}|\det([u,v]^{\mathsf T}B[u,v])|\right).
                                                                         \tag{2}
\]
In fact \(K_*\le4K_1\) and \(K_1\le3K_*\).
For \(F=t(uv^{\mathsf T}-vu^{\mathsf T})\) the two nonconstant coefficients are the skew pairing up to sign and the displayed determinant.
Take \(|t|=1/2\) and extract coefficients on the circle.
Conversely a rank-two skew matrix of norm at most one has such a representation with orthonormal \(u,v\) and \(|t|\le1\).
Indeed choose an orthonormal basis of its image, use the transpose relation for the row space and read the resulting skew two by two matrix.

<a id="brown"></a>
## Consequence for unmodified arrays

Use the [strict comparison](Yin_C_F0509_v1.md#statement) for Hermitian Wigner triangular arrays under (L-off) and (D-trunc) in an arbitrary coupling across sizes.
For a noisy strictly expanding block \(M_0\) over the fixed algebraic extension of \(\mathbb C(z)\), let \(r\) be its least active coefficient rank, \(q\) its channel size, \(s\) the free standard semicircular tuple and \(l\) the free log determinant with normalized channel trace.
Use
\[
                            p=\max(1,r-1).
\]
One may first replace \(M_0\) by \(M_1=D M_0\), where \(D\) is invertible over the field, block diagonal on the split into omitted and ordinary sites, has bounded entry degrees in a fixed list of generators and has ordinary restriction \(D_O\) with inverse of bounded entry degrees in the same list and with
\[
    n^{-1}\log^+(\|D_O\|+\|D_O^{-1}\|)\longrightarrow0
\]
in all finite local \(L^v,\ v\ge1\), in planar area with maximum over the sheets.
The choice is fixed over all levels at each size and may use the sample.
In particular one can take the identity or use a unitary site gauge and a fixed algebraic channel change on the left.

On sizes where \(M_0\) is invertible over the field, mark all omitted site axes and an additional level-independent ordinary space, the total marked dimension being \(o(n)\).
Use unitary congruence \(M=U^{\mathsf T} M_1 U\), where the first columns of \(U\) span the marked space and the others form a basis of its orthogonal complement.
Take \(U\) level-independent.
There is an initial choice of marks of this kind, depending on \(D\), such that for every enlargement as above, almost surely
\[
          \frac{\log|\det M_0|+\log K_p(B)}{n}-c_n
                         \ \longrightarrow\ q\,l(M_0(s))              \tag{3}
\]
for real scalars \(c_n\) common to all disks and sheets.
Use the same local norms as above.
The marks may depend on the whole sample and can be taken measurable in the single-size data when the left change uses only those data.
For \(r=1,2\) this uses just (2).

Thus in the [affine Brown criterion](Yin_C_F0510_v1.md#statement) one can replace the residual by \(n^{-1}\sum_\alpha\log K_{p_\alpha}(B_\alpha)\) using the indicated marks in each noisy strict block and adjusting the additive constants.
This applies both to exact and nonzero projective sizes and to the summability test there with single-size choices.
A bound \(K_{p_\alpha}(B_\alpha)\le e^{o(n)}\) in area on bounded disks for each block suffices for almost-sure weak convergence along the sizes in question.
Only the oscillation of the sum has to vanish.
No bound on these maxima for all such arrays is assumed or proved.

<a id="argument"></a>
## The bilinear form and the signed ratio

We prove (1) first with \(H\) invertible.
Then \(A=P-SH^{-1}R=B^{-1}\) and \(\rho\) is exactly the [two-parity ratio](Yin_C_F0422_v2.md#statement) for \(A\).
Let \(J\) interchange two copies of \(\mathbb C^d\), and use the bilinear pairing with matrix \(J\).
For a \(d\)-plane \(G\) in their sum put
\[
     e(G)=\|Z^{\mathsf T}JZ\|,\qquad
     d_-(G)=\inf_{\mathcal I}
                \|\pi_G-\pi_{\mathcal I}\|,
\]
where \(Z\) is an orthonormal column frame and \(\mathcal I\) runs through isotropic \(d\)-planes with **odd horizontal dimension**, the dimension of their intersection with \(\mathbb C^d\oplus0\).
For an isotropic plane write \(h\) for the vertical dimension.
Its first projection has dimension \(d-h\), and the vertical outputs are the transpose annihilator of that projection.
The map from first coordinates to second coordinates modulo those outputs is therefore a skew form on the first projection.
Its kernel has dimension equal to the horizontal dimension.
The rank of a skew form is even, by splitting off nonsingular two by two blocks.
Thus odd horizontal dimension is the condition \(d+h\) odd.
Parity is locally constant among isotropic planes by the [signed frame identity](Yin_C_F0422_v2.md#cancellation), since some frame coordinate is nonzero and the proportionality sign is \((-1)^h\).

Here are two useful quantitative details.
If \(C=Z^{\mathsf T}JZ\) has norm less than \(1/10\), the frame
\[
       Z'=Z+J\bar Z T,\qquad
                 T=-\tfrac12(C+T\bar C T),\quad T^{\mathsf T}=T           \tag{4}
\]
spans an isotropic plane within \(3\|C\|\) of \(G\).
Indeed the displayed map preserves the symmetric ball of radius \(\|C\|\) and is a contraction there with constant at most \(\|C\|^2\).
Substitution gives zero form on the new frame, and the frame difference bounds the two projection gaps using least stretch at least \(1-\|C\|\).
The plane varies continuously and is independent of the orthonormal frame, since replacing \(Z\) by \(ZU\) replaces \(T\) by \(U^{\mathsf T}TU\) for unitary \(U\).
Also \(e(G)\le 2\|\pi_G-\pi_{\mathcal I}\|\) for any isotropic plane by projecting both arguments.

For \(G=\{(x,Ax)\}=\{(Bw,w)\}\) we have, with polynomials of fixed degree and absolute coefficients,
\[
                 \rho\le {\rm poly}(d,V)d_-(G),\qquad
                 d_-(G)\le {\rm poly}(d,V)\rho .                         \tag{5}
\]
The first is exactly the two-parity bound.
For the second it suffices to take \(\rho\) smaller than the reciprocal of a sufficiently large polynomial in \(d,V\), since projection distance is at most one.
The [two pivot frames](Yin_C_F0422_v2.md#chart) of \(G\) and its bilinear orthogonal complement differ by at most \(8d^2 V\rho\) in norm, with least stretch at least one.
Thus \(e(G)\le 8d^2 V\rho\), by replacing one unit argument by its counterpart in the complement.
Apply (4).
The resulting plane has the required parity.
Indeed project the first pivot frame onto this plane.
The [minor change estimate](Yin_C_F0422_v1.md#upper) bounds every coordinate change through order \(k+1\) by \(4d^3(dV)^3\) times the distance, using only the frame bounds for that estimate.
Take the initial threshold small enough that this is below \(1/4\).
The pivot has modulus one, while its signed sum with the transposed coordinate, in the minor sign convention, has modulus at most \(\rho\).
For the opposite parity the projected signed sum has modulus twice that of the projected pivot, at least \(3/2\), which is impossible.
This proves (5).

<a id="finite"></a>
## A fixed-dimensional test on all skew matrices

In dimension \(a\), write an orthonormal frame of an \(a\)-plane as \(\binom X Y\) and define
\[
           f(G)=\max_{F^{\mathsf T}=-F,\ \|F\|\le1}|\det(Y+FX)|.
\]
We claim \(f(G)=0\) exactly on the isotropic planes of odd horizontal dimension and
\[
                          d_-(G)\le C_a f(G).                          \tag{6}
\]
The following proof permits arbitrary constants depending on \(a\) only.

Vanishing on the ball means polynomial vanishing on all skew matrices.
Let \(U\) be the image of \(X\) and let \(W\) be the transpose annihilator of \(Y\ker X\).
They have the same dimension \(b\).
For \(x=Xv\) the class of \(Yv\) modulo \(Y\ker X\) is uniquely defined and can be evaluated against \(W\).
Invertibility is thus equivalent to nonsingularity of the map \(U\to W^*\) given by this class plus the restriction of \(F\) to \(W\times U\), where the star here denotes the complex linear dual.
If \(W\ne U\), the restriction alone can be made nonsingular.
Choose bases extending a common basis of \(W\cap U\).
All entries except the skew square on that intersection are free since the two added sets of basis elements together with the common basis are independent.
Pair the common basis elements in twos, using one added row and column for the remaining element in case of odd intersection dimension, and use an identity on the remaining added indices.
Scaling this restriction then works for the given class.
The same reasoning with a nonsingular skew matrix applies to \(W=U\) of even dimension, including zero.
For \(W=U\) of odd dimension \(b\), vanishing requires the class to be skew.
Indeed in a basis starting with any given nonzero vector, add a scalar multiple of a skew form nonsingular on the last \(b-1\) basis vectors and zero on the first.
The coefficient of degree \(b-1\) detects the class on the first vector paired with itself.
This proves the zero set assertion in both directions by the isotropic description above.

For the linear bound suppose a sequence violates (6) by factors tending to infinity.
By compactness pass to frames \(Z_j\) tending to \(Z\) in the zero set.
For large \(j\) use the isotropic approximations \(Z'_j\) in (4), of the same parity by continuity at the limit.
Write \(\epsilon_j=\|Z_j^{\mathsf T}J Z_j\|\).
These numbers are positive eventually, since otherwise the planes themselves have the limiting parity on the isotropic subsequence.
Since \(d_-\le3\epsilon_j\), we have \(f(G_j)=o(\epsilon_j)\).
Pass to a further subsequence so that
\[
           (Z_j-Z'_j)/\epsilon_j\longrightarrow E,\qquad
                   \|Z^{\mathsf T}J E+E^{\mathsf T}JZ\|=1 ,
\]
where the second assertion follows by expanding the two form matrices.
For each fixed skew \(F\), the derivative at \(Z\) of \(\det(Y+FX)\) in direction \(E\) vanishes.
This follows first on the ball by subtracting the value at \(Z'_j\), then everywhere by polynomiality.

For any \(v\) with \(x=Xv\ne0\) and \(y=Yv\), choose skew \(F\) so that \(Fx=-y\) and \(Y+FX\) has kernel exactly \(\mathbb C v\).
Indeed on \(U\) prescribe the restriction to cancel the given skew class and leave a skew form with kernel precisely \(\mathbb C x\).
The remaining pairings with \(x\) on a complement of \(U\) can be assigned freely to achieve the full value \(-y\), compatibly since \(x^{\mathsf T}y=0\).
The kernel assertion follows by the quotient description and injectivity of \(Y\) on \(\ker X\).
The left null row is \(x^{\mathsf T}\), by isotropy and skewness.
Hence the derivative is a nonzero multiple of \((Zv)^{\mathsf T}J E v\), by the rank-one adjugate formula.
These vectors \(v\) are dense since \(b\) is odd.
Polarization contradicts the displayed norm identity, proving (6).

<a id="compression"></a>
## Keeping only a bounded number of coordinates

Return to order \(d\) and \(G=\{(Bw,w)\}\).
Use a unitary congruence on \(B\) so that the first \(l\) coordinates are the right singular vectors with singular values strictly above one among the first \(p\), using a chosen ordered basis in a tie.
This amounts to unitary changes on the two halves preserving \(J\) as a bilinear pairing, the two axis spaces, the gap and the skew determinant tests.
Use the diagonal matrix \(T\) with entries \(1/s_i^\downarrow(B)\) for \(i\le l\) and one otherwise, in these coordinates.
Then
\[
        Z_0=\binom{BT}{T},\qquad s_{\min}(Z_0)\ge1,\qquad
        \|BT\|\le L,\qquad
        \frac{|\det(I+FB)|}{\Lambda}=|\det(T+FBT)|.
\]
For any allowed \(F\) an isotropic plane of odd horizontal dimension has a unit vector \((x,y)\) with \(y+Fx=0\), by the zero set assertion.
Projecting to \(G\) and using \(\|Z_0\|\le1+L\) gives
\[
                s_{\min}(T+FBT)\le 4(1+L)d_-(G).
\]
Indeed for gap below \(1/2\) the projected norm is at least \(1/2\), and for larger gap this is immediate.
At most \(b_p\) singular values exceed one by the rank bound.
Their sizes are at most \(1+L\).
Thus \(K_p/\Lambda\le4(1+L)^{b_p+1}d_-(G)\), giving the upper bound in (1).

For the reverse first take \(p>1\) and set \(\kappa=K_p/\Lambda\).
Choose any subspace \(E\) containing the first \(l\) axes and the conjugates of their images under \(B\), of dimension \(a\le 2p+2\).
Use an orthonormal basis matrix \(U\) starting with those axes and put \(B_E=U^{\mathsf T} B U\).
The high singular columns have their original norms, remain mutually orthogonal and are orthogonal to the remaining compressed columns, whose operator norm is at most \(L\).
For the graph frame \(\binom{B_E T_E}{T_E}\) with the restricted scaling, the same least stretch bound holds.
Its determinant tests are bounded by \(\kappa\), by lifting \(F\) to \(U F U^{\mathsf T}\) and using the determinant identity for rectangular factors.
Passing to an orthonormal frame only decreases the tests.
For \(a>0\), (6) thus gives a gap of at most \(C_p'\kappa\) to the required component, with a constant uniform over these dimensions.
If \(l=0\), then \(\kappa\ge1\) and the desired bound follows from (5), so suppose \(l\ge1\).

Any two unit domain vectors can be included in such an \(E\).
The form on their scaled frame vectors is unchanged under compression, since \(T\) preserves \(E\) and the second coordinates are in \(E\).
Consequently
\[
                    \|Z_0^{\mathsf T}J Z_0\|
                              \le 2 C_p'(1+L)^2\kappa .                \tag{7}
\]
Take the right side smaller than a sufficiently small absolute constant, since otherwise \(d_-\le1\) suffices.
To check the component, fix one such \(E\) and let \(D_t=\pi_E+t\pi_{E^\perp}\), \(0\le t\le1\).
Replace \(B\) by \(D_t^{\mathsf T} B D_t\).
The high columns are unaffected, all the other columns on their orthogonal domain complement still have norm as an operator at most \(L\) and have images orthogonal to the high images.
Hence the scaled frames still have least stretch at least one.
Their form matrices are the congruences of (7) by \(D_t\), since \(D_t\) commutes with \(T\).
The orthonormalized frames therefore admit the continuous correction (4) throughout.
At zero, in coordinates adapted to \(E\), the graph is the direct sum of the compressed graph and the vertical space on the remaining coordinates.
Use orthonormal frames respecting this sum.
The correction is a direct sum by uniqueness, and its compressed part has odd horizontal dimension for sufficiently small \(C_p'\kappa\).
Indeed in these finitely many fixed dimensions the two compact isotropic parity classes have positive separation, and both the correction and an odd plane are close to the compressed graph.
The vertical summand contributes zero horizontal dimension.
Parity persists to \(t=1\), proving \(d_-(G)\le 6 C_p'(1+L)^2\kappa\) in the small case.

For \(p=1\), if \(\Lambda\le4 K_*\) there is nothing to prove for the gap.
Otherwise the symmetric part of \(B\) has norm at least \(\Lambda/2\).
By symmetric polarization its norm is the maximum absolute value of its quadratic form on unit vectors, using the parallelogram identity in the polarization bound.
After a unitary congruence write
\[
          B=\begin{pmatrix}b&c\\ f&R\end{pmatrix},\qquad
          |b|\ge\Lambda/2,\qquad D=R-fc/b.
\]
We have \(\|f-c^{\mathsf T}\|\le K_*\) and \(\|D+D^{\mathsf T}\|\le2K_*/|b|\), since \(b v^{\mathsf T}D v\) is the determinant in (2) using the first axis and \((0,v)\).
Parametrize \(x=Bw\) by \(x_1,w'\) as
\[
             w_1=x_1/b-c w'/b,\qquad x'=f x_1/b+D w'.
\]
Omit the term \(x_1/b\) in \(w_1\), replace \(f\) by \(c^{\mathsf T}\) and \(D\) by its skew part.
The resulting plane is isotropic with horizontal dimension one.
Both frames contain the parameters as coordinates, so the gap is at most \(3 K_*/|b|\), with no factor involving the size of \(D\).
This gives the lower bound in (1) by (5) for all \(p\).

If \(H\) is singular replace it by \(H+tI\) for arbitrarily small regular \(t\), keeping full invertibility.
Both maxima defining \(\rho\) stay positive at the limit by the [general minor criterion](Yin_C_F0425_v1.md#statement).
Every quantity in (1) is continuous there, including the maximum over a compact set of skew perturbations.
This ends the numerical proof.

<a id="transfer"></a>
## Passing to the algebraic sheets

Use the [rank-one comparison](Yin_C_F0540_v1.md#statement) for \(r=1\) and the [shorter comparison](Yin_C_F0542_v1.md#statement) for \(r\ge2\).
They apply at cutoffs \(p,p+1\) with the same prescribed minor term, using both inclusions and enlarging the two initial spaces by those of the preceding cutoff if needed.
Indeed for \(r\ge2\) the preceding cutoff is \(r\).
Write \(V_0,W_0\) for the corresponding level-independent ordinary inclusions in the first and second spaces.

Choose a level-independent ordinary marked space \(E\) containing \(V_0\) such that \(D_O^*\bar E\supseteq W_0\).
To do this include the conjugates of all coefficient columns of \((D_O^*)^{-1}W_0\), using a basis matrix for \(W_0\) and expanding in the bounded list of conjugate monomials.
This costs \(O(\dim W_0)\) dimensions.
One may use a fixed basis of the finite-dimensional span of the monomials to read the coefficients linearly and make this selection measurable.
Use any enlargement as in the statement.
The two spaces in the comparison are then the omitted axes plus \(E\) and the omitted axes plus \(D_O^*\bar E\).
The adjoint row basis for the second ordinary space uses rows \(v^{\mathsf T}D_O\) for basis columns \(v\) of \(E\).
Their exterior degree is \(O(\dim E)=o(n)\).
This is the [congruence choice of spaces](Yin_C_F0511_v1.md#pairing) with the second inclusion also enforced.

The ordinary columns of \(U\) are an isometry onto the ordinary complement of \(E\).
Their conjugates map onto the ordinary complement of \(\bar E\), which \(D_O^{-1}\) takes bijectively to the ordinary complement of \(D_O^*\bar E\).
Hence all singular values of \(B\) and of the projected inverse in the original comparison agree up to the two factors \(\max(1,\|D_O\|),\max(1,\|D_O^{-1}\|)\) in the two inequalities.
Replacing the first \(p\) positive logarithms in that comparison by \(\log\Lambda\) costs \(o(n)\) in the stated norms.
Subtracting the comparisons at \(p,p+1\) gives \(\log L=o(n)\) in the same norms.

Also \(\log V=o(n)\) there.
Indeed on the [ordinary sites](Yin_C_F0502_v1.md#statement) diagonals have modulus at most one, and almost surely all strict upper entries in normalized units have modulus at most \(n^3\) eventually, by the second moments, a union bound and summation.
Thus \(V\) is bounded by a fixed polynomial in \(n\) times \(1+\|D_O\|\) and one plus the sum of absolute channel entries, since the ordinary compression uses only these sites on both sides.
Positive logarithms of the fixed algebraic factors are locally in all the stated norms by the [area bound](Yin_C_F0506_v1.md#statement).

Finally each signed or unsigned minor in the two maxima for \(\rho\) has entry expression degree \(O(k+1)=o(n)\) after taking the determinant and any indicated sum.
All fields and generators are fixed and the two families are nonzero.
Apply the same area bound to each family with the maximum norm, obtaining \(\log\rho=a_n+o(n)\) for real scalars \(a_n\).
Now (1) gives
\[
                        \log K_p(B)=\log\Lambda+a_n+o(n)
\]
in all stated norms, proving (3).
The replacement in the Brown criterion follows by adding over the finitely many blocks and shifting the constants.
For the summability version the pathwise equivalence in every coupling between vanishing oscillations and weak convergence gives equivalence to summability by using independent sizes for necessity and the first Borel–Cantelli lemma for sufficiency, exactly as in that criterion.
Maxima in the new test are measurable by continuity on fixed compact numerical sets and standard finite-dimensional basis selection.
This application is to the [almost-sure planar question](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) with no extra random entries.

## Current assessment

[Selected decision](#decision-skew-reviewed)

## Assessment history

### Decision skew-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T03:58 |
| status | open |
| reason | The bounded-rank determinant test removes a factor expressed by signed small minors. Independent verification of the quantitative comparison and its application is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Numerical comparison](#statement) | All ranks, both parities, including (2) and singular marked blocks. |
| argument | [Form estimates](#argument) | Correction and the two directions of the graph distance estimate. |
| support | [Finite dimensions](#finite) | Zero set and quantitative estimate at bounded order. |
| support | [Compression](#compression) | Uniform rank bound, interpolation, rank two and passage to the singular case. |
| support | [Planar version](#brown) | Almost-sure comparison for the original arrays and the summability criterion. |
| support | [Transfer](#transfer) | Simultaneous projections, field expressions and oscillations. |
| support | [Task](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Unmodified planar convergence. |
| dependency | [Signed minors](Yin_C_F0425_v1.md#statement) | Positivity with singular principal block and identification when invertible. |
| dependency | [Graph ratio](Yin_C_F0422_v2.md#statement) | Upper estimate in terms of odd horizontal parity. |
| dependency | [Pivot frames](Yin_C_F0422_v2.md#chart) | Bound for the normalized orthogonal complement. |
| dependency | [Isotropic sign](Yin_C_F0422_v2.md#cancellation) | Both vertical parities and the frame identity. |
| dependency | [Coordinate change](Yin_C_F0422_v1.md#upper) | Minor perturbation estimate before parity is used. |
| dependency | [Strict comparison](Yin_C_F0509_v1.md#statement) | Spaces, normalization and arbitrary principal blocks. |
| dependency | [First cutoff](Yin_C_F0540_v1.md#statement) | Cutoffs r and higher with the same minor term. |
| dependency | [Second cutoff](Yin_C_F0542_v1.md#statement) | Cutoff r minus one for r at least two with both inclusions. |
| dependency | [Congruence](Yin_C_F0511_v1.md#pairing) | Choice of the second space and singular comparison. |
| dependency | [Ordinary sites](Yin_C_F0502_v1.md#statement) | Diagonal bound and size of the omitted set. |
| dependency | [Area estimate](Yin_C_F0506_v1.md#statement) | A constant for each family of signed and unsigned minors. |
| dependency | [Affine criterion](Yin_C_F0510_v1.md#statement) | Pathwise equivalence, exact and projective events, and the independent-size test. |

### Decision skew-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T04:05 |
| status | proved |
| reason | The independent review verifies the comparison at arbitrary heights, the bounded-dimensional compression, both parity cases and the transfer including singular marked blocks. For the summability version use one fixed single-size rule valid also in the independent coupling. This does not establish that the remaining determinant ratios have small oscillation. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Numerical comparison](#statement) | All ranks, both parities, including (2) and singular marked blocks. |
| argument | [Form estimates](#argument) | Correction and the two directions of the graph distance estimate. |
| support | [Finite dimensions](#finite) | Zero set and quantitative estimate at bounded order. |
| support | [Compression](#compression) | Uniform rank bound, interpolation, rank two and passage to the singular case. |
| support | [Planar version](#brown) | Almost-sure comparison for the original arrays and the summability criterion. |
| support | [Transfer](#transfer) | Simultaneous projections, field expressions and oscillations. |
| support | [Task](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Unmodified planar convergence. |
| dependency | [Signed minors](Yin_C_F0425_v1.md#statement) | Positivity with singular principal block and identification when invertible. |
| dependency | [Graph ratio](Yin_C_F0422_v2.md#statement) | Upper estimate in terms of odd horizontal parity. |
| dependency | [Pivot frames](Yin_C_F0422_v2.md#chart) | Bound for the normalized orthogonal complement. |
| dependency | [Isotropic sign](Yin_C_F0422_v2.md#cancellation) | Both vertical parities and the frame identity. |
| dependency | [Coordinate change](Yin_C_F0422_v1.md#upper) | Minor perturbation estimate before parity is used. |
| dependency | [Strict comparison](Yin_C_F0509_v1.md#statement) | Spaces, normalization and arbitrary principal blocks. |
| dependency | [First cutoff](Yin_C_F0540_v1.md#statement) | Cutoffs r and higher with the same minor term. |
| dependency | [Second cutoff](Yin_C_F0542_v1.md#statement) | Cutoff r minus one for r at least two with both inclusions. |
| dependency | [Congruence](Yin_C_F0511_v1.md#pairing) | Choice of the second space and singular comparison. |
| dependency | [Ordinary sites](Yin_C_F0502_v1.md#statement) | Diagonal bound and size of the omitted set. |
| dependency | [Area estimate](Yin_C_F0506_v1.md#statement) | A constant for each family of signed and unsigned minors. |
| dependency | [Affine criterion](Yin_C_F0510_v1.md#statement) | Pathwise equivalence, exact and projective events, and the independent-size test. |
| review | [Independent review](../audits/reviews/Yin_R_F0547_v1.md#finding) | Independent review of the skew determinant tests and the projected Brown comparison. |
