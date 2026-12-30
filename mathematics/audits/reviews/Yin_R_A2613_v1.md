---
author: Yin
---
# The surviving range, the two degree bounds and the cost of the pivots

## Finding

At 2026-12-30T23:43 UTC an isolated agent outside proof development independently reviewed the entire Statement and Argument of [C2631 v1](../../claims/Yin_C_A2631_v1.md#statement).
The agent used the fixed mathematical texts listed below and the applicable rules, without prior findings, development discussion or author defenses.
The argument establishes (3)–(5) with the stated hypotheses, both sharpness assertions and the application to the replacement system.
The result leaves the general torsion-free questions of [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) open.

### The constant coefficient

By the affiliated image formula in [C453](../../claims/Yin_C_A0453_v1.md#conventions-on-modules-and-traces), the image of \(X^{t+1}\) is \(X\) applied to the image of \(X^t\).
Inclusion and equality of traces identify both with the module of \(p\).
The surjection \(Xp\) on this module has zero kernel there by dimension, which proves stability at every later power.
The factorization \(X^t=Y_t S^t\) places \(p\) over \(J\).
The polar part \(v\) of \(Xp\) is \(S\) times that of \(Dp\), so \(v\) has degree one when \(p\ne0\), with \(v^*v=vv^*=p\).
Since \(qXp=0\), compression to \(q\) respects powers of \(X\), so \((qXq)^t=0\) for \(t>0\).
Both \(p+W\) and its inverse \(I-qXq\) have constant term \(I\) and only nonnegative degrees.
Their logarithms are nonnegative by [C513 (2)](../../claims/Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) and sum to zero.

After the two height shifts the external diagonal has highest degree zero with the indicated conjugate of \(a\), and \(\deg R'\le b+l-h\le-t\).
The new last row before the polar multiplication is \((WR',WFp,q+WFq)\).
Subtracting \(L'q\) times it and adding \(pXq\) times it to the respective rows cancels precisely \(L'q\) and \(-pXq\), giving (6) after the column multiplication.
For \(t>0\) both \(WR'\) and \(WF\) have degree at most \(-1\).
Left multiplication by \(pX\) raises that bound to zero, and right multiplication by \(v^*\) lowers the degree by one on the surviving column.
Thus only the middle row can have off-diagonal constant terms, and only \(-Xpv^*\) contributes on its diagonal.
For \(p=0\) that row and column disappear, and for \(t=0\) the last row and column disappear with \(W=0\).
The same degree conclusion holds in both cases.

The constant matrix is injective by solving the outside rows first.
The middle diagonal has the positive singular distribution of \(Dp\) since \(v^*\) acts unitarily on \(p\) and \(S\) is unitary.
When both costs are finite, the diagonal inverses on the indicated supports belong to the logarithmic ring over \(J\).
Shears then give the sum of costs with the original summed trace, and C513 (2) applies with generator \(S^{-1}\).
If a cost diverges, common left regularization by the inverse square root in the argument preserves injectivity of the constant coefficient and gives bounded coefficients.
Every interval of length \(n\) then has rank \(n(k+r)\) by its triangular form with injective conjugate diagonal blocks.
The increments in [C509 (1)](../../claims/Yin_C_A0509_v1.md#statement) give rank \(k+r\) upstairs.
All the changes of variables preserve this rank.

For the nilpotent shift of length \(t\), the \((t,1)\) entry of the inverse is \(S^{t-1}\), cancelling the first example's entire Schur complement.
In the second example the first coordinate of the proposed kernel column gives \(1-S^{1-t}S^{t-1}=0\), and the other coordinates cancel successively.
These failures already work at \(t=1\).
Removing the perturbation in the second example gives logarithm zero on both sides.

### The integral systems

In \(Y_j\) the conjugation exponents increase from \(1\) to \(j\) from left to right, so the intermediate equations evaluate the factors from right to left.
Ordering the auxiliaries in evaluation order gives a triangular pivot with logarithm \(j\ell(K_D)\).
Removing it subtracts its full size from the integral rank, also when only external rows and columns are selected.
Starting at \(r\), there cannot be \(r+1\) strict drops through nonnegative integers.
Any earlier equality persists, giving equality at \(r,r+1\).
A fractional rank on a torsion-free \(J\) violates complex strong Atiyah, so [C1114](../../claims/Yin_C_A1114_v1.md#statement) gives divergence in that class, possibly on a different group.
Restoring \(K_0\) adds its finite logarithm by shears.
For each of \(a,DY_rY_r^\dagger\), the graph equations in [C516](../../claims/Yin_C_A0516_v1.md#a-single-graph-for-both-tails) also work on whole matrix blocks, imposing \(y=A^*w\) and \(A^*(Ay-v)=0\) for a relative inverse.
Thus the two integral output tests bound the negative parts even with kernels.
They use only the indicated bounded number of copies, coordinate equations, adjoints and conjugated input systems, which controls dimensions and coefficient sums independently of the remaining entries of \(T\).

Under the subgroup assumptions of (5), all the conjugated systems for the powers stay in the subgroup.
Unit increments of rank in the column selection follow from integrality and the one-column upper bound, and the same applies to the row selection by adjoints.
The chosen square has full rank \(r_j\).
At equal positive mass, the upper counts of [C2423](../../claims/Yin_C_A2423_v1.md#singular-counts) show that restriction can only decrease the positive part and increase the negative part.
The integral sign assumption on the full selected system therefore gives (7), with the zero-rank case following from \(\ell(K_D)\ge0\).
The same elimination on the system of \(a\) gives \(\ell(a)\ge-\ell(K_a)\).

The finite tails in (7) give logarithmic inverses on supports.
From \(t\) onward the kernels are nested with equal trace, hence coincide.
In particular \(X^{t+1}(X^t)^\dagger=Xp\) on \(p\), with inverse \(X^t(X^{t+1})^\dagger\) there.
For nonzero \(p\), [C2452 (6)](../../claims/Yin_C_A2452_v1.md#changing-a-logarithm-by-composition) applies at every subsequent step with the same positive mass.
Dividing the resulting affine formula by \(j\) makes the initial cost vanish in the limit and charges just one \(\ell(K_D)\).
For \(p=0\) the cost is zero.

### The clock and the scope of the inputs

On the selected spaces of [C2619](../../claims/Yin_C_A2619_v1.md#the-ordered-product-and-its-actual-positive-trace), multiplication by \(S^{m-1}\) cancels \(S^{-m}S\).
The instructions preserve time there, and the final identity gives \(Q_*R_\nu=Q_*\) there.
The unique marked position in [C2619 (1)](../../claims/Yin_C_A2619_v1.md#reading-the-position-by-two-finite-sums) gives the two selectors by \(p_0\) and \(S^{-1}p_0S\).
This restriction alone gives no injectivity assertion for the unguarded measured matrix.

In the separate replacement system the clock subgroup of time height zero is invariant under \(S\).
The rank and sign conclusions of [C2623](../../claims/Yin_C_A2623_v1.md#the-value-of-the-stack-and-integrality-of-its-systems) pass to it by subgroup inclusion.
Subtracting the selector pivot size gives integer rank for the scalar \(1-P\), hence rank one if \(P\ne I\).
There are fifteen internal coordinates, and each backward term has degree at most \(1-jm\le-15\) for \(j\ge1\), while \(m-1\ge15\).
This verifies both endpoints and excludes those periods from the two cost tests.
With the specified clock systems and \(\ell(K_0)\ge\ell(K_a)+\ell(K_D)\), (5) gives the sign for \(P\ne I\).
If \(P=I\) the internal identity instead leaves \(-\sum_{\nu=1}^5e^*e=-5\), giving the stated logarithm.
For an integral square \(M\) of order \(n\) and coefficient sum \(B\), nonnegative logarithm implies \(u\,\mathrm t\mathbf1_{(0,e^{-u}]}(|M|)\le n\log\max(1,B)\) for every \(u>0\).
The unrestricted cost in (4) can still diverge, for instance with \(S\) central and \(D\) the injective element of C1114, so \(p=I\).
This observation concerns the lower estimate only.

The direct mathematical inputs cover the uses above.
The statements of [C1437](../../claims/Yin_C_A1437_v1.md#statement), [C1440](../../claims/Yin_C_A1440_v1.md#statement) and [C1587](../../claims/Yin_C_A1587_v1.md#statement) serve as comparisons only.
I found no missing direct source for the argument.
This review did not re-audit the underlying literature, the proofs of the input claims as separate results or the reported search, and makes no novelty determination.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2631_v1.md#statement) | All quantifiers, degree and rank hypotheses, injectivity, sharpness, integral alternatives and costs. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2631_v1.md#argument) | Whole proof, including both logarithmic cases, all direct input uses and the backward-period application. |
