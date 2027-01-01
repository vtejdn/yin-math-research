---
author: Yin
---

# Coarse injectivity and the small positive space in the measured list construction

For A0006 v2 on S49, separate two tasks in C2619.
First describe the marked elements needed by the actual construction and use the proposed two-quotient estimate of C2792 on every fixed rational replacement.
Second, prevent an integral nullity from absorbing the small space even if one only requests a coarse match of the entire bounded system at a single scale.

The clock has \(V\) cyclic with independent Haar wrap \(w=V^m\) over lamp fibers of size \(m\).
Let \(T\) be the one-sided nilpotent shift with the same edges except for the wrap, and \(L_0=(I-T)^{-1}\).
Then \(L(V)=(1-w)(1-V)^{-1}\) differs from \((1-w)L_0\) in rank at most one.
On the \(q\) corner of the equation \(D=qL(V)^*pL(V)-1\), replacing the two factors gives
\[
               |1-w|^2 qL_0^*pL_0q-q
\]
up to rank two.
Conditional on the lamps the spectrum multiplying the scalar is fixed.
Thus the dimension through \(t\), now including zero, is \(O(\sqrt{t}+1/m)\).
For the full \(D\), eliminate the off-diagonal \(qL^*pL(1-q)\) using \((1-q)D=-(1-q)\).
Its singular tail beyond \(R^2\) costs \(O(1/R)\) using the circle law of \(V\).
The resulting estimate \(O(1/m+1/R+R\sqrt t)\) gives a fourth root by \(R=t^{-1/4}\).
Keep only clock rows on the original inputs and auxiliary equations on every other coordinate.
The auxiliary pivot is triangular, with diagonal entries units or \(1-g\) for a Haar unitary.
A fixed number of products and sums gives a uniform power tail for the inverse.
Schur elimination thus yields a bound \(O(1/m+t^\alpha)\) for \(B\) and for the selfadjoint \(Y\), with some fixed \(\alpha>0\).
The small-space lower bound in C2619 only charges a vanishing fraction of this term.
Check both powers and triangular ordering directly.
This leaves just a single coarse trace test to ensure zero nullity for any integral-rank comparison.

At the other extreme one can ask how much the markings need to change.
For both lists the successive kernels retract onto the corresponding data group with locally indicable kernels (extra free factors included).
The bounded words used by C1583 at the second step can have arbitrary length in actual generators.
It suffices for their images in the original data under these retractions to generate a virtually locally indicable subgroup of bounded index.
The retractions are free to choose on new free generators subject to commuting with the fixed subgroup.
Varying them might avoid restrictions on the number of occurrences of the stable letters.

## A uniform power bound off the exact clock kernel

There is a better argument that does not lose two dimensions per clock fiber.
Write \(B=pL(V)q\) and compress the two sets of marked sites in cyclic order, putting a column before a row at equal sites.
A cut between a row and the next column makes all consecutive runs of the same type identical as columns or as rows.
A change of cut is a monomial unitary, maintaining \(w\).
After retaining the normalized indicator of each run, the nonzero singular values of \(B\) are exactly those of
\[
                    P^{1/2} L_l(w) Q^{1/2}
\]
where \(l\) is the common number of runs of each type, \(P,Q\) their positive diagonal counts, and \(L_l(w)\) has ones on and below the diagonal and \(w\) above.
With both colors present and \(l=1\) the only singular value is the square root of the product of the counts.
Thus resonance is exactly the event of one site of each color.

For \(l\ge2\) take the inverse and omit the scalar \((1-w)^{-1}\).
Redistribute the phase evenly by diagonal conjugation.
Its singular values \(s_i\) are those of
\[
                    Q^{-1/2}(1-e^{i\theta/l}V_l)P^{-1/2}
\]
with \(V_l\) the untwisted cyclic shift and \(w=e^{i\theta}\).
For each unit vector the squared norm is a trigonometric polynomial \(f(t)=a+b\cos(t+c)\) in \(t=\theta/l\) between zero and four on the whole circle.
Then \((f')^2\le f(4-f)\), and \(2\arcsin(\sqrt{f}/2)\) is one-Lipschitz, including the endpoints by continuity.
Minimax shows that \(2\arcsin(s_i/2)\) is \(1/l\)-Lipschitz in \(\theta\).
For \(0\le\theta\le\pi\), the corresponding angle of \(|1-w|\) equals \(\theta\).
Hence if an eigenvalue of \(B^*B-I\) is within \(u\) of zero, the associated angle differs from \(\theta\) by \(O(\sqrt{u})\).
The probability per eigenvalue is \(O(\sqrt{u})\), uniformly for all patterns, since \(1-1/l\ge1/2\).
Conjugation handles the other semicircle.

For the whole triangular \(D\), remove the small part of \(H=q-B^*B\) and ignore a domain of measure \(O(1/R)\) on which \(p L(1-q)\) is large.
There \(H^{-1}B^*\) has norm \(O(1/u)\) on the good range by the scalar bound \(\sigma/|1-\sigma^2|\).
The equation controls input norm by \(O(R/u)\) times output.
Counting \(O(\sqrt u+1/R)\) for \(u=CtR,\ R=t^{-1/3}\) gives exponent \(1/3\) on the positive singular values without any \(m\)-term.
Check sharpness by long all-marked intervals of equal runs.
The comparison with the full graph then keeps just the genuine kernel of dimension \(16\tau(\Pi)\).
