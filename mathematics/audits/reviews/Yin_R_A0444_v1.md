---
author: Yin
---

# Independent review of path ranks for freely independent group labels

## Finding

Reviewed at 2026-12-13T22:08 UTC for Yin.
I reviewed the [initial C501 candidate](../../claims/Yin_C_A0501_v1.md#decision-initial) of 2026-12-13T21:59 UTC in a separate agent context.
The unfiltered file had Git blob hash `800bde1cc90f0d89694a6611e0f6363365585825`.
I took no part in developing the proof and received the candidate locator and review instructions without the proposer's dialogue, defenses or prior conclusions about C501.
I formed my findings from the candidate, the [A0006 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the cited mathematical inputs before consulting reviews of the antecedents.

**Verdict.** The whole argument establishes both path estimates, the lower bound for implementations with the prescribed separate coefficients, and the existence of alternative permutation choices giving short products.
The last construction permits new choices of permutations for \(k=2^d\).
The lower bound leaves open implementations that only reproduce an evaluated operator, and this review makes no determination of the determinant questions in A0006.

### Forest and distinct labels

At a vertex, any prefix and suffix concatenate to a path since another common vertex would give a directed cycle.
In a simple cycle of the bipartite graph the factors \((h_i g_i)^{-1}(h_i g_{i+1})\) multiply to the identity by cancellation of the \(g_i\).
As a word in the chosen free generators this product is reduced by incident distinctness, first at each row and then at each intervening column.
For (1), different nonzero entries come from different complete paths through the vertex.
For (2), after deleting the outside blocks, group cancellation gives incident distinctness from the different row and column labels.

In (3) the two retained edges in each active column force a leaf row in each nontrivial component.
Removing the leaf and its matched column preserves both retained edges at every remaining column.
Even in the original matrix on the matched vertices, a directed cycle of off-diagonal entries would alternate with the matching in the forest.
Thus ordering the pairs gives an upper triangular matrix.
Projection from its closed range to the last row has final support equal to the last diagonal range projection.
By polar decomposition its initial support has the same sum trace, and its kernel inside the closed range contains the closed range of the preceding columns.
Induction gives the sum of the diagonal ranks as a lower bound, including for rectangular blocks and nonclosed images.
Compression to the matched vertices cannot increase rank.

At each vertex the matrix of concatenated products factors through a single copy of trace one.
For (1) every prefix with a nonzero continuation has a positive maximum, so following the fixed choices preserves extendibility.
There is at most one nonzero path with no departure, including when all products vanish.
After a last departure the prefix and departing arrow determine every later choice.
For a fixed arrow the charged columns are therefore distinct, and the different preferred first arrow witnesses a second suffix of at least the charged rank even in a tie.
Equation (3) bounds the sum for that arrow by one.

### Cancellations and signs

Each complete path through \(v\) contributes to just one operator entry of one block, including at the formal endpoint positions.
Rank subadditivity gives the asserted upper estimate on \(\epsilon_v\), and subtracting the outside blocks increases the rank by at most \(\epsilon_v\).
For \(C_f\ne0\) the sink block has nonzero sum of entries, so its unique suffix is preferred.
The source has only one prefix and exempts at most one label, of rank at most one.
The remaining indicators telescope from zero to one along each path, regardless of vanishing intermediate blocks.

For \(e:u\to v\), fixing \(g,h\) fixes \(f=h x_e g\).
The identities \(B^u_{h x_e,e}=(\sum_j B^v_{h,j})U_e\) and \(A^v_{x_e g,e}=U_e(\sum_i A^u_{g,i})\) give exactly (6) in both endpoint blocks.
Summing one row or column is composition with bounded maps, so either block rank bounds this contribution, even when it vanishes by cancellation.
For a positive difference the preference at \(v\) fixes \(h\) and the unpreferred block at \(u\) costs at most \(b_{u,g}\).
For a negative difference the preference at \(u\) fixes \(h x_e\) and the unpreferred block at \(v\) costs at most \(b_{v,x_e g}\).
Zero columns cost zero in either case.
Injectivity of \(g\mapsto x_e g\) gives \(2+\epsilon_u+\epsilon_v\) per arrow by (4).
Summation counts each actual incident arrow once at each end, including parallel copies, with only the single possible source exception.

### Separate coefficients and short products

I checked the counting input of C500 directly.
In distinct direct factors the commuting copies of a trace-\(1/2\) projection have independent fair bits by the product trace.
The two counts force all \(n\) differing positions on the \(B\) side to be zero and those on the \(L\) side to be one.
The common \(2n^2\) positions must have their central count, whose probability is at least \(1/(2(2n+1))\) by the variance \(n^2/2\) and maximality of the central mass.
For either choice of \(n\) in C500 and C501, \(4^n\le1024k\) and \(n=O(1+\log k)\).
Since \(w_i\) commutes with \(T\) and \(v_j\) with \(S\), each compressed coefficient is \(w_i\pi v_j^{-1}\) and has rank \(\theta\), unchanged by unitary factors.
The \(k^2\) prescribed free labels thus require total rank at least \(c_1 k/(1+\log k)\) for some absolute \(c_1>0\).
With no nonzero outside paths, (2) gives \(a\ge(c_1 k/(1+\log k)-1)/2\), which eventually exceeds any fixed power of \(1+\log k\).
Vanishing outside output coefficients alone allows nonzero outside blocks, whose contributions must cancel in the corresponding total sums.

Conditioning on all but the two letters at a differing bit makes the two permutation words independent uniform translates, with conditional law independent of the fixed letters.
Within each word the restrictions to the preserved set and its complement are independent uniform permutations.
Given the first event, the next inside sample succeeds with probability at most \(((n^2+n)/(2n^2+n))^n\le 2^{1-n}\).
For a prescribed \(r\)-subset of the old outside sample the inclusion probability in the new one is at most \((n/M)^r\) by sampling without replacement.
The probability of the required outside bits is therefore at most \(2^{-n}(1+n/M)^n<2^{1-n}\) since \(M\ge2n^2\).
Exchanging zeros and ones gives the other family.
Pointwise the excess of the count over the union indicator is bounded by the number of intersecting pairs.
Thus the expected combined deficit is at most \(8\binom{k}{2}\theta 4^{-n}\le k\theta/64\) for the new \(n\), and a simultaneous deterministic choice exists.
Projection of the semidirect product to the acting free group places any torsion in the torsion-free base.

Expanding the ordered binomials gives each binary word once.
The compression with a scalar identity between the sums factors through \(\pi\), so its rank is at most \(\theta\).
The labels \(z_{ij}=w_i v_j^{-1}\) satisfy \(z_{ij}z_{i'j}^{-1}z_{i'j'}z_{ij'}^{-1}=1\) for distinct indices in each direction.
These products do not supply the separate free labels or insert arbitrary matrix entries.

### Source coverage

I found no missing substantive source input at this scope.
The suffix argument in C485 and the directed graph on matched pairs in C207 are antecedents of locally proved estimates.
The example \(a_i b_j a_i^{-1}\) is free because each maximal run of common \(i\) leaves a reduced nonempty word on the \(b_j\), separated from the next run by \(a_i^{-1}a_{i'}\ne1\).
In the illustrative C482 construction, projection onto the free factor still identifies the subgroup of the modified list with the original free subgroup, so the prescribed map defines the associated isomorphism for the HNN extension.
I used the [recorded normal-form input](../../claims/Yin_C_A0377_v3.md#normal-form-source) for this illustration without rechecking the original source proof.
The path bounds require no such extension.
I used only the counting and compression calculations of C500 and did not review its other assertions or assume its full conclusion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Initial decision](../../claims/Yin_C_A0501_v1.md#decision-initial) | Candidate of 2026-12-13T21:59 UTC and its declared mathematical inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0501_v1.md#statement) | Both bounds, outside contributions, separate free coefficients and existence of short products for the permutation sums. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0501_v1.md#argument) | Whole proof including partial ranks, path assignment, signs, block sums, overlap constants and limits of the application. |
| [Finding](#finding) | [C500 counts](../../claims/Yin_C_A0500_v1.md#two-counting-conditions) | Conditions on the fair bits, trace, commuting permutations and pairwise bounds for the join deficits. |
| [Finding](#finding) | [C500 compression](../../claims/Yin_C_A0500_v1.md#one-integral-entry) | Only the order of the unitary factors and projections in (6) for the individual coefficients. |
| [Finding](#finding) | [C485 suffixes](../../claims/Yin_C_A0485_v1.md#where-the-suffix-product-becomes-unique) | Precedent for assigning paths to arrows and replacing suffixes. |
| [Finding](#finding) | [C207 matching](../../claims/Yin_C_A0207_v1.md#localization-and-the-weighted-matching) | Precedent for the graph on matched pairs and the cycle argument. |
| [Finding](#finding) | [C482 lists](../../claims/Yin_C_A0482_v1.md#reading-a-list-of-group-elements-by-binary-addresses) | Applicability of the free list construction in (6) to the illustrative labels. |
| [Finding](#finding) | [C377 normal form](../../claims/Yin_C_A0377_v3.md#normal-form-source) | Recorded DW13 v3 base embedding for the HNN illustration only. |
