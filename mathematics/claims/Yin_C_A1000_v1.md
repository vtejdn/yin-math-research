---
author: Yin
---

# Two scalar tests for all independent substitutions in a rectangular pencil

In a pencil \(A-zB\) replace the scalars \(1,z\) by any pair of rectangular affiliated matrices in an independent tracial algebra.
The resulting rank depends only on the two individual ranks on the two-arrow algebra.
We give the precise calculation and a uniform bound that uses two fixed matrices on the first input and its opposite.
The error estimate has sharp exponents in both directions.

## Statement

### All independent pairs

Let \(M,N\) have faithful normal tracial states, with bounded central weights \(h,k\) of norm at most one.
On finite matrices use summed traces and write \(\nu_h\) for the kernel trace weighted by \(h\).
Take
\[
 X=(A,B)\in M_{a,b}(L^0(M))^2,\quad
 Y=(E,F)\in M_{p,q}(L^0(N))^2,\qquad
          a,b\ge1,\quad p\ge0,\quad q\ge1 .
\]
Use the spatial tensor product with product trace and put
\[
            \beta_{h,k}(X,Y)=
                      \nu_{h\otimes k}(A\otimes E-B\otimes F).
\]
At unit weights this number is determined by the four sizes and the two normalized Sylvester matrix ranks on the complex two-arrow algebra given separately by \(X,Y\).
The weighted calculation below uses their weighted matrix ranks and the two weight masses.
No boundedness, adjoint data on the arrows, information on their individual singular values, or joint realization of the two inputs is required.

