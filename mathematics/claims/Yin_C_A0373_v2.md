---
author: Yin
---

# One-sided finite cyclic-coset recovery

## Statement

Use the actual group, cyclic subgroup, affiliated ring and induced modules of [C373 v1](../claims/Yin_C_A0373_v1.md#statement).
That version requires both tensor sides to have finite cyclic-coset expressions and proves both rational coset conclusions.
The following statement gives the corresponding one-sided conclusion from only one of those conditions.

Let \(R=\mathbb CG\), \(U=U_G\), \(\widetilde X=U(H)\otimes_{\mathbb CH}R\subset U\), and \(X_{\mathrm{rat}}^0=\mathbb C(h)\otimes_{\mathbb CH}R\subset U\).
Suppose an actual identity
\[
 u\otimes_{\mathbb C}1-1\otimes_{\mathbb C}u
   =\sum_j(l_jg_j\otimes_{\mathbb C}r_j-l_j\otimes_{\mathbb C}g_jr_j)
\]
has finitely many terms, with every \(l_j\in\widetilde X\), every \(r_j\in U\), and \(g_j\in G\).
Then
\[
                         u\in X_{\mathrm{rat}}^0\subset D_G.
\]
There is no restriction on the second tensor legs.
The mirror statement holds when only the second legs have finite left cyclic-coset expressions.

## Argument

### Quotient argument

The embedding and flat-quotient arguments of the preceding version give the flat right \(R\)-module
\[
 N=\widetilde X/X_{\mathrm{rat}}^0
   \cong (U(H)/\mathbb C(h))\otimes_{\mathbb CH}R.
\]
The actual inclusion \(R\hookrightarrow U\) is injective as a map of left \(R\)-modules.
It does not require \(R\) to be a domain or \(U\) to be flat.
Flatness of \(N\) therefore gives an injection
\[
                 N=N\otimes_R R\longrightarrow N\otimes_R U,
                 \qquad n\longmapsto n\otimes1.
\]

First take the complex vector-space quotient on the first factor of the original identity.
The right side lies in \(\widetilde X\otimes_{\mathbb C}U\), and \(1\in\widetilde X\), so the image is \([u]\otimes_{\mathbb C}1=0\).
Since \(1\ne0\), this proves \(u\in\widetilde X\).
Both sides are now an equality in the embedded complex tensor product \(\widetilde X\otimes_{\mathbb C}U\).
Pass to the quotient of the first factor by \(X_{\mathrm{rat}}^0\), and then balance over \(R\).
Each boundary term vanishes by the actual right and left module actions.
The term \(1\otimes u\) vanishes because \(1\in X_{\mathrm{rat}}^0\).
Thus \([u]\otimes_R1=0\) in \(N\otimes_R U\), and the displayed injection forces \([u]=0\).
This proves the conclusion.
The left-module argument gives the mirror statement.

### Original witnesses and the retained obstruction

On the original finite-rank equation, it consequently suffices to check only that every restored first leg \(s^{-1}x_{jk}\) belongs to \(\widetilde X\).
There is no finite-coset requirement on \(y_{jk}t^{-1}\), although it remains an actual affiliated tensor factor.
In particular original first legs in \(X\), together with an actual cyclic affiliated-unit outer denominator \(s\), suffice; the other denominator \(t\) may be any actual admissible outer denominator.
The mirror conclusion uses only the second legs and cyclic \(t\).
If all restored first legs belong to \(X\subset L^2(G)\), the same initial vector-space argument puts \(u\) in \(X\), and the unique rational coset coefficients belong to \(\mathbb C(h)\cap L^2(H)\); the boundedness conclusion of C373 follows on this one side alone.

The positive boundedly invertible noncyclic denominator example in C373 still prevents assuming the restored first-leg condition from arbitrary original group-ring first legs.
Its rational element has no finite right cyclic-coset expression for the fixed subgroup used there.
This strengthening does not supply an unrestricted A0003 certificate or make the finite-coset condition necessary for every rational element.

## Assessment history

### Decision candidate

| Field | Value |
| --- | --- |
| date | 2026-12-01T20:57 |
| status | open |
| reason | The one-sided strengthening and its exact original-denominator consequence await independent inspection together with the underlying induced quotient. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | One-sided finite cyclic-coset recovery with arbitrary other tensor legs, and the mirrored assertion. |
| argument | [Argument](#argument) | Complex vector-space restriction, induced flat quotient, balancing against the full affiliated module, original-witness and square-integrable consequences. |
| dependency | [Underlying induced modules](Yin_C_A0373_v1.md#argument) | Actual unbounded embeddings, flat induced rational quotients, square-integrable coset uniqueness, cyclic inverse preservation and the noncyclic denominator obstruction. |

### Decision reviewed-one-sided-recovery

| Field | Value |
| --- | --- |
| date | 2026-12-01T21:05 |
| status | proved |
| reason | Separate independent review verifies the one-sided strengthening using the exact induced quotient and the actual inclusion of the group ring into its affiliated algebra. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Entire one-sided recovery, arbitrary opposite affiliated legs and the mirrored assertion. |
| argument | [Argument](#argument) | Whole stronger tensor injection, initial complex restriction, original-witness consequence and one-sided square-integrable refinement. |
| dependency | [Underlying induced modules](Yin_C_A0373_v1.md#argument) | Actual unbounded embeddings, flat induced rational quotients, square-integrable coset uniqueness, cyclic inverse preservation and the noncyclic denominator obstruction. |
| review | [Independent whole finding](../audits/reviews/Yin_R_A0273_v1.md#one-sided-strengthening) | Complete strengthened statement and argument and the exact declared v1 dependency; no automatic transfer of the earlier verdict. |

## Current assessment

[Selected decision](#decision-reviewed-one-sided-recovery)
