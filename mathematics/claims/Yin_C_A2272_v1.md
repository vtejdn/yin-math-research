---
author: Yin
---

# Exponentially late responses on the circle and a superlinear logarithmic depth on one trace unit

How early must a response occur in the [marked test](Yin_C_A2269_v1.md#two-finite-observations) of the strong Atiyah assertion?
Even integral triangular systems with determinant one on the infinite cyclic group need exponential time after a polynomial trigger.
A different example over a fixed finitely presented torsion-free group forces more than exponential time for both the trigger and the response.
For that example the large negative logarithmic integral is concentrated on a subspace of trace one.

I derived these estimates for Yin on 29 December 2026 UTC along [S111](../strategies/Yin_S_A0111.md#route) for [A0001](../tasks/Yin_T_A0001_v1.md#contract) and [S110](../strategies/Yin_S_A0110.md#route) for [A0006](../tasks/Yin_T_A0006_v2.md#contract).
The second construction uses the arithmetic matrix **inside** [C1620](Yin_C_A1620_v1.md#conjugating-the-central-differences).
Connecting its different outputs within one copy permits a much greater depth at smaller trace than repeating that whole matrix.

## Statement

Use the notation of [C2269](Yin_C_A2269_v1.md#statement) for a sparse square matrix \(B\) of size \(n\), with at most three signed terms per row and per column in \(1,s_1,s_2\).
Use the regular trace summed on matrix diagonals.
Let \(h_*,k_*\) be the first trigger and first response degrees at multiplicity three.
All assertions hold in the exact and perturbed conventions, uniformly over the permitted readings.
Write \(\mathcal P\) for the logarithmic integral of the positive singular values omitting zero.

1. For injective \(B\) with \(\mathcal P(B)\ge0\), both first degrees are at most \(\exp(Cn)\), and a response occurs at **every** degree beyond that bound.
   Over the infinite cyclic group there are inputs of unbounded sizes with
   \[
                   h_*\le n^C,\qquad k_*\ge \exp(cn),                \tag{1}
   \]
   for absolute \(C,c>0\).
   The matrices have integral inverses and \(\mathcal P(B)=0\).
   One can require the sparse [monomial determinant form of C781](Yin_C_A0781_v1.md#sparse-tests-of-the-rank-lattice) with just one group letter.
   Thus even a bound on \(k_*/h_*\) subexponential in \(n\) fails on these integral units.
2. On the fixed finitely presented torsion-free group with generating pair of [C1620](Yin_C_A1620_v1.md#statement), there are boundedly invertible inputs of unbounded sizes and numbers \(A\ge n^{1+10^{-9}}\) with
   \[
   \begin{split}
       \mathrm t\,\mathbf1_{(0,e^{-(1-o(1))A}]}(|B|)&\ge1,\\
       \log\|B^{-1}\|&=(1+o(1))A,\qquad
       \mathcal P(B)=-(1+o(1))A,\\
       \log h_*&=(2+o(1))A,\qquad \log k_*=(2+o(1))A.                \tag{2}
   \end{split}
   \]
   These pencils may have an integer factor in their commutative determinant.
   The same leading estimates for the two times hold separately at each fixed \(M\ge1\).
   The integral of \(\log^-|B|\) after discarding the smallest singular values of total trace one is \(o(A)\), allowing splitting an atom.
   Here \(\log^- x=\max\{0,-\log x\}\).

The second example concerns absolute time.
It does not give a superlinear lower bound for \(\log(k_*/h_*)\).
In both parts the matrix size grows.

## Argument

### Choosing a polynomial on the circle

We first show that positive rational linear combinations of \(\log|P(z)|\) for nonzero integral polynomials \(P\) of Mahler measure one are dense among the real even mean-zero functions in \(L^2\) of the circle with Haar probability measure.
Even means invariant under conjugation.
Write
\[
             u_d(z)=\log|1-z^d|
                   =-\sum_{j\ge1}\operatorname{Re}(z^{dj})/j .
\]
This identity in \(L^2\) follows by radial expansion inside the disk and square summability, since the radial functions also converge pointwise away from the finitely many roots.
For distinct primes \(p,q\) we have
\(\langle u_{pd},u_{qd}\rangle=\sum_{l\ge1}(2pql^2)^{-1}\) by matching frequencies.
Hence averages of \(u_{pd}\) over the first \(b\) primes tend to zero in \(L^2\), since the individual norms are constant and the average of \(1/p\) tends to zero.
Thus the closure contains \(-u_d\) by averaging
\[
          u_{pd}-u_d=\log|1+z^d+\cdots+z^{(p-1)d}|.
\]
These logarithms and \(u_d\) itself have mean zero.

Let \(D\) be the product of the first \(b\) primes.
In \(-\sum_{l\mid D}(-1)^{\omega(l)}u_{dl}/l\), where \(\omega(l)\) counts the distinct prime factors, the coefficient of \(\operatorname{Re}(z^{dj})\) is \(1/j\) when \(\gcd(D,j)=1\) and zero otherwise by inclusion and exclusion.
The sum tends to \(\operatorname{Re}(z^d)\) in \(L^2\) by square summability.
This proves the density by completeness of the Fourier system and approximation of real coefficients by rationals.

Choose a symmetric arc of measure \(7/40\).
Approximate the function equal to \(1\) there and \(-7/33\) elsewhere so that the error is less than \(1/10\) except on a set of measure less than \(1/100\).
This follows from the density by the squared norm estimate.
Clearing denominators and multiplying the polynomials gives a single fixed integral polynomial \(P\) such that
\[
        \Pr\{|P|>1\}<1/5,\qquad
        \Pr\{|P|>3/2\}>3/20 .                                      \tag{3}
\]
Only the elementary Fourier calculation above is needed for the choice.

### A triangular system with one small singular value

For \(r\ge1\), start with the equation \(x_0=0\) and use the defining equations of a fixed signed circuit for
\[
                        x_i=P(z)x_{i-1}\qquad(1\le i\le r).
\]
Here \(z\) is the generator of the infinite cyclic group.
As in the [sparse construction of C781](Yin_C_A0781_v1.md#a-sparse-pencil-with-the-same-kernel-dimension), use fresh variables, additions of at most two terms, copies with at most two later uses and a dedicated copy at each input to a multiplication by \(z\).
The resulting size \(n\) is comparable to \(r\).
All nonconstant entries can be placed in distinct rows and columns, and made positive and diagonal by signs and permutations.
If necessary use a separate constant copy for the output of each letter multiplication to keep the two labels in a row or column distinct in position.
Before these signs and permutations the system is unit lower triangular.
It has an integral inverse, its determinant as a polynomial is one and after the changes the determinant is a signed constant.
The commuting determinant is therefore as required, using \(s_1=z\) and zero projection for the other letter.
Fourier transformation gives \(\mathcal P(B)=0\).

On a fiber let \(w=(w_0,\ldots,w_r)\) be the vector of all right sides in successive blocks.
The states recovered by the inverse satisfy
\[
            x_0=w_0,\qquad x_i=P(z)x_{i-1}+L(z)w_i .
\]
The norm of \(L(z)\) is uniformly bounded, and the other variables in block \(i\) are bounded in norm by \(C(|x_{i-1}|+\|w_i\|)\), by the fixed circuit.
For \(|P|\le1\) forward iteration bounds the inverse norm by \(C(r+1)\), using Cauchy–Schwarz on the sum of input norms.
For \(|P|>1\) impose the single linear constraint \(x_r=0\) on the right sides.
Backward iteration with \(|1/P|<1\) gives the same bound on that subspace.
Thus at most one singular value can be below \(1/(C(r+1))\), and none on \(|P|\le1\).
Conversely \(w_0=1,\ w_i=0\) for \(i>0\) gives \(|x_r|=|P|^r\).

For \(H=B^*B/9\) and \(q\) in C2269 these estimates and (3) give
\[
               q(1/5)\le C\log(r+1),\qquad q(3/20)\ge 2r\log(3/2).
\]
Indeed the threshold for \(|B|\) at time \(t\) in the definition of \(q\) is \(3e^{-t/2}\).
Apply [C2269 (4)](Yin_C_A2269_v1.md#a-lower-and-an-upper-time-at-one-multiplicity) with \(M=3\) to obtain (1).
For any injective input with nonnegative logarithmic integral, \(s q(s)\le \mathrm t(-\log H)\le 2n\log3\).
The same estimates with \(s=1/5,1/12\) give the asserted upper bounds.

### Connecting the outputs of a single arithmetic matrix

Use [C1620 (6)–(8)](Yin_C_A1620_v1.md#arithmetic-input-repetitions-and-circuit-depth), with parameter \(P\) tending to infinity along the stated powers of two.
In this section write \(w\) for the width denoted by \(n\) there and \(d_0\) for its integer multiplier \(D_0\).
Take the finitely presented choice \(V_*\) with its fixed generating pair.
We use the following features of the actual construction.

* \(P\le w\le C P^{203.441}\), \(\ell=\log Q\asymp P\), and \(1\le d_0=P^{O(1)}\).
* Over the fixed group there is one integral block system
  \[
                 B_0y+V_0x,\qquad U_0y+Z_0x,
  \]
  where \(B_0\) is diagonal with positive integer entries and \(\log\det B_0=o(wP)\).
  Write \(x=(x_1,\ldots,x_w)\) in blocks of two.
  Its [Schur complement](Yin_C_A1620_v1.md#conjugating-the-central-differences) is
  \[
                 Z_0-U_0B_0^{-1}V_0=\bigoplus_{i=1}^w H_i,\qquad
           H_i=d_0\big((1-\delta_i)S+16\delta_i I_2\big),\quad
                    \log\delta_i=-\ell+o(P)
  \]
  uniformly in \(i\).
  The [same positive matrix](Yin_C_A1620_v1.md#a-fixed-kernel-and-the-inverse-on-its-group) \(S\) has kernel of trace one and finite logarithmic integral off its kernel.
* The [gate count](Yin_C_A1620_v1.md#a-sharper-count-of-the-gates) and [implementation on the pair](Yin_C_A1620_v1.md#fixed-generators-serial-connection-and-inverse-estimates) give size \(O(wP^{1-\alpha})\), \(\alpha=7\cdot10^{-7}\), and depth at most \(P^{0.9+o(1)}\) within this single system.
  These bounds include the fixed-generator word expansions and binary copies.

Change only the last outputs, subtracting \(x_{i+1}\) in block \(i<w\), with \(x_{w+1}=0\).
Retain all the \(x_i\) as independent input variables for the circuit.
Thus all parts are computed at once, with just \(O(w)\) extra gates for the subtractions and copies.
We can use separate copies at the original inputs, increasing depth by a bounded amount.
The [sparse implementation](Yin_C_A1620_v1.md#fixed-generators-serial-connection-and-inverse-estimates) gives an integral pencil \(B\) of size \(n\) with
\[
            2w\le n\le CwP^{1-\alpha},\qquad \|B\|\le3 .
\]
In commuting variables the added blocks leave the determinant unchanged after elimination of the auxiliary pivots, up to their signed monomial factors.
Indeed the balanced words reduce the original entries to their augmentations and the resulting Schur complement is upper triangular in these two-dimensional blocks.

Eliminate the auxiliary variables and then \(B_0\).
For zero output in those pivot equations the remaining outputs are exactly \(H_i x_i-x_{i+1}\).
Write \(A=w\ell\).
From the bounds on \(w,n\) we get \(n^{1+10^{-9}}/A\le C P^{-\alpha+204.441\cdot10^{-9}}=o(1)\).
The reduced system is upper triangular with invertible diagonal.
The [multiplicativity and unit shear calculation](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) and [C1620 (4)](Yin_C_A1620_v1.md#a-fixed-kernel-and-the-inverse-on-its-group) give
\[
         \mathcal P(B)=\log\det B_0+
          \sum_{i=1}^w(2\log d_0+\log\delta_i+O(1))=-A+o(A).
\]
Here the auxiliary signed letter pivots have zero logarithm.

Take \(x_1\) in \(\ker S\) and set \(x_{i+1}=H_i x_i\) for \(i<w\).
Solve the pivot equations with zero right sides.
The resulting graph has dimension one by projection onto \(x_1\).
Its input norm is at least \(\|x_1\|\) and its sole remaining output is
\[
                H_w x_w=\left(\prod_{i=1}^w16d_0\delta_i\right)x_1 .
\]
This proves the small spectral mass bound in (2) by dimension comparison.
The remaining negative logarithmic integral is \(o(A)\), because the full positive logarithmic part is at most \(n\log3=o(A)\) and the displayed trace unit already contributes at least \(A-o(A)\).

For the inverse bound, the triangular auxiliary solve costs \(\exp(o(P))\) in operator norm.
Indeed the strict triangular part after division by the pivot unitaries has uniformly bounded norm by sparsity and is nilpotent beyond the indicated depth.
The blocks left by that elimination have the same norm bound by substitution.
The next pivot has \(\|B_0^{-1}\|\le1\).
Solving the last equations backwards from \(x_{w+1}=0\) uses \(\|H_i^{-1}\|\le e^{\ell+o(P)}\) per step.
The norm of the inverse of that triangular system is bounded by \(w\exp(w(\ell+o(P)))\) by summing the norms of its block diagonals.
Recovery of the other variables and transformation of the right sides cost only a fixed number of further products with norms \(\exp(o(P))\).
This gives \(\log\|B^{-1}\|\le A+o(A)\).
The trace unit above gives the reverse bound.

### Both readings at the concentrated scale

For \(H=B^*B/9\) the spectrum lies above \(\exp(-(2+o(1))A)\) and the trace up to some \(s=\exp(-(2+o(1))A)\) is at least one.
Thus \(q(b/M),q(c/M),q(a/M)\) in [C2269 (4)](Yin_C_A2269_v1.md#a-lower-and-an-upper-time-at-one-multiplicity) all equal \((2+o(1))A\) at each fixed \(M\).
This proves the response estimate and the upper bound on the trigger time since \(\log(nM+1)=o(A)\).

For the other direction intersect with the \(j\) columns as in [C2269 (5)](Yin_C_A2269_v1.md#a-lower-and-an-upper-time-at-one-multiplicity).
In \(Y^*Y\) the trace up to \(s\) is at least \(3M-2\).
Consequently for \(hs\le1/4\) the normalized \(j\)-column moment \(p_h\) of \(I-Y^*Y\) is at least \(3(3M-2)/(4j)\).
Even after perturbation this gives \(p_h>(7/10)/j\) by [C2260 (3)](Yin_C_A2260_v1.md#compression-of-moments).
In the perturbed convention [C2260 (10)](Yin_C_A2260_v1.md#why-precision-need-not-grow) then gives
\( \widetilde S_{h-1}\le10j/(7(m-j))<1\).
For exact readings and \(M\ge2\) it gives \(S_{h-1}\le j/(3(m-j))<1/3\).
For \(M=1\) use \(hs\le1/(2n)\) instead, giving \(p_h\ge(1-1/(2n))/j\).
Then \(S_{h-1}\le j/((m-j)(1-1/(2n)))<1/3\), since \(j=3n-2\) and \(m\ge12n\).
The extra logarithmic cost \(\log(2n)\) is \(o(A)\).
This proves (2).

## Current assessment

[Selected decision](#decision-reviewed-extreme-times)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T06:32 |
| status | open |
| reason | The one-dimensional spectral concentration and the separation between relative and absolute times await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exponential delay for an integral unit and superlinear logarithmic depth on trace one for a single fixed pair. |
| argument | [Argument](#argument) | Polynomial approximation, triangular systems, connection within one arithmetic matrix and both degree estimates. |
| dependency | [C2269](Yin_C_A2269_v1.md#statement) | Exact and perturbed observations at multiplicity three and the quantile convention. |
| dependency | [C2269 times](Yin_C_A2269_v1.md#a-lower-and-an-upper-time-at-one-multiplicity) | All three estimates in (4), for arbitrary fixed multiplicities. |
| dependency | [C2260](Yin_C_A2260_v1.md#decision-reviewed-uniform-precision) | Compressed moment errors and upper bound on the cumulative sum. |
| dependency | [C781](Yin_C_A0781_v1.md#a-sparse-pencil-with-the-same-kernel-dimension) | Copying and signed word gates with disjoint label positions. |
| dependency | [C1620](Yin_C_A1620_v1.md#decision-reviewed-weighted-inverses) | Fixed group and kernel, arithmetic Schur complement (8), estimates (4), (6), (7) and circuit implementation before repetitions. |
| dependency | [C513](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) | Determinant multiplication and shear formula at invertible pivots. |

### Decision reviewed-extreme-times

| Field | Value |
| --- | --- |
| date | 2026-12-29T06:38 |
| status | proved |
| reason | I adopt R2238 after checking the two circle probabilities, the rank-one inverse estimate, the shared kernel in the unrepeated arithmetic circuit and the precision margins for both first degrees. The superlinear bound concerns absolute times at growing size. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exponential delay for an integral unit and superlinear logarithmic depth on trace one for a single fixed pair. |
| argument | [Argument](#argument) | Polynomial approximation, triangular systems, connection within one arithmetic matrix and both degree estimates. |
| dependency | [C2269](Yin_C_A2269_v1.md#statement) | Exact and perturbed observations at multiplicity three and the quantile convention. |
| dependency | [C2269 times](Yin_C_A2269_v1.md#a-lower-and-an-upper-time-at-one-multiplicity) | All three estimates in (4), for arbitrary fixed multiplicities. |
| dependency | [C2260](Yin_C_A2260_v1.md#decision-reviewed-uniform-precision) | Compressed moment errors and upper bound on the cumulative sum. |
| dependency | [C781](Yin_C_A0781_v1.md#a-sparse-pencil-with-the-same-kernel-dimension) | Copying and signed word gates with disjoint label positions. |
| dependency | [C1620](Yin_C_A1620_v1.md#decision-reviewed-weighted-inverses) | Fixed group and kernel, arithmetic Schur complement (8), estimates (4), (6), (7) and circuit implementation before repetitions. |
| dependency | [C513](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) | Determinant multiplication and shear formula at invertible pivots. |
| review | [R2238](../audits/reviews/Yin_R_A2238_v1.md#finding) | Independent coverage of both constructions and their time estimates, including the arithmetic and sparse interfaces. |
