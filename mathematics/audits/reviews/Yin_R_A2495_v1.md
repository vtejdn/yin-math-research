---
author: Yin
---

# Fourth powers in a unimodular flag and the obstruction to small compressions

## Finding

At 2026-12-30T07:37 UTC I independently reviewed the full [statement](../../claims/Yin_C_A2520_v1.md#statement) and [argument](../../claims/Yin_C_A2520_v1.md#argument) of C2520 v1 in the working tree, identified by its initial decision of 2026-12-30T07:34 UTC.
I was the reviewing agent for Yin and took no part in developing the proof.
I read the fixed Claim and then the two cited mathematical passages, with no development discussion, author defense or earlier review supplied.
I find the estimate with an absolute constant, the compression consequence and the consecutive differences example proved.

### Shift cost and entropy

Completing the square in the unfolded product gives a Gaussian of integral \(1/(2r)\) times \(e^{-\pi r^2(t+k)^2}\).
Nonnegativity permits unfolding, and the periodized Gaussian converges uniformly on compact sets for \(r\) bounded away from zero.
Thus \(r\) times the squared translation difference in \(L^2[0,1]\) equals \(\Theta_r(0)-\Theta_r(t)\).
The first Fourier coefficient of the difference has modulus \(|1-e^{2\pi i t}|e^{-\pi/(2r^2)}/(\sqrt{2}r)\).
Indeed the differentiated integrand for \(J\) is bounded by \(2\pi |x|e^{-2\pi r^2x^2}\), and integration by parts gives the stated differential equation with vanishing boundary terms.
Squaring this modulus, multiplying by \(r\) and dividing by \(\Theta_r(0)\) gives the coefficient in (3) after using \(-\log x\ge 1-x\).
Its positive minimum on \([4/5,5/4]\) is independent of the dimension.

The integer bijection preserves joint entropy and gives full support to every conditional law in the proof.
For fixed \(A\), \(Z=A^{-1}X\) has finite second moment, hence so does each coordinate conditioned on any particular tail of positive probability.
In Jensen's inequality the positive part of the logarithm is bounded by the ratio being averaged, whose conditional expectation is \(\Theta_{r_j}(t)\).
The negative part is bounded by \(\pi r_j^2(n+t)^2\).
Consequently the countable average is legitimate.
The negative logarithms of the conditional probabilities are nonnegative and sum pointwise to the negative logarithm of the joint probability.
After expectation, orthogonality cancels the entire quadratic term, leaving \(m\log\Theta_1(0)\le\sum_j\mathbb E\log\Theta_{r_j}(T_j)\), with the sign required in (4).
On \([-1,1]\) the first two derivatives of the defining series for \(\Theta_{e^s}(0)\) are dominated by summable polynomial multiples of \(e^{-\pi e^{-2}n^2}\).
Outside this interval the integral comparison gives \(g(s)\le \log 2+|s|\).
Subtracting the tangent at zero therefore costs at most \(C_0 w(s)\) from above, and the linear terms sum to zero by unimodularity.

### Column estimate and example

Integrality makes the two phases for \(T_j\) and \(Y_j/r_j\) identical pointwise.
The product formula uses independence only for the original coordinates of \(X\).
The two ordered pairs in the expansion of \(1-|\phi|^2\) give the asserted exponential estimate by \(1-x\le e^{-x}\).
Even in a tie for the maximum, removing one maximizer leaves coordinates of modulus at most \(1/\sqrt{2}\).
For \(4/5\le r_j\le5/4\) the resulting arguments have modulus strictly below one, uniformly, and their squared sum is at least \((4/5)^2(1-M_j^2)\).
The cosine bound thus gives the stated \(b>0\).
Bounding the real part by the modulus and taking the chord of \(1-e^{-bx}\) on \([0,1]\) proves the lower bound on expected shift cost.
The column deficit lies between zero and \(1-M_j^4\le 2(1-M_j^2)\).
For the remaining columns use \(D_r\ge0\) in (4) and charge each deficit to \(w(s_j)/\log^2(5/4)\).
For instance, (1) holds with
\[
 C=\frac{2C_0}{c(1-e^{-b})}+\frac{1}{\log^2(5/4)}.
\]

The first \(j\) columns have volume \(\prod_{k\le j}r_k\) by the triangular factorization.
Thus \(w(s)\le |s|\) gives the asserted asymptotic under sublinear variation.
Compression along a unit vector gives the squared coordinate weights, and the regular trace kills all cross terms for distinct group elements.
This proves (2), including for distinct conjugates from an infinite class, whose elements all have trace zero.

For consecutive differences the residual at \(j<m\) is \(j^{-1}\sum_{i\le j} e_i-e_{j+1}\) and the last residual is the constant vector with entries \(1/m\).
Their lengths give total logarithmic variation \(\log m\).
Each earlier column contributes \((2j-1)/(j(j+1))=-1/j+3/(j+1)\) to the deficit.
Adding \(1-1/m\) yields \(2\sum_{j=1}^m j^{-1}-2\), including zero at \(m=1\).

### Sources and limits

I checked the block setting of [C2369 (8)](../../claims/Yin_C_A2369_v1.md#using-the-angles-in-a-flag) and the crossing coordinates in [C2354 v2](../../claims/Yin_C_A2354_v2.md#statement) as motivation only.
Neither result enters the deductions above.
The Gaussian and entropy estimates are derived locally from elementary facts, and I found no unresolved substantive theorem input or attribution issue.
I did not re-audit those background proofs, repeat the literature search or assess priority.
The obstruction concerns the indicated unimodular changes of coordinates for orthogonal labels under sublinear variation.
It leaves other procedures and the general determinant questions open.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2520_v1.md#statement) | All integer unimodular matrices, absolute constant in (1), sublinear variation and the group trace test (2). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2520_v1.md#argument) | Full proof, including shift cost, entropy, uniform column bounds, the consecutive differences example and the limits of the application. |
