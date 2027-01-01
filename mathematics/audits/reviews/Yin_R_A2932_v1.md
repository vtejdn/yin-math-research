---
author: Yin
---

# Independent review of the two word lengths in C2942 v1

## Finding

On 2027-01-01T18:56 UTC I independently checked the full [statement](../../claims/Yin_C_A2942_v1.md#statement) and [argument](../../claims/Yin_C_A2942_v1.md#argument) for Yin.
I had no part in developing the proof.
I received the fixed mathematics, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract), the permitted dependencies and the review instructions in isolation, without prior project findings, assessments or development discussion.
I find the claim proved at its stated scope, with the upstream results used as inputs at the interfaces checked below.

### Point multiplicity

For fixed \(z\), words of multiplicity greater than \(B\) reach at most \(2^n/B\) points.
This rules out any fixed positive exceptional density as \(B\) grows under (1).
Conversely, removing fewer than \(\eta 2^n/2\) exceptions leaves at least \(\eta 2^n/(2B)\) distinct images of any set in (1).
Adding a common letter on the left preserves all previous coincidences, so the exceptional probabilities are nondecreasing in length at each threshold.
Failure at a single \(z\) thus gives a common positive lower bound at every sufficiently large length for each fixed threshold, allowing integer thresholds increasing to infinity in stages.

