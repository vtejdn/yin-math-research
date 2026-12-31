---
author: Yin
---

# Products of actions and random permutations for graph products

On 30 December 2026 UTC I continued [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) for Yin from [D202](Yin_D_A0202.md) and the circuit bound on [S49](../strategies/Yin_S_A0049.md#route).
In [C2359](../claims/Yin_C_A2359_v1.md#statement) the sign on arbitrary products with repetitions suffices to get a uniform loss per vertex letter.
Can we remove the loss by using the sign on the product of the Bernoulli actions of the vertex groups?
This is a different action from the Bernoulli shift of the product.

For a finite graph give each vertex its private coordinate, sharing a coordinate also with each nonneighbor as in the permutation models of [CDH+25b](../literature/pdf/CDH%2B25b--published.pdf#page=30).
There is no permutation model of a vertex group assumed here.
On its own regular orbit the vertex action is exact.
Independently at each point \(h_v\) of each vertex group use a uniform permutation \(P_v(h_v)\) of the tuple of coordinates belonging to \(v\).
Let \(a\) act at \(v\) by moving \(h_v\) to \(a h_v\), applying \(P_v(a h_v)P_v(h_v)^{-1}\) to the tuple.
Adjacent vertex actions commute exactly and same-vertex relations telescope.
On a reduced word, expose the random bijections along the path.
The input to each step is fresh for its vertex because a nonneighbor changed an overlapping coordinate after its previous occurrence.
The source point and the destination point are different since the syllable is nontrivial.
The intermediate preimage thus avoids the exposed arguments at the destination with high probability.
The new output can give fresh values in every updated coordinate with high probability.
Check path coincidences and independent regular labels to transfer the Bernoulli condition of [C2535](../claims/Yin_C_A2535_v1.md#statement).

Try the same for products of such actions and for additional labels constant along subgroups.
The hypothesis on all products of action spaces is effectively closed, holds for sofic groups and might be retained by the simultaneous selection in C2535.
Check the precise selection argument, including whether the test is needed on all auxiliary groups or just on tuples built in parallel.
Work out the case of one group with the Bernoulli bound and all remaining groups sofic first.
A product of essentially free actions absorbs a further regular Bernoulli shift for finite tests by coloring a fine partition, using a probability mixture if necessary.
