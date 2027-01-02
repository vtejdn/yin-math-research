---
author: Yin
---
# Inverse words on infinite orbits with finitely many conjugate stabilizers

## Finding

At 2027-01-02T09:12 UTC a separate agent for Yin independently checked the full statement and argument of [C3060 v1](../../claims/Yin_C_A3060_v1.md#statement).
The reviewer had no part in developing the proof and received the fixed mathematics, the Task contract and the specified inputs without prior findings on the proof, development discussion or author defenses.
I find the argument valid at its stated scope.
I checked the uses of the upstream Claims, taking the spectral result of C3057 as given.
This review covers neither the underlying spectral proof chain nor completion of [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract).

### Positive words and growth

The kernel \(\Lambda\) has index at most \(p!\) and normalizes every conjugate stabilizer.
Its orbit of \(v\) must be infinite since finitely many translates cover \(\Gamma v\).
Thus \(\Lambda\cap\Gamma_v\) is normal in \(\Lambda\) and the quotient acts regularly on \(\Lambda v\).
In the construction of C2988, the inverse letters generate the finite permutation image as a monoid.
The paths to and from each coset have length at most \(b_0-1\), and the edge formula and its inverse telescope along every closed path.
This proves group generation by returns of length at most \(2b_0-1\), even for \(b_0=1\).
Only positive products of the projected returns enter (3), so distinct quotient products give distinct points within the asserted length.

The positive monoid is infinite since otherwise it contains inverses of all its generators.
Replacing a contiguous factor by a better representative improves the whole word in the length and lexicographic order.
Consequently \(\lvert S^{\le n}\rvert=\sum_{i=0}^n p_W(i)\), including the empty word once.
I checked CN09, arXiv v5, pp. 1–7, including the proof of Theorem 1 and the one-sided implication of Theorem 4 used here.
The two extensions in Lemma 2 belong to the factor set, which equals the language for \(W\) and for the auxiliary factorial languages in that proof.
As \(j\) increases, the sets of factors admitting \(j\) letters on the right decrease and stabilize at each fixed factor length.
Their intersection is right-extendable since some first extension letter occurs for arbitrarily large \(j\).
If \(p_W(m)\le m\), that intersection cannot have right-special factors at every length since the prefix maps would then force strict increase from one.
The empty intersection also has no such factors.
Absence at one length passes to a finite stage by stabilization at the next length and excludes all longer special factors by taking suffixes.
Eventual injectivity of the prefix maps gives bounded counts there, and deleting the last letter passes boundedness back through the finite stages with fiber size at most the alphabet size.
Thus unbounded complexity gives \(p_W(i)\ge i+1\) at every length, exactly the sum in (1) with \(n=\lfloor N/d_0\rfloor\).

For bounded complexity the finite branching construction gives an infinite word with all factors in \(W\).
Its prefix maps on successive factor sets are onto, so at some positive length all blocks have unique successors.
Iteration on that finite set gives eventual periodicity.
Any torsion relation on the period value \(y\) would allow deletion of a nonempty repeated block in a shortest prefix.
On an infinite coset space a finite reachable set cannot stabilize, since each letter would then permute it and the entire group would preserve it.
If \(\langle y\rangle\) had infinite index, at least \(k+1\) left cosets would be reachable within length \(k\).
Each would contain \(k+1\) distinct products \(xy^j\) within length \((1+l)k\), contradicting the linear upper bound.
The same stabilization argument gives \(N+1\) on the original infinite orbit.
GMT24, arXiv v2, pp. 1 and 3, defines both covering functions for symmetric balls and supplies only a comparison here.

### Common translations and the spectral estimate

Conjugation identifies the quotients for points in one orbit.
Taking the core of the finite intersection of the cyclic preimages preserves finite index.
The image of \(L\) in each quotient therefore has finite index and lies in the chosen infinite cyclic group, so it is infinite cyclic.
Each \(L\)-orbit has constant stabilizer in \(\Gamma\) since \(L\) normalizes these stabilizers.
Choosing one homomorphism per distinct stabilizer gives at most \(\sum_v p_v\) coordinates whose joint kernel is exactly the pointwise stabilizer of the union in \(L\).
Finite index gives finitely many lines, and the empty list gives the trivial action.
For a nonempty list the return generators of \(L\) give \(r\ge1\) nonzero forms in \(k\ge1\) variables.
Their zero sets occupy at most \(r(r+1)^{k-1}<(r+1)^k\) grid points, so one product with nonnegative exponents works on every line.
For one initial site, each coset change contributes \(r_{sx}^{-1}s r_x\in L\) before the final representative acts.
The displacement thus has absolute value at most \(N\) times a fixed maximum, giving the linear upper bound and the stated implication from unbounded ratios.

The core in C289 is infinite cyclic since it has finite index in an infinite cyclic subgroup.
The conjugation action of \(Q_v\) on this core has image of order at most two.
In the centralizer the sum of the exponents is additive by permutation of the cosets and takes value \([Q':C]\) on \(t\).
Identifying its nonzero image with \(\mathbb Z\) gives a surjection, and the pullback has index at most \(2b_0\).
This verifies the sufficient exclusion criterion for all tested sites.

Put \(D=2(2s^2)!-1\).
For \(N\ge1\) each tested site in the non-virtually-cyclic case contributes at least \(N^2/(2D^2)\), since \(\lfloor N/d_0\rfloor+1\ge N/D\).
The cap \(2^N\ge N^2/2\) preserves the same lower bound even for an empty test set.
In C3057 (1), \(\max(1,\lfloor A\log t\rfloor)\ge A\log t/2\) for \(t\ge1\).
Thus (2) follows with exponent constant \(cA^2/(8D^2)\) using \(c,A\) from C3057.
This lower function also gives \(g(N)/N\to\infty\) uniformly at fixed \(s\), as required for the original Gram conclusions with their own hypotheses.
No dependence on a translation length, the index of the common \(L\) or an additional family growth parameter enters the estimate.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C3060 v1 statement](../../claims/Yin_C_A3060_v1.md#statement) | Both alternatives, finite lists, simultaneous displacement and uniform consequences. |
| [Finding](#finding) | [C3060 v1 argument](../../claims/Yin_C_A3060_v1.md#argument) | Complete proof including word orientation, quantifiers, source applications and constants. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Scope of the restricted result within the lower-bound questions. |
| [Finding](#finding) | [C2988 v1](../../claims/Yin_C_A2988_v1.md#generating-the-stabilizer-by-short-returns) | Return words for both finite-index subgroups. |
| [Finding](#finding) | [C289 v1](../../claims/Yin_C_A0289_v1.md#making-the-sixth-power-survive-in-a-periodic-image) | Only the normal cyclic core observation. |
| [Finding](#finding) | [C3057 v1](../../claims/Yin_C_A3057_v1.md#statement) | Tested sites, capped minimum, estimate (1), condition (2) and original Gram implications. |
| [Finding](#finding) | [CN09 definitions](../literature/CN09/Yin_U001.md#factor-count) | ArXiv v5, Section 1 and Definitions 1–3. |
| [Finding](#finding) | [CN09 complexity gap](../literature/CN09/Yin_U001.md#the-gap-and-the-proof-on-the-factor-sets) | ArXiv v5, Theorem 1 with the factor-set reading and the bounded-complexity implication of Theorem 4. |
| [Finding](#finding) | [GMT24 comparison](../literature/GMT24/Yin_U001.md#coset-covering-functions) | ArXiv v2, pp. 1 and 3, symmetric-ball definitions only. |
