---
author: Yin
---

# Small quadratic excess and the singular laws of an exchange

On 30 December 2026 UTC for Yin on [A0006](../tasks/Yin_T_A0006_v2.md#contract) I tested a change of metric on many copies in the exchange of [S42](../strategies/Yin_S_A0042.md#route).
The free comparison measures the price of this operation in the full matrix trace.
The normalized estimate below concerns weak limits, and the final reduction keeps the logarithm on the original group.

## Statement

Let \(X_i\in M_m(\mathbb C)\) be finitely many matrices, with \(i=1,\ldots,d\) and \(d,m\ge1\).
Write
\[
               Z=\sum_i X_i u_i
\]
for the pencil on distinct free generators, using the summed regular trace \(\mathrm t\).
For a matrix \(Y\) we write \(\|Y\|_2^2=\mathrm t(Y^*Y)\), using the ordinary Hilbert-Schmidt norm on scalar matrices.
Suppose
\[
       \mathrm t\big((|Z|-I)^2\big)\le b .
\]
Then there are unitary scalar matrices \(L,R\) and indices \(j_1,\ldots,j_m\) such that, writing \(Q_i\) for the diagonal projection on positions with \(j_l=i\),
\[
                \boxed{\quad\sum_i\|X_i-LQ_i R^*\|_2^2\le C b.\quad}   \tag{1}
\]
The constant is absolute.
Use left convolution of discrete groups throughout, with \(\mathcal P\) denoting the trace logarithm of positive singular values omitting the kernel.
In particular for **any** \(d\) distinct elements \(g_i\) of any group, if \(X=\sum_i X_i g_i\) and \(V=L\operatorname{diag}(g_{j_l})R^*\), then
\[
                         \|X-V\|_2^2\le C b .                         \tag{2}
\]
The same argument permits any orthonormal system of unitaries for the probability trace.
The free labels are used only in the hypothesis, and (1) makes one choice of \(L,R,Q_i\) work simultaneously in (2).

For scaled integral tuples (4) below also permits a kernel.
At sublinear excess, even allowing arbitrary scalar metrics in the specified class, the limiting singular laws on a fixed projection give precisely the closed convex hull obtained from single translations.
Equations (5)–(6) treat the kernel in the height inequality.
Requiring all the conjugation words at once is equivalent to the mixed identity condition below.
For injective substitutions, (7) keeps the actual logarithm up to a bounded multiple of the excess times the square root of the number of labels, on a matrix of analytic expressions of the indicated size.

## Argument

### Two scalar contractions

Extend the polar part of \(Z\) to a unitary \(U\).
A polar extension exists here in the finite algebra, as in C1065.
We have \(\|Z-U\|_2^2\le b\).
For the stacked column on vectors supported at the group identity with entries \(X_i\), the sum of squared singular excesses above one is at most \(b\).
Indeed the column, embedded in the full Hilbert space, differs from the isometry supplied by \(U\) at the root by squared Hilbert-Schmidt distance at most \(b\).
Test an orthonormal basis of right singular vectors of the column and use the reverse triangle inequality.
The same reasoning applies to the adjoint, hence to the block row of the \(X_i\).

First multiply all \(X_i\) on the right by a single contraction to clip the singular values of the stacked column at one.
This has squared cost at most \(b\) in the sum of Hilbert-Schmidt distances and cannot increase the row Gram matrix.
Then multiply them on the left by a single contraction to clip the new block row.
The sum of squared excesses for this row is still at most \(b\) by eigenvalue monotonicity.
The column remains contractive.
For the resulting matrices \(Y_i\), write \(H=\sum Y_i u_i,\ D=\sum Y_i^*Y_i\).
Thus
\[
    \sum_i\|Y_i-X_i\|_2^2\le4b,\qquad
    D\le I,\quad\sum_i Y_iY_i^*\le I,\qquad
    \|H-U\|_2\le3\sqrt b .
\]
Splitting the free generators according to cancellation of the first letter as in [C2540 (5)](Yin_C_A2540_v1.md#comparison-with-independent-free-letters) gives \(\|H\|\le2\).
Consequently \(\|H^* H-I\|_2\le3\|H-U\|_2\) by expanding about \(U\), likewise for the other Gram matrix.
By the distinct length-two words as in C2540 (5), with \(b'=81 b\),
\[
   \|D-I\|_2^2+\sum_{i\ne j}\|Y_i^*Y_j\|_2^2\le b',\qquad
                    \sum_{i\ne j}\|Y_iY_j^*\|_2^2\le b' .              \tag{3}
\]

### Rounding all the coefficients at once

Write the singular decompositions \(Y_i=\sum_a s_{ia} v_{ia}w_{ia}^*\) with \(0<s_{ia}\le1\).
The \(v\)'s at one label are orthonormal, as are the \(w\)'s at one label.
Put \(B_i=Y_i^*Y_i\), and let \(D_0\) be the sum of their restrictions to \(s_{ia}<1/2\), writing \(B_{i,0}\) for the corresponding separate restrictions.
By positivity \(D_0\le D\).
Set \(x=\operatorname{Tr}D_0\).
Then
\[
 \begin{split}
      \tfrac34 x
        &\le\sum_i\operatorname{Tr} B_{i,0}(I-B_i)\\
        &\le\operatorname{Tr} D_0(I-D)
             +\sum_{i\ne j}\operatorname{Tr} B_i B_j
        \le \sqrt{x b'}+b'.
 \end{split}
\]
Here \(\operatorname{Tr}B_i B_j=\|Y_iY_j^*\|_2^2\).
It follows that \(x=O(b')\), including \(b'=0\).

Retain the \(q\) pairs with \(s_{ia}\ge1/2\).
Write \(W,V_0\) for the matrices with columns \(w_{ia}\) and \(v_{ia}\) on this same list.
Then
\[
          \|W^*W-I_q\|_2^2,\quad \|V_0^* V_0-I_q\|_2^2\le16b'.
\]
For \(W\) this follows by expanding \(\|Y_iY_j^*\|_2^2\) into the squared pairings of the \(w\)'s times \(s_{ia}^2s_{jc}^2\), and for \(V_0\) by expanding \(\|Y_i^*Y_j\|_2^2\).
The range of \(D-D_0\) has dimension at most \(q\), and \(\|I-(D-D_0)\|_2\le\sqrt{b'}+\sqrt x\).
Thus \(m-q\le O(b')\).
Conversely \(q-m\le16b'\) by the kernel of \(W^*W\).
Also for the diagonal matrix \(S\) of the retained \(s_{ia}\),
\[
    \|I_m-W S^2 W^*\|_2^2=m-q+\|I_q-SW^*WS\|_2^2 .
\]
Taking its diagonal contribution on the right gives \(\sum_{\rm retained}(1-s_{ia})^2=O(b')\).

If \(q>m\) delete \(q-m\) pairs, and if \(q<m\) add \(m-q\) pairs of zero columns with arbitrary labels.
The resulting square matrices have Gram matrices at squared Hilbert-Schmidt distance \(O(b')\) from the identity.
Take unitary polar extensions \(R,L\) for these modified \(W,V_0\).
Their squared distances from the modified matrices are \(O(b')\), by \((s-1)^2\le(s^2-1)^2\).
Replacing both vectors in every retained pair by these unit columns now proves (1).
More explicitly, dropping the small and deleted terms costs at most \(x+(q-m)_+\) in squared norm summed over labels.
Replacing the retained singular values by one costs \(O(b')\) since the vectors at each label are orthonormal.
For each label the two padded matrices of its vectors are contractions, so changing one matrix and then the other costs at most the sum of their Hilbert-Schmidt distances.
Add these squared estimates over labels using the squared triangle inequality with a fixed number of steps.
This proves (1), and orthonormality gives (2).

### Scaled integral matrices

Return to integral \(m\)-square matrices \(A_i\) and put \(X_i=S A_i T\) with nonsingular complex scalar matrices \(S,T\) such that \(|\det S\det T|=1\).
If the coefficient tuple satisfies C2540 (1), we may take
\[
                        b=\delta=\sum_i\|X_i\|_2^2-m .
\]
This follows from C2540 (4).
It applies in particular if \(A=\sum_i A_i g_i\) is injective.
For example, if the logarithm of the ordinary capacity is \(o(m)\), the infimum identity in C2540 (2) permits \(\delta=o(m)\).

Here is a version allowing a kernel.
Use the same formula for \(\delta\) without a rank restriction.
For \(0\le h\le m\) write \(\sigma_h(S)\) for the integral of the largest \(h\) positive parts of logarithms of singular values, taking a fractional final place if needed.
Let \(h\) be the kernel trace of \(A\).
Then with no dimension assumption we can take
\[
                   b=\delta+2h+2\sigma_h(S)+2\sigma_h(T).              \tag{4}
\]
Indeed the free sum \(Z_0=\sum A_i u_i\) has kernel trace \(h_0\le h\) by [C397 (1)](Yin_C_A0397_v1.md#statement) and restriction to scalar subspaces for \(A\).
It has \(\mathcal P(Z_0)\ge0\) by C2540's free group argument.
The map \(Z=SZ_0T\) has the same rank.
To see the effect on the logarithm, triangularize \(S\) between the closed image of \(Z_0\) and the image of this space, using the orthogonal complements.
Its compression to the complementary spaces contributes at most \(\sigma_h(S)\) by the singular count comparison of C2423 (5).
Thus the restriction to the image contributes at least \(\log|\det S|-\sigma_h(S)\).
Apply the same reasoning to \(T^*\) and the image of \(Z_0^*S^*\), using the adjoint.
Here and below multiplicativity on the supports follows by identifying equal-dimensional source and target by the polar isometries, as in C675, and using [HS07](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms).
In this usage the restricted scalar changes have bounded inverses between their spaces.
The positive singular spectrum before these changes has finite logarithm by the sign, and bounded invertible changes preserve this finiteness by comparing singular counts in both directions.
We obtain
\[
                 \mathcal P(Z)\ge-\sigma_h(S)-\sigma_h(T).
\]
Using \(s-1\ge\log s\) on the positive spectrum and keeping the zero mass gives
\[
       \mathrm t\big((|Z|-I)^2\big)\le\delta+2h_0-2\mathcal P(Z).
\]
This proves (4).

### Compression by a fixed projection

Take a countable group \(G\).
For a projection \(W\in M_k(\mathcal N(G))\), \(k\ge1\), and a scalar unitary \(J\in M_k(\mathbb C)\), write
\[
               C_X=(I_m\otimes W)(J X)(I_m\otimes W)
                   \quad\text{on }\operatorname{im}(I_m\otimes W).
\]
Here \(X\) uses the \(m\) copy indices and the group, and \(J\) uses just the \(k\) fixed indices.
Write \(\mu_X\) for the singular measure in this corner, **including** zero, with the summed trace divided by \(m\).
Its mass is \(d(W)=\mathrm t(W)\).
For \(g\in G\) write \(\mu_g\) for the corresponding measure with just that translation on one copy.
All \(\mu_g\) have support in \([0,1]\).

For sequences of scaled integral matrices as above with distinct labels at each size and \(b=o(m)\), the set of possible weak limits of \(\mu_X\) is exactly the closed convex hull of \(\{\mu_g:g\in G\}\).
The assertion allows \(m\to\infty\), arbitrary numbers of terms and the choices of \(b\) above.
The limits can all be obtained with integral unitary diagonal matrices, taking \(S=T=I\).
In particular arbitrary scalar changes of coordinates at this cost cannot improve the infimum of the full logarithm of a **limiting law with no mass at zero** beyond that for limits from single translations.

To prove this, the unitary \(V\) in (2) satisfies \(\mu_V=m^{-1}\sum_l\mu_{g_{j_l}}\), since both scalar changes there commute with \(I_m\otimes W\) and \(J\).
The trace of \(|C_X-C_V|^2\) divided by \(m\) is \(O(k b/m)\).
At every fixed \(s>0\) its upper singular count in the same normalization is at most \(O(k b/(m s^2))\).
The additive inequalities of C2423 (5) at shifted thresholds therefore give the same weak limits by convergence of the distribution functions at continuity points, including the total mass.
The converse follows by approximating convex weights by rational weights and repeating the corresponding diagonal terms.
This works simultaneously for every fixed finite list of such tests, using the closed convex hull of the joint list.

For the infimum assertion, take any limit \(\nu\) without mass at zero.
It is an average of measures from the weak closure \(\mathcal K\) of the single-translation measures.
Indeed this set is compact metrizable as a closed set of measures of fixed mass on a compact interval.
Take a weakly convergent subsequence of the mixing probabilities on \(\mathcal K\) and evaluate on each continuous test.
Almost every law in this average has zero mass at zero, by approximating the indicator there from above by continuous functions.
Integrating the nonpositive logarithm by truncation shows that the infimum over these single-translation limits is at most the value for \(\nu\), even at \(-\infty\).
The converse follows by repeating an individual translation.
Use \(+\infty\) when the feasible class of limits is empty.

### Accounting for the kernel in the exchange

Suppose \(D(G)\), and let \(h_G\) be any height of C676.
Take a projection \(E\) over the actual star-regular closure of \(\mathbb QG\), a signed permutation \(J\) of its \(k\) coordinates and a real positive definite scalar matrix \(D\) satisfying \(D^{1/2}JD^{1/2}=J\).
Take \(W\) to be the projection onto \(D^{1/2}\operatorname{im}E\).
For a measure \(\nu\) from the closed convex hull above with no mass at zero we have
\[
        2h_G(E)+\ell_E(D)\ge-\int\log t\,d\nu(t),\qquad
        \ell_E(D)=\mathrm t_E\log(EDE|_E).                            \tag{5}
\]
In fact for \(\mu_g\), allowing a zero mass \(p_g\), the same inequality holds after adding \(p_g\log^+\|D^{-1}\|\) on the left and omitting zero on the right.

Take \(A_g=Jg\) and use the integral map
\[
           \Phi:E\oplus E^\perp\longrightarrow\ell^2(G)^k,\qquad
                    (x,y)\longmapsto A_g x+y,
\]
writing a projection also for its range.
Its kernel is the graph of \(-A_g\) on \(K=\ker(E A_g|_E)\).
Put \(K'=\ker(E A_g^*|_E)\).
The closed image of \(\Phi\) is the orthogonal complement of \(K'\).
Both \(K,K'\) have trace \(p_g\), since the congruence by the isomorphism \(C=D^{1/2}|_E:E\to W\) gives
\[
                   E A_g|_E=C^*(W A_g|_W) C .
\]
This follows from the condition on \(D,J\) and scalar commutation with \(g\).

The projection of the kernel graph to \(K\) has logarithm \(-p_g(\log 2)/2\) by unitarity.
Applying the height inequality to that projection and then to \(\Phi\) gives
\[
   h_G(K)+p_g(\log 2)/2+h_G(K')-2h_G(E)\le\mathcal P(\Phi).
\]
On \(K\oplus A_g K\) the nonzero singular values of \(\Phi\) are \(\sqrt2\) with mass \(p_g\).
On \((E\ominus K)\oplus(E^\perp\ominus A_g K)\) the image is orthogonal to \(A_g K\).
The remaining map has triangular form with the restriction of \(E A_g|_E\) to its supports and the identity on the diagonal, with dense image in \((E\ominus K')\oplus(E^\perp\ominus A_g K)\).
Thus by [C675](Yin_C_A0675_v1.md#maps-between-subspaces),
\[
         \mathcal P(E A_g|_E)=\mathcal P(\Phi)-p_g(\log 2)/2
                     \ge h_G(K)+h_G(K')-2h_G(E).                     \tag{6}
\]
This cancellation only uses the input projection on the kernel graph.
It makes no additivity assumption on heights of two orthogonal subspaces in a common coordinate space.

For the congruence above, the two full logarithms contributed by \(C,C^*\) sum to \(\ell_E(D)\).
To pass to supports subtract the logarithms of \(C\) on \(K,K'\), respectively, with target the kernels of the middle map and its adjoint.
Indeed use the upper triangular form of \(C\) in the decompositions with those kernels first.
The lower diagonal block is the isomorphism used on the quotient.
Each subtracted quantity is at least \(-p_g\log^+\|D^{-1}\|/2\), by the norm of the inverse on \(W\).
All logarithms on supports are finite by (6) and comparison under invertible changes.
This proves the assertion for \(\mu_g\).
For a sequence of mixtures tending to \(\nu\), the zero masses tend to zero.
Test the bounded continuous functions \(\log\max(t,\epsilon)\) on \([0,1]\), adding the correction for the zero masses before passage to the limit at fixed \(0<\epsilon<1\).
Let \(\epsilon\downarrow0\) to obtain (5).

In [C692](Yin_C_A0692_v1.md#the-interchange-of-two-coordinate-indices) this applies with \(E=P\otimes I_n\), \(D=B\otimes B^{-1}\) and \(J\) interchanging the scalar indices.
Here \(k=n^2\), \(h_G(E)=n h_G(P)\), and \(\ell_E(D)=n\ell_P(B)-d(P)\log\det B\).
Consequently obtaining the exchange estimate via kernel-free limiting singular laws of the scaled integral matrices above gives exactly the same best right hand side as using single group elements.
This statement concerns that route through weak limits.
It gives no equality of negative logarithms for the approximating sequences themselves.

### Matching all conjugation words

Assume \(G\) is countable and has an element \(a\) of infinite order.
Allow the matrices \(X\) above with \(b=o(m)\), and take any unitary extensions \(U_X\) of their polar parts.
Then the possibility of matching all joint star moments of
\[
                   G,\qquad U_X G U_X^*
\]
with those of \(G,uGu^{-1}\) in \(G*\langle u\rangle\) is equivalent to \(G\) being mixed identity free.
Here the first \(G\) uses the constant diagonal copy and all moments use trace divided by \(m\).

Indeed \(\|U_X-V\|_2\le2\|X-V\|_2\) for the \(V\) in (2), since a polar extension minimizes the Hilbert-Schmidt distance to unitaries.
To check this, expand the square and bound the real part of the trace of \(V^*U_X |X|\) by \(\mathrm t|X|\).
Each fixed product trace changes by \(o(1)\) on replacing \(U_X\) by \(V\), by telescoping over contractions.
As \(L,R\) commute with the first \(G\), the new trace at a word in the two copies is just the fraction of labels in the diagonal list at which the word evaluates to the identity, the second copy being conjugated by the label.
In particular, for any finite list of nonidentity words in the two free copies, a single label simultaneously avoids making any of them trivial for large \(m\).

Use the [mixed identities of Hull and Osin](../audits/literature/HO16/Yin_U001.md#mixed-identities-and-simultaneous-substitution).
If there is any nontrivial mixed identity, there is one with one variable.
For clarity, send a list of free variables to \(x^j a x^{-j}\) with distinct positive integers \(j\) in \(G*\langle x\rangle\).
The base \(G\) and the cyclic groups on these elements form their free product by the reduced word rule, and every substitution for \(x\) still gives the identity.
Now replace that single variable by \(u a u^{-1}\) in the two-copy test.
The resulting word is nontrivial by the same reduced word rule, yet is trivial for every label in place of \(u\).
This is a contradiction.
Conversely, for a group without mixed identities, use [C238](Yin_C_A0238_v1.md#transferring-the-moment-by-finitely-many-word-tests) and Hull and Osin, Proposition 5.3, to avoid each successive finite list of nonidentity words.
Take diagonal repetitions of each such single label, giving the convergence and zero excess.
This necessity uses the simultaneous word requirement and need not apply to the single projection test of (5).

### A smaller analytic matrix for the actual negative logarithm

We give a different use of (2) in which no limit of spectral measures is taken.
Use the injective integral case at the given distinct group labels and \(b=\delta\), with no sign assumption on the group.
There is an absolute constant \(C_1\) and a matrix \(Y\) of size at most \(C_1 d\delta\), given by a series in the labels and their inverses, with
\[
           \mathcal P(A)=\mathcal P(Y)+e,\qquad
                   |e|\le C_1\sqrt d\,\delta .                       \tag{7}
\]
The evaluated matrix \(Y\) is injective.
Its degree \(2l+2\) approximants have error at most \(C_1\sqrt{d\delta}\,2^{-l}\) in operator norm for any substitution by unitaries, \(l\ge0\).
The series coefficients are scalar matrices and need not be integral.
With size zero use logarithm zero.

Write \(F=X-V=\sum F_i g_i\) and \(B=V^*F\), so
\[
       \|B\|_2^2=\sum_i\|F_i\|_2^2\le C\delta,\qquad
             2\operatorname{Re}\mathrm t B=\delta-\|B\|_2^2.
\]
Use the scalar projection \(P\) of \(\sum_i F_i^* F_i\) on \((1/(4d),\infty)\), and let \(Q=I-P\).
Then \(\dim P\le4Cd\delta\).
The sum defining \(FQ\) has norm at most \(1/2\) even after arbitrary unitary substitutions, by Cauchy–Schwarz on the \(d\) summands.
Also \(\|F\|\le\sqrt{Cd\delta}\) by the same argument, and \(V\) remains unitary.
Thus \(D_1=I+BQ\) is invertible, and
\[
              V^*X=D_1 (I+D_1^{-1}B P),\qquad
              Y= I_P+P D_1^{-1}B|_P .
\]
The column at \(Q\) of the second factor is the identity on \(Q\), with zero component in \(P\).
By the triangular form, injectivity gives that of \(Y\) and [bounded multiplicativity](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) gives the equality with \(e=\mathcal P(D_1)\), including divergent negative logarithms.
Truncating the geometric inverse after exponent \(l\) gives the stated approximation.

For the cost,
\[
           \big|\mathcal P(D_1)-\operatorname{Re}\mathrm t(BQ)\big|
                       \le 2\|BQ\|_2^2 .
\]
Indeed along \(D(t)=I+tBQ\) the derivative of the logarithm is \(\operatorname{Re}\mathrm t(D(t)^{-1}BQ)\) by differentiating the trace logarithm of the positive Gram as in C2144.
Expand the inverse and use \(|\mathrm t((BQ)^j)|\le 2^{2-j}\|BQ\|_2^2\) for \(j\ge2\).
Finally \(|\mathrm t(BP)|\le\sqrt{\dim P}\|B\|_2\), so (7) follows after increasing \(C_1\).

When \(d\) is fixed and \(b=o(m)\) in this injective case, a sublinear number of scalar coordinates can thus carry all the negative logarithm up to \(o(m)\).
The series are still allowed to vary with the original dimension and the integral changes before scaling.
Unlike the reduction to integral blocks in C2541, the estimate applies at sublinear excess, without bounded total excess.
It does not bound the logarithm on the smaller analytic matrix.

For this comparison I checked the free letter estimates of C1815 and C2540, C692 on coordinate exchange, C2520 on integral flags and C2539 on simultaneous models, the local Hull and Osin account, and the same public discovery and operator scaling search as for C2540.
The mixed identity input concerns only simultaneous avoidance.
The results here do not require a general free product permanence theorem.

## Current assessment

[Selected decision](#decision-reviewed-quadratic-exchange)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T12:19 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Rounding (1)–(2), changes on integral tuples (4), weak closure, exchange, simultaneous conjugation and the analytic reduction (7). |
| argument | [Argument](#argument) | All quantitative estimates, ranks, limits, the two kernel contributions, word tests and the geometric inverse. |
| dependency | [C2540](Yin_C_A2540_v1.md#decision-reviewed-capacity-gap) | Energy excess, free determinant sign and first letter estimate. |
| dependency | [C397](Yin_C_A0397_v1.md#decision-reviewed-strict-free-rank) | Rank bound by the free substitution. |
| dependency | [C1065](Yin_C_A1065_v1.md#decision-reviewed-scalar-oscillation) | Extension of polar parts to unitaries. |
| dependency | [C2423](Yin_C_A2423_v1.md#decision-reviewed-fourier-restriction) | Upper singular counts under sums and contractions. |
| dependency | [C675](Yin_C_A0675_v1.md#decision-reviewed-formal-compression) | Maps on supports and triangular elimination. |
| dependency | [C676](Yin_C_A0676_v1.md#decision-reviewed-heights) | Costs on kernel graphs, complement invariance and direct sums. |
| dependency | [C692](Yin_C_A0692_v1.md#decision-reviewed-entropy-bound) | Coordinate exchange and scalar tensor metric. |
| dependency | [C238](Yin_C_A0238_v1.md#decision-single-translations-of-a-half-trace-kernel) | Transfer by finite word tests and the mixed identity condition. |
| dependency | [C2144](Yin_C_A2144_v1.md#decision-reviewed-weighted-division) | Derivative of the trace logarithm on positive invertibles. |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Multiplicativity on supports. |
| dependency | [HS07 triangular case](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) | The triangular logarithm, allowing zero determinant. |
| dependency | [HO16 U001](../audits/literature/HO16/Yin_U001.md#mixed-identities-and-simultaneous-substitution) | Proposition 5.3 for finite simultaneous substitutions. |
| support | [C2541](Yin_C_A2541_v1.md#decision-reviewed-finite-tuples) | Comparison with integral finiteness at bounded capacity. |

### Decision reviewed-quadratic-exchange

| Field | Value |
| --- | --- |
| date | 2026-12-30T12:25 |
| status | proved |
| reason | I accept the rounding, both contributions from the kernel, the limit comparison and the reduction to analytic matrices. The trace is taken after squaring, and the original labels in (7) are distinct. Only the approximation error there is asserted uniformly for arbitrary unitary substitutions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Rounding (1)–(2), changes on integral tuples (4), weak closure, exchange, simultaneous conjugation and the analytic reduction (7). |
| argument | [Argument](#argument) | All quantitative estimates, ranks, limits, the two kernel contributions, word tests and the geometric inverse. |
| dependency | [C2540](Yin_C_A2540_v1.md#decision-reviewed-capacity-gap) | Energy excess, free determinant sign and first letter estimate. |
| dependency | [C397](Yin_C_A0397_v1.md#decision-reviewed-strict-free-rank) | Rank bound by the free substitution. |
| dependency | [C1065](Yin_C_A1065_v1.md#decision-reviewed-scalar-oscillation) | Extension of polar parts to unitaries. |
| dependency | [C2423](Yin_C_A2423_v1.md#decision-reviewed-fourier-restriction) | Upper singular counts under sums and contractions. |
| dependency | [C675](Yin_C_A0675_v1.md#decision-reviewed-formal-compression) | Maps on supports and triangular elimination. |
| dependency | [C676](Yin_C_A0676_v1.md#decision-reviewed-heights) | Costs on kernel graphs, complement invariance and direct sums. |
| dependency | [C692](Yin_C_A0692_v1.md#decision-reviewed-entropy-bound) | Coordinate exchange and scalar tensor metric. |
| dependency | [C238](Yin_C_A0238_v1.md#decision-single-translations-of-a-half-trace-kernel) | Transfer by finite word tests and the mixed identity condition. |
| dependency | [C2144](Yin_C_A2144_v1.md#decision-reviewed-weighted-division) | Derivative of the trace logarithm on positive invertibles. |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Multiplicativity on supports. |
| dependency | [HS07 triangular case](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) | The triangular logarithm, allowing zero determinant. |
| dependency | [HO16 U001](../audits/literature/HO16/Yin_U001.md#mixed-identities-and-simultaneous-substitution) | Proposition 5.3 for finite simultaneous substitutions. |
| support | [C2541](Yin_C_A2541_v1.md#decision-reviewed-finite-tuples) | Comparison with integral finiteness at bounded capacity. |
| review | [R2522](../audits/reviews/Yin_R_A2522_v1.md#finding) | Independent review of all statements and proofs, including constants, trace conventions, limiting laws and actual uses of earlier results. |
