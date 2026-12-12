---
author: Yin
---

# Independent review of localization and ranks for graphs of regular coefficient rings

## Whole finding

At 2026-12-12T20:56 UTC I completed the independent mathematical inspection for Yin of the [worktree candidate dated 2026-12-12T20:50](../../claims/Yin_C_A0398_v1.md#decision-graph-localization).
I received the fixed statement and proof, the review scope and the original research question.
I had no part in development or repair and read no drafts, development dialogue or proposer defenses.
I reconstructed the argument and its mathematical inputs before consulting prior project review findings.
I then compared the unchanged inputs with the earlier findings cited below at their respective scopes.

The [statement](../../claims/Yin_C_A0398_v1.md#statement) follows from the [argument](../../claims/Yin_C_A0398_v1.md#argument) under the specified coefficient and support hypotheses.
This includes (1)–(5), the division-ring conclusion and each application.
I found no unresolved mathematical dependency.
The proof separates injectivity of the abstract ring from injectivity of the localization map into the affiliated ring.
Both are needed here.

### Coefficients and finite cuts

The vertex rings and incident copies carry the inherited involution.
Conjugation by the stable letter preserves it and intertwines the subgroup expectations.
It also preserves the ambient regular closure \(R\), since both the letter and its inverse are among the evaluated generators.
Thus checking (H) on all matrix projections at one incidence suffices for the other.
All images, kernels and products of affiliated matrices in the algebraic calculations use the affiliated ring operations.
The [subgroup inclusion](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) acts by identical copies on right cosets, preserving supports and traces and reflecting units.
This part uses no division-ring hypothesis.
Positive definiteness passes to the coefficient rings.
Matrix regularity and uniqueness of the relative inverse identify each local support with the actual one, also for a rectangle placed in a single off-diagonal block.
In particular the kernel of any evaluated finite system over \(R\) has a bounded projection over \(R\).

I checked [FSP26, Definition 3.1, pp. 166–167](../../literature/pdf/FSP26.pdf#page=14) with incidence 1 at the terminus and [DW13, arXiv v3, pp. 20–25](../../literature/pdf/DW13--arxiv-v3.pdf#page=20) for the group normal forms.
Propositions 3.3 and 3.7, Corollary 3.9 and Remark 3.13(ii) give vertex injections and preservation of the edge sequence of a reduced path in the tree presentation.
In a subgraph containing the connecting tree paths, a reduced based loop stays reduced in the whole graph since the incident subgroups on its path are unchanged.
A nontrivial word with no edges survives by the vertex injection.
These checks justify both group cuts and the finite subgraph embeddings without any cardinality restriction on the groups.
Every finite ring expression uses finitely many edges and vertices, and finitely many finite tree paths connect them.
For the ring induction only maps from these smaller presentations are needed at first.
All use the same ambient \(U_G\) and the original (H).

At a tree cut every alternating product of centered group monomials stays outside the edge group.
For the HNN cut with \(T=\operatorname{diag}(1,t^{-1})\), the conjugated factor has diagonal entries in the two subgroup algebras and centered monomials \(c_1t\) and \(t^{-1}c_1\) off the diagonal.
At a possible pinch \(t\,x\,t^{-1}\), the intervening diagonal coefficient is centered over \(C_2\).
At \(t^{-1}x\,t\), multiplication on either side by elements of \(C_1\) keeps the centered monomials outside \(C_1\).
Thus the reduced words with a stable letter stay outside the base group.
The diagonal expectation kills them.
Separate ultraweak continuity and centered group-ring density give freeness, and expansion of matrix products gives its amplification.
This checks the [Ueda model](../literature/Ued08/Yin_U001.md#ued08-u001) directly in the needed orientation, including a loop or equal incident subgroups.

### The rank identity and the stable factorization

Multiplying each evaluated row \(L_i\) on the left by the affiliated unit \((I+L_iL_i^*)^{-1}\) gives a bounded row in the same factor by the singular-value function \(s/(1+s^2)\).
The affiliated kernel and the rank on every right restriction are unchanged.
For the resulting bounded rows let \(p\) be the joint kernel projection and \(Q\) its expected support.
Faithfulness gives \(p\le Q\), so the rows restricted by \(Q\) have joint kernel \(p+I-Q\) on the full input space.
Its expectation has full support, including when \(Q=0\).

I checked [C7, equation (4)](../../claims/Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) and the [independent finding](Yin_R_A0020_v13.md#whole-finding) for this step.
For full expected support and \(0<t<1\), adjoining the spectral projection of the expected meet on \([0,t)\) to both individual kernel projections makes the expectation of the enlarged meet at least \(tI/2\).
The trace of the cut tends to zero as \(t\downarrow0\).
The enlarged join is the identity by the bounded-inverse case.
The two-projection dimension formula bounds the trace of the original join's complement by the trace of the cut, proving that the original join is the identity.
The bounded-inverse case uses the complements of the projections at \(b=0\) in [BBL21, arXiv v2, Theorems 3.2 and 3.5(vii), pp. 6–8](../../literature/pdf/BBL21--arxiv-v2.pdf#page=6), after normalizing the trace to a state.
The meet assertion and bimodularity force both shifts to vanish by invertibility of the expected meet.
I checked the [printed sign and trace issues](../literature/BBL21/Yin_U001.md#trace-calculation-in-the-preprint) against these pages.
The factorization of \(\omega_j-X_j\) uses \(f_j-\beta_j^{-1/2}(X_j-b_j)\beta_j^{-1/2}\).
The kernel in (iv) is the image of \(\ker(X_j-b_j)\) under the unit \(\beta_j^{1/2}\), with the same trace.
Summing (iv) by (v) thus gives \(1+\tau(p)\) for the normalized trace, with \(p\) here denoting the meet in that application.
This avoids the misprinted second kernel in Remark 3.3.
Restoring the trace scale and subtracting the complementary kernel gives (6) with the ordinary sum of both corner traces.

An elementary pivot for \(uv\) has Schur complement equal to the original matrix.
The stack adds an identity of the row size by invertible operations.
Thus only explicit identity coordinates enter the stabilization.
On a tree edge (H) lifts \(Q\) to both factors with equal abstract image.
In the HNN model the compression of the full \(C_i\)-expectation has kernel \(\{\xi:q_iH_i^*\xi=0\}\).
Its support is \(\operatorname{lp}(H_iq_i)\), over \(F_i\) by (H) and matrix regularity.
The resulting diagonal lift is common to both algebraic factors by the conjugacy relation.
After reordering, its complement is a sum of vertex projections.
The first restricted row is over the previous ring.
Removing the two outer sums of \(T,T^*\) from the second leaves a rectangle over \(F_1\), where its left support gives the factorization.
The outer units affect only the two maps.

The two row factorizations act on the same input \(x\) and separate identity inputs \(z_i\).
Their outputs are \(L_iQx,z_i\).
The additional summand \(I-Q\) supplies \(L_i(I-Q)x\) to each row, so composition gives \(B\oplus I_{k_1+k_2}\).
By (6) the intermediate projection has trace exactly \(\operatorname{rk}_G B+k_1+k_2\).
Undoing the elementary operations and deleting the zero rectangle of the initial \(e_{11}\)-padding preserve the intermediate projection and all identity summands.
This proves (2), starting from the left support at a single vertex.
The calculation also permits zero ranks and zero stabilization.

### The localization and its image

The upper triangular pivot in (7) has inverse with upper right block \(D_1^{-1}V_1U_2D_2^{-1}\).
This gives closure under products, and block sums and coordinate maps give all finite matrices.
For an evaluated zero Schur complement, the bordered matrix has precisely the pivot rank.
Applying (2) to this border gives \(L=X_2Y_2=D\oplus I_k\) of full rank and \(\operatorname{lp}(\Phi(Y_2))\le\Phi(P)\).
The rank of \(Y_2\) is at least the rank of the product, which equals \(\operatorname{tr}\Phi(P)\) by (2), so the two projections agree.
Hence \(Y_2Y_2^*+I-P\) is invertible after evaluation, even when its positive part has nonclosed Hilbert space range.
In the universal ring its inverse commutes with \(P\).
Consequently \(Y_2W=P\), and multiplying \(Y_2L^{-1}X_2\) by this expression for \(P\) on the right gives \(P\).
The abstract Schur complement vanishes because \(X_1P=X_1\) and \(PY_1=Y_1\).
This reasoning uses the involution on \(S\) only to specify the pivot and assumes no injectivity of \(S\to S_\Sigma\).

If (7) is an actual unit, its border is an actual unit with inverse over the localization image \(T_0\).
The upper left inverse block therefore proves matrix inverse closure.
Adjoints preserve the set of actual pivots, so \(T_0\) is closed under adjoints.
For general \(Z\), eliminating the border and replacing its pivot by an identity transfers (2) to \(Z\oplus I_b=XY\) over \(T_0\).
The inequalities
\[
 \operatorname{rk}(XY)\le\operatorname{rk}(Y)\le\operatorname{tr}P=\operatorname{rk}(XY)
\]
give \(\operatorname{lp}(Y)=P\) and \(\operatorname{rp}(Y)=\operatorname{rp}(XY)\) by the respective support inclusions.
Thus \(Y^*(YY^*+I-P)^{-1}Y\) has first diagonal block \(\operatorname{rp}(Z)\).
The inverse on this support of \(Z^*Z\), extended by the identity off it, gives the stated relative inverse formula after multiplication by \(Z^*\).
This verifies regularity of \(T_0\), and any regular star subring containing the evaluated generators contains the same actual matrix inverses.

For the division closure I checked the [Gram argument](../../claims/Yin_C_A0132_v1.md#argument) in the required generality.
The closure is stable under adjoints, and each initial segment of the columns of an affiliated unit has zero module kernel.
Positive definiteness gives zero kernel of its Gram matrix, hence invertibility by finiteness.
Successive scalar Schur pivots of these invertible leading blocks are units in the ambient ring.
Their inverses belong to the scalar division closure, giving the inverse Gram matrix and then the original inverse.
This proves both descriptions of \(T_0\) for the full graph and for every finite subgraph with its own image.

### Injectivity before localization

The [derivation extension argument](../literature/BD78/Yin_U001.md#f0001-derivation-extension-20261012) works here for arbitrary unital \(V\)-bimodules.
Under the restriction \(x\mapsto xI_d\), the two diagonal images of a subgraph pivot are conjugate by permutations to repeated invertible blocks.
The triangular image is invertible by the square-zero off-diagonal ideal.
The restriction thus factors through the actual \(T_0\) by the preceding identification.
It kills \(xI_d\) for \(x\in\ker\phi\), so multiplication by matrix units kills every matrix over that kernel.
This proves the required vanishing of the derivation for both \(d=1\) and \(d=2\).

In the coproduct, the derivation into \(V\otimes_F V\) agrees on the two copies of \(F\) by balancing.
I checked the filtration without assuming a bimodule complement to \(F\).
Replacing any letter by an element of \(F\) shortens the word, giving the two graded surjections.
At length one, reducing the first tensor leg modulo \(F\) gives \(\overline{\psi(x)}\otimes1=0\) for the first factor.
Flatness over \(F\) makes the inclusion from the tensor product with \(F\) injective, so injectivity on both factors settles length one.

At length \(r\ge2\) subtract a shorter expression with the same image before applying the derivation.
A surviving cut needs at least one letter on the left and \(r-1\) on the right.
Thus only the cut after the first letter remains, with sign \(+\) from differentiating a first letter in \(B_1\) or sign \(-\) from a second letter in \(B_1\).
Flatness on both sides embeds the tensor of the two indicated graded pieces in the quotient tensor product.
By induction the two signs act on distinct direct summands, each map being the tensor reassociation with its first letter separated.
The graded map is therefore injective.
It factors through the abstract graded surjection, so the abstract filtration maps injectively at each level as well.
Descending any finite relation completes the argument without requiring the finite words to exhaust the localization.

In the HNN coproduct the common diagonal units give \(f_{12}e_{21}e_{12}f_{21}=e_{11}=e_{12}f_{21}f_{12}e_{21}\).
Conjugating \(be_{11}\) by \(f_{12}e_{21}\) uses \(be_{22}=\theta(b)f_{22}\) and yields \(\theta(b)e_{11}\).
The resulting corner map extended by the \(e_{ij}\) recovers the first factor, \(f_{12},f_{21}\) and \(F_1e_{11}\), which generate the coproduct.
In the reverse direction it recovers \(te_{11}\) and the previous ring and matrix units.
The factors evaluate injectively by induction and conjugation, and the diagonal base is regular.
This proves the first arrow of (1) on every finite graph and then on every element of the whole graph.

### Projective modules and homology

For a competing Sylvester rank, \(XY=XPY\) bounds the stabilized rank by the rank of the vertex sum \(P\).
Agreement on vertex matrices and block additivity give the claimed greatest rank.
Injectivity on \(S\) makes a dimension-zero idempotent zero.
In (2), \(X_2Y_2=I_k\) splits off precisely \(k\) free coordinates in \(PS^a\), while \(X_2Y_1=0\) puts the original input in the complementary kernel.
The kernel is finitely generated projective and its dimension is the actual rank of \(A\) by subtraction of \(k\) in the split decomposition.
Split inclusion and projection preserve the extended image dimension for projective endpoints, and any intermediate projective bounds that dimension from above.
This proves the minimum in (3).
Over \(R\) the image, kernel and cokernel split by matrix regularity.
Their split decompositions survive extension to \(U_G\), where fullness forces kernel and cokernel to vanish by dimension.
Faithfulness for idempotents over \(R\) gives an isomorphism there, with the converse immediate after extension.
Since the full maps include \(\Sigma\), the same universal property follows.
The involution interchanges the two module conventions with equal ranks.

For \(D=XY\) idempotent, \(Y\) on its image is split by \(DX\) since \(DXY=D^2=D\).
The complementary summand has dimension zero.
Over \(S\) and over \(R\) this identifies the stabilized projective with the corresponding vertex sum.
Subtracting the identity summands proves both surjections in (4), also for infinite graphs since each sum is finite.

For (8) the twisted balancing uses \(f_1t_e=t_ef_2\) in each term.
In the cokernel, the tree identifies the vertex generators, and the surviving generator commutes with all vertex coefficients and stable letters, hence also their inverses.
Multiplication therefore identifies the cokernel with \(S\).
The tree paths give finitely supported \(h_v\) even for an infinite graph.
The formula for \(\partial t_e\) is zero on tree edges, and the derivative of the conjugacy relation reduces to \(f_1k_e-k_ef_2=0\).
The displayed left-linear map is balanced because \(\partial(xb)+h_vxb=x(\partial b+h_vb)\).
Composing on an edge gives \(a(\partial t_e+h_vt_e-t_eh_w)b=ak_eb\), including when the two vertices coincide.
This proves split exactness on the left.
The [Dicks sequence](../literature/Dic77/Yin_U001.md#dic77-u001) is the single tree-edge comparison.

After tensoring with any right \(S\)-module, the induced edge terms restrict on the first incidence and extend along the second.
They and the analogous vertex terms are flat because all modules over each regular base are flat.
Indeed the image of a finite relation matrix splits by matrix regularity, making its cokernel projective.
Taking finite sets of generators and relations, including each generator used in those relations, expresses any module as a filtered colimit of these cokernels.
Tensor products commute with such colimits, which preserve exactness.
This proves vanishing in degrees at least two for arbitrary \(S\)-modules.
[NR01, Corollary 3.27](../literature/NR01/Yin_U001.md#first-tor-vanishing) gives multiplication and the first self-Tor vanishing for the universal localization already proved.
Using a left resolution of \(R\), tensor the complex for \((R,R)\) over \(R\) with the flat right module \(M\).
Then using a right resolution of \(M\), tensor the complex for \((M,R)\) over \(R\) with the flat left module \(N\).
Associativity identifies the final homology with (5).
This gives [stable flatness](../literature/NR01/Yin_U001.md#higher-tor-boundary) and includes both modules equal to \(U_G\), without assuming flatness of \(U_G\) over \(S\).

### Division rings and applications

If the vertex rings are division rings, each regular edge subring is a division ring by the relative inverse identity.
A vertex projection has integral trace by diagonalization over that division ring and invariance of actual rank under change of basis.
Equations (2) and (7) transfer integrality to \(S\) and \(R\), respectively.
A nonzero scalar in \(R\) then has both supports equal to the identity and its relative inverse is a unit inverse.

I checked the two ring permanence assertions in [FSP26, proof of Theorem 3.10, p. 170](../../literature/pdf/FSP26.pdf#page=18).
They apply to the finite subgraph induction over division edge rings since the required inclusions have been proved.
No compatibility theorem for a crossed product is used to infer injectivity or equality of actual ranks.
In a semifir, projecting a finitely generated submodule of a free module of finite rank to the first coordinate gives a free ideal and splits off a summand.
The remaining submodule is finitely generated as a direct summand, so induction gives freeness of \(W\) in (3).
Its dimension is its free rank, giving the upper bound on [inner rank](../literature/MSY23/Yin_U001.md#definitions-and-elementary-matrix-arguments).
Actual rank bounds every free factorization from below.
For an infinite graph the finite subgraph factorization gives the same upper bound in \(S\).
Full square matrices are precisely the actual units after evaluation.

When the vertex coefficients lie in \(R_G\), the generators contain \(\mathbb CG\) and lie in \(R_G\), so \(R=R_G\).
If all vertex coefficients lie in \(D_G\), the same argument with division closure gives \(D_G=R_G\), and equality implies the vertex condition.
For the [unrestricted equation](../../tasks/Yin_T_A0003_v3.md#contract) I checked C131 at the scope independently covered in the [C158 review](Yin_R_A0172_v2.md#whole-finding).
The tensor equalizer uses epicity of the regular closure and its dominion in \(U_G\).
The balancing relations telescope in a finite marking, including inverses.
Clearing finitely many outer denominators and applying \(v\otimes w\mapsto(\xi\mapsto v\tau(w\xi))\) converts them to the right-multiplication commutators with the negative sign on the tuple.
Conversely the finite-rank tensors have two \(L^2\) legs, and canceling the outer units after balancing gives the equality for the same \(u\).
Thus the equivalence concerns existence of the stated witnesses for every affiliated input, with no restriction to bounded \(u\).

For finite edges (H) is automatic with \(F_e=R_C=U_C\).
For countable \(G\) and minimal coefficients, C158 passes from group-ring kernels to all projections over \(R_G\) using finite homogeneous systems and the compressed expected support formula.
I checked the [action argument](../../claims/Yin_C_A0145_v1.md#restrictions-of-a-group-ring-kernel-to-an-edge) and its [prior review](Yin_R_A0170_v1.md#graphs-of-groups) at the needed scope.
The missing kernel trace is bounded by the row size times the Følner boundary ratio.
Finite \(C\)-stabilizers make the restricted translates finitely supported, and finite length over \(D_C\) selects finitely many generating columns.
This places the support in \(D_C\subseteq R_C\) independently of vertex regularity of division closures.
For separable \(C\) and semisimple Artinian \(R_G\), the increasing finite-index supports stabilize by finite length over \(R_G\).
The supremum is the least \(C\)-projection above the kernel by Fourier support.
This gives \(R_G\cap U_C\) as in C158, with all intermediate vertex choices still subject to the standing regularity and incidence assumptions.
For torsion-free \(G\) satisfying complex strong Atiyah, the [actual division criterion](../../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) makes the intersection a division ring by reflection of inverses.
For the full affiliated coefficients, (H) is automatic because each expected support lies over \(M_C\subseteq U_C\).
Neither this choice nor the separability argument settles the [cyclic coefficient comparison](../../ledger/Yin_L_A0094_v1.md#abstract-semifir-versus-affiliated-closure).

Finally, the vertex localization assumption gives unique extensions from the vertex group algebras.
On an edge they agree after conjugation on \(\mathbb CC\), hence on \(R_C\) by [JZ19, Proposition 6.1](../literature/JZ19/Yin_U001.md#epic-rank-linearization) for ordinary ring maps.
The presentation thus gives the localization at the vertex matrices, with scalar compatibility included.
In expressing a matrix of \(\Sigma\) by (7) over \(\mathbb CG\), sums and products preserve invertibility of the pivot in \(S\) and \(U_G\).
The border is invertible in \(U_G\) by Schur elimination.
Any map inverting the original group-algebra matrices in \(\Omega\) therefore inverts both pivot and border, hence also the matrix of \(\Sigma\) under its unique extension.
This gives exactly the last universal property.

### Source completeness and scope

I found the source coverage adequate.
I checked the cited primary passages above and the [published SP25](https://doi.org/10.1007/s00039-025-00710-4), Theorem 1.2, §§2.1, 2.4, 2.6–2.7 and Conjecture 7.1, also comparing the [arXiv v2 conventions](../../literature/pdf/SP25--arxiv-v2.pdf#page=10) and the [conjecture](../../literature/pdf/SP25--arxiv-v2.pdf#page=28).
The full-map definition uses an infimum, attained here by (3).
Theorem 1.2 gives the first and composite \(K_0\) surjections, hence the second, under the stated countability, finite-edge, vertex Atiyah and finite least common multiple assumptions.
For one amalgam (5) gives the desired first Tor vanishing over the original complex regular closures when (H) holds.
The conjectured edge localization hypothesis alone has not been shown to imply (H).
The automatic choice of all affiliated coefficients changes the base ring for Tor.

For the other established inputs I used the edition-specific inspections in the bindings below and checked applicability to these matrices and modules.
I accept those inputs at the scopes recorded here, without re-auditing the original proofs or the references [10] and [15] behind FSP26.
This finding establishes no priority claim.
It proves neither [integrality](../../tasks/Yin_T_A0001_v1.md#contract) nor [absence of zero divisors](../../tasks/Yin_T_A0002_v1.md#contract) for arbitrary torsion-free groups and does not decide complete deletion in A0003 under torsion-freeness alone.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Whole finding](#whole-finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Whole finding](#whole-finding) | [Statement](../../claims/Yin_C_A0398_v1.md#statement) | All graph and coefficient choices, (H), (1)–(5), the division case and all applications. |
| [Whole finding](#whole-finding) | [Argument](../../claims/Yin_C_A0398_v1.md#argument) | Whole proof from the cuts through both injections, projective and homological conclusions, division case, applications and comparison. |
| [Whole finding](#whole-finding) | [Regularity](../literature/JZ19/Yin_U001.md#regular-closure-definitions) | Affiliated ranks, positive definite involution, relative inverses and matrix regularity. |
| [Whole finding](#whole-finding) | [Epic regular closure](../literature/JZ19/Yin_U001.md#epic-rank-linearization) | Sylvester ranks and Propositions 4.2 and 6.1 for the equalizer and edge uniqueness. |
| [Whole finding](#whole-finding) | [Subgroup inclusions](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Preservation of supports and ranks and reflection of units by right cosets. |
| [Whole finding](#whole-finding) | [Two-row identity](../../claims/Yin_C_A0007_v13.md#decision-vertex-graph-ranks) | General free projections, spectral cut and (4) at arbitrary expected support. |
| [Whole finding](#whole-finding) | [Graph cuts](../../claims/Yin_C_A0145_v1.md#decision-graph-regularity) | Group cuts, elementary linearization, HNN model and the separate action implication. |
| [Whole finding](#whole-finding) | [HNN amplification](../literature/Ued08/Yin_U001.md#ued08-u001) | Proposition 2.1 at the stated orientation, diagonal expectation and group specialization. |
| [Whole finding](#whole-finding) | [Supports](../../claims/Yin_C_A0158_v2.md#decision-reviewed-exact-subgroup-supports) | Countable group-ring kernel criterion and separable subgroup stabilization with the indicated rings. |
| [Whole finding](#whole-finding) | [Gram elimination](../../claims/Yin_C_A0132_v1.md#argument) | Actual matrix inversion by scalar pivots in a division-closed star subring. |
| [Whole finding](#whole-finding) | [First Tor](../literature/NR01/Yin_U001.md#first-tor-vanishing) | Corollary 3.27 for the identified universal matrix localization. |
| [Whole finding](#whole-finding) | [Semifir permanence](../literature/FSP26/Yin_U001.md#normal-form-and-semifir-chain) | Amalgam and HNN permanence over division rings as used on p. 170, only for the inner-rank argument. |
| [Whole finding](#whole-finding) | [Finite-rank criterion](../../claims/Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Regular-closure membership for every affiliated input and any finite marking. |
