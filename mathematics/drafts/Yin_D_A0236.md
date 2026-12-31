---
author: Yin
---

# Two spectral claims for an invariant block array

For A0006 v2 on S49 I checked the lead at the end of C2538 on 30 December 2026 UTC.
Theorem 3 of Bor26, arXiv:2606.03006v2 p. 7 and its proof in Section 4.2 on p. 21, do not give the needed comparison.
I checked the statement and proof against the actual PDF and the authors' conventions on pp. 3, 6, 7 and 10.
Theorem 3 in v1 instead gives an interval estimate with the same block condition.

For the atom claim use the integer line with positive generator \(u\) and \(P=[1+u,1]^*[1+u,1]\).
The positive-height matrix is \(\left(\begin{smallmatrix}1&0\\1&0\end{smallmatrix}\right)\), as allowed by the statement with the first coordinate in \(V_0\).
The zero atom has summed mass one, while the retained \(V_1\) operator is the identity.
The missing neighbor of \((u^{-1}x,0)\) at the same target height as \((x,0)\) is \((x,1)\).
This is a nonzero edge.
The preliminary statement in v1 also fails on the singleton zero.

Even forbidding both cross terms at positive height does not give the second assertion of v2.
Use the block matrix with first diagonal \(3+u+u^*\), second diagonal zero, and cross entries the independent positive diagonal \(D\) with entries \(\exp(-\exp(1/s))\), \(s\) uniform on the unit interval.
The omitted operator at \(V_1\) has only an atom.
The full operator is injective.
At any fixed nonzero energy its kernel after subtraction has ordinary dimension at most two by the scalar recurrence and hence zero expected root mass.
The columns in the second coordinate where \(D\le e^{-T}\) give mass at least \(1/\log T\) near zero.
The choice is stationary with independent vertex marks.
Even the case where the level atom dissolves into continuous spectrum therefore matters.
This counterexample is not integral.

For a fixed complex group-ring example one can take \(D\) to be the percolated line adjacency on the lamplighter group minus a real number approximated by eigenvalues of its finite paths to prescribed accuracy.
The eigenvalues are dense and path probabilities are exponential in the length.
Choose nested intervals avoiding the countable atom set and with radii less than \(\exp(-\exp(n^2))\) at the selected lengths \(n\).
The independent \(u\) then turns each nonzero eigenvalue of \(D\) into continuous bands of arbitrarily small width.
This suggests testing whether any integral analogue requires a stronger divergent input.

The lower rank and logarithm comparison which survives uses the whole leading compressed matrix
\[
  \begin{pmatrix} B&C^*\\ D_0&P_1-\lambda\end{pmatrix}
\]
after the height shift, retaining the cross entries which survive at the top and bottom respectively.
When the two off-diagonal entries do not interact, one can bound the full regularized logarithm by those of the pivot and \(P_1-\lambda\).
To infer bounds for the continuous part one must include the fate of the atom of \(P_1\).
The logarithmic estimate should act on the original intervals without raising their lengths to a small power.
