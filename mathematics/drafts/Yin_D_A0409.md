---
author: Yin
---

# Hiding the divergent regular evaluation from every fixed finite matrix substitution

For A0006 v2 on S49, try to strengthen D408 by requiring determinant class for every polynomial matrix in the coefficient tuple with invertible constant term.
Use the same group, now on three directed letters \(u_0=t,u_1=xt,u_2=(u_0u_1)^{-1}\), so every inverse is a positive word.
A homogeneous polynomial identity on all matrix tuples of size \(r\) can be obtained by alternating \(r^2+1\) different binary words of the same length.
The result is nonzero at \(u_0,u_1\) since the binary words form a free semigroup.
Multiply at the end by a positive word for the inverse of the common \(t\)-power, giving a nonzero polynomial \(\psi(x)\).
Take a dyadic multiple of the product with the adjoint, using positive words also for the adjoint before substitution.
After evaluation this gives \(D(x)\) with \(0\le D(x)\le 1/2\) and positive integral.
Before evaluation it is still an identity for arbitrary pairs of matrices of dimension at most \(r\), even treating the third letter as independent.

At the group evaluation use \(Q(x)=(1-D(x))^N\).
Its full logarithm is at most \(-c_r N\).
Realize \(1-Q\) as the identity polynomial factor giving \(D\) times a short representation of the Laurent polynomial \(\sum_{j=0}^{N-1}(1-D)^j\).
This Laurent polynomial has norm at most \(N\) and degree \(O_r(N)\).
Split powers into two halves of binary words as in D408, using a final negative shift and a translation for a common monomial to center the powers.
The dense scalar block has Hilbert--Schmidt norm bounded by \(N\) by Parseval, so \(O(\log N)\) auxiliary scalar doublings make all of its entries into a bounded operator.
All fixed words and alternating sums may use size depending on \(r\).
Thus the total circuit size is \(O_r(\sqrt N)\), with bounded coefficients uniformly even in \(r\).
Ensure **every edge** uses a single formal letter, no nonidentity constant term, by using a pair of positive inverse words for the identity or by absorbing scalar transitions into a neighboring letter.
Use identical lengths in each layer of the circuit so cycles have the same length.

The square linear pencil \(I-\sum A_i\otimes u_i\) obtained by feeding the output back has determinant one upon **every** substitution of arbitrary \(r\)-square scalar matrices for its labels, since the transfer vanishes.
The transfer at the group is \(1-Q\), giving the negative logarithm.
Use a direct product with \(r\to\infty\), taking \(N\) sufficiently large at each step.
For each fixed size of constant-invertible matrix polynomial without adjoints in the coefficient variables, linearization and the identity then give determinant class, since only finitely many early blocks are exceptional.
This requires checking exactly what happens at singular scalar constant terms and at adjoints.
They are outside the first test.
An injective example on a fixed regular representation with all such finite tests requires separate control of the unbounded denominators.

Use the three labels \(g_0=t,\ g_1=xt,\ g_2=(g_0g_1)^{-1}\), so all inverses are positive words.
The identity can also be implemented by the three-letter path.
The alternating identity needs no outside theorem since its degree is chosen above the vector-space dimension of the matrix algebra.
Make the positive trigger \(f=\psi^*\psi/C\) with \(C\) a power of two and \(\sup f\le1/2\).
Use \(z=(2+\cos\theta)/4\) as an independent scalar coefficient, so \(z\in[1/4,3/4]\).
The transfer is \(z f\sum_{j=0}^{N-1}(1-z f)^j\), with the first factor formed as the identity word polynomial, giving Schur complement \((1-z f)^N\) on the group.
At every finite matrix substitution the determinant at \(z=0\) is one, so even the finitely many early blocks have integrable inverse powers of some positive order after averaging in \(\theta\).

In every late block the transfer vanishes on all substitutions of each fixed size because of the alternating factor.
The directed circuit can have path length \(O_r(1)+O(\log N)\), even with the scalar amplifiers, the final translation and positive words in place of constants.
Triangular inversion and the Schur formula give an inverse norm polynomial in \(N\) at each fixed matrix substitution.
Choose \(N\) exponentially large compared with every constant depending on \(r\) so the size is at most \(N^{2/3}\), the path length is at most an absolute multiple of \(\log N\), and the normalized negative logarithm on the group is at least \(N^{1/4}\).
Weights proportional to \(N^{-1/4}\) now give infinite group loss and a positive inverse moment for every fixed matrix substitution.
The same reasoning applies to every matrix polynomial without adjoints in the three coefficient operators whose scalar constant matrix is invertible, by ordinary linearization with a constant invertible block.
The scalar entries in each coordinate of the coefficients can all be trigonometric polynomials with dyadic Fourier coefficients.
The auxiliary coefficient algebra is not an integral group algebra.
