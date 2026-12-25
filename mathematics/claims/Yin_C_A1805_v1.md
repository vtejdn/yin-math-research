---
author: Yin
---

# Exact comparisons for spectral distribution functions over free groups

For a selfadjoint free group rational matrix, the trace of the positive spectral projection is an angle divided by \(\pi\).
Exponentiating with an appropriate imaginary factor gives a semialgebraic function, with a choice of scale that retains the full trace.
This gives a finite family of polynomial sign tests comparing all spectral distribution functions with arbitrary thresholds and masses.

I obtained the result on 24 December 2026 UTC along [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).
I use [C1744 (3)](Yin_C_A1744_v1.md#an-actual-determinant), keeping the phases of its separate determinants.
The size of the rational expression may be arbitrary and the evaluated operators can be unbounded.

## Statement

Take a square selfadjoint rational matrix \(H\) of size \(n\) over a free group algebra as in [C1744](Yin_C_A1744_v1.md#statement), using the summed group trace \(\mathrm t\).
Use the real and imaginary parts of the complex coefficients as parameters and require each two-sided inverse in the expression to exist in the regular affiliated ring.
For a fixed integer \(b>n\), the quantity
\[
           \exp\left(\frac{i\pi}{b}\,\mathrm t\mathbf1_{(x,\infty)}(H)\right)
                                                                         \tag{1}
\]
is effectively semialgebraic over the rationals on the selfadjoint domain, jointly in the parameters and \(x\in\mathbb R\).
The same holds for any choice of closed or open half-line with endpoint \(x\), and for the singular law of a rectangular rational matrix with \(n\) columns.
In particular comparison of a half-line mass with \(a\in[0,n]\) uses only a fixed finite system of polynomial sign tests in the parameters, \(x\) and \(\cos(\pi a/b)\).
For algebraic inputs and a rational comparison mass this comparison is decidable.

## Argument

### Recovering the argument for an affine matrix

Start with a bounded selfadjoint \(m\)-square matrix \(A\) supported on the identity and the signed letters of the free group of rank \(d\).
Here \(b\) may be any positive integer.
Take \(z=i y\), \(y>0\), and the blocks \(K_j,D\) of [C1744 (2)–(3)](Yin_C_A1744_v1.md#selection-in-the-upper-half-plane).
Each has imaginary part at least \(y I\), since the off-diagonal blocks of \(K_j\) are adjoints and its two diagonal blocks have that property.
All their eigenvalues lie in the open upper half-plane.
For such a matrix \(M\), let \(S(M)\) be the sum of the arguments in \((0,\pi)\) of its eigenvalues with multiplicity.
Then
\[
         \int\arg(i y-v)\,d\mu_A(v)
                    =\sum_{j=1}^d S(K_j)-(2d-1)S(D).                \tag{2}
\]
Equation (3) of C1744 gives equality modulo \(2\pi\).
Both sides are continuous in \(y>0\), since the roots of a monic polynomial vary continuously as a multiset and the resolvent blocks are continuous.
As \(y\to\infty\), \(D/(iy)\) and \(K_j/(iy)\) tend to the identities by the resolvent bounds in (2) of C1744.
Thus the right side tends to \((2md-(2d-1)m)\pi/2=m\pi/2\), the limit on the left by bounded convergence.
This fixes the multiple of \(2\pi\) to be zero, including for \(d=0\).

For each block \(\exp(i S(M)/b)\) is effectively semialgebraic.
Quantify a list of roots by equality of the factored characteristic polynomial, and for each root \(\lambda\) take the unique \(b\)-th root of \(\lambda/|\lambda|\) with argument in \((0,\pi/b)\).
This sector is described by real linear inequalities with algebraic constants, using the upper half-plane for \(b=1\).
The product of the selected roots is independent of the listing.
Use [real elimination](../audits/literature/Cos00/readme.md#elimination-with-rational-coefficients), with algebraic constants specified by rational polynomials and isolating intervals, and the semialgebraic selection in C1744.
Multiplication and division according to (2) give the exponential of \(i/b\) times the left side.

As \(y\downarrow0\), the left side of (2) tends by bounded convergence to
\[
           \pi\left(\mathrm t\mathbf1_{(0,\infty)}(A)
                         +\tfrac12\mathrm t\mathbf1_{\{0\}}(A)\right).
\]
The limit of the exponential is again semialgebraic by its quantified limit definition.
The mass at zero is \(m\) minus the rank, effectively semialgebraic and integer by [C1744](Yin_C_A1744_v1.md#rank-and-the-omitted-zero-determinant).
Removing its half contribution therefore requires only a finite choice of roots of unity.
We have obtained (1) at zero for any affine matrix size \(m\), with the original integer \(b\) even if \(b\le m\).

### Congruence in the affiliated ring

Write \(i_+(X)=\mathrm t\mathbf1_{(0,\infty)}(X)\) for any selfadjoint affiliated matrix.
We use
\[
                        i_+(S^*XS)=i_+(X)                             \tag{3}
\]
for an affiliated invertible square matrix \(S\).
Here products and sums are those of the affiliated ring.
For a proof let \(Y=S^*XS\).
Let \(p\) be the spectral projection of \(Y\) on \([1/L,L]\) and \(q=\mathbf1_{(-\infty,0]}(X)\).
If \(\mathrm t(p)>\mathrm t(1-q)\), the map \((1-q)S p\) has nonzero kernel inside \(p\) by polar decomposition, with projection \(e\le p\).
Thus \(S e=q S e\) in the ring.
We get
\[
            eYe=(S e)^* qXq(S e)\le0,\qquad eYe\ge e/L,
\]
a contradiction.
The first inequality follows by factoring \(-qXq\) as the square of a selfadjoint affiliated matrix, and the second by compression of the bounded positive restriction on \(p\).
Let \(L\) increase and apply the result also to \(S^{-1}\) to prove (3).

### A selfadjoint affine border

The domain of the rational matrix and the condition \(H=H^*\) are semialgebraic by [C1744](Yin_C_A1744_v1.md#statement), testing the rank of the difference for the latter.
Use \(H-xI=B-U W^{-1}V\) with all blocks affine in the signed letters, \(W\) of size \(l\) invertible in the affiliated ring.
Indeed the [linear system construction of C833](Yin_C_A0833_v1.md#free-ranks-and-substitutions) takes one auxiliary variable at each successive letter multiplication for a group word, retains all auxiliary equations in sums and products and exchanges input and output by adding the output equation in an inversion.
One may take the adjoint border for adjoints.
This uses only polynomial operations on the real parameters and gives invertibility of the auxiliary system on the indicated domain.

Set
\[
        L=\begin{pmatrix}0&W\\W^*&0\end{pmatrix},\qquad
        C=2^{-1/2}\begin{pmatrix}V^*& U\end{pmatrix},\qquad
        A=\begin{pmatrix}L&C^*\\ C&(B+B^*)/2\end{pmatrix}.
\]
The Schur complement of \(L\) is \(H-xI\), since \(CL^{-1}C^*\) is the selfadjoint part of \(U W^{-1}V\).
Block triangular elimination is a congruence by an affiliated invertible shear.
Also \(L\) has zero kernel and is unitarily conjugate to \(-L\) by a diagonal sign, giving \(i_+(L)=l\).
Thus (3) gives
\[
                     \mathrm t\mathbf1_{(x,\infty)}(H)=i_+(A)-l .
\]
This reduces (1) to the affine result with a root of unity factor.
An empty pivot is allowed.

Finally use negation and subtraction from total mass for the other half-lines.
For singular laws apply the result to the positive Gram matrix at \(x^2\) for \(x\ge0\), using support on the nonnegative axis for \(x<0\).
Since \(b>n\), the real part in (1) is strictly decreasing as a function of the mass in \([0,n]\).
This proves the comparison assertion and gives decidability for algebraic inputs and rational masses by real elimination.

## Current assessment

[Selected decision](#decision-reviewed-spectral-phase)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T23:55 |
| status | open |
| reason | The choice of argument, trace conventions, selfadjoint border and effective comparison await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Semialgebraic phases for half-line masses of free group rational matrices and exact comparisons with prescribed masses. |
| argument | [Argument](#argument) | Remove the phase ambiguity at infinity in the tree determinant and reduce the general case by inertia under affiliated congruence. |
| dependency | [C1744](Yin_C_A1744_v1.md#decision-reviewed-exact-determinants) | The physical branch and formula (3) for an affine matrix, domain tests and integer ranks. |
| dependency | [C833](Yin_C_A0833_v1.md#decision-reviewed-free-pair) | Linear systems for expressions with invertible auxiliary pivot. |
| dependency | [Cos00](../audits/literature/Cos00/readme.md#elimination-with-rational-coefficients) | Effective elimination of quantified real formulas with algebraic constants specified by rational tests. |

### Decision reviewed-spectral-phase

| Field | Value |
| --- | --- |
| date | 2026-12-24T23:58 |
| status | proved |
| reason | I accept the proof. The separate block phases agree with the spectral argument at infinity, and the affiliated congruence preserves positive mass before the explicit pivot correction. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Semialgebraic phases for half-line masses of free group rational matrices and exact comparisons with prescribed masses. |
| argument | [Argument](#argument) | Remove the phase ambiguity at infinity in the tree determinant and reduce the general case by inertia under affiliated congruence. |
| dependency | [C1744](Yin_C_A1744_v1.md#decision-reviewed-exact-determinants) | The physical branch and formula (3) for an affine matrix, domain tests and integer ranks. |
| dependency | [C833](Yin_C_A0833_v1.md#decision-reviewed-free-pair) | Linear systems for expressions with invertible auxiliary pivot. |
| dependency | [Cos00](../audits/literature/Cos00/readme.md#elimination-with-rational-coefficients) | Effective elimination of quantified real formulas with algebraic constants specified by rational tests. |
| review | [R1768](../audits/reviews/Yin_R_A1768_v1.md#finding) | Independent inspection of the exact phase, branch choice, endpoint atoms, inertia and comparison across the whole rational domain. |
