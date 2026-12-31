---
author: Yin
---

# Amalgamation over a retract acting freely on a tree

For A0006 v2 on S42, D278 encodes a countable group in two generators with no finite presentation guarantee.
To keep finite presentations, try \(L=\langle Q,t,f_i\mid f_i t f_i^{-1}=g_i t\rangle\) for the generators \(g_i\) of \(Q\).
These are HNN extensions over cyclic groups, and the stable letters generate a free retract \(F\).
A finite index normal embedding of \(F\) in a rank two free group could compress the generating set if we can take free products of copies of \(L\) over \(F\).
C2695 handles the HNN groups individually.
C2586 suggests recording the stabilizer-invariant labels needed for amalgamation.

## Approximating an extra action

Let \(\Lambda\) be a graph of groups with amenable edge groups and let \(H\) meet every conjugate of a vertex group trivially.
Use \(X=B_\Lambda\times [0,1]^{\Lambda/H}\) with independent label fields.
For each vertex group \(V\), restriction of both index sets to \(V\) is free.
It follows by grouping and splitting independent uniforms that \(X\) restricted to \(V\) can be realized on \(B_{V*\mathbb Z}\), whose full orbit relation is ergodic even for finite \(V\).
For a finite word test take one such copy per required vertex, with their product relation.
It has MDC simultaneously in all blocks if the \(V\) are in the same class as in C2694.

At a tree or stable edge \(e\) take the actual transformation \(t_e\) of the common \(X\) with \(t_e=1\) for tree edges.
Pair the two endpoint actions of the edge subgroup by finite parts as in C2695.
Use a partition into parts for the initial action and transport it to the final one by \(t_e\).
Refine the pairings of centers by the list of required finite observables at all members of each part and their actual images under \(t_e\).
The paired classes have equal measure by construction.
Transfer these sets to the respective vertex coordinates of the product space.
Match center sets of each class using ergodicity there.
The resulting edge maps respect the group relations approximately by the small boundary of the parts.
They transfer every required observable exactly across a single edge.
Include enough translated observables for the fixed paths.
The names along every tested path are then the true names at its endpoint, expressed in the starting coordinate.
Use independent regular labels to distinguish nontrivial words and the reductions to treat identities.
One can transfer the full measured determinant condition on products of the true \(X\) actions by the finite moment argument of C2694.
The resulting assertion is stronger than the individual graph theorem C2536 because there can be other factors in each product.

## Amalgamation

Suppose \(L_i\) have a common retract \(H\), kernels \(N_i\).
The amalgam is \((*_i N_i)\rtimes H\).
Suppose the actions on \(X_i=B_{L_i}\times [0,1]^{L_i/H}\) satisfy the joint MDC condition.
Use their product and the finite permutations of C2586, taking the random permutation \(P_i(x_i)\) from the coordinate of the identity coset.
Let \(N_i\) act on its own \(X_i\) and update the overlapping tuple coordinates by \(P_i(n x_i)P_i(x_i)^{-1}\).
Act by \(H\) diagonally on the \(X_i\) and trivially on the tuple.
The identity coset label is \(H\)-invariant.
Thus conjugation by \(H\) is exact.
At distinct positions of \(N_i\) the random permutations are independent because \(N_i\cap H=1\).
Every nonempty reduced kernel word moves almost every starting point in the limit by the private and shared coordinate calculation in C2586.
Every element with nontrivial \(H\)-component acts nontrivially on each \(L_i\) factor.
This gives the C2694 test with a finite amplification.
For arbitrary twists of the copies of \(H\) use the chosen embeddings and the twisted retractions, so \(H\) always has the same parameterization on both sides.

## More general position orbits

For a countable \(\Lambda\)-set \(E\), consider \(X=B_\Lambda\times [0,1]^E\).
For each vertex \(V\) and orbit of its restriction to \(E\), write \(S\le V\) for the stabilizer.
It is enough to have a normal \(N\unlhd V\) contained in \(S\), with \(V/N\) in the joint class and \(S/N\) amenable.
This includes all amenable stabilizers and any fixed points.
Only finitely many such orbits are needed for finite path words and cylinder observables.

At that vertex take \(B_{V*\mathbb Z}\) and for each used orbit an extra \(B_{(V/N)*\mathbb Z}\).
The diagonal \(V\)-action by projection belongs to the full group of their product relation, which is ergodic.
Supply \(B_\Lambda\) exactly on the first factor by grouping the \(V\)-orbits.
For the chosen orbit of \(E\) use the shifted minimum lift on the quotient group as in C2696 and read an independent uniform field at the lift.
At a single point the labels have the exact joint law, even on the whole orbit, by disjointness of the cosets and independence of the selector field.
On finitely many tested moves and sites there is exact equality of the labels with arbitrarily high probability.
Unused orbits can have independent labels without conditions on moves.

