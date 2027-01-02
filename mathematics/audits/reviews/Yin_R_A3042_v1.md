---
author: Yin
---

# Independent review of the exchange of successors in C3048 v1

## Finding

At 2027-01-02T07:53 UTC an isolated agent who had no part in developing the proof reviewed the entire statement and argument of C3048 v1 for Yin.
The initial inputs were the fixed claim, the A0006 v2 contract and the mathematical passages identified below.
The reviewer saw no development discussion, assessment of this claim or prior review finding.
The argument establishes the stated conclusions, with the final exclusion applying to the zero-loss cases specified before (4).

### The two logarithms

The cutoff estimate (7a) of C2980 v2 explicitly allows any bounded positive injective \(X\) satisfying (7), independently of the finite presentation and ratio tests.
With \(\tau=\mathrm t/k\), integration of the tails of the contraction \(|T|\) gives precisely \(-\tau\log|T|\), infinite on a nonzero kernel.
Thus \(\eta\le d\) forces full right support and, by finiteness, full left support.
The polar factors are coisometries even for rectangular matrices.
Their initial projections are both identities in the square case by faithfulness and equality of traces.
Equality of the two initial projections already gives \(TT^*=T^*T=I\).

For affiliated units \(R,S\), C1681 v1 (1) at cutoff zero with both signs bounds the trace norm of \(\log|RS|-\log|S|\) by \(l(R)\).
If both lengths are finite, the triangle inequality and (2) there give subadditivity of \(l\) and additivity of \(\ell\).
An infinite right side needs no estimate.
Unitary polar factors give invariance of \(l\) under inverse and adjoint.
Consequently cancellation of the intermediate \(A_h\) gives the triangle inequality for \(D\), and the action preserves \(D\).
Finite distance from the identity defines a subgroup by symmetry, left invariance and the triangle inequality.
Zero distance means that \(A_g A_h^{-1}\) is unitary, equivalently \(A_g^2=A_h^2\).
Left translation by \(h^{-1}\) gives both stated left coset criteria.

The essential use of C1681 is with \(R=A_g A_h^{-1}\) of finite length and \(S=A_h\), whose own logarithm need not be integrable.
It gives \(F=\log A_g-\log A_h\) in \(L^1\) and \(\tau F=\ell(R)\).
For \(B=\log A_h\) and \(\theta=gh^{-1}\), the sum estimate in C1311 bounds the trace of the cut \(|\theta^n B-B|>n\epsilon\) by twice the trace of \(|B|>n\epsilon/2\), which tends to zero.
Division of the sum trace by \(k\) preserves the estimate.
The telescoping averages of \(F\) have constant trace.
Replacing \(F\) by a bounded truncation of norm \(M\) within \(\epsilon\) in trace norm costs at most \(\epsilon\) in each average.
On the indicated cut, of trace \(p_n\), this bounds the absolute trace contribution by \(\epsilon+Mp_n\).
The complement costs at most \(\epsilon\) since \(\tau(I)=1\).
Taking \(n\) to infinity first proves (5) without subtracting two potentially infinite traces.

### The swap and periods

Under \(aL=bL\), (5) gives the scalar equality \(\ell(A_b A_a^{-1})=0\).
The product \(T A_b A_a^{-1}=e^{-d}|A_e A_a^{-1}|^2\) has finite length.
Functional calculus therefore gives finite length for \(A_e A_a^{-1}\) as well.
Applying (5) again and using \(\tau(I)=1\) gives \(-\eta=-d\).

Every allowed ordered pair gives the same middle matrix \(e^{-d}X\) by translation in \(H\) and, for the reverse order, adjunction.
In comparing two factorizations the middle product \(A_i^{-1}A_{i'}\) has length \(D(i',i)\) by adjunction.
The two outside factors each cost \(\eta\).
Reversing both pairs gives the other inequality even when distances are infinite.
This tests any two representatives, including those from opposite orders, so the exchange descends to cosets modulo \(L\) even if the two orbits overlap.
Both orders give the involution and the pair set is stable under left multiplication by \(H\).
A fixed point forces \(aL=bL\).
At zero loss the inequalities give equality of extended distances and hence descent modulo \(H\), with no fixed point since \(d>0\).

For \(c\in H\), the common first endpoint \(b=ca\) compares \(a\) to \(cb=c^2a\).
Left translation by even powers of \(c\) and symmetry give (3) for both signs of \(n\), including zero.
An odd period \(r\) on \(aX\) gives \(c^{1-r}aX=bX\), so (3) makes \(D(b,a)\) finite and (1) forces full loss.
At zero loss (3) instead gives the exact period two in (4), since (1) excludes period one.
Each entry of \(aX\) has square summable Fourier coefficients.
Invariance under \(c^2\) forces them to vanish on the two infinite suborbits of every infinite \(c\)-orbit and to be constant on every finite odd \(c\)-orbit.
This would give \(c\)-invariance under the last orbit hypothesis.
The exclusion cannot extend to arbitrary rectangular factors, as \(X=1\), \(U=(1,0)\), \(V=(e^{-d},\sqrt{1-e^{-2d}})\) with trivial action give \(\eta=d\).

The upstream checks concern applicability at the indicated steps.
C2344 describes a walk under its own hypotheses and the final example of C3026 verifies the observation about inverse words at fixed height for \(H_+\).
Neither supplies a premise of the swap proof.
This finding covers no novelty search, independent reconstruction of the earlier dependency chains or resolution of the individual and uniform determinant questions in A0006 v2.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C3048 v1 statement](../../claims/Yin_C_A3048_v1.md#statement) | All hypotheses and conclusions, including both coset spaces, integer powers and the final exclusion. |
| [Finding](#finding) | [C3048 v1 argument](../../claims/Yin_C_A3048_v1.md#argument) | Whole proof, including (5), the factor comparison, the period argument and the Fourier coefficient test. |
| [Finding](#finding) | [C2980 v2 identity](../../claims/Yin_C_A2980_v2.md#an-exact-identity-and-the-widths-of-its-factors) | Hypotheses, normalization and scope of (7) and (7a). |
| [Finding](#finding) | [C2980 v2 cutoff argument](../../claims/Yin_C_A2980_v2.md#loss-from-two-rectangular-factors) | Polar loss bound without ratio tests or a finite logarithm for the matrix. |
| [Finding](#finding) | [C1681 v1 statement](../../claims/Yin_C_A1681_v1.md#statement) | Both signs in (1) and the trace identity (2) for arbitrary affiliated right units. |
| [Finding](#finding) | [C1681 v1 argument](../../claims/Yin_C_A1681_v1.md#argument) | Applicability of the removal of bounds and the two-sign estimate for integrable left logarithms. |
| [Finding](#finding) | [C1311 v1 sum estimate](../../claims/Yin_C_A1311_v1.md#elementary-comparisons-and-minimality) | Sum tail comparison on low right projections for two affiliated matrices. |
| [Finding](#finding) | [C2344 v1 walk](../../claims/Yin_C_A2344_v1.md#the-walk-and-the-loss) | Context of the walk comparison only. |
| [Finding](#finding) | [C3026 v1 example](../../claims/Yin_C_A3026_v1.md#an-example-with-no-common-translate-even-at-one-point) | Final action on the cosets of the subgroup supported on nonnegative indices. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Scope and trace conventions of the original questions only. |
