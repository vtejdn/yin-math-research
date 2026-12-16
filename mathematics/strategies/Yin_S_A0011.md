---
author: Yin
---
# Integral obstructions on finite direct powers

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0001_v1](../tasks/Yin_T_A0001_v1.md#contract) | Detect failure of integrality by rational matrices on bounded direct powers of the original group. |
| [Yin_T_A0004_v2](../tasks/Yin_T_A0004_v2.md#contract) | Test signed integral products, alternating tensors of left supports, and direct-power rational rank descent on finitely presented torsion-free groups. |

## Route

| Field | Value |
| --- | --- |
| parent | [Characteristic transfer through the integral product table](Yin_S_A0009.md#route) |
| disposition | paused |
| priority | Paused under parent Yin_S_A0009 (with no subroutes); direct-power field-of-definition and algebraic-to-complex rank comparisons under determinant bounds proceed in Yin_S_A0024 (C489, C496, and C497), direct-power determinant permanence in Yin_S_A0037, and integer-coefficient sofic tests in Yin_S_A0013, while the alternating Gram test remains a reserve filter for concrete product-table tuples. |

## Current allocation

This substrategy of [Yin_S_A0009](Yin_S_A0009.md#route) is paused with no subroutes.
It established direct-power alternating-tensor coefficient descent from $\mathbb C$ and number fields to $\mathbb Q$ together with an explicit original-group translation-segment Gram criterion for finite zero products.

Its retained results separate unconditional scalar-to-direct-power reductions from the surviving rational rank problem:
- External alternation across finite direct powers $G^k$ reduces complex and degree-$d$ number-field rank integrality to rational expressions on at most $j=\lfloor\log_2 d\rfloor+1$ factors ([C96 v1](../claims/Yin_C_A0096_v1.md#statement) and [C97 v2](../claims/Yin_C_A0097_v2.md#statement)) and controls central degree-$h$, generic-rank-$r$ pencils on $rh+1$ coordinates ([C96 v2](../claims/Yin_C_A0096_v2.md#statement)), while Galois matrix-unit divisibility $s^j\mid[K:K\cap D_{\mathbb Q}(G)]$ ([C104 v1](../claims/Yin_C_A0104_v1.md#statement)), biquadratic rational-closure norm systems ([C104 v2](../claims/Yin_C_A0104_v2.md#statement)), double-coset partner exclusions ([C104 v3](../claims/Yin_C_A0104_v3.md#statement) and [L66](../ledger/Yin_L_A0066_v1.md)), and Gardam biradial/type-quotient rank bounds ([C107](../claims/Yin_C_A0107_v1.md#statement) and [C109](../claims/Yin_C_A0109_v1.md#complex-rank-and-the-lift-of-a-character)) constrain field partners on fixed powers.
- Conversely, noncanonical-trace abelian and quaternion countermodels ([C100](../claims/Yin_C_A0100_v1.md#statement) and [C102](../claims/Yin_C_A0102_v1.md#statement)) and canonical-trace free word-ball approximations on arbitrary finite radii ([L65](../ledger/Yin_L_A0065_v1.md#scope)) prove that direct-power coefficient elimination removes complex scalars unconditionally only by transferring the full difficulty to rational rank integrality on $G^k$, which finite moment lists cannot supply.
- Active work on the surviving direct-power and field-of-definition questions now proceeds in dedicated routes: [Yin_S_A0024](Yin_S_A0024.md#route) establishes one-parameter direct-power induction to arbitrary complex coefficients ([C489](../claims/Yin_C_A0489_v1.md#decision-reviewed-complex-induction)) and recovers minimal fields of definition of regular ranks from rational division closures on direct powers ([C496](../claims/Yin_C_A0496_v1.md#decision-reviewed-coordinate-fields) and [C497](../claims/Yin_C_A0497_v1.md#decision-reviewed-scalar-recovery)), [Yin_S_A0013](Yin_S_A0013.md#route) tracks countable integer-coefficient tests ([C159](../claims/Yin_C_A0159_v1.md#statement) and [C162](../claims/Yin_C_A0162_v1.md#statement)), and [Yin_S_A0037](Yin_S_A0037.md#route) governs direct-power determinant permanence $D(G)\Rightarrow D^\infty(G)$.

The current reason for pausing is that coefficient descent onto $G^k$ supplies no independent rational rank certificate without a determinant bound (now managed in [Yin_S_A0024](Yin_S_A0024.md#route) and [Yin_S_A0037](Yin_S_A0037.md#route)), while the original-group alternating Gram filter awaits a concrete candidate support tuple from [Yin_S_A0009](Yin_S_A0009.md#current-allocation) or [Yin_S_A0010](Yin_S_A0010.md#route).
The unfinished obligation is an unconditional canonical-trace rank constraint on $D_{\mathbb Q}(G^k)$ without assuming $D(G)$, or a concrete zero-product support table escaping the $\rho(M)\le 1$ and three-label progression exclusions below.
Reconsideration is warranted only if a concrete candidate zero-product support tuple is isolated in [Yin_S_A0009](Yin_S_A0009.md#current-allocation) or [Yin_S_A0010](Yin_S_A0010.md#route), or if a canonical-trace obstruction distinguishes $D_{\mathbb Q}(G^k)$ from the arbitrary-radius word-ball models of [L65](../ledger/Yin_L_A0065_v1.md#scope).

## A finite-support test for the signed alternating factor

For distinct \(g_1,\ldots,g_a\in G\) and a nonempty finite set \(B\subset G\), take a unit vector \(v\) supported on \(B\).
The squared norm of \({\cal A}(g_1,\ldots,g_a)v^{\otimes a}\) is \(a!\det\Gamma(v)\), where \(\Gamma(v)\) is the Gram matrix of \(g_1v,\ldots,g_av\).
This follows by pairing the two permutations in the squared norm and summing over their relative permutation.
A zero product with right factor \(v\) and left support contained in the list forces this determinant to vanish.
It is enough here to test tensor powers of the same vector.

For \(i\ne j\) put \(x=g_i^{-1}g_j\).
Partition \(B\) into maximal consecutive segments for left translation by \(x\), and let \(L_{ij}\) be the largest segment size.
These are finite paths because \(x\) has infinite order.
Set \(M_{ii}=0\) and \(M_{ij}=\cos(\pi/(L_{ij}+1))\).
The matrix \(M\) is real symmetric because reversing a path preserves its length.
Compression of left translation by \(x\) to \(\ell^2(B)\) is a direct sum of finite one-step shifts.
For a path with \(L\) vertices, the real part of any unit scalar multiple of its shift is diagonally unitarily equivalent to half the path adjacency matrix.
The largest eigenvalue is \(\cos(\pi/(L+1))\), as follows from its sine eigenvectors.
Maximizing over the scalar phase bounds \(|\Gamma_{ij}(v)|\) by \(M_{ij}\).
Consequently, for every coefficient vector \(c\),
\[
         c^*\Gamma(v)c\ \ge\ \|c\|_2^2-|c|^{\mathsf T}M|c|
                       \ \ge\ (1-\rho(M))\|c\|_2^2 .
\]
Thus \(\rho(M)<1\) excludes every complex zero product on these supports.
This test uses just the actual translation segments, even if there are no real characters on the group.

At \(\rho(M)=1\), suppose both factors have the specified exact supports and their product vanishes.
The first inequality must be an equality term by term, since all entries of \(|c|\) are positive.
If \(L_{ij}>1\), any shorter segment for this pair has strictly smaller numerical radius.
Full support of \(v\) gives positive mass to that segment, so its presence makes \(|\Gamma_{ij}(v)|<M_{ij}\), a contradiction.
In particular three left labels have no such witness if each ratio has segments of length at most two and at least one ratio has both a two-vertex segment and an isolated vertex.
Indeed \(M_{ij}\le1/2\) gives \(\rho(M)\le1\), and the stated pair forces strictness at equality.
For an actual unresolved tuple, test the segment lengths and, in the equality case, the compatibility of the extremal path eigenvectors for the different ratios.
When \(\rho(M)>1\), the displayed lower bound alone gives no exclusion.

For three left labels, [C98 v1](../claims/Yin_C_A0098_v1.md#statement) eliminates all cases with segment lengths at most two (including three simultaneous perfect matchings, which torsion-freeness forbids), forcing at least two three-term progressions $b,xb,x^2b$ with expansion-controlled density ([C98 v2](../claims/Yin_C_A0098_v2.md#statement-and-counts)), constrained phase/modulus fibers ([C99](../claims/Yin_C_A0099_v1.md#statement)), and at most $|B|^2$ algebraic-unit projective eliminant rows ([C101](../claims/Yin_C_A0101_v1.md#statement)) to be checked against the full translation matrix.

## Group scope

For a finitely generated torsion-free group $G$, all finite direct powers $G^k$ embed simultaneously as lamp subgroups of the finitely generated torsion-free restricted wreath product $G\wr\mathbb Z$, so rational rank integrality on $G\wr\mathbb Z$ suffices for complex rank integrality on $G$ within the general torsion-free contract [Yin_T_A0001_v1](../tasks/Yin_T_A0001_v1.md#contract).
By contrast, $G\wr\mathbb Z$ is not finitely presented whenever $G$ is nontrivial, whereas each fixed finite direct power $G^k$ of a finitely presented torsion-free group remains finitely presented; consequently, bounded-power tests stay directly inside [Yin_T_A0004_v1](../tasks/Yin_T_A0004_v1.md#contract) while passing to $G\wr\mathbb Z$ stays in `A0004` only after further recursive-presentation embedding into Chiodo's universal finitely presented torsion-free group $U$.
In neither setting does direct-power embedding transfer integrality upward from $G$ to $G^k$ or $G\wr\mathbb Z$.
