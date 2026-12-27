---
author: Yin
---

# Uniqueness on the given generators and descent to free factors

The [uniqueness criterion of C2054](Yin_C_A2054_v1.md#statement) allows one extra word when deleting the identity disconnects the Cayley graph.
The exact obstruction to using the given generators is descent of the division closure to certain free factors determined by the marking.
For an input affiliated to any one of these factors, the original test detects precisely rationality in that factor.
For example, mark \(J*\langle t\rangle\) by a marking of \(J\) with connected punctured graph and a single free cyclic generator \(t\).
The original test characterizes rationality in this free product exactly when every integer-rank matrix over \(\mathbb CJ\) has rational kernel projection over \(J\).

A delegated researcher obtained the following argument for Yin on 27 December 2026 UTC for [A0003 v3](../tasks/Yin_T_A0003_v3.md#contract) along [S13](../strategies/Yin_S_A0013.md#next-discriminating-step-and-decision-conditions).
The starting observation suggested by the coordinating agent is that the [trace calculation of C2054](Yin_C_A2054_v1.md#joining-the-components) separates all branches at a cut vertex.
For the converse, a free product rank identity supplies rational projections under the descent hypothesis.
A construction inside a connected subgraph then realizes the required boundary with uniqueness on the actual generator positions.
The argument leaves the universal descent question open.

## Statement

Let \(G\) be a finitely generated torsion-free discrete group with a finite marking \(\mathcal A\).
For \(B\le G\) use the left regular representation, group von Neumann algebra \(M_B\) with group trace, affiliated algebra \(U_B=L^0(M_B)\), and division and star-regular closures \(D_B,R_B\) of \(\mathbb CB\) in \(U_B\).
Use rank from the range projection with the group trace summed on matrix diagonals.
Write \(U=U_G\), \(M=M_G\), \(\tau=\tau_G\), \(H=\ell^2(G)=L^2(M,\tau)\), and let \(\rho_s\) denote right multiplication by \(s\) on \(H\).
Let \(\mathcal E_{\mathcal A}\) consist of those \(u\in U\) admitting \(s_0,a,b,t_0\in M\) with \(s_0,t_0\) units in \(U\), \(u=s_0^{-1}a=bt_0^{-1}\), and finite-rank operators \(T_s\in\mathcal B(H)\) on the given positions satisfying
\[
  \sum_{s\in\mathcal A}[\rho_s,T_s]=s_0P_e b-aP_e t_0,\qquad
  P_e=\pi_{\mathbb C\delta_e},
\]
such that for bounded operators on \(H\)
\[
 \sum_s[\rho_s,S_s]=0,\qquad
 \operatorname{Ran}S_s^*\subseteq\operatorname{Ran}T_s^*
 \quad(s\in\mathcal A)
 \quad\Longrightarrow\quad S_s=0\quad(s\in\mathcal A).             \tag{1}
\]
Identity positions can be deleted, since (1) forces their operators to vanish.
Other positions remain separate, including repetitions.

Use the undirected Cayley graph \(\mathcal X\) with edges from \(v\) to \(sv\).
Write \([s]\) for the component of a nonidentity letter \(s\) in \(\mathcal X\setminus\{e\}\).
Make a finite graph \(Q\) with these components as vertices and one oriented edge
\[
                     s:\ [s]\longrightarrow [s^{-1}]
\]
for each remaining position, allowing loops and multiple edges.
The reverse orientation has label \(s^{-1}\).
In each connected component \(C\) of \(Q\), choose a spanning tree and root \(o\).
For a vertex \(\alpha\in C\), let \(h_\alpha\) be the product along the tree path from \(o\) to \(\alpha\), with successive letters multiplied on the left.
In particular \(h_o=e\).
For \(s:\alpha\to\beta\) in \(C\), put
\[
          k_s=h_\beta^{-1}s h_\alpha,\qquad K_C=\langle k_s:s\in C\rangle .
\]
Here \(s\in C\) refers to an edge.
Tree edges have \(k_s=e\).

There is a free product decomposition
\[
           G=\Bigl(\mathop{*}_{C}K_C\Bigr)*F(h_\alpha:\alpha
                    \text{ is not a root}),                        \tag{2}
\]
where the displayed \(h_\alpha\) freely generate the last factor.
The following equalities and equivalence hold.
\[
 \boxed{\begin{aligned}
   \mathcal E_{\mathcal A}\cap U_{K_C}&=D_{K_C}
                                      &&\text{for every }C,\\
   \mathcal E_{\mathcal A}=D_G
      &\quad\Longleftrightarrow\quad
      D_G\cap U_{K_C}=D_{K_C} &&\text{for every }C .
 \end{aligned}}                                                     \tag{3}
\]
The condition on the right of the equivalence is simultaneous over all \(C\).
For each nontrivial proper factor \(K=K_C\) the required descent has the following concrete form.
Every matrix over \(\mathbb CK\) whose negative rank modulo \(\mathbb Z\) occurs as the rank modulo \(\mathbb Z\) of a matrix over \(\mathbb CG\) must have kernel projection over \(D_K\).
This follows from [C1985, part 3 of the intersection theorem](Yin_C_A1985_v1.md#the-intersection) and [its formula (4)](Yin_C_A1985_v1.md#matrices-on-the-whole-group), as detailed below.
If the test on these matrices fails, any entry of the offending projection outside \(D_K\) belongs to \(D_G\setminus\mathcal E_{\mathcal A}\).
In particular, the given marking suffices if each \(D_{K_C}\) is regular, by [C158 v2 (2)](Yin_C_A0158_v2.md#statement).
For the trivial group the test accepts all scalars and the condition is empty.
In (3) one may equally use a common positive contractive denominator or the rank-two test without fraction witnesses in [C2054 (2)](Yin_C_A2054_v1.md#statement), accepting scalars directly in the latter test.

There is also a criterion independent of the marking for the **universal** assertion.
Let \(\mathcal S_*\subseteq\mathbb R/\mathbb Z\) be the set of residues of ranks of finite complex group-ring matrices over all finitely generated torsion-free groups.
Then \(\mathcal E_{\mathcal A}=D_G\) for every such group and marking if and only if for every finitely generated torsion-free \(J\) and every finite matrix \(L\) over \(\mathbb CJ\),
\[
   -\operatorname{rk}L+\mathbb Z\in\mathcal S_*
        \quad\Longrightarrow\quad
            \pi_{\ker L}\text{ has entries in }D_J .                \tag{4}
\]
The negative residue may be supplied by a different group.
Complete deletion of (1) throughout the class is equivalent to (4) together with \(\mathcal S_*\) being a subgroup.
In particular, an integer-rank matrix with nonrational kernel projection would already obstruct the given-marking test after adjoining one free cyclic generator.

## Argument

### The graph and the factors

To prove (2), take an abstract free product of copies of the indicated \(K_C\) and free symbols \(x_\alpha\) for the nonroots, putting \(x_o=e\) for each root.
Substitute \(x_\beta k_s x_\alpha^{-1}\) for \(s:\alpha\to\beta\).
For a simple closed walk in \(\mathcal X\), consecutive letters \(s,t\) satisfy \([s^{-1}]=[t]\), including the last and first letters.
Indeed the two neighbors at the intermediate vertex are joined by the rest of the walk avoiding that vertex, and right translation moves it to the identity.
This includes a walk of length two with the same neighbor on both sides.
Thus the letters form a closed walk in one \(C\).
The \(x_\alpha\) cancel at its junctions and the product of the \(k_s\) in that factor is the identity by their definition in \(G\).
The substitution respects all relations, since a closed walk with a repeated interior vertex splits by removing a shorter closed subwalk.
It inverts the natural map to \(G\), as tree paths give the \(x_\alpha\) and the words \(h_\beta^{-1}s h_\alpha\) give the specified factor generators.

For fixed \(C\), write \(K=K_C\) and form the graph \(\mathcal Y\) on \((\alpha,h)\in C\times K\) with edges
\[
                  (\alpha,h)\longrightarrow(\beta,k_s h)
                        \qquad(s:\alpha\to\beta).
\]
By (2) the map \((\alpha,h)\mapsto h_\alpha h\) embeds it in \(\mathcal X\).
It is connected since the tree changes the vertex of \(C\) at fixed \(h\) and the loops based at \(o\) generate \(K\).
Deleting any vertex of \(\mathcal Y\) leaves its neighbors connected.
In fact the two incident directions to any distinct neighbors of that vertex lie in the same component of the punctured \(\mathcal X\) translated to this vertex.
A simple path joining the neighbors there gives a simple cycle after inserting the vertex.
The consecutive-letter calculation puts the whole cycle in \(\mathcal Y\) once its first edge is in \(\mathcal Y\).
In particular these paths can be taken inside balls of some fixed radius about the deleted vertex, since right translation by \(K\) has only finitely many vertex orbits and the degrees are finite.

### The boundary in each branch

In algebraic tensor products over \(\mathbb C\), put
\[
         \Psi_s(z\otimes r)=zs\otimes r-z\otimes sr,\qquad
                   \delta u=u\otimes1-1\otimes u.
\]
Use [the boundary coordinates of C2054](Yin_C_A2054_v1.md#boundary-coordinates).
Membership in \(\mathcal E_{\mathcal A}\) asks for \(\delta u=\sum_s\Psi_s(t_s)\) with \(t_s\in U\otimes U\) such that the sum of the maps \(\Psi_s\) on the direct sum of the spaces \(U\otimes V_s\) is injective.
Here \(V_s\) is the smallest right factor space for \(t_s\), spanned by the right factors of a minimal tensor decomposition.
Indeed \(\Theta(z\otimes r)\xi=z\tau(r\xi)\) for \(z,r\in H\), the sign for the Task is \(-\delta u\) after outer division, and common clearing by a positive contractive unit preserves the homogeneous test.
It suffices for a construction to have injectivity with any larger prescribed right factor spaces.
The normalization and the implication \(\mathcal E_{\mathcal A}\subseteq D_G\) in that calculation use no connectivity assumption.

For \(s:\alpha\to\beta\), assign the two terms of \(\Psi_s\) to \(\alpha,\beta\), respectively.
A zero boundary forces the sum at **each** vertex of \(Q\) to vanish.
To see this, first clear the outside factors to put all \(z,r\) in \(M\).
For a fixed vertex \(\eta\) use the diagonal projection \(\pi\) onto the inverses of the group elements of that branch.
Only right edges incident to the identity cross this cut, so
\[
  [\pi,\rho_s]\xi
    =\mathbf1_{\beta=\eta}\delta_s\,\xi(e)
       -\mathbf1_{\alpha=\eta}\delta_e\,\xi(s^{-1}).
\]
For \(a,b\in G\), test the zero commutator sum against \(\lambda_a\pi\lambda_b\) by the usual trace on \(\mathcal B(H)\).
Cyclicity and commutation of left and right translations give the contribution
\[
 \operatorname{Tr}\bigl(\lambda_a[\pi,\rho_s]\lambda_b\Theta(z\otimes r)\bigr)
   =\mathbf1_{\beta=\eta}\tau(bz)\tau(sr a)
       -\mathbf1_{\alpha=\eta}\tau(bzs)\tau(r a).
\]
These pairings separate finite tensors by the group basis in both variables.
This proves the assertion after cancelling the clearing units.

At vertex \(\alpha\) apply the invertible change \(l\otimes r\mapsto l h_\alpha\otimes h_\alpha^{-1}r\) to its sum and denote the result by \(b_\alpha\).
In these coordinates the contribution of the edge becomes
\[
 \begin{array}{ll}
      z' k_s\otimes r' &\text{at }\alpha,\\
          -z'\otimes k_s r' &\text{at }\beta,
 \end{array}
 \qquad z'=z h_\beta,\qquad r'=h_\alpha^{-1}r.                     \tag{5}
\]
Both terms count at a loop.
The \(b_\alpha\) depend only on the total boundary.
Conversely matching all of them matches that boundary by undoing the changes and summing.
For a path of composable letters, expanding its product by
\(\Psi_{ab}(z\otimes r)=\Psi_a(z\otimes br)+\Psi_b(za\otimes r)\)
cancels the intermediate terms at their vertices.
A reversed edge uses \(\Psi_{s^{-1}}(z\otimes r)=-\Psi_s(zs^{-1}\otimes s^{-1}r)\).
In particular a loop from \(o\) representing \(k_s\) contributes exactly \(\Psi_{k_s}\) at \(o\).

### Necessity on an individual factor

Take a nonscalar \(u\in\mathcal E_{\mathcal A}\cap U_K\).
Then \(u\in D_G\cap U_K\subseteq R_K\) by [C158 v2 (2)](Yin_C_A0158_v2.md#statement), with the case \(K=G\) immediate.
By [C131 v1](Yin_C_A0131_v1.md#balancing-and-ordinary-finite-rank), \(\delta u\) is a sum of boundaries on the \(k_s\) of \(C\).
Expanding their loops gives \(b_o=\delta u\) and zero at every other vertex.
Hence the tuple witnessing (1) has the same vertex sums.

Take minimal decompositions on the edges of \(C\) and use (5).
At each vertex choose a complex basis of the span of its right endpoints \(r'\) from outgoing edges and \(k_s r'\) from incoming edges.
The root basis can start with \(1,u\) since these belong to the right span of \(\delta u\).
Concatenate the basis columns into \(v\), keeping distinct vertices separate and taking the root first.
For a term with \(r'=A_i v,\ k_s r'=B_i v\), take the numerical rows supported at the source and target respectively.
Form \(J\) with rows \(k_s A_i-B_i\).
Then \(Jv=0\), and the row \(z'\) of first factors satisfies
\[
                      z'J=(u,-1,0,\ldots,0).
\]
A row \(y\) over \(U\) with \(yJ=0\) gives a zero variation at all vertices, hence a zero boundary on undoing (5), using zero on other components.
Condition (1) and independence of the right factors within each position give \(y=0\).
Removing the first column of \(J\) leaves a matrix \(J'\) with the same left kernel since \(v_1=1\) and \(Jv=0\).
Thus \(J'(J')^*\) is invertible over \(U_K\), since a nonzero kernel projection over \(K\) would yield a nonzero row in the left kernel over \(U\).
By [Gram elimination in C131 v2](Yin_C_A0131_v2.md#linear-pencils-for-scalar-rational-operations), \(J'\) has a right inverse over \(D_K\).
It recovers \(z'\) from \(z'J'\), and the omitted column then gives \(u\in D_K\).
Scalars need no argument.

### Realizing prescribed sums in one component

Here is the construction needed for the converse.
In the coordinates (5), suppose the prescribed sums on \(C\) have the form
\[
 b_\alpha=\sum_{j=1}^m l_{\alpha j}\otimes v_j,\qquad
 v=(v_j)_{j=1}^m,\qquad l=\sum_{\alpha\in C}l_\alpha ,
\]
where \(l_\alpha=(l_{\alpha j})_{j=1}^m\) is a row, \(v\) is a column with entries independent over \(\mathbb C\), all factors are in \(U\), and some matrix \(W\in M_m(D_K)\) satisfies
\[
                           Wv=v,\qquad l W=0 .                     \tag{6}
\]
We will realize these sums by tensors on the edges of \(C\).
With the right factor spaces so obtained, the map to the list of vertex sums will be injective.
Zero data need only zero tensors.

If \(K\) is trivial, \(W\) is numerical and (6) gives \(\sum_\alpha b_\alpha=0\) by moving its entries across the tensor sign.
Tree edges, which have \(k_s=e\), realize any such data uniquely as tensors, by removing leaves successively.
If one \(k_s=k\) generates a nontrivial \(K\), the total sum is in the image of \(\Psi_k\).
Indeed, it is
\[
             \sum_{i,j}
                 \bigl(l_i\otimes W_{ij}v_j-l_iW_{ij}\otimes v_j\bigr),
\]
and the balancing identities for sums, products and inverses extend from \(k\) to \(D_K\).
For example, the inverse step is \(\Psi_{x^{-1}}(z\otimes r)=-\Psi_x(zx^{-1}\otimes x^{-1}r)\) for any affiliated unit \(x\), using the same formula for \(\Psi_x\).
Moreover \(\Psi_k\) is injective on all finite tensors over \(\mathbb C\) with factors in \(U\).
A nonzero element in the kernel would give, after clearing, a nonzero finite-rank operator commuting with \(\rho_k\), whose range would give an eigenvector in \(H\), impossible on infinite orbits.
Use this one edge to obtain the total and the tree for the residual sums.
Summing a homogeneous variation first kills its tensor at that edge, and then the tree kills the others.

In the remaining case choose an inclusion-minimal generating subset \(S\) of the \(k_s\).
It has at least two elements, each attached to a chosen edge.
Use inverses by reversing edges.
We adapt [the two translations in C2054](Yin_C_A2054_v1.md#two-successive-translations) to the graph \(\mathcal Y\), keeping independent lists at its different vertex types.

First arrange a matrix \(A\) over \(D_K\) and a column \(p\) of inputs in \(U\) with
\[
                   v=A p,\qquad l A=0,\qquad
              (v,p)\text{ jointly independent over }\mathbb C .    \tag{7}
\]
Fix a nonidentity \(h\in K\).
Choose a column \(d\) of \(m\) group elements such that the entries of \(d,hd\) are all distinct and avoid the support of a basis of \(\operatorname{span}_{\mathbb C}\{v_j\}\cap\mathbb CG\).
Only finitely many choices are forbidden at each step.
Then the entries of \(v,d,hd\) are jointly independent.
Take
\[
                p=\binom{v-hd}{d},\qquad A=[W,\ W(hI_m)] .
\]
This gives (7).

Use an invertible linear realization over \(K\) of the form
\[
     Lx=\beta p,\qquad L=\operatorname{diag}(a_i)-B,\qquad
             v=A_0p+\gamma x,\qquad a_i\in S^{\pm1}\quad(1\le i\le n),
                                                                     \tag{8}
\]
where \(A=A_0+\gamma L^{-1}\beta\) and the displayed coefficient matrices except \(L,A\) are numerical.
Indeed take block sums of [C131 v2 pencils](Yin_C_A0131_v2.md#linear-pencils-for-scalar-rational-operations) for the entries of \(A\).
Apply [the row selection of C2054](Yin_C_A2054_v1.md#one-marked-letter-in-each-row) to the common square pencil.
Replacing each generator times an unknown by a new unknown and eliminating the numerical rows leaves rows \(g_i C_i-D_i\) with right sides \((g_i F_i+E_i)p\) for numerical rows \(C_i,D_i,F_i,E_i\).
The selection of one independent row per pair \(C_i,D_i\) uses only invertibility of the coefficient matrix.
After reversing the letters for the selected \(D_i\) and changing the unknowns by the selected numerical matrix, absorb the letter terms on the right by translating the new unknowns by numerical linear forms in \(p\).
This gives (8) for every input column.
The numerical matrix \(\gamma\) has full row rank, since a nonzero row \(y\) with \(y\gamma=0\) would give \(yv=yA_0p\) contrary to (7).
Choose independent columns \(j_c\) for \(1\le c\le m\) and make them the coordinate columns of \(\gamma\) by an invertible numerical change of output basis.
This changes \(v,A,A_0,\gamma\) by the same left multiplier and every \(l_\alpha\) by the inverse right multiplier, preserving the data and (7).

### Polynomial corrections on the graph

Choose \(t\in\mathbb CG\) such that multiplication on the right by \(t\) is injective on \(\mathbb CG\) and
\[
          \mathbb CG t\cap
          \operatorname{span}_{\mathbb C}\{v_c,p_j,x_i,a_i x_i\}
                      =\{0\}.                                     \tag{9}
\]
In fact the intersection of the displayed span with \(\mathbb CG\) is supported on some finite set \(F\).
Take \(t=1-h^N\) with \(N\ge1\) so large that each coset \(g\langle h^N\rangle\) meets \(F\) in at most one element.
Such \(N\) exists since \(h\) has infinite order.
Coefficients of \(q t\), for \(q\in\mathbb CG\), sum to zero on every such coset.
Also a finitely supported element fixed by right multiplication by \(h^N\) vanishes.
This proves both assertions.

For a column \(f\) with entries in \(\mathbb CK t\), to be chosen, set
\[
 \begin{aligned}
    X_i&=x_i+f_i,& Y_i&=a_i X_i,\\
    q_i&=Y_i-(BX)_i-(\beta p)_i=(Lf)_i
                 &&(1\le i\le n),\\
    q_{\bar c}&=(A_0p)_c+(\gamma X)_c-v_c=(\gamma f)_c
                 &&(1\le c\le m).
 \end{aligned}
\]
The barred indices distinguish the outputs from the \(n\) state coordinates.
Choose \(a_{\bar c}\in S\) distinct from \(a_{j_c}^{\pm1}\).
For every index \(i\), barred or unbarred, choose \(b_i'\in S\) distinct from \(a_i^{\pm1}\) and put
\[
                         P_i=a_i q_i,\qquad R_i=b_i'P_i .            \tag{10}
\]
We will find a finite tree \(\mathcal T\) in \(\mathcal Y\) containing \((o,e)\) such that each \(R_i\) is a numerical combination of the \(g t\) at vertices \((\alpha,g)\) of \(\mathcal T\) of the target type \(\alpha\) of the edge for \(b_i'\).
At each vertex type \(\alpha\) we require linear independence over \(\mathbb C\) of the list
\[
       p,\ v,\ X,\ Y,\ (P_i)_i,\quad
                       g t\quad((\alpha,g)\in\mathcal T).          \tag{11}
\]
Here \(Y=(Y_i)_{i=1}^n\).
Independence is only required within a type.

For the \(j\)-th state use the multipliers
\[
        E_j=\{e,a_j,a_j^2\}\ \cup\
                     \{a_{\bar c}:j=j_c\}.
\]
These are distinct by torsion-freeness and minimality of \(S\).
No multiplier of \(f_j\) in the \(R_i\) is in \(E_j\).
Indeed the possible multipliers are \(b_j'a_j^2\) and the \(b_i'a_i\) for all indices.
A product \(b_i'a_i\) cannot be a power of one member of \(S\), since that would express one of the two different underlying generators in terms of the others.
Also \(b_j'a_j^2\) cannot be a power of \(a_j\).
For \(j=j_c\), equality \(b_j'a_j^2=a_{\bar c}\) would imply \(a_j^2=e\) if \(b_j'=a_{\bar c}\), and would make \(a_{\bar c}\) redundant otherwise.

For each triple \(j,d_0,\alpha\) with \(d_0\in E_j\) and \(\alpha\in C\), choose a separate \(w_{j,d_0,\alpha}\in K\) and set
\[
           f_j=\sum_{d_0,\alpha} w_{j,d_0,\alpha}t.
\]
Delete from \(\mathcal Y\) the vertices \((\alpha,d_0 w_{j,d_0,\alpha})\).
Choose the \(w\)'s so the deleted vertices avoid \((o,e)\) and have pairwise distances greater than twice the uniform detour radius above plus two.
Also require disjoint right translates by different \(w\)'s of the finite set of all group multipliers in the formulas for \(f,X,Y,P_i,R_i\) and in the \(E_j\).
Each earlier choice excludes only finitely many possibilities in the infinite group \(K\).
The remaining graph is connected, since every passage through a deleted vertex in a finite path can be replaced by the path between its neighbors avoiding it in the indicated ball.
The vertices required by the \(R_i\), read in the independent family \(g t\), avoid all deletions by the multiplier check.
Connect those finitely many vertices and \((o,e)\) in the remaining graph and take a spanning tree of the finite connected union.

To prove (11), take a numerical relation at one type \(\alpha\).
By (9) its part in \(\mathbb CG t\) vanishes separately.
For the coefficient of \(d_0 w_{j,d_0,\alpha}t\), the tree contributes nothing, and all other contributions come exactly from the multiplier \(d_0\) of \(f_j\).
At \(d_0=a_j^2\) this eliminates the coefficient of each \(P_j\) with \(j\) unbarred, since no letter in \(S^{\pm1}\) equals \(a_j^2\).
At \(j=j_c,\ d_0=a_{\bar c}\) it eliminates the coefficient of \(P_{\bar c}\) by the coordinate columns of \(\gamma\).
At \(d_0=a_j\) and then \(d_0=e\) it eliminates the coefficients of \(Y_j\) and \(X_j\), respectively.
The remaining relation vanishes by (9), (7) and independence of the \(g t\).

### Solving for the first factors

Use one column coordinate for each entry of (11) at each type.
For every common entry \(p_j,v_c,X_i,Y_i,P_i\), equate its copies along the spanning tree of \(C\) using \(k_s=e\).
Use the edges of \(\mathcal T\) directed away from \((o,e)\) for the \(g t\) coordinates.
On the edge types chosen for the letters in (8) and (10) impose
\[
       a_i X_i=Y_i\quad(1\le i\le n),\qquad
       a_i q_i=P_i,\quad b_i' P_i=R_i
                        \quad(i\text{ barred or unbarred}).          \tag{12}
\]
Here each \(q_i\) uses the linear form in the common entries at the source, and each \(R_i\) uses only tree entries at the target.
Every equation is a row of the form \(k_s C_i-D_i\) with numerical rows on the respective source and target coordinates.
Reversing an edge with current multiplier \(k\) interchanges its endpoints and multiplies its row on the left by \(-k^{-1}\).
Thus take all rows in the original orientations and call the resulting matrix \(J\).

Retain as free inputs the root copies of \(p\) and the coordinate \(t\) at \((o,e)\).
The matrix \(J'\) omitting their columns is square.
Indeed the two trees determine all copies from one of each common entry and all tree entries from \(t\).
There remain \(3n+2m\) coordinates besides \(p,t\), and (12) gives exactly \(3n+2m\) equations.
For any inputs \(\widetilde p,\widetilde t\) the trees give \(g\widetilde t\) and equal copies of the common entries.
The last two equations of (12) determine the \(P_i,q_i\) by inversion of the letters.
Writing \(\widetilde f_j=\sum_{d_0,\alpha}w_{j,d_0,\alpha}\widetilde t\), these \(q_i\) are precisely the entries of \(L\widetilde f,\gamma\widetilde f\) by (10).
The identities of tree coefficients used here hold in \(\mathbb CK\) by injectivity of multiplication by \(t\) in (9).
Consequently (8) gives the unique remaining values
\[
        \widetilde X=L^{-1}\beta\widetilde p+\widetilde f,\qquad
        \widetilde Y_i=a_i\widetilde X_i,\qquad
        \widetilde v=A\widetilde p .
\]
In particular \(J'\) is injective and hence invertible over \(U\) by finiteness of the trace.

Let \(b\) be the row placing \(l_\alpha\) on the \(v\) coordinates at \(\alpha\) and zero elsewhere.
It annihilates every solution of the homogeneous system \(J\) since \(l A=0\).
Solve \(z'J'=b'\) on the remaining columns.
The difference \(z'J-b\) is supported on the free input columns and annihilates all solutions for arbitrary inputs, so it vanishes.
For each oriented row \(k_s C_i-D_i\), use \(z'_i\) as first factor and the source linear form \(C_i\) evaluated on the lists (11) as second factor.
Its target endpoint in (5) is precisely the evaluation of \(D_i\).
Thus \(z'J=b\) gives the desired representation of all the \(b_\alpha\).
Any variation of the first factors giving zero at each vertex gives \(yJ=0\) by the independence in (11), so \(y=0\).
Grouping the tensors on each original edge only restricts the allowed right spaces to subspaces of the spans already tested.
This finishes the construction under (6).

### Producing the projections

Suppose \(u\in D_G\) is nonscalar.
Use as generators for a linear realization only the nonidentity \(k_s\) and the \(h_\alpha\) for nonroots in (2).
This is a choice inside the proof.
All final operators will be on the original positions.

We first obtain a column \(v=(1,u,v_3,\ldots,v_m)^{\mathsf T}\) with \(\mathbb C\)-linearly independent entries in \(D_G\) and a matrix \(P\) of rows \(g_i C_i-D_i\), for the chosen generators \(g_i\) and numerical rows \(C_i,D_i\), such that
\[
                        \ker_U P=vU.                              \tag{13}
\]
Indeed take [an invertible affine realization](Yin_C_A0131_v2.md#statement) \(L_0x=\beta c,\ y=\gamma x\) for output \(u c\) and one input coordinate \(c\in U\).
Adjoin variables for generator multiples of the \(x_j\), leaving only numerical rows and the equations for these multiples.
At \(c=1\) express the whole solution column in a complex basis \(v\) of its entries starting with \(1,u\).
Use the same numerical substitution for formal variables.
It is injective on columns since its numerical matrix has full column rank.
All numerical rows vanish identically after substitution by independence of \(v\).
The remaining rows give \(P\), and every solution in the old variables is the fixed column times \(c\) on the right, proving (13).

Take a row \(z\) with \(zP=(u,-1,0,\ldots,0)\), possible since this right side annihilates the kernel, for instance by multiplying the row by the relative inverse of \(P\).
Then \(\delta u=\sum_i\Psi_{g_i}(z_i\otimes C_i v)\).
Expand the \(k_s\) along their based loops and the \(h_\alpha\) along their tree paths.
The resulting \(b_\alpha\) all use right factors in the span of \(v\).
In fact the \(k_s\) terms at the root have right factors \(C_i v,D_i v\), and a tree path for \(g_i=h_\alpha\) contributes \(z_i h_\alpha\otimes C_i v\) at its root and its negative at \(\alpha\) by (5).
Thus for fixed \(C\), the row \(l\) of the sum of the \(b_\alpha\) in this basis is \(z_C P_C\), with \(P_C,z_C\) restricted to rows for \(k_s\) in \(C\).

Assume now \(D_G\cap U_K=D_K\) for this \(K=K_C\).
We claim \(W=\pi_{\ker P_C}\) is over \(D_K\), so that (6) holds since \(P_C v=0\) and \(l=z_C P_C\).
For \(K\) trivial this is immediate.
If \(G=K\), all the generating letters in (13) belong to this factor and \(W=v(v^*v)^{-1}v^*\) is rational by \(v_1=1\).
Otherwise write \(G=K*B\) by (2), and \(P_B\) for the other rows, including the tree path generators.
The common kernel projection \(\pi\) of the two matrices has summed trace one by (13), since the first coordinate identifies \(vU\) with \(U\).
The support of its entrywise scalar trace is \(I_m\).
Indeed a numerical row \(q\) in the left kernel of that trace matrix has \(\tau(q\pi q^*)=0\), hence \(q\pi=0\) by faithfulness.
Then \(qv=0\) by (13), forcing \(q=0\) by independence.
The [two-row identity in C158 v2 (7)](Yin_C_A0158_v2.md#one-cut-between-free-subalgebras) therefore gives
\[
                      \operatorname{rk}P_C+\operatorname{rk}P_B=m-1 .
\]
Indeed the two group von Neumann algebras are free over the scalars, the rows are bounded, and the restricted kernels there are the full individual kernels since the scalar support is \(I_m\).
Empty row sets can be replaced by zero rows.
The negative rank residue of \(P_C\) is supplied by \(P_B\).
By [C1985 (4)](Yin_C_A1985_v1.md#matrices-on-the-whole-group), \(W\) has entries in \(D_G\).
It is a projection over \(M_K\) by the subgroup inclusion, so the assumed descent proves the claim.

Under descent for every \(C\), apply the construction to each component, undo (5), and combine the tuples.
The boundary is \(\delta u\).
A zero homogeneous variation vanishes at each vertex by the trace calculation, and the components have disjoint edge sets, so all its tensors vanish.
This gives \(u\in\mathcal E_{\mathcal A}\).
For \(u\in D_K\) the same proof works without any descent assumption by taking (13) just over \(K\) with its \(k_s\), using \(W=v(v^*v)^{-1}v^*\) on that component and zero data elsewhere.
Scalars use the zero tuple.
Together with necessity on the individual factors and \(\mathcal E_{\mathcal A}\subseteq D_G\), this proves (3).

### Rank residues and all markings

For the fixed marking take a nontrivial proper factor \(K\) in (2) and write \(G=K*B\).
If descent holds, [C1985 (4)](Yin_C_A1985_v1.md#matrices-on-the-whole-group) puts the kernel projection of any matrix over \(\mathbb CK\) with the indicated negative residue in \(D_G\), hence in \(D_K\).
Conversely, for \(u\in D_G\cap U_K\), [C1985, part 3 of the intersection theorem](Yin_C_A1985_v1.md#the-intersection) gives \(u=e_0L^\dagger d_0\) with group-ring coefficients over \(K\) and the negative rank residue of \(L\) supplied by \(B\).
This residue also occurs over \(G\) by subgroup inclusion.
Rationality of \(\pi_{\ker L}\) over \(K\) gives rationality of \(L^\dagger=(L^*L+\pi_{\ker L})^{-1}L^*\) there by [rational Gram inversion](Yin_C_A1985_v1.md#linear-operations-and-rank-arithmetic).
This proves the stated test for descent.

Every pair of nontrivial finitely generated torsion-free groups \(J,B\) occurs as the two factors in (2) for some marking of \(J*B\).
This free product is torsion-free, since a nonidentity cyclically reduced word either lies in one factor or has powers of strictly increasing reduced length.
Use a marking of each with connected punctured graph, for example by including all nonidentity words of length at most two in a finite symmetric generating set.
Indeed the original neighbors then connect pairwise after removing the identity, and every remaining vertex is connected to an original neighbor by a shortest original path.
Use the union on the free product.
In a path avoiding the identity, left multiplication cannot change the factor of the rightmost syllable of a reduced word.
Each word connects to that syllable by successively cancelling its earlier syllables, using letters in the respective factors.
Thus there are two branches, each giving a single vertex of \(Q\) with all the corresponding letters as loops.
This realizes \(J\) and \(B\) as required.
Consequently (3) identifies the universal assertion with \(D_{J*B}\cap U_J=D_J\) for all these pairs.

For \(B=\langle t\rangle\cong\mathbb Z\), one may instead mark \(B\) by \(t\) alone.
The two signs of the rightmost nonzero power of \(t\) in words ending in this factor then give separate branches, since changing sign by single steps would pass through the identity.
The component of \(Q\) for these two vertices is a single tree edge, with trivial \(K_C\).
The only required descent is to \(J\), which is precisely the integer-rank kernel condition by [C1985 (3)](Yin_C_A1985_v1.md#the-intersection).

Assume descent for all pairs \(J,B\).
Given a matrix \(L\) satisfying the premise of (4), choose a group \(B\) supplying its negative rank residue, using an infinite cyclic group for residue zero.
For nontrivial \(J\), [C1985 (4)](Yin_C_A1985_v1.md#matrices-on-the-whole-group) puts the kernel projection in the division closure of \(J*B\), and descent puts it in \(D_J\).
The trivial case is numerical.
Conversely (4) supplies the fixed-marking descent condition for each factor in (2) since every rank residue over \(G\) is in \(\mathcal S_*\).

Finally \(\mathcal S_*\) is closed under addition by block sums on free products, which preserve the individual ranks.
By [C131 v1](Yin_C_A0131_v1.md#statement), complete deletion is \(D_J=R_J\) for all \(J\) in the class.
This gives (4) and all negative residues by the rational kernel projections and [the rank arithmetic of C1985](Yin_C_A1985_v1.md#linear-operations-and-rank-arithmetic).
If (4) holds and the monoid is a subgroup, every group-ring matrix has rational kernel projection in its own group.
This implies \(D_J=R_J\) by [C1985 (3)](Yin_C_A1985_v1.md#the-intersection), since the individual monoid then contains the negatives of all its ranks and in particular the integer-rank kernel condition holds.
No step proves (4) without a descent hypothesis or proves the existence of all negative residues.

## Current assessment

[Selected decision](#decision-reviewed-original-generators)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T09:41 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Characterization of the fixed marking in (2)–(3), the rank-residue and individual-factor tests, the universal condition (4) and its relation to deleting uniqueness. |
| argument | [Argument](#argument) | Free factor decomposition and the trace at a branch, the prescribed component sums and multiple-input tree construction (5)–(12), the projection for (13) and both descent arguments. |
| dependency | [C2054](Yin_C_A2054_v1.md#decision-reviewed-fixed-marking) | Boundary normalization, sufficiency of testing larger right factor spaces, branch trace projections, numerical row choice and the tree avoiding prescribed vertices. |
| dependency | [C158 v2](Yin_C_A0158_v2.md#decision-reviewed-exact-subgroup-supports) | Exact descent (2) for the regular closure, and the rank identity (7) for two free algebras with full expected support. |
| dependency | [C131](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Unrestricted equations and tensor balancing for elements of the regular closure. |
| dependency | [C131 v2](Yin_C_A0131_v2.md#decision-division-closure-criterion) | Realizations of scalar fractions by invertible affine pencils and Gram inversion. |
| dependency | [C1985](Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | The intersection and negative residue tests, free product ranks and the integer-rank criterion in (3)–(4) there. |

### Decision reviewed-original-generators

| Field | Value |
| --- | --- |
| date | 2026-12-27T09:48 |
| status | proved |
| reason | I accept the factor decomposition and exact criterion on a given marking. The criterion on each of the factors itself needs no descent hypothesis. Removing the extra word universally requires (4), while complete deletion also requires closure of the rank residues under negatives. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Characterization of the fixed marking in (2)–(3), the rank-residue and individual-factor tests, the universal condition (4) and its relation to deleting uniqueness. |
| argument | [Argument](#argument) | Free factor decomposition and the trace at a branch, the prescribed component sums and multiple-input tree construction (5)–(12), the projection for (13) and both descent arguments. |
| dependency | [C2054](Yin_C_A2054_v1.md#decision-reviewed-fixed-marking) | Boundary normalization, sufficiency of testing larger right factor spaces, branch trace projections, numerical row choice and the tree avoiding prescribed vertices. |
| dependency | [C158 v2](Yin_C_A0158_v2.md#decision-reviewed-exact-subgroup-supports) | Exact descent (2) for the regular closure, and the rank identity (7) for two free algebras with full expected support. |
| dependency | [C131](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Unrestricted equations and tensor balancing for elements of the regular closure. |
| dependency | [C131 v2](Yin_C_A0131_v2.md#decision-division-closure-criterion) | Realizations of scalar fractions by invertible affine pencils and Gram inversion. |
| dependency | [C1985](Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | The intersection and negative residue tests, free product ranks and the integer-rank criterion in (3)–(4) there. |
| review | [R2027](../audits/reviews/Yin_R_A2027_v1.md#finding) | Independent review of the two graphs, branch trace test, realization with multiple inputs, projection ranks, factor criterion and both universal implications. |
