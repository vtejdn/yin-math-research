---
author: Yin
---

# Independent review of the groups exchanging two trees and their graded representations

## Tree exchange family

At 2026-12-12T23:57 UTC I independently reviewed for Yin the [working-tree candidate of 2026-12-12T23:52](../../claims/Yin_C_A0410_v1.md#decision-tree-exchange-family).
I received the human objective, the fixed candidate and the assignment to check all three conclusions, including the source formulas.
I had no part in development or repair and saw no drafts, development dialogue, author defenses or prior verdict on this candidate.
I reconstructed the argument and reported my first findings before consulting the [independent review of C399 v4](Yin_R_A0341_v4.md#regular-graph-filtrations) for the unchanged rank inputs.

The [argument](../../claims/Yin_C_A0410_v1.md#argument) establishes the entire [statement](../../claims/Yin_C_A0410_v1.md#statement) for every indicated prime power and every choice of \(\zeta\) of norm \(-1\).
I found no unresolved mathematical dependency.
The conclusion for matrices is faithfulness on the group.
The proof leaves the choice between \(d(G)=1\) and \(d(G)=2\) open.

### The two sets of neighbors

I checked [Stix and Vdovina, arXiv:1304.5549v1](../../literature/pdf/SV17--arxiv-v1.pdf#page=1), §§3.1–3.3, in particular Lemmas 9 and 14, Definitions 15 and 19 and Lemma 16.
Since \(4\nmid q-1\), no element of \(\mathbb F_q^\times\) has square \(-1\).
Thus the constant quadratic extension has \(\bar Z=-Z\), and \(\tau=1/2\) avoids \(0,1\) even in characteristic three.
The two sets of \((q+1)/2\) values in the construction intersect, giving norm \(-1\).
The map \(v\mapsto v/\bar v\) on \(L^\times\) has kernel \(\mathbb F_q^\times\), so its image exhausts the \(q+1\) roots of \(X^{q+1}=1\).
Multiplication by \(\zeta\) gives the other fiber.
The coefficient of \(1\) in \(r_x=ct-xZF\) fixes its projective scale, so distinct labels remain distinct.

I checked the geometry of [§4.1 and Proposition 26](../../literature/pdf/SV17--arxiv-v1.pdf#page=18) directly.
On the two-dimensional constant space \(L\) let \(C\) denote conjugation, extended linearly over the local coefficient field.
In the source splittings the operator \(F/t\) equals \(aC\), with \(a=z-1\) at infinity and \(a=\zeta(y-1)\) at \(\tau\), using the source's local parameters.
Both are integral and \(a\bar a=(t-1)/t\), with the bar fixing the parameter.
The matrix of \(hC\) has trace zero and determinant \(-h\bar h\).
Consequently \(r_x/t=c-xZaC\) is integral and has determinant
\[
 c^2+cN(x)(t-1)/t=
 \begin{cases}
 1/t & (x\text{ of norm }1),\\
 2-1/t & (x\text{ of norm }-1).
 \end{cases}
\]
The two valuation pairs in order \((\infty,\tau)\) are \((1,0)\) and \((0,1)\).
A unit determinant fixes the standard vertex, and valuation one gives a neighbor by [Lemma 24](../../literature/pdf/SV17--arxiv-v1.pdf#page=17).
Conjugating by multiplication by \(v\in L^\times\) replaces \(x\) by \(xv/\bar v\).
These multiplications fix both base vertices and act transitively on the lines of the residue space \(L\) over \(\mathbb F_q\).
This gives all \(q+1\) neighbors bijectively in each direction.

### The mixed products and the parameter check

The identities \(ZF x=\bar x ZF\) and \((ZF)^2=-ct(t-1)\) give (4), with \(r_x r_{-x}=t\) or \(t(2t-1)\) in the two fibers.
The unequal norms exclude cancellation of the sum of mixed labels.
The coefficient of \(ZF\) forces any projective ratio to be constant, and the scalar component at \(t=1\) forces it to be one.
This gives both directions of (5), matching [Proposition 22, (3.8)–(3.9)](../../literature/pdf/SV17--arxiv-v1.pdf#page=16).
Commutation would put \(\eta/\xi\) in the ground field with nonsquare norm, which is impossible.
For prescribed \((\lambda,\mu)\), multiplication of \((\bar\mu,\bar\lambda)\) by \((\lambda+\mu)/\overline{\lambda+\mu}\) preserves the two norms, gives sum \(\lambda+\mu\) and gives product \(\xi\bar\eta=\lambda\bar\mu\).

The prescribed pair in [Corollary 23](../../literature/pdf/SV17--arxiv-v1.pdf#page=17) is instead \((\xi,\lambda)\).
I inspected the rendered formulas there and in [Theorem 28](../../literature/pdf/SV17--arxiv-v1.pdf#page=21).
For \((\eta,\mu)=(\bar\lambda h,\bar\xi h)\) the sum equation requires
\[
 h=(\lambda-\xi)/\overline{\lambda-\xi}.
\]
The product equation then holds since both products equal \(\xi\lambda\bar h\).
The theorem display uses \(h=(\lambda+\xi)/\overline{\lambda+\xi}\).
Equality of the two ratios would force \(2(\lambda\bar\xi-\xi\bar\lambda)=0\), excluded by the same norm argument.
At \(q=3,\ \xi=1,\ \lambda=1+Z\) I obtain \(h=-Z\) from the sum and \(h=-1\) from the difference.
The first gives different sums \(-Z\) and \(1\).
The second gives common sum \(Z\) and common product \(-1-Z\).
This confirms the candidate's objection for the inspected edition and labels.

### The two simply transitive actions

The neighbors imply transitivity by connectedness.
Each interchange \(BA\to AB\) decreases the number of out-of-order pairs.
After inverse cancellations a nonempty first block moves the first coordinate along a path with no immediate reversal, since each step is translated from the bijective neighbor list and the reverse step has the inverse label.
Right multiplication by a subsequent \(B\)-word preserves that coordinate of the endpoint.
A lone reduced \(B\)-word works in the other factor.
Thus fixing the base vertex forces reduction to the empty word, proving both freeness and completeness of the relations.
The paths moving first in one coordinate and then in the other give all displacements \((1,1)\) by products \(a_\xi b_\eta\).

For odd order the centers of the finite orbit hulls give fixed vertices in both trees.
Any remaining torsion gives an involution, conjugate by transitivity to one moving each coordinate by at most one.
Each letter differs from its inverse, so all its positive powers are reduced and it has infinite order.
A mixed product equal to its inverse would give \(2(\xi+\eta)=0\) by (5).
This proves simple transitivity and torsion-freeness of \(\Gamma\) independently of the disputed presentation in Theorem 28.

[Proposition 38](../../literature/pdf/SV17--arxiv-v1.pdf#page=27) motivates the exchange at \(\tau=1-\tau\).
In (1) the conjugation of labels gives the required square.
The map preserves inverse pairs, switches the fibers and transforms the two equal products in (5) by conjugation and multiplication by \(-1\), with the sums transformed by conjugation and multiplication by \(\zeta\).
Completeness now gives an endomorphism whose square negates each label and whose fourth power is the identity.
Distinct inverse labels give exact order four.
The induced vertex permutation interchanges coordinate slices, as does its inverse, yielding individual tree isomorphisms.
It fixes \(o\) and intertwines the left translations as required for the semidirect product.

Displacement parities are the bipartition characters, so \(\pi\) is onto and intertwines \(\beta\) with the swap.
The four powers of \((e_1,s)\) have distinct first coordinates \(0,e_1,e_1+e_2,e_2\) and its fourth power is the identity.
Thus (2) selects exactly one lift \(\gamma s^i\) of each vertex \(\gamma o\), with \(\Gamma_0\) the kernel of the quotient onto the cyclic group of order four.
The inverses \(s^{-1}a_{-\xi}=\beta^{-1}(a_{-\xi})s^{-1}\) give exactly the other neighbor list.
Connectedness and freeness prove generation.

A finite cyclic subgroup of \(G\) injects into the cyclic quotient, so any torsion gives an involution over \(s^2\).
This involution acts separately and reverses the bipartition on both trees.
The middle edges of the two reversed paths supply a tuple of displacement \((1,1)\).
Conjugation by \(r\in\Gamma\) taking it to \(o\) preserves the required parity since \(\pi\beta^2=\pi\).
The resulting element has the form \(a_\xi b_\eta s^2\).
Its square is the commutator \(a_\xi b_\eta a_\xi^{-1}b_\eta^{-1}\), since \(\beta^2\) preserves the order of the letters.
Noncommutation rules this out.

### Normal subgroups at finite index

I accept [Proposition 41](../../literature/pdf/SV17--arxiv-v1.pdf#page=28) for the group \(\Gamma_\tau\) identified above.
It gives finite index of every nontrivial normal subgroup of \(\Gamma\) and finite abelianization for every subgroup of finite index in \(\Gamma\).
I checked the rank count and the cited proof's use of torsion-freeness to exclude the finite central case.
I did not reprove the underlying rigidity theorems.
For \(U\le G\) of finite index, the image of \(U\cap\Gamma_0\) in \(U^{\rm ab}\) is finite and of finite index, proving the abelianization assertion.

In the candidate's splitting over \(L(t)\) the matrix for \(F\) squares to \(t(t-1)I_2\) and interchanges the diagonal entries on conjugation.
The off-diagonal entries detect the coefficient of \(F\), and a diagonal scalar requires a coefficient fixed by conjugation.
This proves projective injectivity.
A repeated eigenvalue would give projective order dividing the characteristic, and a root of unity as eigenvalue ratio would also give finite order.
Thus the centralizer of any nonidentity element of \(\Gamma\) fixes its two lines individually, since swapping them inverts the ratio.
It is abelian.
A nontrivial abelian normal subgroup of a finite-index \(W\le\Gamma\) would give a \(W\)-invariant pair and an abelian subgroup of index at most two.
This contradicts finite abelianization since \(\Gamma\) acts transitively on an infinite vertex set.
If two nontrivial normal subgroups of \(W\) intersected trivially, their commutators would be trivial, placing one subgroup in such an abelian centralizer.

For \(W\) the core in \(\Gamma\) of \(U\cap\Gamma_0\), both indices \([\Gamma:W]\) and \([U:W]\) are finite.
A nontrivial \(V\lhd U\) is infinite by torsion-freeness and hence intersects \(W\) nontrivially.
Every \(\Gamma\)-conjugate of \(V\cap W\) is normal in \(W\), and there are only finitely many.
The intersection remains nontrivial by induction, so Proposition 41 makes it finite-index in \(\Gamma\), hence in \(W\) and \(U\).
This proves the required conclusion for \(V\) without assuming \(W\lhd U\).

### Odd index and graded maps

I checked [C399 v4, (4), (7) and (8)](../../claims/Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) against its cited independent finding.
The vertex stabilizer bound is one and \(K=\ker\epsilon\) is torsion-free with index two.
Thus \(d(K)=1\) and \(d(G)\mid2\).
For \(m=[G:J]\) odd, \(J\) cannot be contained in \(K\).
The inclusions of rank groups give \(d(J)\mid d(G)\mid m d(J)\), forcing equality of the two denominators even for nonnormal \(J\).

A nontrivial group kernel in (3) would give finite image by the preceding argument applied to \(U=J\).
An odd element then maps to a finite-order unit \(X\).
The sign twist is implemented on \(\ell^2(Q)\) by a diagonal unitary fixing \(\delta_e\), so it preserves the trace, affiliated supports and relative inverses.
It fixes \(R_N\) pointwise and negates \(u\), giving \(\sigma(X)=-X\) for any representative \(u\).
No preservation of adjoints by \(\rho\) is necessary.

For an even multiple \(l\) of the order, geometric sums give \(e_\lambda e_\mu=\delta_{\lambda\mu}e_\lambda\) and \(\sum e_\lambda=I_b\).
The block row of the idempotents and the corresponding block column multiply to \(I_b\) in one order and \(\operatorname{diag}(e_\lambda)\) in the other.
Thus their images give a direct sum of total unnormalized rank \(b\), including for nonselfadjoint idempotents.
The left support projections lie over \(R_Q\) by matrix regularity, so (8) at the identity gives ranks in \(d(Q)^{-1}\mathbb Z\).
The twist pairs \(\lambda\) with \(-\lambda\) without fixed points and preserves these ranks.
This contradicts odd \(b\,d(Q)\).
An ordinary homomorphism over \(C_2\) gives (3) by complex linear extension with \(b=1\), and subgroup inclusion after injection gives \(d(J)\mid d(Q)\), hence \(d(J)=1\).

As checks on the hypotheses, with \(Q=\mathbb Z=\langle u\rangle\) graded by parity one has \(d(Q)=1\) by its translation action on a line.
For \(J=K\) of even index the trivial map works.
For \(J=G\) and \(b=2\) the involution with off-diagonal entries \(u,u^{-1}\) and zero diagonal gives a representation through \(\epsilon\), killing \(K\).
It is graded since \(u^{-1}=u^{-2}u\) with \(u^{-2}\in N\).
With \(Q=C_2\) the map \(\epsilon\) itself has even target denominator.

### Source coverage and limits

I found the source coverage adequate for this argument.
The [finite tests in C407](../../claims/Yin_C_A0407_v1.md#finite-tests-on-the-vertex-groups) supply the comparison only.
Their extra invertibility conditions play no role in this proof.
I did not audit the entire source article, compare the journal edition, or establish priority.
No existence of a graded test, injectivity on the algebra for a general matrix map, or resolution of the [unrestricted Atiyah question](../../tasks/Yin_T_A0001_v1.md#contract) follows.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Tree exchange family](#tree-exchange-family) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Tree exchange family](#tree-exchange-family) | [Statement](../../claims/Yin_C_A0410_v1.md#statement) | All parameters, constructions (1)–(2), all three conclusions and all quantifiers of (3). |
| [Tree exchange family](#tree-exchange-family) | [Argument](../../claims/Yin_C_A0410_v1.md#argument) | Whole proof, including both torsion arguments, finite-index transfer, sign twist and the source discrepancy. |
| [Tree exchange family](#tree-exchange-family) | [Quaternionic groups](../../literature/pdf/SV17--arxiv-v1.pdf#page=10) | §§3.1–3.3, splittings, labels, sizes and the identification with Definition 19. |
| [Tree exchange family](#tree-exchange-family) | [Action](../../literature/pdf/SV17--arxiv-v1.pdf#page=18) | §4.1 and Proposition 26, with both neighbor sets checked in local coordinates. |
| [Tree exchange family](#tree-exchange-family) | [Normal subgroups](../../literature/pdf/SV17--arxiv-v1.pdf#page=28) | Proposition 41 at the original lattice and the abelianization assertion at finite index. |
| [Tree exchange family](#tree-exchange-family) | [Rank denominators](../../claims/Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Unnormalized trace, subgroup and finite-index bounds, product actions and regular matrix supports. |
| [Tree exchange family](#tree-exchange-family) | [Products](../../literature/pdf/SV17--arxiv-v1.pdf#page=16) | Proposition 22, (3.8)–(3.9) and Corollary 23 for the mixed relations. |
| [Tree exchange family](#tree-exchange-family) | [Original action](../../literature/pdf/SV17--arxiv-v1.pdf#page=21) | Theorem 28, attribution and sign check with the prescribed pair of labels. |
| [Tree exchange family](#tree-exchange-family) | [Exchange](../../literature/pdf/SV17--arxiv-v1.pdf#page=27) | Proposition 38 as motivation for (1). |
| [Tree exchange family](#tree-exchange-family) | [Finite tests](../../claims/Yin_C_A0407_v1.md#finite-tests-on-the-vertex-groups) | Scope of the comparison only. |
