---
author: Yin
---

# Prescribed affine determinants from small bordered minors

<a id="statement"></a>
## One strictly expanding block

Use [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) with centered strict upper entries of second absolute moment \(1/N\), (L-off) and (D-trunc) in all colors used.
No moment or centering condition is imposed on the diagonals, and no restriction on the coupling across sizes is needed.
Let \((D,B_1,\ldots,B_g)\) be a fixed [strictly expanding tuple](Yin_C_F0424_v1.md#statement) of size \(q\), with at least one \(B_j\ne0\).
In site order put
\[
          M=I_N\otimes D+\sum_j W_j\otimes B_j,\qquad
          M(s)=D\otimes1+\sum_j B_j\otimes s_j,\qquad m=qN.
\]
Let \(\nu\) be the singular law of \(M(s)\) for free standard semicirculars in the finite tracial model with normalized matrix trace.
Write \(l=\int\log t\,d\nu(t)\), finite by the [affine dichotomy](Yin_C_F0385_v17.md#statement).

For \(0<\delta\le1/4\), use all sets \(T\) of sites with \(|T|\le\delta N\), including the empty set.
Mark their \(k=q|T|\) coordinates on both sides and set \(O=T^c\), \(d=m-k\).
Reorder sites simultaneously on the two sides, listing \(T\) first.
Use the following weights and changes of ordinary rows,
\[
   a_i=\max(1,\max_j|W_{j,ii}|),\quad A_O=\prod_{i\in O}a_i^q,
       \qquad L_T=1+\frac{N}{1+|T|},\quad
       F=\operatorname{diag}_{i\in O}(\omega_i)\otimes C,\quad
       |\omega_i|=1,\quad \|C\|,\|C^{-1}\|\le L_T .
\]
With \(B_F,D_F\) from [the bordered test](Yin_C_F0425_v1.md#statement) on \(M\), put
\[
           Z_T=A_O\min_F B_F,\qquad
              Z_\delta=\min_{|T|\le\delta N} Z_T.                        \tag{1}
\]
Thus the largest minor has order at most \(2q\lfloor\delta N\rfloor+1\).
The dependence on \(N\) is suppressed.
All the minima are over nonempty compact sets.
They are continuous in the input entries since the defining functions are continuous jointly and the sets at a given size are fixed.

For each \(\epsilon>0\),
\[
  \begin{array}{ll}
   |\det M|\le e^{m(l+\epsilon)} Z_\delta
       &\text{with summable failure probabilities for all sufficiently small fixed }\delta,\\
   |\det M|\ge e^{m(l-\epsilon)} Z_\delta
       &\text{with probability tending to one for every fixed }\delta .
  \end{array}                                                          \tag{2}
\]
The first assertion can use one event at each size for all the smaller cutoffs.
In particular at **any** fixed cutoff the event \(\det M=0\) agrees up to probability tending to zero with the following test.

* Some admissible set supports a nonzero left or right kernel vector.
* Or for some such set with neither supported kernel and some allowed \(F\), the [relation after elimination](Yin_C_F0425_v1.md#relation) is isotropic with \(d+\dim\ker M_{T,T}\) odd.

Each alternative implies exact singularity deterministically.
All submatrix notation indexed by sets of sites includes all their channels.

<a id="variants"></a>
## Two refinements

One can use a single statistic at a fixed cutoff in both directions.
Define the deterministic cost for \(0\le u\le1\) by
\[
   \Phi(u)=\int_0^\infty\min\{u,\nu([0,e^{-b}))\}\,db,\qquad
   w_T=c_{d,k} L_T^k\exp\{m\Phi((2k+1)/m)\},\qquad
   \widehat Z_\delta=\min_{|T|\le\delta N}w_T Z_T,                       \tag{3}
\]
where \(c_{d,k}=\max_{r\le k}\binom dr\).
Both assertions in (2) hold for \(\widehat Z_\delta\) for **every** fixed cutoff, with the same distinction between summable upper failures and vanishing lower failures.
The deterministic cost per coordinate tends to zero as \(|T|/N\to0\) and \(N\to\infty\).
No free input is needed to compute (1) itself.

There is a simpler version if no compatible skew signs approach the entry geometry.
Use active colors only, \( \rho_{il,j}=N\mathbb E[(W_j)_{il}^2]\) for \(i\ne l\), and
\[
 d_N(\sigma)=\min_{|\lambda_i|=1}
       N^{-2}\sum_{i\ne l,j}
              (1-\Re(\sigma_j\bar\lambda_i\lambda_l\rho_{il,j})).
\]
Consider signs \(\sigma_j=\pm1\) for which an invertible \(S\) satisfies
\[
             (SD)^{\mathsf T}=-SD,\qquad
                       (SB_j)^{\mathsf T}=-\sigma_j SB_j .               \tag{4}
\]
If \(\liminf_N d_N(\sigma)>0\) for each such pattern, one may everywhere replace \(Z_T\) by
\[
                             A_O D_{I_d}.                               \tag{5}
\]
In the exact singularity test only the supported kernel alternative is then needed up to vanishing probability.
All statements hold also along subsequences with the corresponding hypotheses.
For instance, when \(q=1\) and \(D\ne0\), (4) is impossible for any pattern.

<a id="upper"></a>
## Upper bounds under arbitrary couplings

At each site use the scalar factor \(a_i^{-1/2}\) on both sides of \(M\), obtaining \(M'\).
All ordinary row multipliers in (1) commute with the scaling on \(O\).
An indicated minor of \(M'_F\) gets the factor
\[
           \prod_{i\in T}a_i^{-q}
              \prod_{v\in I} a_{i(v)}^{-1/2}
              \prod_{v\in J} a_{i(v)}^{-1/2},
\]
where \(i(v)\) denotes the site of an ordinary coordinate.
The same factor multiplies its partner, so the signed expression scales exactly.
In the [determinant upper bound](Yin_C_F0425_v1.md#statement) for \(M'\), multiply through by \(\prod_i a_i^q\).
The resulting left side is \(|\det M|\).
On the right, at each \(T\) one may use \(Z_T\) or (5) for the scaled minor factor including the product just introduced.
Indeed the two extra products over ordinary coordinates are at most one and one may minimize the original signed maximum.
In either case the extra factor \(L_T p(d,V)\) is bounded above by a polynomial in \(N\) and \(1+\|M'\|\), uniformly over the sets and multipliers, since \(V\le1+L_T\|M'\|\).

Fix any coupling of the arrays.
Almost surely the empirical singular laws \(\nu_N\) of \(M'\) converge weakly to \(\nu\).
Indeed this holds for \(M\) by the [weak comparison](Yin_C_F0397_v1.md#weak), and scaling changes rank by at most twice \(q\) times the number of sites with \(a_i>1\).
This number divided by \(N\) tends to zero almost surely by (D-trunc) and bounded-difference concentration on independent site diagonals.
Also almost surely
\[
                   J^+(M')/m\longrightarrow \int\log^+ t\,d\nu(t),
                     \qquad \|M'\|\le N^{O(1)}\quad\text{eventually}.
\]
In fact the scaled diagonal blocks are uniformly bounded.
The [pathwise half-power bound](Yin_C_F0393_v1.md#paths) applies to each zero-diagonal input under (L-off).
Left and right contractions can only decrease the decreasing singular values, tensoring by a fixed matrix preserves boundedness of the normalized half-power sum, and finite sums preserve it by the singular value inequality \(s_{2i-1}^\downarrow(A+B)\le s_i^\downarrow(A)+s_i^\downarrow(B)\) for applicable indices.
Thus the positive log tails are uniformly negligible on that path and the norm has a polynomial bound.

Simultaneously for \(r=0,\ldots,m\),
\[
 \begin{split}
        m^{-1}\sum_{i=r+1}^m\log^-s_i(M')
          &=\int_0^\infty(\nu_N([0,e^{-b}))-r/m)^+\,db\\
          &\ge\int\log^-t\,d\nu(t)-\Phi(r/m)-o(1).
 \end{split}                                                           \tag{6}
\]
We allow \(+\infty\).
On every bounded integration interval this follows from convergence at almost every \(b\), with error bounded by the integral of the absolute difference of the two distribution functions.
The omitted integral on the free side is uniformly small by finite negative log.
This proves the uniform lower estimate.
It also gives continuity of \(\Phi\) by domination, in particular \(\Phi(0)=0\).

Use \(r=2k+1\) in (6).
For either minor statistic this proves the upper bound with weights (3) simultaneously for every cutoff, up to a common \(e^{o(m)}\) factor on the path.
Further,
\[
  m^{-1}\log w_T\le
      (k/m)\big(\log(em/k)+\log(1+m/k)\big)+\Phi((2k+1)/m)
\]
for \(k>0\), by the binomial estimate and \(k\le m/4\).
At \(k=0\) the cost is just \(\Phi(1/m)\) after normalization.
This proves the unweighted upper bound eventually almost surely at all sufficiently small fixed cutoffs, with a deterministic cutoff depending on the tolerance.
Taking independent sizes and using the second Borel–Cantelli lemma gives the asserted summability of the marginal failures.

<a id="density"></a>
## Two singular products at a chosen restriction

For the lower bounds suppose first that the joint law of the Hermitian inputs at each size has a density on that real vector space.
There exists a fixed \(n_0\) such that all principal restrictions on at least \(n_0\) sites are almost surely invertible.
Indeed the fixed-law theorem above for an auxiliary GUE tuple gives a nonsingular substitution in every sufficiently large size, since there is no shrunk subspace and the active upper laws are planar.
The nonzero determinant polynomial of that size remains nonzero on the ambient input coordinates by surjectivity of principal restriction.
Its zero set is null by induction and Fubini, and there are only finitely many sets in each size.

Include the first \(n_0\) sites and all \(i\) with \(a_i>1\) in the initial set of the [ordinary elimination with arbitrary drift](Yin_C_F0417_v2.md#statement).
Call the resulting set \(T_0\).
We use also the further sets \(T\) allowed by the [relative alignment theorem](Yin_C_F0421_v3.md#statement), with the same initial requirements.
The initial sites just specified use only the diagonals and deterministic data, and have size \(o_{\mathbb P}(N)\).
Off them the added diagonal blocks are bounded and their squared Hilbert–Schmidt norms sum to \(o_{\mathbb P}(N)\) by (D-trunc).
The drift and all noise coefficients are fixed, so the compactness and active norm requirements hold.
One may drop inactive colors in the noise estimates while retaining their diagonals for the initial sets.

Use any such choice, including \(T_0\), and omit events of vanishing probability where \(|T|>\delta N\).
Here \(A_O=1\), \(k=o_{\mathbb P}(N)\).
Write
\[
  H=M_{T,T},\qquad P=M_{O,O},\quad K=M_{O,T}H^{-1}M_{T,O},
     \qquad A=P-K,\qquad t(T)=s_1(A),\quad x(T)=\log^-t(T).
\]
The correction has rank at most \(k\).
It meets the [revelation and range conditions](Yin_C_F0416_v1.md#statement) because the edges touching \(T\) are revealed and Hermitian reflection puts the ranges of \(K,K^*\) in the specified spans.
Thus the second-index conclusion applies.
We claim
\[
       \log|\det M|
           =m l+\log|\det H|+ H_k^+(A)-x(T)+o_{\mathbb P}(N).          \tag{7}
\]
Indeed the singular law of \(A\) padded by \(k\) zeros has the same weak limit in probability as that of \(M\) by rank.
Fixed bounded clipped tests may omit the padding and any \(o_{\mathbb P}(N)\) indices at cost \(o_{\mathbb P}(N)\) in unnormalized sums.
For negative logs omit just the smallest singular value of \(A\), then use the second-index tail and free integrability to remove the clip.
For positive logs omit the \(k\) largest.
The remaining decreasing values are bounded by those of \(P\) starting from its first by the rank inequality.
Since \(\|P\|_{\rm HS}^2=O_{\mathbb P}(N)\) by the bounded ordinary diagonals and off-diagonal second moments, the remaining positive log tails are negligible after normalization.
This is the [singular product comparison](Yin_C_F0418_v5.md#defect) with the largest \(k\) logs kept in their original form.
The Schur identity proves (7).

For all allowed \(F\), the [exterior norm comparison](Yin_C_F0425_v1.md#size) gives
\[
             \log D_F=\log|\det H|+ H_k^+(A)+o_{\mathbb P}(N)           \tag{8}
\]
with uniform error since \(\log(c_{d,k}L_T^k)=o_{\mathbb P}(N)\).
Also \(B_F\le 2d(1+L_T\|P\|)D_F\).
Both \(\log w_T\) and the log of this last multiplier are \(o_{\mathbb P}(N)\).

<a id="loss"></a>
## Recovering the first loss

For the lower bounds it suffices to treat the larger weighted statistic at any fixed cutoff.
Suppose failure with probability bounded below positively along a subsequence, for a fixed \(\epsilon>0\).
For now consider either the signed conclusion, or the unsigned conclusion under its additional hypothesis.
Apply (7) and (8) with \(T_0\), taking \(F=I_d\).
After discarding vanishing probability, failure requires
\[
                         x(T_0)\ge bN,\qquad b=q\epsilon/2 .
\]
Otherwise the candidate \(T_0\) itself bounds the weighted minimum above by \(e^{m\epsilon-ml}|\det M|\).

Pass to a further subsequence on which the distances for all sign patterns converge.
The [first-index test](Yin_C_F0417_v2.md#signed) then forces one fixed sign pattern \(\sigma\) with \(d_N(\sigma)\to0\) and zero coefficient distance.
In fact if no pattern has both properties then the minimum in (2) of the ordinary elimination statement is bounded below positively, implying \(x(T_0)=o_{\mathbb P}(N)\).
The strict expansion criterion gives an invertible \(S\) and sign \(\tau\) with
\[
                 (SD)^{\mathsf T}=\tau SD,\qquad
                 (SB_j)^{\mathsf T}=\tau\sigma_j SB_j .
\]

Apply the relative alignment theorem with a constant tuple, adjoining an independent uniform level on a disk if needed.
The initial sites and simultaneous principal invertibility have been checked.
The [basis and subsystem requirements](Yin_C_F0421_v3.md#basis) hold by the fixed strict tuple and the fixed \(S\).
All selections can use the same data restrictions as in that theorem.
It yields \(\tau=-1\), already a contradiction for (5).
For the signed assertion it supplies on a further subsequence a new ordinary elimination \(T\) and subevents of failure still of probability bounded below positively, with
\[
       \rho\big((I\otimes C)(U^*\otimes I_q) A(U\otimes I_q),k\big)
                           \le e^{bN/8}t(T_0).                          \tag{9}
\]
Here \(U\) is diagonal unitary on \(O\), and \(C,C^{-1}\) have bounded norms, so lie within the allowed bounds with probability tending to one.
The rank allowance is \(k\) on the retained events since \(k<d\).
The theorem allows exactly these subevents and the tolerance \(b/8<b/4\).

For \(F=(U^*)^2\otimes C\), the matrix in (9) equals \((U\otimes I_q)FA(U\otimes I_q)\).
This diagonal congruence multiplies an ordinary minor and its transposed partner by the same unit scalar, preserving the ratio.
Thus \(B_F\le D_F e^{bN/8-x(T_0)}\).
The [common inverse comparison (5)](Yin_C_F0421_v3.md#preparation) gives \(x(T)-x(T_0)=o_{\mathbb P}(N)\), since these are the two ordinary choices for the same invertible full pencil.
Equations (7) and (8) for \(T\) now give on the retained events
\[
                  w_T Z_T\le |\det M|\exp\{-m l+bN/8+o_{\mathbb P}(N)\}.
\]
All errors in probability remain negligible on events of probability bounded below positively.
This contradicts failure for the weighted minimum and proves both lower estimates in the density case.

<a id="atoms"></a>
## Exact zeros under discrete laws

At fixed \(N,\delta,\epsilon\), strict violation of the lower bound is open in the input tuple, also for the weighted version.
On the same probability space use
\[
                     W(a)=(W+aG)/\sqrt{1+a^2},
\]
where \(G\) is an independent normalized GUE tuple.
For each \(N\) choose deterministic \(0<a_N<1/N\) so the failure probability for \(W(a_N)\) is at least the original one minus \(1/N\).
This follows by pointwise convergence at fixed size, openness and Fatou's lemma.
The [positive input perturbation](Yin_C_F0418_v5.md#noise) has a density and preserves the array assumptions.
Every pseudovariance changes by at most \(a_N^2\), so the additional lower distance bounds for (5), when used, persist.
The free law in (3) is unchanged.
The density conclusion for this sequence proves the desired lower bound without any regularity assumption on the original entries.

At fixed cutoff the lower estimate implies that except on a vanishing event every zero of the determinant has zero minimum.
The converse is deterministic by the exact zero characterization and compactness.
This proves the stated tests, without passing a logarithm through a zero.
The reverse inequality in (2) has no asserted summability.

## Current assessment

[Selected decision](#decision-prescribed-reviewed)

## Assessment history

### Decision prescribed-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T19:05 |
| status | open |
| reason | Uniform compression bounds supply the summable upper estimate. A second ordinary set recovers the first loss at the observed precision, and the multiplicative comparison survives approximation at exact zeros. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Signed statistic](#statement) | Multiplicative comparison and exact singularity test in one strict block. |
| argument | [Scaled upper bound](#upper) | Full proof starting with diagonal scaling and uniform tail removal. |
| support | [Weights and unsigned version](#variants) | Single-cutoff statement and the alternative without compatible skew signs. |
| support | [Chosen restriction](#density) | Principal invertibility and the positive and negative singular products. |
| support | [First loss](#loss) | Sign selection, recovery at a new set and diagonal congruence. |
| support | [Removing densities](#atoms) | Open failure events and both singularity criteria. |
| dependency | [Independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Input conditions only. |
| dependency | [Strictly expanding tuple](Yin_C_F0424_v1.md#statement) | Strict expansion, phase distance, coefficient signs and invertibility of the sign multiplier. |
| dependency | [Affine dichotomy](Yin_C_F0385_v17.md#statement) | Finiteness of the free log and GUE witnesses for large principal sizes. |
| dependency | [The bordered test](Yin_C_F0425_v1.md#statement) | Both minor maxima, determinant upper estimates and the equality defining the signed ratio. |
| dependency | [Relation after elimination](Yin_C_F0425_v1.md#relation) | Exact zeros including singular principal restrictions. |
| dependency | [Weak comparison](Yin_C_F0397_v1.md#weak) | Almost-sure weak singular convergence of the original pencil. |
| dependency | [Pathwise half-power bound](Yin_C_F0393_v1.md#paths) | Control of the positive log tails by the pathwise half-power estimate on zero-diagonal inputs. |
| dependency | [Ordinary elimination with arbitrary drift](Yin_C_F0417_v2.md#statement) | Ordinary sets, negative log from index two and first-index exclusion. |
| dependency | [Relative alignment theorem](Yin_C_F0421_v3.md#statement) | Relative comparison of the signed ratio to the first loss on a further subsequence. |
| dependency | [Revelation and range conditions](Yin_C_F0416_v1.md#statement) | Revelation rule and ranges for the Schur correction. |
| dependency | [Singular product comparison](Yin_C_F0418_v5.md#defect) | Method of omitting the highest singular products in the weak law. |
| dependency | [Exterior norm comparison](Yin_C_F0425_v1.md#size) | Exterior powers and adjacent orders. |
| dependency | [First-index test](Yin_C_F0417_v2.md#signed) | Exclusion of an exponentially small first value away from all compatible signs. |
| dependency | [Basis and subsystem requirements](Yin_C_F0421_v3.md#basis) | Choice of bounded channel formula under fixed strict expansion. |
| dependency | [Common inverse comparison (5)](Yin_C_F0421_v3.md#preparation) | Equation (5) comparing the first losses by inverse restriction. |
| dependency | [Positive input perturbation](Yin_C_F0418_v5.md#noise) | Perturbed inputs have densities, second moments, independence, (L-off) and (D-trunc). |

### Decision prescribed-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T19:10 |
| status | proved |
| reason | The scaled upper estimate and the recovered first loss prove both directions, including exact zeros by openness. Independent inspection confirms the quantifiers of the second elimination and the distinction between summable and vanishing probabilities. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Signed statistic](#statement) | Multiplicative comparison and exact singularity test in one strict block. |
| argument | [Scaled upper bound](#upper) | Full proof starting with diagonal scaling and uniform tail removal. |
| support | [Weights and unsigned version](#variants) | Single-cutoff statement and the alternative without compatible skew signs. |
| support | [Chosen restriction](#density) | Principal invertibility and the positive and negative singular products. |
| support | [First loss](#loss) | Sign selection, recovery at a new set and diagonal congruence. |
| support | [Removing densities](#atoms) | Open failure events and both singularity criteria. |
| dependency | [Independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Input conditions only. |
| dependency | [Strictly expanding tuple](Yin_C_F0424_v1.md#statement) | Strict expansion, phase distance, coefficient signs and invertibility of the sign multiplier. |
| dependency | [Affine dichotomy](Yin_C_F0385_v17.md#statement) | Finiteness of the free log and GUE witnesses for large principal sizes. |
| dependency | [The bordered test](Yin_C_F0425_v1.md#statement) | Both minor maxima, determinant upper estimates and the equality defining the signed ratio. |
| dependency | [Relation after elimination](Yin_C_F0425_v1.md#relation) | Exact zeros including singular principal restrictions. |
| dependency | [Weak comparison](Yin_C_F0397_v1.md#weak) | Almost-sure weak singular convergence of the original pencil. |
| dependency | [Pathwise half-power bound](Yin_C_F0393_v1.md#paths) | Control of the positive log tails by the pathwise half-power estimate on zero-diagonal inputs. |
| dependency | [Ordinary elimination with arbitrary drift](Yin_C_F0417_v2.md#statement) | Ordinary sets, negative log from index two and first-index exclusion. |
| dependency | [Relative alignment theorem](Yin_C_F0421_v3.md#statement) | Relative comparison of the signed ratio to the first loss on a further subsequence. |
| dependency | [Revelation and range conditions](Yin_C_F0416_v1.md#statement) | Revelation rule and ranges for the Schur correction. |
| dependency | [Singular product comparison](Yin_C_F0418_v5.md#defect) | Method of omitting the highest singular products in the weak law. |
| dependency | [Exterior norm comparison](Yin_C_F0425_v1.md#size) | Exterior powers and adjacent orders. |
| dependency | [First-index test](Yin_C_F0417_v2.md#signed) | Exclusion of an exponentially small first value away from all compatible signs. |
| dependency | [Basis and subsystem requirements](Yin_C_F0421_v3.md#basis) | Choice of bounded channel formula under fixed strict expansion. |
| dependency | [Common inverse comparison (5)](Yin_C_F0421_v3.md#preparation) | Equation (5) comparing the first losses by inverse restriction. |
| dependency | [Positive input perturbation](Yin_C_F0418_v5.md#noise) | Perturbed inputs have densities, second moments, independence, (L-off) and (D-trunc). |
| review | [Independent review](../audits/reviews/Yin_R_F0430_v1.md#finding) | Strict-block probability comparison, summable upper failure, exact zero tests and both variants. |
