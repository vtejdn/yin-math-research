---
author: Yin
---

# Jaikin-Zapirain on incidence groups in positive characteristic

<a id="jz26-u001"></a>
## Local groups, modular ranks and the scope of the HNN construction

The [32-page v1](readme.md#yin) was previously read across all four sections.
For the use in A0007 and A0008 on 15 December 2026 UTC we rechecked the local presentation, the linear algebra and the source of the parameters against pp. 2–3, 8–11, 14–21 and 29–30.
The author describes AI assistance and his responsibility on p. 2.
The checks below concern the source statements and the indicated steps, with no independent review of the entire article.

### The group before the stable letters

For a finite bipartite graph with parts \(V,F\), use the [presentation on p. 8](../../../literature/pdf/JZ26.pdf#page=8).
Take the free product of the finite groups \(K_v\), identifying the images of every element of \(L_f\) in all incident \(K_v\) using the specified edge injections.
This is the fundamental group \(N\) of the simple complex of groups on the cone over the graph.
The base cone is simply connected, so the presentation has no stable letters along the cycles.
Proposition 3.1 assumes that at each \(v\) the distinct incident images have pairwise trivial intersection.
It gives injective local maps and a proper cocompact action on a two-dimensional CAT(0) complex for girth at least twelve, and a CAT(-1) metric with word-hyperbolicity for girth at least fourteen.
On pp. 9–10 the three links have circuit lengths of at least six, four and the incidence girth in edge counts.
Using angles \(\pi/3,\pi/2,\pi/6\) in the Euclidean case or \(\pi/3,\pi/2,\pi/7\) in the hyperbolic case gives the required lower bound \(2\pi\).
We accept Proposition 3.1 with the stated hypotheses, including its use of the development and link theorem cited there from Bridson and Haefliger, without a new proof of that theorem.

### The matrix identity and actual parameters

For a prime \(p\), \(q=p^h\) and a different prime \(\ell\), put \(K_v=C_\ell^2\), \(L_f=C_\ell\) and use every line in each \(K_v\) once.
Write \(P_v=\ell^{-2}\sum_{a\in K_v}a\).
In [Proposition 3.2, pp. 10–11](../../../literature/pdf/JZ26.pdf#page=10) the matrices \(W_v\in M_m(\mathbb F_q)\) sum to \(I_m\) and their sum on each \(f\) vanishes.
The nonidentity elements of the incident lines partition \(K_v\setminus\{1\}\).
Summing the line equations gives \((\ell+1)I_m=0\) and then \(\sum_v W_v P_v=I_m\).
If \(\sum_v\operatorname{rank}W_v<m\ell^2\), subadditivity rules out a Sylvester rank function taking the normalized regular values on the \(K_v\).
The obstruction to soficity uses Proposition 2.7 in the same characteristic.
There is no step comparing real ranks of permutation matrices with their modular ranks by Hadamard's inequality.

[Theorem 3.6, p. 14](../../../literature/pdf/JZ26.pdf#page=14) uses \(V=\mathbb F_q^n\setminus O\), where \(m=|O|\) and \(O\) lies in a specified lower set of degree \(\lfloor(q-2)/2\rfloor\).
It requires a family of full affine lines on \(V\) of point degree \(\ell+1\), girth at least fourteen and \(|V|<m\ell^2\).
The interpolation columns \(x_v\) give \(W_v=-x_vx_v^{\mathsf T}\), of rank at most one, by the line and whole-space sums from Lemma 3.4.
We accept the theorem with these hypotheses.

For characteristic two, the source supplies \(q=2^h\) with \(h\) sufficiently large, \(n=1680\), an odd prime \(\ell\), and \(D_0=\ell+1\) such that
\[
 q\mid D_0,\qquad q^{100}\le D_0<q^{101},\qquad
 3q^n/D_0^2\le m\le 6q^n/D_0^2 .
\]
These are [Proposition 4.1 on p. 21](../../../literature/pdf/JZ26.pdf#page=21) and [Lemma 4.8 and its application on pp. 29–30](../../../literature/pdf/JZ26.pdf#page=29).
They imply \(m(\ell^2+1)>q^n\) since \(3((D_0-1)^2+1)>D_0^2\).
The use of these two external results and of Proposition 3.1 for existence of the word-hyperbolic input is separate from the local consequences for determinants.
This check verifies their statements and parameter interface without certifying the entire probabilistic or prime-distribution argument.
The same construction works for each fixed prime \(p\), with \(q=p^h\) for sufficiently large \(h\) depending on \(p\).
We accept Proposition 4.1 and Lemma 4.8 as external inputs at that scope.
The parameter \(n=12\cdot 140\) is fixed on p. 21, equation (5).
The two statements are compatible because Proposition 4.1 is uniform in the indicated \(D_0\).

The proposed specialization \(q=4,\ \ell=3\) cannot satisfy Theorem 3.6.
In its notation \(d=\lfloor(q-2)/2\rfloor=1\), so the lower set \(S\) has size \(n+1\) and the hole count \(m\) is at most \(n+1\).
The strict inequality \(4^n-m<9m\) requires \(4^n<10(n+1)\), impossible for \(n\ge3\) by induction from \(64>40\).
For \(n=2\), start at one point of \(V\) in the incidence graph.
The four lines through it yield twelve other points, each with three further lines, each in turn with three further points.
Girth at least 14 makes these paths of length at most four distinct at their endpoints, since any collision of two distinct nonbacktracking paths starting there would give a cycle of length at most eight.
Thus \(|V|\ge1+12+108>16\), also impossible.
This argument excludes the indicated parameters for that theorem, leaving other incidence templates subject to their own conditions.
This corrects the local parameter choice in [A0007 v3](../../../tasks/Yin_T_A0007_v3.md#contract).

### The module surjection and the scalar counterexample

[Corollary 3.7 on p. 15](../../../literature/pdf/JZ26.pdf#page=15) is a module surjection.
In Section 3.3, pp. 14–20, the source extends coefficients to a finite field \(k\supseteq\mathbb F_q\) containing a primitive \(\ell\)-th root \(\zeta\).
Writing \(x\) for the generator of the extra central \(C_\ell\), its central idempotent on p. 16 is \(e=\ell^{-1}\sum_{j=0}^{\ell-1}\zeta^{-j}x^j\), a single character, whereas \(1-\ell^{-1}\sum_jx^j\) is the sum of all nontrivial character projections after scalar extension.
Lemmas 3.8 and 3.9 on pp. 17–19 pack the modules in a proper direct summand of a finite sum of copies of the central corner in the multiple HNN extension \(G\).
On p. 20 a noninjective surjection of a projective module gives failure of stable finiteness, and Propositions 2.3 and 2.1 give scalar direct-finiteness failure over \(\mathbb F_p[G\times J]\) for a further finite group \(J\).
This does not supply a scalar pair in \(\mathbb F_4[G]\) with defect equal to one prescribed rational projection.
The source statements about \(G\) and \(G\times J\) do not by themselves decide stable finiteness for the original group \(N\).
The group \(G\) is obtained from \(N\times\langle x\rangle\) with \(K_*\) a chosen vertex group.
On p. 18 the stable letters identify \(K_v\times\langle x\rangle\) with \(K_*\times\langle x\rangle\) by isomorphisms fixing \(x\) and twisting by the indicated characters.
Only the injective local maps and the modular identity above are needed for the [two-corner comparison](../../../claims/Yin_C_A0464_v1.md#statement).
This comparison is a project deduction.
It does not require the scalar counterexample.

### Projective and character arguments

On 15 December 2026 UTC we also consulted [Propositions 2.2–2.4, pp. 3–5](../../../literature/pdf/JZ26.pdf#page=3), [Corollary 3.7, p. 15](../../../literature/pdf/JZ26.pdf#page=15) and [the proof of Lemma 3.8, p. 17](../../../literature/pdf/JZ26.pdf#page=17) for the attributions in the rank and defect arguments.
A surjective endomorphism of a finitely generated projective has a right inverse and can be extended by the identity on a complement in a finite free module.
A nonzero kernel then violates stable finiteness.
The reduction to multiplication matrices for a finite field extension and the use of faithful Sylvester ranks occur in Propositions 2.3–2.4.
The original left module surjection with at most one column per point and the decomposition by the \(R_\chi\) on the elementary abelian group are used for comparison.
The [disjoint placements](../../../claims/Yin_C_A0652_v1.md#the-extra-coordinate) and the precise defect ideal are proved separately.

The heading of [item 3.4, p. 11](../../../literature/pdf/JZ26.pdf#page=11) and that of [item 3.5, p. 13](../../../literature/pdf/JZ26.pdf#page=13) both say Lemma.
The references in the proof of [Theorem 3.6, p. 14](../../../literature/pdf/JZ26.pdf#page=14) call them propositions.
The polynomial sums and interpolation used in that proof identify the same two statements.
We used the labels in the original headings for [C653](../../../claims/Yin_C_A0653_v1.md#statement).
This discrepancy does not change the hypotheses.
