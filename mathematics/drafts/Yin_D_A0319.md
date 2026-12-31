---
author: Yin
---

# Can we keep a kernel dimension after removing amenable cosets with a nonamenable group left over?

On 31 December 2026 UTC I continued A0006 v2 on S49.
C2750 measures how much of a tracial limit's kernel is carried by finite unions of cosets of amenable subgroups.
The next step should allow nonamenable groups with converging ranks, possibly with intersections.
Use C763 for the shape of the elimination, replacing its exact kernel column matrix by one with a small rank error.
An error for a whole matrix of solutions must be counted just once.

## An elimination with a tolerance

Work with row equations over group polynomials, with square summable variables on prescribed subgroups.
For a first amenable subgroup write \(x B J+z A'=0\), where the \(B\) entries are group polynomials on that subgroup, and \(J\) reinserts coset representatives after separating output coordinates.
The remaining tuple \(z\) uses the later subgroups.
Choose finitely many polynomial kernel columns \(W\) for \(B\) with range projection below \(\pi=I-B^\dagger B\) and trace difference less than \(\epsilon\), possible by C1 v2.

Since \(xB\) is carried on intersections with later cosets, split each entry as \(y C\) using square summable functions supported in the corresponding intersections and \(C\) a group polynomial matrix on the first subgroup.
Assign the variables of \(y\) to their corresponding later subgroups.
Use the equations
\[
                        y C J+z A'=0,\qquad y C W=0 .
\]
They hold at the limit for the original solutions.
A matrix of rows \((Y,Z)\) for these equations lifts to \((Y C B^\dagger,Z)\), and one adjoins \((I-B B^\dagger,0)\).
The error on the original equation is bounded by the two reduced equation errors and the rank of \(\pi-W W^\dagger\).
This holds for the full stack, regardless of the number of rows used by the smaller system.
The same estimates transfer to a general tracial approximation since all relative inverses and identities used within a subgroup transfer in rank there.
At the limit these lifts need not give exact equations, but their row module contains the original solutions whenever the reduced stack spans the actual reduced solutions.
The error on the stacked lift is enough to get the upper rank bound for \(A\).

## The end of the elimination

For a single remaining subgroup it suffices to have rank convergence on that subgroup, using the full kernel projection of the separated equations.
For a nonamenable first subgroup use the second version in C763 when all the involved intersections have finite index over their intersections with a single later subgroup, and the supports after expectation are regular there.
The last step needs only graph systems for finite *products* between regular coefficients from different groups to prove the lower rank limit, just as in C2750.
This should allow a final pair of locally indicable subgroups with arbitrary intersection, and more generally chains having the indicated inclusion property.
