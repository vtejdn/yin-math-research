---
author: Yin
---

# Fourth-moment real Wigner inputs in the three-channel alternating pencil at zero

<a id="statement"></a>
## The original entry laws

Keep \(B_1=E_{23}-E_{32}, B_2=E_{31}-E_{13}, B_3=E_{12}-E_{21}\), and set \(K_N=\sum_c B_c\otimes W_{c,N}\), \(H_N=iK_N\).
The three independent real symmetric Wigner colors have independent entries up to reflection: each raw upper variable \(\xi_c\) is real, fixed, centered with variance one and \(\mathbb E|\xi_c|^4<\infty\), and each fixed independent raw real diagonal \(\zeta_c\) is centered with \(\mathbb E\zeta_c^2<\infty\).
Divide upper and diagonal entries by \(\sqrt N\) as in [F0013](../tasks/Yin_T_F0013_v1.md#input-model).
The upper and diagonal laws may depend on the color and the diagonals may vanish identically.
At energy zero write \(U_N=(3N)^{-1}\log|\det H_N|\), with \(\log 0=-\infty\).
The candidate ordinary-log conclusions coincide with the [reviewed sign case](Yin_C_F0376_v2.md#statement): \(U_N\to (\log2-1)/2\) in probability as even \(N\to\infty\), and almost surely along \(N=2^j\) under every coupling across dimensions.
At odd physical sizes \(U_N=-\infty\) identically, and under every coupling the full almost-sure limsup equals the displayed finite value.
These conclusions do not include a polynomial floor for the least singular value or a uniform polynomial error bound on the original-law logarithm.

<a id="argument"></a>
<a id="common"></a>
## One coupling exception for all old principal blocks

Keep the even experiment, \(h=\lceil N^{1/25}\rceil,\ k=4h,\ n=N-k\), and the deterministic successive true physical prefixes \(n\le M\le N\) of the sign proof with fixed normalization \(N^{-1/2}\).
The [native covariance and physical root](Yin_C_F0376_v2.md#guards) have not changed: \(M_0=iI/\sqrt2\) is isolated and has strictly positive definite imaginary part.
The [fourth-moment physical theorem](Yin_C_F0374_v2.md#statement) therefore applies to each prefix under its native normalization, with the factor \(\sqrt{M/N}\) handled exactly as in the sign proof.
Only the local block bound of that theorem is needed here.
Its positive-support determinant hypothesis is not involved.
The stronger [positive-imaginary-part theorem](Yin_C_F0374_v3.md#statement) could also be used for these blocks, although the fourth moment is used below in the independent operator-norm and channel estimates.

For each fixed \(b>0\), \(N^2\Pr(|\xi_c|>b\sqrt N)\to0\) and its dyadic series is finite, by integrating the tail fourth moment and summing the geometric sizes inside the expectation.
Similarly \(N\Pr(|\zeta_c|>b\sqrt N)\to0\) with finite dyadic series.
Choose the decreasing sequence \(\epsilon_N\to0\) in the [higher native cutoff construction](Yin_C_F0374_v2.md#replacement) for the finitely many colors and both kinds of tails with a factor-two reserve.
Explicitly, on its \(l\)-th stretch take \(\epsilon_N=1/l\), delaying the transition until the supremum of the marginal tail bound at \(b=1/(2l)\) and the remaining dyadic sum of that bound are each at most \(2^{-l}\).
Increase \(\epsilon_N\) to at least \(1/\log(N+3)\) if needed; this preserves those bounds and monotonicity.
The higher native theorem works with this sequence since it uses its slow decrease, \(o(1)\) size and its lower bound at the low cutoff.
On the original full array let \(\mathcal E_N\) be the event that some raw upper or diagonal coordinate exceeds \(\epsilon_N\sqrt n\) in absolute value.
Since \(n\ge N/4\) for large \(N\), this event has probability \(o(1)\) and \(\sum_j\Pr(\mathcal E_{2^j})<\infty\).
Off \(\mathcal E_N\), every true prefix agrees with its own native high-censored version since \(\epsilon_M\sqrt M\ge\epsilon_N\sqrt n\).
Union only the \(O_D(M^{-D})\) high-censored bounds over prefixes and then pay \(\Pr(\mathcal E_N)\) once.
Thus the [sitewise low-subspace bound and count](Yin_C_F0376_v2.md#guards) apply at all these true prefixes with the claimed joint error.
In particular on the whole \(C_0M^{-31/32}\) spectral subspace the squared mass of every unit vector on each single site is \(O(M^{-31/32})\).

<a id="channel"></a>
## A common operator guard and transverse low vectors

Write \(L=\log^2(N+3)\), \(T=\sqrt n/\log^3(n+3)\).
Separate each normalized off-diagonal color into centered raw-entry parts with magnitudes \(\le L,\ (L,T],\ (T,\infty)\), assigning the three respective expectations as centering constants so that the parts sum to the original centered law.
Use zero diagonals in these three parts.
The uncentered last part has only \(O(\log^{14} N)\) nonzero entries above the diagonal, with no site incident to more than a fixed \(k_D\) such edges over all colors, outside \(O_D(N^{-D})\).
Indeed each independent indicator has probability at most \(C\log^{12}N/N^2\); the factorial moment bound for their total and their incident counts is the [sparse edge estimate](Yin_C_F0374_v2.md#sample).
On \(\mathcal E_N^c\) each such entry after normalization has magnitude \(\le\epsilon_N\), so the row/column sum bound gives operator norm \(O(k_D\epsilon_N)=o(1)\) for this full part.
Its mean matrix has norm at most \(\sqrt N\,\mathbb E[|\xi_c|1_{|\xi_c|>T}]=O(\sqrt N/T^3)=o(1)\).

The centered intermediate full matrix has independent normalized entries bounded by \(C/\log^3 N\), with variances at most \(C/(N\log^4 N)\), since \(\mathbb E|\xi_c|^2 1_{|\xi_c|>L}\le C/L^2\).
To see that its norm is at most \(\log^{-1/2}N\) outside arbitrary polynomial failure take \(s=\lceil\log N\rceil\) in its trace moment of order \(2s\).
In a contributing closed walk every unoriented edge occurs at least twice; with \(e\) different edges it visits at most \(e+1\) vertices.
Label vertices by first occurrence, leaving at most \((2s)^{2s}\) patterns and \(N^{e+1}\) assignments per pattern.
The entry and variance bounds above give \(\mathbb E\operatorname{Tr}H^{2s}\le N(2s)^{2s}(C/\log^2 N)^{2s}\) for the intermediate matrix \(H\).
Markov after division by \((\log^{-1/2}N)^{2s}\) is smaller than any fixed inverse power.
All principal restrictions have norm at most the full norm.
The true diagonal matrix on \(\mathcal E_N^c\) has norm \(O(\epsilon_N)\) in every prefix.
These estimates place all true prefixes within \(o(1)\) of the corresponding zero-diagonal centered cores simultaneously.

For the core each flip in the [channel variance estimate](Yin_C_F0376_v2.md#guards) is replaced by one independent coordinate copy, whose difference is bounded by \(2L\).
The witness has \(f=\lambda_{\min}(W_a^2+W_b^2)\le CL^2\) by the normalized trace and \(\|(W_a h,W_bh)\|\le CL\).
The sum of squared positive differences of the two variational terms, uniformly in the new copies, is therefore bounded by \(C L^4/M\), using \(\sum_{ij}(h_i^2+h_j^2)^2=O(M)\).
Efron--Stein with the exchangeability of each replacement gives \(\operatorname{Var} f\le C L^4/M\).
For the individual upper edge of each centered core color, use a maximizing Rayleigh vector \(h\) and sum the squares of the positive old-minus-new eigenvalue differences.
This sum is bounded by \(C L^2 M^{-1}\sum_{ij} h_i^2h_j^2\le C L^2/M\), also for the negative spectral edge after changing the sign.
For each fixed channel-complement pair the native, original zero-diagonal polynomial has its spectral gap in probability by [Anderson, Theorem 2](../literature/pdf/And13--arxiv-v3.pdf), p. 4, using its finite fourth moments and real entries.
The native single colors likewise have bounded operator norms in probability.
These statements are uniform over \(n\le M\le N\): along any chosen sequence of such prefixes one has \(M\to\infty\) and \(M/N\to1\), and the core differs from the original zero-diagonal model by \(o(1)\) in probability as just shown.
Together with the vanishing variances, these median or fixed-quantile bounds give the same bounds with slack for the expectations (a variable lies within two standard deviations of its mean with probability at least three quarters).
Chebyshev then bounds failure for each core prefix by \(O(L^4/M)\) before the finite channel net and the prefix union.
On the common coupling event the resulting norm and channel gap transfer to the true matrix, uniformly for its entire low subspace as in the sign proof.

For every balanced split \(B,B^c\) in any of these prefixes, the true cross block has squared Hilbert--Schmidt norm bounded below by \(cM\), off an exponentially small event.
For instance use a single color with \(\Pr(|\xi_c|\ge b)>c_0\) for some \(b,c_0>0\); its \(|B||B^c|\) independent cross coordinates meet this condition on a positive fraction except with failure \(e^{-cM^2}\).
There are at most \(2^M\) splits.
The resulting cross-block singular count, using the original norm guard, feeds the commutator and all later coordinate-recovery arguments with the same rank margins.


<a id="fresh"></a>
## The two tests on each new physical site

For each projected \(l=2,3\) remaining direction test, a real centered upper variable of variance one has characteristic function of modulus \(\le\exp(-c t^2)\) for small real \(t\), uniformly across the fixed three laws.
The original sitewise bound on each coefficient and the uniform real channel covariance therefore give precisely the same characteristic-function estimate up to scale \(cM^{31/64}\).
Use \(\epsilon=M^{-1/4}\) now.
Every entry of the raw test matrix has second moment at most one, so \(\|T_{\rm test}\|\le M^{1/16}\) outside conditional \(O(M^{-1/8})\).
The \(l-1\) dimensional sphere net and fixed-direction smoothing give conditional failure
\(O(M^{-1/8})+O(M^{(l-1)/16}\epsilon)=O(M^{-1/8})\) for \(l\le3\).
These estimates condition only on the past of the new physical site.
In particular \(O(N^{1/25})\) successive steps still cost a dyadically summable error.

The internal diagonal of the new site is a real alternating \(3\)-by-\(3\) block independent of the fresh cross variables.
It may be exposed before them.
It adds degree at most one in the odd-to-even cubic Pfaffian and a constant in the even-to-odd quadratic principal comparison; in the simultaneous small-frame fill it belongs to the lower corner.
For the original entries in the quadratic and cubic matching steps, take two independent copies at each coordinate and use a fair selector.
On a fixed positive fraction of the disjoint top monomials every endpoint difference has absolute value bounded below by a common constant, outside \(e^{-c\sqrt M}\) failure, by independence and the nontriviality of the three upper laws.
On conditioning on these pairs the surviving top coefficient is the original one times the half-differences.
Repeated indices or lower degrees cannot produce a distinct-index top monomial.
The [original matching bound](../audits/literature/MNV16/Yin_U001.md#matching-rank) on the true selectors then gives the same \(M^{-1/4+o(1)}\) short-interval cost.

<a id="return"></a>
## Return to the ordinary determinant

Use the [largest old gap and three remainders](Yin_C_F0376_v2.md#gap) with the actual old real alternating matrix.
The bounds on the selected low subspace and on every old and bordered operator now hold with the common exception above and the prefix cost \(O(k L^4/n)\).
A two- or three-direction projected area still costs at most \(N^{-C}\) with the original \(N^{-1/2}\) factors.
The actual diagonal site blocks enter only the complementary corner \(D\) in that comparison and the norm guard controls it.
At remainder two the even minor missing one channel of the next odd prefix again supplies a lower bound for its true nonzero product; the next fresh measurements are on the full odd prefix.
In particular no genericity or discrete-law rank theorem is required for the simple kernel on a successful odd history.

The subsequent [consecutive-prefix comparisons](Yin_C_F0376_v2.md#cubic) apply with the cross-block rank estimate above and the same powers for the two- and three-coordinate monomials.
All uses of an operator or coordinate bound on future inputs are charged through their marginal probabilities, without including them in the law conditional on the past.
The costs of the gap fills and of the other site transitions are \(O(h n^{-1/8})\) and \(k n^{-1/4+o(1)}\) respectively.
Together with the common cutoff event, the operator-norm, spectral and transverse guards, the total failure tends to zero and is summable along dyadic sizes.
The [final lower product comparison](Yin_C_F0376_v2.md#ordinary) therefore retains the old \(3n-2h\) factors, with its adjacent factor at least \(C_0n^{-31/32}\), at logarithmic cost \(O(h^3\log N+k\log N)=o(N)\).
The weak singular law and [positive-log control](Yin_C_F0186_v4.md#log-statistics) hold for the original laws under every coupling and the semicircular target is unchanged.
The fixed clip, rank comparison with the padded prefix, and integrated low count in the sign proof apply on the norm guards already obtained, giving the specified even lower limits.
The unrestricted almost-sure upper limsup uses only fixed clipping and the pathwise positive-log control, including sizes outside numerical guards.
The even dyadic lower bound then gives the full almost-sure limsup.

## Current assessment
[Selected decision](#decision-fourth-real-reviewed)

## Assessment history

### Decision fourth-real-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-01T19:14 |
| status | open |
| reason | Sparse high upper entries, transverse channels and original two-copy matching extend the alternating ordinary determinant comparison to fourth upper moments and second diagonal moments, pending independent whole-proof review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Original Wigner entry laws](#statement) | Ordinary zero-energy logarithm, even marginal convergence, dyadic almost-sure convergence and full limsup. |
| argument | [Simultaneous prefixes](#argument) | One original high-cutoff charge and native fourth-moment local bounds. |
| support | [Original operator and channel guards](#channel) | Sparse upper tail, logarithmic core, trace estimates and a finite channel net. |
| support | [Fresh original sites](#fresh) | Real finite-variance Fourier tests, independent diagonal, two-copy quadratic and cubic matching. |
| support | [Gap and ordinary return](#return) | Old and true full-prefix products, failure summability and original-law limit. |
| dependency | [Exact fourth-moment block estimate](Yin_C_F0374_v2.md#statement) | Native censored physical pencils with an isolated invertible physical root. |
| dependency | [Alternating sign comparison](Yin_C_F0376_v2.md#gap) | Deterministic three-remainder filling and product transfers with the replaced probabilistic inputs. |
| dependency | [Pfaffian coefficient extraction](Yin_C_F0376_v2.md#cubic) | Real alternating border and balanced original-to-inverse cross blocks. |
| dependency | [Sign matching](../audits/literature/MNV16/Yin_U001.md#mnv16-u001) | Degree two and three on independent fair selectors after sampling original-law endpoints. |

### Decision fourth-real-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-01T19:20 |
| status | proved |
| reason | A common fourth-moment upper and second-moment diagonal cutoff, transverse physical frames and original-law bordering prove the canonical ordinary limit. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Original real laws](#statement) | Independent real Wigner colors, finite fourth upper and second diagonal moments, both parities and arbitrary-coupling consequences. |
| argument | [Common physical prefixes](#argument) | One original-law cutoff exception, uniform channel bounds, original fresh variables and retained products. |
| support | [Fresh-coordinate transfers](#fresh) | Characteristic functions and independent endpoint-pair selectors for genuine raw coordinates. |
| review | [Independent whole-proof review](../audits/reviews/Yin_R_F0382_v3.md#fourth-real-alternating) | Moment thresholds, all dependent prefixes, dyadic summability, normalized free value and parity. |
