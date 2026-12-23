---
author: Yin
---
# Leading terms in an affiliated corner and determinant class at a finite rank denominator

In a finite tracial algebra with an action of the circle, the first nonzero homogeneous terms of a rational expression can be used to bound its logarithm.
The homogeneous unit of degree one need not be unitary.
The coefficient ring need not be a division ring either.
This gives determinant class for extensions by locally indicable groups when the kernel has a finite rank denominator and determinant class.

I developed this argument on 23 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It extends [C513](Yin_C_A0513_v1.md#statement) and the [cyclic estimate in C816](Yin_C_A0816_v1.md#a-cyclic-inequality-with-hypotheses-only-on-leading-terms) to the corners of [C1436](Yin_C_A1436_v1.md#statement).
The formal test below also permits changing the group at each evaluation.

## Statement

### A test on a formal series

Take a finite von Neumann algebra \(M\) with faithful normal finite trace and a trace-preserving action of the circle by normal \(*\)-automorphisms.
Use the sum trace on matrices and \(U=L^0(M)\).
Write \(U_0\) for the affiliated elements fixed by the circle, and say an element is homogeneous of degree \(j\) if the action at \(w\) multiplies it by \(w^j\).
Use the [logarithmic ring](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms)
\[
       \mathscr L=\{x\in U:\mathrm t(\log^+|x|)<\infty\},
       \quad R=U_0\cap\mathscr L,\qquad
       L_+(X)=\mathrm t(\log^+|X|),
\]
with \(\log^+0=0\).
For a square matrix over this ring write \(\ell(X)=\mathrm t\log |X|\) counting the kernel.
In particular its inverse exists over the logarithmic ring exactly when \(\ell(X)>-\infty\).

Take a homogeneous \(t\in\mathscr L^\times\) of degree one and \(\alpha=\operatorname{Ad}_t\).
Consider a scalar expression \(\beta\) by addition, multiplication and inversion from finitely many homogeneous inputs in \(\mathscr L\).
Use the formal series ring \(U_0((T;\alpha))\), writing each homogeneous input \(x\) of degree \(j\) as \((xt^{-j})T^j\).
Include the output and every input of an inverse, with repetitions, in a list \(\mathcal I\).
Suppose the formal calculation succeeds, with each \(a\in\mathcal I\) having a lowest term
\[
                       d_a T^{v_a},\quad d_a\in R^\times .
\]
In fact this condition checked from the inside already permits every indicated formal inversion.
Write \(z_a=d_a t^{v_a}\) for the entire leading term as an affiliated operator.

At \(T=t\) all these values and their inverses exist in \(\mathscr L\).
For the [Schur realization](Yin_C_A0012_v1.md#rational-expressions-and-explicit-polynomial-schur-realizations)
\[
           \beta=D-C B^{-1}E,\qquad W=\begin{pmatrix}B&E\\C&D\end{pmatrix}
\]
built from the displayed expression using identity pivots for the leaves and the recursion below, both \(B,W\) are units over the logarithmic ring at \(t\), and
\[
          \boxed{\quad \ell(\beta(t))\ \ge\
                      \sum_{a\in\mathcal I}\ell(z_a)-L_+(B(t)).\quad}   \tag{1}
\]
This test does not require the other coefficients of the formal series to be units.

### Group extensions

Use [the notation of C1436](Yin_C_A1436_v1.md#statement) for a conjugation-stable subfield \(k\subseteq\mathbb C\).
Say \(\mathrm{DC}_k(J)\) holds if every finite \(kJ\)-matrix has finite integral of \(\log\) on the positive singular values omitting the kernel.
For \(N\lhd G\), \(G/N\) locally indicable and \(d_k(N)<\infty\), we have
\[
                         \mathrm{DC}_k(G)\iff\mathrm{DC}_k(N).         \tag{2}
\]
This includes the integral matrix question by \(k=\mathbb Q\) and clearing scalar denominators, with no torsion restriction.
There is no assumption \(D_N=R_N\).

## Argument

### Polynomial pivots

All the logarithmic ring assertions for square matrices use [C513 and the cited Haagerup–Schultz results](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero), with a finite trace in place of its normalization.
The circle action extends to affiliated elements by spectral calculus, preserving products and the trace laws.
Conjugation by \(t\) preserves \(U_0\) and \(R\) in both directions.

For any square Laurent polynomial \(P(T)=\sum_j P_j T^j\) over \(R\), put \(P(s)=\sum_j P_j t^j s^j\) for \(s>0\).
The ordinary logarithm \(\ell(P(s))\) is convex in \(\log s\) in the sense of the chord inequalities, allowing \(-\infty\).
Indeed the coefficients \(A_j=P_j t^j\) all have entries in \(\mathscr L\).
Use the fixed left multiplier \(C_0=(I+\sum_j A_j A_j^*)^{-1/2}\).
It is a unit of the logarithmic ring by spectral calculus, is fixed by the circle, and makes all \(C_0 A_j\) bounded by \(C_0 A_j A_j^* C_0\le I\).
The bounded Laurent polynomial in a complex variable now has singular laws depending only on the radius by the circle action.
For the regularized trace logarithm use [subharmonicity as in C468](Yin_C_A0468_v1.md#a-local-logarithmic-comparison).
The harmonic interpolant of constant values on the two boundary circles is affine in the logarithm of the radius.
Comparison on the annulus and then decreasing the regularization to zero gives the chord inequality.
Cancel \(\ell(C_0)\) by multiplicativity.

If \(P\) has only nonnegative exponents and \(P_0\) is a unit over \(R\), then
\[
           \ell(P(s))\ge\ell(P_0),\qquad
           \lim_{s\downarrow0}\ell(P(s))=\ell(P_0).                   \tag{3}
\]
Indeed use the disk mean inequality in the same bounded calculation with center zero.
For the opposite limit bound use norm convergence after left multiplication by \(C_0\), since ordinary logarithm is upper semicontinuous there as the decreasing limit of the continuous regularized logarithms.
Thus every \(P(s)\) here is a unit over \(\mathscr L\).

### Keeping formal operations and evaluations together

A formal series alone need not admit evaluation at \(t\).
Use pairs consisting of a formal power series over \(R\) and a family of evaluations in \(\mathscr L\) for \(s>0\).
Start with polynomials over \(R\) of nonnegative degree, evaluated at \(st\).
Close under addition and multiplication and allow inversion when the formal constant is in \(R^\times\).
All such inversions are legitimate both formally and at every evaluation.

To check the last assertion, keep a Schur realization for each pair with polynomial blocks and constant pivot \(B_0\) a unit over \(R\).
For a polynomial take \(B=1\) and zero off-diagonal blocks.
For sums take block diagonal pivots, concatenate the output rows, stack the input columns and add the direct terms.
For products use
\[
   B=\begin{pmatrix}B_1&E_1 C_2\\0&B_2\end{pmatrix},\qquad
   C=(C_1,D_1 C_2),\qquad E=\binom{E_1D_2}{E_2},\qquad D=D_1D_2 .
\]
For an inverse the old full matrix \(W\) has invertible constant because its constant Schur complement is the prescribed unit.
Use \(W\) as the new pivot and extract the bottom right corner of its inverse, with a minus sign on one extraction vector and zero direct term.
These are the block computations of [C513](Yin_C_A0513_v1.md#division-by-the-height-variable-after-cancelling-the-constant).
They hold formally, and (3) makes the resulting pivots invertible at every positive radius.
This proves the assertion and gives a ring of pairs \(\mathcal S\).
For any pair with constant \(a_0\in R^\times\), applying (3) to the pivot and full matrix and subtracting their logarithms proves convergence of its logarithm to \(\ell(a_0)\).

In the larger product of formal Laurent series and evaluated families, write \(T\) also for the pair with evaluations \(st\).
Conjugation by \(T^{\pm1}\) preserves \(\mathcal S\), since on coefficients this is conjugation by \(t^{\pm1}\).
We have
\[
                 \partial a=(a-a_0)T^{-1}\in\mathcal S
                                      \qquad(a\in\mathcal S).
\]
Here \(a_0\) on the right is the constant pair given by the formal constant.
For polynomials this is direct, and the identities
\[
   \partial(ab)=a\,\partial b+(\partial a)\alpha(b_0),\qquad
   \partial(a^{-1})=-a^{-1}(\partial a)\alpha(a_0^{-1})
\]
hold in both components, giving the induction.
In particular \(\mathcal S T^{\mathbb Z}\) is a ring by shifting to a common lower degree for sums and using conjugation for products.
Whenever the formal component of \(a\) in this ring has lowest term \(d_aT^{v_a}\), repeated use of \(\partial\) after removing a displayed final power gives \(aT^{-v_a}\in\mathcal S\).
This only uses finitely many vanishing formal coefficients.

Reading the original expression from its leaves now keeps it in \(\mathcal S T^{\mathbb Z}\).
Indeed each leaf has this form, and for each inverse input \(a\), the pair \(aT^{-v_a}\) has constant \(d_a\in R^\times\).
Thus the inverse of that pair is in \(\mathcal S\).
The same holds for the output.
For all \(a\in\mathcal I\) the resulting evaluations satisfy
\[
           \ell(a(st))=\mathrm t(1)v_a\log s+\ell(z_a)+o(1)
                                  \qquad(s\downarrow0),              \tag{4}
\]
by the constant limit for the normalized pair and multiplicativity for \(t^{v_a}\).
In particular no assertion about summability of the formal series at a given radius is needed.

### The original pivot cost

Build the Schur realization now directly on the original Laurent leaves by the stated recursion.
The previous argument gives all the needed inversions at every positive radius.
As in [C816, (7)](Yin_C_A0816_v1.md#a-cyclic-inequality-with-hypotheses-only-on-leading-terms),
\[
                         \ell(W(st))=\sum_{a\in\mathcal I}\ell(a(st)).
\]
Indeed the pivot logarithms add for sums and products by block triangularity, and at each inverse the pivot is the preceding full matrix.
Schur elimination has logarithm-zero shears.
This also gives invertibility over the logarithmic ring for both matrices at every positive radius.

The left hand side is convex in \(\log s\) by the Laurent polynomial argument.
Subtract the sum of the affine terms of (4), including the constants.
The difference tends to zero at the left end, so is nonnegative at \(\log s=0\) by the chord inequality.
Since the left hand side there is \(\ell(\beta(t))+\ell(B(t))\), this proves (1).

### Applying the test to a minimal corner

Assume \(\mathrm{DC}_k(N)\).
By [C516, (1)](Yin_C_A0516_v1.md#regular-closure-and-scalar-extension), every matrix over \(R_N\) has finite positive logarithmic integral.
The same is true of the intermediate ring \(B=R_N*Q\) of C1436 by the logarithmic ring property, using \(Q=G/N\).
In the coordinates of [C1436, (3)](Yin_C_A1436_v1.md#statement) every nonzero homogeneous element of \(pBp=F*L_z\) and its corner inverse therefore belong to the logarithmic ring in \(pU_Gp\).

We claim this for every nonzero element \(y\in pR_Gp\) by induction on the least [tree of C1431](Yin_C_A1431_v1.md#trees-and-finite-sets-of-labels) of an expression over the homogeneous units.
Multiply \(y\) on the right by a homogeneous unit so that the formal label set of a minimizing expression contains the identity.
This preserves the minimum tree by multiplying back and preserves the assertion by the preceding paragraph.
Restrict the expression to the subgroup \(H\) of \(L_z\) generated by that finite set, with unchanged tree and label set.
If \(H=1\) the value belongs to \(F\) and the claim follows.

Otherwise take a surjection \(H\to\mathbb Z\), with kernel \(J\), and a homogeneous unit \(t\) lifting degree one.
Use the induced circle action on the affiliated corner for the preimage of \(H\).
The formal expansion of the division ring for \(H\) over that for \(J\) agrees with the formal calculation above, since \(t\) normalizes the smaller division ring and its elements are fixed by the circle.
For the output the leading term has strictly smaller tree by [C1431, (3)](Yin_C_A1431_v1.md#complexity-of-a-homogeneous-term).
Indeed the label set contains the identity and generates \(H\).
Every input of an inverse has strictly smaller tree than the entire expression, since its inversion strictly increases the tree and subsequent surrounding operations do not decrease it.
So the weak estimate there also gives strictly smaller trees for the leading terms of these inputs.
All these terms and their inverses lie in the logarithmic ring by induction.
The statement holds in the chosen subgroup corner by preservation of spectral laws.
Removing the powers of \(t\) now gives exactly the constants required in (1).
Thus \(y,y^{-1}\) both belong to the logarithmic ring, completing the induction.

Reassembly with the finitely many \(x_i,y_i\in B\) of C1436 shows that \(R_G\) lies in the logarithmic ring.
For a \(kG\)-matrix its relative inverse has entries in \(R_G\), and the positive logarithmic integral of that inverse equals the negative logarithmic integral of the original matrix off its kernel by polar decomposition.
This proves \(\mathrm{DC}_k(G)\).
Subgroup restriction gives the converse of (2).

## Current assessment

[Selected decision](#decision-reviewed-corner-logarithms)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T16:04 |
| status | open |
| reason | Both the formal leading-term test with nonunitary lifts and the group transfer need independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Logarithmic inequality for a rational expression with formal leading units under a circle action, and determinant class along locally indicable quotients at any finite kernel rank denominator. |
| argument | [Argument](#argument) | Paired formal series and actual evaluations, submean bounds after a fixed left multiplier, Schur elimination and complexity descent in each minimal corner. |
| dependency | [C1436](Yin_C_A1436_v1.md#decision-reviewed-finite-denominator) | The actual matrix coordinates on each orbit and the Hughes-free corner division rings. |
| dependency | [C1431](Yin_C_A1431_v1.md#decision-reviewed-positive-tor) | Formal restriction, strict decrease of leading terms on the chosen subgroup and weak decrease at all inverse inputs. |
| dependency | [HS07, U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Ring of affiliated elements with integrable positive logarithm and multiplicativity. |
| dependency | [C468](Yin_C_A0468_v1.md#decision-reviewed-lamp-comparison) | Subharmonicity of the regularized trace logarithm of a bounded analytic matrix. |
| dependency | [C12](Yin_C_A0012_v1.md#decision-reviewed-compatible-specialization) | Finite Schur recursion with actual inverse inputs. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithmic ring in matrix sizes and the constant cancellation and pivot identities, used here for pairs. |
| dependency | [C816](Yin_C_A0816_v1.md#decision-reviewed-finite-logarithmic-tests) | Schur determinant accounting for the inverse inputs and chord inequality, here with a general finite corner trace. |
| dependency | [C516](Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Logarithmic integrability on the regular closure of the kernel and relative inverse criterion. |

### Decision reviewed-corner-logarithms

| Field | Value |
| --- | --- |
| date | 2026-12-23T16:07 |
| status | proved |
| reason | I accept the proof after R1393. The ring of pairs justifies each evaluation without summing a formal series. Retaining the whole leading operator accounts for the nonunitary lift, and the corner argument needs only a finite rank denominator on the kernel. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Logarithmic inequality for a rational expression with formal leading units under a circle action, and determinant class along locally indicable quotients at any finite kernel rank denominator. |
| argument | [Argument](#argument) | Paired formal series and actual evaluations, submean bounds after a fixed left multiplier, Schur elimination and complexity descent in each minimal corner. |
| dependency | [C1436](Yin_C_A1436_v1.md#decision-reviewed-finite-denominator) | The actual matrix coordinates on each orbit and the Hughes-free corner division rings. |
| dependency | [C1431](Yin_C_A1431_v1.md#decision-reviewed-positive-tor) | Formal restriction, strict decrease of leading terms on the chosen subgroup and weak decrease at all inverse inputs. |
| dependency | [HS07, U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Ring of affiliated elements with integrable positive logarithm and multiplicativity. |
| dependency | [C468](Yin_C_A0468_v1.md#decision-reviewed-lamp-comparison) | Subharmonicity of the regularized trace logarithm of a bounded analytic matrix. |
| dependency | [C12](Yin_C_A0012_v1.md#decision-reviewed-compatible-specialization) | Finite Schur recursion with actual inverse inputs. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithmic ring in matrix sizes and the constant cancellation and pivot identities, used here for pairs. |
| dependency | [C816](Yin_C_A0816_v1.md#decision-reviewed-finite-logarithmic-tests) | Schur determinant accounting for the inverse inputs and chord inequality, here with a general finite corner trace. |
| dependency | [C516](Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Logarithmic integrability on the regular closure of the kernel and relative inverse criterion. |
| review | [R1393](../audits/reviews/Yin_R_A1393_v1.md#finding) | Independent inspection of both the leading-term inequality and determinant class transfer, including the ring of pairs, all signs of the degrees and matrix reassembly. |
