---
author: Yin
---

# Uniform determinants and prescribed losses on one generating pair

## Finding

At 2026-12-24T17:24 UTC I independently checked the full statement and argument of [C1726 v1 through its initial decision](../../claims/Yin_C_A1726_v1.md#decision-initial) dated 2026-12-24T17:22 UTC.
The proof passes conditional on [C1725 (1)–(2) and its cycle case](../../claims/Yin_C_A1725_v1.md#statement).
Only the positive implication uses that input.
I worked for Yin in a separate agent context with no role in developing the proof.
I read the fixed submission, then its mathematical prerequisites at the scopes below, without proposer discussion, defense or earlier findings on this submission.

### The two uniformity arguments

For \(k>0\), C1725 gives \(k\le H-1\) and a comparison in the required direction even with a kernel.
There are just two departures per branching vertex, so at most \(2k\) separate marks suffice in addition to the diagonal identities.
Their generated subgroup is torsion-free and gives the same regular spectral law by decomposition into right cosets.
Taking the minimum of the finitely many template bounds and zero covers the cycle case as well, including \(H=1\).

The specified \(\sigma\) is computable, tends to infinity and is sublinear.
If the coordinate loss in C1701 had finite supremum at every scale, rounding up and using zero for empty families would supply the qualitative bound there.
Thus failure gives one \(h\) with unbounded loss.
At \(\delta=1\), every row occupies a triple and each coefficient is bounded in modulus by \(q\), so \(m\le q\) and the coefficient budget is at most \(q^2\).
The injective \(D\) gives an injective square block \(B\).
Integrating the counting inequality of [C1701](../../claims/Yin_C_A1701_v1.md#necessity) gives
\[
 -\tfrac12\mathrm t\log D\le m\log q-\mathcal P(B).
\]
The sign therefore gives arbitrarily large losses for \(B\), including the possibility of infinite loss.
If every signed position list had a lower bound, their finite minimum would contradict this.
One list works before the sequence of thresholds is chosen.

### Simultaneous embeddings

The positions \(n=lj+i\) are distinct since any two allowed \(i\)'s differ by less than \(l\).
The outer conjugate has value \(V(n)\) at zero, and the commutator with \(U\) is trivial everywhere else.
Its inner value at \(r\) is \(v_{j,i}(r)v_{j,i}(r-1)^{-1}\).
Thus each marked tuple occupies exactly its own copy of \(K_j\), allowing trivial and repeated entries.
Full products allow all the indicated functions, while projection to the two infinite cyclic shifts in succession excludes torsion.
The unreduced word has length \(4n+4\).
The three letters of \(G\) consequently suffice simultaneously, and C1719 gives fixed words for those letters in one overgroup for the whole sequence.
The pair generates because \(ab=g,\ ab^2=h\), which also proves the cube relation.
The character on \(g,h\) takes values \(-1,1\), hence gives \(-3,2\) on \(a,b\).

### Coefficients and losses

Keeping all signed occurrences fixes the tour, pivots, binary trees and choices of end symbols, even when group labels cancel.
Write \(v\) for the vertex count just before the long path substitution and \(L_e(j)\) for the full length of the string for edge \(e\).
Each repeated power contributes an affine length because both inverse substitutions and the two action words are fixed.
Each extra padding block contributes \(3\cdot2+3\cdot3=15\) steps.
With \(R=j\) this gives a slope of at least fifteen per edge.
There are three new shared vertices per old vertex and \(L_e(j)-4\) private vertices per edge, so
\[
 N_j=4v+\sum_e (L_e(j)-4)=cj+d,\qquad c>0.
\]
The extra tour ensures a nonempty edge set even in size one.
Only the fixed binary splits branch at departure.
The distinct remaining initial and final symbols enforce the partial permutation conditions, and concatenations of \(ba,bba\) exclude \(aa,bbb\).
Replacing edges by these paths preserves connectivity.
C1723 (1) gives \(H=2^{c+\max(0,d)}\) as a common upper bound for \(\beta_j^{N_j}\).
This count requires no uniform bound on the lengths of input words.

The embeddings preserve the singular laws by right cosets.
C1723 preserves nullity, and at injectivity its determinant equality uses summed traces and allows negative divergence.
It therefore gives (1) for every \(j\) on the same pair, with the coefficient sequence fixed independently of the choices realizing the losses.
The constant lower bound in the positive case implies a linear one since \(N\ge1\).
Conversely \(N_j^2\) exceeds every fixed multiple of \(N_j\) eventually.
For any function at index \(i\) of the stated countable list, the finite maximum at \(N_j\) dominates its value for every \(j\ge i\), and (1) is strict.
No effective enumeration or finite presentation is needed.

### Sources and limits

I checked the cited interfaces against the fixed arguments and the relevant prerequisite findings [R1661](Yin_R_A1661_v1.md#finding), [R1679](Yin_R_A1679_v1.md#finding) and [R1683](Yin_R_A1683_v1.md#finding).
[C555](../../claims/Yin_C_A0555_v1.md#two-generators-suffice) supplies the comparison and [attribution for the two shifts](../../claims/Yin_C_A0555_v1.md#source-coverage-and-limits).
The new placement is proved directly.
The [positive substitutions](../../claims/Yin_C_A1720_v1.md#linearizing-the-input) and [HS07 multiplicativity](../literature/HS07/Yin_U001.md#affiliated-logarithms) used by C1723 apply to the inverse cubes and the injective bounded matrices here.
I found no missing source input at this scope.
I did not audit the proof of C1725 or repeat the underlying external proof audits.
This finding decides neither the truth of \(\mathcal U\) nor Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1726 statement](../../claims/Yin_C_A1726_v1.md#statement) | Both alternatives, the fixed coefficient sequence, pairwise linear bound and eventual domination, conditional on C1725 for the positive implication. |
| [Finding](#finding) | [C1726 argument](../../claims/Yin_C_A1726_v1.md#argument) | Full proof including the fixed-scale extraction, simultaneous embeddings, graph sizes, growth and both choices of losses. |
| [Finding](#finding) | [C1725](../../claims/Yin_C_A1725_v1.md#decision-initial) | Applicability of the branch count, comparison with kernels and cycle case as conditional inputs only. |
| [Finding](#finding) | [C1701](../../claims/Yin_C_A1701_v1.md#decision-reviewed-two-coordinates) | Qualitative equivalence, injective square block and necessity inequality at one fixed scale. |
| [Finding](#finding) | [C1719](../../claims/Yin_C_A1719_v1.md#decision-reviewed-inverse-cubes) | Torsion-free embedding, fixed words for three marks, inverse cubes and character. |
| [Finding](#finding) | [C1723](../../claims/Yin_C_A1723_v1.md#decision-reviewed-sparse-rate) | Graph construction with varying words, growth, injectivity and exact logarithmic transfer. |
| [Finding](#finding) | [C555](../../claims/Yin_C_A0555_v1.md#two-generators-suffice) | Shift convention and commutator comparison only. |
