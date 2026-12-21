---
author: Yin
---

# Extending graded maps across quotients of small growth

The [twisted polynomial ring of C1116](Yin_C_A1116_v1.md#statement) has a Hartogs extension property in two or more variables.
The key point is that differentiation preserves the growth condition on the domain of a partially defined module map.
The resulting maps of negative degree vanish by a Hilbert function estimate.
This works before knowing whether the ring is a domain.

I developed this argument on 21 December 2026 UTC as a delegated researcher for Yin on [A0001](../tasks/Yin_T_A0001_v1.md#contract) along [S15](../strategies/Yin_S_A0015.md#route).
The question was which submodules can account for the unbounded syzygy degrees needed in [C430](Yin_C_A0430_v1.md#a-restriction-on-gaps-between-degrees-in-five-variables).

## Statement

Use the hypotheses and notation of [C1116](Yin_C_A1116_v1.md#statement).
In particular \(D\) is generated as a division ring by central complex scalars and the image of \(Q\) in \(D^\times\).
The representation \(V\) of dimension \(r\ge2\) is compatible, meaning that the assignment \(g\mapsto\rho_V(g)\otimes g\) extends to a unital complex algebra homomorphism on \(D\).
Write \(S=S_D(V)\), with \(gv=\rho_V(g)(v)g\), and \(h_n=\dim_D S_n=\binom{n+r-1}{r-1}\) for \(n\ge0\).
Set \(S_n=0,\ h_n=0\) for \(n<0\).
All module dimensions are right dimensions.

1. Let \(B\subseteq A\) be graded right \(S\)-modules with
   \[
                 \dim_D(A/B)_n=o\big(h_n/(n+1)\big).                 \tag{1}
   \]
   Let \(K\) be the kernel of a graded map between finite graded free right modules, allowing shifts and the zero target.
   For every integer \(d\), each degree \(d\) right module map \(B\rightarrow K\) extends uniquely to a degree \(d\) map \(A\rightarrow K\).
   In particular a map \(I\rightarrow S\) of degree \(d\) on a graded right ideal satisfying (1) with \(A=S,\ B=I\) is left multiplication by a unique element of \(S_d\).

2. If \(X:F\rightarrow G\) is an injective graded map of finite graded free right modules, its cokernel has no nonzero graded submodule satisfying the growth bound on the right of (1).
   For example, if \(F_0\in S_m\) has zero right annihilator and \(y\in S_b\), then
   \[
       \dim_D\big((y S_n+F_0 S_{n+b-m})/F_0 S_{n+b-m}\big)
           =o\big(h_n/(n+1)\big)
       \quad\Longrightarrow\quad y\in F_0 S .
   \]
   When \(S\) is a domain this tests membership in every nonzero homogeneous principal right ideal.
   The exponent \(r-2\) in (1) is sharp even for \(I=x_1S\) in an ordinary polynomial ring, as the map \(x_1a\mapsto a\) has degree \(-1\) and \(\dim_D(S/I)_n=h_n-h_{n-1}\).
   The same example at \(r=1\) has eventually zero defect, explaining the lower bound on \(r\).

3. If a graded right ideal \(I\) satisfies (1) in \(S\) and \(z\) lies in a ring containing \(S\) with \(zI_n\subseteq S_{n+d}\) for all \(n\), then \((z-a)I=0\) for a unique \(a\in S_d\).
   In particular \(z=a\) in the fraction division ring whenever \(S\) is a domain.
   The same equality holds in the [sphere algebra \(L^0(N)\) of C1112](Yin_C_A1112_v1.md#polynomials-with-affiliated-coefficients) under its unitary action and group division ring assumptions, with no domain assumption on \(S\).

Applied to a syzygy module \(A\) and the submodule \(B\) generated through a fixed degree, the first assertion says precisely what (1) would preserve for maps to kernels.
It does not prove (1) for such a pair, or bound the generator degrees in the five-variable problem.

## Argument

### Growth of submodules of free modules

For any graded submodule \(L\subseteq S^p\), the ratios
\[
                         \dim_D L_n/h_n
\]
are nondecreasing for \(n\ge0\).
Here the generators of the ambient module are all in degree zero.
This is the twisted version of the quotient inequality in [Boij and Smith, Theorem 2.1](../audits/literature/BS15b/readme.md).
We derive it directly from the [pure tables of C1116](Yin_C_A1116_v1.md#decision-reviewed-equivariant-tables).
Truncate \(S^p/L\) after degree \(n+1\).
All its generators are in degree zero, so every pure list in its decomposition starts at zero.
The zero quotient is harmless.

Write \(h^{(r)}_t=h_t\), and for a list \(e=(0,e_1,\ldots,e_r)\) put
\[
                 H^{(r)}_e(t)=\sum_{j=0}^r(-1)^j b_j(e)h^{(r)}_{t-e_j}
\]
with the coefficients of [C1116 (3)](Yin_C_A1116_v1.md#finite-modules-and-their-tables).
It suffices by the free resolution formula to show \(H^{(r)}_e(t)/h^{(r)}_t\) nonnegative and nonincreasing for \(t\ge0\).
For \(r=1\) it is the indicator of \(0\le t<e_1\).
For \(r>1\), put \(e'=(0,e_2-e_1,\ldots,e_r-e_1)\).
Then
\[
        (t+r)H^{(r)}_e(t)-(t+1)H^{(r)}_e(t+1)
              = e_1 b_1(e) H^{(r-1)}_{e'}(t+1-e_1).
\]
Indeed a shift \(k\) in the left hand difference of the free functions contributes \(-k h^{(r-1)}_{t+1-k}\), including the boundary \(t+1=k\).
For \(j\ge1\), \(e_j b_j(e)=e_1 b_1(e)b_{j-1}(e')\) by the product formula.
The right hand side is nonnegative by induction and the zero convention at negative indices.
This proves monotonicity since \((t+r)h_t=(t+1)h_{t+1}\).
The pure function is eventually zero by [C1116 (4)](Yin_C_A1116_v1.md#finite-modules-and-their-tables), applied to the polynomial of degree \(r-1\) giving the free function at nonnegative indices.
This gives its nonnegativity and completes the induction.

Consequently for any such \(L\), the limit \(a(L)=\lim_n\dim_D L_n/h_n\) exists and bounds every ratio from above.
If \(L\ne0\) the limit is strictly positive.

### Partially defined homogeneous maps

For the proof use homogeneous right module maps \(f:I\rightarrow S^q\) on graded submodules \(I\subseteq S^p\) satisfying (1) with \(A=S^p,\ B=I\).
Call such a domain large.
Finite intersections of large domains are large, by the sum bound on codimensions.
The preimage of a large domain under any such map is large in its ambient free module, since the additional codimension in degree \(n\) is bounded by the target defect in degree \(n+\deg f\).
The growth scale in (1) is unchanged asymptotically by fixed shifts.

Identify maps of the same size and degree if they agree on a common large domain.
This gives addition, defined for equal degrees, and composition by restricting to the necessary preimages.
The preceding observations ensure that both operations respect the identification.
They obey the ordinary matrix identities by restricting to common domains.
Moreover if a map vanishes on a large submodule of its domain, its entire image has normalized dimension tending to zero, so the preceding growth result makes it zero everywhere.
In particular equality after restriction entails equality on the whole common domain, and polynomial matrices embed faithfully as maps.

There are no nonzero maps of negative degree in this calculus.
Indeed write \(J=\operatorname{im} f,\ L=\ker f,\ a=a(J)\) for a map of degree \(-b<0\).
Rank and nullity on \(I_n\), followed by passage to the limit, give \(a(L)=p-a\).
Thus for \(n\ge b\),
\[
            \dim_D I_n\le(p-a)h_n+a h_{n-b}.
\]
Since \(r\ge2\), \((h_n-h_{n-b})/(h_n/(n+1))\rightarrow b(r-1)>0\).
Hence (1) forces \(a=0\), so \(f=0\).

### Twisting a map

Use \(E(W)=W\otimes_{\mathbb C}D\) and the [twist and intertwiner rules of C1116](Yin_C_A1116_v1.md#passing-the-group-action-through-division) for finite dimensional rational representations \(W\) of \(\mathrm{GL}(V)\) restricted to \(Q\).
These include duals and tensor products.
In scalar bases write \(\Phi_W\) also for the homomorphism on \(S\) which keeps every variable scalar diagonal.
It respects the product because on the group the two twists by \(W\) and a polynomial space commute after flipping their representation positions.
This identity passes through inverses in \(D\).

Tensor \(S^p\) on the right over \(D\) with \(E(W)\), and move the \(W\) coordinate to the front of the polynomial coordinates by the scalar flip.
This identifies the result with \(S^{p\dim W}\), sending \(x\otimes u\) for a scalar basis vector \(u\) to \(\Phi_W(x)u\), using entrywise twists on columns.
For a map \(f\) as above, tensoring \(f\) by the identity gives a map denoted \(T_W(f)\), with
\[
                \Phi_W(x)u\longmapsto\Phi_W(f(x))u
                          \qquad(x\in I).                             \tag{2}
\]
The domain \(T_W(I)\) has defects multiplied by \(\dim W\) and is large.
The displayed vectors span the domain additively since the scalar basis of \(E(W)\) is also a left basis by [C1116](Yin_C_A1116_v1.md#left-and-right-dimensions).
The map is right \(D\)-linear by tensoring.
Right multiplication by a scalar variable replaces \(x\) by its product with that variable in (2), so the domain is a right submodule and the map is right \(S\)-linear.
Twisting preserves restrictions and compositions and on polynomial matrices it acts entrywise by \(\Phi_W\).
Consecutive twists give the tensor product in the same order as the successive appended factors.
An equivariant linear map on the appended representation intertwines the twists, by tensoring that linear map in (2).
In particular the evaluation \(W\otimes W^*\rightarrow\mathbb C\) intertwines the double twist with the original map.

### The differential and Euler identities

Let \(\partial:S\rightarrow S^r\) be the column of ordinary first derivatives on scalar monomials, keeping the coefficients on the right.
Thus \(\partial x\) places one letter of \(x\) in the new \(V\) position and sums over choices.
Extend it to columns entrywise.
It satisfies
\[
                \partial(xy)=(\partial x)y+\Phi_V(x)\partial y .       \tag{3}
\]
For products of scalar monomials this is the usual derivative identity.
Moving a coefficient of \(D\) through the letters respects the identity since the map placing one letter in front is equivariant, including the sum over all choices.
This proves (3) also for matrices with the evident block positions.

Let \(I'=\{x\in I:\partial x\in T_V(I)\}\).
This is a graded right submodule by (2) and (3), since \(\Phi_V(x)\) has columns in \(T_V(I)\).
It is large since the additional defect is at most \(r\) times the defect of \(I\) in the preceding degree.
Define on it
\[
             (\partial f)(x)=\partial(f(x))-T_V(f)(\partial x).
\]
The two terms involving a derivative of a right multiplier cancel by (2) and (3).
This gives a right module map of degree \(\deg f-1\).
It respects restrictions and recovers the polynomial derivative on polynomial matrices.
For composable maps it gives
\[
          \partial(fg)=(\partial f)g+T_V(f)\partial g .               \tag{4}
\]
Indeed take the common large domain on which \(x\) belongs to the domain for \(\partial g\) and \(g(x)\) to the one for \(\partial f\).
Then \(\partial x\) lies in the twist of the domain for \(g\).
Impose also that it lie in the twist of the domain for \(fg\), another large-domain condition.
The identity follows by adding and subtracting \(T_V(f)\partial(g(x))\).

The derivative commutes with \(T_W\) up to flipping the \(W,V\) positions.
On the vectors in (2) with \(x\in I'\), the polynomial formula is
\(\partial(\Phi_W(x)u)=\Phi_W(\partial x)u\) with that flip, since the polynomial letters alone are differentiated.
Their derivatives therefore belong to \(T_V(T_W(I))\).
Applying (2) to \(f(x)\) and to the twisted map on \(\partial x\) gives the claimed commutation on \(T_W(I')\).

Write \(v=(v_1,\ldots,v_r)\) for the row of variables in the chosen basis, repeated diagonally over the output coordinates.
Then for \(d=\deg f\),
\[
                              v\,\partial f=d f .                    \tag{5}
\]
Indeed \(v\Phi_V(x)=xv\) with the appropriate block sizes, by the multiplication rule in \(S\).
Consequently \(vT_V(f)(w)=f(vw)\) for \(w\in T_V(I)\), by (2).
On \(x\in I'_n\) the ordinary Euler identities give \((n+d)f(x)-f(nx)=df(x)\).

### Degree zero and extension

It suffices first to treat a scalar map \(f:I\rightarrow S\) on a large right ideal.
For degree zero the negative degree assertion gives \(\partial f=0\).
Fix \(0\ne x\in I_n\), which exists since \(I\) is large.
In the calculus above, composition with left multiplication by \(x\) gives left multiplication by \(f(x)\).
Iterating (4) and using commutation with twisting yields, with \(W=V^{\otimes n}\),
\[
                      \partial^n(f(x))=T_W(f)\partial^n x.           \tag{6}
\]
The derivatives here are ordered, with all tensor positions retained.
Both polynomial columns in (6) are constant, and \(c=\partial^n x\in E(W)\) is nonzero since each monomial contributes its symmetrized tensor multiplied by \(n!\).
For \(n=0\) use the trivial representation.

Twist (6) by \(W^*\) and apply evaluation on \(W\otimes W^*\).
Writing \(B\) for its scalar row, this gives
\[
          B\Phi_{W^*}(\partial^n(f(x)))= f\,B\Phi_{W^*}(c).
\]
The row \(B\Phi_{W^*}(c)\) has an invertible entry in \(D\).
Indeed its entries evaluate \(c\otimes u\) for scalar dual basis vectors \(u\), and so are exactly the left coordinates of \(c\) in the scalar basis of \(E(W)\).
Thus \(f\) equals a constant multiplier.
For \(d>0\), induction makes each component of \(\partial f\) a polynomial multiplier, and (5) gives one for \(f\).
The equality holds on the original ideal by the injectivity of restriction.

For a homogeneous map \(f:B\rightarrow S\) in the statement and homogeneous \(y\in A\), put \(I_y=\{a\in S:ya\in B\}\).
It is large since \((S/I_y)_n\) embeds in \((A/B)_{n+\deg y}\).
Define \(\widetilde f(y)\) to be the unique multiplier for \(a\mapsto f(ya)\) on \(I_y\).
For \(y\in B\) this gives \(f(y)\).
Testing sums of equal-degree inputs on intersections of their ideals proves additivity.
For homogeneous \(b\in S\), test \(\widetilde f(yb)\) and \(\widetilde f(y)b\) on the large preimage of \(I_y\) under multiplication by \(b\).
This proves right linearity and the construction forces uniqueness.
Taking coordinates and adjusting shifts gives the result for free targets.
If the given map takes values in a kernel, its extension into the ambient free module does also, by uniqueness of the zero extension into the next free module.

### Cokernels and multipliers

For a submodule of \(\operatorname{coker}X\) of the stated growth, let \(A\subseteq G\) be its preimage and take \(B=X(F)\).
The map \(X^{-1}:B\rightarrow F\) extends to \(A\).
Composing the extension with \(X\) gives the inclusion \(A\rightarrow G\) by uniqueness, whence \(A=B\).
The assertion about \(y\) follows by using the submodule generated by its class and shifting the degree by \(b\).

Left multiplication by \(z\) on \(I\) gives the map in the third assertion.
In a division ring any nonzero member of \(I\) suffices to cancel.
In the sphere case, choose a right basis of \(I_n\) as a row \(Y\) of polynomials.
The degree zero input in the upper bound of [C1112 (1)](Yin_C_A1112_v1.md#a-bound-in-each-degree) gives \(\dim_D I_n\le h_n\operatorname{rk}_N Y\).
Since \((z-a)Y=0\), the rank of \(z-a\) is at most \(1-\dim_D I_n/h_n\), tending to zero.
This proves the assertion.

## Current assessment

[Selected decision](#decision-reviewed-graded-extension)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-21T16:48 |
| status | open |
| reason | The growth estimate, differentiation on large submodules and the extension consequences await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Extension into kernels, growth of submodules of cokernels, and multiplication on large ideals. |
| argument | [Argument](#argument) | Pure functions, partially defined maps, twists, differentiation, contraction and applications. |
| dependency | [C1116](Yin_C_A1116_v1.md#decision-reviewed-equivariant-tables) | Compatible twists, duals, scalar bases on either side, pure tables for finite modules and their moment identities. |
| dependency | [C1112](Yin_C_A1112_v1.md#decision-reviewed-sphere-sections) | Sphere embedding and upper rank bound for the affiliated conclusion only. |
| support | [Boij and Smith](../audits/literature/BS15b/readme.md) | Theorem 2.1 for the ordinary normalized Hilbert function inequality. The twisted assertion is proved here. |

### Decision reviewed-graded-extension

| Field | Value |
| --- | --- |
| date | 2026-12-21T17:05 |
| status | proved |
| reason | Normalized growth gives faithful restriction and excludes negative degrees. Differentiation and dual contraction recover a polynomial multiplier, yielding extension into kernels and the stated consequences. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Extension into kernels, growth of submodules of cokernels, and multiplication on large ideals. |
| argument | [Argument](#argument) | Pure functions, partially defined maps, twists, differentiation, contraction and applications. |
| dependency | [C1116](Yin_C_A1116_v1.md#decision-reviewed-equivariant-tables) | Compatible twists, duals, scalar bases on either side, pure tables for finite modules and their moment identities. |
| dependency | [C1112](Yin_C_A1112_v1.md#decision-reviewed-sphere-sections) | Sphere embedding and upper rank bound for the affiliated conclusion only. |
| support | [Boij and Smith](../audits/literature/BS15b/readme.md) | Theorem 2.1 for the ordinary normalized Hilbert function inequality. The twisted assertion is proved here. |
| review | [R1073](../audits/reviews/Yin_R_A1073_v1.md#finding) | Full argument under the actual quotient growth bound, including the sphere case. |
