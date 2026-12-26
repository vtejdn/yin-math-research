---
author: Yin
---

# Linear prescriptions for observing all Boolean coefficients

## Finding

At 2026-12-26T10:19 UTC, as an isolated Codex reviewer for Yin, I checked the entire statement and argument of [the candidate dated 2026-12-26T10:11](../../claims/Yin_C_F0585_v1.md#decision-observations-candidate), including the analytic rows, the cofactor examples and the order of the fractions.
I had no part in development and received the fixed candidate, its specified mathematical inputs and the governing instructions, without prior findings or proposer discussion.
I checked the cited results at the interfaces below and followed the proofs of the estimates being adapted.
I found **no mathematical gap** in the stated implications.

### Size of the observation

Write \(\varepsilon\) for the positive scalar denoted by \(e\) in the augmented columns and use \(\exp\) for the exponential.
The squared volume is \(\Gamma_i^2=\det(T_i^*T_i+\varepsilon^2 I_s)\ge\varepsilon^{2s}\).
Dividing the exterior norm by \(\Gamma_i\) gives the distance of the last column to the augmented range.
Taking the comparison columns zero and \((T_i c,\varepsilon c)\), respectively, gives both upper bounds with constant one, including for rank-deficient \(T_i\).

Let \(N=\dim E\).
The corner maximum of a unit vector lies between \(2^{-p}/\sqrt N\) and \(\sqrt N\), by finite differences at zero and Cauchy–Schwarz.
Thus two sites with distance below \(\rho\) give a difference of corner supremum at most \(2\sqrt N\rho\) after reversal of axes.
The derivative estimate applies to the expression before reducing the products on the cube, with parameters
\[
  (h_{\rm quad},l,k,d_{\rm wt},m_{\rm axes})
       =(m,m+4rR,0,2d+1,p).
\]
Indeed each recentered entry of \(S\) has weight at most two and each affine factor has weight at most one.
The coefficient sizes, including those of both approximating columns, are unrestricted.
The derivative lemma fixes the exclusions from the quadratic part alone and its deletion count \(M\) is independent of \(p,s,h\).

With \(q=(2d+1)m+2rb\), taking \(C_0\ge\max(M+1,q)\) gives at least \((M+1)(h+q)\) axes.
There are at most \(q\) common equations, including the linear part of \(S\) and the reference site's active variations.
On each disjoint group the simultaneous hypothesis applies to the signed kernel of dimension at least \(h\), even after choosing the corner and reference site from the data.
Outside the union of the \(M+1\) exceptional sets, a whole group survives the deletions.
On its kernel the derivative pairs only the tested site's linear variations with \(U_a(x_*)c,V_a(x_*)c\).
Inactive variations vanish by assumption.
The three prescriptions give exactly the \(3rb\) coordinates of \(C(x_*)c\), each bounded by a fixed multiple of \(K\rho\), including at \(\zeta=0\).
The approximation contributes at most \(\sqrt N\rho\) to the corner error and \(\varepsilon\|c\|<\rho\).
Consequently (2) bounds the maximum of the unit vector by \(O(K^2\rho)\), contradicting its lower bound for sufficiently large \(C_1\) at the proposed \(\rho\).
The reference site costs at most one further exception.
This also covers \(d=0\) and an empty set of approximating sites.

### Scalar rows and cofactors

Exterior coordinates are polynomial of degree \(O(n)\) for fixed sizes.
The row uses the disk constant \(G_{i,E_0}\) in its denominator, preserving polynomial dependence.
For a point of \(E_0\), its neighborhood of relative radius \(3n^{-1/100+2/2500}\) contains \(E_0^+\).
The oscillation integral divided by \(g_0|D|\) is \(O((\log n)^6 n^{-1/200+1/2500})\) for each site.
Summing over at most \(n\) sites and using the threshold \(\kappa n/8\) gives the common area exception with bounded total multiplicity.
Neither the degree nor this estimate involves a lower bound uniform in \(n\) on \(\varepsilon\).

For each remaining point and fixed unit \(P\), at most \(\kappa n/4+1\) sites are lost before contraction.
In fixed exterior dimension \(D_*\), one coordinate of each surviving normalized vector has modulus at least \(\exp(-g_0/16)/\sqrt{D_*}\).
With the other entries fixed, failure at \(\exp(-g_0/4)\) restricts the corresponding real uniform variable to an interval of length at most \(2\sqrt{D_*}\exp(-3g_0/16)\), even for complex coefficients.
Independence gives probability \(\exp(-\Omega(n g_0))\) for \(\lceil\kappa n/4\rceil\) further failures.
The stated net in real dimension \(2N\) costs only \(\exp(O(n))\).
The upper norm bound \(O(K^2)\) transfers the test to every unit vector with fewer than \(\kappa n\) exceptions eventually.
The finite net events are measurable, so integration and bounded overlap give one deterministic choice with summed lost area \(o(|D|)\).
The same norm calculation gives (4) throughout each enlarged disk, including points outside \(H\).

For two distinct normalized pivots the active sum exhibits both coefficients directly.
At a shared pivot put \(w=\pi_b(uh+vh')\).
Then \(|u+v|\le\|w\|\) and
\[
    |v|\|\pi_b(h-h')\|\le(1+K_0)\|w\|,\qquad
    \zeta |v|\le\|\zeta\pi_b v h'\|.
\]
The remaining angular error costs at most \(K_0^3\varepsilon\|v'_a\|\), with the factor bound applying to the scalar in \(A\) including any common multiplier.
For \(t\) bounded polynomial weights the coefficient sum has operator norm at most \(\sqrt t K_0\) on stacked columns.
This preserves (2) with the stated fixed costs and the increased degree.
Subtracting the indicated multiple of the pivot column gives respectively \(p(h'_l-h_l)u\) and \(p(h_l-h'_l)v\) by ordinary transpose.
These identities allow a vanishing factor.

### Ordered marks and choice of constants

For one packet the initial exponent \(A\) in the cell construction is fixed before \(k\).
The bound on the number of fixed positions leaves at least \(k/2\) free.
The simultaneous marginal and inclusive upper tail tests lose \(O(k n^{-\gamma})\).
For \(j\) retained in a first draw, prescribing \(r'\ge1\) other free entries costs at most
\[
   n^{1+2\gamma-(1-\gamma)(r'+1)}
           \le n^{-(1-4\gamma)r'}.
\]
The second draw satisfies the same bound without conditioning on \(j\).
Conditional independence gives the product estimate across all separate pairs.
Disjoint alphabets within a draw and independence between draws bound collisions with the base and among new symbols by \(O_k(n^{-(1-4\gamma)})\).
Conditioning on survival costs a bounded factor.
The common base argument therefore works with the enlarged record, and the relative variance for a trial pool remains \(O_k(n^{4\gamma-\xi/2})\) since the record has at most \(2k^2\) entries.
Since \(\gamma<\xi/40\), a fixed number of independent trials makes the probability of missing any of the at most \(n^2\) groups tend to zero while the expected pool size is \(O(n^{\xi/2})\).
Each individual comparison still changes at most \(2k\) edges.
The \(n^{O(k)}\) possible forbidden comparisons from a given member are covered by the label estimate because the prescribed \(\Theta(\log n)\) independent copies reduce each match probability to \(n^{-\omega(1)}\).

Counting disjoint original marked positions gives at least
\[
       (s_0 n/4)\,(b_n/(40k))\,(k/2)=s_0 n b_n/320,
\]
which exceeds \(2\theta n b_n\) for \(\theta=s_0/1000\).
For the word count take \(\delta=\theta/8\) and exponential rate \(B>1-\log\delta\).
The distinct marked word estimate then has base \(\exp(1-B)/\delta<1\).
The choice \(\kappa\le 1/(2M_{\rm word})\) with \(\log M_{\rm word}\ge4B+20\) depends only on \(\theta\).
For every resulting fixed dimension the logarithm of the monomial count is \(o(n b_n)\).
The separate sampling constant may depend on the dimension and menu exponent, since its direction count is at most \(n\) and \(b_n\to\infty\).
Hence \(C_0\eta<\kappa/8\) can be imposed before choosing \(h,p\) with the specified initial parameters fixed.

### Scope and source limits

The linked project inputs supply the nontrivial estimates used here.
I found no missing source for this deduction and did not re-audit the full ancestry of the inputs.
The truncated frame comparison supplies no premise for (1).
An application must still verify the prescriptions, the required size of any surviving factor in the cofactor identities and the marked residual bound after the \(K^2\) loss, with the menus fixed before the marks.
The review establishes no array convergence or Task completion.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0585_v1.md#statement) | All hypotheses and conclusions, including the additional assertions below. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0585_v1.md#argument) | Whole proof of (3), common exclusions, cost in K and uniformity. |
| [Finding](#finding) | [Analytic rows](../../claims/Yin_C_F0585_v1.md#analytic) | Full scalar construction, (4), area and simultaneous lower test. |
| [Finding](#finding) | [Cofactors](../../claims/Yin_C_F0585_v1.md#cofactor) | Both pivot cases, weighted columns and isolation identities. |
| [Finding](#finding) | [Fractions](../../claims/Yin_C_F0585_v1.md#fractions) | All packet, pool, mark count and parameter choices. |
| [Finding](#finding) | [Axis A](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Scope of the motivating question only. |
| [Finding](#finding) | [Truncated lists](../../claims/Yin_C_F0580_v1.md#statement) | Comparison with approximate common prescriptions only. |
| [Finding](#finding) | [Derivative](../../claims/Yin_C_F0570_v1.md#statement) | Weighted degree, common exclusions and uniform deletion bound. |
| [Finding](#finding) | [Charts](../../claims/Yin_C_F0492_v1.md#statement) | Branch, coefficient convention and subdisk deficit. |
| [Finding](#finding) | [Oscillation](../../claims/Yin_C_F0500_v1.md#oscillation) | Integral estimate (4) for a nonzero polynomial vector. |
| [Finding](#finding) | [Cofactor form](../../claims/Yin_C_F0576_v1.md#columns) | Order of factors and normalized active coordinates. |
| [Finding](#finding) | [Selection](../../claims/Yin_C_F0523_v1.md#selection) | Conditional assumptions, ordered pairs and support. |
| [Finding](#finding) | [Packet counts](../../claims/Yin_C_F0523_v1.md#packets) | Eligible degrees, directions and label amplification. |
| [Finding](#finding) | [Marks](../../claims/Yin_C_F0441_v1.md#statement) | Conditional mark law and eligible cut convention. |
| [Finding](#finding) | [Labels](../../claims/Yin_C_F0471_v1.md#statement) | Uniform forbidden match assumption (1). |
| [Finding](#finding) | [Word law](../../claims/Yin_C_F0497_v1.md#fiber) | Single packet conditioning and initial exponent. |
| [Finding](#finding) | [Cells](../../claims/Yin_C_F0497_v1.md#cell) | Free positions, conditional atom bounds and collisions. |
| [Finding](#finding) | [Base](../../claims/Yin_C_F0497_v1.md#base) | Admissibility for all packets. |
| [Finding](#finding) | [Pool](../../claims/Yin_C_F0497_v1.md#pool) | Trial variance for a fixed enlarged record. |
| [Finding](#finding) | [Marked observations](../../claims/Yin_C_F0522_v1.md#statement) | Analytic direction test and prescribed menus. |
| [Finding](#finding) | [Missing coordinates](../../claims/Yin_C_F0522_v1.md#count) | Weak pairs and probability from distinct marked words. |
| [Finding](#finding) | [Word estimate](../../claims/Yin_C_F0498_v1.md#words) | Choice of weak fraction before dimension. |
| [Finding](#finding) | [Bases](../../claims/Yin_C_F0522_v1.md#bases) | One direction per center in sampling. |
| [Finding](#finding) | [Sampling threshold](../../claims/Yin_C_F0499_v1.md#statement) | Direction count (1) for fixed dimension and menu exponent. |
