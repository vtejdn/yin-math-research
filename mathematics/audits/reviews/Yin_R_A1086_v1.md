---
author: Yin
---

# Independent review of deleting one product from a minimal zero-divisor table

## Finding

At 2026-12-21T18:21 UTC I found that the argument of C1133 v1 establishes the full statement with the stated limits.
I inspected the working file with Git blob ID `03c8208aab0eef76eed98c0d9bcd0b58a055e4c6`.
I worked for Yin as an isolated Codex reviewer and took no part in developing or repairing the proof.
I received the fixed input and scope without the proposer's discussion or defenses.
I formed my findings from the argument and the necessary mathematical inputs, including the source units, before consulting assessment decisions and earlier review files.
The source unit for Ope26g itself identifies prior evidence for that external theorem.
This review gives no Task completion verdict.

### Matrix and scalar variations

The kernel inclusion for \(P+Q=I_n\) gives the lower bound \(n\) for the sum of ranks with the summed matrix trace.
The upper bounds force equality in both range comparisons, including \(\overline{\operatorname{ran}Q}=\ker P\), since the trace is faithful.
Thus \(P^2=P\), and its closed range equals \((\overline{\operatorname{ran}A})^n\).
In particular \(P_{11}\) maps into \(\overline{\operatorname{ran}A}\) and fixes that space pointwise.
Both original ranks are positive, so this gives precisely the forbidden nontrivial scalar idempotent.

In the amenable case multiplying the positive sum on the right by \(W\) gives \(A_n(A_n^*W)+(WB_n^*)B_n\).
The faithful representation preserves the spectrum, and the quadratic form is the sum of the two squared norms in the statement.
For \(W=h\), the limit of vector states evaluated at \(Xh^{-1}\) annihilates both summands of \(AR+RB\), using \(A^*\xi_j\to0\) on the left and \(Bh^{-1}\xi_j\to0\) on the right.
Countability permits one subsequence for all group elements.
The resulting normalized positive definite function works for all weights at this \(h\) and thus for every matrix entry, giving the bound by the triangle inequality in any matrix norm.
Without amenability (1) still excludes a variation supported at a single product since every nonzero scalar multiple of a group element is invertible.

### One omitted fiber

For a nonconstant class the top restrictions form a proper nonempty subrectangle, so minimality makes the top coefficient nonzero.
At each complex zero all original labels survive, and (1) rules out a nonzero derivative there.
At a nonzero value of \(c\), the right inverse gives full rank and hence zero kernel by finiteness of the trace.
This proves (5) there, and continuity extends it across the isolated zeros.

Two independent normalized integer weights would give a Laurent polynomial with at least two distinct powers of \(t\) at \(w=1\).
They persist off a finite set of \(w\), and removing the lowest power leaves a nonconstant polynomial with nonzero constant term.
The nonzero minor of the weight columns gives finite fibers for the corresponding two monomials, hence infinitely many distinct pairs after projective normalization.
This contradicts C103 (1), whose boundary condition excludes precisely the smaller complex rectangles forbidden here.
The remaining one-dimensional possibility has an integral generator up to real scaling.
Two distinct exponentials cannot give a multiple zero at zero unless both coefficients vanish.
In the three-term case the exponential substitution reaches every nonzero root with nonvanishing derivative, preserving its multiplicity.
The multiple-root equations fix \(t^j,t^k\), and coprimality leaves only the root \(1\).
The Vandermonde determinant at \(0,j,k\) excludes a triple zero, forcing degree two and the coefficients \(d,-2d,d\) in order.

### Inverse supports and coefficient ratios

Swapping the two sites converts the difference to its inverse, so subtracting the swapped condition extends the weight difference test to the diagonal.
The extremal restriction argument then makes \(u-v\) constant.
For the resulting common weight, three sites in \(F_r\) force all increments to vanish by (6), and a singleton cannot satisfy (7).
With two changing sites the two exponential terms in (7) must have equal exponents, which together with opposite increments gives exactly the exchange of levels.
With no changes the distinct exponents \(2i\) separate the cancellations.
This proves both identities in (8), since only equal levels occur at the identity.
The two extreme coefficients are nonzero, and the same one-sided inverse argument makes both extreme \(B_i\) units.
The mixed identity becomes \(c_iV+c_jV^{-1}=0\).
Disjoint supports exclude scalar \(V\), so either square root gives a forbidden scalar idempotent in the group ring.

For a triple, the equal outer coefficients would have equal log moduli, contradicting distinct weight sums.
Thus the log moduli are constant on each side, and the equal-modulus zero sum gives cube roots of unity as pairwise ratios.
Along with the opposite products at doubles this makes the image sums constant on each fiber under every real homomorphism of the coefficient group.
The extremal restriction argument again makes those images constant on each side.
In the inverse-support case the omitted identity needs no such ratio condition.
The finitely generated abelian group modulo torsion is separated by real homomorphisms, giving all asserted torsion ratios.
In the exceptional case of C1092, the sign makes \((x^\chi)^*x=0\), and full rank on every smaller nonzero support excludes a proper subrectangle on either side.
The conjugated parameter in the first factor preserves holomorphic dependence.
Normalization at \(e\) gives unit moduli in the double case and hence equal parity sizes by the identity coefficient.

