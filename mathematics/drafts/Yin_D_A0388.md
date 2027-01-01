---
author: Yin
---

# All embeddings into the original groups and their finite products

In A0006 v2 along S49, the triangular rank test should apply to every image of the original cyclic generator which survives in an arithmetic group.
For a group \(H\) of C787 the quotient by its central generator has a finite triangle complex with contractible universal cover, using the original complex with a separate three-edge loop without its face at the base for every additional free generator.
Thus the quotient has rational cohomological dimension at most two and \(H\) at most three by resolving the quotient group ring by the central difference.
Every nonidentity deck element has positive stable displacement by the midpoint calculation of C2806.

For any \(w\) in \(H\) with nontrivial image modulo the center used in the presentation, a commensurating element preserves the absolute power ratio since the stable displacement in the quotient is positive and conjugacy invariant.
Choose a common exponent \(m\) normalized up to sign by the given finite list.
A character on the centralizer detects \(w^m\) by applying the axis comparison in the quotient.
One direct formula uses the action on the cover, \(a=w^m\), a point \(o\), and
\[
  f_N(g)=\frac{1}{N^2}\sum_{j=0}^{N-1}
         \big(d(o,a^j g o)^2-d(o,a^j o)^2\big).
\]
The mixed difference in each summand for two elements \(g,h\) commuting with \(a\) is at most \(d(o,g o)^2+d(o,h o)^2\) in absolute value by the CAT(0) quadrilateral inequality.
Indeed use \(o,g^{-1}o,a^j o,a^j h o\) and apply midpoint comparison twice for either diagonal pair.
The sequences are bounded and \(f_N(a)=d(o,a^N o)^2/N^2\) tends to a strictly positive value.
Pass to a common subsequence on the countable generated subgroup.
The resulting homomorphism to \(\mathbb R\) gives a homomorphism to \(\mathbb Z\) nonzero on \(a\) by finite generation.
Thus the quotient by \(\langle w^m\rangle\) of the orientation-preserving subgroup is virtually a subgroup of \(H\), with finite rational cohomological dimension.
If \(w\) is central in the specified cyclic subgroup then the quotient by each power is just a finite extension in the kernel of the map to the original quotient.
Use finite subgroup averaging.

For any homomorphism to a direct product of these groups retaining all marked infinite orders, only a finite number of factors is needed.
If one coordinate has nontrivial image in its triangle quotient, use it for the character.
Otherwise the element lies in the central free abelian subgroup and quotienting by the cyclic group leaves a finitely generated abelian kernel.
In these cases C2816 removes the triangular excess, so C2815 forces a lower bound for all the integral diagonal blocks combined.