Choose tower shapes on the \(B_\Lambda\) factor only, so the pullback of a center is an exact center for the vertex model.
Refine by the finite true observable patterns on all members of the part as calculated at the center.
Use both the initial and final patterns, transported by the actual stable symbol.
The matched center sets have exactly equal measure.
Recovering the patterns at each translated member of a center uses only finitely many tested moves inside each vertex.
Use these tests after choosing the shapes, so all their exceptional probabilities together can be made arbitrarily small even after summing over the finite possible indices of the members.
This supplies the successful approximation used for products of actions.

## Other graphs and a finite supergroup of the free retract

The same argument permits an arbitrary graph product of the kernels \(N_i\), with the fixed \(H\) acting separately by conjugation on each factor.
The private coordinate and the coordinate for each nonedge may be used exactly as in C2586.
The hypotheses on \(B_{L_i}\times B_{L_i/H}\) follow by C2702 when the retracted subgroups have the specified intersections with conjugates of the vertex groups in graphs over amenable edges.
For the HNN example \(H\) acts freely on the tree by the retraction killing the base vertex.

One can also enlarge the common retract to any finite index overgroup \(D\).
In \(L*_H D\) project to \(D\) by the retraction of \(L\).
The kernel is the free product of the copies of \(N\) conjugated by representatives of \(D/H\), by the presentation or normal form.
Take the finite index normal core \(D_0\le H\).
Over \(D_0\) the action fixes the factors, with conjugation by \(d^{-1} D_0 d\le H\) for the corresponding representative \(d\).
The random permutation at the identity coset of \(H\) is invariant under this subgroup and still separates positions in \(N\).
Thus the same product model applies with diagonal acting group \(D_0\).
The full group follows by finite index enlargement, embedding in the wreath product by the finite quotient.
This would allow replacing the \(n\) stable letters by a rank two free factor containing them with finite index.
It is useful also to take \(D\) virtually free and \(H\) free when torsion is allowed.

## Retaining coset labels and arbitrary free supergroups

For \(L_i=N_i\rtimes H_i\) use the actions \(X_i\) above.
Let \(D\) in the class act by any homomorphisms to \(H_i\), also using a regular Bernoulli shift of \(D\) itself.
The model tuples are unchanged by every \(d\in D\), and every tested word outside \(D\) has a nonempty kernel component which changes the tuple with probability tending to one.
Thus both the full point and the tuple alone give the equality tests needed to simulate \(B_M\) and \(B_{M/D}\), respectively, for the resulting graph product extension \(M\).
Use the finite table averaging of C2694, with one independent table for the tuple and one for the full point.
This proves the product condition on the **pair** \((M,D)\), meaning products of the actions (2) in C2702 with that coset set.

Finite permutations of factors are allowed.
Pass to the kernel \(D_0\) of the permutation action.
Over \(D_0\) use the preceding result.
The full action restricted to \(M_0\) uses the same coset set and a Bernoulli shift with a larger base.
The product condition ascends to a finite index group by decomposing its action kernels in finite blocks over its subgroup, with the normalized inner matrix trace.

For \(L=N\rtimes H,\ H\le D\) with \(D\) any countable free group, \(G=L *_H D\) is the extension of a free product of copies of \(N\) indexed by \(D/H\), with the shifts and the \(H\)-values of the section cocycle.
Complete the finitely many tested steps on these cosets for each free basis element independently to a finite permutation with the given \(H\) values on the steps.
Use trivial extra labels and the inverse rule for inverse basis letters.
Freeness of \(D\) now gives an exact action on the finite free product of copies, preserving all the tested paths and kernel words.
This gives simultaneous approximation of group equality and membership in the distinguished \(D\), hence passes the product condition on those pairs to the limit.
No finite generation of \(H\) or separability hypothesis on the other factor is needed.

## Three generators with logarithmic length and prescribed graph inclusions

