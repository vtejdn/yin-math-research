---
author: Yin
---

# A positive integral scalar on a fixed interval of a variable cycle

On 2 January 2027 UTC along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions) for Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract), I combined the [cyclic construction of C3002](Yin_C_A3002_v1.md#sparse-placements-on-a-cycle) with the [independent copies of C1190](Yin_C_A1190_v1.md#independent-copies).
The three matrix coordinates can be replaced by a scalar with integral coefficients while preserving positivity.
The same input and the same shifts work on cycles of all sufficiently large lengths.

## Statement

### A scalar word independent of the period

Use \(V\) from [C2964](Yin_C_A2964_v1.md#a-single-presentation), and put
\[
           H=\mathbb Z^3\rtimes\langle u\rangle,\qquad
           G_L=(V\times H)\times
                         \left(\mathbb Z^L\rtimes\langle s\rangle\right).
\]
Here \(u,s\) have infinite order and shift their respective bases cyclically by one.
Write \(z_i\) for the basis at the sites of the \(L\)-cycle, with \(s z_i s^{-1}=z_{i+1}\).
These are finitely presented torsion-free groups.

There are integers \(m\ge3,\ B\ge m\) and a single integral group-ring **scalar** \(Y\) over \(V\times H\) and the commuting coordinates \(z_0,\ldots,z_{B-1}\), meaning the direct product with \(\mathbb Z^B\), with the following properties.
In every \(G_L\), \(L\ge B+m\), we have \(Y\ge2I\), and the \(m\)-tuple
\[
          K_j=s^{-j}Y^2s^j\qquad(0\le j<m)
\]
has the same joint moments for all those \(L\).
In particular its regular laws and the numbers \(\|Y\|,\|Y\|_{\ell^1}\) are independent of \(L\).

For [the centered volume \(F\) of C3002](Yin_C_A3002_v1.md#the-comparison-at-one-position), there are two finitely supported probability measures \(\nu^+,\nu^-\) on strictly positive probability vectors on the \(m\) positions and a number \(\eta>0\) such that
\[
  \mathbb E_{\nu^+} F(K,p)-\mathbb E_{\nu^-} F(K,p)
    \ \ge\ \mathbb E_{\nu^+} F(A,p)-\mathbb E_{\nu^-} F(A,p)+\eta       \tag{1}
\]
for every ordinary positive definite tuple \(A\) of length \(m\) and any common dimension.
All the probabilities and the vector entries are rational, and one may require the vectors to belong to any prescribed neighborhood of uniform, with \(\nu^\pm,\eta\) and the construction allowed to depend on that neighborhood.
Both differences are unchanged by any centering independent of \(p\).
The positive scalar has a bounded inverse in the regular algebra.
There is no assertion of a group-ring inverse.

## Argument

### Replacing three coordinates

Let \(w_i\), \(i=0,1,2\), be the basis acted on by \(u\).
Set
\[
       r_i=3+w_i+w_i^{-1},\qquad
       R_n=\sum_{i=0}^2 r_i^n,\qquad p_n=r_0^n/R_n\qquad(n\ge1).
\]
We have \(R_n\ge3I\), central in \(\mathcal N(H)\) by cyclic symmetry.
For \(D\in M_3(\mathcal N(V))\), indexing from zero here, put
\[
  \phi_n(D)=\sum_{i,j=0}^2 u^i p_n u^{-j}D_{ij},\qquad
                         \Phi_n(D)=R_n\phi_n(D).
\]
This adapts the cyclic formula of [C1190 (3)](Yin_C_A1190_v1.md#statement) with \(r_i=1+|1+w_i|^2\) raised to the \(n\)-th power in the numerator and denominator.
The map \(\phi_n\) is unital since the conjugates of \(p_n\) sum to \(I\).
It is positive by writing the expression as the row with entries \(u^i p_n^{1/2}\) times \(D\) times the row adjoint.
The entries of \(D\) commute with \(H\).
In particular \(aI\le D\le bI\) implies \(a R_n\le \Phi_n(D)\le b R_n\).
For \(D\) integral, \(\Phi_n(D)\) is an integral scalar since \(R_n\) cancels the denominator.

On the three-dimensional torus the \(r_i\) have independent atomless laws on \([1,5]\).
Thus \(p_n\) tends in trace \(L^2\) by dominated convergence to the projection \(p\) of the event that the zeroth value is largest.
Its three translates are disjoint and sum to the identity.
Consequently \(u^i p u^{-j}\), \(0\le i,j\le2\), are exact matrix units.
Indeed \(p u^{k-j}p=0\) when the indices differ, by orthogonality of the translated projections.
Each diagonal unit has trace \(1/3\).
Replacing \(p_n\) by \(p\) in the formula gives a unital trace-preserving homomorphism \(\phi\) for the matrix trace divided by three, by the product trace of \(V\times H\).
For fixed \(D\), \(\phi_n(D)\to\phi(D)\) in trace \(L^2\), term by term.
Only the approximating numerators are claimed to be integral.

### An ideal list of positive squares

Use \(m\), the projection labels \(A_j\), the sparse residues \(b_i\) and the periodic list \(D_i\) of [C3002](Yin_C_A3002_v1.md#sparse-placements-on-a-cycle).
Here each \(D_i\) is a three-by-three matrix, equal to \(30A_j,-30A_j\) on the designated pair and zero elsewhere.
Set
\[
        E_i=60 I_3+D_i,\qquad
   c'=3600+\frac{3600|\mathcal E|}{m},\qquad 30I_3\le E_i\le90I_3 .
\]
Then \(\sum_i E_i^2/m=c'I_3\), since the linear terms cancel.
First consider the tuple with letters \(E_{h+j}^2\), \(0\le j<m\), in the equally weighted direct sum over \(h\) modulo \(m\), with the regular matrix probability trace.
The normalized letters are \(X_j(h)=E_{h+j}^2/c'\).
On \(h=0\) the half-differences between the two indicated positions for each \(A_i\) are
\[
               \tfrac12\big(X_{b_{2i-2}}(0)-X_{b_{2i-1}}(0)\big)
                                      =\frac{3600}{c'} A_i .
\]
For \(h\ne0\) at most one of the half-differences can be nonzero by the distinct ordered differences in C3002.
Thus the [fourth polynomial gap of C3001](Yin_C_A3001_v1.md#allowing-other-summands) applies with \(J=I\) and \(\lambda=3600/c'\).

Apply [C3002's rational weights](Yin_C_A3002_v1.md#testing-only-means-with-rational-weights) and [separation argument](Yin_C_A3002_v1.md#one-signed-comparison) to this ideal tuple.
For clarity, the normalized letters lie in \([0,mI]\), as for every ordinary competitor, and the half-differences have norm at most \(m\).
Thus the fourth differences on the same finite grid of directions with a sufficiently small rational step extract the fourth polynomial within less than half its gap.
The uniform comparison with the closed convex set of ordinary tested volume vectors uses only the common bounds at strictly positive weights and closure under direct sums.
It gives a signed integer combination of coefficient sum zero with a strictly positive margin.
Divide its positive and negative parts by their common mass.
This gives two probability measures \(\nu^+,\nu^-\) as in (1), with a margin \(2\eta>0\) for the ideal tuple.
The next construction approximates these finitely many volumes of the direct sum.

### Using a finite interval

Choose a positive integer \(q\), to be taken large, and \(B=qm+m-1\).
Repeat the list \(E_i\) with period \(m\) up to \(B-1\).
With \(f_i=3+z_i+z_i^{-1}\) set
\[
                         Y_n=\sum_{i=0}^{B-1} f_i^n\Phi_n(E_i).
\]
Each summand is an integral scalar and the factors commute.
The order bound on \(\Phi_n\), \(f_i\ge I\) and \(R_n\ge3I\) give \(Y_n\ge2I\).
For \(s^{-j}Y_n s^j\) replace \(f_i\) by \(f_{i-j}\).
The total set of coordinates needed is the interval
\[
                          I_*=\{1-m,\ldots,B-1\}.
\]
It embeds in every cycle of length \(L\ge B+m\).
By working in the subgroup \((V\times H)\times\mathbb Z^{I_*}\) and its regular representation on each right coset we have the same laws for all these cycles.
The same reasoning preserves the norm, and injectivity on the subgroup preserves the integral coefficient sum.
Finite presentation and torsion-freeness of the ambient groups follow as for the cyclic shifts in [C3000](Yin_C_A3000_v1.md#passing-to-two-relative-matrices).

In this subgroup algebra use the central function \(M=\max_{i\in I_*} f_i\) on the torus of the interval.
As in C3002 the maximizing index \(h\) is almost surely unique and uniform on \(I_*\).
Dividing all the translated scalars by the same positive central element \(M^nR_n\) does not change the normalized letters of their squares.
Indeed the mean is divided by its square, and each factor of the inverse square root cancels one divisor.
After division the \(j\)-th scalar becomes
\[
              T_{n,j}=\sum_{i=0}^{B-1}(f_{i-j}/M)^n\phi_n(E_i).
\]
It has norm at most \(90B\).
Its limit in trace \(L^2\) is the function
\[
             T_j(h)=
               \begin{cases}
                   \phi(E_{h+j}), & 0\le h+j<B,\\
                   0, & \text{otherwise}.
               \end{cases}
\]
Indeed each scalar ratio to the \(n\)-th power tends boundedly to the indicator of \(h=i-j\) and the other factor converges in trace \(L^2\) with a uniform norm bound.

On every sector \(h\), at least one of the \(T_{n,j}\) dominates \(30I\), by the summand attaining the maximum.
Thus their mean of squares lies above \(900 I/m\), also in the limit.
The normalized letters of the squares converge in trace \(L^2\) by continuous functional calculus on common compact intervals, using uniform polynomial approximation and continuity of multiplication on bounded sets.
For every tested weight \(p\), the normalized mixture is between \(m\min_i p_i\) and \(m\max_i p_i\) times the identity.
This gives convergence of its trace logarithm and hence of \(F\) by [C2998 (3)](Yin_C_A2998_v1.md#reading-symmetrized-products-of-moments).

For \(0\le h\le B-m\) all terms in the limiting tuple are present.
These \(qm\) consecutive indices give exactly \(q\) repetitions of the ideal tuple after the trace-preserving map \(\phi\).
The remaining \(2(m-1)\) indices have total probability tending to zero as \(q\to\infty\), and their tested volumes are bounded independently of \(q\) by the same weight bounds.
First take \(q\) large so that this change costs less than \(\eta/2\) in the signed difference of expectations, and then \(n\) large so that convergence to this limit costs less than \(\eta/2\).
Fixing this \(Y=Y_n\) proves (1), with no dependence on the eventual cycle length.

## Current assessment

[Selected decision](#decision-reviewed-positive-scalar)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-02T02:11 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | One positive integral group-ring scalar and two rational distributions giving a signed comparison with a uniform positive margin, with the scalar confined to a fixed interval independently of the cycle length. |
| argument | [Argument](#argument) | Normalize a positive integral map to obtain matrix units in the limit. Test positive squares on sparse positions and repeat the positions over a long finite interval, with control of the two ends. |
| dependency | [C3002](Yin_C_A3002_v1.md#decision-reviewed-cyclic-shear) | Sparse positions, extraction by rational weights and separation of the ordinary volume vectors. |
| dependency | [C3001](Yin_C_A3001_v1.md#decision-reviewed-fourth-table) | Fourth moment gap with a scalar unitary on the distinguished summand. |
| dependency | [C2998](Yin_C_A2998_v1.md#decision-reviewed-tensor-order) | Congruence by the arithmetic mean. |
| dependency | [C2964](Yin_C_A2964_v1.md#decision-reviewed-universal-matrix-tests) | Finite presentation and torsion-freeness of the group used for the projections. |
| support | [C1190](Yin_C_A1190_v1.md#decision-reviewed-logarithmic-gaps) | Cyclic formula for approximate matrix units. |
| support | [C3000](Yin_C_A3000_v1.md#decision-reviewed-three-translates) | Finite presentations of the cyclic shifts. |

### Decision reviewed-positive-scalar

| Field | Value |
| --- | --- |
| date | 2027-01-02T02:15 |
| status | proved |
| reason | The numerator map is integral and its normalization converges to exact matrix units. The same coefficient interval works in every sufficiently long cycle. The common mean remains bounded below after division, including at the endpoints, so choosing the interval first and then the exponent preserves the margin. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | One positive integral group-ring scalar and two rational distributions giving a signed comparison with a uniform positive margin, with the scalar confined to a fixed interval independently of the cycle length. |
| argument | [Argument](#argument) | Normalize a positive integral map to obtain matrix units in the limit. Test positive squares on sparse positions and repeat the positions over a long finite interval, with control of the two ends. |
| dependency | [C3002](Yin_C_A3002_v1.md#decision-reviewed-cyclic-shear) | Sparse positions, extraction by rational weights and separation of the ordinary volume vectors. |
| dependency | [C3001](Yin_C_A3001_v1.md#decision-reviewed-fourth-table) | Fourth moment gap with a scalar unitary on the distinguished summand. |
| dependency | [C2998](Yin_C_A2998_v1.md#decision-reviewed-tensor-order) | Congruence by the arithmetic mean. |
| dependency | [C2964](Yin_C_A2964_v1.md#decision-reviewed-universal-matrix-tests) | Finite presentation and torsion-freeness of the group used for the projections. |
| support | [C1190](Yin_C_A1190_v1.md#decision-reviewed-logarithmic-gaps) | Cyclic formula for approximate matrix units. |
| support | [C3000](Yin_C_A3000_v1.md#decision-reviewed-three-translates) | Finite presentations of the cyclic shifts. |
| review | [R2996](../audits/reviews/Yin_R_A2996_v1.md#finding) | Independent check of the construction, limiting homomorphism, comparison measures and uniformity in the cycle length. |
