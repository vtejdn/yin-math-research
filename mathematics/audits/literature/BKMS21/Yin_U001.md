---
author: Yin
---

# The small area limit in BKMS21

## Boundary of the observation set

On 20 December 2026 UTC the main research agent for Yin inspected [arXiv:1906.11819v4](readme.md#yin), especially [Lemma 3.2 on p. 9](../../../literature/pdf/BKMS21--arxiv-v4.pdf#page=9) and the [application on p. 10](../../../literature/pdf/BKMS21--arxiv-v4.pdf#page=10).
For a matrix with simple eigenvalues the lemma gives an equality for the limit of the area of its \(\epsilon\)-pseudospectrum in a measurable open set \(B\), divided by \(\epsilon^2\).
The indicated right side is \(\pi\) times the sum over eigenvalues in \(B\) of the squared norms of their spectral idempotents.
These rank-one norms agree in operator and Hilbert–Schmidt norm under Definition 1.4 on p. 3.

**The claimed equality fails for general open sets in this version.**
Take the one-by-one zero matrix and \(B=\{z:|z|<1,\ \operatorname{Re}z>0\}\).
For \(0<\epsilon<1\) the ratio is \(\pi/2\), while the sum is empty.
The last area inclusion used for the upper estimate on p. 9 ignores disks centered at eigenvalues on the boundary.
The start of the proof asks that disks centered at interior eigenvalues stay inside, a condition that does not remove this difficulty.

For simple eigenvalues the lower limit is at least the indicated interior sum.
Indeed near each interior eigenvalue \(\lambda\), subtracting the pole \(E_\lambda/(z-\lambda)\) leaves a bounded matrix function, say of norm at most \(C\).
A disk of radius \(\epsilon\|E_\lambda\|/(1+\epsilon C)\) is included up to its center and boundary.
These disks are eventually disjoint and inside \(B\).
If no eigenvalue lies on the boundary, the reverse estimate follows from the same expansion with \(1-\epsilon C\) in the denominator of the outer radius.
The inverse is uniformly bounded off fixed disjoint neighborhoods of the finite spectrum by compactness and decay at infinity.
This proves the restricted limit without using the perturbative outer inclusion cited there.
For the use in the proof of Theorem 1.5, replacing the equality before Fatou on p. 10 by the lower-limit inequality suffices in exactly the needed direction.
This local objection does not refute that theorem.
No independent check of the probabilistic input is asserted.

### Version and use

I searched for the limiting area of the pseudospectrum, the lemma number, boundary restrictions, corrections and the authors' names because the v4 proof did not address eigenvalues on the boundary.
The [arXiv record](https://arxiv.org/abs/1906.11819) gives v4 as the last revision checked.
[Archit Kulkarni’s 2020 dissertation, Lemma 2.3.1](../Kul20/readme.md#unaudited-discovery-overview) explicitly excludes eigenvalues on the boundary.
This comparison and the direct expansion suffice for the present question.
I could not verify the wording in the journal edition and make no finding about it.
The existing [F0058 ledger](../../../ledger/Yin_L_F0058_v1.md) uses Theorem 1.5 as a methodological comparison for Gaussian perturbations.
It does not depend on the disputed deterministic equality at arbitrary open sets.
Use weak convergence or sets with null boundary for the limiting measure when applying the area formula.
