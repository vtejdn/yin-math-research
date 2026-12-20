---
author: Yin
---

# Sharp ranks for free substitutions and simultaneous maxima in a factor

## Finding

At 2026-12-20T15:37 UTC I independently reviewed for Yin the entire statement and argument of [C976 v1 registered at 2026-12-20T15:33 UTC](../../claims/Yin_C_A0976_v1.md#decision-initial).
I was the isolated reviewing agent and did not participate in proof development.
I received the fixed claim, its mathematical inputs, the applicable rules and human requirements, with [A0009](../../tasks/Yin_T_A0009_v1.md#contract) for scope.
I formed my initial findings from the claim and its inputs before checking the applicable reviews of those inputs.
I received no earlier verdict on C976, proposer discussion or defense.

The proof establishes the bound for all affiliated substitutions in finite tracial extensions, attainment of the minimum, both free equalities and simultaneous equality in each specified factor domain.
I found no mathematical gap.
The list generating the coefficient ring is fixed before the choice of tuple.
The result concerns the stated pencils with coefficients on the left and gives no completion assessment for A0009.

### Ranks on affiliated columns

Write \(U'\) for the current affiliated ring and \({\rm t}\) for the summed matrix trace.
The identities \(T^\dagger T=I-P\) and \(TT^\dagger=I-Q\) in [C837](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns) identify the exact image on columns with \((I-Q)(U')^a\), even when the Hilbert space range is not closed.
Polar decomposition identifies the traces of the initial and final projections.
For the restriction to a projection summand \(F\), the initial support of \(TF\) is \(F\) minus the kernel projection within that summand, giving dimension additivity there as well.

The diagonal variables commute with \(e_V\), so the image on its summand lies in the sum of the coefficient images and the complementary summand contributes at most \(b-\dim V\).
Trace preservation keeps the coefficient ranks unchanged by spectral calculus.
For the [common weight in C397](../../claims/Yin_C_A0397_v1.md#graph-of-the-free-translations), \(B^{-1}=I_a+YY^*\) in the affiliated ring and \(\|BY\|\le\sup_{x\ge0}x/(1+x^2)=1/2\).
The same invertible left action preserves every trial rank and every evaluation rank.
The support construction of C837 gives matrix regularity, and the three terms of [C417, (8)](../../claims/Yin_C_A0417_v1.md#operations-and-limits) bound the rank distance of relative inverses by three times the original distance.
These identities use no group assumption, so \(B\) and subsequent finite joins stay over \(E\) in the factor case.

Write the remainder of the variation as \(tR(t)\) with \(R(t)\to0\) in measure.
The rescaling on the right has inverse \(I-P+tP\), and the rescaled product is
\[
 T+DP+t(D+R(t))(I-P)+R(t)P .
\]
The last two terms tend to zero by [FK86](../literature/FK86/Yin_U001.md#measure-topology-interface).
The two summands of the input give the full images of \(T\) and \(DP\) independently.
On their sum the projection \(Q\) has kernel \(\operatorname{im} T\) and image \(\operatorname{im}(QDP)\).
By the [C973 cutoff](../../claims/Yin_C_A0973_v1.md#the-rank-closure-as-a-borel-set), intersecting the limit's singular subspace for \([\delta,M]\) with an error cut at \(\delta/2\) costs at most the discarded trace and excludes the approximant's kernel.
Exhaustion gives lower semicontinuity, hence \(\operatorname{rk}T+\operatorname{rk}QDP\le\operatorname{rk}T\).
Faithfulness gives (2).
It also gives \(P\le e_V\) exactly when \(\operatorname{Tr}((I-e_V)\bar P)=0\), equivalently \(\operatorname{ran}\bar P\subseteq V\).

### Simultaneous substitutions in the factor

A \(\mathrm{II}_1\) factor is diffuse, so [C975](../../claims/Yin_C_A0975_v1.md#maximizing-all-ranks-at-once) applies in each of the six stated choices of domain and topology.
I checked its argument and [R933](Yin_R_A0933_v1.md#finding) for the order of quantifiers.
The exceptional set of real perturbation parameters is fixed before inserting the scalar slots, since one can retain joint algebraic independence after deleting at most \(p\) coordinates over the field enlarged by \(p\) parameters.
The two deletions cost at most \(2Cp\delta\), uniformly on each compact parameter ball.
The countable intersection thus handles all scalar slots, the projected systems for regular coefficients add a constant witness dimension, and the sum of the coefficient rank errors with multiplicities bounds the approximation error uniformly in the tuple.
The Cayley inverse equations have unique outputs and the norm dense set of unitary maximizers lies in the countable open conditions for both unitary topologies.
Consequently the same tuple works for all later choices of coefficients in the fixed \(E\).

The additive paths stay in the indicated domains, and the unitary path has derivative \(iDX_i\).
The respective directions span \(\mathcal M\) over \(\mathbb C\), since every bounded element is a complex linear combination of selfadjoints and right multiplication by \(X_i\) is bijective in the unitary case.
Thus (2) annihilates each simultaneous unitary conjugate of \(P\) after multiplication by \(QY_i\).
For [C911's averaging argument](../../claims/Yin_C_A0911_v1.md#averaging-in-the-predual), the least norm element in the closed convex hull in matrix \(L^2\) is fixed under all diagonal conjugations.
A weak-star cluster point of the uniformly bounded averages agrees with it by testing against bounded matrices.
Hence its entries are central and their traces identify them with \(\bar P\) in a factor.
The weighted \(QY_i\) is bounded, so the annihilation passes to this \(L^2\) limit.
The support of \(\bar P\) is \(e_{V(P)}\), proving (3).

### Free substitutions

The tracial free product over the scalars in [C839](../../claims/Yin_C_A0839_v1.md#gluing-the-tracial-data) allows an extra standard semicircular free from the whole original algebra.
Regrouping reduced words gives freeness of a single Haar letter from the other letters, the coefficients and this new variable together.
For \(u=\exp(its)\), the two sign reversals in products of \(uX_i\) and \(X_i^*u^*\) leave a centered separator \(d\) or \(u^*du\).
Scalar terms at equal signs merge only equal signs, preserving nonzero powers.
This checks the [C_F0265 argument](../../claims/Yin_C_F0265_v1.md#removing-the-cutoff-on-the-target-polynomial-core) for a possibly noncommutative base, including pure powers and the reduction of noncyclic tests by centering the end product.
For the semicircular rotation the changed row is a unit vector orthogonal to the unchanged rows, so every pairing contraction in [C844](../../claims/Yin_C_A0844_v1.md#free-and-coupled-examples) is unchanged.
The enlarged semicircular algebra is free from \(\mathcal M\).

The bounded Gram matrices therefore have the same moments along each path.
Polynomial approximation on a common bounded spectral interval gives equality of the traces of the regularized inverses for each positive parameter, and their limit gives the kernel trace.
The derivatives in (2) have the indicated order \(isX_i\) and \(s\).
In the product with the adjoint, \(P^2=P\) leaves the middle entries \(s vP_{jl}v^*s\).
Testing \(sas\) against \(d\in\mathcal N\) gives \(\tau(d)\tau(a)\) by freeness and unit variance.
Bimodularity and \(\tau(vP_{jl}v^*)=\tau(P_{jl})\) therefore give \(QY_i\bar P Y_i^*Q=0\).
This forces \(QY_i\bar P^{1/2}=0\), giving the same (3) without factoriality.

### Compression and dimensions

At every step \(e_{V_k}\) is numerical and the join is the range support of the horizontal concatenation of the nonconstant restricted coefficients.
This places the join in the original coefficient algebra in the free cases and over \(E\) in the factor case.
It can be held fixed in the next variation by joint law preservation or the simultaneous quantifiers above.
From \(W_k\le I-Q\) one has \(QT_k=0\) and \(Q(I-W_k)=Q\).
Thus left multiplication of (3) for \(T_k\) by \(Q\) gives \(W_{k+1}\le I-Q\).
Starting with \(0\le W_1\), increasing \(W_k\) enlarges the inverse image under \(T\), its smallest scalar support and the next join.
There are at most \(b\) strict scalar increases, and equality of successive supports forces equality of the next two joins.

At stationarity \(P'\le e_V\).
For \(w\in W(U')^a\), \(T^\dagger w\) belongs to \(P'(U')^b\) and maps to \(w\).
The kernel on this summand is \(P(U')^b\), so \({\rm t}(P')={\rm t}(P)+{\rm t}(W)\).
Projection off \(W\) on the sum of all restricted coefficient images has kernel \(W(U')^a\) and leaves precisely the image of \((I-W)Y_0 e_V\).
On \(e_V(U')^b\) the latter map agrees with \((I-W)T\), so its rank is \(\dim V-{\rm t}(P')\).
The trial value is consequently \(b-{\rm t}(P)\), also for zero kernel, zero pencil or full output support.
Existence of a free substitution supplies attainment for arbitrary \(\mathcal M\), and the internal maximizing tuples give the same maximum in the factor domains as over all extensions.

### Source coverage

I found the source identifications adequate at these uses.
I checked the applicable input findings [R339](Yin_R_A0339_v1.md#strict-free-rank), [R359](Yin_R_A0359_v1.md#rank-filtrations), [R791](Yin_R_A0791_v1.md#finding), [R931](Yin_R_A0931_v1.md#finding) and R933 for the rank operations and simultaneous substitutions.
For the averaging, free product, pairing law and Haar calculation I checked [R868](Yin_R_A0868_v1.md#finding), [R793](Yin_R_A0793_v1.md#finding), [R798](Yin_R_A0798_v1.md#finding) and [R_F0274](Yin_R_F0274_v1.md#finding) at the indicated scopes.
I accepted FK86, Sections 1.2 and 1.4–1.5, for finite traces including matrix amplifications, and [JZ19, Propositions 3.2 and 3.4](../literature/JZ19/Yin_U001.md#regular-closure-definitions) for relative inverses and regular generation in the proper regular affiliated ring.
I used the recorded source inspections without a new audit of the original external proofs.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0976_v1.md#statement) | All rectangular sizes, affiliated coefficients and extensions, attainment, both free laws and simultaneous maxima in every indicated factor domain for a fixed generating list. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0976_v1.md#argument) | Whole proof including the upper bound, weighting, measure variation, averaging, free rotations, covariance, compressed coefficient choices, stabilization and both dimension calculations. |
| [Finding](#finding) | [C975](../../claims/Yin_C_A0975_v1.md#maximizing-all-ranks-at-once) | Common maximizing tuples over the fixed rank closure in all specified domains and topologies. |
| [Finding](#finding) | [C973](../../claims/Yin_C_A0973_v1.md#the-rank-closure-as-a-borel-set) | Rank lower semicontinuity for convergence in measure. |
| [Finding](#finding) | [C417](../../claims/Yin_C_A0417_v1.md#operations-and-limits) | Matrix regularity and rank continuity of relative inverses and supports. |
| [Finding](#finding) | [C837](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Column images, finite joins, support inverses and dimension additivity. |
| [Finding](#finding) | [C839](../../claims/Yin_C_A0839_v1.md#gluing-the-tracial-data) | Scalar tracial free product, reduced words and trace-preserving expectation. |
| [Finding](#finding) | [C844](../../claims/Yin_C_A0844_v1.md#free-and-coupled-examples) | Noncrossing pairing moments and freeness. |
| [Finding](#finding) | [FK86](../literature/FK86/Yin_U001.md#measure-topology-interface) | Measure topology and continuity of the affiliated operations. |
| [Finding](#finding) | [C397](../../claims/Yin_C_A0397_v1.md#decision-reviewed-strict-free-rank) | Group predecessor and common bounded weighting only. |
| [Finding](#finding) | [C911](../../claims/Yin_C_A0911_v1.md#averaging-in-the-predual) | Convex averaging argument on a finite matrix of bounded entries. |
| [Finding](#finding) | [C_F0265](../../claims/Yin_C_F0265_v1.md#removing-the-cutoff-on-the-target-polynomial-core) | Centered words for multiplication of a free Haar letter by a base unitary. |
