---
author: Yin
---

# A necessary Lindeberg condition for products of complex linear forms in Hermitian arrays

<a id="statement"></a>
## A converse from the mean spectral law

Use the [independent triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model).
Each strict upper entry of \(W_j^{(N)}\) is centered with second absolute moment \(1/N\).
Opposite entries are conjugates.
All strict uppers and real diagonals are independent over the indicated sites and colors at each size.
Laws may vary arbitrarily, including their support directions.
Write \(D_{ji}\) for the **normalized** diagonal entries.
Let
\[
    L_h=\sum_{j=1}^g c_{hj} x_j,\qquad \sum_j |c_{hj}|^2=1,\qquad
    T=L_1\cdots L_d,\qquad P=b+aT,\quad a\ne0,\ d\ge1
\]
with scalar complex coefficients and selfadjoint letters.
A color is active if some \(c_{hj}\ne0\).
Factors and colors can repeat.
Assume for each active color
\[
          \frac1N\sum_i\log(1+|D_{ji}|)\longrightarrow0
                         \quad\text{in probability}.                      \tag{1}
\]
This holds under the uniform average raw second-moment condition.
It also follows from (D-trunc) together with the vanishing average expected positive log, by splitting at modulus one, using Cauchy--Schwarz below one and Markov's inequality.

Either of the following conclusions forces (L-off) on **every active color**.

1. The mean probability eigenvalue measures of \(P(W^{(N)})\) tend weakly to the Brown measure of \(P(s)\) for free standard semicirculars.
2. At \(w=b\) the normalized log determinant of \(P(W^{(N)})-bI\) tends in probability to its free value \(\log|a|-d/2\).

This applies in particular to almost-sure or in-probability weak convergence, and to local \(L^1\) convergence in probability of the ordinary logarithmic potentials.
It applies along any fixed subsequence with the same conclusions and hypotheses there, requiring (L-off) along that subsequence.
Thus it includes a single complex linear form such as \(x_1+i x_2\) after rescaling.
The second assertion concerns the specified shift only.

<a id="exact"></a>
## A class with both directions under just truncated diagonal negligibility

For this assertion use only (D-trunc) on the active diagonals,
\(N^{-1}\sum_i\mathbb E\min(|D_{ji}|^2,1)\rightarrow0\).
Let \(T\) now be either a power of a real linear form or a cyclic rotation of the word of factors in \((V V^*)^k\), where \(V\) is any product of the normalized complex linear forms and \(k\ge1\).
Keep the output \(P=b+aT\).
Real linear forms are taken nonzero, with their scale absorbed into \(a\).
This includes nonnormal polynomials, for instance \(x_1^2 x_2^2\).

Then (L-off) on every active color is equivalent to each of the following types of weak convergence to the free Brown law.

* Weak convergence of the mean measures.
* Weak convergence in probability.
* Almost-sure weak convergence under every coupling of sizes.

With bounded average raw second moments of the diagonals, these conditions are also equivalent to local convergence of the logarithmic potentials in probability in any finite \(L^q,\ q\ge1\).
One then has almost-sure convergence in all these norms and convergence to zero of every positive moment of each norm error.
The sufficiency statement for cyclic rotations uses their special spectral structure.
It does not decide (L-off) sufficiency for a general nonnormal scalar polynomial.

<a id="proof"></a>
## The regularized singular log and a comparison with independent entries

