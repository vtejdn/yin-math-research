---
author: Yin
---

# Integrated observation bounds for one real homomorphism

## Finding

At 2026-12-31T09:54 UTC an isolated agent outside proof development reviewed the entire statement and argument of C2720 v1 for Yin.
The agent read the fixed mathematics and the direct inputs bound below without prior findings, assessments, development discussion or author defenses.

**Mathematical finding.**
The proof establishes (1) and all the estimates (2)–(3) with the usual convention that an absolute height bound \(H\) is nonnegative.
There is a boundary issue if the support condition alone defines the allowed \(H\).
Take \(G=L\), let \(\psi\) be the first coordinate, and take \(r=0\) and \(a=0\).
The support is empty, so even \(H=-1\) satisfies that condition, whereas the proof sets \(h=0\) and uses \(\lim h/m\le H\).
Here \(R=0\), \(\beta_R=1\) and \(e_R=|D|\).
The set \(E=B_0\cap\{|D|\le e^{-1}\}\) has positive measure because \(F/F'\) is bounded and \(|d|\) can be arbitrarily small on open sets of the independent \(z,z'\) variables.
Thus the left side of (2) is at least \(\mu(E)\), and \(E\) is admissible in both tests for \(0\le T\le1\).
Every right side in (2)–(3) is zero at this \(H\).
The statement should specify \(H\ge0\) even for empty support.
For nonempty support the inequality on positions already forces this condition.

**Heights and affiliated products.**
Right cosets give copies of left convolution for the finitely generated subgroup, preserving matrix kernels, inverses by closure, trace and the subgroup Fourier coefficients.
The span of the relation vectors has a finite basis of integral vectors, so rational row reduction with the prescribed lamp values gives dense rational solutions in the real solution space.
Dividing out the common image generator preserves each ratio to the height of \(u\).
The maximum of finitely many absolute values converges, and the quantities being bounded are independent of this approximation.

The range of \(P\) is the graph of \(R^*\).
Polar calculus gives \(P_{22}=1-(1+R^*R)^{-1}\), hence complementary weights and weight one for normal \(R\).
Faithfulness of the trace and injectivity of \(A\) exclude any nonzero projection in \(M_{L_0}\) where \(E_{L_0}A\) vanishes.
In the affiliated algebra the two rows of \(P\) have second entry equal to the first times \(R\) on the right.
Thus \(P(D,-1)^{\mathsf T}P_E\) equals the first column of \(P\) times \((D-R)P_E\).
Its squared trace Hilbert norm is the integral in (1) by \(P^*P=P\) and trace preservation.
The first column is contractive, so the estimate holds whenever the right side is finite and is automatic otherwise.

Eliminating \(s,t\) with pivots \(K,K^*\) gives the block with rows \((1,-R),(R^*,1)\), invertible by elimination using \(1+RR^*\).
The input enters the first two equations and the output is \((x,g-y)\), giving exactly \(P\) with pivot order \(2+2r\).
Constants and adjoints stay in \([-h,h]\).
C2719 therefore yields \(d_P\le(6+4r)h\) even when \(R\) has infinite trace Hilbert norm.

**Moments and slices.**
Right multiplication by \(P\) followed by projection to negative heights kills the defining subspace of the defect, so the squared output on each basis vector is bounded by the squared distance to that subspace.
Summing counts \(g\) of negative height at \(0\le j<-\chi(g)\) and selfadjointness pairs the two signs.
This proves \(M(P)\le2d_P\).
The minimizing isometry gives \(Z^*Z=P\).
The circle difference formula counts \(|\chi(g)|\) by Parseval, and the product difference of the two contractions gives \(M(Z)\le2M(U)+2M(P)\le6d_P\).
Finite row truncations remain contractions and their squared sums increase to the full sums.