For \(n=a+b\) take the two square matrices of size \(n^2\)
\[
      F^+(X)=\delta\oplus\partial,\qquad
      F^-(X)=\begin{pmatrix}\delta&0\\-I&\partial\end{pmatrix},       \tag{1}
\]
where \(\delta,\partial\) are the [two-arrow equations of C997](Yin_C_A0997_v1.md#two-representations) for \(X\) against itself, over \(M\bar\otimes M^{\rm op}\).
Each entry is zero, a signed identity, or a signed entry of \(A,B\) in **one** copy.
For \(h'=h\otimes(h^*)^{\rm op}\) let
\[
                       D=\nu_{h'}(F^+)-\nu_{h'}(F^-).
\]
It is nonnegative and real.
Define
\[
           \Theta=\sup_{N,p,q,E,F,k}\frac{|\beta_{h,k}(X,Y)|}{q},
\]
with exactly the scope above.
If \(\tau_M(h)=0\), then
\[
                     \frac{D}{3n}\le\Theta\le 3(nD)^{1/3}.           \tag{2}
\]
Both powers of \(D\) in (2) are sharp even at \(a=b=1\) for finite-dimensional \(M\).
The supremum is unchanged if one tests only pairs of ordinary finite complex matrices with scalar weight one.

Without any restriction on \(\tau_M(h)\) the upper bound in (2) still holds on the family \(p=q,\ E=I_q\).
In particular for arbitrary central contractions
\[
               \sup_{z\in\mathbb C}|\nu_h(A-zB)|\le 3(nD)^{1/3}.    \tag{3}
\]
A zero left side in (3) alone need not force \(D=0\).

### The calculation on blocks

Use the finite multiplicities of [C997](Yin_C_A0997_v1.md#two-representations), without dividing by \(n\).
For \(j\ge0\), \(l\ge1\), write
\[
 \begin{array}{ll}
 R_j=([0\ I_j],[I_j\ 0]), & L_j=R_j^{\mathsf T},\\
 C_{\lambda,l}=(J_l(\lambda),I_l)\quad(\lambda\in\mathbb C),&
 C_{\infty,l}=(I_l,J_l(0)).
 \end{array}
\]
Transposition acts on each arrow.
Denote the corresponding \(m_C^h(X)\) by \(r_j,s_j,t_{\lambda,l}\) and put \(r=\sum_{j\ge0}r_j\).
Let \(f(Y)\) denote the value of \(\beta_{h,1}(X,Y)\) for a finite complex pair, allowing zero input width with value zero.
If \(C^{\rm sw}\) denotes interchange of the arrows, then
\[
 \begin{split}
 f(C_{\lambda,i}^{\rm sw}) &= i r+\sum_{l\ge1}\min(i,l)t_{\lambda,l}
                                  &&(\lambda\in\mathbb C\cup\{\infty\}),\\
 f(L_i) &= \sum_{j<i}(i-j)r_j,\\
 f(R_i) &= \big((i+1)b-ia\big)\tau_M(h)+\sum_{j<i}(i-j)s_j .
 \end{split}                                                       \tag{4}
\]
These labels exhaust the finite indecomposables, with the regular ones listed in the swapped convention on the test side.
Let
\[
        u_k(Y)=q\,\tau_N(k)-\sum_{[C]} (\dim_{\mathbb C} C_0)m_C^k(Y)
\]
where \(C_0\) denotes the source.
For arbitrary \(Y\) the formula is
\[
                 \beta_{h,k}(X,Y)
                    =\sum_{[C]} f(C) m_C^k(Y)+r\,u_k(Y).             \tag{5}
\]
In particular the residual, regardless of its analytic law, is tested only by \(r\).

## Argument

### The finite labels and multiplicities

For the [classical Kronecker list](../audits/literature/FRS14/readme.md#yin), we give the short verification needed here.
The two-arrow labels and their duals are indecomposable by [C998](Yin_C_A0998_v1.md#reading-the-two-differences).
If a finite indecomposable has a polynomial kernel vector for \(A-tB\), its coefficients give a nonzero solution of [C998, (2)](Yin_C_A0998_v1.md#the-two-chain-computations) with last coordinate nonzero after discarding terminal zeros.
Thus some first difference for \(F_j\) is positive and the diagram is \(R_j\), by the weights in (4) there.
The dual argument for the transposed pair gives \(L_j\).
Otherwise both rational kernels vanish by clearing denominators, so the pair is square and has an invertible linear combination \(A-cB\).
Identifying the spaces by that combination gives \((I+cT,T)\).
The endomorphism \(T\) then has only one eigenvalue by indecomposability, since its generalized eigenspaces are common summands.
If \(T\) is invertible use \(B\) to identify the spaces.
The remaining matrix is a single Jordan block since any decomposition into invariant complementary subspaces would split the pair.
If \(T\) is singular then \(T\) is nilpotent, \(I+cT\) is invertible and identifying by \(A\) gives a single nilpotent block for the other arrow.
The nilpotent chain assertion also follows from [C453](Yin_C_A0453_v1.md#finite-root-modules-and-their-chains) over the scalars after subtracting the eigenvalue.
The labels are distinguished by sizes and by similarity of the remaining arrow when one is the identity.
Swapping preserves the set of regular classes and preserves each singular class by reversing bases.

With the above convention C997 gives
\[
 D=\sum_{[C]}|m_C^h(X)|^2,\qquad
                     \sum_{[C]}d_C |m_C^h(X)|\le n.                \tag{6}
\]
Indeed the multiplicities with \(h^*\) are conjugates and the absolute weighted multiplicities are bounded by the unweighted ones.
In (1) the two maps have opposite sizes \(2ab\) by \(a^2+b^2\) and \(a^2+b^2\) by \(2ab\).
The two terms of each intertwiner equation act on different vertex arrays.
The different arrows in the relations use different input arrays.
Thus there is no addition in any one entry.

The weights \(m_C^h(X)\) are determined by the individual weighted rank and mass.
For unit weight this follows from [C998, (1)](Yin_C_A0998_v1.md#the-rank-space) and the [identification in C997, (4)](Yin_C_A0997_v1.md#the-normalization-and-the-missing-mass).
More explicitly the finite weight in C990 is a linear combination of dimensions of projected equations.
Multiplying the normalized expression by \(n/d_C\) gives \(m_C(X)\).
Apply this formula on each central cut with the restricted trace, multiply back by the mass of the cut and then use linearity and bounded step approximation.
This gives the same formula on replacing every rank and scalar mass by its weighted value.
It applies identically to \(Y\) with its own total size.

### Evaluating a finite test

For fixed finite \(Y\) the nullity is \(bq\,\tau_M(h)\) minus the weighted rank of a matrix of linear combinations of the two arrows of \(X\).
Thus the decomposition of C998 in the first variable computes it by summing the values on the finite labels against their multiplicities and using the generic pair on the remaining mass.
Indeed on a finite label its normalized rank uses division by \(d_C\), canceled by the factor \(d_C\) in its weight on the unnormalized representation.
For the remaining part one uses the normalized generic rank times the remaining total mass.
This follows first at unit weight, then on central cuts and for \(h\) by the same step approximation and the mass bound (6).

For \(Y=C_{\lambda,i}^{\rm sw}\) at finite \(\lambda\), a right singular label \(R_j\) in the first variable contributes \(i\).
The \(j\) equations successively prescribe the next \(i\)-column in terms of the preceding one.
A left singular label contributes zero since the last equation forces its last column to vanish and the others follow in reverse order.
For a regular label \(C_{\mu,l}\) with \(\mu\ne\lambda\) the upper triangular blocks have invertible diagonal, and \(C_{\infty,l}\) gives identity minus a nilpotent.
For \(\mu=\lambda\) the kernel identifies with that of \((J_l(\mu)-\lambda I)^i\), of dimension \(\min(i,l)\), by solving the consecutive equations, reversing the \(i\) coordinates if necessary.
The generic pair contributes zero since \(I_i-t J_i(\lambda)\) has nonzero determinant over \(\mathbb C(t)\).
Interchanging both pairs changes only the sign of the test up to permutation of the two terms.
For the infinity test this uses \(C_{0,l}\) after interchange of the first pair and leaves the singular labels unchanged, giving the first formula.

For \(Y=L_i\), \(i\ge1\), the equations in reversed order are the full system (2) of C998 of index \(i-1\).
Over a right singular label \(R_j\) the kernel polynomials of degree at most \(i-1\) are the multiples of \((1,t,\ldots,t^j)^{\mathsf T}\), of dimension \(\max(0,i-j)\).
All other finite labels and the generic pair have no polynomial kernel, using a fresh indeterminate over the coefficient field.
The case \(i=0\) has no inputs.
For \(Y=R_i\) take the cokernel dimension first.
On each finite label this is the previous computation for the transposed pair and \(L_i\).
Transposition exchanges right and left singular labels, and gives no contribution from regular labels or the generic part.
Returning to nullity adds the weighted difference of input and output dimensions, proving (4).

### Passing to an arbitrary independent test

Apply [C999](Yin_C_A0999_v1.md#multiplicity-modules) to \(Y\) over \(L^0(N)\).
The test (5) is additive on its summands.
In fact the affiliated isomorphisms on the two vertices act on input and output in the tensor extension and commute with the first factor.
They preserve the weighted kernel dimensions by the central cut argument of C997.
A summand \(C\otimes H_C(Y)\) contributes precisely \(f(C)m_C^k(Y)\), by the product trace of the two projections.
The total absolute contribution from any tail is at most \(b\) times the unweighted source dimension of that tail, tending to zero by [C999, (3)](Yin_C_A0999_v1.md#multiplicity-modules).
This also justifies the use of completed sums in the tensor extension.

The residual has no finite multiplicities.
If it is nonzero, its two vertex dimensions are equal and every nonzero scalar linear combination of the two arrows is an isomorphism between the vertices.
Indeed it defines a normalized Sylvester rank on the path algebra by evaluating on the two projective modules and dividing by the total dimension.
This rank satisfies the axioms by the usual image dimensions, including the triangular inequality by projection to the second output.
The projected equations in the proof of [C997, (4)](Yin_C_A0997_v1.md#multiplicities-on-affiliated-columns) compute its weights without change, restricting each column to its vertex projection.
Hence [C998](Yin_C_A0998_v1.md#if-the-finite-weights-vanish) gives the two equal dimensions and saturation by each linear combination.
Faithfulness of the trace and the relative inverse on supports give the actual isomorphisms.

Identify the residual vertices by its first arrow.
We obtain a pair \((P,Z)\) on a corner \(P\) with \(Z-\lambda P\) invertible in that corner for every scalar \(\lambda\).
Its weighted dimension is \(u_k(Y)\) by the splitting at the source.
Apply [C993, (2)](Yin_C_A0993_v1.md#substitution-of-an-independent-tensor-variable) to \(A,-B\) as constant and linear terms, respectively, and the independent variable \(Z\), using the finite matrix corner with its normalized trace and then restoring the original trace.
The tensor difference in that formula has zero kernel by [C453, (1)](Yin_C_A0453_v1.md#statement), since \(Z\) has no eigenmodules.
The remaining coefficient is the minimum unweighted nullity of \(A-zB\) on each first-factor central cut, with its weight then applied.
By (4) at \(i=1\) the common generic value is \(r\).
Indeed outside the countable set of nonzero finite multiplicities all the extra terms vanish on every cut, and on each positive cut these extra terms are nonnegative.
C993 applies on either central cut of the two factors, with a second-factor projection cut by \(k\)'s spectral projections viewed in the corner.
Thus step approximation gives \(r\,u_k(Y)\) with both weights.
This proves (5).

### The bounds

For arbitrary weights, (5) shows that the supremum defining \(\Theta\) may be taken over the finite indecomposable pairs of nonzero source alone.
Indeed the absolute values of the multiplicities with \(k\) are bounded by the unweighted multiplicities, and \(|u_k|\le u_1\) by its residual interpretation.
The unweighted source dimensions in this sum add to \(q\).
The residual value \(r\) already occurs at a finite scalar parameter by countability.
The zero-source block has \(f=0\).

Suppose \(\tau_M(h)=0\).
Divide (4) by the input width of each test.
The regular case uses coefficients of modulus at most one on \(r_j\) and on one list \(t_{\lambda,l}\).
The left and right singular cases use just one of the lists \(r_j,s_j\), with coefficients of modulus at most one.
Keeping \(0\le j<N\) and \(1\le l\le N\) costs at most \(\sqrt{2ND}\) by (6).
Every remaining term has label size at least \(2N+1\), so
\[
                        \Theta\le \sqrt{2ND}+\frac{n}{2N+1}.
\]
For \(D=0\) send \(N\) to infinity.
Otherwise \(D\le n^2\) by (6), and taking \(N\) to be the integer part of \((n^2/D)^{1/3}\) gives the upper bound in (2).
For arbitrary \(h\) the same argument applies when \(E=I_q\).
Indeed each direct summand then has first arrow invertible, since the isomorphism on the first arrow intertwines the input and output idempotents of the splitting.
Only regular tests and the residual can occur, proving (3) and its asserted extension.

To see the converse, still with \(\tau_M(h)=0\), take second differences of the last two lines of (4).
For \(j\ge1\) they give \(r_j,s_j\) from tests of indices \(j+1,j,j-1\) with coefficients \(1,-2,1\).
At \(j=0\) use the values at index one, since the sums at zero vanish.
The input widths are \(i\) for \(L_i\) and \(i+1\) for \(R_i\), so
\[
             |r_j|,\ |s_j|\le 3(2j+1)\Theta .
\]
In fact for \(j\ge1\) the larger bound from these widths is \(4(j+1)\Theta\), and for \(j=0\) it is \(2\Theta\).
The negative second difference of the regular tests at \(l\) gives \(t_{\lambda,l}\) and bounds its modulus by \(4l\Theta\), taking the value at index zero to be zero.
All labels have now been covered.
Multiplication by \(|m_C^h(X)|\) and summation using (6) give \(D\le3n\Theta\).

### Two different sharp scales

Use scalar-sized entries \(B=I\) and \(A\) in the equal mixture of two copies of \(M_v(\mathbb C)\) with normalized traces, weighted by \(+I,-I\), respectively.
First take \(v=l(l+1)/2\) and
\[
       A_+=\bigoplus_{j=1}^l J_j(1),\qquad A_-=\bigoplus_{j=1}^l J_j(2).
\]
Each of the \(2l\) nonzero weighted multiplicities has modulus \(1/(2v)\).
Thus \(D=l/(2v^2)\), whereas at \(z=1\) the absolute weighted nullity is \(l/(2v)\).
Their orders are \(l^{-3}\) and \(l^{-1}\), proving sharpness of the upper exponent even for the scalar test.

Next take \(l\ge2,\ v=2l\), and
\[
       A_+=J_l(1)\oplus J_l(1),\qquad
       A_-=J_{l-1}(1)\oplus J_{l+1}(1).
\]
The three multiplicities at \(1\), in order of increasing block length, are \((-1,2,-1)/(4l)\).
All other weighted multiplicities vanish.
Hence \(D=3/(8l^2)\).
In (4) only the regular test at \(\lambda=1,\ i=l\) is nonzero, of value \(1/(4l)\).
It follows that \(\Theta=1/(4l^2)\).
This proves sharpness of the lower exponent and shows why scalar nullities alone can miss a difference.

## Current assessment

[Selected decision](#decision-reviewed-independent-tests)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T17:59 |
| status | open |
| reason | Test if the two quotient matrices suffice even for unbounded independent rectangular substitutions, with a matching converse and sharp scales. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The two fixed matrices, individual rank determination, (2)–(5) with their separate weight hypotheses, the supremum and both sharpness assertions. |
| argument | [Argument](#argument) | Kronecker labels, scalar tests by the rank decomposition, the completed splitting on the independent side, the residual tensor calculation, both estimates and examples. |
| dependency | [C997](Yin_C_A0997_v1.md#decision-reviewed-quiver-pairing) | The two linear systems, opposite convention, squared multiplicities and normalization. |
| dependency | [C998](Yin_C_A0998_v1.md#decision-reviewed-two-arrow-spectrum) | The chain formulas, generic rank on the residual, classification of the individual ranks, and saturation by all arrow combinations there. |
| dependency | [C999](Yin_C_A0999_v1.md#decision-reviewed-finite-splitting) | Actual simultaneous splitting on the independent side, projective multiplicities and tail control. |
| dependency | [C993](Yin_C_A0993_v1.md#decision-reviewed-corner-pencil) | The independent-variable reduction with an arbitrary corner and the generic term on central cuts. |
| dependency | [C453](Yin_C_A0453_v1.md#decision-reviewed-tensor-differences) | Zero tensor kernel against an endomorphism with no eigenmodules, and the nilpotent flag calculation. |
| dependency | [C990](Yin_C_A0990_v1.md#decision-reviewed-finite-weights) | Linear extraction of each finite weight using projected equations. |
| support | [FRS14](../audits/literature/FRS14/readme.md#yin) | The classical finite Kronecker block classification, checked here directly. |

### Decision reviewed-independent-tests

| Field | Value |
| --- | --- |
| date | 2026-12-20T18:02 |
| status | proved |
| reason | The individual rank decompositions and the actual splitting on the independent side evaluate all kernels, including the residual against every first input. Second differences and the two Jordan examples give the sharp comparison. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The two fixed matrices, individual rank determination, (2)–(5) with their separate weight hypotheses, the supremum and both sharpness assertions. |
| argument | [Argument](#argument) | Kronecker labels, scalar tests by the rank decomposition, the completed splitting on the independent side, the residual tensor calculation, both estimates and examples. |
| dependency | [C997](Yin_C_A0997_v1.md#decision-reviewed-quiver-pairing) | The two linear systems, opposite convention, squared multiplicities and normalization. |
| dependency | [C998](Yin_C_A0998_v1.md#decision-reviewed-two-arrow-spectrum) | The chain formulas, generic rank on the residual, classification of the individual ranks, and saturation by all arrow combinations there. |
| dependency | [C999](Yin_C_A0999_v1.md#decision-reviewed-finite-splitting) | Actual simultaneous splitting on the independent side, projective multiplicities and tail control. |
| dependency | [C993](Yin_C_A0993_v1.md#decision-reviewed-corner-pencil) | The independent-variable reduction with an arbitrary corner and the generic term on central cuts. |
| dependency | [C453](Yin_C_A0453_v1.md#decision-reviewed-tensor-differences) | Zero tensor kernel against an endomorphism with no eigenmodules, and the nilpotent flag calculation. |
| dependency | [C990](Yin_C_A0990_v1.md#decision-reviewed-finite-weights) | Linear extraction of each finite weight using projected equations. |
| support | [FRS14](../audits/literature/FRS14/readme.md#yin) | The classical finite Kronecker block classification, checked here directly. |
| review | [R958](../audits/reviews/Yin_R_A0958_v1.md#finding) | Full result for arbitrary independent affiliated pairs, finite tests and the central weighted bounds at their separate scopes, including both examples and source interfaces. |
