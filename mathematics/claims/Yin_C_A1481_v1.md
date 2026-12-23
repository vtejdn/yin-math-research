---
author: Yin
---
# A Chebyshev test for all finite sets on the line

For one fixed three-term operator the possible failure of uncut logarithmic convergence can be read from a list of self-adjoint specializations.
Over the trivial subgroup the criterion measures exponential approximation of one angle by rational multiples of \(\pi\).
It gives real examples with a gap in which a vanishing fraction of extra sites outside an interval produces any lower limit.
For algebraic scalars such failure is impossible.

I derived this test on 23 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It isolates a one-dimensional boundary mechanism in [C1478](Yin_C_A1478_v1.md#two-adjacent-levels).
The real examples illustrate the role of coefficients in the section question.

## Statement

### A self-adjoint coefficient

Let \(K\) be a discrete group, \(A=A^*\in M_d(\mathcal N(K))\) bounded, and \(\nu\) its trace distribution with the matrix trace summed over the diagonal.
For \(q\ge2\) let
\[
           E_q=\{2\cos(\pi j/q):1\le j<q,\ \gcd(j,q)=1\}.
\]
Suppose
\[
                           \sum_{q\ge2}\nu(E_q)\log q<\infty.       \tag{1}
\]
In particular finitely many atoms suffice.
This holds for \(A\) over \(\mathbb CK\) when the complex matrix ranks on \(K\) have a common finite denominator, since every nonzero eigenprojection trace is then bounded below by the reciprocal denominator.

Use \(G=K\times\mathbb Z\), central generator \(z\) of the second factor and
\[
     B=z\big((z^3+z^{-3})I_d-A\big),\qquad
     X=\binom{I_d}{B},\qquad \gamma=\mathcal P_G(X).
\]
Here \(\mathcal P\) integrates \(\log\) over the positive singular values omitting the kernel.
In particular \(X^*X\ge I_d\) and \(0\le\gamma<\infty\).
Let \(Y_P\) denote the whole row section of \(X\) on a finite nonempty \(P\subset\mathbb Z\) with all reached columns over \(K\), as in [C1474 (1)](Yin_C_A1474_v1.md#a-whole-row-section).
Define the monic Chebyshev polynomials of the second kind in the scaled variable by
\[
          D_0(x)=1,\quad D_1(x)=x,\quad
          D_{n+1}(x)=xD_n(x)-D_{n-1}(x).
\]
The following conditions are equivalent.

1. Along all increasing exhaustive Følner sequences of \(P\) one has \(\mathcal P_K(Y_P)/|P|\to\gamma\).
2. The same holds along every Følner sequence.
3. For some finite constant \(C\), for every \(n\ge1\),
   \[
         \sum_{j=1}^n\mathcal P_K
            \left(A-2\cos\frac{\pi j}{n+1}\,I_d\right)\ge-Cn .        \tag{2}
   \]
4. For some finite constant \(C'\), for every \(n\ge1\),
   \[
                            \mathcal P_K(D_n(A))\ge-C'n .            \tag{3}
   \]

If a condition fails, an increasing exhaustive Følner sequence gives limit \(-\infty\).
If in addition all terms in (2) are finite then every limit in \([-\infty,\gamma]\) is achieved by such sequences with finite logarithmic integral at every stage.
No larger limit is possible.

### Ordinary compressions

For \(d=1\), \(K=1\) and \(A=2\cos\theta\) with \(0<\theta<\pi\), the criterion becomes
\[
       \sup_{\substack{m\ge1\\ \sin(m\theta)\ne0}}
                     \frac{-\log|\sin(m\theta)|}{m}<\infty.          \tag{4}
\]
Every algebraic \(A\) in this range satisfies the criterion.
For any prescribed nondecreasing function \(f:\mathbb N\to[1,\infty)\) tending to infinity, there is a dense set of \(A\) in \((-2,2)\) for which **every** limit in \([-\infty,\gamma]\) is achieved with \(P\) consisting of an interval and at most \(f(|P|)\) additional sites, also \(o(|P|)\) in number.
The sets may be increasing and exhaustive.
For these examples \(XX^*\) is a positive two-by-two matrix over \(\mathbb R\mathbb Z\) with spectrum in \(\{0\}\cup[1,\infty)\).
Its ordinary principal compressions on these sites give all limits in \([-\infty,2\gamma]\).
The example does not give integral coefficients.

## Argument

### Tridiagonal determinants

The \(n\)-site tridiagonal matrix with diagonal \(x\) and adjacent entries \(-1\) has determinant \(D_n(x)\) by expansion at an end.
For the corresponding block matrix with diagonal \(A\), the normalized sine vectors with entries proportional to \(\sin(\pi j l/(n+1))\), \(1\le l\le n\), diagonalize the scalar adjacency matrix.
Indeed the sine addition law gives the distinct eigenvalues \(2\cos(\pi j/(n+1))\) with zero endpoint values.
The logarithmic integral of the block matrix is therefore the sum in (2).

The identity \(D_n(2\cos\theta)=\sin((n+1)\theta)/\sin\theta\) follows from the recurrence.
The roots in (2) are distinct.
At every point off these roots the logarithm of \(|D_n|\) is the sum of the \(n\) scalar logarithms.
At a root \(\lambda=2\cos\theta\) the sum omitting zero is instead \(\log|D_n'(\lambda)|\), where
\[
                      |D_n'(\lambda)|=\frac{n+1}{2\sin^2\theta}.
\]
This lies between \(1\) and \((n+1)^3\), using \(\sin(\pi/(n+1))\ge 2/(n+1)\).
The difference between the sum in (2) and \(\mathcal P_K(D_n(A))\) is thus a nonnegative correction at most \(3d\log(n+1)\), also as an additive identity for infinite negative integrals.
This proves the equivalence of (2) and (3).
Since \(\|D_n(A)\|\le(\|A\|+2)^n\) by the recurrence, (3) implies
\[
             \int\log^- |D_n(x)|\,d\nu(x)\le C_0 n,                 \tag{5}
\]
where \(\log^-0=0\) and \(\log^- t=\max(0,-\log t)\) for \(t>0\).

### Arbitrary submatrices of the line

Take any finite sets of rows and columns in the integer line with scalar entries \(x\) on the diagonal and \(-1\) between neighbors.
Every square minor is either zero identically or, up to sign, a product of \(D_l(x)\) whose lengths \(l\) sum to at most the size of the minor.
To see this, order both lists increasingly.
If their first entries are different then the smaller index has at most one possible partner, so expand there, obtaining zero or removing a factor \(-1\).
Otherwise take the longest common initial run of consecutive integers.
The corresponding square principal block contributes \(D_l\).
At its end at least one of the two remaining lists skips the next integer or is empty, so one of the two off-diagonal blocks vanishes.
Continue on the remaining lists, with the empty determinant equal to one.

Replace \(x\) by \(A\) in this rectangular matrix, using identity blocks for the constant entries.
By the spectral calculus of the single operator \(A\), the logarithmic integral is the integral against \(\nu\) of the scalar matrix logarithmic integral.
Indeed the formula first holds for polynomial traces on the Gram matrix and hence for bounded Borel functions by approximation, followed by truncation for the logarithm omitting zero.

Let \(r\) be the largest size of a minor that is not identically zero and fix one such minor.
Off \(\bigcup_q E_q\) this minor is nonzero and the matrix has rank \(r\).
The product of its positive singular values dominates the absolute value of this minor by Cauchy–Binet.
Thus on this part of the spectrum the negative contribution to the signed logarithmic integral is at most \(C_0 r\) by (5).
For \(x=2\cos(\pi j/q)\in E_q\) use any nonzero minor of the actual rank.
Every nonzero factor \(D_l(x)\) has absolute value at least \(\sin(\pi/q)\ge 2/q\).
This gives a lower bound \(-r\log q\) on the scalar logarithmic integral, including rank zero.
By (1) the full integral is at least \(-C_1 r\).
The block matrix has norm at most \(\|A\|+2\).
Consequently its negative logarithmic integral is bounded by a constant times the smaller of the two site counts.

### The exterior block

The upper limit of \(\mathcal P_K(Y_P)/|P|\) on any Følner sequence is at most \(\gamma\).
Indeed the rank of \(X\) is \(d\), so the reached column count and [C1477](Yin_C_A1477_v1.md#the-limit-at-the-predicted-rank) give excess rank \(o(|P|)\) and convergence of the normalized integral on the largest \(d|P|\) units of mass.
The positive part of the logarithm on the excess mass is bounded by the mass times \(\log\|X\|\).

Order the column sites by taking \(P\) first.
Then
\[
           Y_P=\begin{pmatrix} I&0\\ B_{P,P}&C_P\end{pmatrix},
                        \qquad C_P=B_{P,\mathbb Z\setminus P},
\]
deleting irrelevant zero columns.
Multiplication on the left by a triangular matrix with identity diagonal removes \(B_{P,P}\).
The multiplier and its inverse have norm bounded by a fixed \(M\ge1\).
Thus the ranks are unchanged and the positive singular values in decreasing order change by factors between \(1/M\) and \(M\), by the product tail inequality in [C1311](Yin_C_A1311_v1.md#elementary-comparisons-and-minimality).
This includes a comparison of signed logarithmic integrals up to the rank times \(\log M\), with simultaneous divergence if one integral is infinite.

The rows in residue class \(r\bmod 3\) see only columns in class \(r+1\bmod 3\).
Writing those sites as \(3i+r\) and \(3j+r+1\) gives exactly a submatrix of the preceding tridiagonal matrix, up to sign.
Only \(o(|P|)\) column sites lie outside \(P\) along a Følner sequence.
Under (3) the negative logarithmic integral of \(C_P\) is therefore \(o(|P|)\).
The bottom positive mass of \(Y_P\) beyond \(d|P|\) is the rank of \(C_P\).
On that much mass the diagonalized section loses at most \(L_-(C_P)\), since the identity has no negative logarithm.
Undoing the triangular operation costs at most this mass times \(\log M\).
This gives convergence on every Følner sequence by C1477, proving sufficiency.

For intervals of length at least six, convergence as length increases holds without (3).
The two exterior columns on the left are reached from the first two sites by displacement \(-2\).
The four on the right are reached from the last four sites by displacement \(4\), with just one further possible entry from displacement \(1\).
After zero rows are removed the two blocks are triangular with identity diagonals and uniformly bounded inverses.
The same comparison proves the assertion and gives finite logarithms on these intervals.

### A set detecting each specialization sum

For \(n\ge1\), put
\[
         R=\{3i:1\le i\le n\},\quad
         U=\{1,3(n+1)+1\},\quad F_n=R\cup U .
\]
In \(C_{F_n}\) the rows in \(R\) see the exterior sites \(3j+1\) for \(1\le j\le n\), with the two extra ends filled by \(U\).
Include zero columns in this list if necessary.
This gives the entire \(n\)-site tridiagonal matrix up to sign.
The rows in \(U\) see disjoint residue class \(2\) from the first block and have row Gram matrix at least the identity, since each has its own outermost identity column.
Thus if \(J_n=\mathcal P_K(Y_{F_n})\), the difference from the sum in (2) is bounded by \(O(n+1)\) when finite, with simultaneous divergence to \(-\infty\) otherwise.

If one sum is \(-\infty\), include a translate of that fixed set alongside an interval of increasing length, sufficiently far away that no columns are shared.
The section is a direct sum, with value \(-\infty\).
At each stage the interval may include the whole preceding choice and an increasing centered interval, giving an increasing exhaustive Følner sequence.

Otherwise, failure of (2) gives arbitrarily large \(n\) with \(-J_n/(n+2)\to\infty\) along a subsequence.
Combine a translate of \(F_n\) with a separated interval of length \(m\).
For a finite target \(a<\gamma\), choose \(m\) within one of \(-J_n/(\gamma-a)\).
For target \(-\infty\), take \(m\) within one of \(\sqrt{(n+2)|J_n|}\).
In both cases \(m/(n+2)\to\infty\).
The interval contributes \(m(\gamma+o(1))\), so the sum divided by \(m+n+2\) tends to the chosen value.
The target \(\gamma\) uses the intervals alone.
Passing to a subsequence permits centered intervals containing each entire preceding set, and the added sites are a vanishing fraction, proving the Følner assertion and necessity of (2).

### Scalar coefficients

The sine identity gives (4), with exact zeros omitted in (3).
For algebraic \(A\), choose a positive integer \(c\) with \(cA\) an algebraic integer.
Then \(c^nD_n(A)\) is an algebraic integer in a fixed number field, and all its conjugates have size at most \(H^n\) for a fixed \(H\) by the recurrence.
When nonzero its field norm has absolute value at least one.
Thus \(\log|D_n(A)|\ge-O(n)\) whenever this value is defined.

Finally choose integers \(h_n\ge(n+2)^2\) with \(f(h_n)\ge n+2\).
In any open subinterval of \((0,\pi)\) there is an irrational multiple \(\theta\) of \(\pi\) satisfying
\[
                       |\sin((n+1)\theta)|<e^{-h_n^2}
\]
for infinitely many \(n\).
Indeed the zeros of these functions for arbitrarily large \(n\) are dense together.
Choose nested closed subintervals of positive length inside the required open sets at successively increasing indices, excluding the next rational multiple of \(\pi\) at each step.
For such \(\theta\), \(J_n\le-h_n^2+O_\theta(n+1)\) along the selected indices by the sine identity and the finite comparison above.
For any finite target below \(\gamma\) the interval length already chosen is eventually at least \(h_n\).
For target \(-\infty\) take length \(h_n\) itself.
Hence \(n+2\le f(|P|)\) and \((n+2)/|P|\to0\).
The continuous strictly monotone change \(A=2\cos\theta\) preserves the asserted density.
The compression of \(XX^*\) is \(Y_P Y_P^*\), which doubles the logarithmic integral, and the global gap follows by polar decomposition.

## Current assessment

[Selected decision](#decision-reviewed-chebyshev-sections)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T21:12 |
| status | open |
| reason | The operator coefficient estimates, the finite sets and the scalar examples await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The exact criterion for a three-term operator on the line under an atomic summability condition, all attainable lower limits in the finite case and scalar arithmetic examples. |
| argument | [Argument](#argument) | Factor every line minor into continuants, integrate the logarithmic estimates, isolate the specialization sum on two residue classes and prescribe the rate of rational approximation. |
| dependency | [C1474](Yin_C_A1474_v1.md#decision-reviewed-scaled-sections) | Coset row and column coordinates over a normal subgroup. |
| dependency | [C1477](Yin_C_A1477_v1.md#decision-reviewed-sharp-sections) | Convergence at the predicted mass and the criterion on the excess mass. |
| dependency | [C1311](Yin_C_A1311_v1.md#decision-reviewed-coset-minimality) | Singular value bounds under multiplication by a bounded invertible matrix. |
| support | [C1478](Yin_C_A1478_v1.md#decision-reviewed-prescribed-section-limits) | The construction with a separate set of filled columns and the dilution idea. |

### Decision reviewed-chebyshev-sections

| Field | Value |
| --- | --- |
| date | 2026-12-23T21:16 |
| status | proved |
| reason | I accept the proof. The continuants control every line minor, and the isolated block gives necessity with the claimed endpoint and atom conventions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The exact criterion for a three-term operator on the line under an atomic summability condition, all attainable lower limits in the finite case and scalar arithmetic examples. |
| argument | [Argument](#argument) | Factor every line minor into continuants, integrate the logarithmic estimates, isolate the specialization sum on two residue classes and prescribe the rate of rational approximation. |
| dependency | [C1474](Yin_C_A1474_v1.md#decision-reviewed-scaled-sections) | Coset row and column coordinates over a normal subgroup. |
| dependency | [C1477](Yin_C_A1477_v1.md#decision-reviewed-sharp-sections) | Convergence at the predicted mass and the criterion on the excess mass. |
| dependency | [C1311](Yin_C_A1311_v1.md#decision-reviewed-coset-minimality) | Singular value bounds under multiplication by a bounded invertible matrix. |
| support | [C1478](Yin_C_A1478_v1.md#decision-reviewed-prescribed-section-limits) | The construction with a separate set of filled columns and the dilution idea. |
| review | [R1438](../audits/reviews/Yin_R_A1438_v1.md#finding) | Independent inspection of the full criterion, operator coefficients, prescribed limits, scalar arithmetic and normalizations. |
