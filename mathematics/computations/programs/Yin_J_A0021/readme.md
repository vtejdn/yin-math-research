---
author: Yin
---

# Signed adjacency tests on two free-by-cyclic groups

## Question and scope

For [A0006 v2](../../../tasks/Yin_T_A0006_v2.md#contract), do the two length-six words remaining in [C2904](../../../claims/Yin_C_A2904_v1.md#statement) permit positivity on the groups with only the respective defining relation?
The cases labeled 2 and 3 use \(a^2b^2=ba\) and \(a^2 b a=b^2\), respectively.
The label is the rank of the free kernel in the normal form of [C2905](../../../claims/Yin_C_A2905_v1.md#the-two-normal-forms).
Write \(A\) for the signed adjacency with signs \(+1,-1\) on \(a,b\) and their inverses.
The test uses vectors supported through radius eight, their images through radius nine and the squared weights of the latter on the last sphere.

## Files

| File | Role |
| --- | --- |
| [words.py](words.py) | Enumerate by the form \(w t^j\), generate an integral vector and evaluate the exact inequality. |
| [verify.py](verify.py) | Recompute all identifications in the form \(t^j w\), check the two defining words, recompute the adjacency at both sign choices and test the recorded integers. |

## Reproduction

Run at the repository root with Python 3.10 or later, the standard library and assertions enabled.
There are no file inputs, saved outputs, random seeds or numerical tolerances.

~~~text
python -B mathematics/computations/programs/Yin_J_A0021/words.py
python -B mathematics/computations/programs/Yin_J_A0021/verify.py
~~~

Both programs print to standard output.
The second imports the vector generator and the first ball construction, then labels all endpoints again by applying signed integer substitutions in the other normal form.
Revisiting each endpoint checks the identifications, and distinct second labels check that no further identifications are needed.
The second calculation uses the same witness and does not search for one independently.

## Results and limits

Both commands ran on 1 January 2027 UTC.
For each rank, the ball sizes at radii zero through nine were \(1,5,17,47,119,287,677,1577,3653,8435\).
For \(f\) the generated vector and \(g=Af\), each tuple records
\(\|f\|^2,\langle f,g\rangle,\|g\|^2,\Delta,k,28S_{k-1},28S_k\).
Here
\(\Delta=13\langle f,g\rangle+28\|g\|^2-291\|f\|^2\),
\(S_j\) is the sum of the \(j\) largest squared entries of \(g\) on the last sphere and \(k\) is minimal with \(28S_k\ge\Delta\).

~~~text
2  (109610320976, 327788294512, 987291545960, 8807711520, 48, 8717330720, 8876734608)
3  (111729994580, 334212791824, 1007093532836, 29956790340, 255, 29900077088, 29976677136)
~~~

The second program verified the 8435 distinct labels in each case, both sign choices and these tuples.
Both deficits are strictly positive in integer arithmetic.
For the [quotient test](../../../claims/Yin_C_A2905_v1.md#what-a-quotient-must-identify), \(k\) counts a necessary minimum number of sites in nonsingleton fibers if there is no new relation through length seventeen.
It does not count distinct independent relators.
No quotient has been certified to satisfy positivity.

A preliminary floating-point power iteration on smaller balls and through radius nine suggested looking for a positive Rayleigh excess.
A test of the weaker polynomial using the endpoint \(-4\) did not give a common strict violation through radius eight.
The negative word gives a stronger lower endpoint for the spectrum.
The retained construction uses \(250\) integer iterations and clips the outer contribution during the last \(90\) only to spread the boundary weights.
All reported inequalities are checked afresh on the final vector using the unmodified adjacency.
They use no assertion about convergence of the iteration.
