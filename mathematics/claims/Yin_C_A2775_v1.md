---
author: Yin
---

# Moving lists of coordinates in a scaled product with two different factors

For [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#route) we tested the construction of [C2015 (1)](Yin_C_A2015_v1.md#why-look-at-the-two-products) with a change at every step.
Two different ways of reaching the same output can be incompatible even for nonnormal factors unrelated by adjoint.
The obstruction below does not require long intervals without changes or any rank integrality in the coordinate groups.

## Statement

### Projections and a period

Let \(H\) be any discrete group and take the unrestricted product \(G=H^{\mathbb Z}\) as a discrete group.
Use left convolution and the group trace summed on matrix diagonals.
Let \((\alpha x)_i=x_{i-1}\), \((\gamma x)_i=\gamma_i(x_i)\) for any automorphisms \(\gamma_i\) of \(H\), and \(\beta=\alpha\gamma\).
For \(k\ge1\) take \(A,B\in M_k(\mathbb C G)\) satisfying
\[
                        T=AB=q\,\alpha(A)\beta(B),\qquad q>1 .        \tag{1}
\]
For a list \(f:I\to\mathbb Z\), \(I\ne\varnothing\), write \(A[f],B[f],T[f]\) for the group-ring matrices obtained by applying \(x\mapsto(x_{f(j)})_{j\in I}\) and collecting coincident labels.
Write \(A_i,B_i,T_i\) for the singleton projections.
The map \(\gamma_f\) on \(H^I\) acts by \(\gamma_{f(j)}\) in coordinate \(j\).

Write \(z_i=(x_i)_{x\in\operatorname{supp}T}\), with the same ordering of the labels at all sites.
Call two sites equivalent when one automorphism of \(H\) carries the entire tuple of one to that of the other.
Let \(d\ge0\) generate the subgroup of the integers spanned by all differences of equivalent sites.
For \(d=0\) take residues to mean the integers themselves.
For nonempty finite \(f\), injectivity of \(T[f]\) depends only on the set of residues of its entries modulo \(d\).
A common shift of the residues preserves the answer.

Suppose \(d>0\) and there is a nonempty finite list \(f\) meeting all residues such that \(T[f]\) is noninjective.

* If \(T\) is injective, for every sufficiently large \(n\) the projection to \([-n,n]\) has kernel trace strictly between zero and one.
* The full \(T\) is noninjective if there are finitely many equivalence classes of sites.
  More generally this holds if a fixed finite collection of these classes can be reached from every integer in a bounded number of steps of length \(d\) in the positive direction, allowing zero steps.

### Two ways of forcing noninjectivity

1. Suppose three sites \(s,t,r\) satisfy
   \[
        z_t=z_s,\qquad z_r=z_{s+1},\qquad z_{t+1}=z_{r+1},\qquad
        A_t=A_s,\quad B_t=B_s,\qquad
        (\gamma_t\gamma_s^{-1})^2=\gamma_r^2=1 .                    \tag{2}
   \]
   Then \(d=1\) and \(T[f]\) is noninjective on every nonempty finite list.
2. On any nonempty list \(f\), suppose \(\gamma_f^2=1\) and \(T[f+1]=\sigma(T[f])\) for a group automorphism \(\sigma\) of \(H^I\) satisfying
   \[
                        \sigma^2=1\quad\text{or}\quad
                           \gamma_f\sigma\gamma_f=\sigma^{-1}.       \tag{3}
   \]
   Then \(T[f]\) is noninjective.
   In particular if \(z_s=z_{t+1},\ z_t=z_{s+1}\) and \(\gamma_s^2=\gamma_t^2=1\), one has \(d=1\) or \(2\) and \(f=(s,t)\) is a noninjective test meeting all residues.

These statements include the five-state construction below, which admits no injective solution.
For torsion-free \(H\), even the strictly fractional projected kernel trace in the first part would give a torsion-free counterexample by [C1114](Yin_C_A1114_v1.md#statement).
Neither such a rank nor a solution of (1) with integral coefficients and injective product is obtained here.

## Argument

### Moving some coordinates while keeping the others in place

By applying \(\alpha^{-1}\) before projecting, as in [C2769 (9)](Yin_C_A2769_v1.md#unchanged-intervals),
\[
             T[f]=A[f]B[f],\qquad
             T[f+1]=q A[f]\gamma_f(B[f]).                            \tag{4}
\]
An injective square has full initial and final supports by equality of their traces.
Thus its inverse exists in the affiliated algebra, and injectivity of a square product is equivalent to injectivity of both square factors.
One can also see necessity by comparing each factor rank with the product rank.
Consequently \(T[f]\) is injective exactly when \(T[f+1]\) is.
This applies to infinite lists too.

Replacing entries by equivalent ones preserves injectivity, even simultaneously with different equivalences, by the coordinate automorphism of \(H^I\) on the output labels of \(T[f]\).
If \(s,t\) are equivalent, one can therefore add \(t-s\) to any selection of entries having a common value \(i\), keeping all other entries unchanged.
Shift the whole list by \(s-i\), replace just those entries by \(t\), and undo the shift.
These steps use (4) and the equivalence.
Reversing the procedure permits the opposite increment.
By a finite integer combination, any such selection can be moved by \(d\) whenever \(d>0\).
For finite lists move to chosen representatives of the residues.
Repetitions and permutations have no effect, since embedding by repeated coordinates preserves the regular law by right coset decomposition.
This proves the assertion on residues.

In particular all sufficiently large centered intervals are noninjective under the stated test on all residues.
When \(T\) is injective their kernel traces tend to zero by [the moment argument in C2769](Yin_C_A2769_v1.md#two-different-factors).
It applies here since the projected coefficient sums are bounded by that of \(T\), and the labels in each fixed moment are eventually separated.
This proves strict fractionality.

For finitely many classes replace all entries in the full list \(i\mapsto i\) by their class representatives and discard repetitions as above.
The resulting list still meets every residue, since equivalent sites differ by a multiple of \(d\).
For the bounded hitting condition, advance the entire list by \(d\) at each step, holding entries already in the selected classes in place.
To do this replace these entries first by the prescribed finite representatives, advance the entire list, then move the designated entries back by \(d\) using only finitely many common values.
The equivalences may be undone on those entries as desired.
All other entries advance by \(d\).
After the fixed number of steps all entries can be replaced by the finitely many representatives.
The same noninjectivity follows.

### An incompatible triangle

In (2) we have \(s\equiv t,\ r\equiv s+1,\ t\equiv r\) modulo \(d\).
Thus \(d=1\).
If any nonempty finite list gave an injective product then all singleton products would be injective.
Put \(\rho=\gamma_t\gamma_s^{-1}\).
Work in \(L^0(M_k(\mathcal N(H)))\), taking affiliated closures in products and using the inverses of injective squares as in [C2319 (1)](Yin_C_A2319_v1.md#two-finite-computations).
By (4) and (2) the same unit satisfies
\[
  R=T_{s+1}^{-1}T_{t+1}
    =\gamma_s(B_s)^{-1}\gamma_t(B_s)
    =T_r^{-1}T_{r+1}
    =q B_r^{-1}\gamma_r(B_r).                                      \tag{5}
\]
The first cancellation uses the common left factor \(q A_s=q A_t\).
The second uses \(A_r\) on the two outputs at \(r\).
Since \(\rho\) interchanges \(\gamma_s(B_s)\) and \(\gamma_t(B_s)\), while \(\gamma_r\) interchanges \(B_r\) and \(\gamma_r(B_r)\), we obtain
\[
            \rho(R)=R^{-1},\qquad
            \gamma_r(R)=q^2 R^{-1},\qquad
            (\rho\gamma_r)(R)=q^2 R .
\]
This is impossible.
The last automorphism preserves the singular law of \(R\).
The intervals \([q^{2n},q^{2n+2})\) for integers \(n\) would all have equal mass, although their masses sum to \(k\) by invertibility and dense definition.
No integrability of the logarithm is used.

### A single return up to automorphism

Suppose now that \(T_0'=T[f]\) is injective in the second test.
Writing \(\theta=\gamma_f\), (4) gives
\[
           R=(T_0')^{-1}\sigma(T_0')=q B[f]^{-1}\theta(B[f]),
                       \qquad \theta(R)=q^2 R^{-1}.
\]
If \(\sigma^2=1\), then \(\sigma(R)=R^{-1}\), which gives the same contradiction as (5).
Otherwise use the second condition in (3).
Put
\[
     U_n=R\,\sigma(R)\cdots\sigma^{n-1}(R)=(T_0')^{-1}\sigma^n(T_0')
                        \qquad(n\ge1).
\]
Its singular laws and those of its inverse are uniformly tight at infinity.
Indeed the trace above \(u^2\) is at most the sum of the two factor traces above \(u\) by [the product bound in C1311](Yin_C_A1311_v1.md#elementary-comparisons-and-minimality).
The factors in the last expression and its inverse each have a fixed law.
But
\[
          \theta(U_n)=q^{2n} R^{-1}\sigma^{-1}(R^{-1})
                                   \cdots\sigma^{1-n}(R^{-1})
                       =q^{2n}\sigma^{1-n}(U_n^{-1}).
\]
For \(M>0\) the trace above \(M\) on the right is the trace for \(|U_n|\) strictly below \(q^{2n}/M\) by polar decomposition and inversion.
It tends to \(k\) by uniform tightness, impossible for the left side with \(M\) chosen sufficiently large.
For the opposite transitions in the statement, \(d\) divides \(2\) since it divides \(s-t-1\) and \(t-s-1\).
The two chosen sites meet all residues and swapping their coordinates gives \(\sigma\).

### The five-state construction

Let \(J\) be any torsion-free discrete group and put \(H=\prod_{v\in(\mathbb Z/2)^2}J\), the direct product of four copies indexed by the two-dimensional vector space over \(\mathbb F_2\).
Let \(\kappa,\lambda\) permute the copies by translation by the two basis vectors.
Use the shift and site maps in the statement.
The resulting group \(G\) is torsion-free by checking each coordinate.
Take a path \((v_i)_{i\in\mathbb Z}\) on \(\mathbb Z/5\) using all the directed edges \(v\to v+1,v\to v+2\), with \(\gamma_i=\kappa,\lambda\) respectively.
For example one can concatenate, in either order and with arbitrary repetitions, closed walks of five steps of one type from zero, using both types.
The graph allows a direct transition and a two-step transition to the same vertex without a reverse edge.

For arbitrary finite lists of maps \(x_a,y_b:\mathbb Z/5\to H\) and matrices \(P_a,Q_b\in M_k(\mathbb Z)\), \(k\ge1\), use
\[
       A=\sum_a P_a (x_a(v_i))_{i\in\mathbb Z},\qquad
       B=\sum_b Q_b (y_b(v_i))_{i\in\mathbb Z}.
\]
One may require the twist on every outgoing edge to move at least one coordinate of an actual label of \(B\).
For \(q\ge2\) integral the target is
\[
              T=AB=q\,\alpha(A)\beta(B),\qquad T\text{ injective}.
\]
A solution with injective product would disprove both torsion-free bounds in A0006 by [C2769 (3)](Yin_C_A2769_v1.md#two-integral-factors).

All label relations for the equation in (1) can be imposed simultaneously.
For each pair \(a,b\) form two functions on the ten edges \(v\to w\),
\[
  x_a(w)y_b(w),\qquad x_a(v)\gamma_{vw}(y_b(v)),
\]
where \(\gamma_{vw}\) is the corresponding twist.
Attach the coefficients \(P_aQ_b,-qP_aQ_b\), respectively.
The sum in each class of identical functions must vanish.
This condition is also sufficient for the equation, since evaluating on the path visits every edge and gives precisely the labels of \(\alpha^{-1}T-qA\gamma(B)\).
It retains cancellations involving any number of intermediate matrix indices.
Injectivity can be tested on a single copy of each vertex, since duplicating coordinates embeds the subgroup carrying the matrices and preserves their regular laws by decomposition into right cosets.
In the five-vertex construction take occurrences of \(0\to1,0\to2,1\to2\) for \(s,t,r\), respectively.
All labels of \(T\) depend only on the current vertex and \(\lambda\kappa^{-1}\) is an involution.
Thus (2) holds and the finite list representing every vertex rules out an injective product in (1).
The argument uses no rank integrality for \(H\) and allows arbitrary matrix sizes, coefficients and vertex labels.

## Current assessment

[Selected decision](#decision-reviewed-list-tests)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T16:51 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Coordinate projections by residues, the two noninjectivity tests (2)–(3), the kernel trace consequence and the five-state exclusion for (1). |
| argument | [Argument](#argument) | Moving selected entries, bounded hitting times, a quotient inverted by two maps, tight products on a return path and the finite example. |
| dependency | [C2769](Yin_C_A2769_v1.md#decision-reviewed-scaled-shifts) | Shift formula and kernel trace convergence, and the consequence of an actual injective integral product in (3) there. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Torsion-free divergence from a complex rank failure. |
| dependency | [C1311](Yin_C_A1311_v1.md#decision-reviewed-coset-minimality) | Product tail comparison for the powers with a shifted factor. |
| support | [C2319](Yin_C_A2319_v1.md#decision-reviewed-middle-subgroups) | Affiliated ring and inverses for injective squares. |
| support | [C2015](Yin_C_A2015_v1.md#decision-reviewed-incidence-obstructions) | Form of the original two-factor proposal. |

### Decision reviewed-list-tests

| Field | Value |
| --- | --- |
| date | 2026-12-31T16:56 |
| status | proved |
| reason | The finite residue tests and simultaneous bounded moves hold for arbitrary site maps in the indicated cases. Both incompatible inversions exclude the five-state example. The strictly fractional trace in general requires an injective full product as well as a noninjective test meeting all residues. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Coordinate projections by residues, the two noninjectivity tests (2)–(3), the kernel trace consequence and the five-state exclusion for (1). |
| argument | [Argument](#argument) | Moving selected entries, bounded hitting times, a quotient inverted by two maps, tight products on a return path and the finite example. |
| dependency | [C2769](Yin_C_A2769_v1.md#decision-reviewed-scaled-shifts) | Shift formula and kernel trace convergence, and the consequence of an actual injective integral product in (3) there. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Torsion-free divergence from a complex rank failure. |
| dependency | [C1311](Yin_C_A1311_v1.md#decision-reviewed-coset-minimality) | Product tail comparison for the powers with a shifted factor. |
| support | [C2319](Yin_C_A2319_v1.md#decision-reviewed-middle-subgroups) | Affiliated ring and inverses for injective squares. |
| support | [C2015](Yin_C_A2015_v1.md#decision-reviewed-incidence-obstructions) | Form of the original two-factor proposal. |
| review | [R2761](../audits/reviews/Yin_R_A2761_v1.md#finding) | Isolated independent review of the entire statement and argument, including the scope of the reference to C2769 (3). |
