---
author: Yin
---

# Joint spread for a fixed number of forced solutions of a monic Wigner pencil

## Finding

At 2026-12-15T14:49 UTC an independent Codex reviewer checked the full argument of [Yin_C_F0404_v1](../../claims/Yin_C_F0404_v1.md#statement) in the revision identified by [the candidate decision](../../claims/Yin_C_F0404_v1.md#decision-forcing-candidate).
The reviewer took no part in development and received the candidate, its mathematical inputs and the applicable task and review scope in isolation, without development dialogue, defenses or earlier findings.
The proof establishes (3) under (1) and (2), with both adjoint choices and the asserted exponentially small failure probability for each deterministic tuple.
The constants are uniform over the specified compact family.
This checks an intermediate estimate for [F0012](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) and leaves the probability of the hypotheses in (1) and the broader convergence questions outside the verdict.

### Expansion and the rectangular estimate

For \(p=qd\), let \(Q\) be the covariance of the vectorized blocks \(Y_i/\sqrt d\) outside \(F\).
For a unit vector \(v\), the evaluation map \(T_v(A)=Av\) has \(T_vT_v^*=I_q\).
Hence a leading \(h\)-plane \(E\) at a gap as in the proof satisfies
\[
 \operatorname{Tr}(T_v\pi_E T_v^*)\ge
 \operatorname{Tr}(T_v Q T_v^*)-q\lambda_{h+1}^{\downarrow}(Q)
 \ge 1/d-q/(4pd)\ge 1/(2d).
\]
The condition is closed in the plane and holds for every \(v\).
Invariance would allow extraction of any row and insertion in any other position by matrix units, so a proper invariant plane would have all its rows in a proper subspace of the row space and would annihilate some \(v\).
This proves expansion uniformly by compactness on each nonempty set of eligible planes, including the centers of the plane net.
When \(p=1\), normalization already excludes (4) for \(c_0<1\).
Irreducibility passes to the adjoints by taking orthogonal complements, and both joint kernels are trivial by irreducibility and the nonzero assumption.

In the rectangular proof let \(H\) denote the number of groups and \(I\) the old sites.
The trace-one normalization allows \(\eta_1=1/p\), with the later thresholds below \(1/(4pd)\) and \(c_0/d<\eta_p\).
The covariance average is a convex combination of at most \(p^2+1\) group covariances, so their union outside \(F\) supplies the required \(\eta_h/H\) bound.
The rank available from the expanded plane after projection is at least
\[
 |I|-p(2\delta+4\tau_0)n-n/100.
\]
This is a positive fraction of \(n\) for small \(\delta,\tau_0\) and large \(H\).
The two terms in \(2\delta\) account for the arbitrary columns and the omitted residual rows on \(F\).
Removing the old high left singular spaces still allows the drift trace to be bounded by \(9g\) times the noise trace, since the projection kills the full old image of the net plane.
Thus the projected complex covariance has linearly many eigenvalues of order at least \(\eta_h/H\) after the net error.

The cross sums use disjoint unordered edges across old rows and are independent of the frozen principal block for each fixed partition.
The repeated columns use the same edge, giving the covariance of left multiplication on vectorized matrices.
Adding the conjugate of the real covariance under multiplication by \(i\) gives the realified complex covariance, so the eigenvalue sum bound preserves a linear count at half the threshold even for singular real row laws.
The comparison on all but \(o(n)\) rows needs only the fixed-dimensional scalar Lindeberg tests in the cited proof, since each scaled summand is bounded by \(O(L)|W_{j,il}|\).
One can sum the Gaussian bounds over fixed erasures without conditioning on the successful choice.
The probabilities of failure of the common input estimates, of too many row errors and of the Gaussian lower tail are all exponentially small.
The latter exponent is independent of \(L\), allowing the choices of \(\delta,\tau_0\) first, then the mesh constants and \(H\) with net cost \(O(n\log H/H)+O_H(1)\), and finally \(c_0\) small enough for all tiers.
Only the fixed-accuracy approximation needs \(n\) large for the eventual cap \(L\).

### Source sites and the common compression

By diagonal truncation and independence, even after adding \(K\) the initial set has fewer than \(\lfloor\gamma n\rfloor/2\) sites except with exponentially small probability for large \(n\).
The exterior tests already cover every support of size at most \(6\lfloor\gamma n\rfloor\), and the union over bounded \(K\) costs only a polynomial.
For fixed \(K\), the selected set \(T\) is the same for all possible remaining sites \(i\).
Each failed projection test costs at least \(1/4\) in the sum of diagonal block traces, bounded by \(q(2\gamma n+r)\) for either pencil.
Including \(i\in T\) and summing over positions yields the stated list bound by taking \(\gamma\) small before \(\theta\).
For \(r=0\) there is no test.

The stacked map \(u\mapsto(B_j u)_j\) is uniformly bounded above and below, also for the adjoints.
For the top \(l\) exterior blocks and the extra site, the \(l\)-th stacked norm is at least a fixed multiple of \(u_l\), while the two exterior squared norms in the exceptional-set estimate are bounded by a constant times \(f(l)\) using \(My-y\).
Testing \(i\) alone controls its squared norm by \(C f(0)\).
The product of \(1+C/l\) up to \(\lfloor\gamma n\rfloor\) grows at most polynomially, proving (6).
If a unit \(Zv\) has tail below \(e^{-an/3}\) off \(F\), then \(|F|\le\lfloor\gamma n\rfloor\) lets (6) control the tail off each \(T\).
Projection off the old image and the other sources retains at least \(\sqrt{3}/2\) of the \(i\)-component before the residual error.
This bounds the full residual at exponent \(a(1/3-1/100)\) up to polynomial factors, also directly from (2) for an empty list.
Now \(|F\setminus S_\theta|\le m\) permits the second application of (6).
The compressed vector has norm tending to one because \(U\) contains \(S_\theta\), and the final exponent \(a(1/3-2/100)>a/4\) contradicts (1).
For \(U=0\) the norm conclusion is itself impossible.
Only the exponentially reliable input construction of \(U\) is needed here.

### Determinant minimum and transfer

The preceding lower bound holds for every competing set, giving \(\|R_F^{-1/2}\|\le e^{an/3}\) and exterior Hilbert--Schmidt residual at most \(\sqrt d\,e^{-5an/3}\).
With \(H\) now denoting the extra sites, testing \(F\setminus S_\theta\) at \(l=|H|\) controls the smallest stacked norm on \(H\), hence some \(\|Y_j\|_{\rm HS}^2\le C d/l\).
Conjugating each swapped Gram matrix by \(R_F^{-1/2}\) gives exactly the positive matrix in the determinant ratio.
Its log determinant is nonnegative and bounded above by \(\|Y_j\|_{\rm HS}^2-\|Y_i\|_{\rm HS}^2\), so a single choice of sites gives the required cap for all exterior blocks.
Choose \(\theta\) with \(2\theta+\theta/2<\delta\), leaving room for the fixed \(r\).
The exclusion in (4) then forces total squared mass at least \(c_0\) in every unit direction.
At least \(c_0 n/(2L^2)\) sites must have absolute value at least \(\sqrt{c_0/(2n)}\) by the cap.
Since \(\|C R_F^{1/2}\|_{\rm HS}\ge e^{-an/3}\|C\|_{\rm HS}\), the resulting lower bound for the original unit test is \(\sqrt{c_0/(2n)}e^{-an/3}\ge e^{-an}\) for large \(n\).
The selections involve finite site sets and continuous matrix tests, with countable bounds available for unbounded exceptional coordinates and strict inequalities.

### Source coverage

The recorded inspection of CKMYZ26, arXiv v2, Lemma 5.3 on page 43 supports Burnside's theorem over the algebraically closed field \(\mathbb C\) used here.
The field qualification concerning rational functions in Lemma 5.4 does not arise.
I checked the cited array and comparison arguments at their uses, including the [row bound](../../claims/Yin_C_F0398_v1.md#proof), [uniform exterior tests](../../claims/Yin_C_F0398_v1.md#spread), [high singular counts](../../claims/Yin_C_F0397_v1.md#weak) and [scalar Lindeberg input](../literature/Chi21/Yin_U001.md#lindeberg-array).
I found no unresolved source dependency for this argument and relied on the recorded source inspections without reauditing the original publications.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Joint spread](../../claims/Yin_C_F0404_v1.md#statement) | Full conditional statement, uniformity, exceptional lists, all solution frames and tests, and both adjoints. |
| [Finding](#finding) | [Amplification](../../claims/Yin_C_F0404_v1.md#flat) | Complete argument starting with the eligible planes, arbitrary exceptional columns, row erasures and fixed-cap comparison. |
| [Finding](#finding) | [Source sites](../../claims/Yin_C_F0404_v1.md#forcing) | Mandatory sites, recurrence, projection count and the lower bound for all erasures. |
| [Finding](#finding) | [Gram determinant](../../claims/Yin_C_F0404_v1.md#choice) | Simultaneous cap, determinant comparisons, test transfer and probability. |
| [Finding](#finding) | [Arrays](../../tasks/Yin_T_F0013_v2.md#input-model) | Centering, variance, reflected entries, independence, (L-off) and (D-trunc). |
| [Finding](#finding) | [Compression](../../claims/Yin_C_F0399_v1.md#statement) | Physical space, compact tuple hypotheses and per-tuple uniformity. |
| [Finding](#finding) | [Common exceptional set](../../claims/Yin_C_F0399_v1.md#proof) | All three common input bounds, initialization with prescribed sites and the construction of the original compression. |
| [Finding](#finding) | [Rectangular estimate](../../claims/Yin_C_F0399_v1.md#flat) | Covariance gaps and groups, rank cost, drift and projected noise. |
| [Finding](#finding) | [Cross comparison](../../claims/Yin_C_F0399_v1.md#cross) | Real covariance, coupling, erasures, entropy and order of constants in dimension \(qd\). |
| [Finding](#finding) | [Burnside's theorem](../literature/CKMYZ26/Yin_U001.md#v2-support-spectrum-interfaces) | ArXiv v2, Lemma 5.3, p. 43, for the unital algebra of the irreducible complex tuple. |
