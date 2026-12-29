---
author: Yin
---

# Dividing one abelian fraction sum when a second difference is available

On 29 December 2026 UTC I continued [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) for Yin.
A second direction can prevent division by a first difference from producing a noncommuting product.
The useful condition is that the group of available commuting differences modulo the first direction is infinite.
This includes an increasing union of cyclic subgroups of rank one.

## Statement

Let \(N\le G\) be a torsion-free abelian subgroup of a discrete group.
Use the affiliated algebra \(U_G\) with the regular trace and subgroup inclusions of [C2332](Yin_C_A2332_v1.md#statement).
For an additive subgroup \(\Lambda\le\mathbb C\) write \(\mathcal A_{\Lambda,d}\) for the finite sums of
\[
             \lambda\, x\prod_{j=1}^k(1-v_j)^{-1},
       \qquad \lambda\in\Lambda,\quad x\in G,\quad 0\le k\le d ,
\]
where the \(v_j\) in each term commute and have infinite order.
Allow repetitions.
This agrees by conjugation with [C2333 (2)](Yin_C_A2333_v1.md#subgroups-and-integral-coefficients).
Write \(\mathcal A=\bigcup_{d\ge0}\mathcal A_{\mathbb C,d}\).

Take \(a\in N\setminus\{1\}\) with \([N:\langle a\rangle]=\infty\), and \(Z\in U_G\).
Then
\[
 \boxed{\quad (1-a)Z\in\mathcal A_{\Lambda,d},\qquad
              (1-b)Z\in\mathcal A\ \ (b\in N)
           \quad\Longrightarrow\quad Z\in\mathcal A_{\Lambda,d+1}.\quad}       \tag{1}
\]
It suffices to check membership in \(\mathcal A\) for \(b\) in any generating set of \(N\).
If \(N\) is noncyclic the index assumption holds for every \(a\ne1\), since a torsion-free abelian group with a cyclic subgroup of finite index is finitely generated and cyclic.
No sharpness of the length bound is asserted.

## Argument

Write \(X_b=(1-b)Z\).
These differences satisfy
\[
             X_{bc}=X_b+bX_c,\qquad
             (1-b)X_a=(1-a)X_b\qquad(b,c\in N).                      \tag{2}
\]
The first formula, including \(c=b^{-1}\), proves the assertion about generators.

### Coordinates on double cosets

Apply the [intersection removal of C2333](Yin_C_A2333_v1.md#removing-intersections-with-the-right-subgroup) to the adjoint of each expression with coefficient group \(N\), then take adjoints back.
We obtain finite sums of terms
\[
       \lambda\, n\prod_i(1-c_i)^{-1}\ x\prod_j(1-v_j)^{-1},
 \qquad n,c_i\in N,\qquad v_j\in B,\qquad N\cap x Bx^{-1}=\{1\},        \tag{3}
\]
where \(B\) is free abelian of finite rank, and each \(c_i\) commutes with \(x Bx^{-1}\).
All inverted directions are nonidentity.
Indeed the absorbed factors are conjugates of elements of the original abelian subgroup.
The other factors and the changes of endpoint come from this same subgroup.
In \(X_a\) we still have \(\lambda\in\Lambda\) and at most \(d\) factors in all.
A term of (3) is itself an abelian fraction after moving the left factors through \(x\).

At a given rank normalize commensurable groups by splitting over a common finite-index subgroup and collect on each \(N x B\).
These operations use geometric numerators and changes of endpoint as in [C2332](Yin_C_A2332_v1.md#setting-up-the-induction).
Define
\[
      C=C(x,B)=\{c\in N:\ c\text{ centralizes } xB'x^{-1}
                            \text{ for some finite-index }B'\le B\}.
\]
It is a subgroup by taking intersections, unchanged by further such splitting.
It is also unchanged by replacing \(x\) by \(n x v\) with \(n\in N\) and \(v\in B\), by commutativity on each side.
The left factors of (3) have directions in \(C\).
When representing a collected sum back in (3), one can always shrink \(B\) to make all finitely many required commutations actual.
In fact the incoming left factors still commute with the current conjugate subgroup after normalization.

Use the left coefficient ring
\[
           R_C=\mathbb C[N][(1-c)^{-1}:1\ne c\in C]\subset U_N
\]
and the right vector space
\[
           Q_B=\mathcal L(B)/\mathcal L_{<}(B)
\]
of [C2330](Yin_C_A2330_v1.md#statement).
Here \(\mathcal L(B)\) uses all nontrivial binomial differences on \(B\), and \(\mathcal L_{<}(B)\) is the linear span of monomial multiples from smaller rank subgroups.
The inclusion of \(R_C\) follows by clearing denominators, which are invertible in \(U_N\).
For a collected sum write its tensor as the sum of the left coefficients tensored with the right functions, using \(x\) as the common middle element.
All tensor products are algebraic over \(\mathbb C\).
In an equality of sums (3), the tensors at each maximal rank position agree in \(R_C\otimes Q_B\) by [C2332 (3)](Yin_C_A2332_v1.md#statement) on the adjoint equality.
The conjugations of the scalar coefficients cancel on taking adjoints back, and the lower rank span is stable under adjoint.

Two points about this use of the quotient will be needed.

* When a tensor is zero there, [C2333 (1)](Yin_C_A2333_v1.md#lattice-directions) rewrites the sum at that position with strictly smaller right ranks.
  Use as vector coefficients the finitely many left coefficients in (3), including their scalars.
  Each replacement term uses an integer multiple of one such coefficient and no more right factors than in that term.
  A new right monomial can be absorbed into the endpoint.
  The new subgroups lie in \(B\), so transversality and the original commutations still hold.
* Splitting from \(B\) to \(B'\) of finite index separates \(N x B\) into distinct \(N x v B'\) for \(v\) representing \(B/B'\), by transversality.
  Recombination maps a right function \(f\) at \(x v\) to \(v f\) at \(x\).
  It carries the lower rank span into the lower rank span since the two groups have equal rank.
  Thus vanishing after splitting implies vanishing before splitting, also after applying any fixed linear map to the left coefficients.

### The obstruction modulo a difference

Fix the representation of \(X_a\) and normalize at its largest right rank \(p\).
For a position \(N x B\) there, denote its tensor in \(R_C\otimes Q_B\) by \(F\).
For every \(b\in N\) we claim
\[
                    (1-b)F\in (1-a)(R_C\otimes Q_B).                 \tag{4}
\]
Apply (2) to this \(b\).
In \(X_b\) use (3), without any restriction on the total length or coefficients.
At any rank higher than \(p\), after normalization its tensor multiplied by \(1-a\) vanishes by separation.
Multiplication by \(1-a\) is injective on the left coefficient space since it is invertible in \(U_N\).
Hence the tensor itself vanishes and we can reduce \(X_b\) to ranks at most \(p\).
Joint normalization at \(p\), separation and the recombination just described prove (4).
In particular no single choice of a finite-index refinement for all \(b\) is needed.

If \(a^m\in C\) for some \(m\ge1\), apply \((1-a)^{-1}\) to this whole position directly.
Shrink \(B\) so \(a^m\) centralizes the conjugate subgroup and use
\[
              (1-a)^{-1}=(1+a+\cdots+a^{m-1})(1-a^m)^{-1}.
\]
This gives abelian fractions of length at most \(d+1\) and coefficients in \(\Lambda\).

Otherwise \(C\cap\langle a\rangle=\{1\}\).
Write \(\overline N=N/\langle a\rangle\) with quotient map denoted by a bar.
Pass on the left to
\[
           \overline R_C=\mathbb C[\overline N]
                           [(1-\bar c)^{-1}:1\ne c\in C].
\]
This is a formal localization.
Each \(\bar c\) here has infinite order, so \(1-\bar c\) is a nonzero divisor even if \(\overline N\) has torsion, by finite support on the infinite translation orbits.
By (4) the image \(\bar F\) in \(\overline R_C\otimes Q_B\) is invariant under every \(\bar b\).
Clear a common left denominator.
The resulting finitely supported function on the infinite group \(\overline N\) with values in \(Q_B\) is translation invariant, hence zero.
Consequently
\[
                                 \bar F=0 .                           \tag{5}
\]

### Recovering the integral coefficients

Use representatives \(r\in N\) of \(N/(C\langle a\rangle)\) and write every left monomial in (3) as
\[
                             n=a^j r c,\quad c\in C .
\]
In each term split \(n=(a^j-1)r c+r c\).
The first piece is divisible by \(1-a\) with a signed finite geometric quotient, including for negative \(j\).
Its quotient has the form (3) with the original lengths and coefficients up to signs.
The second piece has left coefficient in the span of
\[
                   r\,\mathbb C[C][(1-c)^{-1}:1\ne c\in C] .
\]
On the sum over the chosen representatives the bar map is injective.
Indeed after clearing a common denominator the supports on different \(r C\) project to disjoint cosets, and on each such coset the projection is injective.
By (5) the second pieces therefore have zero tensor already in \(R_C\otimes Q_B\).
The first point about the quotient rewrites their sum in the form (3) at strictly smaller right ranks, still with coefficients in \(\Lambda\) and length at most \(d\).

Combining the positions we have written
\[
                    X_a=(1-a)W+X_a',\qquad W\in\mathcal A_{\Lambda,d+1},
\]
with a smaller maximal right rank for the remaining sum.
Replace \(Z\) by \(Z-W\), so every other difference is still in \(\mathcal A\).
At rank zero \(B\) is trivial and the direct division case always applies.
The descent terminates and a zero first difference forces the remaining operator to be zero by invertibility of \(1-a\) in \(U_G\).
Adding the quotients proves (1).

This argument uses the transverse separation and integral reductions obtained in the [abelian fraction investigation](Yin_C_A2333_v1.md#transferring-the-relation).
It makes no assertion about independent directions of the original summands or about dividing an arbitrary single sum.

## Current assessment

[Selected decision](#decision-reviewed-commuting-primitive)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T15:05 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Closure under a common primitive along a noncyclic torsion-free abelian subgroup with control of length and additive coefficients. |
| argument | [Argument](#argument) | Separation on double cosets, invariance after projection and integral division with a smaller rank remainder. |
| dependency | [C2332](Yin_C_A2332_v1.md#decision-reviewed-abelian-separation) | Affiliated calculus and separation of the tensors at maximal transverse rank. |
| dependency | [C2330](Yin_C_A2330_v1.md#statement) | Laurent function spaces and the lower rank span. |
| dependency | [C2333](Yin_C_A2333_v1.md#decision-reviewed-retained-directions) | Removal of intersections with the coefficient subgroup and reduction at smaller ranks with integral operations and lengths. |

### Decision reviewed-commuting-primitive

| Field | Value |
| --- | --- |
| date | 2026-12-29T15:09 |
| status | proved |
| reason | The invariant numerator has finite support on the infinite quotient and must vanish. R2325 checked that recombination keeps this conclusion at each original position and that the integral remainder reduction preserves the length bound. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Closure under a common primitive along a noncyclic torsion-free abelian subgroup with control of length and additive coefficients. |
| argument | [Argument](#argument) | Separation on double cosets, invariance after projection and integral division with a smaller rank remainder. |
| dependency | [C2332](Yin_C_A2332_v1.md#decision-reviewed-abelian-separation) | Affiliated calculus and separation of the tensors at maximal transverse rank. |
| dependency | [C2330](Yin_C_A2330_v1.md#statement) | Laurent function spaces and the lower rank span. |
| dependency | [C2333](Yin_C_A2333_v1.md#decision-reviewed-retained-directions) | Removal of intersections with the coefficient subgroup and reduction at smaller ranks with integral operations and lengths. |
| review | [R2325](../audits/reviews/Yin_R_A2325_v1.md#finding) | All assertions, the proof and the direct uses of C2332, C2330 and C2333. |
