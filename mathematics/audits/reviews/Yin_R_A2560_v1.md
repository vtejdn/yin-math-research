---
author: Yin
---
# Independent review of matrix comparisons from the shortest relation

## Finding

At 2026-12-30T17:35 UTC I reviewed the full [statement](../../claims/Yin_C_A2581_v1.md#statement) and [argument](../../claims/Yin_C_A2581_v1.md#argument) of C2581 v1 for Yin.
I was an isolated agent with no role in developing the proof.
I received the fixed mathematics, the direct inputs below and the Task contract for this initial review, without earlier findings, development discussion or author defenses.
I find the argument valid, including the uniformity in the matrix order and alphabet and all the examples.
The estimates leave the lower tail beyond the controlled scales open in [A0006](../../tasks/Yin_T_A0006_v2.md#contract).

### The two algebras and the systems

On each diagonal index block the two models induce the same conjugation of the coefficient algebra and the same trace.
Along a centered alternating path, consecutive indices within a pair differ, and the intervening centered step forces different indices across each junction.
The signs alternate before deleting the zeros.
Each deletion joins equal signs if it has two neighbors, and zeros cannot be adjacent.
Thus any path using the conjugated copy produces a nonempty reduced word of length at most twice the number of such steps, hence at most \(2L\) in the required test.
Normalization moves every coefficient to the left without altering the word.
In the tensor model the free trace kills the word at every length, and for scalar coefficients it gives precisely the regular free law.
For group letters the subgroup expectation retains just the terms in the subgroup, giving the stated quotient test.

The two moves per letter put the nonidentity entry in the conjugated copy for either sign, since it is in position \((i,0)\) or \((0,i)\) by index.
The initial right coefficient acts on index zero.
The final equation uses only coefficient entries, so its Gram is in the first copy even for \(b>K\).
Eliminating the auxiliary variables leaves kernel trace \(a-r(P)\), giving the direction of the rank difference and the bound \(K/(L+1)\) by C2275 (1).
The integer conclusion follows from strict error below one.
With the output variables included, the auxiliary and output columns form an invertible block of size \(p+b\).
The selection and the scaling of the output by \(\sqrt t\) are over the base, as required by C2275 (2).
The selected space is the closed graph of \(\sqrt t P\).
Compressing both positive differences from the common lower bound to the input loses at most \(K'/(L+1)\) on each side, so their trace difference has this same bound for every \(t>0\).

### Logarithms and uniformity

After division by \(T\), the product of the two coefficient norms in \(R\) is at most one.
Balancing them at \(1/(2\sqrt k)\) and at most \(2\sqrt k\) gives the claimed bounds, with the zero families dispensable.
The distinct residual columns of \(GY^{-1}\) cancel their unitary suffixes separately against their adjoints.
This yields the identical \(H\le I/2\) in the two models without commuting any coefficient past a suffix.
Writing \(W=(I-H)^{-1}\), polar decomposition identifies the lower block's trace logarithm with that of \(W\), and \((W^{-1}+H)^{-1}=I\) gives exactly the desired Schur complement.
The triangular changes have determinant one as in C2264 (10).
The shift and input estimates give upper and lower Gram bounds of order \(k\) and \(\sigma' k^{-3}\), respectively.
C2264 (1) therefore applies at zero with mass \(K\) and \(\kappa^3\le C k^{12}(1+R^2/\sigma)^3\).
The common weight cancels and the factor \(1/2\) restores \(J\).
Removing the kernel term leaves decreasing integrands on the positive spectrum bounded above at the initial scale, which justifies the limit even at \(-\infty\).

Every nonzero integral coefficient in (4) has absolute value at least one, yielding \(p\le 2Hn\).
For bounded row and column sums the balanced scalar factors have bounded squared norms in the two sums defining \(R\), giving the improved rate at bounded length.
In general each matrix unit times a group word has trace norm one, so the derivative of \(J_{e^{-2u}}+nu\) is between zero and \(Hn e^u\).
The interval ending at \(-\log L\) costs at most \(Hn/L\) per evaluation.
The remaining difference costs at most \(K'(s+\log L)/(L+1)\), plus \(sK/(L+1)\) for the kernel correction.
Only the integral free group sign used in C2126 (5) enters the lower bound.
It applies separately to every free evaluation, so no uniform approximation in the fixed lists of C2126 is needed.

### Examples and sources

The cyclic elimination leaves \(1-w\) or \(1+w\).
The nontrivial free word has no trivial nonzero power by cyclic reduction, so its spectral law is uniform on the circle.
The circle average of \(\log|z-a|\) is zero for \(|a|<1\) by the logarithm series and for \(|a|=1\) by radial passage with an integrable logarithmic singularity.
Thus the minus case loses one rank and the plus case gains \(\log 2\) at full rank, both on order \(1/L\) after division by \(l\).
The two added entries use precisely \((D_l^{-1})_{1l}=2^{-l}\) and preserve the asserted row and column bounds.
The actual scalar becomes \(-2^{-l}\), cancelling \(l\log 2\) in the logarithm, while the free scalar has logarithm zero.
The two triangular factors of norm \(O(l)\) give the stated inverse bound, so at \(2l\log 2\) the excess per coordinate is \(O(l^4 2^{-2l})\).
This proves (6) with a fixed positive gap for large \(l\).

In the truncated polynomial algebra the first nonzero term of positive degree is multiplied by \(j\) in the \(j\)-th power of a nonidentity element, proving torsion-freeness.
The iterated commutator equals one through degree \(m\) after \(m\) steps and has coefficient one on \(X^mY\) before truncation.
For a reduced word of length at most \(m\), a monomial with one variable per run can only come from the linear term in every run, giving the nonzero product of exponents.
Hence the shortest length tends to infinity and the chosen \(L\) gives \(l\in\{2L+1,2L+2\}\).

I checked the cited project inputs at their uses and did not re-audit their upstream sources.
The last construction is the truncated Magnus expansion.
Its verification here is self-contained, but I found no attribution for that classical construction in the inspected argument.
A precise source locator remains to be checked separately.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2581 statement](../../claims/Yin_C_A2581_v1.md#statement) | All hypotheses, dimensions, estimates, limits and examples. |
| [Finding](#finding) | [C2581 argument](../../claims/Yin_C_A2581_v1.md#argument) | Whole proof including both systems, the weighted Gram, integration and sharpness. |
| [Finding](#finding) | [C2275 kernel bound](../../claims/Yin_C_A2275_v1.md#a-common-lower-bound-in-the-base) | Centered products, rank direction and free rank cost in (1). |
| [Finding](#finding) | [C2275 selection](../../claims/Yin_C_A2275_v1.md#elimination-and-resolvents) | Common lower bound in (2) after base scaling and graph selection. |
| [Finding](#finding) | [C2264 comparison](../../claims/Yin_C_A2264_v1.md#two-measurements) | Two positive inputs, zero shift, trace mass and condition number in (1). |
| [Finding](#finding) | [C2264 elimination](../../claims/Yin_C_A2264_v1.md#keeping-the-logarithm-in-a-linear-system) | Adaptation of (10) to the two moves per letter and coefficients in the base. |
| [Finding](#finding) | [C2126 sign](../../claims/Yin_C_A2126_v1.md#consequences-at-individual-sites) | Nonnegative omitted-zero logarithm for integral free matrices as used in (5). |
| [Finding](#finding) | [A0006 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace convention and limits of the partial result only. |
