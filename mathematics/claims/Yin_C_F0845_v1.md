---
author: Yin
---

# All Hermitian homogeneous quadratic forms in up to five letters force the Lindeberg condition

<a id="statement"></a>
## No spectral test within five quadratic letters

For [Axis A.1](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) take any Hermitian scalar matrix \(\mathcal B\) of order \(1\le g\le5\), with its zero rows and corresponding columns removed.
The remaining coefficient matrix is still denoted by \(\mathcal B\).
Then
\[
                            P(x)=\sum_{j,k}\mathcal B_{jk}x_jx_k
\]
forces (L-off) on every remaining letter from mean weak convergence to the free semicircular evaluation law under (D-trunc).
There is no sign, inertia or diagonal restriction on \(\mathcal B\).
All mixed coefficients between these letters are allowed.

More generally, all the assertions of the [matrix result with unitary coefficients and separate linear terms](Yin_C_F0844_v1.md#statement) hold at these matrices without the eigenspace condition.
This includes an arbitrary number of further letters in the separate linear list, and a radius for perturbing all word coefficients independent of the fixed channel order and choice of unitaries.
In particular we prove the uniform finite order estimate
\[
                \max_{1\le k\le K}|M_k(P;S)-M_k(P;J)|
                                            \ge c\,\delta,\qquad c>0   \tag{1}
\]
for the centers of that result, with the [tree moment normalization](Yin_C_F0840_v1.md#uniform).
The constants depend on the fixed scalar coefficients.
This does not require the presence of square terms.
The assertion about separate linear letters does not allow arbitrary linear coefficients on the same quadratic letters, except within the indicated neighborhood.
In the case of four positive and one negative diagonal coefficient we use the [full matrix spectrum](#spectrum) when the trace estimate alone leaves the possibility of a failure.

<a id="reduction"></a>
## A sequence contradicting the finite estimate

By [cancellation in paired words](Yin_C_F0844_v1.md#words), we need only consider the scalar homogeneous quadratic with independent additional linear letters \(y_l\) of coefficients \(\ell_l\ne0\).
Here independence at the level of tree moments means that no \(y_l\) can be paired to a quadratic letter.
The scalar constant can be removed as in that proof.
Use arbitrary finite symmetric tables in \([0,1]\), writing \(D_j=J-S_j\) on the quadratic list and using primes for the linear list.
For each letter put \(d_j(i)=E_k D_j(i,k)\) and \(m_j=E_i d_j(i)\), with uniform site averages and independent sites in pair averages.
Use \(\delta=\sum_jm_j+\sum_l m'_l\).

If (1) fails, there is a sequence with \(\delta>0\) on which all fixed moment errors are \(o(\delta)\), by testing successively longer prefixes with ratios tending to zero.
Take subsequences with \(\delta\) converging and all shares \(m_j/\delta,\ m'_l/\delta\) converging.
Write \(\beta_j=\mathcal B_{jj}\), \(T=\sum_j\beta_jd_j\).
The first two moment errors give
\[
 \begin{split}
 \bar T=E T&=o(\delta),\\
 F:=\sum_l\ell_l^2m'_l+
     \sum_{j,k}|\mathcal B_{jk}|^2 E(d_j+d_k-d_jd_k)-E T^2
                      &=o(\delta).                                   \tag{2}
 \end{split}
\]
Indeed center both outputs at the full mean \(\sum_j\beta_j\).
Pairing within each of the two quadratic words gives the squared mean discrepancy \(E T^2\) after centering.
The nested pairing gives \(\sum_{j,k}|\mathcal B_{jk}|^2 E\big[(1-d_j)(1-d_k)\big]\) by symmetry of each table, where the average acts on the product.
The separate linear terms contribute just their variances.
This proves (2) exactly for the difference between the two second moments about the full mean.

Let \(I\) be the quadratic indices with positive limiting shares.
If every nonzero diagonal index has zero limiting share, then \(E T^2=o(\delta)\) since \(d_j^2\le d_j\).
Every other index with a nonzero row is detected by some term of the nonnegative sum in (2), using \(d_j+d_k-d_jd_k\ge d_j\).
Together with the positive linear weights this contradicts the sum of all shares being one.
Thus \(I\) includes nonzero diagonal entries of both signs by the first line of (2).

<a id="signs"></a>
## At most three positive and two negative diagonal entries

Reverse signs if needed.
When the diagonal signs fit these counts and \(\delta\) is bounded away from zero, the [three and two converse](Yin_C_F0839_v1.md#statement) already yields a contradiction.
Indeed the [changing-table realization](Yin_C_F0843_v1.md#realization) would give actual arrays with convergence to the compact free target law and failure of (L-off) on any index of positive limiting share.
The linear terms here are allowed in that converse.

For \(\delta\to0\) the following estimate is needed instead.
Set
\[
   R_j=m_j+m_j^2-2E d_j^2\ge0,\qquad
           \mathcal D(i,k)=\sum_j\beta_j D_j(i,k).
\]
The sign and the bound \(2E T^2\le E_{ik}\mathcal D(i,k)^2+\bar T^2\) follow from the [two-endpoint decomposition](Yin_C_F0823_v1.md#argument).
At an independent uniform ordered pair of sites, include index \(j\) in a random set \(A\) independently given the pair with probability \(D_j\) on the pair.
Write \(s_A=\sum_{j\in A}\beta_j\), and \(\mathbb E_A\) for the resulting average.
Then \(E_{ik}\mathcal D(i,k)^2\le\mathbb E_A s_A^2\).
Consequently
\[
 \begin{split}
  2F\ge{}&2\sum_l\ell_l^2m'_l+
     2\sum_{j\ne k}|\mathcal B_{jk}|^2 E(d_j+d_k-d_jd_k)\\
    &+\sum_j \beta_j^2(3m_j-m_j^2+R_j)
                                -\mathbb E_A s_A^2-\bar T^2 .          \tag{3}
 \end{split}
\]
Bound \(s_A^2\) by three times the sum of included positive coefficient squares plus twice the corresponding negative sum, by dropping the smaller sign and using Cauchy–Schwarz.
Thus
\[
                   2F\ge\sum_{j:\beta_j<0}\beta_j^2 m_j-O(\delta^2).
\]
By (2) this excludes a negative diagonal entry in \(I\), a contradiction.

<a id="four"></a>
## When every quadratic letter must lose variance

There remains just the case of four positive and one negative diagonal entries, up to changing the overall sign.
Use
\[
   \beta_i=\alpha_i>0\quad(1\le i\le4),\qquad \beta_5=-b<0,\qquad
   s=\sum_{i\le4}\alpha_i,\quad u=\sum_{i\le4}\alpha_i^2,\quad
   W=\sum_{j\ne k}|\mathcal B_{jk}|^2 .
\]
This is an ordered sum.
Let \(\pi=\Pr\{\{1,2,3,4\}\subseteq A\}\).
In this case (3) gives
\[
         2F\ge (2W-(s^2-3u)_+)\pi
             +2b^2m_5(1-m_5)+\sum_j\beta_j^2R_j+o(\delta).           \tag{4}
\]
Indeed each mixed pair \((j,k)\) contains an index \(i\) of positive diagonal coefficient.
Its multiplier has the marginal bound \(E(d_j+d_k-d_jd_k)\ge m_i=\Pr(i\in A)\ge\pi\) from (2).
For \(s_A^2\) use the positive square sum times three, plus \((s^2-3u)_+\) on the event defining \(\pi\), plus \(b^2\) when the negative index is included.
Also \(\sum_{i\le4}\alpha_i^2m_i^2\le(\sum_{i\le4}\alpha_i m_i)^2=b^2m_5^2+o(\delta)\) by (2).

If \(2W\ge(s^2-3u)_+\) or \(\pi=o(\delta)\), then (4) and (2) are impossible.
In fact \(m_5/\delta\) has a positive limit by the first moment and the necessary occurrence of both signs in \(I\).
Thus \(m_5\to1\), and each \(R_j\to0\).
The [equality argument for a single table](Yin_C_F0823_v1.md#argument) implies, on a further subsequence, convergence of every \(d_j\) in mean absolute deviation to a constant zero or one.
Indeed the remainder in the pair decomposition and the average of \(D_j(1-D_j)\) both vanish.
Two independent copies of any limiting degree law then have their sum minus its mean degree supported on \(\{0,1\}\), forcing the degree law to be constant and the constant to be zero or one.
Hence \(E T^2\to0\) by the first moment.
But the negative diagonal contributes \(b^2\) in the limit to the nonnegative sum in (2), a contradiction.

We are left with
\[
                 2W<s^2-3u,\qquad I=\{1,2,3,4,5\}.                    \tag{5}
\]
Indeed a zero limiting share for any of the positive letters gives \(\pi=o(\delta)\).

<a id="spectrum"></a>
## A strict pole at one of the two ends of the full spectrum

Under (5) we have
\[
            \operatorname{Tr}\mathcal B^2=u+b^2+W
                  < b^2+(s^2-u)/2\le b^2+3s^2/8,                    \tag{6}
\]
by \(u\ge s^2/4\).
The negative eigenvalue of largest modulus has modulus \(M\ge b\) by testing the fifth coordinate.
Since \(\operatorname{Tr}\mathcal B=s-b\), the sum of the positive eigenvalues is at least \(s\).
There are at least three positive eigenvalues, since two or fewer contribute at least \(s^2/2\) to (6).
If there is just one negative eigenvalue the strict pole condition is automatic.
Otherwise there are exactly two, of moduli \(M,N\) with \(0<N\le M\), and three positive eigenvalues of sum \(L=s+M-b+N\).
Cauchy–Schwarz and (6) give
\[
             M^2+N^2+(s+M-b+N)^2/3 < b^2+3s^2/8 .
\]
In particular \(2s(M-b+N)/3<s^2/24\), so \(M-b+N<s/16\).

If \(b\le s\), the largest positive eigenvalue \(a\) is at least \(s/3\), and
\[
                   MN<17s^2/256<s^2/9\le a^2 .
\]
This is exactly the required strict inequality
\(M/(a+M)+N/(a+N)<1\).
If \(b>s\), then \(L<17s/16<3M/2\).
Reverse the signs and use concavity of \(x/(M+x)\) on the positive half-line.
The three opposite contributions now sum to at most \(L/(M+L/3)<1\).
Thus the strict pole estimate always holds on the actual set \(I\) in (5).

For precision about this use of the test, in the [normalized equation](Yin_C_F0844_v1.md#constraint) and the [retained eigenspaces](Yin_C_F0842_v1.md#reduction) the test is used only after choosing the limiting positive shares.
All quadratic indices now belong to \(I\), so all nonzero eigenspaces are retained.
The preceding computation supplies the strict test on exactly this set.
The [derivative and continuation](Yin_C_F0844_v1.md#derivative) and the [pole obstruction divided by the missing mass](Yin_C_F0842_v1.md#obstruction) therefore contradict the assumed moment errors \(o(\delta)\), with no need for a pole inequality on any other subset.
This finishes the proof of (1).

The [uniform perturbation and random array transfer](Yin_C_F0844_v1.md#transfer) use only (1) at the centers, the uniform coefficient bounds and compact limit truncation.
They give the remaining claims, including for matrix outputs of any fixed order.

## Current assessment

[Selected decision](#decision-five-letters-reviewed)

## Assessment history

### Decision five-letters-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T23:10 |
| status | open |
| reason | The only diagonal sign pattern left by the two-moment test forces all five quadratic letters to participate. The spectral trace budget then yields a strict pole inequality. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Five letters](#statement) | All selfadjoint homogeneous scalar quadratics on up to five letters and the stated matrix extensions, estimates and modes. |
| argument | [Shares](#reduction) | First two tree moments, additional linear terms and the indices with positive limiting shares. |
| argument | [Three and two](#signs) | Positive limiting deficit by realization and vanishing deficit by the normalized pair estimate. |
| argument | [Four and one](#four) | The only remaining contradiction would see every quadratic index with a small mixed coefficient sum. |
| argument | [Spectrum](#spectrum) | Strict inequality on the whole retained spectrum and closure by continuation. |
| support | [Axis A.1](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Per-letter necessity. |
| dependency | [matrix result with unitary coefficients and separate linear terms](Yin_C_F0844_v1.md#statement) | Unitary coefficient class, independent extra letters and all modes. |
| dependency | [tree moment normalization](Yin_C_F0840_v1.md#uniform) | The finite table comparison. |
| dependency | [cancellation in paired words](Yin_C_F0844_v1.md#words) | Removal of the channel matrices and scalar constant. |
| dependency | [three and two converse](Yin_C_F0839_v1.md#statement) | Qualitative necessity in the second sign pattern. |
| dependency | [changing-table realization](Yin_C_F0843_v1.md#realization) | Building an actual counterexample from positive limiting deficit. |
| dependency | [equality argument for a single table](Yin_C_F0823_v1.md#argument) | Two-endpoint inequality and its equality implication. |
| dependency | [normalized equation](Yin_C_F0844_v1.md#constraint) | Normalized equation on the actual set of positive shares. |
| dependency | [retained eigenspaces](Yin_C_F0842_v1.md#reduction) | Retained spectral multiplicities and sign choice. |
| dependency | [derivative and continuation](Yin_C_F0844_v1.md#derivative) | Derivative with the separate linear terms. |
| dependency | [pole obstruction divided by the missing mass](Yin_C_F0842_v1.md#obstruction) | Strict comparison after division by the total missing variance. |
| dependency | [uniform perturbation and random array transfer](Yin_C_F0844_v1.md#transfer) | Uniform radius and array converse from the finite moment estimate. |

### Decision five-letters-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T23:15 |
| status | proved |
| reason | The independent review verifies the estimates at both scales of the deficit, the spectral bound and the application on the actual retained set. The local description after (4) now uses the marginal lower bound checked in the review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Five letters](#statement) | All selfadjoint homogeneous scalar quadratics on up to five letters and the stated matrix extensions, estimates and modes. |
| argument | [Shares](#reduction) | First two tree moments, additional linear terms and the indices with positive limiting shares. |
| argument | [Three and two](#signs) | Positive limiting deficit by realization and vanishing deficit by the normalized pair estimate. |
| argument | [Four and one](#four) | The only remaining contradiction would see every quadratic index with a small mixed coefficient sum. |
| argument | [Spectrum](#spectrum) | Strict inequality on the whole retained spectrum and closure by continuation. |
| support | [Axis A.1](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Per-letter necessity. |
| dependency | [matrix result with unitary coefficients and separate linear terms](Yin_C_F0844_v1.md#statement) | Unitary coefficient class, independent extra letters and all modes. |
| dependency | [tree moment normalization](Yin_C_F0840_v1.md#uniform) | The finite table comparison. |
| dependency | [cancellation in paired words](Yin_C_F0844_v1.md#words) | Removal of the channel matrices and scalar constant. |
| dependency | [three and two converse](Yin_C_F0839_v1.md#statement) | Qualitative necessity in the second sign pattern. |
| dependency | [changing-table realization](Yin_C_F0843_v1.md#realization) | Building an actual counterexample from positive limiting deficit. |
| dependency | [equality argument for a single table](Yin_C_F0823_v1.md#argument) | Two-endpoint inequality and its equality implication. |
| dependency | [normalized equation](Yin_C_F0844_v1.md#constraint) | Normalized equation on the actual set of positive shares. |
| dependency | [retained eigenspaces](Yin_C_F0842_v1.md#reduction) | Retained spectral multiplicities and sign choice. |
| dependency | [derivative and continuation](Yin_C_F0844_v1.md#derivative) | Derivative with the separate linear terms. |
| dependency | [pole obstruction divided by the missing mass](Yin_C_F0842_v1.md#obstruction) | Strict comparison after division by the total missing variance. |
| dependency | [uniform perturbation and random array transfer](Yin_C_F0844_v1.md#transfer) | Uniform radius and array converse from the finite moment estimate. |
| review | [Independent review](../audits/reviews/Yin_R_F0849_v1.md#finding) | Independent review of every sign pattern on up to five quadratic letters, with the marginal bound clarified after (4), spectral test and matrix extensions. |
