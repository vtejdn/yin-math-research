---
author: Yin
---

# Independent review of logarithmic resolvents on separate tensor factors

## Finding

At 2026-12-26T20:32 UTC I found the full statement and argument of [C2003 v1](../../claims/Yin_C_A2003_v1.md#decision-initial), submitted at 2026-12-26T20:30 UTC, correct under the stated hypotheses.
I reviewed the submission for Yin as an isolated agent outside proof development.
I formed my judgment from the fixed mathematics, the relevant Task contract and the mathematical inputs without drafts, proposer discussion, defenses or prior findings on C2003.
I then checked the selected decisions and review coverage of the direct dependencies.

### The two ranges and the singular projections

For \(Y\in\mathcal L\) scaled by \(c\), both \(Y\) and \(cY\) satisfy the precise integrability hypothesis of C1504 even when the conjugator has neither logarithmic tail integrable.
Their common Brown probability gives equal mass to all the disjoint annuli \(c^j\le |w|<c^{j+1}\) for \(j\in\mathbb Z\), so it is \(\delta_0\).
The potentials at zero and one give full logarithms \(-\infty\) for \(Y\) and zero for \(1-Y\).
In particular, for an affiliated unit of this kind \(Y^{-1}\notin\mathcal L\).
For (4), if \(|B|\ge d>0\) on a spectral set of probability \(r>0\), the positive logarithm of the tensor has integral at least \(r\tau\log^+(d|A|)\) by the product law.
This controls \(\tau\log^+|A|\) up to a finite scalar correction.
Interchanging the factors and using the upper bound by the sum of the positive logarithms proves both implications, also for the nonzero cut operators used later.

The conjugator \(S\otimes1\) gives the unconditional invertibility in C1988 and, under (1), the common idempotent and all the nonzero parameters.
The low and high masses in C1988 (2) squeeze \(\tau(Q_k)\) to \(\tau(p)\).
On the invariant range, the restricted \(k\)-th power extended by zero equals \(X^k p\) and tends to zero in measure.
The polar multiplier in the proof is contractive because it inverts the modulus only above one.
Thus \((1-Q_k)p\) tends to zero in measure and in \(L^2\) by its unit norm bound.
Indeed
\[
 \|Q_k-p\|_2^2=\tau(Q_k)-\tau(p)+2\|(1-Q_k)p\|_2^2.
\]
The inverse has the complementary idempotent by C1988, with \(S^{-1}\otimes1\) as expanding conjugator.
This gives the second limit without identifying \(p'\) with \(1-p\).

### Invariance and integrability of the cuts

The first-factor expectation is an orthogonal projection in \(L^2\).
For the spectral cuts at a continuity point \(s\), the squared error of a continuous approximation taking values in \([0,1]\) is bounded by the mass of its transition interval.
The limiting spectral law gives arbitrarily small such bounds on shrinking intervals with atom-free endpoints, by polynomial approximation and weak convergence.
This gives \(e_{k,s}\to e_s\) in \(L^2\).
The sections of \(Q_k\) are nested even when the second law has atoms.
Normality gives the trace bounds on the meet of the sections of mass \(>s\) and the join of those of mass \(\le s'\).
Every section in the second family lies under every section in the first, proving both inclusions in (7) for their difference of mass at least \(s-s'\).

Put \(L_k=(1-e_{s'})\otimes f_k\), \(H_k=e_s\otimes f_k\) and \(D_0=D\otimes1\).
By (5), (7) and the cut convergence, \(L_kp\) and \((1-p)H_k\) tend to zero in \(L^2\).
The four choices of \(D_0\) commute with \(X\) up to nonzero scalars, hence preserve \(pU\) by C1988.
Consequently
\[
 L_k D_0 H_k=L_kpD_0H_k+L_k(1-p)D_0(1-p)H_k\longrightarrow0
 \quad\text{in measure}.
\]
Here multiplication by fixed affiliated operators is continuous in measure, and moving contractions preserve vanishing by the decomposition into small norm and small rank in C1504.
For any positive threshold the singular tail on the left equals the tail of \((1-e_{s'})De_s\) times \(\tau(f_k)\).
This proves vanishing of the first factor for each fixed pair of cuts before taking \(s'\uparrow s\), where absence of an atom at \(s\) gives the required complement.

For the positive slice \(Z\) in the proof and \(h_d=\mathbf1_{[d,\infty)}(Z)\), traciality gives
\[
 \tau(1-h_d)\ge\tau(f_k)-\tau(h_df_k)
 \ge s-s'-d^{-1}\|(1-p)H_k\|_2^2.
\]
First sending \(k\) to infinity and then \(d\) down to zero gives the fixed nonzero kernel projection \(f\).
The same square norm with \(f\) in place of \(f_k\) is exactly zero.
Thus \(e_s\otimes f\le p\), and \(Xp\in\mathcal L\) gives \(Te_s\in\mathcal L_M\) by (4) since \(Wf\ne0\), with the zero cut immediate.

The inverse gives the corresponding assertions for \(T^{-1}e'_t\).
On a nonzero meet of the two cuts, invariance under both operators and both inverses makes the restrictions of \(T,S\) affiliated units with the original dilation relation.
Both logarithmic tails of the restricted \(T\) would be integrable, contradicting the Brown calculation in the normalized corner.
Zero meet implies the trace sum bound by the join formula.
As the cuts decrease in threshold to zero their traces increase to the support traces.
Since \(\tau(A)+\tau(A')=1\), both positive differences between support and contraction have zero trace.
Faithfulness and equality of the \(L^2\) norms before and after projection now give \(p=A\otimes1\) and \(p'=A'\otimes1\).
At a full range (4) gives condition 1 or 2, and when both ranges are nonzero it gives \(W,W^{-1}\in\mathcal L_N\).

### The commuting multiplier

For (8) the upper triangular representation uses the invariant range and its orthogonal complement as a quotient.
The inverses preserve the invariant range as well, so diagonal blocks carry products and inverses to their counterparts in the corners.
Only nonzero corners enter the calculation.
The restriction of \(R\) has Brown probability \(\delta_1\) and its trace weight exhausts this atom in C1988, leaving \(\delta_0\) for the quotient.
Thus \(R_1\) and \(1-R_2\) are logarithmic units in the respective nonzero blocks.
The formulas for \(Y_1\) and \(Y_2^{-1}\) follow by inversion.
In particular \(Y_2^{-1}(1-R_2)=-R_2\), which verifies the order and sign in the second block of \(K\).
The blocks of \(J^{\pm1}\) are logarithmic, and commutation with \(C\) leaves the dilation factors \(c,c^{-1}\) on \(Y_1J_1,J_2^{-1}Y_2^{-1}\).
The Brown calculation therefore makes both diagonal blocks of \(K\) logarithmic units.
The inverse off-diagonal entry is \(-K_{11}^{-1}K_{12}K_{22}^{-1}\), in the ring since \(K=R+J(1-R)\) is in it.
Thus \(R K^{-1}=(1-YJ)^{-1}\in\mathcal L\).
The reverse implication uses \(YJ,J^{-1}\) with the same conjugator.

The old idempotent commutes with the new one by the resolvent limit.
On the two original idempotent ranges the forward and inverse products respectively are logarithmic with Brown probability \(\delta_0\).
For such a product \(B\), the potential of \((1-B)^{-1}\) at \(\xi\) is \(\log|1-\xi|\) by subtracting the finite logarithm of \(1-B\) from that of \(1-\xi(1-B)\).
The reciprocal identity thus gives distinct point masses for the new resolvent on the two old ranges.
Any nonzero opposite intersection would inherit both point masses by weighted corner additivity.
Writing \(E,F\) for the old and new idempotents gives \(E(1-F)=(1-E)F=0\) and hence \(E=EF=F\).
Taking \(J=1\otimes W\) proves the remaining equivalence, and a logarithmic \(X\) or \(X^{-1}\) gives respectively the full or zero idempotent by the same potentials.
Trace-preserving normal unital embeddings preserve singular laws and the measure limits, including the inclusion \(T\mapsto T\otimes1\).

### Opposite powers and ordinary fractions

With dilation \(c^m>1\), each of the three conditions would put both \(T^m\) and \(T^{-m}\) in the logarithmic ring by (4), since \(V^{\pm1}\) are unitaries.
The same contradiction excludes \(Z,Z^{-1}\) separately from the ring.
For \(ab\ne0\), write \(z=-b/a\).
The pencil divided by \(a\) is \(A(1-zZ)\) or \((1-zZ)A\), hence an affiliated unit.
A finite logarithm would give a logarithmic inverse, which multiplied by \(A\) on the right or left respectively would contradict (2).
At \(b=0\) a finite logarithm would put \(Z\) in the ring, and at \(a=0\) it would put \(Z^{-1}\) there.
All pencils have integrable positive logarithm and zero kernel, so the divergence in (3) is negative and persists on omitting zero.

In C1960 the two rows are inverse tensors, with first row \(P,Q\) or \(P,Q,(PQ)^{-1}\).
Conjugation by \(Q\) in the first slot gives \(\gamma P\).
The six-position permutations commute, so \(R^3=\alpha\) and both actions of C1990 are trivial.
The regular trace then gives an independent unitary \(q\), and \(X^{-1}q=u^{-1}\alpha(u)q\) uses the inverted first tensor with the inverse conjugator.
This excludes the resolvent hypothesis of C1990 for that lift only.
The construction presupposes the ordinary fractions and does not settle [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract).

### Source and review scope

I checked the selected uses against [R1955](Yin_R_A1955_v1.md#finding), [R1463](Yin_R_A1463_v1.md#finding), [R1927](Yin_R_A1927_v1.md#finding) and [R1957](Yin_R_A1957_v1.md#finding).
I accept the HS07 author-edition results at the statement and applicability depth documented in U001 and U002, including Theorem 2.7 and Proposition 2.24 with normalized corner traces.
I found no missing source input at these uses and did not re-audit the external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2003 v1 submission](../../claims/Yin_C_A2003_v1.md#decision-initial) | Fixed proposal of 2026-12-26T20:30 UTC and the six direct inputs below. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2003_v1.md#statement) | All parameters, the three alternatives, idempotents and embeddings, opposite powers, both pencil orientations including endpoints and the period constructions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2003_v1.md#argument) | Whole proof of (1)–(8), including the two limits of projections, moving and fixed cuts, invariant intersections, triangular inverse and idempotent comparison. |
| [Finding](#finding) | [C1988 v1](../../claims/Yin_C_A1988_v1.md#decision-reviewed-dilation-resolvents) | Unconditional affiliated invertibility, all parameters under (1), Brown weights, both restrictions, power limits, scalar commutation and inversion. |
| [Finding](#finding) | [C1504 v1](../../claims/Yin_C_A1504_v1.md#decision-reviewed-affiliated-similarity) | Arbitrary affiliated similarity of logarithmic operators and continuity of multiplication in measure by truncation. |
| [Finding](#finding) | [C1960 v1](../../claims/Yin_C_A1960_v1.md#decision-reviewed-sixth-power) | Ordinary fractions, ordered four- and six-position tensors, first-slot scaling and the two permutations. |
| [Finding](#finding) | [C1990 v1](../../claims/Yin_C_A1990_v1.md#decision-reviewed-six-summands) | The actions of the two basis elements, the fraction for the lifted letter and the precise resolvent premise of the six-summand conclusion. |
| [Finding](#finding) | [HS07 U001](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic ring, full determinant, inverse criterion and multiplicativity including zero determinant. |
| [Finding](#finding) | [HS07 U002](../literature/HS07/Yin_U002.md#hs07-u002) | Uniqueness by the full potential, scalar changes and the trace-weighted contributions of invariant restrictions and quotients. |
