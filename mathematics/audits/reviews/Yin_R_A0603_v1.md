---
author: Yin
---

# Independent review of a matrix pair on a direct power of an incidence group quotient

## Finding

At 2026-12-15T16:37 UTC I found the full [statement](../../claims/Yin_C_A0652_v1.md#statement) of C652 v1 proved by its [argument](../../claims/Yin_C_A0652_v1.md#argument) in Git blob `f2420b0a0dd0797849ba06151e8cc70997821038`.
I was an independent agent for Yin with no role in developing the proof.
In an isolated context I first checked the fixed candidate against the [A0008 v2 contract](../../tasks/Yin_T_A0008_v2.md#contract), the required upstream mathematics and the relevant source passages.
I received no proposer discussion, defense or earlier review conclusion on this candidate.
Only after forming initial findings did I consult the upstream reviews below.
The result excludes the specified quotients as examples satisfying stable finiteness on every finite power.
It leaves the single copy and the general converse open and makes no Task completion decision.

### Incidence data and the word bound

For \(\psi\) on \(G\), use the composite \(N\twoheadrightarrow G\to\psi(G)\) in [C644, (4)–(5)](../../claims/Yin_C_A0644_v1.md#application-to-incidence-groups-and-their-quotients).
If \(c_v\) incident lines have trivial image, the local kernel has \(1+(\ell-1)c_v\) elements, since the nonidentity elements on the original lines are disjoint.
Thus \(\ell^2(m-\sum_v r_v/|\psi(K_v)|)=B_0-\lambda(Z_\psi)\), also for a trivial local image.
Every set of weight at least \(B_0\) must normally generate \(G\), since a proper normal closure gives a nontrivial quotient killing that set.
Conversely the word representations kill every generator in any image killing such a set.
All lines together generate every vertex group, hence generate \(G\).
Finiteness of the families gives a common \(M\), and the optional bound \(2^h\) follows by inducting on all elements of each newly reached line using the two spanning lines before taking images.
Rank subadditivity gives \(T\ge m\), and counting the \(\ell+1\) lines at each vertex gives \(W=(\ell^2-1)T\) and \(d\ge\ell+1\).

Summing the matrix equations on lines forces \(\ell+1=0\) in the coefficient field.
The line partition pushed forward with multiplicities therefore gives \(\sum_v W_vP_v=I_m\) even without local injectivity.
Factoring each \(W_v\) through \(r_v\) columns, with zero ranks omitted, gives the section and retraction in (4) after compression by the diagonal idempotent.
Their matrix equations survive every scalar map from \(N\) used here, since the powers agree on the shared cyclic groups and are homomorphisms on the abelian vertex groups.
No scalar map on \(G\) itself is required.

For the determinant assertion I checked the same incidence inputs against [R595](Yin_R_A0595_v1.md#the-two-witnesses-and-the-threshold) and the [elimination in C464](../../claims/Yin_C_A0464_v1.md#integral-elimination) with [R406](Yin_R_A0406_v1.md#comparison-and-eigenvalue).
The source projection has trace \(\sum_v r_v/|\psi(K_v)|\) by equal fibres, and the target has trace \(m\).
For \(k\ge1\) with \(p^k\equiv1\bmod\ell^2\), the logarithm is their strictly negative difference times \(k[\mathbb F_q:\mathbb F_p]\log p\), where \(\mathbb F_q\) contains the matrix coefficients.
I reuse the reviewed bounded multiplicativity for the invertible block elimination with summed matrix trace.
No existence theorem for special incidence graphs is needed.

### Finite comparisons

The relations between rational sums use finite direct sums after a common amplification.
Taking common multiples preserves composition and addition, and tensoring the maps and their retractions in disjoint coordinates preserves their products.
In (5) the map from the \(r\) scalar parameters to the character span has rank \(b'\in\{0,1,2\}\).
The multiplicity after averaging and multiplying by \(\ell^2\) is \(\ell^{2-b'}\), exactly one plus \(\ell-1\) times the number of lines in the common annihilator.
These are multiplicities of character summands before passage to \(G^r\), so coincidence or collapse of their images causes no problem.
No division by a permutation count in the coefficient field occurs.

After averaging (6), moving each individual term to its prescribed block just reindexes that term's permutation sum.
One may therefore decompose the commuting block idempotents before applying the common average.
The coefficient of \(D_Z\) is \(\lambda(Z)\), bounded by \(B_0-1\) below threshold and by \(W\) otherwise.
This proves (7) since \(T+B_0-1=C\).

The equality \(S_f kG=(g_f-1)kG\) follows from \(S_f(g_f-1)=g_f-1\) and telescoping the average.
Expanding a word minus one gives at most \(M\) terms through the \(S_z\), so \(S_f\) factors through \(M\) copies of the diagonal sum on \(Z\).
Compressing by the idempotents turns this into a split inclusion.
For each fixed \(z\), the selected \(D_Z\) with \(z\in Z\) sum to a subidempotent of \(D_z\).
Summing over \(f\) thus costs \(dM\) for each of the \(d\) blocks.
The \(r+1\) placements of \(S_z\) against \(r\) copies of \(P_z\) are pairwise orthogonal and have equal permutation averages, proving (8).

The full average absorbs the preceding average on the first \(b\) coordinates.
Reusing the \(CX\) on the right in each iteration and restricting the source to \(jX\) gives \(jX\preceq Cd\mathbf1+jWY\) without cancellation.
For \(j=4Cd\) the first cost per copy is \(1/4\), and \(Wd^2M/(r+1)<1/4\).
The comparison for \(Z_i\) uses \(b+i\) positions through \(i=a-b\), with all placements equally represented after averaging.
The last \(b\) steps cost at most \(d\) each.
Since \(a-b=1+b\lceil\log_2d\rceil\), (10) follows with the stated power.

### The ideal and all image tests

The right ideals generated by the \(S_f\) sum to the augmentation ideal by expansion on words.
Tensoring gives the right ideal \(I\) generated by the diagonal entries of \(P\), nonzero since \(G\ne1\) and tensoring is over a field.
The columns of \(P\) lie in \(U\), so \(P^2=P\) gives \(U=UI\), and summing coordinates maps \(U\) onto \(I\).
After amplification the split map from \(2i\) copies of \(U\) to \(R^i\) lands in \(I^{\oplus i}\).
Projectivity lifts it to \(U^{\oplus i}\), and composing the surjection, inclusion and old retraction splits the lift.
This agrees with the [local lifting argument of C650](../../claims/Yin_C_A0650_v1.md#a-state-with-a-lower-bound) checked in [R601](Yin_R_A0601_v1.md#projective-states).
No state existence result enters.

The first \(i\) copies give a split self-injection, and the next copy splits inside the kernel of its left inverse by the corresponding component of the full retraction.
Extending both maps by the identity on a complement makes the defect image a summand of \(U^{\oplus i}\) containing \(U\) as a summand.
The associated matrix factorizations give both inclusions of entry ideals.
Restriction of scalars preserves the factorizations and replaces \(P\) by copies of its prime-field matrix up to permutation, giving exactly \(I_0^{\otimes a}\).

A nontrivial finite quotient taken in every coordinate would preserve a nonzero tensor power of its augmentation ideal, impossible for matrices acting faithfully in finite dimension.
For a finite group \(B'\) let \(c\) be the lowest nonzero coefficient of the characteristic polynomial of the Gram matrix in the regular representation.
The omitted-zero logarithm is \(\log|c|/(2|B'|)\ge0\), including the empty product one.
Every abelian image is finite by the generating orders, so every nontrivial coordinate image has a noncentral element.
An equality of two distinct subset products would express one such element using only the other coordinate groups, all of which centralize its own group.
Thus the product of the differences from one survives even in characteristic two, forcing a surviving defect entry.
Killing any coordinate annihilates the entire tensor ideal.
Finally, finite generation keeps the increasing union of proper normal subgroups proper, and each excluded element generates the whole group normally together with the union by its rejection step.
The resulting simple quotient is infinite and finitely generated.

### Source scope

I checked [JZ26 v1, p. 8](../../literature/pdf/JZ26.pdf#page=8) for the presentation and [Proposition 3.2, pp. 10–11](../../literature/pdf/JZ26.pdf#page=10) for the line calculation, whose use without injectivity is justified above.
[Corollary 3.7, p. 15](../../literature/pdf/JZ26.pdf#page=15) gives the left-module surjection for the special rank-at-most-one data.
The proof of [Lemma 3.8, p. 17](../../literature/pdf/JZ26.pdf#page=17) gives the orthogonal character decomposition of the local unit using \(R_\chi\).
The general right-module splitting and the scalar count in (5) are proved locally.
[Propositions 2.2–2.3, pp. 3–5](../../literature/pdf/JZ26.pdf#page=3) give the projective criterion with the complement construction and the multiplication-matrix reduction.
These additional attributions supplement the candidate, which proves preservation of the specified defect ideal separately.
I checked [Elek and Szabó, v2, Lemma 6.4, p. 18](../../literature/pdf/ES05.pdf#page=18) for the integer coefficient argument with the absolute value as in [the source unit](../literature/ES05/Yin_U001.md#es05-u001).
No approximation theorem or general stable finiteness criterion beyond the checked steps is assumed.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0652_v1.md#statement) | All incidence assumptions, nontrivial images, word bound, exponent, ideal equality, arbitrary homomorphisms and simple quotient. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0652_v1.md#argument) | Whole proof including (4)–(10), propagation, amplification, splitting, prime-field descent, determinant consequence and persistence. |
| [Finding](#finding) | [C644 data](../../claims/Yin_C_A0644_v1.md#statement) | Exact finite input and the first assertion for strict images. |
| [Finding](#finding) | [C644 application](../../claims/Yin_C_A0644_v1.md#application-to-incidence-groups-and-their-quotients) | Line partition, traces with multiplicities, strict threshold and determinant failure via C464. |
| [Finding](#finding) | [C650](../../claims/Yin_C_A0650_v1.md#a-state-with-a-lower-bound) | Repeated common summand and projective lift only. |
| [Finding](#finding) | [JZ26](../../literature/pdf/JZ26.pdf) | Propositions 2.2–2.3, p. 8 presentation, Proposition 3.2, Corollary 3.7 and the local character calculation in Lemma 3.8. |
| [Finding](#finding) | [ES05](../literature/ES05/Yin_U001.md#es05-u001) | Lemma 6.4 for the coefficient of an integral Gram matrix only. |
