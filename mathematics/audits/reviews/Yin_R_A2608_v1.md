---
author: Yin
---

# Independent review of the comparison of one phase with two independent phases

## Finding

At 2026-12-30T23:12 UTC an isolated agent who had no part in developing the proof reviewed the entire statement and argument of Yin_C_A2627_v1.
The initial inputs were the fixed mathematics, the relevant portions of the four Claims below, the original Task contract and the applicable rules.
The reviewer used no development discussions, author responses or prior findings.
The argument establishes (1)–(6) with the stated quantifiers, including the uniform comparison, the equivalence in the diagonal case and both examples.

In the lamp coordinates the two characters at \(g^{-1}\) give independent phases indexed by \(g\), with the same indexing on both sides of the convolution matrix.
The expected identity diagonal gives the scalar trace, and the two input copies have total trace two.
For C2449 the deterministic lower bound on the positive form is \(\delta I\), independent of the weight parameter \(h\).
Both rows are isotropic with logarithmic loss at most \(\log 2\) on unit vectors, since integration gives the logarithm of the larger squared coordinate.
With \(c_2=2\) this gives \(4\log 2\) for the two types together.
The change \(x=hs\) cancels the subtracted \(\log h\).
Right multiplication by the contraction \(J_x^{1/2}/\sqrt{1+x}\) takes \(M J_x^{-1/2}\) to \(M/\sqrt{1+x}\).
The scalar term in (7) is \(-\log\lambda+\log(1+\delta/x)\).
Its first summand offsets the loss from scaling on the unit interval in (8).

The shear kills the second coordinate of the penalized row.
The pivot is \(hI\) plus a fixed positive operator, so its inverse has norm at most \(1/h\) and its trace logarithm differs from \(\log h\) by \(o(1)\).
The off-diagonal blocks stay fixed, giving norm convergence of the Schur complement to the stated strictly positive block before \(\delta\) decreases to zero.
Both congruence calculations use the trace derivative on positive invertible paths.
The outer row and column each have norm \(\sqrt 2\), which yields the pointwise upper bound by singular counts.
Boundedness permits dominated convergence after division by \(\log a\) for \(a\ge 2\), including at zero singular values.
After the ranks agree, twice the integral of the positive part of \(d_a\) is at most \(2r\log 2\), and its signed integral is at least \(-2\log 2\).
Fatou's lemma therefore gives (2) even when both negative logarithmic integrals diverge.
The rank-zero interval is empty.
The negative part and every truncation are 1-Lipschitz on logarithms, and rank strictly above one puts more than one unit of mass above some positive cutoff for \(M\).

The finite Gram expansion keeps distinct labels on parallel edges and conjugates the coefficient and phases on reverse steps.
The independent and repeated phase expectations impose exactly the two stated tests.
Strong convergence of the compressions and their adjoints with the common norm bound justifies passing each moment through expectation, and compact support determines the law.
Right translation preserves the violation after rotation to a column.
Absolutely summable positive coefficients on the prescribed supports make the offending term persist with positive weight and prevent cancellation.
This proves necessity for equality for all such matrices.
For example, on the trivial group \(A=1,\ B=-1\) gives a violating two-edge walk, yet \(T=2u\) satisfies both bounds with \(r=1\).

For each color the coefficient of \(E_X n\) at \(H_Xx\) is the column sum on \(H_Xx\) minus the row sum on \(a_XH_Xx\).
Equality of the sums suffices by routing the finitely many integer demands to a vertex in each affected component.
The two sets of joint labels are disjoint when \(a_0\notin H\).
When they coincide, restriction to one joint component preserves both kernel equations.
The opposite color totals then give a balanced finite multigraph, and doubling the connecting paths in reverse joins its directed cycles without changing either count.
This verifies both implications of (5), including overlapping supports.
Common scalar subtraction preserves \(T\), with the comparison taken against the shifted matrix.
If one shifted entry is zero the remaining entry is multiplied by a unitary, up to sign.

In the first example, opposite successive powers of \(a_A\) with trivial intervening subgroup element retrace the same indexed edge.
Free product normal form therefore excludes a reduced cycle.
In (6) the \(z\) and \(z^2\) orbits force the two families of coset sums to vanish separately by finite support.
Each separate kernel contains a nonzero difference within a coset, whereas an alternating reduced cycle in the joint incidence graph would contradict freeness of \(b,c\).
The joint subgroup contains \(b,c,z\), and each original color has a square after identification because its two generators commute and are independent.
The two nonzero binomials have zero kernel on each infinite cyclic coset, giving rank two.
The base and lamp groups are torsion-free, hence so is their extension.

The cited project inputs support their uses.
The shear citation in C2627 points to the statement on two projections in C2449, whose proof contains the calculation at the more precise anchor bound below.
The singular count argument uses no determinant sign assumption, and C2470 supplies the introductory comparison only.
This review covers those interfaces without recertifying the full predecessor Claims or their source histories.
The estimates concern \(D\), the indicated cases of \(T\) and the leading singular interval of \(M\).
The general and torsion-free alternatives of A0006 v2 remain outside this finding.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2627 statement](../../claims/Yin_C_A2627_v1.md#statement) | All hypotheses, bounds, quantifiers, equivalences, shifted comparisons and examples. |
| [Finding](#finding) | [C2627 argument](../../claims/Yin_C_A2627_v1.md#argument) | Entire proof including the two limits, uniform logarithmic control, both walk implications, kernel characterization and examples. |
| [Finding](#finding) | [C1376 Fourier coordinates](../../claims/Yin_C_A1376_v1.md#fourier-coordinates-and-rank-comparisons) | Independent characters, convolution convention and trace on the two lamp coordinates. |
| [Finding](#finding) | [C2449 row estimate](../../claims/Yin_C_A2449_v1.md#rows-and-a-variational-bound) | Lower half of (1) with two independent length-two rows, deterministic blocks and constants in (7). |
| [Finding](#finding) | [C2449 shear](../../claims/Yin_C_A2449_v1.md#a-phase-between-two-projections) | Trace logarithm under shear and Schur elimination. |
| [Finding](#finding) | [C2423 singular counts](../../claims/Yin_C_A2423_v1.md#singular-counts) | Rectangular contraction comparisons in (1) and (8). |
| [Finding](#finding) | [C2470 two coefficients](../../claims/Yin_C_A2470_v1.md#two-coefficients-and-their-logarithms) | Background rank formula and shifted rank threshold. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace, omitted zeros and the restricted scope of the comparison relative to the original questions. |
