---
author: Yin
---

# The binary strings in the derivative count at one

<a id="bek99-u001"></a>
## Checking the count

On 21 December 2026 UTC I checked the [binary class on pp. 3–4](../../../literature/pdf/BEK99.pdf#page=3), [Theorem 2.7 on p. 7](../../../literature/pdf/BEK99.pdf#page=7) and its [proof on p. 20](../../../literature/pdf/BEK99.pdf#page=20) in the 30-page author copy by Borwein, Erdélyi and Kós, following [R1057](../../reviews/Yin_R_A1057_v1.md#finding).
The PDF positions agree with the printed page labels.
I read the rendered formulas because the extracted text was unreliable.

The theorem gives a nonzero polynomial of degree at most \(n\), with coefficients in \(\{0,\pm1\}\), vanishing at one to order at least \(c\sqrt{n/\log(n+1)}\) for an absolute \(c>0\) and every \(n\ge1\).
The proof uses differences of binary strings of length \(n+1\) whose first \(k\) derivatives, starting at order zero, agree at one.
For \(k=1\) the displayed upper bound on the number of lists is \(n+1\).
But \(P(1)\) takes **\(n+2\)** values, all integers from zero through \(n+1\).

For every \(j\ge0\), \(P^{(j)}(1)\) is a nonnegative integer at most \((n+1)n^j\).
Consequently the number of possible lists is at most
\[
           \prod_{j=0}^{k-1} \big(1+(n+1)n^j\big)
                 \ \le\ 2^k(n+1)^{k(k+1)/2}.
\]
This still gives fewer than \(2^{n+1}\) lists for \(k=\lfloor\sqrt{n/\log(n+1)}/2\rfloor\) and sufficiently large \(n\), by taking logarithms.
The difference of two distinct strings with a common list gives the claimed order up to an absolute constant.
For the remaining finitely many positive \(n\) one may reduce that constant and use \(1-x\).
[C1100](../../../claims/Yin_C_A1100_v1.md#an-integral-polynomial-and-nearly-constant-diagonal-entries) uses a separate count of Taylor coefficients with room for zero.

This check concerns the author copy and the counting argument only.
I did not inspect the journal version.
A search by title, authors and theorem number for an erratum did not identify a correction of this display.
