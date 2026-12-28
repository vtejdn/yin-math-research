---
author: Yin
---

# Scalar squares with a common kernel and prescribed logarithmic determinants

I obtained this project deduction for Yin on 28 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) and [S10](../strategies/Yin_S_A0010.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [A0002](../tasks/Yin_T_A0002_v2.md#contract).
The binary values of [C1235](Yin_C_A1235_v1.md#binary-digits-of-a-determinant) use a solvable group with torsion.
Here the analogous result on torsion-free amenable groups is **conditional on the failure of A0002**.
Every finite subgroup is then trivial and all integral logarithms are nonnegative.
We encode the values by cutting a weighted shift at a positive frequency exactly when a computation halts.
A singular integral pivot realizes each fair bit at a fixed cost.
We retain the same kernel projection throughout the family.

## Statement

For a bounded matrix use regular left convolution and put
\[
        \mathcal P(B)=\int_{(0,\infty)}\log s\,d\mu_{|B|}(s),\qquad
                  F_B(t)=\mu_{|B|}((0,e^{-t})).
\]
The trace is summed on matrix diagonals.
Use \(W_J\) for the word problem in a finite marking of \(J\).
An integral word means an element of the integral group ring of a free group on a fixed finite list of letters.

### Values and tails

Suppose A0002 fails.
There exist an integral word \(z\), constants \(D_0\ge0,\ c>0,\ c_1>0\), with \(c\) dyadic, and a fixed dyadic \(0<R<1\) as follows.
Take any countable list of arrays \(\mathcal E_e\subseteq\mathbb N_0^2\) indexed by \(e\ge0\), writing
\[
               S_e=\{l:\exists j,\ (l,j)\in\mathcal E_e\},\qquad
               q_{el}=\sum_{j:(l,j)\in\mathcal E_e}2^{-j-2}.
\]
There is one finitely generated torsion-free amenable group \(J\) and evaluations \(z_e\in\mathbb Z J\) of the word such that the scalar squares \(B_e=z_e^* z_e\) have **the same kernel projection**, rank \(R\), and
\[
      \boxed{\quad
            \mathcal P(B_e)=D_0+c\log 2\left(
                    1-\sum_{l\in S_e}2^{-l-2}\right) .\quad}        \tag{1}
\]
The absolute coefficient sums are uniformly bounded.
For each \(q=q_{el}>0\) sufficiently small, with a threshold independent of the arrays, put \(N=\lfloor 1/q\rfloor\).
Then
\[
                         N F_{B_e}(N)\ge c_1\,2^{-l}.               \tag{2}
\]
In particular the interval \([D_0+(c/2)\log 2,D_0+c\log 2]\) is available by varying the group, with any countable selection in one group.
Given any positive numbers \(\epsilon_n\to0\), a single \(B_e\) can satisfy
\[
               nF_{B_e}(n)\to0,\qquad
                     \limsup_n n F_{B_e}(n)/\epsilon_n=\infty .
\]

### The computational scope

Still under failure, there is a fixed finitely generated torsion-free amenable \(K\) such that for every oracle \(X\ge_T W_K\) one can choose \(J\) with \(W_J\equiv_T X\) and realize **all** the sets computably enumerable in \(X\) as the \(S_e\) in (1), with words given effectively from enumeration indices.
In this choice \(j\) in \(\mathcal E_e\) records the first enumeration stage of \(l\).
In particular, for a single square \(B_e\) with \(S_e=X'\), the halting set relative to \(X\),
\[
                W_J\oplus\mathcal P(B_e)\equiv_T W_J' .              \tag{3}
\]
An oracle for a real supplies rational approximations to any requested accuracy.
Any rate of convergence to zero of \(nF_{B_e}(n)\), together with \(W_J\), computes \(W_J'\).
Here a rate gives at input \(k\) an index from which all terms are at most \(2^{-k}\).

For all the sets \(S_e\) the **difference** of \(\mathcal P(B_e)\) from the value for the empty set has exactly the degree of \(S_e\).
If \(X\) also computes \(D_0\), then \(X\oplus\mathcal P(B_e)\equiv_T X\oplus S_e\) for every \(e\).
No computability of \(D_0\) in \(W_K\) is assumed in (3).

It follows that each of the following universal assertions on finitely generated torsion-free amenable groups is equivalent to A0002.

* The omitted-zero logarithm of every integral scalar square of rank strictly between zero and one is computable in the word problem.
* On every such square, \(nF_B(n)\to0\) has a rate computable in the word problem.
* The differences of omitted-zero logarithms of integral scalar squares with the same **nonzero** kernel projection are computable in the word problem.

These equivalences use the nonzero kernel restriction in the forward direction.
Computability on injective squares is a separate issue.
The conclusion concerns a rate within determinant class and gives no negative integral logarithm on an amenable group.

## Argument

### Fixed coefficients and finite logarithms

By [C1402 (2)](Yin_C_A1402_v1.md#the-amenable-question) applied to the two tuples \((1/2)\) and \((1/4,1/4)\), take on a single group \(K\) as above positive integral scalars
\[
     a,\ h_0,\ h_1,\qquad
       \operatorname{rk}a=1/2,\quad
      \operatorname{rk} h_0=\operatorname{rk}h_1=1/4,\qquad h_0 h_1=0 .
\]
Fix these data and the support projection \(b\) of \(a\).
It lies in the actual rational-coefficient regular closure as \(a a^\dagger\), with the relative inverse in the affiliated algebra.
We require no actual inverse of \(a\).

For clarity, the nonnegativity of \(\mathcal P\) for integral matrices over a countable amenable group follows directly by restricting inputs to a left Følner sequence and keeping all outputs.
The product of the nonzero eigenvalues of each finite Gram matrix is a positive integer by the characteristic polynomial, counting the empty product as one.
The normalized spectral measures, dividing by the size of the Følner set, converge weakly to the summed law by moments.
At fixed order only the vanishing fraction of inputs within the corresponding finite propagation distance of the boundary can change the diagonal calculation.
The spectra lie in a common compact interval.
For \(0<\delta<1\) integrate the function which is zero at zero and \(\log\max(\delta,s)\) at \(s>0\).
It is bounded above and upper semicontinuous, so the limiting integral on singular values is at least the upper limit of the finite integrals, which are nonnegative.
Let \(\delta\) decrease to zero.
Also \(t F_B(t)\to0\) for any such matrix by the integrability of the decreasing function \(F_B\) on the positive half-line.

### Two independent readings

Let \(\Lambda=K\wr\mathbb Z\), using restricted lamps and shift \(S\).
With \(b\) at zero, put \(b_i=S^{-i}b S^i\).
The projections form independent fair bits by the product trace.
At the origin write
\[
                        E_n=b_0(1-b_1)\cdots(1-b_n)b_{n+1}.
\]
Thus \(\tau(E_n)=2^{-n-2}\), and these cylinders partition \(b_0\) up to a null set.
For an independent group label \(u\) the expression
\[
                 W_u=b_0(1-Su(1-b_0))^{-1}Su b_0
\]
takes each marked starting position to its next marked position, carrying \(u^{n+1}\) on \(E_n\).
In particular \(W_1^* W_u u^{-1}\) has value \(u^n\) there.
These are the [weighted returns in C2196](Yin_C_A2196_v1.md#two-uses-of-the-next-marked-site), applied directly to \(b\).
All inversions here other than the original bit calculation are actual affiliated inverses.

We record the logarithms needed below.
For \(H=1-Su(1-b_0)\), and also for its adjoint,
\[
                                \mathcal P(H)=0 .                    \tag{4}
\]
Indeed in the independent bit representation the shift line splits into finite intervals at the marked sites almost surely.
The unitaries \(u\) on the open edges can be removed on each such interval by diagonal unitary conjugation.
The resulting matrix is triangular with diagonal one.
The trace is the expected trace at the origin, by the product trace and the vanishing trace of each nonzero shift.
More explicitly, a closed edge has \(b_i=1\) and deletes the step from \(i\) to \(i+1\).
An interval of length \(r\) **in sites** beginning at a specified site has probability \(2^{-r-1}\).
Summing over the \(r\) positions of the origin in it gives its whole matrix trace with this weight, as in [C1093](Yin_C_A1093_v1.md#intervals-with-prescribed-markings).
Each interval has zero total logarithm and the positive logarithm is bounded by \(r\log 2\).
Both parts are therefore summable, proving (4) and injectivity.
The same representation follows first for polynomial traces and then for spectral measures by approximation.

Use the [array law of C395](Yin_C_A0395_v1.md#encoding-by-a-single-conjugation) on \(\mathbb Z^3\).
For a subset \(\mathcal E\subseteq\mathbb Z^3\) let \(L\) have base triples \((f,g,k)\) of two finitely supported integer functions and one integer, with addition and the cross term
\[
                      \sum_{i,j} f(i)g'(j)\mathbf1_{\mathcal E}(i-j)
\]
added to the last coordinate in the product with \((f',g',k')\).
This is a group by bilinearity, torsion-free and nilpotent of class at most two.
Adjoin simultaneous shifts \(u,v,w\) in the three coordinates, giving a torsion-free solvable group.
For the origin labels \(y,z_0\) of the two arrays and the infinite cyclic central label \(d\) it has
\[
        [u^l v^j w^e y w^{-e}v^{-j}u^{-l},z_0]
                          =d^{\mathbf1_{\mathcal E}(l,j,e)}.          \tag{5}
\]
Take \((l,j,e)\in\mathcal E\) for nonnegative coordinates exactly when \((l,j)\in\mathcal E_e\).
Other coordinates are available for the word problem.

Take
\[
                    J_0=\Lambda\times((\Lambda\times L)\wr\mathbb Z),
\]
with \(t\) the outer shift.
Use the first \(\Lambda\) to read \(l\) and the site-zero copy of the second \(\Lambda\) to read \(j\), with the labels \(u,v\) from \(L\) at that same outer site.
Denote the first cylinders by \(F_l\), the second by \(E_j\).
Extend the two variable powers by the identity off their respective initial marker corners.
Substitute them for \(u^l,v^j\) in (5), using adjoints for inverse powers.
They act diagonally on the two partitions, including when composed with the other array labels.
Subtract one from the commutator, multiply by \((d-1)^{-1}\) and cut by both initial markers.
The label \(d\) gives the bilateral shift on its cosets, so \(d-1\) is injective with zero logarithm by the circle integral of \(\log|1-z|\).
For example the mean of \(\log|1-rz|\) is zero for \(0<r<1\) by its power series, and for \(r\ge1/2\) domination near the singularity follows from \(|1-rz|^2\ge |1-z|^2/2\) on the circle and integrability of \(\log|\theta|\) at zero.
We have obtained the projection
\[
                         p_e=\sum_{(l,j)\in\mathcal E_e} F_l E_j      \tag{6}
\]
by a fixed expression, treating \(w^e\) as one label.
The formula for the projection uses only the original bits, group letters, arithmetic, adjoints and the actual inversions with zero logarithm just checked.

### An operator with the required logarithmic contribution

Put
\[
                            Y_e=1-2t(1-p_e).
\]
On each \(F_l\), the cuts from \(p_e\) at consecutive outer sites are independent with probability \(q=q_{el}\), since \(t\) fixes \(F_l\) and translates the other lamps.
When \(q>0\), the same trace decomposition as for (4) gives the triangular matrices
\[
                I_r-2J_r \quad\text{with weights}\quad
                           q^2(1-q)^{r-1},\qquad r\ge1 ,
\]
where \(J_r\) is the forward shift truncated to \(r\) sites.
The weights refer to ordinary **summed** traces, with \(\sum_r r q^2(1-q)^{r-1}=1\).
The logarithm is zero, with the positive part bounded in total by \(\log 3\).
On \(q=0\), and also off the initial first marker, the operator is \(1-2t\).
Its logarithm is \(\log 2\) by the power series after factoring out \(-2t\).
Thus \(Y_e\) is an affiliated unit, both logarithmic parts are finite, and
\[
                   \mathcal P(Y_e)=
                       \log 2\left(1-\sum_{l\in S_e}2^{-l-2}\right).    \tag{7}
\]

For \(q>0\) and \(N=\lfloor 1/q\rfloor\) take just the intervals with \(r\ge N\).
Their smallest singular value is at most \(2^{1-r}\), since the inverse applied to the first coordinate has final coordinate \(2^{r-1}\).
Their contribution to the singular mass on \((0,2^{1-N}]\) is at least
\[
            2^{-l-2}q(1-q)^{N-1}\ \ge\ 2^{-l-2}q\,\exp(-1).            \tag{8}
\]
Indeed \(N-1\le 1/q-1\) and \(\log(1-q)\ge-q/(1-q)\).
No probability lower bound on the other sectors is required.

### Charging a fixed cost for the singular bits

We give details of passing to an integral matrix because the additive constant in (1) must be independent of all the choices in (5).
Work first with the bits as available letters.
Construct a square system for the calculation of \(Y_e\), using one equation per auxiliary variable and a last row selecting the output.
The original input is a single coordinate.
A multiplication by a letter records its output, sums and products use parallel and successive calculations, and actual inverse applications exchange the input and output of the defining system.
Use adjoints at the leaves, with adjoints of inverses evaluated by the inverses of adjoints.
A multiplication by two can use addition.
The sole divisions are those in (4), their adjoints and \(d-1\) or its adjoint.
Before adding the last row the auxiliary variables are uniquely determined in affiliated columns.

The logarithm of the resulting square system is \(\mathcal P(Y_e)\).
Here are the elimination details.
Use the [ring of affiliated operators with integrable positive logarithm and its determinant product rule](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) on matrix amplifications.
Throughout an inversion the pivot and its inverse belong to that ring by (4) or the calculation for \(d-1\).
An off-diagonal shear over this ring has logarithm zero by conjugation to its inverse, as in [C1753](Yin_C_A1753_v1.md#changing-the-selected-coordinates).
A gate with equations for a sum, product or letter has auxiliary block triangular by the order of its computation, with new diagonal identities besides any subsidiary auxiliary blocks.
For an inverse gate applied to \(T\), keep the old input as an unknown and prescribe the old output.
Eliminating the old auxiliary variables leaves \(T\) on this unknown, up to sign.
Hence the new auxiliary block has logarithm equal to the old one plus \(\mathcal P(T)=0\), and its inverse is in the same ring.
This proves inductively that the entire auxiliary block contributes zero.
Eliminating it after the output row is added leaves \(Y_e\) as claimed.
All the bounded matrices of equations can use each bit only in individual multiplications \(y=b x\), by keeping the copies and intermediate values separate.

For every such occurrence, use a fresh coordinate \(z'\) and replace the equation by
\[
                        a^2 z'=a x,\qquad y=a z' ,                    \tag{9}
\]
using \(a\) at the site of that bit.
Write \(m\) for the number of these new coordinates.
The resulting square matrix \(B'_e\) of size \(s\) is integral.
The kernel and cokernel have exactly the discarded \(1-b\) coordinates of (9), in the corresponding input and output positions.
Indeed place each new row in the position of its own new column.
Cut this position on both sides by \(b\).
The matrix is zero on the discarded summands and has no interaction with them since \(a\) has support \(b\).
On the retained corner the new pivots are diagonal, each an affiliated unit \(a^2\) there.
Elimination gives exactly \(b\) for \(a(a^2)^\dagger a\) and thus the preceding full-rank system.
The pivots have finite logarithms by the integral calculation for \(a\), so use the same shear argument in the retained corner with its restricted trace.
Consequently
\[
        r=\operatorname{rk} B'_e=s-m/2,\qquad
         \mathcal P(B'_e)=2m\mathcal P(a)+\mathcal P(Y_e).            \tag{10}
\]
All bit positions are fixed, since \(w^e\) enters only in the array word.
The entire kernel projection is therefore independent of \(e\).

For every \(u>0\) the punctured singular mass of \(B'_e\) up to \(u\) is at least that of \(Y_e\).
Indeed impose all equations except the selected output and require the input to lie in the spectral projection of \(|Y_e|\) up to \(u\).
By the graph argument of [C1093](Yin_C_A1093_v1.md#preserving-the-positive-spectrum-through-a-system) this costs no dimension beyond the stated input restriction.
The solution projection has trace \(m/2\) plus the trace of the input projection, since the free fibers are the kernels in (9).
On it the matrix norm of the restricted map is at most \(u\) since only the output remains and its norm is bounded by \(u\) times the input norm.
The spectral dimension inequality followed by subtracting the kernel gives the assertion.

### One scalar with a fixed kernel

Take an independent factor \(K^s\rtimes\langle g\rangle\), where the infinite cyclic generator rotates the \(s\) copies.
Let
\[
         h=h_0\otimes h_1^{\otimes(s-1)},\qquad
                 f=\operatorname{supp}h,\quad
                       \rho=\tau(f)=4^{-s}.
\]
The projections \(g^i f g^{-i}\) for \(0\le i<s\) are pairwise orthogonal by the two orthogonal lamp positions, as in [C1402](Yin_C_A1402_v1.md#the-amenable-choice).
Use \(J=J_0\times(K^s\rtimes\langle g\rangle)\) and the scalar
\[
                   z_e=\sum_{0\le i,j<s}
                            g^i h (B'_e)_{ij} h g^{-j}.
\]
The row with entries \(g^i f\) is a partial isometry with initial projection \(\operatorname{diag}(f,\ldots,f)\).
It identifies \(B'_e\otimes h^2\) on this initial projection with \(z_e\) on the final projection, leaving zero outside.
Thus the kernel of \(B_e=z_e^* z_e\) is common to the family, and the rank is \(R=\rho r\in(0,1)\) since \(r\le s<4^s\).
The positive singular measures before squaring multiply by the tensor product law with summed trace.
This gives
\[
       \mathcal P(B_e)
           =2\rho\mathcal P(B'_e)+4r\mathcal P(h),\qquad
       D_0=4\rho m\mathcal P(a)+4r\mathcal P(h),\quad c=2\rho ,
\]
proving (1).
The same tensor comparison sends singular values up to \(2^{1-N}\) to values of the square at most \(\|h\|^4 2^{2-2N}<e^{-N}\) for all sufficiently large \(N\).
Their punctured mass is multiplied by at least \(\rho\).
Use (8) and \(N q\ge1/2\) to prove (2), for example with \(c_1=\rho/(8\exp(1))\).

All the groups used are finitely generated, amenable and torsion-free by their descriptions via direct sums, direct products and extensions, with finitely many lamp orbits.
Neither the number of coefficients nor their formal absolute sum depends on the array or on \(e\).
Ordinary binary expansions now give the interval assertion.
For the comparison with \(\epsilon_n\), in one array take a single \(j_l\) at each \(l\), strictly increasing and making \(\epsilon_{2^{j_l+2}}<2^{-2l-1}\).
Then \(N=2^{j_l+2}\) in (2), which proves the assertion.

### Coding the halting set

Fix \(X\ge_T W_K\) and use arrays of the first enumeration stages as in the statement, from a uniform list of programs with oracle \(X\).
Take stages starting at zero, using a fixed computable simulation.
Membership in the array is decidable in \(X\) by bounded simulation.
In the unused coordinates of (5) take \((-1,i,0)\in\mathcal E\) for \(i\ge0\) exactly when \(i\in X\), and set all other unused entries to zero.
Then \(W_J\le_T X\) by the finite array operations, the lamp normal forms and \(W_K\le_T X\).
Conversely (5) reads \(X\) by nonidentity of commutators.
Thus \(W_J\equiv_T X\).
The index only enters by \(w^e\), so the words are effective in the fixed marking.

The difference from the empty-set logarithm is a fixed computable nonzero multiple of the binary sum in (1).
The set computes the sum by the geometric tail.
For a nondyadic value, arbitrarily accurate approximations recover each digit by strict comparison, and both expansions of a dyadic number are computable.
This proves the individual difference assertion and the degree statement with \(D_0\) given.

To prove (3) without this last oracle assumption, \(D_0\) admits decreasing rational upper approximations relative to \(X\).
Indeed the ranks of \(a,h\) are known.
Approximate the continuous truncations \(\log\max(\delta,s)\) on singular values by polynomials in \(s^2\) on a known compact interval, subtracting the known kernel contribution.
Uniform approximation with an error bound follows, for instance, by using \(\frac12\log(s^2+\delta^2)\) instead, expanding about an upper bound for \(s^2+\delta^2\) with the geometric tail bound.
These alternative regularizations decrease to the same integral on the positive spectrum after the exact kernel correction.
Polynomial traces use just the word problem.
Taking running minima of rational upper estimates gives the asserted approximations.

The second summand of (1) is also upper semicomputable in \(X\) by the enumeration.
The sum is thus computable in \(X'\), which decides whether a rational upper approximation ever crosses a given rational threshold.
Given the sum and \(X\), either summand is computable by approximating both from above until their combined excess is small, using lower approximations to the given sum.
For \(S_e=X'\) this recovers the binary digits and proves (3).
Finally choose a computable fixed large integer \(J_*\) for which (2) applies whenever \(j\ge J_*\) is the first enumeration stage, hard-coding it if necessary.
On input \(l\) choose \(k\) with \(2^{-k}<c_1 2^{-l}\).
If the rate gives cutoff \(M\), any first stage \(j\ge J_*\) must have \(2^{j+2}<M\) by (2).
It therefore suffices to simulate finitely many stages with \(X\), deciding membership in \(X'\).

If A0002 holds, every nonzero scalar on each of the groups is injective by [C2189, the amenable argument](Yin_C_A2189_v1.md#the-scalar-case) using density of finite solutions.
The three restricted assertions follow, and under failure (1)–(3) contradict all three.
This completes the proof.

## Current assessment

[Selected decision](#decision-reviewed-common-kernel-determinants)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-28T12:57 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact interval, common kernel, tail comparison, oracle upper and lower bounds, differences and three equivalences. |
| argument | [Argument](#argument) | Array, cut shift, graph determinant, common singular kernel, scalar compression and computational assertions. |
| dependency | [C1402](Yin_C_A1402_v1.md#decision-reviewed-scalar-windows) | One amenable group with the required scalar squares under failure, and orthogonal positions. |
| dependency | [C2196](Yin_C_A2196_v1.md#decision-reviewed-ineffective-decay) | Weighted return operation on fair bits. |
| dependency | [C395](Yin_C_A0395_v1.md#decision-reviewed-powers) | Solvable array law in one fewer coordinate. |
| dependency | [C1093](Yin_C_A1093_v1.md#decision-reviewed-universal-tails) | Summed interval trace and punctured spectrum through a graph. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Ring and product rule with finite positive logarithm in matrix and finite tracial corners. |
| dependency | [C1753](Yin_C_A1753_v1.md#decision-reviewed-sparse-difference) | Shear and graph determinant method. |
| dependency | [C2189](Yin_C_A2189_v1.md#decision-reviewed-two-letters) | Injectivity of nonzero scalars under A0002. |
| support | [C1235](Yin_C_A1235_v1.md#decision-reviewed-coded-periods) | Comparison only with the binary coding using torsion. |

### Decision reviewed-common-kernel-determinants

| Field | Value |
| --- | --- |
| date | 2026-12-28T13:05 |
| status | proved |
| reason | I accept the proof and the independent review. The added singular pivots have fixed discarded summands, and rotation identifies the whole scalar kernel on a common corner. The two upper approximations recover each summand from the sum without a computability hypothesis on the offset. The construction assumes failure of A0002. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact interval, common kernel, tail comparison, oracle upper and lower bounds, differences and three equivalences. |
| argument | [Argument](#argument) | Array, cut shift, graph determinant, common singular kernel, scalar compression and computational assertions. |
| dependency | [C1402](Yin_C_A1402_v1.md#decision-reviewed-scalar-windows) | One amenable group with the required scalar squares under failure, and orthogonal positions. |
| dependency | [C2196](Yin_C_A2196_v1.md#decision-reviewed-ineffective-decay) | Weighted return operation on fair bits. |
| dependency | [C395](Yin_C_A0395_v1.md#decision-reviewed-powers) | Solvable array law in one fewer coordinate. |
| dependency | [C1093](Yin_C_A1093_v1.md#decision-reviewed-universal-tails) | Summed interval trace and punctured spectrum through a graph. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Ring and product rule with finite positive logarithm in matrix and finite tracial corners. |
| dependency | [C1753](Yin_C_A1753_v1.md#decision-reviewed-sparse-difference) | Shear and graph determinant method. |
| dependency | [C2189](Yin_C_A2189_v1.md#decision-reviewed-two-letters) | Injectivity of nonzero scalars under A0002. |
| support | [C1235](Yin_C_A1235_v1.md#decision-reviewed-coded-periods) | Comparison only with the binary coding using torsion. |
| review | [R2162](../audits/reviews/Yin_R_A2162_v1.md#finding) | Independent check of the full statement and argument and the uses of the declared inputs. |
