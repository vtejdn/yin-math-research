---
author: Yin
---

# Independent review of integral ranks for graphs with a finite auxiliary quotient and scaling HNN extensions

## Whole finding

At 2026-12-12T18:36 UTC a separate agent reviewed for Yin the [fixed candidate of 2026-12-12T18:31](../../claims/Yin_C_A0377_v7.md#decision-auxiliary-quotient).
The reviewer took no part in development and received the fixed worktree version and the assignment to check the entire proof.
No development dialogue, drafts, author defenses or previous verdict on this candidate were supplied.
I formed my initial findings from the statement, argument, contracts and necessary mathematical inputs before consulting the earlier reviews of those inputs.
I checked the new applications directly, including the finite-rank implication whose earlier [review](Yin_R_A0165_v1.md#group-algebra-criterion) was a self-review.
No repair of the candidate was supplied.

The argument proves (3) and all the stated consequences for the graphs satisfying (1) and the full signed scaling family in (2).
I found no unresolved mathematical gap.
The group classes give partial results for [A0001](../../tasks/Yin_T_A0001_v1.md#contract), [A0002](../../tasks/Yin_T_A0002_v1.md#contract) and [A0003](../../tasks/Yin_T_A0003_v3.md#contract).
None of the universal questions is decided here.

### The two embeddings

Conjugacy in \(Q_l\times F\) gives equal kernels on the two incidences, and the stable images respect the tree relations.
The kernels of the quotient maps on \(P\times F\) are \(\ker q_l\times\{1\}\), a decreasing neighborhood basis.
Thus a vertex label surviving in an incident image at arbitrarily fine levels belongs to that image by (1) and vertex injectivity.
Every reduced based loop has only finitely many inverse-edge exclusions to preserve.
The quotient loop retains its nonempty edge sequence, or a nonidentity label at length zero.
The kernel \(L_l\) misses every conjugate vertex stabilizer and its finite index gives a finite quotient graph, so this particular free group has finite rank.
In the original tree a finite cyclic subgroup preserves the finite hull of a vertex orbit and fixes its center, including the endpoints if the center is an edge.
Vertex torsion-freeness therefore suffices.

Surjectivity of \(\gamma_l\) gives \(K_l=\gamma_l(K)\).
On \(B_l\) the finite coordinate in \(F\) is trivial, so injectivity on the finite vertex group gives injectivity of \(p_l\) there.
The multiplier carrying a coset representative to \(x\) in (6) is unique.
This makes the cocycle trivial on \(B_l\), while cancellation gives (7) in the displayed order also for nonabelian \(I_l\).
Right shifts by \(I_l\) preserve its complement in \(Q_l\).
Consequently the section construction gives agreement on \(A_0\), and the identity coordinate detects \(\gamma_l(k)\) whenever \(\phi(k)=1\).
Tail separation gives the required injectivity on \(K\).

I checked the congruence and free subgroup calculations in v5.
The leading valuation increases by one under the \(p\)-th power since \(jp\ge j+2\) at the chosen depth, including \(j\ge2\) for \(p=2\).
For shear parameter at least three, every nonzero power of the upper shear sends the inside domain into the outside domain, and every nonzero power of the lower shear sends the outside domain into the inside domain.
Reduced words in the conjugates of the second shear retain nonzero intervening powers of the first, giving every required free rank, with the trivial kernel allowed.
The permutation action on \(W^{Q_l}\) factors through \(Q_l\), so the finite quotients of \(E_l\) in the proof have \(p\)-power order irrespective of \(|F|\).
The product charts give analyticity, and projection to \(P\) followed by the coordinate tests excludes torsion.

Finite vertex generation and finite index give a finite marking of \(M\).
Each prefix image is a subgroup of a torsion-free analytic pro-\(p\) group and has separating finite quotients.
The regular actions give soficity, and the finite prefix test for every word gives marked convergence.
JZ19 therefore gives convergence of integer ranks for each fixed complex word matrix.
Inversion on the group basis and transposition of the matrix give the right-multiplication convention without changing coefficients or the sum of identity traces.
This proves integrality for \(M\) and its subgroup \(K\).

### The two distinct rank assertions

The actual normal subgroup \(K\) has index \(d\) and \(D(K)\) is a division ring.
LL18 gives semisimplicity of \(D(\Gamma)\).
Its matrix rings are regular with proper involution, so uniqueness of the relative inverse in the affiliated overring gives the actual support projections, also for rectangular matrices via their Gram matrices.
In particular the range of a concatenated row gives the needed joins.

In the left coset representation every inverse used over \(\Gamma\) stays over \(D(K)\), since a singular matrix over that division ring would have a nonzero kernel column even in the affiliated overring.
Each diagonal coset trace of a range projection equals its identity trace by right translation.
Thus the represented rank is \(d\) times the original rank.
Row and column operations over \(D(K)\) preserve affiliated rank by the product inequality applied in both directions, proving (8).

For (9), \(A/A_0\) injects into \(\Gamma/K\).
Comparing the two first-column decompositions gives exactly the stated coefficients and zeros off these cosets.
Uniqueness for an affiliated difference \(y\) with zero first column follows by left multiplication by the injective bounded transform \((1+yy^*)^{-1/2}\), whose product with \(y\) is bounded and kills the identity vector.
Agreement of the subgroup maps on \(A_0\) extends by normality and spectral calculus to \(U(A_0)\).
Hence the entire matrix has its \(\beta\)-image over \(D(M)\), using \(\alpha\) on the coefficients in \(D(K)\).
One \(M\) works for the chosen vertex and all entries, and \(\beta\) preserves rank.
This establishes integrality without descending the coefficients to \(D(A_0)\) or assuming a joint embedding of \(\Gamma\).

### Edge supports and the induction

The added tree identifies precisely the copies of \(C\).
All new incidences satisfy the same condition, and all copies have the same image in \(F\), so the index in (8) remains \(d\).
There cannot be \(dN+1\) successive strict increases of joins in trace at most \(N\).
Once \(u_j\) dominates \(e_{j+1}\), permutations fixing its first \(j\) copies show it dominates all copies.
The full join can then be taken on two disjoint lists since \(2j\le 2(dN+1)\).
Normal form gives intersection \(C\) even if an incidence is onto.
Fourier restriction places the common join over \(\mathcal N(C)\).
Faithfulness of the expectation on positive compressions makes it the least such projection above \(e\).
For a bounded positive compression \(a\), vanishing of \((1-q)a(1-q)\) is equivalent to \(s(a)\le q\), so the same reasoning applies to \(s(E_C(a))\).
Further enlargements retain these bounded coefficients by subgroup inclusion.

For (11), the bounded graph map preserves the trace dimension of the kernel by polar decomposition.
The full-space kernel projections of \(R_1Q\) and \(R_2Q\) have meet \(e+1-Q\), with full expected support even at \(Q=0\).
The full-support step in C7 v13 uses a spectral cut \(h_t\) of the expectation below \(t\).
Adjoining \(h_t\) to both projections makes the expected meet at least \(t/2\).
For this invertible expectation the shifts in BBL21 vanish by bimodularity, since the two positive complementary projections kill the meet.
The trace identity gives full join, and the original join has trace deficit at most \(\operatorname{tr}(h_t)\), tending to zero.
Subtracting the extra kernel dimension \(\operatorname{tr}(1-Q)\) gives precisely (11).
Centered alternating matrix products reduce entrywise to the same freeness condition.

Linearization enforces the added equation \(y=vx_j\), giving a bounded graph identification at each step and reducing the number of word multiplications.
Across a tree edge, normal form gives freeness over the common subgroup.
The recovered \(Q\) has integer trace by the vertex assertion, and both restricted rows use component algebras with fewer selected edges in the enlarged graph.

For a nontree edge, the HNN relation gives \(\theta(d)=t^{-1}dt\) on \(\mathcal N(C_1)\).
The reduced-word expectations vanish by the two oriented pinch exclusions, extending from group coefficients by separate normality and centering.
Ueda's two matrix factors therefore have the stated diagonal base, and the matrix unit in position \(12\) of the second factor is \(t e_{12}\).
Together with the first factor's units it supplies the stable generator in every corner.
The two positive diagonal compressions yield \(Q_1,Q_2\) by successive enlargements.
The first restricted row uses only \(J_0\) and its permitted vertex coefficients.
For the second, the unitary changes on both sides leave the row over \(\mathbb CC_1\) restricted by \(\operatorname{diag}(Q_1,tQ_2t^{-1})\), all over the first incident vertex in the enlarged graph.
The vertex assertion applies there, including to the conjugated block.
The unnormalized traces add on the two coordinates, and the initial corner has exactly \(n_0\) extra kernel dimensions.
Subtracting \(n_0\) preserves integrality.
Both induction steps strictly reduce the selected edge count wherever induction is invoked, independently of the size of the ambient graph.

### Scaling and the consequences

The congruence vertex is finitely generated by finite-index rewriting from the elementary generators of \(\mathrm{SL}_3(\mathbb Z)\).
The level-three valuation and entry calculations give a torsion-free analytic ambient and the asserted intersection with the one-parameter subgroup.
Equal valuations make \(r/s\) a unit, so conjugation preserves the ambient and \(r\lambda^j=s\lambda^{j+1}\) matches each edge.
The finite image modulo \(3m_j\) has the specified unipotent of order \(m_j\).
After repeating each regular action on a common number of points, the powered cycles have equal lengths \(m_j/|r|=m_{j+1}/|s|\), including negative powers and length one.
Relabeling each new vertex successively preserves all preceding identifications.
At an incidence the analytic coordinate forces a power \(b^k\), and the finite coordinate forces divisibility by the incidence exponent because its absolute value divides \(m_j\).
This gives (1) at both ends.
A zero-edge interval needs no such test.

Endpoint inclusions preserve the intervals, and the shift gives \(u^{-1}b_0^ru=b_{-1}^r=b_0^s\).
Conjugation by successive powers of \(t\) gives the inverse on every vertex.
Each finite matrix over the resulting normal kernel has its exact trace on one interval.
Sch00 applies to the actual normal extension with quotient \(\mathbb Z\) and coefficients \(\mathbb C\), regardless of the interval-dependent finite groups.
For \(r=1,s=2\), the word in L88 remains reduced at all three potential pinches, while in any finite image the order of \(b\) is odd, so \(tbt^{-1}\) is a power of \(b\) and commutes with the image of \(I+3E_{13}\).

Finally LL18 gives the actual division ring and hence the domain assertion.
For C131 v1 I checked the regular-closure tensor equalizer using JZ19 Propositions 6.1 and 4.2.
Generator balancing telescopes through inverses, and simultaneous row and column denominators clear both outer legs along with the same affiliated input.
The negative of the cleared tensor under the finite-rank identification gives \(sP_e b-aP_e t\).
Conversely outer division after balancing recovers the tensor equality.
Every division-ring element has kernel projection zero or the identity, so regular and division closures coincide here.
The conclusion is existential in the bounded fractions for each affiliated element and each finite generating marking.

### Source verification and limits

I checked the following primary passages against the recorded applications.

* DW13 arXiv v3, pp. 23–26 and 31, supplies the path and tree presentations, reduced words, stabilizers and free actions.
  The attribution of the section construction and ping-pong method is retained at the [v4](Yin_R_A0304_v4.md#finite-graph-finding) and [v5](Yin_R_A0304_v5.md#general-prime-finding) inspection scopes.
* JZ19, journal pp. 467–468, 470, 476–480 and 491–492, supplies the rank conventions, Corollaries 1.2(4) and 1.4 and the regular-ring inputs.
  The recorded constant-function qualifications and [distinct-parameter cutoff argument](../../claims/Yin_C_A0002_v1.md#argument) address the cited source objections at their stated scopes.
  LL18 arXiv v3, Theorem 2.3(3), p. 10, and journal Lemmas 2.8–2.9, pp. 45–46, apply to the actual affiliated rings.
  The algebraic kernel of a bounded matrix over the von Neumann algebra is the module cut out by its Hilbert kernel projection, giving the same trace.
* BBL21 arXiv v2, Theorems 3.2 and 3.5(vii), pp. 6–8, allow a general unital von Neumann base with trace-preserving expectation.
  In the rendered p. 8 trace calculation the outer exponents are \(1/2\) and \(-1/2\), so cyclicity applies.
  The second display of Remark 3.3 on p. 7 prints \(X_2-\beta_2\) in the second kernel.
  This slip is immaterial to the use here.
  Theorem 3.2(iv) with \(X_j-b_j\) and Remark 3.4 give \(\tau(p_j)=\tau(\beta_j E(p))\), whose sum is \(1+\tau(p)\) by Theorem 3.2(v).
* Ueda gives the reduced matrix model with the two subgroup expectations in Ued08 arXiv v4, §§1.1 and 2.1, pp. 2–4.
  Sch00 corrected arXiv v4, Corollary 3.2, p. 8, meets the normality restriction in the appended errata.
  [Sánchez-Peralta, Theorems 1.1 and 1.2](https://link.springer.com/article/10.1007/s00039-025-00710-4) require finite edge groups and are comparison only.

These checks support the source identifications and applicability needed here.
I accept the established external theorems at those scopes, without a new full audit of their proofs or foundations.
The review establishes no priority, universal localization or general finite-index ascent.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Whole finding](#whole-finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Whole finding](#whole-finding) | [Statement](../../claims/Yin_C_A0377_v7.md#statement) | Both classes, all primes and allowed exponents, unnormalized complex matrix ranks, domain, unrestricted criterion and scaling comparison. |
| [Whole finding](#whole-finding) | [Argument](../../claims/Yin_C_A0377_v7.md#argument) | Entire proof through (12), both induction steps, simultaneous coefficients, all source applications, signs, normalizations and limits. |
| [Whole finding](#whole-finding) | [Finite graph construction](../../claims/Yin_C_A0377_v5.md#decision-reviewed-general-prime-finite-graphs) | Quotient graphs, reduced loops, free kernels, congruence and free embeddings, permutation action and analytic targets. |
| [Whole finding](#whole-finding) | [Graph interfaces](../../claims/Yin_C_A0377_v4.md#argument) | Normal form, tree action, section convention and regular ranks. |
| [Whole finding](#whole-finding) | [JZ19](../literature/JZ19/Yin_U001.md#jz19-u001) | Discrete analytic subgroups, marked convergence, matrix regularity, relative inverses and the tensor equalizer. |
| [Whole finding](#whole-finding) | [Subgroup inclusions](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Affiliated embeddings, ranks, supports and division-closure inclusion. |
| [Whole finding](#whole-finding) | [Division-ring criterion](../../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) | LL18 Theorem 2.3(3) with complex coefficients for torsion-free groups. |
| [Whole finding](#whole-finding) | [Finite-index closure](../literature/LL18/Yin_U001.md#finite-index-closure) | Semisimple Artinian conclusion of Lemma 2.9 for the normal kernel. |
| [Whole finding](#whole-finding) | [Coset matrices](../../claims/Yin_C_A0382_v2.md#finite-index-descent-does-not-require-normality) | Actual left coset representation and matrix inverse closure over the subgroup division ring. |
| [Whole finding](#whole-finding) | [Coset components](../../claims/Yin_C_A0382_v8.md#coset-components-of-affiliated-operators) | First-column recovery and restriction to a subgroup. |
| [Whole finding](#whole-finding) | [Joins of copies](../../claims/Yin_C_A0148_v1.md#finitely-many-copies-recover-the-expected-support) | Comparison of the join and least-support arguments only. |
| [Whole finding](#whole-finding) | [Two-row formula](../../claims/Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) | Common kernel, amplified freeness, rank subtraction and graph trace. |
| [Whole finding](#whole-finding) | [Free projections](../../claims/Yin_C_A0007_v13.md#free-vertex-projections-with-a-common-kernel-of-full-expected-support) | Invertible expected meet and approximation at full support. |
| [Whole finding](#whole-finding) | [BBL21](../literature/BBL21/Yin_U001.md#general-base-algebra-and-the-a0001-strategy-interface) | General base, strict positivity, meet and trace identity. |
| [Whole finding](#whole-finding) | [HNN matrix construction](../../claims/Yin_C_A0145_v1.md#amalgams-and-the-hnn-matrix-construction) | Stable-letter orientation, both factors and diagonal expectation. |
| [Whole finding](#whole-finding) | [Linearization](../../claims/Yin_C_A0145_v1.md#arbitrary-matrices-and-completion-of-the-induction) | Product splitting and bounded kernel identification on ordinary and block coordinates. |
| [Whole finding](#whole-finding) | [Ueda's model](../literature/Ued08/Yin_U001.md#ued08-u001) | Proposition 2.1 for the reduced tracial group HNN extension. |
| [Whole finding](#whole-finding) | [Congruence example](../../claims/Yin_C_A0377_v1.md#decision-reviewed-analytic-doubles) | Generation of the level-three vertex and its primitive cyclic intersection. |
| [Whole finding](#whole-finding) | [Ambient congruence group](../../ledger/Yin_L_A0001_v2.md#the-containing-pro-three-group) | Size-three analytic, pro-three and torsion calculations. |
| [Whole finding](#whole-finding) | [Line kernel](../../claims/Yin_C_A0377_v6.md#the-kernel-is-this-line-group-with-the-stated-orientation) | Shift orientation and inverse maps only. |
| [Whole finding](#whole-finding) | [Cyclic permanence](../literature/Sch00/Yin_U001.md#normal-torsion-free-elementary-amenable-extensions) | Corrected Corollary 3.2 for the actual normal line kernel. |
| [Whole finding](#whole-finding) | [Scaling word](../../ledger/Yin_L_A0088_v1.md#every-finite-image-kills-the-same-word) | Nontriviality and all finite images for the indicated pair of powers. |
| [Whole finding](#whole-finding) | [Unrestricted equation](../../claims/Yin_C_A0131_v1.md#which-rationality-is-detected) | Equalizer, finite-rank witnesses and both directions under the kernel-projection condition. |
| [Whole finding](#whole-finding) | [Tensor calculations](../../claims/Yin_C_F0068_v1.md#argument) | Simultaneous outer denominators and finite-rank identification alone. |
