---
author: Yin
---

# Mghirbi and Douglas on the line subgroups and the two attachments

<a id="md26b-u002"></a>
## Inspected results and extent

On 16 December 2026 UTC I read [arXiv v1](readme.md#yin), especially [pp. 4–9](../../../literature/pdf/MD26b.pdf#page=4), [pp. 10–16](../../../literature/pdf/MD26b.pdf#page=10) and [pp. 19–20](../../../literature/pdf/MD26b.pdf#page=19).
These are the printed and PDF page numbers.
I checked the presentations and the incidence and normalization identities, the hypotheses and conclusions about the base group, and the mechanism of the subgroup argument.
I accept the geometric conclusions stated below as external results.
I did not independently verify every geometric estimate, the concentration proof in Section 6, the combination theorems used in Section 3.3, the auxiliary references on curvature and diffuseness, or any Lean artifact.
This reading does not extend the earlier [inspection of Appendix B](Yin_U001.md#shear-rank) to a full-paper review.

## The base, its blocks and the field

For every prime \(p\), [Proposition 2.1, p. 4](../../../literature/pdf/MD26b.pdf#page=4) gives a finitely presented torsion-free hyperbolic diffuse group \(G_p\), \(N\ge2\) matrices \(Y_i\) of size \(r\ge3\) over \(\mathbb F_p[G_p]\), and free subgroups \(F_i\).
Here diffuse means that every finite set of at least two elements has two extremal elements under the left translation action.
At an extremal \(x\), the two inclusions \(hx,h^{-1}x\) in the set force \(hx=x\).
The \(F_i\) are quasiconvex and concentrated in the terminology on p. 4, and jointly malnormal.
Thus a nontrivial intersection \(F_i\cap g F_j g^{-1}\) forces \(i=j\) and \(g\in F_i\).
Concentration refers to diffuse action on the coset set.
Proposition 2.1(ii) concerns *every* homomorphism from the prime field group algebra to a division ring, with total image rank strictly below \(Nr/4\).

The concrete construction in [Section 4, pp. 9–12](../../../literature/pdf/MD26b.pdf#page=9) has
\[
  g=100,\quad d=g+3,\quad c=(20d)^{-d},\quad r=100/c,
  \qquad Q=p^a>Q_0,\quad m=Q^d .
\]
Table 2 on p. 10 specifies the threshold as the maximum of \(20d,32r^2/c,256r/c,16rg^2\).
Lemma 4.1 selects \(N\ge cm/2\) marked lines in the affine space with \(m\) points, with the marks deleted from their respective incidence sets.
Outside \(E\), where \(|E|\le m/(2r)\), partition the incident labels at each point into two rectangular blocks.
The shifted row and column coordinates in (4.4) make the matrix sum in each block an outer product as in (4.6).
The two shifts are also used in the verification of local injectivity in vertex links.
On a full line the grid interpolation coefficients have total degree below \(Q-1\).
Their pair products sum to zero before deletion of the marked point and give the negative coordinate matrix after deletion in (4.7).
Consequently (4.9) expresses the negative block diagonal of the \(Y_i\) as a sum over points with scalar outer factors in \(\mathbb F_Q\) and middle matrix \(Z(z)\) equal to the sum of the incident \(Y_i\).
These are group-ring identities before applying any division-ring representation.
At a regular point the two outer products suffice, and at an exceptional point one can use \(Z(z) I_r\).
The resulting intermediate width, also used on p. 20, is
\[
                       \beta=2(m-|E|)+r|E|.
\]
As in Lemma 4.2, representing a scalar in \(\mathbb F_Q\) by its multiplication matrix over \(\mathbb F_p\) multiplies the sizes and widths by \(a\).
It does not presume that a target division ring has the larger field in its center.

## Free line entries and diffuseness

At [pp. 12–14, Lemmas 5.1–5.3](../../../literature/pdf/MD26b.pdf#page=12) the triangle complex \(X\) has fundamental group \(G_p\).
For a label \(i\), the edges \(x_{iuv}:V_u\to W_v\) form a complete bipartite graph \(\Theta_i\) with \(r\) vertices on each side.
Writing \(g_{iuv}\) for the corresponding based elements, the entries of \(Y_i\) are \(g_{iuv}\).
The line graph injects on fundamental groups.
Use the tree of row zero and column zero and base the graph by the path to \(W_0\).
The other edges give the free basis
\[
                  e_{i,uv}=g_{iu0}^{-1}g_{iuv}g_{i0v}^{-1}g_{i00}
                                   \quad(1\le u,v<r)
\]
of \(F_i\) in (5.2).
Diagonal group units on the two sides thus give ones in row zero and column zero and the free letters elsewhere.
Subtraction and clearing then give \(\operatorname{diag}(1,M_i)\) with \(M_i=(e_{i,uv}-1)\).

The geometric argument uses the large incidence girth in the tip links and complete bipartite apex links to obtain a proper CAT\((-1)\) universal cover.
Distinct germs from one line at a tip have link distance greater than \(2\pi\) or infinite, so reduced paths in a line lift to geodesics.
Such a lifted tree is convex.
The flat strip argument in negative curvature then rules out a nontrivial stabilizer intersection for distinct lifted trees.
For diffuseness, [Lemma 5.4, Proposition 5.5 and Corollary 5.6 on pp. 14–16](../../../literature/pdf/MD26b.pdf#page=14) use the midpoint criterion with length at least \(\operatorname{arcosh}3\).
A putative short essential loop of length below three would give a short walk supported in a tree of blocks and lines.
Two block leaves require two passages between different edges of the same line, costing in total at least four times the cell altitude, greater than three.
The resulting translation length bound gives extremality of diameter endpoints.
The base group algebra is a domain over every field.
This is a scalar assertion and supplies no claim of stable finiteness.

## Attachments and the smaller subgroup

In the [shear construction on pp. 5–7](../../../literature/pdf/MD26b.pdf#page=5), give the free letters \(e_{i,uv}\) degree \(\delta_{uv}\).
The group \(\Lambda_p\) retracts onto \(G_p\).
At the \(i\)-th leaf, \(F_i\) acts on \(\mathbb Z^2=\langle s_i,\gamma_i\rangle\) by (2.2), with \(s_i\) central there and \(\gamma_i h\gamma_i^{-1}=s_i^{d_i(h)}h\).
The letter \(s_i\) has infinite order.
Lemma 2.3 identifies the kernel as the free product of the copies of \(\mathbb Z^2\) indexed by the line and a coset of \(F_i\).
Lemma 2.4 uses extremal points in the images and then the fibers to preserve diffuseness under extensions.
The proof of Theorem B thus yields a finitely presented diffuse group.

In the [permutation construction on pp. 7–9](../../../literature/pdf/MD26b.pdf#page=7), the central vertex \(A\) is free on \(a_{i,uv}\).
There is a marked copy \(G_\pi\) of the base for every permutation of the \((r-1)^2\) interior positions.
Equations (3.2)–(3.3) use one conjugator \(t_{\pi,i}\) for each whole line, with \(t_{\pi,i} e^\pi_{i,uv}t_{\pi,i}^{-1}=a_{i,\pi(u,v)}\).
At the distinguished line the corresponding letters are the identity.
Theorem A states that the total group \(\Gamma_p\) is finitely presented, torsion-free, hyperbolic and diffuse.
Its conclusion on homomorphisms to division rings uses all the permutations and the rank average.
No retraction onto a base vertex is asserted for this construction.

Finally [Section 7.3, Proposition 7.2 on p. 20](../../../literature/pdf/MD26b.pdf#page=20) gives \(M_T=C_T B_T\) over \(\mathbb F_Q[G_p]\) of width \(\beta\), retaining \(T\subseteq\{1,\ldots,r-1\}\) of size \(t\) in each interior block.
The subgroup \(P_T\) is generated by the group labels of the right factor \(B_T\).
For \(Nt>\beta\) the nonembedding statement there concerns \(U_T=\langle P_T,\gamma_1,\ldots,\gamma_N\rangle\) in the shear extension.
The proof induces a division-ring action and compresses on the identity coset, distinguishing whether \(s_i\) lies in \(U_T\).
It leaves left orderability of the eligible \(P_T\)'s open.
Neither the assertion on \(U_T\) nor the earlier Linnell obstruction of Proposition 7.1 is an assertion that \(P_T\) has a failure of stable finiteness.

## Choosing the presentations uniformly

On 16 December 2026 UTC I also checked [Section 7.1, pp. 18–19](../../../literature/pdf/MD26b.pdf#page=18).
Use the least allowed field degree and the first irreducible polynomial and choose ordered marks and directions by the prescribed finite searches.
The choices of the short-cycle deletion, blocks, spanning tree and line words are all made in finite combinatorial data.
One may also test the final bounds of Lemma 4.1 directly on ordered finite choices to select an admissible configuration.
The resulting presentations and words are computable from the prime, using the existence statement of that lemma.
This observation requires neither a solution of a word problem in a quotient nor any feasible running time.
