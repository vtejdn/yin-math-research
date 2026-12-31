---
author: Yin
---

# Splitting the diagonal filtration by testing centralizers of powers

For [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md), an overgroup may contain a conjugation taking the distinguished element to its square.
The local normal powers used in [C2816](Yin_C_A2816_v1.md#statement) then need not exist.
The signed transfer of [C2817](Yin_C_A2817_v1.md#statement) lets us work just with centralizers.

## Statement

Take the upper triangular matrix \(T\) over \(\mathbb QG\) equivalent after stabilization to the cyclic differences \(1-z_i\) as in C2816, with the \(z_i\) of infinite order.
Replace the local condition there by the following one.

* For each \(z=z_i\) and each \(m\ge1\), every exact two-periodic complex of projective rational right modules over the group
  \[
                          C_G(z^m)/\langle z^m\rangle                     \tag{1}
  \]
  is contractible.

Here \(C_G(z^m)\) denotes the centralizer.
The complex is doubly infinite and there is no restriction on the sizes of the projectives.
Contractible means that the identity is chain homotopic to zero, or equivalently that the sequences of cycles, terms and next cycles split.
Indeed a contracting homotopy restricted to cycles gives sections, and sections give a contracting homotopy by taking the projection onto cycles followed by the section.

Then the full conclusion of C2816 holds.
In particular the rational rank excess at augmentation over the diagonal ranks is zero.
Thus any positive excess would force a noncontractible complex of this kind for at least one group (1).
The implication still holds if the condition and infinite orders are achieved after applying a group homomorphism, **for the rank assertion only**, since the evaluated matrix has the same augmentation.

Sufficient conditions for (1) include finite rational cohomological dimension, or membership in the class \(\overline{\mathfrak F}(\mathbb Q)\) of [Emmanouil and Talelli, arXiv v1 pp. 3–4](../literature/pdf/ET26--arxiv-v1.pdf#page=3).
No dimension bound common to the different powers is required.

## Argument

### Projectivity on the individual centralizers

The condition on exact complexes passes to subgroups.
Inducing a two-periodic complex preserves projectivity and exactness by freeness over the subgroup and preserves its period.
On restriction the original complex is a summand by projection onto the identity coset, so a contraction induces one on the original complex by inclusion and projection.
This is the subgroup argument of [Emmanouil and Talelli, Lemma 2.1](../literature/pdf/ET26--arxiv-v1.pdf#page=7) with the period retained.

Fix \(z\) and a finitely generated subgroup \(K\) of \(\operatorname{Comm}_G\langle z\rangle\) containing \(z\).
Use \(Z_m=\langle z^m\rangle\) and smooth modules as in C2817, meaning that each vector is fixed by some \(Z_m\).
We show that every such \(W\) of ordinary projective dimension at most one over \(\mathbb QK\) is projective among smooth modules over \(K\).
On restriction to a subgroup the ordinary bound persists by freeness.

Take \(H=C_K(z^m)\).
For \(r\ge1\), put \(n=m r!\) and
\[
                               V_r=W^{Z_n}.
\]
It is a summand over \(\mathbb QH\) by averaging each vector over its finite orbit under \(Z_n\), since \(Z_n\) is central in \(H\).
The average is linear by passage to common periods.
Thus \(V_r\) has projective dimension at most one over \(\mathbb QH\).
Apply the construction of [C2816 (2)](Yin_C_A2816_v1.md#projective-dimension-at-one-cyclic-subgroup) with \(1-z^n\) and \(V_r\).
For a free surjection \(F\to V_r\) over \(\mathbb QH\) with projective kernel \(P\), write \(d=1-z^n\).
The sequence
\[
                0\longrightarrow V_r\longrightarrow P/Pd
                 \longrightarrow F/Fd\longrightarrow V_r
                 \longrightarrow0
\]
is exact over the quotient group ring, with first image \(Fd/Pd\).
Its middle terms are projective by reducing free splittings.
Splicing gives a two-periodic exact complex.
The group \(H/Z_n\) is a subgroup of \(C_G(z^n)/Z_n\), so contractibility makes \(V_r\) a projective module over \(\mathbb Q[H/Z_n]\).

This implies projectivity in the smooth category over \(H\).
Indeed for a lifting problem the map from \(V_r\) lands in the \(Z_n\)-fixed space, and the surjection on those fixed spaces is still onto by averaging.
Here smoothness on \(H\) may equally be defined using powers of \(z^m\).
The \(V_r\) exhaust \(W\) and each inclusion splits by the same averaging.
Consequently \(W\) restricted to \(H\) is a direct sum of smooth projectives and hence is smooth projective.

### Recovering the commensurator action

Use the signed exponent homomorphism \(\lambda:K\to\mathbb Q^\times\) of C2817, so that \(c^{-1} z^m c=z^n\) gives \(\lambda(c)=n/m\).
Then
\[
                      K_0=\ker\lambda=\bigcup_{j\ge1}H_j,\qquad
                      H_j=C_K(z^{j!}).
\]
Induce the restrictions of \(W\) from \(H_j\) to \(K_0\).
These induced modules \(U_j=W\otimes_{\mathbb QH_j}\mathbb QK_0\) are smooth projectives.
Indeed any elementary tensor is fixed by a suitable power of \(z\) by commensurability and smoothness before induction, and finite sums use common powers.
For a map out of \(U_j\) restrict a lifting problem to the map \(w\mapsto f(w\otimes1)\) on \(H_j\), lift there, and extend by equivariance.

Let \(\alpha_j:U_j\to U_{j+1}\) be the quotient maps.
Their direct limit is \(W|_{K_0}\) by multiplication, since every finite list of group labels lies in some \(H_j\) and \(w\otimes g=wg\otimes1\) at that stage.
Thus \(W|_{K_0}\) has a smooth projective resolution of length at most one,
\[
               0\longrightarrow\bigoplus_j U_j
                \xrightarrow{1-\alpha}\bigoplus_j U_j
                \longrightarrow W|_{K_0}\longrightarrow0 .
\]
Here \(\alpha\) takes the \(j\)-th summand by \(\alpha_j\) into the next.
Comparison at the first nonzero coordinate proves injectivity and the cokernel imposes the direct limit relations.
Apply C2817 on \(K_0\), retaining the ordinary dimension bound, to conclude smooth projectivity on \(K_0\).

Finally \(K/K_0\) is finitely generated abelian.
It admits a finite length projective resolution of the trivial rational module.
For a finite-index free abelian subgroup take the tensor product of the augmented line resolutions over \(\mathbb Q\), one per generator, and induce to the whole quotient.
The trivial module is a summand of the resulting permutation module by averaging.
Use the summand property in C2816.
Tensor this resolution of the trivial module with \(W\) over \(\mathbb Q\) using the diagonal action of \(K\).
The terms are smooth projectives over \(K\), since a free rank one term tensored in this way is the induction of \(W|_{K_0}\) via
\[
                  w\otimes g\longmapsto [K_0g]\otimes wg .
\]
The inverse uses \(v g^{-1}\otimes g\) on \([K_0g]\otimes v\).
Thus the smooth projective dimension over \(K\) is finite.
C2817 makes \(W\) smooth projective as asserted.

### Applying the lifting property

In the [permutation module step of C2816](Yin_C_A2816_v1.md#finite-sums-of-permutation-modules), separate the conjugacy orbits of the commensurability classes.
As there, pass to finite sums of \(\mathbb Q[Z_m\backslash G]\) for a common \(m\) within each orbit by normalized fiber sums.
The map on these sums is determined by finitely many vectors supported on cosets of representatives in the commensurator.
Take \(K\) generated by \(z\) and these representatives.
Thus the map is induced from a map over \(K\) on sums of \(\mathbb Q[Z_m\backslash K]\), by agreement on the indicated generators.
There is no need to change \(m\) further.

The image before induction is smooth and has ordinary projective dimension at most one over \(\mathbb QK\) whenever the full image has projective dimension at most one over \(\mathbb QG\).
Indeed induction preserves images, and restriction then contains that image before induction as the summand at the identity coset, just as in C2816.
The preceding proof makes it smooth projective.
Hence the map onto it has a section over \(K\).
Inducing the section gives exactly the splitting required in C2816, including the case of a source summand by projection.
The [embeddings of the diagonal cokernels](Yin_C_A2816_v1.md#embedding-the-diagonal-cokernels) and [splitting of the filtration](Yin_C_A2816_v1.md#the-diagonal-filtration) there need no other use of the local hypothesis.
This gives the result, including after applying a homomorphism in the stated scope.

### Sufficient conditions for the groups in (1)

Finite rational cohomological dimension bounds the projective dimensions of all rational group modules by tensoring over the field as in C2816.
A cycle in an exact complex of projectives occurs as an arbitrarily high kernel.
Thus successive dimension decrease makes every cycle projective and the complex splits.

For the other condition I use [Emmanouil and Talelli, Corollary 2.7 (i), arXiv v1 p. 9](../literature/pdf/ET26--arxiv-v1.pdf#page=9) over \(\mathbb Q\).
Use the class with this field in the definition on p. 4, iterating the three operations there from the class of finite groups.
The corollary covers acyclic complexes of arbitrary projectives, hence the spliced complex here, and inversion carries its left module version to right modules.
I accept this input for that sufficient condition.
I inspected the class definition, the subgroup proof, the reduction in [Proposition 2.5](../literature/pdf/ET26--arxiv-v1.pdf#page=8) and the projective implication in Theorem 2.6.
For a rational coefficient field the finite subgroup orders are units and exact complexes of vector spaces split.
The successive quotients in the indicated transfinite filtrations are then projective, so these extensions and their summands are projective.
I did not recheck the cited theorems on cofibrant modules and filtrations behind Proposition 2.5.
The argument under the explicit two-periodic hypothesis is independent of that sufficient condition.

## Current assessment

[Selected decision](#decision-reviewed-centralizer-criterion)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T21:13 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Diagonal splitting from the centralizers of all powers, rank after homomorphisms and two sufficient conditions. |
| argument | [Argument](#argument) | Centralizer fixed spaces, passage through the scaling character, induction of the sections and contractibility. |
| dependency | [C2816](Yin_C_A2816_v1.md#decision-reviewed-filtration-splitting) | First part of the permutation module argument and the diagonal filtration, together with the two-step sequence and projective dimension facts. |
| dependency | [C2817](Yin_C_A2817_v1.md#decision-reviewed-signed-transfer) | Smooth projectivity from finite smooth projective dimension and ordinary dimension at most one. |
| dependency | [ET26](../literature/pdf/ET26--arxiv-v1.pdf#page=9) | Corollary 2.7 (i) in arXiv v1 for the hierarchical sufficient condition only. The subgroup argument on p. 7 is also given here. |

### Decision reviewed-centralizer-criterion

| Field | Value |
| --- | --- |
| date | 2026-12-31T21:16 |
| status | proved |
| reason | I accept the proof. Centralizing a given power implies centralizing each of its factorial multiples. This lets the two-step complex be tested before passing to the union of centralizers. The second application of smooth projectivity uses a finitely generated ratio group. The hypothesis on the exact complexes is distinct from the sufficient condition in ET26. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Diagonal splitting from the centralizers of all powers, rank after homomorphisms and two sufficient conditions. |
| argument | [Argument](#argument) | Centralizer fixed spaces, passage through the scaling character, induction of the sections and contractibility. |
| dependency | [C2816](Yin_C_A2816_v1.md#decision-reviewed-filtration-splitting) | First part of the permutation module argument and the diagonal filtration, together with the two-step sequence and projective dimension facts. |
| dependency | [C2817](Yin_C_A2817_v1.md#decision-reviewed-signed-transfer) | Smooth projectivity from finite smooth projective dimension and ordinary dimension at most one. |
| dependency | [ET26](../literature/pdf/ET26--arxiv-v1.pdf#page=9) | Corollary 2.7 (i) in arXiv v1 for the hierarchical sufficient condition only. The subgroup argument on p. 7 is also given here. |
| review | [R2807](../audits/reviews/Yin_R_A2807_v1.md#finding) | Independent review of the splitting under the centralizer hypothesis, rank after homomorphisms and both sufficient conditions, with the selected pages of ET26. |
