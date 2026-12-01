---
author: Yin
---

# Brown convergence for the commutator cubic under real finite-variance Wigner laws

<a id="statement"></a>
## Inputs, ordinary logarithms and terminal series

For each \(N\) let \(X_N,Y_N\) be independent real symmetric Wigner matrices.
For each color separately, the strict upper coordinates are iid copies of a fixed centered real law of variance one divided by \(\sqrt N\), and the diagonals are iid copies of a fixed centered real law with finite second moment divided by \(\sqrt N\).
Within each matrix the diagonal and strict upper families are independent.
The four laws may differ and the coupling across dimensions is arbitrary.
Write \(P_N=[X_N,Y_N]X_N\), \(p=[s_1,s_2]s_1\) for two free standard semicirculars, and \(u(w)=\tau\log|p-w|\).
Let \(h_q=\lceil\log(q+3)\log\log(q+3)\rceil\).
Under each such coupling, almost surely,
\[
 N^{-1}\log|\det(P_N-wI)|\longrightarrow u(w)
 \quad\text{in local planar }L^1,\qquad
 \mu_{P_N}\Longrightarrow\mu_p^{\rm Br}.
\]
The weak convergence holds on one event for all bounded continuous real test functions.
With \(s_1(w)\le\cdots\le s_N(w)\) the singular values of \(P_N-wI\), for each \(R,\varepsilon>0\),
\[
 \sum_{N>h_N}\Pr\left\{N^{-1}\int_{|w|\le R}
     \sum_{a=1}^{h_N}\log^-s_a(w)\,dA(w)>\varepsilon\right\}<\infty .
\]

There is also a principal-trim conclusion.
For any prescribed deterministic principal sets of size \(q=N-o(N)\), first restrict the inputs to those sets, retaining \(N^{-1/2}\) normalization, and then evaluate the cubic.
Let \(s_1^{(q)}(w)\le\cdots\le s_q^{(q)}(w)\) be the singular values of this cubic minus \(wI\), and \(b_j^{(q)}=N^{-1}\sum_{a>j}\log s_a^{(q)}\).
For \(j=h_q,2h_q\) the functions \(b_j^{(q)}\to u\) almost surely in local planar \(L^1\), and \((h_q/N)\log^-s_{2h_q+1}^{(q)}\to0\) in the same sense.
For each fixed deterministic \(w_N\to w\) with \({\rm Re}\,w\ne0\), \(b_j^{(q)}(w_N)\to u(w)\) almost surely for those two \(j\).

