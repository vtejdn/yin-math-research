---
author: Yin
---

# Cutting by one direction without assumptions on the other five

On [S49](../strategies/Yin_S_A0049.md#route) for [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract), vary the number of row variables with the slice of the observation set.
The underlying idea of [C2714](../claims/Yin_C_A2714_v1.md#statement) is to control the scalar part of the eliminating rows by a projection whose trace almost fills the available positions.
If only the direction \(u\) is detected, that projection can be small on all the relevant fibers over the other five angles.
To pay for this deficit we need an exponential bound with exponent linear in the width and logarithmic in the reciprocal relative measure.

## One circle

Write \(F_0(t)=\exp\sqrt{2-\cos t}\).
For Laurent polynomials \(p,q\) of degree at most \(n\), on a measurable part \(E\) of the circle of measure \(\eta>0\), aim for
\[
              \|pF_0-q\|_{L^2(E)}
                     \ge (\eta/C)^{C(n+1)}\|p\|_2.
\]
Normalize the larger of the two polynomial norms to one.
The functions extend near a fixed real interval, and along a fixed loop around a simple branch point to a different branch back at the interval, with size at most exponential in \(n\).
Small values on a real set propagate to a fixed disk with a power at least \(c/\log(C/\eta)\) by analytic interpolation on separated nodes in a small interval.
Propagate along finitely many disks around the loop.
Subtract on the original real interval and use that the branches differ there.
This gives a contradiction for sufficiently small exponential base.
Possible additional factor \(d/F'\) is fixed on each fiber.
The measure where its modulus is below \(e^{-T/4}\) is exponentially small.

## Finite projections

For a countable group acting on a sigma finite measure space \(X\) preserving the measure, use the crossed product and its canonical semifinite trace.
Take a set \(\Omega\) of finite positive measure \(M\), let \(p\) be its indicator, and choose a common enlargement \(\Omega^+\) containing it and its translates by the inverses of all positions in \(W\).
Assume \(|\Omega^+|/M\le1+C/n\), and assume on every \(L\)-orbit that all visits to \(\Omega^+\) have exponents of \(u\) within an interval of length \(n\), allowing arbitrary displacements of the other lamps.
Take the projection on rows with right support in \(p\) killing the pivot columns.
Here adjoints give input projection \(\operatorname{diag}(p)\) and output support at most \(r\) copies of the enlargement.
The scalar column map is injective by the dense range of the pivot.
The closure of its range thus fills \(p\) up to trace \(O(M/n)\).
As in C2714 lift bounded contractions \(U\le p\) to rows, with \(U^2\) tending to that range projection.
Then \(H=UR\) is bounded with right support in \(\Omega^+\).
Use the bounded graph relation for \(R\) to justify this identity in the semifinite representation.

Write \(E\subset B_0\) of [C2712](../claims/Yin_C_A2712_v1.md#a-sufficient-test-for-negative-uniformity) as slices on the \(u\) circle over the other angles.
If the absolute error is at most \(e^{-T}\), then \(\|(UD-H)P_E\|_2^2\le M e^{-2T}\).
In the Fourier coefficients on \(X\times G\) grouped into \(gL\), the width assumption gives common intervals of \(u\)-degrees of length \(n\) for each pair.
If the slice measure is at least \(e^{-s}\) on a set \(Y\) of base angles outside the prefactor exception, the circle estimate gives the lower bound \(e^{-T/2-C(n+1)(1+s)}\|U P_Y\|_2^2\).
At the limit the last squared norm is at least \(M(\mu(Y)-O(1/n))\) by trace comparison with \(p\).
Choose \(n\) of size \(cT/(1+s)\).
Hence the measure of such slices is \(O((1+s)/T)\), and integration against \(e^{-s}\,ds\) gives the needed \(O(1/T)\) bound.
Translation on the real line by a homomorphism equal to the first coordinate on \(L\) with bounded values on \(W\) supplies such sets.
Other possibilities include isometries of Euclidean space and infinite measure actions with walls.

Use bounded measurable operator fields \(A(x)\) on \(\ell^2(G)\) with entries \(A(x)_{g,h}=a_{gh^{-1}}(gx)\) for a left action.
This orientation follows from diagonal multipliers \(f(gx)\) and left shifts.
The trace is the integral at the identity diagonal and both squared norms agree by change of variables.
Right support on \(\Omega\) puts the coefficient \(a_k(y)\) at \(k^{-1}y\in\Omega\).
Impose one more constraint, that the first output vanish outside \(\Omega\), with rank cost at most the enlargement difference.
Then \(\Omega\) alone needs the width property.
There is no need to transfer unbounded inverses to a semifinite algebra.
Right multiply the error by increasing spectral cuts for \(|K^{-1}bP_E|\) inside the original finite group algebra of operators, so that all row equations hold as bounded products, and pass in the final trace estimate.
