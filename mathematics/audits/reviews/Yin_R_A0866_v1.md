---
author: Yin
---

# One sequence for the normal summands of tracial group representations

## Finding

At 2026-12-20T08:53 UTC I independently reviewed the whole [statement](../../claims/Yin_C_A0909_v1.md#statement) and [argument](../../claims/Yin_C_A0909_v1.md#argument) of [C909 v1 as registered at 2026-12-20T08:49 UTC](../../claims/Yin_C_A0909_v1.md#decision-initial).
I worked in a separate agent context for Yin and had no part in proof development.
For this initial review I received the fixed claim, its mathematical inputs, the applicable rules and human requirements, with [A0009](../../tasks/Yin_T_A0009_v1.md#contract), [A0004](../../tasks/Yin_T_A0004_v2.md#contract) and [A0005](../../tasks/Yin_T_A0005_v1.md#contract) for scope.
I checked the claim and the relevant dependency arguments before consulting the findings on the input claims listed below.
I received no proposer discussion, defense or earlier review of C909.

The argument proves (1)–(3) and the assertion without inverse letters at the stated hypotheses.
I found no mathematical gap.
The sequence is chosen once per marked group and converges for each eligible trace.
Only the contractions in (1) carry the stated length, regular error and logarithmic conclusions.
This review makes no Task completion judgment or inference of a fractional canonical group rank.

### The uniform bound on infinite conjugacy classes

The identity lies in \(\Delta\), so the count by length starts at one and the weights sum to at most one even for a marking with repetitions.
Each average is a convex combination of unitaries represented by words of length at most \(3n\) for the terms retained at stage \(n\).
Taking the square \(T^n(g)^*T^n(g)\) doubles this length bound.
Thus \(0\le B_n\le I\), the same holds for \(P_n\), and multiplying \(k_n\) factors gives the claimed \(6nk_n\) bound with rational coefficients.

Pairing inverse conjugations and retaining the holding probability gives \(0\le T\le I\) on the Hilbert space.
Hence \(I-T^2\ge I-T\), and expansion of the \(2d\) squared differences gives \(8d\mathcal E_n\).
In the regular representation the coefficients form a finitely supported probability vector on the orbit.
Its maximum is at least \(c_n\) by summing \(f_n^2\le(\max f_n)f_n\).
Connectedness and infinitude give a finite simple path from a maximizer to a zero.
For an edge \(x\to sxs^{-1}\) its squared difference occurs in the norm for \(s\) at the terminal vertex.
These entries are distinct along the simple path, even with loops or repeated generator moves in the graph.
The neighboring sums contribute at most \(4c_n\) by \((a+b)^2\le2(a^2+b^2)\) and endpoint multiplicity at most two.
The telescoped difference of squares is \((\max f_n)^2\), so squaring the Cauchy–Schwarz estimate gives \(c_n^4\le32d\,c_n\mathcal E_n\).

Since \(0<c_n\le1\), applying \((1-x)^{-2}\ge1+2x\) at \(x=c_n^2/(32d)\) gives the increment \(1/(16d)\).
This is uniform in the starting point and the orbit.
The trace of each square in \(B_n\) is \(c_n\) for that orbit.
The two inequalities \((I-P_n)^2\le I-P_n\le k_nB_n\) now give (2), tending to zero since \(k_n=O(n^{1/4})\).

### The central projection and the increasing powers

In the generated tracial algebra the powers of the Hilbert space contraction converge strongly to the fixed projection by spectral calculus on \([0,1]\).
Any weak-star cluster point of the averaged word in the operator unit ball agrees with its \(L^2\) limit by pairing with bounded elements, dense in \(L^2\).
The zero energy identity gives commutation with every generator.
Central pairings are preserved, identifying the limit with the center-valued trace.
For contractions \(x,y\), \(\|x^*x-y^*y\|_2\le2\|x-y\|_2\).
This controls each fixed term, and the total weight past any fixed length \(R\) is at most \(2^{-R}\).
Thus \(B_n\to B\) in \(L^2\), and positivity with strictly positive weights identifies its kernel with the meet in C908, including the empty meet \(I\).

The finite marking gives countability and torsion-freeness makes \(\Delta\) abelian by the [finite-index center argument](../../claims/Yin_C_A0399_v4.md#the-torsion-free-case-and-the-applications).
In [C908](../../claims/Yin_C_A0908_v1.md#normality-and-the-projection-in-1) the unnormalized measure of this cut is dominated by the full restriction, hence is absolutely continuous here.
Its density applied after subgroup expectation gives the normal extension since the cut vanishes off \(\Delta\).
Conversely all smaller central cuts of a normally extending cut also extend by domination.
Averaging distinct conjugates forces vanishing off \(\Delta\) for all these cuts, hence vanishing of the central coefficients there on the original cut.
This checks maximality, including the automatic restriction for trivial \(\Delta\).

For \(\tau(q)>0\) the extension divided by \(\tau(q)\) satisfies the C896 modulus on positive contractions even if it is nonfaithful.
Applying it to the regular square \((I-P_n)^2\) and restoring the mass gives \(\tau(q(I-P_n)^2)\to0\).
The zero cut contributes zero directly.
On \(I-q\), for each fixed \(r\) the eventual bound by \((I-B_n)^{2r}\) uses only scalar calculus at \(B_n\).
Telescoping with \(2r\) factors gives the trace limit for that bound.
The resulting upper bound on the limsup decreases to zero since \((I-B)^{2r}\) decreases to \(q\).
Thus the two summands of the squared error vanish without any estimate on \(k_n\|B_n-B\|_2\).

Uniform polynomial approximation on \([0,1]\) applies to \(t\mapsto\log(1+(1-t)^2)\), giving the two values \(0,\log 2\) on \(q,I-q\) respectively.
For a regular restriction the cut measure is dominated by Haar, so the supremum in C908 (2) at \(c=1\) vanishes by testing also the empty set.
This gives \(d_1(\tau_G,\sigma)=1-\tau(q)\) with the regular law first as in [C897](../../claims/Yin_C_A0897_v1.md#two-scalar-observations).

### One choice without inverse letters

For the one-variable Haar law, C881 applies [Runge approximation](../literature/GW25/Yin_U001.md#gw25-u001) on disjoint compact rectangles with connected complement and rounds coefficients on a compact set.
It gives the required rational complex approximant to \(z\mapsto\bar z\) for each \(\eta_n\) chosen from the finite expansion alone.
In any one eligible representation the finite list admits a common density bound \(M_0\).
The correction to each substitution is supported on its own spectral projection of trace at most \(M_0\eta_n\).
The corrected substitution has norm at most two and differs from the inverse by at most \(\eta_n\).
Telescoping each corrected word therefore gives the stated total norm bound \(C_n\eta_n\).

Comparing the original substitutions with the corrected ones by a second telescoping gives one term per inverse occurrence.
Left and right multiplication cannot increase tracial rank by the range and kernel inclusions and equality of left and right support traces.
The range of a sum lies in the join of the ranges.
Thus the total rank error is at most \(D_nM_0\eta_n\), regardless of the norms of the original substitutions or commutation between different exceptional projections.
On the kernel projection of that error, of trace at least \(1-D_nM_0\eta_n\), the difference from \(P_n\) has norm at most \(C_n\eta_n\).
These estimates give convergence in [tracial measure](../literature/FK86/Yin_U001.md#measure-topology-interface) for every fixed \(M_0\), with no dependence on \(M_0\) in the polynomials.

For C834 the four nonidentity generators have Haar law under the regular trace by torsion-freeness and under every competing trace by regularity on the vertices.
The edge contains \(T=\Delta\).
Each competing rank is extreme and differs from the regular division rank, so [C908](../../claims/Yin_C_A0908_v1.md#distinct-extreme-ranks-and-the-test-amalgam) gives \(q=0\) for each competitor, while the regular cut is \(I\).
The pointwise quantifier matters even here.
For each fixed \(n\), C834 allows complexity \(k\ge12nk_n\), giving a competitor that agrees with the regular trace on \(P_n^2\) by the word moment bound.
Those regular values tend to one, precluding uniform decay on the competitors.

### Source scope

I checked the statement of [Morris and Peres, arXiv v2, Theorem 2, (9)–(11)](../../literature/pdf/MP05--arxiv-v2.pdf#page=3) against the [edition note](../literature/MP05/readme.md#yin).
Counting measure is stationary by symmetry, the holding probability is at least \(1/2\), and any finite nonempty set has an outgoing move of weight at least \(1/(4d)\).
Thus the profile at volume \(s\ge1\) is at least \(1/(4ds)\), giving an integral bounded by \(O_d(\epsilon^{-2})\) and the comparison rate at return time \(2n\).
The constants in (2) follow from the local argument.
I used [R865](Yin_R_A0865_v1.md#finding), [R853](Yin_R_A0853_v1.md#finding), [R838](Yin_R_A0838_v1.md#finding) and [R788](Yin_R_A0788_v1.md#finding) for the unchanged inputs at the scopes below.
I found no unresolved source use and did not re-audit the original external proofs.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0909_v1.md#statement) | Both sequences, all hypotheses, word length, regular estimate, maximal normal projection, logarithmic limit and all C834 parameters. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0909_v1.md#argument) | Whole proof including the orbit estimate, central limit, separate treatment of increasing powers on the two cuts and simultaneous inverse replacement. |
| [Finding](#finding) | [C908](../../claims/Yin_C_A0908_v1.md#statement) | Kernel meet, maximality under absolute continuity, regular restriction in the comparison and both cuts for the amalgam. |
| [Finding](#finding) | [C896](../../claims/Yin_C_A0896_v1.md#a-normal-representation-controls-every-matrix-size) | Absolute continuity of the normalized nonzero cut on regular positive contractions. |
| [Finding](#finding) | [C881](../../claims/Yin_C_A0881_v1.md#polynomial-density-for-an-arbitrary-scalar-law) | One-variable Haar approximation in measure with rational complex coefficients. |
| [Finding](#finding) | [C834](../../claims/Yin_C_A0834_v1.md#simultaneous-alternatives) | Marking, regular edge and vertex restrictions, extreme competing ranks and bounded word moments. |
| [Finding](#finding) | [MP05](../literature/MP05/readme.md#yin) | Infinite stationary measure comparison at the statement and applicability level. |
