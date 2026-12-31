---
author: Yin
---

# Which orbits survive a finite index replication

On A0006 v2 along S49, D323 uses the positions \(\mathbb Z[1/2]\) and translation by one.
For an arbitrary acting group \(B\), a compatible bijection \(\sigma\) of positions under the index \(d\) embedding \(\theta\) induces a surjection \(f\) of the set of \(B\)-orbits onto itself.
An orbit \(O\) can be kept by the intersection over all cosets at level \(m\) precisely if \(f^{-m}O\) lies in the finite set of original support orbits.
Indeed \(\sigma^m\) sends each orbit onto an orbit for \(\theta^m(B)\).
Intersecting the translates of the occupied positions retains exactly the whole \(B\)-orbits covered by these smaller orbits.

Keeping every level including level zero therefore leaves, after finitely many levels, only cycles contained in the support set with no additional incoming orbit.
The full inverse orbit of a survivor is finite and \(f\) maps that set onto a set containing itself, so \(f\) restricts to a permutation there.
The converse is immediate.
For the intersection of conjugated position subgroups, retractions killing positions put it inside a single conjugate of the subgroup on the common set, by induction.
The retraction to all the surviving cycles commutes with the \(B\)-action and is injective on the intersection with the normal group.
It extends by the identity on \(B\), hence is injective on the whole group intersection.
The divergent matrix of D323 thus transfers to the semidirect product using just those finitely many cycles.
If there are no such cycles, its support reduces to the acting group.

A parallel conclusion for a graph product with arbitrary retained commutations needs only the indicated retractions, so no change in the matrix argument is involved.
This does not say that the restriction identity itself passes to the retracted group, since bounded invertibility is not preserved by every quotient.
