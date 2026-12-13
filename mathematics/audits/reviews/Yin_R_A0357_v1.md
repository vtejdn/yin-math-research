---
author: Yin
---

# Independent review of three-term pencils with a one-dimensional edge defect

## One-dimensional edge

At 2026-12-13T00:52 UTC I reached this finding for Yin on the whole [working candidate dated 2026-12-13T00:49 UTC](../../claims/Yin_C_A0415_v1.md#decision-one-dimensional-edge).
I was a separate reviewing agent with no role in developing or repairing the proof.
I received the fixed claim, the assignment and the human research objective, without development dialogue, drafts, defenses or previous verdicts on the candidate.
I reconstructed the argument and reported my initial findings before consulting the earlier reviews of its inputs.
I find the full [statement](../../claims/Yin_C_A0415_v1.md#statement) proved at its stated scope.
The source evidence suffices for the uses below.

### Ordered products and finite intervals

Moving all powers of \(y\) to the left leaves a product of the \(x_j\) and their inverses, and the remaining power of \(y\) is the height.
Thus \(J=N\rtimes\langle y\rangle\) and the prescribed lamp map on \(N\) intertwines the shifts on generators, hence everywhere.
It extends to the marked wreath quotient, whose lamp subgroup conversely gives (1).
The argument permits torsion elsewhere in \(J\).
Each \(x_j\) has infinite order, so its left action on each right coset of its cyclic subgroup is a bilateral shift.
Factoring polynomials gives injectivity for every nonzero scalar polynomial, hence an affiliated inverse by finiteness.
Right coset decompositions preserve and reflect supports and units also for matrices, with the original trace on the identity coset, as in [the subgroup finding](Yin_R_A0275_v1.md#exact-one-sided-criterion-over-the-actual-subgroup-division-ring).

For (10), clearing the denominators of the leftmost variable by multiplication on the left preserves the order of every remaining product.
Independence of the commuting variables detects zero exactly by vanishing of every collected coefficient.
On the kernel \(L\) of that variable's coordinate, all the other coordinate homomorphisms still send their own letters to one and the other remaining letters to zero.
This is the entire height hypothesis needed for induction inside \(L\), starting with complex constants.
The induction yields an affiliated unit in \(U_L\) for each surviving coefficient.
For the column \(F\) of coefficients, \(R=(1+F^*F)^{-1}\) is an affiliated unit and \(\|FR\|\le1/2\) by polar decomposition.
In particular the highest surviving coefficient times \(R\) is bounded and injective.
For the highest surviving index \(k\) and last occupied input height \(h\), the final output layer uses just \(u^k F_k R u^h=u^{k+h}(u^{-h}F_k R u^h)\).
This excludes a nonzero finitely supported list of layers in the kernel.

I checked the extension of [the finite coset estimate](Yin_R_A0353_v1.md#amenable-actions) from group-ring entries to these bounded blocks.
For \(m\) consecutive input layers and bandwidth \(w\), the restricted closed range is supported on at most \(m+w\) layers and included in the global closed range.
Its projection is therefore dominated on these layers by the compression of the global range projection.
Right translation of the trace vector gives the same diagonal trace in each layer.
The restricted rank is \(m\), so the global scalar rank lies between \(m/(m+w)\) and one for every \(m\).
Thus the regularized element is a unit in the affiliated algebra, and removal of both invertible factors proves (10).
No commutation across heights or bounded inverse of the extreme coefficient is needed.

For \(M\), the identity \(x y^j=y^j x_j\) gives the diagonal block in (11).
The incoming block is \(BCv_{j-1}\), and the last output \(Bq_{m-1}\) vanishes exactly when \(q_{m-1}=0\) because \(B\) has rank \(p\).
The two compressions in [the interval review](Yin_R_A0167_v1.md#cyclic-windows) give
\[
 m\nu_J(M)-\operatorname{rk}_J(M)\le d_m\le m\nu_J(M)
\]
with unnormalized matrix trace, including when the true bandwidth is zero.
This proves (12) with no discreteness assumption.
For an affiliated matrix \(D\), its inverse on its supports, extended by zero, satisfies \(D^\dagger D=I-\pi_{\ker D}\) and \(DD^\dagger=\pi_{\overline{\operatorname{im}D}}\).
Thus its right kernel and image modules are exactly the modules of the two corresponding projections, with the same dimensions as the Hilbert kernel and closed range.
All rational eliminations in a single variable extend by evaluating the invertible row and column operations and their inverses.

If \(l=0\) the first occupied layer cannot solve (11).
Otherwise \(a(x_j)\) cuts out the image of \(A(x_j)\), and \(ASA=A\) makes \(-SBq_{j-1}\) a particular solution exactly on the allowed inputs.
The kernel basis \(k(x_j)\) then determines \(u_j\) uniquely.
Consequently (13) gives a bijection of right modules with the parameter lists satisfying (14) and the last condition of (11).
This gives \(d_m\le lm\).
For \(l=1\) each scalar product in the expansion of a coefficient in (14) uses each intermediate height exactly once.
The first nonzero \(H_d\) therefore gives a unit at distance \(d\) at every translate.
In the equation at height \(d+i\), the terms with parameter index above \(i\) vanish by smaller distance and those below \(i\) vanish by induction.
This leaves at most \(\min(m,d)\) parameters.
If all \(H_d\) vanish, the last map has just \(p\) outputs and costs at most \(p\) dimensions.
Dividing by \(m\) gives zero and one respectively.

The spans \(W_r\) increase and obey the stated recursion because the next argument of \(T\) is independent of every preceding choice.
Equality at one step propagates, and \(p\) strict increases exhaust the space.
Clearing denominators on the product of the cofinite evaluation sets detects the rational identities by successive polynomial identities.
Thus testing \(1\le d\le p\) detects annihilation of \(W_p\) by every \(L\), including the vacuous test at \(p=0\).
The same calculation applies to the free pair through its marked wreath quotient.
It works for every allowed choice of bases, inner inverse and rank factorization.

### The first transition and the two dimension bounds

At nullity strictly between zero and one, the preceding calculation gives \(l\ge2\).
A failure of full column rank of \(K\) gives a nonzero rational column in \(\ker A\cap\ker C\), of evaluated rank one.
A failure of full row rank of \(L\) similarly gives a nonzero left annihilator, since \(yA_2=B y C\).
The square kernel and cokernel dimensions agree, so both failures are impossible.
If \(L(x_1)K(x_0)\) were a unit, all its translates would be units and (14) would leave only the last \(l\) coordinates, contradicting (12).
The singular square product thus has a nonzero kernel already over the subgroup of the two letters.
Injectivity of \(K(x_0)\) and the relative inverse identify its image on that kernel with the intersection of its image module and the kernel module of \(L(x_1)\).
The intersection is the module of the meet of the two projections, as seen by stacking their complements.

For a free pair these complements are bounded rows over the respective free cyclic factors.
The [two-row finding](Yin_R_A0020_v13.md#whole-finding) applies with constant matrix base of size \(p\).
For \(W\) the range of the support of the expected meet, let \(r=\dim W\).
The first restricted row has kernel dimension \(a_0\) by one-variable elimination on \(K\) and a constant basis of \(W\).
The second has the same restricted kernel as \(L\), hence rank \(b_0\).
The meet has trace \(r-(r-a_0)-b_0=a_0-b_0>0\).
At \(W=0\) the difference is zero, and at the full space it is \(l-l\), so \(W\) is nonzero and proper.

The map \(C\) injects the edge kernel onto \(E(z)\).
Its inverse image of \(W\) is a proper constant subspace since \(C\) is onto, and the edge restricted there has field nullity \(a_0>0\).
Using a constant basis gives exactly the rectangular input to [the free rank formula](Yin_R_A0339_v1.md#strict-free-rank) with one free letter and trivial coefficient group.
The maximizing \(V\) has positive dimension and is proper, with \(\dim(A_0V+A_1V)=\dim V-a_0\).
The third image adds at most \(r\) dimensions, so strict expansion forces \(r\ge a_0+1\).
If a proper nonzero \(h\)-dimensional subspace of the dual had joint transpose image of dimension at most \(h\), its image annihilator would contain an \((n-h)\)-dimensional space mapped by all original coefficients into the annihilator of the given subspace.
This would contradict (5).
For the transpose, \(B^{\mathsf T}\) is onto and injects the transpose edge kernel onto \(\operatorname{im} L^{\mathsf T}\).
Restriction of these \(l\) independent functionals to \(W\) has rank \(b_0\).
The intersection with \(W^\circ(z)\) thus has dimension \(l-b_0>0\), giving \(p-r\ge l-b_0+1\) by the same argument.
Adding proves (6) without requiring an assertion about transposition of a noncommutative rank.

### Rectangles and the three orientations

Eliminating a square affiliated unit of size \(j\) uses invertible triangular operations on both sides.
If the remaining rank is positive, a nonzero residual entry has rank in \((0,1]\) by faithfulness.
The corresponding original border therefore has rank in \((j,j+1]\), bounded by the initial rank \(r_*\).
An integer step gives another square unit, so a noninteger step must occur by size \(\lfloor r_*\rfloor+1\).
The empty start covers \(r_*<1\).
This argument selects original rows and columns, preserving an upper bound on the rank of the third coefficient.
Minimal square size then forces nullity in \((0,1)\).
A shrunk subspace would already contribute one dimension.
An equality on a proper nonzero subspace gives smaller square diagonal blocks after constant changes of bases, again preserving the coefficient rank bound on each block.
The first kernel embeds and the full cokernel maps onto the second cokernel.
Both block nullities are thus below one, hence zero by minimality.
Their affiliated inverses invert the triangular pencil, a contradiction.
This proves strict expansion and excludes \(p\le4\) by (6).
Dropping the bound gives the unrestricted minimal square reduction over complex coefficients.

For \(J=V(P)\) with \(P=V(Q)\), elimination of \(a,h_1,h_2\) leaves precisely the relations of \(P\) evaluated on the two words of C413.
Each word lies in the derived subgroup of the free group, and every marked relator of \(P\) has zero exponent sums because \(P\) maps onto the prescribed basis of \(\mathbb Z^2\).
Substitution therefore puts every relator in the second derived subgroup.
The pair at any vertex is a free basis before passage to the quotient.
For instance from \(x^{-1},x^{-1}y\) one recovers \(x\) by inversion and then \(y\) by left multiplication by \(x\), with inverse substitutions in both directions.
Swapping the letters and the order gives the other choices.
The free metabelian quotient thus supplies the marked wreath quotient in each orientation.

In the embedded base \(x,a\) are free.
The element \(c=a^{-1}x\) has exponent vector \((-1,1)\) after killing \(P\) and abelianizing in \(a,x\).
Every nonzero power misses both associated subgroups, whose respective images lie on coordinate axes.
With \(u=x^{-1}y\) the first associated subgroup is conjugated by \(x^{-1}\) and the other unchanged, preserving that test.
For either stable letter \(t=y,u\), both types of Britton pinch are excluded between nonzero powers of \(c\).
Reduced alternating words with a stable letter survive, and pure powers of \(c\) survive in the base.
Since \(t^{-1}x^{-1}t x=c\) in both cases, the pairs \(t,x^{-1}t x\) are free.
Inverting a conjugator amounts to conjugating and interchanging the pair.
Reversing an edge sends \((u,v)\) to \((u^{-1},u^{-1}v)\) and inverts both consecutive conjugates.
This verifies all six choices in (7).
Left translation simply permutes the constant coefficients after changing the pair.
Each endpoint rank is bounded by the generic rank of its homogeneous edge, even when the endpoint corresponds to infinity, by the nonzero minor there.
Applying (6) in every direction gives (8), including \(5\le p_i\le n-2\).

### Universal scope and the two tests

I used [the orbit finding](Yin_R_A0355_v1.md#conjugacy-orbit) for the unchanged embedding, word tests, orbit construction, nullity transfer and linearization.
An arbitrary complex rectangular failure over a torsion-free group restricts to its finitely generated support subgroup.
The [two-letter template](../../claims/Yin_C_A0395_v1.md#the-sequence-and-the-oracle) at index zero permits the prescribed mass \(1/2\) in a torsion-free two-marked group, regardless of the initial noninteger value.
Applying the embedding words twice recovers its marking in \(V(V(Q))\).
The two extensions preserve torsion-freeness and the inclusions preserve the actual nullity.
Linearization still has one equation per added coordinate, with each variable using a fresh row and column and every new diagonal pivot in the reconstruction a signed identity or group element.
It preserves kernel dimension and gives disjoint diagonal variable projections after permutations.
The minimal square argument may change the coefficients to complex ones, yielding (8).
Conversely such a witness violates the original [A0001 contract](../../tasks/Yin_T_A0001_v1.md#contract).

For the integer test one keeps the linearization itself.
Given the enumeration program for \(Q_i\), the HNN presentation and the substitution give a program for \(V(Q_i)\) uniformly, and taking its torsion-free quotient leaves it unchanged.
Designated repeated copies in the original enumeration permit an increasing subsequence fixed independently of the pencil.
Its marked closure is the image of \(V\circ V\) by density, continuity and compactness.
The pair in the fixed ambient group at each such index has exactly the required marked subgroup.
At mass \(1/2\) there is no shrunk subspace.
Every opposite defect is at least two by (4) and the zero-defect case, and each coefficient rank is at least five by the rectangular conclusion.
Disjointness gives \(l_0=n-p_1-p_2\), whence \(n\ge12\).
These restrictions use only nullity in \((0,1)\), so they also hold at any such marking in this closure.

For each fixed triple and \(j\), the cut \(h_j\le3/4\) is clopen and the selected samples are dense in it.
The moments and the normalized truncated logarithms are continuous there at every fixed parameter and decrease to the zero mass.
On a nonempty cut the sample suprema equal the compact maxima, whose limits equal the maximum zero mass by nested closed superlevel sets.
Under integrality this maximum is zero, giving a single \(k\) with \(h_k<1/2\) throughout the cut and the required logarithmic limit.
The empty cut gives the stipulated vacuous cases.
At failure choose \(j\) so the mass-\(1/2\) point lies in the cut.
For every \(k\) the joint moment values occur on a sample by local constancy, and each normalized logarithmic supremum is at least \(1/2\).
This refutes both tests with the same triple, allowing the sample to vary with \(k\).
Composing the two finite word tests gives the same finite pattern check on \(Q\), with realizable patterns represented among the enumerated quotients.

### Source scope and remaining question

I checked the retained [affiliated algebra and support facts](../literature/MSY23/Yin_U004.md#msy23-u004), the [AP18 Theorem 7.2.8 inspection](../literature/Miy26/Yin_U004.md#miy26-u004) and the [common denominator calculation](../literature/Lin00/Yin_U001.md#bounded-fractions-and-common-denominators) at finite matrix size.
The cutoff here is the square of the column denominator there.
The [ordered quotient comparison](Yin_R_A0017_v3.md#whole-artifact-finding) concerns Linnell's Theorem 4 on pp. 50–51.
After the cutoff one can move the extreme coefficient to the left by conjugation and reverse the order on \(\mathbb Z\), so the injective coefficient meets its least-term hypothesis.
The local compression proof independently establishes the needed scalar conclusion.

For C7 I checked the [BBL21 interface](../literature/BBL21/Yin_U001.md#general-base-algebra-and-the-a0001-strategy-interface) and [trace calculation](../literature/BBL21/Yin_U001.md#trace-calculation-in-the-preprint) with the [source review](Yin_R_A0339_v1.md#source-verification).
After extension by the complement of the expected support the common kernel has invertible expectation in the finite-dimensional base.
Theorems 3.2 and 3.5(vii) of arXiv v2 apply at zero to the complements of the kernel projections with normalized trace.
The shifted kernels contain this extended common kernel, so bimodularity and invertibility of its expectation force both shifts to vanish.
Restoring the trace scale yields the two-row identity with the printed slips handled in the cited calculation.
For HNN normal form I used [the DW13 v3 inspection](Yin_R_A0304_v3.md#compatible-hnn-finding) on pp. 20–25 and the tree and Chiodo checks in the orbit finding, including Proposition 3.8 and Theorem 3.9 of Chiodo's arXiv v4 for recursive presentations.
I relied on the recorded source inspections within their stated limits and did not re-audit the original external proofs.
I found no outstanding source issue affecting this result.

No rank substitution for a singular matrix of ordered products at \(l>1\) follows from the scalar argument.
The bounds leave the larger pencils and the uniform decay problem open.
This finding concerns the reduction and the indicated integrality cases only.

## Review relationships

| Review | Relationship |
| --- | --- |
| [One-dimensional edge](#one-dimensional-edge) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [One-dimensional edge](#one-dimensional-edge) | [Statement](../../claims/Yin_C_A0415_v1.md#statement) | All hypotheses and conclusions (1)–(9), the free comparison, rectangular assertion, six markings and both universal tests. |
| [One-dimensional edge](#one-dimensional-edge) | [Argument](../../claims/Yin_C_A0415_v1.md#argument) | Whole proof including (10)–(15), degenerate parameters, strict and transpose restrictions, minimal squares, HNN words, subsequence and limits. |
| [One-dimensional edge](#one-dimensional-edge) | [Subgroup inclusion](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Affiliated embeddings, relative inverses, rank and reflection of units by right cosets. |
| [One-dimensional edge](#one-dimensional-edge) | [Coset estimate](../../claims/Yin_C_A0411_v1.md#decision-reviewed-amenable-actions) | Finite window compression in (8) and the extension proved here for bounded coefficient blocks. |
| [One-dimensional edge](#one-dimensional-edge) | [Interval bounds](../../claims/Yin_C_A0136_v1.md#interval-overlap-and-the-trace-estimate) | Both trace bounds and convergence for the cyclic height of the pencil. |
| [One-dimensional edge](#one-dimensional-edge) | [Two-row identity](../../claims/Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) | Equation (4) with bounded rows over free cyclic groups and constant matrix base. |
| [One-dimensional edge](#one-dimensional-edge) | [Free rank](../../claims/Yin_C_A0397_v1.md#decision-reviewed-strict-free-rank) | Equation (1) for one letter with trivial coefficient group, on both rectangular restrictions. |
| [One-dimensional edge](#one-dimensional-edge) | [Orbit and embeddings](../../claims/Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | Fixed group, presentations, word tests, continuity, conditional integral template, linearization and uniform tests after two substitutions. |
| [One-dimensional edge](#one-dimensional-edge) | [HNN normal form](../../claims/Yin_C_A0377_v3.md#normal-form-source) | Both pinch orientations for the original and changed stable letters and injection of the base. |
| [One-dimensional edge](#one-dimensional-edge) | [Ordered quotient](../../claims/Yin_C_A0004_v3.md#ordered-quotient-source) | Lin92 Theorem 4 as a scalar comparison after regularization. |
| [One-dimensional edge](#one-dimensional-edge) | [Contract](../../tasks/Yin_T_A0001_v1.md#contract) | Original complex coefficients, all torsion-free groups, arbitrary finite rectangles and unnormalized trace for the reduction only. |
