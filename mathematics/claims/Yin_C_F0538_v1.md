---
author: Yin
---

# A coefficient criterion for Lindeberg necessity at every selfadjoint matrix polynomial

<a id="statement"></a>
## Finite systems and a converse in either direction

Let \(P=P^*\) be a fixed \(m\)-square matrix polynomial in \(d\) selfadjoint letters.
Let \(s\) be free standard semicirculars, let \(\tau_m\) include normalized channel trace, and let \(\mu\) be the spectral probability of \(P(s)\).
Fix one letter \(j_*\).
Use the [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) with centered strict uppers of second absolute moment \(1/n\) in normalized units, all colors and upper positions independent within each size, including the independent real diagonals.
Assume (D-trunc) on the diagonals.
Write \(\mu_n\) for the empirical eigenvalue probability of \(P(W)\) in dimension \(mn\).

There is the following criterion using only the coefficients of \(P\).
For rational \(0<e<1\) and integers \(a\ge1\) form the [finite system](#system) below.
Its variables are probabilities on a prescribed finite grid, with polynomial inequalities and sizes specified by the coefficients and the test list.
It has no input random matrices or unknown limiting measures.

**The off-diagonal Lindeberg condition on \(j_*\) is necessary for \(\mathbb E\mu_n\Rightarrow\mu\) if and only if for every rational \(0<e<1\) some \(a\) gives an infeasible system.**
Here necessity is the universal implication over the specified arrays.
One may replace mean weak convergence by weak convergence in probability or by almost-sure weak convergence, even requiring the latter for every coupling.
The answer is also identical for convergence of the ordinary planar logarithmic potentials to the free potential in local \(L^1\) in probability, or in all finite local \(L^q\) almost surely with all finite positive moments of the disk norm errors.
The same is true with the scalar positive log moment subtracted.
These are statements of necessity, without a sufficiency claim for ordinary potentials under (D-trunc) alone.

In fact if all systems at some \(e\) are feasible, a single sequence of **real symmetric** laws with zero diagonals, real symmetric entry distributions and the exact specified variances violates (L-off) on \(j_*\) while satisfying all these convergence conclusions through all sizes.
The tail loss stays bounded below at a fixed positive amplitude.
The same criterion applies if the input class for necessity is restricted by bounded average raw diagonal second moments.
Test each active letter separately to decide joint necessity.
This gives a countable hierarchy, with no bound asserted on the first infeasible level or a terminating decision algorithm for the whole criterion.
It addresses [F0012, Axis A.1](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg), complementing [direct low-degree inequalities](Yin_C_F0537_v1.md#statement).
It does not classify general nonnormal evaluations.

<a id="pencil"></a>
## The finite pencil used in the test

Write \(P=D-FQ^{-1}G\) by [unit triangular word chains](Yin_C_F0394_v1.md#planar) with \(D=D^*\), affine factors and \(Q\) of order \(q\) with polynomial inverse.
For instance use a chain for each nonconstant monomial, with the coefficient in the first factor and the sign chosen for subtraction, and direct sums over entries.
Allow a dummy unit block with zero coupling.
Use the selfadjoint doubling of [BMS17, arXiv v3, §3, Corollary 3.5](../audits/literature/BMS17/Yin_U001.md#anderson-selfadjoint-linearization) in the following matrix convention.
Set \(h=m+2q\) and
\[
 J=\begin{pmatrix}0&Q\\ Q^*&0\end{pmatrix},\qquad
 B=2^{-1/2}\begin{pmatrix}G^*&F\end{pmatrix},\qquad
 \mathcal L_t=\begin{pmatrix}D-t I_m&B\\ B^*&J\end{pmatrix}.
\]
Thus \(BJ^{-1}B^*=(FQ^{-1}G+G^*Q^{-*}F^*)/2=D-P\), and \(\mathcal L_t\) is affine and selfadjoint for real \(t\).
At finite Hermitian inputs it is congruent to
\[
                 \operatorname{diag}(P-tI_m,J_0),\qquad
                 J_0=\begin{pmatrix}0&I_q\\ I_q&0\end{pmatrix} .        \tag{1}
\]
Indeed \(J=C^* J_0 C\) for \(C=\operatorname{diag}(I_q,Q)\).
Writing \(V=\operatorname{diag}(I_m,C)
 \left(\begin{smallmatrix}I_m&0\\J^{-1}B^*&I_{2q}\end{smallmatrix}\right)\)
gives \(\mathcal L_t=V^*\operatorname{diag}(P-tI_m,J_0)V\), with \(V,V^{-1}\) both polynomial.
Consequently the number of strictly negative eigenvalues of \(o\mathcal L_t\), for \(o=\pm1\), is \(qn\) plus that of \(o(P-tI_m)\).
This follows from the bijection of negative subspaces under the invertible congruence, including when there are zero eigenvalues.

<a id="system"></a>
## Constructing the tests

For a real polynomial \(f\) put
\[
                      p_f(x)=1-(1+xf(x)^2)^2,\qquad
                      u_f(x)=1-p_f(-x).
\]
Then \(p_f\le\mathbf1_{(-\infty,0)}\) and \(u_f\ge\mathbf1_{(-\infty,0]}\).
Fix an enumeration of all
\[
          (K,t,o,f,g)\in\mathbb N_{>0}\times\mathbb Q\times\{1,-1\}
                                                   \times\mathbb Q[x]^2 .
\]
Use any enumeration exhausting this list.

For the moment allow an arbitrary finite number \(N\) of types of equal weight.
For each color \(j\) and pair of types \(\alpha,\beta\), including equal types, let
\(\theta_{j,\alpha\beta}=\theta_{j,\beta\alpha}\) be probability measures on \([0,\infty)\).
Define
\[
 \begin{split}
 \Phi(\theta)&=\frac1{N^2}\sum_{\alpha,\beta}
                \int \min(x^2,1)\,d\theta_{j_*,\alpha\beta}(x),\\
 w_{j,b,K}(\alpha,\beta)&=\int_{[0,K]}x^{2b-2}\,d\theta_{j,\alpha\beta}(x)
                                                \qquad(b\ge1),
 \end{split}                                                           \tag{2}
\]
with \(x^0=1\) also at zero.
To compute \(\mathcal W_K(\theta;o\mathcal L_t,p_f)\), expand the normalized \(h\)-channel trace of the polynomial \(p_f(o\mathcal L_t)\) in ordered words of the letters, keeping the channel coefficients in their order.
Replace an empty word by one.
For a word of length \(l>0\), use all identifications of sites along a closed walk of \(l\) steps with consecutive colors given by the word.
This means partitions of positions \(0,\ldots,l-1\), reading the last endpoint as position zero.
Keep just those for which no step is a loop, the underlying simple graph is a tree, and each edge has only one color.
An edge traversed \(2b\) times in color \(j\) has weight \(w_{j,b,K}(\alpha,\beta)\) for its endpoint types.
Take the product over distinct edges and average over independent uniform assignments of types to the vertices.
Sum over the kept partitions, using each once.
These rules give a real number by reversal or by taking real parts of the coefficients.
They also apply to any other real test polynomial.

The system at \(e,a\) uses the first \(a\) tests and requires
\[
 \begin{split}
       \Phi(\theta)&\ge e,\\
       \mathcal W_K(\theta;o\mathcal L_t,p_f)
        &\le \frac{q+m\,\tau_m u_g(o(P(s)-t I_m))}h
                                       +\frac d{K^2}+\frac1a .         \tag{3}
 \end{split}
\]
The free term is computed by summing noncrossing pairings of like letters in a finite polynomial trace.

Here are explicit sizes sufficient in (3).
For each summand of each of the first \(a\) tree expressions let \(c_\nu\) be its real coefficient, \(l_\nu\) its word length and \(K_\nu\) its cutoff, retaining repetitions.
Include constant terms with length zero.
Put
\[
     C_a=4+\sum_\nu |c_\nu|(l_\nu+2)^2(1+K_\nu)^{l_\nu},\qquad
     M_a=\lceil 64a C_a\rceil,\qquad N_a=M_a^2 .
\]
Use exactly \(N=N_a\) types and probability vectors on
\[
                \{i/M_a:0\le i\le (K_{\max}+1)M_a\},
\]
where \(K_{\max}\) is the largest cutoff in use.
All constraints including symmetry, nonnegativity and total mass one are finite real polynomial conditions.
The systems need not be nested.

<a id="argument"></a>
<a id="walks"></a>
## The finite trace comparison

We use the colored walk mechanism of [Mal17, arXiv v1, Definitions 2.5–2.6 and Proposition 2.8](../audits/literature/Mal17/readme.md#unaudited-discovery-overview) and the position-dependent even moments of [BSSS22, arXiv v1, §5.5, (5.10) and Result 5.3](../audits/literature/BSSS22/readme.md#unaudited-discovery-overview).
The former uses homogeneous laws within each heavy Wigner color and the latter concerns a single real symmetric matrix.
In particular we include trees of maximal edge number, in view of the [endpoint issue in Definition 2.5 of Mal17 v1](../audits/literature/Mal17/Yin_U001.md#mal17-u001).
We prove the comparison needed here directly for independent heterogeneous complex Hermitian inputs with no convergence assumption on their profiles.

Erase the diagonals, which preserves any mean weak limit by the [rank and norm comparison](Yin_C_F0397_v2.md#weak) for selfadjoint polynomials, with fixed channel factors costing only fixed rank multiples.
For distinct sites take \(N=n\) in (2) and set
\[
             \theta_{j,il}(D)
                 =n\,\mathbb E\big[|(W_j)_{il}|^2
                                    \mathbf1_{\{|(W_j)_{il}|\in D\}}\big] .
                                                                         \tag{4}
\]
At identical sites set \(\theta_{j,ii}=\delta_0\).
These are probabilities and reflection gives symmetry.
In particular \(\Phi\to0\) is equivalent to (L-off) in the selected color.
Indeed a fixed positive tail average is bounded by \(\Phi/\min(\eta^2,1)\) at threshold \(\eta\) in the normalization \(n^{-1}\sum_{i\ne l}\mathbb E|(W_{j_*})_{il}|^2\mathbf1_{\{|(W_{j_*})_{il}|>\eta\}}\).
Conversely \(\Phi\) is at most \(\eta^2\) plus that tail average.
The normalization differs from (L-off) by \((n-1)/n\).

Let \(W^{[K]}\) keep the entries of modulus at most \(K\), setting the others to zero, **without recentering**.
For every fixed test polynomial \(p\),
\[
 \mathbb E\operatorname{tr}_{hn}p(o\mathcal L_t(W^{[K]}))
           =\mathcal W_K(\theta;o\mathcal L_t,p)+O_{K,p,t,P}(1/n).    \tag{5}
\]
For a strict-upper entry the absolute value of the truncated first moment is at most \(1/(nK)\) by the original centering.
For multiplicity \(r\ge2\) the absolute moment is at most \(K^{r-2}/n\).
In a word of length \(l\), a walk pattern on \(v\) distinct sites with \(b'\) distinct unordered colored edges costs \(O(n^{v-1-b'})\) after summing and normalizing, by entry independence.
Loops give zero.
Connectivity gives \(v\le b'+1\), with equality only on a tree with one color per edge.
In that case each cut edge is crossed equally often in both directions, so its contribution is \(w_{j,b,K}/n\) with no phase.
Summing first over distinct site labels gives the independent uniform vertex average up to \(O(1/n)\) by the collision bound and bounded weights.
This proves (5), uniformly over the entry laws.

For each fixed \(K,t,o\), the mean spectral probabilities of the truncated pencil have moments of every fixed even order bounded uniformly in \(n\), by the same count.
Any weak subsequential limit \(\gamma\) inherits the limits of all moments there by truncation and the next even bound.
It satisfies
\[
               \int x^{2r}\,d\gamma(x)
                             \le (C_{K,t,P}(2r+1))^{2r}.             \tag{6}
\]
Indeed expand the \(2r\) affine factors, bounding channel products by the product of norms and counting at most \((d+1)^{2r}\) choices.
A length-\(l\) word has at most \((l+1)^l\) partitions and each kept weight product is at most \(K^l\).
In particular \(\gamma\) has an exponential moment of positive order by the exponential series, Cauchy–Schwarz and the factorial lower bound.
This assertion is for the affine pencil at fixed cutoff.
We need no determinacy of the moments of \(P(W^{[K]})\).

<a id="forward"></a>
## From failure of necessity to feasible finite systems

Suppose the mean weak convergence holds while (L-off) fails for \(j_*\).
Take a subsequence and rational \(e\in(0,1)\) with \(\Phi\ge2e\).
Use the erased matrices and (4).
Changing one unordered input entry changes the pencil by rank at most \(2h\).
By the second moment bound, the expected rank fraction on going to \(W^{[K]}\) is at most \(d/K^2\).
A rank-\(k\) Hermitian change alters any half-line count by at most \(k\), by restricting sign subspaces to the kernel of the difference.
Since \(p_f\le\mathbf1_{(-\infty,0)}\), formula (1) and the upper bound by \(u_g\) give
\[
 \mathbb E\operatorname{tr}_{hn}p_f(o\mathcal L_t(W^{[K]}))
   \le \frac{q+m\,\mathbb E\mu_n\{x:o(x-t)<0\}}h+\frac d{K^2}.
\]
Here \(\mu_n\) is taken after diagonal erasure.
The limsup of the probability term is at most \(\mu\{x:o(x-t)\le0\}\) by the closed half-line and mean weak convergence.
This is at most the free trace in (3).
At any fixed \(a\), (5) now gives all the inequalities on the first \(a\) tests with slack \(1/(4a)\) in place of \(1/a\) for sufficiently large sizes in the subsequence.

We verify that the type and grid bounds suffice.
First send \(x\le K_{\max}\) to \(\lceil M_a x\rceil/M_a\) and larger \(x\) to \(K_{\max}+1\).
Every cutoff test is unchanged as a membership test because the cutoffs are integers.
A product of weights for a length-\(l\) tree is an integral over independent edge magnitudes of a product of the cut powers in (2).
On the retained domain the change in that product is bounded by \(l(1+K)^l/M_a\) by telescoping powers.
The loss changes by at most \(2/M_a\).
The sum of absolute errors over the loss and all test values is therefore at most \(C_a/M_a\).

Next draw \(N_a\) independent uniform old types with replacement, and restrict the rounded symmetric profile to those labels, assigning equal mass to the new indices.
For a vertex average over \(v\) vertices of an integrand bounded by \(B_0\), its expected value differs from the original by at most \(B_0 v^2/N_a\).
Indeed the new uniform indices for the \(v\) positions coincide with probability at most \(v(v-1)/(2N_a)\), and off collisions their sampled old types are independent.
The variance is at most \(2B_0^2 v^2/N_a\), by taking two vertex assignments and observing that disjoint index lists use independent samples.
The same reasoning applies to the two positions of the loss.
Use \(v\le l+1,\ B_0=(1+K)^l\) on each tree.
The expected sum of absolute errors is at most \(4C_a/\sqrt{N_a}\).
There is a choice attaining at most this bound.
For the loss, if necessary take the original subsequence with a fixed margin and use the argument first at all sufficiently large \(a\), so that the loss error is less than \(e\).

To cover small \(a\) as well, the loss can be kept **from below** by the following uniform choice of \(e\).
Let \(\epsilon_0>0\) be a common lower bound for \(\Phi\) on the subsequence.
For the finitely many small levels with \(5/(64a)\ge\epsilon_0/2\), prescribe the first two new indices to be old types \(\alpha,\beta\) with rounded loss at least \(\epsilon_0\) on their pair.
Such a pair exists by the average and the monotonicity of rounding.
Begin with the preceding successful sample and replace these two indices.
Changing two indices costs at most \(4v B_0/N_a\) in each average, since only assignments hitting one of those indices are affected.
The total extra test error is at most \(4C_a/N_a<1/(4a)\).
The resulting loss is at least \(\epsilon_0/N_a^2\) by that one ordered pair.
Choose a single positive rational \(e\) smaller than these finitely many positive bounds and \(\epsilon_0/2\), decreasing the initial \(e\) if necessary.
This proves feasibility at every level.

<a id="realization"></a>
## From finite probabilities to independent entries

Suppose (3) is feasible at every level for the same \(e>0\).
Choose one profile at each level.
For a fixed level divide \(n\) sites into its types as evenly as possible.
For each unordered pair of distinct sites and each color, with the corresponding probability vector \((w_x)_x\) on the grid, use the following real entry independently.
For each \(x>0\) assign probability \(w_x/(2n x^2)\) to each of the values \(\pm x\).
With the remaining probability \(p_0\) use the two signs equally at magnitude
\[
                                \sqrt{w_0/(n p_0)} .
\]
This permits zero magnitude.
For sufficiently large \(n\) at this fixed level \(p_0\ge1/2\).
Reflect across the diagonal and use zero diagonal entries.
Every entry in the strict upper triangle is centered of second moment exactly \(1/n\).
In the squared-mass measure (4) the positive grid masses are unchanged, and the zero mass moves to an amplitude tending to zero, with coincident atoms added.
Thus the loss and each of the finitely many tree expressions tend to the prescribed values, since the functions for the cut weights are continuous at zero and the type proportions converge.
Identical site labels cost a vanishing fraction in each average.
Together with (5), this realizes the loss to within \(1/a\) and all the left sides in (3) by expected truncated pencil traces to within \(1/a\) for every sufficiently large \(n\) at level \(a\).

Choose strictly increasing deterministic starting sizes with these properties, also requiring the largest grid point to be at most \(n^{1/8}\), and use each level until the next starts.
Fill any initial sizes with independent symmetric signs of modulus \(1/\sqrt n\).
The loss has liminf at least \(e\), so for \(\eta^2<e/2\) the tail average above \(\eta\) has strictly positive liminf.
For each fixed test in the enumeration, the expected truncated trace has limsup at most the right side of (3) without \(1/a\).

<a id="signs"></a>
## Detecting inertia by polynomials

For every finite positive real-line measure \(\gamma\) with an exponential moment of positive order,
\[
       \sup_{f\in\mathbb Q[x]}\int p_f\,d\gamma
                            =\gamma((-\infty,0)).                      \tag{7}
\]
The polynomial density used here is the one-dimensional exponential moment case of [dJ03, arXiv v2, Theorem 2.3, p. 5](../audits/literature/dJ03/readme.md#unaudited-discovery-overview).
Indeed polynomial weighting by \(1+x^2\) retains a smaller exponential moment and bounds the even moment roots by \(O(r)\) at order \(2r\), giving the divergent Carleman sum unless concentrated at zero, which is immediate.
We give the special case directly.
If real polynomials were not dense in \(L^4((1+x^2)\gamma)\), separation and \(L^p\) duality would give a nonzero signed measure with density in \(L^{4/3}((1+x^2)\gamma)\) relative to this weighted measure, annihilating the polynomials.
By Hölder it has an exponential moment in total variation of some positive order.
Its Fourier transform is analytic in a strip about the real axis with all derivatives at zero vanishing, hence vanishes on the line.
Convolution with every centered Gaussian then vanishes by the Gaussian Fourier integral and Fubini.
Letting the Gaussian variance decrease to zero against continuous compactly supported tests forces the measure to be zero.
This proves density, and rational coefficients suffice by approximation of each polynomial using its finitely many integrable powers.

For \(0<\delta<1\) take the function equal to \((-x)^{-1/2}\) on \(x<-\delta\) and zero elsewhere.
It belongs to this weighted \(L^4\).
Approximate it there by rational polynomials \(f\).
Their squares converge in weighted \(L^2\), so \(1+xf^2\) converges in \(L^2(\gamma)\) to the indicator of \(x\ge-\delta\).
The integrals of \(p_f\) consequently approach \(\gamma((-\infty,-\delta))\).
Let \(\delta\downarrow0\) to get (7) by the pointwise upper bound.
It follows also that the infimum of the integrals of \(u_g\) gives the mass of the closed negative half-line.

<a id="limit"></a>
## Recovering the complete output law

The mean probabilities of \(P(W)\) in the constructed arrays are tight.
Indeed \(\mathbb E\operatorname{tr}_n W_j^2\le1\) for each input.
Dropping its singular values above \(L\) costs expected rank fraction at most \(1/L^2\), and telescoping each fixed word bounds the expected output rank fraction lost by \(C_P/L^2\).
The cut polynomial is bounded by a constant depending on \(P,L\).
This reasoning gives the same expected tightness for singular values of any fixed polynomial matrix, in particular \(V^{-1}\) of (1), using singular value interlacing for a rank change.

Let \(\nu\) be any subsequential weak limit of the mean output probabilities.
Fix rational \(t\), a sign \(o\) and integer cutoff \(K\).
Extract further so that the mean spectral probabilities of \(o\mathcal L_t(W^{[K]})\) have a weak limit \(\gamma\), possible by their second moments.
Use (5)–(6), the conclusion of the construction and convergence of polynomial integrals along this extraction.
Taking the supremum in \(f\) and infimum in \(g\) by (7), the latter on the compact free output law with the indicated shift and sign, gives
\[
        \gamma((-\infty,0))\le
          \frac{q+m\,\mu\{x:o(x-t)\le0\}}h+\frac d{K^2}.              \tag{8}
\]

A negative eigenvalue count at zero need not be continuous in the weak limit.
We give the required lower bound away from zero.
Fix \(0<\delta<1\), \(L\ge1\).
The negative spectral space at values \(<-\delta\) of the signed right side in (1) has dimension
\[
                      qn+mn\,\mu_n\{x:o(x-t)<-\delta\}.
\]
Intersect it with the right singular space of \(V^{-1}\) up to \(L\) and apply \(V^{-1}\).
On the resulting space the form of \(o\mathcal L_t(W)\) is at most \(-\delta/L^2\) times squared norm by (1).
The dimension loss divided by \(hn\) is bounded in expectation by a number \(\epsilon_L\to0\) by the tightness just proved.
The further change to \(W^{[K]}\) costs expected pencil rank fraction at most \(d/K^2\).
Take expectations and pass to the limit using the closed pencil half-line ending at \(-\delta/L^2\) and the open output half-line.
This gives
\[
      \frac{q+m\,\nu\{x:o(x-t)<-\delta\}}h
                      \le \gamma((-\infty,-\delta/L^2])+\epsilon_L+\frac d{K^2}.
\]
Use (8) on the right, let \(L\to\infty\), then \(K\to\infty\) and \(\delta\downarrow0\).
One gets
\[
                      \nu\{x:o(x-t)<0\}\le\mu\{x:o(x-t)\le0\}.
\]
This holds for both signs at every rational \(t\), as the bound no longer uses the extracted \(\gamma\).
Rationals approaching any real number from both sides identify the two distribution functions, with atoms allowed.
Thus \(\nu=\mu\), proving mean weak convergence.

For the empirical probabilities, changing an independent upper row group of one input changes it by rank at most two and \(P\) by bounded rank by telescoping.
The [row concentration argument](Yin_C_F0186_v4.md#row-concentration) applies to bounded compactly supported piecewise linear tests by Hermitian rank comparison.
Each coordinate change of a row group changes a normalized integral by at most the rank fraction times the variation of the test.
With \(dn\) groups this gives summable bounds at each fixed tolerance, and a countable determining class gives almost-sure weak convergence through all sizes in any coupling.
The [ordinary potential theorem](Yin_C_F0393_v1.md#statement) there assumes (L-off) in its array formulation, so we use only the deterministic [power estimate](Yin_C_F0393_v1.md#proof), the bounded-entry argument of the [sample estimate](Yin_C_F0393_v1.md#paths) and the [centered kernel](Yin_C_F0393_v1.md#kernel).
We verify the needed tail bound next.

<a id="modes"></a>
## Potentials in both directions

The starting sizes ensure all realized magnitudes are eventually at most \(n^{1/8}\), including the entries from the remaining probability.
The independent upper contributions \(2|W_{j,il}|^2/n\) to \(\operatorname{tr}_n W_j^2\) are then bounded by \(2n^{-3/4}\), have total expectation at most one and total variance at most \(2n^{-3/4}\).
Bernstein's inequality gives summable upper deviations by one, so these normalized squares are bounded almost surely in any coupling.
For \(k=\max(1,\deg P)\) the deterministic power estimate gives
\[
            \int |x|^{2/k}\,d\mu_n(x)
                     \le C_P\left(1+\sum_j\operatorname{tr}_n W_j^2\right).
\]
Indeed grouping singular values by the rank bound on the truncated words gives this inequality directly, also immediate for a constant.
Thus the positive log moment converges almost surely by uniform tail control and weak convergence.
Its moments of every fixed order \(b\ge1\) are uniformly bounded by Jensen, \((\log^+|x|)^b\le C_{b,k}(1+|x|^{2/k})\) and the bounded expected input squares.
The centered kernel therefore gives almost-sure and all finite positive moment convergence of the ordinary and centered norms on each disk, simultaneously in radii and finite exponents for the almost-sure statement by countable enlargement and Hölder.

In the opposite direction either potential convergence in local \(L^1\) in probability, centered or ordinary, gives convergence of every smooth compactly supported spectral test in probability by the distributional Laplacian.
The bounded tests then converge for the means, and the limit has mass one, so we have mean weak convergence.
This also follows directly from either of the weak modes in the statement.
The two directions prove the criterion in all stated classes, since the constructed witnesses even have vanishing diagonals.

## Current assessment

[Selected decision](#decision-systems-reviewed)

## Assessment history

### Decision systems-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T02:53 |
| status | open |
| reason | The finite tests compare signed inertia with truncated tree averages and supply an entry law at every sufficiently large size if one positive loss survives all levels. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Criterion](#statement) | Arbitrary fixed selfadjoint matrix polynomial, one chosen letter and equivalence in the stated modes. |
| argument | [Walk comparison](#argument) | Complex positions, noncentered cutoffs, tree counts and exponential moments for the affine pencil. |
| support | [Pencil](#pencil) | Polynomial congruence, negative inertia and trace normalization. |
| support | [Finite systems](#system) | Enumerated inequalities, grid and type bounds. |
| support | [Forward implication](#forward) | Necessity of all finite tests for a failed converse, including small levels. |
| support | [Realization](#realization) | Real symmetric witnesses at all sizes with exact upper variances. |
| support | [Sign approximation](#signs) | One-sided approximation at an atom and polynomial density. |
| support | [Output limit](#limit) | Weak convergence through signed half-lines without a continuity assumption at the cut. |
| support | [Potentials](#modes) | Ordinary and centered modes in either direction. |
| support | [Task](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Polynomial-specific off-diagonal necessity. |
| support | [Model](../tasks/Yin_T_F0013_v2.md#input-model) | Independence and normalized entries. |
| support | [Quadratics](Yin_C_F0537_v1.md#statement) | Comparison of scope with a direct coefficient test. |
| dependency | [Word chains](Yin_C_F0394_v1.md#planar) | Affine realization with unit triangular denominator. |
| dependency | [Diagonal removal](Yin_C_F0397_v2.md#weak) | Rank and norm comparison before Lindeberg. |
| dependency | [Row concentration](Yin_C_F0186_v4.md#row-concentration) | Independent groups and rank bounds. |
| dependency | [Power estimate](Yin_C_F0393_v1.md#proof) | Deterministic grouping of singular values. |
| dependency | [Sample estimates](Yin_C_F0393_v1.md#paths) | Bounded-entry concentration argument only, with the size bound proved here. |
| dependency | [Centered kernel](Yin_C_F0393_v1.md#kernel) | Bounded local kernels and scalar correction. |

### Decision systems-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T02:59 |
| status | proved |
| reason | The independent review verifies the full hierarchy, both sign tests at atoms, one common positive loss and realization across all sizes with the stated modes. The tree count includes equality at maximal edge number by direct proof, avoiding the preprint discrepancy in Definition 2.5 of Mal17. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Criterion](#statement) | Arbitrary fixed selfadjoint matrix polynomial, one chosen letter and equivalence in the stated modes. |
| argument | [Walk comparison](#argument) | Complex positions, noncentered cutoffs, tree counts and exponential moments for the affine pencil. |
| support | [Pencil](#pencil) | Polynomial congruence, negative inertia and trace normalization. |
| support | [Finite systems](#system) | Enumerated inequalities, grid and type bounds. |
| support | [Forward implication](#forward) | Necessity of all finite tests for a failed converse, including small levels. |
| support | [Realization](#realization) | Real symmetric witnesses at all sizes with exact upper variances. |
| support | [Sign approximation](#signs) | One-sided approximation at an atom and polynomial density. |
| support | [Output limit](#limit) | Weak convergence through signed half-lines without a continuity assumption at the cut. |
| support | [Potentials](#modes) | Ordinary and centered modes in either direction. |
| support | [Task](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Polynomial-specific off-diagonal necessity. |
| support | [Model](../tasks/Yin_T_F0013_v2.md#input-model) | Independence and normalized entries. |
| support | [Quadratics](Yin_C_F0537_v1.md#statement) | Comparison of scope with a direct coefficient test. |
| dependency | [Word chains](Yin_C_F0394_v1.md#planar) | Affine realization with unit triangular denominator. |
| dependency | [Diagonal removal](Yin_C_F0397_v2.md#weak) | Rank and norm comparison before Lindeberg. |
| dependency | [Row concentration](Yin_C_F0186_v4.md#row-concentration) | Independent groups and rank bounds. |
| dependency | [Power estimate](Yin_C_F0393_v1.md#proof) | Deterministic grouping of singular values. |
| dependency | [Sample estimates](Yin_C_F0393_v1.md#paths) | Bounded-entry concentration argument only, with the size bound proved here. |
| dependency | [Centered kernel](Yin_C_F0393_v1.md#kernel) | Bounded local kernels and scalar correction. |
| review | [Independent review](../audits/reviews/Yin_R_F0541_v1.md#finding) | Independent review of the finite systems for selfadjoint matrix polynomials, profile realization, signed counts and convergence modes. |
