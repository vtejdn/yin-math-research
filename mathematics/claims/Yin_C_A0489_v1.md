---
author: Yin
---

# From one parameter on direct powers to arbitrary complex coefficients

The main agent developed this argument for Yin on 13 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [S24](../strategies/Yin_S_A0024.md#route).
It combines the [one-parameter consequence of determinant class](Yin_C_A0488_v1.md#decision-reviewed-one-parameter) with the [exact tensor difference formula](Yin_C_A0453_v1.md#decision-reviewed-tensor-differences).
The two uses of a direct square below are to compare all generalized eigenspaces at once and to detect whether any new eigenvalue is present.

## Statement

Write \(k=\overline{\mathbb Q}\subset\mathbb C\).
For a discrete group \(J\), let \(P(J)\) mean that the regular rank of every rectangular pencil \(A-zB\) over \(kJ\) at every transcendental \(z\) equals its supremum over \(\mathbb C\).
Use the canonical trace summed on matrix diagonals.
For a tuple \(a\in\mathbb C^s\), let \(V_a\) be the common zero set in \(\mathbb C^s\) of all polynomials over \(k\) vanishing at \(a\).

1. Suppose \(P(G^{2^j})\) holds for every \(j\ge0\).
   For every rectangular polynomial matrix \(M\) over \(kG\) in \(s\) commuting variables,
   \[
        \operatorname{rk}_G M(a)=\max_{b\in V_a}\operatorname{rk}_G M(b)
               =\sup_{b\in V_a\cap k^s}\operatorname{rk}_G M(b).       \tag{1}
   \]
   In fact it suffices to take \(0\le j<n\) if the entries of \(a\) are algebraic over a field \(k(x)\) with \(x\) a tuple of \(n\) algebraically independent real numbers.
   This last assertion needs no assumption for \(n=0\).
2. Under the hypothesis for all powers in part 1, the rank sublevels of \(M\) are Zariski closed over \(k\).
   Embeddings of a field \(K\subseteq\mathbb C\) into \(\mathbb C\) agreeing on \(K\cap k\) preserve ranks relative to one another for matrices over \(KG\).
   The same holds for ranks and definedness of finite rational expressions using actual affiliated inverses.
   Every eigenvalue of such a square output is algebraic over \(K\).
3. Suppose \(\mathsf{DC}\) holds, meaning finiteness of the logarithmic determinant with zero omitted for every integral square matrix over every discrete group.
   Then parts 1 and 2 hold on all groups.
   On each group every closed rank lattice valid over \(k\) transfers to \(\mathbb C\), in particular the respective lattices of [A0001](../tasks/Yin_T_A0001_v1.md#contract), [A0004](../tasks/Yin_T_A0004_v1.md#contract) and [A0005](../tasks/Yin_T_A0005_v1.md#contract) if valid over \(k\).
   Ranks of every fixed complex word matrix converge under marked convergence of groups.
   Failure of any of these consequences, with the indicated hypotheses on the ranks over \(k\) for the lattice assertion, implies existence of a finitely generated group carrying an injective positive integral Gram matrix of determinant zero.

The determinant hypothesis in part 3 includes groups with torsion.
The last group in that part may have torsion even when the input groups are torsion-free.
No part asserts that \(\mathsf{DC}\) holds, that algebraic ranks lie in the stated lattices, or that embeddings moving algebraic constants give equal ranks.

## Argument

### Real bases and algebraic extensions

Let \(I_n(J)\) be maximal rank on all of \(\mathbb C^n\) at each algebraically independent real \(n\)-tuple, for every polynomial matrix over \(kJ\).
Let \(J_n(J)\) denote conclusion (1) on \(J\) for tuples algebraic over \(k(x)\) as in part 1.
Both statements are immediate for \(n=0\).
Pencil linearization as in [C488](Yin_C_A0488_v1.md#other-matrices-fields-and-eigenvalues) preserves nullity and changes rank by a constant.
Thus \(P(J)\) implies \(I_1(J)\).

We first verify \(I_n(J)\Rightarrow J_n(J)\).
We use the [primitive element and irreducibility argument of C476](Yin_C_A0476_v1.md#algebraic-extensions-of-the-parameter-field), starting with algebraically closed constants.
The tuple \(a\) can be written \(R(x,y)\) using a finite extension \(k(x)[y]\) and a primitive irreducible equation \(f(X,Y)\in k[X,Y]\) of \(Y\)-degree \(b\ge1\).
Here \(X\) consists of \(n\) indeterminates.
We may use expressions polynomial in \(Y\) with denominators only in \(X\), by the power basis.
Work where those denominators, the leading coefficient and the discriminant are nonzero.
Call this open base \(U\).
It contains \(x\).
The polynomial \(f\) stays irreducible over \(\mathbb C\) by the Nullstellensatz as in C476.

The image under \(R\) of \(f=0\) over \(U\) is Zariski dense in \(V_a\).
Indeed the relations over \(k\) of the image are exactly those of \(a\), by division by \(f\) over \(k(X)\) and evaluation at the generic pair \((x,y)\).
For a complex polynomial vanishing on the image, write it as a linear combination of polynomials over \(k\) with coefficients linearly independent over \(k\).
Divide after substitution of \(R\) by \(f\) in the variable \(Y\).
The remainder vanishes because it has degree below \(b\) and vanishes on all \(b\) roots throughout \(U\).
Linear independence over \(k\) is preserved over \(k(X)\) for these complex constants, by clearing denominators and comparing coefficients.
Thus each polynomial over \(k\) in the combination gives a relation separately, proving density.
In particular \(V_a\) is irreducible.

Let \(r\) be the rank supremum on \(V_a\).
By [C128](Yin_C_A0128_v1.md#interpolation-on-the-coordinate-ring), rank sublevels are Zariski closed over \(\mathbb C\), so the supremum is unchanged on the image.
For each \(\eta>0\) the points of the cover of rank at most \(r-\eta\) are contained in the zeros of some polynomial \(g(X,Y)\) not divisible by \(f\), after clearing denominators.
A Bézout identity for \(f,g\) over \(\mathbb C(X)\) excludes a proper algebraic set in the base outside which all \(b\) ranks exceed \(r-\eta\).
One can choose algebraic base points there, giving the second equality in (1).

Represent the coefficients of \(M(R(X,Y))\) by multiplication on the power basis modulo \(f\).
After clearing denominators nonzero on \(U\), this gives a polynomial matrix over \(kJ\).
On \(U\) its rank is the sum of the \(b\) ranks, by evaluation at the distinct roots.
Its supremum there is \(br\) by the preceding avoidance.
It attains at least \(br\) at \(x\) by \(I_n(J)\).
All \(b\) ranks at \(x\) must therefore equal \(r\), proving (1).
The same reasoning applies to every tuple obtained by a field map fixing \(k\) that carries \(x\) to another independent real tuple, since the relations over \(k\) are preserved.

### The circle variable

For any \(a_0\ge0\), \(P(J)\) implies \(P(J\times\mathbb Z^{a_0})\).
After Fourier transformation on the abelian factor a pencil becomes \(B(U,z)\) with Laurent polynomial coefficients in \(U\).
At any fixed \(z\), the rank in the product group is the supremum of the ranks over \(U\in(\mathbb C^\times)^{a_0}\).
In fact the rank is the Haar integral over the torus, using the spectral projections of the fibers as in [C453, (9)](Yin_C_A0453_v1.md#an-arbitrary-rectangular-pencil).
By C128 it takes its maximal fiber value off countably many proper algebraic sets.
Each is Haar null, by induction on the number of variables and the finite root bound in one variable.
For \(a_0=0\) the assertion is immediate.
For each \(z\) the same supremum is obtained using only \(U\in(k^\times)^{a_0}\), by Zariski density and closed sublevels.
At transcendental \(z\) all these algebraic specializations attain their respective suprema over the last parameter by \(P(J)\).
Taking the two suprema proves the assertion.

### Exceptional parameters above a generic base

Inductively assume the implication from \(P(J^{2^j})\) for \(0\le j<n\) to both \(I_n(J)\) and \(J_n(J)\) for every group \(J\), with \(n\ge1\).
Suppose \(P(G^{2^j})\) holds for \(0\le j\le n\).
We prove \(I_{n+1}(G)\).
By linearizing the last parameter it suffices to consider
\[
                        A(X)-YB(X)                                  \tag{2}
\]
over \(kG\), with \(n\) base parameters and \(h\) input columns.
Write \(r\) for its overall rank supremum.
For every independent real tuple \(x\) the supremum over \(Y\) at \(x\) is \(r\).
Indeed one may first take \(Y\) algebraic and the other coordinates arbitrary to approach \(r\), by rank lower semicontinuity.
For each of those choices of \(Y\) use \(I_n(G)\) in the base.
Define
\[
                 \delta_x(\lambda)=r-\operatorname{rk}_G
                                   (A(x)-\lambda B(x)).
\]

There is an independent real tuple \(x'\) such that
\[
              \delta_{x'}(\lambda)>0
                     \ \Longrightarrow\ \lambda
                        \text{ is algebraic over } k(x').           \tag{3}
\]
For each rational \(\rho<r\) consider the proper complex algebraic rank sublevel at \(\rho\) of (2).
For each irreducible component projecting nondensely onto the base exclude its projected closure.
Any remaining component is a hypersurface \(H(X,Y)=0\), with \(H\) irreducible over \(\mathbb C\) and of positive \(Y\)-degree.
Indeed take an irreducible factor of a nonzero equation vanishing on the component which itself vanishes there.
A second equation on that component not divisible by this factor would yield a nonzero base equation by the same Bézout argument.
The component must therefore equal the hypersurface.

Such an \(H\) is proportional to a polynomial over \(k\).
Choose a scalar \(\lambda_0\) and a nonempty Euclidean open set of complex base points where the rank at \(\lambda_0\) is greater than \(\rho\) and the leading coefficient of \(H\) in \(Y\) does not vanish.
These choices are possible by the definition of \(r\) and lower semicontinuity.
For every algebraic base point there, all roots of \(H\) lie in \(k\) by \(P(G)\), since they have rank at most \(\rho\).
These points of the hypersurface are Zariski dense in it.
Otherwise a polynomial not divisible by \(H\) would vanish there, giving a nonzero base equation on the algebraic points in the open set, impossible by Euclidean density.
The linear conditions for a polynomial of total degree at most \(\deg H\) to vanish on these points are over \(k\).
Finitely many span all the conditions.
They have the nonzero complex solution \(H\), so have a nonzero solution over \(k\).
By density and irreducibility that solution is a multiple of \(H\), necessarily by a constant.

Now choose \(x'\) outside all the excluded base sets and the zero sets of all nonzero polynomials over \(k\).
This is possible over the reals, since the list is countable and each proper complex algebraic set is null on the real base by the one-variable root bound and Fubini.
Every loss is detected by some rational sublevel, proving (3).

### Encoding the excess nullities

At any independent real \(x\) there is a projection \(c_x\) and a square affiliated operator \(T_x\) on its corner over \(G\times\mathbb Z\), constructed without \(\lambda\), such that
\[
             \delta_x(\lambda)
                 =\dim\ker(T_x-\lambda c_x)|_{c_x}
                          \qquad(\lambda\in\mathbb C).               \tag{4}
\]
We give the extraction from the [rectangular calculation in C453, (9)–(12)](Yin_C_A0453_v1.md#an-arbitrary-rectangular-pencil), since the background nullity need not vanish here.

Suppress \(x\), write \(t\) for the circle unitary, let \(A_0=A-tB\) and use relative inverses in the affiliated algebra.
Put \(p=A_0^\dagger A_0,\ q=A_0 A_0^\dagger\).
Both have trace \(r\).
If \(r=0\) take the zero corner.
Otherwise set
\[
 C=A_0^\dagger Bp,\qquad D=A_0^\dagger B(1-p),\qquad
 E=(1-q)Bp,\qquad F=(1-q)B(1-p).
\]
The rank of \(A_0+zB\) is \(r\) for each constant \(z\), by the circle integral.
Thus \(F=0\) and \(EC^jD=0\) for \(j\ge0\) by the Schur elimination and specialization in C453, (11).
Set \(v=\bigvee_{j\ge0}\operatorname{ran}(C^jD)\), using range projections, and \(w=p-v,\ C_w=wCw\).
With the central unit \(s=t-\lambda\), the row on the \(v,1-p\) inputs and the \(v\) output is
\((v+s vCv,sD)\).
It is onto, since an annihilating projection in \(v\) would kill all \(C^jD\).
Its kernel dimension is exactly \(\operatorname{tr}(1-p)=h-r\).
The quotient of the full kernel by this row kernel identifies with \(\ker(w+sC_w)\cap\ker(Ew)\) on \(w\).

Put
\[
 u=\bigwedge_{j\ge0}\ker(Ew C_w^j)|_w,\qquad
 L=u C_w u,\qquad b=\bigvee_{j\ge1}\ker L^j|_u,\qquad c=u-b ,
\]
again using projections.
The intersection in the previous paragraph is the kernel of \(u+sL\) on \(u\), since \(s\) is central.
As proved after (12) of C453, \(L_0=cLc\) is invertible on \(c\), and \(b+s b L b\) is invertible on \(b\).
Indeed the kernel of the compression on \(c\) is bounded in dimension by each remaining tail of the increasing kernels defining \(b\), and the other diagonal block is invertible on each such kernel by a finite series.
Triangular elimination and multiplication by \(L_0^{-1}\) leave the kernel of \(T-\lambda c\) for \(T=L_0^{-1}+tc\).
Subtracting \(h-r\) proves (4), with no central vanishing assumption.

### Comparison in the two corners

Fix any independent real tuple \(x\), and take \(x'\) as in (3).
The isomorphism \(k(x)\to k(x')\) fixing \(k\) and sending \(x\) to \(x'\) commutes with complex conjugation since both tuples are real.
Extend it to a field isomorphism \(\theta\) of the two algebraic closures inside \(\mathbb C\).
We need no compatibility with conjugation on the algebraic extensions.

For \(T=T_x,\ c=c_x\) let \(a_{\lambda,j}(x)\) be the dimension increment from \(\ker(T-\lambda c)^{j-1}\) to \(\ker(T-\lambda c)^j\) in the corner, with zeroth kernel zero.
Write \(D(x)\) for the dimension of the kernel of \(T\otimes c-c\otimes T\) on \(c\otimes c\).
We claim
\[
 \begin{split}
   a_{\lambda,j}(x)&=a_{\theta(\lambda),j}(x')
                &&(\lambda\text{ algebraic over } k(x),\ j\ge1),\\
   D(x)&=D(x').                                                     \tag{5}
 \end{split}
\]

First consider finite expressions in the base matrices using sums, products, adjoints, relative inverses and supports.
Push adjoints to the input matrices using \((R^\dagger)^*=(R^*)^\dagger\).
Over the affiliated ring the graphs of these operations are given by finite systems of linear equations over the base, with auxiliary coordinates.
In particular \(v=R^\dagger u_0\) means \(v=R^*w_0\) for some \(w_0\) and \(R^*Rv=R^*u_0\).
The first condition selects the initial module and the second gives the unique inverse image there of the range component of \(u_0\).
Finite joins are range projections of block rows and finite meets use complements.
The dimension of any coordinate projection of a solution module is the difference of the nullity of the system and that of the system with the projected coordinates set to zero, by [C158](Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems).

For the first line of (5), use the equations for these graphs and the terminal kernel equations, in which \(\lambda\) occurs only by scalar multiplication.
There is no conjugate of \(\lambda\) to be transported.
After clearing denominators the required ranks agree by \(J_n(G\times\mathbb Z)\) applied to \((x,\lambda)\) and \((x',\theta(\lambda))\), which have exactly the same \(k\)-relations.
For the second line the two inclusions in the tensor product preserve relative inverses by their defining identities.
Use the same finite systems on \((G\times\mathbb Z)^2\) and \(I_n((G\times\mathbb Z)^2)\).
Both induction hypotheses are available by the circle step and the assumed powers up through \(G^{2^n}\).
The kernel on a corner may equivalently be computed by extending the operator by zero and subtracting the dimension of the complementary corner.

These comparisons pass to the countable joins and meets defining \(T,c\).
An increasing sequence of projections converges in rank to its join because the rank distance is the trace difference, and likewise for decreasing meets.
All the finite operations above are rank continuous by [C417, (8)](Yin_C_A0417_v1.md#operations-and-limits).
The formulas have only finitely many nested stages of taking limits.
At each stage one may truncate the outer sequence far enough at both evaluations, then approximate the finitely many earlier expressions simultaneously at both evaluations.
Tensor products also converge in rank in the fixed ambient sizes, since the rank of an elementary tensor is the product of the ranks by its supports.
Finally the absolute difference in nullities is bounded by the rank of the difference.
This proves (5).

By [C453, (1)](Yin_C_A0453_v1.md#statement) with the two inherited unnormalized traces,
\[
                     D(x)=\sum_{\lambda\in\mathbb C}
                                      \sum_{j\ge1}a_{\lambda,j}(x)^2 . \tag{6}
\]
At \(x'\) the full sum is over the algebraic closure of \(k(x')\), by (3) and (4), since injectivity implies injectivity of all positive powers.
The terms over the algebraic closure of \(k(x)\) alone already give that full sum at \(x\), by (5).
All remaining terms are nonnegative, so they vanish.
In particular \(\delta_x(y)=0\) whenever \(y\) is transcendental over \(k(x)\).
This proves \(I_{n+1}(G)\), and the algebraic extension step proves \(J_{n+1}(G)\).
The induction is complete.
Every finite complex tuple is algebraic over such a real base, by taking a transcendence basis from the real and imaginary parts, proving part 1.

### Consequences for fields and marked convergence

By (1) any rank sublevel contains \(V_a\) for each point \(a\) in it.
It is already complex Zariski closed by C128.
To see that it is defined over \(k\), take a complex polynomial vanishing there and expand its coefficients in a finite linearly independent list over \(k\).
For each \(a\) its restriction to \(V_a\) is zero.
The component polynomials over \(k\) then vanish on \(V_a\cap k^s\) separately, hence on \(V_a\) by the algebraic point density proved above.
Thus the equations over \(k\) suffice.

For a matrix over \(KG\) use a tuple listing all its coefficients as parameters.
The two embeddings restricted to the finitely generated coefficient field extend to its compositum with \(k\) with a common action on \(k\), by the [finite Galois argument in C476](Yin_C_A0476_v1.md#algebraic-extensions-of-the-parameter-field).
The image tuples therefore have the same relations over \(k\).
Apply (1) to the matrix with these coefficients replaced by indeterminates.
For finite rational expressions, the [actual systems of C347](Yin_C_A0347_v3.md#an-actual-linear-system-and-its-spectral-comparison) give definedness by full rank of successive square pivots and rank by subtracting the pivot size from a block rank.
No adjoint operation on a transported scalar is part of a rational expression here.
If an eigenvalue were transcendental over \(K\), it would be transcendental over the compositum with \(k\) of the finitely generated field of the coefficients.
Replacing it by any scalar transcendental over that countable compositum would preserve the relations and hence the positive nullity.
There are uncountably many such scalars, contradicting countability of eigenvalues by [C453](Yin_C_A0453_v1.md#argument).
This proves part 2.

Under \(\mathsf{DC}\), [C488](Yin_C_A0488_v1.md#decision-reviewed-one-parameter) supplies \(P(J)\) for all groups.
The lattice implication follows by taking ranks at algebraic points in (1) approaching the supremum on the same group.
For marked convergence take first any fixed integral word matrix, padded to square if necessary.
It has fixed finite circuit cost on all groups.
By [C482, (3)](Yin_C_A0482_v1.md#decision-reviewed-fixed-template) its integral of the negative part of the logarithm on the positive spectrum is uniformly bounded.
Hence its positive singular mass up to \(\epsilon<1\) is at most \(C/|\log\epsilon|\) with a fixed constant for that word matrix.
The squared singular laws converge weakly by trace moments and a common norm bound.
Continuous cutoffs at zero now give nullity and rank convergence.

For algebraic coefficients take the multiplication representation on a rational basis of a common number field and clear denominators.
The sum of ranks over its finitely many embeddings converges by the integral case.
For each summand the rank at the limit is at most the lower limit of the ranks, by weak convergence and the open positive half-line.
Thus every summand converges to its own limit rank.

Finally fix the complex coefficient tuple \(a\) and the corresponding matrix polynomial \(M\).
The variety \(V_a\) and its dense set of algebraic points are common to all groups.
Use [the uniform interpolation of C476](Yin_C_A0476_v1.md#uniform-interpolation-and-marked-limits) with \(h_l\) the dimension of the restrictions to \(V_a\) of scalar polynomials of degree at most \(l\), and \(d\) a degree bound for \(M\).
Choose \(h_{l+d}\) algebraic points giving independent evaluations on that space of degree at most \(l+d\).
For each group the average of their ranks lies between \(r_G h_l/h_{l+d}\) and \(r_G\), where \(r_G=\operatorname{rk}_G M(a)\) by (1).
Indeed polynomial multiplication on the degree \(l\) input space has rank at most the sum at the chosen points by evaluation on the output, and at least \(h_l r_G\) by evaluating at independent points of maximal rank.
The latter points exist by C128.
Since \(h_l/h_{l+d}\to1\) and the sizes are fixed, this is a uniform approximation.
Convergence for every finite average proves convergence at \(a\).
If any asserted consequence of \(\mathsf{DC}\) fails, the failure of \(\mathsf{DC}\) gives an unbounded ratio in C482 and hence the Gram matrix claimed in part 3.

## Current assessment

[Selected decision](#decision-reviewed-complex-induction)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-13T20:24 |
| status | open |
| reason | The induction, the comparison of the two corner kernels and the precise hypotheses for marked convergence await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Reduction to one parameter on direct powers and consequences for fields, the three rank lattices and marked groups. |
| argument | [Argument](#argument) | Whole proof including the generic hypersurfaces, the excess nullity of a singular pencil and the full tensor square sum. |
| dependency | [C128](Yin_C_A0128_v1.md#decision-rank-strata-at-fixed-support) | Rank sublevels and interpolation on an irreducible variety. |
| dependency | [C476](Yin_C_A0476_v1.md#algebraic-extensions-of-the-parameter-field) | Primitive element, absolute irreducibility, common extensions over the constants and the later uniform interpolation, without its logarithmic bound. |
| dependency | [C453](Yin_C_A0453_v1.md#decision-reviewed-tensor-differences) | Equations (1) and (9)–(12), including the triangular elimination after (12) and countability of eigenvalues. |
| dependency | [C158](Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems) | Relative inverses and dimensions of images of solution spaces. |
| dependency | [C417](Yin_C_A0417_v1.md#operations-and-limits) | Rank continuity of the finite operations and limits of projections. |
| dependency | [C347](Yin_C_A0347_v3.md#an-actual-linear-system-and-its-spectral-comparison) | Rational expressions using actual inverses. |
| dependency | [C488](Yin_C_A0488_v1.md#decision-reviewed-one-parameter) | The sole input giving one-parameter maximality from individual determinant class for all groups. |
| dependency | [C482](Yin_C_A0482_v1.md#decision-reviewed-fixed-template) | Uniform bound for each integral word matrix under determinant class and the injective Gram matrix consequence. |

### Decision reviewed-complex-induction

| Field | Value |
| --- | --- |
| date | 2026-12-13T20:32 |
| status | proved |
| reason | The field comparison transports the algebraic generalized eigenspaces and the full tensor square sum. Equality of those sums excludes every extra rank drop. The marked assertion uses the separate integral circuit estimate under determinant class on all groups. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Reduction to one parameter on direct powers and consequences for fields, the three rank lattices and marked groups. |
| argument | [Argument](#argument) | Whole proof including the generic hypersurfaces, the excess nullity of a singular pencil and the full tensor square sum. |
| dependency | [C128](Yin_C_A0128_v1.md#decision-rank-strata-at-fixed-support) | Rank sublevels and interpolation on an irreducible variety. |
| dependency | [C476](Yin_C_A0476_v1.md#algebraic-extensions-of-the-parameter-field) | Primitive element, absolute irreducibility, common extensions over the constants and the later uniform interpolation, without its logarithmic bound. |
| dependency | [C453](Yin_C_A0453_v1.md#decision-reviewed-tensor-differences) | Equations (1) and (9)–(12), including the triangular elimination after (12) and countability of eigenvalues. |
| dependency | [C158](Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems) | Relative inverses and dimensions of images of solution spaces. |
| dependency | [C417](Yin_C_A0417_v1.md#operations-and-limits) | Rank continuity of the finite operations and limits of projections. |
| dependency | [C347](Yin_C_A0347_v3.md#an-actual-linear-system-and-its-spectral-comparison) | Rational expressions using actual inverses. |
| dependency | [C488](Yin_C_A0488_v1.md#decision-reviewed-one-parameter) | The sole input giving one-parameter maximality from individual determinant class for all groups. |
| dependency | [C482](Yin_C_A0482_v1.md#decision-reviewed-fixed-template) | Uniform bound for each integral word matrix under determinant class and the injective Gram matrix consequence. |
| review | [Independent finding R431](../audits/reviews/Yin_R_A0431_v1.md#finding) | Whole proof, including the finite range of powers, the algebraic extension of a real base, corner nullities and the additional determinant hypothesis for marked convergence. |
