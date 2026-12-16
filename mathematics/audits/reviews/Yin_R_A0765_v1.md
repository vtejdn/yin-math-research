---
author: Yin
---

# Multiplicity four and the nine colors in a complete pair table

## Finding

At 2026-12-16T17:30 UTC I found the entire statement and proof of [C812 v2](../../claims/Yin_C_A0812_v2.md#decision-initial) valid at Git blob `9d8516dac3380e7ed3833463dee75927f78c9856`.
I reviewed the fixed proof for Yin as a separate agent with no role in its development.
I received the candidate and scope without development discussions or defenses.
I formed and reported my first findings from the statement, argument and necessary inputs before consulting assessments or earlier reviews.
This result gives necessary conditions for equal sides with complete mate graphs and pair fibers.
It leaves both the existence of such a table at multiplicity four and the general [amenable domain question](../../tasks/Yin_T_A0002_v2.md#contract) open.

### The four lists and the two kinds of doubled edges

The extra visit in each row gives a matching by symmetry, and the column argument is identical.
Thus \(m\) is even, and \(m=2\) would give a finite nonempty set invariant under translation by a nonidentity element of infinite order.
For \(m\ge4\) the matching has at least two pairs, so the centered matching operator minus the identity has maximum eigenvalue zero on both sides.
This verifies equality in C795 with the signed eigenvalue convention.
The hypotheses include minimality for all coefficient choices, which gives separate generation and the finite grading of [C103](../../claims/Yin_C_A0103_v1.md#decision-minimal-support-degree).

The extra neighbor replaces the omitted direction because doubled partners have equal \(X\) or equal \(D\).
Consequently \(U_i\) carries the \(Y\) multiset onto the \(X\) multiset, and \(V_j^{-1}\) carries the \(P\) multiset onto the \(D\) multiset.
The identity labels identify each pair of multisets.
Separate generation and transitivity give constant multiplicities on all of \(\Omega\), including for the last two lists since their nonempty supports are invariant.
Their common size \(m\) makes all four multiplicities equal.
The zero sum of unit vectors excludes \(k=1\), and the balanced classes in C802 give \(4\mid n\).

Applying the inverse of each direction map gives both equivalences in (2).
The mate of an internal cell therefore stays in the same \((X,D)\) entry and contributes the opposite coefficient, proving (3).
At \(n=4\) the two sets of \(2m\) doubled cells are disjoint by the difference obstruction in C802 and exhaust the \(4m\) internal cells.
In \(M^{\mathsf T}M\) a doubled row pair occurs once per orientation, whereas a doubled column pair supplies two different ordered row pairs per orientation.
The latter pairs have the prescribed middle colors by (2) on each mate.
The diagonal of identical row labels adds \(4I\).
Exchanging the sides gives the other equation in (4).

### The column patterns

Of the nine choices of \((u,v)\) in (5), only \((0,0),(1,0),(0,1),(1,1),(2,2)\) give two values in \(\{0,1,2,3,6\}\).
For \(31\), the two differences ending at \(a''\) are distinct and exhaust \(t,t^{-1}\).
Their quotient in the order \(a^{-1}a''((a')^{-1}a'')^{-1}\) is \(g\).
For columns the analogous product \(b(b'')^{-1}(b'(b'')^{-1})^{-1}\) is \(t\).
The two square relations therefore give \(g^3=1\) or \(g^5=1\), both impossible.

In pattern \(4\) the whole \(4\times4\) rectangle is closed under mates, already contradicting minimality since \(k\ge2\).
The proof's separate reduction also works.
Monomials are units, and the support of a nonzero annihilator of a binomial would contain an infinite translation orbit.
The \(3\times3\) case leaves a singleton by parity, and removing one whole row or column leaves a singleton by completeness.
Left translation of the first factor and right translation of the second preserve the product partition and minimality.
Thus the normalized rectangle would require at least two directions of multiplicity at least four by the earlier argument alone.

For overlapping \(22\) columns, the shared row is exhausted by the two binomials.
Equation (7) forces identical opposite supports, and two \(211\) patterns on three positions have a common singleton.
At that position right multiplication by the inverse monomial gives \(A_{xq}=-A_{xp}z\) in the indicated order.
Left cancellation now identifies all \(B_{pd}=zB_{qd}\), preserving their support sizes.
The dot products would sum to \(10\) or \(14\), contrary to \(3(C_{pq}+E_{pq})\).
Disjointness transfers by nonnegativity in (4), and adjunction exchanges the roles of the two count matrices.

### Signed counts and components

Each class of four equal directions consists of one balanced class, since every finer class has size divisible by four.
The signs agree exactly on the two doubled pairs within that class.
Thus the signed product vanishes by mate cancellation and the two signed Gram matrices have the displayed signs.
Their product vanishes as well.
Its skew part gives \(3(EC-CE)=0\), so its symmetric equation is precisely (8).

For a \(1111\) column, each dot product is at most four.
The two inequalities from (4) leave exactly the six listed possibilities.
The diagonal of (8) gives \(5j=4l\) with \(0\le l\le4\), forcing both to vanish.
The eight neighbors contribute two cells each across the sixteen \((x,d)\) positions.
Every position needs a second cell since the given color contributes just one there, so each position receives exactly one additional cell.
A neighboring \(22\) column on either side would violate this since both dot products are positive.
Hence the pure and mixed columns occupy disjoint rows in each matrix.
The mixed columns occupy exactly \(h\) rows by the equal sums, and the disjoint triples require \(3s+3(h-s)\le2h\).
Thus \(h=0\).

On each edge, \(5(CE)_{pq}=4+2(C^2+E^2)_{pq}\) forces a positive even entry.
The eight lower bounds of two exhaust the row sum sixteen, giving \(CE=2F\).
Consequently \(F^2=8I+7F\), so every path of length two with distinct endpoints has adjacent endpoints.
Each component is complete of degree eight, with four neighbors of each kind.
This gives \(9\mid k\) and \(m\ge36\) at \(n=4\).
Otherwise \(n\ge8\), giving \(m\ge16\).
For \(k=2\) the singleton parts are permuted, so C801 gives restrictions with exactly \(m/2\) labels on one side.
Their annihilators need not use the original opposite support.
This yields the assertion at \(m=16\) and excludes \(k=2\) under individual minimality, giving \(m\ge24\) in that case.

### Dependencies and source scope

I checked the relevant arguments of C795, C801 and C802 and compared them with [R747](Yin_R_A0747_v1.md#finding), [R753](Yin_R_A0753_v1.md#finding) and [R754](Yin_R_A0754_v1.md#finding).
The normalized real grading used for transitivity and coefficient moduli vanishes by finiteness, with complex minimality as in [R139](Yin_R_A0139_v1.md#whole-finding).
The translated Gram limit gives the swaps and zero sums at equality.
For the doubled differences, [assembly surjectivity](../literature/HK97/Yin_U001.md#amenable-assembly) and [integrality of the trace](../literature/BCM04/Yin_U001.md#assembly-trace) apply to this countable torsion-free amenable group.
They exclude a nontrivial scalar kernel projection in the reduced algebra, giving the low positive spectrum in C795 (11).
The doubled squares in C802 would force opposite limiting phases on the same unit vectors for a common doubled difference.
Restoring each missing diagonal with its doubled partner gives the zero sum of squared sign sums.
For the two-part descent I checked the unit cancellation and the [finite-support extraction](../../claims/Yin_C_A0001_v1.md#matrix-boundary-estimate) used in [C1 v2](../../claims/Yin_C_A0001_v2.md#finite-scalar-descent-and-a-complete-conditional-kernel-witness), with [affiliated invertibility](../literature/MSY23/Yin_U004.md#msy23-u004) and [R2 v2](Yin_R_A0002_v2.md#whole-argument-finding).

I checked the original statements of BHV08, Corollary G.3.4 and [Theorem G.5.1](../../literature/pdf/BHV08--draft-2007.pdf#page=472), and [AP18, Section 2.2](../../literature/pdf/AP18.pdf#page=37).
Subgroups are closed in the discrete topology, finite sets of translates suffice for the Følner estimates, and the spectral operators are bounded and self-adjoint.
I accepted the external theorems at statement and applicability depth, reusing the cited source inspections for the assembly, trace and affiliated inputs.
I did not audit the external proofs and found no outstanding mathematical or source dependency for this claim.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0812_v2.md#statement) | All normalized minimal pair hypotheses, uniform multiplicities, nine-vertex components, support bounds and the eight-label restriction. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0812_v2.md#argument) | Whole argument through (1)–(8), both orientations, the smaller rectangle, all five pattern pairs, graph identity and two-part reduction. |
| [Finding](#finding) | [C795 v1](../../claims/Yin_C_A0795_v1.md#decision-reviewed-spectral-tests) | Centered eigenvalues, equality lists, unit moduli and the spectral vectors used for doubled differences. |
| [Finding](#finding) | [C801 v1](../../claims/Yin_C_A0801_v1.md#decision-reviewed-affine-descent) | Direction identities, separate generation, transitive permutation action and zero divisors from an invariant two-part partition. |
| [Finding](#finding) | [C802 v1](../../claims/Yin_C_A0802_v1.md#decision-reviewed-doubled-edges) | Disjoint doubled differences, balanced signs, coset refinements and multiplicities of equal directions. |
| [Finding](#finding) | [BHV08](../../literature/pdf/BHV08--draft-2007.pdf#page=463) | Draft of 23 February 2007, Corollary G.3.4, p. 457, for the subgroup generated by the normalized smaller rectangle. |