For any group \(Q\) with \(n\) generators, also allowing a countable list, take \(L\) with the cyclic HNN relations above.
Embed its group of stable letters in \(D=F(a,b)\).
The three words \(u_j=a^j b a^{-j}\) for \(j=0,1,2\) freely generate by the successive heights of the \(b\)-letters.
For distinct positive binary words \(v_i\) on \(u_0,u_1\) set \(f_i=v_i u_2 v_i^{-1}\).
Then the \(f_i\) are free, by free product normal form.
Take the binary digits of the positive integer \(i\), of length \(O(\log(i+1))\).
The three generators \(a,b,t\) of \(L *_F D\) represent \(g_i\) by \([f_i,t]\).
Conversely in a word representing an element of \(Q\), give each \(t^{\pm1}\) unit cost and the entire \(D\) zero cost.
In the intermediate HNN base \(Q*\langle t\rangle\) use the generating list \(t,g_i t\).
All cyclic transfers preserve the cost of powers since \(t\)-exponent counts each of those letters once.
The last \(Q\) length is at most the initial \(t\)-cost by killing \(t\) in the base.
For the word algorithm at each amalgam reduction a word in the stable subgroup transfers as a free word of length bounded by the initial length after projection to \(D\).
To go back from \(D\) to \(F\), keep the heights \(0,1,2\) at successive \(b\)-letters and the reduced \(u_0,u_1\) prefix at each \(u_2\)-letter.
Each such prefix must equal one of the \(v_i\), and the corresponding total projections must be trivial.
Reduced words in the \(f_i\) have exactly one \(u_2\) letter per \(f_i\) after cancellations.
Membership on the \(L\) side uses comparison with the retraction by the HNN normal form.

For any graph with original vertices \(Q_v\) and fixed edge images therein, replace every vertex by this three-generator group using \(t_v,a_v,b_v\) privately.
First glue the original graph and use a single HNN base formed from its fundamental group and all \(t_v\) freely.
The stable group is free on all \(f_{v,i}\), embedded in the free product of the \(D_v\).
This gives exactly the desired presentation and C2702 and C2705 apply once to the whole graph.
For finite data this retains finite presentation.
The bounded number of generators of each enlarged vertex permits using C2589 for sofic images, and adding a square root at a prescribed original element as in D277 to prevent a virtual retraction.
For an individual input the further C2704 embedding on the three fixed generators gives two generators with no nontrivial sofic images and the optimal logarithmic cost, still preserving the simultaneous product condition with the fixed seed.

## A two-sided estimate for arbitrary weights

Allow distinct binary words \(v_i\) of varying lengths.
Give \(g_i\) cost \(1+|v_i|\) in \(Q\).
There should be an absolute reverse estimate for this weighted length too.
Represent an element of \(Q\) by a word on \(a,b,t\) in the three-generator group.
Its projection to \(D\) is trivial.
Move the \(D\)-letters to the right, retaining a sequence of conjugates of \(t^{\pm1}\) at prefix positions in \(D\), read from the left.
By C2705 (6) project the free product of the kernels to the one at the identity coset, deleting terms whose positions are outside \(F\).
The remaining positions are in \(F\), and their successive distances measured in \(D\) from the identity onwards sum to at most the initial number of \(D\)-letters.
Partition nonroot positions into maximal runs with a single initial signed \(f_i\)-letter in the free basis of \(F\).
Entering a run of type \(i\) costs at least \(1+|v_i|\) in \(D\).
Indeed the reduced \(F\)-word of the transition contains the incoming letter since the two initial signed letters are different or the previous position is the root.
In the reduced \(u\)-alphabet every \(u_2\) letter survives, and the projection to the two binary letters immediately before that occurrence is \(v_i\).
The reduced word in \(D\) has at least as many \(b\)-letters as the total length in the \(u\)-alphabet.

The kernel of \(L\to F\) is a tree of copies of \(Q*\langle t\rangle\) indexed by \(F\), with the incident subgroup at the root equal to \(\langle g_i t\rangle\) towards \(f_i\) and to \(\langle t\rangle\) towards \(f_i^{-1}\).
This follows from the HNN presentation by translating its cyclic relation to each vertex, or by constructing the inverse maps after adjoining the shifts.
Collapse each branch to one group attached to the root over its cyclic subgroup.
Reduce the word of branch runs and root letters by the amalgam normal form.
Any final branch transfer to the root is supported by at least one original run in that branch, with disjoint intervals for the transfers that survive.
The root expression for \(q\) therefore uses powers of \(g_i t\) and \(t\), with the sum of the costs of the former **blocks** bounded by the initial movement cost.
Each reduced block \((g_i t)^n\) can supply at most one syllable \(g_i^{\pm1}\) in the final \(Q\)-word.
During multiplication of reduced blocks in the free product, one can remove only a prefix and later a suffix of the contributions from each new reduced block.
Equivalently in the tree of the free product its path visits the root \(Q\) vertex at most once.
This rules out charging a large exponent instead of the cost of the block.

For a prescribed positive integral length function of at most exponential growth on a countable group, list all nonidentity elements.
Assign distinct binary words of length a fixed integer multiple of their lengths, sufficient to encode each sphere.
The resulting weighted word metric is comparable to the supplied one by the triangle inequality and one-letter expressions.
Compare OO13 Theorem 1.1 at p. 2.
Here the further two-generator embedding requires no change in the length constants dependent on the input group.