On each left coset the chosen residue of the height makes the first frequencies nonnegative and bounds each index by height divided by \(m\).
Parseval and nonnegative integration give (6) with a separable coefficient space.
Testing right multiplication by indicators first in \(y\) and then on the full torus gives the asserted slice mass and pointwise error from \(Z^*Z=P\).
Both factors of \(d\) have integrable logarithms and \(F'\) is bounded above and away from zero.
Consequently \(w\ne0\) almost everywhere and \(\log^-|w|\) is integrable.
For C2718 (2) the larger column has squared circle norm at least \(\beta/2\), so the coefficient logarithm costs at most \(\tfrac12\log(2/\beta)+\log^-|w|\).
Multiplication by \(\beta\) leaves a bounded entropy term and a moment cost at most \(2(m_1+m_2)\).
The pair norm is uniformly bounded, and the restriction to \(B_0\) follows after the whole-circle estimate.
This proves (2) with constants depending only on \(D\) and excludes zeros there up to null sets.

**Integrated tests.**
Taking \(W^*\) preserves the height bound and realizes \(R^*\).
The maximum error has negative logarithm bounded by each individual negative logarithm, so complementary weights give the unweighted estimate on the same set.
For normal \(R\) the single weight suffices.
For trace \(L^2\) the scalar application of C2719 costs \((1+2r)h/m\) in integrated first moment for \(p\).
The isometry gives pointwise unit norm for \(p\) by indicator tests and preserves the squared error on every \(E\).
C2718 needs the moment only of this chosen combination, with coefficient \(1/w\).
Concavity bounds the remaining pair logarithm by \(\tfrac12\log(1+\|w\|_\infty^2+\|R\|_2^2)\).
In each case the supremum is decreasing in \(T\) and at most twice the measure in \(B_0\) where the error is at most \(2e^{-T}\), by the squared error bound.
At a point with error \(b\), integration in \(T\) counts length \(\max(0,\log(2/b))\le\log 2+\log^- b\), as required.

**Source scope.**
The cited project passages supply the coefficient, graph, Fourier identifications and two quantitative input statements used here.
I found no missing substantive source in these uses.
This review checks applicability at those interfaces and takes the input results as given.
It does not independently audit their full proofs, their underlying literature or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2720 v1 statement](../../claims/Yin_C_A2720_v1.md#statement) | All hypotheses and conclusions (1)–(3), including the empty support qualification. |
| [Finding](#finding) | [C2720 v1 argument](../../claims/Yin_C_A2720_v1.md#argument) | Whole proof, real height reduction, graph, moments, slice estimates and integration in all three tests. |
| [Finding](#finding) | [C158 v3 subgroup coordinates](../../claims/Yin_C_A0158_v3.md#subgroup-and-cyclic-coordinates) | Right coset inclusions and affiliated units for arbitrary discrete groups. |
| [Finding](#finding) | [C2622 v1 lamp operations](../../claims/Yin_C_A2622_v1.md#operations-on-the-lamps) | Formula (5), bounds on the positive factors and the zeros of the binomials. |
| [Finding](#finding) | [C2712 v1 graph matrix](../../claims/Yin_C_A2712_v1.md#a-bound-on-the-measure-for-sparse-rows) | Matrix (4) and order of its entries. |
| [Finding](#finding) | [C2712 v1 graph argument](../../claims/Yin_C_A2712_v1.md#the-projection-and-the-finite-row-tests) | Graph of the adjoint and bounded entries by polar calculus. |
| [Finding](#finding) | [C2712 v1 Fourier pairs](../../claims/Yin_C_A2712_v1.md#estimating-each-fourier-pair) | Left cosets and right multiplication in (6). |
| [Finding](#finding) | [C2716 v1 first circle](../../claims/Yin_C_A2716_v1.md#frequency-intervals-on-the-first-circle) | Branch on the observed region and logarithmic integrability of the scalar factor. |
| [Finding](#finding) | [C2718 v1 statement](../../claims/Yin_C_A2718_v1.md#statement) | Estimate (2) for both analytic pairs and their normalized combinations. |
| [Finding](#finding) | [C2719 v1 minimum](../../claims/Yin_C_A2719_v1.md#an-exact-minimum) | Defect, minimizing rows, first moment and strong isometry identity. |
| [Finding](#finding) | [C2719 v1 Schur bound](../../claims/Yin_C_A2719_v1.md#a-bound-for-schur-complements) | Formulas (3)–(4) for the bounded graph and for the trace square integrable scalar. |
