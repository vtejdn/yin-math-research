---
author: Yin
---

# Single-coset kernel descent in a free product and the two-coset cutoff obstruction

## Statement

This is a bounded investigation of the [current rationality-criterion contract](../tasks/Yin_T_A0003_v3.md#contract) along the [subgroup route](../strategies/Yin_S_A0013.md).
Let \(G=K*H\), where \(K\) is a nontrivial finitely generated torsion-free group and \(H=F(a,b)\).
Write \(N_J=\mathcal N(J)\) and \(U_J=U(N_J)\) for the actual regular-representation von Neumann and affiliated algebras.
Fix \(1\ne t\in K\), set \(d=1-t\), and let \(r=d^{-1}\in U_K\subset U_G\).
The inverse is actual: on each cyclic coset, \(t\) has Haar spectral measure on the circle, so \(d\) and \(d^*\) have zero kernel.
For \(A,B,C\in\mathbb CG\), consider
\[
                         x=A-BrC,
\qquad p=p_{\ker x}\in N_H.                              \tag{1}
\]
The additional hypothesis is that the actual kernel projection belongs to the free factor's von Neumann algebra.
Since the actual \(D_H\) is a division ring, the conclusion \(p\in D_H\) is equivalent to \(p\in\{0,1\}\).
No regularity or division assumption is made on \(D_K\).

Let \(\mathcal B\subset N_G\) be the unital algebra generated algebraically by \(N_K\) and \(\mathbb CH\).
Then the following assertions hold.

1. The actual conditional expectation satisfies \(E_H(\mathcal B)\subset\mathbb CH\).
   If \(y\in\mathcal B\) and a nonzero projection \(e\in N_H\) satisfy \(ye=0\), then \(y=0\).
2. If the coefficient in (1) is \(B=gB_0\) for some \(g\in G\) and \(B_0\in\mathbb CK\), then \(p\in\{0,1\}\subset D_H\).
   The proof uses an actual affiliated-unit left normalization; that normalization need not belong to \(D_G\).
3. For every \(1\ne h\in H\),
   \[
       q\in N_K,\quad q(1+h)r\in N_G\quad\Longrightarrow\quad q=0.
   \]
   More generally, if a finite column \((q_1,\ldots,q_m)^{\mathsf T}\) has entries in \(N_K\) and its product with \((1+h)r\) is bounded entrywise, every \(q_i\) is zero.

The third assertion is a restriction on normalizations with entries in \(N_K\), including these finite columns.
It does not exclude left multipliers from the larger finite-word ring \(\mathcal B\), rational matrix operations, or direct separation of two different prefixes.
The implication in (1) for arbitrary \(B\), including arbitrary two-coset \(B\), remains unresolved here.
No regularity of \(D_K\) and no finite-coset-support condition on an intermediate affiliated solution is assumed.

## Inputs and operator conventions

[Lin93's free-group division theorem](../audits/literature/Lin93/Yin_U001.md#group-class-and-exact-theorems) supplies exactly that the actual \(D_H\subset U_H\) is a division ring for \(H=F(a,b)\).
No assertion for the unspecified torsion-free vertex \(K\) is imported.
[The finite-tracial affiliated and common-cutoff construction](../audits/literature/Lin00/Yin_U001.md#bounded-fractions-and-common-denominators) supplies the closed affiliated ring operations and the bounded polar-decomposition cutoffs used below.
[The actual subgroup inclusion in C373 v3](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) identifies the canonical subgroup affiliated algebras with subrings of \(U_G\) and preserves and reflects actual inverses.
Its larger criterion and its particular tensor injection are used only for the scope comparison, not as a descent theorem for (1).

The canonical \(E_H\) is the trace-preserving conditional expectation onto the group von Neumann subalgebra \(N_H\); its Fourier action retains exactly the coefficients indexed by \(H\).
We use its \(N_H\)-bimodularity and the faithful canonical trace.
The freeness and finite-word expectation calculation used here are proved from reduced free-product words in the argument.
All unbounded products, sums and inverses refer to operations in the actual finite-tracial affiliated algebra, not to an assumed common Hilbert-space domain.

## Argument

### A bounded coefficient lemma

Let \(\mathcal B\subset N_G\) be the unital algebra generated algebraically by \(N_K\) and \(\mathbb CH\).
Thus each of its elements is a finite sum of finite products of bounded \(K\)-operators and finitely supported \(H\)-operators.
It is a \(*\)-algebra, and
\[
                         E_H(\mathcal B)\subset\mathbb CH, \tag{2}
\]
where \(E_H:N_G\to N_H\) is the actual trace-preserving conditional expectation.

Alternating centered group-ring factors from \(K\) and \(H\) have zero trace by the reduced free-product normal form.
Weak density of the group rings and normality of the trace in each bounded factor extend this identity successively to \(N_K\) and \(N_H\).
Thus these actual von Neumann subalgebras are free for their canonical trace.
To prove (2), center each factor by its scalar trace, expand the finite product, and combine adjacent factors from the same free factor.
Repeating these operations yields a finite sum of an element of \(\mathbb CH\) and alternating products of centered factors, with at least one centered \(N_K\)-factor in every remaining product.
Every \(H\)-factor produced by multiplication and subtraction of a scalar is still in \(\mathbb CH\).
Each remaining reduced product is orthogonal to \(L^2(N_H)\).
Indeed, pairing it with any bounded element of \(N_H\), centering that element, and merging it with an adjacent \(H\)-factor if present reduces the trace to the vanishing trace of an alternating centered word containing a \(K\)-factor.
Density of \(N_H\) in \(L^2(N_H)\) proves this orthogonality and hence (2).
Only bounded factors occur in this argument.

Consequently, for \(y\in\mathcal B\) and a projection \(e\in N_H\),
\[
                         ye=0,\ e\ne0\quad\Longrightarrow\quad y=0.
                                                               \tag{3}
\]
Set \(a=E_H(y^*y)\in\mathbb CH\).
Since \(y^*ye=0\), right \(N_H\)-linearity of the conditional expectation gives \(ae=0\).
If \(a\ne0\), its inverse exists in the actual division ring \(D_H\subset U_H\), giving \(e=0\), a contradiction.
Thus \(a=0\).
Trace preservation gives \(\tau(y^*y)=0\), and faithfulness of the trace gives \(y=0\).
This argument does not assert that conditional expectation preserves rationality on an arbitrary rational closure.
It computes the expectation of the specific bounded, finite algebraic free-product ring \(\mathcal B\).

### Descent when B occupies one left K coset

Suppose in addition to (1) that
\[
                           B=gB_0,\qquad g\in G,\quad B_0\in\mathbb CK.
                                                               \tag{4}
\]
Then \(p\in\{0,1\}\), and hence \(p\in D_H\).

Put \(z=B_0r\in U_K\) and
\[
                  q=(1+zz^*)^{-1/2}\in N_K.
\]
This bounded positive operator has zero kernel and dense range.
It is therefore an actual affiliated unit, with inverse \((1+zz^*)^{1/2}\in U_K\).
The polar decomposition of \(z\) gives \(qz\in N_K\) and \(\|qz\|\le1\).
No assertion that \(q\in D_K\) or \(q\in D_G\) is needed.

In the affiliated algebra, form
\[
                  y=qg^{-1}x=qg^{-1}A-(qz)C.              \tag{5}
\]
Both terms on the right belong to \(\mathcal B\): \(q,qz\in N_K\), and every group word is a finite alternating product of \(K\)- and \(H\)-group elements.
In particular (5) is a bounded element of \(N_G\).
All products and inverses used to obtain (5) are taken in \(U_G\); the bounded expression identifies the resulting affiliated operator, so no common operator-domain assertion is implicit.
Since \(xp=0\), we have \(yp=0\).
If \(p\ne0\), (3) gives \(y=0\), and multiplication by the actual inverse of \(qg^{-1}\) gives \(x=0\).
Its actual kernel projection is then \(p=1\).
This proves the claim.

The proof uses only that \(z\) is affiliated to \(N_K\); the cyclic inverse supplies this condition for the prescribed input.
It neither replaces the original arbitrary \(B\) by a single-coset one nor imposes a condition on the support of an intermediate affiliated solution.

### A minimal two-coset cutoff test

Take a nontrivial \(h\in H\), and consider the fixed two-coset coefficient
\[
                            B=1+h.
\]
No nonzero cutoff from \(N_K\) makes this two-coset expression bounded:
\[
 q\in N_K,\quad q(1+h)r\in N_G\quad\Longrightarrow\quad q=0.
                                                               \tag{6}
\]
To prove this, use the same \(r_n\) as in (10).
If \(q(1+h)r\) were bounded, then \(q(1+h)r_n=q(1+h)re_n\) would be uniformly bounded in \(L^2\).
The two cross terms in its squared norm vanish, because their traces reduce cyclically to the trace of an \(N_K\)-element times the centered group element \(h\) or \(h^{-1}\).
Also \(h^{-1}N_Kh\) and \(N_K\) are free, as follows directly by reducing alternating group words and extending to the von Neumann algebras.
Consequently
\[
 \begin{split}
 \|q(1+h)r_n\|_2^2
  &=\|qr_n\|_2^2+\|qhr_n\|_2^2\\
  &=\|qr_n\|_2^2+\tau(q^*q)\|r_n\|_2^2.                 \tag{7}
 \end{split}
\]
If \(q\ne0\), the second term diverges, a contradiction.
The same calculation excludes any nonzero finite column of \(N_K\)-entries whose product with \((1+h)r\) is bounded entrywise.
Thus amplification using only such left \(K\)-cutoffs does not repair this normalization.

This does not exclude left multipliers from the larger finite-word ring \(\mathcal B\), rational matrix operations, or a direct separation of two different prefixes.
It is not a counterexample to (1): for \(A=0,C=1\), the tested \(x=-(1+h)r\) is itself an actual unit, because \(h\) has infinite order.

## Scope and limits

The following actual calculations retain the limits of the method and do not enlarge the three assertions in the statement.

### The original affiliated equations and a support obstruction

For the full input (1), retain
\[
                     v=rCp,\qquad dv=Cp,\qquad Bv=Ap.      \tag{8}
\]
These are identities in \(U_G\).
The hypotheses do not imply that \(v\) has finitely many \(H\)-cosets even when affiliated \(H\)-coefficients are allowed.

For an explicit valid input, take
\[
                  A=C=1,\qquad B=1-t.
\]
Then \(x=0\), \(p=1\), and \(v=r\).
We have
\[
 r\notin\left\{\sum_{j=1}^m f_jg_j:f_j\in U_H,\ g_j\in G\right\},
\qquad
 r\notin\left\{\sum_{j=1}^m g_jf_j:f_j\in U_H,\ g_j\in G\right\}.
                                                               \tag{9}
\]
Here is an actual tracial proof, which avoids assigning Fourier coefficients to the nonintegrable operator \(r\).
Let \(e_n=1_{[0,n]}(|r|)\in N_{\langle t\rangle}\), and set \(r_n=re_n\).
Then \(r_n\in N_K\) and
\[
 \|r_n\|_2^2\longrightarrow\infty,
\qquad
 \int_{-\pi}^{\pi}|1-e^{i\theta}|^{-2}\,\frac{d\theta}{2\pi}=\infty.
                                                               \tag{10}
\]
For every nonzero \(q\in N_H\), freeness and the trace identity for two bounded factors give
\[
             \|qr_n\|_2^2=\tau(q^*q)\|r_n\|_2^2,
\qquad       \|r_nq\|_2^2=\tau(q^*q)\|r_n\|_2^2.         \tag{11}
\]
Thus neither \(qr\) nor \(rq\) can be bounded.
For example, boundedness of \(qr\) would bound \(qr_n=(qr)e_n\) uniformly in operator norm and hence in \(L^2\), contradicting (10)--(11).
For \(rq\), use \(r_nq=e_n(rq)\), since \(r\) is normal and commutes with \(e_n\).

If the first representation in (9) existed, the common left cutoff
\[
                      q=(1+\sum_j f_jf_j^*)^{-1/2}\in N_H
\]
would be a nonzero actual unit and would make every \(qf_j\), and hence \(qr\), bounded.
This contradicts (11).
For the second representation, use the common right cutoff \((1+\sum_j f_j^*f_j)^{-1/2}\).
This proves both assertions in (9).

The [specific injection of C373 v3](Yin_C_A0373_v3.md#the-particular-injection-that-replaces-flatness-over-the-group-ring) concerns its stated induced finite-coset module, balanced over the actual division ring \(D_H\).
Equation (9) prevents an automatic application to the intermediate \(v\) in (8).
It is not a counterexample to that injection or to the desired conclusion about \(p\).

### What bounded cyclic resolvents do and do not give

For \(0<\rho<1\), set
\[
               r_\rho=(1-\rho t)^{-1}\in N_K,
\qquad         x_\rho=A-Br_\rho C\in\mathcal B.
\]
Using (8), the exact identity is
\[
 \begin{split}
 r_\rho Cp
   &=r_\rho(1-t)v
     =v-(1-\rho)r_\rho tv,\\
 x_\rho p&=(1-\rho)Br_\rho tv.                            \tag{12}
 \end{split}
\]
The multipliers \((1-\rho)r_\rho t\) have norm at most one and converge strongly to zero, since their circle functions tend to zero away from \(1\), a spectral null set.
Their products with the fixed affiliated \(v\) converge to zero in measure, by first cutting \(v\) to a bounded operator on a projection of arbitrarily large trace.
This gives measure convergence of the residual in (12), not its vanishing for any \(\rho<1\).
It supplies no uniform integrability permitting passage to \(E_H(x_\rho^*x_\rho)\).
The proof of (3) needs an exact annihilation, and cannot be invoked from that convergence.
Even for scalar operators, nonzero \(\varepsilon I\) have zero kernel while their norm limit is zero with full kernel.
There is therefore no kernel-preservation inference here.

### The unresolved two-coset matrix elimination

For general two-coset data \(B=g_1B_1+g_2B_2\), put \(z_i=B_ir\),
\[
 q=(1+z_1z_1^*+z_2z_2^*)^{-1/2}\in N_K,\qquad u_i=qz_i\in N_K,
\qquad v_i=z_iCp.
\]
This legitimate common cutoff yields a bounded finite-word matrix equation
\[
 \begin{pmatrix}
 A&-g_1&-g_2\\
 u_1C&-q&0\\
 u_2C&0&-q
 \end{pmatrix}
 \begin{pmatrix}p\\v_1\\v_2\end{pmatrix}=0.                \tag{13}
\]
The matrix entries belong to \(\mathcal B\), and entrywise expectation of its Gram matrix belongs to \(M_3(\mathbb CH)\).
However, \(v_1,v_2\) are actual affiliated \(G\)-operators, not known \(H\)-operators.
Conditional expectation is only \(N_H\)-bimodular and is not defined on arbitrary nonintegrable products.
It cannot be passed through these two components to obtain a kernel vector of that expected Gram matrix.
The exact missing step is a descent or elimination of these actual components that preserves finite \(H\)-coefficient information.
Merely writing (13), or replacing its components by arbitrary bounded cutoffs in \(N_G\), supplies no such step.

### Exact cyclic remainders and the coefficient-extraction gap

There is a finite actual reduction of the original coefficients along \(T=\langle t\rangle\).
Choose the finitely many cosets \(uT\) meeting the support of \(B\), and write
\[
                  B=\sum_u u b_u(t),\qquad
                  b_u(Z)\in\mathbb C[Z,Z^{-1}].
\]
For each summand, write \(b_u(Z)=q_u(Z)(1-Z)+\beta_u\), where \(\beta_u=b_u(1)\).
Similarly, using the cosets \(Tv\) meeting the support of \(C\), write
\[
 C=\sum_v c_v(t)v,\qquad
 c_v(Z)=(1-Z)s_v(Z)+\gamma_v,\qquad\gamma_v=c_v(1).
\]
All sums are finite, so there are actual group-algebra identities
\[
 B=Qd+B_0,\qquad C=dR+C_0,
\qquad B_0=\sum_u\beta_u u,\quad C_0=\sum_v\gamma_v v.
\]
Consequently, in \(U_G\),
\[
 \begin{split}
 x&=A'-B_0rC_0
   =A'-\sum_{u,v}\beta_u\gamma_v\,u r v,\\
 A'&=A-BR-QC_0\in\mathbb CG.                              \tag{14}
 \end{split}
\]
This calculation uses only \(dr=rd=1\) and finite distributivity.
In particular, if either residual coefficient \(B_0\) or \(C_0\) vanishes, then \(x\in\mathbb CG\) and (3) proves the desired dichotomy.

Formula (14) isolates finitely many possible strands \(ut^nv\), but it does not itself assign Fourier coefficients to the affiliated operators \(urv\).
The gap cannot be closed by saying that bounded approximations converge in measure.
Indeed, both
\[
             r_\rho=(1-\rho t)^{-1}\quad(\rho\uparrow1),
\qquad       r_n=r1_{[0,n]}(|r|)\quad(n\to\infty)
\]
converge in measure to the same actual \(r\).
For the first approximation, the norm-convergent geometric series gives
\[
                           \tau(r_\rho)=1.
\]
For the second, the circle function of \(r\) has real part \(1/2\) and imaginary part odd under \(\theta\mapsto-\theta\).
The cutoff \(1_{[0,n]}(|r|)\) is invariant under that reflection.
Therefore
\[
                   \tau(r_n)=\tfrac12\tau(e_n)\longrightarrow\tfrac12.
                                                               \tag{15}
\]
Thus even the zeroth Fourier coefficient has different limits for these two bounded regularizations of the same affiliated operator.
There is no contradiction: \(r\notin L^1(N_K)\), and trace is not continuous for convergence in measure on this unbounded family.

The missing input after (14) is a faithful coefficient realization on the specific finite sums \(\sum urv\), compatible with their actual affiliated products with \(p\) and with closure of those products.
A chosen formal Laurent convention, or one of the approximations in (15), does not establish that compatibility or faithfulness.
This observation does not rule out such a realization proved by an additional argument.
No assertion about an extended-positive conditional expectation of \(x^*x\) is made: identifying its kernel through finitely many \(\mathbb CH\)-coefficients would itself require a new proof beyond (14).

### Remaining boundary and reuse

The proof for (4) supplies an actual coefficient descent without \(D_K\)-regularity.
The concrete two-coset estimate (6) shows why repeating its \(K\)-cutoff, even in a finite column, cannot cover general \(B\).
The more general matrix equation (13) preserves the original constraints but leaves the affiliated elimination unresolved.
The cyclic remainder identity (14) is exact, while (15) prevents deducing a faithful Fourier extraction merely from bounded measure approximation.
No injection for a larger module of internal \(K\)-affiliated coefficients has been proved here.
If such an injection is proposed, its domain and actual multiplication map must be stated and proved; it is not the already established specific map in C373 v3.

The [free-product recovery theorem](Yin_C_A0142_v1.md#statement) assumes regular division closures for both vertex groups and therefore does not apply to the unspecified \(K\).
The [free-group ambient descent](Yin_C_A0169_v1.md#statement) applies when the ambient group is free, which is not assumed here.
The [expectation obstruction](../ledger/Yin_L_A0080_v1.md) prevents substituting an unrestricted rationality-preservation claim for the finite bounded calculation (2).
This probe proves the single-coset case and identifies a concrete failure of its most immediate two-coset normalization.
The arbitrary two-coset and arbitrary-\(B\) statements remain open in this investigation.

## Assessment history

### Decision single-coset-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-02T09:46 |
| status | open |
| reason | The bounded finite-word descent, actual single-coset normalization and precise two-coset cutoff obstruction await independent whole-chain inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The three exact assertions, original one-inverse hypotheses, finite-column cutoff scope and unresolved arbitrary-B boundary. |
| argument | [Argument](#argument) | Complete finite-word conditional expectation, actual affiliated-unit normalization, scalar recovery, two-coset norm calculation and finite-column consequence. |
| argument | [Scope calculations](#scope-and-limits) | Exact original equations, failure of finite affiliated H-coset support, cyclic-resolvent residual, bounded matrix equation, Laurent remainder identity and inequivalent coefficient limits; no unproved general descent is adopted. |
| dependency | [Actual free-group division theorem](../audits/literature/Lin93/Yin_U001.md#lin93-u001) | Lin93 Theorem 1.3 and its free-group specialization supply the actual division ring D_H only. |
| dependency | [Affiliated operations and common cutoffs](../audits/literature/Lin00/Yin_U001.md#lin00-u001) | Finite-tracial closed affiliated ring operations, polar decomposition and bounded common left and right cutoffs with actual-unit denominators. |
| dependency | [Accepted actual subgroup embeddings](Yin_C_A0373_v3.md#decision-reviewed-subgroup-division-criterion) | Only the canonical subgroup affiliated embeddings and preservation/reflection of actual inverses; the particular tensor injection is not promoted to a larger one. |

### Decision reviewed-single-coset-descent

| Field | Value |
| --- | --- |
| date | 2026-12-02T10:06 |
| status | proved |
| reason | Independent whole-chain inspection verifies the bounded coefficient descent, actual single-coset recovery, exact two-coset cutoff obstruction and every retained scope calculation without a regularity premise on K. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All three assertions, actual one-inverse and free-factor kernel hypotheses, finite-column cutoff scope and the unresolved arbitrary-B boundary. |
| argument | [Argument](#argument) | Whole finite-word expectation, actual affiliated-unit normalization, scalar recovery, two-coset norm calculation and finite-column consequence. |
| argument | [Scope calculations](#scope-and-limits) | Complete original equations, finite affiliated-coset obstruction, cyclic-resolvent residual, bounded matrix equation, Laurent remainder and inequivalent trace limits. |
| dependency | [Actual free-group division theorem](../audits/literature/Lin93/Yin_U001.md#lin93-u001) | Exactly the actual division ring of F(a,b), with the source scope checked in the selected review. |
| dependency | [Affiliated operations and common cutoffs](../audits/literature/Lin00/Yin_U001.md#lin00-u001) | Closed affiliated ring operations and actual-unit bounded left/right cutoffs with the stated order. |
| dependency | [Accepted subgroup embeddings](Yin_C_A0373_v3.md#decision-reviewed-subgroup-division-criterion) | Canonical subgroup affiliated inclusions and preservation/reflection of actual inverses only; no larger tensor injection is adopted. |
| review | [Independent whole finding](../audits/reviews/Yin_R_A0315_v1.md#whole-finding) | Entire statement, arguments, actual source and operator interfaces, every countercheck and all original-Task and general-B limits. |

## Current assessment

[Selected decision](#decision-reviewed-single-coset-descent)
