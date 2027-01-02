---
author: Yin
---

# Separating a bounded loss from the logarithm over the finite-orbit subgroup

On 2 January 2027 UTC for Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S117](../strategies/Yin_S_A0117.md#next-discriminating-step-and-decision-conditions), I applied the regularized difference of [C2986](Yin_C_A2986_v1.md#a-relative-formula-before-omitting-zero) to the original Gram matrix.
The kernel can be filled before normalizing, without adding a position in the coset expansion.
This gives a two-sided comparison in the Task convention even for singular integral matrices.

## Statement

### Original forms and the comparison

Let \(\Gamma=\langle a,b\rangle\) act on a discrete group \(G\) by automorphisms, with \(K=\{x:|\Gamma x|<\infty\}\).
Use \(k,w,m\ge1\) and
\[
 A=\sum_{i=1}^m A_i g_i,\qquad A_i\in M_{k,w}(\mathcal N(K)),\qquad
                   X=AA^*,\qquad Y=E_K X ,
\]
where \(E_K\) retains group coefficients in \(K\).
Take the right cosets \(K g_i\) distinct and suppose the tuple of \(A_i\) is fixed as operators by a normal subgroup \(\Gamma_0\) of index \(b_0<\infty\).
Assume just the quadratic inequality
\[
           \langle X\xi,\xi\rangle
             \le e^d\sqrt{\langle(aX)\xi,\xi\rangle
                                      \langle(bX)\xi,\xi\rangle},
                         \qquad d\ge0                                \tag{1}
\]
on \(\ell^2(G)^k\).
There is no contraction or injectivity assumption.

Use either of the following hypotheses.

* Use the [lamp group setting of C2985](Yin_C_A2985_v1.md#permutation-actions-and-an-additional-group-of-automorphisms), including its (1), and the representatives \(g_i\) supported on the infinite-orbit sites.
  Take an integer \(s\ge1\) bounding the size of the union of their supports.
  Use \(C,L\) from [C2985 (3)](Yin_C_A2985_v1.md#the-bound) with \(m,k,b_0,d,s\) as here and with its width parameter \(w\) replaced by \(w+k\), \(\beta=1/(m b_0)\), and \(l=b_0-1\).
  Put \(B=e C L!\).
* Alternatively, take any \(G\) satisfying [C2980 v2's two tests](Yin_C_A2980_v2.md#two-tests-on-the-ratios) on the ratios for this presentation.
  In this case there is a finite \(B\) depending on the fixed data.

The kernels of \(X,Y\) agree.
With \(\tau=\mathrm t/k\), where \(\mathrm t\) is the sum of the diagonal group traces, there is a number \(0\le D\le B\) such that
\[
 \begin{split}
 D&=\lim_{u\downarrow0}\{\tau\log(Y+uI)-\tau\log(X+uI)\}\\
  &=\int_0^\infty\|(X+uI)^{-1/2}(X-Y)(Y+uI)^{-1}\|_2^2\,du,\\
 \ell_0(X)&=\ell_0(Y)-D .                                             \tag{2}
 \end{split}
\]
Here \(\|V\|_2^2=\tau(V^*V)\) and \(\ell_0\) is the normalized log integral over the strictly positive spectrum.
The two matrices have the same finite positive moment orders for \(\log^-\) off zero.
In particular \(\ell_0(X)>-\infty\) if and only if \(\ell_0(Y)>-\infty\).
The number \(D\) in (2) is defined even if the two individual integrals are \(-\infty\).
It vanishes exactly for \(X=Y\).

### Square integral input

If \(A\in M_k(\mathbb ZG)\) and \(c=\|A\|_{\ell^1}\), then
\[
 \begin{split}
           &Y\in M_k(\mathbb ZK),\qquad \|Y\|_{\ell^1}\le c^2,\\
           &2\mathcal P_G(A)=\mathcal P_K(Y)-kD .                    \tag{3}
 \end{split}
\]
Thus any finite lower bound \(-F(k,c^2)\) for the integral inputs on \(K\) of size \(k\) and sum at most \(c^2\) gives
\[
                        \mathcal P_G(A)\ge
                       -\tfrac12\big(F(k,c^2)+kB\big).              \tag{4}
\]
In the lamp setting, if all site orbits are infinite, \(K=J\) and one can always take \(b_0=1\).
At \(c\ge1\), one may replace \(B\) there by the maximum of the specified bounds over integers \(1\le m\le c\), using just occupied right cosets.
This gives a uniform result for that class with \(k,c,d,s\) controlled and a common bound for \(J\).
For \(J\) trivial one can take \(F=0\).
The zero input has Task logarithm zero.
The number of occupied lamp sites in the coset representatives need not be bounded by \(c\), and (1) is a hypothesis on the input.

## Argument

### Filling the common kernel

The arguments in this part need neither of the two extra hypotheses.
Put \(Q=\mathbf1_{\{0\}}(X)\).
By (1) the kernel of \(aX\) is contained in the kernel of \(X\).
Its projection has the same trace as \(Q\), so \(aQ=Q\).
Likewise \(bQ=Q\).
Thus the Fourier coefficients of each entry of \(Q\) are constant on every \(\Gamma\)-orbit.
By square summability they vanish on infinite orbits, proving \(Q\in M_k(\mathcal N(K))\).
Hence \(YQ=E_K(XQ)=0\).
Conversely \(\mathbf1_{\{0\}}(Y)\le Q\) by positivity and trace preservation as in [C2986](Yin_C_A2986_v1.md#the-relative-operator).

Write
\[
                  \widehat X=X+Q,\qquad\widehat Y=Y+Q.
\]
These are injective, and \(\widehat X\) satisfies (1) because \(a,b\) fix \(Q\), \(e^d\ge1\), and the two terms in its quadratic form can be combined by Cauchy–Schwarz.
With \(\widetilde A_i=[\,A_i\ \ \mathbf1_{i=1}Q\,]\) put
\[
          \widetilde A=\sum_i\widetilde A_i g_i=[\,A\ \ Qg_1\,].
\]
Then \(\widehat X=\widetilde A\widetilde A^*\) and
\[
      Y=\sum_i A_i A_i^*,\qquad \widehat Y=\sum_i\widetilde A_i\widetilde A_i^* .
\]
Indeed \(g_i g_j^{-1}\in K\) only for equal positions.
The sum-of-squares inequality gives \(X\le m Y\) and \(\widehat X\le m\widehat Y\).

### A positive lower bound after normalization

Take an inverse word for each element of \(\Gamma/\Gamma_0\), including the empty word for the identity.
They exist since the inverse letters generate the finite quotient as a monoid.
A shortest such word visits no vertex twice, so use length at most \(b_0-1\).
Let \(I\) be the resulting list.
The tuple of \(\widetilde A_i\) is fixed by \(\Gamma_0\).
Set
\[
        R^2=m\sum_{h\in I} h\widehat Y,\qquad R\ge0 .
\]
Then \(R\) is invariant, injective and over \(K\).
It satisfies \(R^2\ge m\widehat Y\ge\widehat X\).
By the [bounded Douglas factorization and uniqueness in C2980 v2](Yin_C_A2980_v2.md#applying-the-estimate-to-7) write
\[
   \widetilde A_i=R B_i,\qquad
   \widetilde A=R B_*,\qquad B_*=\sum_i B_i g_i,\qquad
                  P=B_* B_*^*,\quad Y_0=E_K P .
\]
The individual comparisons \(\widetilde A_i\widetilde A_i^*\le R^2\) give the factors over \(K\) by working on its regular space.
The comparison for \(\widehat X\) gives \(\|B_*\|\le1\), and uniqueness keeps the coefficients fixed by \(\Gamma_0\).

We have \(\widehat X=RPR,\ \widehat Y=R Y_0 R\).
Since \(R\) is invariant, the quadratic inequality for \(\widehat X\) gives that for \(P\) on the range of \(R\) and hence everywhere by continuity.
Substitution in the expression for \(R^2\) and cancellation give
\[
     |I|^{-1}\sum_{h\in I} h Y_0=\frac1{m b_0}I_k,\qquad
                                 Y_0=\sum_i B_i B_i^*.              \tag{5}
\]
The same quadratic inequality holds for \(Y_0\) by compression to right \(K\)-cosets and Cauchy–Schwarz, since \(K\) is invariant.
For a unit vector \(\xi\), iterating the inverse step as in [C2983](Yin_C_A2983_v1.md#passing-the-spectral-cuts) gives
\[
 \langle(hY_0)\xi,\xi\rangle
                       \le e^{2d}\langle Y_0\xi,\xi\rangle^{2^{-|h|}}.
\]
By (5) the left hand side for some \(h\in I\) is at least \(1/(m b_0)\).
Since \(Y_0\le I_k\) this yields
\[
             Y_0\ge \exp\big(-2^{b_0-1}(\log(m b_0)+2d)\big) I_k .    \tag{6}
\]
This uses no gap for the original \(Y\) on its support.

### The loss and the original size

Apply [C2985 (2)](Yin_C_A2985_v1.md#the-bound) in the lamp case.
The width is \(w+k\), all the positions are unchanged, and (5) gives the required inverse word average.
The constants can use the indicated upper bound on the word lengths by monotonicity of the initial estimate.
In the other case use [C2980 v2 (5)–(6)](Yin_C_A2980_v2.md#the-spectral-estimate) on the same positions and ratios as in the hypothesis.
Either way \(P\) is injective, all positive moments of \(-\log P\) are finite and \(-\tau\log P\le B\), taking \(B=-\tau\log P\) if only finiteness is needed.
Now [C2986 (1)–(4)](Yin_C_A2986_v1.md#changing-the-normalizing-form) applies with \(E=E_K\), the common kernel and (6).
It gives
\[
           0\le D=\tau\log Y_0-\tau\log P\le B
\]
as well as (2), its equality criterion and the claims about all positive logarithmic moments.
If \(b_0=1\), (5) even gives \(D=-\log m-\tau\log P\).

For square integral \(A\), multiplication by its adjoint has coefficient sum at most \(c^2\), by the triangle inequality and summing over the intermediate matrix index.
Restriction deletes coefficients.
The trace on \(\mathcal N(K)\) agrees with the ambient group trace by right coset decomposition.
The nonzero spectral laws of \(AA^*\) and \(A^*A\) coincide by polar decomposition.
Squaring the singular values doubles their logarithms, and the summed trace gives \(k\) times the normalized integral.
This proves (3) and (4), with no contribution from zero.

Every finite group-ring input has a finite tuple orbit after grouping terms by \(K\)-cosets, since each coefficient label is in \(K\).
If all sites have infinite orbit, the coefficients belong to the algebra over \(J\), fixed pointwise by \(\Gamma\).
One has \(m\le c\) for the nonzero integral input after discarding empty positions.
For \(J\) trivial the positive integral matrix \(Y\) has product of its nonzero eigenvalues at least one, given by the modulus of the lowest nonzero coefficient of its characteristic polynomial.
This gives the assertion about \(F\).
To see why \(s\) must be tracked separately in this estimate, take \(J\) trivial and a single group element supported on an arbitrary finite number of sites of an infinite orbit, with nontrivial lamps there.
The scalar unitary has \(c=1\) and its Gram satisfies (1) at \(d=0\).
This example concerns the parameter \(s\) and supplies no divergent loss.

## Current assessment

[Selected decision](#decision-reviewed-orbit-loss)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-02T00:03 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | An additive bound for the omitted-zero logarithm of the original Gram under the permutation hypotheses or both orbit tests, including noninjective matrices and an explicit uniform estimate in the stated lamp class. |
| argument | [Argument](#argument) | Invariance of the kernel, filling the same right coset, factoring by an invariant square root, a gap on the normalized diagonal, and conversion back to the summed trace. |
| dependency | [C2986](Yin_C_A2986_v1.md#statement) | Common-kernel formula, moment comparison and the uniform upper bound via a second normalization. |
| dependency | [C2985](Yin_C_A2985_v1.md#decision-reviewed-site-tail) | Explicit tail and normalized negative logarithm for arbitrary site permutations under the additional action hypothesis. |
| dependency | [C2980 v2](Yin_C_A2980_v2.md#decision-reviewed-coset-count) | Invariant normalization by the bounded Douglas construction and the spectral estimate under two ratio tests. |
| support | [C2983](Yin_C_A2983_v1.md#decision-reviewed-inverse-word) | Inverse word estimate on individual unit vectors. |

### Decision reviewed-orbit-loss

| Field | Value |
| --- | --- |
| date | 2027-01-02T00:09 |
| status | proved |
| reason | The kernel is invariant, and filling it preserves the quadratic inequality and the coset list. The normalized diagonal has a gap. The relative formula gives the bounded cost at the original scale, with a factor of k in the summed trace and explicit dependence on the occupied sites for lamps. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | An additive bound for the omitted-zero logarithm of the original Gram under the permutation hypotheses or both orbit tests, including noninjective matrices and an explicit uniform estimate in the stated lamp class. |
| argument | [Argument](#argument) | Invariance of the kernel, filling the same right coset, factoring by an invariant square root, a gap on the normalized diagonal, and conversion back to the summed trace. |
| dependency | [C2986](Yin_C_A2986_v1.md#decision-reviewed-relative-formula) | Common-kernel formula, moment comparison and the uniform upper bound via a second normalization. |
| dependency | [C2985](Yin_C_A2985_v1.md#decision-reviewed-site-tail) | Explicit tail and normalized negative logarithm for arbitrary site permutations under the additional action hypothesis. |
| dependency | [C2980 v2](Yin_C_A2980_v2.md#decision-reviewed-coset-count) | Invariant normalization by the bounded Douglas construction and the spectral estimate under two ratio tests. |
| support | [C2983](Yin_C_A2983_v1.md#decision-reviewed-inverse-word) | Inverse word estimate on individual unit vectors. |
| review | [R2980](../audits/reviews/Yin_R_A2980_v1.md#finding) | Independent review of both alternatives, the kernel and normalization, the two-sided comparison and the uniformity and coefficient bounds. The factorization link now goes directly to the argument checked in R2980. |
