---
author: Yin
---

# Observations with additional homogeneous layers

<a id="scope"></a>
## Recovering the part seen on the middle block

Working calculation by the main agent for Yin on 2026-12-26 and 2026-12-27 for [Axis B on singular samples](../tasks/Yin_T_F0012_v4.md#axis-b-operators).
The [finite equations](../claims/Yin_C_F0679_v1.md#statement), [row restriction](../claims/Yin_C_F0682_v1.md#statement) and [ordinary estimates](../claims/Yin_C_F0684_v1.md#statement) settle the base comparison under the assumption that all strict factors of the denominator have noise.
For the [prescription at the alternative](../claims/Yin_C_F0683_v1.md#statement) a separate extension would also be needed.
Here consider the base member with arbitrary constant factors.

<a id="extension"></a>
## Adding a factor with zero noise

The only strict tuple without noise is scalar and can be taken to be \((1,0,\ldots,0)\).
Use the same column quotient in (5) of the finite equations.
After adding all representatives for this factor the combined map of the new noises and observation into \(H_{\rm old}^g\oplus L\) is bijective, because the free change of the output eliminates an arbitrary drift column.
In particular the new common noise kernel maps isomorphically to \(L\) by the observation.

For the weighted gain use the unprojected images and enlarge the type-zero input by its full common noise kernel, adding the same dimension to input and output.
An equality test must have type-one intersection with the old inputs zero and no excess in the old output in type one.
All its noises on the added scalar copies land in that old output.
The type-one test input then lies in the common noise kernel and is killed by the observation, forcing zero.
Type zero alone cannot give equality with a nonzero projected input.
One must check the old kernel contribution explicitly.

In the first square system define \(K_0=0\) and \(K_{i+1}=\{v:B_jv\in B_0K_i,\ j>0\}\).
At a noisy addition these spaces stay unchanged.
At a scalar addition the new \(K_i\) intersects the old inputs in the old \(K_i\), and the new \(B_0 K_i\) intersects the old outputs in the old \(B_0 K_i\).
This follows inductively because the added drift is identity on the quotient.
By the bijection above
\[
           \dim K_{i+1}^{\rm new}=\dim L+g\dim K_i^{\rm old}.
\]
Thus all dimensions should stay fixed under variations of the noisy lower tuples.
Use the full system for the first finite test and the quotient by the stabilized \(K_i\) for the exterior iteration and sparse force.
The target rows should pass through that quotient by taking the selector expression with arbitrarily many noise letters.
The estimates in this procedure and the error on the two reduced lists still need a full check.
