---
author: Yin
---

# Exact arithmetic for the critical single-edge cubic

## Mathematical input

The [free cubic at the imaginary unit](../../../claims/Yin_C_F0373_v12.md#cubic) describes one isolated limiting edge of the critical integer model in [F0014](../../../tasks/Yin_T_F0014_v1.md#contract).
The six-coordinate affine representation and a finite Fock-space residual estimate convert an approximate vacuum solution into an enclosure for each cubic coefficient.
The integer data in the [verification program](verify.py) specify the actual approximate solution and a positive matrix controlling the squared norms of its word layers.

## Reproduction

From the repository root run the following command using Python 3 and its standard library.

```powershell
python -B mathematics/computations/programs/Yin_J_F0011/verify.py
```

The verifier uses integers and rational arithmetic, with no external packages or input files.
It prints the resulting inequalities to standard output.
The embedded witness was found by floating-point Newton continuation of the six-dimensional Dyson equation from zero coupling, followed by a discrete Lyapunov solve and rounding.
Reproduction of the final bound requires only the given witness and the exact checks.

## Scope of the checks

The numerical inequalities certify the residual, positive word-energy bound, and polynomial coefficient enclosures used in the [proof for a single restored edge](../../../claims/Yin_C_F0380_v1.md#decision-pulse-certificate-reviewed).
The pulse is the limiting free single-edge object.
An actual sequentially restored Wigner edge has its own conditional polynomial and its distance from the raw integer lattice remains a separate question.

The [three-sign result](../../../claims/Yin_C_F0380_v4.md#decision-transverse-reviewed) uses the same witness to certify the imaginary displacement of the simple root when the second color is perturbed.
Run its additional rational minor calculation from the repository root.

```powershell
python -B mathematics/computations/programs/Yin_J_F0011/verify_transverse.py
```

For the [ordinary determinant at every nonreal center](../../../claims/Yin_C_F0373_v22.md#decision-all-heights-reviewed), a separate symbolic calculation verifies the reciprocal cubic identity, the elimination resultant and the signs of eleven integer coefficients.
It runs over the rationals using SymPy 1.14.0.

```powershell
py -3.14 -B mathematics/computations/programs/Yin_J_F0011/verify_heights.py
```
