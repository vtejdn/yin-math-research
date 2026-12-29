---
author: Yin
---

# Independent review of uniform spectral sampling over subgroups

## Finding

At 2026-12-29T02:55 UTC I independently checked for Yin the entire statement and argument of [C2229 v1, initial decision](../../claims/Yin_C_A2229_v1.md#decision-initial).
I was a separate agent outside proof development.
I received the fixed proposal and checked its cited mathematical inputs and the relevant question scopes without prior findings or proposer discussion.
The proof passes, with \(q\) the integer count of allowed extra generators and invertibility in the sharpness example understood as operator invertibility.

The two diagonal letter matrices preserve unitarity, and the middle letters eliminate every cross term in each diagonal trace.
The outer letters locate the Fourier support in the prescribed double translates.
Thus compression to \(K\) retains entries only inside the orbit classes, and a stabilizer is trivial throughout a class if it is trivial at one vertex.
The classes and marking depend only on \(K\) and the fixed letters.

For each marked index the derivation value has dense range since an invariant vector for translation by its nonidentity stabilizer element is constant on infinite orbits and hence zero.
With unmarked roots set to zero the other selected values are independent free variables, disjoint from the marked ones.
The resulting dense map factors through at most \(q\) copies of \(\ell^2H\) even if the extra generators lie outside \(K\), since a single word for each selected element gives the second matrix by the product rule.
The second matrix therefore has dense range, so polar decomposition equates its final trace \(d_K\) with its initial trace of at most \(q\).
In the alternative case the changes of the nonroot free generators are invertible since they fix the roots.
An intervening nonempty reduced word in the unmarked choices survives projection killing \(P\) and uses no marked letters.
Consecutive marked powers at distinct indices cannot cancel either, and infinite order keeps each combined nonzero power nontrivial.
This proves the free subgroup test even when the stabilizers themselves have no free pairs.

An unmarked block of size \(s\) has scalar diagonal \(cI\), so the columns of its positive square root each have norm \(\sqrt c\).
The resulting upper bound \(scI\) and the scalar chord estimate charge at most \((s-1)c\) to its positive excess.
A marked block costs at most its full trace \(sc\).
The total negative excess equals the positive one by trace preservation, so the estimate applies to every positive contraction without commutation.
Only marked indices and unmarked classes of size at least two can contribute, giving at most \(2d_K\) exceptions and exact scalar expectation for \(q=0\).
This also covers \(c=0\).
For \(s=q+1\) the indicated column of letters divided by \(\sqrt s\) is an isometry, with range projection over the indicated subgroup of trace one.
The first input coordinate gives excess \(q/M\) on this projection and is selected by the eigenvalue \(2M\) after conjugation and scaling.
The example even has a rational group-ring inverse, with no integral inverse needed.

Each expanded output entry uses each padded coefficient once with a sign, yielding the claimed \(M^2\) bound.
Right cosets preserve the summed law, padding contributes zero logarithm, and scaling adds \(\log M\) on precisely \(M-\nu_G(A)\) units of mass.
Conjugation transports all the spectral tests, including the zero projection.
Free products here preserve torsion-freeness by cyclic reduction and add only finitely many generators to a presentation.

In [C2210's graph](../../claims/Yin_C_A2210_v1.md#an-exact-example-for-every-square-matrix) only the lower left block contributes at positive heights.
Squaring its coefficient removes the sign and gives the stated function of \(|B|\), zero on the kernel even at \(j=1\).
Cyclicity puts \(W_j\) against this square, so the estimate holds separately for each choice.
For \(h_j\ne1\) in \(H\), the contraction \((1-h_j)(1-h_j)^*/4\) has trace \(M/2\) and belongs to the matrix algebra over the cyclic subgroup.
This gives \(2\pm4/M\) after rescaling, with strictly positive lower factor for \(M\ge4\).
The trace margin gives a lower factor \(\delta\) and admits the identity at \(q=0\).
These pointwise comparisons survive nonnegative summation and infima, including infinite loss.
In the exact logarithmic identity the regular rank is at most \(M\) and the positive correction is bounded by \(2M\log(1+\|B\|_{\ell^1}^2)\).
With \(M\) fixed by input size this gives both directions for individual and uniform bounds in the stated torsion-free classes.

Nonintegral nullity gives nonintegral rank by subtraction from the input width.
[C1396 (1)](../../claims/Yin_C_A1396_v1.md#statement) with trivial finite kernel therefore applies in both stated ranges, with [C2090 (1)](../../claims/Yin_C_A2090_v1.md#statement) used only for universal deletion.
At \(t=\log(ML)\) the resulting mass falls in \((0,1/L]\) after scaling.
On this set the lower bound for \(T^{2L}\) tends to one, and injectivity ensures zero mass at the endpoint \(T=1\) excluded by the geometric series.
Boundedness excludes \(T=-1\).
This gives (5) with one witness per exponent and constants independent of all height choices.

The three cited project results supply the substantive inputs at the stated interfaces.
I found no missing source input in this argument.
I did not re-audit their underlying proofs or external sources, or assess completion of any Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2229_v1.md#statement) | Both subgroup conditions, sharpness, integral realization, height comparisons, equivalences and conditional tail. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2229_v1.md#argument) | Whole proof including both class counts, block costs, extremizer, scaling and the three input interfaces. |
| [Finding](#finding) | [C2210](../../claims/Yin_C_A2210_v1.md#decision-reviewed-logarithmic-crossing) | Graph coefficients, exact logarithmic identity and endpoint restriction in the geometric tail. |
| [Finding](#finding) | [C1396](../../claims/Yin_C_A1396_v1.md#decision-reviewed-endpoint-circuits) | Trivial finite kernel, injectivity, exponent and group ranges in (1). |
| [Finding](#finding) | [C2090](../../claims/Yin_C_A2090_v1.md#decision-reviewed-universal-deletion) | Equivalence of the two unrestricted universal failures. |
