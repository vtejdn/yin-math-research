---
author: Yin
---

# Independent review of the graph product presentation in C2698

## Finding

At 2026-12-31T07:41 UTC an isolated agent working for Yin reviewed the full statement and argument of C2698 v1.
The reviewer had no part in developing the proof and received the fixed mathematical inputs listed below without prior findings or development discussion.
The argument establishes the stated structure, torsion and determinant conclusions.

The edge maps are injective on the graph products by retraction onto induced subgraphs and on the position groups by hypothesis.
Equivariance and constancy of the group maps on match orbits make these maps compatible with the semidirect products.
The position presentation has a section into the full presentation since the position relations hold there and deleting the sites is a left inverse.

With the stable letters of (G5) replaced by \(t_e^{-1}\), a forward crossing from \(pP_v\) uses \(g=p a t_e^{-1}\) for some \(a\in P_v\).
The relation \(j_e(b)t_e=t_e i_e(b)\) fixes both endpoints under a change of representative of \(g j_e(B_e)\).
The next reverse crossing with label \(u\in P_w\) uses \(g u j_e(B_e)\), the same edge precisely for \(u\in j_e(B_e)\).
The reversed test uses \(i_e(B_e)\).
Thus closing a nonbacktracking walk by a final vertex label would give a reduced identity loop of positive length.
The maximal tree allows a change of vertex type at fixed representative, so the vertex elements and crossings reach every coset.
This proves the tree assertion, including loops and parallel edges of the original graph.
For an infinite graph any hypothetical identity derivation involves only finitely many relators, and their paths and the tested loop fit in a finite subgraph enlarged by the connecting paths in the chosen tree.

Changing the match by \(b\) leaves \(x^{-1}t_e^{-1}y\) unchanged and replaces \(g\) in (3) by \(g j_e(b)^{-1}\) for fixed lifted endpoints.
At either end the lifted vertex and a representative of the tree edge recover \(x\) or \(y\) uniquely.
The matching and its inverse each have at most one value there, and changing representatives gives the same orbit.
Consequently reduced paths in the lift project to reduced paths in the tree.
This proves both acyclicity and separation of the sites over any one tree vertex.

The unique paths in each component identify its groups consistently.
Separation prevents a translated adjacency from becoming a loop, and left translation preserves all the identifications and adjacencies, giving the transport composition law of C2696.
The forward presentation map respects the matched relations by (3) with \(g=1\).
In the reverse map the two representatives of a matched element give
\[
 (g t_e x)a_{c,1}(g t_e x)^{-1}
   =g t_e a_{c,x}t_e^{-1}g^{-1}
   =(g y)\theta(a)_{d,1}(g y)^{-1}.
\]
Every transferred commutation follows by conjugation in \(G\).
The two composites fix the positions and the original site elements or their translates, which generate the respective groups.
No disjointness of different translated graphs is needed.

Path lifting and left translation give one orbit per component of \(\Delta\).
For the site through \((c,1)\), membership of \((c,p)\) in that site is equivalent to \(p\) being the ordered label product of a loop at \(c\).
A reduced nonempty loop lifts without backtracking, so its label product cannot be the identity.
For successive loops with transports \(\Theta_1,\Theta_2\), the label product is \(p_1p_2\) and transport back to the chosen copy is \((\Theta_2\Theta_1)^{-1}=\Theta_1^{-1}\Theta_2^{-1}\).
This checks the stabilizer embedding and the left action even for noncommuting transports.

Cyclic shortening either reaches a vertex group up to conjugacy or gives reduced powers of positive crossing count.
This excludes torsion in \(P\) under the vertex hypothesis and applies to the amalgam used in the induction for \(K\).
Both link inclusions are injective, and every element lies in a finite induced product, including the trivial product for empty support.
Projection onto \(P\) then proves torsion-freeness of \(G\).

Only the determinant conclusion uses the cycle bound.
It gives trivial or infinite cyclic stabilizers, so in C2696 one can take every \(N_i\) trivial, every quotient equal to \(P\), and each site map the identity with the actual stabilizer action.
The coset maps then separate sites and the double cosets classify ordered pair orbits, preserving adjacency.
No finite order condition on transports enters.
For amenable \(B_e\), C2695 first adjoins all the position groups \(P\) simultaneously, retaining the hypothesis on finite lists with repetitions.
This step applies to the position graph alone and retains the cycle assumption for the subsequent application of C2696.
The empty site graph gives just \(P\).
The sign with left convolution, summed regular trace and zero omitted gives \(F=0\) for the matrix and template bounds on these groups and implies individual finiteness.
This leaves the unrestricted and general torsion-free questions of A0006 v2 open here.

The C377 and C695 passages identify the normal form input as Diekert and Weiß, Proposition 3.7 and Corollary 3.9 on page 23 and Remark 3.13(ii) on page 25 of arXiv v3.
The reviewer checked the applicability of the stated normal form and determinant results at their uses in C2698, taking those results as inputs.
This review did not independently inspect the external edition or re-audit the underlying determinant approximation theorems.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2698 v1 statement](../../claims/Yin_C_A2698_v1.md#statement) | All graph data, quantifiers, structure, torsion and determinant assertions. |
| [Finding](#finding) | [C2698 v1 argument](../../claims/Yin_C_A2698_v1.md#argument) | Entire proof and direct applications of the cited inputs. |
| [Finding](#finding) | [C377 v4 (G5)](../../claims/Yin_C_A0377_v4.md#quotient-graphs-and-the-equality-of-edge-kernels) | Inversion of the stable letters and tree relations. |
| [Finding](#finding) | [C377 v4 reduced loops](../../claims/Yin_C_A0377_v4.md#tail-preservation-of-every-finite-reduced-loop) | Path and tree presentations, vertex inclusions and nonempty reduced edge sequences. |
| [Finding](#finding) | [C695 v1 path convention](../../claims/Yin_C_A0695_v1.md#models-at-the-vertices) | Incidence orientation and reduced path criterion. |
| [Finding](#finding) | [C2586 v1 (1)](../../claims/Yin_C_A2586_v1.md#statement) | Product of separate Bernoulli actions with repetitions. |
| [Finding](#finding) | [C2695 v1 simultaneous bound](../../claims/Yin_C_A2695_v1.md#simultaneous-determinant-bound) | Closure for the position graph with amenable edge groups. |
| [Finding](#finding) | [C2696 v1 statement](../../claims/Yin_C_A2696_v1.md#statement) | Transport law, finite test, closure for lists and determinant normalization. |
| [Finding](#finding) | [C2696 v1 special cases](../../claims/Yin_C_A2696_v1.md#checking-the-special-cases) | Trivial quotient kernels for amenable stabilizers and arbitrary transports. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Comparison of both lower bounds on the restricted family only. |
