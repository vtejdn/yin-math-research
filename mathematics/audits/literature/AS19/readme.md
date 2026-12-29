# Angel and Spinka on coupling many random variables

## Unaudited discovery overview

For any family of probability laws dominated by a common sigma-finite measure, [Theorem 2](../../../literature/pdf/AS19--arxiv-v2.pdf#page=2) gives a joint coupling.
Two coordinates at total variation distance \(d\) differ with probability at most \(2d/(1+d)\).
The paper gives two constructions and investigates how far one can lower the disagreement bound simultaneously at different distances.
Theorem 3 concerns improvements over the whole interval of distances.
The first construction uses a Poisson process.
For a common countable set the second construction uses one independent exponential variable at each possible value.
Each coordinate chooses the smallest ratio of this variable to its assigned probability.
[Proposition 6](../../../literature/pdf/AS19--arxiv-v2.pdf#page=6) computes the probability of agreement by adding the contributions from each possible common value.

## Yin

I inspected the public [arXiv preprint, version 2](https://arxiv.org/abs/1903.00632v2), especially the introduction and Section 2.2 on pp. 6–7.
The arXiv record gives first release on 2 March 2019 and this revision on 7 May 2021.
The formula for one common value in (6) on p. 6 and the bound following (5) identify the shared sampling step for the finite partitions in A0006.
I use this as attribution for a locally proved estimate.
The group action, finite preimages and matching adjustments require additional arguments.
I did not inspect the optimality proofs or verify priority among the earlier constructions discussed on p. 2.
