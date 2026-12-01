---
author: Yin
---

# Physical resolvents and ordinary Hermitian pencil determinants at the fourth upper moment

<a id="statement"></a>
## Original fourth upper moments

Let \(H_N=A_0\otimes I_N+\sum_{j=1}^g A_j\otimes W_j\) have fixed Hermitian coefficients and the [original F0013 input laws](../tasks/Yin_T_F0013_v1.md#input-model).
Assume just \(\mathbb E|\xi_j|^4<\infty\) for the raw complex strict upper variables and \(\mathbb E|\zeta_j|^2<\infty\) for the raw real diagonals.
At each real \(E\) satisfying the [isolated invertible physical root conditions](Yin_C_F0374_v1.md#statement), there are deterministic \(\epsilon_N\downarrow0\) and a fixed \(K_E\) as follows.
Censor raw uppers and diagonals above \(\epsilon_N\sqrt N\) to zero.
For this model and for its diagonal-noise-free counterpart, with failure \(O_D(N^{-D})\) for every fixed \(D>0\),
\[
 \sup_{N^{-31/32}\le\eta\le2}\max_{i,j}
 \|((H_N^{\rm cens}-(E+i\eta)I)^{-1})_{ij}\|\le K_E .
\]
The two original models have the same bounds with failure tending to zero through all sizes and summable along dyadic sizes.

Under the [blockwise positive diagonal support difference](Yin_C_F0356_v8.md#statement), at each fixed real energy outside the finite coefficient-dependent set there, the ordinary normalized logarithm \((mN)^{-1}\log|\det(H_N-EI)|\) converges to the finite free logarithm in probability through all sizes and almost surely along the dyadics, under every coupling across dimensions.
Its full-sequence limsup then equals the free logarithm almost surely.
The same assertions hold at an exceptional energy if each block has the stated isolated invertible physical root.

<a id="argument"></a>
<a id="replacement"></a>
## Generating independent small-entry matrices and random edge sets

Write \(L=\log(N+3)\), \(q=L^3\), \(T=\sqrt N/q\).
For a fixed \(b>0\), \(N^2\Pr(|\xi|>b\sqrt N)\to0\) and
\(\sum_j 2^{2j}\Pr(|\xi|>b\,2^{j/2})<\infty\) by the fourth moment.
Indeed the first bound follows by the tail fourth moment, and the geometric sum inside the expectation for the second is \(O_b(|\xi|^4)\).
The same argument gives the bounds with \(N\) and \(2^j\) in place of their squares for the diagonal second moment.
Choose \(\epsilon_N\downarrow0\) sufficiently slowly by the [successive-threshold construction](Yin_C_F0374_v1.md#censor) over all colors and both kinds of coordinates, increasing it to at least \(L^{-1}\) if necessary.
Changing any coordinate at this higher cutoff costs \(o(1)\) through all dimensions and a summable dyadic error, charged once.

For every color and unordered strict upper edge independently, draw a base entry with the law of \(\xi\) conditional on \(|\xi|\le T\), and a flag with probability \(\rho=\Pr(|\xi|>T)\le C L^{12}/N^2\), independently of the entire base and diagonal sample.
Whenever a flag is present, replace its base entry by an independent draw from the conditional tail law, censored to zero above \(\epsilon_N\sqrt N\).
An empty tail needs no draw.
The resulting normalized reflected matrix has exactly the desired higher-cutoff law.
Carry out all draws with their original complex reflection and actual coefficient matrices.
Let \(G\) be the resolvent of the *base* matrix, including the higher-cutoff diagonals, or with zero diagonal noise for the second assertion.

The [base row estimates](Yin_C_F0374_v1.md#row) and [isolated-root bootstrap](Yin_C_F0374_v1.md#continuation) hold for this triangular base law with arbitrary polynomial failure.
Here its raw mean is at most \(\mathbb E|\xi|^4/[T^3(1-\rho)]\) because the full law is centered.
Its raw centered variance tends to one by finite variance and \(\rho\to0\).
The centered normalized coordinates are bounded by \(2/q\) and have variances at most \(2/N\) for all large sizes, which only changes constants in the Bernstein and decoupling estimates.
Restoring the mean costs the same \(O(q^2/(N\eta)+q^3/(N^{3/2}\eta))=o(1)\) as for the zero-censored base.
These bounds and the uniform \(O(\epsilon_N)\) normalized diagonals are all the inputs for the cited continuation.
In particular for all mesh heights with spacing at most \(N^{-4}\), down to \(\eta=N^{-31/32}\), all base physical blocks are bounded by a fixed \(K\).

<a id="sample"></a>
## Sampling the resolvent at the flagged endpoints

Let \(S\) be the set of physical sites incident to any flag, over all colors.
There are at most \(L^{14}\) flags with arbitrary polynomial confidence.
Indeed the sum of their independent Bernoulli means is \(O(L^{12})\), and \(\Pr(X\ge k)\le(e\,\mathbb EX/k)^k\) by the factorial moment bound.
For each fixed site the incident count has mean \(O(L^{12}/N)\).
The same bound with a fixed sufficiently large integer \(k_D\), then a union over all sites, bounds the maximum number of flags at a site by \(k_D\) except on an \(O_D(N^{-D})\) event.

Fix a good base sample, one such height and one block row \(i\).
The Ward identity and the bounded diagonal blocks imply \(\sum_j\|G_{ij}\|^2\le C/\eta\) by bounding each squared operator norm by its squared Hilbert--Schmidt norm and tracing the diagonal block of \(GG^*=(\operatorname{Im}G)/\eta\).
The identical column inequality uses \(G^*G=GG^*\).
Consequently the number of row entries of norm above \(L^{-16}\) is at most \(C L^{32}/\eta\).
The union over colors of all unordered edges touching this row's set of large entries has total flag mean at most
\[
  C N(L^{32}/\eta)L^{12}/N^2
       \le C L^{44}N^{-1/32}.
\]
This holds conditionally on the base, since the base matrix was sampled independently of every flag.
Each such flagged edge supplies at most two of those endpoints.
With \(k\) fixed sufficiently large depending on \(D\), the factorial moment estimate gives at most \(2k\) sampled large entries simultaneously in all block rows and columns over the \(O(N^4)\) mesh heights, with conditional failure \(O_D(N^{-D})\).
This also includes the physical diagonal block when its site is selected.
Every row restricted to \(S\) now has sum of block norms bounded by \(2kK+2L^{14}L^{-16}=O_D(1)\), and the column version holds as well.
Hence the block Schur test bounds \(\|G_{SS}\|=O_D(1)\), and all maps \(G_{iS}\) and \(G_{Sj}\) have norm \(O_D(1)\).

<a id="schur"></a>
## Restoring the flagged entries

Write the perturbation from the base as \(\iota_S V\iota_S^*\) using the isometric site inclusion.
Every changed, normalized edge has operator norm \(O_A(\epsilon_N+q^{-1})\) per color.
The maximum incident count bounds \(\|V\|\le C_A k_D(\epsilon_N+q^{-1})=o_D(1)\) by the block Schur test.
This estimate needs no independence between a replacement value and the resolvent after revealing the base and the flags.
At each grid height we therefore have \(\|G_{SS}V\|=o_D(1)\).
The exact resolvent identity, including singular \(V\), reads
\[
 G^{\rm cens}_{ij}=G_{ij}-G_{iS}V(I+G_{SS}V)^{-1}G_{Sj}.
\]
The correction is \(o_D(1)\) uniformly over all block pairs and heights there.
The resolvent norm interpolation error for the higher-cutoff matrix is at most \(N^{-4}N^{62/32}=o(1)\).
Increasing \(K\) by two gives a constant \(K_E\) independent of \(D\) for all sufficiently large \(N\) depending on \(D\).
The two original model comparisons follow from the higher-cutoff tails.

<a id="floor"></a>
## Original determinant under a positive diagonal support difference

Use the [algebraic finite-exception argument](Yin_C_F0356_v8.md#algebraic) separately on each common reducing block.
Under the higher cutoff the bounded diagonal support neighborhoods used for the augmented endpoint experiment are preserved, since \(\epsilon_N\sqrt N\to\infty\).
The flags are all on strict upper edges and remain independent of the endpoint labels.
For the higher-cutoff model the two arbitrary-polynomial local bounds just established supply exactly the full and diagonal-noise-free bounds in the [determinant proof](Yin_C_F0356_v8.md#floor).
In particular they may be divided by the central count probabilities there.
The [path-wide second-moment bound](Yin_C_F0356_v7.md#energy-leakage) is charged only once and still applies to these diagonals.
The conditional sampling and inertia comparison yield \(O_E(N^{-1/4})\) failure for the \(N^{-3}\) floor on the higher-cutoff model.
Only after that comparison pay the single original modification error, which tends to zero and is dyadically summable.
The [original centered clipped log theorem](Yin_C_F0186_v40.md#determinant) and the finite union over reducing blocks now give all the stated ordinary limits, including the original channel trace normalization.

## Current assessment
[Selected decision](#decision-fourth-moment-reviewed)

## Assessment history

### Decision fourth-moment-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-01T19:01 |
| status | open |
| reason | Independent conditional base entries and sparse endpoint sampling give a candidate fourth-moment proof for the local bound and the determinant comparison. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Original laws](#statement) | Fourth upper and second diagonal moments, isolated physical roots and the stated positive-support determinant class. |
| argument | [Conditional base](#argument) | Exact original edge distribution below the higher cutoff and a bounded base independent of the flags. |
| support | [Sampled blocks](#sample) | Row and column Ward bounds, sparse endpoint occupancies and uniform grid estimates. |
| support | [Restoration](#schur) | Resolvent identity for the actual matrix perturbation and return to the original law. |
| support | [Determinant comparison](#floor) | Path conditioning, original modification probabilities and both sequence limits. |

### Decision fourth-moment-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-01T19:03 |
| status | proved |
| reason | Sparse sampling of the independently generated bounded base resolvent controls the restored blocks under the original unweighted fourth moment. The positive-support determinant comparison then applies. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Original fourth-moment theorem](#statement) | Isolated roots, unweighted fourth upper and second diagonal moments, and the blockwise positive-support ordinary determinant limits. |
| argument | [Independent base and sampling](#argument) | Conditional base means and variances, random endpoint occupancies, resolvent restoration and the original probability costs. |
| review | [Independent whole-proof review](../audits/reviews/Yin_R_F0381_v2.md#fourth-moment-whole-proof) | Both local bounds, original-law transfer and the full determinant consequences at the stated energies. |
