---
author: Yin
---

# One output of a rectangular coset section bounds the small singular values of a scalar

A delegated researcher for Yin proposed replacing each column of a cubic matrix by four signed copies, adding one extra output per original column in total.
In a realization by three translations this would pass small singular values to a scalar with three terms.
I found an obstruction from a single output.
It rules out every coloring for the matrices constructed in [C1484](Yin_C_A1484_v1.md#prescribing-the-logarithms), even with certain errors in operator norm.
For an arbitrary boundedly invertible input the exact realization already implies determinant class of the scalar, with no rank conjecture.

I obtained the estimates on 26 December 2026 UTC for Yin's torsion-free [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions).
Unlike the [comparison of C1416](Yin_C_A1416_v1.md#the-realizations), the test only uses the action on the space of signed copies.
The proposal and the count of paths below are due to the delegated researcher.

## Statement

### Two copies of each output

Let \(H\le G\) be discrete groups with \(G\) torsion-free.
Use left convolution, regular tracial states and the sum of the diagonal traces in matrix sizes.
Let \(B:\ell^2(H)^n\to\ell^2(H)^m\) be bounded over the group von Neumann algebra of \(H\).
For \(1\le j\le m\), choose \(y_j^+,y_j^-\in G\) with all \(2m\) left cosets of \(H\) distinct.
Write
\[
  D\xi=\sum_j(y_j^+-y_j^-)\xi_j,\qquad
  D^*D=2 I,\qquad D:\ell^2(H)^m\to\ell^2(G).
\]
Here and below vectors on \(H\) are included by zero extension.
Let \(J:\ell^2(H)^n\to\ell^2(G)\) commute with right \(H\)-translations, with \(J^*J=h^2 I\), \(h>0\).
Suppose \(X\) is any bounded scalar over the group von Neumann algebra of \(G\) with
\[
                    \|XJ-DB\|\le\epsilon .
\]
Use the output coordinate vector \(e_j\) supported at the identity of \(H\), and count zero in both spectral functions
\[
   p(t)=\tau_G\mathbf1_{[0,t]}(|X|),\qquad
   b(u)=\mathrm t_H\mathbf1_{[0,u]}(|B|).
\]

For each \(j\), each \(w\in\ell^2(H)^n\) and \(t\ge0\),
\[
 \boxed{\quad \frac{2}{\sqrt3}p(t)^{3/2}
       \le (h t+\epsilon)\|w\|+\sqrt 2\|e_j-Bw\| .\quad}              \tag{1}
\]
In particular for \(a>0\), every output coordinate must satisfy
\[
  \sqrt2\|\mathbf1_{[0,a]}(|B^*|)e_j\|
         \ \ge\ \frac{2}{\sqrt3}p(t)^{3/2}-(ht+\epsilon)/a .          \tag{2}
\]
If \(\epsilon=0\) and even one \(e_j\) has a preimage \(w\), then \(X\) is injective and
\[
   \mathcal P_G(X)\ \ge\
         -\log^+\!\left(\tfrac{\sqrt3}{2}h\|w\|\right)-\tfrac32 .
                                                                        \tag{3}
\]
Thus a single such exact realization already rules out an individual counterexample using this scalar.

Suppose further that \(J\) takes values on a union of \(M\) left cosets of \(H\).
Then for \(t>0,\ u\ge0\),
\[
               M p(t)\ge
       \left(1-\frac{(\sqrt2 u+\epsilon)^2}{h^2 t^2}\right)b(u).
                                                                        \tag{4}
\]
The right side only yields information when positive.
In particular a large \(b(u)\) at small \(u\) must pass tests (1) and (2) at **every** output, irrespective of how many extra equations vanish under \(J\).

### Consequence for the cubic matrices

Use the construction of C1484 for the indicator of the first unit interval.
Write \(H\) here for its coefficient group called \(\Gamma\) there, \(B\) for its \(N\)-square cubic matrix, \(L\) for its depth and \(d\) for its trace unit called \(D\) there.
For all sufficiently large \(L\) there is **no** realization above with \(h=2,\ M=4N,\ \epsilon\le e^{-\sqrt L}\).
This holds for every torsion-free overgroup of \(H\) and every \(X\), with no restriction on the support of \(X\).

In particular, the following attempt to use \(X=s_1+s_2+s_3\) fails for every coloring.
Replace each column by four columns linked along a path with signs \(+,-,+,-\).
For each consecutive pair add a row with an identity edge to each member.
Each of the four columns is to have degree three.
The positive columns have three remaining incidences between them, as do the negative ones.
Assign each triple bijectively to the original three column edges, using a positive and a negative copy of each original row with the labels unchanged.
Properly color the resulting bipartite graph with three colors.
Such a coloring exists by filling the \(3N\) rows of degree two with \(N\) new columns of degree three and taking three perfect matchings.
Indeed, in a regular balanced bipartite graph of positive degree each set of columns has at least as many neighbors by counting its edges, so [Hall's theorem](../audits/reviews/Yin_R_A0107_v1.md#whole-argument-finding) applies successively, after which the new columns are discarded.

For each column and each row require a representative, \(x_v\) or \(y_w\), with left cosets distinct within each side.
Seek three elements \(s_i\) such that on every edge of color \(i\) with label \(a_e\),
\[
                         s_i x_v=y_w a_e .                            \tag{5}
\]
The individual column translations then give the signed map \(J\), namely the sum over the four translates with the indicated signs for every original input.
The added rows give zero, and the other rows give the two translates of the original output with opposite signs.
Thus (5) implies \(XJ=DB\) with precisely the excluded parameters.

## Argument

### Testing one difference of group elements

Let \(q=\mathbf1_{[0,t]}(|X^*|)\).
It has trace \(p=p(t)\) by polar decomposition and equality of the kernel traces for a square operator.
As a vector \(D e_j\) is the group-ring element \(Y=y_j^+-y_j^-\) applied at the identity.
Hence
\[
             \|q D e_j\|^2=\tau_G(q YY^*),\qquad
                   YY^*=2-v-v^{-1},\qquad v=y_j^+(y_j^-)^{-1}.
\]
The element \(v\ne e\) has infinite order.
Its distribution is Haar on the unit circle since all nonzero powers have trace zero and trigonometric polynomials are dense.
Thus the increasing quantile of \(YY^*\) is \(4\sin^2(\pi s/2)\) for \(0<s<1\).
Integrating the bottom part of this law gives
\[
        \tau_G(q YY^*)\ge \int_0^p 4\sin^2(\pi s/2)\,ds
                           \ge 4p^3/3 .
\]
For the first inequality compare \(q\) to the lower spectral projection of trace \(p\).
Subtract the threshold times the identity from \(YY^*\), which leaves the difference of the two trace pairings unchanged.
On the positive part \(q\) pairs nonnegatively, and on the negative part its contribution is no lower than that of the lower projection since \(q\le I\).
The second inequality uses concavity of sine on the quadrant.

Since \(\|qX\|\le t\), writing \(D e_j=XJw+(DB-XJ)w+D(e_j-Bw)\) proves (1).
Taking the inverse from the polar decomposition of \(B\) on the output space above \(a\), zero elsewhere, gives a choice of \(w\) of norm at most \(1/a\) with the residual in (2).
For the exact preimage in (3), (1) gives \(p(t)\le\min(1,(K t)^{2/3})\) with \(K=\sqrt3 h\|w\|/2\), in particular \(p(0)=0\).
Integrating this bound at \(t=e^{-s}\) for \(s\ge0\) bounds the negative logarithmic integral in absolute value by \(\log^+ K+3/2\), proving (3).

### The small space in the input cosets

Let \(E\) project onto the \(M\) input cosets and \(R\le E\) onto the image under \(J/h\) of the spectral space of \(|B|\) through \(u\).
Under the identification of those cosets with \(M\) copies of \(\ell^2(H)\), all these maps respect the right action of \(H\).
Thus the summed trace of \(R\) is \(b(u)\), by equality of the two support traces of the isometry restricted to that space.
On its image the norm of \(X\) is at most \((\sqrt2 u+\epsilon)/h\).
For \(S=\mathbf1_{[0,t]}(|X|)\), spectral calculus gives
\[
  R S R\ \ge\left(1-\frac{(\sqrt2 u+\epsilon)^2}{h^2t^2}\right)R .
\]
The trace of \(E S E\) dominates the trace of \(R S R\) by the trace property on the \(M\) cosets.
Each diagonal at a coset representative is \(p(t)\) by right translation in \(G\), giving (4).

For instance in the proposed exact construction, if \(B\) is boundedly invertible and \(b(e^{-L/2})\ge d/2\), (3) and (4) at \(t=2 e^{-L/2}\) would imply
\[
             \mathcal P_G(X)\le \log 3-
                         \frac{3d}{32N}(L/2-\log 2)\qquad(L>2\log 2)
\]
for the trinomial of (5), using \(\|X\|\le3\).
Thus separate realizations with \(Ld/N\to\infty\) would suffice to disprove uniformity, whereas a single triple cannot realize such a sequence, already by (3).
Even requiring simultaneous exact realizations of all finite initial segments with one triple per segment would be impossible, since the first member gives the same bound in (3) in every overgroup.

### A preimage on one of the inserted blocks

The [quantile estimate of C1484](Yin_C_A1484_v1.md#prescribing-the-logarithms) gives \(b(e^{-L/2})\ge d/2\) eventually.
Indeed the missing portion of the first unit of rescaled mass at depth \(1/2\) is bounded by twice the error in integral.
Also \(L\le d\le N=L^{O(1)}\).
I claim that one output coordinate of \(B\) has a preimage of norm at most
\[
                        2(1+\sqrt3\,3^{l_g}),                      \tag{6}
\]
where \(l_g=O(L^{\eta/4})\), \(\eta=10^{-10}\), is the size used in [the last replacement of C1484](Yin_C_A1484_v1.md#effect-on-the-whole-list).

Before this last replacement use any one of the [blocks completing degrees in C1483](Yin_C_A1483_v1.md#completing-degrees-without-changing-the-equations).
Such blocks are inserted already on the paths replacing every signed occurrence.
For its matrix \(D_0\) the vector \((0,0,-2/3,2/3,1/3)^{\mathsf T}\) has norm one and maps to the first coordinate vector.
Put it at the identity in this block and use zero on all other columns.
The only external row attached to the block reads its first column, whose input is zero.
Thus for the entire cubic multigraph this vector \(w_0\) gives a single unit output at an old row \(j\).

Write the final matrix in old and new coordinates as
\[
                  B=\begin{pmatrix}0&F\\ T&U\end{pmatrix}.
\]
Here \(U\) is the direct sum of the matrices \(D_g\) of [C1484](Yin_C_A1484_v1.md#short-explicit-edge-replacements), with \(\|U^{-1}\|\le3^{l_g}\).
The operator \(T\) uses three copies of every old input in distinct links, hence has norm \(\sqrt3\).
By the [edge replacement in C1483](Yin_C_A1483_v1.md#an-edge-replacement-of-prescribed-girth), the Schur complement \(-FU^{-1}T\) equals \(-1/2\) times the cubic multigraph matrix.
This follows edge by edge from \((D_g^{-1})_{ji}=1/2\) in the attachment coordinates of each link.
Consequently
\[
                        w=(-2w_0,\ 2U^{-1}T w_0)
\]
gives the same unit output at \(j\), with (6).

Take \(u=e^{-L/2}\), \(t=2e^{-\sqrt L}\) and \(\epsilon\le e^{-\sqrt L}\).
For large \(L\), (4) with \(h=2\) forces \(p(t)\ge 3d/(32N)\), bounded below by an inverse polynomial.
Indeed \(\sqrt2 u+\epsilon\le2e^{-\sqrt L}\).
But (1) and (6) give \(p(t)^{3/2}\le\exp(-\sqrt L+O(1+l_g))\).
This is a contradiction.

### A separate restriction on the colored paths

For use in other attempts to impose (5), let there be \(a\) column vertices of degree three and \(m'\) row vertices of degrees two or three.
Form a graph on ordered pairs of distinct columns and ordered pairs of distinct rows, joining an input pair to an output pair for each common color taking the inputs there in order.
Proper coloring gives distinct outputs.
Retain parallel edges from different colors.
The graph has \(a(a-1)+m'(m'-1)\) vertices and \(3a(a-1)\) edges, so its cycle rank is at least
\[
                       2a(a-1)-m'(m'-1).
\]
For \(a=4N,\ m'=5N\) this equals \(7N^2-3N\).
More generally, suppose contracting the degree-two rows to edges gives a forest on the columns with \(c\) components.
There are \(a-c\) such rows.
Counting incidences gives \(m'=(4a-c)/3\), hence the lower bound is at least \(2a^2/9-2a/3\), positive for \(a>3\).
Repeating a cyclically reduced cycle gives arbitrarily long reduced paths with distinct starts but identical colors.

For a path \(P\) write \(a(P)\) for the left product of its labels, inverting each on reverse traversal, and \(s(P)\) for the analogous product of its color elements.
If a pair path has projections \(P,P'\) closed at \(v,v'\), then
\[
          x_v a(P)x_v^{-1}=s(P)=s(P')=x_{v'}a(P')x_{v'}^{-1}
\]
by telescoping (5), with the corresponding row representatives if starting there.
Thus the two label maps on loops have the same kernel and images conjugate by \(x_{v'}^{-1}x_v\notin H\).
Even on an open pair path, if one projection closes with trivial label, the other must do so too, since its color product is the identity and the cosets are distinct.
The cycle count alone supplies no violation of these conditions.
For the matrices of C1484, the preimage (6) gives the obstruction without choosing the colors or testing paths.
The argument leaves open other matrices in which every output is costly, and neither torsion-free lower bound is decided.

## Current assessment

[Selected decision](#decision-reviewed-one-output)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-26T11:38 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Estimates (1)–(4) for a section with errors, individual determinant class for an exact preimage and impossibility for the signed realization of the indicated C1484 matrices. |
| argument | [Argument](#argument) | The Haar binomial and projection bounds, the trace transfer, the inserted block and its lift through the last replacement, the depth contradiction and the separate colored path test. |
| dependency | [C1484](Yin_C_A1484_v1.md#decision-reviewed-logarithmic-girth) | The specified family for the step profile, polynomial size, quantile bound, reflection link size and inverse norm, and use of the C1483 construction. |
| dependency | [C1483](Yin_C_A1483_v1.md#decision-reviewed-cubic-covers) | The degree completion block, its two exterior attachments and the Schur complement after all edges are replaced. |
| support | [Hall](../audits/reviews/Yin_R_A0107_v1.md#whole-argument-finding) | Hall's theorem for finite bipartite matchings in the existence of a proper coloring only. The estimates and exclusion hold independently of this observation. |

### Decision reviewed-one-output

| Field | Value |
| --- | --- |
| date | 2026-12-26T11:42 |
| status | proved |
| reason | I accept the proof. A Haar difference at a single output bounds the spectral mass of the scalar including any kernel. The indicated old row retains a sufficiently small preimage after every last substitution. This excludes the signed construction for that family independently of any rank conjecture. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Estimates (1)–(4) for a section with errors, individual determinant class for an exact preimage and impossibility for the signed realization of the indicated C1484 matrices. |
| argument | [Argument](#argument) | The Haar binomial and projection bounds, the trace transfer, the inserted block and its lift through the last replacement, the depth contradiction and the separate colored path test. |
| dependency | [C1484](Yin_C_A1484_v1.md#decision-reviewed-logarithmic-girth) | The specified family for the step profile, polynomial size, quantile bound, reflection link size and inverse norm, and use of the C1483 construction. |
| dependency | [C1483](Yin_C_A1483_v1.md#decision-reviewed-cubic-covers) | The degree completion block, its two exterior attachments and the Schur complement after all edges are replaced. |
| support | [Hall](../audits/reviews/Yin_R_A0107_v1.md#whole-argument-finding) | Hall's theorem for finite bipartite matchings in the existence of a proper coloring only. The estimates and exclusion hold independently of this observation. |
| review | [R1914](../audits/reviews/Yin_R_A1914_v1.md#finding) | Independent review of (1)–(6), the existence and role of the coloring, all spectral and error bounds and the path conditions. |
