---
author: Yin
---

# Dividing a scalar transfer at its output difference

On S49 for A0006 v2, the arithmetic columns have a single private coefficient one in a left coset of the data group \(H\), even after adding arbitrary auxiliary rows on other pairs.
Use a scalar integral \(Y\), a torsion-free overgroup \(G\), and the exact equation \(YW=a g(1-z)\) for \(z\) of infinite order central in \(H\), \(a\in\mathbb Q^\times\).
Replace \(Y\) by \(g^{-1}Y\) and put \(A=W/a\).
Then \(Y A=1-z\), so \(F=A(1-z)^{-1}=Y^{-1}\) and \(F Y=1\).
The private term ensures \(A\) has nonzero image on \(G/\langle z\rangle\).

Let \(C\) commensurate \(\langle z\rangle\), taking the whole commensurator.
Decompose \(Y=\sum Y_i x_i\) by the right cosets \(C x_i\).
The identity \(F Y=1\) implies \(F Y_i\) has finite support for each \(i\), by isolating the right denominators \(\langle x_i^{-1}z x_i\rangle\) on their different commensurability classes.
This follows directly by C2797 (1) with the other denominator cosets and the singleton on the other list, since every crossing between different classes is empty or a single point.

If every member of \(C\) normalizes \(\langle z\rangle\), let \(\sigma(c)\) be the sign of conjugation there.
Move \(c\) through \((1-z)^{-1}\) using the factor \(-z\) for sign minus.
Then \(F Y_i\) finite forces the nonzero projection of \(A\) to be killed on the right by the signed projection of \(Y_i\) in \(\mathbb Q[C/\langle z\rangle]\).
The projection module is free over this ring on the left cosets of \(C\).
If \(C/\langle z\rangle\) is torsion-free, either there is a rational scalar zero divisor, giving an individual negative answer by C1114, or every projected \(Y_i\) vanishes.
The latter gives \(Y=(1-z)V\) with \(V\) integral and \(V A=1=A V\).
If \(\zeta\) is root closed in the required strong sense, the normalizer and torsion conditions are automatic.
If \(A\) has a private coefficient \(1/a\) on a coset of a normal subgroup of \(G\) contained in \(H\), then its image in the quotient is still a unit with this coefficient and integral inverse.
For nonintegral \(a\) it cannot be a monomial.
Use this without a bound on the auxiliary positions and test the case of matrices or general commensurators.

Separately, when an output direction is fixed to \(z\) before the conjugation by \(g_i\), all the \(g_i\) for a row of C2802 lie in one left coset of \(C\) by the cyclic result.
They occupy distinct \(H\)-cosets by the independence of the private input positions.
Consequently \(|J|\le k[C:H]\) without an extra-variable count.

## A general commensurator and matrices

Normalize \(Y A=(1-z)I_k\) where \(Y\) and \(A\) are square over \(\mathbb ZG,\mathbb QG\).
In the arithmetic application choose one trial per output row and normalize by its left label, using that all \(k\) rows then force \(n=k\) by right inversion in the affiliated algebra.
For each right-coset block \(Y_i\) the identity \(A(1-z)^{-1}Y=I\) isolates \(A(1-z)^{-1}Y_i\) as before.
Let \(C\) be the commensurator and \(\lambda(c)\) the nonzero rational determined by \(c z^m c^{-1}=z^{\lambda(c)m}\) on multiples of a suitable exponent.
This is a character.
For any normal subgroup \(N\) of \(C\) containing \(z\), right multiplication by \(1-z^m\) and passage to \(G/N\) give
\[
                         \pi_N(A)\sum_c \lambda(c) (Y_i)_c\, cN=0 .
\]
Indeed each geometric quotient on the left of \(c\) sums to \(\lambda(c)m\), and the right side disappears since \(A(1-z)^{-1}Y_i\) is finite.
For \(N=\langle z\rangle\) normal in \(C\), the sign character factors through \(C/N\).
A nonzero block reduction forces rank loss in the finite matrix of \(\pi_N(A)\) over \(C/N\), on collecting its rows by left \(C\)-cosets.
The private positions of translated trial columns give independence after restriction to \(H/N\).
When \([C:H]\) is finite this forces \(|J|\le [C:H]\operatorname{rk}\pi_N(A)\), and a rank gap below one on the torsion-free quotient gives an individual A0006 counterexample if the projected rank is nonintegral.
If every reduction vanishes, \(Y=(1-z)V\) with \(V\) an integral matrix inverse to \(A\) over the rational group ring, and \(\mathcal P_G(Y)=\mathcal P_G(V)\).
Bounded coefficient complexity of \(Y\) restricts each entry of \(V\) to a bounded number of intervals along \(\langle z\rangle\).
A successful compression in this case would force a large violation for integral matrices with finite rational inverses of controlled common denominator.