### The separating example

I checked the parity coordinates, generator squares and presentation of C776 (6)–(7).
Grouping the 196 ordered pairs by \((i+j,v+\sigma_i w)\) gave 71 products, all with multiplicity at least two.
The swap sends \(E\) to \(D^{-1}\times D\), so the crossing differences repeat by the product counts in both coordinates.
Right translation preserves multiplicities, and retaining the two right multipliers preserves distinct representations in each enlargement.
The six-letter relators force four times each generator value to vanish for a normalized difference weight.
Word prefixes, the successive powers of \(z\) and the products in \(B_0V\) then exhaust \(B\).

The swap character factors through the Klein quotient, so reducing the translation coordinates modulo \(8N\) respects the action.
For large \(N\) coordinate differences on \(B\) have absolute value at most \(4N+2C_0<8N\), whereas the coordinate \(4N\) gives \(\bar r\) order two.
Both extensions preserve torsion-freeness by projection.
The translations in all three copies form an abelian subgroup of finite index in \(K\), and its intersection with the kernel of the action on \(M\) centralizes \(M\).
The three copies have finite abelianization and the translates of \(h\) give just one class killed by two in the final abelianization.
The relation for \(z^{-N},z^N\) equates opposite crossing increments, forcing the two constants to coincide for a full-table difference weight.
For the indicator of \(Bh\), the crossing sums agree and their coordinates avoid both within-copy coordinates.
The two within-copy coordinates can agree only if \(\bar d\) fixes \(h\), hence \(\bar d=e\) and \(d=e\) by injectivity on \(B\).
The same crossing pair has positive sign and opposite increments, confirming the distinction from C1098 (5).
This separates tests on supports without producing zero-product coefficients.

### Inputs and scope

I accepted [Ope26g, Corollary 1.2(ii)](../literature/Ope26g/Yin_U001.md#scalar-idempotents-and-inspection-limits) for \(\mathbb C[H]\) with \(H\) torsion-free.
For the 24 September 2026 preprint, [R308](Yin_R_A0308_v1.md#support-theorem) independently inspects the necessary support theorem and [its second finding](Yin_R_A0308_v1.md#torsion-free-consequences) rechecks the corollary non-independently.
I checked the scalar consequence from the identity-class trace, augmentation and faithfulness.
For the reduced algebra I checked C1098 against [HK97, Corollary 1.3](../literature/HK97/Yin_U001.md#amenable-assembly) and [BCM04, Theorem 6.3](../literature/BCM04/Yin_U001.md#assembly-trace).
Countable amenability gives surjectivity and torsion-freeness gives integral trace.
The gap for \(PP^*\) on the range of an idempotent puts its orthogonal range projection in the same algebra.
I reused the recorded source inspections without a new audit of the originals or companion code.

I checked the relevant arguments against [R139](Yin_R_A0139_v1.md#whole-finding), [R729](Yin_R_A0729_v1.md#finding), [R1049](Yin_R_A1049_v1.md#finding) and [R1055](Yin_R_A1055_v1.md#finding).
In particular the finite solution argument in C1092 uses amenability, as required in its exceptional case.
The earlier reviewed blobs of C776, C1092 and C1098 were recovered by restoring the initial selections and omitting subsequent decisions, with the original statement label for the limits of C1098.
I found no unresolved source or mathematical input for the uses above.
Neither the constant-weight sign case nor the invertible compression case is excluded.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1133_v1.md#statement) | All matrix and scalar tests, deletion hypotheses and conclusions, coefficient restrictions, sign case and example. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1133_v1.md#argument) | Whole proof including (1)–(8), the two orders of multiplication and the separating example. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_A1133_v1.md#scope-for-the-zero-divisor-question) | Surviving cases of the scalar question and dependence of the positive definite function on the omitted product. |
| [Finding](#finding) | [Ope26g](../literature/Ope26g/Yin_U001.md#scalar-idempotents-and-inspection-limits) | Corollary 1.2(ii) for scalar idempotents over the complex group ring of a torsion-free group. |
| [Finding](#finding) | [C1098](../../claims/Yin_C_A1098_v1.md#decision-reviewed-sign-cosets) | Integral trace on reduced algebra projections, the range projection of an idempotent and the comparison with (5). |
| [Finding](#finding) | [C103](../../claims/Yin_C_A0103_v1.md#decision-minimal-support-degree) | Finiteness in (1) after normalization on a complex inclusion-minimal rectangle. |
| [Finding](#finding) | [C1092](../../claims/Yin_C_A1092_v1.md#decision-reviewed-exact-products) | Exceptional sign, least support and full rank at every smaller nonzero support under amenability. |
| [Finding](#finding) | [C776](../../claims/Yin_C_A0776_v1.md#decision-reviewed-path-ratios) | Group coordinates, relations, generators and product multiplicities on the fourteen labels. |
