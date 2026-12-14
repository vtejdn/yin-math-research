---
author: Yin
---

# Rational coefficients in the rank closure and reduction of subgroup inverses

A delegated researcher for Yin developed this project deduction on 14 December 2026 UTC for [A0001](../tasks/Yin_T_A0001_v1.md#contract), [A0006](../tasks/Yin_T_A0006_v2.md#contract), [S13](../strategies/Yin_S_A0013.md#route), [S25](../strategies/Yin_S_A0025.md#route) and [S31](../strategies/Yin_S_A0031.md#mechanism).
The question arose from the [coset reduction of C581](Yin_C_A0581_v1.md#reduction-modulo-an-integer).
When an affiliated expression over the rationals turns out to have finite group support, the main agent suggested using the [arithmetic of integral kernels in C469](Yin_C_A0469_v1.md#statement).
We first prove rationality under the integral determinant bound, then use a separate comparison at the primes.
The ordered examples need only the [arithmetic rank comparison of C567](Yin_C_A0567_v1.md#statement).
A bounded search that day on the determinant bound, the centre conjecture and rank closure led back to the sofic results of Jaikin-Zapirain cited below.

## Statement

### Finite support in a rank closure

Let \(L\) be a discrete group.
Use left convolution, \(M_L=\mathcal N(L)\), \(U_L=L^0(M_L)\), the canonical trace and its sum \(\operatorname{tr}\) on matrix diagonals.
Use rank equal to the trace of the range projection and \(\nu\) equal to the trace of the kernel projection.
For any conjugation-stable subfield \(k\subseteq\overline{\mathbb Q}\), let \(R_k(L)\) be the actual [\(*\)-regular closure](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions) of \(kL\) in \(U_L\), obtained by finite operations including relative inverses.
Write \(E_k(L)\) for its closure in \(U_L\) for the distance \(\operatorname{rk}(x-y)\).

Suppose \(L\) satisfies \(D(L)\), that is, every integral square group-ring matrix has nonnegative logarithmic Fuglede–Kadison determinant with zero singular values omitted.
Then
\[
                        E_k(L)\cap\mathbb C L=kL.             \tag{1}
\]
If also \(L\) is ICC, meaning all nonidentity conjugacy classes are infinite, then multiplication is injective on the algebraic tensor product
\[
                        \mathbb C\otimes_k E_k(L)
                                             \longrightarrow U_L.              \tag{2}
\]
No hypothesis on direct powers of \(L\), the orders of its finite subgroups or division rings is needed.
For comparison, [Jaikin-Zapirain, Corollaries 1.6 and 1.7, p. 471](../literature/pdf/JZ19.pdf#page=8) treat the scalar intersection in the rank closure on countable sofic groups and rank invariance under coefficient embeddings on sofic groups.
Here the projection argument for (2) also applies without integral ranks.

### The two conditions used for modular reduction

For \(m\ge2\) consider the following conditions on \(L\).

* Every element in \(R_{\mathbb Q}(L)\cap\mathbb C L\) belongs to \(\mathbb Q L\).
* For every prime \(p\mid m\), every \(n\ge1\), every \(n\)-square integral group-ring matrix \(A\), row \(B\) and column \(C\) over \(\mathbb Z L\) of compatible sizes,
  \[
       A\equiv I_n\pmod p,\qquad B C\not\equiv0\pmod p
       \quad\Longrightarrow\quad
           \operatorname{rk}_L\begin{pmatrix}A&C\\ B&0\end{pmatrix}>n .           \tag{3}
  \]

In particular \(D(L)\) supplies the first condition.
We do not deduce (3) from \(D(L)\) alone.
Both conditions hold for every \(m\) in each of the following cases.

1. \(L\) is sofic.
2. There is an extension
   \[
                         1\longrightarrow K\longrightarrow L
                           \longrightarrow B_0\longrightarrow1                  \tag{4}
   \]
   with \(K\) torsion-free abelian and \(B_0\) bi-ordered.
   The action is arbitrary, the extension may be nonsplit and \(K\) may be trivial.

Both conditions pass to subgroups and finite extensions.
In particular (4) includes the groups in [C568](Yin_C_A0568_v1.md#statement) and [C572](Yin_C_A0572_v1.md#statement) without imposing the extra hypotheses used there for the analytic determinant comparison.

If \(L\) satisfies both conditions, an integral square matrix \(A\) whose reduction \(\bar A\) is a unit over \((\mathbb Z/m\mathbb Z)L\) has an affiliated inverse.
For rectangular integral \(B,C\), if \(B A^{-1} C\) has finite group support, then
\[
       B A^{-1} C\ \text{has rational coefficients with denominators prime to }m,
       \qquad
       \overline{B A^{-1} C}=\bar B(\bar A)^{-1}\bar C.                           \tag{5}
\]
Here and below the bar denotes reduction modulo \(m\) unless a prime is indicated.

### Several subgroups in an arbitrary ambient group

Let \(G\) be any discrete group and \(H_i\le G\) for finitely many indices.
Let \(A_i\) be square over \(\mathbb ZH_i\) with \(\bar A_i\) invertible over \((\mathbb Z/m\mathbb Z)H_i\).
Take compatible matrices \(B_i,C_i,D\) over \(\mathbb ZG\), omitting zero summands with \(B_i=0\) or \(C_i=0\).

Suppose there are finitely many subgroups \(L_j\le G\) satisfying the two conditions above and such that \(L_j\cap L_l\) is finite for \(j\ne l\).
Require that for each group label \(c\) in \(C_i\) there is some \(j\) with
\[
                   [c^{-1}H_i c:c^{-1}H_i c\cap L_j]<\infty .                    \tag{6}
\]
Then the \(A_i\) have affiliated inverses, and
\[
          \sum_i B_i A_i^{-1} C_i=D
                      \quad\Longrightarrow\quad
          \sum_i\bar B_i(\bar A_i)^{-1}\bar C_i=\bar D .                          \tag{7}
\]
The ambient group need not satisfy any rank or determinant hypothesis.
Adjoints give the same assertion using the subgroups \(b H_i b^{-1}\) for labels \(b\) of \(B_i\) instead.

There is **no** intersection condition among subgroups assigned to the same \(L_j\).
For instance a common normal subgroup of \(G\) satisfying the two conditions can contain all the \(H_i\).
One can also take a separate common finite-index subgroup for each commensurability class when the right conjugates themselves satisfy the two conditions and any two are commensurate or have finite intersection.
We impose no absolute summability of inverses.
For unrestricted intersections of arbitrary subgroups satisfying the two conditions we have no general implication (7).

In particular, suppose \(X,Y\in M_n(\mathbb ZG)\) satisfy
\(\bar X\bar Y=I_n\ne\bar Y\bar X\).
For \(Z=I_n-XY\) and any \(l\ge1\), let \(H\) be the subgroup generated by the support of \(Z^l\).
The list \(c^{-1}H c\) for the group labels \(c\) of \(X\) cannot satisfy (6) with such \(L_j\).
This gives a restriction on every power used in geometric lifting, extending the [virtually cyclic obstruction of C581](Yin_C_A0581_v1.md#forward-products-and-powers-of-the-error).

## Argument

### Operations and finite-index subgroups

Use the [operations of C417](Yin_C_A0417_v1.md#operations-and-limits) over \(k\).
Matrix relative inverses preserve \(R_k(L)\) by [matrix regularity](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions).
The estimate of C417 that relative inversion costs at most three times the rank distance gives the same conclusion for its rank closure in every fixed size.
Sums, products and adjoints also preserve this closure.
We use \(\dagger\) for the relative inverse, which inverts between the supports and vanishes on the complementary projection.
The [actual subgroup inclusions](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) preserve rank and these operations.

For a finite-index subgroup \(L_0\le L\) use the [coset representation of C382 v2](Yin_C_A0382_v2.md#finite-index-descent-does-not-require-normality).
With left cosets \(sL_0\), the \(s,t\) entry of a group element \(g\) is \(s^{-1}g t\) if \(g t\in sL_0\), and zero otherwise.
This representation preserves relative inverses and multiplies matrix ranks by \([L:L_0]\).
Indeed for a projection each coset contributes the same diagonal trace, by right translation of the basis vectors.
Thus elements of either closure on \(L\) map to matrices over the corresponding closure on \(L_0\).
On group rings the same formula works over every coefficient ring, is injective by the column at the identity coset, and commutes with reduction of integer coefficients.
Finally \(D(L)\) implies \(D(L_0)\), as it does for every subgroup by right coset decomposition of regular convolution.

### Algebraic coefficients in a central group polynomial

For this step assume \(D(L)\).
We show that every \(q\in E_k(L)\) supported on a finite subset of the centre of \(L\) has algebraic coefficients.
The subgroup generated by its support is a direct product of a free abelian group with basis \(z_1,\ldots,z_d\) and a finite abelian group \(F\), by [Hungerford, II, Theorem 2.1, p. 76](../literature/pdf/Hun74.pdf#page=102).
On the projection \(e_\chi=|F|^{-1}\sum_{h\in F}\overline{\chi(h)}h\) for a character \(\chi\) of \(F\), \(q\) is the Laurent polynomial \(q_\chi(z)\) obtained by substituting the character.
These projections are central of trace \(1/|F|\).
The finite Fourier transform is invertible with algebraic entries and inverse, by character orthogonality.
Thus if some coefficient of \(q\) is transcendental, the same is true of some \(q_\chi\).

Fix that character and write \(f(Z)=q_\chi(Z)\) in formal commuting Laurent variables.
Then \(f\) is transcendental over \(\mathbb Q(Z_1,\ldots,Z_d)\).
Indeed a nonzero polynomial relation with rational polynomial coefficients would make \(f\) algebraic at every nonzero algebraic tuple outside the common zero set of those polynomial coefficients.
Evaluation there determines the finitely many coefficients of \(f\) by an invertible linear system over the algebraic numbers.
To see this, the monomials in its support remain linearly independent on that set, since a nonzero Laurent polynomial cannot vanish on a nonempty Zariski open set of algebraic tuples.
One can therefore select as many independent evaluation rows as there are monomials.
For \(d=0\) the assertion is just transcendence of the one coefficient.

For every sufficiently large \(n\) we can choose a nonzero integer polynomial \(P_n(Z,x)\) of degree at most \(n\) in each variable and coefficients of modulus at most \(2^n\) such that
\[
           0<\|P_n(Z,f(Z))\|_{\ell^1}\le\exp(-c n^2)                              \tag{8}
\]
for a constant \(c>0\).
This adapts the [small polynomial argument of C488](Yin_C_A0488_v1.md#small-irreducible-polynomials).
Use the \((2^n+1)^{(n+1)^{d+1}}\) polynomials with coefficients from zero to \(2^n\).
After substitution the values are distinct by transcendence and have support in a box of at most \(C_1 n^d\) lattice points, for a fixed \(C_1\).
Each coefficient has modulus at most
\[
                   (n+1)^{d+1}2^n\max(1,\|f\|_{\ell^1})^n
                          \le \exp(C_2 n)
\]
for fixed \(C_2\) and large \(n\).
Divide the real and imaginary intervals for each coefficient into subintervals of length at most \(\exp(-2c n^2)\), using at most \(1+\lceil 2\exp(C_2 n+2c n^2)\rceil\) intervals per real coordinate.
For \(4 C_1 c<\log 2\) there are fewer boxes than polynomials for large \(n\).
The difference of two in one box gives (8), after absorbing the polynomial factor from the number of coefficients.

### A large kernel intersection and a single large row

Choose one \(T\in R_k(L)\) with
\[
                      \operatorname{rk}(T-q)<\operatorname{tr}(e_\chi)/4.
\]
Let \(P\) be the meet of \(e_\chi\) and the two kernel projections of \(T-q\) and \((T-q)^*\).
The projection dimension formula gives \(\operatorname{tr}P\ge\operatorname{tr}(e_\chi)/2\).
Because \(q\) and the \(z_i\) are central, \(P\) reduces them and \(T\), with \(TP=qP\).
The same \(P\) reduces every \(P_n(z,T)\), acting there by the value in (8).
That value is injective on the entire character summand.
Indeed the corresponding nonzero Laurent polynomial vanishes only on a Haar null subset of the \(d\)-torus, by the finite root bound and induction on \(d\).
Apply Fourier transformation on the abelian subgroup and right coset decomposition.
Thus, writing \(L_-(W)\) for the integral of the negative part of the logarithm on the strictly positive singular spectrum, we get
\[
                     L_-(P_n(z,T))\ge c n^2\operatorname{tr}P .                   \tag{9}
\]
This bound omits the kernel even if \(T\) is unbounded off \(P\).

Use one fixed [graph over \(k L\) from C516](Yin_C_A0516_v1.md#a-single-graph-for-both-tails) for \(T\).
Write \(P_n(z,x)=\sum_{j=0}^n a_j(z)x^j\).
On affiliated columns impose the \(n\) successive graphs \(x_{j+1}=T x_j\), with fresh auxiliary variables, and add the single row
\[
                               y=\sum_{j=0}^n a_j(z)x_j.
\]
This is a system over \(kL\) with input \(x_0\) and output \(y\).
Append the row selecting \(y\) to its equation matrix, obtaining \(B_n\).
The output comparison of [C516, (1)](Yin_C_A0516_v1.md#regular-closure-and-scalar-extension), applied to this graph, gives
\[
                               L_-(P_n(z,T))\le L_-(B_n).                        \tag{10}
\]

All coefficients are in one fixed number field, generated by those of the graph of \(T\).
Replace them by their rational multiplication matrices on a fixed basis, of size \(l\) the field degree.
Multiply by a common positive integer to get an integral matrix \(W_n\).
This integer can be fixed independently of \(n\), since only the fixed graph coefficients and ordinary integers occur.
As in the [scalar extension in C516](Yin_C_A0516_v1.md#scalar-and-matrix-logarithms), bounded invertible scalar changes of coordinates give the direct sum of all the conjugates of \(B_n\).
The changes use the same basis on every coordinate, so both norms and inverse norms are uniformly bounded, including the fixed integer scaling.
Consequently
\[
                          L_-(B_n)\le L_-(W_n)+O(n).
\]
Indeed multiplication on the left by a matrix of norm at most \(C\ge1\) sends the singular subspace through \(u\) to outputs of norm at most \(Cu\) times the input norm.
If the multiplier is invertible, subtract the unchanged nullity from the dimension comparison at \(Cu\), giving the same comparison of positive counts.
Take adjoints for right multiplication.
Integrating the two comparisons costs at most a fixed logarithm times the rank, which is \(O(n)\).

Deleting the \(l\) rows defining \(y\) in \(W_n\) leaves a matrix of norm at most a fixed \(C_3\ge1\).
Indeed the graph blocks have fixed norm, and each input coordinate occurs in at most two such blocks, so summing the squared block estimates costs at most a factor two.
The selecting block has bounded norm.
The deleted block has norm at most a fixed multiple of \(1+(n+1)^{d+1}2^n\), giving \(\log\max(1,\|W_n\|)=O(n)\).
The singular subspace of \(W_n\) above \(C_3\) has trace at most \(l\), since it meets the kernel of the deleted block trivially.
Thus \(L_+(W_n)\), the integral of \(\log^+\) on the positive singular values, is \(O(n)\).
Padding by zeros if needed, \(D(L)\) gives \(L_-(W_n)\le L_+(W_n)\).
This contradicts (9)–(10) and proves algebraicity of all coefficients of \(q\).

### Recovering the coefficient field

Let \(q\in E_k(L)\cap\overline{\mathbb Q}L\), without a central support condition.
By [C469, part 1](Yin_C_A0469_v1.md#statement), every group-ring matrix over a number field has the same rank for all its complex embeddings.
For \(T\in R_k(L)\), take a graph over \(k L\)
\(D_x x+D_y y+D_z v=0\) with \(y=T x\).
The dimension of the kernel of \(T-q\) equals
\[
                     \nu([D_x+D_y q\ \ D_z])-\nu(D_z).
\]
Indeed the projection of this affiliated kernel onto its input has kernel the auxiliary solutions at zero input, and the image is exactly the required module by the graph description.
Thus \(\operatorname{rk}(T-q)=\operatorname{rk}(T-\sigma q)\) for every automorphism \(\sigma\) of \(\mathbb C\) fixing \(k\), by restriction to a number field containing the coefficients of this graph and of \(q\).
Taking \(T\) arbitrarily close to \(q\) in rank and using the triangle inequality gives \(q=\sigma q\).
An algebraic number outside \(k\) has a different conjugate over \(k\), and the corresponding embedding extends to an automorphism of \(\mathbb C\) fixing \(k\), as in [C7 v10](Yin_C_A0007_v10.md#scalars-in-the-division-closure-on-a-sofic-group).
This proves the central support case of (1).

### Recovering coefficients by translated rows

Write \(\mathrm{FC}(L)\) for the normal subgroup of elements having finite conjugacy class.
It is a subgroup because products and inverses preserve finiteness of the conjugacy orbit.
Suppose
\[
           y=\sum_{j=1}^s x_j c_j,\qquad x_1,\ldots,x_s,y\in E_k(L),
                         \qquad c_j\in Z(M_L).
\]
On each finite nonempty list \(S\) of elements \(h\) of \(L\) form the matrix \(V_S\) with rows \((x_j h)_j\) and column \(u_S=(y h)_h\).
For \(c=(c_j)_j\) we have
\[
                 V_S c=u_S,\qquad V_S^\dagger u_S=(I-P_S)c,                      \tag{11}
\]
where \(P_S\) projects onto \(\ker V_S\).
The entries on the left of the second identity belong to \(E_k(L)\).
The meet \(P_*\) of the \(P_S\) commutes with every diagonal group translation.
Indeed simultaneous left translation of the inputs permutes the tests \(h\) by right multiplication.
Equivalently this follows by conjugating each kernel projection and taking the meet.
Thus each entry of \(P_*\) is central in \(M_L\) and has Fourier support in \(\mathrm{FC}(L)\), since a square-summable coefficient function constant on conjugacy classes vanishes on the infinite ones.

If the \(x_j\) are group elements in distinct left cosets of \(\mathrm{FC}(L)\), the equation \((x_j)_j P_*=0\) forces all entries of \(P_*\) to be zero by disjoint Fourier supports.
If \(L\) is ICC and the \(x_j\) are any elements linearly independent over \(\mathbb C\), then \(P_*\) has scalar entries and the same equation again gives \(P_*=0\).
In either case \(\operatorname{tr}P_S\) can be made arbitrarily small by normality of the trace on the decreasing net indexed by finite subsets.
Equation (11) then gives \(c_j\in E_k(L)\), since the rank of \(P_S c\) is at most \(\operatorname{tr}P_S\).

For (2), a minimal complex dependence among a list independent over \(k\) would express the last entry as a linear combination of the preceding, complex-linearly independent entries.
Each scalar coefficient would lie in \(E_k(L)\) by (11), hence belong to \(k\) by the central case.
This contradicts independence over \(k\), proving (2).
This argument is related to the [ICC case of C496](Yin_C_A0496_v1.md#the-icc-case), but (11) uses only relative inverses and rank limits.

### Passing to a centralizer of finite index

Take an arbitrary \(y\in E_k(L)\cap\mathbb C L\) with finite support \(F\).
Form all differences \(g^{-1}g'\) of elements of \(F\) that lie in \(\mathrm{FC}(L)\) and take all their conjugates.
There are finitely many elements in this list, each with a finite-index centralizer.
Let \(L_0\) be the intersection of those centralizers.
We have
\[
                          \mathrm{FC}(L_0)=L_0\cap\mathrm{FC}(L)
\]
since the \(L\)-orbit is a union of finitely many translates of an \(L_0\)-orbit.
In one entry of the coset representation over \(L_0\), the labels of \(y\) have the form \(s^{-1}g t\) for the fixed representatives \(s,t\).
If two such labels lie in one coset modulo \(\mathrm{FC}(L_0)\), their difference \(t^{-1}g^{-1}g't\) lies in the centre of \(L_0\) by construction.

Group this entry by those cosets and choose one occurring label in each to obtain an expression \(\sum_j x_j c_j\) with the \(x_j\) in distinct cosets and the \(c_j\) finite central group polynomials over \(L_0\).
The entry belongs to \(E_k(L_0)\).
Apply (11) there and then the central case under \(D(L_0)\).
This gives coefficients in \(k\) for every entry, hence for \(y\), proving (1).

### A single prime and a composite modulus

Fix \(p\mid m\) and assume (3).
First, if \(A\equiv I_n\pmod p\) then \(A\) has full rank.
Otherwise a direct sum of \(l\) copies has rank at most \(ln-2\) for \(l\) large enough.
Adding a row and a column increases rank by at most two.
Using the row and column selecting the same first coordinate contradicts (3).
For any square \(A\) with invertible reduction modulo \(p\) take an integral lift \(F\) of the modular inverse.
Then \(AF\) has full rank by the preceding case, so \(A\) has full rank and an affiliated inverse.

More generally, if \(A\) has such a reduction and \(B,C,D\) are compatible integral matrices with
\[
                         D=B A^{-1} C ,
\]
then this equality holds after reduction modulo \(p\), using the modular inverse.
It suffices to check a single entry, taking \(B\) a row, \(C\) a column and \(D\) a scalar group-ring element.
With the preceding lift \(F\), let
\[
               A'=\operatorname{diag}(AF,1),\qquad
               B'=(BF,-D),\qquad C'=\binom{C}{1}.
\]
Full rank of \(AF\) gives invertibility of both factors in the affiliated algebra.
Thus \(B'(A')^{-1}C'=0\), and the bordered matrix in (3) for these blocks has rank equal to the size of \(A'\), by Schur elimination.
Since \(A'\equiv I\), (3) gives \(B'C'\equiv0\pmod p\), as desired.

Now take \(A\) invertible modulo \(m\), with the first condition of the statement also in force.
Suppose \(T=B A^{-1} C\) has finite group support.
The inverse is the relative inverse and belongs to the matrix ring over \(R_{\mathbb Q}(L)\).
Thus \(T\) has rational coefficients.
Let \(d\) be the least positive integer clearing their denominators.
If \(p\mid d\) and \(p\mid m\), then the preceding reduction applied to \(dT=(dB)A^{-1} C\) forces every coefficient of \(dT\) to be a multiple of \(p\), contrary to minimality.
Hence \(d\) is prime to \(m\).

Choose now a lift \(F\) of the inverse modulo the entire \(m\) and put \(I-AF=m Z\) with \(Z\) integral.
We have
\[
                             T-B F C=m B A^{-1} Z C .                             \tag{12}
\]
The right side divided by \(m\) still has finite group support, so the same denominator argument makes its coefficients integral at all primes dividing \(m\).
This gives (5) without a squarefree restriction.

### Change of subgroup

The two conditions pass to every subgroup by the actual inclusions, since an element of a complex subgroup algebra with rational coefficients in the larger group has rational coefficients already in the subgroup.
A nonzero modular product remains nonzero and the matrix ranks are unchanged.

Conversely, let \(L_0\) of finite index \(l\) in \(L\) have the two conditions.
The first passes to \(L\) by the finite-index representation at the start of the argument.
For the second, represent the matrix in (3) over \(L_0\).
The pivot becomes an \(nl\)-square matrix congruent to the identity, and the product of the new lower left and upper right blocks is nonzero modulo \(p\).
Select one entry of this product nonzero modulo \(p\), retaining its row and column together with the whole pivot.
The selected matrix has rank greater than \(nl\) by (3) on \(L_0\).
The full matrix has at least this rank, and division by \(l\) proves (3) on \(L\).

### Sofic groups

For a sofic \(L\) use [Jaikin-Zapirain, Theorem 1.3, p. 470 and Corollary 1.7, p. 471](../literature/pdf/JZ19.pdf#page=7), with the [inspected approximation conventions](../audits/literature/JZ19/Yin_U001.md#rank-and-approximation-definitions).
Theorem 1.3 gives convergence of normalized finite ranks for every complex group-ring matrix along a sofic approximation.
Corollary 1.7 gives equality of ranks after any coefficient field automorphism of \(\mathbb C\).
In the graph calculation after (10) this now works for arbitrary complex coefficients of a finite group polynomial in \(E_{\mathbb Q}(L)\).
Every coefficient is fixed by all automorphisms of \(\mathbb C\), hence rational.
Indeed a nonrational algebraic number can be moved to a different conjugate, and a transcendental one can be translated by one as part of a transcendence basis.
The corresponding field isomorphisms extend to algebraic closures as in the [scalar argument of C7 v10](Yin_C_A0007_v10.md#scalars-in-the-division-closure-on-a-sofic-group).

For (3) work in the finitely generated sofic subgroup on all occurring group labels.
Choose lifts of the finitely many labels to words in a finite generating set and evaluate them on the finite sets in a sofic approximation, of cardinalities \(N\).
We use the left permutation action on columns, obtained from a right action by sending the basis vector at \(x\) to the one at \(xg^{-1}\) for the word \(g\).
For a matrix this has the rank of the right action on rows for the transpose with group labels inverted, with the same scalar coefficients.
In the regular representation the same conversion follows by identifying \(g\) with \(g^{-1}\) on the group basis.
Thus the cited convergence holds in our convention.

Write \(A_N,B_N,C_N\) for the resulting ordinary integral matrices.
For reduction modulo \(p\) denote the ordinary ranks by \(\operatorname{rk}_p\).
Each fixed word equality fails on only \(o(N)\) points, so
\[
             \operatorname{rk}_p(A_N-I)=o(N).
\]
Also \(B_N C_N\) agrees up to rank \(o(N)\) modulo \(p\) with the evaluation of the collected nonzero group-ring element \(B C\bmod p\).
Indeed each replacement of a word by an equal one changes a permutation matrix on \(o(N)\) columns, and there are only finitely many replacements.
If the collected support size modulo \(p\) is \(s\ge1\), all but \(o(N)\) of the columns of the latter evaluation have \(s\) distinct nonzero entries.
Each row meets at most \(s\) columns.
Greedily choosing nonzero columns with disjoint row supports, removing at most \(s^2\) columns at each step, gives
\[
                           \operatorname{rk}_p(B_N C_N)\ge N/s^2-o(N).
\]
Replacing \(A_N\) by the identity modulo \(p\) costs \(o(N)\) in rank and allows Schur elimination.
The finite bordered matrix therefore has rank at least \(nN+N/s^2-o(N)\) modulo \(p\).
Its complex rank is at least as large by the integer minor test.
Divide by \(N\) and use Theorem 1.3 to get (3).

### A bi-ordered quotient with an abelian kernel

Use the [series identification of C567](Yin_C_A0567_v1.md#series-ranks-and-positive-letters) for (4).
For \(k=\mathbb Q,\mathbb C\), the actual division closure \(D_k(L)\) is a division ring, identified over \(k L\) with the ring generated by \(kL\) under division in the ordered series on \(B_0\) with coefficients in the fraction field \(k(K)\).
The series law uses the action and the twisting factors from a fixed choice of lifts.
The comparison is compatible with \(\mathbb Q\subseteq\mathbb C\) because both identifications evaluate the same rational expressions over \(\mathbb Q L\).
The division closures are closed under adjoints by construction, and a nonzero scalar element of a division closure already has an inverse.
Hence \(R_{\mathbb Q}(L)=D_{\mathbb Q}(L)\), and even the rank closure is unchanged since distinct elements have distance one.

A finite group polynomial in \(D_{\mathbb Q}(L)\) has at each quotient degree a coefficient in
\[
                             \mathbb Q(K)\cap\mathbb C K=\mathbb Q K.
\]
To see this intersection clear a nonzero denominator in \(\mathbb Q K\).
On the finite support of the given coefficient this gives a rational linear system with unique complex solution since \(\mathbb C K\) is a domain.
This proves the first condition.

By [C567, (4)](Yin_C_A0567_v1.md#statement) the rank of a rectangular integral matrix after reduction over the ordered series division ring with coefficients in \(\mathbb F_p(K)\) is at most its regular rank.
At regular rank zero the matrix itself vanishes, so the same comparison holds.
In (3) the reduction over that division ring has rank \(n+1\) by Schur elimination, since \(-B C\bmod p\) remains nonzero.
Thus (3) follows.
This explains why the action conditions on the analytic lower bounds in C568 and C572 are not required here.

### Separating the subgroup contributions

Assume (6) and fix an entry of the relation in (7).
After expanding the outer factors, each summand, apart from an integer scalar, has the form
\[
                b(A_i^{-1})_{uv}c
                      =b c\bigl((c^{-1}A_i c)^{-1}\bigr)_{uv}.                   \tag{13}
\]
To justify the inverses and the reduction, put \(K=c^{-1}H_i c\) and choose \(L_j\) as in (6).
Represent \(c^{-1}A_i c\) over \(K_0=K\cap L_j\) by the finite-index construction.
The representing matrix \(A'\) is integral over \(K_0\) and invertible after reduction over \(K_0\), by the same representation applied to the modular inverse.
The group \(K_0\) has both conditions by passage from \(L_j\).
Hence \(A'\) has full regular rank.
The original matrix has full rank by finite-index scaling and the actual subgroup inclusions.
This justifies (13).

Read the first coset column of the inverse, using [C581, (12)](Yin_C_A0581_v1.md#commensurate-subgroups-and-cyclic-coefficients).
It expresses (13) as a sum of elements \(b c s\,x\), with \(s\) a coset representative of \(K/K_0\) and \(x\) an entry of \((A')^{-1}\) over \(U_{K_0}\subseteq U_{L_j}\).
The identical formula holds for the respective modular inverse entries by finite-index representation over \(\mathbb Z/m\mathbb Z\).

For each \(j\) group the terms on equal left cosets of \(L_j\), writing the result \(g f\) for one representative \(g\).
An adjustment of representative multiplies the coefficient on the left by an element of \(L_j\).
Thus \(f\) is a sum of integral left multiples of entries of the indicated inverses.
It has the form \(B' P^{-1} C'\) over \(L_j\) with a block diagonal integral pivot \(P\) invertible modulo \(m\), by putting the inverse entries in separate blocks and selecting them by rows and columns.
Its formal modular expression gives the corresponding combined terms over \(\mathbb Z/m\mathbb Z\).

The summed relation has the finite group-ring right side \(D\) entrywise.
Since the \(L_j\) have pairwise finite intersection, [C581, (2)](Yin_C_A0581_v1.md#affiliated-sums) forces every such \(f\) to have finite group support in \(L_j\).
Apply (5) there.
All combined coefficients now have rational entries with denominators prime to \(m\).
Reducing the finite equality coefficientwise proves (7).
This proof separates only the chosen \(L_j\), without imposing pairwise conditions on the subgroups \(K_0\) inside a single \(L_j\).

### Consequence for the error powers

If the subgroups in (6) themselves have the two conditions and are pairwise commensurate or of finite intersection, intersect the members of each commensurability class.
These intersections have finite index in their respective members and inherit both conditions.
Distinct intersections have finite intersection, giving the required \(L_j\).

For the last assertion of the statement take
\[
                        Y_l=Y\sum_{j=0}^{l-1}Z^j,\qquad A=XY_l=I-Z^l.
\]
Then \(\bar A=I\) and \(\bar Y_l=\bar Y\).
If (6) held for the specified list, the preceding argument would give the affiliated inverse of \(A\).
Since \(X(Y_l A^{-1})=I\), finiteness of the square matrix algebra gives \(Y_l A^{-1} X=I\), by equality of the two support traces of \(X\).
Now (7) would give \(\bar Y\bar X=I\), a contradiction.
In particular the support of such a power cannot lie in a normal sofic subgroup or in a normal subgroup satisfying (4).
The argument imposes no general growth rate on these supports and leaves the unrestricted determinant-class and rank questions open.

## Current assessment

[Selected decision](#decision-reviewed-rank-closure-coefficients)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-14T08:34 |
| status | open |
| reason | The coefficient and tensor assertions, prime rank criterion, two classes of groups and modular conclusions await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equations (1)–(7), the field and intersection hypotheses, both example classes, extension and subgroup operations, and the restriction on powers. |
| argument | [Argument](#argument) | Whole argument including (8)–(13), the central polynomial, the bounded number of large rows, translated kernels, finite-index reduction and both characteristic comparisons. |
| dependency | [C417](Yin_C_A0417_v1.md#decision-reviewed-rank-filtrations) | Rank continuity of relative inverses in finite sizes. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#decision-reviewed-subgroup-division-criterion) | Affiliated subgroup inclusions and support calculations. |
| dependency | [C382 v2](Yin_C_A0382_v2.md#decision-reviewed-tower-boundaries) | Finite-index matrix representation also for nonnormal subgroups. |
| dependency | [C516](Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Graph of a regular expression, positive singular value comparison and algebraic scalar extension. |
| dependency | [C469](Yin_C_A0469_v1.md#decision-reviewed-kernel-arithmetic) | Galois invariance of algebraic ranks under the integral determinant bound. |
| dependency | [C581](Yin_C_A0581_v1.md#decision-reviewed-coset-sums) | Affiliated finite-index column decomposition and finite support after grouping over subgroups of pairwise finite intersection. |
| dependency | [C567](Yin_C_A0567_v1.md#decision-reviewed-quotient-divisibility) | Analytic and ordered series ranks, compatibility of the division closures and comparison with rank modulo a prime. |
| dependency | [JZ19, Theorem 1.3 and Corollary 1.7](../audits/literature/JZ19/Yin_U001.md#rank-and-approximation-definitions) | Complex sofic rank approximation and invariance under coefficient embeddings, checked also on printed pp. 470–471. |
| dependency | [Hun74, II.2.1](../literature/pdf/Hun74.pdf#page=102) | Finitely generated abelian groups on printed p. 76 for the central support subgroup. |
| support | [C7 v10](Yin_C_A0007_v10.md#decision-boundary-field) | Scalar recovery from the ranks of graph equations and the fixed field argument. |
| support | [C488](Yin_C_A0488_v1.md#decision-reviewed-one-parameter) | Small integer polynomial by counting, modified for a central Laurent polynomial in (8). |
| support | [C496](Yin_C_A0496_v1.md#decision-reviewed-coordinate-fields) | Comparison with the ICC argument using a division ring. |

### Decision reviewed-rank-closure-coefficients

| Field | Value |
| --- | --- |
| date | 2026-12-14T08:46 |
| status | proved |
| reason | The central polynomial argument applies to the graph approximation over one number field at a time. Translation and passage to a finite index centralizer recover all coefficients. The bordered matrix criterion then gives the reductions on the stated classes of subgroups. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equations (1)–(7), the field and intersection hypotheses, both example classes, extension and subgroup operations, and the restriction on powers. |
| argument | [Argument](#argument) | Whole argument including (8)–(13), the central polynomial, the bounded number of large rows, translated kernels, finite-index reduction and both characteristic comparisons. |
| dependency | [C417](Yin_C_A0417_v1.md#decision-reviewed-rank-filtrations) | Rank continuity of relative inverses in finite sizes. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#decision-reviewed-subgroup-division-criterion) | Affiliated subgroup inclusions and support calculations. |
| dependency | [C382 v2](Yin_C_A0382_v2.md#decision-reviewed-tower-boundaries) | Finite-index matrix representation also for nonnormal subgroups. |
| dependency | [C516](Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Graph of a regular expression, positive singular value comparison and algebraic scalar extension. |
| dependency | [C469](Yin_C_A0469_v1.md#decision-reviewed-kernel-arithmetic) | Galois invariance of algebraic ranks under the integral determinant bound. |
| dependency | [C581](Yin_C_A0581_v1.md#decision-reviewed-coset-sums) | Affiliated finite-index column decomposition and finite support after grouping over subgroups of pairwise finite intersection. |
| dependency | [C567](Yin_C_A0567_v1.md#decision-reviewed-quotient-divisibility) | Analytic and ordered series ranks, compatibility of the division closures and comparison with rank modulo a prime. |
| dependency | [JZ19, Theorem 1.3 and Corollary 1.7](../audits/literature/JZ19/Yin_U001.md#rank-and-approximation-definitions) | Complex sofic rank approximation and invariance under coefficient embeddings, checked also on printed pp. 470–471. |
| dependency | [Hun74, II.2.1](../literature/pdf/Hun74.pdf#page=102) | Finitely generated abelian groups on printed p. 76 for the central support subgroup. |
| support | [C7 v10](Yin_C_A0007_v10.md#decision-boundary-field) | Scalar recovery from the ranks of graph equations and the fixed field argument. |
| support | [C488](Yin_C_A0488_v1.md#decision-reviewed-one-parameter) | Small integer polynomial by counting, modified for a central Laurent polynomial in (8). |
| support | [C496](Yin_C_A0496_v1.md#decision-reviewed-coordinate-fields) | Comparison with the ICC argument using a division ring. |
| support | [Hun74](../literature/pdf/Hun74.pdf#page=286) | V, Theorem 3.8 and VI, Corollary 1.3 and Definition 1.4 for extension of field embeddings, as checked in R527. |
| review | [Independent finding R527](../audits/reviews/Yin_R_A0527_v1.md#finding) | Entire argument including the field, tensor product, rank comparisons, prime powers, finite index operations and the two examples. |
