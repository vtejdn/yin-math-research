---
author: Yin
---

# Independent review of the Taylor rank formula for rational affine extensions

## Taylor ranks

At 2026-12-13T03:10 UTC I independently reviewed for Yin the [working-tree candidate dated 2026-12-13T03:05](../../claims/Yin_C_A0427_v1.md#decision-taylor-ranks).
I received the fixed candidate, review assignment and human objective in a separate context and took no part in development or repair.
I read no drafts, development dialogue or author defenses.
I reconstructed the statement, proof and input interfaces and reported my first findings before consulting the earlier project reviews of the inputs.

The [argument](../../claims/Yin_C_A0427_v1.md#argument) establishes the entire [statement](../../claims/Yin_C_A0427_v1.md#statement), including (3) for every \(p\nmid D\) in the stated reduction.
I found no unresolved mathematical dependency.
The proof permits arbitrary discrete sofic \(Q\), with torsion allowed, every rational action in finite dimension \(d\ge1\) and every finite rectangular complex group-ring matrix.

### Ranks, truncation and the finite models

Left convolution by a matrix supported in a subgroup preserves each right coset space and acts there by a copy of the subgroup operator.
The trace of the kernel projection only uses the identity coset, also for an uncountable ambient group.
This proves both subgroup assertions, including the reduction of \(Q\) in each jet.
The calculation uses only the [coset representation in C373 v3](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients), covered by [R275 v1](Yin_R_A0275_v1.md#exact-one-sided-criterion-over-the-actual-subgroup-division-ring).
It needs no division-closure hypothesis.

In logarithmic coordinates the substitution sends \(T_i\) to \(\sum_r B_{ri}T_r\), respects total-degree truncation and has inverse given by \(B^{-1}\).
Thus \(S_k(B)m_{e(u)}=m_{e(Bu)}S_k(B)\), giving exactly the product in (1), including the scalar action at \(k=1\).
In right affiliated columns let \(P\) be the image projection of the order \(j+1\) map and let \(\pi\) discard the last output degree.
Then \(\pi P\) has image the full order \(j\) image since an input lifts and its added degree cannot affect the lower output.
The right support of \(\pi P\) lies under \(P\) and has the trace of the left support, namely \(a_j\).
Its complement in \(P\) therefore has trace \(c_j\) and lies in the \(m h_j\) last coordinates.
This also gives \(c_0=a_1\) with zero lower target.
Here I checked the [support calculation in C399 v4](../../claims/Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) and the corresponding [independent finding](Yin_R_A0341_v4.md#regular-graph-filtrations).
Only the support argument is used, without a closed Hilbert space range or any discreteness of traces.

To apply the right-action convention of JZ19, take \(x\cdot w=w^{-1}x\) on a left model, transpose the matrix indices and replace each word by its inverse, keeping its coefficient.
This gives the same linear map in row coordinates.
On the regular group space inversion of the basis identifies the two actions and fixes the identity vector.
The finite rank divisor is the set size, with no division by a matrix size.

After restriction to finite generating data the standard translations and the specified translation labels generate \(L\) under addition and conjugation by \(Q\).
Thus the same finite marking maps onto \(L\rtimes Q\) and every \(G_p\).
Reduction applies to this subgroup of rational translations, with no map required from all of \(\mathbb Q^d\).
A word projecting trivially to \(Q\) acts identically on the matrix coordinate and by its reduced translation on the last coordinate.
A word with nontrivial projection moves every good point of \(X_i\).
Consequently the model works at each fixed \(p\), and along every diagonal with \(i,p\rightarrow\infty\) it tests the relations of \(L\rtimes Q\), since a fixed nonzero translation survives all but finitely many reductions.
Adding \(H_{p,a}\) never changes the error bound on the good points.
This verifies the sofic and marked-group hypotheses for (4) and the separate finite-set limits, with fixed representative words even if some terms coincide in a quotient.

For a coefficient field of degree \(e\) over \(\mathbb Q(t)\), restriction of scalars multiplies every finite image dimension by \(e\).
A nonzero common denominator stays nonzero at the original algebraically independent tuple.
All permutation entries and the additional jet coefficients are rational, so restriction commutes with finite evaluation up to coordinate ordering.
Applying the rank theorem to the fixed matrices on both sides transfers the factor \(e\) to the regular ranks, for each fixed jet order and each fixed group involved.
Thus all final comparisons return to the original complex coefficients by division by \(e\).

### The polynomial matrix and the upper bound

At a site with matrix coordinate \(h\), a term \((u,g)\) sends the original translation coordinate \(v\) to \(u+\rho(g)v\).
Writing \(h'=\rho(g)h\) gives the new coordinate \(h^{-1}v+(h')^{-1}u\) modulo \(p\).
Each term permutes the sites, so each output row receives at most one contribution per original term.
Diagonalization on the last factor gives all \(p^d\) character blocks in (5).
In characteristic \(p\), the generators \(1+z_r\) give (6) by the relations and dimension \(p^d\).

The falling factorial in the numerator has integral coefficients, so congruent exponents modulo \(p^a\) lose at most \(v_p(l!)\) powers of \(p\) in the \(l\)-th binomial coefficient.
Comparison with integer lifts of arbitrary precision also proves integrality at \(p\).
The stated maximum loss suffices for products because the other factors are integral at \(p\).
In particular the substitutions on generators \(z_r=e(e_r)-1\) are independent of the lifts modulo \(p^b\) and inverse substitutions remain inverse.
The output change \(S_k((h')^{-1})\) and inverse input change \(S_k(h)\) cancel \(S_k(\rho(g))\) to that precision and send the translation to the chosen monomial.
This proves the jet comparison term by term, without assuming that permutations on \(X_i\) factor through \(Q\).

For (7), the zero-rank case is immediate.
Otherwise a nonvanishing minor at \(\lambda\) survives some specialization of \(t\) to roots of unity by successive one-variable polynomial tests, also allowing an empty tuple.
All minors of order \(s_i+1\) of the original jet matrix vanish identically in \(t\), so its specialized rank cannot exceed \(s_i\).
At every embedding all factors \(1+\lambda_r\) and all specialized parameters have modulus one.
The sum of absolute values in any row is thus bounded by a fixed sum of absolute coefficients even when the translation exponents are large.
The determinant expansion and the determinant of the induced integral map on the free abelian group \(R^l\) give (8).

For the lower estimate of the cokernel order, clearing denominators prime to \(p\) preserves the image size modulo \(p^k\).
The integral image has abelian rank at most \(e's_i\), and its reduction is a quotient of that image modulo its own \(p^k\)-multiple.
Taking whole jet blocks of the conjugated matrix first restricts the input then projects the output, so the image still has at most \(p^{ke's_i}\) elements.
The target has \(p^{ke'l b_k}\) elements.
This proves the required lower bound without a freeness assertion over \(R/p^kR\) for the image.

For the upper estimate, \((\zeta_p-1)^p\in pR\) also holds when \(p=2\).
Every product of \((p+1)k\) shifted variables vanishes by the total-degree cutoff or the factor \(p^k\).
For \(M=\operatorname{coker}_T U(z)\) and \(|\alpha|=r\), the map \(v\mapsto (z-\lambda)^\alpha v\) into \(\mathfrak b^rM/\mathfrak b^{r+1}M\) kills \(U(\lambda)R^l\), since one can replace \(U(\lambda)\) by \(U(z)\) there.
These maps together are onto because coefficients reduce to constants modulo \(\mathfrak b\).
The resulting \(h_r\) copies per degree give the exponent \(e'l b_{(p+1)k}\) in the upper bound.
The common factor \(e'\) cancels even with a different specialization for each minor.
Using \(l/N\le\min(m,n)\) and \(b_{(p+1)k}/b_k\le(p+1)^d\), the error after averaging and letting \(i\rightarrow\infty\) is \(O_p(1/k)\).
The depth can be chosen anew for each \(k\) before that finite-model limit.
Taking the lower limit in \(k\) at fixed \(p\) gives (3), and only then does (4) give (9).

### The lower bound and equality

Fix \(j\) and take \(p>j+1\).
Depth one suffices for the orders \(j,j+1\), with the zero map at order zero.
For either original finite jet matrix the sum of absolute coefficients per row after clearing denominators is bounded uniformly in \(p,N\), with the bound allowed to depend on \(j\).
The zero matrix remains zero.
Otherwise the sum of absolute coefficients of a nonzero minor of full characteristic-zero rank is at most \(C_j^N\).
If rank drops by \(l\) over \(\mathbb F_p(t)\), at least \(l\) rows remain after unit pivots on this minor in \(\mathbb Z[t]_{(p)}\).
All remaining entries belong to \((p)\), so the determinant is divisible by \(p^l\) also in \(\mathbb Z[t]\), since \(p\) is prime and the denominators are outside \((p)\).
This gives a loss at most \(N\log C_j/\log p=o(N)\), including models with variable matrix coordinate groups.
No such bound for growing \(j\) is needed.

The two reduced ranks differ by the coefficient-field dimension of the degree \(j\) outputs with all lower degrees zero.
Those outputs are spanned by the columns of \(P_j\), giving (10).
Projecting onto \(s\) independent rows over \(k'(z)\) is injective on the rational column space and therefore also on this coefficient-field span.
The latter projects into \(s\) copies of the homogeneous polynomials of degree \(j\), proving (11).

In (6), multiplication by \(B_iY\) factors through \(B_i\).
The first nonzero homogeneous components of independent \(P_j\)-images in each input degree remain independent for \(B_iY\), since different such degrees have different leading output degrees.
This uses all layers of (6), up to total degree \(d(p-1)\).
For \(s>0\) the determinant of a selected minor is tested as a polynomial before truncation, so there is no restriction \(js<p\).
An infinite scalar extension permits a direction where this determinant is nonzero and preserves linear rank.
The corresponding invertible linear substitution preserves the ideal of \(p\)-th powers in both directions by Frobenius.
Filtering now by degree in \(z_2,\ldots,z_d\) leaves multiplication by \(z_1^j\) times an invertible constant block on each of \(p^{d-1}\) monomials.
Its rank is \(s(p-j)\) per monomial, also for \(d=1\) or \(j=0\).
This gives (12), trivially valid at \(s=0\).

The complex rank dominates its reduced rank by vanishing of minors, so after division by \(Np^d\) the finite lower bound is \((1-j/p)(c_j+o(1))/h_j\).
Along the diagonal the same fixed word matrix approximates the regular rank over \(L\rtimes Q\), giving (13) for each \(j\).
Every \(a_k/b_k\) is a weighted average of \(c_j/h_j\) for \(j<k\).
Consequently
\[
 \operatorname{rk}_G A
 \le \liminf_k a_k/b_k
 \le \limsup_k a_k/b_k
 \le \sup_j c_j/h_j
 \le \operatorname{rk}_G A .
\]
This proves (2) without interchanging limits.
The term \(j=0\) gives the quotient inequality.
It can be strict since a nonzero translation minus the identity has zero quotient image and trivial regular kernel by square summability on its infinite orbits.

### Sources and limits

I checked [JZ19, GAFA pp. 466–470](../../literature/pdf/JZ19.pdf#page=3), in particular Theorem 1.3 and Corollary 1.4 on p. 470, against the [source unit](../literature/JZ19/Yin_U001.md#rank-and-approximation-definitions).
I accept the stated approximation results at the interfaces checked above.
I also checked the scope of the recorded [constant-function qualifications](../literature/JZ19/Yin_U001.md#constant-function-defect) and [cutoff correction](../literature/JZ19/Yin_U001.md#lemma-910-2-completion), including the [independent finding on C2 v1](Yin_R_A0003_v1.md#whole-argument-finding).
The corrected argument uses the full Hilbert space tensor product as codomain, and distinct parameters suffice for the cited centralizer application.
I did not re-audit the full external proof.

I checked [Boschheidgen and Jaikin-Zapirain, arXiv:2201.03268v2, pp. 4–6](../../literature/pdf/BJZ24--arxiv-v2.pdf#page=4).
Lemma 3.2 and Claims 3.3–3.5 supply the comparison with an extra finite coordinate, untwisting and reduction over residue fields of number rings.
C427 gives its own congruence, polynomial coefficient and filtration arguments, so no extension of those source assertions to the new rings is presumed.
I found the source identifications and applicability complete for the substantive inputs used here.
This finding makes no priority claim.

For \(d=1\), integral \(a_k\) would give integral rank directly by \(h_j=1\) and boundedness of \(c_j\).
For higher \(d\), integrality of the numerators alone gives no such inference from the displayed supremum.
This review covers the split affine group and its indicated subgroups.
It does not establish a general extension theorem or resolve the [unrestricted torsion-free question](../../tasks/Yin_T_A0001_v1.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Taylor ranks](#taylor-ranks) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Taylor ranks](#taylor-ranks) | [Statement](../../claims/Yin_C_A0427_v1.md#statement) | All actions, groups and complex matrices specified in (1)–(3), the degree interpretation, subgroup and quotient assertions and prime range. |
| [Taylor ranks](#taylor-ranks) | [Argument](../../claims/Yin_C_A0427_v1.md#argument) | Whole proof through (4)–(13), fixed words and normalizations, coefficient restriction, congruences, both cokernel estimates, characteristic change, filtrations and order of limits. |
| [Taylor ranks](#taylor-ranks) | [Sofic rank approximation](../literature/JZ19/Yin_U001.md#rank-and-approximation-definitions) | Theorem 1.3 and Corollary 1.4, right and left conventions, fixed complex matrices, stabilizer tests and marked limits. |
| [Taylor ranks](#taylor-ranks) | [Subgroup representation](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Coset decomposition and trace preservation on all supported matrices. |
| [Taylor ranks](#taylor-ranks) | [Affiliated supports](../../claims/Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) | Dimension of the kernel of projection on the higher jet image, by left and right supports. |
| [Taylor ranks](#taylor-ranks) | [BJZ24, arXiv v2](../../literature/pdf/BJZ24--arxiv-v2.pdf#page=4) | Lemma 3.2 and Claims 3.3–3.5 on pp. 4–6 as methodological sources and the boundary of the local adaptations. |
