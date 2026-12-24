---
author: Yin
---
# Singular concentration for free sums of affiliated operators

## Finding

At 2026-12-24T08:05 UTC an isolated agent independent of proof development reviewed the entire [initial submission](../../claims/Yin_C_A1607_v1.md#decision-initial) dated 2026-12-24T08:03 UTC.
The reviewer received the fixed statement and argument, consulted the two cited comparisons at the scopes below and saw no development dialogue, author defense or prior verdict.
The proof establishes (1)–(3), the single-tuple assertion, the uniform tail criterion and sharpness as stated.
No correction is needed.

In the reduced-word decomposition the only transition removing the entire nonempty prefix contracts a single letter of index different from \(j\).
Thus it acts identically on the terminal \(j\)-factor, as do the transitions creating or preserving a nonempty prefix.
The compression of \(H\) to \(Q\) is bounded selfadjoint, so the Schur correction at \(is\) is a scalar matrix on the two coordinates.
The trace-preserving compression and the sum of the identities \(E(H_jR)=W_jG-I\) give both parts of (4).
This proves the full-factor identity directly.
The cited BBL21 formula concerns the generated algebra, and C1274 concerns bounded stacks with limiting data and a rank condition for sequences.
Both references serve only for comparison.

Strict negativity of the resolvent imaginary part survives both expectations.
The diagonal trace comparison uses equality of the two singular laws including the kernel, so the two positive diagonal parameters coincide even for nonnormal summands.
The second column uses \(Y_j^*Y_j\), consistent with the right spectral cut.
Trace Cauchy–Schwarz gives \(g^2\le h/v_j\), and \(g\ge h\) and \((1-y)_+^2\ge1-2y\) for \(y\ge0\) give (6) with the stated constant.
For \(p>4x\), the choice \(t^2/s^2=x/p\) gives \(sh\ge p-x\), while \(|d|\le1/(2h)\) and \(1/(rh)\le x<1/4\) allow the common correction of all translates.
The total loss is at most \(4mx+x\).
For \(p\le4x\) any admissible tuple works.
Absorbing and restoring \(z\) translates the constraint bijectively.
The projection intersection bound applies to the closed spectral intervals on both sides of (1).

On the intersection projection \(e\) used in the rank comparison, \((X-Y)e=0\) in the affiliated algebra and \(Xe\) is bounded.
Closedness of the natural product \(Ye\) makes the equality \(Ye=Xe\) valid on the whole Hilbert space.
Equality of the traces of the initial and final supports and subadditivity of rank bound the error by the sum of the discarded masses, uniformly over tuples and thresholds.
For bounded radii, positive excess bounded below keeps every translate bounded by the spectral tail argument.
The shift inequality and right continuity then give attainment and the limit in (2).
Zero excess allows any tuple, and \(r=\sqrt t\) makes the upper error tend to zero.

Layer integration removes exactly the kernel mass.
The lower comparison costs at most \(\log m\), and the upper one integrates the error to at most \((8m+2)/(1-\beta)\).
The infimum over \(0<\beta<1\) gives (3) also for \(I_u=0\), with infinite truncation covered by monotone convergence.
Writing \(q(v)=p_S(e^{-v},z)-\nu\) and \(f(v)=F(e^{-v},z)-\nu\), the tail bounds for \(K\ge\log m\) are
\[
 \int_K^\infty f\le\int_{K-\log m}^\infty q,\qquad
 \int_K^\infty q\le 2\int_{K/2}^\infty f+4(4m+1)e^{-K/4}.
\]
The additional term \(Kq(K)\) in the off-kernel logarithmic tail is at most \(2\int_{K/2}^K q\), uniformly for the family.

In the dihedral example reduced alternating words have trace zero and \(uv\) has all nonzero integer moments zero.
Symmetry and the squared law give \(p_{P+Q}(t,0)=\arccos(1-t)/\pi\) for \(0<t<1\).
Every disk of radius \(r<1/2\) meets at most one of the two spectral points of either projection, so \(F(r,0)=0\).
Fixing any such positive \(r\) excludes a larger exponent.

This finding covers the submitted mathematics and the stated comparison interfaces only.
It makes no assessment of historical priority, the proofs of the comparison results or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1607_v1.md#statement) | All free affiliated inputs, shifts and scales, optimal exponent, atom, truncated integrals and uniform tails. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1607_v1.md#argument) | Complete proof including compression, column estimates, shift constraint, rank passage, extremizers, integration and the dihedral example. |
| [Finding](#finding) | [C1274](../../claims/Yin_C_A1274_v1.md#statement) | Comparison with the bounded stack estimate and its limiting rank hypotheses. |
| [Finding](#finding) | [BBL21](../literature/BBL21/Yin_U001.md#upper-half-plane-subordination-without-a-kernel-hypothesis) | Interior conditional expectation formula and its generated-algebra scope for comparison. |
