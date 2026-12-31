---
author: Yin
---

# Arbitrarily late failure of rationality on the divergent matrix itself

For [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#route), we test whether finitely many of the rationality conditions in [C2668](Yin_C_A2668_v1.md#trace-polynomials-and-rationality) can suffice together with Taylor integrality at every site count.
The single Gram matrix below gives both the divergence and a prescribed first failure, including when the functions are formed with the shift used for the series in that claim.

## Statement

For every \(j\ge1\) set \(L=2^j\) and \(h=2L\).
There is a finitely presented group \(G\) whose nontrivial torsion elements all have order two, with an action of the cyclic group \(A\) of order \(L\) by automorphisms.
Write \(\mathcal R=(\mathbb ZG)^A\).
With the regular trace summed on matrix diagonals, form \(R_m\) for the left convolution of any square matrix as in [C2669](Yin_C_A2669_v1.md#statement).

1. On all square matrices over \(\mathcal R\), every \(R_m\) has integral Taylor coefficients and \(R_m\) is rational whenever \(h\nmid m\).
   These conclusions hold also over the polynomial coefficient rings with independent variables on label orbits and matrix positions.
2. There is an injective positive \(B\in M_L(\mathcal R)\), an integral Gram matrix over \(\mathbb ZG\), with
   \[
        \mathrm{Tr}_G\mathbf 1_{(0,e^{-t}]}(B)\ge a_0 L t^{-1+10^{-10}}
                  \quad(t\text{ sufficiently large}),\qquad
                   \mathcal P_G(B)=-\infty .                          \tag{1}
   \]
   Here \(a_0>0\) is independent of \(j\), with the starting scale allowed to depend on \(j\).
   For **each** of
   \[
             B,\qquad B^2,\qquad cI-B^*B,\qquad
             c=\max(2,\|B\|_{\ell^1}^2)
   \]
   the first nonrational site function is \(R_h\).
   It has order \(1/2\) at a positive point, meaning that its square has a simple zero there.
   The norm sums absolute coefficients over all entries.
3. There is also a positive matrix in \(M_L(\mathcal R)\) of trace rank \(1/2\).

Thus no fixed finite collection of site rationality tests on the entire ring, together with all the Taylor tests there, rules out divergence when the order and norm are unrestricted.
The groups have torsion, and the matrix orders in the construction grow.

## Argument

### The input and the lower tail

Use [C1114](Yin_C_A1114_v1.md#statement) for the finitely presented group \(\Gamma\) and its positive injective \(X=x^*x\) with the lower tail there.
Let \(F\) be elementary abelian of order \(h\) and put
\[
           J=\Gamma\times F,\qquad
           G=\left(*_{i\in A}J_i\right)\times\mathbb Z^A .
\]
This is finitely presented.
Use the regular permutation action of \(A\) on the two sets of factors.
Every finite subgroup of \(J\) is elementary abelian of exponent dividing two, and the same holds for \(G\) by [C2669](Yin_C_A2669_v1.md#finite-subgroups-and-the-combined-action).
If \(h\nmid m\), every power of two dividing \(m\) divides \(L\), so the first assertion follows from both tests of C2669.
For \(m=h\) the exponent there is two since \(F\le J\).

Let \(U=\sum_{f\in F}f\).
Take the scalar-block matrix \(V=(z_i^b)_{i,b}\) of [C2670](Yin_C_A2670_v1.md#statement) with columns numbered from zero.
For an integer \(M\ge1\) put
\[
 N=2M+hM^2,\qquad E=\operatorname{diag}(N,1,\ldots,1),\qquad
 Y=X(I+N U),\qquad B=E V^*\operatorname{diag}(Y_i)V E .             \tag{2}
\]
The two factors of \(Y\) commute and \(I+NU=(I+MU)^2\) is boundedly invertible.
Thus \(Y\) is the Gram of \(x(I+MU)\), giving an integral Gram factor for \(B\) by right multiplication of the diagonal factors by \(VE\).
The entries of \(B\) are invariant, and \(B\) is injective by C2670.
Applying that claim instead to \(U\), without \(E\), gives rank \(L/h=1/2\), since \(U/h\) is a projection of trace \(1/h\).

Put \(K=VE\), \(D=\operatorname{diag}(X_i)\), so \(B\le(1+Nh)K^*DK\).
For \(s>0\), let \(p=\mathbf 1_{(0,s]}(D)\).
The kernel of \((I-p)K\) has trace dimension at least \(\mathrm{Tr}_G p\) since the range is in \(1-p\).
On this kernel the quadratic form of \(B\) is at most \((1+Nh)\|K\|^2s\) times the squared norm.
Projection to the spectral subspace of \(B\) up to this bound is injective on the kernel, since a nonzero vector strictly above the bound has strictly larger Rayleigh quotient.
This proves the lower comparison with \(\mathrm{Tr}_G p=L\tau_\Gamma(\mathbf 1_{(0,s]}(X))\).
Use \(s=e^{-t}/((1+Nh)\|K\|^2)\).
The additive change in \(t\) is at most \(t\) for all sufficiently large \(t\) for each construction, proving (1) with a common constant by C1114.
Integration in \(t\) gives the divergence.

### The two largest coefficients

Consider \(B_0=N^{-3}B\) as \(M\to\infty\) for fixed \(j\).
The supports lie in a fixed finite set and there is coefficientwise convergence to a matrix with only the \((0,0)\) entry nonzero, equal to
\[
                             W=\sum_i X_i U_i .
\]
Indeed \(E/N\) tends to the projection on column zero and \(Y/N\to XU\).
The squares have the corresponding convergence to \(W^2\) in that entry.

Write \(X(g)\) and \(X^2(g)\) for the coefficients on \(\Gamma\), with \(a=X(1)>0\) and \(b=X^2(1)>0\).
For \(g\ne1\),
\[
                            |X(g)|<a,\qquad |X^2(g)|<b.
\]
Both two-site compressions are strictly positive definite by positivity and injectivity.
In particular \(W\) has identity coefficient \(La\), with largest absolute nonidentity coefficient \(a\), attained positively exactly on \(\bigcup_i(F_i\setminus\{1\})\).
The identity coefficient of \(W^2\) is \(Lhb+L(L-1)a^2\).
At a nonidentity \((g,f)\) in \(J_i\) its coefficient is
\[
                         hX^2(g)+2(L-1)aX(g).
\]
Here the first contribution uses \(U_i^2=hU_i\) and the other uses an identity syllable from a different factor.
A reduced two-syllable term from different factors has absolute coefficient at most \(a^2\) by uniqueness of the syllables.
There are no other terms.
Consequently the largest absolute nonidentity coefficient of \(W^2\) is \(hb+2(L-1)a^2\), again attained positively exactly on that same union.

For both \(B\) and \(B^2\), choose the same sufficiently large \(M\).
The maximal diagonal coefficient \(d\) is attained exactly at index zero, and the largest absolute off-diagonal entry between distinct sites is \(e>0\), attained positively exactly between sites at index zero with difference in \(\bigcup_i(F_i\setminus\{1\})\).
The numbers \(d,e\) are taken separately for each matrix.
The strict gaps survive by finite support and the positive scalar rescalings.
Equality of the indicated coefficients within each \(F_i\) follows from the automorphisms of \(F_i\) permuting its nonidentity elements transitively and fixing all other factors and the torus.
Across \(i\) use the \(A\)-action.

### The order at the first exceptional count

Every principal submatrix on \(s\le h\) sites has largest eigenvalue at most \(d+(s-1)e\), by the absolute row sums.
Equality at \(\lambda=d+(h-1)e\) requires \(s=h\).
In an eigenvector at this value, a coordinate of maximal modulus forces equality in the row bound and every other coordinate to have this same modulus since \(e>0\).
Thus all indices are zero and all distinct differences lie in the stated union.
Right translate one group coordinate to the identity.
Two nonidentity coordinates in different factors would have a difference of syllable length two.
Hence the group coordinates form exactly one \(F_i\).
Conversely such a section has constant diagonal \(d\), constant off-diagonal \(e\) and simple eigenvalue \(\lambda\).
The \(L\) classes of sections are distinct and each has right stabilizer of order \(h\).

In the product (1) of [C2668](Yin_C_A2668_v1.md#trace-polynomials-and-rationality), only those full sections therefore contribute at \(1/\lambda\).
All are connected.
The order there is \(L/h=1/2\) for each of the two matrices, using its own \(\lambda\).
For the shifted matrix use the value for \(B^2\).
On every section the eigenvalues are reflected by \(s\mapsto c-s\).
Moreover \(c>\|B\|^2\), since the operator norm of \(B\) is bounded by the Euclidean norm of the list of coefficient sums in absolute value for the individual entries, strictly smaller than their sum as there are at least two nonzero entries by injectivity and \(L\ge2\).
The same connected sections therefore give order \(1/2\) at \(1/(c-\lambda)>0\), with no other contribution.
A rational function cannot have that order.
This proves the first failure simultaneously with (1).

## Current assessment

[Selected decision](#decision-reviewed-first-exception)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T04:36 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A divergent injective Gram matrix with first nonrational site function at twice its order for the matrix, its square and the reflected square. The universal tests before that count and the half rank. |
| argument | [Argument](#argument) | The lower tail on every copy and a strict coefficient gap selecting exactly the subgroup sections on the same matrix. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Finitely presented group with elementary abelian finite subgroups and a positive injective scalar Gram with the stated lower tail. |
| dependency | [C2668](Yin_C_A2668_v1.md#decision-reviewed-site-denominators) | Sections with right translation stabilizers in product (1). |
| dependency | [C2669](Yin_C_A2669_v1.md#decision-reviewed-orbit-orders) | Both universal tests, the power at the first exceptional count and finite subgroups of the permuted product. |
| dependency | [C2670](Yin_C_A2670_v1.md#decision-reviewed-support-corrections) | Invariant congruence, rank and injectivity. |

### Decision reviewed-first-exception

| Field | Value |
| --- | --- |
| date | 2026-12-31T04:40 |
| status | proved |
| reason | One parameter preserves both strict coefficient gaps, the lower comparison and the orbit symmetries. The isolated review confirmed the common constant with a varying starting scale and the order in all three functions on the very same matrix. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A divergent injective Gram matrix with first nonrational site function at twice its order for the matrix, its square and the reflected square. The universal tests before that count and the half rank. |
| argument | [Argument](#argument) | The lower tail on every copy and a strict coefficient gap selecting exactly the subgroup sections on the same matrix. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Finitely presented group with elementary abelian finite subgroups and a positive injective scalar Gram with the stated lower tail. |
| dependency | [C2668](Yin_C_A2668_v1.md#decision-reviewed-site-denominators) | Sections with right translation stabilizers in product (1). |
| dependency | [C2669](Yin_C_A2669_v1.md#decision-reviewed-orbit-orders) | Both universal tests, the power at the first exceptional count and finite subgroups of the permuted product. |
| dependency | [C2670](Yin_C_A2670_v1.md#decision-reviewed-support-corrections) | Invariant congruence, rank and injectivity. |
| review | [R2653](../audits/reviews/Yin_R_A2653_v1.md#finding) | Independent review of all three assertions, the growth qualification and the uses of the four fixed inputs. |
