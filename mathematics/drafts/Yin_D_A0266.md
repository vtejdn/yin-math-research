---
author: Yin
---

# DoS on how soon new relations must affect a fixed walk

For A0006 v2 on S49, a delegated agent-S for Yin on 31 December 2026 UTC compared adding long relators with fixed templates, using C2151, C2053, C2179, C2272 and C2660.
This is the returned mechanism and its outstanding test.
The comparison with the local power test D265 also needs attention.
No group realizing the nonregular example is known here.

## Comparing several alternative markings with a single reference

Use the fixed rational unitary of C2151 with its group labels as marking.
Use matrix trace divided by the matrix size just in this test, so the scalar spectral measure is a probability.
Set
\[
  F_N(z)=\left|N^{-1}\sum_{a=0}^{N-1}z^a\right|^2,\quad
  e_j=\tau(F_{2^j}(U)),\quad \delta_j=e_j-e_{j+1}.
\]
The sum of \(e_j\) after removing the atom at one differs from the base two negative logarithmic integral of \(|1-z|\) by a bounded amount.
This follows by summing the errors \(O(4^j |1-z|^2)\) while \(2^j |1-z|\le1\) and a geometric tail afterwards.

With \(z=e^{i\theta}\),
\[
 F_{2N}=F_N\cos^2(N\theta/2),\qquad
 F_{2N}-F_{4N}=4\cos^4(N\theta/2)(F_N-F_{2N}).
\]
Thus \(\delta_{r+1}\le4\delta_r\).
If \(H,G\) agree on the identity of words through length \(2^{r+1}-1\), their \(e_r,\delta_r\) agree.
Consequently
\[
             |e_j(H)-e_j(G)|\le(4^{j-r}-1)\delta_r(G)/3\quad(j\ge r).
\]
For \(0<\alpha<1/2\) take the least \(0\le r=r(j)\le j\) with \(2^{j-r}\le e_r^{-\alpha}\), using infinity at zero.
Even changing the comparison marking independently at each \(j\) under this agreement, summing the geometric estimates in each group of \(j\)'s with the same \(r\) gives total error at most
\[
          \frac49\sum_{e_r>0}\delta_r e_r^{-2\alpha}
                                \le\frac4{9(1-2\alpha)} .
\]
The last comparison integrates over the successive intervals \([e_{r+1},e_r]\).
If \(e_j\asymp1/j\), this rules out accumulating direct gains from changes delayed until lengths of order \(2^j/j^\alpha\) for any such \(\alpha\).

## The suggested moment model at the boundary

On the circle use density
\[
    w(\theta)=1-t+\frac{t\pi}{|\theta|(1+\log(\pi/|\theta|))^2},
                 \qquad 0<t\ll1
\]
with normalized Lebesgue measure.
It has no atom at one, \(e_j\asymp t/j\), and divergent logarithm.
Take \(N=2^j,\ q=\lfloor\beta N/\sqrt j\rfloor\) with small fixed \(\beta>0\).
Remove the singular part \(T_j\) on \(|\theta|\le1/N\) and move its mass \(a_j\) to the uniform probability \(\sigma_j\) on \(5/N\le|\theta|\le6/N\).
Correct the moments by adding the density
\[
             h_j=(2\mathcal F_{2q}-\mathcal F_q)*(T_j-a_j\sigma_j),
             \qquad \mathcal F_q=q F_q .
\]
This preserves all moments through \(q\).
Near zero, up to \(\pi/(4q)\), the cosine expansion has nonnegative contributions.
Outside, the proposed second difference estimate is \(|h_j(\theta)|\le C a_j q/(N^2\theta^2)\), small compared with the singular density for sufficiently small \(\beta\).
The proposed norm bound is \(\|h_j\|_1\le C a_j(q/N)^2\).
The new measures have finite logarithms but change \(e_j\) by order \(t/j\).
These estimates require full checking.

One can try to make the nonzero low Fourier coefficients zero through a fixed large cutoff by decreasing \(t\), and round \(b_n=2^n\widehat\mu(n)\) thereafter to integers satisfying \(b_n\equiv b_{n/p}\bmod p^{\nu_p(n)}\) simultaneously for \(p\mid n\).
The total perturbation of densities is bounded by the tail of \(\sum n2^{-n}\), and common prefixes can use the same rounding.
For a realization with the eight dimensional reflection template of C2151, try \(M=\operatorname{diag}(z,z,-z^{-1},-z^{-1})\).
The proposed eigenvalues are \(\pm i,\pm z,\pm\bar z\) with the multiplicities giving order eight.
The circular trace on \(z\) in this model is not its regular trace in a torsion-free group.

