---
author: Yin
---

# Gram determinants of arbitrary size from the ranks of scalar combinations

On 29 December 2026 UTC I continued [S49](../strategies/Yin_S_A0049.md#route) for Yin.
In [C2416](Yin_C_A2416_v1.md#statement) there is one exceptional line to handle when the metric estimate fails.
In arbitrary size, successive spaces of scalar combinations with the smallest rank per dimension give a rational flag.
An entropy comparison then shows that the weakest bound from this argument occurs when the ranks per dimension are all equal and the common kernel is zero.

## Statement

Let \(G\) be a discrete group satisfying \(D(G)\), the nonnegative sign for the logarithmic determinant \(\mathcal P\) with zero omitted on square matrices over \(\mathbb ZG\).
Take the regular probability trace \(\tau\), summed over coordinates as \(\mathrm t\).
Write \(R\) for the actual rational star-regular closure in the affiliated algebra and \(h\) for a [height of C676](Yin_C_A0676_v1.md#statement).
Put
\[
     q(X)=h(\operatorname{graph}X)-\tfrac12\mathrm t\log(I+X^*X),
       \qquad \mathcal I=\{X\in R:q(X)=0\}.
\]
This ring contains \(\mathbb ZG\), with the operations of [C2401 (3)](Yin_C_A2401_v1.md#statement).

For a given \(n\ge1\) assume the metric estimate [C692 (3)](Yin_C_A0692_v1.md#statement) in sizes at most \(n\) under its intersection condition (2).
It holds in every size if \(D(G*\mathbb Z)\) holds and \(h\) is restricted from that group.
For \(n\le2\) it also holds for **every** height under \(D(G)\) and integral ranks of matrices over \(\overline{\mathbb Q}G\), by [C2415 (1) and its consequence](Yin_C_A2415_v1.md#heights).
Under these latter hypotheses all the conclusions of C2416 hold as well.

Let \(X_1,\ldots,X_n\in\mathcal I\cap L^2\) be linearly independent over \(\mathbb C\).
Write \(C\) for the column of the \(X_i\), \(r\in(0,1]\) for its regular rank, and \(J_{ij}=\tau(X_i^* X_j)\) for its real Gram matrix.
Set \(H(x)=-x\log x-(1-x)\log(1-x)\) with \(0\log0=0\).
Then
\[
\begin{split}
 \det J &\ge
 c_n(r):=\left[
      (r/n)^2\exp\left(\frac{n H(r/n)+H(r)}{r}\right)
                \right]^{n/2} \\
 &\ge c_n:=c_n(1)=
 \begin{cases}
 1 & n=1,\\
 \left(n^{n-2}/(n-1)^{n-1}\right)^{n/2}& n\ge2 .
 \end{cases}                                                       \tag{1}
\end{split}
\]
If \(\det J=c_n\), then the entries are bounded, \(C\) has zero kernel and
\[
              C^*J^{-1}C=nI,\qquad
              \sum_{i,j}(J^{-1})_{ij} X_i X_j^*=nI.                 \tag{2}
\]
We give a stronger bound (7) using the individual ranks.
We do not claim sharpness for \(n\ge3\).

The bound \(\det J\ge c_n\) also holds when each \(X_i\) is a list of the same finite length over \(\mathcal I\cap L^2\), using the sum of the coordinate inner products.
For \(n\ge3\) equality here requires that just one coordinate of the lists be used.

Two consequences concern coefficients in the group basis.

* For \(X\in\mathcal I\cap L^2\) let \(a_g=\tau(g^{-1}X)\).
  If \(F\subset G\) has \(n-1\) elements, then
  \[
                 \sum_{g\notin F}\operatorname{dist}(a_g,\mathbb Z)^2
                              \ \in\ \{0\}\cup[c_n,\infty).         \tag{3}
  \]
* For any \(n\)-element set \(E\subset G\), the additive group
  \(\Lambda_E=\mathcal I\cap\mathbb C[E]\), using the complex **span** of \(E\), is a lattice in \(\mathbb R[E]\) containing \(\mathbb Z[E]\) and
  \[
                  [\Lambda_E:\mathbb Z[E]]\le c_n^{-1/2}.            \tag{4}
  \]
  In particular one positive integer at most this large clears **all** the denominators on \(E\) simultaneously.

## Argument

As in [C2416](Yin_C_A2416_v1.md#entropy-and-rational-lines), use the two finite logarithmic integrals for regular expressions from [C516](Yin_C_A0516_v1.md#regular-closure-and-scalar-extension), and additivity between supports from [C675](Yin_C_A0675_v1.md#maps-between-subspaces).
Write \(d\) for the trace of the projection of a subspace, using closed images and identifying a projection with its image.
On subspaces \(W\) defined over \(R\) and matrices \(A\) over \(\mathcal I\) we use [C2416 (6)](Yin_C_A2416_v1.md#entropy-and-rational-lines),
\[
                  h(\ker(A|_W))+h(AW)
                            \le h(W)+\mathcal P(AP_W).              \tag{5}
\]
Its proof only uses the height over \(G\) and \(q(A)=0\).
Likewise the only further input from the free extension in the entire proof of C2416 is C692 (3) in sizes one and two, since its scalar projection bound follows at \(B=1\) in size one.
Thus C2415 gives the asserted alternative for all of C2416.
Conjugation of group coefficients fixes \(R\), so all the Gram matrices below, including those after projection over \(R\), are real.

### Choosing integral scalar combinations

For a complex subspace \(V\) of the row space \(\mathbb C^{1\times n}\), let \(f(V)\) be the regular rank of \(MC\), where the rows of \(M\) form a basis of \(V\).
The input kernel is the common kernel of the rows applied to \(C\).
Thus \(f\) increases weakly, is positive on nonzero spaces by independence and satisfies
\[
           f(V+U)+f(V\cap U)\le f(V)+f(U).
\]
Indeed the kernel for the sum is the intersection of the kernels, and that for the intersection contains their sum.

The rank is lower semicontinuous in \(M\) for each fixed size.
For instance let \(L=(I+C^* C)^{-1/2}\).
It is invertible in the affiliated algebra and \(CL\) is bounded.
Then \(MCL\) varies in norm and has the required rank.
The traces of the support projections are lower semicontinuous by increasing continuous approximation to the indicator of the positive half-line on the squared singular values.
We can use orthonormal rows in compact sets for the minimizations below, including when a specified subspace must lie in the row span.

Start with \(V_0=0\).
Given \(V_{j-1}\), take \(V_j\) of largest dimension among minimizers for
\[
       \rho_j=\min_{V\supsetneq V_{j-1}}
                 \frac{f(V)-f(V_{j-1})}{\dim V-\dim V_{j-1}} .
\]
Stop at the whole space \(V_b\).
Submodularity gives closure under sums for minimizers since the same lower bound for the increment holds on their intersection, including zero increment.
Thus \(V_j\) is unique.
Writing \(k_j=\dim V_j-\dim V_{j-1}\) and \(s_j=f(V_j)\), we have
\[
                0<\rho_1<\cdots<\rho_b,\qquad
                s_0=0,\quad s_j-s_{j-1}=k_j\rho_j,\quad s_b=r .
\]
In fact a following slope no larger than the preceding one contradicts minimality or the choice of largest dimension by taking both increments together.

Each \(V_j\) is rational.
Assume this for \(V_{j-1}\).
Apply any embedding of the field generated by the entries of the reduced row echelon basis of \(V_j\) into \(\mathbb C\).
The containment of \(V_{j-1}\) and the dimension are unchanged.
The rank is unchanged too.
Use [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns) for rational graph systems of \(C\) and apply \(M\) just to their outputs.
The rank is a difference of ordinary matrix ranks in the field of the entries of \(M\), with no conjugation of these parameters.
Use [C476, part 2](Yin_C_A0476_v1.md#statement).
Uniqueness therefore fixes the reduced basis entry by entry, giving rationality by the field argument for [C2404 (6)](Yin_C_A2404_v1.md#what-can-be-tested-on-a-subgroup).

Choose a unimodular integral basis of the rows adapted to this flag.
Indeed the intersections with the integral lattice are primitive, and a basis at each step extends to the next by the [primitive lattice argument of C692](Yin_C_A0692_v1.md#a-subspace-and-its-quotient).
Change the column \(C\) by this basis, preserving its Gram determinant.
Call the successive blocks \(C_j\), of sizes \(k_j\).
Let \(K_j\) be the kernel through block \(j\), with \(K_0\) the whole input, and put \(Z_j=C_j P_{K_{j-1}}\).
These projections and their images by \(C_j\) are over \(R\).
The column \(Z_j\) has rank \(k_j\rho_j\) and image \(P_j\) satisfying
\[
                 d(P_j\cap U)\le \rho_j\dim U
                 \qquad(U\le\mathbb C^{k_j}).
\]
Here \(U\) is amplified by the whole group Hilbert space.
Indeed applying independent scalar rows spanning the annihilator of \(U\) has rank at least \((k_j-\dim U)\rho_j\) on this image.
This rank is the increment over \(s_{j-1}\) on adjoining those combinations of the current block, by taking the common input kernel.
The same reasoning for one nonzero row gives independence of the entries of \(Z_j\).

### The cost at a block

Let \(J_j\) be the Gram matrix of the entries of \(Z_j\).
Then
\[
                         \det J\ge\prod_j\det J_j.                    \tag{6}
\]
Indeed factor the Gram determinant by successive orthogonal projections away from the earlier blocks in the trace Hilbert space.
Right multiplication by \(P_{K_{j-1}}\) is a further orthogonal projection killing all the earlier entries.
Its application can only decrease each residual Gram matrix in positive semidefinite order.

Put \(B_j=(\det J_j)^{1/k_j}J_j^{-1}\), of determinant one.
Apply the assumed metric estimate to \(P_j\) with this metric.
Use (5) with \(A=C_j,\ W=K_{j-1}\) and then Jensen's inequality for the squared singular values off zero.
This gives
\[
\begin{split}
 \tfrac{k_j}2 H(\rho_j)+2\big(h(K_j)-h(K_{j-1})\big)
  &\le 2\mathcal P(Z_j)+
                   \mathrm t_{P_j}\log(P_j B_j P_j|_{P_j})\\
  &=2\mathcal P(B_j^{1/2} Z_j)\\
  &\le k_j\rho_j\log\left(\frac{(\det J_j)^{1/k_j}}{\rho_j}\right).
\end{split}
\]
The metric change is an isomorphism on the image, and the sum of squared singular values is \(\operatorname{Tr}(B_j J_j)=k_j(\det J_j)^{1/k_j}\).

Multiply by \(2/\rho_j\) and sum.
The interior heights \(4h(K_j)\) have weights \(1/\rho_j-1/\rho_{j+1}>0\), the last has weight \(1/\rho_b\) and the first input has height zero.
Use \(4h(K_j)\ge H(1-s_j)=H(s_j)\) from the size one estimate and (6).
Writing \(t_1,\ldots,t_n\) for the nondecreasing list with \(k_j\) copies of \(\rho_j\) and \(\sigma_i=\sum_{\ell=1}^i t_\ell\), \(\sigma_0=0\), we obtain
\[
        2\log\det J\ge
          \sum_{i=1}^n
            \left[2\log t_i+\frac{H(t_i)}{t_i}
              +\frac{H(\sigma_i)-H(\sigma_{i-1})}{t_i}\right].      \tag{7}
\]
Indeed differences inside one block telescope.

### Comparing the ranks

The \(i\)-th summand in (7) equals
\[
  1+\int_0^1\log\left[
     (1-\sigma_{i-1}-v t_i)\,
     \frac{1-vt_i}{\sigma_{i-1}/t_i+1-v}\right]\,dv .                \tag{8}
\]
Indeed integrate \(H'(x)=\log(1-x)-\log x\) for the difference and replace \(v\) by \(1-v\) in the denominator term only.
The remaining identity is
\[
       -\frac{1-t}{t}\log(1-t)=1+\int_0^1\log(1-vt)\,dv ,
\]
using the limiting value at one.
All endpoint logarithms here are integrable.

Set \(u=r/n\).
Compare (8) on \(0<v<1\) to its value for the constant list \(u\).
The first factor is at least \(1-(i-1+v)u\), since \(\sigma_i\le i u\) at every endpoint by monotonicity of the list.
The fraction satisfies
\[
           \frac{1-vt_i}{\sigma_{i-1}/t_i+1-v}
                                       \ge\frac{1-vu}{i-v}.
\]
For \(t_i\le u\) this follows from \(\sigma_{i-1}\le(i-1)t_i\).
For \(t_i>u\), use \(\sigma_{i-1}\le r-(n-i+1)t_i\), which bounds the denominator above by \(i-v-(n-r/t_i)\).
Cross multiplication now just requires \(v t_i(i-v)\le n-vr\), true since \(v t_i\le1,\ i\le n,\ r\le1\).
A nonconstant list gives strict improvement already in the first factor at \(i=1\).

Summing for the constant list gives \(2\log c_n(r)\).
Each integrand for this list strictly decreases with \(r\), proving (1).
Equality at \(c_n\) requires \(r=1\) and a single block.
Equality in Jensen then gives \(C^*J^{-1}C=nI\), unchanged by undoing the real basis transformation.
All entries are bounded because \(J^{-1}\) is positive definite.
The adjoint entries give the same Gram matrix by traciality and reality, so the first identity applied to them proves the second one.

### Lists and lattices

For lists, take any used coordinate and let \(k\) be the dimension of the scalar span at this coordinate.
If \(k=n\), adding any other nonzero coordinate strictly increases the determinant of its positive definite Gram matrix.
If \(k<n\), the relations at the chosen coordinate are rational by C2404 (6).
Take a unimodular basis change putting an integral basis of the relations last, so just the first \(k\) vectors are independent there and the last \(n-k\) vanish there.
Calculate the Gram determinant with the last \(n-k\) first.
They contribute at least \(c_{n-k}\) by induction.
The remaining \(k\) residuals retain the chosen coordinate unchanged and contribute at least \(c_k\).
Now \(c_k c_{n-k}\ge c_n\), strictly for \(n\ge3\).
Indeed \(c_1=c_2=1\) and \(c_m^{1/m}\) decreases strictly from \(m=2\) onwards, since twice its logarithm has derivative \(-2/m-\log(1-1/m)<0\) for real \(m\ge2\) by integration of \(1/x\) from \(m-1\) to \(m\).
This proves the list assertions, starting with the scalar bound in each used coordinate for \(n=1\).

For (3), subtract nearest integral coefficients outside \(F\), a finite change by square summability.
Adjoin the result to the orthonormal family \(F\).
Its Gram determinant is exactly the sum in (3), so independence when this sum is positive gives the estimate.

Finally \(\Lambda_E\) lies in the real span and contains the integral lattice there.
Its nonzero elements have norm at least one by the size one bound.
Consequently its quotient by \(\mathbb Z[E]\) is finite by compactness of the closed unit cube, using the separation of representatives.
For a direct volume argument, if this quotient has order \(m\), multiplication by \(m\) embeds \(\Lambda_E\) as a subgroup of \(\mathbb Z[E]\) containing \(m\mathbb Z[E]\).
It thus has an integral basis of \(n\) vectors, obtained for example by projecting to one coordinate, taking a generator of the image and proceeding on the kernel.
A basis of \(\Lambda_E\) has covolume \(1/m\) by tiling a fundamental region for \(\mathbb Z[E]\) with \(m\) translates of a fundamental region for \(\Lambda_E\), up to a change of representatives and null sets.
Its squared covolume is the Gram determinant.
This proves (4).

## Current assessment

[Selected decision](#decision-reviewed-gram-flags)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T19:09 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Rank and size dependent Gram bounds, list extension, rounding, index and alternative hypotheses for C2416. |
| argument | [Argument](#argument) | Minimum increments of the regular rank, integral flags, projected Gram matrices and the comparison of the entropy integrals. |
| dependency | [C676](Yin_C_A0676_v1.md#decision-reviewed-heights) | Heights on the group and their restrictions. |
| dependency | [C2401](Yin_C_A2401_v1.md#decision-reviewed-two-nullities) | The ring at zero graph cost and its matrix operations. |
| dependency | [C692](Yin_C_A0692_v1.md#decision-reviewed-entropy-bound) | Metric test under the intersection condition, free extension case and extension of primitive lattice bases. |
| dependency | [C2415](Yin_C_A2415_v1.md#decision-reviewed-two-shared-inputs) | Alternative source of the metric test through size two. |
| dependency | [C2416](Yin_C_A2416_v1.md#decision-reviewed-gram-area) | The height estimate (6) and the scope of the assumptions in the two dimensional argument. |
| dependency | [C516](Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Logarithmic integrability for regular expressions. |
| dependency | [C675](Yin_C_A0675_v1.md#decision-reviewed-formal-compression) | Additivity of logarithms between supports. |
| dependency | [C837](Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Ordinary systems for scalar combinations of regular expressions. |
| dependency | [C476](Yin_C_A0476_v1.md#decision-reviewed-complex-ranks) | Ranks of the row combinations under embeddings. |
| dependency | [C2404](Yin_C_A2404_v1.md#decision-reviewed-varying-subgroups) | Rationality of relation spaces and the field argument for reduced bases. |

### Decision reviewed-gram-flags

| Field | Value |
| --- | --- |
| date | 2026-12-29T19:13 |
| status | proved |
| reason | The unique spaces of minimum incremental rank give integral coordinates for all blocks simultaneously. The height terms have positive weights after summation and the integral comparison minimizes the resulting expression at equal slopes. R2391 confirms the bounds and the equality implications, including the scope of C2416 under the alternative assumptions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Rank and size dependent Gram bounds, list extension, rounding, index and alternative hypotheses for C2416. |
| argument | [Argument](#argument) | Minimum increments of the regular rank, integral flags, projected Gram matrices and the comparison of the entropy integrals. |
| dependency | [C676](Yin_C_A0676_v1.md#decision-reviewed-heights) | Heights on the group and their restrictions. |
| dependency | [C2401](Yin_C_A2401_v1.md#decision-reviewed-two-nullities) | The ring at zero graph cost and its matrix operations. |
| dependency | [C692](Yin_C_A0692_v1.md#decision-reviewed-entropy-bound) | Metric test under the intersection condition, free extension case and extension of primitive lattice bases. |
| dependency | [C2415](Yin_C_A2415_v1.md#decision-reviewed-two-shared-inputs) | Alternative source of the metric test through size two. |
| dependency | [C2416](Yin_C_A2416_v1.md#decision-reviewed-gram-area) | The height estimate (6) and the scope of the assumptions in the two dimensional argument. |
| dependency | [C516](Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Logarithmic integrability for regular expressions. |
| dependency | [C675](Yin_C_A0675_v1.md#decision-reviewed-formal-compression) | Additivity of logarithms between supports. |
| dependency | [C837](Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Ordinary systems for scalar combinations of regular expressions. |
| dependency | [C476](Yin_C_A0476_v1.md#decision-reviewed-complex-ranks) | Ranks of the row combinations under embeddings. |
| dependency | [C2404](Yin_C_A2404_v1.md#decision-reviewed-varying-subgroups) | Rationality of relation spaces and the field argument for reduced bases. |
| review | [R2391](../audits/reviews/Yin_R_A2391_v1.md#finding) | Independent inspection of the full statement and proof, including the height hypotheses, flag, comparison, equality implications and arithmetic. |
