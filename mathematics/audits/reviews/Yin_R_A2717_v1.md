---
author: Yin
---

# Review of the two rank certificates and the free augmentation ideal in C2732

## Finding

At 2026-12-31T11:34 UTC an isolated agent for Yin independently checked the entire statement and argument of C2732 v1.
The reviewer had no part in developing the proof and received the fixed mathematics, the relevant portions of the four supporting Claims and the A0006 v2 contract without prior findings or development discussion.
Both parts hold with the stated quantifiers.
The first applies to the witness of C2731 with injective finite terms and rank one at the limit under the two hypotheses on torsion-free groups.
The second separates the two certificates unconditionally, with constant rank one on a tail and at the limit.
Neither part settles a determinant bound in the contract.

### Transfer and rank

On any permitted enlarged subsequence the old letters have exactly the old limiting relations.
Decomposition over right cosets therefore preserves their regular norms and ranks, including the inverse bounds and injectivity needed for the witness.
For each proposed column or factorization choose representatives for its finitely many entries in the new ring and take their common tail.
C2731 (2) applies to each scalar difference, and convergence of the trace of \(x^*x\) preserves the nonvanishing of any chosen nonzero entry.
This contradicts injectivity for a kernel column, and adjoints handle left annihilators.
For fixed \(h\ge1\) and \(l\ge0\), any intermediate size must accommodate rank \(2h+l\) on this tail, whereas additivity gives \(h+l\) at the limit.
The identity factorization realizes the lower bound even for \(l=0\).
No common tail over all certificates is required.

The two diagonal entries are injective, so \(d=b^*a^{-1}b\) forces \(b\ne0\).
With an auxiliary block of size \(n\), the bordered integral matrix for \(b^*\) has rank \(n+\operatorname{rk}(b^*)\).
Integrality from C2731 and faithfulness give \(\operatorname{rk}(b^*)=1\).
Thus in the affiliated algebra both \(ax=by\) and \(b^*x=dy\) are equivalent to \(x=a^{-1}by\).
Either relation for \(x,y\in S\) gives the forbidden column unless both vanish, proving both right ideal intersections without assuming \(a^{-1}\in S\).

### Augmentation and cancellation

In the truncated example the monomial selecting one letter from each successive syllable has nonzero coefficient once the cutoff reaches the syllable length.
The faithful unitriangular realization gives torsion-free nilpotent groups, and the finite word calculation yields the recursive presentations needed for C413.
For fixed cutoff the coefficients of degree \(j\) in words of length at most \(m\) are \(O((1+m)^j)\) by multiplying the truncated generator and inverse series.
Thus balls have polynomial growth, and arbitrarily small relative growth at a fixed increment supplies Følner sets in this example.
The general assertion uses only the given amenable approximations and does not require their embedding in \(U\).

The system construction of C2731 (7) uses block elimination and works with complex polynomial blocks independently of the logarithmic hypothesis.
At one sufficiently late marking a normalized Følner indicator makes every translation in the finite support of a pivot arbitrarily close to the identity on that vector.
A null vector of the augmented pivot would then contradict the lower bound at this one marking.
Applying this also to the bordered square at each inversion makes recursive evaluation at the trivial character possible.
For a vanishing difference the bordered matrix has regular rank \(n\) by elimination.
In C398 the trivial vertex and trivial loop groups give the ring \(\mathbb C F_r\), with scalar vertex division ring and complex matrix supports at every incidence.
Conclusion 4 supplies a factorization of size \(n\) over that ring.
Augmentation preserves this upper bound, and the invertible augmented pivot already contributes \(n\).
The augmented difference is consequently zero, proving that evaluation descends to a homomorphism on limiting values.

