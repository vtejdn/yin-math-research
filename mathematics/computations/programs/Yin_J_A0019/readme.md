---
author: Yin
---

# An angular upper sum for nine Bessel inequalities

The calculation supports the [small singular value bound in C1860](../../../claims/Yin_C_A1860_v1.md#statement) for [A0006](../../../tasks/Yin_T_A0006_v2.md#contract) and [A0004](../../../tasks/Yin_T_A0004_v2.md#contract).

## Question and scope

Can weighted linear lower bounds on the quadratics of [C1859](../../../claims/Yin_C_A1859_v1.md#statement) give an upper sum below 253/10000 after integration with normalized angular measure?
The test allows thirteen independent complex numbers of modulus at most one.
It uses the unconditional bound of one third on the two boundary cells of the positive quadrant and reflects across zero.

## Files

| File | Role |
| --- | --- |
| [main.py](main.py) | Fix the words and the 2048 cells and add the upper bounds with integer rounding. |
| [search.py](search.py) | Suggest weights and tangent points at each interior midpoint using floating point arithmetic. |
| [enclose.py](enclose.py) | Check the weights, propagate the linear forms and bound the whole cell with integer arithmetic. |

## Reproduction

Run `python -X utf8 -B mathematics/computations/programs/Yin_J_A0019/main.py` from the repository root with assertions enabled.
I used Python 3.14.3, NumPy 2.4.4 and SciPy 1.17.1.
No input files, random seeds or saved outputs are needed.
The search uses double precision with SLSQP tolerance `1e-9`.
It minimizes the first inverse Gram entry for symmetric weights after dropping the scalar bounds.
The resulting normalized inverse column suggests tangent points for the elementary quadratic lower bounds.
Only the resulting integers are used by the verifier, which needs no accuracy or optimality guarantee from this step.
All subsequent bounds use integer arithmetic with scale \(10^{20}\) and the [whole-interval error calculation](../../../claims/Yin_C_A1860_v1.md#integer-enclosures).

## Results and limits

All 2046 interior cells improved on one third.
The run returned an upper sum of 10344920768325561467758 divided by 409600000000000000000000, strictly below 253/10000.
Last digits can vary with the search.
The exact final comparison checks the required strict inequality.
As a resolution check, the same method at 1024 cells gave an upper sum near 0.025494, too large for this particular comparison.
The midpoint optimization alone supplies no bound.
The calculation gives no vanishing of the kernel or estimate of the full logarithmic integral.
The passage to positive singular values uses the separate perturbation estimate in [C1860](../../../claims/Yin_C_A1860_v1.md#argument).
