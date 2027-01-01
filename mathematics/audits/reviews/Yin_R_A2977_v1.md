---
author: Yin
---
# Exact stabilizers in C2984 v1

## Finding

At 2027-01-01T23:50 UTC an isolated agent for Yin independently checked the full statement and argument of C2984 v1.
The reviewer had no part in development and received the fixed mathematics, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract), the specified inputs and the review instructions without prior findings or proposer discussion.
I find the argument valid, including the claimed uniformity and the unequal-index example.
The checks on earlier Claims concern their use here.
The restrictions on the presentation and action leave the general determinant questions in the contract open.

### Fixed points and rank

Ratios multiply along paths, reversing an edge by taking the inverse.
Thus each partition determines the required fixations, and a chain revisiting a conjugacy class would contradict (1) after conjugating back.
This gives at most \(m^m-1\) strict steps, including proper inclusions of finite index.
Normality puts every member inside \(\Gamma_0\), while every nonempty selection fixes a ratio outside \(K\) and so has infinite index in \(\Gamma\).

For \(H\) in the list of conjugates, \(E_{G^H}(hgP)=E_{G^H}(gP)\) for \(h\in H\), since every retained label is fixed.
Normality puts all \(gB_i\) over \(G^{\Gamma_0}\subseteq G^H\).
The restriction is bimodular over \(\mathcal N(G^H)\) by its right coset decomposition, so it selects whole terms even with infinite coefficient support.
Applying [C2980 v2 (3)](../../claims/Yin_C_A2980_v2.md#the-spectral-estimate) after translation, one can sum the three forms over the same right coset subspaces and then over the identity columns of \(Q\).
Cauchy–Schwarz at each sum gives (4), including zero expectations, without commuting the restriction past either generator.
At \(\Gamma_0\) only the diagonal remains.
An inverse word \(h\) gives \(F_{\Gamma_0}(\Gamma_0 gh)\ge 2^{-|h|}F_{\Gamma_0}(\Gamma_0 g)-2d\), and the translated average gives one such value at most \(\log(1/\beta)\).
This proves the initial bound, including the empty word case.

### Counting and the estimate

For \(W\supsetneq H\), appending \(H\) gives \(j(W)<j(H)=j\).
Monotonicity of \(N\) and \(\kappa_{j-1}s/2=\kappa_j s\) give the asserted \(L_*\) at all earlier ranks for every tested trace at least \(s/2\).
On \(Wg_0\) the coefficients and all within-block ratios are constant, and outside ratios stay outside \(G^W\).
Thus \(Y,D_C\) and the [normalization of C2981 v2](../../claims/Yin_C_A2981_v2.md#normalizing-the-retained-sum-on-a-large-projection) are common to the piece.
If the discarded projection had trace at least \(p/2\), its strict upper cutoff would give mean below \(e^{-L_*}\), contradicting that earlier bound.
On an exceptional coset, positivity, traciality and \(R^2\le e^{L_*}Q\) give \(\tau(R E_{G^H}(gP)R)\le e^{L_*}\tau(Q E_{G^H}(gP))<p/4\).
The diagonal gives \(p'\ge p/2\), so the joined cross terms force a correlation of size at least \(p'/(2m^2)\).
For a fixed ordered pair, aligning phases and subtracting the low part leaves norm at least \(\sqrt{p'}/(4m^2)\).
The squared high part is bounded by \((w/k)\tau_G\mathbf1_{(\delta,\infty)}(|Z|)\) since \(V_{C'}\) is contractive.
This gives mass at least \(ks/(32m^4w)\) for every finite selection of distinct qualifying images, proving the bound \(B_*\).

Since \(g_1\in Wg_0\), one has \(W=g_1J_Tg_1^{-1}\).
The fiber for \(y=g_1x\) in this piece is \((W\cap\operatorname{Stab}(y))g_1\).
Its subgroup contains \(H\), strictly decreases and joins two blocks while preserving all previous joins.
Hence the depth is at most \(\min(j,m-1)\) even for a finite orbit, giving \(q=b_0(m^2B_*)^{h_j}\) as an upper bound.

In the [energy estimate of C2980 v2](../../claims/Yin_C_A2980_v2.md#counting-cosets-and-estimating-the-maximum), both right steps permute the infinite coset space.
If \(F_H(v)\ge t>2M\) somewhere, the capped excess has energy at most \(12t(d+M)q\) since its difference from its step average has zero sum, support of size at most \(3q\) and lower bound \(-(d+M)\).
A path of length at most \(q\) out of the support gives \(t^2/4\le12t(d+M)q^2\).
This excludes infinite values and yields the factor \(48\) and exponent increment \(2h_j\).
Taking \(s=p\) and \(H=gJ_Sg^{-1}\) retains the full translate, proving (2) for every \(Q,g\).
Only the initial count \(b_0\) enters from subgroup indices.

The second moment \(1/n\) makes \(N\) finite, ruling out a kernel by (2).
For a nonzero spectral cut of trace \(p\), \(t\le C_rN(\kappa_r p)^{D_r}\).
Rank zero gives a gap, also covering empty \(S\).
At positive rank the two orbit bounds give respectively \(N(\kappa_r p)=O(p^{-1/A})\) and \(O((1+\log(1/p))^{1/\epsilon})\), including the default value one.
Inversion gives both stated exponents with the specified uniformity.

### Rectangular factors and source checks

I retain the injectivity of \(X\) in [C2980 v2 (7)](../../claims/Yin_C_A2980_v2.md#an-exact-identity-and-the-widths-of-its-factors).
In its [normalization](../../claims/Yin_C_A2980_v2.md#applying-the-estimate-to-7), inverse words average the finite tuple orbit uniformly and include the identity.
The invariant \(R^2=m\sum_{h,i}h(A_iA_i^*)\) lies over \(G^{\Gamma_0}\) and dominates \(mE_K X\ge X\), hence is injective.
I checked [Dou66](../../literature/pdf/Dou66--institutional.pdf), Theorem 1 on pp. 413–414 and the first addition on p. 415 (PDF pp. 1–3), including the bounded factor construction for distinct domains.
For \(A_iA_i^*\le R^2\), the contraction \(R\xi\mapsto A_i^*\xi\) extends by density on the subgroup regular space and intertwines right translations.
Its adjoint gives the required subgroup coefficient, as in [C2977](../../claims/Yin_C_A2977_v1.md#factoring-out-an-invariant-form).
The same domination for \(A,U,V\) on the full space gives contractive factors.
Cancellation on the dense range gives the normalized identity and \(\beta=1/(m|I|)\), and Cauchy–Schwarz gives the quadratic inequality.

Once (2) gives injectivity, the original and normalized polar coisometries have matching initial projections for each factor because multiplication by \(R\) preserves kernels.
Thus their polar products differ by unitary factors and have the same loss.
The [loss bound (7a)](../../claims/Yin_C_A2980_v2.md#loss-from-two-rectangular-factors) uses [C1327 (3)](../../claims/Yin_C_A1327_v1.md#two-products-with-given-marginal-laws) on three square contractions with normalized trace, allowing kernel cost.
It gives \(0\le d-\eta\le\liminf t\,\tau\mathbf1_{[0,e^{-t}]}(P)=0\) under the stated gap or \(A>D_r\) condition.
Equal initial projections make the product unitary, and square coisometries have full initial trace, giving the exclusions for \(d>0\).

### Affine action

Transitivity on infinitely many sites forces every nonempty finite support to have infinite orbit, so \(K=J\).
The stabilizer of a nonempty selection permutes the finite union of its supports.
The kernel on that union is an intersection of commensurable cyclic translation groups.
Every element has a power in this kernel, so its positive slope is one.
Multiplication by the finite index embeds the stabilizer into the cyclic kernel.
Conjugate containment then requires \((2/3)^u\) integral, forcing \(u=0\).
At the base site the intersection with the \(a^n\)-conjugate is \(2^n\mathbb Z\), giving indices \(2^n,3^n\) in the stated order.

For every ratio use discrete lamp length and the full support for \(E\) in [C2982 v1](../../claims/Yin_C_A2982_v1.md#singular-mass-on-one-orbit).
The pointwise stabilizer fixes the function and the level set exponent is zero.
Its [moment estimate](../../claims/Yin_C_A2982_v1.md#counting-a-high-moment) applies before any index condition, since the inverse of the common \(J\)-coordinate acts by the same automorphism on each alternating pair.
Taking common constants over the finite list yields the claimed tail.
I found no missing source input in the reviewed argument.
I checked Douglas directly and used the cited upstream mathematics at the indicated scope, without auditing their full dependency chains or any assessment records.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2984 v1 statement](../../claims/Yin_C_A2984_v1.md#statement) | All hypotheses and conclusions, including uniformity, the product application and the affine example. |
| [Finding](#finding) | [C2984 v1 argument](../../claims/Yin_C_A2984_v1.md#argument) | Whole argument and applicability of the cited mathematical inputs at their uses. |
