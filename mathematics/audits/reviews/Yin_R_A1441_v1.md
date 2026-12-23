---
author: Yin
---
# Logarithmic profiles on cubic covers of logarithmic girth

## Finding

At 2026-12-23T21:40 UTC I independently checked the full [C1484 proposal](../../claims/Yin_C_A1484_v1.md#decision-initial) dated 2026-12-23T21:37 UTC.
I find the statement proved, including the two specializations and the bound for sequences with possible kernels.
I had no part in developing the proof.
I read the fixed submission and its mathematical inputs in isolation from development discussions, defenses and prior findings on this submission.
I checked the cited results at their uses and accepted the underlying pencil theorem, without repeating its arithmetic construction or assessing Task completion.

### The graph and the cost of elimination

After the first reflection the maximum is unique.
Changing a different coordinate \(b\) replaces it by \(2h+2a-b>h\) for the maximum \(h\) and remaining positive coordinate \(a\).
For a nonempty reduced word of length at most \(g\), some entry of its matrix minus the identity is therefore nonzero and has magnitude at most \(5^g+1<2^k\).
This excludes loops, coincident generators and reduced cycles through length \(g\).
The congruence kernels are additive subgroups of the matrices modulo two, and \(k=O(g)\).
The determinant distinguishes the two sides even after reduction.
Even translations and coordinate permutations give transitivity on edges preserving the sides.
The full translation group is transitive on vertices and has two-power order, so an odd number of nonzero kernel vectors would force a constant one, impossible in odd degree.

Every edge lies on a cycle by transitivity.
The three equal contributions to a diagonal entry of \(C_g C_g^{-1}\) give \(1/3\), so deletion retains determinant factor \(2/3\) and gives inverse entry \(1/2\).
The distance between the exposed endpoints follows by closing any remaining path with the deleted edge.
The integer determinant and degree bound even give \(\|D_g^{-1}\|\le3^{l_g-1}\).
Thus the new graph meets every condition used in the last substitution of C1483.
The disjoint copies use a direct sum of pivots, so the two shears, pivots and inverse operations cost \(\exp(O(l_g))\) in norm independently of their multiplicity.
Earlier operations have fixed degree and generator bounds.

### The entire singular list and the specializations

The direct sum in C1222 gives \(D=n\lceil L\rceil\le M\) even for \(f=0\).
The fixed finitely presented torsion-free choice \(V_*\) works for the prescribed generating list, and extension to the free product preserves the pencil law by right cosets.
With \(l_g\le L^{\eta/4}\) and \(M\le m=O(M)\), one obtains
\[
  \frac{N}{DL}=O(L^{-3\eta/4}),\qquad
  \frac{Nl_g}{DL}=O(L^{-\eta/2}).
\]
If \(N\le L^K\), then \(g\ge(\kappa/(2K))\log N\) eventually.

The [product estimate](../../claims/Yin_C_A1311_v1.md#elementary-comparisons-and-minimality) applies in both directions to the full factorization in C1483.
Taking the outer factors at their norms bounds each upper singular tail by the other at a threshold divided by \(\exp(O(l_g))\).
This compares the full quantiles almost everywhere, including at atoms.
The negative logarithms divided by \(L\) therefore differ by \(O(l_g/L)\) over length \(N/D\), with zero depths from stabilization.
This proves the claimed transfer for every profile and the stated step function rate.
Polar decomposition identifies both diagonal blocks of the absolute adjacency up to unitary equivalence with \(|B|\), accounting for \(2D\) and \(2N\).
The positive log error is at most \(N\log3\), so the signed limit follows and positive integral gives (2), for example with \(\gamma=\eta/(4K)\).

Setting the pencil letters to one gives determinant of absolute value one by the commuting monomial identity.
The separate generator pairs and free letters still close up along spanning identity paths, preserving connectivity.
Each original occurrence follows one edge through all substitutions.
Thus at most \(3M\) labels change and \(M/N\to0\) by growth of tree balls in the replacement graphs.
For both specializations the invertible pivots and scalar give the same correction \(p\log9+3m\log|\det D_g|-m\log2\).
The [multiplicativity and shear identities](../../claims/Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) apply to the bounded invertible factors, also for the trivial group.

### Tree value and source scope

Projection preserves absence of immediate reversals.
Below the base girth the only closed walks reduce to the empty walk, so every root gives the tree moments and compact support gives weak convergence.
For \(t>0\) the resolvents exist and the differentiated integrand is locally uniformly bounded.
The branch and root denominators have respectively two and three positive contributions \(r\) because \(i^2=-1\).
Multiplying \(r/(1+r^2)\) by \(dt/dr=-1/r^2-2\) gives \(-1/r-r/(1+r^2)\).
The primitive agrees with \(\log t+o(1)\) at infinity and tends to \(\tfrac12\log(4/3)\) at zero.
Monotone convergence after subtraction from a constant proves integrability and excludes an atom at zero.
For fixed \(\epsilon\) the omitted mass correction \(-\mu_n(\{0\})\log\epsilon\) thus vanishes before removing the truncation.

The cited project inputs suffice for the proof.
For attribution of the finite-base limit I also checked [Abért, Glasner and Virág, AGV16, arXiv v3, §1.2, p. 3 and Proposition 14, pp. 11–12](https://arxiv.org/pdf/1111.2080v3#page=11).
Girth tending to infinity gives their local convergence, and multiplication of their Markov operator by three gives cubic adjacency.
C1484 proves the cover limit and logarithmic assertions directly.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1484_v1.md#statement) | All quantifiers, (1)–(3), step functions, specializations, finite bases, varying covers and omitted kernels. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1484_v1.md#argument) | Whole proof from the reflection construction through quantitative elimination, quantiles, logarithms, connectivity and the tree calculation. |
| [Finding](#finding) | [C1222](../../claims/Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | Fixed group, pencil restrictions and determinant in (2), approximation and rate in (3), direct sum and scale in (12). |
| [Finding](#finding) | [C1483](../../claims/Yin_C_A1483_v1.md#decision-reviewed-cubic-covers) | Graph and trace conventions, construction before substitution, required properties of the replacement, full factorization and pivot corrections. |
