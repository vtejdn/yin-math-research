---
author: Yin
---
# A symmetric growth term obstructed by a single scalar inverse

Adding an inverse of \(1+x^2\) can enlarge the cone of sums of squares.
We use this change of order to rule out extension of a quadratic point.
The point will detect a single matrix entry that all points continuous at scale zero miss.

## Statement

Let \(A\) be the unital complex \(*\)-algebra with three selfadjoint generators \(x,y,b\) and relations
\[
          xy=yx,\qquad b(1+M)b=0,\qquad
          M=1+x^4y^2+x^2y^4-3x^2y^2 .
\]
Let \(H=1+x^2\) and let \(B\) be the [universal localization](Yin_C_A1064_v1.md#definition-of-the-extensions-and-continuity-at-scale-zero) adjoining \(H^{-1}\).
Write \(\chi\) for the character sending all three generators to zero and \(V_\chi\) for its [quadratic point](Yin_C_A1059_v1.md#recognition).

There exists a [scale invariant term](Yin_C_A1062_v1.md#the-limit-at-zero) \(w\) with
\[
             w(x)=w(y)=0,\qquad w(b)=1,\qquad
             w(F)=w(F^*)\in\mathbb Z_{\ge0}
\]
for every finite rectangular matrix \(F\) over \(A\).
Neither \(w\) as a scale invariant term nor \(V_\chi+w\) as a quadratic point extends to \(B\), even without requiring adjoint symmetry of an extension.
The same is true for the [iterated localization \(A_\infty\)](Yin_C_A1064_v1.md#the-extension-theorem) adjoining all inverses of \(I+Y^*Y\).

In fact every quadratic point on \(A\) continuous at scale zero gives \(b\) value zero.
Hence \(V_\chi+w\) lies outside the pointwise closure of these points and in particular of all bounded points.

### Growth from coefficients of finite rank

The construction applies more generally to any unital complex \(*\)-algebra with a unital \(*\)-homomorphism into \(\mathcal E(D)[t^{-1}]\), where \(D\) is a complex pre-Hilbert space, \(\mathcal E(D)\) is the algebra of endomorphisms admitting adjoints on \(D\), and \(t=t^*\) is central and formal.
Suppose every coefficient of a strictly negative power has finite rank.
Then [the dimension of the image modulo power series](#counting-the-negative-coefficients) in (4) defines an adjoint symmetric integer valued scale invariant term.

## Argument

### The single denominator

The polynomial \(M\) is the Motzkin polynomial.
The following identity is the commuting specialization of [Klep, Scheiderer and Volčič, arXiv v2, Example 3.2, p. 6](../literature/pdf/KSV23--arxiv-v2.pdf#page=6).
In the displayed decomposition of their noncommutative lift, the commutator vanishes for commuting \(x,y\).
Multiplying the remaining expression by \(H\) gives
\[
          H M=(1-x^2y^2)^2+y^2(x^3-x)^2+x^2(y^2-1)^2 .              \tag{1}
\]
For a direct check, expanding either side gives
\[
           1+x^2+x^6y^2+x^4y^4+x^2y^4-2x^4y^2-3x^2y^2 .
\]
Only this identity from that example is used.

In \(B\), \(H^{-1}\) is selfadjoint and commutes with \(x,y\).
It is a sum of hermitian squares since \(H^{-1}=(H^{-1})^*H H^{-1}\).
For each squared polynomial \(g^2\) on the right of (1), \(H^{-1}g^2=g^*H^{-1}g\) is then a sum of hermitian squares.
Thus \(M\) and
\[
                              -b^* b=b M b                             \tag{2}
\]
are sums of hermitian squares over \(B\).
In [the comparison of C1059](Yin_C_A1059_v1.md#definition-of-the-spectrum-of-finite-systems) use empty backgrounds, the identity substitution and the observations \(b,0\).
Equation (2) forces the value at \(b\) to be at most zero.
All values are nonnegative by comparison with the zero observation.
This works for either normalization, and in every unital \(*\)-algebra receiving \(A\) with \(H\) invertible.

Here \(H^*H=HH^*\ge1\) in the order of sums of squares already over \(A\).
By [C1064](Yin_C_A1064_v1.md#the-extension-theorem), every quadratic point continuous at scale zero extends to \(B\), so all such points give \(b\) value zero.
Every bounded point is continuous at scale zero by [C1059](Yin_C_A1059_v1.md#recognition).
The same vanishing holds throughout their pointwise closures.

### A positive functional with a negative value on the polynomial

We construct a complex linear functional \(\varphi\) on the commuting polynomial algebra \(\mathbb C[x,y]\), with \(x=x^*\), \(y=y^*\), such that
\[
 \varphi(1)=1,\qquad \varphi(M)=-1,\qquad
             \varphi(f^*f)>0\quad\text{for every nonzero }f .
\]
Through total degree six use moments invariant under exchanging \(x,y\), zero for any odd exponent, and
\[
 \varphi(x^2)=3,\qquad \varphi(x^4)=20,\qquad \varphi(x^6)=500,\qquad
 \varphi(x^2y^2)=1,\qquad \varphi(x^4y^2)=1/2 .
\]
These give the desired value on \(M\).
The Gram matrix on monomials of degree at most three splits into four blocks by parity.
The block for \(1,x^2,y^2\) has Schur complement
\(\left(\begin{smallmatrix}11&-8\\-8&11\end{smallmatrix}\right)\) at the entry for \(1\), and the block for \(xy\) is \(1\).
The block for \(x,x^3,xy^2\) and the one with \(x,y\) exchanged are both
\[
                         \begin{pmatrix}
                         3&20&1\\
                         20&500&1/2\\
                         1&1/2&1/2
                         \end{pmatrix}
\]
with positive leading principal minors \(3,1100,277/4\).
The Gram matrix is positive definite.

Inductively assume moments through degree \(2d\) make the Gram matrix through degree \(d\) positive definite.
Set all moments of degree \(2d+1\) to zero.
On the homogeneous part of degree \(2d+2\) use a common positive multiple of
\(f\mapsto\sum_{j=0}^{d+1}f(1,j)\).
This gives a positive definite diagonal block on the homogeneous monomials of degree \(d+1\), since a homogeneous polynomial of that degree vanishing at every \((1,j)\) is zero.
The mixed block with lower degrees is already fixed.
Taking the common multiple large enough makes the Schur complement at the old Gram matrix positive definite.
The resulting compatible moments give \(\varphi\) on all degrees.

### A representation on formal Laurent series

Put \(D=\mathbb C[x,y]\) with pre-Hilbert inner product
\(\langle f,g\rangle=\varphi(f^* g)\).
Use the \(*\)-algebra \(\mathcal E(D)\) of endomorphisms having adjoints on \(D\).
Multiplication by \(x,y\) gives commuting selfadjoint elements \(X,Y\) in this algebra.
Let \(p\) be the orthogonal projection \(p f=\varphi(f)1\).
Then \(p M(X,Y) p=-p\).

Take a central formal parameter \(t=t^*\).
The substitutions
\[
                       x\mapsto X,\qquad y\mapsto Y,\qquad
                       b\mapsto t^{-1}p                              \tag{3}
\]
give a unital \(*\)-homomorphism into polynomials in \(t^{-1}\) with these endomorphism coefficients.
The second defining relation holds by the projection identity.
Each coefficient of \(t^{-j}\) for \(j>0\) has finite rank, since each contributing word contains \(p\).
This remains true for matrix coefficients acting between finite sums of copies of \(D\).
No completion of \(D\) or assertion of selfadjointness on a Hilbert space is needed.

### Counting the negative coefficients

For the next two sections allow any homomorphism in [the general construction](#growth-from-coefficients-of-finite-rank), including (3).
For a width \(n\), let \(L_n=D^n[[t]]\) be the vector space of formal power series and \(D^n((t))\) its Laurent series space with finitely many negative powers.
Write \(F\) also for its image under the chosen homomorphism.
For \(F\) of size \(m\) by \(n\) put
\[
 E_F=\{\xi\in L_n:F\xi\in L_m\},\qquad
                w(F)=\dim_{\mathbb C}(L_n/E_F).                      \tag{4}
\]
This counts the dimension of the image of \(L_n\) in \(D^m((t))/L_m\) under \(F\).
More explicitly, if \(F=\sum_{j=0}^d t^{-j}F_j\), put \(F_j=0\) for \(j>d\).
Only the first \(d\) input coefficients contribute to the negative powers.
The matrix taking them in ascending order to the coefficients of \(t^{-1},\ldots,t^{-d}\) is
\[
               \mathcal H(F)=(F_{i+j+1})_{0\le i,j<d}.
\]
It has finite rank by the coefficient property above, and \(w(F)\) is that rank.
The formula also covers \(d=0\) with an empty matrix.
Using the same \(d\) for \(F^*\) gives \(\mathcal H(F^*)=\mathcal H(F)^*\).
A finite rank map having an adjoint on these pre-Hilbert spaces has the same rank as that adjoint, since the kernel of the adjoint is the orthogonal complement of the finite-dimensional image.
Thus \(w\) has adjoint symmetry.

Formula (4) gives additivity for direct sums, zero on zero maps, and invariance under nonzero scalar multiples.
Constant endomorphisms have no negative powers, giving \(w(1)=0\).
In (3) we have \(w(x)=w(y)=0\).
For \(b\) the matrix \(\mathcal H(b)\) is \(p\), so \(w(b)=1\).

### Why the comparison holds

On Laurent series use the formal inner product
\[
 \left\langle\sum_i t^i \xi_i,\sum_j t^j\eta_j\right\rangle
                =\sum_k t^k\sum_{i+j=k}\langle\xi_i,\eta_j\rangle .
\]
Each inner sum is finite because the indices are bounded below.
Adjoints in \(\mathcal E(D)[t^{-1}]\) respect this pairing since \(t=t^*\).
If a nonzero series starts at \(t^u\), its squared norm starts at \(t^{2u}\) with strictly positive real coefficient.
Consequently a finite sum of squared norms has no negative powers exactly when every vector in that sum has no negative powers.

Use matrices \(S,C,T,D_0,Z\) over the given algebra satisfying the two quadratic comparisons
\[
           C^* C\le Z^*D_0^*D_0 Z,\qquad
           Z^*(I+T^*T) Z\le I+S^*S ,
\]
where the differences are sums of hermitian squares.
For \(\xi\in E_S\), both \(\xi\) and \(S\xi\) are regular power series.
The second inequality expresses the sum of their squared norms as the sum of those of \(Z\xi,TZ\xi\) and of the vectors from the square witnesses.
It follows that \(Z\xi\in E_T\).
If \(Z\xi\in E_{D_0}\) as well, the first inequality similarly gives \(\xi\in E_C\).

The map \(E_S\rightarrow E_T/(E_T\cap E_{D_0})\) induced by \(Z\) therefore has kernel contained in \(E_S\cap E_C\).
Since \(E_{\binom S C}=E_S\cap E_C\), taking dimensions gives
\[
 \begin{aligned}
     w(C\mid S)&=\dim_{\mathbb C}\big(E_S/(E_S\cap E_C)\big)\\
               &\le \dim_{\mathbb C}\big(E_T/(E_T\cap E_{D_0})\big)
                =w(D_0\mid T).
 \end{aligned}
\]
This proves the required comparison.
Returning to (3), [C1062](Yin_C_A1062_v1.md#the-limit-at-zero) shows that \(V_\chi+w\) is a quadratic point.
Its value at \(b\) is \(1\), so (2) excludes every asserted extension and approximation.

## Current assessment

[Selected decision](#decision-reviewed-single-inverse)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-21T10:57 |
| status | open |
| reason | The proposed example separates adjoint symmetry of a growth term from extension over a scalar inverse. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The finitely presented algebra, both extension obstructions, failure of pointwise approximation and general construction of symmetric integer terms. |
| argument | [Argument](#argument) | One denominator, the explicit positive functional, the formal Laurent representation, finite ranks and comparison by codimensions. |
| dependency | [KSV23](#the-single-denominator) | ArXiv v2, Example 3.2 on p. 6, for the Motzkin polynomial and the commuting specialization in (1), verified directly here. |
| dependency | [C1059](Yin_C_A1059_v1.md#recognition) | Formula for the character point and continuity at zero of every bounded point. |
| dependency | [C1062](Yin_C_A1062_v1.md#the-limit-at-zero) | Adding a scale invariant term to the continuous point of the character gives a quadratic point. |
| dependency | [C1064](Yin_C_A1064_v1.md#the-extension-theorem) | The two universal localizations and extension of continuous points over the single denominator. |

### Decision reviewed-single-inverse

| Field | Value |
| --- | --- |
| date | 2026-12-21T11:01 |
| status | proved |
| reason | The explicit moments and the dimension of the negative coefficients give a symmetric integer term. After inversion a sum of squares forces the generator it detects to have value zero. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The finitely presented algebra, both extension obstructions, failure of pointwise approximation and general construction of symmetric integer terms. |
| argument | [Argument](#argument) | One denominator, the explicit positive functional, the formal Laurent representation, finite ranks and comparison by codimensions. |
| dependency | [KSV23](#the-single-denominator) | ArXiv v2, Example 3.2 on p. 6, for the Motzkin polynomial and the commuting specialization in (1), verified directly here. |
| dependency | [C1059](Yin_C_A1059_v1.md#recognition) | Formula for the character point and continuity at zero of every bounded point. |
| dependency | [C1062](Yin_C_A1062_v1.md#the-limit-at-zero) | Adding a scale invariant term to the continuous point of the character gives a quadratic point. |
| dependency | [C1064](Yin_C_A1064_v1.md#the-extension-theorem) | The two universal localizations and extension of continuous points over the single denominator. |
| review | [R1027](../audits/reviews/Yin_R_A1027_v1.md#finding) | The finite presentation, growth construction, both extension obstructions, failure of approximation, KSV23 identity and remaining inputs. |
