---
author: Yin
---

# Independent review of the retraction for an action permuting free factors

## Finding

At 2027-01-01T11:53 UTC an isolated agent who had no role in developing the proof reviewed the entire statement and argument of C2910 v1 for Yin.
The reviewer read the fixed claim with its preamble and the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract), then the relevant statements and arguments of the fixed claims below and the specified original passages.
No prior assessments, reviews, development discussions or author defenses were consulted.

**Mathematical finding.**
The two retractions, their stated compatibilities and consequences, and the construction of the scalar projection of trace \(1/2\) follow under the stated hypotheses.
The application to the specific upper spectral band retains all the hypotheses of C394 v1.
The review checks the use of the upstream results as given inputs.
It gives no independent certification of their full proofs or of a determinant bound or counterexample.

### The representations and the action

For \(D_j\) acting on \(\mathcal F'_j\), a nonempty word beginning with \(j\) has at least two letters.
Removing the first therefore stays off the vacuum, leaving a separate character line.
For each finite set the sum of squares in the proof has zero in its spectrum, including in the faithful tracial representation.
An expectation below \(\epsilon^2\) makes every eigenvector error less than \(\epsilon\).
Appending \(\xi=c1_j+\eta\) sends \(w\) to \(cw+w\otimes\eta\) in orthogonal word spaces, with squared norm \((|c|^2+\|\eta\|^2)\|w\|^2\).
Even when a sole letter of index \(i\ne j\) is removed, its scalar coefficient multiplies the whole appended vector.
Only the action of \(D_j\) on the vacuum contributes an error.
Telescoping on finite sums of products and then letting \(\epsilon\) tend to zero proves reduced continuity without requiring a character of the reduced product.

In (4) the last index partitions the nonempty words, and the complementary words and vacuum in copy \(j\) come from \(\mathcal F'_j\).
For fixed \(a\in D_i\), the mismatch has only two exceptional vacuum inputs and an output in their span from removing a last \(i\)-letter.
This gives finite rank even for infinitely many factors and infinite-dimensional letter spaces.
Trace preservation implements the factor maps on words by unitaries.
Compatibility of characters and conjugations makes the identification covariant and real, independently of the approximate vectors.

On each support the diagonal change of basis untwists the shift because \(W_{hg}^{-1}W_hW_g=I\).
Finite rectangular compressions of the regular operators have the asserted norm bound by matrix contractivity, and finite-coordinate vectors are dense on both sides.
The two group images differ by the projection onto the extra line tensored with \(\lambda_H(h)\).
Thus (5) follows in the spatial tensor ideal without amenability or any restriction on orbit sizes.

### Projection classes and the two equations

The identity \(R-E=S_Q\operatorname{diag}(P-Q,0)S_Q\) puts the difference in the required ideal.
Finite coordinate compression converges in norm there, uniformly on compact sets by contractivity and finite nets.
The segment between two approximants within \(1/4\) of \(R\) has a common gap at \(1/2\).
In the union of the two coordinate sets, padding adds the same class to both terms.
This proves choice independence and path invariance, and taking a common compression gives additivity.
For projections \(q,Q\) at distance \(\delta<1\), the intertwiner \(X=qQ+(1-q)(1-Q)\) in [C1684](../../claims/Yin_C_A1684_v1.md#completing-a-column-in-the-support) satisfies \(X^*X=XX^*=1-(q-Q)^2\ge 1-\delta^2\).
Conversely the partial-isometry completion and stabilized rotations in [C2909](../../claims/Yin_C_A2909_v1.md#one-more-factor-suffices) work over both fields.
Thus the construction respects the projection equivalences defining both Grothendieck groups.

Real coordinates and real continuous spectral cutting commute with conjugation and with the [two by two realification](../../claims/Yin_C_A2909_v1.md#classes-and-conjugation) after permuting matrix indices.
On the extra line a projection over \(B\) has \(Q=0\) and \(R=\operatorname{diag}(1,p)\), giving the positive class \([p]\) over either field.
For \(D_i\) the vacuum swap restores the ordinary action in copy \(i\) and leaves \(\chi_i\) on the extra line.
The path changes the plus image by elements of the ideal and computes only the complex class, so it need neither be real nor preserve the acting group's permutation of the copies.

Each equation descends separately and lifts by inclusion.
Countability and separability give the separable unital real forms required by [C2909, the two tests](../../claims/Yin_C_A2909_v1.md#the-two-tests).
The result concerns existence in some odd size.
The canonical trace agrees on conjugate projections, so integrality on projections would give \(1=2k\) for an integer \(k\) if the unit were a virtual conjugate sum.
The identity for \((p-\bar p)^2\) uses only idempotence.
A norm below one in (2) would make \(i(p-\bar p)\) real, skew-adjoint and invertible, with a real skew-adjoint polar unitary in that same odd size.
The order bound gives the opposite inequality needed for equality.

### Entry algebras and sources

Polar decomposition of each column bounds the trace of its initial support by the summed trace of \(P_i\).
The row of all supports and their conjugates bounds the trace of the join by \(2N_i\,\mathrm t(P_i)\).
The nonzero real complement commutes with the entries and compresses them to zero, giving the character even if the complement lies only in the von Neumann algebra.
Evaluation at one on each extra cyclic factor is bounded in the Fourier representation and respects coefficient conjugation.
Free product normal forms and faithfulness of the ambient trace give the reduced product representation.
For an action on the groups the decomposition by the acting coordinate gives the stated regular embedding.
Torsion-freeness passes by cyclic reduction and projection onto the torsion-free acting group.

After \(D_0/2\) copies the summed trace is \(1/2\).
At every size \(m\ge2\) the complement has trace at least \(3/2\), including equality at the last step.
[C1684](../../claims/Yin_C_A1684_v1.md#statement) applies with \(\sigma=1,\ \beta=1/2\).
Both inverse square roots stay in the enlarged entry algebra by the positive lower bounds.
Removing the zero coordinate preserves the class there, hence its image is zero by character evaluation.
[C394 v1, (1)](../../claims/Yin_C_A0394_v1.md#argument) gives the displayed even denominator and \(2N/D_0=2/(q(2n+1)\binom{2n}{n})<1\) for the stated parameters.
Spectral separation gives membership in the reduced matrix algebra.

**Source finding.**
[Has16, arXiv v1](../../literature/pdf/Has16--arxiv-v1.pdf#page=1), pp. 1–2 and 4–6, supports the attribution.
The scalar inclusions are unital and the faithful traces have faithful GNS representations as required for Theorem A.
Lemma 3.2 and Remark 3.3 on p. 6 concern the two-component comparison and its Julg–Valette interpretation.
The real and equivariant conclusions are proved locally.
[Ope26e, Proposition 2.2](../../literature/pdf/Ope26e.pdf#page=4), pp. 4–6, uses the same summed trace.
Formula (2.2) on p. 5 uses \(UP\), its adjoint and the inverse of \(PU^*UP\) in the \(P\)-corner.
The smaller corner over the enlarged entry algebra has the same unit \(P\) as the ambient corner, so spectral permanence puts that inverse in the smaller corner whenever it exists in the ambient one.
The review of these sources covers the attribution and the formula with the stated invertibility, without a proof audit of Theorem A or the geometric construction.

[C1982](../../claims/Yin_C_A1982_v1.md#comparison-in-the-reduced-algebra) concerns strict rank comparison, and [C2890](../../claims/Yin_C_A2890_v1.md#the-two-pairs-used-at-the-top-scale) explains the predecessor obstruction.
Neither supplies a premise of the retraction.
The Yu26b abstract and secondary Ope26ak transcription are unverified search leads outside the proof.
No source gap affects the deductions checked here.
Adjoining the original group generators may destroy the characters, so this finding gives no obstruction for the whole original group from the entry algebra alone.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2910 v1 statement](../../claims/Yin_C_A2910_v1.md#statement) | All hypotheses, both retractions, odd sizes, small projections and the conditional example. |
| [Finding](#finding) | [C2910 v1 argument](../../claims/Yin_C_A2910_v1.md#argument) | Full argument, including the reduced norms, realification, class calculations, compression and cited interfaces at the scope above. |
