---
author: Yin
---

# Almost-sure Brown convergence for products with signed reversal symmetry

<a id="statement"></a>
## A family of matrix polynomials and affiliated rational evaluations

Use [the independent Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) with (L-off), (D-trunc) and any coupling across sizes.
Split the letters into disjoint lists \(x_j,y_i\).
Use signed inputs, meaning that at each size almost surely one simultaneous diagonal unitary conjugation of the matrices makes their transposes equal to the conjugated matrices times fixed signs.
The sign is \(-1\) on every \(x_j\) and is \(\sigma_i\in\{1,-1\}\) on \(y_i\).
Equivalently use [the signed gauge](Yin_C_F0512_v1.md#statement), equation (2), on all letters in use.
For example take purely imaginary Hermitian matrices with \(W^{\mathsf T}=-W,\ W^*=W\) for the negative signs and real symmetric matrices for the positive signs.

Fix coefficient columns \(d_j\in\mathbb C^m\), using ordinary transpose in
\[
                X(x)=\sum_j d_j d_j^{\mathsf T} x_j .
\]
Let \(Q(y)\) be any \(m\)-square matrix polynomial with coefficients satisfying
\[
        Q_{w^R}^{\mathsf T}=-\sigma_w Q_w,\qquad
            \sigma_w=\prod_{i\text{ in } w}\sigma_i                   \tag{1}
\]
for every word, including the empty word.
Reversal does not conjugate scalars.
For \(P=X Q\), almost surely
\[
                      \mu_{P(W)}\Longrightarrow\mu_{P(s)}^{\rm Br}     \tag{2}
\]
through the full sequence, using normalized matrix traces and free standard semicirculars.
The mean probabilities converge weakly as well.
After centering by their positive log moments, the logarithmic potentials converge almost surely in every finite local \(L^v\), \(1\le v<\infty\), with every positive moment of each norm error tending to zero.

For a nonconstant polynomial of degree \(k\), suppose in addition each color has bounded average raw diagonal second moments.
Then the same conclusions hold for the ordinary potentials.
Almost surely integrals converge simultaneously for continuous real tests of growth \(O(1+|z|^a)\) with \(0<ka<1\).
Each such integral converges in mean absolute error for \(0<ka\le2\), including convergence of the mean measures against these tests.

For a rational version take fixed matrices \(\lambda,T_i,\gamma\) of sizes \(m\times b,b\times b,b\times m\) and put
\[
     H=I_b-\sum_i T_i y_i,\qquad
     Q=\lambda H^{-1}\gamma,\qquad Q_w=\lambda T_w\gamma.
\]
Assume (1) for these coefficients.
Equivalently for the data of the series one can start with a matrix sequence of finite algebraic Hankel rank satisfying (1) and take a finite realization as below.
Use the realization to specify the domain and evaluation, including the affiliated inverse at \(s\).
Almost surely (2) and the centered potential convergence hold along the sizes where \(H(W)\) is invertible.
The moment assertion for the centered errors holds with the indicator of that event.
For a projective conclusion use
\[
                  L_z=\begin{pmatrix}-z I_m&-X\lambda\\
                                         \gamma&H\end{pmatrix}.       \tag{3}
\]
Almost surely on the sizes with \(\det L_z(W)\) a nonzero polynomial, its projective root probability in degree \(mn\) tends weakly to the same free Brown probability.
No assertion of eventual invertibility of \(H(W)\) is needed.

The rational weak limit also holds through all sizes on adding independent signed Gaussian noise to the inputs at any deterministic positive scales and renormalizing, or on taking the first nonzero Taylor form in this perturbation.
The latter measure agrees on the sizes of the preceding projective conclusion.
These are results for [the matrix and rational question](../tasks/Yin_T_F0012_v4.md#axis-b-operators).

<a id="realization"></a>
## Finite Hankel rank and a monic pencil

The block Hankel matrix has \((u,v)\)-block \(Q_{uv}\) indexed by pairs of words.
Use the [column construction for finite residuals](Yin_C_F0015_v1.md#2-hankel-rank-and-finite-linear-realizations) with the additional matrix indices.
Explicitly the span of the functions \(f_{v,e}(u)=Q_{uv}e\), \(e\in\mathbb C^m\), is finite dimensional exactly when the algebraic rank is finite, since finitely many coordinate evaluations detect independence on every finite-dimensional span.
On this space set
\[
       (T_i f)(u)=f(ui),\qquad \gamma e=f_{\varnothing,e},\qquad
                              \lambda f=f(\varnothing).
\]
The shifts preserve the space by \(T_i f_{v,e}=f_{iv,e}\), and \(\lambda T_w\gamma=Q_w\).
Conversely any such representation bounds the rank by \(b\) by factoring the blocks as \((\lambda T_u)(T_v\gamma)\).
For a polynomial of degree \(l\), \(T_w=0\) for \(|w|>l\) in the column construction.
Hence \(H^{-1}\) is a finite sum and represents the polynomial at all inputs.
The zero sequence may use a one-dimensional representation with all maps zero.

For general \(H\), its identity drift precludes a shrunk subspace, so \(H(s)\) is injective with finite normalized log determinant by [free affine finiteness](Yin_C_F0385_v17.md#statement).
The [affiliated Schur identity](Yin_C_F0394_v1.md#proof) applies to (3) and gives exactly \(X Q\), with a Brown probability having finite positive logarithmic moment.
No convergence of the formal expansion at the actual inputs is assumed.

<a id="trace"></a>
## Reversing the intervals between occurrences of the first letters

In (3) left multiplication by the inverse drift at \(z\ne0\) gives a monic pencil, with block upper triangular form
\[
              \begin{pmatrix}
                 I_m & z^{-1} X\lambda\\
                 0   & H-z^{-1}\gamma X\lambda
              \end{pmatrix}.
\]
Use the sign convention \(I-\sum B_j W_j\) of [the word tests](Yin_C_F0512_v1.md#statement).
Each coefficient for an \(x_j\) has rank at most one since it factors on the right through \(d_j^{\mathsf T}\lambda\) and on the left through the single column with blocks \(-d_j,\gamma d_j\), using the common factor \(z^{-1}\).
Mark all nonzero such coefficients.
The other tuple is constant in \(z\).

In traces of nonempty words only the lower diagonal blocks contribute.
For a word beginning with a marked letter, words containing another zero coefficient have both traces in the test zero.
Otherwise write the word cyclically as
\[
                          x_{j_1} w_1\cdots x_{j_l} w_l ,
\]
where the \(w_i\) use only \(y\)-letters and may be empty.
Its trace is
\[
               z^{-l}\prod_{i=1}^l
                         d_{j_i}^{\mathsf T} Q_{w_i} d_{j_{i+1}},
                         \qquad j_{l+1}=j_1 .
\]
On reversing the cycle, the factor for each interval is multiplied by \(-\sigma_{w_i}\) by (1) in the sense of an equality, including vanishing factors.
The product of these signs is the sign of the full word, hence minus the sign of the suffix after the first letter.
Rotate the reversed trace to start with that same first letter.
This is exactly test (1) of the word criterion.
The signed gauge supplies its input condition.
Thus that criterion gives both weak assertions.

The [bounded centered kernel](Yin_C_F0393_v1.md#kernel) gives the centered conclusions on exact sizes.
For moment convergence set the error to zero off those sizes, obtaining a deterministic bound on every disk norm and applying dominated convergence.
For polynomials the mean weak assertion follows from bounded tests, and [the polynomial power and potential estimates](Yin_C_F0393_v1.md#statement) apply under the additional moment hypothesis, since the free polynomial is bounded and its Brown probability compactly supported.

<a id="noise"></a>
## Perturbations preserving the signs

For \(n\ge3\) there is a deterministic choice of the simultaneous gauge at each size.
Indeed the event that every strict upper in use is nonzero has positive probability by independence and its nonzero second moment at each position.
Under conditioning on this event the entries remain independent with the individual nonzero laws.
For an oriented edge \(a\to b\) in color \(j\) put
\[
              \rho_{ab,j}=\sigma_j\,\overline{W_{j,ab}}/W_{j,ab},
\]
using the prescribed sign also on the \(x\)-letters.
The input condition says \(\rho_{ab,j}=u_a^2/u_b^2\) for the gauge entries \(u_a\).
The product on every oriented triangle in one color is one.
By independence each factor on that triangle must be constant almost surely under the conditioning, since it equals a function of the others.
Every edge is on such a triangle.
The constants therefore admit one common choice of gauge from the conditioned event.
They hold also under the original laws whenever the individual entry is nonzero.
Zero entries impose no condition and negative-sign diagonals vanish almost surely, so the same gauge works without conditioning.
The case without any used letters is immediate.

Work in this deterministic gauge and take an independent Gaussian tuple \(G\) with independent real centered Gaussian diagonals of variance \(1/n\) in positive-sign colors and zero diagonals in negative-sign colors.
Its strict uppers are independent real centered normals of variance \(1/n\) for a positive sign and \(\mathrm i\) times such normals for a negative sign, with Hermitian reflection.
Use \((W+tG)/\sqrt{1+t^2}\) in these coordinates.
The signed inputs remain independent in the specified sense and satisfy both truncation conditions for every deterministic \(t=t_n>0\).
Indeed the centered strict upper variance is preserved, the diagonal condition follows from \(\min(1,|a+b|^2)\le2\min(1,|a|^2)+2\min(1,|b|^2)\) and the Gaussian variance, and for strict uppers
\[
   |a+b|^2\mathbf1_{|a+b|>\eta}\le
       4|a|^2\mathbf1_{|a|>\eta/2}+4|b|^2\mathbf1_{|b|>\eta/2}
\]
applies after scaling, with the Gaussian tail negligible.

For a fixed size and fixed \(W,t>0\), the conditional law has a density on the full real space with the indicated signs, and the determinant polynomial is nonzero at zero in that space.
Thus the denominator is invertible almost surely at each such size and scale.
Apply exact convergence at each deterministic positive sequence.
For the first Taylor form the [projective continuity and summable approximation argument](Yin_C_F0510_v1.md#noise) uses only analyticity near zero, the fixed-size success for positive rational \(t\), and this convergence for arbitrarily small positive sequences.
All three are available here, proving the remaining claims.

<a id="examples"></a>
## Scalar examples

Take \(m=1,\ X=x\) a single negative-sign color.
The product \(xy\) with a second negative-sign color and \(x(y_1 y_2-y_2 y_1)\) with two positive-sign colors both satisfy (1).
The inputs in each example are independent.
In particular no identical distribution, common lower atom mass or higher moment is used for the weak limit.

For a negative-sign \(y\), take \(Q(y)=y(1-y^2)^{-1}\).
The odd powers have coefficient one and even powers coefficient zero, giving (1).
Use \(T=\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)\), \(\lambda=(1,0)\) and \(\gamma=(0,1)^{\mathsf T}\).
The free inverse of \(H\) is unbounded, since a constant unitary diagonalizes it before inversion into \(1-s_y,1+s_y\), and the semicircle distribution has positive mass in every neighborhood of both \(1\) and \(-1\).
This gives an affiliated example on all exact sizes, including the whole sequence almost surely if the independent upper entries of \(y\) have densities on the imaginary axis, by the same polynomial test at zero.

## Current assessment

[Selected decision](#decision-products-reviewed)

## Assessment history

### Decision products-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-16T02:34 |
| status | open |
| reason | Reversing the intervals between rank-one coefficients gives the marked word identities for the monic numerator. Signed Gaussian noise preserves the required gauge. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Products and rational transfer](#statement) | Almost-sure and mean assertions, exact domain and projective prescription. |
| argument | [Hankel realization](#realization) | Finite shift spaces and affiliated inverses. |
| support | [Signed traces](#trace) | Rank, signs, Brown convergence and moment consequences. |
| support | [Perturbing within the signs](#noise) | A deterministic gauge and first Taylor form. |
| support | [Scalar specializations](#examples) | Two products and a denominator with unbounded free inverse. |
| support | [The independent Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Joint array and coupling hypotheses. |
| dependency | [The signed gauge](Yin_C_F0512_v1.md#statement) | Signed gauge, finite word conditions and projective conclusions. |
| support | [The matrix and rational question](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Rational and polynomial target. |
| dependency | [Column construction for finite residuals](Yin_C_F0015_v1.md#2-hankel-rank-and-finite-linear-realizations) | Column realization of finite scalar Hankel rank, with the matrix indices included here. |
| dependency | [Free affine finiteness](Yin_C_F0385_v17.md#statement) | Monic free inverse and finite free log. |
| dependency | [Affiliated Schur identity](Yin_C_F0394_v1.md#proof) | Affiliated Schur formula and Brown probability. |
| dependency | [Bounded centered kernel](Yin_C_F0393_v1.md#kernel) | Centered convergence in all local powers. |
| dependency | [The polynomial power and potential estimates](Yin_C_F0393_v1.md#statement) | Power tests and potential moments under average second moments. |
| dependency | [Projective continuity and summable approximation argument](Yin_C_F0510_v1.md#noise) | Summable choice of scale for the first nonzero Taylor form. |

### Decision products-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-16T02:41 |
| status | proved |
| reason | The signed word criterion is now established. The product realization has rank-one marked coefficients and the required signed traces. Independent review confirmed the application and the domain, perturbation and moment statements. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Products and rational transfer](#statement) | Almost-sure and mean assertions, exact domain and projective prescription. |
| argument | [Hankel realization](#realization) | Finite shift spaces and affiliated inverses. |
| support | [Signed traces](#trace) | Rank, signs, Brown convergence and moment consequences. |
| support | [Perturbing within the signs](#noise) | A deterministic gauge and first Taylor form. |
| support | [Scalar specializations](#examples) | Two products and a denominator with unbounded free inverse. |
| support | [The independent Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Joint array and coupling hypotheses. |
| dependency | [The signed gauge](Yin_C_F0512_v1.md#statement) | Signed gauge, finite word conditions and projective conclusions. |
| support | [The matrix and rational question](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Rational and polynomial target. |
| dependency | [Column construction for finite residuals](Yin_C_F0015_v1.md#2-hankel-rank-and-finite-linear-realizations) | Column realization of finite scalar Hankel rank, with the matrix indices included here. |
| dependency | [Free affine finiteness](Yin_C_F0385_v17.md#statement) | Monic free inverse and finite free log. |
| dependency | [Affiliated Schur identity](Yin_C_F0394_v1.md#proof) | Affiliated Schur formula and Brown probability. |
| dependency | [Bounded centered kernel](Yin_C_F0393_v1.md#kernel) | Centered convergence in all local powers. |
| dependency | [The polynomial power and potential estimates](Yin_C_F0393_v1.md#statement) | Power tests and potential moments under average second moments. |
| dependency | [Projective continuity and summable approximation argument](Yin_C_F0510_v1.md#noise) | Summable choice of scale for the first nonzero Taylor form. |
| review | [Independent review](../audits/reviews/Yin_R_F0517_v1.md#finding) | All claims including the examples, conditional on the now proved word criterion. |
