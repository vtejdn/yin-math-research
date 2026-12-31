---
author: Yin
---

# DoS — Can a fixed kernel projection see the typical product of independent weights?

This is a bounded test for [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#route).
It gives an obstruction for two families of equations, including arbitrary displacements of the unweighted shift in the second family.
The obstruction is an explicit supply of integral columns of bounded coefficient sum spanning the kernel.
It applies even to the divergent scalar with torsion in [C1114](../claims/Yin_C_A1114_v1.md#statement).

## The two tests

Use left convolution, regular probability trace \(\tau\), summed matrix trace and rank given by the trace of the range projection.
Let \(x\in\mathbb ZG\) be injective with \(\|x\|_{\ell^1}\le M\).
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

Write \(\pi:=\pi_{\ker A}\).
One can compute a constant \(K\) depending only on the indicated bounds and \(M\) such that, for **every** integral row \(J\) of the appropriate length, even over an arbitrary discrete overgroup,
\[
           J\pi\ne0 \quad\Longrightarrow\quad
                    \tau(J\pi J^*)\ge K^{-2}.                        \tag{1}
\]
The bound does not depend on the coefficients, support or displacements of \(J\).
The same conclusion holds for projections given by fixed rational expressions in either list with rational scalar coefficients, adjoints and relative inverses, with \(K\) adjusted for the expression.

## Integral columns from a finite set of heights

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
Call the resulting matrix \(B\), and set \(B:=A\) in the second case.
Then
\[
        B=\sum_{s\in S} T^s B_s,\qquad B_s\in M_{m,n}(R),
\]
where \(0\in S\), \(S\subseteq\{0,\ldots,2d\}\) in the first case and \(S\subseteq\mathbb Z\) has bounded cardinality in the second.
There is a uniform \(L\ge1\) bounding the coefficient sum of each entry of each \(\sigma^j(B_s)\) for all integers \(j\).
Moving a lamp past a power of \(T\) only shifts indices, and each \(Y_i\) has coefficient sum at most \(M^2\).

For now allow any finite matrix \(B\) of this form with no bounds on \(S,L\), retaining \(s\ge0\) when \(T=W\).
For a nonempty finite set \(F\) of input heights, nonnegative when \(T=W\), write \(B_F\) for the actual matrix on these heights with outputs on \(F+S\), using representatives \(z^f\).
The [finite coset estimates of C134](../claims/Yin_C_A0134_v1.md#finite-coset-matrices), as in [C411 (8)](../claims/Yin_C_A0411_v1.md#finite-windows-in-an-amenable-action) for arbitrary groups, give
\[
  |F|\operatorname{rk}_\Gamma B\le \operatorname{rk}_H B_F\le |F+S|\operatorname{rk}_\Gamma B.       \tag{2}
\]
The upper bound compresses the global range projection to the output heights.
For the lower bound compress the global kernel projection to the input heights and subtract from \(n|F|\).

Let \(D_f:=z^{-f}T^f\in\mathbb ZH\), an affiliated unit by injectivity.
The finite matrix \(C_F\) has entries in the commutative ring \(R\) and satisfies
\[
 (C_F)_{g,f}:=\sigma^{-f}(B_{g-f}),\qquad
 B_F\operatorname{diag}_{f\in F}(D_f)
     =\operatorname{diag}_{g\in F+S}(D_g)C_F,                         \tag{3}
\]
with missing coefficients zero and diagonal factors repeated on the matrix coordinates.
This follows by applying \(B\) to \(T^f\) times a column over \(H\).
In particular both finite matrices have the same rank.

Choose a largest nonzero minor of \(C_F\), of order \(r\), using the empty minor for \(r=0\).
Over the fraction field of \(R\), solve on those pivot columns for each remaining coordinate vector and multiply by the pivot determinant.
The resulting kernel columns \(c\) have entries equal up to sign to minors of order \(r\) or zero.
They span the affiliated kernel since the pivot is invertible there, all larger minors vanish and the common determinant is an affiliated unit.
By (3) the corresponding columns \(\operatorname{diag}(D_f)c\) span the affiliated kernel of \(B_F\).
Passing to Hilbert spaces, their closed joint range is exactly that kernel, since the image module of a bounded matrix over the affiliated ring is the module of its range projection.

Lift each \(c=(c_f)_{f\in F}\) to \(v:=\sum_{f\in F}T^f c_f\), so \(Bv=0\).
Let \(V_F\) consist of all these integral columns.
Its closed range contains the finite kernel on heights \(F\), by restricting its inputs to \(H\).
The same compression bound on the input heights as in (2) gives
\[
  0\le \dim_\Gamma\ker B-\operatorname{rk}_\Gamma V_F
       \le \frac{|F+S|-|F|}{|F|}\operatorname{rk}_\Gamma B .         \tag{4}
\]

### Why less than one unit of loss suffices

Every nonzero scalar of the form \(\sum_s T^s b_s\) above is injective.
On any finite interval \(F\), the least occupied input height and the least nonzero coefficient give a nonzero output at their sum, by injectivity of \(T^s b_s\).
Thus the finite matrix has rank \(|F|\), and the upper bound in (2) on arbitrarily long intervals gives global rank one.

Next append any row \(D\) of this form to \(B\).
The rank increment is the dimension of the closed image of \(D\) on \(\ker B\), by subtracting the two nullities.
If it is positive, take a long enough interval in (4) that the loss is less than this increment.
Some lifted column then satisfies \(Dv\ne0\), since otherwise the range of \(V_F\) would lie in the smaller kernel.
The allowed sums are closed under products by \(Tb=\sigma(b)T\), so the scalar \(Dv\) has dense range by the preceding paragraph and polar decomposition.
The increment is therefore one.
Starting with no rows proves integer rank for every such matrix, including \(V_F\).

It now suffices to choose \(F\) with \(n(|F+S|-|F|)<|F|\).
The loss in (4) is an integer less than one, hence zero.
For \(T=W\) use the interval starting at zero of length \(2dn+1\).
For \(T=z\) put \(F_j:=jS\) with \(F_0:=\{0\}\).
If the inequality fails for every \(j<q\), then
\[
         (1+1/n)^q\le |F_q|\le(q+1)^{|S|},
\]
by counting the multiplicities of summands.
Take \(q\) large enough to contradict this and use a successful \(F_j\).
Thus \(|F|\le(q+1)^{|S|}\) regardless of the displacement lengths.

With \(N\) any uniform integer upper bound for \(n|F|\), one may take
\[
 K:=N\,N!\,L^N
 \begin{cases}
 M^{2dn}, &T=W,\\
 1, &T=z .
 \end{cases}
\]
Indeed each minor has coefficient sum at most \(r!L^r\) by determinant expansion, and lifting costs at most the displayed power of \(M\) per entry.
Overgroups preserve the spanning assertion by right coset decomposition.
If \(J\pi\ne0\), some \(v\) has \(Jv\ne0\).
Since \(vv^*\le K^2\pi\), integrality gives
\[
          1\le\|Jv\|_2^2=\tau(Jvv^*J^*)\le K^2\tau(J\pi J^*),
\]
where the norm is the coefficient \(\ell^2\)-norm.

For a fixed rational projection use the [graph equations of C158 v2](../claims/Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems) and clear the fixed scalar denominators.
In particular \(y=a^\dagger u\) is encoded by \(y=a^*w\) and \(a^*(ay-u)=0\) on affiliated columns.
The closure of the image of the Hilbert kernel under selection of the output coordinates is the range of the projection.
Selecting those coordinates in the integral spanning columns preserves the coefficient bound and gives (1) again.

## Consequence and reopening condition

The [general coordinate tests of C1604](../claims/Yin_C_A1604_v1.md#all-coordinates-and-all-actions) relate the uniform trace gap to integer ranks and marked rank continuity.
Here the restricted defining equations give (1) directly, even with unrestricted integral output rows.
The estimate concerns the trace of the positive operator and gives no bound on its negative logarithmic integral, the separate type of test in [C1702 (3)](../claims/Yin_C_A1702_v1.md#statement).

The [one-sided fraction obstruction of C2029](../claims/Yin_C_A2029_v1.md#a-left-or-right-fraction-along-a-subsequence) tests representation of large powers.
Here even indirect detection by a scalar trace of a projection in either list fails, allowing intermediate inverses.
The [reviewed example of C1114](../audits/reviews/Yin_R_A1068_v1.md#finding) has diffuse \(x^*x\) and divergent logarithm, so concentration really occurs while (1) holds.
The example uses torsion.
Neither torsion-free assertion follows, and no reduction of arbitrary matrices to scalar weights is assumed.

Reopen this construction only with a way past the commuting coefficients in (3) or the uniform finite set in (4).
For instance, using raw noncommuting lamp letters inside the defining equations could invalidate the cofactor step.
Adding them only in \(J\), or moving a bounded number of unweighted shifts arbitrarily far in the second list, cannot do so.
