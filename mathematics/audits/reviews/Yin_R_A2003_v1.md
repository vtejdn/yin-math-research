---
author: Yin
---

# Exact rank comparison for permutation actions on graph products

## Finding

At 2026-12-27T06:30 UTC I independently reviewed [C2036 v1, initial decision of 2026-12-27T06:24 UTC](../../claims/Yin_C_A2036_v1.md#decision-initial) for Yin.
I find the entire statement and argument correct, including the three extensions and both families of examples.
I worked in a separate agent context and took no part in developing the proof.
I formed my mathematical findings from the fixed text, the [A0003 v3 contract](../../tasks/Yin_T_A0003_v3.md#contract) and the pertinent portions of the Claim's mathematical inputs before checking the decisions and reviews of those inputs.
I received no development discussion, defense or earlier verdict on this Claim.

### Deformation and the embedded subgroup

For each infinite-order letter the restriction to any orbit of its cyclic subgroup is a bilateral shift.
Thus \(1+c\) and its adjoint have zero kernel, so the endpoint inverse exists in \(U_H\).
The numerator and denominator of \(d_s(c)\) have the same modulus on the circle, and for \(s<1\) the inverse series converges absolutely in the reduced algebra.
For the C2017 substitution the \(J\)-ends of \(a\) and the \(L\)-ends of \(b\) make \(c\) cyclically reduced with opposite ends.
Its centralization of \(K\) preserves the amalgamation.
Each expanded \(c^p h c^{-q}\) for \(h\in L\setminus K\) has both ends on the \(L\) side even if one exponent is zero, so the intervening \(J\)-syllables survive.
When \(K=1\) the larger free factor supplies the required index at least three.
For C2010 every positive power of \(t d_s(t)\) has only strictly positive exponents and the adjoints have only strictly negative ones.
The nonzero shift at each such syllable preserves reduction against the \(J\setminus K\) terms.
Both substitutions fix \(K\), have regular trace and give the precise embeddings with arbitrary finite sets of additional free letters at zero under the respective finite intersection assumptions.

Transporting identical expressions preserves the permutation relations, and subgroup inclusion preserves the reduced norm and the affiliated inverses.
A centered reduced product has zero trace first for centered polynomials by the support test, then for bounded elements by separate ultraweak continuity.
The quotient coordinate kills the trace independently when nonidentity.
The bounded Gram matrices therefore have the same moments and the same zero atom, giving (3) with the summed matrix trace.
The endpoint embedding \(\Psi:G\to P\) fixes \(Q\) pointwise.

To check (4), split each changed vertex into the embedded group and the separate cyclic factors.
Their free product embeds at that vertex, and reduced words on the original sites give the graph product inclusion.
The new letters centralize \(N_0\) in the combinations (5), since that subgroup fixes each site used.
After moving quotient coordinates to the right, a separator \(bh\in P\) between two blocks becomes \(qbq^{-1}\), with translates \(q\) and \(qh\) for the blocks.
For inverse letters in the abstract reduced word, \(b=1\) forces \(h\notin N_0\).

Consider a first reduction reaching the middle third of a block.
Up to that operation a whole intervening middle third forbids a combination across it, since the combining site would be adjacent to every vertex of a translate of \(S\).
This also prevents old syllables in different separators from meeting.
Within a separator the first possible old combination is excluded by its original reduction.
Within a block the position labels are distinct.
At each boundary the next remaining letter toward that boundary blocks a more distant letter in the same block by nonadjacency.
This holds for a singleton as well, since successive positions are separate cyclic factors at one site.
Consequently by induction only facing letters can combine, and the untouched middle prevents any deletion at the far end from changing that order.
Equal signs start with unequal facing indices \(1,3l\).
With opposite signs, matching indices, generator and site force cancellation, removing one letter on each side.

Before the first contact with a middle third, the \(l\) pairs already removed at that boundary would identify \(j\) and agree on every translated site of \(S\).
Every old syllable in the separator would have had to commute by adjacency with every one of these sites, so the separator is empty.
Then \(b=1\) and \(h\in N_0\), contradicting the restriction on inverse letters.
The surviving middle portions prove injectivity, and the case \(N_0=1\) supplies exactly the additional free letters required for iteration.

### Rank transfer and the finite-rank equation

The rank of a subgroup matrix is unchanged in the ambient group by the copies on right cosets.
In C2032 (6) take \(P=\Psi(G)\), width \(n\), and the actual pointwise stabilizer \(N_0=\Psi(N_0)\).
For \(N_0=1\) the two trial values are \(k,r\).
Otherwise \(\Psi(N)\) has the same normalizer gap in \(P\) and the same common-kernel property by unitary identification of the group bases.
For \(r>0\), C2032 (7) supplies one finite set \(E\) before the choice of \(nk|E|\) free letters.
For every projection in \(M_{N_0}\subseteq M_{\Psi(N)}\) the expression in (6) of C2032 is at least \(k(1-\tau(e))+r\tau(e)\).
Its endpoint values give equality of the minimum with \(\min(k,r)\).
This uses only the subgroup (4), and rank zero needs no expansion.

For real \(s\) take the formal adjoint on coefficients, then regard the resulting polynomials as complex polynomials.
In sums and products the block pivots are invertible by their diagonal blocks.
In an inverse step the bordered pivot is invertible by its old pivot and the invertible Schur complement.
This works also at \(s=1\) in the affiliated ring.
Bordering each final test increases its rank by a constant integer, with bounded polynomial coefficients before elimination.
Hence the countable exceptional sets from C22 can be avoided together in \((0,1)\), using the rank of \(A_0V\) at zero and of \(A^*A\) at one.
No endpoint norm limit of the inverses is needed.

The loss of rank from \(A_s\) to \(A^*A_s\) is the dimension of \(\operatorname{im}A_s\cap\ker A^*\) on affiliated columns.
It vanishes by (3) and the second test, hence this intersection is zero by faithfulness.
Also \(\operatorname{im}A^*\cap\ker A=0\).
Thus \(AY=AA^*A_sV\) has exactly the rank of \(A_sV\), and all scalar inversions used in \(Y\) are bounded in \(C_r^*(G)\).
Along a line between a choice for the previous inputs and one for the next input each test attains its required rank at one endpoint.
C22 again preserves all these bounds simultaneously, with no restriction on the varying row counts.

At positive integral rank \(r\), \(Z=AY\) with \(k=r\) is injective and fills the range of \(A\) by equality of dimensions.
The Gram inverse is rational by scalar elimination on the injective initial column blocks.
Taking the complementary range projection for the adjoint gives the integer-rank kernel test, also immediate at zero.
After adjoining a witness of the negative residue, the Schur realization adds only integral rank and its invertible rational changes of coordinates preserve rationality of the kernel projection by C1985.
Taking the original diagonal block proves sufficiency in (2).
Conversely the projection has rank equal to the width minus the rank, and the same realization puts its residue in \(\mathcal S_G\).
For \(r=\operatorname{rk}X\) with \(dr\) integral for some positive integer \(d\), use \((d-1)[r]\) for the negative residue.

This proves C1985 (6) on the group in question by the relative inverse formula.
For a finitely generated torsion-free example, C1980 uses the relation matrix including its first column from the very same witnesses of both fractions and the commutator identity.
A rational numerical rank gives a rational relative inverse, whose first row preserves the relations and fixes the unit in the reconstruction.
In the reverse direction a rational element admits a full-row-rank solution.
The quantifier is existential, and unrestricted deletion requires exactly \(D_G=R_G\), equivalent here to closure of the residue monoid under negatives.
These implications neither settle that closure in general nor pass the criterion to arbitrary embedded subgroups.

### The examples and their products

In the regular \(F_2\) action a nonidentity shift moves the identity vertex group to a subgroup killed by the original retraction, which is impossible for inner conjugation.
Its action on the nonempty finite support of a nonidentity base element cannot stabilize that support by infinite order.
The conjugation representation on those elements thus splits into regular copies.
For the regular gap the two disjoint translates of \(Y\) in \(X\) and one of \(X\) in \(Y\) would force both masses of almost invariant unit vectors to tend to zero.
The identity mass also tends to zero by testing arbitrarily many fixed translates.
The sum of squared displacements passes this gap to all copies.
A nonzero base coefficient lies in a nonempty finite induced group, and adjoining a site outside that set and its neighbors gives the required free product with an infinite factor.
C2009 supplies the finite common-kernel test there and the right cosets give it on \(B\).
Thus the outer homomorphism in this instance is faithful while both other tests hold.

For the tree examples C1359 v2 applies to \(\Lambda\times\mathbb Z\), which is infinite, finitely generated and torsion-free, and finitely presented when \(\Lambda\) is.
The other factor \(P_0\) is infinite as it has a quotient containing \(F_2\).
A finite generating set for the shift group and one site generates \(G\).
Conjugating the finitely many commutations at that site gives all edge relations and the reverse maps of the presentations.
Torsion projects trivially to the shift group, then lies up to conjugacy in a finite clique product of torsion-free groups.
The image in any member of \(\mathcal X\) is trivial on the shift group and both factors of the site group, so also on \(G\).
This excludes a proper finite-index subgroup by its coset action.

The shift group fixes \(o\).
A translating element at one site forces every element at a neighbor to preserve its axis and act there by translation.
The neighbor has no nontrivial homomorphism to \(\mathbb Z\), yet contains a conjugate translation.
This contradiction and the finite generating set argument give a fixed subtree for each site.
Projection gives pairwise intersection for adjacent sites.
Their nearest vertices to \(o\) coincide by equal distance along a path to any intersection point.
Connectivity and equivariance give a global fixed vertex.
The retraction obstruction to an inner shift and the distant free site for each nontrivial base support give \(C_G(B)=1\).
Each nontrivial normal subgroup then meets \(B\) by commutators.
Translating one of two finite supports away from the other's closed neighborhood is possible since the action is regular and the excluded set of translates is finite.
The two resulting elements lie in distinct free factors and cannot commute, excluding a nontrivial direct product.

For extension 3, infinite locally finite Cayley graphs supply the required distant sites.
Each distinguished site has elements of infinite order, also after iteration by the free letters.
For \(g=zq\) with \(q\ne1\), the two translated sites cannot both lie in the original pair by torsion-freeness and regularity.
Retracting the conjugation identity confines \(C_L(g)\) to a conjugate of a cyclic group.
For \(1\ne g\in B\) a noncyclic centralizer in \(L\) would contain a translating word on the free product tree, since nontrivial elliptic elements fix unique vertices and disjoint fixed vertices give a translating product.
The cyclic alternation is reduced also in the vertex-link amalgam at \(i\).
The pointwise stabilizer of its axis in \(B\) is trivial because \(K_i\cap b^hK_i b^{-h}=1\) for \(h\ne0\) in \(K_i*H_j\).
Hence the commuting \(g\) translates the same axis nontrivially.
The centralizer in \(L\) now injects into the translations of that line, a contradiction.
For a finitely supported vector on \(L/C\) the lift over intervals in the cyclic stabilizer preserves norms and has equivariance errors tending to zero for the finite test set.
Only finitely many changes of representatives occur for that vector.
The regular gap therefore holds uniformly on these orbits, and summing squared displacements gives the desired gap.

For the averaging step, successive occurrences of \(h\) in a reduced spelling have distinct consecutive cosets in the deletion presentation.
Thus the first coset and its syllable are intrinsic.
An initial \(h\)-syllable exists exactly for first coset \(K_h\), by the support test for the preceding prefix.
For a pure base label the first \(i\)-coset changes to \(zK_i\ne K_i\).
For a nonidentity shift, \(m=qi\) differs from \(i\) and is absent from \(z\).
The indicated choice of \(h\) ensures \(m\ne h\) and \(m\) is absent from the link of \(h\).
If \(h\) occurs, the prefix \(p\) starts at \(m\), so no representative of \(zpK_h\) omits \(m\), since both \(z\) and \(K_h\) lie in the subgroup omitting \(m\).
A word starting \(i,j\) has such a representative, and an absent \(h\) cannot be introduced by \(z\).
This proves \(gE\cap E=\varnothing\).

For an input outside \(E\), cancellation of \(d_i\) against an initial \(i\)-syllable leaves a tail that cannot start at \(j\), or the original input would admit the prefix \(i,j\).
In every other case an initial \(i\)-syllable remains after prepending \(d_i\).
Thus the subsequent \(b_j,a_l\) leave \(a_l\) as the unique first \(i\)-syllable by nonadjacency.
This gives disjoint images of the complement and orthogonal \(P_l\).
The two sums in the decomposition of \(U_l\) have norms at most \(\sqrt{m_0}\) by orthogonal outputs and Cauchy–Schwarz on orthogonal inputs respectively.
Averaging the nonidentity terms of \(c^*c\) therefore gives an error bounded by \(2/\sqrt{m_0}\) times their coefficient norm in \(\ell^1\).
Choosing it smaller than the positive scalar trace makes the average of \((cw_l^{-1})^*(cw_l^{-1})\) invertible and gives the required common kernel.

For finitely many factors the first nonidentity coordinate partitions the conjugation representation into invariant summands, each controlled by one factor's gap with the same bound on all its copies.
Independent coordinate averages factor on each label and have small norm on at least one coordinate for every nonidentity label.
Hence the remaining factors together satisfy both hypotheses for the pointwise stabilizer when the first shift action is extended trivially over them.
The identical enlargement of the acting group proves the product assertion of extension 2 for any indicated factor with its own two tests.

### Source scope

I checked all twelve selected inputs at their uses and found no missing substantive source or unresolved interface.
Each dependency row links the prior independent finding for the unchanged input and specifies how I checked its use here.
In particular the deletion presentation in C1810 requires only commutation with the link, as verified for arbitrary links in C1812.
No clique assumption on that link, comparison hypothesis of C1981 or splitting of the ambient group in C2032 is used.
I relied on the reviewed upstream results at those scopes without repeating their full external source audits.
This finding concerns C2036 v1 only and does not assess completion of A0003.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2036 v1 statement](../../claims/Yin_C_A2036_v1.md#statement) | Exact comparison and common choices, residue equivalence, finite-rank criterion, extensions, iteration and the asserted examples. |
| [Finding](#finding) | [C2036 v1 argument](../../claims/Yin_C_A2036_v1.md#argument) | Whole proof including (3)–(6), the outer action, tree and product obstructions, cyclic stabilizers, averaging, products and limits. |
| [Finding](#finding) | [C1981 v1](../../claims/Yin_C_A1981_v1.md#decision-reviewed-norm-costs) | [R1948](Yin_R_A1948_v1.md#finding). Checked only the coefficient definition with bounded scalar inverses. |
| [Finding](#finding) | [C1985 v1](../../claims/Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | [R1952](Yin_R_A1952_v1.md#finding). Checked Schur realizations, Gram inversion, integer-rank reduction and (6) for the finite-rank criterion and deletion. |
| [Finding](#finding) | [C1980 v1](../../claims/Yin_C_A1980_v1.md#decision-reviewed-free-cyclic-ranks) | [R1947](Yin_R_A1947_v1.md#finding). Checked the relation matrix with its first column and reconstruction from a single solution. |
| [Finding](#finding) | [C2032 v1](../../claims/Yin_C_A2032_v1.md#decision-reviewed-normalizer-comparison) | [R1999](Yin_R_A1999_v1.md#finding). Checked the two tests (1)–(2), scope of (5), the subgroup minimum (6) and uniform expansion (7). |
| [Finding](#finding) | [C2010 v1](../../claims/Yin_C_A2010_v1.md#decision-reviewed-centralizer-comparison) | [R1977](Yin_R_A1977_v1.md#finding). Checked the embedded copy at power two and additional free letters under (2). |
| [Finding](#finding) | [C2017 v1](../../claims/Yin_C_A2017_v1.md#decision-reviewed-amalgam-conjugation) | [R1984](Yin_R_A1984_v1.md#finding). Checked the conjugated embedding and arbitrary finite sets of additional letters under the two hypotheses. |
| [Finding](#finding) | [C1812 v1](../../claims/Yin_C_A1812_v1.md#decision-reviewed-graph-coupling) | [R1775](Yin_R_A1775_v1.md#finding). Checked reduction, support, subgroup inclusions and centered products for the permutation action. |
| [Finding](#finding) | [C22 v1](../../claims/Yin_C_A0022_v1.md#decision-exposed-coefficients) | [R53](Yin_R_A0053_v1.md#whole-argument-finding). Checked the countable exceptional set for polynomial ranks in both endpoint tests and the common choice. |
| [Finding](#finding) | [C2009 v1](../../claims/Yin_C_A2009_v1.md#decision-reviewed-direct-comparison) | [R1976](Yin_R_A1976_v1.md#finding). Checked free product coverage, the two orthogonality estimates and coordinatewise product arguments. |
| [Finding](#finding) | [C1359 v2](../../claims/Yin_C_A1359_v2.md#decision-reviewed-local-development) | [R1315](Yin_R_A1315_v1.md#finding). Checked the fixed presentation and its quotients, excluded images, tree arguments and torsion control. |
| [Finding](#finding) | [C531 v1](../../claims/Yin_C_A0531_v1.md#decision-reviewed-torsion-cycles) | [R474](Yin_R_A0474_v1.md#finding). Checked the vertex-link amalgam used to compute the two edge stabilizers. |
| [Finding](#finding) | [C1810 v1](../../claims/Yin_C_A1810_v1.md#decision-reviewed-graph-markings) | [R1773](Yin_R_A1773_v1.md#finding). Checked the free product decomposition after deleting a vertex as used to identify initial syllables. |