For \(P=[1-u_1,\ldots,1-u_r]\), telescoping with suffixes on the right generates the polynomial augmentation ideal.
The displayed difference formula follows by expanding \((A-A_0)A^{-1}b-(b-b_0)=b_0-A_0A^{-1}b\), so all polynomial differences stay on the required side.
For independence the border with bottom row \([PC,PD]\) again has rank \(n\).
Since \(V_0W_0=A\), both augmented factors are invertible, and \(V_1W_0=PC\) gives \(V_1=PZ\) by polynomial generation.
The tree boundary has zero kernel on finite edge supports by the leaf argument.
This cancels \(P\) on the polynomial columns of \(C-ZW_0\) and \(D-ZW_1\) before any independence over \(S\) is used.
The square factors of \(A\) have one-sided inverses and hence inverses in the finite matrix von Neumann algebra.
It follows that \(CA^{-1}b=ZW_0A^{-1}V_0W_1=ZW_1=D\).
Padding by zeros covers every \(r\ge2\).

### The two-letter row

The adjacency estimate charges each root \(4/\sqrt3\) and each other vertex \(3/\sqrt3+\sqrt3=2\sqrt3\), giving the asserted positive lower bound for \(RR^*\) on every component.
Thus \(R\) is onto, \(R^*R\) has closed range and the same kernel as \(R\), and its integral factorization attains rank one in the summed trace convention.
Infinite order excludes invariant square summable vectors for either generator and its inverse, proving diagonal injectivity and dense range of the first difference also at every sufficiently late marking.
At each such marking the Følner inequality gives fewer output coordinates than the \(2|F|\) input coordinates, so integer coefficients yield a nonzero integral kernel column after clearing denominators.
The tests through length two exclude loops and coincident unoriented edges.
The occupied edges of a nonzero finitely supported kernel column must contain a simple cycle, since a leaf in a forest would have nonzero boundary.
Its reduced relation has length at most the total support of the two entries.
For each fixed bound all such reduced relations eventually disappear by marked convergence, proving divergence of the minimum support.

### Source scope

The cited project results supply the required statements with the indicated substitutions.
I found no missing substantive input in C2732 at this scope.
The inspection covered their uses here and the relevant supporting arguments, without a fresh audit of their underlying sources or a completion review of A0006.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2732 statement](../../claims/Yin_C_A2732_v1.md#statement) | Both parts, all hypotheses, markings, coefficient rings, sizes and support quantifiers. |
| [Finding](#finding) | [C2732 argument](../../claims/Yin_C_A2732_v1.md#argument) | Whole argument including transfer, augmentation, cancellation, Hilbert ranks and integral columns. |
| [Finding](#finding) | [C2731 statement](../../claims/Yin_C_A2731_v1.md#statement) | Single-coordinate assumption, integer ranks, vanishing transfer and exact positive witness. |
| [Finding](#finding) | [C2731 systems](../../claims/Yin_C_A2731_v1.md#uniformly-bounded-inverses) | Moment convergence, system realization, scalar ranks and the hypothesis-free algebraic construction. |
| [Finding](#finding) | [C2731 witness](../../claims/Yin_C_A2731_v1.md#only-two-coordinates-remain) | Rank and diagonal properties of the constructed matrix. |
| [Finding](#finding) | [C2731 enlargement](../../claims/Yin_C_A2731_v1.md#all-choices-of-the-first-column) | Subgroup inclusion, rank preservation and affiliated Schur complement. |
| [Finding](#finding) | [C393 construction](../../claims/Yin_C_A0393_v1.md#the-passage-to-free-groups-and-other-separated-groups) | Truncated series, separation and faithful unitriangular representation. |
| [Finding](#finding) | [C413 statement](../../claims/Yin_C_A0413_v1.md#two-elements-of-a-finitely-presented-group) | Embedding of recursively presented torsion-free approximants. |
| [Finding](#finding) | [C413 embedding input](../../claims/Yin_C_A0413_v1.md#recursive-torsion-free-quotients-and-two-fixed-words) | Scope of the universal finitely presented torsion-free group. |
| [Finding](#finding) | [C398 hypotheses](../../claims/Yin_C_A0398_v1.md#coefficients-and-edge-supports) | Trivial vertex and loop groups and the support condition. |
| [Finding](#finding) | [C398 conclusion 4](../../claims/Yin_C_A0398_v1.md#conclusions) | Actual and inner ranks for polynomial borders over the free group. |
| [Finding](#finding) | [C398 division rings](../../claims/Yin_C_A0398_v1.md#division-rings-and-the-applications) | Factorization through a free module of the actual rank. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace normalization and scope of the torsion-free uniform question only. |
