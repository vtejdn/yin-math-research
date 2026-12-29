---
author: Yin
---

# Five-coordinate entropy and two free factors with private columns

## Finding

At 2026-12-29T19:14 UTC I completed an initial independent mathematical review for Yin of [C2421 v1](../../claims/Yin_C_A2421_v1.md#decision-initial) through the initial decision, Git blob `2b089260bdbe0309540f8c5afe2fca11f2977444`.
I was a separate agent outside proof development.
I received the fixed proposal and the scope of the checks, then inspected its stated inputs and the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) without proposer discussion, defenses or prior findings on the proposal.

**Mathematical verdict.**
The argument establishes (2) and all cases of (3) for every indicated height and metric under the rational tests, and both inequalities in (4) for the stated rectangular stacks.
I found no gap.
The group hypotheses apply separately to the factors.
This restricted sign result does not settle the general lower-bound questions in A0006.

### Rational intersections and the minimizing metrics

C399 applies to the rational group ring by restriction of the assumed ranks.
In particular the ranks of the rational intersections and quotient images are integers.
For a rational quotient map \(\pi\) with kernel \(V\) and a rational subspace \(W\) downstairs, subtracting the ranks of \(\pi\) and its further quotient on \(P\) gives
\[
 d(\overline{\pi P}\cap W)=d(P\cap\pi^{-1}W)-d(P\cap V).
\]
The further quotient has the same closed image on \(\pi P\) and its closure.
Thus equality at \(V\) gives both smaller tests with unchanged density.
The weighted height inequality in both directions for a unimodular integer basis change preserves \(J\).
For the projection to the quotient the Schur metric gives a contraction, proving (5).
Pivoting on \(P\) gives \(\ell_P(B)-\ell_{P^\perp}(B^{-1})=\log\det B\) with the inherited traces.
Together with the dimension identity for \(V^\perp\) and height symmetry this proves (6), including preservation of strictness.

In the successive shortest basis put \(b_j=\log c_j-(j-1)\log(3/4)\).
The rounding estimate uses only shortest vectors in the successive quotients.
Since \(b_j\) is nondecreasing, summation by parts gives
\[
 \sum_j(r_j-\rho)b_j
 =\sum_{j<n}\big(j\rho-d(P\cap V_j)\big)(b_{j+1}-b_j)\ge0,
\]
where \(V_j\) is the span of the first \(j\) vectors.
Hence at determinant one (5) bounds \(J\) below by \(\binom n2\log(3/4)\), even without a lower bound on \(c_1\).
The penalized objective now has compact sublevels, and comparison with each fixed metric gives convergence to the unpenalized infimum.
The traced derivative uses \(B^{1/2}P(PBP|_P)^{-1}PB^{1/2}=P[B]\).
For \(n>1\), testing the difference of rank-one projections onto real unit eigenvectors for the largest and smallest eigenvalues of \(E(P[B])\) bounds its spectral spread by \(\epsilon\).
Its trace is \(r\), so (7) holds uniformly on unit vectors.

### Projection and constants

Write \(U\) for the chosen integer basis beginning with \(v\).
The normalized quotient map \(S=B_1^{1/2}\pi U^{-1}B^{-1/2}\), with \(\pi\) deleting the first basis coordinate, satisfies \(SS^*=I\) by block inversion.
Its kernel is the amplified line \(w\), so \(S^*S=I-ww^*\).
Before the metric change the rational line has zero intersection with \(P\) by (1), integrality and \(r<n\).
Thus the restricted Gram on \(P[B]\) has zero kernel and its logarithm is finite by C692 (7).
Polar decomposition of \(P[B]w\) transfers the trace integral of \(\log(1-t)\) to the single coordinate, since its value at zero vanishes.
Jensen gives the correction \(-\log(1-w^*E(P[B])w)\) as a lower bound, with limit \(-\log(1-\rho)\) even for varying \(v\).
The determinant \(1/c\) downstairs contributes \(-r\log c/(n-1)\), verifying both signs in (10).

Strictness on the full preimage gives (8).
For rank one it forces zero on proper quotient subspaces.
For rank two a positive intersection with a proper quotient subspace has rank one and forces \(2l\ge n-1\).
Thus the smaller estimate applies uniformly.
In dimension two the test excludes a rational line, exactly as required by C2415.
For rank one the loss from the squared minimum in dimension \(j\) is \((j-2)\log 2/(j(j-1))\).
At rank two in dimension four an equality splits into two rank-one planes, while strictness gives a quotient of corank one in dimension three.
In dimension five coprimality forces strictness, and the weak \(2\log 2\) in dimension four suffices.
Using the displayed series through \(j=30\) and its geometric tail, I bounded the rank-one excesses for \(n=3,4,5\) below by \(0.02831,0.03057,0.02341\), respectively.
The strict rank-two excesses for \(n=4,5\) exceed \(0.05889,0.00664\).
Complementation supplies the other ranks, and the zero and full projections give equality in (2).

