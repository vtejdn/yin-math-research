---
author: Yin
---

# Rank losses in polynomial interpolation, cyclic evaluation and simultaneous prime circuits

A delegated researcher for Yin developed these estimates on 14 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [S25](../strategies/Yin_S_A0025.md#route).
A short linear circuit might use a cyclic shift to perform many steps, or combine several prime calculations in a single group translation.
This project deduction bounds the dimension available for such calculations.
The cyclic estimate applies even when one wants to retain only a fixed positive proportion of the small singular values in [C485](Yin_C_A0485_v1.md#statement).
For that construction a second estimate applies directly to the gate labels when the individual prime factors can be erased.

## Statement

Use matrices over a finite von Neumann algebra with a faithful normal tracial state, summed on matrix diagonals.
Use left convolution and the group trace for a group algebra.
Write \(\operatorname{rk}X\) for the trace of the projection onto the closure of the range.
For an input of size \(k\) use the decreasing singular values and their initial logarithmic integral as in [C524](Yin_C_A0524_v1.md#statement),
\[
 \mu_t(X)=\inf\{u\ge0:\operatorname{Tr}\mathbf1_{(u,\infty)}(|X|)\le t\},
 \qquad J_X(a)=\int_0^a\log\mu_t(X)\,dt\quad(0\le a\le k).
\]
We set \(J_X(0)=0\) and \(\log 0=-\infty\).
At \(a=\operatorname{rk}X\) this gives the [omitted-zero logarithm](../tasks/Yin_T_A0006_v2.md#contract).

### Multiple orders at distinct points

For a rectangular operator polynomial \(F(z)=\sum_{j=0}^w A_j z^j\) in one scalar variable put
\[
             b=\operatorname{rk}(A_{i+j+1})_{0\le i,j<w},
                  \qquad A_j=0\quad(j>w).
\]
Use \(b=0\) if \(w=0\).
One can also take
\[
           F(z)=D+zB(I-zJ)^{-1}C,\qquad
           b=\operatorname{rk}\binom{B}{-J}\le l,                  \tag{1}
\]
where \(J\) is square of size \(l\) and the domain consists of the \(z\) for which \(I-zJ\) is boundedly invertible.
In each case let \(r\) be the supremum of the ranks of \(F(z)\) on its domain.

For \(d\ge1\) let \(T_d(F,\lambda)\) be multiplication by \(F(\lambda+x)\) modulo \(x^d\), written on the first \(d\) coefficients in increasing order.
Its block \((i,j)\) is zero for \(i<j\) and \(F^{(i-j)}(\lambda)/(i-j)!\) otherwise, for \(0\le i,j<d\).
At distinct domain points \(\lambda_i\) and arbitrary positive lengths \(d_i\),
\[
       0\le d_i r-\operatorname{rk} T_{d_i}(F,\lambda_i),\qquad
       \sum_i\big(d_i r-\operatorname{rk} T_{d_i}(F,\lambda_i)\big)
                                      \le b .                      \tag{2}
\]
In particular a pencil has bound \(\operatorname{rk} A_1\).
If \(F\) vanishes through degree \(d-1\) at zero, then \(d\operatorname{rk}F(z)\le b\) at every domain point.
More generally, if \(F\) has full column rank somewhere and \(F(\lambda_i+x)V_i(x)=0\bmod x^{d_i}\) for operator polynomials \(V_i\), then
\[
                        \sum_i d_i\operatorname{rk} V_i(0)\le b .
\]
Thus the input columns themselves can change with the parameter.

### Cyclic evaluation and initial logarithms

For \(m\ge1\) suppose all \(m\)-th roots of unity belong to the domain.
Let \(S\) be the forward cyclic shift on \(m\) coordinates, numbered from zero.
Use \(S\) in place of the scalar \(z\) on a separate matrix factor and put
\[
   U=F(S),\qquad T=T_m(F,0),\qquad
   \delta=m^{-1}\operatorname{rk}(U-T).
\]
For a polynomial assume \(m>w\).
Then \(m\delta=b\) in the polynomial case and \(m\delta\le b\) in (1).
The singular distribution of \(U\), divided by \(m\), is the average of those of \(F(\omega)\) over \(\omega^m=1\).
With \(M\ge\max(1,\|T\|,\|U\|)\), for \(\delta\le a\le k\),
\[
 \frac1m J_U(m(a-\delta))
      \ \ge\ J_{F(0)}(a)-\frac1m J_T(m\delta)
      \ \ge\ J_{F(0)}(a)-\delta\log M .                             \tag{3}
\]
Use the first difference when \(J_{F(0)}(a)>-\infty\), and the last bound alone otherwise.
For \(0<u<M\) put \(h(u)=m^{-1}\operatorname{Tr}\mathbf1_{[0,u]}(|U|)\).
For every \(0\le a\le k\),
\[
 \big(h(u)-k+a-\delta\big)_+\log(M/u)
                        \le a\log M-J_{F(0)}(a).                    \tag{4}
\]
A version retaining the whole distribution down to \(u\) is
\[
 \frac1m\operatorname{Tr}\log\frac{M}{\max(u,|U|)}
    \le\operatorname{Tr}\log\frac{M}{\max(u,|F(0)|)}
                                        +\delta\log(M/u).          \tag{5}
\]
These estimates allow singular constant coefficients and arbitrary dependencies among the operators.

### Erasing a prime factor

Take the actual matrix \(B_N\) over \(G=\prod_{p\in\mathcal S}N_{0,p}\), the size \(t\), and the prime set \(\mathcal S\) of [C485, (1)](Yin_C_A0485_v1.md#statement).
In an overgroup \(K\) of \(G\) assume that for each selected prime \(p\) there is a group endomorphism \(\rho_p\) of \(K\) that on \(G\) erases the \(p\)-coordinate and keeps the others.
In particular one can take \(K=G\).

Consider a [C482 circuit](Yin_C_A0482_v1.md#statement) for \(B_N\) with \(s\) gates.
At each gate \(v\) count once every prime for which at least one of its incoming group labels changes under \(\rho_p\), and denote the count by \(c_v\).
Then
\[
                \sum_v c_v\ge t\sum_{p\in\mathcal S}(1-2/p^4)
                          \ge (1-2/N^2)\frac{tN}{2\log N}.           \tag{6}
\]
The estimate is valid with arbitrary cancellation.
In a variant allowing signed translations at the final outputs, include those as additional unary gates for (6).
In particular, even if those translations are free in the size convention, a bound \(O(\log N)\) on the mean count over the gates **including** the output translations precludes an unbounded ratio \(L(B_N)/H(2t+3s)\) from [C482](Yin_C_A0482_v1.md#statement).
Here \(L\) integrates the negative part of the logarithm on the positive singular values.

## Argument

### Polynomial multiplication

This extends the [interpolation in C488, (2)](Yin_C_A0488_v1.md#pencils-and-the-total-size-of-their-rank-drops) to multiple orders at once, using the [chains in C458, (4)](Yin_C_A0458_v1.md#reading-a-whole-chain-in-a-single-copy) for the pencil case.
Rank is lower semicontinuous in norm.
Indeed for a bounded operator \(X\) it is the supremum over \(\epsilon>0\) of the continuous functions
\(\operatorname{Tr}(X^*X(\epsilon I+X^*X)^{-1})\).

For a polynomial, \(T_d(F,\lambda)\) is a norm limit of matrices obtained from direct sums of \(d\) values of \(F\) by invertible scalar changes of coordinates on the input and output.
In fact substitute the lower shift with \(\lambda\) on the diagonal, obtaining exactly this block matrix by the polynomial expansion.
Perturb its scalar diagonal to \(d\) distinct nearby values.
The perturbed scalar matrix has an eigenbasis, and changing to it on input and output gives the direct sum.
Thus \(\operatorname{rk} T_d(F,\lambda)\le dr\).

Fix a finite list in (2) and put \(n=\sum_i d_i\).
The multiplication map on input polynomials of degree less than \(n\), keeping the full output through degree \(n+w-1\), has rank at least \(nr\).
Indeed evaluate at \(n\) distinct points of rank greater than \(r-\eta\), available for each \(\eta>0\) by lower semicontinuity.
Evaluation is an isomorphism on the input coefficients by scalar polynomial interpolation, and the evaluated outputs give rank at least \(n(r-\eta)\).

Reconstruct the output from its indicated Taylor coefficients at all the \(\lambda_i\) and the \(w\) coefficients of degrees \(n,\ldots,n+w-1\).
This is an invertible scalar change of coordinates, since the kernel would have degree below \(n\) and be divisible by \(\prod_i(z-\lambda_i)^{d_i}\).
The Taylor data have rank at most \(\sum_i\operatorname{rk} T_{d_i}(F,\lambda_i)\).
The remaining coefficients are obtained by applying the displayed matrix defining \(b\) to the input coefficients in descending order starting at degree \(n-1\), appending zeros or truncating to length \(w\).
Indeed the coefficient of degree \(n+i\) receives \(A_{i+j+1}\) times the coefficient of degree \(n-1-j\).
The total rank is therefore at most the sum of those ranks plus \(b\).
This proves (2), including arbitrary lists by finite subsums.

For (1) apply the polynomial result to
\[
            \mathcal A(z)=
                \begin{pmatrix}D&zB\\ -C&I-zJ\end{pmatrix}.
\]
Its linear coefficient has rank \(b\).
Its supremal rank is \(l+r\).
Indeed on the domain the Schur complement gives \(\operatorname{rk}\mathcal A(z)=l+\operatorname{rk} F(z)\).
The pencil has its supremal rank off a countable set by (2) with lengths one, and the domain includes a neighborhood of zero.
At a domain point \(\lambda\), reduction modulo \(x^d\) preserves the Schur calculation since the last block has an inverse modulo \(x^d\), obtained by truncating the analytic inverse.
Equivalently its lower triangular coefficient matrix has an invertible diagonal.
Thus the two ranks at order \(d\) also differ by \(dl\), proving (2).
For the assertion with \(V_i\), the image of \(T_{d_i}(V_i,0)\) is in the corresponding kernel.
Its rank is at least \(d_i\operatorname{rk} V_i(0)\), since a lower triangular matrix has rank at least the sum of its diagonal ranks.
To see this, project the closed range to the first row space, which gives dense image in the closed range of the first diagonal block.
The kernel of that projection within the closed range contains the closed range from all subsequent columns.
Polar decomposition and induction give the inequality.

For example, the [power construction of C465](Yin_C_A0465_v1.md#a-rank-one-matrix-congruent-to-the-identity) uses an eigenvalue \(1/3\).
A system (1) satisfying \(P F(z)P=z^d P\) as a formal identity for a common input and output projection \(P\) of trace \(\beta\) requires \(l\ge d\beta\), by restricting to this projection on both sides and using (2) at zero.
This holds for an arbitrary ambient algebra and cancellations in the expansion, including finite group actions.
A chain of \(d\) scalar coordinates with \(C=e_1\), \(J e_i=e_{i+1}\) for \(i<d\), \(J e_d=0\), \(B=e_d^*\) and \(D=0\) attains equality at \(\beta=1\).
The restriction concerns formal vanishing.
A representation required to agree only at \(1/3\) has no such prescribed coefficients.

### The cyclic shift and the lower triangular matrix

Diagonalizing \(S\) gives the asserted average, using the \(m\) orthogonal columns of powers of the \(m\)-th roots of unity.
For \(m>w\), the difference between the cyclic and lower triangular matrices for the polynomial has block \(A_{m+i-j}\) when \(i<j\) and zero otherwise.
Reversing the columns makes this the matrix defining \(b\), padded with zeros, proving the rank identity.

For (1) write the state equations at sites \(0\le i<m\) as
\[
           y_i=D x_i+B v_i,\qquad v_{i+1}=C x_i+Jv_i .
\]
With \(v_0=0\) the output is \(T x\), by the Taylor coefficients at zero.
With \(v_m=v_0\) it is \(U x\), by the forward shift.
The required initial state is
\[
             v_0=(I-J^m)^{-1}\sum_{j=0}^{m-1}J^{m-1-j}C x_j ,
\]
where \(I-J^m=\prod_{\omega^m=1}(I-\omega J)\) is invertible by hypothesis.
The difference of the outputs is the column \((BJ^i v_0)_{0\le i<m}\).
It factors through \((Bv_0,-Jv_0)\), giving \(m\delta\le b\).

We first show \(J_T(ma)\ge m J_{F(0)}(a)\).
For \(0<c<a\le\operatorname{rk} F(0)\) select the top \(c\) units of singular value mass on the input of \(F(0)\) as in [C524, the triangular restriction](Yin_C_A0524_v1.md#a-triangular-restriction).
One may tensor with \(L^\infty([0,1])\) with Lebesgue measure to cut an atom, without changing singular distributions.
On this projection \(P\) the absolute value is bounded below by a positive constant, since \(c\) is strictly below the rank.
Use \(P\) on each input block of \(T\) and the adjoint of the restricted polar isometry on each output block.
The resulting square lower triangular matrix on the corner has boundedly invertible diagonal \(P|F(0)|P\).
Its logarithm with summed inherited trace is \(mJ_{F(0)}(c)\) by the [bounded triangular formula, HS07 Proposition 2.24](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization), reversing block order and undoing normalization by the trace \(mc\).
Its singular values up to mass \(mc\) are bounded above by those of \(T\), since the restrictions are contractions and the input is included isometrically.
Indeed the space strictly above any threshold maps injectively by projection onto the corresponding spectral space of \(|T|\), by comparison of norms.
Taking \(c\uparrow a\) in the initial integrals, by monotone convergence after subtracting the integrands from \(\log M\), proves the inequality.
At \(a=0\) or \(a>\operatorname{rk} F(0)\) it holds directly.

For each threshold \(v\ge0\), intersect the space of \(|T|\) strictly above \(v\) with \(\ker(U-T)\).
This loses at most \(m\delta\) in dimension.
The resulting subspace projects injectively onto the space of \(|U|\) strictly above \(v\), by the same norm comparison.
Thus \(\mu_t(U)\ge\mu_{t+m\delta}(T)\) for \(0<t<m(k-\delta)\).
Integrating gives (3).
In that integral the mass at or below \(u\) is at least \(m(h(u)-k+a-\delta)_+\).
Bounding its logarithms from above by \(\log u\) and all others by \(\log M\) gives (4), which also holds for \(a<\delta\) since \(h(u)\le k\).

To obtain (5), take \(a=\operatorname{Tr}\mathbf1_{(u,\infty)}(|F(0)|)\).
Bound the integral of the capped logarithmic loss on the first \(m(a-\delta)\) units by \(m(a\log M-J_{F(0)}(a))\) using (3), when \(a>\delta\).
On all remaining units the integrand is at most \(\log(M/u)\).
If \(a\le\delta\), use this last bound everywhere.
The right side of (5) follows in both cases.
In particular the coefficient of \(\delta\) in the bound for the kernel, obtained by dividing (5) by \(\log(M/u)\) and taking \(u\downarrow0\), cannot be decreased in general.
Indeed the divided integrands converge boundedly to the indicators of zero.
For \(F(z)=1-gz\) with \(g\) generating a cyclic group of order \(m>1\), every root evaluation has kernel trace \(1/m=\delta\), while \(F(0)=1\).
Each eigenvalue of the cyclic shift occurs once in its regular representation of dimension \(m\).

### Twisting a sparse system

Suppose \(F(1)\) is a square system of size \(k\) over a group ring, with each row and column of absolute coefficient sum at most three.
Choose any homomorphism \(\chi\) from the group to \(\mathbb Z/m\mathbb Z\), and row and column residues \(\gamma_i,\eta_j\).
In entry \(i,j\) give the term at \(g\) the exponent
\[
              e(i,j,g)=[\chi(g)+\gamma_i+\eta_j]_m ,
\]
using representatives from zero to \(m-1\).
Multiplying each term by \(z^{e(i,j,g)}\) defines a polynomial as above.
At an \(m\)-th root of unity \(\omega\), conjugating by \(\delta_x\mapsto\omega^{\chi(x)}\delta_x\) implements the character twist and preserves the group trace.
The other phases give diagonal scalar unitaries on the two sides.
All singular laws therefore agree with that of \(F(1)\).

Both \(T,U\) have norm at most three, so take \(M=3\).
Indeed each term acts by a shift or a cut shift and a group translation with its scalar weight.
On the list of norms of the input blocks each output norm is bounded by the corresponding row of absolute sums applied to this list.
Cauchy–Schwarz and the column bound give the assertion.
The same reasoning applies to any assigned exponents when these bounds hold before collecting terms.
Also
\[
              m\delta=b\le \sum_{i,j,g}e(i,j,g),                    \tag{7}
\]
summing once per occupied term, since its shift wraps across the cut in exactly that many coordinates and its contribution to \(U-T\) has this rank.
More generally (3)–(5) require only the averaged law at the roots.
For instance, to use \(h(u)\) as an upper bound on the mass for another size-\(k\) matrix up to an additive error \(\theta\), it suffices that each root evaluation differs from a matrix with that law by a perturbation with mean rank at most \(\theta\).
This follows by intersecting the small spectral space with the kernel of the difference at each root.

Apply this to a [C482 circuit and its reduction to three terms](Yin_C_A0482_v1.md#reduction-to-three-terms-in-each-row-and-column) for an integral matrix of size \(t\), with \(s\) gates.
Take \(F(1)\) to be the sparse system of size \(k\le2t+3s\).
The graph comparison in [C482, (4)](Yin_C_A0482_v1.md#positive-singular-values-under-elimination) shows that the mass of its positive singular values up to \(u\) is at least that of the circuit output matrix.
Assume this latter mass is at least \(\alpha t\) for \(u=e^{-cN}\) with \(\alpha,c>0\) fixed.
If the zero-degree matrix \(F(0)\) is injective with \(J_{F(0)}(k)\ge-Ck\) for a fixed \(C\ge0\), then (4) gives
\[
             \frac b m\ge
             \alpha t-\frac{k(\log 3+C)}{\log 3+cN}.               \tag{8}
\]
For example a triangular zero-degree system with signed group elements on its diagonal has \(C=0\), by the triangular formula.
For a deficient zero-degree matrix one may use any \(a\le k\) in (4), losing another \(k-a\) in the mass estimate.
One can also insert the [initial estimate of C524, (1)](Yin_C_A0524_v1.md#the-part-of-the-spectrum-covered-by-the-estimate) at an available \(a\).

In [C485](Yin_C_A0485_v1.md#integrality-and-spectral-bounds) one can take any fixed \(0<\alpha<1\) for sufficiently large \(N\) and \(c=1/2\).
The same test applies to any integral replacement retaining just the specified positive mass, with no agreement of its spectral subspaces required.
Along a sequence with \(s=o(tN)\), (8) requires \(b\ge(\alpha-o(1))mt\).
In particular bounded exponents and \(k=o(mt)\) are impossible under the stated zero-degree hypothesis, by (7).
For the original \(B_N\), any sequence with \(L(B_N)/H(2t+3s)\to\infty\) has \(s=o(tN)\), since \(L(B_N)=O(tN)\) by [C485](Yin_C_A0485_v1.md#cost-relative-to-the-logarithm) and \(H(n)\ge n\).
The existence of a character and residues giving a useful zero-degree matrix and small \(b\) is an additional condition.

The [conditional lamp estimate of C508, (3)](Yin_C_A0508_v1.md#statement) also has a loss inversely proportional to the order of the roots of unity.
It compares a regularized logarithm to the independent Haar law using the exponents of the individual lamps.
The [interval estimate of C509, (1)–(3)](Yin_C_A0509_v1.md#statement) compares ranks and logarithms in an infinite cyclic extension using the last row on the preceding kernel.
Here the finite cyclic comparison uses the actual rank of the difference across one cut and gives an initial logarithmic integral relative to the constant coefficient.
It also covers (1) and needs neither a lamp field nor an infinite cyclic extension.
The exceptional part of mass \(\delta\) in (3) can still contribute arbitrarily negative logarithms.

### Counting the gates changed by each prime

We first compare two evaluations of the same circuit in a common group, changing the incoming labels at a set of \(h\) gates.
The rank of the difference of the output matrices is at most \(h\).
Indeed give each changed gate a separate variable equal to the difference of its two values on the same input.
At all other gates, the difference is computed by the original signed operations on earlier differences, with zero difference at the inputs.
The output difference therefore factors through the \(h\) new variables.
This argument includes repeated outputs and all signed cancellations.
If an output can apply a translate, record it as a unary gate, since the incoming label there can also change.

For a selected \(p\) apply \(\rho_p\) to every label of a circuit computing \(B_N\).
The resulting output matrix is the entrywise image \(\rho_p(B_N)\), since the operation extends linearly to a ring homomorphism on finite sums.
The two matrices act in the same regular representation of \(K\).
Using the [summands of C485](Yin_C_A0485_v1.md#statement) and writing \(\varepsilon\) for ordinary augmentation,
\[
              B_N-\rho_p(B_N)
                       =p^{-1}\big(S'_p-\varepsilon(S'_p)\big).
\]
The augmentation is an ordinary integer matrix of size \(t\), reducing modulo \(p\) to the nonzero scalar \((q/p)^{-1}\) times the identity, where \(q=\prod_{p\in\mathcal S}p\).
This follows from \(S_p\equiv I\bmod p\) and the copies, restriction and scaling defining \(S'_p\).
It is invertible over \(\mathbb Q\) by its determinant modulo \(p\).
We have \(\operatorname{rk} S'_p\le 2t/p^4\) by [C485, the rank estimate](Yin_C_A0485_v1.md#integrality-and-spectral-bounds), also in \(K\) by the decomposition into right cosets.
Thus the rank of the difference is at least \(t-2t/p^4\) by subadditivity.
No extension of \(\rho_p\) to a von Neumann algebra is required.
The preceding gate comparison and summation over \(p\) give the first bound of (6).
For the second use \(p>\sqrt N\) and \(|\mathcal S|\log N\ge\log q\ge N/2\) by [C478](Yin_C_A0478_v1.md#one-involution-for-all-primes).

For a mean count at most \(C'\log N\), with \(C'>0\) fixed, (6) gives
\[
                        s+t\ge c'\,tN/(\log N)^2
\]
for a constant \(c'>0\) and all large \(N\), including at most \(t\) additional output translations.
Then \(n=2t+3s\) has \(\log n\ge(\log N)/2\) for large \(N\).
The explicit formula of [C482](Yin_C_A0482_v1.md#statement) gives \(H(n)\ge c'' n(\log n)^2\log\log n\) for large \(n\), since \(D\ge n\), \(2^m\ge8d^2\) and \(M\ge m\) in its notation.
Consequently \(L(B_N)/H(2t+3s)=O(1/\log\log N)\).
When \(K=G\), the count per gate is the cardinality of the union of the prime supports of its labels.
In particular the bound survives arbitrary changes of basis by group translations at internal wires preserving the computed matrix, since one can apply (6) to the resulting circuit.

The [path estimate of C485, (2)](Yin_C_A0485_v1.md#statement) works in arbitrary overgroups and requires many cancelled products for low cost.
The present gate estimate does not depend on the number of cancelled products, but erasure may fail to extend to an overgroup.
Even in the original group a single translation may use every prime factor.
Neither result rules out an efficient circuit in general.

## Current assessment

[Selected decision](#decision-reviewed-jet-and-shift)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-14T00:50 |
| status | open |
| reason | The interpolation argument, cyclic comparison and restrictions on simultaneous prime circuits await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Rank losses with multiplicities, cyclic singular values, the gate bound and their applications. |
| argument | [Argument](#argument) | Whole argument including (1)–(8), both circuit comparisons and the scope of the obstructions. |
| dependency | [HS07, Proposition 2.24](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Bounded triangular logarithm on the compressed corner of the coefficient matrix, with the summed trace recovered from the normalized formula. |
| dependency | [C524](Yin_C_A0524_v1.md#a-triangular-restriction) | Cutting the top singular values in a diffuse extension and comparison of the compressed singular values. |
| dependency | [C524, (1)](Yin_C_A0524_v1.md#the-part-of-the-spectrum-covered-by-the-estimate) | Optional initial lower bound for a singular zero-degree integral matrix. |
| dependency | [C482](Yin_C_A0482_v1.md#decision-reviewed-fixed-template) | Circuit definition, sparse reduction, graph comparison on positive singular values and exact size function. |
| dependency | [C485](Yin_C_A0485_v1.md#integrality-and-spectral-bounds) | Direct product matrix, prime congruences, rank estimates, small eigenvalue and logarithmic loss. |
| dependency | [C478](Yin_C_A0478_v1.md#one-involution-for-all-primes) | Prime product lower bound used in the mass and gate estimates. |
| support | [C488, (2)](Yin_C_A0488_v1.md#pencils-and-the-total-size-of-their-rank-drops) | Interpolation on input and output polynomials at distinct points. |
| support | [C458, (4)](Yin_C_A0458_v1.md#reading-a-whole-chain-in-a-single-copy) | Chain kernels motivating simultaneous interpolation with multiplicities. |
| support | [C465](Yin_C_A0465_v1.md#a-rank-one-matrix-congruent-to-the-identity) | Powers on the eigenspace at one third motivating the formal delay test. |
| support | [C508, (3)](Yin_C_A0508_v1.md#statement) | Comparison with roots of unity for conditional lamp laws. |
| support | [C509, (1)–(3)](Yin_C_A0509_v1.md#statement) | Comparison with the interval method in an infinite cyclic extension. |

### Decision reviewed-jet-and-shift

| Field | Value |
| --- | --- |
| date | 2026-12-14T01:08 |
| status | proved |
| reason | Interpolation with repeated orders gives the total loss of rank. The difference at the cyclic cut bounds the initial logarithmic loss. The separate circuit bound counts the prime factors changed at each gate and requires the specified erasures. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Rank losses with multiplicities, cyclic singular values, the gate bound and their applications. |
| argument | [Argument](#argument) | Whole argument including (1)–(8), both circuit comparisons and the scope of the obstructions. |
| dependency | [HS07, Proposition 2.24](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Bounded triangular logarithm on the compressed corner of the coefficient matrix, with the summed trace recovered from the normalized formula. |
| dependency | [C524](Yin_C_A0524_v1.md#a-triangular-restriction) | Cutting the top singular values in a diffuse extension and comparison of the compressed singular values. |
| dependency | [C524, (1)](Yin_C_A0524_v1.md#the-part-of-the-spectrum-covered-by-the-estimate) | Optional initial lower bound for a singular zero-degree integral matrix. |
| dependency | [C482](Yin_C_A0482_v1.md#decision-reviewed-fixed-template) | Circuit definition, sparse reduction, graph comparison on positive singular values and exact size function. |
| dependency | [C485](Yin_C_A0485_v1.md#integrality-and-spectral-bounds) | Direct product matrix, prime congruences, rank estimates, small eigenvalue and logarithmic loss. |
| dependency | [C478](Yin_C_A0478_v1.md#one-involution-for-all-primes) | Prime product lower bound used in the mass and gate estimates. |
| support | [C488, (2)](Yin_C_A0488_v1.md#pencils-and-the-total-size-of-their-rank-drops) | Interpolation on input and output polynomials at distinct points. |
| support | [C458, (4)](Yin_C_A0458_v1.md#reading-a-whole-chain-in-a-single-copy) | Chain kernels motivating simultaneous interpolation with multiplicities. |
| support | [C465](Yin_C_A0465_v1.md#a-rank-one-matrix-congruent-to-the-identity) | Powers on the eigenspace at one third motivating the formal delay test. |
| support | [C508, (3)](Yin_C_A0508_v1.md#statement) | Comparison with roots of unity for conditional lamp laws. |
| support | [C509, (1)–(3)](Yin_C_A0509_v1.md#statement) | Comparison with the interval method in an infinite cyclic extension. |
| review | [Independent finding R473](../audits/reviews/Yin_R_A0473_v1.md#finding) | All eight formulas, exact and approximate comparisons, gate costs and the limits of both obstructions. |
