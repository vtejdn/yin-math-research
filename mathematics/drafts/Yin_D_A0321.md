---
author: Yin
---

# Passing mixed subgroup equations through the rank quotient

For A0006 v2 on S49, use C2752 after R2737 to remove every locally indicable term in an identity among translated affiliated operators.
There is no upper bound on the number of directions.
The surviving amenable terms must not be removed successively by C2747 (2).
That produces coefficients in the rank closure, and the next step there requires a regular expression.

Instead fix all the amenable terms over the regular closures with their polynomial graph equations, but keep the last group arbitrary with its translated affiliated coefficients undetermined.
Use ordinary function solutions on every coset by C2747 with no amenability at this stage.
Cut the terms coming from amenable groups according to which cosets occur.
Map on the amenable family only, including its intersections with the final group.
This restores the original amenable terms by uniqueness on their polynomial graphs and leaves the sum on each last coset in its rank closure.
There is just one last direction, so the latter sums are forced and give exactly the original coefficients.
This proves transfer of zero identities with one last rank closure.

For a kernel column even arbitrary affiliated coefficients on the last group will do.
Collect the output on its distinct cosets and write the equations there as a matrix over the last group ring with right side forced into the rank closure by the previous argument.
Use the relative inverse for a particular solution, and a kernel projection for the remaining columns.
This also passes the full rank of finite families to the tracial limit estimate of C2751, without integer ranks on any ambient group.
