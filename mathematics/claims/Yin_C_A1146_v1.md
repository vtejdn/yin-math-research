---
author: Yin
---
# Measuring logarithmic singular value orders by exact ranks

In a polynomial family of operators, singular values can tend to zero at different rates.
On taking logarithms and dividing by the parameter scale one obtains a measure of orders.
We identify this measure by ranks alone, also for unbounded affiliated operators.
For example, near any scalar \(\lambda\), the mass of order at least \(j\) in \(A-\lambda-w\) is the increment in the kernel dimension of \((A-\lambda)^j\).
No determinant integrability near \(\lambda\) is needed.

I developed this passage from quadratic to exact observations for Yin on 21 December 2026 UTC, applying [C1078](Yin_C_A1078_v1.md#definition) to [A0003](../tasks/Yin_T_A0003_v3.md#contract), [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [A0008](../tasks/Yin_T_A0008_v2.md#original-question).
In the group setting we also compare ordinary complex singular values with ranks over finite commutative chain rings.

## Statement

### A single logarithmic scale

Let \(\mathrm t\) be the trace of a finite von Neumann algebra with a faithful normal tracial state, summed over matrix diagonals.
For an affiliated matrix \(H\) with \(n\) columns, let \(\sigma_H\) be the spectral measure of \(|H|\), of mass \(n\).
For \(L>0\) put
\[
  \xi_L(s)=(-\log s)_+/L,\qquad \xi_L(0)=\infty,\qquad
  \eta_L(H)=(\xi_L)_*\sigma_H,\qquad
  B_L(H)=\int(1-x)_+\,d\eta_L(H)(x).
\]
Use the weak topology on the compact half-line \([0,\infty]\).
With \(V\) the quadratic observation at empty background in C1078, one has
\[
      \left| B_L(H)-\frac12\int_0^1 V(e^{uL}H)\,du\right|
                                          \le \frac{n\log 2}{2L}.               \tag{1}
\]
The bound does not require bounded operators, finite moments or a finite logarithmic integral.

Let \(a_i\) and \(a\) be tuples of the same finite length in affiliated algebras as above, possibly in different algebras.
Use all the letters and their adjoints.
Write \(R\) for the free complex star algebra on the letters and \(r\) for the tracial rank at \(a\).
Suppose \(L_i\rightarrow\infty\).

* For each fixed polynomial matrix \(H\) over \(R\) the singular value measures of \(H(a_i)\) converge weakly to those of \(H(a)\).
* For every fixed square affine pencil \(P\) in the letters and their adjoints with complex matrix coefficients,
\[
                     B_{L_i}(P(a_i))\longrightarrow r(P).         \tag{2}
\]

The first hypothesis holds in particular under convergence of star moments for uniformly bounded tuples.
Under that hypothesis, convergence of the actual ranks on the indicated fixed pencils implies (2).
For constant \(a_i=a\) both hypotheses always hold.

Take any polynomial matrix \(Z(z)\) over \(R\) with finitely many commuting scalar variables.
The complex tuples \(z_i\) may vary, with
\[
                   \log(1+\|z_i\|)=o(L_i).
\]
Then
\[
             B_{L_i}(Z(z_i)(a_i))-B_{L_i}(Z(z_i)(a))
                                         \longrightarrow0.         \tag{3}
\]
In particular no limit assumption on the scalar parameters is needed for this comparison.
If
\[
            -L_i^{-1}\log|f(z_i)|\longrightarrow\alpha(f)
                            \qquad(f\in\mathbb C[z]),             \tag{4}
\]
using \(+\infty\) at zero, \(\alpha\) is a nonnegative semivaluation trivial on \(\mathbb C^\times\).
Let \(\mu\) be the measure of [C1145 (3)](Yin_C_A1145_v1.md#a-measure-from-the-ranks) for \(Z\), \(r\) and \(\alpha\).
Then
\[
                    B_{L_i}(Z(z_i)(a_i))
                          \longrightarrow \int(1-x)_+\,d\mu(x).    \tag{5}
\]
For a constant represented unital complex star algebra one may also take \(Z\) with coefficients in that algebra, using their given images as the letters.

### The whole distribution and a pencil

If (2) holds also with \(tL_i\) in place of \(L_i\) for every fixed \(t>0\), then under (4)
\[
                     \boxed{\quad\eta_{L_i}(Z(z_i)(a_i))
                                     \longrightarrow\mu.\quad}     \tag{6}
\]
Without (4) the two measures for \(a_i\) and \(a\) still have difference tending weakly to zero.
Thus for a constant tuple the logarithmic distribution in (6) is determined by the matrix ranks on the original algebra and the orders of the scalar polynomials.
The measure in turn gives every limiting average in (1) at a positive multiple of the scale.
For a constant family of matrices the mass at zero in the limiting order distribution recovers the actual rank.

For any square affiliated matrix \(A\), any \(\lambda\in\mathbb C\), and \(0<|w|\rightarrow0\), set \(L=\log(1/|w|)\).
The measure \(\eta_L(A-\lambda-w)\) converges to a measure supported on the nonnegative integers with
\[
    \boxed{\quad \mu([j,\infty])=
          \dim\ker(A-\lambda)^j-\dim\ker(A-\lambda)^{j-1},
                         \qquad j=1,2,\ldots .\quad}              \tag{7}
\]
Here dimension uses the summed trace on the kernel projection.
For every \(u>0\) not an integer, the mass of singular values at most \(|w|^u\) tends to the right side for \(j=\lceil u\rceil\).
At integer \(u\) this threshold assertion need not hold.
The assertions concern weak limits and do not give convergence of first moments.

### Integer tests for groups

Let \(U_i\) be tuples of \(g\) unitaries in finite tracial von Neumann algebras, with faithful normal tracial states.
Suppose the trace of each fixed word tends to one or zero according as it is or is not a relation in a marked group \(G\).
Assume the omitted-zero logarithmic Fuglede–Kadison determinant is nonnegative on every integral word matrix at each \(U_i\).
This holds for regular tuples of groups satisfying \(D\) and for tuples of finite permutation matrices.
Then \(D(G)\) holds, and (6) holds for every \(L_i\rightarrow\infty\) and integer word matrix polynomial \(Z(z)\) with the same subexponential growth condition on the complex scalars, using only
\[
                         f\in\mathbb Z[z]\quad\text{in (4)}.
\]
Use the group measure of [C1144 (4)](Yin_C_A1144_v1.md#varying-the-group-and-the-valued-parameters) for \(G,\alpha\) as \(\mu\).

In particular, take also groups \(G'_i\rightarrow G\) and finite chain rings \(T_i\) with scalar lifts \(y_i\) satisfying the hypotheses of [C1144 (5)](Yin_C_A1144_v1.md#varying-the-group-and-the-valued-parameters) for this same integer polynomial profile.
Then
\[
                 \boxed{\quad B_{L_i}(Z(z_i)(U_i))
                      -(\rho_i)_{T_i}(Z(y_i\bmod\pi_i^{b_i}))
                                          \longrightarrow0.\quad}  \tag{8}
\]
No relation between the two approximation sizes or between \(L_i\) and the ring characteristics is required.

## Argument

### Tail comparisons and quadratic observation

For \(s>0\) the integrand in half the quadratic observation is
\[
                      \frac{s^2 e^{2uL}}{1+s^2 e^{2uL}}
\]
by [C1078 (2)](Yin_C_A1078_v1.md#what-the-points-are).
Its integral from zero to one is
\[
         \frac{\log(1+s^2e^{2L})-\log(1+s^2)}{2L}.
\]
Replacing each positive logarithmic sum by the maximum of the two logarithms makes an error between zero and \(\log 2\) in each term, so the difference changes by at most \(\log 2\) before division.
This gives \((1-\xi_L(s))_+\).
Both sides vanish at zero, proving (1).

Write \(N_H(b)=\sigma_H((b,\infty))\) for \(b>0\).
Then
\[
                     B_L(H)=\int_0^1 N_H(e^{-uL})\,du.            \tag{9}
\]
We recall the dimension argument for the comparisons used below.
On affiliated columns the projection to \((b,\infty)\) has trace \(N_H(b)\).
Any input projection \(Q\) with \(\|HQ\|\le b\) has zero meet with that projection by the spectral theorem, so \(N_H(b)\le n-\mathrm t(Q)\).
In fact if \(HQ\) has bounded affiliated closure, its restriction to \(Q\) gives the bound on that whole subspace by closedness.
Conversely the spectral projection for \([0,b]\) realizes equality.
Intersecting two such good input projections gives
\[
                  N_{H+T}(b+c)\le N_H(b)+N_T(c).
\]
Here one can also take \(c=0\) using the kernel of \(T\).
In particular changing an affiliated matrix by rank \(\delta\) changes \(B_L\) by at most \(\delta\).
The trace estimate for a meet follows by bounding the dimension lost on applying the complementary projection.
The same reasoning applies to all matrix sizes.

We use two consequences of the first hypothesis.
The laws of each fixed word matrix are tight on \([0,\infty)\) since the limit has no mass at infinity.
Consequently coefficients tending to zero times any fixed list of words give matrices with \(N_H(b)\rightarrow0\) for every \(b>0\), by the sum bound.
For fixed degree and supports and coefficients converging to those of \(H\), the lower limit of \(B_{L_i}\) on the varying matrices is at least \(r(H)\).
Indeed for a fixed \(b>0\), compare their tails at \(b\) from below with the fixed coefficient tails at \(2b\), subtracting the difference tails at \(b\).
Use (9) on the portion \(e^{-uL_i}\le b\), take a lower limit and let \(b\downarrow0\).
One can use continuity points of the limit measure throughout.
These arguments also work for limits along an ultrafilter.
Since \(B_L\) never exceeds rank, this proves the assertion about (2) under fixed rank convergence.
Moment convergence for uniformly bounded tuples gives the first hypothesis by polynomial approximation on a common bounded interval for the positive squares.

### A rank in a limiting field

Use a nonprincipal ultrafilter.
In the ultraproduct of the complex fields put
\[
                    v(c)=\lim_\omega -L_i^{-1}\log|c_i|.
\]
As in [C1144](Yin_C_A1144_v1.md#continuity), take the subring of values greater than \(-\infty\) modulo those of value \(+\infty\), obtaining a field \(K\).
The ultrametric inequality holds because the cost \((\log 2)/L_i\) of addition tends to zero.
Every element of finite value has inverse of opposite value.
The value group is \(\mathbb R\) by the sequences of real exponentials and the constant complex field has trivial valuation.
The field is algebraically closed.
Indeed lift any monic equation to the coordinates and choose roots there.
Their moduli are bounded by one plus the largest coefficient modulus, by the geometric series for moduli greater than one, so the roots have order bounded below along the ultrafilter.
Write \(O=\{v\ge0\}\) and \(A_1=O/\{v\ge1\}\).
Elements of \(A_1\) thus have representatives with \(\log^+|c_i|/L_i\rightarrow0\) along the ultrafilter, using \(\log^+0=0\).

The rule
\[
              \rho(H)=\lim_\omega B_{L_i}(H_i(a_i)),
                      \qquad H\text{ over }R\otimes_{\mathbb C} A_1,          \tag{10}
\]
using representatives of the coefficients, is a normalized Sylvester rank.
We detail this step because trace limits of singular values at a shrinking threshold do not in general give ranks.

First replace each input by its truncation at \(e^{\sqrt{L_i}}\), cutting by the right spectral projection.
By tightness this changes each input by rank tending to zero, hence the same is true on all fixed word supports with arbitrary coefficients by subadditivity and the rank bound on products.
Apply the adjoints of the same truncations in adjoint letters.
The estimates apply in the affiliated algebra, with the operations and support comparisons of [C417](Yin_C_A0417_v1.md#operations-and-limits).
After truncation all resulting matrices satisfy \(\log^+\|H_i\|/L_i\rightarrow0\) along the ultrafilter.
Changing the representatives of a fixed coefficient changes the value by a scalar with limiting order at least one.
For each \(\delta>0\) the norm of the sum of all resulting errors is at most \(\exp((-1+\delta)L_i)\) on a set in the ultrafilter.
By (9) this has limiting observation zero.
It can be added without changing (10), since
\[
             N_{H+T}(b)\le N_H(b/2)+N_T(b/2)
\]
and replacing thresholds by half in the integral changes a tail integral by at most the number of columns times \((\log 2)/L_i\).
Use also \(H=(H+T)-T\).
These estimates justify (10), including choices in arithmetic with the representatives.

Normalization and block diagonal additivity are immediate.
For products of the truncated matrices use
\[
                      N_{XY}(b)\le N_Y(b/\|X\|)
\]
when \(\|X\|>0\), by the projection test.
Use adjoints for the other factor, since polar decomposition identifies all strictly positive singular tails of a matrix and its adjoint.
The shift in (9) costs at most a fixed dimension times \(\log^+\|X\|/L_i\) for an upper bound.
Zero factors cause no problem.

For the triangular axiom the expression
\[
                    \frac{1}{2L_i}\mathrm t\log(I+e^{2L_i}H_i^*H_i)
\]
has the same limit for the bounded truncations, by (1) and the negligible term \(\mathrm t\log(I+H_i^*H_i)/(2L_i)\).
For a bounded triangular matrix \(W=\left(\begin{smallmatrix}X&Z\\0&Y\end{smallmatrix}\right)\), absorbing the exponential into the entries, the upper left block and its Schur complement in \(I+W^*W\) are
\[
                  I+X^*X,\qquad
                   I+Y^*Y+Z^*(I+XX^*)^{-1}Z .
\]
Thus the trace logarithm is at least the sum for the two diagonal blocks of \(W\) in this observation.
Indeed the Schur elimination is conjugation by a unipotent shear and its adjoint, which does not change the trace logarithm of a strictly positive invertible matrix.
For a direct verification use the path of shears \(D(u)=I+uN\), \(N\) strictly block triangular with \(N^2=0\).
The derivative of the trace logarithm of a differentiable positive invertible path \(P\) is \(\mathrm t(P^{-1}P')\), by local norm convergence of the power series after scaling and cyclicity of the trace.
For \(P=D(u)^*P_0D(u)\) this gives \(2\operatorname{Re}\mathrm t(D(u)^{-1}N)=0\).
On an increasing linear path the derivative is nonnegative, giving the required monotonicity.
This is also the bounded invertible case of the [Fuglede–Kadison calculation](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation).
The block inequality now passes to the limit, proving the rank assertion.

### What the rank sees on the residue field

On scalars (10) has the value \((1-v(c))_+\).
It restricts to \(r\) on \(R\).
Indeed the two ranks agree on square affine pencils by (2).
For completeness, in a matrix entry replace a product term \(UV\) by using the enlarged block
\[
                        \begin{pmatrix} B&U\\-V&1\end{pmatrix}
\]
of rank \(1+r(B+UV)\) by elimination, placing the factors in a column and row with zeros elsewhere.
Splitting a word into two shorter ones decreases the total number of multiplications in the entries.
Iteration and zero padding reduce to the given affine tests.
The same identities hold for (10).

Let \(E\) be the rank closure of the star-regular closure of the image of \(R\) at \(a\).
Extend (10) to \(E\otimes_{\mathbb C} A_1\) by [C1040 (2)](Yin_C_A1040_v1.md#arbitrary-other-factors) as in [C1145](Yin_C_A1145_v1.md#passing-from-the-residue-field-to-the-valuation-ring).
Keep the notation \(\rho\) for the extension.
Let \(B\subseteq A_1\) be the complex algebra of classes with bounded representatives.
The ordinary ultralimit of such representatives defines a homomorphism \(\beta:B\to\mathbb C\), since a difference of order at least one tends to zero.
On \(R\otimes B\) the rank \(\rho\) dominates the pullback of \(r\) by \(\beta\).
This is precisely the lower bound for converging scalar coefficients after (9).
Since both ranks agree on \(R\), the order correspondence of C1040 implies the same domination on \(E\otimes B\).

We claim that \(\rho\) satisfies [C1145 (2)](Yin_C_A1145_v1.md#the-extension-at-one-height).
Write
\[
                Y=\sum_{j=1}^b z_j\otimes c_j,\qquad
                   z_j\in Z(E),\quad c_j\in A_1
\]
with independent residues over \(\mathbb C\).
Here \(z_j\) are central elements, independent of the earlier notation for scalar slots.
Divide the representatives of the \(c_j\) by their maximum modulus in each coordinate, using any values away from a set in the ultrafilter.
This is division by a scalar of value zero, hence a unit, so ranks are unchanged and independence is preserved.
The new coefficients belong to \(B\), with vector of ultralimits \((d_j)\) of maximum modulus one.
Let \(p\) be the support of \(\sum d_j z_j\).
The domination just proved gives \(\rho(pY)=r(p)\), since the reverse inequality follows by factoring through \(p\).

On \(1-p\) there is the linear relation \(\sum d_j(1-p)z_j=0\).
Eliminate one term with \(d_l\ne0\).
The new coefficients \(c_j-(d_j/d_l)c_l\) for \(j\ne l\), in the normalized list, still have independent residues.
Induction on \(b\) gives the rank of \((1-p)Y\) as the rank of the joint support there.
This argument uses central elements of the original \(E\) at every step and starts with the empty sum of rank zero.
Since \(p\) is contained in the original joint support and the two parts add by orthogonality, the claim follows.
It is essential here that the lower estimate after taking bounded representatives holds also on the regular closure.

By [C1145 (1)](Yin_C_A1145_v1.md#the-extension-at-one-height) the rank in (10) is the intrinsic rank at height one.
For any ultrafilter the same scalar field and the same slots are used with the constant input \(a\).
Thus the two limits agree, proving (3).
Under (4) the scalar orders in \(K\) are the given \(\alpha\), including the possible value infinity.
The field construction verifies the semivaluation axioms.
The characterization and independence of realization in C1145 prove (5).
For a polynomial with coefficients in a represented star algebra, take its finitely many coefficients and their adjoints as the tuple at the constant input.
The same measures result by using the star subalgebra they generate.
Indeed in the larger regular closure (2) of C1145 holds on its center.
For restriction to a smaller regular closure one must check its possibly larger relative center.
We give the verification next.

### Restricting the algebra of coefficients

Let \(E_0\subseteq E\) be the rank-closed star-regular subring generated by the smaller coefficient image, containing the complex scalars.
The greatest rank on \(E\otimes k\) in C1145 was obtained by mapping the constant \(E\) and a scalar field through a rank ultraproduct.
On \(E_0\otimes k\) this map uses the same scalar representatives in the rank ultraproduct of copies of \(E_0\).
The coordinate ranks are the restrictions of the original ones.
Hence [C1145 (7)](Yin_C_A1145_v1.md#testing-the-center-after-a-scalar-extension), applied in \(E_0\) itself, identifies the restriction as the greatest rank over \(E_0\).
Thus the rank at every height restricts to the prescribed one by C1145 (1), with the same scalar values.
Passing back to either original algebra by C1040 gives the claim, also for the map from the free star algebra onto the generated algebra.

### The distribution

At height \(t>0\) use the preceding proof at scale \(tL_i\).
The scalar order is then divided by \(t\), and the height one prescription becomes the prescription at height \(t\) for the original valuation.
Thus
\[
                t B_{tL_i}(H_i)
                       =\int(t-x)_+\,d\eta_{L_i}(H_i)(x)
\]
has the claimed limit for \(H_i=Z(z_i)(a_i)\), with the comparison to \(Z(z_i)(a)\) valid also without (4).
The functions \((t-x)_+\) and constants determine weak convergence by piecewise linear interpolation with constant tails.
This proves (6).

In (7) the limiting valuation of any nonzero polynomial in \(w\) is its order at zero, by extracting the first nonzero term.
Apply [C1145 (6)](Yin_C_A1145_v1.md#one-parameter) to \(A-\lambda\) to obtain the asserted masses and absence of mass at infinity.
For nonintegral \(u>0\) the limiting measure has no atom at \(u\), so the assertion at the threshold follows.
At \(u=2\), take the ordinary matrix
\[
                      A=\begin{pmatrix}0&1/2\\0&0\end{pmatrix}
                         \quad\text{and}\quad\lambda=0 .
\]
The larger singular value of \(A-w\) tends to \(1/2\), so the smaller is asymptotic to \(2|w|^2\) by the determinant.
Thus the threshold count at \(|w|^2\) is eventually zero even though the order two mass is one.

### Groups and two kinds of specialization

For the group assertion use the word trace hypothesis to obtain weak convergence of the singular laws of each fixed word matrix to the regular law, by moments and uniform boundedness.
For an integral test \(H\) with operator norm bounded by \(C\ge1\), put \(n\) equal to its number of columns.
The determinant assumption, padding to square size, gives
\[
        \int_{0<s<1}(-\log s)\,d\sigma_{H(U_i)}(s)\le n\log C .
\]
Thus the mass in \((0,\delta)\) for \(0<\delta<1\) is at most \(n\log C/|\log\delta|\).
Weak convergence implies convergence of the ranks, by first separating the mass at zero up to this error at continuity thresholds and then decreasing the thresholds to zero.
It also implies \(D(G)\).
Indeed the logarithm with zero contribution at the origin and with negative part truncated at any positive depth has converging integrals, by weak convergence and convergence of the zero masses.
Each such integral on the models is nonnegative, so let the depth increase at the limit.
For finite permutation tuples the determinant assumption follows because the product of the nonzero singular values squared of an integer matrix is a positive integer when the rank is positive, by the coefficient of the characteristic polynomial of the Gram matrix.
The zero matrix has omitted-zero logarithm zero, and normalization divides the logarithm by the model size.

In particular \(B_{L_i}\) on the integral test differs from its actual rank by at most \(n\log C/L_i\).
Use the same field \(K\) and construction (10) on the free group ring with the \(U_i\).
It descends to \(A_1[G]\).
In fact the integral tests \(w-1\) for relators have limiting rank zero, so the two-sided ideal they generate is killed and all matrix ranks descend by subadditivity.
Thus conditions 1 and 2 of [C1144](Yin_C_A1144_v1.md#the-rank-at-one-precision) hold.

For condition 3 normalize a lift of the finitely many coefficients to maximum modulus one as before, using that at least one coefficient has nonzero residue.
Their ultralimit in the ordinary complex field is a nonzero list.
The corresponding polynomial on the finitely generated free abelian subgroup has regular rank one by the Laurent polynomial test of [C1140](Yin_C_A1140_v1.md#decision-reviewed-subgroup-tests).
The lower bound after (9) gives one for (10).
For condition 4, every root of unity of the given order is already in the constant field, and a lifted idempotent and its complement have the two ordinary ranks as lower bounds by (9).
These ranks add to one, as do the ranks in (10) since the two idempotents split the identity in the limiting group ring.
This proves equality.
The cardinality of \(K\) is at most the continuum since we use a sequence.

Uniqueness in C1144 now gives the rank at height one, and replacing \(L_i\) by \(tL_i\) gives all heights as before.
The word polynomial needs only integer coefficients since the constant noninteger coefficients of a test can be included as additional scalar slots if their joint orders are supplied.
This proves (6) in the group case and (8) by [C1144 (5)](Yin_C_A1144_v1.md#varying-the-group-and-the-valued-parameters).

## Current assessment

[Selected decision](#decision-reviewed-logarithmic-orders)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-21T19:37 |
| status | open |
| reason | Inspect the limiting rank of averaged quadratic observations, residue independence after extension to the center, weak convergence, the pencil and the comparisons for groups. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All hypotheses and conclusions (1)–(8), unbounded inputs and arbitrary complex polynomial parameters, threshold warning and mixed comparison. |
| argument | [Argument](#argument) | Whole proof including (9)–(10), the block inequality, order comparison on the center, restriction to a subalgebra and the group argument. |
| dependency | [C1078](Yin_C_A1078_v1.md#what-the-points-are) | Quadratic observation on affiliated matrices. |
| dependency | [C417](Yin_C_A0417_v1.md#operations-and-limits) | Affiliated ranks, operations and truncation in rank. |
| dependency | [C1040](Yin_C_A1040_v1.md#decision-reviewed-base-change) | Extension and order preservation through the star-regular closure and its completion. |
| dependency | [C1145](Yin_C_A1145_v1.md#statement) | Unique rank at a given height, central tests, regular realization, dependence on orders, kernel increments. |
| dependency | [C1144](Yin_C_A1144_v1.md#decision-reviewed-valued-orders) | Scalar field construction, group characterization and comparison with finite chain rings. |
| dependency | [C1140](Yin_C_A1140_v1.md#decision-reviewed-subgroup-tests) | Full regular rank of nonzero Laurent polynomials. |
| support | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Comparison to the trace logarithm calculation for invertibles with a finite trace. |

### Decision reviewed-logarithmic-orders

| Field | Value |
| --- | --- |
| date | 2026-12-21T19:43 |
| status | proved |
| reason | The independent inspection confirms (1)–(8), using the [reviewed rank extension](Yin_C_A1145_v1.md#decision-reviewed-tracial-orders). Weak convergence alone gives no convergence of unbounded first moments. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All hypotheses and conclusions (1)–(8), unbounded inputs and arbitrary complex polynomial parameters, threshold warning and mixed comparison. |
| argument | [Argument](#argument) | Whole proof including (9)–(10), the block inequality, order comparison on the center, restriction to a subalgebra and the group argument. |
| dependency | [C1078](Yin_C_A1078_v1.md#what-the-points-are) | Quadratic observation on affiliated matrices. |
| dependency | [C417](Yin_C_A0417_v1.md#operations-and-limits) | Affiliated ranks, operations and truncation in rank. |
| dependency | [C1040](Yin_C_A1040_v1.md#decision-reviewed-base-change) | Extension and order preservation through the star-regular closure and its completion. |
| dependency | [C1145](Yin_C_A1145_v1.md#statement) | Unique rank at a given height, central tests, regular realization, dependence on orders, kernel increments. |
| dependency | [C1144](Yin_C_A1144_v1.md#decision-reviewed-valued-orders) | Scalar field construction, group characterization and comparison with finite chain rings. |
| dependency | [C1140](Yin_C_A1140_v1.md#decision-reviewed-subgroup-tests) | Full regular rank of nonzero Laurent polynomials. |
| support | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Comparison to the trace logarithm calculation for invertibles with a finite trace. |
| review | [R1098](../audits/reviews/Yin_R_A1098_v1.md#finding) | The single-scale comparison, all heights, pencil and group specializations, full argument and all inputs. |
