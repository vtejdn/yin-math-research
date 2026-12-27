---
author: Yin
---

# Independent review of Moore–Penrose convergence with shifted transpose defects

## Finding

At 2026-12-27T06:07 UTC an isolated agent outside proof development reviewed the whole [statement](../../claims/Yin_C_F0698_v1.md#statement) and [argument](../../claims/Yin_C_F0698_v1.md#argument) in the revision identified by the [candidate decision](../../claims/Yin_C_F0698_v1.md#decision-shifted-samples-candidate).
The initial inputs were that fixed candidate, the specified Task and model, its listed fixed dependencies and necessary linked definitions and estimates.
No previous findings or development materials were supplied or consulted.
I checked the cited results and the applicable parts of their arguments at the interfaces used here.
I found no missing substantive source for these steps.
This review takes the underlying free determinant, singular law and ordinary array results as inputs at their cited scope and does not re-audit their external sources.

The proof supports all stated conclusions, with **one local sign typo** in the sentence following (2).
For the defined \(F_j\), the actual transpose minus the second evaluation has channel coefficient \(A_j^{\mathsf T}\) times the site matrix
\[
  W_j^{\mathsf T}-\sigma_j W_j-(1-\sigma_j)t_j I_n=\sigma_j F_j .
\]
Thus the term to add is \(\sum_j \sigma_j A_j^{\mathsf T}\otimes F_j\).
The factor matters for a negative sign and a nonzero defect.
The rank bound \(\sum_j d\,\operatorname{rank}F_j=o(n)\) and the inclusion of the ordinary range in the translations hold for either sign of each summand.
The exchange identities use actual inverse differences and the signed changes of individual entries.
Correcting this sentence in place suffices.
I found no further gap and no change needed to the construction, dependencies or asserted scope.

### Shifts, equations and the initial inverse

Changing one independent upper row group gives rank cost at most two, also after minimization over the scalar.
Concentration and the Lipschitz property of finite maxima and minima in the supremum norm therefore give the deterministic sign choice, with constant signs on a further subsequence.
The [shift and median test](../../claims/Yin_C_F0697_v1.md#statement) then provides real deterministic shifts tending to zero, zero for positive signs.
This covers the [repeated Jordan example](../../claims/Yin_C_F0689_v1.md#realization) with two negative signs and shifts \(e^{-\kappa n},0\), without imposing its separate pure-unit prescription.

The deterministic median ranges, their conjugates and the random endpoint axes on \(O\) contain every restricted error above.
Terms from \(T\) use the ordinary omitted columns in both orientations.
The [ordinary preparation](../../claims/Yin_C_F0680_v1.md#statement) allows the endpoint rule since membership on the reserved interval uses only incident edges and auxiliary data.
One can choose \(T\) without the tested probes, then add them masked to vanish on that interval for the primary test.
The operator test uses the same \(O_1\) without these probes.
Taking the fixed positive switching fractions sufficiently late allows \(m_n\gg n^{3/100}\).
No estimate multiplies a small defect norm by a potentially large solution.

The original unbordered pencil has sublinear nullity uniformly by triangularity and the [compact cover argument](../../claims/Yin_C_F0626_v1.md#variables) applied before changing channels.
The transpose and (2) inherit it by rank comparison.
For equal widths the same transverse columns and changes give the actual inverse differences.
In the [middle equations](../../claims/Yin_C_F0694_v1.md#sources), the first source correction is perpendicular to \(\ker Q\) and the last unknown in \(\ker Q^*\) disappears after the common site projection.
This identifies the compression of the initial \(X\) with \(Z\).
The complementary constant square has sublinear nullity by its fixed diagonal laws, triangularity and the sublinear costs of completion and site deletion.
The whole inverse sends the kernel of its active compression injectively into the kernel of that complementary square.
Since a further compression cannot increase rank, this gives \(\dim\ker X=o(n)<|O_1|\) and rank at least \(2a\) eventually when \(a>0\).

### Channel products and the two changes

Use the flip on the [shifted tuple](../../claims/Yin_C_F0694_v1.md#selectors) before passing to (2).
Subtracting a common linear combination of noises from the drift preserves the normalized spaces by the [substitution identities](../../claims/Yin_C_F0653_v1.md#flip).
The substitution ratio tends to identity with bounded polynomial inverse, preserving a positive noise count in the expression for \(P\).
The [repeated marker](../../claims/Yin_C_F0694_v1.md#words) and [finite lists](../../claims/Yin_C_F0694_v1.md#lists) therefore give bounded expressions for \(K,R,\Phi(L)\) through \(P\), including at collisions.
The factorization \(T'P=(T'D_*)P T_*\) verifies the output condition using the corner inverse and a bounded input action \(T'D_*\).
These checks use the word expressions even where the evaluated lists lose rank.

On each of the [two cuts](../../claims/Yin_C_F0697_v1.md#cuts), both retained candidates pass the same median test.
Resolving discarded marks fixes the endpoint set, omissions and availability before the surviving independent marks.
The drives in (6) use the same scalar \(\bar d_l\) on both inverse orientations, with disjoint nonempty supports giving stretch at least \(1/(3n)\).
Transposing the second identity response and using \(d_l=\sigma\bar d_l\) gives \(\sigma A(K^-)^{\mathsf T}\), while the first gives \(K^+A\).
The extra \(2d^2\) rows concern the two secondary leaves.
The [reverse count](../../claims/Yin_C_F0696_v1.md#reverse) applies on the actual alternative with the common equations fixed there before choosing the secondary row.
For each fixed assignment the selected edge records lie outside the fresh rectangle and the endpoint sets cost \(e^{o(n)}\).
Dropping eligibility and degree restrictions after bounding the exchange weight costs at most \(n^2 C(n b_n)^{-1}(b_n/n)=C\) per selected row, using distinct required marks.
The rectangle retains the original entry laws in this bound.

In the [Boolean calculation](../../claims/Yin_C_F0664_v1.md#derivative) the excluded common forms depend on the alternative quadratics, while the bounded deletions may vary by exchange.
The two resolvent identities retain the \(K^-\) term with the preceding sign and the \(K^+\) term with sign from \(\bar d_{il}=\sigma d_{il}\).
This gives exactly \(\sigma z_{\alpha,l}^{\mathsf T}\mathcal J N K N z_{\alpha,h}\) per occurrence in (7).
Both terms use one direction, and the bound concerns the sum with the actual coefficients \(p_\alpha\).

### Selection, probes and level-independent exclusions

For every row combination the masked sources are translations, so the [product estimate](../../claims/Yin_C_F0695_v1.md#statement) gives (8) with \(R\).
The [volume selection](../../claims/Yin_C_F0643_v1.md#sites) allows padding and rank zero.
Applying (8) on the represented positive fraction and extending the functional in the maximum norm gives a single representation of each \(P^\mu\) across all occurrences and both orientations.

The [degree bounds](../../claims/Yin_C_F0694_v1.md#degree) allow one common clearing factor for the heights, with no conjugated level and degree \(O(n)\) also for the fixed minors and the \(s+1\) inverse factors of (7).
The [oscillation bound](../../claims/Yin_C_F0500_v1.md#oscillation) costs \(O(n^{1-1/400}/w_0)=o(1)\) after integration, and \(w_0/g_0\to0\).
A residue modulus above \(2q(h_2+1)\) makes compared widths equal on the relevant stars.
The [positive section](../../claims/Yin_C_F0664_v1.md#positive) uses the fixed primary degree \(2dh_2s\) and a positive fraction of tuples before the choices of reverse tolerance and leaf fraction.
With this order the [return estimate](../../claims/Yin_C_F0630_v1.md#returns) gives a common base, a logarithmic pool and order \(n b_n\) distinct pairs.
After division by a changed weight and the area estimate, the [coordinate test](../../claims/Yin_C_F0635_v1.md#statement) uses the whole scalar line, parameter \(-t-9g_0\) and both small exponents \(1/100\).
Its error \(e^{t+19g_0}\) fits (9).
The candidate ratios and possible individual spaces can be listed before the probes.

Averaging the lost area first supplies a successful half, without requiring simultaneous disk success for every tuple.
For (11) use one vector of independent groups, with the rows as free parameters.
The filter exponent \(l_n g_0\) dominates \(O(n\log n)\).
Killing the \(V'\) component adds at most \(\dim V'\) to the codimension.
Then \(k'+1\le m_n\) and \(k'\log n=o(g_0)\), so the binomial cost of the [sparse operator test](../../claims/Yin_C_F0695_v1.md#operator) fits (12).
The resulting spaces use the unprobed translations and are common to the varying maps.
Intersection of the projected small singular subspaces and the joint primary representation give (13).
Summing the selected spaces and their conjugates costs at most \(k_n n^{6/100}(1+\log n)^{O(1)}=o(n)\).

In each occurrence \(p_\alpha\) omits its two groups.
The exchange \(\mathcal J\) supplies the opposite group to the one restored by the leaf, since \(N K N R\) and \(\Phi(L)\) preserve orientations.
The two [coefficient recoveries](../../claims/Yin_C_F0655_v1.md#interpolation) thus use square-free polynomials even for different roles across monomials.
Only boundedly many menu spaces enter \(E_\circ\).
For each possibility the leading output span has dimension \(O(l_n)\) and can be fixed before probing.
The second recovery pays \(O(n\log n+l_n g_0+k_n)=o(k_n g_0)\) in logarithmic cost.
Projecting further off \(E_*\) kills every selected space, and the operator bounds outside the leading span control the discarded terms.
This avoids any independence assumption on \(E_*\).
The [bilinear identity](../../claims/Yin_C_F0694_v1.md#bilinear) gives the derivative on \(X\) with the first endpoint restricted, and the flip gives the other order.
The [finite menu](../../claims/Yin_C_F0648_v1.md#polynomials) excludes the intermediate leading spans and is independent of the floor, so continuity from above applies also when the polynomial norm is zero.

### Determinants and limits

The [derivative test](../../claims/Yin_C_F0690_v1.md#statement) applies on the initial balls with the two half coefficients and rank \(2a\).
Real site inclusion preserves transpose, norms and ranks, and the rectangular determinant identity transfers the bounded-rank maximum to \(Z\).
For the [moving stack](../../claims/Yin_C_F0694_v1.md#stack) the fixed physical and adjoint equations use the original Hermitian letters.
The channel expansion (17) and \(L_t C_t=I_a\) give the right witness and the conjugated left observation through \((C_t L_t)^{\mathsf T}\).
The penalty inverse for the varying domain uses only polynomially many signs of degree \(O(n)\) in a fixed number of parameters.
Further common site compression decreases singular values for each similarity.
The geometric rank reductions therefore cost \(o(n)\), including \(O((1+g_0)\log n)\) at the final logarithmic rank.

Exact signs are needed in the [represented center](../../claims/Yin_C_F0694_v1.md#algebra) only between real site complements, where every defect vanishes.
With \(p=m+q\), the [complementary expansion](../../claims/Yin_C_F0694_v1.md#polynomial) retains the original entries elsewhere, with at most \(2p\dim E\) exceptional incidences per permutation and bounded flag length.
Thus its level degree remains \(O(1+p\dim E)\).
The moving changes have unit diagonal determinants relative to the fixed normalization.
The [ordinary products](../../claims/Yin_C_F0627_v1.md#ordinary) and [determinant identities](../../claims/Yin_C_F0627_v1.md#assembly) apply on the original samples, including the empty active case.

The deterministic further subsequences with summable losses give convergence in area up to a level-independent scalar on each path.
The [centered kernel](../../claims/Yin_C_F0510_v1.md#centering) gives a uniform local \(L^2\) bound after subtracting the unit disk mean.
An unbounded residual scalar along a subsequence would contradict convergence in area to a finite function, so uniform integrability gives local \(L^1\) convergence after the indicated scalar subtraction.
Applying \((2\pi m)^{-1}\Delta\) to \(n^{-1}\log|\det(R_n-z)|-c_n\) recovers the empirical probabilities, and the limiting Brown measure has full mass.
The measures use only the original arrays, so the subsequence criterion applies in every coupling.
Bounded tests yield the mean limit, and bounded continuity of the centered kernel into each finite disk norm gives all asserted positive moments.
This establishes the probability result under (1), with no general almost sure conclusion or completion of Axis B.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0698_v1.md#statement) | Both sign formulations, singular samples, all weak and centered potential conclusions and their limits. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0698_v1.md#argument) | Whole proof from preparation through the original probability laws, with the local sign correction following (2). |
| [Finding](#finding) | [Candidate inputs](../../claims/Yin_C_F0698_v1.md#decision-shifted-samples-candidate) | Fixed supports and dependencies at the declared uses, including the moving maps, two products, common exclusions and rank reductions. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular evaluation question and scope of the probability conclusion only. |
| [Finding](#finding) | [Array model](../../tasks/Yin_T_F0013_v2.md#input-model) | Within-size independence, normalization, (L-off), (D-trunc) and arbitrary coupling over sizes. |
