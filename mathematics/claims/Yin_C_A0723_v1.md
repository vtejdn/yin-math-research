---
author: Yin
---

# Recovering a rational value from an equation and a second approximation

On 16 December 2026 UTC I investigated how to use the [root distribution of C721](Yin_C_A0721_v1.md#statement) when the approximation in [C722](Yin_C_A0722_v1.md#statement) comes from a different commutative algebra at every accuracy.
The argument below keeps **one equation fixed**.
It uses a second approximation only after choosing the separation of the distinct roots of that equation.
The two algebras can be different even as subalgebras of the original group ring.
This is the step needed to change levels in the [subgroup comparison of S45](../strategies/Yin_S_A0045.md#next-tests) for [A0005](../tasks/Yin_T_A0005_v1.md#contract), [A0007](../tasks/Yin_T_A0007_v4.md#contract) and [A0008](../tasks/Yin_T_A0008_v2.md#contract).

## Statement

Let \(G\) be a discrete group satisfying \(D(G)\), the nonnegative logarithmic Fuglede–Kadison determinant bound for all integral matrices over \(G\) with zero omitted.
Use left convolution, canonical trace \(\tau\), \(k=\overline{\mathbb Q}\), the actual regular closure \(R_k(G)\) of \(kG\) in the affiliated algebra and its rank closure \(E_k(G)\).
Take \(K\le G\) and a commutative algebra \(\mathcal B\subseteq\mathbb CK\) of [C718 (1)](Yin_C_A0718_v1.md#statement-at-one-level), constructed with all its group labels in \(K\).
Let \(e_i\) be its component projections and \(F_i\) the fraction fields over \(k\) on the components as in [C721](Yin_C_A0721_v1.md#statement).

Take commuting normal elements \(f\in E_k(G)\), \(a_0,\ldots,a_d\in R_k(K)\) with spectral resolutions commuting with one another and with \(\mathcal B\).
Allow affiliated elements.
Assume

* on every \(e_i\) each \(e_i a_j\) is algebraic over \(F_i\) in the commutative affiliated algebra of the joint spectral resolutions,
* the common zero set of \(a_0,\ldots,a_d\) has trace zero.

Write \(P(Y)=\sum_{j=0}^d a_jY^j\), let \(p\) be the zero projection of \(P(f)\), and let \(\Delta_P\) denote the minimum distance between **distinct** roots of the scalar polynomial at the given coefficient values, with \(+\infty\) for fewer than two distinct roots.
Ignore null sets where values are infinite or the polynomial vanishes identically.
Then \(\Delta_P>0\) almost everywhere.
This is measurable, for instance by partitioning according to degree and the degrees in the Euclidean algorithm with the derivative, removing repetitions and taking local continuous choices at simple roots.
It depends on the coefficients alone.

For every \(\eta>0\) and measurable affiliated function \(b\) of \(\mathcal B\), there exists
\[
             g\in \prod_i F_i[e_i a_0,\ldots,e_i a_d]
                         \ \subseteq R_k(K)
\]
such that
\[
       \operatorname{rk}(f-g)
          \le \tau(1-p)+2\tau\left(p\,1_{\{\Delta_P\le2\eta\}
                                           \,\cup\,\{|f-b|\ge\eta\}}\right).
                                                                    \tag{1}
\]
The product is the internal sum with units \(e_i\).
The estimate has no dependence on the degrees of the coefficients over \(F_i\) or on the number of components.
The choice of \(\eta\) to make the separation exception small uses the fixed polynomial only.
In particular the statement permits the use of increasingly large fields for the second approximation, with no common bound for their degrees.

## Finite extensions on a component

Fix one component \(e=e_i\) and put \(F=F_i\).
The idempotents and the polynomials of the component over \(k\) lie in \(kK\) by [C718 (5)](Yin_C_A0718_v1.md#uniform-denominators-and-coefficient-conjugation).
Its nonzero polynomials have support \(e\).
Therefore \(F\) lies in \(eR_k(K)e\) by using relative inverses.
If desired one can use the fraction field of the \(k\)-coefficient invariant polynomials directly, since the finite averaging construction over roots of unity gives exactly that algebra.
The zero projection \(p\) belongs to \(E_k(G)\) by the relative inverse formula and [C417](Yin_C_A0417_v1.md#operations-and-limits).

The algebra \(F[ea_0,\ldots,ea_d]\) is a product of finitely many fields \(L\) finite over \(F\), each with an idempotent \(u\le e\) as unit.
Indeed adjoin the coefficients one at a time.
On each current field a new generator is algebraic, so its algebra is a polynomial quotient by its monic minimal relation.
That relation has no repeated irreducible factor since the ambient algebra of measurable functions has no nonzero nilpotent.
The product decomposition follows by the polynomial Bézout identity for relatively prime factors.
Idempotents here are measurable projections.
In particular each \(u\) belongs to \(R_k(K)\) and commutes with \(p\) and \(f\).

Consider one such \(L\) with \(q=up\ne0\).
The restriction of \(L\) to \(q\) remains a field isomorphic to \(L\), since a nonzero element is invertible on \(u\).
At least one \(ua_j\) is nonzero in \(L\).
Thus the relation \(P(f)=0\) on \(q\) implies that \(qf\) is algebraic over the restricted \(L\).
Decompose \(L[qf]\) on \(q\) into fields \(L_v\) with units \(v\) by the same argument.
Here \(v\le q\), all the \(v\) belong to \(E_k(G)\), and they sum to \(q\).
They arise from distinct monic irreducible factors \(R_v\) over \(L\) of the polynomial with the restricted coefficients.
Set
\[
          n_v=[L_v:L]=\deg R_v,\quad N=[L:F],\qquad
          c_v=\tau(v)/\tau(q).
\]
The embeddings of \(L_v\) over \(F\) first evaluate the coefficient tuple on one of the \(N\) embeddings of \(L\) and then evaluate \(f\) at one of the \(n_v\) roots of the corresponding \(R_v\).

We spell out the specialization in this description.
Use a primitive element for \(L/F\) and its power basis, as in [C721](Yin_C_A0721_v1.md#recovering-the-measures-and-finite-tuples).
At almost every base point its polynomial has \(N\) distinct finite roots.
Each permits evaluation of the coefficient tuple and the coefficients of the finitely many \(R_v\).
Every nonzero member of any fixed finite list from \(L\) stays nonzero at all \(N\) evaluations off a null set.
Indeed the determinant of its multiplication on \(L\) is nonzero in \(F\), and at the simple roots it is the product of those evaluations by the invertible power-basis evaluation matrix.
Apply this also to denominators, discriminants and the identities separating the different factors by Bézout.
For each base point left over and each of the \(N\) choices, the \(n_v\) roots are distinct, disjoint from the roots for the other \(v\), and are roots of the evaluated \(P\).
The resulting \(Nn_v\) tuples for the given \(v\) are the evaluations in C721.
Indeed the tower power bases first for \(L/F\) and then for \(L_v/L\) evaluate invertibly by two successive power-basis matrices.
Changing to a single primitive basis has nonzero determinant over \(F\), so gives exactly the same evaluations almost everywhere.
This uses separability in characteristic zero and only finitely many exclusions.

## Choosing a value in the smaller field

Let
\[
           S=\{\Delta_P>2\eta,\ |f-b|<\eta\}.
\]
On \(v\) use the tuple assertion of [C721 (1)](Yin_C_A0721_v1.md#recovering-the-measures-and-finite-tuples).
All its hypotheses hold, since \(v\) and the tuple restricted to it belong to \(E_k(G)\), they commute with \(\mathcal B\), and the algebra generated on \(v\) is precisely the field just described.
In the probability obtained by restricting trace to \(q\) and dividing by \(\tau(q)\), the probabilities are obtained by integrating over the common base, averaging uniformly over the \(N\) coefficient choices and assigning mass \(c_v/n_v\) to each root for \(v\).
In fact the formula on \(v\) uses the uniform \(Nn_v\) choices and its multiplier is \(c_v\).
The base measure and the first \(N\) evaluations are the same for every \(v\).

At a fixed base point and one fixed coefficient choice, \(b\) has a single value.
At most one of the distinct candidate roots over all \(v\) can give the event \(S\).
This follows from the strict distance threshold and the definition of \(\Delta_P\).
Consequently
\[
                     \tau(q1_S)\le\tau(q)\max_v c_v/n_v .          \tag{2}
\]
If the maximum is greater than \(1/2\), the maximizing \(v\) has \(n_v=1\).
The corresponding value of \(f\) on \(v\) is the restriction of an element \(g_u\) of \(L\) on the entire \(u\), since a linear factor has its root in \(L\).
Thus the measure on \(q\) where \(f\ne g_u\) is at most \(\tau(q)(1-c_v)\le\tau(q1_{S^c})\).
If the maximum is at most \(1/2\), take \(g_u=0\).
The whole measure of \(q\) is then at most \(2\tau(q1_{S^c})\) by (2).
For \(up=0\) use zero as well.

Adding these choices over \(u\) and \(e_i\) gives the asserted \(g\).
On \(1-p\) allow the full trace as loss.
Rank is measure of disagreement here by commutative spectral calculus, proving (1).

This argument uses equal weights only **within** a single irreducible equation.
The constants \(c_v\) of different factors can be arbitrary.
Their independence of the base point and of the choice of coefficient values is what allows a single element of \(L\) to be used on each \(u\).

## Current assessment

[Selected decision](#decision-reviewed-second-approximation)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-16T00:54 |
| status | open |
| reason | The second approximation need not lie in the same algebra as the coefficients of the first polynomial. Check the uniform evaluations in the tower and the choice of one element on each idempotent. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The two levels, separation exception and the approximation in the specified actual regular closure. |
| argument | [Extensions](#finite-extensions-on-a-component) | Decomposition on two sets of idempotents, specializations of the tower and preservation of distinctness. |
| argument | [Value](#choosing-a-value-in-the-smaller-field) | Relative weights, the bound (2), strict majority and the error on the complement. |
| dependency | [C718](Yin_C_A0718_v1.md#uniform-denominators-and-coefficient-conjugation) | Component polynomials over the algebraic numbers lift in the subgroup ring. |
| dependency | [C721](Yin_C_A0721_v1.md#recovering-the-measures-and-finite-tuples) | Conditional probabilities for the finite fields generated by the coefficients and one root. |
| dependency | [C417](Yin_C_A0417_v1.md#operations-and-limits) | Relative inverses, subgroup inclusions and rank closure. |
| support | [Hungerford](../literature/pdf/Hun74.pdf#page=313) | Proposition V.6.15(i) on primitive elements. |

### Decision reviewed-second-approximation

| Field | Value |
| --- | --- |
| date | 2026-12-16T00:59 |
| status | proved |
| reason | On each coefficient field all evaluations have the same weight before the final choice of root. The factors contributing a conditional probability above one half must be linear. The bound preserves the earlier separation exception. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The two levels, separation exception and the approximation in the specified actual regular closure. |
| argument | [Extensions](#finite-extensions-on-a-component) | Decomposition on two sets of idempotents, specializations of the tower and preservation of distinctness. |
| argument | [Value](#choosing-a-value-in-the-smaller-field) | Relative weights, the bound (2), strict majority and the error on the complement. |
| dependency | [C718](Yin_C_A0718_v1.md#uniform-denominators-and-coefficient-conjugation) | Component polynomials over the algebraic numbers lift in the subgroup ring. |
| dependency | [C721](Yin_C_A0721_v1.md#recovering-the-measures-and-finite-tuples) | Conditional probabilities for the finite fields generated by the coefficients and one root. |
| dependency | [C417](Yin_C_A0417_v1.md#operations-and-limits) | Relative inverses, subgroup inclusions and rank closure. |
| support | [Hungerford](../literature/pdf/Hun74.pdf#page=313) | Proposition V.6.15(i) on primitive elements. |
| support | [Hungerford on comaximal ideals](../literature/pdf/Hun74.pdf#page=157) | III.2.25 and III.2.27 for the product of field factors. |
| support | [Hungerford on polynomial ideals](../audits/literature/Hun74/Yin_U006.md#hun74-principal-ideals) | The polynomial Bézout identities. |
| support | [Anantharaman and Popa](../literature/pdf/AP18.pdf#page=59) | Corollary 3.2.2 for the spectral calculus used here and §7.2 on affiliated operators. |
| review | [R674](../audits/reviews/Yin_R_A0674_v1.md#finding) | The complete recovery estimate and its hypotheses when changing levels. |
