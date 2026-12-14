---
author: Yin
---

# Character tests for the kernel of rational evaluation at a prime

A delegated researcher for Yin developed this argument on 14 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract), [S25](../strategies/Yin_S_A0025.md#comparing-the-two-evaluations) and [S32](../strategies/Yin_S_A0032.md#finite-presentations-and-the-remaining-product-question).
The main agent suggested testing the remaining torsion in [C591 v2](Yin_C_A0591_v2.md#residues-and-the-evaluation-map) by centralizers and characters.
We use a character on one coordinate of a direct power and the trivial character on the others.
This permits division in the first component and interpolation using the others, without a determinant bound on a quotient.

## Statement

Let \(G\) be a discrete group, \(p\) a prime and \(S\) the intersection of kernels of homomorphisms from \(G\) to sofic groups.
Use the [notation of C591 v2](Yin_C_A0591_v2.md#a-bound-for-one-group), including \(D(G)\) for nonnegativity of the omitted-zero logarithmic determinant on integral square group-ring matrices, with the regular trace summed on the diagonal.
Assume
\[
                        D(G^m)\quad(m\ge1).
\]
Use the [evaluation of C587](Yin_C_A0587_v1.md#two-evaluations-of-an-inverse)
\[
 \theta_G:R_p(G)\longrightarrow U_G,\qquad
 R_p(G)\subseteq\mathcal B_p(G)=\varprojlim_a(\mathbb Z/p^a\mathbb Z)G.
\]
It sends \(BA^{-1}C\) in the completion to the same expression in the affiliated algebra, for integral rows, square pivots and columns with \(A\) invertible modulo \(p\).

Assume that **every normal subgroup of \(G\) contained in \(S\) which is torsion and locally \(p\)-indicable consists of elements with finite conjugacy class in \(G\)**.
Here every nontrivial finitely generated subgroup of a locally \(p\)-indicable group maps onto a cyclic group of order \(p\).
Put
\[
 N=\{g\in S:g\text{ has finite conjugacy class in }G
                       \text{ and }p\text{-power order}\},
 \qquad
 M=\bigcap_{\alpha:N\to A,\ A\text{ finite}}\ker\alpha .
\]
Then \(N\) is an abelian normal subgroup and \(M\) is its finite residual.
Write \(C_{p^\infty}\) for the group of all complex roots of unity of \(p\)-power order.

**If \(M\) is locally cyclic, \(\theta_G\) is injective.**
This applies when \(N\) is residually finite, in particular when every normal torsion locally \(p\)-indicable subgroup of \(G\) contained in \(S\) is finite.
In fact it suffices that \(N\) contain no subgroup isomorphic to \(C_{p^\infty}\times C_{p^\infty}\).
For these injectivity conclusions the [bordered test of C582 (3)](Yin_C_A0582_v1.md#the-two-conditions-used-for-modular-reduction) holds at \(p\), and [C582 (5)](Yin_C_A0582_v1.md#the-two-conditions-used-for-modular-reduction) holds for a modulus when the hypotheses hold at every prime divisor.

More generally, without assuming local cyclicity of \(M\), let \(x=\sum_g x_g g\in\ker\theta_G\).
For every \(t\in G\) the coefficients on \(tN\) satisfy the following identity for every indicated group homomorphism \(\rho\),
\[
  \sum_{\substack{n\in N\\\rho(n)=v}} x_{tn}=0
  \qquad
  \big(\rho:N\longrightarrow A\times C_{p^\infty},\
   A\text{ a finite abelian }p\text{-group},\
   v\in A\times C_{p^\infty}\big).                                    \tag{1}
\]
The sums converge in \(\mathbb Z_p\) since at each precision the support is finite.
On each coset \(tM\) the corresponding assertion holds for every homomorphism \(M\to C_{p^\infty}\).
Each \(M\)-coset meeting the support of \(x\bmod p\) contains at least \(p+2\) terms of that support.
Both coset assertions hold also with \(M\) replaced by the largest divisible subgroup \(U\) of \(N\).

We also prove a single-group test in (2) below.
The argument leaves open general injectivity for normal torsion with infinite conjugacy classes, and the sufficiency of (1) for injectivity when \(N\) contains two independent Prüfer groups.
It does not establish a lower bound for arbitrary groups in A0006.

## Argument

### A comparison modulo a finite normal subgroup

Let \(L\) satisfy \(D(L)\) and let \(F\) be a finite abelian normal \(p\)-subgroup.
Write \(q_F:R_p(L)\to\mathbb F_p[L/F]\) for reduction modulo \(p\) followed by the quotient map.
For an integral square matrix \(H\) assume it is a weak isomorphism with \(\mathcal P_L(H)=0\) and commutes with the scalar matrices \(z I\) for \(z\in F\).
We claim
\[
  X\in M_k(R_p(L)),\quad q_F(X)=q_F(H)
            \quad\Longrightarrow\quad\theta_L(X)\text{ is invertible in }M_k(U_L).
                                                                         \tag{2}
\]
In this formula \(k\) is the common size and \(F\) may be trivial.

First take integral \(X=T\).
Each entry of \(H-T\) is a sum of integral multiples of \(p\) and terms \((1-z)u\) with \(z\in F\), \(u\in\mathbb ZL\), by collecting in cosets.
Set \(K=H^{-1}(H-T)\).
Take \(d=1+\sum_{z\in F}(\operatorname{ord}(z)-1)\).
Then
\[
                            K^d=p V
\]
where \(V\) is a finite sum of products of integral matrices and \(H^{-1}\).
Indeed expand the \(d\) factors and consider a term with no explicit \(p\).
Split the integral matrices into single group labels with integer matrix coefficients.
Move all \(d\) scalar differences to the left.
They commute with \(H^{-1}\) and the coefficient matrices, and passing a group label conjugates the differences within \(F\).
In \(\mathbb F_p F\) they commute and \((1-z)^{\operatorname{ord}(z)}=0\).
The choice of \(d\) makes their product divisible by \(p\) in \(\mathbb Z F\), as required.

Write \(V=BA^{-1}C\) with integral rectangular \(B,C\) and integral square weak isomorphism \(A\) of logarithmic determinant zero.
Use \(H\) for an inverse factor and identity pivots for integral factors.
Sums and products use the block diagonal and block triangular formulas of [C587](Yin_C_A0587_v1.md#rational-operations-and-powers-of-a-prime).
For the triangular pivots the inverses of the diagonal blocks have integrable positive logarithm because those blocks have logarithmic determinant zero.
Thus [HS07](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) gives multiplicativity under triangular elimination, with the sum trace by rescaling.
The shear has determinant one since it is conjugate to its inverse by a sign change.
These operations preserve the required pivot properties.

If \(e\ne0\) projects onto \(\ker T\), then \(Ke=e\) and \(Ve=p^{-1}e\).
Consequently
\[
                  (A-pCB)A^{-1}Ce=C(I-pV)e=0,\qquad A^{-1}Ce\ne0,
\]
where the nonvanishing follows by multiplying on the left by \(B\).
This contradicts [C591 v2 (2)](Yin_C_A0591_v2.md#a-bound-for-one-group) applied to \(A-pCB\) with lift \(A\).
Injectivity of the square matrix \(T\) gives the affiliated inverse.

For general \(X\) use the [normalized bordered matrix in C591 v2](Yin_C_A0591_v2.md#residues-of-analytic-zeroes).
Write \(X=BA^{-1}C\) with \(A\equiv I\bmod p\) by using separate pivots for the entries.
The integral matrix
\[
 \begin{pmatrix}I&0\\ B&I\end{pmatrix}
 \begin{pmatrix}A&C\\-B&0\end{pmatrix}
 \begin{pmatrix}I&-C\\0&I\end{pmatrix}
\]
has image \(\operatorname{diag}(I,q_F(H))\) under \(q_F\), since \(q_F(BC)=q_F(X)\).
Apply the integral case to the lift \(\operatorname{diag}(I,H)\).
Eliminating \(A\) over \(U_L\) proves (2).

For a central projection \(e\) of the group von Neumann algebra put
\[
             I_{F,e}=q_F\{y\in R_p(L): e\theta_L(y)=0\}.
\]
It is a two-sided ideal since \(\theta_L\) is a homomorphism and \(q_F\) is surjective.
If \(q_F(T-H)\) has entries in \(I_{F,e}\) for integral \(T\), subtract a matrix of the indicated lifts from \(T\).
The resulting \(X\) satisfies (2) and \(e\theta_L(X)=eT\).
In particular \(T\) cannot kill a nonzero affiliated column supported on \(e\).

### Finite character values and division

For \(j\ge1\) set
\[
 O_j=\mathbb Z_p[T]\bigg/\bigg(\sum_{i=0}^{p-1}T^{i p^{j-1}}\bigg),
               \qquad \varpi_j=1-T ,
 \qquad O_0=\mathbb Z_p,\quad\varpi_0=p.
\]
Use the compatible generators \(\exp(2\pi\mathrm i/p^j)\) for the cyclic groups \(C_{p^j}\) in \(C_{p^\infty}\), represented by \(T\) in \(O_j\), and \(1\) for the trivial group.
These units satisfy the group relations by the displayed polynomial.
The transition \(O_j\to O_{j+1}\) sends \(T\) to the \(p\)-th power of the next generator.
For \(j\ge1\) the next ring is obtained by adjoining \(U\) with \(U^p=T\), by substitution into the relation.
For \(j=0\) use the usual scalar inclusion.
All these maps are inclusions also modulo each \(p^a\), by the monic free bases.

For \(j\ge1\), \(O_j/(\varpi_j)=\mathbb F_p\) by setting \(T=1\).
In particular \(p\in\varpi_j O_j\), with an integer polynomial multiplier by subtracting the defining polynomial from its value at one.
Multiplication by \(\varpi_j\) is injective since multiplication by \(p\) is injective on the finite free \(\mathbb Z_p\)-module \(O_j\).
Also \(\varpi_j^{(p-1)p^{j-1}}\in p O_j\) by the defining polynomial modulo \(p\).
These facts give separation for the powers of \(\varpi_j\), also immediate for \(j=0\).

Let \(F_0\) be a finite central \(p\)-subgroup of a group \(H_0\) satisfying \(D(H_0)\), and let \(\chi:F_0\to C_{p^j}\) have image of order \(p^j\).
Use the central projection
\[
             e_\chi=|F_0|^{-1}\sum_{z\in F_0}\chi(z)^{-1}z
                      \in\mathbb C H_0,
\]
where the character values in this formula are complex.
It is nonzero and \(z e_\chi=\chi(z)e_\chi\).
For \(y\in R_p(H_0)\), take one representative \(s\) of each \(F_0\)-coset and form the coefficients
\[
           y_\chi(s)=\sum_{z\in F_0} y_{sz}\chi(z)\in O_j.               \tag{3}
\]
Changing representatives multiplies a coefficient by a unit.
Their reductions modulo \(\varpi_j\) are the coefficients of \(q_{F_0}(y)\).

Suppose \(e_\chi\theta_{H_0}(y)=0\) and all coefficients (3) are divisible by \(\varpi_j\).
We can divide those coefficients by \(\varpi_j\) while retaining the same analytic vanishing on \(e_\chi\).
Choose \(\delta\in\mathbb Z F_0\) representing \(\varpi_j\), using \(1-z\) for a preimage \(z\) of the chosen generator when \(j\ge1\), and \(p\) otherwise.
Its complex value at \(\chi\) is nonzero.
Write \(y=B(I-pZ)^{-1}C\) by [C587](Yin_C_A0587_v1.md#rational-operations-and-powers-of-a-prime), so
\[
                 y=BC+p B(I-pZ)^{-1}ZC .
\]
Since \(q_{F_0}(BC)=0\), there are integral \(D\) over \(H_0\) and \(b_0\) over \(F_0\) such that \(BC\) agrees with \(\delta D\) and \(p\) with \(\delta b_0\) both in (3) and on the complex projection.
Indeed, collect each coset of \(BC\) as an integer polynomial in the character generator.
Its value at one is divisible by \(p\).
Subtract that constant and use the integer polynomial multiplier for \(p\) above, which also holds at the complex root.
All polynomial multipliers lift through the chosen preimage in \(F_0\).
For \(j=0\) simply divide the collected integers by \(p\).
Thus the required element is
\[
                       D+b_0 B(I-pZ)^{-1}ZC .
\]
Here multiplying by an element of \(\mathbb Z F_0\) in (3) multiplies each coefficient by its character value, by centrality.
The same identity holds for the analytic evaluation on \(e_\chi\), proving the assertion.

If at least one coefficient in (3) is nonzero modulo \(p^a\), iterate until \(q_{F_0}\) is nonzero.
Separation ensures termination.
Every coset present in this final reduction had a coefficient nonzero modulo \(p^a\) originally.
To see this, write \(d_j=(p-1)p^{j-1}\) for \(j\ge1\) and \(d_0=1\) for the trivial character in this count.
For \(j\ge1\) substituting \(1-X\) in the defining polynomial gives \((-X)^{d_j}+p(1+XW(X))\) with \(W\) integral by reduction modulo \(p\).
Thus \(\varpi_j^{d_j}\) equals \(p\) times a unit, since \(1+\varpi_j W(\varpi_j)\) inverts by a geometric series in the complete finite free module.
The identity of ideals \(p^a O_j=\varpi_j^{a d_j}O_j\) also holds when \(j=0\).
The division stops after strictly fewer than \(a d_j\) steps.

### Testing one character at a time

The conjugation action on the finite conjugacy class of any element has finite image.
Hence \(S\) centralizes every element with finite conjugacy class.
In particular the elements of \(N\) commute with each other.
Products and inverses still have finite conjugacy class and \(p\)-power order, so \(N\) is a normal abelian \(p\)-subgroup.
Every finite subset of \(N\) lies in a finite \(G\)-normal subgroup of \(N\), by generating from the finite union of its conjugacy classes.
By the hypothesis of the statement, every normal torsion locally \(p\)-indicable subgroup of \(G\) in \(S\) lies in \(N\), since all its elements have \(p\)-power order.
In the special case when all these subgroups are finite, \(N\) itself is finite.
Indeed a nontrivial finitely generated subgroup of \(N\) is a finite abelian \(p\)-group, which has a quotient of order \(p\) by choosing a maximal proper subgroup.
This argument uses no closure of local \(p\)-indicability under taking quotients.

Take \(x\in\ker\theta_G\), \(t\in G\), a character \(\xi:N\to C_{p^\infty}\) and \(a\ge1\).
We claim
\[
             \sum_{n\in N} x_{tn}\xi(n)=0\pmod {p^a}.                   \tag{4}
\]
This is a finite sum at the indicated precision, evaluated in \(O_j/p^a O_j\) for any \(j\) large enough for the contributing values.
The inclusions above ensure independence of \(j\).
Translate \(x\) on the left by \(t^{-1}\), so it suffices to prove (4) for \(t=1\).

Suppose (4) fails.
Let \(B_a\) be the finite support of \(x\bmod p^a\).
Choose a finite \(G\)-normal subgroup \(F_0\le N\) containing all elements of
\[
                   N\cap (B_a\cup\{1\})^{-1}(B_a\cup\{1\}).
\]
Its centralizer \(H_0=C_G(F_0)\) has finite index in \(G\) and contains \(S\).
Restrict the coefficients of \(x\) to \(H_0\).
The result \(y\) belongs to \(R_p(H_0)\) and has zero analytic evaluation.
Indeed use the [finite-index matrix representation of C582](Yin_C_A0582_v1.md#operations-and-finite-index-subgroups) on the row, pivot and column, taking the identity coset entry of the resulting expression.
The representation commutes with reduction at every precision, preserves invertibility modulo \(p\) and preserves affiliated inversion.

Use \(\chi=\xi|_{F_0}\) with \(p^j=|\chi(F_0)|\).
The coefficient (3) at the identity coset is nonzero modulo \(p^a\) by the choice of \(F_0\) and the failure of (4).
Apply the division argument to obtain \(w\in R_p(H_0)\) with
\[
      e_\chi\theta_{H_0}(w)=0,\qquad
      q_{F_0}(w)=\sum_{s\in B} c_s(sF_0)\ne0 .
\]
Each representative in \(B\) can be taken from \(B_a\cap H_0\).
They are pairwise distinct modulo \(N\), since every difference in \(N\) between two such representatives lies in \(F_0\).
Translate on the left in \(H_0\) to arrange \(1\in B\), retaining pairwise distinctness modulo \(N\) and analytic vanishing by centrality of \(e_\chi\).
Write \(B\cap S=\{1,g_1,\ldots,g_r\}\), allowing \(r=0\).

Choose a surjection \(\pi:G\to Q\) onto a sofic group killing \(S\) and separating each element of \(B\setminus S\) from the identity.
Use a finite product of separating maps as in [C591 v2](Yin_C_A0591_v2.md#intersecting-with-the-sofic-radical).
There is a sofic group \(J\) containing \(Q\) and a nonzero projection \(P\in\mathbb Q J\) with denominators prime to \(p\) such that
\[
                   P\pi(s)P=0\quad(s\in B\setminus S).
\]
Indeed use the same finite cyclic wreath product as there, of lamp order prime to \(p\), averaging the lamp at the identity and taking the product with the complementary averages at the distinct sites \(\pi(s)\ne1\).
The coordinate factors commute and are nonzero, and conjugation by \(\pi(s)\) moves the first average to the corresponding complementary site.

Use
\[
 L=H_0\times G^r\times J,\quad
 F=F_0^{\,r+1}\times\{1\},\quad
 e=e_\chi^{(0)}\prod_{i=1}^r e_{\rm triv}^{(i)},
\]
where \(e_{\rm triv}\) averages \(F_0\), and superscripts designate coordinates starting at zero.
This \(e\) is a nonzero central projection by normality of \(F_0\) in \(G\) and centrality in \(H_0\).
We have \(D(L)\) by the hypothesis on direct powers, subgroup restriction and the [sofic product argument of C559](Yin_C_A0559_v1.md#polynomial-tests-for-the-two-assertions).

For each \(U\subseteq\{1,\ldots,r\}\) embed \(H_0\) by
\[
              h\longmapsto h^{(0)}\prod_{i\in U}h^{(i)}\,\pi(h).
\]
Write \(\iota_U\) for this map also on expressions and affiliated operators, using [subgroup inclusion](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients).
Since \(F_0\le S\), multiplication by \(e\) sends \(\iota_U(z)\) to \(\chi(z)e\) for \(z\in F_0\).
Thus \(e\iota_U(e_\chi)=e\) and \(e\theta_L(\iota_U(w))=0\).
In \(\mathbb F_p[L/F]\) denote group elements by their images and write \(\bar P\) for the reduction of \(P\).
Multiplying the reduction of \(\iota_U(w)\) on both sides by \(\bar P\) gives
\[
            \bar P\sum_{s\in B\cap S}c_s\,s^{(0)}
                               \prod_{i\in U}s^{(i)}\in I_{F,e}.
\]
Multiply on the right by \(\prod_{i\notin U}(-g_i^{(i)})\) and sum over all \(U\).
A term with \(s=g_i\) vanishes by its \(i\)-th factor, and \(c_1\) is nonzero.
Consequently
\[
                     \bar P\prod_{i=1}^r(1-g_i^{(i)})\in I_{F,e}.         \tag{5}
\]

### Excluding the product on the character component

For each \(i\) let \(K_i\) be the normal closure of \(g_i\) in \(G\).
It is contained in \(S\) and contains \(g_i\notin N\), so it cannot be torsion locally \(p\)-indicable.
Use [the product calculation of C591 v2](Yin_C_A0591_v2.md#products-of-differences-in-separate-coordinates), with two changes that we verify here.
The weak isomorphism must commute with \(F\), and the column in the kernel must survive multiplication by \(e\).

In (5) each difference may independently be replaced by \(1-v_i^{(i)}\) for any \(v_i\in K_i\).
This follows by expanding differences of products, inverses and conjugates as two-sided multiples in their own coordinates before passing to the quotient.
Whenever possible choose \(v_i\) of infinite order, and put \(h=\prod_i(1-v_i^{(i)})\) over these coordinates only.
It is a weak isomorphism of logarithmic determinant zero by [the circle integral and multiplicativity used in C591 v2](Yin_C_A0591_v2.md#residues-of-analytic-zeroes).
It commutes with \(F\) since \(S\) centralizes \(F_0\).

In every remaining coordinate choose a nontrivial finitely generated \(B_i\le K_i\) with no quotient of order \(p\).
It cannot be contained in \(F_0\), a finite abelian \(p\)-group.
Use a finite generating set including a generator outside \(F_0\), and let \(y_i\) be the column of its differences \(1-b\).
By [C591 v2 (9)](Yin_C_A0591_v2.md#products-of-differences-in-separate-coordinates) there is an integral matrix \(V_i\) over \(B_i\) with \(V_i y_i=y_i\) whose entries reduce modulo \(p\) into the augmentation ideal.
Indeed that calculation uses precisely the absence of a quotient of order \(p\) for this finitely generated group.
Take the tensor products \(V,y\) of the matrices and columns across these coordinates.
Then \(Vy=y\), and \(ey\ne0\) since for a generator outside \(F_0\) the two cosets in \(e_{\rm triv}(1-b)\) are disjoint.
The different factors occur on independent coordinates.
Empty products throughout are one.

Choose \(c\equiv1\bmod p\) clearing the denominators of \(P\) and put \(P_0=cP\).
The integral matrix
\[
                         T=h(c I-P_0 V)
\]
kills the nonzero column \(eP_0 y\), since \(P_0^2=cP_0\), \(e\) is central and \(P_0\) uses only the auxiliary coordinate.
But \(q_F(T-hI)\) has entries in \(I_{F,e}\) by (5) and the independent replacements, since each reduced entry of \(V_i\) is a sum of scalar multiples of differences in \(B_i\).
Apply (2) in its central projection form with lift \(hI\) to get a contradiction.
This includes \(r=0\), when \(h=V=y=1\).
Thus (4) holds.

### From character values to coefficient sums

We use extension of characters to \(C_{p^\infty}\) by [Hungerford, IV.3.9](../audits/literature/Hun74/Yin_U003.md#proof-audit).
This group is divisible, since taking \(p\)-th roots is possible and powers prime to \(p\) act bijectively.
In particular its characters on a finite abelian \(p\)-group \(A\) separate elements, by extending a faithful character of each cyclic subgroup.
The character group \(\widehat A\) is a finite \(p\)-group since all the values have order dividing \(|A|\).
The sum of its characters at any nonidentity element is zero in \(O_j\) for \(j\) sufficiently large.
Indeed evaluation there has a nontrivial cyclic image and equal fibre sizes, and the sum of all roots in such a cyclic subgroup is zero by grouping into cosets of the subgroup of order \(p\) and using the defining polynomial.
At the identity the sum is \(|\widehat A|\).

Fix \(t,\rho\) as in (1), and write \(\rho(n)=(\alpha(n),\beta(n))\).
For \(u\in A\) form the family
\[
           b(v)=\sum_{\alpha(n)=u,\ \beta(n)=v}x_{tn},
                     \qquad v\in C_{p^\infty}.
\]
It has finite support at each precision.
For \(l\ge0\), define \(b_l(v)=\sum_{w^{p^l}=v} b(w)\).
For every \(a\ge1\),
\[
                         \sum_v b_l(v)v=0\bmod p^a                      \tag{6}
\]
in the same finite-precision sense as (4).
Indeed put \(p^d=|\widehat A|\).
Use (4) at precision \(a+d\) with all characters
\(\xi(n)=\eta(\alpha(n))\beta(n)^{p^l}\) for \(\eta\in\widehat A\).
Choose one \(j\) for the finitely many contributing values and all of \(\widehat A\), expanding \(j\) as needed before computing.
Multiply by \(\eta(u)^{-1}\) and sum over \(\eta\).
The orthogonality just proved leaves \(p^d\sum_v b_l(v)v\) modulo \(p^{a+d}\).
Cancel \(p^d\) using freeness of \(O_j\) to obtain (6).

Take \(j\ge1\) such that \(C_{p^j}\) contains the support of \(b_l\bmod p^a\).
In (6) use the polynomial of degree less than \(p^j\) whose coefficients in increasing order are those of \(b_l\) at the successive powers of the chosen generator, starting with the identity.
Its vanishing in \(O_j/p^a O_j\) makes it a multiple of \(\sum_{i=0}^{p-1}T^{i p^{j-1}}\) modulo \(p^a\), with multiplier of degree less than \(p^{j-1}\) by monic division.
Consequently \(b_l\bmod p^a\) is constant on every coset of \(C_p\), including those outside \(C_{p^j}\) where it is zero.
This holds for all \(a\), so \(b_l\) itself is constant on each such coset.

It follows inductively that \(b\) is constant on every coset of \(C_{p^l}\) for all \(l\).
For \(l=0\) this is automatic.
If the assertion holds at \(l\), then \(b_l(w^{p^l})=p^l b(w)\).
Apply constancy of \(b_l\) on \(C_p\)-cosets and cancel \(p^l\) in \(\mathbb Z_p\) to get the next step.
Since \(C_{p^\infty}\) is infinite and \(b\) has finite support at each precision, \(b=0\).
This gives (1).

For a homomorphism \(\beta_0:M\to C_{p^\infty}\) extend it to \(N\) as \(\beta\).
For any fixed \(a\) choose a finite quotient \(\alpha:N\to A\) separating from the identity all \(n\notin M\) with \(x_{tn}\ne0\bmod p^a\).
This uses a finite product of the separating maps in the definition of \(M\), taking its image.
Use (1) at \(u=1\) and reduce modulo \(p^a\).
Only the desired \(M\)-coset remains at this precision.
All precisions give the asserted vanishing on \(tM\).

### Passing to the divisible subgroup

The deductions from (4) to (1) and to the coset assertion on \(M\) use only that \(N\) is an abelian \(p\)-group, that \(x\) has finite support at each precision and that (4) holds on all cosets of \(N\).
We now apply the same reasoning inside smaller subgroups.
Let \(U\) be the sum of all divisible subgroups of \(N\).
It is divisible by taking roots separately in each factor of a finite product.
Every homomorphism to a finite group kills \(U\), by taking roots of order the size of that group.
Thus \(U\le M\).

Consider the subgroups \(V\) with \(U\le V\le N\) such that (4) holds on every \(tV\) with all characters of \(V\), for the same \(x\).
These include \(N\).
The intersection of a nonempty descending chain again has this property.
Indeed extend a character of the intersection to \(N\) by [Hungerford, IV.3.9](../audits/literature/Hun74/Yin_U003.md#proof-audit).
At any fixed \(t,a\), only finitely many \(n\in N\) have \(x_{tn}\ne0\bmod p^a\).
One member of the chain excludes all those among these \(n\) outside the intersection.
Use (4) for that member with the restricted character.
Thus Zorn's lemma gives a minimal \(V\).

The finite residual \(V'\) of \(V\) contains \(U\).
The preceding coset argument applied to \(V\) in place of \(N\) gives vanishing of every sum over a fibre of a character on \(tV'\).
Grouping at each finite precision gives (4) on \(tV'\), so \(V'=V\) by minimality.
If the subgroup of \(p\)-th powers in \(V\) were proper, the nonzero quotient vector space over \(\mathbb F_p\) would admit a nonzero linear functional, giving a quotient of order \(p\).
Thus \(p\)-th roots exist in \(V\), and taking powers prime to \(p\) is bijective in any abelian \(p\)-group.
Hence \(V\) is divisible and equals \(U\).
This proves the character fibre assertion on \(tU\).

If \(N\) contains no copy of \(C_{p^\infty}\times C_{p^\infty}\), then \(U\) is locally cyclic.
Otherwise a noncyclic finite subgroup \(A\le U\) would contain two independent elements of order \(p\).
Indeed, if at most \(p\) elements were killed by \(p\), at most \(p^j\) would be killed by \(p^j\), by iterating the \(p\)-power map.
Taking \(p^j\) to be the maximum order in \(A\) would make \(A\) cyclic.
From the two independent elements take successive \(p\)-th roots in \(U\).
At each stage they generate two cyclic groups of the same increased order with trivial intersection, since a nontrivial intersection would identify their subgroups of order \(p\).
The two increasing unions would give the excluded direct product.
Conversely such a product in \(N\) is divisible and lies in \(U\).

### The remaining support and injectivity

Take \(W=M\) or \(W=U\).
Choose \(t\) with \(x_t\ne0\bmod p\) and put
\[
               B=\{m\in W:x_{tm}\ne0\bmod p\},\qquad D=\langle B\rangle .
\]
Then \(1\in B\) and \(D\) is a finite abelian \(p\)-group.
For every character of \(D\), extend it to \(W\) and use the coset assertion at the identity of \(C_{p^\infty}\).
Some element of \(B\setminus\{1\}\) must lie in its kernel, since \(x_t\) alone cannot sum to zero modulo \(p\).
This excludes cyclic \(D\), by a faithful character.
Moreover \(\widehat D\) is covered by the subgroups annihilating the elements of \(B\setminus\{1\}\).
Each has index at least \(p\) by separation.
Covering \(\widehat D\) requires more than \(p\) such subgroups, since even in the case of equality in the sum of their sizes they share the identity.
Thus \(|B|\ge p+2\).

If \(M\) or \(U\) is locally cyclic this rules out every nonzero residue from the kernel.
A nonzero \(x\) in the kernel would yield such a residue by dividing out the minimum coefficient valuation using [C587 (6)](Yin_C_A0587_v1.md#rational-operations-and-powers-of-a-prime).
This proves injectivity.
The [bordered rank calculation of C587](Yin_C_A0587_v1.md#the-bordered-test-and-stable-finiteness) now gives the comparison at \(p\), since \(A\equiv I\bmod p\) and \(BC\not\equiv0\bmod p\) imply \(BA^{-1}C\ne0\) in the completion.
Together with rationality under \(D(G)\), this gives the stated finite-support comparison by [C582](Yin_C_A0582_v1.md#the-two-conditions-used-for-modular-reduction).

## Current assessment

[Selected decision](#decision-reviewed-finite-orbits)

## Assessment history

### Decision character-tests

| Field | Value |
| --- | --- |
| date | 2026-12-14T10:38 |
| status | open |
| reason | The finite normal subgroup test, division on a character component and coefficient recovery give the stated consequences under the finite conjugacy hypothesis. The argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Injectivity with the finite conjugacy hypothesis and no pair of independent Prüfer groups, comparison at the indicated primes, coefficient sums in (1), the support conditions on both subgroups and the single-group test (2). |
| argument | [Argument](#argument) | Whole argument including the finite normal subgroup, central projection, finite-index restriction, interpolation, character calculations and descent to the divisible subgroup. |
| dependency | [C591 v2](Yin_C_A0591_v2.md#decision-reviewed-forest-selection) | The single-group inequality (2), normalized border, infinite-order differences, augmentation calculation (9) and the sofic projection. |
| dependency | [C587](Yin_C_A0587_v1.md#decision-reviewed-completed-ring-evaluations) | Evaluation, normalization, block formulas, division by a prime and the bordered rank comparison. |
| dependency | [C582](Yin_C_A0582_v1.md#decision-reviewed-rank-closure-coefficients) | Finite-index matrix representation, rationality and the comparison at composite moduli. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Affiliated embeddings and preservation of ranks and logarithms under subgroup inclusions. |
| dependency | [C559](Yin_C_A0559_v1.md#polynomial-tests-for-the-two-assertions) | Passage of the determinant bound to a product with a sofic group. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic ring and multiplicativity for the block pivots in (2). |
| dependency | [Hun74](../audits/literature/Hun74/Yin_U003.md#proof-audit) | IV.3.9, pp. 195–196, for extension to an abelian overgroup of a character with divisible target. |

### Decision reviewed-finite-orbits

| Field | Value |
| --- | --- |
| date | 2026-12-14T11:07 |
| status | proved |
| reason | Commuting the differences through the pivot makes a power divisible by the prime. Division on the character component and interpolation then give the claimed identities. The descent to the divisible subgroup and the finite support comparison give the injectivity criterion. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Injectivity with the finite conjugacy hypothesis and no pair of independent Prüfer groups, comparison at the indicated primes, coefficient sums in (1), the support conditions on both subgroups and the single-group test (2). |
| argument | [Argument](#argument) | Whole argument including the finite normal subgroup, central projection, finite-index restriction, interpolation, character calculations and descent to the divisible subgroup. |
| dependency | [C591 v2](Yin_C_A0591_v2.md#decision-reviewed-forest-selection) | The single-group inequality (2), normalized border, infinite-order differences, augmentation calculation (9) and the sofic projection. |
| dependency | [C587](Yin_C_A0587_v1.md#decision-reviewed-completed-ring-evaluations) | Evaluation, normalization, block formulas, division by a prime and the bordered rank comparison. |
| dependency | [C582](Yin_C_A0582_v1.md#decision-reviewed-rank-closure-coefficients) | Finite-index matrix representation, rationality and the comparison at composite moduli. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Affiliated embeddings and preservation of ranks and logarithms under subgroup inclusions. |
| dependency | [C559](Yin_C_A0559_v1.md#polynomial-tests-for-the-two-assertions) | Passage of the determinant bound to a product with a sofic group. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic ring and multiplicativity for the block pivots in (2). |
| dependency | [Hun74](../audits/literature/Hun74/Yin_U003.md#proof-audit) | IV.3.9, pp. 195–196, for extension to an abelian overgroup of a character with divisible target. |
| review | [Independent finding R540](../audits/reviews/Yin_R_A0540_v1.md#finding) | Full proof including the single-group test, the hypotheses on powers, all character and support comparisons and the two modular consequences. |
