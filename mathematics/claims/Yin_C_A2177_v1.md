---
author: Yin
---

# Nullities over an affine plane and a uniform exclusion of four nearly half-dimensional kernels

I developed this result for Yin on 28 December 2026 UTC for [A0002](../tasks/Yin_T_A0002_v2.md#contract) on [S10](../strategies/Yin_S_A0010.md#next-discriminating-step-and-decision-conditions).
A delegated search for this Task proposed counting orders of two minors on Følner sets, with a second order in one parameter at a square-zero element.
It also supplied the [example with torsion](#a-limit-on-forcing-more-singular-points).
I use polynomial spaces modulo a plane curve to count orders along arbitrary jets without amenability.
A different argument uses a cross ratio and the finite support of \(X\) to separate the four-point case from equality.

## Statement

### Counting points with multiplicities

Let \(\mathcal M\) be a finite von Neumann algebra with a faithful normal tracial state, \(\mathcal U\) its ring of affiliated operators, and use the sum of the traces on matrix diagonals.
Use \(\nu\) for kernel dimension and \(\operatorname{rk}\) for the trace of the range projection.
Suppose
\[
           L(z,w)=X+z A+w B,\qquad X,A,B\in\mathcal U ,
\]
where \(zA+wB\) is a unit of \(\mathcal U\) whenever \((z,w)\ne(0,0)\).
This includes \(X+z+w g\) with the regular trace on **any** group and \(g\) of infinite order.
Here and below a scalar constant multiplies the identity.

At each point \(p\in\mathbb C^2\) take affine coordinates \(u,v\) centered at that point and choose a formal series \(\phi_p(u)\in u\mathbb C[[u]]\).
Write \(n_{p,j}\) for the nullity of multiplication by \(L\) along \(v=\phi_p(u)\) modulo \(u^j\), acting on the \(j\) coefficient slots, with \(n_{p,0}=0\).
Thus the first increment is the ordinary nullity.
Then
\[
      \boxed{\quad\sum_{p\in\mathbb C^2}\sum_{j\ge1}
                         (n_{p,j}-n_{p,j-1})^2\le 1 .\quad}           \tag{1}
\]
The sum denotes the supremum of finite subsums.
On a line with direction matrix \(C\) this uses \(n_{p,j}=\nu((C^{-1}L(p))^j)\) when \(u\) parametrizes that line.
For instance if \(X^2=0\) and \(r=\operatorname{rk}X\), then for every infinite-order \(g\)
\[
                  \sum_{(z,w)\ne(0,0)}\nu(X+z+w g)^2\le 2r(1-r).     \tag{2}
\]
In a torsion-free amenable group, for \(X\in\mathbb CG\), positive nullity detects a nonzero finitely supported right annihilator by the [finite kernel criterion of C1092](Yin_C_A1092_v1.md#densities-of-finite-solutions-and-outputs).

### The four-point bound

Suppose \(G\) is torsion-free, \(g\in G\setminus\{1\}\) and \(X\in\mathbb CG\).
Put \(m=2+|\operatorname{supp}X|\).
Then at most **three** distinct pairs satisfy
\[
                       \nu(X+z+w g)\ \ge\
                          \tfrac12-\frac1{1000m^2}.                   \tag{3}
\]
No lower bound on the separation of the parameters is required.
For amenable groups the [field degree bounds below](#consequences-over-a-coefficient-field) hold without fixing any support for a right annihilator.
The only external theorem used for (3) is the exclusion of nontrivial scalar idempotents in \(\mathbb CG\) at the [adopted scope of C378 v2](Yin_C_A0378_v2.md#the-source-support-theorem-excludes-these-projections-for-torsion-free-groups).
Neither (1) nor (3) excludes an isolated zero divisor.

## Argument

We use elementary dimension rules on affiliated columns.
Images and kernels of finite matrices are the modules of their corresponding projections, by polar decomposition and inversion on the support.
A map on a projection module has kernel and image dimensions adding to the input dimension, by applying the same rule with the domain projection.
The dimension of intersections or sums below can thus be computed by restriction and the kernel of addition.
In particular passing to a quotient by an image subtracts its dimension.
These rules can equivalently be applied to finite matrices of bounded operators when all the maps are bounded.

### A plane curve bounds a cokernel

Let \(R=\mathbb C[z,w]\) and take a polynomial \(H\) of degree \(D\ge1\).
Filter \(R/(H)\) by the images of polynomials of total degree at most \(N\).
Write \(H_D\) for its top homogeneous part.
The associated homogeneous quotient is \(R/(H_D)\), since the top part of any nonzero multiple is a multiple of \(H_D\) and all homogeneous multiples occur.
Use the same scalar spaces with coefficients in the right module \(\mathcal U\).

Multiplication on the left by \(L\) on this filtered quotient is injective.
Indeed its top map is multiplication by \(zA+wB\) in the homogeneous quotient.
If \((zA+wB)f\) is divisible by \(H_D\), reduce first modulo any linear factor of \(H_D\).
On its line the multiplier is a scalar indeterminate times an affiliated unit by hypothesis.
Hence \(f\) is divisible by this factor.
Cancel and repeat with multiplicities to prove divisibility by \(H_D\).
This gives injectivity on every graded piece and therefore on the filtered space.

Let \(J\subseteq I\subseteq R\) be ideals of finite codimension with \(H\in J\).
Filter \(I/(H)\) by intersection with the above spaces, writing \(V_N\) for its scalar part of degree at most \(N\).
For large \(N\),
\[
                         \dim V_{N+1}-\dim V_N=D .
\]
Indeed the dimensions for \(R/(H)\) are \(\binom{N+2}{2}-\binom{N-D+2}{2}\) at large \(N\), and the further codimension stabilizes at \(\dim R/I\).
The injective map from \(V_N\) to \(V_{N+1}\) with affiliated coefficients therefore has cokernel dimension \(D\).
For large \(N\) both scalar spaces surject onto \(I/J\), and the lower map on this quotient is multiplication by \(L\).
The induced map of cokernels is onto.
Since the lower map is square,
\[
                 \nu\big(L\text{ on }(I/J)\otimes\mathcal U\big)
                                          \le D.                    \tag{4}
\]

### Local conditions with prescribed lengths

Work first at a single point.
Choose integers \(m_1\ge m_2\ge\cdots\ge0\), eventually zero, with \(s=m_1>0\).
For \(0\le i<s\) put \(h_i=\#\{j\ge1:m_j>i\}\), and put \(a_i=\sum_{k=i}^{s-1}h_k\) with \(a_s=0\).
Replace \(\phi_p\) by its polynomial truncation through degree \(h_0\) and write \(y=v-\phi_p(u)\) with this truncation.
Then \(u,y\) are polynomial coordinates.
Form two monomial ideals in them.
In \(y\)-degree \(i<s\), require \(u\)-degree at least \(a_i\) for \(J_p\), and at least \(a_{i+1}\) for \(I_p\).
Include every term of \(y\)-degree at least \(s\) in both.
The thresholds decrease, so these are ideals with \(J_p\subseteq I_p\).
One has
\[
          \dim R/J_p=\sum_{i<s}a_i
             =\sum_{i<s}(i+1)h_i
             =\sum_{j\ge1}\binom{m_j+1}{2}.                          \tag{5}
\]
Multiplication by \(y\) on \(I_p/J_p\) is zero.
The slots of \(y\)-degree \(i\) are a copy of \(\mathbb C[u]/(u^{h_i})\) starting at \(u^{a_{i+1}}y^i\).
The nullity there is \(n_{p,h_i}\).
The total at the point is
\[
             \sum_{i<s}n_{p,h_i}
                =\sum_j m_j(n_{p,j}-n_{p,j-1}).                     \tag{6}
\]

For finitely many distinct points intersect the respective ideals to obtain \(J\subseteq I\).
Each \(J_p\) contains a power of its point ideal, so the Chinese remainder theorem splits \(R/J\) and its submodule \(I/J\) into the displayed local pieces.
If \(\binom{D+2}{2}\) is larger than the total in (5), some nonzero polynomial of degree at most \(D\) belongs to \(J\).
For a nonempty selection it is nonconstant.
Apply (4) with its actual degree to bound the sum in (6) by \(D\).

The increments \(b_{p,j}=n_{p,j}-n_{p,j-1}\) are nonnegative and nonincreasing.
Indeed in the kernel on \(j\) slots the submodule with zero constant coefficient is the preceding kernel multiplied by \(u\).
Thus \(b_{p,j}\) is the dimension of possible constant coefficients, a decreasing family by truncation.
Cut off after a fixed finite length at each selected point and set \(m_j=\lfloor N b_{p,j}\rfloor\) up to that length, zero later.
Omit points with \(m_1=0\).
Writing \(S\) for the corresponding finite sum of squares of the increments, the cost (5) is \(N^2 S/2+O(N)\), while (6) totals \(NS+O(1)\).
For \(S>0\) take the least degree allowed by the strict dimension inequality, divide by \(N\) and pass to infinity.
This gives \(S\le\sqrt S\), proving (1).

Along a straight line the coefficient equations after left multiplication by \(C^{-1}\) read \(D x_i+x_{i-1}=0\), with \(D=C^{-1}L(p)\), \(0\le i<j\) and \(x_{-1}=0\).
They identify the solutions with the last coefficient in \(\ker D^j\).
At a square-zero origin use the \(z\)-axis in \(X+z+w g\).
The first two increments are \(1-r,r\), proving (2).

### An almost commuting cross ratio

Suppose four pairs \(p_i=(z_i,w_i)\), \(0\le i\le3\), satisfy (3), and set \(\epsilon=1/(1000m^2)\).
No three lie on a complex affine line.
On such a line left multiplication by the inverse of its direction matrix reduces kernels at distinct points to eigenspaces for distinct eigenvalues of one affiliated operator.
These form a direct sum by polynomial interpolation, so their nullities sum to at most one.

Put
\[
           Y=X+z_0+w_0g,\qquad
           d_i(s)=(z_0-z_i)+(w_0-w_i)s,\quad D_i=d_i(g)
                   \qquad(1\le i\le3).
\]
The three linear forms, viewed homogeneously on the projective line, have distinct roots.
All \(D_i\) and their pairwise differences are affiliated units by the infinite order of \(g\).
Write \(r=\operatorname{rk}Y,\ r_i=\operatorname{rk}(Y-D_i)\).
Then
\[
       1/2-\epsilon\le r\le1/2+\epsilon,\qquad
       \delta_i:=\operatorname{rk}(Y D_i^{-1}Y-Y)
                   =r+r_i-1\le 2\epsilon .                           \tag{7}
\]
Indeed \(1\le r+r_i\) by subtraction.
For \(P_i=D_i^{-1}Y\), the kernel of \(P_i(P_i-I)\) is the direct sum of the two kernels by the relatively prime factors, which proves (7).

Put \(P=P_1\) and \(U_i=I-D_1 D_i^{-1}\) for \(i=2,3\).
Thus \(\operatorname{rk}(P^2-P)=\delta_1\) and
\[
     \eta_i:=\operatorname{rk}(P U_i P)\le\delta_1+\delta_i .
\]
The latter inequality follows by subtracting the first and \(i\)-th products in (7).
Let
\[
      R=U_2 U_3^{-1}=R_0(g),\qquad
      R_0(s)=\frac{(d_2(s)-d_1(s))d_3(s)}{(d_3(s)-d_1(s))d_2(s)}
                          =\frac{N(s)}{L(s)} .                       \tag{8}
\]
This rational function has degree at most two and takes the distinct values \(1,\infty,0\) at the respective roots of \(d_1,d_2,d_3\).

For affiliated scalars \(E,F,C,D\) we use
\[
       \operatorname{rk}(EF)\le
       \operatorname{rk}(EC)+\operatorname{rk}(DF)
            +1-\operatorname{rk}D-\operatorname{rk}C
            +\operatorname{rk}(DC).
\]
Indeed the part of \(\operatorname{im} F\) outside \(\ker D\) costs at most \(\operatorname{rk}(DF)\) in quotient dimension.
Inside \(\ker D\), the codimension of \(\ker D\cap\operatorname{im} C\) is \(1-\operatorname{rk}D-\operatorname{rk}C+\operatorname{rk}(DC)\).
On this intersection the image under \(E\) costs at most \(\operatorname{rk}(EC)\).

Take \(C=U_3P,\ D=P\).
Use \(E=PR,\ F=I-P\), and then \(E=(I-P)U_3^{-1},\ F=U_2P\).
The \(U_i\) commute and are units.
This bounds each of \(\operatorname{rk}(PR(I-P))\) and \(\operatorname{rk}((I-P)RP)\) by
\[
                \delta_1+\eta_2+\eta_3+1-2r\le12\epsilon .
\]
Their difference as operators is \(PR-RP\).
Since \(D_1\) commutes with \(R\), it follows that
\[
                   \operatorname{rk}(YR-RY)\le24\epsilon .
\]
Clear the two exterior denominators to get
\[
                        L(g)Y N(g)-N(g)Y L(g)=0 .                    \tag{9}
\]
In fact the left side has rank at most \(24\epsilon\) and support size at most \(18m\).
A nonzero scalar of support size \(s\) has rank at least \(1/s\), since its operator norm is at most \(\sqrt{s}\) times its coefficient Hilbert norm and the trace of its absolute square is the squared Hilbert norm.
Thus the rank bound forces (9).

### A short Laurent polynomial commuting with the coefficients

We claim that \(Y\) commutes with one of
\[
                 g,\qquad g^2,\qquad g+\xi g^{-1}
                                  \quad(\xi\in\mathbb C^\times).       \tag{10}
\]
In the second case we can require \(R_0(-s)=R_0(s)\), and in the third \(R_0(\xi/s)=R_0(s)\).

On a double coset \(\langle g\rangle h\langle g\rangle\) let \(u,v\) act by left and right multiplication by \(g\).
The space of finite coefficients there is the cyclic module on \(h\) over the Laurent ring \(\mathbb C[u^{\pm1},v^{\pm1}]\).
If \(g^\alpha h=h g^\beta\) has no nontrivial solution in integers, the module is free of rank one.
Otherwise the solutions form a cyclic group, since each projection to \(\mathbb Z\) is injective.
For a generator \((\alpha,\beta)\) with \(\alpha>0\), the module is the Laurent ring modulo \(u^\alpha-v^\beta\), by identifying precisely the monomials representing the same label.

The polynomial \(L(u)N(v)-N(u)L(v)\) is nonzero and annihilates the component of \(Y\) by (9).
Hence free modules contribute nothing.
In the other case put \(d=\gcd(\alpha,|\beta|)\).
The quotient injects into the product of the domains
\[
                u^{\alpha/d}=\omega v^{\beta/d},\qquad \omega^d=1 .
\]
Indeed changing Laurent variables by an integral unimodular matrix takes the primitive monomial \(u^{\alpha/d}v^{-\beta/d}\) to one variable, and the \(d\) roots are distinct.
On a component where \(Y\) is nonzero, \(R_0(u)=R_0(v)\) as rational functions.
Parametrize it by \(u=c t^{\beta/d},\ v=t^{\alpha/d}\), with \(c^{\alpha/d}=\omega\), which works since the two exponents are coprime.
Equality of the rational degrees in \(t\) gives \(|\beta|=\alpha\).
Here composition with the nonzero power of \(t\) multiplies the degree by its absolute exponent, as one sees by counting the preimages of a generic value.

Every contributing component therefore has \(u=v\), \(u=c v\), or \(u=c/v\).
There is at most one nonidentity transformation among these preserving \(R_0\).
Indeed the images of a generic \(v\) under any three distinct transformations would give three distinct preimages of its value, contrary to degree at most two.
A nontrivial scaling must be by \(-1\), since its square also preserves \(R_0\).
Consequently one common Laurent polynomial \(H(s)=s,\ s^2\) or \(s+\xi/s\) has \(H(u)=H(v)\) on all contributing components.
This proves (10).

### Clearing the remaining denominators

If \(Y\) commutes with \(g\), then the first error in (7) multiplied by \(D_1\) is \(Y^2-D_1Y\), of support at most \(m^2+2m\).
Its rank is at most \(2\epsilon\), so it vanishes.
The same reasoning for \(D_2\) gives \((D_2-D_1)Y=0\), impossible.

Otherwise let \(\sigma(s)=-s\) or \(\xi/s\) as in (10), and put \(q_i(s)=d_i(s)d_i(\sigma(s))\).
It is a polynomial of degree at most one in \(H(s)\), so \(q_i(g)\) commutes with \(Y\).
Multiplying the \(i\)-th error in (7) by \(q_i(g)\) gives
\[
                Y d_i(\sigma(g))Y-q_i(g)Y=0.                         \tag{11}
\]
Indeed the support is at most \(2m^2+3m\) and the rank at most \(2\epsilon\).

Already \(q_1,q_2\) are relatively prime as polynomials in \(H\).
If either is a nonzero constant this is immediate.
Otherwise the two linear forms \(d_i\) have finite roots \(\alpha_i\), nonzero in the inversion case, and the roots of the two linear polynomials in \(H\) are \(H(\alpha_i)\).
Equality would make the roots of the \(d_i\) equal or interchanged by \(\sigma\), contradicting the distinct values of the invariant function in (8).
Choose polynomials \(a_i\) with \(\sum_{i=1}^2 a_i(H)q_i=1\).
By (11) the finite group-ring element
\[
                       Z=\sum_{i=1}^2 a_i(H(g))d_i(\sigma(g))
\]
satisfies \(Y Z Y=Y\).
Then \(ZY\) is a scalar group-ring idempotent of rank \(r\), strictly between zero and one by (7).
This contradicts [the scalar consequence of the Bass support theorem](Yin_C_A0378_v2.md#the-source-support-theorem-excludes-these-projections-for-torsion-free-groups).
It proves (3) with no amenability hypothesis.

### Consequences over a coefficient field

For an amenable group \(G\), \(g\in G\) of infinite order, a countable subfield \(K\subset\mathbb C\) and \(X\in K[G]\), the pair \((z,w)\) at a positive nullity \(\eta\) in \(X+z+w g\) satisfies
\[
                        [K(z,w):K]\le\eta^{-2}.
\]
Indeed every field automorphism of \(\mathbb C\) fixing \(K\) preserves the finite kernel dimensions used in the [Følner limit of C1092](Yin_C_A1092_v1.md#densities-of-finite-solutions-and-outputs).
We can work on the countable subgroup generated by the labels, since passing to an overgroup repeats the same convolution over right cosets.
An infinite orbit would violate (1).
A transcendental coordinate would have infinitely many images by including it in a transcendence basis, translating by integers, and extending to the algebraic closure.
For an algebraic pair, all embeddings of its finite extension extend to automorphisms by adjoining a transcendence basis and taking algebraic closures, and separability gives as many images as the degree.
In the torsion-free case (3) lowers the bound to three for nullities in its range.
The same reasoning with (2) gives the bound \(2r(1-r)/\eta^2\) for a nonzero parameter pair of a square-zero input.

### A limit on forcing more singular points

Neither the square-zero condition nor finite generation by the support forces any other singular point merely from the infinite order of the direction.
For this qualification allow torsion and use
\[
        G=S_3\times\langle t,s\mid s^2=1,\ sts=t^{-1}\rangle .
\]
This is virtually cyclic with finite abelianization.
Write \(u=(12), v=(23)\) in \(S_3\) and put
\[
    X=(1-u)v(1+u)(t+t^{-1}-3)(t+t^{-1}-4)(1+s).
\]
The first factor \((1-u)v(1+u)\) has four distinct labels and square zero.
The rest commutes with it, so \(X\ne0\) and \(X^2=0\).
The support generates \(G\), since the Laurent polynomial has nonzero coefficients at \(1,t\) and both choices \(1,s\) occur with each label, including \(v,uv\).

Every infinite-order element is \(g=(h,t^n)\) with \(n\ne0\).
Write left multiplication by \(X+z+w g\) in the free right Laurent module with basis \(S_3\times\{1,s\}\).
At each of the two numbers \(a>1\) solving \(a+a^{-1}=3\) or \(4\), \(X\) specializes to zero since the Laurent factor is central.
The matrix of \(g\) there is the permutation of \(S_3\) by \(h\) on each block, scaled by \(a^n,a^{-n}\) respectively.
The two sets of eigenvalue moduli are disjoint.
For \((z,w)\ne(0,0)\), at least one specialization is invertible.
The Laurent determinant is nonzero, proving injectivity by Fourier transformation on \(\langle t\rangle\).
Thus the search for extra points in A0002 would need more than these hypotheses.

## Current assessment

[Selected decision](#decision-reviewed-plane-nullities)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-28T09:25 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Plane pencils over finite von Neumann algebras with jets, the square-zero and four-point bounds, the degree bounds under amenability and the isolated singular point in the example with torsion. |
| argument | [Coefficient fields](#consequences-over-a-coefficient-field) | Degree of a pair of singular coefficients under amenability. |
| argument | [Example with torsion](#a-limit-on-forcing-more-singular-points) | A square-zero element with only the origin singular in all infinite-order directions. |
| argument | [Argument](#argument) | Plane curve filtration, local monomial ideals, rank estimates for the cross ratio, reduction on double cosets, idempotent and applications. |
| dependency | [C378 v2](Yin_C_A0378_v2.md#decision-reviewed-infinite-square-zero-orbits) | Its finite scalar idempotent trace deduction and the support theorem adopted there, only for (3). |
| dependency | [C1092](Yin_C_A1092_v1.md#decision-reviewed-exact-products) | The amenable finite kernel criterion, Følner limit and invariance under coefficient automorphisms. |

### Decision reviewed-plane-nullities

| Field | Value |
| --- | --- |
| date | 2026-12-28T09:32 |
| status | proved |
| reason | I accept the plane and four-point estimates and the field and torsion examples after R2142. The two simultaneous bounds on the degree of the pair are to be combined by taking their minimum. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Plane pencils over finite von Neumann algebras with jets, the square-zero and four-point bounds, the degree bounds under amenability and the isolated singular point in the example with torsion. |
| argument | [Coefficient fields](#consequences-over-a-coefficient-field) | Degree of a pair of singular coefficients under amenability. |
| argument | [Example with torsion](#a-limit-on-forcing-more-singular-points) | A square-zero element with only the origin singular in all infinite-order directions. |
| argument | [Argument](#argument) | Plane curve filtration, local monomial ideals, rank estimates for the cross ratio, reduction on double cosets, idempotent and applications. |
| dependency | [C378 v2](Yin_C_A0378_v2.md#decision-reviewed-infinite-square-zero-orbits) | Its finite scalar idempotent trace deduction and the support theorem adopted there, only for (3). |
| dependency | [C1092](Yin_C_A1092_v1.md#decision-reviewed-exact-products) | The amenable finite kernel criterion, Følner limit and invariance under coefficient automorphisms. |
| review | [R2142](../audits/reviews/Yin_R_A2142_v1.md#finding) | Whole independent review, including the trace of the final idempotent and all uses of the indicated inputs. |
