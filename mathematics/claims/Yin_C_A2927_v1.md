---
author: Yin
---

# Matching integral lattices, ranks and norms with opposite Brown radius tests

On 1 January 2027 UTC a strategic researcher for Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route) constructed the following pair and the comparisons of arithmetic data and real norms.
I checked the construction against the fixed radius and power tests in [C2922](Yin_C_A2922_v1.md#statement) and [C2923](Yin_C_A2923_v1.md#statement).
The example with divergence has torsion.
The comparison identifies which arithmetic data alone cannot prevent that divergence.

## Statement

### Two scalar inputs and a common ring

For a fixed scalar integral input \(B=B^*\) and shift \(u\) on \(J=G\wr\mathbb Z\), write \(\beta_i=u^iBu^{-i}\).
The two-by-two pencil in C2922 is
\[
 T_m=\begin{pmatrix}m-B^4&B\\u B&u\end{pmatrix}.
\]
Its entries and their adjoints generate the image of the ring of finite sums
\[
  R=\mathbb Z[x_i:i\in\mathbb Z]\rtimes\mathbb Z,\qquad
  u x_i u^{-1}=x_{i+1},\qquad x_i^*=x_i,
\]
represented by \(x_i=\beta_i\).
Below the representation is faithful.
The question is whether agreement on the integral modules of finite coefficient vectors, on all regular ranks and operator norms over this ring, and on the validity of all prime power trace congruences can force the same eventual containment.

The tests use the actual regular group representations with probability trace on scalars and its sum over further matrix diagonals.
All coefficient sums count absolute values over all entries and labels.
All original inputs below are injective, so their full and omitted logarithms agree.

There are two representations giving a negative answer.
Use subscripts \(0\) for the torsion-free example and \(1\) for the example with torsion.
They use one fixed scalar integral word template and a common bound \(b\) for the two coefficient sums.
The following properties hold simultaneously.

* Every complex rectangular matrix over the polynomial crossed product has the same operator norm and the same regular rank in the two representations.
  Every such rank is an integer.
  In particular the ordinary spectra of square matrices and the norms of all their resolvents agree wherever defined.
* In either representation the integral group-ring elements in the generated von Neumann algebra are exactly \(R\).
  For every square \(V\) over \(R\), the summed traces \(a_n\) of \(V^n\) satisfy
  \[
     a_{pn}\equiv a_n\pmod{p^{1+v_p(n)}}\quad(n\ge1,\ p\text{ prime}),\qquad
          \exp\left(\pm\sum_{n\ge1}a_n t^n/n\right)\in1+t\mathbb Z[[t]] .
  \]
  The actual power traces need not agree between the two representations.
* The full groups of finitely supported integral coefficient vectors \(\mathbb ZJ_0,\mathbb ZJ_1\) are isomorphic free left \(R\)-modules, with an isomorphism taking the identity vector to the identity vector and commuting with the right shift.
  Thus a single integral change of coordinates intertwines every matrix in question on finite vectors, in both directions and over every modulus.
* Without changing the group coordinates, on every nonempty finite selection of individual input columns, all Smith factors of \(P(T_m)\) equal the content of \(P\) for every nonzero \(P\in\mathbb Z[t]\).
  This includes \(P(t)=z-t\) for every integer \(z\).
  The conclusion persists on tensor powers with any nonzero multivariable polynomial in the copies on separate factors.
* Yet \(\mathcal P(B_0)\ge0\) and \(\mathcal P(B_1)=-\infty\).
  Thus by C2922, for **every** integer \(m\ge b^4+b^2\), the first Brown radius is at most \(m\) and the second exceeds \(m\).
  The single moving coefficient test in [C2922 (5)](Yin_C_A2922_v1.md#a-single-moving-integer-coefficient) also separates the examples for every allowed \(s\).
  For the normalized powers in C2923 (1) only the first representation has a polynomial bound for a sufficiently large integer \(m\).

### Finite columns and real coefficient cost

For the second pencil \(I+X_s\) in C2922, every nonempty finite restriction to individual input columns has all Smith factors one when \(\gcd(s,M+1)=1\), with \(M\) as in C2922.
These are tests of the finite arrays with all touched output rows retained.

For every \(H>1\) there is a primitive one-variable integer polynomial \(f\) such that for any left \(R\)-module isomorphism \(\Theta:\mathbb ZJ_0\to\mathbb ZJ_1\) and every \(n\ge1\), some \(n\) sites \(i_1,\ldots,i_n\) give
\[
  q=\prod_{j=1}^n f(x_{i_j}),\qquad
             \|\Theta(q\cdot1)\|_2>H^n\|q\cdot1\|_2 .
\]
The two norms count all ordinary group coefficients, using the left action on the identity in the first module as input.
There is no uniform degree restriction on \(f\) as \(H\) varies.

The arithmetic comparison here is with the two-site Smith values in [C2868](Yin_C_A2868_v1.md#what-is-used-from-the-tensor-papers) and [C2871](Yin_C_A2871_v1.md#statement).
At every finite place all these values agree on equally many selected input columns of the displayed polynomial tests.
No equality of the real singular values of these finite arrays is asserted.
The marked minors with their row indices, the Gram determinants of the columns, and the regular traces of arbitrary mixed words carry additional information.
This distinction is important for the [copied index of a minor](Yin_C_A2874_v1.md#price-of-a-copied-index) and the [one-column comparison](Yin_C_A2880_v1.md#a-single-coefficient-at-two-sites).
No transfer of a tensor inequality to the regular trace is used.

## Argument

### Scalar construction

Take the injective positive scalar \(A=x^*x\) on \(\Gamma\) from [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail).
Its logarithm is minus infinity and every torsion order divides two.
Put
\[
  L=100+\|A\|_{\ell^1},\qquad d=19L,\qquad
  F=\langle h,a\mid h^2=1\rangle,\qquad
  C=(1+a^{-1})(1+h)(1+a).
\]
Use the groups and positive operators
\[
 \begin{array}{c|c|c}
 j&G_j&Y_j\\ \hline
 0&\langle z\rangle\times\langle w\rangle&
                 5L-2+z+z^{-1}\\
 1&F\times\Gamma\times\langle w\rangle&
                 C(C+L)+A .
 \end{array}
\]
The letters \(z,w\) generate infinite cyclic groups.
Set
\[
  \eta=2-w-w^{-1},\qquad D_j=\eta Y_j,\qquad B_j=D_j(2d-D_j).
\]
For \(C\), the trace is two and \(\tau(C^2)=10\), since the six remaining terms besides the constant two are distinct with coefficient one.
Thus \(5\le\|C\|\le8\), using \(C\ge0\) and \(C^2\le\|C\|C\).
The trace of its kernel is at least one half because \((1+h)/2\) is a projection of trace one half and \(C\) factors through it.
By the free product normal form every finite order in \(F\) divides two, since a cyclically reduced word of syllable length at least two has powers of unbounded length.
This also gives the order bound on \(G_1\).

Both \(Y_j\) are injective and satisfy
\[
                 5L\le \|Y_j\|\le \|Y_j\|_{\ell^1}\le9L.
\]
For \(j=1\) the upper estimate uses \(8(L+8)+\|A\|_{\ell^1}\le9L\).
The kernel projection of \(C\) commutes with \(Y_1\), and on this projection the law of \(Y_1\) is that of \(A\) multiplied by the trace of the projection, by the separate group factors.
Thus the logarithm of \(Y_1\) is minus infinity.
The other operator \(Y_0\) is bounded below by \(5L-4\).

The independent \(\eta\) is injective with logarithm zero by the circle formula for \(|1-w|^2\), as used in [C2655](Yin_C_A2655_v1.md#keeping-the-two-operators-in-the-fixed-ring).
Its law is equivalent to Lebesgue measure on \([0,4]\) by the cosine parametrization.
Conditional on \(Y_j=y>0\), the law of \(D_j\) is therefore equivalent to Lebesgue measure on \([0,4y]\).
Consequently the law of \(D_j\) is equivalent to Lebesgue measure on \([0,N_j]\) with \(N_j=4\|Y_j\|\).
Indeed every compact subinterval of the interior fits in the conditional interval on a set of positive probability.
As \(d<N_j\le36L<2d\), the law of \(B_j\) is equivalent to Lebesgue measure on \([0,d^2]\) by the two monotone branches of \(t(2d-t)\).
The extra logarithmic term from \(2d-D_j\) is bounded and nonnegative.
This proves both logarithm assertions by integrating scalar logarithms on the product spaces.

Each \(B_j\) has coefficient sum at most \(36L(38L+36L)=2664L^2\) and augmentation zero.
A single template is obtained by adding their two integral expressions on disjoint lists of letters and sending the unused letters to the identity in each evaluation.
In particular one can take \(b=5328L^2\) even before collection.
The proof does not require the two collected sums to be equal.
The support of \(B_1\) generates a subgroup containing torsion.
Indeed the coefficients of \(w^2\) and \(w^2 h\) are minus the identity and \(h\) coefficients of \(Y_1^2\), respectively.
The former coefficient of \(Y_1^2\) is positive.
The latter is positive because \(C(C+L)\) has nonnegative coefficients and positive coefficients at the identity and \(h\), and the cross term at \(h\) uses \(\tau(A)>0\).
The quotient of the two group labels is \(h\).

For \(J_j=G_j\wr\mathbb Z\), the quantities of C2922 satisfy
\[
 E(B_0)\le 1+b^2,\qquad E(B_1)=\infty .
\]
This gives the stated separation, as \(b^4+b^2\ge 1+b^2\) and the stipulated \(S_0\) there is greater than \(M(1+b^2)\).
The proof uses the unnormalized logarithm of a scalar, with no change of trace unit from a matrix model.
For the last assertion about C2923, use its first implication in (2) for \(B_0\) with \(\log m\ge e^{c_b}\log(1+b^2)\).
The converse there excludes every polynomial bound for \(B_1\), at every allowed \(m\).

### Norms and ranks on the full crossed product

Fix either example and drop the subscript \(j\) when the choice is immaterial.
The sites \(\beta_i=u^i B u^{-i}\) are independent and commute, with joint laws on finite lists of distinct sites equivalent to Lebesgue measure on the corresponding cubes.
Here \(B\) denotes the original scalar in this representation.
This gives faithfulness on the polynomial algebra.
The distinct shift heights in a finite sum are orthogonal for the trace, giving faithfulness on the crossed product.

For an arbitrary rectangular matrix over the complex crossed product restrict inputs to heights \(0,\ldots,n-1\).
Keep all output heights reached by the terms.
In the coordinates \(u^r v_r\) with \(v_r\) on the base, a term \(f(\beta_i)u^l\) sends this summand to height \(r+l\) with coefficient \(u^{-r-l}f(\beta_i)u^{r+l}\).
Thus each finite window is a matrix of polynomials in a finite set of sites.
Its operator norm is the maximum of the ordinary matrix norm over the full cube, by continuity and full support.
Its trace rank is the generic numerical rank by the minors, since the zero set of a nonzero polynomial is Lebesgue null by induction and Fubini.
Both numbers agree in the two examples.

The full norm is the supremum of the window norms by density of vectors with finite height support and unitary right shift of the interval.
The equal norms at all matrix sizes extend the identification to an isomorphism of the generated unital \(C^*\)-algebras, preserving spectra and inverse norms by spectral permanence.
For the full rank take the successive increments of the window nullities.
By [C136](Yin_C_A0136_v1.md#decision-interval-increments) they converge to the full nullity.
The hypotheses hold for the countable semidirect products with acting group \(\mathbb Z\), and the windows have integer nullities here.
This proves both equality and integrality of all the ranks.

### One integral change of coordinates for all finite coefficient tests

We claim that \(\mathbb ZG\) is a free left \(\mathbb Z[B]\)-module of countably infinite rank with a basis containing the identity.
On the torsion-free side \(\mathbb Z[z,z^{-1}]\) is free over \(\mathbb Z[Y_0]\) with basis \(1,z\), by the quadratic relation for \(z\) and independence under inversion of \(z\).

For the other side first consider the operator \(C\) alone.
Give a graph the edges \(g\in F\) with endpoints \(\langle h\rangle g,\langle h\rangle ag\).
Every vertex has degree four and the graph is a forest.
In a walk the moves are by \(a\) or \(a^{-1}\), with an optional \(h\) between successive moves corresponding to changing the coset representative.
Opposite moves with no intervening \(h\) immediately retrace the same edge.
Consequently a nonempty walk without backtracking gives a reduced product containing \(a\) after gathering consecutive equal moves with no intervening \(h\).
It cannot close, by the free product normal form.
The incidence map adds the two endpoint contributions indexed by \(g\) and \(ag\), then sums over each left orbit under \(h\).
Its Gram operator is \(C\), since the Gram operator of summing over these orbits is \(1+h\).

Root each component at an edge, choosing the identity in its component.
For every edge \(g\) choose a single child edge \(s(g)\) one step farther from the root, measuring depth by the number of steps between adjacent edges.
All nonroot edges have a unique parent, so the chosen children are distinct.
The edges outside the range of \(s\) form a free \(\mathbb Z[C]\)-basis.
Indeed in \(Cg\) the children have coefficient one, and except for \(s(g)\) all these children are outside the chosen range.
All remaining terms have depth at most that of \(g\).
This gives generation by induction on depth.
For independence write a relation as \(v+Ct=0\) with \(v\) supported outside the chosen range.
If \(t\ne0\), take a deepest edge \(g\) in its support.
The coefficient of \(Ct\) at \(s(g)\) equals \(t_g\ne0\), a contradiction.
Iterating the argument on the remaining powers proves independence.

Replacing \(C\) by \(C(C+L)\) doubles the basis by including its multiples by \(C\), by monic polynomial division.
After adjoining \(\Gamma\), take the tensor product of this basis with the group basis of \(\mathbb Z\Gamma\).
It still works on replacing the polynomial variable \(C(C+L)\) by \(Y_1=C(C+L)+A\).
Indeed the added term commutes with the variable and acts integrally on the coefficient module, so expansion by degree is triangular with diagonal identity in both directions.

For either \(Y=Y_j\) adjoin the independent \(w\).
Write \(V=\mathbb Z[w,w^{-1}]\) and \(U=\mathbb Z+\mathbb Zw\).
Then \(V=\eta V\oplus U\), since \(w\eta=-(w-1)^2\) and \(w\) is invertible modulo \((w-1)^2\).
A basis of \(V[Y]\) over \(\mathbb Z[D]\), with \(D=\eta Y\), consists of
\[
     w^l\ (l\in\mathbb Z),\qquad Y^n,\ wY^n\ (n\ge1).
\]
In degree \(j\) in \(Y\) this is exactly the decomposition
\[
                   V=\eta^j V\oplus\bigoplus_{r=0}^{j-1}\eta^r U .
\]
Finally \(\mathbb Z[D]\) is free of rank two over \(\mathbb Z[B]\) with basis \(1,D\), again by the quadratic relation with unit leading coefficient.
These changes of basis prove the claim.

On the base of the wreath product take all finite tensors of this basis, using the identity elsewhere.
They form a free basis over the polynomial ring in all the sites, by the corresponding statement on each finite set.
The shift permutes this basis.
Grouping by shift height now shows that the same list is a free left \(R\)-basis of \(\mathbb ZJ\).
Choose a bijection of the two countably infinite bases at a single site matching identities.
Its tensor product sends each base tensor to the corresponding tensor, commutes with the site shift and intertwines the polynomial action.
On group vectors written as a base vector times \(u^q\), apply this map on the base and keep \(q\) unchanged.
This gives the asserted isomorphism, intertwining both left and right shifts.
Each finite vector goes to a finite vector and the same holds for the inverse.
In particular the map and its inverse are isometries for the maximum coefficient \(p\)-adic norm for every prime, by preservation of divisibility by each \(p^r\).
This is an algebraic module comparison.
It need not take individual group vectors to individual group vectors.

### All integral elements of the generated algebra

The argument here adapts [polynomial recovery in C2208](Yin_C_A2208_v1.md#recovering-all-polynomial-coefficients) and [C2657](Yin_C_A2657_v1.md#polynomial-recovery) to the scalar and to an infinite list of lamps.
Take an element of \(W^*(B,u)\cap\mathbb CJ\).
At each shift height, Fourier extraction gives an element of the complex group ring of the base in the abelian von Neumann algebra of the sites.
This follows first on polynomial sums and then by normality of the base expectation after removing the shift.
It depends on finitely many sites, since expectation onto the algebra of the corresponding finite direct product fixes its finite support and integrates out the other sites.
Hence it is a bounded measurable function of a finite list of \(\beta_i\).

Write this function \(f(\beta_{i_1},\ldots,\beta_{i_l})\) as \(g(D_1',\ldots,D_l')\), where the primes denote the corresponding site copies of \(D\) and
\[
              g(t)=f\big(t_1(2d-t_1),\ldots,t_l(2d-t_l)\big).
\]
Since its group support is finite, only finitely many Laurent coefficients in the independent variables \(w_i\) occur.
These coefficients are measurable functions of the corresponding \(Y_i'\), by integration in the \(w_i\).
Thus for almost every list \(Y_i'=y_i>0\), the function of \(w_i\) is a Laurent polynomial invariant under each inversion.
It is an ordinary polynomial in the \(2-w_i-w_i^{-1}\), by the recursion for \(w_i^a+w_i^{-a}\).
Consequently \(g\) is an ordinary polynomial almost everywhere on the box \(\prod_i[0,4y_i]\).
Two such boxes have overlap with interior, so the polynomials agree.
Taking a sequence of lists whose coordinates all approach the upper endpoint gives one polynomial almost everywhere on the full cube \([0,4\|Y\|]^l\).

Each reflection \(t_i\mapsto2d-t_i\) preserves the expression defining \(g\) wherever both arguments belong to the cube.
Since \(d<4\|Y\|\), the overlap has interior, giving polynomial invariance.
Expansion in the centered variables \(t_i-d\) now shows that only even powers occur in each variable.
The function is a polynomial in the \(\beta_i\) since \((t_i-d)^2=d^2-t_i(2d-t_i)\).
This proves the complex intersection.
In the integral intersection the coefficients are integers by the free module basis containing the identity, applied after scalar extension to \(\mathbb C\).
Thus the integral intersection is exactly \(R\).

### The arithmetic tests

For a square matrix \(V\) over \(R\) let \(a_n\) denote the summed regular trace of \(V^n\).
Both examples satisfy
\[
  a_{pn}\equiv a_n\pmod{p^{1+v_p(n)}}\quad(n\ge1),\qquad
  \exp\left(\pm\sum_{n\ge1}a_n t^n/n\right)\in1+t\mathbb Z[[t]].
\]
To see this first apply the [primitive cycle calculation in C2652](Yin_C_A2652_v1.md#primitive-words-and-finite-orders) to \(Y\).
A primitive class of length \(l\) with weight \(c\) and finite product order \(h'\) contributes \(lc^{n/l}\) for \(lh'\mid n\), and zero otherwise.
Here \(h'\) divides two.
A class present at both indices contributes a difference divisible by \(p^{1+v_p(n)}\), since \(c^{pj}-c^j\) is divisible by \(p^{1+v_p(j)}\) by Fermat and successive binomial expansions.
For a new class at \(pn\), the factor \(l\) supplies this divisibility except that it might supply only \(2^{v_2(n)}\) at two.
The independent factor \(\eta\) satisfies the full congruence by the same calculation with \(h'=1\).
Its \(n\)-th trace is the constant coefficient of \((-1)^n w^{-n}(1-w)^{2n}\), hence \(\binom{2n}{n}=2\binom{2n-1}{n-1}\) for \(n\ge1\).
The product of the two trace sequences therefore satisfies the full congruence for \(D\) at every prime.

Now apply [the cycle and divisor argument of C2208](Yin_C_A2208_v1.md#all-matrices-and-the-two-formal-series) to finite sums of monomials in the site copies of \(D\) times shifts.
The argument applies without a finite orbit assumption.
Every primitive matrix cycle uses only finitely many sites in its product.
A nonzero net shift gives zero trace on every positive power, while at shift zero its powers give the corresponding products of scalar moment sequences by independence.
Rotation supplies the length factor and divisor inversion gives both integral series, exactly as there.
All \(B\) sites are integral polynomials in the corresponding \(D\) sites, proving the assertions for \(R\).

### Smith factors on the original group columns

Fix any field \(K\).
The crossed product over \(K\) embeds in
\[
           K(x_i:i\in\mathbb Z)[u,u^{-1};\sigma],
           \qquad \sigma(x_i)=x_{i+1},
\]
a domain by the largest shift term.
The free module result survives reduction or scalar extension to \(K\).
It follows at once that any nonzero crossed product scalar acts injectively on finite vectors over \(K\).

For the matrix \(zI-T_m\), with \(z\) any scalar in \(K\), first pivot on \(a_0=z-m+x_0^4\), which is a unit in the rational function field.
The remaining pivot is
\[
                z-u(1+x_0^2/a_0).
\]
Its term of degree one in \(u\) is nonzero even in characteristic two, since \(a_0+x_0^2\) is monic of degree four.
Thus the matrix is injective on the two copies of the crossed product and hence on all finite vectors.
Over an algebraic closure, factoring any nonzero polynomial into linear factors gives the same conclusion for \(P(T_m)\).

For several independent copies, the space of finitely supported vectors of each copy is a torsion-free \(K[t]\)-module for the action of its pencil.
Here finite vectors are the algebraic direct sum on the group sites and the two types.
The module embeds in its extension to \(K(t)\), which is a direct sum of copies of \(K(t)\) over that field.
Tensor the embeddings over \(K\).
The tensor product of the rational function fields in the respective variables is a localization of the polynomial ring in all variables, so each nonzero multivariable polynomial still acts injectively.
This proves the assertion on any finite tensor power.

Now take a primitive integral polynomial and use \(K=\mathbb F_p\) at every prime.
Every finite set of columns has full column rank modulo every prime, hence all its Smith factors are one.
Multiplication by the absolute content gives the general statement.
The same reasoning applies to ordinary scalar tests \(f(\beta_i,u)\) with content computed from the coefficients in the crossed product monomial basis.
For any finite column restriction and any further tensor power of such primitive arrays the two-site finite-place expression of [C2868](Yin_C_A2868_v1.md#a-slope-of-the-local-prices) therefore has zero centered value throughout.

For the other pencil, \(I+X_s\) in C2922 also has all these unit Smith factors on every finite column restriction when \(\gcd(s,M+1)=1\).
Indeed the integral coordinate changes in [its construction](Yin_C_A2922_v1.md#producing-one-moving-entry) reduce finite-vector injectivity to the system \(J_s+L_{\rm tri}\), with \(L_{\rm tri}\) denoting the triangular matrix there.
At \(k=1\) the bottom block \(I+A_1\) has determinant \(1+x_0^4+x_0^2\).
The scalar Schur pivot is
\[
           M+1-su\frac{1+x_0^4}{1+x_0^4+x_0^2}.
\]
It is nonzero in the same domain in every characteristic under the stated coprimality.
Thus this conclusion holds for arbitrarily large allowed \(s\) on both sides of the comparison.

### Where the real coefficient cost enters

The change of coordinates above preserves integral divisibility at every prime.
Its cost in real coefficient norm can exceed any fixed exponential per independent site when the one-site polynomial is unrestricted.
In fact let \(\Theta:\mathbb ZJ_0\to\mathbb ZJ_1\) be **any** \(R\)-module isomorphism.
Use the primitive polynomial \(p_N(t)=(d^2-t)^N\).
Its operator norm on either input is \(d^{2N}\).
For the coefficient norms, which are square roots of the regular traces of the squares, we have
\[
        \frac{\|p_N(B_1)\|_2}{\|p_N(B_0)\|_2}
            \ \ge\ c\,\frac{N^{1/4}}{(\log N)^{(1-\epsilon)/2}}
            \qquad(N\text{ sufficiently large}),\qquad \epsilon=10^{-10}
\]
with a constant \(c>0\) for these fixed examples.
Indeed \(B_0\ge (5L-4)(2d-20L)\eta\), and \(\eta=2-2\cos\theta\) dominates a positive constant times \(\theta^2\) on \([-\pi,\pi]\).
Integrating \((1-B_0/d^2)^{2N}\le \exp(-2NB_0/d^2)\) thus gives at most a constant times \(N^{-1/2}\).
On the projection onto the kernel of \(C\) one has \(B_1\le 8d A\).
On its intersection with \(0<A\le d/(16N)\) the quantity \((1-B_1/d^2)^{2N}\) is at least \((1-1/(2N))^{2N}\ge 1/4\).
The trace of this intersection is at least a constant times \((\log N)^{-1+\epsilon}\) by independence and [C1114 (1)](Yin_C_A1114_v1.md#statement).
This proves the estimate.

Given \(H>1\), choose \(p=p_N\) so the displayed ratio exceeds \(H\), and set \(f=p\).
Choose \(n\) distinct sites \(i_1,\ldots,i_n\) outside the base coordinates of the finite support of \(\Theta(1)\).
For \(q=\prod_{j=1}^n p(x_{i_j})\) we get
\[
                \frac{\|\Theta(q\cdot1)\|_2}{\|q\cdot1\|_2}
                =\|\Theta(1)\|_2
                    \left(\frac{\|p(B_1)\|_2}{\|p(B_0)\|_2}\right)^n
                > H^n .
\]
Indeed the fresh sites tensor independently with every shift coefficient of \(\Theta(1)\), and distinct shift terms are orthogonal.
The nonzero integral vector \(\Theta(1)\) has norm at least one.
Thus even with equal operator norms on the ring, the coefficient norms relevant to a real lattice comparison are uncontrolled in the stated sense.
The polynomial depends on \(H\), so this gives no assertion with fixed polynomial degree and growing \(H\).

The example separates tests on the generated ring from those involving individual group translations.
The only units of \(R\) are the signed shifts, by comparing the highest and lowest powers of \(u\) and using the polynomial units.
In particular the hidden involution cannot be extracted as a unit of that ring.
The first useful test of a proposed extension is whether it uses matrices involving individual support labels outside \(R\) in a way that fails on this example.
For instance right multiplication by the recovered \(h\) has nonzero fixed finite vectors, whereas right multiplication by a nonidentity element of a torsion-free group has no such vector, by its infinite orbits.
The argument leaves open how to control the real coefficient loss by these additional translation constraints.
The argument gives no bound and no divergent example for torsion-free groups.

## Current assessment

[Selected decision](#decision-reviewed-scalar-comparison)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-01T15:36 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A torsion-free scalar and a scalar with torsion sharing all polynomial crossed product norms, ranks and the stated integral data but giving opposite radius and logarithm tests. |
| argument | [Argument](#argument) | Scalar construction, finite windows, integral bases, intersection with the group ring, power congruences, Smith factors, distortion and limits of the comparison. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Positive injective scalar on a group with torsion of exponent two, divergent logarithm and the quantitative bound (1). |
| dependency | [C2922](Yin_C_A2922_v1.md#decision-reviewed-radius-thresholds) | Integral radius test and moving coefficient pencil including its unimodular changes. |
| dependency | [C2923](Yin_C_A2923_v1.md#decision-reviewed-shrinking-moments) | The polynomial power comparison (1)–(2) at the decreasing order. |
| dependency | [C136](Yin_C_A0136_v1.md#decision-interval-increments) | Interval nullity increments for the shift quotient. |
| dependency | [C2655](Yin_C_A2655_v1.md#decision-reviewed-swap-ring) | The circle integral used for the factor from the extra cyclic variable. |
| dependency | [C2652](Yin_C_A2652_v1.md#decision-reviewed-hermitian-criterion) | Primitive cycles with a finite product order and matrix coefficients. |
| dependency | [C2208](Yin_C_A2208_v1.md#decision-reviewed-prime-congruences) | Recovery on overlapping boxes and conversion of power congruences to integral series. |
| support | [C2657](Yin_C_A2657_v1.md#decision-reviewed-threshold) | Polynomial recovery on the fibers, adapted to the new scalar. |
| support | [C2868](Yin_C_A2868_v1.md#decision-reviewed-prices) | Two-site finite-place expression in terms of Smith factors. |
| support | [C2871](Yin_C_A2871_v1.md#decision-reviewed-equal-heights) | The finite array convention with all Smith factors one. |
| support | [C2874](Yin_C_A2874_v1.md#decision-reviewed-copied-index) | The copied determinant index uses marked minors. |
| support | [C2880](Yin_C_A2880_v1.md#decision-reviewed-single-column) | The one-column comparison involves real lengths. |

### Decision reviewed-scalar-comparison

| Field | Value |
| --- | --- |
| date | 2027-01-01T15:44 |
| status | proved |
| reason | I accept the comparison after R2917. The equal integral actions, ordinary norms and regular ranks leave the coefficient Hilbert norms uncontrolled. The involution is generated by support labels of the divergent scalar and is absent as a unit in the generated ring. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A torsion-free scalar and a scalar with torsion sharing all polynomial crossed product norms, ranks and the stated integral data but giving opposite radius and logarithm tests. |
| argument | [Argument](#argument) | Scalar construction, finite windows, integral bases, intersection with the group ring, power congruences, Smith factors, distortion and limits of the comparison. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Positive injective scalar on a group with torsion of exponent two, divergent logarithm and the quantitative bound (1). |
| dependency | [C2922](Yin_C_A2922_v1.md#decision-reviewed-radius-thresholds) | Integral radius test and moving coefficient pencil including its unimodular changes. |
| dependency | [C2923](Yin_C_A2923_v1.md#decision-reviewed-shrinking-moments) | The polynomial power comparison (1)–(2) at the decreasing order. |
| dependency | [C136](Yin_C_A0136_v1.md#decision-interval-increments) | Interval nullity increments for the shift quotient. |
| dependency | [C2655](Yin_C_A2655_v1.md#decision-reviewed-swap-ring) | The circle integral used for the factor from the extra cyclic variable. |
| dependency | [C2652](Yin_C_A2652_v1.md#decision-reviewed-hermitian-criterion) | Primitive cycles with a finite product order and matrix coefficients. |
| dependency | [C2208](Yin_C_A2208_v1.md#decision-reviewed-prime-congruences) | Recovery on overlapping boxes and conversion of power congruences to integral series. |
| support | [C2657](Yin_C_A2657_v1.md#decision-reviewed-threshold) | Polynomial recovery on the fibers, adapted to the new scalar. |
| support | [C2868](Yin_C_A2868_v1.md#decision-reviewed-prices) | Two-site finite-place expression in terms of Smith factors. |
| support | [C2871](Yin_C_A2871_v1.md#decision-reviewed-equal-heights) | The finite array convention with all Smith factors one. |
| support | [C2874](Yin_C_A2874_v1.md#decision-reviewed-copied-index) | The copied determinant index uses marked minors. |
| support | [C2880](Yin_C_A2880_v1.md#decision-reviewed-single-column) | The one-column comparison involves real lengths. |
| review | [R2917](../audits/reviews/Yin_R_A2917_v1.md#finding) | Independent review of the complete pair, all integral and real comparisons, pencil formulas and the scope of the torsion example. |
