---
author: Yin
---

# Two paths to the same output in a scaled product

On 31 December 2026 UTC a delegated researcher for Yin tested the [two distinct factors of C2015 (1)](../claims/Yin_C_A2015_v1.md#why-look-at-the-two-products) along [S49](../strategies/Yin_S_A0049.md) for [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract).
The proposed shift allows changes to the second factor at every site and permits repeated product labels.
It fails because one quotient of two outputs would have to be sent to its inverse and to a strictly larger multiple of its inverse.
Under (1) a separate argument forces injectivity at the sites where this quotient is needed.

## The proposed construction

Let \(J\) be any torsion-free discrete group and put \(H=J^{(\mathbb Z/2)^2}\), the direct product of four copies indexed by the two-dimensional vector space over \(\mathbb F_2\).
Let \(\kappa,\lambda\) permute the copies by translation by the two basis vectors.
On the unrestricted product \(G=H^{\mathbb Z}\), regarded as a discrete group, take
\[
  (\alpha x)(i)=x(i-1),\qquad (\gamma x)(i)=\gamma_i(x(i)),\qquad
  \beta=\alpha\gamma .
\]
This group is torsion-free by checking each coordinate.
Take a path \((v_i)_{i\in\mathbb Z}\) on \(\mathbb Z/5\) using all the directed edges \(v\to v+1,v\to v+2\), with \(\gamma_i=\kappa,\lambda\) respectively.
For example one can concatenate, in either order and with arbitrary repetitions, closed walks of five steps of one type from zero, using both types.
The graph allows a direct transition and a two-step transition to the same vertex without a reverse edge.

For arbitrary finite lists of maps \(x_a,y_b:\mathbb Z/5\to H\) and matrices \(P_a,Q_b\in M_k(\mathbb Z)\), \(k\ge1\), use
\[
       A=\sum_a P_a (x_a(v_i))_{i\in\mathbb Z},\qquad
       B=\sum_b Q_b (y_b(v_i))_{i\in\mathbb Z}.
\]
One may require the twist on every outgoing edge to move at least one coordinate of an actual label of \(B\).
For \(q\ge2\) integral the target is
\[
              T=AB=q\,\alpha(A)\beta(B),\qquad T\text{ injective}.       \tag{1}
\]
Here and below use left convolution and the group trace summed on matrix diagonals.
For two bounded square factors injectivity of their product is equivalent to injectivity of both, by the rank inequalities in [C2769 (11)](../claims/Yin_C_A2769_v1.md#two-different-factors).
To apply [C1327 (4)–(5)](../claims/Yin_C_A1327_v1.md#two-products-with-given-marginal-laws) with the transported pair first, divide the trace by \(k\), rescale both pairs to contractions and take \(d=\log q\).
A solution would give divergent negative logarithms for both original matrices, disproving both torsion-free bounds at fixed size and finite total absolute coefficient sum.

All label relations for the equation in (1) can be imposed simultaneously.
For each pair \(a,b\) form two functions on the ten edges \(v\to w\),
\[
  x_a(w)y_b(w),\qquad x_a(v)\gamma_{vw}(y_b(v)),
\]
where \(\gamma_{vw}\) is the corresponding twist.
Attach the coefficients \(P_aQ_b,-qP_aQ_b\), respectively.
The sum in each class of identical functions must vanish.
This condition is also sufficient for the equation, since evaluating on the path visits every edge and gives precisely the labels of \(\alpha^{-1}T-qA\gamma(B)\).
It retains cancellations involving any number of intermediate matrix indices.
Injectivity can be tested on a single copy of each vertex, since duplicating coordinates embeds the subgroup carrying the matrices and preserves their regular laws by decomposition into right cosets.

## A local obstruction for arbitrary site maps

Keep the equation in (1) and the shift notation, now with arbitrary \(H\), arbitrary site automorphisms and arbitrary finite group-ring matrices.
For any list \(f:I\to\mathbb Z\) with \(I\ne\varnothing\), including lists with repetitions, write \(A[f],B[f],T[f]\) for the images under
\[
         H^{\mathbb Z}\longrightarrow H^I,\qquad
         x\longmapsto (x(f(j)))_{j\in I}.
\]
Collect coincident labels.
Write \(A_i,B_i,T_i\) for singleton images.
For \(F=\operatorname{supp}T\) fix the order of the labels and write \(z_i=(g(i))_{g\in F}\).
Replacing a position in \(f\) by another with the same \(z_i\) leaves \(T[f]\) unchanged, even if the two individual factors change.
The projected version of \(\alpha^{-1}T=q A\gamma(B)\), as in [C2769 (9)](../claims/Yin_C_A2769_v1.md#unchanged-intervals), gives
\[
       T[f]=A[f]B[f],\qquad
       T[f+1]=q A[f]\gamma_f(B[f]),                                   \tag{2}
\]
where \(\gamma_f\) acts at coordinate \(j\) by \(\gamma_{f(j)}\).
In particular injectivity of \(T[f]\) is equivalent to injectivity of \(T[f+1]\) by the square factor test.

Suppose three sites \(s,t,r\) satisfy
\[
 \begin{gathered}
 z_t=z_s,\quad z_r=z_{s+1},\quad z_{t+1}=z_{r+1},\qquad
 A_t=A_s,\quad B_t=B_s,\\
 \rho=\gamma_t\gamma_s^{-1},\qquad \rho^2=\gamma_r^2=\mathrm{id}.
 \end{gathered}                                                    \tag{3}
\]
The three transitions have outputs \(v\to w,\ v\to u,\ w\to u\) with \(v=z_s,w=z_r,u=z_{t+1}\).
We claim that **every nonempty finite list gives a noninjective product**.

First, injectivity on any finite list would imply injectivity at every singleton.
Indeed one may advance any one entry from \(s\) to \(s+1\) while leaving all the others \(h\) fixed, preserving the truth of injectivity.
The lists used in order are
\[
     (s,h),\quad (t,h),\quad (t+1,h+1),\quad
     (r+1,h+1),\quad(r,h),\quad(s+1,h).
\]
The first, third and fifth changes preserve the output by (3), and the second and fourth use (2) in opposite directions.
The same reasoning works for any simultaneous selection of entries equal to \(s\).
Shifting the entire list by \(s-i\) before this comparison and back afterwards permits a change from any \(i\) to \(i+1\).
Reversing the comparison permits a decrease.
One can therefore reduce any finite list to repetitions of one arbitrary site, preserving injectivity.
The diagonal embedding of \(H\) into the product preserves the regular law, giving the singleton assertion.

Now suppose the singleton products are injective.
Work in \(L^0(M_k(\mathcal N(H)))\), taking affiliated closures in products and using the inverses of injective squares as in [C2319 (1)](../claims/Yin_C_A2319_v1.md#two-finite-computations).
By (2) and (3) the same unit satisfies
\[
  R=T_{s+1}^{-1}T_{t+1}
    =\gamma_s(B_s)^{-1}\gamma_t(B_s)
    =T_r^{-1}T_{r+1}
    =q B_r^{-1}\gamma_r(B_r).                                      \tag{4}
\]
The first cancellation uses the common left factor \(q A_s=q A_t\).
The second uses \(A_r\) on the two outputs at \(r\).
Since \(\rho\) interchanges \(\gamma_s(B_s)\) and \(\gamma_t(B_s)\), while \(\gamma_r\) interchanges \(B_r\) and \(\gamma_r(B_r)\), we obtain
\[
            \rho(R)=R^{-1},\qquad
            \gamma_r(R)=q^2 R^{-1},\qquad
            (\rho\gamma_r)(R)=q^2 R .
\]
This is impossible.
The last automorphism preserves the singular law of \(R\).
The intervals \([q^{2n},q^{2n+2})\) for integers \(n\) would all have equal mass, although their masses sum to \(k\) by invertibility and dense definition.
No integrability of the logarithm is used.

## Consequences for the construction

In the five-vertex construction take occurrences of \(0\to1,0\to2,1\to2\) for \(s,t,r\), respectively.
All labels of \(T\) depend only on the current vertex and \(\lambda\kappa^{-1}\) is an involution.
Thus (3) holds and the finite list representing every vertex contradicts (1).
The argument uses no rank integrality for \(H\) and allows arbitrary matrix sizes, coefficients and vertex labels.

There is also a direct exclusion with infinitely many different tuples \(z_i\) if every interval of some fixed length contains an occurrence of \(z_s\).
Start with \(I=\mathbb Z\) and \(f(j)=j\).
In each step preserve entries with \(z_{f(j)}=z_s\) at the value \(s\) and advance all other entries by one.
Indeed first replace all designated entries by \(s\), shift the whole list forward by one, then apply the simultaneous comparison above backwards to the designated entries.
Each step preserves injectivity.
Within the fixed length all entries have reached \(z_s\), so replacing them all by \(s\) contradicts the singleton result.

Even without a finite list preserving the regular law or a bound on the gaps between occurrences of \(z_s\), (3) would force kernel traces strictly between zero and one on all sufficiently large finite intervals \([-n,n]\) if the original \(T\) were injective.
Positivity was proved above and convergence to zero follows from the [finite moment calculation of C2769](../claims/Yin_C_A2769_v1.md#two-different-factors).
For torsion-free \(H\), this alone would already imply a counterexample by [C1114](../claims/Yin_C_A1114_v1.md#statement).
This test supplies no such ranks and leaves both unrestricted torsion-free questions open.
Reconsider this construction only with output relations avoiding (3) or with a mechanism that actually realizes the required fractional kernel dimensions.