The argument was developed for Yin from the strategy agent's comparison with a directed array and the lead agent's deductions for [F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg), [F0013](../tasks/Yin_T_F0013_v2.md#input-model) and [F0014](../tasks/Yin_T_F0014_v2.md#contract).
We use the strict row loss and ordered row volumes of [Bai, Cui and Hu, Section 5, pp. 23–24](../literature/pdf/BCH24--arxiv-v2.pdf#page=23), as checked in the [v2 source audit](../audits/literature/BCH24/Yin_U001.md#bch24-u001).
The independent row argument will be applied to an auxiliary matrix.
The actual matrix need not have independent rows.

For now erase the diagonals and take one normalized complex linear form \(A\) of the inputs.
The unordered off-diagonal pairs \((A_{ij},A_{ji})\) are independent across pairs.
Each entry is centered with second absolute moment \(1/N\).
Let \(B\) have zero diagonal and **all directed off-diagonal entries independent**, each with its own original marginal.
Put
\[
                F_\epsilon(M)=\frac1{2N}\log\det(MM^*+\epsilon^2 I).
\]
For every fixed \(\epsilon>0\) we have
\[
                    \mathbb E F_\epsilon(A)-\mathbb E F_\epsilon(B)
                                        \longrightarrow0 .                \tag{2}
\]

To prove this, use the Hermitian dilation \(H(M)=\left(\begin{smallmatrix}0&M\\M^*&0\end{smallmatrix}\right)\).
Then \(F_\epsilon(M)=(2N)^{-1}\log|\det(H(M)-i\epsilon I)|\).
Changing one scalar entry of \(M\) by \(v\) changes the dilation by rank at most two and norm \(|v|\).
Factoring the determinant relative to either end of this change and using the resolvent norm \(1/\epsilon\) gives
\[
             |\Delta F_\epsilon|\le N^{-1}\log(1+|v|/\epsilon).
\]
Delete all entries above fixed \(K>1\) in modulus, one at a time.
The expected total cost for each matrix is at most
\(\sup_{t>K} t^{-2}\log(1+t/\epsilon)\), tending to zero with \(K\).
This does not require the two directions to be deleted together.
Each remaining entry has mean of modulus at most \(1/(NK)\).
Recentering thus costs \(o(1)\) at fixed \(K,\epsilon\), for example by differentiating the log determinant on the linear segment of dilations and using Cauchy--Schwarz in normalized Hilbert--Schmidt norm.

Consider the resulting bounded centered matrices at fixed \(K\).
Expand any fixed even normalized trace moment of their dilations.
In the associated closed walk forget which copy of the \(N\) sites a vertex belongs to.
Loops give zero.
An unordered edge appearing once has zero expectation.
For each edge of multiplicity \(l\ge2\), the absolute expectation of its contribution is at most \((2K)^{l-2}/N\) by Cauchy--Schwarz on two occurrences and the entry bound on the rest.
Thus patterns with \(e\) distinct unordered edges and \(v\) distinct vertices cost \(O_K(N^{v-e-1})\) for fixed length.
Nontree contributions vanish.
On a tree, each site has fixed parity relative to the initial vertex.
Since the dilation changes sides at every step, each site is always on the same side, and an unordered edge uses only one directed entry of the original matrix and its conjugate.
All these terms are equal for the two models, regardless of multiplicities.
The odd moments vanish.

The expected probability spectral laws of the bounded-entry dilations are tight, with uniformly bounded moments of each fixed order.
In fact the bound on the \(2k\)-th moment is at most \((C_K k)^{2k}\) by encoding a pattern by the successive vertex labels in order of first occurrence.
Every subsequential limit thus has a finite exponential moment at a sufficiently small positive rate, by the power series and the factorial bound.
Such a law is determined by its moments by analytic continuation of its characteristic function near the real axis.
Taking joint subsequences, moment convergence by higher-moment bounds gives the same weak limits for the two expected laws.
The regularized log test has integrable tails uniformly by the second-moment bound.
This proves (2) after \(K\rightarrow\infty\).
The comparison was made only at spectral center zero, where the dilation has no edges between the two copies of a single site.

<a id="volume"></a>
## A strict loss of volume

For any such form we claim
\[
       \lim_{\epsilon\downarrow0}\limsup_{N\rightarrow\infty}
                       \mathbb E F_\epsilon(A)\le-\tfrac12 .              \tag{3}
\]
If for some fixed \(\eta,\delta>0\) along a subsequence
\[
        \frac1N\sum_{i\ne j}\mathbb E
                     |A_{ij}|^2\mathbf1_{\{|A_{ij}|>\eta\}}\ge\delta,     \tag{4}
\]
the upper bound on that subsequence improves by a fixed positive amount.
A failing active color transfers this condition to each form containing it, after reducing the threshold and constant.
Indeed on an upper edge where its scaled summand has modulus above \(2\eta\), the independent remaining sum has modulus at most \(\eta\) with probability \(1-O(1/N)\) by its variance.
Then the form retains at least half the exceptional modulus.
Summing over the strict upper triangle suffices.

By (2) it is enough to prove the assertions for \(B\).
Under (4) at least \(\delta N/2\) rows have tail second moment at least \(\delta/2\), since each row has total second moment at most one.
In such a row \(b_i\), the event of no entry above \(\eta\) has probability at least \(\exp(-2/\eta^2)\) for large \(N\) by independence and the bound \(1/(N\eta^2)\) on individual tail probabilities.
Conditioning on this event, the expected squared norm is at most
\((1-\delta/2)/(1-1/(N\eta^2))\le1-\delta/4\).
Since \(\mathbb E\|b_i\|^2\le1\),
\[
       1-\mathbb E\|b_i\|\ge \tfrac12\mathbb E(1-\|b_i\|)^2
                 \ge\tfrac12 e^{-2/\eta^2}(1-\sqrt{1-\delta/4})^2=:c>0.   \tag{5}
\]

For a subset \(R\) of \(k\) rows let \(V_R=\det(B_R B_R^*)^{1/2}\), including \(V_\varnothing=1\).
For \(k\ge(1-\beta)N\), order \(m=\lfloor\alpha N\rfloor\) of the deficient rows first, where \(\alpha+\beta<\delta/2\).
By Hadamard on these rows and Gram--Schmidt on the remaining ones,
\[
              \mathbb E V_R\le(1-c)^m
                    \prod_{l=m}^{k-1}\sqrt{1-l/N}.                       \tag{6}
\]
Indeed if the first \(l\) rows already have deficient rank the volume stays zero.
Otherwise the next independent row has covariance at most \(I/N\), hence conditional mean squared distance at most \(1-l/N\).
Without (4) take \(m=0\), valid for all \(k\).

For \(\alpha>0\) sufficiently small and then \(\beta>0\) sufficiently small, the logarithm of (6) divided by \(N\) has limsup uniformly below \(-1/2\) under (4).
Its upper limit is bounded by
\[
             \alpha\log(1-c)+\frac12\int_\alpha^{1-\beta}\log(1-t)\,dt .
\]
The full integral with factor \(1/2\) is \(-1/2\).
The missing initial part costs \(O(\alpha^2)\), and the other omitted part tends to zero with \(\beta\).
In the unconditional version the upper limit can similarly be made at most \(-1/2+\gamma\) for arbitrarily small \(\gamma>0\).

To pass from row volumes to the desired singular statistic use the principal minor expansion and the Euclidean-norm bound by the sum,
\[
       \det(BB^*+\epsilon^2 I)^{1/2}\le
               \sum_{R\subset[N]}\epsilon^{N-|R|} V_R .
\]
For \(\epsilon<1\) the expected contribution of the small subsets is at most \(2^N\epsilon^{\beta N}\), since \(\mathbb E V_R\le1\).
The large subsets cost at most \((1+\epsilon)^N\) times the uniform estimate for \(\mathbb E V_R\).
Taking Jensen's inequality for the log, then \(N\rightarrow\infty\) and \(\epsilon\downarrow0\), proves (3) and the strict version.

<a id="test"></a>
## Returning to the product and to nonzero diagonals

The singular law of each normalized free linear form \(L_h(s)\) is that of \(|s_1|\).
Indeed in every noncrossing pairing of the alternating moment of \(L_h(s),L_h(s)^*\), partners have opposite parities.
Every covariance used in that moment is one.
The free logarithm is \(-1/2\) by integration of \(\log|x|\) against the semicircle.
For example with \(x=2\cos\theta\), use
\(\log(2|\cos\theta|)=\lim_{r\uparrow1}\Re\log(1+r e^{2i\theta})\) against \(2\sin^2\theta/\pi\) on \((0,\pi)\).
Only the first Fourier coefficient contributes and convergence follows by the integrable bound from \(|1+r e^{2i\theta}|^2=(1-r)^2+4r\cos^2\theta\) near \(r=1\).
By [determinant multiplicativity](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) and the [Brown potential identity in Theorem 2.7](../literature/pdf/HS07--author.pdf#page=8),
\[
                    \int\log|z|\,d\mu_{T(s)}(z)=-d/2 .
\]
The affine output change pushes the spectral measures forward by \(z\mapsto b+az\), both at finite sizes and for the Brown measure by the potential identity.
Thus we work with \(T\).

Fix \(0<\epsilon<1\) and \(K>\max(1,\|T(s)\|)\).
Use the bounded continuous test
\(f_\epsilon(z)=\log\min(K,\max(\epsilon^d,|z|))\).
By exterior powers, for decreasingly ordered singular values and eigenvalue moduli,
\[
       \sum_i f_\epsilon(\lambda_i(T_N))
       \le\sum_{h=1}^d\sum_i\log\max(\epsilon,s_i(L_h(W^{(N)})))
       \le N\sum_h F_\epsilon(L_h(W^{(N)})).                               \tag{7}
\]
In fact take the product of the eigenvalue moduli above \(\epsilon^d\), of count \(k\).
It is bounded by the norm of the \(k\)-th exterior power, hence by the product over \(h\) of the first \(k\) singular values of each factor.
Include \(d(N-k)\log\epsilon\) and clip each factor below to get the first inequality.
This is the [exterior-power calculation](Yin_C_F0394_v3.md#proof) with a product of factors.

Writing \(A_h\) for the zero-diagonal version of each form, the sum on the right after division by \(N\) differs from \(\sum_h F_\epsilon(A_h)\) by \(o_{\mathbb P}(1)\) for this fixed \(\epsilon\), by the single-entry log estimate and (1).
If the mean law converges, the expected left side divided by \(N\) has limit at least \(-d/2\) by the free formula.
Thus
\[
              \liminf_{N\rightarrow\infty}\sum_h\mathbb E F_\epsilon(A_h)
                       \ge-d/2 .                                         \tag{8}
\]
Indeed restrict (7) to the event that the diagonal cost is at most any prescribed positive tolerance.
On its complement the clipped test is bounded and the zero-diagonal sum is at least \(d\log\epsilon\).
This argument requires no expectations of the original diagonal logs.
If instead the fixed-point determinant assertion holds, use on an event of probability tending to one that the unregularized normalized log of the product is at least \(-d/2\) minus the tolerance.
It is bounded above by the regularized sum, so the same lower estimate (8) follows.
Applying (3) on a subsequence violating (L-off) to all factors, with the strict loss on one of them, contradicts (8).
Convergence in probability of local \(L^1\) potentials gives convergence of tests against smooth compactly supported functions by taking the distributional Laplacian, hence weak convergence in probability since the target has full mass.
Taking bounded expectations gives the first hypothesis.

<a id="weak"></a>
## The singular-value comparison under (L-off)

We include the array comparison needed for the converse.
Under (L-off) and (D-trunc), every fixed square matrix polynomial has almost-sure weak singular-value convergence to the free singular law.
A selfadjoint polynomial has the corresponding ordinary spectral conclusion.
Use normalized traces and count channel multiplicities.
No moment assumption is made on the diagonals.

First work in probability.
Removing the diagonals changes each input by a sum of a term of arbitrarily small norm and a term of rank \(o_{\mathbb P}(N)\), by (D-trunc) and Markov's inequality.
This comparison passes through any fixed polynomial provided the singular laws of the individual inputs are tight in probability.
Indeed terms containing a rank error have rank at most that rank.
For each other factor split off the singular directions above a fixed large cut, paying only their ranks, and on the remainder telescope using bounded norms.
Choose the large cut first for the desired rank tolerance, then make the norm errors small.
This proves the same comparison for the outputs by the singular-value variational inequalities, or by Hermitian dilation.
For selfadjoint outputs symmetrize the two error parts before using the Hermitian inequalities.
The strict-off-diagonal inputs are tight in this sense by their expected normalized squared Hilbert--Schmidt norms.
The diagonal removal and rank comparison here apply even without (L-off).

Now truncate each normalized strict upper at a common \(\eta_N\downarrow0\) so slowly that its color's total discarded variance divided by \(N\), meaning
\[
   N^{-1}\sum_{a\ne b}\mathbb E
             |W_{j,ab}|^2\mathbf1_{\{|W_{j,ab}|>\eta_N\}},
\]
tends to zero.
Center the retained entries, reflect them and set the diagonals to zero.
The total change to each off-diagonal matrix tends to zero in normalized Hilbert--Schmidt norm in probability, hence has the same rank and norm comparison by cutting the singular values of the difference.
The resulting entries have modulus at most \(2\eta_N\), variance at most \(1/N\) and average deficit from \(1/N\) tending to zero in the displayed normalization.
For the last assertion the squared removed mean is at most the discarded second moment.

For a fixed colored normalized trace word of these matrices, singleton colored edges vanish by centering.
A colored edge of multiplicity \(l\ge2\) costs at most \((2\eta_N)^{l-2}/N\).
As in (2), only trees can contribute in the limit, and each edge must occur exactly twice in a single color.
The two traversals of each such edge are opposite, so use its variance regardless of the pseudovariance.
Replacing each variance by \(1/N\) costs \(o(1)\) on that tree.
For one edge fix its two labels and bound all other variance factors by \(1/N\), then sum the deficit over the two labels.
Summing over the finitely many edges proves the replacement.
The resulting rooted double traversals are precisely the noncrossing pairings respecting the color word, by first entrance and final exit from each child subtree.
They give the free semicircular moments.
This applies to fixed coefficient amplifications by expansion.
For each selfadjoint polynomial or dilation the expected spectral laws thus converge weakly to the compact free law by the moment method, using higher even moments for uniform integrability.

For the original matrices the same weak conclusion holds almost surely.
In either model, exposing the independent groups of upper edges starting at each site and the diagonal there, a change in one group costs bounded rank in the polynomial or its dilation.
For every fixed continuous compactly supported piecewise linear spectral test the normalized trace thus has failure \(O(e^{-c N})\) at any fixed positive tolerance about its expectation, by [rank comparison and row concentration](Yin_C_F0186_v4.md#row-concentration).
Apply this first to the truncated model to get convergence in probability, then transfer by the rank and norm comparison.
The resulting convergence of bounded test expectations in the original model and the same exponential estimate give almost-sure weak convergence on a countable determining class under every coupling.

<a id="cyclic"></a>
## Cyclic products and the exact classes

A cyclic rotation of \(XY\) to \(YX\) preserves every finite eigenvalue with algebraic multiplicity by the determinant identity.
The Brown law is unchanged as well.
Indeed the two eliminations of \(\left(\begin{smallmatrix}I&X\\Y&I\end{smallmatrix}\right)\) give \(\Delta(I-XY)=\Delta(I-YX)\) using the unit triangular factors, with the same corner weights.
Scaling one letter gives equality of the two potentials at all nonzero levels and hence equality of the Brown laws.
This is the same [cyclic reduction](Yin_C_F0186_v4.md#cyclic-selfadjoint-reduction) for bounded polynomial inputs.

Under (L-off) the preceding spectral comparison applies to the selfadjoint real-linear power or to \((V V^*)^k\).
Its free law is the Brown measure by spectral calculus.
This proves sufficiency through all dimensions and all couplings after the cyclic rotation and output change.
Conversely, under just (D-trunc), removing the diagonals from the selfadjoint expression leaves its expected weak limit unchanged by the rank and norm comparison.
After rotating back if necessary the zero-diagonal product therefore has the assumed mean weak limit.
Apply the already proved necessity with zero diagonals.
This proves all the equivalences for weak convergence.
The [array tail and potential estimates](Yin_C_F0393_v1.md#statement) under bounded average raw diagonal second moments yield the positive assertions on the plane and the Laplacian argument gives the converse.

## Current assessment

[Selected decision](#decision-directed-reviewed)

## Assessment history

### Decision directed-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T12:48 |
| status | open |
| reason | The candidate comparison uses independent directed entries only for the regularized singular log at zero. A separate selfadjoint reduction gives sufficiency on the stated subclasses. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Converse](#statement) | Necessity for every active color of a product, from the mean spectral measure or a single specified determinant. |
| support | [Exact classes](#exact) | Equivalence on the indicated subclasses and the extra diagonal condition for potentials. |
| argument | [Directed comparison](#proof) | Complete proof from the Hermitian dilations through the cyclic return. |
| support | [Volume](#volume) | Strict deficit, ordered rows and regularization. |
| support | [Product](#test) | Free determinant, clipped eigenvalue test and exceptional diagonal events. |
| support | [Array comparison](#weak) | Arbitrary fixed matrix polynomials in singular law, selfadjoint spectral laws, and diagonal removal without (L-off). |
| support | [Cyclic products](#cyclic) | Weak equivalence and stronger potential modes. |
| dependency | [Bai, Cui and Hu](../audits/literature/BCH24/Yin_U001.md#bch24-u001) | Section 5 row loss and volume mechanism adapted to the independent directed model. |
| dependency | [Multiplicativity](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Determinant of the product. |
| dependency | [Brown formula](../literature/pdf/HS07--author.pdf#page=8) | Theorem 2.7, equations (2.16) and (2.17), including the potential at zero. |
| dependency | [Exterior powers](Yin_C_F0394_v3.md#proof) | Comparison of eigenvalue products with singular values of factors. |
| dependency | [Rank concentration](Yin_C_F0186_v4.md#row-concentration) | Independent row groups with bounded-rank changes. |
| dependency | [Cyclic reduction](Yin_C_F0186_v4.md#cyclic-selfadjoint-reduction) | Deterministic and tracial determinant identities. |
| dependency | [Potential modes](Yin_C_F0393_v1.md#statement) | Conditional upgrade with bounded average raw diagonal second moments. |

### Decision directed-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T12:56 |
| status | proved |
| reason | At zero shift the two orientations of an edge do not meet in any leading tree of the dilation. The independent comparison then gives a strict volume loss. Independent inspection confirms necessity and the two classes with equivalence. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Converse](#statement) | Necessity for every active color of a product, from the mean spectral measure or a single specified determinant. |
| support | [Exact classes](#exact) | Equivalence on the indicated subclasses and the extra diagonal condition for potentials. |
| argument | [Directed comparison](#proof) | Complete proof from the Hermitian dilations through the cyclic return. |
| support | [Volume](#volume) | Strict deficit, ordered rows and regularization. |
| support | [Product](#test) | Free determinant, clipped eigenvalue test and exceptional diagonal events. |
| support | [Array comparison](#weak) | Arbitrary fixed matrix polynomials in singular law, selfadjoint spectral laws, and diagonal removal without (L-off). |
| support | [Cyclic products](#cyclic) | Weak equivalence and stronger potential modes. |
| dependency | [Bai, Cui and Hu](../audits/literature/BCH24/Yin_U001.md#bch24-u001) | Section 5 row loss and volume mechanism adapted to the independent directed model. |
| dependency | [Multiplicativity](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Determinant of the product. |
| dependency | [Brown formula](../literature/pdf/HS07--author.pdf#page=8) | Theorem 2.7, equations (2.16) and (2.17), including the potential at zero. |
| dependency | [Exterior powers](Yin_C_F0394_v3.md#proof) | Comparison of eigenvalue products with singular values of factors. |
| dependency | [Rank concentration](Yin_C_F0186_v4.md#row-concentration) | Independent row groups with bounded-rank changes. |
| dependency | [Cyclic reduction](Yin_C_F0186_v4.md#cyclic-selfadjoint-reduction) | Deterministic and tracial determinant identities. |
| dependency | [Potential modes](Yin_C_F0393_v1.md#statement) | Conditional upgrade with bounded average raw diagonal second moments. |
| review | [Independent review](../audits/reviews/Yin_R_F0401_v1.md#finding) | Complete comparison, both necessity implications and the equivalences, including the Brown formula and diagonal hypotheses. |
