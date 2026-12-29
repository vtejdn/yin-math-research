---
author: Yin
---

# Uniform word estimates and separation of matrix ranks from a factor rank

## Finding

At 2026-12-29T20:09 UTC an isolated agent for Yin independently reviewed the entire [statement](../../claims/Yin_C_A2439_v1.md#statement) and [argument](../../claims/Yin_C_A2439_v1.md#argument) of C2439 v1.
The working file had Git blob identifier `e686178ce309666bd1c4e3a901d833882473708b` and creation base `61a016193406f3ccd8087c2f52f6ce607e0dfeda`.
The reviewer had no part in proof development and received the fixed Claim, the Task scope, applicable rules and necessary inputs without prior verdicts on C2439, development dialogue or author defenses.
After forming initial findings, the reviewer compared the earlier results used for extremality with [R2393](Yin_R_A2393_v1.md#finding), [R2395](Yin_R_A2395_v1.md#finding) and [R804](Yin_R_A0804_v1.md#finding).

**The proof establishes all the stated equivalences, the finite order consequence, simultaneous approximation in (3) and separation in (4) over the indicated fields.**
The review covers the operator and tracial comparison in A0009 v6 only.
The reconstruction theorems and Task completion lie outside its scope.

### Quotients and amplification

For an approximant of ordinary rank \(s\), restricting the error to the kernel of the approximant bounds the squared error below by the sum of the \(n-s\) smallest squared singular values of \(U-I\) divided by \(n\).
The diagonal weights of the kernel projection have sum \(n-s\) and lie between zero and one.
The unrestricted minimum is attained by keeping just the singular directions with singular values greater than \(t\), with ties immaterial.
This uses no assertion of attainment at prescribed rank \(s\) greater than the rank of \(U-I\).
Right multiplication by \(V\) preserves the two costs of the first approximant, so subadditivity of rank and the squared triangle bound give (5).
Together with inversion and conjugation invariance this gives a normal subgroup even when the scales vary and include zero.
Choosing representatives of the finitely many generator images now proves the implication from 2 to 1.
At \(t=2\) a bounded lift \(X\) of a unitary has \(X^*X-I\) tending to zero in tracial \(2\)-norm along the ultrafilter.
Replacing every singular value by one costs at most this norm, proving surjectivity onto the stated unitary group.

For \(t>0\), \(16/t\le L\le18/t\) gives the termwise upper bound in (6) with constant \(162\).
The geometric sum gives an average deficit at least \(1/2\) when \(L|1-z|\ge4\).
Otherwise \(L|\theta|<2\pi\), and summing the quadratic lower bound through \(\lfloor L/2\rfloor\ge L/3\) gives at least \(2L^2\theta^2/(81\pi^2)\).
This controls the truncated cost since \(|1-z|\le|\theta|\).
At zero the Cesàro average gives the exact indicator, and each summand is bounded by twice that indicator.

Writing \(q:=\tau(U^k)\), the two margins in the bound on \(b_k\) are
\[
 b_k-a_k/2=(1-|q|^2)/4,\qquad a_k-b_k=|1-q|^2/4.
\]
Thus the average is comparable to \(D_t(U)\) and the pointwise upper bound holds before tensoring.
For every integer \(s\ge1\), \((1-b)^s\le(1+sb)^{-1}\) and \(1-(1-b)^s\le\min(1,sb)\) on \([0,1]\).
The lower bound after averaging is therefore a positive absolute multiple of \(sD_t(U)/(1+sC_0D_t(U))\).
Applying (6) to the tensor power gives (7) with constants independent of both sizes and \(s,t\).
At zero each spectral measure has finite support for each fixed input and exponent, so no limit in the size or exponent is exchanged with a Cesàro limit.

The direct sum with a trivial representation, conjugate tensor product and tensor powers all respect words, including inverses.
For a failed bound, choose witnesses with \(d:=D_t(w)>0\) and relator sum \(o(d)\), allowing zero relator sum.
Then \(1\le sd\le2\) for \(s:=\lceil1/d\rceil\).
The amplified word stays separated while every amplified relator vanishes in the quotient.
The new sizes are allowed and the scales remain in the original set \(S\).

### Phases, concavity and torsion

In the two independent spectral samples, conditioning on the second gives the lower bound by the phase infimum.
The common phase cancels in \(z\bar z'\), so (5) gives the upper bound by four times that infimum.
For the converse, the cost of the phased direct sum is the average of the two terms in (5) for \(U=(\lambda U)(\bar\lambda I)\).
This gives the factor \(1/4\) and phase one gives \(1/2\), including at zero.
These transfers give existence of a uniform constant in either version.

At each positive interior knot \(u\) the coefficient of \(\min(1,x/u)\) is \(u\) times the drop in slope, and the last coefficient is four times the final slope.
They are all nonnegative.
The union of the spectra of the squared absolute values in either inequality is finite, so this interpolation preserves all required values even for a jump at zero, with no loss in \(C\).
The reverse implication tests the truncations and the indicator of positive arguments.
Taking \(f(x):=x^{p/2}\) gives the normalized Schatten powers throughout the claimed range.

A fixed expression for \(w^n\) in the normal closure of the relators costs at most a fixed multiple of the sum of the relator costs by (5).
Near one the factor \(1+\cdots+z^{n-1}\) is bounded away from zero, and off that arc \(D_2\) is bounded below even at the other \(n\)-th roots.
The resulting scalar bound passes to the spectrum at every scale including zero.
The bound at scale two suffices for the remaining term since \(D_2\le D_t\).
For a fixed product, apply (5) to the conjugates of the individual words satisfying the two hypotheses, using inversion invariance as needed.

### The group and the common approximant

I checked [SS26 v2, Theorem 1.4 and the following paragraph](../../literature/pdf/SS26.pdf#page=4), [§5.1](../../literature/pdf/SS26.pdf#page=15) and [Theorem A.1](../../literature/pdf/SS26.pdf#page=23).
I accept simplicity, finite presentability and non-hyperlinearity at sufficiently large \(n\) at this scope, without a new audit of the external proofs.
The two prefix partitions in the Claim cover the first coordinate, and the iterates on \(01\) followed by any tail have strictly increasing initial zero counts.
Swapping two cylinders supplies an involution.
The countable group's non-hyperlinearity excludes injectivity by [ALT26 v3, p. 1](../../literature/pdf/ALT26--arxiv-v3.pdf#page=1) with the [v2 tracial quotient](../../literature/pdf/ALT26--arxiv-v2.pdf#page=4).
Simplicity forces every such homomorphism to be trivial.

Finite generation and the normal closure of the involution give finitely many generating conjugates.
All signed differences of the chosen positions lie strictly between \(-m/2\) and \(m/2\).
For a positive difference \(2^i-2^j\), the largest power of two dividing it determines \(j\) and hence \(i\).
Negation handles the reverse order.
Hence the two translated supports intersect only at the prescribed position.
At that position products of shifts of \(b\) induce every inner conjugation on the isolated commutators.
The normal closure of these commutators is all of \(G\) because its quotient is abelian and \(G\) is infinite simple.
Shifting generates every factor.
Moving the shift to the right leaves an element of the direct product followed by a power of the shift, a form detected faithfully in the semidirect product.
Introducing \(a,b\) and expressing the old generators in them allows elimination of the old generators while retaining the relator \(a^m\).
Killing \(b\) leaves a cyclic quotient of order dividing \(m\) which still maps onto \(C_m\).

All restrictions to the factors vanish in the matrix ultraproduct tests at scale two.
Thus the torsion estimate applies to \(b\).
For a nearest root \(\zeta\) write \(z=\zeta e^{\mathrm i\delta}\) with \(|\delta|\le\pi/m\).
Then \(|z-\zeta|\le|z^m-1|\) by monotonicity of sine on \([0,\pi/2]\).
A single choice of these roots therefore controls the correction of \(A\) for every truncation, including rank, and interpolation gives (3) for that same \(A'\).
Exact representations have zero correction.
Expressions modulo relators in the normal closure of \(b\) give (2) for each fixed kernel word.

### The separating rank

A finite conjugacy orbit in \(G\) would yield a trivial permutation action by simplicity and infinitude, forcing centrality.
For a nonidentity shift, conjugation at one position changes that coordinate injectively as the conjugator varies, since the inverse acts at a different position.
Thus every nontrivial conjugacy class of \(H\) is infinite.
The two regular generators generate its infinite dimensional group von Neumann algebra.
For central \(X\) the coefficients of \(X\delta_e\) are constant on conjugacy classes, so square summability forces support at the identity alone.
Since \(\delta_e\) is separating, \(X\) is scalar.
This agrees with [Anantharaman and Popa, §1.3](../../literature/pdf/AP18.pdf#page=12), [Proposition 1.3.9](../../literature/pdf/AP18.pdf#page=15) and [Definition 1.3.14](../../literature/pdf/AP18.pdf#page=18).
The infinite order element in the first factor has no invariant vector, and its identity coefficient is zero.
Thus its difference from one has full support and squared tracial norm two, with every relator exact.

For any indicated \(k\), use the actual pair in the unrestricted tracial class of C2422.
As used in C2424, C2422 lifts any proper convex decomposition in the entire Sylvester rank space to that joint closure.
By C849 applied to the real and imaginary parts, factoriality forces equal trace coordinates.
Each component rank dominates the actual rank pointwise by lower semicontinuity, so equality of their weighted average with the actual rank forces both to equal it.
In the matrix class, positivity gives \(\ker y=\bigcap_i\ker(R_i-I)\), while \(\ker x=\ker(w-I)\).
Hence (1) at zero gives the desired bound with \(C':=hC\) and it persists under pointwise rank limits.
The factor gives values one and zero on these same integral elements for every \(k\).

I checked the cited project proofs at these uses and found no unresolved dependency.
The [tensor comparison in AP17, §5](../../literature/pdf/AP17.pdf#page=8) concerns trace multiplicativity and multiplicity estimates under tensor squaring.
The uniform estimates above use the Claim's own argument.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2439_v1.md#statement) | All scales and quotient quantifiers, projective and concave costs, torsion, simultaneous correction and separation over all specified fields. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2439_v1.md#argument) | Whole proof of (1)–(7), including uniformity, the two generators, finite presentation, factor and rank closure. |
| [Finding](#finding) | [A0009 v6](../../tasks/Yin_T_A0009_v6.md#contract) | Operator and tracial comparison for free unitary words only. |
| [Finding](#finding) | [C2422](../../claims/Yin_C_A2422_v1.md#decision-reviewed-joint-limits) | Matrix and unrestricted joint closures, lifting decompositions and the pointwise lower bound. |
| [Finding](#finding) | [C2424](../../claims/Yin_C_A2424_v1.md#decision-reviewed-residual-faces) | Extremality of an actual factor rank in the entire rank space for two generators. |
| [Finding](#finding) | [C849](../../claims/Yin_C_A0849_v1.md#decision-reviewed-factorial-resolution) | Factorial laws are extreme on the self-adjoint coordinates used in C2424. |
| [Finding](#finding) | [SS26 U001](../literature/SS26/Yin_U001.md#group-input) | Theorem 1.4, the paragraph following it, §5.1 and Theorem A.1 in v2 for the simple group and prefix action. |
| [Finding](#finding) | [ALT26 U001](../literature/ALT26/Yin_U001.md#tracial-ultraproducts-and-the-group-consequences) | Injectivity convention in v3 and normalized tracial matrix quotient in v2. |
| [Finding](#finding) | [AP17](../literature/AP17/readme.md#yin) | Author manuscript §5, pp. 8–10, comparison only. |
| [Finding](#finding) | [AP18](../literature/AP18/readme.md#yin-edition) | Group trace, conjugacy criterion and finite factor convention in the undated draft, pp. 6, 9 and 12. |
