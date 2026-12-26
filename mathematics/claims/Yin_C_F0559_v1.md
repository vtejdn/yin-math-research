---
author: Yin
---

# One level-independent scale for a fitted drift and a transpose error

<a id="statement"></a>
## The coefficient and site choices

Use [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) under (L-off), (D-trunc) and any coupling across sizes.
Use a strictly expanding tuple \(K_0,\ldots,K_g\) of order \(q\) over a fixed finite extension of \(\mathbb C(z)\), with \(K_j\ne0\) for \(j\ge1\),
\[
  K_d=e_1e_1^{\mathsf T},\qquad K_0^{\mathsf T}=-K_0,\qquad
  K_j^{\mathsf T}=-\sigma_j K_j,\qquad \sigma_j=\pm1 ,
\]
where \(d\) is one specified noise index.
Assume in the chosen coordinates
\[
           n^{-1}\sum_{j=1}^g\mathbb E
                     \|W_j^\circ-\sigma_j(W_j^\circ)^{\mathsf T}\|_{\rm HS}^2\to0
\]
for the zero-diagonal parts.
Put
\[
   P=I_n\otimes K_0+\sum_j W_j\otimes K_j,\qquad
   E_j=W_j-\sigma_j W_j^{\mathsf T},\qquad F=\sum_j E_j\otimes K_j .
\]
Thus \(P+P^{\mathsf T}=F\).
Use \(I_n\otimes A\) for a sitewise channel matrix, sometimes writing just \(A\) in channel products.

