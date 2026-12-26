---
author: Yin
---

# Independent review of diagonal changes on wide random rectangles

## Finding

On 2026-12-26T05:17 UTC an isolated agent outside proof development reviewed the full [statement](../../claims/Yin_C_F0553_v1.md#statement) and argument of the [05:14 candidate](../../claims/Yin_C_F0553_v1.md#decision-diagonal-candidate).
The agent received the fixed candidate, its listed mathematical inputs and the applicable rules without proposer discussion, defenses or prior findings.
The review checked each cited estimate at its use here, including the changes to the earlier rectangle argument.
It did not re-audit the entire proofs of the earlier Claims or their underlying literature.

**The proof establishes (1)** with exponentially small failure, simultaneously on the specified list and for all diagonals and scales, including exact rank.
I found no unresolved step within this scope.
The list uses independent data and each translation may also use entries outside its own unordered rectangle.
The result allows the diagonal to depend on the tested entries.
It gives no such freedom for the translation and does not settle the planar convergence question.

### Probability estimates on the rectangles

For one list entry, fixing the independent data and the outside entries leaves disjoint unordered edges in distinct columns.
One can sum conditional bounds uniform in the frozen values even if translations for other entries reveal this rectangle.
The high singular count and the leakage bound are common events on the full array and their failure costs enter just once.
Compression and a perturbation of norm at most \(K\) give the second bound of (2) from the count above three with fraction below \(\kappa_0/16\).
Conjugation preserves all input assumptions.

For the first bound of (2), a squared output norm at most \(c_1^2 n\) leaves at most \(c_1^2 n/u^2\) columns above any fixed modulus \(u>0\).
Taking \(c_1\) small after \(u\) leaves \(m=\lfloor\lambda n/2\rfloor\) good columns even after removing the deterministic exceptions.
The disk bound (6) in F0398 applies after conjugating the column and the coefficients, with half the input threshold and arbitrary translated center.
Only the projection and copying arguments of F0414 are needed, independently of its phase hypotheses.

Fix these \(m\) columns and select the first witness from the countable dense set using only the original sample.
At this witness \(L\) independent copies have at most \(m\) additional successes with conditional probability at least \(3/4\) by Markov.
For a pattern with \(h_j\) successes among versions of column \(j\) and \(\sum_j h_j\le 2m\), independent permutations give probability at most
\[
              \prod_{j=1}^m \frac{h_j}{L+1}\le (2/(L+1))^m .
\]
The translated forms are homogeneous in the \(2k\) real variables, so a common tiny rescaling handles threshold equalities in the hyperplane count.
The coefficient of \(n\log L\) in the pattern cost is at most \(2\kappa<\lambda/2\), leaving room for every prescribed fixed list exponent and subset cost.
If the first bound of (2) failed, the conjugated small left singular space would have dimension greater than \(\lfloor k/16\rfloor\).
Its projected Gaussian has expected count at least \(e^{-1/2}k/32\) above modulus \(1/8\).
The contribution of samples exceeding the norm cap to that count is at most \(k/C_0^2\).
This yields the required witness after multiplying by eight and choosing \(8C_0c_0<c_1\).

### Four test vectors

For a fixed center the complex covariance of the random contribution on \(E\) is \(\overline{Z_E^*Z_E}\), with the same lower bound as \(Z_E^*Z_E\).
The row cap bounds the norm of every scaled summand by \(L_0|X_{il}|\).
The good-column Lindeberg comparison in real dimension eight is therefore uniform at any fixed accuracy, including for singular limiting real covariances.
The complementary summands supply an independent shift.

For the real Gaussian representation \(Tg\), the complex right inverse \(B=T^*(TT^*)^{-1}\) satisfies \(\|B\|\le l_0^{-1/2}\).
Thus \(D=B^{\mathsf T}(T^{\mathsf T}DT)B\) for the matrix of the determinant quadratic.
Testing basis vectors and normalized pair sums recovers its pullback entries by polarization, giving a real unit direction with leading coefficient bounded away from zero.
An independent standard normal in this direction must lie within \(O(\sqrt v)\) of one of two roots when the determinant has modulus at most \(v\), uniformly in the shift.
The coupling error \(\epsilon\) increases the relaxed least singular value to at most \(3\epsilon\) and the norm to at most \(R_1+2\), as needed for this determinant test.

For a mesh error \(y\) on \(I\), the transpose action of the noise equals \(\overline{X_{J,I}\bar y}\).
Use leakage at tolerance below \(1/800\) for each of the four errors.
The summed squared translated error after scaling is at most \(nK^2c_2^2\epsilon^2\).
Choosing \(c_2\) small puts the combined error below \(\epsilon\) off \(n/100\) columns.
Of \(n/6\) witnesses at least \(n/8\) good ones then survive for large \(n\).
The coefficient \(1/16\) of \(n\log(1/\epsilon)\) in the independent-column gain exceeds the mesh cost coefficient \(8\kappa\).
One may consequently fix \(\epsilon\) before taking \(n\) large with no quantitative decay assumption in (L-off).

### Uniform weights and the scalar conclusion

Transposition preserves the singular values.
The two high-space restrictions cost at most \(k/8\) dimensions in total, so the indicated \(d\ge k/4\) is available.
Unitary mixing of the two halves preserves the low space, and the inverse change on the weights preserves (4).
If the first squared Hilbert–Schmidt norm is at most \(d/4\), the second retains at least \(3d/4-k/16\ge d/2\) after removing the small directions on \(J_0\), since \(\|V_2\|\le1\).
The displayed inequalities then give
\[
   (3+K)\|V_1\|_{\rm HS}/\sqrt d\ \ge\ c_0/(100\sqrt 2)-\gamma .
\]
Thus one can fix \(c_3>0\) uniformly for all \(\gamma\le c_0/(200\sqrt 2)\).

Each Gaussian Gram entry has variance bounded by \(\|V_i^*V_j\|_{\rm HS}^2/d^2\le 1/d\), including the entries across independent samples.
The expected trace lost to the row cap is \(O(nk/(L_0^2d^2))=O(1/(\kappa_0 L_0^2))\), so the required Gram and norm tests can hold together.
Row \(j\) of \(F_l\) pairs the two halves evaluated at \(g_j\), giving the transpose action on that sample.
Choose \(L_0\), then \(R_1\), then the corresponding \(\epsilon\), and finally decrease \(\gamma\) until
\[
        9(3+K)^2/R_1^2+8\gamma^2/\epsilon^2<1/12 .
\]
This leaves at least \(n/6\) columns in (3) and proves (5) by contradiction without fixing the weights in advance.

For positive \(t<\gamma/4\), the block row operation and column contraction give the claimed error \(t+2/M\) even if the minimal radius vanishes.
If \(|\alpha|\ge4/5\), all points in the chosen initial disk give modulus at least \(1/(5\sqrt 2)\) in (4).
Otherwise a failed modulus test gives \(0.59|v_l|<0.81\), hence \(|v_l+\alpha/\beta|<\sqrt 5/60\).
The resulting disk of radius \(S/10\) covers more than \(|J|-\lambda n\) points, enough to contradict minimality if \(S=R>0\).
Taking \(C\ge\max\{M/10,4/\gamma\}\) also covers large \(t\) with center zero.
For \(t=0\) a fixed subset of at least \(|J|-\eta n\) indices recurs along a sequence of positive scales tending to zero, forcing all its entries to coincide.

I checked Coste's October 2002 text, Theorem 2.6 on printed p. 28 (PDF p. 29), including the reduction to projection and complementation.
I accept Theorem 2.6 for this application without independently auditing the underlying projection theorem.
Finite subset counts, norm inequalities and singular value tests admit real polynomial formulas, for example by quantifying a singular value decomposition.
The theorem therefore covers the simultaneous tests with real and imaginary parts as variables.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0553_v1.md#statement) | All listed translated rectangles, conjugation, sample-dependent diagonals and every nonnegative scale in (1). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0553_v1.md#argument) | Whole proof through (1), including conditioning, subset counts and both estimates in (2). |
| [Finding](#finding) | [Four test vectors](../../claims/Yin_C_F0553_v1.md#quadratic) | Real Gaussian comparison, uniform shifted determinant estimate and passage from the mesh to (3). |
| [Finding](#finding) | [Weights](../../claims/Yin_C_F0553_v1.md#directions) | Subspace restrictions, Gram bounds, Gaussian selection and simultaneous implication from (4) to (5). |
| [Finding](#finding) | [Relative scale](../../claims/Yin_C_F0553_v1.md#normalization) | Approximation, disk minimality, large and zero scales and measurability. |
| [Finding](#finding) | [Array](../../tasks/Yin_T_F0013_v2.md#input-model) | One zero-diagonal color with independent centered strict uppers, normalized variance and (L-off). |
| [Finding](#finding) | [Planar question](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Scope of the array model and the distinction from Task completion. |
| [Finding](#finding) | [High directions](../../claims/Yin_C_F0547_v1.md#argument) | Exponential upper count above three for the original array. |
| [Finding](#finding) | [Rectangle](../../claims/Yin_C_F0414_v1.md#rectangle) | Copying and Gaussian projection arguments adapted to translated columns. |
| [Finding](#finding) | [Concentration](../../claims/Yin_C_F0398_v1.md#proof) | Equation (6) on good columns with arbitrary centers. |
| [Finding](#finding) | [Copies](../../claims/Yin_C_F0547_v1.md#exterior) | Exchangeable versions and real hyperplane counts with fixed translations. |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_F0399_v1.md#cross) | Fixed-accuracy real covariance coupling for bounded coefficients on good columns. |
| [Finding](#finding) | [Leakage](../../claims/Yin_C_F0399_v1.md#proof) | Item 1 applied to zero-extended conjugated mesh errors. |
| [Finding](#finding) | [Real formulas](../literature/Cos00/readme.md#ordered-real-field) | Theorem 2.6 for measurability at fixed size. |
