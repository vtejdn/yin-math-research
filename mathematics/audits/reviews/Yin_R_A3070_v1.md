---
author: Yin
---

# Independent review of the scalar unitary in C3075 v1

## Finding

At 2027-01-02T11:02 UTC an isolated agent for Yin reviewed the full statement and argument of C3075 v1, including the scope described in its introduction.
The reviewer had no part in developing the proof and received the fixed mathematics, the A0006 v2 contract and the specified upstream inputs without development discussion, defenses or prior findings on this argument.
I found no mathematical gap in (1)–(6) or in the stated reductions.
The review checks the use of the fixed inputs below and leaves their deeper dependencies outside its scope.

### Trace comparison

The right coset decomposition in C1093 applies to each direct extension, and its matrix relative inverse convention gives the entries of \(Y\) in the regular closure even for singular \(A\).
In the product trace the mean of \(w^{j-i}\) is \(\delta_{ij}\).
For bounded \(Y\), compressing \(g_c(kY)\) by the isometry \(v/\sqrt k\) gives trace \(\mathrm t g_c(kY)/k\).
The bounds by \(X\) and by \(c\) can be used separately on the two spectral spaces of \(X\), so no operator concavity is required.
For the other inequality the range projection \(Q\) of \(v^*P\) has trace at most \(\mathrm tP\) and retains all of \(v^*PYPv\).
Thus \(\tau(X-c)_+\ge\mathrm t(PYP)-c\,\mathrm tP\), and subtraction from equal finite first moments gives the required direction.
Decreasing nonnegative slopes give nonnegative coefficients of the truncations and the linear term on an interval covering both spectra.

For the passage to affiliated \(Y\), the column \((Y-Y_N)^{1/2}v\) has left support below \(\mathbf1_{(N,\infty)}(Y)\) and right support equal to the support of \(X-X_N\).
Write \(h_Z(c)=\tau\mathbf1_{(c,\infty)}(Z)\).
On the intersection of the space above \(c\) for \(X\), the space through \(c\) for \(X_N\) and the kernel of their difference, a nonzero vector would give incompatible quadratic forms.
One may first cut \(X\) off at finite spectral height, losing arbitrarily little dimension, since \(X_N\) is bounded.
In the reverse comparison positivity of the difference suffices even without the kernel constraint.
The projection dimension argument of C448 therefore gives
\[
  0\le h_X(c)-h_{X_N}(c)\le\mathrm t\mathbf1_{(N,\infty)}(Y)\longrightarrow0 .
\]
This works at atoms as well.
Bounded increasing continuous functions admit uniform step approximation including the tail, and truncating the values of an unbounded test gives the lower limit while tail domination bounds every approximant from above.
Spectral truncation on the matrix side gives monotone convergence.
In particular \(\tau X=\mathrm tY\) in the extended sense.
The same fixed column gives \(X=kY_{11}\) on scalar matrices and \(X=Y_{11}\) on the first corner, verifying the two respective equalities.

### Distribution and logarithm

The independent Haar parameter \(u\) commutes strongly with \(X\).
For each finite \(x\ge0\), \(r=x/(1+x)<1\), so the denominator in (1) is nonzero and the circle map and its inverse preserve null sets.
Mixing these equivalent probability laws preserves equivalence, hence \(1-V\) has no kernel.
The constant term of the conditional power series is \(r^j\), with convergence needed only at each fixed \(r\).
The half-angle formula gives the cutoff \((1+2x)d/\sqrt{4-d^2}\) for the absolute tangent of half the input angle, yielding \(f_d(x)\).
Subtracting \(f_d(0)\) before applying (2) accounts for the upper correction \((k-1)f_d(0)\).
For \(d\le1\), \(f_d(x)/d\le 2(1+2x)/(\pi\sqrt3)\).
Dominated convergence for finite first moment and the lower limit on each bounded spectral interval otherwise prove (4).

