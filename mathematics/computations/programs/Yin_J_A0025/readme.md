---
author: Yin
---

# Three failures of monotonicity below four phases

## Question and scope

For [A0006 v2](../../../tasks/Yin_T_A0006_v2.md#contract) and [C3077](../../../claims/Yin_C_A3077_v1.md#the-unitary-and-the-smaller-phase-counts), evaluate (7) at the three specified pairs of phase count and exponent.
The input is the scalar one on the trivial group in the [recursion of C2207](../../../claims/Yin_C_A2207_v1.md#four-conjugations) stopped at one, two or three phases.
The trace is normalized to a probability law.
The issue is whether its values can increase between consecutive powers.

## Files and reproduction

[The program](phase_differences.py) contains all three inputs.
Run from the repository root with Python 3.8 or later and its standard library.

~~~text
python -B mathematics/computations/programs/Yin_J_A0025/phase_differences.py
~~~

There are no generated prerequisites or output files.
It forms the two integer coefficient arrays by the cosine recurrence and applies the exact rational moment functional from C3077 (7).
It checks strict endpoints after multiplication by ten billion and prints only after all three tests pass.

## Results and limits

The run gave the following lower and upper integers for the scaled normalized trace at power \(n\) minus that at \(n+1\).

| Phases | \(n\) | Lower | Upper |
| --- | --- | --- | --- |
| 1 | 8 | -208142794 | -208142793 |
| 2 | 10 | -65003049 | -65003048 |
| 3 | 225 | -17278 | -17277 |

All three intervals agree with the author's exploratory integer expansion of the adjacent difference at those parameters.
That comparison was a self-check.
The recurrence and the retained script suffice to reconstruct all three inequalities.
No first failure or exhaustive range is claimed.
The analytic decrease for four phases and its proof are separate from this calculation.
[R3072](../../../audits/reviews/Yin_R_A3072_v1.md#finding) reports inspection, reproduction and an independent computation using the sine addition formula.
