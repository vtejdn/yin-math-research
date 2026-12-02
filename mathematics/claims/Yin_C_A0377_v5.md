---
author: Yin
---

# Compatible finite graphs of groups at an arbitrary prime

This version replaces the fixed prime three by an arbitrary fixed prime \(p\).
The [accepted finite-graph version](Yin_C_A0377_v4.md#decision-reviewed-compatible-finite-graphs) supplies the specified algebraic construction interfaces below.
The new congruence-group proof includes the additional depth needed at \(p=2\).
The complete argument was independently checked in [R304 v5](../audits/reviews/Yin_R_A0304_v5.md#general-prime-finding).

## Statement

Fix any prime \(p\).
Let \(\mathcal G\) be a graph of groups over a finite connected graph \(Y\), with finitely generated vertex groups \(A_v\) and injective edge maps.
Fix a maximal tree, put \(\Gamma=\pi_1(\mathcal G)\), and use the resulting canonical vertex inclusions.
Suppose there is a specified homomorphism
\[
                            \phi:\Gamma\longrightarrow P,       \tag{P1}
\]
where \(P\) is a torsion-free compact \(p\)-adic analytic pro-\(p\) group.
Assume that \(\phi\) is injective on each canonical vertex subgroup and that every incidence map \(\iota_{e,v}:H_e\to A_v\) satisfies
\[
 \phi(A_v)\cap\overline{\phi(\iota_{e,v}(H_e))}^{\,P}
                       =\phi(\iota_{e,v}(H_e)).                 \tag{P2}
\]
Both ends of every edge, including a loop, are included in (P2).

Then \(\Gamma\) is torsion-free and has complex strong Atiyah.
For every \(m,n\ge1\) and \(M\in M_{m,n}(\mathbb C\Gamma)\), acting by left convolution,
\[
 (\operatorname{Tr}_n\otimes\tau_\Gamma)(p_{\ker M})
                 \in\{0,\ldots,n\},\qquad \operatorname{Tr}_n(I_n)=n.
                                                                    \tag{P3}
\]
There are homomorphisms \(\eta_l:\Gamma\to E_l\) to torsion-free compact \(p\)-adic analytic pro-\(p\) groups such that each nonidentity element survives at every sufficiently large \(l\).
The discrete image groups \(\Lambda_l=\eta_l(\Gamma)\) are sofic and have complex strong Atiyah.
For every fixed finite complex matrix \(M\), its coefficient-preserving images \(M_l\) satisfy
\[
                  \operatorname{rk}_{\Lambda_l}(M_l)
                      =\operatorname{rk}_\Gamma(M)\in\mathbb Z
                  \quad\text{for all sufficiently large }l.       \tag{P4}
\]
Regular rank means \(n\) minus the kernel dimension in (P3), and the threshold may depend on \(M\).

The edge groups need not be finitely generated.
The whole map \(\phi\), with all edge and stable-letter compatibilities, is an actual hypothesis; separate vertex embeddings do not suffice.
The map may have a kernel on mixed words.
The prime is fixed throughout each construction and limit.
The conclusion is not an assertion for every torsion-free group, nor an assertion about universal localization or Tor.

## Argument

### A torsion-free congruence group at every prime

Set
\[
 a=\begin{cases}1,&p\text{ odd},\\2,&p=2,\end{cases}
 \qquad d=p^a,\qquad K_p=I+p^aM_2(\mathbb Z_p).
                                                                    \tag{P5}
\]
The set \(K_p\) is a group: products preserve the stated congruence, and
\((I+p^aC)^{-1}=\sum_{r\ge0}(-p^aC)^r\) converges in \(M_2(\mathbb Z_p)\).
It is a compact open subset of \(\mathrm{GL}_2(\mathbb Q_p)\), with analytic multiplication and inversion.
For \(j\ge a\), write \(K_{p,j}=I+p^jM_2(\mathbb Z_p)\).
These are normal subgroups of \(K_p\), and
\[
 K_{p,j}/K_{p,j+1}\ \cong\
                 (M_2(\mathbb F_p),+),\qquad I+p^jC\longmapsto C\bmod p.
\]
The product formula proves this isomorphism since \(2j\ge j+1\).
Consequently the congruence quotients of \(K_p\) are finite \(p\)-groups, with kernels forming a neighborhood basis and having trivial intersection.
Thus \(K_p\) is compact \(p\)-adic analytic and pro-\(p\).

Here is the torsion-free check, including \(p=2\).
For a nonzero matrix \(X\) over \(\mathbb Z_p\), let \(v_p(X)\) be the minimum valuation of its entries.
Every nonidentity \(g\in K_p\) can be written
\[
                    g=I+p^jC,\qquad j\ge a,\qquad v_p(C)=0.
\]
The binomial expansion, valid for powers of this single matrix \(C\), is
\[
 g^p-I=p^{j+1}C+
          \sum_{k=2}^{p-1}\binom pk p^{jk}C^k+p^{jp}C^p.       \tag{P6}
\]
For \(2\le k\le p-1\), the displayed summand has valuation at least
\(1+jk\ge j+2\), because \(p\) divides \(\binom pk\) and \(j\ge1\).
The sum is empty if \(p=2\).
The last summand has valuation at least \(jp\ge j+2\): this uses \(p\ge3,j\ge1\) for odd \(p\), and \(p=2,j\ge2\) otherwise.
Therefore
\[
                         v_p(g^p-I)=j+1.                       \tag{P7}
\]
The leading coefficient remains \(C\) modulo \(p\), so this argument can be iterated.

For a positive integer \(m\) prime to \(p\), the leading term of
\((I+p^jC)^m-I\) is \(m p^jC\).
Every term of degree at least two has valuation at least \(2j\ge j+1\).
Hence
\[
                         v_p(g^m-I)=j.                         \tag{P8}
\]
For any positive integer \(N=p^r m\), with \(p\nmid m\), equations (P7)--(P8) give
\(v_p(g^N-I)=j+r<\infty\).
Thus no positive power of a nonidentity \(g\) is the identity.
This proves torsion-freeness of \(K_p\).

The depth choice at \(p=2\) is substantive.
The larger group \(I+2M_2(\mathbb Z_2)\) contains the element \(-I\) of order two, whereas (P5) uses \(I+4M_2(\mathbb Z_2)\).
No claim is made that the valuation estimate above holds at depth one for \(p=2\).

### Every finite-rank free group embeds in this congruence group

The integer \(d=p^a\) is at least three.
Consider the matrices
\[
 U=\begin{pmatrix}1&d\\0&1\end{pmatrix},\qquad
 L=\begin{pmatrix}1&0\\d&1\end{pmatrix}.                         \tag{P9}
\]
They belong to \(K_p\).
For their actions on the real projective line, put
\[
 X=\{z:|z|>1\}\cup\{\infty\},\qquad Z=\{z:|z|<1\}.
\]
For every nonzero integer \(n\),
\[
                         U^n(Z)\subset X,\qquad L^n(X)\subset Z.
                                                                    \tag{P10}
\]
Indeed \(U^n(z)=z+dn\), so \(|U^n(z)|\ge d|n|-|z|>1\) for \(z\in Z\).
For finite \(z\in X\),
\[
 |dnz+1|\ge d|n||z|-1>|z|,
\]
and therefore \(|L^n(z)|=|z/(dnz+1)|<1\).
Also \(L^n(\infty)=1/(dn)\in Z\).

A nonempty reduced alternating word whose first and last blocks are powers of the same generator sends the other domain into the disjoint domain of that generator, by applying (P10) from right to left.
It cannot act as the identity.
If the first and last blocks use different generators, conjugate the word by a power \(g^k\) of its first generator \(g\), choosing \(k\ne0\) and avoiding cancellation with the first block.
The resulting reduced word begins and ends with nonzero powers of \(g\), and so is nonidentity by the preceding case.
Pure nonzero powers of \(U\) or \(L\) are visibly nonidentity.
Thus \(U,L\) freely generate a group of rank two.

This is the standard two-domain ping-pong argument, attributed to the inspected [Mor15, Exercise 4.9#4](https://deductivepress.ca/IntroArithGrps-FINAL.pdf#page=92), printed p. 76 / PDF p. 92.
The parameter-\(d\) inequalities and the complete word check are supplied here.
Every evaluated word is an integer matrix, so a nonzero entry of its difference from \(I\) remains nonzero under \(\mathbb Z\hookrightarrow\mathbb Z_p\).
The same free group therefore embeds in \(K_p\).

For every \(r\ge1\), the elements \(U^iLU^{-i}\), \(1\le i\le r\), freely generate a group of rank \(r\).
A reduced block word in these elements expands, after combining consecutive powers with the same index, with nonzero intervening powers \(U^{i_{j+1}-i_j}\) and nonzero powers of \(L\).
It is a nonempty reduced word in \(U,L\).
Thus every finite-rank free group embeds in \(K_p\); the rank-zero case is the trivial group.

### The algebraic finite-graph interfaces and their applicability

We use the [quotient-graph construction](Yin_C_A0377_v4.md#quotient-graphs-and-the-equality-of-edge-kernels), [reduced-loop argument](Yin_C_A0377_v4.md#tail-preservation-of-every-finite-reduced-loop), and [specific free-kernel argument](Yin_C_A0377_v4.md#the-specified-finite-index-kernel-is-free-of-finite-rank) from the accepted v4 proof.
These three arguments use normality and cofinality of the ambient kernels, finiteness of the quotients, relative closedness, and the graph normal-form and tree theorems.
They do not use that the quotient orders are powers of three.
Their precise constructions and applicability here are as follows.

Choose a decreasing cofinal sequence \(P_l\) of open normal subgroups of \(P\), with trivial intersection, and write \(q_l:P\to Q_l=P/P_l\).
Such a sequence exists from the countable neighborhood basis of the compact \(p\)-adic manifold and the open normal basis of a pro-\(p\) group.
Now \(Q_l\) is a finite \(p\)-group.

Use the orientation convention
\[
 t_e^{-1}\iota_e(h)t_e=\iota_{\bar e}(h),\qquad
 t_{\bar e}=t_e^{-1},\qquad t_e=1\text{ on the fixed tree},
\]
and put \(p_e=\phi(t_e)\), \(\rho_v=\phi|_{A_v}\).
The identity
\(p_e^{-1}\rho_{o(e)}(\iota_e(h))p_e
=\rho_{t(e)}(\iota_{\bar e}(h))\), together with normality of \(P_l\), makes the two edge-to-\(Q_l\) kernels equal.
Call this common kernel \(N_{e,l}\).
The quotient graph has finite vertex groups \(A_{v,l}=q_l\rho_v(A_v)\) and edge groups \(H_{e,l}=H_e/N_{e,l}\), with the induced injective edge maps and the same underlying graph.
Its fundamental group \(\Gamma_l\) receives a surjection \(\gamma_l:\Gamma\to\Gamma_l\) that preserves stable symbols.
Actual vertex inclusions in \(Q_l\) and stable images \(q_l(p_e)\) give
\[
 \pi_l:\Gamma_l\longrightarrow I_l\le Q_l,\qquad
 I_l=\pi_l(\Gamma_l),\qquad \pi_l\gamma_l=q_l\phi.                \tag{P11}
\]
In particular \(\pi_l\) is injective on each vertex group.

For a relatively closed edge image \(H\) in a vertex image \(A\), any \(u\in A\setminus H\) has \(q_l(u)\notin q_l(H)\) on a tail.
Otherwise \(u\in\bigcap_l HP_l=\overline H^{\,P}\), contradicting (P2).
A fixed reduced loop has only finitely many forbidden inverse-edge pinches, so all of its nonedge exclusions survive simultaneously on a tail.
A nonempty reduced edge sequence remains nonidentity by graph normal form.
A nonidentity loop of zero edge length is detected using vertex injectivity and \(\bigcap_lP_l=1\).
Consequently
\[
 x\ne1\ \Longrightarrow\
                 \gamma_l(x)\ne1\text{ for every sufficiently large }l.
                                                                    \tag{P12}
\]
This covers every finite set of nonidentity elements on one common tail.

Put \(F_l=\ker\pi_l\).
On the Bass--Serre tree \(T_l\), a vertex stabilizer is a conjugate of some \(A_{v,l}\).
The normal subgroup \(F_l\) meets each such stabilizer trivially because \(\pi_l|_{A_{v,l}}\) is injective.
Thus \(F_l\) acts freely without edge inversion and is free.
It has index \(|I_l|\), and \(\Gamma_l\backslash T_l=Y\) is finite.
Each orbit for \(\Gamma_l\) splits into at most \(|I_l|\) orbits for \(F_l\), so \(F_l\backslash T_l\) is finite.
A spanning tree of this quotient gives a finite free basis of \(F_l\).
This establishes finite rank for this particular kernel.

The external inputs at these interfaces are [DW13, v3](../literature/pdf/DW13--arxiv-v3.pdf), Proposition 3.7 and Corollary 3.9 on p. 23, Remark 3.13(ii) on p. 25, the vertex-coset tree description on p. 26, and Corollaries 3.20--3.21 on p. 31.
Their inspected scopes in the [accepted v4 source account](Yin_C_A0377_v4.md#source-and-limitation-boundary) concern arbitrary groups and trees, and impose no prime restriction.
No finite generation of an edge group has been used.

### The same cocycle and the new analytic target

The accepted [v4 wreath construction](Yin_C_A0377_v4.md#a-wreath-embedding-with-a-fixed-action-convention) applies to any extension with finite quotient.
Choose a section \(s_l:I_l\to\Gamma_l\), with \(s_l(1)=1\), and put
\[
 c_g(q)=s_l(q)g s_l(q\pi_l(g))^{-1}\in F_l,\qquad
                      (\beta_r f)(q)=f(qr).                    \tag{P13}
\]
Use base-first multiplication \((f,r)(h,s)=(f\beta_r(h),rs)\).
The equalities
\[
 \beta_r\beta_s=\beta_{rs},\qquad
                  c_{gh}(q)=c_g(q)c_h(q\pi_l(g))                \tag{P14}
\]
give an embedding \(g\mapsto(c_g,\pi_l(g))\) into \(F_l^{I_l}\rtimes I_l\).
For injectivity, a trivial image gives \(\pi_l(g)=1\) and \(c_g(1)=g=1\).
This is the Kaluzhnin--Krasner construction, with attribution to [Ols15, Section 1, equations (1)--(2)](https://arxiv.org/html/1502.07052v1#S1); (P13)--(P14) fix the action and coordinate conventions used here.
They are identities of groups and functions and have no restriction on the finite quotient's prime.

Let \(\psi_l:F_l\hookrightarrow K_p\) be the embedding proved above, and set
\[
 P'_l=q_l^{-1}(I_l),\qquad
 \widehat\Gamma_l=
 \{(g,u)\in\Gamma_l\times P'_l:\pi_l(g)=q_l(u)\},\qquad
                    E_l=K_p^{I_l}\rtimes_{q_l}P'_l.             \tag{P15}
\]
The action in (P15) is \((u\cdot z)(q)=z(q\,q_l(u))\).
The [v4 pullback argument](Yin_C_A0377_v4.md#pullback-to-the-original-ambient-group) now gives the homomorphisms
\[
 x\longmapsto(\gamma_l(x),\phi(x)),\qquad
 (g,u)\longmapsto\bigl((\psi_l(c_g(q)))_{q\in I_l},u\bigr).        \tag{P16}
\]
The second is injective: its trivial image gives \(u=1\), then \(\pi_l(g)=1\), and finally \(\psi_l(c_g(1))=\psi_l(g)=1\).
Multiplicativity follows from (P14) and the pullback equality \(\pi_l(g)=q_l(u)\); the coordinatewise application of \(\psi_l\) commutes with the permutations.
There is no splitting hypothesis.
Their composite is
\[
 \eta_l(x)=
  \left((\psi_l(s_l(q)\gamma_l(x)s_l(q\pi_l\gamma_l(x))^{-1}))_{q\in I_l},
             \phi(x)\right).                                  \tag{P17}
\]
Equation (P12) and injectivity in (P16) prove tail separation for the whole original group.

The group \(P'_l\) is an open subgroup of \(P\), so it is torsion-free, compact, \(p\)-adic analytic and pro-\(p\).
The product manifold \(K_p^{I_l}\times P'_l\) is compact.
The action is locally constant in \(u\), since it factors through finite \(I_l\), and is a coordinate permutation on the first factor.
Hence semidirect multiplication and inversion are analytic.

For \(j\ge a\) and \(h\ge l\), the quotient maps give
\[
 E_l\longrightarrow (K_p/K_{p,j})^{I_l}\rtimes(P'_l/P_h),
 \qquad\ker=K_{p,j}^{I_l}\rtimes P_h.                           \tag{P18}
\]
This is well defined because \(P_h\subset P_l\), so \(P_h\) acts trivially on the coordinates.
The quotients are finite \(p\)-groups; the kernels form an identity-neighborhood basis and have trivial intersection.
Thus \(E_l\) is pro-\(p\).
Any finite-order element first projects trivially to the torsion-free group \(P'_l\), then has each \(K_p\) coordinate trivial.
This proves torsion-freeness of \(E_l\) for every \(p\), including \(p=2\).
Tail separation into these groups proves torsion-freeness of \(\Gamma\).

### Complex coefficients and the prime-independent rank passage

[JZ19, journal Corollary 1.2(4)](../audits/literature/JZ19/Yin_U001.md#torsion-free-p-adic-analytic-pro-p-groups), printed p. 468 / PDF p. 5, covers torsion-free \(p\)-adic analytic pro-\(p\) groups for arbitrary \(p\), with no odd-prime restriction.
Its underlying-discrete-group convention and subgroup inheritance apply to \(E_l\) and \(\Lambda_l\), whose finite-subgroup least common multiples are both one.
Thus \(\Lambda_l\) has complex strong Atiyah.
These hypotheses have been established for the whole target, rather than only for its open subgroup or its vertices.

The finite quotients (P18) separate all elements of \(\Lambda_l\), making it residually finite and therefore sofic.
For the latter implication, any finite set of nonidentity words survives in a common finite quotient, and its finite regular action gives an exact local model.
The finitely many finite vertex generating sets and stable symbols generate \(\Gamma\).
With this marking and its image marking on \(\Lambda_l\), all relations hold at every level, and (P12), (P16) preserve each nonrelation on a tail.
Thus \(\Lambda_l\to\Gamma\) as marked groups.

For any fixed finite complex word matrix \(M\), [JZ19, Corollary 1.4](../audits/literature/JZ19/Yin_U001.md#rank-and-approximation-definitions), printed p. 470 / PDF p. 7, gives
\[
             \operatorname{rk}_{\Lambda_l}(M_l)
                         \longrightarrow\operatorname{rk}_\Gamma(M).
\]
Its relevant hypothesis is that every approximating group is sofic, which was just proved; this corollary has no \(p\)-adic scalar parameter.
The complex coefficients remain fixed.
All ranks on the left lie in the finite set \(\{0,\ldots,\min(m,n)\}\), so they are eventually constant at the integer limit.
This proves (P4) and (P3).
The [accepted v4 rank interface](Yin_C_A0377_v4.md#all-complex-coefficients-and-regular-ranks) supplies the same left/right convention comparison with unnormalized trace.

Every rank here is the complex regular rank of a discrete group.
No coefficient is replaced by a \(p\)-adic scalar, and no finite \(p\)-adic matrix rank stands for regular rank.
The only changes from the prime-three proof are the ambient prime and the explicitly established group \(K_p\), its faithful free subgroups and its finite \(p\)-quotients.
The normal-form, tree-kernel, cocycle, pullback and marked-rank steps have been matched above without a residual three-specific hypothesis.

## Source and limitation boundary

The exact general-prime statement of JZ19 Corollary 1.2(4) was checked directly again in the retained journal original at printed p. 468 / PDF p. 5.
The accepted [JZ19 source unit](../audits/literature/JZ19/Yin_U001.md#jz19-u001) retains the discrete-group and arbitrary-complex-coefficient conventions, Corollary 1.4 interface, and its actual proof-inspection limits.
This does not constitute a new full audit of JZ19 or its FL06 input.

The named algebraic construction interfaces and source readings are reused from the [accepted C377 v4 decision](Yin_C_A0377_v4.md#decision-reviewed-compatible-finite-graphs), only at the explicit scopes identified in the argument.
DW13's normal forms and free-tree statements have no prime parameter.
Ols15's inspected input remains only the introductory wreath embedding, not its later splitting or metabelian results or the original Kaluzhnin--Krasner paper.
The parameter-\(d\) ping-pong application and all valuation estimates are proved here; the Mor15 citation attributes the standard two-domain method.

The \(p=2\) depth boundary concerns the auxiliary congruence group and does not exclude two-adic ambient groups from the statement.
Removing the whole compatible map or relative closedness would still lose, respectively, the matched quotient-edge kernels or the reduced-loop tail argument.
Those are limits of this construction, not necessary conditions asserted for strong Atiyah.
This general-prime class does not resolve the [original all-torsion-free-groups Task](../tasks/Yin_T_A0001_v1.md#contract).

## Assessment history

### Decision candidate-general-prime-finite-graphs

| Field | Value |
| --- | --- |
| date | 2026-12-02T08:27 |
| status | open |
| reason | The arbitrary-prime congruence group, depth-two case at p=2, all finite-graph interfaces and complex-rank conclusion are fixed for independent whole-proof review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Every fixed prime, the specified whole ambient map and incident relative closedness, torsion-freeness, analytic tail separation and all complex regular ranks. |
| argument | [Argument](#argument) | Explicit general-prime valuation and ping-pong proofs, exact applicability of the finite-graph algebraic interfaces, the whole pullback maps, finite p quotients and complex marked-rank limit. |
| dependency | [Accepted finite-graph interfaces](Yin_C_A0377_v4.md#decision-reviewed-compatible-finite-graphs) | The named quotient-graph, reduced-loop, specific free-kernel, wreath and pullback constructions at the algebraic hypotheses rechecked here, and the left/right regular-rank convention comparison; not an assumption of the new general-prime theorem. |
| dependency | [JZ19 source unit](../audits/literature/JZ19/Yin_U001.md#jz19-u001) | Corollary 1.2(4) for arbitrary p and discrete torsion-free analytic pro-p groups, subgroup conventions, and Corollary 1.4 for arbitrary complex coefficients through sofic marked groups. |
| support | [Source and limitation boundary](#source-and-limitation-boundary) | Exact reused DW13/Ols15 scopes, Mor15 method attribution, the newly inspected general-prime source statement and the p=2 and original-Task boundaries. |

### Decision reviewed-general-prime-finite-graphs

| Field | Value |
| --- | --- |
| date | 2026-12-02T08:36 |
| status | proved |
| reason | Independent whole-proof inspection verifies every prime including two, the new congruence and free-group arguments, all finite-graph interfaces and the full complex regular-rank conclusion. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Every fixed prime, the specified whole ambient map and incident relative closedness, torsion-freeness, analytic tail separation and all complex regular ranks. |
| argument | [Argument](#argument) | Complete general-prime valuation and ping-pong arguments, finite-graph interface applicability, whole pullback maps and targets, and complex marked-rank convergence. |
| dependency | [Accepted finite-graph interfaces](Yin_C_A0377_v4.md#decision-reviewed-compatible-finite-graphs) | Only the named quotient, reduced-loop, free-kernel, wreath, pullback and trace-convention interfaces at the algebraic hypotheses verified here. |
| dependency | [JZ19 source unit](../audits/literature/JZ19/Yin_U001.md#jz19-u001) | Exact Corollaries 1.2(4) and 1.4 with arbitrary prime, discrete-group, subgroup and complex-coefficient scopes. |
| support | [Source and limitation boundary](#source-and-limitation-boundary) | Exact reused source scopes, the general-prime source inspection, the two-adic depth and original-Task boundaries. |
| review | [Independent general-prime finding](../audits/reviews/Yin_R_A0304_v5.md#general-prime-finding) | Entire statement and proof, all declared inputs and their actual applicability, including the original all-group contract boundary. |

## Current assessment

[Selected decision](#decision-reviewed-general-prime-finite-graphs)
