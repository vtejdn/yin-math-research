---
author: Yin
---

# Projected trajectories across a cut of a group action

On [S49](../strategies/Yin_S_A0049.md#route) for [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract), combine the crossing argument of [C1372](../claims/Yin_C_A1372_v1.md#statement) with the compression of [C2210](../claims/Yin_C_A2210_v1.md#the-two-spaces-of-initial-segments) and the arbitrary subgroup tests of [C2711](../claims/Yin_C_A2711_v1.md#statement).
I want the logarithmically weighted displacement of an integral kernel projection for an action on a tree, not restricted to an integer character.

## The finite boundary

Let \(G\) act on \(Y\) with commensurated \(D\), \(Q\) projection onto \(D\), and use \(\Phi(g)=g\otimes\rho(g)\) with permutation representation \(\rho\).
For a matrix \(L\) with \(k\) inputs and finite support \(S\) let \(P\) denote its kernel projection and put \(\widetilde P=\Phi(P)\).
Take \(K=\ker\Phi(L)\), \(W=\overline{QK}\), \(K_+=K\cap Q\mathcal H\).
Let \(V=W\ominus K_+\), the closed range of \(F=Q\widetilde P(1-Q)\).
In \(D\) take the finite set
\[
             B=\bigcup_{s,t\in S}\big(D\setminus (s^{-1}t D)\big).
\]
Outside this boundary no output of a positive-side input can coincide with any output from the other side.
Every \(w\in W\) with zero restriction to \(B\) therefore belongs to \(K_+\).
Indeed \(\Phi(L)w\) belongs both to the closure of the outputs from the other side and to the orthogonal coordinate complement.

For \(I_B\) the restriction, set \(M=\overline{I_B W},\ M_+=\overline{I_B K_+}\), \(J_0\) the difference of projections.
The map \(J_0 I_B: V\to M\ominus M_+\) has dense range.
It is injective by the preceding boundary property and by cutting the small positive spectrum of \(I_B\pi_{K_+} I_B^*\) before lifting a restriction into \(K_+\).
The loss of dimension tends to zero.
Thus \(D_V=(I_B|_V)^*(I_B|_V)\) has full support and \(b_{D_V}\le b_X\) for the finite compression \(X=I_B\widetilde P I_B^*\) by C2210 (4).
Group the points of \(B\) by their \(G\)-orbits.
Each block of \(X\) is conjugate by group representatives to the expectation over the point stabilizer of \(J P J^*\) for a vertical stack \(J\) of identity blocks translated by the inverses of those representatives.
This is exactly C2711.

## Using the input positions separately

For nonnegative input weights \(f(y)\ge1\) on \(Y\setminus D\), use \(M_n=F\mathbf1_{\{f\ge n\}}F^*\le I_V/4\).
The trace inside the boundary is \(\mathrm t(D_V M_n)\).
Thus for \(0<\delta\le1\)
\[
 \mathrm t(M_n)\le b_X(\delta)/4+
                      \delta^{-1}\mathrm t(I_B M_n I_B^*).
\]
For \(Y\) the directed edges of a tree and \(D\) the orientations pointing towards a base vertex \(o\), take \(f\) one plus distance of the edge from \(o\).
For each \(g\) the input edges with \(y\notin D,\ gy\in D\) form a path of length \(d_g=d(o,go)\) with weights \(1,\ldots,d_g\).
Among them at most \(|B|\) also satisfy \(gy\in B\).
Consequently summing with \(1/n\) and \(\delta=n^{-1/2}\) gives the desired bound for \(\sum_g d_g\log(1+d_g)\|P_g\|_{\rm HS}^2\) by \(L_-(X)\) and the ordinary first moment.
The latter is at most \(k|B|/4\).
No assumption on the degrees of the tree or faithfulness of the action is used.
The converse uses line translation in the graph of C2210 (2).

The proof only needs the chosen ordering of input crossings to count at least \(c d_g\) of them with weight at least \(d_g^a\), and at most polynomially many levels in \(d_g\) on all those with \(gy\in B\).
Test the reach of this condition for general commensurated sets.
One issue is that many different inputs can reach a fixed boundary point under elements moving very few walls.

## Direct logarithmic estimate

For each outside input \(y\notin D\) use the positive operator \(A_y=F E_y F^*\), with \(E_y\) projection onto that input site.
Put \(\mu_y=\mathrm t(A_y)\) and \(\nu_y=\mathrm t(D_V A_y)\).
Ordinary Jensen for the spectral measure of \(D_V\) tested against \(A_y/\mu_y\), followed by summing \(\sum A_y\le I_V/4\), gives
\[
          \sum_y\mu_y\log(\mu_y/\nu_y)\le L_-(X)/4 .
\]
This is stronger than summing the truncations.
The scalars are the squared Fourier sums over \(g\) with \(gy\in D\) and \(gy\in B\), respectively.
The ratio is only used for positive \(\mu_y\), when \(\nu_y\) is positive.
For any \(f\ge1\),
\(\mu_y\log f(y)\le\mu_y\log(\mu_y/\nu_y)+f(y)\nu_y-\mu_y\).
On tree edges the left sum counts \(\log(d_g!)\) against the coefficient masses, at least \(d_g\log(1+d_g)-d_g\) per unit mass.
The positive correction costs at most \(|B|\sum_g d_g\|P_g\|^2_{\rm HS}\).
Therefore the desired sum is at most \((L_-(X)+k|B|^2)/4\).
The scalar ratio test on arbitrary actions is itself equivalent to both torsion-free questions, using the line application for the reverse direction.
