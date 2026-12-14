---
author: Yin
---

# Independent review of coefficient recovery from large commutator images

## Finding

At 2026-12-14T14:19 UTC I independently reviewed for Yin the entire [C615 v1 candidate](../../claims/Yin_C_A0615_v1.md#decision-initial) of 2026-12-14T14:14 UTC.
Its unfiltered Git blob was `4ae8a03d544deced4fa20f93aae13a509b531974`.
I worked in a separate agent context and took no part in developing the proof.
I received the locator, hash and scope without development dialogue, author defenses or prior findings on the candidate.
I formed my findings from the candidate, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract), the project arguments and the Hungerford source unit before consulting the supporting project reviews and R508 as a format example.
I then compared the original passages listed below.

**The argument proves parts 1–3, the necessary subgroup condition for a nonzero kernel and injectivity for full finitary upper unitriangular radicals at the specified prime.**
The precision for full unitriangular groups is uniform in their size.
The application assumes only \(D(G)\) among determinant bounds on powers.
It gives no realization of the indicated radical, estimate for arbitrary finite \(p\)-groups or resolution of the general lower bounds in A0006.

### Characters and precision

The divergent envelope permits the uniform cost of C601 (5) for arbitrary maps, including repeated values.
C612 preserves the integer counts by replacing each finite valuation by its floor and restoring the original coefficient at the end.
Thus \(D(q)\ge0\) is independent of the field level, group and representation.
All data of any one such filter lie in a finite level.

The group \(\Gamma\) is divisible since \(p\)-th roots exist there and powers prime to \(p\) act bijectively.
Extension and the \(p\) possible twists at each index \(p\) give the asserted dual orders and restriction probabilities.
A faithful character on each cyclic subgroup extends, so the evaluation map to the double dual is injective and hence surjective.

If every Fourier sum in (6) had valuation at least \(\ell\), weighting by the coefficients in (5) would leave valuation at least \(a\).
All terms except \(b_1\) after regrouping also have valuation at least \(a\), a contradiction.
Truncation changes values by terms of valuation at least \(\ell\).
Division by a value of minimum valuation makes the whole translation matrix integral and at least one entry a unit.
Each retained \(t\) contributes a scalar multiple of the outer product of \((\lambda(t))_\lambda\) with itself before reduction.
All minors of size \(N(\ell)+1\) therefore vanish after common scaling and reduction, even if the scaled summands individually have denominators.
No column of the reduced matrix is zero since each column permutes the same nonzero function.
A row basis chosen from translates covers every column, giving \(N(\ell)|\operatorname{supp}P_0|\ge|\widehat B|\).
This checks directly the argument drawn from C614 without using its determinant bounds.

For (7), the prefactor is integral and on \(\rho(g)V_0\) contributes the scalar \(p^{D(q)}W(\lambda_g/\lambda)\).
After division the terms with unequal characters preserve \(\Lambda\) separately.
The remaining terms preserve \(V_0\) and their sum preserves \(\Lambda\cap V_0\).
The bounded algebra applied to a coordinate lattice spans a full stable lattice since its matrices are uniformly bounded combinations of finitely many matrices and it contains the identity.
An adapted basis gives both bounds for the intersection without needing a projection preserving the lattice.

### Finite groups

Left translation moves any offending coefficient to the identity and leaves the generated algebra unchanged by multiplication back.
The stabilizer event for \(g\) is precisely annihilation of \([g,B]\).
The union over the translated visible labels outside \(L\) has probability strictly below \(N(k_*)/R=1/N(\ell)\), including the empty union.
Hence (6) supplies one character with both properties.
The full stabilizer can extend outside \(L\), but every visible stabilizing label lies in \(J\).

For each representation of \(J\) in the proof, induction places \(V_0\) at the identity coset and gives the scalar \(\lambda(g^{-1}tg)\) there after transport by \(g\).
Scaling from \(k\) to \(k_*\) and discarding the tail costs only integral operations.
The omitted part on \(J\) is also integral at \(q\le k_*\).
The filter depends on \(\lambda\) and the labels, so the lattice conclusion holds for every required representation at every sufficiently large field level.
In C612 take both the ambient and normal groups to be \(J/\ker\lambda\) and the central subgroup to be \(B/\ker\lambda\).
The conjugation image is a \(p\)-group, the index is one and \(J/B\) embeds in \(L/B\).
Each coset sum below precision \(j\) uses a distinct original term below \(j\).
Consequently \(q=k_d(\ell)\) forces the identity coset sum to have valuation at least \(\ell\), contradicting the choice of \(\lambda\).

For the rectangular subgroup, projecting \(AXD^{-1}-X\) to row \(i\) on inputs confined to row \(j\) gives the surjection \(X_j\mapsto A_{ij}X_jD^{-1}\) when \(A_{ij}\ne0\) off the diagonal.
If \(A=I\) the analogous column map multiplies by a nonzero off-diagonal entry of \(D^{-1}\).
The smaller of the two dimensions is \(u\), and replacing the automorphism by its inverse preserves the image order.
Only finitely many \(n\) have \(p^u\le R\).
On those groups the regular trace in a stable lattice gives \(v(b_g)\ge k-n(n-1)/2\) by translation, including the trivial group.

