---
author: Yin
---
# Independent review of the loss from summing individual carry contributions

## Finding

At 2027-01-01T07:46 UTC, an isolated agent for Yin reviewed the complete statement and argument of [C2891 v1](../../claims/Yin_C_A2891_v1.md#statement), including the interpretation in its opening paragraph.
The reviewer had no part in developing the proof and received only the fixed mathematics identified below, the review instructions and the applicable rules.
No prior findings, assessments, drafts or discussions of the proof were consulted.
I find the argument valid for (1)–(8) with the stated order of limits and the specified upstream results as inputs.

### Entropies and transfer of bounds

For fixed priorities the sum over the ordered carries in \(F_x\cap P_x\) is \(H(R_x\mid R_{P_x})-H(R_x\mid R_{P_x},C_{F_x\cap P_x})\).
The first term is \(\log q\) by the product law in C2872, also the value obtained with any finite residue past.
Increasing projections of the finite symbol indicators converge in \(L^2\), and bounded continuity on the probability simplex gives convergence of the conditional entropies for both exhaustions of the joint past.
The same argument gives the fixed-pair limit, bounded by both \(\log q\) and \(h\).

The limiting summands are measurable by finite approximation, nonnegative and covariant under right translation, so the exchange of roots in C1414 applies.
For a finite increasing list of later sites, each step ends with a conditioning field contained in the next starting field.
The starting field includes \(C_{P_y},R_{P_y},R_y\), and the last field is contained in the one with all residues and \(C_{P_y}\).
The sum of the entropy drops is therefore bounded by the difference in (1), even when there is no first site after \(y\).
Subtracting a fixed finite set of pairs before increasing that set proves (2) by nonnegativity.
The signed difference formula follows by expanding the two chain rules for the finite symbol \(C_y\), which also allows infinite \(Z\).

Writing \(L_q=(I_q-U_q+nc)+(U_q-D_q^\circ)-nc\) and bounding the middle term between zero and \(nh\) gives both signs and constants in (3).
Removing the kernel adds \(\nu\log q\) to \(J\), leaving the decreasing half log integral on positive singular values, with a common upper bound from the operator norm.
For (4), C2880 with \(p=1\) gives the half entropy change as a log one-norm ratio minus a log Hilbert norm.
The ratio is at most \(K_1(T)+q^{-1}\) on every direct sum and right coset, while the mean subtracted logarithm is at least \(J/n\) for each orthogonal prefix.
The lower bound in (3) then suffices for all prefixes at once.

The incidence estimate of C2865 separates the trace-one kernel of \(D\) from a complementary spectral interval bounded away from zero for every allowed \(r\).
Consequently the lift preserves the nullity and contributes \(2\mathcal P(B)\) plus an integral of mass \(rm\) between the stated logarithmic endpoints.
The choices \(d\le\|B\|_1^2\) and \(r\) large in terms of that bound suffice for the transfer, since the total absolute coefficient sum of the lift is at most \(mr(r+1)^2+(r+1)\|B\|_1^2\).
The right-coset restriction and direct product with a free group preserve the required trace law and torsion-free scope, respectively.

### Localization and earlier priorities

In the incidence forest, a finite set of columns has at least \(r-2\) times its size in rows with a single neighbor in that set, by subtracting the edge count from twice the neighbor count.
The reverse count on the actual support of \(Df\) gives the factor \(r-1\).
Removing at most \(d|\operatorname{supp}f|\) sites yields the asserted expansion, hence finite row independence by selfadjointness.
Avoiding finitely many vanishing hyperplanes realizes every finite portion of \(S(U)\) simultaneously, so the expansion bounds the whole union and then applies to each component separately because their radius-one neighborhoods are disjoint.
For the radius estimate each descendant step either finds \(Tf\) or advances a nonzero entry strictly down the tree by at most two site edges, allowing one change of the \(A\) coordinate.
Without a hit in \(p\) steps there are at least \((r-1)^p\) disjoint descendant subtrees, each forced by finite support to contain an output.
This proves the claimed radius including the last edge to \(U\).

The product Haar law allows expansion on finite cylinder characters.
A surviving frequency must have its image under \(T^*=T\) supported in \(N_1(U)\), since any outside nonzero integer frequency integrates to zero against a uniform input absent from \(W_U\).
Independence of the fractional parts preserves this restriction after taking residue bins.
The pairs of observations and local conditioned residues use disjoint inputs across components.
Their product law after conditioning implies that revealing \(R_x\) cannot affect the component of \(y\) through another component, even after conditioning separately on the specified carries in each one.
This proves the necessary common component, its density and the distance bound.
The finite residue calculation then uses only the rational cylinder probabilities of C2872.

If a branch missing \(U\) contained a nonzero input, a deepest such column would produce a nonzero output one generation farther down, outside \(N_1(U)\).
With that entire branch zero, the root entry survives at its own coordinate in the first generation, also outside \(N_1(U)\) since \(x\notin U\).
Thus all \(r\) disjoint branches must meet \(U\).
For a connecting component of size \(j\), a doubled spanning-tree walk gives at most \((\Delta^2)^{2(j-1)}\) possibilities.
The probability of at least \(\theta j\) early priorities is bounded by \(2^j v^{\theta j}\) for each fixed candidate, before any choice depending on the order.
Allowing \(j\) choices of \(y\) and entropy at most \(h\) proves (7).

### Size of the loss and scope of the example

At fixed \(v\), the carries with \(u_y\le v\) form an initial segment in every finite chain, so their total has a limit by the first conditional entropy calculation.
When \(2\Delta^4v^\theta<1\), (7) identifies this limit with the sum of their individual limits by exhaustion by balls.
Pairs at infinite distance contribute zero.
Thus beyond any fixed ball the limiting sum for \(u_y>v\) equals \(L_q\) plus the sum of the corresponding limiting pair contributions outside that ball, and is at least \(L_q\).
The distance bound in (6) applies pointwise to every allowed order-dependent replacement of bounded cardinality.

C1222 supplies invertible pencils with arbitrarily large \(-\mathcal P(B)/m\) and absolute row and column sums at most three.
The absolute row and column sums of the Gram matrix are at most nine, so \(r=12\) gives positive expansion and bounds the corresponding sums for the lift by \(156+9=165\).
The signed construction also fits because each nonroot column has eleven child rows for at most \(9+2\) terms per type.
The complementary integral is at most \(12m\log 165\), whereas the kernel summand contributes \(2\mathcal P(B)\).
Thus one may fix the invertible lift first and then one sufficiently large dyadic precision for (8).
For the unrestricted injective example in C1108 the integral is instead \(-\infty\), and (3) gives unbounded loss on its fixed lift.
The torsion-free examples allow the dimension to grow and decide neither finiteness at each torsion-free input nor the bound at fixed complexity in A0006 v2.

### Sources and limits

The cited fixed inputs supply the hypotheses and conclusions used in C2891.
I found no missing substantive source for the local deductions.
I checked applicability of the upstream mathematics at the indicated passages, taking those results as given, without a new audit of their proof chains or external references.
This finding covers C2891 alone and gives no completion finding for A0006.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2891 v1 statement](../../claims/Yin_C_A2891_v1.md#statement) | All quantifiers, conclusions (1)–(8), interpretation and limitations. |
| [Finding](#finding) | [C2891 v1 argument](../../claims/Yin_C_A2891_v1.md#argument) | Whole proof, including signed difference, lift, localization, priority restriction and examples. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace convention, group classes, fixed-input and complexity quantifiers. |
| [Finding](#finding) | [C2872 v1 statement](../../claims/Yin_C_A2872_v1.md#statement) | Noisy one-block specialization of (1)–(4). |
| [Finding](#finding) | [C2872 v1 argument](../../claims/Yin_C_A2872_v1.md#argument) | Product Haar law, rational probabilities and infinite-past entropy conventions. |
| [Finding](#finding) | [C1414 v1 diagonal traces](../../claims/Yin_C_A1414_v1.md#diagonal-traces-of-closed-paths) | Nonnegative right-translation transport between root types. |
| [Finding](#finding) | [C2880 v1 statement](../../claims/Yin_C_A2880_v1.md#statement) | Permitted words, extension, norms and entropy normalization. |
| [Finding](#finding) | [C2880 v1 argument](../../claims/Yin_C_A2880_v1.md#argument) | Column bound and (6)–(7) for positive regularization at each prefix. |
| [Finding](#finding) | [C2865 v1 statement](../../claims/Yin_C_A2865_v1.md#statement) | Incidence lift, spectral splitting and coefficient bound. |
| [Finding](#finding) | [C2865 v1 argument](../../claims/Yin_C_A2865_v1.md#argument) | Forest, incidence estimates, signed copies and Gram transfer at the asserted parameters. |
| [Finding](#finding) | [C1222 v1 statement](../../claims/Yin_C_A1222_v1.md#statement) | Sparse torsion-free invertible pencils and unbounded negative logarithm per coordinate. |
| [Finding](#finding) | [C1108 v1 statement](../../claims/Yin_C_A1108_v1.md#statement) | Unconditional injective example with divergent logarithm on the unrestricted group class. |
