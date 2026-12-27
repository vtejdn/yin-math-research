---
author: Yin
---

# Strong convergence, rational inner inverses and the signed-letter matrices

## Finding

At 2026-12-27T17:34 UTC I independently reviewed for Yin the complete statement and argument of [Yin_C_A2108_v1 at its initial decision of 2026-12-27T17:31 UTC](../../claims/Yin_C_A2108_v1.md#decision-initial).
I was a separate agent outside proof development.
I formed my findings from the fixed text, the applicable Task contracts and the necessary mathematical inputs, without drafts, development discussion, author defenses or prior findings on this proof.
I then checked the selected decisions and review coverage of the direct dependencies.

**Mathematical conclusion.**
The proof establishes (1)–(3) with the stated quantifiers, including the closed range improvement and the simultaneous binary kernel in the original law.
The subgroup and expression choices precede sampling.
Compact uniformity in (1) and (3) does not give uniformity over arbitrary rational expressions in (2).
The result leaves open the universal questions on [integral nullity](../../tasks/Yin_T_A0001_v1.md#contract), [deletion of local commutation](../../tasks/Yin_T_A0003_v3.md#contract) and [lower bounds for the omitted-zero logarithm](../../tasks/Yin_T_A0006_v2.md#contract).

### Recovering the norm and spectrum

Adding total letter mass less than the slack in \(z\) preserves the strict norm inequality by the triangle inequality and dominates the old quotient convolution on absolute values.
Write \(q=\|a\|<1\) after this change.
Acting on the identity vector, the terms with \(kR<h\) vanish on the sphere of radius \(h\) and the remaining \(\ell^2\) norm is at most \(q^{\lceil h/R\rceil}/(1-q)\).
The inversion symmetry follows termwise.
For reduced \(uv\) the free tree forces a visit to \(u\) on the expanded walk, hence an original step endpoint \(uy\) within distance \(R\).
The remaining increment is \(y^{-1}v\).
Summing over splits overcounts by nonnegative terms, and appending the fixed return word is injective on the walks being compared.
This gives \(g(uy)\le m^{-R}g(u)\) and, by inversion, \(g(y^{-1}v)\le m^{-R}g(v)\).
Multiplication by \(C_R\) gives precisely reduced submultiplicativity and preserves exponential decay of the squared sphere sums.

The total mass consequence of C2106 includes conjugates of cyclically reduced trivial words.
It applies to this fixed weight before sampling.
Nonnegative summation over \(k\) and the fiber of the identity gives (5) without assuming convergence of the operator series in the quotient.
If the selfadjoint image had norm greater than one, faithfulness would give positive singular mass above \(1+\delta\) for some \(\delta>0\), contradicting summability of the even moments.
At each fixed moment order the marked length bound gives exact equality of traces once no nonempty reduced word in the expansion can be trivial.
For \(d\) columns the lower norm estimate uses \((\mathrm t((A^*A)^k)/d)^{1/(2k)}\), which tends to \(\|A\|\).
This accounts for the unnormalized trace.

For the scalar majorant, Cauchy–Schwarz costs at most \((\sum_{j=0}^D(j+1)^2)^{1/2}\le(D+1)^{3/2}\) and symmetrization costs at most two.
The identity-vector test bounds the coefficient \(\ell^2\) norm of each entry of \((A^*A)^k\) by \(\|A\|^{2k}\).
Taking entry errors at most \(\eta/d\) and then the matrix norm gives the displayed upper bound, whose multiplicative loss has \(2k\)-th root tending to one.
The zero matrix is immediate.
Finite nets suffice by the coefficient sum bound, and fixed mixed moments use the same word test.
On the common spectral interval the norm of the distance function controls one directed Hausdorff distance.
Finitely many continuous bumps of height one at net points force points of the approximating spectrum in their supports, giving the reverse bound by polynomial approximation.

### Fixed subgroups

Folding preserves the original loops, and consecutive inverse letters in a walk on the folded graph force immediate backtracking.
Pruning a base leaf removes a common conjugating path.
For a nonempty remaining graph of cycle rank \(r\le61\), the nonnegative degree excesses sum to \(2r-2\), giving degree at most \(2r\).
The case with no edges represents the trivial subgroup.
The language of all nonempty immersed paths is closed under inversion and taking nonempty subwords.
After the first edge, at most 121 distinct reduced successors remain.
Since \(1/129<\rho<1/128\), three exceptional weights add at most \(6\rho\) to the ordinary bound in (6).
When \(\bar t\) is extra, the two available extra letters both have state weight one.
Thus iteration contracts by at most
\[
 \max\{127\rho,(2+127\rho)/3\}<1.
\]
There are finitely many starting edges, and counting paths bounds the sum over distinct words from above.
C2106 (4) therefore excludes every nonidentity relation of the conjugate subgroup, hence of the subgroup itself by normality of the kernel.
There are only finitely many tuples in each fixed ball.

### Rational operations and dimensions

For each fixed expression the square inverses of step 1 persist with a common bound by Gram spectral convergence and equality of initial and final trace dimensions.
For step 2 right cosets give copies of the subgroup operator in either regular representation, with the trace tested in the identity coset.
This preserves the singular law and affiliated invertibility on the injectivity event.
Step 3 always gives a contraction.
These are finitely many simultaneous requirements.
Moving adjoints through the operations leaves rational expressions in the basis and its inverses.
In C833 the polynomial border has an invertible pivot of equal size in both evaluations.
Factoring through its free inner rank and subtracting that pivot size bounds the substituted rank, including for a difference of expressions.
Rank zero gives equality, so \(X\widetilde Y X=X\).

The idempotent \(\widetilde Y X\) has kernel \(\ker X\), since applying \(X\) recovers \(X\).
Its image and the image of \(P=I-\widetilde Y X\) are complementary on the affiliated columns.
Both ranks can only decrease and their sum stays \(d\), forcing equality individually.
For \(K=P^*P+(I-P)^*(I-P)\), the kernels of the summands intersect trivially and \(KP=P^*P\).
Consequently \(E=PK^{-1}P^*\) satisfies \(EP=P\), \(PE=E\) and \(E^*=E\).
It is the orthogonal projection onto \(\operatorname{im}P=\ker X\).
The Gram elimination of C1985 applies to actual affiliated units, including \(K\), so this formula lies in the stated division closure without any general integrality assumption on \(G\).

### Small singular values and logarithms

For each inverse from step 2, the positive tail at \(v\) equals the original singular mass in \((0,1/v]\) by polar decomposition.
C1740 applies on \(F\) with any sufficiently large fixed word bound.
Intersecting low spectral spaces for sums costs at most the sum of the discarded dimensions.
For a product, the right factor restricted below \(\sqrt v\) is bounded.
The further restriction is the kernel there of its composition with the left factor's high input projection, costing at most the dimension of that projection.
On this closed subspace both factors act in their domains and the product has strict pointwise bound \(v\) on unit vectors.
This proves the tail comparison including atoms at the threshold.
Adjoints preserve positive tails, and finite blocks reduce to sums after zero extension.
Changing constants on bounded threshold intervals preserves a positive exponent.

On the initial \([\epsilon,t]\) space the image under \(X\) is closed and preserves dimension by the lower bound \(\epsilon\).
If \(w=Xz\) also belongs to the low subspace of \(|\widetilde Y|\) below \(1/t\), it lies in the domain of \(\widetilde Y\).
The affiliated identity agrees with the composable operators there, so \(\widetilde Yw-z\in\ker X\).
Orthogonality of \(z\) to this kernel gives the strict contradiction in the proof for \(w\ne0\).
Normality as \(\epsilon\downarrow0\) gives the bound on \((0,t]\).

Scaling subtracts the same rank times \(\log M\) on both sides.
Subtracting the kernel projection in every summand removes exactly the zero atom.
After increasing the constant for \(y>1\), the integral bound is
\[
 \int_0^\infty 2jy e^{-jy^2} C' y^\alpha\,dy
  = C'\Gamma(1+\alpha/2)j^{-\alpha/2}.
\]
For support radius \(D\) one may take \(2\max(1,D)c_1<\gamma\) with the marked length constant of C2106.
All trace terms then coincide through \(\lfloor c_1 L\rfloor\), including the subtracted dimensions.
The two tails with the factor \(1/j\) cost \(O(L^{-\alpha/2})\), or exponentially little at a common gap.

### Closed range and the signed-letter test

The triangular inverse-letter pivot has group-ring inverse, so the positive polynomial factorization transports to \(A\oplus I_l=PQ\) through exactly \(\operatorname{rk}_F A+l\) coordinates.
Equality of the product rank with this size gives injectivity of \(P\) and density of the image of \(Q\).
Then \(\operatorname{im}P\subseteq\overline{\operatorname{im}PQ}=\operatorname{im}PQ\), forcing surjectivity of \(Q\) and closed range of \(P\).
Both Gram inverses are bounded and the indicated right and left inverses compose to an inner inverse whose original corner suffices.
A uniform positive bound on the norm of that corner excludes positive singular spectrum below its reciprocal.
The subgroup minor construction also works since its Schur complement has rank zero.
Reversing the inverses of a product is valid in the affiliated algebra, and the final factor \(I-g\) in the cyclic examples already supplies unit vectors with arbitrarily small image by the circle Fourier representation.

For the doubled column one has \((V_tDx)_t=(I+C)z\) and \(Jz=z\), giving the stated sign of \(B\).
On the free basis each surviving sequence at fixed ends gives a distinct reduced word of length \(m\), including under the inverted marking.
The squared coefficient sum is thus \(M_m\).
Applying the homogeneous inequality entrywise and then Cauchy–Schwarz gives the summable bound \((m+1)\sqrt{M_m}\).
The inverse of \(I-B\), the stacked left inverses and \(\|z\|=\sqrt2\|x\|\) give the free lower bound.
The minimum modulus varies by at most the operator norm difference, so its compact minimum is positive.
The positive contraction \(I-D^*D/M^2\) now transfers that margin by (1).
In C2105 (14) the line counts are zero or 128 and a singleton label survives collection, giving the binary vector on the same high probability event.

### Sources and limits

The sources suffice for these uses.
I checked the interfaces against [R2075](Yin_R_A2075_v1.md#finding), [R2074](Yin_R_A2074_v1.md#finding), [R787](Yin_R_A0787_v1.md#finding), [R1952](Yin_R_A1952_v1.md#finding) and [R1700](Yin_R_A1700_v1.md#finding).
The last review conditions its sharp count on C1739, whose [selected decision](../../claims/Yin_C_A1739_v1.md#decision-reviewed-word-index) accepts both counts.
Only existence of a positive exponent is needed here.
I accept [Haagerup, Lemma 1.4](../../literature/pdf/Haa79.pdf#page=7) at the statement and application depth recorded in U005, with the ordinary \(\ell^2\) norm and left convolution.
I checked Kapovich and Myasnikov, arXiv:math/0202285v1, Lemma 3.4 on p. 7 and Proposition 3.8 on p. 8 for the folding attribution.
The inclusion of loops and the bound in terms of \(r\) are proved locally.
This review uses the selected upstream results at these scopes and gives no new full audit of their underlying sources or the two original papers.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2108 v1 statement](../../claims/Yin_C_A2108_v1.md#statement) | All graph, fixed subgroup, expression and compact family hypotheses and all conclusions (1)–(3), including spectra, closed range and the binary kernel. |
| [Finding](#finding) | [C2108 v1 argument](../../claims/Yin_C_A2108_v1.md#argument) | Entire proof through (4)–(7), affiliated domains, logarithmic errors, examples and the strict test on the full regular space. |
| [Finding](#finding) | [C2106](../../claims/Yin_C_A2106_v1.md#decision-reviewed-weighted-words) | Graph law, all reduced trivial words, marked length, fixed languages and matching weights. |
| [Finding](#finding) | [C2105](../../claims/Yin_C_A2105_v1.md#decision-reviewed-path-concentration) | Signed marking, doubling, path coefficient sums, spectral radius and binary kernel on the original torsion-free examples. |
| [Finding](#finding) | [C833](../../claims/Yin_C_A0833_v1.md#decision-reviewed-free-pair) | Free polynomial inner rank, triangular word systems and rational substitution with valid pivots. |
| [Finding](#finding) | [C1985](../../claims/Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Affiliated column dimensions and matrix inversion inside the actual division closure. |
| [Finding](#finding) | [C1740](../../claims/Yin_C_A1740_v1.md#decision-reviewed-sharp-exponents) | Positive singular mass bound over the free basis and full square submatrix of the regular rank. |
| [Finding](#finding) | [Haa79 via U005](../literature/DR97/Yin_U005.md#haagerup-inequality-accepted-for-the-analytic-chain) | Lemma 1.4 for finite scalar polynomials, including homogeneous entries of the path operator powers. |
| [Finding](#finding) | [KM02](../../literature/pdf/KM02--arxiv-v1.pdf#page=7) | Support for the folding attribution on pp. 7–8, with the needed inclusion and degree estimate verified locally. |
