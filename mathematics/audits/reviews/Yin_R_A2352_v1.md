---
author: Yin
---

# Independent review of reconstruction on the visible points

## Finding

At 2026-12-29T16:32 UTC I checked the entire statement and argument of C2383 v1, Git blob `2e3782705dc5d0b67bf6a9528a04d9f7921a8a75`, with C2346 v1 and the A0009 v6 contract at `c41da9c09d13e61ea668aebd5db3cb4173f38fb4`.
I conducted this initial agent review in isolation from proof development, using the fixed Claim, the contract and the necessary inputs.
I saw no prior finding on this Claim, development discussion or author defense.
I find the argument valid, including the converse, the choice in (2) and the precise class of arrows in (7).

### The additive group

In C2346 divisibility of the circle permits extension at each cyclic adjunction, hence separation of discrete abelian groups by extending from a cyclic subgroup.
For compact duals the defining equations cut out a closed subgroup of a product of circles.
A point missing a compact subgroup misses it on finitely many coordinates.
On that torus the normalized kernels of C2346 concentrate at zero by exponential comparison outside any given arc with a smaller inner arc.
The resulting polynomial separates the two cosets with uniform error below \(1/4\).
Averaging translates successively removes the frequencies nontrivial on the subgroup by geometric summation while preserving that separation.
Thus an integer relation separates the point from the subgroup.
A homomorphism on a separating character subgroup of a compact abelian group must then be evaluation since it respects every such integer relation.
Applying this also to the full character group excludes a proper separating subgroup by discrete separation of the quotient.
These arguments apply to \(X=\widehat D\) and its square for arbitrary discrete \(D\).

In C2383 the preimages of compact neighbourhoods away from zero give compact pieces on which the continuous injection is a homeomorphism onto a closed image.
The interiors cover the visible range, giving the relative closedness and inverse continuity asserted.
A character annihilating the evaluations is a function in \(D\) zero on \(U\), so the evaluations generate densely.
For each generator \(w\), a finite cover by small translates gives indices \(j>i\) with \((j-i)w\) arbitrarily close to zero.
Thus the closure of the additive monoid contains \(-w\), even for finite order.
The reduction to one visible summand works because a cancelling pair of unit values leaves the third value nonzero.
Openness of visibility now gives density there and relative closedness gives equality.
Pullback of coordinates by a continuous map into \(X\) respecting the partial sums defines an endomorphism of the discrete group \(D\), so dualizing gives precisely the unique continuous additive extension in test 1.

Conversely, on a ring spectrum the differences at \(w\) and \(w'\) agree by the allowed triple \(w+z,-w,w'\) for invisible \(z\).
The sign rule follows from \(w,-w,w\).
Telescoping proves additivity on the kernel, and the difference at \(-y\) handles visible \(x,y\) with invisible sum.
The mixed case is the defining difference and the remaining case uses the formal zero.
On the open set \(w+z\in U\) the same difference is valid even for visible \(z\), proving continuity across the kernel.
Discrete duality therefore recovers exactly the ring's additive group.
A nonzero ring has a character nonzero at the unit, and empty \(U\) gives the trivial \(D,X\) and zero ring.

### Translation and multiplication

The visible part of each simultaneous orbit is dense in the visible part of its closure by openness in \(X^2\).
Thus (2) is equivalent to requiring \(x(bc)=y(c)\) for every \(c\) in the simultaneous nonzero set, or equivalently equality of the two characters on its additive span \(H\).
For proper \(H\) the three covering subgroups are irredundant since two proper subgroups cannot cover.
Adding an element exclusive to the third forces the intersection of the first two into the third.
In the quotient by the common intersection, translation by a fixed nonzero element of the first sends all nonzero elements of the second into the third.
Two such images have difference in the second and third, hence zero.
Symmetry gives the Klein four quotient.
Conversely for distinct visible order-two characters the common \(1/2\) fibre contains the unit and generates \(\ker(x+y)\) since its differences fill the joint kernel.

Consequently any spurious answer requires \(L_b^0x-y=x+y\), hence \(L_b^0x=x\).
The diagonal itself passes exactly in this last case.
For the coordinate characters of \(\mathbb F_2^2\) and \(b=1\), only \(c=(1,1)\) has both values nonzero, confirming the ambiguity.
It is order two of the characters that matters.
Odd positive characteristic excludes the exception, whereas the same example pulls back along reduction modulo two from \(\mathbb Z^2\) or \((\mathbb Z/4)^2\) with coordinatewise multiplication.
When \(b(x)=0\), \(b+e\) has nonzero value there, and subtracting \(x\) recovers the genuine translation.
These translations respect sums and commute with the right translations, whose unit values separate.

