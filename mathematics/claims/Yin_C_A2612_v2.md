---
author: Yin
---

# Tensor substitution with one matrix from each group and the rank supplied by the Brown laws

I obtained this result on 30 December 2026 UTC for Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract).
The groups are only assumed to satisfy the integral determinant sign separately.
[C2609](Yin_C_A2609_v1.md#statement) tests the continuous scalar laws and [C2611](Yin_C_A2611_v1.md#statement) allows algebraic atoms, including ranks that drop at the atoms.
Here I use the different parts of the cost in [C2610](Yin_C_A2610_v1.md#statement) in the same substitution.
For actual operators the result controls a specified initial part of the singular spectrum.
It gives the full sign for every injective integral substitution of the indicated form, as well as for all rectangular tests of normal integral inputs.

## Statement

Let \(H,G_1,\ldots,G_b\) be discrete groups with \(b\ge1\).
Assume \(D\) on each group, meaning nonnegativity of the omitted-zero logarithmic Fuglede–Kadison determinant \(\mathcal P\) for all square matrices over its integral group ring.
Use left convolution and the group trace.
On each \(G_i\) take a square matrix \(T_i\) of order \(k_i\) over the actual star-regular closure of \(\mathbb QG_i\) in the affiliated algebra.
Take one such matrix per independent tensor factor.
Normalize the trace of this factor by \(k_i\).
For a group-ring polynomial in these matrices the resulting trace is thus the ordinary summed matrix trace on the product group divided by \(\prod_i k_i\), with no division by the outer matrix size.

Let \(P\) be a rectangular matrix polynomial over \((\mathbb Z[\mathrm i])H\) in \(b\) central variables, of respective degrees at most \(d_i\).
Use \(H\) in another independent tensor factor.
Substitute \(T_i\) without using their adjoints as extra variables.
Set
\[
  X=P(T_1,\ldots,T_b),\quad
  \mu_i=k_i^{-1}\mu_{T_i},\quad \mu=\bigotimes_i\mu_i,\quad
  r(z)=\operatorname{rk}P(z),\quad h=\int r(z)\,d\mu(z),\quad
  \rho=\max_z r(z).
\]
Here \(\mu_{T_i}\) is the Brown measure of mass \(k_i\) and ranks are dimensions of images.
Let \(J_X(h)\) integrate the natural logarithm over the largest \(h\) units of singular mass of \(X\), with proportional cuts at ties, \(J_X(0)=0\), and value \(-\infty\) beyond the rank within the input trace.
Thus \(J_X(\operatorname{rk} X)=\mathcal P(X)\).

For each \(T_i\) take \(\beta_i,A_i\) from C2610, using any allowed height and writing \(A_i\) for \(A_f\).
These are computed with the summed trace.
If \(M_i\) is the mass of its continuous part **before normalization**, put
\[
      w_i(z)=
        \begin{cases}
           h_f(z),&z\text{ is an atom of }\mu_i,\\
           (\beta_i-A_i)/M_i,&\text{otherwise if }M_i>0,\\
           0,&\text{otherwise}.
        \end{cases}
\]
Here \(h_f\) is the logarithm of the positive leading coefficient of the primitive irreducible integer polynomial divided by its degree.
The weighted mean is
\[
           \int w_i\,d\mu_i
             =\frac{A_i+\mathbf 1_{\{M_i>0\}}(\beta_i-A_i)}{k_i}
             \le\frac{\beta_i}{k_i},
\]
since the orbits contribute \(A_i/k_i\), the continuous term occurs only at positive mass and \(A_i\le\beta_i\).
Then
\[
 \begin{split}
        \operatorname{rk} X &\ge h ,\\
    J_X(h)&\ge\int\mathcal P(P(z))\,d\mu(z)\\
          &\ge -\sum_i d_i\int r(z)w_i(z_i)\,d\mu(z)
             \ \ge -\rho\sum_i d_i\beta_i/k_i .                       \tag{1}
 \end{split}
\]

In each of the following cases \(\operatorname{rk}X=h\), so the lower bound is for the entire omitted logarithm.

* \(X\) is injective or has dense image.
* At every atom \(\lambda\) of each \(T_i\), the ordinary kernel of \(T_i-\lambda I\) equals the kernel of its square.
  This includes normal matrices and the case with no atoms.
* \(r(z)=\rho\) almost everywhere for the product of the Brown probabilities.

In particular for **integral** \(T_i\) the bound in (1) is zero.
For these integral inputs a negative omitted logarithm forces both strictly more rank than the scalar average and a nontrivial generalized kernel at some atom.
The result uses no assumption on a direct product beyond the separate factors.
It leaves open the cost of the extra positive singular mass in general.
There is no assertion of the determinant sign for all integral matrices over the product, or on arbitrary torsion-free groups.

## Argument

### Integrating over the laws

By [C516](Yin_C_A0516_v1.md#regular-closure-and-scalar-extension), each \(T_i\) has finite positive logarithm.
The logarithmic ring with this property is closed under matrix operations including sums and products by [HS07](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms).
Tensoring a single operator with identity preserves its singular law for normalized traces.
Thus \(X\) is in this ring, and \(\mu_i\) has finite positive logarithmic moment.

By [C2610 (2)–(3)](Yin_C_A2610_v1.md#statement), each \(\mu_i\) is a countable mixture of the uniform probabilities on its algebraic conjugate orbits and, when present, its normalized continuous part.
The latter is conjugation invariant and satisfies the full scalar integral inequalities at cost \((\beta_i-A_i)/M_i\).
Thus the product is a mixture in which each coordinate is specified either by one orbit or by a continuous law.
On each such product [C2611 (2)](Yin_C_A2611_v1.md#statement) gives the second lower bound in (1), since \(w_i\) is constant on the chosen component up to null sets.
The rank that occurs there is the average of \(r(z)\) on that component.
This is important if different choices have different ranks.
The positive parts are integrable by polynomial growth and the finite moments, and the total cost is at most \(\rho\sum_i d_i\beta_i/k_i\).
Consequently summing the inequalities is legitimate with finite lower bound.

### Comparing with the normal coordinates

We detail the extension of [C1521 (1)](Yin_C_A1521_v1.md#coefficients-in-a-separate-algebra) to the present possibly unbounded operators.
Write \(N\) for the tensor product of the matrix algebras over the group von Neumann algebras of the \(G_i\), and \(M=\mathcal N(H)\).
Use normalized traces inside them and sum on the outer matrices.
In \(N\) the joint Brown probability of the commuting \(T_i\) is \(\mu\).
Indeed the Brown projections for each coordinate lift from its own factor by uniqueness in [C1505 (1)](Yin_C_A1505_v1.md#statement), since tensoring preserves the logarithmic potentials on the two invariant corners.
They commute between factors and the traces of their products multiply.
The rectangle rule of [C1510 (1)](Yin_C_A1510_v1.md#statement) then gives the product law.

By C1510 write \(T_i=N_i+Q_i\) in the logarithmic ring with a common triangular form along increasing finite flags.
The normal \(N_i\) belong as affiliated operators to the abelian algebra \(D\) generated by the flags and have joint law \(\mu\).
Each \(Q_i\) has Brown probability \(\delta_0\).
Use the flags lifted to \(M\bar\otimes N\), their diagonal compressions \(d_m\), and the ideal \(\mathcal I\) in [C1508](Yin_C_A1508_v1.md#statement) of triangular elements with \(d_m\) tending to zero in measure.

Each \(Q_i\) commutes modulo \(\mathcal I\) with all \(T_j,N_j\), by commutativity of the \(T_j\) and centrality of the flag algebra modulo the ideal.
It also commutes there with every bounded \(V\in M\bar\otimes D\).
In fact take \(V_m\) with coefficients in \(M\), constant in the second coordinate on each block of the \(m\)-th flag, tending to \(V\) in trace square norm.
Such approximations exist by density of finite tensor sums and the increasing union of the finite step algebras in trace square norm, or orthogonal projection onto their tensor products with \(M\).
Then
\[
             d_m([Q_i,V])=[d_m(Q_i),V-V_m]\longrightarrow0
                                      \quad\text{in measure}.
\]
Indeed \(d_m(Q_i)\) lies in the second factor and is block diagonal, so commutes with \(V_m\).
It is bounded in measure uniformly in \(m\) by [C1508 (1) and the product estimate](Yin_C_A1508_v1.md#passing-to-an-ideal).
Multiplying a sequence tending to zero in measure by one bounded in measure, on either side, gives convergence to zero in measure.
This step does not use a uniform operator norm for any \(Q_i\).

Pad \(P\) by zero rows or columns to a square.
Let \(Y=P(N_1,\ldots,N_b)\).
Use a unitary \(V\) in the matrix algebra over \(M\bar\otimes D\) taking \(Y\) to \(|Y|\) by multiplication on the left.
As in C1521, extend the adjoint polar isometry between the two remaining complements using finiteness.
The Brown measures of \(VX\) and \(VY\) agree.
Indeed expand their difference and move one \(Q_i\) from each resulting term to its left modulo the matrix ideal.
Every factor, including the entries of \(V\), commutes modulo the ideal with every \(Q_i\).
Apply C1508 (2) to discard the ideal and (3) to discard one such product at a time, using the amplification \(Q_i I\) whose normalized Brown measure is \(\delta_0\).
All terms are in the triangular logarithmic ring.
Thus [C1505 (6)](Yin_C_A1505_v1.md#a-decreasing-determinant-increment) on \(VX/t\) for every \(t>0\) gives
\[
         \mathrm t\log^+(|X|/t)\ge\mathrm t\log^+(|Y|/t)
                       =\int \mathrm t\log^+(|P(z)|/t)\,d\mu(z).     \tag{2}
\]
Here \(\log^+0=0\) and \(\mathrm t\) denotes the appropriate trace.
For the equality, truncate to spectral boxes in the abelian coordinates on which all coordinates are bounded.
There product trace and polynomial approximation of continuous functions of the squared singular values identify the measures, as in C1521.
Remove the boxes by increasing exhaustion, also giving \(\operatorname{rk}Y=h\) and \(\mathcal P(Y)=\int\mathcal P(P(z))\,d\mu(z)\) by separate integration of the logarithmic parts.

Divide (2) by \(\log(1/t)\) and let \(t\downarrow0\).
The positive logarithm is integrable and the rescaled integrands converge to the indicator of the positive singular values, with majorant \(1+\log^+|X|\) or \(1+\log^+|Y|\) for \(t\le e^{-1}\).
This gives \(\operatorname{rk}X\ge h\).
Moreover for any such matrix \(B\) and \(0\le h\le\operatorname{rk}B\),
\[
             J_B(h)=\inf_{t>0}\left(h\log t+\mathrm t\log^+(|B|/t)\right).
\]
Indeed the right side before taking the infimum bounds the logarithmic integral from above on the largest \(h\) units by using all contributions above the threshold and discarding negative excess.
At an interior cut choose a quantile for \(t\), splitting any tie.
At \(h=0\) send \(t\) to infinity, and at full positive rank send it to zero by monotone truncation on the positive spectrum.
The zero-padding makes no change to these formulas.
Taking infima in (2) after adding \(h\log t\) gives the first logarithmic inequality of (1).

### When the scalar ranks account for the entire image

Choose in each coordinate either one atom or the normalized continuous part when present.
On this product the rank is almost everywhere the maximum with the chosen atoms fixed and the other coordinates arbitrary complex numbers.
Indeed the product of the remaining laws charges no proper algebraic hypersurface and [C1512 (2)](Yin_C_A1512_v1.md#statement) applies, with constant matrices treated directly.

Suppose \(X\) is injective.
For each chosen atom the ordinary eigenspace has positive dimension by C2610 (2), since a zero kernel gives zero kernel for every power.
Take the tensor product of these spaces with the full other factors.
It is invariant under the coordinate operators, and restriction to it evaluates the fixed coordinates at the chosen atoms.
On affiliated columns this restriction of \(X\) remains injective, so has rank equal to the column count using the normalized trace in this nonzero corner.
That rank cannot exceed the maximum over complex substitutions of the remaining variables by the upper rank assertion of C1512.
Thus the maximum on every such choice is the column count, proving \(h=\operatorname{rk}X\).
If \(X\) has dense image apply the argument to \(X^*\) with the \(T_i^*\) and adjointed polynomial coefficients.
The adjoints are still on separate tensor factors and their Brown laws are the reflections of the original ones by the logarithmic potential.
At the reflected scalar tuple the matrix is \(P(z)^*\), so the average rank is the same.

Next suppose each atom has the stated kernel equality.
Then all higher kernels at that point equal the first by induction on the power.
By C2610 (2) its ordinary eigenspace has the full Brown mass of the point.
The corresponding Brown projection is therefore just that eigenspace projection by maximality in C1505.

In each coordinate split off finitely many single atoms, retaining one remaining set.
Use the invariant module decomposition of [C1510](Yin_C_A1510_v1.md#commuting-decompositions-of-the-right-module) on these finite partitions.
It gives an algebraic direct sum on affiliated columns, even though the summands need not be orthogonal.
The trace dimension of each cell is its product probability.
The coordinate operators and \(X\) preserve these summands in their respective input and output copies.
The ranks on the cells add, by taking direct sums of their image modules, whose dimensions add under the affiliated isomorphism to their sum.
On each positive-mass cell the rank for its normalized trace is at most the maximum obtained by fixing just its single atoms and leaving the other variables arbitrary.
Indeed the chosen projections lie in \(N\), so the restricted variables still commute with the first factor, and C1512 again gives that upper bound.
Summing therefore bounds \(\operatorname{rk}X\) above by the integral of this cellwise maximum.
Exhaust all atoms by increasing finite lists.
The bounded maxima converge almost everywhere to \(r(z)\), by the first paragraph of this section on the countably many final choices.
This gives \(\operatorname{rk}X\le h\), hence equality by (1).

Finally if \(r(z)=\rho\) almost everywhere, C1512 bounds the rank of the actual substitution by \(\rho=h\).
The sign assertion now follows from \(\beta_i=0\) for integral \(T_i\) by C2610.
In every case where the rank equals \(h\) the bound covers exactly the omitted logarithm.
This last qualification matters for nonnormal inputs, since a nonzero nilpotent can have Brown probability concentrated at zero.

## Current assessment

[Selected decision](#decision-reviewed-rank-and-costs)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T21:23 |
| status | open |
| reason | This version records the actual mean on purely atomic inputs and states the negative logarithm implication explicitly for integral inputs. The revised result awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The mean formula with its upper bound and the weighted cost and rank bounds (1) with arbitrary numbers and sizes of factors, all three cases of equality of ranks and the integral sign. |
| argument | [Argument](#argument) | Mixture estimate, extension of the tensor comparison to the logarithmic ring, quantile formula and restrictions to invariant summands. |
| dependency | [C2609](Yin_C_A2609_v1.md#decision-reviewed-scalar-transfer) | Scalar and continuous tests for the mixture used by C2611 and the no-atom condition. |
| dependency | [C2610](Yin_C_A2610_v1.md#decision-reviewed-brown-trajectories) | Orbit masses, generalized kernels, scalar deficits and their split among the normalized components. |
| dependency | [C2611](Yin_C_A2611_v1.md#decision-reviewed-orbit-transfer) | The mixed algebraic and continuous product bound (2) with the actual averaged rank. |
| dependency | [C516](Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Finiteness on each factor in the rational regular closure. |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Positive logarithmic ring and matrix operations. |
| dependency | [C1505](Yin_C_A1505_v1.md#decision-reviewed-inverse-gram) | Brown projections, maximality, and the positive logarithm comparison in the proof, equation (6). |
| dependency | [C1508](Yin_C_A1508_v1.md#decision-reviewed-triangular-ideal) | Diagonal ideal, products in measure, invariance of Brown measure and removal of a commuting factor with Brown law at zero. |
| dependency | [C1510](Yin_C_A1510_v1.md#decision-reviewed-joint-flags) | Tensor laws through the rectangle rule, triangular form and finite decompositions over the affiliated ring. |
| dependency | [C1512](Yin_C_A1512_v1.md#decision-reviewed-tensor-ranks) | Maximum rank almost everywhere on products of atomless probabilities and the upper bound for arbitrary commuting affiliated substitutions. |
| dependency | [C1521](Yin_C_A1521_v1.md#decision-reviewed-directional-sections) | Bounded tensor comparison and polar correction, extended here to unbounded coordinates. |

### Decision reviewed-rank-and-costs

| Field | Value |
| --- | --- |
| date | 2026-12-30T21:28 |
| status | proved |
| reason | I accept the proof after a new full independent review in R2593. The indicator in the mean includes the continuous cost only when that part has positive mass. In both cases the bound suffices. The negative-logarithm implication explicitly assumes integral inputs. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The mean formula with its upper bound and the weighted cost and rank bounds (1) with arbitrary numbers and sizes of factors, all three cases of equality of ranks and the integral sign. |
| argument | [Argument](#argument) | Mixture estimate, extension of the tensor comparison to the logarithmic ring, quantile formula and restrictions to invariant summands. |
| dependency | [C2609](Yin_C_A2609_v1.md#decision-reviewed-scalar-transfer) | Scalar and continuous tests for the mixture used by C2611 and the no-atom condition. |
| dependency | [C2610](Yin_C_A2610_v1.md#decision-reviewed-brown-trajectories) | Orbit masses, generalized kernels, scalar deficits and their split among the normalized components. |
| dependency | [C2611](Yin_C_A2611_v1.md#decision-reviewed-orbit-transfer) | The mixed algebraic and continuous product bound (2) with the actual averaged rank. |
| dependency | [C516](Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Finiteness on each factor in the rational regular closure. |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Positive logarithmic ring and matrix operations. |
| dependency | [C1505](Yin_C_A1505_v1.md#decision-reviewed-inverse-gram) | Brown projections, maximality, and the positive logarithm comparison in the proof, equation (6). |
| dependency | [C1508](Yin_C_A1508_v1.md#decision-reviewed-triangular-ideal) | Diagonal ideal, products in measure, invariance of Brown measure and removal of a commuting factor with Brown law at zero. |
| dependency | [C1510](Yin_C_A1510_v1.md#decision-reviewed-joint-flags) | Tensor laws through the rectangle rule, triangular form and finite decompositions over the affiliated ring. |
| dependency | [C1512](Yin_C_A1512_v1.md#decision-reviewed-tensor-ranks) | Maximum rank almost everywhere on products of atomless probabilities and the upper bound for arbitrary commuting affiliated substitutions. |
| dependency | [C1521](Yin_C_A1521_v1.md#decision-reviewed-directional-sections) | Bounded tensor comparison and polar correction, extended here to unbounded coordinates. |
| review | [R2593](../audits/reviews/Yin_R_A2593_v1.md#finding) | Independent full review of this version, including the pure atomic case, weights, unbounded triangular comparison, all rank assertions and the scope of the integral sign. |
