---
author: Yin
---

# Rank residues for a product of two groups with regular division closure

## Finding

At 2026-12-27T16:11 UTC I independently reviewed the full statement and argument of [C2101 v1, initial decision of 16:08 UTC](../../claims/Yin_C_A2101_v1.md#decision-initial) for Yin.
I was a separate review agent with no role in developing the proof.
I formed my findings from the fixed mathematics, the relevant Task contracts and the direct inputs before checking the selected decisions and review coverage of the supporting Claims.
I received no proof discussions, defenses or prior verdict on C2101.

The mathematical conclusions hold at the stated scopes.
There is one local symbol error in [the word defining \(e\)](../../claims/Yin_C_A2101_v1.md#realizing-the-positive-generators-by-scalars).
The reviewed text reads \(0111(4)^i\), where \(4\) is outside the binary alphabet.
Read this as \(0111(01)^i\).
For the specified length and probability to hold for all \(\theta\), each repetition must add a pair with one bit of each kind, and either order works throughout.
The four translates are disjoint solely by the initial \(0111\).
This correction preserves all the arguments and hypotheses.
The fixed pair tests the universal assertion and the unconditional examples have torsion.
Neither case settles [A0001](../../tasks/Yin_T_A0001_v1.md#contract) or [A0003 v3](../../tasks/Yin_T_A0003_v3.md#contract).

### The two rank calculations

For \(v=th\), the initial and final projections of \(v^j\) are the products on the ranges \(1-j,\ldots,0\) and \(1,\ldots,j\), respectively.
They commute, so \(v^*\) gives both inverse identities and the two commutations in C2098 (7).
The second difference of \(\theta^j\) is \((1-\theta)^2\theta^j\).
C2098 (8) thus gives the entire rank in (2), and the ratio to \(2^{-(j+1)^2}\) diverges, as required for using the original powers in C2098 (4).

The corrected block has probability \((1-\theta)\theta^3\lambda^i\), is disjoint from \(g\), and uses disjoint bit sets at successive \(w\)-sites.
The degree trace condition and independence give the same traces on all words as the block process with the origin trace.
This extends to the kernel by taking decreasing powers of \(I-C^*C/D\) with \(D>\|C\|^2\), restricting to the input corner.
In (4), \(w^{-1}ew\) reads the next site and \(wew^{-1}\) the preceding site.
Thus an internal edge imposes \(x_{j+1}=ux_j\), and a bad boundary forces the entire run to vanish.
With both endpoints valid, propagation over \(\ell\) edges turns \(F\) into \(B_i=Y_\ell A_i\), where \(Y_\ell=u^\ell Yu^{-\ell}\).
The last row gives \(A_2=yA_1\) and \((Y_\ell y-yY_\ell)A_1=0\).
The coefficient is zero off \(I_\xi\) and an infinite-order central difference times a unitary on \(I_\xi\).
Such a difference is injective by the bilateral shift on each coset.
The free coordinate therefore contributes dimension one exactly off \(I_\xi\), also for a single site.
The probability at a given start is \(\theta^2\beta_i^{\ell+1}\).
Summing the origin diagonals over possible positions totals the block dimension once, so no length multiplier remains.
Infinite runs have probability zero.
The partial isometry \(V\) preserves the summed trace on \(e I_4\), and \(1-\pi\) contributes no kernel to (5).
This gives (3a) as a scalar rank.

For \(n\ge L\), two distinct codes disagree on at least one of the first \(L\) fresh pairs, even for equal subtracted indices.
For code \(k\) the \(d_k'n\) prescribed pairs each have conditional probability \(\lambda\), so exclusion subtracts exactly \(\theta^2\beta_{j_k}^n\) from the starting probability.
At a good left endpoint the input is confined to the initial state.
Its successive images remain on a single state, on which the transition is injective even when other states merge.
The final transition reads the last site exactly once, including \(n=1\).
This proves that the accepted blocks have the same commutator test and all other blocks have zero kernel.
The identity off the corner prevents any extra nullity.
The resulting rank residue is the negative of the sum of the retained probabilities over \(n-1\notin I_\xi\).
The omitted lengths give a finite sum of signed cylinder traces with the same restriction, and complements supply their opposite residues.
Schur realization transfers the resulting rational matrices to the group-ring monoid.

For any finite list with first nonzero term \(a_i>0\), the ratios \((\beta_j/\beta_i)^{\ell+1}\) tend to zero for \(j>i\).
Every sufficiently late change has positive gain, and the gain at the first changed index alone dominates the full error of C2098 (5).
After fixing the early comparisons, equality for one coefficient tuple therefore strictly shrinks the Zariski closed sublevel at every larger parameter.
The descending chain argument in C2090 gives countability for each template and integer, even when the tuple varies.
The union over templates and lists is countable.
This excludes precisely the other sign, and a nonzero vector in the kernel of \(\Phi_\xi\) would give the forbidden zero residue for one of the two signs.
No regularity of \(P\) was used for these tests.

### Supplying opposites and preserving them

The rational expression for \(x\) gives its kernel trace by an integral Schur realization after clearing denominators.
It lies strictly between zero and one by singularity, nonvanishing and faithfulness.
The positive contraction has this kernel, and the sum over \(k\) independent lamps has the intersection of the kernels, of trace \(\delta=\alpha^k\).
For \(a\delta-h'>1\) the interval for \(c\) contains an integer strictly inside.
Dovetailing strict tests therefore finds admissible integers.
The overlap calculation keeps \(z_\ell\) in \([0,1]\) since \(3/8>\delta\) and \(5/8<1-\delta\).
Iteration gives \(z_0=\delta\sum b_\ell(1-\delta)^\ell\), proving (6) with digit one on the complement of \(I\).
The four free auxiliary coordinates per interval in C2090 contribute \(4\delta\), since the starting probabilities sum to \(\delta\).
The remaining coordinate contributes exactly the series in (6).
Thus \(a\) copies have nullity \(c+\rho\) and rank residue \([-\rho]\).

C2099 (3) covers every complex rank on each \(K_n\), with a width bound and a uniform procedure for the list but no effective assignment from arbitrary complex coefficients.
Extra list values cause no problem.
Each new word algorithm calls earlier stages only, and the direct sums and union retain amenability of the auxiliary factor.
Finite support then gives all opposites on \(K\).
The initial array commutators recover \(X\).
The word algorithms for the wreath and free products use only finite normal forms.
For sofic lamps the direct sums, amenable shift extension and two trivial-edge steps in C2099 apply also with torsion.
The determinant estimate and the word algorithm therefore give the required uniform integral ranks, uniformly in \(p\) for the prime examples.

For the first embedding, killing \(K\) identifies each list with a free basis of its image.
The projected word test followed by comparison with the lift works with torsion.
The HNN and free product trees force finite subgroups into conjugates of \(K\), and C561 preserves that property for the resulting finite marking.
Projection to the shift and the torsion-free auxiliary groups confines each such finite subgroup to finitely many lamps.
The bases of both embeddings recover the original numbered letters by computable words.
Regularity starts on \(K*F(a,b)\) by C1985 (4), passes through the HNN edge by C417 (5), and then through C561 (1).

For (7), adding \(J\) to each incidence identifies its copies and makes every stable letter commute with it.
On the free product cuts the projection to \(J\) is injective on the edge.
On the HNN cut the two projected free lists retain this property after taking the product with \(J\).
On the final cut the free list survives killing the old group on the first side, and the second side itself belongs to \(\mathcal A\).
Each quotient used in C417 (6) belongs to this class, and the kernel meets the edge trivially.
For a scalar projection the meet bound gives a unique maximizer at the projection itself, supplying the trivial subgroup case.
C417 then gives equality of the filtrations also in the whole graph.

The edge groups and extra vertices before multiplication are torsion-free with integer ranks.
JZLA20, Proposition 6.5 applies with these kernels and locally indicable quotient \(J\), also with trivial kernel for \(J\) alone.
Consequently the edge division rings are rank closed and C417 (3) puts the expected supports over them.
In C2095 v2 (5) the identity pivots and the complementary support have integer rank.
The second row on the support has integer rank over the supplementary vertex or, after undoing the two HNN unitary copies, over the edge.
The HNN padding uses one corner and does not double the rank.
Only the rational matrix on the old side remains modulo integers.
This part of the calculation precedes any use of the kernel projection criterion on the old side.
It therefore gives (7) for arbitrary countable \(K\), with the other containment by inclusion.
C561 rules out every nontrivial finite-dimensional linear image of \(P\).
Perfectness follows by the finite quotients of finitely generated abelian groups.
The third derived subgroup of the paired generators projects onto \(P\) and trivially to the solvable factor, proving generation of the product.

### Choosing the factors

Regularity on \(P\) supplies the kernel projection of the original lamp expression, and the shift and independent lamp sites give the required trace conditions.
All series in the selection tests are uniformly computable from \(X\) and the cut by geometric tail bounds, using \(0<\theta<1\).
The eventual exponential lower bounds already checked suffice for C2099 (7), which needs no effective threshold for the first change.
Apply it on \(W\times V_\infty\) and transfer the exclusions by (7).
The parameter cut and the initial auxiliary array separately recover \(X\), so the two factors and product have exactly that degree.
The list and (7) give individual rank computability since for each rank the relevant list index and integer difference can be fixed.
The uniform prime procedures permit a single computable parameter.
For \(C_p\) the group average projects onto \(\ker(1-r)\).
Clearing denominators in \(1-\pi\) and \(CV^*\) gives (5) times \(c^2\) as a sum of integral adjoint squares.
Triviality on \(P\) kills \(e\), so the scalar evaluates to \(c^2 I\).
Finite subgroups are elementary abelian and the lamp subgroups give unbounded orders.

For the fixed pair, each success bit is decidable by \(0'\) from an effectively closed class in C414.
Only finitely many summand indices occur in a word matrix and none are added in any moment.
Once those bits are fixed the entire decreasing moment sequence is computable with the one low oracle \(B_\circ\).
The limit is strictly below a rational threshold exactly when a term is strictly below it.
The jump \(B_\circ'\equiv_T0'\) decides whether the search for that term halts.
This gives the required uniform rank calculation without a second jump.
Every successful matrix has \(0<\alpha_e\le65/128<1\), in the domain of the free row formula of C414.
Its scalar on \(G_e*\mathbb Z\) is a nonzero singular rational expression.
Using all slots and numerical substitutes for unsuccessful indices avoids any global test of existence.
One successful index suffices both to supply all opposites on \(K\) and to rule them out for the indicated positive tests on the product.
If there is none, C414 gives universal integrality and the groups are torsion-free, hence their ranks are integers and their division closures regular.
Regularity would always supply negatives by kernel projections.
These implications prove (1).

### Source scope

I checked the cited decisions and the coverage of the independent findings they select at the interfaces below.
I found no missing source input.
I used the recorded inspection of JZLA20, arXiv:1810.12135v4, Proposition 6.5 on pp. 31–32, without repeating the paper audit.
C503 supplies the earlier overlapping digit choice, whose arithmetic was checked directly above.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2101 v1 statement](../../claims/Yin_C_A2101_v1.md#statement) | All pair, degree, rank and representation assertions, equivalence (1), tests (2)–(3) and the simultaneous prime examples. |
| [Finding](#finding) | [C2101 v1 argument](../../claims/Yin_C_A2101_v1.md#argument) | Whole proof through (7), with the local binary word typo identified above, all parameter choices, both embeddings and the two cases for the fixed pair. |
| [Finding](#finding) | [C1985 v1](../../claims/Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Schur realization, rank arithmetic and regularity for the first free product. |
| [Finding](#finding) | [C2093 v1](../../claims/Yin_C_A2093_v1.md#decision-reviewed-cyclic-center) | Cyclic center, fixed computable powers, word tests and substitution error. |
| [Finding](#finding) | [C2090 v1](../../claims/Yin_C_A2090_v1.md#decision-reviewed-universal-deletion) | Commutators, scalar on a power, interval dimensions, varying coefficients and universal integrality implication. |
| [Finding](#finding) | [C2098 v1](../../claims/Yin_C_A2098_v1.md#decision-reviewed-monomial-sections) | Power partial isometries, exact rank (8), countable exceptions and the cyclic error bound (5). |
| [Finding](#finding) | [C2099 v1](../../claims/Yin_C_A2099_v1.md#decision-reviewed-prescribed-degrees) | Rank list with varying amenable group, effective simultaneous avoidance and uniform computation for sofic groups. |
| [Finding](#finding) | [C2095 v2](../../claims/Yin_C_A2095_v2.md#decision-reviewed-numbered-embedding) | Two embeddings, one-edge rank identity before the inverse criterion, and generation by paired lists. |
| [Finding](#finding) | [C414 v1](../../claims/Yin_C_A0414_v1.md#decision-reviewed-fixed-word-problem) | Numbered lists, word tests, one low selector, effective spectral classes and free row scalar. |
| [Finding](#finding) | [C561 v1](../../claims/Yin_C_A0561_v1.md#decision-reviewed-linear-representations) | Finite marking, amalgam and projected edge, auxiliary groups, finite subgroups, linear images, regularity and word problem. |
| [Finding](#finding) | [C417 v1](../../claims/Yin_C_A0417_v1.md#decision-reviewed-rank-filtrations) | Quotient and graph filtrations, expected supports and regularity with rank-closed edges. |
| [Finding](#finding) | [JZLA20 U001](../literature/JZLA20/Yin_U001.md#atiyah-proof) | Proposition 6.5 with trivial, edge or supplementary kernel and locally indicable quotient. |
| [Finding](#finding) | [C503 v1](../../claims/Yin_C_A0503_v1.md#making-one-supplementary-factor-from-a-list-of-real-numbers) | Support for the overlapping digit choice only, with the digit-one convention of (6). |
