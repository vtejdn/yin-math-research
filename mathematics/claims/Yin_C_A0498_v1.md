---
author: Yin
---

# Uniformity in complex coefficients and bounds on the parameters of large rank drops

This project deduction was developed for Yin by the delegated researcher on 13 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [S24](../strategies/Yin_S_A0024.md#route).
In comparing two groups, three tensor differences measure the discrepancy of their eigenspace dimensions at all complex numbers simultaneously.
For the arithmetic bound we keep an intermediate variable in a system of equations for a power.
This allows other eigenvalues to be zeros of the approximating polynomial.

## Statement

Let \(\mathcal G\) be either all discrete groups or all torsion-free discrete groups.
Use left convolution, regular rank and nullity \(\nu\) given by the respective dimensions of the closed range and the kernel, with the canonical group trace summed on matrix diagonals.
We use markings of any finite length, allowing repeated elements.
A word test asks whether a word in the marking equals the identity.
An arbitrary group with a finite list of elements can be replaced by their subgroup by right coset decomposition.

1. Assume that for each fixed integral word matrix the nullity is continuous under marked convergence in \(\mathcal G\).
   Fix a rectangular matrix shape and a finite list of formal words allowed in each entry.
   For every \(\varepsilon>0\) there is a radius \(R\) such that two markings \(U,V\) in \(\mathcal G\) agreeing on the word tests of length at most \(R\) satisfy
   \[
          \sup_{c}\big|\nu_U(A(c))-\nu_V(A(c))\big|
                      \le\varepsilon .                                \tag{1}
   \]
   Here \(c\) ranges over **all** assignments of complex coefficients to the listed terms, with the same assignment used on both groups.
   The same assertion holds with rank in place of nullity.
   A computable radius for integral word matrices at rational errors gives a computable radius in (1), with no oracle for the coefficients.

2. Under the same continuity hypothesis, for every fixed complex word pencil \(A(z)=A_0+zA_1\) and \(\delta>0\), the set
   \[
      \bigcup_{U\in\mathcal G}
      \left\{z\in\mathbb C:
            \nu_U(A(z))-\inf_{w\in\mathbb C}\nu_U(A(w))\ge\delta
      \right\}                                                        \tag{2}
   \]
   is finite.
   This also holds for a fixed one-variable polynomial matrix and for eigenvalues of dimension at least \(\delta\) of a fixed square rational matrix expression over the complex group ring, allowing unbounded affiliated outputs.
   Only evaluations with all indicated inverses defined in the affiliated algebra are used.

3. In this part use the unrestricted class, or use the torsion-free class **assuming** the half-trace projection hypothesis of [C491](Yin_C_A0491_v1.md#statement), equivalently failure of complex strong Atiyah for the torsion-free class.
   Assume individual determinant class throughout the chosen class, meaning finiteness of the [omitted-zero logarithmic determinant](../tasks/Yin_T_A0006_v2.md#contract) for every square integral group-ring matrix.
   Then (1) holds with a computable radius and (2) holds.
   For integral pencils the set (2) is contained in the roots of a computable finite list of nonzero integer polynomials.
   Their degrees and logarithmic heights admit polynomial bounds in the size, total absolute coefficient sum and \(1/\delta\).
   Explicit bounds are given in [(10)–(12)](#degree-and-height).
   For both the list and the radius take rational positive errors and thresholds and one common positive integer constant from the determinant estimate (6).
   Its existence suffices for computability, and no numerical value for it is claimed.
   The list works simultaneously for every choice of group labels subject to the given size and coefficient bounds.
   There is also a computable finite covering list for the polynomial and rational expressions in part 2 with algebraic constants given by exact number field data.

4. The tests on finite powers in [the final comparison](#what-the-computation-does-not-decide) cannot distinguish halting by sofic realizations from nonhalting by failure of all realizations.
   This assertion uses no determinant hypothesis on all groups.

Thus a failure of uniformity in (1), infinitely many distinct parameters in (2), or nonexistence of an algorithm computing a radius in (1) from the shape, word lists and rational error forces an injective positive integral Gram matrix of determinant zero over a finitely generated group in the class of part 3.
The last conclusion in the torsion-free class retains the projection hypothesis.
The argument supplies no example of such failure.

## Argument

### Passing from a pencil to eigenspaces

Pad rectangular matrices by zeros to square matrices, which adds a fixed constant to nullity.
For a size \(k\) pencil and any marking \(J\), put
\[
             \nu_J(z)=\nu_J(A(z)),\qquad \rho_J=\inf_z\nu_J(z).
\]
The interpolation bound [C488, (2)](Yin_C_A0488_v1.md#pencils-and-the-total-size-of-their-rank-drops) gives
\[
                 \sum_{z\in F}(\nu_J(z)-\rho_J)\le k                 \tag{3}
\]
for every finite \(F\subset\mathbb C\).
Its proof applies to arbitrary complex coefficients since it uses multiplication on scalar polynomial vectors, interpolation at distinct points and lower semicontinuity of rank.

For positive integers \(b,\ell\), use [the construction of C497, (4)–(5)](Yin_C_A0497_v1.md#cutting-out-a-finite-exceptional-set).
Take \(b\) copies in direct sum, append \(\ell\) rows of successive powers starting with the identity, one free cyclic generator per row, and then do the same to the adjoint with fresh generators and take the adjoint back.
In \(J*F_{2\ell}\) this gives a square pencil of size \(h=bk+\ell\) satisfying
\[
             B_J(z)=B_J(a)+(z-a)B_{1,J},\qquad
             \nu(B_J(z))=\eta_J(z):=(b\nu_J(z)-\ell)_+.             \tag{4}
\]
Indeed [C248 v2, (8)](Yin_C_A0248_v2.md#removing-one-dimension-and-passing-to-a-scalar) removes one unit of nullity per row down to zero, for bounded inputs also with torsion.
Before the second set of rows the adjoint has nullity \(\ell+\eta_J(z)\).
The two adjoints cancel on the original entries, so polynomial dependence on any other parameters is preserved.
The new rows and columns are independent of all parameters.
These extensions preserve torsion-freeness by free product normal form.

For \(a\) with \(\eta_J(a)=0\), \(B_J(a)\) is a square affiliated unit by polar decomposition and finiteness of the trace.
Put \(T_J=-B_J(a)^{-1}B_{1,J}\).
Since \(B_J(z)=B_J(a)(I-(z-a)T_J)\), the eigenspace of \(T_J\) at \((z-a)^{-1}\) has dimension \(\eta_J(z)\) for \(z\ne a\).
Throughout we use the [affiliated column modules of C453](Yin_C_A0453_v1.md#conventions-on-modules-and-traces).
Their images and kernels are projection modules, their trace dimensions are additive under splitting, and trace-preserving inclusions preserve the affiliated operations.

### One radius for every complex specialization

We prove (1) for any word matrix polynomial over the integers in \(s\) commuting complex parameters.
For \(s=0\) use the hypothesis and compactness of the marked space.
Indeed the normal subgroup axioms are closed constraints on membership bits and so are the torsion-free implications when imposed, as in [C447](Yin_C_A0447_v1.md#word-tests-and-traces).
The resulting compact space has the finite word tests as a neighborhood basis.
If a computable radius is given, use it at this step.

Induct on \(s\).
Write the tuple as \((t,z)\) with last parameter \(z\).
We can reduce to a pencil in \(z\) by [C488, linearization](Yin_C_A0488_v1.md#other-matrices-fields-and-eigenvalues).
For degree \(d\ge1\) use the extra variables for \(zx,\ldots,z^{d-1}x\) and their successive defining equations.
The solution is a graph, so nullity is preserved.
Degree zero uses the induction hypothesis directly.

Fix a positive rational \(\varepsilon\) and take \(b=\lceil4/\varepsilon\rceil\).
We will prescribe finitely many matrices in \(t\) alone, using the inductive radius for each with error \(1/(16b)\).
Use first the original pencil at \(16bk+1\) distinct fixed integers.
By (3) the minimum nullity on this list is within \(1/(16b)\) of \(\rho_J\).
Consequently when the two markings agree on the required tests,
\[
                 |b\rho_U-b\rho_V|\le 1/8
\]
for every \(t\), with the dependence on \(t\) suppressed.
For comparison at a given \(t\), take
\[
                 \ell=\lfloor b\rho_U\rfloor+2,\qquad
                 \tfrac12<\ell-b\rho_J\le3\quad(J=U,V).
\]
In each marking at most \(2bk\) points have \(\eta_J(z)>0\), by (3).
Choose \(a\) among \(3,6,\ldots,3(4bk+2)\) with \(\eta_U(a)=\eta_V(a)=0\).
For the radius we include **all** choices \(1\le\ell\le bk+2\) and all displayed choices of \(a\), so no decision about a real nullity is needed.

For \(J,K\) chosen from \(U,V\), with the extra free factors of (4), consider the polynomial matrix in \(t\)
\[
       B_{1,J}\otimes B_K(a)-B_J(a)\otimes B_{1,K}
\]
on \((J*F_{2\ell})\times(K*F_{2\ell})\), with separate product markings.
Let \(D_{JK}\) be its nullity.
For the chosen \(\ell,a\), left multiplication by the affiliated inverse of \(B_J(a)\otimes B_K(a)\) gives the negative of \(T_J\otimes I-I\otimes T_K\).
Put
\[
  e_{\lambda,j}(J)=\nu((T_J-\lambda)^j)-\nu((T_J-\lambda)^{j-1})
              \qquad(\lambda\in\mathbb C,\ j\ge1).
\]
By [C453, (1)](Yin_C_A0453_v1.md#statement) with both central weights equal to the identity and the unnormalized matrix traces,
\[
      D_{UU}-2D_{UV}+D_{VV}
          =\sum_{\lambda,j}\big(e_{\lambda,j}(U)-e_{\lambda,j}(V)\big)^2 .
                                                                         \tag{5}
\]
The three series converge absolutely, and no normality or boundedness of \(T_J\) is required.

Use the inductive radius for the displayed polynomial matrix on the product markings, for each of the finite choices.
Agreement of \(U,V\) through radius \(R\) implies agreement through that same radius among the three product markings.
Indeed one projects a word onto each factor and reduces alternating syllables in the free product.
Each identity test on an original group involves a concatenation of at most the original number of letters, since reduction only joins or deletes syllables.
Thus the same reductions are available in either marking.
With the maximum of the required radii we have
\[
      |D_{UU}-D_{UV}|,\ |D_{VV}-D_{UV}|\le 1/(16b).
\]
By (5) at \(j=1\) and \(\lambda=(z-a)^{-1}\), this bounds \(|\eta_U(z)-\eta_V(z)|\) by \(1\) simultaneously for all \(z\ne a\).
At \(a\) the difference vanishes.
The quantities \(b\nu_J(z)-\eta_J(z)=\min(b\nu_J(z),\ell)\) lie in \([\ell-3,\ell]\).
Hence \(|\nu_U(z)-\nu_V(z)|\le4/b\le\varepsilon\).
This completes the induction, with a finite recursive prescription for the radius whenever the base case has one.
Giving every listed coefficient its own parameter proves (1).

### Finiteness of the possible large drops

Take a radius from (1) for the pencil with error smaller than \(\delta/4\).
The infima \(\rho_J\) then differ by at most that error within each word pattern.
Choose one realizing marking for each of the finitely many realized patterns.
Every point in (2) has excess at least \(\delta/2\) for one of these representatives.
Each representative contributes at most \(2k/\delta\) such points by (3).
This argument does not require an algorithm to select representatives.

Linearizing the last parameter as above proves the polynomial assertion.
For a fixed rational expression \(Y\), take the [actual system of C347 v3](Yin_C_A0347_v3.md#an-actual-linear-system-and-its-spectral-comparison) and subtract \(zI\) in the output block.
Every evaluation under consideration has affiliated-invertible auxiliary block, hence the pencil nullity is \(\nu(Y-z)\).
This linearization uses only the algebraic part of that construction.
The latter nullity is zero off a countable set, since [C453, (1)](Yin_C_A0453_v1.md#statement) applied to \(Y\) twice bounds the sum of its squares over eigenvalues by a finite trace.
Thus the eigenvalue assertion is a restriction of the pencil assertion to the allowed evaluations.

### An effective radius from determinant class

Use the hypotheses of part 3.
For an integral square matrix \(W\) put \(b_W(u)=\operatorname{Tr}\mathbf1_{(0,u]}(|W|)\).
By [C482, (3)](Yin_C_A0482_v1.md#statement) or [C491, part 2](Yin_C_A0491_v1.md#statement) there is one positive integer \(C\) such that
\[
  L(W):=\int_0^1 b_W(u)\,\frac{du}{u}\le C H(q),\qquad
  H(q)=q\big(1+\max(1,\lceil\log_2 q\rceil)\big)^6,\qquad
  q=2k+3s,                                                          \tag{6}
\]
whenever the size is \(k\) and a circuit with \(s\) gates computes \(W\).
Each gate adds at most two signed left translates of inputs or earlier values, and outputs select inputs or gate values.
The two bounds just cited are each at most a constant times \(H(q)\), by their explicit formulas.
The integral is the negative part of the logarithm on the positive singular spectrum, by integration of nonnegative functions.

Take \(W\) to be an integral word matrix with total formal absolute coefficient sum \(p\), padded to square.
A circuit with at most \(p+k\) gates suffices by adding signed terms separately in each row, allowing one gate for a zero row.
Use \(q=2k+3(p+k)\), \(D_0=1+p^2\) and \(v=2^{-\lceil4CH(q)/\varepsilon\rceil}\).
Then \(b_W(v)\le CH(q)/|\log v|\le\varepsilon/2\).
Choose an integer \(j\ge1\) by searching until \(k(1-v^2/D_0)^j\le\varepsilon/2\).
It follows by splitting the spectral integral at \(v\) that
\[
         0\le \operatorname{Tr}\big((I-W^*W/D_0)^j\big)-\nu(W)\le\varepsilon .
\]
The moment is a rational number determined by the tests up to twice \(j\) times the maximum word length, with length zero allowed for a constant matrix.
Hence this radius works for the integral base case of (1).
The calculation also computes integral nullities from the word problem uniformly in the matrix.
For arbitrary complex coefficients (1) compares the values at two markings.
It does not compute a rank from successively finer numerical approximations to the coefficients.

### A system of equations for a polynomial of an affiliated operator

We now bound the complexity of parameters in (2) for an integral pencil.
Take \(b=\lceil4/\delta\rceil\) with \(\delta>0\) rational, and fix \(J\) and \(\alpha\) giving a drop at least \(\delta\).
In (4) take \(\ell=\lfloor b\rho_J\rfloor+2\).
Then \(\eta_J(\alpha)\ge b\delta-2\ge2\).
By (3), among \(3,6,\ldots,3(4bk+2)\) we may choose \(a\) with \(\eta_J(a)=0\) and \(|a-\alpha|\ge1\), since at most one candidate is too close to \(\alpha\).
Write
\[
         T=-B_J(a)^{-1}B_{1,J},\qquad
         \lambda=(\alpha-a)^{-1},\qquad E=\ker(T-\lambda).
\]
We have \(0<|\lambda|\le1\) and \(\dim E\ge1\).

Let \(P(z)=\sum_{j=0}^n P_j z^j\) be an integer polynomial of degree at most \(n\ge1\) with \(P(\lambda)\ne0\).
Put \(S=P(T)\) and \(N=2h\).
For \(0\le i\le N\) use \(h\)-component variables \(x_{i,0},\ldots,x_{i,n}\).
Treating all these variables as inputs, let the square integral matrix \(W_P\) have the following outputs.
\[
 \begin{array}{ll}
 B_J(a)x_{i,j+1}+B_{1,J}x_{i,j}
                           &(0\le i\le N,\ 0\le j<n),\\
 x_{i+1,0}-\sum_{j=0}^nP_jx_{i,j}
                           &(0\le i<N),\\
 \sum_{j=0}^nP_j x_{N,j}.&
 \end{array}                                                        \tag{7}
\]
If all but the last block vanish, the affiliated solution module is the graph over \(x=x_{0,0}\) with \(x_{i,j}=T^j S^i x\).
The last block is \(S^{N+1}x\), so \(\nu(W_P)=\nu(S^{N+1})\).

On the submodule of this graph with \(y=x_{N,0}=S^N x\in E\), the last block equals \(P(\lambda)y\).
This submodule has dimension \(\nu(S^N)+\dim E\), since \(S\) acts on \(E\) by the nonzero scalar \(P(\lambda)\) and \(S^N\) thus maps the indicated preimage onto \(E\).
For the norm estimate let \(\pi\) be the projection onto the graph submodule just specified.
It exists in the bounded matrix algebra by the kernel and image formulas for affiliated modules, applied also to \(S^N\) followed by projection off \(E\).
The equality for \(W_P\pi\) is an equality of bounded operators, with the last block given by \(P(\lambda)\) times the \(x_{N,0}\) coordinate of \(\pi\).
Consequently on the Hilbert space range of \(\pi\) the norm of \(W_P\) is at most \(|P(\lambda)|\).
Intersecting with the spectral space of \(|W_P|\) strictly above this threshold gives zero intersection.
The singular projection up to the threshold, including zero, therefore has dimension at least \(\operatorname{Tr}\pi\).

The increments \(\nu(S^j)-\nu(S^{j-1})\) decrease, since they are dimensions of the nested images \(S^{j-1}\ker S^j\).
Their sum through any finite index is at most \(h\), so the increment at \(N+1\) is at most \(h/(N+1)\le1/2\).
Subtracting the full kernel of (7) gives
\[
                         b_{W_P}(|P(\lambda)|)\ge1/2.               \tag{8}
\]
This handles every other root of \(P\), including those with long generalized eigenvector chains for \(T\).
In particular no estimate on angles between eigenspaces is needed.

### Counting the gates

Put \(m\ge6\), \(D=2^m\) and \(n=D-1\).
Assume \(|P_j|\le2^n\).
Write \(p\) for the total formal absolute coefficient sum of \(A_0,A_1\) and put
\[
  r=2bk+2,\qquad a_*=3(4bk+2),\qquad
  M=b(a_*+1)p+2r^2 .
\]
We have \(h\le r\) and \(\|B_J(a)\|_{\ell^1}+\|B_{1,J}\|_{\ell^1}\le M\).
Indeed the original terms occur in \(b\) copies and each set of \(\ell\) appended rows or columns has at most \(\ell h\) signed terms in total.
Use the coefficient norm summed over the entire matrix.

Consider \(D\) copies of (7) in direct sum.
An upper bound for the size and one for the gate count are respectively
\[
 \begin{split}
 K_m &=r(2r+1)D^2,\\
 s_m &=(2r+1)\big[D^2(M+4r)+r(2m+30)7^m\big],\\
 q_m &=2K_m+3s_m .                                                  \tag{9}
 \end{split}
\]
For the size, each of the \(N+1\) stages uses \(hD\) variables in each copy.
For the first line of (7), every pair of consecutive variables costs at most \(M+h\) gates per copy by signed addition, including zero rows.
These equations account for the entire cost of the inverse in \(T\).

For each stage and each scalar coordinate, put the \(D\) inputs in each of the \(D\) copies in columns of a \(D\)-by-\(D\) array.
Write the coefficients \(P_j\) in signed binary, forming the fixed matrix \(F\) with \(\sum_{l=0}^{D-1}2^l F_{lj}=P_j\), \(F_{lj}\in\{-1,0,1\}\).
Multiply the input array on the left by \(F\) using [the seven-product formulas of C488](Yin_C_A0488_v1.md#computing-many-copies-of-one-integer-linear-form), following Strassen.
The constants on the left are known integers, doubling in absolute bound at most once per recursion level.
At each of the \(7^m\) leaves the multiplier has absolute value at most \(D\), costing at most \(2m+2\) gates by doubling and signed addition.
At an internal node of side \(d\) at most \(20(d/2)^2\) gates suffice for the right input combinations and output sums by the displayed formulas in C488.
The total internal cost is bounded by
\[
           5D^2\sum_{l=0}^{m-1}(7/4)^l < 7\cdot7^m .
\]
Recover the weighted sum in each column by at most \(2D\) doublings and additions.
The remaining subtractions in (7) cost at most one more gate per column.
This proves (9) after summing over at most \(r\) coordinates and \(2r+1\) stages.

### Degree and height

Use the first \(m\ge6\) for which
\[
                  D\lfloor n^2/4\rfloor>4 C H(q_m).                 \tag{10}
\]
Such an \(m\) exists effectively given \(C,k,p,\delta\).
Indeed the left side grows as \(8^m\), whereas the right side is at most a polynomial in \(m\) times \(7^m\) for these fixed data.
In fact \(D\) is polynomially bounded in \(C,k,p,1+1/\delta\).
To see this take \(X=2+C+k+p+b\).
By (9) one has \(q_m\le c X^u(m+1)7^m\) for absolute \(c,u\).
Thus the right side of (10) is at most \(c'X^{u'}(m+1)^7 7^m\) for absolute \(c',u'\), using \(\log X\le X\).
Since \((m+1)^7(7/8)^{m/2}\) is bounded, (10) holds by \(m=O(1+\log X)\).

Evaluate at \(\lambda\) all polynomials of degree at most \(n\) with coefficients in \(\{0,\ldots,2^n\}\).
Their values lie in a square of side \(2(n+1)2^n\) since \(|\lambda|\le1\).
If all values are distinct, partition each side into \(2^{\lfloor n^2/3\rfloor}\) equal intervals.
There are more inputs than boxes.
The difference of two polynomials in one box gives an integer polynomial \(P\) of height at most \(2^n\) with
\[
                0<|P(\lambda)|\le 2^{-\lfloor n^2/4\rfloor}.
\]
Indeed the box diameter is at most \(2^{2n+3-n^2/3}\), and \(2n+3\le n^2/12\) for \(n\ge63\).
By (8) the direct sum of \(D\) copies then has
\[
      D L(W_P)\ge \tfrac12 D\lfloor n^2/4\rfloor\log 2>C H(q_m),
\]
using \(\log 2>1/2\).
This contradicts (6) and (9).

Thus two different polynomials have the same value.
Their nonzero difference \(P\) annihilates \(\lambda\).
The promised list consists of
\[
          Q(z)=(z-a)^n P((z-a)^{-1}),\qquad
          a\in\{3,6,\ldots,a_*\},\quad
          0\ne P\in\mathbb Z[z],\quad
          \deg P\le n,\quad \max_j |P_j|\le 2^n .                  \tag{11}
\]
Each \(Q\) is nonzero, and one of them annihilates \(\alpha\).
The degree and coefficient bounds are
\[
               \deg Q\le n,\qquad \|Q\|_1\le(n+1)2^n(1+a_*)^n .     \tag{12}
\]
For the primitive minimal polynomial of \(\alpha\) the same degree bound holds and the maximum coefficient is at most \(2^n\) times the right side in (12).
Indeed the minimal polynomial divides \(Q\) in \(\mathbb Z[z]\), and the [Mahler measure bounds used in C488](Yin_C_A0488_v1.md#small-irreducible-polynomials) give \(M_{\rm Mahler}(Q)\le\|Q\|_1\), multiplicativity, measure at least one for each nonzero integral factor and coefficient sum at most \(2^n\) times the measure for factors of degree at most \(n\).
This proves the stated logarithmic height bound.

For algebraic constants, first linearize to a pencil as in part 2.
Use multiplication matrices on a rational basis of the coefficient field and clear denominators.
At each parameter this gives, after scalar change of basis, the direct sum over the embeddings of the field into \(\mathbb C\), leaving the parameter unchanged.
Each summand attains its minimum nullity outside a countable set by (3), so the minimum of the sum is the sum of the minima.
A drop of at least \(\delta\) in the original summand gives at least that drop for the integral pencil.
For a rational expression, this reasoning concerns only its linearized pencil and requires no invertibility of a conjugate auxiliary block.
This proves the covering assertion in part 3.

If any necessary conclusion of part 3 fails, individual determinant class fails under the indicated class hypotheses.
The [injective Gram reduction of C461](Yin_C_A0461_v1.md#any-jump-and-an-injective-matrix-of-determinant-zero) then gives the claimed witness, restricted to its finitely generated support subgroup.

### What the computation does not decide

The non-enumerable sofic radical of [C495](Yin_C_A0495_v1.md#statement) does not give a contradiction to the integral moment bound above.
In fact no computably listed tests of the following kind can separate halting from nonhalting.
Suppose one algorithm takes a machine as input and lists systems of finite word tests and weak inequalities on integral nullities on finite powers of a marking, with rational thresholds.
The individual constraints within each system may themselves be computably enumerated.
Require every system to have a sofic realization in the halting case and some system to have no group realization in the nonhalting case.

To see the obstruction, restrict the realizing markings to the effectively closed family in [C495](Yin_C_A0495_v1.md#the-determinant-family-and-the-regular-trace) satisfying the determinant bound one on every finite power.
It contains all sofic markings.
On this family \(L(W)\le k\log\max(1,p)\le k(p+1)\) on each power, since the nonnegative logarithmic determinant bounds the negative logarithmic part by the positive part.
This gives the integral moment calculation above with \(k(p+1)\) in place of \(CH(q)\), without any determinant hypothesis on other groups.
Each moment on a power uses finitely many word tests on the original marking, by coordinatewise equality.
Violations of either weak inequality are therefore recognizable by finite patterns on this family, by increasing the precision until the error interval misses the prescribed half-line.
Its intersection with any such system is uniformly effectively closed.
Emptiness is recognizable by [finite inconsistency](Yin_C_A0495_v1.md#effectively-closed-families).
Dovetailing these searches would recognize nonhalting, which is impossible.
This argument concerns the specified systems on the markings and their powers.
It gives no decision of soficity and no lower bound for arbitrary groups.

## Current assessment

[Selected decision](#decision-reviewed-uniform-complex-radii)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-13T21:42 |
| status | open |
| reason | The uniform comparison, arithmetic bounds and scope of the computability obstruction await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniformity over all complex coefficients, finiteness of the large drops and conditional effective degree, height and divergence consequences, and limits of the halting test. |
| argument | [Argument](#argument) | Whole argument including the common choice of the two pencils, the tensor difference, the polynomial system, the circuit count and the limitation of the halting test. |
| dependency | [C447](Yin_C_A0447_v1.md#word-tests-and-traces) | Compactness by normal subgroup axioms and, when imposed, torsion-free implications. |
| dependency | [C488](Yin_C_A0488_v1.md#decision-reviewed-one-parameter) | Interpolation in (2) there, polynomial linearization, seven-product recursion with fixed integer multipliers and the elementary Mahler measure bounds. |
| dependency | [C497](Yin_C_A0497_v1.md#cutting-out-a-finite-exceptional-set) | Square completion of the free rows, preserving polynomial dependence on the other variables. |
| dependency | [C248 v2](Yin_C_A0248_v2.md#removing-one-dimension-and-passing-to-a-scalar) | Nullity after adjoining one free row for every bounded matrix over the previous group. |
| dependency | [C453](Yin_C_A0453_v1.md#decision-reviewed-tensor-differences) | Affiliated modules and trace dimensions, tensor differences with unnormalized traces and countability of eigenvalues. |
| dependency | [C347 v3](Yin_C_A0347_v3.md#an-actual-linear-system-and-its-spectral-comparison) | Actual systems with invertible auxiliary blocks for rational expressions, independent of the sofic estimates there. |
| dependency | [C482](Yin_C_A0482_v1.md#decision-reviewed-fixed-template) | Circuit bound under determinant class on all groups. |
| dependency | [C491](Yin_C_A0491_v1.md#decision-reviewed-torsion-free-circuit) | Equivalence of the half projection and failure of universal complex integrality, and the torsion-free circuit bound under the stated assumptions. |
| dependency | [C461](Yin_C_A0461_v1.md#decision-reviewed-uniform-nullities) | Conversion from a divergence to an injective Gram matrix for either class. |
| dependency | [C495](Yin_C_A0495_v1.md#decision-reviewed-determinant-separation) | Effective closedness of the determinant family on finite powers, inclusion of the sofic groups and recognizability of inconsistency for the final comparison. |

### Decision reviewed-uniform-complex-radii

| Field | Value |
| --- | --- |
| date | 2026-12-13T22:16 |
| status | proved |
| reason | The three tensor differences detect a discrepancy at the same complex specialization. The integer circuits bound the degree and height of a large exceptional parameter under the stated determinant and projection hypotheses. The last comparison uses only the effectively closed family on the powers. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniformity over all complex coefficients, finiteness of the large drops and conditional effective degree, height and divergence consequences, and limits of the halting test. |
| argument | [Argument](#argument) | Whole argument including the common choice of the two pencils, the tensor difference, the polynomial system, the circuit count and the limitation of the halting test. |
| dependency | [C447](Yin_C_A0447_v1.md#word-tests-and-traces) | Compactness by normal subgroup axioms and, when imposed, torsion-free implications. |
| dependency | [C488](Yin_C_A0488_v1.md#decision-reviewed-one-parameter) | Interpolation in (2) there, polynomial linearization, seven-product recursion with fixed integer multipliers and the elementary Mahler measure bounds. |
| dependency | [C497](Yin_C_A0497_v1.md#cutting-out-a-finite-exceptional-set) | Square completion of the free rows, preserving polynomial dependence on the other variables. |
| dependency | [C248 v2](Yin_C_A0248_v2.md#removing-one-dimension-and-passing-to-a-scalar) | Nullity after adjoining one free row for every bounded matrix over the previous group. |
| dependency | [C453](Yin_C_A0453_v1.md#decision-reviewed-tensor-differences) | Affiliated modules and trace dimensions, tensor differences with unnormalized traces and countability of eigenvalues. |
| dependency | [C347 v3](Yin_C_A0347_v3.md#an-actual-linear-system-and-its-spectral-comparison) | Actual systems with invertible auxiliary blocks for rational expressions, independent of the sofic estimates there. |
| dependency | [C482](Yin_C_A0482_v1.md#decision-reviewed-fixed-template) | Circuit bound under determinant class on all groups. |
| dependency | [C491](Yin_C_A0491_v1.md#decision-reviewed-torsion-free-circuit) | Equivalence of the half projection and failure of universal complex integrality, and the torsion-free circuit bound under the stated assumptions. |
| dependency | [C461](Yin_C_A0461_v1.md#decision-reviewed-uniform-nullities) | Conversion from a divergence to an injective Gram matrix for either class. |
| dependency | [C495](Yin_C_A0495_v1.md#decision-reviewed-determinant-separation) | Effective closedness of the determinant family on finite powers, inclusion of the sofic groups and recognizability of inconsistency for the final comparison. |
| review | [Independent finding R441](../audits/reviews/Yin_R_A0441_v1.md#finding) | All four parts, the quantitative bounds and the separate restrictions on the torsion-free case and the halting test. |