Conversely, \(\epsilon L_b=b\) extends by dense generation.
The map \(L\mapsto\epsilon L\) on the double commutant is onto by the \(L_b\), and injective since \(\epsilon TL=\epsilon LT\) and test 2 detects each \(Lx\).
On the commutant the same argument gives injectivity and the separating subgroup result gives surjectivity.
Thus \(ab=bL_a=aT_b=\epsilon T_aT_b\), with \(T_{ab}=T_aT_b\) and \(L_{ab}=L_bL_a\).
This gives both distributive laws, associativity and unit \(e\), fixing the orientation.

Every character of \(X^2\) has the form \(\epsilon(L_a u+L_b v)\).
It annihilates the orbit subgroup of \((x,y)\) exactly when \(L_a x+L_b y=0\), since the characters \(\epsilon T_c\) separate points.
That equation transfers to the closure by commutation and continuity.
Conversely transfer for each \(a,b\) forces membership in the closure by character separation.
This proves (4) in both directions and reconstructs (6) on the full group.
The graph of each \(L_b\) is closed and invariant under all \(T_c\), so an endomorphism preserving every pair in the sense of C2346 commutes with each \(L_b\).
This verifies the agreement of the two definitions of the translation family.

### Arrows and scope

Pullback by a continuous \(f\) preserving \(e,s\) gives an additive unital \(h\) whose dual agrees with \(f\) on every visible evaluation.
For \(b(fx)=0\), applying (7) to \(b+e\) and subtracting \(fx\) gives the missing intertwining identity for that dual.
Dense generation extends it everywhere, and evaluation at \(a\) gives exactly \(h(ba)=h(b)h(a)\).
The converse follows by the same evaluation.
This agrees with C2346, where multiplicativity gives the orbit inclusion by compactness, and testing that inclusion on \((x,L_{h(b)}x)\) gives the same product identity.
Composition is natural, including the unique map from the empty spectrum.
A structure-preserving homeomorphism in both directions transports all candidates and the diagonal, hence induces a ring isomorphism.
Thus a ring with no anti-isomorphism to itself is distinguished from its opposite.

Only the point topology, unit test, partial sum and unlabelled comparison are supplied.
The character coordinates are derived from (1) before multiplication, and (2) selects translations using the comparison without a supplied multiplier index or product table.
This meets the base non-tautology condition.
Recovering the full C2346 object and arrows permits transport of additional structures.
I did not review the separate specialization theorems, the remaining Task examples or Task completion.

### Sources

I checked the attributions against Lucchini and Maróti, arXiv v1, p. 1 and reference 9 on p. 17, and Morris, Chapter 5, pp. 65–66, Theorem 15, Corollary 1 and Theorem 16.
They match the three-subgroup statement and the compact and discrete abelian duality facts used here.
The local arguments supply these steps.
I found no missing source obligation in this scope and did not audit the original external proofs.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2383 statement](../../claims/Yin_C_A2383_v1.md#statement) | All data, tests, reconstruction and arrows, including the empty spectrum. |
| [Finding](#finding) | [C2383 argument](../../claims/Yin_C_A2383_v1.md#argument) | Whole proof, both directions, ambiguity, example, orientation, naturality and transport of the recovered structure. |
| [Finding](#finding) | [A0009 v6 contract](../../tasks/Yin_T_A0009_v6.md#contract) | Base recognition, non-tautology, chirality and unital morphisms only. |
| [Finding](#finding) | [C2346 selected result](../../claims/Yin_C_A2346_v1.md#decision-reviewed-pair-reconstruction) | Compact group and orbit definitions, identification of actions and equivalence used by C2383. |
| [Finding](#finding) | [C2346 argument](../../claims/Yin_C_A2346_v1.md#argument) | Character extension and separation, graph argument, pair closure, opposite orientation and arrow inclusion. |
| [Finding](#finding) | [LM10](../literature/LM10/readme.md#yin) | Scorza attribution and hypotheses of the three-subgroup theorem. |
| [Finding](#finding) | [Mor77](../literature/Mor77/readme.md#yin) | Compact and discrete duality and separating character subgroups in C2346. |