## Discriminating test

Seek actual torsion-free marked quotients \(P_j\to Q_j\) with a single fixed template, matching identities through length \(c2^j/\sqrt j\), no fixed vectors, \(e_r\asymp 1/j\) at the largest shared prior \(r\) above and \(e_j(Q_j)-e_j(P_j)\gtrsim 1/j\).
If available, test simultaneous retention of earlier inequalities at scales \(j_n=2^n\).
Every finite prefix with the same two positive constant bounds on \(j_n e_{j_n}\) realizable on torsion-free groups gives an atomless divergent limit by marked compactness and monotonicity.
The numerical scheme does not supply these simultaneous prefixes.
Conversely an estimate with a smaller cumulative gain for actual group quotients could move the boundary.

## A sharper transition and a shorter proof of the lower estimate

For the common reference measure, allow a different comparison for each \(j\).
Use \(e_j\le C/(j+1)\), the scale \(N=2^j\) and matching through
\[
              q=\left\lfloor c N(\log j)^\beta/\sqrt j\right\rfloor
\]
for fixed \(c>0\) and arbitrary real \(\beta\).
For \(r\) maximal with \(2^{r+1}-1\le q\), the estimate in the first section gives a constant times \(j\delta_r/(\log j)^{2\beta}\).
Here \(r=j-O(\log j)\) and each \(r\) occurs only boundedly often.
Summation by parts gives a uniform bound when \(\beta>1/2\), in fact by grouping at \(2^l\le r<2^{l+1}\) and bounding this block by \(C/l^{2\beta}\).

Conversely use the same singular reference density and \(d=\epsilon t\min(1/j,N^2/(j^2 q^2))\) for the removed mass, choosing \(\epsilon>0\) small.
Remove exactly the singular portion of mass \(d\) at \(|\theta|\le a\) for \(a\le1/N\).
Even for very small \(d\) this eliminates the divergence at the comparison.
Move to the band \(5/N\le|\theta|\le6/N\).
Use the same kernel correction \(h\) as above.
The coefficient discrepancy at frequencies \(1\le n\le2q\) is nonnegative, so \(h\) is nonnegative at \(|\theta|\le\pi/(4q)\).
For \(|\theta|\ge\pi/(4q)\), \(6/N=o(1/q)\), the explicit second derivative of \(\sin^2(l\theta/2)/(l\sin^2(\theta/2))\) is \(O(q/\theta^2)\) for \(l=q,2q\) and all relevant translates.
Evenness yields \(|h|\le C d q/(N^2\theta^2)\).
Relative to the singular density, this costs \(O(d q^2 j^2/(t N^2))=O(\epsilon)\).
For the difference in \(e_j\) use the Fourier coefficients directly.
On frequencies \(N/8\le n\le N/4\) the correction is zero and \(\cos(n/N)-\cos(5n/N)\) is bounded below.
For \(n<N\), \(n|\theta|\le6\) in the target band, so the cosine after moving need not always decrease for mass initially at \(1/N\).
Use the safer band \(2/N\le|\theta|\le3/N\) throughout, ensuring monotonicity on all frequencies \(1\le n<N\).
The remaining coefficients all contribute with the same sign and the difference is at least a constant times \(d\).
The series of these differences diverges precisely on the required side \(\beta\le1/2\) by this lower bound and the preceding universal upper estimate.

One can keep the formal integrality simultaneously on **all** matrices over the two generators \(2z,2z^{-1}\), using the primitive word calculation of C2208 or C2209.
For each fixed finite cutoff first zero out the low frequencies of the reference by a bounded density perturbation of size \(O(t)\) with a cutoff-dependent constant.
Make \(t\) small after fixing this cutoff.
The same initial correction works on each comparison by matching.
Then round the remaining moments recursively.
The change of the difference from rounding has order \(O(q2^{-q})\) by common prefixes, negligible against \(d\).
For the order eight reflection, the four unexpected eigenvalues are two copies each of \(i,-i\), with the other four \(z,-z,\bar z,-\bar z\).
At even \(N\) the sum at \(z,-z\) uses only even frequencies with the same sign in the difference.
