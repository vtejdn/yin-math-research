---
author: Yin
---
# Large finite subgroups confined to the low-dimensional cells

A finite subgroup of large order can force a large denominator for an assembly trace.
When it acts freely away from a graph, its order need only enter once, even if other subgroups have large fixed sets.
This allows the introduction of auxiliary virtually cyclic vertices while retaining one fixed bound for all the higher cells.

I developed this estimate for Yin on 23 December 2026 UTC for [A0005](../tasks/Yin_T_A0005_v1.md#contract) along [S2](../strategies/Yin_S_A0002.md#route).
It refines one use of [C1403](Yin_C_A1403_v1.md#decision-reviewed-assembly-bound).
The [permutation estimate](Yin_C_A1406_v1.md#statement) can be sharper when all the higher cells are free.

## Statement

For positive integers \(h,j\), define the integer \(b(h,j)\) with prime valuations
\[
 v_p(b(h,j))=
 \begin{cases}
     v_p(h)+v_p(j) & p\text{ odd},\ p\mid h,\text{ or }p=2,\ 4\mid h,\\
     1+v_p(j) & p\text{ odd},\ p\nmid h,\ (p-1)\mid j,\\
     0 & p\text{ odd},\ p\nmid h,\ (p-1)\nmid j,\\
     1 & p=2,\ 4\nmid h,\ j\text{ odd},\\
     2+v_2(j) & p=2,\ 4\nmid h,\ j\text{ even}.
 \end{cases}                                                       \tag{1}
\]
Only primes dividing \(h\) or at most \(j+1\) occur.
Put \(B(h,m)=\prod_{j=1}^m b(h,j)\), with empty product one.

1. Let \(G\) be countable discrete with a model for proper actions of dimension at most \(n\), and set \(m=\lfloor n/2\rfloor\).
   Let \(d\) be a common multiple of the finite subgroup orders, and \(h_j\) a common multiple of the stabilizer orders on open \(2j\)-cells for \(1\le j\le m\).
   The ordinary regular trace of complex assembly has denominator dividing
   \[
                         d\prod_{j=1}^m b(h_j,j).                   \tag{2}
   \]
   Primes outside \(d\) may be dropped.
   This applies to every subgroup with its own common multiples on the restricted model.
   One can likewise use (2) for the corresponding index on a single finite proper complex, with \(d\) bounding its isotropy orders by divisibility.
   In particular a common choice \(h_j=h\) gives the bound \(dB(h,m)\).

2. Under the finite-subtree hypotheses of [C1356](Yin_C_A1356_v1.md#two-trees-and-a-sufficient-condition), let \(K\) be a subgroup of the graph group.
   If \(K\) has such a model with \(d=\ell(K)<\infty\), the same bound holds for the least common denominator of all finite matrix ranks over \(\mathbb CK\).
   It suffices to have uniform bounds on these model data for the groups \(K_T\) there.
   In particular this gives a finite denominator whenever the original graph is finite and \(d\) is finite.

3. Consider finite trees of groups with the same finite-subtree hypotheses.
   Allow arbitrary word-hyperbolic vertices with proper models of dimension at most \(n\ge2\) and finite subgroup orders dividing \(h\).
   In addition allow virtually cyclic vertices with arbitrary finite subgroup orders.
   Require all edges to be virtually cyclic with finite subgroup orders dividing \(h\).
   If \(d\) is any common multiple of the finite subgroup orders in all vertices, the finite matrix ranks of the tree group have common denominator
   \[
                                  dB(h,m).                         \tag{3}
   \]
   In particular the factor \(B(h,m)\) is independent of the number of vertices, their hyperbolicity constants and the orders in the additional vertices.
   The same holds for ranks over the actual star-regular closure.

The trace is summed over matrix diagonals.
In part 3, \(d\) can be taken to be the least common multiple of the vertex bounds.
For any of the rank assertions one can take subgroups as well, retaining the same bounds.

## Argument

### Choosing the operation at each prime

Use [the skeletal calculation of C1403](Yin_C_A1403_v1.md#controlling-the-even-steps) on finite subcomplexes.
Fix \(p\mid d\) and localize at \(p\).
Start with the vertex multiple \(d\) of the idempotent with normalized regular fibers.
At each positive even step \(2j\) we only need
\[
                        (k,d)=1,\qquad k\equiv1\bmod h_j .
\]
Indeed the first condition makes the Adams operation \(\psi^k\) fix the rational idempotent by uniqueness and its action on characters.
The second makes it multiplication by \(k^j\) on the relative group of that step, by the Bott calculation on each disk.
An integral representative on the preceding skeleton extends as in C1403 since the possible obstruction is rationally zero and has torsion-free target.
Applying \(k^j-\psi^k\) to this extension removes the rational error.
Thus the cost at this step is at most \(v_p(k^j-1)\).
Odd steps need no multiplier.

Write \(h=h_j\).
Choose \(k\) locally at \(p\) first, keeping the residue to sufficiently high precision that \(v_p(k^j-1)\) stays unchanged.
One can also take \(k\equiv1\) modulo the prime-to-\(p\) part of \(hd\), by the Chinese remainder theorem.

* If \(p\) is odd and divides \(h\), or \(p=2\) and \(4\mid h\), take \(k=1+p^{v_p(h)}\) locally.
  Taking powers prime to \(p\) preserves the valuation of the difference from one, while each \(p\)-th power adds one by the binomial theorem.
* If \(p\) is odd and does not divide \(h\), choose a generator of the multiplicative group modulo \(p\).
  Among its lifts modulo \(p^2\) take one whose \((p-1)\)-st power differs from one modulo \(p^2\).
  This exists since adding \(p\) to a lift changes that power by a nonzero multiple of \(p\) modulo \(p^2\).
  The valuation is zero unless \(p-1\mid j\), in which case taking the remaining power gives \(1+v_p(j)\).
* For \(p=2\) and \(4\nmid h\) take \(k=3\) locally.
  Odd powers are three modulo four, and \(3^2-1\) has valuation three, with every further squaring increasing it by one.

This gives (1) at each step.
C1403 already clears primes outside \(d\) and identifies the idempotent pairing with the trace.
The uniformity on finite subcomplexes gives (2) by passage to the colimit.

### Proper models on the tree

For any finite subtree in part 2 the group \(K_T\) embeds in a word-hyperbolic group by [C1356, (1)](Yin_C_A1356_v1.md#conclusions-for-all-subgroups).
On its Cayley graph \(K_T\) acts freely on vertices.
Thus by [C1403, part 2 and its proof](Yin_C_A1403_v1.md#a-finite-dimensional-model-and-the-rank-bound) every finite complex group-ring rank on \(K_T\) is an assembly trace.
The restriction of a proper classifying model to a subgroup still has contractible fixed sets for finite subgroups and the cell stabilizers only decrease by inclusion and conjugacy.
Apply part 1 and the least common multiple formula in C1356.
Even if the graph is uncountable the argument at this step only uses the countable \(K_T\).

For the model assertion, over the Bass–Serre tree take proper classifying models for vertex and edge groups, induced to the graph group.
Attach cylinders of edge models along equivariant cellular maps to the two vertex models.
These maps exist by extending over cells using contractibility of the corresponding finite fixed sets.
Every finite subgroup fixes a nonempty subtree.
Above it the fixed sets form a tree of contractible spaces joined by mapping cylinders on contractible spaces.
They are contractible by adjoining leaves on finite subtrees and then using compactness on spheres and the CW criterion.
Infinite groups have no fixed points since all stabilizers are finite.
The dimension is bounded by the maximum of the vertex dimensions and one more than the edge dimensions.
For a finite graph as in part 2 these dimensions can be taken finite.
Indeed word-hyperbolic groups have the models of C1403, and one may use a restricted vertex model on an edge.

For part 3 use a point for finite groups and a line for infinite virtually cyclic groups, with the action on the line described below.
Thus every cell in dimension at least two comes from an ordinary vertex or from an edge cylinder, with stabilizer order dividing \(h\).
This gives (3).
The passage to the regular closure uses the integer combinations of nullities in [C399 v4, (8)](Yin_C_A0399_v4.md#dimension-groups-for-regular-closures).

### A line for a virtually cyclic group

For later use we record the finite kernel and a choice of normal cyclic subgroup.
Let \(E\) be infinite virtually cyclic and suppose all its finite subgroup orders divide \(h\).
There is an epimorphism \(\phi\) onto the translations of the integer line or the full group
\[
                D_\infty=\langle t,r:r^2=1,\ rtr=t^{-1}\rangle
\]
with \(t\) translation by one and \(r\) reflection at zero, with finite kernel \(F\).
Moreover there is an infinite cyclic normal subgroup \(C=\langle c\rangle\) with
\[
              \phi(c)=t^N,\qquad
              N=(h!)^2,\qquad [E:C]\le 2hN .                         \tag{4}
\]

To see this take a normal finite-index infinite cyclic subgroup by intersecting the conjugates of one.
Its centralizer \(E^+\) has index at most two.
The transfer to this cyclic subgroup on \(E^+\) is nonzero.
Explicitly, write the action by left multiplication on chosen representatives of the finite quotient as a permutation with integer shifts in the central cyclic group.
Summing the shifts gives a homomorphism, multiplying the generator's coordinate by the index on that subgroup.
Its kernel is finite since it meets that subgroup trivially.
The sum is unchanged on changing representatives by cancellation of the shifts, and conjugation by an element outside \(E^+\) negates it.
After dividing by the positive generator of its image it gives the required translation quotient on \(E^+\).
If a reversing coset occurs, the square of a representative lies in \(E^+\) and has height zero since it commutes with that representative.
Sending the representative to \(r\) gives the full dihedral quotient with the same finite kernel.
The action on the line, subdivided at half-integers, therefore gives the asserted proper model.

Choose a lift \(a\) of \(t\).
The element \(a^{h!}\) centralizes \(F\) since conjugation permutes its at most \(h\) elements.
Every conjugate of \(a^{h!}\) equals \(f a^{\pm h!}\) with \(f\in F\).
Raising to \(h!\) removes \(f\) and proves (4) with \(c=a^N\).

## Current assessment

[Selected decision](#decision-reviewed-even-cell-bound)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T12:21 |
| status | open |
| reason | The localized calculation, graph bounds and normalization in (4) await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Trace bounds from the individual even cell orders, application to the finite subtrees of C1356 and linear dependence on the common multiple in (3). |
| argument | [Argument](#argument) | Prime-dependent Adams operations, proper models over the Bass–Serre tree, passage to subgroup ranks and the explicit normal cyclic subgroup (4). |
| dependency | [C1403](Yin_C_A1403_v1.md#decision-reviewed-assembly-bound) | Fiber uniqueness, localized skeletal calculation, prime support, trace identity and rank representatives. |
| dependency | [C1356](Yin_C_A1356_v1.md#decision-reviewed-finite-subtrees) | Hyperbolic overgroups of finite subtrees and least common multiple formula for subgroups. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Dimension groups on passing to the regular closure. |

### Decision reviewed-even-cell-bound

| Field | Value |
| --- | --- |
| date | 2026-12-23T12:25 |
| status | proved |
| reason | I accept the proof and R1365. The local Adams operation needs the congruence only on the current cell stabilizers. This gives linear dependence on the common multiple in the auxiliary trees, and (4) supplies the simultaneous normal cyclic subgroups. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Trace bounds from the individual even cell orders, application to the finite subtrees of C1356 and linear dependence on the common multiple in (3). |
| argument | [Argument](#argument) | Prime-dependent Adams operations, proper models over the Bass–Serre tree, passage to subgroup ranks and the explicit normal cyclic subgroup (4). |
| dependency | [C1403](Yin_C_A1403_v1.md#decision-reviewed-assembly-bound) | Fiber uniqueness, localized skeletal calculation, prime support, trace identity and rank representatives. |
| dependency | [C1356](Yin_C_A1356_v1.md#decision-reviewed-finite-subtrees) | Hyperbolic overgroups of finite subtrees and least common multiple formula for subgroups. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Dimension groups on passing to the regular closure. |
| review | [R1365](../audits/reviews/Yin_R_A1365_v1.md#finding) | Independent review of all three assertions, prime exponents, the uniform model hypotheses and the normal cyclic subgroup. |
