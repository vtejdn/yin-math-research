---
author: Yin
---

# Complex strong Atiyah for doubles over relatively closed subgroups of three-adic analytic groups

This result concerns a sufficient group class within [A0001](../tasks/Yin_T_A0001_v1.md#contract).
The proof uses finite coset quotients and known complex regular-rank theorems.
It does not identify a universal localization or assume exact Tor vanishing.
The coordinating and assigned research agents developed the argument for Yin; the [independent whole review](../audits/reviews/Yin_R_A0304_v1.md#whole-proof-finding) supports the exact statement below.

## Statement

Let \(P\) be a torsion-free compact three-adic analytic pro-three group.
Let \(V\le P\) be a finitely generated abstract subgroup, and let \(H\le V\) satisfy
\[
                            V\cap\overline H^{\,P}=H,             \tag{1}
\]
where the closure is taken in the given compact topology of \(P\).
Form the double with identical edge embeddings,
\[
                                  G=V*_H V.                     \tag{2}
\]
Then \(G\) is torsion-free and satisfies the complex-coefficient strong Atiyah conjecture.
Precisely, for all \(m,n\ge1\) and \(A\in M_{m,n}(\mathbb CG)\), acting by left convolution,
\[
       (\operatorname{Tr}_n\otimes\tau_G)(p_{\ker A})
                         \in\{0,1,\ldots,n\},
       \qquad \operatorname{Tr}_n(I_n)=n.                        \tag{3}
\]

More explicitly, there are torsion-free compact three-adic analytic pro-three groups \(E_l\) and homomorphisms \(\eta_l:G\to E_l\) such that every nonidentity element of \(G\) survives under every sufficiently large \(\eta_l\).
Each image group \(\eta_l(G)\), regarded as a discrete group, has complex strong Atiyah and is sofic.
For the images \(A_l\) of any fixed finite complex matrix,
\[
                       \operatorname{rk}_G(A)
                          =\lim_l\operatorname{rk}_{\eta_l(G)}(A_l),
                                                                    \tag{4}
\]
and the ranks on the right are eventually equal to the integer on the left.

The hypothesis holds for
\[
 V=\Gamma(3)=\ker(\mathrm{SL}_3(\mathbb Z)\to\mathrm{SL}_3(\mathbb F_3)),
 \qquad H=\langle I+3E_{12}\rangle,
 \qquad P=I+3M_3(\mathbb Z_3).                                   \tag{5}
\]
Consequently (3) covers every finite complex matrix over the original congruence double in (5).

The conclusion is restricted to the doubles (2) satisfying (1).
It does not cover arbitrary two different vertex groups, arbitrary edge embeddings, or all torsion-free groups.
Neither universal-localization injectivity nor the cyclic-edge Tor conjecture is asserted.

## Argument

### Finite quotients distinguish the necessary cosets

A compact finite-dimensional three-adic analytic group is second countable: compactness reduces its analytic charts to a finite cover, and each chart has a countable base.
Since \(P\) is pro-three, choose a decreasing cofinal sequence \(P_l\) of open normal subgroups with trivial intersection.
One obtains such a sequence by refining a countable identity-neighborhood base by open normal subgroups and taking their successive finite intersections.
Set
\[
 Q_l=P/P_l,\qquad q_l:P\to Q_l,\qquad H_l=q_l(H).                 \tag{6}
\]
Every \(Q_l\) is a finite three-group.

For \(v\in V\setminus H\), condition (1) gives \(v\notin\overline H^{\,P}\).
An open coset neighborhood \(vP_l\) misses that closed subgroup at some level.
Hence
\[
                         q_l(v)\notin H_l                       \tag{7}
\]
at that level and at every larger level.
The image of \(\overline H^{\,P}\) in the finite group \(Q_l\) equals \(q_l(H)\), so replacing the closure by \(H_l\) is legitimate.

More generally, any finite set of distinct cosets \(v_iH\), including the base coset \(H\) if needed, remains distinct in \(Q_l/H_l\) for all sufficiently large \(l\).
For each pair use (7) on \(v_j^{-1}v_i\notin H\), and take the maximum of the finitely many levels.
This is the only relative-closedness input.

### An explicit coset model of a double

Let \(A\) be any group and \(B\le A\).
Write \(\Omega=A/B\), with left action on cosets \(aB\).
Let \(F_\Omega\) be the free group on \(x_\omega\) for \(\omega\ne B\), and put \(x_B=1\).
Define
\[
                  \alpha_a(x_\omega)=x_{aB}^{-1}x_{a\omega}.     \tag{8}
\]
These prescriptions give an action of \(A\) by automorphisms.
Indeed
\[
 \alpha_a\alpha_b(x_\omega)
   =(x_{aB}^{-1}x_{abB})^{-1}(x_{aB}^{-1}x_{ab\omega})
   =x_{abB}^{-1}x_{ab\omega},
\]
and \(\alpha_1\) is the identity.
Thus \(\alpha_{a^{-1}}\) is the inverse of \(\alpha_a\).

There is an exact isomorphism
\[
                            A*_B A\cong F_\Omega\rtimes_\alpha A. \tag{9}
\]
The two vertex homomorphisms on the right are
\[
                  a_1\longmapsto(1,a),\qquad
                  a_2\longmapsto(x_{aB},a).                     \tag{10}
\]
The second is a homomorphism because \(x_{aB}\alpha_a(x_{bB})=x_{abB}\), and both agree on \(B\).
They therefore induce a homomorphism from the amalgam.

For its inverse send \(a\) in the semidirect factor to \(a_1\), and send \(x_{aB}\) to \(a_2a_1^{-1}\).
This is independent of the representative \(aB\), because replacing \(a\) by \(ah\), \(h\in B\), inserts \(h_2h_1^{-1}=1\).
The covariance relation follows from
\[
 (a_2a_1^{-1})^{-1}\bigl((ab)_2(ab)_1^{-1}\bigr)
                  =a_1(b_2b_1^{-1})a_1^{-1}.                    \tag{11}
\]
Thus it defines a homomorphism on the semidirect product.
The two homomorphisms are inverse on both vertex groups and on the free generators, proving (9).
This proves the free-kernel description directly, rather than assuming that a finite quotient preserves a presentation with additional relations.

Apply (9) first to \(V,H\):
\[
                              G\cong F_{V/H}\rtimes V.           \tag{12}
\]
Since \(V\le P\) is torsion-free and a free group is torsion-free, this extension is torsion-free.
Indeed a finite-order element projects to the identity in \(V\) and then belongs to the free kernel.

### Free groups of every finite rank embed in a fixed three-adic group

Put \(K=I+3M_2(\mathbb Z_3)\).
The two matrices
\[
 u=\begin{pmatrix}1&3\\0&1\end{pmatrix},
 \qquad v=\begin{pmatrix}1&0\\3&1\end{pmatrix}
\]
freely generate a group of rank two.
For a direct proof use their actions on \(\mathbb P^1(\mathbb R)\), with
\[
 U=\{z:|z|>1\}\cup\{\infty\},\qquad W=\{z:|z|<1\}.
\]
For every nonzero integer \(n\),
\[
 u^n(W)\subset U,\qquad v^n(U)\subset W,
\]
because \(u^n(z)=z+3n\), \(v^n(z)=z/(3nz+1)\), and \(v^n(\infty)=1/(3n)\).
A reduced alternating word whose first and last blocks are powers of the same generator sends the other domain into its disjoint domain.
Every other alternating word is conjugate to such a word by a nonzero power of its first generator, chosen to avoid cancellation of its first block.
Pure powers are visibly nonidentity.
Thus all nonempty reduced words act nontrivially.

This is the standard two-domain ping-pong argument; see [Mor15, Exercise 4.9#4](https://deductivepress.ca/IntroArithGrps-FINAL.pdf#page=92), printed p. 76 / PDF p. 92.
The parameter-three inequalities and the conjugation argument above are supplied directly.
The resulting integer matrices also give a faithful representation over \(\mathbb Q_3\), since a nonzero integer entry cannot become zero under \(\mathbb Z\hookrightarrow\mathbb Z_3\).

For every \(m\ge1\), the conjugates \(u^iv u^{-i}\), \(1\le i\le m\), freely generate a subgroup of rank \(m\).
After combining adjacent powers with the same index, their expansion has nonzero intermediate powers \(u^{i_{j+1}-i_j}\) and is a nonempty reduced word in \(u,v\).
Hence every finite-rank free group embeds in \(K\).
The rank-zero case is the trivial group.

The group \(K\) is torsion-free, compact, three-adic analytic and pro-three.
For clarity, these assertions hold for every \(K_d=I+3M_d(\mathbb Z_3)\).
It is a compact open subset of \(\mathrm{GL}_d(\mathbb Q_3)\), with analytic multiplication and inversion.
The congruence quotients are iterated extensions of additive matrix groups over \(\mathbb F_3\), and their kernels have trivial intersection.
For \(g=I+3^jC\ne I\), with \(j\ge1\) and \(C\not\equiv0\pmod3\),
\[
              g^3-I=3^{j+1}(C+3^jC^2+3^{2j-1}C^3).
\]
Cubing raises the minimum valuation of the entries of \(g-I\) by exactly one.
Taking a positive power prime to three leaves that valuation unchanged.
No positive power of \(g\) is the identity, proving torsion-freeness.

### A finite coset model lifts to the original ambient group

For (6), set \(\Omega_l=Q_l/H_l\), and let \(L_l=F_{\Omega_l}\).
This is a free group of finite rank \(|Q_l:H_l|-1\).
Let \(\alpha^{(l)}\) be the action of \(Q_l\) on \(L_l\) from (8), and let \(P\) act through \(q_l\).

The coset map \(V/H\to Q_l/H_l\) induces a free-group homomorphism
\[
                  \pi_l:F_{V/H}\to L_l,\qquad
                  x_{vH}\longmapsto x_{q_l(v)H_l}.               \tag{13}
\]
It is well defined, including at the base coset, and is equivariant:
\[
                       \pi_l\alpha_v
                           =\alpha^{(l)}_{q_l(v)}\pi_l.          \tag{14}
\]
This follows by applying (8) to each generator.
Consequently
\[
             \Theta_l:F_{V/H}\rtimes V\longrightarrow L_l\rtimes P,
                       \qquad (f,v)\longmapsto(\pi_l(f),v)       \tag{15}
\]
is a homomorphism.
Equivalently, on the original double its vertex maps are
\[
                    v_1\longmapsto(1,v),\qquad
                    v_2\longmapsto(x_{q_l(v)H_l},v).             \tag{16}
\]
They agree on every edge element \(h\in H\).
Thus the construction retains the actual \(P\)-coordinate of the vertex, rather than replacing that vertex by a finite group.

### Equivariant embedding in a torsion-free analytic pro-three group

Choose a faithful homomorphism \(\psi_l:L_l\to K\), using the preceding free-group construction.
For \(f\in L_l\), define
\[
 \rho_l(f)=
   \bigl(\psi_l(\alpha^{(l)}_{r^{-1}}(f))\bigr)_{r\in Q_l}
                                  \in K^{Q_l}.                  \tag{17}
\]
The identity-coordinate proves injectivity.
Let \(Q_l\) act on \(K^{Q_l}\) by
\[
                            (q\cdot z)_r=z_{q^{-1}r}.
\]
Then
\[
 \rho_l(\alpha^{(l)}_q(f))_r
 =\psi_l(\alpha^{(l)}_{r^{-1}q}(f))
 =\rho_l(f)_{q^{-1}r}.                                         \tag{18}
\]
This proves exact equivariance, including the inverse order.

Define
\[
                              E_l=K^{Q_l}\rtimes_{q_l}P.         \tag{19}
\]
Equivariance gives an injective homomorphism
\[
       L_l\rtimes_{q_l}P\hookrightarrow E_l,\qquad
                         (f,p)\longmapsto(\rho_l(f),p).          \tag{20}
\]
Its injectivity uses the second coordinate and then injectivity of \(\rho_l\).

The manifold of \(E_l\) is the finite product \(K^{Q_l}\times P\), which is compact.
The action on \(K^{Q_l}\) is locally constant in \(p\), since it factors through finite \(Q_l\), so multiplication and inversion are analytic in these product charts.
For \(j\ge1\) and \(h\ge l\), put \(K_j=I+3^jM_2(\mathbb Z_3)\).
The normal subgroup \(K_j^{Q_l}\rtimes P_h\) has quotient
\[
                              (K/K_j)^{Q_l}\rtimes(P/P_h).       \tag{21}
\]
The action is well defined because \(P_h\subset P_l\), and these quotients are finite three-groups.
Their kernels have trivial intersection.
Thus \(E_l\) is a three-adic analytic pro-three group.

If \((z,p)\in E_l\) has finite order, then \(p\) has finite order in the torsion-free group \(P\), so \(p=1\).
Every coordinate of \(z\) then has finite order in the torsion-free group \(K\), so \(z=1\).
This proves torsion-freeness of the entire group \(E_l\).
No general finite-index ascent of the Atiyah conjecture is used.

### Every nonidentity element survives all sufficiently large levels

Let \(\eta_l\) be (15) followed by (20), under the isomorphism (12).
Take a nonidentity \((f,v)\in F_{V/H}\rtimes V\).
If \(v\ne1\), its unchanged \(P\)-coordinate detects it for every \(l\).
If \(v=1\), write \(f\ne1\) as a reduced word in its finitely many free basis elements.
By the finite-coset consequence of (7), at all sufficiently large levels those cosets have distinct nonbase images in \(Q_l/H_l\).
The image \(\pi_l(f)\) is then the same nonempty reduced free word on distinct generators.
It is nonidentity, and injectivity in (20) gives \(\eta_l(f,1)\ne1\).

This proves the claimed tail separation for arbitrary elements of the original double.
In particular it covers every finite set of nonidentity elements at one sufficiently large common level.
The free-kernel description accounts for arbitrary vertex syllables, without assuming that separately separating syllables would suffice after multiplying their images.

### From discrete image groups to all complex regular ranks

The accepted [JZ19 analytic pro-p corollary](../audits/literature/JZ19/Yin_U001.md#torsion-free-p-adic-analytic-pro-p-groups), journal Corollary 1.2(4), printed p. 468 / PDF p. 5, applies to the underlying discrete group of \(E_l\).
Its subgroup convention applies to \(G_l=\eta_l(G)\), with finite-subgroup least common multiple one on both sides.
Thus each \(G_l\) has complex strong Atiyah.
The finite quotients (21) separate its elements, so \(G_l\) is residually finite and therefore sofic.
For this last implication, any finite set of nonidentity marked words survives in one finite quotient, whose regular action gives the corresponding exact finite local model.

Choose a finite marking of \(G\), obtained from a finite marking of \(V\) in its two vertex copies.
The homomorphisms \(\eta_l\) preserve all relations, and the previous paragraph about tail separation preserves every nonidentity marked word at all sufficiently large levels.
Consequently the marked groups \(G_l\) converge to \(G\).
[JZ19, Corollary 1.4](../audits/literature/JZ19/Yin_U001.md#rank-and-approximation-definitions), journal printed p. 470 / PDF p. 7, applies because all \(G_l\) are sofic.
It gives (4) for every fixed finite complex word matrix.

The complex coefficients remain unchanged when passing from \(A\) to \(A_l\).
Only the group elements are mapped; there is no scalar-field embedding from \(\mathbb C\) to \(\mathbb Q_3\).
The ranks in (4) belong to the complex group von Neumann algebras of the discrete groups \(G_l\), not to their finite three-adic matrix representations.
All belong to the fixed finite set \(\{0,\ldots,\min(m,n)\}\).
Their convergent sequence is therefore eventually constant at an integer.
This proves (3), with kernel dimension \(n-\operatorname{rk}_G(A)\).
The source's right-regular convention agrees with the Task's left-convolution convention by inverse-letter transpose, preserving the unnormalized trace.

### The original congruence double

For (5), the preceding calculation verifies every topological and torsion hypothesis on \(P=K_3\).
The inclusion \(\mathbb Z\hookrightarrow\mathbb Z_3\) embeds \(V\) in \(P\).
The group \(\mathrm{SL}_3(\mathbb Z)\) is generated by its finitely many elementary matrices with off-diagonal entry \(1\) or \(-1\), by integer row reduction.
The subgroup \(V\) has finite index, and hence is finitely generated by the usual finite-transversal rewriting.
This checks the finite-generation hypothesis in the statement.

Put \(b=I+3E_{12}\).
Since
\[
                               b^m=I+3mE_{12},
\]
the closure of \(H\) in \(P\) is \(\{I+3tE_{12}:t\in\mathbb Z_3\}\).
An element of this closure that belongs to \(V\) has integer entries.
Its off-diagonal entry is an integer divisible by three, so it equals \(3m\) for an integer \(m\).
Thus \(V\cap\overline H^{\,P}=H\), proving (1).

One may take \(P_l=I+3^lM_3(\mathbb Z_3)\) in this instance.
For any \(v\in V\setminus H\), some entry other than the possible \((1,2)\) entry differs from the identity by a nonzero integer.
That difference is nonzero modulo \(3^l\) for every sufficiently large \(l\), which directly verifies (7).
All original vertex elements and all matrix coefficients are included.

## Source and limitation boundary

The two external rank inputs are JZ19, Corollaries 1.2(4) and 1.4, at the exact journal passages and conventions specified above.
Their established statements are accepted with the proof-inspection limits and local corrections retained in the source unit.
The finite-coset semidirect model, equivariant embedding, properties of \(E_l\), relative-closedness test and integer-rank conclusion are proved here.
Mor15 supplies attribution for the elementary ping-pong principle; its parameter-three application and all finite-rank free embeddings are explicitly derived.

The proof supplies no general universal-localization identification or exact Tor equation.
It applies to a double with a common ambient group and the relative-closedness hypothesis.
It does not replace the original Task's all-torsion-free-group quantifier by this group class, nor assert completion of A0001.

## Assessment history

### Decision candidate

| Field | Value |
| --- | --- |
| date | 2026-12-02T06:47 |
| status | open |
| reason | The complete relative-closedness, free-kernel, equivariant analytic-overgroup and marked-rank argument awaits independent whole-proof inspection, including the actual congruence-double instance. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Doubles of finitely generated subgroups of torsion-free compact analytic pro-three groups over relatively closed subgroups, their separating image sequence, all complex matrix ranks, and the explicit congruence double. |
| argument | [Argument](#argument) | Every group map and inverse, finite coset distinction, same-prime free embedding, equivariance, analytic/pro-three/torsion checks, tail separation and complex regular-rank passage. |
| dependency | [JZ19 exact source unit](../audits/literature/JZ19/Yin_U001.md#jz19-u001) | Journal Corollary 1.2(4), printed p. 468, with discrete-group and torsion-free subgroup conventions, and Corollary 1.4, printed p. 470, for complex marked-rank convergence through sofic groups. |

### Decision reviewed-analytic-doubles

| Field | Value |
| --- | --- |
| date | 2026-12-02T06:56 |
| status | proved |
| reason | Independent whole-proof inspection verifies the separating analytic image groups and the complex regular-rank passage, including all matrices over the actual congruence double, relative to the two precisely checked JZ19 inputs. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The entire relatively closed analytic-double class, tail separation, eventual integer ranks and the explicit congruence double. |
| argument | [Argument](#argument) | Whole free-kernel, equivariant analytic-overgroup, finite-coset separation and marked-rank argument, including every hypothesis of the actual instance. |
| dependency | [JZ19 exact source unit](../audits/literature/JZ19/Yin_U001.md#jz19-u001) | Journal Corollary 1.2(4), printed p. 468, with discrete-group and torsion-free subgroup conventions, and Corollary 1.4, printed p. 470, for arbitrary complex matrices through sofic marked groups. |
| review | [Independent whole finding](../audits/reviews/Yin_R_A0304_v1.md#whole-proof-finding) | Complete statement, argument, actual source dependency and scope boundaries; no new foundational audit of the accepted external theorems. |

## Current assessment

[Selected decision](#decision-reviewed-analytic-doubles)
