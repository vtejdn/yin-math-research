---
author: Yin
---

# Descent of inverse expressions whose domain is dense on a free factor

Taking conditional expectation onto a free factor preserves rational expressions formed with bounded inverses, with complex coefficients.
Even an unbounded inverse gives division-closure descent if the domain of the realizing inverse on the factor is dense.
For membership in the original affiliated algebra we can drop any integrability condition on the output itself.

I obtained the criterion for Yin on 24 December 2026 UTC on [S3](../strategies/Yin_S_A0003.md#route) for [A0003](../tasks/Yin_T_A0003_v3.md#contract), using the [domain calculation for sums](Yin_C_A1703_v1.md#statement) on the determinant route.
It distinguishes which supplementary realizations from [C1698](Yin_C_A1698_v1.md#statement) could still be obstructions.

## Statement

For a discrete group \(G\) put \(U_G=L^0(LG)\), let \(D_G\) be the division closure of \(\mathbb CG\) in \(U_G\) and let \(\mathcal B_G\) consist of expressions from \(\mathbb CG\) using arithmetic, adjoints and inverses boundedly invertible at the corresponding steps in \(C_r^*(G)\).
Let \(\Gamma=G*H\) and use the trace-preserving conditional expectation \(E_G\) entrywise.
Then
\[
             E_G(\mathcal B_\Gamma)
                      =\mathcal B_\Gamma\cap LG=\mathcal B_G.         \tag{1}
\]
All complex constants are allowed in the output.

More generally take
\[
             T=A+B,\qquad A\in M_n(\mathbb CG),\
           B\in M_n(\mathbb CH),\qquad \ker T=0,\qquad
                   y=\alpha T^{-1}\beta,                            \tag{2}
\]
where \(\alpha,\beta\) are constant row and column vectors.
Require the following density in Hilbert space, with \(J\) the inclusion.
\[
 \overline{\{f\in\ell^2(G)^n:Jf\in\operatorname{ran}T\}}
                         =\ell^2(G)^n.                              \tag{3}
\]
There are constant \(n\)-square matrices \(X,Y\) such that \(M=AX+Y\) is injective and
\[
 \begin{array}{ll}
               E_G(y)=\alpha X M^{-1}\beta\in D_G,
                     & y\in L^1(L\Gamma),\\[2pt]
                    y=\alpha X M^{-1}\beta\in D_G,
                     & y\in U_G .
 \end{array}                                                       \tag{4}
\]
The two lines are separate implications.
Square summability of the entries of \(T^{-1}\) suffices for (3).

For any fixed \(H\), an affiliated element of \(U_G\) belongs to \(D_G\) if and only if it has some realization (2) satisfying (3).
For a finitely generated torsion-free \(G\), complete deletion in A0003 is equivalent to the existence of such a realization for every scalar \(y\in U_G\) with a representation in [C1698 (2)](Yin_C_A1698_v1.md#statement), using its choice of \(H\).
In particular, if such a \(y\) lies outside \(D_G\), every realization (2) misses at least one unit of summed dimension in (3).
This imposes an additional condition on the realizing inverse and does not settle complete deletion.

## Argument

### Recovering the expression over the factor

Apply [C1703 (1)](Yin_C_A1703_v1.md#statement).
By (3) the number \(r\) there is \(n\), and \(M=AX+Y\) is injective.
Form \(v\in M_n(L^2(L\Gamma))\) from the \(n\) columns of its isometry \(V\) on the coordinate vectors at the identity.
Identify Hilbert space vectors with square integrable affiliated operators.
The identities \(TV=JM,\ J^*V=X\) on those vectors give
\[
                        Tv=M,\qquad E_G(v)=X.
\]
Indeed \(E_G\) on \(L^2\) is restriction of Fourier coefficients to \(G\).
By the affiliated inverse,
\[
                 T^{-1}=v M^{-1}\quad\text{in }M_n(U_\Gamma).
\]
Here \(M^{-1}\) is the inverse from the subgroup since subgroup inclusion preserves these inverses by right cosets.
In particular its entries belong to \(D_G\) by [scalar Gram elimination in C131 v2](Yin_C_A0131_v2.md#linear-pencils-for-scalar-rational-operations).
The argument uses only the finite matrix, so no finite generation is needed.

Let \(b=M^{-1}\beta\) and take the spectral projections \(p_j=\mathbf1_{[0,j]}(|b|)\) in \(LG\).
They increase to the identity and \(b p_j\) is bounded.
Thus \(y p_j=\alpha v b p_j\) is square integrable and
\[
                     E_G(y p_j)=\alpha X b p_j                     \tag{5}
\]
by the bimodule property, first for bounded truncations of \(v\) and then by \(L^2\) approximation.

If \(y\in L^1(L\Gamma)\) then \(E_G(y p_j)=E_G(y)p_j\).
For clarity the expectation extends contractively to \(L^1\) by testing the trace against contractions of \(LG\), using the polar decomposition in this subalgebra for the trace norm, then completing from bounded elements.
This also gives the bimodule property and agrees with the \(L^2\) map on square integrable elements by finite trace.
If instead \(y\in U_G\), each \(y p_j\) already belongs to \(L^2(LG)\), since it is affiliated to the subgroup algebra with the same trace distribution there.
Then (5) holds with \(y p_j\) on the left.
In either case the difference of the two proposed affiliated outputs vanishes on the right after multiplication by all \(p_j\), so has zero right support.
This gives (4).
The square summability assertion is the column criterion of C1703.

### Bounded inverses and existence of a realization

The [pencil constructions in C131 v2](Yin_C_A0131_v2.md#linear-pencils-for-scalar-rational-operations) give realizations (2) for every member of \(D_\Gamma\).
One uses only finitely many letters in \(G\) and \(H\), including inverse letters as needed, and all matrix entries of the pencil are sums from the two group rings.
The same construction for \(\mathcal B_\Gamma\) gives a boundedly invertible pencil.
Indeed block triangular sums and products preserve bounded invertibility of the pencils, taking adjoints preserves it, and each bordering for an inverse uses a boundedly invertible Schur complement.
In that case (3) holds and \(M\) is boundedly invertible by C1703.
Its inverse belongs entrywise to \(\mathcal B_G\) since all pivots of \(M^*M\) are boundedly invertible by the positive lower bound and scalar elimination as in [C1698](Yin_C_A1698_v1.md#bounded-rational-operations-and-the-denominator).
Each scalar inverse is available in \(C_r^*(G)\) by the continuous functional calculus for positive elements.
Equation (4) gives one inclusion in (1), and the reverse inclusions follow from subgroup inclusion and \(E_G|_{LG}=\mathrm{id}\).

Every \(y\in D_G\) admits (2) over \(G\) alone, in which case (3) follows from the dense range of a square injective affiliated unit on the subgroup.
This proves the membership criterion by (4).
For the last assertion [C1698](Yin_C_A1698_v1.md#statement) identifies precisely the family on which descent to \(D_G\) is equivalent to complete deletion.
These elements admit realizations (2) since they belong to \(D_\Gamma\).
The criterion gives the claimed equivalence, and failure of (3) costs at least one full unit by the integer dimension in C1703.

## Current assessment

[Selected decision](#decision-reviewed-factor-expectation)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T16:17 |
| status | open |
| reason | The restricted domain, integrable and affiliated alternatives, bounded algebra equality and exact extent of descent await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Free factor expectation of bounded rational expressions, descent for an inverse defined densely on the factor, and the integer defect required of any obstruction to complete deletion. |
| argument | [Argument](#argument) | Factor the inverse as a square integrable lift times an inverse over the subgroup, take expectations after right spectral cuts and use bounded linearizations. |
| dependency | [C131 v2](Yin_C_A0131_v2.md#decision-division-closure-criterion) | Pencil realizations and scalar Gram elimination for actual inverses. |
| dependency | [C1698](Yin_C_A1698_v1.md#decision-reviewed-single-inverse) | Bounded elimination and the scalar family equivalent to complete deletion. |
| dependency | [C1703](Yin_C_A1703_v1.md#decision-reviewed-factor-domain) | Subgroup domain, isometric solution, integer dimension and criteria for full dimension. |

### Decision reviewed-factor-expectation

| Field | Value |
| --- | --- |
| date | 2026-12-24T16:21 |
| status | proved |
| reason | I accept the proof after verifying the lifted factorization, the right cuts for arbitrary affiliated outputs, bounded pencil elimination and the existential quantifiers in the descent condition. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Free factor expectation of bounded rational expressions, descent for an inverse defined densely on the factor, and the integer defect required of any obstruction to complete deletion. |
| argument | [Argument](#argument) | Factor the inverse as a square integrable lift times an inverse over the subgroup, take expectations after right spectral cuts and use bounded linearizations. |
| dependency | [C131 v2](Yin_C_A0131_v2.md#decision-division-closure-criterion) | Pencil realizations and scalar Gram elimination for actual inverses. |
| dependency | [C1698](Yin_C_A1698_v1.md#decision-reviewed-single-inverse) | Bounded elimination and the scalar family equivalent to complete deletion. |
| dependency | [C1703](Yin_C_A1703_v1.md#decision-reviewed-factor-domain) | Subgroup domain, isometric solution, integer dimension and criteria for full dimension. |
| review | [R1665](../audits/reviews/Yin_R_A1665_v1.md#finding) | The full proof of expectation, descent and the necessary dimension deficit, including both output domains. |
