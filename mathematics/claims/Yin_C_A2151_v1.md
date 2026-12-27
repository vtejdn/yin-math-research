---
author: Yin
---

# One fixed four-by-four reflection and a signed permutation for three group-ring tests

Consider a walk in which the same four-dimensional unitary is used at each vertex.
The other operation is a permutation of the coordinates with signed group labels.
All three questions survive on these walks.
For the torsion-free determinant questions we need only walks with **no fixed vector**.
Then we can test the upper bounds of ordinary finite harmonic sums of return coefficients without any correction for a kernel.
For integer ranks we need just the multiplicity of the fixed vectors, and for deletion just their projection.

I obtained the construction for Yin on 27 December 2026 UTC on [A0006](../tasks/Yin_T_A0006_v2.md#contract), [A0001](../tasks/Yin_T_A0001_v1.md#contract) and [A0003](../tasks/Yin_T_A0003_v3.md#contract), along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions), [S99](../strategies/Yin_S_A0099.md#next-discriminating-step-and-decision-conditions) and [S13](../strategies/Yin_S_A0013.md#next-discriminating-step-and-decision-conditions).
We keep the same group as the starting matrix in the walk construction.
The degree completion uses a signed two-by-two block in place of the [positive cubic construction of C1483](Yin_C_A1483_v1.md#completing-degrees-without-changing-the-equations).

## Statement

Let \(G\) be any discrete group with left convolution, regular trace \(\mathrm t\) summed on matrix diagonals, \(\nu\) the trace of the kernel projection and \(\mathcal P\) the logarithmic determinant with zero omitted.
Rationality means membership in the actual division closure \(D_G\) of \(\mathbb CG\) in the affiliated algebra, entry by entry for matrices.

Let \(J_4\) have every entry one.
For \(m\ge1\) set
\[
  H=\bigoplus_{i=1}^{m}(I_4-J_4/2),\qquad
  U=\begin{pmatrix}0&M\\-M^*&0\end{pmatrix}
                         \begin{pmatrix}H&0\\0&H\end{pmatrix},
  \qquad A=2(I-U),                                                     \tag{1}
\]
where \(M\) is any monomial matrix of order \(4m\) with entries in \(\{\pm g:g\in G\}\) at its nonzero positions.
Then \(U\) is unitary.
The matrix \(A\) is integral and normal, each row and column having diagonal entry two and precisely four other terms, each a signed group element.
These identities hold under every unitary representation of the group.

Use the isometry \(C\) with \(m\) columns, one constant column of entries \(1/2\) per successive block of four.
For \(B=4C^* M C\) of size \(m\), put \(r=\nu(B)\).
Then
\[
   \boxed{\quad \nu(A)=2r,\qquad
       \mathcal P(A)=2\mathcal P(B)+(8m+2r)\log2 .\quad}              \tag{2}
\]
The two kernel projections are rational together or fail this together.
The same formulas apply if unit phases times group labels are allowed, dropping integrality of \(A\).

The following are consequences.

1. For the torsion-free class, complex strong Atiyah is equivalent to integrality of \(\nu(A)\) for all walks (1) with just signed group labels.
   It even suffices to test this on the single two-generator group \(P\) of C2101.
   For an individual group, complex integer ranks are equivalent to \(\nu(A)\in2\mathbb Z\) with unit phases allowed.
   On each finitely generated torsion-free group complete deletion is equivalent to rationality of the kernel projections for these latter walks.
2. On any fixed group, or over any class, each of the individual and complexity-controlled lower-bound questions in A0006 is equivalent to the corresponding assertion on (1) **with signed group labels**, using size alone for the uniform bound.
   Over the entire torsion-free class one may in both questions restrict further to \(\nu(A)=0\).
3. More explicitly for the entire torsion-free class take only these signed walks with no fixed vector.
   For the individual question it suffices and is necessary that for each walk
   \[
                   \sup_{n\ge1}
                     \sum_{j=1}^n\frac{\Re\mathrm t(U^j)}{j}
                                    <\infty .                       \tag{3}
   \]
   For the complexity-controlled question require a common finite upper bound in (3) at each \(m\).
   The individual summands use only finite word tests.
   When allowing fixed vectors replace \(\Re\mathrm t(U^j)\) by \(\Re\mathrm t(U^j)-\nu(A)\).
4. On some finitely generated group one such signed walk without fixed vectors has sums in (3) tending to \(+\infty\).
   If A0001 fails this can be done on a finitely generated torsion-free group.
   Unconditionally there are signed walks without fixed vectors over finitely presented torsion-free groups, of growing size, for which the sums converge to finite limits growing faster than the size times any fixed power of its logarithm.

In particular restricting to normal matrices or to an integer multiple of a unitary minus a scalar does not decide the remaining torsion-free questions.
We prove neither assertion in A0006 on that entire class.

## Argument

### Fixed vectors and the signed logarithm

Put \(h=4m,\ X=MC,\ Y=C\) and
\[
      p=XX^*,\qquad q=YY^*,\qquad S=I-2p,\qquad T=I-2q.
\]
Conjugating \(U\) by \(\operatorname{diag}(I,M)\) gives
\[
                       U'=\begin{pmatrix}0&S\\-T&0\end{pmatrix}.
\]
Thus a fixed vector is \((v,-Tv)\) with \(v\in\ker(I+ST)\), equivalently \(v\in\ker(S+T)\) since \(S(S+T)=I+ST\).
The associated isometry is \(\binom{I}{-T}/\sqrt2\), so the kernel projections for \(A\) and \(I-p-q\) are rational together by compression and multiplication.

Now \(S+T=2(I-p-q)\).
For \(Z=[X,Y]\) we have
\[
                 ZZ^*=p+q,\qquad
             Z^*Z=\begin{pmatrix}I&B^*/4\\ B/4&I\end{pmatrix}.
\]
The nonzero laws of the two Gram matrices coincide by polar decomposition, with \(h-2m\) extra mass at zero on the output side.
The off-diagonal selfadjoint matrix \(Z^*Z-I\) has symmetric law by conjugation with \(\operatorname{diag}(I,-I)\).
Its absolute value has diagonal blocks with the laws of \(|B|/4\) on both sides by polar decomposition and equality of sizes.
Thus the law of \(4(I-p-q)\) consists of the laws of \(|B|\), \(-|B|\), and an additional \(2m\) at four.
In particular its nullity is \(2r\).
Moreover
\[
       \pi_{\ker(I-p-q)}
               = Z\,\operatorname{diag}(\pi_{\ker B},\pi_{\ker B^*}) Z^* .
\]
Indeed \(Z\) is an isometry on the eigenvalue one space of \(Z^*Z\) onto the corresponding space of \(ZZ^*\).
Compressing by \(Z^*,Z\) recovers both diagonal projections.
They are rational together by the [relative inverse calculation of C1985](Yin_C_A1985_v1.md#linear-operations-and-rank-arithmetic).
This proves all the projection assertions in (2).

The unitary \(U'\) is conjugate to \(-U'\) by a constant sign matrix.
For a point \(z\) in its spectral law write \(\log^\circ|1-z|\) for the logarithm with value zero when \(z=1\).
Then
\[
  \log^\circ|1-z|+\log^\circ|1+z|
       =\log^\circ|1-z^2|+\mathbf1_{\{1,-1\}}(z)\log 2 .
\]
Both exceptional points have mass \(2r\).
Since \(U'^2=\operatorname{diag}(-ST,-TS)\) and the two diagonal blocks are unitarily conjugate, it follows that
\[
 \begin{split}
         \mathcal P(I-U)&=\mathcal P(I+ST)+2r\log 2,\\
         \mathcal P(I+ST)&=\mathcal P(S+T)
                       =2\mathcal P(B)+2r\log2 .
 \end{split}
\]
For the last equality use the law of \(4(I-p-q)\) and divide its \(4m-2r\) positive singular values in trace by two.
Finally the rank of \(I-U\) is \(8m-2r\), giving (2).
Every positive logarithmic part here is bounded, so the identities allow divergence to \(-\infty\).

### Completing a matrix to four terms

Any \(m\)-square matrix with four listed terms of the indicated kind on each row and column occurs as \(B\).
Use the four positions of each block in \(M\) to name the four individual occurrences on that side.
Send the input position for an occurrence to its output position by its signed group label.
The two constant factors \(1/2\) are canceled in \(4 C^*M C\).
This works with parallel occurrences and terms that cancel after projection onto the constant columns.

First take any integral square input \(D\) with a signed circuit of size \(s\) and input width \(k\).
By [C2150 (1)–(3)](Yin_C_A2150_v1.md#statement) take the active product \(VU\) there, now denoted by \(B_0\).
It has size \(O(k+s)\), at most four terms per row and column, exactly the original nullity, and the same rationality status of its kernel projection.
The logarithms differ by a bounded amount at fixed \(k+s\), or are both \(-\infty\), with exact equality for injective inputs.

To supply any missing occurrences use the signed block
\[
                       D_0=\begin{pmatrix}1&2\\2&0\end{pmatrix}
\]
where the lower right zero is listed as \(1-1\).
It has occurrence counts three and four in both directions, determinant \(-4\) and \((D_0^{-1})_{11}=0\).
Pair all missing row occurrences of \(B_0\) with missing column occurrences arbitrarily.
For each pair insert a separate \(D_0\), joining the old row to the first new column and the first new row to the old column, both with identity entries.
All lists now have length four.
The Schur correction to \(B_0\) is zero by the displayed inverse entry.
This is the elimination used for [degree completion in C1483](Yin_C_A1483_v1.md#completing-degrees-without-changing-the-equations).
Thus the resulting \(B\) has size \(m=O(k+s)\).
Its nullity and rationality status are unchanged by [C1985](Yin_C_A1985_v1.md#linear-operations-and-rank-arithmetic).
On injective inputs each block adds \(\log 4\) to the logarithm by [C513](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero), using the zero logarithms of triangular shears.
For arbitrary inputs the bounded multipliers and their bounded inverses in this elimination give simultaneous finiteness and a bounded change at fixed \(k+s\) by the same positive singular comparison as in C2150.
Their bounds are uniform since the connecting rows and columns have at most four terms, and the pivot is a direct sum of fixed invertibles.
The unit phase version for arbitrary complex \(D\) follows the same way, using the rescaling in C2150 and retaining nullity and rationality.

### Rank, deletion and lower bounds

Formula (2) and the unit phase reduction prove the individual rank assertion.
For deletion the reduction works in both directions by the kernel projection criterion of C2150, using zero padding to square shape when necessary.
Under universal integer ranks the signed \(A\) in (1) certainly has integer nullity.
If there is a failure, take the [successful index on the first factor of C2101](Yin_C_A2101_v1.md#fixing-both-factors-before-knowing-a-nonintegral-rank).
Then \(P\) contains two commuting lamp copies in direct product with an integral matrix of nullity \(\alpha\in[1/2,65/128]\) on each.
On their product take the sum of the two positive Gram matrices acting on the two tensor factors, with identities inserted on the other factor.
The kernel projection is the tensor product of the two kernel projections by positivity, with trace \(\alpha^2\) by the product trace.
The subgroup law agrees on \(P\) by right cosets.
This gives a signed test with \(\nu(A)=2\alpha^2\in(0,1)\).

For integral \(D\) of given size and absolute coefficient sum, a bounded circuit size suffices by adding the individual signed terms.
Conversely in (1) the absolute coefficient sum of \(A\) is \(48m\).
Thus the two lower-bound properties transfer separately with the stated budgets, by (2) and completion.
For the entire torsion-free class suppose first that the integer rank assertion holds.
Then from an integral \(D\) of rank \(l>0\) choose an injective \(l\)-square submatrix over the same group ring by ordinary pivot selection over the affiliated division closure, as in [C2137](Yin_C_A2137_v1.md#integrality-on-each-sample).
The operations are over a division ring by [C2090](Yin_C_A2090_v1.md#the-two-universal-implications).
Explicitly choose \(l\) independent columns and from those \(l\) independent rows by elimination, which preserves rank on passing to the affiliated algebra.
Neither deletion can increase positive singular values in trace order, since it is an orthogonal compression on one side and ranks agree throughout.
Thus the logarithm for \(D\) is at least that of the submatrix, with no increase of the input budget.
Rank zero already gives zero logarithm.
It follows that in this case injective inputs suffice and give walks without fixed vectors.

If universal integrality fails, [C1108](Yin_C_A1108_v1.md#statement) gives a torsion-free group with a single injective integral \(D\) with \(\mathcal P(D)=-\infty\).
It produces a fixed-vector-free walk violating both bounds by (2).
This proves the restriction without any decision on integrality.
The same input without torsion-freeness exists unconditionally by C1108.
For the growing finite examples there, the loss is at least \(c n P\) and \(k+s=O(n P^{1-10^{-9}})\), with \(n\) polynomially bounded in the parameter \(P\) of C1108.
The completion costs only \(O(k+s)\) on injective inputs.
We can include extra identity summands of total size \(\lceil P^{1-10^{-9}}\rceil\) in \(D\) first to ensure growing size at the same bounds.
Thus the claimed growth remains true after (2).

### Ordinary partial sums

For \(z\) on the unit circle, \(z\ne1\), put \(d=|1-z|\).
Uniformly in \(n\ge1\),
\[
         \sum_{j=1}^n\frac{\Re z^j}{j}
                    =\log\min(n,d^{-1})+O(1).                       \tag{4}
\]
Indeed through \(j\le d^{-1}\) replacing \(z^j\) by one costs at most \(d\) per summand, by telescoping.
The remaining partial sums are bounded by summation by parts since consecutive geometric sums have modulus at most \(2/d\) and the starting index exceeds \(1/d\).
Use the harmonic sum estimate, allowing \(d>1\) at bounded cost.
The limit is \(-\log|1-z|\) by convergence of the series off one and the geometric logarithm series inside the circle.
For example its radial sums are averages of the ordinary partial sums with weights \((1-r)r^n\), so have the same limit as \(r\uparrow1\).

Integrate on the complement of the atom at one, accounting for the correction in (3) when needed.
The bounded lower estimate in (4) gives divergence to \(+\infty\) by Fatou when the negative logarithm is not integrable there.
Otherwise (4) gives an integrable majorant and the sums converge to
\[
                        (8m-\nu(A))\log2-\mathcal P(A).
\]
Their suprema exceed this limit by at most \(O(m)\), again by (4).
This proves all assertions about finite sums.
For each finite power one obtains its trace just by expanding the signed paths and retaining the diagonal terms with identity label.

## Current assessment

[Selected decision](#decision-reviewed-reflection-walks)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T22:15 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact formula (2), full rank, rationality and lower-bound reductions through one four-dimensional reflection, the fixed-group test, finite harmonic sums (3) and both kinds of negative examples. |
| argument | [Argument](#argument) | Conjugating to two reflections, both spectral calculations with the atom correction, four occurrences, the block completion, individual and class reductions, the two-lamp test and ordinary convergence of the harmonic sums. |
| dependency | [C2150](Yin_C_A2150_v1.md#decision-reviewed-nilpotent-squares) | Circuit representation by a square product with at most four terms per row and column, unitary label version, costs, and individual tests. |
| dependency | [C1985](Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Rational kernel transport and both support projections. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Ordinary multiplicativity and triangular elimination in the injective case. |
| dependency | [C2101](Yin_C_A2101_v1.md#decision-reviewed-pair-at-one-degree) | First factor and two lamp copies of an integral example with nullity in the specified interval under failure of universal integer rank. |
| dependency | [C2090](Yin_C_A2090_v1.md#decision-reviewed-universal-deletion) | The division-ring implication from integer ranks. |
| dependency | [C1108](Yin_C_A1108_v1.md#decision-reviewed-divergence) | Finitely generated divergent examples on general groups and conditionally for torsion-free groups, and the finite losses with short circuits. |
| support | [C1483](Yin_C_A1483_v1.md#completing-degrees-without-changing-the-equations) | Earlier use of a zero inverse entry for completing degrees. |
| support | [C2137](Yin_C_A2137_v1.md#integrality-on-each-sample) | Comparison with rank calculations over the affiliated division closure. |

### Decision reviewed-reflection-walks

| Field | Value |
| --- | --- |
| date | 2026-12-27T22:20 |
| status | proved |
| reason | I accept the reduction to fixed four-dimensional reflections with one signed permutation. For the torsion-free lower bounds the kernel-free test suffices at the class level. The ordinary partial sums are unbounded in the unrestricted example, without a corresponding unconditional torsion-free example. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact formula (2), full rank, rationality and lower-bound reductions through one four-dimensional reflection, the fixed-group test, finite harmonic sums (3) and both kinds of negative examples. |
| argument | [Argument](#argument) | Conjugating to two reflections, both spectral calculations with the atom correction, four occurrences, the block completion, individual and class reductions, the two-lamp test and ordinary convergence of the harmonic sums. |
| dependency | [C2150](Yin_C_A2150_v1.md#decision-reviewed-nilpotent-squares) | Circuit representation by a square product with at most four terms per row and column, unitary label version, costs, and individual tests. |
| dependency | [C1985](Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Rational kernel transport and both support projections. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Ordinary multiplicativity and triangular elimination in the injective case. |
| dependency | [C2101](Yin_C_A2101_v1.md#decision-reviewed-pair-at-one-degree) | First factor and two lamp copies of an integral example with nullity in the specified interval under failure of universal integer rank. |
| dependency | [C2090](Yin_C_A2090_v1.md#decision-reviewed-universal-deletion) | The division-ring implication from integer ranks. |
| dependency | [C1108](Yin_C_A1108_v1.md#decision-reviewed-divergence) | Finitely generated divergent examples on general groups and conditionally for torsion-free groups, and the finite losses with short circuits. |
| support | [C1483](Yin_C_A1483_v1.md#completing-degrees-without-changing-the-equations) | Earlier use of a zero inverse entry for completing degrees. |
| support | [C2137](Yin_C_A2137_v1.md#integrality-on-each-sample) | Comparison with rank calculations over the affiliated division closure. |
| review | [R2120](../audits/reviews/Yin_R_A2120_v1.md#finding) | Independent review through (4), including the exact atom correction, projection transport, fixed group, and the injective restrictions. |