In the graph of \(K\backslash F\), cancelling backtracks in concatenated generator loops keeps all reduced loops in their finite vertex set.
An inverse-letter walk confined there forever from any one vertex for every choice of letters would give a finite nonempty invariant set, since both generators act by permutations.
Thus there is a uniform positive escape probability in a fixed number of steps.
More than \(2^l\) coincident words force a pair involving the sampled word whose common prefix has length less than \(n-l\).
The reduced quotient after deleting that prefix starts with the inverse of the sampled suffix of length \(l\), giving the required exponentially small probability.
For \(l\ge n\) the event is empty.
The [cyclic coset count](../../claims/Yin_C_A2773_v1.md#cyclic-stabilizers) also applies directly to the fiber of any point with cyclic stabilizer.

### Selecting the subgroups

The finite union bound for \(S\) gives one multiplicity bound \(B_0\) after discarding at most half the words.
The passage from word quadruples to image quadruples costs at most \(B_0^4\).
In the positive case the image set has size comparable to \(N=2^n\), since three images determine the fourth.
This supplies precisely the energy hypothesis in [C2898](../../claims/Yin_C_A2898_v1.md#from-positive-energy-to-small-products) for the [graph count](../../claims/Yin_C_A2549_v1.md#a-large-subset-with-few-differences) and [popular differences](../../claims/Yin_C_A2549_v1.md#from-differences-to-an-ordered-subgroup).
If the selected set lies in the translate \(P y\) of those differences, its \(j\)-fold difference products lie in \(y^{-1}P^{2j}y\).
The cover of \(P^2\) gives the left coset in (10) by conjugating the subgroup by \(y^{-1}\).

I checked the [Gupta source unit](../literature/Gup26/Yin_U001.md#from-the-local-box-to-a-global-subgroup) against Gup26, arXiv v2, [pp. 1–2](../../literature/pdf/Gup26.pdf#page=1) and the [proof of Corollary 1.2(1), p. 33](../../literature/pdf/Gup26.pdf#page=33).
The centers in C2549 (7) meet the symmetry and containment requirements.
Torsion-freeness kills the finite normal subgroup and successive final segments of the bounded list of generators give the cyclic central factors.
This justifies the bounded height used in the minimization.

For the [frequent suffix argument](../../claims/Yin_C_A2898_v1.md#aligning-the-difference-groups), every successful prefix embeds \(J\) into \(L_n\).
Hence a maximal list height exists, and the difference group of the combined list for a frequent pair contains both images of \(J\) with finite index by [strict height drop](../../claims/Yin_C_A2774_v1.md#counting-the-possible-prefixes).
At fixed \(q\) there are finitely many pairs, so prefixes with conflicting classes have negligible density.
If \(J\) were trivial, (1) at \(v_0(x)\) for sufficiently large fixed \(q\) and averaging would give a frequent pair with distinct images, increasing the height.
Here classes are taken among subgroups of \(G\), so the action is by bijections even before proving that \(J\) is abelian.

The success density \(c_0\) gives a class atom of mass at least \(c_0/2\) at each fixed \(q\).
In the [ordered atom argument](../../claims/Yin_C_A2776_v1.md#an-atom-persisting-at-unbounded-lengths) take \(s\) last with limiting mass at least \(c_0/4\).
The strict gap and vanishing squared distance between the two pushed distributions give the eventual exact shift of the top sets.
Fix \(q\) beyond that time.
Discarding small conditional fractions and conflicts leaves success probability at least \(3c_0/4-o(1)\) among all prefixes.
Thus one class at time \(n-l\) accounts for a positive fraction of prefixes.

For fixed \(1\ne z\in Z(J)\), (1) now gives \(\gg 2^{n-l}\) images.
Commensurability of centers and uniqueness of roots inside the torsion-free nilpotent \(L_n\) give an abelian group of rank at most \(h(J)\) generated by these images.
Multiplication on the right by the images separates representatives of its occupied left cosets, while (10) bounds the total product set by \(O(N)\).
The densest coset therefore retains positive word density.
Minimality on all subsequences forces equality of its rank, \(h(J)\) and \(h(L_n)\) eventually.
Commuting powers then give abelian \(L_n\), and every successful \(uJ\) has finite index there.
The same minimization excludes even a varying lower-rank coset with positive density on a subsequence.

### Class orbits and the mixed count

For each fixed \(1\ne z\in J\), the successful images commute and their differences number \(O_z(2^{n-l})\).
In [C2941's commensuration argument](../../claims/Yin_C_A2941_v1.md#applying-the-norm-test-to-actual-group-elements) the rational subspace supplies just such a \(z\).
Keeping one quotient state and prefixing a fixed return word preserves positive density at the new length, commutation and the difference bound.
Condition (1) gives enough distinct points there, and one representative per point suffices for the annulus probability.
The common-power map on the commuting images and the real quotient on the rational vectors are injective, so the sphere alternative is also excluded.
All uses of (1) concern fixed elements of \(D\), including \(v_0(x)\) and elements of \(J\).
No inverse invariance of \(D\) or uniform constant over \(D\) enters.

I checked the [norm test](../../claims/Yin_C_A2941_v1.md#norms-at-a-fixed-word-length) against [BQ16, arXiv v1, Theorem 4.11(a),(c), p. 26](../../literature/pdf/BQ16--arxiv-v1.pdf#page=26).
The finite-index irreducibility test and exponential return tail still give strong irreducibility and the second logarithmic moment after scalar centering.
The uniformity in direction used in [passing to letters](../../claims/Yin_C_A2941_v1.md#passing-from-returns-to-letters) and the unbounded projective image criterion are present.
I accept both external theorems at these uses without re-auditing their full proofs.
I found no missing source input affecting the argument.

The [disjointness argument](../../claims/Yin_C_A2941_v1.md#why-both-classes-must-move) applies to each chosen \(\Lambda\)-orbit, since a repeat would give a finite invariant union for both letters.
Further dense restrictions preserve each earlier coset, the uniform lower-rank bound and any negligible quadruple count.
Fixing the common prefix costs a bounded factor.
Deletion is injective there and acts on images by the same \(p_d^{-1}\), preserving multiplicities and energies.
For each ordered pair the shorter class lies in \(E_{y,n-r_y-d}\), so at most one \(d\) is forbidden.
The extra choice beyond \(|S|^2\) and a subsequence give one fixed shift for every pair.

In (12) the two differences are \(s'^{-1}s\) and \(t'^{-1}t\).
Each multiplicity is at most \(B_0 N\) and the total on either side is at most \(N^2\).
Cauchy–Schwarz therefore suffices if one squared sum is \(o(N^3)\).
Otherwise noncommensurability makes the intersection lower rank on at least one side.
For a fixed first word, the other image on that side lies in a single left coset, transported back by \(p_d\) on the shorter side.
The uniform bound gives \(o(N^2)\) pairs even if the side varies, hence \(o(N^3)\) collisions.
Division by \(|U_n|^4\) and the square root give (3).

### Spectral conclusions and limits

The comparison concerns approximation of the identity on the same projection with \(N\,\mathrm tQ\) bounded below.
For every length at most \(n\), \(t2^{-|w|}\ge T\) and \((wB)^2\le wB\) give (13).
Right multiplication by \(B_e^{-1}\) places it on the left after taking adjoints, making the error bound valid without commutation with \(Q\).
The two errors cost at most \((2/8+1/64)\mathrm tQ\) in the inner product.
The finite matrix coefficients in \(XY^*\) leave (3) unchanged in order, forcing \(N\,\mathrm tQ=o(1)\).
For empty support off the identity the same error bound contradicts \(Q\ne0\) directly.
Under (6) the [square-root iteration](../../claims/Yin_C_A2897_v1.md#testing-the-remaining-labels) costs \(C_0^{1-2^{-n}}\le C_0\).

In [C2771](../../claims/Yin_C_A2771_v1.md#the-gram-equation) take \(\alpha=a^{-1},\ \beta=b^{-1}\).
The two marginal tails in [C1327 (5)](../../claims/Yin_C_A1327_v1.md#two-products-with-given-marginal-laws) are those of \(P^{1/2}\) with normalized trace.
Replacing the cutoff parameter by \(t/2\) and summing the matrix trace gives a lower limit at least \(k\log q\) for \(P\).
Closing the upper endpoint can only increase the tail, and injectivity gives zero mass at zero.
Equality of support traces gives injectivity of \(A^*\), hence \(P_e>0\).
With \(H\) generated by the support of \(P\), the [fixed continuation choice](../../claims/Yin_C_A2771_v1.md#cutting-a-finite-list) and [explicit exponent](../../claims/Yin_C_A2771_v1.md#keeping-an-explicit-exponent) apply to all positive words, including the empty word.
The [coset Gram bound](../../claims/Yin_C_A2075_v1.md#restricting-positive-matrices) costs at most the number of labels of \(A\).
Thus (4) holds for a single \(B\) with \(B_e=P_e\) and exponent parameter \(2^{-|v|}\), giving the contradiction under (1) on (8).

This finding covers C2942 v1 and the applicability of its inputs.
It gives no independent certification of every upstream proof.
The rate in (5) need not be integrable, and excluding this Gram identity under (1) leaves both determinant questions in the contract open.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2942_v1.md#statement) | All point, word, spectral and Gram assertions, with their quantifiers and limitations. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2942_v1.md#argument) | Entire proof through the smaller subgroup application, including the changes to the upstream hypotheses and the mixed collision estimate. |
