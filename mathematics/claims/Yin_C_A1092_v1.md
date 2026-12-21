---
author: Yin
---

# Exact pointwise products of solution spaces and zero divisors of least support

On 21 December 2026 UTC a delegated researcher for Yin investigated exact products of finite solutions over amenable groups.
The [regular representation inequality of C935](Yin_C_A0935_v1.md#product-and-stabilizer) concerns the closed span of pointwise products.
Even a proper augmentation ideal can be dense in that topology.
For amenable groups we determine the algebraic span when the two dimensions sum to at least one.
At equality a defect can consist of exactly one character on each right coset of a common subgroup.

For [the zero-divisor question](../tasks/Yin_T_A0002_v2.md#contract), least support gives the same alternative at **all** dimension sums.
In particular, for a shortest zero divisor \(x\) the positive convolution operator with coefficients \(|(xx^*)_g|^2\) is bounded below by a positive constant unless the range closure of \(x\) and its twist by a sign character are orthogonal complements.
In the exceptional case the operator is comparable to a Laplacian.
Both conclusions concern the original finite coefficients of \(x\).

## Statement

### Algebraic products and their spectra

Let \(G\) be any discrete amenable group and \(R=\mathbb C[G]\), with juxtaposition denoting convolution.
Write \(a_g\) for the coefficient at \(g\), \(\bar a\) for coefficientwise conjugation and \(a\odot b\) for the pointwise product.
For nonzero right ideals \(A_0,B_0\subseteq R\), put
\[
 W=A_0\odot B_0=\operatorname{span}_{\mathbb C}
                   \{a\odot b:a\in A_0,\ b\in B_0\}.
\]
It is a right ideal by simultaneous right translation.
Let \(A,B\) be the respective closures in \(\ell^2(G)\), with projections \(\pi_A,\pi_B\) in the group von Neumann algebra \(\mathcal N(G)\) acting by left convolution.
Write \(r=\tau(\pi_A)\), \(s=\tau(\pi_B)\) for their group traces at the identity \(e\), and set
\[
 H_A=\langle\operatorname{supp}(\pi_A\delta_e)\rangle,\qquad
 H_B=\langle\operatorname{supp}(\pi_B\delta_e)\rangle .
\]
For a subgroup \(H\) and a character \(\chi:H\rightarrow\mathbb C^\times\), define
\[
 I(H,\chi)=\left\{z\in R:
          \sum_{h\in H}\chi(h)z_{ht}=0\quad(t\in G)\right\}
          =\sum_{h\in H}(h-\chi(h))R .                             \tag{1}
\]
The second formula follows by subtracting the weighted sum on each right coset at one representative.

Form the positive operator
\[
 K_{A,B}=D_0^*(\pi_A\otimes\pi_B)D_0,\qquad
 D_0\delta_g=\delta_g\otimes\delta_g .
\]
It is left convolution by the pointwise product of the two projection columns at \(e\), an absolutely summable sequence.
We use entrywise conjugation in the group basis for operators, and write \(\bar B\) for the conjugate subspace.

* If \(r+s>1\), then \(W=R\) and \(K_{A,B}\ge (r+s-1)I\).
* If \(r+s=1\), then \(W=R\) or \(H_A=H_B=H\) and \(W=I(H,\chi)\) for a unique character \(\chi\).
  The operator \(K_{A,B}\) is boundedly invertible except precisely when \(W=I(H,\chi)\) with \(\chi\) unitary.
  In that case, with \(p_h=(\pi_A\delta_e)(h)\),
  \[
       K_{A,B}=r(1-r)I-
         \sum_{h\in H\setminus\{e\}}|p_h|^2\overline{\chi(h)}\,h .
                                                                    \tag{2}
  \]
  The weights in the sum total \(r(1-r)\).

These conclusions apply in particular to two spaces of outputs of exact finite systems in the [spectrum of A0009](Yin_C_A1078_v1.md#definition).
For \(S\in M_{m,n}(R)\) and \(C\in M_{1,n}(R)\), take
\[
             A_0=\{Cz:z\in R^n,\ Sz=0\},\qquad D=[S;C].
\]
The projection \(\pi_A\) is the solution projection in [C1076 (1)](Yin_C_A1076_v1.md#the-space-seen-through-a-block-of-rows) for the regular tracial law.
In particular \(r=r(D)-r(S)\), where the rank of a matrix is the trace of the projection onto its range closure, summed over the diagonal.
At \(u>0\), \(0<v\le1\), the quadratic point determines every coefficient of
\[
       C(vI+uS^*S+C^*C)^{-1}C^* .
\]
The error from the corresponding coefficient of \(\pi_A\) is at most the right hand side of [C1076 (2)](Yin_C_A1076_v1.md#the-space-seen-through-a-block-of-rows), uniformly over \(G\).

### Consequences of least support

Suppose now that \(G\) is torsion-free and there exists a nonzero \(x\in R\) with \(xz=0\) for some nonzero \(z\in R\).
Choose such an \(x\) with \(|\operatorname{supp}x|\) least among all such elements of \(R\).
Translate and scale it so \(x_e=1\), and put \(S=\operatorname{supp}x\), \(H=\langle S\rangle\), \(A_0=xR\).
Then \(H_A=H\) and \(H\) has finite abelianization.
For a character of \(H\) put \(x^\chi=\sum_{h\in S}\chi(h)x_h h\).

For every nonzero \(y\in R\), take \(B_0=\bar y R\) and set
\[
          L_{x,y}=(xx^*)\odot\overline{(yy^*)}.
\]
With no restriction on \(r+s\), exactly one of the following holds.

1. \(W=R\), and both \(L_{x,y}\) and \(K_{A,B}\) are positive and boundedly invertible on \(\ell^2(G)\).
2. There is a unique character \(\chi\) of \(H\) with \((x^\chi)^*y=0\).
   Then \(W=I(H,\chi)\), and \(0\) belongs to the spectrum of each operator.
   For some constants \(0<c\le C<\infty\),
   \[
        c\Lambda_\chi\le L_{x,y}\le C\Lambda_\chi,\qquad
        \Lambda_\chi=\sum_{h\in S}(h-\chi(h))(h-\chi(h))^* .        \tag{3}
   \]
   In particular the ordinary Laplacian occurs whenever \(x^*y=0\).

For **\(y=x\)** the second case requires a nontrivial sign character and \(r=1/2\).
In \(\mathcal N(H)\) its twist carries \(\pi_A\) to \(I-\pi_A\).
Both \(x_\pm=(x\pm x^\chi)/2\) have rank one, and in the affiliated algebra \(L^0(\mathcal N(H))\)
\[
                 2\pi_A-I=x_-x_+^{-1} .                            \tag{4}
\]
In particular the Fourier support of this selfadjoint unitary is contained in the odd coset.

If \(r<1/2\), then \(H\) is perfect and \(x\in\mathbb Q[H]\).
For every \(r\) and any two nonzero right ideals \(B_0,C_0\) of \(R\), one has
\[
                  (xR)\odot B_0\odot C_0=R .                       \tag{5}
\]

## Argument

This project deduction of 21 December 2026 UTC uses [C1074](Yin_C_A1074_v1.md#decision-reviewed-affiliated-laws) and [C1076](Yin_C_A1076_v1.md#decision-reviewed-two-errors) for the connection to the quadratic point.
The algebraic and spectral alternatives below follow directly from the finite set arguments and the projection calculations.

### Densities of finite solutions and outputs

Use a net of nonempty finite left Følner sets \(F\), so \(|gF\mathbin{\triangle} F|/|F|\rightarrow0\) for each \(g\in G\).
For a subspace \(U\subseteq\ell^2(G)^n\) write \(U[F]\) for its vectors supported in \(F\) and \(U|_F\) for its restrictions to \(F\).
If \(U\) is closed and right translation invariant with projection of summed trace \(d\), then
\[
             \dim U[F]\le d|F|\le\dim U|_F .                       \tag{6}
\]
Indeed the compression of the projection to \(F\) has usual trace \(d|F|\), is the identity on \(U[F]\), and is a positive contraction with image in \(U|_F\).

Here are the finite set arguments needed in the untwisted case of the [comparison in C1086](Yin_C_A1086_v1.md#finite-sets-in-an-amenable-quotient).
For \(U=\ker S\), choose a finite \(T\) containing \(e\) and the matrix support.
Extend restrictions by zero.
They solve the equations on \(\bigcap_{t\in T}tF\), since all inputs there come from \(F\), and their output vanishes off \(TF\).
The remaining equations cost at most \(m|TF\setminus\bigcap_{t\in T}tF|=o(|F|)\) in dimension.
Thus \(\dim U[F]/|F|\rightarrow d\).
By (6) applied to their closed invariant span, finitely supported solutions are dense in \(U\).
In particular a scalar \(a\in R\) has \(r(a)<1\) exactly when it has a nonzero right annihilator in \(R\).
The same criterion holds for \(a^*\) because \(r(a)=r(a^*)\).

For every right ideal \(A_0\) as in the statement,
\[
                     \dim A_0[F]/|F|\longrightarrow r .           \tag{7}
\]
For the lower bound choose a row \(X\) of finitely many elements of \(A_0\), with \(T\) now containing its support and \(e\).
On inputs supported in \(F'=\bigcap_{t\in T}t^{-1}F\), the image lies in \(A_0[F]\).
Its dimension is at least \(r(X)|F'|\) by the first inequality of (6) on \(\ker X\).
Since \(|F'|/|F|\rightarrow1\) and the range projections increase to \(\pi_A\) as the finite collection increases, normality of the trace gives the lower bound.
The upper bound follows from (6).

In the finite system of the statement, density of finite solutions gives \(A=\operatorname{cl}_{\ell^2}(C\ker S)\).
This is the range closure of \(C\pi_{\ker S}\).
Its projection also generates the image of \(C\pi_{\ker S}\) on affiliated columns, by inversion on the support in the polar decomposition.
Likewise \(\pi_{\ker S}\) generates the kernel on affiliated columns.
Thus [C1076 (1) and (2)](Yin_C_A1076_v1.md#the-space-seen-through-a-block-of-rows) give the asserted rank and coefficient error, since \(|\tau(g^*Z)|\le\tau(|Z|)\).
For \(P=vI+uS^*S+C^*C\), use the [quadratic measurements of C1074 (2)](Yin_C_A1074_v1.md#representation-and-topology) at this regular law.
The values \(d_P(Z^*Z)=\tau(ZP^{-1}Z^*)\) for \(Z=C+\zeta g^*C\), \(\zeta\in\{1,-1,i,-i\}\), determine \(\tau(g^*CP^{-1}C^*)\) by polarization.
They are admissible since \(Z^*Z\le4C^*C\le4P\) in the order of sums of squares, as seen by using the opposite sign for \(\zeta\).

### From a missing product to equal dimensions on every finite set

Assume \(W\ne R\).
Its algebraic annihilator is
\[
 V=\{f:G\rightarrow\mathbb C:\ \sum_g f(g)a_g b_g=0
                                \ (a\in A_0,\ b\in B_0)\}.
\]
It is nonzero by algebraic separation and invariant under all right translations.
Every evaluation on \(V\) is nonzero as a functional.
For each finite \(F\) we may choose \(f\in V\) nonvanishing throughout \(F\), by avoiding finitely many proper hyperplanes.
No single such choice on all of \(G\) will be needed.

Put \(Y=(\bar B)^\perp\) and let \(Y'\) be the closure of \(Y\cap R\).
Pointwise multiplication by any \(f\in V\) sends \(A_0\) into \(Y\cap R\).
For a choice nonvanishing on \(F\) this gives an injection of \(A_0[F]\) into \(Y'[F]\).
By (6) and (7),
\[
                     r\le \tau(\pi_{Y'})\le 1-s .
\]
This proves algebraic fullness above the threshold.
At equality \(Y'=Y\) by faithfulness, and interchanging the two ideals shows that \(A^\perp\) also has dense finitely supported vectors, after conjugation.

Suppose henceforth \(r+s=1\).
For finite \(F\) the restriction spaces of \(A_0\) and \(A\) coincide by finite dimensionality.
Hence \(f|_F\odot(A|_F)\subseteq Y|_F\) for every \(f\in V\).
We claim
\[
                   \dim A|_F=\dim Y|_F .                           \tag{8}
\]
Otherwise the right side is strictly larger for some nonempty \(F\).
Choose finitely supported lifts in \(Y\) of a basis of \(Y|_F\), and let \(N\) contain \(F,e\) and their supports, with \(N\) finite.
In a Følner set \(E\) pack a maximal disjoint family \(Nt_j\subseteq E\).
The number of translates is at least
\[
              \frac{|\bigcap_{n\in N}n^{-1}E|}{|N^{-1}N|},
\]
since every possible center belongs to \(N^{-1}Nt_j\) for some \(j\).

Choose one \(f\in V\) nonvanishing on \(E\).
Restrict \(Y[E]\) to the sets \(Ft_j\) and take the quotients by \(f|_{Ft_j}\odot(A|_{Ft_j})\) in \(Y|_{Ft_j}\).
The resulting map onto the direct sum of these quotients is surjective by the disjoint translated lifts.
Each quotient has dimension at least one, and the kernel contains \(f\odot A_0[E]\), of dimension \(\dim A_0[E]\).
This contradicts \(\dim Y[E]\le r|E|\) and (7).
This proves (8) and the equality \(f|_F\odot(A|_F)=Y|_F\) for every \(f\in V\) nonvanishing there.

### The only possible weights

Declare two elements equivalent if their evaluations on \(V\) are proportional.
This relation is invariant under right translation, so its classes are the right cosets of the subgroup \(H\) of elements equivalent to \(e\).
Write \(f(h)=\chi(h)f(e)\) for \(h\in H\), \(f\in V\).
Translating shows that \(f(ht)=\chi(h)f(t)\) for all \(t\), and hence \(\chi\) is multiplicative.

We show that projection onto any one class preserves \(A\).
On a finite \(F\) choose a denominator \(f\in V\) nonvanishing there.
For every \(k\in V\) the diagonal matrix of \(k/f\) on \(F\) preserves \(A|_F\) by (8) and the equality following it.
Choose \(k\) so all inequivalent sites have distinct ratios, again by avoiding finitely many proper hyperplanes.
Interpolation in this diagonal matrix gives the indicator of each class restricted to \(F\).
Consequently for \(a\in A\) the restriction of \(\mathbf1_{Ht}a\) to every finite \(F\) belongs to \(A|_F\).
Testing against all finitely supported vectors of \(A^\perp\) now gives \(\mathbf1_{Ht}a\in A\).
As the indicator is selfadjoint it commutes with \(\pi_A\).
Applying this to \(\delta_e\) shows \(H_A\subseteq H\).

Conversely, \(\pi_A(g,t)=(\pi_A\delta_e)(gt^{-1})\) vanishes across distinct right cosets of \(H_A\).
Their indicators thus preserve \(A\).
They preserve \(V\) as well, since for fixed \(f\in V,\ b\in B_0\) the defining pairing in \(a\) is continuous on \(A\) by finite support of \(b\).
Restricting a function nonzero at \(e\) to \(H_A\) therefore gives \(H\subseteq H_A\).
The symmetric argument gives \(H_B=H\).
By selecting single cosets in \(V\) we obtain all functions supported on one \(Ht\) with values \(\chi(h)c_t\) there.
Arbitrary choices of the constants on all cosets still lie in \(V\), because the defining equations have finite support.
Taking the algebraic annihilator again proves \(W=I(H,\chi)\), with uniqueness from the ratios of evaluations.

### From finite identities to lower bounds

For \(a,b\in R\) put \(w_t(g)=a_g b_{gt}\) for \(g,t\in G\).
Only finitely many \(w_t\) are nonzero and
\[
  (aR)\odot(bR)=\sum_t w_t R,\qquad
  D_0^*(aa^*\otimes bb^*)D_0
          =(aa^*)\odot(bb^*)=\sum_t w_t w_t^* .                    \tag{9}
\]
Indeed \((ap)\odot(bq)=w_{pq^{-1}}p\) for \(p,q\in G\).
At \(g\) the last sum has coefficient
\(\sum_{u,t} a_{gu}\overline{a_u}b_{gut}\overline{b_{ut}}\), giving the formula.
If \(a\in A_0,\ b\in B_0\), then \(aa^*\le\|a\|^2\pi_A\) and \(bb^*\le\|b\|^2\pi_B\) with operator norms.
Thus the sum in (9) is bounded above by \(\|a\|^2\|b\|^2 K_{A,B}\).
For every \(z\in W\) we obtain \(zz^*\le C_z K_{A,B}\) for some finite \(C_z\), by writing \(z\) as a finite sum of products and using the row Cauchy inequality.
If \(W=R\) take \(z=1\).
If \(W=I(H,\chi)\) and \(|\chi(h)|\ne1\) for some \(h\), use \(z=h-\chi(h)\), invertible as an operator.
For \(r+s>1\) the stronger stated bound follows by compressing
\(\pi_A\otimes\pi_B\ge\pi_A\otimes I+I\otimes\pi_B-I\).

Suppose now \(W=I(H,\chi)\) with \(\chi\) unitary, \(H_A\subseteq H\).
Choose one representative \(t\) of each right coset, including \(e\) for \(H\), and multiply coordinates by \(\gamma(ht)=\chi(h)\) using the unitary \(M_\gamma\).
By (1) and density, \(M_\gamma A\perp\bar B\).
Thus the absolutely summable coefficients \(k_g\) of \(K_{A,B}\) are supported in \(H\) and satisfy
\[
      \sum_{h\in H}\chi(h)k_h=0
\]
by testing \(M_\gamma\pi_A\delta_e\) against \(\overline{\pi_B\delta_e}\).
Any such convolution has zero in its spectrum.
Indeed normalized vectors \(|F|^{-1/2}\bar\chi\mathbf1_F\) for Følner sets in the amenable subgroup \(H\) are approximate eigenvectors for each \(h\in H\) with eigenvalue \(\chi(h)\), and absolute summability controls the tail.
If \(r+s=1\), the projection \(M_\gamma\pi_A M_\gamma^*\) still belongs to \(\mathcal N(G)\), since on every nonzero entry the multiplying factor is \(\chi(gt^{-1})\) for row \(g\) and column \(t\).
Its trace is \(r\), so it equals \(I-\overline{\pi_B}\).
Taking the pointwise product of the original columns gives (2), and \(\sum_h|p_h|^2=r\) supplies the sum of the weights.

### The least support argument

Let \(x,S,H\) now be as in the least support assumption.
The right annihilator of \(x\) contains a nonzero element of \(\mathbb C[H]\) by taking a nonzero right coset component of \(z\) and translating it back.
If \(H\) admitted a nonzero homomorphism to \(\mathbb Z\), the highest parts of \(x\) and this annihilator in the induced grading would have zero product.
The highest part of \(x\) has strictly smaller support, since \(e\in S\) and \(S\) generates \(H\).
This contradiction and finite generation give finiteness of the abelianization.
In particular all characters of \(H\) are unitary.
The decomposition by right \(H\)-cosets gives \(H_A\subseteq H\).
The indicator of \(H_A\) preserves \(A\) by the matrix entry argument above.
Hence the component of \(x\) on \(H_A\) is nonzero and has rank at most \(r<1\), since all its right translates are in \(A\).
By (6) and the finite solution argument it has a nonzero right annihilator, so least support forces \(S\subseteq H_A\).

Take \(B_0=\bar y R\) with \(y\ne0\) and suppose \(W\ne R\).
Use the same algebraic annihilator \(V\) as before, now without a dimension hypothesis.
For each \(f\in V\) put \(a=f\odot x\).
Pairing with the conjugates of all right translates of \(y\) says \(a^*y=0\).
If the restrictions \(V|_S\) had dimension greater than one, a nonzero restriction could vanish at \(e\).
The resulting \(a\ne0\) would satisfy \(r(a)=r(a^*)<1\), contradicting least support.
Therefore \(V|_S\) has dimension one, and all its evaluations are nonzero functionals by translation invariance.
In particular evaluations at the generators are proportional to evaluation at \(e\).
Their ratios give \(f(ht)=\chi(h)f(t)\) on all of \(H\) as before.
Indicators of right \(H\)-cosets preserve \(V\), because \(xR\) is spanned by translates supported on single cosets.
This proves \(W=I(H,\chi)\) and \((x^\chi)^*y=0\).

Conversely, if \((x^\chi)^*y=0\), then \(x^\chi\) and all its right translates are orthogonal to \(yR\).
On \(xt\) multiplication by any weight \(f(ht)=\chi(h)f(t)\) gives \(f(t)x^\chi t\).
Hence all such weights annihilate \(W\), proving properness and uniqueness as asserted.
The spectral alternatives for \(K_{A,B}\) follow from the preceding proof.
For \(L_{x,y}\) use (9) with \(a=x,\ b=\bar y\).
Two finite rows generating the same right ideal factor through one another by matrices over \(R\).
Their products with their adjoints are consequently comparable by the squared operator norms of these matrices.
Compare the row \((w_t)\) with the row \(1\) if \(W=R\), and otherwise with \((h-\chi(h))_{h\in S}\).
The latter generates (1) by expanding products and inverses in the generators.
This proves (3), including zero in the spectrum by the same approximate eigenvectors.

When \(y=x\), conjugation preserves \(W\), so uniqueness gives \(\chi=\bar\chi\) in the proper case.
The trivial character is impossible since \(x^*x\ne0\).
The sign twist on \(\mathcal N(H)\) is trace preserving by conjugation by the diagonal character.
The range closures of \(x\) and \(x^\chi\) are orthogonal, whence \(2r\le1\).
Both \(x_\pm\) are nonzero with smaller support, so each has rank one, at most \(2r\).
Thus the two range closures are complementary.
The selfadjoint unitary \(2\pi_A-I\) acts by opposite signs on them, so carries \(x_+\) to \(x_-\).
Inverting \(x_+\) on its full support gives (4), and the twist negates this unitary.

### Small ranks and triple products

For any \(x'\in R\) supported in \(S\) with \(x'_e=1\) and \(x'\ne x\), the difference \(x-x'\) has rank one by least support.
Thus \(r+r(x')\ge1\).
In particular when \(r<1/2\), every character twist fixes \(x\), and the characters of the finite abelianization separate its elements, forcing \(H\) perfect.
Also every field automorphism of \(\mathbb C\) preserves \(r(x)\), since the normalized dimensions of the finitely supported kernels on Følner sets converge to \(1-r(x)\) and these are ordinary finite matrix nullities before normalization.
Thus every coefficient of \(x\) is fixed by all such automorphisms and is rational.
Indeed a nonrational algebraic number can be moved to another conjugate by an automorphism of \(\overline{\mathbb Q}\), extended by fixing a transcendence basis.
A transcendental number can itself be included in a transcendence basis and translated by one.
In each case the resulting automorphism of the field generated by that basis over \(\overline{\mathbb Q}\) extends to the algebraic closure.

Finally take \(0\ne b\in B_0\) in (5), and put \(T=\operatorname{supp}b\).
For some \(t\), the intersection \(S\cap Tt\) is nonempty and proper in \(S\).
Otherwise taking \(t=u^{-1}\) for each \(u\in T\) gives \(ST\subseteq T\), impossible since \(S\) contains an element of infinite order.
The element \(x\odot(bt)\) therefore has rank one by least support.
The first two factors in (5) together have dense span in \(\ell^2(G)\), and \(C_0\) has positive dimension after closure.
The strict inequality case proves (5).

## Scope for the zero-divisor question

The test excludes any least support example where \(L_{x,x}\) has spectral infimum zero but the half-rank sign decomposition fails.
It also determines the right ideal \(W\) and the comparison (3) for every nonzero \(y\in R\) in the kernel of \(x^*\), without a bound on the number of occurrences of any product in the support table.
A lower bound for \(L_{x,x}\) gives no lower bound for \(xx^*\) by the argument here.
The invertible compression case and the odd affiliated unitary in (4) both remain possible in this argument.

## Current assessment

[Selected decision](#decision-reviewed-exact-products)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-21T13:34 |
| status | open |
| reason | The equality of finite restrictions, the character alternative and the consequences of least support await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact algebraic product ideals, spectral bounds, finite solution spaces and zero divisors of least support in the amenable case. |
| argument | [Argument](#argument) | Finite approximation, restrictions, weight classes, positive convolutions, least support and triple products. |
| statement | [Limits](#scope-for-the-zero-divisor-question) | Surviving possibilities for a scalar obstruction. |
| dependency | [C1074](Yin_C_A1074_v1.md#decision-reviewed-affiliated-laws) | Polarization of measurements at a fixed positive denominator. |
| dependency | [C1076](Yin_C_A1076_v1.md#decision-reviewed-two-errors) | Solution projection, rank and uniform coefficient error. |
| support | [C1078](Yin_C_A1078_v1.md#decision-reviewed-intrinsic-spectrum) | Interpretation in the quadratic spectrum. |
| support | [C935](Yin_C_A0935_v1.md#decision-reviewed-regular-kneser) | Closed product comparison preceding the algebraic question. |
| support | [C1086](Yin_C_A1086_v1.md#decision-reviewed-rectangular-lifts) | Related finite support comparison, proved here in the needed setting. |

### Decision reviewed-exact-products

| Field | Value |
| --- | --- |
| date | 2026-12-21T13:53 |
| status | proved |
| reason | Equality on all finite restrictions recovers the cosets and the character. Least support gives the same rigidity below the dimension threshold, but neither spectral alternative for the self-product has been excluded. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact algebraic product ideals, spectral bounds, finite solution spaces and zero divisors of least support in the amenable case. |
| argument | [Argument](#argument) | Finite approximation, restrictions, weight classes, positive convolutions, least support and triple products. |
| argument | [Limits](#scope-for-the-zero-divisor-question) | Surviving possibilities for a scalar obstruction. |
| dependency | [C1074](Yin_C_A1074_v1.md#decision-reviewed-affiliated-laws) | Polarization of measurements at a fixed positive denominator. |
| dependency | [C1076](Yin_C_A1076_v1.md#decision-reviewed-two-errors) | Solution projection, rank and uniform coefficient error. |
| support | [C1078](Yin_C_A1078_v1.md#decision-reviewed-intrinsic-spectrum) | Interpretation in the quadratic spectrum. |
| support | [C935](Yin_C_A0935_v1.md#decision-reviewed-regular-kneser) | Closed product comparison preceding the algebraic question. |
| support | [C1086](Yin_C_A1086_v1.md#decision-reviewed-rectangular-lifts) | Related finite support comparison, proved here in the needed setting. |
| support | [Ele03](../audits/literature/Ele03/Yin_U001.md#ele03-u001) | Elek’s finite solution criterion in the finitely generated scalar case, proved here by a boundary estimate in the stated generality. |
| review | [R1049](../audits/reviews/Yin_R_A1049_v1.md#finding) | Independent inspection of both dimension regimes, the argument and its limits, every input and the comparison with Elek. |
