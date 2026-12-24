---
author: Yin
---
# Substitution from one-parameter sections in all nonnegative directions

A joint Brown law can replace several commuting variables of a polynomial matrix with coefficients from an independent algebra.
For full logarithms this replacement is exact.
For a product law satisfying finite scalar tests one can bound the answer using only one-parameter Toeplitz sections, with one common coefficient corner and a cost additive in the degrees.

I obtained the transfer on 24 December 2026 UTC for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It combines the simultaneous triangular form of [C1510](Yin_C_A1510_v1.md#statement) with the directional comparison of [C1520](Yin_C_A1520_v1.md#statement).

## Statement

Let \((M,\tau)\) and \((N,\sigma)\) be von Neumann algebras with faithful normal finite traces, with \(\sigma\) a state.
Let \(T=(T_1,\ldots,T_b)\) be commuting bounded operators in \(N\) with joint Brown probability \(\nu\).
Use \(M\bar\otimes N\) with the product trace and sum traces over matrix diagonals.
For rectangular polynomial matrices \(P(z)\) with coefficients in \(M\) and central variables \(z_1,\ldots,z_b\) one has
\[
  \begin{split}
     \ell(P(T))&=\int\ell(P(z))\,d\nu(z) \qquad\text{for square }P,\\
     \mathrm t\log^+(|P(T)|/r)
        &\ge\int\mathrm t\log^+(|P(z)|/r)\,d\nu(z)
                                  \qquad(r>0),                       \tag{1}
  \end{split}
\]
where \(\mathrm t\) denotes the appropriate input trace and \(\ell\) includes all zeros.
In particular \(\operatorname{rk}P(T)\ge\int\operatorname{rk}P(z)\,d\nu(z)\).
When the ranks agree,
\[
                     \mathcal P(P(T))\ge\int\mathcal P(P(z))\,d\nu(z)
                                                                       \tag{2}
\]
for the logarithm with zero singular values omitted.

### Directional test

Suppose now that \(\nu=\mu_1\otimes\cdots\otimes\mu_b\), each marginal satisfying [C1519 (3)](Yin_C_A1519_v1.md#statement) with points \(S_i\) and cost \(c_i\).
The \(T_i\) need not act on separate factors.
Take a square polynomial \(B\) on a corner of trace \(h>0\) in a matrix algebra over \(M\), of degree at most \(d_i\ge0\) in variable \(i\), with maximum scalar rank \(h\).
For \(a\in\prod_i S_i\) and every nonzero \(v\in\mathbb Z_{\ge0}^b\) set
\[
               B_{a,v}(\xi)=B(a_1+u_1\xi^{v_1},\ldots,
                                   a_b+u_b\xi^{v_b}),                \tag{3}
\]
where \(u_i\) are the coordinates in an independent copy of \(L^\infty(\mathbb T^b)\) with product Haar probability.
Let \(W_n(B_{a,v})\) be the length \(n\) lower triangular Toeplitz section in \(\xi\), with block entries the coefficients at row minus column.
Suppose for one finite real \(l\) we have
\[
                 \limsup_n\mathcal P(W_n(B_{a,v}))/n\ge l
                             \qquad\text{for every }a,v .             \tag{4}
\]
Then
\[
                       \ell(B(T))\ge l-h\sum_i d_i c_i .              \tag{5}
\]
This test requires no common subsequence of section lengths and no bound on rank denominators.

## Argument

### Coefficients in a separate algebra

Normalize traces temporarily, restoring all factors for the formulas.
Use the normal coordinates \(N_i\), remainders \(Q_i=T_i-N_i\) and binary flags of C1510, lifted to the tensor product by identity on \(M\).
The \(N_i\) are bounded since their marginal laws are supported in the corresponding norm disks by [C1505 (6)](Yin_C_A1505_v1.md#a-decreasing-determinant-increment).
The \(Q_i\) are therefore bounded as well, and have Brown probability \(\delta_0\).
Use the triangular ring and ideal \(\mathcal I\) in [C1508](Yin_C_A1508_v1.md#statement) for the lifted flags.
Let \(D\) denote the diagonal algebra in \(N\) from C1510.

Each \(Q_i\) commutes modulo \(\mathcal I\) with all \(T_j,N_j\), and also with all of \(M\bar\otimes D\).
For the latter assertion the elements in \(M\bar\otimes D\) are diagonal for every flag and may be approximated in trace square norm by finite sums from the algebraic tensor product.
These sums have the required commutation by C1508 and the tensor positions.
For \(V\in M\bar\otimes D\), the diagonal compression of \([Q_i,V]\) at any flag is \([d_m(Q_i),V]\) using the notation of C1508.
Its change on replacing \(V\) by an approximant \(V'\) is bounded in trace square norm by
\(2\|Q_i\|\|V-V'\|_2\), uniformly in \(m\).
For each fixed approximant the commutators tend to zero in measure and are uniformly bounded in norm, hence tend to zero in trace square norm.
This proves the assertion.

As in [C1511](Yin_C_A1511_v1.md#substitution-in-the-triangular-algebra), in any square polynomial expression with these additional coefficients the substitution \(T_i\mapsto N_i\) preserves the Brown measure.
Indeed telescope the substitutions.
Each difference term can be written modulo the matrix ideal as \(Q_i I\) times a product that commutes with it modulo the ideal.
The remaining terms also commute with \(Q_i I\) modulo the ideal.
Equations (2) and (3) of C1508 permit removal of all such differences.
This gives equality of the full logarithms.

The singular law of \(P(N_1,\ldots,N_b)\) is the \(\nu\)-average of the singular laws of \(P(z)\).
For polynomials in the absolute square this follows by expansion and the product trace.
The joint spectral law is compactly supported, and uniform polynomial approximation on a common bounded interval gives equality of the measures.
This proves the first assertion of (1) including at a divergent negative part.

For the second assertion pad by zeros and multiply on the left by the adjoint polar partial isometry of the padded \(P(N_1,\ldots,N_b)\), extended to a unitary in the matrix algebra over \(M\bar\otimes D\).
The extension exists by finiteness.
The normal substitution now gives the positive absolute value, and the original singular law is unaffected by this left multiplication.
The common Brown law and C1505 (6) at exponent one after division by \(r\) give the second assertion.
As in [C1511](Yin_C_A1511_v1.md#singular-logarithms), division by \(\log(1/r)\) followed by \(r\downarrow0\) gives the rank inequality.
When ranks agree, subtract the common rank times \(\log(1/r)\) and take the limit to obtain (2).

### Testing integral directions

Put \(F(z)=\ell(B(z))\).
This is Borel and bounded above on compact sets by continuous clipping of the logarithm from below.
In each variable \(i\) every slice is in the class of [C1519](Yin_C_A1519_v1.md#statement) with mass bound \(D_i=hd_i\).
Indeed the constant and identically minus infinite cases are immediate.
Otherwise choose a point \(w\) of finite logarithm for that slice.
By [C1513 (3)](Yin_C_A1513_v1.md#companion-formula) with a scalar argument the nonconstant contribution is the integral of
\(\log|1-(z_i-w)\lambda|\) against a measure of mass \(hd_i\).
The part \(\lambda=0\) contributes zero.
For \(\lambda\ne0\) this integrand equals
\[
           k(z_i,w+1/\lambda)+
                          \log\max\{|\lambda|,|1+w\lambda|\}
\]
with \(k\) as in C1519.
The added constant has integrable positive part by the companion logarithmic moment and is bounded below by \(-\log(1+|w|)\).
This gives the required representation.

For each \(a,v\), \(B_{a,v}(1)\) has rank \(h\) by [C1512](Yin_C_A1512_v1.md#statement).
Indeed the translated Haar coordinates are independent with atomless laws and therefore give zero mass to every proper algebraic hypersurface, by induction in the number of coordinates.
Normalize the corner and restore the trace factor.
Apply [C1514 (1)](Yin_C_A1514_v1.md#statement) to (3), taking a degree bound of at least one.
The mean of \(\ell(B_{a,v}(\xi))\) for \(|\xi|=e^{-t}\) equals the product Haar mean \(f_a(tv)\) of \(F\) in C1520.
In fact the independent Haar coordinates absorb all the phases \((\xi/|\xi|)^{v_i}\), and spectral integration is justified by bounded continuous tests followed by logarithmic clipping.
Consequently
\[
            f_a(tv)\ge l-tp_a(v),\qquad
            p_a(v)=-\lim_{t\to\infty} f_a(tv)/t
\]
with finite slopes, and \(f_a(0)\) is finite and at least \(l\).
Now [C1520](Yin_C_A1520_v1.md#statement) applies to \(F-l\).
All \(\mu_i\) are compactly supported since the \(T_i\) are bounded.
Equation (1) converts the resulting integral bound into (5).

## Current assessment

[Selected decision](#decision-reviewed-directional-sections)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T00:42 |
| status | open |
| reason | The additional coefficient algebra and the multidimensional section comparison await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Full logarithm and singular comparison for independent coefficient algebras and an additive degree bound from one-parameter sections. |
| argument | [Argument](#argument) | Transfer the normal substitution through an additional tensor algebra, identify each logarithmic slice by a companion and test all integral directions by the section theorem. |
| dependency | [C1505](Yin_C_A1505_v1.md#decision-reviewed-inverse-gram) | Brown support and positive logarithm bound. |
| dependency | [C1508](Yin_C_A1508_v1.md#decision-reviewed-triangular-ideal) | Commutation and removal of errors along flags. |
| dependency | [C1510](Yin_C_A1510_v1.md#decision-reviewed-joint-flags) | Joint probability and simultaneous normal coordinates. |
| dependency | [C1511](Yin_C_A1511_v1.md#decision-reviewed-matrix-substitution) | Matrix substitution and polar comparison argument. |
| dependency | [C1512](Yin_C_A1512_v1.md#decision-reviewed-tensor-ranks) | Full generic rank at independent translated Haar coordinates. |
| dependency | [C1513](Yin_C_A1513_v1.md#decision-reviewed-tensor-cost) | Slice representation by a companion Brown law. |
| dependency | [C1514](Yin_C_A1514_v1.md#decision-reviewed-substitution-sections) | Integral direction slope and section lower bound. |
| dependency | [C1519](Yin_C_A1519_v1.md#decision-initial) | Normalized potential classes and scalar tests. |
| dependency | [C1520](Yin_C_A1520_v1.md#decision-initial) | Product integration from directional estimates. |

### Decision reviewed-directional-sections

| Field | Value |
| --- | --- |
| date | 2026-12-24T00:48 |
| status | proved |
| reason | I accept the transfer with an independent coefficient algebra and the directional test after checking the uniform commutator approximation, the corner trace and the verification of the product integration hypotheses with the separate review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Full logarithm and singular comparison for independent coefficient algebras and an additive degree bound from one-parameter sections. |
| argument | [Argument](#argument) | Transfer the normal substitution through an additional tensor algebra, identify each logarithmic slice by a companion and test all integral directions by the section theorem. |
| dependency | [C1505](Yin_C_A1505_v1.md#decision-reviewed-inverse-gram) | Brown support and positive logarithm bound. |
| dependency | [C1508](Yin_C_A1508_v1.md#decision-reviewed-triangular-ideal) | Commutation and removal of errors along flags. |
| dependency | [C1510](Yin_C_A1510_v1.md#decision-reviewed-joint-flags) | Joint probability and simultaneous normal coordinates. |
| dependency | [C1511](Yin_C_A1511_v1.md#decision-reviewed-matrix-substitution) | Matrix substitution and polar comparison argument. |
| dependency | [C1512](Yin_C_A1512_v1.md#decision-reviewed-tensor-ranks) | Full generic rank at independent translated Haar coordinates. |
| dependency | [C1513](Yin_C_A1513_v1.md#decision-reviewed-tensor-cost) | Slice representation by a companion Brown law. |
| dependency | [C1514](Yin_C_A1514_v1.md#decision-reviewed-substitution-sections) | Integral direction slope and section lower bound. |
| dependency | [C1519](Yin_C_A1519_v1.md#decision-reviewed-reduced-potentials) | Normalized potential classes and scalar tests. |
| dependency | [C1520](Yin_C_A1520_v1.md#decision-reviewed-successive-tests) | Product integration from directional estimates. |
| review | [R1480](../audits/reviews/Yin_R_A1480_v1.md#finding) | Independent inspection of both substitution comparisons and the directional section deduction through (5). |
