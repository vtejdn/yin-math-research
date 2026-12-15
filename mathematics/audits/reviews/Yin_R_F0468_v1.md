---
author: Yin
---

# Independent review of finite tree obstructions to determinant limits

<a id="finding"></a>
## Both determinant obstructions

At 2026-12-15T22:23 UTC I independently reviewed the complete [F0464 v1 candidate](../../claims/Yin_C_F0464_v1.md#decision-trees-candidate) dated 2026-12-15T22:21 UTC for Yin.
I was the reviewing agent in a separate context and took no part in developing the proof.
I formed the initial findings from the candidate, the two Task contracts and the necessary mathematical inputs before consulting the reviews of those inputs.
I received no development dialogue, strategy notes or proposer defenses.
Both constructions and their stated affine and scalar consequences hold under the finite witness hypothesis.
This finding covers the Claim only and leaves the two exploratory Tasks open.

### Tree representations and laws

The map sending each original site to its normalized copy indicator is isometric by disjointness.
For a parent at depth \(j\) and child at depth \(j+1\), one edge from the parent gives \(a b^{-(j+1)/2}\) on each child copy.
The \(b\) edges back to a parent copy give \(b(a/\sqrt b)b^{-(j+1)/2}=a b^{-j/2}\).
Together with the copied diagonals this intertwines every color, hence every word in its original order.
Tensoring with the channel identity transports a nonzero kernel vector even for a nonselfadjoint polynomial.
Zero entries to the complement give the same intertwining in the full tuple.

At each fixed stage the signs have equal masses, and each color has \(n\mathbb E|W_{j,uv}|^2=s_j+p_{j0}a_{j0}^2=1\) above the diagonal, including unused colors.
Arbitrarily small positive symmetric masses on the finite set of nonzero diagonal prescriptions meet both constraints.
Splitting at one gives the \(2/k\) bound for every normalized diagonal moment of order \(0<r\le k\).
The deterministic upper bound \(1/k\) on normalized strict uppers makes every fixed Lindeberg tail eventually zero, and the order-two diagonal bound gives (D-trunc).
The latter estimate concerns normalized entries and makes no uniform raw variance assertion for general prescribed diagonals.

### Components and coupling

For \(v\) vertices each injection realizes the prescribed component with probability at least \(c n^{1-v}(1-D/n)^{C n}\), with \(D=\max_j d_j\) and fixed stage constants.
The last factor is bounded away from zero for large \(n\).
Dividing the expected injection count by \(v!\) gives a linear lower bound even for repeated prescriptions, automorphisms or a single vertex.
Changing one strict upper affects at most two components before and at most two after the edit, so the absolute count change is at most two.
Conditional on the past, the expected count as a function of this entry differs from its value at zero by at most two and only on a set of probability at most \(D/n\).
Its variance is therefore at most \(4D/n\).
The diagonal oscillation is at most one.
The resulting \(O_k(n)\) bound on total conditional variance gives the displayed exponential estimate by iterating the centered one-step bound \(1+2t^2\operatorname{Var}(\cdot\mid\text{past})\).

All requirements on \(N_k\) hold on an entire tail for each fixed finite stage.
No uniform lower bound on the occurrence constants over stages is needed.
Summing the marginal failure bounds \(e^{-\sqrt n}\) gives eventual success of the current stage under each coupling.
Every fixed list item then occurs eventually on this same event, with no common starting size required for an infinite list.

### Perturbation and absolute moments

The disk law has second absolute moment \(1/n\), so centering and independence give the required variance after rescaling.
The entrywise construction preserves independence and identical laws within each entry class and supplies a joint density in all real Hermitian coordinates.
The noise has normalized diagonal magnitude at most \(1/\sqrt n\) before multiplication by \(\eta_n\).
All fixed positive diagonal moments still vanish, and for zero-diagonal witnesses the final raw diagonal magnitude is at most \(\eta_n\le1/n\).

At each size, compactness of the noise support and finiteness of the atomic support allow one positive deterministic scale for all stage items and all successful outcomes at the given tolerance.
The polynomial null-set argument applies in real coordinates as soon as one Hermitian substitution has nonzero determinant.
The exceptional null sets over sizes and list indices have null union.
Both assertions use only size marginals, so the conclusion also holds for any coupling of the perturbed laws.
Entries of size \(O(n)\) give operator norms \(O(n^2)\) per color.
For a fixed item of degree \(h\) and any \(p>0\), the determinant root to power \(p\) thus has expectation bounded eventually by \(e^{-p b_n}+C_{i,p} n^{2hp} e^{-\sqrt n}\), which tends to zero.

### Free comparison and source scope

A shrunk source space would force positive kernel trace by the dimension deficit, so free injectivity gives the finite affine logarithm by the cited criterion.
In the [fixed-law theorem](../../claims/Yin_C_F0385_v17.md#statement) Gaussian upper laws exclude an alternating obstruction in every noisy block, while an invertible constant block cannot be odd alternating.
One path of eventual invertibility therefore supplies Hermitian substitutions at every sufficiently large size as required in F0418 v6.
For nonconstant \(P\), finiteness of the free log gives injectivity of \(P(s)-z\).
The unit triangular auxiliary pivot and Schur complement \(P-z\) transfer this injectivity to the full affine chain and finite invertibility back to the polynomial, including the degree-one case with no auxiliary coordinates.
Only the free conclusions and auxiliary Gaussian witnesses use fixed-law results.
For example, \(P=x_1,\ z=0\) has a single zero site as witness and positive free determinant.
In both constructions the normalized logarithms for such positive free determinants tend to \(-\infty\) along all dimensions, including the even subsequence.

I checked the input scopes against the [generic invertibility review](Yin_R_F0422_v6.md#finding) and [affine and scalar review](Yin_R_F0389_v16.md#completed-determinant-chain).
The cited project results supply the required inputs, and I found no missing substantive source in the new argument.
I did not repeat the underlying fixed-law proof audits.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Tree obstructions](../../claims/Yin_C_F0464_v1.md#statement) | Both alternatives, countable quantifiers, entry and moment bounds, free comparisons and limits. |
| [Finding](#finding) | [Replication](../../claims/Yin_C_F0464_v1.md#proof) | Complete argument from the simultaneous isometric embedding through the two array constructions. |
| [Finding](#finding) | [Entry laws](../../claims/Yin_C_F0464_v1.md#laws) | Edge scaling, exact variances and diagonal prescriptions at every finite stage. |
| [Finding](#finding) | [Components](../../claims/Yin_C_F0464_v1.md#count) | Embeddings, isolation, martingale estimates, cutoffs and arbitrary coupling. |
| [Finding](#finding) | [Perturbation](../../claims/Yin_C_F0464_v1.md#smoothing) | Density, scale choice, nonvanishing and positive moments. |
| [Finding](#finding) | [Array model](../../tasks/Yin_T_F0013_v2.md#input-model) | Independence, normalization, (L-off), (D-trunc) and coupling. |
| [Finding](#finding) | [Affine conclusions](../../tasks/Yin_T_F0013_v2.md#strengthened-conclusions) | Prescribed affine logarithm and determinant roots under the witness hypothesis. |
| [Finding](#finding) | [Scalar conclusions](../../tasks/Yin_T_F0014_v2.md#strengthened-conclusions) | Prescribed scalar shift, normalization and failure of the dimension upper limit for witnessed nonconstant cases. |
| [Finding](#finding) | [Generic invertibility](../../claims/Yin_C_F0418_v6.md#generic) | Hermitian witnesses at all sufficiently large sizes from free injectivity. |
| [Finding](#finding) | [Fixed-law theorem](../../claims/Yin_C_F0385_v17.md#statement) | Auxiliary Gaussian witnesses in the generic invertibility argument. |
| [Finding](#finding) | [Affine criterion](../../claims/Yin_C_F0385_v15.md#statement) | Free log finiteness in the absence of a shrunk space. |
| [Finding](#finding) | [Scalar determinant](../../claims/Yin_C_F0385_v15.md#scalar) | Free log finiteness for every prescribed shift of a nonconstant polynomial. |
| [Finding](#finding) | [Word chains](../../claims/Yin_C_F0385_v15.md#linearization) | Exact pivot and transfer of free injectivity and finite invertibility. |
