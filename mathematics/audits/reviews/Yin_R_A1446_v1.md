---
author: Yin
---
# Prescribing inverse entries at distinguished cubic vertices

## Finding

At 2026-12-23T22:03 UTC I independently checked the full [C1489 proposal](../../claims/Yin_C_A1489_v1.md#decision-initial) dated 2026-12-23T22:01 UTC for Yin.
I had no role in developing the proof and received no discussion, defense or earlier review of this proposal.
I read the statement and argument first, then checked the mathematical inputs at their uses.
The display of the prerequisite C1488 included its subsequent adoption entry beyond the requested initial decision.
I opened no review and checked its finite formulas directly, using no later finding.
The proof of C1489 passes, including the quantitative bounds and the cover consequence.

The triple sums are entries of \(C^{-1}C\), even if some incident rows coincide across triples.
Each cofactor has the same absolute value as the determinant of a submatrix of operator norm at most three.
Since \(d\) divides \(|\det C|\), multiplying the inverse entries by \(d\) gives the claimed numerator bound.
The quotient of \(C^{-1}\mathbb Z^N\) by \(\mathbb Z^N\) has order \(|\det C|\), as is also seen by comparing the volumes of fundamental domains.
The coordinate projection modulo integers maps it onto a group containing the classes of all columns of \(W\).
These generate \(\Lambda/\mathbb Z^k\) because the triple sums give the integer basis, proving the divisibility in (4).

The construction defines all three \(y_{b,l}\) for each \(x_b\), including those unused in the final sums.
Thus zero weights consume no extra arithmetic and cannot lower the input degree.
Each nonzero integer multiple costs at most two additions per binary digit, counting a doubling as two occurrences of the same summand.
Each intermediate output has its own unit pivot, with one final constraint per input, so the system is square and its signed size is \(O(L)\).
The added canceling pairs connect every remaining row and auxiliary column through the fixed row and column.
Each split consumes one unit of excess degree without increasing excess on the other side.
Its two parts stay joined through a new vertex even after all \(x_b\) are deleted.
These counts allow arbitrary initial degrees.

The two path lengths in auxiliary pairs give signs \((-1)^2\) and \((-1)^3\).
The degree deficits agree on the two sides, and no distinguished vertex has a deficit.
For the completion block \(D\) the displayed solution of \(Dv=e_1\) has \(v_1=0\) and \(\det D=9\), so all pairings have zero transfer.
In C1484 the reflection word bound and the modulus give a cubic graph of girth greater than \(g\) and size at most exponential in \(g\).
The two-group orbit argument excludes a nonzero adjacency kernel modulo two, and edge transitivity gives inverse entry \(1/3\).
Deleting an edge therefore leaves an invertible, connected link with transfer \((1/3)/(1-1/3)=1/2\).
Any cycle crossing a link traverses the two attachments and an internal path of length at least \(g-1\).
Separate copies eliminate parallel incidences and supply distinct new rows, each still joined to the old row after deletion of the distinguished columns.
The number of links is three times the previous side size, giving (3) after absorbing the absolute factors into the exponential.

The coefficient comparison depends on keeping all formal entries in the distinguished columns.
At each elimination the pivot and the coefficients to be cleared in its columns are constant, so the requisite row operations work for every \(z\).
In particular link elimination multiplies every old term by the same \(-1/2\), and duplicate columns in the inverse splitting steps are auxiliary.
After removing the common factor and undoing the remaining operations, the top block is exactly \(M(z)\).
The lower block on auxiliary columns can be reduced to the identity with constant operations.
Since \(M(\mathbf1)=dI_k\), block multiplication gives \((C^{-1}C(z))_{J,J}=d^{-1}M(z)\).
The variable \(z_{b,l}\) occurs only in position \((i_{b,l},j_b)\) of \(C(z)\), so its coefficient in position \(a,b\) of this block yields (1).
This also covers \(k=1\) and triples with zero or negative entries.
The upper bound on \(L\) and the inequalities \(N\ge1\), \(H\le3^N\) give both size bounds for fixed \(g,k\), including \(H=1\).

The first identity attachment at each distinguished column extends the connected remainder to a spanning identity subgraph.
Closed walks through that subgraph realize the other labels, so generation suffices for connectedness.
Ordering these columns last in \(C^{-1}B\) gives diagonal blocks \(I,S\) and upper block \(T\) as in C1488.
The right shear preserves nullity and its inverse sends \((0,v)\) to \((-Tv,v)\) on \(\ker S\), hence the kernel volume correction is nonnegative.
The left factor \(C\) contributes \(\log|\det C|\) and a complementary correction bounded below by \(-\nu(S)\log3\), since \(C^{-*}\) is bounded below by \(1/3\).
Both corrections vanish for injective inputs and are finite even when the logarithmic integral diverges to \(-\infty\).

The cited project arguments supply the stated interfaces.
I found no missing substantive source for these steps.
This review uses the metric identity of C347 v7 at its stated scope and makes no assessment of the sequence tests in C1488 or completion of either Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1489 statement](../../claims/Yin_C_A1489_v1.md#statement) | All rational arrays, girth, deletion and incident rows, size, index, single triple and covers. |
| [Finding](#finding) | [C1489 argument](../../claims/Yin_C_A1489_v1.md#argument) | Full necessity and construction, preservation of inputs, coefficient recovery and bounds. |
| [Finding](#finding) | [C781](../../claims/Yin_C_A0781_v1.md#a-sparse-pencil-with-the-same-kernel-dimension) | Signed binary sums with fresh outputs and triangular defining equations. |
| [Finding](#finding) | [C1483 splitting and paths](../../claims/Yin_C_A1483_v1.md#sparse-signed-equations-and-positive-paths) | Signed occurrences, degree reduction and path pivots. |
| [Finding](#finding) | [C1483 completion](../../claims/Yin_C_A1483_v1.md#completing-degrees-without-changing-the-equations) | Five-by-five pivot with identity labels and zero transfer. |
| [Finding](#finding) | [C1484 links](../../claims/Yin_C_A1484_v1.md#short-explicit-edge-replacements) | Size, girth, connectivity and deleted edge transfer using the rank-one calculation of C1483. |
| [Finding](#finding) | [C1488 finite matrix](../../claims/Yin_C_A1488_v1.md#the-finite-matrix) | Equations (1) and (2) with the prescribed weights and summed trace. |
| [Finding](#finding) | [C1488 calculation](../../claims/Yin_C_A1488_v1.md#exact-change-of-determinant-for-injective-covers) | Block factorization and the two volume corrections only. |
| [Finding](#finding) | [C347 v7](../../claims/Yin_C_A0347_v7.md#pseudodeterminants-under-a-change-of-metric) | Applicability of the complementary metric formulas to the shear and ordinary matrix. |
