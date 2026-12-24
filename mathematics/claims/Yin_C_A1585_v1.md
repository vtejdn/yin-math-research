---
author: Yin
---

# A circle estimate for rational operations with defective inverses

We bound small singular values of a rational expression at the boundary of the disk by data from the leaves and the center.
Each inversion is allowed to fail on a subspace, with an error proportional to its dimension.
The same comparison works at every truncation depth, even if none of the complete logarithmic integrals is finite.

I developed this estimate on 24 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [A0004](../tasks/Yin_T_A0004_v2.md#contract), along [S49](../strategies/Yin_S_A0049.md#route) and [S3](../strategies/Yin_S_A0003.md#route).
It uses [the subharmonicity calculation of C468](Yin_C_A0468_v1.md#a-local-logarithmic-comparison) and [the clipped upper integral of C1311](Yin_C_A1311_v1.md#elementary-comparisons-and-minimality).
The system below retains the input as its last unknown.

## Statement

### Two evaluations of an expression

Let \(M\) be a finite von Neumann algebra with a faithful normal finite trace \(\mathrm t\).
Use the affiliated ring and the sum trace on matrices, with \(r\) denoting the trace of the range projection.
For a square matrix \(T\) put \(d(T)=\mathrm t(I)-r(T)\) in its own size.
With \(\mu_T\) the trace law of \(|T|\), use
\[
  J^\pm_u(T)=\int_{(0,\infty)}\min(u,\log^\pm x)\,d\mu_T(x),
  \qquad \Phi_u(T)=J^-_u(T)+u\,d(T),\qquad 0<u<\infty .
\]
Here \(\log^\pm x=\max(0,\pm\log x)\), and \(J^\pm_u\) also apply in rectangular sizes.
Write \(T^\dagger\) for the relative inverse, so \(J_u^-(T)=J_u^+(T^\dagger)\).

Let \(\alpha\) be an action of the circle by trace preserving normal star automorphisms.
Make a finite expression using the following rules, recording a boundary value \(a\), an integer \(j\) and a center value \(c\) at each node.
All values lie in the affiliated ring.

1. For a homogeneous leaf \(b\) of degree \(j\), meaning \(\alpha_w(b)=w^j b\), take \((b,j,b)\).
2. Add nodes of the same degree, adding the two boundary values and the two center values.
   Multiply nodes by adding degrees and multiplying the values in their given order.
3. Replace \((a,j,c)\) by \((a,j-k,0)\) for any positive integer \(k\).
4. Replace \((a,j,c)\) by \((a^\dagger,-j,c^\dagger)\).

Let \(y\) be the final boundary value.
In a list \(I_b\) include the boundary input of each step 4, counting occurrences.
In \(I_c\) include the center input of each such step and also the final center value.
Put
\[
                 D=\sum_{a\in I_b}d(a)+\sum_{c\in I_c}d(c).
\]

There is a computable positive integer \(C\) depending only on the operation tree, independent even of the degrees and shifts, such that
\[
 \boxed{\quad
     \Phi_u(y)\le C\left(\mathrm t(1)+
                  \sum_{\rm leaves}J^+_u(b)
                   +\sum_{c\in I_c}J^+_u(c^\dagger)+uD\right),
 \qquad d(y)\le CD .\quad}                                          \tag{1}
\]
The rank estimate needs no logarithmic hypotheses.
The assertion applies to fixed corners with the restricted trace, using their own identity for the defects.

## Argument

### Elementary estimates

The [upper tail inequalities of C1311](Yin_C_A1311_v1.md#elementary-comparisons-and-minimality) give
\[
 J^+_u(A+B)\le 2\big(J^+_u(A)+J^+_u(B)\big)+2n\,\mathrm t(1),\qquad
 J^+_u(AB)\le 2\big(J^+_u(A)+J^+_u(B)\big)
\]
where \(n\) is the common number of inputs in the sum.
Indeed integrate the bounds at thresholds \(e^s/2\) and \(e^{s/2}\) respectively for \(0<s<u\).
Contractions on the outside do not increase the upper integral.
Thus a fixed arithmetic expression, including assembly of a matrix, has a computable bound in terms of the input upper integrals and \(\mathrm t(1)\).
The same facts hold without clipping.

For matrices of the same size, changing a matrix by rank \(q\) changes each upper tail by at most \(q\).
Intersect a low right subspace with the kernel of the difference, losing dimension at most \(q\), and use the trace dimension inequality for intersecting projections.
Strict or weak thresholds follow from each other by limits.
In particular \(J^+_u\) and, for square matrices, \(\Phi_u\) change by at most \(uq\), since the latter integrates the lower tails including zero at \(e^{-s}\) for \(0<s<u\).
These comparisons apply to affiliated matrices by restricting to their bounded spectral parts.
Equivalently, if \(\|Tv\|\le t\|v\|\) throughout a closed right subspace in the domain, that subspace intersects the spectral space for \((t,\infty)\) trivially and has dimension at most \(\mu_T([0,t])\).

For square \(T,K\) of the same size we have
\[
                  \Phi_u(T)\le J^+_u(K)+u\,r(TK-I).                  \tag{2}
\]
For \(t=e^{-s}\) take the right subspace on which \(TK=I\) by intersecting the kernel of \(TK-I\) with the spectral space \([0,1/t]\) of \(|K|\).
The image by \(K\) has the same dimension, and \(T\) is bounded below by \(t\) there.
For the domain detail, on this subspace \(K\) is bounded and the affiliated product of \(T\) with the restricted bounded map \(K\) is the inclusion.
This product is already closed, so the bound holds on the image and gives the dimension comparison with \([t,\infty)\) for \(|T|\), also by using the inverse image of the strict low spectral subspace under \(K\).
Concretely, the projection onto \([t,\infty)\) after \(K\) is injective there, so has rank at least that dimension.
This bounds \(\mu_T([0,t))\) by \(\mu_K((1/t,\infty))+r(TK-I)\), proving (2).

### Equations for the input

Use a central variable \(z\).
At step 3 multiply by \(z^k\) and elsewhere perform the indicated operations with the leaves held constant.
This prescription concerns evaluations separately, using relative inverses at each evaluation.
At \(z=0\) the values are the designated centers.
At \(z=w\) on the circle a node with data \((a,j,c)\) has value \(w^{-j}\alpha_w(a)\).
At inversion this follows from uniqueness of relative inverses, and at multiplication by a positive power the degree decreases by the exponent.

For each node with evaluated scalar \(v\), construct linear equations with unknown states \(s\) and scalar input \(x\) of the form
\[
           B s=E x,\qquad \text{output }J s,\qquad
           W=\begin{pmatrix} B&-E\\J&0\end{pmatrix}.
\]
Here \(B\) is square, \(J\) selects one coordinate and \(B,E,W\) are polynomials in \(z\) with affiliated coefficients.
They use only the leaves, signs, coordinate matrices and the powers from step 3.
We give a column \(S\) and matrix \(K_B\) at each evaluation with
\[
       JS=v,\qquad r(BS-E)\le R,\qquad r(BK_B-I)\le R .               \tag{3}
\]
The bound \(R\) is a sum, with computable nonnegative integer coefficients, of the defects of the inputs of step 4 below or at this node.
The entries of \(S,K_B\) are arithmetic expressions in the polynomial data and the evaluated relative inverses at those steps.

For a leaf use \(s=b x,\ S=b,\ K_B=1,\ R=0\).
For a sum take both child systems with common input and add a final state equaling the sum of their outputs.
For a product \(v_1v_2\) take the second system with input \(x\) and drive the first by the output of the second.
For a shift add a state equaling the old output times \(z^k\).
The columns are obtained by the same substitutions, in particular \(S_2\) followed by \(S_1v_2\) for the product.
Their errors have ranks at most the sum of the old bounds, by the product inequality and subadditivity.
For the square system matrices solve successively with the old \(K_B\)'s on the diagonal blocks and the identity on the additional state, subtracting already computed contributions from each right side.
Each residual is then an old residual matrix applied to a linear substitution.
The sum of the old bounds again suffices.

At step 4 with child \(v\), take the child's \(W\) as the new \(B\), with the input on the last row and the output the last unknown.
Use the column \(\binom{S v^\dagger}{v^\dagger}\).
The top residual has rank at most \(R\) by (3) and the bottom residual has rank \(d(v)\).
To solve the child's \(W\)-system on any column \((h,k)\) of right sides use
\[
            x=v^\dagger(k-JK_B h),\qquad s=K_B h+Sx .                \tag{4}
\]
The top residual is \((BK_B-I)h+(BS-E)x\), and the bottom residual is
\((v v^\dagger-1)(k-JK_B h)\).
Thus \(2R+d(v)\) suffices for both errors at the new node.
This proves (3) throughout.

At the root, apply (4) also to its \(W\) at zero, including the relative inverse of the last center.
By (2) and the arithmetic bounds,
\[
        \Phi_u(W(0))\le C_0\left(\mathrm t(1)+
            \sum_{\rm leaves}J^+_u(b)+\sum_{c\in I_c}J^+_u(c^\dagger)
                             + u\sum_{c\in I_c}d(c)\right).           \tag{5}
\]
Here and below the constants are computed by the finite arithmetic and error rules, using the value zero for each positive power at the center.

On the boundary change the top right block of \(W(w)\) to \(-BS\), at rank cost at most \(R\) in (3).
The modified matrix applied to \(\binom{S}{1}\) gives \(\binom{0}{v}\) with \(v=w^{-j}\alpha_w(y)\).
Consequently its lower spectral tails including zero dominate those of \(|v|\).
Indeed restrict the column to the spectral space \([0,t]\) of \(|v|\), further intersected with \([0,m]\) for \(|S|\).
The bounded restricted column has norm from below at least one, and the modified matrix composed with it has norm at most \(t\), using closedness as in (2).
The column image is closed and the extra dimension loss tends to zero as \(m\to\infty\).
It follows that for each \(w\)
\[
          \Phi_u(y)\le\Phi_u(W(w))+C_1 u\sum_{a\in I_b}d(a).          \tag{6}
\]
Here the trace laws and defects at the boundary agree with those of the designated boundary values.

### Comparison with the center

Replace each leaf \(b\) in the polynomial \(W\) by \(b\mathbf 1_{[0,e^u]}(|b|)\), obtaining a bounded operator polynomial \(P\).
The leaf change has rank at most \(J^+_u(b)/u\), and the unclipped upper integral of its replacement is at most \(J^+_u(b)\).
At zero and on the circle, the rank cost for the whole matrix is at most \(C_2\sum_b J^+_u(b)/u\), by replacing factors one at a time and using subadditivity.
Powers of \(z\) have modulus at most one at those evaluations and require a single scalar coefficient in each shift.
The arithmetic upper bounds give
\[
             L_+(P(w))\le C_3\left(\mathrm t(1)+\sum_b J^+_u(b)\right)
                                     \qquad(|w|=1).
\]
There are no estimates on derivatives depending on the exponents in these bounds.

For \(P\) of size \(l\), the function
\[
              f(z)=\tfrac12\mathrm t\log(P(z)P(z)^*+e^{-2u}I)
\]
is subharmonic by [C468](Yin_C_A0468_v1.md#a-local-logarithmic-comparison) applied to \(e^uP\).
At each point it lies between \(L_+(P)-\Phi_u(P)\) and that value plus \(l\,\mathrm t(1)\), by the scalar comparison with \(\log\max(x,e^{-u})\).
Use the disk mean inequality and drop the nonnegative \(L_+(P(0))\) to obtain
\[
     \int_{\mathbb T}\Phi_u(P(w))\,dm(w)
       \le \Phi_u(P(0))+l\,\mathrm t(1)+\int_{\mathbb T} L_+(P(w))\,dm(w)
\]
for Haar probability \(m\).
The bounded polynomial and the continuous clipped functions suffice for these integrals.
Use the rank cost first in (6) at each boundary point, then at the center in (5).
This gives the first assertion of (1) without any integration of unbounded families.
Finally divide by \(u\) and let \(u\) tend to infinity.
Each clipped integral omitting zero divided by \(u\) tends to zero by bounded convergence, since the affiliated singular laws are finite and have no mass at infinity.
This proves the defect bound.

## Current assessment

[Selected decision](#decision-reviewed-circle-defects)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T05:27 |
| status | open |
| reason | The circle comparison for incomplete inverse equations awaits independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Inequality (1) for the integral including the kernel and for the rank defect, uniformly in degrees and depth. |
| argument | [Argument](#argument) | Approximate inverses of linear systems, estimates on the boundary and at zero, polynomial truncation and the disk mean inequality. |
| dependency | [C1311](Yin_C_A1311_v1.md#elementary-comparisons-and-minimality) | Upper integrals for arithmetic expressions and the dimension estimates for spectral subspaces. |
| dependency | [C468](Yin_C_A0468_v1.md#a-local-logarithmic-comparison) | Subharmonicity of the regularized trace logarithm of a bounded operator polynomial. |
| support | [C516](Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | Graph restriction for affiliated expressions and both spectral tails. |

### Decision reviewed-circle-defects

| Field | Value |
| --- | --- |
| date | 2026-12-24T05:29 |
| status | proved |
| reason | I accept both estimates. The linear equations retain the defect bounds through every inversion, and spectral truncation of the polynomial leaves makes the disk comparison independent of the shifts and of the depth. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Inequality (1) for the integral including the kernel and for the rank defect, uniformly in degrees and depth. |
| argument | [Argument](#argument) | Approximate inverses of linear systems, estimates on the boundary and at zero, polynomial truncation and the disk mean inequality. |
| dependency | [C1311](Yin_C_A1311_v1.md#elementary-comparisons-and-minimality) | Upper integrals for arithmetic expressions and the dimension estimates for spectral subspaces. |
| dependency | [C468](Yin_C_A0468_v1.md#a-local-logarithmic-comparison) | Subharmonicity of the regularized trace logarithm of a bounded operator polynomial. |
| support | [C516](Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | Graph restriction for affiliated expressions and both spectral tails. |
| review | [R1545](../audits/reviews/Yin_R_A1545_v1.md#finding) | Independent inspection of both estimates, the affiliated domain restrictions, both evaluations, clipping and constants. |
