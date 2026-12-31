---
author: Yin
---

# Which changes of lamps persist through a rigid shift?

For A0006 v2 on S49, D269 used an amenable position group to reuse a comparison in changing the lamps.
C1812 gives ordinary small rank couplings when the shifts are fixed and nearby abelian lamps vary, even with no amenability on the shift group.
The reusable comparison asks that the two groups actually embed as groups and that a unitary in a group von Neumann algebra almost intertwine the embeddings.
Can this stronger comparison hold for arbitrary shifts?
Use the spectral gap on permutation representations, with C533 as a comparison for the relative property (T) hypothesis.

Fix an infinite group \(P\) with finitely many specified marks testing a positive gap on the complements of the invariant vectors in permutation representations.
Let \(A_i\) have generating \(m\)-tuples.
Suppose both \(A_i\wr P\) embed in one group \(J\), and \(Z\in\mathcal N(J)\) is a unitary with small rank errors on the paired marks.
Its coefficient vector on \(J\) has norm one and is almost invariant under \(x\mapsto s_1 x s_0^{-1}\), with displacement at most twice the square root of the rank error.
Thus all but small mass is on points with finite orbit for the shifts of \(P\).
If the error is small enough depending only on \(m\) and the position gap, there is a point \(x\) in such an orbit for which all \(a_{1,i}x a_{0,i}^{-1}\) also have finite shift orbit.

The common stabilizer of these points has finite index in the infinite group \(P\) and is infinite.
For each of its \(p\)'s we obtain
\[
       a_{1,i,e}x a_{0,i,e}^{-1}
                           =a_{1,i,p}x a_{0,i,p}^{-1}.
\]
It follows that conjugation by \(x\) identifies the paired generators \(a_{0,i,p}^{-1}a_{0,i,e}\) with \(a_{1,i,p}^{-1}a_{1,i,e}\) on these positions.
Three positions suffice for this to identify all relations of the marked lamp groups.
Taking commutators using two distinct auxiliary positions gives all basic commutators at the identity position.
Conjugating by products of differences gives all their conjugates supported there, since projection at the identity is onto.
Do the same at each position.
Modulo these commutators the differences give the kernel of total addition.
For a relation it is important to keep the word read at the identity position fixed even on the other side.
A word in the differences gives as other components a product of the inverses of the letters in that order, which can be corrected by words realizing commutators at those other positions.
Those correcting words have identity component at the root on both sides.
This forces the same marked relations.

The two marked cyclic groups \((1,N)\) and \((1,N+1)\) thus give a gap for comparisons by one group-algebra unitary under such an infinite shift.
The ordinary rank comparison tends to zero by C1812.
This remains a statement about one comparison procedure.
The role of general nonamenable positions is more subtle since almost invariant vectors need not concentrate on the finite orbits.
