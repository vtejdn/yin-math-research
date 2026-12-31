---
author: Yin
---

# From a fixed integral matrix to one positive element at arbitrarily large odd primes

On 31 December 2026 UTC I continued [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on S49 using the issue left by D238.
An input group with no involutions would allow the relabelling of its coefficients to preserve inverses at every radius.
I want a single scalar word polynomial, independent of the prime, to keep the divergent logarithm even on groups which converge to a torsion-free group.
C1114 uses the two involutions for its scalar step.
C2179 provides a fixed matrix and a pair of elements of order \(p\), but its displayed contraction uses an inverse.
The following column uses just two differences and has two subspaces giving the same output in separate coordinates.

Use \(K_p=L_p\rtimes C_p\) of C2179, with \(g\) the rotation, \(h=e_0 g\).
The involutory automorphism sending \(g\) to \(h\) and each lamp to its negative preserves all relations, including the order of the rotation.
Write \(J_p=K_p\rtimes\mathbb Z\) with infinite generator \(s\) implementing this swap.
Use the same construction at infinity with the two-sided free abelian lamp group and infinite rotation.
All finite subgroups for finite \(p\) lie in the first factor and inject into \(C_p\).
The limit is torsion-free and solvable.
Put
\[
                        X=1-g,\qquad Y=(1-g)s=s(1-h).
\]
The column \((X,Y)^{\mathsf T}\) has kernel zero since \(g^{-1}h\) has infinite order.
But on the \(h\)-fixed space \(E\) of trace \(1/p\),
\[
              (X,Y)^{\mathsf T}\xi=(X\xi,0),\qquad
              (X,Y)^{\mathsf T}s^{-1}\xi=(0,X\xi).
\]
The map \(X\) on \(E\) is injective.
Its range has trace dimension \(1/p\) in closure.
These two images in distinct coordinates suffice.
No uniform lower bound for \(X\) on \(E\) is needed.

Tensor \(d\) independent copies to encode any matrix padded to \(2^d\), keeping the above single column \(F\).
Use \(F^* (B\oplus I)F\) for a positive injective integral \(B\) on a separate group.
This scalar is injective.
On inputs using the two stipulated spaces independently, \(F\) acts by the same \(X^{\otimes d}\) on each of the separate address coordinates.
Norm and dimension comparison therefore retain a factor \(p^{-d}\) of the small spectral mass, with a threshold enlarged only by a fixed constant.
At infinity use the uniform power tail of \(X^*X+Y^*Y\) and the tail of \(B\) to control the scalar by the same dimension argument.
Apply this to C2179 and check whether even two generators and coefficient-level convergence of all the auxiliary tests can be retained as in C2274.

At a fixed odd prime this gives a scalar example without involutions.
For D238, choose a pointed bijection to a torsion-free group respecting inversion, and where useful preserving increasing balls as \(p\) grows.
This preserves every coefficient symmetry of the polynomial matrices at the identity, the sparse operator, the auxiliary actions, and the large phase sums in D238.
The multiplication of original labels at all distances still needs to be used.
A torsion-free analog of this column with a positive-dimensional coincidence of the two images for separate inputs would imply a fractional nullity.
Test that obstruction explicitly rather than assuming it away.

## A two-sided order in the limit

The literal swap above need not preserve a two-sided order at infinity.
Replace it by the automorphism \(\alpha(g)=h,\ \alpha(e_i)=e_{i-1}\), and use \(s^{-1}as=\alpha(a)\).
The lamp map is a permutation commuting with the rotation and \(h^p=1\) at the finite stages.
It gives an automorphism by the lamp and quotient exact sequence.
In particular
\[
                        \alpha(h)=e_{-1}h=g^{-1}h^2 .
\]
This choice preserves the shift-first lexicographic order at infinity.
Set \(X=1-g,\ Y=-g s^{-1}(1-h)\).
For \(\xi\) fixed by \(h\) the two inputs are now \(\xi,s\xi\).
The second gives \(Xs\xi=0\) and \(Ys\xi=(h^2-g)\xi=X\xi\).
Thus the same lower tail works, and every argument in C2274 that needs an ordered solvable limit remains available.

In the quotient of a torsion-free group the cyclic kernel spaces disappear unless there is an actual relation, so check the exact trace defect of an abstract column before trying to specialize this device.
