---
author: Yin
---

# Separating pair types through the free factor

For A0006 v2 on S42, D274 can create a nonamenable stabilizer even when all position groups act freely at their original sites.
When links between sites preserve positions after changing the edge symbols, these stabilizers are subgroups of a free factor.
D275 suggests separating finitely many double cosets while keeping the required transports through amenable images.
The immersed paths of C2121 have a different random quotient application.
Here a direct finite completion of partial permutations will suffice for both tests.

Take \(P=U*F\) with \(F\) a countable free group.
Suppose the site stabilizers are conjugate to finitely generated \(H_i\le F\), moving the representative if necessary.
For any finite list of orbit representatives let their groups \(A_i\) map to \(D_i\) with prescribed finite elements separated, intertwining the stabilizer actions with actions of amenable image on \(D_i\).
This works if the actual stabilizer action has amenable image.
It also works for finitely generated residually finite site groups, using characteristic finite quotients.

First retain the stabilizer actions.
In \(H_i\backslash F\) retain a finite partial right action containing loops at the root spelling the generators of \(H_i\).
On each retained step \(x\to y=x s\) use the transport label \(\rho(r_x s r_y^{-1})\) in the amenable image, with \(r_x,r_y\) coset representatives and the root represented by the identity.
Use inverse labels on reverse steps.
Complete the partial permutations independently and use trivial labels on new steps.
The resulting homomorphism to a finite permutation extension of a finite power of the amenable image captures \(\rho\) at the root on the subgroup \(H_i\).

Second, given finitely generated \(H,K\le F\) and \(g\notin H K\), retain the generators of \(H\) and the path \(g\) in a finite subgraph \(X\) of \(H\backslash F\).
Use \(Y\) from \(K\backslash F\) retaining the generators of \(K\).
The pair of roots and the pair of the endpoint of \(g\) with the second root are disconnected in the graph of simultaneous paths.
Give a vertex \(x\in X\) a bit for each \(y\in Y\), testing membership of \((x,y)\) in the component of the two roots.
Add vertices of \(X\) until each possible bit vector has the same multiplicity.
For each letter the bits on the domain of the partial permutation of \(Y\) must be transported to the bits on its range.
There are equal numbers of both kinds for each prescribed pattern, and the old edges respect them.
Complete the right permutations on \(X\) preserving the patterns.
Every word in \(K\) runs around \(Y\) at its root, so it cannot carry the root of the enlarged \(X\) to the endpoint of \(g\).
The resulting finite quotient separates \(g\) from \(H K\).
Translation and conjugation give all required double coset tests.

Handle double cosets in \(U*F\) by reduced words.
For a word with a \(U\)-syllable, the leading and trailing \(F\) elements, possibly trivial, use single cosets, and all intervening \(F\) elements are tested exactly on a finite list.
A word without \(U\) uses the preceding double coset argument.
Combine the action and separation homomorphisms into one amenable quotient \(M\) of \(F\).
Then \(P\to U*M\) is the common quotient needed by D275, since the finite list hypothesis permits adjoining sofic groups and taking graph products.
There is no quotient required of \(U\).
