---
author: Yin
---

# Independent review of compatible fields and the two dilating shifts

## Finding

At 2026-12-26T19:21 UTC I found the full statement and argument of [C1995 v1, initial inputs](../../claims/Yin_C_A1995_v1.md#decision-initial) correct.
Yin is the record author.
I reviewed the proof as a separate agent who took no part in developing it.
I formed my mathematical judgment from the fixed statement, proof, relevant Task contracts and mathematical inputs, without development discussions, drafts, strategy material or a previous verdict on this proof.
I then checked the selected decisions and the coverage of the independent reviews of the direct dependencies.
I use those results at the scopes below without claiming a fresh audit of their entire ancestry.
I read \(\subset\) as inclusion, allowing \(F(0)=U_0=\mathbb C\).

### A single function for all the substitutions

For each fixed stage, translations preserve the derivative bounds on the input functions.
The integer linear data and the complexity of the products are bounded, the fixed smooth inputs satisfy the estimate at \(1+1/(2j)\), and the finite past and its exponentials admit uniform disk bounds there.
Thus the constant \(C_j\) in (8) can be fixed before \(r_j\), also for the linear terms.
Increasing \(r_j\) then enforces the frequency bounds and all finitely many earlier derivative bounds since the amplitude decays exponentially in \(r_j\).
Disjointness and the upper frequency bound give a common Fourier estimate for all partial sums at each fixed \(\beta>1\), absorbing the finitely many early blocks into the constant.
This proves the claimed regularity and gives uniform estimates at \(\beta=2\) for truncation.

On a positive measure set of failure one can first fix the pattern of nonvanishing coefficients.
After removing the common Laurent powers, each active \(Z_i\) is missing from some monomial.
The operator \(Z_i\partial_{Z_i}\) therefore decreases the monomial count, while differentiation in an active \(Y\) decreases that count or the total \(Y\)-degree.
Each surviving coefficient is nonzero there, so minimality prevents any of these evaluated derivatives from vanishing on a subset of positive measure.
Coordinate slicing and iteration give vanishing of every derivative of the original evaluated relation at almost every point of the set.
Each of the finitely many possible coincidences up to sign is empty or lies in a null fiber of a nonconstant affine character.
This argument takes place after fixing a test and requires no intersection of full measure sets over all translations.

At such a point the top symbols are nonzero polynomials, so their product admits a nonzero integer argument.
Surjectivity then makes every form defining \(\lambda_i\) nontrivial, permitting a common integer direction.
Even trigonometric polynomials separate the finitely many sign classes, and strict dominance in (9) persists under rational approximation.
The enumeration supplies infinitely many blocks for this fixed choice.

For \(k=r,r+1\) the future is bounded through order \(k+M\) by \(e^{-r^3}\) once \(j>M\).
The truncated Taylor norm is submultiplicative, and the compositions of a positive integer \(q\le k\) in the exponential expansion number at most \(2^q\).
The uniform bounds at \(\beta=2\) thus cost at most \(\exp(O(k\log(k+2)))\), including recovery of the derivative, so the discarded error is negligible.
With the notation of (10) the scale choice gives
\[
 C_j k L/N=O\big(C_j^2\ell(r)^{-1/(2j)}\big)
          =O\big(C_j^2 j^{-5}(1+C_j)^{-10}\big)=o(1).
\]
The normalized constant term is bounded by a fixed multiple of \(C_j e^{4r}(kL/(\Lambda N))^k=o(1)\).
For \(b\ge2\) the sum over derivatives on the coefficient is geometric with ratio bounded by \(kL/(b\Lambda N)\).
After dividing by \(a(\Lambda N)^k\), the logarithm of the resulting upper bound is at most
\[
 \log(2C_j)-4r(b-1)+(b-1)k+O(b\log r)+O(k/N).
\]
Here \(b^k\le e^{(b-1)k}\), and \(\log C_j=O(\log\ell(r))\).
The sum over \(b\ge2\) therefore tends to zero.
For a linear term the same geometric estimate starting at one costs \(O(C_j kL/N)\) at its own frequency scale.
The finitely many offsets in the frequencies of \(\psi\) cost \(O((1+k)/N)\) in normalized powers, including additive errors where a coordinate of \(\nu\) vanishes.
The remaining coefficient converges to the indicated formal derivative, including the factor \(Z_i\) for order zero.
Strictly smaller absolute frequencies lose exponentially in \(k\), and at equal frequency smaller orders lose a power of \(N\).
This yields (10) with the signed factor \((\lambda_i/\Lambda)^k\).
The two consecutive orders give a cosine and a signed sine at the chosen point, so one main term has modulus at least \(|D_{i_0}\psi(t_{i_0})|/\sqrt2\).
By (9) the other terms cannot cancel it.

### From the shifts to fields

Reflection commutes with the shears, so multiplying each weight at parameter \(d/2\) by its reflection gives the desired factor \(e^{-d}\).
The new exponent on either two-step path is \(H-H\circ S_1S_2\), and a common positive constant makes both weights contractions.
The exponential derivative expansion preserves each class, since products of logarithmic factors of total order \(q\) cost at most \(\ell(q)^{\beta q}\) and ordered compositions cost at most \(2^q\).
The loss is \(X+X'+O(1)\) with identically distributed nonnegative \(X,X'\).
The one-variable lower bound and the union bound at half the shifted threshold give the same order \(\exp(-\sqrt{\log\log t})\) without independence.
This rules out finite Fourier support for either weight by C1994 (2).
Reality and evenness give real Fourier coefficients.

Surjectivity reduces a stabilizer of a vertex to a shear product equal to \(\pm I\), which forces both exponents to vanish.
On a finite forest, root values and nonzero edge ratios recover every vertex value.
At each positive order the corresponding tensor transformation is invertible given the root tensors, since every edge shear is invertible.
At almost every point the old weights are nonzero, so multiplying the ratios by these values and translating the tensor coordinates by the old logarithmic derivatives preserve this independence.
Clearing old weight and base denominators gives coefficients in \(C_p\) with some nonzero coefficient at almost every point.
The auxiliary result therefore prevents a nonzero formal polynomial in the forest generators from vanishing on a set of positive measure even though \(C_p\) need not be a domain.
The square relation and cancellation reduce any closed path to a constant product.
Differentiating its logarithm before substitution recovers all omitted tensors with the prescribed shear pullbacks, and changing a sign acts by parity.

Surjective affine precomposition respects the list, and differentiating a pulled-back tensor uses the next order and the constant linear map.
The generators are real, so stability of the base under conjugation suffices.
Ordinary weight derivatives before substitution equal the weight times polynomials in the logarithmic derivatives.
They belong to the field and the smooth class, giving smooth quotients for all generators and hence for the field.
On a common power cover the product over the finite translation kernel clears a denominator invariantly.
The adjusted numerator is invariant almost everywhere and then everywhere by continuity.
Local inverse branches preserve the bounds and give the factor \(1/k\) for derivatives.
Linear substitutions commute with the power maps, and every translation lifts because the torus is divisible.
This proves compatibility under lattice injections and independence of basis.
This also proves descent for \(K\), so ranks below four contribute no extra generators.

For a direct summand, each collision of a moving component with one of finitely many old components imposes one of countably many null fiber conditions on the complementary translation.
After avoiding them, the two expressions have disjoint moving variables.
Comparing a nonzero denominator coefficient after cross multiplication leaves only the common variables over \(K(A)\).
Uniqueness of a reduced fraction with a normalized denominator makes the remaining coefficients invariant.
Fubini gives dependence on the summand alone and a slice of a base quotient gives membership in its base field.
Common powers preserve this conclusion.
At finite index the dual maps compose to multiplication by \(m\), so (12) gives descent and the finite character projections give precisely the direct sum in (1).
Taking the saturation of a subgroup combines the two lattice cases.
For arbitrary torsion-free abelian groups the bounded transform has Fourier support in both subgroups and thus in their intersection.
Inverting that transform and passing through common finite lattices gives the intersection formula, and the finite-lattice cosets inject into the full quotient.

### Invariants, division and ranks

A finite stabilizer commuting with both steps acts trivially on the component because a translation of finite order in \(\mathbb Z^2\) is trivial.
Transporting trees therefore gives a signed permutation action on the union of the orbits of any finite list of variables.
At a free orbit point the matrix of the averaging construction is the identity by the interpolation property of \(c\).
Only its trigonometric coefficients need evaluation there.
Its determinant is nonzero in \(K(A)\), proving both generation and independence.
Including the cover translations in the finite group lets the invariant generators descend, and normalized fractions force invariant base coefficients under the cover kernel.
Pullback preserves independence.
Any algebraicity test reduces to a common lattice and a rational function field, where dependence on even one variable gives transcendence.
For (2) a finite algebraic coefficient algebra is a reduced finite product of separable field extensions.
Every monic factor after scalar extension has coefficients algebraic over the base, hence already in the base.
Each field factor thus stays a field and its idempotent survives multiplication, proving injectivity.

For (3) the invariant indeterminates commute with the base division ring of C1393 (2).
To test independence over that ring one can collect cosets and multiply on the left by \((1+\sum |f_g|)^{-1}\) for the finitely many measurable coefficients.
The resulting bounded terms have disjoint Fourier supports, separating the cosets and reducing the test to independence over \(K(A)\).
Clearing the first denominator on the left and the second on the right keeps the two polynomial factors adjacent.
Their leading coefficients have nonzero product.
Finite right dimension over \(F(A)\) then makes left multiplication by a nonzero element bijective.
For arbitrary \(A\), take a lattice carrying the coefficients and adjoin the finitely many multiplication corrections.
The conjugation action on \(A\) factors through \(V/A\), so adjoining every translate of this enlarged lattice still gives a finitely generated lattice.
Together with the representatives it gives a subgroup with the same finite quotient.
Gaussian elimination preserves affiliated module dimensions with the summed trace.

The bounded star ring generates the same regular closure by the quotient property.
Every cyclic interval matrix has entries in the predecessor ring, including conjugates because \(A\) is normal throughout.
In C509 (1) the increasing differences of integer interval ranks converge to the full rank, so this rank is integral.
Finitely many quotient labels suffice for the reduction to cyclic steps, and the right coset decomposition preserves the trace.
In the graph calculation \(y=a^*w\) and \(a^*(ay-x)=0\) specify the relative inverse output on affiliated modules.
The dimension of the output image is the nullity of the constraint matrix minus that of its stack with the output selector.
Both are integral, so a nonzero scalar has full initial and final support and its relative inverse is an inverse.

For the tensor ratio the reverse row products are \((PQ)^{-1}QP=e^d\) and \(PQ Q^{-1}P^{-1}=1\).
Cyclic permutations preserve these scalars, giving \(e^{3d}\) in the threefold product, and row exchange inverts the ratio.
The coordinate inclusions preserve the coefficient fields by (1).
This proves both periods in the stated ring setting.
The overgroup comparison supplies motivation only.
The argument assumes no universal rank conjecture and gives no realization of the weights in a group-ring division closure or resolution of [A0001](../../tasks/Yin_T_A0001_v1.md#contract) or [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1995 v1 statement](../../claims/Yin_C_A1995_v1.md#statement) | All four field properties for the indicated groups, every positive parameter, both shifts, tails, reality, infinite support and periods. |
| [Finding](#finding) | [C1995 v1 argument](../../claims/Yin_C_A1995_v1.md#argument) | Whole proof including (5)–(12), simultaneous translations, forest independence, finite covers, arbitrary subgroups, invariant generators, scalar extension, division, regular ranks and tensors. |
| [Finding](#finding) | [C1994 v1](../../claims/Yin_C_A1994_v1.md#decision-reviewed-shear-weights) | Classes, endpoint exclusion of finite support, the pair at half parameter with tail (4), derivative estimates, cyclic and graph arguments and period calculation (6), within [R1961](Yin_R_A1961_v1.md#review-bindings). |
| [Finding](#finding) | [C1393 v1](../../claims/Yin_C_A1393_v1.md#decision-reviewed-logarithmic-threshold) | Fourier equivalence, stability under derivatives and substitutions, base field and division in (2), power descent and measurable intersections, within [R1348](Yin_R_A1348_v1.md#review-bindings). |
| [Finding](#finding) | [C1374 v1](../../claims/Yin_C_A1374_v1.md#decision-reviewed-algebraic-transport) | The elementary field argument for algebraic measurable coefficients under relative algebraic closure, within [R1330](Yin_R_A1330_v1.md#review-bindings). |
| [Finding](#finding) | [C509 v1](../../claims/Yin_C_A0509_v1.md#decision-reviewed-cyclic-logarithm) | Monotone convergence of the interval rank increments in (1) for bounded rectangular coefficient matrices, within [R452](Yin_R_A0452_v1.md#review-bindings). |
| [Finding](#finding) | [C1943 v1 comparison](../../claims/Yin_C_A1943_v1.md#coefficients-in-larger-groups) | Motivation for compatibility with overgroups only. Neither its rank assumption nor its overgroup formula enters the proof. |
