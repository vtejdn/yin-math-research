---
author: Yin
---

# A change of center at fixed free ranks and controlled logarithms

A possible remedy for discontinuity of the factorial measure in [A0009](../tasks/Yin_T_A0009_v1.md#flexible-milestones) is to control the spectra of all polynomial matrices down to zero, including their ranks.
We exhibit the obstruction even with a uniform power bound on each compact family of fixed free rank.

## Statement

### Uniform control on rank strata

Fix a standard free semicircular family \(S=(S_1,\dots,S_g)\).
Consider a compact set of complex polynomial matrices \(A\) of fixed shape, bounded degree and constant free polynomial inner rank \(r\).
Use coefficient topology and the usual summed trace on the input.
Then, for some \(C,\beta>0\) depending on the family,
\[
      \sigma_{A(S)}((0,u])\le C u^\beta,\qquad 0<u\le1,             \tag{1}
\]
where \(\sigma\) is the singular measure.
The omitted-zero logarithms are finite and Hölder continuous on the family.
The same conclusions hold with fixed finite matrix amplifications by expanding the scalar indices.

### A norm-continuous family with fixed marginals

There is a path \(X(t)\), \(0\le t\le\pi/4\), of pairs of self-adjoint contractions in one finite tracial algebra, Lipschitz in operator norm, with both individual laws constant and diffuse.
Writing \(\lambda_t\) for the joint law, the following properties hold simultaneously.

1. For every rectangular polynomial matrix \(P\) in the two self-adjoint letters, with arbitrary complex coefficients,
   \[
                   r_{\lambda_t}(P)=\operatorname{ir}(P)
                    \quad\text{for every }t .                      \tag{2}
   \]
   Here \(\operatorname{ir}\) is the inner rank in the complex free polynomial algebra.
   In particular the represented polynomial algebra is faithful and the rank is the same division rank throughout.
2. On each compact family of \(P\) as in the first assertion with fixed inner rank, (1) holds uniformly over \(t\).
   The omitted logarithms are jointly Hölder continuous in \(P,t\).
   In particular as \(t\to0\) **every** fixed polynomial matrix has the same nullity as at zero and its logarithm converges to the finite logarithm there.
   All the projected solution spaces of fixed polynomial systems have joint moment convergence in the sense of [C837](Yin_C_A0837_v1.md#convergence-and-the-choice-of-alphabet).
3. For each \(t>0\) the generated algebra is a factor, and at zero it has exactly two central factor summands of trace \(1/2\) each.
   In the notation of [C850](Yin_C_A0850_v1.md#a-criterion-for-any-convergent-sequence),
   \[
     \mu_{\lambda_t}\longrightarrow\delta_{\lambda_0}
        \ne\mu_{\lambda_0},\qquad
     \gamma_{\lambda_0,x_1}(\{0\})-\gamma_{\lambda_t,x_1}(\{0\})
           =9/25\quad(t>0).                                         \tag{3}
   \]
Consequently even all the pointwise rank and logarithm coordinates together with norm convergence and the fixed marginal laws do not make factorial resolution continuous.

## Argument

### From full affine matrices to arbitrary fixed ranks

We use the [free semicircular ranks of C844](Yin_C_A0844_v1.md#free-and-coupled-examples), including their equality with free-field rank and with polynomial inner rank.
The second input is [C_F352, (1)](Yin_C_F0352_v1.md#statement), proved under the [independent review R_F360](../audits/reviews/Yin_R_F0360_v1.md#free-shift-count-whole-proof).
It gives a uniform positive power bound at zero for any compact family of full square affine pencils evaluated at \(S\).
Here the background algebra can be scalar, all shifts zero and all noise parameters one, so its parameter \(K\) is fixed.

For a bounded rectangular matrix \(A\) write
\[
           N_A(u)=\mathrm t(1_{(u,\infty)}(|A|))
\]
with summed trace.
This is the maximum dimension of a closed right module on whose nonzero vectors \(\|Ax\|>u\|x\|\).
The spectral subspace achieves it, and every larger module intersects the complementary spectral subspace nontrivially by the dimension inequality.
Consequently \(N_{CAD}(u)\le N_A(u)\) for compatible contractions \(C,D\).
Indeed \(D\) is injective on the test space and bounded below there for \(u>0\) unless the space is zero, and its image meets the strict inequality for \(A\).
We use this only at \(u>0\).
Rescaling gives the corresponding comparison for arbitrary bounded multipliers.

If \(r=0\) the matrices are zero.
Otherwise at each point of the compact family choose an \(r\)-by-\(r\) submatrix \(B\) invertible in the free field, by row and column elimination over a division ring.
The submatrix stays full locally since the rank at \(S\) is lower semicontinuous in operator norm.
For example rank is the supremum of the traces of \(A^*A(A^*A+\epsilon I)^{-1}\) over positive \(\epsilon\).
Use finitely many compact neighborhoods relative to the family, each with a single such selector, by shrinking the open neighborhoods before taking a finite cover.
For each selection \(N_{B(S)}(u)\le N_{A(S)}(u)\) and both total ranks equal \(r\).
Thus the positive small singular mass of \(A(S)\) is at most that of \(B(S)\).

For fixed shape and degree one can choose an affine square border
\[
            L=\begin{pmatrix}D&C\\-F&B_0\end{pmatrix},
         \qquad B=B_0+FD^{-1}C ,
\]
where \(D\) is unit triangular with polynomial inverse.
For instance for each nonconstant monomial \(x_{i_1}\cdots x_{i_k}\) in an entry take a block of \(D\) with diagonal one and superdiagonal
\(-x_{i_1},\dots,-x_{i_{k-1}}\).
Use \(F\) to select the first index with the monomial coefficient in the specified row and \(C\) to place \(x_{i_k}\) in the last index of the specified column.
Keep all possible blocks even for vanishing coefficients.
Then \(B_0\) is the constant part, and the construction is continuous in the coefficients.
The identity
\[
 L=\begin{pmatrix}I&0\\-FD^{-1}&I\end{pmatrix}
       \begin{pmatrix}D&0\\0&B\end{pmatrix}
       \begin{pmatrix}I&D^{-1}C\\0&I\end{pmatrix}
\]
gives fullness of \(L\) and a uniform bound \(K_0\ge1\) on the product of the norms of the outside factors at \(S\).
Thus \(N_{L(S)}(K_0u)\le N_{\operatorname{diag}(D,B)(S)}(u)\).
The two sizes and full ranks agree.
Subtracting the large singular counts from these ranks bounds the positive small mass of \(B(S)\) by that of \(L(S)\) at \(K_0u\).
Use C_F352 and enlarge the constant for \(K_0u>1\).
This gives (1) on the finite cover.

Decrease \(\beta\) if necessary so \(0<\beta<1\).
Then uniformly in the family,
\[
  0\le F_\epsilon(A(S))-\nu(A(S))\log\epsilon-P(A(S))
       =\tfrac12\int_{(0,\infty)}
                   \log(1+\epsilon^2/v^2)\,d\sigma_{A(S)}(v)
       \le C'\epsilon^\beta .                                       \tag{4}
\]
Indeed integrate the nonnegative radial derivative with respect to the scale from zero to \(\epsilon\) using Tonelli.
At scale \(s\le1\) its integral multiplied by \(s\) is bounded by the mass below \(s\) and the sum over \((2^j s,2^{j+1}s]\) of \(2^{-2j}\) times their masses, \(j\ge0\), always excluding zero.
The result is \(O(s^\beta)\) by (1), extended to \(u>1\) by the total mass bound.
This proves finiteness of the logarithm as well.

By [trace differentiation at positive scale](Yin_C_A0832_v1.md#relative-logarithms), the Lipschitz bound for \(F_\epsilon\) in operator norm is at most the input width divided by \(2\epsilon\).
Indeed along a segment the singular multiplier \(v/(v^2+\epsilon^2)\) is bounded by \(1/(2\epsilon)\).
For two matrices at distance \(h\) with \(0<h\le1\), use \(\epsilon=h^{1/(1+\beta)}\) in (4).
The two nullity terms cancel exactly, giving exponent \(\beta/(1+\beta)\).
Larger distances are covered by the uniform bound from (4) at scale one.
Evaluation at \(S\) is Lipschitz in the finite coefficient list, proving the first assertion.

### The two pairs and one common substitution

Use four free standard semicirculars in the generated algebra \(M\), and \(\operatorname{tr}_2\otimes\tau\) on \(M_2(M)\) with normalized matrix trace for this ambient algebra.
Use summed trace for external polynomial matrices.
Set
\[
 X_1(t)=\tfrac15
       \begin{pmatrix}S_1+3&0\\0&S_2-3\end{pmatrix},\qquad
 X_2(t)=\tfrac12 U_t
       \begin{pmatrix}S_3&0\\0&S_4\end{pmatrix}U_t^*,\qquad
 U_t=\begin{pmatrix}\cos t&-\sin t\\ \sin t&\cos t\end{pmatrix}.
\]
The semicircular distribution has support \([-2,2]\) and no atoms, as also follows from the Catalan moments in the Fock model by integrating the density \(\sqrt{4-v^2}/(2\pi)\) there.
These formulas give the norm and marginal assertions.

For any \(P\) of inner rank \(r\), expand \(P(X(t))\) into polynomial entries in four letters.
A factorization of \(P\) through \(r\) columns becomes one through \(2r\).
Conversely make the polynomial substitution
\[
      S_1\mapsto 5x_1-3,\quad S_2\mapsto 5x_1+3,\qquad
      S_3,S_4\mapsto 2x_2 .
\]
It sends the expanded array, up to reordering indices, to two copies of \(P(x_1,x_2)\).
Any factorization of the array gives a factorization after substitution.
The latter requires at least \(2r\) columns by free-field rank.
No operator substitution into an unbounded inverse is used.
The expanded array has rank \(2r\) at the semicirculars and normalization divides this by two.
This proves (2).
It gives faithfulness since every nonzero scalar polynomial has rank one.
It is the free-field rank on the whole polynomial algebra, and [the tracial localization](Yin_C_A0844_v1.md#ranks-and-rational-charts) identifies the division point.

The expanded polynomial coefficients are Lipschitz on the product of any indicated compact parameter set and the closed rotation interval.
The inner rank there is constant by the same calculation.
Apply the first part to this compact family and divide the summed traces by two.
The remaining moment convergence follows from norm continuity, equality of all polynomial matrix ranks and [C837](Yin_C_A0837_v1.md#convergence-and-the-choice-of-alphabet).

### The center

The projection \(p=\operatorname{diag}(1,0)\) belongs to the generated von Neumann algebra for every \(t\), being the positive spectral projection of \(X_1(t)\).
An element of its center must be diagonal, say \(\operatorname{diag}(a,b)\).
The first entry commutes with \(S_1\) and \(\cos^2(t)S_3+\sin^2(t)S_4\).
The second commutes with \(S_2\) and \(\sin^2(t)S_3+\cos^2(t)S_4\).

By the diffuse commutant argument in [C850](Yin_C_A0850_v1.md#approximation-in-a-common-operator-norm), applied to the free product component generated by \(S_1\) and its complementary free coordinates, \(a\in W^*(S_1)\).
The same holds for \(b\in W^*(S_2)\).
The reduced-word argument there needs no restriction on the complementary algebra, since the outside tensor factors and their weak convergence use only the first algebra.
If a centered element \(a_0\) of the first algebra commutes with a centered nonzero \(D\) in the complementary free algebra, then
\[
          0=\|[a_0,D]\|_2^2=2\|a_0\|_2^2\|D\|_2^2 .
\]
Indeed the two reduced products belong to orthogonal word spaces and each has the product norm.
The displayed combinations of \(S_3,S_4\) are centered and nonzero.
Applying the calculation after subtracting the trace in each corner shows that \(a,b\) are scalars.

For \(t>0\) the off-diagonal entry \(\tfrac12\sin(t)\cos(t)(S_3-S_4)\) is nonzero and forces these scalars equal.
At zero every generated element is diagonal, so \(p\) and \(1-p\) are central, with their two distinct factorial laws distinguished by the first moment.
On the two summands the conditional trace of \(X_1\) is respectively \(3/5\) and \(-3/5\).
For \(t>0\) it is the scalar zero.
The formula for the commutator atom in [C850](Yin_C_A0850_v1.md#atoms-in-the-tracial-hilbert-space) gives the jump \(9/25\).
The factorial measures have the limits in (3) by norm convergence of the tuples and [C849](Yin_C_A0849_v1.md#decision-reviewed-factorial-resolution).

## Current assessment

[Selected decision](#decision-reviewed-free-center)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T03:13 |
| status | open |
| reason | Check the polynomial extension of the power estimate and the claimed change of center under simultaneous rank, marginal and logarithm constraints. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform small positive singular tails and Hölder regularity on fixed rank strata, and the path with constant free-field rank and a jump in the center. |
| argument | [Argument](#argument) | Compact selection, affine borders, power bounds, polynomial substitution and the two diffuse corners. |
| dependency | [C_F352](Yin_C_F0352_v1.md#decision-free-shift-count-reviewed) | Power bound uniform on compact full affine families for zero shift and unit noise. |
| dependency | [C832](Yin_C_A0832_v1.md#decision-reviewed-normal-logarithm) | Differentiation at a fixed positive regularization. |
| dependency | [C837](Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Convergence of all projected solution systems given moment and rank convergence. |
| dependency | [C844](Yin_C_A0844_v1.md#decision-reviewed-spectral-model) | Free semicircular rank, free field and tracial rational charts. |
| dependency | [C849](Yin_C_A0849_v1.md#decision-reviewed-factorial-resolution) | Resolution of factors and of their two-component mixture. |
| dependency | [C850](Yin_C_A0850_v1.md#decision-reviewed-central-continuity) | Diffuse commutant argument and standard commutator atom formula. |

### Decision reviewed-free-center

| Field | Value |
| --- | --- |
| date | 2026-12-20T03:17 |
| status | proved |
| reason | Full affine bounds pass to polynomial matrices on compact fixed-rank families. The single substitution preserves free rank for all matrices along the rotation and the two spectral corners give the stated discontinuity. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform small positive singular tails and Hölder regularity on fixed rank strata, and the path with constant free-field rank and a jump in the center. |
| argument | [Argument](#argument) | Compact selection, affine borders, power bounds, polynomial substitution and the two diffuse corners. |
| dependency | [C_F352](Yin_C_F0352_v1.md#decision-free-shift-count-reviewed) | Power bound uniform on compact full affine families for zero shift and unit noise. |
| dependency | [C832](Yin_C_A0832_v1.md#decision-reviewed-normal-logarithm) | Differentiation at a fixed positive regularization. |
| dependency | [C837](Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Convergence of all projected solution systems given moment and rank convergence. |
| dependency | [C844](Yin_C_A0844_v1.md#decision-reviewed-spectral-model) | Free semicircular rank, free field and tracial rational charts. |
| dependency | [C849](Yin_C_A0849_v1.md#decision-reviewed-factorial-resolution) | Resolution of factors and of their two-component mixture. |
| dependency | [C850](Yin_C_A0850_v1.md#decision-reviewed-central-continuity) | Diffuse commutant argument and standard commutator atom formula. |
| review | [R806](../audits/reviews/Yin_R_A0806_v1.md#finding) | Independent review of both assertions with uniformity, the fixed path, center and atom computation, and the inputs including the affine estimate. |
