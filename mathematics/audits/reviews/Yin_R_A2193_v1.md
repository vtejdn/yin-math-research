---
author: Yin
---

# Small singular values on labelled edges at the critical dimension

## Finding

At 2026-12-29T02:45 UTC I found no gap in the full statement and argument of [C2227 v1](../../claims/Yin_C_A2227_v1.md#decision-initial), including (2)–(4).
I reviewed the proposal through its initial decision, Git blob `c01427258dcab4c0fc805f69c796ac6f64c4f2d1`, as a separate Codex agent uninvolved in developing the proof.
I read the proposal first, then the four fixed inputs at the scopes below and the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) for comparison.
I received no development discussion, author defense or prior review finding.

**The critical metric.**
The greedy basis has cumulative excess at least one at every proper prefix, so its exponent gains at least the range of the ordered weights.
This proves coercivity on the zero-sum hyperplane, which is a point for \(d=1\).
At a minimizing point strict concavity gives uniqueness of the maximizing positive matrix even if its weights vary.
One-sided variations within each pair force every active derivative to equal the pair maximum.
Consequently all maximizers have the same gradient in \(y\), justifying the two difference bounds in the argument.
The gradient is constant across pairs and its sum is \(d\).
Thus (5) holds even for inactive letters, whose norm can equal one.

A weight-one vector exhausts its direction in (5), which justifies every omission in (6).
For open pairs the positive fixed vector bounds powers of \(E\) by diagonal conjugation to a stochastic matrix.
On the other columns the weighted flow into the open pairs is bounded by the loss of column mass under \(A\).
Summing after multiplication by \(A^h\) telescopes, so the off-diagonal block stays bounded even if both diagonal blocks have spectral radius one.
This verifies (7), also when either class is empty.

**Finite graphs and the tree.**
Below half the girth each pair of states permits at most one path across all the lengths in (8).
Each formal word contributes from at most the stated number of starts, independently of its unitary multipliers.
The long average therefore has squared norm at most \(K_0 R/(m-l)\le1/4\).
Reading one state per edge gives the required norm bound since \(m=O(n)\) for \(l\le n\), while \(l>n\) forces a forest with \(L^n=0\).
For \(x=f=1_{[0,u]}(|D|)\), the bounded left inverse of the state map gives \(\mathrm t f\le C\mathrm t(z^*z)\).
Using the operator norm of the residual in (9) gives \(O(nmu^2)\), and the short average gives \(O(n/k+nku^2)\).
The ranges meet at \(1/m\).
On the tree, tracing from the identity gives the same short-average estimate per vertex at every length, including for a subset of the letters.
Letting \(u\) decrease to zero excludes an atom there.

**The matching law.**
The fixed pools and logarithmic girth in C2106 meet the switch hypotheses of C2105.
The error in multiplying the successive conditional bounds is controlled by \(O(l_n(l_n+q^{l_n+1})/n)=o(1)\).
Counting the \(e-a\) interiors gives precisely the remaining factor \(\rho^{-a}\) in (11).
For (10) the two row bounds on the positive vector of C2106, divided by its corresponding entries, are at most
\[
 \frac{16524}{129^2}+3\rho^2,\qquad
 \frac{16525\rho^2+2}{5}.
\]
Both are below \(149/150\).

The common start and \(k\) ends bound the leaves.
After pruning and suppression, stationarity on directed edges and the two walks with equal endpoints give \(b=O_{k,A}(\log(b+1))\).
Girth bounds repetitions in each direction, so the finitely many chain traversals leave only polynomially many length choices.
Keeping the first traversal of each chain costs at most \(C e^{-\sigma h}\) after summing its labels by Cauchy–Schwarz, in either orientation.
Tree images have at least \(j\) edges and cyclic images have at least \(l_n\) with \(v\le e\), giving both terms of (12).

At fixed radius the conditional upper bound summed over positive excesses gives convergence in total variation to sampling from the remaining pool.
Two independent uniform roots have asymptotically disjoint explorations with independent limiting types.
This controls each fixed initial segment of (14) by variance, while the normalized polynomially weighted tail of (12) vanishes in the iterated limit.
Taking \(A c_0\sigma>1\) also makes the unnormalized first moment at \(m\) tend to zero.
These events use only absolute path weights on the original graphs, so all transports and deletions are covered simultaneously for each fixed choice of vectors and moment order.

**Inverse moments and splitting.**
The row and column sums give the operator estimate independently of trace atoms.
In the even trace expansion, cyclic rotation preserves the product of transition probabilities and the return probabilities are at most one, proving (15).
Bounded left and right multipliers preserve the resulting estimates by spectral projection comparison and adjoints.
Multiplication of the left inverse by the polar isometry recovers \(|D|^{-1}\).
Splitting a tight subset preserves (1) on the quotient by adjoining that subset.
Backward substitution on the retained spectral spaces loses at most \(d\) powers of \(\delta\).
Projection of the low space onto the discarded space is injective, so polar decomposition bounds its trace even in a diffuse algebra.
This yields exponent \(1/d\) in (2), and in (3) the choice of even \(k>dp\) gives both \(d/k<1/p\) and an integrable power \(k/d>p\).
The logarithmic bounds follow by integration, with \(p=1\) sufficient on the random graphs.

**Scope and sources.**
The two constant spaces of C1920 have full row rank and the strict proper-subset inequalities at its specified minimum.
Left translation on each input coset gives the stated unitary at the opposite end and preserves distinct outgoing letters when all outputs are retained.
The lower bound on \(D^*D\) and \(\mathrm t|B^{-1}|^2\ge e^s\mathrm t f\) give (4), which exceeds the indicated cost for polynomial \(n\), \(\mathrm t f\ge1\) and sufficiently large \(s\).
C2006 supplies only the comparison format.
I found the declared project inputs adequate at these uses and took the fixed matching law from C2106 without re-auditing its external sources.
This finding covers neither identification of equal group labels nor the unrestricted determinant questions of A0006.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2227_v1.md#statement) | All paired dimension hypotheses, finite and tree conclusions, probability quantifiers, logarithmic bounds and coset comparison. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2227_v1.md#argument) | Whole proof from the metric and choice of orientations through averaging, path counts, moment estimates and triangular splitting. |
| [Finding](#finding) | [C2105](../../claims/Yin_C_A2105_v1.md#decision-reviewed-path-concentration) | Conditional switch estimate for fresh matches in (11) and bounded neighborhood explorations. |
| [Finding](#finding) | [C2106](../../claims/Yin_C_A2106_v1.md#decision-reviewed-weighted-words) | Original two matching laws, squared turn contraction in (10) and the bounded chain argument adapted to (12). |
| [Finding](#finding) | [C1920](../../claims/Yin_C_A1920_v1.md#decision-reviewed-completions) | Strict paired dimensions of both constant spaces under the stated minimality hypotheses. |
| [Finding](#finding) | [C2006](../../claims/Yin_C_A2006_v1.md#decision-reviewed-free-divisibility) | Full output coset norm and cost in its (1) as the comparison format for (4). |
