---
author: Yin
---

# Stable finiteness on every power does not imply the integral determinant bound

On 16 December 2026 UTC I investigated [the proposed separation in S46](../strategies/Yin_S_A0046.md#question-and-criterion) for [A0008, question 2](../tasks/Yin_T_A0008_v2.md#original-question).
In the [diffuse examples](Yin_C_A0750_v1.md#statement) the stable finiteness of the mixed products of the base groups is unresolved.
Here we construct a different group.
Its normal subgroup is free abelian and the quotient is residually finite.
The point of the construction is that a large family of prescribed relations can be omitted from an integral module presentation while their values remain independent in the quotient module.
A degree estimate on four by four matrices also proves that the underlying abelian group of this module is free.
This allows the stability argument in all characteristics.

## Statement

For a discrete group \(J\), use left convolution, the canonical group trace \(\tau_J\) and its **unnormalized** matrix extension \(\operatorname{tr}\) by summing the diagonal entries.
Write \(\operatorname{rk}_J C\) for the trace of the projection onto the closure of the range, and
\[
           \mathcal P_J(C)=\operatorname{tr} f(|C|),\qquad
                  f(0)=0,\quad f(t)=\log t\quad(t>0).
\]
Use \(D(J)\), \(\mathrm{SF}_+^\infty(J)\), \(\mathrm{EF}_p(J)\) and \(\mathrm{EF}^\infty(J)\) as in the [contract](../tasks/Yin_T_A0008_v2.md#original-question).
In particular \(\mathrm{EF}_p(J)\) requires full regular rank for every integral square matrix invertible modulo \(p\), in addition to the comparison of the two evaluations.

For **each prime \(p\)** the construction below gives finitely generated groups \(G\le W\) with decidable word problem and the following properties.

* \(G=M\rtimes B\) with \(M\) free abelian and \(B\le\mathrm{GL}_4(\mathbb F_q[T])\) separated by its finite \(p\)-group quotients.
  Here \(q=p^a\).
  The group \(W\) is the restricted wreath product \(C_l\wr G\) for a prime \(l\ne p\).
* For **every** stably finite associative unital ring \(R\) and every \(j\ge1\), both \(R[G^j]\) and \(R[W^j]\) are stably finite, using coefficients commuting with group elements.
  Thus both groups have \(\mathrm{SF}_+^\infty\).
* There are integers \(n>8m>0\) and \(n\) independent elements \(h_i\) of the abelian normal subgroup such that
  \[
               \operatorname{diag}(1-h_i)=UV
        \quad\text{over }\mathbb F_q G,\qquad
            U\in M_{n,m},\quad V\in M_{m,n}.                      \tag{1}
  \]
  Independence here means that the \(h_i\) freely generate a free abelian group of rank \(n\).
  In particular there is an injective square matrix \(A\) of size \(a(m+n)\) over \(\mathbb ZG\) satisfying
  \[
            \mathcal P_G(A)=\mathcal P_W(A)=-a(n-m)\log p<0.        \tag{2}
  \]
* There is an integral matrix \(S\) of size \(an\) over \(W\) with
  \[
           S\equiv I_{an}\bmod p,\qquad
           \operatorname{rk}_W S\le a(2m+n/l)<an .                 \tag{3}
  \]
  Thus \(\mathrm{EF}_p(W)\) and \(\mathrm{EF}^\infty(W)\) both fail.

Consequently \(W\) realizes the counterexample alternative of [branch (2) of A0008](../tasks/Yin_T_A0008_v2.md#completion-criteria), including the requested decision about \(\mathrm{EF}^\infty\) for that example.
It also disproves the converse from stable finiteness on all powers to evaluation faithfulness on all powers.
The example does not decide the converse from \(\mathrm{EF}^\infty\) to \(D\), the two questions in branch (1), or \(\mathrm{EF}_p(G)\).
It gives no decision on hyperlinearity.
The logarithm in (2) is finite.

## A finite set of lines and marks

Choose any power \(q=p^a\ge4096\) and put \(k=\mathbb F_q\).
For a definite prescription take the least such exponent and the first monic irreducible polynomial of degree \(a\) over \(\mathbb F_p\) in lexicographic order.
Order the field by its coordinate lists in the power basis.
Existence and the finite construction use [Hungerford, V, Corollary 5.9](../literature/pdf/Hun74.pdf#page=307).
Take
\[
       Z=k^3,\quad m=q^3,\quad s=\lfloor q/6\rfloor,\quad
       C\subset k\ \text{the first }s\text{ elements},\quad
       \mathcal D=C^3,\quad n=q|\mathcal D| .
\]
Then \(s\ge q/7\) and \(n/m=s^3/q^2\ge q/343>8\).

For each \(t\in k\) partition \(Z\) into affine lines of direction
\[
                            d_t=(1,t,t^2).
\]
Use **all** of these lines.
Write \(i(z,t)\) for the line of direction \(d_t\) through \(z\).
For \(b=(b_0,b_1,b_2)\in\mathcal D\) mark the point \(b\) on the line \(i_b=i(b,b_0)\), leaving all the other lines unmarked.
These lines are distinct, since the direction determines \(b_0\) and a line has just one point with first coordinate \(b_0\).

For \(b\in\mathcal D\) let
\[
       f_b(z)=\prod_{\nu=0}^2\prod_{\alpha\in C\setminus\{b_\nu\}}
                             \frac{z_\nu-\alpha}{b_\nu-\alpha}.
\]
Thus \(f_b(b')=\delta_{b b'}\) on the grid.
Every product \(f_b f_{b'}\) has total degree at most \(6(s-1)<q-1\).
Consequently for every one of the lines \(i\),
\[
                       \sum_{z\in i} f_b(z) f_{b'}(z)=0.            \tag{4}
\]
Indeed along the line this is the sum of a polynomial in one parameter, the constant term sums to zero in \(k\), and each positive power below \(q-1\) sums to zero by scaling the parameter by a nonzero element whose given power is not one.
This is the grid interpolation used in [C607 (7)](Yin_C_A0607_v1.md#interpolation-and-the-common-binomial).
Using unmarked lines as well as marked ones allows a full row and column of labels at every point.

## Polynomial matrices on the labels

Use columns \(w_u=(1,u)^{\mathsf T}\), rows \(v_u=(-u,1)\) and matrices \(N_u=w_u v_u\) for \(u\in k\).
Then
\[
               N_u^2=0,\qquad v_u w_{u'}=u'-u .
\]
In particular the formulas also apply in characteristic two.
For \(u,v\in k\) define \(k\)-linear maps \(A_u,B_v:Z\to M_2(k)\) by the coefficient lists of the two matrix polynomials
\[
                 A_u(d_t)=N_{u+t},\qquad B_v(d_t)=N_{v-t}.
\]
Explicitly, replace \(1,t,t^2\) by the three coordinates of \(z\) in these polynomial expressions of degree at most two.
The indeterminate \(T\) below is independent of \(t\).
Set
\[
 \begin{split}
      L_{z,u}&=I_4+T\,N_u\otimes A_u(z),\\
      R_{z,v}&=I_4+T\,B_v(z)\otimes N_v .
 \end{split}                                                       \tag{5}
\]
The two nonconstant terms square to zero.
Both matrices and their inverses therefore have degree at most one.
Let \(B\) be the group generated by these matrices over \(k[T]\).
Reduction modulo \(T^j\) separates all its elements and the image is in a finite \(p\)-group, by the filtration by powers of \(T\) with additive matrix quotients starting at the identity modulo \(T\).

For \(v=u+t\) and \(z'=z+c d_t\), the common increase is
\[
  L_{z',u}=(I_4+cT\,N_u\otimes N_v)L_{z,u},\qquad
  R_{z',v}=(I_4+cT\,N_u\otimes N_v)R_{z,v}.                           \tag{6}
\]
The cross terms vanish by the squares in the first and second tensor factors, respectively.
Thus \(X_{i,u}=L_{z,u}^{-1}R_{z,v}\) is independent of the choice of \(z\) on \(i=i(z,t)\).
The direction of \(i\) specifies \(t\), and hence \(v\) given \(u\).
At this point all the identities \(L_{z,u}X_{i,u}=R_{z,v}\) hold, including at the marks.

## A degree bound for the integral relations

Let \(E\) be the free left \(\mathbb Z B\)-module on the distinct formal symbols
\[
           e^L_{z,u},\qquad e^R_{z,v},\qquad e^X_{i,u}.
\]
Even equal matrix labels have separate symbols for different indices.
Let \(F\) be free over the same ring on the symbols \([z,u,v]\), with \(z\in Z\) and \(u,v\in k\).
Use the homomorphism
\[
   \partial[z,u,v]=e^L_{z,u}+L_{z,u}e^X_{i(z,v-u),u}-e^R_{z,v}.    \tag{7}
\]
In this formula \(L_{z,u}\) acts as a **group element** of \(B\).
Its four by four entries are used to distinguish labels, never as the coefficients in this module.
A chain is a finite sum of the abelian basis elements \(g[z,u,v]\) with \(g\in B\).
The same formulas apply with integer coefficients reduced modulo any integer \(b\ge2\).

Give a nonzero chain or edge sum the degree of the largest polynomial degree of a group label \(g\) with nonzero coefficient, taking the maximum over its matrix entries.
We claim that over \(\mathbb Z\) and over every \(\mathbb Z/b\),
\[
   c\ne0 \quad\Longrightarrow\quad
      \partial c\ne0,\qquad \deg c\le\deg(\partial c)+1 .             \tag{8}
\]
Fix a label \(g\) of maximal degree \(j\) in \(c\), and a point \(z\) for which the coefficient array \(c(g,z,u,v)\) is nonzero.
Let \(H\ne0\) be the coefficient matrix of \(T^j\) in \(g\).
If any row or column sum of this array is nonzero, the coefficient at the corresponding \(g e^L_{z,u}\) or \(g e^R_{z,v}\) is nonzero and we are done.

Otherwise every occupied row and column has at least two occupied positions.
There are at least two distinct occupied rows \(u\), each with at least two distinct column indices \(v\).
Consequently the vectors \(w_u\otimes w_v\) over the occupied pairs span \(k^4\).
Indeed the vectors in each such row span \(w_u\otimes k^2\), and two of the first factors form a basis.
Choose an occupied pair for which \(H(w_u\otimes w_v)\ne0\).
It follows that
\[
                        H(N_u\otimes N_v)\ne0
\]
since \(v_u\otimes v_v\) is a nonzero row.

Consider the term at \(g L_{z,u} e^X_{i,u}\), \(i=i(z,v-u)\).
Any **other** term with this same symbol and label must have the same \(u,v\) and must come from \(z'=z+c' d_{v-u}\) with \(c'\ne0\).
Its group label before applying (7) would have to be
\[
          g'=g L_{z,u}L_{z',u}^{-1}
             =g(I_4-c'T N_u\otimes N_v) .
\]
This has degree \(j+1\), contrary to maximality of \(j\).
There is therefore no cancellation at that position, regardless of the coefficient ring.
Since \(L_{z,u}^{-1}\) has degree at most one, \(g L_{z,u}\) has degree at least \(j-1\).
This proves (8).

## Omitting the marked relations

Let \(F_0\) be spanned over \(\mathbb Z B\) by all the symbols except
\[
                  [b,u,u+b_0]\qquad(b\in\mathcal D,\ u\in k).
\]
Put \(M=E/\partial F_0\) and use bars for the images of edge symbols.
The classes of the omitted boundaries are free over \(\mathbb Z B\) inside \(M\), by injectivity of (7) and the direct decomposition on the symbols.
There are \(n\) of them.

Here is why \(M\) is free **as an abelian group**, even though the presentation over \(\mathbb Z B\) is infinite as an abelian presentation.
First it is torsion-free.
If \(b x=\partial c\) in \(E\) with \(c\in F_0,\ b\ge2\), reducing modulo \(b\) and using (8) shows \(c=b c_1\) in \(F_0\), and then \(x=\partial c_1\).

For \(e\ge0\), let \(M_e\) be the image of the span of the edge basis elements with group labels of degree at most \(e\), over the integers.
There are only finitely many such matrices over the finite field, so this is a finitely generated abelian group.
Its saturation
\[
               P_e=\{y\in M:\ by\in M_e\text{ for some }b\ge1\}
\]
is contained in \(M_{e+2}\).
Indeed if \(y\) has representative \(x\) with
\(b x=x_0+\partial c\), where \(x_0\) is supported in degrees at most \(e\) and \(c\in F_0\), the assertion is immediate for \(b=1\).
For \(b\ge2\), (8) modulo \(b\) shows that the terms in \(c\) of degree greater than \(e+1\) have coefficients divisible by \(b\).
Write \(c=c_0+b c_1\) with \(c_0\) supported through degree \(e+1\).
Then \(b(x-\partial c_1)=x_0+\partial c_0\) is supported through degree \(e+2\) by (5) and (7), so \(x-\partial c_1\) represents \(y\) in the required degrees.

It follows that the increasing \(P_e\) are finitely generated free abelian groups.
Each successive quotient is torsion-free by saturation and hence free abelian as well.
Here we use the elementary [structure of finitely generated abelian groups](../literature/pdf/Hun74.pdf#page=102) and the subgroup property, or the [integer diagonal form](../literature/pdf/Hun74.pdf#page=365).
Lifting a basis of each quotient splits the successive inclusion.
Their union \(M\) is free abelian.

Membership of a given edge sum in \(\partial F_0\) is decidable.
For a nonzero sum of degree \(e\), (8) over the integers bounds the unknown chain by degree \(e+1\).
To avoid any membership problem in \(B\), solve the resulting finite integral linear system allowing **all** matrices of degree at most \(e+1\) in \(\mathrm{GL}_4(k[T])\), whose invertibility is tested by a nonzero constant determinant.
Use all the resulting output labels, including those outside the given support, with right side zero there.
Every term originating at \(g\) stays in \(gB\) by (7).
Thus a solution restricts to a solution in \(B\) on keeping only that coset, and conversely.
Solvability is decided by integer row and column operations, for instance the Euclidean algorithm for diagonal form.

## The group and the rectangular factorization

Let \(G=M\rtimes B\) with group law \((a,g)(b,h)=(a+g b,gh)\).
The additive generators of \(M\) as a module, together with the generators in (5), give a finite group generating set.
The polynomial matrix test and the preceding membership test decide the word problem.
In \(G\) use the lifts
\[
 \lambda_{z,u}=(\bar e^L_{z,u},L_{z,u}),\qquad
 \rho_{z,v}=(\bar e^R_{z,v},R_{z,v}),\qquad
 \xi_{i,u}=(\bar e^X_{i,u},X_{i,u}) .
\]
For \(i=i(z,v-u)\), the element
\[
                 \lambda_{z,u}\xi_{i,u}\rho_{z,v}^{-1}
\]
has trivial matrix component and additive component the class of (7).
Thus \(\lambda_{z,u}^{-1}\rho_{z,v}=\xi_{i,u}\) except at the indicated omissions.
At each omitted pair set
\[
          h_{b,u}=\lambda_{b,u}^{-1}\rho_{b,u+b_0}\xi_{i_b,u}^{-1}.
\]
This is the inverse of the omitted boundary conjugated by \(\lambda_{b,u}^{-1}\), meaning \(\lambda_{b,u}^{-1}(\lambda_{b,u}\xi_{i_b,u}\rho_{b,u+b_0}^{-1})^{-1}\lambda_{b,u}\).
On the abelian normal subgroup this conjugation acts by \(L_{b,u}^{-1}\).
The \(h_{b,u}\) are consequently independent, by the freeness of the omitted boundary classes over \(\mathbb Z B\).

Over \(kG\) take the two arrays
\[
       D_{(b,u),z}= f_b(z)\lambda_{z,u}^{-1},\qquad
       J_{z,(b',v)}=f_{b'}(z)\rho_{z,v} .
\]
Their product uses \(m\) intermediate positions.
For each fixed \(u,v\), sum first on lines of direction \(d_{v-u}\).
The constant value \(\xi_{i,u}\) on a full line contributes zero by (4).
The only corrections are the omitted positions.
An omission at \(z=c\in\mathcal D\) occurs only for \(v=u+c_0\) and its scalar coefficient is \(\delta_{bc}\delta_{b'c}\).
It follows that the only nonzero entry in row \((b,u)\) is at column \((b,u+b_0)\), and is
\[
       \lambda_{b,u}^{-1}\rho_{b,u+b_0}-\xi_{i_b,u}
                         =(h_{b,u}-1)\xi_{i_b,u}.                   \tag{9}
\]
These columns form a permutation of all columns.
Reorder and multiply on the right by the diagonal of \(-\xi_{i_b,u}^{-1}\) to obtain (1).

## Stable finiteness of both groups

Write \(W=C_l^{(G)}\rtimes G\) for the action by left translation on lamp indices.
Take \(l=2\) for odd \(p\) and \(l=3\) for \(p=2\).
A generator at the identity site and the given generators of \(G\) generate \(W\).
Its word problem reduces to that of \(G\) by multiplying the finite lists of lamp values.

We give the stability arguments explicitly to specify the ring and power quantifiers.
Let \(R\) be any associative unital stably finite ring.
For a finite group \(D\) the left regular action embeds \(R[D]\) into a matrix ring over \(R\), using the free right \(R\)-module basis of group elements.
Thus \(R[D]\) is stably finite.
The same is true with a residually finite group, by separating the finitely many labels of a nonzero entry of a proposed inverse defect in a finite quotient.
This proves stable finiteness of \(R[B^j]\) for every \(j\ge1\).

The kernel of \(R[G^j]\to R[B^j]\) is \(I R[G^j]\) for the augmentation ideal \(I\) of \(R[M^j]\), by grouping the coefficients on each coset.
Normality gives the powers \(I^r R[G^j]\).
The intersection of the powers of \(I\) is zero since \(M^j\) is free abelian.
In fact expand its basis elements as \(1+X_\nu\) in commuting central variables and their inverses by geometric series.
For each finite sum this substitution is injective by clearing negative exponents and using the polynomial inverse substitution \(X_\nu\mapsto X_\nu-1\).
All elements of \(I^r\) have expansions with degrees at least \(r\).
Coset decomposition gives separation for the kernel ideal too.
If \(A_1 A_2=I_d\), the idempotent defect \(I_d-A_2 A_1\) vanishes in the quotient and hence belongs to all powers of that matrix ideal.
It is zero.
This is the [separated powers argument of C744 v2](Yin_C_A0744_v2.md#separated-powers).

For clarity the [lamp argument of C701](Yin_C_A0701_v1.md#statement) here only needs the regular action.
Let \(R'\) be any unital ring with \(R'[G]\) stably finite.
For a finite subset \(S_0\subset G\), put \(K=C_l^{S_0}\) and write \(\pi\) for restriction to \(S_0\).
On the free right \(R'[K]\)-module with basis \(\delta_x\) for \(x\in G\), use
\[
  \Phi(u g)\delta_x
       =\delta_{gx}\,\pi((gx)^{-1}\cdot u)
       \qquad(u\in C_l^{(G)},\ g\in G).
\]
Here the dot denotes the action on the lamp configuration, and elements of \(R'\) act on the diagonal on the left.
The multiplication rule follows from
\((ghx)^{-1}\cdot(u(g\cdot v))=((ghx)^{-1}\cdot u)((hx)^{-1}\cdot v)\).
These ring representations together separate elements.
For a finite sum \(\sum_g U_g g\) with lamp coefficients, use the column \(x=1\) and choose \(S_0\) containing all sites used by all \(g^{-1}\cdot U_g\).
The \(g\)-row then retains that entire coefficient after translation.

The operators are row and column finite.
For each fixed \(S_0\) their differences from the corresponding operators with all lamps erased have finite matrix support, since only finitely many row indices translate \(S_0\) to meet the support of a fixed lamp configuration.
Apply this also to square matrices.
For a pair \(A_1A_2=I_d\) over \(R'[W]\) write \(A_1^0,A_2^0\) for the results of erasing the lamps, which are mutual inverses by stable finiteness of \(R'[G]\).
Thus the pair
\[
                \Phi(A_2^0 A_1),\qquad \Phi(A_2 A_1^0)
\]
has product identity, and each differs from the identity on only a finite matrix block.
Here the erased matrices use the embedded copy of \(G\).
On a common finite block stable finiteness of \(R'[K]\) gives the reverse identity, since \(R'\subseteq R'[G]\) is stably finite and \(K\) is finite.
The reverse product is \(\Phi(A_2 A_1)\).
Separation gives \(A_2 A_1=I_d\).

For each \(j\), start at \(R[G^j]\) and replace the factors by \(W\) one at a time, taking the group ring of the other factors over \(R\) for \(R'\).
This proves all the stability assertions.
The argument for the lamps does not require the coefficient characteristic to be different from \(l\).

## The integral logarithm

Represent \(k\) by the matrices of multiplication on its \(\mathbb F_p\)-basis.
Apply this homomorphism entrywise to (1), so its diagonal becomes \(Y=\operatorname{diag}(1-h_i)\otimes I_a\) reduced modulo \(p\).
Use the same letter \(Y\) for its integral lift in this form.
Take arbitrary integral lifts \(U_0,V_0\) of the two resulting factors, of inner width \(am\).
The integral matrix
\[
           A=\begin{pmatrix}
                 pI_{am}&V_0\\
                 U_0&(U_0 V_0-Y)/p
              \end{pmatrix}                                        \tag{10}
\]
has Schur complement \(-Y/p\).
This is the [integral elimination of C464](Yin_C_A0464_v1.md#integral-elimination) with a different target.

Each \(h_i\) has infinite order.
The restriction to its infinite cyclic subgroup, or directly the trace moments of the unitary, gives uniform spectral measure on the circle.
Thus \(1-h_i\) is injective with dense range and logarithm zero by
\[
                   \int_0^1\log|1-e^{2\pi i x}|\,dx=0 .
\]
For example, the integral of \(\log\sin t\) on \((0,\pi/2)\) is finite by the linear behavior at zero.
It equals that of \(\log\cos t\) by reflection, and adding the two integrals and substituting \(2t\) gives the value \(-(\pi/2)\log 2\).
This proves the displayed formula.

It follows from bounded triangular elimination that \(A\) is injective with dense range.
Use the [product and triangular rules of Lück, Theorem 14.18](../audits/literature/Luc22/Yin_U001.md#luc22-kernel-removed-determinant), with the ordinary group traces and unnormalized matrix traces.
All factors are injective with dense range, the two eliminating shears have logarithm zero and the diagonal blocks contribute \(am\log p\) and \(-an\log p\).
The theorem applies to our left convolution by changing sides via inversion of group labels, or by viewing the maps as equivariant for right translations.
The same computation holds over \(W\), since the cyclic spectral measures are unchanged.
This proves (2).

## Failure of the inverse test on the wreath product

Let \(t\) now denote a lamp generator at the identity site of \(G\), used in each diagonal position.
For \(h=h_i\), the element
\[
                         y_i=t^{-1}h_i t h_i^{-1}
\]
has order \(l\), since the two lamp sites are distinct.
For \(D_0=\operatorname{diag}(1-h_i)\) and \(D_h=\operatorname{diag}(h_i)\),
\[
         t^{-1}(D_0 t-tD_0)D_h^{-1}
                         =\operatorname{diag}(1-y_i).
\]
Indeed \((1-h)t-t(1-h)=th-ht\).
By (1) the last diagonal has a factorization over \(kW\) through \(2m\) columns, by concatenating the two terms.
For \(N_i=\sum_{j=0}^{l-1}y_i^j\), the polynomial
\[
                 1-l^{-1}(1+X+\cdots+X^{l-1})
\]
over \(k\) is divisible by \(1-X\).
Multiplying the last diagonal accordingly gives the same width bound for \(\operatorname{diag}(1-l^{-1}N_i)\).
After restricting the field as for (10), take integral lifts \(U_1,V_1\) of its factors, of inner width \(2am\).
Choose an integer \(c\) with \(cl\equiv1\bmod p\) and set
\[
                       S=U_1 V_1+c\operatorname{diag}(N_i)\otimes I_a .
\]
Thus \(S\equiv I_{an}\bmod p\).
The first summand has regular rank at most \(2am\).
Each \(N_i/l\) is an orthogonal projection of trace \(1/l\), as one sees from its square, adjoint and identity coefficient.
Subadditivity proves (3).
The nonzero kernel precludes an affiliated inverse.
In particular the determination of \(\mathrm{EF}^\infty(W)\) requires no inference about the other clause on rational evaluation.

## Sources and scope

The interpolation idea comes from the [punctured affine lines of OpenAI](../audits/literature/Ope26a/Yin_U001.md#finite-field-simplex-and-line-sums) and the [line matrices of Mghirbi and Douglas](../audits/literature/MD26b/Yin_U002.md#the-base-its-blocks-and-the-field).
The directions occur in [C607](Yin_C_A0607_v1.md#lines-and-distinct-marks).
The matrix labels in (5)–(8) allow every direction at every point.
The search on 16 December 2026 UTC for finite incidence systems, linear quotients and coset complexes included the construction with rank-two subgroups in the work of [Grave de Peralta and Valentiner-Branth](https://arxiv.org/abs/2401.05197).
That comparison motivated looking for polynomial matrix labels with simple products along changing incidence indices.
No presentation theorem, embedding theorem or building action is assumed for these labels.
The calculations (4)–(9) are supplied directly.
The lamp test uses the finite cyclic projection in [C739](Yin_C_A0739_v1.md#integral-tests-in-the-lamps) in the special case of the diagonal (1).
The smaller group \(G\) is used for (2) and the enlarged group \(W\) for both (2) and (3).
I use the indicated elementary algebra and the determinant rules at their statements and checked applicability.
I make no priority assertion.

## Current assessment

[Selected decision](#decision-reviewed-stable-counterexample)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-16T05:41 |
| status | open |
| reason | A full independent check is needed on the degree estimate over arbitrary coefficient moduli, the abelian normal subgroup, stability on every power, the rectangular factorization, both matrix tests and the exact counterexample alternative in branch (2). The first branch is still open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both groups, the field prime, all stably finite coefficient rings on all powers, decidability, (1)–(3) with the actual traces, the counterexample alternative in branch (2) and the scope left undecided. |
| argument | [Marks](#a-finite-set-of-lines-and-marks) | All directions, no repeated marked line, interpolation, (4) and the strict size bound. |
| argument | [Matrix labels](#polynomial-matrices-on-the-labels) | Four dimensional labels in all characteristics, group multiplication in (6) and residual finite quotients. |
| argument | [Degree](#a-degree-bound-for-the-integral-relations) | Equations (7)–(8), any coefficient modulus, leading matrix, fixed term in a row of the boundary. |
| argument | [Abelian module](#omitting-the-marked-relations) | Independent omitted relations, saturation bound, free abelian group and membership decision. |
| argument | [Groups and matrices](#the-group-and-the-rectangular-factorization) | Finite generation, word problem, group lifts, order of multiplication and (9). |
| argument | [Stability](#stable-finiteness-of-both-groups) | Arbitrary stably finite coefficients, free abelian normal subgroup, wreath product representations, all direct powers. |
| argument | [Logarithm](#the-integral-logarithm) | Restriction of scalars, integer lifts (10), weak isomorphism, trace convention and exact negative value even after adjoining the lamps. |
| argument | [Inverse failure](#failure-of-the-inverse-test-on-the-wreath-product) | The two distinct sites, the commutator and projection, the width and the first clause of evaluation faithfulness. |
| dependency | [Hun74 finite fields](../literature/pdf/Hun74.pdf#page=307) | V, Corollary 5.9, finite field prescription. |
| dependency | [Hun74 abelian groups](../literature/pdf/Hun74.pdf#page=102) | II, Theorem 2.1, structure of finitely generated abelian groups. |
| dependency | [Hun74 diagonalization](../literature/pdf/Hun74.pdf#page=365) | VII, Proposition 2.11, diagonal form over the integers. |
| dependency | [Luc22](../audits/literature/Luc22/Yin_U001.md#luc22-kernel-removed-determinant) | Theorem 14.18 on weak isomorphisms and triangular products, with the spectral convention of Definition 14.14. |
| support | [C701](Yin_C_A0701_v1.md#statement) | The regular action case of the lamp argument, proved directly here. |
| support | [C744 v2](Yin_C_A0744_v2.md#separated-powers) | Augmentation ideal comparison, proved directly for the free abelian kernel. |
| support | [C739](Yin_C_A0739_v1.md#integral-tests-in-the-lamps) | The cyclic lamp projection. |
| support | [C464](Yin_C_A0464_v1.md#integral-elimination) | Integral elimination and field restriction. |
| support | [C607](Yin_C_A0607_v1.md#interpolation-and-the-common-binomial) | Line directions and interpolation comparison. |
| support | [Ope26a](../audits/literature/Ope26a/Yin_U001.md#finite-field-simplex-and-line-sums) | Earlier punctured affine lines. |
| support | [MD26b](../audits/literature/MD26b/Yin_U002.md#the-base-its-blocks-and-the-field) | Earlier interpolation and rank estimates using rectangular blocks. |
| support | [Source comparison](#sources-and-scope) | The coset complex motivation and scope of external inputs. |
| support | [A0008 v2](../tasks/Yin_T_A0008_v2.md#completion-criteria) | The counterexample alternative of branch (2) only. |

### Decision reviewed-stable-counterexample

| Field | Value |
| --- | --- |
| date | 2026-12-16T05:52 |
| status | proved |
| reason | Both independent full checks confirm the counterexample alternative of branch (2). The integral module has a free abelian underlying group, the two stability arguments apply simultaneously on every power, and the same wreath product has the stated negative logarithm and a deficient lift of the identity. Branch (1) remains open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both groups, the field prime, all stably finite coefficient rings on all powers, decidability, (1)–(3) with the actual traces, the counterexample alternative in branch (2) and the scope left undecided. |
| argument | [Marks](#a-finite-set-of-lines-and-marks) | All directions, no repeated marked line, interpolation, (4) and the strict size bound. |
| argument | [Matrix labels](#polynomial-matrices-on-the-labels) | Four dimensional labels in all characteristics, group multiplication in (6) and residual finite quotients. |
| argument | [Degree](#a-degree-bound-for-the-integral-relations) | Equations (7)–(8), any coefficient modulus, leading matrix, fixed term in a row of the boundary. |
| argument | [Abelian module](#omitting-the-marked-relations) | Independent omitted relations, saturation bound, free abelian group and membership decision. |
| argument | [Groups and matrices](#the-group-and-the-rectangular-factorization) | Finite generation, word problem, group lifts, order of multiplication and (9). |
| argument | [Stability](#stable-finiteness-of-both-groups) | Arbitrary stably finite coefficients, free abelian normal subgroup, wreath product representations, all direct powers. |
| argument | [Logarithm](#the-integral-logarithm) | Restriction of scalars, integer lifts (10), weak isomorphism, trace convention and exact negative value even after adjoining the lamps. |
| argument | [Inverse failure](#failure-of-the-inverse-test-on-the-wreath-product) | The two distinct sites, the commutator and projection, the width and the first clause of evaluation faithfulness. |
| dependency | [Hun74 finite fields](../literature/pdf/Hun74.pdf#page=307) | V, Corollary 5.9, finite field prescription. |
| dependency | [Hun74 abelian groups](../literature/pdf/Hun74.pdf#page=102) | II, Theorem 2.1, structure of finitely generated abelian groups. |
| dependency | [Hun74 diagonalization](../literature/pdf/Hun74.pdf#page=365) | VII, Proposition 2.11, diagonal form over the integers. |
| dependency | [Luc22](../audits/literature/Luc22/Yin_U001.md#luc22-kernel-removed-determinant) | Theorem 14.18 on weak isomorphisms and triangular products, with the spectral convention of Definition 14.14. |
| support | [C701](Yin_C_A0701_v1.md#statement) | The regular action case of the lamp argument, proved directly here. |
| support | [C744 v2](Yin_C_A0744_v2.md#separated-powers) | Augmentation ideal comparison, proved directly for the free abelian kernel. |
| support | [C739](Yin_C_A0739_v1.md#integral-tests-in-the-lamps) | The cyclic lamp projection. |
| support | [C464](Yin_C_A0464_v1.md#integral-elimination) | Integral elimination and field restriction. |
| support | [C607](Yin_C_A0607_v1.md#interpolation-and-the-common-binomial) | Line directions and interpolation comparison. |
| support | [Ope26a](../audits/literature/Ope26a/Yin_U001.md#finite-field-simplex-and-line-sums) | Earlier punctured affine lines. |
| support | [MD26b](../audits/literature/MD26b/Yin_U002.md#the-base-its-blocks-and-the-field) | Earlier interpolation and rank estimates using rectangular blocks. |
| support | [Source comparison](#sources-and-scope) | The coset complex motivation and scope of external inputs. |
| support | [A0008 v2](../tasks/Yin_T_A0008_v2.md#completion-criteria) | The counterexample alternative of branch (2) only. |
| review | [R704](../audits/reviews/Yin_R_A0704_v1.md#finding) | The full chain including (8) with coefficients modulo every integer and both witnesses on the same group, against branch (2) of A0008 v2. |
| review | [R705](../audits/reviews/Yin_R_A0705_v1.md#finding) | A second isolated verification, including potential objections from finite images, extensions and crossed products. |
| dependency | [Hun74 subgroup theorem](../literature/pdf/Hun74.pdf#page=99) | II, Theorem 1.6 for the subgroup assertion in the finite ranks used to split the saturations. |
| support | [GV25](../literature/pdf/GV25--arxiv-v3.pdf#page=19) | Section 4.3 for the rank-two coset graphs motivating the search. |
