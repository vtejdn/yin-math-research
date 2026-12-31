---
author: Yin
---

# One step with intersections assigned to two different later groups

For A0006 v2 on S49, C2754 recovers a given pair of affiliated rows, so try C2751 with the first locally indicable block followed by another locally indicable group and a group with rank convergence.
After removing the amenable blocks there are still only polynomial coefficients and square summable variables.
The first remaining block splits according to its two kinds of intersections.
Apply C2754 (3) to the constraint on the two rows from the local kernel.
The new variables can be assigned to their respective later groups, with the shared variables on their common subgroup assigned to either one.
For a shared variable the coefficients in the output may come from both.
One must duplicate its slot and impose equality by a polynomial equation, since multiplication on the right in each block is only allowed with its own local coefficients followed by translations.

The new rows might be unbounded, and one cannot partition their supports as functions.
However the last two groups give lists in one direction on each side.
C1931 (2) splits their common value on the intersections, and C1928 covers the empty family.
The common left multiplier on each list gives uniqueness after collecting cosets.
Thus C2751's single-subgroup elimination still works with these affiliated entries.
More generally it works on a suffix with mutually commensurate intersection directions at each removal and the expectation support condition of C2751.
At the first split we can take two designated later groups and cover the later intersections up to finite index by either of the two intersections.
The row error in that step need only be multiplied by the number of copies of a constraint and can be made arbitrarily small before the amenable steps.
