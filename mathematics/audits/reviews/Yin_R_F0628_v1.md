---
author: Yin
---

# Independent review of the projected inverse and the two response estimates

## Finding

At 2026-12-26T15:12 UTC I found the full [statement and proof](../../claims/Yin_C_F0624_v1.md#statement) correct at the scope of the [candidate decision](../../claims/Yin_C_F0624_v1.md#decision-probes-candidate).
I was the isolated reviewing agent for Yin and took no part in developing the proof.
I read the fixed candidate first, then its six listed mathematical inputs at their uses and the indicated part of the Task.
I received no development discussion, author defense or prior review finding.
The checks below concern the finite systems and the deterministic implications at a fixed level.
Existence of the prescribed directions and convergence for singular samples remain outside this result.

### Diagonal blocks and projections

Put \(A=Q_b,\ W=I^*\mathcal D,\ C_1=I^*J_c^*\).
The domain and codomain of \(A\) have dimension \(p q^2 n\), and both nullities are \(d=pqk\).
In particular \(0\le d_X,d_Y\le \min(d,p|O_1|)\).
The polynomial count of triples \((k,d_X,d_Y)\) is for fixed \(O_1\).
Allowing all subsets \(O_1\) still gives a finite union for almost sure transversality, without any polynomial count of those subsets.

For \(d_X>0\) and an orthonormal frame \(N\) of \(X_1\), the projection is \(P_X=I_{\mathcal E}-G_X(N^*G_X)^{-1}N^*\).
Conditionally on the samples, the union bound for column distances gives
\[
 \Pr\{s_{\min}(N^*G_X)<r/\sqrt{d_X}\}\le d_X n r^2.
\]
Indeed, projecting along the other columns leaves at least one complex Gaussian coordinate and some input coefficient has modulus at least \(1/\sqrt{d_X}\) on the unit sphere.
Taking \(r=n^{-(B+2)/2}\) and using \(\mathbb E\|G_X\|_F^2=O(n)\) gives the claimed polynomial bound by Markov's inequality, also for \(Y_1\).
A zero width gives the identity projection.
The probability estimate concerns the original sample, whereas the simultaneous rank assertions only require finitely many samples independent of the Gaussian choices.

I ordered the unknowns as \((\xi,a,b'),x,(w,b)\), with row groups \((3,6),(1),(2,4,5)\) of (1), counting the last three constraints separately.
This gives a block lower triangular matrix.
In the first block \(\pi_{\ker A}W^*\) has rank \(d_Y\) by adjunction and kernel \(Y_1^\perp\).
The complementary columns of \(\pi_{\ker A}S_\xi\) force \(b'=0\), so \(f-G_Y a=P_Y f\).
The restriction of \(T_\xi^*\) to \(\ker A^*\) fixes the lift uniquely.
In the last block \(\pi_{\ker A}S_w\) is invertible, giving \(b=0\).
The map \(T_w^*\) is bijective on \(\ker A^*\cap\ker W\) onto its \(d-d_X\) coordinates.
Thus the gauged \(Ww\) can be chosen uniquely in \(X_1\) to put \(C_1x+Ww\) in \((\operatorname{ran}G_X)^\perp\), exactly the projection \(P_X^*C_1x\).
Both outer diagonal blocks are square and nonsingular by the homogeneous solves, including at the extreme allowed dimensions.

In \(H_E\), elimination of \(r\) and the denominator component of \(c\) leaves the auxiliary block \(Q^*QQ^*+UV^*\).
Its projection onto \(K\) forces \(V^*u=0\) for right sides in \(K^\perp\).
The restriction of \(Q^*QQ^*\) from \(L^\perp\) to \(K^\perp\) has singular values \(\sigma^3\) for the nonzero singular values \(\sigma\) of \(Q\).
Its inverse between those spaces and the two outer \(Q^*\) factors give \(\sigma\cdot\sigma^{-3}\cdot\sigma=\sigma^{-1}\) in the singular bases, recovering \(Q^\dagger\).
This gives Schur complement \(R-z\) and a nonzero level-independent determinant factor even for maximal nullity.
All added coefficients are fixed on the stated family, leaving \(p+2q+2pq^2\) physical channels for the letter change.

### Left solutions

Writing the last three adjoint variables as \(a',b_1,b_2\), I obtain
\[
\begin{aligned}
 H_E^* x' + C_1^*G_Xa' &= C_1^*g,\\
 A\zeta+W^*G_Xa'+T_w b_1 &=W^*g,\qquad S_w^*\zeta=0,\\
 A\widetilde w+T_\xi b_2&=0,\qquad S_\xi^*\widetilde w=0,\\
 G_Y^*(C_1x'+W\widetilde w)&=0 .
\end{aligned}
\]
The same projections now give \(b_1=b_2=0,\ g-G_Xa'=P_Xg\) and output \(P_Y^*C_1x'=\mathcal B_z^*g\).
The right border vanishes by \(V^*u=0\).
On the left, projecting \(VU^*r'+Qu'=0\) onto \(L\) gives \(U^*r'=0\).
This verifies both equations with \(H_0\) and the two norm bounds.
For holomorphic dependence the left matrix is the row matrix \(J_g^*\mathscr L_z^{-1}\) or its ordinary transpose, equivalently the conjugate of the adjoint solution matrix in column form.
Jacobi's identity with complementary transposed index sets and Cauchy–Binet require only one determinant factor per minor.
The affine matrix has order \(O(n)\), giving the asserted degree.

### Order of the constraints and differentiation

The rectangular determinant identity applies since \(U(y)D_\lambda V(y)=\Delta(y)+\lambda fg\).
The coefficient of \(\lambda\) uses the adjugate even at singular corners.
Write \(\alpha_j,\beta_j\) for the primary coefficients and put \(e(y)=\sum_j\alpha_jZ_t\beta_j y_j\).
Reducing only \(H_t\) on the cube changes the ordinary polynomial \(H_s\) solely by \(\sum_j\alpha_j Z_t\beta_j(y_j-y_j^2)\) in its first row of blocks, second column.
The constant term is preserved and the differential agrees on \(\ker e\).
In particular the quadratic difference stays in the form
\[
 (\alpha Z_t I_i)(u Z_s\beta)+(\alpha Z_t v_0)(\pi_i Z_s\beta).
\]
Reducing its diagonal too would put data from the second change into the linear correction.

For the Boolean estimate one may take \(m=b,\ h=D_0^2,\ k=0,\ d=4D_0+2\) in its notation.
Use as linear forms the entries of \(e,\alpha Z_t I_h,\alpha Z_t f,\pi_h Z_t\beta,g Z_t\beta\) and of
\[
 \alpha Z_t I_i,\quad\alpha Z_t v_0,\quad
 u Z_s\beta,\quad\pi_i Z_s\beta,\quad
 u Z_t\beta,\quad\pi_i Z_t\beta .
\]
The latter six blocks cover both orders of the resolvent difference, so a fixed length \(l=9D_0^2+2D_0\) suffices before \(i,u,v_0\) are specified.
Only the first five blocks and the lemma's exclusions from \(B_t\) enter \(\Gamma_t\).
I checked the lemma's order of choices through its degree induction.
The diagonal completion uses only the square-free array and the dimension bounds, while the disjoint bases that depend on the linear map cost further coordinate deletions.
Both determinant coefficients use at most \(2D_0+1\) entries of weight at most two per monomial and admit the same deletions.
For a finite menu one can intersect the surviving conditions and take the union of deletions over probe pairs.
Even for all pairings of two lists the lemma's displayed removal count per degree is affine in \(l,k\) at fixed \(h,d\), so including all probe forms together costs at most linearly many removals in the two list lengths.

Since \(DB_t(0)=0\), the two derivatives supplied by the lemma equal \(DF(0),DP(0)\) on these directions.
The differential is \(DP(0)[y]=gZ_s f\,DF(0)[y]-gZ_s\Delta(y)Z_s f\), with \(DF(0)[y]=\operatorname{Tr}(Z_s\Delta(y))\).
Under the paired response hypotheses, the common linear constraints and \(Z_s-Z_t=Z_t(L_t-L_s)Z_s=Z_s(L_t-L_s)Z_t\) give
\[
 \alpha Z_s(I_h,f)=UuZ_s(I_h,f),\qquad
 \binom{\pi_h}{g}Z_s\beta=\binom{\pi_h}{g}Z_s v_0 V .
\]
Taking the trace and the scalar contraction verifies (5), including the plus signs.
The specialization \(U=a_0 b_0^{\mathsf T}, V=0\) gives (4) without conjugating \(b_0\).

### Grouped maxima and scope

More than \(2D_0\) columns from \(\Delta(y)\) are dependent for each \(y\), even in the determinant with the rank-one probe addition.
For \(M>0\) the maximizing pair therefore has Boolean degree at most \(2D_0\) and mean square at least \(M^2/D'\).
Splitting at \(M/\sqrt{2D'}\) gives good fraction at least \(1/(2D'-1)\).
The product box bound applies to independent strings in the disjoint groups.
Its lower bound eventually exceeds the collision probability bound \(b2^{-L}\) since \(D'\) grows at most polynomially in \(L\) at fixed \(b,D_0\).
At the determinant maximizer on this retained cube, the same pair still has cofactor modulus at least \(M/\sqrt{2D'}\).
Dividing by the base determinant modulus gives (6) for every pair, with \(M_0=1\).
The zero maximum case works directly.
The affine reparametrization preserves the common primary increments.
The final division in (4) uses the positive lower bound on the selected row and presupposes the response hypotheses at that base for each tested probe.
No additional gap remains in these implications.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0624_v1.md#statement) | All finite-sample, Gaussian and deterministic assertions with the stated response hypotheses. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0624_v1.md#argument) | Whole proof from the augmented equations through the last division. |
| [Finding](#finding) | [Square system](../../claims/Yin_C_F0624_v1.md#pencil) | Triangular solves, projections, adjoint, channels and polynomial degree. |
| [Finding](#finding) | [Derivative](../../claims/Yin_C_F0624_v1.md#derivative) | Common constraints, deletions, cofactor derivative and (4). |
| [Finding](#finding) | [Paired directions](../../claims/Yin_C_F0624_v1.md#paired) | Trace and scalar contraction in (5). |
| [Finding](#finding) | [Grouping](../../claims/Yin_C_F0624_v1.md#selection) | Simultaneous bounds (6) and their use at the chosen level. |
| [Finding](#finding) | [Singular evaluations](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Motivation for the finite Moore–Penrose system only. |
| [Finding](#finding) | [Middle block](../../claims/Yin_C_F0621_v1.md#border) | Finite kernel, determinant and inverse identities for arbitrary nullity. |
| [Finding](#finding) | [Complementary minors](../../claims/Yin_C_F0506_v1.md#inverse) | Jacobi identity for the affine matrix and fixed maps. |
| [Finding](#finding) | [Rectangular identity](../../claims/Yin_C_F0591_v2.md#ratio) | Low-rank determinant expansion only. |
| [Finding](#finding) | [Boolean estimate](../../claims/Yin_C_F0570_v1.md#statement) | Choice of exclusions, weighted degree, common deletions and uniformity in linear forms. |
| [Finding](#finding) | [Degree induction](../../claims/Yin_C_F0570_v1.md#lower) | Dependence of removal bounds and linear correction on the data. |
| [Finding](#finding) | [Comparable corners](../../claims/Yin_C_F0571_v1.md#primary) | Sign monomials and grouping for one maximizing polynomial. |
| [Finding](#finding) | [Box inequality](../../claims/Yin_C_F0442_v1.md#box) | Product bound for the indicator of good strings. |