Fix deterministic \(r_n=o(n)\) of nonnegative integers.
Use the [original ordinary sites](Yin_C_F0502_v1.md#statement) with initial interval \(A_0\) and omitted sites \(T_0\).
There are a level-independent \(\epsilon\ge0\), an invertible field matrix \(G_*\) on channels, and a second ordinary preparation with interval \(A\supseteq A_0\) and omitted sites \(T\supseteq T_0\) having the following properties.
The scale and all tests may use the single-size inputs, while \(G_*\) uses only the diagonals and deterministic specifications.
Its first column is \(e_1\) and it and its inverse have representations of bounded degree in the fixed field generators with common denominators of bounded degree.
Off a fixed finite set of base points they tend uniformly to the identity on compact regular regions on all sheets, with the denominators bounded above and away from zero there for all sufficiently large sizes.
The new intervals and omitted sets have size \(o(n)\) almost surely and preserve the exposure of the remaining entries as in the original construction.

Let \(O=T^c\).
There is a site space \(\mathcal D\) on \(O\) satisfying the [enlarged polynomial visibility test](Yin_C_F0545_v1.md#visibility) for the **original** coefficients, including linear visibility off bounded sources outside \(A\), containing both \(\mathcal J=\sum_j\operatorname{ran}W_{j,O,T}\) and \(\overline{\mathcal J}\).
Almost surely eventually on every fixed compact regular region as above,
\[
   \left\|(\pi_{\mathcal D^\perp}\otimes I_q)
                       (\widetilde P+\widetilde P^{\mathsf T})_{O,O}\right\|
             \le C n^4\epsilon,\qquad \widetilde P=G_*^{-1}P .          \tag{1}
\]
The space can be taken closed under conjugation.
There is a graph for the marked letter as in the [numerical preparation](Yin_C_F0545_v1.md#statement) with the same cut and upper count assertions there, retained before reading the remaining marks, and with \(|d_{il}+d_{li}|\le C u_n\) for its directed increments, where \(u_n\) is deterministic and \(\mathbb P(\epsilon<u_n)\le n^{-4}\).

<a id="comparison"></a>
## Comparison with arbitrary fitted channel matrices

Write \(K_j=\sum_{\nu=1}^p b_\nu k_{\nu j}\) for \(j\ge1\) in a fixed complex basis of the span of their entries.
Let \(s_n\) be nonnegative integers with \(p s_n\le r_n\).
At one evaluation take any invertible channel matrices \(R,G\) and any \(0<\theta\le e^{-a n}\), \(a>0\), with
\[
 \begin{split}
        &\|R\|+\|G\|+\|R^{-1}\|+\|G^{-1}\|\le L_n,\\
        &\|G e_1-e_1\|+\|e_1^{\mathsf T}R-e_1^{\mathsf T}\|
                      +\max_j\|K_j R-G K_j\|\le L_n\theta,\\
        &\nu_{L_n\theta}\big(F+I_n\otimes(G^{-1}K_0R-K_0)\big)
                                                             \le s_n , \tag{2}
 \end{split}
\]
where \(L_n\ge1,\ \log L_n=o(n)\) are deterministic and \(\nu_t\) counts singular values strictly above \(t\).
Almost surely on each such compact patch, outside base sets of area tending to zero, simultaneously over sheets, all such choices satisfy
\[
                              \epsilon\le e^{o(n)}\theta .              \tag{3}
\]
The exceptional area conclusion means that for every fixed \(\xi>0\) the bound with \(e^{\xi n}\) holds off area tending to zero.
There is no lower restriction on \(\theta\).
The matrices in (2) need not vary regularly in the level, and the same \(\epsilon,G_*\) and sites work independently of these choices and of the sequences \(s_n,L_n\).
This is a preparation for the [almost-sure planar problem](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg).

<a id="argument"></a>
## Independent switches with arbitrary constant matrices

Put \(F_\nu=\sum_j E_j\otimes k_{\nu j}\) and
\[
       e=\min_{H_\nu}\max_\nu s_{r_n+1}^\downarrow(F_\nu+I_n\otimes H_\nu).
                                                                         \tag{4}
\]
Use sizes large enough that \(r_n<n\).
The minimum exists by continuity and coercivity since \(I_n\otimes H_\nu\) has at least \(n\) singular values of size \(\|H_\nu\|\).
These tests and the minimizing matrices can be chosen measurably by [real quantifier elimination](../audits/literature/Cos00/readme.md#ordered-real-field), with compact minimizer sets and lexicographic ties.
Take \(u_n\) to be the least value with \(\mathbb P(e\le u_n)\ge n^{-4}\), so \(\mathbb P(e<u_n)\le n^{-4}\).

Apply the [independent switching argument](Yin_C_F0545_v1.md#argument) on the off-diagonal blocks of the \(F_\nu\).
For two copies at an edge use the maximum of the block norm differences over \(\nu\).
There is a deterministic \(I\) of size \(o(n)\) such that off \(I\) the sum of the probabilities of distance above \(2u_n\) is \(o(n)\).
Indeed otherwise the vertex cover estimate gives a matching of size at least \(c n\) outside exponentially small probability on a subsequence.
For two successful assignments on that matching use the **rectangular** restriction with rows at the smaller endpoint of every matched edge and columns at the larger endpoint of every matched edge.
These sets are disjoint, so all \(I_n\otimes H_\nu\) disappear even for different minimizing choices.
The difference on this rectangle has one disjoint large block per changed edge in at least one of the \(p\) matrices.
Each difference has at most \(2r_n\) singular values above \(2u_n\).
Indeed the rectangular restrictions of the two rank approximants have error at most \(u_n\) each.
Thus at most \(2p r_n\) bits may differ, contradicting the threshold probability by the same Hamming ball bound.

Choose deterministic centers of radius \(2u_n\) off \(I\) by averaging over the second version.
Use transposed centers in the reverse orientation since \(F_\nu\) are symmetric.
Let \(B_0\) be the endpoints off \(I\) of pairs failing this center test, so \(|B_0|\le b_n'=o(n)\) at a deterministic rate almost surely eventually, with failures below every fixed inverse power, and \(B_0\cap A\) known from edges meeting \(A\).
In the marked color the change in \(F\) at the upper block of a candidate edge is \((d_{il}+d_{li})e_1e_1^{\mathsf T}\).
The [center thinning argument](Yin_C_F0545_v1.md#centers) therefore gives the stated candidate bounds, testing both versions and using any one fixed regular evaluation for the constant.
Use no retained edge touching \(I\).

Make numerical matrices \(B_\nu\) with these centers, true diagonal blocks outside \(I\), and zeros in all rows and columns touching \(I\).
They depend only on independent diagonal data.
For any minimizer in (4),
\[
       B_\nu+I_n\otimes H_\nu
                  =\text{a matrix of rank at most }r_n+q(|B_0|+|I|)
                         +\text{an error of norm at most }(1+2n)e       \tag{5}
\]
on \(u_n\le e\).
Indeed compare the compressed matrices off \(I\), where the discrepancy is bounded entrywise in block norm by \(2u_n\) apart from the \(B_0\times B_0\) site block.
Restore the constant matrix at \(I\) in rank.

<a id="shifts"></a>
## Fitting shifts from independent data

For each scalar channel block of \(B_\nu\) take the median eigenvalues of its Hermitian real and imaginary parts and form the complex number with these two coordinates.
Use order \(\lceil n/2\rceil\) in each ordered spectrum.
Call the resulting \(q\)-square matrix \(C_\nu\).
On the preceding good events (5) gives
\[
                               C_\nu=-H_\nu+O(n e).
\]
Indeed taking either Hermitian part of a scalar block costs at most twice the indicated rank.
A rank below \(n/2\) cannot move the median of a scalar Hermitian matrix, and the remaining error changes it by at most its norm.

Use the real linear map
\[
       \Phi(d)_\nu=\sum_j (1-\sigma_j)d_j k_{\nu j},\qquad
                   d_j\in\mathbb R,\quad d_j=0\text{ if }\sigma_j=1 ,
\]
where the argument is a vector of shifts, distinguished from the marked index by its components.
The tuple \((-H_\nu)_\nu\) lies within \(O(e)\) of the range of this map.
In fact take one real unit site vector \(v\) killing every scalar channel block of all the rank approximants in (4), possible since their joint real codimension is \(o(n)\).
Compression by \(v\) in sites gives the assertion, with shifts \(v^{\mathsf T}E_jv/2\) on the negative colors.
These values are real by Hermitian symmetry, while for a positive color \(v^{\mathsf T}E_jv=0\).

There is a deterministic \(\lambda_n\downarrow0\) such that almost surely eventually each \(F_\nu\) is a matrix of rank \(o(n)\) plus an error of norm at most \(\lambda_n\).
For the off-diagonal part first use the expected squared norm in the hypothesis to bound the expected singular count beyond any fixed tolerance by \(o(n)\).
Expose independent strict upper rows with their reflections.
A row change costs bounded rank, so independent bounded differences give the count \(o(n)\) almost surely for each fixed tolerance.
For the diagonal terms use independent counts at fixed thresholds and (D-trunc).
Choose the rate by taking the countable tests sufficiently slowly, for the given coupling.
Combining with (4) gives \(\|H_\nu\|\le e+\lambda_n\) eventually by the multiplicity \(n\) of each channel singular value.
Consequently the minimum-norm real least-squares fit of \((C_\nu)\) under \(\Phi\) has norm at most \(C_0(\lambda_n+n e)\), using a fixed linear inverse on a complement of the kernel.
Use the fit as the actual shifts unless its norm exceeds \(2C_0\lambda_n+n^{-1}\), in which case use zero shifts.
These specifications use only the diagonals and deterministic quantities.
If the cutoff acts, \(\lambda_n\le n e\), so for the resulting vector \(d\) in either case
\[
                 \|H_\nu+\Phi(d)_\nu\|\le C n e,\qquad d\to0 .          \tag{6}
\]

Let \(\mathcal L\) be the site span of the channel components of the top \(r_n+q(b_n'+|I|)\) left singular vectors of every \(B_\nu-I_n\otimes\Phi(d)_\nu\), with their conjugates.
It is independent of the off-diagonal inputs and has dimension \(o(n)\).
Equations (5) and (6) bound the norm after projection off this span by \(C n e\) on the good events.
Apply the [enlarged site preparation](Yin_C_F0545_v1.md#sites) with this independent space, coordinate translations on \(B_0\), and initial sites \(T_0\cup I\) in addition to the required diagonal sites.
The initial \(T_0\) uses only entries meeting \(A_0\) and diagonals, so require \(A\supseteq A_0\).
The exterior estimates at fixed fractions work for all small initial sets simultaneously because the combination proof unions over the final supports.
The initial size bounds and interval inclusion can thus be included by decreasing the new fractions sufficiently slowly.
Use the [extended polynomial proof](Yin_C_F0545_v1.md#visibility) for the original tuple and the enlarged output space \(\mathcal D\) in (5) of that preparation with these substitutions.
The use of the fitted independent matrices in place of its original centers affects no dimension or exposure argument.
On ordinary sites, since \(I\) has been removed, restoring the actual off-diagonal blocks of \(F_\nu\) costs at most \(2n u_n\) in norm off the coordinate translations.
Thus
\[
           \|(\pi_{\mathcal D^\perp}\otimes I_q)
                 (F_\nu-I_n\otimes\Phi(d)_\nu)_{O,O}\|\le C n e .        \tag{7}
\]
The remaining independent marks have the stated law by the order of exposure in that proof.
In particular \(\epsilon\ge e\) will suffice for the asserted threshold probability.

<a id="system"></a>
## The rational channel change and the common error

For the shifts above put
\[
      D_1=K_0+\sum_j d_j K_j,\qquad
      \widetilde D_1=K_0+\sum_j \sigma_j d_j K_j,\qquad
            \phi=\sum_\nu b_\nu\Phi(d)_\nu=D_1-\widetilde D_1.
\]
We have \(D_1^{\mathsf T}=-\widetilde D_1\).
Use the following linear equations on the affine space \(G_* e_1=e_1\),
\[
                  K_jG_*^{\mathsf T}=G_* K_j,\qquad
                   D_1G_*^{\mathsf T}=G_*\widetilde D_1.              \tag{8}
\]
At zero shifts, the homogeneous differences have only the zero solution.
In fact the [channel pair argument](Yin_C_F0424_v1.md#pairs) for strict tuples says a pair intertwining all the coefficients with themselves is scalar on both sides.
The fixed column for \(G_*\) removes that kernel.
Choose \(q(q-1)\) independent scalar equations over the field at zero shifts as in the [square subsystem method](Yin_C_F0421_v3.md#basis).
Solve this subsystem for the actual small shifts by Cramer's rule, using the identity if the system is singular over the field or the solution noninvertible there.
For all large sizes the fallback is unnecessary by one fixed regular evaluation and \(d\to0\).
Off the finite exclusions for the generators and the chosen determinants at zero shifts, the solution is uniformly bounded with bounded inverse on every fixed compact regular patch and tends uniformly to the identity.
Use the empty subsystem at \(q=1\).

Multiply the errors in all of (8) by the common subsystem determinant, a scalar function.
Expand their entries in a fixed complex basis of the span of the finitely many monomials in the field generators needed by this formula.
Let \(h\) be the maximum modulus of the resulting numerical coefficients, zero if all errors vanish, and put
\[
                                  \epsilon=e+h .                       \tag{9}
\]
On each compact regular patch the errors in (8) are \(O(h)\).
There the scaled expression for the defect is
\[
          (\widetilde P+\widetilde P^{\mathsf T})G_*^{\mathsf T}
              =G_*^{-1}P G_*^{\mathsf T}+P^{\mathsf T}
              =F-I_n\otimes\phi+\mathcal R,\qquad
                           \|\mathcal R_{O,O}\|\le C n^3 h .           \tag{10}
\]
Indeed the noise coefficient errors follow from the first equations and bounded inverse.
The second gives \(G_*^{-1} K_0 G_*^{\mathsf T}=K_0-\phi+O(h)\).
Use the ordinary input norm bounds on \(O\), where diagonals are bounded and zero-diagonal norms are at most \(n^2\) eventually by the second moments and summation.
This proves (10), and (7) gives (1).
The common denominator assertions follow from the fixed-size formulas, including the inverse.

<a id="area"></a>
## From pointwise fits to (3)

Suppose on a good path that for fixed \(\xi>0\) a set of area bounded below on one compact regular patch along a subsequence admits (2) with
\[
                \theta\le h_0=\min(e^{-a n},\epsilon e^{-\xi n})
\]
and \(\epsilon>0\).
It suffices to work on one sheet over a set of area bounded below by further extraction and a finite covering.
Use the [evaluation argument](Yin_C_F0550_v1.md#threshold) for the basis \(b_\nu\).
There are \(p\) points of this set with a uniformly bounded inverse evaluation matrix, since the sublevel area for a unit linear combination tends uniformly to zero as the threshold decreases on this patch.
Use (2) at those points and invert this fixed numerical matrix.
The constant channel terms at the selected points give permissible constants \(H_\nu\) in (4).
The ranks of the combined approximants are at most \(p s_n\le r_n\), so
\[
                                     e\le C L_n h_0 .                  \tag{11}
\]

At every point of the same set, (4) with a minimizer and (6) show that \(F-I_n\otimes\phi\) is a matrix of rank \(o(n)\) plus error \(O(n e)\).
Subtract from the last test of (2).
By the repeated channel singular values,
\[
                 \|G^{-1}K_0R-K_0+\phi\|\le h_0 e^{o(n)} .
\]
Thus \(D_1 R-G\widetilde D_1=O(h_0 e^{o(n)})\), using the noise equations in (2), and likewise \(K_jR-GK_j=O(h_0e^{o(n)})\).
The pair \((G^{\mathsf T},R^{\mathsf T})\) satisfies these same two systems in place of \((R,G)\) by the transpose signs.
Average the pairs and correct the required first column and first row by the errors allowed in (2).
This gives a trial matrix in the affine space for (8) with errors \(O(h_0 e^{o(n)})\).
The inverse of the selected square system is bounded uniformly on the patch.
Its exact solution \(G_*\) is within that same error of the trial matrix and therefore satisfies all equations up to \(O(h_0 e^{o(n)})\).

Now apply the evaluation argument again, this time in the possibly larger basis for the cleared errors in (9).
The uniform pointwise bound on a set of positive area gives \(h\le h_0 e^{o(n)}\).
Together with (11) this contradicts (9) and the definition of \(h_0\).
All statements about area can use the measurable sets of admitted fits at each fixed tolerance, by finite-dimensional elimination, without selecting fit functions on the patch.
This proves (3).

## Current assessment

[Selected decision](#decision-scale-reviewed)

## Assessment history

### Decision scale-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T05:50 |
| status | open |
| reason | The comparison and common level-independent choice await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Preparation](#statement) | Common scale, channel transform, independent enlarged space and marked graph. This includes the full comparison with arbitrary fitted channel matrices below. |
| support | [Comparison](#comparison) | Almost-sure uniform comparison with arbitrary fitted channel matrices in area. |
| argument | [Switches](#argument) | Constant channel quotients and rectangular matching. |
| support | [Shifts](#shifts) | Median fit, real compression, norm cutoff and independent sites. |
| support | [System](#system) | Square fit, residual coefficients and transformed defect. |
| support | [Area](#area) | Two finite evaluation arguments and pointwise symmetrization. |
| support | [Model](../tasks/Yin_T_F0013_v2.md#input-model) | Entry and array conventions. |
| support | [Task](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Target planar problem. |
| dependency | [Sites](Yin_C_F0502_v1.md#statement) | Original ordinary site experiment. |
| dependency | [Numerical preparation](Yin_C_F0545_v1.md#statement) | Graph requirements. |
| dependency | [Visibility](Yin_C_F0545_v1.md#visibility) | Enlarged output and polynomial estimates. |
| dependency | [Switches](Yin_C_F0545_v1.md#argument) | Matching concentration and Hamming estimate. |
| dependency | [Centers](Yin_C_F0545_v1.md#centers) | Thinning and second versions. |
| dependency | [Preparation](Yin_C_F0545_v1.md#sites) | Initial supports, conjugate spans and exposure. |
| dependency | [Real formulas](../audits/literature/Cos00/readme.md#ordered-real-field) | Borel sets and choices. |
| dependency | [Pairs](Yin_C_F0424_v1.md#pairs) | Scalar endomorphisms. |
| dependency | [Basis](Yin_C_F0421_v3.md#basis) | Fitting a square subsystem. |
| dependency | [Evaluation](Yin_C_F0550_v1.md#threshold) | Uniform finite interpolation on positive area. |

### Decision scale-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T05:55 |
| status | proved |
| reason | The rectangular switches remove arbitrary constant shifts. The independent review confirms the median shift, the fixed square subsystem and both uses of interpolation. Only the auxiliary span and the channel fit are chosen independently of the off-diagonal inputs. The full output space may depend on the sites and the realized entries. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Preparation](#statement) | Common scale, channel transform, enlarged output with an independent auxiliary span and marked graph. This includes the full comparison with arbitrary fitted channel matrices below. |
| support | [Comparison](#comparison) | Almost-sure uniform comparison with arbitrary fitted channel matrices in area. |
| argument | [Switches](#argument) | Full proof through the shift fit, channel system and area comparison, beginning with constant channel quotients and rectangular matching. |
| support | [Shifts](#shifts) | Median fit, real compression, norm cutoff and independent sites. |
| support | [System](#system) | Square fit, residual coefficients and transformed defect. |
| support | [Area](#area) | Two finite evaluation arguments and pointwise symmetrization. |
| support | [Model](../tasks/Yin_T_F0013_v2.md#input-model) | Entry and array conventions. |
| support | [Task](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Target planar problem. |
| dependency | [Sites](Yin_C_F0502_v1.md#statement) | Original ordinary site experiment. |
| dependency | [Numerical preparation](Yin_C_F0545_v1.md#statement) | Graph requirements. |
| dependency | [Visibility](Yin_C_F0545_v1.md#visibility) | Enlarged output and polynomial estimates. |
| dependency | [Switches](Yin_C_F0545_v1.md#argument) | Matching concentration and Hamming estimate. |
| dependency | [Centers](Yin_C_F0545_v1.md#centers) | Thinning and second versions. |
| dependency | [Preparation](Yin_C_F0545_v1.md#sites) | Initial supports, conjugate spans and exposure. |
| dependency | [Real formulas](../audits/literature/Cos00/readme.md#ordered-real-field) | Borel sets and choices. |
| dependency | [Pairs](Yin_C_F0424_v1.md#pairs) | Scalar endomorphisms. |
| dependency | [Basis](Yin_C_F0421_v3.md#basis) | Fitting a square subsystem. |
| dependency | [Evaluation](Yin_C_F0550_v1.md#threshold) | Uniform finite interpolation on positive area. |
| review | [Independent review](../audits/reviews/Yin_R_F0562_v1.md#finding) | Independent review of the common scale, fitted drift, enlarged sites and uniform comparison in area. |
