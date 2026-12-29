# Ford and Fulkerson on maximal flow through a network

## Unaudited discovery overview

The authors define flows by assigning nonnegative weights to chains from the source to the sink.
On [pp. 399–400](../../../literature/pdf/FF56.pdf#page=1) each arc has a single positive capacity shared by both directions, and a cut is a minimal set of arcs meeting all such chains.
[Theorem 1 on p. 400](../../../literature/pdf/FF56.pdf#page=2) equates the maximal flow value to the least cut capacity.
Lemma 1 uses averaging of maximal flows to obtain a disconnecting set of arcs saturated in every maximal flow.

## Yin

On 29 December 2026 UTC I read pp. 399–400 in the [Yale scan](https://www.cs.yale.edu/homes/lans/readings/routing/ford-max_flow-1956.pdf#page=2) to check the original attribution for [S49](../../../strategies/Yin_S_A0049.md#route).
[Gale](../Gal57/readme.md#unaudited-discovery-overview) states the result with separate capacities for the two directions.
I checked the formulations and did not audit the rest of the proof here.
The argument in S49 proves the value identity directly.
