---
author: Yin
---

# Independent review of higher common derivatives and repeated strict types

<a id="finding"></a>
## Scope and verdict

At 2026-12-26T19:17 UTC a separate Codex agent for Yin reviewed the entire [statement](../../claims/Yin_C_F0650_v1.md#statement) and [argument](../../claims/Yin_C_F0650_v1.md#argument) of the [19:06 candidate](../../claims/Yin_C_F0650_v1.md#decision-higher-candidate).
The reviewer had no part in development and received the fixed candidate, the permitted inputs below and the review instructions in isolation.
No development discussion, author defense or prior review finding was supplied or consulted.
The review checked the earlier Claims at the interfaces used here, without repeating their full proofs.

**I found no gap in the implication (4)–(5), the determinant bound (13) or the resulting almost sure weak convergence (1).**
No proof repair is needed at this scope.
The multiplicities are arbitrary fixed positive integers for each fixed realization.
Separation along a deterministic subsequence gives the conclusion along that same subsequence.
The result retains the separation and marking assumptions and settles only this part of the Moore–Penrose question.

## Induction and rank

Factoring \(I-(A+B')X=(I-B'X[A])(I-AX)\) proves the composition law even for singular \(X\).
In particular applying the remaining derivatives to \(L_\xi\) differentiates both occurrences of \(X\) in \(XV_a(u,w)X\) as well as the partial derivatives of the outer polynomial.
This yields the required mixed derivative.
Each scalar evaluation contributes at most \(m_a\) products of a linear form in \(u\) and a linear form in the independent row \(w^*\).
The coefficients involve only the old evaluations.
Consequently the rank bound and every minor size are fixed before choosing \(X\).
All minors, with the old probes shared, are polynomials in the enlarged list of evaluations with fixed polynomial dependence on the original coefficients.
For each possible type the induction uses the original polynomial and all minors through \(R+1\) at every order \(1,\ldots,j\).
The union of the resulting first-order lists is finite independently of the physical dimensions.

For fixed directions the target is a polynomial in the old probes alone.
Restricting each ball to the span of the maximizing components of the nonzero polynomials preserves every maximum.
In these bounded dimensions the normalized tuples are compact and their products are nonzero polynomials, giving a uniform positive lower bound for the simultaneous fraction of the maxima.
Thus the target and the nonvanishing leading minors can use the same probes.
These probes are held fixed in differentiation.

At maximum rank \(r\), the \((r+1)\)-minor has zero norm over the entire initial balls.
The induction hypothesis on this polynomial makes every coefficient vanish in the ring with \(t_i^2=0\), since each subset of the remaining directions is allowed.
This handles \(r=0\) directly.
For \(r>0\) the chosen leading minors are units, so successive Schur complements give the summands \(d_i[u]d_i[w]/(d_{i-1}d_i)\) and zero residual.
No rank assertion at nearby matrices enters.
By (8) and induction, each minor of order \(i\le r\), including each replacement, has coefficients bounded by \(CH^C|d_i(0)|\).
Normalize by \(d_i(0)\).
The unreplaced ratios have constant term one, so truncating the inverse series at \(j\) gives the same kind of bound.
This controls both normalized pivots and their reciprocals regardless of their absolute sizes.

An allowed list of length \(j+1\ge2\) always contains a doubly restricted insertion.
After making it the first insertion, the last-row expansion of \(\lambda_i A_i\) uses the already controlled cofactor ratios and \(L_\xi(u,w_l)\).
Allowing \(w_l\) to be free leaves at most \(j-1\) more directions for the inductive estimate on \(p\), each with both endpoints restricted.
This gives precisely (11) for the indicated subsets after multiplying by \(\lambda_i(0)/\lambda_i\).
The last-column expansion uses the opposite endpoint.
Among the two sets of derivatives falling on \(A_i,B_i\), one is empty if the other has size \(j\), and otherwise at most one contains the exceptional direction.
Hence (11) always supplies the factor \(\|p\|_X\) while absorbing the pivot from (10).
This argument never divides by \(\|p\|_X\) and includes zero norms.

## Trace test

Writing \(J_x e_\delta=e_\delta\otimes x\) in type \(a\), failure of injectivity of \(XJ_x\) at every coordinate \(x\) would give independent kernel vectors on distinct physical coordinates, contradicting (12).
Full column rank at one such \(x\) is detected by coordinate rows.
Separate physical row components and one shared \(x\) make the determinant a permitted polynomial of positive norm.
The variation of \(XJ_x\) is \(XJ_x(J_w^*XJ_x)\), so determinant multiplicativity gives (14) even when the chosen row minor vanishes.

Each occurrence of the common \(V\) splits into boundedly many doubly restricted rank-one insertions on the physical spaces, repeated on the copies.
The extra insertion \(V_a(x,w)\) is allowed for every initial \(x\) and restricted \(w\).
The uniform estimate can be evaluated at that \(x\) after differentiation.
In the \(k\)-th derivative of (14), estimate (5) controls the left side at order \(k+1\).
Using (5) and the lower orders of (15) on the right leaves \(w^*(\partial_V^k T_a(X))x\) multiplied by \(p_X(g,x)\).
For fixed \(V,w\) the simultaneous maximum argument in \(g,x\) removes this factor using its positive norm, with no conditioning loss.
Order \(k+1\le N=b\sum_a m_a\) suffices.

The coefficient of \(t^{l-1}\) in \(X[tV]\) is \(X(VX)^{l-1}\), giving the stated factorial and the unnormalized partial traces after multiplication by \(V\).
Each trace against \(F_a\) involves at most \(b\) terms of (15) on its singular vectors.
Newton's identities therefore control all coefficients through \(N\), and \(\operatorname{rank}(VX)\le N\) kills the rest.
This uses only powers of the same common perturbation.

## Application to the arrays

The initial inverse has nullity \(o(n)\) at nonsingular regular levels while every physical dimension is \(p_a(n-o(n))\).
For the empty type list the maximum is one.
Otherwise the fixed cutoff supplies \(b\) before the derivative tests are specified.
The tests use only bounded lists of physical probes and fixed coefficients, with no physical trace in the polynomial.
The tangent in (35) is exactly the derivative of \(X[tV]\) at zero, and either restricted endpoint forces \(\Pi_a V_{\rm phys}\Pi_a=0\) in (36) for the corresponding physical rank-one matrix \(V_{\rm phys}\).
Thus the estimates include all the needed directions and all zero norms on the same initial balls.

The sum of the finitely many exclusions still has dimension \(o(n)\) and is independent of the level.
Further restriction shrinks the sets of insertions and preserves the cutoff, while the probe norms stay unchanged.
On the common complement \(\mathscr U=\bigoplus_a\mathbb C^{m_a}\otimes U_a\) the source and test projections act as the identity on the respective vectors.
Equation (3) of the initial inverse calculation thus gives exactly the completed compression \(Z\).
Since \(V\) is supported on \(\mathscr U\) on both sides, \(I+VX\) is upper triangular on \(\mathscr U\oplus\mathscr U^\perp\) with diagonal blocks \(I+(V|_{\mathscr U})Z\) and \(I\).
Extending each admissible compressed perturbation by zero gives the reverse inclusion of tests.

The normalized log maximum lies between zero and \(O((\log n)^{-6})\) off vanishing area on the regular sheets.
Multiplication of the maximum by \(|\det A_0|\) in the common comparison gives the supremum norm of the determinant polynomial restricted to the fixed-rank test set.
Its coefficients have level degree \(O(n)\) and the zero perturbation witnesses nonvanishing over the field.
The centered bounds apply to its logarithm and to \(\log|\det A_0|\) after division by \(n\).
Convergence in area on one disk bounds the centering constants of the difference, giving local uniform integrability and hence local \(L^1\) convergence to zero.
This meets the fixed-rank weak convergence criterion with eigenvalue weights \(1/(mn)\) and normalized free channel trace.
The auxiliary choices can be made jointly over the original arrays by independent randomization conditional on those arrays.
Fixing the additional random seeds gives sample-measurable choices of spaces, so Fubini permits the common comparison on this extension.
The final convergence event depends only on the original arrays and therefore has probability one under each permitted coupling.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0650_v1.md#statement) | All stated fixed multiplicities, hypotheses and convergence (1). |
| [Finding](#finding) | [Finite implication](../../claims/Yin_C_F0650_v1.md#derivatives) | Quantifiers, test dependence, endpoint convention and (2)–(5). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0650_v1.md#argument) | Whole proof from the simultaneous maximum lemma through the array application. |
| [Finding](#finding) | [Rank](../../claims/Yin_C_F0650_v1.md#rank) | Bilinear rank and recursive test construction. |
| [Finding](#finding) | [Pivots](../../claims/Yin_C_F0650_v1.md#pivots) | Zero norms, ring elimination and ratio estimates. |
| [Finding](#finding) | [Restriction](../../claims/Yin_C_F0650_v1.md#restriction) | Both cofactor expansions and the derivative partition in (11). |
| [Finding](#finding) | [Traces](../../claims/Yin_C_F0650_v1.md#trace) | Nullity, partial traces and the joint determinant estimate (13). |
| [Finding](#finding) | [Arrays](../../claims/Yin_C_F0650_v1.md#arrays) | Common compression, fixed cutoff and passage to the original laws. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Fixed Moore–Penrose realization and weak convergence normalization only. |
| [Finding](#finding) | [Separated types](../../claims/Yin_C_F0647_v1.md#statement) | Array assumptions, common flag, signs, marking and subsequence scope. |
| [Finding](#finding) | [Action criterion](../../claims/Yin_C_F0647_v1.md#support) | Alternative (6) for each mark. |
| [Finding](#finding) | [Initial inverse](../../claims/Yin_C_F0647_v1.md#probes) | Equation (3), rank and compression to the common complement. |
| [Finding](#finding) | [Column criterion](../../claims/Yin_C_F0647_v1.md#frames) | Passage from area convergence to weak convergence only. |
| [Finding](#finding) | [Scope of the derivative estimates](../../claims/Yin_C_F0648_v1.md#statement) | Arbitrary fixed repetitions and the same separation and marking assumptions. |
| [Finding](#finding) | [Polynomial tests](../../claims/Yin_C_F0648_v1.md#polynomials) | Relative estimate (35) on the initial balls including zero norms. |
| [Finding](#finding) | [Reversal](../../claims/Yin_C_F0648_v1.md#dual) | Both endpoint choices and simultaneous estimate (36). |
| [Finding](#finding) | [Determinant test](../../claims/Yin_C_F0646_v1.md#first) | Nonvanishing and partial trace identity, checked here for full rows across types. |
| [Finding](#finding) | [Fixed rank](../../claims/Yin_C_F0639_v1.md#statement) | Size-independent rank and stability under further common compressions. |
| [Finding](#finding) | [Rank comparison](../../claims/Yin_C_F0639_v1.md#return) | Fixed width in the joint maximum and centered criterion. |
| [Finding](#finding) | [Ordinary sites](../../claims/Yin_C_F0632_v1.md#sources) | Inherited site and exclusion conventions for the initial inverse and the cutoff. |
| [Finding](#finding) | [Algebraic area bounds](../../claims/Yin_C_F0506_v1.md#statement) | Uniformity in polynomial norms and degrees after normalization. |
| [Finding](#finding) | [Area criterion](../../claims/Yin_C_F0506_v1.md#limit) | Centering, tightness and local integrability. |
| [Finding](#finding) | [Joint maximum](../../claims/Yin_C_F0628_v1.md#statement) | Completed inverse, test set and equivalence to weak convergence. |
| [Finding](#finding) | [Algebraic norm](../../claims/Yin_C_F0628_v1.md#joint) | Determinant polynomial on the perturbation set and its normalization. |
