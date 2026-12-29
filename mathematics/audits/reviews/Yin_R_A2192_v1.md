---
author: Yin
---

# Compatible bases, the logarithmic correction and the change of relators in C2228

## Finding

At 2026-12-29T02:47 UTC an isolated agent reviewing for Yin found the full statement of [C2228 v1](../../claims/Yin_C_A2228_v1.md#decision-initial) proved by the proposed argument, with the input results used at the scopes below.
The reviewer had no part in development and received the fixed proposal and necessary inputs without development dialogue, defenses or prior findings on the proof.
After forming the mathematical findings the reviewer checked the added attribution for the unchanged local convolution estimate.

### The two Fox matrices

The expanded word list satisfies the same equal-length and prefix conditions as in C2220, including for the new zero tags.
There are \(3+n+d(n+1)=m\) letters and just as many edge types.
All right sides \(R_{j,h}\) use only auxiliaries, so the unique paths in each \(hJ\) give both the asserted free basis with roots and the extension after abelianization.
In particular there are no relations among the auxiliary translates, and the subgroup used for the \(y\)-block is still the specified free product.
Counting occurrences of new letters bounds both coefficient sums independently of the word lengths.

In the singleton rows the derivative block is \(-I\), so subtracting each zero-tag row with its left prefix gives precisely the scalar in the argument.
All its terms lie over \(G\times J\), and only \(t_0\) has height one.
Multiplication by \(t_0^{-1}\) and reversal of height therefore give the identity constant required in C513 (2).
The singleton rows have no \(y\)-derivatives, so elimination leaves the last block of C2220 unchanged, with the same leading terms \(w_i z\) up to sign.
The two height estimates and zero logarithms of the shears give injectivity and nonnegative full logarithm before retraction.

### Bounds and the limit

Retraction gives the scalar \(d-1+W\) and removes the dependence of the first columns on the lengths of the \(w_i\).
In the cancellation estimate, fixing the cancellation count fixes the output split, the suffix length of the first input and the prefix length of the second.
Thus each of the two squared sums after Cauchy–Schwarz counts each admissible input at most once.
The powers of \(W\) have distinct positive words in the free generators of \(J\), so the inverse series is uniformly summable along the entire path since \(\sqrt{d+1}<d-1\).
Cyclicity in the uniformly convergent differentiated logarithm series and the zero traces of positive powers give the stated full logarithm of \(B\).

The invertible factor of \(Q\) bounds its squared form above and below by constant multiples of that of \(I\oplus(-A)\), giving the asserted spectral comparison and identical kernels.
The Schur complement uses \(I-B^*(BB^*+tI)^{-1}B=t(B^*B+tI)^{-1}\).
The latter inverse without the factor \(t\) converges in norm, and \(E_t\) converges strongly to the projection on \(\ker A^*\).
The argument of the second logarithm has spectrum in a fixed compact subinterval of \([1,\infty)\), so strong convergence passes through the logarithm and the finite trace.
The limit inside it is \(I+ETT^*E\).
Equal zero masses allow subtraction of the identical zero contributions at every positive \(t\).
The finite difference limit then forces simultaneous divergence to \(-\infty\) if either integral diverges, avoiding subtraction of two infinite values.

### Bases and probabilities

The stabilizer of a tree has trivial \(G\)-component, and the missing directions proof applies to every block of tags on its axes subtree.
An outward endpoint has a unique inward edge, and its label determines the unique row that can choose it.
After singleton elimination its occurrence in that row is single.
Any other neighbor at the same outward distance has an unchosen edge from this source, so any further pivot substitution strictly reduces distance.
The substitutions are finite on each word, including for infinitely generated stabilizers.
The inward edge has a tag label at the start of each ray and label \(t_*\) thereafter.
Following these edges backwards distinguishes the rays and excludes each child reached by \(t_{*'}\) from their union.
Consequently the shift covers exactly the unchosen sites, and the subsequent basis change multiplies by unchanged letters.
The axes of a common stabilizer remain in both root sets.
For nontrivial \(K\), invariance of \(C_K\) under its normalizer and containment of the axes in any invariant subtree give the same \(F_r\)-subtree for both groups.
Transport thus respects conjugation, and translating a ray site and a core site for \(\langle t_0\rangle\) realizes both choices at each label.

The auxiliary coordinates separate the proposed differences and the \(y\)'s, and the root coordinate separates them from every \(x\).
On a nonempty simple path, at a given source at most two edges contribute modulo the \(y\)'s, with distinct nonzero increments and opposite signs if there are two.
Different sources have disjoint support, so distinct \(x\)'s in one tree remain distinct.
Matching labels now gives the claimed overlap and composition properties, and invertibility of \(B\) forces every regular solution to vanish on the changed letters.
For each nonidentity element the basis for its projected cyclic subgroup has only infinite orbits, excluding nonzero fixed finite sums.
The square injective \(D\) also has injective adjoint by equality of the two kernel traces, excluding finite row dependence.
Thus the general obstruction in C2226 applies to this countable torsion-free \(H\) and nontrivial free kernel.
For the configuration bound both conditions are closed cylinder constraints at each site.
The start probability is at most \(\delta\) at the identity by nesting and at most \(2\delta\) at each tag by translation.
The \(d\) latter events cover the space, giving the claimed lower bound.

### The two regularized logarithms

The prefix operation evaluates to the stated shear.
The two Schur complements differ by \(t/(1+t)\) times the identity, so the integral for \(\Delta_V\) has zero-atom contribution \(\nu(V)\log(p(t)/t)\) and integrand bounded by \(\log 2\).
The inverse iterates decrease to the only nonnegative fixed point, zero.
After removing the atom the partial sums increase to the integral of \(\log((s+1)/s)\) on \(s>0\), including the infinite case.
This proves (2) with the summed trace normalization.
Before retraction the lower bound on the full logarithm controls the sum.
After retraction the size and coefficient bounds work in both directions because the construction has the stated bounds and \(Q\) contains \(-A\).
The uniformly bounded correction and equality of nullities therefore preserve exactly the separate tests and group ranges of C2220.

### Sources and limits

The recorded statement of Haa79, Lemma 1.4, gives the homogeneous estimate with the stated constant for the word metric of the finitely generated free group \(J\).
This resolves the attribution of the locally proved bound.
C1877 supplies a comparison with an earlier test at two regularization levels only.
No further source issue was found at these interfaces.
The review accepts the fixed input results in their stated scopes and does not re-audit their full proofs, primary literature or any Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2228 statement](../../claims/Yin_C_A2228_v1.md#statement) | All hypotheses and conclusions, including compatible bases, probability bounds and the separate tests. |
| [Finding](#finding) | [C2228 argument](../../claims/Yin_C_A2228_v1.md#argument) | Whole proof, including both Fox matrices, singular and logarithmic comparisons, simultaneous substitutions and telescoping. |
| [Finding](#finding) | [C2220](../../claims/Yin_C_A2220_v1.md#decision-reviewed-relative-fox) | Word and subgroup conditions, indexed presentation, last Fox block, missing edges and the scope and reductions of the tests. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Height inequality, multiplicativity and block shears. |
| [Finding](#finding) | [C2226](../../claims/Yin_C_A2226_v1.md#decision-reviewed-invariant-bases) | General obstruction for a free action on nonzero elements of the abelianized kernel. |
| [Finding](#finding) | [C1877](../../claims/Yin_C_A1877_v1.md#statement) | Comparison with its two regularizations only. |
| [Finding](#finding) | [Haa79](../literature/DR97/Yin_U005.md#haagerup-inequality-accepted-for-the-analytic-chain) | Recorded source statement for attribution of the homogeneous convolution estimate. |
