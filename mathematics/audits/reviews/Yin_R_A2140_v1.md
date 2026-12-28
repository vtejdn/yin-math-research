---
author: Yin
---

# Independent review of polynomial separation and growth of modular error powers

## Finding

At 2026-12-28T09:03 UTC an isolated agent for Yin reviewed the complete statement and argument of [C2175 v1 as proposed](../../claims/Yin_C_A2175_v1.md#decision-initial).
The reviewer had no part in development and received the fixed proposal, its required inputs and the governing instructions without development discussion, author defenses or prior review findings.
The argument establishes (1)–(4) and the associated recovery, congruence and attainability assertions for both choices of points.

### Incidences and confinement

The marked proportion in C1358 gives \(qr/m\ge q(s/q)^{200}>1\) on either set.
Its corrected product uses the transpose over the field before restriction of scalars, and the lifted numerical correction is invertible since its reduction is.
On writing row coefficients as columns, the right leg uses the transposed lifted multiplication blocks, precisely the second array in the simultaneous estimates of C1358.
Conditioning there preserves the probability tending to one.
For up to \(2q\) point blocks the Gram error has absolute row sums at most \((1+\epsilon)/4<1/2\), so the lower bound (5) holds also for sets extending beyond a line.

In the path convention of C1358 the vertex indexed by \(\bar g^{-1}\) goes to the vertex indexed by \(g_e^{-1}\bar g^{-1}\), corresponding here to right multiplication by \(g_e\).
On each \(xH\) this induces the required bijections on cyclic fibers since \(Z_0\) is central in \(H\).
The counts also hold separately at each individual label, with exactly one incoming leg per point at a tip.
The retained and discarded bounds thus compare \(\sqrt{(q-1)/2}\) with \(\sqrt{q/8}\) on the same input.
Taking adjoints of rows identifies the lower bound with one for \(V^*\) on columns, validating the inverse of \(VV^*\) and right multiplication by the displayed projection.

Each added apex charges at least \(q/3\) retained incidences to tips still exceptional at any later stage.
Their total capacity gives \(|A|\le 3(q+1)|S|/(q-2)\le4|S|\).
At termination at least \(q-1-q/3\ge q/2\) retained legs of each outside apex reach nonexceptional tips.
Including the discarded terms from \(A\) there still allows (5), leaving at most one discarded leg per outside apex in the error.
The resulting norm difference \(\sqrt{q/4}-\sqrt{q/8}>0\) proves (6).
Truncation of the minimizer costs at most \(\|V\|\|x_{A^c}\|_2\) in additional error, giving (7) for every linear combination on the same output set.

### Recovery and determinants

Apexes left over in a round account for \(q\) incidences each among at most \(|B|+q|B|/(q+1)\) discarded or unusable retained incidences.
Hence the remaining size contracts by a factor at most \(2/q\).
The selected components at one usable tip are distinct outputs of one rational inverse, and different tips read disjoint blocks.
If the inverse norms are bounded by \(K_0\), each residual update has norm at most \(1+K_0\|V\|\) and costs at most a factor \(d\) in common denominator.
The logarithmic round count therefore gives both bounds in (8), preserving finite support even on cyclic fibers.
The empty set costs no rounds.
When \(fP=0\), (6) confines the exact input to \(A\), so the procedure recovers it.
Otherwise the residual of an integral row has a nonzero coefficient in \(d^{-l}\mathbb Z\).
The residual operator vanishes on the image of \(A\), so (7) gives the claimed separation independently of heights.
Undoing the signed permutation costs at most \(t\) sites per original coset or individual label.

With individual labels, independence after projection ensures independence upon adjoining the \(a|A|\) image rows.
The joint integral Gram determinant is at least one.
Eliminating the added rows divides it by at most \(\max(1,\|V\|)^{2a|A|}\), and (7) costs at most \(C^{2j}\) in passing to the selected principal minor.
Both exponents are \(O(n)\).
The product of positive eigenvalues dominates this minor by the characteristic polynomial identity, including the empty product convention.

### Multipliers and powers

The projection has trace at least \(t-b>0\).
On each right coset of \(Z_0\), left convolution by a nonzero Laurent polynomial has Fourier multiplier nonzero almost everywhere.
Some row of \(T_hP\) is therefore nonzero, of norm at most \(p^{-h}\|Y_h\|_1\).
By (1), \(C\log(1+N(T_h))\ge h\log p-o(h)-\log C\).
The exponent can be fixed independently of the sequence, with the onset depending on its growth.
With a support-preserving lift of a residue solution, the resulting \(T_h\) uses at most one target coset plus \(|\operatorname{supp} V|\) cosets per multiplier coset, even if \(\Gamma\) does not normalize \(Z_0\).

For the specified \(L\), the logarithmic count of moment tuples is at most \((1+o(1))h^2\log h\), below \(L\log 2\).
Equal moments through degree \(h-1\) give the required integral divisibility by the falling factorial identities and monic division.
The telescoping product uses only \(UV=(1-\zeta)I_t-pD\) and centrality in \(H\).
Thus \(Q_hD^h\) realizes the projection equation without adding cyclic cosets to \(D^h\), also for \(p=2\).

### Sources and limits

The stated local interfaces match their cited passages, including the group presentations and infinite cyclic kernels in [C756](../../claims/Yin_C_A0756_v1.md#one-central-generator-for-all-the-faces) and [C765](../../claims/Yin_C_A0765_v1.md#one-determinant-level-with-the-compression) used through C1358.
C642 supplies a comparison with a different group and a central geometric sum.
The support count of C564 dominates \(N(M_h)\), so its sufficient smallness condition fails at modulus \(p^h\) for these targets.
The review accepts the inputs at these interfaces and does not reassess their full proofs, external sources, historical priority or Task completion.
The finite Gram estimate concerns only finite lists.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2175 initial decision](../../claims/Yin_C_A2175_v1.md#decision-initial) | Proposed revision and selected inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2175_v1.md#statement) | Both point sets, all allowed lifts and overgroups, estimates (1)–(4), exact recovery and short targets. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2175_v1.md#argument) | Whole proof including orientation, confinement, recovery, determinant and multiplier arguments. |
| [Finding](#finding) | [C1358](../../claims/Yin_C_A1358_v1.md#decision-reviewed-central-lifts) | Groups, corrected factors, orientation, transposed Gram bounds and conditioning. |
| [Finding](#finding) | [C642](../../claims/Yin_C_A0642_v1.md#decision-reviewed-all-precisions) | Central geometric sum and distance comparison only. |
| [Finding](#finding) | [C564](../../claims/Yin_C_A0564_v1.md#decision-reviewed-modular-products) | Support condition for the determinant application of (2). |
