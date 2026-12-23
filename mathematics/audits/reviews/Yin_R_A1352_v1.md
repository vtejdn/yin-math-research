---
author: Yin
---
# Injective tests for the omitted-zero logarithmic integral

## Finding

At 2026-12-23T10:36 UTC I independently reviewed the full statement and argument of [C1397 v1 through its initial decision](../../claims/Yin_C_A1397_v1.md#decision-initial) for Yin.
I worked in an isolated agent context outside proof development, with the fixed proposal, its mathematical prerequisites and the applicable rules.
I received no proposer discussion, defense or earlier review of this submission.
I checked the proposal before consulting the relevant findings on its prerequisites.
All three parts hold at their stated scopes.

### Central characters and trace weights

Every finite subgroup lies in \(K\), so the least common multiple of the finite subgroup orders is \(k\).
In the unrestricted case retaining \(K\) with the support preserves this fact and the regular spectral measure.
In the finitely presented case one retains the entire input group.
The conjugation action on \(K\) has kernel \(H\) of index \(q\le k!\), so finite index rewriting applies.
Each group label acts on the \(q\) left cosets by a permutation with one \(H\)-label in each column.
The coefficient sum thus increases by at most \(q\), and the \(q\) diagonal traces of a spectral projection agree by right translation.

Put \(z=|Z|\).
For each factor \(H/\ker\chi\) the power map on its central subgroup of order \(d\) is injective into \(C_k\), since \(d\mid z\mid k\) and the exponent is a unit modulo \(d\).
Thus the kernel used in the product meets each factor trivially.
The quotient by \(C_k\) is a product of copies of \(H/Z\), each embedded in \(G/K\).
Only finite products and quotients by finite normal subgroups are needed, preserving finite presentation when required.
Off \(Z\) each label still lies outside \(C_k\), while on \(Z\) evaluation against \(\lambda\) pulls back along the specified power map.
This proves equality of the normalized traces on all Gram moments, hence of the measures by bounded support.

Restriction to \(C_d\) has \(k/d\) extensions per character.
On the \(ak/d\) selected characters the powers give each generator of the cyclic character subgroup once, proving (3) and equality of the selected nullities.
Inclusion-exclusion gives integrality of \(d p_d\), and summing \(a\) Fourier projections of coefficient sum one gives \(\|p_d\|_1\le a\).
For \(d=1\) this gives \(p_1=1\) and the single trivial character on \(Z\).
The selected fraction \(a/d\ge 1/z\) is sufficient even when several orbits have the same order, since their matrices occur in separate blocks.

### Removing the kernel and estimating the integral

The global rank of a rectangular matrix cut by one central character projection is its normalized rank there divided by \(k\).
The complex rank assumption on \(J_0\) therefore gives integrality at every step.
For a nonzero kernel, two distinct bad choices for the distinguished coefficient with all others fixed would force the corresponding coordinate to vanish on the kernel.
The union bound \(k/(k+1)<1\) works even for repeated choices of coordinate across characters.
Faithfulness gives a positive loss in dimension for a successful row, and its single output bounds this loss by one.
Integrality forces equality, so the common row count is \(j_O\), including zero if the block is already injective.

The spectral space up to \(ku\) contains the kernel of dimension \(j_O\).
Imposing the added rows costs at most this dimension and leaves norm at most \(ku\) on the intersection.
The threshold comparison on the normalized summand now counts only positive singular values by injectivity.
After averaging and summing, \(b_B(k^2u^2)=b_A(ku)\ge q b_T(u)\).
With \(\sum_O a=z\) and \(\sum_O a^2\le kz\), the coefficient estimate including all added rows is
\[
     \|A\|_1\le k^2qzr+(k+k^2)qzn+k^2qzn
              \le (k+2k^2)D(n+r).
\]
There are \(qzn\le Dn\) columns, so squaring the coefficient bound suffices.
This also permits \(T=0\).
In the single pair embedding the two free lists remain free modulo the specified \(C_k\), and the stable letter fixes \(C_k\).
Normal form gives the embedding and torsion-freeness of the quotient, and only finitely many relations are added to a finite presentation.
Here preservation of the center means that the designated \(C_k\) stays central.
No assertion about additional central elements of \(J_0\) is needed.

The substitution \(s=k^2u^2\) up to \(u=1/k\) gives \(L(T)\le L(B)/2+n\log k\), including infinite negative parts.
The positive part for \(B\) is at most \(Dn\log^+\|B\|_1\), giving the stated sign and factor in (1).
Thus a uniform bound transfers with parameters controlled solely by \(k,n,r\).
If the rank lattice fails, [C1396](../../claims/Yin_C_A1396_v1.md#statement), independently checked in [R1351](Yin_R_A1351_v1.md#finding), supplies one injective Gram witness in the required class, retaining finite presentation in that variant.
Its lower tail has divergent logarithmic integral, contradicting either restricted property even at the witness's own size and coefficient sum.

### The universal group

For a fixed word matrix the [polynomials in C466](../../claims/Yin_C_A0466_v1.md#a-rational-logarithm-approximation) vanish at zero and decrease to the logarithm on the positive Gram spectrum.
Consequently each strict upper bound on the integral holds on a finite word neighborhood, also when the integral is \(-\infty\).
Closing the tested relations under normal generation and \(w^m\mapsto w\) for \(m\ge1\) gives a recursively presented torsion-free group mapping onto the original tuple subgroup, preserving all tested inequalities.
It embeds in a finitely presented torsion-free group by C413, hence in any \(U\) as stated.
Assigning one letter per distinct label before substitution controls the coefficient sum even when labels subsequently coincide.
This proves equality of the infima before imposing injectivity.

[A0004](../../tasks/Yin_T_A0004_v2.md#contract) applies to all intermediate rectangular matrices on \(U\).
Each retained column increases the rank by one, and equality of nested closed ranges of equal dimension follows by faithfulness.
Applying the same argument to the adjoint gives an injective square minor \(R\) of the original positive rank.
For any nonzero vector in the spectral space of \(|R|\) above \(u\), the full output under \(T\) on its coordinate inclusion has norm strictly greater than \(u\) times the input norm.
Projection onto the corresponding upper spectral space of \(|T|\) is therefore injective there.
Since the positive masses agree, the positive logarithmic part for \(R\) is at most that for \(T\), while \(L(R)\ge L(T)\).
The identity covers rank zero because \(n,r\ge1\).
This proves (2).

If A0004 fails, the finitely presented group from C1396 at \(k=1\) embeds in \(U\) with the witness's spectral measure unchanged by right cosets.
Thus the uniform equivalence is unconditional, and Gram formation squares the coefficient bound and doubles the integral.
Individual finiteness passes from \(U\) to finitely presented torsion-free groups by actual embeddings, with the same rank failure alternative for the injective test.
The finite word argument for arbitrary torsion-free groups supplies only the infimum comparison.

### Sources and limits

I found no missing source input at the invoked scopes.
I used the recorded [normal form and tree action checks](Yin_R_A0506_v1.md#sources-and-limits), [Chiodo embedding and universality checks](../literature/Chi14/readme.md#yin) and [variational comparison and determinant conventions](Yin_R_A0390_v1.md#sources-and-limits).
I checked the applications of the fixed prerequisites without a new audit of all their proofs or the original external proofs.
This review establishes the reductions and leaves the underlying rank and determinant questions open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1397_v1.md#statement) | Both classes and presentation variants, the rank implications, (1), (2), and the unconditional tests and their limits. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1397_v1.md#argument) | Whole proof including (3), simultaneous rows, coefficient bounds, integration, both rank alternatives and the minor comparison. |
| [Finding](#finding) | [C1396](../../claims/Yin_C_A1396_v1.md#decision-reviewed-endpoint-circuits) | Injective Gram divergence from rank failure in each class and transfer to the universal group. |
| [Finding](#finding) | [C794](../../claims/Yin_C_A0794_v1.md#cyclic-central-extensions) | Finite index rewriting for the centralizer. |
| [Finding](#finding) | [C399 v4](../../claims/Yin_C_A0399_v4.md#coset-matrices-and-finite-index) | Left coset matrices and unnormalized trace scaling. |
| [Finding](#finding) | [C793](../../claims/Yin_C_A0793_v1.md#equal-dimensions-on-an-orbit-of-characters) | Integral orbit multiples, power identifications and normalized character traces. |
| [Finding](#finding) | [C448](../../claims/Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold) | Threshold comparison on each finite tracial summand. |
| [Finding](#finding) | [C1394](../../claims/Yin_C_A1394_v1.md#pairs-of-generators-with-a-shared-center) | Single pair embedding, centrality of the specified subgroup, quotient and presentation. |
| [Finding](#finding) | [C561](../../claims/Yin_C_A0561_v1.md#decision-reviewed-linear-representations) | Finite word neighborhoods and upper semicontinuity with zero omitted. |
| [Finding](#finding) | [C413](../../claims/Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | Recursive torsion-free realizations and the finitely presented universal group. |
| [Finding](#finding) | [C780](../../claims/Yin_C_A0780_v1.md#a-square-submatrix) | Closed range argument underlying the selection of an injective square minor. |
