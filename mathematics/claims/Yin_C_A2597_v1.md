---
author: Yin
---

# One rational matrix testing all filtered approximations of a fixed mean

On 30 December 2026 UTC I continued [A0006 v2](../tasks/Yin_T_A0006_v2.md) at the passage from a conditional mean to an integral example in [S49](../strategies/Yin_S_A0049.md#route).
In the measured examples cancellation can give the mean an infinite negative logarithmic integral.
To use the mean of a positive operator one must keep this loss even after taking the absolute value before averaging.
Here one rational matrix on the original group detects whether any filtered approximation in the specified class can do that.

## Statement

### Absolute values and the original questions

Use left convolution, group von Neumann algebras \(M_G\), affiliated algebras with closed operations, entrywise subgroup expectations \(E_G\), and the regular trace \(\mathrm t\) summed over matrix diagonals.
Use \(J=J_\infty\) of [C2591](Yin_C_A2591_v1.md#statement), the integral of the negative part of the logarithm on strictly positive singular values.
Thus \(\mathcal P\) for a bounded operator is finite exactly when \(J\) is finite.
A rational formula uses group marks, fixed rational numbers, blocks, arithmetic, adjoints and actual affiliated inverses.

Over all torsion-free discrete groups \(L\) and subgroups \(G\le L\), consider
\[
                            J(E_G|Y|)                                  \tag{1}
\]
for bounded rectangular rational matrices \(Y\) over \(L\).
The assertion that (1) is always finite is equivalent to individual finiteness in A0006 on torsion-free groups.
The assertion of a uniform upper bound for (1) at each fixed formula, varying the groups, subgroups and marks, is equivalent to the original uniform lower bound on that class.
In either assertion it suffices to test positive semidefinite \(Y\).
No bound on the operator norms or assumption on the kernels is included.

### A fixed target

Fix a countable locally indicable group \(\Delta\) in a countable discrete group \(G_0\), elements \(p_1,\ldots,p_n\in G_0\), \(n\ge1\), and a bounded \(l\)-by-\(nk\) matrix \(W=[W_j]_j\) over \(M_\Delta\).
Local indicability means that every nontrivial finitely generated subgroup maps onto the integers.
Write
\[
       F=(p_j I_k)_{j=1}^n\ \text{stacked vertically},\qquad
                   A=WF=\sum_j W_j p_j .
\]
Assume that \(A\) is injective.
Allow repetitions of cosets and labels.
Let \(\mathcal D_\Delta\) be the division closure of \(\mathbb Q\Delta\) in the affiliated algebra as in [C2592](Yin_C_A2592_v1.md#statement).
Let \(e_0\) be the orthogonal projection over \(\mathcal D_\Delta\) with image on rational columns
\[
           \{x\in\mathcal D_\Delta^{nk}:Wx=0\}.
\]
It exists even though \(W\) need not be rational.
Form the bounded rational matrix
\[
                             B=(I-e_0)F .                              \tag{2}
\]
It is injective since \(WB=A\).
It depends on the specified presentation of the target.

Take countable groups \(L\) with \(G_0\le G\le L\) and \(\Delta\le K\le L\), where \(K\) is locally indicable, and set \(H=K\cap G\).
There is no other condition on the intersection.
Use observations
\[
                      Y=\sum_{i=1}^{m} R_i q_i                         \tag{3}
\]
with \(m\ge1\), arbitrary \(q_i\in L\), and bounded matrices \(R_i\) of a common size with \(k\) columns, from fixed rational formulas over \(K\).
Their marks can vary with no word length bound.
One may also use relative inverses in the formulas over \(K\).
These are the affiliated inverses between the initial and final spaces, extended by zero on the range complement.
In particular arbitrary integral matrices of fixed cost over the ambient group are allowed in (3).

For a bounded filter \(B_0\) over \(M_K\) with \(l\) output rows, take the error
\[
                           D=E_G(B_0Y)-A .
\]
For each fixed list of formulas there are \(\epsilon>0,\ C<\infty\) depending only on the list and the fixed target data, such that
\[
 \mathrm t\mathbf1_{(\epsilon,\infty)}(|D|)\le\epsilon
 \quad\Longrightarrow\quad
      \ker E_G|Y|=0,\qquad J(E_G|Y|)\le2J(B)+C .                      \tag{4}
\]
In fact the estimates still hold with \(D=E_G(B_0Y)-C_0 A\), for bounded \(C_0\) over \(M_H\) with \(l\) columns and the same output size as the filter, provided
\[
             \mathrm t\mathbf1_{[0,\nu)}(|C_0|)\le\epsilon
\]
for fixed \(\nu>0\), allowing \(\epsilon,C\) to depend also on \(\nu\).
For this version the output size of the filter may vary.
The operator norms of \(C_0,B_0,Y\) and the bounded formula entries need no uniform upper bounds.

The criterion is exact for filtered observations.
If \(J(B)<\infty\), (4) gives the bound even for approximation in measure at each fixed list.
If \(J(B)=\infty\), take \(L=G=G_0,\ K=\Delta,\ Y=B,\ B_0=W\).
This gives zero error and infinite cost in (1).
An injective integral positive matrix with infinite cost then already exists over \(G_0\).
If \(G_0\) is torsion-free this would settle both remaining questions negatively.

Suppose \(A\) is positive, \(J(A)=\infty\) and \(J(B)<\infty\).
Then no positive \(Y\) in (3) at any fixed list can have \(E_G Y\) tending to \(A\) in measure.
For arbitrary observations meeting (4), every nonzero projection \(P\) over \(M_G\) in the input space, with \(\beta=\mathrm t(P)\), satisfies
\[
             \mathrm t(P E_G|Y|)\ge\beta
                    \exp\big(-(2J(B)+C)/\beta\big).                    \tag{5}
\]
The bound does not require \(P\) to commute with the mean.

## Argument

### Passing an infinite loss to integral matrices

For (1) put \(Q=(I+YY^*)^{-1}Y\).
It is a bounded rational formula, with
\[
               Q^*Q\le |Y|,\qquad \ker Q=\ker Y
\]
by \(x^2/(1+x^2)^2\le x\) for \(x\ge0\).
The two expectations \(E_G(Q^*Q)\) and \(E_G|Y|\) have the same kernel.
Indeed a projection over \(G\) is killed by either expectation exactly when its range lies in \(\ker Y\), by trace faithfulness.
Spectral comparison on the common support gives
\[
                         J(E_G|Y|)\le J(E_G(Q^*Q)).
\]
For a positive \(Y\) one could also take \(Q=Y(I+Y)^{-1}\) and use \(Q^*Q\le Y/4\).

Take the amalgam of \(k+1\) copies of \(L\) over \(G\), where \(k\) is the number of input columns.
It is torsion-free, since finite order elements in an amalgam are conjugate into a vertex group by normal form.
Under either of the original assertions in question, integer ranks hold on that amalgam by the torsion-free implication of [C1114](Yin_C_A1114_v1.md#statement).
Now [C2591 (4)](Yin_C_A2591_v1.md#passing-to-one-integral-matrix) bounds the right side by the cost of one integral Gram matrix there plus a constant.
Its size, coefficient sum and the constant are bounded in terms of the formula.
The integral of its positive logarithm is bounded by the size times the logarithm of the larger of one and the coefficient sum.
Thus either original assertion implies its counterpart for (1).
Conversely take \(L=G\) and \(Y=T^*T\) for a square integral input \(T\), so \(J(Y)=2J(T)\).
At bounded size and coefficient sum there are only finitely many formula patterns with varying group labels.
This proves both equivalences.

### A uniform test for rational columns

Construct \(e_0\) as in the [basis formula of C2592](Yin_C_A2592_v1.md#rational-columns).
For a basis matrix \(X\) of the stated right vector space take \(X(X^*X)^{-1}X^*\), or zero in dimension zero.
The full column matrix \(X\) has a left inverse and \(X^*X\) is invertible over the division ring.
This gives a bounded orthogonal projection with \(We_0=0\).
All its entries have rational formulas on the fixed subgroup, using actual affiliated inverses.

We need the following consequence of [C2592](Yin_C_A2592_v1.md#the-subspace-where-the-values-are-rational).
For any sequence of bounded matrices \(V\) of fixed sizes over locally indicable overgroups \(H\) of \(\Delta\), with a common norm bound and from a fixed finite list of regular expressions, we have
\[
        \|WV\|_2\longrightarrow0
            \quad\Longrightarrow\quad (I-e_0)V=0
                         \quad\text{eventually}.                      \tag{6}
\]
Here \(\|U\|_2^2=\mathrm t(U^*U)\), and a regular expression allows relative inverses.
If this fails, take a sequence of violations with one formula.
Mark all its labels and all elements of \(\Delta\).
We can restrict to the generated subgroups, since right cosets preserve the trace law and all inverses.
Take a marked limit along a subsequence by diagonal selection of word equalities.
It remains locally indicable and retains the embedded \(\Delta\) as in C2592.
For an explicit justification of the norm issue, replace \(V\) if necessary by \(V'=V(I+V^*V)^{-1}\).
This is a contraction at every marking, \(\|WV'\|_2\le\|WV\|_2\), and \((I-e_0)V'\) has the same rank as \((I-e_0)V\).
That rank is an integer at least one, since a nonzero entry over the division ring is injective.
By rank convergence and convergence of joint moments with \(W\) in [C2592](Yin_C_A2592_v1.md#uniform-approximation-and-limits), the limit satisfies
\[
                  WV'=0,\qquad (I-e_0)V'\ne0.
\]
But multiplication
\(U_\Delta\otimes_{\mathcal D_\Delta}\mathcal D_H\to U_H\)
is injective by C2592 (3), writing \(U\) with subgroup subscripts for affiliated algebras and taking \(H\) here to be the limit.
Expand each column of \(V'\) on the right in a left basis of its finite entry span over \(\mathcal D_\Delta\).
The coefficient columns over the smaller ring are all killed by \(W\), by this injection.
Hence \(e_0V'=V'\), a contradiction.

### Recovering a row in measure

We use convergence to zero in measure for varying rectangular matrices to mean that the traces of the singular projections above every fixed positive threshold tend to zero.
Uniformly bounded left and right multipliers preserve this property, by comparing spectral subspaces and taking adjoints.
A term of rank tending to zero can be added without affecting convergence, by intersecting the small singular space with its kernel.
For bounded input dimension and a uniform norm bound this convergence implies convergence in the trace square norm by splitting at a small threshold.

Here is a useful extraction with no common norm bound.
For fixed \(a\), take distinct right cosets \(H v_i\) in \(G\), a row \(D'=[D_i]_i\) of bounded matrices over \(M_H\) and
\[
                             E=\sum_{i=1}^{a}D_i v_i .
\]
The individual width is \(k\) and the height may vary.
If \(E\to0\) in measure then \(D'\to0\) in measure.
Indeed \(L'=(I+D'D'^*)^{-1/2}\) is a contraction over \(H\), and \(\|L'D'\|\le1\).
Thus \(L'E\to0\) in measure with \(\|L'E\|\le\sqrt a\), by stacking the \(v_iI_k\).
Orthogonality on the cosets yields
\[
 \mathrm t\left(D'D'^*(I+D'D'^*)^{-1}\right)
              =\|L'D'\|_2^2=\|L'E\|_2^2\longrightarrow0 .
\]
Since \(x^2/(1+x^2)\) has positive infimum away from zero, this proves the extraction.
This step would not follow from continuity of arbitrary subgroup expectations in measure.

### Collecting the observations

Use one representative \(v_i\in G\) for each right \(K\)-coset meeting \(G\) among those of the \(q_i\) and \(p_j\), and write \(a\le m+n\) for their number.
They give distinct \(H v_i\).
Each \(p_j\) is \(h_j v_{i(j)}\) with \(h_j\in H\).
Let \(F'\) stack \(v_i I_k\), and let \(M\) have block \(h_j I_k\) at \((j,i(j))\) and all other blocks zero.
Then
\[
                   F=M F',\qquad \|M\|\le\sqrt n .
\]
Collect (3) on these cosets, including zero coefficients, and on the remaining ones outside \(KG\).
Write
\[
         Y=R F'+R_{\rm out}F_{\rm out},\quad
         \mathcal R=[R\ R_{\rm out}],\quad D_0=I+\mathcal R\mathcal R^*,
         \qquad Q=D_0^{-1}R .
\]
The stack \(F_{\rm out}\) uses one representative in \(L\) per remaining coset, and the total stack has height \(b\) in blocks, \(1\le b\le m+n\).
All collected coefficients still come from finitely many formula patterns over \(K\).
The changes of representatives use group elements of \(K\) as further marks.
By division ring elimination and the finite choices in [C2591](Yin_C_A2591_v1.md#returning-to-g), relative inverses over \(K\) may be expressed using actual inverses here.
In particular \(Q\) is bounded and rational over \(K\).
Put
\[
       U=s(E_H(Q^*Q)),\qquad \Pi=I-U ,
\]
where \(s\) denotes the positive support.
By faithfulness \(Q\Pi=0\), hence \(R\Pi=0\).
The projection \(\Pi\) has a bounded list of regular expressions over \(H\), by [C2591](Yin_C_A2591_v1.md#locally-indicable-auxiliary-groups).
The needed new marks may take arbitrary values in \(H\).

The decisive implication of the small error in (4) is
\[
                              (I-e_0)M\Pi=0 .                         \tag{7}
\]
To see this take a sequence of putative exceptions with both tolerances tending to zero.
The unweighted case uses \(C_0=I,\ \nu=1\).
Take a subsequence of fixed collecting pattern.
Then
\[
                D=(E_H(B_0R)-C_0 W M)F'
\]
by coset support.
The row in parentheses tends to zero in measure by extraction.
Its product with \(\Pi\) is \(-C_0WM\Pi\), by bimodularity.
Apply the inverse of \(C_0\) on the spectral range of \(|C_0|\) from \(\nu\) up, extended by zero on the orthogonal complement of its image.
This multiplier has norm at most \(1/\nu\).
It recovers \(WM\Pi\) up to sign and a term of rank tending to zero by the exceptional dimension assumption.
Hence \(WM\Pi\to0\) in measure, and in trace square norm by the bound \(\sqrt n\|W\|\).
Now (6) proves (7) for sufficiently small tolerance, as claimed.

### Controlling the absolute value

By (7),
\[
                  B=(I-e_0)M U F',\qquad B^*B\le n F'^*UF' .
\]
Thus \(UF'\) is injective with \(J(UF')\le J(B)+(k/2)\log n\), by spectral comparison.
The square root \(Z\) of \(E_G((QF')^*QF')\) is then injective and
\[
             J(Z)\le J(B)+(k/2)\log n+\tfrac12 J(E_H(Q^*Q))
\]
by C2591 (1).
The last cost is bounded in terms of the formulas alone by the locally indicable case there.

The cross terms between the two parts of \(D_0^{-1}Y\) disappear under \(E_G\).
Indeed \(v_i^{-1}Kq\) does not meet \(G\) if \(q\notin KG\) and \(v_i\in G\).
Since \(YY^*\le b\mathcal R\mathcal R^*\), order reversal under inversion gives
\[
 \begin{split}
      Z^2&\le E_G(Y^*D_0^{-2}Y)\le E_G(Y^*D_0^{-1}Y)\\
         &\le E_G\big(Y^*(I+YY^*/b)^{-1}Y\big)
           \le(\sqrt b/2)\,E_G|Y|.
 \end{split}
\]
The last step follows by polar decomposition and \(x^2/(1+x^2/b)\le\sqrt b\,x/2\) for \(x\ge0\).
It follows that \(E_G|Y|\) is injective and
\[
             J(E_G|Y|)\le2J(Z)+k\log\max(1,\sqrt b/2).
\]
This proves (4).

Conversely the entries of \(I-e_0\) have fixed rational expressions and \(WB=A\).
Thus the observation \(B\) itself has the required presentation and filter.
When \(J(B)=\infty\), use the rational linearization and graph comparison of [C2591](Yin_C_A2591_v1.md#returning-to-g) on \(G_0\).
With a positive integer clearing factor \(d\) it gives an integral Gram matrix \(B'\) with the same nullity and
\(J(B)\le k\log d+J(B')/2\).
This use needs only actual inverses in the formula, which remain actual on passing from \(\Delta\) to \(G_0\) by right cosets.
It gives the stated integral counterexample in that alternative.

### Consequences for small input spaces

Take \(J(B)<\infty\).
In the state \(\mathrm t(P\,\cdot\,)/\beta\) the spectral measure of \(E_G|Y|\) has no atom at zero and the integral of the negative part of the logarithm is at most \((2J(B)+C)/\beta\).
Jensen's inequality gives (5).
For a positive \(Y\) with \(E_G Y\) approaching a positive \(A\) in measure, (4) would apply eventually with the identity filter.
For clarity, convergence in measure here implies
\[
          J(A)\le \liminf J(E_G Y)
\]
when \(A\) and the approximants are injective.
For each fixed \(x>0\), the trace of the spectral range of \(A\) below \(x\) is bounded by the lower limit of those for \(E_G Y\) below \(x\).
Indeed restrict first to the range through \(x-\eta\) for \(0<\eta<x\) and intersect it with the singular space of the difference through \(\eta/2\).
Only a vanishing dimension is lost, and projection to the desired range for \(E_G Y\) is injective there by the norm bound.
Let \(\eta\downarrow0\).
The trace laws of the fixed operators do not change under inclusion.
Apply Fatou's lemma at \(x=e^{-s}\) and integrate over \(s>0\), using strict spectral endpoints which make no difference to the integrals.
This contradicts \(J(A)=\infty\).

The argument uses the [public discovery check](Yin_C_A2516_v1.md#scope-of-the-comparison), the stack and projection estimates in C2591 and the marked limits in C2592.
It grew from a delegated test of a positive mean for a square.
The equivalence for (1) does not assert a general bound, and the criterion at a fixed target still requires evaluating \(J(B)\).
It gives no estimate on arbitrary inputs over \(L\) from a bound on the mean over \(G\).

## Current assessment

[Selected decision](#decision-reviewed-fixed-target)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T19:35 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equivalence at the absolute value, the rational matrix for a fixed injective target, estimates (4) and (5), and the exact filtered alternative. |
| argument | [Argument](#argument) | Normalization without norm bounds, amalgam reduction, rational kernels and marked limits, recovery of coefficients in measure with possible coset mergers and outside terms, comparison and sharpness. |
| dependency | [C2591](Yin_C_A2591_v1.md#decision-reviewed-auxiliary-cost) | Finite copies, integral Gram comparison, rational projections and locally indicable expectation estimates. |
| dependency | [C2592](Yin_C_A2592_v1.md#decision-reviewed-formula-gap) | Rational columns over fixed subgroups, tensor injection and marked limits of regular formulas. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | A failure of complex rank integrality over the torsion-free class would already give individual divergence. |

### Decision reviewed-fixed-target

| Field | Value |
| --- | --- |
| date | 2026-12-30T19:39 |
| status | proved |
| reason | I accept the proof after the isolated check of the coefficient extraction and the rational matrix criterion. Cosets may merge or miss the original group, and the estimates need no uniform norm bounds. The equivalence for all torsion-free groups concerns existence of the bounds. No evaluation of the test matrix for arbitrary targets follows. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equivalence at the absolute value, the rational matrix for a fixed injective target, estimates (4) and (5), and the exact filtered alternative. |
| argument | [Argument](#argument) | Normalization without norm bounds, amalgam reduction, rational kernels and marked limits, recovery of coefficients in measure with possible coset mergers and outside terms, comparison and sharpness. |
| dependency | [C2591](Yin_C_A2591_v1.md#decision-reviewed-auxiliary-cost) | Finite copies, integral Gram comparison, rational projections and locally indicable expectation estimates. |
| dependency | [C2592](Yin_C_A2592_v1.md#decision-reviewed-formula-gap) | Rational columns over fixed subgroups, tensor injection and marked limits of regular formulas. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | A failure of complex rank integrality over the torsion-free class would already give individual divergence. |
| review | [R2576](../audits/reviews/Yin_R_A2576_v1.md#finding) | Full independent check including both directions, common kernels, varying groups and filter dimensions, and spectral convergence in measure. |
