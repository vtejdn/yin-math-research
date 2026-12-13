---
author: Yin
---

# Independent review of filtrations in crossed products and the measurable cocycle test

## Crossed product filtrations

At 2026-12-13T02:02 UTC I independently reviewed for Yin the [working-tree candidate dated 2026-12-13T01:55](../../claims/Yin_C_A0421_v1.md#decision-crossed-product-filtrations).
I received the fixed work, the research objective and the review assignment in a separate context.
I took no part in development or repair and read no drafts, development discussions or proposer defenses.
I reconstructed the argument and checked its mathematical inputs before consulting prior project review findings.
After reporting my first findings I compared the unchanged inputs with the earlier reviews cited below.

The [argument](../../claims/Yin_C_A0421_v1.md#argument) establishes the entire [statement](../../claims/Yin_C_A0421_v1.md#statement).
This includes both directions of both comparisons for arbitrary discrete groups subject to the quotient hypothesis, and the subgroup test with countable target and the stated incidence conditions.
I found no unresolved mathematical dependency.

### Affiliated coefficients and the projection comparison

I checked the [regularity conventions](../literature/JZ19/Yin_U001.md#regular-closure-definitions) and the [operations in C417](../../claims/Yin_C_A0417_v1.md#operations-and-limits) with [R359](Yin_R_A0359_v1.md#rank-filtrations).
In a finite tracial algebra the reciprocal on the nonzero spectrum in the polar decomposition gives the relative inverse.
Positive definiteness passes to the regular subrings and gives regularity in every matrix size, with a rectangle placed in an off-diagonal block.
Inclusions preserve kernels by spectral calculus.
For a column \(X\) of coefficients the bounded denominator \(d=(1+X^*X)^{-1}\) is an affiliated unit, and \(Xd\) is bounded by the singular-value function \(r/(1+r^2)\).
For \(X\) over \(B\), regularity puts \(d\) and every entry of \(Xd\) in \(B\cap A\).
Clearing a common denominator of two fractions and clearing \(s^{-1}b\) for a bounded denominator \(s\) and numerator \(b\) show that the inclusion preserves sums and products.
The left version clears a finite list of affiliated coefficients by a common unit, so uniqueness of the bounded Fourier coefficients proves uniqueness of the original coefficients.
In particular finite systems may use \(B\cap A\) as coefficients without losing any affiliated generator.

Each term of C417 (8) has rank at most the rank of the difference by the product bound and invariance under adjoint.
This proves continuity of relative inversion and of supports, hence rank approximation of projections and continuity of finite meets and joins.
For the net of finite joins, the rank distance to its supremum is the trace difference.
Normality and rank closedness therefore give arbitrary joins, and complements give meets.

For (6) the loss from the optimal value is subadditive under joins by modularity of dimension and supermodularity of the intersection term.
Tail joins of trials with summable losses attain the optimum in the decreasing limit, and the join of all optimizers attains it too.
At \(s<t\), testing the join at \(s\) and the meet at \(t\) forces every optimizer at \(t\) below every optimizer at \(s\).
The disjoint intervals between the extremal traces leave at most countably many ties for each input.
The upper and lower sums of the decreasing trace give the change of optimal value.
Restricting to the interval below \(W\) places its optimizer below the original one by the same join and meet comparison, giving the second part of (6).
Conversely, splitting that integral at \(s\) bounds it by \(s\operatorname{tr}W\) plus the smaller optimal value at \(s\).
Inclusion gives the reverse comparison and uniqueness off the ties gives equality of the filtrations.
This works for each \(p\) separately, with bounded convergence for rank approximation of \(W\).

Faithfulness makes \(p=s(\mathbb E_{A_0}(W))\) the least projection over \(A_0\) dominating \(W\).
Equation (6) forces \(W\le p_t^0\) almost everywhere and then \(p=p_t^0\) there by the trace integral.
For a graph projection the first column \((d,zd)^{\mathsf T}\), now with \(d=(1+z^*z)^{-1}\), recovers \(z\) in \(B_0\).
If \(Xy=0\) represents a tensor in the multiplication kernel, \(X\operatorname{lp}(y)=0\) follows by multiplying by \(y^\dagger\).
The complement of the expected support of \(\operatorname{rp}(X)\) thus fixes \(y\) and is killed by \(X\).
Balancing through it proves the algebraic injection in (7).

### Free copies and graph cuts

I checked [C7 v13](../../claims/Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) with [R20 v13](Yin_R_A0020_v13.md#whole-finding) and the [trace calculation for BBL21](../literature/BBL21/Yin_U001.md#trace-calculation-in-the-preprint).
The free projection argument applies to a general von Neumann base and entrywise amplification.
For an invertible expected meet, the shifted kernel projections contain the meet, so bimodularity forces both shifts to vanish for the positive complements at zero.
The trace identity uses a normalized state before restoring the original scale.
With mere full support, adjoining the spectral cut below \(\epsilon\) to both projections gives expected meet at least \(\epsilon I/2\), and the trace of the cut bounds the join defect and tends to zero.
For a joint kernel \(P\), restricting the rows by \(Q=s(\mathbb E(P))\) gives the full-space joint kernel \(P+I-Q\) with full expected support, including \(Q=0\).
This gives attainment at \(Q\), while subadditivity of the two restricted ranks bounds every trial.

In (8) a finite permutation carries a centered reduced word to one using disjoint copies if it moves the entire list off itself.
The two spans are orthogonal by amalgamated freeness.
Approximation therefore puts each fixed entry of the largest optimizer in \(L^2(A_0)\), and boundedness puts it in \(A_0\).
For (9) the two ranks at a base trial \(V\) for the rows \(I-P_i\) both equal \(\operatorname{tr}V-\operatorname{tr}(P\wedge V)\).
Their maximizing support minimizes \(\operatorname{rk}(P-V)\), since the kernel of \(P-V\) is the orthogonal sum of the common range and the common kernel.
For a base projection \(p\) the triangle inequality gives \(\operatorname{rk}(p-Q)\le 2\operatorname{rk}(p-P)\).
The support assertion on the meets of the finite translates therefore suffices by approximation and graph projections.

I checked the [tree presentations](../../claims/Yin_C_A0399_v3.md#classes-and-tree-actions) with [R341 v3](Yin_R_A0341_v3.md#whole-finding) and the [two cuts](../../claims/Yin_C_A0399_v4.md#cutting-a-graph) with [R341 v4](Yin_R_A0341_v4.md#regular-graph-filtrations).
In a tree cut grouping a free family preserves freeness over its base.
For the crossed products, moving coefficients to the left preserves the group word.
A centered finite sum at a tree edge has no term in the edge group.
In the HNN model the centered second factor is off diagonal.
Between opposite letters in \(v x v^{-1}\) the centered diagonal monomial \(x\) lies outside \(C_2\), and in \(v^{-1}xv\) it stays outside \(C_1\) even after the adjacent \(C_1\)-multipliers.
Thus no pinch occurs.
Normal form and separate normality give freeness over the diagonal, including coincident incidences.

The split variables and common output are determined uniquely in the affiliated modules.
The first kernel projection uses the equation attaching the original coordinates, with the restriction \(p\) in the trial, so the projection is over the first regular ring.
Left multiplication by \((I+LL^*)^{-1}\) bounds a row without changing its kernel on any trial.
Thus the two-row maximum applies.
In the loop case the unused input is zero and both corner traces are added.
Conjugating back sends the edge trial to \(q_1\oplus u_v q_2u_v^*\).
The incidence hypotheses and invariance of the largest optimizer under block signs give the same filtered trial on both sides almost everywhere.
Integrating the two positive terms by (6) and the negative trace exactly proves the inequality for \(h_X\).
The finite systems of C399 v4 (8) apply since \(y=x^*z\) imposes initial support and \(x^*(xy-v)=0\) determines the image on the final support.
The auxiliary kernel is unchanged by the input restriction, so subtracting its dimension on both sides gives the criterion for every regular projection.
Transitivity permits subsequent attachments and finite connecting paths suffice for each regular expression.
Only then is rank approximation needed.

For the second assertion of (10) I checked [C398](../../claims/Yin_C_A0398_v1.md#factoring-a-matrix-across-a-cut) with [R340](Yin_R_A0340_v1.md#whole-finding).
The first assertion and (7) supply the support hypothesis in the terminal algebra before the factorization induction.
For a corner selector \(H_i\) and the kernel projection \(P\), the positive compression \(H_i P H_i^*\) has support \(\operatorname{lp}(H_iP)\).
The compression and this projection have the same kernel, so faithfulness gives identical supports after expectation onto the incident algebra.
The projection is over \(R'\) by matrix regularity, so (7) lifts the expected support in each diagonal corner to the corresponding edge ring.
The edge relations identify the lifts in the abstract graph.
Factoring the two restricted rows and adding the common input component \(I-Q\) gives the stack, with trace equal to its actual rank plus the identity stabilizations by the two-row formula.
The conjugated edge rectangle factors through the unconjugated range support, absorbing the unitaries into the maps.
Undoing the elementary operations and dropping the zero padding preserves the projection and the trace count.

Every localized matrix is a Schur complement by diagonal and upper triangular pivots.
For a vanishing complement write \(X_2Y_2=D\oplus I_k\) for the stabilized pivot with intermediate projection \(P\).
The evaluated rank of this product is \(\operatorname{tr}P\), forcing \(\operatorname{lp}(Y_2)=P\) after evaluation.
Thus \(Y_2Y_2^*+I-P\) is inverted, and \(Y_2^*(Y_2Y_2^*+I-P)^{-1}P\) is an algebraic right inverse onto \(P\).
It follows that \(Y_2(X_2Y_2)^{-1}X_2=P\), so the complement vanishes in the localization.
An invertible complement has invertible border, giving matrix inverse closure of the image.
For a general complement \(Z\), the stabilized factorization \(Z\oplus I_b=XY\) gives \(\operatorname{rk}(XY)=\operatorname{rk}Y=\operatorname{tr}P\).
The formula in C421 for the initial projection of \(Y\) therefore recovers \(\operatorname{rp}(Z)\) in the image and inversion on that support recovers \(Z^\dagger\).
Conversely matrix regularity puts all evaluated inverses over \(R'\).
No injectivity of the abstract ring before localization enters this argument.

### The two systems and amenable actions

For the folded amalgam the preceding tree calculation gives freeness over \(A[H]\).
For the second system the scalar free product representation groups the words according to their leading factor and remaining tail.
Reduced words give the tracial state on finite subfamilies, hence on the generated algebra by separate weak continuity, with faithfulness from the cyclic commuting right action.
Applying \(\alpha\) on each letter preserves the centered spaces and commutes with permutations.
At any subgroup \(K\), centering over \(M_K\) centers each Fourier coefficient.
Moving group unitaries to the right preserves both the indices and zero traces, so the copies of \(A[K]\) are free over \(M_K\).
The rank-closed regular algebra generated by the copies of \(B[K]\) contains \(\widetilde B\) and the group unitaries and is contained in \(\widetilde B[K]\).
This gives equality without asserting that all affiliated elements are approximated by finite Fourier sums.

I checked the [window estimate of C411](../../claims/Yin_C_A0411_v1.md#finite-windows-in-an-amenable-action) with [R353](Yin_R_A0353_v1.md#amenable-actions).
The entry from \(c\) to \(sc\) uses \(\alpha_{g_{sc}^{-1}}(b_s)\in F\cap C\) and \(g_{sc}^{-1}s g_c\in K\).
The closed span of the exact supported solutions is invariant under right \(C\) and its adjoints, and right translation by \(h\) replaces \(K\) by \(h^{-1}Kh\), another point stabilizer.
The standard commutant theorem places its projection \(p_0\) in the left matrix algebra.
Compression to \(SD\) fixes the restricted range for the global range projection, and compression to \(D\) fixes the restricted kernel for \(p_0\).
Each diagonal block contributes the original trace by right translation of the trace vector.
Thus
\[
  0\le \operatorname{tr}(\pi_{\ker Y}-p_0)
    \le \frac{|SD\setminus D|}{|D|}\operatorname{rk}(Y).
\]
The boundary sum splits over orbits, so a nonempty component gives an arbitrarily small ratio, allowing different stabilizers at different tolerances.

For each selected coset \(L\cap g_cK=g_c(L\cap K)\).
All selected coordinates must be kept together in the projection \(Q\).
With \(I\) the smaller Hilbert space inclusion, the range closure of \(I^*Q\) has projection \(s(I^*QI)\), exactly the support in (11).
This applies also for \(C_0=\mathbb C\), where restriction includes taking the scalar trace of coefficients.
Transporting the columns of \(Q'\) by the left representatives intertwines the right actions of \(C_0[L\cap K]\).
Extending the right span to \(C_0[L]\) gives the stated matrix range, with zero contribution for an empty selection.
The total projected image has right invariant closure by bimodularity.
Density and arbitrary joins therefore give its projection over \(F_0[L]\), replacing the finite denominator argument of C411.
Coordinate selection commutes with compression, and taking a closure before a bounded map leaves the final image closure unchanged.
This proves the support assertion before rank closure.

### Derivations and quotient induction

I checked [the separated completion in C417](../../claims/Yin_C_A0417_v1.md#an-equalizer-in-the-rank-metric) and the triangular extension at the present bases.
The signed flip respects balancing and interchanges the two compression tests.
For left multiplication by \(a\), replacing \(p\) by \(\operatorname{lp}(ap)\) shows contractivity, and \(\operatorname{lp}(a)\) gives the separate bound by \(\operatorname{rk}(a)\).
The right versions follow by the flip.
These estimates give joint continuity.
For (12) one uses actual vanishing in the algebraic tensor product for the test pair.
Finite relation matrices over \(B_0\) have split images, so finitely presented modules are projective and their filtered colimits are flat.
Tensoring the right row map through its image therefore gives the stated column \(Vy\) with columns of \(V\) in the kernel.
If \(r\) is its first row then \(e=rr^\dagger\) fixes \(1-q\), and \(Vr^\dagger=(e,b)^{\mathsf T}\) gives \((1-p)(ze-b)=0\).
The two terms in \(z-b=z(1-e)+(ze-b)\) have ranks bounded by \(\tau(q),\tau(p)\) respectively.
Zero distance in the completion thus suffices for \(z\) in the smaller ambient ring.

Differentiating \(a=pa\) for its left support gives zero after removing the left and right supports, proving (13).
The inverse of a triangular pivot with components \(T,C\) has second component \(-T^{-1}CT^{-1}\).
Uniqueness in the localization preserves the first component and the involution.
The four relative inverse equations give uniqueness even without positivity in the target, since two solutions give selfadjoint range idempotents absorbing each other and hence equal, and likewise on the initial side.
Thus agreement extends through regular closure and then by (13) through rank closure.
In (14) the inner and zero prescriptions agree on \(B_0\) by balancing.
For \(w\) and its disjoint translate \(w'\), the two derivatives are the inner expression and zero, so (13) bounds the former by \(4\varepsilon\).
Replacing \(w\) by \(z\) costs at most \(2\varepsilon\) by the two support bounds.
This proves the premise of (8) via (12), with no exactness assumption on completion.

The stages of \(\mathcal A\) are subgroup closed by restricting the actions and intersecting the kernel and taking the quotient image for extensions.
The trivial quotient is tautological and limits use earlier stages.
For an extension with intermediate preimage \(P\), the first comparison goes from \(H\cap N\le N\) to \(H\cap P\le P\), then to \(H\le G\).
The second uses \(E_N,E_P,E_G\) in order with the respective crossed products.

For the amenable action, pulling back along the quotient and fold preserves the finite boundary test since the multiplicities of any finite test list are bounded.
At a vertex \(aG_i\) and incident edge \(aH\) the stabilizer inclusion for \(f^{-1}(G_x)\) becomes \(H\cap G_{f(a)^{-1}x}\le G_{f(a)^{-1}x}\).
Conjugation by \(u_a^*\) carries the coefficients onto themselves.
Induction starts at \(H\cap N\le N\), and (10) at the identity edge gives (11) in the first system.
In the second, induction starts with \(E_N\subseteq B[N]\), yielding the incidence comparisons over \(M_{G_x}\).
Equation (10) on their ray gives (11) with \(W=L=G\) and scalar smaller coefficients.
In both systems the finite expressions specified after (11) are invariant as a class under finite permutations and meets and approximate the required projections.
This gives exactly the dense version of (9).

In the tree case the first derivation glues algebraically because it kills the common \(B\) and the copies agree on the crossed product by \(H\).
For \(c=u_a b u_a^*\), differentiation of the outside unitaries contributes \(\delta(u_a)u_a^*c-c\delta(u_a)u_a^*\).
This verifies the minus sign in the conjugated implementer, which is skew under the signed flip.
The same stabilizer calculation on the tree of copies now gives (10) for \(\Omega_x\), and the algebraic edge agreements extend as above.
On the quotient tree the common kernel \(\ker(\pi f)\) lies in every edge stabilizer.
The first comparison at the earlier vertex stage therefore starts with the identity inclusion, giving the second localization and (14).

In the second system the inner prescriptions agree on \(E_{G_x}\subseteq E_G\), giving the derivation over \(\widetilde B[G_x]\) by the ray localization.
For \(G_e\le G_x\) the first comparison uses \(\widetilde A,\widetilde B\) and starts at \(N\le N\).
Each stable letter may have derivative zero because it preserves the individual copies under conjugation and commutes with the implementer by balancing over \(E_G\).
Thus the edge relations hold on the individual coefficients and group unitaries, hence on the entire regular and rank closures.
This supplies (14) on every copy after the second localization.
Both procedures use only lower quotient stages before applying (8).

For the first converse, \(H/(H\cap N)\) embeds in \(G/N\), so the forward result gives equality from \(H\cap N\) to \(H\).
Transitivity with the hypothesis and restriction to \(A[N]\) give the desired comparison.
The second converse starts with \(E_N\subseteq E_G\) by C417 (6) and restricts to \(A[N]\) after transitivity.
For trivial \(N\) the first starting inclusion is identical, and a scalar projection maximizes even in the larger lattice by the nonnegative two-term deficit.
Since \(H\in\mathcal A\) when \(G\in\mathcal A\), equality from \(E_H\) to \(B[H]\) and then to \(B[G]\) gives (3) and the support assertion.

### Cocycles, finite index and the graph consequences

In (15) moving the level projections for \(a\) across \(w_b\) evaluates them at \(bx\).
The group factor then records \(c(a,bx)c(b,x)\) in this order.
The countable partition gives a unitary and the omitted tail has rank exactly its measure.
No integrability bound or common exceptional set over an uncountable \(J\) is needed.
The first crossed product trace kills every nonidentity image, so the trace Hilbert spaces of the generated algebra and \(M_J\) identify by their group bases.
The resulting normal embedding preserves ranks and relative inverses and the generator approximation puts \(\Theta(E_J)\) in \(B[L]\).

The first comparison uses the trivial action and \(K=\lambda(H)\le L\).
It puts \(\Theta(a)\) in \(B[K]\) for \(a\in E_J\cap U_H\).
The unitaries \(v_k\) implement the stated inner action and have zero expectation onto \(C\) off the identity by their second factors.
Together with \(U(C)\) they generate the same algebraic crossed product with affiliated coefficients since the unitary multipliers are in \(C\).
Injectivity of \(\lambda\) identifies the new group algebra, its affiliated algebra and its rank-closed regular ring with the images for \(H\).
Thus the second comparison for \(K\in\mathcal A\) puts \(\Theta(a)\) in \(\Theta(E_H)\).
The reverse inclusion is automatic.
The fold fixes \(H\), so this intersection result also holds in the amalgam required by C417 part 1, giving equality and then (5).

I checked [the column in C419](../../claims/Yin_C_A0419_v1.md#enlarging-the-smaller-group-by-finite-index) with [R361](Yin_R_A0361_v1.md#divided-differences).
For \(H\le K'\le J\) with \(m=[K':H]<\infty\), the unique coset match gives \(\rho(u_g)V=Vu_g\) and the normalization gives \(V^*V=I\).
The extreme optimal values coincide at \(\rho(p)\), so the intermediate value agrees too.
Reflection in \(VV^*\) splits both larger maxima into corner maxima.
Each can only increase with the trial ring and their sum is fixed, so the first corners agree.
Conjugation by \(V\) preserves the unnormalized trace there.
This transfers the conclusions to \(K'\) without requiring an extension of \(\lambda\).

I read [Gaboriau, arXiv math/0503181v2, Definition 3.1, p. 10](../../literature/pdf/Gab05--arxiv-v2.pdf#page=10).
For the countable action one may enforce generation, freeness of the two relations and freeness of the group action on an invariant conull set.
The label on each \(H\)-step is unique there.
Combining adjacent steps of one relation preserves the product, and cyclic reduction of a closed chain conjugates its product.
A surviving nontrivial alternating cycle would contradict the free product of relations.
Enumeration of finite chains in the countable group gives a measurable first admissible chain for each endpoint pair, and path independence and concatenation give (4).

The [graph conclusions of C417](../../claims/Yin_C_A0417_v1.md#conclusions) apply with the subgroup hypothesis at every incidence, allowing the preceding finite enlargements.
For a free edge group \(F\) of any countable rank, the free quotient with trivial kernel has \(b=1\), hence \(\Lambda(F)=\mathbb Z\) by [C409 (4)](../../claims/Yin_C_A0409_v1.md#free-quotients-and-amenable-kernels), as covered by [R351](Yin_R_A0351_v1.md#nilpotence-index).
Thus the edge regular rings are rank closed.
C417 (5) transfers integer nullities from the vertices and separately transfers equality of the two closures from all vertices.
Torsion-free vertices imply a torsion-free group because a finite cyclic subgroup fixes a vertex of the tree.
The free edge example still requires the incidence test.

For [C131 v1](../../claims/Yin_C_A0131_v1.md#which-rationality-is-detected) I distinguished [its self-review](Yin_R_A0165_v1.md#group-algebra-criterion) from [the independent check in R172 v2](Yin_R_A0172_v2.md#whole-finding).
The [epicity and dominion statements](../literature/JZ19/Yin_U001.md#epic-rank-linearization) give the tensor equalizer for \(R_G\).
Balancing telescopes over a finite marking and its inverses.
Clearing both outer lists, including \(u\), and negating the tuple of finite-rank operators gives \(sP_e b-aP_e t\).
In reverse the two \(L^2\) legs of each finite-rank tensor belong to the affiliated ring and cancellation gives the same equalizer.
Thus \(D_G=R_G\) gives the [A0003 equivalence](../../tasks/Yin_T_A0003_v3.md#contract) for every affiliated input, with existential witnesses for that input in the indicated finitely generated torsion-free groups.

### Source coverage and limits

I found the source evidence adequate for these uses.
In the undated Anantharaman and Popa draft I read [§5.2, pp. 67–69](../../literature/pdf/AP18.pdf#page=74), [§5.3, pp. 70–73](../../literature/pdf/AP18.pdf#page=77), [Theorem 7.1.1](../../literature/pdf/AP18.pdf#page=105), [Theorems 7.2.8 and 7.3.2](../../literature/pdf/AP18.pdf#page=111) and [Theorem 9.1.2 and Remark 9.1.3](../../literature/pdf/AP18.pdf#page=146) at the stated construction and theorem interfaces.
The crossed product Hilbert sum and commuting left and right regular actions work for arbitrary discrete groups, with the cyclic right trace vector giving faithfulness and separate weak continuity extending traciality.
The countable free family and the measurable labeling are local deductions.
I accepted the foundational results at the indicated scopes and used the cited edition-specific checks for the unchanged inputs, including the corrections for BBL21.
I did not re-audit the full external proofs or assess priority.

Whether arbitrary subgroup embeddings satisfy the cocycle hypothesis remains outside this result.
Returning from the rank closures to the original graph rings requires the stated edge condition.
The [A0001 assertion](../../tasks/Yin_T_A0001_v1.md#contract) still needs integrality on the torsion-free vertices in this application.
This finding makes no Task completion assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Crossed product filtrations](#crossed-product-filtrations) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Crossed product filtrations](#crossed-product-filtrations) | [Statement](../../claims/Yin_C_A0421_v1.md#statement) | Both equivalences, all coefficient and ambient algebras, (3)–(5), cardinalities, finite enlargement, measure free factors and the graph implications. |
| [Crossed product filtrations](#crossed-product-filtrations) | [Argument](../../claims/Yin_C_A0421_v1.md#argument) | Whole proof including (6)–(15), both free systems, both graph cuts, localization, windows, the two inductions, diagonal copy, applications and limits. |
| [Crossed product filtrations](#crossed-product-filtrations) | [Rank closure](../../claims/Yin_C_A0417_v1.md#decision-reviewed-rank-filtrations) | Projection lattice, two copies, completed bimodule argument, comparison for the normal subgroup, ray test and graph assertions. |
| [Crossed product filtrations](#crossed-product-filtrations) | [Regular closures](../literature/JZ19/Yin_U001.md#regular-closure-definitions) | Positive definiteness, matrix regularity, actual supports and relative inverses. |
| [Crossed product filtrations](#crossed-product-filtrations) | [Quotients and windows](../../claims/Yin_C_A0411_v1.md#decision-reviewed-amenable-actions) | Hierarchy, finite coset estimate and restriction of solutions with the operator coefficients checked here. |
| [Crossed product filtrations](#crossed-product-filtrations) | [Coordinate systems](../../claims/Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Coordinate images, auxiliary kernel subtraction, both graph trials before integration and discrete rank gap. |
| [Crossed product filtrations](#crossed-product-filtrations) | [Tree presentations](../../claims/Yin_C_A0399_v3.md#classes-and-tree-actions) | Stabilizers, conjugation, actions with kernel, arbitrary graphs and absence of inversions. |
| [Crossed product filtrations](#crossed-product-filtrations) | [Localization](../../claims/Yin_C_A0398_v1.md#decision-reviewed-graph-localization) | Free models, edge support lift, stabilized factorization, Schur elimination and regularity for (10). |
| [Crossed product filtrations](#crossed-product-filtrations) | [Free projections](../../claims/Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) | Common kernel and attainment at the expected support for two tracial free sides. |
| [Crossed product filtrations](#crossed-product-filtrations) | [Tracial free products](../../literature/pdf/AP18.pdf#page=77) | Undated draft, §5.3, pair representation and trace, with the countable construction checked here. |
| [Crossed product filtrations](#crossed-product-filtrations) | [Crossed products](../../literature/pdf/AP18.pdf#page=74) | Undated draft, §5.2, covariance, regular actions and trace with the cardinality argument checked here. |
| [Crossed product filtrations](#crossed-product-filtrations) | [Commutant](../literature/AP18/Yin_U002.md#statement-and-hypotheses) | Theorem 7.1.1 on the tracial standard representation for the supported kernel span. |
| [Crossed product filtrations](#crossed-product-filtrations) | [Embeddings and finite index](../../claims/Yin_C_A0419_v1.md#decision-reviewed-divided-differences) | Trace representation of the embedded group and the isometric column for finite enlargement. |
| [Crossed product filtrations](#crossed-product-filtrations) | [Free groups](../../claims/Yin_C_A0409_v1.md#decision-reviewed-nilpotence-index) | Trivial kernel and free quotient, including the trivial free group. |
| [Crossed product filtrations](#crossed-product-filtrations) | [Unrestricted equation](../../claims/Yin_C_A0131_v1.md#which-rationality-is-detected) | Detection of the regular closure for every affiliated input and the effect of closure equality. |
| [Crossed product filtrations](#crossed-product-filtrations) | [Measure free factors](../../literature/pdf/Gab05--arxiv-v2.pdf#page=10) | Definition 3.1, with measurable labels, path independence and countability checked here. |
