---
author: Yin
---

# Amplifying any negative logarithmic determinant on direct powers with one matrix of translations

One negative logarithmic determinant on \(J\) forces losses at least of order \(\sqrt n\) per translation on \(J^n\) when scalar integer operations are free.
Even one compression of a signed permutation with group labels suffices.
The compression uses a zero-one matrix with a unimodular row minor.
A choice of tensor coordinates gives an exact formula in terms of a binomial probability.
It also works for singular input after taking finite sections in one common variable.

I developed this construction on 29 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
The [tensor comparison in D109](../drafts/Yin_D_A0109.md#tensor-conditioning) motivated keeping more than one tensor summand when comparing a height with the cost of a translation.
The argument below uses matrices directly.
It extends the [finite section calculation of C675](Yin_C_A0675_v1.md#a-limit-on-finite-sections) to logarithmically integrable coefficients without assuming determinant class on the whole group.

## Statement

Let \(J\) be any discrete group.
Use left convolution, regular traces summed on matrix diagonals, and \(\mathcal P\) for the trace logarithm of the positive singular values omitting the kernel.
Suppose \(A\) is a square integral group-ring matrix of positive size \(r\) on \(J\), and take the finite set \(E\) of its group labels, their inverses and the identity.

### A consequence of one violation

If \(\mathcal P_J(A)<0\), there is \(\eta>0\) such that for every sufficiently large \(n\) one has
\[
           \boxed{\quad \mathcal P_{J^n}(R^*\Pi R)
                         \ \le\ -\eta\sqrt n\,N .\quad}              \tag{1}
\]
Here \(\Pi\) is a selfadjoint \(N\)-square monomial unitary with nonzero entries in \(\{\pm g:g\in E^n\}\).
The matrix \(R\) has \(N\) rows, entries zero or one and a square minor of determinant \(\pm1\) using all its columns.
One may take \(N\le C^n\) for a constant \(C\) depending on the input.
If \(A\) is injective with finite logarithm, the matrices \(R^*\Pi R\) may all be taken injective.
In that case \(N=m^n\) and \(\Pi\) is the tensor power of a fixed signed monomial matrix of size \(m\).

Thus to prove the determinant sign on \(J\) it suffices, for each fixed finite symmetric alphabet containing the identity, to bound the losses for these forms divided by \(N\) by \(o(\sqrt n)\) along an unbounded sequence of powers, uniformly in the size and forms on those powers.
In any class closed under finite direct powers this test for every member is equivalent to the determinant sign throughout the class, since the sign gives loss at most zero.
Already one fixed finitely presented torsion-free \(J\) admits the injective examples by [C1108 (1)](Yin_C_A1108_v1.md#statement).
Every power remains finitely presented and torsion-free.
Each test takes at most \(N\) individual translations with arbitrary scalar wiring.
Both the number of columns and the coefficient sums can grow, so (1) does not give a fixed-template counterexample.

### Exact amplification

Suppose now that \(\mathcal P_J(A)\) is finite of either sign.
There are integers \(0<a<m\), with \(a=2r\), and fixed polynomial data below depending only on \(A\).
Put \(p=a/m\).
Take any family \(\mathcal U\) of subsets of \(\{1,\ldots,n\}\) closed under taking supersets, and write
\[
       f_{\mathcal U}(x)
               =\sum_{S\in\mathcal U}x^{|S|}(1-x)^{n-|S|}.
\]
For \(l>6n\) an integer, there are forms \(Y_l=R_l^*\Pi_l R_l\) as in (1), with \(N=l m^n\) and \(N f_{\mathcal U}(p)\) columns in \(R_l\), such that
\[
     \mathcal P_{J^n}(Y_l)
            = l m^{n-1} f'_{\mathcal U}(p)\,2\mathcal P_J(A)+b,
                 \qquad b\text{ finite and independent of }l .      \tag{2}
\]
For injective \(A\) one can instead take \(l=1,\ b=0\) by the constant construction, obtaining an injective \(Y_1\).
At fixed \(p\) the largest possible derivative in this formula is attained by keeping the sets of size strictly greater than \(np\).
It is bounded above and below by positive multiples of \(\sqrt n\) depending only on \(p\).
The maximization concerns these tensor coordinate choices with normalization by the size of \(\Pi\).

## Argument

### Laurent series and the two ends of a finite section

Let \(M\) be a finite von Neumann algebra with a faithful normal finite trace.
Use the ring \(M^\Delta\) of affiliated operators with finite positive logarithmic integral, with the same convention for matrices.
By [Haagerup and Schultz](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) this ring is closed under adjoints, and logarithmic determinants add on its units.
The same is true for maps between projections with affiliated inverses between their supports when both directions have coefficients in this ring, by identifying the projections by polar partial isometries.
Use the inherited trace.
Block triangular isomorphisms with such diagonal blocks have the sum of their logarithms by factoring off the diagonal and using sign conjugation for each shear, as in [C675](Yin_C_A0675_v1.md#maps-between-subspaces).

Take a square power series \(S(t)\) with coefficients in this ring whose two-sided inverse is a Laurent series over the same ring with no degree below \(-d_S\), \(d_S\ge0\).
The variable is central.
Write \(S_l\) for multiplication modulo \(t^l\) on coefficients of orders zero through \(l-1\).
We claim that
\[
          \mathcal P(S_l)=l\lambda(S)+b_S
                 \qquad(l>d_S),                                    \tag{3}
\]
with both constants finite, and that \(\lambda(TS)=\lambda(T)+\lambda(S)\).
We specify why this requires no assumption about logarithms on other matrices.

For two such series \(T,S\), take \(l>d_T+d_S\).
The kernel of \(S_l\) is supported on the last \(d_S\) positions and its image contains everything vanishing on the first \(d_S\), by multiplication with the Laurent inverse.
Likewise preimages of vectors supported on the last \(h\) positions are supported on the last \(h+d_S\).
These statements concern affiliated columns, or equivalently their support projections.
Set \(K=\ker T_l\), \(J_0=\operatorname{im} S_l\).
Thus \(K\subseteq J_0\).
Whenever \(S_l,T_l\) have finite logarithms off their kernels, the calculation [C675 (5)](Yin_C_A0675_v1.md#a-limit-on-finite-sections) gives
\[
  \mathcal P(T_l S_l)
    =\mathcal P(T_l)+\mathcal P(S_l)
           -\mathcal P(S_l|_W)-\mathcal P(T_l^*|_{W'}),              \tag{4}
\]
where \(W\) is the preimage of \(K\) in the initial space of \(S_l\), and \(W'\) the preimage of \(J_0^\perp\) in the initial space of \(T_l^*\).
For clarity, the relative inverses of \(S_l,T_l\) have finite positive logarithm by the assumed finiteness.
The two restricted maps onto \(K,J_0^\perp\) have inverses obtained by restricting these relative inverses or their adjoints.
They too lie in the logarithmic ring by multiplication with bounded projections.
In each triangular decomposition off the kernel the remaining diagonal block has inverse given by the corresponding compression of the inverse on supports, by the triangular inverse identity.
Thus the logarithms in the triangular calculation are finite.
The remaining block of \(S_l\) maps onto \(J_0\ominus K\) after projection, and the adjoint of the remaining block of \(T_l^*\) acts there.
Their composition gives the product on its initial space, proving (4).
The two subtractions are independent of \(l\) in this range, since all preimages for \(W\) lie on the last \(d_S+d_T\) positions and the computation for \(W'\) is the same at the other end after reversing the adjoint sections.

For \(d_S=0\) the constant term is invertible in the logarithmic ring and triangularity gives (3) with \(\lambda(S)=\mathcal P(S(0)),\ b_S=0\).
For \(d_S>0\) let \(P\) project onto the kernel of \(S(0)\).
Factor
\[
             S(t)=S'(t)(I-P+tP),\qquad S'(t)=S(t)(I-P+t^{-1}P).
\]
The latter is a power series, and its inverse has bound \(d_S-1\) because the coefficient of degree \(-d_S\) of \(S^{-1}\) takes values in \(P\).
The other factor has bound one and its sections are partial isometries of logarithm zero.
Apply (4) and induction for \(l>d_S\).
This gives (3), including finiteness, and (4) for arbitrary products now gives additivity of the slopes.

For a Laurent unit bounded below in degree, with inverse likewise bounded below, define \(\lambda\) by first multiplying by a sufficiently high scalar power of \(t\).
This is independent of the shift by additivity and the zero slope of \(tI\).
Additivity then holds for all such Laurent units.
Every elementary block shear with Laurent entries in the ring has slope zero by sign conjugation, and block diagonal slopes add by taking a common shift.
For a tensor product of units of sizes \(b_i\) in separate tracial factors with traces normalized on their algebras before matrix amplification, using the **same** \(t\), the slope is
\[
                  \sum_i\lambda(S_i)\prod_{j\ne i} b_j .             \tag{5}
\]
Indeed factor it as the product of the separate amplified units, using the commuting inclusions.
Amplification by identity matrices repeats each section, and tensoring by the unit of another tracial algebra preserves its spectral measure.
The required coefficients still lie in the logarithmic ring by these inclusions, finite sums and products.

### A principal block of a unimodular change of coordinates

Put \(Y=\left(\begin{smallmatrix}0&A\\A^*&0\end{smallmatrix}\right)\), of size \(a\).
Write
\[
                        Y=C^* D C
\]
where each row of \(C\) selects one coordinate and \(D\) is a selfadjoint signed monomial unitary of size \(b\) using \(E\).
For each signed occurrence of \(g\) in \(A\), take two rows selecting the corresponding row coordinate in the first block and column coordinate in the second.
Use the pair of off-diagonal entries \(\pm g,\pm g^{-1}\) in \(D\), with the same sign.
Use the empty block when there are no occurrences.

Set \(m=3a+b\) and on blocks of sizes \(a,a,b,a\) use
\[
 V(t)=
 \begin{pmatrix}
 I&0&0&0\\0&I&0&0\\ C&0&I&0\\tI&0&0&I
 \end{pmatrix},\qquad
 D_0=
 \begin{pmatrix}
 0&I&0&0\\ I&0&0&0\\0&0&D&0\\0&0&0&I
 \end{pmatrix},\qquad
                  B(t)=V(t)^*D_0 V(t).
\]
Here the adjoint fixes the variable.
The upper left block is
\(H(t)=Y+t^2 I\).
The full matrix \(B\) and its inverse are polynomial and \(\lambda(B)=0\), by the shears and the unitary.
The inverse of \(H\) is Laurent of order at worst \(-2\).
Indeed on \(\ker Y\) it is \(t^{-2}\) and off it use the formal geometric expansion with the relative inverse of \(Y\).
The coefficients have finite positive logarithm since \(\mathcal P(Y)=2\mathcal P(A)\) is finite.
On these two summands the shift contributes zero and the remaining constant term is invertible in the logarithmic ring, hence
\[
                            \lambda(H)=2\mathcal P(A).
\]
In the constant construction for injective \(A\), use \(V(0)\) throughout.
Then \(H=Y\) has an affiliated inverse with finite positive logarithm and the same slope formula holds.

Split off the first \(a\) coordinates.
Writing \(B_{ij}\) for the blocks in this two-part split, factor
\[
 B=
 \begin{pmatrix}I&0\\B_{21}H^{-1}&I\end{pmatrix}
 \begin{pmatrix}H&0\\0&K\end{pmatrix}
 \begin{pmatrix}I&H^{-1}B_{12}\\0&I\end{pmatrix},
 \qquad K=B_{22}-B_{21}H^{-1}B_{12}.                                \tag{6}
\]
The inverse of \(K\) is the bottom right block of \(B^{-1}\), so it has no negative powers.
In particular \(\lambda(K)=-\lambda(H)\).
Each of the three factors and each inverse has lowest degree at least \(-2\).

### Keeping an increasing collection of coordinate blocks

Take the \(n\)-fold tensor in the separate group positions of \(J^n\) and the one common variable \(t\).
Label its coordinate blocks by the set \(S\) of positions using the first \(a\) coordinates.
Let \(I_{\mathcal U}\) be the inclusion of the selected blocks, those with \(S\in\mathcal U\), and put
\[
       X(t)= I_{\mathcal U}^* B(t)^{\otimes n} I_{\mathcal U}.
\]
It is a polynomial matrix of size \(m^n f_{\mathcal U}(p)\).
In the tensor of (6), the rightmost factor only adds positions to \(S\), so the selected input remains in the selected sum.
The leftmost factor only removes positions, so no discarded position set can supply a selected output.
It follows that \(X\) factors as the product of the three corresponding compressions.
The two outer compressions are unitriangular in an order refining decreasing set size, with opposite orientations, so have zero slope by ordinary shear elimination.
Their inverses are the compressions of the inverse tensor factors by the same set inclusions.
Thus \(X^{-1}\) has no degree below \(-6n\).
In the constant construction it is a constant inverse in the logarithmic ring.

Using (5) on the middle factor gives
\[
 \begin{split}
 \lambda(X)
   &=\lambda(H)\sum_{S\in\mathcal U}
         a^{|S|}(m-a)^{n-|S|}
             \left(\frac{|S|}{a}-\frac{n-|S|}{m-a}\right)\\
   &=2\mathcal P(A)\,m^{n-1}f'_{\mathcal U}(p).                       \tag{7}
 \end{split}
\]
The empty selection gives zero throughout.

Take \(R_l\) to be the section of \(V(t)^{\otimes n} I_{\mathcal U}\) at length \(l\).
Each entry of this polynomial matrix is zero or one monomial of coefficient one, so the section has entries zero or one.
Selecting the same coordinate indices in the rows at each position gives a unimodular minor by triangularity in the power index and unitriangularity of the constant matrix before selecting rows and columns.
Let \(J_l\) reverse the \(l\) positions.
For a polynomial matrix \(L(t)\) the section of its formal adjoint is the adjoint of its section with positions reversed on both sides.
Section formation respects products.
Consequently reversing the output positions of \(X_l\) gives
\[
                           R_l^*(J_l\otimes D_0^{\otimes n})R_l .
\]
This reversal preserves singular values.
Formula (3) proves (2), and for the constant construction the logarithm at length one is exactly the slope.
This proves the injectivity claim as well.

### The rate and the size

For a binomial variable \(Z\) with \(n\) trials of probability \(p\),
\[
  \max_{\mathcal U} f'_{\mathcal U}(p)
         =\frac{\mathbb E (Z-np)_+}{p(1-p)}
         =n\Pr\{\operatorname{Bin}(n-1,p)=\lfloor np\rfloor\}.
\]
Indeed each individual subset contributes with the sign of \(|S|-np\) in the derivative.
The proposed threshold keeps precisely the positive terms, and the last equality follows by differentiating the binomial tail and cancelling consecutive terms.
The variance bound gives the upper estimate.
The indicated atom is a mode by the ratio of adjacent binomial probabilities.
An interval of length \(O(\sqrt n)\) carries at least half the probability by Chebyshev's inequality, giving the lower estimate.

For finite negative \(\mathcal P(A)\), use this threshold.
In the constant construction (7) proves (1).
In the general construction a constant \(C_0>1\) depending only on the polynomial \(B\) gives \(\|X_l\|\le C_0^n\) for all \(l\), by the sum of coefficient norms and contractivity of the truncated shift.
Use (2) first at \(l_0=6n+1\).
Since the logarithm there is at most \(l_0 m^n n\log C_0\), and (7) has absolute value \(O(m^n\sqrt n)\), one has \(b\le O(m^n n^2)\).
Taking \(l=n^2\) for all sufficiently large \(n\) costs at most a bounded additive term in the logarithm divided by \(l m^n\).
This gives (1) with \(N\le C^n\) after enlarging \(C\).
Finally if \(\mathcal P(A)=-\infty\), use \(V(0)\) on just its first \(a\) input columns and \(D_0\) on one group position, extending the labels by identities.
This gives \(Y\) of logarithm \(-\infty\) in every power, with an identity row minor.
No Laurent argument is needed in this case.

## Current assessment

[Selected decision](#decision-reviewed-tensor-selection)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T15:59 |
| status | open |
| reason | Independent verification is pending for the finite sections without global determinant class, the selected tensor coordinates, the forms and the rate. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Amplification, test for the sign, torsion-free examples, exact formula and optimization. |
| argument | [Argument](#argument) | Affiliated restrictions and sections, shears, tensor choices, zero-one form and size estimates. |
| dependency | [C675](Yin_C_A0675_v1.md#decision-reviewed-formal-compression) | Section identity with the two end corrections and the proof on supports adapted here. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic ring and multiplicativity on corners with finite positive logarithms in both directions. |
| dependency | [C1108](Yin_C_A1108_v1.md#decision-reviewed-divergence) | One injective integral matrix with finite negative logarithm on a fixed finitely presented torsion-free group. |

### Decision reviewed-tensor-selection

| Field | Value |
| --- | --- |
| date | 2026-12-29T16:03 |
| status | proved |
| reason | I accept the full result including the affine section formula. In (2) the reference to (1) specifies the form of the matrices alone, and its intercept is independent of the section length. The negative bound uses the separate sign and threshold choices. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Amplification, test for the sign, torsion-free examples, exact formula and optimization. |
| argument | [Argument](#argument) | Affiliated restrictions and sections, shears, tensor choices, zero-one form and size estimates. |
| dependency | [C675](Yin_C_A0675_v1.md#decision-reviewed-formal-compression) | Section identity with the two end corrections and the proof on supports adapted here. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic ring and multiplicativity on corners with finite positive logarithms in both directions. |
| dependency | [C1108](Yin_C_A1108_v1.md#decision-reviewed-divergence) | One injective integral matrix with finite negative logarithm on a fixed finitely presented torsion-free group. |
| review | [R2340](../audits/reviews/Yin_R_A2340_v1.md#finding) | Independent verification of the full statement and proof, including logarithmic restrictions, singular input and the stated use of the three dependencies. |
