---
author: Yin
---

# Simultaneous recovery from adaptive channel observations

<a id="statement"></a>
## A common exceptional space and bounded recovery maps

Use a finite list of strictly expanding pencils with active noise over the same finite extension \(F/\mathbb C(z)\), with the same letters as in the [row quotient](Yin_C_F0488_v1.md#statement).
Use
\[
           M_a=D_a+\sum_j B_{aj}s_j,\qquad 1\le a\le l ,
\]
of sizes \(q_a\).
After removing the tuples equivalent over \(F\) to complex constants, require the remaining tuples to be pairwise inequivalent under [the two channel basis changes](Yin_C_F0489_v1.md#statement).
A single tuple always qualifies.

Evaluate at [independent Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) under (L-off) and (D-trunc), with any coupling across sizes.
Use arbitrary sets \(O_n\) obtained by removing \(o(n)\) sites and the restrictions \(X_{jn}\) of the input matrices to \(O_n\).
Write \(H_n=\mathbb C^{O_n}\).
In what follows \(\omega\) is any sheet point over a fixed compact set of base points off a finite exceptional set determined only by the pencils and the constructions below.
Use the evaluated matrices
\[
       M_{an}(\omega)=D_a(\omega)\otimes I_{H_n}
                        +\sum_j B_{aj}(\omega)\otimes X_{jn}.
\]
Allow arbitrary matrices \(K_{an}(\omega)\) whose ranges are contained in fixed spaces \(J_{an}\subset H_n^{q_a}\), independent of \(\omega\).
No norm or measurability condition is needed for the corrections in this pathwise assertion.

Almost surely the following holds for **all** such restrictions and corrections and any \(h_n\ge1\) tending to infinity.
For any subspace \(U\subset H_n\) there is a common space \(V_n(U)\subset H_n\), independent of \(\omega\), of dimension at most
\[
                C\left(\dim U+\sum_a\dim J_{an}\right)+o(n).            \tag{1}
\]
The construction can be made additive in \(U\), so \(V_n(U+U')=V_n(U)+V_n(U')\) and
\(\dim V_n(U)-\dim V_n(0)\le C\dim U\).
The exceptional \(o(n)\) term can be bounded independently of the corrections, levels and observations for the given restrictions and cutoffs.

For each \(a\) take any finite number of vectors \(x_{ad}\in H_n^{q_a}\), writing \(x_{adi}\) for their channel components.
An observation is
\[
       w=\sum_{a,d,i}\alpha_{adi} x_{adi},\qquad
       e_{ad}=(M_{an}(\omega)-K_{an}(\omega))x_{ad} .
\]
For **every** \(a,i\) we have
\[
     \operatorname{dist}\left(\sum_d\alpha_{adi} x_{ad},V_n(U)^{q_a}\right)
          \le C h_n\left(\operatorname{dist}(w,U)
                        +\sum_{b,d,i'}|\alpha_{bdi'}|\|e_{bd}\|\right). \tag{2}
\]
All coefficients, counts and vectors may depend on the point, the matrices and each other.
The constants are independent of their choices.
For a tuple equivalent to constants we even have
\[
                 \operatorname{dist}(x_{ad},V_n(0)^{q_a})
                                             \le C h_n\|e_{ad}\| .      \tag{3}
\]
The assertions apply separately to the transposed family and to the adjoints, with their corresponding range spaces.

For one pencil and one vector, observing any unit combination of the channels recovers the entire vector in (2) up to a fixed factor, by choosing a coefficient of modulus at least \(1/\sqrt{q_1}\).
For several vectors, (2) recovers them on the row span of the observation coefficients, with the corresponding conditioning cost given below.
This addresses the [channel problem](../ledger/Yin_L_F0080_v9.md#channel) for [F0012](../tasks/Yin_T_F0012_v4.md#axis-b-operators).
A separate [strategy for a polynomial realization](../ledger/Yin_L_F0080_v13.md#lifting) also suggested clipping an inverse after passing to a quotient by small ranks.

<a id="density"></a>
## Interpolating on generators

Put \(A=\mathcal D\otimes_{\mathbb C}F\) as in the row quotient.
For every triple \(a,i,k\), with \(1\le i,k\le q_a\), there is a single \(r=r_{aik}\in A\) such that for each \(b\) and \(1\le j\le q_b\),
\[
        r e_j^{\mathsf T}
          = \mathbf1_{\{a=b,\,i=j\}} e_k^{\mathsf T}
                          +P_{aik,bj} M_b                              \tag{4}
\]
for some row \(P_{aik,bj}\in A^{1\times q_b}\).
The constant coordinate row on the right is omitted when the indicator is zero.

To prove this let \(y_{bj}\) be the class of \(e_j^{\mathsf T}\) in \(V_{M_b}\).
Omit zero quotients for now.
The nonzero ones are simple with coordinate classes independent over \(F\), and every endomorphism is multiplication by a scalar in \(F\).
There are no nonzero maps between distinct ones, by the equivalence hypothesis and the result on maps of the quotients.
Thus one element of \(A\) can send the \(y_{bj}\) simultaneously to arbitrary prescribed elements of their respective modules.

Here is the finite interpolation argument, a form of [Jacobson density](Yin_C_F0423_v1.md#flag).
List the coordinate classes in any order and proceed by induction.
For the first entry its orbit is full by simplicity.
For the next entry the orbit of the whole list projects onto the product for the earlier entries by induction.
Its kernel under that projection, viewed in the last module, is either full or zero.
In the first case the whole orbit is full.
In the second case it is the graph of an \(A\)-linear map from the earlier product to the last module.
Such a map is a sum of scalar maps from the copies of that same module and zero on all others.
Taking the orbit point from the identity would express the last class as an \(F\)-combination of earlier classes from that module, a contradiction.
This proves interpolation.
Prescribe the image of \(y_{ai}\) to be \(y_{ak}\) and the other images zero.
The zero quotients impose no conditions.
This proves (4) by the definition of the row span.
If \(V_{M_a}=0\), use also the identity
\[
                               Q_a M_a=I_{q_a}                         \tag{5}
\]
over \(A\).

<a id="rank"></a>
## Transfer of a fixed list of identities

In (4) and (5) present every \(r,P,Q\) as a finite sum \(\sum_\lambda f_\lambda R_\lambda\) with \(f_\lambda\in F\) and fixed matrices \(R_\lambda\) over \(\mathcal D\).
Use ordinary rational expressions defined at the free tuple for the latter, and evaluate all inverses by Moore–Penrose inverses at finite matrices.
By the [finite identity bound](Yin_C_F0477_v1.md#statement) and [array conclusions](Yin_C_F0477_v1.md#arrays) the following hold on one event of probability one.

* For each such matrix expression the finite singular laws are tight on the full inputs.
* For each identity the coefficients of its difference, in a complex basis of the finite span of the functions in the expanded identity, are expressions of rank \(o(n)\) on the full inputs.
  Indeed they vanish separately at the free tuple by the algebraic tensor product.

Both assertions persist after restricting to \(O_n\).
To verify this simultaneously in the restrictions, zero the rows and columns of removed sites in each full input, keeping the original size.
Their differences from the originals have ranks at most \(2|O_n^c|\).
By the [rank ideal argument](Yin_C_F0477_v1.md#relations) the same \(o(n)\) conclusion holds for every fixed expression, since the Moore–Penrose equations persist and determine the inverse uniquely in the quotient.
In particular singular counts at each threshold can change by at most \(o(n)\), by the variational principle on the kernel of the difference.
The evaluations in the padded model are direct sums with the evaluations on \(O_n\), giving both assertions there.

Clip each evaluated \(R_\lambda\) above \(h_n\) by setting its singular values larger than \(h_n\) to zero.
The change has rank \(o(n)\) by tightness.
Every coefficient of every identity difference still has rank \(o(n)\) by subadditivity and the rank bound for products.
Let \(\mathcal E_n\subset H_n\) be the sum of the ranges of all those coefficient errors, taking individual output channels.
Thus \(\dim\mathcal E_n=o(n)\), and the whole difference after specialization has range in the corresponding copies of \(\mathcal E_n\), for every \(\omega\).
Denote by \(\widehat r,\widehat P,\widehat Q\) the specialized sums with clipped matrices.
Their norms are bounded by \(C h_n\) uniformly on the indicated compact sets, by [regular evaluation on all sheets](Yin_C_F0423_v1.md#curve), excluding poles of the finite lists including the coefficient bases.

<a id="estimate"></a>
## Costs for one or several observations

Take for \(V_n(U)\) the sum of \(\mathcal E_n\) and the following images, using the individual **clipped matrices** before multiplying by any functions of the point.

1. For each \(r\) include the images of \(U\) under its matrices.
2. For each \(P_{aik,bj}\) include the images of \(J_{bn}\) under its matrices.
3. For \(Q_a\) include every channel projection of the images of \(J_{an}\) under its matrices.

There are finitely many such maps fixed for the entire family of observations.
This proves (1) and the additivity assertions.
Apply the clipped (4) to \(x_{bd}\), multiply by \(\alpha_{bdj}\) and sum over \(b,d,j\).
Modulo \(V_n(0)\) this gives
\[
          \sum_d\alpha_{adi} x_{adk}
                \equiv \widehat r_{aik} w
                         -\sum_{b,d,j}\alpha_{bdj}\widehat P_{aik,bj} e_{bd}.
\]
Indeed the errors and the contributions of all \(K_{bn}\) are in that space.
The image of \(\pi_U w\) under \(\widehat r_{aik}\) lies in \(V_n(U)\).
Apply the norm bounds and combine over \(k\) to obtain (2).
The same use of (5) proves (3).
For transposes take the coefficient transposes, whose equivalences correspond by transposing the two-sided changes and inverting as needed.
The [transpose expansion](Yin_C_F0424_v1.md#pairs) holds, and the transposed inputs satisfy the same array hypotheses.
Conjugating the transposed estimates gives the adjoint assertion, with conjugated spaces.

More explicitly, for any finite list of observations \(w_t\) of the same vectors with coefficients \(\alpha_{tadi}\), let \(\epsilon_t\) denote the right side of (2) for observation \(t\).
For fixed \(a\) form the matrix \(B\) with rows \((\alpha_{tadi})_d\) indexed by \(t,i\), and denote the matrix of columns \(x_{ad}\) by \(Y\).
If \(B\ne0\) with least **positive** singular value \(\sigma\), then
\[
       \operatorname{dist}(Y v,V_n(U)^{q_a})
                 \le \sigma^{-1}\left(q_a\sum_t\epsilon_t^2\right)^{1/2}
             \quad (\|v\|\le1,\ v\in\operatorname{ran}B^{\mathsf T}) .
\]
Indeed write \(v=B^{\mathsf T}u\) with \(\|u\|\le1/\sigma\) and apply (2) and Cauchy–Schwarz.
There is no complex conjugation of the observation coefficients in the range condition.
Even when the matrix has deficient rank the same space works for the combinations recovered in this way.

## Current assessment

[Selected decision](#decision-adaptive-reviewed)

## Assessment history

### Decision adaptive-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-16T00:31 |
| status | open |
| reason | Simultaneous interpolation on a finite list of simple modules gives a fixed list of identities. Clipping their finite coefficients costs a common exceptional space of sublinear dimension. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Adaptive observations](#statement) | Uniform spaces for arbitrary families of observations, arbitrary corrections of fixed range and all regular levels. |
| argument | [Interpolation](#density) | Simultaneous action on independent coordinate classes and separated identities. |
| support | [Common errors](#rank) | Coefficient bases, restrictions of the inputs, clipping and ranges of the errors. |
| support | [Recovery bounds](#estimate) | Subspace images, individual rows, transpose, adjoint and conditioning. |
| dependency | [Row quotient](Yin_C_F0488_v1.md#statement) | Simple row quotients and independent coordinate classes. |
| dependency | [The two channel basis changes](Yin_C_F0489_v1.md#statement) | Classification of zero quotients and maps, scalar endomorphisms and inequivalence. |
| dependency | [Independent Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Input hypotheses and cross-size convention. |
| dependency | [Channel problem](../ledger/Yin_L_F0080_v9.md#channel) | Origin of the channel observation question only. |
| dependency | [F0012](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Rational and matrix scope. |
| dependency | [Strategy for a polynomial realization](../ledger/Yin_L_F0080_v13.md#lifting) | Provenance of a clipping proposal, without a proof premise. |
| dependency | [Jacobson density](Yin_C_F0423_v1.md#flag) | Attribution for density, with direct finite interpolation here. |
| dependency | [Finite identity bound](Yin_C_F0477_v1.md#statement) | Transfer of free identities as rank estimates. |
| dependency | [Array conclusions](Yin_C_F0477_v1.md#arrays) | Tightness and vanishing rank fraction at the full inputs. |
| dependency | [Rank ideal argument](Yin_C_F0477_v1.md#relations) | Rank ideal and uniqueness for Moore–Penrose operations. |
| dependency | [Regular evaluation on all sheets](Yin_C_F0423_v1.md#curve) | Uniform bounds off a fixed finite exceptional set. |
| dependency | [Transpose expansion](Yin_C_F0424_v1.md#pairs) | Expansion for the transposed pencils. |

### Decision adaptive-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-16T00:36 |
| status | proved |
| reason | The finite interpolation argument works for all inequivalent nonzero modules and imposes no restriction on zero modules. Clipping and coefficient errors cost a single space independent of the parameter and observations. Independent inspection confirms the uniformity and the conditioning estimate. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Adaptive observations](#statement) | Uniform spaces for arbitrary families of observations, arbitrary corrections of fixed range and all regular levels. |
| argument | [Interpolation](#density) | Simultaneous action on independent coordinate classes and separated identities. |
| support | [Common errors](#rank) | Coefficient bases, restrictions of the inputs, clipping and ranges of the errors. |
| support | [Recovery bounds](#estimate) | Subspace images, individual rows, transpose, adjoint and conditioning. |
| dependency | [Row quotient](Yin_C_F0488_v1.md#statement) | Simple row quotients and independent coordinate classes. |
| dependency | [The two channel basis changes](Yin_C_F0489_v1.md#statement) | Classification of zero quotients and maps, scalar endomorphisms and inequivalence. |
| dependency | [Independent Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Input hypotheses and cross-size convention. |
| dependency | [Channel problem](../ledger/Yin_L_F0080_v9.md#channel) | Origin of the channel observation question only. |
| dependency | [F0012](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Rational and matrix scope. |
| dependency | [Strategy for a polynomial realization](../ledger/Yin_L_F0080_v13.md#lifting) | Provenance of a clipping proposal, without a proof premise. |
| dependency | [Jacobson density](Yin_C_F0423_v1.md#flag) | Attribution for density, with direct finite interpolation here. |
| dependency | [Finite identity bound](Yin_C_F0477_v1.md#statement) | Transfer of free identities as rank estimates. |
| dependency | [Array conclusions](Yin_C_F0477_v1.md#arrays) | Tightness and vanishing rank fraction at the full inputs. |
| dependency | [Rank ideal argument](Yin_C_F0477_v1.md#relations) | Rank ideal and uniqueness for Moore–Penrose operations. |
| dependency | [Regular evaluation on all sheets](Yin_C_F0423_v1.md#curve) | Uniform bounds off a fixed finite exceptional set. |
| dependency | [Transpose expansion](Yin_C_F0424_v1.md#pairs) | Expansion for the transposed pencils. |
| review | [Independent review](../audits/reviews/Yin_R_F0494_v1.md#finding) | All inequalities, variable observations, restrictions, transpose, adjoint and the uses of the classification, separately checked in R0493. |
