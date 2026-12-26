---
author: Yin
---

# Independent review of generic invertibility with separate edge directions

## Finding

At 2026-12-26T11:55 UTC an isolated agent acting for Yin reviewed the complete [candidate of 2026-12-26T11:46](../../claims/Yin_C_F0595_v1.md#decision-lines-candidate).
The reviewer took no part in developing the proof and received the fixed candidate, the specified inputs and the review instructions without prior findings or development discussion.

**The finite criterion, the generic nullity and the probabilistic conclusions are supported.**
The [strict expansion argument](../../claims/Yin_C_F0595_v1.md#argument) needs one local interchange of kernel labels.
The correction below also applies to the compactness step.
I found no further gap.
Both weak limit statements retain the centering, variance, (L-off) and (D-trunc) assumptions.
Free injectivity alone refers to the denominator hypothesis in the comparison along exact events.

### The two kernels

For a fixed color write \(K_i=S_i B_j\).
The edges through a third site \(b\) give \(K_l=(a_{lb,j}/a_{ib,j})K_i\).
The direct edge then gives \(K_i^{\mathsf T}=-a_{ib,j}K_i/(a_{il,j}a_{lb,j})\).
Transposing twice gives a sign whenever \(K_i\ne0\).

For each \(A\in\{D_i,B_1,\ldots,B_g\}\) the resulting identity \(S_i A=\pm A^{\mathsf T} S_i^{\mathsf T}\) gives
\[
             A(\ker S_i^{\mathsf T})\subseteq\ker S_i .
\]
The sentence beginning “If \(S_i\) were nonzero and singular” reverses these kernels and should use this inclusion before adoption.
For instance \(S=e_{12}\) and \(A=e_{11}+e_{21}\) in order two give \(SA=e_{11}\) symmetric, yet \(Ae_1\notin\ker S^{\mathsf T}\) although \(e_1\in\ker S\).
This example tests just the direction of the inference from symmetry.
The same two equal-dimensional kernels and the same strict expansion argument suffice with the labels in their correct places.
Indeed the source kernel would be nonzero and proper, and replacing \(D\) by \(D_i\) preserves the combined image span.

If the nonzero span \(V\) of the noise ranges were proper, its preimage under \(D\) would have dimension at least \(\dim V\) and the tuple would send this preimage into \(V\).
This violates strict expansion or fullness.
Thus a zero site forces all sites to vanish by the edge equations.
Evaluation at any site is injective on the solution space, with every nonzero image invertible.
Two independent solutions would give a singular nontrivial combination at that site by a root of the determinant pencil over \(\mathbb C\).
The constant linear system retains this bound under scalar extension.
An invertible family makes the left product alternating, so odd total order suffices for singularity.

### The differential ranks

A rational subspace violating strict expansion would specialize to a complex violation by preserving one nonzero basis minor and all denominators.
For the generic kernel vector the free entries equal \(u\), so \((dt,dx)\) is injective on variations.
On \(\ker dx\), (4) embeds the variations into \(\ker A_x\) by \(dt\), giving (5).
Surjectivity of \(dt\) separately gives \(\ker M^{\mathsf T}\subseteq\mathcal Z\).

The block rows of \(Mx=0\) put \(DU\) in \(\sum_j B_jU\).
If \(s<q\), then \(b>s\), and (6) determines the rows on that image span from at most \(sb\) scalar values at the reference sites.
Combining (5) and this annihilator bound with the differentiated linear combinations of the reference columns gives
\[
 (n-s)b+r\le\operatorname{rank}dx\le sq+(n-s)s .
\]
This would give \(n(b-s)\le s(q-s)+sb-r\le q^2-r\).
Thus \(s=b=q\), \(c\le q^2\) and \(0\le a\le c-r\).

The matrix with chosen columns \(B_jx_l\) has inverse over \(\mathbb C(x_S)\).
Solving (6) against these columns makes \(T_i\) linear in \(z_S\), independently of \(x_i\).
After substitution the coefficients of each scalar equation use only \(x_S\) and vectors from at most two further sites.
At most \(q^2\) independent rows suffice, so \(|E_0|\le q+2q^2\).
Their rank is unchanged over \(\mathbb C(x_{E_0})\) by the minor test.
Consequently the chosen basis has \(T_i^k\) rational there and \(z_E^k\) rational in \(x_E\) for any enlargement \(E\).

The deficit increases by at least one whenever a deficient singleton or pair is added, so the first enlargement uses at most \(2a\) additional sites.
In a putative relation of minimal degree over \(\mathbb C(x_E)\), coefficient differentials disappear modulo \(dx_E\).
Independence in that quotient would make every partial derivative vanish at the tested entries, contrary to minimality in characteristic zero.
Thus the bilinear and linear coefficient tests giving (9) apply to the chosen basis, including the case \(l\in E\).
The subsequent extension by \(F\)-linearity is valid even for coefficients depending on outside sites.

### The diagonal equations and all excluded sites

The two terms of each edge cancel by (6), giving (10).
Along \(\ker dx_E\) the matrices \(T_i^k\) outside \(E\) and the entries \(z_E^k\) have zero derivative.
The resulting outside variations lie in \(\ker G^{\mathsf T}\) and have dimension \(\operatorname{rank}dx-\operatorname{rank}dx_E\) by projection of \(\operatorname{im}dx\).
Consequently \(b_0\le a-a_E\), giving \(\dim\ker G\ge r+a_E\).
For an actual left kernel vector the ratio \(a_{il,j}=\alpha_{li,j}/\alpha_{il,j}\) in (9) converts its off-diagonal sum to \(+T_i^{\mathsf T}D_i x_i\) by \(Mx=0\).
Adding the diagonal puts its coefficients in \(\ker G\).

Retaining \(b_0\) rows costs at most \(b_0\) sites, and the next enlargement costs at most \(2a\).
Thus \(|E'|\le q+2q^2+4a+b_0\le q+7q^2\), leaving at least three sites for the sign argument.
Eliminating the retained rows over \(\mathbb C(x_{E'})\) produces an \(F\)-basis of \(\ker G\) with entries in that smaller field.
For each such vector, independence of \(x_i\) outside \(E'\) forces the entire symmetric coefficient in \(Gv\) to vanish.
Together with (9) this gives the linear map to (2) on that complement.
Its kernel is zero since \(T_i=0\) at one such site forces \(B_j^{\mathsf T}z_l=0\) for every \(j\) and \(l\ne i\), and \(z_i=T_i x_i=0\).
The full noise image then gives \(z=0\).

It follows that \(1\ge\dim\ker G\ge r+a_E\ge1\).
In particular \(r=1\) and the deficit of the **first** set \(E\) vanishes.
Its rows are independent, and adjoining any one or two outside sites preserves independence.
This covers pairs inside \(E\), across its boundary and outside it, even when both sites belong to \(E'\).

A nonzero left kernel vector gives a nonzero family on the complement of \(E'\).
Its one-dimensional constant system permits a single rescaling to complex matrices there.
The second identity in (9) and a complex left inverse of the stacked transposes then give constant representations of \(z_l\) on every excluded site.
Only the values \(z_l=T_lx_l\) are needed from these representations.
Pair independence now gives all the edge identities, and the left kernel calculation at every site gives all the diagonal identities.
The even rank of the resulting alternating product and \(r=1\) force odd total order.

### Laws, couplings and external inputs

A shrunk subspace contradicts free injectivity by the finite tracial dimension of its image.
Successive tight restrictions and quotients preserve the absence of shrinkage, and a noiseless strict block must be a nonzero scalar.
The size bound for \(h\) covers every noisy block.
Conditioning on the directions and diagonals leaves a product of atomless coordinate laws by hypothesis.
Induction on the variables by the finite root test applies to complex coefficients, and a finite union of conditional null sets suffices even for blocks sharing all variables.
Solvability is measurable by minors.

Use (3) on the tail where its size bound holds, retaining the prescribed laws on the finite prefix.
The tail union bound gives the summable case.
For independent sizes the probability of avoiding all singularities from \(k\) through \(m\) is at most \(\exp(-\sum_{n=k}^m p_n)\).
Eventual success in any given coupling implies vanishing marginal failure probabilities.
Conversely when \(p_n\to0\), a common uniform variable exceeds \(p_n\) eventually almost surely.
Mixing the normalized restrictions with weights \(p_n,1-p_n\), omitting zero weights, restores each one-size law.

The normalized limit at a site with vanishing diagonal has norm one and is invertible by the kernel inclusion above with \(A=D,B_j\).
The fixed-law test uses real symmetric colors for \((SB_j)^{\mathsf T}=-SB_j\) and imaginary skew colors with zero diagonal for the opposite sign.
One such odd block would force singularity of the entire auxiliary pencil at every odd size, excluded by the bounded free inverse.
With finitely many blocks and sign patterns this gives a common \(\delta>0\).
The sum of site exception probabilities is bounded by \(\sum_{i,j}\mathbb E\min(1,|W_{j,ii}|^2)/\min(1,\delta^2)=o(n)\).
Unconditional independence across diagonal sites and the arithmetic-geometric mean inequality therefore give \(p_n\le o(1)^n\).

The off-diagonal average in the planar theorem equals \((n-1)/(2n)\) times the raw (L-off) average, and the diagonal condition is identical.
The theorem applies to each fixed realization on the original exact events under both array conditions, with arbitrary coupling across sizes.
This comparison makes no claim about conditioning on rare successes.
I checked the cited project inputs at the interfaces below, including the auxiliary Gaussian conventions and the use of Schultz's Theorem A recorded in the bounded-inverse argument.
I relied on that recorded source check and the established planar theorem without re-auditing their underlying proofs.
This finding concerns the candidate and does not certify completion of either exploratory Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0595_v1.md#statement) | All edge multipliers, unrestricted diagonal data, threshold, solution space, parity and generic nullity. |
| [Finding](#finding) | [Laws](../../claims/Yin_C_F0595_v1.md#laws) | Conditional product laws, exact probabilities, coupling quantifiers, bounded inverse and weak limits. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0595_v1.md#argument) | Whole argument, including scalar extension, uniqueness and the kernel-label correction recorded above. |
| [Finding](#finding) | [First count](../../claims/Yin_C_F0595_v1.md#first) | Tangent ranks, reference rows, full span and deficit bound. |
| [Finding](#finding) | [Parameter restriction](../../claims/Yin_C_F0595_v1.md#parameters) | Rational basis, enlargement and coefficient tests over the smaller field. |
| [Finding](#finding) | [Second count](../../claims/Yin_C_F0595_v1.md#second) | Gradient rank, left kernel, injection and independence on all pairs. |
| [Finding](#finding) | [Restoration](../../claims/Yin_C_F0595_v1.md#restore) | Constant normalization, excluded sites and parity. |
| [Finding](#finding) | [Probability argument](../../claims/Yin_C_F0595_v1.md#probability) | Polynomial zero sets, tail couplings, auxiliary signs and diagonal bound. |
| [Finding](#finding) | [Strict expansion](../../claims/Yin_C_F0424_v1.md#statement) | Combined tuple image dimensions and noise image duality. |
| [Finding](#finding) | [Tight flags](../../claims/Yin_C_F0385_v15.md#blocks) | Free shrinkage obstruction and reduction by two channel bases. |
| [Finding](#finding) | [Planar theorem](../../claims/Yin_C_F0592_v1.md#statement) | Array normalizations and almost-sure comparison along exact evaluations. |
| [Finding](#finding) | [Fixed-law test](../../claims/Yin_C_F0385_v17.md#statement) | Active signs, imaginary diagonals and odd obstruction. |
| [Finding](#finding) | [Bounded inverse](../../claims/Yin_C_F0394_v1.md#parity) | Auxiliary Gaussian test excluding one obstructed odd block. |
| [Finding](#finding) | [Rational operators](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Denominator regimes and exact evaluation scope only. |
| [Finding](#finding) | [Input model](../../tasks/Yin_T_F0013_v2.md#input-model) | Within-size independence, normalization, (L-off) and (D-trunc). |
