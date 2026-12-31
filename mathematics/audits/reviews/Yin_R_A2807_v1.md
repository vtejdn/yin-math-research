---
author: Yin
---

# Centralizers of powers and the diagonal filtration

## Finding

On 2026-12-31T21:15 UTC an isolated agent with no role in the proof development independently reviewed the full statement and argument of C2818 v1.
The review used its mathematical text, the mathematical text of C2816 v1, the statement of C2817 v1 as a given input, the indicated pages of Emmanouil and Talelli and the A0006 v2 contract for scope.
No prior findings, development discussion or author defenses were supplied.
The argument establishes the stated splitting, the rank consequences and both sufficient conditions on these inputs.

For a subgroup, inclusion into the restriction of the induced complex and projection to the identity coset are chain maps whose composite is the identity.
The complement of the subgroup is stable under its left and right multiplications.
Induction preserves exactness and projectivity by freeness over the subgroup and retains the period.
A contracting homotopy descends through the two chain maps.
Splitting the cycle sequences is equivalent to contractibility by restricting the homotopy to cycles in one direction and using the resulting direct sum decompositions in the other.

Fix \(H=C_K(z^m)\).
For \(n=mr!\) one has \(Z_n\leq H\leq C_G(z^n)\), with \(Z_n\) central in both groups, so the inclusion induces an injection of quotients.
This uses the hypothesis at \(n\), even when there are more elements centralizing \(z^n\) than centralizing \(z^m\).
Orbit averaging projects \(W\) onto \(V_r\) over \(H\), since any finite list of vectors admits a common period under \(z^n\).
Thus restriction and passage to a summand preserve the ordinary dimension bound.
In C2816 (2), multiplication by \(d=1-z^n\) identifies \(F/P\) with \(Fd/Pd\) because no nonzero finite group sum is fixed by right multiplication by \(z^n\).
The remaining kernel is \(P/Fd\), and both middle terms are projective over the quotient by reduction of splittings.
Splicing at \(V_r\) gives the required exact period two, so the surjection from \(F/Fd\) onto \(V_r\) splits.

For a smooth surjection, averaging a preimage of a \(Z_n\)-fixed vector gives a fixed preimage.
The lift from \(V_r\) over \(H/Z_n\) therefore solves the original smooth lifting problem.
The factorial sequence exhausts all vectors, and averaging retracts \(V_{r+1}\) onto \(V_r\).
It follows that \(W|_H\) is the direct sum of \(V_1\) and projective complements, without any bound on their sizes.

Composition of the conjugation identities after taking common powers multiplies the signed ratios.
In particular \(K_0\) consists exactly of elements centralizing some positive power, and the factorial centralizers form an increasing cover even if \(K_0\) is infinitely generated.
In \(U_j\), a tensor \(w\otimes g\) is fixed by a power centralized by \(g\) and fixing \(w\).
Induction preserves smooth projectivity here by adjunction since restriction preserves smooth surjections.
Every finite sum of tensors can be moved to a stage where each group label is absorbed into the first factor.
This identifies the limit with \(W|_{K_0}\) and detects the entire kernel of multiplication.
The first nonzero coordinate proves injectivity of \(1-\alpha\) on the direct sum.
This gives finite smooth projective dimension on \(K_0\), while restriction gives ordinary dimension at most one, as required by C2817.

The quotient \(K/K_0\) is finitely generated abelian, including the possibility of a sign of order two.
The free abelian resolution followed by induction and averaging gives finite projective dimension for its trivial rational module, also in rank zero.
For the diagonal tensor action the inverse \([K_0g]\otimes v\mapsto vg^{-1}\otimes g\) is independent of the representative by tensor balancing over \(K_0\).
The induced module is smooth by commensurability and projective in the smooth category by the same lifting argument.
Tensoring over the field preserves exactness, and taking direct sums and summands gives smooth projective terms for the whole finite resolution over \(K\).
Thus the second use of C2817 has both dimension hypotheses.

In the permutation module argument finite orbits force commensurability after conjugation.
Normalized fiber sections preserve the image up to isomorphism, and the finitely many supporting representatives together with \(z\) generate a suitable \(K\).
Each coset of \(Z_m\) in \(K\) is fixed by some power of \(z\), so both the source and image over \(K\) are smooth.
Freeness preserves images under induction, and the identity coset summand after restriction gives precisely the ordinary dimension bound needed before induction.
Inducing the lift and projecting back also handles a source summand.
The diagonal embeddings and the successive projections in C2816 use the former local condition only through this splitting step.
Coinvariants preserve the split sums, and any added identity contributes equally to both ranks.
Under a homomorphism the equivalence persists and augmentation is unchanged, so only the rank conclusion is transferred back.
The assertion about positive excess follows by contraposition.

For finite rational cohomological dimension, the diagonal tensor resolution bounds all cycle dimensions for that group, so taking sufficiently many successive kernels makes each cycle projective.
No bound across powers is used.
I checked the hierarchy generated from finite groups by \(\mathrm{LH}\), \(\Phi(\mathbb Q)\) and \(\Phi(\mathbb Q)_{\rm flat}\) in [Emmanouil and Talelli, arXiv v1, pp. 3–4](../../literature/pdf/ET26--arxiv-v1.pdf#page=3), the subgroup argument in [Lemma 2.1, p. 7](../../literature/pdf/ET26--arxiv-v1.pdf#page=7) and the projective implication from [Proposition 2.5, p. 8](../../literature/pdf/ET26--arxiv-v1.pdf#page=8) through [Theorem 2.6 and Corollary 2.7(i), p. 9](../../literature/pdf/ET26--arxiv-v1.pdf#page=9).
Over \(\mathbb Q\) finite subgroup orders are invertible and exact complexes of vector spaces split.
The induced factors are projective, and choosing complements at successor stages and taking unions at limit stages gives a direct sum of these factors.
I accept the corollary for arbitrary projectives over the stated class, passing from left to right modules by inversion.
The references support this use without a torsion-free hypothesis.
I did not re-audit the underlying theorems on cofibrant modules and filtrations, the earlier inputs of C2816 or the proof of C2817.
This review establishes no determinant lower bound or completion of A0006 v2.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2818 statement](../../claims/Yin_C_A2818_v1.md#statement) | All powers, splitting, augmentation, homomorphic images and both sufficient conditions. |
| [Finding](#finding) | [C2818 argument](../../claims/Yin_C_A2818_v1.md#argument) | Whole argument including lifting, induction, the direct limit and external theorem use. |
| [Finding](#finding) | [C2816 statement](../../claims/Yin_C_A2816_v1.md#statement) | Triangular presentation, stabilization and exact conclusion inherited by C2818. |
| [Finding](#finding) | [C2816 argument](../../claims/Yin_C_A2816_v1.md#argument) | Dimension arguments, sequence (2), replacement of the local splitting step and use of the unchanged embedding and filtration arguments. |
| [Finding](#finding) | [C2817 statement](../../claims/Yin_C_A2817_v1.md#statement) | Given smooth projectivity criterion applied to the kernel and to the finitely generated commensurating subgroup. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Comparison of scope only. |
