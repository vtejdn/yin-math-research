---
author: Yin
---

# Per-occurrence logarithmic bounds for graph products with a permutation action

## Finding

At 2026-12-26T04:35 UTC I independently reviewed for Yin the entire statement and argument of [C1905 v1 as submitted](../../claims/Yin_C_A1905_v1.md#decision-initial) at 2026-12-26T04:33 UTC.
I had no part in development and received the fixed proposal in isolation, without development discussions, defenses or prior findings on it.
I formed my mathematical judgment from the proposal, the relevant Task contract and the mathematical inputs before checking the selected decisions and review coverage of the dependencies.
The argument establishes (2)–(4), sharpness in (3) and the stated rank and omitted-zero conclusions.

### Linearization and the trace identity

Eliminating the identity block gives \(sI_n+P^*P\), bounded below by \(sI_n\).
In each auxiliary chain the diagonal is the identity and successive substitutions reproduce the ordered word even for noncommuting coefficients.
The determinant product rule with summed traces applies to the bounded invertible pivots and shears, each shear having zero logarithm by unitary conjugacy to its inverse.
Thus \(\mathrm t\log|M|=2J_s(P)\).
The diagonal blocks of \(T^2\) are \(MM^*,M^*M\), unitarily equivalent since \(M\) is invertible.
This gives \(4J_s(P)\) for \(T\).
There are \(2N\) occurrences in \(M\), counting \(P\) and \(P^*\) separately.
Each yields a pair of transposed positions in \(T\) with at most two scalar indices and no attached shift.

For a polynomial trace at the identity of \(K\), each path uses finitely many marks.
Differentiation forces each distinct site once, even when visited repeatedly, keeping the others independent Bernoulli variables of parameter \(t\).
For \(x=ro\), moving an index \(u\) to \(ur\) replaces the action on a coefficient by \(\alpha_{r^{-1}}\alpha_{u^{-1}}\) on \(D\) and the same composition of translations on the graph and marks.
This takes the forced site to \(o\), commutes with every left shift and preserves the remaining product trace.
At \(rh\) the extra translation is by \(h^{-1}\), which preserves the forcing.
Consequently one trace per \(rH\) is exactly the identity coefficient trace over the stabilizer, with unit weight even when \(H\) is infinite.
Each pair of positions for a letter at \(x\) can change only on the unique coset \(rH\) with \(ro=x\).
Every uncancelled path visits one of these positions.
Taking \(F\) to contain all cosets reachable from these positions by at most \(\deg f\) shifts or inverse shifts therefore gives (5) exactly.

### Free addition and the corner estimate

The link commutes with \(W\), and \(H\) fixes \(W\) pointwise.
The group trace on the link times \(W\) factors, and taking the identity coefficient in \(H\) preserves the factorization with \(E\).
This gives the independent tensor law over \(B_0\).
Moving the shifts right in an alternating centered product preserves the two sides and membership outside \(L\).
Between consecutive nontrivial \(W\)-letters the intervening product lies in \(L(D_0\setminus L)L\), disjoint from \(L\).
Hence their copies in the free product over \(D_0/L\) have distinct consecutive indices.
The deletion presentation follows from the graph relations for any link, including the empty and full links.
The resulting expectation vanishes, also entrywise after amplification.
All occurrences at \(o\) are in the forced pencil, even those evaluating to the identity.
Thus the common remainder belongs to the first algebra and has exactly the same base-valued law in the two applications.

C1808 (1) now averages with total weight one over the amplified base.
For \(Z=D'+iQ\), \(Q>0\), congruence by \(Q^{1/2}\) reduces the real part of the traced logarithm to \(\mathrm t\log Q+J_1(Q^{-1/2}(X-D')Q^{-1/2})\), also the full logarithmic determinant by multiplicativity.
On eliminating the unchanged block of \(Z-X_i\), the same term \(\mathrm t\log|Z_{22}|\) cancels.
If \(\operatorname{Im}Z\ge dI\), evaluation on \((v,-Z_{22}^{-1}Z_{21}v)\) bounds the imaginary part of the Schur complement below by \(dI\).
The changed corner has size at most \(4N\), so (1) costs at most \(4Nc\), with zero cost for an empty corner.

