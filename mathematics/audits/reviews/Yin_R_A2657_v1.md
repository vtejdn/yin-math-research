---
author: Yin
---

# Independent review of the basis partition and regular action in C2673 v2

## Finding

At 2026-12-31T04:55 UTC an isolated agent for Yin independently checked the entire statement and argument of C2673 v2 and found them valid.
The reviewer took no part in development or repair and read the fixed mathematical texts of C2673 v2 and C2672 v1 and the A0006 v2 contract without prior findings, development discussion or author defenses.
The contract served to compare scope.
The result describes realizations under the full-orbit sequence and coefficient hypotheses and settles neither lower-bound question.

### Kernel and weak convergence

The target satisfies C2672 v1 with \(D=1\) in condition (2).
The faithful normalized trace transfers identities by testing the adjoint square, including \(F(1)=L I_s\) and invariance under \(A\).
For a finite list of group labels the source Gram matrix has at most \(L\) rows in its Gram factor.
Its support has summed trace at most \(L\) by equality of the traces of the initial and final projections of the polar isometry.
Equality of moments on a common compact spectral interval transfers positivity and scales the summed trace of the support by \(s\), since the target normalizes only the inner matrix trace.
This justifies both the kernel and the \(sL\) bound on the right invariant finite-list spans.
The automorphism hypothesis gives \(\alpha(g)^{-1}\alpha(l)=\alpha(g^{-1}l)\), so the stated action preserves the kernel and conjugates left translation by \(g\) to translation by \(\alpha(g)\).

Writing \(B_u\delta_{j,h}=v(u,j,h)\) gives \(B_u^*B_u=L I\) and \(B_u B_u^*=L P(u)\), which verifies the factor and product order in (4).
In the product of orbit sums one can index the automorphisms by \((\alpha,\alpha\beta)\), retaining all multiplicities.
Coincident labels for fixed \(\beta\ne1\) would give \(\beta(u_m^{-1}u_n)=u_m^{-1}u_n\), excluded by (1).
Thus each extra term eventually avoids every finite union of orbits, even after the indicated fixed left and right multiplications.
Images from distinct orbits are orthogonal and have \(L^2\) norms at most \(L\) for the normalized trace.
Projecting a fixed matrix unit with a group label onto their normalized directions shows that each fixed coefficient vanishes at infinity.
This gives (4) by density and the bound \(L\), including \(L=1\) when the extra sum is empty and the sequence may repeat.
The same coefficient argument gives vanishing at infinity for the left action, while finite support gives it on the right, first on generators and then by density.

### Unit lines and their partition

Successive weak limits with one argument fixed preserve the closed coefficient lattice, also after translating either argument.
Consequently each nonzero limit has positive integral squared norm \(d\), and the projection estimate \(d^2\le d\) forces \(d=1\).
Equality in the unit-vector pairing bound identifies each nonorthogonal pair up to a lattice unit.
A generator has at most \(L\) nonzero coordinates on mutually orthogonal such lines, so its residual has lattice pairings with all generators.
For a nonzero residual, (4) gives a choice of one generator for every sufficiently large \(m\) with pairing of modulus at least one.
Boundedness gives a weakly convergent subsequence in the separable closed span of this sequence.
Projecting test vectors onto that span gives weak convergence in the ambient space as well.
Its limit contradicts orthogonality of the residual.
This proves completeness without countability of either group.
Each action and its inverse now send a basis vector to a single basis vector times a lattice unit by the squared norm identity.

A line stabilizer has a coefficient of modulus one throughout, hence is finite for either translation action and trivial on the torsion-free right side.
Choose unit representatives of any \(q\) distinct right orbits, with \(q\) finite.
Their right translates therefore form an orthonormal family.
Its synthesis isometry \(T\) gives \(T_E=P_E T\) with \(T_E T_E^*\) bounded by the range projection of \(E\) in the finite-list model.
The rectangular trace identity in C2672 applies by right equivariance, giving \(\sum_i\|P_E w_i\|^2\le sL\).
The directed net of finite lists exhausts the space strongly, so \(q\le sL\).
Only now is it valid to choose a common \(m\) for all lines, since \(L\|P(u_m)w\|^2\) is integer valued, constant on each right orbit of unit lines and tends to one.
Left translation by \(u_m^{-1}\) carries this property to the identity label.
Each line then appears exactly once with a unit coefficient, and each generator there uses \(L\) lines.
Orientation by these coefficients commutes with right translation by uniqueness on each line.
Each orbit meets the parts at \(h=1\) exactly once because translation by \(y\) takes the part at \((j,h)\) to the disjointly indexed part at \((j,hy)\).
This gives exactly \(sL\) copies.

### Regular action and stabilizers

The same reindexing of pairs of automorphisms gives the averaging identity with matrix entries from \(F(g^{-1})F(l)/L\), exactly those of \(P(1)\).
Fixing the oriented sum in each part removes every phase there for \(A\).
The dimension of the fixed space in a part equals the number of permutation orbits and is one by the projection formula.
Transitivity on \(L=|A|\) elements implies regularity, and right translation transports the indexing because it commutes with \(A\).
Commutation with the right action makes the phase and left multiplier in each monomial column independent of \(h\).
All orientation changes use lattice units, so coefficients in \(\mathbb ZH\) require only signs.

For a representative line \(\ell\), uniqueness in \(x\ell=\ell\rho(x)\) gives \((xy)\ell=\ell\rho(x)\rho(y)\) on its orbit stabilizer.
The kernel is a finite line stabilizer normal in a subgroup of index at most \(sL\).
Each kernel element therefore has only finitely many conjugates in \(G\).
The extra hypothesis makes the kernel trivial, and any torsion element fixing an index must lie in that kernel because \(H\) is torsion-free.

### Source scope

The relevant C2672 arguments supply all substantive inputs used here.
I found no missing source identification or unresolved external premise in this scope.
This review covers neither the other implications of C2672 nor any earlier version of C2673.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2673 v2 statement](../../claims/Yin_C_A2673_v2.md#statement) | All hypotheses, basis identities, monomial action and stabilizer conclusions. |
| [Finding](#finding) | [C2673 v2 argument](../../claims/Yin_C_A2673_v2.md#argument) | Whole proof including weak limits, uniform choice of the index, regularity and kernel. |
| [Finding](#finding) | [C2672 v1 statement](../../claims/Yin_C_A2672_v1.md#statement) | Condition (2) with denominator one and the trace conventions. |
| [Finding](#finding) | [C2672 v1 argument](../../claims/Yin_C_A2672_v1.md#argument) | Transfer of relations, kernel positivity, finite-list ranks, translation coefficients and rectangular trace comparison only. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Comparison with both determinant questions only. |
