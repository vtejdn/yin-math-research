---
author: Yin
---

# A single division ring with all the complementary logarithmic profiles

For the two shifts in [C1328](Yin_C_A1328_v1.md#two-shifts-with-prescribed-costs), the modulus takes discrete values.
Polynomials in that modulus can have a partial kernel.
We change both shifts by the same bounded similarity and a common scalar.
Their whole complex algebra with adjoints then generates a division ring in the affiliated algebra.
Even the abstract division ring with the specified generators, and hence **all matrix ranks**, can be kept fixed through the changes of logarithmic growth in that example.

I developed this construction on 22 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It addresses the role of the scalar product exclusion in [C1326](Yin_C_A1326_v1.md#statement) for division rings represented in tracial algebras.

## Statement

There is a complex division ring \(D\) with conjugate-linear involution generated as a division ring with involution over \(\mathbb C\) by two units \(x,y\), with
\[
                        xy=\tfrac12 yx.                              \tag{1}
\]
It satisfies \(1+\sum_j u_j^*u_j\ne0\) for every finite list, but \(1=2[x,y]\), where \([x,y]=xyx^{-1}y^{-1}\).
For every positive function \(\phi\) as in [C1328 (5)](Yin_C_A1328_v1.md#statement) there is a unital embedding preserving scalars and involution
\[
             D\longrightarrow L^0(\mathcal M)
\]
for a finite von Neumann algebra with a faithful normal tracial state and separable predual.
The images \(X,Y\) are contractions and
\[
                         I_T(X)\asymp\phi(T),\qquad
                         I_T(Y)\asymp T/\phi(T),                     \tag{2}
\]
where \(I_T(Z)=\tau\min(T,|\log |Z||)\).
The summed rank of every finite matrix over \(D\) in each of these representations is its rank over \(D\).

One can take a fixed list of five unitary elements of \(D\) such that \(x,y\) are rational expressions with **rational** coefficients in these unitaries.
Thus all their complex matrix ranks, even with rational operations and adjoints, are compatible with (1).
The traces on the algebra of the unitaries are not prescribed group traces.

## Argument

### Changing the two weights

Use [the commuting shifts of C1328](Yin_C_A1328_v1.md#two-shifts-with-prescribed-costs) with \(d=\log2\), enlarging the probability space by independent uniform random variables \(r_t\) on \([1,2]\) for \(t\in\mathbb Z^2\), independent also of the original coordinates.
Write \(T_s=U^{s_1}V^{s_2}\) and \(\theta_s(f)=T_s f T_s^{-1}\), using the additional translation \(\theta_s(r_t)=r_{t-s}\).
The same Hilbert space construction with this product probability gives a faithful normal tracial state.
The space is separable since all coordinates have countably generated measurable structures up to null sets.
The predual is separable, since the vector functionals from a countable dense set with both vectors varying span a norm-dense subspace.
Indeed an element of the algebra annihilating them all vanishes, so density follows by duality.

For the original \(X_0,Y_0\) in C1328 set
\[
                   X=\tfrac12 r_0 X_0 r_0^{-1},\qquad
                   Y=\tfrac12 r_0 Y_0 r_0^{-1}.
\]
These are injective contractions, and (1) is unchanged.
The logarithms of the positive weights of the shifts change by at most \(2\log 2\).
The singular laws are the laws of these weights, by removal of the final unitary.
Thus each cost changes by at most \(2\log 2\).
The target functions tend to infinity, giving (2).

For \(s\in\mathbb Z^2\) take the affiliated unit
\[
                        Z_s=X^{s_1}Y^{s_2}=c_s T_s .
\]
Here \(c_0=1\), and each \(c_s\) is a positive finite function almost everywhere.
It is the product of a function of the original coordinates alone and \(r_0/r_{-s}\), by the common similarity.
Consequently the \(c_s\) with \(s\ne0\) are algebraically independent over \(\mathbb C\), with each nonzero polynomial in finitely many of them **nonzero almost everywhere**.
Condition on the original coordinates and \(r_0\).
The remaining variables in this finite test are independent with densities after scaling and inversion, so successive univariate root bounds give the assertion.
This argument applies separately to each polynomial.
It realizes
\[
                         K=\mathbb C(c_s:s\ne0)
\]
as a field in the affiliated algebra, with \(c_s^*=c_s\).
Its translation action is independent of \(\phi\), since (1) gives
\[
             Z_s Z_t=2^{s_2t_1} Z_{s+t},\qquad
             \theta_s(c_t)=2^{s_2t_1}c_{s+t}/c_s .                  \tag{3}
\]

### Finite sums of shifts

Form the ring \(R\) of formal finite sums \(\sum_s f_s T_s\) with coefficients \(f_s\in K\), using (3) for the action, the group law on the \(T_s\) and \(T_s^*=T_{-s}\).
These data give the same ring with involution for every \(\phi\).
We check that every nonzero formal sum acts as an affiliated unit.

On its finite support choose an integer linear functional \(\ell:\mathbb Z^2\to\mathbb Z\) with distinct values, by avoiding finitely many slopes.
For each \(|z|=1\) multiply the terms by \(z^{\ell(s)}\).
This gives a trace-preserving automorphism on the represented algebra, implemented by the diagonal unitary \(z^{\ell(n)}\) in the discrete coordinate \(n\), fixing the trace vector.
Thus the nullity is constant in \(z\).
Removing the smallest power gives a polynomial with leading coefficient an affiliated unit, because every nonzero \(f_s\) has an affiliated inverse.

For detail, over \(L^0(\mathcal M)\) left multiply by the inverse of that coefficient to make the polynomial monic, say \(z^m+\sum_{j=0}^{m-1}b_j z^j\).
There is nothing to check for degree zero.
For positive degree, on the right kernel at \(z\), the map
\[
                       v\longmapsto(v,zv,\ldots,z^{m-1}v)
\]
identifies the kernel with a submodule of the \(z\)-eigenspace of the companion matrix shifting the entries up and having last row \((-b_0,\ldots,-b_{m-1})\).
Modules at distinct scalar eigenvalues are in direct sum on any finite set, by applying the interpolation polynomials of that matrix.
The sum of their dimensions is at most \(m\), using [affiliated columns and support ranks](Yin_C_A0398_v1.md#factoring-a-matrix-across-a-cut).
Indeed on any such finite sum the block map from the separate kernel projections is injective, so its initial and final support traces agree.
A common positive nullity on the whole circle is impossible.
In a finite tracial algebra a square affiliated operator with zero kernel is a unit, by polar decomposition and faithfulness.
This proves the assertion and injectivity on \(R\).

### A common division ring

Any two nonzero elements \(A,B\in R\) have a common nonzero right multiple.
Let \(E_N\) be the space of sums supported on \([-N,N]^2\), viewed as a right vector space over \(K\).
Its dimension is \((2N+1)^2\) by moving the coefficients through the shifts.
The subspaces \(A E_N,B E_N\) have the same dimension and lie in \(E_{N+C}\) for a fixed \(C\).
They must intersect nontrivially for large \(N\).
Hence the fractions \(A B^{-1}\), \(B\ne0\), form a division ring inside the affiliated algebra.
For addition take common right denominators.
For multiplication use \(B^{-1}C=E F^{-1}\) obtained from \(BE=CF\) when \(C\ne0\).
Inversion of a nonzero fraction reverses the pair.
Taking adjoints gives a fraction by the same multiplication rule.
Two fractions agree precisely when the numerators after taking any common right denominator agree in \(R\).
Thus the abstract division ring of these fractions, with involution, is the same in every representation.

Take \(D\) to be its division subring with involution generated over \(\mathbb C\) by \(x=c_{(1,0)}T_{(1,0)}\) and \(y=c_{(0,1)}T_{(0,1)}\).
Positivity in the affiliated algebra gives the asserted nonvanishing, since each \(u^*u\) is positive and the sum of positive affiliated operators is positive.
Equivalently the sum of squares is the Gram operator of the column with those entries.
Elimination over \(D\) preserves the actual rank on affiliated columns, giving the stated equality of all ranks.

Finally take \(i=\sqrt{-1}\) and the four Cayley transforms
\[
           (1-z)(1+z)^{-1},\qquad
           z\in\{x-x^*,\,i(x+x^*),\,y-y^*,\,i(y+y^*)\}.
\]
All four arguments are skew-adjoint, so the denominators are nonzero and the values are unitary.
The same fraction applied to the value recovers the argument, since one plus the value is \(2(1+z)^{-1}\).
Together with the fifth unitary \(i\) these recover \(x,y\) by rational operations.
For instance \(x\) is half the first argument minus \(i/2\) times the second.
This proves the claim.

## Current assessment

[Selected decision](#decision-reviewed-common-division-ring)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T23:40 |
| status | open |
| reason | The common division ring and the tracial realizations at all prescribed growth orders await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equations (1)–(2), same marked division ring with involution, matrix ranks and five unitaries. |
| argument | [Argument](#argument) | Independent similarity weights, (3), circle action, companion matrices, fractions, adjoints and rational recovery. |
| dependency | [C1328](Yin_C_A1328_v1.md#two-shifts-with-prescribed-costs) | The two translations and weights at the prescribed growth orders with scalar one half. |
| dependency | [C398](Yin_C_A0398_v1.md#factoring-a-matrix-across-a-cut) | Rank on affiliated columns, kernels, support equivalence and relative inverses in finite tracial algebras. |

### Decision reviewed-common-division-ring

| Field | Value |
| --- | --- |
| date | 2026-12-22T23:44 |
| status | proved |
| reason | I accept the proof of the embeddings of one ring with involution for all the indicated growth orders. The tracial representations exist without a prescription on group moments. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equations (1)–(2), same marked division ring with involution, matrix ranks and five unitaries. |
| argument | [Argument](#argument) | Independent similarity weights, (3), circle action, companion matrices, fractions, adjoints and rational recovery. |
| dependency | [C1328](Yin_C_A1328_v1.md#two-shifts-with-prescribed-costs) | The two translations and weights at the prescribed growth orders with scalar one half. |
| dependency | [C398](Yin_C_A0398_v1.md#factoring-a-matrix-across-a-cut) | Rank on affiliated columns, kernels, support equivalence and relative inverses in finite tracial algebras. |
| review | [R1282](../audits/reviews/Yin_R_A1282_v1.md#finding) | Full independent verification of the algebra, all matrix ranks, the dependence on the profile and rational recovery. |
