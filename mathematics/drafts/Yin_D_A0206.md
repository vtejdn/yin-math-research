---
author: Yin
---

# Removing all sofic images while preserving the original matrix

On 30 December 2026 UTC I continued [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) for Yin on [S42](../strategies/Yin_S_A0042.md#route) and [S49](../strategies/Yin_S_A0049.md#route).
In [D202](Yin_D_A0202.md) the edge groups can be arbitrary finitely generated residually finite groups killed by all maps to sofic groups.
The next step should kill the **whole group**, with no change to the determinant.

Take the nonhalting \(J,w\) in [C2535](../claims/Yin_C_A2535_v1.md#statement), so \(J^2\) has the Bernoulli bound.
Form \(J^2\rtimes\langle t\rangle\) with the infinite cyclic generator interchanging the two factors, and set \(u=(w,w)\).
Then \(u,t\) generate a copy of \(\mathbb Z^2\) and every map to a sofic group kills \(u\).
Killing \(t\) identifies the factors, making their image abelian.
Attach two copies of the torsion-free residually finite perfect triangle lift of [C740](../claims/Yin_C_A0740_v1.md#the-extension-and-its-action) along the two infinite order generators of the first factor, using in each copy a normally generating element of infinite order.
The attached groups make the images of both generators trivial as soon as the first factor has abelian image, provided the images then vanish in the abelianization of the attached groups.
Check this last inference carefully.
Merely belonging to the derived subgroup of a **different** group does not suffice.
The amalgam alone does not force the attached groups to be abelian.
One can instead perfect the group before taking two copies, arranging the product Bernoulli bound by adding the corresponding effective tests in the selection in C590.
Another option is to attach along subgroups spanning enough of the abelianized generators together and to force relations via a second shift construction.
In the perfect case killing \(t\) kills the entire vertex.
The double swapping \(u,t\) would then have no nontrivial homomorphism to a sofic group.
It retains the Bernoulli bound by [C2536](../claims/Yin_C_A2536_v1.md#statement).

Once one such nontrivial finitely presented torsion-free example is obtained, attach a copy along every nonidentity generator of any countable torsion-free group.
This preserves the original spectral measures, order and coefficient cost, and preserves the Bernoulli bound in both directions.
Check possible stronger versions for maps to unitary metric ultraproducts and for ordinary quotients.

## Forcing equality with a central element

There is a direct repair, also avoiding the shift.
Use \(J\times\langle t\rangle\) with \(t\) central of infinite order.
For each nonidentity generator \(x\) of \(J\), attach \(B\times\langle z\rangle\), where \(B\) is the perfect lift of the triangle group, by the rank two abelian subgroup identifying its normal generator \(a\) with \(x\) and its independent central letter \(z\) with \(xt\).
Killing \(t\) gives \(a=z\), so the image of \(a\) is central in the image of \(B\).
Then that image is cyclic by normal generation and trivial by perfectness.
This kills \(x,z\) and the attached group.
Thus \(t\) normally generates the result and commutes with the independent invisible \(w\).
The swapped double has the desired property with all edges free abelian of rank two.
All groups are finitely presented torsion-free with the Bernoulli bound.

To embed a prescribed torsion-free group with a generating set, attach a free product of two such invisible groups along each generator.
Use a high power of a product of two nontrivial syllables as attaching word.
The sum of the signed counts of these syllables in reduced forms is a quasimorphism, with defect at most three, and linear on the powers of the attaching word.
This can make the original word metric isometric, even for distorted cyclic subgroups.
If an expression in one copy has inserted powers \(s^{n_i}\) from the central vertex and equals \(s^k\), then the difference \(k-\sum_i n_i\) is bounded by the number of the remaining generator letters.
Use the triangle inequality for the original cost on powers of the identified generator.
Prove isometry by induction through each single amalgam, or use these two costs on reduction.
For a fixed group and all its bounded-size witnesses take one embedding throughout.
For arbitrary groups one can restrict each witness to the countable generated union, including sequences of witnesses to the failure of any fixed-group uniform bound.

## A uniform family

For a uniform polynomial word algorithm use instead the fixed perfect virtually abelian group of [C1622](../claims/Yin_C_A1622_v1.md#an-explicit-torsion-free-extension-of-a-finite-perfect-group).
Any lift \(a\) of a three-cycle normally generates it since the conjugate three-cycles generate \(A_5\), leaving an abelian quotient of a perfect group.
Use the central vertex \((J_i*\langle r\rangle)\times\langle t\rangle\) with the three attaching generators \(x=r,a_i r,b_i r\).
Replace \(w\) by \(u=w r w r w r^{-2}\).
Killing \(w\) kills \(u\), whose powers have recognizable reduced forms.

In \(J_i*\langle r\rangle\) let \(\chi\) be the exponent of \(r\) and \(\psi\) the number of \(r^{-2}\)-syllables minus the number of \(r^2\)-syllables in reduced form.
The latter has defect at most three by cancellation.
Then \(\psi(u^n)=n\) and \(|\psi(x^n)|\le1\).
Use the size \(|\chi-k|+|k|+2|\psi|\) at height \(t^k\).
This gives size \(2(|n|+|k|)\) on \(u^nt^k\), unchanged by the swap.
On \(x^nt^k\) it gives \(|n-k|+|k|\) up to a bounded error.
The latter is the size of \(a^{n-k}z^k\) from a normalized Euclidean displacement on the lattice and the absolute \(z\)-height, up to bounded error.
The order of each edge exponent is thus linear in word length throughout a reduction by pinches.
Use [C454](../claims/Yin_C_A0454_v1.md#statement) for rank in the sofic outcome and enlarge the simultaneous tests in C590 for all outcomes.
In particular one may arrange the product of actions condition in C2586 on lists of the resulting groups while retaining integral complex ranks individually.
The target family may consist on one side of groups admitting no nontrivial homomorphism to a sofic group, and on the other of sofic groups, all with the same determinant assurances.

## Arbitrary inputs and two generators

For a countable marked group \(H\) use the base \(H*\langle r\rangle\) with attaching words \(r,h_i r\).
All have infinite order, also for trivial or torsion generators.
The exponent of \(r\) on the base and the signed split sum on each attached free product control all transported exponents.
For a fixed finite marking the word problem therefore reduces with polynomial overhead to the original one if the chosen attached group has polynomial word problem.
For the metric calculation take \(s=(pq)^8\) in the attached free product and the split sum with values \(1\) on \(p,q\) and \(-1\) on their inverses, vanishing on other syllables.
Then \(\psi(s^n)=16n\).
A product of inserted powers of \(s\) and \(l\) other generator letters equal to \(s^m\) gives \(|m-\sum n_i|\le7l/16\) after merging adjacent powers, enough for base words of length two.
This gives isometry by successive attachments, and an arbitrary word test uses finitely many of them.

For a separate two-generator reduction use the two lists of [C561](../claims/Yin_C_A0561_v1.md#the-two-lists) with the fixed \(P=J*\langle r\rangle\) in place of its graph of cyclic groups.
Here \(J=\langle b,c\rangle\) is the nonhalting group of C2535.
Take the three generators \(r,br,cr\) and the invisible word \([w,r]\).
The lists require only infinite orders for the embeddings and killing the invisible words for the collapse of homomorphisms.
There is no claim of the same rank closure, or of preservation of the Bernoulli bound with this second operation.
Use [C561 (2)](../claims/Yin_C_A0561_v1.md#statement) for the universal template reduction by embedding the fixed tester.
To require that the support generate the entire two-generator group, append an upper unitriangular block with off-diagonal \(a+b-2\), or its Gram matrix.
The cost is fixed and its logarithm is zero.
