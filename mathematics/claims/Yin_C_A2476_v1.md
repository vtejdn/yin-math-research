---
author: Yin
---

# Transferring a rank drop to a scalar summand on the direct square

On 29 December 2026 UTC I continued [S49](../strategies/Yin_S_A0049.md#route) for Yin on the torsion-free part of [A0006](../tasks/Yin_T_A0006_v2.md#contract) and the coefficient question in [A0004](../tasks/Yin_T_A0004_v2.md#contract).
[C497](Yin_C_A0497_v1.md#detecting-distinct-eigenvalues-in-a-tensor-difference) detects the distinct eigenvalues of an operator with a finite point spectrum and recovers scalars using overgroups.
For logarithmic integrability on direct products one needs only a nonzero summand.
The construction below allows infinitely many eigenvalues and isolates the same parameter on the input and output using bounded maps.
This permits a uniform comparison of singular tails for a fixed scalar specialization.

## Statement

### A single exceptional parameter

Use the [conventions of C516](Yin_C_A0516_v1.md#statement) for the actual star-regular closure \(R_K(G)\) of \(KG\) in the affiliated algebra, for a conjugation-stable field \(K\subseteq\mathbb C\) and a discrete group \(G\).
Take left convolution, canonical trace summed on matrix diagonals, regular rank \(r\), kernel dimension \(\nu\), and singular measure \(n_Y\) for any rectangular affiliated \(Y\).
Use the relative inverse \(Y^\dagger\) between its supports, zero on the complement of the final support.

Suppose the rank of a polynomial matrix in one scalar variable over \(R_K(G)\) at \(\lambda\in\mathbb C\) is strictly less than its supremum.
Then for some rational \(a\ne\lambda\) there is a square matrix \(S\) over \(R_K(G^2)\), a nonzero projection \(e\) over \(\mathcal N(G^2)\) and bounded rectangular maps \(V,W\) over that von Neumann algebra with
\[
  Ve=V,\qquad eW=W,\qquad WV=e,\qquad
  SV=\beta V,\qquad WS=\beta W,\qquad \beta=(\lambda-a)^{-1}.         \tag{1}
\]
In particular \(VW\) is a bounded idempotent commuting with \(S\) and cutting out a scalar summand.
Only the matrix \(S\) is required to have entries in the regular closure.

More precisely, for a pencil \(A-zB\) with \(n\) inputs and any rational \(a\) giving
\(\delta=r(A-aB)-r(A-\lambda B)>0\), one may take \(S\) of size \(n^2\) and
\[
                        \mathrm t(e)\ge \delta^4/(72 n^2).            \tag{2}
\]
No lower bound independent of the data on the conditioning of \(V,W\) is asserted.
For any square affiliated matrix \(T\) over \(R_K(G)\) there is also a **single** matrix \(S\) over \(R_K(G^2)\) of squared size with (1) at every eigenvalue \(\beta\) of \(T\), now including zero and without the parameter change.
Here eigenvalue means \(\nu(T-\beta)>0\), and (2) uses this nullity in place of \(\delta\).

### Substitution and logarithms

Take finitely many such parameters \(\lambda_i\) from groups \(G_i\), and put \(J=\prod_i G_i^2\).
Use the variables \(\lambda_i\) as given, listing conjugates separately if needed.
For any discrete group \(H\) let \(Y(z)\) be a polynomial matrix over \(R_K(H)\) in this list of commuting variables, of bounded degrees \(l_i\) in the respective variables.
Write \(Y=Y(\lambda)\).
There is a matrix \(\widetilde Y\) over \(R_K(J\times H)\) constructed by fixed substitutions independent of \(H\) and the coefficients, with constants \(\eta>0,\ C\ge1\) independent also of the shape of \(Y\), such that for every \(t>0\),
\[
 \boxed{
 \begin{split}
 \eta\, n_Y((0,t]) &\le n_{\widetilde Y}((0,Ct]),\\
 \eta\, n_Y([t,\infty)) &\le n_{\widetilde Y}([t/C,\infty)).
 \end{split}}                                                        \tag{3}
\]
The constants may depend on the realizations (1) and the degree bounds.
For the two logarithmic parts \(L_\pm(Y)=\int_{(0,\infty)}(\log t)_\pm\,dn_Y(t)\), both taken nonnegative, this gives
\[
         L_\pm(Y)\le r(Y)\log C+\eta^{-1} L_\pm(\widetilde Y).          \tag{4}
\]
If \(Y(z)\) has an extra polynomial variable \(w\) left untouched, a strict rank drop of \(Y(\lambda,w)\) at \(w_0\) gives a strict rank drop at \(w_0\) of \(\widetilde Y(w)\).

In particular, writing \(\mathrm{DC}_L(H)\) for finiteness of the negative logarithmic part for all matrices over \(LH\),
\[
  \mathrm{DC}_{K}(J\times H)\ \Longrightarrow\
           \mathrm{DC}_{K(\lambda_1,\ldots,\lambda_b)}(H).             \tag{5}
\]
This requires neither integrality of von Neumann ranks nor a determinant sign hypothesis.
A uniform lower bound for the logarithmic determinant with zero omitted at fixed integral templates on \(J\times H\), as \(H\) varies, gives for \(K=\mathbb Q\) a uniform lower bound at each fixed template over the indicated field on \(H\).
Here a fixed template fixes the shape, scalar coefficients and a finite list of words evaluated at arbitrary group labels.
All the auxiliary groups in (1)–(5) are direct products of the given groups.

## Argument

### Making one chain a direct summand

Work with right modules of affiliated columns \(U^n\) for \(U=L^0(\mathcal N(G))\), as in [C453](Yin_C_A0453_v1.md#conventions-on-modules-and-traces).
Kernels, images and their finite sums and intersections are projection modules, with ordinary module images corresponding to Hilbert range closures for bounded matrices.
A map on a projection module can be extended by zero on the orthogonal complement.
All such maps between finite projection modules are given by affiliated matrices, since one can then take columns on the free module.
The splittings persist in the spatial tensor product, with tensor copies acting on separate matrix coordinates too.

Let \(T\) have size \(n\), \(N=T-\beta I\), \(\nu(N)=\delta>0\), and set
\[
  d_j=\nu(N^j)-\nu(N^{j-1})
       =\dim N^{j-1}\ker N^j .
\]
This is a decreasing sequence since the displayed modules are
\(\ker N\cap\operatorname{im} N^{j-1}\), and \(\sum d_j\le n\).
For \(m=\lceil 2n/\delta\rceil\le 3n/\delta\) one has \(d_{m+1}\le\delta/2\).
Thus some \(1\le s\le m\) has
\[
                d_s-d_{s+1}\ge\delta/(2m)\ge\delta^2/(6n).
\]
Choose a projection module \(E\) complementary in \(\ker N^s\) to
\[
            \ker N^{s-1}+N\ker N^{s+1}
              =\ker N^s\cap(\ker N^{s-1}+\operatorname{im}N).
\]
Applying \(N^{s-1}\) gives \(\dim E=d_s-d_{s+1}\).

The modules \(E,NE,\ldots,N^{s-1}E\) are independent even modulo \(\operatorname{im}N^s\), with no loss of dimension.
In fact if
\(\sum_{j=0}^{s-1}N^j v_j\in\operatorname{im}N^s\) with \(v_j\in E\) and \(i\) is the least index with \(v_i\ne0\), then
\(v_i\in\operatorname{im}N+\ker N^i\), impossible.
Consequently a module map \(w:U^n\to E\) can be taken to vanish on the first \(s-1\) modules and on \(\operatorname{im}N^s\), and to send \(N^{s-1}v\) to \(v\) on the last one.
Use a complement to extend the prescribed map.
Let \(B:E^s\to U^n\) have columns \(N^j|_E\) and \(A:U^n\to E^s\) have rows \(wN^{s-1-j}\), \(0\le j<s\).
With \(J_s\) the forward shift of the \(s\) copies, killing the last,
\[
                 AB=I_{E^s},\qquad NB=BJ_s,\qquad AN=J_s A .         \tag{6}
\]
Thus a chain of exactly this length splits off the entire module, even with no bound on other chain lengths.
Only the existence of the splitting is used.
The entries of \(A,B\) may involve \(\beta\).

### The scalar on a quotient

Use the tensor difference from [C497 (6)](Yin_C_A0497_v1.md#detecting-distinct-eigenvalues-in-a-tensor-difference),
\[
 X=T\otimes I,\qquad D=X-I\otimes T,\qquad
 p=\pi_{\ker D},\qquad
 q=\pi_{\ker D\cap\operatorname{im} D},\qquad
 P=p-q,\qquad S=PXP .                                                  \tag{7}
\]
Here \(q\) denotes the intersection projection.
All entries of (7) are in \(R_K(G^2)\), independently of \(\beta\), by [matrix regularity and the relative inverse formulas](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions).
For instance \(q\) is the kernel projection of the stack of \(D\) and \(1-DD^\dagger\).
Since \(X\) commutes with \(D\), it preserves \(\ker D\) and \(\operatorname{im}D\).
On \(P\) the compression \(S\) gives the induced map on the quotient of \(\ker D\) by their intersection.

Tensor the two splittings (6) to obtain maps \(B_2,A_2\) into and out of the ambient tensor module.
They intertwine \(D\) with \(D_0=J_s\otimes I-I\otimes J_s\) on the array of \(s^2\) copies of the spatial tensor projection \(E\otimes E\), and \(X-\beta I\) with \(N_1=J_s\otimes I\).
They satisfy \(A_2 B_2=I\) there.
Let \(v\) place a vector from \(E\otimes E\) on the antidiagonal \(i+j=s-1\), zero elsewhere, with indices starting at zero.
Let \(z\) average the entries on that antidiagonal.
Then
\[
           D_0v=0,\qquad zD_0=0,\qquad zv=I .
\]
Both cancellations follow by shifting one index at a time.
Also \(N_1\ker D_0\subseteq\operatorname{im}D_0\), since for \(L\) diagonal with entry \(-i\) on the first index one has
\(D_0 L-L D_0=N_1\).

Write
\(V_0=P B_2 v,\ W_0=z A_2 P\).
The range of \(B_2 v\) lies in \(\ker D\) and \(z A_2\) kills \(\operatorname{im}D\).
Thus inserting \(P\) between them leaves their product equal to the identity on \(E\otimes E\).
Further \((X-\beta)B_2 v\) lies in \(\ker D\cap\operatorname{im}D\), and \(z A_2(X-\beta)\) vanishes on \(\ker D\).
Passing to the quotient in (7) gives
\[
                    S V_0=\beta V_0,\qquad W_0 S=\beta W_0.
\]
To obtain bounded maps take a subprojection \(e\) of \(E\otimes E\) of at least half its trace on which both \(V_0\) and \(W_0^*\) are bounded.
Intersect the two spectral subspaces of their absolute values below a sufficiently large threshold in that corner.
Each omitted trace can be made smaller than a quarter of the trace of the corner.
Then \(V=V_0 e,\ W=e W_0\) give the asserted maps and
\(\mathrm t(e)\ge(\dim E)^2/2\).
This proves (2) for the eigenvalue case.

### A singular pencil

For a polynomial matrix, introduce auxiliary unknowns \(x_i=z x_{i-1}\) and use the coefficients on these unknowns to form the output.
Projection to \(x_0\) identifies the kernel with the original kernel and the rank changes by a constant.
Consider now the pencil \(A-zB\).
For a finite set of points the sum of the deficits from the supremal rank is bounded by the input size.
This is the interpolation argument of [C488 (2)](Yin_C_A0488_v1.md#pencils-and-the-total-size-of-their-rank-drops).
For affiliated coefficients one may first multiply both on the left by the common bounded affiliated unit \((I+AA^*+BB^*)^{-1/2}\) to make them bounded.
The rank supremum is attained off a countable set, since there are only finitely many deficits above any positive threshold.
In particular for a strict deficit we may choose rational \(a\) as in the statement, without asking that \(a\) realize the supremum.

Put \(A_0=A-aB,\ p=A_0^\dagger A_0,\ T=A_0^\dagger Bp\).
On \(p\) the rank of
\[
                 p-(\lambda-a)T=A_0^\dagger(A-\lambda B)p
\]
is at most \(r(A-\lambda B)\).
This gives an eigenspace of \(T\) on \(p\) for \(\beta=(\lambda-a)^{-1}\) of dimension at least \(\delta\).
The eigenvalue construction therefore gives (1)–(2) with the claimed size.

### Recovering rank and singular data

Use separate tensor factors for the \(S_i\) furnished by (1), and write \(V,W,e\) for the corresponding tensor products of maps and projection.
Let
\[
             \eta=\mathrm t(e)>0,\qquad
             \rho=\prod_i\beta_i^{l_i}\ne0.
\]
Use copies of these maps on each coordinate of the target matrix and tensor with the identity over \(H\).
In \(\widetilde Y\), replace each monomial \(\prod_i z_i^{j_i}\) by
\[
                 \prod_i (I+a_i S_i)^{j_i} S_i^{\,l_i-j_i}
\]
and multiply by the corresponding coefficient over \(H\).
Different factors commute.
Writing \(Y_e=e\otimes Y\), we have
\[
             \widetilde Y V= V\rho Y_e,\qquad
             W\widetilde Y=\rho Y_e W,\qquad
             W V=I\ \text{on the indicated copies of }e .              \tag{8}
\]
All tensor and matrix arrangements use their summed traces so \(Y_e\) has \(\eta\) times the nonzero singular measure of \(Y\).

In the presence of the extra variable the input and output split by the fixed idempotents \(VW\) and their complements.
Equation (8) shows the rank equals \(\eta\,r(Y(\lambda,w))\) plus the rank of the complementary polynomial block, for all \(w\).
Indeed these are direct sums on affiliated modules and trace dimension is additive, regardless of orthogonality.
The complementary block may be written with the complementary idempotents on both sides in the original coordinates.
Both ranks attain their respective suprema simultaneously outside a countable set by the pencil argument.
Thus a rank drop in the first block cannot be canceled by the second.

For singular values use \(Y_e=\rho^{-1} W\widetilde Y V\).
Also
\[
          L=\rho W\widetilde Y^\dagger V
            \quad\text{satisfies}\quad Y_e L Y_e=Y_e
\]
by (8) and the relative inverse identity, with the appropriate input and output copies exchanged.
Consequently
\[
                     Y_e^\dagger=(Y_e^\dagger Y_e)L(Y_eY_e^\dagger).
\]
The two outer factors are contractions.
The [singular count bounds of C2423](Yin_C_A2423_v1.md#singular-counts) now give (3) with
\(C=\max(|\rho|,|\rho|^{-1})\|W\|\|V\|\), using the reciprocal positive singular values of the relative inverse.
The bounds on closed upper tails follow by increasing the strict cutoff to the indicated positive value from below.
Integrating the two inequalities above logarithmic threshold \(\log C\) and using the rank bound on the remaining interval gives (4).

### Determinant class and fixed templates

Every matrix over \(K(\lambda_1,\ldots,\lambda_b)H\) is a polynomial evaluation as above after multiplication by one fixed nonzero scalar clearing its finitely many scalar denominators.
By [C516 (1)](Yin_C_A0516_v1.md#regular-closure-and-scalar-extension), \(\mathrm{DC}_K(J\times H)\) makes both logarithmic parts finite on the regular matrix \(\widetilde Y\).
Equation (4) and undoing the scalar give (5).
For a fixed template and rational ground field, \(\widetilde Y\) uses only fixed rational group expressions, matrix operations and relative inverses with the target group labels left variable.
The [finite graph equations of C516](Yin_C_A0516_v1.md#a-single-graph-for-both-tails) then use fixed integral templates after clearing rational denominators.
The graph is taken before solving the equations, so its entries need no case distinctions from the ranks of the labels.
That comparison bounds the negative logarithmic part by one on an integral template.
Uniform lower bounds for the latter give uniform negative part bounds since the positive parts are uniformly bounded by the fixed coefficient sums and shapes.
This proves the last assertion.

## Current assessment

[Selected decision](#decision-reviewed-scalar-summand)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T22:57 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Tensor square detecting a scalar summand, trace bound, singular tails and transport of further rank drops and determinant class. |
| argument | [Argument](#argument) | Complemented finite chain, antidiagonal maps on the quotient, compression of a singular pencil and two bounded maps around a relative inverse. |
| dependency | [C453](Yin_C_A0453_v1.md#conventions-on-modules-and-traces) | Affiliated modules and splittings in spatial tensor products. |
| dependency | [JZ19](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions) | Regular closure, matrix regularity and relative inverses. |
| support | [C497](Yin_C_A0497_v1.md#detecting-distinct-eigenvalues-in-a-tensor-difference) | Tensor difference and antidiagonal test at a finite chain length, adapted to a complemented summand. |
| dependency | [C488](Yin_C_A0488_v1.md#pencils-and-the-total-size-of-their-rank-drops) | The interpolation argument of (2) for the total rank deficit. |
| dependency | [C2423](Yin_C_A2423_v1.md#singular-counts) | Singular counts for products with contractions. |
| dependency | [C516](Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | The finite systems and tail comparisons (1) on the actual regular closure. |

### Decision reviewed-scalar-summand

| Field | Value |
| --- | --- |
| date | 2026-12-29T23:03 |
| status | proved |
| reason | R2448 checks the splitting from the full module, both intertwining maps, trace estimate, rank transport and logarithmic comparison at the cited interfaces. The range closure and omitted-zero conventions are explicit here as read in the review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Tensor square detecting a scalar summand, trace bound, singular tails and transport of further rank drops and determinant class. |
| argument | [Argument](#argument) | Complemented finite chain, antidiagonal maps on the quotient, compression of a singular pencil and two bounded maps around a relative inverse. |
| dependency | [C453](Yin_C_A0453_v1.md#conventions-on-modules-and-traces) | Affiliated modules and splittings in spatial tensor products. |
| dependency | [JZ19](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions) | Regular closure, matrix regularity and relative inverses. |
| support | [C497](Yin_C_A0497_v1.md#detecting-distinct-eigenvalues-in-a-tensor-difference) | Tensor difference and antidiagonal test at a finite chain length, adapted to a complemented summand. |
| dependency | [C488](Yin_C_A0488_v1.md#pencils-and-the-total-size-of-their-rank-drops) | The interpolation argument of (2) for the total rank deficit. |
| dependency | [C2423](Yin_C_A2423_v1.md#singular-counts) | Singular counts for products with contractions. |
| dependency | [C516](Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | The finite systems and tail comparisons (1) on the actual regular closure. |
| review | [R2448](../audits/reviews/Yin_R_A2448_v1.md#finding) | Independent inspection of the full statement and proof, including the use of each declared input. |
