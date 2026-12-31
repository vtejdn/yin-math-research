---
author: Yin
---

# DoS — Can repeated observations of a lamp recover the modulus on the original small spaces?

For the torsion-free question of [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions), consider using many translates of one rational observation in a fixed system of equations.
The [central average in C2570](../claims/Yin_C_A2570_v1.md#statement) and [C2571 (9)](../claims/Yin_C_A2571_v1.md#a-positive-expectation-of-a-unitary) give the right means.
Can the repeated observations also give the required small output on a subspace chosen before introducing the new lamps?

The following probe gives an obstruction even for matrix rational functions with feedback.
It sends any successful test on the original input spaces to one integral matrix on copies of the auxiliary group alone.
The comparison uses no freeness assumption on the actual coupling and requires no bound on the norms of the inverses.
It concerns the original input spaces and leaves open the small spectrum seen only by inputs depending on the added variables.

## The comparison

Let \(G,K\) be subgroups of a torsion-free discrete group \(L\), with \(H=G\cap K\).
In \(H\) take an infinite-order element \(u\) and put
\[
        g=u+u^{-1},\qquad f=g^r,\qquad D=|g|^r
\]
for a fixed positive odd integer \(r\).
Use left convolution, regular trace \(\mathrm t\) summed over matrix diagonals, \(\|X\|_2^2=\mathrm t(X^*X)\) and subgroup expectations \(E_J\) given by Fourier restriction to \(J\).
Write \(b_B(s)=\mathrm t\mathbf1_{(0,s]}(|B|)\).

Let \(R,V\) be bounded \(m\)-by-\(k\) matrices given by rational expressions over \(\mathbb Q K\) using actual affiliated inverses.
In uniform assertions fix the formulas, including the rational scalars, and allow arbitrary group labels and groups.
Suppose
\[
             E_H R=(E_H V)D,\qquad \ker(E_H V)=0.                 \tag{1}
\]
In particular \(V=I_k\) allows any coupled matrix with mean \(D I_k\).
For any \(A\in M_k(\mathcal N(G))\), test \(T=R+VA\).
Its mean over \(G\) is \((E_H V)(D I_k+A)\).

Use the auxiliary group
\[
                 J=*_{H,\,i=1}^{n} K_i,\qquad n=2k+1,
\]
with all copies of \(H\) identified.
It is torsion-free by [amalgam normal form](../claims/Yin_C_A0377_v3.md#normal-form-source), since a cyclically reduced word of positive syllable length outside a conjugate of a factor has nontrivial powers.
Assume integer ranks for rational group-ring matrices on \(J\).
Failure of this hypothesis would refute complex strong Atiyah on a torsion-free group, which gives individual torsion-free divergence by [C1114](../claims/Yin_C_A1114_v1.md#statement).

There is an injective positive integral Gram matrix \(B\) on \(J\) and an integer \(d\ge1\), independent of \(A\) and the ambient coupling, such that every projection \(P\in M_k(\mathcal N(G))\) and every \(s>0\) satisfy
\[
    \|TP\|_2^2\le s^2\mathrm t(P)
    \quad\Longrightarrow\quad
    \mathrm t(P)\le 2 b_B(2nd^2 s^2).                              \tag{2}
\]
The order of \(B\), its total absolute coefficient sum and \(d\) are bounded in terms of the formulas alone.
The input projection in (2) must lie over \(G\).
The norm and trace on the left are those of the actual realization.

## Why the stacked rows are injective

Put \(Q=[R\ \ V]\) and let \(C_j\) stack the first \(j\) copies of \(Q\) over \(J\), including the empty stack \(C_0\).
Write \(p_j=\pi_{\ker C_j}\).
The use of discrete increments is adapted from [C148](../claims/Yin_C_A0148_v1.md#finitely-many-copies-recover-the-expected-support).
Here the kernel, if it survives, would give a rational expression for the modulus.

Use the [linearization in C347 v3](../claims/Yin_C_A0347_v3.md#an-actual-linear-system-and-its-spectral-comparison) and the [graph comparison in C448 (4)–(5)](../claims/Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold).
Only the elementary linear equations in C347 are needed, which work over arbitrary groups and for rectangular outputs.
It follows that the ranks of the \(C_j\) are integers.
Indeed the rank of the whole system equals that of the output plus the order of its invertible auxiliary block by affiliated elimination.
The same applies to any row selection and any scalar rational expression with actual inverses.
In particular a nonzero such scalar is injective and has dense range.

If \(p_n\ne0\), the decreasing integer traces starting at \(2k\) must give \(p_j=p_{j+1}\) for some \(0\le j<n\).
All permutations of the copies fix \(H\) pointwise.
Permuting the unused copies shows that the range of \(p_j\) lies in every remaining kernel, hence \(p_n=p_j\).
The full kernel projection \(p_n\) is invariant under every permutation.
Its coefficients belong to the algebra of the first \(j\) copies since \(p_j\) is computed there.
Interchanging each used copy with an unused one shows that its Fourier support lies in \(H\).
Indeed a reduced word outside \(H\) has a determined nonempty sequence of copy indices and cannot belong to a subgroup omitting one of those indices.

The entries of \(p_n\) are rational with bounded formula size.
Select rows of \(C_n\) successively whenever they raise rank.
Each increase is exactly one, since a row adds at most one to the rank and ranks are integers.
Each skipped row vanishes on the kernel of the rows already selected, by equality of the kernel traces.
Thus the selected matrix \(M\) has full row rank and the same kernel, and
\[
                 p_n=I-M^*(MM^*)^{-1}M
\]
by polar decomposition, with \(p_n=I\) for the empty selection.

Write \(p_n=\binom{p_0'}{p_1'}\) in two blocks of \(k\) rows.
Taking \(E_H\) of \(Qp_n=0\) in the first copy and using (1) gives \(D p_0'+p_1'=0\).
For corresponding entries \(x,y\) of these blocks, \(y+fx\) vanishes after left multiplication by the positive spectral projection of \(g\), and \(y-fx\) after left multiplication by its negative spectral projection.
Both projections have trace \(1/2\) by the circle law.
Each scalar rational expression must therefore vanish, since otherwise it has dense range.
As \(f\) is injective, \(x=y=0\).
This contradicts \(p_n\ne0\).

## Carrying the mass to the auxiliary group

Let \(W=E_H(Q^*Q)\) and \(F=\binom{I_k}{A}\).
Fourier restriction gives \(E_G(Q^*Q)=W\) in \(L\), regardless of the other relations between \(K\) and \(G\).
For the range projection \(\rho\) of \(FP\) one has \(\mathrm t(\rho)=\mathrm t(P)=:\beta\) and \(FPF^*\ge\rho\), since \(F^*F\ge I_k\).
Then
\[
       \mathrm t(W\rho)\le \mathrm t(WFPF^*)=\|TP\|_2^2.
\]
Use the positive contraction \(a=E_H(\rho)\), of trace \(\beta\), in the copy group.
There \(E_H(C_n^*C_n)=nW\), since the rows were stacked.
Consequently
\[
      \mathrm t(a C_n^*C_n)=n\,\mathrm t(W\rho)\le ns^2\beta .
\]
At most \(\beta/2\) of the trace weighted by \(a\) lies strictly above \(2ns^2\) in \(C_n^*C_n\).
Since \(a\le I\) and \(C_n\) is injective, \(b_{C_n}(\sqrt{2n}\,s)\ge\beta/2\).

Linearize \(C_n\) as above, denoting the full rectangular system by \(Z\).
It is injective by the invertible auxiliary block and injectivity of \(C_n\).
The graph comparison gives \(b_Z(t)\ge b_{C_n}(t)\), by retaining the input coordinate and cutting the auxiliary solve at finite norm before taking the limit.
Take \(d\) clearing the rational denominators of \(Z\) and \(B=(dZ)^*(dZ)\).
This gives (2) with the stated complexity bounds.

## Stability of the mean requirement

Suppose additionally that integral square matrices on \(J\) have nonnegative omitted-zero logarithm.
For each fixed \(\nu>0\) the same comparison holds when (1) is relaxed to
\[
        |E_H V|\ge \nu I_k,\qquad
        \|E_H R-(E_H V)D\|_2\le\delta                              \tag{3}
\]
for sufficiently small \(\delta>0\) depending only on the formulas, \(r\) and \(\nu\).
Indeed the hypothetical nonzero \(p_n\) above now gives \(\|D p_0'+p_1'\|_2\le\delta/\nu\), by multiplying the error in (3) by the contraction \(p_0'\).
Choose a pair \(x,y\) with at least one entry nonzero.
At least one \(z=y\pm fx\) is nonzero and hence injective.
For its corresponding arc projection \(e\), \(\|ez\|_2\le\delta/\nu\).
Applying the weighted trace estimate to \(zz^*\) with \(a=e\) gives \(b_{z^*}(2\delta/\nu)\ge1/4\).
Linearizing \(z^*\) and clearing denominators as above produces an injective integral Gram matrix of uniformly bounded order and coefficient sum with at least \(1/4\) of a trace unit through \(C\delta^2/\nu^2\), for a constant \(C\) independent of the labels.
The positive part of its logarithm is uniformly bounded by its order times the positive logarithm of its norm.
The negative part therefore contradicts the assumed sign for small enough \(\delta\).
Even without that sign, a sequence of these nonzero kernels as \(\delta\rightarrow0\) would already disprove the uniform bound on torsion-free groups.

## The dynamical test and its limit

Take the group of [C2571 (1)](../claims/Yin_C_A2571_v1.md#statement) as \(G_0\).
In \(L=G_0\times(\mathbb Z\wr\mathbb Z)\) let \(t\) be the shift and \(v\) the lamp at zero.
Use \(G=G_0\times\langle t\rangle\), \(K=\langle u\rangle\times(\mathbb Z\wr\mathbb Z)\) and \(H=\langle u,t\rangle\).
Here the copy group has integer ranks by [C399 v3, conclusion 1](../claims/Yin_C_A0399_v3.md#conclusions) with trivial kernel, since \(K\) is torsion-free elementary amenable and the copies form a graph of groups.
It has the determinant sign by [C2519 v4](../claims/Yin_C_A2519_v4.md#statement).
Indeed \(H\) is abelian and the amenable vertices satisfy its test (1) with trivial coefficient group by completing the partial translations on Følner sets to permutations.
For the required sign on \(\mathbb Z\), evaluate any integral matrix on finite cyclic quotients.
The product of nonzero Gram eigenvalues is a positive integer by the characteristic polynomial, with the empty product equal to one.
Normalized spectral measures converge weakly by eventual equality of each fixed word trace and uniform boundedness.
Zero masses converge too, since the nonzero Laurent minors of highest order can all vanish together at only finitely many circle points, with the zero matrix immediate.
Truncating the logarithm from below, subtracting its value at zero times the zero mass and then removing the truncation gives the sign.

For \(r=1\) let \(R_0\) be the rational expression on the right of [C2571 (9)](../claims/Yin_C_A2571_v1.md#a-positive-expectation-of-a-unitary) with \(W\) in place of \(E W\).
The ordinary average \(R_N=N^{-1}\sum_{j=0}^{N-1}t^j R_0t^{-j}\) has \(E_H R_N=D\) and
\[
               \|R_N-D\|_2^2=N^{-1}\|R_0-D\|_2^2
\]
by conditional independence of the lamp coordinates given \(u\).
This gives a reason to try long shifts and rational feedback to reduce the cost of the average.
Convergence of scalar replacements \(R\) to \(D\) in trace square norm would imply (3) with \(V=1\) and error tending to zero, by contractivity of \(E_H\).
Taking \(A=-D\) and \(P=1\) in (2) rules out such convergence by fixed rational formulas in this model, since a trace mass of \(1/2\) cannot move down to zero under the sign and the uniform norm and order bounds for \(B\).

For \(A=A_r\) of C2571, put \(\eta=10^{-10}\).
The usable mass at error \(e^{-s}\) there is at least \(c_r s^{-1+\eta}\) for large \(s\).
For any original projection \(P_s\) satisfying the mean-square test at that accuracy, (2) gives
\[
        \mathcal P_J(B)
            \le C-\tfrac12\mathrm t(P_s)
                     \big(2s-\log(2nd^2)\big)_+
\]
with \(C\) bounding the positive part of the logarithm.
The sign on \(J\) thus gives \(\mathrm t(P_s)=O(1/s)\) uniformly.
For each fixed realization the integral of \(\mathrm t(P_s)\) over \(s>0\) is uniformly bounded for any measurable choice of traces, by integrating \(2 b_B(2nd^2 e^{-2s})\) and using the uniformly bounded negative logarithmic part of \(B\).
Without the sign on \(J\), retention of the stated mass at unbounded depths would already force unbounded loss on the auxiliary integral matrices, or individual divergence for a single fixed test.

This rules out a transfer by repeated observations on the original submodules, including ones selected using the new shift.
Unlike the full-logarithm tests in [C2572](../claims/Yin_C_A2572_v1.md#statement) and [C2580](../claims/Yin_C_A2580_v1.md#statement), it allows nonfree couplings.
Unlike [C2573](../claims/Yin_C_A2573_v1.md#statement) and [C2574](../claims/Yin_C_A2574_v1.md#statement), it uses the auxiliary group and its intersection with the data group as hypotheses.
It does not control arbitrary projections in \(M_k(\mathcal N(L))\) or the norm gained by lifting inputs through very large auxiliary solutions.

## A test for a lift using the new lamps

The next question is whether a uniformly bounded rational lift \(x\mapsto F_0x\) over \(K\), bounded below uniformly and with \(A_rF_0\ne F_0A_r\), can give the required output.
Write \(A_r=\sum_a A_a a\).
Moving \(a\) to the right in \(V A_r F_0\) introduces \(aF_0a^{-1}\).
Thus \(TF_0=Q'F'\), with \(F'\) the column of the identity and the distinct nonidentity \(aI_k\), and \(Q'\) over \(K'=\langle K,aKa^{-1}:a\in\operatorname{supp} A_r\rangle\).
The first block includes \(RF_0\), and the blocks for \(a\) include \(V A_a(aF_0a^{-1})\).
Stack \(n'\) copies of this row over \(H'=G\cap K'\), taking \(n'\) one larger than the scalar input width of \(Q'\).
Test integer ranks and the determinant sign on this new copy group separately.

Under integer ranks, the kernel projection \(p\) of this stack lies over \(H'\) by the same permutation argument.
Let \(B'\) be the integral Gram matrix of its full linearization with denominator \(d'\), now allowing a kernel, and \(\rho_s\) the range projection of \(F'P_s\).
If \(\|TF_0P_s\|_2^2\le e^{-2s}\mathrm t(P_s)\), the weighted trace estimate at threshold \(e^{-s}\) on the Gram of the stack gives
\[
    \mathrm t(\rho_s(I-p))
       \le b_{B'}((d')^2 e^{-s})+n'e^{-s}\mathrm t(P_s).
\]
Indeed the zero mass has weight \(\mathrm t(E_{H'}(\rho_s)p)=\mathrm t(\rho_s p)\), and the graph comparison on positive singular values subtracts equal kernel dimensions.
With the sign and \(\mathrm t(P_s)\ge c s^{-1+\eta}\), this requires \(\mathrm t(\rho_s(I-p))/\mathrm t(P_s)\rightarrow0\).
Thus projection onto the kernel must preserve almost all the squared trace norm of \(\rho_s\), which need not give a nonzero intersection of the two spaces.
Whether such alignment occurs, and whether it suffices to obtain exponentially small output on a subspace avoiding the actual kernel, remain open.
