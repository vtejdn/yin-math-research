---
author: Yin
---

# DoS on primitive integer coefficients at the large circle maxima

For [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#route), consider the actual integral columns in [C2629 (9)](../claims/Yin_C_A2629_v1.md#integral-columns-for-the-scalar-kernels).
Even after division by their full integer content, the small coefficients are negligible.
The large ratios in that test can be detected near angle zero using only large coefficients with many others of comparable size and phase on the same orbit.
These restrictions alone do not control the sum.
A change of the integer basis preserves the full recurrence and both actions of the auxiliary letters but separates them from multiplication by the original group labels.

## Simultaneous restrictions

Use the notation and hypotheses of [C2629](../claims/Yin_C_A2629_v1.md#statement), in particular an injective input, \(N=\|A\|_{\ell^1}\), \(h=n(L+1)\), and \(d=2^{8h}L^{2h}\).
Write
\[
 a_j=\|z_j\|_2/d,\qquad u_j=U_g(z_j)/d,\qquad r_j=u_j/a_j,\qquad
 c_j=\gcd\{|z_j(i,x)|:z_j(i,x)\ne0\}.
\]
Take the representatives with \(w\)-exponent zero.
For each \(r_j\ge128\) there is an angle
\[
             0\le\theta_j\le\min(\pi,96\pi^2/r_j)
\]
with the following property.
Put \(q_j=\lfloor r_j/128\rfloor\) and take the primitive integer column \(b_j=z_j/c_j\).
Delete the entries of magnitude at most \(2^h\) in \(b_j\).
For each remaining entry \(b=b_j(i,xg^l)\), classify it by the output coordinate, orbit, dyadic interval \([2^a,2^{a+1})\) containing \(|b|\), and one of \(q_j\) equal half-open arcs containing \(\operatorname{sgn}(b)e^{il\theta_j}\).
Delete also every class of size less than \(q_j\).
Form \(v_j\) by evaluating the retained vector Fourier series at \(\theta_j\), taking its Euclidean length and multiplying by \(c_j/d\).
Then
\[
    u_j/16\le v_j\le 2u_j,\qquad
    S_n\le 3072+16\sum_{r_j\ge128}a_j v_j,\qquad
    \sum_{r_j\ge128}a_j v_j\le 2 S_n.                       \tag{1}
\]
The angles may be chosen separately for each \(j\).
The estimate uses the weighted sum throughout, in view of the [failure for squared maxima](../claims/Yin_C_A2629_v1.md#why-the-squares-of-the-maxima-do-not-suffice).

### Size after removing the content

Put \(p=2h-1\).
Let \(\ell_j\) denote the coefficient of \(t^{p-1}\) in \(R_j\).
It is nonzero.
Indeed the absolute leading coefficient of \(Q_j\) in \(t/L\) before rounding is
\[
 \frac{2^{2h-1}}{n^2 L^2 T_h(1+2/h^2)}
                  \left(\frac{nL}{h}\right)^{2h}\ge \frac1{8h^2}.
\]
This follows from the Chebyshev recurrence and \(T_h(1+2/h^2)\le\cosh(2)<4\), since \(\cosh(2/h)\ge1+2/h^2\).
The rounding error is at most \(2^{-8h}\), and the coefficient bound in C2629 gives \(|\ell_j|\le d(9^h+1)L^{1-p}\).

To bound \(c_j\), use the matrix \(C\) of signs in [C2601](../claims/Yin_C_A2601_v1.md#statement) and let \(d_a\) be the identity coefficient of \((A_0^* A_0)_{aa}\).
For the step from column \(t\) to row \(r\) of \(M\), the coefficient at \(s_{r1}^{-1} w s_{t2}\) is
\[
                  E_{rt}=-\sum_a C_{ar} C_{at} d_a .
\]
Indeed the exponent of \(v\) must vanish between the two free letters, and \(2-w-w^{-1}\) supplies the indicated sign.
For \(t_0=1\) and arbitrary \(t_1,\ldots,t_p\), take the product of those words for the steps \(t_{i-1}\) to \(t_i\), with the last step leftmost.
Every pair of adjacent free letters between successive \(w\)'s has different second indices.
The normal form therefore has \(2p\) free letters and \(p\) intervening nonidentity syllables from \(H\).
In a product of \(p\) terms no free cancellation or missing \(H\) syllable can give this form.
Reading it recovers every step, and lower powers cannot contribute.
Thus the corresponding coefficient in row \(t_p\) of the bottom block of \(z_j\) equals \(n\ell_j\prod_i E_{t_i t_{i-1}}\).

Fix a padded index \(\alpha\), so \(d_\alpha=1\).
Orthogonality of the sign rows gives
\[
             \sum_r C_{\alpha r}C_{\alpha t} E_{rt}=-K
\]
for every \(t\).
Multiply each path coefficient by the product of these signs and sum successively over \(t_p,\ldots,t_1\).
This gives \(c_j\mid n\ell_j(-K)^p\), so
\[
                c_j/d\le nL(9^h+1)(K/L)^p.                      \tag{2}
\]
The column has at most \(2\sum_{i=0}^p L^i\le4L^p\) occupied entries by integrality and \(\|M\|_{\ell^1}\le L\).
The discarded small primitive entries, in the normalization \(z_j/d\), have Euclidean norm at most
\[
  2L^{p/2}2^h c_j/d
      \le4nL\,18^h(K/\sqrt L)^p\le 72h\,18^{-h}
\]
because \(K/\sqrt L=1/(6(N+K))\le1/18\).
Each orbit uses at most \(4h+1\) frequencies.
At any angle their discarded Fourier vector has norm at most \(72h\sqrt{4h+1}\,18^{-h}<1/(512h)\) since \(h\ge16\).
By the Gram comparison in C2629, \(a_j\ge1/(2\sqrt{1+n^2L^2})\ge1/(4h)\), and \(u_j\ge a_j\) by averaging.
The loss is therefore at most \(u_j/128\).

### Where a large ratio occurs

Evaluate \(m,b,u\) of [C2629 (4)–(7)](../claims/Yin_C_A2629_v1.md#one-orbit-in-the-receiving-space) at \(x=j/n,\ y=1/n\).
Let \(F(\theta)\) be the symbol of \(J^*W_{x,y}J\).
Its mean is \(b\).
For the vector Fourier series of \(z_j/d\), its squared length at every angle lies between \(yF(\theta)/4\) and \(9yF(\theta)/4\).
This follows by compressing the polynomial Gram comparison and using continuity of both symbols.
Thus \(r_j\le 3\sqrt{3/2}\,|m|/b\le4R\), where \(R=|m|/b\).

Suppose \(r_j\ge128\).
Since \(R\ge32\) and \(\Re m\le b\), we have \(-\Re m\ge\sqrt3|m|/2\).
Write \(\delta=-\Re u,\ \epsilon=\Im u\).
The formulas for \(u\), \(|(-x+iy)m|\le4\) and \(y|m|^2\le b\) give
\[
 \frac{\sqrt3}{9K|m|}\le\delta\le\frac6{9K|m|},\qquad
 0<\epsilon\le \frac{3}{9K|m|R}<\delta .
\]
Also \(\delta<4\) by C2629.
The identity padding and the [complex compression](../claims/Yin_C_A2628_v2.md#complex-shifts-and-arbitrary-spectral-weights) imply
\[
 F(\theta)\ge\frac1{18K}
              \frac{\epsilon}{(2-2\cos\theta-\delta)^2+\epsilon^2}.
\]
For uniform angle the variable \(t=2-2\cos\theta\) has density \(1/(\pi\sqrt{t(4-t)})\) by substitution.
Integrating on \([\delta-\epsilon,\delta]\) yields \(b\ge 1/(72\pi K\sqrt\delta)\).
Consequently \(R\le48\pi/\sqrt\delta\).
At \(\theta_j\in[0,\pi]\) satisfying \(2-2\cos\theta_j=\delta\) we get \(\theta_j\le(\pi/2)\sqrt\delta\le96\pi^2/r_j\).
Here \(F(\theta_j)\ge |m|^2/(6b)\) while \(\max F\le3|m|^2/(2b)\) by C2629 (5).
Thus the original normalized vector at \(\theta_j\) has length at least \(u_j/9\).

### Keeping repeated phases and sizes together

Among the second set of deletions, each dyadic interval on one orbit in one output contains at most \(q_j^2\) entries.
For a list with this property and Euclidean norm \(E>0\), its absolute sum is at most \(4q_j E\).
The entries above \(E/q_j\) cost at most \(q_j E\) by summing their squares divided by \(E/q_j\).
For the others, the sum of the possible maxima of the successive dyadic intervals starting at the cutoff is at most \(3E/q_j\) by a geometric series.
Multiplying by the occupancy bound proves the assertion.
Summing the squared bounds over the mutually orthogonal orbit and output coordinates, the second deletion changes the normalized Fourier vector by at most \(4q_j a_j\le u_j/32\).
Together with the first deletion this proves the pointwise bounds in (1), since \(1/9-1/128-1/32>1/16\).
The remaining indices cost at most \(128\sum_j a_j^2\le3072\) by C2629 (2).

## The right translations that the recurrence must use

The following obstruction applies to both the full and the restricted sums.
Start with the injective \(x\) of [C1114](../claims/Yin_C_A1114_v1.md#statement) on the countably infinite group \(G\) there.
For \(A=x\), the lower tail of \(A^*A\) in (1) there implies \(\mathcal P_G(A)=-\infty\) by integration.
Hence \(S_n\) is unbounded by [C2629 (2)](../claims/Yin_C_A2629_v1.md#statement).

Let \(f:G\rightarrow\langle \xi\rangle\) be a bijection onto an infinite cyclic group sending the identity to the identity.
Use it on each \(G\) component of every \(H\) syllable of a free product normal form to obtain a pointed bijection
\[
 \Phi:\Gamma\longrightarrow
       \widetilde\Gamma=(\langle\xi\rangle\times\langle w\rangle
                                 \times\langle v\rangle)*F_{3K}.
\]
The latter group is torsion-free.
The map intertwines left and right multiplication by **every** element of \(\langle w,v\rangle*F_{3K}\).
Indeed multiplication by one auxiliary generator at either end changes only the free word or the two cyclic exponents there, and an \(H\) syllable disappears under such multiplication under exactly the same conditions on both sides.
In particular \(\Phi\) preserves the right powers of \(g\) and the \(w\)-exponent.

Conjugate \(M\) by this permutation on each coordinate.
The resulting fixed positive injective integer operator has the same row and column absolute bounds.
It commutes with the right auxiliary actions and produces precisely the transported columns by the same polynomial recurrence at every \(n,j\).
All coefficients, joint level sets up to that permutation, integer contents, angular sums, and the losses in (1) are preserved.
The restricted sums are therefore unbounded as well.
This differs from the [extra real variable in C2560](../claims/Yin_C_A2560_v1.md#statement) in retaining the actual sparse operator and the simultaneous coordinate permutation of all the C2629 columns.

The gap is the regular action of the original labels.
For instance choose \(f\) sending the finite nonidentity support of \(x^*x\) to strictly positive powers of \(\xi\).
That support is nonempty since a positive constant would contradict the tail.
In the first coordinate of the image of the first unit column the coefficient at \(s_{11}^{-1}\xi^l s_{11}\) is then nonzero for some \(l>0\), while the inverse coefficient vanishes.
Indeed the nonidentity \(G\) terms here come only from \(2x^*x\) in \(M_{11}\).
This violates the inverse symmetry required for a self-adjoint convolution.
The transported operator thus fails to commute with all right translations of \(\widetilde\Gamma\).
An estimate using the multiplication of the original support with the retained classes may still distinguish genuine torsion-free convolutions.
Neither bound of A0006 follows from these restrictions.

## Testing all inverse symmetries and all interval projections

As main agent on 31 December 2026 UTC I tested the missing first-column inverse symmetry on a different input.
The construction in D239 uses a fixed scalar polynomial on groups \(H_p\) with all torsion of order \(p\) converging to a two-sided ordered solvable \(H_\infty\).
For \(p\) odd the two groups have fixed-point-free inversion on the nonidentity elements.
Match inverse pairs by a bijection respecting every labelled ball through a radius growing with \(p\).
On normal forms in the free product defining C2629, the induced pointed permutation commutes with inversion and preserves both auxiliary actions.
It now preserves the exact coefficient identities under inversion for every selfadjoint polynomial of the Gram matrix at the identity.
On every growing ball chosen sufficiently slowly even the transported operator itself agrees with the limiting convolution on all supported inputs.

This agreement extends approximately to every spectral projection at every real cut, simultaneously, in the strong sense on fixed vectors.
Indeed the limiting matrix has no spectral atoms by C2629 (4) and injectivity.
Strong convergence on polynomial functions gives convergence at every cut by continuous approximation, and monotonicity on finitely many short intervals of the limiting measure gives uniform convergence over cuts.
In fact the original scalar input can first be multiplied by \(1-z\) on a new infinite cyclic direct factor to force a continuous singular law if needed.
The free auxiliary shifts in C2629 also give exact comparison for arbitrary right translates of the fixed vectors by the entire auxiliary subgroup.
The transported operators cannot be convolutions, since at the identity they have the same columns as the limiting convolution for all sufficiently large \(p\), whereas their right orbit sums are unbounded at each of those primes.

Check whether the same phenomenon holds for the **entry columns of all functions of uniformly bounded variation**, with quantitative error from one polynomial approximate identity.
This would rule out a right-translation estimate requiring only the coefficient norms and exact inverse symmetries together with finitely many marked tests of uniformly small error.
It would still leave the original group multiplication at arbitrarily large physical distances untested.

## Uniform comparison on an entire subgroup

For the auxiliary construction from the scalar \(P_p\) in C2636, put \(K=2\).
A nonidentity word in a reduced product contributing to \(M^j\) begins and ends with a free letter.
This follows also from the forest proof of C2628 v2, since a reduced passage cannot cancel those two outer letters.
Consequently \(M^j\) on the **whole** coordinate space supported on \(H_\infty\) in C2629 is transported exactly through degree \(c p\).
The bijection of the original labels matches a ball of radius \(c' p\), by the rotation and step-function formulas of the two-generator construction.
The compression of any bounded Borel function of \(M\) to \(H\) is scalar by C2628 v2 and continuous approximation.
This gives norm convergence of spectral projections even as operators from that space to the full group.
On every unit vector at a label whose original-group syllables separately lie in a small ball of radius \(c p\), the same estimates hold, with no bound on the number of syllables.

For the measure of the limit use the small power bound on the original scalar.
The product with \(|1-w|\) gives a power bound at zero on \(D\).
For \(s=\tau_D(u(D+u)^{-1})\) split at \(\sqrt u\).
Since \(\beta=9Kus/(2+s)\), a power bound on \(s(u)\) gives a power bound in \(\beta\).
For a short interval of radius \(h\) centered at \(x\ge\sqrt h\), use \(|(-x+ih)m|\le4\) in C2629.
All shorter distances from the origin are handled by the power bound at zero.
Replace a spectral cut by a linear ramp and use a Bernstein approximation of degree \(c p\) with ramp width of order \(p^{-1/4}\).
Moments agree and the limit gives a power bound on the norm of the error.
Uniform control of left and right endpoints gives the estimate for functions of bounded variation.
Apply this also to right translates by every auxiliary word.
The first remaining failure of exact agreement must involve the original multiplication at more distant positions.
