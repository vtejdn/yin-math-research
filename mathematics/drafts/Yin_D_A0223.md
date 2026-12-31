---
author: Yin
---

# DoS — Can a large negative logarithm control the first return of one marker?

On 30 December 2026 UTC I tested this mechanism for Yin on the torsion-free part of [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract), following [S25](../strategies/Yin_S_A0025.md#next-discriminating-step-and-decision-conditions) and [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions).
The [single arithmetic circuit of C2272](../claims/Yin_C_A2272_v1.md#connecting-the-outputs-of-a-single-arithmetic-matrix) supplies logarithmic depth \(A\) on a trace unit at order \(n=o(A)\).
One might feed its small output or its large inverse to a rational gate and only ask the gate to read the inputs of the first return, including the sum of all the intermediate translates.
Here a bound independent of the size and inverse norms of all coefficients outside the first lamps rules out this use at low total degree in those lamps.
Even the two tests can discard different parts of their inputs.
Allowing errors in the auxiliary equations gives a second possibility in which the large loss already occurs in a matrix of those equations with the input fixed to zero.

This is a draft obstruction for a specified common gate.
It uses neither an integral rank hypothesis as in [C1362](../claims/Yin_C_A1362_v1.md#binary-tests-and-errors) nor a logarithm bound on the auxiliary group as in the locally indicable case of [C2591](../claims/Yin_C_A2591_v1.md#locally-indicable-auxiliary-groups).
It does not resolve either lower bound in the Task.

## The two inputs

Use left convolution, regular trace \(\mathrm t\) summed on matrix diagonals, affiliated operations with closure and operator norms.
Let \(h\ge2\), let \(K\) act on \(h\) sites through a surjection to the cyclic rotations, let \(V\in K\) rotate by one and let \(H\) be the kernel of this action.
Work on \(J=\mathbb Z^h\rtimes K\) with lamps \(u_j=V^j u_0 V^{-j}\), indices modulo \(h\).
This is torsion-free for torsion-free \(K\).
Write
\[
 p_j=\mathbf1_{(0,\infty)}(u_j+u_j^{-1}),\qquad
 \Pi_j=p_j\prod_{l\ne j}(1-p_l),\qquad Q=\sum_{l=1}^h V^l .
\]
Let \(E\in M_k(\mathcal N(H))\) be a projection commuting with \(V\), of summed trace \(\beta>0\).
The \(P_i=\Pi_i E\) have common trace \(a=2^{-h}\beta\) by the direct product \(\mathbb Z^h\times H\).
Write \(P_*=\sum_iP_i\) and use the same symbols for scalar operators acting diagonally.

On \(P_0\) the first marker \(p_0\) fixes the input and sends \(Q\) times the input to \(V^h\) times it.
In fact the inverse in [C1114 (4)](../claims/Yin_C_A1114_v1.md#an-injective-template) applied to \(P_0\) gives \(\sum_{j=0}^{h-1}V^jP_0\) by [C735 (4)–(5)](../claims/Yin_C_A0735_v1.md#one-position-per-period).
The next multiplication by \(V\) gives exactly \(QP_0\).
This requires the correct answer on one sum, with no separate accuracy condition on its summands.

Take any affiliated \(k\)-square gate \(F\) represented by equations \(D\) with designated input and output coordinates \(J_x,J_y\) as in [C516 (3)](../claims/Yin_C_A0516_v1.md#a-single-graph-for-both-tails).
Thus the image of the affiliated kernel under \((J_x,J_y)\) is exactly the graph of \(F\).
Auxiliary coordinates can be nonunique.
Use finite sums of scalar words in bounded coefficients from \(\mathcal N(K)\) and lamp monomials \(u^v=\prod_j u_j^{v_j}\), \(v\in\mathbb Z^h\), in the entries of \(D\).
One can split each word into single operations by copying its intermediate values.
This includes regular formulas with relative inverses by C516.
Count the exponent vectors of all scalar monomial occurrences in the equations with multiplicity and put
\[
 W=\max_{1\le i<h}\sum_{v\ {\rm occurring}}\sum_{l=0}^{h-1}|v_l-v_{l+i}|
 \le 2\sum_{v\ {\rm occurring}}\|v\|_1 .
\]
Long powers of \(V\) and arbitrary common exponents on all the lamps cost zero here.

For \(R_0=F-I_k,\ R_1=FQ-V^h\), suppose projections \(G_b\le P_0\) satisfy
\[
 \mathrm t(G_b)\ge (1-\delta_b)a,\qquad
 \delta_0+\delta_1\le 1/4,\qquad
 \|R_b G_b\|\le e^{-s}\quad (b=0,1).
\]
For \(s>0\) the following bound holds.
\[
 \boxed{\quad s\le 8+3\log(8\sqrt{2h}(h+1))+
                       256(\log 2)\, W/\beta .\quad}                \tag{1}
\]

If the second tolerance is measured relative to the norm of the gate input, replace \(s\) on the left by \(s-\tfrac12\log h\).
Indeed the ranges of \(V^lP_0\) for \(1\le l\le h\) are orthogonal, so \(\|Qv\|=\sqrt h\,\|v\|\) on \(P_0\).

## Changing the two signs while retaining the whole graph

For an affiliated matrix \(T\) use the bounded spectral function
\[
 \Phi_s(T)=\tfrac12\mathrm t\log\big((I+e^{2s}|T|^2)(I+|T|^2)^{-1}\big).
\]
It is zero on the kernel and at most \(s\) per trace unit.
I claim
\[
 |\Phi_s(R_bP_i)-\Phi_s(R_bP_0)|\le 16(\log2)\,2^{-h}W .           \tag{2}
\]
The graph equations for either \(R_b\) use one copy of \(D\) and extra equations over \(\mathcal N(K)\) only.

Use representatives \(V^c,\ 0\le c<h\), of the left cosets of \(\mathbb Z^h\times H\) and Fourier transform the lamps.
By the [coset formula of C134](../claims/Yin_C_A0134_v1.md#finite-coset-matrices) this gives \(h\) blocks over \(L^\infty(\mathbb T^h)\bar\otimes\mathcal N(H)\), with trace divided by \(h\).
Indeed each diagonal group trace is the original trace by right translation.
Coefficients from \(\mathcal N(K)\) are independent of the angles, and \(u^v\) has in block \(c\) the monomial of the rotated vector obtained by shifting the indices by \(-c\).
These formulas extend to the projections and the graph operations by normality and spectral calculus.
In particular the support of the compressed kernel projection in C516 is computed by bounded spectral limits in this representation and agrees almost everywhere with the corresponding fiber support.
This gives the fiber graph property without any requirement at exceptional angles.

In the block \(c\), \(P_i\) is the copy \(E_c\) of \(E\) there times the indicator of the sign pattern with its only positive cosine at \(i-c\).
For a given pattern at most one block is selected.
Consequently \(\Phi_s(R_bP_i)\) is \(1/h\) times the sum over \(c\) of the integrals of the fiber quantity \(\Phi_s(R_b(\omega)E_c)\) on these patterns, with the full summed trace within each fiber.
Here \(E_c\) denotes the projection extended by zero to the other blocks.
For \(i\ne0\) compare the patterns at \(i-c\) and \(-c\) by multiplying the two respective coordinates of \(\omega\) by \(z\) and \(z^{-1}\), with \(z\) an independent Haar phase.
The resulting tuple still has product Haar law.
For fixed \(\omega\) the two events in \(z\) are a set \(C\) and its negative \(-C\).
They are empty unless the other \(h-2\) cosines are negative, an event of probability \(4\cdot 2^{-h}\).
No independence between the two signs along this circle is required.

For this circle write \(D'(z)\) for the graph equations for \(T=R_b(\omega(z))E_c\), including the angle-independent input restriction by \(E_c\).
Use the split equations above so each moving occurrence occupies one scalar row before the coset expansion.
After removing the least exponent including zero in each expanded row, the sum of their polynomial degrees is at most \(W\).
Indeed the \(h\) rotations of one occurrence contribute \(\sum_l |v_l-v_{l+i}|\).
The row multipliers are unitary on the circle and preserve \(D'^*D'\).

For the new coordinate selectors \(J_x,J_y\), put \(J_0=\operatorname{col}(J_x,J_y)\), \(A_t=I+tD'^*D'\) and
\[
 L_{t,r}(d)=\tfrac12\mathrm t\log\big(A_t+
                 r(J_x^*J_x+d J_y^*J_y)\big),\qquad t,r,d>0 .
\]
Then
\[
 \Phi_s(T)=\lim_{r\rightarrow\infty}\lim_{t\rightarrow\infty}
                \big(L_{t,r}(e^{2s})-L_{t,r}(1)\big).              \tag{3}
\]
To see this put \(S_t=J_0 A_t^{-1}J_0^*\).
By [bounded determinant multiplicativity](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) and the common positive singular values of a matrix and its adjoint, the difference on the right is
\[
 \tfrac12\mathrm t\log\left(I+(e^{2s}-1)
                   [r S_t(I+r S_t)^{-1}]_{yy}\right).
\]
In detail, factoring \(A_t\) out of each determinant leaves the determinants of \(I+r S_t^{1/2}\operatorname{diag}(I,dI)S_t^{1/2}\).
Factor \(I+r S_t\) out of the numerator and move the two remaining factors into the output corner.
Now \(S_t\) converges strongly to \(J_0\pi_{\ker D'}J_0^*\).
Writing \(S\) for this limit, the limit in \(r\) in (3) replaces \(rS(I+rS)^{-1}\) by the support of \(S\).
By [C516 (3)–(4)](../claims/Yin_C_A0516_v1.md#a-single-graph-for-both-tails) that support is the graph projection, with output corner \(T(I+T^*T)^{-1}T^*\).
This proves (3), with the differences bounded between zero and \(s\) times the output dimension throughout.
All limits in the circle integrals therefore apply to the differences without requiring a finite logarithm for any pivot.

Each \(L_{t,r}(d)\) on the circle has a smooth subharmonic extension with Riesz mass at most \(W\).
Use [C468](../claims/Yin_C_A0468_v1.md#a-local-logarithmic-comparison) on the polynomial rows of \(\sqrt t D'\) stacked with the constant rows \(\sqrt r J_x,\sqrt{rd}J_y\), moving the Gram to the row side.
The [disk formula in C508](../claims/Yin_C_A0508_v1.md#averaging-the-logarithmic-kernel) bounds the difference of the integrals over \(C,-C\) by \(2W\log 2\).
Indeed \(\log|z-w|-\log^+|w|\) has Haar mean zero and is at most \(\log2\), so its integral on any subset has absolute value at most \(\log2\).
The two sets have equal measure, so the subtracted constant cancels.
Taking the difference in (3) costs at most \(4W\log2\).
Multiplication by the probability of the other signs and averaging the blocks proves (2).

## Incompatible outputs on the sum of the sectors

On the good part of \(P_0\) the spectral function for \(R_bP_0\) costs at most \(\tfrac12\log2\) per unit, allowing a discarded dimension \(\delta_b a\).
More precisely the space strictly above \(e^{-s}\) has zero intersection with \(G_b\) inside \(P_0\).
Hence \(\Phi_s(R_bP_0)\le a(s\delta_b+1/2)\).

Set \(t=1/(8\sqrt h(h+1))\), \(L=\log(\sqrt2/t)\) and assume \(s>L\), as otherwise (1) holds.
The function in \(\Phi_s\) is at least \(s-L\) above \(t\).
By (2), in each \(P_i\) we can restrict to a projection on which \(R_b\) has norm at most \(t\), losing at most
\[
           a\frac{s\delta_b+1/2+16(\log2) W/\beta}{s-L}
\]
of trace.
On the orthogonal sum \(M_b\) of the retained subspaces the norm is at most \(\sqrt h\,t\) by Cauchy–Schwarz.
Inside \(P_*\) impose membership in \(M_1\) and require the image by \(Q\) to be in \(M_0\).
As \(P_*\) reduces \(V\), the codimension is at most the sum of the two discarded dimensions by polar decomposition.
On the intersection
\[
       Q-V^h=R_1-R_0Q,\qquad
       \|(Q-V^h)|_{\mathrm{intersection}}\|\le(1+h)\sqrt h\,t=1/8 .
\]

On \(P_*\) the spectral law of \(V\) is invariant under rotation by every \(h\)-th root of unity.
Indeed \(V\) permutes the \(P_i\) cyclically, so conjugation by the diagonal phases \(\sum_j e^{2\pi\mathrm i j/h}P_j\) in that corner implements one rotation.
For a phase \(w\) the condition \(|\sum_{j=1}^{h-1}w^j|\le1/8\) implies \(|1-w^{h-1}|\le1/4\) by multiplication by \(1-w\).
The latter arc in the variable \(w^{h-1}\) has normalized length at most \(1/8\) by the sine chord bound.
Along each orbit this variable visits \(h\) equally spaced points.
Thus the fraction of the spectral measure in question is at most \(1/8+1/h\le5/8\).
The intersection above has at most that fraction of the trace by the spectral dimension comparison.
Consequently
\[
       \tfrac38(s-L)\le s(\delta_0+\delta_1)+1+32(\log2) W/\beta .
\]
This gives (1).

## Errors in the auxiliary equations and the kernel

Suppose instead that the two inputs and desired outputs are
\((X_0,Y_0)=(I_k,I_k)\) and \((X_1,Y_1)=(Q,V^h)\).
On projections \(G_b\le P_0\) as above with \(\delta_0+\delta_1\le1/8\), allow arbitrary affiliated lifts \(U_b=U_bG_b\) satisfying
\[
 \left\|\begin{pmatrix}DU_b\\J_xU_b-X_bG_b\end{pmatrix}\right\|
             \le e^{-s},\qquad
 \|J_yU_b-Y_bG_b\|\le e^{-s}.
\]
Put \(B=\operatorname{col}(D,J_x)\) and \(b_B(t)=\mathrm t\mathbf1_{(0,t]}(|B|)\).
Either (1) holds with \(s/2-\log2\) on the left or
\[
                         b_B(e^{-s/2})\ge a/16 .                    \tag{4}
\]
Indeed subtract an exact affiliated lift of \(X_bG_b\), obtaining a difference \(Z_b\) with \(\|BZ_b\|\le e^{-s}\).
The graph property gives \(J_y\pi_{\ker B}=0\), hence \(J_yZ_b=J_y B^\dagger BZ_b\) with the relative inverse.
Kill the projection of \(BZ_b\) onto \(0<|B^*|\le e^{-s/2}\) by restricting its domain.
The codimension is at most \(b_B(e^{-s/2})\).
The remaining restriction of \(J_yZ_b\) has norm at most \(e^{-s/2}\).
If (4) fails, the two extra losses total at most \(a/8\) and the errors of the exact gate are at most \(2e^{-s/2}\), proving the alternative.

For fixed integral graph equations of bounded total coefficient sum, (4) with \(sa\rightarrow\infty\) would itself violate the uniform assertion, even if \(B\) has a kernel.
After padding with zeros, its positive logarithmic part is bounded and the negative part is at least \(sa/32\).
Clearing a fixed denominator changes the depth by only a constant.
For a growing arithmetic circuit (4) need not be contradictory, and the order and cost of \(B\) must then be included.

## What this rules out at the measured scales

In [C2570 (2)](../claims/Yin_C_A2570_v1.md#why-the-combined-shifts-work) take \(V=V_0\).
After separating the \(h\) first markers the remaining group acts on them by rotations.
Use as \(E\) the projection for row zero alone marked among the second markers, the time starts and the image under \(D_*\) of the small address space on the cutoff in [C491 (7)–(8)](../claims/Yin_C_A0491_v1.md#comparison-of-the-positive-singular-values).
This is the original top input before solving for the other coordinates of the stack.
The simultaneous column rotation preserves the test of all entries of a row and hence the second marker event.
The other factors of \(E\) use only the time lamps and the data, fixed by \(V_0\).
Thus \(E\) meets the commutation and subgroup requirements even with the noncommuting shifts of C2570.
The [dimension calculation there](../claims/Yin_C_A2570_v1.md#why-the-combined-shifts-work) gives
\[
      a\ \ge\ c n/(D_{\rm addr} T m^2)
        \ \ge\ c P^{-1+9\cdot10^{-10}}(1+\log P)^{-C},
\]
where \(D_{\rm addr}\) is the padded address count, \(T\) the time period and \(m\) the number of time sites.
Here \(h=\lceil\log_2(2m)\rceil\), so \(2^h\) costs at most a polynomial in \(1+\log P\).

For errors \(e^{-s}\) with \(s\asymp P\), (1) requires \(W\gtrsim s\beta\), growing faster than every power of \(\log P\).
This applies even with the whole negative circuit and its inverses supplied at no cost in the coefficients independent of the first lamps.
For the trace unit of C2272 at \(s\asymp A\) with fixed \(h\), the same test requires \(W\gtrsim A\), exceeding its order \(n\).
These are requirements for reproducing the two gate outputs to the indicated accuracy.
A small final residual after other cancellations need not reproduce those outputs.

## Why the exponent cost matters

Even when \(h=2\) one cannot freely replace \(W\) in this estimate by the number of lamp multiplications while leaving the other coefficients unrestricted.
For \(N\ge2\), put \(d=N^2\), \(z=u_0\) and
\[
    F=\frac{|1+z|^{2d}}{|1+z|^{2d}+|1-z|^{2d}} .
\]
The denominator is bounded below by \(2^d\), so this is an actual rational gate.
On \(P_0=\Pi_0\) with \(E=1\), discard the parts where either absolute cosine is below \(1/32\).
The relative discarded mass is at most \(1/16\) by the sine chord bound and a union bound.
On the rest \(F-I\) has norm at most \((31/33)^d\), and on its translate by \(V\) the same holds for \(F\).
Since \(V^2\) preserves the event, the second error is at most \(2(31/33)^d\).

Each polynomial \((1\pm z)^d\) can be evaluated on a column with \(O(N)\) lamp multiplications by \(z,z^N\).
First compute \(z^j\) times the input for \(0\le j<N\), take the scalar linear combinations using the binomial coefficients in blocks of \(N\) consecutive exponents, then use Horner evaluation in \(z^N\).
The adjoints have the same count and inversion uses graph equations.
Here \(W=O(N^2)\) and the number of states grows.
Even the scalar combinations for one polynomial use absolute coefficient sum \(2^d\), with a largest coefficient at least \(2^d/(d+1)\).
This example pays for the precision with growing arithmetic and degree.
It supplies no fixed integral realization.

The remaining possibilities include different formulas at the two uses, large unequal exponents in a bounded list of actual group labels, or a construction working only on a smaller correlated part of the input.
For example \(V^h Q^{-1}\) gives the second answer alone, since the nonzero Laurent polynomial \(Q\) is injective by the Haar law of \(V\) for torsion-free \(K\).
The test also leaves open a method that bypasses the selected marker altogether.
