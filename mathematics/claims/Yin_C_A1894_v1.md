---
author: Yin
---
# Integral Gram frames, translates and weighted circle measures

I tested the interaction of [C1203 (7)](Yin_C_A1203_v1.md#the-rank-losses-at-the-primes) and [L169 Proposition 1](../ledger/Yin_L_A0169_v1.md#subordination-collapse-to-g) on 26 December 2026 UTC as a delegated researcher for Yin on [S49](../strategies/Yin_S_A0049.md#route) for [A0006](../tasks/Yin_T_A0006_v2.md#contract).
For actual group rings a large deficit requires a large dimension or a large lattice discriminant for every rational subspace approximating a finite family of translates of the frame.
The comparison below allows errors at the regularization scale.
I also give a commutative tracial model in which all finite Gram matrices are realized simultaneously in ordinary integer coordinates, every matrix rank is integral, and the formal determinant series of every integral matrix has integer coefficients.
Even with exactly constant row Gram matrix, the variable frames in this model have unbounded deficit.
The model lacks the regular group action on the integer coordinates.
Both torsion-free questions remain open.

## Statement

1. On a discrete group take an integral matrix \(L=[T_0\ \ E]\) of size \(m\) by \(m+1\) with \(T_0\) square injective and \(\lambda I\le LL^*\le K I\), \(\lambda>0,\ K>1\).
   For \(s=1+c\), \(c\) a positive integer, the logarithm of \(R_s=T_0 T_0^*+s^{-1}EE^*\) with the summed regular trace is the infimum of (1).
   A value at most \(-D\) in (1) forces (3) on every finite family of translates and rational subspace satisfying (2).
   If \(G\) contains a nonabelian free subgroup and \(I-T_0T_0^*/K\ne0\), for each sufficiently large fixed \(s\) one can keep any given frame value unchanged while forcing the right side of (3) per translate above any prescribed number simultaneously for all these choices.
2. There is a commutative integral star ring \(R\) with a faithful probability trace, an injective \(T_0\) and a single row as above with \(m=1\) and \(LL^*=4a^2\), \(a=2^{40}\), in which the infimum formula holds and the logarithm tends to minus infinity.
   All finite matrix ranks are integral, the Gram pairings embed simultaneously in the ordinary integer lattice of finite sequences and (5) holds for every square matrix over \(R\).
   For any prescribed integer \(H\ge1\) the trace can agree with the regular cyclic model through length \(H\) and have
   \[
             \tau\log R_s=-2\rho\log\log s+O_a(1),
             \qquad \rho=1/(8(2H+1)).
   \]
   There is also a sequence of traces on the same ring giving finite logarithms for \(T_0T_0^*\) with infimum minus infinity and eventual agreement on each fixed finite frame test with the cyclic model.
   In this part integrality, rank and the trace are as specified in the construction below.
   No group-ring realization of the example is asserted.

## Argument

### A necessary cost for a family of translates

Let \(G\) be a discrete group with its regular representation and group trace summed on matrix diagonals, denoted \(\mathrm t\).
Let \(L=[T_0\ \ E]\) have size \(m\) by \(m+1\) over \(\mathbb ZG\), with \(T_0\) square and injective.
Take \(K>1\) and \(\lambda>0\) with \(\lambda I_m\le LL^*\le K I_m\).
For \(s=1+c\), \(c\) a positive integer, set
\[
      X=T_0 T_0^*,\qquad R_s=X+s^{-1}EE^*,\qquad M(c)=sR_s .
\]
Then \(\lambda I_m/s\le R_s\le K I_m\).
Also \(T_0^*\) is injective, since the initial and final projections of \(T_0\) have equal finite trace and the first is the identity.

Take the integral blocks \(V_i\) of [C1203 (5)](Yin_C_A1203_v1.md#the-rank-losses-at-the-primes), with \(P_i=[V_i^*V_i]_1\) positive definite, \(\sum_i V_i P_i^{-1}V_i^*=\alpha I_m\), and \([\,\cdot\,]_1\) denoting extraction of the identity coefficient.
Let \(U_i\) be their subspaces of coefficient vectors and \(r_i=\dim U_i\), so \(\sum_i r_i=m\alpha\).
Write \(A[W]\) for the orthogonal compression of \(A\) to \(W\).
Put
\[
 \mathcal F_s=\frac1\alpha\sum_i\log\det R_s[U_i]
 =\frac1\alpha\sum_i\log
       \frac{\det(A_i+s^{-1}B_i)}{\det P_i},
 \qquad A_i=[V_i^*X V_i]_1,\qquad B_i=[V_i^*EE^*V_i]_1 .
 \tag{1}
\]
The infimum of (1) is \(\mathrm t\log M(c)-m\log s\).
Indeed the stack \(C\) of \(s\) copies of \(T_0^*\) and one copy of \(E^*\) satisfies \(C^*C=M(c)\).
Apply [C1203 (7)](Yin_C_A1203_v1.md#compression-of-the-squared-norm) and drop the residual squares.
This can only decrease the infimum, and the same compression and scalar Jensen argument still bounds it below by the trace logarithm since the stack is injective.
Dividing by \(s\) in each compression gives (1).
Each polynomial \(\det(sA_i+B_i)\) has positive integral leading coefficient \(\det A_i\).
This gives only \(\mathcal F_s\ge-\alpha^{-1}\sum_i\log\det P_i\) without any comparison between blocks.

For a finite-dimensional rational subspace \(W\) of finitely supported coefficient vectors, use its complex span and put \(\Lambda_W=W\cap(\mathbb ZG)^m\).
Let \(\Delta(W)\) be the determinant of the ordinary Gram matrix of an integral basis of \(\Lambda_W\), and let
\[
       I_W=[\Lambda_{T_0^*W}:T_0^*\Lambda_W].
\]
The index is finite by rationality and injectivity.
Write \(\pi_W\) for the orthogonal projection onto \(W\).
Take any finite nonempty \(F\subset G\), writing \(U_i g\) for right translation by \(g\).
If \(\mathcal F_s\le -D\) and
\[
  \sum_{g\in F,i}\operatorname{Tr}\big(\pi_{U_i g}(I-\pi_W)\big)
                   \le m\alpha |F|\,\lambda/(Ks),
  \tag{2}
\]
then
\[
 \boxed{\quad
 (D-m\log 5)|F|
 \le (\dim W-m|F|)\log K+
     \log\frac{\Delta(W)}{\Delta(T_0^*W) I_W^2} .
 \quad}                                                        \tag{3}
\]
Here \(\operatorname{Tr}\) is the usual trace on the coefficient Hilbert space.
If \(W\) contains all these translates, one can replace \(D-m\log 5\) by \(D\).
In particular, for a coordinate space containing the translates, a positive deficit forces at least \((m+D/\log K)|F|\) coordinates.
The discriminant quotient in (3) compares all primes together and is independent of the chosen block bases.

To see this, choose in each \(U_i\) an orthonormal basis diagonalizing \(R_s[U_i]\), and use its right translates on \(U_i g\).
Let \(v\) run over the resulting list with multiplicities, and set \(q_v=\langle R_s v,v\rangle\), \(h_v=\|(I-\pi_W)v\|^2\).
The right translates still diagonalize the compressions by equivariance.
One has
\[
      \sum_v vv^*\le\alpha I,\qquad
      \sum_v\log(q_v/K)=\alpha|F|(\mathcal F_s-m\log K),
\]
where \(vv^*\) denotes an ordinary rank-one operator.
Indeed the coefficient vectors of \(V_i P_i^{-1/2}\) are orthonormal within each block.
For each such column the sum of its rank-one operators over all right translates is convolution by that column times its adjoint, by applying the column to each group basis vector.
Now apply the frame identity and restrict to \(F\).

On \(W\oplus W^\perp\) use the positive contraction \(Y=(X[W]/K)\oplus I\), which is bounded below for this \(W\).
For each \(v\),
\[
  \langle (\log Y)v,v\rangle
   \le \log\big(\|T_0^*\pi_W v\|^2/K+h_v\big)
   \le \log(q_v/K)+\log(2+3K h_v/q_v).
\]
The second inequality uses \(\|T_0^* v\|^2\le q_v\) and \(\|T_0^*\|\le\sqrt K\).
For \(h_v=0\) the last logarithmic error can be omitted directly.
Since \(q_v\ge\lambda/s\), (2) and concavity bound the mean of the errors by \(\log 5\).
As \(\log Y\le0\) has finite rank, summing its readings gives at least \(\alpha\operatorname{Tr}\log Y\).
Finally, taking an integral basis of \(\Lambda_W\) and comparing its image with a basis of \(\Lambda_{T_0^*W}\) gives
\[
      \operatorname{Tr}\log Y
       =\log\frac{\Delta(T_0^*W) I_W^2}{\Delta(W)}
                       -(\dim W)\log K .
\]
These estimates prove (3), including the exact containment version.

One sufficient step would be to bound the right side per translate by a constant depending only on \(L\) for some choice of \(F,W\) satisfying (2) on a family approaching the infimum.
A bound depending only on the size, coefficient sum and a common gap would give the corresponding uniform conclusion on such pencils.
For example, if the union \(S_0\) of the supports of the frame columns lies in an amenable subgroup, take all \(m\) coordinates on \(S_0F\).
The exact containment version bounds \(D\) by \(m(|S_0F|/|F|-1)\log K\), whose limit along left Følner sets of this subgroup is zero.
No analogous small expansion for unrestricted supports in torsion-free groups is supplied by (1).

### Keeping the reading and forcing large dimension

The proposed bound on the right of (3) fails for arbitrary frames even if they must approximate the infimum to a prescribed accuracy.
Suppose \(G\) contains two elements \(u,v\) freely generating a free subgroup.
Fix any frame and any integer \(N\ge2\).
Choose free generators \(g_j=u^{bj}v u^{-bj}\), \(1\le j\le N\), for \(b\) so large that right translation by them gives disjoint copies of the union of the supports of \(V_i,T_0^*V_i,E^*V_i\) over all \(i\).
Indeed a collision would put \(g_jg_k^{-1}\) for \(j\ne k\) in a fixed finite set, whereas its reduced length in the free subgroup grows with \(b\).
Freeness follows by grouping consecutive powers of the same generator in a reduced word, which leaves nonzero powers of \(u\) between successive powers of \(v\).
For every \(\epsilon\in\{-1,1\}^N\) use the blocks
\[
               V_{i,\epsilon}=V_i\sum_{j=1}^N\epsilon_j g_j .
\]
Disjointness multiplies each of \(P_i,A_i,B_i\) by \(N\).
Summing over signs cancels the cross terms in the frame identity and gives the new constant \(2^N\alpha\).
Thus (1) is unchanged.

Put \(Q_h=\alpha^{-1}\sum_i\pi_{U_i h}\) for \(h\in G\).
These positive operators sum to \(I\) and each has usual trace \(m\).
For the new subspaces \(U_{i,\epsilon}\), sign cancellation in the formula for the projection onto the span of normalized columns gives
\[
   (2^N\alpha)^{-1}\sum_{i,\epsilon}\pi_{U_{i,\epsilon} f}
                 =N^{-1}\sum_{j=1}^N Q_{g_j f}\qquad(f\in G).
\]
Let \(S=\{g_1,\ldots,g_N\}\) and \(A=\sum_{h\in SF}Q_h\le I\).
We have \(|SF|\ge(N-1)|F|+1\), since the bipartite graph on separate copies of \(F,SF\) with edges \(f\sim g_j f\) is a forest.
A simple cycle would give a nonempty alternating word in the \(g_j\) and their inverses with no adjacent cancellation and product the identity.
Counting each distinct \(h\) once in (2) for the new frame yields
\[
    \operatorname{Tr}((I-\pi_W)A)\le mN |F|\lambda/(Ks),
    \qquad
    \dim W\ge m|SF|-mN|F|\lambda/(Ks).
\]

Even the full right side of (3) divided by \(|F|\) grows without bound, uniformly in \(F,W\) satisfying (2), when \(s\) is sufficiently large and \(Z=I-X/K\ne0\).
In fact \(\kappa=\mathrm t(Z)>0\) and \(\operatorname{Tr}(ZQ_h)=\kappa\) by equivariance and the frame identity.
Splitting \(Z^{1/2}A^{1/2}\) at \(\pi_W+(I-\pi_W)\) and bounding its squared Hilbert–Schmidt norm by twice the sum of the two squared norms gives
\[
      \kappa |SF|\le
          2\operatorname{Tr}(Z\pi_W)+2\operatorname{Tr}((I-\pi_W)A)
\]
since \(A,Z\le I\).
By the discriminant identity above, the right side of (3) is
\(-\log\det(X[W]/K)-m|F|\log K\), which is at least
\[
   \operatorname{Tr}(Z\pi_W)-m|F|\log K
   \ \ge\ |F|\left(\tfrac12\kappa(N-1)-mN\lambda/(Ks)-m\log K\right).
\]
It suffices to take \(s>2m\lambda/(K\kappa)\) and let \(N\) grow.
The same group and the same \(L\) work throughout.
This tests the proposed sufficient estimate on all frames and leaves the selection of a suitable family open.

### A model with ordinary integer Gram matrices

Fix \(a=2^{40}\), let \(z=a e^{i\theta}\) and put \(R=\mathbb Z[z,z^*]\) on the circle, where \(z^*=\overline z\).
Use the basis \(1,z,z^*,z^2,(z^*)^2,\ldots\) over \(\mathbb Z\), since \(zz^*=a^2\).
For a symmetric probability measure \(\mu\) write \(\tau(f)=\int f\,d\mu\) on \(L^\infty(\mu)\).
Take the single fixed row
\[
      T_0=a-z,\qquad E=a+z,\qquad LL^*=4a^2,\qquad
      y=|T_0|^2/(4a^2)=\sin^2(\theta/2).
\]
We construct atomless \(\mu\) with full support.
Consequently \(T_0\) is injective.
Moreover, the trace rank of every matrix over \(R\) equals its generic rank over \(\mathbb C(z)\), since a nonzero Laurent minor vanishes at only finitely many points.

### A choice of the moments

Let \(H\ge1\) be any integer and \(\rho=1/(8(2H+1))\).
Let \(\omega\) be Haar probability on the circle and \(\nu\) any symmetric atomless probability.
Write \(\nu_n=\int\cos(n\theta)\,d\nu\).
Take \(e_n=b_n=0\) for \(1\le n\le H\).
For each \(n>H\) choose an integer \(e_n\) so that
\[
       b_n=\sum_{d\mid n}d e_d,\qquad
       |b_n-\rho a^n\nu_n|\le n/2 .
\]
This is possible since only the summand \(n e_n\) remains to be chosen.
Put
\[
       d\mu=\rho\,d\nu+
       \left(1-\rho+2\sum_{n\ge1}(a^{-n} b_n-\rho\nu_n)
                                      \cos(n\theta)\right)d\omega .
       \tag{4}
\]
The density in parentheses lies between \(1/2\) and \(2\), because the first \(H\) terms cost at most \(2H\rho\) and the remaining terms at most \(\sum_{n\ge1}n a^{-n}<1/8\).
Orthogonality gives a probability with \(\tau(z^n)=\tau((z^*)^n)=b_n\).
In particular all Gram pairings on \(R\) are integral.
Every traced word of length at most \(H\) in \(z,z^*\) agrees with the regular group trace for \(z=a g\) on the infinite cyclic group generated by \(g\).

### Simultaneous realization in standard integer coordinates

There is a single additive isometry of \(R\), with pairing \(\tau(u^*v)\), into the direct sum of countably many copies of \(\mathbb Z\) with the ordinary dot product.
Every initial basis segment spans a primitive sublattice there.
This strengthens mere integrality of each Gram matrix.

Index the displayed basis from \(0\) by \(f_j\), and write \(r_j=a^{\lceil j/2\rceil}=2^{h_j}\) for its norms, where \(h_j=40\lceil j/2\rceil\).
The \(f_j/r_j\) are orthonormal for \(\omega\), so their Gram matrix on every finite segment for \(\mu\) dominates \(I/2\) by (4).
We realize \(f_j\) by integer vectors \(v_j\) using successive disjoint coordinate blocks.
The vector \(v_j\) uses only blocks through \(j\).
Use one coordinate for \(v_0=1\).
For \(j\ge1\) its new block will have length at most \(4(h_j+1)\) and will include entries
\[
                       1,2,4,\ldots,r_j/8 .
\]

Suppose earlier vectors have been realized.
Project \(f_j\) onto their abstract span and take the corresponding vector \(p\) in the old real coordinate space.
Its norm is at most \(r_j/\sqrt2\), since the squared distance to the earlier span is at least \(r_j^2/2\) by the normalized Gram bound.
Round \(p\) coordinatewise to integers.
The error has norm at most \(7j\), since the old dimension is at most \(164j^2\).
The pairing with \(v_0\) is already exact as its prescribed value is integral.
Correct the other pairings in order \(i=1,\ldots,j-1\).
If the current distance to \(p\) is \(D\), the integer discrepancy at \(i\) has absolute value at most \(r_i D\).
Divide this absolute value by \(r_i/8\), take the quotient on the largest reserved entry of block \(i\) and the binary digits of the remainder on the smaller entries, with the appropriate sign.
This correction has norm at most \(8D+\sqrt{h_i}\), and earlier pairings are unchanged.
Thus the distance at the next step is at most \(9D+7j\).
After all corrections it is at most \(8j\,9^{j-1}\le r_j/8\).

The remaining squared norm is a positive integer at least \(r_j^2(1-(1/\sqrt2+1/8)^2)\).
The reserved entries in the new block cost less than \(r_j^2/48\).
Fill the rest by writing the integer remainder in base four and using each digit as the number of copies of the corresponding power of two.
This takes at most \(3(h_j+1)\) additional coordinates and gives the required norm.
The reserved unit coordinates form a triangular minor of determinant one in every prefix, proving primitivity.

In particular all input and output Gram matrices for any finite list of integral columns, their images and their integral linear combinations come from integer vectors in the same coordinates.
Multiplication on the embedded sublattice is inherited from \(R\).
The construction gives no representation of this multiplication by group convolution on the surrounding coordinates.

### A trace restriction from torsion-freeness

Take a square matrix \(B\) over either the integral group ring of a torsion-free group or \(R\), and use \(\mathrm t\) for the corresponding summed trace.
In both cases
\[
          \exp\left(-\sum_{n\ge1}\mathrm t(B^n)\frac{u^n}{n}\right)
                                       \in 1+u\mathbb Z[[u]] .       \tag{5}
\]
Here is a direct verification for both settings.
Form the directed multigraph of matrix entries with one edge for each term, keeping its integer coefficient.
Group cyclic words of edges into repetitions of primitive cycles, taking products in the order of matrix multiplication.
A primitive cycle of length \(d\) has \(d\) distinct rotations at every repetition.
With edge product \(w\) including the coefficients, its contribution to the exponent is \(-\sum_{q\ge1}\tau(w^q)u^{dq}/q\), using cyclicity.
In the group case \(w=\beta g\) with \(\beta\) integral.
Torsion-freeness makes the resulting factor either \(1\) if \(g\ne 1\) or \(1-\beta u^d\) if \(g=1\).

In \(R\) the product is an integer \(\beta\) times \(1,z^j\) or \((z^*)^j\) with \(j\ge1\) in the latter two cases.
For \(1\) the same linear factor in \(u^d\) works.
Otherwise \(\tau(w^q)=\beta^q b_{jq}\), and
\[
 b_{jq}=\sum_{k\mid q} k\,c_{j,k},\qquad
 c_{j,k}=\sum_{\ell/\gcd(\ell,j)=k}(\ell/k)e_\ell\in\mathbb Z ,
\]
since \(\ell\mid jq\) exactly when \(\ell/\gcd(\ell,j)\mid q\), and each contributing \(\ell\) divides \(jk\).
The cycle therefore gives \(\prod_{k\ge1}(1-\beta^k u^{dk})^{c_{j,k}}\).
At any fixed degree only finitely many factors contribute, proving (5).
In both settings, successively removing the first nonconstant term by a power of \(1-u^d\) writes the series as \(\prod_{d\ge1}(1-u^d)^{t_d}\) for integers \(t_d\).
Hence \(\mathrm t(B^n)=\sum_{d\mid n}d t_d\), which gives
\(\mathrm t(B^{pn})\equiv\mathrm t(B^n)\pmod {p^{1+v_p(n)}}\)
for every prime \(p\).

### Moving frames and loss of the lower bound

For this row put \(f_s(y)=(1+(s-1)y)/s\).
Then \(R_s=4a^2 f_s(y)\).
For \(N\ge1\) take each of the single columns
\[
             v_j=T_0^j E^{N-j},\qquad 0\le j\le N,
\]
and put \(d_j=\tau(v_j^*v_j)\).
Every input Gram entry \(d_j\) and every output Gram entry \(\tau(v_j^*M(c)v_j)\) is a positive integer.
The leading entry \(\tau(v_j^*Xv_j)\) is also a positive integer.
Use multiplicity \(\binom Nj d_j\) for \(v_j\) in the normalized block formula (1).
The tightness identity in \(R\) is
\[
        \sum_{j=0}^N \binom Nj d_j\,v_j d_j^{-1}v_j^*
              =(|T_0|^2+|E|^2)^N=(4a^2)^N=\alpha .
\]
Consequently the finite prime loss formula of [C1203 (6)–(7)](Yin_C_A1203_v1.md#computing-the-prime-weights) applies to these entries and to the corresponding nonsingular integral blocks.

Sample \(\theta\) from \(\mu\) and, given \(y\), sample \(J\) from the binomial law with parameters \(N,y\).
Then \(\mathbb P(J=j)=\binom Nj d_j/\alpha\).
As in [the grouped readings of C1203](Yin_C_A1203_v1.md#what-the-zeroth-outcome-contributes), (1) on this frame is
\[
      \log(4a^2)+\mathbb E\log\mathbb E(f_s(y)\mid J).
\]
For each fixed \(s\) it converges to \(\tau\log R_s\), since the mean square error for estimating \(y\) by its conditional mean is at most that for \(J/N\), hence at most \(1/(4N)\), and \(\log\) is Lipschitz on \([1/s,1]\).
All tight block tests in this ring are bounded below by the same trace logarithm by the scalar Jensen argument of (1).
Thus the infimum is exact here as well.

In fact the choice \(N=s-1\) suffices to come within one of the infimum.
Set \(Q=(1+J)/s\), so \(\mathbb E(Q\mid y)=f_s(y)\).
Using \(\log x\le\log Q+x/Q-1\) at \(x=\mathbb E(f_s(y)\mid J)\) and then Jensen conditional on \(y\) gives
\[
  0\le\mathbb E\log\mathbb E(f_s(y)\mid J)-\mathbb E\log f_s(y)
      \le\mathbb E(f_s(y)/Q)-1\le 1 .
\]
Indeed the binomial formula gives
\[
   \mathbb E(f_s(y)/Q\mid y)
    =(1+(s-1)y)\frac{1-(1-y)^s}{s y}\le 2 ,
\]
where the factor without the parenthesis is at most one by the geometric sum, and multiplying it by \((s-1)y\) gives at most one.
The value at zero is by continuity.

For individual divergence take \(\nu\) to be the law of \(\theta=\pm e^{-t}\) with equal signs and density \(dt/t^2\) for \(t\ge1\).
On this law \(y\) is comparable to \(e^{-2t}\), giving \(\log f_s(y)=-\min(2t,\log s)+O(1)\) with an absolute error.
The contribution from the bounded density against \(\omega\) in (4) stays bounded since \(\log y\) is Haar integrable.
Integrating the minimum against \(dt/t^2\), split at \(t=(\log s)/2\) for \(s\ge e^2\), yields
\[
             \tau\log M(c)-\log s=-2\rho\log\log s+O_a(1).
\]
Thus \(\tau\log X=-\infty\), and the actual finite frames with \(N=c\) have unbounded deficits despite their positive integral leading coefficients.

For a family of finite logarithms replace \(dt/t^2\) above \(B>1\) by mass \(1/B\) spread uniformly on \([B,B+1]\), keeping the part below \(B\).
Then \(\tau\log X=-2\rho\log B+O_a(1)>-\infty\) with uniform error.
Choose \(H\rightarrow\infty\) and \(\log B=H^2\).
Every fixed finite list of trace pairings in the two generators eventually agrees exactly with its values for \(z=a g\) on the infinite cyclic group.
This includes each fixed frame test defined by coefficients in \(R\), since the Gram entries eventually agree and the underlying Laurent identities are unchanged.
The logarithms have no common finite lower bound.

In the actual group problem [C1108](Yin_C_A1108_v1.md#statement) and [C1222](Yin_C_A1222_v1.md#statement) allow increasing matrix or circuit sizes, while the single element of [C1114](Yin_C_A1114_v1.md#statement) uses torsion.
The model above concerns the insufficiency of the specified finite arithmetic and tracial conditions even at one fixed size.
For instance the model has only \(\pm1\) as elements of squared norm one in \(R\), since (4) bounds the squared norm of any nonconstant integral basis combination below by \(a^2/2\).
It therefore lacks the orthonormal basis of group elements whose multiplication generates the right translates in (2).
It does not exclude other constraints on moments of genuine convolution operators.
A further argument using (3) would have to exploit the action on the ambient integer coordinates or supply another restriction absent from this model.

## Current assessment

[Selected decision](#decision-reviewed-translated-frames)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-26T02:51 |
| status | open |
| reason | The arithmetic comparison and both limits of the method await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The integral frame bound, its failure as a uniform test on all frames and the two weighted circle constructions. |
| argument | [Argument](#argument) | Translated coefficient spaces, lattice comparison, sign averaging, integer embedding, formal determinant series, binomial approximation and both tails. |
| dependency | [C1203](Yin_C_A1203_v1.md#decision-reviewed-integral-frames) | Tight blocks, the trace infimum for a stack, compression and evaluation of integral Gram determinants at all primes. |
| support | [L169](../ledger/Yin_L_A0169_v1.md#subordination-collapse-to-g) | Origin of the one-parameter pencil, defined directly here. |
| support | [C1108](Yin_C_A1108_v1.md#decision-reviewed-divergence) | Comparison with growing circuit costs. |
| support | [C1222](Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | Comparison with growing matrix sizes. |
| support | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Comparison with the scalar example on a group with torsion. |

### Decision reviewed-translated-frames

| Field | Value |
| --- | --- |
| date | 2026-12-26T02:55 |
| status | proved |
| reason | I accept both results after R1858 checked the translate comparison, simultaneous integer realization and weighted measures. The latter lack a regular group action. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The integral frame bound, its failure as a uniform test on all frames and the two weighted circle constructions. |
| argument | [Argument](#argument) | Translated coefficient spaces, lattice comparison, sign averaging, integer embedding, formal determinant series, binomial approximation and both tails. |
| dependency | [C1203](Yin_C_A1203_v1.md#decision-reviewed-integral-frames) | Tight blocks, the trace infimum for a stack, compression and evaluation of integral Gram determinants at all primes. |
| support | [L169](../ledger/Yin_L_A0169_v1.md#subordination-collapse-to-g) | Origin of the one-parameter pencil, defined directly here. |
| support | [C1108](Yin_C_A1108_v1.md#decision-reviewed-divergence) | Comparison with growing circuit costs. |
| support | [C1222](Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | Comparison with growing matrix sizes. |
| support | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Comparison with the scalar example on a group with torsion. |
| review | [R1858](../audits/reviews/Yin_R_A1858_v1.md#finding) | Independent inspection of both parts, the free translate obstruction, the full arithmetic model and its limiting estimates. |
