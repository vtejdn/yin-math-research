---
author: Yin
---

# Independent review of the first moment criterion and the two tree tests

## Tree tests

At 2026-12-12T23:09 UTC I independently reviewed for Yin the entire [worktree candidate dated 2026-12-12T23:07 UTC](../../claims/Yin_C_A0402_v1.md#decision-tree-tests).
I had no role in developing the argument.
I received the fixed claim, the assignment and the research objective without drafts, development dialogue, defenses or prior verdicts on this proof.
I reconstructed the implications and reported initial findings before consulting the earlier reviews of the inputs.
The complete statement follows with the stated coefficient rings and quantifiers.
I found no unresolved mathematical premise or source issue affecting this conclusion.

### Necessity on every central summand

For \(b\in U\) let \(e=b^{[-1]}b\) and \(f=bb^{[-1]}\).
The equations for the inverse gate give \(y\in b^*U=eU\) and \(f(by-x)=0\), hence \(by=fx\) and \(y=b^{[-1]}x\).
Conversely this value satisfies both equations, including when \(b=0\).
The relative inverse commutes with taking adjoints, so simultaneous recursion for each gate and its adjoint gives (4) over the original Laurent ring.
Each of the finitely many entries uses a finite expression.
This uses only the algebraic part of the [graph construction](../../claims/Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems), independently of any group presentation.

For the bounded matrix \(D\) the identity \(\pi=I-D^{[-1]}D\) gives the affiliated kernel \(\pi U^s\).
Surjectivity of \(J\pi\) on affiliated columns forces the Hilbert range to be dense, since its orthogonal complement projection annihilates the entire affiliated image.
The bounded row selecting \(y-Fx\) vanishes on \(\pi\).
Polar decomposition therefore yields (5) with the full kernel \(K^0\) of the input map subtracted, even when auxiliary solutions are nonunique or some Hilbert inputs have no Hilbert lift.

The \(l\) diagonal blocks of a projection \(P\) compressed to any \(l\) heights are all its zeroth Fourier coefficient.
The resulting positive contraction fixes every vector in \(\operatorname{ran}P\) supported on those heights.
It thus dominates the projection onto the subspace of such vectors.
For \(D\) restricted to \(N\) input heights the closed image uses at most \(N+w\) heights and lies in the global closed image.
Its trace is at most \((N+w)\rho\), whereas the part of \(K^0\) in the window has trace at most \(N\dim_{\widetilde M}K^0\).
Subtracting both bounds from \(Ns\) gives (6) by (5) and polar decomposition on the window.

For fixed input and output heights \(\ell,n\), the block of \(F\) is \(b_{n-\ell}\), first on vectors from \(M^k\) by trace \(L^2\) convergence and then by boundedness.
Only finitely many \(\ell\) occur at any \(n\) for a window input.
At each exterior \(n\) the terms lie in mutually orthogonal final spaces, so each term vanishes.
For fixed \(\ell\) the forbidden initial spaces \(P_i L^2(M)^k\) are mutually orthogonal, of total dimension given by their trace sum.
They exclude \(\min(N,|i|)\) heights per \(i\), including zero exclusions for \(i=0\).
These conditions persist on the closed image of the input map.
On a nonzero central summand the same graph works by projecting all coordinates, with identical width and normalized rank at most \(s\).
Monotone convergence gives \(h=ws\) uniformly, also for \(w=0\), and the zero summand is automatic.
This checks the extensions of the [interval estimate](Yin_R_A0167_v1.md#cyclic-windows) and [orthogonal range argument](Yin_R_A0337_v1.md#powers) directly.

### Realization over the division closure

Round \(h\) up to a positive integer.
Subtracting the traces of all previously placed copies from (1) gives \(\tau_k(eP_i)\le\tau_h(eQ)\) for the next copy on every central summand \(e\), where \(Q\) is the unused projection.
I checked the statement and proof of [Anantharaman and Popa, Theorem 2.4.8](../../literature/pdf/AP18.pdf#page=44) with Lemmas 2.4.6–2.4.7 on printed pp. 37–38 of the [338-page draft](../literature/AP18/readme.md#yin-edition).
I accept this comparison for the two corners of \(M_{h+k}(M)\).
The central projections are exactly \(I_{h+k}\otimes e\) for central projections \(e\) of \(M\).
Where the comparison embeds \(Q\) into \(P_i\), the trace inequality and faithfulness force equality with the matched subprojection of \(P_i\).
Reversing that partial isometry on this summand allows placement on the whole algebra.
Countable recursion suffices.

In \(B,T,C\) each coefficient sum has orthogonal initial spaces and orthogonal final spaces.
For \(C\) the latter are the closures of the ranges of \(b_i\), and each \(\|b_i\|\le\|F\|\) by block compression.
The sums converge strongly by the square norm estimate on each vector, giving bounded coefficients with only the indicated Laurent powers.
Each finite chain, tensored with the height space, reduces \(T\), and on the unused space \(T=0\).
Thus \(I-T\) is injective even with unbounded chain lengths.
For an injective bounded square matrix \(L\) all initial column Gram matrices are injective and hence affiliated units by finiteness.
Consecutive block eliminations give scalar Schur pivots invertible in the affiliated algebra, so scalar inverse closure recovers \((L^*L)^{-1}L^*\).
This checks the [Gram argument](../../claims/Yin_C_A0131_v2.md#linear-pencils-for-scalar-rational-operations) for the Laurent ring and both group coefficient rings.

On \(P_i\) with \(i\ne0\), multiplication by \(I-T\) cancels successive terms in the finite chain sum, leaving \(z^{\epsilon_i}V_{i1}\).
The last copy gives \(z^i b_i P_i=z^i b_i\), also for negative \(i\) and chains of length one.
All other Fourier coefficients vanish on this input.
On the remaining projection only \(b_0\) survives.
The kernel projection of the affiliated difference in (7) dominates these projections, whose join is one.
This avoids any boundedness requirement on the inverse or any lower bound on the nonzero multipliers.
Agreement of ordinary and relative inverses on units gives \(3\Rightarrow1\).

### Returns and the two offspring laws

In the summand \(x^{-1}\ell^2(B_d)\), left multiplication by \(s^{-1}\) changes the index to \(xs\), while the conjugated lamp is read at \(x\).
For a negative direction the positive representative of the unoriented edge starts at \(xs\), giving the same bit from both ends.
For \(d=3\) the local rotation is read after the move.
Distinct lamp factors give the product trace even for nonabelian \(H\).
The abelian algebra generated by the projections thus acts by multiplication with the Bernoulli law and the coset moves preserve multiplicities.
The resulting permutations \(RJ\) give unitaries.

Splitting vertices cannot produce a cycle or a simple path between different copies of one original vertex, since either would project to a closed trail of distinct edges in the tree.
Every transposed pair used in a finite orbit must be traversed in both directions across its cut.
The orbit is therefore closed under \(J\), including its fixed points, and under \(R\).
It exhausts its component, so an infinite component has no finite orbit.
Returning to the identical label in the identity coset at time \(n>0\) is exactly the event \(L\mid n\) with \(L\) finite.
This coset compression realizes the subgroup expectation, leaving the independent \(z\) coordinate intact.
The resolvent series converges in norm, and on each finite event the returning powers form a geometric series with ratio \((rz)^L\).
Their sums are uniformly bounded by \((1-r)^{-1}\), giving strong convergence over disjoint events in (8), with \(X_d=1\) on the infinite event and \(\|V_d\|\le r<1\).
Each closure consequently contains either both \(X_d,V_d\) or neither.
Nontrivial free coordinates have infinitely many conjugates by reduced word length, and nonempty finite lamp supports have infinitely many translates.
Square summability of central coefficients proves factoriality, reducing (1) to (9).

For edge lamps each finite cluster contributes four labels per vertex, including closed directions.
The root has four potential children and each subsequent vertex has three, giving mean \(4\theta(3\theta)^{n-1}\) in generation \(n\ge1\).
Below \(1/3\) the sum is finite, including \(\theta=0\).
At \(1/3\) the smallest fixed point of the branch generating function is one by strict convexity, so the cluster is finite almost surely with infinite mean size.
Above \(1/3\) and below one, the smaller root \(q\) is positive and \(f'(q)<1\).
Conditioning each present branch on extinction replaces its generating function by \(f(qs)/q\), giving mean total size \(1/(1-f'(q))\).
Conditioning on the set of immediate children and the event that the root cluster is finite gives at most four independent branches with this conditional law.
At \(\theta=1\) only the infinite event occurs.

For vertex lamps the three disjoint single successes have equal probability \(t=\theta(1-\theta)^2\).
Whatever the arriving direction, the counts of children \(0,3,1\) have probabilities \(2t,t,1-3t\).
Exploration reads previously unseen vertices, so conditioning on the explored part preserves this law and independence on different branches.
The root has one extra child in each case.
For \(0<\theta<1\), \(f(s)-s=t(1-s)^2(s+2)>0\) on \([0,1)\) gives extinction, while \(f'(1)=1\) keeps the mean at two in each positive generation.
The orbit length equals twice the number of edges in this almost surely finite component and therefore has infinite expectation.
At both endpoints all local cycles have length two, giving infinite paths and \(X_3=1\).

### Group and coefficient quantifiers

The two free generators and the finitely many generators in the identity lamp generate the wreath product.
Projection onto the quotient and torsion-freeness of the base preserve torsion-freeness through both extensions when assumed.
The right-coset copies preserve supports and inverses, including relative inverses by uniqueness.
The pre-expectation matrix uses only the permitted ring operations and rational constants, and the Gram argument applies since \(r<1\).

For a fixed \(H\), projecting the group-ring system for \(y=px\) to \(y\) has affiliated image \(pU_H\), where \(U_H=L^0(\mathcal N(H))\).
Its Hilbert image has support \(p\) by the same relative inverse calculation.
The difference of the two nullities is therefore exactly \(\tau_H(p)\) with unnormalized matrix traces.
Integrality forces \(p\in\{0,1\}\) by faithfulness.
Conversely, if these are the only projections, both supports of each nonzero regular-closure element are one.
Elimination over the resulting division ring preserves affiliated rank, also for rectangular matrices by padding, and gives integral nullity.
Thus the fixed-group test uses all regular-closure projections and \(X_3\) alone.

For a universal failure, restriction to the subgroup generated by the matrix supports preserves nullity by right-coset replication.
I checked the hypotheses and projection conclusion of [the range theorem](../../claims/Yin_C_A0248_v2.md#statement) and reused its [independent proof review](Yin_R_A0201_v2.md#all-real-nullities) for the unchanged construction.
Part 2 in the unrestricted class applies to \(\{1/3\}\), allowing a different finitely generated torsion-free group.
It supplies an orthogonal projection in \(D_{\mathbb Q}(H)\), so the same input makes both tests fail.
Under integrality the only inputs in \(R_{\mathbb C}(H)\), hence also in \(D_{\mathbb Q}(H)\), are \(0,1\).
Both give \(X_3=1\), while \(X_2=(1-(rz)^4)^{-1}\) for \(p=0\) and \(X_2=1\) for \(p=1\).
These belong to \(D_{\mathbb Q}(G_d)\).
In every failure case the inclusion \(R_{\mathbb C}(G_d)\subseteq\mathscr R(\mathcal N(W_d))\) excludes even complex regular-closure membership.
This proves the stated replacements of the target ring without assuming rationality of the expectation in other cases.

I checked the [finite-rank argument](../../claims/Yin_C_A0131_v1.md#argument) and the [later independent coverage](Yin_R_A0172_v2.md#whole-finding) of its equivalence, distinct from its original self-review.
In particular a solution gives the balanced tensor equality by representing each finite-rank operator in two \(L^2\) factors and cancelling the two outer affiliated units for the same \(u\).
The [dominion argument](../literature/JZ19/Yin_U001.md#epic-rank-linearization) then puts \(u\) in the regular closure.
Hence the excluded expectations have no such solution.
They cannot witness failure of deletion in [A0003](../../tasks/Yin_T_A0003_v3.md#contract).
The equivalences leave [A0001](../../tasks/Yin_T_A0001_v1.md#contract) undecided and give no finitely supported zero-divisor pair for [A0002](../../tasks/Yin_T_A0002_v1.md#contract).

### Examples and source coverage

For \(C_3\) the two distinct rows in each column give \((4/3+1)/8=7/24\) in the stated matrix norm.
The absolutely convergent geometric series remains summable after coefficient restriction.
For \(\mathbb Z\), nonzero Laurent polynomials are units among measurable functions, so the rational function field is already the regular closure and contains no nontrivial arc projection.
Any prescribed finite path cluster has positive probability for \(0<\theta<1\) by fixing its edges and its finite boundary.
Thus the lamp algebra has central events of arbitrarily large finite lengths, and testing (1) there forces \(h\ge l\) for each such length.
This distinction between the lamp and wreath product algebras persists away from criticality.

I checked [Lehner, Neuhauser and Woess, arXiv v2, Section 3.B](../../literature/pdf/LNW08/arxiv-v2.html#S3.SS2) from (3.3) to Corollary 3.5 and [Section 4.A](../../literature/pdf/LNW08/arxiv-v2.html#S4.SS1) for the edge model and Fourier arc.
The [coset model](../../ledger/Yin_L_A0078_v1.md#the-lamp-and-its-finite-paths) and [arc example](../../claims/Yin_C_A0005_v2.md#torsion-free-realization-in-the-von-neumann-algebra) agree at those interfaces.
I checked [Chapuy, arXiv v1, Definition 1 and pp. 3–4](../../literature/pdf/Cha11--arxiv-v1.pdf#page=3) for the fixed-point-free convention \(JR\), conjugate to \(RJ\), and [Grimmett, Holroyd and Kozma, arXiv v2, pp. 11–12](../../literature/pdf/GHK14--arxiv-v2.pdf#page=11) for the extinction calculation through (5.2) with three possible children.
These comparisons support attribution, with the orbit and probability arguments verified above.
I accepted the recorded MSY23 and JZ19 foundations at the bound statements and checked their applicability without re-auditing those original papers.
I found the source coverage adequate for the stated uses and make no priority finding.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Tree tests](#tree-tests) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Tree tests](#tree-tests) | [Statement](../../claims/Yin_C_A0402_v1.md#statement) | All three equivalent conditions, both tree laws, group and coefficient quantifiers, examples and the finite-rank limitation. |
| [Tree tests](#tree-tests) | [Argument](../../claims/Yin_C_A0402_v1.md#argument) | Whole argument (4)–(9), including central summands, unbounded inverses, all probability regimes, arithmetic consequences and source comparisons. |
| [Tree tests](#tree-tests) | [Division closure](../literature/MSY23/Yin_U003.md#definitions-47-and-410-two-closures-in-one-ambient-algebra) | Inversion of actual units in the chosen affiliated algebra. |
| [Tree tests](#tree-tests) | [Affiliated rank](../literature/MSY23/Yin_U004.md#msy23-u004) | Polar supports, unnormalized trace, square invertibility and rank invariance. |
| [Tree tests](#tree-tests) | [Relative inverses](../literature/JZ19/Yin_U001.md#regular-closure-definitions) | Generation of the regular closure and compatibility with adjoints. |
| [Tree tests](#tree-tests) | [Auxiliary equations](../../claims/Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems) | Right-module graph and Hilbert support for the two coefficient rings. |
| [Tree tests](#tree-tests) | [Interval compression](../../claims/Yin_C_A0136_v1.md#interval-overlap-and-the-trace-estimate) | Compressed trace bounds for the restricted image and auxiliary kernel. |
| [Tree tests](#tree-tests) | [Orthogonal coefficients](../../claims/Yin_C_A0395_v1.md#scalar-multipliers-and-finite-windows) | Excluded heights with arbitrary rectangular coefficients and incomplete support sums. |
| [Tree tests](#tree-tests) | [Projection comparison](../../literature/pdf/AP18.pdf#page=44) | Theorem 2.4.8 for two projections in different corners with all central cuts. |
| [Tree tests](#tree-tests) | [Gram elimination](../../claims/Yin_C_A0131_v2.md#linear-pencils-for-scalar-rational-operations) | Bounded square input, affiliated pivots and inverse entries in the scalar closures. |
| [Tree tests](#tree-tests) | [Subgroup inclusion](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Preservation of trace, supports and inverse operations on passage to the larger groups. |
| [Tree tests](#tree-tests) | [Range theorem](../../claims/Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) | Part 2 with the singleton one third under universal failure, allowing a change of group. |
| [Tree tests](#tree-tests) | [Finite-rank criterion](../../claims/Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Regular-closure membership for the unrestricted equation with all witnesses for one element. |
