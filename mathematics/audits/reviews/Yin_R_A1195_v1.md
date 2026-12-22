---
author: Yin
---
# Independent review of the shift and positivity test at finite order

## Finding

At 2026-12-22T06:18 UTC I found that the [argument of C1244 v1](../../claims/Yin_C_A1244_v1.md#argument) proves its full [statement](../../claims/Yin_C_A1244_v1.md#statement) at Git blob `6a3931b284994a802127730f80f398f4f4790123`.
I reviewed the fixed claim for Yin in a separate agent context and took no part in developing or repairing the proof.
I received the scope, human requirements, applicable rules and access to the mathematical inputs without proposer discussion or defense.
I formed my initial findings from the statement, argument and relevant input mathematics before reading assessments or prior reviews.
This result concerns varying unitary representations and gives no determinant bound for the regular representation or Task completion verdict.

### Reduction to a rank with central scalars

The generators and inverses give a finite algebra generating set, so both presentation hypotheses of C990 hold for each finite indecomposable.
Its weight formula on finite modules counts dimension shares, and subtracting the indicated weights leaves a rank of residual mass zero when their sum is one.
The maximizing face for the finite list is therefore contained in the span of those module ranks.
The product of compact coordinate intervals includes every observation, and a point in all the tail closures is realized by a net indexed by neighborhoods and lower bounds on the length.
Thus the maximum on \(\mathcal L\) is attained and equals one by affinity and continuity.
The strict gap off any neighborhood of the maximizers forces the total weight there to vanish along approximating combinations.
On a finite coordinate list the remaining terms can be replaced by nearby maximizers, with bounded error on the discarded mass.
Eliminating affine dependencies realizes the convex hull of these maximizers as a compact image of a finite power times a simplex.
This justifies passage from closure to a finite combination, with every retained coefficient positive.

Truncation at an arbitrarily small positive exponential rate loses vanishing rank on each fixed finite family.
Products of fixed length multiply this rate by at most their length, and sums add only a bounded factor to the norm estimate.
This verifies closure of the family algebra and the tail hypothesis of C1212 for the coordinate evaluations, including after passage to a subnet.
The scalar \(z^q\) has zero rank, so its ideal changes no matrix rank by the product and sum bounds.
On the quotient \(z^a z^{q-a}=0\) for \(0\le a\le q\), while the scalar observations give both \(d(\ker z^a)\) and \(d(z^{q-a}V)\) the value \(a/q\) in the formula calculus.
These equalities persist in the finite product with the chosen weights.
By C982 the dimensions of projected equations over \(A\) pull back to ordinary dimensions on \(M\) divided by \(N\).
In particular \(P\subset Q\) on \(M\) is equivalent to \(d(P\cap Q)=d(P)\).
The projection and kernel identities control the change under an image or inverse image, so these replacements are valid in dimension over the product ring.

### The two bounds and the shift

The word rows span \(J^jM\) since telescoping applies on each stable submodule.
For odd \(q\) the column in the proof has Gram matrix \((DD^*)^q\), and for even \(q\) the power \((DD^*)^{q/2}\) already belongs to \(J^q\).
Each corresponding limit vanishes by positivity of the combination.
The integral bound forces the mass of \(x<1/q-\epsilon\) to tend to zero.
The row Gram bound controls the upper tails of each \(|g_i^*|\) by those of \(\Delta\), and adjoints have the same positive tails.
Consequently \(z^{-1}g_i\) satisfies the family condition before taking the quotient.
Removing the last letter from each word gives \(U_{j+1}\subset zU_j\), which yields both bounds in (1).

Left equality squeezes \(z^{q-2}U_1\) between two spaces of dimension \(1/q\), also for \(q=2\).
The scalar integrand \((2/q-x)_+\) is bounded by \(1/q+\epsilon\) off the vanishing lower tail.
On \(x\ge1/q+\delta\) it falls below \(1/q\) by at least \(\min(\delta,1/q)\), including on the kernel.
The bounded norm of \(\Delta\) makes the error from singular values above one vanish.
Hence every constituent attains the upper bound and \(x\to1/q\) in measure there.
This gives right equality.
Conversely right equality gives \(U_1=zV\) in dimension, and successive applications of the word row give \(U_j=z^jV\) in dimension.

Adjoint symmetry identifies all ranks of the conjugate dual with those of \(M\).
Equal total dimensions turn the C990 weights into equal multiplicities.
The resulting intertwiner and its adjoint solve the same equations, and the leading determinant coefficient excludes only finitely many phases for their Hermitian combination.
Thus the socle has dimension \(\dim M/JM\), so the socle hypothesis alone also forces equality in (1).
Orthogonality and dimension now identify \((J^{q-j}M)^\perp=J^jM\).
For any rectangle \(X\), multiplication by \(z^j\) on its image loses exactly the intersection with \(U_{q-j}\) in each output power, by (7).
This gives identical ordinary ranks on \(J^jM\) and \(M/J^{q-j}M\), of equal dimension, hence the isomorphism by C990.
For \(j=1\) the shift and its adjoint have the same kernel and image by the orthogonality identity.
Their induced maps between the quotient and image admit the same phase argument for each fixed invariant form.
Commutation with \(A\) gives the asserted images of all powers.

### Orthogonality on the middle layer

Evaluations of homomorphisms from the finite presentation of \(M\) give the cyclic subspaces \(Ev\), and finite sums give every invariant subspace in a power.
For \(H=(B\ \ C)\), the orthogonal complement of \(\ker H\) is \(\operatorname{im}H^*\) for the invariant nonsingular forms, including indefinite ones.
Requiring zero witness coordinates gives precisely \(Q\).
Centrality preserves \(P\), and \(P\subset U_m^n=(z^mV)^n\) in dimension gives \(z^bP\subset U_{m+b}^n\) in dimension.
Thus (3)'s premise gives (9).

For \(K\) the scalar observations of \(s\) and \(\min(1,e^{-L}/s)\) sum to one on the three ranges cut out by \(e^{-L}\) and \(1\), also at zero with the prescribed convention.
Since \(HK=0\) in the quotient, the complementary ranks identify the image of \(K\) with the kernel in dimension.
Projection gives \(P=YV^l\) in dimension, whereas \(Y^*Q=0\) follows exactly from \(K^*H^*=0\).
The image of \(z^bY^*Y\) therefore has dimension zero.
For \(0\le s\le1\) the observation of \(z^{(q+b)/2}s\) is half that of \(z^bs^2\).
Since \((q-b)/2=m+1/2\), (7) gives (10).

On the middle quotient the image of \(z^{1/2}\) has half the total dimension, and its square acts by zero in dimension.
The inverse image calculation agrees since \(\ker z^{1/2}=z^{q-1/2}V\subset z^{m+1/2}V\) in dimension.
The preimages of an \(E\)-summand and its complement are both projected equations, so their images under the central scalar split in dimension on the quotient.
Each has image dimension at most half its own dimension, forcing equality separately.
No positive-dimensional summand can then lie in the layer image killed by (10).
This proves (3) without assuming complete reducibility.

### Separation and realization

The annihilator identity gives stability of \(I\) under adjoints and identifies it with the kernel on every layer by multiplication by \(J^{q-1-j}\).
The exponent \(2m+b=q-1\) makes both lift errors vanish in (6).
Finite-dimensional separation applies to a real linear subspace and the open positive definite cone.
Testing the separating functional on rank-one forms gives a nonzero positive semidefinite matrix after choice of sign.
Factoring it and taking both Hermitian parts of \(R\) gives (11) for all \(R\in I^b\).
For \(b=0\) the products \(S^\#T\) then give total isotropy.
For \(b=1\) the image algebra embeds as a left module in a finite power of \(W_m\).
Complete reducibility splits the annihilating left ideal \(L\) there, and its projection in the regular module is right multiplication by \(f\), so \(L(1-f)=0\).
The lift \(e\) preserves the tuple class, and \(Tev\) in the next layer forces \(Te\in I\).
Thus \(e^\#S^\#Te\in I\) and (11) gives the required orthogonality.
In both cases the nonzero cyclic image splits by complete reducibility, contradicting (3).

With the initial form and shift available, the dimensions alone give the same annihilator identity by orthogonality.
Changing forms as in the proof gives the test operator \(F\theta^b\).
In reverse, perturbation by the identity for \(b=0\) or a selfadjoint shift for \(b=1\) has nonzero leading determinant on the respective spaces and preserves strict positivity for small real parameters.
This proves the feasibility assertion independently of complete reducibility.

The lifted generators give a free basis by nilpotence and the dimension \(pq=N\).
Selfadjointness of the shift recovers \(G\) from the last coefficient of \(x^*D(t)y\), with \(D(0)\) positive by (4).
After constant normalization each congruence subtracts the current Hermitian coefficient in its own degree without changing lower degrees.
Testing shifted basis vectors recovers every coefficient of each \(h_i\) as Hermitian.
In the free coordinates of C1213 the sine has invertible linear term, and the indicated positive square root gives the unitary germ with constant term one and prescribed sine.
The analytic elimination of C1221 uses bounded invertible multipliers with bounded inverses near zero.
Each pivot contributes \((q-j)_+/(pq)=(1-j/q)_+/p\), including zero contribution at and above order \(q\).
The same tuple works for every rectangle over the full range of lengths.
In the length-six scalar example the socle and \(J^2M\) both equal \((s^4)\).
In (5) at \(q=3\), \(h_2^2=0\) would force \(H_{21}^2=0\), hence \(H_{21}=0\) by Hermitian symmetry, contrary to \(h_1h_2=s^5\).

### Evidence and limits

I checked the five input arguments at their stated uses and compared the coverage of [R940](Yin_R_A0940_v1.md#finding), [R948](Yin_R_A0948_v1.md#finding), [R1163](Yin_R_A1163_v1.md#finding), [R1164](Yin_R_A1164_v1.md#finding) and [R1171](Yin_R_A1171_v1.md#finding).
For C1212, C1213 and C1221, restoring the initial selector and omitting the later decision in memory reproduced the reviewed blobs.
The [tail comparison](../../claims/Yin_C_A1146_v1.md#tail-comparisons-and-quadratic-observation) controls lost rank, and the positive term in the triangular Schur complement survives each fixed truncation in C1212.
The formal Gram comparison of C1213 starts from exact equalities over \(A\), as needed for the introductory contrast.
The variable scalars of [C1225](../../claims/Yin_C_A1225_v1.md#scalars-that-depend-on-the-observation-scale) motivate the construction, whose larger family algebra is justified here by C1212.
I reused the source evidence for the [rectangular rank axioms](../literature/JZLA20/Yin_U001.md#rank-and-closures) and [bounded determinant calculation](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) without re-auditing the original papers.
I found no unresolved source issue at these uses.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1244_v1.md#statement) | Both bounds, all equality cases, module isomorphisms, selfadjoint shifts, (3), the complete test, its feasibility criterion and limitation. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1244_v1.md#argument) | Whole proof from the finite convex reduction to the scalar extension, layer identities, orthogonality, separation and analytic realization. |
| [Finding](#finding) | [C982](../../claims/Yin_C_A0982_v1.md#decision-reviewed-arbitrary-base) | Dimensions, additivity, transport and replacement in dimension of projected equations over unital rings. |
| [Finding](#finding) | [C990](../../claims/Yin_C_A0990_v1.md#decision-reviewed-finite-weights) | Continuous weights, residual mass and recovery of multiplicities for equal-dimensional modules over the finitely generated algebra. |
| [Finding](#finding) | [C1212](../../claims/Yin_C_A1212_v1.md#decision-reviewed-zero-cost-comparison) | Sylvester ranks under subexponential growth in measure for nets and adjoint symmetry on their closed convex hull. |
| [Finding](#finding) | [C1213](../../claims/Yin_C_A1213_v1.md#decision-reviewed-free-group-jets) | Formal unitary coordinates through arbitrary finite order and the comparison by squares pulled back to the original algebra. |
| [Finding](#finding) | [C1221](../../claims/Yin_C_A1221_v1.md#decision-reviewed-three-layers) | Analytic elimination after (15) at length \(q\), normalized trace and rank, and the length-six scalar example. |
