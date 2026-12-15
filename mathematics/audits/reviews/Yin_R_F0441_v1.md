---
author: Yin
---

# Independent review of the two classes of external row changes

## Finding

At 2026-12-15T20:22 UTC an isolated Codex reviewer for Yin checked the statement and complete proof of [F0437 v1](../../claims/Yin_C_F0437_v1.md#statement) in the revision with the decision dated 2026-12-15T20:20.
The reviewer had no role in developing the proof and formed the mathematical findings from the candidate and Task scope before consulting the cited ledger passage for provenance.
No prior findings, development dialogue or defenses were used.
The proof establishes (3) with the stated quantifiers and constants.

### Analytic estimates

The identities \(H=J/d,\ dy=-Jc,\ dw=-bJ\) give the required representations.
Even without a direct bound on \(A\), the corner with no positive axes active bounds \(dA\) by the normalized determinant plus \(bJc\) there.
The three center bounds in (1) suffice for every normalization, including the inverse of \(d(y_i)_0(w_i)_0\).

For a nonzero numerator or denominator \(f\), the disk of radius \(1/2\) at any point of \(D_*\) contains \(D_*\) and stays inside the unit disk.
The submean inequality for \(\log|f|\) follows here by decreasing \(\tfrac12\log(|f|^2+\epsilon)\) to it, since the regularized functions have nonnegative Laplacian and hence increasing circular means.
The area ratio gives the factor four in (4) for the nonnegative log deficit.
For denominators its mean is \(o(n)\), so the proposed threshold is \(o(n)\) and leaves relative exceptional area \(o(1)\).
If the product of \(k\) quotients has exponent \(s\), the global upper bounds control the discarded area and (4) gives
\[
        \sum_{j=1}^k\log\sup_{D_*}|N_j|\le -sn/4+o(n)
\]
for the numerators \(N_j\), with a zero numerator settling the test immediately.
This implies the threshold \(s/(8k)\).
For a quotient holomorphic on the unit disk, global bounds on its numerator and denominator together with the denominator's center bound already imply a bound \(e^{o(n)}\) on the disk of radius \(3/4\).
Indeed the positive part of the log modulus has mean \(o(n)\) on the disk of radius \(7/8\) by the denominator deficit estimate there, and submean on disks of radius \(1/8\) bounds its supremum on the smaller disk.
This suffices for (4) on \(D_*\).
For the linear forms, the two crossed products have sum of exponent \(s\) and product of exponent \(2s\), so each root has exponent \(s\) by the pointwise quadratic bound.
With a fixed representation per coefficient, a single numerator failing the \(s/16\) threshold forces every numerator of the other form to pass it.

### Orientations

Mixed corner differences recover twice each off-diagonal entry on the positive axes.
Every nonidentity term of a five-axis principal determinant contains such an entry.
Rank at most four therefore gives the diagonal product exponent \(a\), which leaves at most four diagonals failing the \(a/40\) threshold.
Single differences recover the corresponding coefficients involving \(x_0\) on all retained axes.

Deleting the changed site preserves the cofactor in (5).
The block inverse gives the plus sign on \(y_iw_i\), and polynomial dependence on \(A\) covers a vanishing Schur value.
The difference of the two products has symmetric rank at most four and corner exponent \(a\).
The \(x_0^2\) coefficient first gives the scalar comparison, and after normalization the \(x_0x_r\) coefficients give the sum comparison.
The identity
\[
 (P'-P)(P'-Q)=P'(P'+Q'-P-Q)+PQ-P'Q'
\]
then justifies the choice between the two orientations even when the factors coincide.
Using uncancelled numerators and countable dense evaluations gives Borel tests, with the fixed order resolving ties.
Comparison to one reference costs at most eight axes per pair.

### Row extraction and uniformity

Put \(U=[e_i,v]\), let \(V\) stack \(u,e_i^{\mathsf T}\), and write \(K=I_2+VHU\).
Eliminating either diagonal block of \(\left(\begin{smallmatrix}Y&U\\-V&I_2\end{smallmatrix}\right)\) gives \(\det K=d'/d\).
Multiplication gives \(Vy'=K^{-1}Vy,\ w'U=wUK^{-1}\) and \(s'-s=wUK^{-1}Vy\), verifying all signs in (7).
On \(P=0\), the first equation controls \(D\widetilde p\) to exponent \(b_1\).
When \(D\) passes (2), its numerator cannot be the small factor since \(\tau=b_1/100\), giving exponent \(b_1/16\) for \(\widetilde p\).

Otherwise the last identity factors through four linear forms and has corner exponent \(a\).
The cube test costs at most four more axes before substitution, which leaves exactly \(\Delta\widetilde w'_i\widetilde p\).
Equation (6) and the invertible normalizations give exponent \(b_1\) for \(\widetilde Q\widetilde p\).
One of the thirteen tested axes survives, and there \(Q_r-P_r\) at zero has modulus at least \(e^{-\tau n-o(n)}\).
This excludes the small numerator alternative for \(\widetilde Q\) and forces exponent \(b_1/32\) for \(\widetilde p\).
Only the base member needs (2).

Multiplication by \(d^2(y_i)_0\) produces exactly (3), holomorphic and bounded by \(e^{o(n)}\) throughout the unit disk by the formulas for \(dy\).
The resulting supremum exponent \(b_1/256\) suffices for \(\nu=b_1/1000\).
Each coefficient after substitution uses a bounded number of terms, and each area intersection concerns only boundedly many estimates.
No error is multiplied by the family size, and the rates are independent of fixed \(m\).
For \(m\le12\) the stated exception allowance already covers every axis.

### Sources and limits

The cited ledger passage supplies the cofactor proposal and the Task gives the application context.
The proof uses direct algebra and elementary analytic estimates, with no outstanding substantive source dependency identified.
This review establishes the deterministic implication only.
It does not verify probabilistic selection of successful cubes or usable sites, or completion of F0012.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0437_v1.md#statement) | All hypotheses, uniformity, measurable partition and ordered-pair conclusion (1)–(3). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0437_v1.md#calculus) | Complete proof through the final supremum estimate, including the quotient and factor tests. |
| [Finding](#finding) | [Corners](../../claims/Yin_C_F0437_v1.md#corners) | Mixed and single differences, rank restriction and loss of at most four axes. |
| [Finding](#finding) | [Classes](../../claims/Yin_C_F0437_v1.md#classes) | Common cofactor, normalization, assignment of factors and comparison to the reference. |
| [Finding](#finding) | [Row](../../claims/Yin_C_F0437_v1.md#row) | Both rank-two update branches, substitution, surviving test, constants and quantifiers. |
| [Finding](#finding) | [Central cube](../../ledger/Yin_L_F0080_v8.md#cube) | Provenance of the external change and cofactor comparison only. |
| [Finding](#finding) | [F0012 Axis A](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Application scope only. No probabilistic or completion finding. |
