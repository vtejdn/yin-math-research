---
author: Yin
---

# Independent review of a common division ring for complementary logarithmic growth

## Finding

At 2026-12-22T23:42 UTC I independently reviewed for Yin the full [C1329 v1 candidate](../../claims/Yin_C_A1329_v1.md#decision-initial) registered at 2026-12-22T23:40 UTC.
I worked in a separate agent context and took no part in developing or repairing the proof.
I received the fixed claim, the assigned scope of its dependencies, the applicable rules and the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) for context.
I read the claim and the shift construction before consulting [R1281](Yin_R_A1281_v1.md#finding) for the existing C1328 estimates.
I received no development dialogue, author defense or earlier review of C1329.

**Mathematical finding.**
The argument proves the statement, including the order of quantifiers.
One division ring with the specified involution, generators and five unitaries works for every admissible \(\phi\).
I found no missing step in the claimed scope.

### Tracial realizations and coefficients

In C1328 the dyadic ratios of \(\phi\) lie in \([1,2]\), so exactly one side doubles at each stage and both side lengths diverge.
The prescribed translations carry the old corners outside the next grid bijectively onto its new corners.
The outgoing amount minus the incoming amount telescopes to one almost everywhere, since the corners have probabilities \(2^{-k}\) and all later north and west edges are confined to sets of probabilities \(1/l_k\) and \(1/h_k\), respectively.
With the west amount measured on arrival, the exponent difference divided by \(-d\) is \(a(u,v)+b(u-1,v)-b(u,v)-a(u,v-1)=1\).
Thus \(d=\log 2\) gives the required orientation.
The expected costs from stages below \(k\) are bounded by \(d(h_k-1)/2\) and \(d(l_k-1)/2\), and the later costs at depth \(2^k\) by \(h_k,l_k\).
I used R1281 for the contraction product bound in C1328 (3), which gives the reverse bounds because \(h_kl_k=2^k\).
The factor two bounds between consecutive dyadic points apply to both targets.
I checked the underlying C1192 comparison at the use in C1328.
Ordered tails bound the change under an expansion by its integrated logarithm on the middle range, and on each outer range only one sign can increase, by at most \(T\) times the rank of the change in multiplier.
Rank truncations pass the comparison to affiliated inputs without assuming integrable logarithms.
The rounded rectangle estimate for contractions then gives \(T\le 2\sqrt{T I_T(X_0)I_T(Y_0)/d}+I_T(X_0)+I_T(Y_0)\), with the last two terms \(o(T)\) by bounded convergence.
This yields \(\liminf I_T(X_0)I_T(Y_0)/T\ge d/4\).

The product action preserves probability since the new coordinates are merely permuted.
Only opposite shifts contribute to the vector state on products of monomials, and invariance equates the two orders.
Separate weak operator continuity extends traciality.
The vector is cyclic since bounded functions at any discrete coordinate are obtained from it.
If \(A\) kills it then \(\tau(B^*A^*AB)\le\|B\|^2\tau(A^*A)=0\) for all bounded \(B\) in the algebra, proving faithfulness.
The state is normal and the Hilbert space separable by countable generation.
The vector functionals from a countable dense set separate operators and hence have norm-dense span in the predual by duality.

The multiplier on either original weight is \(r_0/(2r_{-s})\in[1/4,1]\) for the corresponding coordinate step \(s\).
It preserves injectivity and contractivity, and the common similarity preserves the relation.
Right multiplication by a unitary preserves singular laws, so the Lipschitz truncation changes costs by at most \(2\log 2\), negligible for either divergent target.
For all integer exponents, including negative ones, cancellation in the similarity leaves \(c_s\) equal to the old positive coefficient times \(2^{-s_1-s_2}r_0/r_{-s}\).
Conditionally on the original coordinates and \(r_0\), distinct nonzero indices therefore give independent variables with densities.
Successive root bounds give a null zero set for each fixed nonzero complex polynomial.
This suffices for inverses and injectivity in the algebra of measurable functions modulo null sets, with no simultaneous exceptional set required over all polynomials.

Moving \(Y^{s_2}\) past \(X^{t_1}\) gives the factor \(2^{s_2t_1}\) also for negative powers.
Comparing the coefficients of \(T_{s+t}\) gives (3), including \(s+t=0\) with \(c_0=1\).
Thus the same rational function field in self-adjoint indeterminates carries the same translation action in every realization.
The action has inverse \(\theta_{-s}\) and commutes with coefficient conjugation.
In particular \((fT_s)^*=\theta_{-s}(f^*)T_{-s}\) is independent of the growth function.

### Finite sums and ranks

The diagonal circle action fixes the trace vector and multiplication operators, and conjugates \(T_s\) to \(z^{\ell(s)}T_s\).
It carries the kernel projection to the kernel projection of the conjugate, also for affiliated sums.
The separated highest power has coefficient a single nonzero field element times a unitary.
Removing the lowest scalar power and normalizing on the left therefore preserve the right kernel, with degree zero giving a unit immediately.

For positive degree \(m\), let \(p_z\) be the kernel projection of the monic polynomial evaluated at \(z\).
The column \((1,z,\ldots,z^{m-1})^{\mathsf t}p_z\) maps the module of \(p_z\) injectively into the \(z\)-eigenspace of the companion matrix by its last row.
On any finite set of distinct scalars the interpolation polynomials act as the individual coordinate selectors on the respective images.
Thus the block map has initial support \(\bigoplus_z p_z\).
Polar decomposition gives its final support the same summed trace, bounded by \(m\).
Arbitrarily many circle points force the constant nullity to be zero.
Faithfulness gives full initial support and finiteness gives full final support, so the affiliated inverse exists.
This proves injectivity as well as invertibility of every nonzero formal sum.

The affiliated column identities used here from C398 apply in the present finite tracial algebra.
For a rectangular matrix \(W=v|W|\), write \(H\) for the spectral inverse of \(|W|\) on its support, extended by zero.
Then \(W^{[-1]}=Hv^*\) satisfies \(W^{[-1]}W=v^*v\) and \(WW^{[-1]}=vv^*\).
Thus the right kernel and image are the modules of \(I-v^*v\) and \(vv^*\), and the two supports have equal summed traces.
This also gives rank invariance under invertible left and right operations by preserving kernel or image, respectively.
Elimination of any rectangular matrix over the embedded division ring reduces it to an identity block and zeros, whose summed rank is the size of that block.

### Fractions and marked generators

Translation by automorphisms allows the shifts to serve as a right basis over the coefficient field.
Left multiplication by each nonzero sum is injective and right linear.
For fixed support enlargement \(C\), \(2(2N+1)^2>(2N+2C+1)^2\) eventually, giving a common nonzero right multiple.
With \(BE=CF\ne0\) one has \(B^{-1}C=EF^{-1}\), which gives closure under multiplication, including the needed rewriting of \((AB^{-1})^*=(B^*)^{-1}A^*\) for nonzero \(A\).
Zero numerators cause no difficulty.
Clearing a common right denominator tests equality inside the faithfully represented ring of finite sums.
This makes the fraction operations and involution, and hence the division subring generated with adjoints by the specified \(x,y\), independent of the realization.

The Gram operator of the column with entries \(1,u_1,\ldots,u_n\) cannot vanish since the column has a left inverse.
The commutation relation gives \(xyx^{-1}y^{-1}=1/2\).
Each skew-adjoint \(z\) differs from both \(1\) and \(-1\), and the commuting factors \(1\pm z\) are adjoints, making the Cayley transform unitary.
Its sum with one is \(2(1+z)^{-1}\), so applying the transform twice recovers \(z\).
Writing the recovered first two arguments as \(z_1,z_2\) gives \(x=(z_1-i z_2)/2\), and the other pair gives \(y\).
The fifth unitary supplies \(i\), so the coefficients can all be rational.

### Sources and limits

I found the source coverage adequate at these uses.
I checked the [JZ19 inspection](../literature/JZ19/Yin_U001.md#regular-closure-definitions), journal pp. 476–481, for the relative inverse and support conventions used by C398.
The polar decomposition check above uses only the finite trace and applies without a group hypothesis.
I did not re-audit the original source proof.
The group application of C1328 and the graph results of C398 are unnecessary here.
The construction specifies tracial embeddings without imposing the group trace on the five unitaries.
This review makes no Task completion assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1329 v1 statement](../../claims/Yin_C_A1329_v1.md#statement) | All quantifiers, (1)–(2), positivity, ranks and rational expressions in five fixed unitaries. |
| [Finding](#finding) | [C1329 v1 argument](../../claims/Yin_C_A1329_v1.md#argument) | Whole argument including the common coefficient field, action (3), kernels, fractions, involution and marked subring. |
| [Finding](#finding) | [C1328 v1 statement](../../claims/Yin_C_A1328_v1.md#statement) | Admissibility, contraction product bound (3) and complementary estimates (5). |
| [Finding](#finding) | [C1328 v1 shifts](../../claims/Yin_C_A1328_v1.md#two-shifts-with-prescribed-costs) | Trace, commuting translations, weighted relation at log two and dyadic growth. |
| [Finding](#finding) | [R1281 v1](Yin_R_A1281_v1.md#finding) | Existing independent verification of the contraction estimate and realization in C1328. |
| [Finding](#finding) | [C1192 v1 comparison](../../claims/Yin_C_A1192_v1.md#expansion-in-a-positive-direction) | Affiliated tail ordering and bounds (4)–(5) used in the C1328 truncation. |
| [Finding](#finding) | [C398 v1 columns](../../claims/Yin_C_A0398_v1.md#factoring-a-matrix-across-a-cut) | Relative inverses, affiliated kernels, images and summed support traces only. |
| [Finding](#finding) | [JZ19](../literature/JZ19/Yin_U001.md#regular-closure-definitions) | Relative inverse and support conventions in the recorded source inspection. |
