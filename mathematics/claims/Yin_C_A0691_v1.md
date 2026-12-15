---
author: Yin
---

# A variational formula for the determinant of a free sum and for compression by a free unitary

On 15 December 2026 UTC the main researcher for Yin proposed testing a height on a projection by compressing a free group letter and evaluated the one-dimensional case.
The delegated researcher derived the matrix formula below, including the regularization, and checked its use with a change of scalar coordinates.
The calculation concerns [A0007](../tasks/Yin_T_A0007_v4.md#contract) and [S22](../strategies/Yin_S_A0022.md#heights-on-the-normal-subgroup).
It uses [the subordination formula of C515](Yin_C_A0515_v1.md#the-logarithm-of-a-free-sum).
For a sum the formula is an infimum over one common matrix in the algebra of amalgamation.
Each of the two functions in this infimum can be evaluated using just the corresponding summand and one free copy.
We will use the infimum even when the kernel is nonzero, after adding a scalar to just one summand.

For comparison, [Arizmendi and Johnston, Theorem 1.1](../literature/pdf/AJ23--arxiv-v4.pdf#page=3) give a scalar formula for free addition at an exterior real argument by optimizing over couplings of measures.
See also the [semicircular specialization of Belius, Concetti and Genovese](../audits/literature/BCG25/Yin_U001.md#checked-statement-and-conventions).
The optimization in (5) uses freeness over a finite-dimensional algebra and a different objective.
These comparisons are not used in the proof.

## Statement

Let \(\mathcal M\) be a finite von Neumann algebra with a faithful normal finite trace \(\operatorname{tr}\) and unital finite-dimensional von Neumann subalgebra \(\mathcal B\).
Let \(E:\mathcal M\to\mathcal B\) be the trace-preserving expectation.
Use \(\ell=\operatorname{tr}\log\) on positive invertible elements, and
\(\ell_P(G)=\operatorname{tr}_P\log(PGP|_P)\) on a projection \(P\), always with the original trace restricted to the corner.
Write \(n=\operatorname{tr}(I)\) and use \(\mathcal P\) for the logarithmic determinant with zero omitted.
A zero corner contributes zero.
Here \(G>0\) means positive and invertible, and \(d(P)=\operatorname{tr}P\).
For \(Z\ge0\), \(\lim_{s\downarrow0}\ell(Z+sI)\) includes the mass at zero and is therefore \(-\infty\) whenever the kernel is nonzero.

### Projections

Suppose \(P,P'\) are projections free over \(\mathcal B\), with the same \(\mathcal B\)-valued distribution.
Put \(T=I-P+P'\).
Then \(T\) is injective, of determinant class, and
\[
       \frac12\mathcal P(T)=a(P),\qquad
       a(P)=\sup_{G\in\mathcal B,\ G>0}
                       \left\{\ell_P(G)-\tfrac12\ell(I+G^2)\right\}. \tag{1}
\]
The supremum is over positive invertible \(G\).
In particular \(-n\log2/2\le a(P)\le0\).
When \(\mathcal B=M_n(\mathbb C)\) with its unnormalized trace and the distributions come from real group matrices, the supremum can be taken over real symmetric matrices.
More generally it suffices that complex conjugation on the scalar base extends to a conjugate-linear involutive \(*\)-automorphism fixing \(P\) and preserving the real trace on selfadjoint operators.

If \(P'=uPu^*\) for a unitary \(u\) under the stated assumptions, then
\[
                              \mathcal P(PuP)=a(P).                  \tag{2}
\]
Here the compression is injective on its initial corner \(P\).
For a scalar base \(\mathbb C I\), putting \(p=\operatorname{tr}(P)/n\) gives
\[
                     a(P)=\tfrac n2
                             \big(p\log p+(1-p)\log(1-p)\big)         \tag{3}
\]
with \(0\log0=0\).

### Positive summands

For \(Z\ge0\) in the ambient finite algebra set
\[
  f_Z(G)=\ell(Z+G)-\tfrac12\ell(I+G^2),\qquad
  m(Z)=\sup_{G\in\mathcal B,\ G>0} f_Z(G),
\]
and for \(A\ge0,\ B>0\) with \(B\) in the base define
\[
 \begin{split}
 \Psi_A(B)
   &=\sup_{G\in\mathcal B,\ G>0}
          \left\{\ell(A+B^{1/2}G B^{1/2})-\tfrac12\ell(I+G^2)\right\}\\
   &=\ell(B)+m(B^{-1/2} A B^{-1/2}).
 \end{split}                                                          \tag{4}
\]
The suprema are finite, since comparison with \(\|Z\|I\) gives the upper bound \(n\log(1+\|Z\|^2)/2\) by the scalar inequality for \((\|Z\|+x)/\sqrt{1+x^2}\).
Taking \(G\) a scalar tending to infinity shows \(m(Z)\ge0\).
The functions are nondecreasing in the positive summand by monotonicity of the traced logarithm.

For \(A_1,A_2\ge0\) free over the finite-dimensional base one has
\[
  \lim_{s\downarrow0}\ell(A_1+A_2+sI)
     =\inf_{B>0}\{\Psi_{A_1}(B)+\Psi_{A_2}(B)-\ell(B)\},              \tag{5}
\]
where the left side equals \(-\infty\) in the presence of a nonzero kernel.
If both summands are positive invertible the infimum is attained at a unique positive invertible \(B\).
For the version with real matrices assume the conjugation symmetry above for both summands, with \(\mathcal B=M_n(\mathbb C)\) and the given unnormalized trace.
Both the supremum for a real \(B\) and this infimum may be restricted to real matrices.

If a unitary \(u\) commutes with the base and \(Z,uZu^*\) are free over the base, we also have
\[
            2m(Z)=\ell(I+Z^{1/2}uZu^* Z^{1/2}).                     \tag{6}
\]
This holds even if \(Z\ge0\) is not of determinant class.

### A mixed compression

Suppose \(P,Q\) are projections of equal trace in one unital von Neumann subalgebra containing \(\mathcal B\).
Let \(u\) be a unitary commuting with \(\mathcal B\) such that this subalgebra and its conjugate by \(u\) are free over \(\mathcal B\).
Let \(S\) be a unitary in \(\mathcal B\).
If \(P S u Q\) is injective on \(Q\), then
\[
                  2\mathcal P(P S u Q)\le a(P)+a(Q).                \tag{7}
\]
Here \(a(P),a(Q)\) always denote the suprema in (1), even when only one projection is being specified.
We also give [compressions to scalar subspaces](#restriction-to-input-coordinates) and [consequences for a rectangular matrix](#one-new-group-letter).

## Argument

### Subordination and a positive minimum

We use the [traced derivative and multiplicativity](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) as in [C515](Yin_C_A0515_v1.md#the-logarithm-of-a-free-sum), including Schur complements and corner traces.
For positive summands \(A_1,A_2\) free over \(\mathcal B\), put \(T=A_1+A_2\).
Use the positive real subordination equations of C515.
For \(s>0\) they give positive invertible \(H_1,H_2,C\) in the base with
\[
       C=H_1+H_2-sI,\qquad
       E((A_i+H_i)^{-1})=C^{-1},\qquad
       \ell(T+sI)=\ell(A_1+H_1)+\ell(A_2+H_2)-\ell(C).               \tag{8}
\]
We will check that the equations and the logarithmic identity also apply at \(s=0\) if both summands are bounded below by \(cI\) with \(c>0\).

For \(A\ge0\) in \(\mathcal M\) and \(H>0\) in \(\mathcal B\), define
\[
           Q_A(H)=E((A+H)^{-1})^{-1}-H .
\]
Then
\[
             Q_A(H)=\min_{E(Y)=I}
                    E\big(Y^*AY+(Y-I)^*H(Y-I)\big),                 \tag{9}
\]
where \(Y\) ranges over \(\mathcal M\) and the minimum is in the positive operator order.
Indeed take \(Y_0=(A+H)^{-1}E((A+H)^{-1})^{-1}\).
It has \(E(Y_0)=I\) and \((A+H)Y_0\in\mathcal B\).
On substituting \(Y=Y_0+Z\) with \(E(Z)=0\), the cross terms vanish by bimodularity and the only increase is \(E(Z^*(A+H)Z)\).
At \(Y_0\) the expression equals \(Q_A(H)\).

Consequently \(Q_A\) is increasing and \(Q_A(\lambda H)\le\lambda Q_A(H)\) for \(\lambda\ge1\).
The two equations for the matrices in (8) are equivalent to \(H_{3-i}=sI+Q_{A_i}(H_i)\).
For \(s>0\) and two positive solutions \(H_i,K_i\), take the smallest \(\lambda\ge1\) such that \(H_i\le\lambda K_i\) for both indices.
If \(\lambda>1\), the equations give \(H_i\le\lambda K_i-(\lambda-1)sI\) for both indices, allowing a strictly smaller common factor.
Thus \(\lambda=1\).
Reversing the solutions gives equality.
The corresponding \(C\) is then fixed.

### The unique maximizer for invertible \(Z\)

Suppose \(cI\le Z\le dI\) with \(c>0\).
There is a unique maximizing \(G>0\), characterized by
\[
        E((Z+G)^{-1})=(G+G^{-1})^{-1},
                 \qquad\text{equivalently}\qquad Q_Z(G)=G^{-1}.      \tag{10}
\]
Indeed maximize on any compact interval \(\delta I\le G\le LI\) with \(0<\delta<1/d,\ L>1/c\).
The derivative in direction \(V=V^*\) is the trace pairing with
\(E((Z+G)^{-1})-G(I+G^2)^{-1}\).
On the bottom endpoint eigenspace the first term is at least \((d+\delta)^{-1}\), strictly larger than \(\delta/(1+\delta^2)\).
On the top endpoint it is at most \((c+L)^{-1}\), strictly smaller than \(L/(1+L^2)\).
Thus every maximizer is interior and satisfies (10).

For \(\lambda\ge1\) formula (9) gives
\[
                       Q_Z(\lambda K)
                 \le\lambda Q_Z(K)-(\lambda-1)cI .
\]
In fact evaluate at the minimizing \(Y\) for \(K\) and use
\(E(Y^* ZY)\ge c E(Y^*Y)\ge cI\) since \(E(Y)=I\).
For two solutions \(G,K\), take the smallest \(\lambda\ge1\) with
\(G\le\lambda K\) and \(K\le\lambda G\).
Then
\[
             G^{-1}=Q_Z(G)\le Q_Z(\lambda K)
                       \le\lambda K^{-1}-(\lambda-1)cI
\]
and the reverse comparison holds on exchanging \(G,K\).
For \(\lambda>1\) the two factors on the inverse comparisons could be strictly reduced by boundedness of the inverses.
Inverting would improve the original common factor.
Thus \(\lambda=1\), proving uniqueness.
All the compact intervals used above must therefore have the same maximum, and they exhaust the cone.
In the real case the maximizer is real by uniqueness.
The strict inequality for \(Q_Z\) here also gives uniqueness for (8) at zero when \(A_i\ge cI\) with \(c>0\).
In the comparison of the two pairs with common factor \(\lambda>1\), one has \(H_i\le\lambda K_i-(\lambda-1)cI\).
For existence take \(s\downarrow0\) in (8).
The two matrices \(H_i\) there satisfy \(sI+cI\le H_i\le sI+\max_i\|A_i\|I\) by (9), using \(E(Y^*Y)\ge I\) in the lower bound and \(Y=I\) in the upper bound.
Compactness gives a convergent subsequence and the lower bounds allow passage to the limit in both the equations and the logarithms.

### Inversion and uniform bounds

For positive invertible \(Z,G\) one has
\[
                        f_Z(G)=\ell(Z)+f_{Z^{-1}}(G^{-1}).            \tag{11}
\]
Indeed \(\ell(Z+G)=\ell(Z)+\ell(G)+\ell(Z^{-1}+G^{-1})\) by determinant multiplicativity applied to \(Z^{-1}(Z+G)G^{-1}\).
The corresponding logarithmic penalty changes by \(\ell(G)\).
By (11) the unique maximizers for \(Z,Z^{-1}\) are inverse to one another.
Raising all eigenvalues of \(G\) below \(\delta\) to \(\delta\) for \(0<\delta<1\) increases the first logarithm weakly and costs at most \(n\log(1+\delta^2)/2\) in the penalty.
Use (11) to treat the eigenvalues above \(\delta^{-1}\).
Changing \(G\) to lie in \([\delta I,\delta^{-1}I]\) by this procedure thus costs at most \(n\log(1+\delta^2)\), uniformly in \(Z\).
For \(Z\ge0\) apply this argument first to \(Z+\varepsilon I\).
The uniform clipping estimate following (11) extends to \(Z\ge0\) by first passing to this limit for a fixed \(G\) and its clipped value.
On a fixed clipped interval the defining functions converge uniformly, since the argument of the first logarithm is bounded below by \(\delta I\).
Thus the suprema converge as well, by letting \(\delta\) decrease to zero after \(\varepsilon\) does.
The uniform approximation by suprema on compact intervals also makes \(m(Z)\) continuous in norm on the positive cone.
The real supremum suffices for real \(Z\) by uniqueness at positive regularization.

For projections we distinguish the trial \(g_P(G)=\ell_P(G)-\tfrac12\ell(I+G^2)\) from \(f_Z\).
The Schur complement identity for the two corners of \(G\) gives
\[
                        g_P(G)=g_{I-P}(G^{-1}).
\]
Replacing eigenvalues below \(\delta\) by \(\delta\) cannot lower \(\ell_P(G)\) and increases the logarithmic penalty by at most \(n\log(1+\delta^2)/2\).
Use the complement identity to treat eigenvalues above \(\delta^{-1}\).
For \(0<\delta<1\) this gives
\[
       0\le a(P)-\max_{\delta I\le G\le\delta^{-1}I}g_P(G)
                                    \le n\log(1+\delta^2).            \tag{12}
\]
Finiteness also follows directly, since \(G\le\max(I,G)\) by spectral calculus, and for this latter matrix the logarithm on the compression is at most its full trace logarithm by a Schur complement at least the identity on the other block.
The scalar inequality \(\log\max(1,x)\le\tfrac12\log(1+x^2)\) gives \(a(P)\le0\).

A mixture of two projections means their direct sum with a convex combination of the two traces, using the same base with the same restricted trace embedded diagonally.
At a fixed \(G\) the function \(g\) is affine under this operation.
On the restricted interval in (12), \(|\ell_P(G)|\le n|\log\delta|\).
If the second summand has weight \(\varepsilon\), the difference from \(a(P)\) is therefore at most
\[
                  2n\varepsilon|\log\delta|+2n\log(1+\delta^2).
                                                                         \tag{13}
\]
In particular it tends to zero uniformly in both projections, by first fixing a small \(\delta\) and then taking \(\varepsilon\) small.

### The metric of a free sum

For a proof take first \(A_i\ge cI\) with \(c>0\).
The expression being minimized dominates \(\ell(B+c^2 B^{-1})\).
Indeed \(\Psi_{A_i}(B)\ge\Psi_{cI}(B)=\tfrac12\ell(B^2+c^2 I)\), with maximizer \(G_i=B/c\) in (4) by (10).
The lower bound diverges if any eigenvalue of \(B\) tends to zero or infinity, since each nonzero minimal projection of the finite-dimensional base has trace bounded below by a common positive number.
The functions being optimized are continuous and the maximizing \(G_i\)'s depend continuously on \(B>0\).
This follows from uniqueness and the compact intervals used in the proof of (10), which work locally uniformly in \(B\).
Consequently there is an interior minimum.

For the derivative, put \(H=B^{1/2}G B^{1/2}\).
The trial function for \(\Psi_A\) is
\[
        \ell(A+H)-\tfrac12\ell(I+(B^{-1/2}H B^{-1/2})^2).            \tag{14}
\]
For \(L=L^*\) in the base vary \(B\) to \(B(t)=B^{1/2} e^{tL} B^{1/2}\) with \(H\) fixed.
The normalized argument of the penalty is unitarily conjugate to \(e^{-tL/2}G e^{-tL/2}\), by the polar decomposition of \(B(t)^{-1/2} B^{1/2}\).
The derivative of the trial at zero is thus the trace pairing with
\[
                          M(G)=G^2(I+G^2)^{-1}.                     \tag{15}
\]
This is also the derivative of \(\Psi_A\) at its maximizing argument.
Indeed the increment of the maximum lies between the increments at the old and new optimizers with each trial \(H\) held fixed.
The derivatives are continuous in those trials and the optimizers converge.

At an interior minimum we obtain \(M(G_1)+M(G_2)=I\) by using all \(L\).
The inverse function on positive strict contractions is \(M\mapsto (M(I-M)^{-1})^{1/2}\).
Thus \(G_2=G_1^{-1}\).
Putting \(H_i=B^{1/2}G_i B^{1/2}\) and \(C=H_1+H_2\) now gives the equations in (8) at zero by (10).
The positive equations at zero have a unique solution with the logarithmic identity, as proved above.
The relation \(B H_1^{-1} B=H_2\) determines \(B\) uniquely by a positive square root.
Since \(C=B^{1/2}(G_1+G_1^{-1})B^{1/2}\), we have
\[
             \ell(C)=\ell(B)+\tfrac12\sum_i\ell(I+G_i^2)
\]
by multiplicativity and the scalar identity on the spectrum of \(G_1\).
Thus the value at the minimum equals \(\ell(A_1+A_2)\) by (8).
Conversely, any \(B>0\) and inverse pair of positive optimizers solve these equations and give this value.

For general positive summands replace both \(A_i\) by \(A_i+sI/2\).
At each fixed \(B\) the functions decrease to the indicated values by the uniform clipping argument following (11).
The two infima over \(s>0\) and \(B>0\) commute, including when their common value is \(-\infty\).
This proves (5).
The real version follows by uniqueness at positive regularization and passage to the same limit.

### One conjugate copy

First take \(Z>0\) and \(A_1=Z,\ A_2=uZ^{-1}u^*\).
By (10) and (11), if \(G\) maximizes \(f_Z\), then \(G^{-1}\) maximizes \(f_{uZ^{-1}u^*}\).
Here we use the commutation of \(u\) with the base.
Thus \(H_1=G,\ H_2=G^{-1},\ C=G+G^{-1}\) solve (8) at zero.
Taking \(B=I\) therefore gives the infimum and
\[
 \begin{split}
 \ell(Z+uZ^{-1}u^*)&=m(Z)+m(Z^{-1})=2m(Z)-\ell(Z),\\
 \ell(Z+uZ^{-1}u^*)+\ell(Z)
     &=\ell(I+Z^{1/2}uZu^* Z^{1/2}).
 \end{split}
\]
For the last identity factor off \(uZ^{-1}u^*\) by congruence and use the equal nonzero spectral distributions of the Gram operators of \(Z^{1/2}uZ^{1/2}u^*\).
This proves (6) for invertible \(Z\).
The result for \(Z\ge0\) follows by replacing \(Z\) by \(Z+\varepsilon I\) and using continuity on both sides.

### The projection formula

For \(A_1=I-P,\ A_2=P'\) as in (1), put \(t=s/2>0,\ \gamma=\sqrt{t(1+t)}\) and \(A_i'=A_i+tI\).
Then \(Z_i=A_i'/\gamma\) have the distributions of a positive invertible element and its inverse.
Specifically \(Z_2\) has the distribution of \(Z_1^{-1}\).
Let \(G_i\) be their maximizers, so \(G_2=G_1^{-1}\).
For the invertible sum of the \(A_i'\), take \(B=\gamma I\) and the two inverse maximizers just found.
The infimum is attained there by the preceding calculation.
Therefore
\[
              \ell(T+sI)=n\log\gamma+2m(Z_1)-\ell(Z_1).               \tag{16}
\]
On every fixed interval \(\delta I\le G\le\delta^{-1}I\), elimination on \(I-P\) gives
\[
          \ell(Z_1+G)=
           (n-d(P))\log\big((1+t)/\gamma\big)+\ell_P(G)+o(1).
\]
Indeed the inverse on \(I-P\) has norm \(O(\gamma)\) and the Schur complement on \(P\) tends uniformly to \(PGP|_P\), bounded below there by \(\delta\) in the limit.
The two uniform clipping bounds now give
\[
      m(Z_1)-(n-d(P))\log\big((1+t)/\gamma\big)\longrightarrow a(P),
\]
by first fixing \(\delta\), taking \(s\downarrow0\), and then taking \(\delta\downarrow0\).
Using \(\ell(Z_1)=(n-d(P))\log((1+t)/\gamma)+d(P)\log(t/\gamma)\), the remaining scalar terms in (16) sum to \(n\log(1+t)\) because \(\gamma^2=t(1+t)\).
The projection bounds used here are valid even if the maximizing endpoint is not invertible.
Indeed the trial \(G=I\) gives \(a(P)\ge -n\log2/2\), and the upper bound follows from (12) and the Schur comparison.
Consequently \(\lim_{s\downarrow0}\ell(T+sI)=2a(P)>-\infty\), which proves (1), including injectivity and determinant class.
For the assertion about real trials, the same limit argument for the supremum uses the real optimizers of \(f_{Z_1}\).
Here \(Z_1\) only involves \(P\), so this argument applies to the supremum without a second copy.
Formula (3) follows by maximizing \(p\log g-\tfrac12\log(1+g^2)\) at \(g^2=p/(1-p)\), or using the corresponding limit at the endpoints.

When \(P'=uPu^*\), put \(L=(I-P)+uP\).
Then \(LL^*=T\).
The operator \(L\) is an isomorphism on affiliated columns, since it has full rank in a finite algebra.
Relative to the orthogonal sum \(I-P,P\), it is upper triangular with diagonal \(I-P,PuP\).
The bottom block therefore has full rank on \(P\).
Its inverse occurs as the bottom diagonal block of \(L^{-1}\), so it has integrable positive logarithm there by the [corner calculation in the logarithmic ring](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms).
Indeed the inverse of \(L\) has integrable positive logarithm by (1), and taking a corner preserves membership in that ring.
Thus triangular additivity as in [C675](Yin_C_A0675_v1.md#maps-between-subspaces) gives
\(\mathcal P(PuP)=\mathcal P(L)=\tfrac12\mathcal P(T)\).

### Comparison of the two compressions

Indeed use (5) for \(I-P\) and \(S u Q u^* S^*\) with the trial \(B=tI\).
These two operators are free over the base, and the second projection has the distribution over the base of \(S Q S^*\).
For every projection \(R\), as \(t\downarrow0\),
\[
                 \Psi_{I-R}(tI)=d(R)\log t+a(R)+o(1).
\]
To see this use (4) and eliminate the large block \(t^{-1}(I-R)\) in \(t^{-1}(I-R)+G\).
On any clipped interval the other block tends uniformly after elimination to \(RGR|_R\).
The uniform estimates of (12) and (11) give the formula as in (16).
Now \(a(I-S Q S^*)=a(Q)\) by the complement identity and unitary change of variable.
The logarithms of \(t\) cancel in (5) since the traces agree.
The positive sum is the output Gram operator of addition from \(I-P\) and \(S u Q\) with the latter parametrized by \(Q\).
Its logarithm is \(2\mathcal P(P S u Q)\) by triangular elimination as in (2), using injectivity and equal dimensions.
If this last determinant is not of determinant class the upper bound is automatic, so one can apply the product rule assuming finiteness.
This proves (7).

### Restriction to input coordinates

For \(B>0\) in the base let \(P[B]\) be the projection onto \(B^{1/2}\operatorname{im}P\) and set
\[
                          a_P(B)=\ell_P(B)+a(P[B]).
\]
Then \(\ell_P(B)+\ell_{P[B]}(G)=\ell_P(B^{1/2}GB^{1/2})\) by the polar decomposition of \(B^{1/2}P\) and multiplicativity on the corner.
Thus \(a_P(B)\) is the same supremum as in (1) with \(B^{1/2}GB^{1/2}\) in the first term.
For real data as in (1) it is enough to take real trials if \(B\) is real.

For the next formulas use an \(n\)-by-\(n\) matrix base over the scalars with the unnormalized matrix trace, in matrices over a tracial von Neumann algebra of trace one.
The operators \(X,Y\) can be bounded rectangular matrices in that algebra.
Let \(A=X^*X\) for \(X\) with \(n\) inputs.
For a rational scalar subspace \(V\) take as columns of \(D\) an integer basis of \(V\cap\mathbb Z^n\), and put \(B_V=D^*BD\).
Then
\[
             \Psi_A(B)-\log\det B
            \ \ge\ \Psi_{(XD)^*(XD)}(B_V)-\log\det B_V.             \tag{17}
\]
In fact \(J=B^{1/2}D B_V^{-1/2}\) is an isometry and the compression by \(J\) of \(Z=B^{-1/2}A B^{-1/2}\) is the corresponding normalized smaller Gram matrix.
In \(m(Z)\) use a trial which on \(\operatorname{im}J\) is any positive matrix in these coordinates and on its complement is \(LI\).
As \(L\to\infty\), the logarithm on the latter block cancels the corresponding penalty up to \(o(1)\), and its inverse tends to zero in the Schur complement.
Taking the supremum of the remaining trials proves (17).
More generally for any such \(Y\) with kernel \(Q\),
\[
                 \Psi_{Y^*Y}(B)\ge2\mathcal P(Y)+a_Q(B)              \tag{18}
\]
by pivoting on the kernel and retaining the Gram logarithm on the initial support.
Indeed for \(Y^*Y+B^{1/2}GB^{1/2}\) the pivot on \(Q\) gives \(\ell_Q(B^{1/2}GB^{1/2})\).
The remaining Schur complement dominates \(Y^*Y\) on the other corner since the added positive term has positive Schur complement.
Use monotonicity of the traced logarithm there, by a positive regularization if necessary, then take the supremum.
The right side is allowed to be \(-\infty\).
The compression proof of (17) uses only positivity of the summand being compressed and full column rank of \(D\).

### One new group letter

Use the group trace and left convolution, with \(D(\Lambda)\) denoting [the integral determinant bound](../tasks/Yin_T_A0007_v4.md#upgraded-question) on the group \(\Lambda\).
To distinguish a group from a trial matrix, denote the group for the next paragraph by \(\Gamma\).
Take \(u\) to be the new letter of \(\Gamma*\mathbb Z\), acting identically on all scalar indices.
The matrix algebras over \(\Gamma\) and \(u\Gamma u^*\) are free over the scalar matrix algebra.
Indeed expanding alternating products in entries reduces to scalar freeness for these two subgroups, by their free product normal form and the group trace.
For an arbitrary bounded rectangular \(X\) over the group von Neumann algebra of \(\Gamma\), with \(n\) inputs, let \(R\) denote the projection onto the closure of \(\operatorname{im} X^*\).
For \(D>0\) in the scalar matrix base we get
\[
 \begin{split}
  \Psi_{X^*X}(D^{-1})+\log\det D
    &=\tfrac12\ell\big(I+|X D u X^*|^2\big),\\
  \operatorname{rank}(X D u X^*)&=d(R),\\
  \mathcal P(X D u X^*)&=2\mathcal P(X)+a_R(D)
                                         \quad(X\text{ of determinant class}).
 \end{split}                                                          \tag{19}
\]
The rank here is the trace dimension of the closed image.
For the first line put \(Y=X D^{1/2}\), so \(Z=Y^*Y\) in (4) and \(X D u X^*=Y u Y^*\).
Using the polar decomposition of \(Y\) in (6) gives the result, with the extra zero singular values contributing \(\log 1=0\).
The initial support of \(Y\) is \(R[D]\), so (2) gives the rank and the logarithm \(a(R[D])\) of the middle compression.
The restrictions of \(Y,Y^*\) between their supports have the same logarithm.
In fact \(Y^*=D^{1/2} X^*\), with the last map \(D^{1/2}:R\to R[D]\) contributing \(\ell_R(D)/2\).
This gives the last two lines by the dimension formula and multiplicativity on the supports.
No group determinant bound is needed for (6) or (19).

By the Schur complement and the complement symmetry in the proof of (12),
\[
                      a_R(D)=\log\det D+a_{I-R}(D^{-1}).             \tag{20}
\]
Indeed \(R[D]\) and \((I-R)[D^{-1}]\) are orthogonal complements.
Thus (18) after subtraction of \(\log\det B\) is precisely the lower estimate in (19) obtained by integrating \(\tfrac12\log(1+x^2)\ge\log x\) over positive singular values, with \(D=B^{-1}\).
Also for all \(t>0\),
\[
    \Psi_{X^*X}((tD)^{-1})+\log\det(tD)
              \ \ge\ \max\{0,\ d(R)\log t+2\mathcal P(X)+a_R(D)\}.   \tag{21}
\]
The difference from the second entry of the maximum tends to zero as \(t\to\infty\) for \(X\) of determinant class.
On the positive singular values of \(X D u X^*\) the difference is the integral of
\(\tfrac12\log(1+(tx)^{-2})\), decreasing to zero with an integrable majorant for \(t\ge1\) by the last line of (19).
In particular, for integral \(X\) and integral positive definite \(D\), the second entry is at least \(d(R)\log t\) under \(D(\Gamma*\mathbb Z)\), directly by applying the determinant bound to \(X D u X^*\).
The same holds if \(D\) dominates a positive definite integral matrix, by monotonicity of \(\Psi_{X^*X}(D^{-1})+\log\det D=m(D^{1/2}X^*X D^{1/2})\).
To see this monotonicity despite the two square roots, use the trial formulation in the next paragraph.

Indeed put \(G=D^{1/2}K D^{1/2}\) with \(K>0\) in the base to get
\[
 m(D^{1/2} X^*X D^{1/2})=
    \sup_{K>0}
       \left\{\ell(X^*X+K)-\ell(K)
          -\tfrac12\ell\big(I+(K^{1/2}D K^{1/2})^{-2}\big)\right\}. \tag{22}
\]
Here \(G\) and \(K^{1/2}D K^{1/2}\) have the same eigenvalues, with multiplicities.
For fixed \(K\) the last penalty decreases as \(D\) increases by the scalar monotonicity on ordered eigenvalues.
This proves the assertion and, after letting \(t\to\infty\) in (21), monotonicity of \(a_R(D)\) for such \(R\).
It also gives monotonicity for every group projection, by taking \(X=R\).

## Current assessment

[Selected decision](#decision-reviewed-free-sum-formula)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-15T21:38 |
| status | open |
| reason | The candidate formula uses one finite-dimensional metric for two free positive summands. Its optimizer, behavior at zero, compression formulas and use for rectangular operators require independent verification. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The projection formula, the exact infimum over the algebra of amalgamation, one conjugate copy and the upper bound for a mixed compression. |
| argument | [Argument](#argument) | Positive subordination equations, optimizer, uniform bounds, inverse trials, projection limits and comparison. |
| argument | [Input coordinates](#restriction-to-input-coordinates) | Congruence and compression in (17)–(18). |
| argument | [One free letter](#one-new-group-letter) | Rectangular formulas (19)–(22), monotonicity and the integral test. |
| dependency | [C515](Yin_C_A0515_v1.md#the-logarithm-of-a-free-sum) | Subordination and the logarithmic identity (4) there for positive regularization. |
| dependency | [Fuglede and Kadison](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Traced derivative, products and Schur complements with a finite trace. |
| dependency | [Haagerup and Schultz](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Integrability for corners of the affiliated inverse. |
| dependency | [C675](Yin_C_A0675_v1.md#maps-between-subspaces) | Multiplicativity between supports, triangular additivity and the interpretation with the zero singular values omitted. |
| support | [Arizmendi and Johnston](../audits/literature/AJ23/readme.md#yin) | Scalar coupling comparison in Theorem 1.1, arXiv v4. |
| support | [Belius, Concetti and Genovese](../audits/literature/BCG25/Yin_U001.md#checked-statement-and-conventions) | Scalar exterior comparison in the semicircular case. |

### Decision reviewed-free-sum-formula

| Field | Value |
| --- | --- |
| date | 2026-12-15T21:44 |
| status | proved |
| reason | Independent review establishes the exact infimum, its optimizer in the strictly positive case, the two distinct conventions at zero and the estimates for compressions. The scalar projection value also follows by the limiting coupling calculation in the review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The projection formula, the exact infimum over the algebra of amalgamation, one conjugate copy and the upper bound for a mixed compression. |
| argument | [Argument](#argument) | Positive subordination equations, optimizer, uniform bounds, inverse trials, projection limits and comparison. |
| argument | [Input coordinates](#restriction-to-input-coordinates) | Congruence and compression in (17)–(18). |
| argument | [One free letter](#one-new-group-letter) | Rectangular formulas (19)–(22), monotonicity and the integral test. |
| dependency | [C515](Yin_C_A0515_v1.md#the-logarithm-of-a-free-sum) | Subordination and the logarithmic identity (4) there for positive regularization. |
| dependency | [Fuglede and Kadison](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Traced derivative, products and Schur complements with a finite trace. |
| dependency | [Haagerup and Schultz](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Integrability for corners of the affiliated inverse. |
| dependency | [C675](Yin_C_A0675_v1.md#maps-between-subspaces) | Multiplicativity between supports, triangular additivity and the interpretation with the zero singular values omitted. |
| support | [Arizmendi and Johnston](../audits/literature/AJ23/readme.md#yin) | Scalar coupling comparison in Theorem 1.1, arXiv v4. |
| support | [Belius, Concetti and Genovese](../audits/literature/BCG25/Yin_U001.md#checked-statement-and-conventions) | Scalar exterior comparison in the semicircular case. |
| review | [R642](../audits/reviews/Yin_R_A0642_v1.md#finding) | All of (1)–(22), including the use of free subgroups, the rectangular and singular cases and the comparison with the scalar coupling formula. |
