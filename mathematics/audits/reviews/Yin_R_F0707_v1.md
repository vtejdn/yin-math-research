---
author: Yin
---

# Independent review of Moore–Penrose convergence with finitely many diagonal shifts

## Finding

At 2026-12-27T06:36 UTC I found the full argument of [Yin_C_F0703_v1](../../claims/Yin_C_F0703_v1.md#statement) valid at its stated scope, including the example.
I reviewed the candidate dated 2026-12-27T06:32 as an isolated agent who took no part in its development.
I received the fixed candidate, its indicated Task scope and fixed mathematical inputs, and followed the necessary linked definitions and estimates.
I used no development discussions, proposed defenses or prior review findings.
I checked the new argument and its uses of the cited results, taking the unchanged results at their stated scopes.
I found no missing substantive source for these steps and did not re-audit the earlier results throughout their own dependency chains.

The conclusion concerns every size, weak convergence in probability, weak convergence of the means and the stated centered potential norms and moments.
It requires a fixed bound on the number of values per letter and noise on every strict factor, including constant types.
The one-value case with noiseless factors follows separately from the scalar result.
This finding leaves open the unrestricted singular evaluation question and supplies no almost sure conclusion under arbitrary cross-size coupling.

### Conditioning and the example

The deterministic unitary conjugation preserves the entry hypotheses and conjugates the finite evaluation, including the pseudoinverse.
The finite diagonal test applies to the minimum over signs and to sample-dependent corrections.
Its reduction first realizes the same marginal laws with independent sizes, then conditions on the entire diagonal sequence.
The strict upper entries keep their joint product law.
On each admissible diagonal path and from each subsequence, the finite sign list and the proportions of at most \(h^g\) cells admit the required further subsequence.
Reassigning the vanishing cells costs rank \(o(n)\) and leaves all actual entries intact.

The conditional diagonal truncation bound for \(V_j\) follows from that for \(W_j\) with an upper bound twice the old truncated average plus \(2\max_r |t_{r,j}|^2\).
In the common preparation the large diagonal sites can include those of both arrays, since their union is determined by the conditioned data and has size \(o(n)\).
The cross columns into the omitted sites are identical.
On ordinary sites the deterministic median ranges and the coordinates of the failed endpoints contain the full defect ranges even on unbounded inputs.
Exposing endpoints before the retained marks works because both candidates at each retained edge pass.
The simultaneous tests can therefore be imposed under the original conditional law before choosing a positive section.

In the example the upper entries satisfy the variance and Lindeberg tests and the diagonal truncated average is at most \(e^{-2n^2}\).
At negative sign the defect of \(x\) is minus twice its diagonal, so a scalar leaves at least \(\lfloor n/2\rfloor\) nonzero entries.
At positive sign the independent-copy mismatch probability is \(1/2\) on every strict upper pair.
Deleting \(o(n)\) sites leaves order \(n^2\) total mismatch, contradicting the necessary disjoint-square test even with arbitrary diagonal corrections.
This comparison is confined to the given gauge.
The numerator has \(2r-1\) scalar noisy layers and a final two-dimensional layer.
The two noise matrices separate a line with both coordinates present, and on an axis the drift provides the missing direction.
The denominator and its adjoint have a noisy scalar factor, with zero free kernel by the semicircular law and a nonzero finite kernel in odd order by skew symmetry.

### Common products and the determinant comparison

The identity \(W_j^{\mathsf T}=T_j+\sigma_j V_j+\sigma_j F_j\) gives the claimed sign of the error before the simultaneous channel changes.
The noisy strict factors of the three groups and their transposes permit both identities of the common product estimate near zero shifts.
The same input and output changes on every class conjugate the two identities on their respective sides.

For an inverse block \(F_{s,ab}\) of class \(s\), the right identity in class \(r\) gives
\[
 F_{s,ab}N_{r,0}=\sum_{j>0}(F_{s,ab}N_j)(K'_{r,j}N_{r,0}).
\]
Each parenthesis on the right is an input expression because the terminal blocks of \(K'_{r,j}\) are from class \(r\).
Subtracting the formula for the first drift gives the enlarged generators when \(s=1\).
Conversely \(\mathcal U_1^{-1}\mathcal U_r\) belongs to the amplified enlarged algebra and tends uniformly to identity on regular compacts.
Its characteristic polynomial gives a bounded inverse there.
Multiplying on the right by \(\mathcal U_1^{-1}\) and taking blocks recovers both the terminal blocks and, after right multiplication by a noise, the individual generators.
Here boundedness of \(T'\) in the conversion means a bounded expression on the specified list.
A bound on the numerical operator norm alone would not justify this step.
Every multiplier actually used has the required expression.

The first drift gives the same selector and invertible active direction by continuity, with the original noise repeated in each term.
The new generators can occur in the right multiplier.
Flipping reverses the order, preserves the additional zero auxiliary slots and contributes \(\sigma_j^2=1\).
The finite polynomial module construction includes all these generators and bounds products and flipped words before evaluation, including at a collision of shifts.
On each orientation separately the extra coefficients are linear combinations of the old noises, with the signs absorbed on the minus side.
This verifies the fixed individual ideals for the moving source maps and the stack test on the original letters.

On the final real site complement the defect and completion corrections vanish between the inclusions.
The compressed letters have their exact transpose signs and the compressed class projections are real symmetric contractions.
Only their linear contributions enter the center.
The doubled identification therefore gives a symmetric algebra element with the required coefficient tails.
The plus representation and its flipped transpose still recover both orientations.
The triangular changes preserve each diagonal layer, so the retained singular products and the canceling factors \(|\det J_*^+|^{N/2}\) in the volume comparison are unchanged in form.
The two bounded comparisons of balls and the common sufficient sublinear rank apply with a fixed number of coefficients.
With no active layers the empty comparison already suffices.

The complementary permutation count bounds all downward steps by the exceptional axes and hence bounds the upward steps by a fixed multiple of their number.
The remaining entries of the complementary terms are on level-independent constant layers.
For \(u=1+(m+q)\dim E\) the inverse polynomial and the cleared level coefficients still cost degree \(O(u)\).
The fixed lists use only bounded-degree channel formulas with the shifts as scalars.
The numerical basis of the algebra enters neither the level polynomials nor their norm domains.
A rank \(k\) increment contributes at most \(O(k)\) factors in the determinant minors.
This gives the same \(O(n)\) level degree and the same centered comparison for the original completion.

### Actual responses, degrees and limits

The physical inverse uses the full original array and the same transverse borders at equal widths.
On all sites the system in (3) differs by rank \(o(n)\) from the direct sum of the actual unbordered pencil and its transpose.
Triangularity gives the requisite full nullity bound, and the complementary constant square gives the initial active inverse bound even with sublinear site exclusions.
The ordinary equations for the doubled columns have the indicated class drifts on the left.
No drift enters a changing edge.

Write \(d=m+3q\).
The response test uses order \(2d\), hence \(4d^2\) scalar coordinates besides the common conditions, allowed deletions and \(2d^2\) additional leaf equations.
The disjoint groups have least stretch at least \(1/(3n)\).
The target \(K\) has bounded list coefficients, giving cost \(e^{129(\log n)^3}\).
The leaf records are old data off the fresh rectangle and the partition adds no parameter per row.
The reverse estimate retains the present-mark factor \(b_n/n\) against the weight \(O(1/(n b_n))\) for each of at most \(n^2\) ordered choices.
In the two resolvent identities the prescribed left response supplies \(\sigma_j A_j(K^-)^{\mathsf T}\), while the right response supplies \(K^+A_j\) with the reverse edge weight \(\sigma_j d_{il}\).
This gives the same common sign in the two terms.

For the primary estimate the probes belong to the translations.
The full scalar row test controls the rows after applying \(R\) at all sites from observations on any prescribed positive fraction, using a class meeting the observed set in at least its size divided by the number of classes.
For the secondary operator estimate the probes are absent from the translations.
The right sides have fixed channel coefficients at every site and \(p=I\) works on the full terminal list.
Thus each observation pair has a space independent of level, probes and weights.
For fixed tolerances the resulting positive fractions can be chosen before the finite recovery systems.
The summed dimension costs \(O(n^{6/100}(1+\log n)^C)=o(n)\) including disks, menus and probe tuples.

For pairing degree \(s\) and \(h_2\) primary centers the cleared height lists keep primary degree at most \(2d h_2 s\) by the star ranks at equal width.
The fixed-width minors and derivative numerators have level degree \(O(n)\).
The shifts, labels and channel lists are fixed on each cube.
In each occurrence the exchange matrix pairs opposite orientations and all three multipliers preserve orientations.
The weight and its evaluation therefore retain respective degrees \(2s-1,2s\) with each probe group occurring at most once.
The two recoveries and the finite-menu removal of the floor apply to both endpoint orders.

With \(g_0=n/(\log n)^6\) the resulting \(400g_0\) logarithmic derivative cost is \(o(n/\log n)\).
The bounded-rank test first applies to the initial inverse with either endpoint restricted.
The real site inclusion then preserves transpose, rank and norm, giving the same determinant bound on the final compression.
The stack reduction down to logarithmic rank and the remaining \(O((1+g_0)\log n)\) cost yield \(\log K_r=o(n)\) at the sufficient rank.
Along the further almost sure subsequences, the centered local square bound controls the additive constants in the area limit and gives local \(L^1\) convergence after the comparison constants are removed.
Taking the distributional Laplacian and dividing by \(2\pi m\) recovers the limit with masses \(1/(mn)\).
Full limiting mass gives weak convergence.

The conditional subsequence criterion is pointwise in the diagonal sequence, so dominated convergence of conditional failure probabilities requires no measurable choice of subsequences.
This recovers the original one-size laws under every coupling.
Bounded continuous tests give the mean limit.
The map \(y\mapsto \log|\cdot-y|-\log^+|y|\) is bounded and continuous into every indicated local disk space \(L^v\).
Subtracting its unit disk mean removes the scalar offsets and leaves uniformly bounded error norms, giving every stated positive finite moment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Claim](../../claims/Yin_C_F0703_v1.md#statement) | Full finite-label hypothesis, strict factors, inverse conventions, normalizations and all four convergence assertions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0703_v1.md#argument) | Whole proof from diagonal conditioning to the original marginal laws. |
| [Finding](#finding) | [Example](../../claims/Yin_C_F0703_v1.md#example) | Both signs in the fixed gauge, strict numerator flag and odd-order singularity. |
| [Finding](#finding) | [Labels](../../claims/Yin_C_F0703_v1.md#labels) | Choice of conditional paths, omissions and signed changes. |
| [Finding](#finding) | [Enlarged tuple](../../claims/Yin_C_F0703_v1.md#algebra) | Both inclusions and uniform expression bounds for the two spaces. |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_F0703_v1.md#comparison) | All five changes to the determinant and stack estimates. |
| [Finding](#finding) | [Observations](../../claims/Yin_C_F0703_v1.md#observations) | Full response, recovery, degree, probability and limit arguments. |
| [Finding](#finding) | [Task F0012 v4](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular evaluation problem and mass convention only. |
| [Finding](#finding) | [Scalar criterion](../../claims/Yin_C_F0698_v1.md#statement) | Array assumptions, finite and free inverses, and the one-value case. |
| [Finding](#finding) | [Disjoint square](../../claims/Yin_C_F0701_v1.md#off) | Necessary copy-mismatch estimate under arbitrary diagonal corrections. |
| [Finding](#finding) | [Finite diagonal test](../../claims/Yin_C_F0701_v1.md#statement) | Choice of signs, finite partition and vanishing shifts. |
| [Finding](#finding) | [Conditional arrays](../../claims/Yin_C_F0701_v1.md#reduction) | Omissions, translations, candidate exposure and return to one-size laws. |
| [Finding](#finding) | [Signed coordinates](../../claims/Yin_C_F0694_v1.md#selectors) | Three groups, auxiliary substitutions, pure selector and simultaneous changes. |
| [Finding](#finding) | [Common products](../../claims/Yin_C_F0702_v1.md#statement) | Class proportions, uniform data, identities and the full input and terminal lists. |
| [Finding](#finding) | [Conversions](../../claims/Yin_C_F0702_v1.md#words) | Noisy-factor criterion, left and right identities and conversion of terminal blocks. |
| [Finding](#finding) | [Determinant test](../../claims/Yin_C_F0694_v1.md#statement) | Ordinary assumptions, coefficient balls and target comparison. |
| [Finding](#finding) | [Repeated noise](../../claims/Yin_C_F0694_v1.md#words) | Active invertibility and preservation of two original marks under right multiplication. |
| [Finding](#finding) | [Empty comparison](../../claims/Yin_C_F0627_v1.md#assembly) | No active layers and no inverse remainder. |
| [Finding](#finding) | [Finite lists](../../claims/Yin_C_F0694_v1.md#lists) | Polynomial generation, two map spaces and bounded products. |
| [Finding](#finding) | [Paired algebra](../../claims/Yin_C_F0694_v1.md#algebra) | Doubled representation, anti-involution, compressed center and tails. |
| [Finding](#finding) | [Retained products](../../claims/Yin_C_F0694_v1.md#tails) | Triangular inverse, interlacing and volume factor. |
| [Finding](#finding) | [Comparison of balls](../../claims/Yin_C_F0694_v1.md#comparison) | Uniform rank choice and removal of the doubled coordinates. |
| [Finding](#finding) | [Complementary minors](../../claims/Yin_C_F0694_v1.md#polynomial) | Balance, inverse degree and line degree. |
| [Finding](#finding) | [Level dependence](../../claims/Yin_C_F0694_v1.md#degree) | Fixed domains, common denominators and comparison (16). |
| [Finding](#finding) | [Stack bound](../../claims/Yin_C_F0694_v1.md#stack) | Original Hermitian equations and simultaneous control with moving channel maps. |
| [Finding](#finding) | [Source maps](../../claims/Yin_C_F0694_v1.md#sources) | Individual ideals, slot expansion (17) and projected inverse. |
| [Finding](#finding) | [Initial inverse](../../claims/Yin_C_F0698_v1.md#inverse) | Actual borders, rank and nullity bounds and both endpoint orders. |
| [Finding](#finding) | [Scalar proof](../../claims/Yin_C_F0698_v1.md#argument) | Common preparation and the parts reused under the new substitutions. |
| [Finding](#finding) | [Two responses](../../claims/Yin_C_F0698_v1.md#observation) | Leaf constraints, resolvent signs and the scalar observation. |
| [Finding](#finding) | [Class prescription](../../claims/Yin_C_F0702_v1.md#response) | Drift images, old data, response cost and two-leaf average. |
| [Finding](#finding) | [Primary rows](../../claims/Yin_C_F0698_v1.md#primary) | Full row estimate and simultaneous selection. |
| [Finding](#finding) | [Recovery](../../claims/Yin_C_F0702_v1.md#rest) | Positive fractions, sparse tests, full terminal list and dimension cost. |
| [Finding](#finding) | [Weighted operators](../../claims/Yin_C_F0698_v1.md#transfer) | Menu spaces, common force coefficients and bounds (13). |
| [Finding](#finding) | [Disk selection](../../claims/Yin_C_F0698_v1.md#selection) | Section order, width, degrees and reverse weights. |
| [Finding](#finding) | [Probe coefficients](../../claims/Yin_C_F0698_v1.md#coefficients) | Both shared-variable recoveries, fixed menu and removal of the floor. |
| [Finding](#finding) | [Limit](../../claims/Yin_C_F0698_v1.md#comparison) | Rank transfer, almost sure subsequences, area convergence and unit mass. |
| [Finding](#finding) | [Centered kernel](../../claims/Yin_C_F0510_v1.md#centering) | Continuity and boundedness in every local finite disk norm. |
