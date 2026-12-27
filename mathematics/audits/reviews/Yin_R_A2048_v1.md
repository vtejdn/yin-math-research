---
author: Yin
---

# Exact comparison by varying one edge

## Finding

At 2026-12-27T12:25 UTC I independently checked the full statement and argument of [C2081 v1](../../claims/Yin_C_A2081_v1.md#decision-initial) for Yin.
I was an isolated reviewing agent with no role in the development of the proof.
I formed my findings from the fixed mathematics, the [A0003 v3 contract](../../tasks/Yin_T_A0003_v3.md#contract) and the necessary source passages before checking the selected dependency decisions and their review coverage.
I received no prior verdict on this proof or account of its development.

**Conclusion.**
The argument proves (1) in the original group, including simultaneous comparison in fixed sizes, and proves both implications of (2) and the stated consequences.
The example excludes the two indicated earlier hypotheses.
Neither the existence of all opposite residues nor deletion for all finitely generated torsion-free groups follows.

### The two representations

Conjugates of one free generator by distinct powers of the other freely generate by reduction.
In the one-cyclic alternative the same reduction separates the copies of \(L\) at distinct powers.
A product of nonidentity elements in two distinct copies has infinite order, and disjoint pairs avoiding the original copy give free factors relative to \(L\).
This explains the nontriviality condition on \(L\) in that alternative.
Passing to the amalgam preserves reduction since the intersection with the edge in the smaller vertex is still \(K\).
In the HNN case reduction tests membership in \(K'\) between \(h,h^{-1}\) and in \(K\) between \(h^{-1},h\).
These tests are unchanged in the smaller vertex containing \(L\).
The reduced path calculation of C839 thus embeds the smaller presentation, whose relations involving \(h\) use only \(L\).
In each case \(\langle P,u_{ij}\rangle=P*F_{d^2}\).

For C981 take the initial edge algebra to be \(M_K\).
The loop transports \(M_{K'}\) to \(M_K\), and on the tree a visit to the other vertex inserts the exponential and its inverse around the syllable.
Centralization of \(M_K\) preserves the relations.
In the expansion of a reduced path the blocks between successive symmetries are centered over \(M_K\), including a zero-length return by the reduction test.
Amalgamated freeness kills these terms and the original reduced path has zero trace.
Shortening at an edge expectation gives invariance for all closed words, hence for every moment of the bounded Gram matrices and therefore for their ranks.
In particular the whole matrix (5) varies with constant rank even when the prescribed entries use the moving letter.
Norm differentiation gives (3), and distributing each derivative of a word in one entry gives a single column and row for each differentiated occurrence.
The number \(r\) for the prescribed matrices is independent of \(d\).

### The support and dimension estimates

For (4) put \(f=[Z]_P\) and stack \((I-D_0)V_d\) above \(I-f\) to form \(T\).
Its kernel is nonzero because \(TZ=0\) with \(Z\ne0\).
The kernel projection is calculated in the subgroup algebra by spectral calculus, with the same trace in the ambient algebra.
For \(p=[\pi_{\ker T}]_P\) we have \(0\ne p\le f\).
C1003 applies with \(d^2\) distinct loop letters over the scalars and with \(I-f\) in the constant coefficient.
For any nonzero vector in the scalar support of \(p\), choose a nonzero coordinate \(j\).
The coefficient for each \(u_{ij}\), \(i>n\), sends that vector to a nonzero multiple of the corresponding output basis vector.
Hence the join \(W(p)\) in C1003 has trace at least \(d-n\), even if the vertex coefficient contributes nothing.
Consequently
\[
  \mathrm t(f)\ge \mathrm t(p)=\nu T+\mathrm t(W(p))>d-n .
\]
Inverting and relabeling the free basis gives the adjoint case.
With every row retained in a square submatrix of the same form, the strict inequality would exceed its width.
This proves the required invertibility over the finite affiliated algebra.

Under (6) the coordinate images \(Z,W\) are nonzero since the respective coordinate kernels have dimensions \(\nu B,\nu C^*\).
The last \(d-n\) output rows of \(Y\) and the \(z\) rows of \(Y^*\) give the two equations needed for (7).
For the first variation the rescaling \(Y(t)(I-p+t^{-1}p)\) has unchanged rank and tends to \(Y+\mathrm i(\partial Y)p\).
The latter gains precisely the rank of \(q(\partial Y)p\), which must vanish by lower semicontinuity as in C976.

In the resulting product (8) the moving part is \(W^*s h Z\) on the loop and \(W^*s h Z-W^*h s Z\) on the tree.
The same symmetry acts in every coordinate.
Taking expectation of the product times its adjoint therefore retains all cross terms and yields \(L_1 E_K(R_1R_1^*)L_1^*=0\).
Positivity gives \(L_1[R_1]_K=0\), so minimality gives \([L_1^*]_K\le I-[R_1]_K\).
The range projection of a coordinate compression of either containing module is over \(M_K\) and has trace at most the original trace.
This proves (9) without assuming orthogonality survives compression.

On the loop, conjugation by \(h\) preserves the trace of the \(P\)-support.
On the tree the two relevant columns are \((I,-h^{-1})^{\mathsf T}\) and \((h,I)^{\mathsf T}\) with diagonal amplification understood.
For either column \(T\), the projection \(F=T[X]_P T^*/2\) is the \(P\)-support of \(TX\) since \(T^*T=2I\).
Its expectation has trace \(\mathrm t([X]_P)\) and is bounded above by \(I/2\) since \(E_K(h)=0\).
Thus the support of \(E_K(F)\), exactly \([TX]_K\) by nested minimality, has trace at least twice that value.
In both cases (7) and (9) force \(a(d-2n)<r\), impossible for \(a=1,2\) and \(d>2n+r\).

### Elimination and recovery

The bottom square pivot is a unit by the all-rows argument, with rational inverse by Gram elimination.
After elimination let \(F\) be the map from \(\ker C\) to the quotient by \(\operatorname{im}B\) induced by the Schur complement.
Solving for the last input modulo \(\ker B\) gives \(\nu Y=\nu B+\dim\ker F\).
Projecting the triangular image to its first output gives \(\operatorname{im} C\), with kernel in the lower output equal to \(\operatorname{im}B+V\ker C\).
Thus \(\nu Y^*=\nu C^*+\dim\operatorname{coker}F\).
Failure of (6) gives injectivity or surjectivity, and the quotient map is represented by \(\pi_{\ker B^*}\).
The comparison is automatic if either dimension is zero.

Schur presentations add invertible coordinates and use invertible rational changes.
The input change transports the source kernel and the output change descends to the target quotient.
Added identity coordinates contribute zero to these two spaces, so restricting back gives a rational map in the original sizes.
The algebraic steps of C2079 used here require no finite-index hypothesis.
For simultaneous comparison the projected affine pencils may have affiliated coefficients.
The common left denominator in C2072 preserves all ranks, and the [polynomial estimate](../../claims/Yin_C_A0022_v1.md#simultaneous-generic-rank-and-degeneration) bounds the sum of rank deficits over each finite parameter set by the supremal rank for degree one.
This leaves only countably many exceptional parameters per pencil and allows induction keeping all earlier maxima.

For integer nullity \(k>0\), comparison with a zero matrix of height \(k\) identifies the kernel with \(U^k\).
The stack of the original matrix and the comparison map is injective and contains every \((0,y)\) in its image.
Its Gram left inverse restricted to these outputs gives a rational basis matrix for the kernel, whose Gram projection is rational.
Nullity zero gives the zero projection.
A direct summand realizing the opposite residue reduces (2) to this case, and the converse takes the rank of the rational projection, clearing its Schur denominator at integer rank cost.
For numerical rank with denominator \(m\), \(m-1\) copies suffice for the opposite.
All opposites give scalar relative inverses by the formula in C2079, while equality of closures gives the matrix projections by matrix regularity.
C131 v1 identifies the unrestricted finite-rank witnesses in the Task with membership in \(R_G\), so equality of closures is exactly the required deletion criterion on the stated class.

### The example and source coverage

The group used in C2080 is available by [C1222](../../claims/Yin_C_A1222_v1.md#a-list-measured-in-units-of-trace) and [C561](../../claims/Yin_C_A0561_v1.md#the-two-universal-groups).
The indicated \(V_*\) contains a copy of the infinite cyclic group and a nontrivial finite quotient would give a nontrivial permutation representation.
Projection to the first coordinate in the proposed vertex embeds the required free product of the diagonal with the cyclic subgroup by normal form.
Cyclic reduction proves torsion-freeness, and every map to a finite group kills the generating copies of \(D\).
Any proper finite-index subgroup would give a nontrivial coset action, and a nonabelian free quotient admits a nontrivial finite quotient.

If \((x,y)K(x,y)^{-1}\subseteq K\), malnormality of the free factor \(W\) in \(W*D\) first puts both coordinates in \(W\).
Then \(y^{-1}x\) centralizes every element of \(W\), whose center is trivial by reduction.
Hence the conjugator belongs to \(K\).
For a reduced alternating word outside \(K\), its last syllable consequently sends some \(k\in K\) outside \(K\) by conjugation.
The remaining syllables on both sides preserve reduction around this middle syllable, excluding centralization.
Inside \(K\) the center is trivial.
This uses the whole subgroup condition and makes no malnormality assumption on the diagonal.

I found no missing source input for these uses.
I checked the selected decisions and their statement and argument bindings in R793, R939, R934, R961, R1952, R2039, R2046 and R2047, all independent, and in [R165](Yin_R_A0165_v1.md#group-algebra-criterion), a self-review.
For C131 I checked the equalizer argument against the recorded JZ19 inspections of [regular closure](../literature/JZ19/Yin_U001.md#regular-closure-definitions) and [epimorphisms and dominion](../literature/JZ19/Yin_U001.md#epic-rank-linearization).
The balancing tensor after denominator clearing is \(a\otimes t-s\otimes b\), so the negative of its commutator decomposition gives the required sign and the same two fraction witnesses as in the Task.
I relied on established inputs at the indicated scopes without auditing the original external proofs anew.
This review covers C2081 v1 and its uses of those inputs, without extending earlier findings or assessing Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2081 v1 statement](../../claims/Yin_C_A2081_v1.md#statement) | Both splittings, the cyclic alternative, exact and simultaneous comparison, (2), regularity, deletion and the example. |
| [Finding](#finding) | [C2081 v1 argument](../../claims/Yin_C_A2081_v1.md#argument) | Whole proof including (3)–(9), both strict bounds, Schur elimination, recovery and the diagonal centralizer. |
| [Finding](#finding) | [C839](../../claims/Yin_C_A0839_v1.md#decision-reviewed-reduced-graph-law) | Reduced path normal forms and the group trace for the tree and loop. |
| [Finding](#finding) | [C981](../../claims/Yin_C_A0981_v1.md#decision-reviewed-incidence) | Variation at one edge, preservation of closed path traces and the joint support implication. |
| [Finding](#finding) | [C976](../../claims/Yin_C_A0976_v1.md#decision-reviewed-free-factor-rank) | First variation (2) for the norm differentiable rectangular path. |
| [Finding](#finding) | [C1003](../../claims/Yin_C_A1003_v1.md#decision-reviewed-transports) | Least vertex minimizer and separate scalar-edge images for the stack, adjoint and square pivot. |
| [Finding](#finding) | [C1985](../../claims/Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Schur presentations, rank shifts and Gram inversion in the actual division closure. |
| [Finding](#finding) | [C2072](../../claims/Yin_C_A2072_v1.md#decision-reviewed-compressed-comparison) | Affiliated affine lines and simultaneous preservation of endpoint ranks. |
| [Finding](#finding) | [C2079](../../claims/Yin_C_A2079_v1.md#decision-reviewed-free-quotients) | Two triangular nullities, rational coordinate transport, recovery and residue arithmetic, all applied directly in the original group. |
| [Finding](#finding) | [C2080](../../claims/Yin_C_A2080_v1.md#decision-reviewed-whole-conjugation-gap) | Existence of the initial torsion-free group and the earlier finite-index free quotient hypothesis excluded here. |
| [Finding](#finding) | [C131 v1](../../claims/Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Unrestricted finite-rank witnesses for the regular closure and equivalence of complete deletion with equality of closures. |
| [Finding](#finding) | [C2017](../../claims/Yin_C_A2017_v1.md#statement) | Comparison only with the earlier centralizing-word hypothesis on this splitting. |
