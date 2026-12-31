---
author: Yin
---

# Bounded integral kernel columns for independent weights along a shift

In the [coordinate tests of C1604](Yin_C_A1604_v1.md#all-coordinates-and-all-actions) a sequence of positive traces tending to zero at bounded complexity would detect a failure of integrality or rank continuity.
Products of independent weights can convert rare small spectral values into typical small geometric means.
Here two families of fixed integral equations using those weights cannot make even an arbitrary integral output row have small nonzero trace.
There is also a comparison over **any** subgroup of any overgroup.

For A0006 v2 on S49, a delegated strategy researcher for Yin on 31 December 2026 UTC derived the integral columns, the trace estimate and the obstruction for independent products.
The main researcher added the subgroup comparison.

## Statement

### Two families of equations

Use left convolution, regular probability trace \(\tau\), summed matrix trace and rank given by the trace of the range projection.
Let \(x\in\mathbb ZG\) be injective for a discrete group \(G\), with \(\|x\|_{\ell^1}\le M\) for an integer \(M\ge1\).
In \(\Gamma:=H\rtimes\langle z\rangle\), where \(H:=\bigoplus_{i\in\mathbb Z}G_i\) and \(z\) shifts site \(i\) to \(i+1\), put \(W:=z x_0\).
The extension is torsion-free when \(G\) is, by projecting a finite-order element first to the shift group and then to the sites.
Since
\[
  W^l=z^l x_{1-l}\cdots x_0,\qquad
  |W^l|=|x_{1-l}|\cdots |x_0|,
\]
the logarithm of \(|W^l|^{1/l}\) has the law of the mean of \(l\) independent copies of \(\log|x|\).
Indeed different sites commute and the trace factors there.
If the means \(\mathcal P_G(x)\) tend to \(-\infty\), one can make these roots tend to zero in measure along a diagonal choice of \(l\), also for a single divergent input.
For each target depth \(a>0\), first choose an input with mean below \(-2a\), then truncate its logarithm from below at a finite level keeping mean below \(-2a\).
The truncated sample mean exceeds \(-a\) with probability at most its one-site variance divided by \(l a^2\).

Assume that \(x^*x\) has diffuse law or is scalar.
If \(G\) is torsion-free and satisfies complex strong Atiyah, an atom at \(c\) forces the kernel projection of \(x^*x-c\) to have trace one, hence \(x^*x=c\).
No further rank hypothesis or continuity hypothesis is used.

Consider a matrix \(A\) of integral polynomials of bounded size, degree, number of terms and coefficient height in either list below.
Site indices and displacements can vary without bound.

1. Use \(W,W^*\) and \(Y_i:=(x^*x)_i\) for \(i\le0\), \(Y_i:=(xx^*)_i\) for \(i\ge1\).
2. Use \(z^k\) for arbitrary \(k\in\mathbb Z\) and \(Y_i:=(x^*x)_i\) at all sites.
   This includes the weighted shift with the positive integral weight \(x^*x\), whose logarithmic integral is \(2\mathcal P_G(x)\).
   For positive \(x\) one may instead take \(Y_i:=x_i\).

Use positive matrix dimensions, and take \(\pi=\pi_{\ker A}\).
Alternatively take an orthogonal projection given by a fixed matrix expression in either list using rational scalars, arithmetic, adjoints and relative inverses in the affiliated ring.
Here the relative inverse is the Moore–Penrose inverse on the range with values on the initial support, zero on the orthogonal complement of the range.
Allow the displayed site indices and shift exponents to vary as above.

The integral polynomial matrices in either test have integer rank.
Moreover in both versions for \(\pi\) there is a matrix \(V\) over \(\mathbb Z\Gamma\) and a computable integer \(K\ge1\) depending only on \(M\) and the indicated complexity bounds or fixed expression, with
\[
             \pi=\pi_{\overline{\operatorname{ran} V}},\qquad
             \|V\|_{\ell^1}\le K .
\]
The coefficient sum counts all entries of the matrix.
The number of columns can be taken at most \(K\), using one zero column if necessary.

### Arbitrary output and subgroup

Let \(\Omega\ge\Gamma\) be any discrete group.
For every integral row \(J\) over \(\Omega\) of compatible size,
\[
            J\pi\ne0 \quad\Longrightarrow\quad
                    \tau(J\pi J^*)\ge K^{-2}.                             \tag{1}
\]
There is no bound required on the size of the coefficients or support of the row.

For any \(l\)-row integral \(J\) and any subgroup \(H'\le\Omega\) use the trace preserving subgroup expectation and set
\[
          B=E_{H'}(J\pi J^*),\qquad Q=E_{H'}(JVV^*J^*).
\]
Then \(Q\) is a positive integral square matrix on \(H'\) of order \(l\) with coefficient sum at most \(K^2\|J\|_{\ell^1}^2\).
Use \(b_D(u)=\mathrm t\mathbf1_{(0,u]}(D)\) and \(L_-(D)=\int_0^1 b_D(u)\,du/u\) on positive operators, with \(\mathrm t\) the summed trace.
One has equality of the supports and
\[
   b_B(u)\le b_Q(K^2u)\quad (u>0),\qquad
          L_-(B)\le L_-(Q)+2\operatorname{rk}(Q)\log K .                 \tag{2}
\]
In particular a lower bound for \(\mathcal P\) on integral matrices on \(H'\) at these parameters suffices, without one on \(\Omega\).
When \(H'\) is trivial the least positive eigenvalue of nonzero \(B\) is at least
\[
       K^{-2}\max(1,K\|J\|_{\ell^1})^{-2(l-1)} .
\]

## Argument

### Integral columns from finitely many heights

Put \(T:=W\) in the first case and \(T:=z\) in the second.
Conditions below marked by \(T=W\) and \(T=z\) refer to those respective choices.
The commutative ring \(R:=\mathbb Z[Y_i:i\in\mathbb Z]\subseteq\mathbb ZH\) admits the index shift \(\sigma\), with \(Tb=\sigma(b)T\) for \(b\in R\).
In the first case the transition at zero uses \(x(x^*x)=(xx^*)x\).
The \(Y_i\) have identical laws since the injective \(x\) has unitary polar part in the finite algebra.
In the diffuse case a nonzero polynomial in finitely many distinct \(Y_i\) is injective.
Indeed, conditioning on all but one variable leaves a nonzero polynomial almost surely by induction on the number of variables, and its finite root set has probability zero.
In the scalar case \(R=\mathbb Z\) by integrality.
Thus every nonzero element of \(R\) is an affiliated unit.

In the first case a word with at most \(d\) occurrences of \(W,W^*\) can be written \(T^s b\) with \(-d\le s\le d\), \(b\in R\), using \(W^*=T^{-1}Y_1\) in the affiliated algebra.
Multiplying \(A\) on the left by the diagonal matrix with entries \(T^d\) preserves the kernel by injectivity.
Call the resulting matrix \(A'\), and set \(A':=A\) in the second case.
Then
\[
        A'=\sum_{s\in S} T^s A'_s,\qquad A'_s\in M_{m,n}(R),
\]
where \(0\in S\), \(S\subseteq\{0,\ldots,2d\}\) in the first case and \(S\subseteq\mathbb Z\) has bounded cardinality in the second.
There is a uniform \(L\ge1\) bounding the coefficient sum of each entry of each \(\sigma^j(A'_s)\) for all integers \(j\).
Moving a lamp past a power of \(T\) only shifts indices, and each \(Y_i\) has coefficient sum at most \(M^2\).

For now allow any finite matrix \(A'\) of this form with no bounds on \(S,L\), retaining \(s\ge0\) when \(T=W\).
For a nonempty finite set \(F\) of input heights, nonnegative when \(T=W\), write \(A'_F\) for the actual matrix on these heights with outputs on \(F+S\), using representatives \(z^f\).
The compression argument of [C411 (8)](Yin_C_A0411_v1.md#finite-windows-in-an-amenable-action) gives
\[
  |F|\operatorname{rk}_\Gamma A'\le \operatorname{rk}_H A'_F\le |F+S|\operatorname{rk}_\Gamma A'.       \tag{3}
\]
The upper bound compresses the global range projection to the output heights.
For the lower bound compress the global kernel projection to the input heights and subtract from \(n|F|\).

Let \(D_f:=z^{-f}T^f\in\mathbb ZH\), an affiliated unit by injectivity.
The finite matrix \(C_F\) has entries in the commutative ring \(R\) and satisfies
\[
 (C_F)_{g,f}:=\sigma^{-f}(A'_{g-f}),\qquad
 A'_F\operatorname{diag}_{f\in F}(D_f)
     =\operatorname{diag}_{g\in F+S}(D_g)C_F,                         \tag{4}
\]
with missing coefficients zero and diagonal factors repeated on the matrix coordinates.
This follows by applying \(A'\) to \(T^f\) times a column over \(H\).
In particular both finite matrices have the same rank.

Choose a largest nonzero minor of \(C_F\), of order \(r\), using the empty minor for \(r=0\).
Over the fraction field of \(R\), solve on those pivot columns for each remaining coordinate vector and multiply by the pivot determinant.
The resulting kernel columns \(c\) have entries equal up to sign to minors of order \(r\) or zero.
They span the affiliated kernel since the pivot is invertible there, all larger minors vanish and the common determinant is an affiliated unit.
By (4) the corresponding columns \(\operatorname{diag}(D_f)c\) span the affiliated kernel of \(A'_F\).
Passing to Hilbert spaces, their closed joint range is exactly that kernel, since the image module of a bounded matrix over the affiliated ring is the module of its range projection.

Lift each \(c=(c_f)_{f\in F}\) to \(v:=\sum_{f\in F}T^f c_f\), so \(A'v=0\).
Let \(V_F\) consist of all these integral columns.
Its closed range contains the finite kernel on heights \(F\), by restricting its inputs to \(H\).
The same compression bound on the input heights as in (3) gives
\[
  0\le \dim_\Gamma\ker A'-\operatorname{rk}_\Gamma V_F
       \le \frac{|F+S|-|F|}{|F|}\operatorname{rk}_\Gamma A' .         \tag{5}
\]

### Why less than one unit of loss suffices

Every nonzero scalar of the form \(\sum_s T^s b_s\) above is injective.
On any finite interval \(F\), the least occupied input height and the least nonzero coefficient give a nonzero output at their sum, by injectivity of \(T^s b_s\).
Thus the finite matrix has rank \(|F|\), and the upper bound in (3) on arbitrarily long intervals gives global rank one.

Next append any row \(D\) of this form to \(A'\).
The rank increment is the dimension of the closed image of \(D\) on \(\ker A'\), by subtracting the two nullities.
If it is positive, take a long enough interval in (5) that the loss is less than this increment.
Some lifted column then satisfies \(Dv\ne0\), since otherwise the range of \(V_F\) would lie in the smaller kernel.
The allowed sums are closed under products by \(Tb=\sigma(b)T\), so the scalar \(Dv\) has dense range by the preceding paragraph and polar decomposition.
The increment is therefore one.
Starting with no rows proves integer rank for every such matrix, including \(V_F\).

It now suffices to choose \(F\) with \(n(|F+S|-|F|)<|F|\).
The loss in (5) is an integer less than one, hence zero.
For \(T=W\) use the interval starting at zero of length \(2dn+1\).
For \(T=z\) put \(F_j:=jS\) with \(F_0:=\{0\}\).
If the inequality fails for every \(j<q\), then
\[
         (1+1/n)^q\le |F_q|\le(q+1)^{|S|},
\]
by counting the multiplicities of summands.
Take \(q\) large enough to contradict this and use a successful \(F_j\).
Thus \(|F|\le(q+1)^{|S|}\) regardless of the displacement lengths.

With \(N\ge1\) any uniform integer upper bound for \(n|F|\), all columns together may use the bound
\[
  K:=N^2\,N!\,L^N
 \begin{cases}
 M^{2dn}, &T=W,\\
 1, &T=z .
 \end{cases}
\]
Take \(L\ge1\) integral.
Indeed each minor has coefficient sum at most \(r! L^r\) by determinant expansion.
Lifting costs at most the displayed power of \(M\) per input entry for \(T=W\), with cost one for \(T=z\).
There are at most \(N\) columns with at most \(N\) input entries each before combining the heights.

For a fixed rational projection use [the graph equations of C516](Yin_C_A0516_v1.md#a-single-graph-for-both-tails) and clear the fixed scalar denominators.
Addition, composition and adjoints use the corresponding equations with auxiliary variables.
For \(y=a^\dagger u\) use \(y=a^*w\) and \(a^*(ay-u)=0\) on affiliated columns, so \(y\) lies on the initial support and solves the normal equation.
The matrices of the full equations use only words of bounded complexity in the same list, since both lists are adjoint closed.
Apply the integral spanning result to their kernel and select the output coordinates of the resulting columns.
On affiliated columns their image is exactly the range module of the specified projection by the graph identity.
Thus their closed Hilbert range is the required space by polar decomposition, with the same bound on the coefficient sum.

### Trace, compression and logarithm

By right cosets the spanning assertion persists in \(\Omega\).
The estimate \(VV^*\le K^2\pi\) follows from \(\|V\|\le K\) and the range identity.
If \(J\) has one row with \(J\pi\ne0\), some column \(v\) has \(Jv\ne0\).
Thus
\[
            1\le\|Jv\|_2^2=\tau(Jvv^*J^*)\le K^2\tau(J\pi J^*)
\]
by integrality and Parseval.
This proves (1).

In general the expectation deletes terms outside \(H'\), proving the integral and coefficient assertions.
We have \(Q\le K^2 B\).
If \(F\) is the kernel projection of \(Q\), then by bimodularity and trace preservation
\[
       \mathrm t(FJVV^*J^*F)=\mathrm t(FQF)=0 .
\]
Consequently \(FJV=0\), so \(FJ\pi=0\) by density and \(FBF=0\).
Thus the two kernels agree.
The spectral space of \(B\) on \((0,u]\) lies on the common support and meets the strictly higher space of \(Q\) above \(K^2u\) trivially, by the form inequality.
Trace dimension gives the count comparison in (2).
Integrating it and bounding the count above one by \(\operatorname{rk} Q\) proves the logarithmic estimate.
For the signed logarithm, the positive part for \(Q\) costs at most \(2l\log\max(1,K\|J\|_{\ell^1})\) by the norm bound.
For trivial \(H'\) the product of the positive eigenvalues of \(Q\ne0\) is at least one, being the absolute value of a nonzero integer characteristic coefficient.
Bounding all factors except the smallest by the norm proves the last assertion by \(Q\le K^2B\) on the common support.

### Scope of the obstruction

For the scalar \(x\) of [C1114](Yin_C_A1114_v1.md#statement), \(x^*x\) has diffuse law and the logarithmic integral diverges.
Thus even when the geometric means can tend to zero in measure, (1) can hold for both lists at every fixed complexity.
That example uses torsion.
No reduction of arbitrary matrices over torsion-free groups to scalar weights is assumed.
The gap concerns the trace and by itself gives no negative logarithmic bound on the full operator.
The subgroup comparison retains the cost of the integral matrix on the subgroup.
Letters in the output alone cannot remove (1), while additional noncommuting letters in the defining equations can invalidate the minor calculation.

## Current assessment

[Selected decision](#decision-reviewed-integral-shift-columns)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T11:14 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two families of integral equations, regular expressions, spanning columns, arbitrary output rows and subgroup comparison. |
| argument | [Argument](#argument) | Finite sets of heights, commuting entries after a diagonal change, integral minors, integer rank and the spectral comparisons. |
| dependency | [C411](Yin_C_A0411_v1.md#decision-reviewed-amenable-actions) | Finite coset compression inequalities in the proof of (8). |
| dependency | [C516](Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Graph equations on affiliated columns, including relative inverses. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | A divergent scalar example with diffuse squared singular law. |
| support | [C1604](Yin_C_A1604_v1.md#decision-reviewed-two-coordinate-tests) | Context of the gap for scalar observations. |

### Decision reviewed-integral-shift-columns

| Field | Value |
| --- | --- |
| date | 2026-12-31T11:20 |
| status | proved |
| reason | The independent review confirms the spanning columns and the trace and subgroup estimates. I checked the separate torsion description in the construction of C1114. Its [unconditional shift construction](Yin_C_A1114_v1.md#one-group-and-all-scales) includes a direct factor with lamps of order two, and the [final embedding](Yin_C_A1114_v1.md#spectral-type-and-presentation) preserves these elements. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two families of integral equations, regular expressions, spanning columns, arbitrary output rows and subgroup comparison. |
| argument | [Argument](#argument) | Finite sets of heights, commuting entries after a diagonal change, integral minors, integer rank and the spectral comparisons. |
| dependency | [C411](Yin_C_A0411_v1.md#decision-reviewed-amenable-actions) | Finite coset compression inequalities in the proof of (8). |
| dependency | [C516](Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Graph equations on affiliated columns, including relative inverses. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | A divergent scalar example with diffuse squared singular law. |
| support | [C1604](Yin_C_A1604_v1.md#decision-reviewed-two-coordinate-tests) | Context of the gap for scalar observations. |
| review | [R2715](../audits/reviews/Yin_R_A2715_v1.md#finding) | Full estimates and their application to the diffuse spectral law. The main researcher checked the separate background statement about torsion. |
