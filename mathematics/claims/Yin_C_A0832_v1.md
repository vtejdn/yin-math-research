---
author: Yin
---

# The normal logarithm and the ranks of truncated power series

The question in [A0009](../tasks/Yin_T_A0009_v1.md#contract) is how to recover rank and differentiation from the same analytic observations.
There are two different operations at a singular pencil.
One can read the coefficient of \(\log t\), or move the pencil by an amount comparable with the regularizing parameter and read a finite difference.
Together these operations see both the order of a degeneracy and the map that first lifts it.
We work with the given trace throughout.

## Statement

Let \((\mathcal M,\tau)\) be a finite von Neumann algebra with a faithful normal tracial state, \(H=L^2(\mathcal M,\tau)\) and \(\mathrm t_j=\operatorname{Tr}_j\otimes\tau\), with no division by \(j\).
Use the corresponding dimensions, \(L^2\) norms and orthogonal projections.
For \(A\in M_{m,n}(\mathcal M)\) put
\[
 F_\epsilon(A)=\tfrac12\mathrm t_n\log(A^*A+\epsilon^2 I_n),\qquad
 D_A=\begin{pmatrix}0&A^*\\ A&0\end{pmatrix}.
\]

### A perturbation at the regularization scale

Write \(P=\pi_{\ker A},\ Q=\pi_{\ker A^*}\), \(P_\epsilon=\epsilon^2(A^*A+\epsilon^2 I_n)^{-1}\), and \(Q_\epsilon=\epsilon^2(AA^*+\epsilon^2 I_m)^{-1}\).
For every \(B\) of the same size as \(A\),
\[
 \lim_{\epsilon\downarrow0}\big(F_\epsilon(A+\epsilon B)-F_\epsilon(A)\big)
 =\tfrac12\mathrm t_n\log(I_n+P B^* Q B P).                         \tag{1}
\]
On \(\|B\|\le M\) the error is at most
\[
 \tfrac12\sqrt{2(m+n)}(1+M)^2 M\sqrt{\mathrm t_n(P_\epsilon-P)}.
\]
There is convergence with every fixed order of real derivatives in \(B\), uniformly on bounded balls in directions of norm at most one.
In particular
\[
 2\epsilon^2\,\partial_{\bar z}\partial_z F_\epsilon(A+zB)|_{z=0}
 =\mathrm t_n(P_\epsilon B^* Q_\epsilon B)
 \longrightarrow\|QBP\|_2^2.                                        \tag{2}
\]
No logarithmic integrability on the support of \(A\) is required.

### All finite orders

**Definition of the truncated matrices and initial spaces.**
Let \(A(t)=\sum_{j\ge0} t^j A_j\) be a rectangular matrix polynomial over \(\mathcal M\), with real \(t>0\).
For \(p\ge1\) set
\[
 T_p(A)=(A_{i-j})_{0\le i,j<p},\qquad
 b_p(A)=\dim_{\mathcal M}\ker T_p(A),\qquad b_0(A)=0,
\]
taking missing coefficients to be zero.
Let \(E_p(A)\) be the closure of the set of initial vectors \(x_0\) of polynomials \(x(t)\) with coefficients in \(H^n\) such that \(A(t)x(t)=O(t^p)\).
Use \(E_0(A)=H^n\).
Write \(A^*(t)=\sum_j A_j^*t^j\).
For \(p\le\alpha\le p+1\),
\[
 \lim_{t\downarrow0}\frac{F_{t^\alpha}(A(t))}{\log t}
  = b_p(A)+(\alpha-p)\big(b_{p+1}(A)-b_p(A)\big),\qquad
 b_{p+1}(A)-b_p(A)=\dim_{\mathcal M} E_{p+1}(A).                    \tag{3}
\]
In particular the slopes decrease weakly.

Put \(D(t)=D_{A(t)}\) and \(E_p=E_p(A)\oplus E_p(A^*)\), and denote its projection by \(K_p\).
At each integer \(p\ge0\) there is a self-adjoint operator \(S_p\) affiliated with the corner on \(E_p\).
Its graph plus the vertical space \(0\oplus E_p^\perp\) is the closure of
\[
  \{(x_0,[t^p]D(t)x(t)):\deg x\le p,\ D(t)x(t)=O(t^p)\}.             \tag{4}
\]
Here \(x\) takes values in \(H^{n+m}\) and \([t^p]\) extracts a coefficient.
The following are strong operator limits, with corner operators extended by zero.
\[
 \lim_{t\downarrow0}t^\alpha(D(t)+i t^\alpha I)^{-1}=
 \begin{cases}
   (S_p+iI_{E_p})^{-1}K_p,&\alpha=p,\\
   -iK_{p+1},&p<\alpha<p+1.
 \end{cases}                                                       \tag{5}
\]
The same limits hold in trace \(L^2\).
Consequently the finite difference for \(A(t)\mapsto A(t)+t^\alpha B\) at regularization \(t^\alpha\) converges.
At noninteger \(\alpha\) the answer is (1) with the two projections onto \(E_{p+1}(A)\) and \(E_{p+1}(A^*)\).
At \(\alpha=p\) the answer is
\[
 \tfrac12\int_0^1\Re\mathrm t_{n+m}
 \left(C_p(S_p+s C_p+i I_{E_p})^{-1}\right)\,ds,
 \qquad C_p=K_p D_B K_p|_{E_p}.                                     \tag{6}
\]
This form makes sense even when separate logarithms for the two operators on \(E_p\) would be infinite.
Changing \(A_p\) to \(A_p+B\) changes \(S_p\) to \(S_p+C_p\).
For the limits at a fixed \(\alpha\) it suffices to have an operator norm expansion through order \(\lceil\alpha\rceil\) with remainder \(o(t^{\lceil\alpha\rceil})\).
In this extension the coefficient spaces and relations are those of the expansion polynomial.

### Recovering the marked law

For an arbitrary bounded tuple \(X=(x_1,\ldots,x_n)\) the following data determine one another.

1. The joint tracial \(*\)-law of \(X\).
2. The real Taylor coefficients at the zero pencil of \(F_1\) on all square affine pencils in \(X\), using no adjoint letters.
3. The limits (1) for sums of copies of the single matrix \([I_n,-X^{\mathsf T}]\), padded by zeros to a square with extra target rows, in constant complex matrix directions into those rows.

More generally the same constant directions on sums of any finite list of rectangular matrices recover the joint \(*\)-law of all their kernel projection entries.
In the second description a product of \(r\) pairs \(y_j^* z_j\), with each letter a generator or the identity, is recovered on level \(r\) at order \(2r\).
Equality of any of the three data identifies the generated von Neumann algebras by a trace-preserving normal \(*\)-isomorphism carrying the marked generators, without any generation assumption on the ambient algebras.

## Argument

### Relative logarithms

For differentiable invertible \(C(s)\) with bounded inverse locally, the derivative of \(\mathrm t\log |C|\) is \(\Re\mathrm t(C^{-1}C')\).
Indeed differentiate \(\tfrac12\mathrm t\log(C^*C)\) by a uniformly differentiable power series after rescaling on a compact positive spectral interval, and use cyclicity.
The nonzero parts of \(A^*A\) and \(AA^*\) are equivalent by polar decomposition, with the same spectral trace.
Hence
\[
 \mathrm t_{n+m}\log|D_A+i\epsilon I|
     =2F_\epsilon(A)+(m-n)\log\epsilon .
\]
Put \(R_\epsilon=\epsilon(D_A+i\epsilon I)^{-1}\), \(K=P\oplus Q\).
Then \(\|R_\epsilon\|\le1\) and \(\|R_\epsilon+iK\|_2^2=2\mathrm t_n(P_\epsilon-P)\).
The latter tends to zero by normality.
By differentiation the difference on the left of (1) is
\[
 \tfrac12\int_0^1\Re\mathrm t_{n+m}
 \big((I+sD_B R_\epsilon)^{-1}D_B R_\epsilon\big)\,ds .              \tag{7}
\]
The inverse equals \(I-sD_B\epsilon(D_{A+s\epsilon B}+i\epsilon I)^{-1}\) and has norm at most \(1+M\).
For \(R_0=-iK\) the corresponding inverse is \(I+isD_B K(I-isK D_B K)^{-1}K\), with the same bound.
The identity
\[
 (I+sT)^{-1}T-(I+sT')^{-1}T'
    =(I+sT)^{-1}(T-T')(I+sT')^{-1}
\]
and Cauchy–Schwarz in (7) prove the error bound for replacing \(R_\epsilon\) by \(R_0\).
Every fixed derivative of the integrand is a finite sum of traces of products of these factors, the resolvents, \(D_B\) and the directional dilations.
Each differentiated inverse uses \(\delta W^{-1}=-W^{-1}(\delta W)W^{-1}\).
The factors are uniformly bounded, and the difference of the two products telescopes with one \(L^2\)-small factor in each term, using the inverse identity once more.
This proves the assertion about derivatives.

By triangularity with respect to \(K\), the resulting integral is half the logarithmic determinant of \(I-isK D_B K\) at \(s=1\) on \(K\).
The two diagonal corners of \((K D_B K)^2\) are \((QBP)^*QBP\) and its reversed product.
They have the same positive spectral trace, giving (1).
For (2), differentiate
\(\frac12\mathrm t_n(((A+zB)^*(A+zB)+\epsilon^2 I)^{-1}(A+zB)^*B)\)
in \(\bar z\) at zero and use \(I_m-A(A^*A+\epsilon^2 I_n)^{-1}A^*=Q_\epsilon\).

### The first surviving coefficient

Projection to \(x_0\) on \(\ker T_{p+1}(A)\) has kernel isomorphic to \(\ker T_p(A)\) by deletion of the first coefficient.
The closure of its image is \(E_{p+1}(A)\).
This proves the dimension identity in (3) by polar decomposition of the projection restricted to that kernel.
The spaces are nested by truncation, so their dimensions decrease weakly.

We may now work with any self-adjoint polynomial \(D\) on \(H^l\).
Write \(b_p=b_p(D)\) and \(E_p=E_p(D)\), agreeing with the direct sum in the statement for a dilation.
Taking the coefficient of degree \(p\) in
\(\langle D(t)x(t),x'(t)\rangle=\langle x(t),D(t)x'(t)\rangle\)
for two admissible chains in (4) gives \(\langle y,x'_0\rangle=\langle x_0,y'\rangle\), where \(y,y'\) are their outputs.
Thus the closed relation \(\mathcal R_p\) in (4) is orthogonal to its image under the unitary \(J(x,y)=(-y,x)\).
The chain space has dimension \(b_p+l\) since the last coefficient is free.
The kernel of the map to \((x_0,y)\) has dimension \(b_p\), by discarding \(x_0=0\) and imposing the last equation \(y=0\).
It follows that \(\dim\mathcal R_p=l\) and therefore \(\mathcal R_p^\perp=J\mathcal R_p\) by faithfulness.
All the closed subspaces here have projections over the given von Neumann algebra, by invariance under the diagonal commutant unitaries.

The closure of the first projection of \(\mathcal R_p\) is \(E_p\).
The orthogonality identity shows that its vertical part is precisely \(0\oplus E_p^\perp\).
Removing this part leaves the graph of a densely defined closed operator on \(E_p\), and the same orthogonality identity in \(E_p\oplus E_p\) says this operator equals its adjoint.
This proves (4), including affiliation.
It also shows that \(y+i x_0\) from actual chains form a dense set in \(H^l\), since a self-adjoint operator plus \(iI\) is onto its space.
Changing the coefficient of degree \(p\) of \(D\) adds its change applied to \(x_0\) to the output, hence adds exactly the compressed bounded change to \(S_p\).

### Resolvents and slopes

Write \(R_\alpha(t)=t^\alpha(D(t)+i t^\alpha I)^{-1}\), a contraction.
For an actual chain in (4),
\[
  (D(t)+i t^p I)x(t)=t^p(y+i x_0)+O(t^{p+1}).
\]
Thus \(R_p(t)(y+i x_0)\to x_0\), giving the integer case of (5) by density.
For \(p<\alpha<p+1\), on an initial coefficient of a chain through degree \(p\) with zero output, the same computation gives \(R_\alpha(t)i x_0\to x_0\).
For an arbitrary output \(y\) in (4), from \(D(t)x(t)=t^p(y+O(t))\) we get
\[
 R_\alpha(t)y=t^{\alpha-p}(I-iR_\alpha(t))x(t)+O(t)\longrightarrow0.
\]
These outputs are orthogonal to \(E_{p+1}\) by the coefficient pairing and their closed span has dimension \(b_p+l-b_{p+1}\), since the kernel of the output map alone is \(\ker T_{p+1}(D)\).
This proves the noninteger assertion.
Strong convergence on the \(l\) coordinate trace vectors gives trace \(L^2\) convergence.

Return to the dilation.
The derivative in \(\alpha\) of \(F_{t^\alpha}(A(t))/\log t\) is the trace of the upper left corner of \(-\Im R_\alpha(t)\).
It lies between zero and \(n\), and tends to \(\dim E_{p+1}(A)\) inside \((p,p+1)\).
Since \(F_1(A(t))\) stays bounded, integration proves (3).
Apply (7) to \(A(t)\) with \(\epsilon=t^\alpha\).
At integer order the inverse on the limiting space is controlled by the identity
\[
 (I+s C_p(S_p+iI)^{-1})^{-1}=I-s C_p(S_p+s C_p+iI)^{-1}.
\]
On the ambient space this gives the inverse of \(I+sD_B R_p(0)\) by replacing \(C_p\) on the right outside the resolvent by \(D_B\) and inserting \(K_p\) on the input, where \(R_p(0)\) denotes the limit in (5).
It has norm at most \(1+\|B\|\).
Taking the trace in (7) therefore gives (6) by compression and the resolvent identity.
The noninteger case follows as for (1).
An \(o(t^{\lceil\alpha\rceil})\) norm remainder makes \(o(1)\) change in the scaled resolvent by the resolvent identity and in \(F_{t^\alpha}\) by (7).

### Constant directions and the graph of the generators

Take direct sums of the matrices under consideration.
Pad rows and columns by zeros to a square with sufficiently many unused target rows.
Allow only constant complex perturbations into those rows, ignoring extra source columns.
By (1) we get
\[
 \tfrac12\mathrm t_N\log(I_N+P Z P)
\]
for the sum \(P\) of the original kernel projections and any positive \(Z=B^*B\in M_N(\mathbb C)\).
The series along \(sZ\) at zero gives \(\mathrm t_N((PZ)^j)\) for every \(j\ge1\).
These homogeneous complex polynomials are determined on all matrices, since the positive definite matrices are relatively open in the real form of Hermitian matrices.
Take \(j\) copies of the sum and let the blocks of \(Z\) from row \(i\) to column \(i+1\) cyclically be \(E_{a_i b_i}\), all others zero.
The resulting trace of the \(j\)-th power is
\[
 j\,\tau(P_{b_j a_1}P_{b_1 a_2}\cdots P_{b_{j-1}a_j}).
\]
This follows by multiplying matrix units and using cyclicity for the \(j\) possible starts.
The indices are arbitrary, and adjoints reverse the two entry indices.
Thus all joint moments are recovered.

For \([I_n,-X^{\mathsf T}]\), the projection is \(P=U(U^*U)^{-1}U^*\) with \(U=(x_1,\ldots,x_n,1)^{\mathsf T}\).
It gives \(x_j=P_{j,n+1}P_{n+1,n+1}^{-1}\).
The last diagonal entry is bounded below by \((1+\sum_j\|x_j\|^2)^{-1}I\), so continuous functional calculus recovers the marked law.
Equivalently one can approximate its inverse by partial sums of \(\sum_{q\ge0}(I-P_{n+1,n+1})^q\).

### Finite coefficients at the zero pencil

We use cyclic matrix coefficients as in [de la Salle, (1.3) and Lemmas 2.1–2.2](../literature/pdf/dlS10--journal.pdf#page=6).
His [Theorem 0.3](../literature/pdf/dlS10--journal.pdf#page=3) treats translated matrix \(L_p\) data.
Here the logarithm at zero has a direct coefficient formula.
Take an \(r\)-by-\(r\) pencil with \(u_j y_j\) in position \((j,j)\) and \(v_j z_j\) in position \((j,j+1)\) cyclically, adding the two contributions for \(r=1\).
All scalar variables are independent.
In the real Taylor expansion, written in the variables and their conjugates, the coefficient of \(\prod_j\bar u_j v_j\) in \(F_1\) is
\[
 \frac{(-1)^{r+1}}2\,\tau(y_1^*z_1\cdots y_r^*z_r).
\]
Only \((-1)^{r+1}\mathrm t_r((L^*L)^r)/(2r)\) contributes.
At each step the conjugate letter forces its matching row and the forward edge fixes the next row.
There are \(r\) cyclic starts.
Inserting identity letters gives every \(*\)-word.

As in [de la Salle, Lemma 3.3](../literature/pdf/dlS10--journal.pdf#page=24), equality of tracial \(*\)-laws gives a unitary of the generated tracial \(L^2\) spaces by sending corresponding polynomials to each other.
It intertwines bounded left multiplication by the generators and hence the generated von Neumann algebras, with the same trace vector.
The restrictions of the ambient traces are faithful and normal, so these representations are faithful and normal on the generated algebras.
This gives the asserted isomorphism, which also preserves all the stated data by spectral calculus.

## Current assessment

[Selected decision](#decision-reviewed-normal-logarithm)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T01:20 |
| status | open |
| reason | The normal limits, truncated series and two reconstructions await an independent check. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The quantitative limit, every real scale, the closed relation and both reconstructions. |
| argument | [Argument](#argument) | Trace differentiation, the relation of initial and final coefficients, resolvent convergence and cyclic coefficient extraction. |
| support | [dlS10](../audits/literature/dlS10/readme.md#unaudited-discovery-overview) | Precedent for cyclic coefficient extraction. The logarithmic computations here are direct. |

### Decision reviewed-normal-logarithm

| Field | Value |
| --- | --- |
| date | 2026-12-20T01:25 |
| status | proved |
| reason | The closed relation gives the scaled resolvent without a spectral gap. The trace derivative integrates to the nullity interpolation and gives a relative logarithm even at a divergent pencil. The finite expansion clause uses the polynomial coefficient spaces as checked in R786. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The quantitative limit, every real scale, the closed relation and both reconstructions. |
| argument | [Argument](#argument) | Trace differentiation, the relation of initial and final coefficients, resolvent convergence and cyclic coefficient extraction. |
| support | [dlS10](../audits/literature/dlS10/readme.md#unaudited-discovery-overview) | Precedent for cyclic coefficient extraction. The logarithmic computations here are direct. |
| review | [R786](../audits/reviews/Yin_R_A0786_v1.md#finding) | Full independent check including fixed-order expansions, matrix normalizations and the coefficient method. |
