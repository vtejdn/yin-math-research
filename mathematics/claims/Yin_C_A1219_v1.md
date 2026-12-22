---
author: Yin
---
# Recovering all logarithmic limits from the center

A coefficient in the center can be put inside a polynomial test.
For example \(z-b\) tests whether the parameter follows a given diffuse central variable \(b\).
[Testing scalar polynomials on every fixed central cut](Yin_C_A1218_v1.md#why-central-weights-alone-need-not-suffice) can miss this relation.
With central coefficients, scalar tests suffice for all matrices, even with arbitrary affiliated coefficients and a nonseparable center.

I obtained the result for Yin on 22 December 2026 UTC for the comparison of limits over a fixed coefficient algebra in [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [A0008](../tasks/Yin_T_A0008_v2.md#contract).
The representation and its trace may change.
The proof uses the scalar criterion of [C1218](Yin_C_A1218_v1.md#scalar-tests), a measurable choice of polynomial tests and the uniform comparison of [C1157](Yin_C_A1157_v1.md#two-kinds-of-data).

## Statement

### Central scalar data

Fix a von Neumann algebra \(\mathcal M\) with faithful normal tracial state \(\tau\).
Let \(Z\) be its center.
For a finitely generated unital commutative complex star algebra \(A\), put
\[
  E=L^0(\mathcal M),\qquad F=L^0(Z),\qquad
  S=E\otimes_{\mathbb C} A,\qquad T=F\otimes_{\mathbb C} A .
\]
Fix a finite tuple \(z\) of selfadjoint generators of \(A\).
Use unital star homomorphisms \(\pi:S\rightarrow L^0(\mathcal N)\) where \(\mathcal N\) has faithful normal tracial state \(\tau'\) and \(\tau'\pi=\tau\) on \(\mathcal M\).
For \(L>0\) and a complex number \(s\) write
\[
 \rho_L(s)=\min(1,|s|^{1/L}),\qquad
 H_L^\pi(f)=\tau'\rho_L(|\pi(f)|)\quad(f\in T).
\]
Use \(B_L(\pi(X))\) for the integral of \((1-L^{-1}\log^-s)_+\) against the singular measure with summed trace, counting zero with integrand zero.
Use the joint functional calculus to set
\[
 d_{\delta,L}^\pi=\tau'\big(\mathbf 1_{\{\|\pi(z)\|_\infty>e^{\delta L}\}}\big)
 \qquad(\delta>0),
\]
where the maximum is taken pointwise over the coordinates, with empty maximum zero.
Allow nets with \(L_i\rightarrow\infty\) and \(d_{\delta,L_i}^{\pi_i}\rightarrow0\) for every \(\delta>0\).

For every simultaneous limit of the indicated form set
\[
    r_t(X)=\lim_i B_{tL_i}(\pi_i(X))
      \quad(t>0,\ X\text{ any matrix over } S),\qquad
    h(f)=\int_0^\infty t e^{-t}r_t(f)\,dt\quad(f\in T).                 \tag{1}
\]
The map \(r\mapsto h\) is an affine homeomorphism in pointwise topologies onto the functions \(h:T\rightarrow\mathbb R\) satisfying
\[
 \begin{split}
   h(c)&=\tau(\operatorname{supp}|c|) \qquad(c\in F),\\
   0\le K_f&\le K_1,\qquad K_{f+g}\le K_f+K_g,\qquad
     K_{f_1^2}\le K_{\sum_j f_j^*f_j},\qquad
     K_f=[h(f b_i b_l)]_{i,l}.
 \end{split}                                                          \tag{2}
\]
Use all elements of \(T\) and all nonempty finite lists, with the same \(b_i\) in each comparison.
All comparisons are in positive semidefinite order.
The first line includes the two normalizations.

It suffices for convergence in (1) that \(H_{L_i}^{\pi_i}(f)\) converge for every \(f\in T\), and their limits are exactly \(h(f)\).
In both this test and the determination of \(r\), even \(Z\otimes_{\mathbb C} A\) suffices.
All the laws of \(L_i^{-1}\log^-|\pi_i(X)|\) converge weakly on \([0,\infty]\), counting the kernel at infinity.
For a matrix of width \(m\) the limit has mass \(m\) and distribution function
\[
                      \partial_t^+\big(t r_t(X)\big)\qquad(t>0).       \tag{3}
\]
These conclusions require no determinant integrability.

### Finite accuracy and extreme points

For every \(X,t\) in (1) and \(\epsilon>0\) there are finitely many \(f_j\in Z\otimes_{\mathbb C} A\), real \(a_j\), \(\delta>0\) and \(L_0>0\) with
\[
       \left| B_{tL}(\pi(X))-\sum_j a_j H_L^\pi(f_j)\right|<\epsilon
       \qquad(L>L_0,\ d_{\delta,L}^\pi<\delta).                        \tag{4}
\]
The choices work for all the representations above.
Every prescribed limit can be approximated on any finite list of its observations to any given accuracy, with any given positive bound on \(d_{\delta,L}^\pi\) for a prescribed \(\delta>0\), at **every sufficiently large** \(L\).
For this it suffices to take finite direct sums of central corners of \(\mathcal M\), with the diagonal representation of \(E\) and with \(z\) acting by central selfadjoint affiliated elements.

For each \(f\in T\) there is a unique \(0\le h_f\le1\) in \(Z\) satisfying
\[
                \tau(p h_f)=h(p f)\qquad(p\text{ a projection in } Z).
\]
The extreme limits are precisely those with
\[
                           h_{f^2}=h_f^2 \qquad(f\in T).               \tag{5}
\]
Equivalently the functions \(f\mapsto h_f\) at the extreme limits satisfy all the multiplicative and maximum identities in [C1218, (4)](Yin_C_A1218_v1.md#the-geometric-points-and-the-matrix-law) with values in \(Z\), where the triangle bound is an inequality.
In particular \(h_c=\operatorname{supp}|c|\) for \(c\in F\) at every limit.

One can require the approximants to be \(N\) equally weighted copies of \(\mathcal M\), for a given integer \(N\ge1\), with the diagonal inclusion and with central parameters in each copy.
The only restrictions concern atoms of \(Z\).
Use the probability \(\beta\) of (6) below.
For each nonzero minimal projection \(p\) of \(Z\), its conditional probability given \(x(p)=1\) must be an average of \(N\) point masses, with repetitions allowed.
This condition is necessary and sufficient.
In particular one copy suffices for every extreme limit, and also for **every** limit when \(Z\) is diffuse.

## Argument

### The center as a marginal

Use the compact space \(K\) of [C1218, (4)](Yin_C_A1218_v1.md#the-geometric-points-and-the-matrix-law) with \(T\) in place of its parameter algebra and \(v_x(f)=-\log x(f)\).
Thus \(x:T\rightarrow[0,1]\) is multiplicative, vanishes at zero and takes value one on nonzero complex constants.
It satisfies the maximum triangle inequality and
\(x(\sum f_j^*f_j)=\max_j x(f_j)^2\).
The [kernel argument](Yin_C_A1218_v1.md#recovering-a-measure-by-multiplication) uses no finite generation.
It identifies the solutions of (2) with the regular probabilities \(\beta\) on \(K\) such that
\[
           h(f)=\int x(f)\,d\beta(x),\qquad
           \beta\{x:x(p)=1\}=\tau(p)\quad(p\text{ a projection in } Z). \tag{6}
\]
Indeed \(x(p)\) takes values zero and one and \(x(c)=x(\operatorname{supp}|c|)\) for \(c\in F\), by the partial inverse in \(F\).
The probabilities in (6) form a compact convex space.
Moreover \(x\) on projections respects Boolean operations.
Multiplication gives intersection, and the maximum bound for \(1=p+(1-p)\) together with \(p(1-p)=0\) gives complements.

Consequently sending \(p\) to \(x\mapsto x(p)\) defines a unital star homomorphism
\(Z\rightarrow C(K),\ b\mapsto\widehat b\), using simple functions first and then uniform approximation.
For a probability in (6) this homomorphism preserves traces, hence is injective.
Generally \(\widehat b(x)\) for \(b\in Z\) differs from \(x(b)\).
For a measurable \(0\le g\le1\) on \(K\) there is a unique \(0\le b_g\le1\) in \(Z\) with
\[
                 \tau(a b_g)=\int\widehat a\,g\,d\beta
                                          \qquad (a\in Z).            \tag{7}
\]
Indeed the functional is bounded in the \(L^2\) norm.
Apply the Hilbert space representation theorem and test on spectral projections in the abelian algebra to obtain the stated bounds.
This gives \(h_f\) with \(g(x)=x(f)\) and verifies the formula on \(F\).

The difference \(D(x)=x(f)-\widehat h_f(x)\) has integral zero against every \(\widehat a\).
If \(D\) is not zero almost everywhere, \((1\pm D)\beta\) give distinct probabilities in (6) averaging to \(\beta\).
Also
\[
              \int D^2\,d\beta=\tau(h_{f^2}-h_f^2).
\]
Thus (5) forces \(D=0\) almost everywhere for each \(f\).
Conversely, those almost everywhere equalities give all the indicated identities in \(Z\) by trace preservation, including (5).
Only finitely many equalities at a time are needed.
In any proper convex decomposition of \(\beta\) the same equalities hold almost everywhere in both components by absolute continuity.
Their coordinate integrals then agree by the common marginal.
Uniqueness in (6) gives equality of the probabilities.
This proves the assertion about extremes once the affine identification is established.

### Necessity and convergence for central polynomials

The restriction of \(\pi\) to \(\mathcal M\) is bounded by the square argument of [C1218](Yin_C_A1218_v1.md#arbitrary-representations-and-independence-of-the-factor).
It is normal by trace preservation and faithfulness, by testing increasing bounded nets of positive elements.
The joint spectral calculus for the variables in \(T\) holds on each finite list, by the resolvent argument there.
In particular central coefficients in \(F\) have their original joint law, by cutting to bounded parts with projections in \(Z\) increasing to one.
Thus for each fixed polynomial in \(T\), its upper tail above \(e^{\eta L_i}\) has mass tending to zero for every \(\eta>0\).
Indeed the finitely many coefficients and coordinates have this property at arbitrarily small positive exponents.
For matrices over \(S\) first cut the coefficients to bounded ones.
The error estimate for these cuts is given below.

Form regular joint probabilities on \([-\infty,\infty]^T\) for the orders \(-L_i^{-1}\log|\pi_i(f)|\), using continuous functions of finitely many coordinates and then uniform approximation as in [C1218](Yin_C_A1218_v1.md#taking-a-joint-limit).
At a weak cluster probability each coordinate is nonnegative on the support by the upper-tail estimate.
The identities of \(K\) in order notation hold on this support.
Indeed on any fixed finite list involved in one identity pass to points of the finite joint laws approaching the coordinates, with the exact scalar relations holding.
This is possible since every open neighborhood has positive limiting mass there, and the finitely many scalar relations hold almost surely.
The product, triangle and sum-of-squares estimates pass to the limit as in C1218, with no negative infinite order.
The support therefore lies in the copy of \(K\) parametrized by \(v_x\).
It has full mass by regularity, with no need to intersect uncountably many sets of full measure.

The resulting probability \(\beta\) satisfies the projection marginal in (6).
The functions of order \(s\) giving \(H_L^\pi\) and \(B_{tL}\) are respectively \(e^{-s_+}\) and \((1-s_+/t)_+\), continuous on the compactified line.
On each such subnet (6) gives the limits of the first tests and (1) relates the two by
\[
               \int_0^\infty(t-s)_+e^{-t}\,dt=e^{-s}
                                          \qquad(0\le s\le\infty).
\]
Hence convergence of either list on \(T\) determines the other by compactness and uniqueness in (6).
To pass from \(Z\otimes A\) to \(T\) in this assertion, multiply any \(f\) by a central projection \(p\) making its finitely many coefficients bounded with \(\tau(1-p)\) arbitrarily small.
The resulting error in either observation is at most \(\tau(1-p)\).

### Producing central parameters at a common precision

Fix a probability in (6), a finite list of elements \(f\in T\), including the generators, and a desired small error \(\eta>0\).
Choose a finite Borel partition \(V_j\) of \(K\) so that for each piece the values \(v_x(f)\) lie in prescribed open intervals, one per element.
Use strict rational bounds with the upper bound omitted for a neighborhood of infinity.
Require oscillation less than \(\eta\) for \(s\mapsto e^{-s_+}\) on each interval and lower bounds greater than \(-\eta\) for the generators.
Such a partition follows from a finite open cover by compactness, taking successive differences.
Discard pieces of measure zero.
Put \(b_j=b_{\mathbf 1_{V_j}}\) in (7), so \(\sum_j b_j=1\).

Write the finitely many real and imaginary parts of the coefficients as a tuple \(c\) of selfadjoints in \(F\).
View each test as a polynomial \(f(c,z)\) on real tuples.
Use a finite list of real polynomial equations defining the real points of \(A\) in the \(z\) coordinates as in [C1218](Yin_C_A1218_v1.md#real-characters-with-prescribed-finite-precision).
For piece \(j\) and \(q=e^{-L}\in(0,1)\), require these equations and the interval conditions for \(-L^{-1}\log|f(c,z)|\).
Use strict polynomial inequalities even in \(q\), as in that proof.
For example a strict lower bound \(m/n\ge0\), \(n>0\), uses \(q^{2m}-(f^*f)^n>0\).
A negative lower bound \(-m/n\) uses \(1-q^{2m}(f^*f)^n>0\).
Upper bounds, when present, are positive and use the reversed difference.

For each integer \(n\ge2\) take the set of coefficient tuples for which there is no solution in \(z\) and \(0<q<1/n\).
This is semialgebraic by [Coste, Theorem 2.6](../audits/literature/Cos00/readme.md#ordered-real-field).
Partition it into finitely many sets given by real polynomial equalities and strict signs in the coefficients.
Let \(p\) be the spectral projection that \(c\) belongs to one of these sets.
We claim \(b_jp=0\).

Otherwise (7) gives a point \(x\in V_j\) with \(x(p)=1\).
Treat the coefficients as variables in this set, together with the variables \(z,q\) and the requirements for piece \(j\), using \(0<q^2<1/n^2\).
This system is infeasible.
Apply [LPR20, Theorem 1.2.9](../audits/literature/LPR20/readme.md#sign-certificates) as in C1218 to obtain, modulo the equations, a sum
\[
                       \prod_i P_i^{2d_i}
                   +\sum_l u_l^2\prod_i P_i^{e_{il}}=0              \tag{8}
\]
with \(P_i\) the polynomials required strictly positive, \(u_l\) real polynomials and the exponents nonnegative integers.
Substitute the actual coefficients \(c\) and the generators in \(T[q]\).
Use the order \(w(\sum a_k q^k)=\min_k(v_x(a_k)+k)\).
The proof in C1218 gives multiplicativity in additive notation and \(w(\sum a_i^*a_i)=2\min_i w(a_i)\).
The equation errors have infinite order, since the defining relations hold and every coefficient equation vanishes after multiplication by \(p\).
Here \(x(1-p)=0\).
Each strictly positive coefficient test is, on \(p\), a square with a square root invertible on \(p\) in \(F\).
It is therefore a square of order zero up to infinite order.
Each remaining \(P_i\) is a Hermitian square of finite order plus terms of strictly higher order, by the strict interval bounds at \(x\) and the conditions on \(q^2\).
Thus the first term of (8) has finite order and the terms of least order cannot cancel.
This contradiction proves the claim.

The union over \(n\) of the excluded sets is null for the law of \(c\) weighted by \(b_j\), by normality.
For any remaining coefficient tuple the feasible \(q\)'s form a semialgebraic subset of \((0,1)\) with zero in its closure.
It contains an interval \((0,\delta')\) by the finite sign description in one variable.
Write \(e_{j,L}\in Z\) for the projection of infeasibility at \(q=e^{-L}\), a Borel condition by the same projection theorem.
Bounded convergence gives
\[
                           \sum_j\tau(b_j e_{j,L})\rightarrow0.      \tag{9}
\]
This holds as \(L\) increases through all real values, by applying the theorem along arbitrary sequences tending to infinity.

For fixed \(j,L\) choose a real solution in \(z\) measurably wherever one exists.
Indeed the graph of the constraints is a countable union of compact sets, obtained by imposing increasing bounds on the variables and decreasing positive lower bounds on the strict tests.
Use the first compact set whose projection contains the coefficient tuple.
On a compact graph choose a point in a fiber by repeatedly taking the first of a finite closed cover of the current target set by sets of successively vanishing diameter that meets the fiber.
The tests for meeting the fiber have compact projections.
Nested intersections yield a Borel choice.
This compact argument works for any compact metric factors.
Elsewhere use one fixed real point of \(A\), which exists by applying the real character result of C1218 to the restriction of any \(x\) in (6).

In the direct sum of the corners \(\mathcal M\operatorname{supp} b_j\) use the trace \(\sum_j\tau(b_j\,\cdot\,)\), faithful there.
Represent \(E\) diagonally and \(A\) by these choices evaluated at \(c\) in each central corner.
This defines a representation of \(S\) of the required kind.
The errors in \(H_L^\pi(f)\) from \(h(f)\) are at most \(\eta+\sum_j\tau(b_j e_{j,L})\), since the comparison on each good piece uses just the prescribed interval.
Also \(d_{\eta,L}^\pi\le\sum_j\tau(b_j e_{j,L})\).
This realizes arbitrary finite requests for \(H\) and generator bounds at all sufficiently large \(L\).

### How many copies are needed

For necessity with \(N\) equal copies, condition at any fixed atom \(p\).
Each copy evaluates the central parameters there at a single real tuple.
The given generator condition passes to each such tuple, since each has fixed positive weight \(\tau(p)/N\).
Take a compact subnet of the \(N\) simultaneous order tuples as in the necessity proof, evaluating central coefficients on the atom.
The \(N\) points of \(K\) obtained have \(x(p)=1\).
Their equally weighted average represents the conditional probability by the tests \(p f\) and uniqueness of the coordinate integrals.
Approximability on all finite observations gives the same conclusion by taking the net of finite requests.

Conversely, under the stated atomic condition each \(b_j\) on every atom is a multiple of \(1/N\).
Assign the choices \(j\) there to the \(N\) copies with these proportions.
There are at most countably many atoms by faithfulness.
On the diffuse remainder take the finite partition by the projections \(e_{j,L}\) and their complements.
Split each part \(p\) into projections of traces \(\tau(p b_j)\) and assign the corresponding choices on each of them identically in all \(N\) copies.
Such splitting is possible since every nonzero diffuse projection contains arbitrarily small nonzero subprojections by successive bisection into two nonzero pieces and retaining the smaller.
A maximal subprojection of trace at most a given target attains that target, by normality on chains and the small subprojections.
The total weights for each choice and its infeasible portion are preserved, so the preceding estimates hold.
Finally, at an extreme probability, \(x(f)=\widehat h_f(x)\) almost everywhere for each \(f\).
On \(x(p)=1\) for an atom \(p\), each \(\widehat h_f\) is constant.
Hence each coordinate is constant on the support of the conditional probability by continuity.
The support is a singleton, proving the assertion for \(N=1\).

### Conditioning a matrix observation

We prove (4).
First replace each of the finitely many coefficients \(a\in E\) in a polynomial expression for \(X\) by \(a p\) with \(p=\mathbf 1_{[0,K]}(|a|)\).
The error in rank per occurrence is at most \(\tau(1-p)\) after every representation and after multiplication by any parameters.
A perturbation of rank \(\gamma\) changes each singular tail by at most \(\gamma\) by restricting to the kernel of the difference, hence changes \(B_{tL}\) by at most \(\gamma\) by integration.
The sum of these errors can be made arbitrarily small, with no dependence on \(L,\pi\).
The same truncation, followed by the generator bound for a bounded polynomial, proves the asserted upper-tail property for matrices.
Thus take \(X=P(Y,z)\) for a fixed complex matrix polynomial and a tuple \(Y\) of selfadjoint contractions in \(\mathcal M\), by taking real and imaginary parts and rescaling.

Use the center-valued trace \(E_Z\) of [AP18, Proposition 9.1.6](../audits/literature/AP18/readme.md#central-averaging).
For \(a\in\mathcal M\) and a bounded \(b\in\mathcal N\) commuting with \(\pi(\mathcal M)\),
\[
                 \tau'(\pi(a)b)=\tau'(\pi(E_Z(a))b).                  \tag{10}
\]
Indeed \(E_Z(a)\) belongs to the \(L^2\)-closed convex hull of the unitary conjugates of \(a\), as in Exercise 9.2 there.
To see this take the vector of least norm in this hull.
It belongs to \(\mathcal M\) with norm at most \(\|a\|\), by taking a weak star cluster point of bounded convex combinations converging in \(L^2\) and pairing against \(\mathcal M\).
Uniqueness gives invariance under conjugation, hence centrality.
Pairing against \(Z\) identifies it with \(E_Z(a)\).
Now (10) holds by conjugation invariance of the left pairing and its \(L^2\) continuity.

Let \(\Theta\) be the space of tracial laws of a tuple of selfadjoint contractions of this length, in word moments.
It is compact metrizable.
Indeed take the product of closed unit discs indexed by words and require the unital, star and trace identities and positivity on \(u^*u\) and \(u^*(1-Y_j^2)u\) for all polynomials \(u\) in the formal letters.
These are closed conditions.
They suffice since the multiplication representation on the inner product quotient has bounded selfadjoint contractions by these inequalities.
Its cyclic vector gives a normal tracial state on the generated von Neumann algebra, by separate weak operator continuity of the trace identity in each variable for the vector state.
The trace is faithful by cyclicity and traciality.
The countable tuple
\[
                            \theta=(E_Z(w(Y)))_w
\]
is a \(\Theta\)-valued central variable.
The required identities and inequalities hold by testing on central projections, using only polynomials with rational real and imaginary coefficients first, then density.
Let \(\nu\) be its joint law.
In any \(\pi\) the joint law \(\lambda\) of \(\pi(\theta),\pi(z)\) has this fixed first marginal.

For \(\vartheta\in\Theta\), \(y\in\mathbb R^d\), where \(d\) is the length of \(z\), and \(L>0\), let
\[
           b(\vartheta,y,L)= B_{tL}(P(Y_\vartheta,y))
\]
in any representation of the indicated bounded law.
This function is well defined, continuous and bounded by the width \(m\).
On compact boxes of \(y\) and compact positive intervals of \(L\) one can uniformly approximate the integrand as a continuous function of the Gram eigenvalue and \(L\) on bounded intervals by polynomials.
Traces of the approximating expressions depend continuously on finitely many moments and the scalar data.
Using (10) for each moment, first on a bounded box in the \(z\) variables and then increasing the box, gives
\[
                       B_{tL}(\pi(X))=\int b(\vartheta,y,L)
                                                   \,d\lambda(\vartheta,y).
                                                                         \tag{11}
\]
The spectral projections of the parameters commute with the represented coefficients by the resolvent argument.
Hence the box restriction loses at most \(m\) times the omitted parameter probability.
This derivation uses only joint spectral calculus for countably many commuting variables and does not require a decomposition of \(\mathcal M\) into factors.

### Choosing finitely many central tests

Fix \(\eta>0\).
For each \(\vartheta\in\Theta\) there exist an integer \(n\ge1\) and a list \(Q_1,\ldots,Q_n\) of complex polynomials in \(d\) scalar variables of degree at most \(n\) and coefficient moduli at most \(n\) such that
\[
\begin{gathered}
   L,L'>n,\qquad
   \log^+\|y\|_\infty<L/n,\quad\log^+\|y'\|_\infty<L'/n,\\
   |\rho_L(Q_j(y))-\rho_{L'}(Q_j(y'))|<1/n\quad(1\le j\le n)\\
   \Longrightarrow\quad
               |b(\vartheta,y,L)-b(\vartheta,y',L')|\le\eta .
\end{gathered}                                                            \tag{12}
\]
Indeed apply [C1157, (1)](Yin_C_A1157_v1.md#two-kinds-of-data) at this one fixed bounded tracial representation, with error less than \(\eta/2\).
Use its constant \(C\), list and a fixed small comparison tolerance \(u>0\) with \(m C u/t<\eta/2\).
The two size errors there are at most \(2/n\).
For the fixed polynomial list the negative parts of the orders are uniformly \(O(1/n)\) under the size requirements in (12).
The orders clipped above at \(C(t+u)\) and below at zero are uniformly continuous functions of the \(\rho\) values, by the clipped negative logarithm.
Thus for all large \(n\) the orders agree within \(u\) after upper truncation at \(C(t+u)\), hence also at \(C(s+u)\) for \(0\le s\le t\).
Pad by zero polynomials.
Apply both distribution comparisons and integrate over \(0\le s\le t\), dividing by \(t\), since \(b\) is this average of the distribution function of the signed orders.
The horizontal displacement costs at most \(m C u/t\).
This proves (12), also when some polynomial or singular value vanishes.

For each \(n\) the relation (12) between \(\vartheta\) and the bounded polynomial coefficients is closed.
Failure at any given \(y,y',L,L'\) is open by the strict antecedent and continuity of \(b\).
The relation lies in a compact metric product.
Its projections to \(\Theta\) increase by padding and exhaust \(\Theta\).
Choose one \(n\) for which the projection has \(\nu\)-mass greater than \(1-\eta\), and make a Borel choice of coefficients there by the compact selection argument above.
Set them to zero elsewhere.
Evaluation at \(\theta\) gives \(Q_{j,\theta}(z)\in Z\otimes A\).

On \([0,1]^n\) choose a finite nonnegative continuous partition of unity \(g_l\) with supports of diameter less than \(1/n\) in the maximum metric.
For each chosen \(\vartheta\) and \(l\), take the first rational pair \((y,L)\) in a fixed enumeration satisfying the strict bounds on the single pair in (12) and
\[
                     g_l\big((\rho_L(Q_{j,\vartheta}(y)))_j\big)>0 .
\]
Use its \(b\)-value for \(d_l(\vartheta)\), setting the value to zero where no selection is made.
These are bounded Borel functions.
Whenever a real pair qualifies, a rational pair does by openness.
Thus on the chosen projection and for the size bounds in (12),
\[
      \left| b(\vartheta,y,L)-
               \sum_l d_l(\vartheta)
                   g_l\big((\rho_L(Q_{j,\vartheta}(y)))_j\big)\right|
                   \le\eta.                                             \tag{13}
\]
In (11) the exceptions to these restrictions for \(L>n\) contribute error at most \(m(\eta+d_{\delta,L}^\pi)\) if \(0<\delta<1/n\), since both terms are in \([0,m]\).

Approximate each \(d_l\) uniformly by a simple function of the central variables and each \(g_l\) uniformly by a real polynomial.
These errors in (13) can be made arbitrarily small uniformly.
For each resulting monomial compare
\[
             \prod_j\rho_L(Q_{j,\vartheta}(y))^{k_j}
             \quad\text{and}\quad
             \rho_L\left(\prod_j Q_{j,\vartheta}(y)^{k_j}\right).
\]
On \(\|y\|_\infty\le e^{\delta L}\) the absolute difference is at most
\(\sum_j k_j L^{-1}\log^+|Q_{j,\vartheta}(y)|\).
This follows by applying the Lipschitz bound for \(e^{-s_+}\) to the sum of orders and to the sum of their positive parts.
The inequality holds directly at vanishing factors, ignoring indices with zero exponent.
The bound tends uniformly to zero as \(\delta\downarrow0,\ L\rightarrow\infty\) by the fixed degree and coefficient bounds.
Off this region the difference costs at most \(d_{\delta,L}^\pi\) in the integral.
A central indicator multiplying the latter \(\rho\) may be moved inside it.
Consequently every resulting integral is a linear combination of \(H_L^\pi(f_j)\) with bounded central coefficients.
First make the coefficient cut error and \((1+2m)\eta\) small, then the approximation errors, and finally choose \(\delta\) sufficiently small and \(L_0\) sufficiently large for the finite linear combination and all the size bounds.
This proves (4).

### Recovery of the matrix laws

Given (6), the realizations above give convergence on \(T\) on a net of finite requests with shrinking errors.
By (4) they give convergence on each \(X,t\), since the values are eventually Cauchy with every tolerance.
The same reasoning applies to any net converging on the \(H\) tests under the given generator condition, and the limits depend only on \(h\).
For a finite list of matrix tests apply (4) first and then the finite realization with a common smaller error and generator bound.
This proves the assertion about all sufficiently large \(L\), including the result for \(N\) copies.

Every weak cluster measure of the order laws of \(X\) has mass \(m\) and integrates \((1-s/t)_+\) to \(r_t(X)\).
Taking a right derivative after multiplication by \(t\) gives (3) by bounded convergence.
This determines the measure including zero and infinity.
Compactness gives convergence of the whole net.
Finally \(h\) depends continuously and affinely on \(\beta\) by (6), and so does every \(r_t(X)\) by the uniform approximation (4).
Both maps from the compact space of probabilities in (6) are bijective onto their stated ranges in Hausdorff spaces, proving (1)–(5).

## Current assessment

[Selected decision](#decision-reviewed-central-tests)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T03:59 |
| status | open |
| reason | The proposed characterization uses a marginal on the center, semialgebraic feasibility and a finite linear approximation uniform over all representations. The selection, extremality and fixed-copy assertions need review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equations (1)–(5), convergence, realization with central corners, the condition for equally weighted copies and the extreme limits. |
| argument | [Argument](#argument) | Marginal, compact products, feasibility, fixed copies, conditioning, measurable choices of finite tests and recovery of all matrix laws. |
| dependency | [C1218](Yin_C_A1218_v1.md#decision-reviewed-scalar-kernels) | Kernel representation, order identities, real characters, finite equations, joint spectral calculus, rank perturbations and compact products without a countability restriction. |
| dependency | [C1157](Yin_C_A1157_v1.md#decision-reviewed-all-scales) | Equation (1) for a fixed bounded tracial representation at two different levels and scalar tuples, used in (12). |
| dependency | [LPR20](../audits/literature/LPR20/readme.md#sign-certificates) | Theorem 1.2.9 over the reals with strict signs in all variables including the coefficients, giving (8). |
| dependency | [Cos00](../audits/literature/Cos00/readme.md#ordered-real-field) | Theorem 2.6 for the coefficient and precision feasibility sets. |
| dependency | [AP18](../audits/literature/AP18/readme.md#central-averaging) | Proposition 9.1.6 and the characterization in Exercise 9.2 for (10), with the convex hull argument included. |

### Decision reviewed-central-tests

| Field | Value |
| --- | --- |
| date | 2026-12-22T04:05 |
| status | proved |
| reason | I accept the representation, uniform scalar approximation, extremal criterion and equal-copy assertion after checking the fixed marginal, sign certificates, conditioning and uniform choice of tests. The conclusion depends on preserving the specified trace of the coefficient algebra. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equations (1)–(5), convergence, realization with central corners, the condition for equally weighted copies and the extreme limits. |
| argument | [Argument](#argument) | Marginal, compact products, feasibility, fixed copies, conditioning, measurable choices of finite tests and recovery of all matrix laws. |
| dependency | [C1218](Yin_C_A1218_v1.md#decision-reviewed-scalar-kernels) | Kernel representation, order identities, real characters, finite equations, joint spectral calculus, rank perturbations and compact products without a countability restriction. |
| dependency | [C1157](Yin_C_A1157_v1.md#decision-reviewed-all-scales) | Equation (1) for a fixed bounded tracial representation at two different levels and scalar tuples, used in (12). |
| dependency | [LPR20](../audits/literature/LPR20/readme.md#sign-certificates) | Theorem 1.2.9 over the reals with strict signs in all variables including the coefficients, giving (8). |
| dependency | [Cos00](../audits/literature/Cos00/readme.md#ordered-real-field) | Theorem 2.6 for the coefficient and precision feasibility sets. |
| dependency | [AP18](../audits/literature/AP18/readme.md#central-averaging) | Proposition 9.1.6 and the characterization in Exercise 9.2 for (10), with the convex hull argument included. |
| review | [R1170](../audits/reviews/Yin_R_A1170_v1.md#finding) | Full proof and dependencies, including the compact product argument, the case of diffuse center and an independent check of the bounded density and cyclic representation steps. |
