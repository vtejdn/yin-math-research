---
author: Yin
---

# Almost-sure local comparison with a fixed number of inverse singular logarithms

<a id="statement"></a>
## A strict pencil without a principal invertibility assumption

Use [the independent Hermitian arrays, strict tuple and ordinary sites](Yin_C_F0502_v1.md#statement) there with (L-off), (D-trunc) and arbitrary coupling across sizes.
Write \(M=I_n\otimes A_0+\sum_j W_j\otimes A_j\) of order \(qn\), evaluated on the sheets of the fixed finite extension.
Assume some noise coefficient is active.
For the free standard semicircular tuple \(s\), put
\[
  l(\omega)=(\tau\otimes\operatorname{tr}_q)
       \log\left|1\otimes A_0(\omega)+\sum_j s_j\otimes A_j(\omega)\right|,
       \qquad \mathcal T=(\mathbb C^q)^T
\]
with the site space extended by zero.
Use \(b=\log n\), \(h=\lceil400 q^2 b\rceil\), and \(p=2r-1\) for the smallest rank \(r\) of an active coefficient over the field.
Work pathwise on the sizes where \(M\) is invertible over the field, ignoring singular evaluations.
Neither the number of such sizes nor the invertibility of \(M_{T,T}\) is assumed.

Almost surely the following conclusions hold.
For every pair of spaces \(X,Y\) containing \(\mathcal T\), of dimension sum \(d=o(n)\), with [column and adjoint row conventions and exterior degrees](Yin_C_F0508_v1.md#statement) \(u=o(n)\) there, write
\[
     C=\pi_{X^\perp}M^{-1}|_{Y^\perp},\quad
     J_k(C)=\sum_{i=1}^k\log^+s_i^\downarrow(C),\quad
     \beta_{X,Y}=n^{-1}\log B(M).
\]
Use one fixed list of generators across sizes and one pair of exterior expressions per size across all levels and sheets.
The spaces can depend on the whole sample, and level-independent spaces are always eligible at these dimensions.
For every \(k=o(n)\) with \(k\ge h\),
\[
       \frac1n \log|\det M|+\frac1n J_k(C)-\beta_{X,Y}
                                              \longrightarrow q l .    \tag{1}
\]
All function limits here are in every finite \(L^v_{\rm loc}\), \(1\le v<\infty\), in planar area using the maximum absolute error over all sheets.
In (1) one may replace \(\beta_{X,Y}\) by a real scalar independent of both level and sheet, possibly depending on the size, sample and spaces.

There exist two level-independent spaces \(V,W\) in the ordinary coordinates of dimension sum \(o(n)\) with the following property.
If in addition \(X\supseteq V\) **or** \(Y\supseteq W\), then (1) holds for **every** \(k=o(n)\) with \(k\ge p\).
Thus for any two such choices of spaces, the corresponding functions \(J_p(C)/n\) differ by constants up to a term tending to zero in all the stated norms.
An analogous comparison holds with \(J_h(C)/n\) without the additional inclusion.

If for each color
\[
                         \frac1n\sum_i\log^+|W_{j,ii}|\to0             \tag{2}
\]
on the path, there is a further option.
Drop both inclusions of \(\mathcal T\) and use \(k\ge h+2q|T|\), \(k=o(n)\), with no other inclusions needed.
In particular \(X=Y=0\) then gives (1) with \(\beta_{X,Y}=0\), using just the full inverse.

For a fixed numerical strictly expanding tuple the assertions specialize to numbers, with the actual \(\beta_{X,Y}\), since the parameter can be taken unused and the spaces constant.
Thus for a numerical tuple under (2), convergence of the normalized log determinant to the finite free value on the full sequence is equivalent almost surely to eventual invertibility and
\[
                 \frac1n J_{h+2q|T|}(M^{-1})\longrightarrow0 .
\]
This is a criterion for the [matrix determinant problem](../tasks/Yin_T_F0013_v2.md#contract), without an a priori least singular value hypothesis.
The result reduces the [potential problem](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) to a bounded number of logarithms per block.
It does not assert that these logarithms are negligible or asymptotically constant.

<a id="ordinary"></a>
## Passing through a singular principal block

Let \(\mathcal B=(M^{-1})_{O,O}\) with \(O=T^c\).
On each compact region of regular levels off a fixed finite set, we will use, outside exceptional sets of base area tending to zero, both
\[
 \lim_{A\to\infty}\limsup_n
     \sup_{\text{remaining points}}\frac1n\sum_{i>h}
                              (\log^+s_i^\downarrow(\mathcal B)-A)^+=0
                                                                         \tag{3}
\]
and
\[
      \log^+s_{p+1}^\downarrow(\pi_{V^\perp}\mathcal B),\qquad
      \log^+s_{p+1}^\downarrow(\mathcal B|_{W^\perp})
                                                        \le 2n/b^4 .   \tag{4}
\]
Projections and restrictions in (4) are in the ordinary coordinates.
The same \(V,W\) work throughout a regular compact exhaustion.
For invertible \(H=M_{T,T}\) over the field, (3) is the ordinary tail estimate and (4) is the [common projection bound](Yin_C_F0507_v1.md#statement), conjugating the transpose space to obtain \(W\).

To cover every invertible \(M\), make the auxiliary change \(H\mapsto H+\delta_n I\) only in the principal block, with deterministic \(0<\delta_n<1/n\).
Denote the resulting full matrix by \(M'\) and the changed principal block by \(H'\).
One can choose the numbers so that almost surely \(H'\) is invertible over the field and so is \(M'\) whenever \(M\) is.
Moreover almost surely eventually on sizes in use
\[
                 \|(M'^{-1})_{O,O}-\mathcal B\|\le1                  \tag{5}
\]
on all sheets over \(|z|\le n\) except area at most \(1/n\).
Indeed for each sample the principal determinant is monic in the change and the full determinant has a nonzero constant term on the indicated event.
The exceptions for field invertibility therefore have one-dimensional Lebesgue measure zero in that variable, and Fubini gives almost every choice at fixed \(n\).
The area of failure of (5), set to zero off the indicated event, tends to zero as the positive change tends to zero at fixed \(n\) by pointwise continuity at invertible evaluations and bounded convergence.
Count undefined inverses as failures on the event.
The probabilities of area above \(1/n\) can thus be made at most \(n^{-3}\).
These tests are measurable by branch charts, evaluation on countable dense sets and integration.

Here are details justifying the ordinary and projection estimates for \(M'\).
In the Schur complement the correction through \(H'\) has both required ranges and uses only the level and the allowed revealed entries, using zero at singular evaluations.
Neither the ordinary block nor the sites have changed.
Thus the ordinary tail and visibility estimates apply directly, giving (3) for the new inverse block.
For (4) apply the proof of [common normalization and selection](Yin_C_F0507_v1.md#scale).
The two kinds of bordered minors are still polynomial expressions of degree \(O(n)\) in the same fixed generators, with coefficients allowed to depend on the input and \(\delta_n\).
At orders one and \(h\) the height comparison and adjugate identities hold verbatim with \(H',M'\).
For the [conditional test](Yin_C_F0507_v1.md#observation), the sites have been selected before the remaining graph marks are revealed.
Therefore the changed principal block and the two off-diagonal blocks touching it are fixed in the conditional product, and every reflected change is the same as before in the ordinary equations.
The score and all choices can use the changed determinants.
The ordinary residual modulo the permitted correction range and the transpose visibility test are unchanged as hypotheses of that argument.
The same conditional failure bound and recovery estimate follow.
Finally the [interpolation](Yin_C_F0507_v1.md#columns) only uses the minor identities and ordinary tail, so gives the original \(n/b^4\) bound with dimensions \(o(n)\).
Transferring by (5) adds at most one to each singular value after either projection.
This gives (3) and (4), since for \(x\ge1\), \(\log(x+1)\le\log x+\log 2\), and for \(x<1\) the new positive log is at most \(\log 2\).

<a id="ordinary-limit"></a>
## Removing the regularization

Work on a path with (3)–(5) on the sets of a countable compact exhaustion.
Take \(P\) to be \(M\) with the rows and columns of \(\mathcal T\) zeroed.
For the option (2) take \(P=M\).
On a common event of probability one the normalized singular laws of \(P\) converge almost everywhere on every sheet to the corresponding free law by [weak singular convergence](Yin_C_F0397_v1.md#weak), Fubini and a rank cost at most \(2q|T|=o(n)\).
The free logarithm has finite trace at each regular level by [the nonshrunk case](Yin_C_F0385_v17.md#statement), since strict expansion precludes shrinkage.
The free functions are measurable by truncating the singular logarithm and using continuity for bounded continuous tests on compact spectral intervals.

On the same event the positive singular logarithms of \(P\) are uniformly integrable with weight \(1/n\) on every regular compact set.
Indeed the [sample power estimate](Yin_C_F0393_v1.md#paths) with exponent \(1/2\) applies to the zero-diagonal arrays, giving a bounded normalized sum of this power.
Principal restriction, tensoring with uniformly bounded fixed-size matrices, and taking a fixed sum preserve the bound by
\[
         s^\downarrow_{i+j-1}(D+E)
                               \le s_i^\downarrow(D)+s_j^\downarrow(E)
\]
from intersecting the subspaces of the two upper bounds.
The drift and retained diagonals are bounded.
For option (2) first omit diagonals above modulus two.
They have vanishing count divided by \(n\) and vanishing normalized sum of \(\log(1+|W_{j,ii}|)\) by (2).
The same singular value inequality bounds their effect on the positive tails using
\(\log(1+x+y)\le\log(1+x)+\log(1+y)\) for \(x,y\ge0\).
In particular \(H_d(P)=o(n)\) in either case whenever \(d=o(n)\), uniformly on the compact set.

For every fixed \(t\) in a countable sequence decreasing from one to zero,
\[
       n^{-1} f_t(P)\longrightarrow
        \frac q2 \int\log(x^2+t^2)\,d\nu_\omega(x)
\]
almost everywhere, with \(\nu_\omega\) the free singular probability, by removal of the positive clip.
The right side tends pointwise to \(q l(\omega)\).
Apply [the prescribed minor estimate (1)](Yin_C_F0508_v1.md#statement) with \(m=qn\).
Its support condition holds by the inclusions of \(\mathcal T\) or by \(P=M\), and its normalized right side tends to zero for each fixed \(t\), since \(d=o(n)\).

We compare \(g_t(C)\) in that estimate with \(J_k(C)\).
For \(x\ge0\) and \(0<t\le1\),
\[
         \left|\tfrac12\log(1+t^2 x^2)-\log^+x\right|
                                                 \le|\log t|+1 .
\]
This costs \(o(n)\) over the first \(k\) values for fixed \(t\).
Beyond \(k\), for every \(A\ge0\) use
\[
        \tfrac12\log(1+t^2 x^2)\le
               \tfrac12\log(1+t^2 e^{2A})+(\log^+ x-A)^+ .
\]
Under the site inclusions \(s_i^\downarrow(C)\le s_i^\downarrow(\mathcal B)\).
Without them \(s_{i+2q|T|}^\downarrow(C)\le s_i^\downarrow(\mathcal B)\) by zero padding and rank.
Thus (3) controls the last sum beyond the respective cutoffs.
If \(p\le k<h\) under the additional projection hypothesis, (4) bounds the missing terms through \(h\) by \(2h n/b^4=o(n)\) in total.
Taking first a large \(A\) and then small \(t\) makes the normalized tail arbitrarily small off the shrinking exceptional area.
This proves (1) in measure on every regular compact in the exhaustion.
The same is true on each bounded disk by exhausting up to null sets.

<a id="norm"></a>
## From area to every finite local power

By the algebraic part of the prescribed minor estimate, \(\beta_{X,Y}\) differs from one scalar per size by a term tending to zero in all the required norms.
Make that replacement in the convergence in measure.
The remaining left side has the centered exponential bounds in (2) of that estimate, so [the fixed exponent criterion](Yin_C_F0506_v1.md#limit) gives convergence in every stated norm, and we may restore the original term.
This argument uses the common event only for the input, ordinary estimates and projection spaces, and works there for every permitted sequence of choices.
It also works on subsequences of the sizes in use.
Subtract the scalar versions to obtain the assertions about changes of spaces.
In the numerical specialization the functions in (1) are constant in the unused variable with the indicated fixed spaces, proving the last claim.

## Current assessment

[Selected decision](#decision-fixed-reviewed)

## Assessment history

### Decision fixed-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-16T02:15 |
| status | open |
| reason | The ordinary inverse can be estimated after an auxiliary change on the omitted block alone. Prescribing small spaces and removing the ordinary regularization then gives the fixed number of logarithms. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Strict block comparison](#statement) | All permitted sequences of spaces and sizes, two cutoffs and the numerical criterion. |
| argument | [Singular principal block](#ordinary) | Proof starting with a principal perturbation and the unchanged conditional test. |
| support | [Regularization and limits](#ordinary-limit) | Positive tails, clipped free law and removal of the inverse regularization. |
| support | [Every local power](#norm) | Centered exponential estimate, exhaustion and comparison of choices. |
| dependency | [The independent Hermitian arrays, strict tuple and ordinary sites](Yin_C_F0502_v1.md#statement) | Input model, sites, visibility and tail with the stated measurable corrections. |
| dependency | [Column and adjoint row conventions and exterior degrees](Yin_C_F0508_v1.md#statement) | Prescribed minor definitions, deterministic bound and both algebraic estimates. |
| support | [Matrix determinant problem](../tasks/Yin_T_F0013_v2.md#contract) | Numerical criterion scope. |
| support | [Potential problem](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Almost-sure potential scope. |
| dependency | [Common projection bound](Yin_C_F0507_v1.md#statement) | One projection and the adjoint orientation. |
| dependency | [Common normalization and selection](Yin_C_F0507_v1.md#scale) | Height and witness arguments applied with the changed principal block. |
| dependency | [Conditional test](Yin_C_F0507_v1.md#observation) | Conditional product and recovery with the changed principal block. |
| dependency | [Interpolation](Yin_C_F0507_v1.md#columns) | Interpolation after the change. |
| dependency | [Weak singular convergence](Yin_C_F0397_v1.md#weak) | Fixed-level singular convergence and Fubini. |
| dependency | [The nonshrunk case](Yin_C_F0385_v17.md#statement) | Finiteness of the free log for each regular tuple. |
| dependency | [Sample power estimate](Yin_C_F0393_v1.md#paths) | Zero-diagonal sample bound with exponent one half. |
| dependency | [The fixed exponent criterion](Yin_C_F0506_v1.md#limit) | Convergence in all local powers from convergence in measure. |

### Decision fixed-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-16T02:23 |
| status | proved |
| reason | The auxiliary change transfers ordinary inverse estimates through singular principal blocks. Prescribed minor comparison and the two tails give the stated almost-sure limits. Independent review checked the cutoff costs, fixed-degree data and simultaneous pathwise scope. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Strict block comparison](#statement) | All permitted sequences of spaces and sizes, two cutoffs and the numerical criterion. |
| argument | [Singular principal block](#ordinary) | Proof starting with a principal perturbation and the unchanged conditional test. |
| support | [Regularization and limits](#ordinary-limit) | Positive tails, clipped free law and removal of the inverse regularization. |
| support | [Every local power](#norm) | Centered exponential estimate, exhaustion and comparison of choices. |
| dependency | [The independent Hermitian arrays, strict tuple and ordinary sites](Yin_C_F0502_v1.md#statement) | Input model, sites, visibility and tail with the stated measurable corrections. |
| dependency | [Column and adjoint row conventions and exterior degrees](Yin_C_F0508_v1.md#statement) | Prescribed minor definitions, deterministic bound and both algebraic estimates. |
| support | [Matrix determinant problem](../tasks/Yin_T_F0013_v2.md#contract) | Numerical criterion scope. |
| support | [Potential problem](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Almost-sure potential scope. |
| dependency | [Common projection bound](Yin_C_F0507_v1.md#statement) | One projection and the adjoint orientation. |
| dependency | [Common normalization and selection](Yin_C_F0507_v1.md#scale) | Height and witness arguments applied with the changed principal block. |
| dependency | [Conditional test](Yin_C_F0507_v1.md#observation) | Conditional product and recovery with the changed principal block. |
| dependency | [Interpolation](Yin_C_F0507_v1.md#columns) | Interpolation after the change. |
| dependency | [Weak singular convergence](Yin_C_F0397_v1.md#weak) | Fixed-level singular convergence and Fubini. |
| dependency | [The nonshrunk case](Yin_C_F0385_v17.md#statement) | Finiteness of the free log for each regular tuple. |
| dependency | [Sample power estimate](Yin_C_F0393_v1.md#paths) | Zero-diagonal sample bound with exponent one half. |
| dependency | [The fixed exponent criterion](Yin_C_F0506_v1.md#limit) | Convergence in all local powers from convergence in measure. |
| review | [Independent review](../audits/reviews/Yin_R_F0513_v1.md#finding) | All assertions for strict pencils including both choices of projection, the diagonal option and numerical criterion. |
