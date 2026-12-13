---
author: Yin
---

# Independent review of ranks for extensions by abelian groups of finite rational rank

## Abelian towers

At 2026-12-13T03:59 UTC I independently reviewed for Yin the [working candidate dated 03:56 UTC](../../claims/Yin_C_A0432_v1.md#decision-abelian-towers).
I was a separate agent with no role in the development or repair of the proof.
The assignment provided the fixed candidate, review scope and human objective.
I reconstructed the argument and reported my initial findings before reading the earlier independent findings on its inputs.
I received no prior verdict on C432 and used no drafts, development discussion or author defenses.
I checked the same C431 proof at its initial decision and at the subsequent decision adopting [R373](Yin_R_A0373_v1.md#finding).

I find the [statement](../../claims/Yin_C_A0432_v1.md#statement) proved by the [complete argument](../../claims/Yin_C_A0432_v1.md#argument), with no unresolved mathematical dependency at the stated scope.
The tower assumption at a single prime suffices in (1) for the soficity conclusions, (2) and (5).
Formula (4) also uses the torsion-free integer-rank hypothesis on \(Q\) and (3).
The domain assumption on the graded ring enters only in deducing integrality from (4).

### Simultaneous models

The standard lattice generates the reduction of \(L\) modulo \(p^a\).
If \(b u=p^a v\) with \(p\nmid b\) and \(v\) integral, the displayed Bézout identity in the proof puts \(u\) in \(p^aL\).
The action and its inverse have \(p\)-integral columns, giving genuine linear automorphisms of each \(P_a\).
The kernels \(p^aL\) have zero intersection, since every nonzero rational coordinate has finite valuation.
For any finite list of labels it suffices to approximate the preimage of their projected subgroup at each finite depth.
That preimage is finitely generated there, even when \(L\) itself is infinitely generated.
The [coset representation](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) computes the same kernel trace on the identity coset for every supported matrix.

At fixed \(a\) let \(T_v\) be the permutation word chosen for \(v\in P_a\).
At a point satisfying the full table and distinctness, the set of its \(T_v\)-images carries the regular action by the equations \(T_u T_v x=T_{u+v}x\).
These sets partition the good points.
Requiring the conjugation tests and retained image points throughout a fiber loses at most a fixed finite multiple of the exceptional proportion.
The resulting affine bijections of good fibers have disjoint target fibers, so arbitrary matching of the remaining fibers with the prescribed linear part gives permutations.
Errors for a fixed word still have vanishing proportion by taking the union of the pulled-back errors of its letters, including inverse letters.

A word in \(L\) has trivial linear part and agrees with its translation on almost all fibers.
For a word outside \(L\), each point over a fixed base site is fixed by some inverse translation times the word.
All those products are nonidentity, and the union over \(P_a\) is finite at this stage.
This proves the base test even for varying displacement within a fiber.
The same tests give all reduced models, including depth zero.
The additional finite coordinate preserves the tests, since words in \(L\) fix it and words outside \(L\) already have negligible fixed base proportion.
At each arrow the new coordinates cancel the linear part by \((h')^{-1}\rho(\pi(g))h=1\) modulo \(p^a\), leaving the translated shift at the target.
This uses no section homomorphism.

Every finite marking of \(G\) is eventually correct on each fixed ball in the quotient images.
Soficity follows by approximating those balls.
For the sufficient finite-group test the homomorphism factors through \(G_a\) and is injective on the kernel of \(G_a\rightarrow Q\).
In the product model its finite regular action detects the nonzero kernel elements and the quotient approximation detects all nonidentity projections.

### Normalizations and the upper bound

I accept [JZ19, Theorem 1.3 and Corollary 1.4](../literature/JZ19/Yin_U001.md#rank-and-approximation-definitions) at the recorded journal scope.
For a left action use \(x\cdot w=w^{-1}x\), transpose the array and invert its words without conjugating scalars.
Inversion on the group basis preserves the trace vector.
Thus the finite rank divisor is \(Np^{jd}\), with unnormalized matrix trace.
For \(R_j\rightarrow R\) one keeps the same original word lifts and finite marking, passing to their generated subgroups in the sofic quotients.
At fixed \(a\) the finitely many reduced models can meet all rank errors simultaneously.
Extra finite tests may be imposed before taking that approximation.
The [constant-function exceptions](../literature/JZ19/Yin_U001.md#constant-function-defect) and the [cutoff correction](../literature/JZ19/Yin_U001.md#lemma-910-2-completion) have the stated resolutions, including the [independently checked distinct-parameter argument](Yin_R_A0003_v1.md#whole-argument-finding) with full Hilbert space tensor product as codomain.

I checked the scalar and valuation calculations of [C431](../../claims/Yin_C_A0431_v1.md#decision-reviewed-central-cyclic-towers) with R373.
Restriction of scalars multiplies the entire ordinary image dimension by \(e\).
New transcendence variables remain algebraically independent over the original finite extension.
Comparison of polynomial coefficients after clearing denominators preserves the original basis over the larger rational function field.
Products of bases thus repeat the original blocks and preserve the row bound.
After Fourier decomposition the sum over characters at depth \(s\) is \(eNp^{sd} S_{a,s}\).
The characters factoring through the preceding level give exactly its sum, since the base and reduced shifts agree.
Dividing the difference by \(eN(p^{sd}-p^{(s-1)d})\) gives (7).
Uniform primitive vectors at depth \(a\) reduce uniformly to primitive vectors at each positive lower depth.
The errors from \(S_{a,s}\) in (7) are at most \((p^d+1)/(a(p^d-1))\).
The Cesàro average therefore tends to \(R\) even along sparse available depths.

Projection of the order \(j+1\) image onto the order \(j\) image is onto and has kernel \(M_j\).
Under the indicated one-variable substitution its leading terms evaluate at \(c\), since the linear terms are \(c_lw\).
Lifting to order \(u\) and multiplying by successive powers of \(w\) gives \(u-j\) distinct image layers each containing \(M_j(c)\).
For a minor of size \(v\) the rank deficit forces vanishing of order at least \((v-r_s(c))_+\) at every conjugate primitive root minus one, by constant row operations.
The translated cyclotomic polynomials remain irreducible over \(\mathbb Q(T)\), including at \(p=2\).
Monic division gives the product divisor before substitution by \(pw\), which contributes at least one power of \(p\) per factor.
With \(\bar r=a^{-1}\sum_s r_s(c)\), the diagonal length bound follows from \(bv-a(v-\bar r)_+\le b\bar r\).
The degree bound from C431 specializes polynomial generating columns after deleting the lower terms divisible by \(p^b\) and dividing by the appropriate power of \(w\) in the Gauss valuation ring.
Specialization at zero can only increase the valuations of their minors.
The output substitution loses at most \(meN\sum_{i<u}\min(i,b)\), proving (6) independently of the degrees of the shifts.
Taking upper limits at fixed \(u>j\), then letting \(u\) grow, bounds the expected evaluated length divided by \(beN\) by \(R\).

Evaluation on the integer grid in the chart with first coordinate one detects every homogeneous polynomial over \(\mathbb Q\), so the chosen square evaluation matrix has finite determinant valuation \(f\).
Using one random invertible matrix for all evaluation points preserves that valuation when \(a>f\), by invertibility of its substitution on degree \(j\) modulo \(p^a\).
Each point separately has the required uniform distribution.
The sum of capped diagonal valuations of the evaluation matrix is at most \(f\), giving the loss \(meN f\) for the combined map.
Dividing by \(beN h_j\) makes that loss vanish at each fixed \(j\), including \(j=0\) and \(d=1\).
Linearity of expectation suffices.

### Lower bounds and order of limits

For any character of \(P_s\) with \(s>0\), the determinant of the selected nonzero minor on the \(V_p\)-basis of \(W\) is the product over the \(f_s\) embeddings.
It is a nonzero polynomial in \(\mathbb Z[T]\).
Each row receives at most the fixed original coefficient sum over its terms, since permutations have one preimage per site and the character values have modulus one.
The absolute coefficient sum of the product is at most \(C^{rf_s}\), bounding its valuation and the specialized cokernel length by \(rf_s\log_p C\).
This holds for imprimitive characters as well.

Restricting inputs and projecting outputs can only decrease image length.
Base extension repeats the original module \(f_s\) times over \(V_p\).
For reduction modulo \(p^{b'}\), any product of \(k+dqb'\) of the differences \(z_l-\lambda_l\) expands into terms either of total variable degree at least \(k\) or containing a factor \(\lambda_l^{qb'}\).
The former vanish by truncation, and the latter vanish since \(\lambda_l^q\in pW\).
Each layer is generated by the corresponding monomials in the differences times constant columns, with the relations at \(\lambda\).
Its length is bounded by \(h_i rf_s\log_p C\) at degree \(i\).
Summation gives the displayed lower estimate with \(b'\) throughout.
At fixed \(k\) eventually \(b\ge k\).
Take \(b'=k\) and use the monotonicity of each \((1-v/b)_+\) for the integral truncation matrix to replace only the main normalized length by its larger value at \(b\).
The remaining binomial ratio is bounded by \((1+dq)^d/k\) by comparing the \(d\) factors individually.
Zero rank needs no minor.
Averaging over all characters gives \(S_{a,s}\) on the rank side.
For \(s=0\) the filtration stops at \(k\) and the loss is \(O_A(1/b)\).

Summing the first bound of (5) over the finitely many layers below \(k\) gives the upper bound \(R\) on the normalized upper limit.
The trivial character gives (2).
For every fixed \(s>0\), first take the lower limit in \(a\), then let \(k\) grow, then let \(s\) grow using \(R_s\rightarrow R\).
This proves recovery of \(R\) without uniformity in a growing test depth or a fixed-order convergence assumption.

### The coefficient ring and the filtered action

For a fixed finite list choose its labels and field first.
The denominator costs of its scalars on \(N\) sites are \(O_F(N)\), and a cleared quotient matrix has a full-rank minor of valuation \(O_F(eN)\) when its rank is positive, by the trivial-character calculation.
The diagonal exponents and the product inequalities of C431 therefore bound all normalized length errors relative to ordinary normalized ranks by \(O_F(1/b)\).
The constants here may depend on the list.
We can choose a sufficiently large available depth before choosing the approximation at that depth.
The constants for (5) on \(A\) remain uniform.

The two product bounds for \(l_b(YZ)\) follow by enlarging the intermediate lattice by the image of \(Z\), or by first quotienting the output by \(Y(p^b\Lambda_{\rm mid})+p^b\Lambda'\).
The additional lengths are at most \(c(Z)\) and \(c(Y)\), respectively.
Together with subadditivity they give the ring, the negligible ideal and invariance under invertible changes in both directions along the directed set.
For full limiting square length the sum of capped positive exponents, counting a zero entry as \(b\), is \(o(beN)\) because the negative cost already has this bound.
Inverting entries of exponent below \(b\) has negligible negative cost and omits only \(o(eN)\) coordinates.
This proves invertibility in \(H\), whose identity has normalized length one.

Any finite scalar or group relation is tested eventually, and representatives on earlier indices have no effect.
Different lifts of a quotient label agree on the base up to a negligible error.
The base action hence gives the map on \(\mathbb CQ\) with all prescribed matrix ranks.
By [LL18, Theorem 2.3(3)](../../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface), \(D\) is a division ring inside the affiliated algebra of \(Q\).
Elimination in it computes regular rank because the eliminating matrices remain invertible in the affiliated ring.
All required inverse matrices therefore exist in \(H\).
For formal expressions the direct sum and upper triangular block constructions of C431 give \(U_1 V_1^{-1}W_1\).
Zero in \(D\) forces the bordered matrix to have precisely the rank of the invertible block.
Block elimination in \(H\) leaves zero normalized length for the remaining corner, so it vanishes in \(H\).
This proves (8) by factorization and simplicity of \(D\), including for uncountable data without assuming descent of (3).

I checked the substitution bounds of [C427](../../claims/Yin_C_A0427_v1.md#decision-reviewed-taylor-ranks) with [R369](Yin_R_A0369_v1.md#taylor-ranks).
For total degree below \(k\), changing an exponent modulo \(p^a\) loses at most \(\max_{i<k}v_p(i!)\) powers in an individual binomial coefficient.
The others remain integral, and \(a-b\) eventually exceeds that bound.
The rational substitution law follows in truncated logarithmic coordinates.
Before changing coordinates the composite shift is the translation of the second arrow plus the linear part of that arrow applied to the first translation.
Thus the tested group relations retain the section factors, with errors on \(o(N)\) exceptional inputs contributing \(o(beN)\) at each fixed order.
The scalar matrices commute with all the rational substitutions.
Translations in \(L\) act by their prescribed powers, and reduction in order commutes with the action.

In the graded piece the constant multiplier of a shift is one, so the columns of the linear substitution give \(\operatorname{Sym}^j\rho(g)\), with \(g\) on the right.
The changes by \(h^{-1}\) and \(h\) are inverse in \(H\) by the same congruences.
On that piece they conjugate the action to copies of (8).
A square matrix over \(D\) invertible in \(H\) has trivial right kernel over \(D\), hence is invertible there.
Induction on rational expressions now puts the conjugated extension \(\Phi_j\) over \(D\) and forces uniqueness.
Triangular inversion extends the filtered action to \(B\), where \(I\) raises degree.
On the full truncation the coordinate change leaves the target shift in \(P(z)\).
The fixed clearing scalar is a unit by (8), so invariance of normalized lengths gives (9).

### The grading and the rank count

The [universal presentation](../literature/Lin06/Yin_U001.md#matrix-localization-and-fixed-ambient-closures) gives \(B/J=S'\), since quotient matrices lift, and rational generation gives \(B/I=D\).
Thus \(I/J=K\) and (3) gives \(I=J+I^2\).
For the sufficient first Tor hypothesis the exact sequence of \(K\subset S'\) gives injectivity after tensoring on the left by the right module \(D\) over \(\mathbb CQ\).
Balancing for a matrix gives balancing for its inverse by multiplying the row and column by that inverse before applying the identity.
Thus the injection is the zero map \(K/K^2\rightarrow D\).
In the isomorphism case \(K=0\) directly, and [NR01, Corollary 3.27](../literature/NR01/Yin_U001.md#first-tor-vanishing) also supplies the first Tor vanishing for the localization at maps of finite free modules.

Modulo \(I^2\), the additive translation classes are rational combinations of \(y_l\) by clearing integer denominators.
Conjugation on their degree-\(j\) products gives the stated rule \(gY_j=Y_j\Phi_j(g)\).
It extends to sums, products and inverses because \(\Phi_j\) is a unital homomorphism on \(D\).
Moving coefficients to the right in products of degree-one classes proves spanning, since changing a lift adds at least one degree.
On the constant unit column of \(E_{j+1}\) a right coefficient acts first with that coefficient embedded in degree zero.
The translation differences then multiply by the corresponding \(z_l\).
The degree-\(j\) coordinates recover the whole coefficient column, proving independence by (8).
This identifies the multiplication in (4) without assuming a copy of \(D\) inside \(B\).

For the left \(B'\)-module map in the proof, the coordinates on each associated graded layer are sums \(\sum_\eta d_{\alpha,\eta}\eta\) in \(H\).
The right monomial basis in the source and the left \(D\)-basis of \(H\) give bijectivity, even for an infinite basis because each of the finitely many coordinates uses a finite expansion.
Finite lifting and the first nonzero layer then give a filtered isomorphism.
In particular \(E_k\) is left free and \(D\otimes_{B'}E_k=E_k/I E_k\simeq H\) as right \(H\)-modules.

The intersection filtration on the image gives exactly \(J_j(A)\) for \(j<k\), since a lift differs in output only modulo \(I^k\).
The quotient filtration from the source can differ, but both have the same total dimension by refinement.
For adjacent \(M'\subset M\) and \(N'\subset N\) the maps from \(M\cap N\) to the two refined factors both have kernel \((M'\cap N)+(M\cap N')\).
Consequently the image, kernel and cokernel have total dimensions \(s_k,nB_k-s_k,mB_k-s_k\), respectively.
Exact tensoring takes each residue factor to \(H\), and every successive free quotient splits.
Splitting the resulting two sequences gives a rectangular matrix with \(s_k\) unit entries on the diagonal and zeros elsewhere.
This includes \(k=1\) and zero image.
By (9) the normalized length tends to \(s_k\) for each fixed order in the same family.
The first inequality of (5) bounds every \((s_{j+1}-s_j)/h_j\) by \(R\).
Their averages weighted by \(h_j\) tend to \(R\) by the other bounds, proving the supremum and limit identities.

### Consequences and source limits

Multiplication on the right of a lifted input realizes multiplication of the leading output class in the grading, including when that product vanishes.
Projection onto the first coordinate therefore gives a graded right ideal as image.
Repeating on the kernel in the remaining coordinates gives the successive ideals.
In a domain a nonzero homogeneous element of degree \(t\) injects the degree \(j-t\) space into the degree \(j\) ideal component by left multiplication.
The ratio \(h_{j-t}/h_j\) tends to one, also for \(d=1\), so the integer count of nonzero ideals is \(R\).
The [C426 domain theorem](../../claims/Yin_C_A0426_v1.md#decision-reviewed-twisted-polynomials), independently covered by [R368](Yin_R_A0368_v1.md#twisted-polynomials), uses precisely this right-coefficient multiplication under (F).
Its hypotheses on \(Q\) hold, including soficity from depth zero.
For dimension at most four the representation itself is one allowed factor.
I also checked [C428](../../claims/Yin_C_A0428_v1.md#decision-reviewed-unipotent-extensions) with [R370](Yin_R_A0370_v1.md#unipotent-extensions).
For its separate group-algebra domain result, rational coordinate projections of \(L\) into the upper unitriangular group of size two separate \(L\), and its rational abelianization is \(V\).
That application needs neither (3) nor the tower when the standing hypotheses on \(Q\) and (F) are supplied.

A torsion element in \(G\) maps trivially to the torsion-free \(Q\) and hence lies in the torsion-free \(L\).
The kernel trace is \(n-R\) for [A0001](../../tasks/Yin_T_A0001_v1.md#contract).
The actual division criterion gives [A0002](../../tasks/Yin_T_A0002_v1.md#contract) and applies again on every finitely generated subgroup by preservation of supported ranks.
There each element of the division closure has kernel projection zero or the identity.
I checked the [C131 criterion](../../claims/Yin_C_A0131_v1.md#decision-group-algebra-criterion) with the [independent verification of its equivalence](Yin_R_A0172_v2.md#whole-finding).
Both directions of [A0003](../../tasks/Yin_T_A0003_v3.md#contract) therefore hold for each finite generating marking and every affiliated input, including unbounded inputs, with existential bounded fractions and finite-rank witnesses for the same input.

I used the cited source records and the primary-source checks recorded in R373 at their stated scopes, including LL18 arXiv v3, p. 10, and the JZ19 journal statements on pp. 466–470.
I checked their hypotheses and the local adaptations without repeating the original external proof audits.
This finding establishes no general supply of the sofic quotients, idempotence in (3) or graded domain property outside the stated sufficient cases.
All three unrestricted questions remain open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Abelian towers](#abelian-towers) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Abelian towers](#abelian-towers) | [Statement](../../claims/Yin_C_A0432_v1.md#statement) | All quantifiers, (1)–(5), the sufficient finite-group test, the distinct localization and domain assumptions, and the subgroup conclusions. |
| [Abelian towers](#abelian-towers) | [Argument](../../claims/Yin_C_A0432_v1.md#argument) | Whole proof through (5)–(9), including simultaneous models, both length bounds, common random substitution, the directed family, graded multiplication, freeness, filtration comparisons and consequences. |
| [Abelian towers](#abelian-towers) | [Working candidate](../../claims/Yin_C_A0432_v1.md#decision-abelian-towers) | Exact statement, proof and inputs of the 03:56 UTC decision. |
| [Abelian towers](#abelian-towers) | [Initial cyclic argument](../../claims/Yin_C_A0431_v1.md#decision-central-cyclic-towers) | Restriction of scalars, diagonal formula, one-variable upper bound, determinant estimate, length ring, first Tor and bordered evaluation. |
| [Abelian towers](#abelian-towers) | [Reviewed cyclic argument](../../claims/Yin_C_A0431_v1.md#decision-reviewed-central-cyclic-towers) | Same proof and interfaces after adoption of R373. |
| [Abelian towers](#abelian-towers) | [Taylor models](../../claims/Yin_C_A0427_v1.md#decision-reviewed-taylor-ranks) | Finite linear coordinates, rational binomial substitutions and fixed-order congruences. |
| [Abelian towers](#abelian-towers) | [Rank approximation](../literature/JZ19/Yin_U001.md#rank-and-approximation-definitions) | Theorem 1.3 and Corollary 1.4 for complex matrices on simultaneous permutation models and through marked limits of sofic groups. |
| [Abelian towers](#abelian-towers) | [Subgroup representation](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Preservation of supported ranks by the regular representation on cosets. |
| [Abelian towers](#abelian-towers) | [Division criterion](../../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) | LL18 Theorem 2.3(3) with complex coefficients for the actual torsion-free groups and affiliated rings. |
| [Abelian towers](#abelian-towers) | [Universal localization](../literature/Lin06/Yin_U001.md#matrix-localization-and-fixed-ambient-closures) | Formal matrix inversion, actual rational closure and their comparison. |
| [Abelian towers](#abelian-towers) | [First Tor](../literature/NR01/Yin_U001.md#first-tor-vanishing) | Corollary 3.27 for the isomorphism case only. |
| [Abelian towers](#abelian-towers) | [Twisted polynomial domain](../../claims/Yin_C_A0426_v1.md#decision-reviewed-twisted-polynomials) | Right-coefficient domain for the indicated filtration and tensor factors. |
| [Abelian towers](#abelian-towers) | [Affine and unipotent extensions](../../claims/Yin_C_A0428_v1.md#decision-reviewed-unipotent-extensions) | Hypothesis (F), projection count and separate group-algebra domain result for the abelian kernel. |
| [Abelian towers](#abelian-towers) | [Deletion](../../claims/Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Full finite-rank criterion in both directions on every finite marking under the division-ring conclusion. |
