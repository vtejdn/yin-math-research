---
author: Yin
---

# A countable family of marked subgroups in one finitely generated group

For A0006 v2 on S42, D277 supplies a common vertex for prescribed edge groups but its finite generation needs finite data.
Try the classical embedding by two unrestricted wreath products with the integers.
One must retain the determinant bound on amalgamating **over the old subgroups**.
The edge groups need not be residually finite.
The target family includes all countable groups in one class satisfying C2586 (1) on every finite list with repetitions.

## Operations retaining the bound on amalgams

Fix a countable list \(A_i\) in the class.
A vertex carries specified embeddings of these groups, with several distinct copies of a type allowed.
Consider any graph matching designated copies by the *fixed* identifications, allowing repetitions.
Use one common class for the conclusions on all such graphs.
Start with a direct sum of groups \(A_i\), with one coordinate for each designated copy.
This case uses D277 with trivial position groups since the transport around a cycle is trivial.
At each subsequent step all uses of a marked subgroup must remember which coordinate supplies it.
Allow reparametrization by arbitrary automorphisms chosen separately at each coordinate at the initial stage.
They cancel in every closed walk in the graph of types when all uses of a given coordinate employ the same marking.

For finite powers and a finite cyclic permutation of the factors, map the whole graph to the finite product of the cyclic permutation groups for its vertices.
Only finitely many vertices are needed for finite words, by the reduced path criterion.
Its kernel acts on the tree with quotient a graph of the finite direct powers and identical marked edges.
At the lifted vertices only the indicated coordinate moves, if coset representatives in the permutation complements are used.
Conjugations in vertex groups can be absorbed in path symbols.
One can also allow finite products of these operations at once and lift repeatedly.
Closure under finite extensions follows from monomial models as in C2535 using the finite word criterion C2694.
This reduces iterated powers and finite cyclic shifts to the initial case.

For an unrestricted \(\mathbb Z\)-shift, use a countable subgroup of the full power extended by the shift, with the marked copy at coordinate zero.
For finite tests send each shift to the cyclic shift modulo \(m\), moving a uniform independent residue at the vertex as well.
At a residue \(r\) a function \(f\) acts by its entries on a length \(m\) window containing zero, one representative per residue, in the corresponding finite cyclic wreath product.
Choose the window \(I_r\) so \(I_{r+1}=I_r+1\) except at one wrap.
Then on most points the relation with the shift holds for each required translation and all products within the base hold exactly.
At a matched copy the action uses the actual coordinate zero, independently of the starting residue.
A reduced nonidentity path stays reduced with high probability since a nonincidence can be witnessed by a nonzero shift or by finitely many coordinates.
Use the pmp full group test on the Bernoulli shift of the graph of finite cyclic wreath products times the full finite relation of residue indices.
In the next stage the vertex can be a finite product of such subgroups, with separate windows in each factor.
This suffices for two iterations.

## Encoding

Use \(Q=\bigoplus_i A_i\).
In the first unrestricted wreath product include a function constant at \(q\) on the positive half-line and trivial elsewhere, for each \(q\in Q\), and the shift \(t\).
A commutator with \(t\) is \(q\) at a single site after choosing its direction and endpoint.
For the outer function put \(t\) and this countable list of functions at separately chosen positions with all nonzero ordered differences distinct, for example powers of two.
Then two translates overlap at only one point when aligned on a prescribed pair.
Their commutator puts the given \(q\) at outer and inner zero.
Thus the outer shift and this single function generate a subgroup containing every marked copy.
This subgroup is torsion-free for torsion-free input.
Use a nonhalting group of C2588 and the cyclic attachments of C2589 after this construction to make all sofic images trivial with a fixed number of generators.
To prevent retractions for infinitely many chosen types, add square roots of rootless infinite order elements to the individual \(A_i\) **before** the direct sums if compatible with their graph gluing.
For the single double example it suffices to add one root after embedding.
The classical embedding needs a checked source for attribution.
The new issue is preservation of the graph determinant condition over the specified copies.

## A more general window and an explicit embedding for the finite permutation groups

For an amenable position group \(P\) let \(W\) be a finite right Følner set.
Take a uniform state \(x\in W\) and a permutation \(\tau_x\) of \(W\) sending fixed slots of each of the finitely many marked sites \(s\) needed at a vertex to \(x s\).
Use the same for \(s=1\).
This is possible when all those points are in \(W\), with arbitrarily small exceptions.
Write \(f_x(l)=f(x^{-1}\tau_x(l))\).
A group element \((f,p)\) changes the state to \(x'=x p^{-1}\), extended to a permutation, and outputs
\[
                          ( f_{x'},\tau_{x'}^{-1}\tau_x )
                          \quad\text{in } L^W\rtimes\operatorname{Sym}(W).
\]
On successful steps these labels compose by the wreath multiplication.
Every marked copy occupies its prescribed slot whenever the current state is good.
A nontrivial shift moves the slot for the identity on successful steps with good endpoints.

At the next reduction one can avoid a finite index argument.
Suppose vertex groups are \(D_v\rtimes S_v\) where \(D_v\) are the finite powers and \(S_v\) finite groups permuting identical factors and their marks.
All edge groups lie in the \(D_v\).
Use the finite state \(p\in\prod_v S_v\).
Reading \((d,s)\) at \(v\) moves \(p\) to \(p'=s p\) and outputs \((p'_v)^{-1}\cdot d\) at \(D_v\).
An edge keeps \(p\) and is replaced by the corresponding parallel edge indexed by \(p\), with the two inclusions transported by \(p_v^{-1}\) and \(p_w^{-1}\).
Vertex products and the edge relations hold exactly.
After consecutive opposite crossings a nontrivial permutation gives two distinct parallel edges.
With trivial permutation the intervening vertex element remains outside the matched copy whenever the original path was reduced there.
Thus the resulting group maps injectively to the regular restricted wreath product of this parallel edge graph group by the finite state group.
This proves the finite permutation step by C2694, using only the preceding class of marked groups.
It is enough to state the hypothesis for finite graphs with vertices finite products from the family.
An exhaustion or testing finitely many paths gives countable graphs.
