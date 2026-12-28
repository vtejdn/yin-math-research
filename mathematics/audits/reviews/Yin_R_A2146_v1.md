---
author: Yin
---

# Finite conditional laws, integral determinants and rational steps

## Finding

At 2026-12-28T10:28 UTC I independently reviewed the whole [initial proposal of C2181 v1](../../claims/Yin_C_A2181_v1.md#decision-initial) for Yin.
I worked in a separate context, took no part in development and inspected the fixed statement and argument followed by the necessary dependency texts, without prior review findings or proposer discussion.
The proof passes at its stated scope.

### Stabilization and the product

The first \(d_j\) power sums determine the ordered real tuple continuously, including collisions, by compactness and uniqueness of the multiset.
Clearing the denominators of a rational test symmetrically leaves a nonvanishing denominator on \(S_j\).
Trace preservation gives the earlier marginal, so for each fixed null set, almost every starting point avoids it on all paths of a fixed finite length.
Here the needed null sets are the singletons at zero.

Coefficient deletion stabilizes separately for each power because the initial support is finite.
After stabilization the two conditional moments of the surviving function give zero variance at every spectral point, since the functions are continuous and the operators agree.
Thus each sufficiently small positive starting point outside the exceptional set carries its value down a path ending in \((0,\rho^{n-N}\epsilon]\).
The uniform mass forces zero into \(S_N\).
A nonconstant rational function there takes values different from its value at zero throughout a sufficiently short punctured interval.
The same fixed probability law would then give uniformly positive mass to shrinking punctured neighborhoods with empty intersection.
This proves scalarity, and the argument restarts on every tail.

For \(B=p(X_0)\), all \(E_H(B^h)\) are commuting finite sums.
The degree \(D\) Newton relations and the later recurrence are polynomial identities in those sums and survive augmentation.
On the simultaneous eigenlines this gives exactly \(kD\) roots with multiplicity.
Their uniform moments agree with the coordinate average at \(H\) in the coset representation, including order zero, regardless of the index of \(H\).
The \(Q\overline Q\) test restricts the positive real law to the real zeros of \(Q\), and interpolation on all distinct roots excludes any nonreal root.
For \(b>0\), the bound \(b!P_*^l\in\mathbb Z\) first gives rationality and then excludes every prime in the reduced denominator as \(l\) increases.
The empty product contributes zero logarithm.
Eventual scalarity for the finitely many powers in each \(B^h\) gives moment convergence on a common compact interval.
The truncations take value zero at zero, making the jump upper semicontinuous in the required direction.
They decrease to the omitted logarithm with a common upper bound.
Multiplication by \(k\) restores the summed trace, with no injectivity needed in this implication.

### Applications

The fixed data of C2074 give the required uniform small singular mass, which transfers to \(X_j\) by the displayed norm comparison and normalization by \(k\).
Both signed factors are bounded and injective, so [the multiplicativity used in C2074](../../claims/Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) applies even at logarithm \(-\infty\).
For (9), \(Z\) belongs to the conditioning algebra, so the vanished trace of the compressed positive part gives the lower bound \(sZ\).
The sign preserves \(Z\) and interchanges the ranges of the two complementary idempotents of the involution.
Orthogonality is unnecessary.
On the positive range the estimate \(1-\sqrt{1-t}\le t\) gives the contradictory upper bound \(du_0^2<s\).
Clearing by \(q^2\) preserves the divergence.

In (5) symmetry and spectral mapping cover both square roots, including imaginary roots and the repeated root at zero.
For power \(h\) the even part can use denominator \((Q(t)Q(-t))^h\), nonzero on the spectrum, and its values as a function of \(x=1-t^2\) on \(S_j\) are real.
The bounded word patterns retain the cleared identity and commutator with one witness per pattern.
The stated Bézout identity gives a two-sided inverse in the limit without coefficient control.
Each fixed level eventually precedes the terminal level, so the sign condition persists.
In the short test the commuting selfadjoint even and odd parts have a joint spectrum mapping onto that of \(B,O^2\), and the sign exchanges \(B+O,B-O\).
This verifies membership of both conditional points, including when they coincide.

In (6) symmetry extends the absence of an atom at one to the other endpoint, and support at one supplies positive small mass and unit norm.
The positive branch contracts since \(1-\sqrt{1-x}\le x\).
On the first pair the endpoint projection gives \(\tau((I-T_0^2)p_x)\le Cx^2 F(x)\), precisely C2173 (2) with exponent zero.
Symmetry transfers the resulting divergent logarithm to \(I-T_0^2\).

I checked the cited project inputs at these interfaces and found no missing substantive source input.
This review covers neither the underlying external proofs nor Task completion.
The Gram exclusion requires the specified conditional laws on a tail and leaves unrestricted strings open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2181 initial](../../claims/Yin_C_A2181_v1.md#decision-initial) | Fixed proposal dated 2026-12-28T10:26 UTC. |
| [Finding](#finding) | [C2181 statement](../../claims/Yin_C_A2181_v1.md#statement) | All hypotheses and conclusions, including tails, finite runs and the two-moment test. |
| [Finding](#finding) | [C2181 argument](../../claims/Yin_C_A2181_v1.md#argument) | Whole proof from the conditional moments through the common-law contradiction. |
| [Finding](#finding) | [C2074](../../claims/Yin_C_A2074_v1.md#decision-reviewed-repeated-gram) | Fixed data, extraction, injectivity, signed logarithms and uniform small singular mass. |
| [Finding](#finding) | [C2173](../../claims/Yin_C_A2173_v1.md#decision-reviewed-one-sided-tests) | One-sided divergence test and scope of the polynomial comparison. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) | Bounded injective factors in the logarithmic identity used by C2074. |
