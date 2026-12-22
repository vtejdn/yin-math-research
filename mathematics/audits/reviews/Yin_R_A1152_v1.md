---
author: Yin
---
# Independent review of the cost of extending a state

## Finding

At 2026-12-22T02:21 UTC I found that the [argument of C1201 v1](../../claims/Yin_C_A1201_v1.md#argument) establishes its full [statement](../../claims/Yin_C_A1201_v1.md#statement) and the concluding example.
I reviewed the [initial proposal](../../claims/Yin_C_A1201_v1.md#decision-initial) at Git blob `cb5c582167d464c16f404589da4e71b5903c214b` for Yin in a separate agent context with no role in proof development or repair.
I received the fixed input, scope and instructions without proposer dialogue or defenses.
I formed my initial findings from the statement, argument and necessary mathematics before consulting assessment tables or earlier findings.
I inspected the invoked parts of C1200 v1 directly at Git blob `11a2c83965986aad2825578a7baface58672e497` while its separate review was pending.
This finding concerns C1201 and makes no Task completion decision.

### The largest normal part

Unitary generation bounds the norm of each represented element in every GNS representation by the sum of absolute values of its coefficients in any expression as a linear combination of unitary words.
The same bound works in the universal norm.
The span defining \(z\) reduces both algebras since \(H_0\) reduces \(W\) and \(W\) commutes with \(W'\).
For a nonzero remainder \(q\) of the final projections in \(z\), some \(qTP\), \(T\in W'\), is nonzero and its polar partial isometry would enlarge the family.
Each initial projection commutes with left multiplication by \(\mathcal M\) on \(H_0\).
Thus the proposed sum defining \(\widetilde a\) is bounded by \(\|a\|\), restricts to \(a\) on the first block and commutes with every block of \(W'\), including the reducing complement of \(z\).
This proves surjectivity, and vanishing on \(W'H_0\) gives injectivity on \(zW\).

The vectors \(v_i^*\Omega\) have total squared norm \(\|z\Omega\|^2\), so even for an uncountable family the positive terms defining \(k\) are summable in \(L^1\).
The trace pairs this density with left multiplication in the stated order.
The contraction associated to any competing density \(l\) intertwines the actions on the dense cyclic domain, hence after extension by zero belongs to \(W'\).
Its range lies in \(H_0\), so centrality gives \(T=zT=Tz\).
This yields the required domination by the \(z\)-component on all squares.
The simultaneous approximation argument applies to \(l^{1/2},k^{1/2}\) and the positive spectral projection of \(l-k\), giving \(l\le k\) by faithfulness.

### The entropy identities

Each measurement has nonnegative probabilities summing to one.
A zero trace term comes from a zero algebra element, and a positive numerator at a vanishing denominator gives the lower semicontinuous value \(+\infty\).
Taking suprema gives lower semicontinuity and the inclusion of tests gives restriction monotonicity.
The spectral probabilities weighted by \(a_i\) are positive by traciality even when \(a_i\) and \(k\) do not commute.
Their means and the decreasing convex function \(-\log\) give the stated upper bound, since the negative part is integrable.

For \(u=b/L\) the two variance identities give algebraic sums of squares.
When both exponents in the binomial tests are odd, removing the even powers by conjugation leaves \(u^*(1-uu^*)u\).
The grid function has Lipschitz constant at most \(L^2\) and the variance of the sample proportion is at most \(1/(4N)\).
This gives the uniform error in the first logarithm while the binomial first moment gives the denominator exactly.
The classical inequality also holds at infinite relative entropy.

For the reverse bound the two approximations must use the same \(b\).
The double commutant argument on the pair of vectors gives precisely this, with \(L^2\) convergence on the trace vector and norm convergence on the other vector.
The products converge in \(L^1\) by Cauchy–Schwarz.
The resolvent bound costs at most \(1/c\) times the \(L^1\) error for fixed \(N\), so no uniform bound on the approximating operators is needed.
Dividing by \(c\) replaces \(b\) by \(b/\sqrt c\) in the allowed tests and adds the same constant to both logarithms.
Before this rescaling the limiting denominator for fixed \(N\) is \(\tau(k f_N(k))+(1-w)/N\).
As \(N\) grows this tends to the trace of the support of \(k\) by domination by \(1+k\), while \(\tau\log f_N(k)\) diverges to \(+\infty\) whenever the kernel has positive trace.
If \(k=0\) the denominator is \(1/N\), which reinforces the divergence.
With full support the denominator tends to one, including when the negative logarithmic tail is infinite.
Jensen and its strict equality condition give the mass bound and force \(k=1\) and zero residual mass at zero cost.

Product tests give the lower bound even for an infinite cost by using the trivial measurement on the other factor.
For the upper bound the tensor of the normal parts is dominated on squares by positivity of the other three terms in the expansion.
The product spectral integral adds since both positive logarithmic parts are integrable.
For (3) the two vectors are unit vectors with overlap \(\tau(k^{1/2})\).
The two possibly nonzero eigenvalues of the projection difference are \(\pm\sqrt{1-\tau(k^{1/2})^2}\), and Jensen gives the asserted estimate on all represented contractions.

### Extension and determinant class

In C1200 the two support projections on the cyclic domain extend to the projections onto the closures of the ranges of \(X^*\) and \(X\).
The inverse equations therefore force the actual range condition and the unique inverse vector on the initial support.
The cyclic subspace reduces the bounded matrices, so their range and kernel decompositions split the inverse domains as well.
This gives uniqueness and passes the word and relation tests to both components of any nontrivial convex decomposition.
For a normal vector the spectral truncations identify the domain with square integrability of the affiliated product, including all entries in each finite column.
Thus the face argument extends the normalized normal part with weight \(w>0\), and uniqueness gives domination also when \(w=1\).
The density \(k/w\) has cost \(H_A+\log w\).

I checked both directions of the common cutoff used here.
The loss from intersecting the low spaces is at most the sum of their discarded traces, with summable budgets available separately for each word.
The coefficients \(e^{-2j}\) ensure bounded products, and the sum of the discarded traces over \(j\) controls the negative logarithm of the cutoff.
Normalization adds \(\log\tau(h^2)\le0\) to \(-2\tau\log h\), and injectivity gives faithfulness.
Conversely the product estimate of C1200 (4) applies to \(x(k/w)^{1/2}\) and \((k/w)^{-1/2}\).
The first has finite second moment and the second has integrable positive logarithm, exactly as required.
Without logarithmic integrability the large projection where \(h=1\) still gives arbitrarily close normal restrictions in norm.

In [C1186 v2](../../claims/Yin_C_A1186_v2.md#quadratic-bilateral-valuations-and-central-contractions) the empty fitting values recover the same state on both sides.
The construction (20) for every state uses the algebraic cyclic domain, and the central contractions in (21) act boundedly even there.
This is the scope checked in [R1137 v1](Yin_R_A1137_v1.md#quadratic-bilateral-recognition-and-central-contractions) and retained by [R1137 v2](Yin_R_A1137_v2.md#finding).
No uniqueness of a valuation over an unbounded state is required.

For a countable group there are only countably many integral group-ring matrices, so their relative inverse entries together with the group form a countable generating set.
In [C1191 (6)](../../claims/Yin_C_A1191_v1.md#testing-scalar-expressions), clearing denominators only in the equations leaves the coordinate selectors unchanged, so the prescribed entries give the entire rational regular closure as checked in [R1142](Yin_R_A1142_v1.md#finding).
I checked the two graph comparisons and reciprocal singular laws of C516 against [R459](Yin_R_A0459_v1.md#finding).
Zero padding and clearing denominators preserve finiteness off the kernel, and the complex span retains positive logarithmic integrability by the intersection estimate with threshold \(2e^r\).
This proves the equivalence for individual finiteness under the [summed trace convention](../../tasks/Yin_T_A0006_v2.md#upgraded-lower-bound-questions).
Each measurement uses finite calculations, with a supremum over all such measurements.
The equivalence gives no uniform lower bound or nonnegativity conclusion.

I used [R1068](Yin_R_A1068_v1.md#finding) for the unconditional construction in C1114.
Its finitely generated supporting subgroup and finitely presented overgroup are countable, and integrating \(\sigma_B((0,e^{-t}])\ge a t^{-1+\eta}\) at infinity gives the divergent negative logarithmic moment on both.
This excludes finite cost for every extending state despite the norm approximation.
Restoring the initial selectors and omitting subsequent decisions reproduced the reviewed proposal hashes for C1186 v2, C1191, C516 and C1114.
I used the recorded source inspections within those findings' scopes without reauditing the original external proofs.
The [finite-dimensional comparison](../literature/BFT17/readme.md#unaudited-discovery-overview) supplies context only.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Initial proposal](../../claims/Yin_C_A1201_v1.md#decision-initial) | Fixed proposal and declared inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1201_v1.md#statement) | Both entropy formulae, topology, tensor products, norm, extension, valuations and group criterion. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1201_v1.md#argument) | Whole argument through (1)–(3), the common extension criterion and the divergent example. |
| [Finding](#finding) | [C1200](../../claims/Yin_C_A1200_v1.md#statement) | Face, uniqueness, normal vector test, integral inverses, simultaneous cutoffs and faithful approximation of the trace. |
| [Finding](#finding) | [C1186 v2](../../claims/Yin_C_A1186_v2.md#decision-reviewed-symmetric-spaces-and-valuations) | Recovery (15) and existence (20) for arbitrary algebraic states. |
| [Finding](#finding) | [C516](../../claims/Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Rational regular closure, positive logarithms and individual integral determinant class with zeros omitted. |
| [Finding](#finding) | [C1114](../../claims/Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Unconditional countable examples and divergence of the individual logarithmic moment. |
