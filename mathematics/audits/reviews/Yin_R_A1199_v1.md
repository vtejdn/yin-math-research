---
author: Yin
---
# Independent review of logarithmic limits for arbitrary sums of cyclic modules

## Finding

At 2026-12-22T06:58 UTC I found that the [argument of C1248 v1](../../claims/Yin_C_A1248_v1.md#argument) establishes its full [statement](../../claims/Yin_C_A1248_v1.md#statement) at Git blob `395d10aa529a22b30e41838e683a37a1425a9219`.
I reviewed the proof for Yin in a separate agent context and took no part in its development or repair.
I received the scope, human requirements, applicable rules and access to the mathematical inputs without proposer discussion or defense.
I formed the initial findings from the statement, argument and necessary mathematics before reading assessments or prior reviews.
This finding concerns the stated cyclic decompositions and gives no Task completion verdict.

### The scalar action and the two ends of an interval

Every nonzero cyclic summand is indecomposable by its one-dimensional top and nilpotence.
In C1247 the adjoint and Gram symmetries hold on the entire closed convex hull, and C990 recovers multiplicities because the conjugate dual has the same total dimension.
The generators and inverses give both required finite presentations.
At a first branching index \(k\), a summand of order at least \(2k\) loses at most \(k\) dimensions on applying the adjoint column to \(J^kB\), whereas branching strictly lowers the upper bound \(\dim J^{2k}B\le\dim B-2k\) for the other Gram rank.
At smaller order \(J^kB\) lies in the dual of the uniserial truncation of the dual summand, so cannot branch there.
This argument and the choice of a real combination avoiding the finitely many arrow kernels allow repeated dimensions.

The finite convex reduction in C1244 uses compactness of the limit set and the continuous weights of finitely many indecomposable types.
Its product rank therefore applies before imposing any condition on the layers.
In C1247 (3)–(4) the laws of the clipped logarithm admit subnets on the compact interval, preserving all rank limits.
The continuous exponents give the indicated integrals, and clipping at one changes the multiplier by a bounded multiple of \(e^{-L}\), including at the kernel of \(T\).
The formula for \(K_j\) follows by annihilation and complementary dimension, including \(K_0=0\).
For \(0\le a\le1\) the image of \(V_{(f-a)_+}\) under \(s_a\) is \(V_{\max(f,a)}\), and this preimage candidate contains \(V_{1-a}\), the full kernel in dimension.
For \(a\ge1\) the scalar vanishes.

Projected equations for the inverse images of complementary subspaces give the splitting of C1245 on the quotient.
Centrality preserves both parts, so taking the image or inverse image of a split subgroup works separately on each part.
The projection and kernel identities of C1244 allow zero-dimensional discrepancies throughout.
In particular intersection with one part respects sums as well as intersections of these split subgroups.

For (2), a cell \([b,c)\) with \(b\le c\) has size on a summand equal to the difference of the two terminal dimensions there.
Cutting by another terminal interval preserves this difference by modularity, and the complementary summands account for the remainder of the ordinary size.
Thus any finite refinement works and null sets cost zero.
After cutting at \((l-a)_+\), the two terminal subgroups for the portion that translates inside the interval have the same intersection with the scalar kernel.
Taking their images therefore preserves the difference on each summand.
The cuts for the two floors are available by shifting the endpoints \(0\) and \(r\) in both directions and clipping.
Writing the floor difference in terms of the two fractional parts gives \(r-2\delta\le a\le r\).
Translation by this integer multiple of \(\delta\) preserves the floor difference, so a point in two translated pieces would give the same shift and hence the same preimage.
The total length on each fiber stays \(w\), and at most \(2\delta\) lies below \(r\).
The symmetric difference thus costs at most \(4\delta\) on each summand after integration against the probability measure.
This proves (2) using only finite additivity on the summand.

### Matching with multiplicities

In length \(m\), \(K_i\) starts at position \((m-i)_+\).
Taking the minimum with \(2\) for the two endpoints in (3) leaves exactly the stated four positions.
The extra intersection defining \(U\) removes only \((n,0)\), and applying \(T\) to \(K_n\) leaves only \((n,1)\) modulo \(F'\).
Substitution in the spectral exponents gives both widths equal to \(\max(0,\min((n+1)x-1,1-(n-1)x))\), also for \(n=2\).

A map from length \(n-1\) contributing to length \(n\) must identify the source with the radical of the target.
In reverse it must identify the quotient by the last layer with the shorter target.
From \(n\) to \(n+1\) only the term from position zero to one survives, and the injection identifies the source modulo its last layer with \(JB'/J^nB'\) in the target.
In reverse the surjection identifies those intermediate layers with the radical of the target.
The two outer lengths cannot interact on this quotient.
At equal lengths a nonzero top coefficient gives an isomorphism, and subtracting the transported identification times that coefficient leaves only a possible step from zero to one at length \(n\).
Such a nonzero step identifies the source quotient with the target radical.
Consequently grouping the four positions by isomorphism class of their labels splits both subgroups over \(E\).
Equation (2) now compares precisely the two multiplicities for each label after multiplication by \(N\).

### Middle positions

In (4) lengths above \(n\) disappear by the first term of \(L'\), and lengths below \(n\) by the second.
At length \(n\) only position \(j\) remains, with all matrix units between isomorphic copies and zero maps between different classes.
Thus \(P_0\) is a split summand of positive dimension.
On the nonempty spectral intervals the maxima and minima in (5) follow directly from (1).
For the bounded image matrix \(Y\) of C1244 the relation \(K^*H^*=0\) there gives \(Y^*P^\perp=0\) on the product ring.
Thus \(s_cP\subset P^\perp\) in dimension forces \(r(s_cY^*Y)=0\).
At each singular value \(0\le s\le1\) the observation of \(e^{-(1+c)L/2}s\) is half that of \(e^{-cL}s^2\).
The kernel of \(s_{(1+c)/2}\) therefore gives exactly (6), without an assumption of equal layer dimensions.

For odd \(n=2k+1\) a nonselfdual chain forces every pairing map into its dual to increase position by at least one.
Since \(2k+1=n\), the entire \(Ev\) is isotropic.
In (5) the endpoints sum to one, so (6) puts its image in the last half.
Splitting gives \(P_0\cap s_\epsilon H=s_\epsilon P_0\) in dimension.
The first dimension loss is at most \(\epsilon\mu\{0<l<2\epsilon\}=o(\epsilon)\), including when \(l=0\) on a set of positive measure.
The maps between successive image quotients are onto in dimension, so at most \(\lceil1/\epsilon\rceil\) such losses exhaust \(P_0\), a contradiction.

For \(n=2k\), the dual of \(P(B)\) is \(JB^\dagger\) by annihilation and dimension.
If \(P(B)\) is not selfdual, no map from \(B\) to \(B^\dagger\) has image exactly this radical.
For \(Rv\in L'\), composing with the adjoint and the pairing map into \(B^\dagger\) still gives zero class in (4), excluding an isomorphism as well.
Since \(j=k-1\), the resulting increase by at least two gives the asserted orthogonality by \(2j+2=n\).
On every nonempty interval \(b\le1/2\), so \(s_{1/2-t}P\) lies in \(P\cap L'\) in dimension whenever \(P\subset s_tV\).
Iteration of (6) halves the deficit \(1/2-t\), which bounds \(d(P_0)\), again impossible.

### The converse and the example

Duality preserves length, so the phase construction supplies a nonsingular invariant Hermitian form for each length separately.
The annihilator identity follows by adding the complementary layer dimensions.
For odd length, signs on the individual middle lines give positivity.
The matched truncations give a shift whose adjoint has the same image and kernel, and the determinant between quotient and image has nonzero leading coefficient in the phase squared.
For even length the quotient form pulls back with radical \(J^{n-1}D\), so the selfadjoint intertwiner has image \(JD\) and gives the prescribed positive form on \(J^{k-1}D/J^kD\).
These are precisely the sufficient conditions in C1244, which need no complete reducibility.
The positive constant coefficient in the polynomial form permits the successive Hermitian congruences, and the square root germs realize the actions in the free coordinates of C1213.
An analytic pivot of order \(b\) contributes \((1-b/n)_+/p_n\) on the block, by C1221 after (15).
Taking \(n\) copies gives weight \(np_n/N\), including the trivial blocks at \(n=1\), for the same family on all rectangular tests.

In the example reversal of the basis intertwines each arrow matrix with its adjoint.
The two top ratios are distinct and the radical ratios exchange them, so item 2 forces equal counts independently of every other length.
The two displayed Hermitian coefficient matrices interchange the coordinates, with coefficient one for the first and alternating phases for the second, giving the asserted pair and verifying sufficiency.

### Source scope

I compared the applicable findings in [R1198](Yin_R_A1198_v1.md#finding), [R1195](Yin_R_A1195_v1.md#finding), [R1196](Yin_R_A1196_v1.md#finding) and [R1164](Yin_R_A1164_v1.md#finding).
Removing later decisions and restoring the initial selectors in memory reproduced all four reviewed blobs.
I also checked the relevant arguments and review coverage for [projected equations](Yin_R_A0940_v1.md#finding), [finite weights](Yin_R_A0948_v1.md#finding), [logarithmic ranks](Yin_R_A1163_v1.md#finding) and [analytic elimination](Yin_R_A1171_v1.md#finding).
I reused the source inspections for the [rectangular rank axioms](../literature/JZLA20/Yin_U001.md#rank-and-closures) and [bounded determinant multiplicativity](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) without re-auditing the original papers.
I found no unresolved source issue at the inspected uses.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1248_v1.md#statement) | All three finite conditions, both membership equivalences, multiplicities, separate lengths, block sizes, arcs and example. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1248_v1.md#argument) | Whole proof including variable widths, label invariance, both middle positions, positive shifts and the explicit pair. |
| [Finding](#finding) | [C1247](../../claims/Yin_C_A1247_v1.md#decision-reviewed-cyclic-summands) | First branching, dual multiplicities, common regular block and spectral identities (3)–(4) with repeated lengths. |
| [Finding](#finding) | [C1244](../../claims/Yin_C_A1244_v1.md#decision-reviewed-positive-layer) | Convex reduction, product rank, formulas, invariant forms, bounded image estimate, sufficient shift criterion and analytic realization. |
| [Finding](#finding) | [C1245](../../claims/Yin_C_A1245_v1.md#decision-reviewed-doubled-order) | Scalar action on subquotients and complementary summands in dimension. |
| [Finding](#finding) | [C1213](../../claims/Yin_C_A1213_v1.md#decision-reviewed-free-group-jets) | Free selfadjoint coordinates through finite order, including the two chains in the example. |