For the virtually abelian application, C1813 constructs the common group at one vertex solely from the marked quotient and short relations.
The invariant saturated lattice gives a map onto every realization, and the same choice can be repeated throughout the orbit.
For \(p'\le p\) generators and \(q\le k\) cosets, the \(p'q-q+1\) nontree coordinates give exponents of length at most one in the coset matrix.
The trivial marking needs no estimate.
The congruence above only modifies coefficients in the independent factor.
With projected length \(a\ge c_{p,k}R\), C1811 (3) on \(\ell q\) rows costs at most \(2\ell q(\log 2)3^{p'q-q+1}/a\) before division by \(q\).
This is uniform in the coefficient algebra, the shift and the graph.

### Cyclic specialization and limits

In the cyclic case a row of width two requires both signs, hence at least two occurrences.
Removing the least exponent by a row unitary on the circle therefore gives total polynomial degree across rows at most \(4N\).
For \(Y=bU\), the mixed derivative of \(\frac12\mathfrak t\log(I+YY^*)\) equals \(\frac12\|(I+YY^*)^{-1/2}Y'(I+Y^*Y)^{-1/2}\|_{2,\mathfrak t}^2\) by trace cyclicity.
Scaling the rows by their degree bounds gives logarithmic growth coefficient at most \(4N\) since each row has trace one.
Thus C468 (6) bounds the root mean minus the circle mean by \(4N(\log 2)/q\).
The lower bound \(d\) on the least singular value on the circle justifies uniform convergence after subtracting the corner size times \(\log b\) at each fixed Schur argument.
For \(1+u^q\) the limiting circle logarithm is zero and the specialized one is \(\log 2\) for exactly \(q\) occurrences.

The difference of compressions has trace norm at most \(4N\cdot 2B\).
Cyclicity along their segment therefore bounds the polynomial replacement error by \(8NB\|f'-f_\epsilon'\|_\infty\), independently of the size of \(F\) and of \(t\).
This permits integration of (5) before the polynomial limit, with only fixed-size endpoint traces left.
Invertibility at both endpoints permits \(\epsilon\downarrow0\) for each \(s>0\).
Dividing by four and summing over the finitely many orbits used gives the asserted sign and constants.
The equivariant unitary labels define a homomorphism from the graph product into the unitary group of \(D\) because they commute across edges.
After collecting shifts, a trivial graph word therefore has trivial label product, while either nonidentity group component forces zero trace.
This proves the joint law used in (4).
Division by \(\frac12\log s<0\) reverses the inequality and gives nullities by bounded convergence on bounded spectra.
At equal nullity the common kernel term cancels, and decreasing convergence on the positive spectrum allows either omitted-zero logarithm to be \(-\infty\) subject to the inequality.

### Input coverage

The seven selected decisions below use the fixed statements and arguments covered by [R409](Yin_R_A0409_v1.md#lamp-comparison), [R1771](Yin_R_A1771_v1.md#finding), [R1773](Yin_R_A1773_v1.md#finding), [R1774](Yin_R_A1774_v1.md#finding), [R1775](Yin_R_A1775_v1.md#finding), [R1776](Yin_R_A1776_v1.md#finding) and [R1704](Yin_R_A1704_v1.md#finding), respectively, at the interfaces used here.
C1812 supplies context for the factor \(\log(b/a)\) obtained by integrating a uniform counting error against \(dv/v\) on \([a,b]\).
The proof uses neither its integer rank cases nor the free group determinant computations of C1744.
I checked the arbitrary base hypothesis of [BMS17, Theorem 2.2](../literature/BMS17/Yin_U001.md#operator-valued-transforms-and-subordination) and bounded multiplicativity in [HS07](../literature/HS07/Yin_U001.md#affiliated-logarithms) and [FK52](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) against the recorded source inspections.
R409 covers the disk formulas and circle mean.
I found no missing source input at this scope and did not re-audit the original papers.
This comparison alone does not settle the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1905 initial decision](../../claims/Yin_C_A1905_v1.md#decision-initial) | Fixed proposal and its selected mathematical inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1905_v1.md#statement) | All graph, action and coefficient hypotheses, (1)–(4), sharpness, ranks and equal-rank logarithms. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1905_v1.md#argument) | Whole argument including the occurrence counts, (5), freeness, finite corners, (6), uniform approximation and limits. |
| [Finding](#finding) | [C468](../../claims/Yin_C_A0468_v1.md#decision-reviewed-lamp-comparison) | Stabilizer trace, one-site differentiation and local comparison (6) for the normalized row traces. |
| [Finding](#finding) | [C1808](../../claims/Yin_C_A1808_v1.md#decision-reviewed-free-interpolation) | Averaging identity (1) and the real part of the traced logarithm over a finite amplified base. |
| [Finding](#finding) | [C1810](../../claims/Yin_C_A1810_v1.md#decision-reviewed-graph-markings) | Deletion over any link and the common quotient used in C1813. |
| [Finding](#finding) | [C1811](../../claims/Yin_C_A1811_v1.md#decision-reviewed-rank-coupling) | Single-inclusion Laurent estimate (3) at length one with independent operator coefficients. |
| [Finding](#finding) | [C1812](../../claims/Yin_C_A1812_v1.md#decision-reviewed-graph-coupling) | Permutation actions and the clipped logarithmic comparison for context. |
| [Finding](#finding) | [C1813](../../claims/Yin_C_A1813_v1.md#decision-reviewed-graph-upper) | Simultaneous marked cover, projected length and the affine estimate before free addition. |
| [Finding](#finding) | [C1744](../../claims/Yin_C_A1744_v1.md#decision-reviewed-exact-determinants) | Bounded determinant elimination and unit triangular chains for polynomial entries. |
