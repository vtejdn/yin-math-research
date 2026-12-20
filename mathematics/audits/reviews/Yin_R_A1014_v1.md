---
author: Yin
---

# Independent review of the finite vector test for the rank field

## Finding

At 2026-12-20T23:03 UTC I completed the initial independent review for Yin of the full [statement](../../claims/Yin_C_A1055_v1.md#statement) and [argument](../../claims/Yin_C_A1055_v1.md#argument) of C1055 v1 [registered at 2026-12-20T23:00 UTC](../../claims/Yin_C_A1055_v1.md#decision-initial).
I worked in a separate agent context and took no part in proof development.
I received the fixed claim, the applicable rules and human scope, and access to the named inputs and relevant Task contracts.
I examined the claim and the arguments of its direct inputs before consulting the independent findings on those inputs.
I received no development dialogue, author defense or prior review of C1055.

**Mathematical conclusion.**
The proof establishes the equivalences, both strengthenings, the uniform obstruction in a single coordinate and the smallest admissible field.
I found no unresolved mathematical step.
The result concerns coefficient changes for the tracial rank in [A0009](../../tasks/Yin_T_A0009_v1.md#contract).
It gives no unconditional integrality or denominator bound for [A0001](../../tasks/Yin_T_A0001_v1.md#contract), [A0004](../../tasks/Yin_T_A0004_v2.md#contract) or [A0005](../../tasks/Yin_T_A0005_v1.md#contract).
I make no Task completion assessment.

### Scalar specialization and kernel vectors

With \(t\) maximal, each remaining coordinate is algebraic over the preceding field.
The products of the successive powers below the respective monic degrees form a basis over \(k(t)\).
After reduction from the last coordinate backwards, each generator of the relation ideal has zero coefficients in that basis.
Algebraic independence makes these identities of rational functions.
Thus every solution of the specialized triangular equations satisfies all the original relations wherever the finitely many denominators are nonzero.
Those denominators stay nonzero near \(t\), and \(\mathbb Q(i)\subseteq k\) gives density.
For a specialized monic polynomial \(g_n\) of degree \(d\), the nearest root to \(b_i\) is at distance at most \(|g_n(b_i)|^{1/d}\).
The right side tends to zero by induction on the preceding choices, and algebraic closedness puts the root in \(k\).
This works with repeated roots and with empty subtuples, including a constant sequence when \(x\in k^s\).

Under 1, [C1025](../../claims/Yin_C_A1025_v1.md#returning-to-the-original-group) gives field of definition \(kF(G)=k\) for the sublevel at the rank of each matrix at \(x\).
Every point of \(V_x\) therefore gives the required upper bound, simultaneously for all the prescribed matrices.
The sequence depends only on the tuple.
The comparison with [C1024](../../claims/Yin_C_A1024_v1.md#constant-and-varying-coefficients) is accurate.
Its finite specialization controls ranks, while the triangular construction here also gives ordinary convergence of parameters.

For \(m\) input columns, \({\rm t}(P_n)=m-r(A(x_n))\ge{\rm t}(P)\).
Since \(A(x_n)P_n=0\), the operator norm of \(A(x)P_n\) tends to zero and its squared \(L^2\) norm is at most \(m\) times the squared operator norm.
For fixed \(a>0\), the inequality \(a^2Q_a\le A(x)^*A(x)\) gives
\[
  0\le {\rm t}((I-P)P_n)
       \le a^{-2}\|A(x)P_n\|_2^2+{\rm t}(1_{(0,a)}(|A(x)|)).
\]
Taking the upper limit in \(n\) and then decreasing \(a\) to zero gives zero by normality.
The squared projection difference lies between zero and twice this overlap by the trace inequality.
For a bounded column \(v\), \(\|(P_n-P)v\|_2\le\|v\|\|P_n-P\|_2\) by traciality.
Density and contractivity give strong convergence without a separability assumption.

The argument of [C837](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns) works over the star subring \(kG\) because the column remainders for a matrix and its adjoint use only ring operations and scalar relative inverses.
Conjugation stability makes the adjoint of each input matrix a matrix over \(kG\).
The sum of the orthogonal range projections for the adjoint gives the initial support, so its complement \(P_n\) has entries in the actual regular closure and is bounded.
For \(kG\)-columns \(v_n\to\xi\), available by finite support approximation, the error of \(P_nv_n\) is at most \(\|v_n-\xi\|_2+\|(P_n-P)\xi\|_2\).
This proves all the simultaneous vector assertions with each approximant bounded.

### Finite lists and the common multipliers

For each nonzero \(u_i\), the orbit under its stabilizer of a site with nonzero coefficient consists of distinct sites carrying that coefficient.
Square summability makes the stabilizer finite.
The translates from \(u_i\) to a fixed \(u_j\) thus require only finitely many equations even for infinite \(S\).
Zero rows of \(C\) persist on \(V_C\) and handle all zero pairs.
The equations are linear in the unknown basis column and affine in the scalar parameters.
A \(k\)-relation on \(u\) is exactly a row relation on \(C\) by independence, so all persist.
The finitely many minors keep their vanishing pattern eventually, and the Gram determinant of the approximating basis stays positive.
Thus each sublist keeps its dimension.
Elimination on the new coefficient matrix over \(k\) gives a \(k\)-basis of relations whose complex span is the whole relation space.
The resulting vectors are bounded regular elements and converge since both factors in the finite product converge.
The zero list admits the stated choice directly.

Conversely, 2 alone controls all coefficients of a pencil.
For nontrivial \(G\) a two-dimensional subspace contains infinitely many lines, so one can avoid the finitely many lines of the nonzero entries with a single \(h\).
For each such entry, independence persists under the approximations.
Write \(\alpha,\beta,\gamma\in k\) for the multipliers given by the three dependent pairs based at \(h',\xi'_j,h'+\xi'_j\), respectively.
The base vectors are nonzero, and the two retained additions give
\[
       (\alpha-\gamma)h'+(\beta-\gamma)\xi'_j=0 .
\]
Hence \(\beta=\gamma=\alpha\), with the same \(\alpha\) for all entries at that parameter since the pair based at \(h'\) is shared.
The convergence of \(\alpha h'\) to \(x_a h\) and of \(h'\) to \(h\ne0\) gives \(\alpha\to x_a\).
For each zero vector a single \(k\)-relation ensures that its approximant stays zero.
Each word requires finitely many intermediate translates, with inverse steps encoded by reversing forward equalities.
The retained row equations consequently give one solution at the common tuple.
The zero column uses density alone, and for trivial \(G\) the ordinary minor equations and C1025 give 1 directly.

### Uniform separation of a coordinate

If \(F(G)\not\subseteq k\), minimality of the simultaneous field in C1025 guarantees a bad sublevel over \(kG\).
Its matrix has at least one column.
[C1022](../../claims/Yin_C_A1022_v1.md#polynomial-sublevels) applies with base field \(\mathbb C\), algebra \(\mathbb CG\) and the canonical Sylvester rank, so \(V\) and the larger sublevels are complex Zariski closed.
In every bounded degree evaluation on \(V\cap k^s\) gives rows over \(k\) with finite-dimensional span.
Elimination gives a complex basis of their common nullspace consisting of vectors over \(k\).
Thus the closure of these points is defined over \(k\) and is a proper subset of \(V\).
Its ordinary complement gives the required neighborhood of a point \(x\) in the difference.
If the descending chain at \(b+1/n\) stabilizes at \(N\), that member equals \(V\), so every \(k\)-point in the neighborhood has rank greater than \(b+1/N\).
One can take \(\delta=1/N\) even if \(r(X(x))<b\).

For \(m\) columns, the first coordinate applied to the kernel projection has initial projection equal to that kernel projection minus \(0\oplus\pi_{\ker Y(y)}\).
Its final projection is \(p_y\) onto the closure of the coordinate image.
Their traces agree by polar decomposition, giving
\[
 \tau(p_y)=(m-r(X(y)))-(m-1-r(Y(y))).
\]
For \(m=1\) the second nullity is zero.
By minimal column number the rank bound on \(Y\) holds throughout \(V_x\).
This gives the trace loss \(\delta\) at nearby \(k\)-points of \(V_x\), which exist by the scalar argument, and forces \(\tau(p_x)\ge\delta\).

For the trace vector \(\Omega\), the vector representing \(p_x\) is \(p_x\Omega\in p_xH\), so an actual first coordinate can approach it within \(\sqrt\delta/3\) even if the image is not closed.
Since \(\tau(p_y p_x)=\tau(p_y p_x p_y)\le\tau(p_y)\), the distance from \(p_x\) to \(p_yH\) is at least \(\sqrt\delta\) at these points.
Outside \(V_x\) some appended scalar equation forces the coordinate to vanish, giving the same lower bound from \(p_x\).
All appended equations hold at \(x\).
The triangle inequality gives the claimed \(2\sqrt\delta/3\) separation for the chosen coordinate.
Successive equations \(w=z_i v\) uniquely determine the monomial variables at every parameter, so restriction and extension preserve the coordinate exactly and yield the affine obstruction.
Finally, every algebraically closed field containing \(F(G)\) contains all its algebraic elements in \(\mathbb C\), and their field is stable under conjugation by reality of \(F(G)\).

### Sources and limits

I checked [The26b, Lemma 31.1, Tag 00FN, p. 63](../../literature/pdf/The26b--algebra-20261002.pdf#page=63) against the [recorded edition](../literature/The26b/readme.md#yin-on-countably-generated-algebras).
Both \(k\) and \(\mathbb C\) are Noetherian fields, so the lemma supplies finite generation of the relation ideal and stabilization of the descending closed sets via their vanishing ideals.
For relative inverses I accepted [JZ19, Propositions 3.2 and 3.4](../literature/JZ19/Yin_U001.md#regular-closure-definitions) at the recorded scope in the affiliated ring with proper involution.
I used [R984](Yin_R_A0984_v1.md#finding) for the unchanged group field theorem, [R981](Yin_R_A0981_v1.md#polynomial-sublevels) for the general sublevel argument and [R791](Yin_R_A0791_v1.md#regular-expressions-and-sources) for the matrix construction, and compared [R983](Yin_R_A0983_v1.md#simultaneous-specialization) for the scope of the earlier specialization.
I found no outstanding source issue at these uses.
I did not re-audit the external proofs.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1055_v1.md#statement) | All three conditions and all strengthenings, arbitrary discrete groups and generating sets, the single-coordinate obstruction and smallest field. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1055_v1.md#argument) | Whole proof including simultaneous ordinary specialization, projection convergence, finite lists, shared coefficients, minimal column number and linearization. |
| [Finding](#finding) | [C1025](../../claims/Yin_C_A1025_v1.md#statement) | Reality of the field and the upper bound and minimality for all polynomial rank sublevels over the given group. |
| [Finding](#finding) | [C1022](../../claims/Yin_C_A1022_v1.md#polynomial-sublevels) | Closedness over the complex numbers for canonical rank on complex group ring matrices. |
| [Finding](#finding) | [C837](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Rectangular matrix supports over the actual regular closure of a star subring. |
| [Finding](#finding) | [The26b](../literature/The26b/readme.md#yin-on-countably-generated-algebras) | Lemma 31.1 for two finite polynomial rings over fields. |
| [Finding](#finding) | [C1024](../../claims/Yin_C_A1024_v1.md#constant-and-varying-coefficients) | Comparison with simultaneous rank specialization at scalar points. |
