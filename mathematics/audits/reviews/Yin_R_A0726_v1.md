---
author: Yin
---

# Independent review of the uniform determinant tests on two letters

## Finding

At 2026-12-16T12:09 UTC I reviewed for Yin the entire [C774 v1 candidate](../../claims/Yin_C_A0774_v1.md#decision-initial) at Git blob `5a603131d3799a9757010918d9b5337e1649e47f`.
I worked in a separate agent context and took no part in proof development or repair.
I received the fixed candidate and the review scope without proposer dialogue, defenses or a proposed verdict.
I formed and reported my initial findings from the candidate, the relevant contracts and the mathematical and source inputs before consulting any project review findings.

**The proof establishes the equivalence of 1–5 in each class, the stated torsion-free orbit variant, the support bound and the separate equivalence for a linear coefficient bound.**
In particular the passage from 2 to 3 gives existence of a uniform constant without producing a numerical value from the individual constants.
The argument leaves the bounds themselves open.
For [A0006](../../tasks/Yin_T_A0006_v2.md#contract) the consequences are conditional, and the argument makes no decision about complex nullities in [A0001](../../tasks/Yin_T_A0001_v1.md#contract) or [A0004](../../tasks/Yin_T_A0004_v1.md#contract).

### The trace and augmentation

I checked the input from C560 against [R505](Yin_R_A0505_v1.md#finding).
The presentation gives \(z_0=b^{-1}a\), and the relator rows have augmentation determinant \(20-21=-1\).
The column annihilated by \(W_0\) has rank one by injectivity of \(a-1\).
The entry \(1+a\) already gives rank one and has integrable logarithm on its infinite cyclic subgroup.
For \(s>0\), place the \([s,\infty)\) spectral subspace of \(|1+a|\) in the first input coordinate.
Its projection onto the corresponding spectral subspace of \(|W_0|\) is injective, since \(\|W_0(\xi,0)\|\ge\|(1+a)\xi\|\ge s\|\xi\|\) there.
Both positive measures have mass one, so comparison, the constant invertible row change and squaring give finite \(\mathcal P(S_0)\).
The full lift is torsion-free and finitely presented on the two generators after substitution.

The support of \(S_0\) and its complement each have trace one and commute with the amplified \(B\).
On the complement the positive singular measure is exactly that of \(B\), even when \(B\) is zero or has infinite loss.
On the support the column swap gives an injective triangular operator.
Its two diagonal copies each contribute \(k\mathcal P(S_0)\) with the inherited traces.
Thus ordinary triangular multiplicativity is applied only where the kernel is absent.
The same swap after augmentation gives identity diagonal blocks, and the original three disjoint blocks give the coefficient count in (4).
The size is \(4k\), yielding the offset \(\mathcal P(S_0)/2\) in (6).

### The changed free letters

I checked the modification against the entire chain in C773, with [R725](Yin_R_A0725_v1.md#finding) covering the unchanged estimates.
For each column of the creation matrix the \(2r\) excluded initial projections are mutually orthogonal.
Orthogonality of the ranges also eliminates the cross terms.
The cancellation matrix satisfies
\[
 (D^*PD)_{ii'}=\delta_{ii'}\sum_j\tau(P_{jj})
                 (2I-E_{w_{ij}}-E_{w'_{ij}}).
\]
Indeed every nonidentity original group element puts a syllable ahead of either inverse free letter, and the two lists have no shared letter.
Thus \(\|D^*P\|\le\sqrt{2\operatorname{tr}P}\), giving (5).
The conjugate realization in two generators still works on right cosets.

With \(d=N\nu\) and \(r=\lfloor d\rfloor+3\), a small closed spectral cut at zero has mass less than \(r-1\).
At fixed \(N,h\), approximate kernel unit vectors for the Gram operator would have their first coordinate asymptotically in this cut by the recurrence for \(F\).
The positive lower bound there forces this coordinate to zero and hence all the others to zero.
On the exact kernel \(2r-1-2d>3\), so the stated reciprocal lower bound follows by rationalizing.
The lower error after division by \(hN\) is \(O_a(\log(2+N)/h)\), absent for zero kernel.
With \(h=N^6\) and fixed \(R>0\), the upper error from the extra rows after accounting for the zero atom is bounded by
\[
 \frac{(r-d)R}{N}+\frac{r\log(1+4rb)}{hN}+\nu e^{-hR}\longrightarrow0 .
\]
The scalar regularization and the punctured interval estimate are unchanged.
Letting \(R\) tend to infinity afterwards gives the same limit, including \(-\infty\) from the upper bound alone.
The \(2rb\) conjugates and their adjoints have total length \(O_a(N^4)\), negligible against \(2hNa\) for every fixed input.

The augmented dilation is unimodular and the augmented chain is block triangular with these repeated diagonal blocks.
The new rows augment to zero, leaving \(\varepsilon(F)^*\varepsilon(F)\) at the negative identity pivot.
Every subsequent unit triangular word pivot preserves unimodularity, bounded invertibility and the logarithm.
No uniform inverse norm is needed.

### Word substitution and the two fixed tests

The projected lists in (7) are free by collecting successive runs at the same index.
The remaining runs are separated by nonzero powers of the conjugating letter.
The HNN relation recovers \(h_j\) by right multiplication by \(x^{-j}a^{-1}x^j\).
The recovered word has exponent vector zero after replacing \(a\) by \(y^{-1}xy\), and any further two-word substitution maps that zero vector to zero.
The base embeds, and finite order in the extension would be conjugate into the base by the tree action.
The finite list argument of [R389](Yin_R_A0389_v1.md#rank-jumps) and the word and representation tests of [R506](Yin_R_A0506_v1.md#finding) apply here.
In particular the latter embedding for a two-element marking has fixed recovery words, preserves the degree and kills both generators in every finite-dimensional linear image over any field.

A positive step places its variable on a fresh source copy and a negative step on a fresh output.
The rows and columns can therefore be matched by permutations into the two disjoint diagonal projections.
The pivot has signed unitary diagonal and the invertible Schur complement is the substituted pencil.
The elimination shears and pivot have logarithm zero.
Over the commuting Laurent ring the complement instead evaluates at augmentation.
Only the auxiliary diagonal contributes variable powers, all nonnegative, so the determinant has exactly the form (1).
Two blocks per letter per label give the size factor \(D_0=1+2m'D\), independently of coefficient sizes and the number of entries.

Condition 3 implies each version of 4 by restriction.
For the reverse direction on presented pairs, the original pair, the fixed letters of \(\Gamma\) and the two free letters suffice throughout the approximation.
Their words and inverses, including the finitely many labels of \(S_0\), have bounded lengths in (7).
The resulting group embeds in the appropriate \(V\) by finite presentability in the unrestricted case and recursive presentability with torsion-freeness in the other.
For the orbit variant [R355](Yin_R_A0355_v1.md#conjugacy-orbit) supplies the two fixed words on the odd distances for the whole recursively presented pair.
Substitution before forming the equations keeps \(D_0\) uniformly bounded in this variant too.
Right cosets preserve the spectral measures and the bounded inverses.
A test bound with constant \(C\) therefore gives
\[
             \mathcal P(B)/k\ge -4D_0 C-2\mathcal P(S_0)
\]
by (6) for each original presented pencil.

For any finite pattern true in the given marked group, impose its equalities as relators and in the torsion-free case close the normal subgroup under extraction of positive roots.
This closure is enumerable and the quotient still maps onto the given marked group, preserving the required inequalities.
For the original fixed pencil the Gram moments stabilize and the formal coefficient norm bounds the operator norms.
The common lower bound passes by C641 (a) at mass \(k\), including at a limiting zero atom.
This step concerns the original pencils only and does not assume that invertibility persists in marked limits.

### The degree restriction

Condition 1 gives 2 on adjoining the two inverses to the marking.
If 3 fails, the strict witness in the C466 test is
\(\operatorname{Tr}(p_l(B_j^*B_j))<-2j^3k_j\), using the summed group trace.
The polynomials vanish at zero and decrease to the required logarithm on the uniformly bounded Gram interval for each formal pencil.
Thus some finite test witnesses each violation, even at infinite loss.
Its rational value is determined by finitely many word bits.
The oracle \(0'\) decides whether any required inequality collapses in the enumerably presented realization, and then decides any further word there.
This gives a uniform procedure in \(j\) under the failure assumption.

Free product reduction gives the upper degree bound for the countable marking, and the separate \(z_j\) recover the halting set.
In each projected HNN list the prefix test recovers all indices by telescoping conjugating powers, including index zero.
In both lists the recovered lift must be compared with the original base word.
This excludes a spurious match even for empty projection.
Every pinch removes two stable letters, so this gives the upper degree bound in \(K\), with the reverse reduction by (7).
The two indexed generators of \(H_j\) and their inverses have lengths \(O(j)\).
By C769 a finite constant on this one symmetric pair marking would consequently give loss \(O(jk_j)\), impossible in (8).

The product with \(\Gamma\) still has degree \(0'\) since word equalities in the finitely presented \(\Gamma\) are enumerable and the product contains \(K\).
The free letters, the finite HNN lists and the final C561 embedding preserve the degree and the chosen group class.
All these groups and markings can be fixed before choosing the pencil on \(K\).
Thus 2 would bound (6) for every such pencil with one size factor and one test constant, giving precisely the excluded finite constant on \(K\).

### The two counts

I used [R721](Yin_R_A0721_v1.md#finding) for C769 with the symmetric generating sets of the actual subgroups.
Condition 3 first bounds four-generator pencils by the fixed substitution (7) and the cost of the eight words.
For the ordered labels the distinct \(w_i\) leave \(w_i^{-1}w_j\ne1\) between successive different indices, proving freeness of the \(u_i\).
The other list projects to this one.
In the resulting four-generator subgroup,
\(g_i=t^{-1}u_i t u_i^{-1}\) has length at most \(8+4\log_2 i\le8\log_2(2n/n_i)\).
Each translation is thus computed at this cost with all scalar steps free, proving (2).
Conversely \(k\) translations per nonidentity label give \(mk\log_2(2m)\) in (2) when \(m>0\).
An empty list gives an integral scalar matrix whose product of positive Gram eigenvalues is an integer at least one, including the empty product.
Tree normalization uses unitary multipliers and leaves at most \(c\) nonidentity occurrences.
For \(1\le n\le c\) the sum in (2) is at most \(n\log_2(2n)\le c\log_2(2c)\).
This proves (3) and the zero-cycle case.

For the separate equivalence, a three-term test has coefficient count at most \(3k\).
Conversely the copy equations on an invertible approximant of size \(q\) and coefficient count \(m\) have a unit triangular pivot, at most three terms per row and column and size at most \(2q+3m\le5m\).
They preserve the augmented determinant up to sign.
The upper limit on the coefficient ratio from (4) and C773 therefore gives
\[
 \mathcal P(B)\ge -10C'\|B\|_{\ell^1}
      -k\bigl(10C'\|S_0\|_{\ell^1}+40C'+2\mathcal P(S_0)\bigr).
\]
For nonzero inputs deleting zero rows and columns and padding only to the larger remaining dimension makes \(k\le\|B\|_{\ell^1}\) with the same positive singular measure.
Finite patterns preserving label distinctions keep this count fixed in the passage to arbitrary groups.
The zero input has logarithm zero.

### Source coverage

I checked the current mathematical inputs against the indicated findings for the steps used here.
For the worktree inputs C769 and C773 the inspected blobs are `9a0970519fa4f26c7003f63d34dbfbf6b1bed61d` and `fec2458de6c24fdc359528a354bd4efe730a996e` respectively.
Restoring their initial selectors and omitting the later decisions reproduces the two candidate hashes in R721 and R725.
The older inputs were checked at `7e6fa4381dd1a0051d60825e3177473f16f68ab8`.
I checked the finite polynomial and measure arguments directly and compared [R410](Yin_R_A0410_v1.md#finding) and [R592](Yin_R_A0592_v1.md#finding), including the latter's attribution of upper semicontinuity to Balci and Skandalis.

I accept the bounded FK52 and HS07 results at the source units below, scaling normalized corner logarithms by their trace masses.
I used the recorded inspections of Milnor, Lemma 3.1, in [Mil75](../literature/Mil75/Yin_U001.md#lifted-triangle-presentation) and R505, and of Diekert and Weiß v3, pp. 22–26, and Chiodo v4, Theorems 2.2 and 3.9 and Proposition 3.8, in R355 and R506.
The normal forms allow arbitrary edge subgroups, and the torsion-free quotient enumeration uses exponents at least one.
I found no outstanding source issue at these uses.
I did not repeat the original source audits or review the unrelated conclusions of the inputs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0774_v1.md#decision-initial) | Full proposal and selection of inputs at the specified blob. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0774_v1.md#statement) | Equivalence 1–5, both group classes, orbit variant, (1)–(3), scope and separate linear bound. |
| [Finding](#finding) | [Augmentation](../../claims/Yin_C_A0774_v1.md#making-the-augmentation-unimodular) | Two corners, (4)–(6), changed free letters, Gram pivot, sizes and both limits. |
| [Finding](#finding) | [Substitution](../../claims/Yin_C_A0774_v1.md#two-generators-and-a-scalar-determinant) | Embeddings, (7), word lengths, degree, diagonal projections, determinant, logarithm and inverse. |
| [Finding](#finding) | [Fixed groups](../../claims/Yin_C_A0774_v1.md#passing-from-the-fixed-groups-to-all-pairs) | Both variants of 4, presentation hypotheses, order of limits and singular endpoints. |
| [Finding](#finding) | [Degree](../../claims/Yin_C_A0774_v1.md#a-single-group-when-uniformity-fails) | Oracle selection in (8), both degree reductions, countable lists and transfer of a constant back to one pair. |
| [Finding](#finding) | [Translations](../../claims/Yin_C_A0774_v1.md#counting-the-translations) | Four-generator subgroup, weighted lengths, converse and forest estimate. |
| [Finding](#finding) | [Coefficient bound](../../claims/Yin_C_A0774_v1.md#the-separate-linear-coefficient-bound) | Sparse equations, augmentation, coefficient ratio, removal of zero coordinates and density. |
| [Finding](#finding) | [C560](../../claims/Yin_C_A0560_v1.md#a-relator-matrix-with-unimodular-augmentation) | Presentation and torsion, integral rank-one matrix, augmentation and finite positive-spectrum logarithm. |
| [Finding](#finding) | [HS07](../literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Proposition 2.24 on the injective corner and on triangular elimination factors. |
| [Finding](#finding) | [FK52](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Bounded multiplicativity for invertible factors in the finite tracial algebra. |
| [Finding](#finding) | [C773](../../claims/Yin_C_A0773_v1.md#statement) | Normalized limit including infinite loss and upper coefficient ratio. |
| [Finding](#finding) | [C773 letters](../../claims/Yin_C_A0773_v1.md#a-lower-norm-estimate-using-free-letters) | Initial and range projections, compressed inverse letters and free conjugates. |
| [Finding](#finding) | [C773 chain](../../claims/Yin_C_A0773_v1.md#closing-one-end-of-a-chain) | Spectral cut and bounded inverse for each size. |
| [Finding](#finding) | [C773 estimates](../../claims/Yin_C_A0773_v1.md#the-lower-and-upper-logarithms) | Equations (6)–(8), inherited mass, vanishing errors and order of limits. |
| [Finding](#finding) | [C773 size](../../claims/Yin_C_A0773_v1.md#linearization-and-the-coefficient-count) | Schur pivot, unit triangular word equations, coefficient and dimension estimates. |
| [Finding](#finding) | [C773 sparsity](../../claims/Yin_C_A0773_v1.md#three-terms-per-row-and-column) | Copy equations, fivefold coefficient bound and trimming. |
| [Finding](#finding) | [C447](../../claims/Yin_C_A0447_v1.md#making-the-groups-available-at-prescribed-distances) | Finite HNN lists, recovery and both word tests. |
| [Finding](#finding) | [C413 pair](../../claims/Yin_C_A0413_v1.md#two-elements-of-a-finitely-presented-group) | The fixed ambient group and the pair at each positive odd distance. |
| [Finding](#finding) | [C413](../../claims/Yin_C_A0413_v1.md#recursive-torsion-free-quotients-and-two-fixed-words) | Normal forms, tree action, effective positive-root closure, density and universal torsion-free group. |
| [Finding](#finding) | [C413 orbit](../../claims/Yin_C_A0413_v1.md#an-orbit-with-prescribed-odd-distances) | Fixed pair of words recovering every recursively presented torsion-free two-marking. |
| [Finding](#finding) | [C413 equations](../../claims/Yin_C_A0413_v1.md#a-fixed-linear-pencil) | Fresh copies, signed pivots and variable positions only. |
| [Finding](#finding) | [C561](../../claims/Yin_C_A0561_v1.md#statement) | Embedding, torsion, trivial linear images, fixed words, presentation and word problem degree. |
| [Finding](#finding) | [C561 groups](../../claims/Yin_C_A0561_v1.md#the-two-universal-groups) | The two fixed finitely presented ambient groups and their respective embedding scopes. |
| [Finding](#finding) | [C641](../../claims/Yin_C_A0641_v1.md#singular-limits) | Inequality (a) with fixed mass and common compact support, zero omitted. |
| [Finding](#finding) | [C466](../../claims/Yin_C_A0466_v1.md#a-rational-logarithm-approximation) | Rational monotone Gram tests, factor two, finite word patterns and zero endpoint. |
| [Finding](#finding) | [C769](../../claims/Yin_C_A0769_v1.md#statement) | Symmetric marking, pencil bound to computation bound and cost by substituted word lengths. |
| [Finding](#finding) | [C266](../../claims/Yin_C_A0266_v1.md#statement) | Edge convention and tree normalization, with no rank hypothesis needed. |
