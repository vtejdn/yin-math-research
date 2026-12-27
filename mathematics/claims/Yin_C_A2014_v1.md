---
author: Yin
---

# Reading a determinant from repetitions of one integral block

I obtained this reduction for Yin on 27 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions) for [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract).
The single inverse norm in [C1989](Yin_C_A1989_v1.md#statement) uses exponentially many coordinates in the number of copies.
Here one can use linear size and the same two blocks at every step.
One extra row couples two initial values by a free letter.
The calculation also gives a test for divergence by an entire Hilbert space valued solution of one equation of degree one.

## Statement

Let \(A\in M_k(\mathbb ZG)\) for any discrete group \(G\), with \(k\ge1\) and integer \(D\ge\max(1,\|A\|_{\ell^1})\), counting all absolute coefficients.
Use left convolution, group trace \(\tau\) summed on matrix diagonals as \(\mathrm t\), and set
\[
 h=\min\{2^i:i\ge0,\ 2^i\ge k\},\quad b=h(h+1)/2,\quad q=(hD)^2,
 \qquad
 \Gamma=(G*\mathbb F_2)\wr\langle v\rangle,\qquad
 \Omega=\Gamma*\langle u\rangle .
\]
The two cyclic groups are infinite, with \(v\) shifting the restricted direct sum by one.
Both groups preserve torsion-freeness by free product normal form, projection to the shift group and inspection of base coordinates.

The construction below gives \(B,C\in M_b(\mathbb Z\Gamma)\) with \(C=q e_b e_1^*\), using the coordinate columns \(e_j\).
It uses no kernel or invertibility data.
On two lists \(Z_i,Z_i'\) of \(b\)-columns for \(1\le i\le N\), form \(F_N\) over \(\mathbb Z\Omega\) with \(2bN\) columns and \(2bN+1\) rows by taking
\[
     B Z_i-CZ_{i+1},\qquad BZ_i'-CZ_{i+1}',\qquad
     e_1^* Z_1'-u e_1^* Z_1,                                      \tag{1}
\]
where the lists end in \(Z_{N+1}=Z_{N+1}'=0\) and the last row occurs just once.
Every row and column has absolute coefficient sum at most \(h^5(1+h)D^2+(h+1)q+2\).
The label set is fixed as \(N\) varies.

Injectivity of \(A\) is equivalent to bounded invertibility of \(F_N^* F_N\) for **every** \(N\).
In the injective case put
\[
         L=-\mathrm t\log(A^*A/D^2)\in[0,\infty],\qquad
         a_N=\tfrac12\log \|(F_N^* F_N)^{-1}\|.
\]
Then
\[
           \boxed{\quad \lim_{N\to\infty}a_N/N=L .\quad}             \tag{2}
\]
There is a finite bound on \(a_N/N\) for all \(N\) over a family at fixed \(k,D\) if and only if \(L\) is bounded there.
In particular, no common gap for the intermediate matrices is an extra hypothesis.

There is a second formula for injective \(A\).
For a norm convergent power series \(f\) at zero with values in \(\ell^2(\Gamma)^b\), require
\[
                   (C-zB)f(z)=C f(0),\qquad C f(0)\ne0.             \tag{3}
\]
The **maximum** radius of convergence among such series is \(\exp L\), including infinity.
In particular, divergence is equivalent to the existence of an entire solution.
The same maximum holds on \(\ell^2(\Omega)^b\).

Over all torsion-free groups, the individual finiteness in A0006 is equivalent to \(a_N=O_A(N)\) for the injective inputs with \(D=\|A\|_{\ell^1}\), or to absence of the entire solutions just described.
Uniformity at fixed size and total coefficient sum is equivalent to \(a_N\le K_{k,D} N\) for all the injective inputs, or to a finite upper bound in \(k,D\) for the radii in (3).
These equivalences cover singular inputs in the original questions.
The tests themselves allow growing total coefficient sum in (1).

## Argument

### The two blocks

Put \(H=(A^*A/D^2)\oplus I_{h-k}\) and \(J=W^*H W\) with the fixed \(W\) of [C1693](Yin_C_A1693_v1.md#statement).
Write \(J_j\) for its leading square of size \(j\), at site zero.
In a block \(Z\) use the coordinates
\[
                 (x_0,w_1,x_1,w_2,\ldots,x_{h-1},w_h),
                 \qquad w_j\text{ of length }j-1 .
\]
The \(j\)-th group of rows of \(BZ\) is
\[
                q J_j\binom{w_j}{v x_{j-1}}-q e_j x_j              \tag{4}
\]
with \(e_j\) here the last coordinate of size \(j\), and \(x_h=0\) for this block alone.
Thus subtracting \(C\) times the next block just inserts its first coordinate for \(x_h\).
Use \(J_0\) as an empty block.
The row and column sums for \(hW\) are at most \(h^2\) by C1693.
Consequently \(qJ\) is integral of total sum at most \(h^4(1+h)D^2\), giving the asserted bound.

If \(\dim\ker A\ge1\) in summed trace, the last \(h\) rows in \(B\) have rank at most \(h-1\).
Hence \(\dim\ker B\ge1\), and two such kernels in the first position with later blocks zero still leave positive kernel dimension after imposing the last row in (1).
Now suppose \(\dim\ker A<1\).
By [C1695](Yin_C_A1695_v1.md#statement) all \(J_{j-1}\) in (4) have bounded inverses when present.
Write \(s_j\) for the last Schur pivot in \(J_j\), numbered here from one.
Solving (4) with zero residual means
\[
 w_j=-J_{j-1}^{-1}d_j v x_{j-1},\qquad x_j=s_j v x_{j-1},
 \qquad J_j=\begin{pmatrix}J_{j-1}&d_j\\d_j^*&c_j\end{pmatrix}.    \tag{5}
\]
All \(s_j\) are positive contractions by minimization or subtraction of the positive Schur correction.
One full block propagates by
\[
                           Y=s_h v\cdots s_1 v .
\]
The square of the absolute value of \(Y^N\) is a product of the squares of the pivots at distinct sites, conjugated by \(v^{-Nh}\) after moving all shifts to the right.
The absolute values for all \(N\) commute, since the same pivot occurs at each fixed negative site when it occurs at all.
Indeed the sites from right to left in (5) are \(-1,-2,\ldots,-Nh\) after this conjugation, starting with \(s_1\) and repeating in order.
The canonical trace factors over sites by the direct sum normal form, first on finite group ring sums and then on bounded site operators by normality.
The same laws hold inside \(\Omega\).

For \(0<\dim\ker A<1\) the last pivot has support trace \(1-\dim\ker A\) by C1695.
Thus the support of \(|Y^N|\) has trace at most \((1-\dim\ker A)^N\).
Eventually \(\ker Y^N\cap u^{-1}\ker Y^N\ne0\) by the dimension inequality for two subspaces.
Start the lists at \(x,ux\) with nonzero \(x\) in that intersection and use (5).
This gives a kernel of (1).

### Two quantiles

Assume henceforth \(A\) injective.
The pivots are injective, and \(-\log|Y^N|\) has the law of \(S_N\), a sum of \(N\) independent copies of the nonnegative random variable given by adding one independent sample from each law of \(-\log s_j\).
This variable has expectation \(L\) by [C1695 (2)](Yin_C_A1695_v1.md#statement), since \(H\) has full rank and the padding has zero logarithm.
Write
\[
   K=\max\big(\{1\}\cup\{\|J_j^{-1}\|:1\le j<h\}\big),
   \qquad c=\sqrt{3/2}-1,\qquad m=Nh .
\]
For \(t\ge0\), the following bounds refer to the lower norm of (1), with \(a_N=+\infty\) temporarily allowed for zero lower norm.
\[
 \begin{split}
 \Pr(S_N>t)>1/2 &\quad\Longrightarrow\quad a_N\ge t-\log q,\\
 \Pr(S_N>t)\le1/4 &\quad\Longrightarrow\quad
 a_N\le t+\log\!\big(20c^{-1} m(1+K)^2\big).                        \tag{6}
 \end{split}
\]
For the first line the subspace for \(|Y^N|<e^{-t}\) and its translate by \(u^{-1}\) meet nontrivially.
Take a unit vector in the intersection and propagate both lists as before.
Only the two terminal rows need corrections, of total Euclidean norm at most \(\sqrt2 q e^{-t}\) on an input of norm at least \(\sqrt2\).

For the second line let \(P=\mathbf1_{[e^{-t},1]}(|Y^N|)\).
The projections \(P,u^*Pu\) are free by reduced words in the free product, extending from centered finite sums by trace square norm approximation one entry at a time.
Their traces sum to at least \(3/2\), so [C1342 (6)](Yin_C_A1342_v1.md#the-bottom-of-a-sum-of-free-projections) gives
\[
                 \|Y^N x\|^2+\|Y^N u x\|^2\ge c^2 e^{-2t}\|x\|^2 . \tag{7}
\]
On an arbitrary input denote the norm of the output of (1) by \(\eta\) and its two initial scalar inputs by \(x,x'\), so \(\|x'-ux\|\le\eta\).
If the residual group in (4), including the indicated substitution for \(x_h\), has norm \(\rho\), the errors in the two identities of (5) are at most \(K\rho/q,(1+K)\rho/q\), respectively.
This follows by solving the top rows first and using \(\|d_j\|\le1\).
By contraction and Cauchy–Schwarz, in either list the difference of any scalar coordinate from its exact propagation is at most \((1+K)\sqrt m\,\eta\).
This includes the terminal values prescribed to be zero.
Hence (7) gives
\(\|x\|\le3 c^{-1}e^t(1+K)\sqrt m\,\eta\).
In both lists all scalar inputs to (4) have norm at most \(5 c^{-1}e^t(1+K)\sqrt m\,\eta\), and each \(w_j\) has norm at most this bound times \(K\) plus \(K\eta\).
Summing squares over \(2m\) steps proves the second line of (6).
As the law is finite almost surely we may take \(t\) large for each \(N\), proving bounded invertibility.

For clarity, these sums satisfy \(S_N/N\to L\) almost surely, including infinite mean.
In the finite case take \(n_i=\lceil a^i\rceil\) with \(a>1\) and truncate every summand at \(n_i\) for the \(i\)-th average.
For a single summand \(X\) the sums
\[
       \sum_i n_i\Pr(X>n_i),\qquad
       \sum_i \mathbb E[\min(X,n_i)^2]/n_i
\]
are finite by summing geometric series pointwise, splitting at \(X\) and bounding each pointwise sum by a constant times \(X\).
Thus the union bound and Chebyshev's inequality give convergence almost surely along this sequence to \(\mathbb E X\), since for each fixed positive tolerance the error probabilities are summable from some index onward.
Interpolate by monotonicity of the partial sums and take countably many \(a\downarrow1\).
For infinite mean apply the finite result to each fixed integer truncation from below and let the cutoff grow.
This proves (2) by testing (6) at \(t=N(L\pm\epsilon)\) when nonnegative, or at every fixed positive multiple of \(N\) for infinite mean.
For \(L=0\) the lower limit is at least zero also by the fixed row and column bounds on \(\|F_N\|\).

For finite \(L\) use \(t=4NL\) in the upper bound by Markov's inequality, with \(S_N=0\) almost surely if \(L=0\).
For \(J_j\) with \(j<h\) use [C1694 (4)](Yin_C_A1694_v1.md#bounded-inverses-in-the-required-corners) with the spectral projection of \(J\) on \([e^{-2L},1]\).
Its normalized trace is at least \(1-1/(2h)\), by the same inequality in summed trace, and it is free from the coordinate projection by C1693.
Consequently
\[
                  K\le e^{2L}(\sqrt{1+1/(2h)}-1)^{-2}.             \tag{8}
\]
This handles the intermediate gaps uniformly and proves the claimed family equivalence by (2).

### Radius and scope

Comparing coefficients of \(f(z)=\sum_{n\ge0} Z_{n+1} z^n\) in (3) gives \(BZ_i=C Z_{i+1}\) with no terminal condition.
By (5) the first coordinate in \(Z_{n+1}\) is \(Y^n x\), where \(x\ne0\) is the initial one.
All other coordinates are determined, with
\[
               \|Y^n x\|\le\|Z_{n+1}\|\le\sqrt h(1+K)\|Y^n x\| .
\]
In the abelian algebra generated by all \(|Y^n|\) the almost sure convergence just proved gives \(|Y^n|^{1/n}\to e^{-L}\) pointwise almost everywhere for the trace measure.
Every vector measure is absolutely continuous with respect to that measure by normality and faithfulness.
For \(L<\infty\) and \(\epsilon>0\) the projection for \(|Y^n|\ge e^{-n(L+\epsilon)}\) thus captures asymptotically all the mass of any fixed vector.
This gives the upper bound on the radius by the power series root test.

There is a projection of positive trace on which the convergence of \(|Y^n|^{1/n}\) is uniform.
Indeed for each \(j\ge1\) discard the set where some term past a sufficiently large index has error exceeding \(1/j\), choosing measure less than \(2^{-j-1}\).
Choose any nonzero initial vector in the remaining projection.
Then the series has radius at least \(e^L\), including the infinite case.
These arguments work in either regular representation, as asserted.

Finally, at fixed \(k,D\), finiteness or a uniform upper bound for \(L\) is the corresponding assertion about the negative logarithmic determinant of the injective integral inputs, since \(L=2k\log D-2\mathcal P(A)\).
For the torsion-free converse with singular inputs apply this assertion to \(q_0 J_0'\) in the injective tests of [C1697 (1)](Yin_C_A1697_v1.md#statement), where \(q_0\) and \(J_0'\) denote the integer and the contraction there.
Their size, coefficient sum and \(q_0\) are controlled by that of the integral system.
Inequality (5) of C1697 transfers the lower bound to its coordinate logarithm.
C1697 then gives the full class-wide conclusion, including its treatment of noninteger ranks.
No lower bound for all the inputs has been proved here.

## Current assessment

[Selected decision](#decision-reviewed-repeated-blocks)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T03:53 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equivalence for injectivity, limit (2) including infinity, uniform bounds, maximal radius in (3) and both class-wide tests. |
| argument | [Argument](#argument) | Block construction (4), elimination and singular cases, two quantiles (6), almost sure convergence, common gap estimate (8), power series and transfer. |
| dependency | [C1693](Yin_C_A1693_v1.md#decision-reviewed-free-basis) | The fixed free change of basis and integral coefficient counts. |
| dependency | [C1695](Yin_C_A1695_v1.md#decision-reviewed-logarithmic-pivots) | Existence of bounded leading inverses, pivot supports and exact sum of their logarithms. |
| dependency | [C1342](Yin_C_A1342_v1.md#decision-reviewed-free-geometric-sums) | Lower bound (6) there on a sum of free projections. |
| dependency | [C1694](Yin_C_A1694_v1.md#decision-reviewed-schur-interval) | Inequality (4) there for the leading compression. |
| dependency | [C1697](Yin_C_A1697_v1.md#decision-reviewed-surjective-coordinate) | Coordinate inequality and both class-wide equivalences including singular inputs. |
| support | [C1989](Yin_C_A1989_v1.md#statement) | Earlier single inverse norm for comparison. |

### Decision reviewed-repeated-blocks

| Field | Value |
| --- | --- |
| date | 2026-12-27T03:57 |
| status | proved |
| reason | I accept (1)–(8). The negative sites retain their pivot as the length increases. The last row supplies the uniform angle between the two large projections, and (8) controls the leading inverses without an extra hypothesis. The transfer to singular inputs uses the full torsion-free class. The tests leave the bound open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equivalence for injectivity, limit (2) including infinity, uniform bounds, maximal radius in (3) and both class-wide tests. |
| argument | [Argument](#argument) | Block construction (4), elimination and singular cases, two quantiles (6), almost sure convergence, common gap estimate (8), power series and transfer. |
| dependency | [C1693](Yin_C_A1693_v1.md#decision-reviewed-free-basis) | The fixed free change of basis and integral coefficient counts. |
| dependency | [C1695](Yin_C_A1695_v1.md#decision-reviewed-logarithmic-pivots) | Existence of bounded leading inverses, pivot supports and exact sum of their logarithms. |
| dependency | [C1342](Yin_C_A1342_v1.md#decision-reviewed-free-geometric-sums) | Lower bound (6) there on a sum of free projections. |
| dependency | [C1694](Yin_C_A1694_v1.md#decision-reviewed-schur-interval) | Inequality (4) there for the leading compression. |
| dependency | [C1697](Yin_C_A1697_v1.md#decision-reviewed-surjective-coordinate) | Coordinate inequality and both class-wide equivalences including singular inputs. |
| support | [C1989](Yin_C_A1989_v1.md#statement) | Earlier single inverse norm for comparison. |
| review | [R1981](../audits/reviews/Yin_R_A1981_v1.md#finding) | Independent verification of the full statement and argument, exact radius, singular cases, uniform control of the gaps and all five direct dependencies. |
