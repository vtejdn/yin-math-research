---
author: Yin
---

# All determinant and rank tests just above the critical norm

One can require a norm bound as close to \(3/\sqrt2\) as desired from above in every unitary representation.
The tests for integral matrices can also require a connected simple bipartite graph, only positive labels, no leaves and arbitrarily long distances between the branch vertices.
Both size and logarithmic costs can be controlled before any group words are evaluated.

I obtained the reduction on 24 December 2026 UTC for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract), [A0004](../tasks/Yin_T_A0004_v2.md#contract) and [A0001](../tasks/Yin_T_A0001_v1.md#contract) along [S49](../strategies/Yin_S_A0049.md#route) and [S3](../strategies/Yin_S_A0003.md#route).
It combines the [copy equations in C482](Yin_C_A0482_v1.md#reduction-to-three-terms-in-each-row-and-column) with [odd subdivisions](Yin_C_A1763_v1.md#statement).

## Statement

Let \(\lambda=3/\sqrt2\), let \(r\ge1\) be an integer and use the singular counts, nullities and omitted-zero logarithms of [C1763](Yin_C_A1763_v1.md#statement) for the left regular representation.
Given any \(B\in M_{m,n}(\mathbb ZG)\) with \(m,n\ge1\), write it as a list of \(l\) signed group elements in prescribed entries.
Repetitions and cancellations are allowed.
Set \(s=l+2(m+n-1)\).
One can construct a matrix \(T\) over the same group with \(m+h\) rows and \(n+h\) columns, where
\[
           0\le h\le (2+5(r+1))s .
\]
It has all the following properties.

* Each entry is zero or a single group element with coefficient \(+1\).
  Each label comes from the original list or is the identity.
  The bipartite graph of nonzero entries is simple and connected, with degrees two or three, girth at least \(4r+2\) and distance at least \(2r+1\) between any distinct vertices of degree three.
  The regular cover with vertices indexed by type and group coordinate, edges acting by left translation, is connected when the original list generates the group.
* In every unitary representation \(\pi\) of \(G\),
  \[
              \|T_\pi\|\le\lambda+\tfrac32\,2^{-r}.                \tag{1}
  \]
  The matrix is equivalent by invertible changes over \(\mathbb ZG\) to \(B\oplus I_h\).
  The changes and inverses have bounds depending only on \(s,r\).
* Both nullities are preserved, \(b_T(t)\ge b_B(t)\) for every \(t>0\), and
  \[
   \begin{split}
        \mathcal P_G(T)&=\mathcal P_G(B)+\Delta,\\
        0\le\Delta&\le \frac{\nu(B)+\nu(B^*)}{2}
          \log\!\left((1+9(s+s^2)^2)(1+3(r+1))\right).             \tag{2}
   \end{split}
  \]
  This includes negative divergence and gives exact preservation at injectivity for square matrices.

The choices are formal in the labels.
For any prescribed finite generating list one can add canceling pairs for that list to the input and count them in \(l\).

### Consequences for testing

Fix any \(\epsilon>0\) and any lower bounds on girth and distance between distinct degree-three vertices.
Restrict to the above graph and label conditions on the base, and require norm less than \(\lambda+\epsilon\) in the full group \(C^*\)-algebra.

1. For a fixed group or any class of groups, individual determinant class for square integral matrices is equivalent to that assertion on the restricted tests.
   The same holds for a finite lower bound in terms of size and total absolute coefficient sum, and for uniform lower bounds for each fixed word template on any family of markings.
   On the restricted class a size bound alone bounds the coefficient sum.
   In the template criterion one can use only templates satisfying the restrictions throughout the family.
2. On each group the test that all integral matrices have integer ranks is equivalent to the test for the restricted matrices, and one may use only square matrices.
   For complex coefficients on a fixed group the corresponding test can require the same restrictions with unit scalar phases allowed on the edges.
3. For each of the two classes of all torsion-free groups and finitely presented torsion-free groups, testing **integral** square matrices with these restrictions suffices for integer ranks with all complex coefficients.
   One can further require the regular cover to be connected in these two tests.

## Argument

### Making every vertex incident to two or three edges

Add one positive and one negative identity occurrence along each edge of a spanning tree of the complete bipartite graph of the \(m+n\) types.
This produces \(s\) occurrences and all row and column lengths are at least two.
Choose a separate order in each list.

For each column with \(p\) occurrences use a chain of \(p\) variables \(y_1,\dots,y_p\), starting with the original input and imposing the \(p-1\) copy equations \(y_a-y_{a-1}=0\) for \(a\ge2\).
Use \(y_a\) once in place of its original input in the \(a\)-th occurrence.
For a row with \(q\) terms, denote the resulting signed translates in order by \(t_1,\dots,t_q\).
Introduce \(q-1\) partial sums with equations
\[
        z_1-t_1=0,\qquad z_b-z_{b-1}-t_b=0\quad(2\le b\le q-1).
\]
Use \(z_{q-1}+t_q\) as the old row output.
Call the full matrix \(A\), keeping the old column variables and row outputs first.

Copy equations have degree two, and each variable on a copy chain occurs in one or two copy equations and exactly one term.
Partial sum variables have degree two, while the partial sum equations and old outputs have degree two or three.
Thus all degrees are two or three.
There are \(2s-m-n\) added pairs of rows and columns, and at most \(5s\) entries counted with multiplicity.
Each original vertex has expanded into a connected tree of identity labels up to signs.
The edges between these trees recover the occurrences, with group elements unchanged.
Thus connectivity holds, and after ignoring scalar signs all types at any group coordinate are connected via the added spanning tree occurrences and the expansion trees.
The other edges allow multiplication by every input label and its inverse.
This proves the assertion on the cover before subdivision.

### Elimination and estimates

Write
\[
           A=\begin{pmatrix}A_0&U\\ V&K\end{pmatrix}
\]
in old and new coordinates, ordering the new ones with copies first.
The lower right block \(K\) is unit lower triangular.
It has two diagonal blocks consisting of first differences on chains and a lower off-diagonal block that is a signed partial permutation with group labels.
Indeed every new copy occurs in just one term and each new sum equation uses just one term.
Each diagonal inverse takes partial sums on chains of length at most \(s\) and has norm at most \(s\).
Consequently \(\|K^{-1}\|\le s+s^2\) by triangular inversion.
The norm of \(A\), hence of \(U,V\), is at most three by the degree bound and Cauchy–Schwarz.

Solving the equations gives \(A_0-UK^{-1}V=B\).
Both nullities are unchanged, and the graph lift adjoining \(-K^{-1}V\) gives \(b_A(t)\ge b_B(t)\) by [C482 (4)](Yin_C_A0482_v1.md#positive-singular-values-under-elimination).
The two elimination shears have off-diagonal blocks \(UK^{-1}\) and \(K^{-1}V\) with norms at most \(3(s+s^2)\).
As in [C1763](Yin_C_A1763_v1.md#elimination-and-mass), the logarithmic correction is half the sum of the two log traces of the squared graph metrics, one for each kernel.
Here the graphs use \(-K^{-1}V\) and \(-(UK^{-1})^*\), with the original vector retained.
The squared metrics lie between identity and \(1+9(s+s^2)^2\) times identity.
The unit triangular pivot has logarithm zero, so this gives the first factor of the bound in (2).

Now apply [C1763](Yin_C_A1763_v1.md#statement) to \(A\) using \(r_e\in\{r,r+1\}\) to make all labels positive.
Each path transports the same underlying group label from the old column end to the old row end.
Thus connectivity passes to the base and to every connected cover as claimed.
New vertices have degree two, and travel from any branch vertex to another requires at least one full path.
The size bound follows by counting the added pairs.
The proof of (1) in C1763 uses only unitarity, so it applies in every unitary representation.
Equations (2) and (3) there give the singular count, the second factor in the logarithmic bound and preservation of both nullities.
All operations and their inverses use only the displayed finite chains and the labels, giving uniform bounds also for their coefficient sums as functions of \(s,r\).

### Passing to the restricted tests

Choose \(r\) large enough for the fixed strict norm and graph conditions.
The full norm has the common bound in (1).
The equality with finite correction in (2) works in both directions for determinant class.
A lower bound for the restricted matrices at bounded size gives one for the original matrices by subtracting at most the right hand side of (2) for the correction, using the original sizes for the kernel bounds.
One can take a finite maximum over the possible output sizes in the bound for \(h\) and coefficient sums at most three times the output size.
This also transfers explicit bounds given an explicit admissible \(r\).
For a template the expansion uses the formal occurrence list with no group tests, giving a single restricted template and a common correction bound.
The reverse implications follow by inclusion.

For rank, original rectangular matrices can first be padded to square with zero rows or columns, changing nullity by an integer.
Auxiliary identity blocks add integer rank.
For complex matrices scale the entire matrix by a nonzero constant making all coefficients have modulus at most one.
Each resulting nonzero coefficient is a sum of two unit phases, by taking two points symmetric about its argument with half-angle cosine equal to half its modulus.
Use these terms in the chains and allow phases on the last edges in [C1763](Yin_C_A1763_v1.md#statement).
This proves the fixed-group assertion.

Finally [C779](Yin_C_A0779_v1.md#a-single-direct-power) transfers a failure of complex rank integrality over a torsion-free group to an integral failure on a finite direct power.
Both classes in the statement are closed under finite direct powers.
In the first class one may pass to the finitely generated support subgroup, by the right coset decomposition of the regular action.
In the finitely presented class use the entire direct power.
In either case add canceling pairs for generators to obtain connected covers.
The other implication is immediate since the restricted matrices are integral.

## Current assessment

[Selected decision](#decision-reviewed-full-norm-tests)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T20:17 |
| status | open |
| reason | The transfer, including the fixed-template and connected-cover assertions, awaits independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Same-group integral reduction, graph and full norm restrictions, determinant tests with bounds and rank tests for integral and complex coefficients. |
| argument | [Argument](#argument) | Copy and sum trees without leaves, two Schur eliminations, parity on long paths, quantitative bounds, phases and finite direct powers. |
| dependency | [C1763](Yin_C_A1763_v1.md#decision-reviewed-odd-subdivision) | Elimination metric argument, path subdivision, norm, singular counts and logarithms. |
| dependency | [C482](Yin_C_A0482_v1.md#decision-reviewed-fixed-template) | Inequality (4) for a Schur elimination with invertible pivot. |
| dependency | [C779](Yin_C_A0779_v1.md#decision-reviewed-corner-transfer) | Finite direct power test on torsion-free groups. |

### Decision reviewed-full-norm-tests

| Field | Value |
| --- | --- |
| date | 2026-12-24T20:20 |
| status | proved |
| reason | I accept the proof. R1724 verifies the incidence counts, lifts, coefficient bounds and the formal uniformity needed for the rank and determinant tests. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Same-group integral reduction, graph and full norm restrictions, determinant tests with bounds and rank tests for integral and complex coefficients. |
| argument | [Argument](#argument) | Copy and sum trees without leaves, two Schur eliminations, parity on long paths, quantitative bounds, phases and finite direct powers. |
| dependency | [C1763](Yin_C_A1763_v1.md#decision-reviewed-odd-subdivision) | Elimination metric argument, path subdivision, norm, singular counts and logarithms. |
| dependency | [C482](Yin_C_A0482_v1.md#decision-reviewed-fixed-template) | Inequality (4) for a Schur elimination with invertible pivot. |
| dependency | [C779](Yin_C_A0779_v1.md#decision-reviewed-corner-transfer) | Finite direct power test on torsion-free groups. |
| review | [R1724](../audits/reviews/Yin_R_A1724_v1.md#finding) | Independent check of the construction and all three testing assertions at the cited interfaces. |
