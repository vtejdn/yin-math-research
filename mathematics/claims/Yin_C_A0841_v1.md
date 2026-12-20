---
author: Yin
---

# Measuring the conormal operator and its finite-rank adjoint with one free letter

In [A0009](../tasks/Yin_T_A0009_v1.md#contract) the two-sided differential of a relation has to be read from spectral data.
The same matrix must account for the one-sided Fox condition and for the exact transformations of right commutators.
We use a single free Haar letter to measure all coefficients of that matrix and distinguish the algebraic image from its Hilbert space closure.

## Statement

Let \(\mathcal A\subseteq N=W^*(\mathcal A)\) be a unital \(*\)-subalgebra in a finite von Neumann algebra with a faithful normal tracial state.
Write \(H=L^2(N,\tau)\), \(\Omega=1\), \(\lambda_a\xi=a\xi\), \(\rho_a\xi=\xi a\) and \(P_\Omega\) for the trace vector projection.
Use
\[
   \mathcal A^e=\mathcal A\otimes_{\mathbb C}\mathcal A^{\rm op},
   \quad N^e=N\bar\otimes N^{\rm op},\quad
   \mathcal H=L^2(N^e,\tau\otimes\tau^{\rm op}).
\]
Write \(\mathcal A=F/I\) for a presentation with generators \(x_1,\ldots,x_n\).
Here \(F\) is a free associative algebra or a free group algebra over \(\mathbb C\).
For a free \(*\)-presentation include the formal adjoint letters as independent algebra generators and impose the full ideal of relations, including the adjoint ones.
Derivations below are complex-linear algebra derivations.
A \(*\)-path has additional real constraints.

For a finite list \(p_1,\ldots,p_m\) generating \(I\) as an ideal, let
\(J\in M_{m,n}(\mathcal A^e)\) be the matrix of the two-sided formal derivatives evaluated in \(\mathcal A\).
Each occurrence of \(x_j\) with prefix \(a\) and suffix \(b\) contributes \(a\otimes b^{\rm op}\) to \(J_{ij}\), with its scalar coefficient.
For \(x_j^{-1}\) use \(-a x_j^{-1}\otimes(x_j^{-1}b)^{\rm op}\).
With infinitely many defining relations take all finite row lists for the separate observations and intersect their tangent kernels.
Set
\[
 (d_0)_j=x_j\otimes1-1\otimes x_j^{\rm op}.
\]

1. The [conormal sequence](#the-conormal-sequence) is right exact.
   For every bimodule the tangent space is exactly the kernel of \(J\) acting on columns, and the inner directions form the image of \(d_0\).
   This realizes the upper triangular maps also for different diagonal representations, with the corresponding two actions.
   Rational inversions extend the calculation on the actual full-pivot charts with the additional descent condition for any further quotient.
2. On \(\mathcal H\) use the ordinary left multiplication by the entries of \(J\).
   Its action, adjoint, kernel and full singular law with summed trace can be recovered by quadratic measurements in a free extension, using just **one** further Haar unitary \(z\) free from \(N\).
   The measurements are Levi forms of regularized logarithms of upper triangular variations of the defining rows with test directions in \(\mathcal A z\mathcal A\), here meaning their linear span.
   They include reference directions in the outputs, as specified below.
   At unitary word relations they can alternatively use the normal forms of the cycle pencils in [C838](Yin_C_A0838_v1.md#gluing-several-relation-pencils-at-one-vertex).
3. For each relation there is an exact gauge
   \[
        [\rho_{p_i},K]=\sum_j[\rho_{x_j},\Psi_{ij}(K)]=0,\qquad
        \Psi_{ij}(K)=\sum_{a,b}c_{ab}\rho_a K\rho_b
              \quad\text{if }J_{ij}=\sum_{a,b}c_{ab}a\otimes b^{\rm op}.
                                                                        \tag{1}
   \]
   This holds on every two-sided operator ideal, in particular on all finite-rank operators, and on the corresponding algebraic quotients of \(\mathcal B(H)\).
   Under the [specified antiunitary](#the-right-action-and-the-gauges), the Hilbert–Schmidt maps
   \[
       (K_i)_i\longmapsto(\sum_i\Psi_{ij}(K_i))_j,\qquad
       (T_j)_j\longmapsto\sum_j[\rho_{x_j},T_j]
   \]
   are \(J^*\) and \(d_0^*\).
   The Hilbert–Schmidt closure of the finite-rank gauge image corresponds to \((\ker J)^\perp\).
   This says nothing by itself about the exact image in the finite-rank ideal.
4. For a finite presentation of a discrete group, \(F=\mathbb C F_n\), \(p_i=r_i-1\), the one-sided affiliated tangent space with right augmentation is the cocycle space \(Z^1(G;L^0(\mathcal N(G)))\) in the group representation.
   For the regular trace the [normalized two-sided operator](#why-the-regular-trace-transfers-the-whole-fox-matrix) is obtained from the one-sided Fox matrix by a trace-preserving diagonal embedding.
   Their joint spectral calculus in the corresponding unitary coordinates agrees, including the inner columns.
   In particular the dimension of the tangent space over the coefficient von Neumann algebra is \(\beta_1^{(2)}(G)+1\) for infinite \(G\), and \(\beta_1^{(2)}(G)+1-1/|G|\) for finite \(G\).

## Argument

### The conormal sequence

Compare [Bergman and Dicks, Section 1](../literature/pdf/BD78--journal.pdf#page=5) for the differentiated presentation and [equation (11)](../literature/pdf/BD78--journal.pdf#page=9) for the quotient relations.
For a unital complex algebra \(B\), take
\[
  \Omega^1(B)=\ker(B\otimes_{\mathbb C} B\xrightarrow{m} B),\qquad
                  d x=x\otimes1-1\otimes x
\]
with the outer bimodule actions.
A derivation \(\delta\) to a \(B\)-bimodule gives the map \(\sum a_i\otimes b_i\mapsto\sum\delta(a_i)b_i\) on this kernel.
Left linearity uses \(\sum a_i b_i=0\).
It is unique since \(\sum a_i\otimes b_i=\sum (da_i)b_i\) there.
For a tensor on the right of a bimodule \(M\), use \(v\cdot(a\otimes b^{\rm op})=b v a\).
Thus the middle term below is also \(\mathcal A\otimes_F\Omega^1(F)\otimes_F\mathcal A\), via \(\omega\otimes(a\otimes b^{\rm op})\mapsto b\otimes\omega\otimes a\).
The sequence is
\[
 I/I^2\ \xrightarrow{p\mapsto dp}\,
 \Omega^1(F)\otimes_{F^e}\mathcal A^e
 \ \longrightarrow\ \Omega^1(\mathcal A)\ \longrightarrow 0.         \tag{2}
\]
The product rule kills \(d(I^2)\) after base change.
The map on \(I/I^2\) is bimodule-linear, since terms containing the undifferentiated relation vanish on base change.
Quotienting the middle term by the image gives exactly the universal module for derivations of \(F\) vanishing on \(I\), by the preceding formula.
These are precisely derivations of \(\mathcal A\) into any \(\mathcal A\)-bimodule, proving right exactness with no left injectivity claim.

The free derivation has arbitrary values on the generators.
For a group letter the rule for inverses follows by differentiating \(x x^{-1}=1\), and respects both cancellation orders.
This gives a free bimodule on the \(dx_j\) and, using left \(\mathcal A^e\)-coefficients, the rows of (2) are exactly \(J_{ij}\).
The relation \(Jd_0=0\) holds since \(\delta(x)=x h-h x\) differentiates a zero relation to zero.
In particular it holds in \(\mathcal A^e\) by using the free bimodule and its generator for \(h\).
If all finite lists are used, any relation is a finite linear combination of multiples of the defining rows after differentiation, so the indicated intersection suffices.

For homomorphisms \(\pi_1,\pi_2\) into two diagonal corners and a compatible rectangular bimodule, the matrix
\[
                  \begin{pmatrix}\pi_1(x)&\delta(x)\\0&\pi_2(x)\end{pmatrix}
\]
respects multiplication exactly when \(\delta(ab)=\pi_1(a)\delta(b)+\delta(a)\pi_2(b)\).
This is an algebra statement, and it imposes no assertion that the upper triangular homomorphism preserves adjoints.
If both diagonal images of a square pivot \(D\) are invertible, the upper right inverse entry is \(-\pi_1(D)^{-1}\delta(D)\pi_2(D)^{-1}\).
Thus one obtains extension to the universal localization at such pivots by the triangular representation itself, in agreement with [Bergman and Dicks, Section 2.1](../audits/literature/BD78/Yin_U001.md#f0001-derivation-extension-20261012).
The same inverse rule occurs in the free-field difference calculus of [Kaliuzhnyi-Verbovetskyi and Vinnikov](../audits/literature/KV12/Yin_U001.md#kv12-rational-difference-differential).
For a quotient of the localization the two representations must factor and the upper right entry must annihilate the additional ideal.
This condition is necessary and sufficient by the matrix display.

### Quadratic measurements of the whole operator

Take the reduced free product of \(N\) with the Haar circle as in [C839](Yin_C_A0839_v1.md#gluing-the-tracial-data).
For \(a,b,c,d\in N\), freeness and centering give
\[
  \langle a z b,c z d\rangle
   =\tau(a^*c)\tau(d b^*).
\]
Here the first entry is conjugate linear.
Thus \(a\otimes b^{\rm op}\mapsto a z b\) extends to a unitary from \(\mathcal H\) onto the closed span of \(N z N\).
Left multiplication by \(c\otimes d^{\rm op}\) becomes \(h\mapsto c h d\).
The span with \(a,b\) in \(\mathcal A\) is dense by tracial \(L^2\) density in both tensor factors.

Put \(X_j(t)=\left(\begin{smallmatrix}x_j&t h_j\\0&x_j\end{smallmatrix}\right)\), using formal independent adjoint letters when necessary.
With a reference vector \(k=(k_i)\) in the same span, use the column whose rows are
\[
           p_i(X(t))+t E_{12}\otimes k_i .
\]
This is exactly \(t\) times the column with upper right entries \((Jh)_i+k_i\), all other entries zero.
In the free product the entries \(h_j,k_i\) denote the images of their tensors.
If \(L(t)\) denotes this column, then
\[
             2\partial_{\bar t}\partial_t F_1(L(t))\big|_{t=0}
                              =\|Jh+k\|_2^2 .                        \tag{3}
\]
Indeed the Gram term in the trace logarithm starts with \(|t|^2\), and the column trace is summed.
Alternatively take \(F_\epsilon(L(\epsilon t))-F_\epsilon(0)\) at any \(\epsilon>0\), giving exactly the same function of \(t\).
The positive-scale evaluation is determined by the marked law of the extended tuple, itself determined by the original affine data by [C832](Yin_C_A0832_v1.md#decision-reviewed-normal-logarithm) and the reduced rule.
The reference coordinates are available by evaluating linear combinations of the same words with that one free letter.

At \(k=0\) polarization gives \(J^*J\).
Using \(k,ik\) also gives the matrix coefficients of \(J\) against all reference directions.
Every entry acts boundedly on \(\mathcal H\), so the entire operator is recovered.
The coefficient trace is obtained on the identity vectors in \(\mathcal H\), one per coordinate, and gives the singular law and kernels by spectral calculus.
For a unitary presentation each word also has an affine cycle realization by assigning at an edge either \(a=1,b=x_j\) or \(a=x_j,b=1\).
Repeat the same direction at repeated letters.
At satisfied relations [C838, (4)](Yin_C_A0838_v1.md#gluing-several-relation-pencils-at-one-vertex) gives the same row derivatives with signs and factors \(-1/\sqrt{N_0 m_i}\), for \(N_0\) vertices and cycle lengths \(m_i\).
In the normalized output coordinates the target of the residual column is unrestricted because the residual is zero.
An arbitrary reference can be supplied on the last row of each cycle, since after the unitary gauges the constant input is repeated and the output is averaged with these nonzero factors.
One may take the normal Hessian of [C832, (2)](Yin_C_A0832_v1.md#a-perturbation-at-the-regularization-scale) and undo these known weights by using separate rows or by testing the reference coefficients.
No independence of the repeated positions is assumed.

### The right action and the gauges

Use the identification in [CS05, (1.1)–(1.2)](../literature/pdf/CS05--arxiv-v1.pdf#page=3) and [the actions in (2.18)](../literature/pdf/CS05--arxiv-v1.pdf#page=18).
There is a second unitary
\[
      \mathcal H\longrightarrow\mathcal S_2(H),\qquad
      a\otimes b^{\rm op}\longmapsto\lambda_a P_\Omega\lambda_b .
\]
The rank-one operator sends \(\xi\) to \(a\,\tau(b\xi)\), so its Hilbert–Schmidt pairings give \(\tau(a^*c)\tau(d b^*)\) as above.
The rank-one tensors span a dense subspace.
Allowing \(a,b\in L^2(N)\) gives every rank-one operator by this functional formula, interpreted by continuity.
Thus the finite-rank ideal corresponds to the algebraic tensor product of the two \(L^2\) spaces, not merely to tensors supported on group elements.
Right multiplication on \(\mathcal H\) by \(c\otimes d^{\rm op}\) becomes \(T\mapsto\rho_c T\rho_d\), since it sends the displayed operator to that of \(ac\otimes(db)^{\rm op}\).
Consequently the first map of (1) on relation inputs is right multiplication of rows by \(J\), and the boundary is right multiplication of rows by \(d_0\).
Now identify the rows with columns by taking the adjoint entry by entry in the tracial \(L^2(N^e)\) space.
This is antiunitary and changes these two maps to left multiplication by \(J^*,d_0^*\).
The adjoint here is in the tensor algebra.
This order is essential when passing between a bilinear trace pairing and a Hilbert space orthogonal complement, compare the [pairing convention for CS05](../audits/literature/CS05/Yin_U001.md#general-tuple-applicability-and-pairing-correction).
Density of finite-rank inputs in Hilbert–Schmidt norm now gives the claimed closure.

For the exact identity on bounded operators use \(\rho_{ab}=\rho_b\rho_a\) and
\[
 [AB,K]=[A,BK]+[B,KA],\qquad [A^{-1},K]=-[A,A^{-1}KA^{-1}].
\]
The occurrence with prefix \(a\) and suffix \(b\) contributes \([\rho_{x_j},\rho_a K\rho_b]\), and a negative occurrence contributes the prescribed inverse term.
Linearity proves (1), including independence of the tensor expression by bilinearity.
A two-sided ideal is preserved by each term, so the identities also descend to the indicated quotients.
This argument gives exact algebraic syzygies for all \(K\), while the Hilbert space closure calculation is only about approximation in that norm.

### Why the regular trace transfers the whole Fox matrix

For the group presentation first use a left module \(M\) with right action through the augmentation.
We use [Fox, equations (1.2)′, (1.5) and (1.6)](../literature/pdf/Fox53--journal.pdf#page=4) and [Section 2, (2.1)–(2.2)](../literature/pdf/Fox53--journal.pdf#page=5) after extending scalars and evaluating the word coefficients in the group.
The rule for the derivation on a group word is the cocycle rule \(c(gh)=c(g)+g c(h)\), with \(c(g^{-1})=-g^{-1}c(g)\).
It gives
\[
        c(w)=\sum_j \frac{\partial w}{\partial x_j}c(x_j),
\]
where the ordinary left Fox derivatives are the prefixes for positive occurrences and the negatives of the prefixes including the inverse letter for negative occurrences.
This is exactly \((\mathrm{id}\otimes\mathrm{aug})J\) for the relations, and vanishing on them is precisely descent of the cocycle to \(G\).
Take \(M=L^0(\mathcal N(G))\) with left multiplication.
Inner cocycles have the form \(((x_j-1)\xi)_j\).
Using \(\mathcal N(G)\) for bounded operators or \(L^2\) for Hilbert space vectors gives the same kernel projection and ranks for the Fox matrix, by the affiliated inverse on the support.

In the two-sided module use \(c(g)=\delta(g)g^{-1}\).
Now
\[
 c(gh)=c(g)+\Phi(g)c(h),\qquad
 \Phi(g)=x_g\otimes(x_g^{-1})^{\rm op},\qquad
 c(x_j)=(1\otimes(x_j^{-1})^{\rm op})\delta(x_j).
\]
This change of column coordinates is unitary.
At the relators \(r_i=e\) it gives \(J=\Phi(J_{\rm Fox})\,U_0\), with \(U_0\) the displayed diagonal change and \(\Phi\) applied entrywise.
It gives \(U_0 d_0=(\Phi(x_j)-I)_j\) for the inner column, using \(x_j\) also for the marked group element.
Indeed the product of \((x_j^{-1})^{\rm op}\) with \(x_j^{\rm op}\) is the identity.
For the group trace the word expectation of \(\Phi(g)\) is precisely \(\delta_{g,e}\), so it extends by the tracial \(L^2\) identification to a normal trace-preserving embedding of \(\mathcal N(G)\) in \(N^e\).
All assertions on ranks, singular laws and graphs now follow from [preservation under inclusion](Yin_C_A0836_v1.md#inclusions) applied to these matrices in the indicated coordinates.

Finally [Peterson and Thom, Theorem 2.2 and Remark 2.3](../audits/literature/PT11/Yin_U001.md#rank-dense-and-affiliated-cohomology) give dimension \(\beta_1^{(2)}(G)\) for the affiliated cocycles modulo inner cocycles.
The inner column has kernel projection onto the invariant vectors in \(\ell^2(G)\), of trace zero for infinite \(G\) and \(1/|G|\) for finite \(G\).
Its image on affiliated columns is a projection summand, so adding its dimension gives the stated tangent dimension.
A group presentation is needed for this last comparison.
The general bimodule calculation never assumes that right multiplication by a word can be replaced by its augmentation.

## Current assessment

[Selected decision](#decision-reviewed-conormal)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T02:04 |
| status | open |
| reason | The free-letter measurement, exact gauge formulas and two module identifications await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The right-exact presentation sequence, derivations, conormal measurements, finite-rank adjunction and group dimensions. |
| argument | [Argument](#argument) | Universal property, inverse rules, the two Hilbert realizations and logarithmic cocycle coordinates. |
| dependency | [C832](Yin_C_A0832_v1.md#decision-reviewed-normal-logarithm) | Recovery of the marked law and normal Hessian. |
| dependency | [C836](Yin_C_A0836_v1.md#decision-reviewed-two-windows) | Faithful inclusion preserving spectral and affiliated operations. |
| dependency | [C838](Yin_C_A0838_v1.md#decision-reviewed-relation-metrics) | The normalized cycle coordinates for the affine version of the measurement. |
| dependency | [C839](Yin_C_A0839_v1.md#decision-reviewed-reduced-graph-law) | Construction of the tracial free product and the mixed law for the test letter. |
| dependency | [PT11](../audits/literature/PT11/Yin_U001.md#rank-dense-and-affiliated-cohomology) | Theorem 2.2 and Remark 2.3 for the dimension of first affiliated cohomology. |
| support | [BD78](../audits/literature/BD78/Yin_U001.md#f0001-derivation-extension-20261012) | The derivation rule at universal localization. |
| support | [KV12](../audits/literature/KV12/Yin_U001.md#kv12-rational-difference-differential) | The product and inverse rules for free-field differences. |
| support | [CS05](../audits/literature/CS05/Yin_U001.md#general-tuple-applicability-and-pairing-correction) | Comparison with the adjoint needed for Hilbert–Schmidt orthogonality. |

### Decision reviewed-conormal

| Field | Value |
| --- | --- |
| date | 2026-12-20T02:12 |
| status | proved |
| reason | The two tensor identifications transport the row differential and its adjoint with the correct order. The diagonal map at the group trace identifies the normalized Fox complex. The finite-rank image itself is distinguished from its Hilbert space closure. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The right-exact presentation sequence, derivations, conormal measurements, finite-rank adjunction and group dimensions. |
| argument | [Argument](#argument) | Universal property, inverse rules, the two Hilbert realizations and logarithmic cocycle coordinates. |
| dependency | [C832](Yin_C_A0832_v1.md#decision-reviewed-normal-logarithm) | Recovery of the marked law and normal Hessian. |
| dependency | [C836](Yin_C_A0836_v1.md#decision-reviewed-two-windows) | Faithful inclusion preserving spectral and affiliated operations. |
| dependency | [C838](Yin_C_A0838_v1.md#decision-reviewed-relation-metrics) | The normalized cycle coordinates for the affine version of the measurement. |
| dependency | [C839](Yin_C_A0839_v1.md#decision-reviewed-reduced-graph-law) | Construction of the tracial free product and the mixed law for the test letter. |
| dependency | [PT11](../audits/literature/PT11/Yin_U001.md#rank-dense-and-affiliated-cohomology) | Theorem 2.2 and Remark 2.3 for the dimension of first affiliated cohomology. |
| support | [BD78](../audits/literature/BD78/Yin_U001.md#f0001-derivation-extension-20261012) | The derivation rule at universal localization. |
| support | [KV12](../audits/literature/KV12/Yin_U001.md#kv12-rational-difference-differential) | The product and inverse rules for free-field differences. |
| support | [CS05](../audits/literature/CS05/Yin_U001.md#general-tuple-applicability-and-pairing-correction) | Comparison with the adjoint needed for Hilbert–Schmidt orthogonality. |
| support | [Fox53](../literature/pdf/Fox53--journal.pdf#page=4) | Printed pp. 549–551 on the augmented derivative and free partial derivatives. |
| support | [CS05](../literature/pdf/CS05--arxiv-v1.pdf#page=3) | Equations (1.1)–(1.2) and (2.18) for the Hilbert–Schmidt identification and tensor actions. |
| review | [R795](../audits/reviews/Yin_R_A0795_v1.md#finding) | Independent full check of all four parts including the source conventions and right multiplication. |
