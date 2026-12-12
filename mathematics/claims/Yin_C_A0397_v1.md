---
author: Yin
---

# Exact nullity and a strict rank condition for a spectral gap with free generators

## Statement

Let \(H\) be any discrete group and \(\Gamma=H*F_k\), where \(F_k\) is free on \(u_1,\ldots,u_k\), \(k\ge1\).
Set \(u_0=1\) and \(s=k+1\).
For \(m,n\ge1\) take arbitrary \(Y_i\in M_{m,n}(\mathcal N(H))\) for \(0\le i\le k\).
Use the left regular actions with the canonical group trace and its unnormalized matrix extension, writing \(\operatorname{rk}\) for the trace of the closed range projection and \(\nu\) for the trace of the kernel projection.
Put
\[
           Y=[Y_0,\ldots,Y_k],\qquad X=\sum_{i=0}^k Y_i u_i .
\]
For \(V\subseteq\mathbb C^n\) a linear subspace, let \(Q_V\) be its orthogonal projection, and \(Q_V^{\oplus s}\) the diagonal sum on the \(s\) inputs.
Then
\[
    \nu_\Gamma(X)=\max_{V\subseteq\mathbb C^n}
          \big(\dim V-\operatorname{rk}_H(Y Q_V^{\oplus s})\big).     \tag{1}
\]
One maximizing \(V\) is the range of the constant coefficient of \(\pi_{\ker X}\).
In particular, integer ranks for the indicated coefficient matrices on \(H\) suffice for integer nullity of \(X\).

There is also a sufficient condition for a bounded left inverse.
If
\[
        \operatorname{rk}_H(Y Q_V^{\oplus s})>\dim V
                    \qquad(0\ne V\subseteq\mathbb C^n),              \tag{2}
\]
then for some \(c>0\)
\[
                     \|Xz\|\ge c\|z\|
              \qquad(z\in\ell^2(\Gamma)\otimes\mathbb C^n).
                                                                    \tag{3}
\]
The weak inequality in (2) for every \(V\) is exactly the condition for injectivity.
At equality even scalar coefficients allow both possibilities for (3).

Both the formula (1) and the weak criterion extend to arbitrary finite affiliated coefficients over \(H\), with sums and products in \(U_\Gamma=L^0(\mathcal N(\Gamma))\).
The conclusion (3) is asserted here for bounded coefficients only.

## Argument

### Graph of the free translations

