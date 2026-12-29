---
author: Yin
---

# Independent review of the one-shift coefficient formula

## Finding

At 2026-12-29T12:11 UTC I independently checked for Yin the entire statement and argument of [C2323 v1 as proposed](../../claims/Yin_C_A2323_v1.md#decision-initial).
I was isolated from proof development and received the fixed proposal and its necessary inputs without prior findings on the proof or an author defense.
I find the proof valid, including the restricted infimum, the ambient lower bound and the three equivalences.

### Lower bound

Both flanking factors in the expression for \(ad\) are contractions by the definitions of \(P,Q\).
If a left contraction increased an upper spectral mass, the strict upper space of the product would meet the original lower space nontrivially by the trace dimension inequality.
This contradicts norm contraction on that intersection.
Unitary polar decomposition gives the same comparison on the right.
Thus integrating the decreasing function \((1-s)_+^2\) gives the correct direction in (5), and the last inequality follows by expanding the two squares and using \(\operatorname{Re}\tau(ad)\le\tau|ad|\).
Since \(|L|\ge\delta\eta I\), the arithmetic mean of \(|L|^{-1}\) is at most \(1+r/(\delta\eta)\).
It bounds \(\Delta(K)^{-1}\) because multiplicativity and trace invariance give \(\Delta(K)=\Delta(L)\).

The determinant in (7) uses the single output of the row.
Multiplicativity on \(KVww^*V^*K^*\) allows a zero determinant for \(ww^*\).
The adjoint of the row's polar partial isometry attains the stated trace supremum, and \(wJJ^*w^*\le ww^*\) gives the required Cauchy–Schwarz estimate.
The error in replacing \(Q^{1/2}V\) by \(d\) has norm at most \(\eta\) even at zero.
With \(\delta=\eta=t\), weighted squaring changes \(r^2/t^4\) to \(r^2/t^5\) and the squared error coefficient \(t^2\) to \(t\), with total prefactor \((1+t)^2\).
Orthogonal projection gives \(ww^*\ge y^*y\) even for ambient \(z\).
Right cosets preserve the original trace laws, and every group automorphism preserves the ambient trace.

### Attaining the infimum in the limit

In \(\alpha(a)d\) the exponent at zero is \(-n\) and the exponents at sites \(1,\ldots,n\) are one.
The trace factors across these sites, leaving \(\tau(C^2C_T^{-2})\le1\) at zero.
For fixed \(T\), boundedness of \(\log C_T\) gives \(n\log\tau(C_T^{2/n})\to2\tau\log C_T\).
Removing the cutoff allows atoms at zero and infinite logarithmic loss.
For each fixed \(T,n,w\), rational polynomial approximation of the individual square roots in \(ww^*\) gives commuting square factors at each site.
The product errors \(O(t^4)\) make \(t^{-5}r^2=O(t^3)\).
No uniform approximation in \(n,T\) is needed.

In varying \(z\), the resolvent columns may grow but their images under \(B\) remain bounded because \(p_\epsilon\) is a contraction.
The exact residual squares \(b^*(1-p_\epsilon)^2b\) converge strongly by bounded strong convergence of the self-adjoint contractions.
Vanishing norm errors in the columns perturb these squares by vanishing norm errors.
The infimum of the continuous regularized logarithmic traces gives upper semicontinuity in the required direction, including at determinant zero.
The empty block simply leaves \(b\) unchanged.

### Consequences and limits

C1322 applies on the finitely generated support subgroup.
The kernel projection in the stack changes the zero singular values to ones, giving the factor \(2\) in (3) after squaring, and full initial support excludes \(w=0\) in every corrected trial.
For coefficient bound \(L\), the indicated unit trial gives each infimum an upper bound \(D=16(1+L^2)\).
A product bound \(c>0\) therefore bounds each factor below by \(c/D^{n-1}\), while a common factor bound \(h>0\) gives product bound \(h^n\).
Zero padding preserves the omitted-zero logarithm.

The wreath product keeps one conjugating element fixed through all trials of a given matrix and preserves the required group properties.
For the uniform test the finite relations include all coefficient collisions, and the map to the original group preserves the required inequalities in the torsion-free quotient.
C413 permits embedding this recursively presented quotient for any finite number of labels.
The marking may vary with the trial.
For A0002, regular injectivity makes the ordinary logarithm equal to the omitted-zero logarithm, so the amenable integral sign applies.
Conversely the singleton tuple \((1/2)\) in C1402 supplies a nonzero integral square with kernel trace \(1/2\), forcing ordinary determinant zero.

I checked the cited project inputs at their uses and found no missing substantive input there.
I relied on the retained source scope and did not re-audit external originals or the full proofs of dependencies.
The equivalences leave open the existence and computability of the desired bounds.
This finding concerns the Claim alone.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2323_v1.md#statement) | All data, trial restrictions, ambient inequality and consequences (1)–(4). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2323_v1.md#argument) | Whole proof, including both estimates, all limits, corrected columns and group changes. |
| [Finding](#finding) | [FK52](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Finite tracial polar unitaries and bounded multiplicativity including zero values. |
| [Finding](#finding) | [C1322](../../claims/Yin_C_A1322_v1.md#projection-away-from-fixed-columns) | Corrected and injective columns, full support and product normalization. |
| [Finding](#finding) | [C2321](../../claims/Yin_C_A2321_v1.md#realizing-the-ordered-product-by-two-shifts) | Uniform rational approximation on rescaled compact intervals. |
| [Finding](#finding) | [C413](../../claims/Yin_C_A0413_v1.md#recursive-torsion-free-quotients-and-two-fixed-words) | Recursive quotient and universality for finite patterns. |
| [Finding](#finding) | [C2189](../../claims/Yin_C_A2189_v1.md#the-scalar-case) | Regular injectivity under the amenable domain assumption. |
| [Finding](#finding) | [C2197](../../claims/Yin_C_A2197_v1.md#fixed-coefficients-and-finite-logarithms) | Integral determinant sign on countable amenable groups. |
| [Finding](#finding) | [C1402](../../claims/Yin_C_A1402_v1.md#decision-reviewed-scalar-windows) | Rank one half under failure of the amenable domain assertion. |
