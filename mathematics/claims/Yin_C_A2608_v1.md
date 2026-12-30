---
author: Yin
---

# Independent translates of all unitary powers at every odd prime with a divergent logarithm

I developed this project deduction for Yin on 30 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#central-obstruction-and-key-open-points).
The [four-phase powers](Yin_C_A2207_v1.md#four-conjugations) can have a divergent sum of positive dyadic traces even with [congruences on every integral function of the unitary](Yin_C_A2209_v1.md#four-phases-and-the-usual-sum-trace).
Here we test relations among the columns of the powers with coefficients in the group ring of the original group and the first three phases.
The tree boundary in [C1417](Yin_C_A1417_v1.md#traces-and-the-part-on-the-tree) retains an entire copy of the input spectrum on its Hilbert kernel.
On finite columns the outermost edges instead give a free polynomial module over every coefficient ring considered below.

## Statement

### From one matrix to four phases

For a discrete group use left convolution, the group trace summed on matrix diagonals, denoted by \(\mathrm t\), and
\[
   \mathcal P(T)=\int_{(0,\infty)}\log s\,d\mu_{|T|}(s),
   \qquad \mathcal P(0)=0.
\]
Here \(\mu\) is the spectral measure for this trace.
Use \(\|\cdot\|_1\) for the total absolute coefficient sum over all entries.
Injectivity without a specified module refers to the regular Hilbert space.

Let \(G\) be finitely generated, \(T\in M_m(\mathbb ZG)\) injective, \(m\ge1\), and \(r=\|T\|_1\).
Let \(F\) be free on \(a,b\), and embed \(G\times F\) in a group \(J\).
One can take \(J=G\times F\).
Optionally specify six elements of \(J\) to be included in the support of the sparse matrix below.
Set
\[
  \partial=(a-1,b-1),\qquad
  H=I_2\otimes T^*T+(\partial^*\partial)\otimes I_m,\qquad
  h=\|H\|_1\le 2r^2+16m .
\]
The two group factors commute in \(\mathbb Z[G\times F]\).

The [construction below](#sparse-equations-and-their-exact-cost) gives an injective \(A\in M_k(\mathbb ZJ)\) with at most three signed terms per row and per column, counting multiplicity.
With \(b_0=6\) for the optional list and \(b_0=0\) otherwise, \(k\) is the least power of two strictly larger than \(2m+2h+b_0\).
In particular
\[
 \begin{aligned}
 k&\le 2(34m+4r^2+6),\qquad \|A\|_1\le3k,\\
 \mathcal P(A)&=\mathcal P(H)=2\mathcal P(T)+E,\\
 m\log(4-2\sqrt3)&\le E\le m\log(r^2+8).
 \end{aligned}                                                       \tag{1}
\]
All logarithmic comparisons allow divergence.

Write
\[
 K=J\times\langle z_1,z_2,z_3\rangle,\qquad
 \Lambda=K\times\langle z_4\rangle=J\times\mathbb Z^4,
 \qquad n=128k .
\]
The four new letters generate independent infinite cyclic factors.
Take the [unitary \(U\) and slot inclusion \(V\)](#the-slot-columns-and-the-last-phase) defined below, of sizes \(n\)-by-\(n\) and \(n\)-by-\(k\), respectively.
Then \(4096U\) and \(V\) are integral over \(\Lambda\), \(I-U\) is injective and
\[
 \begin{aligned}
  \mathrm t(U^l)&>\mathrm t(U^{dl})>0
                    &&(l\ge1,\ d\ge2),\qquad
            \lim_{l\rightarrow\infty}\mathrm t(U^l)=0,\\
  S(U)&:=\sum_{j\ge0}\mathrm t(U^{2^j})
       \asymp k(1+\log4)-2\mathcal P(T)-E,\\
  -\mathcal P(I-U)&=-32\mathcal P(A/4)+384k\log2 .
 \end{aligned}                                                       \tag{2}
\]
The comparison constants are absolute and effective.

### Finite columns over rings

Let \(R\) be any nonzero commutative ring with identity.
All group-ring columns have finite support and the sums below have only finitely many nonzero inputs.
The following properties hold simultaneously.

1. With \(xt=Hx\), the columns \((R[G\times F])^{2m}\) form a free right module over \(R[G][t]\) with central indeterminate \(t\).
   Every monic polynomial in \(t\) acts injectively on this module, and both \(A\) and \(A^*\) act injectively on \((RJ)^k\).
2. If \(2\) is a unit in \(R\), the right \(RK\)-linear map
   \[
        \bigoplus_{j\in\mathbb Z}(RK)^n\longrightarrow (R\Lambda)^n,
        \qquad (x_j)\longmapsto\sum_j U^j x_j                        \tag{3}
   \]
   is injective.
   Also \(f(U)\) acts injectively on \((R\Lambda)^n\) for every Laurent polynomial \(f\) whose coefficients generate \(R\) as an ideal.
   This includes every nonzero scalar Laurent polynomial over a field of odd characteristic, and every polynomial nonzero modulo \(p\) over \(R=\mathbb Z/p^e\mathbb Z\) with \(p\) odd and \(e\ge1\).
3. Put \(L=1024\) and \(Z=L(2I-U-U^*)\).
   The columns of \(Z^jV\) are integral for every \(j\ge0\).
   For every \(R\), including \(\mathbb Z/2^e\mathbb Z\) for every \(e\ge1\), the right \(RK\)-linear map
   \[
        \bigoplus_{j\ge0}(RK)^k\longrightarrow (R\Lambda)^n,
        \qquad (x_j)\longmapsto\sum_j (Z^j V)x_j                     \tag{4}
   \]
   is injective, with the integral products formed before changing coefficients.
   For every finite subset of the indexed family of columns in (4) and their right translates by \(K\), all Smith factors in the ordinary integer coordinate lattice are one.
   In (3) after clearing powers of two the Smith factors are powers of two.

In (3) and (4) the independent coefficients include every original group letter but omit \(z_4\).
In fact (3) with \(R\Lambda\) in the domain would always have the relation \(x_0=-Ue_i,\ x_1=e_i\) for a coordinate vector \(e_i\).
There is no assertion that \(U\) can be reduced at two.

### A single divergent example

There is a choice of one finitely generated \(J\) with torsion, all nonidentity torsion elements of order two, and one input of fixed size for which
\[
              \mathcal P(A)=\mathcal P(I-U)=-\infty,\qquad S(U)=\infty .
\]
Together with (3) and (4) this example has the following simultaneous trace properties.
Set
\[
       \mathcal B=\mathbb Z[LU,LU^*],\qquad
       \mathcal D=W^*(U)\cap M_n(\mathbb Z\Lambda).
\]
Then \(8\mathcal B\subseteq\mathcal D\subseteq\mathcal B\), where the first set consists of additive multiples.
For every square matrix \(Y\) over \(\mathcal B\), summing the trace also on its outer diagonal, the numbers \(a_l=\mathrm t(Y^l)\) are integers and
\[
          a_{pl}\equiv a_l\pmod{p^{1+v_p(l)}}
                      \qquad(p\text{ prime},\ l\ge1).                 \tag{5}
\]
This covers all matrices over the integral bounded measurable functions of \(U\).
It makes no congruence assertion on arbitrary matrices over the surrounding group ring.

### The two torsion-free questions

Consider the family above on finitely generated torsion-free \(G\), with \(J\) a torsion-free quotient of the six-generator group \(P_0\) of [C1359 v2](Yin_C_A1359_v2.md#one-presentation-and-its-quotients) containing \(G\times F\).
Use the six generating images for the optional list.
Thus the support of \(A\) generates \(J\), and every homomorphism from \(J\) into any member of [the class \(\mathcal X\)](Yin_C_A1359_v2.md#target-groups) is trivial.
This last restriction concerns \(J\) before adjoining the four phases.

* Individual finiteness of \(\mathcal P\) for all square integral matrices on all torsion-free groups is equivalent to \(S(U)<\infty\) for each member of this family.
* Uniform finite lower bounds in the size and total absolute coefficient sum on all torsion-free groups are equivalent to an upper bound on \(S(U)\) in terms of \(k\) on this family.
  For this equivalence one may even fix \(J=P_{\rm fp}\) of [C1359 v2](Yin_C_A1359_v2.md#applying-the-tests).
  Effective bounds transfer in both directions.

If complex strong Atiyah for torsion-free groups fails, this family contains a torsion-free example with \(S(U)=\infty\).
Neither torsion-free question is decided here.

## Argument

### Two roles of the tree boundary

Use the deterministic operator of [C1417, before erasing equations](Yin_C_A1417_v1.md#traces-and-the-part-on-the-tree), on the two types of edges \(f\rightarrow af\) and \(f\rightarrow bf\) of the tree of \(F\).
Its Gram matrix is \(H\).
The vertex operator \(\partial\partial^*\) is bounded below by \(4-2\sqrt3\) and above by \(8\).
The lower bound is the adjacency estimate there, and the upper bound follows from \(\|a-1\|,\|b-1\|\le2\).
Consequently \(\partial\) is onto and its kernel projection has trace \(2-1=1\).
On the orthogonal complement of this kernel, \(\partial^*\partial\) has the same bounds by polar decomposition.

In the product trace, the kernel of \(\partial\) contributes exactly the spectral measure of \(T^*T\) to \(H\).
The remaining summand has trace \(m\), with spectrum between \(4-2\sqrt3\) and \(r^2+8\) since \(\|T\|\le r\).
This gives injectivity and the asserted logarithm of \(H\) in (1).
The coefficient bound follows from submultiplicativity of the total coefficient sum, using \(\|\partial\|_1=4\).

For finite columns, root the tree at the identity and number its edges by the distance from the root to the farther endpoint.
View a column as finitely many edge values in \((RG)^m\), with the original edge orientations retained.
For a nonzero column \(x\) let \(l\) be its largest occupied level.
At the farther endpoint of an edge at level \(l\), the boundary \(\partial x\) equals its signed coefficient.
At every vertex at distance \(l+1\) this boundary vanishes.
Hence on the three children of that edge the coefficients of \(Hx\) are the three signed copies of its coefficient in \(x\).
The term \(I_2\otimes T^*T\) leaves each edge fixed and there are no contributions beyond level \(l+1\).
In particular \(H\) raises the largest occupied level by exactly one over every \(R\).

Left multiplication by \(H\) commutes with the right \(RG\)-action, so \(xt=Hx\) defines the stated action of \(R[G][t]\).
At level one retain all coordinate vectors, one for each edge and matrix coordinate.
At each later level omit one child of every preceding edge for each matrix coordinate and retain the other two.
On consecutive level spaces the map induced by \(H\) followed by projection onto the omitted coordinates is a signed coordinate bijection.
Thus the images of a basis on the preceding level form a basis on the new level together with the retained singletons there.
Inductively the highest-level parts of the \(H^j e\) of each given level, \(e\) retained and \(j\ge0\), form a basis at that level.
Eliminating levels from the top proves spanning and independence over \(RG\) for the full family of \(H^j e\).
The retained vectors therefore give a free polynomial basis over \(R[G][t]\), with no equivariance of the basis under \(F\) required.
The leading power also proves injectivity for every monic polynomial.
This basis depends on the root and the choice of children.

### Sparse equations and their exact cost

In passing to \(J\), decompose into right cosets of \(G\times F\).
Left multiplication by \(H\) acts identically on each copy after right translation, both on Hilbert space and on finite columns.
The identity coset gives the original regular spectral measure.

Here are explicit counts for the [copy and partial sum construction of C2206](Yin_C_A2206_v1.md#reduction-and-the-restriction-to-injective-inputs).
Split the coefficients of \(H\) into \(h\) signed occurrences of group elements.
For each original variable \(x_i\) and its \(q_i\) occurrences use a chain of \(q_i\) new variables with defining equations
\[
             y_{i,1}=x_i,\qquad y_{i,j}=y_{i,j-1}\quad(2\le j\le q_i).
\]
Assign a different copy to each occurrence.
For each row, order its terms and take one new partial sum per term, starting at zero and adding the signed group translate of the assigned copy.
Use the final sum as the output in that row.
Every row and column of \(H\) has an occurrence, since \(H\) is selfadjoint and injective.
Include all defining equations with coefficient \(+1\) on the newly defined variable.
There are \(2m\) outputs and \(2h\) defining equations.
A copy occurs in its own defining equation, possibly the next, and exactly one addition.
A partial sum occurs at most twice and each original variable once.
Each equation has at most three terms.

With outputs first and original variables first the matrix is
\[
      A_0=\begin{pmatrix}0&C\\ B&D\end{pmatrix},
      \qquad -CD^{-1}B=H .
\]
Indeed \(D\) is lower unitriangular in order of definition and solving its rows evaluates the outputs at \(Hx\).
In particular \(D^{-1}\) is integral and
\[
 \begin{pmatrix}I&-CD^{-1}\\0&I\end{pmatrix}
 A_0
 \begin{pmatrix}I&0\\-D^{-1}B&I\end{pmatrix}
   =\begin{pmatrix}H&0\\0&D\end{pmatrix}.                            \tag{6}
\]
Both shears and their inverses are integral.
The same is true of their adjoints.
This proves regular injectivity of \(A_0\) and finite column injectivity of \(A_0,A_0^*\) over all \(R\), since \(H=H^*\).

Use [bounded determinant multiplicativity](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) and the [triangular determinant formula](../audits/literature/HS07/Yin_U001.md#block-trace-weights) on (6).
The finite matrix von Neumann algebra has a faithful normal tracial state after dividing by its order.
Raising determinants to that order recovers the summed trace.
The triangular factors and \(D\) have determinant one, with lower triangular blocks handled by adjoints.
All factors are injective, so the ordinary determinant logarithms are the omitted-zero logarithms here, including when a determinant vanishes.
This gives \(\mathcal P(A_0)=\mathcal P(H)\).
I use the accepted bounded inputs with the recorded inspections of the selected product proof and of HS07 Proposition 2.24, without a new source audit.

Append the \(b_0\) one-by-one group units as separate diagonal blocks.
Then pad by the identity to the indicated \(k\), reserving at least one last identity coordinate.
Each appended coordinate contributes one signed term and zero logarithm, and both it and its adjoint are units over every \(R\).
This proves (1), including \(k\le2(2m+2h+b_0)\), and the assertions about \(A,A^*\).

### The slot columns and the last phase

Use the [two slot partitions of C2206](Yin_C_A2206_v1.md#two-partitions-of-the-same-coordinates).
Allocate two slots to each occurrence of a signed group term in \(A\), recording its row, column and signed group element.
Fill the remaining slots in cancelling pairs \(1,-1\) with the same row and column.
The deficits to eight slots for every row and every column are even and nonnegative, with equal totals.
The last identity coordinate uses two positive slots and three cancelling pairs all to itself.
This balances its row and column, leaving the other deficits matched independently.

Write \(v,w\) for the \(8k\)-by-\(k\) matrices having respectively the signed group element in the indicated column and \(1\) in the indicated row label of each slot, with zeros elsewhere.
Thus
\[
 v^*v=w^*w=8I,\qquad w^*v=2A,\qquad
 P=vv^*/8,\quad Q=ww^*/8,\quad X=P+Q-I.
\]
Use the [recursion of C2207](Yin_C_A2207_v1.md#four-conjugations)
\[
 \begin{aligned}
 R_1&=\begin{pmatrix}P-Q&X\\ X&P-Q\end{pmatrix},&
 R_i'&=\operatorname{diag}(I,z_iI)\,R_i\,\operatorname{diag}(I,z_i^{-1}I)
                                                  &&(1\le i\le4),\\
 R_{i+1}&=\tfrac12\begin{pmatrix}
        R_i+R_i'&R_i-R_i'\\ R_i-R_i'&R_i+R_i'
          \end{pmatrix} &&&&(1\le i<4).
 \end{aligned}
\]
The \(R_i\) are selfadjoint involutions and \(U=R_4R_4'\) is unitary.
The denominator of \(R_4\) divides \(8\cdot2^3\), giving the asserted denominator for \(U\).
Write \(Y_i\) for the common off-diagonal block of \(R_i\) and \(F_i=2-z_i-z_i^{-1}\).
We have \(Y_1=X\), \(Y_{i+1}=(R_i-R_i')/2\), and \((R_i-R_i')^2=F_i(I_2\otimes Y_i^2)\).
Hence
\[
     Y_4^2=4^{-3}F_1F_2F_3(I_8\otimes X^2),\qquad
     Z=F_1F_2F_3F_4(I_{16}\otimes 16X^2),                            \tag{7}
\]
using \(2I-U-U^*=(R_4-R_4')^2\).
Place \(v\) in the first of the sixteen row blocks of (7), with zeros in the other fifteen, to define \(V\).

The hypotheses of [C2207 (1)–(3)](Yin_C_A2207_v1.md#a-single-sequence) hold by the term counts and the slot construction.
The nullity of \(A\) is zero.
The row and column bounds give \(\|A/4\|\le3/4\), so the logarithmic moment there at exponent one equals \(-\mathcal P(A/4)\).
Since \(\mathcal P(A/4)=\mathcal P(A)-k\log4\), (1) gives (2).

### Independence over the coefficient rings

First assume \(2\) invertible in \(R\).
The involution on integral labels in all the identities uses inversion of group elements and transposition, and the identities with dyadic coefficients specialize over \(R\).
If \(Xx=0\) on a finite column, then \(x=Px+Qx\).
Applying \(Q\) and \(P\) gives \(QPx=PQx=0\).
Applying \(w^*\) to the first zero product and \(v^*\) to the second gives
\[
                  Av^*x=0,\qquad A^*w^*x=0
\]
by the slot identities and invertibility of \(4\).
The finite column injections proved using (6) imply \(v^*x=w^*x=0\), hence \(x=0\).
This also holds over \(RK\) by comparison in the first three phase variables.
Each \(F_i\) acts injectively by its unit highest Laurent coefficient in its own variable.
Equation (7) now gives injectivity of \(Y_4\) on finite columns over \(RK\).

Expand at \(y=z_4-1=0\) in the central variable \(y\).
The map from Laurent polynomials in \(z_4\) to power series in \(y\) is injective even with zero divisors, by clearing negative exponents and using the polynomial change of variable.
We have
\[
     U-I=yR_4\begin{pmatrix}0&-z_4^{-1}Y_4\\Y_4&0\end{pmatrix},
     \qquad D_1=[y](U-I)=R_4\begin{pmatrix}0&-Y_4\\Y_4&0\end{pmatrix}.
\]
Thus \(D_1\) is injective on finite columns since \(R_4^2=I\).
Multiply a proposed relation in (3) by a power of \(U\) to clear negative exponents.
Changing from powers of \(U\) to powers of \(U-I\) acts on the finite list of input columns by a unitriangular binomial transformation.
If the first nonzero transformed input is \(x'_d\), the coefficient of \(y^d\) in the output is \(D_1^d x'_d\ne0\).
This proves (3).

For a field of characteristic different from two and any nonzero Laurent polynomial \(f\), clear negative powers of its variable.
Write \(c_d\) for the first nonzero coefficient of \(f(1+y)\), at degree \(d\).
If \(x\) is a nonzero column over the whole \(R\Lambda\) with first nonzero coefficient \(x_l\) at degree \(l\) in \(y\), the coefficient at degree \(d+l\) in \(f(U)x\) is \(c_dD_1^d x_l\ne0\).
For a general commutative \(R\) with \(2\) invertible, assume the coefficients of \(f\) generate the unit ideal.
Restrict the input to any finite set of ordinary coordinates and keep every output coordinate reached by their images.
Modulo each maximal ideal the resulting finite matrix has full column rank by the field case, since \(f\) stays nonzero.
The maximal minors therefore generate the unit ideal.
Taking a linear combination of the adjugates on the corresponding row selections gives a left inverse on this finite input.
This proves the assertion for \(f\) on all finite columns.

For (4) first compute over the rationals.
The identities \(Xv=Qv=wA/4\) and \(Xw=Pw=vA^*/4\) imply \(16X^2v=v A^*A\).
In particular
\[
             Z^j V= V(F_1F_2F_3F_4)^j(A^*A)^j                        \tag{8}
\]
is integral.
In every coefficient ring \(V\) acts injectively because each column has unit entries in its own disjoint slots.
At the largest occupied index \(j\) in (4), the coefficient at \(z_4^j\) is
\[
                (-1)^j V(F_1F_2F_3)^j(A^*A)^j x_j\ne0
\]
by the two finite column injections for \(A,A^*\).
The integral right hand side of (8) makes this argument valid also in characteristic two and modulo every power of two.

For any finite subset of the indexed columns and \(K\)-translates in (4), the ordinary integer coordinate matrix thus has full column rank modulo every prime.
Its maximal minors have greatest common divisor one, giving all Smith factors one.
For (3) clearing the dyadic denominators preserves full rank modulo every odd prime, yielding the stated powers of two.
This controls the lattice indices of the indicated columns in their rational spans.
It gives no bound on the real norms of the inverses on those spans.

### Divergence together with the congruences

Use the scalar \(T=x^*x\) on \(\Gamma\) from [C1114](Yin_C_A1114_v1.md#statement), extending it by the subgroup inclusion to \(G=\Gamma\times C_2\), and take \(J=G\times F\) with no extra list.
The extension preserves its spectral measure by right cosets and ensures the presence of torsion.
Every nonidentity torsion element of \(J\) has order two by the restriction on finite subgroups of \(\Gamma\) and torsion-freeness of \(F\).
This is one finitely generated group.
The injective input satisfies \(\mathcal P(T)=-\infty\), so (1) and (2) give all the asserted divergences.

We verify that the [scalar slot argument of C2209](Yin_C_A2209_v1.md#why-a-finite-function-is-laurent) and its [divisibility calculation](Yin_C_A2209_v1.md#reading-the-divisibility-from-one-column) still apply after adding the tree.
The last eight slots involve only one identity coordinate, with \(v,w\) there given by signs and ones and overlap two.
They are separated from all other slots for both projections, and their copies remain reducing throughout the recursion.
By [C2207 (6)](Yin_C_A2207_v1.md#four-conjugations), the summed law of \(16X^2\) is twice the law of \(A^*A\) plus \(6k\) copies of the point \(16\).
Thus the [spectral calculation of C2209](Yin_C_A2209_v1.md#choice-of-the-input-and-spectral-variables) applies to (7).
Indeed \(A\) is injective, the \(F_i\) are independent with laws equivalent to Lebesgue measure on \([0,4]\), and the point \(16\) supplies the entire interval \([0,4L]\) for \(Z\).
Conjugation by \(R_4\) exchanges \(U\) and \(U^*\), giving a law equivalent to Haar measure on the circle.

In the separated slots, \(X^2\) acts by one on the orthogonal complement of the two slot columns and by \(1/16\) on the sign column.
These are exactly the compressions used in C2209.
The first makes each bounded measurable function of \(U\) with finite group support a Laurent polynomial in \(U\), by the overlapping intervals in C2209 (6).
In the second, the two diagonal evaluations at the last phase distinguish the extreme exponents \(j,-j\) by the factor \((F_1F_2F_3/L)^j\) for \(j>0\).
The divisibility argument there therefore makes each Laurent coefficient at \(i\) a multiple of \(L^{|i|}\) in \(\mathbb Z\) for an integral function.
This gives \(\mathcal D\subseteq\mathcal B\).
For the opposite inclusion up to eight, the same calculation uses \(16X^2v=vA^*A\), \(16X^2w=wAA^*\) and \(32PQ,32QP\) integral.
In the telescoping expansion of \(I-X^{2j}\) the term \(X^{2i}(P+Q-PQ-QP)\) has denominator dividing \(32\cdot16^i\) for \(0\le i<j\).
Consequently \(2Z^j\) is integral by (7).
Now \(4LU\) is integral and
\[
                  (LU)^2-(2LI-Z)LU+L^2 I=0.
\]
Reducing powers by this identity, taking adjoints and using \(LU\cdot LU^*=L^2 I\) proves \(8\mathcal B\subseteq\mathcal D\).

For (5) use the [moment argument of C2209](Yin_C_A2209_v1.md#paying-for-the-powers-of-two) with four phases and inner trace of mass \(n\).
The exact moments used in its companion matrix are \(m_0=n\) and, for \(j\ge1\),
\[
         m_j=\tfrac12\mathrm t(Z^j)
             =16\binom{2j}{j}^{\!4}
                 \big(\mathrm t((A^*A)^j)+3k\,16^j\big).
\]
This follows from (7), the law of \(16X^2\) and the constant coefficient of \(F_i^j\).
The [primitive cycle count of C2208](Yin_C_A2208_v1.md#prime-powers-for-the-two-blocks) gives the full congruence (5) on the central binomial coefficients from the infinite cyclic group.
It gives the same congruence on \(\mathrm t((A^*A)^j)\) at odd primes and divisibility of the difference at two by \(2^{v_2(j)}\).
Here \(A^*A\) is integral and all nonidentity torsion has order two.
The factor \(16\) already covers the missing power, so the integers \(m_j\) satisfy (5) at all primes.

With \(\Phi(t^j)=m_j\) extended linearly, apply the [matrix cycle argument of C2208](Yin_C_A2208_v1.md#all-matrices-and-the-two-formal-series) to the ordinary power traces \(Q_j(t)\) of the matrix
\[
                         \begin{pmatrix}2L-t&-L^2\\1&0\end{pmatrix}.
\]
A monomial \(c t^d\) repeated \(a\) times contributes \(c^a m_{ad}\) before the rotation count, with \(m_0\) used for constants.
Thus \(\Phi(Q_j)\) satisfies (5).
The quadratic identity gives \(Q_j(Z)=(LU)^j+(LU^*)^j\) and \(Q_j(0)=2L^j\).
Since \(m_0=n\) instead of \(n/2\), conjugacy yields
\[
               \Phi(Q_j)=\mathrm t((LU)^j)+nL^j .
\]
Subtract the integer sequence \(nL^j\), which satisfies (5).
The adjoint powers have the same traces.
Every mixed monomial reduces to an integer times one pure power or a scalar, so its repeated traces also satisfy (5).
The same rotation count for matrices with these monomials as terms proves (5) throughout \(\mathcal B\).
This verifies the use of C2209 on the changed input, with no congruence required of the original group letters at two.

### Transfer on torsion-free groups

For any finitely generated torsion-free \(G\), [C1359 v2](Yin_C_A1359_v2.md#one-presentation-and-its-quotients) applied to \(G\times F\) supplies \(J=P(G\times F)\) in the stated family.
The six images generate the quotient and are included as separate blocks of \(A\).
The two implications now have different inputs.

Suppose first that the full torsion-free lower bound holds, individually or uniformly.
Apply it to \(A\) on \(J\).
Writing \(c,C>0\) for the lower and upper comparison constants in (2), we have
\[
          S(U)\le C\big(k(1+\log4)-\mathcal P(A)\big).
\]
This proves convergence in the individual case, and an upper bound depending on \(k\) in the uniform case since \(\|A\|_1\le3k\).

Conversely, from a finite sum we get
\[
      2\mathcal P(T)
          \ge k(1+\log4)-m\log(r^2+8)-S(U)/c .                        \tag{9}
\]
This gives individual finiteness on every injective input over a finitely generated torsion-free group.
By [C1397, part 1 with trivial finite subgroup](Yin_C_A1397_v1.md#statement), testing injective positive Gram matrices even on two-generator torsion-free groups suffices for individual finiteness including singular inputs.
For a bound \(S(U)\le M(k)\), (9) gives a uniform lower bound on injective inputs at bounded \(m,r\), taking the maximum of \(M\) up to the size in (1).

In fact for uniformity take the universal finitely presented torsion-free group \(G_*\) used in [C1359 v2](Yin_C_A1359_v2.md#applying-the-tests).
Since \(G_*\times F\) is itself finitely presented and torsion-free it embeds in \(G_*\), hence in \(P_{\rm fp}=P(G_*)\).
A bound tested just on this fixed \(J=P_{\rm fp}\) therefore gives the same estimate (9) for every injective \(T\) on \(G_*\).
By [C1397, part 3](Yin_C_A1397_v1.md#statement) this suffices for the unrestricted torsion-free uniform question.
Indeed a failure of complex strong Atiyah on finitely presented torsion-free groups would already give an injective divergent matrix on \(G_*\), contradicting the estimate.
Otherwise the two infima in C1397 (2) agree at the same size and coefficient bounds, which preserves effectiveness.
This argument about infima gives no single-group test here for individual finiteness on arbitrary torsion-free groups.

Finally, if some torsion-free group violates complex strong Atiyah, [C1114](Yin_C_A1114_v1.md#statement) supplies a finitely generated torsion-free group and an injective integral matrix with divergent logarithm.
Applying (1)–(2) and the quotient construction gives the conditional conclusion.
The regular action missing in the [abstract frame example of C1894](Yin_C_A1894_v1.md#statement) is present throughout the construction.
The obstruction concerns the indicated modular relations.
It leaves open the use of torsion-freeness to control real Gram matrices or interactions with additional translates in the fourth direction.

## Current assessment

[Selected decision](#decision-reviewed-translated-columns)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T21:02 |
| status | open |
| reason | The argument for the simultaneous column tests, divergence and the two reductions awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Polynomial freeness, independence of translates over rings, quantitative transfer, congruences at one divergent example and the torsion-free tests. |
| argument | [Argument](#argument) | Tree levels, exact sparse elimination, the last phase, integral columns, the scalar slot, prime powers and the two reductions. |
| dependency | [C1417](Yin_C_A1417_v1.md#decision-reviewed-tree-erasure) | Deterministic tree summands, trace of the boundary kernel and spectral gap before erasures. |
| dependency | [FK52 U001](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Bounded product formula including zero determinant for (6). |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#block-trace-weights) | Unitriangular determinants and conversion to summed traces in (6). |
| dependency | [C2206](Yin_C_A2206_v1.md#decision-reviewed-orthogonal-rows) | Signed occurrence equations, slot partitions and overlap, with explicit counts and an isolated last coordinate here. |
| dependency | [C2207](Yin_C_A2207_v1.md#decision-reviewed-positive-powers) | Four phases, singular spectral law, injectivity, positive ordered traces, effective dyadic comparison and logarithmic identity. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Injective divergent scalar with torsion of exponent at most two on finite subgroups and conditional torsion-free matrix. |
| dependency | [C2208](Yin_C_A2208_v1.md#decision-reviewed-prime-congruences) | Primitive cycles for group matrices with only order-two torsion and for matrices of monomials with prescribed moments. |
| dependency | [C2209](Yin_C_A2209_v1.md#decision-reviewed-integral-unitary-functions) | Scalar slot compressions, divisibility, spectral and companion calculations with the new input and the summed trace. |
| dependency | [C1359 v2](Yin_C_A1359_v2.md#decision-reviewed-local-development) | Six generating images, embeddings of torsion-free groups, trivial images in the target class and the universal finitely presented quotient. |
| dependency | [C1397](Yin_C_A1397_v1.md#decision-reviewed-injective-reduction) | Parts 1 and 3 with trivial finite subgroup for singular inputs and uniformity on one universal group. |
| support | [C1894](Yin_C_A1894_v1.md#decision-reviewed-translated-frames) | Comparison with the abstract integer frame obstruction. |

### Decision reviewed-translated-columns

| Field | Value |
| --- | --- |
| date | 2026-12-30T21:10 |
| status | proved |
| reason | I accept the proof after checking R2588. The unit leading levels control every finite column without removing the trace-one kernel of the tree boundary. The last-phase expansion and the integral slot columns impose different conditions at two. The fixed quotient suffices for the uniform assertion only. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Polynomial freeness, independence of translates over rings, quantitative transfer, congruences at one divergent example and the torsion-free tests. |
| argument | [Argument](#argument) | Tree levels, exact sparse elimination, the last phase, integral columns, the scalar slot, prime powers and the two reductions. |
| dependency | [C1417](Yin_C_A1417_v1.md#decision-reviewed-tree-erasure) | Deterministic tree summands, trace of the boundary kernel and spectral gap before erasures. |
| dependency | [FK52 U001](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Bounded product formula including zero determinant for (6). |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#block-trace-weights) | Unitriangular determinants and conversion to summed traces in (6). |
| dependency | [C2206](Yin_C_A2206_v1.md#decision-reviewed-orthogonal-rows) | Signed occurrence equations, slot partitions and overlap, with explicit counts and an isolated last coordinate here. |
| dependency | [C2207](Yin_C_A2207_v1.md#decision-reviewed-positive-powers) | Four phases, singular spectral law, injectivity, positive ordered traces, effective dyadic comparison and logarithmic identity. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Injective divergent scalar with torsion of exponent at most two on finite subgroups and conditional torsion-free matrix. |
| dependency | [C2208](Yin_C_A2208_v1.md#decision-reviewed-prime-congruences) | Primitive cycles for group matrices with only order-two torsion and for matrices of monomials with prescribed moments. |
| dependency | [C2209](Yin_C_A2209_v1.md#decision-reviewed-integral-unitary-functions) | Scalar slot compressions, divisibility, spectral and companion calculations with the new input and the summed trace. |
| dependency | [C1359 v2](Yin_C_A1359_v2.md#decision-reviewed-local-development) | Six generating images, embeddings of torsion-free groups, trivial images in the target class and the universal finitely presented quotient. |
| dependency | [C1397](Yin_C_A1397_v1.md#decision-reviewed-injective-reduction) | Parts 1 and 3 with trivial finite subgroup for singular inputs and uniformity on one universal group. |
| support | [C1894](Yin_C_A1894_v1.md#decision-reviewed-translated-frames) | Comparison with the abstract integer frame obstruction. |
| review | [R2588](../audits/reviews/Yin_R_A2588_v1.md#finding) | Independent full review of (1)–(9), the coefficient rings, the divergence example with its congruences and both transfers at their respective scopes. |
