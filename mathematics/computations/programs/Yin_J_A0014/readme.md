---
author: Yin
---

# Finite spin controller for equal-run endpoint recovery

## Question and scope

This group retains the fixed finite transition table used to transform every selected even open run into a balanced two-run cell in the actual spin crossed-product model of [C379 v1](../../../claims/Yin_C_A0379_v1.md#statement).
The complete controller and its actual operator argument are [accepted in C379 v2](../../../claims/Yin_C_A0379_v2.md#decision-reviewed-weighted-controller).
The finite verification checks literal tape actions, control states, head position, unchanged exterior bits and the independently derived halting-time formula.
The global affiliated inverse is justified analytically by a uniform contraction, not by a finite simulation.

## Files

- [inputs/controller.json](inputs/controller.json) contains all 39 states and all 111 expanded local rules.
- [verify.py](verify.py) interprets that retained input and checks the specified finite seed family.
- [independent_matrix_unit_check.py](independent_matrix_unit_check.py) separately expands the printed rule families, checks literal tensor matrix units and shifts, and multiplies exact operator normal forms on the stated finite seed sectors.
- Replaceable results are written beneath the actual containing J's output directory.

## Reproduction

From the repository root, run:

    python -B mathematics/computations/programs/Yin_J_A0014/verify.py --max-k 64 --seconds 120

Only Python's standard library and the retained input are required.
The output directory can be empty before this command.
The default replaceable output is mathematics/computations/outputs/Yin_J_A0014/controller_validation.json.
Input and output defaults derive from the actual containing J directory.
The program enforces a cooperative limit of at most 120 seconds.

For the independent matrix-unit check, run from the repository root:

    python -B mathematics/computations/programs/Yin_J_A0014/independent_matrix_unit_check.py

It uses only the Python standard library and the same retained input, without importing the author verifier.
Its defaults check all four exterior-bit sectors for \(k=1,\ldots,64,97,128\), with a cooperative 60-second limit.
The replaceable output is mathematics/computations/outputs/Yin_J_A0014/independent_matrix_unit_validation.json.
The independent reviewer also reproduced the original author check using:

    python -B mathematics/computations/programs/Yin_J_A0014/verify.py --max-k 64 --seconds 60 --output mathematics/computations/outputs/Yin_J_A0014/reviewer_author_reproduction.json

Both output files may be absent before reproduction.

## Results and limits

The exact run completed all 256 seeds with \(1\le k\le64\) and all four values of the two saved exterior bits.
Every output was the required bit flip on sites \(k,\ldots,2k\), with all exterior bits restored and the head at zero.
Every halting time matched the separately derived formula.
Tape symbols and halting times use exact integers; the program does not approximate the operator weights by floating-point numbers.
The run traversed 91 of the 111 rules; the remaining rules belong to other reads or configurations and are not claimed to have been exercised by these seeds.
All 111 table entries were checked for their declared states, equal read/write widths, literal bit values and deterministic state/read choice.
The table gives the operator norm bound \(111/256<1/2\) by the triangle inequality after scaling; this analytic argument covers all configurations, independently of native termination.
The all-\(k\) proof and actual operator lifting are separate mathematical obligations; the finite run alone establishes neither universal termination nor rationality.
The [independent whole-chain review](../../../audits/reviews/Yin_R_A0312_v1.md#whole-controller-chain) checks the fixed Claim, native inputs, universal argument and actual operator interfaces at its explicit dependency and source boundaries.

The independent checker completed 264 seed sectors and 414,884 exact matrix-unit multiplication steps.
Every prefix retained the complete input-sector projection, and every terminal product was exactly \(u_k a_{k,a,b}\), with head zero and the claimed transition count.
The marking-stage invariants, unique surviving path and absence of an outgoing Accept transition also matched.
Its separate primitive checks covered all 111 rules through 1,684 exact dense-matrix column checks and 42,624 translated-basis checks.
The seed trajectories still covered only the same 91 rules; the remaining 20 were checked as local operators, not as seed trajectories.
These are finite exact checks, with no numerical approximation of the weights and no claim to prove all-\(k\) termination, the full-ambient inverse or rational recovery by computation alone.
Those conclusions rest on the separately reviewed mathematical argument.
