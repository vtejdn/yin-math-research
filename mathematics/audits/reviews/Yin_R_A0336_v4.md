---
author: Yin
---

# Independent review of rectangular intertwiners and their ranks

## Whole-proof finding

At 2026-12-12T20:49 UTC I independently reviewed for Yin the entire statement and argument of the [working-tree candidate of 20:42 UTC](../../claims/Yin_C_A0394_v4.md#decision-rational-intertwiners).
I was assigned the fixed candidate and its scope in a separate Codex context and took no part in development or repair.
I received no draft, development discussion, author defense or prior verdict on v4.
I reconstructed the implications from the proof and its mathematical inputs and formed initial findings before consulting the earlier reviews of those inputs.

I find the four conditions equivalent under the stated intertwining hypothesis, with the additional bounded criterion, both evaluations, uniqueness, composition and rank as claimed.
The conclusions for the two centralizers and for the finite-rank equation hold with the stated quantifiers.
The source coverage is adequate at these scopes.

### Polynomial units and linear independence

I checked the constant-shift and regular-projection arguments of [v3](../../claims/Yin_C_A0394_v3.md#decision-reviewed-regular-band-annihilators) and reused the [v3 independent finding](Yin_R_A0336_v3.md#whole-proof-finding) for those unchanged results.
In particular its [two-row identity](../../claims/Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) uses the support of the expectation of the actual common kernel.
Each restricted row has rank at least half the trace of that support, forcing zero kernel without a spectral separation or symmetry assumption on the shift.
For (5) the amplified labels still have both difference properties and each amplified weight has the same nonzero unitary scaling.
The shift to subtract is \(C-I_d\otimes\Lambda_j\), also for a nondiagonal block matrix \(C\).
Replacing \(\Lambda_j\) by \(\Lambda_j^*\) gives the adjoint case.

By the [finite trace criterion](../literature/MSY23/Yin_U004.md#msy23-u004), the initial and final projections of an injective square matrix both have full trace.
The resulting affiliated inverses of the linear factors give an inverse for \(q(S_j)\), including the case of constant \(q\ne0\).
For \(B=q(S_j)\) each initial column list is injective, so its Gram matrix is a unit.
On enlarging the list by one column, elimination of the preceding Gram block leaves a scalar in \(D_\Gamma\) by induction on the size of the Gram block.
It is a unit in \(U\) because both Gram blocks are units, so its inverse belongs to \(D_\Gamma\) by definition.
This verifies [Gram elimination](../../claims/Yin_C_A0131_v2.md#linear-pencils-for-scalar-rational-operations) through \((B^*B)^{-1}B^*=B^{-1}\) for the actual group-ring matrix, without using finite generation or a division ring assumption.
A common denominator cancels on the left for columns and on the right for rows, since the scalar polynomials evaluated at one operator commute with each other.
This gives the two actions of \(K\) on affiliated entries.

In the proposed dependence in (6) count each occurrence of \(u^{\pm1}\) even within a power.
At the maximal degree \(m>0\), no constant term or free cancellation can occur in a word of length \(m\).
All negative signs recover \(d_m\) after removing an invertible product, and all positive signs recover \(d_m+h_m\).
The missing \(H\)-syllables record identity labels at their precise positions.
Thus both vectors vanish, and for \(m=0\) the only vector is \(d_0\).
For rows, adjoints conjugate the scalar coefficients and replace \(S_j\) by \(S_j^*\), leaving the same column argument available.

### Graph and tensor equations

For \(h=(I_{n_1}+F^*F)^{-1/2}\), functional calculus gives \(\operatorname{Ran}h=\operatorname{Dom}|F|=\operatorname{Dom}F\) and \(\|hx\|^2+\|Fhx\|^2=\|x\|^2\).
Consequently the isometry \(Vh\) gives (7) for a closed rectangular \(F\).
For \(F\) over \(R_\Gamma\), only \(h^2\) is needed in (7).
It belongs to the matrix ring over \(R_\Gamma\) by uniqueness of the relative inverse of the positive unit there.
The [regular-projection calculation](../../claims/Yin_C_A0394_v3.md#regular-closure-and-finite-systems) represents the projection's image by finitely many group-ring equations.
Passing first to their kernel and then to the closed coordinate image preserves finite complex rank of the respective commutators.
This works for the combined multiplicity and arbitrary discrete \(H\), proving \(1\Rightarrow3\).
Every ordinary affiliated inverse is the relative inverse of a unit, giving \(2\Rightarrow1\).

The two equations for \(V,L\) give \((1-Q)\mathcal S Q=0\) in the affiliated ring and hence for bounded operators.
This uses invariance of the graph only in the forward direction.
Commuting the three factors gives (8) with \([\mathcal P,1-Q]=-Z\).
In the [terminal formula](../../claims/Yin_C_A0394_v2.md#the-projection-onto-words-ending-in-the-free-generator), only the identity enters the terminal set upon left multiplication by \(u\).
The word \(u^{-1}\) and its image both lie outside.
Taking adjoints gives the minus sign, and the constant matrices contribute zero.

Under \(x\otimes y\mapsto(\xi\mapsto x\sum_l\tau(y_l\xi_l))\) every finite-rank operator is represented because the continuous linear functionals are obtained by taking adjoints of their representing vectors.
Linear independence of the first factors and nondegeneracy of the pairing give injectivity.
Bounded precomposition acts on the right of \(y\) and postcomposition on the left of \(x\).
After including both factors in affiliated entries, the outer actions by \(L,V\) send the left side of (8) to \(-FB_1'+B_2'F\) because \(L(1-Q)=L\) and \(QV=V\).
They send the right side to \(YS_1-S_2Y\).
In particular no domain condition on vectors in the range of \(Z\) has been added.

Over \(K\), the two terms on the right of (9) coincide by balancing.
Let \(\pi\) be the quotient of the target column space by the \(K\)-span in (6).
Applying \(\pi\otimes\mathrm{id}\) kills the \(B_2'F\) tensor and leaves
\[
 \sum_l\pi(FX_1 e_l)\otimes e_l^*
       -\sum_l\pi(F e_l)\otimes(e_l^*X_1^*)=0 .
\]
The row independence just checked forces each displayed first factor to vanish.
This uses only the forward quotient maps.
A single common denominator for the finitely many target expansions of \(F e_l\) yields (10), and left multiplication by \(q(S_2)\) preserves the intertwining identity.

### Descent, evaluation and products

If (10) is zero, the denominator is a unit and the zero pair works.
Otherwise the pure negative and pure positive words of length \(k+1\) give (12) and (13) respectively.
The final positive factor can come from \(X_2H_k\) on the left, while on the right that term can contribute to the positive prefix but never to the negative one.
At \(k=m\), a label on either side alone forces both \(D_m=0\) and \(D_m+H_m=0\) by invertibility on that side.
This includes \(m=0\) with the empty prefix and \(H_0=0\).
Thus the two sets agree before any mixed comparison is needed.

For \(k\ge1\) any chosen final label \(a\) admits a different \(b_k\) because the common set has size at least two.
The last negative and first positive letters survive and their intervening nonidentity syllable \(b_k^{-1}a\) specifies both labels uniquely.
All earlier positions are recovered as in (6).
The negative prefix on the right excludes \(H_k\), giving \(c_{2,a}(E_k+H_k)=D_k c_{1,a}\).
Subtracting this from (13) gives \(H_k c_{1,a}=0\).
Thus \(H_k=0\) even if some intermediate \(D_k\) vanishes.
The nonconstant coefficients of \(S_2 E_k-D_k S_1\) now cancel for each label and its adjoint.
The terms removed in descending (11) combine to \(S_2^k K_k\).
At degree zero the same identity forces \(K_0=0\).
Together with \(K_{m+1}=0\) this gives
\[
 t\sum_{k=0}^m t^k(E_k-D_k)
 =\sum_{k=0}^m t^k K_k
 =\sum_{k=0}^m t^k(\Lambda_2 E_k-D_k\Lambda_1).
\]
Dividing by \(q\) proves the last equation of (2) with the indicated order, completing \(3\Rightarrow4\).

Conversely the three coefficient identities cancel the constant, positive and negative group terms in (14) after clearing denominators.
Left evaluation kills the factor \(t-S_2\) on the far left by cancellation of successive powers.
The other side gives the polynomial intertwiner \(G=\Phi_2(\widetilde A)\).
In the formal Laurent identity the \(t^{-1}\) coefficient pairs the term of degree \(k\) with \(S_j^k\) on the prescribed side, giving \(G=\Psi_1(\widetilde B)\).
Only finitely many terms enter that coefficient.
Since \(q(S_2)G=Gq(S_1)\), division on the two sides gives the same affiliated intertwiner over \(D_\Gamma\).
This proves \(4\Rightarrow2\) and realizes every solution.
Independence in (6) determines \(A\), and \(tI_{n_2}-\Lambda_2\) has monic determinant, so the last equation of (2) determines \(B\) uniquely from \(A\).

For (15), moving powers and the inverse denominator past \(F\) places them on the left of the evaluated \(A\), leaving the constant coefficients of the input matrix on the right.
For each weight the product identity is \(c_{2,a}BB'=A c_{1,a}B'=AA'c_{3,a}\) with system 3 as the new source.
The same multiplication works for adjoints of the weights and for \(tI_{n_j}-\Lambda_j\), including zero extensions of the weights to missing labels.
For bounded \(F\) the commutator of the graph row has first block \(-P_2F+FP_1\) and second block zero.
The kernel argument therefore gives condition 3, and conversely the bounded inverse of \(Q_{11}\) has commutator \(-Q_{11}^{-1}[P_1,Q_{11}]Q_{11}^{-1}\).
Multiplication by \(Q_{21}\) recovers the claimed finite-rank property.

### Rank and centralizers

Replacing one row of the maximal-degree minor by any row of the polynomial basis yields zero or a signed maximal minor.
Thus \(W\operatorname{adj}(M)\) has degree at most \(d\), retains its column span over \(K\), and has the nonzero leading scalar of \(\det M\) times \(I_r\) on the selected rows at degree \(d\).
For \(d=0\) a constant left inverse suffices.
For \(d>0\) substitution of \(x=L y_1\) in the recursion places \(-V_{d-l}L\) in the first block column of \(C\) and the identity in block \((l,l+1)\) for \(l<d\).
The last equation uses zero in place of \(y_{d+1}\).
This is precisely (5), even when \(d=1\), so the affiliated kernel vanishes.
Only the chosen polynomial bases require this property.

In the affiliated right modules, (15) puts the image of the evaluated basis of \(\operatorname{im}_K A\) inside the image of \(F\).
It puts the image of the evaluated basis of \(\ker_K A\) inside the kernel of \(F\).
By the [support identities](../literature/JZ19/Yin_U001.md#regular-closure-definitions), these inclusions give projection trace lower bounds \(r\) and \(n_1-r\), respectively.
A zero-dimensional space contributes the trivial lower bound.
The unnormalized traces add to \(n_1\) by polar decomposition, forcing equality in both bounds, and the two invertible pencils \(tI_{n_j}-\Lambda_j\) in (2) give \(\operatorname{rank}_K B=r\).

For identical systems the solution space is a unital subalgebra of a finite-dimensional \(K\)-algebra.
Evaluation preserves sums and products and sends \((tI_n,tI_n)\) to \(S\), so uniqueness and the classification identify it with each stated centralizer.
When \(\Lambda=0\) one has \(A=B\), and \(c_a^*\) is a scalar multiple of \(c_a^{-1}\).
Clearing a scalar denominator therefore leaves exactly the constant commutant coefficient by coefficient.
For irreducible weights any eigenspace of a commuting constant matrix is reducing by finite-dimensional unitarity up to scale, so a nonzero such eigenspace is the entire space.
Different numbers of source and target copies preserve the hypotheses separately and give the rectangular rank assertion.

For the example the two differences are \(h,h^{-1}\), and the joint constant commutant is scalar.
The cross terms in \(S^2\) vanish by anticommutation, and \(YI_2\) commutes with both terms of \(S\).
Membership in \(\mathbb C(S)\) would force a rational square equal to \(t^2-1\) by injectivity, contradicting the odd vanishing order at \(1\).
Thus the proposed simpler simultaneous commutant description would miss an actual group-ring element.

### Sources and limits of the applications

I checked [C131 v1](../../claims/Yin_C_A0131_v1.md#decision-group-algebra-criterion) in both directions, including the [outer denominators](../../claims/Yin_C_F0068_v1.md#2-an-affiliated-tensor-criterion), and reused the corresponding [independent verification](Yin_R_A0172_v2.md#whole-finding).
[JZ19, Propositions 6.1 and 4.2](../literature/JZ19/Yin_U001.md#epic-rank-linearization) give the tensor identity on the regular closure and the reverse inclusion through its dominion in \(U\).
For a finite marking, generator differences span the balancing relations by telescoping, including inverses.
Clearing both outer lists with the given entry included in each and negating the tensor operators gives the sign \(sP_e b-aP_e t\).
Conversely the commutator tensors vanish after balancing and the two outer units cancel for that same entry.
This reasoning needs neither a free marking nor uniqueness of the tuple.
The identification of finite-rank tensors in (8) uses only the pairing, so finite generation enters solely in the application to the marked equation.

I used the recorded journal inspections of JZ19 and MSY23 for the stated regularity, support and finite trace facts and accepted those inputs without a fresh audit of the original proofs.
The cited v3 results here use neither the preprint geometry nor its spectral estimates.
I make no priority finding.

For [A0003](../../tasks/Yin_T_A0003_v3.md#contract), each entry has its own existential fraction pair and tuple for a fixed marking.
The conjunction over all entries is equivalent to membership of the matrix over \(R_\Gamma\), hence over \(D_\Gamma\) by the classification.
This eliminates the [additional test](../../claims/Yin_C_A0131_v3.md#statement) for the conjunction and gives individual deletion for a scalar commuting with the specified scalar \(T\).
The deduction does not test one isolated entry of a larger intertwiner.
For [A0001](../../tasks/Yin_T_A0001_v1.md#contract) every group-ring intertwiner satisfies condition 1 and has kernel trace \(n_1-r\).
The result also applies to the indicated regular-closure intertwiners without torsion hypotheses.
No argument here converts arbitrary group-ring matrices or arbitrary affiliated elements into the required intertwiners, so both universal questions remain open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Whole-proof finding](#whole-proof-finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Whole-proof finding](#whole-proof-finding) | [Statement](../../claims/Yin_C_A0394_v4.md#statement) | Both systems, all equivalences, evaluations, uniqueness, rank, composition, centralizers and the simultaneous and scalar deletion assertions. |
| [Whole-proof finding](#whole-proof-finding) | [Argument](../../claims/Yin_C_A0394_v4.md#argument) | Whole argument through (1)–(15), including unbounded graphs, word descent, rank bounds, the constant term example and both Task applications. |
| [Whole-proof finding](#whole-proof-finding) | [C394 v3](../../claims/Yin_C_A0394_v3.md#decision-reviewed-regular-band-annihilators) | Arbitrary amplified constant shifts and the kernel, image and regular-projection commutator calculations. |
| [Whole-proof finding](#whole-proof-finding) | [C394 v2](../../claims/Yin_C_A0394_v2.md#the-projection-onto-words-ending-in-the-free-generator) | Componentwise terminal projection, identity fiber and both commutator signs. |
| [Whole-proof finding](#whole-proof-finding) | [C131 v1](../../claims/Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Trace pairing at arbitrary multiplicity and both directions of the unrestricted criterion for a finite marking. |
| [Whole-proof finding](#whole-proof-finding) | [C131 v2](../../claims/Yin_C_A0131_v2.md#linear-pencils-for-scalar-rational-operations) | Scalar Gram pivots for the injective group-ring matrices in (1). |
| [Whole-proof finding](#whole-proof-finding) | [JZ19](../literature/JZ19/Yin_U001.md#regular-closure-definitions) | Regular closure, relative inverses in matrix rings and the affiliated image and kernel modules. |
