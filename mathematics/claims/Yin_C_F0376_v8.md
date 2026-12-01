---
author: Yin
---

# Ordinary alternating-pencil logarithms at every fixed upper moment above two

<a id="statement"></a>
## Original real upper laws with any positive moment surplus

Fix \(g\) independent original real Wigner matrices \(W_{c,N}\) with within-color independent entries up to reflection, the usual \(N^{-1/2}\) scaling, centered raw strict upper laws of variance one and fixed centered real diagonal laws with finite second moments.
Assume only that for some fixed \(s>2\), all the raw upper laws have finite absolute moment of order \(s\).
Choose fixed real vectors \(a,v_1,\ldots,v_g\) with \(V=(v_1,\ldots,v_g)\) of rank three.
For \([v]_\times h=v\times h\) consider the original Hermitian alternating pencil
\[
  H_N=i[a]_\times\otimes I_N+i\sum_{c=1}^g [v_c]_\times\otimes W_{c,N}
\]
at the prescribed energy zero.
The three effective coordinates of one edge may share every original color.
Set \(U_N=(3N)^{-1}\log|\det H_N|\).
Let \(u\) be the finite [normalized free log in terms of \(VV^\mathsf T\) and \(a\)](Yin_C_F0376_v5.md#statement).
The candidate ordinary conclusions are \(U_N\to u\) in probability as \(N\to\infty\) through all even sizes, convergence to \(u\) almost surely along \(N=2^j\) under every coupling across dimensions, and \(\limsup_N U_N=u\) almost surely under each such coupling.
At odd physical sizes \(U_N=-\infty\) identically.
The results transfer to a common scalar translation of the pencil and its tested center.
The [previous \(s>10/3\) comparison](Yin_C_F0376_v7.md#statement) used a polynomial number of terminal sites; the present preliminary trims reduce that number to a polylogarithm.

<a id="argument"></a>
## Original prefix experiments and coarse physical counts

For the [full-rank real alternating model with drift](Yin_C_F0376_v5.md#statement), suppose the raw real upper laws have a common finite moment \(s>2\), with the original second diagonal moments.
Choose fixed \(0<\delta<\lambda<1\) such that \(\delta>\max(0,(4-s)/2)\), reducing to some \(2<s<4\) if necessary.
Use \(a=C_0 N^{-1+\delta}\), \(b=\lceil N^\lambda\rceil\), \(H=\lceil\log^2(N+3)\rceil\), \(n=N-4H\) and \(n_0=n-b\).
The old blocks are deterministic prefixes of size \(M\in[n_0,N]\), all normalized at \(N\).
The [coarse physical bound](Yin_C_F0374_v4.md#statement) allows the \(o(1)\) native drift shift and yields a true low-space site mass \(O(a)\) and count \(O(Nt)\) on \(a\le t\le1\).
Take the low base cutoff of its proof in common raw units \(T=\sqrt{n_0}/\log^5(N+3)\), comparable to every native value with ratio tending to one.
The row mean, variance, maximal size, flag density and all strict exponents in that proof still hold uniformly; use its full independent conditional base and the genuine original tail draws on a single auxiliary array for this target.
Pay for the original diagonal restoration once, choosing the slow cutoff with a factor-two reserve, and union the arbitrary polynomial local failures over at most \(N\) prefixes.

<a id="tail-energy"></a>
## Large-entry energy on the true low subspace

For each prefix at height \(a\), let \(S\) be that prefix's flagged site set, \(\Delta=E V E^*\) the actual Hermitian replacement from the bounded conditional base on those sites and \(R=E^* G^0 E\) the base resolvent compressed to them.
Here \(E\) is the isometric site inclusion.
The [two-sided restriction proof](Yin_C_F0374_v4.md#sampled) gives \(\|R\|\le C\) and \(\Im R\ge cI\) on the same good base and flag samples, with constants uniform over the chosen prefixes.
For an empty \(S\) the following correction vanishes.
The exact true compressed resolvent is \(Q=(R^{-1}+V)^{-1}\), by the resolvent identity (multiply on the left by \(I+RV\)).
One has \(\|R^{-1}\|\le1/c\) and \(-\Im R^{-1}=R^{-*}(\Im R)R^{-1}\ge c\|R\|^{-2}I\), so \(\|Q\|\le C^2/c\) since \(V\) is Hermitian.
Expanding \(V=Q^{-1}-R^{-1}\) on both sides gives
\[
 V Q V=V-R^{-1}+R^{-1}Q R^{-1}.
\]
Taking imaginary parts, the first term disappears, and the other terms are bounded in norm independently of all tail amplitudes.
This yields \(\|V(\Im Q)V\|\le C'\).
The true low projection \(P=\mathbf1_{[-a,a]}(iK)\) satisfies \(P\le2a\Im G\) for the corresponding true full resolvent \(G\).
Consequently \(\|\Delta P\|^2=\|\Delta P\Delta\|\le 2a\|V(\Im Q)V\|\le C a\), with no lower bound on \(s-2\) beyond positivity in the required coarse local theorem.
The same reasoning applies to the actual scaled prefix by multiplying the native height by the deterministic scale factor.
This uniform estimate on the whole low space is stronger than summing the pointwise mass bounds over all flagged sites.

<a id="transverse"></a>
## Pure-channel comparison on all the actual small vectors

To transfer pure-channel transversality, subtract the actual marked entries from the true matrix.
Compared to the independently sampled base, their net replacement differs only by the base entries at flagged edges, each normalized size \(O(\log^{-5}N)\).
The maximum incident flag degree is bounded by a fixed constant with arbitrary polynomial failure, because its mean is \(O(N^{-1+\gamma_0}\log^{5s}N)\), \(\gamma_0=(4-s)/2<1\).
The matrix of these flagged base-edge values has operator norm \(o(1)\) by the block Schur test; the deterministic raw tail mean produces \(O(\sqrt N T^{1-s})=o(1)\).
The fixed-\(R\) norm and spectral gap, and small middle in the [independent-copy comparison](Yin_C_F0376_v6.md#core-gap), only require fixed bounded cores and finite variance for the middle; its bounded upper cutoff times the square root of the trace moment order still tends to zero.
Thus any true \(a\)-low unit vector has small residual in the bounded fixed core, uniformly for the \(g\) original colors and the scalar drift, by the \(\|\Delta P\|\) bound and the fixed small middle norm.
The fixed-core channel gap and bounded norm give the original uniform transverse covariance for this true low space.
Its \(O_R(1/M)\) per-prefix failure sums to \(O_R(b/N+H/N)=o(1)\), dyadically summable.
The whole true matrix and all prefixes have the coarse polynomial guard \(O(N^2)\) outside \(O(N^{-3})\) by Frobenius Markov on the full array.
The bounded unmarked part has \(cN\) cross singular values above \(c\) for any balanced split by the [bounded-box edge count](Yin_C_F0376_v6.md#cross).
Marked entries change rank by \(O(N^\gamma)=o(N)\) for any \(\gamma_0<\gamma<1\), so the true cross block retains this count.
Auxiliary comparisons only establish actual old-block properties; those properties and previously revealed columns are all that the subsequent original-site tests condition on.

<a id="trim"></a>
## Two principal trims from growing-dimensional physical projections

To reduce the number of untested bottom values at the terminal prefix \(n\), establish both
\[
 (3N)^{-1}\log p_{3n-j}(K_n)\longrightarrow u_{\rm white}
       \quad(j=H,\,2H)
\]
in probability and almost surely along the dyadics, where \(p_r\) is the product of the \(r\) largest singular values and \(K_n\) is the whitened real alternating prefix.
For each such \(j\), start at \(n_0\) with deficit \(3b+j\) from full rank.
By the coarse count, \(O(N^\delta)=o(b)\) values there are below \(a\).
The smallest retained value is therefore at least \(a\) on the guards.
For the retained log below a fixed clip \(d\) apply \(\int_a^d CNt\,dt/t=O(Nd)\).
For the clipped log itself, pad the \(n_0\)-prefix by zeros and compare to the full weak singular law: the rank difference and omitted factors cost \(O_d((b+H)\log N/N)=o(1)\) on the polynomial guard.
Taking the fixed-clip limit then \(d\downarrow0\) initializes the required lower bound at \(n_0\).
The same fixed clipping gives the final upper bound for both retained endpoints.

One new physical site moves the current deficit \(j'\ge H\) down by three, by gaining six singular factors while the ambient dimension increases by three.
More precisely let \(r=3M-j'\).
If fewer than \(j'/2\) old values are at most \(a\), old compression alone gives \(p_{r+6}(K_{M+1})\ge a^6p_r(K_M)\) for \(j'\ge12\).
Otherwise at least \(\lfloor j'/4\rfloor\) low real directions survive in each complement after removing the first \(r+3\) left and the first \(r\) right singular vectors of one measurably chosen real SVD.
For each real unit new channel \(e\), the adjoint of the raw column map to this surviving subspace sends a unit old test vector \(v\) to the concatenated original-color coefficients \(W^\mathsf T(e\times v_i)\) at each old site.
Its squared norm equals \(\sum_i\|e\times v_i\|^2\ge c\) uniformly on the low subspace; the row map differs by sign and uses the same true fresh column.
Min--max therefore gives at least \(\lfloor j'/4\rfloor\) singular values at least \(c'\) for either projected raw map, separately.
The [finite-variance projected-row bound](Yin_C_F0186_v41.md#flattening) for the independent fixed-color coordinates (equivalently the [weighted projection argument](Yin_C_F0187_v10.md#finite-variance-projected-row)) gives norm at least \(c''\sqrt{j'/N}\) on each normalized observation at fixed \(e\), outside \(C e^{-c j'}\) conditional failure.
Indeed its orthogonal projection on the input right singular space of that rank has this unnormalized square-root spread; the lower map singular values and \(N^{-1/2}\) provide the displayed normalization.
The fresh raw \(gM\)-vector norm exceeds \(N^2\) with conditional probability \(O(N^{-3})\) by the second moment.
On its complement the normalized projected block has operator norm \(O(N^{3/2})\); a mesh of the fixed two-dimensional real sphere at spacing \(N^{-4}\) preserves the floor, up to a constant.
Both left and right floors follow by a single union bound without assuming their independence.
Apply the [paired border product inequality](Yin_C_F0366_v1.md#statement) with \(a=b=3\) there, using its projections at the stated indices, to gain six retained values at cost \(N^{-C}\) on this same actual matrix, irrespective of the new diagonal.
The per-step failure is \(N^C e^{-cH}+O(N^{-3})\), summable after the \(b\le N\) sequential tests even along the dyadics.
After \(b\) additions the deficit is \(j\) and the total logarithmic cost is \(O(b\log N)=o(N)\).
This proves both retained lower bounds and positivity on the successful paths.
If \(t_1\le\cdots\le t_{3n}\) are the terminal old singular values and \(t_{2H+1}<1\), then
\[
 H\log^-t_{2H+1}\le\log p_{3n-2H}(K_n)-\log p_{3n-H}(K_n).
\]
For \(t_{2H+1}\ge1\) the loss is zero.
Thus the adjacent negative factor times \(H/N\) tends to zero in both probability modes; positivity on high-probability, eventually dyadic paths makes the subtraction above finite where required.

<a id="return"></a>
## The terminal gaps and the ordinary logarithm

Now return to the [actual terminal gap and physical remainders](Yin_C_F0376_v2.md#gap) with \(H=\lceil\log^2 N\rceil\) in place of its original power of \(N\).
Uniform two- or three-vector frame bounds only cost an inverse polynomial per site since \(\delta<1\) is fixed: choose \(0<\alpha<(1-\delta)/2\) and smooth at \(N^{-\alpha}\).
The [truncated individual summand estimate](Yin_C_F0376_v7.md#frames) costs \(N^{-(s-2)(1-\delta)/2+o(1)}\); the sphere-net cost is \(N^{-\alpha+o(1)}\), both summable after the \(O(H)\) terminal steps.
Every initial bottom vector at a positive gap remains within the \(a\)-low space since \(t_r\le N^{-AH}O(N^2)\ll a\).
The gap product now uses the adjacent estimate just proved instead of a deterministic polynomial floor for \(t_{2H+1}\).

Choose \(0<\nu<1-\delta\) to retain \(N^\nu\) disjoint coefficients throughout the terminal even and odd transitions.
Deleting \(O(N^\nu)\) sites costs \(O(N^\nu a)=o(1)\) in squared low-vector mass and \(o(N)\) in cross rank.
The inverse commutator through \(K+uu^\mathsf T\), or \(K\) in even size, loses at most \(C N^4\) on the polynomial norm guard, so the tested inverse cross block still has \(cN\) singular values at least \(cN^{-4}\).
If all raw formal cubic coefficients were smaller than \(N^{-10}\), the anchor construction would approximate this block by rank \(54\) within \(O(N^{5/2-10})\); if all quadratic coefficients were smaller than \(N^{-8}\), it would have norm \(O(N^{1-8})\).
Both contradict that cross count, so these lower thresholds suffice.
The [original overlapping-color substitutions](Yin_C_F0376_v5.md#mixing) incur only a fixed factor.
Normalize by \(N^{-3/2}\) or \(N^{-1}\), respectively, and use, for example, \(N^{-13}\) per Pfaffian-ratio threshold for the two-copy interval test; its \(N^{-\nu/2+o(1)}\) failure remains dyadically summable after \(O(H)\) steps.
Even for the larger true norms all gap and border product penalties are \(O(H^3\log N)=o(N)\), since the comparison uses only one old inverse and the new coefficients and norms remain polynomial.
Both the original-coupling dyadic and even marginal lower limits now follow, and the unrestricted almost-sure limsup has the same value by the fixed-clip upper bound.
This method requires some fixed \(s>2\) for its polynomial sparse flag density and coarse physical scale.
It does not cover every finite-variance law or establish a polynomial floor for an individual eigenvalue.

To spell out the limiting argument, the two trimmed lower log estimates and the adjacent estimate hold in probability at all even target sizes and almost surely along the dyadics, including the comparison to the full weak law by rank in the common normalization.
The terminal failure bounds, including the slow original-diagonal exception, are summable on the dyadics; \(H^3\log N/N\to0\).
Thus the lower half of the claimed ordinary-log limit follows in these two modes.
At all sizes the original fixed lower clips and positive-log convergence under each coupling give the unrestricted almost-sure upper limsup upon sending a countable sequence of clips to zero.
The constant congruence of the [coefficient identity](Yin_C_F0376_v5.md#white) adds the stated \((\log\det(VV^\mathsf T))/6\) to the whitened free log and to the finite original logarithms, including the value \(-\infty\).
No independence across sizes or untruncated pointwise expectation is used.

## Current assessment
[Selected decision](#decision-all-surplus-reviewed)

## Assessment history

### Decision all-surplus-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-01T19:46 |
| status | open |
| reason | The true compressed resolvent controls arbitrary replacement amplitudes on low vectors, and two longer physical principal trims leave a polylogarithmic terminal comparison for every fixed surplus upper moment. Independent proof review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [All fixed upper moments above two](#statement) | Full-rank original overlapping real colors, arbitrary real alternating drift, the actual free target, even marginal convergence, dyadic almost-sure convergence and full limsup. |
| argument | [Original low-subspace estimates](#argument) | One common upper sampling threshold and one original diagonal cutoff charge for all prefix sizes at the selected coarse height. |
| support | [True tail energy](#tail-energy) | Exact compressed resolvent and uniform norm of the marked perturbation applied to the true low subspace. |
| support | [Transversality](#transverse) | Independent conditional base, actual marked range, bounded middle comparison, fixed-core gap and macroscopic true cross count. |
| support | [Both principal trims](#trim) | Original projected row and column, growing low dimensions, true shared physical site, end product and adjacent factor. |
| support | [Ordinary terminal product](#return) | All gap remainders with a polylogarithmic deficit, scaled disjoint coefficients, both probability modes and true finite normalization. |
| dependency | [Coarse positive-bulk resolvent](Yin_C_F0374_v4.md#statement) | Any fixed surplus upper moment, moving deterministic prefix drift, true weighted resolvent recovery and probability budget. |
| dependency | [Finite-variance projected-row estimate](Yin_C_F0186_v41.md#flattening) | Orthogonal projection under the independent original real coordinate laws with rank-dependent exponential failure. |
| dependency | [Paired product inequality](Yin_C_F0366_v1.md#statement) | Gain six retained singular factors for a genuine three-channel physical border, even when both sides use the same draw. |
| dependency | [Terminal changing dimensions](Yin_C_F0376_v7.md#matching) | Cross rank, original-coordinate matching and closing the physical old product with a different deficit and thresholds. |

### Decision all-surplus-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-01T19:51 |
| status | proved |
| reason | The resolvent controls the energy of the original unbounded edges on the true low subspace. Preliminary principal products reduce the subsequent alternating comparison to logarithmically many small directions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Every fixed upper moment above two](#statement) | All full-rank real alternating coefficient spaces with overlapping original colors, arbitrary real alternating drift and the stated parity and coupling consequences. |
| argument | [True physical prefixes](#argument) | Unbounded tail energy, channel transversality, two initial product trims and original terminal restoration. |
| review | [Independent whole-proof review](../audits/reviews/Yin_R_F0382_v8.md#all-surplus-whole-proof) | All fixed positive moment surpluses, full true-size normalization, both gap trims, original fresh tests and ordinary determinant limits. |
