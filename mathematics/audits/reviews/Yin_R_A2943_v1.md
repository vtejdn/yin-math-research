---
author: Yin
---
# Independent review of the two row selections in C2953

## Finding

At 2027-01-01T20:34 UTC an isolated agent for Yin reviewed the entire [statement](../../claims/Yin_C_A2953_v1.md#statement) and [argument](../../claims/Yin_C_A2953_v1.md#argument) of C2953 v1, including the volume application.
The reviewer had no part in developing the proof and received the fixed mathematics, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the permitted mathematical inputs without prior findings or proposer discussion.
I find the assertions justified for the actual four-generator groups and templates constructed in C2930.
The tree argument uses this choice of group, so the finding gives no assertion about every marking having only the short-word tests of C2930.

### The two commutators

In the [amalgam of C2929](../../claims/Yin_C_A2929_v1.md#generators-in-an-amalgam), cyclic reduction of each nontrivial edge word on the first side retains both letters.
For \(t\in\{a,b_1\}\) no nonzero power of \(t\) fixes an edge at the first vertex \(P\), so its fixed subtree consists of \(P\) alone.
For \(s\) inside the vertex group but outside \(\langle t\rangle\), write \(s=t^i w t^j\) with both ends of \(w\) different from \(t^{\pm1}\).
Conjugating the two generators by \(t^j\) leaves \(t,w^{-1}tw\), whose alternating nonzero powers cannot cancel across \(w\).
Outside the vertex group, \(Q=s^{-1}P\ne P\), and each join in the path for a cyclically reduced alternating word turns onto a different edge by the singleton fixed sets.
Its displacement is the number of syllables times \(d(P,Q)>0\).
This proves freeness even if \(s\) has finite order.
Factoring \(st^{\pm1}\) on the left of the difference leaves \(t^{\mp1}s^{-1}t^{\pm1}s-1\), a binomial in an infinite-order element.
The [circle integral](../../claims/Yin_C_A2426_v1.md#logarithms-on-the-translates) gives logarithm zero, and also gives finite nonnegative \(l(f)\) for every nonzero integral Laurent polynomial used below.

### Square matrices and elimination

In the [last replacement](../../claims/Yin_C_A2930_v1.md#a-last-replacement-with-two-primitive-polynomials) the two matchings force \(\det E=\pm1\) and \(p,q\ne0\).
Each private pivot contributes \(l(q)\) by the circle fibers.
The [logarithmic ring calculation](../../claims/Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) applies to these units, the scalar pivots and both eliminating shears.

For \(s\notin\langle a\rangle\) all \(m-m_1\) private rows are kept.
The extra \(m_1\) rows come from distinct blocks, one per old variable.
In the adjoint, every old row offers an identity incidence because splitting preserves a signed identity at each affected row, the corresponding paths use identities, and each completion row has an identity entry.
Hence the old term cancels before either elimination.
Substituting \(w=-D^{-1}e_i x_{j_0}\) gives the stated commutator on the left of the chosen component of \(E\operatorname{adj}(D)e_i/q\).
For the adjoint the substitution uses \(-(D^*)^{-1}e_j x_{i_0}\) and \(E^*\).
In both cases the numerator vector is nonzero over the rational function field, so the total logarithm is at least \(2m_1l(q)\).

For \(s=a^r\ne e\) freeness of \(a,b_1\) gives \(s\notin\langle b_1\rangle\).
The [three words per slot](../../claims/Yin_C_A2929_v1.md#generators-in-an-amalgam) allow a \(b_1\) at letter number \(u\ge2\) on each chosen occurrence, including padding.
Its [path position](../../claims/Yin_C_A2930_v1.md#signed-occurrences-and-positive-paths) is \(2u-1\) between \(3\) and \(h-1\), so both endpoints are internal.
Omitting the \(k_0\) original rows leaves the matching rows needed for subtraction in both selections.
For \(Y\), commuting \(s\) with the private pivots and identity inputs gives the common right factor \(p/q\) on all \(m_1\) columns, including in the marked equations.
For \(Y^*\) the extra row at port \(j\) cancels \(D^*\) directly and tests the old row variable with \(b_1^{-1}s-sb_1^{-1}\).
Only the \(m_1-k_0\) ordinary rows carry the left factor \((p/q)^*\).
Thus the polynomial contribution in each case is \(3m_1l(q)+n(l(p)-l(q))\ge0\), with \(n=m_1\) or \(m_1-k_0\), respectively.

The [completion block](../../claims/Yin_C_A2930_v1.md#degree-completion-at-every-prime) and its adjoint have logarithm zero and their inverses vanish at entry \((1,1)\).
This kills even the additional commutator term into the first column, since the forcing is confined to the first row.
The remaining marked variable propagates along the unit path pivots toward the original column for \(Y\) and toward the original row for \(Y^*\).
Reversing the [splits](../../claims/Yin_C_A1483_v1.md#sparse-signed-equations-and-positive-paths) identifies a duplicated variable by a signed equality in the relevant orientation.
Moving a term into another equation preserves its variable.
All defining rows are present, so the \(k_0\) tests give distinct final pivots of logarithm zero.
The two eliminations prove invertibility in the logarithmic ring.
Gram domination then gives the full logarithm assertion by spectral comparison, and multiplying both translates on the right by the inverse of the first translating element preserves the selected singular law.

### Uniformity and the comparison of tails

The inverse substitutions use only a bounded number of operations for each template.
The polynomial list is finite, and all commutator binomials here have the same singular law because their group elements have infinite order.
Inverse tails are bounded by a power from root multiplicities.
The [sum and product estimates](../../claims/Yin_C_A1311_v1.md#elementary-comparisons-and-minimality) preserve a positive exponent without any independence assumption.
The strict threshold \(1/(2t)\) includes reciprocal singular values equal to \(1/t\), and the source dimension covers \(t>1/2\).

For \(U=MsM^{-1}\) and \(V=ZM^{-1}\) one has \(VU=ZsM^{-1}\), which verifies the factorization after row extraction.
The kernel of \(Z\) contributes only unit values to \(M^{-1}\), invisible at the strict thresholds in [C1312](../../claims/Yin_C_A1312_v1.md#rows-columns-and-parts).
Its [directed product estimate](../../claims/Yin_C_A1312_v1.md#comparing-without-a-change-of-scale) permits arbitrary affiliated middle factors.
The two costs are bounded by \(m(\log(3\sqrt2)+\log\sqrt2)\) and \(m\log3\), respectively, proving (2) with \(\log18\) even for infinite positive log integrals.

### Transfer and source scope

The [input list](../../claims/Yin_C_A2930_v1.md#finite-vectors-and-common-input-slots) has room at budget \(b+h\) for the support generators and the fixed generating list of the [table group](../../claims/Yin_C_A2951_v1.md#a-fixed-table-of-products), including \(\zeta\).
The direct product preserves torsion-freeness and the regular input law.
The selected Gram bound gives exactly [C2951 (5)](../../claims/Yin_C_A2951_v1.md#comparing-the-volumes) with \(R\le10\).
With the specified balanced selections and vanishing transport and normalized rank errors, the first term in C2951 (8) is at least \(-\frac12\log2\).
Taking \(n\to\infty\) for each fixed input with \(\liminf d_n\le E\) therefore gives \(\mathcal P(Y)\ge-m(E+\frac12\log2)\).
The upper side of [C2930 (1)](../../claims/Yin_C_A2930_v1.md#templates) yields the claimed bound for \(B_0\), including the factor \(1/2\).
Conversely (7) uses the bound at \((m,3m)\).
The sequences may depend on the input, while the uniform assertion requires a common bound.
The [divergent scalar](../../claims/Yin_C_A1114_v1.md#statement) transfers by the same comparison, and the [torsion example of C2930](../../claims/Yin_C_A2930_v1.md#selecting-the-comparison-range-and-returning-to-the-task) retains both selections.

I found no missing source input in the new deductions.
I checked the cited project results for applicability, taking their upstream mathematics as given without independently auditing the full upstream chains or their external sources.
This review establishes neither torsion-free lower bound and supplies no completion review of A0006.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2953 v1 statement](../../claims/Yin_C_A2953_v1.md#statement) | Both orientations, all nonidentity elements in the constructed groups, uniform tails, inverse comparison and the two quantifiers. |
| [Finding](#finding) | [C2953 v1 argument](../../claims/Yin_C_A2953_v1.md#argument) | Whole proof including the freeness argument, both row selections, eliminations, logarithms, tail estimates, volume transfer and cited input interfaces. |