The [zero-diagonal fair sign proof](Yin_C_F0362_v5.md#commutator-exterior) gives the exterior, inverse, determinant and residue identities used below.
Here the concentration statements are for the unmodified original laws.
The result addresses [F0012](../tasks/Yin_T_F0012_v3.md#contract) for this polynomial under its real symmetric input assumptions.

<a id="argument"></a>
## Real color laws and the two filtrations

Take independent real symmetric Wigner colors with fixed centered strict upper laws of variance one and independent fixed centered real diagonal laws with finite second moments, all divided by \(\sqrt N\).
Each color can have its own upper and diagonal laws.
This includes fair upper signs with arbitrary such diagonals.
In the principal-trim iteration the current diagonal pair lies in the arbitrary new corner of the paired-volume estimate.
The first deletion filtration uses \(X_0,Y_0\) and successively the cross columns of \(V=Y_{JI}\).
The restoration filtration reveals the whole of \(Y\) and the two principal blocks of \(X\) first, so all diagonals are known before \(X_{Ji}\) is drawn.
Every panel consists of strict upper edges.

<a id="trims"></a>
## The two principal trims with a polynomial norm guard

In the [sign trim argument](Yin_C_F0367_v2.md#argument) replace the deterministic norm bound by \(\Pr\{\max(\|X_N\|,\|Y_N\|)>N^2\}=O(N^{-3})\), since each expected squared Hilbert--Schmidt norm is \(O(N)\).
All principal restrictions satisfy the same norm bound on the complementary event.
Test a step conditional on its actual old blocks satisfying \(K\le N^2\), and add the probability of a failed full guard separately.
Choose \(\eta=N^{-12}\); then \(\eta\le cK^{-5}\) and the selected-direction floor in each low singular space is at least \(cN^{-4}\) on compact sets with \({\rm Re}(z^3)\ne0\).
For the stacked independent new raw strict upper columns \(g\), \(\Pr\{\|g\|>N^2\mid\text{old}\}=O(N^{-3})\) by their second moments.
The [weighted finite-variance projection estimate](Yin_C_F0186_v41.md#flattening) applies to their complex input projection with its two real variance-one color laws; take bounded-core constants valid for both laws.
Outside \(Ce^{-cd}\) a fixed auxiliary direction has projected normalized norm at least \(cN^{-4}\sqrt{d/N}\).
On the current raw norm guard the normalized map is \(O(N^{3/2})\)-Lipschitz in the auxiliary direction, so a net of mesh \(N^{-8}\) suffices for both three-dimensional unit spheres.
The six-value gain holds with polynomial cost and conditional failure \(N^{O(1)}e^{-cd}+O(N^{-3})\), where the last error is charged once per step outside the net.
The \(O(N/\log^3 N)\) steps still have summable total failure.
To obtain both retained limits initialize at \(l=q-m\) with \(m=\lfloor q/\log^3(q+3)\rfloor\) and deficit \(2m+j\).
At each physical step the retained index gains six and total dimension gains four by the [paired-volume estimate](Yin_C_F0366_v1.md#statement), including when few singular values are below the threshold and compression alone suffices.
Thus the final deficit is \(j\) and the accumulated log cost is \(O(m\log N)=o(N)\).
The initial pencil \(zI-T(sx,sy)\), \(s=\sqrt{l/N}\to1,\ z^3=w\), has pivot \(zI\) on the auxiliary diagonal and scalar complement \(z^{-2}(w-s^3[x,y]x)\), hence is full locally on compact sets with \({\rm Re}\,w\ne0\).
The [finite-variance compact-family initialization](Yin_C_F0367_v1.md#trim) and its cited finite cutoff, row concentration and free count estimates apply to the prescribed minors under these original laws exactly at this deterministic scale.
At a sufficiently small inverse-polynomial cutoff the count below it is \(o(l/\log^3 N)\) outside summable failures, the clipped potential has the free limit, and the polynomial norm guard bounds the cost of the other removed \(O(m)\) logs in the initial lower bound by \(O(m\log N)\).
At the endpoint the usual fixed clip supplies the matching upper bound by letting the clip decrease to zero.
The sign proof's triangular Schur transformations have polynomial norms and inverses on the present norm guard, preserving the full determinant scaling \(z^q\) and costing \(O(j\log N)\) on discarded singular factors.
These estimates apply to each prescribed converging node sequence off the imaginary \(w\)-axis, for the scalar limits asserted above.
For planar convergence use the [positive-log tail control](Yin_C_F0186_v4.md#positive-tail) for the full input colors.
Their compressions interlace in singular values, and truncating both restricted inputs at magnitude \(L\ge1\) and telescoping the cubic bounds the singular count above \(C_R L^3\) by a constant times the sum of input counts above \(L\), uniformly on \(|w|\le R\).
Integration in \(\log L\) bounds the normalized sum of positive log singular values on disks, while the monic scalar determinant still supplies the uniform disk-integral bound on the negative part of the retained logarithm.
As the translated negative logarithmic kernel has uniformly bounded \(L^2\) norm on disks, these envelopes give uniform integrability.
Fubini for the fixed-node assertions outside the imaginary axis and uniform integrability give local planar \(L^1\) convergence of both trims under each coupling.
In particular \(h_q\log^-s^{(q)}_{2h_q+1}\) is at most \(N(b_{2h_q}^{(q)}-b_{h_q}^{(q)})\) plus the \(h_q\) positive logs at indices \(h_q+1,\ldots,2h_q\).
The latter cost at most \(O(h_q\log N)\) on the polynomial guard, which proves the adjacent estimate.

<a id="flags"></a>
## Initial first-channel deletions under finite second moments

Put \(k=2\lfloor\log^3(N+3)/2\rfloor,\ n=N-k\), and take any prescribed \(k\) sites \(I\) with complement \(J\).
The [two-channel exterior](Yin_C_F0362_v5.md#commutator-exterior) uses \(C=[X,Y]\) and \(K_w=\left(\begin{smallmatrix}C&-wI\\I&-X\end{smallmatrix}\right)\), with \(|\det K_w|=|\det(CX-w)|\).
On \(J=I^c\) the excess in \(C_{JJ}\) beyond \(C_0=[X_0,Y_0]\) is \(UV^{\mathsf T}-VU^{\mathsf T}\), where \(U=X_{JI}\).
Hence deleting one first-channel direction per column of \(V\) cancels both terms exactly, leaving the very same compression of \(K_0=\left(\begin{smallmatrix}C_0&-wI\\I&-X_0\end{smallmatrix}\right)\) as the start of the restoration.
Its two retained logarithms and adjacent loss follow from those of \(C_0X_0-wI\) by determinant-one shears onto a direct sum with \(I\) and polynomially bounded omitted-factor comparisons.
For the [initial flags](Yin_C_F0362_v5.md#cubic-initial-flags), the same full norm guard gives \(\|K_0\|\le N^5,\ \|X_0[X_0,Y_0]\|\le N^7\).
The residual estimates and first-channel polynomial lower bounds fit \(D_0=12,\ B=1000,\ A=10(B+2)\).
The [fixed-degree sparse-vector estimate](Yin_C_F0186_v42.md#word-spread) was proved under real finite second moments with the same nonzero highest word in the separated-node polynomial.
The [disjoint-basis Fourier estimate](Yin_C_F0351_v6.md#border-tests) only needs a fixed nonconstant real raw law for that column.
Indeed the right and left first physical components satisfy the old scalar equation for \(X_0C_0\) at \(w\) and \(-\bar w\), respectively, with polynomially amplified residual, and have norm at least \(N^{-5}\) for the bottom frame below the selected \(N^{-Ah_n}\) gap.
Interpolation on \(d\le D_0\) nodes and their conjugates, followed by deleting \(O(n/\log\log N)\) physical coordinates, yields disjoint bases by the stated sparse estimate for the nonzero word \((x^2y)^{2d}\).
The Fourier bound applies to each new raw \(Y\)-column in the flag.
The two frame orientations may use the same vector, with the majority side tested at each assigned stage.
The resulting joint initial failure bound is \(C(4h_n)^{12}(n/\log K_*)^{-3}+O(N^{-J})\) before the raw norm exceptions, where \(K_*=C_J\log^3(N+2)\) and \(J>4\).
The complement-wedge and adjacent-gap argument of the initial flag applies at every selected gap parity and gives the lower bound (2) of the sign proof with the current \(K_0\).
The probability that any of the \(k\) raw columns has norm greater than \(N^2\) is \(O(kN^{-3})\), added separately from the several-node stage assignment bound.
The rectangular floor for \(V\) is the [second-moment cross-block bound](Yin_C_F0351_v8.md#cross-block).
In a later deletion the cofactor denominator is at most \(N^4\) on the current raw norm guard, so threshold \(N^{-7}\) still forces a bounded raw numerator.

<a id="panels"></a>
## Corner transfer and conditional panel estimates

The [two-channel identity and three-direction detector](Yin_C_F0362_v5.md#one-color-cubic-detector) are algebraic for real symmetric old blocks and pole tests.
The [two-moment physical-corner argument](Yin_C_F0351_v8.md#ratios) clarifies the use of its fourth-moment predecessor: bounded raw truncations with deterministic coordinate projections, rank concentration, regularization of the old inverse and telescoping fixed outer words only use two moments at this interface.
Here the kernel uses the denominator \(C_0X_0-w\) or its transpose, with the same nonzero free denominators, distinct coordinate corners and joint detector as in the sign proof.
The [two-panel output and Fourier estimate](Yin_C_F0351_v6.md#border-tests) truncates an actual difference of two independent copies to a bounded symmetric core with positive variance, paying the small fraction of exceptional coordinates in the output-spread estimate.
The Fourier step uses positive mass of an independent difference away from zero, available for every fixed nonconstant real law, including unequal-weight two-point laws.
It applies to the \(Y\)-law in the deletion and to the possibly different \(X\)-law in the restoration.
The actual conditional product of the two or six panels follows from independence of distinct strict upper coordinates before imposing any norm guard on the fresh column.
For restorations the normal and rectangular guards are already measurable in \(Y\); the raw \(X\)-column appears with the exact factor \(N^{-3}\) in degree six independent of its realized norm.
The [product-panel and joint-quotient argument](Yin_C_F0363_v4.md#polarization) therefore retains exponents \(d/8\) and \(d/128\), respectively.

<a id="area"></a>
## Summable bad-area probabilities and ordinary logarithms

For the two filtrations take the same 256 nodes and add \(O(kN^{-3})+O(N^{-3})\) guard failures separately from the joint chronological product and its assignment count.
At each assigned regular transition the conditional bound for the fixed set of assigned nodes holds for every admissible past.
The product of these bounds for each assignment gives at most \(Ck^{256}n^{-2}\) after summing over assignments, apart from exponentially small old-block errors and the separately charged norm and rectangular exceptions.
The real, imaginary and opposite-node coincidences excluded in using the detector and joint bases still form null sets at their relevant parameter dimensions.
The same compact-patch tuple integration as in the [terminal proof](Yin_C_F0362_v5.md#cubic-terminal-tests) yields a summable probability for every fixed positive bad-area deviation.
Consequently the unnormalized lower bound (3) there holds for the present original laws outside the resulting bad sets with the same \(O((h_n^3+k)\log N)\) log cost.
At each disk the upper retained log and the \(O(h_N\log N/N)\) cost of its omitted positive factors control the upper error.
The old \(K_0\) retained log and adjacent loss control the lower error away from the bad sets, while the monic ordinary and Brown potentials have a uniformly bounded disk \(L^2\) negative part by the translated logarithmic-kernel estimate.
Cauchy--Schwarz controls their contribution on bad sets with vanishing area under each coupling.
This proves the local planar \(L^1\) limit, and its distributional Laplacian gives the weak Brown limit.
The bottom-\(h_N\) negative-log contribution is the difference of the full-size retained and ordinary potentials up to an integrated \(O(h_N\log N/N)\) term from omitted positive logs.
Its fixed positive deviations must be marginally summable, since otherwise the independent coupling across dimensions contradicts the preceding almost-sure limit by the second Borel--Cantelli lemma.
The real hypothesis is used in transpose symmetry, the one-real-column panel representation and the real distinct-coordinate small-ball estimates.

## Current assessment
[Selected decision](#decision-real-commutator-reviewed)

## Assessment history

### Decision real-commutator-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-01T18:01 |
| status | open |
| reason | The original-law norm, projection, flag and six-panel estimates give a complete candidate extension of the commutator-cubic proof to real colors with finite second moments and arbitrary admissible diagonal laws. Independent inspection of this extension is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Real-input commutator cubic](#statement) | Two original real finite-variance colors, under every coupling, including ordinary disk potentials, Brown measures, marginal bottom-log series and principal trims. |
| argument | [Real-law proof](#argument) | Exact two filtrations, determinant and projected-volume steps, all law substitutions and final limits. |
| support | [Principal trims](#trims) | Conditional norm failures, two three-dimensional projected volumes, initialization and local planar transfer. |
| support | [Initial deletions](#flags) | Original raw columns, sparse first-channel tests, rectangular bounds and unit-to-raw comparisons. |
| support | [Conditional panels](#panels) | Free and finite physical corners, bounded-core and general real Fourier tests, and product law before the fresh draw. |
| support | [Integrated lower bound](#area) | Chronological charged exceptions, compact tuple patches, positive-area deviations and every-coupling passage. |
| support | [Deterministic three-direction identity](Yin_C_F0362_v5.md#one-color-cubic-detector) | Two matrix evaluations and a node-supported invertible detector on the actual one-color kernel array. |
| support | [Two-moment truncation interfaces](Yin_C_F0351_v8.md#ratios) | Resolution of the lower moment requirement for physical corners and fresh original-law tests. |

### Decision real-commutator-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-01T18:09 |
| status | proved |
| reason | The original-law projected columns, exposure of all diagonals, and finite-variance terminal tests extend the commutator-cubic Brown limit to two independent real Wigner inputs under every cross-size coupling. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Real finite-variance commutator cubic](#statement) | Independent real symmetric Wigner colors with fixed variance-one upper laws and arbitrary admissible diagonal laws, local planar logarithms, weak Brown convergence and the bottom-log deviation series. |
| argument | [Principal trims and terminal comparison](#argument) | Norm events, two fresh-column filtrations, compact tuples, physical corner estimates and summability. |
| dependency | [Exact cubic exterior and residue](Yin_C_F0362_v5.md#one-color-cubic-detector) | Algebraic detector and all physical occurrences of the freshly exposed color. |
| dependency | [Finite-variance terminal inputs](Yin_C_F0351_v8.md#ratios) | The physical corner and real Fourier estimates under fixed second-moment laws. |
| review | [Independent real-law whole-proof finding](../audits/reviews/Yin_R_F0370_v6.md#real-commutator-whole-proof) | The full cubic extension, all probability losses, principal-block conclusions and the arbitrary-coupling limits. |
