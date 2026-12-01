---
author: Yin
---

# Exact cyclic graph support from the complete deformation series

## Statement

Use the actual torsion-free double from [C121 v1](../claims/Yin_C_A0121_v1.md#statement):
\[
 V=\ker\bigl(\operatorname{SL}_3(\mathbb Z)\longrightarrow
                         \operatorname{SL}_3(\mathbb F_3)\bigr),\qquad
 a=I+9E_{13},\quad b=I+3E_{12},\quad H=\langle b\rangle,
 \qquad G=V_1*_H V_2.
\]
For arbitrary finite complex group-ring elements \(U_1\in\mathbb CV_1\) and \(U_2\in\mathbb CV_2\), put
\[
 L=(a_1+b,U_1),\qquad R=(U_2,a_2-b),\qquad Y=L+R.
 \tag{1}
\]
Let \(p\) be the kernel projection of \(Y\), let \(P\) be the complete graph projection of \(L\) on this kernel, and set
\[
 P=\pi_{\{(x,Lx):\,Yx=0\}}\in M_3(\mathcal N(G)),\qquad
 Q=s(E_H(P)).
 \tag{2}
\]
The coordinate order in (2) is input, input, output.
Write \(K=\mathbb C(b)\) and \(\Lambda=\mathbb C[b^{\pm1}]\).

Then \(Q\in M_3(K)\), and exactly one of the following occurs.

* There are \(w=c b^k\in\Lambda^\times\), with \(c\in\mathbb C^\times\), \(k\in\mathbb Z\), and \(u_0\in\Lambda\) such that
  \[
    U_1=-a_1w^{-1}+u_0,\qquad
    U_2=-a_2w+b(w-1)-u_0w.
    \tag{3}
  \]
  In this case, for \(v=(1,w,b+u_0w)^{\mathsf T}\),
  \[
                       P=Q=v(v^*v)^{-1}v^*,
                       \qquad \operatorname{rk}_K Q=1.
    \tag{4}
  \]
* No such pair exists, and \(Q=I_3\).

Equivalently, expand the two original graph rows
\[
                    (L,-I),\qquad (R,I)
    \tag{5}
\]
over the finitely many left \(H\)-cosets meeting their supports.
Their common right kernel over \(K\), obtained from the resulting finite Laurent coefficient matrix, is nonzero exactly in case (3).
It then has dimension one over \(K\).
In particular there is no rank-two expected graph support in this row family.

Every input for which the collected support of either \(U_j\) generates the corresponding nonabelian vertex has \(Q=I_3\), without adding a marker.
The [Hardy defect](../claims/Yin_C_A0120_v1.md#statement) is finite for every input in (1), and is zero in the full-support case.
This determines the indicated supports but supplies no new unknown row rank, no all-matrix theorem for \(V\) or \(G\), and no reduction of arbitrary torsion-free groups to these doubles.

## Argument

### The known rank and the normal twist

Retain the finite quotient representation \(\pi\) and its paired auxiliary spaces \(E_1,E_2\) of dimension \(d\) from [C121 v1](../claims/Yin_C_A0121_v1.md#the-finite-quotient-detecting-the-commutator).
In their identified paired bases,
\[
 \pi(b)=\begin{pmatrix}B_0&0\\0&B_0\end{pmatrix},\qquad
 \pi(a)=\begin{pmatrix}r&c_0\\c_0&r\end{pmatrix}.
 \tag{6}
\]
Here \(B_0,r,c_0\) are diagonal complex matrices and \(c_0\) is invertible.
Write \(\zeta_j\) for the \(j\)-th diagonal entry of \(B_0\).
For every \(|t|=1\), keep \(\pi\) on \(V_1\) and conjugate it by \(\operatorname{diag}(tI_d,I_d)\) on \(V_2\).
Agreement on \(H\) gives a unitary representation \(\pi_t\) of the actual double.
Its regular twist extends normally to
\[
 \Phi_t:\mathcal N(G)\longrightarrow M_{2d}(\mathcal N(G)),
 \qquad \Phi_t(g)=\lambda_G(g)\otimes\pi_t(g),
 \qquad \operatorname{rk}\Phi_t(T)=2d\operatorname{rk}_G T.
 \tag{7}
\]
The last equality holds for all bounded rectangular matrices, by the fiberwise unitary intertwiner and its action on spectral projections, as in [C118](../claims/Yin_C_A0118_v1.md#regular-trace-identity-and-the-specialization) and [C123](../claims/Yin_C_A0123_v1.md#a-polynomial-with-affiliated-coefficients).
Thus bounded measurable edge coefficients are allowed in (7).
No trace statement for a nonunitary representation is used.

Let \(L_{ij},R_{ij}\) denote the unbent twisted auxiliary blocks of \(L,R\), each with \(d\) output coordinates and \(2d\) input coordinates.
The first entry of \(L_{12}\) is \(\lambda_G(a_1)\otimes c_0\), and the second entry of \(R_{21}\) is \(\lambda_G(a_2)\otimes c_0\).
They are boundedly invertible.
The [rectangular corner inequality](../claims/Yin_C_A0123_v1.md#statement) consequently gives
\[
                        \operatorname{rk}_G Y=1,\qquad
                        \operatorname{tr}p=\operatorname{tr}P=1.
 \tag{8}
\]
The graph trace equality follows from the bounded-below right-equivariant map \(x\mapsto(x,Lx)\) on \(\ker Y\).
This known full row rank is a premise of the support argument.

### A fixed pivot independent of the graph relation

For a bounded edge row \(\eta=(\eta_1,\eta_2,\eta_3)\in M_{1,3}(\mathcal N(H))\), put \(\eta_x=(\eta_1,\eta_2)\) and
\[
                         T_\eta=
                      \begin{pmatrix}Y\\ \eta_x+\eta_3L\end{pmatrix}.
 \tag{9}
\]
By the definition of the full graph and (8),
\[
                    \eta P=0
           \quad\Longleftrightarrow\quad
                    \operatorname{rk}_G T_\eta=1.
 \tag{10}
\]
For the reverse implication the kernel of \(T_\eta\) is contained in the kernel of \(Y\), and their equal traces make the two projections equal.

If \(\eta_i=f_i(b)\) under the circle functional calculus, its twist has the two identical diagonal blocks
\[
 \Phi_t(\eta_i)=\operatorname{diag}(\alpha_i,\alpha_i),\qquad
 \alpha_i=\operatorname{diag}\bigl(f_i(\zeta_1 b),\ldots,f_i(\zeta_d b)\bigr).
 \tag{11}
\]
This formula is independent of \(t\), and follows from normal functional calculus applied to (6).

Twist (9), multiply each auxiliary \(E_2\) output row by \(t\), and order the output blocks as the two \(Y\)-blocks, then the two lower-row blocks, using order \(E_2,E_1\) inside each pair.
Order the input blocks initially as
\[
                 (x_{1,E_1},x_{2,E_1},x_{1,E_2},x_{2,E_2}).
 \tag{12}
\]
The upper two block rows are
\[
 N(t)=
 \begin{pmatrix}
 tL_{21}+R_{21}&t(L_{22}+R_{22})\\
 L_{11}+R_{11}&L_{12}+tR_{12}
 \end{pmatrix},
 \tag{13}
\]
and the lower two block rows are
\[
 Z_\eta(t)=
 \begin{pmatrix}
 t\alpha_3L_{21}&t(\alpha_x+\alpha_3L_{22})\\
 \alpha_x+\alpha_3L_{11}&\alpha_3L_{12}
 \end{pmatrix},
 \qquad \alpha_x=(\alpha_1,\alpha_2).
 \tag{14}
\]
Together these form a matrix polynomial \(F_\eta(t)\) of degree at most one with bounded coefficients.
For unit phases its rank is \(2d\operatorname{rk}_G T_\eta\).

Now put the second and third input blocks from (12) first, leaving the first and fourth blocks last.
Write the resulting block matrix as
\[
 F_\eta(t)=
 \begin{pmatrix}
 \mathsf P(t)&\mathsf C(t)\\
 \mathsf D_\eta(t)&\mathsf E_\eta(t)
 \end{pmatrix},
 \tag{15}
\]
with all four blocks of size \(2d\).
The upper blocks do not depend on \(\eta\).
The selected pivot at zero is
\[
 \mathsf P(0)=
 \begin{pmatrix}
 A_2&0\\
 V_0&A_1
 \end{pmatrix},
 \quad
 A_j=\lambda_G(a_j)\otimes c_0,\qquad
 V_0=L_{11}^{(2)}+R_{11}^{(2)}.
 \tag{16}
\]
A superscript \((2)\) denotes the second original input block.
All these entries are matrices over \(\mathbb CG\).
Moreover
\[
 \mathsf P(0)^{-1}=
 \begin{pmatrix}
 A_2^{-1}&0\\
 -A_1^{-1}V_0A_2^{-1}&A_1^{-1}
 \end{pmatrix}
 \tag{17}
\]
also has entries in \(\mathbb CG\), because the two diagonal inverses are group monomials times constant matrices.
Writing \(\mathsf P(t)=\mathsf P(0)+t\mathsf P_1\), its inverse is bounded and analytic on a disc about zero, with norm-convergent expansion
\[
 \mathsf P(t)^{-1}
  =\sum_{k\ge0}(-t)^k
       \bigl(\mathsf P(0)^{-1}\mathsf P_1\bigr)^k\mathsf P(0)^{-1}.
 \tag{18}
\]
Every coefficient in (18) is still a finite group-ring matrix.

### All Taylor coefficients give exactly the graph relations

On that disc define
\[
 \mathsf H_\eta(t)=\mathsf E_\eta(t)
                   -\mathsf D_\eta(t)\mathsf P(t)^{-1}\mathsf C(t).
 \tag{19}
\]
Bounded invertible block elimination gives
\[
             \operatorname{rk}F_\eta(t)
                         =2d+\operatorname{rk}\mathsf H_\eta(t).
 \tag{20}
\]
We claim that \(\eta P=0\) if and only if every Taylor coefficient of (19) vanishes.

First assume \(\eta P=0\).
Equations (7) and (10) make \(\operatorname{rk}F_\eta(t)=2d\) at every unit phase.
For any complex \(t_0\), the [finite-evaluation inequality](../claims/Yin_C_A0022_v1.md#simultaneous-generic-rank-and-degeneration) applied to \(M>1\) distinct unit phases gives
\[
          (M-1)\operatorname{rk}F_\eta(t_0)\le M(2d).
 \tag{21}
\]
Letting \(M\) tend to infinity proves \(\operatorname{rk}F_\eta(t_0)\le2d\) everywhere.
On the disc of (18), (20) and faithfulness imply \(\mathsf H_\eta(t)=0\).
Uniqueness of the norm-convergent analytic series gives zero for every coefficient.

Conversely, if every coefficient vanishes, (18)--(20) give \(\operatorname{rk}F_\eta(t)=2d\) on a disc about zero.
Apply the same inequality at \(t_0=1\), now evaluating at arbitrarily many distinct points in this disc.
It follows that \(\operatorname{rk}F_\eta(1)\le2d\).
The upper rows at \(t=1\) have rank \(2d\) by (7)--(8), so equality holds.
The normal twist at the unit phase \(1\) gives \(\operatorname{rk}_G T_\eta=1\), and (10) proves \(\eta P=0\).
This step does not continue the inverse pivot along a path to \(1\), and does not assume that \(\mathsf P(1)\) is invertible.

### Left edge linearity and finite Laurent equations

The lower rows (14) are linear on the left in the three matrices
\[
                         \Delta_i=\operatorname{diag}(\alpha_i,\alpha_i).
 \tag{22}
\]
Explicitly, before the column permutation, their three coefficient matrices are
\[
 \begin{aligned}
 D_1(t)&=
 \begin{pmatrix}0&0&tI_d&0\\I_d&0&0&0\end{pmatrix},\\
 D_2(t)&=
 \begin{pmatrix}0&0&0&tI_d\\0&I_d&0&0\end{pmatrix},\\
 D_3(t)&=
 \begin{pmatrix}tL_{21}&tL_{22}\\L_{11}&L_{12}\end{pmatrix},
 \qquad Z_\eta(t)=\sum_{i=1}^3\Delta_iD_i(t).
 \end{aligned}
 \tag{23}
\]
Permuting columns merely separates these fixed matrices into their pivot and remaining parts.
Since the pivot and its inverse are independent of \(\eta\), (18)--(19) consequently have the form
\[
                  \mathsf H_\eta(t)
                      =\sum_{k\ge0}t^k
                           \sum_{i=1}^3\Delta_i Z_{i,k},
                  \qquad Z_{i,k}\in M_{2d}(\mathbb CG).
 \tag{24}
\]
This is the needed left linearity; an inverse depending on \(\eta\) would not give (24).

Fix a matrix entry of a coefficient in (24).
The diagonal entry in row \(\mu\) of \(\Delta_i\) is \(f_i(\zeta_\mu b)\), where the list of \(\zeta_j\)'s is repeated for the two output blocks.
Group the finite supports of the three corresponding entries of \(Z_{i,k}\) into right cosets \(Hx\), and write
\[
                    (Z_{i,k})_{\mu\nu}
                          =\sum_x p_{i,x}(b)x,\qquad p_{i,x}\in\Lambda.
 \tag{25}
\]
The three decompositions use a common finite list of representatives, allowing zero coefficients.
Entries of \(f_i(\zeta_\mu b)\) have \(L^2\) Fourier support in \(H\); multiplication on the right by \(x\) gives support in \(Hx\).
Orthogonality of distinct right cosets shows that this matrix coefficient is zero precisely when, for every \(x\),
\[
                  \sum_{i=1}^3 f_i(\zeta_\mu z)p_{i,x}(z)=0
                    \quad\text{for Haar-almost every }z\in\mathbb T.
 \tag{26}
\]
Boundedness of the \(f_i\)'s suffices here; no finite Fourier support of \(\eta\) is imposed.
Make the Haar-preserving substitution \(w=\zeta_\mu z\).
Equation (26) is exactly
\[
                 \sum_{i=1}^3 f_i(w)p_{i,x}(\zeta_\mu^{-1}w)=0.
 \tag{27}
\]
Thus all Taylor conditions are Laurent polynomial coefficient equations on the original, untwisted row \(f=(f_1,f_2,f_3)\).
The coefficient rotation in (27) uses \(\zeta_\mu^{-1}\).
There is no conjugation of the unknown functions in this step.

Let \(\mathcal A\subset\Lambda^3\) be the countable set of coefficient columns in (27), for all Taylor orders, entries and cosets.
Their \(\Lambda\)-submodule is finitely generated: for completeness, an ideal \(I\) of \(\Lambda\) is generated by a generator of the polynomial ideal \(I\cap\mathbb C[z]\).
Indeed a Laurent polynomial in \(I\) can be multiplied by a power of \(z\) to enter this intersection, and the polynomial ideal is principal by Euclidean division.
The image of a submodule of \(\Lambda^n\) under its first coordinate is therefore principal.
If that image is nonzero, choose a vector mapping to a generator, subtract its suitable Laurent multiples, and apply the same argument to the coordinate-zero kernel on the remaining \(n-1\) coordinates.
If the image is zero, the entire submodule already lies in those remaining coordinates.
Induction gives finite generation, and the generators are finite combinations of the original columns.
This is the Laurent module finite-generation step, not a bound on a Taylor cutoff.

For the measurable solution space an even smaller determining family suffices.
Take a basis of the \(K\)-span of \(\mathcal A\) consisting of original columns, and write them as a \(3\)-by-\(r\) Laurent matrix \(C\), with \(0\le r\le3\).
Every other column is a \(K\)-linear combination of these columns.
Rational functions have only finitely many poles on the circle, so \(fC=0\) implies each remaining equation almost everywhere.
There are only countably many equations, and their exceptional sets have Haar measure zero even after taking their union.
Conversely the original conditions include these selected columns.
Combining this with the preceding subsection gives
\[
                  \eta P=0
                     \quad\Longleftrightarrow\quad
                  f(z)C(z)=0\quad\text{almost everywhere}.
 \tag{28}
\]
No uniform upper bound for the orders at which the basis columns occur has been proved.
In particular a constant rank observed in finitely many initial Taylor coefficients does not certify that the span has stabilized.

### Rationality of the full expected support

For \(r>0\), let \(C^\#\) denote the transpose combined with complex conjugation of coefficients and the substitution \(z\mapsto z^{-1}\).
On the unit circle this is the usual conjugate transpose.
Because the columns of \(C\) are independent over \(K\), they have rank \(r\) almost everywhere on the circle.
The Gram matrix \(C^\#C\) is therefore invertible over \(K\), and
\[
                      Q_C=C(C^\#C)^{-1}C^\#
 \tag{29}
\]
is a rational matrix equal almost everywhere to the orthogonal projection onto their column span.
It is a bounded projection in \(M_3(\mathcal N(H))\), even if an intermediate rational inverse has a pole.
For \(r=0\) use \(Q_C=0\).
Equation (28) says that the bounded edge rows annihilating \(P\) are precisely those annihilating \(Q_C\).

To identify this projection with \(Q=s(E_H(P))\), first note \(P\le Q\) by faithfulness of the expectation, as in [C7 v13](../claims/Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel).
Every row of \(I-Q\) annihilates \(P\), hence \(Q_C\), so \(Q_C\le Q\).
Every row of \(I-Q_C\) annihilates \(P\), giving \(P\le Q_C\); expectation and support then give \(Q\le Q_C\).
Thus
\[
                              Q=Q_C\in M_3(K).
 \tag{30}
\]
The rotation step in (27) and the adjoint step in (29) have distinct roles.
Only (29) uses conjugation of coefficients.

Apply [C120](Yin_C_A0120_v1.md#statement) to this same graph projection and cyclic edge.
The rational support in (30) gives finite ordinary Hardy defect.
When \(Q=I_3\), \(\ker(PJ)=\ker E_H(P)=0\), so that defect is zero.


### Any rational graph relation makes the whole graph an edge projection

Assume \(Q\ne I_3\).
A nonzero row of \(I-Q\) is a rational edge row annihilating \(P\).
Multiply it on the left by a nonzero common Laurent denominator to obtain
\[
                   0\ne\eta=(\eta_1,\eta_2,\eta_3)\in\Lambda^3,
                   \qquad\eta P=0.
 \tag{31}
\]
This leaves an exact bounded relation and does not require applying an unbounded quotient to a kernel vector.

If \(\eta_3=0\), the nonzero edge row \((\eta_1,\eta_2)\) has regular rank one.
A nonzero Laurent polynomial in the infinite-order \(b\) has zero kernel, since its circle zero set is finite.
Its kernel projection therefore has trace one, lies in \(M_2(\mathcal N(H))\), and dominates \(p\).
Equation (8) and faithfulness force equality, so \(p\in M_2(\mathcal N(H))\).

If \(\eta_3\ne0\), form the two bounded finite vertex rows
\[
                       A_1'=\eta_3L+(\eta_1,\eta_2),
                  \qquad A_2'=\eta_3R-(\eta_1,\eta_2).
 \tag{32}
\]
They both kill \(p\).
The first entry of \(A_1'\) and the second entry of \(A_2'\) are
\[
              \eta_3a_1+b\eta_3+\eta_1,\qquad
              \eta_3a_2-b\eta_3-\eta_2,
 \tag{33}
\]
respectively.
Each is a nonzero Laurent polynomial in the commuting pair \(a_j,b\), with a nonzero coefficient at \(a_j\).
For each \(j\), the group elements \(a_j,b\) generate a copy of \(\mathbb Z^2\): in the integer matrices,
\[
                         b^m a^n=I+3mE_{12}+9nE_{13},
 \tag{34}
\]
and the vertex embeddings preserve that subgroup.
Fourier transformation on this \(\mathbb Z^2\) makes either expression in (33) linear in the \(a_j\)-circle coordinate.
Outside the finitely many zeros of \(\eta_3\) on the \(b\)-circle, its zero set on the other circle has at most one point.
Fubini's theorem gives Haar measure zero for its full zero set.
Subgroup coset replication preserves its zero kernel in the vertex regular representation.
Thus each row in (32) has rank one and kernel trace one.
Their kernel projections dominate \(p\), so both equal \(p\) by (8).
One belongs to the first vertex matrix algebra and the other to the second.
The subgroup intersection \(V_1\cap V_2=H\), together with Fourier support or the subgroup expectations, gives \(p\in M_2(\mathcal N(H))\).

In either case \(Lp=-Rp\).
Since \(p\) is an edge matrix, the two sides belong to their respective vertex matrix algebras and hence to their intersection \(M_{1,2}(\mathcal N(H))\).
The bounded column operator
\[
                               \begin{pmatrix}p\\ Lp\end{pmatrix}
 \tag{35}
\]
therefore has entries in the edge algebra and has exactly the full graph as its closed range.
Its restriction to \(p\ell^2(G)^2\) is bounded below by the first two coordinates.
Its range projection \(P\) belongs to \(M_3(\mathcal N(H))\).
Consequently \(Q=P\), and (8), (30) give \(\operatorname{rk}_K Q=\operatorname{tr}Q=1\).
This proves the rank-one/full-support dichotomy without an unknown vertex scalar-injectivity premise.

### A finite original-input test

A nonzero common right-kernel column \(v\in K^3\) for (5) can be multiplied on the right by a common nonzero Laurent denominator, giving a nonzero column in \(\Lambda^3\) with the same two identities.
At least one entry is a nonzero Laurent polynomial in \(b\), hence has zero regular kernel.
The closed range projection of this column has trace one, lies in the edge algebra, and is contained in \(P\).
It equals \(P\) by (8).
Its pointwise formula \(v(v^*v)^{-1}v^*\) is rational, using affiliated inversion only to write an already bounded range projection.
Thus a nonzero common rational column implies \(Q=P\) of rank one.

Conversely, if \(Q\) has rank one, the preceding paragraph gives \(P=Q\in M_3(K)\).
A nonzero column of \(P\) is a common rational kernel column for (5).

This condition is genuinely finite.
For each entry \(A_{ji}\) of the stacked graph rows write
\[
                         A_{ji}=\sum_s s\,q_{ji,s}(b),
                         \qquad q_{ji,s}\in\Lambda,
 \tag{36}
\]
using finitely many representatives of the left cosets \(sH\) meeting the supports.
For a column \(v\in K^3\), after a common denominator has been cleared, distinct left cosets are orthogonal and
\[
                   Av=0
              \quad\Longleftrightarrow\quad
                   \sum_iq_{ji,s}(b)v_i=0
                    \quad\text{for every }j,s.
 \tag{37}
\]
The right side is a finite linear system over \(K\).
Here the cosets are left cosets, because the unknown coefficients occur on the right.
They differ from the right cosets in (25), where an unknown edge row acts on the left.
In the specified matrix groups and amalgam the needed finite coset equalities can be checked in the actual vertices and their intersection.
The finite test (37) eliminates any need to guess a stopping order for the full Taylor equations.

### Explicit classification of the deficient case

Suppose the finite system has a nonzero solution \((x,y,z)^{\mathsf T}\in K^3\).
Its first two coordinates are nonzero.
If \(x=0\), the first graph equation gives \(U_1y=z\), while the second gives \((a_2-b)y=-z\).
If also \(y=0\) the entire column is zero.
Otherwise \(y\) is a unit of \(K\), so \(a_2=b-U_1\) would belong to both vertex algebras, contradicting \(a_2\notin H\).
The case \(y=0\) is the same argument with \(a_1\), using the first graph row.

Normalize on the right by \(x^{-1}\), writing the solution as \((1,w,z')^{\mathsf T}\), where \(w\ne0\).
The equations are
\[
                     a_1+b+U_1w=z',\qquad
                     U_2+(a_2-b)w=-z'.
 \tag{38}
\]
Decompose \(U_1\) over left \(H\)-cosets in \(V_1\).
All nonedge coefficients vanish except that on \(a_1H\), since multiplying a nonzero coefficient in \(K\) by \(w\) cannot give zero.
Thus \(U_1=a_1p_1+u_0\), with \(p_1,u_0\in\Lambda\), and
\[
                              p_1w=-1.
 \tag{39}
\]
Likewise the second equation gives \(U_2=a_2p_2+v_0\), with \(p_2,v_0\in\Lambda\), and \(p_2=-w\).
It follows that \(w,w^{-1}\in\Lambda\).
The units of the Laurent polynomial ring are \(c b^k\): the highest and lowest exponents of a product add, so a product equal to a nonzero constant forces both factors to have exponent width zero.
The edge coefficient of (38) now gives
\[
                           z'=b+u_0w,\qquad
                           v_0=b(w-1)-u_0w.
 \tag{40}
\]
These are exactly (3).
All coefficient comparisons can alternatively be made after a common Laurent denominator is cleared, so no support claim is made for an undefined formal inverse.
The nonzero coefficient \(p_1\) determines \(w\) uniquely, and then (40) determines \(z'\), so every common rational column is a scalar multiple on the right of this one.

Conversely, (3) makes \(v=(1,w,b+u_0w)^{\mathsf T}\) satisfy both original graph rows identically.
The first coordinate is the identity, so its range is closed and its Gram has a bounded inverse.
Equation (8) then gives (4).
This proves the full statement.

If the support of \(U_1\) generates \(V_1\), it cannot be contained in \(H\cup a_1H\), since those cosets lie in the abelian subgroup \(\langle a_1,b\rangle\), whereas \(V_1\) is nonabelian.
The same applies to \(U_2\).
Thus either generating-support hypothesis excludes (3).

### Why the two endpoint conditions alone are insufficient

This is a negative control for the proposed proof mechanism, not additional group coverage.
In the same actual double take
\[
                       U_1=b,\qquad U_2=a_2,\qquad
                       \eta=(0,-b,1).
 \tag{41}
\]
The original row is \(Y=(a_1+b+a_2,a_2)\), and the border row in (9) is \((a_1+b,0)\).
The second entry \(a_2\) is a group unit, while \(a_1+b\) has zero kernel by the two-variable Haar calculation used above.
Thus \(T_\eta\) has rank two, and \(\eta\) is not a graph relation.
Equivalently the kernel of \(Y\) is parametrized by arbitrary \(x\) in its first coordinate, and \(\eta(x,Lx)=(a_1+b)x\).

Nevertheless the complete zero-parameter row-space condition from [C121 v2](../claims/Yin_C_A0121_v2.md#from-a-graph-relation-to-an-exact-vertex-equation) holds.
In the notation of (6), the right-vertex rows are
\[
 R_{21}=(a_2c_0,a_2c_0),\qquad
 R_{11}=(a_2r,a_2r-bB_0),
\]
where group elements denote their regular actions.
The twisted edge row has \(\alpha_1=0,\alpha_2=-bB_0,\alpha_3=I_d\), and
\[
                    \alpha_x-\alpha_3R_{11}
                         =(-a_2r,-a_2r)
                         =-r c_0^{-1}R_{21}.
 \tag{42}
\]
For the reversed border \((\eta_x-\eta_3R)\), the corresponding left-vertex condition also holds:
\[
 L_{21}=(a_1c_0,0),\qquad
             \alpha_x+\alpha_3L_{11}=(a_1r+bB_0,0)
                 =(a_1r+bB_0)(a_1c_0)^{-1}L_{21}.
 \tag{43}
\]
The other endpoint exchanges the two auxiliary indices and gives the same row-space inclusions.
More generally (42)--(43) use only the repeated original entries in \(R\), the edge second entry in \(L\), and invertibility of the indicated \(a_j\) corner.
They persist for every two-weight representation of this type having the required invertible corners, not merely for the modulo-five quotient.
Increasing the number of such endpoint tests cannot remove this false positive.
The loss is the rank at the singular parameter; the full series argument uses information which these endpoint inclusions omit.

The actual support in this example is full, independently checkable without the new theorem.
Write \(t_0=a_2^{-1}a_1\).
A bounded-below polynomial column parametrizing its full graph is
\[
 V=
 \begin{pmatrix}
 1\\ -1-t_0-ba_2^{-1}\\ a_1-bt_0-b^2a_2^{-1}
 \end{pmatrix}.
 \tag{44}
\]
The right \(H\)-cosets represented by \(1,t_0,a_2^{-1},a_1\) are distinct by the amalgam normal form and (34); the group elements \(a_j\) commute with \(H\).
Its coefficient columns on \(1,t_0,a_1\) are
\[
               (1,-1,0)^{\mathsf T},\qquad
               (0,-1,-b)^{\mathsf T},\qquad
               (0,0,1)^{\mathsf T}.
 \tag{45}
\]
They form an invertible Laurent matrix, so \(E_H(VV^*)\) has full support.
The first coordinate of \(V\) gives \(I\le V^*V\le \kappa I\) for some finite \(\kappa\).
Consequently
\[
              \kappa^{-1}VV^*\le V(V^*V)^{-1}V^*\le VV^*.
 \tag{46}
\]
The middle term is the full graph projection.
Expectation in (46) proves \(Q=I_3\), as claimed.
The argument checks the complete graph and a uniform positive weight before comparing expected supports.

### Effect on the original Task and the remaining gap

The new proof keeps the original unmarked graph; it does not deduce its support by letting an added coefficient tend to zero.
The marker jump in C121 v3 remains a valid obstruction to that different procedure.
Endpoint equations are only necessary, as (41)--(43) show, whereas the complete Taylor conditions are necessary and sufficient by two applications of the finite-evaluation rank inequality.
The finite original-input test then follows from the special rank-one/full-support dichotomy, not from an unproved Taylor stopping rule.

For a general finite matrix on a cyclic amalgam, a rational expected graph support would feed [C7 v13](../claims/Yin_C_A0007_v13.md#clearing-cyclic-denominators-in-the-vertex-matrices): its trace is an integer and the two compressed vertex matrices can be cleared to finite group-ring matrices.
Independent integer ranks of those two matrices would imply the desired integer kernel dimension on the amalgam.
There is still no reduction of every torsion-free group to this amalgamation class.
For the present row family, full row rank was supplied before the support argument, and the two graph rows have rank one through their constant output columns.
Its nullity remains the already known integer one in both cases of the classification.

The generalization gap is now precise.
The complete-series proof needs a pivot whose size saturates the already known regular rank and whose inverse at the singular parameter is finite group-ring data.
On an unknown-rank input, neither that saturation nor an equivalent upper bound has been supplied.
Adding identity columns or another calibrated corner to force a known rank does not by itself preserve the original graph or its missing rank.
The [arbitrary-rank correction](../claims/Yin_C_A0007_v13.md#the-correction-for-prescribed-boundaries) already exhibits an unchanged original matrix rank surviving in a separate vertex contribution.
Thus another such padding calculation would not be a new bridge.

There was a concrete possible refutation test inside the present family: \(\operatorname{rk}_KQ=2\).
In that case C7 v13 would give
\[
                  \operatorname{rk}_{V_1}((L,-I)Q)
                  +\operatorname{rk}_{V_2}((R,I)Q)=1.
 \tag{47}
\]
Both summands would be positive.
Indeed the first and third entries of \((L,-I)\) are right-linearly independent over \(K\), by their distinct \(a_1H,H\) supports; its right \(K\)-kernel has dimension at most one.
A rank-two \(Q\) therefore cannot be annihilated by that row.
The second and third entries give the same conclusion for \((R,I)\).
After rational edge denominators are cleared on the right, (47) would yield actual finite vertex group-ring matrices of strictly fractional regular rank, hence genuine A0001 counterexamples in torsion-free vertices.
This is a valid conditional implication, not a claimed example.
The argument in (31)--(40) excludes its premise for every input in the present family, using only two-variable Laurent injectivity.
No rank-two search should therefore be allocated to this family.

## Assessment history

### Decision candidate

| Field | Value |
| --- | --- |
| date | 2026-12-01T19:34 |
| status | open |
| reason | The complete unmarked-input support classification, exact series argument and endpoint obstruction await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All finite original vertex inputs, rational support, the rank-one/full-support classification, finite criterion and Hardy defect. |
| argument | [Argument](#argument) | Whole proof, complete-series equivalence, left edge linearity, rational reduction, bounded dichotomy, finite classification and endpoint counterexample. |

### Decision reviewed-complete-support-classification

| Field | Value |
| --- | --- |
| date | 2026-12-01T19:54 |
| status | proved |
| reason | Independent whole-argument review verifies the complete original-input support classification and both directions of the series criterion. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All finite original vertex inputs, rational support, explicit rank-one/full-support cases, finite test and Hardy conclusion. |
| argument | [Argument](#argument) | Complete proof and endpoint counterexample, including every bounded edge row, rational reduction and the exact boundary of the known rank. |
| review | [Independent whole-argument finding](../audits/reviews/Yin_R_A0265_v1.md#exact-support-classification-for-the-original-unmarked-row) | Entire stated scope and its exact mathematical, source and computation interfaces, with all limitations retained. |

## Current assessment

[Selected decision](#decision-reviewed-complete-support-classification)
