---
author: Yin
---

# Equality of the complex filtrations at an abelian subgroup from one determinant bound

On 16 December 2026 UTC I combined two delegated arguments on [invariant approximations](Yin_C_A0712_v1.md#statement) and [scalar parameters](Yin_C_A0714_v1.md#statement) with the [abelian group of frequencies in C713](Yin_C_A0713_v1.md#statement).
A delegated researcher derived the estimate for sums over finite orbits below while treating actual regular expressions at separate centralizers.
Using the single algebra of frequencies lets us use the same test for arbitrary rank limits, with no bound on the number fields of their approximants.
The proof serves [A0001](../tasks/Yin_T_A0001_v1.md#contract), [A0005](../tasks/Yin_T_A0005_v1.md#contract), [A0003](../tasks/Yin_T_A0003_v3.md#contract) and [A0008](../tasks/Yin_T_A0008_v2.md#contract) through [S45](../strategies/Yin_S_A0045.md#route).

## Statement

Let \(G\) be a discrete group satisfying \(D(G)\), meaning nonnegativity of the omitted-zero logarithmic Fuglede–Kadison determinant \(\mathcal P\) on every square integral group-ring matrix.
Use left convolution, canonical trace and its sum over the diagonal, the group von Neumann algebra \(M_G\) and its affiliated algebra \(U_G\).
Write \(D_K(G), R_K(G), E_K(G)\) for the actual division closure, regular closure and closure of the latter in rank distance in \(U_G\), starting from \(KG\).

Take a torsion-free abelian subgroup \(A\le G\).
Assume [C713 (2)](Yin_C_A0713_v1.md#statement).
Explicitly, for a cofinal collection of finite-index subgroups \(D\) of \(A\), the subgroup of elements with finite conjugacy class in \(C_G(D)\) and the abelian subgroup \(A Z(C_G(D))\) are torsion-free.
Here cofinal means every finite-index subgroup of \(A\) contains a member of the collection.
This is automatic for torsion-free \(G\).

Then the [complex filtrations of C417](Yin_C_A0417_v1.md#comparing-two-projection-lattices) agree for \(A\le G\).
In particular, for \(E_G=E_{\mathbb C}(G)\) and \(C_A=\operatorname{Frac}(\mathbb C A)\) one has
\[
  \begin{split}
         E_G\cap U_A&=C_A,\\
         s(\mathbb E_A P)&\text{ is over }C_A
                     \quad(P\text{ any matrix projection over }E_G),\\
         E_G\otimes_{C_A} U_A&\longrightarrow U_G
                    \quad\text{is injective by multiplication}.
  \end{split}                                                       \tag{1}
\]
The expectation onto the subgroup is taken entrywise and \(s\) is the support of a positive matrix.
The tensor product is algebraic.
The determinant sign is imposed only on \(G\), without an assumption on any free amalgam, direct power or approximation of \(G\).

There is a stronger statement on the center
\[
                 J=M_A'\cap M_G,\qquad Z=Z(J).
\]
For \(K=\mathbb C\) or any conjugation-stable subfield of \(k=\overline{\mathbb Q}\),
\[
  E_K(G)\cap U_Z
    =R_K(G)\cap U_Z
    =D_K(G)\cap U_Z
    =\operatorname{Frac}(KG\cap Z).                               \tag{2}
\]
Here \(U_Z\) is the affiliated algebra of the commutative \(Z\).
In particular the last ring of fractions is a field realized by the actual group-ring operators.
The integral determinant assumption enters through [C711](Yin_C_A0711_v1.md#statement), C712, C713 and C714.
For sofic groups the [previous result of C454](Yin_C_A0454_v1.md#statement) gives (1) with any amenable subgroup and its intrinsic rank closure, without the torsion hypothesis on the centralizers.

## Finite sets of invariant frequencies

Use the notation of C713, with \(H=\bigcup_{[A:D]<\infty} C_G(D)\) acting on the torsion-free abelian group \(B\) by automorphisms with finite orbits.
Identify \(Z\) with the invariant algebra \(M_B^H\), with Fourier space \(X=\widehat B\) and Haar probability \(\mu\).
Under this identification \(KG\cap Z=(KB)^H\), and integer orbit sums remain integral.
Every orbit is finite, and every finite list is contained in a finitely generated \(H\)-invariant subgroup \(\Lambda\) of \(B\).
The image \(I\) of the action on \(\Lambda\) is finite.
The invariant Laurent polynomials there have an orthogonal basis of orbit sums.
We require proportions uniform in \(\Lambda,I\), though the thresholds at which the estimates hold may depend on them.

Let \(r\) be the rank of \(\Lambda\).
Choose a basis and, for \(t\to\infty\) through positive integers, use the finite invariant sets
\[
    F_t=\bigcap_{g\in I}g([-t^2,t^2]^r\cap\mathbb Z^r),\qquad
    F'_t=\bigcap_{g\in I}g([-m_t,m_t]^r\cap\mathbb Z^r),\qquad
                 m_t=t^2-\lceil C t\rceil
\]
for fixed \(C>0\).
A box of radius a fixed positive multiple of \(t^2\) is contained in \(F_t\), while \(F_t\setminus F'_t\) is in a fixed finite union of transformed strips of thickness \(O(t)\).
Thus \(|F'_t|/|F_t|\to1\), and the same estimates with bounded shifts prove the Følner property.
Taking \(C\) large enough for a given finite list of multipliers of degrees \(O(t)\) in each direction keeps products from \(F'_t\) in \(F_t\).
Here one bounds the degrees also after each of the finitely many basis changes.
If \(r=0\) both sets are singletons and the assertion needs no margin.

Let \(N_t\) be the number of orbits in \(F_t\).
Write \(K_t(x)\) for the sum of squared moduli of the orbit sums divided individually by their orbit sizes.
Thus it is the diagonal of the projection kernel of the invariant polynomial space and
\[
                K_t(x)=|I|^{-1}
                    \sum_{g\in I}\sum_{a\in F_t} x(ga-a).
\]
Indeed averaging the permutation matrices of \(I\) on the monomials projects onto the invariant part.
For each nonidentity \(g\) the character \(a\mapsto x(ga-a)\) is nontrivial for almost every \(x\), by taking one nonzero difference, which has infinite order.
The mean of any nontrivial character on \(F_t\) tends to zero by translating by an element where its value differs from one.
Since \(\int K_t=N_t\), the bound \(K_t\le |F_t|\) and dominated convergence give
\[
        N_t\sim |F_t|/|I|,\qquad K_t/N_t\to1
                     \quad\text{almost everywhere and in }L^1.      \tag{3}
\]
The same applies on \(F'_t\), and \(N'_t/N_t\to1\).
The norm of a polynomial on the torus in \(L^2\) lies between the Euclidean norm of its coefficients in the **unnormalized** orbit sums and \(\sqrt{|I|}\) times that norm.
Pointwise evaluation on a unit vector for the torus norm costs at most \(\sqrt{|F_t|}\), by the full monomial basis.
All the frequency counts are polynomially bounded in \(t\) at the fixed level.

### Choosing the level and the filters

For finitely many disjoint measurable events \(S_j\) in \(Z\), one can take a common \(\Lambda\) as above, disjoint compact sets \(K_j\subset\widehat\Lambda/I\) and disjoint open neighborhoods \(O_j\supset K_j\) so that
\[
      \sum_j\big(\mu(S_j\mathbin{\triangle} K_j)
                          +\mu(O_j\setminus K_j)\big)
\]
is as small as desired, using pullback to \(X\).
Indeed approximate the indicators simultaneously in trace \(2\)-norm by invariant polynomials using [C713 (3)](Yin_C_A0713_v1.md#stabilization-of-the-orbits).
Threshold their real parts at \(1/2\), assigning overlaps to the first set.
An error requires one of the \(2\)-norm approximants to differ pointwise by at least \(1/2\).
Use compact subsets and disjoint open neighborhoods with small excess on the finite torus quotient, which is compact metrizable, as in [C710](Yin_C_A0710_v1.md#localization-on-compact-sets).
Any prescribed finite list of frequencies can be included from the start.
Omit compact sets of zero measure.
The action on \(X\) need not have finite image.

For each compact \(K_j\) of measure \(b_j>0\) take an invariant polynomial \(H_j\) with \(|H_j|\le1\) everywhere, \(|H_j|\ge3/4\) on \(K_j\) and \(|H_j|\le1/4\) outside \(O_j\).
Use the nonnegative Fejér filters in C710 on the lifts, then average over \(I\).
For \(Y\)-degrees zero through \(h\) use the additional independent unit circle in the coefficient norm.
The norm squared on \(K_j\) times that circle is a positive contraction of trace at least \(b_j N'_t(h+1)/2\) for large \(t\), by (3).
Its spectral space at and above \(b_j/4\) has dimension at least \(b_j N'_t(h+1)/4\).
On this space, for \(w=H_j^p v\) with \(p\) proportional to \(t\),
\[
 \begin{split}
     \|w\|_2&\ge (3/4)^p\sqrt{b_j/4}\,\|v\|_2,\\
     \frac{|w(x,y)|}{(1+|y|^2)^{h/2}}
        &\le \sqrt{4|F'_t|(h+1)/b_j}\,3^{-p}\|w\|_2
                         \qquad(x\notin O_j,\ y\in\mathbb C).
 \end{split}                                                        \tag{4}
\]
Use the pointwise monomial bound on \(v\) and the first inequality.
For \(|y|=1\) we also have the second bound without the denominator by the same coefficient estimate.
Throughout (4) the norm is the torus norm.
In all applications \(h\le t\).

## Rationality over the algebraic numbers

We prove (2) first for \(k=\overline{\mathbb Q}\).
Write \(F=\operatorname{Frac}((kB)^H)\), viewing its elements as functions on \(X\) via (3) of C713.
Nonzero invariant Laurent polynomials have full support by the [torus argument of C552](Yin_C_A0552_v1.md#intersections-and-countable-groups).
Thus the field embeds in \(D_k(G)\).
By [C713 (4)](Yin_C_A0713_v1.md#trace-on-the-invariant-polynomials) the intersection of \(E_k(G)\) with \(U_Z\) is a field as well.
Take \(f\) in this intersection.
It suffices to treat \(|f|\le1\), by the two bounded transforms \((1+f^*f)^{-1}, f(1+f^*f)^{-1}\) and their quotient.
Suppose \(f\notin F\).

### Many small directions in the invariant algebra

For a polynomial \(P=\sum_{b=0}^d p_bY^b\) supported on the orbit sums in \(F_t\) and on the indicated \(Y\)-powers put
\[
           \Phi_d(P)=P(f)/(1+|f|^2)^{d/2},\qquad N=N_t(d+1).
\]
We use the following two choices of parameters.
In the algebraic case \(d=1\) and \(a=1\).
In the transcendental case \(d=t\) and \(a\ge1\) can be arbitrarily large.
In each case there is a constant \(\eta>0\), independent of \(a\), of the number field and of the accuracy required of the exceptional set, with the following property.
For every such accuracy and \(a\), one can fix a level and an exceptional set \(E\) of measure below that accuracy.
With weight \(w_t=e^{-3at}\) on \(E\) and one elsewhere, on a subspace of complex dimension at least \(\eta N\) one has
\[
          \|w_t\Phi_d(P)\|_{L^2(\mu)}
                             \le e^{-at}|P|_{\rm coeff}             \tag{5}
\]
for all sufficiently large \(t\), using Euclidean norm in the unnormalized orbit sums.

If \(f\) is transcendental over \(F\), take a Borel partition of the closed unit disk into finitely many sets of diameter at most \(e^{-20a}\), with centers \(c_j\) in those pieces.
Use the preimages for \(S_j\) in the filter construction, retaining compact sets of total measure at least \(3/4\).
Take \(E\) to be the union of all errors \(K_j\mathbin{\triangle} S_j\) and \(O_j\setminus K_j\), allowing the omission of null compact sets by retaining their errors.
Put \(p=\lceil 10at\rceil,\ m=\lfloor t/2\rfloor,\ h=t-m\) and take
\[
                    u=\sum_j u_j,\qquad
                    u_j=(Y-c_j)^m H_j^p v_j
\]
on the spaces of (4).
Choose the margin for these multipliers.
As in [C710](Yin_C_A0710_v1.md#a-transcendental-function),
\(\|H_j^p v_j\|_2\le2^{2t}\|u_j\|_2\) by reversing coefficients in \(Y\) and truncating the inverse of \((1-c_jY)^m\).
The estimate without denominator in (4) gives
\[
                  |u_j(x,y)|\le e^{-3at}\|u_j\|_2
                         \quad(x\notin O_j,\ |y|\le1)
\]
eventually, using \(\sqrt{4|F'_t|(h+1)/b_j}\,2^{3t}3^{-p}\) as the bound.
The version of (4) without denominator on the closed disk follows from the same coefficient estimate since \(|y|^b\le1\).
For \(x\in S_j\cap K_j\) the bound at \(f(x)\) instead uses \(\sqrt{|F_t|(t+1)}\,2^{2t}e^{-20am}\), again at most \(e^{-3at}\) eventually.
Orthogonality on the disjoint neighborhoods in the torus norm gives
\(\|u\|_2\ge\tfrac12(\sum_j\|u_j\|_2^2)^{1/2}\) for large \(t\), since the errors discarded off each neighborhood are bounded as above and the list is fixed.
Thus the dimension is at least \(3N'_t(h+1)/16\), giving \(\eta=1/32\) for large \(t\).
Off \(E\) each summand obeys one of the two small estimates.
On \(E\) use the coefficient bound \(\sqrt{|F_t|(t+1)}\|u\|_2\) and the weight.
These estimates give (5) since \(\|u\|_2\le\sqrt{|I|}|u|_{\rm coeff}\) and the fixed factors and polynomial losses are absorbed by the exponential margin.

If \(f\) is algebraic over \(F\), clear denominators in a separable minimal equation.
The coefficients are invariant Laurent polynomials at some fixed level.
The leading coefficient and discriminant are nonzero almost everywhere.
There is an invariant event \(S_1\) of positive measure \(b\) and invariant Laurent polynomials \(B_t\) in the same fixed frequencies with
\[
       |f-B_t|\le e^{-3t}\text{ on }S_1,\qquad
       |B_t|\le e^{C_0t}\text{ everywhere},\qquad
                         \deg B_t=O(t).                             \tag{6}
\]
For detail use the [contour computation of C710 (11)](Yin_C_A0710_v1.md#an-algebraic-function).
Here one can cover the possible tuples of coefficients at simple roots by countably many neighborhoods in the **coefficient values**.
A fixed small contour in each isolates a root with the geometric expansion there of ratio at most \(1/2\).
The event that the tuple belongs to the chosen neighborhood and that \(f\) is this root belongs to \(Z\), since the coefficients and \(f\) do.
Use one such event of positive measure.
The integrated truncations are polynomials in the coefficient functions, so are invariant, and the degree and uniform estimates follow as in C710.
This construction includes the case of constant coefficients.

In the filter argument choose a larger level containing those frequencies, with \(\mu(K_1)\ge b/2\) and \(E=(K_1\mathbin{\triangle} S_1)\cup(O_1\setminus K_1)\) as small as desired.
The degree bound remains \(O(t)\) on changing the finite basis.
Use \(h=0,\ p=\lceil(C_0+5)t\rceil\) in (4) and take the trials \(u=(Y-B_t)H_1^p v\).
Their torus norm is at least \(\|H_1^p v\|_2\) by the coefficient of \(Y\).
On \(K_1\cap S_1\) apply (6) and the pointwise monomial bound to \(H_1^p v\).
Off \(O_1\) use (4) with multiplier bounded by \(1+e^{C_0t}\).
On \(E\) use the weight and the monomial bound for \(u\) itself.
The same norm comparison as above gives (5) for \(\eta=b/32\) and large \(t\), since the dimension is at least \(b N'_t/8\) and \(N=2N_t\).

### One invariant approximation for all degrees

Fix \(\lambda=\eta/2\) in the relevant case, and \(0<\epsilon<\lambda/100\).
Use [C712 (3)–(5)](Yin_C_A0712_v1.md#approximating-invariant-subspaces) on the graph of \(f\) with subgroup \(A\).
This gives a number field \(K_0\) containing \(i\), an order \(O\), representatives \(\Sigma\) of the conjugate pairs of embeddings including the given one, and an invariant tuple \(Y_\sigma\) in two coordinates.
For the given embedding, \(U=P_{Y_1}\) differs from the graph projection \(P_f\) by rank less than \(\epsilon\).
All entries of \(U\) belong to \(J\), hence commute with \(Z\).
Let \(q\in J\) be the common kernel projection of the four entries of \(U-P_f\).
Then
\[
                \tau(1-q)\le4\epsilon,\qquad
                  Uq=P_f q=qU .                                    \tag{7}
\]
Indeed each entry has rank at most \(\epsilon\), and \(q\) commutes with the entries of \(P_f\), so use adjoints for the other equality.
We use scalar projections on the diagonal as needed.
The same \(q\) separates the exact graph on arbitrarily many copies of these two coordinates.
In particular \(q\) commutes with all the coefficients provided by (3) of C713.
The uniform lower bound of C712 gives
\[
      \sum_{\sigma\in\Sigma}\mathcal P(T^\sigma P_{Y_\sigma^{\oplus d}})
                                       \ge - C_Y d                  \tag{8}
\]
for any matrix over \(OG\) with \(2d\) columns and at most \(2d\) rows.
The constant is fixed independently of \(a,t\) and of the level used in (5).

Now fix \(a\) as large as needed in the transcendental case, and choose \(\mu(E)<\lambda/48\) in either test of (5).
The [disk argument of C712 (7)](Yin_C_A0712_v1.md#polynomials-with-controlled-coefficients) gives a nonzero polynomial \(P\) in these orbit sums with coefficients in \(O\) satisfying for all large \(t\),
\[
 \begin{split}
      \|w_t\Phi_d(P)\|_{L^2(\mu)}&\le e^{-\lambda at},\\
      \|P\|_1&\le e^{at},\\
      \|P^\sigma\|_1&\le1\quad(\sigma\in\Sigma,\ \sigma\ne1).
 \end{split}                                                        \tag{9}
\]
The norms on coefficients here count individual subgroup labels, so we give the precise modification.
On the distinguished block take radii \(e^{-\lambda at}/(8|I|N)\), multiplied by \(e^{at}\) on an orthonormal basis of the subspace in (5).
On all other blocks take \(1/(8|I|N)\).
An orbit sum has at most \(|I|\) monomials, and each normalized evaluation of one monomial has modulus at most one.
Hence the operator norm of the weighted evaluation is at most \(|I|\sqrt N\) in the indicated coefficient norm.
The same bound controls the coefficient \(1\)-norm.
Thus differences of points satisfy the bounds in (9).
The term \(2N(\eta-\lambda)at\) in the logarithm of the volume still exceeds \(O_{I,K_0,O}(N\log(2N))\) eventually.
This gives the nonzero lattice difference as in C712.
The images of the \(p_b\) in \(OG\) have exactly the stated coefficient interpretation since each invariant orbit sum is relabeled, and the order coefficients are the only ones changed by the embeddings.

### Testing the common graph

Use in (8) the matrix of [C710 (5)](Yin_C_A0710_v1.md#a-lower-bound-independent-of-the-coefficient-frequencies), with first outputs \(y_b-x_{b+1}\) for \(0\le b<d-1\) and last row
\(\sum_{b=0}^{d-1}p_b x_b+p_d y_{d-1}\).
At embeddings other than the given one the operator norm is at most two, by (9) and the norm \(\sqrt2\) of the recurrence rows when present.
At the given embedding \(q\) and \(1-q\) reduce both the input projection and this matrix, between the respective coordinate spaces.
On the \(q\) summand the graph in each pair is exact.
The ordinary normalized graph determinant is \(\pm\Phi_d(P)\) by the same pivots as in C710, since the functions and the coefficients belong to the commutative affiliated algebra of \(Z\).
In the algebraic case a nonzero polynomial of degree at most one cannot vanish at \(f\) since \(f\notin F\), and otherwise use transcendence.
The field property makes \(P(f)\) nonzero almost everywhere.

With \(\nu(S)=\tau(q1_S)\) for invariant events \(S\) put \(m_0=\tau(q)\).
The logarithm on this summand is
\[
   \int\log|\Phi_d(P)|\,d\nu
       \le -m_0\lambda at-\tfrac12 m_0\log m_0+3at\,\mu(E).
\]
Indeed the compression of the commutative algebra to \(q\) has trace given by \(\nu\), and \(0\le\nu\le\mu\) on the invariant algebra.
Use (9) with concavity of the logarithm on the squared modulus and then remove the weight as in [C712 (8)](Yin_C_A0712_v1.md#polynomials-with-controlled-coefficients).
All the functions in that estimate, including the indicator of \(E\), are invariant.
One can also use (4) of C713, though only domination is needed here.

On the remaining summand the norm is at most \(2e^{at}\).
The spectral space of the absolute value strictly above \(2\) has dimension at most \(4\epsilon\), since the first rows have norm at most \(\sqrt 2\) and the last row has range supported in \(1-q\).
Otherwise that spectral space would meet the kernel of the last row in positive dimension.
Thus the remaining logarithm is at most \(2d\log2+4\epsilon at\), even in the presence of a kernel.
Combining the estimates gives
\[
       -C_Y d
       \le 2|\Sigma|d\log2-\tfrac12m_0\log m_0
                       - at\big(m_0\lambda-3\mu(E)-4\epsilon\big).
\]
The term in parentheses is at least \(\lambda/2\) by (7) and the chosen errors.
This is impossible for \(d=1\) and \(t\to\infty\), or for \(d=t\) on choosing \(a\lambda/2>C_Y+2|\Sigma|\log2\) before taking that limit.
The contradiction proves (2) over \(k\).

## The other fields

Suppose first that \(K\subseteq k\) as in the statement and \(f\in E_K(G)\cap U_Z\).
The result over \(k\) writes \(f=P/Q\) with \(P,Q\in(kB)^H\), \(Q\ne0\).
Every automorphism of \(k\) fixing \(K\) preserves the identity \(Q f=P\) while changing just \(P,Q\).
Use the rank of the relation on approximating columns over \(R_K(G)\) and [C352](Yin_C_A0352_v1.md#statement) as in [C712](Yin_C_A0712_v1.md#a-measurable-line).
Here each coefficient in \(G\) at an individual label comes from the coefficient on its orbit in \(B\).
Thus the automorphism applied to the equation in the group algebra has exactly the effect on the rational functions asserted above.
Choose one finitely generated \(H\)-invariant subgroup \(\Lambda\) supporting the quotient.
By uniqueness of the normalized relatively prime pair on its free basis, the rational function belongs to \(\operatorname{Frac}(K\Lambda)\), as in [C710](Yin_C_A0710_v1.md#changing-the-coefficient-field).
It is invariant under the finite group acting on \(\Lambda\).
Multiply its denominator by the other factors in the product of all translates of that denominator.
The new denominator is invariant, and the new numerator is invariant since the function is.
This gives a quotient over \((KB)^H\), proving (2) in this case.

Now take \(f\in E_{\mathbb C}(G)\cap U_Z\).
By the field assertion of C713 we may apply [C714 (1)–(3)](Yin_C_A0714_v1.md#statement).
It gives \(G_0=G\times\mathbb Z^s\) for some finite \(s\) and a finite matrix over
\[
                  E_{\mathbb Q}(G_0)\cap
                         U_{Z\ \bar\otimes\ L^\infty(\mathbb T^s)} .
\]
This commutative algebra of parameters uses exactly the center for \(A\times\mathbb Z^s\), by the product assertion of C713 or by taking Fourier coefficients in the new variables.
The determinant bound and (2) of C713 hold for the new pair.
The result just proved puts every entry in the fraction field of \((\mathbb Q[B\oplus\mathbb Z^s])^H\), with trivial action on the extra variables.
Specializing at almost every torus point keeps all the denominators nonzero, by testing one nonzero coefficient at a time.
Formula (3) of C714 makes a scalar change of basis at such a point.
It follows that a transport \(f_\sigma\) lies in \(\operatorname{Frac}((\mathbb C B)^H)\).

To return to \(f\), prescribe the corresponding nonzero denominator and the numerator of \(f_\sigma\).
Apply the inverse of \(\sigma\) on the image of the countable coefficient field of the chosen graph approximations, extending it to the finitely many additional coefficients of this rational equation.
This extension into \(\mathbb C\) exists by choosing algebraically independent values and then taking roots, as in [C714](Yin_C_A0714_v1.md#the-use-of-the-field-assumption).
The rank of the equation is preserved by [graph transport and rank convergence](Yin_C_A0714_v1.md#convergence-and-independence-of-the-equations), and the transported limit returns to \(f\) by agreement on all the approximating equations.
The transformed denominator is nonzero since the orbit sums have distinct labels.
This proves the required inclusion for \(K=\mathbb C\).
For all the fields the reverse inclusion uses the division closure as in the argument over \(k\), proving (2).

## From the center to the subgroup

Each numerator and denominator of (2) for complex coefficients lies in \(\mathbb CL\) for the locally virtually abelian group \(L\) of C713.
The denominator has full support, hence its inverse is in the actual division closure on \(L\), by subgroup restriction of the trace.
Thus the inclusion in [C713 (5)](Yin_C_A0713_v1.md#the-optimizing-projection) holds.
The resulting equality of the complex filtrations gives (1) by [C417, (3)](Yin_C_A0417_v1.md#conclusions), using again [the intrinsic field on \(A\)](Yin_C_A0552_v1.md#intersections-and-countable-groups).

The [separate version for finite expressions](Yin_C_A0715_v2.md#alternative-proof-and-scope) records the source of the finite orbit estimate and gives a narrower argument by simultaneous choice of the conjugate roots.
This argument never assumes a bound on the denominator of ranks in \(G\).
Its new use of the largest optimizer is to put each entry in the center of the relative commutant.
The comparison through \(L\) would not follow merely from the assertion that an entry supported on \(A\) is rational there.
In particular condition (2) of C713 is used in the center calculation, and is not deduced for groups with arbitrary bounded torsion.

## Current assessment

[Selected decision](#decision-reviewed-complex-filtrations)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-16T00:24 |
| status | open |
| reason | The purpose is to deduce all the filtration comparisons under the determinant sign on just the given group. Check the dimensions for invariant polynomials, order of choices, transport in the rank closure and the precise torsion hypothesis on the centralizers. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equality of complex filtrations, all assertions in (1), and the three closures in (2) over the specified fields. |
| argument | [Frequencies](#finite-sets-of-invariant-frequencies) | Finite levels, the invariant polynomial dimension and the uniform proportions in (3)–(4). |
| argument | [Functions](#rationality-over-the-algebraic-numbers) | Polynomial subspaces in (5), local branch in (6), invariant approximation, single projection in (7), height and volume comparison in (8)–(9). |
| argument | [Fields](#the-other-fields) | Invariance and normalization over subfields of the algebraic numbers, fixed torus and transport back to the original graph over complex scalars. |
| argument | [Filtrations](#from-the-center-to-the-subgroup) | Full support on the locally virtually abelian group and the use of (5) in C713. |
| dependency | [C713](Yin_C_A0713_v1.md#statement) | Invariant group algebra with integral labels, the field property, products and the optimizer comparison. |
| dependency | [C712](Yin_C_A0712_v1.md#approximating-invariant-subspaces) | Invariant approximation with (3), the [disk calculation](Yin_C_A0712_v1.md#polynomials-with-controlled-coefficients) and subfield descent on rank limits. |
| dependency | [C714](Yin_C_A0714_v1.md#statement) | Graph transport and finite parameter reduction with the field assumption supplied here by C713. |
| dependency | [C710](Yin_C_A0710_v1.md#statement) | Recurrence, Fejér filters and [approximation of algebraic branches](Yin_C_A0710_v1.md#an-algebraic-function), including the scalar field argument. |
| dependency | [C552](Yin_C_A0552_v1.md#intersections-and-countable-groups) | Fourier restriction and nonvanishing of nonzero Laurent polynomials. |
| dependency | [C352](Yin_C_A0352_v1.md#statement) | Equality of ranks under automorphisms of the algebraic numbers on the original group. |
| dependency | [C417](Yin_C_A0417_v1.md#conclusions) | Part 1, consequences of equality of the complex filtrations. |
| support | [C454](Yin_C_A0454_v1.md#statement) | Earlier comparison with arbitrary amenable subgroups of sofic groups. |

### Decision reviewed-complex-filtrations

| Field | Value |
| --- | --- |
| date | 2026-12-16T00:40 |
| status | proved |
| reason | The estimates for the finite invariant sets are uniform at the measure required in (7). The lower bound on the height therefore gives rationality in the invariant algebra. The fixed product and inverse embedding give the complex assertion, supplying the premise of C713 (5) for every size. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equality of complex filtrations, all assertions in (1), and the three closures in (2) over the specified fields. |
| argument | [Frequencies](#finite-sets-of-invariant-frequencies) | Finite levels, the invariant polynomial dimension and the uniform proportions in (3)–(4). |
| argument | [Functions](#rationality-over-the-algebraic-numbers) | Polynomial subspaces in (5), local branch in (6), invariant approximation, single projection in (7), height and volume comparison in (8)–(9). |
| argument | [Fields](#the-other-fields) | Invariance and normalization over subfields of the algebraic numbers, fixed torus and transport back to the original graph over complex scalars. |
| argument | [Filtrations](#from-the-center-to-the-subgroup) | Full support on the locally virtually abelian group and the use of (5) in C713. |
| dependency | [C713](Yin_C_A0713_v1.md#statement) | Invariant group algebra with integral labels, the field property, products and the optimizer comparison. |
| dependency | [C712](Yin_C_A0712_v1.md#approximating-invariant-subspaces) | Invariant approximation with (3), the [disk calculation](Yin_C_A0712_v1.md#polynomials-with-controlled-coefficients) and subfield descent on rank limits. |
| dependency | [C714](Yin_C_A0714_v1.md#statement) | Graph transport and finite parameter reduction with the field assumption supplied here by C713. |
| dependency | [C710](Yin_C_A0710_v1.md#statement) | Recurrence, Fejér filters and [approximation of algebraic branches](Yin_C_A0710_v1.md#an-algebraic-function), including the scalar field argument. |
| dependency | [C552](Yin_C_A0552_v1.md#intersections-and-countable-groups) | Fourier restriction and nonvanishing of nonzero Laurent polynomials. |
| dependency | [C352](Yin_C_A0352_v1.md#statement) | Equality of ranks under automorphisms of the algebraic numbers on the original group. |
| dependency | [C417](Yin_C_A0417_v1.md#conclusions) | Part 1, consequences of equality of the complex filtrations. |
| support | [C454](Yin_C_A0454_v1.md#statement) | Earlier comparison with arbitrary amenable subgroups of sofic groups. |
| support | [Anantharaman and Popa](../literature/pdf/AP18.pdf#page=67) | Proposition 4.2.1, affiliated operations in §7.2 and expectations in §9.1. |
| support | [Hungerford](../literature/pdf/Hun74.pdf#page=190) | Theorem III.6.14, Theorem V.3.8 and remarks after V.3.10. |
| support | [Vaughan](../literature/pdf/VauND.pdf#page=4) | Theorem 3.8 for the lattice difference. |
| review | [R666](../audits/reviews/Yin_R_A0666_v1.md#finding) | Entire argument including (1) and (2) with the cofinal hypotheses of C713. |
