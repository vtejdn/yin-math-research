---
author: Yin
---

# A single pair of matrices on a finite power of the incidence group

This argument for [A0008](../tasks/Yin_T_A0008_v2.md#contract) and [S40](../strategies/Yin_S_A0040.md#current-question) was developed on 15 December 2026 UTC.
A delegated researcher for Yin found a bound using conditioning of projective states and a method for prescribing the ideal of the defect.
The main researcher replaced approximate independence by disjoint blocks of coordinates, averaging over scalar multiples in the local groups, and explicit split inclusions.
This gives a direct proof with no passage to states or limit of ranks.

## Statement

Use the [finite incidence data of C644](Yin_C_A0644_v1.md#statement) for distinct primes \(p,\ell\), with \(\ell\) odd.
Take any **nontrivial** quotient \(G\) of the presented group \(N\), allowing \(G=N\).
All references to \(K_v=C_\ell^2\), to its incident lines \(L_f=C_\ell\) and to their elements in \(G\) use the specified maps, without an injectivity requirement.
Write \(g_f\) for the image of a fixed generator of \(L_f\).
In particular these \(g_f\) generate \(G\).
Recall that the matrices \(W_v\) over a finite field of characteristic \(p\) have size \(m\), sum \(I_m\), sum zero on every \(f\) and ranks \(r_v\).
Put
\[
  d=|F|,\quad T=\sum_v r_v,\quad
  \lambda_f=(\ell-1)\sum_{v\in f}r_v,\quad
  B_0=m\ell^2-T>0,\quad W=\sum_f\lambda_f=(\ell^2-1)T .
\]
Here \(T\ge m\ge1\) and \(d\ge\ell+1\).
Assume
\[
                 \sum_v\frac{r_v}{|\psi(K_v)|}<m
                \quad\text{for every nontrivial image of }G
                  \text{ under }\psi.                                    \tag{1}
\]
For \(Z\subseteq F\) write \(\lambda(Z)=\sum_{f\in Z}\lambda_f\).
Choose an integer \(M\ge1\) such that whenever \(\lambda(Z)\ge B_0\), each \(g_f\) is a product of at most \(M\) conjugates of powers of the \(g_z\), \(z\in Z\).
Such \(M\) exists precisely under (1).

Set
\[
             r=4W d^2 M,\qquad
             a=1+dr(1+\lceil\log_2 d\rceil).
                                                                         \tag{2}
\]
Write \(I_0=\ker(\mathbb F_p G\to\mathbb F_p)\) for the augmentation ideal.
There exist \(s\ge1\) and \(A,B\in M_s(\mathbb F_p[G^a])\) with
\[
          AB=I_s,\qquad
          \bigl(\text{entries of }I_s-BA\bigr)=I_0^{\otimes_{\mathbb F_p} a}
                    \quad\text{as two-sided ideals}.                      \tag{3}
\]
In particular \(\mathbb F_p[G^a]\) is not stably finite.
Under any homomorphism \(\xi:G^a\to L\), this pair still violates the reverse identity if and only if every coordinate group has nontrivial image.
It works on the same power of every nontrivial quotient of \(G\), including an infinite finitely generated simple quotient.

This concerns direct powers of the initial group, without any further overgroup in the construction of the pair.
It gives no failure on a single copy and does not assume that the identity case of (1) suffices for the other images.

## Argument

### Word length and the incidence inequality

For a map \(\psi\) let \(Z_\psi=\{f:\psi(g_f)=1\}\).
By [C644 (5)](Yin_C_A0644_v1.md#application-to-incidence-groups-and-their-quotients), the strict comparison is exactly \(\lambda(Z_\psi)<B_0\).
Thus (1) forces every \(Z\) of weight at least \(B_0\) to generate \(G\) normally, by quotienting by the corresponding normal closure.
There are finitely many sets and generators.
Conversely the word representations in the statement rule out a nontrivial image killing such a set.
If adding every line at a vertex where two distinct incident lines have already been selected reaches all lines within \(h\) simultaneous steps for each such \(Z\), one may use \(M=2^h\).
Every element in a vertex group is a product of two elements on the two different lines before mapping into \(G\).
Induction for all elements on every added line gives this bound, also after mapping to \(G\).

Work over a finite field \(k\) containing the coefficients of the \(W_v\) and all \(\ell\)-th roots of unity, inside \(\overline{\mathbb F}_p\).
For \(f\in F\) write
\[
       P_f=\ell^{-1}\sum_{j=0}^{\ell-1}g_f^j,\quad S_f=1-P_f,\quad
       E=\bigoplus_f S_f kG .
\]
In the group algebra of \(N\) let \(P_v=\ell^{-2}\sum_{g\in K_v}g\) with the canonical images used in the sum.
We have a split inclusion
\[
                    (kN)^m\ \longrightarrow\
               \bigoplus_v (P_v kN)^{\oplus r_v}.                          \tag{4}
\]
Indeed [the incidence identity of C644](Yin_C_A0644_v1.md#application-to-incidence-groups-and-their-quotients) factors \(I_m\) through the diagonal idempotent on the right, and including this idempotent in both maps gives the splitting.
It remains split under every unital ring map, by applying the map to the matrices.

### Conventions on split inclusions

Use images of finite matrix idempotents on columns over \(k[G^j]\) as projective right modules, with addition by direct sum.
Write \([P]\) for the image of \(P\) up to isomorphism and use \([E]\) also for a module.
The free module of rank one in the indicated degree is denoted by \(\mathbf 1\).
All expressions will be finite sums with nonnegative rational coefficients.
Write \(X\preceq Y\) if after multiplying both sides by some common positive integer which clears their denominators, the module for the left side admits a split inclusion into that for the right side.
Write \(X\simeq Y\) if there is an isomorphism after such multiplication.
These relations are transitive by passing to common multiples.
They are preserved by addition, nonnegative rational scaling, permutation of group coordinates and external tensor product with any such expression in disjoint coordinates.
For the tensor assertion take tensor products of the splitting maps over \(k\).
In particular we may average comparisons over any finite set.
We will not cancel a common summand.
Let \(\operatorname{Av}_j\) denote averaging over all permutations of \(j\) coordinates.
We always use an external product with \(\mathbf 1\) to extend an expression to unused coordinates.

### Exact averaging over all scalar maps

For \(\alpha\in\mathbb F_\ell^r\) there is a homomorphism \(N\to G^r\) restricting on each \(K_v\) to
\[
                      g\longmapsto (g^{\alpha_i})_{i=1}^r .
\]
The rule is a homomorphism on each abelian vertex group and agrees on each identified cyclic group.
It need not factor through \(G\).
Use \(P_v(\alpha)\) for the image of the averaging idempotent.
In degree \(r\),
\[
 \frac{\ell^2}{\ell^r}\sum_\alpha [P_v(\alpha)]
        \simeq \mathbf 1+(\ell-1)\sum_{f\ni v}[P_f^{\boxtimes r}].           \tag{5}
\]
To see this first work in \(k[K_v^r]\) before the map to the group algebra of \(G^r\).
Split the unit into the character idempotents for the \(r\) factors by geometric summation.
Identify the character group of \(K_v\) with a two-dimensional vector space over \(\mathbb F_\ell\) by fixing a primitive \(\ell\)-th root.
At an \(r\)-tuple of characters \(\chi_i\), the idempotent on the left before averaging has value one exactly when \(\sum_i\alpha_i\chi_i=0\).
If the span has dimension \(b\), the fraction of these \(\alpha\) is \(\ell^{-b}\).
On the right the number of incident lines killed by every character is \((\ell^{2-b}-1)/(\ell-1)\), by counting nonzero elements of the common annihilator.
The multiplicities therefore agree after clearing denominators **as integers**, independently of the characteristic of \(k\).
Applying the prescribed ring map to the resulting isomorphism proves (5), even for collapsed local groups.

Apply (4) along these maps and use (5).
This gives
\[
          m\ell^2\mathbf 1\preceq
                   T\mathbf 1+\sum_f\lambda_f[P_f^{\boxtimes r}].           \tag{6}
\]
Put \(b=dr\), use \(b\) coordinates divided into disjoint blocks of \(r\), one block for each \(f\), and let \(D_f\) be \(P_f^{\boxtimes r}\) in its own block, extended by identities.
After extending (6) to \(b\) coordinates and averaging by \(\operatorname{Av}_b\), we may place each term in its own block on the right, since each prescribed placement has the same permutation average.
The \(D_f\) commute.
Use the pairwise orthogonal idempotents indexed by subsets and the sum over those of large weight
\[
           D_Z=\prod_{f\in Z}D_f\prod_{f\notin Z}(1-D_f),\qquad
           D_*=\sum_{Z:\lambda(Z)\ge B_0}D_Z .
\]
They give \(\sum_Z D_Z=1\) and \(D_f=\sum_{Z\ni f}D_Z\).
For every \(Z\) of weight less than \(B_0\), the integer weight is at most \(B_0-1\).
For the rest it is at most \(W\).
Termwise split inclusions on these orthogonal summands give
\[
    \sum_f\lambda_f[D_f]\simeq\sum_Z\lambda(Z)[D_Z]
       \preceq (B_0-1)\mathbf 1+W[D_*].
\]
Consequently, with \(C=m\ell^2-1\),
\[
               (C+1)\mathbf 1\preceq C\mathbf 1+ W\operatorname{Av}_b[D_*].
                                                                         \tag{7}
\]

### The extra coordinate

In degree \(b+1\) put
\[
       X=\operatorname{Av}_{b+1}(\mathbf 1\boxtimes [E]),\qquad
       Y=\operatorname{Av}_{b+1}([D_*]\boxtimes [E]),
\]
using \(b\) coordinates in the first factor.
We claim that
\[
                      Y\preceq \frac{d^2 M}{r+1}\mathbf 1 .                \tag{8}
\]
For each \(Z\) with \(\lambda(Z)\ge B_0\) the word bound gives
\[
             [S_f]\preceq M\sum_{z\in Z}[S_z]\quad\text{for each }f .
\]
Indeed \(g_f-1\) is a sum of at most \(M\) terms \(aS_z c\) by expanding the word minus one and using \(S_z(g_z^j-1)=g_z^j-1\).
Also \(S_f\in(g_f-1)kG\) by telescoping the average.
This factors \(S_f\) through the indicated diagonal idempotent, giving the split inclusion.
Summing over \(f\), tensoring on the left by the respective \([D_Z]\), and summing over these \(Z\) gives
\[
          [D_*]\boxtimes [E]\preceq
                        dM\sum_{z\in F}[D_z]\boxtimes [S_z],
\]
since the sum of the selected \(D_Z\) containing \(z\) is a subidempotent of \(D_z\).
Here \(D_z\) denotes the block indexed by the single label \(z\), with no condition on the other blocks.
For each fixed \(z\), within its \(r\) positions and the extra position we have \(r\) copies of \(P_z\) and one of \(S_z\).
The \(r+1\) idempotents obtained by moving \(S_z\) among those positions are pairwise orthogonal because \(P_zS_z=S_zP_z=0\).
Their sum splits into the unit.
All have the same full permutation average, so each averaged term is bounded by \(\mathbf 1/(r+1)\).
This proves (8).

Tensor (7) with \([E]\) in the extra position and average over all \(b+1\) positions.
Averaging the first \(b\) positions before the full average does not change it.
Thus
\[
                      (C+1)X\preceq C X+W Y .
\]
Using the same \(C\) copies on the right at each step gives
\((C+j)X\preceq C X+j W Y\) for every \(j\ge1\), by induction.
Dropping the left \(C X\) and using \(X\preceq d\mathbf 1\), (8) and \(j=4Cd\) yields
\[
            X\preceq\left(\frac{Cd}{j}+\frac{W d^2 M}{r+1}\right)\mathbf 1
                      \preceq \tfrac12\mathbf 1 .                         \tag{9}
\]
This is a statement about split maps, with no assumption that the projective monoid is cancellative.

### Passing to the full tensor ideal

In degree \(a\) of (2) put
\[
                  Z_i=\operatorname{Av}_a\left([E^{\boxtimes i}]
                         \boxtimes\mathbf 1\right)
                    \quad(0\le i\le a),
\]
with \(Z_0=\mathbf 1\) and no padding needed at \(a\).
For \(1\le i\le a-b\), tensor (9) with \(i-1\) further copies of \(E\) and pad by free modules.
Averaging over all positions gives \(Z_i\preceq Z_{i-1}/2\) by transitivity of coordinate permutations on the chosen placements.
For the remaining \(b\) indices use \(Z_i\preceq d Z_{i-1}\).
Since the final module is unchanged up to isomorphism by all permutations,
\[
           [E^{\boxtimes a}]\simeq Z_a\preceq
             2^{-(a-b)}d^b\mathbf 1\preceq\tfrac12\mathbf 1 .              \tag{10}
\]

Write \(R=k[G^a]\), \(P=(\bigoplus_f S_f)^{\boxtimes a}\), \(U=PR^{d^a}\) and \(I=(\ker(kG\to k))^{\otimes_k a}\).
The diagonal entries of \(P\) generate \(I\) as a right ideal.
Indeed \(S_f kG=(g_f-1)kG\), and these ideals sum to the augmentation ideal because \(xy-1=(x-1)y+(y-1)\) and the \(g_f\) generate \(G\).
Take tensor products of these descriptions.
In particular \(U=UI\) by idempotence of \(P\), and summing the coordinates gives a surjection \(U\to I\).

By the definition of \(\preceq\), (10) supplies a split inclusion \(U^{\oplus 2i}\to R^i\) for some \(i\ge1\).
Its image lies in \(I^{\oplus i}\) since \(U=UI\).
Lift through \(U^{\oplus i}\twoheadrightarrow I^{\oplus i}\) by projectivity of the source.
The retraction to \(U^{\oplus 2i}\) is obtained by composing that surjection, the inclusion into \(R^i\) and the original retraction.
This gives a split inclusion \(U^{\oplus 2i}\to U^{\oplus i}\), as in the lifting step of [C650](Yin_C_A0650_v1.md#a-state-with-a-lower-bound).

Use only the first \(i\) input copies of this split inclusion.
This gives a split injection of \(U^{\oplus i}\) into itself whose left inverse is obtained by projecting the full retraction onto the first \(i\) copies.
The kernel of this left inverse contains a direct summand isomorphic to \(U\), from the next input copy.
Adjoin a projective complement to \(U^{\oplus i}\), acting by the identity there, to obtain an injection \(B\) and its left inverse \(A\) on a finite free module.
The defect \(I_s-BA\) projects onto a summand of \(U^{\oplus i}\) containing \(U\) as a summand, with \(s\) temporarily the free size over \(R\).
A split inclusion of the image of an idempotent \(P_1\) into that of \(P_2\) gives \(P_1=XP_2Y\) by writing the maps on the ambient free modules.
Applying this in both directions of the two indicated inclusions proves that the ideal of entries of the defect equals \(I\).

All matrices of the construction and the two split comparison maps use coefficients in a single finite extension of \(\mathbb F_p\).
Represent this field by multiplication matrices in a basis over \(\mathbb F_p\).
The resulting pair has the required identity and its defect still factors through a sum of copies of \(P\) and conversely dominates \(P\), since \(P\) is already defined over \(\mathbb F_p\) and becomes a direct sum of copies up to permutations.
This proves (3) in the enlarged size.

### Which homomorphisms preserve the failure

If \(\xi\) kills a coordinate group, it kills the indicated tensor ideal.
Conversely all nontrivial quotients of \(G\) fail the integral determinant bound by [C644](Yin_C_A0644_v1.md#statement) and hypothesis (1).
There is also a direct reason for the exclusion of nontrivial finite quotients.
If \(G\to B'\) were such a quotient then \(G^a\to (B')^a\) would carry \(I_0^{\otimes a}\) onto the nonzero tensor power of the augmentation ideal of \(\mathbb F_p B'\).
This contradicts (3), since multiplication over a finite dimensional group algebra acts faithfully on a finite dimensional vector space and one-sided inverses of square matrices are two-sided there.
Equivalently, a square integral matrix over a finite group acts by an ordinary integer matrix in the regular representation, and the product of its nonzero squared singular values is the absolute value of a nonzero integer coefficient of the characteristic polynomial of its transpose times itself.
The normalized omitted-zero logarithm is consequently nonnegative.
Every abelian quotient of \(G\) is finite since the group is generated by finitely many elements of order dividing \(\ell\).
Thus if every coordinate image \(H_j\) is nontrivial, choose \(y_j\in H_j\) outside its center.
These coordinate images commute elementwise with each other.
The subset products of the \(y_j\) are distinct, since an equality between two different subset products would place some \(y_j\) in the group generated by the other coordinate images, which centralizes \(H_j\).
Hence \(\prod_j(y_j-1)\) is a nonzero image of an element of \(I_0^{\otimes a}\).
By (3) at least one entry of the defect survives.

In particular \(G\) has an infinite finitely generated simple quotient with the same finite power failure.
To see existence directly, enumerate the elements of \(G\).
Starting at the trivial subgroup, at each step include the next element and take the normal closure together with the preceding subgroup if that closure is proper, and otherwise keep the subgroup unchanged.
The increasing union is proper by finite generation and is maximal among proper normal subgroups by construction.
Its quotient is infinite by the finite quotient exclusion.

### Sources and limits

The [presentation in JZ26, p. 8](../literature/pdf/JZ26.pdf#page=8) is used through the specified colimit, and the same prime field reduction by multiplication matrices occurs in [Proposition 2.3, pp. 4–5](../literature/pdf/JZ26.pdf#page=4).
For the integer coefficient argument over finite groups compare [Elek and Szabó, Lemma 6.4](../audits/literature/ES05/Yin_U001.md#es05-u001).
[The scalar pair after adjoining more groups](Yin_C_A0648_v1.md#statement) concerns a different group.
The proof here needs no common conjugating elements in \(G\), and it does not bound the matrix size uniformly or settle stable finiteness for arbitrary incidence data.

## Current assessment

[Selected decision](#decision-reviewed-split-inclusions)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-15T16:34 |
| status | open |
| reason | The argument uses a separate block for each line and the orthogonality obtained by moving a single complementary idempotent. Split maps, the finite exponent and persistence in arbitrary images await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All nontrivial quotients with the strict hypothesis on further images, the word bound, explicit exponent and one defect ideal for all image tests. |
| argument | [Argument](#argument) | Exact averaging, rational comparisons realized by common amplification, disjoint placements, the lift and the equivalence in the image assertion. |
| dependency | [C644](Yin_C_A0644_v1.md#application-to-incidence-groups-and-their-quotients) | Incidence identity, killed weight and determinant failure under the indicated strict inequality. |
| support | [C650](Yin_C_A0650_v1.md#a-state-with-a-lower-bound) | Reusing a common summand and lifting through an ideal, both argued directly. |
| support | [JZ26, p. 8](../literature/pdf/JZ26.pdf#page=8) | Colimit presentation for the scalar maps into the powers of a quotient. |
| support | [JZ26, Proposition 2.3](../literature/pdf/JZ26.pdf#page=4) | Reduction to the prime field. |
| support | [Elek and Szabó, Lemma 6.4](../audits/literature/ES05/Yin_U001.md#es05-u001) | Characteristic polynomial coefficient on a finite group. |

### Decision reviewed-split-inclusions

| Field | Value |
| --- | --- |
| date | 2026-12-15T16:39 |
| status | proved |
| reason | The independent review verifies the integer multiplicities, the use of disjoint blocks, the repeated split comparisons without cancellation, and the same ideal and pair for all maps on the indicated power. The comparison for every nontrivial image is a hypothesis. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All nontrivial quotients with the strict hypothesis on further images, the word bound, explicit exponent and one defect ideal for all image tests. |
| argument | [Argument](#argument) | Exact averaging, rational comparisons realized by common amplification, disjoint placements, the lift and the equivalence in the image assertion. |
| dependency | [C644](Yin_C_A0644_v1.md#application-to-incidence-groups-and-their-quotients) | Incidence identity, killed weight and determinant failure under the indicated strict inequality. |
| support | [C650](Yin_C_A0650_v1.md#a-state-with-a-lower-bound) | Reusing a common summand and lifting through an ideal, both argued directly. |
| support | [JZ26, p. 8](../literature/pdf/JZ26.pdf#page=8) | Colimit presentation for the scalar maps into the powers of a quotient. |
| support | [JZ26, Proposition 2.3](../literature/pdf/JZ26.pdf#page=4) | Reduction to the prime field. |
| support | [Elek and Szabó, Lemma 6.4](../audits/literature/ES05/Yin_U001.md#es05-u001) | Characteristic polynomial coefficient on a finite group. |
| support | [JZ26, Proposition 2.2](../literature/pdf/JZ26.pdf#page=3) | Criterion using a noninjective surjective endomorphism of a finitely generated projective and adjoining its complement. |
| support | [JZ26, Corollary 3.7](../literature/pdf/JZ26.pdf#page=15) | Left module surjection for the special incidence data with ranks at most one. |
| support | [JZ26, proof of Lemma 3.8](../literature/pdf/JZ26.pdf#page=17) | Character idempotents of the local elementary abelian group. |
| review | [R603](../audits/reviews/Yin_R_A0603_v1.md#finding) | Independent assessment of the whole conditional theorem, the integral comparisons, the explicit degree and the defect ideal under arbitrary homomorphisms. |
