---
author: Yin
---

# A three-column signed Gram string must leave its common kernel

I obtained this obstruction for Yin on 29 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).
The three involutions in [C2242](Yin_C_A2242_v1.md#statement) could in principle generate a large group.
If the two moving terms preserve the common kernel, their mixed products act on orthogonal parts even after all powers of the surviving square.
Each part then needs only two involutions.

## Statement

Take the three-column selection (1) of [C2242](Yin_C_A2242_v1.md#two-moving-labels) and all the hypotheses of its [normal subgroup case](Yin_C_A2242_v1.md#a-normal-subgroup-carrying-the-fixed-coefficients), including either hypothesis on \(K\).
At any selected \(j\) use the order of its (2), relabeling the coefficient blocks as well.
Put
\[
  H=H_j,\quad T=T_j,\quad X=E_H T=A+B,\quad
  A=g B_1,\quad B=h B_2,\quad u=gK,\quad v=hK,\quad P=\pi_{\ker C}.
\]
Thus \(K\lhd H\), \(K\le H_\infty\), \(u\) has order four and \(u^2,uv,vu\) are the three surviving involutions.
Here \(A\) is a term of \(X\), while \(A_i=I-T_i\) denotes a matrix of the string.
Use left convolution, summed regular traces \(\mathrm t\) and logarithms of singular values omitting zero.

1. With \(R\) the least subgroup of [C2075](Yin_C_A2075_v1.md#a-subgroup-determined-by-a-positive-form),
   \[
        R(A_{j+1}^*A_{j+1}) K=H_{j+1}=H\cap\ker\chi_j,
        \qquad [H:H_{j+1}]=2.                                      \tag{1}
   \]
2. Necessarily
   \[
                    P X (I-P) X P\ne0 .                            \tag{2}
   \]
   In particular the other rows \(C\) cannot be zero.
   The common kernel is invariant under neither \(X\) nor \(X^*\).
   More generally (2) holds with \(P\) replaced by **any** \(Q\le P\) of the following kind.
   Take \(Q=\pi_{\ker D}\) with \(D\) a rectangular rational group-ring matrix over \(K\), with \(k\) inputs, and require \(D\in\mathcal I\) in [C2242 (5)](Yin_C_A2242_v1.md#errors-on-the-first-small-space).
   This condition concerns the first small spectral space of the string.
3. Suppose \(K\) is abelian.
   Choose such a \(Q\) of minimum trace, once for all selected levels.
   Write \(p=\mathrm t Q\).
   The closed ranges of
   \[
                         (I-Q)A Q,\qquad (I-Q)B Q                    \tag{3}
   \]
   coincide at each selected level.
   Their common dimension \(d\) satisfies
   \[
                   1\le d\le\min(p,k-p),\qquad 2\le p<k.            \tag{4}
   \]
   If \(d=p\) at any selected level, **every** element of \(H/K\) at that level has finite order dividing \(p\).
   In particular this requires \(4\mid p\).

These are restrictions on an infinite string.
They leave open the case of nonzero passage in (2), the general three-column question without normality, and the torsion-free determinant bounds.

## Argument

### Low spectral spaces after deleting coefficients

Use \(p_t=\mathbf1_{[0,e^{-t}]}(|A_0|)\) and the notation \(\mathcal I\) above.
A bounded row or matrix \(Y\) with \(k\) inputs belongs to \(\mathcal I\) if for some \(\delta>0\) it has norm at most \(e^{-\delta t}\) on subprojections of \(p_t\) losing \(o(1/t)\) in trace as \(t\to\infty\).
By [C2074](Yin_C_A2074_v1.md#consequence-of-unbounded-length) and [C2242](Yin_C_A2242_v1.md#errors-on-the-first-small-space), \(\mathrm t p_t\asymp 1/t\), \(I\notin\mathcal I\), and \(\mathcal I\) is closed under addition, stacking and bounded left multipliers.
We have \(A_j,I-X,C\in\mathcal I\).
By [C2242 (6)](Yin_C_A2242_v1.md#errors-on-the-first-small-space) we can cancel an injective left factor with finite logarithm.
More generally, \(D\in\mathcal I\) as in part 2 gives \(I-Q\in\mathcal I\), since rational matrices over \(K\) have finite logarithms by [the subgroup comparison in C2242](Yin_C_A2242_v1.md#groups-with-virtually-abelian-quotient).
In particular \(Q\ne0\).

Write \(S=I-T^2\).
It is positive injective and comparable to \(A_{j+1}^*A_{j+1}\) by the signed Gram equation.
Also \(S=(I+T)A_j\in\mathcal I\).
For \(K\le L\le H\) with \(E_L S\le c S\) for some finite \(c\), the restriction \(E_L S\) is positive injective by compression to the subgroup and then right coset decomposition.
It belongs to \(\mathcal I\) by the inequality
\[
                \|E_L S x\|^2\le c\|S\|\langle Sx,x\rangle .
\]
This applies to \(H\) by [C2075 (8)](Yin_C_A2075_v1.md#the-estimate-at-a-single-signed-square) and its (5).
By [C2242 (7)](Yin_C_A2242_v1.md#what-survives-compression) and bimodularity,
\[
           Q E_L S Q=Q E_L(I-X^2)Q.                                \tag{5}
\]
On \(Q\) this positive injective compression has logarithm \(-\infty\).
Indeed \(Q E_L S Q\in\mathcal I\) since \(I-Q\in\mathcal I\).
Intersect the good subprojections for these two matrices, then map by \(Q\).
This preserves dimension since \(Q\) is bounded below by \(1-e^{-\delta t}\) there for a common exponent.
On the image the compression has norm at most \(2e^{-\delta t}\) for large \(t\).
The positive spectral mass up to this bound is at least a constant times \(1/t\) by dimension comparison, giving the assertion by integration.

Here is the lifting observation we will use also for compressions having a kernel.
If \(Z\) is rational over the preimage in \(H\) of a finitely generated virtually abelian subgroup of \(H/K\), then \(Q Z Q\) has finite omitted-zero logarithm.
Indeed the rational matrix
\[
                        W=\begin{pmatrix}Z&D^*\\ D&0\end{pmatrix}
\]
has finite logarithm by the same subgroup comparison.
The upper coordinate of every vector of \(\ker W\) belongs to \(Q\) and to \(\ker(QZQ)\).
For the spectral space of \(|QZQ|\) on \((0,s]\), lift a vector \(x\) to
\[
                        (x,-(D^*)^\dagger (I-Q)Zx).
\]
Use the affiliated inverse between kernel complements with a bounded spectral truncation, restricting \(x\) to the preimage of the good input cut.
For fixed \(s\) one loses arbitrarily little dimension, bounded by the trace of the discarded cut as in [C2242](Yin_C_A2242_v1.md#what-survives-compression).
The output of \(W\) is then \((QZQx,0)\).
After projecting the lift off \(\ker W\) the upper coordinate still has norm at least \(\|x\|\) because \(x\perp\ker(QZQ)\).
This gives a closed image of the retained dimension on which the norm of \(W\) is at most \(s\).
Thus the mass of \(|QZQ|\) on \((0,s]\) is bounded by the corresponding mass for \(W\).
Integration proves the observation.

### The subgroup at the next level

Take \(L=R(A_{j+1}^*A_{j+1})K\).
It is a subgroup of \(H_{j+1}\) by [C2075 (5)](Yin_C_A2075_v1.md#the-iteration) and normality of \(K\) in \(H\).
We check the expectation bound needed in (5).
Put \(Y=A_{j+1}^*A_{j+1}\) and \(R_0=R(Y)\).
By [C2075 (1)–(2)](Yin_C_A2075_v1.md#a-subgroup-determined-by-a-positive-form), \(Y\le m E_{R_0}Y\le mc_0 Y\) for finite \(m,c_0\).
Applying \(E_L\) to the first inequality gives \(E_L Y\le m E_{R_0}Y\).
Comparability now gives \(E_L S\le c S\).

Use \(Q=P\) in (5).
If any of \(u^2,uv,vu\) is outside \(L/K\), at most two of these involutions survive.
The square \(v^2\) contributes zero after compression by C2242.
Hence the right side is \(P Z P\) for \(Z\) obtained from \(I-X^2\) by keeping just the identity and the surviving products.
Two involutions generate a virtually cyclic subgroup since their product generates a cyclic subgroup of index at most two.
The lifting observation contradicts the divergence in (5).
Thus all three involutions lie in \(L/K\).

They generate the even subgroup of \(H/K\).
Indeed \(u^{-1}=u^3\) and \(v^{-1}=uvu\) since \((uv)^2=1\).
Every even word can therefore be written in positive pairs, and \(v^2=(vu)u^{-2}(uv)\).
The containments \(L\le H_{j+1}\le H\cap\ker\chi_j\) now prove (1).

### Separating the mixed products

Suppose \(Q X (I-Q) X Q=0\).
Write \(M=Q A Q,\ N=Q B Q\).
Then
\[
                        (M+N)^2=Q X^2 Q .
\]
The right side is selfadjoint by (5) with \(L=H\).
The four products lie in four distinct cosets of \(K\), and the \(v^2\) part vanishes by \(Q\le P\) and [C2242 (3)](Yin_C_A2242_v1.md#a-normal-subgroup-carrying-the-fixed-coefficients).
Since the other three cosets are their own inverses, we have
\[
                 N^2=0,\qquad U=M^2=U^*,\qquad
                   MN=(MN)^*,\qquad NM=(NM)^* .                     \tag{6}
\]

Let \(E,F\) denote the closed ranges of \(N,N^*\).
They are orthogonal by \(N^2=0\).
By the last two identities, \(M E\subset F\) and \(M^*F\subset E\).
Consequently \(M^*M\) preserves \(E\), \(MM^*\) preserves \(F\), and \(U E\perp F\) because \(M(E^\perp)\subset F^\perp\).
Now \(U\) commutes with both \(M\) and \(M^*\), and
\[
              (MM^*)(M^*M)=(M^*M)(MM^*)=U^2 .
\]
Thus for \(n\ge0\), \(l=0,1\), \(x\in E,\ y\in F\),
\[
    \langle U^{2n+l}x,y\rangle
         =\langle U^l (M^*M)^n x,(MM^*)^n y\rangle=0 .
\]
The closed span \(E_\infty\) of all \(U^n E\) inside \(Q\) reduces \(U\) and is orthogonal to \(F\).
The selfadjoint product \(NM\) is supported on \(E\) and \(MN\) on \(F\).

On \(E_\infty\) the operator \(Q(I-X^2)Q\) agrees with \(Q(I-A^2-BA)Q\).
On its complement in \(Q\) it agrees with \(Q(I-A^2-AB)Q\).
Here each product of compressed terms equals the corresponding compressed product by equality of the four separate Fourier parts.
Each comparison operator reduces the indicated summand and has finite omitted-zero logarithm by lifting over two involutions.
The negative logarithmic integral in absolute value on a reducing summand, still omitting zero, is bounded by the same integral on the whole operator.
Adding the two bounds contradicts (5) with \(L=H\).
This proves (2) in the stated generality.

### An abelian coefficient group

Let \(K\) be abelian and \(F_0=\operatorname{Frac}(\mathbb Q K)\).
Any nonzero denominator is injective with finite logarithm by [C513](Yin_C_A0513_v1.md#statement), since \(K\) is torsion-free abelian and locally indicable.
Thus \(F_0\) sits in its affiliated algebra, with the involution given by inversion on \(K\).
Kernel and range projections of rational matrices over \(K\) are over \(F_0\) and their traces are their ordinary dimensions over \(F_0\).
Indeed Gaussian elimination over the field computes the affiliated rank by invertible row and column transformations.
For a matrix \(J\) of independent columns spanning the desired space, the projection is \(J(J^*J)^{-1}J^*\) since \(J^*J\) is injective.
In particular a minimum \(p\) exists and is a positive integer.

Use the vector space of rational group-ring rows with \(k\) entries over \(H\), modulo the rows belonging to \(\mathcal I\).
It is a left \(\mathbb Q H\)-module and has no \(\mathbb Q K\)-torsion by cancellation.
Extend scalars on the left from \(\mathbb Q K\) to \(F_0\).
The original module embeds, and multiplication by elements of \(H\) extends semilinearly by conjugation on \(F_0\) since \(K\) is normal.
Let \(\xi\) be the column of classes of the \(k\) coordinate rows and \(W_0\) the \(F_0\)-span of its entries.
For a matrix \(Z\) over \(F_0\) with \(k\) inputs,
\[
                         Z\xi=0\quad\Longleftrightarrow\quad ZQ=0.    \tag{7}
\]
Indeed \(D\xi=0\) for the matrix defining \(Q\), so \(Q\xi=\xi\) by field linear algebra.
Conversely if \(Z\xi=0\), clear denominators and stack the resulting rows with \(D\).
These rows belong to \(\mathcal I\) by the embedding, so minimality forces the kernel to remain \(Q\).
In particular \(\dim W_0=p\).

In this module \(\xi=A\xi+B\xi\).
The space of relations over \(F_0\) on the entries of \((I-Q)A\xi\) is the left nullspace of
\[
                         (I-Q)(g B_1 Q g^{-1}) .
\]
This follows from (7) by applying \(g^{-1}\) to any proposed relation.
Its column space has projection the closed range projection of \((I-Q)A Q\), since right multiplication by \(g^{-1}\) does not change that range.
The same reasoning applies to \(B\).
The two columns of module elements are negatives of each other and therefore have exactly the same relations.
This proves the range equality in (3).
Its dimension \(d\) is positive by (2), and the bounds \(d\le p,k-p\) follow from the input and output projections.

If \(d=p\), the entries of \((I-Q)A\xi\) span all of \(gW_0\), by their relation space and dimension.
Likewise for \(hW_0\).
Hence \(gW_0=hW_0\), and \(\xi=A\xi+B\xi\) implies \(W_0\subset gW_0\).
By dimension this is equality, so all of \(H=\langle K,g,h\rangle\) acts on \(W_0\).

For \(s\in H\), the group \(L_s=\langle K,s\rangle\) is locally indicable.
In fact let \(J\le L_s\) be nontrivial and finitely generated.
If its cyclic image modulo \(K\) is infinite or trivial the assertion is immediate.
If the image has finite order \(n>1\), put \(K'=J\cap K\) and choose \(x\in J\) lifting a generator.
Then \(K'\) is finitely generated by the usual coset rewriting, which uses the finitely many corrections from multiplying a coset representative by a generator.
It is free abelian and \(x^n\) is a nonidentity element fixed by conjugation by \(x\).
Sum the \(n\) conjugates of an integral linear form on \(K'\) nonzero on \(x^n\).
The resulting invariant form \(f\) extends to a rational character by sending \(x\) to \(f(x^n)/n\), as is checked on the normal forms \(y x^i\) for \(y\in K'\), \(0\le i<n\).
Its nonzero finitely generated image is infinite cyclic.

By C513 every nonzero scalar of \(\mathbb Q L_s\) is therefore injective with finite logarithm.
Consequently the translates of any nonzero vector of \(W_0\) by powers of \(s\) in distinct cosets of \(K\) are \(F_0\)-independent.
Indeed choose an original row representing the vector up to a nonzero denominator, absorb the conjugated denominators into the coefficients, and clear denominators once more.
A dependence would give a nonzero element of \(\mathbb Q L_s\) multiplying the row into \(\mathcal I\), which cancellation excludes.
So \(sK\) has finite order \(n\le p\).

In fact \(n\mid p\).
The span of \(1,s,\ldots,s^{n-1}\) over \(F_0\) in the affiliated algebra is closed under multiplication and is a division ring.
To see this, the powers are independent by clearing denominators and separating cosets, and every nonzero element is invertible in the affiliated algebra by the same clearing and C513.
Right multiplication by such an element is injective on the finite-dimensional left span and hence surjective, yielding its inverse in the span.
The semilinear action above gives \(W_0\) a left module over this ring since it satisfies the conjugation and power relations giving the multiplication table.
Taking a basis over the division ring proves the divisibility.
In particular \(4\mid p\) by \(u\) of order four.
This also excludes \(p=1\), since it would force \(d=p\), and proves (4).

## Current assessment

[Selected decision](#decision-reviewed-common-kernel)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T10:09 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact index, the nonzero passage for every indicated kernel and the range and dimension constraints over an abelian coefficient group. |
| argument | [Argument](#argument) | Restricting the positive form, lifting with a kernel, separating mixed products and localizing the space of relations. |
| dependency | [C2242](Yin_C_A2242_v1.md#decision-reviewed-common-coefficients) | Coset structure, estimates on the first small space, subgroup comparison and the compressed square. |
| dependency | [C2074](Yin_C_A2074_v1.md#decision-reviewed-repeated-gram) | Injectivity, Gram identities and spectral mass on the string. |
| dependency | [C2075](Yin_C_A2075_v1.md#decision-reviewed-subgroup-descent) | Descent, least subgroups, comparison under restriction and the character. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Division and logarithms for locally indicable groups. |

### Decision reviewed-common-kernel

| Field | Value |
| --- | --- |
| date | 2026-12-29T10:12 |
| status | proved |
| reason | The subgroup comparison retains all three involutions, and orthogonality at every power of the surviving square excludes invariance of the common kernel. The localized module gives the additional range and dimension constraints. R2270 independently checked the argument and its inputs at use. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact index, the nonzero passage for every indicated kernel and the range and dimension constraints over an abelian coefficient group. |
| argument | [Argument](#argument) | Restricting the positive form, lifting with a kernel, separating mixed products and localizing the space of relations. |
| dependency | [C2242](Yin_C_A2242_v1.md#decision-reviewed-common-coefficients) | Coset structure, estimates on the first small space, subgroup comparison and the compressed square. |
| dependency | [C2074](Yin_C_A2074_v1.md#decision-reviewed-repeated-gram) | Injectivity, Gram identities and spectral mass on the string. |
| dependency | [C2075](Yin_C_A2075_v1.md#decision-reviewed-subgroup-descent) | Descent, least subgroups, comparison under restriction and the character. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Division and logarithms for locally indicable groups. |
| review | [R2270](../audits/reviews/Yin_R_A2270_v1.md#finding) | Independent inspection of all three parts and the four dependency interfaces. |
