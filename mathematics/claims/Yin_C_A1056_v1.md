---
author: Yin
---

# What survives approximation of commutator cycles by finite paths?

A tuple of finite-rank operators need not have finite matrix support on the group basis.
For a homogeneous commutator equation its entries on each translation orbit form an absolutely summable circulation.
This permits approximation by finite paths, but the topology matters for scalar differentials.

## Statement

### Two closures

Let \(S\) be a finite marking of a discrete group \(G\), \(H=\ell^2(G)=L^2(\mathcal N(G))\), and \(\rho_s\xi=\xi s\).
Use the cycle equation
\[
                        \sum_{s\in S}[\rho_s,T_s]=0.              \tag{1}
\]
Denote its solutions with finitely supported matrices on the group basis by \(Z_c\), with finite-rank operators by \(Z_H\) and with trace-class operators by \(Z_1\).
Use the sum of the component norms.
Then
\[
        Z_c\subseteq Z_H\subseteq Z_1
                 \subseteq\overline{Z_c}^{\,\mathcal S_2}.          \tag{2}
\]
Here \(\mathcal S_2\) is the Hilbert–Schmidt class.
The space \(Z_c\) is the linear span of finite closed paths described below.
For the scalar map \(\phi\) of [C1054](Yin_C_A1054_v1.md#ordinary-finite-rank-operators),
\[
                \phi(Z_c)=0,\qquad
       \phi(Z_H)=\operatorname{span}_{\mathbb C}dF(G).             \tag{3}
\]
In particular, for each scalar derivation \(\delta\) which does not kill \(F(G)\), some sequence in \(Z_H\) tends to zero in Hilbert–Schmidt norm with the evaluation \(\delta\phi\) constantly one.
This is equivalent to failure of continuity of that functional.

There is a sufficient condition for the stronger equality
\[
                            Z_1=\overline{Z_c}^{\,\mathcal S_1},    \tag{4}
\]
using trace norm.
Suppose there are finitely supported functions \(f_i\) on \(G\) tending pointwise to one with the entrywise maps
\[
                     K(x,y)\longmapsto f_i(xy^{-1})K(x,y)
\]
uniformly bounded on trace class.
Then (4) holds, and trace norm can replace Hilbert–Schmidt norm in the sequence assertion.
This condition includes groups with a Følner sequence.
The argument for (2) requires no such hypothesis.

### Bounded operator values

Write \(\lambda_s\) for the left translations and let \(\mathbb CG\) act on \(H\) on the left.
The following are equivalent, without the multiplier assumption.

1. \(Z_H\subseteq\overline{Z_c}^{\,\mathcal S_1}\).
2. Every complex linear derivation \(\partial:\mathbb CG\to\mathcal B(H)\) is a pointwise weak operator limit of inner derivations, allowing nets.
3. For every such derivation and every rectangular matrix \(X\) over \(\mathbb CG\),
   \[
                   P_{\ker X^*}\,\partial(X)\,P_{\ker X}=0 .        \tag{5}
   \]

The operators at individual group elements are bounded.
No uniform bound or continuity for the derivation is assumed.
In particular the multiplier condition suffices for (5).
This tests a different target from the coarse affiliated algebra of [C923](Yin_C_A0923_v1.md#extension).
The scalar derivations in (3) need not be complex linear.

## Argument

### Circulations on the individual orbits

Set \(K_s=T_s\rho_s\).
Then (1) is \(\sum_s(\rho_s K_s\rho_s^{-1}-K_s)=0\).
Use the orbit \(x=h y\) with \(h\) fixed, and take \(K_s(hy,y)\) as the coefficient of the edge from \(y\) to \(ys\).
The equation says precisely that the incoming and outgoing sums agree.
Finite support gives a sum of finite closed paths.
Indeed on a finite supporting graph choose a spanning forest and subtract multiples of the closed paths for the remaining edges, traveling backwards with negative sign when needed.
The remaining circulation on the forest vanishes by successively deleting leaves.
Loops and different labels on the same pair of endpoints count as separate edges.
Converting back by \(T_s=K_s\rho_s^{-1}\) gives the promised description of \(Z_c\).

For trace-class \(K_s\), each orbit has
\[
                          \sum_y|K_s(hy,y)|\le \|K_s\|_1 .
\]
For a rank-one term this follows by Cauchy–Schwarz on the two vectors, then sum a singular value expansion.
Every absolutely summable circulation is an \(\ell^1\) limit of finite complex linear combinations of finite closed paths.
Indeed a bounded edge function annihilating the paths has a potential obtained by integrating from a base vertex, using the negative value on reversing an edge.
Path independence follows by closing one path with the reverse of another.
For real potentials truncate the values to \([-N,N]\).
The bounded truncated potential pairs to zero through its gradient against any summable circulation by absolute convergence and cancellation at vertices.
The truncated differences are bounded by the original edge differences and tend to them.
Apply dominated convergence, treating the real and imaginary parts separately, and then separation by bounded functions on \(\ell^1\).
This proves the assertion.

On any finite set of orbits the approximations therefore converge even in trace norm, since a single matrix unit has trace norm one.
For arbitrary \(T\in Z_1\) first discard all but finitely many orbits with arbitrarily small Hilbert–Schmidt tail, possible by square summability of the entries.
This proves (2).
For (4), apply the indicated entrywise maps to \(K_s\).
They preserve the circulation equations because only the orbit matters.
They converge in trace norm to the identity on each fixed trace-class operator by their uniform bound and density of finite matrices, the latter by truncating rank-one expansions and their two vectors.
Their outputs use only finitely many orbits.
This proves the reverse inclusion in (4), the forward containment of limits in the cycle space following by continuity of (1).

For a left Følner sequence of finite nonempty sets \(E_i\), take \(f_i(g)=|E_i\cap gE_i|/|E_i|\).
The kernel is the Gram matrix of \(|E_i|^{-1/2}1_{x^{-1}E_i}\) indexed by \(x\).
On a rank-one operator with vectors \(a,b\) the entrywise map is the sum of rank-one operators with vectors \(D_u a,D_u b\), where \(D_u(x,x)=|E_i|^{-1/2}1_{x^{-1}E_i}(u)\).
The sum of their trace norms is at most \(\|a\|_2\|b\|_2\) by Cauchy–Schwarz and \(\sum_u D_u^2=I\).
Thus the maps are contractions, with finite supports of the functions and the asserted pointwise limit.

The closed path tuples have integer entries and finite support, so their group-basis tensors lift unchanged to cycles over the rationals.
Consequently (1) of C1054 and complex linearity kill \(Z_c\).
Its trace image on \(Z_H\) is exactly (3) by that claim.
Choose a cycle on which \(\delta\phi\) is one by rescaling, and subtract its approximants in \(Z_c\).
This gives the sequences and the continuity criterion, since a derivation killing \(F(G)\) makes the functional zero.

### The two annihilators

Pair a bounded tuple \(A_s\) with a finite-rank tuple by summing
\[
                        T_{v\otimes w}\longmapsto\tau(v A_s w),
\]
where \(A_s w\) means the action on the vector \(w\) and the pairing of the two \(L^2\) vectors uses the tracial product.
Here \(T_{v\otimes w}\xi=v\tau(w\xi)\) as in C1054.
These are exactly the continuous linear functionals on trace-class tuples.
Indeed the singular value expansion gives the bound by the largest operator norm.
Conversely a continuous functional restricted to rank-one terms is bounded bilinear in \(v,w\), so has this form by Hilbert duality, since \(v\mapsto v^*\) is antiunitary.
Then use density.
Finite-rank tuples are exactly the tests for the weak operator topology of the bounded tuples by the same pairing.
This specifies the dual convention in the [commutator annihilator argument of Connes and Shlyakhtenko](../audits/literature/CS05/Yin_U001.md#general-tuple-applicability-and-pairing-correction).

The annihilator of \(Z_c\) consists of the values \(A_s=\partial(s)\) of the stated derivations.
To check this, for an identity word \(r\) on the marking form the formal derivative by the product rule and \(\partial(s^{-1})=-\lambda_{s^{-1}} A_s\lambda_{s^{-1}}\).
Each positive occurrence in \(r=a s b\) contributes \(\lambda_a A_s\lambda_b\).
For \(r=a s^{-1} b\) it contributes \(-\lambda_{a s^{-1}} A_s\lambda_{s^{-1}b}\).
Testing between \(v,w\) in the group basis gives the tuples
\[
           v a\otimes b w,\qquad
                  -v a s^{-1}\otimes s^{-1} b w
\]
at the respective occurrences.
Under \(K_s=T_s\rho_s\) these are exactly the path of \(r\) starting at the pair \((v,w^{-1})\) on the group basis, with the negative sign for the reverse traversal.
Indeed the first term has row \(v a\) and column \(w^{-1} b^{-1}s^{-1}=w^{-1}a\).
The second has row \(v a s^{-1}\) and column \(w^{-1}b^{-1}=w^{-1}a s^{-1}\).
This accounts for all closed paths and all starting pairs.
Thus annihilation is equivalent to the vanishing of every word derivative at the identity, which by the product and inverse rules gives well-defined derivatives on \(G\) and then on its complex group algebra.
This is the two-sided word rule of [C841](Yin_C_A0841_v1.md#the-conormal-sequence).

The annihilator of \(Z_H\) is exactly the weak operator closure of the inner tuples \(A_s=\lambda_s B-B\lambda_s\).
Indeed testing the inner tuples as \(B\) varies pairs \(B\) with the tensor
\[
                      \sum (v s\otimes w-v\otimes s w)
\]
over all terms of the tuple.
Vanishing for every \(B\) means this tensor is zero, precisely (1).
The closure assertion follows by separation in the weak operator topology.
Convergence on the marks for derivations gives pointwise convergence by the word rule, since multiplication by each fixed operator on either side is weak operator continuous.
Trace norm separation now gives the equivalence of 1 and 2.

An inner tuple satisfies (5) since one occurrence of \(X\) kills the input or the output pairing in each of the two terms.
The identity passes to weak operator limits.
Conversely write an arbitrary finite-rank cycle using the common spans of [C1054](Yin_C_A1054_v1.md#a-formula-on-the-common-finite-spans).
For the corresponding pencil \(X\) and row and column \(v,w\) we have \(vX=0,\ Xw=0\).
The tested value of the derivation on the tuple is
\(\sum_{ij}\tau(v_i(\partial(X)_{ij}w_j))\), since the extra identity term has derivative zero.
The column with entries \(v_i^*\) lies in \(\ker X^*\).
Thus (5) kills this value and the tuple of derivatives annihilates \(Z_H\).
This gives 2 and proves the equivalences.

## Current assessment

[Selected decision](#decision-reviewed-orbit-cycles)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T23:02 |
| status | open |
| reason | Check the two topologies, the edge orientation after right multiplication, all three annihilator tests and the distinction between bounded operator and scalar derivatives. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Approximation by closed paths, both operator ideals with the indicated hypotheses, continuity of scalar tests and the three equivalent bounded-derivation statements. |
| argument | [Argument](#argument) | Orbit estimates, truncation of potentials, trace class multipliers and the two exact annihilators on the fixed marking. |
| dependency | [C1054](Yin_C_A1054_v1.md#statement) | Ordinary finite-rank cycles, rational lifting, common spans and the exact scalar image. |
| support | [C841](Yin_C_A0841_v1.md#the-conormal-sequence) | Two-sided generator derivatives and the word rule. |
| support | [CS05](../audits/literature/CS05/Yin_U001.md#general-tuple-applicability-and-pairing-correction) | Comparison with the bilinear annihilator method for finite-rank commutator tuples. |
| support | [C923](Yin_C_A0923_v1.md#extension) | Comparison with coarse affiliated values. |

### Decision reviewed-orbit-cycles

| Field | Value |
| --- | --- |
| date | 2026-12-20T23:06 |
| status | proved |
| reason | The orbit argument applies to trace-class inputs, and the two annihilators use the same bilinear pairing. Trace norm density uses an additional multiplier hypothesis. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Approximation by closed paths, both operator ideals with the indicated hypotheses, continuity of scalar tests and the three equivalent bounded-derivation statements. |
| argument | [Argument](#argument) | Orbit estimates, truncation of potentials, trace class multipliers and the two exact annihilators on the fixed marking. |
| dependency | [C1054](Yin_C_A1054_v1.md#statement) | Ordinary finite-rank cycles, rational lifting, common spans and the exact scalar image. |
| support | [C841](Yin_C_A0841_v1.md#the-conormal-sequence) | Two-sided generator derivatives and the word rule. |
| support | [CS05](../audits/literature/CS05/Yin_U001.md#general-tuple-applicability-and-pairing-correction) | Comparison with the bilinear annihilator method for finite-rank commutator tuples. |
| support | [C923](Yin_C_A0923_v1.md#extension) | Comparison with coarse affiliated values. |
| review | [R1015](../audits/reviews/Yin_R_A1015_v1.md#finding) | Entire statement and proof, including both topologies and both directions of the operator test. The orbit paragraph now spells out the linear combinations in the statement. |
