---
author: Yin
---

# Independent review of the interval obstruction for scalar transfer

## Finding

At 2026-12-26T21:28 UTC I independently reviewed the entire [initial proposal of C2008 v1](../../claims/Yin_C_A2008_v1.md#decision-initial) for Yin in an isolated agent context.
I took no part in developing the argument.
I formed my findings from the fixed statement and proof, the relevant Task contracts, the mathematical inputs and the primary source for the free product step.
I then checked the six selected dependency decisions and the scope of their review bindings.
I received no development discussion, author defense or prior verdict on C2008.

**The proof is correct at the stated scope.**
It gives the interval estimate, both deletion bounds and separation in the full coset graph uniformly over the allowed splittings.
The only transfer assumption needed in addition to the prescribed data is exact right divisibility.
This is a necessary restriction on a proposed construction for [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract).
Existence of such transfers and the general lower bounds remain outside this finding.

### Arithmetic and rank

A kernel vector of the original split matrix \(A\) extends isometrically into the distinct input cosets.
Recombining all output parts puts that extension in the kernel of \(Y\), hence \(A\) is injective.
Each color gives a partial permutation with unitary entries, so the coefficient sum bounds the norm even with parallel edges.
C2006 (14) gives divisibility for every row before passing to the interval.
Subtracting the tail at \(b\) and cancelling \(h^b\) gives the finite rational \(t_b\) and recurrence (2).

Under the recursion from C1222 (7) the input in column \(k\) at stage \(i\) carries the scalar \((C'_{kk})^i/Q^i\) and the right factor \(h^i\).
The gates act on the left and the triangle entries commute with \(h\).
In the pivot calculation \(D_0\) cancels and the residual denominators divide \(Q\).
Thus the single stage path estimate in the proof of C2006 (11) applies before inserting the scalar power.
Clearing \(Qd_L\) still costs only \(\exp(O(P))\), since \(l_g=O(L^{\eta/4})\) and \(1\le|\det D_g|\le3^{l_g}\).
This gives (3) after summing over polynomially many positions.

The support bound after C2006 (13) applies entrywise in (2), even after cancellations.
In a fixed output row the number of occupied stages is bounded by the degree bound times the uniform bound per input.
Among the last \(M_0+1\) full blocks of length \(l\) there is an empty one whenever \(b>J\).
On it, \(t_j=t_{j+l}h^l\) would force a nonzero entry of \(t_j\) to have at least \(2^{l-1}>L^{C_2}\) sites.
For \(b\le J\) one can start at \(t_0=0\).
Thus each row starts at its own zero with \(j\ge e_b\), so the powers of \(Q\) and \(C'\) after scaling are nonnegative and at most \(J\).
On each left \(\Lambda\)-coset the map \(D_2\) of C2006 (8) preserves integer coefficients and satisfies \(D_2(fh)=f\) after removing the coset representative.
Iterating costs at most \((2-\sqrt3)^{-J}\) in trace Hilbert norm.
Polynomial support and Cauchy–Schwarz give (4) with one constant for all rows, stages and splittings.

For \(a\ge1\) the \(D\) original coordinates are absent from \(I\) and carry the injective diagonal \(a_\Delta-1\) on the prefix, since a square summable vector constant along infinite orbits vanishes.
The right factors converting the prefix to the input for \(T_a\) are invertible at each \(L\).
This gives (5) with all original output rows retained, including any that have become isolated.
Discarding \(u\) rows costs at most \(u\) units of rank.
The orthogonal complement of the closed range of \(B\) in the joint closed range is the closed range of \(qF\), giving (6).
Every interval term is killed by \(qRA\) on its input support.
Hence \(qRt_a=qRt_bh^w\), and scaling costs \(Q^{-w}\|C'\|^{e_b-e_a}4^w\) in (7), with \(0\le e_b-e_a\le w\).

### The two column constructions and the logarithm

For \(u\ge D\) the estimate is immediate.
Otherwise put \(d=D-u\).
Tree transport leaves the projected norm and rank unchanged and places each nonempty edge block \(B_c\) over the group of closed paths at its base input.
Isolated vertices have trivial group.
Left multiplication by \(q_c\) preserves the mutually orthogonal spaces on \(H_c x\).
The range of \(q_cF_c\) lies in the sum of the coefficient ranges since each summand \(q_cF_{c,x}x\) uses the unitary \(x\) on the input.
The direct sum of the closed block ranges contains the joint image.
This proves both comparisons in (8) without assuming \(F_c\) lies over \(H_c\).

Moving the blocks to separate factors preserves their individual traces.
In C976 (1) the constant coefficient is zero and the other coefficients are \(\widehat q f_i e_j^*\) with \(e_j\) the coordinate vectors in \(\mathbb C^d\).
Group normal forms give free Haar letters free from the coefficient algebra.
For any nonzero trial space some \(e_j^*\) is nonzero there, so all \(\widehat q f_i\) occur in the coefficient span and the trial value is at least \(d\).
The zero trial space gives \(d\).
Orthogonality of the different letters in each column gives exactly \(d\|qF\|_2^2\) in (9).
The coefficient sum counts each original coefficient at most \(d\) times.

With integral ranks, a single appended coefficient column changes rank by zero or one.
A zero increment leaves the closed range unchanged by faithfulness, so (8) permits selecting \(d\) increments within the original groups.
Their projected squared norms sum to at most \(\|qF\|_2^2\).
The logarithms then add over the separate blocks by trace preservation.
In both constructions the Gram matrix converts a square integral determinant bound to the required rectangular one since \(\mathcal P(M^*M)=2\mathcal P(M)\), omitting zeros.

The spectral subspace of \(|M|\) above \(K\) intersects the original input space trivially and thus has trace at most \(d\).
Inside the range support of \(M\), the complement of the range support of \(\widehat B\) has trace \(d\) and pairing \(\|\widehat q Z\|_2^2\) with \(MM^*\).
Its spectral weights are bounded by the full spectral measure, so putting mass \(d\) first at the lowest positive values can only reduce the pairing, including at a threshold atom.
Jensen on that mass contributes at most \(d(-w\ell+C_1P\log L+o(w\ell))\).
The remainder has mass at most \(n\), and the exceptional part above \(K\) costs at most \(d(C_1P\log L+O(\log L))\) beyond \(n\log K\).
Taking \(C_1P\log L\le w\ell/8\) absorbs both costs with room for the factor \(1/4\) in (1), also when \(K=1\).

### Deletions and separation

The mean ratio is \(O(N/(DP^2))=O(L^{-\eta/2})\) by bounded stage multiplicity, so the fraction above \(L^{-\eta/4}\) is \(O(L^{-\eta/4})\).
On the other intervals (1) forces \(u/D\ge1-4L^{-\eta/4}\log K\).
Deleting the neighbors of the chosen inputs costs at most \(K\) outputs per input and leaves those inputs isolated.
Every remaining closed path away from the isolated vertices also occurs in the graph obtained by deleting the chosen inputs, so the relevant subgroup properties pass down up to conjugacy.
Under [A0001](../../tasks/Yin_T_A0001_v1.md#contract), ranks are integral by subtracting kernel dimension from the input size in each torsion-free \(H_c\).
This conditional use suffices to force a violation of the determinant bound.

In the full graph the radius \(R\) ball has at most \((1+K^2)^R\) vertices.
The distinct cosets and bounded multiplicity control occurrences even if a shortest path leaves all the intervals.
The expected number of discarded intervals is at most \(2Kp^2 C_3N(1+K^2)^R/D\le pM'/4\).
The expected surviving count is therefore bounded below by a constant times
\[
  \min\left\{M',\frac{L^{3\eta/8}}{(\log L)^2}\right\},
\]
which exceeds \(L^{\eta/4}\) for large \(L\).
Deleting fewer than \(D/(2K)\) marked inputs per survivor leaves a required component, and every pair of surviving unmarked inputs from different intervals has distance greater than \(R\).

### Source scope

The selected decisions use the independent findings [R1973](Yin_R_A1973_v1.md#finding), [R1173](Yin_R_A1173_v1.md#finding), [R1441](Yin_R_A1441_v1.md#finding), [R934](Yin_R_A0934_v1.md#finding), [R646](Yin_R_A0646_v1.md#finding) and [R393](Yin_R_A0393_v1.md#determinants-and-center) respectively in the order of the dependency rows below.
Their bindings cover the uses checked here.
I checked the direct mathematical interfaces and relied on the fixed results for their underlying constructions.
For the sofic case I also checked and accept [Elek and Szabó, arXiv:1010.3424v2, Theorem 1, p. 2](../../literature/pdf/ES10--arxiv-v2.pdf#page=2) as used in [C695](../../claims/Yin_C_A0695_v1.md#the-quotient-by-the-normal-closure).
The edge group is trivial and hence amenable, and one iterates finitely often with the sofic component groups and infinite cyclic groups.
I checked the theorem statement and applicability without reviewing its original proof.
C451 gives the integral determinant bound directly by finite permutation models and upper semicontinuous truncation at zero.
I found no unresolved source requirement for these uses.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Initial proposal](../../claims/Yin_C_A2008_v1.md#decision-initial) | Fixed proposal dated 2026-12-26T21:25 UTC and its six direct dependencies. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2008_v1.md#statement) | All quantifiers, (1), both hypotheses, both deletion bounds, ambient separation and the conditional determinant violation. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2008_v1.md#argument) | Whole proof, including (2)–(9), the logarithmic comparison, uniformity, subgroup restrictions and random selection. |
| [Finding](#finding) | [C2006](../../claims/Yin_C_A2006_v1.md#decision-reviewed-free-divisibility) | Prescribed inputs, (7), (8), path costs for (11), support and longest words around (12)–(13), the simultaneous splitting (14), injectivity and tree transport. |
| [Finding](#finding) | [C1222](../../claims/Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | Diagonal and pivot factors in (5)–(8), denominator, growth and repeated stages. |
| [Finding](#finding) | [C1484](../../claims/Yin_C_A1484_v1.md#decision-reviewed-logarithmic-girth) | Fixed torsion-free group, link size and determinant, \(D,N\) and the saving in (1). |
| [Finding](#finding) | [C976](../../claims/Yin_C_A0976_v1.md#decision-reviewed-free-factor-rank) | Formula (1) for free Haar letters with bounded left coefficients over an arbitrary finite tracial algebra. |
| [Finding](#finding) | [C695](../../claims/Yin_C_A0695_v1.md#decision-reviewed-amenable-edges) | Trivial amalgam application in the proof of (2) to the finite free product. |
| [Finding](#finding) | [C451](../../claims/Yin_C_A0451_v1.md#decision-reviewed-determinants-and-center) | Omitted-zero determinant bound on the integral Gram matrix over the resulting sofic group. |
| [Finding](#finding) | [Elek and Szabó](../../literature/pdf/ES10--arxiv-v2.pdf#page=2) | Theorem 1, statement and hypotheses for the trivial subgroup. |
| [Finding](#finding) | [A0001](../../tasks/Yin_T_A0001_v1.md#contract) | Conditional rank implication only. |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Trace convention and comparison of scope only. |
