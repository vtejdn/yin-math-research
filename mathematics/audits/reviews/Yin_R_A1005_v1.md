---
author: Yin
---

# Independent review of the Laurent series rank and its restriction to scalar extensions

## Finding

At 2026-12-20T22:21 UTC I completed an initial independent review for Yin of the full [statement](../../claims/Yin_C_A1046_v1.md#statement) and [argument](../../claims/Yin_C_A1046_v1.md#argument) of C1046 v1 [registered at 2026-12-20T22:19 UTC](../../claims/Yin_C_A1046_v1.md#decision-initial).
I worked in a separate agent context and took no part in proof development.
I received the fixed claim, the applicable rules and human scope, with access to the named mathematical inputs and [Task A0009](../../tasks/Yin_T_A0009_v1.md#contract) for scope.
I checked the argument and its inputs before comparing the independent findings on the earlier claims cited below.
I received no development discussion, author defense or prior verdict on C1046.

**Mathematical conclusion.**
All three assertions hold for arbitrary fields, including finite and imperfect fields.
The rank on the whole Laurent series ring is the unique extension of the specified power series rank.
The comparison with every extension of the original coefficient rank concerns the tensor subring only.
I found no unresolved step in this claim.
This review makes no Task completion assessment.

### Truncation, localization and the value group

For each left module the image formula \(y=T_n(X)u\) has dimension \(a_n\) by [C982](../../claims/Yin_C_A0982_v1.md#dimension-calculus-on-all-modules) applied to unrestricted \(u\).
Every shorter input lifts by appending zero, so projection onto the earlier outputs has image of dimension \(a_{n-1}\).
The kernel is the formula on the last \(m\) coordinates with all preceding outputs zero.
Projection additivity gives dimension \(d_n\), also for \(n=1\) with empty earlier output.
Prepending zero to \(u\) prepends zero to the output, proving inclusion of the terminal formulas on every left module.
Thus monotonicity applies to these projected equations without any assumption of module splittings.
The increments lie in \([0,m]\), and their increasing averages converge to the same limit.
The rectangular size bound \(a_n\le n\min(m,b)\) gives the sharper limit bound and covers empty sizes.

Convolution gives \(T_n(XY)=T_n(X)T_n(Y)\) in the indicated coefficient order.
Regrouping by matrix indices preserves direct sums and triangular blocks, and a constant matrix gives \(n\) diagonal copies.
Dividing by \(n\) therefore normalizes each rank and preserves \(r\) on constants.
The axioms pass to pointwise limits and the first average gives the constant term bound.
The shift has \(n-1\) unit pivots.
Its limiting full rank and the Sylvester product inequality in [C1020](../../claims/Yin_C_A1020_v1.md#finite-matching-and-localization) imply that multiplying any matrix by a power of \(t\) preserves rank.
This central shift is injective on series, and any two clearings agree after passage to the larger exponent.
Common clearings for blocks and added exponents for products give the localized axioms, and invertibility forces these values on every extension.
For a substitution with linear coefficient \(c\ne0\), the changes of input and output basis use the same triangular scalar matrix with diagonal \(1,c,\ldots,c^{n-1}\), repeated for \(b\) and \(m\) coordinates respectively.
They intertwine the two truncated multiplications, and the substituted denominator remains invertible on Laurent series.

A basis of the finite coefficient span recovers scalar Laurent series by taking its coordinate sequences, all bounded below in exponent.
Comparing coefficients proves uniqueness for each such basis and injectivity of the tensor map.
The discrete argument applies even to matrices without a common finite coefficient span.
The bounded increments in the lattice stabilize for each fixed power series matrix, so the sum of their deficits from the limit is finite, nonnegative and in the same lattice.
The eventual increment is a difference of two original matrix ranks.
Clearing a single power for any finite Laurent matrix gives inclusion of the generated additive groups in one direction, and constant matrices give the reverse.
This uses neither a uniform stabilization index nor a minimal choice of \(D\).

### Fixed field and comparison

The substitution \(\xi(t)=t+t^2\) preserves orders and has a recursive inverse.
Each positive iterate is a monic polynomial of degree \(2^j\), including in characteristic two.
A nonconstant fixed element would give a fixed \(g\) of positive order \(l\) by the stated inversion or subtraction.
The orders \(ql+i\) for \(0\le i<l\) cover each integer exactly once.
Successive cancellation converges in the order topology, with the exponents \(q\) bounded below, and a nonzero combination of the \(t^i\) with coefficients in \(k((g))\) has a unique term of least order.
Thus the extension has degree \(l\).
Continuity fixes all of \(k((g))\) under every iterate, contradicting the finite number of distinct roots of the minimal polynomial of \(t\).
This needs no separability.

For algebraically closed \(k\), [C1022](../../claims/Yin_C_A1022_v1.md#polynomial-sublevels) applies to both ranks over the field \(L\) itself.
Its interpolation argument uses the triangular bound and polynomial growth over any field.
Invariance of \(v\) gives a bijection of each sublevel under \(\xi\), which preserves the space of vanishing polynomials of every bounded degree by acting on coefficients.
The unique reduced echelon basis is therefore over the fixed field \(k\).
Only this linear algebra step of [C1024](../../claims/Yin_C_A1024_v1.md#rank-invariance-and-fields-of-definition) is used.
The sublevel through \(z\) contains \(V_z\), giving the lower bound (1).

For the reverse bound the nonzero component \(p(z)\) makes \(k[z,1/p(z)]\) a nonzero finite type \(k\)-algebra.
A maximal residue field is \(k\) by the weak Nullstellensatz.
The images of the coordinates preserve every relation over \(k\) and keep \(p\) nonzero.
Independence of the coefficient basis over \(k\) now preserves nonvanishing of the original \(L\)-polynomial at this point.
Taking the constant polynomial one also ensures nonemptiness.
Thus the closure of the \(k\)-points contains \(z\), and closedness at the supremum bounds every competitor there, including \(v\).
Every finite tensor matrix uses finitely many scalar coefficients, so the comparison is pointwise on all matrices.
[C1028](../../claims/Yin_C_A1028_v1.md#maximal-extensions) identifies the greatest rank with the natural extension when the separably algebraic part is trivial.

For general \(k\), set \(H=\bar k((t))\).
Under the canonical tensor identifications Jiang and Li give
\[
 N_{H/\bar k}(N_{\bar k/k}(r))=N_{H/k}(r)=N_{H/L}(N_{L/k}(r)).
\]
The left side agrees on \(R\otimes_k L\) with the original limit because every cleared truncation there is over \(R\).
The right side restricts to \(N_{L/k}(r)\) by the extension property.
A nonzero series of positive order has distinct orders for all its nonzero scalar multiples of distinct powers, so no nonzero polynomial over \(k\) can annihilate it.
Inversion and subtraction of the constant term preserve algebraicity and exclude every nonconstant algebraic series.
Hence \(k_s=k\) in \(L\), and the all-characteristics comparison of C1028 gives greatestness over the original field.

### Source coverage

I compared the preceding uses with [R940](Yin_R_A0940_v1.md#finding), [R979](Yin_R_A0979_v1.md#finding), [R981](Yin_R_A0981_v1.md#finding), [R983](Yin_R_A0983_v1.md#finding) and [R987](Yin_R_A0987_v1.md#finding) at their respective fixed inputs.
In particular C1028 compares the normalized finite restriction with each competitor by the triangular compression at the diagonal.
Its estimate applies to arbitrary rectangular matrices when \(k_s=k\).
I accept the [Jiang–Li construction](../literature/JL21/Yin_U002.md#jl21-u002) and [finite residue extension theorem](../literature/The26b/Yin_U002.md#residue-fields-of-finite-type-algebras) at the recorded scopes.
The normalized rank forces invariant basis number by the product bound on mutual rectangular inverses.
I checked [Proposition 9.1](../../literature/pdf/JL21--arxiv-v2.pdf#page=32) in arXiv v2, pp. 32–34, for arbitrary intermediate fields and [Lemma 9.3](../../literature/pdf/JL21--arxiv-v2.pdf#page=35), pp. 35–36, for polynomial matrices.
For the quotient by \(t^n\), reversing the scalar basis indices interchanges the upper and lower triangular conventions without transposing the coefficient blocks.
The polynomial result, [JZLA20, §3](../literature/JZLA20/Yin_U001.md#natural-extensions) on truncated multiplication with regular coefficients and [C427](../../claims/Yin_C_A0427_v1.md#two-finite-matrices-at-each-order) on the last output degree as checked in [R369](Yin_R_A0369_v1.md#taylor-ranks) serve as comparisons.
I found no outstanding source issue in these uses.
I did not re-audit the bivariant dimension theory, the original commutative algebra proofs or the regular ultraproduct construction.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1046_v1.md#statement) | All three parts for every field, including the two ring domains, substitutions, matrixwise stabilization and equality of additive rank groups. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1046_v1.md#argument) | Whole proof from the terminal coefficient through full localization, the fixed field, specialization, both towers and greatestness. |
| [Finding](#finding) | [C982](../../claims/Yin_C_A0982_v1.md#dimension-calculus-on-all-modules) | Dimensions of matrix images, projection kernels and monotonicity on all left modules. |
| [Finding](#finding) | [C1020](../../claims/Yin_C_A1020_v1.md#finite-matching-and-localization) | Full central denominators in the Sylvester product inequality and localized axioms. |
| [Finding](#finding) | [C1022](../../claims/Yin_C_A1022_v1.md#polynomial-sublevels) | Closed polynomial sublevels on the scalar field for every normalized rank. |
| [Finding](#finding) | [C1024](../../claims/Yin_C_A1024_v1.md#rank-invariance-and-fields-of-definition) | Descent via uniqueness of reduced echelon bases. |
| [Finding](#finding) | [The26b](../literature/The26b/Yin_U002.md#residue-fields-of-finite-type-algebras) | Finite residue extensions of the ground field in the specialization with one inverted element. |
| [Finding](#finding) | [C1028](../../claims/Yin_C_A1028_v1.md#maximal-extensions) | Greatest natural rank for trivial separably algebraic part, over both ground fields. |
| [Finding](#finding) | [JL21](../literature/JL21/Yin_U002.md#jl21-u002) | Normalized extension, restriction and Proposition 9.1 for both towers in arXiv v2. |
| [Finding](#finding) | [JL21 polynomial comparison](../literature/JL21/readme.md#comparison-for-field-extensions) | Lemma 9.3 on arbitrary monic polynomials of growing degree. |
| [Finding](#finding) | [JZLA20](../literature/JZLA20/Yin_U001.md#natural-extensions) | Prior truncated multiplication for formal series in the regular ultraproduct setting. |
| [Finding](#finding) | [C427](../../claims/Yin_C_A0427_v1.md#two-finite-matrices-at-each-order) | Prior interpretation of the increment by the last output degree. |
