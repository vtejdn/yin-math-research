---
author: Yin
---

# A restriction on signed squares from finite intervals

A delegated researcher for Yin investigated [C2074 (1)](Yin_C_A2074_v1.md#a-fixed-negative-factor-at-every-step) on 27 December 2026 UTC for [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions).
The interval estimates below exclude an infinite string when a homomorphism to a virtually cyclic group carries the successive signs on the descending subgroups, even if the Gram matrices have arbitrary images and the symmetric parts of the signed matrices cancel in that quotient.
For several integer heights together a related test forces finite rational matrices of rank strictly above an integer by arbitrarily little.
There is also a separate obstruction to changing the constant matrix splitting at every step.
The general existence question remains open.

## Statement

Suppose there is an infinite string as in [C2074](Yin_C_A2074_v1.md#consequence-of-unbounded-length) with all its hypotheses and use the notation of [C2075 (3)–(5)](Yin_C_A2075_v1.md#the-iteration).
In particular
\[
 A_i=I-T_i,\quad C_i=I-T_i^2=A_{i+1}^*D_iA_{i+1},\quad
 aI\le D_i\le dI,\quad \|I\pm T_i\|\le L,\quad
 M=(Ld/a)^2 .
\]
We keep the size \(k\), denominator \(q\), total coefficient bound \(K\) on \(qT_i\) and the fixed Gram matrix of negative logarithm.
We use the regular trace summed on matrix diagonals.
Write \(U_i=\langle\operatorname{supp}T_i\rangle\) and let \(\chi_i\) be the given sign on \(U_i\).
Write
\[
  X_i=E_{H_i}T_i,\qquad
  F_i=\operatorname{supp}(X_i+X_i^*)\subset H_i\setminus H_{i+1}
\]
for the descending chain in C2075.
Each \(F_i\) is nonempty.
Every \(A_i\) is injective with dense range, and for some \(c>0\) and all sufficiently large \(t\), uniformly in \(i\),
\[
       \delta_i(t)=\mathrm t\mathbf1_{[0,e^{-t}]}(|A_i|)\ge c/t .      \tag{1}
\]
These are the infinite string conclusions of C2074 and C2075.

All homomorphisms below need only be defined on \(U=\langle\bigcup_i\operatorname{supp}T_i\rangle\).
In fact taking the subgroup expectation \(E_U\) of the identity defining \(C_i\) gives
\[
        A_{i+1}^*(D_i-E_U D_i)A_{i+1}=0 .
\]
The two exterior matrices are over \(U\), so the expectation retains exactly the middle coefficients in \(U\).
The dense range of \(A_{i+1}\) forces \(D_i=E_UD_i\).
The Gram bounds and logarithm persist on \(U\) by decomposition into right cosets.
We need only those bounds and the previously established conclusions on the matrices, so we may replace \(G\) below by \(U\).
The entire embedded copies of the group supplying the Gram matrices need not lie in \(U\).

**One height.**
For every homomorphism \(h:G\rightarrow\mathbb Z\),
\[
              2^{-l}\min_{x\in F_l}|h(x)|\longrightarrow 0 .           \tag{2}
\]
In particular there is no such \(h\) through which \(\chi_l|_{H_l}\) factors for all sufficiently large \(l\).
Indeed each such sign is onto, and \(h(H_{l+1})\subseteq 2h(H_l)\) would hold from then on.
The nonzero integers in \(h(F_l)\) would have absolute value at least a fixed positive multiple of \(2^l\).
This argument uses signs only on the indicated subgroups.
It imposes no condition on the action of \(h\) on the embedded groups supplying \(D_i\).
In fact no [virtually cyclic quotient](#a-virtually-cyclic-quotient) can carry these successive signs on \(H_l\).
We also obtain (2) for [real heights](#real-heights-and-varying-finite-strings), including a restriction on sequences of finite strings.

**Several heights.**
Let \(h:G\rightarrow\mathbb Z^s\) be a homomorphism.
Put \(\Lambda_l=\langle h(\operatorname{supp}T_i):i\ge l\rangle\) and \(\Lambda_\infty=\bigcap_{l\ge0}\Lambda_l\).
Suppose
\[
       h(F_l)\cap\Lambda_\infty=\varnothing
                       \quad\text{for infinitely many }l .          \tag{3}
\]
Then for every \(\varepsilon>0\) a finite matrix over \(\mathbb QG\) has regular rank in
\[
                   (b,b+\varepsilon)
                 \qquad\text{for some integer }b\ge0.               \tag{4}
\]
In fact the matrix is obtained by restricting one \(A_j\) to finitely many input and output coordinates after translating an auxiliary integer coordinate.
Thus (3) cannot occur under integer ranks for rational matrices on this group, a consequence of the [Atiyah assertion](../tasks/Yin_T_A0001_v1.md#contract).
For example (3) applies if, for all sufficiently large \(l\), the support groups satisfy \(U_{l+1}\le\ker\chi_l\) and \(h\) carries each sign on \(U_l\).
Then \(\Lambda_l=h(U_l)\) and \(h(F_l)\) misses \(\Lambda_{l+1}\).
The definition of \(\Lambda_l\) uses the full supports of the later \(T_i\).

**Constant splittings.**
At most \(k^2-1\) indices can have an invertible constant complex matrix \(S_i\) with
\[
                             S_iT_i=-T_i S_i .                      \tag{5}
\]
This rules out all iterations by off-diagonal blocks in arbitrary constant bases, including different splittings and different block sizes at successive levels.
Indeed a block sign gives (5) in such a basis.
For finite strings with fixed data only boundedly many indices can have (5), independently of the endpoint.

## Argument

### Propagation and the constant splittings

For any vector \(v\),
\[
   a\|A_{i+1}v\|^2\le\langle C_iv,v\rangle
             \le L\|A_iv\|\|v\|,\qquad
   \|(I-X_i)v\|\le\sqrt M\|A_iv\| .                                 \tag{6}
\]
The first inequality pair uses \(C_i=(I+T_i)A_i\).
For the second use the identity coset in [C2075 (2)](Yin_C_A2075_v1.md#a-subgroup-determined-by-a-positive-form) and the upper bound there in (5).

Choose unit vectors \(v_r\) with \(A_0 v_r\rightarrow0\), using (1).
The subspaces
\[
        \mathcal V_i=\{S\in M_k(\mathbb C):\|A_i S v_r\|\rightarrow0\}
\]
increase by (6) and contain the identity.
At each index with (5), \(S_i\) commutes with \(C_i\), so
\[
    a\|A_{i+1}S_i v_r\|^2
          \le\|S_i\|^2\|C_iv_r\|\longrightarrow0 .
\]
But \(A_i S_i v_r=S_i(2I-A_i)v_r\) stays bounded away from zero.
This proves the bound for an infinite string.

More generally take any fixed \(d_0\)-dimensional space of bounded operators containing \(I\) in place of the constant matrices.
The same argument permits at most \(d_0-1\) indices with a boundedly invertible anticommuting operator in that space.
For instance if the changes of basis use group matrices, the resulting conjugates of the block sign cannot all be supported on a fixed finite set of group labels.
For a set of size \(u\) containing the identity the bound is \(u k^2-1\).

For a finite string of length \(n\), fix \(u>1+\log d\) and a sufficiently large integer \(N\), considering \(n\ge N\).
At level \(s=n-N\) there is a nonzero singular subspace through \(e^{-u}\).
Otherwise \(A_s\) is bounded below, so all subsequent \(A_i\) are injective by the kernel identity in [C2074](Yin_C_A2074_v1.md#passing-to-an-infinite-string).
Its logarithm is then at most \(k\log L-Nb_D/2<-ku\), where \(-b_D<0\) is the Gram logarithm.
This contradicts the assumed lower bound.
By the lower comparison in [C2074 (2)](Yin_C_A2074_v1.md#consequence-of-unbounded-length), applied backwards with \(t_i=2t_{i+1}-\log d\) and \(t_s=u\), there is a unit vector \(v\) with
\[
                 \|A_0v\|\le \exp(-(u-\log d)2^s).
\]
Suppose there were finite strings with unbounded numbers of indices satisfying (5).
Take the first \(k^2\) such indices \(i_1<\cdots<i_{k^2}\) in each of a sequence with \(n-i_{k^2}\rightarrow\infty\).
The inequalities (6) imply \(\|A_{i_p}v\|\rightarrow0\) for each \(p\), since after \(i\) iterations the prefactor is at most \(L/a\) and the exponent is divided by \(2^i\).
The invertible witnesses at these positions can be chosen from a fixed finite set.
Indeed (5) is a system on the individual coefficient matrices, whose possible lists are finite at fixed \(q,K,k\).
Pass to a subsequence fixing all the witnesses \(S_p\).
For \(r>p\), commutation with \(C_{i_p}\) and further propagation give \(\|A_{i_r}S_p v\|\rightarrow0\).
Explicitly the first bound is
\(\|A_{i_p+1}S_pv\|^2\le (L/a)\|S_p\|^2\|A_{i_p}v\|\),
and iteration on \(S_pv/\|S_p\|\) again has bounded prefactor and final exponent at least \((u-\log d)2^{s-i_r}\).
On the other hand \(\|A_{i_p}S_pv\|\) stays bounded below.
It follows successively that \(I,S_1,\ldots,S_{k^2}\) are linearly independent, a contradiction.

### The dimension lost on finite intervals

We prove (2) in a form allowing a group action on \(\mathbb Z\) by permutations \(\sigma(g)\) of bounded displacement, with a separate bound for each \(g\).
Lift every matrix by
\[
              g\longmapsto \lambda_G(g)\otimes U_g,\qquad
              U_g e_m=e_{\sigma(g)m}
\]
and use hats for the lifts.
The unitary \(\delta_g\otimes e_m\mapsto\delta_g\otimes U_g e_m\) conjugates the amplification of left convolution to this representation.
Thus (6) holds on the lifted space.
For the lift of any group spectral projection, its diagonal at each integer coordinate has the original summed group trace, by testing at the group identity.
All the lifted matrices commute with right translations on the group coordinate.
For (2) use \(\sigma(g)m=m+h(g)\).

Let \(B\) be any of the lifted injective matrices or their finite products and adjoints.
Write \(r_B\) for a finite propagation bound in the integer coordinate.
For a finite set \(I\) of integers let \(E_I\) be the subspace supported on \(I\), of right \(G\)-dimension \(k|I|\).
Here dimensions of closed invariant subspaces are the traces of their projections with the traces summed over both discrete coordinates of the matrix and the interval.
Write \(E_n(x)=E_{[x-n,x+n]}\) and \(Y_m(B,x)=\overline{B E_m(x)}\).
For two such spaces of finite von Neumann dimension put
\[
  d(V,W)=\dim V-\dim(V\cap W),\qquad
  d_{n,m}(B,x)=d(E_n(x),Y_m(B,x)).
\]
We use the dimension formula for the closed sum, obtained by projecting one space off the other and using polar decomposition.
In particular an injective equivariant operator preserves dimension after closing images, and hence preserves intersection dimensions after closing the two images separately, by applying the sum formula as well.

Average over \(1\le x\le R\) along a subsequence \(R\rightarrow\infty\) on which all the interval dimensions used below have limits, denoted by brackets.
There are only countably many bounded sequences needed, so successive extraction and a diagonal subsequence suffice.
Fixed translations of an averaging interval have the same limits.
In the translation case \(m\mapsto m+h(g)\) the dimensions already do not depend on \(x\).
Set
\[
        w(B)=\lim_{n\rightarrow\infty}
                 \lim_{m\rightarrow\infty}\langle d_{n,m}(B,x)\rangle .
\]
The averaged losses decrease in \(m\) and increase in \(n\), so both limits exist.
For \(n\ge r_B\) and \(m\ge n\), the image of \(E_{n-r_B}(x)\) lies in \(E_n(x)\) and retains its full dimension.
Consequently \(0\le w(B)\le 2kr_B\).

We claim
\[
                         w(BC)=w(B)+w(C).                            \tag{7}
\]
Suppress \(x\) and write \(Y_p=Y_p(B,x)\) and \(Z_m=Y_m(BC,x)\).
Dimension preservation under \(B\) gives \(d(Y_p,Z_m)=d_{p,m}(C,x)\).
For any \(p\),
\[
 d(E_n,Z_m)\le d(E_n,Y_p)+d(Y_p,Z_m).
\]
Indeed first intersect \(E_n\) with \(Y_p\), then with \(Z_m\).
For \(m+r_C\ge p\ge n\) both \(Y_p,Z_m\) lie in \(Y_{m+r_C}\).
Inside \(E_{p+r_B}\), which contains \(E_n,Y_p\), first intersect with \(Y_{m+r_C}\), then with \(Z_m\).
The first loss is at least the loss on \(E_n\), and the second is at least the loss on \(Y_p\).
Thus
\[
 d(E_{p+r_B},Z_m)\ge d(E_n,Y_{m+r_C})+d(Y_p,Z_m).
\]
Average, then take \(m\), \(p\), \(n\) to infinity in that order in the two inequalities.
This proves (7).

Put \(W(B)=w(B)+w(B^*)\), which is additive and invariant under adjoints.
The sign at step \(i\) conjugates the lifts of \(I-T_i\) and \(I+T_i\) by a diagonal sign on the group coordinate.
Use \(\chi_i\) on each right coset of its domain with an arbitrary choice of representative.
This diagonal sign preserves the coordinate spaces, and conjugation preserves the projection traces here because every diagonal entry at the group identity is unchanged.
No commutation of that sign with the right translations is required.
It follows from (7) and the two factorizations of \(C_i\) that
\[
  2W(\widehat A_i)=2W(\widehat A_{i+1})+W(\widehat D_i),
  \qquad
  w(\widehat A_i)\le W(\widehat A_0)\le 4k r_{\widehat A_0}.          \tag{8}
\]
All the factors and their adjoints are injective by C2074, the signs, and the Gram lower bound.

### Removing the ends of a long interval

For the above action, let \(I_x=[x-n,x+n]\) and define
\[
   \gamma_l(I_x)=\inf\{\|\widehat A_l v\|:v\in E_{I_x},\ \|v\|=1\}.
\]
Fix \(\alpha>0,\eta>0\), and use \(n=\lfloor\alpha 2^l\rfloor\).
For each \(l\) take the limiting proportion of centers \(1\le x\le R\) with \(\gamma_l(I_x)\ge\eta\) along any one subsequence of \(R\rightarrow\infty\) on which all these proportions converge.
We show that for every such common subsequence the limiting proportions tend to zero as \(l\rightarrow\infty\).
In the translation case it follows simply that \(\gamma_l(I_0)\rightarrow0\).

If the assertion fails, fix a common averaging subsequence and infinitely many \(l\) with limiting proportions at least \(\beta>0\).
Extract further for the dimensions above.
Fix any starting index \(j\) and write \(B=\widehat A_j\), \(r=\max(1,r_B)\).
On each indicated interval and for \(l>j\), iteration of (6) on a unit vector supported there gives
\[
      \|Bv\|\ge e^{-C2^{l-j}},\qquad
      C=1+\log(L/a)+\max(0,\log(1/\eta)).
                                                                        \tag{9}
\]
Put \(t=2C2^{l-j}\) and \(p=\mathbf1_{[0,e^{-t}]}(|B|)\).

Fix \(m\ge r\), and for large \(l\) use the interior interval
\[
                  I_x^\circ=[x-n+2m+1,x+n-2m-1] .
\]
For \(y=x-n+m\) and \(z=x+n-m\), let \(J_y=[y-r,y+r]\) and \(J_z=[z-r,z+r]\).
Cut a vector \(v\in\operatorname{ran}p\) by the coordinate projection \(P\) onto \([y,z]\).
The difference
\[
                  BPv-PBv
\]
is supported in \(J_y\cup J_z\).
At the left end project this difference orthogonally off \(E_{J_y}\cap Y_m(B,y)\) within \(E_{J_y}\).
Do the same at the right end using \(z\).
The map on \(\operatorname{ran}p\) consisting of these two residuals has rank at most
\[
                       d_{r,m}(B,y)+d_{r,m}(B,z).
\]
For \(v\) in its kernel the difference is a norm limit of \(B w\) with \(w\) supported in the two intervals of radius \(m\) around \(y,z\).
These intervals are contained in \(I_x\) and miss \(I_x^\circ\).
Hence (9) applied to \(Pv-w\), followed by the norm limit, bounds the norm of the restriction of \(v\) to \(I_x^\circ\) by
\[
                     e^{t/2}\|PBv\|\le e^{-t/2}\|v\|.
\]
On the orthogonal complement of this kernel within \(\operatorname{ran}p\) use the rank bound and the contraction property of restriction.
Taking the trace of the compression of \(p\) to the interior gives
\[
 |I_x^\circ|\delta_j(t)
 \le d_{r,m}(B,y)+d_{r,m}(B,z)+k|I_x^\circ|e^{-t}.                    \tag{10}
\]
This replaces a loss depending on the propagation of \(A_j\) by the dimension of the part of the end data that cannot be produced locally.

Average the left side over the indicated centers, counting zero at the other centers, and use the nonnegative right side everywhere.
For each fixed \(j,m\), take \(l\) to infinity along the chosen indices and use (1).
Since \(|I_x^\circ|/t\rightarrow\alpha 2^j/C\), this gives
\[
          \beta c\alpha 2^j/C\le 2\langle d_{r,m}(B,x)\rangle.
\]
Let \(m\) tend to infinity.
The right side is at most \(2w(B)\) in the limit.
Now \(j\) is arbitrary, contradicting (8).

If \(\sigma(g)I_x\) misses \(I_x\) for each \(g\in F_l\), the real part of \(\langle\widehat X_l v,v\rangle\) vanishes for every \(v\) supported on the interval.
Thus (6) gives \(\gamma_l(I_x)\ge1/\sqrt M\).
For a translation action any subsequence violating (2) would have this property at every center for some fixed \(\alpha>0\), proving (2).

The same conclusion holds for the norm of any fixed tuple of integer heights.
Indeed for \(s\) heights take \(2K(s-1)+1\) integer linear combinations, any \(s\) of whose coefficient vectors are independent, for instance by using rows \((1,t,\ldots,t^{s-1})\) with distinct integer \(t\).
By (2) each combination is \(o(2^l)\) on some label of \(F_l\).
Since \(|F_l|\le 2K\), some label works for at least \(s\) combinations.
Inverting that system of linear equations gives norm \(o(2^l)\) on that label, since there are only finitely many systems.

### Real heights and varying finite strings

For \(h:G\rightarrow\mathbb R\) we still have (2).
Here are the changes to the proof, allowing an image with no smallest positive element.
At truncation \(p\) work over the subgroup generated by the labels of \(T_i,D_i\) through \(p\).
The image of this subgroup lies in the integer span of finitely many rationally independent reals, by taking a rational basis of the span of the finitely many heights and dividing by a common denominator.
For a sufficiently large integer \(b_p\ge p\), replace each of these independent reals by the nearest integer to \(b_p\) times that real.
This defines an integer homomorphism \(h_p\) on the subgroup such that \(h_p/b_p\) differs from \(h\) by at most \(1/p\) on the generating list.
The errors for products of any fixed number of these labels also tend to zero.
The subgroup has the same singular laws by right coset decomposition, and the compressed matrices in (6) are still over it.

For each fixed product \(B\) used in (7)–(8) and all sufficiently large \(p\), take the lift by \(h_p\).
Replace \(E_n(0)\) by the interval of radius \(nb_p\) centered at zero and divide all dimensions by \(b_p\).
Use limits along one diagonal subsequence of \(p\rightarrow\infty\) for the brackets, instead of averaging over centers.
Each fixed matrix has propagation at most \(r_B b_p\) for some integer \(r_B\) independent of large \(p\).
Consequently all the finite-interval inequalities proving (7)–(8) hold before taking these limits, with these same \(r_B\).
In particular \(w(\widehat A_j)\) is bounded independently of \(j\) in the resulting limits.

If (2) fails there are \(\alpha>0\) and infinitely many \(l\) with \(\min_{g\in F_l}|h(g)|>4\alpha 2^l\).
For fixed such \(l\) and sufficiently large \(p\), the interval of radius \(n b_p\) misses each of its translates by \(h_p(g)\), \(g\in F_l\), where \(n=\lfloor\alpha 2^l\rfloor\).
Use (9) with \(\eta=1/\sqrt M\).
In (10) multiply the radii \(n,r,m\) by \(b_p\), divide by \(b_p\), and first let \(p\) tend to infinity along the chosen subsequence.
Translation invariance of the interval dimensions allows both ends to use the center zero.
The interior length divided by \(b_p\) tends to \(2(n-2m)\), and its ratio to \(t\) after this normalization tends to \(\alpha 2^j/C\) as \(l\) increases.
The same contradiction follows by taking \(l\), then \(m\), then \(j\) to infinity.
The finite list of linear combinations above also works for real heights.

For example consider a sequence of finite strings of lengths tending to infinity with the fixed data of C2074.
Suppose each has a real height, allowed to vary with the string, whose absolute value on the labels of \(T_i\) has a uniform bound for each fixed \(i\).
Then there cannot be \(c'>0\) and infinitely many fixed \(l\) such that, for every sufficiently late string at that \(l\), all the labels in its \(F_l\) have absolute height at least \(c'2^l\).
Use [the marked limit in C2074](Yin_C_A2074_v1.md#passing-to-an-infinite-string), extracting also limits of the finitely many heights at each index.
The limits define a real homomorphism on \(U\), since every fixed relation in these labels holds eventually.
Every label in a limiting \(F_l\) belongs to the corresponding \(F_l\) in all sufficiently late strings.
Indeed the marked coefficient arrays of the finite products stabilize at fixed levels, and every membership in the successive generated subgroups of [C2075 (4)](Yin_C_A2075_v1.md#the-iteration) has a finite word witness in the retained labels at the preceding step.
Induction preserves these witnesses in the approximating strings.
Only that direction of membership is needed.
The lower bounds therefore contradict (2) for the limit.

### A virtually cyclic quotient

The same obstruction excludes any homomorphism \(\pi:G\rightarrow Q\) to a virtually cyclic group through which all the signs on \(H_l\) factor from some index on.
Indeed the images \(\Delta_l=\pi(H_l)\) must descend with indices at least two, so all are infinite.
Write \(Q\) as the union of \(s\) distinct cosets \(\langle z\rangle a_i\) of an infinite cyclic group, \(0\le i<s\).
Identify \(z^t a_i\) with \(st+i\), and act by right multiplication by \(\pi(g)^{-1}\).
The displacement is bounded for each \(g\) because the finitely many products \(a_i\pi(g)^{-1}\) have fixed expressions of this form.
By the interval result, for every \(\alpha>0\) and all sufficiently large \(l\) there must be at least one interval of radius \(\lfloor\alpha 2^l\rfloor\) meeting its translate by some \(g_l\in F_l\).
Otherwise there is a subsequence with the lower bound \(1/\sqrt M\) at every center.
Thus \(\pi(g_l)=a_j^{-1}z^{u_l}a_i\) for some pair of indices and \(|u_l|\le 2\alpha 2^l/s+1\), by taking the quotient of the two points in that interval.
The element \(\pi(g_l)\) belongs to \(\Delta_l\setminus\Delta_{l+1}\).

For any \(j\), the subgroup \(\Delta_l\cap a_j^{-1}\langle z\rangle a_j\) is generated by \(a_j^{-1}z^{b_{j,l}}a_j\) with \(b_{j,l}>0\).
The index of this intersection in \(Q\) is \(s b_{j,l}\ge [Q:\Delta_l]\ge c_0 2^l\) for some fixed \(c_0>0\).
In \(s^2+1\) consecutive levels choose \(l<l'\) with the same pair \(j,i\).
Then \(\pi(g_l)\pi(g_{l'})^{-1}\) lies in the displayed intersection and is nonidentity, so \(|u_l-u_{l'}|\ge b_{j,l}\).
For sufficiently small fixed \(\alpha>0\) this contradicts the upper estimates for all large \(l\), since \(l'-l\le s^2\).

### Several heights and the finite rank test

We prove (4) under (3).
First remove the common subgroup \(\Lambda_\infty\).
Take an integer linear map from \(\mathbb Z^s\) to \(\mathbb Z^r\) with kernel the intersection of \(\mathbb Z^s\) with the rational span of \(\Lambda_\infty\).
Such a map is obtained by clearing denominators in a basis of the annihilator of that span.
Its kernel modulo \(\Lambda_\infty\) is finite, by reducing coefficients modulo integers in a fixed basis of the span taken from \(\Lambda_\infty\).
For any point in all the images of \(\Lambda_l\), the sets of its lifts in \(\Lambda_l\) modulo \(\Lambda_\infty\) are nested nonempty subsets of one finite set.
Thus it lifts to \(\Lambda_\infty\), and the point is zero.
Also the intersections of \(\Lambda_l\) with the kernel are eventually \(\Lambda_\infty\), by the same finiteness.
After composing \(h\) with this map, denote the new homomorphism by \(h'\) and the image subgroups by \(\Gamma_l\).
For all \(l\) the supports satisfy
\[
   h'(\operatorname{supp}T_l)\subseteq\Gamma_l,\qquad
   \bigcap_l\Gamma_l=0 .
\]
Since \(F_l\subseteq\operatorname{supp}T_l\cup(\operatorname{supp}T_l)^{-1}\), we have \(h(F_l)\subseteq\Lambda_l\).
Consequently \(0\notin h'(F_l)\) for all sufficiently large indices in (3).
In particular \(r>0\), and along these indices the sets \(h'(F_l)\) eventually miss every fixed finite box.

### Small rational linear forms

For every \(\rho>0\) and all sufficiently large \(j\) there are \(r\) linearly independent rational linear forms \(v_1,\ldots,v_r\) of Euclidean norms at most \(\rho\) on \(\mathbb R^r\), taking integer values on \(\Gamma_j\).
We give the argument to allow arbitrary changes of direction of these subgroups.

For a finite list of nonzero frequencies \(x\in\mathbb Z^r\), eventually none belongs to \(\Gamma_j\).
For each such \(x\) there is a rational point of the torus annihilating \(\Gamma_j\) and pairing nontrivially with \(x\) modulo one.
Indeed on \(\Gamma_j+\mathbb Z x\) send \(x\) to \(1/b\) modulo one if its order modulo \(\Gamma_j\) is finite \(b\), and to \(1/2\) otherwise, sending \(\Gamma_j\) to zero.
Extend to the successive standard generators by taking a rational root in \(\mathbb Q/\mathbb Z\) at the first positive multiple lying in the existing domain, or taking zero in the absence of such a multiple.
The finitely many chosen points generate a finite subgroup of the torus.
Translation by the corresponding point shows that the average of each listed character over this subgroup vanishes.

To find a point close to any prescribed \(y\) on the torus, use the polynomial
\[
             \prod_{a=1}^r\left(\frac{1+\cos(2\pi(t_a-y_a))}{2}\right)^N .
\]
Outside a fixed neighborhood its value decreases exponentially in \(N\).
Its integral is bounded below by a positive constant times \(N^{-r}\), by integrating on a box of radius \(1/N\) around \(y\).
Fix \(N\) large enough for the integral to exceed the exterior bound and include all nonzero frequencies of this polynomial in the list.
The finite average equals that integral, so a point lies in the prescribed neighborhood.
Apply this to sufficiently small neighborhoods of \(r\) independent vectors close to zero, choosing representatives near these vectors, to obtain the assertion.

### A small dimension loss

Take \(0<\varepsilon<1\), and take \(\rho\) sufficiently small that
\[
           4k\max_{g\in\operatorname{supp} A_0}|v(h'(g))|<\varepsilon
                         \qquad(\|v\|\le\rho).
\]
Choose \(j\) and the \(v_i\) above.
Write \(v_i h'=h_i/b_i\) with \(h_i:G\rightarrow\mathbb Z\) and integer \(b_i\ge1\).
Set \(A=A_j\).
All labels of \(A\) have \(h_i\)-height divisible by \(b_i\).
Let \(B_i\) be the lift of \(A\) that translates the integer coordinate by \(h_i(g)/b_i\) at each label \(g\).
The lift for \(h_i\) splits over the \(b_i\) residue classes into copies of \(B_i\), so \(B_i\) is injective.
Moreover (8) gives
\[
      b_i w(B_i)\le w(\widehat A_{h_i})
          \le 4k\max_{g\in\operatorname{supp} A_0}|h_i(g)|
          < b_i\varepsilon .                                       \tag{11}
\]
For the first inequality use intervals of radii \(b_i(n+1)\) for output and \(b_i m\) for input, centered at zero in the lift for \(h_i\).
In each residue class the rescaled output contains \([-n,n]\) and the rescaled input lies in \([-m-1,m+1]\).
The dimensions split as a sum over residue classes.
Take \(m\) then \(n\) to infinity.

The decreasing quantities \(d_{0,m}(B_i,0)\) therefore have limit less than \(\varepsilon\).
For every \(m\) they equal
\[
         \operatorname{rank}\big(P_{\mathbb Z\setminus\{0\}}B_i
                                   P_{[-m,m]}\big)-2mk .           \tag{12}
\]
Here \(P_J\) is the coordinate projection onto \(E_J\).
The rank is that of a finite rational group matrix, since the nonzero output coordinates are in a finite interval.
Indeed the image before discarding coordinate zero has dimension \(k(2m+1)\), and discarding zero loses exactly the dimension of its closed image intersected with \(E_{\{0\}}\).
Thus (4) follows unless for each \(i\) some \(m_i\) satisfies \(d_{0,m_i}(B_i,0)=0\).

### Simultaneous solution on a finite box

We exclude that last possibility.
Let
\[
        W_i=\{w\in E_{m_i}(0):B_i w\in E_{\{0\}}\},\qquad
        Y_i:W_i\rightarrow \ell^2(G)^k,\quad Y_iw=(B_iw)_0 .
\]
Each \(Y_i\) has dense range.
Indeed by (12) the kernel of the map discarding coordinate zero on the input interval has dimension \(k\), and \(B_i\) is injective.
Thus the closed image of \(W_i\) has dimension \(k\) in the central coordinate.

Write \(f(g)=(v_1h'(g),\ldots,v_rh'(g))\), integer valued on \(\operatorname{supp}A\).
For \(\theta\in\mathbb R^r\) put \(U(\theta)\delta_g=e^{\mathrm i\theta\cdot f(g)}\delta_g\) and
\[
               A(\theta)=U(\theta) A U(\theta)^*
                   =\sum_g e^{\mathrm i\theta\cdot f(g)} A_g g .
\]
The unitary acts on each matrix coordinate.
Every \(A(\theta)\) is injective.
Take a grid \(\theta_a=2\pi l_a/N\), \(0\le l_a<N\), in each direction, where
\[
        N>2\left(\max_i m_i+\max_{g\in\operatorname{supp} A}
                                       \|f(g)\|_\infty\right)+1 .
\]
Consider vectors \(\xi\) in the intersection of \(U(\theta')\operatorname{ran}Y_i\) for all \(i\) and all grid points \(\theta'\) having \(i\)-th coordinate zero.
This intersection is dense.
In fact each range before conjugation contains the ranges of the spectral projections of \(Y_iY_i^*\) above any positive cutoff.
These projections are over the group von Neumann algebra and increase to the identity as the cutoff decreases to zero.
Conjugation by each \(U(\theta')\) preserves the algebra and trace because it twists group labels by a character.
The intersection of the finitely many conjugated projection ranges loses at most the sum of their complementary traces, which tends to zero.
Faithfulness proves density.

For such a \(\xi\), the equation \(A(\theta)u(\theta)=\xi\) has a unique solution at each grid point.
On the grid line through \(\theta'\) in direction \(i\), choose \(w\in W_i\) with \(Y_i w=U(\theta')^*\xi\).
Then
\[
        u(\theta'+t e_i)=U(\theta')\sum_{p=-m_i}^{m_i} e^{\mathrm i p t} w_p .
\]
Indeed multiplication by \(A(te_i)\) on that sum before conjugation computes the coefficients of \(B_i w\), supported at zero.
Uniqueness makes these solutions consistent on all the lines.
By the finite Fourier formula the array \(u(\theta)\) is the restriction of \(\sum_p e^{\mathrm i\theta\cdot p}u_p\) with \(p\) in the box \(\mathcal B=\prod_i[-m_i,m_i]\cap\mathbb Z^r\).
Summing first in each separate coordinate shows that the coefficients outside this box vanish.
The choice of \(N\) prevents identifications of frequencies in the product with \(A(\theta)\).
Consequently the finite column \((u_p)\) solves
\[
         \widehat A_f (u_p)=e_0\otimes \xi ,                         \tag{13}
\]
where the lift translates the auxiliary coordinate by \(f(g)\).
Here the auxiliary coordinate is written first.

Use the lift of the entire string by translations on the discrete group \(\mathbb Q^r\), allowing the other levels to have nonintegral values of \(f\).
The same unitary conjugation argument as for the integer coordinate proves (6).
Choose \(l>j\) in (3) large enough that \(f(F_l)\) misses \(\mathcal B-\mathcal B\), using independence of the forms and escape of \(h'(F_l)\) from finite boxes.
Thus \(\widehat A_l\) is bounded below by \(1/\sqrt M\) on this box, using the real part of \(\widehat X_l\) in (6).
Propagating back as in (9) gives a positive lower bound \(\lambda\) for \(\widehat A_f\) on this box.
The bound can depend on the box, \(j\) and \(l\).
By (13) and Cauchy–Schwarz,
\[
                  \|u(0)\|\le|\mathcal B|^{1/2}\lambda^{-1}\|\xi\|.
\]
Since \(Au(0)=\xi\) on a dense linear set of right hand sides, this bounded linear inverse extends to all right hand sides.
Injectivity then contradicts (1).
This proves (4) with the matrices in (12).

### An abelian quotient with torsion

In particular (4) follows if a homomorphism \(\pi:U\rightarrow Q\) with finitely generated abelian image has
\[
      \pi(F_l)\cap \Delta_{l+1}=\varnothing
              \quad\text{for infinitely many }l,\qquad
      \Delta_l=\langle\pi(\operatorname{supp}T_i):i\ge l\rangle .
\]
To see this write the image as \(\mathbb Z^b/R\) and use integer linear forms annihilating the rational span of \(R\) as in the removal of \(\Lambda_\infty\).
This gives a homomorphism to a free abelian group of finite rank with finite kernel \(N\).
The subgroups \(\Delta_l\cap N\) eventually stabilize.
For large \(l\), if a point of \(\pi(F_l)\) has the same image as some element of \(\Delta_{l+1}\), their difference lies in \(\Delta_l\cap N=\Delta_{l+1}\cap N\).
Then the point already belongs to \(\Delta_{l+1}\).
Thus the composite homomorphism satisfies (3).

For example suppose the images \(\pi(U_l)\) in an abelian quotient descend eventually, and for all sufficiently late \(l\) the sign on \(U_l\) factors through \(\pi(U_l)\) and vanishes on \(\pi(U_{l+1})\) in additive notation.
Then \(\pi(U)\) is generated by the images of finitely many initial support groups.
The preceding test applies since \(\Delta_{l+1}=\pi(U_{l+1})\) there.
Neither this test nor the virtually cyclic exclusion requires any surviving signed matrix in the quotient group ring.

### Remaining issue

The dimension loss at every later level is bounded by the sum of the initial losses for \(\widehat A_0\) and its adjoint, even when the displacements of the later labels grow without bound.
To exclude the general string one would still need actions supplying the disjoint intervals, or a replacement for the finite end correction when the descending subgroups have no such action.
The intersections of [C2076](Yin_C_A2076_v1.md#statement) alone do not furnish those actions in the arguments above.
No general construction or exclusion, and hence no resolution of the torsion-free determinant questions, follows here.

## Current assessment

[Selected decision](#decision-reviewed-interval-loss)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T12:42 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exclusion of a common virtually cyclic quotient carrying the signs on the descending groups, bounds on real heights and on constant splittings, the finite string versions, and the rational rank conclusion (3)–(4) for several heights. |
| argument | [Argument](#argument) | Propagation of small vectors, additive dimension loss (7) for finite interval data, end correction in (10), real approximation, the virtually cyclic action, rational forms and simultaneous finite Fourier solution (11)–(13). |
| dependency | [C2074](Yin_C_A2074_v1.md#decision-reviewed-repeated-gram) | Signed square hypotheses, kernel and determinant recurrence, spectral comparisons for finite and infinite strings, passage to a marked limit and the lower bound (1). |
| dependency | [C2075](Yin_C_A2075_v1.md#decision-reviewed-subgroup-descent) | The groups and compressions (2)–(5) there, the odd labels in the infinite case, and the upper bound for the identity coset used in (6). |

### Decision reviewed-interval-loss

| Field | Value |
| --- | --- |
| date | 2026-12-27T12:49 |
| status | proved |
| reason | I accept the bounds on signs and constant splittings, the finite string restrictions, and the conditional rational rank conclusion. The interval argument controls both ends by an additive dimension loss. It does not construct an infinite string or furnish suitable height actions in general. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exclusion of a common virtually cyclic quotient carrying the signs on the descending groups, bounds on real heights and on constant splittings, the finite string versions, and the rational rank conclusion (3)–(4) for several heights. |
| argument | [Argument](#argument) | Propagation of small vectors, additive dimension loss (7) for finite interval data, end correction in (10), real approximation, the virtually cyclic action, rational forms and simultaneous finite Fourier solution (11)–(13). |
| dependency | [C2074](Yin_C_A2074_v1.md#decision-reviewed-repeated-gram) | Signed square hypotheses, kernel and determinant recurrence, spectral comparisons for finite and infinite strings, passage to a marked limit and the lower bound (1). |
| dependency | [C2075](Yin_C_A2075_v1.md#decision-reviewed-subgroup-descent) | The groups and compressions (2)–(5) there, the odd labels in the infinite case, and the upper bound for the identity coset used in (6). |
| review | [R2050](../audits/reviews/Yin_R_A2050_v1.md#finding) | Independent verification of all assertions, including the end correction, simultaneous finite box solution and the applicability of the two dependencies. |
