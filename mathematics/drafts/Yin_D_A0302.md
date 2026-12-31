---
author: Yin
---

# Can a rank-one limit be certified by a column with uniformly bounded inverses?

On 31 December 2026 UTC I continued [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#route).
In the limit of [C2731 (3)](../claims/Yin_C_A2731_v1.md#the-remaining-test), let \(S\) be the ring of values of expressions with uniformly bounded inverses along the sequence.
A nonzero \(S\)-column in the kernel would contradict C2731 (2), and so would a factorization over \(S\) through one coordinate.
In fact no stable factorization lowering rank is possible.
Here \(aS\cap bS=0\) since any equality \(ar=bs\) in the two by two matrix would force the same relation in the second row using \(d=b^*a^{-1}b\).
For the conditional obstruction none of \(a,b,d\) can vanish.
The principal right ideals of \(a,b\) are disjoint, although the bounded positive block is singular.

## An independent failure of the first certificate

Compare [C161](../claims/Yin_C_A0161_v1.md#statement) on the Ore condition for group-ring columns.
Use free generators \(u,v\) approached by their images in torsion-free nilpotent marked groups from [C393](../claims/Yin_C_A0393_v1.md#the-passage-to-free-groups-and-other-separated-groups).
For \(R=(1-u,\ 1-v)\) there is no nonzero column in \(\ker R\) over \(S\) on these two labels alone.
Every inverse used has invertible augmentation by amenability along the sequence.
Write such a column as \(D-CA^{-1}b\).
If \(R(D-CA^{-1}b)=0\), the bordered matrix with rows \((A,b)\) and \((RC,RD)\) factors through the order of \(A\) over the free group ring by [C398, part 4](../claims/Yin_C_A0398_v1.md#conclusions).
In a factorization the last row of the first factor must have zero augmentation since the first square has invertible augmentation.
This row equals \(R W\) for a polynomial matrix \(W\).
Cancel \(R\) on polynomial columns by the tree boundary argument to get \((C,D)\) from \(W\) times the second factor.
Then \(D-CA^{-1}b=0\) already.
This argument works even with complex constants.
Thus a proof of (2) at the next inverse cannot rely on kernel columns alone.
Here \(R^*R\) factors visibly, so the example does not produce a rank jump.
The lookup on rationally closed rings and stable inner rank supplied no simultaneous answer for the two obstructions.
