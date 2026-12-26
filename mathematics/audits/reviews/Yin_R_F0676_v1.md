---
author: Yin
---

# Independent review of the transpose error and the marked angles

## Finding

At 2026-12-26T21:48 UTC a separate Codex agent acting for Yin reviewed the complete statement and argument of [the fixed candidate](../../claims/Yin_C_F0672_v1.md#decision-angles-candidate) dated 2026-12-26T21:40 UTC.
The reviewer had no part in development and received the candidate, its specified mathematical inputs and the review instructions in isolation.
The review used the applicable rules and directly linked definitions and facts, without development discussions, strategies, author responses or prior review findings.

**Verdict.** The proof establishes (4), including the probability and moment assertions, the stated deterministic size restrictions and the singular example.
I found no unresolved step at the stated hypotheses.
The aggregate alternative in (7) applies to the two orientations of the coefficient tuple being tested, here \(H\).
The review covers the use of the fixed results below and the changes to their arguments.
The earlier results are inputs at the specified scopes.
The general Moore–Penrose problem remains outside this finding.

### Sparse equations and the two separate estimates

The common site unitary conjugates the finite output by its amplification, since the Moore–Penrose inverse transforms by the inverse changes of orthonormal coordinates.
The transformed arrays retain the [entry independence and truncation hypotheses](../../tasks/Yin_T_F0013_v2.md#input-model).
For the defect \(D_j\) with the exceptional diagonals masked, \(n^{-1}\log^+(\|D_j\|/\varepsilon_n)\to0\) almost surely.
Applying decreasing tolerances to tail suprema gives a deterministic subexponential majorant for the ratio.
The exceptional count admits the same choice of stages after division by \(n\).
Removing the diagonal of the masked defect costs at most twice its norm.
Restoring only diagonals below the new threshold on ordinary rows proves (5) with **all** columns retained.
The [ordinary site construction](../../claims/Yin_C_F0502_v1.md#ordinary) can start with the additional diagonal omissions by delaying each fixed stage to fit the count.
It still uses only diagonals and edges touching the reserved interval.
Conjugation preserves its exterior estimates, and \(W_j^{\mathsf T}-\sigma_j W_j=-\sigma_j(W_j-\sigma_j W_j^{\mathsf T})\).

For the actual [border](../../claims/Yin_C_F0621_v1.md#border) write \(E=UV^*\), \(K=\ker Q\), \(L_Q=\ker Q^*\).
Undoing the upper triangular changes leaves the last source zero, so projection onto \(K\) gives \(\pi_K U V^*u=0\) and hence \(V^*u=0\).
For a transpose column in reverse order one uses the invertible projection of \(\bar V\) onto \(\overline{L_Q}\) in the same way.
Consequently the physical columns solve the unbordered equations on every site, including the omitted ones.
In the changed coordinates the sources are the raw coordinate columns on \(O_1\).
The sum of the pure nonconstant output selectors, or the transposed sum of the input selectors on the opposite side, is a single fixed stable idempotent on each side.

For (6) use the rows \(\varepsilon\rho_\nu^\pm\) separately.
Restriction to \(O\) leaves only the permitted crossing columns and boundedly many source sites outside the reserved interval.
The ordinary scalar estimate controls every stable basis contraction there.
The decreasing quantile in the all-site estimate is at most that ordinary maximum because only \(o(n)\) sites are missing.
The full equations and fixed idempotents now give the extension to every required individual algebra element with loss \(e^{o(n)}\), also for zero right-hand bound.
This uses the growth condition even at the omitted sites.
Moving a sign from a letter to its coefficient and the corresponding substitution preserves the normalized spaces and the [spanning test for the aggregate condition](../../claims/Yin_C_F0657_v1.md#partial) with the full stable ideal of C0669 v2.

### The residual in the minimal equations

One simultaneous substitution exists since the two nonempty Zariski open sets of invertible substitutions at the same auxiliary order intersect.
The signed transpose of a substitution for one orientation gives a substitution for the other.
Restriction of normalized words preserves the number of noise factors.
On repeated copies the input action is identical on each copy.
Thus the equal-pair orbit for the trace has a fixed basis of rows of the form (8).
For such a row acting on \(\mathbb P_-b\), only indices \(r\) of the minus block contribute to the trace.
The result is \(\sum_\nu\rho_\nu^- (T')^-x_\nu^-\), even though the stacked copies contain cross terms.
The whole individual algebra estimate gives (9) for this finite basis.
No stable projection separating the two blocks is presumed.

After \(W_*\mathbb N_j=L_jV_*\), the residual norm is at most
\[
  \sqrt n\sum_{j>0}\|L_j\|
  \|(W_j-\sigma_jW_j^{\mathsf T})_{O,[n]}\|
  \max_i\|V_*\mathbb P_-b(i)\|\le e^{o(n)}L .
\]
This order of operations cancels \(\varepsilon\) before any unobserved coordinates need to be bounded.
Restricting the common system to \(O\) leaves crossing columns of the common letters.
In the finite row estimate the input is \(V_*b\), the observation is \(aV_*b\), and the sparse sites may first be omitted with their columns added to the free columns.
The quotient maps on the minimal equation outputs are bounded on regular compact sets.
The [successive kernel quotients](../../claims/Yin_C_F0623_v1.md#active) retain each stable observation, and their final recurrence uses the same residual bound with the sparse rows avoided.
This verifies the use of the proof of the ordinary scalar estimate with only the projected residual.
The argument for \(N^{\mathsf T}\) uses common letters \(W^{\mathsf T}\) and the two actual orientations interchanged.

### Directions and the two orders of testing

A direction violating the first bound of (10) restricts the allowed real \(T\) at each offset to an interval of diameter at most \(2L_n\varepsilon/|\omega-\sigma_*\bar\omega|\).
Its conditional probability is at most \(q_n\).
At \(\eta n^2\) such positions independence would bound the probability of satisfying all the entry bounds by \(\exp(-\eta a_*(1-q_n)n)\), whereas the full off-diagonal estimate preceding (5) gives probability tending to one.
The deleted positions are deterministic and have density tending to zero.

For a tested interior entry the initial probe spaces are fixed.
The rank variation of \(Q\) excludes at most \(2q\) values of \(T\) by a maximal nonzero minor.
At the generic width the determinant and adjugate argument has bounded degree since the variation has rank at most \(2(m+3q)\).
The [conditional polynomial bound](../../claims/Yin_C_F0629_v1.md#derivative) is applied before imposing invertibility, with the original identifications of the probe variables.
After adjoining component labels within each size, the integrated expected count of selected exceptions on a bounded disk is \(O(nq_n)\).
The simultaneous sampling implication allows the vectors to depend on those labels and the sample.
Padding by zeros off \(O_1\) only for sampling avoids any restriction on how many selected entries touch the deleted sites.
Where fewer than a quarter of the two-direction tests exceed the enlarged threshold, more than half the positions pass both tests.
This suffices for \(\eta=\delta/8\) after the deterministic pruning and the removal of sites outside \(O_1\).

The unit moduli give \(|v_{e1}-v_{e2}|=2|\operatorname{Im}(\omega_{e1}\overline{\omega_{e2}})|\ge 2e^{-b_n}\varepsilon\).
Writing \(D=n^C e^{b_n}\|p\|_X\) for the right side of (11), subtraction gives \(\varepsilon|U_{li}|\le e^{b_n}D\).
Thus \(\varepsilon |U_{il}|\le (1+e^{b_n})D\), while the paired sum is bounded by \((1+4L_n e^{2b_n})D\).
These estimates include \(D=0\) and leave no logarithmic cost depending on \(1/\varepsilon\).

Counting first sites gives at least \(\eta n/2\) with at least \(\eta n/2\) partners each.
For each such site the minus contraction is \(\sigma_*U_{li}\).
The first application of (7) inserts \(R_0\) and retains both individual weighted estimates, so (6) holds again on the selected first sites for each fixed ordinary second site.
On the transposed system \(L_0^{\mathsf T}\) is stable by transposing the output generators and the substitution.
Its insertion gives \(L_0 N_* R_0\) in the original order.
The first product after (S9) cancels the entire marked corner on the copies.
Transposing the minus scalar reverses both site and channel indices and leaves the factor \(\tau_a\).
This gives exactly the paired insertion and both weighted individual insertions, including unequal multiplicities, either self-pair sign and the unrestricted single term for a missing partner.
Coordinate expansion costs a polynomial factor since the degree and list are fixed.
No row and column variables have been separated in the norm.

### Comparison, convergence and the singular example

On the final common real complement the completion terms vanish and the initial inverse compresses to \(Z\).
Adding conjugate ranges and at most one more real dimension preserves \(o(n)\) codimension and allows even remaining site dimension.
The two cutoffs survive further common compression, and the ordinary products allow the additional lost indices.
For a pair the difference \(D_c^0-\tau_a(D_a^0)^{\mathsf T}\) is the compressed sum of \(\tau_a\sigma_j(M_j^a)^{\mathsf T}\) tensored with \(W_j-\sigma_jW_j^{\mathsf T}\).
The same formula covers a fixed point and the drift cancels.
Thus \(nL_n\) works eventually on each fixed regular compact region.
The [polynomial degrees](../../claims/Yin_C_F0628_v1.md#polynomial) and [normalization](../../claims/Yin_C_F0628_v1.md#joint) use the same level-independent exclusions.

Triangular repair at rank \(o(n)\) gives nullity \(o(n)\) on the final compression, hence also on the initial \(X\) since the dimension loss is \(o(n)\).
For a nonempty list this yields both rank inequalities in the mixed test.
The weighted ball has total norm at most two and transpose difference at most \(2\varepsilon_n\) per constrained orbit.
Its rank bound concerns the sum, so the fixed list gives \(\log K_b^\varepsilon=o(n)\) off vanishing area.
For an empty list \(K=1\).

Dividing the integrated count by the linear number of selected failures required by the sampling implication gives expected exceptional area \(O(q_n)\).
The area losses tend to zero almost surely under summability.
When only \(q_n\to0\) is assumed, every deterministic subsequence admits a deterministic further one with summable errors, which proves convergence in probability.
Countable exhaustion and the weighted comparison therefore give the claimed modes for the original eigenvalue probabilities, which are independent of the auxiliary choices.
The factor \(m\) in the comparison is removed by the normalization \(1/(mn)\).
The disk-centered kernel is continuous and uniformly bounded in each finite disk norm as a function of the pole on the sphere.
This gives the centered limits and all positive finite moments of the norm errors, and bounded continuous tests give the weak limit of the means.
Exact signed sizes with zero weight use the one-direction theorem separately.

In the example the first three transformed noise coefficients span the alternating matrices of order three and the drift is \(-z\) times the first.
Their images give strict expansion on lines and planes, and the drift relation rules out constant equivalence.
The even principal determinant polynomials of \(W_4\) are nonzero by a direct sum of invertible alternating pairs.
The odd nullity is therefore one almost surely, and \(S\) sends the embedded cokernel to vectors with nonzero first output component for every nonzero vector there.
The unrotated first matrix has expected squared Hilbert–Schmidt norm \(n-1\), so its norm is at most \(n^2\) eventually by summable tails.
The defect norm is at most \(2\varepsilon_n\) times this Hilbert–Schmidt norm.
The radius \(n^{-6}\) has mass \(O(n^{-11/2})\) on either line.
Either component supplies mass \(a_*/n\) eventually, and the angle has sine at least \(\varepsilon_n/2\).
A direction parallel to neither support line leaves at most two possible points at each offset, inconsistent with \(q_n\to0\).
A deterministic gauge preserves the angle, and the [separation test](../../claims/Yin_C_F0647_v1.md#statement) at unit site phases costs \((1-1/n)\sin^2\varepsilon_n\) for the compatible signing.
This verifies the failures of exact signing, the unweighted angle bound and positive separation at \(\varepsilon_n=e^{-n^2}\).

### Scope of the aggregate condition

The aggregate alternative does not transfer from \(H\) to unrelated coefficients in (7).
For example take \(D_{\rm out}=W_1+W_2\), \(Q=1\), \(C=B=0\), positive signs and \(\varepsilon_n=1\).
Start with independent centered real Gaussian strict upper entries of variance \(1/n\), rotating the first color by \(\mathrm i\) independently with probability one half per entry.
In the second color give each edge incident to \(n\) mass \(1-n^{-4}\) at zero and mass \(n^{-4}/2\) at each of \(\pm n^{3/2}\).
Use Hermitian reflection and set all diagonals zero except \((W_2)_{nn}=2\).
These edges have variance \(1/n\), with total contribution \(O(1/n)\) to the Lindeberg average.
Color one supplies both directions and spans the scalar noisy summand in both orientations of \(H\), the other summands being noiseless.
Every set of colors whose removal destroys spanning therefore contains color one.
At \(v_n=b_n=6\log n\) its contribution alone to each capped sum is \(3(1-1/n)\log n\) for cap \(3\log n/n\) eventually.
The first defect is polynomially bounded as above and the second is zero.
Yet for the different scalar tuple \(W_2-2I\), the homogeneous column \(e_n\) solves the equation almost surely eventually by summability of the probabilities \(O(n^{-3})\) of a nonzero incident edge.
Site \(n\) is omitted.
Taking this column on the plus side with row one, zero on the minus side and the stable identity multiplier gives (6) at \(L=0\) and violates the all-site estimate.
This distinction causes no gap in (4), whose applications use exactly the two tested physical orientations.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0672_v1.md#statement) | All hypotheses, both probability regimes, arbitrary positive scales, deterministic subsequences and exact signed sizes. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0672_v1.md#argument) | Complete proof of (4), its additional limits and the example. |
| [Finding](#finding) | [Scalar observations](../../claims/Yin_C_F0672_v1.md#paired) | Quantifiers of (5)–(7), both actual systems, fixed idempotents and uniformity for arbitrary rows. |
| [Finding](#finding) | [Projected equations](../../claims/Yin_C_F0672_v1.md#residual) | Full-site bounds, trace orbit, projected error (9), crossing columns and quotient estimates. |
| [Finding](#finding) | [Sampled derivatives](../../claims/Yin_C_F0672_v1.md#directions) | Pruning, simultaneous sampling, conditional exceptional area and (10)–(12). |
| [Finding](#finding) | [Two endpoint orders](../../claims/Yin_C_F0672_v1.md#both) | The two applications of (7), the products in (13) and all insertion coefficients. |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_F0672_v1.md#limit) | Common exclusions, determinant test, normalization and convergence. |
| [Finding](#finding) | [Singular example](../../claims/Yin_C_F0672_v1.md#example) | Alternating coefficients, laws, nullity, kernel mismatch, angular and separation tests. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Finite pseudoinverse convention, affiliated target and empirical normalization only. |
| [Finding](#finding) | [Common realization](../../claims/Yin_C_F0628_v1.md#statement) | Independent arrays, flag, completion, dimensions and free normalization. |
| [Finding](#finding) | [Paired coordinates](../../claims/Yin_C_F0653_v1.md#signed) | Algebraic transpose relations, stable selectors and simultaneous bases without sample signs. |
| [Finding](#finding) | [All-site spread, v2](../../claims/Yin_C_F0669_v2.md#statement) | Equations (2)–(4) for sparse sources, fixed idempotents and the aggregate alternative on each actual orientation. |
| [Finding](#finding) | [Conditional components](../../claims/Yin_C_F0668_v1.md#statement) | Mass, conditional interval tests, deterministic directions and the exact signed option. |
| [Finding](#finding) | [Ordinary estimate](../../claims/Yin_C_F0668_v1.md#scalar) | Equation (3) on each side and its proof with residual in the minimal equations. |
| [Finding](#finding) | [Omissions](../../claims/Yin_C_F0655_v1.md#physical) | Choice of ordinary and reserved sets with diagonal exceptions. |
| [Finding](#finding) | [Minimal rows](../../claims/Yin_C_F0622_v1.md#argument) | Equal row restriction and induced coefficient equations. |
| [Finding](#finding) | [Quotients](../../claims/Yin_C_F0622_v1.md#reconstruct) | Residual projection, finite evaluation and passage to the last quotient. |
| [Finding](#finding) | [Orbit](../../claims/Yin_C_F0631_v1.md#balanced) | The normalized word description of the least equal row pair. |
| [Finding](#finding) | [Mixed test](../../claims/Yin_C_F0667_v1.md#statement) | Finite list, shared variables, weighted directions, determinant bound and rank test. |
| [Finding](#finding) | [Initial inverse](../../claims/Yin_C_F0659_v1.md#slots) | Border transversality, physical sources and fixed stable idempotents. |
| [Finding](#finding) | [Entry derivative](../../claims/Yin_C_F0668_v1.md#transfer) | Formula (5) and the bounded lists in each identified monomial. |
| [Finding](#finding) | [Sampling](../../claims/Yin_C_F0668_v1.md#sample) | Simultaneous implication before division by the angle, including threshold zero. |
| [Finding](#finding) | [Conditional exceptions](../../claims/Yin_C_F0668_v1.md#conditional) | Generic width, derivative bounds, coefficient norm and integrated counting. |
| [Finding](#finding) | [Corner product](../../claims/Yin_C_F0653_v1.md#recovery) | The first product following (S9) and the two stable multipliers. |
| [Finding](#finding) | [Weighted comparison](../../claims/Yin_C_F0666_v1.md#statement) | Hypotheses of (3), rank and ball conventions, local powers and weak consequence. |
| [Finding](#finding) | [Singular indices](../../claims/Yin_C_F0653_v1.md#cutoffs) | Original inverse in paired coordinates and persistence under further compression. |
| [Finding](#finding) | [Ordinary products](../../claims/Yin_C_F0627_v1.md#ordinary) | Singular tails and products after sublinear exclusions. |
| [Finding](#finding) | [Middle inverse](../../claims/Yin_C_F0628_v1.md#middle) | Equality on the final common complement, including the kernel corrections. |
| [Finding](#finding) | [Rank repair](../../claims/Yin_C_F0667_v1.md#arrays) | Initial nullity, positivity of the testing norms and compression of perturbations. |
| [Finding](#finding) | [Subsequences](../../claims/Yin_C_F0664_v1.md#limit) | Exhaustion and passage from auxiliary variables to the original probabilities. |
| [Finding](#finding) | [Centered potentials](../../claims/Yin_C_F0510_v1.md#centering) | Uniform disk bounds, continuity and the weak limit. |
| [Finding](#finding) | [Alternating realization](../../claims/Yin_C_F0642_v1.md#example) | Coefficient and kernel calculations only, with the new entry laws checked separately. |
