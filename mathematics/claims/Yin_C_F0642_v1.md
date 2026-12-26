---
author: Yin
---

# Almost sure convergence for signed arrays without matching the two denominator kernels

<a id="statement"></a>
## The limit on singular and nonsingular sizes

For [Axis B on singular samples](../tasks/Yin_T_F0012_v4.md#axis-b-operators) use [the hypotheses of the paired tests](Yin_C_F0641_v1.md#statement).
Thus
\[
      M_z=\begin{pmatrix}D_{\rm out}-z&C_{\rm out}\\ B_{\rm in}&Q\end{pmatrix},
      \qquad R=D_{\rm out}-C_{\rm out} Q^\dagger B_{\rm in}
\]
has fixed channel orders \(p_0=m+q\) and \(m\), with affine blocks and \(Q(s)\) injective at the free standard semicirculars.
Assume the numerator is generically strictly expanding, has active noise and is inequivalent over \(\mathbb C(z)\) to a constant tuple.
At least one letter occurs in the numerator and is absent from \(Q\).
There is an invertible channel matrix \(S\) over that field with
\[
               (S M_j)^{\mathsf T}=\tau\sigma_j S M_j
                                  \quad(j\ge0),\qquad \sigma_0=1
\]
for the fixed signs, including the drift with its level variable.
The independent Hermitian arrays satisfy (L-off), (D-trunc) and can have any coupling over sizes.
After deterministic simultaneous diagonal unitary conjugation suppose the active off-diagonal parts satisfy
\((W_j^\circ)^{\mathsf T}=\sigma_j W_j^\circ\) almost surely and at most \(o(n)\) sites almost surely have a nonzero diagonal for any negative-sign active letter.

Then on these sizes almost surely
\[
    \mu_{R(W)}\Longrightarrow
           \mu^{\rm Br}_{D_{\rm out}(s)-C_{\rm out}(s)Q(s)^{-1}B_{\rm in}(s)}
                            =:\mu .                                   \tag{1}
\]
This holds on the full sequence or on any prescribed deterministic subsequence carrying the hypotheses.
Use eigenvalue weights \(1/(mn)\), normalized free channel trace and the affiliated inverse.
The means converge weakly, and the centered logarithmic potentials converge in every finite local power almost surely and in all positive finite moments of the disk norm errors.
We impose neither finite invertibility of \(Q\) nor the equality between the two kernel spaces used in [the compatible signed case](Yin_C_F0638_v1.md#statement).

<a id="argument"></a>
## Using the two Gaussian tests in order

Use the [middle inverse and comparison (3)](Yin_C_F0621_v1.md#statement), working throughout after the indicated site conjugation.
Let \(A,\mathcal R,\mathcal E,B,N,D,g_1\) be as in the paired tests, with
\[
     A=\mathcal R^{\mathsf T} S^{\mathsf T} G_z\mathcal R,\quad
     B=(A-A^{\mathsf T})/2,\quad
     N=\max(1,\|A\|),\quad D=\max(1,\|B\|),\quad g_1=n/(\log n)^6 .
\]
In particular \(\mathcal R\) is the same site projection in each channel, off the individual kernel and cokernel images and their conjugates on \(O_1\), with zeros on the omitted and reserved sites.
It is oblique and has at most polynomial norm almost surely eventually.
Use \(r=2D_0\) for the [fixed cutoff (23)](Yin_C_F0625_v1.md#statement), where \(D_0=p_0+2q+2p_0q^2\).
Use its own auxiliary data before drawing the probes and independently of them.

Specifically [the last projection in the cutoff proof](Yin_C_F0625_v1.md#last) only needs extra output exclusions, before enlarging both sides at the end.
The input exclusions before that last enlargement are just copies of the coordinate omissions and the individual images of \(\ker Q\).
Use the ordinary preparation above, whose additional initial omissions from the diagonal exceptions are within its initial budget.
The range of \(\mathcal R\) is contained in the required input complement for the same preparation.
Choose an orthogonal output projection \(\Pi_0\) on \(\mathcal E\) discarding \(o(n)\) dimensions.
Discard the restricted output exclusions, the kernel and cokernel spans, their conjugates and the physical components of all these spaces on every channel, also making the discarded space conjugation invariant.
Then \(\Pi_0\mathcal R^{\mathsf T}=\Pi_0\) on this space and \(\Pi_0\) commutes with the channel factor \(S^{\mathsf T}\).
Thus almost surely off area tending to zero on regular compacts
\[
             s_{r+1}^\downarrow(\Pi_0 A)
                                   \le \exp(3n/(\log n)^4).            \tag{2}
\]
This is the [pre-probe comparison (8)](Yin_C_F0633_v1.md#sketch) with one more bounded channel multiplier.
As there, one can take the earlier output choice measurably by rank strata and dense lists with arbitrarily small extra area and a factor two slack before increasing the exponent.

Use [the Gaussian matrix test](Yin_C_F0640_v1.md#statement) with the initial probes \(g,f_0,h_0,p_1,\ldots,p_{r+1}\) and, for the alternating sign, the additional list \(q_j\).
All Gaussian vectors are drawn independently with variance \(1/n\) in the indicated order.
For the positive sign unused probes can also be drawn.
Take \(c_0=60\) there.
For the positive sign the final orthogonal projection can discard the sum of the spaces removed by \(\Pi_0\) and \(\Pi_{\rm in}\) of the paired tests.
For the negative sign start with the sum for \(\Pi_0\) and \(\Pi\) of those tests.
We may enlarge the discarded spaces by \(o(n)\) dimensions independently of the level, preserving the common tests.
In particular always remove the subspaces and conjugates on every channel.
Thus (2) here and (2) of the paired tests give (1) of the Gaussian test.

For the other hypothesis of the Gaussian test, take exactly the family in (3) of the paired tests.
It precedes the \(q_j\)'s.
Only \(N>1\) and \(\|(A+A^{\mathsf T})/2\|\ge e^{-g_1}N\) require consideration.
Except with probability \(O(n^{-14})\) at a fixed level we have
\[
                |g^{\mathsf T}Ag|\ge n^{-24} e^{-g_1} N
\]
by [the quadratic estimate (5)](Yin_C_F0640_v1.md#first).
Since \(T(g,g;g)=2(g^{\mathsf T}Ag)Bg\) for \(\tau=-1\), the estimate for \(\Pi_{\rm in}T(g,g;g)\) gives \(\|\Pi_{\rm in}Bg\|\le e^{55g_1}\) eventually there.
Every selected \(P_j\) has \(P_j\Pi_{\rm in}=P_j\).
Also the final orthogonal projection factors on the right through each such \(P_j\).
This gives both bounds of (2) in the Gaussian test, together with the required order of the choices.
There is no conditioning of a Gaussian estimate on a successful test.
Integrate its \(O(n^{-12})\) failure probability and the preceding quadratic failure bound on each bounded disk, using Markov at area \(n^{-2}\) and summability.
Thus the implications hold almost surely off vanishing area, in addition to the exceptional sets in the paired tests and the fixed cutoff.

<a id="comparison"></a>
## The remaining logarithm

Use full site coordinates and write \(E_0\) for the discarded channel space at this step, including the omitted and reserved site axes, the kernel and cokernel channel images and all their conjugates.
Write \(P_0\) for orthogonal projection off \(E_0\).
The space is conjugation invariant, repeated on every channel, of dimension \(k_0=o(n)\).
The compression of \(A\) from the Gaussian test, extended by zeros, equals
\[
             Z=P_0 S^{\mathsf T}G_z P_0^{\mathsf T}
                 =P_0 S^{\mathsf T}N_z^{-1} P_0^{\mathsf T},           \tag{3}
\]
where \(N_z\) is [the completed middle matrix](Yin_C_F0621_v1.md#border).
Indeed \(\mathcal R\) is the identity on the retained input space and its transpose disappears after the left projection.
The inverse of the partial isometry in the completion maps into the discarded kernel axes.
All comparisons with \(G_*:=P_0 G_z P_0^{\mathsf T}\) therefore cost only bounded factors in the singular values on regular compacts, using \(S^{\mathsf T}\) and its inverse.
The final orthogonal spaces meet all the inclusions of the middle comparison.

Set \(h=\lceil400p_0^2\log n\rceil,\ k=\dim\ker Q\).
Use \(d_n\) the larger of \(h+k\) and \(\lceil C_*\log n\rceil\), with \(C_*\) the constant of [the logarithmic cutoff (2)](Yin_C_F0623_v1.md#statement), enlarged if needed.
That cutoff allows this sublinear upper index.
By (2) here, the terms with indices from \(r+1\) through \(\lceil C_*\log n\rceil\) in \(J_{d_n}(G_*)\) total \(o(n)\) off vanishing area, using decreasing singular values.
The logarithmic cutoff gives the same conclusion for the sum at the subsequent indices.
The Gaussian conclusion gives \(\log^+\|Z\|=o(n)\) in area when \(\tau=1\), and \(\log^+s_2^\downarrow(Z)=o(n)\) in area when \(\tau=-1\).
Thus the first case has vanishing normalized sum in area.
For the second it remains to center \(n^{-1}\log^+\|Z\|\).

Let \(U\) be a real orthogonal matrix whose first \(k_0\) columns span \(E_0\), possible since this complex subspace is closed under conjugation.
Use [the numerical signed comparison (1)](Yin_C_F0544_v1.md#statement) with \(p=1\) on
\[
                          M'=U^{\mathsf T}N_z S^{-\mathsf T} U .
\]
The second inverse corner represents (3) on the retained space.
The parity sign used in the minor sums is the one there with ordinary dimension \(p_0 n-k_0\).
Write \(\rho\) for the ratio in that comparison.
The ordinary block of \(M'\) has polynomial norm on regular compacts.
In fact the input and output complements discard the omitted site axes and are invariant under all channel matrices.
The kernel and cokernel projections in \(N_z\) therefore drop out of that block and its partial isometry term vanishes.
Use the [ordinary polynomial bound](Yin_C_F0495_v1.md#exterior) for the remaining restrictions of the letters.
The skew determinant maximum has logarithm \(o(n)\) in area by (3) of the Gaussian test and the equivalence in the numerical comparison.
The bounds on the second singular value and ordinary block thus give
\[
                     \log^+\|Z\|+\log\rho=o(n)                        \tag{4}
\]
in area.

Both maximum lists defining \(\rho\) are nonzero at every regular invertible level, and the minor orders are at most \(2k_0+1\).
The entries of \(N_z\) are affine in the level, as all kernels and the partial isometry depend only on the sample.
Multiplying the two lists by one common denominator for \(S^{-\mathsf T}\) raised to \(2k_0+1\) clears all denominators.
Both lists have degree \(O(k_0+1)=o(n)\).
By [the norm estimate for polynomial lists](Yin_C_F0506_v1.md#statement) their log norms, after division by \(n\), differ from real constants by \(o(1)\) in every finite local power.
This uses the maximum norm, with no bound on the number or relative sizes of the entries.
Hence \(\log\rho/n\) is constant up to the same error.
This is the [signed minor argument](Yin_C_F0589_v1.md#comparison) on the completed matrix.

In either case \(J_{d_n}(G_*)/n\) differs from a sequence of real constants by a quantity tending to zero locally in area.
The spaces and constants are common to the disks by using the indicated exhaustion.
Alternatively, the estimates hold off arbitrarily small neighborhoods of the finite exclusions on each bounded disk, which gives the same area statement.
The [centered bounds and fixed-exponent criterion](Yin_C_F0506_v1.md#limit) apply to the sum by the affine border in the middle comparison.
They give vanishing oscillation in local \(L^1\), with the unit disk mean as centering.
The middle comparison now gives (1), with \(m\) in the potential balanced by the normalization \(1/(mn)\).
The conclusion no longer uses auxiliary randomness.
The means and all stated centered conclusions follow from [the centered kernel bound](Yin_C_F0510_v1.md#centering) and bounded convergence.

<a id="example"></a>
## An alternating pencil whose two kernel constraints differ

Write
\[
 J_2=\begin{pmatrix}0&1\\-1&0\end{pmatrix},\qquad b=\binom10,\qquad
 S=\begin{pmatrix}J_2&b\\0&1\end{pmatrix},\qquad V=\binom{W_2}{W_3}.
\]
Take
\[
           M_z=S^{-1}
             \begin{pmatrix} J_2(W_1-z)& V\\ -V^{\mathsf T}& W_4\end{pmatrix},
\]
where the lower row denotes \((-W_2,-W_3)\) in the pencil.
Take \(W_1,W_2,W_3\) real symmetric with centered Gaussian strict uppers of variance \(1/n\), and all diagonals zero.
Independently take \(W_4\) with strict uppers zero with probability \(1-p_n\) and equal to either sign of \({\rm i}/\sqrt{n p_n}\) with probability \(p_n/2\) each, with \(p_n=(\log n)/(2n)\) for \(n\ge2\).
Use Hermitian reflection and independence of all specified entries.
The signs are \(\tau=-1,\ \sigma_1=\sigma_2=\sigma_3=1,\ \sigma_4=-1\).
The second moments have the required normalization.
Condition (L-off) holds by Gaussian integrability and the vanishing bound \(1/\sqrt{n p_n}\).

Here \(Q=W_4\) and the free denominator is injective by the semicircle law.
The first three noise coefficients after multiplication by \(S\) span the alternating three by three matrices.
Their images of any nonzero vector span its two-dimensional transpose annihilator, as can be seen with the three elementary alternating matrices.
On a plane the sum of two different such annihilators is the entire space.
This gives strict expansion.
The drift is \(-z\) times the first noise coefficient, precluding two-sided equivalence to a constant tuple since the latter coefficient must remain nonzero.
The change by \(S\) therefore falls within the hypotheses.

The fourth matrix is alternating and hence singular at every odd size.
In fact the count \(Z_n\) of zero columns has mean \(n(1-p_n)^{n-1}\sim\sqrt n\) and
\[
           \operatorname{Var}(Z_n)/(\mathbb E Z_n)^2
                  \le 1/\mathbb E Z_n+(1-p_n)^{-1}-1 .
\]
This follows because the isolation requirements for two sites share exactly one edge.
Thus \(Z_n/\sqrt n\to1\) in probability and the nullity is at least this count.
On every singular sample \(S J\ker Q^*\) has nonzero first output components whereas \(P^*\overline{\ker Q}\) has none.
With these input signs no other invertible matrix satisfying the coefficient condition repairs the discrepancy.
Indeed if \(U=S' S^{-1}\), each \(U(E_{ij}-E_{ji})\), \(1\le i<j\le3\), must have a common transpose sign.
Its missing column implies the same missing row, forcing \(U\) diagonal by all three choices.
For the positive sign the diagonal entries would be opposite in every pair, impossible.
For the negative sign \(U\) must be scalar.
The kernel obstruction therefore persists.

Direct expansion at these samples gives
\[
        R=I_2 W_1-J_2 V Q^\dagger V^{\mathsf T}
                    -J_2 b (I-Q Q^\dagger)V^{\mathsf T}.
\]
The term involving the kernel projection remains in the evaluation.
For instance on the event of a zero column at site \(i\), row \(i\) of the projection \(I-QQ^\dagger\) is the corresponding coordinate row and the entries in row \(i\) of \(W_2\) are not all zero almost surely.
The finite evaluation used in (1) retains this term.

## Current assessment

[Selected decision](#decision-signed-arrays-reviewed)

## Assessment history

### Decision signed-arrays-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T17:56 |
| status | open |
| reason | The paired tests and the Gaussian transfer address both signs, with the last degree comparison on the completed matrix. Independent inspection of their assembly and the alternating example is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Signed arrays](#statement) | All-size convergence, including the mean and centered conclusions, with no identity imposed on the two kernels. |
| argument | [Sampling order](#argument) | Whole proof, from the initial output choice through the centered comparison for both signs. |
| support | [Last logarithm](#comparison) | Numerical ratio on the completed matrix and the degree of the two minor lists. |
| support | [Alternating example](#example) | Strict expansion, incompatible kernel positions, growth of the nullity and the actual correction term. |
| support | [Axis B on singular samples](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular samples in the two free denominator regimes. |
| dependency | [the hypotheses of the paired tests](Yin_C_F0641_v1.md#statement) | Full array hypotheses and the two projected tests with the initial and later probes. |
| support | [the compatible signed case](Yin_C_F0638_v1.md#statement) | Comparison with an earlier signed result requiring compatible constraints. |
| dependency | [middle inverse and comparison (3)](Yin_C_F0621_v1.md#statement) | Middle inverse, normalization and pathwise vanishing-oscillation criterion. |
| dependency | [fixed cutoff (23)](Yin_C_F0625_v1.md#statement) | Initial bound at the first index above a fixed cutoff. |
| dependency | [the last projection in the cutoff proof](Yin_C_F0625_v1.md#last) | Using only further output exclusions before the final kernel enlargements. |
| dependency | [pre-probe comparison (8)](Yin_C_F0633_v1.md#sketch) | Compression by the oblique maps and a measurable pre-probe choice. |
| dependency | [the Gaussian matrix test](Yin_C_F0640_v1.md#statement) | Both signs in the conditional transfer to the compressed inverse. |
| dependency | [the quadratic estimate (5)](Yin_C_F0640_v1.md#first) | Scalar quadratic pairing before the last probe list. |
| dependency | [the completed middle matrix](Yin_C_F0621_v1.md#border) | Partial isometry and the difference between the two middle blocks. |
| dependency | [the logarithmic cutoff (2)](Yin_C_F0623_v1.md#statement) | Tail above a constant multiple of the logarithm. |
| dependency | [the numerical signed comparison (1)](Yin_C_F0544_v1.md#statement) | Rank-two skew determinant maximum and signed to unsigned minor ratio. |
| dependency | [ordinary polynomial bound](Yin_C_F0495_v1.md#exterior) | Control of ordinary coordinates of the completed pencil. |
| dependency | [the norm estimate for polynomial lists](Yin_C_F0506_v1.md#statement) | Centering the log norms of minor families of sublinear degree. |
| dependency | [signed minor argument](Yin_C_F0589_v1.md#comparison) | Applying the numerical comparison after congruence with an ordinary coordinate choice. |
| dependency | [centered bounds and fixed-exponent criterion](Yin_C_F0506_v1.md#limit) | Normalized inverse sum and the local norm conclusion. |
| dependency | [the centered kernel bound](Yin_C_F0510_v1.md#centering) | Bounded continuous kernel with values in disk spaces. |

### Decision signed-arrays-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T18:03 |
| status | proved |
| reason | The two projected tests apply in the required order, giving the operator bound for the positive sign and the skew determinant and second singular bounds for the negative sign. Centering the last signed minor ratio on the completion yields the weak limit. The independent review verifies the assembly and the alternating example with growing nullity. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Signed arrays](#statement) | All-size convergence, including the mean and centered conclusions, with no identity imposed on the two kernels. |
| argument | [Sampling order](#argument) | Whole proof, from the initial output choice through the centered comparison for both signs. |
| support | [Last logarithm](#comparison) | Numerical ratio on the completed matrix and the degree of the two minor lists. |
| support | [Alternating example](#example) | Strict expansion, incompatible kernel positions, growth of the nullity and the actual correction term. |
| support | [Axis B on singular samples](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular samples in the two free denominator regimes. |
| dependency | [the hypotheses of the paired tests](Yin_C_F0641_v1.md#statement) | Full array hypotheses and the two projected tests with the initial and later probes. |
| support | [the compatible signed case](Yin_C_F0638_v1.md#statement) | Comparison with an earlier signed result requiring compatible constraints. |
| dependency | [middle inverse and comparison (3)](Yin_C_F0621_v1.md#statement) | Middle inverse, normalization and pathwise vanishing-oscillation criterion. |
| dependency | [fixed cutoff (23)](Yin_C_F0625_v1.md#statement) | Initial bound at the first index above a fixed cutoff. |
| dependency | [the last projection in the cutoff proof](Yin_C_F0625_v1.md#last) | Using only further output exclusions before the final kernel enlargements. |
| dependency | [pre-probe comparison (8)](Yin_C_F0633_v1.md#sketch) | Compression by the oblique maps and a measurable pre-probe choice. |
| dependency | [the Gaussian matrix test](Yin_C_F0640_v1.md#statement) | Both signs in the conditional transfer to the compressed inverse. |
| dependency | [the quadratic estimate (5)](Yin_C_F0640_v1.md#first) | Scalar quadratic pairing before the last probe list. |
| dependency | [the completed middle matrix](Yin_C_F0621_v1.md#border) | Partial isometry and the difference between the two middle blocks. |
| dependency | [the logarithmic cutoff (2)](Yin_C_F0623_v1.md#statement) | Tail above a constant multiple of the logarithm. |
| dependency | [the numerical signed comparison (1)](Yin_C_F0544_v1.md#statement) | Rank-two skew determinant maximum and signed to unsigned minor ratio. |
| dependency | [ordinary polynomial bound](Yin_C_F0495_v1.md#exterior) | Control of ordinary coordinates of the completed pencil. |
| dependency | [the norm estimate for polynomial lists](Yin_C_F0506_v1.md#statement) | Centering the log norms of minor families of sublinear degree. |
| dependency | [signed minor argument](Yin_C_F0589_v1.md#comparison) | Applying the numerical comparison after congruence with an ordinary coordinate choice. |
| dependency | [centered bounds and fixed-exponent criterion](Yin_C_F0506_v1.md#limit) | Normalized inverse sum and the local norm conclusion. |
| dependency | [the centered kernel bound](Yin_C_F0510_v1.md#centering) | Bounded continuous kernel with values in disk spaces. |
| review | [Independent review](../audits/reviews/Yin_R_F0646_v1.md#finding) | Independent review of convergence under the input signs without requiring equality of the two kernel positions. |
