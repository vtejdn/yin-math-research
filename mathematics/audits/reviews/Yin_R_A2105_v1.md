---
author: Yin
---

# Algebraic singular laws with finitely many discrepancies in a lifted resolvent column

## Finding

At 2026-12-27T20:59 UTC I independently reviewed for Yin the full statement and argument of [C2136 v1 proposed at 2026-12-27T20:55 UTC](../../claims/Yin_C_A2136_v1.md#decision-initial).
I find the common field, both degree bounds and all three consequences proved at the stated scope.
I worked in a separate agent context and took no part in developing the proof.
I formed my judgment from the fixed proposal, the relevant contracts and the necessary mathematical inputs before checking the selected dependency decisions and their reviews.
I received no development discussion, author defense or prior verdict on this proof.

### The common field

In [C2132 (4)–(5)](../../claims/Yin_C_A2132_v1.md#zeros-of-the-free-coefficients) the two determinant derivatives divided by the positive determinant give the real and imaginary parts separately.
The first-order limit formula and elimination with coefficients as parameters give semialgebraic graphs over \(K\) for these functions, as checked at the derivative step in [R2101](Yin_R_A2101_v1.md#finding).
At a point where every nonzero defining polynomial is nonzero, all signs persist in a neighborhood, impossible on a graph.
Their product thus gives a nonzero equation on the positive ray and hence at the analytic germ at zero.
Algebraicity persists on combining the coordinates.
For any nonzero algebraic germ in use that extends analytically along this ray, a cleared irreducible equation has nonzero constant coefficient in the function variable.
The equation continues along the ray, so each zero is algebraic over \(K(\mathrm i)\), hence over \(K\).

Choose an integer propagation bound \(r\ge1\) from \(X_F\) itself.
With left steps the distance is \(|xy^{-1}|\), and right translations preserve both this metric and the resolvent blocks.
For \(m\ge2r+2\) both endpoints lie outside the middle ball in different directions.
Any two outside vertices in different directions are at distance at least \(2r+2\), so the compression of \(I+tX_F\) there splits by directions.
It is bounded below by the identity, and the resolvent is bounded below by \((1+t\|X_F\|)^{-1}I\).
Consequently elimination of the ball block in the resolvent gives the inverse of that compression, with zero cross block as required in (4).
All distances on the right of (4) are strictly smaller than \(m\).
The finite alphabet gives only finitely many initial coefficients through distance \(2r+1\), and the ball inverse uses just those coefficients by the adjugate formula.
This proves finiteness of the field even when the recursion is vacuous.

### The lifted equations

Strict positivity puts the distinguished input in each column.
The identity moves include every input among the possible outputs, and injectivity on \(S\) puts at most one input in any fiber.
A fixed projected output and a listed term determine the projected input, so each output sum is finite even for infinite \(S\).
Uncollected contributions remain present in this summation.
The discrepancies sum to zero in each fiber because the product downstairs equals the identity column.
Singleton fibers thus contribute nothing.
In a multiple fiber, the coordinates off the representative determine the remaining coordinate as minus their sum.
The columns of \(B\) realize exactly these choices, with \(WB=I_h\) and \(W\) zero on the lifted input space.

It follows that \(M(t_0)\xi_0=-a(t_0)\).
The determinant is analytic and algebraic with \(D(0)=1\), hence \(D(t_0)\ne0\).
The adjugate formula gives \(Z(t_0)=D(t_0)Y_0\).
Each coordinate of (5) is analytic along the ray and algebraic over the same base field, regardless of how the sites were chosen.
Thus one transcendental \(t_0\) forces every coordinate outside \(S\) to vanish identically, with no uniform bound needed on the individual equations.
The resulting column is square summable, and transport on \(S\) preserves its norm.
After summing over each output fiber the two ends of each column of \(B\) cancel, leaving \(D(t)e_\alpha\).
Uniqueness downstairs gives the desired column after division near zero.
This also covers \(h=0\) and avoids division at any later zero of \(D\).

### Degrees and consequences

For \(m\ge2r+2\), subtracting \(2r\) from the two distance bounds in (4) gives positive integers \(i,j\) of sum \(m-2r\).
The product length is at most \((2i-1)+1+(2j-1)=2(m-2r)-1\), including the inverse entry.
Only the distinguished coordinate is needed for the summed trace.
Its formula uses free distances at most \(2R\), since all sites in the correction and the identity have length at most \(R\).
One can take \(R\) integral by rounding down any real upper bound on the integer lengths.
For \(h>0\) the determinant has \(h\) resolvent factors per expanded term and the numerator at most \(h+1\), including the \(h-1\) from a cofactor.
Each costs at most \(4R\).
With the other denominators included, a summand costs at most \(4(p+1)R\le8pR\) for such a column, and at most \(4pR+1\) for \(h=0\).
This gives the stated bound even at \(p=0\).

Padding with the unit gives one denominator to the power \(8pR+1\) for the multiplication matrices.
Their cleared entries have degrees at most \(c(8pR+1)\).
The coefficient of \(Y^d\) in the determinant is nonzero since \(Q\ne0\) in a field.
The row of basis elements annihilates the pencil at \(Y=N/Q\) since multiplication acts on that row by the corresponding field element.
Taking \(t=-z\) gives (2) with \(C=8dc\).

An irreducible factor vanishing on the series has \(Y\)-degree \(e\) between one and \(d\).
By [C2134](../../claims/Yin_C_A2134_v1.md#statement) and [R2103](Yin_R_A2103_v1.md#finding), its bound \(O(u^{2/e})\) implies \(O(u^{2/d})\) and integrability against \(du/u\) at zero, without a torsion restriction.
Under the prime torsion condition, the singular atoms have rational masses, with rank equal to \(b\) minus the zero mass.
Algebraic coefficients give the positive algebraic exponential with the square root accounting for the Gram logarithm.
Every group here is countable.
Clearing the denominator of the rank by direct sum permits the kernel conclusion on \(G\) under the stated extra hypothesis, or on adjoining a free generator by the free product result.
The relative inverse then follows from the Gram formula with the kernel projection added.
The trivial group gives scalar matrices directly.

For an integral lift take the larger of one and its absolute coefficient sum as budget in [C2135](../../claims/Yin_C_A2135_v1.md#statement).
Projection cannot increase that sum.
Writing \(s=1+pR\), its parameters satisfy \(N,M=O(s)\), \(\log B=O(s)\) and \(\log(M!B^M)\le M(\log M+\log B)=O(s^2)\).
The extra factor \(M b^d\) in its estimate preserves this bound on the logarithm, proving (3).
At bounded \(pR\) the bidegrees, term count and possible integral coefficients are uniformly bounded.
Part 3 and [R2104](Yin_R_A2104_v1.md#finding) therefore apply simultaneously on the original matching events, with the projection and inverse on each sampled group itself.
The probability concerns the implication and gives no lower bound for passing the test.

### Sources and limits

I found the direct dependencies adequate for these uses and reused their recorded external source checks without a fresh audit of the underlying literature.
The separate comparison with [C1165 (1)](../../claims/Yin_C_A1165_v1.md#statement) uses the free vertex action on the ordinary bounded-valence hyperbolic Cayley graph and \(d=1\) in that result for a torsion-free sample, as covered by [R1116](Yin_R_A1116_v1.md#finding).
It supplies integrality for every finite matrix there.
The deletion consequence in the comparison follows from this group-wide integrality by [C131 v1](../../claims/Yin_C_A0131_v1.md#which-rationality-is-detected), with [self-review](Yin_R_A0165_v1.md#group-algebra-criterion).
Neither comparison is needed for the three conclusions.
The test leaves unrestricted [integrality](../../tasks/Yin_T_A0001_v1.md#contract), [deletion](../../tasks/Yin_T_A0003_v3.md#contract) and [determinant bounds](../../tasks/Yin_T_A0006_v2.md#contract) outside this finding.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2136 v1 statement](../../claims/Yin_C_A2136_v1.md#statement) | Test (1), common field, degrees (2), and all three consequences including (3) and the probability quantifier. |
| [Finding](#finding) | [C2136 v1 argument](../../claims/Yin_C_A2136_v1.md#argument) | Whole argument including (4) and (5), fiber summation, simultaneous vanishing, both degree estimates and all applications. |
| [Finding](#finding) | [C2132 v1](../../claims/Yin_C_A2132_v1.md#decision-reviewed-resolvent-support) | Finite sums over possible outputs and semialgebraicity over the coefficient field in (4)–(5). |
| [Finding](#finding) | [C2134 v1](../../claims/Yin_C_A2134_v1.md#decision-reviewed-rational-atoms) | Unconditional tail estimate and finiteness, prime torsion condition for arithmetic, and the countable division closure conclusions with their stated hypotheses. |
| [Finding](#finding) | [C2135 v1](../../claims/Yin_C_A2135_v1.md#decision-reviewed-degree-bounds) | Bounds (2)–(3) with linear degree growth and part 3 at fixed bidegrees on the original matching events. |
| [Finding](#finding) | [C1165 v1](../../claims/Yin_C_A1165_v1.md#statement) | Comparison only with (1) for all finite matrices on torsion-free hyperbolic samples. |
| [Finding](#finding) | [C131 v1](../../claims/Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Interpretation of deletion in the comparison only, under group-wide complex strong Atiyah. |
