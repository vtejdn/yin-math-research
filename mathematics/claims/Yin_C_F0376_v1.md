---
author: Yin
---

# Rank of the three-channel alternating Wigner pencil with zero diagonal

<a id="statement"></a>
## The original sign model at energy zero

Set \(B_1=E_{23}-E_{32}\), \(B_2=E_{31}-E_{13}\), and \(B_3=E_{12}-E_{21}\).
For \(1\le c\le3\), let \(Z_c\) be a real symmetric \(N\)-by-\(N\) matrix with zero diagonal and independent uniform signs above the diagonal, independently across the three colors.
In the physical-site ordering the real integer matrix \(K_N=\sum_c B_c\otimes Z_c\) is alternating, with the displayed tensor product understood up to the common coordinate permutation.
The Hermitian pencil in the [zero-energy example](Yin_C_F0356_v5.md#pauli) is \(H_N=iK_N/\sqrt N\).
Its free target has finite ordinary logarithm, while its determinant vanishes identically in every odd dimension \(N\).

For every fixed \(0<\alpha<1/14\), the candidate original-law probabilities are
\[
  \Pr\{\dim_{\mathbb R}\ker K_N\ge2\}=O_\alpha(N^{-\alpha})\quad(N\text{ even}),\qquad
  \Pr\{\dim_{\mathbb R}\ker K_N\ge3\}=O_\alpha(N^{-3\alpha})\quad(N\text{ odd}).
  \tag{1}
\]
Thus the typical real nullity is zero for even \(N\) and one for odd \(N\).
Under every coupling across dimensions the ranks are eventually maximal almost surely on any subsequence along which the appropriate bounds in (1) are summable, in particular on \(N=2^j\) and \(N=2^j+1\).
Complex nullity of the Hermitian matrix agrees with real nullity of \(K_N\).
The estimates concern exact zero eigenvalues and leave the nonzero singular values unrestricted.

<a id="fourier"></a>
## Fourier expansion of the finite-field first moment

For every fixed odd prime \(p\),
\[
   \mathbb E|\ker_{\mathbb F_p}K_N|=p+1+o_p(1).
   \tag{2}
\]
Here the kernel is taken after reducing the integer entries modulo \(p\), and the bars denote its cardinality.
Fix also a real \(0<a<1/14\).
The proof gives an additive error tending to zero uniformly over odd primes \(p\le N^a\), including the correction for overlaps of the leading families.

Write \(x=(x_i)_{i=1}^N\), \(y=(y_i)_{i=1}^N\), with \(x_i,y_i\in\mathbb F_p^3\).
Insert \(p^{-3N}\sum_y\exp(2\pi i y^\mathsf T K_Nx/p)\) for the indicator of \(K_Nx=0\) in the sum over \(x\).
The three independent signs of the physical edge \(ij\) multiply the coordinates of \(\Phi_{ij}=x_i\times y_j+x_j\times y_i\), up to a common sign fixed by the cross product convention.
The two physical orientations use the same signs.
Averaging these signs independently across edges and colors gives
\[
 \mathbb E|\ker_{\mathbb F_p}K_N|
 = p^{-3N}\sum_{x,y}\prod_{i<j}\prod_{b=1}^3
             \cos(2\pi(\Phi_{ij})_b/p).
 \tag{3}
\]
Call an edge incompatible if \(\Phi_{ij}\ne0\).
Each incompatible edge contributes a factor of absolute value at most
\(\rho_p=\max_{t\in\mathbb F_p^\times}|\cos(2\pi t/p)|\le \exp(-c/p^2)<1\) for an absolute \(c>0\).
Indeed the distance of \(2\pi t/p\) to \(\pi\mathbb Z\) is at least \(\pi/p\), and the cosine decays quadratically at zero.
All other edge factors equal one.

<a id="families"></a>
## Compatible frequent types and the remaining sites

A site type is a pair \(\tau=(x_i,y_i)\in\mathbb F_p^6\).
The symmetric bilinear map \(\Phi(\tau,\tau')=x\times y'+x'\times y\) tests compatibility of types.
Set \(\delta=1/100\) and \(\varepsilon=\delta/p^6\).
Call a type frequent if it occurs at least \(\varepsilon N\) times, so at most \(\delta N\) sites have infrequent types.
If two frequent types have nonzero pairing, there are at least \(c_0\varepsilon^2N^2\) incompatible edges whenever \(\varepsilon N\ge2\).
This also holds for a frequent type paired with itself, since its distinct sites give the required unordered pairs.
The total absolute normalized contribution of all such sequences is at most
\[
    p^{3N}\exp(-c_1 N^2/p^{14}).                                     \tag{4}
\]
In the fixed-prime or stated growing-prime range, the threshold eventually exceeds two.

Suppose now that all frequent types are mutually compatible, including each one paired with itself.
Self-compatibility is \(2x\times y=0\).
Every nonzero frequent pair therefore determines a unique channel line \(Q=\operatorname{span}(x,y)\subset\mathbb F_p^3\) and ratio \(R=[s:t]\in\mathbb P^1(\mathbb F_p)\) such that \((x,y)=(sv,tv)\) for some nonzero \(v\in Q\).
Two such types have zero pairing exactly when their channel lines coincide or their ratios coincide, since their pairing is \((st'-s't)v\times v'\).
If two distinct frequent channel lines occur, they therefore have the same ratio, and a third nonzero frequent type is on a different line from at least one of the first two, so must also have this ratio.
If there are no two distinct frequent lines, all frequent pairs belong to \(Q\times Q\) for some line \(Q\); this includes the case where zero is the only frequent type.

There are \(p^2+p+1\) choices for this single line \(Q\), with \(p^2\) allowed pairs at each of its sites.
At most \(\delta N\) sites lie outside.
Write \(h(t)=-t\log t-(1-t)\log(1-t)\).
Counting the positions and allowing every one of the \(p^6\) pairs on these exceptional sites bounds the total absolute normalized contribution of such sequences by
\[
 (p^2+p+1)(N+1)\exp(Nh(\delta))p^{-(1-4\delta)N}.                    \tag{5}
\]
It tends exponentially to zero uniformly for \(3\le p\le N^a\), since \(h(1/100)<(1-4/100)\log(3)\).

For each ratio \(R=[s:t]\) put \(S_R=\{(sv,tv):v\in\mathbb F_p^3\}\).
Every site sequence lying wholly in one \(S_R\) has all edge factors equal to one, and two distinct such families share only the everywhere-zero sequence.
Their union has precisely \((p+1)p^{3N}-p\) elements, since there are \(p+1\) ratios.
Count this union first, and apply (4), (5) and the following bound only to the complement.

When there are two distinct frequent channel lines there is a unique ratio \(R\) containing all the frequent types.
For a site \((x,y)\notin S_R\) the vector \(sy-tx\) is nonzero, including when \(s=0\) or \(t=0\).
Its pairing with a site of type \((sv,tv)\) is \(v\times(sy-tx)\).
This is nonzero on at least one of the two frequent lines, giving at least \(\varepsilon N\) incompatible edges from this outside site to sites in \(S_R\).
For \(k\ge1\) outside sites these edges are distinct, since every edge counted has only one outside endpoint.
For each fixed \(R\), there are at most \(\binom Nk p^{6k}p^{3(N-k)}\) such assignments with \(k\) outside sites.
Consequently their total absolute normalized contribution, summed over \(R\), is at most
\[
  (p+1)\{(1+p^3\exp(-c_2N/p^8))^N-1\}.                              \tag{6}
\]
Together the three bounds and the leading count give (2): for each fixed \(p\), take \(N\to\infty\) before allowing the prime to increase.
For the uniform assertion, \(N^2/p^{14}\ge N^{2-14a}\) dominates \(3N\log p\), and \(N/p^8\ge N^{1-8a}\) dominates every fixed multiple of \(\log N\).
Thus (4)--(6) and \(p^{1-3N}\) all tend uniformly to zero.

<a id="real"></a>
## Returning to the real matrix

Vanishing of real minors of the integer matrix implies vanishing of their reductions modulo \(p\).
Thus the nullity over \(\mathbb F_p\) is at least the real nullity.
Alternating matrices over both fields have even rank.
For even \(N\), real singularity forces finite-field nullity at least two, while the finite-field kernel always contains zero.
For odd \(N\), finite-field nullity is at least one, and real nullity greater than one forces finite-field nullity at least three.
It follows directly that
\[
  (p^2-1)\Pr\{K_N\text{ singular}\}\le\mathbb E|\ker_{\mathbb F_p}K_N|-1
       \quad(N\text{ even}),
\qquad
  (p^3-p)\Pr\{\dim_{\mathbb R}\ker K_N\ge3\}\le\mathbb E|\ker_{\mathbb F_p}K_N|-p
       \quad(N\text{ odd}).
\]
Using just (2) at a fixed prime gives limiting upper bounds \(p/(p^2-1)\) and \(1/(p^3-p)\) respectively; sending the prime to infinity gives the qualitative maximal-rank probabilities.

For (1), choose \(\alpha<a<1/14\).
For all sufficiently large \(N\) there is a prime \(N^\alpha<p\le N^a\).
Indeed let \(M=\lfloor N^a/2\rfloor\) and use \(\binom{2M}{M}\ge4^M/(2M+1)\).
The factorial valuation formula shows that each prime \(q\) occurs in this binomial coefficient with exponent at most \(\lfloor\log_q(2M)\rfloor\), since each difference \(\lfloor2M/q^j\rfloor-2\lfloor M/q^j\rfloor\) is zero or one.
If all prime divisors were at most \(N^\alpha\), their total product with multiplicities would be at most \((2M)^{N^\alpha}\), contradicting the lower bound for large \(N\).
Apply the uniform first-moment estimate at such a prime to get (1); the subsequence assertion follows by the first Borel--Cantelli lemma.

## Current assessment
[Selected decision](#decision-alternating-rank-reviewed)

## Assessment history

### Decision real-rank-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-01T18:52 |
| status | open |
| reason | The finite-field count gives the candidate real-rank bounds for the original sign law, pending independent proof review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Exact zero multiplicity](#statement) | Both physical parities, the stated rates and summable subsequences for every coupling. |
| argument | [Fourier expansion](#fourier) | Actual joint dependence of the alternating site blocks. |
| support | [Type classification and counting](#families) | Fixed-prime limit and uniform growing-prime error estimates. |
| support | [Real-rank transfer](#real) | Parity, real to finite-field reduction and elementary prime selection. |

### Decision alternating-rank-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-01T18:58 |
| status | proved |
| reason | The finite-field first-moment proof establishes the two real-rank estimates for the original zero-diagonal sign law. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Real nullity at zero](#statement) | Both physical parities, polynomial failure rates and arbitrary-coupling consequences on summable subsequences. |
| argument | [Finite-field count](#fourier) | Unordered reflected edges, projective classes, growing primes and transfer to the real matrix. |
| review | [Independent whole-proof review](../audits/reviews/Yin_R_F0382_v1.md#alternating-rank-whole-proof) | Both parity estimates, the exact zero multiplicity and the limits of rank information. |
