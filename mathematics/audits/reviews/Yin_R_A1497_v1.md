---
author: Yin
---
# Rationality tests with one finite-rank commutator

## Finding

At 2026-12-24T01:48 UTC an isolated agent independent of proof development reviewed the full [proposal through the initial decision](../../claims/Yin_C_A1538_v1.md#decision-initial) of 2026-12-24T01:46 UTC for Yin.
The reviewer examined the statement, argument and mathematical prerequisites and formed initial findings before consulting reviews of the prerequisites.
No proposer dialogue, author defense or previous review of this proposal was supplied.
The rank one classification, stabilized kernel criterion, fixed-size equivalences and both formulations of complete deletion pass.

The normalized trace gives \(1\) norm one in \(L^2(M')\).
In the tensor correspondence of [C1537](../../claims/Yin_C_A1537_v1.md#passage-to-hilbert-space), cyclicity moves \(X\) to the left of \(w\) in the second term, so the commutator has exactly the sign in (4).
Outer multiplication by \(a^{-1},d^{-1}\) takes a simple tensor to a simple tensor in the affiliated ring and gives \(1\otimes u-u\otimes1\) on the other side.
For nonscalar \(u\), slicing against functionals dual to \(1,u\) puts both in the span of \(v,vX\).
Thus \(v(A+BX)=1\), and the right factor has zero kernel and hence an affiliated inverse by finite trace.
Conversely \(v=(A+BX)^{-1}\) commutes with \(X\).
Expanding \(1=Av+BvX\) and \(u=Cv+FvX\) gives the coefficient \(BC-AF\) of \(vX\otimes v-v\otimes vX\).
Clearing both outer sides including \(u\) as in C1537 preserves the rank bound.
Scalars admit \(W=0\), including the degenerate case \(BC-AF=0\).

The [Gram elimination](../../claims/Yin_C_A0131_v2.md#linear-pencils-for-scalar-rational-operations) is written for bounded pencils and applies here to affiliated units as well, as observed in [C132](../../claims/Yin_C_A0132_v1.md#argument).
Indeed, for the first \(j\) columns \(B\) of a unit, \(B^*Bz=0\) implies \((Bz)^*Bz=0\), so \(Bz=0\) and \(z=0\) in affiliated columns.
Each leading Gram block is therefore a unit, and block elimination gives successive scalar units in the adjoint-closed division closure.
Their inverses suffice for the matrix inverse.
This covers even the potentially unbounded idempotents in the splitting argument.

For \(T=(X-\lambda)^s\), polar decomposition identifies the kernel and image modules with \(pU'\) and \(fU'\), so Hilbert space kernel stabilization is the one used in [C1537](../../claims/Yin_C_A1537_v1.md#splitting-and-balancing).
The complement \(q=1-e\) of the algebraic image projection satisfies \(qU'=pU'\), hence \(pq=q\) and \(qp=p\).
Then \(p(q+q^*-1)=q\), and the displayed square of \(q+q^*-1\) is at least \(1\), proving the inverse formula for \(p\).
Conversely \(T^*T+p\) is injective and its inverse gives \(f\) by inversion on the support of \(T^*T\).
Since \(pU'+fU'=U'\), any common kernel projection of \(p,f\) annihilates \(1\) on the left.
Thus \(p+f\) is injective and \(e(p+f)=f\) recovers \(e\).
On the two summands \(Ze+1-e\) acts by \(Z\) and the identity, so its inverse multiplied by \(e\) gives precisely \(D_\lambda\).
These calculations include \(s=0\) and \(T=0\).
By the [equalizer description](../../claims/Yin_C_A1537_v1.md#statement), each such \(D_\lambda\) belongs to \(E_X\), and every element of \(E_X\) is a polynomial in \(X\) and finitely many of these inverses.
This gives the claimed equivalence over all stabilized shifts.

For fixed \(k\), every power tested in property 1 has \(k\) columns.
For the reverse test \(X=Y^*Y\) has exactly the kernel of \(Y\), and \(a=d=X+p\) acts as the identity on that kernel and injectively on its complement.
The prescribed \(W\) interchanges the vectors \(p,h\) up to factors \(\tau'(p),\tau'(h)\), respectively, for the normalized trace \(\tau'\), and vanishes on their orthogonal complement.
It is selfadjoint, of rank two for a proper nonzero kernel and zero at either endpoint.
Using \(Xp=pX=0\) gives \(X\otimes p-p\otimes X\) and both fractions equal \(p\).
The calculation requires only positivity of the bounded multiplier.

For one marking, complex linearity gives (3) in both directions, including a zero family.
Allowing all markings permits adjoining the finite support of any group-ring scalar, and a scalar multiple of the identity contributes no commutator.
The [comparison with total rank](../../claims/Yin_C_A0189_v1.md#statement) concerns the choice of rank bound alone.
In [C137](../../claims/Yin_C_A0137_v1.md#the-number-of-auxiliary-vectors) the remaining kernel block has size at most \(k\) after deleting the two distinguished coordinates.
Conversely one row of the relative inverse supplies at most \(k\) auxiliary vectors for each projection entry after enlarging the marking.
This gives three vectors at \(k=1\), and taking every \(k\) exhausts finite-dimensional single-vector tests.

Finally [C131](../../claims/Yin_C_A0131_v1.md#which-rationality-is-detected) uses kernel projections of all \(x\in D\), including unbounded \(x\).
For a bounded rational \(X\), every stabilized power is in \(D\) at size one.
Conversely the spectral function \(t/(1+t)\) of \(x^*x\) gives the stated contraction in \(D\) with exactly the kernel of \(x\).
The rank two construction therefore tests every required projection.
The cited interfaces suffice at their indicated scopes, with no outstanding source correction identified.
This review establishes the reductions and leaves the universal torsion-free deletion question open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1538_v1.md#statement) | All rank bounds, fixed rational multipliers, matrix sizes, markings, auxiliary vectors and the positive contraction test. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1538_v1.md#argument) | Whole proof, including both tensor directions, affiliated splitting formulas, selfadjoint witnesses, endpoint cases and both deletion equivalences. |
| [Finding](#finding) | [Marked equation](../../tasks/Yin_T_A0003_v3.md#contract) | Fraction conventions, existential witnesses and scope of deletion only. |
| [Finding](#finding) | [C131 v1](../../claims/Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Full deletion and kernel projections of arbitrary elements of the division closure. |
| [Finding](#finding) | [C131 v2](../../claims/Yin_C_A0131_v2.md#decision-division-closure-criterion) | Scalar Gram pivots and their applicability to affiliated matrices. |
| [Finding](#finding) | [C137](../../claims/Yin_C_A0137_v1.md#decision-two-vanishing-tests) | The dimension bound, enlargement of markings and passage to all sizes. |
| [Finding](#finding) | [C189](../../claims/Yin_C_A0189_v1.md#decision-low-witness-ranks) | Comparison with the sum of individual ranks only. |
| [Finding](#finding) | [C1537](../../claims/Yin_C_A1537_v1.md#decision-reviewed-drazin-equalizer) | Stabilized summands, Drazin generators, commutator sign and common outer denominators for bounded multipliers. |