### Width and singular blocks

The complex tests of C692 imply the rational ones.
In its sufficiency argument the scalar trial gives \(a(P[B])\ge-nH(\rho)/2\), so (2) gives C692 (8) on the tested subspaces.
The stable metric induction splits boundary lattices into smaller ranks.
At an interior obstruction the mixtures with zero and identity vary the trace for the scalar optimization at the same width, with the original height unchanged.
Balance would give the complex tests in that width.
Consequently the stable estimate and its application to each rescaled flag block need entropy only through the input width.
The construction on \(n^2\) coordinates for heights restricted from a free extension is unused.

C676 (1) on the full private domain and (5) with \(R_i,Y_iD\) give the first two bounds of (11).
Restricting to the complements of the private kernels and of \(\ker Z\) leaves the closed output \((R_1\oplus R_2)\oplus\overline{\operatorname{im} Z}\) unchanged.
The restricted map is injective and triangular there.
When \(\mathcal P(Z)\) is finite the diagonal logarithms add by C2415, and comparison of the output Gram operators on this same support gives the last bound of (11).
For \(\mathcal P(Z)=-\infty\) that bound is automatic, so no finiteness on the free product is presumed.
Zero common width already gives (4).

For positive common width C691 (17) compresses the positive summand with regularizer \(sD^*D\).
Pivoting on \(Q=\ker(Z_iD)\) costs \(2c_i\) once by (11).
The earlier prefix uses the integral injection \(D_0\) on \(Q_0\), giving \(d(Q_0)\log s\) after dropping a nonnegative height.
The middle quotient inherits stable rescaled blocks of width at most \(n\).
This gives (12) with empty blocks allowed and continuity at fixed \(B\) for \(s=0\).
The factor inclusions preserve the individual ranks, and coefficient conjugation and freeness over the matrix base permit the real infimum in C691 (5).
With regularization only on the first row, the prefix excess \(\delta\) in C693 (7) is at most \(\nu\) by the dimension formula and at most the first intersection dimension.
Integrating on either side of \(-\log s\) gives the lower bound \(\nu\log s-2(c_1+c_2)\) for the regularized Gram logarithm.
After kernel subtraction the decreasing positive-spectrum integral tends to \(2\mathcal P(Z)\) by monotone convergence after subtraction from a constant upper bound.
This proves finiteness and the claimed cost even for a singular stack.

### Source scope

I found the source coverage sufficient at the stated uses.
The accepted [KZ77 unit](../literature/KZ77/Yin_U001.md#kz77-u001), Git blob `b804658fc7b699b7e6982cde1dbbcb64ac4de5d6`, gives squared minima \((2D)^{1/3},(4D)^{1/4},(8D)^{1/5}\) as upper bounds for real positive forms of Gram determinant \(D\).
Here \(D=1\).
I relied on that inspection of §§13, 16 and 23 and checked the fixed project inputs at their uses.
I did not re-audit the original classifications or the entire proofs behind the accepted inputs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2421_v1.md#statement) | All ranks through five coordinates, rational tests, improved constants and both stack inequalities for arbitrary private sizes. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2421_v1.md#argument) | Whole proof through (12) and the singular limit, including equality, uniformity and width restrictions. |
| [Finding](#finding) | [C399 v4](../../claims/Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) | Integral ranks in the rational regular closure, intersections and closed images. |
| [Finding](#finding) | [C675](../../claims/Yin_C_A0675_v1.md#maps-between-subspaces) | Inherited traces, triangular factors and logarithmic additivity on supports. |
| [Finding](#finding) | [C676](../../claims/Yin_C_A0676_v1.md#decision-reviewed-heights) | Existence, complement symmetry, inequalities (1) and (5), and trace-preserving subgroup inclusion. |
| [Finding](#finding) | [C691](../../claims/Yin_C_A0691_v1.md#decision-reviewed-free-sum-formula) | Real variational formula (4)–(5), fixed-metric continuity and positive compression (17). |
| [Finding](#finding) | [C692](../../claims/Yin_C_A0692_v1.md#decision-reviewed-entropy-bound) | Weighted maps, quotient metrics, shortest vectors, penalization, stable induction and the flag bound at bounded width. |
| [Finding](#finding) | [C693](../../claims/Yin_C_A0693_v1.md#decision-reviewed-free-products) | Regularized row proof (4)–(6), the altered kernel pivot, inherited blocks and the integration in (7). |
| [Finding](#finding) | [C2415](../../claims/Yin_C_A2415_v1.md#decision-reviewed-two-shared-inputs) | Rank-one base (1) and width-independent elimination (6)–(7) including singular private columns. |
| [Finding](#finding) | [Korkine and Zolotareff](../literature/KZ77/Yin_U001.md#kz77-u001) | Accepted real Gram bounds in dimensions three, four and five at determinant one. |