### Restriction through finite quotients

For automorphisms of \(B_i\) in additive notation, \(AB-I=A(B-I)+(A-I)\) bounds the image order by the product of the two orders.
Inversion and conjugation preserve those orders, proving normality in (3).
At \(l=f(q)\), local finiteness and eventual injection preserve the whole subgroup generated by \(H,E_l\).
Discarding the integral tail before passing to the quotient prevents collisions there from changing any selected coefficient.
Summing on quotient fibres preserves the lower valuation bound for all products.

Each \(h\in H\) has fixed subgroup of uniformly bounded index in \(B_i\).
The finite intersection and its finitely many conjugates thus give a common bound for \([B_i:C'_i]\).
For each \(g\in E_l\setminus M\), restriction of its commutator homomorphism loses at most this factor in image order.
The inclusion \(C'_i\le gC_i g^{-1}\) puts \(g^{-1}C'_ig\) inside \(C_i\), so \(D_{i,g}\le C_i\).
The sum of the reciprocal image orders is eventually less than \(1/|H|\).
Every prescribed restriction to \(Z\) occupies at least this fraction of the dual of \(C_i\), so one index \(i\) works for all \(\chi\), even though \(Z\) can vary with \(i\).

Agreement on \(Z\) makes the commuting actions on \(HC_i\) well defined.
In the induced space the character ratio on \(C'_i\) is nontrivial precisely for the visible labels outside \(H\).
Thus (7) isolates the terms of \(H\), and the rest of \(b_H\) is integral at precision \(q\).
The central \(Z\) acts by commuting diagonalizable matrices over one sufficiently large cyclotomic level.
The finite direct sum of the lattices on its character spaces is full in the regular representation.
The lattice contains a fixed nonzero scalar multiple of the identity basis vector.
Applying the algebra to this vector gives a uniform lower bound on all coefficient valuations since the lattice is bounded and the extended valuation restricts to the original one.
All terms on \(H\setminus F\) have valuation at least \(q\), giving the asserted test for each prescribed \(F\).

### Minimality and nilpotency class

In reverse inclusion the nonempty chains have upper bounds by intersection since at each precision one member excludes all the finitely many unwanted labels.
The original group supplies the starting member.
The subgroup generated by the nonzero labels retains all the tests, proving countability by minimality.
On a finite \(V\) the regular trace would give \(v(b_1)\ge k-v_p(|V|)\) for every \(k\), contradicting \(b_1\ne0\).
Failure of (4) permits taking \(H_{i+1}\) to contain \(F_i\) and the next enumerated element, retaining eventual injection and image order greater than \(p^i\) for the chosen \(g\).
Each sequence of positive integers has an infinite constant subsequence or tends to infinity if every value occurs only finitely often.
Diagonal selection preserves the earlier alternatives and excludes \(g\) from \(M\), contradicting minimality by part 2.

For a finite \(p\)-group the fixed coset argument applies to \(C_F(B)/B\), since a nonidentity fixed coset would enlarge the normal abelian subgroup.
Lifting fixed subgroups from successive quotients by the same orbit count gives a flag with factors of order \(p\) on which \(F\) acts trivially.
Each nonzero output of a difference operator has strictly smaller height than its input.
The heights attained by \(\operatorname{im}T_g\) are the jumps of its intersections with the flag, at most \(r_g\) by (4) with trivial \(K\).
Conjugation preserves this set of heights, so a nonzero product of \(r_g+1\) such operators would give too many distinct heights.
Thus \(J^{r_g+1}=0\).
Since \([1+J^j,1+J]\subseteq1+J^{j+1}\), one gets \(\gamma_{r_g+1}(P)\le C_F(B)=B\).
Then \(\gamma_{r_g+1+j}(P)\le J^jB\) for \(j\ge1\), giving \(\gamma_{2r_g+2}(P)=1\), including \(r_g=0\).
Any finite list of conjugate products lies in one such \(P\), so the same commutator identity holds in the full normal closure.

### Application and sources

The normalized inverse in C587 uses at most \(j-1\) inner labels and two outer ones modulo \(p^j\).
Hence C597 (7) gives a divergent reciprocal sum by harmonic comparison on each coset.
The lift of \(t^{-1}x\) in C604 (1) can vanish on \(S\setminus F\).
By C604 (2) for the identity quotient, the \(\mathbb Z_p\)-span of the intersection ring contains \(\mathbb Z_pF\) and lies in \(|F|^{-1}\mathbb Z_pF\).
Changing the lift to the actual translated coefficients adds an integral term at the chosen scale.
This proves (1) for every required \(F\), and choosing \(x_t\ne0\) gives the obstruction.
For a full finitary unitriangular radical the precision can be fixed before taking the finite ordered set of indices supporting \(E_k\).
The full group on those indices is available inside \(S\), so the resulting bound at every \(a\) kills \(x_t\) for each \(t\).

I checked and accept Hungerford's statement of Zorn's lemma, the orbit count and the divisible group extension lemma for the uses above.
I read the proofs of the latter two in the retained printing.
Robinson's nilpotent centralizer result matches the finite \(p\)-group case and supplies attribution for the calculation proved here.
In Berrick and Downey I checked Proposition 1.1 and (3.2).
For the rational order an intermediate index gives the elementary commutator with sign \(+a\) since \(E_{ik}E_{kj}=E_{ij}\) and the reverse product is zero.
Eliminating successive superdiagonals writes each finitary element as a product of transvections.
The commutator identity in the full group on the rationals therefore proves its perfection and hence triviality of all its solvable images.

Restoring the original selectors and omitting subsequent decisions in memory reproduced the reviewed candidate hashes for C587, C597, C600, C601, C604 and C612.
I used the existing reviews below for unchanged inputs at their indicated scopes without auditing all underlying source proofs anew.
I found no unresolved mathematical dependency or source attribution issue for these uses.
This review makes no novelty judgment or Task completion decision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0615_v1.md#decision-initial) | Open decision of 2026-12-14T14:14 UTC and the selected inputs at their actual uses. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0615_v1.md#statement) | All assumptions, parts 1–3, the kernel obstruction, full unitriangular radicals and the rational example. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0615_v1.md#argument) | Whole proof including (5)–(7), the finite estimate, both induced representations, restriction through quotients, the class bound and the application. |
| [Finding](#finding) | [C612](../../claims/Yin_C_A0612_v1.md#character-selection-and-the-induction-assertion) | Uniform character choice, lattice construction and central character implication with index one as in [R562](Yin_R_A0562_v1.md#finding). |
| [Finding](#finding) | [C612 induction](../../claims/Yin_C_A0612_v1.md#passing-to-a-character-stabilizer) | Induced action, the scalar calculation in (8) and the fixed coset argument. |
| [Finding](#finding) | [C601](../../claims/Yin_C_A0601_v1.md#a-cost-independent-of-the-finite-group) | Uniform costs in (5) for arbitrary maps as in [R549](Yin_R_A0549_v1.md#finding). |
| [Finding](#finding) | [Hungerford extension](../literature/Hun74/Yin_U003.md#proof-audit) | IV.3.9, [pp. 195–196](../../literature/pdf/Hun74.pdf#page=221), for restriction and extension of finite characters. |
| [Finding](#finding) | [Hungerford orbits](../../literature/pdf/Hun74.pdf#page=119) | II.5.1–3, p. 93, for the finite group action, fixed points and factors of order p. |
| [Finding](#finding) | [Hungerford, Zorn's lemma](../../literature/pdf/Hun74.pdf#page=39) | Printed p. 13 for reverse inclusion on the subgroups satisfying (1). |
| [Finding](#finding) | [Robinson](../../literature/pdf/Rob96.pdf#page=146) | Second edition, 5.2.3, p. 129 and [5.1.3](../../literature/pdf/Rob96.pdf#page=139), p. 122, for the centralizer of a maximal normal abelian subgroup. |
| [Finding](#finding) | [C604](../../claims/Yin_C_A0604_v1.md#the-determinant-bound-and-finite-subgroups) | Lift (1) and finite lattice bound (2) on the radical under the single group hypothesis as in [R553](Yin_R_A0553_v1.md#finding). |
| [Finding](#finding) | [C597 support](../../claims/Yin_C_A0597_v1.md#support-of-a-rational-expression-and-the-normal-subgroup) | Word count (7) for a single expression and restriction to one coset as in [R545](Yin_R_A0545_v1.md#finding). |
| [Finding](#finding) | [C597 valuations](../../claims/Yin_C_A0597_v1.md#valuations-and-distributed-zeros) | Compatible cyclotomic valuations and discrete levels. |
| [Finding](#finding) | [C587](../../claims/Yin_C_A0587_v1.md#two-evaluations-of-an-inverse) | Well-defined homomorphism and [normalization](../../claims/Yin_C_A0587_v1.md#rational-operations-and-powers-of-a-prime) under the single determinant assumption as in [R533](Yin_R_A0533_v1.md#finding). |
| [Finding](#finding) | [C600 example](../../claims/Yin_C_A0600_v1.md#what-local-finiteness-allows) | Perfection for the rational order as in [R548](Yin_R_A0548_v1.md#finding). |
| [Finding](#finding) | [Berrick and Downey](../../literature/pdf/BD84.pdf#page=1) | Proposition 1.1, p. 249 and [equation (3.2)](../../literature/pdf/BD84.pdf#page=5), p. 253, for density and the ordered commutator. |
| [Finding](#finding) | [C600 chain](../../claims/Yin_C_A0600_v1.md#passage-to-perfect-subgroups) | Intersection at finite precision and minimality for the single test here. |
| [Finding](#finding) | [C614](../../claims/Yin_C_A0614_v1.md#a-lower-bound-from-translates) | The support union argument only, checked directly at blob `b3bdb5025cf3335b106c5ed6d7b5c8bc83f9488c`. |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Omitted-zero convention, sum trace and limits relative to the general questions. |
