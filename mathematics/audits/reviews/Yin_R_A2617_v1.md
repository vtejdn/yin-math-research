---
author: Yin
---
# Uniform logarithmic integrals for graph lifts

## Finding

At 2026-12-31T00:17 UTC an isolated agent independent of proof development checked the whole statement and argument of C2635 v1, including its applications and effective bounds.
The initial inputs were the fixed mathematics and contract listed below, the specified source passages and applicable rules.
The reviewer received no development discussion, author defense or prior findings.
The argument establishes (1)–(3) with the stated quantifiers.

At each real center, the forest and matching arguments of C2634 give a simple null line on each tree and a generically surjective boundary matrix \(D\).
A generic kernel vector of \(B'\) would therefore extend to the full matrix by solving \(Du=-Lv\) with \(v\) zero on the tree complements, contrary to the generic support.
The rank comparison gives the common summed atom \(d=m-r\).
For the center estimate, compression to a generically nonsingular maximal principal minor preserves the positive singular mass and decreases the upper tails.
Indeed, projection of its singular subspace above \(t>0\) onto the full singular subspace above \(t\) is injective, since on the former subspace the full operator expands every nonzero vector by a factor greater than \(t\).
This gives the required direction of the omitted-zero bound, including rank zero.

The two factors \(P_\delta\) contribute \(-d\log|\delta|\) to the scaled logarithm.
For each fixed nonzero \(\delta\), bounding \(\eta P_\delta^2\) between two positive scalar multiples of \(\eta I\) gives the same limiting trace logarithm by monotonicity.
The unitary polar factor of an injective square operator in a finite algebra thus suffices for (5) without a spectral gap.

For either sign the Schur complement \(\sigma DD^*\) is generically invertible.
Every effective edge has a separate boundary variable, disjoint from the tree variables and those of \(B'\).
The complementary constant determinant and triangular inverse construction of C2634 applies separately to the two graph blocks, even for dependent unitary words.
The perturbed matrix acquires at worst a simple pole, so \(zF_\delta(z)\) is analytic throughout the disk.
In the original coordinates the transported null projection has entries \(h_i\overline{h_j}W_iW_j^*\).
After the common root segment cancels, these paths use only untwisted tree edges.
Hence every term in the trace moments on the circle follows a closed walk whose phase is one whenever its trace can be nonzero.
This proves (7) for the scaled matrix.

The subharmonicity calculation of C512 uses only analyticity, cyclicity and strict positivity after regularization.
Choosing \(s\) first controls the perturbation there by \(O_s(\sqrt{|\delta|})\) uniformly over all lifts.
The singular lower bound \(s/(2A)\) and constant boundary values give \(n\log(s/(2A))\) for every regularization.
The decreasing limit gives finiteness before (5) is invoked.
Taking the smaller radius covers both signs, also when the forest or boundary is empty.

The constant Laurent coefficient has leading term \((-\lambda)^n\), so only finitely many common atoms occur.
Removing the center atom cancels exactly the term in (2), and the remaining positive part costs at most \(n\log(2K)\) on the compact energy interval.
Dropping other atoms can only decrease the negative part.
A finite subcover gives (1), with the empty graph immediate.
The midpoint estimate gives (3) regardless of endpoint inclusion.
Haar integration kills every unbalanced word, so the conclusions extend to the averaged measure with its own atoms removed where specified.
This gives neither a uniform tail decay rate nor control of each exceptional specialization.

For algebraic data the finitely many coefficient roots, local basis choices and inverse bounds require only algebraic computations and finite polynomial expansions.
Halving gives rational radii.
On the compact remainder, endpoints and critical points suffice to bound the nonvanishing squared moduli below, including isolated endpoints.
Two equal voltage labels on distinct directed edges of one ordered pair would yield an unbalanced identity walk, also for opposite directions of a loop.
An identity loop is excluded by a walk of length one.
Thus collection preserves the absolute coefficient sum, leaving finitely many integral weighted graphs at fixed order and coefficient bound.
This restricted application leaves the general and torsion-free questions of A0006 v2 outside the conclusion.

The source comparison agrees with [BLT26, arXiv v1](../../literature/pdf/BLT26--arxiv-v1.pdf#page=2), pp. 1–2, 5–6 and 9.
The voltage rule \(x\mapsto xg_e\) becomes left convolution after inversion, and factorization through the maximal abelian cover forces zero signed counts on closed lifts.
Definition 2.11 divides the summed trace by \(n\).
For any two such covers the common atoms cancel and the absolute difference of remaining interval masses is at most the larger mass, giving \(C/n\) with exponent one.
Theorem 1.1 compares a cover with the maximal abelian cover with parameters allowed to depend on the deck group.
Only the conventions and comparison were checked, with no use or audit of that theorem's proof.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2635 statement](../../claims/Yin_C_A2635_v1.md#statement) | All quantifiers, both logarithms, interval comparisons, averaging and computability. |
| [Finding](#finding) | [C2635 argument](../../claims/Yin_C_A2635_v1.md#argument) | Whole proof, including both signs, uniform estimates, limiting steps and applications. |
| [Finding](#finding) | [C2634 statement](../../claims/Yin_C_A2634_v1.md#statement) | Graph model, trace condition, rank, logarithm, vertex inverse and cover conventions. |
| [Finding](#finding) | [C2634 argument](../../claims/Yin_C_A2634_v1.md#argument) | Forest support, boundary rank, trace derivative, constant determinant and vertex constructions, principal compression and closed lifts as used here. |
| [Finding](#finding) | [C512 trace calculation](../../claims/Yin_C_A0512_v1.md#removing-edges-by-a-phase-comparison) | Regularized trace differentiation and subharmonicity for analytic matrices in a finite tracial algebra. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Summed trace, integral coefficient norm and extent of the restricted application only. |
