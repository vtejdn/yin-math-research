---
author: Yin
---

# Can the coset cut work without an order by solving an ordinary convolution equation?

On 31 December 2026 UTC I continued A0006 v2 on S49.
C1421 projects series compatibly on a finite family of subgroups with Ore group algebras using a common right order.
Here the only series space needed for a single right fraction is the full function space.
It can have torsion under polynomial convolution, but an equivariant map into a division ring kills that torsion.
The analytic issue is to impose a prescribed finite union of cosets on a solution.

## Algebraic solvability from a finite obstruction

Let \(J\le G\), and use right cosets \(H_i g_i\).
Take \(p,q\in\mathbb C J\) and \(x\in\sum_i U_{H_i}g_i\) with \(x p=q\).
We want a function \(y:J\to\mathbb C\) supported on \(F=J\cap\bigcup_i H_i g_i\) such that \(y p=q\) as an ordinary function.
Define a linear functional on restrictions of the polynomials \(p w\) to \(F^{-1}\) for \(w\in\mathbb C J\), with value the identity coefficient of \(q w\).
To check well-definedness, if \(pw\) misses \(F^{-1}\), then \(x p w\) belongs to a sum of right cosets none of which contains the identity.
Since \(x p w=q w\) is a polynomial, C1928 on a second list of singleton cosets forces its identity coefficient to vanish.
Only adjoints for right cosets are needed.
Extend the functional to all finite polynomials supported on \(F^{-1}\) and read its coefficients as \(y\) on \(F\).
The test with \(w\) a group element now gives every coefficient of \(yp=q\).

## Consistent retractions

For the finitely many \(L_i=J\cap H_i\) with nonempty coset intersections, include also \(J\), the trivial group and their intersections.
Suppose \(\mathbb C J\) has ordinary right fractions in its actual division closure and all the nonzero elements are affiliated units.
Then its subgroups have the same property by collecting an Ore identity on the left action's right cosets.
Construct right \(\mathbb C L\)-linear maps from all functions on \(L\) to \(D_L\), fixing the polynomials and respecting all inclusions in the family.
Prescribe on the sum of translates of smaller spaces by the partition argument of C1421, which uses only right translations and restrictions of functions.
A linear map defined there extends by clearing right denominators and a complement after tensoring with the fraction ring.
Indeed a relation killed by a common denominator maps to zero.
Thus \(P_J(y)p=q\), so when \(p\) is an affiliated unit, the compatible maps give the desired actual rational decomposition of \(x\) over the intersections.

## Further possibility

For a general matrix equation with right action, prescribe separate coset covers of every unknown, leaving auxiliary ones unrestricted on \(J\).
The same finite obstruction argument applies.
After projecting to the subgroup division rings the equations remain exact whenever the compatible maps exist.
In a non-Ore group the extension from all functions to the group division ring can fail already for the trivial subgroup because a free group has more boundaries than a line.
Test which coefficient submodules or matrix presentations suffice to retain just this extension.

## The retraction for an arbitrary amenable group

One can take as target either \(U_J\) or the rank closure \(E_J\) of the actual regular closure.
Each target is complete for the rank metric by C714 and contains every matrix relative inverse over the group ring.
For amenable \(J\), it is an injective right \(\mathbb C J\)-module.
Indeed for a map on a right ideal into the target solve \(t p_i=b_i\) simultaneously for finite lists of elements of the ideal and their images.
Taking \(P=[p_i]\), \(B=[b_i]\), the row \(B\) annihilates all group-ring kernel columns of \(P\).
Their density by C1 v2 implies \(B=B P^\dagger P\) by the closed kernel projection, even for an unbounded row.
Thus \(t=B P^\dagger\) solves this list and is supported on the right by the range projection of \(P\).
For nested lists the solutions agree on the smaller range, so their rank distance is at most the difference of the traces of these range projections.
A sequence approaching the supremum of the traces has a limit satisfying every equation, comparing also after adding each desired equation.
This proves injectivity by the ideal test, or directly by adjoining one vector at a time.
Conversely injectivity already on the polynomial inclusion into the full function space in the form of a retraction there would contradict the matrix of Bartholdi for a nonamenable group, since each formal row right side is solvable for that matrix but the affiliated identity matrix cannot factor through smaller size.

## Independent supports for a finite system

For each scalar unknown specify a finite union of right cosets, with the corresponding algebraic sum of affiliated spaces.
Given polynomial coefficients acting on the right and polynomial constants, solvability implies ordinary solvability by functions on the prescribed supports by the finite obstruction argument.
If the coset subgroups are amenable, choose compatible projections of their whole function spaces into their respective \(E_J\) as above, including the intersections in the family.
An ambient order and amenability of the ambient group are unnecessary.
The partition by membership in the finitely many output cosets now transfers a function solution to a solution over the indicated rank closures.
Applying this inside a single amenable subgroup to a graph system for a rational or regular element, its coordinate supported by arbitrary exterior cosets can first be restricted to the intersections by the obstruction test.
This gives a version of the free coset statement C2746 for amenable groups with discrete ranks.
