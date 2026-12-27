---
author: Yin
---

# Regular and augmented determinants with bounded supports

## Finding

At 2026-12-27T05:26 UTC I independently checked the full statement and argument of [C2028 v1](../../claims/Yin_C_A2028_v1.md#decision-initial) dated 2026-12-27T05:24, including the singular estimate and the conditional assertion (4).
I was a separate agent outside proof development.
I formed my mathematical judgment from the fixed proof, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the required mathematical inputs before checking the selected dependency decisions and review coverage.
I received no development discussion, author defense or prior verdict on C2028.

The proof establishes (1), (2) and the stated Moore–Penrose bound.
It also establishes (4) conditional on the trace assertion from Ope26h.
The restricted hypotheses leave the general torsion-free questions of A0006 open.

### Residues and global constancy

The projection \(U\pi_+ V\) is idempotent by \(VU=I\), has image in \(z^{-h}E[[z]]\) and fixes \(z^lE[[z]]\) by \(UV=I\).
For \(z^n e\) in the indicated quotient, the term \(V_{-q}e\) survives truncation precisely when \(q\le n\), and \(U_q\) restores degree \(n\).
For \(-h\le q\le l\) there are \(l-q\) such diagonal contributions, including zero at \(q=l\).
Thus the constant term of \(UV\) contributes \(lk\) and the subtracted term is \(\sum_q q\,\mathrm t(V_{-q}U_q)\), the residue with the asserted sign.
The same finite sums commute with augmentation.
For the resulting matrix idempotent, Ope26g leaves only the identity conjugacy class in the diagonal coefficient sum because \(G\) is torsion-free.
This gives equality with the augmented trace even for a nonselfadjoint idempotent, without dividing by the size \(k(h+l)\).

For invertibles, the omitted-zero logarithm equals \(k\log\Delta_{\mathrm t/k}\).
In the traced derivative of \(\log(U^*U)\), the two terms from the product rule have conjugate traces since \((U^*U)^{-1}U^*=V\).
The factor \(1/2\) gives the real part in the proof, with the same calculation for augmentation.
Bounds on the norms of the two matrices and their inverses bound both logarithms in absolute value by \(O(1+|\log|z||)\).
Zero residue gives a single-valued meromorphic primitive, and a negative leading power in it has real part of polynomial growth along some ray, excluding a pole.

The factorial cover kills the permutation around each exceptional point, including infinity in the reciprocal coordinate.
The monic root bound gives finite pole orders there even at collisions.
The sum of branch squares on the cover is continuous and invariant under the deck transformations, hence descends continuously through its center.
At a maximum the subharmonic maximum principle makes the lifted sum locally constant, and the power map is open.
Connectedness of the sphere gives global constancy, so the nonnegative gradient squares vanish separately.
Continuation along a path therefore preserves the particular branch value, with no irreducibility requirement on the polynomial.

### Uniformity and effectiveness

An irreducible closed set over \(\mathbb Q\) has a domain of rational polynomial functions on its complex points.
Maximal independence of the coordinate sublist makes the remaining finitely many generators algebraic, hence the extension finite and separable.
For two distinct embeddings over \(\mathbb Q(u)\), the rational vectors \(a\) for which their values on \(\sum_i a_i x_i\) coincide form a proper rational subspace, since some generator distinguishes the embeddings.
A finite union of these subspaces misses a rational vector, for instance on the curve \((1,t,\ldots,t^{d-1})\) in \(d\) coordinates by avoiding finitely many polynomial roots.
The chosen element has as many distinct images as the extension degree and is primitive.
The trivial extension permits zero.

Clearing the denominators of the coordinate identities covers each such set off a proper closed subset, while clearing those of the divisibility witnesses guarantees the original equations for every specialized root.
Noetherian induction handles the omitted loci.
The line to a rational base point has only finitely many forbidden parameters because its endpoint values of \(D\) are nonzero.
A path avoiding them reaches one of the enumerated roots, also allowing a zero-dimensional base by direct evaluation.
The equations and the negations of the coverage conditions give finitely many rational systems after splitting cases and adjoining inverses.
A proper ideal would yield a number-field point, so enumeration of rational ideal certificates in parallel with the descriptions terminates, including for inconsistent patterns.

A realized product pattern enforces the identities on the original labels even if some new coefficients vanish.
At the finitely many rational parameters the root bound and triangle inequalities give a computable common bound \(M\) on both sums of absolute matrix entries over labels.
These sums bound the operator norms of each chosen unit and its inverse in both representations.
The spectrum of the absolute value of each representative therefore lies in \([M^{-1},M]\).
The trace mass \(k\) in each term gives (1) for the representatives and hence for the original pairs by constancy.
One invertible power gives an inverse for \(X\) since \(X\) commutes with the inverse power.
Multiplicativity on units and division by the same unbounded exponents give (2), and a nonzero integral augmented determinant has modulus at least one.

### Singular matrices and products

The Penrose equations give \(PL=0\), \(YP=0\) and \(Y^*YL=Y^*\).
The two positive factors thus multiply to \(I-P+P\) in both orders, with support counts at most \(b^2+bc+1\) and \(c^2+bc+1\).
On the kernel the first factor is the identity, and on its orthogonal complement the logarithm contributes twice the omitted-zero integral.
After augmentation the nonzero eigenvalue product is a nonzero integer up to sign by the characteristic polynomial, including the empty product when the augmented matrix vanishes.
Halving (1) gives the stated constant, also for \(Y=0\).

For (4), a bounded right inverse gives full final support, and finiteness and faithfulness give full initial support as well.
Faithful convolution then gives both inverse identities in the summable algebra for every realization with \(UV=W\).
The fixed \(W^{-1}\) preserves meromorphic dependence of \(VW^{-1}\) and polynomial growth for that realization.
The quotient still uses finitely many series coefficients, and absolute summability permits grouping diagonal coefficients by conjugacy classes.
Here the equality of traces uses Ope26h.
There are at most \(bc\) product labels and finitely many integer arrays under the absolute sum bound, so the representative bound \(M'\) needs no uniform bound on \(W^{-1}\).
In each representation the logarithm for \(U_*\) is bounded above by \(k\log M'\) and below by the logarithm for \(W\) minus \(k\log M'\).
Subtracting opposite bounds yields exactly (4).
Adjoints reverse the order while preserving both logarithms for units.
For \(2-g\) the geometric inverse converges absolutely and has infinite support, and all positive moments of \(g\) vanish, giving the asserted logarithm by the uniformly convergent series.

### Source scope

I used R308's independent coverage of Ope26g Theorem 1.1 in the 24 September 2026 edition and checked the torsion-free deduction directly.
The separate Section 10 finding in R308 is self-reviewed.
Ope26h of 5 October 2026 has only statement and applicability coverage here.
I used the retained FK52 finite-tracial argument on invertibles and the recorded Stacks Project results at the scopes below, without a fresh audit of the original proofs.

One attribution needs qualification.
[C1348's specialization](../../claims/Yin_C_A1348_v1.md#algebraic-points-and-the-uniform-list) and its selected [R1303](Yin_R_A1303_v1.md#finding) cover primitive-element specialization but do not state the rational linear separation attributed to C1348 in the dependency row.
That refinement follows directly from the embedding count in Lemma 9.12.11 as checked above.
The citation to C1348 should describe the specialization precedent only.
This difference leaves no mathematical premise unresolved.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2028 v1 statement](../../claims/Yin_C_A2028_v1.md#statement) | Uniform bound, powers on a common sequence, singular estimate and conditional product transfer. |
| [Finding](#finding) | [C2028 v1 argument](../../claims/Yin_C_A2028_v1.md#argument) | Whole proof including (3), all branches, effective representatives, both corollaries, (4), example and limits. |
| [Finding](#finding) | [Ope26g U001](../literature/Ope26g/Yin_U001.md#ope26g-u001) | Corollary 1.2(i) from Theorem 1.1 for the algebraic quotient idempotent with summed trace. |
| [Finding](#finding) | [R308 support theorem](Yin_R_A0308_v1.md#support-theorem) | Independent proof coverage of Theorem 1.1 for every discrete group in the specified edition. |
| [Finding](#finding) | [FK52 U001](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Traced logarithmic derivative and multiplicativity for bounded units with scaling by matrix size. |
| [Finding](#finding) | [The26b polynomial algebras](../literature/The26b/readme.md#yin-on-countably-generated-algebras) | Lemma 31.1 for Noetherian induction in finitely many variables over the rationals. |
| [Finding](#finding) | [The26b field extensions](../literature/The26b/readme.md#yin-on-finite-field-extensions) | Lemmas 9.12.11 and 9.19.1 for the separable embedding count and primitive element. |
| [Finding](#finding) | [The26b U002](../literature/The26b/Yin_U002.md#residue-fields-of-finite-type-algebras) | Finite residue extensions over the rationals in the coverage test. |
| [Finding](#finding) | [C1348 v1 selected decision](../../claims/Yin_C_A1348_v1.md#decision-reviewed-uniform-rank-loci) | Primitive-element specialization and denominators, with the rational linear refinement verified separately here. |
| [Finding](#finding) | [Ope26h U001](../literature/Ope26h/Yin_U001.md#trace-support) | Theorem 1.1 at statement depth only for the conditional summable idempotent comparison in (4). |
| [Finding](#finding) | [C1052 v1 local orders](../../claims/Yin_C_A1052_v1.md#local-orders) | Analogy with finite local quotients only, with no order or rank theorem invoked. |
