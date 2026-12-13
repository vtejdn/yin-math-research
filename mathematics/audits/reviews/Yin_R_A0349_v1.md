---
author: Yin
---

# Independent review of simultaneous localization at tree stabilizers

## Simultaneous localization

At 2026-12-12T23:48 UTC I completed the independent mathematical inspection for Yin of the [working-tree candidate dated 2026-12-12T23:44](../../claims/Yin_C_A0407_v1.md#decision-simultaneous-localization).
I received the fixed candidate, review scope and human research objective.
I had no part in development or repair and read no drafts, development discussions or proposer defenses.
I reconstructed the argument and reported my initial finding before consulting earlier project review findings.
I then checked the unchanged inputs against the particular findings identified below.

The [argument](../../claims/Yin_C_A0407_v1.md#argument) establishes the entire [statement](../../claims/Yin_C_A0407_v1.md#statement), including both finite tests.
I found no unresolved mathematical dependency.
The size formula detects a failure of integrality and the tests give necessary divisibility conditions on the target.
The proof does not construct targets that exclude all such failures.

### The initial graph ring

I checked [the tree induction](../../claims/Yin_C_A0399_v2.md#extensions-and-actions-on-products-of-trees) with [its independent review](Yin_R_A0341_v2.md#whole-finding).
After subdivision the endpoint actions have finite image and their common kernel fixes an original tuple.
Torsion-freeness makes every new tuple stabilizer trivial.
Fixing a vertex leaves the required action on the other coordinates, down to the trivial group at the empty tuple.
The graph presentation requires absence of inversions and permits infinite quotient graphs and action kernels.
If an element interchanges two factors, conjugation carries the full family for one tree onto that for the other since the factor map is bijective and \(K\) is normal.

I used [C399 v4](../../claims/Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) with [its independent finding](Yin_R_A0341_v4.md#regular-graph-filtrations).
The coordinate induction puts \(K\) and its vertex groups in the hierarchy with denominator one.
All their subgroups have denominator one by restriction.
The actual regular closures are division rings and the incidence support condition holds at every step.
Indeed the vertex rings lie in \(R_K=D\), so the closure of the evaluated graph ring is \(R_K\), the ambient ring for that support condition.

For [C398](../../claims/Yin_C_A0398_v1.md#decision-reviewed-graph-localization) I checked the relevant hypotheses and reused [the whole finding](Yin_R_A0340_v1.md#whole-finding).
The group algebra supplies the letters and the units conjugating the representative vertex rings to all their translates.
Thus the embedded graph ring is \(A\).
In (8) the final regular module splits off on either side.
Tensoring with any module preserves exactness and induces each remaining summand from a vector space over the corresponding division ring, giving a free module even for an infinite basis.
This proves heredity on both sides.
In (4) the vertex generators all map to \([A]\), which maps to \(1\) over \(D\).
Elimination over a division subring preserves the resulting diagonal rank in the affiliated ring and gives the same test for matrix invertibility.
Consequently C398 gives ordinary inner rank over \(A\) and localization from \(A\) to \(D\).

Starting at the trivial group, the last application of C398 gives the group-algebra localization for every vertex group by induction and then for \(K\).
Its intermediate vertex localization is exactly \(\mathbb CK\to A\).
Conjugate vertices impose equivalent inversion conditions by conjugation with group units.
Conjugation by \(G\) transports the vertex localization description to every \(H\in\mathcal H\) and preserves \(S\).

### The two assertions about simultaneous denominators

Every element in the formal localization of \(A\) at \(\Sigma\) has a presentation \(aQ^{-1}b\).
Use identity pivots for coefficients, selectors for inverse entries and the indicated triangular pivot for multiplication, whose inverse has upper right block \(Q_1^{-1}b_1a_2Q_2^{-1}\).
The map to \(S\) is onto since \(\Delta\subseteq\Sigma\) and the entries of these inverses together with \(\mathbb CK\) generate \(S\).
For a zero image, elimination over \(D\) gives the border in (6) rank exactly \(r\), so its inner rank yields an actual factorization through \(r\) coordinates.
In that factorization \(XZ=Q,\ XW=b,\ YZ=a,\ YW=0\).
Stable finiteness of \(S\subseteq D\) turns the right inverse of \(X\) and left inverse of \(Z\) into inverses.
Thus both factors belong to \(\Sigma\), and \(ZQ^{-1}X=I_r\) already in the formal localization.
The element there is \(YW=0\).

For an arbitrary stably finite target inverting \(\Delta\), the map first extends to \(A\).
Apply (6) to differences of expressions using only \(\Delta\) and coefficients.
The triangular pivots remain invertible in this target, so stable finiteness gives \(ZQ^{-1}X=I_r\) there as well.
Hence evaluation is independent of the expression and unique by generation.
This second argument makes no assertion of injectivity for the formal localization at \(\Delta\) alone.

### Projective classes and the extension

I accepted [Neeman and Ranicki, Corollary 3.27](../literature/NR01/Yin_U001.md#first-tor-vanishing) for the universal matrix localizations \(A\to S\) and \(B\to D_G\) used to prove (1).
For \(R\to L\), multiplication identifies \(L\otimes_R Y\) with \(Y\) naturally on left \(L\)-modules.
In a free \(L\)-presentation the kernel inclusion therefore remains injective, and the free middle term has zero first Tor by the corollary and direct sums.
The exact sequence gives \(\operatorname{Tor}_1^R(L,Y)=0\).
Extending a length one projective resolution over \(R\) now proves left heredity, with the opposite argument giving right heredity.

For a finite projective \(Q\) over \(L\), the rectangular presentation factors through a block diagonal sum of the pivots for the individual entries.
The bordered presentation has Schur complement \(aP^{-1}b\) with the stated minus sign in the lower left block.
It gives a finitely presented \(M\) over \(R\) inducing \(Q\).
In \(0\to M'\to Q\to Q/M'\to0\), heredity kills the second Tor of the quotient, so the first Tor of \(M'\) vanishes.
The composite through \(L\otimes_R M'\) is invertible and the first map onto, making both maps invertible.
The sequence for \(N\subseteq M\) now gives \(L\otimes_R N=0\), and injectivity of \(R\to L\) embeds \(\operatorname{Hom}_R(N,R)\) into \(\operatorname{Hom}_R(N,L)=0\).
In the split embedding of the projective \(P\), every coordinate outside the finite support of \(P_1\) therefore vanishes.
Restriction of the retraction exhibits \(P\) as a summand of a finite free module.
The exact induced presentation of \(Q\) gives its class as a difference of induced classes.
This uses no general flatness or cancellation of projectives.
For \(A\to S\) surjectivity and the composite isomorphism to \(K_0(D)\) give the first isomorphism of (1).

The [coset description](../../claims/Yin_C_A0399_v4.md#coset-matrices-and-finite-index) gives independent homogeneous summands over \(D\) and thus over the invariant \(S\).
A conjugated section \(t_f s t_f^{-1}\) is \(S\)-linear by semilinearity on both modules.
Conjugating again permutes these sections since conjugation of an \(S\)-linear map by a unit of \(S\) fixes it, even for a noncentral cocycle.
Division by \(m\) is available, so averaging proves projectivity over \(B\) for any module projective over \(S\).
A free \(B\)-module restricts to a free \(S\)-module, proving heredity by submodules and the involution.
For the localization of \(B\), every inverting map extends on \(\mathbb CK\) to \(D\).
It agrees on \(S\) by inverse generation, intertwines conjugations by uniqueness and preserves the cocycle already in \(K\).
Hence the actual coset multiplication gives exactly the unique extension to \(D_G\).
The inclusion is injective, so the preceding lifting argument applies again.

### The subgroup generated by the sizes

Finite index gives \(d(G)\mid m\), and the torsion-free single-block assertion of C399 v4 applies to \(G\) in the next stage.
The \(d(G)\) isomorphic simple summands of the left regular module share its \(D\)-dimension \(m\) equally.
By (1) their dimension \(m/d(G)\) generates the group of dimensions coming from finite projective \(B\)-modules, since multiplication identifies \(D\otimes_S B\) with \(D_G\) as a \((D,B)\)-bimodule.
For such a projective of restricted rank \(r\), equality in \(K_0(S)\) gives an isomorphism after adding a common finite projective and then a complement to that projective in a finite free module.
Enlarge that free stabilization to any sufficiently large multiple \(ma\) by adding free \(S\)-summands on both sides.
Now adding \(B^a\) to the original module realizes a positive free restricted size \(r+ma\), even if \(r=0\).

On left rows, composing the actions in the order \(t_ft_g\) produces the matrix factor \(c(f,g)^{-1}\alpha_f(X_g)X_f\) after \(c(f,g)\alpha_{fg}(v)\).
Evaluating on the basis rows forces precisely (2), and conversely (2) gives the crossed product action with invertible operators.
These modules are projective by averaging, so every size belongs to the dimension subgroup.
Conversely \(m\) occurs from \(B\) and subtracting \(ma\) from \(r+ma\) recovers each generator \(r\).
This proves (3), including \(m=1\).
At index two the only nontrivial product relation is (4), and a size outside \(2\mathbb Z\) is exactly the obstruction.
The [prime-index result](../../claims/Yin_C_A0036_v1.md#statement) and [its review](Yin_R_A0067_v1.md#whole-argument-finding) use the same order \(\alpha(b)b=h\) for a scalar over \(D\).
No scalar descent to \(S\) follows.

### One finite list for all tests

The identity \(X_gt_f^{-1}=t_f^{-1}\alpha_f(X_g)\) puts \(c(f,g)^{-1}\) immediately before \(c(f,g)\) in (7).
Thus \(V_gV_f=V_{fg}\), valid also for nonabelian \(F\).
A finite integer combination of sizes realizes the positive generator in (3), so this finite list has the required greatest common divisor.
Fix the corresponding solutions, their finite expressions and the initial denominators, including the indicated conjugates in \(\Delta\).

If every finite enlargement admits a failed equation, choose one such test at each enlargement.
In the product modulo eventually zero families, a matrix equality in fixed size holds on a tail since there are finitely many entries.
Each factor is stably finite by [semisimplicity at finite denominator](../../claims/Yin_C_A0399_v4.md#dimension-groups-for-regular-closures), so one-sided inverses reverse on the same tail.
Neither \(k\) nor \(d(Q)\) needs a common bound here.
Each individual matrix in \(\Delta\) has an inverse on its own tail.
The induced map thus extends to \(S\), and conjugating the extension and the source by corresponding representatives gives the same extension by uniqueness.
This yields a map on \(B\) preserving the chosen expressions.
There are finitely many chosen sizes and group pairs, so all unit and multiplication equations hold on a common tail by finite union of the lower bounds under inclusion.
This contradicts failure at every enlargement and gives \(\Delta_0\) independent of all test parameters.

In any qualifying test the evaluated inverses have entries in \(M_k(R_N)\).
Thus \(W_f\) has degree \(f^{-1}\), with inverse \(W_{f^{-1}}\), and its left action on right columns takes grade \(g\) bijectively to grade \(f^{-1}g\).
The average \(e\) fixes exactly the common fixed module and maps onto it by (7).
In the restriction to \(U_N\), let \(J\) insert the identity coordinate, \(\pi\) extract it and \(T=\sum_f W_fJ\).
Then \(\pi T=I_{kn}\), and for a fixed vector the component in grade \(f^{-1}\) comes solely from its identity component under \(W_f\).
Consequently \(T\pi\) is the identity on the fixed module.
The restricted image has dimension \(kn\), as is also seen from \(\pi eT=I_{kn}\) and \(e=T\pi e\).
Coset restriction multiplies the trace of the range projection by \(m\), giving \(\operatorname{rk}_Q(e)=kn/m\) without tracing an unbounded idempotent.
Its support is over \(R_Q\), so this rank belongs to \(d(Q)^{-1}\mathbb Z\).
The same test gives \(m\mid k\,d(Q)n_j\) for every chosen size.
Taking the integer combination gives \(m\mid k\,d(Q)m/d(G)\), precisely (5).

### Tests by group homomorphisms

A homomorphism over \(F\) has the prescribed grading.
An injection on the relevant \(H\) identifies it with a subgroup of \(N\).
The right-coset amplification in [C373 v3](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients), checked with [its review](Yin_R_A0275_v1.md#exact-one-sided-criterion-over-the-actual-subgroup-division-ring), preserves and reflects supports and units at each matrix size.
An ambient inverse of a matrix over \(R_N\) belongs to that ring of matrices by [matrix regularity](../literature/JZ19/Yin_U001.md#regular-closure-definitions), since its relative inverse has full supports.
This gives the claimed sufficient condition.

For fixed \(L\) and each \(A\in\Delta_0\), the sum of absolute coefficients bounds the norm after any homomorphism by the matrix-unit decomposition, even if labels merge.
The chosen powers decrease strongly to the kernel projection by spectral calculus, with convergence of the unnormalized traces by normality.
The original projection vanishes, so some finite power has trace strictly below \(1/L\).
The union of the nonidentity diagonal labels of those powers is finite and contained in the indicated stabilizers.
Avoiding the identity for these labels preserves the trace exactly, regardless of collisions elsewhere.
For the image of \(A\) this bounds nullity strictly below \(1/L\le 1/d(Q)\), forcing zero.
The two support traces agree, giving full supports for the square matrix in \(U_Q\).
Reflection gives invertibility in \(U_N\), and matrix regularity gives the required inverse over \(R_N\).
Applying (5) with \(k=1\) proves the element test, including the empty list.

For each prime dividing \(m\), the stated hypotheses may be applied to \(\Delta_0\) or to \(E_{L_p}\), respectively.
They exclude that prime from \(d(G)\).
Every possible prime divisor occurs among those of \(m\), so different targets and bounds suffice.

### Sources and limits

I found the source coverage adequate for these uses.
I checked the statement and immediate deduction of [Neeman and Ranicki, arXiv v1, p. 25](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/noncomm.pdf#page=25).
The two-sided inversions of square matrices are special cases of their maps of finite projectives.
I used the existing JZ19 source inspection for the affiliated rings, positive definite involution and matrix regularity.
I did not re-audit the underlying analytic or derived-category constructions.

I checked the two-sided hereditary convention and embedding assumption in [Schofield, arXiv v1, pp. 2–4](../../literature/pdf/Sch07--arxiv-v1.pdf#page=2) and the statement and proof of [Lemma 4.1, p. 9](../../literature/pdf/Sch07--arxiv-v1.pdf#page=9).
The source uses right modules, with the opposite-ring formulation giving the left version.
I checked [Bergman and Dicks, (0), p. 293 and Theorem 3.3, p. 314](https://msp.org/pjm/1978/79-2/pjm-v79-n2-p02-s.pdf) at statement depth.
The latter has a semisimple Artinian base, available here as \(\mathbb C\), and (0) states the general right hereditary assertion for two-sided localization.
These attributions concern conclusions verified above in the required case.
[Sánchez-Peralta, journal Proposition 2.15](https://link.springer.com/article/10.1007/s00039-025-00710-4) gives stable induction with a rank faithful on finite projectives and full maps, as checked at statement depth.
It is a comparison only.

For the conditional observation about \(K_0(\mathbb CG)\), I checked [Ope26g, Corollary 1.2(i)](../literature/Ope26g/Yin_U001.md#ope26g-u001) with the [independent support finding](Yin_R_A0308_v1.md#support-theorem) and the [separate self-reviewed consequence](Yin_R_A0308_v1.md#torsion-free-consequences).
Only the identity conjugacy class can contribute for torsion-free \(G\), so the canonical trace equals the rank after augmentation.
The involution interchanges left and right classes, preserving this real trace.
A minimal summand over \(D_G\) has rank \(1/d(G)\), so surjectivity from \(\mathbb CG\) through \(B\) would force \(d(G)=1\).
Surjectivity of \(K_0(\mathbb CG)\to K_0(B)\) remains open here.
This finding establishes neither a priority claim nor completion of the unrestricted [Atiyah question](../../tasks/Yin_T_A0001_v1.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Simultaneous localization](#simultaneous-localization) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Simultaneous localization](#simultaneous-localization) | [Statement](../../claims/Yin_C_A0407_v1.md#statement) | All hypotheses, both localization assertions, (1)–(5), the two-factor case, grading, both finite tests and both prime criteria. |
| [Simultaneous localization](#simultaneous-localization) | [Argument](../../claims/Yin_C_A0407_v1.md#argument) | Whole proof including (6)–(7), the hereditary and lifting arguments, stabilization, finite lists, restricted ranks, spectral bounds and comparisons. |
| [Simultaneous localization](#simultaneous-localization) | [Tree actions](../../claims/Yin_C_A0399_v2.md#decision-reviewed-iterated-graph-filtrations) | Subdivision, graph presentation and induction on coordinates. |
| [Simultaneous localization](#simultaneous-localization) | [Regular closures and denominators](../../claims/Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Incidence supports, hierarchy, finite index, coset representations, simple block and ranks over a regular closure. |
| [Simultaneous localization](#simultaneous-localization) | [Graph localization](../../claims/Yin_C_A0398_v1.md#decision-reviewed-graph-localization) | Inner rank, projective classes, (8) and the final application including the intermediate vertex localization. |
| [Simultaneous localization](#simultaneous-localization) | [First Tor](../literature/NR01/Yin_U001.md#first-tor-vanishing) | Corollary 3.27 for both universal matrix localizations used for projective classes. |
| [Simultaneous localization](#simultaneous-localization) | [Subgroup inclusion](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Preservation and reflection of units for actual affiliated matrices. |
| [Simultaneous localization](#simultaneous-localization) | [Matrix regularity](../literature/JZ19/Yin_U001.md#regular-closure-definitions) | Support ranks and inverse membership over the actual regular closure. |
| [Simultaneous localization](#simultaneous-localization) | [Scalar comparison](../../claims/Yin_C_A0036_v1.md#decision-prime-index-witness) | Orientation and scope at index two over the full division ring. |
| [Simultaneous localization](#simultaneous-localization) | [Schofield](../../literature/pdf/Sch07--arxiv-v1.pdf#page=9) | Lemma 4.1 in the hereditary embedding setting. |
| [Simultaneous localization](#simultaneous-localization) | [Bergman and Dicks](../literature/BD78/readme.md#yin-edition) | Published statements (0) and Theorem 3.3 on preservation of heredity. |
| [Simultaneous localization](#simultaneous-localization) | [Algebraic projective traces](../literature/Ope26g/Yin_U001.md#ope26g-u001) | Torsion-free trace comparison, conditional on further surjectivity. |