For \(i\ge1\) adjoin independent free letters \(h_i\) to \(\Gamma\), put \(H'=H*F(h_1,\ldots,h_k)\), \(v_i=h_i u_i\) and write \(h_0=v_0=1\).
Substitution of \(u_i=h_i^{-1}v_i\) identifies the enlarged group \(\Gamma'\) with \(H'*F(v_1,\ldots,v_k)\).
The [subgroup inclusion](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) preserves the old ranks and lower norm bounds since the right cosets give orthogonal copies of the old representation.

First take bounded coefficients.
The common kernel of the two rows over the indicated free factors,
\[
 L_1=[Y_0,Y_1 h_1^{-1},\ldots,Y_k h_k^{-1}],\qquad
 L_2(z_0,\ldots,z_k)=(z_i-v_i z_0)_{i=1}^k,
\]
is the image of \(\ker X\) under \(z\mapsto(v_i z)_{i=0}^k\).
This map divided by \(\sqrt{s}\) is an isometry.
Writing \(q=\pi_{\ker X}\), the common kernel projection has blocks \(s^{-1}v_i q v_j^*\).
For \(i\ne j\) their identity coefficients vanish since \(v_j^*v_i\notin\Gamma\) and \(q\) belongs to the matrix algebra over \(\mathcal N(\Gamma)\).
For \(i=j\) traciality gives \(s^{-1}\) times the identity coefficient of \(q\).
Thus the support of the expectation onto the constant matrices is \(Q_V^{\oplus s}\) for the stated \(V\).

On \(Q_V^{\oplus s}\) the second row has rank \(k\dim V\), since the last \(k\) coordinates alone fill all the corresponding copies of \(V\) and the translations preserve them.
The first row has rank \(\operatorname{rk}_H(Y Q_V^{\oplus s})\) since the diagonal translation on the right is unitary and commutes with the projection.
The [two-row identity, C7 v13 (4)](Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) subtracts these two ranks from \(s\dim V\).
This proves (1), including maximality by its inequality for every trial projection.

For affiliated coefficients form \(Y\) over \(U_H\) and multiply all coefficients on the left by the same matrix
\[
                          B=(I_m+YY^*)^{-1}.
\]
It is an affiliated unit, and \(BY\) is bounded by the scalar bound on \(x/(1+x^2)\) for singular values \(x\ge0\).
The actual kernels of the affiliated products with \(B\) are unchanged, since over the affiliated ring their right kernel modules are unchanged.
These modules are cut out by the Hilbert kernel projections, by the polar decomposition and relative inverse on the supports.
This preserves both sides, the maximizing \(V\) and the weak criterion.

### A finite-dimensional choice of weights

We prove the stronger bound (3) under (2).
Put \(F=\pi_{\ker Y}\) in \(M_{sn}(\mathcal N(H))\) and use \(\operatorname{tr}\) for the unnormalized group trace there.
Let \(E\) denote the entrywise canonical group trace to the constants, in any dimensions.
Condition (2) becomes
\[
         \operatorname{tr}(F\wedge Q_V^{\oplus s})< k\dim V
                         \qquad(0\ne V\subseteq\mathbb C^n),        \tag{4}
\]
by rank and nullity on the restricted input.
For strictly positive constant \(n\)-by-\(n\) matrices \(D_0,\ldots,D_k\), set \(C=\sum_i D_i\), \(D=\operatorname{diag}(D_0,\ldots,D_k)\).
On the range of \(F\) the compression \(FDF\) has a bounded inverse.
Extend it by zero on the orthogonal complement and denote the resulting matrix by \(K(D)\).
We will choose these weights so that
\[
                    E(K(D)_{ii})\le b C^{-1}
                      \quad(0\le i\le k),\qquad 0<b<k .             \tag{5}
\]
When \(F=0\) the inverse extended by zero is zero and (5) holds with any weights.

First we show that for some \(0<\alpha<k\) and \(0<\eta<1\), every nonzero \(V\) satisfies
\[
  \operatorname{tr}\mathbf 1_{[0,\eta]}
   \big(F(I-Q_V^{\oplus s})F|_F\big)\le\alpha\dim V.             \tag{6}
\]
Here \( |_F\) indicates the corner, so its zero projection counts only the kernel within \(F\).
To see this, for each fixed dimension the projections \(Q_V\) form a compact set.
If (6) failed for parameters \(\alpha\uparrow k,\eta\downarrow0\), take a sequence of failures of fixed dimension and a convergent subsequence of those projections.
The compressed positives converge in norm.
A continuous function on \([0,1]\), equal to one near zero, between zero and one and zero outside a small neighborhood, bounds the indicated spectral projections above eventually.
By continuity of its functional calculus and then decrease of the neighborhood to zero, the limiting kernel trace is at least \(k\dim V\).
That is the trace of \(F\wedge Q_V^{\oplus s}\), contradicting (4).

For \(0<C\le I_n\), write \(W=F C^{\oplus s}F|_F\).
At \(t\ge0\) let \(Q\) be the spectral projection of \(C\) for eigenvalues below \(e^{-t}\).
Then \(W\ge e^{-t}F(I-Q^{\oplus s})F|_F\).
Consequently
\[
   \operatorname{tr}\mathbf 1_{(0,\eta e^{-t})}(W)
                  \le\alpha\operatorname{Tr}_n Q .
\]
For \(Q=0\) this follows directly from \(W\ge e^{-t} F|_F\).
Otherwise it follows from (6) by spectral counting under the order.
In fact a larger trace on the left would give a nonzero intersection with the subspace where the lower bound is at least \(\eta e^{-t}\), by the two-projection dimension formula, contradicting the quadratic forms.
Integrating in \(t\) by the scalar spectral calculus gives
\[
             \operatorname{tr}\log W
              \ge \alpha\log\det C+(\operatorname{tr}F)\log\eta.    \tag{7}
\]
Indeed the left counting integral is \(\operatorname{tr}(\log\eta-\log W)_+\), and the right one is \(-\alpha\log\det C\).

Choose \(\epsilon>0\) and \(b\) so \(\alpha+s\epsilon<b<k\).
For fixed \(C>0\) maximize
\[
       f(D)=\operatorname{tr}\log(FDF|_F)
                       +\epsilon\sum_i\log\det D_i
              \quad\text{subject to }D_i>0,\quad\sum_iD_i=C.       \tag{8}
\]
There is a unique maximizing tuple.
All blocks are bounded above by \(C\), and the last sum tends to minus infinity at a boundary where a block becomes singular, while the first term stays bounded above.
The function is strictly concave because the first term is concave and the other terms are strictly concave on the block variables.
For a positive invertible \(A\) in a finite tracial corner and a selfadjoint direction \(B\), the first two derivatives of \(\operatorname{tr}\log(A+tB)\) at zero are
\[
        \operatorname{tr}(A^{-1}B),\qquad
         -\operatorname{tr}\big((A^{-1/2}BA^{-1/2})^2\big).
\]
For the first identity expand the logarithm about a sufficiently large scalar multiple of the corner identity by the norm power series, uniformly differentiable on a small interval, and use cyclicity on every term.
The inverse derivative gives the second identity.
They yield the asserted concavity and strictness.

At this maximum differentiation transferring any Hermitian perturbation from one block to another gives a single Hermitian matrix \(B_C\) such that
\[
           E(K(D)_{ii})+\epsilon D_i^{-1}=B_C
                                \qquad(0\le i\le k).
\]
Here the trace derivative in each block is paired with an ordinary constant matrix by taking the entrywise trace.
The maximizing tuple varies continuously with \(C>0\).
Indeed if \(C_j\to C>0\), compactness gives subsequential limits and the comparison tuple \(C_j/s\) in each block keeps the optimal values bounded below, excluding singular blocks in those limits.
Any competitor at \(C\) can be transferred to \(C_j\) by adding \(C_j-C\) to its first block for large \(j\).
Uniqueness therefore identifies every limit with the maximizing tuple at \(C\).
Writing \(g(C)\) for the maximum, its derivative in the direction \(Z=Z^*\) is \(\operatorname{Tr}_n(B_C Z)\).
For the lower comparison add \(tZ\) to the first maximizing block at \(C\).
For the upper comparison subtract \(tZ\) from the first maximizing block at \(C+tZ\).
Both remain positive for small \(t\), and continuity gives the same linear term in the two bounds.

Now minimize \(g(C)-b\log\det C\) on \(0<C\le I_n\).
By (7) applied to the equal-block competitor \(D_i=C/s\), this expression is bounded below by
\[
           (\alpha+s\epsilon-b)\log\det C+\text{a fixed constant}.
\]
It tends to positive infinity toward singular \(C\), so a minimizer exists.
Subtracting a small positive semidefinite perturbation of arbitrary direction at that point is feasible.
Its one-sided derivative shows \(B_C\le b C^{-1}\).
This proves (5) for its maximizing tuple.

### The lower bound on words

For \(\lambda>0\), let
\[
                      K_\lambda=(D+\lambda Y^*Y)^{-1}.
\]
Then \(K_\lambda\) converges strongly to \(K(D)\) as \(\lambda\to\infty\).
Indeed factor out \(D^{1/2}\) and use spectral calculus for \(D^{-1/2}Y^*YD^{-1/2}\).
Its kernel is the image of \(F\) under \(D^{1/2}\), whose orthogonal projection is \(D^{1/2}K(D)D^{1/2}\).
Taking the identity coefficients gives ordinary norm convergence in the finite matrix space.
Thus for some \(\lambda>0\) and \(b<b'<k\),
\[
                         E((K_\lambda)_{ii})\le b'C^{-1}
                                      \qquad(0\le i\le k).       \tag{9}
\]

In the enlarged group let \(W_h=\operatorname{diag}(h_i I_n)_i\).
Since \(L_1=Y W_h^*\) and \(W_h\) commutes with \(D\),
\[
                    (D+\lambda L_1^*L_1)^{-1}=W_h K_\lambda W_h^*.
\]
Every entry on the right is over \(H'\).
Its off-diagonal blocks have zero identity coefficient because \(h_j^{-1}h_i\notin H\) for \(i\ne j\), and its diagonal block coefficients are those in (9).

Let \(P\) project onto the identity and all reduced words of \(H'*F(v_1,\ldots,v_k)\) starting in the free factor on the \(v_i\).
Use \(P\) at all coordinate sizes.
For \(a\in\mathcal N(H')\) we have \(PaP=\tau(a)P\), since a nonidentity \(H'\)-letter carries the indicated words to words starting in \(H'\).
This is first an identity for group-ring inputs and extends by normality.
With \(C_s=C^{\oplus s}\), (9) yields
\[
     P C_s^{1/2}(D+\lambda L_1^*L_1)^{-1} C_s^{1/2} P\le b' P.
\]
Taking the squared operator norm of \(P C_s^{1/2}(D+\lambda L_1^*L_1)^{-1/2}\) and applying the bound to \((D+\lambda L_1^*L_1)^{1/2}\xi\) gives
\[
       \|P C_s^{1/2}\xi\|^2
               \le b'\big(\|D^{1/2}\xi\|^2+\lambda\|L_1\xi\|^2\big).
\]

Take \(\xi=(v_i z)_i\).
The left side is at least \(k\|C^{1/2}z\|^2\).
In fact the sets of words carried to a word starting in \(H'\) by the different \(v_i\), including \(v_0=1\), are disjoint.
If two were possible, the nonidentity free word \(v_jv_i^{-1}\) would carry one word starting in \(H'\) to another such word.
Thus at each word at least \(k\) of the diagonals \(v_i^*P v_i\) equal one.
The first term inside the parentheses is exactly \(\|C^{1/2}z\|^2\) by commutation with the constant weights, and \(L_1\xi=Xz\).
We obtain
\[
                    (k-b')\|C^{1/2}z\|^2\le b'\lambda\|Xz\|^2 .
\]
This proves (3), since \(C\) is strictly positive.
It gives a bounded left inverse \((X^*X)^{-1}X^*\) in the rectangular group von Neumann algebra.

### The equality case and scope

With \(k=m=n=1\), both \(1-u_1\) and \(2-u_1\) have coefficient row of rank one and zero nullity by (1).
The first fails (3) by unit vectors constant on growing intervals of powers of \(u_1\) and zero elsewhere.
The second satisfies (3) by the reverse triangle inequality.
Thus the strict rank condition has a different role from the weak one.

This deduction for [A0001](../tasks/Yin_T_A0001_v1.md#contract) and [A0003](../tasks/Yin_T_A0003_v3.md#contract) arose from the [four-coordinate calculation](Yin_C_A0394_v3.md#excluding-all-atoms).
The use of a strict dimension condition was also motivated by the distinction between algebraic rank and a spectral gap in the [operator scaling comparison](../audits/literature/GGOW20/Yin_U001.md#rational-syntax-coefficient-fields-and-use-limits).
The maximum in (1), the weight choice and the word estimate use only their displayed inputs.
No matrix scaling theorem for free polynomials gives (3) as an assumption.
The original question for arbitrary torsion-free groups is not settled by these free-generator results.

## Assessment history

### Decision strict-free-rank

| Field | Value |
| --- | --- |
| date | 2026-12-12T20:38 |
| status | open |
| reason | The variational formula and the lower bound from the two choices of matrix weights await independent examination. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All discrete coefficient groups, rectangular inputs, full nullity formula, affiliated extension, strict bounded criterion and limits. |
| argument | [Argument](#argument) | Equations (1)–(9), the free graph, compression counts, optimization, lower bound and both equality examples. |
| dependency | [Two-row rank formula](Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) | Equation (4) and its maximization for bounded rows on a free product over the identity, and the two-projection dimension formula. |
| dependency | [Subgroup representation](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Preservation of trace, operator norm bounds, kernels and affiliated operations on subgroup inclusions. |

### Decision reviewed-strict-free-rank

| Field | Value |
| --- | --- |
| date | 2026-12-12T20:49 |
| status | proved |
| reason | I accept the proof of the maximum and of the lower bound. The strict condition supplies a bounded left inverse for bounded coefficients, while the affiliated extension concerns nullity and the weak test only. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All discrete coefficient groups, rectangular inputs, full nullity formula, affiliated extension, strict bounded criterion and limits. |
| argument | [Argument](#argument) | Equations (1)–(9), the free graph, compression counts, optimization, lower bound and both equality examples. |
| dependency | [Two-row rank formula](Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) | Equation (4) and its maximization for bounded rows on a free product over the identity, and the two-projection dimension formula. |
| dependency | [Subgroup representation](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Preservation of trace, operator norm bounds, kernels and affiliated operations on subgroup inclusions. |
| review | [Whole independent finding](../audits/reviews/Yin_R_A0339_v1.md#strict-free-rank) | All assertions, the uniform trace estimate, both optimizations and the word estimate, including the source checks. |

## Current assessment

[Selected decision](#decision-reviewed-strict-free-rank)
