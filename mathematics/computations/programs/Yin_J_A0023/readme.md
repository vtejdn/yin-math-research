---
author: Yin
---

# All local quadratic forms with the first negative word at length seven

## Question

For [A0006 v2](../../../tasks/Yin_T_A0006_v2.md#contract), which relations through length nine could occur in the length-seven case of [C2906](../../../claims/Yin_C_A2906_v1.md#positivity)?
The hypotheses for the computation are a torsion-free marked group on two distinct nontrivial inverse pairs with no nonempty freely reduced relation through five, a first negative relation of length seven, and positivity of the operator in [C2907](../../../claims/Yin_C_A2907_v1.md#statement).
Words are tested up to rotation and inversion after cyclic reduction.
In these strings capitals denote the two marked elements and lowercase letters their inverses.
The distinguished length-seven word has an odd count of the second generator, whose sign is negative.

## Reproduction

Run [forms.mjs](forms.mjs) using Node.js 22 from the repository root.
It uses only built-in functions and the assertion module, requires no input files and writes to standard output.

~~~text
node mathematics/computations/programs/Yin_J_A0023/forms.mjs
~~~

The program adapts word generation and the table with 4373 names in [J22](../Yin_J_A0022/lists.mjs).
The new recursion tests the complete return set, including positive words, and never prunes a larger list merely because a smaller one fails the form test.
See [C2907](../../../claims/Yin_C_A2907_v1.md#the-complete-lists) for completeness and the matrix formula.
All word, table and count operations use exact indices and integers.
Each upper triangle entry is the sum of at most five integers of total absolute value at most seven.
Elimination on a floating-point copy only proposes a vector.
After rescaling to a largest absolute entry of order \(10^9\) and rounding, the program checks strict negativity on the original integer matrix by arbitrary-precision integer arithmetic.
An unsuccessful certificate assertion interrupts the program.
Absence of such a vector is never used to assert positivity.

## Outcome

On 1 January 2027 UTC there were \(54,152,401,1088\) classes of lengths six through nine before the simultaneous tests.
Of 28 normalized starts, 26 survived the initial test.
There were 11905 recursive calls and 344 different lists counting the distinguished class as marked.
Among 688 choices including the first sign, four were rejected by a negative relation at six and 673 by exact negative vectors.
The program prints all eleven remaining rows, beginning each with the first sign, the distinguished class and then all other classes of the list.
The [group calculations](../../../claims/Yin_C_A2907_v1.md#the-eleven-rows) use these rows only as necessary alternatives.
No realizability, sufficiency for positivity or determinant bound is inferred from this computation alone.
