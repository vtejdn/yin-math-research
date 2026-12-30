---
author: Yin
---

# Independent review of polynomial recovery from a single path

## Finding

On 2026-12-30T01:34 UTC I independently checked the full [C2505 v1 proposal](../../claims/Yin_C_A2505_v1.md#decision-initial) for Yin.
I was a separate agent outside proof development and received the fixed proposal and its input locators without development discussion, author defenses or prior findings.
I checked the statement and argument against the cited mathematical inputs and attribution passages.
The proof establishes all stated conclusions at the indicated scope.
I found no outstanding attribution issue.
This review accepts C2503 and C2498 at their stated interfaces and does not audit their full dependency chains or any Task completion.

### Spectrum and sharpness

Writing every sufficiently large exponent as \(i+hj\) with \(0\le i<h\) makes the bound \(2H^i s^j<1\) simultaneous for all columns and all those exponents.
At the first appearance of a position, the lower powers vanish there, so integrality excludes every such late appearance.
Balls of the resulting fixed radius have uniformly bounded cardinality by the degree bound \(H^2\).
The compression to each ball agrees with \(A\) on the cyclic subspace of its center.
Finitely many possible integer matrices up to ordering thus yield a common annihilator on a dense span, contradicting infinite spectrum.

The spectral theorem gives \(K\subseteq E\).
Even at either end of the cosine mesh there are two angles within \(3\pi/(2n)\), so two distinct levels supply roots within \(D\) by monicity.
When \(\delta>D\), the disk of radius \(D\) about \(z\) misses \(K\).
If both selected roots are real, the segment joining them lies in this disk.
For a nonreal root its conjugate need not be in the disk, but both distances to each real spectral point coincide.
Thus the quadratic factor is positive on \(K\) with the stated bounds in both cases.
The modification preserves the leading term even for \(dn=2\), and its norm lower bound forces \(\delta-D\le v(L+\delta+D)\).
Since \(v<1\), this gives (2).
The proposed \(n\) gives \(D,v=O_d(\eta^{1/(d+2)})\) using \(v^2\le n\eta/2\), and \(L\le2H\).
At zero excess, \(v=0\) and \(D\) tends to zero.

Applying this exact case to \(Q\) puts every root of every fiber in \(K\).
Counting multiplicities, the weights of the power sums in the mean and second moment are at most \(d-1\) and \(2d-2\).
Only the elementary symmetric function of weight \(d\) varies with the level, giving a constant mean and affine variance sum even at repeated roots.
The endpoint inequalities give \(|a|\le\eta\), and interpolation bounds the variance sum by \(d(d-1)(\eta+|a|)^2\).
The zero sum of deviations then gives \(|h|\le |a|+(d-1)(\eta+|a|)\), also for \(d=1\) where the variance vanishes.
At zero excess, equality on infinite \(K\) gives polynomial identity.
On the line the sum of all \(2d\) powers of each indicated nontrivial root of unity vanishes, giving signed perturbation \(1\) at every extremum except \(2\), where it is \(-(2d-1)\).
Compactness forces limiting maximizers to be extrema of \(C_d\), so the excess divided by \(\epsilon\) tends to one while the perturbation norm divided by \(\epsilon\) is \(2d-1\).

### Path, propagation and group applications

Only the two adjacent even sites can reach each odd site under \(P(A)\).
After switching signs the squared contributions there sum to at least \(4\sum u_j^2-2/m\), since the successive differences have squared sum \(2/m\).
The open ball about \(x_0\) is disjoint from the odd sites and beyond reach of all other even sites.
Its squared contribution is therefore bounded by \(\Delta\).
The same budget must absorb any excess at \(x_1\), at least \((2+u_1)^2-(1+u_1)^2\ge3\) if \(|c|\ge2\).
Since \(M\ge1\), (5) forces \(\Delta<1\), giving the unit pivot.

Every contributing walk of length \(d\) from \(x_0\) to \(x_1\) passes through \(E_j\) at step \(j\).
This gives the same signed pivot \(c\) in each row, with earlier entries zero by distance.
The two factors of each matrix entry require walks of length at most \(d\) from the respective centers, hence only the specified local data.
As \(E_j\le D_0\), the stated residual estimate holds.
For \(S_j=\sqrt\Delta+\sum_{j\le i<d}H^i|p_i-q_i|\) the triangular subtraction gives \(S_j\le(1+H^d)S_{j+1}\) and \(S_d=\sqrt\Delta\).
This yields (6) for the coefficients and norm below \(2.006<\rho\) for the symmetric integral \(Q(A)\).
The separate norm assertion of C2503 applies without an infinite component or infinite spectrum.

Choosing \(m\) first at zero excess gives strict slack and hence a positive tolerance by continuity.
A surviving product at distance \(4md\) forces equality in the distance bound for every subsegment, since any shortcut would shorten the full path.
In the absence of the integral polynomial, every block of \(4md\) powers therefore loses at least one unit of propagation, proving (7).
For the left regular group matrices, the recovered monic integral polynomials give integral images of norm at most two.
This supplies C2503 (2) with center zero, preserving its expression and uniformity conditions and its torsion-free requirement for ranks and tails.
It also supplies C2498 (2) with leading coefficient one for (4)–(6), including the case of zero continuous mass.
The periodicity comparison concerns the infinite components under C2500's hypotheses and is unused in the deduction.

### Attribution

I checked CSZ20, arXiv v1, pp. 1–5, in particular (1.4), Theorem 1.1 and (2.3)–(2.10).
At capacity one and extremal norm two the normalized polynomial there is the monic extremal polynomial and the inverse image is taken over \(\mathbb C\).
I checked KP10, Theorem 1.4 on p. 6 and the attribution to Cline on p. 29.
Rescaling the interval preserves the norm ratio, and the reciprocal of the quoted strong uniqueness constant is \(2d-1\).
These are attributions only.
I did not inspect Cline's original paper or audit the cited external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2505 initial](../../claims/Yin_C_A2505_v1.md#decision-initial) | Fixed proposal dated 2026-12-30T01:32 UTC and its selected inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2505_v1.md#statement) | All hypotheses and conclusions, including (1)–(7), sharpness, locality, parameter order and group applications. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2505_v1.md#argument) | Whole proof from the spectral lower bound through recovery, propagation and both applications. |
| [Finding](#finding) | [C2503](../../claims/Yin_C_A2503_v1.md#decision-reviewed-diameter) | Path estimate, separate norm gap and group matrix conclusions with center zero. |
| [Finding](#finding) | [C2498](../../claims/Yin_C_A2498_v1.md#decision-reviewed-branch-weights) | Single polynomial hypotheses and law, arithmetic and logarithmic bound (4)–(6). |
| [Finding](#finding) | [C2500](../../claims/Yin_C_A2500_v1.md#statement) | Comparison with the all-pairs hypothesis only. |
| [Finding](#finding) | [CSZ20](../literature/CSZ20/readme.md#yin) | Capacity-one attribution and full complex inverse image. |
| [Finding](#finding) | [KP10](../literature/KP10/readme.md#yin) | Secondary interval attribution and normalization. |
