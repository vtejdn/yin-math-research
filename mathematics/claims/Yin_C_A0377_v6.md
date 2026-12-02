---
author: Yin
---

# Single HNN extensions from ambient automorphisms

This version uses the accepted finite-graph theorem on finite portions of the stable-letter kernel, followed by normal cyclic-extension permanence.
It does not assume a compatible homomorphism from the whole HNN group into one compact analytic pro-\(p\) group.
The conclusion is complex strong Atiyah and torsion-freeness; the stronger analytic-image sequence from the earlier versions is not asserted here.
The complete argument and explicit congruence example were independently checked in [R304 v6](../audits/reviews/Yin_R_A0304_v6.md#ambient-automorphism-hnn-finding).

## Statement

Fix a prime \(p\), a torsion-free compact \(p\)-adic analytic pro-\(p\) group \(P\), and a finitely generated abstract subgroup \(A\le P\).
Let \(\sigma\in\operatorname{Aut}(A)\) extend to a continuous automorphism \(\widetilde\sigma\) of \(P\).
Let \(H\le A\) satisfy
\[
                         A\cap\overline H^{\,P}=H.              \tag{H1}
\]
Form the single HNN extension
\[
 \Gamma=\langle A,t\mid t^{-1}ht=\sigma(h)\text{ for every }h\in H\rangle.
                                                                    \tag{H2}
\]
Then \(\Gamma\) is torsion-free and has complex strong Atiyah.
Explicitly, for all \(m,n\ge1\) and \(M\in M_{m,n}(\mathbb C\Gamma)\), acting by left convolution,
\[
 (\operatorname{Tr}_n\otimes\tau_\Gamma)(p_{\ker M})
                 \in\{0,\ldots,n\},\qquad \operatorname{Tr}_n(I_n)=n.
                                                                    \tag{H3}
\]
Equivalently, every such matrix has integer complex regular rank, defined as \(n\) minus this kernel dimension.

The subgroup \(H\) need not be finitely generated or invariant under \(\sigma\).
Continuity of \(\widetilde\sigma\), compactness and the Hausdorff property of \(P\) make it a homeomorphism, so all its positive and negative powers are available.
In particular \(\sigma(H)\), as well as \(H\), is relatively closed in \(A\).
No assumption that \(\widetilde\sigma\) is induced by conjugation by an element of \(P\) is made.

The specified example
\[
 A=\Gamma(3)\le\mathrm{SL}_3(\mathbb Z),\qquad
 b=I+3E_{12},\qquad H=\langle b\rangle,\qquad
 \sigma(a)=DaD^{-1},\quad D=\operatorname{diag}(1,-1,1)           \tag{H4}
\]
therefore gives a torsion-free complex-strong-Atiyah group
\[
                    \Gamma_{\mathrm{inv}}
                       =\langle \Gamma(3),t\mid t^{-1}bt=b^{-1}\rangle.
                                                                    \tag{H5}
\]
The element \(b\) is nonidentity in this group, but every homomorphism from it to a pro-three group kills \(b\).
Thus the analytic tail-separation conclusion at the same prime three cannot be appended to this example.

## Argument

### Finite intervals and the infinite line group

For each \(j\in\mathbb Z\), let \(A_j\) be an abstract copy of \(A\), writing \(a_j\) for the copy of \(a\in A\).
Place these groups at the vertices of the integer line.
The edge from \(j\) to \(j+1\) has an abstract copy of \(H\), with the two inclusions
\[
                   h\longmapsto h_j,\qquad
                   h\longmapsto \sigma(h)_{j+1}.               \tag{H6}
\]
Both are injective.
For \(r\ge0\), let \(B_r\) be the fundamental group of the finite interval on vertices \(-r,\ldots,r\), with precisely these edge maps.
Since its underlying graph is a tree, its presentation consists of its vertex groups and the relations
\[
                         h_j=\sigma(h)_{j+1}
                   \quad(-r\le j<r,\ h\in H).                  \tag{H7}
\]
The vertex groups embed in \(B_r\) by graph-of-groups normal form.

The map \(B_r\to B_{r+1}\) is injective.
Indeed, adjoining the new left endpoint is an amalgam of \(A_{-r-1}\) with \(B_r\), identifying \(h_{-r-1}\) with \(\sigma(h)_{-r}\).
The second map lands in the already embedded vertex \(A_{-r}\), so both edge maps are injective.
Amalgam normal form embeds \(B_r\) in this larger group.
Adjoining the new right endpoint is another amalgam, identifying \(h_r\) with \(\sigma(h)_{r+1}\), and again preserves injectivity.
Its resulting presentation is exactly that of \(B_{r+1}\).
The source inputs are [DW13, v3, Corollary 3.9](../literature/pdf/DW13--arxiv-v3.pdf#page=23) for vertex embeddings and [Example 3.11 and Remark 3.13](../literature/pdf/DW13--arxiv-v3.pdf#page=24), printed/PDF pp. 24--25, for amalgam normal form, at the scopes already used in the accepted finite-graph argument.

We may consequently form an increasing union
\[
                                N=\bigcup_{r\ge0}B_r.           \tag{H8}
\]
It has the infinite presentation with all vertex groups \(A_j\) and all relations
\[
                              h_j=\sigma(h)_{j+1}
                         \quad(j\in\mathbb Z,\ h\in H).         \tag{H9}
\]
To see this directly, a homomorphism out of that presentation is a compatible family of homomorphisms out of all the finite-interval presentations.
By (H8), such families are exactly homomorphisms out of \(N\).
Thus the presentations define the same group, and no additional relations have been imposed on a finite interval.

### The kernel is this line group with the stated orientation

The shift
\[
                              \beta(a_j)=a_{j+1}
\]
preserves all vertex relations and sends each instance of (H9) to the next instance.
The inverse shift does the same, so \(\beta\) is an automorphism of \(N\).
Form \(N\rtimes_\beta\mathbb Z\), with generator \(s\) for the second factor and convention
\[
                s n s^{-1}=\beta(n),\qquad
                (n,k)(m,l)=(n\beta^k(m),k+l).                  \tag{H10}
\]
The assignment \(a\mapsto a_0,\ t\mapsto s\) respects (H2), because
\[
                        s^{-1}h_0s=h_{-1}=\sigma(h)_0.         \tag{H11}
\]
It therefore gives a homomorphism \(\Gamma\to N\rtimes_\beta\mathbb Z\).

In the reverse direction, send
\[
                       a_j\longmapsto t^j a t^{-j}.
\]
The image of (H9) is valid: (H2) says \(h=t\sigma(h)t^{-1}\), and conjugating this equality by \(t^j\) gives
\[
                  t^jht^{-j}=t^{j+1}\sigma(h)t^{-(j+1)}.
\]
Thus this assignment defines \(\rho:N\to\Gamma\).
It satisfies \(\rho(\beta(n))=t\rho(n)t^{-1}\), as is checked on every vertex generator.
Hence
\[
                         (n,k)\longmapsto\rho(n)t^k             \tag{H12}
\]
is a homomorphism \(N\rtimes_\beta\mathbb Z\to\Gamma\).
The two maps are inverse: on \(\Gamma\) they fix \(A,t\); on the semidirect product they fix \(s\) and
\[
                  a_j=s^j a_0s^{-j}
\]
for every \(j\).
Consequently
\[
 \Gamma\cong N\rtimes_\beta\mathbb Z,\qquad
 1\longrightarrow N\longrightarrow\Gamma
       \xrightarrow{\epsilon}\mathbb Z\longrightarrow1,\qquad
                         \epsilon(t)=1,\ \epsilon(A)=0.        \tag{H13}
\]
This proves the kernel identification, its normality and its orientation without an implicit Reidemeister--Schreier calculation.
It also identifies the abstract vertex \(A_j\) with the actual subgroup \(t^jAt^{-j}\) of \(\Gamma\).

### Every finite interval satisfies the accepted analytic hypotheses

For each integer \(j\), define a vertex map
\[
                         \phi_j:A_j\longrightarrow P,\qquad
                         \phi_j(a_j)=\sigma^{-j}(a).            \tag{H14}
\]
It is injective and has image \(A\), because \(\sigma\) is an automorphism of \(A\).
The two images of an edge element in (H6) agree:
\[
                  \sigma^{-j}(h)
                    =\sigma^{-(j+1)}(\sigma(h)).                \tag{H15}
\]
Thus the vertex maps define one homomorphism
\(\phi_r:B_r\to P\) for every finite interval.
This is the whole-group compatibility required by C377 v5 on that finite graph, not merely a collection of separate embeddings.

Both incident edge images in \(P\) at the edge \(j,j+1\) are \(\sigma^{-j}(H)\).
Since \(\widetilde\sigma\) is a homeomorphism, preserves \(A\), and restricts to \(\sigma\), equation (H1) gives
\[
 \begin{split}
 A\cap\overline{\sigma^{-j}(H)}^{\,P}
   &=A\cap\widetilde\sigma^{-j}(\overline H^{\,P})\\
   &=\widetilde\sigma^{-j}(A\cap\overline H^{\,P})
     =\sigma^{-j}(H).
 \end{split}                                                     \tag{H16}
\]
This checks every incidence, for positive and negative \(j\), including endpoints of the finite interval.

The graph is finite and connected, each vertex group is finitely generated, the common ambient group is the given torsion-free compact analytic pro-\(p\) group, and \(\phi_r\) is injective on each vertex.
The [accepted general-prime finite-graph theorem](Yin_C_A0377_v5.md#decision-reviewed-general-prime-finite-graphs) therefore applies to every \(B_r\).
It gives torsion-freeness and complex strong Atiyah for every finite interval.
Only this conclusion is needed below; no compatibility of its separate analytic image sequences as \(r\) varies is assumed.

### The directed union preserves the actual complex regular dimensions

The injective union (H8) is torsion-free: a finite-order element belongs to some \(B_r\), where the same order relation holds and forces it to be the identity.

Let \(M\in M_{m,n}(\mathbb C N)\) be any finite matrix.
Its finite group support is contained in some \(B_r\).
Decompose \(N\) into right cosets \(B_r u\).
Each space \(\ell^2(B_r u)\) is invariant under left convolution by \(\mathbb C B_r\), and the unitary identification
\(\delta_b\mapsto\delta_{bu}\) intertwines the matrix operator on it with the operator over \(B_r\).
The kernel projection is correspondingly the direct sum of those identical kernel projections.
The canonical trace uses the identity vector, lying in the coset \(B_r\), in each column.
Hence
\[
 (\operatorname{Tr}_n\otimes\tau_N)(p_{\ker M})
              =(\operatorname{Tr}_n\otimes\tau_{B_r})(p_{\ker M})
              \in\{0,\ldots,n\}.                               \tag{H17}
\]
There is no averaging over cosets or division by their number.
The complex coefficients are unchanged.
Thus \(N\) satisfies complex strong Atiyah for every finite matrix, even though \(N\) need not be finitely generated.

This is also the subgroup/direct-union mechanism in [Sch00, corrected arXiv v4, Propositions 2.2--2.3](../audits/literature/Sch00/Yin_U001.md#subgroups-and-directed-unions), printed/PDF p. 5.
The direct coset proof above supplies the exact trace identity needed here.
It uses neither soficity nor a limit of numerical ranks to obtain integrality.

### The normal cyclic extension gives the HNN conclusion

We use [Sch00, corrected arXiv v4, Corollary 3.2](../audits/literature/Sch00/Yin_U001.md#normal-torsion-free-elementary-amenable-extensions), printed/PDF p. 8.
Its hypotheses are a torsion-free normal subgroup satisfying strong Atiyah over a coefficient field closed under complex conjugation, and a torsion-free elementary amenable quotient.
Its conclusion is strong Atiyah for the whole extension over the same field.
The source imposes no finite-generation or residual-finiteness assumption in this corollary.

In (H13), \(N\) is the actual normal kernel, it is torsion-free, and (H17) proves strong Atiyah over \(\mathbb C\).
The field \(\mathbb C\) is closed under complex conjugation.
The quotient is the infinite cyclic group, which is torsion-free and elementary amenable.
All hypotheses of the corollary are therefore satisfied, giving complex strong Atiyah for \(\Gamma\).

For completeness, \(\Gamma\) is torsion-free as well: a finite-order element maps to zero in \(\mathbb Z\), hence belongs to \(N\), where it is the identity.
Sch00 Definition 1.2 uses every finite rectangular matrix, the ordinary discrete left-convolution kernel, and the sum of the diagonal coefficient traces.
Its normalization is precisely (H3).
Since the whole group is torsion-free, the additive subgroup generated by reciprocals of finite-subgroup orders is \(\mathbb Z\), proving (H3) with the indicated range.
No assertion about soficity or an analytic separating sequence for the whole \(\Gamma\) is used.

### The congruence inversion example and its separation boundary

Take \(P=I+3M_3(\mathbb Z_3)\) and \(A=\Gamma(3)\).
The torsion-free compact analytic pro-three properties of this \(P\), the injective embedding and finite generation of \(A\), and the relative closedness of \(H=\langle b\rangle\) were checked in [C377 v1's congruence instance](Yin_C_A0377_v1.md#the-original-congruence-double).
For the closure calculation explicitly,
\[
 \overline{\langle b\rangle}^{\,P}
                 =\{I+3zE_{12}:z\in\mathbb Z_3\},
 \qquad
 A\cap\overline{\langle b\rangle}^{\,P}=\langle b\rangle.
\]
The intersection equality follows because an integer matrix in the displayed subgroup has its off-diagonal entry in \(3\mathbb Z\).
The finite-generation input concerns the fixed finite-index principal congruence subgroup of \(\mathrm{SL}_3(\mathbb Z)\).

Conjugation by \(D=\operatorname{diag}(1,-1,1)\) preserves \(A\) and is an automorphism \(\sigma\) of \(A\).
It extends to the continuous involution \(g\mapsto DgD^{-1}\) of \(P\), since conjugation only changes signs of matrix entries and preserves the congruence condition.
It sends \(b\) to \(I-3E_{12}=b^{-1}\).
Thus all hypotheses (H1)--(H2) hold, and the preceding proof applies to (H5).
The embedded vertex copy proves \(b\ne1\) in \(\Gamma_{\mathrm{inv}}\).

There is nonetheless no sequence of homomorphisms from this group into pro-three groups that separates \(b\).
For a homomorphism to a finite three-group, let \(x\) and \(y\) be the images of \(t\) and \(b\).
The relation is \(x^{-1}yx=y^{-1}\).
If \(x\) has order \(3^k\), iterating this relation \(3^k\) times gives
\[
                         y=y^{(-1)^{3^k}}=y^{-1}.
\]
Thus \(y^2=1\), and the odd order of the finite three-group forces \(y=1\).
Every pro-three group is separated by its finite three-group quotients, so every homomorphism into a pro-three group also kills \(b\).
In particular no tail-separating sequence into torsion-free compact three-adic analytic pro-three groups exists for this example.
This obstruction is asserted only at prime three; it is not a conclusion about pro-two groups or all primes.
The proven complex strong Atiyah conclusion is independent of that failed separating-image mechanism.

## Source and limitation boundary

The accepted [C377 v5 decision](Yin_C_A0377_v5.md#decision-reviewed-general-prime-finite-graphs) is applied only to the actual finite interval groups with the whole maps (H14)--(H15) and every closedness check (H16).
The line-group construction, semidirect-product identification, finite-support passage and HNN conclusion are new deductions here.
The whole HNN group is not presumed to satisfy C377 v5's ambient-map hypothesis.
The accepted [C377 v1 decision](Yin_C_A0377_v1.md#decision-reviewed-analytic-doubles) is used only for the existing congruence-instance properties specified above.

The [Sch00 source unit](../audits/literature/Sch00/Yin_U001.md#sch00-u001) accepts the corrected arXiv v4 permanence statements at their exact hypotheses.
The original [Definition 1.2 and coefficient convention](../literature/pdf/Sch00--arxiv-v4.pdf#page=2), [Corollary 3.2](../literature/pdf/Sch00--arxiv-v4.pdf#page=8), and appended errata on PDF pp. 25--26 were read directly for this application.
The errata restrict generalized amenable extensions to ordinary normal amenable extensions.
The exact kernel and quotient in (H13) meet that restriction.
This application is not a new independent full-proof audit of Sch00 or its cited analytic and division-closure inputs.

One stable letter gives the quotient \(\mathbb Z\) used here.
Several stable letters can give a nonabelian free quotient, to which this elementary-amenable permanence input does not apply.
No multiple-stable-letter extension is claimed.
The result does not resolve the [original all-torsion-free-groups contract](../tasks/Yin_T_A0001_v1.md#contract), and establishes no universal-localization or Tor-vanishing assertion.

## Assessment history

### Decision candidate-ambient-automorphism-hnn

| Field | Value |
| --- | --- |
| date | 2026-12-02T09:20 |
| status | open |
| reason | The explicit line-kernel identification, finite-interval theorem applications, complex trace passage, corrected normal-extension input and congruence example are fixed for independent whole-proof review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Single HNN extensions under the specified ambient automorphism and relative closedness, torsion-freeness and all complex matrices, and the congruence inversion example with its prime-three separation obstruction. |
| argument | [Argument](#argument) | Injective finite intervals and their union, both semidirect-product homomorphisms, orientations, finite-graph hypotheses, exact subgroup traces, normal cyclic permanence and the explicit example. |
| dependency | [Accepted general-prime finite graphs](Yin_C_A0377_v5.md#decision-reviewed-general-prime-finite-graphs) | Torsion-freeness and complex strong Atiyah for each specified finite interval after the whole-map and every-incidence hypotheses are checked; no whole-HNN image sequence is inherited. |
| dependency | [Sch00 source unit](../audits/literature/Sch00/Yin_U001.md#sch00-u001) | Corrected v4 Corollary 3.2 with actual normal torsion-free kernel, quotient Z and coefficient field C; Definition 1.2 normalization and Propositions 2.2--2.3's subgroup/direct-union convention. |
| dependency | [Accepted congruence-instance input](Yin_C_A0377_v1.md#decision-reviewed-analytic-doubles) | Only the ambient K3 properties, embedding and finite generation of Gamma(3), and closure of its primitive cyclic unipotent subgroup, for the explicit example. |
| support | [Source and limitation boundary](#source-and-limitation-boundary) | Exact reused graph normal forms and accepted project scopes, directly inspected corrected source conditions, the prime-three obstruction and exclusion of arbitrary free quotients or the universal Task conclusion. |

### Decision reviewed-ambient-automorphism-hnn

| Field | Value |
| --- | --- |
| date | 2026-12-02T09:37 |
| status | proved |
| reason | Independent whole-proof inspection verifies the exact line kernel, every finite-interval application, all complex regular dimensions, corrected normal cyclic permanence and the complete inversion example. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Single HNN extensions under the specified ambient automorphism and relative closedness, torsion-freeness and every finite complex matrix, and the inversion example with its prime-three separation obstruction. |
| argument | [Argument](#argument) | Whole finite-interval and infinite-line construction, both inverse semidirect maps, every incidence check, exact coset traces, normal cyclic extension and explicit example. |
| dependency | [Accepted general-prime finite graphs](Yin_C_A0377_v5.md#decision-reviewed-general-prime-finite-graphs) | Torsion-freeness and complex strong Atiyah for every verified finite interval only; no whole-HNN image sequence is inherited. |
| dependency | [Sch00 source unit](../audits/literature/Sch00/Yin_U001.md#sch00-u001) | Corrected v4 Corollary 3.2 at the actual normal torsion-free kernel over C and quotient Z, with the exact coefficient, normalization and errata boundaries. |
| dependency | [Accepted congruence-instance input](Yin_C_A0377_v1.md#decision-reviewed-analytic-doubles) | Only the ambient size-three congruence properties, faithful finitely generated Gamma(3) vertex and primitive-unipotent closure used in the example. |
| support | [Source and limitation boundary](#source-and-limitation-boundary) | Exact reused graph interfaces, corrected external theorem scope, the prime-three obstruction and exclusion of arbitrary free quotients or the universal Task conclusion. |
| review | [Independent ambient-automorphism HNN finding](../audits/reviews/Yin_R_A0304_v6.md#ambient-automorphism-hnn-finding) | Entire statement and proof, every new interface and example claim, all declared inputs and their actual limits. |

## Current assessment

[Selected decision](#decision-reviewed-ambient-automorphism-hnn)
