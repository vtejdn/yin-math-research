---
author: Yin
---

# A common column testing two actions of the next square

I obtained this result on 1 January 2027 UTC for Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S117](../strategies/Yin_S_A0117.md#route).
In a parallel investigation we considered filtering one positive matrix by polynomials in the two actions and using a trace on the kernel of the result.
The [single-matrix test](Yin_C_A2902_v1.md#a-polynomial-in-three-actions) uses injectivity on finite columns.
Here the matrix may change with the column.
The argument must handle factors in just one of the variables, finite spectral subspaces and a possibly infinite family of tests.

## Statement

### Assumptions and notation

Use the infinite zero-trace string of [C2901](Yin_C_A2901_v1.md#two-lower-bounds) on any discrete group \(G\).
In particular \(T_i\in M_k(\mathbb ZG)\) have absolute coefficient sums at most \(K\), \(c=a/b\) in lowest terms with \(0<a<b\), and
\[
        X_i=I-T_i^2=c(I-T_{i+1})^*(I-T_{i+1}) .
\]
Use the index \(J\), the factor \(\delta\) and the Chebyshev constant \(C_i\) there.
For each prime \(p\mid b\) put \(d_p=v_p(b),\ e_p=v_p(4)\).
For a sequence of rational group matrices, columns or numbers its rate at \(p\) means the lower limit of its minimum coefficient valuation divided by the exponent \(m\), with valuation \(+\infty\) for zero.
Every assertion of rates at least \(s=(s_p)_{p\mid b}\) is simultaneous at those primes, with \(s_p\) real.

Write \(R=M_k(\mathbb QG)\).
Use the left regular representation, the regular trace summed on the diagonal, positivity on the complex Hilbert space, and the ordinary inner product on real columns.
All test columns below are in \((\mathbb QG)^k\) and therefore have finite support.
A family detects a column \(v\) if at least one of its matrices has nonzero value on \(v\).
For \(A=A^*\in R\) write
\[
      \mathcal D(A,s)=\{D\in R:D\ge0,\ DA=AD,\quad
                           A^mD\text{ has rates at least }s\}.
\]
Write \(L_A,R_A\) for left and right multiplication by \(A\).

At a step \(i\ge J\), use
\[
 P=X_{i-1}/c,\qquad X=X_i,\qquad N=T_i-T_i^*,\qquad Q=(I+T_i)(I+T_i)^*.
\]
The family used at this step is
\[
  \mathcal B(P,X,s)=\{W\in R: W\ge0,\ P^mW\text{ has rates at least }s,\
       F(L_X,R_X)W=0\text{ for some nonzero }F\in\mathbb Q[z,t]\}.
\]
No commutation of \(W\) with \(P\) or \(X\) is imposed.

### Transfer through one step

Suppose \(\mathcal D(P,s)\) detects every nonzero column.
If \(\mathcal B(P,X,s)\) detects every nonzero column, then \(\mathcal D(X,s)\) detects every nonzero column.
The hypothesis on \(\mathcal B\) holds in particular when \(P,X\) are algebraically dependent.
The gain is \(d_p\) per step since the rates tested on \(P\) exceed the corresponding rates on \(X_{i-1}\) by \(d_p\).

### Obstruction in a block

For \(j\ge J-1\) set
\[
       a_{j,p}=(d_p+e_p)(1-2^{-(j-J+1)}),\qquad
       s_{l,p}=a_{j,p}+l d_p .
\]
If \(\mathcal B(P,X,s_l)\) detects every nonzero column at each step \(i=j+l,\ 1\le l\le r\), then
\[
           \boxed{\quad C_{j+r}\ge
             b^r(\delta b)^{1-2^{-(j-J+1)}} .\quad}                    \tag{1}
\]
In particular let \(r\ge1\) satisfy \(4\delta b^{r+1}>c(1+K)^2\).
Every sufficiently late block of \(r\) steps contains a step \(i=j+l\) at which \(P,X\) are algebraically independent, \(\mathcal D(P,s_l)\) detects every nonzero column, and there is a **single nonzero rational column** \(v\) with the following properties.

* For every \(W\ge0\) in \(R\) for which \(P^m W\) has rates at least \(s_l\) and \(Wv\ne0\), the matrices
  \[
                          X^u W X^w\quad (u,w\ge0)                      \tag{2}
  \]
  are linearly independent over \(\mathbb C\).
  Such \(W\) exist even among matrices commuting with \(P\).
* For every such \(W\), if a nonzero polynomial \(B(y,z,t)\) with rational coefficients kills \(W\) under \(L_P,L_X,R_X\), write \(B=(z-t)^a F\) with \(g(y,z)=F(y,z,z)\ne0\).
  Then
  \[
                         Wg(P,X)v=0 .                                \tag{3}
  \]
  In particular for \(k=1\) if \(\mathbb QG\) has no zero divisors, the whole family \(P^a X^u W X^w\) for nonnegative exponents is linearly independent over \(\mathbb C\).
* The column \(v\) cannot be killed both by a nonzero polynomial in \(P\) and by a nonzero polynomial in \(X\).

This applies to the actual infinite string.
Neither this obstruction nor the single-link rational examples settle existence of the string or the torsion-free lower bounds.

## Argument

### Elementary properties of the families

By [C2901 (4)](Yin_C_A2901_v1.md#fixed-operators-and-rates), \(P,Q,X\) are commuting positive matrices, \(X\) is injective with infinite spectrum,
\(N\) is skew-adjoint and injective on finite columns, and
\[
               NX=XN,\qquad QN=NP,\qquad
               X^{2m}=P^m Q^m,\qquad N X^{2m}=P^m N P^m .              \tag{4}
\]
The two identities involving powers include \(m=0\).
Call a column \(u\) good for \(A,s\) when \(A^m u\) has rates at least \(s\).
These columns form a rational vector space stable under any finite rational matrix commuting with \(A\), and under right multiplication by \(\mathbb QG\).
These statements follow directly from the valuation of sums and products.
For matrices the estimate is equivalent to goodness of each column.
All constants in rate estimates may depend on the fixed matrices and fixed supports under consideration.

A column is algebraic for \(A\) if some nonzero rational polynomial in \(A\) kills it.
Equivalently its rational cyclic space under \(A\) is finite dimensional.
When \(\mathcal D(A,s)\) detects every nonzero column, each such algebraic column \(v\) is good for \(A,s\).
Indeed on this cyclic space finitely many of the members are jointly injective, by decreasing the kernel dimension one choice at a time.
On its rational basis, some fixed rational minor of their stacked maps recovers \(A^m v\) from the outputs \(D A^m v=A^m D v\).
Only a fixed finite set of coordinates is needed.
Thus the recovered column has the full rates.

Conversely, an algebraic column \(u\ne0\) good for \(A,s\) gives a member of \(\mathcal D(A,s)\) detecting every column with nonzero real inner product against \(u\).
Take the matrix \(U\) of a rational basis of its cyclic space as columns, and let \(B\) be their ordinary positive definite rational Gram matrix using scalar Hilbert space inner products.
The matrix
\[
                              U B^{-1} U^*                            \tag{5}
\]
uses the group-ring adjoint and product.
It is positive and has good columns.
It commutes with \(A\) since \(AU=UM\) for a rational matrix \(M\) with \(BM=M^{\mathsf T}B\), by selfadjointness.
The coefficient of the identity in \(U^*v\) records the scalar inner products with the basis columns, so \(U^*v\ne0\) whenever \(\langle u,v\rangle\ne0\).
Positive definiteness of \(B^{-1}\) proves detection.

We will also use rational projection within a finite cyclic space of a rational selfadjoint operator.
Its minimal polynomial over \(\mathbb Q\) is a product of distinct irreducibles by diagonalization of the finite real selfadjoint restriction.
For any monic irreducible \(h\) the orthogonal projection onto \(\ker h(A)\) on that space is a rational polynomial in \(A\), by taking residue one at \(h\) and zero at the other factors, or zero when \(h\) is absent.
The space reduces \(A\), so this agrees with the full Hilbert space projection there.
In particular it preserves goodness for another commuting matrix on the column in question.

### Filtering a relation

Fix \(P,X,s\).
Let \(\mathscr D\) consist of all positive rational group matrices commuting with \(X\) whose columns are good for \(P,s\).
This is a subfamily of \(\mathcal B(P,X,s)\) by the polynomial \(z-t\).

Suppose \(v\) is killed by all \(\mathscr D\).
For a positive \(W\in R\) whose columns are good for \(P,s\), take a relation \(B\) as in (3) and put
\[
                       H=F(L_P,L_X,R_X)W.
\]
If \(a=0\), \(H=0\).
Otherwise \((L_X-R_X)^a H=0\) implies \((L_X-R_X)H=0\).
Indeed the difference is bounded selfadjoint for the trace square norm by selfadjointness of \(X\) and cyclicity.
Its kernel agrees with that of every positive power by the spectral theorem.
Faithfulness gives equality of the matrices.
This uses the two multiplication actions as in the trace Hilbert space calculation of [C985](Yin_C_A0985_v1.md#integration-of-the-level-bound).

Both \(H\) and \(H^*\) have good columns for \(P,s\).
For \(H\) move \(P^m\) up to \(W\) in each term using commutation with \(P,X\), and for \(H^*\) do the same using \(W^*=W\).
Hence \(HH^*\in\mathscr D\) and \(H^*v=0\).
Writing \(g=g(P,X)\) for the diagonal specialization, subtracting \(t=z\) from \(F\) gives
\[
                         H^*=Wg+[X,J_0]
\]
for a finite rational matrix \(J_0\), since the difference in the polynomials is divisible by \(z-t\).
For the kernel projection \(\pi\) of \(H^*\) in the matrix group von Neumann algebra, \(\pi\) commutes with \(X\).
Thus the summed regular trace gives
\[
               0=\mathrm t(\pi g H^*\pi)
                =\mathrm t(\pi g W g\pi)
                =\|W^{1/2}g\pi\|_2^2 .
\]
Cyclicity kills the commutator since \(\pi g\) commutes with \(X\).
This form of the kernel calculation does not need \(\pi\) or \(W\) to commute with \(P\).
It gives \(Wgv=0\), proving the implication in (3) whenever \(v\) is killed by \(\mathscr D\).

### Recovering finite cyclic spaces

Assume now that \(\mathcal B(P,X,s)\) detects every nonzero column.
We first show that each nonzero \(v\) killed by all \(\mathscr D\) has nonzero inner product with some column good for \(P,s\) and algebraic for \(X\).

Choose \(W\in\mathcal B(P,X,s)\) with \(Wv\ne0\) and a nonzero bivariate relation \(B(z,t)\) for it.
If \(Wv\) is algebraic for \(X\), this column works since positivity gives \(\langle Wv,v\rangle>0\).
Otherwise apply the preceding calculation to the bivariate polynomial.
It gives a nonzero polynomial \(h(z)\) with
\[
                     W h(X) X^a v=0\qquad(a\ge0),                     \tag{6}
\]
since every \(X^a v\) is killed by \(\mathscr D\) as well.
Remove from \(B(z,t)\) all factors that are irreducible factors of \(h(t)\), including every repetition in \(B\), and call the remaining polynomial \(B_0(z,t)\).
Set \(U=B_0(L_X,R_X)W\).
For some integer \(l\ge1\),
\[
                               U h(X)^l=0,
\]
because \(B\) divides \(B_0(z,t)h(t)^l\).

We claim \(U X^a v\ne0\) for some \(a\).
Indeed \(B_0(z,t)\) and \(h(t)\) are coprime in \(\mathbb Q(z)[t]\).
An irreducible rational polynomial in \(t\) remains irreducible over \(\mathbb Q(z)\), for a monic factorization there could be specialized at a rational \(z\) avoiding the finitely many denominator zeros.
Divisibility by such a monic polynomial over \(\mathbb Q(z)\) would already give divisibility in \(\mathbb Q[z,t]\) by ordinary division in \(t\).
Therefore a polynomial combination of \(B_0\) and \(h\) equals a nonzero polynomial in \(z\) alone, by clearing denominators in the Euclidean algorithm.
Apply this identity using \(L_X,R_X\) to \(W\), then to \(v\).
If all \(U X^a v\) vanished, the first term would vanish, and the second vanishes by (6).
This would make \(Wv\) algebraic for \(X\), a contradiction.

For the resulting \(a\), take
\[
                         u=X^a U^*U X^a v .
\]
It is killed by \(h(X)^l\) by adjunction and commutation of polynomials in \(X\).
It is good for \(P,s\) since \(U^*\) has good columns by the same termwise argument as for \(H\).
Its inner product with \(v\) is \(\|U X^a v\|^2>0\).
This proves the claim without any restriction on factors of \(B\) in just one variable.

### The rates on algebraic columns of the new square

Fix an irreducible rational polynomial \(h_0\) and suppose that \(h_0(X)\) kills a nonzero rational column.
Every nonzero rational \(v\) in this kernel has a nonzero pairing with a good column for \(P,s\) in the same kernel.
If some \(D\in\mathscr D\) detects \(v\), use \(Dv\).
Otherwise use the preceding construction and project the resulting column onto \(\ker h_0(X)\) in its finite cyclic space.
The projection preserves goodness and the pairing, by the observation after (5).

Choose a nonzero such good column \(u\) in the kernel.
Now \(N^*u\) also belongs to this kernel by (4) and is nonzero.
Choose a good \(w\) there with \(\langle N^*u,w\rangle\ne0\).
For every fixed \(j\ge0\),
\[
       \langle X^{2m+j}u,Nw\rangle
             =\langle P^m X^j u,Q^m Nw\rangle
             =\langle X^j P^m u,N P^m w\rangle .                      \tag{7}
\]
The two columns in the last expression have rates at least \(s\) per \(m\).
Thus their scalar inner products have rates at least \(2s\), since each inner product is a finite sum of products and the minimum valuation bound is independent of the number of terms.

On the field \(\mathbb Q[z]/h_0\), the functional \(f\mapsto\langle f(X)u,Nw\rangle\) is rational and nonzero.
The bilinear form obtained by applying it to the product of two elements is nonsingular, since multiplication by any nonzero field element is onto.
Using the power basis and the inverse of this fixed rational matrix, the values in (7) for \(0\le j<\deg h_0\) recover the coefficients of \(z^{2m}\bmod h_0\).
Multiplication by \(z\) in the field recovers the odd remainders too.
Hence these remainders have rates at least \(s\) per exponent.
Evaluating on any rational column in \(\ker h_0(X)\) proves goodness for \(X,s\).
Decomposition in a finite cyclic space as after (5) now proves that **every** column algebraic for \(X\) is good for \(X,s\).

### Detection on the remaining columns

A column pairing nontrivially with any column algebraic for \(X\) is now detected by (5).
Take a nonzero column \(v\) orthogonal to all such columns.
By the construction leading to (6), some \(D_2\in\mathscr D\) detects \(v\).
Then \(ND_2v\ne0\) and is still orthogonal to all columns algebraic for \(X\), since \(D_2^*N^*\) commutes with \(X\) and preserves those columns.
Thus there is \(D_1\in\mathscr D\) with \(Vv\ne0\) for \(V=D_1 N D_2\).
This matrix commutes with \(X\).
By (4),
\[
                         V X^{2m}=D_1 P^m N P^m D_2 .
\]
The outside blocks \(D_1 P^m\) and \(P^m D_2\) have rates at least \(s\) per \(m\), using adjunction for the first.
The odd powers cost only a fixed factor of \(X\).
It follows that \(V^*V\) belongs to \(\mathcal D(X,s)\) and detects \(v\).
This proves the transfer.

### Dependent pairs

Suppose \(P,X\) are dependent and \(\mathcal D(P,s)\) detects every nonzero column.
Use a rational polynomial relation
\[
                        q(P)A(P,X)=0
\]
where \(A(y,z)\) has no nonconstant factor in \(y\) alone.
Obtain it by taking the common factors of the coefficients in \(y\) of the original polynomial in \(z\) into \(q(y)\).
The polynomial \(q\) can be constant.
Take any nonzero rational column \(v\).

If \(q(P)v\ne0\), choose \(D\in\mathcal D(P,s)\) detecting that column.
Then \(W=q(P)D q(P)\) is positive, detects \(v\) and has good columns for \(P,s\).
It commutes with \(P\), and \(A(P,X)\) kills \(W\) on either side.
There is a nonzero polynomial in \(L_X,R_X\) killing \(W\).
Indeed \(A(y,z),A(y,t)\) are coprime as polynomials in \(y\) over \(\mathbb Q(z,t)\).
To see this, a common root would be algebraic over \(\mathbb Q(z)\) and would annihilate every coefficient of \(A(y,t)\) as a polynomial in the still transcendental \(t\).
This is impossible by the coprimality in \(\mathbb Q[y]\) of these coefficients.
If one polynomial is constant in \(y\) it is already a unit over the indicated field.
Clear the Euclidean algorithm denominators and apply the resulting combination to \(W\), substituting \(L_P,L_X,R_X\) for \(y,z,t\).
For \(A(y,t)\) this uses \(PW=WP\).
This gives the required bivariate relation.

If \(A(P,X)v\ne0\), the square of \(A(P,X)\) detects \(v\) and commutes with \(X\).
Its columns are algebraic for \(P\) and hence good for \(P,s\) by the incoming family.
Finally, if both \(q(P)\) and \(A(P,X)\) kill \(v\), then \(v\) is algebraic for \(P\) and also for \(X\).
Indeed \(q(y)\) and \(A(y,z)\) are coprime over \(\mathbb Q(z)\) by the same coefficient argument, so eliminating \(y\) gives a nonzero polynomial in \(X\) killing \(v\).
Now \(vv^*\), with group-ring multiplication, has good columns for \(P,s\) and is killed by that polynomial in \(L_X\).
It detects \(v\) since the identity coefficient of \(v^*v\) is positive.
All cases give a member of \(\mathcal B(P,X,s)\).

### Capacity from a family

Suppose \(A\) is a selfadjoint integral group matrix with infinite spectrum and \(\mathcal D(A,s)\) detects every nonzero rational column.
We prove that its Chebyshev constant is at least \(\prod_{p\mid b}p^{s_p}\).
If for a member \(D\) the matrices \(A^mD\) are linearly independent as \(m\ge0\) varies, this is [C2901 (6)](Yin_C_A2901_v1.md#from-divisibility-to-an-interval-length).
Otherwise for each \(D\) some nonzero rational polynomial in \(A\) kills \(D\), by finite rational linear algebra.
Consider all monic irreducible rational factors occurring in the minimal polynomials on the cyclic spaces of the columns of the family.
They form an infinite set.
In fact, if finite, their product \(f\) would satisfy \(D f(A)=f(A)D=0\) for all these \(D\) by diagonalization and commutation.
The detecting property would give \(f(A)=0\), contradicting the infinite spectrum.

Each factor is monic integral.
Indeed the cyclic space of a column is supported on a fixed finite set of coordinates, by taking a finite basis.
The compression of \(A\) to those coordinates is an integral matrix preserving that space.
Its monic integral characteristic polynomial is divisible by the factor.
Both this monic factor and the complementary monic factor are integral, since at each prime the minimum coefficient valuations add under multiplication and each is at most zero.
For additivity, scale both polynomials to minimum valuation zero and use that the product of two nonzero polynomials modulo that prime is nonzero.
All roots of the factor occur on the finite cyclic space and are real spectral points of \(A\).

Take any finite selection of different factors and denote their product by \(f\), of degree \(n\), with distinct roots \(\alpha_1,\ldots,\alpha_n\).
In the rational power basis of \(\mathbb Q[z]/f\), the matrix \(U\) of multiplication by \(z\) is integral.
The powers \(U^m\) have rates at least \(s\).
For each factor \(h\) choose a nonzero rational column in \(\ker h(A)\) using its occurrence in the selected spaces.
It is good for \(A,s\) by detection.
Its first \(\deg h\) iterates are independent by irreducibility.
Hence one fixed rational minor recovers the coefficients of \(z^m\bmod h\) at the same rates.
The other basis columns use finitely many fixed shifts of \(m\).
The coprime remainder isomorphism for the factors of \(f\) has a fixed rational inverse, proving the assertion for \(U^m\).

Set \(B=U\otimes I-I\otimes U\).
Then \(B^m\) has the same lower rate bounds by the binomial theorem.
For each \(\epsilon>0\), the valuation of every term is at least \((s_p-\epsilon)m-O_\epsilon(1)\) since the exponents on the two powers sum to \(m\).
The nonzero eigenvalues of \(B^m\) for \(m\ge1\) are \((\alpha_i-\alpha_j)^m\) for \(i\ne j\), with multiplicities.
Their product is, up to sign, an integer characteristic coefficient of \(B^m\) homogeneous of degree \(n(n-1)\) in its entries.
For
\[
                        \Delta=\prod_{i<j}(\alpha_i-\alpha_j)^2
\]
this product is \(\pm\Delta^m\).
In particular \(\Delta\) is a nonzero integer.
Passing to the limit in \(m\) for fixed \(f\) gives \(v_p(\Delta)\ge n(n-1)s_p\).

Now take selections with \(n\to\infty\).
In the Vandermonde determinant on these roots, one may replace the power of degree \(j\) by \(h_1^{\lfloor j/l\rfloor}z^{j\bmod l}\) for any fixed monic complex polynomial \(h_1\) of degree \(l>0\).
The triangular change has determinant one.
The entries in this column are bounded by a fixed constant times \(\|h_1(A)\|^{\lfloor j/l\rfloor}\).
Comparing the square of the absolute determinant with the divisibility of \(\Delta\) yields
\[
          \sum_{p\mid b}s_p\log p
          \le\liminf_n\frac{\log\Delta}{n(n-1)}
          \le\limsup_n\frac{\log\Delta}{n(n-1)}
          \le \frac{\log\|h_1(A)\|}{l}.
\]
Indeed \(\Delta>0\) since the roots are real, the factorial contributes \(O(n\log n)\) and \(2\sum_{j<n}\lfloor j/l\rfloor=n^2/l+O_l(n)\).
This gives the asserted capacity bound even if no single matrix in the family sees infinitely many spectral values.

### The common obstruction

At \(X_j\) take the identity, using [C2901 (5)](Yin_C_A2901_v1.md#fixed-operators-and-rates) for the initial rates \(a_{j,p}\), including the initial zero bounds at \(j=J-1\).
At step \(j+l\), replacing the preceding square by \(P=X_{j+l-1}/c\) gives exactly the gain \(d_p\) in its rates.
The transfer produces a detecting family at \(X_{j+l}\) with rates \(s_l\).
The capacity estimate after \(r\) steps proves (1).

For the stated large \(j\), (1) would violate \(4 C_{j+r}\le c(1+K)^2\) by [C2901 (1)](Yin_C_A2901_v1.md#two-lower-bounds).
Take the first failed step.
The incoming \(\mathcal D(P,s_l)\) still detects every nonzero column.
The dependent-pair argument forces algebraic independence.
Choose a nonzero rational column \(v\) killed by **all** of \(\mathcal B(P,X,s_l)\).
The argument with \(vv^*\) excludes simultaneous algebraicity for \(P,X\).
The absence of a bivariate relation for each indicated \(W\) proves (2), and the calculation on the kernel of \(H^*\) gives (3).
In the scalar domain case any nonzero \(g(P,X)\) acts by an element of \(\mathbb QG\) different from zero by independence, contradicting (3) since both \(W\) and \(v\) are nonzero.
A complex dependence among any of the displayed families would yield a rational one by finite rational linear algebra on that finite sublist.
This completes the proof.

### Scope of the comparison

I checked the polynomial observation proof of C2901, the [single-link calculation](Yin_C_A2902_v1.md#passing-the-rate-to-the-next-square), the left and right actions in C985 and the [conditional expectation setting of C848](Yin_C_A0848_v1.md#statement).
After the public ACME directory check I searched for algebraic relations in bimodules, joint spectral measures of left and right multiplication and centralizers of integral group matrices.
The calculation here uses the trace to test a finite matrix on its kernel and works with exact rational remainders for the algebraic columns.
It does not assume that a general conditional expectation preserves the coefficient valuations.

## Current assessment

[Selected decision](#decision-reviewed-common-column)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-01T10:17 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Detection on rational columns under a transfer, inclusion of dependent pairs, capacity from an arbitrary family and the simultaneous independence and annihilation conditions on one column. |
| argument | [Argument](#argument) | The adjoint kernel calculation, recovery at single-variable factors, rational projections and pairings, the two distinct positive matrices, elimination, discriminants and the final quantifiers. |
| dependency | [C2901](Yin_C_A2901_v1.md#decision-reviewed-independent-neighbors) | Infinite spectrum, finite-column injectivity, the identities and rates at all denominator primes, coefficient minors and the upper bound on the Chebyshev constant. |
| support | [C2902](Yin_C_A2902_v1.md#passing-the-rate-to-the-next-square) | The single-matrix kernel calculation as a point of comparison. The adjoint version and the transfer for a family are proved here. |
| support | [C985](Yin_C_A0985_v1.md#decision-reviewed-doob) | The trace Hilbert space convention for multiplication on two sides, with the needed selfadjointness verified here. |
| support | [C848](Yin_C_A0848_v1.md#decision-reviewed-localization) | Comparison with spectral localization and partial conditional expectation. |

### Decision reviewed-common-column

| Field | Value |
| --- | --- |
| date | 2027-01-01T10:23 |
| status | proved |
| reason | The review verifies the family transfer, the recovery of all algebraic columns and the capacity bound even for an infinite family. It confirms the order of quantifiers at the first failure in a block. This necessary condition leaves the existence question open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Detection on rational columns under a transfer, inclusion of dependent pairs, capacity from an arbitrary family and the simultaneous independence and annihilation conditions on one column. |
| argument | [Argument](#argument) | The adjoint kernel calculation, recovery at single-variable factors, rational projections and pairings, the two distinct positive matrices, elimination, discriminants and the final quantifiers. |
| dependency | [C2901](Yin_C_A2901_v1.md#decision-reviewed-independent-neighbors) | Infinite spectrum, finite-column injectivity, the identities and rates at all denominator primes, coefficient minors and the upper bound on the Chebyshev constant. |
| support | [C2902](Yin_C_A2902_v1.md#passing-the-rate-to-the-next-square) | The single-matrix kernel calculation as a point of comparison. The adjoint version and the transfer for a family are proved here. |
| support | [C985](Yin_C_A0985_v1.md#decision-reviewed-doob) | The trace Hilbert space convention for multiplication on two sides, with the needed selfadjointness verified here. |
| support | [C848](Yin_C_A0848_v1.md#decision-reviewed-localization) | Comparison with spectral localization and partial conditional expectation. |
| review | [R2893](../audits/reviews/Yin_R_A2893_v1.md#finding) | Independent review of the full statement and proof, including both kernel and torsion cases, the discriminant estimate and the common witness at the specified rates. |
