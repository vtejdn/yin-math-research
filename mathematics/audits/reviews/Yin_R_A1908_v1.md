---
author: Yin
---

# Independent review of the exponential bound for two common coordinates

## Finding

At 2026-12-26T10:41 UTC I independently checked the full statement and argument of [C1941 v1, registered at 2026-12-26T10:39 UTC](../../claims/Yin_C_A1941_v1.md#decision-initial) for Yin.
I worked in a separate context and took no part in developing the proof.
I formed my findings from the fixed mathematics, its direct inputs and the [A0003 contract](../../tasks/Yin_T_A0003_v3.md#contract), without development discussion, drafts, strategy records or previous verdicts on C1941.
I then checked the selected decision and review coverage of the mathematical dependency.
I find the upper bound and the matching exponential order of the examples correct.

### Tensor nullity and multiplicities

The entry in position \((u,v)\) of the product is \(P_{1v}\otimes(I-Q)_{u1}+P_{2v}\otimes(I-Q)_{u2}\).
Taking \(B_v=-P_{2v}\) therefore gives the stated difference of simple tensors.
For a vector in its kernel the component in the range of \(P^{12}\) must lie in the range of \(Q^{13}\), and the component in the kernel of \(P^{12}\) is arbitrary.
The orthogonal sum has trace \(2-\mathrm t(P)+b_{ij}\), with the first two terms constant along the row.

The pairs have sizes \((a,b)=(1,2)\) and \((p,q)=(2,1)\) in [C1000](../../claims/Yin_C_A1000_v1.md#decision-reviewed-independent-tests).
The pairs act in separate tensor factors with the product state, and both weights are the identity.
Equations (4)–(6) there apply without any vanishing trace condition.
The multiplicities are nonnegative, and the sum of the three tail masses on each side is
\[
 \sum_{j\ge0} j(r_j+s_j)+\sum_{\lambda,l}l t_{\lambda,l}
 \le (3-r-s)/2
\]
in the corresponding variables.
This yields countable support and absolute convergence of the pairings.

In the finite tests, \(\sum_{h=1}^i R(h)=\sum_j\min(i,j)r_j\), and the same identity holds for \(S\) and for each regular label.
Subtracting \(r\) times the source width from \(f(L_i),f(R_i),f(C_{\lambda,i}^{\rm sw})\) leaves, respectively,
\[
 -\sum_{h=1}^iR(h),\qquad
 (2-r)+i(1+s-r)-\sum_{h=1}^iS(h),\qquad
 \sum_{h=1}^iT(\lambda,h).
\]
Indeed the uncorrected dimension term for \(R_i\) is \(2(i+1)-i\), including \(i=0\).
The finite source widths counted with multiplicity plus the residual source dimension equal \(q=1\).
Thus their common contribution is exactly \(r\).
Summing the remainders against the primed multiplicities gives (4) of C1941 with both negative singular terms and the positive regular term, including the swapped label at infinity.

### Counting and separation

For \(\delta=\eta/12\), each rounded tail is nonincreasing with integer sum at most \(m=\lfloor3/(2\delta)\rfloor\).
There are at most \(1+\sum_{s=1}^m2^{s-1}=2^m\) choices by counting compositions.
Together with \(r'\le3\) and \(v'\le3/2\), this bounds the logarithm of the number of classes by \((9/2+3\log 2)/\delta\).
In a class the nonregular terms vary along any row by at most \((2+4+3/2)\delta\), since the combined mass of the two row tails is at most \(3/2\).
In the absence of (5), the regular increase on \(A_i\) is at most \(\delta\|x_i\|_1\) and on its complement at most \(\delta\|y_j\|_1\) by nonnegativity.
The sum of these bounds and the nonregular error is at most \(10.5\delta<\eta\).

On the finite union \(U\) of the \(A_i\) in the class, the event for \(i\) has probability
\[
 \exp\left(-\sum_{\xi\in U}y_i(\xi)/\delta\right)
 (1-e^{-1})^{|A_i|}\ge e^{-3/\delta},
\]
since \(|A_i|\le3/(2\delta)\) and \(1-e^{-1}>e^{-1}\).
An increase in either allowed orientation forces the lower endpoint of one event strictly above the other's upper endpoint in a coordinate of \(U\).
The events are therefore pairwise disjoint, even when the orientation varies with the pair.
Adding \(3/\delta\) to the logarithmic class bound gives less than \(10/\delta=120/\eta\).
Flipping factors transposes the array, and adjoining a common zero coordinate preserves each meet trace.

### Examples and scope

The independent bits give \(\mathbb E 2^{-d}=(3/4)^m\), and the logarithmic rate \(2/25+(\log 2)/4+\log(3/4)\) in the union bound is negative.
At a product point the two rank-one projections have nonzero meet exactly when their lines agree.
Distinctness of the \(2m\) lines forces equal point indices and opposite word bits, so the trace is \(d/m^2\) and vanishes on the diagonal.
For \(m=\lfloor1/(4\eta)\rfloor\) the off-diagonal trace is at least \(\eta\) and \(\log n\ge1/(100\eta)-1/25-\log 2\ge1/(200\eta)\) for sufficiently small \(\eta\).

The [independent finding for C1000](Yin_R_A0958_v1.md#finding) covers its finite tests, unnormalized multiplicities and residual calculation in the spatial product.
I relied on that reviewed input at these uses without reauditing its earlier sources.
I found no missing source input in C1941.
C541 supplies the comparison question and C1918 the trace convention and earlier bounded matrix size hypothesis.
Neither comparison supplies a bound used here.
The conclusion for two coordinates gives no general bound for three coordinates and does not settle deletion of the local commutation condition in A0003.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1941_v1.md#statement) | Arbitrary von Neumann algebras with faithful normal tracial states, either orientation for each pair, the column and one-coordinate consequences, and the lower bound for all sufficiently small gaps. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1941_v1.md#argument) | Whole proof from the kernel decomposition through (4), the two counts, disjointness and the uniform commutative examples. |
| [Finding](#finding) | [C1000](../../claims/Yin_C_A1000_v1.md#decision-reviewed-independent-tests) | Unit-weight (4)–(6) for the indicated rectangular pairs, including swapped labels, residual source width, nonnegative multiplicities and total mass. |
| [Finding](#finding) | [C541](../../claims/Yin_C_A0541_v1.md#scope-of-the-comparison) | Context for the ordinary tensor comparison only. |
| [Finding](#finding) | [C1918](../../claims/Yin_C_A1918_v1.md#statement) | Spatial product and summed trace conventions and comparison with approximation on one side only. |
