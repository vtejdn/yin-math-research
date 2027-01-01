---
author: Yin
---

# Passing from a marked cover to a finite list of relations

For A0006 v2 on S49, D400 left the problem of a nearby group not known to be a quotient.
There is no need for finitely presented covers.

Suppose \(L\) is locally indicable with marked covers \(V_j\to L\) converging to it and each \(V_j\) embeds by a finite series of permutation graph product projections as in C2838.
Fix \(X\).
Choose one \(j\) sufficiently large for all the integral tests in C2835 to have the same ranks on \(V_j\) and \(L\) by local indicability.
Given arbitrary \(H\) satisfying a finite list of relations of \(L\), put its marks diagonally in \(H\times V_j\).
The rank of a group polynomial cannot decrease on doing this by C1905 as in C2838, with the original letters of \(H\) kept as coefficients regardless of any relations.
Project the diagonal subgroup onto \(V_j\).
All finite systems here belong to the hierarchy C1580 by lifting trees of the quotient through extensions with kernel in that class and writing a finite graph product as iterated extensions by free groups.
For the compact singleton \(V_j\), C2830 uses only finitely many kernel words.
Require these relations in \(H\) since they hold already in \(V_j\) and thus in \(L\).
The tests are then identical to those on \(V_j\) itself and force the same rank for the diagonal group.
So \(r_H\le r_L\) on each fixed polynomial matrix, with finitely many positive relations only.
At equal short word answers and \(P_l=1\) get the exact ranks and logarithms of C2835, also uniformly for complex parameters.

The same idea works directly with C1579.
Use the crossed product \(F*V_j\) pulled back from \(F*L\).
At each site tensor the entire coefficient with a separate \(V_j\) and use only \(V_j\) for the new label group.
Then C1579 for that fixed group gives eventual exact ranks on the lifted matrix.
By erasure those ranks dominate the original ones.
On taking a limit in \(j\), the ranks on \(F*V_j\) yield a Sylvester rank on \(F*L\), dominating the original standard part rank.
Maximality forces equality, and since the lifted ranks are integers they eventually agree.
This proves the upper inequality required for C1579 for \(L\).
To get effective estimates on ordered tables from C1587 include diagonal ranks and the erasure inequalities for all the needed second groups as auxiliary tables, or use compactness on actual sites for a noneffective conclusion.
Check compatibility of corners and of the stable finiteness hypotheses before a formal claim.
