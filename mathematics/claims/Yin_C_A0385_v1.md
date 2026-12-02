---
author: Yin
---

# A measure limit of a selected entry of a fixed finite pencil remains rational

This completes the next small test proposed in [C384](Yin_C_A0384_v1.md#conditional-expectation-as-a-possible-route-to-descent).
The candidate proof uses central parameter rings and a subsequence on an irreducible algebraic parameter set.
It treats convergence of one selected inverse entry without requiring convergence of the other entries.
It does not prove the mixed-ring intersection \(R\cap U_H=D_H\) or continuation of a conditional-expectation formula to a singular affiliated evaluation.
The complete statement and argument were independently checked in [R319](../audits/reviews/Yin_R_A0319_v1.md#whole-finding).

## Statement

Let \(H=F(a,b)\), let \(D=D_H\subset U_H\) be its actual complex division closure, and let \(F\subset\mathbb CH\) be a fixed finite-dimensional complex vector space.
Fix an integer \(N\ge1\), and let \(L_n\in M_N(F)\) be actual units over \(U_H\).
If
\[
                    (L_n^{-1})_{11}\longrightarrow y
                              \quad\text{in measure},       \tag{1}
\]
then \(y\in D_H\).
More generally, the same conclusion holds for \(uL_n^{-1}v\), for fixed \(u\in\mathbb C^{1\times N}\) and \(v\in\mathbb C^{N\times1}\).
Only that scalar expression is assumed to converge.
The conclusion is membership in \(D_H\), not preservation of the original realization size or numerator support.

The actual free-group division theorem is the input retained in [Lin93-U001](../audits/literature/Lin93/Yin_U001.md#group-class-and-exact-theorems).
Because \(D\) is a division ring, an actual unit \(L_n\) is already a unit in \(M_N(D)\): otherwise elementary linear algebra over \(D\) would give a nonzero right kernel column over \(D\), contradicting its invertibility over \(U_H\).

## Inputs

[Lin93's actual free-group division theorem](../audits/literature/Lin93/Yin_U001.md#group-class-and-exact-theorems) supplies \(D_H\) as a division subring of the specified affiliated ring.
The [FK86 finite-tracial measure topology](../audits/literature/FK86/Yin_U001.md#measure-topology-interface) supplies continuity of products and linear operations.
The [scalar-fraction proof in C384](Yin_C_A0384_v1.md#a-finite-window-measure-closure-test-that-does-work) is independently checked in [R318](../audits/reviews/Yin_R_A0318_v1.md#mixed-closure-finding); its decisive argument is reproduced below and its new application is included in R319.
The parameter-domain, Noetherian and Ore arguments needed here are supplied explicitly.
No free-field limit theorem, arbitrary affiliated conditional-expectation formula or matrix-rank continuity assertion is assumed.

## The selected parameter subsequence

Choose a complex basis of \(F\), and write the entries of \(L_n\) in that basis.
Their coefficients give a sequence \(z_n\in\mathbb C^m\), where \(m=N^2\dim_{\mathbb C}F\).
Let \(L(z)\) be the resulting \(N\)-by-\(N\) matrix whose entries are linear combinations of those fixed basis elements with central coordinate parameters.
Thus \(L(z_n)=L_n\).

Choose a Zariski closed set \(V\subset\mathbb C^m\), minimal among the closed sets containing infinitely many terms of this sequence, with indices counted even when points repeat.
Such a minimal set exists because the Zariski topology is Noetherian.
It is nonempty and irreducible: a decomposition into two proper closed sets would put infinitely many selected terms in one of them, contradicting minimality.
Retain the infinite subsequence consisting of terms in \(V\).
Every proper Zariski closed subset of \(V\) contains only finitely many of this subsequence's terms, again by minimality.
This conclusion, rather than ordinary coefficient compactness, will exclude each of the finitely many exceptional polynomial denominators needed below.

Write \(C[V]=\mathbb C[z_1,\ldots,z_m]/I(V)\) for its coordinate ring and form
\[
                         A=D\otimes_{\mathbb C}C[V].        \tag{2}
\]
The complex coefficients are central in \(D\), so this is a ring.
For every \(z\in V\), evaluation is a unital ring map
\[
                   \operatorname{ev}_z:A\longrightarrow D.
\]
The same notation \(L\) denotes the image of the parameter matrix in \(M_N(A)\).

## Why the central parameter ring is a domain and is Ore

For every nonzero \(a\in A\), choose an expression
\[
                         a=\sum_{j=1}^s d_j\otimes f_j
\]
with the \(d_j\) complex-linearly independent and the coordinate functions \(f_j\in C[V]\) not all zero.
Its zero-evaluation set is exactly
\[
                  Z(a)=\{z\in V:f_j(z)=0\text{ for every }j\}.
\]
This is a proper Zariski closed subset of \(V\): by the definition of \(I(V)\), a nonzero coordinate function does not vanish at every complex point of \(V\).
All varieties and closed subsets here consist of complex points; their Zariski density in their coordinate-ring description is being used explicitly.
For nonzero \(a,b\in A\), irreducibility makes the two nonempty open sets \(V\setminus Z(a)\) and \(V\setminus Z(b)\) meet.
At a point in their intersection, \(\operatorname{ev}_z(a)\operatorname{ev}_z(b)\ne0\), since \(D\) is a division ring.
Thus \(ab\ne0\) in \(A\), proving that \(A\) is a domain.
In particular, each nonzero element of \(A\) evaluates nontrivially at all sufficiently late terms of the selected subsequence.

More explicitly, tensoring the coordinate-ring quotient with the complex vector space \(D\) gives
\[
 A\cong D[z_1,\ldots,z_m]/J,\qquad
 J=D[z_1,\ldots,z_m]I(V)=I(V)D[z_1,\ldots,z_m].
\]
The ideal is two-sided because every element of \(I(V)\) has central complex coefficients.
The kernel identification follows from exactness of tensoring complex vector spaces, or by choosing a complex basis of the coordinate-ring quotient and lifting it to the polynomial ring.
The ring \(A\) is therefore both left and right Noetherian.
For completeness, the Hilbert-basis argument works for a central indeterminate over any right Noetherian ring \(B\).
For a right ideal of \(B[t]\), its leading coefficients form a right ideal of \(B\): degrees can be aligned by powers of the central variable before adding polynomials.
Choose finitely many polynomials whose leading coefficients generate that ideal, and let \(d\) be the largest of their degrees.
Subtracting their suitable right multiples removes the leading term of every polynomial of degree at least \(d\).
The remainder lies in the right \(B\)-submodule of polynomials of degree less than \(d\), which is a submodule of the Noetherian module \(B^d\) and is finitely generated.
These two finite lists generate the original right ideal.
Iteration proves the right Noetherian assertion for the central polynomial ring; the left argument is identical, and quotients preserve both assertions.
This also supplies the commutative Hilbert-basis fact used for the Noetherian Zariski topology above.

A right Noetherian domain satisfies the right Ore condition by a short argument.
If nonzero principal right ideals \(aA\) and \(bA\) had zero intersection, then
\[
                   aA\oplus baA\oplus b^2aA\oplus\cdots
\]
would be a direct sum of nonzero right ideals.
Indeed, in any finite relation the term in \(aA\) lies also in \(bA\), so it is zero; cancel the nonzero \(b\) from the remaining relation and continue.
The finite partial sums would form an infinite strictly increasing chain of right ideals, contradicting right Noetherianity.
Thus every two nonzero principal right ideals have a nonzero common right multiple, which is the right Ore condition.
The mirror argument gives the left Ore condition.
Let \(Q(A)\) be the resulting division ring of fractions, with \(A\) embedded in it.
Every finite collection of elements of \(Q(A)\) has a common right denominator in \(A\): take common right multiples of the individual denominators successively.

## The generic matrix is invertible

Suppose \(L\) were singular in \(M_N(Q(A))\).
Linear algebra over that division ring would give a nonzero column \(w\in Q(A)^N\) satisfying \(Lw=0\).
Clear a common right denominator to obtain a nonzero column \(c\in A^N\) with
\[
                                  Lc=0.                    \tag{3}
\]
At least one component of \(c\) is a nonzero element of \(A\), so it evaluates nontrivially at all sufficiently late terms of the selected subsequence.
Evaluating (3) at such a term gives a nonzero right kernel column for \(L_n\in M_N(D)\), a contradiction.
Hence \(L\) is a unit in \(M_N(Q(A))\).

Use a common right denominator for its finitely many inverse entries to write
\[
                   L^{-1}=B(q^{-1}I_N),\qquad
                   B\in M_N(A),\quad 0\ne q\in A.
\]
Multiplying on the right by \(qI_N\) gives the polynomial identity
\[
                                LB=qI_N.                    \tag{4}
\]
There is no assertion that \(q\) is central in \(A\).
By the selected subsequence property, \(q(z_n)\ne0\) eventually.
Evaluating (4) and using the actual inverse of \(L_n\) gives
\[
            L_n^{-1}=B(z_n)(q(z_n)^{-1}I_N).                 \tag{5}
\]
This obtains an actual fraction chart on the selected subsequence, including sequences originally confined to an exceptional locus of a chart on the full parameter space.
The minimal variety is chosen from the sequence before the generic inverse is formed.

## Recovering the single limiting entry

Each of the finitely many elements \(B_{ij},q\in D\otimes C[V]\) uses finitely many coefficients from \(D\).
Let \(F_0\subset D\) be the complex span of the coefficients in \(B_{11}\), and let \(F_1\subset D\) be the complex span of those in \(q\).
They are fixed finite-dimensional spaces, independent of the selected index.
Equation (5) writes
\[
           (L_n^{-1})_{11}=a_n b_n^{-1},\qquad
           a_n=B_{11}(z_n)\in F_0,\quad
           0\ne b_n=q(z_n)\in F_1.                         \tag{6}
\]
The [scalar-fraction argument in C384](Yin_C_A0384_v1.md#a-finite-window-measure-closure-test-that-does-work) now gives \(y\in D\).
Its decisive step can be recalled directly: normalize the joint complex coefficient vector of \((a_n,b_n)\) to norm one and pass to a coefficient-convergent subsequence, say \((a,b)\ne(0,0)\).
The [FK86 topological-algebra interface](../audits/literature/FK86/Yin_U001.md#measure-topology-interface) passes \((L_n^{-1})_{11}b_n=a_n\) to \(yb=a\).
If \(b=0\), then \(a=0\), a contradiction; therefore \(b\ne0\) and \(y=ab^{-1}\in D\).
No convergence of any other inverse entry is used.

For fixed complex \(u,v\), the numerator in (6) is instead \(uB(z_n)v\).
The complex entries of \(v\) commute with \(q(z_n)^{-1}\), so (5) gives precisely
\[
                       uL_n^{-1}v=(uB(z_n)v)q(z_n)^{-1}.
\]
Its numerators again occupy one fixed finite-dimensional complex space in \(D\), and the same proof applies.

## Scope checks

The single-entry hypothesis is strictly weaker than convergence of the whole inverse.
For example,
\[
 L_n=\begin{pmatrix}1&1\\0&n^{-1}\end{pmatrix},\qquad
 L_n^{-1}=\begin{pmatrix}1&-n\\0&n\end{pmatrix}
\]
has convergent upper-left entry but divergent remaining nonzero entries, while its coefficient limit is singular.
The proof above includes this type of degeneration and does not infer a limit for the full inverse matrix.

The coordinate functions in \(B\) and \(q\) may be of high degree and their coefficients may be complicated elements of \(D_H\).
The argument supplies existence and rationality of the limit, without an effective size bound or a reconstruction algorithm from the original sequence.
It does not say that the limit has an \(N\)-by-\(N\) realization over the original \(F\).

The fixed finite-dimensional parameter space is essential to this conclusion's scope.
The entire division ring \(D_H\) is not measure closed: a nontrivial spectral projection of the cyclic Haar unitary \(a\) is a measure limit of trigonometric polynomials in \(a\), while it cannot belong to a division ring because it is a nontrivial idempotent.
Those polynomial supports grow and therefore do not constitute the fixed family considered here.

Finally, no formula has yet placed the singular conditional expectation or the kernel projection from [C384's mixed closure](Yin_C_A0384_v1.md#what-the-enlargement-does-and-does-not-recover) in a family covered by this statement.
The grouped free-factor conditional-expectation interface and its actual singular continuation still require separate work.
The original [A0003 contract](../tasks/Yin_T_A0003_v3.md#contract) and the intersection assertion remain open.


## Assessment history

### Decision fixed-pencil-limit-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-02T11:37 |
| status | open |
| reason | The finite-parameter Ore argument and its actual single-entry limit application await independent inspection; grouped conditional expectation and singular continuation remain separate unresolved bridges. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Every fixed finite matrix size and group-ring coefficient space, one selected inverse entry or fixed complex compression converging in measure, with no convergence assumption on the rest of the inverse. |
| argument | [Parameter subsequence](#the-selected-parameter-subsequence) | Minimal closed set containing infinitely many sequence indices, irreducibility, repeated points and eventual avoidance of each proper closed set. |
| argument | [Parameter domain and Ore fractions](#why-the-central-parameter-ring-is-a-domain-and-is-ore) | Actual complex-point evaluations, finite division-ring coefficient spans, quotient identification, both Noetherian arguments, ascending-chain Ore proof and common right denominators. |
| argument | [Generic invertibility](#the-generic-matrix-is-invertible) | Polynomial kernel contradiction, one common right denominator, noncentral multiplication order and eventual actual fraction evaluation on the selected variety. |
| argument | [Selected limit recovery](#recovering-the-single-limiting-entry) | Fixed finite-dimensional numerator and denominator spaces, scalar compactness and measure continuity, including fixed complex row and column compression. |
| argument | [Scope checks](#scope-checks) | Singular coefficient-limit example with divergent unselected entries, lack of complexity bound, failure of unrestricted measure closure and remaining original-Task gaps. |
| dependency | [Candidate scalar-fraction argument](Yin_C_A0384_v1.md#a-finite-window-measure-closure-test-that-does-work) | The independent finite-dimensional scalar-fraction assertion only, not the mixed-ring regularity theorem or its unproved intersection descent; this input still awaits independent review. |
| dependency | [Actual free-group division ring](../audits/literature/Lin93/Yin_U001.md#lin93-u001) | Division-ring property in the canonical affiliated realization for the specified free group. |
| dependency | [Measure topological algebra](../audits/literature/FK86/Yin_U001.md#fk86-u001) | Joint continuity of multiplication and linear operations for finite-tracial affiliated operators. |

### Decision reviewed-fixed-pencil-limit

| Field | Value |
| --- | --- |
| date | 2026-12-02T11:46 |
| status | proved |
| reason | Independent whole-chain inspection verifies every fixed finite size, all exceptional parameter loci and the actual single-entry or fixed-compression measure limit, without requiring convergence of the other inverse entries or proving the remaining descent. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Every fixed finite matrix size and group-ring coefficient space, one selected inverse entry or fixed complex compression converging in measure, with no convergence assumption on the rest of the inverse. |
| argument | [Parameter subsequence](#the-selected-parameter-subsequence) | Minimal closed set containing infinitely many sequence indices, irreducibility, repeated points and eventual avoidance of each proper closed set. |
| argument | [Parameter domain and Ore fractions](#why-the-central-parameter-ring-is-a-domain-and-is-ore) | Actual complex-point evaluations, finite division-ring coefficient spans, quotient identification, both Noetherian arguments, ascending-chain Ore proof and common right denominators. |
| argument | [Generic invertibility](#the-generic-matrix-is-invertible) | Polynomial kernel contradiction, one common right denominator, noncentral multiplication order and eventual actual fraction evaluation on the selected variety. |
| argument | [Selected limit recovery](#recovering-the-single-limiting-entry) | Fixed finite-dimensional numerator and denominator spaces, scalar compactness and measure continuity, including fixed complex row and column compression. |
| argument | [Scope checks](#scope-checks) | Singular coefficient-limit example with divergent unselected entries, lack of complexity bound, failure of unrestricted measure closure and remaining original-Task gaps. |
| dependency | [Scalar-fraction argument](Yin_C_A0384_v1.md#a-finite-window-measure-closure-test-that-does-work) | The independent finite-dimensional scalar-fraction assertion only, not the mixed-ring regularity theorem or its unproved intersection descent; its independent review is reused only at this exact scope. |
| dependency | [Actual free-group division ring](../audits/literature/Lin93/Yin_U001.md#lin93-u001) | Division-ring property in the canonical affiliated realization for the specified free group. |
| dependency | [Measure topological algebra](../audits/literature/FK86/Yin_U001.md#fk86-u001) | Joint continuity of multiplication and linear operations for finite-tracial affiliated operators. |
| review | [Independent whole finding](../audits/reviews/Yin_R_A0319_v1.md#whole-finding) | Entire statement, all five proof sections, actual source and scalar-fraction interfaces, singular controls and original Task limits. |

## Current assessment

[Selected decision](#decision-reviewed-fixed-pencil-limit)
