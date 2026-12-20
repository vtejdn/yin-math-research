---
author: Yin
---

# One rank formula on the original vertices and edges of a tracial graph

For a single amalgamation the two rows in [C7 v13](Yin_C_A0007_v13.md#statement) determine the kernel dimension by a projection on the common algebra.
Here all edges, including loops, can be tested at once.
Both extreme optimal families can be read from the two kernels of the original matrix.
The proof restricts the matrix before varying an edge, so a single first variation on each side suffices.

## Statement

### Incidence matrices

Use the finite connected graph and reduced tracial von Neumann algebra \(\mathcal N\) of [C839](Yin_C_A0839_v1.md#statement).
Let \(M_v\) be the vertex algebras and \(D_e\) the edge algebras, with faithful normal tracial states.
Give each geometric edge one orientation \(e:v\to w\).
Denote the two trace-preserving embeddings by \(\alpha_e:D_e\to M_v\) and \(\beta_e:D_e\to M_w\).
Write \(u_e\) for the unitary carrying the terminal copy to the initial one,
\[
                     u_e\beta_e(d)u_e^*=\alpha_e(d).
\]
It is the identity on the chosen tree.
Allow loops and multiple edges.
All ranks and dimensions use summed matrix traces, denoted \({\rm t}\).
Use affiliated columns over \(U=L^0(\mathcal N)\), identify submodules given by projections with their projections, and write \(J_v,J_e\) for the coordinate inclusions of output and input blocks respectively.

Take an input width \(b_e\) at each edge, an output height \(a_v\) at each vertex and affiliated matrices
\[
              A_e\in M_{a_v,b_e}(L^0(M_v)),\qquad
              B_e\in M_{a_w,b_e}(L^0(M_w)).
\]
Zero sizes are allowed.
Define the matrix \(T\) by
\[
            T J_e=J_v A_e U_e + J_w B_e,\qquad
                     U_e=I_{b_e}\otimes u_e.                       \tag{1}
\]
On a loop the two terms are in the same output block.

For a family of projections \(p_e\in M_{b_e}(D_e)\) set
\[
 \begin{split}
      p^\beta &= \bigoplus_e \beta_e(p_e),\\
      R_v(p) &= \bigvee_{e:v\to w}\operatorname{lp}(A_e\alpha_e(p_e))
                   \ \vee\
                 \bigvee_{e:w\to v}\operatorname{lp}(B_e\beta_e(p_e)),\\
      R(p)&=\bigoplus_v R_v(p),\qquad
            f(p)=\sum_e {\rm t}(p_e)-\sum_v {\rm t}(R_v(p)).
 \end{split}                                                       \tag{2}
\]
Here \(\operatorname{lp}\) denotes the range projection.
For a loop both contributions occur separately in the join.
Each join is computed entirely at its vertex.

### The two extreme optimizers

For an affiliated matrix \(Z\) with output size \(n\), and a von Neumann subalgebra \(D\subseteq\mathcal N\), let
\[
               [Z]_D=s\big(E_D(\operatorname{lp} Z)\big)
\]
where the trace-preserving conditional expectation is entrywise and \(s\) is support.
This is the smallest projection over \(D\) containing the range of \(Z\).
Let \(P\) and \(Q\) be the kernel projections of \(T\) and \(T^*\) respectively.

Then
\[
                     {\rm t}(P)=\max_p f(p).                       \tag{3}
\]
There are a least and a greatest maximizing family in componentwise order.
They are given by
\[
 \begin{split}
       \beta_e(p^-_e)&=[J_e^*P]_{\beta_e(D_e)},\\
       q_v&=[J_v^*Q]_{M_v},\qquad q=\bigoplus_v q_v,\\
       \alpha_e(h_e)&=[A_e^*q_v]_{\alpha_e(D_e)},\qquad
       \beta_e(h_e)=[B_e^*q_w]_{\beta_e(D_e)},\\
       p^+_e&=I-h_e .
 \end{split}                                                       \tag{4}
\]
In particular the two definitions of \(h_e\) coincide.
We have exact image equalities
\[
       \operatorname{lp}(T(p^-)^\beta)=R(p^-),\qquad
       \operatorname{lp}(T^*q)=h^\beta,\qquad
                       R(p^+)=I-q.                                 \tag{5}
\]
There is no discreteness, finiteness of index or rationality hypothesis on the projections.

## Argument

### Subspaces and the upper bound

We use [the affiliated column calculus](Yin_C_A0837_v1.md#systems-on-affiliated-columns).
Images of affiliated matrices on affiliated columns agree with the modules of their range projections by the inverse between supports.
Dimensions add under restriction to a kernel and passage to the image.
For a projection \(L\) and a projection \(d\) over \(D\), \(L\le d\) is equivalent to
\({\rm t}((I-d)L)=0\), hence to \(s(E_D(L))\le d\) by faithfulness and the [trace pairing of C839](Yin_C_A0839_v1.md#gluing-the-tracial-data).
This proves the stated smallest projection property.
In particular it commutes with unitary conjugation carrying one subalgebra to another.

For every family \(p\),
\[
                       T(p^\beta U^{\sum b_e})\subseteq R(p)U^{\sum a_v}
\]
by (1).
The dimension of the kernel of this restriction is at least \(f(p)\) and at most \({\rm t}(P)\).
Equality \(f(p)={\rm t}(P)\) is equivalent to the two conditions
\[
                    P\le p^\beta,\qquad
                  \operatorname{lp}(T p^\beta)=R(p).               \tag{6}
\]
Every such family is at least \(p^-\).
Since \(R_v(p)\) belongs to its vertex and \(Q\perp R(p)\) in (6), also \(R(p)\le I-q\).

### A variation of one edge including a tree edge

Fix \(e:v\to w\), let \(D=\alpha_e(D_e)\), and enlarge \(\mathcal N\) by the tracial amalgamated product with \(D\bar\otimes\mathbb C^2\) over \(D\), giving the two points equal weights.
Write \(s\) here for the selfadjoint symmetry with values \(1,-1\) on the two points.
It centralizes \(D\), is centered over \(D\), and
\[
                         E_{\mathcal N}(s z s)=E_D(z)
                             \qquad(z\in\mathcal N).                \tag{7}
\]
Indeed the \(D\) part gives this value, and for the centered part testing against any element of \(\mathcal N\) gives trace zero by the alternating centered word rule.
All original projections, kernels and dimensions are preserved in the extension by normal trace-preserving inclusion.

Vary \(u_e\) to \(u_e(t)=\exp(it s)u_e\), use its adjoint on reverse crossings, and leave all other edge operators fixed.
Write \(T(t)\) for (1) with this change.
The edge intertwining persists, including when the original operator was the tree identity.
The trace of **every closed path** with bounded vertex coefficients is unchanged.
For a reduced path of positive length expand each inserted exponential as \((\cos t)I\pm i(\sin t)s\).
The term with no \(s\) has zero trace by [C839](Yin_C_A0839_v1.md#a-loop-and-a-graph).
Between successive occurrences of \(s\) in the linear word lies an original path from \(v\) to \(v\).
If of positive length it is reduced and has expectation zero onto \(M_v\), hence onto \(D\).
If of length zero it lies between a reverse crossing and the following forward crossing, and the intervening vertex coefficient is centered over \(D\) by reducedness.
Thus each internal block is centered over \(D\).
The two outside blocks belong to \(\mathcal N\).
Center them and absorb any expectation parts at the ends to obtain trace zero by amalgamated freeness, also for one occurrence of \(s\).
For a general path decompose at an immediate reversal into its centered and edge parts.
The latter shortens the path by two crossings using the same intertwining at every \(t\), and the usual successive reduction gives the trace assertion.

For **each fixed** family \(p\) as in (2) and each fixed block diagonal vertex projection \(d=\bigoplus d_v\), we have
\[
                 \operatorname{rk}(d T(t) p^\beta)
                         =\operatorname{rk}(d T p^\beta).            \tag{8}
\]
For bounded coefficients the diagonal entries of the powers of
\(d T(t)p^\beta T(t)^*d\) are sums of closed paths.
In fact the equal-end products in a column give vertex matrices, and the cross products give a single crossing or its reverse with vertex coefficients, also on a loop.
Thus all these traces are fixed.
The norms are bounded uniformly in \(t\) by the sum of the coefficient norms, so the Gram spectral measure and the rank are fixed.
For affiliated coefficients, first incorporate \(d_v,d_w\) into the coefficients on the left.
At each vertex concatenate the resulting coefficient matrices into \(Y\) and multiply the corresponding output block by \((I+YY^*)^{-1}\).
This is an affiliated unit making every product bounded, by polar decomposition as in [C976](Yin_C_A0976_v1.md#argument).
It does not change any of the ranks, which proves (8).

### Saturation of the restricted image

For the forward assertion let \(p=p^-\) and \(Q'\) be the kernel projection of \((T p^\beta)^*\).
Since \(P\le p^\beta\), the rank identity (8) and [the first variation of C976](Yin_C_A0976_v1.md#a-first-variation) give
\[
                       Q'J_v A_e S U_e J_e^*P=0,\qquad
                         S=I_{b_e}\otimes s .                       \tag{9}
\]
Indeed the kernel of the restricted matrix on the full domain contains \(P\), the right cutoff acts as the identity there, and the derivative is the indicated one times \(i\).
The variation is differentiable in measure by norm differentiation of the exponential and [continuity of the affiliated operations](../audits/literature/FK86/Yin_U001.md#measure-topology-interface).

For any affiliated matrices \(L,Z\) over \(\mathcal N\) with compatible sizes,
\[
                         L S Z=0\quad\Longrightarrow\quad
                                  L[Z]_D=0 .                         \tag{10}
\]
Multiply by the inverse between supports of \(L\) on the left and of \(Z\) on the right, obtaining \(l S k=0\) for \(l\) the right support of \(L\) and \(k=\operatorname{lp}Z\).
Multiplication by its adjoint and (7) give \(l E_D(k)l=0\).
Positivity then gives \(l s(E_D(k))=0\), with \(s(\cdot)\) denoting support, proving (10).

Apply (10) to (9).
Since \(U_e\) carries the terminal edge copy to \(D\), we get
\[
                           Q'J_v A_e\alpha_e(p_e)=0 .
\]
On the other hand \(Q'Tp^\beta=0\).
Using its column \(e\) and the displayed equality yields \(Q'J_w B_e\beta_e(p_e)=0\).
This separates both contributions even if \(v=w\).
Varying each edge in turn proves \(R(p)\le I-Q'\), giving equality by the general image inclusion.
This proves (3), the first assertion of (5), and minimality by (6).

### The adjoint and the greatest optimizer

The equation \(T^*Q=0\) gives
\[
                  U_e^* A_e^* J_v^* Q=- B_e^* J_w^* Q .            \tag{11}
\]
The smallest projection over \(D\) containing \(A_e^*J_v^*Q\) is the same as for \(A_e^*q_v\).
Indeed for a projection \(c\) over \(D\), the kernel of \((I-c)A_e^*\) is a vertex projection.
It contains \(J_v^*Q\) exactly when it contains \(q_v\).
The same reasoning applies at \(w\).
Conjugating the supports in (11) by \(U_e\) proves equality of the two prescriptions for \(h_e\), and we have \(\operatorname{lp}(T^*q)\le h^\beta\).

Write \(P'\) for the kernel projection of \(qT\).
Vary the adjoint \(T(t)^*q\) using (8) with input cutoff the identity in the original matrix.
Its kernel contains \(Q\) and \(qQ=Q\).
Thus the first variation gives
\[
                       P' J_e U_e^* S A_e^* J_v^* Q=0 .
\]
By (10) and the preceding identification, \(P' J_e U_e^*\alpha_e(h_e)=0\).
This holds for every edge.
Hence \(h^\beta\le I-P'=\operatorname{lp}(T^*q)\), giving the second equality in (5).

The restriction of \(T^*\) to the range of \(q\) has kernel \(Q\), so
\({\rm t}(Q)={\rm t}(q)-{\rm t}(h^\beta)\).
The definition of \(h_e\) gives \(R(p^+)\le I-q\).
Set \(a=\sum a_v\) and \(b=\sum b_e\).
Then
\[
   f(p^+)\ \ge\ b-{\rm t}(h^\beta)-a+{\rm t}(q)
                      = b-a+{\rm t}(Q)={\rm t}(P).
\]
The upper bound proves equality throughout and \(R(p^+)=I-q\).
For any optimum, (6) gave \(R(p)\le I-q\).
At its two endpoints this means
\(\alpha_e(p_e) A_e^* q_v=0\) and \(\beta_e(p_e) B_e^* q_w=0\).
By (4) it follows that \(p_e\le I-h_e\).
This proves maximality and completes the argument.

## Current assessment

[Selected decision](#decision-reviewed-incidence)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T16:08 |
| status | open |
| reason | Seek a simultaneous vertex and edge formula by varying a restricted system and its adjoint, without reorganizing the graph one cut at a time. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Affiliated incidence matrices on finite connected tracial graphs, exact kernel formula, both extreme optimizers and saturation of the restricted images. |
| argument | [Argument](#argument) | Trace preservation on closed paths, bounded reduction, first variations of both restrictions, conditional ranges and the two extremality arguments. |
| dependency | [C839](Yin_C_A0839_v1.md#decision-reviewed-reduced-graph-law) | Construction of the tracial graph and the auxiliary amalgamation, conditional expectations, and reduced closed path rule including the vertex expectation. |
| dependency | [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Inverses on supports, images on affiliated columns and dimension addition. |
| dependency | [C976](Yin_C_A0976_v1.md#a-first-variation) | The first variation at constant rank, and the common weight for affiliated matrices in its argument. |
| dependency | [FK86](../audits/literature/FK86/Yin_U001.md#measure-topology-interface) | Continuity of the operations for measure derivatives. |
| support | [C7 v13](Yin_C_A0007_v13.md#statement) | Earlier one-edge calculation by the two rows of an amalgam. |

### Decision reviewed-incidence

| Field | Value |
| --- | --- |
| date | 2026-12-20T16:12 |
| status | proved |
| reason | A variation on one edge preserves exactly the needed closed-path traces. After restriction to the smallest supports of the two kernels it separates the incidences on both sides, proving both saturations and the extremality assertions without any projection descent hypothesis. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Affiliated incidence matrices on finite connected tracial graphs, exact kernel formula, both extreme optimizers and saturation of the restricted images. |
| argument | [Argument](#argument) | Trace preservation on closed paths, bounded reduction, first variations of both restrictions, conditional ranges and the two extremality arguments. |
| dependency | [C839](Yin_C_A0839_v1.md#decision-reviewed-reduced-graph-law) | Construction of the tracial graph and the auxiliary amalgamation, conditional expectations, and reduced closed path rule including the vertex expectation. |
| dependency | [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Inverses on supports, images on affiliated columns and dimension addition. |
| dependency | [C976](Yin_C_A0976_v1.md#a-first-variation) | The first variation at constant rank, and the common weight for affiliated matrices in its argument. |
| dependency | [FK86](../audits/literature/FK86/Yin_U001.md#measure-topology-interface) | Continuity of the operations for measure derivatives. |
| support | [C7 v13](Yin_C_A0007_v13.md#statement) | Earlier one-edge calculation by the two rows of an amalgam. |
| review | [R939](../audits/reviews/Yin_R_A0939_v1.md#finding) | The full graph formula with tree edges, multiple edges and loops, both image equalities, unbounded coefficients and both extreme projection families. |
