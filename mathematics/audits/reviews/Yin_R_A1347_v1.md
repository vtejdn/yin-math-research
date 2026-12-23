---
author: Yin
---
# Independent review of sparse determinant tests and coset leakage

## Finding

At 2026-12-23T10:08 UTC I found the full statement and argument of [C1392 v1 through its initial decision](../../claims/Yin_C_A1392_v1.md#decision-initial) mathematically sound, including the examples.
I reviewed the proposal in a separate agent context for Yin, with no role in its development.
I read the fixed submission and checked its mathematical inputs at their invoked scopes without proposer discussion, defenses or prior findings on this submission.

### Overlap and the boundary constant

At each output coset the restricted adjoint row acts on its representative by exactly the terms selected in (6).
Right translation thus gives the squared norm of the sum of those terms applied to the rows of \(h^{1/2}\), including all cross terms.
Summing the vectors first recovers the row of \(BD_{\mathcal W}h^{1/2}\) since each term from column \(i\) occurs with total weight \(a_i\).
Counting incident output cosets once per row in each window gives a weighted count at most \(m\), even with different subgroups across the list.
The component in the kernel drops out of the pairing with \(h^{1/2}\), and the contribution above \(y\) is at most \(\sqrt{\rho p(h)p'}/2\le p'/2\).
Hence the low spectral mass is at least \(p'/4\) for the same projection for every list.
Summing against \(\sum h_j\le\pi\) gives (1).
The change of variables below \(\rho/(4m)\) gives \(dx/x=2\,dy/y\) and the lower endpoint in (7) only enlarges the integration range.
Zero padding preserves the positive singular values in the rectangular case.

If \(H=\langle S\rangle\) satisfies \(D\), the singleton set \(T=\{H\}\) has zero boundary.
In the other direction C466 gives a rational negative trace even for logarithm \(-\infty\).
The same polynomial has nonnegative trace on the cut matrix because the norm bound applies there and \(p(0)=0\).
All intermediate input cosets in a diagonal product lie in the stated word ball around the initial coset.
The omitted paths therefore affect at most \(w\delta D_R\) starting cosets, with trace error at most \(2Cl\) per coset, giving (8).
The nontriviality condition is a finite disjunction on the marking.
C1359 v2 excludes all solutions satisfying \(D\), so the finite inconsistency search terminates.
Since \(P_0\) itself is nontrivial, at least one test has a negative value.
The finite minimum of the rational bounds works for all nontrivial images, including inside larger ambient groups.

### Sparse equations and integration

Per input there are \(1+q+2d=4+6d\) variables and as many rows.
Disjoint uses of copies give both sparsity bounds.
The signed triangular pivot has bounded inverse and elimination leaves \(A\), so the graph comparison in C482 applies with equal nullities.
The shears and the pivot have ordinary logarithm zero with the summed trace.
Multiplicativity therefore gives (3) for injective \(A\), including zero ordinary determinant.

The chain estimate charges each edge at most \(q^2\) times, and disjointness of the pairs permits the same bound on the replacement errors in (10).
On each boundary pair, absence of one auxiliary value costs at least \(\|v\|_2^2\).
When both signs are present on both sides, minimizing over a common auxiliary vector for each sign gives \(\tfrac12\sum_{\sigma=\pm1}\|s_jv-\sigma v\|_2^2=2\|v\|_2^2\).
Summing over \(j\) gives the bound on root mass, also valid for empty root sets.
The two remaining estimates give a coefficient at most \(12q^2(2q+1)+(8q^2+3)\kappa\le50q^3\) on \(E\) after multiplication by \(\kappa\).
Dividing by the normalization \(9\) gives (4) window by window.
Compression of the square dominates the square of the compression, so the positive functional normalized by window mass gives the squared estimate for the Gram matrix with normalization \(81\).
Zero mass contributes nothing, and the spectral compression bound for leakage needs no coverage condition.

After inversion of coset representatives in C584, each index \(j\) accounts for at most \(3n+2n\) occurrences in each crossing direction, with the same boundary size for the inverse label.
Taking the infimum at fixed \(u\) gives (11) and allows monotone convergence when \(\kappa=0\).
For positive \(\kappa\) the upper interval is empty if \(\kappa\ge1\), and otherwise its excess over \(K\log3\) is at most \(5n/e\).
On the lower interval removal of the roots costs dimension at most \(n\), and the remaining auxiliary operator has no kernel.
Its full integral is \((K-n)\log3\), while \(v/\sqrt\gamma\le\sqrt{450q^3}\).
The numerical bound on \(5/e+\tfrac12\log(450q^3)\) holds at \(q=7\) and its derivative is below \(1.5\) thereafter.
Thus the total is below \(4K\), and \(\rho\log(12/\rho)+32<40\).
Finite subsums followed by monotone convergence give the countable bound.
The identity example has full mass and squared output at most \(3K\) before normalization, proving the claimed order.
The bound for arbitrary labels with \(\gamma>0\) follows directly from the cutoff.

### Transfers and source scope

The support embedding preserves spectral measure, and the circuit size before padding is at most \(2k+3(k+r)\), including empty rows.
With six labels the enlargement factor is \(40\).
The bound on positive logarithms costs at most \(K\log3\), while the negative part can only increase under the two spectral comparisons.
This proves the transfer even with kernels, and squaring doubles the omitted-zero logarithm.
The finitely many templates at bounded complexity and the fixed torsion-free **uniform** test in C1359 v2 give the stated quantifiers.

In the C1222 examples one nonzero profile suffices to show failure of \(D\) on each fixed group, independently of the profile then prescribed.
The labelled positions form a matching and simultaneous placement on the diagonal by separate permutations preserves the scalar restrictions and commuting monomial up to sign.
Taking open thresholds from below gives domination of the rearrangements.
Their \(L^1\) difference is the difference of the positive logarithmic integrals divided by \(DL\), bounded by \(K\log3/(DL)\) with the required rate.
For C1114 the lower tail forces failure of \(D\) by integration, injectivity survives both eliminations, and replacing \(t\) by \(t/2\) preserves the claimed exponent in both cases.

I found no missing source at the invoked scope.
I checked the cited project interfaces and the recorded bounded determinant source units, relying on the established input results without a fresh audit of their entire dependency chains or original publications.
This finding covers neither completion of A0006 nor an estimate for all unmodified matrices.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1392 statement](../../claims/Yin_C_A1392_v1.md#statement) | All quantifiers, (1)–(5), effective bound, sharp order, determinant reductions and examples. |
| [Finding](#finding) | [C1392 argument](../../claims/Yin_C_A1392_v1.md#argument) | Whole proof through (6)–(11), constants, spectral transfers, both profile versions and both tail examples. |
| [Finding](#finding) | [A0006 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Omitted-zero convention and individual and uniform questions addressed by the reductions. |
| [Finding](#finding) | [C1381](../../claims/Yin_C_A1381_v1.md#decision-reviewed-moving-windows) | Windows, coset trace, row patterns (12) and compressed leakage (4). |
| [Finding](#finding) | [C466](../../claims/Yin_C_A0466_v1.md#decision-reviewed-finite-tests) | Polynomial majorants (2)–(3) and finite inconsistency search. |
| [Finding](#finding) | [C1359 v2](../../claims/Yin_C_A1359_v2.md#decision-reviewed-local-development) | Six generators, excluded images, embeddings, preservation of torsion-freeness and fixed uniform test. |
| [Finding](#finding) | [C482](../../claims/Yin_C_A0482_v1.md#decision-reviewed-fixed-template) | Elimination (4), nullities and signed circuit reduction before padding. |
| [Finding](#finding) | [FK52](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Ordinary bounded determinant products including vanishing determinants. |
| [Finding](#finding) | [HS07](../literature/HS07/Yin_U001.md#block-trace-weights) | Triangular blocks and shears with summed traces. |
| [Finding](#finding) | [C584](../../claims/Yin_C_A0584_v1.md#decision-reviewed-coset-losses) | Truncated logarithm on positive singular values and two crossing ranks in (6). |
| [Finding](#finding) | [C448](../../claims/Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold) | Comparison (4) on the restricted auxiliary subspace. |
| [Finding](#finding) | [C1222](../../claims/Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | Fixed groups, pencil conditions, rearrangements, size, loss and step function rate. |
| [Finding](#finding) | [C1114](../../claims/Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Injectivity and tail (1) in the finitely presented and conditional torsion-free cases. |
