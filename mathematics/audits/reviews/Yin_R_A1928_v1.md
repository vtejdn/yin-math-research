---
author: Yin
---

# Intervals in logarithmic singular laws and the support of fractions

## Finding

At 2026-12-26T13:44 UTC I independently reviewed for Yin the full statement and argument of [C1961 v1](../../claims/Yin_C_A1961_v1.md#decision-initial), dated 2026-12-26T13:43 UTC.
I worked in a separate agent context with no role in the development or repair of the proof.
I formed my mathematical judgment from the fixed text, the relevant Task contracts and the mathematical inputs before checking the selected decisions and review coverage of the dependencies.
I received no development discussion, author defense or prior verdict on C1961.

**The argument proves all three assertions**, including uniformity over the centers, both orientations of the fraction and the absolute choice of the coefficient proportion.
The growth hypothesis on the clipped integrals enters only in part 2.

### Spectral comparison and endpoints

The common intersection of three spaces is trivial when we take the strict high space for one modulus with a finite upper cutoff, the low space for the other modulus and the kernel of the difference.
Both operators act on that intersection and agree there, whereas their norm inequalities are incompatible on every nonzero vector.
The trace inequality for intersections and normality on removing the cutoff give the rank bound in either direction.
Multiplication on either side cannot increase the rank of the discarded part, by range inclusion and adjunction.
Thus cutting the middle operator at \(t\) leaves a bounded product of norm at most \(abt\) and an error of rank at most the high mass at \(t\).

For \(HXH^{-1}=e^D X\) the cuts on \(H,H^{-1}\) lose at most the sum of the masses of \((b,\infty)\) and \((-\infty,a)\) for \(\log|H|\).
Indeed the polar unitary identifies \(|H^{-1}|\) with a unitary conjugate of \(|H|^{-1}\).
The norm bounds cost \(b-a\) in the logarithmic threshold.
Subtracting the strict high mass at \(t\) leaves precisely the mass on \((t-h,t]\), where \(h=D-(b-a)>0\).
Every interval of length below \(h\) fits there with \(t\) its supremum, even when both endpoint atoms count.

For \(v=(i,j)\) and \(w=(s,r)\), commuting \(Q^j\) past \(P^s\) contributes \(e^{djs}\) for all integer exponents.
Including the scalar factors gives \(e^{-d(ir-js)/2}W_{v+w}\), so conjugation by \(W_w\) scales \(W_v\) by \(e^{d\det(v,w)}\).
Inversion handles a negative determinant by reflection of the testing interval.
The strict length hypothesis excludes determinant zero.
With \(n=|v|\) and fixed \(k>C/d\) the comparator interval grows to the whole line for each of just two fixed laws, giving uniform escape.
Scalar multiplication translates the law.
Cutting the two outside units and, separately, their inverses gives the displayed upper and lower tail comparisons.
For a closed window \([u,u+Cn]\), subtracting the lower bound at \(u+Cn\) from the upper bound at \(u-1\) costs \(2\eta\) and increases the length by \(1+4\log K\).
This is absorbed by a larger fixed slope before letting \(\eta\) decrease to zero.

### The two estimates at quadratic scale

[C1328 (1)](../../claims/Yin_C_A1328_v1.md#truncation-on-both-sides) applies to these affiliated units with the same probability trace.
The bounded logarithmic part costs its absolute integral by the quantile bound of C1192.
Each outer factor moves the tails in one direction, so the possible increase costs at most \(T\) times the corresponding discarded mass by integration over just one side of zero.
Together these charges give subadditivity without any finite first moment, and reflection preserves the cost.
I checked this use against [R1281](Yin_R_A1281_v1.md#finding) and the [coordinate comparison in R1143](Yin_R_A1143_v1.md#rearrangement-and-multiplication).

The chosen \(k\) satisfies \(n^2|I|<dkn/2\) and \(k/n\le 2|I|/d+1/n\), including when \(|I|=0\).
The comparator is a pure power of a generator.
At \(T=dkn/4\) its outside mass costs at most \(k C_2/\sqrt T\), yielding the first inequality of (3).
At \(T=Rn^2\) the scalar in \(W_v\) costs at most \(dn^2/2\), and the letters cost at most \(2n C_2\sqrt T\).
Division by \(T\) gives the asserted uniform tail bound for \(R\ge1\).
For any weak limit the mass of an open enlargement is bounded by the lower limit of its masses, and shrinking the enlargement gives the interval bound even for a singleton.
A window of length \(o(n^2)\) has normalized length tending to zero uniformly in its location.

### Fractions and the two compactness arguments

Separate normalization changes only the free scalar.
In either product order, the cuts bound the retained product by \(K/\delta\).
The numerator loses at most \(K^{-2}\) by its unit squared norm, and the inverse denominator loses the singular mass below \(\delta\) of the denominator.
Inversion exchanges the factors and reflects the logarithmic law, proving (6) with the stated closed low intervals.
For fixed \(K,\delta\) the left side tends to one uniformly by (2).

Marking both lists together gives one quotient of a finitely generated free group by the normal subgroup of eventual relations.
If a positive power is eventually trivial then so is its base by torsion-freeness.
Distinctness within each list persists, so the two limiting squared norms remain one.
Word stabilization gives moment convergence for the squared moduli, whose spectra lie in \([0,k]\).
Polynomial approximation applied to continuous functions of the square root gives weak convergence for the moduli.
The upper limit of each closed low mass is at most the corresponding limiting mass.
Taking this limit in (6) before increasing \(K\) and decreasing \(\delta\) gives a sum of kernel traces at least one.
Both ranks are positive, so one lies in \((0,1/2]\) and its scalar kernel dimension lies in \([1/2,1)\).
This would contradict [A0001](../../tasks/Yin_T_A0001_v1.md#contract) already at matrix size one.

For [C27 (2)](../../claims/Yin_C_A0027_v1.md#four-point-rank), distinct ordered differences give rank at least \(4/7\).
A repeated difference covers the support by at most two right cosets of its infinite cyclic subgroup, hence the adjoint by at most two left cosets.
The [cyclic estimate](../../claims/Yin_C_A0019_v1.md#statement) gives full rank for one coset and an excess of at least \((2^{-31})^2(1/8)^2/2=2^{-69}\) for two.
I checked the constants and orientations against [R58](Yin_R_A0058_v1.md#whole-argument-finding) and [R50](Yin_R_A0050_v1.md#whole-argument-finding).
With \(\kappa=2^{-69}\), failure of a common \(2\delta\) threshold would give a marked limit of norm bounded away from zero with mass at least \(1/2-\kappa/2\) on every fixed closed interval \([0,t]\), \(t>0\).
Continuity from above contradicts the rank gap.
For the four largest entries the retained norm is at least \(\sqrt{1-\epsilon}\).
Intersecting the low spaces of the full operator and the discarded part loses at most \(\epsilon/\delta^2\) of trace and bounds the retained operator there by \(2\delta\).
Each low mass in (6) is therefore at most \(1/2-\kappa/4\).
Choosing \(2K^{-2}<\kappa/4\) makes the right side strictly less than \(1-\kappa/4\) uniformly, contradicting escape.
Only the onset of escape depends on the given pair and scale.

### Source scope

The cited sources cover the uses above.
C1192 supplies the comparison method also justified locally, and C1960 motivates the question through the three fractions \(P,Q,PQ\).
No closure under products of fractions is used.
The argument assumes no regular realization in parts 1 and 2 and constructs no sequence satisfying (4).
It gives no completion of A0001 or the [A0006 v2 determinant questions](../../tasks/Yin_T_A0006_v2.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1961 v1 statement](../../claims/Yin_C_A1961_v1.md#statement) | All three parts, including the moving centers, scale hypothesis, both fraction orders and the uniform coefficient proportion. |
| [Finding](#finding) | [C1961 v1 argument](../../claims/Yin_C_A1961_v1.md#argument) | Entire proof through (6), both limit arguments, the projection comparison and the consequence for scalar kernel dimension. |
| [Finding](#finding) | [C1328 v1 decision](../../claims/Yin_C_A1328_v1.md#decision-reviewed-complementary-losses) | Equation (1) for inversion and products of arbitrary affiliated units, with normalized trace. |
| [Finding](#finding) | [C27 v1 decision](../../claims/Yin_C_A0027_v1.md#decision-higher-moments) | Equation (2) for the uniform gap above half rank on at most four labels of any torsion-free group. |
| [Finding](#finding) | [C1192 v1 comparison](../../claims/Yin_C_A1192_v1.md#expansion-in-a-positive-direction) | Support for the local spectral argument and the ordering and rank estimates entering C1328. |
| [Finding](#finding) | [C1192 v1 quantiles](../../claims/Yin_C_A1192_v1.md#a-bound-for-changing-coordinates) | Cost of the bounded logarithmic factor in C1328. |
| [Finding](#finding) | [C19 v1 cyclic bound](../../claims/Yin_C_A0019_v1.md#statement) | One or two occupied left cosets for the adjoint in the repeated-difference case of C27. |
| [Finding](#finding) | [C1960 v1 statement](../../claims/Yin_C_A1960_v1.md#statement) | Motivation only, restricted to the three indicated ordinary left fractions. |
