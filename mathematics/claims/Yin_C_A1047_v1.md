---
author: Yin
---

# A first-order criterion and two increasing limits for the maximal scalar lift

A derivation of the coefficient field tests whether a matrix rank can be increased while preserving the original field.
The first-order test must be made on every matrix, including the matrices of earlier variations.
With this quantifier a single derivation suffices.
It may be chosen before the algebra or the rank is given.

## Statement

### Two limits

Let \(L/k\) be any field extension of characteristic zero, \(K\) the relative algebraic closure of \(k\) in \(L\), \(R\) a unital \(k\)-algebra and \(R_H=R\otimes_k H\) for intermediate fields \(H\).
Choose a derivation \(\partial:L\to L\) whose kernel is \(K\).
Such a derivation exists and can be chosen with \(\partial x=1\) for any one prescribed \(x\in L\setminus K\).
On \(R_L\) differentiate only the second tensor factor, also writing \(\partial\) for this derivation.

For a normalized Sylvester matrix rank \(\rho\) on \(R_L\), write
\[
           M\rho=N_{L/K}(\rho|_{R_K})
\]
for the unique maximal extension above it among extensions of \(\rho|_R\), as in [C1028](Yin_C_A1028_v1.md#maximal-extensions).
For \(n\ge1\) define
\[
       B_n(X)=\left(\frac{\partial^{\,i-j}X}{(i-j)!}\right)_{0\le i,j<n},
       \quad i<j\ \text{entries zero},\qquad
       J_n\rho(X)=\frac{\rho(B_n(X))}{n},\qquad J=J_2 .
\]
Then each \(J_n\) is a continuous affine order-preserving operation on normalized ranks which fixes the restriction to \(R_K\), and
\[
                   J_n\rho\uparrow M\rho,\qquad
                   J^{\,n}\rho\uparrow M\rho                        \tag{1}
\]
pointwise on every matrix.
Here the second sequence iterates the **same first-order operation**.
Also \(\rho(B_n(X))-\rho(B_{n-1}(X))\uparrow M\rho(X)\) with empty initial rank zero.
When the rank group of \(\rho\) is discrete, these differences are eventually equal to \(M\rho(X)\) for each fixed \(X\).

### First order

The following are equivalent.

1. \(\rho\) is maximal among the extensions of \(\rho|_R\).
2. For all finite rectangular matrices over \(R_L\),
   \[
        \boxed{\quad
         \rho\begin{pmatrix}X&0\\ \partial X&X\end{pmatrix}
                                    =2\rho(X).\quad}               \tag{2}
   \]
3. Equation (2) holds for every \(k\)-derivation of \(L\) applied on the second tensor factor.

For \(L=\mathbb C\), maximality is also equivalent to invariance under coefficient automorphisms fixing \(K\).
The derivation need not be continuous in the usual topology.

## Argument

### Choosing the derivation

A derivation on a field of characteristic zero extends uniquely to any algebraic extension.
For existence use [formal smoothness](../audits/literature/The26b/readme.md#yin-on-regular-parameters).
The homomorphism on the smaller field taking \(a\) to \(a+\partial(a)\epsilon\) makes the dual numbers of the larger field an algebra over the smaller one.
Lift the identity of the larger field through the square-zero quotient to obtain the extension as the coefficient of \(\epsilon\).
On an algebraic element its minimal polynomial forces the derivative uniquely since the formal derivative of the polynomial does not vanish at that element.
Furthermore any new constant is algebraic over the old constants.
Indeed differentiating its monic minimal polynomial gives a relation of lower degree from the derivatives of the coefficients, so all those derivatives vanish.

If \(L=K\) use the zero derivation.
Otherwise choose \(x\) as in the statement and extend it to a transcendence basis over \(K\).
Set \(\partial x=1\).
For an infinite basis partition the other elements into disjoint infinite sequences indexed within each sequence by the nonnegative integers.
Send each element to its successor.
On the rational function field the constants are exactly \(K\).
In a rational function involving finitely many of the variables, take the last used element of any one sequence.
The coefficient of its as yet unused successor in the derivative is the partial derivative in that last element.
All other terms are independent of this successor.
Thus a constant is independent of the last element, since in characteristic zero the kernel of ordinary differentiation in one rational variable consists of the functions independent of that variable, by the coprime numerator and denominator rule.
Remove all such variables and then use \(\partial x=1\).

For a finite basis \(x,y_1,\ldots,y_d\), prescribe
\[
                             \partial y_i=x^{i-1}y_i .
\]
For a nonzero constant \(P/Q\) with coprime polynomials in the \(y_i\) over \(K(x)\) we have \(Q\partial P=P\partial Q\).
Thus \(\partial P=aP,\ \partial Q=aQ\) with a common \(a\in K(x)\), since neither derivative increases total degree in the \(y_i\).
For a nonzero coefficient \(p_\alpha\) of either polynomial,
\[
                    a=\frac{p_\alpha'}{p_\alpha}
                                      +\sum_{i=1}^d\alpha_i x^{i-1}.
\]
Two different exponents would give a nonzero polynomial equal to the logarithmic derivative of a nonzero rational function, impossible by comparing degrees at infinity.
Only one common exponent occurs and the quotient is in \(K(x)\), hence in \(K\).
This also covers the single variable \(x\).
On extending to \(L\) the constants stay \(K\), by the algebraic extension argument and relative algebraic closedness.

### The Taylor image

Use the [universal Taylor morphism and the independence of constants](../audits/literature/Ume11/readme.md#yin)
\[
                 \alpha(z)=\sum_{j\ge0}\frac{\partial^j z}{j!}t^j
                                           \quad(z\in L).
\]
The product rule makes it a field map into the power series ring, with constant term the original element.
Its expansion by multiplication modulo \(t^n\) gives \(B_n\) on matrices over \(R_L\).
Thus \(J_n\) is a normalized rank operation, affine, continuous and order preserving.
It fixes the restriction to \(R_K\) by the diagonal blocks.
[C1046](Yin_C_A1046_v1.md#statement) gives monotonicity of the averages and the differences and their common limit, as well as stabilization of the differences under the discrete hypothesis.
For each fixed matrix the Taylor series has entries in the tensor subring of that result since there are only finitely many \(R\)-coefficients.
Consequently the limit is the pullback by \(\alpha\) of the natural extension from \(L\) to \(L((t))\).

The two copies of \(L\), the Taylor image and the constant series, are linearly disjoint over \(K\).
For the direct check, take a shortest dependence of Taylor images of \(K\)-linearly independent \(z_i\) over constant series \(L\), normalizing one nonzero coefficient to one.
Ordinary differentiation in \(t\) annihilates the scalar coefficients and sends \(\alpha(z)\) to \(\alpha(\partial z)\).
Thus differentiation gives a relation among the \(\alpha(\partial z_i)\).
Applying \(\partial\) coefficientwise to the original dependence gives the same terms together with the derivatives of the scalar coefficients times the original images.
Subtracting gives a shorter dependence unless all scalar coefficients are constants of \(\partial\).
Then they belong to \(K\), and evaluation at \(t=0\) contradicts independence.

### The limit over an algebraically closed field

First suppose \(L\) algebraically closed, so \(K\) is also algebraically closed.
Let \(X=D(z)\) for a polynomial matrix over \(R_K\) at a finite tuple \(z\) in \(L\).
Write \(V_z\) for its scalar locus defined by all polynomials over \(K\) vanishing at \(z\).
The value of \(M\rho\) is
\[
                        M\rho(D(z))=\sup_{u\in V_z\cap K^s}\rho(D(u)).
                                                                    \tag{3}
\]
Here \(s\) is the tuple length.
Indeed the [proof of C1028](Yin_C_A1028_v1.md#invariance-and-order) uses for this step just algebraic closedness of the larger and smaller fields.
Explicitly, the greatest extension is invariant under every automorphism of \(L\) over \(K\).
The fixed field is \(K\), by translating an element of a transcendence basis and extending to the algebraic closure.
Its scalar rank sublevels are Zariski closed over \(K\) by [C1022](Yin_C_A1022_v1.md#polynomial-sublevels) and descent by reduced echelon bases.
Thus the sublevel at the value at \(z\) contains \(V_z\).
Conversely the \(K\)-points of \(V_z\) have closure containing \(z\), also for equations over \(L\), by the [specialization argument of C1046](Yin_C_A1046_v1.md#descent-by-a-change-of-variable).
This gives (3).

Any polynomial over \(L\) vanishing at \(\alpha(z)\) vanishes at every \(u\in V_z\cap K^s\).
Indeed expand the coefficients in a basis of their finite \(K\)-span in \(L\).
Independence of the constant series over \(\alpha(L)\) forces each polynomial component over \(K\) to vanish at \(z\).
By [C1046, (1)](Yin_C_A1046_v1.md#descent-by-a-change-of-variable) with ground field \(L\), the limiting rank of \(D(\alpha(z))\) is therefore at least the right side of (3).
It is at most that value because the limit is a rank extending \(\rho|_{R_K}\) and \(M\rho\) is greatest among those ranks.
This proves the first limit in (1) over an algebraically closed \(L\).

### Removing algebraic closedness

Let \(\Omega\) be an algebraic closure of \(L\) and let \(K'\) be the algebraic closure of \(K\) in \(\Omega\).
Extend the derivation to \(\Omega\).
Its constants are exactly \(K'\), by the minimal polynomial calculation in both directions.
Use \(\widetilde\rho=N_{\Omega/L}(\rho)\).
Then
\[
                   \widetilde\rho|_{R_{K'}}
                                  = N_{K'/K}(\rho|_{R_K}).         \tag{4}
\]
To see this take a finite subextension \(P/K\) of \(K'\).
A primitive element exists by [separability in characteristic zero](../audits/literature/The26b/readme.md#yin-on-finite-field-extensions).
Its minimal polynomial remains irreducible over \(L\), since a proper monic factor has its coefficients in \(K'\cap L=K\) by its roots.
Hence the same basis gives multiplication on \(P/K\) and \(LP/L\).
The finite natural extension is normalized restriction of scalars by [Jiang and Li, Proposition 9.2](../audits/literature/JL21/readme.md#comparison-for-field-extensions).
On matrices over \(R_P\) it gives equal normalized ranks in both calculations.
By [composition in field towers](../audits/literature/JL21/Yin_U002.md#jl21-u002) this proves (4), since every test uses some such \(P\).

All truncated ranks over \(R_L\) are unchanged in \(\widetilde\rho\).
The preceding case on \(\Omega\) gives the limit there as
\[
               N_{\Omega/K'}(\widetilde\rho|_{R_{K'}})
                       =N_{\Omega/K}(\rho|_{R_K}).
\]
Restriction to \(R_L\) gives \(M\rho\) by composition again.
This proves the first limit in general.

### The first-order operation

Triangularity gives \(J\rho\ge\rho\).
If \(\rho\) is maximal, (2) follows, also for every other \(k\)-derivation since the operation preserves \(\rho|_R\).
Conversely suppose (2) holds.
The \(l\)-fold iteration \(J^l\) acts by successive substitutions \(z\mapsto z+\partial z\,u_i\) with commuting \(u_i\) and \(u_i^2=0\).
Each new derivative acts on the coefficients, leaving the earlier variables fixed.
On the \(2^l\)-dimensional scalar algebra
\[
                     L[u_1,\ldots,u_l]/(u_1^2,\ldots,u_l^2)
\]
the combined substitution is exactly the Taylor substitution at \(u=u_1+\cdots+u_l\).
Indeed each square-free monomial of degree \(j\) in \(u^j\) has coefficient \(j!\).
Matrix expansions here are up to permutations of the repeated input and output coordinates.

Multiplication by \(u\) is nilpotent of index \(l+1\), since \(u^l=l!u_1\cdots u_l\ne0\).
Its Jordan form therefore contains a block of length \(l+1\).
Taking the bases along the chains, \(J^l\rho(X)\) is a convex combination of the \(J_b\rho(X)\) with weights equal to the total dimensions of the blocks of size \(b\) divided by \(2^l\).
In particular \(J_{l+1}\) has positive weight.
Every term is at least \(\rho(X)\) by triangularity.
Since (2) holds on **all matrices**, \(J^l\rho=\rho\), forcing \(J_{l+1}\rho=\rho\).
The first limit in (1) gives maximality.

Finally the iterates \(J^n\rho\) increase by order preservation.
Their pointwise limit is a rank fixed by \(J\) by continuity, hence maximal.
It lies above \(\rho\), so equals \(M\rho\) by C1028.
The complex automorphism statement is also [C1028](Yin_C_A1028_v1.md#the-case-of-complex-scalars).

## Current assessment

[Selected decision](#decision-reviewed-first-order)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T22:21 |
| status | open |
| reason | Check the first-order criterion and both limits for arbitrary ranks, including the passage through the two algebraic closures. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Any field extension of characteristic zero, choice of a derivation, all rank operations and limits, (2) for one or all derivations, and the complex invariance conclusion. |
| argument | [Argument](#argument) | Constants of a derivation, disjoint Taylor and scalar copies, Laurent greatestness, the two compositions, and Jordan blocks of sums of commuting square-zero variables. |
| dependency | [C1046](Yin_C_A1046_v1.md#statement) | Normalized truncated multiplication on the scalar extension to Laurent series, including (1) in its proof. |
| dependency | [C1028](Yin_C_A1028_v1.md#statement) | Maximal lift, uniqueness, sublevel argument and scalar invariance. |
| dependency | [C1022](Yin_C_A1022_v1.md#polynomial-sublevels) | Closed scalar sublevels. |
| dependency | [JL21 on towers](../audits/literature/JL21/Yin_U002.md#jl21-u002) | Composition of the natural extension. |
| dependency | [JL21 on finite fields of coefficients](../audits/literature/JL21/readme.md#comparison-for-field-extensions) | Normalized finite restriction of scalars. |
| dependency | [The26b on field lifting](../audits/literature/The26b/readme.md#yin-on-regular-parameters) | Formal smoothness in characteristic zero. |
| dependency | [The26b on finite extensions](../audits/literature/The26b/readme.md#yin-on-finite-field-extensions) | Primitive element and separability. |
| support | [Ume11](../audits/literature/Ume11/readme.md#yin) | Taylor morphism and the classical linear disjointness of a differential subfield from the ambient constants. |

### Decision reviewed-first-order

| Field | Value |
| --- | --- |
| date | 2026-12-20T22:27 |
| status | proved |
| reason | The Taylor copy is independent of the constant series over the constant field. The Laurent formula identifies the limit, and the longest Jordan chain in every iteration forces the first-order criterion. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Any field extension of characteristic zero, choice of a derivation, all rank operations and limits, (2) for one or all derivations, and the complex invariance conclusion. |
| argument | [Argument](#argument) | Constants of a derivation, disjoint Taylor and scalar copies, Laurent greatestness, the two compositions, and Jordan blocks of sums of commuting square-zero variables. |
| dependency | [C1046](Yin_C_A1046_v1.md#statement) | Normalized truncated multiplication on the scalar extension to Laurent series, including (1) in its proof. |
| dependency | [C1028](Yin_C_A1028_v1.md#statement) | Maximal lift, uniqueness, sublevel argument and scalar invariance. |
| dependency | [C1022](Yin_C_A1022_v1.md#polynomial-sublevels) | Closed scalar sublevels. |
| dependency | [JL21 on towers](../audits/literature/JL21/Yin_U002.md#jl21-u002) | Composition of the natural extension. |
| dependency | [JL21 on finite fields of coefficients](../audits/literature/JL21/readme.md#comparison-for-field-extensions) | Normalized finite restriction of scalars. |
| dependency | [The26b on field lifting](../audits/literature/The26b/readme.md#yin-on-regular-parameters) | Formal smoothness in characteristic zero. |
| dependency | [The26b on finite extensions](../audits/literature/The26b/readme.md#yin-on-finite-field-extensions) | Primitive element and separability. |
| support | [Ume11](../audits/literature/Ume11/readme.md#yin) | Taylor morphism and the classical linear disjointness of a differential subfield from the ambient constants. |
| dependency | [The26b](../audits/literature/The26b/readme.md#yin-on-nilpotent-operators) | Lemma 126.9 for the nilpotent scalar action in the iterates. |
| review | [R1006](../audits/reviews/Yin_R_A1006_v1.md#finding) | All fields and ranks in the statement, derivative choice, extension and both towers, the two limits and the nilpotent calculation. The reviewer requested and checked the additional PID source locator. |
