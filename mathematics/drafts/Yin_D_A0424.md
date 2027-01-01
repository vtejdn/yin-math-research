---
author: Yin
---

# Two inverse pairs and a relation of length at most five

For A0006 v2 on S49, take \(X=3-\alpha(a+a^{-1})-\beta(b+b^{-1})\) positive on the regular representation of a torsion-free group with distinct inverse pairs and noncommuting \(a,b\).
The four-regular covering tree points to a short negative relation.
The harder cases of a relation of length at most five reduce to a central power \(c^2=a^3=z\).
Letters can be inverted or exchanged.
If the two occurrences of the less frequent letter have opposite exponents, conjugation to a power is covered by the separate D425.
With equal exponents the relation is \(b a^i b a^j=e\) and \(c=b a^i\) satisfies \(c^2=a^{i-j}\).
The cases \(i-j=0,\pm1\) give commutation.
The case \(|i-j|=2\) gives a quotient of the infinite dihedral group modulo the central square.
After orienting \(a\), difference three gives \(0\le i\le3\), with \(b=c\) or \(b=c a^{-1}\) up to inversion and conjugation by \(a\).

In the quotient by \(z\), let \(B,A\) denote the order three and order two generators.
Work at a central parameter \(e^{i\theta}\), writing \(h=e^{i\theta/6}\), \(a=h^2B,\ c=h^3A\) for the corresponding twisted shifts on the quotient.
An infinite quotient excludes \(\alpha=1\) at \(\theta=0\).
Indeed the compression to \(B\)-invariants of either remaining term is twice the compression of \(\beta A\).
The graph on \(B\)-cosets joined by \(A\) is infinite, connected and has no loops.
Edge weights are at least \(1/3\).
A long geodesic with adjusted signs gives a compression larger than \(1/2\), contradicting positivity.

For \(b=c a^{-1}\), \(K=\beta A\), and \(\alpha=-1\), set \(s=\sin(\theta/6)\), \(P=(1+B+B^{-1})/3\).
Expansion gives
\[
 X=(K-2is-h B^{-1})^*(K-2is-h B^{-1})+
                       (3-12s^2)P .
\]
The coefficient is nonnegative on the chosen circle interval.
The first factor has least norm at least \(\sqrt{1+4s^2}-1\), by selfadjointness of the involution.
Thus the logarithm is bounded below by the integral of a fourth-order power at a single angle.
No continuity of spectral projections in the twist is needed.

For \(b=c\) and a nonamenable quotient let \(R=(1+K)/2\).
The sum of the \(P\) and \(1-R\) spaces is closed with a uniform angle bound in all twists.
Otherwise absolute values of unit vectors would be almost invariant for the ordinary translations.
The projection \(Q\) onto \(R\cap\ker P\) thus varies strongly continuously and has trace \(1/6\) in the untwisted fiber.
At this common compression, \(X\) has a scalar of order \(\theta^2\) and the term \(i\sin(\theta/3)(B-B^{-1})\).
Positivity from both sides of zero forces \(Q(B-B^{-1})Q=0\) at zero.

For every \(f\) in \(Q\), write \((B-B^{-1})f=u+v\) with \(Ku=-u,\ Bv=v\).
Then \(w=u+3f\) obeys \(B w=-K w\), and \(Rw=3f\).
Conversely \(B w=-K w\) gives \(Rw\in Q\), and \(R\) is injective on this eigenspace by nonamenability.
Their regular dimensions agree.
Thus \(AB\) has order six from the regular cyclic trace.
With \(C=AB,\ t=A C^{-3},\ t_i=C^i t C^{-i}\) we get \(t_{i+3}=t_i^{-1}\) and \(t_i t_{i+4}t_{i+2}=1\).
Hence \(t_1=t_0t_2=t_2t_0\) and the quotient is virtually abelian, a contradiction.

For larger girth one can work with \(A_{\rm s}=3-X\) and the signed sums \(P_i\) of freely reduced words of length \(i\).
The tree polynomial with coefficients \(36,27,15,6,2\) has residual \(-3P_3-2P_5\) after multiplication by \(X\).
Thus up to degree nine the signed nontrivial return counts must compensate a constant \(648\).
A ball of radius three around a central edge has eigenvalue three.
If no negative relation of length at most eight exists, push the positive eigenvector down by taking the square root of the sum of squares in each group fiber, with common signs.
This contradicts injectivity or requires the residual to vanish on the boundary.
