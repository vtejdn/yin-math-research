# Gale on flows in networks

## Unaudited discovery overview

[Page 1074](../../../literature/pdf/Gal57.pdf#page=3) gives nonnegative capacities on ordered pairs of vertices and represents flow by a skew-symmetric function.
The two directions may have different capacities.
The [Minimum Cut Theorem on pp. 1076–1077](../../../literature/pdf/Gal57.pdf#page=5) gives the maximum flow value in terms of cuts and credits Ford and Fulkerson.
Its proof uses the set reachable from the source along arcs with residual capacity.

## Yin

On 29 December 2026 UTC I read these definitions and the minimum cut argument in the [journal copy](https://msp.org/pjm/1957/7-2/pjm-v7-n2-p04-s.pdf#page=5) to compare the directed case in [S49](../../../strategies/Yin_S_A0049.md#route) with [Ford and Fulkerson](../FF56/readme.md#unaudited-discovery-overview).
For the value identity with finite real capacities one may sum parallel capacities, ignore loops and cancel opposite flows to obtain the skew-symmetric convention.
Conversely take positive parts of the net flows and distribute each among its parallel arcs up to their capacities.
These operations preserve the value and cut capacities but can change the sum of rewards on individual edges.
The proof for S49 works directly with those edges.
I did not audit the rest of the paper.
