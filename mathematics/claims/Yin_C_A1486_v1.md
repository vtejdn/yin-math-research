---
author: Yin
---
# Seven diagonal entries of a zero spectral projection recover any element of the regular closure

A failure of rationality in the regular closure can be detected on one vertex of a cubic graph over the original group.
One can require the measured positive operator to be close in relative norm to a small positive scalar.
In fact seven such measurements on a common graph recover any prescribed affiliated element of the regular closure by a quotient of linear combinations.

I obtained the formula on 23 December 2026 UTC for Yin's [A0003](../tasks/Yin_T_A0003_v3.md#contract) along [S3](../strategies/Yin_S_A0003.md#route).
It uses [C137's relation matrix](Yin_C_A0137_v1.md#testing-a-whole-space-or-a-single-vector) and the [eliminations in C1483](Yin_C_A1483_v1.md#argument).
The formula is independent of the inner product that the auxiliary coordinates induce on the space of solutions.

## Statement

Let \(G\) be any finitely generated group with a fixed finite generating list.
Put \(A=\mathbb CG\), \(M=\mathcal N(G)\) and \(U=L^0(M)\).
Write \(D\) and \(R\) for the division closure and the \(*\)-regular closure of \(A\) in \(U\).
Fix \(0<\epsilon<1/2\) and an integer \(m\ge1\).

Take a finite simple connected cubic bipartite graph with \(N\) vertices on each side.
Each edge from a column to a row has a group label \(g\) from the generating list, its inverses or the identity, and a phase \(\zeta\) with \(|\zeta|=1\) and \(|\zeta-1|<\epsilon\).
Use the group labels for a connected regular \(G\)-cover as in [C1483](Yin_C_A1483_v1.md#graphs-and-traces).
Use \(\zeta g\) in the biadjacency \(B\), so the selfadjoint adjacency has blocks \(B,B^*\) off the diagonal.
At a column vertex \(v\) measure
\[
           q(v)=e_v^*1_{\{0\}}(\mathcal A)e_v
                         =e_v^*p_{\ker B}e_v\in M.                 \tag{1}
\]
This retains the operator on one vertex fiber, before taking its scalar trace.

For every \(u\in R\) one can choose such a graph with seven distinct column vertices giving values \(q_*,q_{c,\pm}\), \(c=0,1,i\), so that
\[
 \begin{split}
   H&=(q_{0,+}+q_{0,-})/2-q_*,\\
   \Delta_c&=q_{c,+}-q_{c,-}-q_{0,+}+q_{0,-},\\
   H&\in U^\times,\qquad
   u=\tfrac14(\Delta_1-i\Delta_i) H^{-1}.                           \tag{2}
 \end{split}
\]
Here \(H\) is positive and its inverse may be unbounded.
Conversely every such quotient with invertible denominator in \(U\) belongs to \(R\).

All seven measurements can simultaneously satisfy
\[
              \|q-r I\|<\epsilon r\quad\text{for one }0<r<\epsilon .
                                                                    \tag{3}
\]
One may require girth at least \(2m+2\), with girth tending to infinity at least proportionally to \(\log N\) along a sequence for the same \(u,\epsilon,m\).
There can be at most \(N^{1/2}\) edges with nontrivial group label or phase.
All edges within distance \(m\) of the seven vertices have identity labels and phase one.

Consequently [complete deletion in A0003](../tasks/Yin_T_A0003_v3.md#contract) for \(G\) is equivalent to \(q(v)\in D\) for every **single** measurement satisfying the graph and neighborhood conditions and (3) for some \(r\).
This equivalence holds for each fixed \(\epsilon,m\).
It does not settle whether all these positive operators belong to \(D\) on torsion-free groups.

## Argument

### A distinguished coordinate in the space of solutions

Use [C131](Yin_C_A0131_v1.md#statement) and [C137](Yin_C_A0137_v1.md#single-vector-vanishing-and-equation-1) for \(u^*\in R\).
They give a finite row \(v=(1,v_2,\ldots,v_n)\) over \(U\), a constant column \(\gamma\) with \(v\gamma=u^*\), and a matrix \(K=[e_1,K_0]\) over \(A\) such that
\[
                vK_0=0,\qquad yK=0\ \Longrightarrow\ y\gamma=0
                       \quad (y\in U^{1\times n}).
\]
In C137 the entries of \(K\) involve just the marking and the identity.
Use the homogeneous equations
\[
             K_0^*x=0,\qquad t=e_1^*x,\qquad z=\gamma^*x .
\]
Every affiliated solution satisfies \(z=ut\), since \(x-v^*t\) is killed by \(K^*\).
There is an affiliated solution with \(t=1\), namely \(x=v^*\).
These assertions also cover scalar \(u\), using \(v=(1)\) with no relations and \(\gamma=\overline u\).

Introduce a free coordinate \(a\), a real parameter \(0\le d\le d_0\) with \(d_0>0\), two auxiliary coordinates \(t'=dt,\ z'=dz\), and six new coordinates
\[
                         y_{c,\pm}=a\pm t'+c z',
                         \qquad c=0,1,i .                           \tag{4}
\]
We will retain the seven coordinates \(a,y_{c,\pm}\) as actual column vertices.
Use \(x_1\) itself for \(t\), and use a separate variable for \(z\).
We may append arbitrarily many copies of \(a\) with defining equations.
The resulting rectangular system can be made square by adding zero rows or unrestricted extra columns, according to which dimension is smaller.
New free columns count as separate free inputs.

### Realizing the coordinates in the original group

Write each coefficient as a sum of signed phase multiples of generators, their inverses or the identity, with phases within \(\epsilon\) of one.
For any scalar this follows by splitting its real and imaginary parts into sufficiently small summands and using
\[
       2-e^{i\theta}-e^{-i\theta}=2(1-\cos\theta),\qquad
            e^{i\theta}-e^{-i\theta}=2i\sin\theta .
\]
Retain plain signed units as such.
For the variable coefficient \(d\) use the first formula with a continuous choice of \(\theta\) from zero, choosing \(d_0\) small.
Thus the formal terms, including any canceling ones at \(d=0\), are fixed for the full interval.
Only the two equations defining \(t',z'\) need varying phases.

Apply the construction of [C1483](Yin_C_A1483_v1.md#sparse-signed-equations-and-positive-paths) with three specifications.

* Retain the canceling pairs for connectivity and for the generators, putting the generator pairs in the first column \(x_1\).
  Before other row splits, replace each of these added pairs by its own variable with a defining equation equating it to the pair, even when the row degree is already small.
  Each such variable is zero on solutions.
* Use a whole phase times a label as the unsigned term in a signed path.
  In degree completion use identity labels everywhere, including in the places occupied by the extra free letters in C1483.
  We need no estimate on the norm at the ends of the spectrum.
* In the last substitution use the links of [C1484](Yin_C_A1484_v1.md#short-explicit-edge-replacements) for an arbitrarily large integer \(g\), placing the old phase and label together on the attachment at the old row.

Here is the effect on the solutions and geometry.
Every row split defines one new variable as a sum of two terms.
Every column split duplicates an old coordinate with a signed identity relation, as is seen by taking the adjoint of the row split.
The odd paths use their unit triangular pivots and carry phases exactly as group labels.
In degree completion the new columns are determined by the old column at the identity attachment, since the first port entry of the inverse is zero.
In the last substitution each new block of columns is determined by the one old column at its identity attachment.
The remaining equations are all multiplied by \(-1/2\), with no effect on solutions.
All old coordinates remain available, and every solution lifts uniquely by bounded matrices over \(A\).
These operations work on affiliated columns as well by the same pivot identities.

The extra splits replace each added identity pair by paths through its defining row using identity group labels.
The spanning identity connections and the generator occurrences therefore survive, so the cover is connected.
The graph before the last substitution has a fixed number \(n_0\) of vertices on each side independent of \(g,d\).
After substitution \(N=n_0(1+3l_g)\) and at most \(3n_0\) edges have a nontrivial group label or phase.
Since \(l_g\to\infty\) with \(l_g\le e^{ag}\) for an absolute constant \(a\), the size and girth assertions follow for sufficiently large \(g\).
Every path from an old column to an old row must traverse at least one link, giving distance at least \(g+1\).
Thus the specified neighborhoods are trivial in both labels and phases once \(g>2m+2\).

### Keeping the seven measurements close to a scalar

For fixed \(g\), let \(F_d\) be the matrix lifting the original input coordinates \(x,a\) and any extra free columns, imposing the defining equations and all auxiliary steps.
Only the constraint \(K_0^*x=0\) remains on the inputs.
They are retained as coordinates, so \(F_d^*F_d\ge I\).
The entries are norm continuous in \(d\) since all lifts use finite sums and products with the explicit constant pivots.
With \(p\) the projection onto the fixed input solution space, the full orthogonal projection is
\[
           P_d=p_{\ker B}
              =F_d p(pF_d^*F_dp+1-p)^{-1}pF_d^* .
\]
This follows by checking its action on the range of \(F_dp\) and its orthogonal complement.
In particular \(P_d\) is norm continuous even when the original equations have no spectral gap.

At \(d=0\), \(t',z'\) vanish.
In each column coordinate of a solution the dependence on \(a\) is then either zero or a scalar multiple of \(a\) alone.
To verify this, separate the original equations into those defining the copies and the six \(y\)'s, and all others.
At zero the first set involves only scalar multiples of \(a\) and zero coordinates, and the second set has no \(a\).
The added canceling pairs were split first.
Their defining rows have terms from a single coordinate and a zero variable, and in the former rows the replacements are zero.
The group-generator pairs use \(x_1\) only.
Subsequent row splits combine terms within one of these rows, and column splits only copy a value.
Path columns use a single term, and the final two kinds of block lifts act on a single old coordinate with scalar matrices.
This proves the separation, throughout including the original seven coordinates.

The free \(a\) column of \(F_0\) thus has scalar entries on separate output coordinates from the other inputs.
Its squared norm as a column is \(r^{-1}I\) for some \(r>0\), and each of the seven observed entries equals \(a\) at zero.
It follows that each measurement equals \(rI\) there.
Appending more than \(1/\epsilon\) copies of \(a\) before the graph construction guarantees \(r<\epsilon\) for every \(g\).
For each chosen \(g\) take \(d>0\) sufficiently small by continuity to get (3).

### The quotient

Fix this \(d\) and use the rows \(L,X,Y\) of \(P_d\) corresponding to \(a,t',z'\), respectively.
Since each column of \(P_d\) solves the equations, \(Y=uX\) over \(U\).
The row \(X\) has an affiliated right inverse.
In fact the solution with \(x=v^*\) lifts to an affiliated column \(w\) with \(t'=d\).
It satisfies \(P_d w=w\) by the displayed projection formula and the kernel support identity over \(U\).
Hence \(Xw=d\).
The left support of \(X\) is one, so \(XX^*\) is positive and invertible in \(U\).

For a projection its diagonal entries are the squared row norms in the sense of row times row adjoint.
By (4),
\[
 q_*=LL^*,\qquad q_{c,\pm}=(L\pm X+cY)(L\pm X+cY)^* .
\]
Therefore \(H=XX^*\) and
\[
           \Delta_c=2(\overline c\,XY^*+c\,YX^*),\qquad
           \Delta_1-i\Delta_i=4YX^*=4uH .
\]
This proves (2) without assuming a bounded inverse for \(H\).

Conversely each \(q(v)\) belongs to \(R\) by matrix regularity, since \(p_{\ker B}=I-B^{[-1]}B\) for the inverse between supports as in [C137](Yin_C_A0137_v1.md#single-vector-vanishing-and-equation-1).
The relative inverse of an affiliated unit is its ordinary inverse, so the quotients lie in \(R\).
If all the specified single measurements belong to \(D\), (2) puts every \(u\in R\) in \(D\) by scalar division closure.
If \(R=D\) the measurement condition is automatic.
By [C131](Yin_C_A0131_v1.md#which-rationality-is-detected) this is exactly the claimed equivalence.

## Current assessment

[Selected decision](#decision-reviewed-seven-diagonals)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T21:46 |
| status | open |
| reason | The original-group construction, separation, affiliated right inverse and seven-entry formula await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact representation of every regular-closure element by one quotient from seven diagonal zero spectral measurements on one phased cubic graph over the original group, with local restrictions and a single-vertex criterion for complete deletion. |
| argument | [Argument](#argument) | Use the relation matrix to impose the affiliated coordinate identity, add one free coordinate and six linear observations, retain them in a cubic realization, separate the free coordinate at parameter zero and polarize at positive parameter. |
| dependency | [C131](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Equivalence of the regular closure with the unrestricted commutator criterion and of complete deletion with equality of closures. |
| dependency | [C137](Yin_C_A0137_v1.md#decision-two-vanishing-tests) | Single-vector relation matrix, support identities and matrix regularity at the indicated scope. |
| dependency | [C1483](Yin_C_A1483_v1.md#decision-reviewed-cubic-covers) | Splitting operations, unit paths, two pivot blocks, spanning identity connections and the placement of labels. |
| dependency | [C1484](Yin_C_A1484_v1.md#decision-reviewed-logarithmic-girth) | Edge replacements of exponential size with the indicated girth and inverse entries. |

### Decision reviewed-seven-diagonals

| Field | Value |
| --- | --- |
| date | 2026-12-23T21:49 |
| status | proved |
| reason | I accept the proof. Separate zero outputs for the canceling pairs preserve the scalar summand, and the distinguished affiliated solution gives a right inverse even when the measured denominator has no bounded inverse. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact representation of every regular-closure element by one quotient from seven diagonal zero spectral measurements on one phased cubic graph over the original group, with local restrictions and a single-vertex criterion for complete deletion. |
| argument | [Argument](#argument) | Use the relation matrix to impose the affiliated coordinate identity, add one free coordinate and six linear observations, retain them in a cubic realization, separate the free coordinate at parameter zero and polarize at positive parameter. |
| dependency | [C131](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Equivalence of the regular closure with the unrestricted commutator criterion and of complete deletion with equality of closures. |
| dependency | [C137](Yin_C_A0137_v1.md#decision-two-vanishing-tests) | Single-vector relation matrix, support identities and matrix regularity at the indicated scope. |
| dependency | [C1483](Yin_C_A1483_v1.md#decision-reviewed-cubic-covers) | Splitting operations, unit paths, two pivot blocks, spanning identity connections and the placement of labels. |
| dependency | [C1484](Yin_C_A1484_v1.md#decision-reviewed-logarithmic-girth) | Edge replacements of exponential size with the indicated girth and inverse entries. |
| review | [R1443](../audits/reviews/Yin_R_A1443_v1.md#finding) | Independent inspection of the original-group realization, all seven measurements, the quotient, the converse and the single-vertex criterion. |