C3074 gives both conditional logarithmic means, with its radial domination covering the zero of \(1-u\) and the constant denominator case \(r=0\) immediate.
Integrating \(\log 2-\log |1-V|\ge0\) justifies conditioning even at infinite cost.
Nonnegative summation of \(-\log(1-r)\) then yields (5).
Each positive singular value \(s\) contributes \(\log^+(1/s)\) to the layer integral for \(L_-\) and gives \(s^{-2}\) for \(Y\) by polar decomposition.
The zero space contributes nothing to either integral, and \(A=0\) gives \(V=u\) and \(D=0\).
The scalar logarithm bounds and \(k\ge1\) give both outer constants of (5).

### Integral realization and quantifiers

For square injective \(A\), the final support of its polar isometry has full summed trace, giving \(CY=YC=I\) for \(C=AA^*\).
With \(a=1+u\), the joint spectral values of \(1+aX\) have real part at least one.
For \(H=(1+aX)^{-1}\), the pivot \(B=C+a vv^*\) satisfies \(BYv=v(1+aX)\) and \(v^*YB=(1+aX)v^*\).
Thus multiplication of \(Y-aYvHv^*Y\) by \(B\) on the left cancels \(a vv^*Y\), and multiplication on the right cancels \(aYvv^*\), giving \(I\) in each order.
The compression is \(X-aXHX=XH\), so the Schur complement equals \((1-u)H=1-V\).
The four blocks cost at most \(2,2k,k,\|A\|_{\ell^1}^2+2k^2\) in row order, with only the stated powers of \(u\).

At size at most \(n\) and coefficient sum at most \(m\), a lower bound \(-F\) gives \(D\le 2F+2n\log\max(1,m)+n\log2\), and \(D\le B\) gives \(\mathcal P(A)\ge-nB/2\).
The pointwise implications also follow when divergence is allowed, with the original input group fixed and the test evaluated on the prescribed extension.
C1397 part 1 at subgroup order one permits the injective restriction for the torsion-free class.
In part 3 bounds on injective inputs on the specified universal group exclude the failure alternative across all budgets, so equality of infima transfers the same lower bounds at each \(n,m\ge1\).
The zero coefficient budget is trivial.
This last argument concerns uniform bounds only.
Neither lower-bound question of A0006 v2 is decided by these reductions.

### Source scope

The indicated project inputs cover the substantive invocations in the proof.
[C1693](../../claims/Yin_C_A1693_v1.md#statement) concerns a different change of basis over a free product.
The coordinate constructions in [C1697](../../claims/Yin_C_A1697_v1.md#one-coordinate) and [C2212](../../claims/Yin_C_A2212_v1.md#adding-one-coordinate) are also comparisons only.
No freeness, gap assumption or determinant identity from those constructions is needed here.
I found no missing source premise for the new deductions and did not re-audit external source proofs or the full upstream chains.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C3075 v1 statement](../../claims/Yin_C_A3075_v1.md#statement) | All hypotheses, formulas (1)–(6), equality cases and reductions. |
| [Finding](#finding) | [C3075 v1 argument](../../claims/Yin_C_A3075_v1.md#argument) | Whole proof, including unbounded truncation, moment and logarithm limits, the pivot and uniformity. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace, omitted zero and the individual and uniform quantifiers for comparison only. |
| [Finding](#finding) | [C1093 v1](../../claims/Yin_C_A1093_v1.md#producing-the-half-projection) | Subgroup inclusion and closure under matrix relative inverses only. |
| [Finding](#finding) | [C448 v1](../../claims/Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold) | Bounded threshold comparison by projection dimension. |
| [Finding](#finding) | [C3074 v1](../../claims/Yin_C_A3074_v1.md#the-logarithm) | Haar logarithmic means at interior and boundary coefficients. |
| [Finding](#finding) | [C1397 v1](../../claims/Yin_C_A1397_v1.md#statement) | Applicability of parts 1 and 3 at trivial finite subgroup and the separate uniform quantifier. |
