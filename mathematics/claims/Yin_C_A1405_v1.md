---
author: Yin
---

# Bounded ranks in corrections of a one-site compression

For the kernel projection of a finite group-ring matrix, can one recover its group trace as an ordinary rank by correcting its compression at the identity?
The question in [S99](../strategies/Yin_S_A0099.md#next-discriminating-step-and-decision-conditions) and [S112](../strategies/Yin_S_A0112.md#central-obstruction-and-key-open-points) distinguishes bounds on the ranks of the correcting operators from bounds on their trace norms.
We give an integral matrix over a finitely presented torsion-free group whose von Neumann algebra is a factor.
For this matrix an exact trace-class correction exists, yet every fixed bound on the ordinary ranks of the correcting operators leaves a positive error.
The matrix has kernel dimension one.
The obstruction concerns the proposed method for [A0001](../tasks/Yin_T_A0001_v1.md#contract) and [A0004](../tasks/Yin_T_A0004_v2.md#contract).

This project deduction of 23 December 2026 UTC uses the two traces in [C1355](Yin_C_A1355_v1.md#statement).
When the group is amenable and its complex group algebra is a domain, we characterize bounded-rank approximation by an equation for a Gram matrix over the group algebra.
The necessity proof replaces a bounded list of Hilbert vectors by solutions of the same translation equations with a common denominator of bounded support.
An invariant valuation obstructs the Gram equation in the example.
The positive result uses the polar decomposition of a finite column and only an inverse first moment of its singular value.

## Statement

Let \(S\) be a finite generating list of a group \(G\), with word length \(|\cdot|_S\) allowing inverses.
Write \(H=\ell^2(G)=L^2(M,\tau)\) for \(M=\mathcal N(G)\) with group trace \(\tau\).
Use \(H_m=H^m\) and sum the group traces on label diagonals to obtain \(\tau_m\).
Group-ring matrices act on the left.
Write \(\rho_s\delta_g=\delta_{gs}\) on sites, with the appropriate label multiplicity, and let \(e_m\) be the orthogonal projection onto the labels at the identity.
For an orthogonal projection \(P\in M_m(M)\) set
\[
  Y=P e_m P,\qquad
  \partial K=\sum_{s\in S}[\rho_s,K_s],\qquad
  [U,T]=UT-TU .
\]
Use \(\|\cdot\|_{\mathrm{Tr},1}\) for the ordinary trace norm on Hilbert space.
For \(1\le n\le m\) and a nonnegative integer \(N\) let
\[
 \varepsilon_N(P,n)=
 \inf_{\substack{L=L^*=L^2,\ \operatorname{rank} L=n\\
                  \sum_s\operatorname{rank}K_s\le N}}
        \|Y-L-\partial K\|_{\mathrm{Tr},1}.                              \tag{1}
\]
All ranks in (1) are ordinary ranks on \(H_m\), and the operators \(K_s\) have unrestricted norms.

**Gram criterion.**
Suppose \(G\) is amenable, \(\mathbb CG\) is a domain and \(P\) projects onto the kernel of \(B\in M_{\ell,m}(\mathbb CG)\).
Then \(\varepsilon_N(P,n)=0\) for some \(N\) if and only if
\[
 \tau_m(P)=n,\qquad
 \exists\, c\in M_{m,n}(\mathbb CG),\quad 0\ne d\in\mathbb CG,\qquad
                  Bc=0,\qquad c^*c=(d^*d)I_n .                          \tag{2}
\]
When (2) holds one can keep \(L\) fixed in a sequence attaining zero error in the limit.

**Trace-class correction.**
For any \(G\) with the stated marking, let \(x=\sum_g x_g g\in M_{m,1}(\mathbb CG)\) be injective on \(H\).
Write \(x=VR\) with \(R=(x^*x)^{1/2}\) and \(V^*V=1\).
If the spectral integral \(\tau(R^{-1})\) is finite, then for \(P=VV^*\) and \(L=V e_1 V^*\) there are trace-class \(K_s\) satisfying
\[
     Y-L=\partial K,\qquad
     \sum_s\|K_s\|_{\mathrm{Tr},1}
          \le \tau(R^{-1})\sum_g |g|_S\,\|x_g\|_{\mathbb C^m}.             \tag{3}
\]

**Separation on a factor.**
Let \(G=\mathbb Z^6\rtimes_A\mathbb Z\), with the generator \(t\) acting by three copies of
\(\left(\begin{smallmatrix}2&1\\1&1\end{smallmatrix}\right)\).
Write \(z_i,w_i\) for the three pairs of base generators and set
\[
 X_i=z_i-1,\qquad Y_i=w_i-1,\qquad
 D_i=X_i^2-X_iY_i-Y_i^2\qquad(1\le i\le3).
\]
Use the column \(x\) with successive triples \((D_i,X_i^3,Y_i^3)\) and put
\[
                  h=x^*x,\qquad B=hI_9-xx^*\in M_9(\mathbb ZG).
\]
This group is finitely presented, torsion-free and amenable.
Its complex group algebra is a domain and its group von Neumann algebra is a factor.
The kernel projection \(P\) of \(B\) has \(\tau_9(P)=1\) and satisfies (3) for this column.
For every finite marking and every \(N\),
\[
                         \varepsilon_N(P,1)>0.                            \tag{4}
\]
Thus even with \(L\) variable and with no cost bound, approximation requires unbounded ordinary input ranks.

## Argument

### Common denominators for range projections

Throughout the proof of (2) put \(\mathcal A=\mathbb CG\) and assume amenability and the domain property.
Every nonzero \(a\in\mathcal A\) acts injectively on the left by [Elek, Theorem 1, arXiv v1, p. 2](../audits/literature/Ele03/Yin_U001.md#complete-proof-of-theorem-1).
The [source inspection](../audits/literature/Ele03/Yin_U001.md#ele03-u001) covers the theorem and its proof for finitely generated amenable groups.
Here the domain hypothesis excludes an algebraic annihilator.
For clarity, if the kernel had group dimension \(\alpha>0\), its restrictions to a finite set \(F\) would span at least \(\alpha |F|\) dimensions, by the trace of the compressed kernel projection.
For \(T=\operatorname{supp}a\), their images under \(a\) are supported in \(TF\setminus\bigcap_{g\in T}gF\), since on the intersection the full equation is retained.
Along left Følner sets this gives fewer than \(\alpha |F|\) output coordinates and hence a nonzero finite annihilator.
Applying injectivity to \(a^*\) gives dense range for \(a\).
The involution on \(L^2(M)\) gives the corresponding assertions on the right.

Let \(A\in M_{k,l}(\mathcal A)\) and let \(Q\) project onto \(\overline{A H_l}\) in \(H_k\).
This projection belongs to \(M_k(M)\) by invariance under all right translations.
We claim that there are a submatrix \(A_0\) consisting of \(r\) columns, a nonzero \(d\in\mathcal A\) and \(C\in M_{r,k}(\mathcal A)\) with
\[
                         Q(dI_k)=A_0 C.                                  \tag{5}
\]
The supports of \(d,C\) can be bounded by a fixed finite set when the dimensions are bounded and the entries of \(A\) have support in a fixed finite set.
In the zero case take \(r=0\) and \(d=1\).

Take \(A_0\) to be a maximal sublist of columns independent over \(\mathcal A\) on the right.
For each remaining column \(a\) a right relation gives \(a b=A_0 v\) with \(0\ne b\in\mathcal A\).
Dense range of \(b\) gives \(\overline{\operatorname{ran}A_0}=\operatorname{ran}Q\).
We adapt the finite-support argument in the [source audit of Tamari's theorem, stated in Lin06, Theorem 2.6](../audits/literature/Lin06/Yin_U001.md#amenable-domain-localization), to the simultaneous equations
\[
                     A_0^* A_0 C=A_0^*(d I_k).
\]
Choose a finite set \(T\) containing the identity and all possible supports of the coefficients on the left of the unknowns.
Choose a finite nonempty \(F\) with \(rk|TF|<(rk+1)|F|\), uniformly for the finitely many possible positive sizes.
With all unknowns supported in \(F\) there are \((rk+1)|F|\) scalar unknowns and at most \(rk|TF|\) equations.
A nonzero solution has \(d\ne0\), since \(A_0^*A_0 C=0\) implies \(A_0 C=0\) and then \(C=0\) by independence.
The residual \(dI_k-A_0 C\) has range orthogonal to the range of \(A_0\), giving (5).

Apply (5) to \(B^*\), with \(Q=I_m-P\).
There is a fixed \(0\ne q\in\mathcal A\) such that \(P(qI_m)\) has group-ring entries.

### Preserving the translation equations

Suppose the infimum in (1) is zero for some fixed \(N\).
The ordinary trace of \(Y\) is \(\tau_m(P)\) by summing the squared norms of the columns of \(P\) at the identity.
Taking traces gives \(\tau_m(P)=n\).
Consider one approximating tuple, suppressing the sequence index.
Choose an orthonormal basis \(\xi_1,\ldots,\xi_n\) for \(L H_m\) and write each \(K_s\) as a sum of \(\operatorname{rank}K_s\) operators \(|u\rangle\langle v|\).
Let \(E\subset H\) be the span of the following scalar vectors.

* Include all \(P_{ab}\) as vectors in \(L^2(M)\), and the components of the \(\xi_i\).
* For each summand of \(K_s\) include all components of \(u,v,\rho_su,\rho_s^*v\).

Its dimension \(k\) is at most \(k_0=m^2+mn+4mN\).
We seek a complex linear map \(\phi:E\rightarrow H\) satisfying
\[
 \phi(P_{ab})q=P_{ab}q,\qquad
 \phi(\rho_su)=\phi(u)s,\qquad
 \phi(\rho_s^*v)=\phi(v)s^{-1}                                           \tag{6}
\]
on the listed vectors, acting componentwise.
The first equations fix the entries \(P_{ab}\) by right injectivity.
The construction uses finite lists of translates as in [C1057](Yin_C_A1057_v1.md#the-commutator-equation).
Here the error in the boundary equation can be nonzero, and we need uniform support control as the tuple varies.

Choose an orthonormal basis of \(E\).
Writing its images as a row \(y\in L^2(M)^{1\times k}\) turns (6) into \(y A=b\), with \(A,b\) over \(\mathcal A\).
Their sizes and supports are bounded independently of the tuple, since the variable basis coordinates are complex scalars, the translations are fixed and \(P_{ab}q\in\mathcal A\).
The row \(y_0\) for the inclusion is a solution.
Apply (5) to this \(A\) and set \(y=y_0 Q\).
Right multiplication by a bounded projection contracts the row \(L^2\) norm, and \(QA=A\).
Thus the resulting \(\phi\) has operator norm at most its Hilbert–Schmidt norm \(\|y\|_2\le\sqrt{k}\).
Moreover,
\[
                     y(dI_k)=y_0 A_0 C=b_0 C,                             \tag{7}
\]
where \(b_0\) uses the matching columns of \(b\).
In particular all images multiplied on the right by this same \(d\) lie in a fixed finite support space, independently of the approximating tuple.

On operators supported on \(E^m\) on both sides, use the linear map
\[
           |u\rangle\langle v| \ \longmapsto\ \phi(u)\phi(v)^*
                                  \quad\text{in } L^1(M_m(M),\tau_m).
\]
It is well defined by expansion in a basis, with norm at most \(k\) from ordinary trace norm to tracial \(L^1\), by singular value decomposition and \(L^2\)-Cauchy–Schwarz.
All tracial products of two \(L^2\) factors here and below can be taken by continuous extension from bounded matrices.
The image of \(Y\) is \(PP^*=P\).
The image of \(L\) is \(W W^*\), where the \(i\)-th column of \(W\) is \(\phi(\xi_i)\).
Each commutator maps to zero, since its two terms have images \(\phi(u)s\phi(v)^*\) and \(\phi(u)(\phi(v)s^{-1})^*\).
Returning to the sequence gives
\[
      \|P-W_j W_j^*\|_{1,\tau_m}
       \le k_0\|Y-L_j-\partial K_j\|_{\mathrm{Tr},1}\longrightarrow0.       \tag{8}
\]

### Recovering the Gram matrix

For any bounded \(m\)-by-\(n\) matrix \(W\) over \(M\), the traces of the positive parts of \(W^*W-I_n\) and \(WW^*-I_m\) agree by polar decomposition.
The latter trace is at most \(\|WW^*-P\|_{1,\tau_m}\), by testing on the positive spectral projection and using \(P\le I_m\).
Since \(\tau_m(P)=n\), the identity \(|a|=2a_+-a\) for self-adjoint \(a\) gives
\[
            \|W^*W-I_n\|_{1,\tau_n}\le3\|WW^*-P\|_{1,\tau_m}.
\]
Approximation in \(L^2\) extends this estimate to \(W_j\).
Also \(\|(I_m-P)W_j\|_2^2=\tau_m((I_m-P)W_jW_j^*)\rightarrow0\).

Normalize the \(d_j\) from (7) to \(\|d_j\|_2=1\).
They have uniformly bounded operator norms by their common finite support.
The matrices \(c_j=W_j(d_j I_n)\) have supports in a fixed finite set by (7) and bounded \(L^2\) norms by (8).
Pass to a subsequence on which \(d_j,c_j\) converge coefficientwise, hence in operator norm, to \(d,c\) over \(\mathcal A\), with \(\|d\|_2=1\).
The estimate \(\|(I_m-P)c_j\|_2\le\|(I_m-P)W_j\|_2\|d_j\|_\infty\rightarrow0\) gives \(Pc=c\), hence \(Bc=0\).
Also
\[
  c_j^*c_j-(d_j^*d_j) I_n
     =(d_j^* I_n)(W_j^*W_j-I_n)(d_j I_n)\longrightarrow0
                                      \quad\text{in tracial }L^1.
\]
This proves (2).
The compactness step is related to [C385](Yin_C_A0385_v1.md#recovering-the-single-limiting-entry), but requires convergence only of the Gram products and the range defect before clearing denominators.

### From the Gram matrix to bounded ranks

We use the simultaneous site translations of [C1355](Yin_C_A1355_v1.md#moving-the-second-site-to-the-identity), also for rectangular operators.
Moving a block \(T\) at \((a,b)\) to \((as,bs)\) changes it by \([\rho_s,T\rho_s^*]\).
Moving it to \((as^{-1},bs^{-1})\) changes it by \([\rho_s,-\rho_s^*T]\).
Here the rectangular commutator uses the output translation on the left and the input translation on the right.
Thus a finite-site operator differs by a finite-site boundary from the operator obtained by moving all its blocks to \((ab^{-1},1_G)\) and adding.
For any finite group-ring matrix \(J\) with \(p\) rows, the blocks of \(J^*e_p J\) are \(J_{a^{-1}}^* J_{b^{-1}}\), where \(J_g\) are its group coefficients.
The sum at \((g,1_G)\) is \(\sum_b J_{b^{-1}g^{-1}}^* J_{b^{-1}}\), precisely the coefficient of \(J^*J\) at \(g\).

Assume (2) and put \(D=d I_n\).
The rule \(D\xi\mapsto c\xi\) extends by the Gram equality and dense range of \(D\) to an equivariant isometry \(V:H_n\rightarrow H_m\).
Its range lies in \(P H_m\), and equality of group traces gives \(VV^*=P\).
For \(Z=V^* e_m V-e_n\) we have
\[
           D^* Z D=c^* e_m c-D^* e_n D=\partial T
\]
with fixed finite-site inputs \(T_s\), since the moved sums cancel by (2).
Write \(D=U|D|\) with \(U\) unitary by injectivity and dense range.
For \(f_j(r)=r^{-1}\mathbf1_{[1/j,\infty)}(r)\), extended by zero at zero, set \(F_j=f_j(|D|)U^*\).
Then \(D F_j\) are projections increasing strongly to \(I_n\).
As \(Z\) has finite rank, \((D F_j)^* Z(D F_j)\rightarrow Z\) in ordinary trace norm.
Conjugating by \(V\) gives the desired approximation with
\[
                 L=V e_n V^*,\qquad K_{s,j}=V F_j^* T_s F_j V^* .
\]
Equivariance passes the commutators through these factors, and each ordinary input rank is at most \(\operatorname{rank}T_s\).
This proves the converse of (2).

### A trace-class correction from a finite column

Now let \(x=VR\) be as in (3), without the amenability or domain hypotheses.
Put \(D=V R V^*\), \(Z=Y-L\) and \(C=e_m x-x e_1\).
Thus \(D V=x\), \(D P=P D=D\), and
\[
                 D Z+Z D=P(C V^*+V C^*)P.                                \tag{9}
\]
Indeed \(CV^*=e_mD-DL\) and \(VC^*=De_m-LD\).

For each \(g\), the two terms in \(C\) place \(x_g\) at \((1_G,g^{-1})\) and \(-x_g\) at \((g,1_G)\).
Move a block \(x_g\) from \((g,1_G)\) to \((1_G,g^{-1})\) by a shortest word and take the final block minus the initial block.
The preceding commutator formulas express \(C\) as \(\sum_s[\rho_s,T_s]\), with \(|g|_S\) terms from \(g\) in the inputs taken together.
Each such term has the form \(|a\rangle\langle b|\) with \(a=\pm x_g\delta_i\), \(b=\delta_j\) at single sites \(i,j\).

Set
\[
      U=(I_m-D)(I_m+D)^{-1},\qquad
      J_k=U^k(I_m+D)^{-1}P\quad(k\ge0).
\]
The contraction \(U\) is self-adjoint and \(U^k P\rightarrow0\) strongly by the spectral theorem, since \(R\) has zero kernel.
Multiplying \(Z-UZU\) on both sides by \(I_m+D\) gives \(2(DZ+ZD)\).
Telescoping, using (9) and the finite rank of \(Z=PZP\), gives in ordinary trace norm
\[
          Z=2\sum_{k\ge0} J_k(CV^*+VC^*)J_k.                            \tag{10}
\]
In fact the remainder after \(k=0,\ldots,j-1\) is \(U^j Z U^j\).

Write \(J_k=V f_k(R)V^*\), where \(f_k(r)=(1-r)^k/(1+r)^{k+1}\).
For \(r>0\) the geometric sum of \(f_k(r)^2\) is \(1/(4r)\).
Consequently for a bounded \(w\in M\), viewed as a vector in \(H\),
\[
         \sum_{k\ge0}\|f_k(R)w\|_2^2
               \le \tfrac14\|w\|_\infty^2\tau(R^{-1}).
\]
This follows by writing each squared norm as \(\tau(f_k(R)^2ww^*)\) and using monotone convergence of the scalar spectral integrals.
For the single-site terms above, \(V^*a,b\) belong to \(M\) with \(\|V^*a\|_\infty\le\|x_g\|_{\mathbb C^m}\) and \(\|b\|_\infty=1\), since sites correspond to unitaries.
Cauchy–Schwarz in \(k\) now gives
\[
       \sum_k\|J_k a\|_2\|J_k V b\|_2
            \le \tfrac14\tau(R^{-1})\|x_g\|_{\mathbb C^m}.
\]
It follows that \(A_{s,k}=J_k T_s V^* J_k\) are absolutely summable in ordinary trace norm over \(s,k\).
Since \([\rho_s,A]^*=[\rho_s,\rho_s^* A^*\rho_s^*]\), equation (10) gives
\[
             K_s=2\sum_{k\ge0}\big(A_{s,k}+\rho_s^* A_{s,k}^*\rho_s^*\big).
\]
All factors moved through translations are equivariant.
The factor four in the cost estimate cancels the preceding \(1/4\), proving (3).

### The group and the projection

Use the group in the statement, writing \(t a t^{-1}=\sigma(a)\) on the base.
Commutation of the six base generators and the six conjugation relations give a finite presentation, since \(A\) is invertible over \(\mathbb Z\) and every word reduces to a base element times \(t^j\).
Projection onto the height \(j\) and torsion-freeness of the base give torsion-freeness.
For right Følner sets take boxes in the base times \(-l\le j\le l\).
Translation by \(t\) costs two end slices in the symmetric difference, and right multiplication by a base generator translates each slice by a fixed vector for fixed \(l,j\).
Increasing the side lengths sufficiently for each \(l\) and then taking \(l\rightarrow\infty\) gives amenability.
The complex group algebra is a domain by taking the highest powers of \(t\) in a product and using the domain property of the base Laurent ring.

No nonzero power of \(A\) has eigenvalue \(1\).
Each nonidentity base element therefore has infinitely many conjugates by powers of \(t\), and conjugating any element of height \(j\ne0\) by the base changes its base coordinate by all vectors in \((I-A^j)\mathbb Z^6\).
Hence all nonidentity conjugacy classes are infinite.
A central element of \(M\) has square-summable coefficients constant on these classes, so it is scalar.

Left multiplication by the base algebra acts separately on each \(\ell^2(\mathbb Z^6)t^j\) by the same convolution.
Under Fourier transform on the base, the function
\[
          h=\sum_i\big(|D_i|^2+|X_i|^6+|Y_i|^6\big)
\]
vanishes only at the identity.
Thus \(R=h^{1/2}\) acts injectively and the bounded column \(V=x h^{-1/2}\) defined almost everywhere is an isometry.
Since \(B=h(I_9-VV^*)\), its kernel projection is \(P=VV^*\), of group trace one.
The trace on the base is integration against normalized Haar measure.
In angle coordinates \(\theta\) near the identity, \(h\ge c_0|\theta|^6\) for some \(c_0>0\), so \(h^{-1/2}\) is integrable in dimension six.
This proves (3) for the example.

In fact no equivariant isometry onto this range has absolutely summable convolution coefficients.
Otherwise its product with its adjoint would give absolutely summable coefficients for \(P\), which is supported on the base.
Its Fourier matrix would then be continuous on \(\mathbb T^6\) and agree with \(xx^*/h\) everywhere off the identity by continuity there.
Along the \(z_1\) and \(z_2\) circles toward the identity the limits are the distinct coordinate projections onto the \(D_1\) and \(D_2\) labels.

### The valuation obstruction

Let \(\mathcal B=\mathbb C[z_i^{\pm1},w_i^{\pm1}:1\le i\le3]\).
First, every column \(c\in(\mathbb CG)^9\) with \(Bc=0\) is \(xf\) for some \(f\in\mathbb CG\).
Indeed \(h c=x a\) for \(a=x^*c=\sum_j a_j t^j\) with \(a_j\in\mathcal B\).
The \(X_1^3\) coordinate shows \(h\mid X_1^3 a_j\) in \(\mathcal B\) for each \(j\).
The prime \(X_1\) does not divide \(h\), as restriction to \(z_1=1\) leaves a nonzero polynomial.
Unique factorization gives \(h\mid a_j\).
Hence \(a=h f\) and \(h c=h x f\), proving the assertion by cancellation.

For a nonzero \(b\in\mathcal B\) write \(\operatorname{in}(b)\) for its lowest-degree nonzero homogeneous Taylor term in the six variables \(X_i,Y_i\) at the identity.
Put
\[
                 p=\sum_i (X_i^2-X_iY_i-Y_i^2)^2.
\]
This is irreducible over \(\mathbb C\).
Indeed each binary quadratic is a product of two independent linear forms \(u_i,v_i\), giving invertible changes on the three pairs.
The polynomial \(\sum_i u_i^2 v_i^2\) is a quadratic form of rank three in the \(u_i\) over \(\mathbb C(v_1,v_2,v_3)\), whereas a product of two linear forms has rank at most two.
The coefficients in \(\mathbb C[v_1,v_2,v_3]\) have no common nonconstant factor, giving irreducibility in all six variables.

Use the lexicographically ordered pair
\[
       \nu(b)=\big(\deg\operatorname{in}(b),\;
                       \operatorname{ord}_p\operatorname{in}(b)\big),
       \qquad \nu(0)=+\infty .
\]
Here \(\operatorname{ord}_p\) counts the factors of \(p\) in the initial polynomial, with multiplicity.
Initial terms multiply, and adding terms of equal degree cannot decrease the minimum \(p\)-order unless the degree itself increases.
Thus \(\nu\) is multiplicative in additive notation and satisfies the valuation inequality.
It is invariant under the involution, whose initial action conjugates coefficients and negates the variables.
It is invariant also under \(\sigma\), whose initial substitution in each pair is \((2X_i+Y_i,X_i+Y_i)\).
This invertible substitution preserves \(X_i^2-X_iY_i-Y_i^2\) and hence \(p\).

Extend to \(\mathbb CG\) by
\[
                   \nu\Big(\sum_j b_j t^j\Big)=\min_j\nu(b_j).
\]
The involution sends \(b_jt^j\) to \(\sigma^{-j}(b_j^*)t^{-j}\), so invariance persists.
For two nonzero factors, take the largest height attaining the minimum in each.
In the product coefficient at their sum there is exactly one term of minimum possible value, since the twist \(b_i\sigma^i(b_j')\) preserves the sum of the coefficient values.
All other terms there have strictly larger value.
Consequently the minimum in the product equals the sum of the two minima.

Finally the initial term of \(h\) is \(p\), so \(\nu(h)=(4,1)\).
For \(n=1\), equation (2) would give \(f^* h f=d^*d\) with \(f,d\ne0\).
The second coordinate of \(2\nu(f)+(4,1)\) is odd and that of \(2\nu(d)\) is even.
This proves (4).

## Scope of the obstruction

For the factor above, [C1355, part 2](Yin_C_A1355_v1.md#statement) gives zero infimum when the ordinary ranks are unrestricted.
Here (3) also gives zero error in the limit with a fixed rank-one \(L\) and uniformly bounded trace costs, by finite-rank truncation of the trace-class inputs.
With \(b\) equal to the cost bound in (3), cyclicity gives the dual inequality of C1355, part 4,
\[
     |\operatorname{Tr}(A(Y-L))|
        \le b\max_{s\in S}\|[A,\rho_s]\|\qquad(A\text{ of finite rank}).
\]
The coefficient summability hypothesis of part 3 fails for every isometry onto this range.
By (4) no such approximation can have bounded ordinary ranks, even after allowing arbitrary growth in trace cost and changing \(L\) at every step.
Allowing other finite ranks for \(L\) cannot help, since trace convergence forces rank one eventually.

The example excludes a bound on ordinary input ranks deduced solely from the original finite matrix equation, even one allowed to depend on that individual matrix and marking.
It leaves open the separate question of a trace-norm bound for general finite kernels without a given isometry.
It imposes no condition on other projections produced by a weighted optimization and gives no rank-one commutator boundary of the kind tested in [S99](../strategies/Yin_S_A0099.md#breakthrough-target-and-mechanism) and [S112](../strategies/Yin_S_A0112.md#breakthrough-target-and-mechanism).

## Current assessment

[Selected decision](#decision-reviewed-gram-obstruction)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T11:43 |
| status | open |
| reason | The Gram criterion, the trace-class estimate and the factor example await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equivalence of bounded-rank approximation and (2), estimate (3) for injective columns, and separation (4) for the integral matrix. |
| argument | [Argument](#argument) | Uniform support in the translation equations, compactness of the cleared Gram matrices, converse by spectral truncation, trace-class series and the invariant valuation. |
| dependency | [Ele03 U001](../audits/literature/Ele03/Yin_U001.md#complete-proof-of-theorem-1) | Elek's Theorem 1 for scalar convolution on finitely generated amenable groups, with the finite-set argument recalled above. |
| support | [Lin06 U001](../audits/literature/Lin06/Yin_U001.md#amenable-domain-localization) | Finite-support dimension argument for right Ore equations, adapted here to a uniform common denominator for projections. |
| dependency | [C1355](Yin_C_A1355_v1.md#decision-reviewed-local-correction) | Simultaneous translation of site blocks, the unrestricted factor distance and the interpretation of the dual trace-cost bound. |

### Decision reviewed-gram-obstruction

| Field | Value |
| --- | --- |
| date | 2026-12-23T11:51 |
| status | proved |
| reason | I accept the proof and R1359, including the uniform finite set for clearing denominators, the polar series estimate and the parity of the valuation. The matrix has integral rank and separates bounded input ranks from bounded trace cost. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equivalence of bounded-rank approximation and (2), estimate (3) for injective columns, and separation (4) for the integral matrix. |
| argument | [Argument](#argument) | Uniform support in the translation equations, compactness of the cleared Gram matrices, converse by spectral truncation, trace-class series and the invariant valuation. |
| dependency | [Ele03 U001](../audits/literature/Ele03/Yin_U001.md#complete-proof-of-theorem-1) | Elek's Theorem 1 for scalar convolution on finitely generated amenable groups, with the finite-set argument recalled above. |
| support | [Lin06 U001](../audits/literature/Lin06/Yin_U001.md#amenable-domain-localization) | Finite-support dimension argument for right Ore equations, adapted here to a uniform common denominator for projections. |
| dependency | [C1355](Yin_C_A1355_v1.md#decision-reviewed-local-correction) | Simultaneous translation of site blocks, the unrestricted factor distance and the interpretation of the dual trace-cost bound. |
| review | [R1359](../audits/reviews/Yin_R_A1359_v1.md#finding) | Independent review of both implications, the cost estimate, the factor example, the source interfaces and the scope of the obstruction. |
