---
author: Yin
---

# Brown convergence in probability under off-diagonal Lindeberg and truncated diagonal negligibility

<a id="statement"></a>
## Matrix polynomials and rational expressions

Let \(W^{(N)}=(W_j^{(N)})\) be the [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) with centered strict upper entries of second absolute moment \(1/N\).
Assume in each color
\[
 \begin{split}
   \frac1N\sum_{i<h}\mathbb E
       \big[ |W_{j,ih}^{(N)}|^2\mathbf1_{\{|W_{j,ih}^{(N)}|>\eta\}}\big]
                 &\longrightarrow0\qquad(\eta>0),\\
   \frac1N\sum_i\mathbb E\min(1,|W_{j,ii}^{(N)}|^2)&\longrightarrow0 .
 \end{split}                                                           \tag{1}
\]
These are (L-off) and (D-trunc).
The diagonal entries are real and need not be centered.
There are no assumptions on logarithmic moments, the directions of the off-diagonal entries or the coupling across sizes.

Take any fixed \(m\)-square matrix polynomial in selfadjoint indeterminates or a fixed [R1 realization](Yin_C_F0394_v4.md#statement)
\[
                R=D-CQ^{-1}B
\]
with affine blocks and \(Q\) invertible at every finite Hermitian tuple.
Write \(\mu_N\) for the empirical eigenvalue probability of \(R(W^{(N)})\), with algebraic multiplicities, and \(\mu\) for the Brown probability of \(R(s)\) at free standard semicirculars, with normalized traces.
For a probability \(\nu\) put
\[
       \ell(\nu)=\int\log^+|y|\,d\nu(y),\qquad
       V_\nu(w)=\int(\log|w-y|-\log^+|y|)\,d\nu(y).
\]
Then
\[
 \begin{split}
                  \mu_N&\Rightarrow\mu\quad\text{in probability},\qquad
                                  \mathbb E\mu_N\Rightarrow\mu,\\
            \mathbb E\|V_{\mu_N}-V_\mu\|_{L^p(D_\rho)}^r
                           &\longrightarrow0
                \qquad (1\le p<\infty,\ 0<r,\rho<\infty),                \tag{2}
 \end{split}
\]
with \(D_\rho=\{w:|w|<\rho\}\).
For any indicated \(p,\rho\), convergence of the ordinary potentials \(U_\nu=V_\nu+\ell(\nu)\) in that norm in probability is equivalent to \(\ell(\mu_N)\to\ell(\mu)\) in probability.
Convergence of the \(r\)-th moment of the ordinary norm error to zero is equivalent to \(\mathbb E|\ell(\mu_N)-\ell(\mu)|^r\to0\).
No almost-sure limit is asserted under (1).

If \(Q(s)\) is merely injective, write \(\mu\) for the affiliated Brown probability of \(R(s)\).
For
\[
                     R_t=D-C(Q^*Q+t1)^{-1}Q^*B
\]
there exists a deterministic integer sequence \(J(N)\uparrow\infty\) such that for every deterministic sequence of integers \(j(N)\to\infty\) with \(1\le j(N)\le J(N)\), (2) and both equivalences hold for the eigenvalue probabilities of \(R_{1/j(N)}(W^{(N)})\) through all sizes.
This claim concerns slow regularization and does not presume exact invertibility on the arrays.

<a id="criterion"></a>
## Pairing the levels by an algebraic flag

Use the [two-level criterion](Yin_C_F0418_v1.md#statement).
It applies to the normalized monic pencil from the affine linearization with spectral parameter \(w\), using the same construction for matrix polynomials.
Use a single ordinary elimination \(T_0\), independent of the levels, with initial sites including every diagonal of magnitude greater than one.
For independent uniform \(w,w'\) in a fixed disk, independent of the arrays, the criterion requires that the sum over irreducible diagonal blocks of the differences of \(\log^-s_1(L(T_0))\) at these levels, divided by \(mN\), tend to zero in probability.
Here for a monic block \(M\) we put
\[
       L(T)=M_{O,O}-M_{O,T}M_{T,T}^{-1}M_{T,O},
                        \qquad O=T^c,\qquad t(T)=s_1(L(T))
\]
with the empty conventions in the criterion.
All principal blocks are invertible almost everywhere in the level for each fixed sample, simultaneously for all subsets, by the affine characteristic determinant and R1.
Throughout we omit the probability tending to zero of fewer than \(N/2\) ordinary sites.

Before taking a flag the normalized coefficient tuple is rational in \(w\).
Use the [algebraic flag](Yin_C_F0423_v1.md#flag) over a fixed finite extension \(K\) of \(\mathbb C(w)\).
Evaluate every block on one common measurable branch at a level, with the same selection rule at both levels.
Off finitely many points the blocks have fixed sizes and active sets, and give exactly the numerical simple classes with multiplicities.
Write \(B_j(w)\) for the active coefficients of one such block, so \(M=1+\sum_j B_j(w)\otimes W_j^{(N)}\).
On compact subsets avoiding the finite exceptional points these tuples belong to compact irreducible families with positive active norm bounds, by compactness of the set of all sheets there.

For a matching numerical block and algebraic block the two Schur complements are related by the same channel similarity, repeated over the ordinary sites.
The two values of \(\log^- t(T_0)\) differ by at most the log condition number of that similarity, also for the empty convention.
The sum of these bounds is a fixed Borel function of the level finite almost everywhere by the flag comparison, so divided by \(N\) it vanishes in probability.
We may use the algebraic blocks in the criterion.
They are labeled by the field flag, even if following a path between the two levels could permute the sheets.

Suppose the comparison fails on some disk.
Go to a subsequence with failure probability bounded below positively at fixed tolerance.
Use the [prepared extraction](Yin_C_F0418_v2.md#preparation) including this disk and its countable patch exhaustion, and take its eliminated set as \(T_0\).
This is legitimate since by the [common inverse comparison](Yin_C_F0418_v3.md#intersection) any switch from the original set to this prepared set changes the normalized losses by \(o_{\mathbb P}(1)\).
Both choices have the [ordinary spread](Yin_C_F0416_v1.md#statement) and [second-index](Yin_C_F0417_v1.md#statement) bounds, including for [extended lists](Yin_C_F0419_v1.md#compatibility).
One can apply the comparison first on fixed coefficient patches and then exhaust the disk.
Indeed on each patch (1) puts all large diagonal sites in the initial set of size \(o(N)\) in probability and makes the remaining bounded diagonal squares negligible in normalized sum.
The Schur correction has both ranges in the required spaces since its two outside factors use only edges to \(T_0\).
These observations apply also to every later choice of \(T\).

By the finite number of blocks and exchangeability of the levels, on a further subsequence there is one fixed nonconstant algebraic block and \(c>0\) such that with probability bounded below positively
\[
          \log^-t(T_0;w)-\log^-t(T_0;w')\ge cN .                       \tag{3}
\]
In particular \(t(T_0;w)\le e^{-cN}\).
The [necessary skew condition](Yin_C_F0418_v2.md#obstruction) supplies a sign pattern \(\sigma\) with [distance](Yin_C_F0418_v2.md#statement) tending to zero on a further subsequence, and an invertible skew form
\[
                     S B_j=\sigma_j B_j^{\mathsf T} S .
\]
To apply that condition in numerical coordinates, retain a positive fraction on which the block at \(w\) matches one fixed numerical label on one patch, with bounded similarity cost.
The exponential bound still holds with \(c/2\) there.
Use the independent uniform law on the patch with any further restrictions included in the events.
The transpose form transfers by congruence.
Since solvability and transpose sign are constant on the algebraic block off a finite set, this supplies a skew solution over \(K\) valid on **all** the remaining sheets.
In particular the block size \(q\) is even.

<a id="bounds"></a>
## Choices common to the two levels

Fix this solution over \(K\).
For \(K_j=S B_j\), select \(q\) columns from their horizontal stack with nonzero basis determinant in \(K\).
Such a basis exists since the sum of the images of the \(B_j\) is nonzero and invariant under them all.
Use this basis for the [nonzero entry bounds](Yin_C_F0415_v2.md#statement).
Likewise select one [square subsystem](Yin_C_F0421_v2.md#canonical) with nonzero determinant at zero shifts over \(K\).
The existence follows by the same irreducibility argument there over the algebraic closure.
Both selections are fixed before the levels are drawn.

Enlarge the finite exceptional set to remove zeros and poles of the nonzero entries of \(S,K_j\) after the indicated change of coordinates, the basis and subsystem determinants, and all the fixed exceptions of the [area comparison](Yin_C_F0423_v1.md#statement) for this rational subsystem formula.
Off this set take compact subsets exhausting the disk.
Above any such compact set the inverse matrices at zero shifts are bounded and all required nonzero moduli have positive lower bounds by compactness on the surface.
For all sufficiently small real shifts \(d_j\) the same subsystem therefore defines \(C(w,d)\) with bounded norm and inverse norm and nonzero denominators on every sheet above the compact set.
It is rational over \(K\) in the shifts since the formula uses transpose without complex conjugation.

Choose one such compact set \(E\) with complement in the disk of area small enough that imposing \(w,w'\in E\) in (3) retains a positive lower probability.
Work henceforth in the product law of independent uniform levels on \(E\), independent of the inputs.
We use (3) itself as the event.
The patch restriction used to deduce the existence of the sign and form is no longer needed.

<a id="comparison"></a>
## Transfer from the worse level

Apply the [relative obstruction](Yin_C_F0418_v3.md#statement) with \(b=c\) and \(0<\epsilon<c/8\), using (3).
We may pass to a further subsequence and retain subevents with a common positive lower probability.
There is a second elimination \(T\) with \(|T|=o(N)\) in probability, a deterministic diagonal unitary \(\widehat U\), and shifts \(d_j\) tending to zero in probability, jointly with the input matrices independent of the two levels.
Indeed the preparation uses the joint **law** of the first scale with the other data, and samples its sets and shifts from the inputs and deterministic data alone.
We can use exactly that construction on the product space with \(w'\) independent.
Write \(O=T^c,\ k=\min(q|T|,q|O|)\), and for \(v=w,w'\) put
\[
          A(v)=C(v,d)\widehat U_O^* L(T;v)\widehat U_O,\qquad
                    \rho_v=\rho(A(v),k)
\]
in the [signed minor convention](Yin_C_F0422_v1.md#statement).
For \(w\) we have on the retained events
\[
                         \rho_w\le e^{\epsilon N}t(T_0;w).             \tag{4}
\]

In the ambient product law we have
\[
                            \log\rho_{w'}-\log\rho_w=o_{\mathbb P}(N).  \tag{5}
\]
Indeed for each input and choice of sites the eliminated block is invertible over \(K\), since its numerical specializations are invertible almost everywhere by the principal determinant identity.
The small-shift condition and nonempty ordinary set hold with probability tending to one.
On those data use the [cleared minor comparison](Yin_C_F0423_v1.md#minor) with the **same** shifts, sites, coefficients of the expressions and gauge at the two levels.
The formula at \(w'\) need not arise from any near-kernel test there.
No conditioning on (3) or its subevents enters (5).

At \(w'\) the ordinary term in \(A(w')\) has polynomial norm with probability tending to one.
In fact all remaining diagonals are bounded by one and the expected squared Frobenius norm of each whole off-diagonal part is \(N-1\).
The coefficients are bounded on \(E\), including the channel multiplier for small shifts.
The remaining correction has rank at most \(k\) without any norm control.
Since \(q|O|\) is even and \(C(w',d)^{-1}\) is bounded, the first [signed minor inequality](Yin_C_F0422_v1.md#statement) gives, outside vanishing probability,
\[
                          \min(1,t(T;w'))\le N^{C_1}\rho_{w'} .         \tag{6}
\]
Apply the common inverse comparison again at \(w'\) with the two site sets \(T,T_0\).
This uses only their ambient spread and second-index estimates.
By (4)–(6), after removing vanishing probability from the retained events,
\[
 \begin{split}
        \log^-t(T_0;w')&=\log^-t(T;w')+o(N)\\
                       &\ge-\log\rho_{w'}-O(\log N)-o(N)\\
                       &\ge\log^-t(T_0;w)-\epsilon N-o(N).
 \end{split}
\]
Here all probabilistic errors can be bounded by deterministic \(o(N)\) amounts off sets of vanishing probability.
This contradicts (3).

<a id="limits"></a>
## Centering and slow regularization

The two-level criterion now proves (2).
For ordinary potentials the difference between the two errors is the constant function \(\ell(\mu_N)-\ell(\mu)\) on the disk.
Its \(L^p\) norm is \((\pi\rho^2)^{1/p}\) times the absolute value.
Both equivalences follow by the triangle inequality in both directions and \((x+y)^r\le\max(1,2^{r-1})(x^r+y^r)\) for \(x,y\ge0\).

For the last assertion use the [affine Tikhonov realization and free limit](Yin_C_F0394_v3.md#tikhonov).
At each \(t>0\) it is R1, and the free Brown probabilities \(\mu_t\) converge weakly to \(\mu\) as \(t\downarrow0\).
The [affiliated evaluation](Yin_C_F0394_v3.md#proof) has finite \(\ell(\mu)\).
With \(d_{\rm w}\) a bounded metric for weak convergence of probabilities, choose strictly increasing deterministic integers \(N_j\) so that
\[
             \mathbb E d_{\rm w}(\mu_{N,1/j},\mu_{1/j})\le1/j
                                              \quad(N\ge N_j).
\]
Here \(\mu_{N,t}\) counts the eigenvalues of \(R_t(W^{(N)})\).
Such a choice follows from (2) at each fixed \(j\).
Take \(J(N)=\max(\{1\}\cup\{j:N_j\le N\})\).
For every allowed sequence, the triangle inequality and free weak convergence give weak convergence in probability to \(\mu\) and hence convergence of the means on bounded continuous tests.
By [bounded continuity of the centered kernel](Yin_C_F0393_v1.md#kernel) as a map into \(L^p(D_\rho)\), weak convergence in probability gives centered norm convergence in probability with a fixed uniform bound, hence convergence of each positive moment.
Apply the same constant comparison as before.

## Current assessment

[Selected decision](#decision-truncated-reviewed)

## Assessment history

### Decision truncated-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T18:20 |
| status | open |
| reason | The algebraic flag compares the signed minor ratio at two levels. Only the level with larger logarithmic loss needs a graph approximation. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Brown limits](#statement) | All matrix polynomials, R1, centered and ordinary potentials and slow regularization. |
| argument | [Paired levels](#criterion) | Full proof beginning with the independent level criterion, extraction and choice of form. |
| support | [Common bounds](#bounds) | Uniform subsystem and basis choices over one field. |
| support | [Transfer](#comparison) | Joint independence and one-sided use of the graph estimate. |
| support | [Limits](#limits) | Centered norm, ordinary scalar and deterministic choice of scales. |
| dependency | [Input model](../tasks/Yin_T_F0013_v2.md#input-model) | Independence and normalization. |
| dependency | [R1](Yin_C_F0394_v4.md#statement) | Scope of the realization and polynomial reduction. |
| dependency | [Two-level criterion](Yin_C_F0418_v1.md#statement) | Common elimination, principal identity, weak and centered equivalences. |
| dependency | [Algebraic flag](Yin_C_F0423_v1.md#flag) | Specialization, sign systems and comparison with the numerical blocks. |
| dependency | [Prepared extraction](Yin_C_F0418_v2.md#preparation) | Common choice independent of both levels. |
| dependency | [Inverse comparison](Yin_C_F0418_v3.md#intersection) | Invariance at normalized logarithmic scale. |
| dependency | [Ordinary elimination](Yin_C_F0416_v1.md#statement) | Bounded ordinary diagonals, correction spaces and spread. |
| dependency | [Second index](Yin_C_F0417_v1.md#statement) | Small norm of the remaining inverse at exponential scale. |
| dependency | [Extended lists](Yin_C_F0419_v1.md#compatibility) | Compatibility with earlier spread and restoration. |
| dependency | [Necessary obstruction](Yin_C_F0418_v2.md#obstruction) | Existence of a compatible skew form on positive events. |
| dependency | [Signs](Yin_C_F0418_v2.md#statement) | Definition of the distance and compatibility. |
| dependency | [Channel entries](Yin_C_F0415_v2.md#statement) | Positive bounds after a fixed basis choice. |
| dependency | [Channel subsystem](Yin_C_F0421_v2.md#canonical) | Rational formula and bounded inverses at small shifts. |
| dependency | [Area comparison](Yin_C_F0423_v1.md#statement) | Uniform constants over the compact set for the fixed formulas. |
| dependency | [Relative obstruction](Yin_C_F0418_v3.md#statement) | New elimination, shifts and comparison at the worse level. |
| dependency | [Signed ratio](Yin_C_F0422_v1.md#statement) | Universal first singular inequality at the second level. |
| dependency | [Cleared minors](Yin_C_F0423_v1.md#minor) | Conditional area bound at order proportional to the number of eliminated sites plus one. |
| dependency | [Regularization](Yin_C_F0394_v3.md#tikhonov) | Affine realization and free weak convergence. |
| dependency | [Affiliated limit](Yin_C_F0394_v3.md#proof) | Brown probability with finite positive log integral. |
| dependency | [Centered kernel](Yin_C_F0393_v1.md#kernel) | Bounded continuous map on probabilities for every finite local exponent. |

### Decision truncated-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T18:25 |
| status | proved |
| reason | The same eliminated set and shifts give a common comparison of the signed ratio at both levels. The relative obstruction and the first singular inequality then rule out a positive gap of linear size. Independent inspection confirms the transfer, including the retained sublinear error for the change of sites. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Brown limits](#statement) | All matrix polynomials, R1, centered and ordinary potentials and slow regularization. |
| argument | [Paired levels](#criterion) | Full proof beginning with the independent level criterion, extraction and choice of form. |
| support | [Common bounds](#bounds) | Uniform subsystem and basis choices over one field. |
| support | [Transfer](#comparison) | Joint independence and one-sided use of the graph estimate. |
| support | [Limits](#limits) | Centered norm, ordinary scalar and deterministic choice of scales. |
| dependency | [Input model](../tasks/Yin_T_F0013_v2.md#input-model) | Independence and normalization. |
| dependency | [R1](Yin_C_F0394_v4.md#statement) | Scope of the realization and polynomial reduction. |
| dependency | [Two-level criterion](Yin_C_F0418_v1.md#statement) | Common elimination, principal identity, weak and centered equivalences. |
| dependency | [Algebraic flag](Yin_C_F0423_v1.md#flag) | Specialization, sign systems and comparison with the numerical blocks. |
| dependency | [Prepared extraction](Yin_C_F0418_v2.md#preparation) | Common choice independent of both levels. |
| dependency | [Inverse comparison](Yin_C_F0418_v3.md#intersection) | Invariance at normalized logarithmic scale. |
| dependency | [Ordinary elimination](Yin_C_F0416_v1.md#statement) | Bounded ordinary diagonals, correction spaces and spread. |
| dependency | [Second index](Yin_C_F0417_v1.md#statement) | Small norm of the remaining inverse at exponential scale. |
| dependency | [Extended lists](Yin_C_F0419_v1.md#compatibility) | Compatibility with earlier spread and restoration. |
| dependency | [Necessary obstruction](Yin_C_F0418_v2.md#obstruction) | Existence of a compatible skew form on positive events. |
| dependency | [Signs](Yin_C_F0418_v2.md#statement) | Definition of the distance and compatibility. |
| dependency | [Channel entries](Yin_C_F0415_v2.md#statement) | Positive bounds after a fixed basis choice. |
| dependency | [Channel subsystem](Yin_C_F0421_v2.md#canonical) | Rational formula and bounded inverses at small shifts. |
| dependency | [Area comparison](Yin_C_F0423_v1.md#statement) | Uniform constants over the compact set for the fixed formulas. |
| dependency | [Relative obstruction](Yin_C_F0418_v3.md#statement) | New elimination, shifts and comparison at the worse level. |
| dependency | [Signed ratio](Yin_C_F0422_v1.md#statement) | Universal first singular inequality at the second level. |
| dependency | [Cleared minors](Yin_C_F0423_v1.md#minor) | Conditional area bound at order proportional to the number of eliminated sites plus one. |
| dependency | [Regularization](Yin_C_F0394_v3.md#tikhonov) | Affine realization and free weak convergence. |
| dependency | [Affiliated limit](Yin_C_F0394_v3.md#proof) | Brown probability with finite positive log integral. |
| dependency | [Centered kernel](Yin_C_F0393_v1.md#kernel) | Bounded continuous map on probabilities for every finite local exponent. |
| review | [Independent review](../audits/reviews/Yin_R_F0422_v4.md#finding) | Full statement and proof through the centered and ordinary modes and all permitted slow schedules. |
