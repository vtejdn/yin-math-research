---
author: Yin
---

# All local matrix prices can agree arbitrarily closely with the determinant loss unchanged

I studied the two-site specialization of arithmetic tensor geometry on 1 January 2027 UTC for Yin on [S49](../strategies/Yin_S_A0049.md) for [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract).
The slope comparison below uses the same matrices at all primes and scales.
It can lose all the relevant information if one first takes a uniform limit of the values.
The examples realizing this loss are actual integral frames for the given convolution, even with a unit coefficient in every input column.

## Statement

### A slope of the local prices

Use the regular trace summed on matrix diagonals.
Let \(B\in M_n(\mathbb ZG)\) for a discrete group \(G\), with \(n\ge1\), and let \(\mathcal P(B)\) be the integral of the logarithm on its positive singular spectrum, omitting zero.
In a [C1203](Yin_C_A1203_v1.md#two-finite-lists-of-columns) test take a nonempty finite list of pairs \(v_i,w_i\in(\mathbb ZG)^n\) with \(v_i\ne0\) and use
\[
  \sum_i v_i v_i^*=cI_n,\qquad
  d_i=\|v_i\|_2^2,\qquad e_i=\|Bv_i\|_2^2+\|v_i-B^*w_i\|_2^2 .
                                                                  \tag{1}
\]
Here \(c\) is a positive integer and the norms use all the coefficients.
The positive integers \(d_i,e_i\) give two ordinary diagonal matrices
\[
              P=\bigoplus_i d_i I_{d_i},\qquad Q=\bigoplus_i e_i I_{d_i},
              \qquad r=nc=\sum_i d_i .
\]
They are direct sums of the two one-column Gram matrices, with the same multiplicities on both sides.

For a nonsingular integer matrix \(M\) of size \(r\) let \(b_{p,j}(M)\) be the valuations of its elementary divisors at \(p\), including zeros.
At distance one, subtract the geometric price \(\log r\) from the local matrix price and write
\[
 L_{p,M}(u)=\log\left(r^{-1}\sum_{j=1}^r p^{-u b_{p,j}(M)}\right),
 \qquad F_p(u)=L_{p,P}(u)-L_{p,Q}(u),\qquad u\ge0 .
\]
The value at zero is by continuity.
Then the frame value and its infimum are
\[
      A=\frac1{2c}\sum_i d_i\log\frac{e_i}{d_i}
         =\frac n2\sum_p F'_p(0),\qquad
      \mathcal P(B)=\inf A .                                        \tag{2}
\]
The slope formula also holds for the general block tests in [C1203 (4)–(7)](Yin_C_A1203_v1.md#the-rank-losses-at-the-primes), with \(P,Q\) the respective direct sums over the blocks, \(r\) their common size and \(A\) the corresponding log determinant ratio divided by \(2c\).

### Agreement of the prices without a slope estimate

Suppose now that \(G\) is infinite and \(B=B^*\).
Fix any finite set \(\Pi\) of primes, any integer \(h\ge1\), \(0\le\alpha<1\) and any \(\eta>0\).
The infimum in (2) is unchanged if all of the following are imposed together on (1).

1. Each \(v_i\) has at least one coefficient \(1\) or \(-1\).
   The integers \(d_i,e_i\) in each pair have exactly the same prime divisors, all outside \(\Pi\).
   At each prime there is a pair with both entries units.
2. All nonzero valuations in the pairs are at least \(h\).
   At each prime and each precision \(1\le a\le h\) the kernels of \(P,Q\) modulo \(p^a\) coincide in the displayed coordinates.
3. With the convention \(u^0=1\),
   \[
         \sum_p\sup_{u>0}
           \frac{|F_p(u)|}{\min(1,u^\alpha)}<\eta .                  \tag{3}
   \]
   One can also prescribe any \(u_0>0\) and require
   \[
               \sum_p\sup_{u\ge u_0}|F'_p(u)|<\eta .                 \tag{4}
   \]

More precisely, one first approximates a given frame value to any desired accuracy.
Thereafter the frame value and even the separate values \(F'_p(0)\) stay fixed, with a fixed finite set of primes involved, as \(h\) increases and \(\eta\) decreases.
There is no bound here on the sizes or heights of the new frames.
In contrast, (3) at \(\alpha=1\) would give \(|A|\le n\eta/2\).

## Argument

### What is used from the tensor papers

The matrix calculation comes from [OpenAI, simultaneous adelic comparison, p. 3](../literature/pdf/Ope26v.pdf#page=3) and [the arithmetic tensor curve I, Example 3.2, p. 25](../literature/pdf/Ope26af--atc-2026-12-30.pdf#page=25).
The latter uses unit distance and the absolute value \(|p|_p=p^{-1}\).
Row and column operations invertible over the valuation ring in both directions preserve the local price.
On a diagonal matrix the blocks are scalars with prices \(-u b_{p,j}\log p\).
The direct sum takes the logarithm of the sum of their exponentials, since the width is one.
Over the field, rank gives the geometric price.
This explains the formula for \(L\).
The proof below works directly with this explicit expression and needs no existence, extension or comparison theorem for general tensor prices.

The derivative at zero is
\[
          L'_{p,M}(0)=-\frac{\log p}{r}\sum_j b_{p,j}(M)
                     =-\frac{\log p}{r}v_p(\det M).
\]
Only primes dividing the two determinants contribute.
Thus \(n\sum_p F'_p(0)/2=\log(\det Q/\det P)/(2c)\) for positive Gram determinants.
This proves both slope identities, and C1203 (2) gives the infimum.
For diagonal matrices use the entries directly, as the order of the elementary valuations at a prime does not affect the price.

### Unit coefficients and any prescribed finite set of primes

Write \(f_j\) for the \(j\)-th group-ring coordinate column and \(K_j=\|B f_j\|_2^2\).
A fresh right translate of a finite list can avoid any given finite set of group coordinates, since the forbidden translations form a finite set.
Right translation also commutes with the left matrix action.
For a pair \(v=f_j g,\ w=l f_j g'\), choose the translates so that the supports of \(v\) and \(B^*w\) are disjoint.
The values in (1) are
\[
                    1,\qquad E_j(l)=1+K_j(1+l^2).
\]
Here selfadjointness equates the squared norms of \(B^*f_j\) and \(Bf_j\).
Since \(E_j(0)=1+K_j\) and \(E_j(1)=1+2K_j\) are coprime, the Chinese remainder theorem gives an integer \(l_j\) with \(E_j(l_j)\) a unit at all primes in \(\Pi\).
Choose \(m_j\) by the same rule with the primes of \(E_j(l_j)\) adjoined to \(\Pi\).

For every original pair, take both signs in
\[
       (K v_i,K w_i)\ \pm\ (f_j g,l_j f_j g')
                       \qquad(1\le j\le n).
\]
Here \(K\) runs through positive multiples of \(\prod_{p\in\Pi}p\).
Choose the two translates separately, disjoint from the original terms in all three norms and in the input column, and with the preceding disjointness for the added pair.
Each resulting input has a unit coefficient.
The new squared norms are \(K^2d_i+1,\ K^2e_i+E_j(l_j)\), both units at \(\Pi\).
For a list of length \(s\) the frame constant becomes \(2nK^2 c+2s\), because the signs cancel the mixed terms in the group ring.
The frame value tends to the given one by dividing numerator and denominator by \(2nK^2\).

Repeat this new frame sufficiently many times and add the two coordinate frames with choices \(l_j,m_j\) at each \(j\).
They each contribute \(I_n\) to the frame sum and a fixed finite numerator, so the change can be arbitrarily small.
For every prime at least one of the two choices at each \(j\) gives a pair of units.
Fix the resulting frame and again use the notation of (1).
Write \(\theta_i=d_i/(nc)\) and let \(\mathcal S\) be the primes of all the \(d_i e_i\).
For \(p\in\mathcal S\) put \(a_i=v_p(d_i),\ b_i=v_p(e_i)\), with the prime understood, and
\[
                    \rho_p=\sum_{i:\,a_i+b_i=0}\theta_i>0 .
\]

### Keeping the prime contributions fixed

For an integer \(m\ge h\), let \(N_i=(d_i e_i)^m\).
For each \(i\) take \(N_i\) right translates of the pair on disjoint group coordinates, enforcing disjointness also for the images and residuals used in (1).
Use the same signed sum on both columns of the pair.
For the signs take the first \(N_i\) columns of a square sign matrix of order \(s_i\) with orthogonal columns, where \(s_i\) is the smallest power of two at least \(N_i\).
Such matrices are tensor powers of the two by two matrix with rows \((1,1),(1,-1)\), including the scalar at power zero.
Each of the \(s_i\) rows specifies a new pair.
The unit coefficient persists, the squared norms become \(N_i d_i,N_i e_i\), and the sum of input outer products is \(s_i N_i v_i v_i^*\).
Indeed every cross term vanishes by orthogonality and \((v_i g)(v_i g)^*=v_i v_i^*\).

Take a common multiple \(D\) of the \(s_i N_i\) and repeat each collection \(D/(s_i N_i)\) times.
The frame constant is now \(Dc\), and the total fraction of diagonal coordinates with index of origin \(i\) is still \(\theta_i\).
At \(p\) the two valuations for that fraction are
\[
             m(a_i+b_i)+a_i,\qquad m(a_i+b_i)+b_i .                \tag{5}
\]
Their difference stays fixed, proving the assertion on every slope in (2).
Both are zero or both at least \(m\), giving the asserted divisibilities and equality of kernels.

For \(p\in\mathcal S\) the two sums inside the logarithms are at least \(\rho_p\).
For \(s=u(a_i+b_i)\log p\), the absolute difference of the two exponential terms for (5) is at most \(s e^{-ms}\).
Consequently the new difference \(F_p\) satisfies
\[
        |F_p(u)|\le\rho_p^{-1}\min\left\{(em)^{-1},
                             u\log p\sum_i\theta_i(a_i+b_i)\right\},
\]
where \(e\) in \(em\) is the base of natural logarithms.
For \(u\le1\) take the geometric mean of the two bounds with weights \(1-\alpha,\alpha\), and for \(u\ge1\) take the first.
Summing over the fixed finite set proves (3).
On \(u\ge u_0\) each nonconstant exponential term has derivative bounded by
\[
          (m+1)(a_i+b_i)\log p\ \exp(-m u_0(a_i+b_i)\log p),
\]
which tends to zero.
Division by \(\rho_p\) bounds the effect of differentiating the logarithm.
This proves (4), also when \(\mathcal S\) is empty.
At \(\alpha=1\) take the right derivative in (3) and apply (2).

### Scope for the two lower bounds

For an arbitrary integral square \(T\), take \(B=T^*T\), with total absolute coefficient sum at most \(\|T\|_1^2\).
Then \(\mathcal P(B)=2\mathcal P(T)\), including divergence.
If needed, take \(G\times\mathbb Z\) with coefficients on the original subgroup.
The restriction to each right coset is a copy of the original action and the trace at the identity is unchanged.
Both operations preserve torsion-freeness of the ambient group when it is assumed.
Thus the restricted infima still test the individual and uniform questions on that class.
The construction does not exclude estimates using an error proportional to \(u\), additional restrictions on which frames are needed, or comparisons with controlled heights.

## Current assessment

[Selected decision](#decision-reviewed-prices)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-01T03:57 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Slope identity, preservation of the infimum under simultaneous restrictions, and limits of value estimates for the two torsion-free questions. |
| argument | [Argument](#argument) | Direct sums of ordinary Gram matrices, coordinate perturbations, signed right translates, and the zero-scale derivative. |
| dependency | [C1203](Yin_C_A1203_v1.md#decision-reviewed-integral-frames) | The integral frame identity (2) and the formulation of its block version (4)–(7). |
| support | [Ope26v](../literature/pdf/Ope26v.pdf#page=3) | The two-site price in the paragraph on rank and height. |
| support | [Ope26af](../literature/pdf/Ope26af--atc-2026-12-30.pdf#page=25) | The distance and valuation conventions of Example 3.2. |

### Decision reviewed-prices

| Field | Value |
| --- | --- |
| date | 2027-01-01T04:01 |
| status | proved |
| reason | The slope uses the summed trace and local losses with opposite signs in the two Gram matrices. Uniform control of their price differences below the linear exponent leaves the entire infimum unchanged. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Slope identity, preservation of the infimum under simultaneous restrictions, and limits of value estimates for the two torsion-free questions. |
| argument | [Argument](#argument) | Direct sums of ordinary Gram matrices, coordinate perturbations, signed right translates, and the zero-scale derivative. |
| dependency | [C1203](Yin_C_A1203_v1.md#decision-reviewed-integral-frames) | The integral frame identity (2) and the formulation of its block version (4)–(7). |
| support | [Ope26v](../literature/pdf/Ope26v.pdf#page=3) | The two-site price in the paragraph on rank and height. |
| support | [Ope26af](../literature/pdf/Ope26af--atc-2026-12-30.pdf#page=25) | The distance and valuation conventions of Example 3.2. |
| support | [Ope26v after Corollary 2.2](../literature/pdf/Ope26v.pdf#page=14) | The single-matrix first-order loss is the negative of the derivative of the centered local price used here. |
| review | [R2857](../audits/reviews/Yin_R_A2857_v1.md#finding) | The full proof, order of the approximations, normalization, source comparison and application of the frame formula. |
