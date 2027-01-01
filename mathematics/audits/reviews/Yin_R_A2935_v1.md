---
author: Yin
---

# Independent review of subdivision, short tests and the two examples in C2945 v1

## Finding

At 2027-01-01T19:33 UTC an isolated agent for Yin reviewed the complete [statement](../../claims/Yin_C_A2945_v1.md#statement) and [argument](../../claims/Yin_C_A2945_v1.md#argument) of C2945 v1.
The reviewer had no part in developing the proof and received the fixed mathematics, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the necessary input references without the development discussion, assessment or prior findings on the claim.
The argument proves the statement, with the positive logarithmic tails and the quantifiers specified below.
I found no missing mathematical step or unresolved source use at this scope.

### Relative inverses and parts

The singular tails use the sum trace, so adjoining an identity summand adds nothing for \(s\ge0\).
The [directed inequalities in C1312](../../claims/Yin_C_A1312_v1.md#comparing-without-a-change-of-scale) apply to rectangular affiliated products and sums by [C1192 (4)](../../claims/Yin_C_A1192_v1.md#expansion-in-a-positive-direction), including the truncation argument there.
They control each direction separately even for infinite total costs.
In (1) the two shears multiply out with the sign \(-CU\), as in [C2852](../../claims/Yin_C_A2852_v1.md#two-copies-and-a-bound-on-the-rank).
The \(C\) and identity entries extend the tree by two edges for each new pair of vertices.
The number of pairs and the norms of the shears and their inverses are bounded by the original size and coefficient bounds.

Writing \(D_B=B\oplus I\), one has \(Y_0 A=R_0^{-1}(D_B^\dagger D_B)R_0\) and \(A Y_0=L_0(D_B D_B^\dagger)L_0^{-1}\).
These are bounded, and the two reflexive inverse identities give both factorizations through \(Y\) and \(Y_0\), without assuming that either similarity preserves orthogonality.
Polar decomposition gives the claimed equality of tails of \(P^{-1}\) and \(Y\) for \(s\ge0\).
On the kernel the extra singular value of \(P^{-1}\) is one, so this equality need not extend to negative \(s\).

Deleting an old row restricts \(C\), and deleting an old column restricts \(U\).
A split distributes the respective entries of these blocks and of \(B-CU\) according to the original edges.
Elimination thus gives the corresponding deletion or split of \(B\) plus the identity.
Only these smaller inputs use [minimality](../../claims/Yin_C_A1311_v1.md#two-choices-of-a-smallest-failure).
In [C1311 (5)](../../claims/Yin_C_A1311_v1.md#deleting-a-row) the complementary component has bounded \(J\) by the deletion estimate, and the coefficient of the selected column then has bounded \(J\) as well.
For a split, the inclusion of kernels makes \((A')^\dagger A'\) the identity on the range of \(Y\).
Subtracting the tested part from the whole row recovers the other part, exactly as in [C1312](../../claims/Yin_C_A1312_v1.md#deletion-and-splitting).
Adjoints preserve the positive tails.
The two displayed new-coordinate identities have contraction errors and invertible single-term multipliers with bounded inverses, accounting also for all proper parts at new vertices.

### Translations

A noncentral \(s\) fails to commute with at least one mark \(t\).
The coefficient \(st-ts=st(1-t^{-1}s^{-1}ts)\) in (4) has an inverse of uniformly bounded \(J\) by the Haar law of the infinite-order commutator.
Solving (4) costs this bound also on the contraction error.
Consequently \(E(Y,AsY)\) is bounded by the old-row comparison.
The contractions \(AP^{-1}\) and \(PY\) give \(E(AsY,PsP^{-1})=0\), while bounded \(P\) gives the reverse comparison to \(P^{-1}\).
For the arbitrary input the entire old block replaces the selected row since the remaining block differs from \(UY_1\) by a contraction.
The cost \(J((st-ts)^{-1})\) is then multiplied by the bounded column count.
Central elements commute with \(P\).
The [amenable bound in C2915](../../claims/Yin_C_A2915_v1.md#elementary-comparisons-and-the-common-cutoff) applies to abelian groups by the [finite permutation approximation](../../claims/Yin_C_A2778_v1.md#coefficient-bounds-and-tests) and [integral determinant bound](../../claims/Yin_C_A0451_v1.md#sofic-groups-and-arbitrary-conjugacy-classes).
The comparison with [C2915 (3)](../../claims/Yin_C_A2915_v1.md#consequences-at-the-same-cutoff) concerns the changed matrix only.

### Short replacements

Under integral ranks, [C1311](../../claims/Yin_C_A1311_v1.md#deleting-a-row) gives the square inverse used in (5).
For [C1312's short tests](../../claims/Yin_C_A1312_v1.md#under-integral-ranks), each old degree is unchanged.
The rows \(w_0+w_1U\) and columns \(w_0-Cw_1\) have no more terms than their replacements, and collection gives only finitely many possible coefficients.
A vanishing evaluation stays outside the ratio assertion.
At a new vertex a nonzero shorter replacement is a single term.
Its test reduces to a single-term test on the old inverse or a translate and rational multiple of the old complement, of length \(d-1\) with \(d\ge2\).
For a new column the exceptional entry is \(t_f r(B e_j-b_f e_{i_f}t_f)t_f^{-1}\).
The common left \(t_f\) cancels in \((t_f r u')^{-1}(t_f r u)\).
The column weights act on simultaneous conjugates of the distinguished term and its complement.
Repeating the second weight on the complement preserves nontriviality of relations and nonconstancy of weights.
This also verifies nonvanishing of the exceptional entries.
The individual problem uses fixed finite lists.
In a sequence the bounds permit varying labels on nonzero tests, while eventual exclusions of rational relations are for each fixed relation or fixed finite list.

### Examples and sources

In (7) reduction modulo \(L\) separates the two signs and then each digit.
The skew-adjoint part gives \(\operatorname{Re}D=3\).
For fixed \(n\), the two successive character limits apply first to independent pairs and then to the single circle.
The logarithmic singularities and threshold boundaries have limiting probability zero.
Indeed the differences forming \(S_n\) have symmetric atomless laws with full support, and at fixed positive \(m\) the modulus of \(H_m\) has finite level sets.
Cauchy–Schwarz gives \(\Pr(S_n>\sigma\sqrt{n/2})\ge \sigma^4/(8C)\) from the stated fourth-moment bound.
Thus one retains positive mass independent of \(n\) above the growing logarithmic threshold while the product exceeds \(\exp(1)\) on less than half the circle.
Enlarging that set gives precisely the projection required in (6).

For \(g\notin\langle a\rangle\), removing the outer powers of \(a\) leaves a word starting and ending in \(v^{\pm1}\), so alternating nontrivial powers from the two cyclic groups cannot reduce to the identity.
This is the scalar case of [C515's normal form argument](../../claims/Yin_C_A0515_v1.md#the-graph-cuts-and-coefficient-automorphisms).
The [CK14 projection formula](../literature/CK14/Yin_U001.md#ck14-u001) at equal half traces gives endpoints zero and one and zero trace for all four intersection projections.
The needed inverse estimate is proved directly since \(uw\) is Haar and \(K\) commutes with \(p\) with compression \(H^*H\).
The integral of \(\log^-(|1+z|^2/4)\) is finite.
Hence \(H^\dagger H=p\), and the factorization of \(Dp\) together with bounded \(D(I-p)\) proves the difficult direction of (8).
The other uses \(\|D^{-1}\|\le1/3\).

Multiplying the inverse shear on the left of the inverse first factor gives exactly the displayed \(X\).
At each spectral value of \(D\) the first factor has ordinary determinant \(-1\), and [C434's bounded multiplicativity and shear argument](../../claims/Yin_C_A0434_v1.md#statement) applies to both examples.
The supports with and without a final \(v\) are disjoint, giving the coefficient bound \(3\cdot4=12\).
Since \(\|(1+3v)^{-1}\|\le1/2\), the errors of norm at most one after right division by \(D\) preserve uniform invertibility, including the error \(2/3\) for the exceptional entry.
Every entry therefore has the required inverse bound and tail comparison.
The one outer product and bounded remainder control the full matrix in one direction, and compression to \(D\) controls the other.

Left tests on the last inverse column cancel their common right \(D\) in the prescribed ratios.
In the last inverse row the first entry sums with the second to \(a(1+3v)\) and with the third to one, giving bounded ratios in column order even with arbitrary right labels.
The coefficient of \(av\) in \(z\) is \(-9\).
Distinct rational weights give a nonzero multiple of \(z\) plus a scalar, with the shifted reciprocals controlled by \(z^{-1}\) and \((1-z)^{-1}\).
The reversed test with \(-D,-gD\) gives exactly (8).
In the product group both orders cancel the central factor \(D_0\), since \(DD_0^{-1}\) and its inverse have norm at most \(1+2/3\).
The rank inputs cover Laurent matrices by [C833](../../claims/Yin_C_A0833_v1.md#free-ranks-and-substitutions) and the single central letter by [C1746, part 1](../../claims/Yin_C_A1746_v1.md#statement).

In both examples the lower bound for the conjugation uses only (4), the first inverse row and the two polar contractions, so growing \(\|P\|\) causes no loss there.
The additive constant is uniform in \(n,T\).
Unbounded costs require allowing the cutoff to grow, since \(J_T(D_0)\le T\).
Support and total coefficient sum grow, and even the first-column test using \(e_1+e_2\) has bounded output.
Neither determinant question is decided.
This review checked the applicability of the cited inputs and the local proofs, without a new audit of the upstream theorems or their original sources.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2945 v1 statement](../../claims/Yin_C_A2945_v1.md#statement) | Both constructions, all asserted tests and quantifiers, both examples and limits. |
| [Finding](#finding) | [C2945 v1 argument](../../claims/Yin_C_A2945_v1.md#argument) | Complete proof including relative inverses, deletions and splits, translations, substitutions, logarithmic laws, matrix examples and applicability of the cited inputs. |
