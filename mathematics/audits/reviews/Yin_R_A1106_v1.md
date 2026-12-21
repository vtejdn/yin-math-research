---
author: Yin
---
# Greatest Sylvester ranks over a real valuation ring and at finite height

## Finding

At 2026-12-21T20:33 UTC I independently checked the full [statement](../../claims/Yin_C_A1154_v1.md#statement) and [argument](../../claims/Yin_C_A1154_v1.md#argument) of C1154 v1 for Yin at Git content hash `a71c23acf7b3561bbccaa5b3fe11db7e65fe97ea`.
I worked as a separate reviewing agent with no role in proof development or repair.
I received the fixed claim, its scope and access to the applicable rules and mathematical inputs.
I formed my findings from the argument, the stated uses and the underlying mathematics before consulting assessments or prior proof reviews.

The proof establishes both greatest extensions in (1), the finite power calculation and the affine, topological, order and face assertions.
The comparison covers arbitrary competing extensions of \(r\).
The multiplier characterization uses a coefficient section as in C1151, available in the enlarged field even when none is given in the original ring.
This finding gives no Task completion judgment.

### Two finite comparisons

Translation and its inverse preserve each total degree filtration.
Compressing the translated output in (2) keeps one diagonal copy of \(P(y)\) per input monomial, also for rectangular blocks.
At the trivial valuation on \(l(y)\) the finite mass in C1151 is \(b_{l(y)}(P)\) and the eventual output sum for each \(\ell\) is \(b(P_\ell)\).
The ratio of the two denominators in C1151 (4) tends to one.
Thus the normalization by the input dimension gives precisely the stated limit.
Only the translation idea of C1038 is used here.

For (3) the change of modulus costs at most \(nN\sigma(W^N)\) before normalization.
Multiplication by \(w\) sends each successive product to the next plus its corresponding root times the current product, with the final next product zero in the quotient.
Consequently polynomial multiplication has the indicated diagonal blocks even for repeated roots.
In C1022 the scalar variable is the multiplier of \(W\), with coefficients in the original algebra.
The forbidden sublevel misses \(1\), so its finitely many rescalings omit a common nonzero choice in the infinite field \(l\).
This gives (3) after dividing the triangular bound by \(N\).
At \(W^N=0\) the multiplication representation is unital and repeats constants \(N\) times, proving attainment including \(N=1\).

### Splitting and extending a competitor

In C982 the addition map on \(V\times U\) has kernel identified with \(V\cap U\), giving the dimension identity for sums.
The image and kernel formulas therefore apply throughout the splitting on all left modules.
For the product bound on \(h_a\), one uses inclusion in \(\operatorname{im} X\) and subtracts the dimensions of the two kernels of \(X\) on \(\operatorname{im}Y\) and \(a\operatorname{im}Y\).
For the triangular bound, the intersection of \(J\cap aL^m\) with \(J\cap\ker a\) lies in \(aL^m\cap\ker a\), of dimension \(m(\sigma(a)-\sigma(a^2))\).
Their sum lies in \(J\).
After subtraction the remaining contribution from \(J\) is at least \(h_a(X)\) less this error.

Divisibility gives the limits in (4) and makes the error vanish at both ends.
Normalization is needed only for a positive mass.
At infinity, multiplication by a fixed nonzero scalar shifts the limiting parameter by a constant, so the first part has full scalar ranks after normalization.
The Sylvester product inequality then preserves matrix ranks under clearing denominators.
The second part has vanishing tail.
At zero the consecutive drop at \(c>0\) is bounded by \(1/(1+\lfloor c/s\rfloor)\) using the preceding drops.
This kills the reduction ideal in the second part and gives (5) for the normalized first part by taking the right limit.
The two endpoint masses in C1151 show that the candidate dominates the greatest residue rank after reduction, and C1028 gives the required comparison after localization.

Completion preserves every positive cutoff by approximation.
For the untruncated ring the factor \(u_s\) bounds the discrepancy on \(n\) columns by \(n\sigma(u_s)\), uniformly over all simultaneous approximations of the finite coefficient list.
Domination extends the valuation with its original normalization since inverses of excluded scalars stay in the maximal ideal.
The terms of least order in a minimal polynomial place each new value in the divisible hull of the original group.

In (6) the old bound and completeness make the old span closed.
Translation within the coset and rescaling preserve the shortfall from the best attainable value.
The normalization of the new vector and possible cancellation with the old span cost at most \(2\epsilon/(3b)\) per step.
Hence multiplying the coordinate matrices by \(a=u_\epsilon\) gives entries of order at least \(0\) or \(T\), respectively for integral scalars or scalars of order at least \(T\).
In the discrete case the maximum is attained because the larger group lies in \(\gamma\mathbb Z/b!\).
A term with basis value in \([0,\gamma)\) can reach \(T\in\gamma\mathbb Z\) only if its coefficient has value at least \(T\).
This explains why the original rounded height must be retained.

The defect in the product inequality and the discrepancy on the original matrices are each bounded after normalization by \(n(1-\sigma(a))\) for the relevant input width.
They vanish by (5), or identically for the discrete construction.
Taking a common cluster point gives all the axioms simultaneously.
Every finite set of constraints on the algebraic closure occurs over one finite subextension, so compactness suffices without compatible choices of bases.
Divisibility by original scalars preserves the vanishing tail.

### Regular parameters and the two limits

The actual coordinate algebra is an integral finite type \(l\)-algebra, and the product of the chosen functions is nonzero.
The alteration gives a finite extension of its function field, embeddable over that field into \(K'\).
The graph argument uses properness after base change and separatedness of the projective compactification.
The resulting center has residue field \(l\) by domination and the chosen constants.
The regular intersections have the stated codimensions, so the sum of any \(q\) component ideals has image of dimension \(q\) in the cotangent space.
Their individual generators thus belong to one regular system of parameters.
Each generates a prime ideal, and division of a power of their product in the domain gives the claimed factorization even for functions with multiplicities.
In characteristic zero the smooth strict transform retains the generic point, and principalizing the product there preserves the function field.
At each blowup a generator of smallest finite order gives integral ratios in the selected chart.

When the local ring \(D\) has dimension zero it equals \(l\) and the comparison is on constants.
Otherwise the graded monomial bases and Krull intersection justify the injective expansion in the completion.
Truncating in total degree \(m\) gives order at least \(m\min_j\gamma_j\) for the error at the actual parameters.
In (7) all \(a_j\) are eventually positive, the evaluating ratios are integral, and each omitted term has order at least \(N\delta_N\ge T\).
Hence (3) applies without error in (8).
Applying (2) first to the actual restriction on \(B\) is essential.
The finite restriction infimum in C1028 gives monotonicity up to \(r_l\).

The section in a realizing field can contain \(l(y)\) by extending its transcendence basis over \(l\).
Composition of natural field extensions gives exactly \((r_l)_{l(y)}\) there on constants from \(l(y)\).
At height \(N\delta_N\) multiplication by \(w\) has factor \(1-1/N\) on all those constant matrices.
Thus the finite test of C1151 identifies the normalized multiplication rank with \(F_{Z,\beta_N}(N\delta_N)/(N\delta_N)\).

For fixed \(\ell\), cancellation using the residue field gives nested bases of distinct orders.
The substituted monomials times units retain distinct orders eventually, while all original relations in the indicated degrees persist.
This fixes the dimensions and coefficient matrices on both sides.
Off the finite set of weight differences the row orders eventually agree.
The normalized row sums lie between zero and \(n\), so integration passes to the limit and the moving endpoint costs at most \(n|N\delta_N-T|\) before normalization.
The upper estimate at \(\beta_N\) and lower one at \(\alpha\) then differ by at most \(n(1-H_\ell/H_{\ell+d})\) in the limit.
The lower set count in C1150 uses only a monomial order and linear independence, so this tends to zero over the present field.

Without a cutoff the two errors in (9) come from evaluating the remainder and from (3).
Both vanish with the scalar tail.
The first nonzero homogeneous part survives the independent substitution \(x_j\mapsto y_jw\), ensuring the required field embedding.
All coefficient vectors remain in the finite span of the coefficients of \(Z\) over \(l(y)\).
Thus C1046 applies on the tensor subring and bounds each normalized truncation by the natural rank over the Laurent series field.
Its restriction to the common fraction field agrees with the restriction from \(K'\) by composition in C1028.

### Dependence on the original rank

Enlarging the valued field preserves the polynomial orders over \(k\), and C1151 (4) fixes the measure from these data.
The height rank kills differences of lifts because the original cutoff ideals at \(t\) and \(T\) coincide.
C1028 and the uniform approximations of C1151 (8) give continuous affine order preserving candidates, allowing the two splittings to be recombined at their respective restrictions.
Restriction reflects the order.
The matrixwise gaps to the greatest extension of the restriction are continuous nonnegative affine functions, so their common zero set is a closed face.

### Sources and limits

I checked the cited project arguments at their uses and compared the corresponding findings in [R940](Yin_R_A0940_v1.md#finding), [R981](Yin_R_A0981_v1.md#finding), [R987](Yin_R_A0987_v1.md#finding), [R997](Yin_R_A0997_v1.md#finding), [R1005](Yin_R_A1005_v1.md#finding), [R1101](Yin_R_A1101_v1.md#finding) and [R1103](Yin_R_A1103_v1.md#finding).
I used the recorded [Jiang–Li inspection](../literature/JL21/Yin_U002.md#jl21-u002) for the normalized infimum, continuity and composition through C1028.
The finite positive one-variable convention in R1103 causes no endpoint issue here.

I checked the Stacks Project, Commutative Algebra, version `ed88ff78`, [Lemma 50.2, Tag 00IA](../../literature/pdf/The26b--algebra-20261002.pdf#page=117), [Lemma 51.4](../../literature/pdf/The26b--algebra-20261002.pdf#page=121) and [Lemmas 106.1–106.4](../../literature/pdf/The26b--algebra-20261002.pdf#page=253).
The domination lemma permits the prescribed algebraic closure as ambient field.
I checked de Jong's [§2.4](../../literature/pdf/dJ96.pdf#page=6), [§2.20](../../literature/pdf/dJ96.pdf#page=12) and [Theorem 4.1](../../literature/pdf/dJ96.pdf#page=17) in the published article for the reduced divisor and proper alteration in any characteristic.
I checked [Włodarczyk, Theorems 1.0.1–1.0.2](../../literature/pdf/Wlo05.pdf#page=3) for the additional characteristic zero observation.
I accept these source statements at the indicated hypotheses without a full review of their proofs.

For attribution of the basis argument I checked [Chen and Moriwaki, arXiv:1510.06921v2, §1.3.1, pp. 6–7, Proposition 1.3](https://arxiv.org/pdf/1510.06921#page=7).
The norm \(\exp(-v)\) on \(F\) is ultrametric over the complete base \(\widehat K\), so the extension of the norm to scalars in the completion is automatic.
The proposition gives \(\alpha\)-orthogonal bases for every \(0<\alpha<1\) and orthogonal bases for a discrete absolute value.
C1154 proves the rescaled estimate (6) directly.
I found no unresolved source dependency in this argument.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1154_v1.md#statement) | Both rings, (1), arbitrary extending ranks, the finite power calculation, affinity, continuity, order and closed faces. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1154_v1.md#argument) | Whole argument (2)–(9), splittings, discrete and dense value groups, regular parameters, finite and infinite height comparisons and the final face argument. |
| [Finding](#finding) | [C1028](../../claims/Yin_C_A1028_v1.md#decision-reviewed-maximal-extension) | Greatest natural extension over algebraically closed constants, normalized infimum, order, continuity, affinity and composition. |
| [Finding](#finding) | [C1151](../../claims/Yin_C_A1151_v1.md#decision-reviewed-abstract-orders) | Multiplier tests, scalar bounds, uniform approximation, both endpoint masses, realization, section independence and row bounds. |
| [Finding](#finding) | [C1150](../../claims/Yin_C_A1150_v1.md#decision-reviewed-finite-orders) | Lower set count and error width (2) for the fixed polynomial spaces. |
| [Finding](#finding) | [C1022](../../claims/Yin_C_A1022_v1.md#decision-reviewed-generic-center) | Zariski closed sublevels for the one-variable polynomial matrix in (3). |
| [Finding](#finding) | [C982](../../claims/Yin_C_A0982_v1.md#decision-reviewed-arbitrary-base) | Inclusions, images, kernels, projections, sums and intersections on all left modules. |
| [Finding](#finding) | [The26b](../literature/The26b/Yin_U001.md#finite-extension-valuation) | Domination in Tag 00IA for extension to the algebraic closure. |
| [Finding](#finding) | [dJ96](../literature/dJ96/readme.md#yin) | Theorem 4.1 with §§2.4 and 2.20 for the integral affine variety and prescribed proper closed set. |
| [Finding](#finding) | [The26b on regular rings](../literature/The26b/readme.md#yin-on-regular-parameters) | Lemmas 51.4 and 106.1–106.4 on injection into the completion, graded pieces, regular quotients and prime parameters. |
| [Finding](#finding) | [Wlo05](../literature/Wlo05/readme.md#yin) | Theorems 1.0.2 and 1.0.1 for birational resolution and principalization in characteristic zero. |
| [Finding](#finding) | [C1046](../../claims/Yin_C_A1046_v1.md#decision-reviewed-laurent-rank) | Normalized finite truncations bounded by the Laurent rank on the tensor subring over \(l(y)\). |
| [Finding](#finding) | [C1038](../../claims/Yin_C_A1038_v1.md#decision-reviewed-generic-bound) | Generic comparison and polynomial translation as antecedents of (2). |
