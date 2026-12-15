---
author: Yin
---

# Independent review of collapsed cyclic subgroups in incidence group images

## Finding

At 2026-12-15T14:57 UTC I found parts 1–3 of [C644 v1](../../claims/Yin_C_A0644_v1.md#statement) established by its [argument](../../claims/Yin_C_A0644_v1.md#argument) in Git blob `20b386e12168b55000837f8f2122081880a6382e`.
I was an independent agent for Yin with no part in proof development.
In an isolated context I first reviewed [C643](Yin_R_A0594_v1.md#finding), then checked this fixed candidate, the two Task contracts and the necessary mathematical inputs.
No proposer dialogue, author defense or previous verdict on the candidates was provided.
I consulted the reviews of unchanged supporting claims after forming initial findings.
I also checked the corrected BJ26 source description and identified an earlier source for the Weyl trace formula.

### The two witnesses and the threshold

An image of \(K_v\) has order \(\ell^2,\ell\) or \(1\), according as the kernel has \(0,1\) or \(\ell+1\) lines.
Counting each incident line inside the original vertex group gives the exact identity
\[
 \ell^2\eta=m\ell^2-\sum_v r_v-(\ell-1)\sum_{f\in Z_\psi}w_f.
\]
This proves (5) with strict inequality and makes no assertion of a violation at equality.
Pushing the line partition forward counts elements with multiplicity even when two images coincide.
Every shared line sum cancels by the \(W_v\) equations, and summing those equations gives \(\ell=-1\) in the coefficient field since \(m>0\).
Thus division by \(\ell^2\) preserves the identity target in (1).
Equal fibres give exactly the averaging projections with traces \(1/|\psi(K_v)|\).

I checked [C464, (1)–(2)](../../claims/Yin_C_A0464_v1.md#statement) and [its elimination](../../claims/Yin_C_A0464_v1.md#integral-elimination) with [R406](Yin_R_A0406_v1.md#finding).
Use \(G=\psi(N)\), source projection \(\bigoplus_v Q_v I_{r_v}\) and target projection \(I_m\).
Rank-zero terms drop out and the sum of the ranks is at least \(m\) by the scalar identity.
Restriction of scalars multiplies both traces and both sizes by \(h\) and respects products because the projection entries reduce over the prime field.
The corner correction modulo \(p^k\) terminates after \(k\) terms and \(p^k\equiv1\bmod\ell^2\) clears the projection denominator in the integral block matrix.
The two pivots have logarithms \(kh\sum_v r_v\tau(Q_v)\log p\) and \(-khm\log p\), and the elimination shears have logarithm zero by sign conjugation and bounded multiplicativity.
This proves the asserted size, rational inverse and sign in (2).
In (3), the inverse of the common denominator modulo \(p\) restores \(I_{hm}\) after reduction.
The middle factor has range dimension \(h\sum_v r_v\tau(Q_v)\), an upper bound for the final rank by polar decomposition.
The kernel therefore has dimension at least \(h\eta\), and multiplying a putative affiliated left inverse identity on the right by the kernel projection gives a contradiction.
This refutes the invertibility clause of [evaluation faithfulness](../../tasks/Yin_T_A0008_v2.md#original-question) directly.
Right coset decomposition preserves both witnesses on passage from the image to \(B\).

### The two sets of finite data

For [JZ26 v1, pp. 8–11](../../literature/pdf/JZ26.pdf#page=8), Proposition 3.1 applies since distinct local lines meet trivially and the large examples have girth at least fourteen.
I checked the link counts and the distinction between local injectivity here and arbitrary images in (5).
[Theorem 3.6](../../literature/pdf/JZ26.pdf#page=14) gives \(W_v=-x_vx_v^{\mathsf T}\), of rank at most one, from interpolation with paired degree at most \(q-2\).
The full-line sums vanish and deleting the coordinate vectors gives total sum \(I_m\).
For fixed \(p\) and sufficiently large \(h\), [Proposition 4.1](../../literature/pdf/JZ26.pdf#page=21) is uniform for \(q\mid D_0\) and \(q^{100}\le D_0<q^{101}\), with \(n=1680\).
[Lemma 4.8](../../literature/pdf/JZ26.pdf#page=29) supplies \(D_0=\ell+1\) in precisely that range.
Then \(m\ge3q^n/D_0^2\) gives \(q^n-m<m\ell^2\).
I checked the stated bounds, the match of the two existence results and the construction of the matrices, accepting existence and developability at the [recorded source scope](../literature/JZ26/Yin_U001.md#the-matrix-identity-and-actual-parameters).
I did not reprove the probabilistic estimates, the prime distribution theorem or the general theory of complexes of groups.

For [Ope26a, pp. 5–7](../../literature/pdf/Ope26a.pdf#page=5), the local multiplication tables express exactly the colimit relations.
The vectors already have entries in the affine coordinate field, and \(-I_m=I_m\) there.
I checked [Theorem 5.1](../../literature/pdf/Ope26a.pdf#page=15) with [R406](Yin_R_A0406_v1.md#finding) for the existence and embedding inputs.
The bound \(|V|/m\le(\ell+1)^2/2-1\) is strictly below \(\ell^2\) by \((\ell-1)^2/2\).
Here the line length in (12) is the order of the coordinate field, independent of the later extension for characters.
In both examples the determinant and evaluation obstructions precede the extra groups used for scalar direct finiteness.

### Quotients and the common lines

The presentation is finite and [C643, (7)](../../claims/Yin_C_A0643_v1.md#a-kernel-in-the-upper-central-series) applies to it by the colimit calculation.
The intermediate vertex images surject onto the final ones, so positive \(\eta\) in the target implies positive \(\eta\) in the intermediate group satisfying \(D\), a contradiction.
For sofic covers, choose one map detecting each line outside the common kernel and take their finite product, using the trivial group for an empty list.
The product of the covering kernels \(M_i\) lies in the hypercenter of \(\prod_i E_i\) since each coordinate embeds there at its original ordinal level and finitely many levels have a maximum.
[C451](../../claims/Yin_C_A0451_v1.md#sofic-groups-and-arbitrary-conjugacy-classes) and [R393](Yin_R_A0393_v1.md#determinants-and-center) supply finite product soficity and the integral bound, with only finitely generated supports needed.
This gives a single map attaining exactly the common killed set, hence its weight bound and (12) since \(w_f\le q\) for the two indicated families.
For a fixed killed line, coordinate projections handle subgroups and products, and the finite list of relations holds simultaneously eventually in a marked limit or on an ultrafilter set in an algebraic ultraproduct.
The conclusion for arbitrary covers satisfying \(D\) is per map.

The [cover of C467](../../claims/Yin_C_A0467_v1.md#two-central-quotients) with [R408](Yin_R_A0408_v1.md#finding) has kernel \(\iota(\mathbb Z)\) central and embeds before quotienting in the product of the two residually finite groups in (3).
The two kernels intersect in \(z_R(\ker\epsilon)\), and finite reductions preserve the two actions, as required.
For BJ26 the needed facts are rational linearity of the covers and centrality of the integer translations.
I verified them directly in [BJ26 v1, p. 2](../../literature/pdf/BJ26.pdf#page=2), [Remark 2.3 and §3, pp. 6–7](../../literature/pdf/BJ26.pdf#page=6).
The Jacobi action is faithful by evaluating an affine action at zero and then reading its linear symplectic part.
[Malcev's theorem](../literature/Nic13/Yin_U001.md#nic13-u001) applies separately to each finitely generated subgroup, so finite products of separating quotients give the required sofic tests.

The [BJ26 source unit](../literature/BJ26/Yin_U001.md#bj26-u001) in blob `bcd34f41c62fe0867198fb80b787e5b6ddbc3c71` misstates the matrix description and scope.
On p. 2 the middle diagonal blocks \(B',B\) are independent members of \(\operatorname{SL}_3(A)\), and all starred blocks are arbitrary.
There is no Lie algebra restriction on the off-diagonal block.
Theorem A concerns the dyadic quotient, Theorem B gives a criterion, and Remark 2.3 treats prime \(\ell\).
The source does not establish that extension for every integer \(\ell\ge2\) in the cited passages.
At 2026-12-15T14:59 UTC I checked the corrected [two covers](../literature/BJ26/Yin_U001.md#the-two-covers) in blob `0d8a42ce9844d7458c76b41bfcec321f70bb4e7f` against those passages.
The revised unit restores the independent blocks, the prime restriction and both central kernels.
This resolves the source issue for C644, which uses neither nonsoficity nor hyperlinearity of these quotients.

### Unitary tuples and source scope

The image of the finitely generated group in a metric ultraproduct is countable.
For a surviving word, \(\operatorname{Re}z<1\) and \(|z|\le1\) give \(|(1+z)/2|<1\), even for a nontrivial scalar phase.
One fixed tensor power works for each finite list before choosing a coordinate, so telescoping retains the relator and multiplication tests.
Conversely regular microstates on an increasing sequence of word balls preserve exactly the surviving lines of the image.
Tensor products of the finitely many detecting maps again attain the minimum simultaneously.
Thus (13) is exact for this test and a strict inequality would yield a hyperlinear image with a negative integral logarithm.
I checked the [A0007 v4 convention](../../tasks/Yin_T_A0007_v4.md#contract) against [Ozawa, Proposition 7.1, pp. 23–24](../../literature/pdf/Oza04--arxiv-v2.pdf#page=23) and [Pestov, Theorem 8.5, p. 20](../../literature/pdf/Pes08.pdf#page=20).
These cover countable groups, whereas [Rădulescu, Proposition 2.5, p. 4](../../literature/pdf/Rad08.pdf#page=4) alone assumes infinite nontrivial conjugacy classes.

For the fixed finite presentation, the group of generating sequences separates nonidentity words in finitely generated linear coordinate images.
I checked [Nica, pp. 1 and 7](../../literature/pdf/Nic13--arxiv-v1.pdf#page=1) for the theorem and congruence argument, accepting the underlying commutative algebra.
A common finite central height passes to the sequence group by testing iterated commutators.
Each fixed element of the relator normal closure is a finite product of conjugates tending to the identity, so the metric map factors through the asserted quotient.
Under a uniform projective gap the finitely many relations are eventually scalar.
Choosing scalar roots near one corrects the powers, and each incident scalar commutator is then an \(\ell\)-th root of unity converging to one.
The remaining local words have the same discrete constraint after commutation, proving the correction on the same spaces.

The Weyl trace calculation agrees with [Prasad, arXiv:0903.1486v1, Lemma 3.2 and §§4–6, pp. 3–5](https://arxiv.org/pdf/0903.1486#page=3), in particular [Theorem 6.2](https://arxiv.org/pdf/0903.1486#page=5).
For any finite abelian \(A\), the candidate uses the same \(T_aM_\chi\), and conjugation by \(u\) fixes the scalar center so that \(u\) implements (5.1) there.
The sum of phases on the fixed labels equals \(|\operatorname{Tr}u|^2\) before division by \(|A|^2\).
A nontrivial label action fixes at most half the labels, and a nontrivial phase character for the identity action sums to zero.
Trivial action with trivial character forces scalarity by the matrix basis.
Minimizing over scalar phases therefore gives squared distance at least \(2-\sqrt2\) for every nonscalar normalizer.
Prasad supplies attribution for the independently justified trace formula and should be cited in the candidate.
I checked the [ST26](https://arxiv.org/abs/2610.24836v1), [MD26](https://arxiv.org/abs/2611.04599v1) and [Lee–Miasnikov](https://arxiv.org/abs/2612.02155) abstracts only for the stated comparison.
These checks do not address priority, unrestricted hyperlinearity, stable finiteness of the original group or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0644_v1.md#statement) | All three parts, strict thresholds, witness sizes, two families, simultaneous and per-map conclusions, unitary criterion and exclusions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0644_v1.md#argument) | Whole proof including (1)–(5), (12)–(13), application of (7), finite presentations, source qualifications, projective correction and the Weyl calculation. |
| [Finding](#finding) | [C464](../../claims/Yin_C_A0464_v1.md#statement) | Corner comparison, scalar restriction, inverse and logarithm, characteristic-two strict inequality. |
| [Finding](#finding) | [C643](../../claims/Yin_C_A0643_v1.md#statement) | Finite diagram vanishing and factorization for the full hypercenter. |
| [Finding](#finding) | [C451](../../claims/Yin_C_A0451_v1.md#sofic-groups-and-arbitrary-conjugacy-classes) | Sofic products and determinant bound. |
| [Finding](#finding) | [C467](../../claims/Yin_C_A0467_v1.md#two-central-quotients) | Central quotient of the residually finite cover only. |
| [Finding](#finding) | [JZ26](../literature/JZ26/Yin_U001.md#the-matrix-identity-and-actual-parameters) | Local embeddings, matrix hypotheses, uniform existence parameters and scope of external inputs. |
| [Finding](#finding) | [Ope26a](../literature/Ope26a/Yin_U001.md#local-to-global-group-construction-and-packing) | Colimit, line sums, local embeddings and actual strict size inequality. |
| [Finding](#finding) | [BJ26](../literature/BJ26/Yin_U001.md#the-two-covers) | Corrected rational covers and integer central subgroups checked against pp. 2, 6–7. |
| [Finding](#finding) | [Nic13](../literature/Nic13/Yin_U001.md#nic13-u001) | Finitely generated linear images over rational and complex fields. |
| [Finding](#finding) | [Hyperlinearity](../../tasks/Yin_T_A0007_v4.md#contract) | Countable image, normalized Hilbert–Schmidt tests and trace amplification. |
