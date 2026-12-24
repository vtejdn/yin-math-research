---
author: Yin
---

# Independent review of the cyclic row selection for four ordered terms

## Finding

At 2026-12-24T22:21 UTC I found the full statement and argument of [C1785 v1 through its initial decision](../../claims/Yin_C_A1785_v1.md#decision-initial) correct.
I reviewed the proposal for Yin as a separate agent who took no part in developing the proof.
I read the fixed proposal and then its mathematical inputs at the uses below, with no proposer discussion, defense, strategy material or prior review of this proposal.
This finding covers the stated character cases and the unconditional factorization when \(D=0\).
It leaves the remaining even orders open and makes no Task completion assessment.

### Characters and scores

For \(D=0\), the two binomial maxima multiply to \(\max(|u|,|v|)\max(1,|w/u|)\), the maximum of the four magnitudes since \(z=vw/u\).
For \(d=1\) the four heights are \(0,A,B,A+B\) with at least one of \(A,B\) nonzero by generation.
Maximization chooses each nonzero increment by its sign, leaving at most two terms, whose labels are distinct.
The binomial formula applies even for equal magnitudes because the quotient of the labels has infinite order.

For \(d>1\) the adjoint exchanges \(a,b\) with \(b^{-1},a^{-1}\), preserves the singular law by traciality and changes \(D\) to \(\overline D\).
The joint eigenspace in C1492 is defined over the cyclotomic field, so changing the character by a unit preserves the existence of a nonzero eigenvector.
In its extension formula reindexing by the second factor produces the multiplier \(\lambda(y)\) in \(V(xy)\).
Subtracting a multiple of \(\lambda-1\) leaves the restriction to \(N\) intact, so killing \(V(b)\) cannot also kill \(V(a)\).
With \(V(a)=1\) we get \(V(ab)=\zeta^s\), exactly compensating for the extra column shift by \(-s\) at a fixed row.

Each representative gives the same diagonal trace, so the induced trace is multiplied by \(d\).
Right translation by \(H\) adds a common real constant to the levels, also after finite row adjustments.
In C1493 a zero weight change around a directed cycle puts all its edges in optimal matchings, so increasing unused edge lengths slightly preserves nonpositive cycle sums.
The resulting longest path potentials retain the optimal union, including tied parallel edges.
This argument needs only the available scores and a perfect matching.
C1418 (3) applies on the countable kernel since comparisons are invariant, independently of any orderability hypothesis.
Its projection onto the current level eliminates all lower predecessors in the regularized stack, as required by the invariant order distance formula.
The comparison survives passage to \(\log(t^{-1}I+T^*T)\) by decreasing convergence with a bounded upper majorant for \(t\ge1\), including infinite negative logarithms.

### Feasibility, optimality and logarithms

Summing \(1+f_j-f_{j-r}\) over a class modulo \(g\) equates its count of ones with that of the class shifted by \(-r\).
Since \(\gcd(r,g)=1\), feasibility forces the total count to be divisible by \(g\).
For \(r=0\) each slot is single and avoiding zero scores gives a unique maximizing choice.
Otherwise lifting the inverse of \(r/k\) modulo \(d/k\) to a unit modulo \(d\) preserves \(g\).
The chosen length \(L\) and its complement are at least \(g\) since \(h\ge2\) and odd \(h\) here is at least three.
Thus shifting by \(k\) produces precisely the two disjoint intervals of double and empty slots.
Their starting points differ by a multiple of \(g\), and neither interval repeats a class.

At even \(h\) the two score zeros fall halfway between adjacent indices at the ends of the interval.
At odd \(d\) the largest scores at fixed cardinality can be taken consecutively by circular distance to the chosen center.
The geometric sum bound is largest among admissible sizes only at \(L\) and \(d-L\).
At \(L\) there is a strict cutoff between distances \((L-1)/2\) and \((L+1)/2\).
At \(d-L\) even a maximizing interval has a half-integral center displacement, so its positive modulus strictly exceeds its real part.
This proves uniqueness of the row choices without assuming uniqueness of the matching.

With one row per slot the two directions propagate around the entire cycle.
After diagonal scaling let \(c_j B_j\) be the preceding-column entry.
Eliminating \(h-1\) unit pivots leaves \(1+(-1)^{h-1}(\prod c_j)t_i^{-1}b^h t_i\) at the remaining index \(i\), since the group factors telescope in the order \(B_i B_{i-s}\cdots B_{i-(h-1)s}\).
The binomial formula and the removed scalars give the larger absolute matching product inside the logarithm.
At a double slot both incident columns are occupied, forcing the other rows successively from either side up to the empty slot.
The optimal union therefore splits off a two by two block of determinant \(D\) after removing unitary factors, including when \(h=2\).
Its contribution is at least \(2\log\eta\), and each remaining forced row contributes at least \(\log\eta\).
The cycles can be matched independently, giving the required lower bound \(d\log\eta\) before division by the trace factor.

### Consequences and source scope

For Gaussian integers each nonzero magnitude, including \(|D|\) when used, is at least one.
Finiteness from below implies injectivity by faithfulness, and the regular law persists in an ambient group by the coset decomposition.
The two base tables in C1784 have determinants \(-2,-1\), respectively, multiplied under scaling by \(p_0p_1q_0q_1\).
Noncyclic generation excludes every coincidence among the four labels, so the result applies to both tables under its character hypotheses.
Infinite abelianization gives a nonzero real character directly.
With finite abelianization and infinite metabelianization, \(G'\) has finite index and infinite finitely generated abelianization, giving the required eigencharacter by C1492.
This existence argument alone supplies no restriction on the two image orders.

I found no missing source input at the inspected scope.
For C513 I used the [recorded HS07 inspection](../literature/HS07/Yin_U001.md#affiliated-logarithms) of Proposition 2.6 in the author edition, p. 7.
Bounded matrices belong to its finite tracial setting after normalizing the matrix trace, and rescaling back preserves additivity of logarithms.
The shears are invertible and conjugate by a sign to their inverses, giving logarithm zero.
I did not re-audit the original source proof.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1785_v1.md#statement) | All coefficient and character cases, quantified bound, injectivity, ambient groups and metabelian scope. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1785_v1.md#argument) | Whole proof, including row scores, ties, cycle elimination and both interval arguments. |
| [Finding](#finding) | [C1492](../../claims/Yin_C_A1492_v1.md#decision-reviewed-odd-abelian-covers) | Eigencharacters, unit multiples, extension (4), induced trace and levels. |
| [Finding](#finding) | [C1493](../../claims/Yin_C_A1493_v1.md#decision-reviewed-optimal-permutations) | Finite row adjustments in the proof of (1) with parallel edges. |
| [Finding](#finding) | [C1418](../../claims/Yin_C_A1418_v1.md#decision-reviewed-ordered-matchings) | Equal-level comparison (3) on countable groups with invariant comparisons. |
| [Finding](#finding) | [C1414](../../claims/Yin_C_A1414_v1.md#distances) | Distance formula (1) for the normalized injective stack in C1418. |
| [Finding](#finding) | [C1491 v2](../../claims/Yin_C_A1491_v2.md#decision-reviewed-extreme-products) | Ordinary binomial logarithm for distinct labels. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Ordinary multiplicativity and bounded elementary shears. |
| [Finding](#finding) | [C1495](../../claims/Yin_C_A1495_v1.md#decision-reviewed-metabelian-quotient) | Existence of an eigencharacter from infinite metabelianization. |
| [Finding](#finding) | [C1784](../../claims/Yin_C_A1784_v1.md#statement) | Applicability to the two displayed coefficient tables only. |
