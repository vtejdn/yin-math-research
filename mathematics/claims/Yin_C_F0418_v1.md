---
author: Yin
---

# A criterion using two planar levels under truncated diagonal negligibility

<a id="statement"></a>
## Matrix polynomials and rational functions on every Hermitian tuple

Use [independent Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) with centered strict upper entries of second absolute moment \(1/N\), (L-off) and (D-trunc) in every color.
Write \(W\) for the input tuple and \(X\) for the tuple with all diagonals set to zero.
Take any fixed \(m\)-square matrix polynomial or an [R1 realization](Yin_C_F0394_v4.md#statement)
\[
         R=D-CQ^{-1}B,\qquad
         L_w=\begin{pmatrix}D-wI&C\\ B&Q\end{pmatrix},
\]
with fixed affine blocks and \(Q\) invertible at every finite Hermitian tuple.
Let \(\mu_N\) be the empirical eigenvalue probability of \(R(W)\), with algebraic multiplicities, and \(\mu\) the Brown probability of \(R(s)\) for free standard semicirculars with normalized traces.
Use \(U_\nu(w)=\int\log|w-y|\,d\nu(y)\), \(\ell(\nu)=\int\log^+|y|\,d\nu(y)\).

Outside the spectrum of \(R(0)\), normalize by \(L_w(0)^{-1}\) on the left and use [a composition flag](Yin_C_F0394_v4.md#compression) of the noise coefficients.
Write \(M_a(w)=1+\sum_j B_{aj}(w)\otimes W_j\) for the monic diagonal pencils, counting multiplicity.
Choose a Borel flag by unitary coordinates.
Use the [exceptional sites](Yin_C_F0416_v1.md#choice) \(T\), with initial set all sites where some \(|W_{j,ii}|>1\), and with all colors for the construction.
Write \(O=T^c\).
All pencils use the same \(T\), independent of the planar level.
For each block form
\[
  H_a=(M_a)_{T,T},\quad
  K_a=(M_a)_{O,T} H_a^{-1}(M_a)_{T,O},\quad
  S_a=(M_a)_{O,O}-K_a,\qquad
  Z_N(w)=\frac1{mN}\sum_a\log^-s_{\min}(S_a).                          \tag{1}
\]
Identity blocks contribute zero.
Empty blocks have determinant one and no singular loss.
All inverses in (1) exist almost everywhere in \(w\) for each sample by the Schur identity on the common principal restriction, using R1.
Define the statistic to be zero at excluded levels.

There is a real \(b_N\) independent of the level, specified [below](#coefficient), such that for \(w\) uniform on any fixed disk centered at zero of positive finite radius, independently of the arrays,
\[
               U_{\mu_N}(w)-U_\mu(w)=b_N-Z_N(w)+o_{\mathbb P}(1).        \tag{2}
\]
The error is in joint probability.
No bound on \(b_N\) or \(Z_N(w)\) is required.
In particular the following are equivalent.

1. \(\mu_N\Rightarrow\mu\) weakly in probability.
2. On every such disk, \(Z_N(w)-Z_N(w')\to0\) in probability for two independent uniform levels \(w,w'\) independent of the arrays, using the **same sample** at both levels.
3. The centered potentials \(U_{\mu_N}-\ell(\mu_N)\) converge to \(U_\mu-\ell(\mu)\) in probability in every finite \(L^p_{\rm loc}\), \(p\ge1\).

These imply mean weak convergence and convergence to zero in every finite positive moment of each centered norm error.
Ordinary potential convergence in the same local norms in probability is equivalent to \(b_N-Z_N(w)\to0\) in joint probability on every such disk.
The statements allow all cross-size couplings.

<a id="classes"></a>
## Cases with a vanishing last loss

The following sufficient conditions imply \(Z_N(w)\to0\) in joint probability, hence all three assertions and
\[
            U_{\mu_N}-b_N\to U_\mu
              \quad\text{in probability in every finite }L^p_{\rm loc},
       \qquad \ell(\mu_N)-b_N\to\ell(\mu)\quad\text{in probability}.    \tag{3}
\]
In particular the ordinary convergence in this case is equivalent to \(b_N\to0\) in probability.

Use the following tests at almost every level separately for each nonconstant block, writing \(\mathcal A\) for its active colors and \(q\) for its size.
It suffices that for each such block and level at least one of the following holds.

* \(q=1\).
* With the [common phase distances](Yin_C_F0406_v3.md#statement),
\[
       \liminf_N\min_{\sigma}
              \big(d_N(\mathcal A,\sigma)+r((B_{aj}(w))_{j\in\mathcal A},\sigma)\big)>0 .
                                                                         \tag{4}
\]
* After a common deterministic diagonal unitary conjugation, which may vary with \(N\), the full inputs of the active colors satisfy \(W_j^{\mathsf T}=\sigma_j W_j\) almost surely with fixed signs.
  Thus an imaginary skew color has zero diagonal.
  Use fixed conjugations per active set and sign pattern.

The tests also apply on subsequences and can be combined by the subsequence criterion.
For instance, if every color has a positive lower limit of its average \(1-|N\mathbb E[(W_{j,il})^2]|\) over ordered off-diagonal positions, this proves weak and mean convergence for **every** fixed matrix polynomial and R1 realization under (D-trunc).
Allowing arbitrary diagonals in the skew colors while retaining only exact off-diagonal axes is a different question.
A [two-channel example](../ledger/Yin_L_F0080_v3.md#skew) shows why \(Z_N(w)\to0\) would be too strong in general.

<a id="singular"></a>
## Comparing each ordinary part with the zero-diagonal pencil

Fix a disk.
Use [the compact exhaustion](Yin_C_F0394_v4.md#compression) with fixed block sizes and active colors, bounding each active coefficient norm below positively.
It suffices to work with independent uniform levels on each positive-area patch, since the total discarded area may tend to zero.
Use \(J^\pm(Y)=\sum_i\log^\pm s_i(Y)\).
Write \(M_a^0\) for the full pencil on \(X\).
We claim in joint probability
\[
  \frac1N\left(
       \log|\det S_a|+\log^-s_{\min}(S_a)
                    -J^+(K_a)-\log|\det M_a^0|
          \right)\longrightarrow0 .                                    \tag{5}
\]

The [elimination estimates](Yin_C_F0416_v1.md#statement) apply with the common set and with \(D_i\) there equal to the site diagonal of the noise contribution.
Indeed \(|T|=o_{\mathbb P}(N)\), the remaining diagonal blocks are bounded, and their normalized squared sum tends to zero in probability by (D-trunc) and Markov.
The correction uses only the revealed data and its two ranges are in the spans of the cross columns in all channels, by Hermitian reflection.
The [second-index result](Yin_C_F0417_v1.md#statement) gives the vanishing normalized negative log excess from index two.
For \(M_a^0\) the [general probability proof](Yin_C_F0406_v4.md#axes) through [the final exclusion](Yin_C_F0406_v4.md#finish) gives vanishing first negative log divided by \(N\), and [the sum from the second index](Yin_C_F0406_v2.md#statement) controls the rest of any fixed logarithmic list.
For the tail after a sufficiently long such list use [the integrated estimate (9)](Yin_C_F0394_v4.md#compression) for these zero-diagonal inputs.
Its almost-sure iterated bound implies the required joint probability bound by Markov in the level and reverse Fatou on the probability bounds capped at one.
Thus the full negative logs of \(M_a^0\) have negligible normalized excess.

The singular laws agree asymptotically on bounded continuous tests in joint probability.
Indeed deleting the diagonal adds a term of arbitrarily small norm plus a term of rank \(o_{\mathbb P}(N)\).
Principal erasure and the Schur correction cost \(O(|T|)\) in rank after zero padding.
Use the [weak singular comparison](Yin_C_F0397_v1.md#weak) at each fixed level and integrate the probabilities.
In particular the normalized negative log sums agree in probability after omitting the first loss for \(S_a\), by clipping at fixed height before using the two excess estimates.

For the positive sums remove the first \(q|T|\) largest singular values of \(S_a\), restricting to \(|T|\le N/2\) as we may.
Their positive logs sum to \(J^+(K_a)+o_{\mathbb P}(N)\) by [the perturbation estimate (7)](Yin_C_F0398_v2.md#proof), since \(\operatorname{rank}K_a\le q|T|\) and \((M_a)_{O,O}\) has squared Hilbert--Schmidt norm \(O_{\mathbb P}(N)\).
For the remaining positive tail use the rank inequality with that same square bound, and use the square bound directly for \(M_a^0\).
Clipping again proves (5).

<a id="rational"></a>
## Splitting with rational coefficients before specialization

To control the positive terms we need rational coefficients in \(w\) and similarity to a **direct sum**, since upper triangular extensions could change large singular directions.
Here is a construction for any finite tuple over the field \(K=\mathbb C(w)\).

Take a composition flag over \(K\) by successive choices of invariant subspaces, and keep just its diagonal blocks.
For a single irreducible quotient over \(K\) let \(\mathcal B\) be its unital generated algebra of matrices.
The trace pairing \(\operatorname{Tr}(uv)\) is nondegenerate on \(\mathcal B\).
Indeed its radical is an ideal and every element \(u\) of the radical is nilpotent, since all its positive power traces vanish and the characteristic is zero.
If \(uv\ne0\) for some vector \(v\), then \(\mathcal B uv\) is the whole space by irreducibility.
There is an \(a\in\mathcal B\) with \(auv=v\), impossible for the nilpotent \(au\).
This proves the assertion.

Take a word basis of the algebra, using the empty word also in the spanning list.
Its finite Gram matrix remains invertible under specialization outside a finite set of levels.
The multiplication and generating identities expressed in the same basis remain true there, after excluding their finitely many poles.
Thus the specialized algebra has nondegenerate trace pairing.
In a numerical composition flag map this algebra to the direct sum of full matrix algebras on one representative of each distinct simple class.
This map is onto by [the finite tuple trace argument](Yin_C_F0394_v2.md#rank).
The kernel has zero trace pairing with every element, since all diagonal blocks vanish on the kernel.
Hence it is an isomorphism.
A module for this direct sum splits into copies of the natural modules.
Indeed first use the central identity projections and then apply matrix units \(E_{i1}\) to a basis of the range of \(E_{11}\) in each part.
This proves complete reducibility of the specialized quotient.
In particular an irreducible block over \(K\) need not remain irreducible.

It follows that the monic pencil \(\widehat M(w)\) obtained by retaining all the rational diagonal blocks over \(K\) is numerically similar almost everywhere, by a channel matrix, to \(\bigoplus_a M_a(w)\).
Indeed specialization of the original rational flag gives a flag of the same tuple, and the constituents with multiplicities are independent of the composition flag.
For the latter statement one can use the equal trace on every word and the simultaneous surjectivity just used on the union of simple classes from both flags, testing one matrix unit of trace one at a time.
The similarity and inverse can be taken Borel and bounded on a further exhaustion.
For example take a Borel basis of the intertwiners by pivot elimination, and the first rational complex combination with nonzero determinant, which exists by density.
The similarity commutes with physical restriction, so it applies also to the corresponding eliminated blocks and to the corrections.

<a id="coefficient"></a>
## The common coefficient and the denominator

Write \(b\) for the channel size of \(L_w\), \(k=|T|\), and \(\widehat H,\widehat K\) for the eliminated block and correction of \(\widehat M\).
The preceding similarity gives
\[
   \log|\det\widehat H|=\sum_a\log|\det H_a|,\qquad
                 J^+(\widehat K)=\sum_a J^+(K_a)+o_{\mathbb P}(N) .      \tag{6}
\]
Indeed at most \(bk\) singular values of the correction are nonzero, and each changes by at most the condition number of the similarity as a multiplicative factor in either direction.
Work on bounded patches and then exhaust.
This incurs no error proportional to the largest individual log.

Choose a nonzero fixed polynomial \(p(w)\) clearing the denominators of the rational channel coefficients of \(\widehat M\).
Use every bordered minor
\[
       f_{I,J}(w)=p(w)^{2bk}\det\begin{pmatrix}
              \widehat H&\widehat M_{T,J}\\
              \widehat M_{I,T}&0_{r,r}
              \end{pmatrix},
             \qquad |I|=|J|=r\le\min(bk,b(N-k)),                     \tag{7}
\]
where \(T\) in block indices keeps all channels and \(I,J\) are individual channel coordinates on \(O\).
The exponent clears all denominators, and every degree is at most \(C k\) for a fixed \(C\).
These polynomials include the cleared determinant at \(r=0\), which is nonzero as a polynomial by the characteristic determinant on \(T\).
Let \(c_N>0\) be the largest absolute coefficient of this family.
Use
\[
            b_N=\frac{\log c_N-\log|\det Q(W)|+\log|\det Q(X)|}{mN}.   \tag{8}
\]
Empty denominator blocks have determinant one.

The [bordered minor estimate](Yin_C_F0403_v2.md#minors) gives
\[
                 \log|\det\widehat H|+J^+(\widehat K)
                                    =\log c_N+o_{\mathbb P}(N).         \tag{9}
\]
Indeed the absolute maximum in (7) over the minors at the given level agrees with \(|p|^{2bk}|\det\widehat H|\exp J^+(\widehat K)\) up to the factor \(\max_{r\le\min(bk,b(N-k))}\binom{b(N-k)}r\), by the exterior powers.
Its log is \(o_{\mathbb P}(N)\).
The pointwise upper coefficient bound and the lower bound by factoring a polynomial attaining \(c_N\) cost \(O_R(1+k)\) in disk \(L^1\) for the logarithms.
The same holds for \(2bk\log|p|\), so joint probability gives (9).
This comparison uses only the fixed degree constant and the number of exceptional sites.

The Schur determinant identity and flag yield
\[
     mN U_{\mu_N}(w)=N\log|\det L_w(0)|-\log|\det Q(W)|
                         +\sum_a(\log|\det H_a|+\log|\det S_a|).
\]
Subtract the formula for \(R(X)\) with the individual full blocks \(M_a^0\).
Apply (5), (6) and (9).
The [zero-diagonal probability limit](Yin_C_F0406_v4.md#statement) gives convergence of the subtracted potential to \(U_\mu\) in joint probability by Markov in the level.
This proves (2).

<a id="two"></a>
## Two independent levels

Write \(V_N=U_{\mu_N}-U_\mu\) and
\[
             Y_N=V_N-\ell(\mu_N)+\ell(\mu).
\]
The [centered kernel](Yin_C_F0393_v1.md#kernel) gives deterministic uniform bounds on every finite disk norm of \(Y_N\), and weak convergence in probability implies the asserted centered norm limits by continuity.
The bounds give convergence of all the stated positive moments.
Mean weak convergence follows by boundedness of the weak tests.
Centered norm convergence implies \(Y_N(w)-Y_N(w')\to0\) in probability, which by (2) gives the two-level condition.

Conversely that condition implies \(Y_N(w)-Y_N(w')\to0\) in probability.
Its uniform second moment bound at the random levels gives convergence in mean absolute error.
By Jensen and integration, \(Y_N\) minus its sample average over the disk therefore tends to zero in mean disk \(L^1\) norm.
Taking a distributional Laplacian against smooth tests supported in the disk kills both scalar terms and gives convergence of measure tests in probability.
Since the disks exhaust the plane and the limit has full mass, a countable determining class and subsequence extraction yield weak convergence in probability.

If \(V_N(w)\to0\) in joint probability then \(\ell(\mu_N)-\ell(\mu)\) is tight by the uniform centered bound at the level.
All the disk norms of \(V_N\) are thus tight.
At every fixed positive tolerance the area of its exceedance goes to zero in probability by Markov and integration.
Use Cauchy--Schwarz with the tight norm at power \(2p\) there to get convergence to zero in disk \(L^p\) in probability.
The converse follows at once by Markov in the level, so (2) gives the ordinary potential criterion.
The same argument for \(V_N-b_N\), followed by subtraction of the centered convergence, gives (3) when \(Z_N\to0\).

<a id="last"></a>
## Applying the first-index tests

For a block satisfying (4), exhaust further by fixing a positive rational lower bound and starting size for the minimum.
The [coefficient test after elimination](Yin_C_F0417_v1.md#signed) applies and gives \(N^{-1}\log^-s_{\min}(S_a)\to0\) in joint probability.
All unused colors in the set construction can be retained with zero coefficients.
The estimates of good rows and of the common exterior sets may use all colors and the signed test uses just the active ones.

Under the exact transpose hypothesis, let \(\sigma\) be the actual signs.
If the coefficient distance \(r(B,\sigma)>0\) on the block, (4) holds.
Indeed in the indicated coordinates the pseudovariances equal the signs, and any pattern differing in one sign has distance bounded below by \(1-2/N\), since the opposite sign contributes \(1-2/N+|\sum_i\lambda_i|^2/N^2\) and \(N^{-2}\sum_{i,l}\bar\lambda_i\lambda_l\ge0\) for any unit phases \(\lambda_i\).
Changing coordinates just reparametrizes the minimizing phases.
Otherwise take the [signed intertwiner](Yin_C_F0406_v2.md#exact) \(S\) with \(S B_j=\sigma_j B_j^{\mathsf T}S\) and \(S^{\mathsf T}=\tau S\).
Exhaust so that \(S,S^{-1}\) are bounded.
The full left multiplied pencil, its principal blocks and its Schur complement have transpose sign \(\tau\), by direct transposition and the inverse formula.
The same is then true of its correction \(SK_a\).
Apply [the first transpose test](Yin_C_F0417_v1.md#restore).
This proves the claimed conclusion on these sets.

It remains to treat a scalar monic block.
For almost every level under consideration, with probability one over all inputs and sizes, **all** principal restrictions of every monic block are invertible.
Indeed the characteristic determinant argument at (1) applies to every principal restriction, and Fubini suffices.
Fix such a level, write \(\gamma=(\sum_j|B_j|^2)^{1/2}>0\), and divide the block by \(\gamma\).
The resulting pencil is a scalar linear form at the nonzero shift \(z=-1/\gamma\).
For noncollinear coefficients use the [scalar last-value proof](Yin_C_F0403_v2.md#proof) through [the phase exclusion](Yin_C_F0403_v2.md#phase) at this fixed level.
Specifically the elimination estimate and second-index bound apply at these fixed coefficients.
The initial set may be larger than in that proof in some positions and may omit positions where the combined diagonal exceeds one, since here the ordinary combined diagonal is bounded by the fixed sum of absolute coefficients and its normalized squared sum tends to zero.
The [small-coordinate proof](Yin_C_F0403_v2.md#gaps) uses just this fixed bound, the simultaneous principal dimension estimate and the off-diagonal tests.
The single-row polynomials and inverse identities hold almost surely by the preceding principal invertibility.
The deterministic reference phase, the clipped error and the last rectangle contradiction use only the fixed nonzero drift and that same diagonal bound.
In particular no averaging over levels is needed at these steps.
This proves the estimate in probability for each such level, hence in joint probability by integrating the bounded failure probabilities.

For collinear coefficients whose line is not the real axis, rotation makes the noise sum Hermitian and the rotated drift has nonzero imaginary part.
The compression of the full inverse to \(O\) is the inverse of \(S_a\), so its norm is bounded at this fixed level.
The case where all the coefficients in a nonconstant scalar block are real occurs on an area-null set.
Indeed each such coefficient is an eigenvalue of the corresponding rational channel matrix before taking the flag.
Outside a finite set each of its distinct roots is given locally by a holomorphic branch, by taking the square-free part of the characteristic polynomial over \(\mathbb C(w)\) and excluding the poles and zeros of its discriminant.
A nonconstant branch takes real values only on an area-null set, by local inversion off its isolated critical points.
A countable cover suffices.
Constant roots are among finitely many possibilities, by specializing at a regular point.
Thus on any remaining positive-area set with real scalar coefficients, one fixed nonzero real tuple would occur on a positive-area subset.
Choose a real scalar input tuple annulling the corresponding monic form.
Then \(\det L_w\) at this input vanishes on that subset by the flag.
This contradicts R1 and its characteristic polynomial of degree \(m\).
This finishes all the sufficient cases.

## Current assessment

[Selected decision](#decision-levels-reviewed)

## Assessment history

### Decision levels-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T17:06 |
| status | open |
| reason | A rational splitting and the coefficients of small bordered determinants isolate the level dependence of the last logarithms. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Two levels](#statement) | Probability criteria, centered moments, ordinary potential and the common scalar. |
| support | [Sufficient classes](#classes) | Scalar blocks, signed separation and exact signed axes. |
| argument | [Ordinary part](#singular) | Full proof including the zero-diagonal comparison. |
| support | [Rational splitting](#rational) | Trace pairing, specialization of irreducible quotients and numerical similarity. |
| support | [Coefficients](#coefficient) | Clearing denominators and comparing the joined correction. |
| support | [Two-level test](#two) | Tightness, centered kernel and distributional Laplacian. |
| support | [Last index](#last) | Conjugations, signs, scalar branches and fixed-level application of the row argument. |
| dependency | [Input law](../tasks/Yin_T_F0013_v2.md#input-model) | Independence, second moments, Lindeberg condition and truncated diagonals. |
| dependency | [R1 realization](Yin_C_F0394_v4.md#statement) | Matrix polynomials, affine denominator and bounded free evaluation. |
| dependency | [Composition flags](Yin_C_F0394_v4.md#compression) | Joint compression, determinant identity, compact exhaustion and zero-diagonal integrated bound. |
| dependency | [Trace pairing](Yin_C_F0394_v2.md#rank) | Numerical surjectivity onto distinct simple matrix algebras. |
| dependency | [Probability theorem](Yin_C_F0406_v4.md#statement) | Zero-diagonal R1 output potential. |
| dependency | [Nonconstant blocks](Yin_C_F0406_v4.md#axes) | Random-level first-index estimate for zero diagonal. |
| dependency | [Final exclusion](Yin_C_F0406_v4.md#finish) | Closure of the zero-diagonal block estimate. |
| dependency | [Logarithmic list](Yin_C_F0406_v2.md#statement) | Initial indices from two for zero diagonal. |
| dependency | [Signed equivalence](Yin_C_F0406_v2.md#exact) | Normalization and transpose sign of an intertwiner. |
| dependency | [Distances](Yin_C_F0406_v3.md#statement) | Phase and coefficient metrics. |
| dependency | [Elimination](Yin_C_F0416_v1.md#statement) | Allowed corrections and revelation rule. |
| dependency | [Common sites](Yin_C_F0416_v1.md#choice) | One construction with all colors and no level dependence. |
| dependency | [Second index](Yin_C_F0417_v1.md#statement) | Tail excess on ordinary Schur complements. |
| dependency | [Signed test](Yin_C_F0417_v1.md#signed) | Lower distance condition at an independent level. |
| dependency | [Transpose test](Yin_C_F0417_v1.md#restore) | Exact signs on both the principal block and the correction. |
| dependency | [Singular limits](Yin_C_F0397_v1.md#weak) | Array comparison and low-rank modifications. |
| dependency | [Positive sums](Yin_C_F0398_v2.md#proof) | Comparison on the largest singular values. |
| dependency | [Bordered minors](Yin_C_F0403_v2.md#minors) | Exterior norm and polynomial coefficient calculation. |
| dependency | [Scalar restriction](Yin_C_F0403_v2.md#proof) | Scalar last index and initial reduction. |
| dependency | [Principal tests](Yin_C_F0403_v2.md#gaps) | Unrestricted eliminated coordinates at fixed nonzero shift. |
| dependency | [Scalar phase](Yin_C_F0403_v2.md#phase) | Noncollinear pair argument and the contradiction on ordinary sites. |
| dependency | [Centered norm](Yin_C_F0393_v1.md#kernel) | Centered kernel, uniform bounds and weak continuity. |

### Decision levels-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T17:12 |
| status | proved |
| reason | Independent inspection verifies the rational splitting, common coefficient, two-level comparison and all the stated sufficient cases. The remaining losses are compared on one sample. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Two levels](#statement) | Probability criteria, centered moments, ordinary potential and the common scalar. |
| support | [Sufficient classes](#classes) | Scalar blocks, signed separation and exact signed axes. |
| argument | [Ordinary part](#singular) | Full proof including the zero-diagonal comparison. |
| support | [Rational splitting](#rational) | Trace pairing, specialization of irreducible quotients and numerical similarity. |
| support | [Coefficients](#coefficient) | Clearing denominators and comparing the joined correction. |
| support | [Two-level test](#two) | Tightness, centered kernel and distributional Laplacian. |
| support | [Last index](#last) | Conjugations, signs, scalar branches and fixed-level application of the row argument. |
| dependency | [Input law](../tasks/Yin_T_F0013_v2.md#input-model) | Independence, second moments, Lindeberg condition and truncated diagonals. |
| dependency | [R1 realization](Yin_C_F0394_v4.md#statement) | Matrix polynomials, affine denominator and bounded free evaluation. |
| dependency | [Composition flags](Yin_C_F0394_v4.md#compression) | Joint compression, determinant identity, compact exhaustion and zero-diagonal integrated bound. |
| dependency | [Trace pairing](Yin_C_F0394_v2.md#rank) | Numerical surjectivity onto distinct simple matrix algebras. |
| dependency | [Probability theorem](Yin_C_F0406_v4.md#statement) | Zero-diagonal R1 output potential. |
| dependency | [Nonconstant blocks](Yin_C_F0406_v4.md#axes) | Random-level first-index estimate for zero diagonal. |
| dependency | [Final exclusion](Yin_C_F0406_v4.md#finish) | Closure of the zero-diagonal block estimate. |
| dependency | [Logarithmic list](Yin_C_F0406_v2.md#statement) | Initial indices from two for zero diagonal. |
| dependency | [Signed equivalence](Yin_C_F0406_v2.md#exact) | Normalization and transpose sign of an intertwiner. |
| dependency | [Distances](Yin_C_F0406_v3.md#statement) | Phase and coefficient metrics. |
| dependency | [Elimination](Yin_C_F0416_v1.md#statement) | Allowed corrections and revelation rule. |
| dependency | [Common sites](Yin_C_F0416_v1.md#choice) | One construction with all colors and no level dependence. |
| dependency | [Second index](Yin_C_F0417_v1.md#statement) | Tail excess on ordinary Schur complements. |
| dependency | [Signed test](Yin_C_F0417_v1.md#signed) | Lower distance condition at an independent level. |
| dependency | [Transpose test](Yin_C_F0417_v1.md#restore) | Exact signs on both the principal block and the correction. |
| dependency | [Singular limits](Yin_C_F0397_v1.md#weak) | Array comparison and low-rank modifications. |
| dependency | [Positive sums](Yin_C_F0398_v2.md#proof) | Comparison on the largest singular values. |
| dependency | [Bordered minors](Yin_C_F0403_v2.md#minors) | Exterior norm and polynomial coefficient calculation. |
| dependency | [Scalar restriction](Yin_C_F0403_v2.md#proof) | Scalar last index and initial reduction. |
| dependency | [Principal tests](Yin_C_F0403_v2.md#gaps) | Unrestricted eliminated coordinates at fixed nonzero shift. |
| dependency | [Scalar phase](Yin_C_F0403_v2.md#phase) | Noncollinear pair argument and the contradiction on ordinary sites. |
| dependency | [Centered norm](Yin_C_F0393_v1.md#kernel) | Centered kernel, uniform bounds and weak continuity. |
| review | [Independent review](../audits/reviews/Yin_R_F0422_v1.md#finding) | All assertions including the scalar specialization, exact transpose branches, rank perturbations and potential modes. |
