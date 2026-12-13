---
author: Yin
---

# Recovering kernel projections from a prescribed nullity in overgroups

## Statement

### Conventions and inputs

Write \(M_G=\mathcal N(G)\) in the left regular representation, \(U_G=L^0(M_G)\), and \(D_k(G)=\operatorname{Div}_{U_G}(kG)\), for \(k=\mathbb Q,\mathbb C\).
For a matrix \(T\) write \(\nu(T)\) for its kernel dimension and \(\operatorname{rk}T\) for the trace of the projection onto its closed range.
Use the group trace and the unnormalized matrix trace, so \(\nu(T)+\operatorname{rk}T\) is the number of input coordinates.
All inverses in rational expressions are inverses of actual affiliated units.
Adjoints are allowed.
The [affiliated operations and dimensions](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) pass to overgroups and the [Gram elimination argument](Yin_C_A0132_v1.md#argument) permits square matrix inverses over the scalar division closure when invertible in affiliated matrices.
The latter argument uses no scalar extension.

We distinguish access to an operator \(x\) and its copies from access to the individual group letters used to define \(x\).
Unless explicitly stated, a construction on one input may use only the operator, its adjoint, the indicated copies, the specified auxiliary group letters, and scalar coefficients.
In particular no relative inverse or spectral projection of the input is supplied.
For an affiliated matrix \(T\) over \(D_k(G)\) the bounded positive contraction \(1-(I+T^*T)^{-1}\) has the same kernel by spectral calculus.
Here and below the unit in a matrix formula has the indicated size.

### Assertions

1. For a bounded scalar of unknown nullity \(\delta\le1/2\), the single construction (1)–(2) gives a scalar of nullity \(\delta/2\) by rational operations in a free extension followed by a restricted wreath product.
   It preserves rational coefficients and works at both endpoints.
2. In [the input model](#the-permitted-inputs) with atomless positive parts and zero masses \(t_i\), the regular rank of every polynomial matrix is independent of the atomless laws, Lipschitz and nonincreasing in every \(t_i\).
   The rational domain is downward closed, with the continuous nonincreasing extension of the rank in (5).
   Every fixed point of a finite system of rational nullities with integer values at its admissible vertices dominates a vertex fixed point.
3. For one parameter \(0<t<1\), only countably many masses permit recovery of the original kernel projection with a fixed countable list of countable auxiliary and acting groups, even with arbitrary complex constants.
   In the [specified class with direct products first](#an-exact-condition-when-direct-products-come-first), recovery is equivalent to (6), algebraicity with no other real conjugate in \((0,1)\).
   Allowing a free extension before direct products suffices for **all** real algebraic \(t\), with rational constants.
   Both sufficiency assertions also work with any bounded positive scalar having this zero mass, without restrictions on its other atoms.
4. For a finitely generated torsion-free \(G\), an oracle \(X\) deciding its word problem, and any finite matrix \(A\) over \(D_{\mathbb Q}(G)\), the nullity is computable in \(X\) if and only if there is a finitely generated torsion-free overgroup with word problem decidable in \(X\) in whose rational-coefficient division closure the original kernel projection has all its entries.
   The overgroup may depend on \(A\).
5. For the input model (3) with one parameter \(0<t<1\), [the analogous criterion](#a-bound-for-the-one-atom-model) holds under the stated restrictions on the auxiliary groups and soficity at every dyadic test, even allowing complex constants.
   Recovery by some such construction is equivalent to computability of \(t\) in \(X\).
   However [no uniformly given list](#an-obstruction-to-using-the-same-auxiliary-groups-for-all-computable-masses) with those restrictions suffices for all \(X\)-computable masses.

These statements concern [strong Atiyah](../tasks/Yin_T_A0001_v1.md#contract) and [deletion of the local test](../tasks/Yin_T_A0003_v3.md#contract).
They give no general descent of the projection from the overgroup.

## Argument

### Halving an unknown nullity

Suppose \(x\in M_H\) and \(\delta=\nu(x)\le 1/2\).
In \(K=H*\langle u\rangle\), where \(u\) generates an infinite cyclic group, put
\[
      x'=uxu^{-1},\qquad B=x^*x+(x')^*x',\qquad
                  c=xB^{-1}x^*.                                  \tag{1}
\]
The two groups \(H,uHu^{-1}\) generate their free product by normal form.
The kernel of \(B\) is the intersection of two free kernels of trace \(\delta\), hence zero by the [free intersection computation](Yin_C_A0124_v1.md#free-conjugates-and-sums-of-positive-operators).
The case \(\delta=0\) also follows directly.
Thus \(B\) is an affiliated unit.
With \(L=(x,x')^{\mathsf T}\), the matrix \(LB^{-1}L^*\) is the range projection of \(L\) by polar decomposition.
Its first diagonal entry \(c\) is a positive contraction.

The kernel of \(c\) is \(\ker x^*\) since \(c=(B^{-1/2}x^*)^*(B^{-1/2}x^*)\) and \(B^{-1/2}\) is an affiliated unit.
For the other endpoint, \(\ker(1-c)\) identifies with the part of the closed range of \(L\) in the first coordinate.
Indeed the compression of the complementary projection vanishes on a vector precisely when that projection kills the vector embedded in the first coordinate.
On affiliated columns this intersection is the set of \((xv,0)^{\mathsf T}\) with \(v\in\ker x'\), and \(x\) is injective there since \(L\) is injective.
Polar decomposition computes the same dimensions on these affiliated modules as on the corresponding Hilbert projections.
Consequently
\[
                  \nu(c)=\nu(1-c)=\delta .
\]

Let \(W=K\wr\mathbb Z\) with the restricted sum of lamps and shift \(S\).
At the origin take the copy \(c_0\) of \(c\) and put
\[
                Z=c_0-S^{-1}(1-c_0).
\]
Then
\[
                         \nu_W(Z)=\delta/2 .                      \tag{2}
\]
If \(x\in D_k(H)\) then \(Z\in D_k(W)\).
For a prescribed expression over \(\mathbb QH\), the construction gives a positive integral group-ring matrix of this nullity after [Schur realization and clearing denominators](Yin_C_A0248_v2.md#integer-matrices-and-countable-simultaneous-choices).
No choice in this construction uses the value of \(\delta\) within the stated range.
Both group operations preserve torsion-freeness and finite generation when present.
The free product can destroy amenability.

To prove (2), use the [independent lamp representation](Yin_C_A0248_v2.md#a-finite-system-with-two-endpoint-conditions).
At successive heights \(c_0\) acts by independent coordinates \(s_j\in[0,1]\) of the spectral law of \(c\) and \((S v)_j=v_{j-1}\).
This follows from the product trace of distinct lamps and vanishing of the trace at nonzero height.
For inputs supported on \(0,\ldots,m-1\), keep all output equations, including both ends.
They are
\[
   (1-s_0)v_0=0,\qquad
   s_jv_j=(1-s_{j+1})v_{j+1}\quad(0\le j<m-1),\qquad
   s_{m-1}v_{m-1}=0 .
\]
Mark the positions with \(s_j=0\) or \(s_j=1\).
Each unmarked stretch transmits a single scalar by nonzero multipliers.
A mark of value \(1\) starts a new variable on its right, and its equation on the left imposes zero incoming value.
A mark of value \(0\) accepts the incoming variable and sends zero to the right.
Thus a parameter survives exactly from a mark \(1\) to the next mark when that mark is \(0\).
The external equations kill unpaired stretches, including the case of no marks.
This description includes adjacent marks and the single-site case.
Taking the expected kernel dimension of the finite scalar matrix gives the kernel dimension over the lamp base,
\[
           d_m=\delta^2\sum_{\ell=0}^{m-2}(m-1-\ell)(1-2\delta)^\ell .
\]
Indeed each indicated pair with \(\ell\) unmarked intervening sites has probability \(\delta^2(1-2\delta)^\ell\).
For \(\delta=1/2\) the term with \(\ell=0\) has its usual empty-product value.
The [finite-interval comparison](Yin_C_A0415_v1.md#interval-equations) gives
\(m-(m+1)\operatorname{rk}_W Z\le d_m\le m\nu_W(Z)\) by compressing the global range and kernel projections.
Thus \(\nu_W(Z)=\lim_m d_m/m\), which is zero for \(\delta=0\) and equals \(\delta^2/(2\delta)\) otherwise.
Passing to the positive operator \(Z^*Z\) preserves the nullity.

A feedback chain \(t_i=t_{i+1}/2\) for all \(i\ge0\), with \(0\le t_i\le1\), has only the zero solution, since \(t_i\le2^{-m}\) for every \(m\).
Thus the halving operation alone cannot produce a positive seed by an infinite recursion.

### The permitted inputs

Use one or several parameters \(t_i\in[0,1]\).
At a leaf take a bounded positive scalar \(x_i\) in some group von Neumann algebra of spectral law
\[
                       t_i\delta_0+(1-t_i)\mu_i,                   \tag{3}
\]
where \(\mu_i\) is a compactly supported atomless probability on \([0,\infty)\).
Only \(x_i\) is exposed at that leaf.
Another type of leaf is a fixed auxiliary group with its group letters.
Form finitely many successive operations as follows.

* Take direct products or free products of previously constructed groups, with the operators in their indicated factors.
* For an already constructed group \(K\) and a fixed countable amenable group \(A\), form \(K\wr A=(\bigoplus_A K)\rtimes A\) with the regular translation action.
  Use the previously exposed operators at any sites, and the translating group letters.

An input can be copied into several different factors with the same parameter, and a given operator can occur repeatedly in any polynomial.
Different direct factors are independent and distinct free factors are free.
Each fixed expression uses finitely many letters.
The rules do not allow additional relations between the factors or any access to a group letter hidden inside (3).
For torsion-free groups at the leaves and torsion-free acting groups the resulting groups are torsion-free, by the normal form for a free product and the kernel and quotient at a wreath product.

### Rank assertion

For any finite polynomial matrix in these operators, their adjoints and the auxiliary letters, its rank is independent of the \(\mu_i\), continuous and nonincreasing in every \(t_i\).
Its nullity is therefore nondecreasing.
We prove the stronger assertion about independence and monotonicity allowing a tensor factor \(M_L\) for any discrete group \(L\) and arbitrary fixed coefficients from \(M_L\).
This stronger statement is used only for the proof, with the coefficients kept fixed during each comparison.
It does not enlarge the list of allowed auxiliary data in the countability conclusion below.

At an input leaf, a matrix with such coefficients is a polynomial \(P(s)\) with entries in \(M_L\) evaluated at a real variable.
For every rational \(r\), the rank sublevel at \(r\) on the complex line is algebraic by [the rank strata theorem](Yin_C_A0128_v1.md#decision-rank-strata-at-fixed-support).
The adjoint of the input equals the input, so it suffices to complexify an ordinary polynomial in the real variable.
Every sublevel strictly below the supremum \(\rho\) is finite.
Hence \(\operatorname{rk}P(s)=\rho\) outside a countable set, by taking the union over rational thresholds below \(\rho\).
The product trace gives
\[
                     (1-t_i)\rho+t_i\operatorname{rk}P(0)
\]
for the rank at (3).
For instance, this follows by integrating the trace of the kernel approximants \((I+nP(s)^*P(s))^{-1}\) and passing to their bounded decreasing limit.
It proves both claims at the leaf.
The proof also permits distinct ambient groups for different realizations.
For fixed auxiliary leaves there is no varying input.

For a direct product first vary the first factor, treating all coefficients from the second factor and \(M_L\) as fixed elements of the von Neumann algebra of their product group.
Then vary the second factor with the new first factor held fixed.
This proves the assertion even if a single parameter occurs on both sides.
Any finite set of coordinates of a restricted direct sum is covered by the same argument and subgroup inclusion.

For a free product use
\[
      (K_1*K_2)\times L
          \ \simeq\ (K_1\times L)*_L(K_2\times L).
\]
The two copies of \(L\) are identified, and their elements commute with both \(K_i\), which gives the inverse to the natural map.
Replace a polynomial matrix by \(Y_1+Y_2\) with \(Y_i\) over the respective vertex algebras.
In detail, for each monomial on each input coordinate introduce an output variable for each successive multiplication by a single factor starting on the right, and sum the resulting variables in the original rows.
The auxiliary equations have a triangular block with unit diagonal.
Eliminating that block preserves nullity, and the enlarged number of input coordinates is fixed.
Every entry in the new equations is a sum of two vertex entries, with the \(M_L\) coefficients available on either side.

Put \(R_1=(Y_1,-I)\), \(R_2=(Y_2,I)\), with \(I\) of the common output size.
The [two-vertex rank formula and its maximization statement](Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel), checked in [R20 v13](../audits/reviews/Yin_R_A0020_v13.md), give
\[
       \nu(Y_1+Y_2)
           =\max_Q\{\operatorname{tr}Q-
                        \operatorname{rk}(R_1Q)-\operatorname{rk}(R_2Q)\}. \tag{4}
\]
The projections \(Q\) run over the matrix algebra over \(M_L\) on the sum of input and output coordinates.
The vertex operators are bounded, as required in that formula.
For **each fixed** \(Q\), all its entries are fixed coefficients in the allowed tensor factor.
Thus both ranks in (4) are nonincreasing and independent of the diffuse laws by induction.
The set of possible \(Q\) is the same at both parameter values.
Maximizing preserves the desired inequality even if the maximizing projection changes and has entries outside the group ring.

For a wreath product put \(B=\bigoplus_A K\).
After adjoining \(L\), the normal base is \(B\times L\), with \(A\) acting trivially on the last factor.
The polynomial matrix \(T\) has finite propagation in \(A\), say in a set \(S\) containing the identity.
Each coefficient at a given displacement is a finite polynomial in finitely many lamp operators and the fixed coefficients in \(M_L\).
For a finite nonempty \(F\subset A\) use the matrix \(T_F\) from the cosets over \(F\) to those over \(SF\), keeping all output equations.
Its entries have the same polynomial description with some lamp sites translated, because splitting off the group element of \(A\) permutes the sites.
The preceding direct-product argument applies.
For \(h\) inputs the [coset comparison](Yin_C_A0411_v1.md#finite-windows-in-an-amenable-action) gives
\[
 h|F|-|SF|\operatorname{rk}T
       \le \nu_{B\times L}(T_F)\le |F|\nu(T).
\]
Indeed the supported kernel is contained in the global kernel and its image under the inclusion of the input window is unchanged.
The window range is contained in the global range on its output window.
Compressing the two projections bounds the corresponding window projections from above, and every coset contributes the same diagonal trace by right translation of the trace vector.
This proof only requires boundedness of the coefficients and propagation in the quotient.
Divide by \(|F|\) and choose \(|SF|/|F|\rightarrow1\) by amenability.
The resulting limit of normalized window nullities preserves monotonicity and independence.

For continuity one can now take a common realization at every parameter.
In the copy of \(M_{\mathbb Z^2}\) at each varying leaf use two independent uniform coordinates \(U,V\) on \([0,1]\), via Fourier transformation, and set
\[
                  x_i(t_i)=\mathbf1_{\{U>t_i\}}(1+V).
\]
The diffuse law can be chosen this way by the independence just proved.
The rank of a difference at two parameter values is \(|t_i-t_i'|\).
Subgroup inclusion preserves this bound for every embedded copy.
In each polynomial expand a difference of products by telescoping.
Rank of a sum is bounded by the sum of ranks, multiplication on either side cannot increase rank, and the difference of ranks in absolute value is at most the rank of the difference.
Embedding each entry separately into its matrix coordinate gives a Lipschitz bound by a fixed finite sum of multiples of the \(|t_i-t_i'|\).
This bound refers to the original finite expression, so the sizes of the windows used in the proof do not appear in it.

### Rational expressions and fixed points

At a fixed finite rational expression, the domain where all inverse operations are defined is downward closed in the coordinatewise order.
On that domain its matrix rank is nonincreasing and its nullity is nondecreasing.
Indeed, by the [block realization of rational operations](Yin_C_A0131_v2.md#linear-pencils-for-scalar-rational-operations) an expression with its internal inverses defined has rank
\[
                      \operatorname{rk}P(\mathbf t)-b,             \tag{5}
\]
where \(P\) is a fixed polynomial matrix and \(b\) is the size of the square invertible auxiliary block.
One uses block sums for addition, triangular blocks for multiplication, and borders an old pivot for a new inverse, with its input as Schur complement.
Adjoints can be pushed to the original letters.
Inductively an inverse that was defined stays defined on decreasing the parameters, since the rank of its square input can then only increase from full rank.
The formula for the output follows by the same elimination.
In particular, the right side of (5) has a continuous nonincreasing extension to the full cube, where outside the domain it need no longer be the rank of an operator given by that expression.

Consider a finite system \(\mathbf t=\Phi(\mathbf t)\), where the coordinates of \(\Phi\) are nullities of such rational matrices on their common domain.
Assume these nullities are integers at the vertices of the cube where defined.
For instance this holds if the groups obtained at those vertices using cyclic input groups and the chosen auxiliary data satisfy complex strong Atiyah.
At an input of mass zero use \(2+u+u^{-1}\) for an infinite cyclic generator \(u\), whose law has no atoms by Fourier transformation, and at mass one use zero.
Then (5) computes integer ranks from group-ring matrices.

If a solution \(\mathbf t_*\) exists, start at \(\mathbf t^{(0)}=0\) and iterate \(\Phi\).
Every iterate lies below \(\mathbf t_*\), so belongs to the domain.
They are nondecreasing since \(\Phi(0)\ge0\) and \(\Phi\) is monotone.
They are vertices by induction, using integrality and the bound \(\mathbf t_*\le1\).
Thus the iteration stops at an integer solution below \(\mathbf t_*\).
In particular, a solution with all coordinates strictly below one forces the zero solution as well.
This statement concerns equations of nullities with the prescribed inputs.
Extra relations between copies, an independent strict lower bound, or an identity of operators that cannot be read from these nullities would require a separate test.

### A countability obstruction

Consider one input with law (3), repeated as desired, and fix any countable list of auxiliary and acting groups, each countable.
Allow arbitrary complex constants in a finite rational expression.
Over **all** the finite constructions above there are at most countably many \(t\in(0,1)\) for which the expression can give the kernel projection of the original \(x\) in any distinguished copy.
In fact the same conclusion holds if only the output rank \(t\) is requested.

For a fixed choice of all coefficients the right side of (5) can equal \(t\) at most once.
To handle complex coefficients, there are countably many matrix templates \(P\) before filling in a finite list of complex scalars.
Use separate parameters for their complex conjugates where needed.
For each rational parameter \(q\in[0,1]\), take the model \(x(q)\) used for continuity.
The sublevels at rational rank thresholds as functions of the scalar coefficients are Zariski closed by [C128](Yin_C_A0128_v1.md#statement).
As in [the field of definition argument](Yin_C_A0159_v1.md#a-field-controlling-ranks), choose finite polynomial equations for all these sets and adjoin their coefficients to \(\mathbb Q\).
This gives a countable field \(F\).
Finite scalar tuples of a given length have only countably many different ideals of polynomial relations over \(F\), since [the polynomial ring is Noetherian](Yin_C_F0091_v1.md#reuse-and-accepted-source-inputs) and countable.
Tuples with the same ideal give identical rank comparisons at rational \(q\), hence identical rank functions on the whole interval by continuity.
This proves the assertion.

If [A0001](../tasks/Yin_T_A0001_v1.md#contract) fails, the obstruction occurs for actual rational expressions on torsion-free groups.
For each \(t\), the [projection construction in C248 v2](Yin_C_A0248_v2.md#exact-projections-and-matrix-units) gives a finitely generated torsion-free group \(J_t\) and a projection \(p_t\in D_{\mathbb Q}(J_t)\) of trace \(t\).
On \(J_t\times\mathbb Z\), with \(v\) the cyclic generator, take
\[
                        x=(1-p_t)(2+v+v^{-1}).
\]
Its kernel projection is exactly \(p_t\), and its law is (3) by independence and the absence of atoms for the second factor.
The obstruction concerns recovery from \(x\) by the restricted operations.
With the original letters of \(J_t\) one already has an expression for \(p_t\).
In particular this gives no failure of [regularity in the original group](../tasks/Yin_T_A0003_v3.md#contract).

### An exact condition when direct products come first

Restrict the groups to free products of finite direct powers of the input group and auxiliary groups with complex strong Atiyah in the sense that all complex group-ring matrices have integer regular rank.
Here one may choose the auxiliary groups, including free cyclic groups, independently of any list used in the countability assertion.
In each such direct power use only the operator \(x\) in the separate tensor positions.
The auxiliary groups supply their group letters.
There are no wreath products here.
For \(x\) as in (3) and \(0<t<1\), the kernel projection of \(x\) can be recovered in this class exactly when
\[
  t\text{ is algebraic over }\mathbb Q
    \quad\text{and no other real conjugate of }t\text{ belongs to }(0,1).
                                                                    \tag{6}
\]
The sufficiency argument below uses only rational scalar coefficients and works for any bounded positive \(x\) of this nullity, regardless of other atoms.

For necessity, a polynomial matrix on \(d\) independent copies has rank
\[
              \sum_{J\subseteq\{1,\ldots,d\}}
                   r_J t^{|J|}(1-t)^{d-|J|},                      \tag{7}
\]
where \(r_J\) is the generic numerical rank on setting the variables indexed by \(J\) to zero.
Indeed the other variables have independent atomless laws and the zero set of each nonzero polynomial in them is null by induction and Fubini.
Apply this to a maximal nonzero minor, including rank zero if every entry vanishes identically.
The rank in (7) is an integer-coefficient polynomial and is nonincreasing on \([0,1]\), since \(r_{J'}\le r_J\) when \(J\subseteq J'\), and the zero sets of indices can be coupled increasingly by independent uniform random variables.
For each fixed size and fixed list of variables only finitely many such polynomials are possible, even as the scalar coefficients vary.

Recursively apply (4) with trivial \(L\) to a fixed polynomial matrix on the free product.
Each auxiliary leaf gives an integer rank in a bounded range.
The test matrices \(Q\) are now scalar matrix projections of integer trace.
At each step the enlarged sizes, monomials and lists of variables can be kept fixed as all scalar coefficients vary, allowing zero coefficients.
Consequently the resulting rank is the minimum of a finite collection of nonincreasing integer-coefficient polynomials.
Indeed one subtracts the maximum in (4) from a fixed input size, and each summand in the resulting minimum is a sum of two ranks and an integer.
Only finitely many polynomials can result, and the set of tests being minimized over is independent of \(t\).
The same holds after subtracting \(b\) in (5).
Thus any recovery of rank \(t\) makes \(t\) a root of \(p(s)-s\) for one nonincreasing integer-coefficient polynomial \(p\).
This polynomial difference is strictly decreasing on \([0,1]\), hence nonzero, and every real conjugate there would be another root unless equal to \(t\).
This proves necessity.

### Positive integer combinations of binomial tails

For a real algebraic \(u\in(0,1)\) satisfying (6), there exist positive integers \(N,L\) and nonnegative integers \(m_j\), \(1\le j\le N\), for which
\[
        L u+\sum_{j=1}^N m_j\Pr\{\operatorname{Bin}(N,u)\ge j\}
                         \quad\text{is an integer}.                 \tag{8}
\]
Here \(\operatorname{Bin}(N,s)\) counts successes in \(N\) independent trials of probability \(s\).

Take the minimal polynomial \(f\) for \(u\) over \(\mathbb Q\), clearing its denominators.
It has a simple zero at \(u\) and no other zero on \([0,1]\), including the rational endpoints.
Hence \((s-u)/f(s)\) with the removable value filled in is smooth on a neighborhood of \([0,1]\).
Choose a rational-coefficient polynomial \(q\) sufficiently close to this function in \(C^1\) that \((qf)'>1/2\) throughout \([0,1]\).
For the approximation, one can approximate the continuous derivative uniformly by Bernstein polynomials, integrate and approximate the constant and finitely many coefficients by rationals.
For a direct proof, the Bernstein approximation is the expectation at the fraction of successes in \(D\) trials.
For each fixed \(\eta>0\) the chance of a deviation of at least \(\eta\) is at most \(1/(4D\eta^2)\) by the variance formula, so uniform continuity gives convergence uniformly.
Compare with the [binomial estimate in R355](../audits/reviews/Yin_R_A0355_v1.md), or from [the Bernstein approximation statements](../audits/literature/VV16/Yin_U001.md#vv16-u001).
Put
\[
                     P(s)=3q(s)f(s)-s-3q(0)f(0).
\]
Then \(P(0)=0\), \(P'>0\) on the interval and \(u+P(u)=-3q(0)f(0)\) is a positive rational.

For all sufficiently large \(N\), express \(P'\) in the Bernstein basis of degree \(N-1\).
All coefficients \(a_0,\ldots,a_{N-1}\) are positive rationals.
For attribution, the uniform convergence of the elevated coefficients to the values on the grid is [Qian, Riedel and Rosenberg, Theorem 1, p. 449](../literature/pdf/QRR11.pdf#page=2).
Here is a direct check for the precise use.
For \(0\le h\le D=N-1\) the Bernstein coefficient of \(s^h\) at \(i\) is \(\binom ih/\binom Dh\).
Indeed the binomially weighted sum of \(\binom ih\) counts the expected number of \(h\)-subsets of successful trials, equal to \(\binom Dh s^h\).
For \(D\) large this ratio differs from \((i/D)^h\) by at most \(\binom h2/D\), uniformly in \(i\).
The ratio is the probability that \(h\) sampled indices all lie among the first \(i\) when sampled without replacement.
Sampling with replacement gives the power, and conditioning on distinct indices changes the probability by at most the collision probability.
The formula also holds for \(h=0\).
Taking the fixed linear combination for \(P'\) proves uniform convergence and hence positivity by its positive minimum.

The derivative of the \(j\)-th binomial tail is \(N\binom{N-1}{j-1}s^{j-1}(1-s)^{N-j}\) by telescoping the derivatives of its terms.
Each tail vanishes at zero.
Integration gives \(P(s)=\sum_{j=1}^N(a_{j-1}/N)\Pr\{\operatorname{Bin}(N,s)\ge j\}\).
Clear all denominators, including that of \(u+P(u)\), by the same \(L\) and take \(m_j=La_{j-1}/N\).
This proves (8).

### Recovery at every algebraic nullity

Let \(x\in M_H\) be positive with \(\nu(x)=t\in(0,1)\) algebraic.
Choose a positive integer \(a\) and \(b=\lfloor at\rfloor\) so that
\[
                               u=at-b
\]
belongs to \((0,1)\) and satisfies (6).
When \(t\) already satisfies (6), use \(a=1,b=0\).
Otherwise \(t\) is irrational.
Take \(a\) so large that \(a|t-t'|>1\) for every other real conjugate \(t'\).
The rational affine change maps exactly the conjugates of \(t\) to the conjugates of \(u\), so all the other real ones leave \([0,1]\).

For \(a=1,b=0\) put \(y=x\), \(K=H\).
In the other case start with \(\operatorname{diag}(x,\ldots,x)\) of size \(a\).
Apply [C248 v2, (8)](Yin_C_A0248_v2.md#removing-one-dimension-and-passing-to-a-scalar) by appending \(b\) rows, each with a fresh free cyclic generator.
The resulting bounded matrix has nullity \(at-b=u\).
Use one further free cyclic generator in (9) there to obtain a positive contraction \(y\) of nullity \(u\) in the overgroup \(K\).
Both formulas use only \(x\) and the displayed additional letters.
For arbitrary bounded input the same calculations give rational expressions in that input without assuming it belongs to a group-ring division closure.

Take \(N,L,m_j\) from (8) and the \(N\) copies \(y_1,\ldots,y_N\) of \(y\) in \(K^N\).
For \(1\le j\le N\) put
\[
                Y_j=\sum_{\substack{I\subseteq\{1,\ldots,N\}\\
                                    |I|=N-j+1}}
                                    \prod_{i\in I}y_i .
\]
The \(y_i\) commute and have independent spectral coordinates because they lie in separate factors.
The displayed sum vanishes exactly when at least \(j\) coordinates vanish, so
\(\nu(Y_j)=\Pr\{\operatorname{Bin}(N,u)\ge j\}\).
This use of the zero events requires no projections in the expression.

In \(K^N\), take a block diagonal \(T\) with \(aL\) copies of the original \(x\) in the first factor and \(m_j\) copies of each \(Y_j\).
It is positive and has integer nullity
\[
            c=aLt+\sum_j m_j\nu(Y_j)
                    =Lb+Lu+\sum_j m_j\nu(Y_j).
\]
Adjoin \(c\) free cyclic generators \(w_i\).
For \(h\) the size of \(T\) set \(V_{ij}=w_i^{j-1}\), \(1\le i\le c,\ 1\le j\le h\).
The [single Gram inverse of C124 v2](Yin_C_A0124_v2.md#a-single-gram-inverse) gives
\[
           \pi_{\ker T}=I-T(T^*T+V^*V)^{-1}T^*.                    \tag{9}
\]
Indeed each free row lowers the remaining nullity by one.
Thus \(V\) maps the affiliated kernel of \(T\) injectively onto a submodule of \(U^c\) of dimension \(c\), where \(U\) is the affiliated algebra of the enlarged group.
This image is the module of a range projection by polar decomposition, hence equals \(U^c\) by faithfulness.
The formula for the left support in that argument applies since \(T=T^*\).
The first diagonal entry is precisely \(\pi_{\ker x}\) in the distinguished factor.
When \(x\in D_k(H)\) it lies in \(D_k(K^N*F_c)\) by the closure under true matrix inverses.
The coefficients in the construction are rational.
This is recovery in an overgroup, with no descent asserted.

For \(a=1,b=0\) the construction takes all direct products first, finishing the proof of (6).
For example the two roots \((2\pm\sqrt2)/4\) are real conjugates in \((0,1)\), so for either one the first order of operations fails on (3) and the second succeeds.
The argument gives the algebraic part of the at most countable set for the larger class of constructions.
It leaves the transcendental part of that set open for a given list of auxiliary groups.

### The criterion for an individual matrix

For a finitely generated marked group \(G\), let \(B_G\) be its word problem, coded by the words equal to the identity.
An oracle \(X\) computes a real if there is an algorithm using \(X\) to approximate it within \(2^{-n}\) on input \(n\).
Suppose \(G\) is torsion-free, \(B_G\le_T X\) and \(A\) is a finite matrix over \(D_{\mathbb Q}(G)\).
Then the following conditions are equivalent.

1. \(X\) computes \(\nu(A)\).
2. In some finitely generated torsion-free overgroup \(J\ge G\) with \(B_J\le_T X\), the projection \(\pi_{\ker A}\) has entries in \(D_{\mathbb Q}(J)\).

This is an existence assertion for a given input.
In the reverse direction, one can use the fixed rational expressions for the entries of the projection.
For a rational matrix in the division closure, (5) with the underlying group letters as inputs gives a lower approximation to rank using \(B_J\).
Indeed if \(P\) has \(h\) inputs and rational group-ring entries, choose a rational bound \(D>\|P\|^2\) by summing absolute coefficients, squaring and adding one.
Then
\[
          h-\operatorname{tr}\big((I-P^*P/D)^n\big)
                             \uparrow\operatorname{rk}P .
\]
Each term is computable by finite word tests.
For a projection and its complement the sum of ranks is known, giving two-sided approximation by the [argument of C395](Yin_C_A0395_v1.md#rank-approximation-on-promised-expressions).
Subgroup inclusion preserves the original projection and trace.
This proves \(2\Rightarrow1\).

For the converse set \(T=I-(I+A^*A)^{-1}\), \(r=\nu(A)\).
If \(r\) is an integer, use (9) with this \(T\) and \(r\) free rows, including no extra row when \(r=0\).
Suppose now that \(r=b+t\), \(b\in\mathbb Z_{\ge0}\), \(0<t<1\).
As above, use \(b\) free rows and the [positive scalar compression](Yin_C_A0248_v2.md#removing-one-dimension-and-passing-to-a-scalar) to obtain a bounded positive scalar \(y\) of nullity \(t\) in the rational-coefficient division closure of a free cyclic enlargement \(K\) of \(G\).
If \(A\) is already a bounded positive scalar with noninteger nullity, simply take \(y=A\), \(K=G\).

We construct the supplementary matrix of nullity \(1-t\) required in [C124 v2](Yin_C_A0124_v2.md#a-single-gram-inverse) with the given oracle bound.
Choose \(k,m\ge1\) such that, with \(\delta=t^k\),
\[
                \delta<1/4,\qquad 4m\delta<1-t<5m\delta .
\]
The open interval of admissible \(m\) has length \((1-t)/(20\delta)\), tending to infinity with \(k\).
One can find the pair using \(X\) by interleaving tests of the strict inequalities.
Take \(k\) independent copies of \(y\) in \(K^k\) and sum them to obtain a positive scalar \(D_0\) of nullity \(\delta\).
Positivity gives intersection of their kernels, and the product trace gives the power.

Choose a set \(I\subseteq\mathbb N_0\) with membership decidable using \(X\) and
\[
                  4\delta+\delta^2
                      \sum_{\ell\in I}(1-\delta)^\ell
                                  = (1-t)/m .                     \tag{10}
\]
Explicitly, start with \(z_0=((1-t)/m-4\delta)/\delta\in(0,1)\).
Approximate \(z_\ell\) within \(1/8\), take \(\epsilon_\ell=1\) if the approximation is at least \(1/2\) and zero otherwise, and put
\[
                z_{\ell+1}=(z_\ell-\epsilon_\ell\delta)/(1-\delta).
\]
When \(\epsilon_\ell=1\) one has \(z_\ell\ge3/8>\delta\).
When \(\epsilon_\ell=0\) one has \(z_\ell\le5/8<1-\delta\).
These facts keep all remainders in \([0,1]\).
All finite steps are computable with \(X\), using fixed approximation procedures, since every denominator is a positive computable real.
The geometric remainder tends to zero, proving (10) with \(I=\{\ell:\epsilon_\ell=1\}\).
This is the [overlapping choice of C414](Yin_C_A0414_v1.md#a-computable-list-of-expressions-for-projections), with the target now depending on \(t\).

Use \(D_0\) for the lamp weight in [C248 v2, (5)–(6)](Yin_C_A0248_v2.md#a-finite-system-with-two-endpoint-conditions).
There take \(a_0=0,b_0=1,\ \Lambda=\mathbb N_0\setminus I\), considered as a subset of \(\mathbb Z\).
The interval computation uses only positive bounded independent weights with probability \(\delta\) of vanishing, the regular shift and the commuting auxiliary factor with the prescribed commutators.
It gives a bounded matrix \(Y\) over \(D_{\mathbb Q}((K^k\wr\mathbb Z)\times L_\Lambda)\) of nullity exactly (10), including the four free coordinates per interval.
The [integral array law](Yin_C_A0248_v2.md#a-group-recording-a-set-of-lengths) defines \(L_\Lambda\) as a finitely generated torsion-free solvable group.
Its word problem is computable in \(X\), since a word needs only finitely many membership tests on \(\Lambda\) to perform the integer array multiplications and translations.
Free product normal forms, finite products and finite lamp configurations similarly preserve the bound on the word problems.

Now form \(T\oplus(Y^*Y)^{\oplus m}\) with \(G\) included in the first factor of the origin lamp.
Its nullity is \(b+1\).
Applying (9) with \(b+1\) additional free rows recovers the first diagonal block \(\pi_{\ker A}\).
Every operation preserves torsion-freeness and finite generation.
This proves \(1\Rightarrow2\).

In particular, for a rational group-ring matrix the word problem computes its nullity exactly in the sense of real approximation if and only if recovery over rational coefficients is possible without raising the Turing degree of that word problem.
This criterion allows the overgroup to depend on the input.
For an actual rational-coefficient input a nullity that is not computable from its group's word problem would refute [A0001](../tasks/Yin_T_A0001_v1.md#contract), since every integer is computable.
The criterion produces no such input.

### A bound for the one-atom model

Take a single \(x\) of law (3) and \(0<t<1\).
Allow the constructions of the monotonicity argument with finitely generated torsion-free auxiliary and acting groups having word problems computable in \(X\).
The following test condition is on the construction, independent of \(t\).
At each dyadic \(q=a/2^d\in[0,1]\) replace each input group by
\[
                     H_q=(\mathbb Z/2\mathbb Z)^d\times\mathbb Z .
\]
In its finite factor use a sum \(e\) of \(a\) distinct character projections in a fixed order.
The characters take values \(1,-1\), so the coefficients of \(e\) are rational and can be found from \(a,d\).
Use \(x(q)=(1-e)(2+v+v^{-1})\), with \(v\) the cyclic generator.
This has the required zero mass \(q\) and atomless remaining law.
Require the resulting ambient test group \(J_q\) to be sofic for every such \(q\).
The test groups may have torsion.
They are only used to evaluate polynomial ranks.

Under this condition, **some** such construction recovers \(\pi_{\ker x}\) if and only if \(t\) is computable in \(X\).
In the necessity direction arbitrary complex scalar constants are allowed.
The sufficient construction uses rational constants.
There is no assumption on soficity of the group originally carrying \(x\).

For sufficiency use the scalar calculation in (10) directly with \(y=x\), followed by the same construction (9) with one free row.
In this argument one uses \(x\) itself as the exposed leaf instead of an expression over the group letters, so the resulting projection is rational in the permitted operators.
Before the last free row all dyadic test groups are amenable, since the finite-by-cyclic leaf, its finite powers, the restricted wreath product by the integers and \(L_\Lambda\) are amenable.
Amenable groups have sofic approximations by restricting translations on Følner sets where they stay in the set and completing the partial bijections to permutations.
For any finite list of products the error is bounded by the relative sizes of the finitely many boundary sets, and a nonidentity translation has no fixed points where it stays in the set.
The last free cyclic enlargement is an HNN extension over the trivial subgroup.
That subgroup is monotileably amenable by its singleton, so [Collins and Dykema, Corollary 3.6](../audits/literature/CD11/Yin_U001.md#hnn-soficity) gives the required soficity.

For necessity first consider (5) at rational scalar coefficients.
The word problems of the dyadic models are uniformly computable in \(X\), by the normal forms already described and the effective dyadic substitution.
The rank of a rational matrix over \(J_q\) is then uniformly computable from \(X\).
Here is the bound.
Clear denominators and set \(B=P^*P\) for the resulting integral matrix \(P\) with \(h\) inputs.
Take an integer \(D>1\) greater than \(\|B\|\) using the absolute coefficient bound.
For the spectral measure \(\sigma\) of \(B\), with total mass \(h\), the sofic determinant estimate gives
\[
                       \int_{(0,D]} \log s\,d\sigma(s)\ge0 .
\]
For the [finite integral determinant argument](../audits/literature/JZ19/Yin_U001.md#jz19-u001), replace the group letters by permutation matrices from a sofic approximation and form the Gram matrices there.
Their norms are bounded by the same \(D\), their normalized group-coordinate moments tend to the original moments by the sofic word tests, and their products of nonzero eigenvalues are integers at least one by the characteristic polynomial.
To pass to the displayed inequality, for each \(0<\epsilon<1\) bound the logarithm with value zero assigned at zero from above by the continuous function equal to \(\log s\) on \([\epsilon,D]\) and linear from zero at zero to \(\log\epsilon\) at \(\epsilon\).
These functions decrease pointwise to the desired function as \(\epsilon\downarrow0\).
Moment convergence on the common compact interval gives convergence of their integrals.
Monotone convergence after subtracting from \(\log D\) yields the inequality.

Consequently
\(\sigma((0,\epsilon])\le h\log D/|\log\epsilon|\).
The excess of \(\operatorname{tr}((I-B/D)^n)\) over the nullity is bounded by this term plus \(h(1-\epsilon/D)^n\).
One can take \(\epsilon=D^{-j}\), first choosing \(j\) and then \(n\) to give any required precision.
This proof uses no algorithm to find the sofic models.

For a fixed finite tuple of arbitrary complex coefficients, include any conjugated coefficients that occur in the polynomial realization.
Use the [sofic coefficient invariance](Yin_C_A0007_v10.md#scalars-in-the-division-closure-on-a-sofic-group) and the [argument with finite extensions of scalars and central variables](Yin_C_A0159_v1.md#specializing-the-central-group-generators).
More explicitly, their field over \(\mathbb Q\) is finite of some degree \(l\) over a purely transcendental field \(\mathbb Q(z_1,\ldots,z_r)\).
Replace each coefficient by its matrix of multiplication in a fixed basis over this last field.
These finitely many matrices of rational functions can be included as finite data in the algorithm, with no need to evaluate the given complex numbers numerically.
The matrix obtained by this replacement has rank \(l\) times the original rank.
Indeed a scalar change of basis over \(\mathbb C\) gives the direct sum over the embeddings of the finite extension, and their ranks agree by coefficient invariance.
This argument applies to the already expanded polynomial matrix, with conjugated constants treated as separate constants.

Clear the nonzero scalar polynomial denominators.
Replacing the \(z_i\) by independent central cyclic generators preserves rank, since almost every point on their torus has coordinates algebraically independent over \(\mathbb Q\) and [the same field invariance](Yin_C_A0159_v1.md#a-field-controlling-ranks) applies to each such specialization.
The product \(J_q\times\mathbb Z^r\) is sofic by taking products of the finite permutation models, with the cyclic coordinates modeled by larger and larger finite tori.
Its word problem is uniformly computable in \(X\).
The preceding integral estimate computes the rank and division by \(l\) gives the desired rank.
The finite data for the constants are independent of \(q\).
This is an existence result for a fixed tuple, without an algorithm to infer its field relations from numerical approximations.

By (5), \(f(s)=\operatorname{rk}P(s)-b\) is continuous and nonincreasing on \([0,1]\).
At the actual mass \(t\) of a successful recovery it satisfies \(f(t)=t\).
For dyadic \(q\) we therefore have \(q<t\) exactly when \(f(q)>q\), and \(q>t\) exactly when \(f(q)<q\).
The two strict tests can be run concurrently to find arbitrarily close lower and upper bounds.
This proves necessity.
Even without soficity, at rational coefficients the lower approximations to \(f(q)\) enumerate the dyadics below \(t\) relative to \(X\).
The use of polynomial ranks here is essential, since a true inverse needed at \(t\) could be undefined at a test point \(q>t\).

### An obstruction to using the same auxiliary groups for all computable masses

Fix an oracle \(X\) and a list of the preceding finite group constructions given uniformly in \(X\), with the word problems of all auxiliary and acting groups uniformly decidable in \(X\).
Keep the soficity condition at every dyadic test.
Allow every finite expression using the permitted operators there, and arbitrary complex constants.
There is an \(X\)-computable \(t\in(0,1)\) for which **none** of those expressions recovers the kernel projection in the model (3).

To see this, enumerate the polynomial matrices and integers \(b\) that enter the calculation of (5), allowing extra choices.
For complex constants enumerate all finite candidate data of the preceding field calculation.
More precisely, treat each formal scalar coefficient of a polynomial matrix, including any conjugated one, as an independent symbol.
Take all integers \(l\ge1,r\ge0\) and all choices of \(l\)-square matrices over \(\mathbb Q(z_1,\ldots,z_r)\) for these symbols, with formally nonzero denominators.
For each choice, clear the scalar polynomial denominators of the resulting block polynomial and use the central cyclic variables as before.
For a true field representation this still computes (5) after dividing the new rank by \(l\) and subtracting \(b\).
For arbitrary data the same procedure gives a continuous nonincreasing real function on \([0,1]\) by the polynomial rank assertion, since the added cyclic variables belong to a fixed tensor factor.
No test of the field relations or of the domain of a rational expression is needed.
All the functions are uniformly computable at dyadics in \(X\) by the integral estimate.

Clip each function to \([0,1]\) by taking its maximum with zero and then its minimum with one.
Each resulting function has a unique fixed point by continuity and monotonicity.
The strict dyadic comparisons above compute these points uniformly in \(X\), allowing zero as an unconditional lower bound and one as an unconditional upper bound.
Every successful recovery must have its mass in this sequence.
Starting with \([1/4,3/4]\), at step \(j\) approximate the \(j\)-th point to within one eighth of the current interval length.
Keep the leftmost quarter of the interval if the approximation is at least the midpoint, and the rightmost quarter otherwise.
The new closed interval omits this point and has one fourth of the length.
The unique limit is computable in \(X\) and avoids the whole sequence.
The existence of a separate auxiliary construction for each computable \(t\) in (10) is compatible with this obstruction.
The choices of auxiliary group in that argument cannot all be taken from such a uniform list.

### Scope and provenance

The results distinguish passage to an overgroup from recovery in \(D_k(G)\) itself.
The [full range theorem](Yin_C_A0248_v2.md#statement) already realizes prescribed masses in varying groups conditionally on a failure of integrality.
Here the halving formula has no dependence on that mass, the algebraic recovery uses no independently prescribed set of lengths, and the word problem test measures what information is needed for a supplementary group.
Neither the one-atom model nor the feedback argument uses all the original group letters.
A construction using those letters separately could evade the monotonicity restriction.

A discriminating question for [the approximation strategy](../strategies/Yin_S_A0003.md#current-allocation) is whether a finitely generated torsion-free \(G\) can have a rational matrix nullity that is not computable relative to \(B_G\).
By the individual criterion such an example would exclude rational-coefficient recovery even after every enlargement respecting that bound.
The negative answer to this question would supply separate recoveries with no increase of word-problem degree, with a remaining descent problem and no immediate integer conclusion.
The known [fixed word problem reduction](Yin_C_A0414_v1.md#statement) separates approximating the displayed masses from deciding their vanishing.
A computable sequence with undecidable zero set alone does not meet the new test.

The main researcher supplied the compression (1), and the strategic delegate for Yin developed the argument on halving, monotonicity and recovery on 13 December 2026 UTC.
The search for a uniform way to obtain complementary dimensions compared [C124 v1](Yin_C_A0124_v1.md#statement), [C124 v2](Yin_C_A0124_v2.md#statement), [C248 v2](Yin_C_A0248_v2.md#statement), [C395](Yin_C_A0395_v1.md#statement) and [C414](Yin_C_A0414_v1.md#statement).
On 2026-12-13 UTC the additional search for positivity of Bernstein coefficients under degree elevation led to the [published Qian–Riedel–Rosenberg paper](https://doi.org/10.1016/j.ejc.2010.11.004).
The title page, basis convention and Theorem 1 on printed p. 449 (PDF p. 2), also restated on p. 456, were checked in the author's copy.
This is attribution for the coefficient estimate proved here.
The paper's proof and its further results were not audited.
No priority claim is made.

## Assessment history

### Decision recovery-in-overgroups

| Field | Value |
| --- | --- |
| date | 2026-12-13T03:28 |
| status | open |
| reason | The rank comparison, algebraic recovery and both computability tests require independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All five assertions, including the precise inputs, admissible group operations and the separate individual and uniform conclusions. |
| argument | [Proof](#argument) | Whole proof including (1)–(10), the conditional examples, direct and free products, wreath products, dyadic tests, coefficient transfer and diagonalization. |
| dependency | [Actual subgroup representation](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Affiliated operations, trace and inclusion of the coefficient division closure. |
| dependency | [Gram elimination](Yin_C_A0132_v1.md#argument) | True matrix inverses over the scalar division closure. |
| dependency | [Free intersections](Yin_C_A0124_v1.md#free-conjugates-and-sums-of-positive-operators) | The two initial kernels in (1). |
| dependency | [Recovery with a supplementary nullity](Yin_C_A0124_v2.md#a-single-gram-inverse) | The projection formula for a selfadjoint matrix of integer nullity. |
| dependency | [Scalar compression and the interval construction](Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) | The free rows, the group of length tests and (5)–(6) there, positive integral realization and conditional projections. |
| dependency | [Finite intervals](Yin_C_A0415_v1.md#interval-equations) | Restricting the input and retaining the whole output. |
| dependency | [Rank strata](Yin_C_A0128_v1.md#decision-rank-strata-at-fixed-support) | Polynomial rank sublevels over a tracial von Neumann algebra. |
| dependency | [Free products with amalgamation](Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) | Exact maximum for the two bounded vertex rows with an arbitrary tensor factor. |
| dependency | [Finite windows](Yin_C_A0411_v1.md#finite-windows-in-an-amenable-action) | Dimension comparison under compression in the amenable quotient. |
| dependency | [Rational realization](Yin_C_A0131_v2.md#linear-pencils-for-scalar-rational-operations) | Polynomial matrices and invertible pivots for all true inverses. |
| dependency | [Coefficient fields](Yin_C_A0159_v1.md#a-field-controlling-ranks) | Countable sets of polynomial relations and the use of finite extensions and central variables. |
| dependency | [Polynomial ideals](Yin_C_F0091_v1.md#reuse-and-accepted-source-inputs) | Finite generation over a countable field. |
| dependency | [Word problem bounds](Yin_C_A0395_v1.md#rank-approximation-on-promised-expressions) | Semicomputability of rational ranks and two-sided approximation for projections. |
| dependency | [Overlapping digits](Yin_C_A0414_v1.md#a-computable-list-of-expressions-for-projections) | The effective choice for the interval construction, adapted to (10). |
| dependency | [Sofic HNN extensions](../audits/literature/CD11/Yin_U001.md#hnn-soficity) | Corollary 3.6 over the trivial subgroup. |
| dependency | [Sofic coefficient invariance](Yin_C_A0007_v10.md#scalars-in-the-division-closure-on-a-sofic-group) | Equality of complex ranks after field automorphisms in the dyadic groups. |
| support | [Permutation approximation](../audits/literature/JZ19/Yin_U001.md#rank-and-approximation-definitions) | Sofic conventions and integral matrix comparison. The determinant estimate is supplied directly. |
| support | [Bernstein coefficients](../literature/pdf/QRR11.pdf#page=2) | Qian, Riedel and Rosenberg, Theorem 1 on printed pp. 449 and 456, for attribution of uniform convergence under degree elevation. |

### Decision reviewed-recovery-in-overgroups

| Field | Value |
| --- | --- |
| date | 2026-12-13T03:37 |
| status | proved |
| reason | The independent review verifies all five statements, including the scope of the exposed inputs, the algebraic criterion and the distinction between individual and uniform recovery. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All five assertions, including the precise inputs, admissible group operations and the separate individual and uniform conclusions. |
| argument | [Proof](#argument) | Whole proof including (1)–(10), the conditional examples, direct and free products, wreath products, dyadic tests, coefficient transfer and diagonalization. |
| dependency | [Actual subgroup representation](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Affiliated operations, trace and inclusion of the coefficient division closure. |
| dependency | [Gram elimination](Yin_C_A0132_v1.md#argument) | True matrix inverses over the scalar division closure. |
| dependency | [Free intersections](Yin_C_A0124_v1.md#free-conjugates-and-sums-of-positive-operators) | The two initial kernels in (1). |
| dependency | [Recovery with a supplementary nullity](Yin_C_A0124_v2.md#a-single-gram-inverse) | The projection formula for a selfadjoint matrix of integer nullity. |
| dependency | [Scalar compression and the interval construction](Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) | The free rows, the group of length tests and (5)–(6) there, positive integral realization and conditional projections. |
| dependency | [Finite intervals](Yin_C_A0415_v1.md#interval-equations) | Restricting the input and retaining the whole output. |
| dependency | [Rank strata](Yin_C_A0128_v1.md#decision-rank-strata-at-fixed-support) | Polynomial rank sublevels over a tracial von Neumann algebra. |
| dependency | [Free products with amalgamation](Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) | Exact maximum for the two bounded vertex rows with an arbitrary tensor factor. |
| dependency | [Finite windows](Yin_C_A0411_v1.md#finite-windows-in-an-amenable-action) | Dimension comparison under compression in the amenable quotient. |
| dependency | [Rational realization](Yin_C_A0131_v2.md#linear-pencils-for-scalar-rational-operations) | Polynomial matrices and invertible pivots for all true inverses. |
| dependency | [Coefficient fields](Yin_C_A0159_v1.md#a-field-controlling-ranks) | Countable sets of polynomial relations and the use of finite extensions and central variables. |
| dependency | [Polynomial ideals](Yin_C_F0091_v1.md#reuse-and-accepted-source-inputs) | Finite generation over a countable field. |
| dependency | [Word problem bounds](Yin_C_A0395_v1.md#rank-approximation-on-promised-expressions) | Semicomputability of rational ranks and two-sided approximation for projections. |
| dependency | [Overlapping digits](Yin_C_A0414_v1.md#a-computable-list-of-expressions-for-projections) | The effective choice for the interval construction, adapted to (10). |
| dependency | [Sofic HNN extensions](../audits/literature/CD11/Yin_U001.md#hnn-soficity) | Corollary 3.6 over the trivial subgroup. |
| dependency | [Sofic coefficient invariance](Yin_C_A0007_v10.md#scalars-in-the-division-closure-on-a-sofic-group) | Equality of complex ranks after field automorphisms in the dyadic groups. |
| support | [Permutation approximation](../audits/literature/JZ19/Yin_U001.md#rank-and-approximation-definitions) | Sofic conventions and integral matrix comparison. The determinant estimate is supplied directly. |
| support | [Bernstein coefficients](../literature/pdf/QRR11.pdf#page=2) | Qian, Riedel and Rosenberg, Theorem 1 on printed pp. 449 and 456, for attribution of uniform convergence under degree elevation. |
| review | [Whole independent finding](../audits/reviews/Yin_R_A0371_v1.md#recovery-in-overgroups) | All five assertions, the proof through (1)–(10), the dyadic computability and diagonal arguments and all inputs. |

## Current assessment

[Selected decision](#decision-reviewed-recovery-in-overgroups)
