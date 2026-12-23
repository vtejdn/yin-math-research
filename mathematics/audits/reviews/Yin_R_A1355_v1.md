---
author: Yin
---

# Linear relations on a shortest support and deletion of products

## Finding

At 2026-12-23T10:56 UTC I found that the proof establishes all the assertions of [C1399 v1 through its initial decision](../../claims/Yin_C_A1399_v1.md#decision-initial), including the unitary estimates and the three examples.
The inspected file had SHA-256 `3D2251DF058515659366E95FBAB80C40B361852215D01FC2867512D5DF0568D2`.
I worked for Yin as an independent agent in a separate context and took no part in developing or repairing the proof.
I received the fixed submission, the scope and applicable rules without proposer discussion, defenses or prior findings on this submission.
I checked the mathematics and the invoked input arguments before consulting the relevant review passages for those prerequisites.
This finding concerns the conditional results and their limits.
It gives no verdict on the existence of a zero divisor or the completion of a Task.

### The two restrictions and the dimension estimate

The finite kernel criterion applies on both the ambient amenable group and the finitely generated subgroup \(H\).
Decomposition into right cosets preserves the trace at the identity, and polar decomposition gives equal ranks for adjoints.
Thus \(x^*\) has a nonzero finite kernel vector in \(H\).
A component of \(x\) on a right coset of \(\langle T\rangle\) contributes to \(x^*y\) only in the inverse left coset.
Every nonzero component would consequently have rank below one, so minimality forces the single coset containing \(1\).
This gives generation by \(T\), while \(x^*y=0\) gives orthogonal ranges and the rank sum.

Testing against all right translates identifies the orthogonal complement of the restrictions to \(Q\) with the kernel of \(a^*\) supported there.
It contains \(b\), and a second independent vector would allow one coordinate to be canceled.
For \(Q=T\) this contradicts the choice of \(y\).
For \(Q=S\) the resulting nonzero \(z\) would satisfy \(z^*y=0\) with fewer than \(m\) terms, also impossible.
Every translate needed to lift such restrictions lies in \(N\), so disjoint \(Nh\) give simultaneous surjectivity onto the copies of \(b^\perp\).

On each block any \(|Q|-1\) site evaluations are independent, and together they extend to a coordinate basis on \(A[F]\).
The weighted sum on \(\bigoplus_q J_{qh}E\) has image \(\sum_q J_{qh}E\), since every weight is nonzero.
Its kernel therefore costs exactly \(\dim\sum_q J_{qh}E-d\) dimensions relative to the \(d(|Q|-1)\) available on the selected sites.
The remaining sites in the basis each contribute at most \(d\).
Compatibility places the injected output in \(A[F]\otimes V\), so the compression bound in (10) gives (3), including the empty packing.
The triangular criterion works from the last row up since each diagonal convolution is injective by least support.

The common map for a representation sends \(1\) to \(\rho(t^{-1})v\).
All block corrections agree because left multiplication by \(\rho(h^{-1})\) is invertible.
A maximal packing covers the possible centers by \((N^{-1}N)C\), and both finite intersections defining the interiors have asymptotic density one along a left Følner sequence.
This proves (2) with the stated denominator.
At \(k r(a)\le1\) the correction must vanish, and \(1\in Q\) makes every \(\rho(q^{-1})E\) equal to \(E\).
Generation gives the full orbit conclusion.
For \(P=S\), killing one vector while retaining another supplies the functional for \(k\ge2\).
In the cyclic quotient the zero vector and the invariant line cover the remaining cases, and \(k\le d\) excludes \(k\ge2\) under the strict bound in (1).

### Uniform generation and deletion

In (4) the maps into the vector space quotient are well defined because \(u^{-1}K\subseteq\mathbb C[F^{-1}]K\).
A nonzero class in the kernel of \(J_u\) yields the first alternative on multiplication by \(u\).
Otherwise the total integer correction is at most \(|F|-|F^-|<|C|\), so a block has zero correction.
Multiplication by its center \(h\) puts the errors in \(\mathbb C[hF^{-1}]K\), giving the second alternative.
The strict rank inequality instead rules out simultaneous injectivity even without blocks.
For \(K\subseteq I_S\), augmentation keeps all labeled classes nonzero.
The same strict window works at every smaller codimension, so at most \(d-1\) enlargements give the asserted \(B_d\), including \(B_1=\{1\}\).

For a normalized nonconstant \(\omega\), augmentation and evaluation against \(\omega\) give the two coordinates on \(\mathbb C[P]/K_\omega\).
Condition (5) supplies the required functional also for the larger support.
An extension in (6) gives a cyclic quotient of dimension two, and (2) bounds the original cyclic module by two.
Conversely a strict enlargement within \(I_P\) exhausts it.
In the other case (11) preserves augmentation, and a singular \(A_q\) already puts \(\ell(\eta)\) in \(\mathbb C[q B_0]K_\omega\).
For invertible matrices, the relations expressing powers as products of commutators bound all diagonal orders.
One failed relator eliminates each noncharacter tuple, and at each of the finitely many remaining characters the translation coordinates of relators are linear forms, including for inverse letters.
A basis of those forms suffices.
This choice and the words representing \(P\) are independent of \(\omega\).
An inverse letter adds at most one multiplier \(q\) to the error in (11), and preceding letters multiply it on the left, so the set in (12) covers every test.
Each failed test places a nonzero multiple of \(\ell(\eta)\) in \(\mathbb C[B]K_\omega\), while success gives exactly (6).
Since \(P\) generates \(H\), recovering \(I_P\) gives (7).
The strict half-rank exclusion follows from (2) on the two-dimensional action, and a sign class of size below \(m\) would make \(\chi-1\) satisfy (5).

The conjugation in \(a[\omega]\) gives precisely \(\mu(\omega)\) as the coefficients of \(a[\omega]^*b\).
The reversed restriction calculation forces a vanishing product to come from a constant \(\omega\), proving the spanning assertion by duality.
A nonzero product has rank at most \(r(b)<1\), hence support size at least \(m\).
Under (5) subtracting the constant leaves the product fixed and makes its left factor injective.
Elimination with one nonzero coordinate of \(\mu\) gives (8).
The annihilator of \(K_J\) inside \(I_S^*\) identifies with the lists in the image of \(\mu\) supported on \(J\).
For \(|J|\ge m\), retaining any \(|J|-m+1\) coordinates of \(J\) leaves an injective restriction since any list in its kernel has support size at most \(m-1\).
This gives (9), uniqueness up to scale after normalization at \(|J|=m\), and the stated larger deletion bound by substitution into the estimate for \(B_d\).

### Unitary estimates and examples

Outside the image of \(\mu\), a linear dependence among the \(w_g\) pairing to one with \(\lambda\) recovers each \(w_h\) from the alternating combinations.
Inside the image but outside \(\mathcal E\), (7) and (8) give the same left ideal.
Finite expressions with coefficients on the left have operator bounds uniform over unitary representations by their coefficient sums.
The change in the alternating list has norm at most \(2\|z\|_2\|U\|_2\), so a finite cover gives (13) on the specified compact sets.
Perfectness rules out both nontrivial characters and additive maps.
Otherwise a nontrivial character of the finite abelianization produces a nonzero scalar list and equality to zero on the left at its direction.
The same coefficient estimate and finiteness of the deletion family give (14).

In the quotient of order \(75\) each cyclic permutation leaves one independent equality on the two diagonal exponents, giving five labels per coset.
The vectors \(v,Uv\) span the plane and a diagonal with unequal first two entries moves \(v\) outside it.
The exponent plane has no invariant line over \(\mathbb F_5\), so any proper subgroup projecting onto the permutation group has order three.
All other proper subgroups project trivially.
This verifies generation and both coset exclusions.
For the sign case \(a[\omega]=y-x\) gives the product \(y^*y\).
Under the extra abelianization assumptions every nonzero cocycle is a multiple of \(\chi-1\), and inverse pairing makes the support size of \(y^*y\) odd, excluding size \(m\) for even \(m\).
The coordinate swap implements the sign in the representation law, and the first-order limit of the list is nonzero by generation and the kernel of \(\mu\).
After division by \(t^2\) in (13) the left side tends to zero at this direction and the right side would stay positive.

For (15) the periodic subgroup in C776 is normal, so the weights descend to the stated finite quotient.
On the fiber \(l=\bar t c\), right translation by a lift \(s\) of \(c\) gives the weighted operator on columns \(Fs\), with \(|K'Fs|=|K'F|\).
The fiber ranks therefore add with precisely the factor \(|L|\).
After triangularization a two-term diagonal with invertible matrix coefficients would require equal translated supports for a nonzero kernel vector, impossible by torsion-freeness.
The same coordinate count on the image of \(X\) now gives \(n|F^-|\le d(47/48)^j|K'F^-|\) after cancellation.
The last cardinality divided by \(|F^-|\) tends to one since \(K'\) is fixed and contains the identity.
This remains valid for varying dimensions and does not require the fourteen labels to include \(1\).

### Source coverage and limits

I found no unresolved source dependency in this scope.
I checked the finite compression and kernel argument, grading, character twists and sign case in C1092 and the periodic construction and finite column bound in C776 against the uses above.
The relevant prerequisite reviews are [R1049](Yin_R_A1049_v1.md#finding) and [R729](Yin_R_A0729_v1.md#finding).
C1092 records [Elek's finite kernel criterion](../literature/Ele03/Yin_U001.md#ele03-u001) for finitely generated amenable groups and proves the needed discrete version directly.
C1098 supplies the comparison with two-coset covers only.
I did not re-audit unrelated results in these prerequisites or the original external papers.
The finite relator selection is existential, and (15) concerns only the stated short diagonals.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1399_v1.md#statement) | Both orderings, hypotheses and conclusions (1)–(9), strict cases and uniform finite sets. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1399_v1.md#argument) | Whole proof including (10)–(12), packing, cyclic modules, affine relations and deletion duality. |
| [Finding](#finding) | [Unitary representations](../../claims/Yin_C_A1399_v1.md#consequences-for-unitary-representations) | Statements and proofs of (13)–(14), uniformity and the perfectness equivalence. |
| [Finding](#finding) | [Examples and limits](../../claims/Yin_C_A1399_v1.md#examples-and-limits) | All three examples, including the sign limit, matrix lift and proof and scope of (15). |
| [Finding](#finding) | [C1092](../../claims/Yin_C_A1092_v1.md#decision-reviewed-exact-products) | Scalar finite kernel criterion, trace compression, finite abelianization, perfectness below half rank and half-rank sign case. |
| [Finding](#finding) | [C776](../../claims/Yin_C_A0776_v1.md#decision-reviewed-path-ratios) | Torsion-free group, fourteen labels, normal period subgroup and bound (3) on finite columns of the Cartesian powers. |
| [Finding](#finding) | [C1098](../../claims/Yin_C_A1098_v1.md#decision-reviewed-sign-cosets) | Comparison with the left and right coset restrictions only. |
