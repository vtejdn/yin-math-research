---
author: Yin
---

# Exact rank comparison when the common subgroup survives every conjugation

For [A0003 v3](../tasks/Yin_T_A0003_v3.md#contract) on [S13](../strategies/Yin_S_A0013.md#next-discriminating-step-and-decision-conditions), the integer-rank question asks for the kernel projection of a matrix over the original group ring in its actual division closure.
The argument below allows an infinite intersection of conjugates in [C2010](../claims/Yin_C_A2010_v1.md#statement) and [C2017](../claims/Yin_C_A2017_v1.md#statement).
The normalizer may act on a larger subgroup containing that intersection.
In particular the intersection can be an infinite normal abelian subgroup.
In the example at the end such a subgroup prevents the use of either earlier splitting criterion even up to finite index.
The example admits an arbitrary further finitely generated torsion-free group in the quotient.

This argument was developed by a delegated researcher for Yin on 27 December 2026 UTC.
It requires neither regularity of a vertex division closure nor descent from a larger group.
It still uses an amalgam decomposition, and leaves the general integer-rank question and the availability of opposite residues open.

## Statement

For a countable discrete group \(G\) use left convolution, \(M_G=\mathcal N(G)\) with group trace \(\tau\), \(U_G=L^0(M_G)\), and the division and star-regular closures \(D_G,R_G\) of \(\mathbb CG\) in \(U_G\).
Call entries in \(D_G\) rational.
Use the sum \(\mathrm t\) of the traces on a matrix diagonal.
Rank is the trace of the range projection, and nullity \(\nu\) is the trace of the kernel projection.
On right affiliated columns the image is exactly the module of the range projection by inversion between the supports.

Use the following two hypotheses on \(N\le G\).

1. Some finite \(S\subseteq N_G(N)\) and \(\gamma>0\) satisfy
   \[
        \max_{s\in S}\|s\xi s^{-1}-\xi\|_2\ge\gamma\|\xi\|_2
                \qquad(\xi\in\ell^2(N),\ \xi\perp\delta_1).          \tag{1}
   \]
   Here \(N_G(N)\) is the normalizer and the action permutes the group basis.
2. Each \(0\ne c\in\mathbb CN\) admits a finite nonempty \(B\subseteq N\) such that
   \[
                     \bigcap_{v\in B}\ker_{\ell^2(N)}(c v)=0 .       \tag{2}
   \]
   These are the scalar tests of [C2009 (3)](../claims/Yin_C_A2009_v1.md#a-finite-set-of-translations).
   In (1) the elements moving the vectors can lie outside \(N\).

Consider either of the following settings.

* Let \(K<J\) be proper and
  \[
                 G=J*_K(K\times\langle t\rangle),\qquad
                              \langle t\rangle\simeq\mathbb Z .
  \]
  Assume \(K\cap\bigcap_{i=1}^m g_i K g_i^{-1}\subseteq N\) for some \(g_i\in J\), allowing \(m=0\).
* Let \(G=J*_K H\), with \(K\) proper in both factors and \([H:K]\ge3\).
  As in [C2017](../claims/Yin_C_A2017_v1.md#statement), take \(a,b\) centralizing \(K\) with reduced expressions beginning and ending on the \(J\) and \(H\) sides respectively.
  Write \(c_0=bab^{-1}a^{-1}\).
  Assume \(K\cap\bigcap_{i=1}^m g_i K g_i^{-1}\subseteq N\) for some \(g_i\in G\), allowing \(m=0\).

In both settings \(N=K\) is permitted without any condition on its intersections.
More generally, \(N\) need not lie inside \(K\) or be normal in \(G\).

Assume (1) and (2) for the indicated \(N\).
For a matrix \(A\) over \(\mathbb CG\) of width \(n\), positive integers \(d,k\) and \(r=\operatorname{rk} A\), there exists a \(dn\)-by-\(k\) matrix \(Y\) with
\[
                        \operatorname{rk}(A^{\oplus d}Y)=\min(dr,k).
                                                                    \tag{3}
\]
For \(d\ge2\) take \(Y\) over \(\mathbb CG\).
For \(d=1\) one may additionally use the bounded inverse of one linear polynomial in \(t\) in the first case or in \(c_0\) in the second.
The same \(Y\) can be used for a finite list in fixed sizes.

In particular for \(X\) over \(D_G\), writing \([r]=r+\mathbb Z\) and \(\mathcal S_G\) for the additive monoid of residues of ranks of finite matrices over \(\mathbb CG\), one has
\[
         \pi_{\ker X}\ \text{rational}
                 \quad\Longleftrightarrow\quad
                    [-\operatorname{rk}X]\in\mathcal S_G .           \tag{4}
\]
This covers every integer rank and every rational numerical rank.
The [consequences for the finite-rank equation in C1985](../claims/Yin_C_A1985_v1.md#changes-of-the-original-group) hold for finitely generated torsion-free groups in these classes.
In particular requiring a solution with rational numerical rank of the relation matrix suffices and is necessary for rationality of the affiliated element, and complete deletion is equivalent to \(\mathcal S_G\) being a subgroup.

In particular let \(N\triangleleft G\) satisfy (1) and (2) and suppose
\[
                 G/N=Q=Q_1*Q_2,\qquad |Q_1|,|Q_2|\ge2,\qquad
                         \max(|Q_1|,|Q_2|)>2 .                        \tag{5}
\]
If the conjugation homomorphism \(Q\rightarrow\operatorname{Out}(N)\) is not injective, then (3), (4) and their stated consequences hold for \(G\).
The extension need not split, even over subgroups of finite index in the quotient.
No hypothesis about ranks on either factor or its inverse image is needed.

## Argument

### The comparison over a subgroup

Let \(N_0\le P\) and let \(z_{ijv}\) be the generators of a free group \(F\), indexed by \(1\le i\le b,\ 1\le j\le k,\ v\in E\) for a finite nonempty set \(E\subseteq P\).
In \(P*_{N_0}(N_0\times F)\) use a matrix \(A_1\) of width \(b\) over \(\mathbb CP\) and set
\[
     V_{ij}=\sum_{v\in E} v z_{ijv},\qquad T=A_1 V,\qquad
                     f_E(e)=\bigvee_{v\in E}v e v^{-1}.
\]
We claim that
\[
 \operatorname{rk}T
   =\min_{e\in\operatorname{Proj}M_{N_0}}
        \left\{ k(1-\tau(e))+
                  \operatorname{rk}\big(A_1(I_b\otimes f_E(e))\big)\right\}.
                                                                    \tag{6}
\]
The product \(v z_{ijv}\) has the specified order.
The cut \(f_E(e)\) belongs to \(M_P\), and need not belong to \(M_{N_0}\).
Since each \(z_{ijv}\) commutes with \(M_{N_0}\), the input \(I_k\otimes e\) goes under \(V\) into \(I_b\otimes f_E(e)\).
Its complement gives the first term of the upper bound.

For equality, let \(L=\pi_{\ker T}\), and take \(e\) to be the join of the supports of \(E_{N_0}(L_{jj})\), where \(E_{N_0}\) is the trace-preserving expectation onto \(M_{N_0}\).
Then \(L\le I_k\otimes e\) by faithfulness applied to the compression by its complement.
Put \(Q=\pi_{\ker (T(I_k\otimes e))^*}\).
We use the [one-edge variation of C981](../claims/Yin_C_A0981_v1.md#a-variation-of-one-edge-including-a-tree-edge) on the single vertex \(P\) with one loop per free generator and both edge maps the inclusion of \(N_0\).
Its reduced group is \(P*_{N_0}(N_0\times F)\) by the presentation.

Specifically, in a tracial enlargement adjoin the centered symmetry \(s\) over \(M_{N_0}\) of [C981 (7)](../claims/Yin_C_A0981_v1.md#a-variation-of-one-edge-including-a-tree-edge).
It commutes with \(M_{N_0}\) and satisfies \(E_{\rm old}(s w s)=E_{N_0}(w)\) on the old algebra.
Replacing one \(z=z_{ijv}\) by \(\exp(i\theta s)z\) preserves the joint trace with all vertex coefficients and the other letters by the closed-path calculation there.
Every word here is a closed path at the one vertex.
In particular the rank of the restricted matrix stays constant, since its Gram moments are preserved, its norm stays bounded, and the fixed input cut belongs to the vertex algebra.
The [first variation of C976](../claims/Yin_C_A0976_v1.md#a-first-variation) therefore gives
\[
                           Q A_{1,i} v s z L_{j,\bullet}=0 ,
\]
where \(A_{1,i}\) is column \(i\) and \(L_{j,\bullet}\) is row \(j\).
Indeed \(L\) is contained in the restricted kernel and the cut acts as the identity on it.
Multiply by the adjoint and take \(E_{\rm old}\).
The middle term becomes \(E_{N_0}(z L_{jj} z^*)=E_{N_0}(L_{jj})\) by trace pairing and commutation.
The positive square root now gives \(Q A_{1,i} v\,\operatorname{supp}(E_{N_0}(L_{jj}))=0\).
Joining over \(j\) and \(v\) shows that the restricted image contains the range module of \(A_1(I_b\otimes f_E(e))\).
The opposite inclusion was used for the upper bound.
On the input cut the nullity is still \(\mathrm t(L)\), so equality follows in (6).

#### Expansion in the normalizer

Now take \(N_0\le N\le P\), assuming (1) with \(S\subseteq N_P(N)\) and (2) for the larger group \(N\).
For \(r_1=\operatorname{rk}A_1>0\) we will choose a single finite \(E\subseteq N_P(N)\) such that
\[
               \operatorname{rk}\big(A_1(I_b\otimes f_E(e))\big)
                        \ge r_1\tau(e) \qquad(e\in\operatorname{Proj}M_N).
                                                                    \tag{7}
\]
This is the step that permits an infinite common subgroup in the comparison.
We adapt [C2009 (9)–(10)](../claims/Yin_C_A2009_v1.md#expanding-the-conditional-supports).

Choose a nonzero entry \(x=\sum_{l\in C} l c_l\) of \(A_1\) with distinct left \(N\)-cosets, \(c_l\in\mathbb CN\) and some \(c_{l_0}\ne0\).
Take \(B\) from (2) for this last coefficient.
For any projection \(f\in M_N\) and each \(v\in B\) we have
\[
    \operatorname{rk}_N(c_{l_0} v f)
       \le |C|\operatorname{rk}_P(x v f)
       \le |C|\operatorname{rk}_P\big(A_1(I_b\otimes f_B(f))\big).
\]
Indeed the image of \(x v f\) on the identity coset has \(l_0\)-coordinate \(c_{l_0} v f\) after translating back.
Its closed image is supported on the \(|C|\) indicated cosets and contained in the global closed image.
The compression of the latter projection to these cosets has summed \(N\)-trace \(|C|\operatorname{rk}_P(x v f)\) by the [finite coset calculation of C134](../claims/Yin_C_A0134_v1.md#finite-coset-matrices).
Coordinate projection cannot increase dimension.
The other inequality uses \(v f v^{-1}\le f_B(f)\) and taking one column and one row.
The stack over \(v\in B\) on the left has rank \(\tau(f)\) by (2).
Subadditivity and the separate bound from dropping the complementary inputs yield
\[
  \operatorname{rk}_P\big(A_1(I_b\otimes f_B(f))\big)
     \ge \max\{c\,\tau(f),\, r_1-b(1-\tau(f))\},
                  \qquad c=(|B||C|)^{-1},
\]
where we include \(1\) in \(B\).

Include \(1\) in \(S\) as well.
All \(f_{S^j}(e)\) belong to \(M_N\) by normalization.
For \(x_j=\tau(f_{S^j}(e))\), (1) applied to \(f_{S^j}(e)-x_j\) gives
\[
         x_{j+1}\ge x_j+\delta x_j(1-x_j),
                     \qquad \delta=\min(1/2,\gamma^2/2).
\]
Indeed for two projections \(p,q\) of trace \(x_j\),
\(\|p-q\|_2^2\le2(\tau(p\vee q)-x_j)\) by the dimension formula and \(\tau(pq)\ge\tau(p\wedge q)\).
The odds \(x_j/(1-x_j)\) thus increase by a factor at least \(1+\delta\) until \(x_j=1\).
Consequently \(x_j\ge D x_0/(1+(D-1)x_0)\), \(D=(1+\delta)^j\), including the two endpoints.
Choose \(0<\eta<\min(1,c/r_1)\) and then \(j\) large enough for
\[
          cD/(1+(D-1)\eta)\ge r_1,\qquad b/(1+(D-1)\eta)\le r_1 .
\]
For \(x_0\le\eta\) this gives \(c x_j\ge r_1 x_0\), and for \(x_0\ge\eta\) it gives \(b(1-x_j)\le r_1(1-x_0)\).
With \(f=f_{S^j}(e)\), taking \(E=BS^j\) proves (7).
Since (7) holds in particular for every \(e\) over \(M_{N_0}\), (6) gives \(\operatorname{rk}(A_1 V)=\min(r_1,k)\), also immediate for rank zero.
This use of the larger group is why a containment suffices in both settings.

### Finding the letters in the original group

In each case we construct an embedding \(\psi:G\rightarrow G\) fixing \(K\) pointwise and put \(P=\psi(G)\).
For a subgroup \(N_0\le K\cap N\) we realize \(P*_{N_0}(N_0\times F)\) inside \(G\) for any prescribed finite rank of \(F\).
Since \(N_0=\psi(N_0)\le\psi(N)\), the preceding comparison applies to \(N_0\le\psi(N)\le P\).
Indeed \(\psi\) carries the spectral gap and coverage tests to \(\psi(N)\) by unitary identification of the group bases.
We use the [amalgam normal form of C377 v3](../claims/Yin_C_A0377_v3.md#embedding-the-centralizer-extension-in-a-covered-double).

#### A letter commuting with the edge

In the first setting choose \(l\ge2\) and put
\[
           P=\langle J,t^l\rangle,\qquad J'=t J t^{-1},\qquad z=t^l .
\]
The map \(\psi\) fixing \(J\) and sending \(t\) to \(t^l\) embeds \(G\) onto \(P\), and \(P,J'\) generate \(P*_K J'\) by the [disjoint families of sites in C2010](../claims/Yin_C_A2010_v1.md#independent-letters-outside-a-subgroup-of-powers).
This embedding uses only the commuting relations and the amalgam normal form.

Use \(j\mapsto t j t^{-1}\) to identify \(J\) with \(J'\), fixing \(K\) pointwise.
Take \(N_0=K\cap\bigcap_i g_i K g_i^{-1}\le N\), shrinking the intersection by one extra conjugate by any element of \(J\setminus K\) if every \(g_i\) lies in \(K\).
Inside \(J'\) choose \(b_1,\ldots,b_s\in J'\setminus K\), \(s\ge2\), so that
\[
           K\cap\bigcap_{i=1}^s p_i K p_i^{-1}=N_0,\qquad
                            p_i=b_1\cdots b_i .
\]
Visit the cosets \(g_iK\) in the definition of \(N_0\) starting from \(K\), dropping consecutive equal cosets, and use the increments between representatives.
Conjugation by \(t\) preserves the intersection since it is in \(K\).
If there is just one step, return to \(K\).
The possible extra conjugate ensures at least one step even when the original list is empty.

For the displayed path append \(b_s^{-1},\ldots,b_1^{-1}\) as \(b_{s+1},\ldots,b_{2s}\).
Take a separate word
\[
        x_j=b_1 z^{n_{j,1}} b_2 z^{n_{j,2}}\cdots
                            z^{n_{j,2s-1}} b_{2s}
\]
for each free generator, with all exponents positive and distinct over all positions and words.
Each \(x_j\) centralizes \(N_0\).
Indeed the conjugations by the successive prefixes keep an element of \(N_0\) in \(K\), where the powers of \(z\) act trivially, and the reverse increments restore that element.

Consider a reduced word in \(P*_{N_0}(N_0\times F)\) using letters of \(F\).
Move separators in \(N_0\) through those letters so that between inverse letters of a single generator the separator belongs to \(P\setminus N_0\).
This is possible by expanding reduced free words and using the amalgam normal form.
Expand the \(x_j^{\pm1}\) in \(P*_K J'\).
A separator outside \(K\) blocks cancellation.
At a separator in \(K\) the adjacent \(J'\)-syllables combine.
If they give a syllable outside \(K\), it survives.
Otherwise commute their product through the adjoining \(z\)-powers.
Unless the two letters are inverses of each other, the sum of the signed exponents is nonzero and the merged power lies outside \(K\).
For inverse letters the separator in \(K\setminus N_0\) must exit \(K\) at some step of conjugation by \(p_1,\ldots,p_s\).
These same steps occur from either end by the reverse increments.
Thus a \(J'\)-syllable outside \(K\) remains before either middle power is reached.
As \(s\ge2\), the reductions at the two ends of each letter are disjoint and every middle power survives between \(J'\)-syllables.
Exterior \(P\)-elements cannot remove these syllables.
This proves the required embedding.

#### Conjugating one of the two vertices

In the second setting write \(h_0\) for the first syllable of \(c_0\).
Choose \(t\in H\setminus(K\cup h_0K)\) by the index bound, and put
\[
           N_0=K\cap t K t^{-1}\cap\bigcap_i g_i K g_i^{-1}\le N .
\]
Let \(\psi\) fix \(J\) and conjugate \(H\) by \(c_0\).
By the [first normal form argument of C2017](../claims/Yin_C_A2017_v1.md#an-embedded-copy-and-a-free-cyclic-subgroup), this embeds \(G\) onto \(P=\langle J,c_0 H c_0^{-1}\rangle\) and fixes \(K\).
For \(p\in P\setminus K\), \(t^{-1} p t\) begins and ends on the \(H\) side.
Indeed \(h_0^{-1}K h_0\subseteq K\) since conjugation through a reduced word centralizing \(K\) must keep every element of \(K\) inside \(K\) at each syllable prefix.
Thus \(K h_0 K=h_0K\), so the choice of \(t\) prevents cancellation through the first and last syllables of a conjugated \(H\)-term.

Put \(N'=t^{-1}N_0 t\).
It is the intersection of \(K\) with the conjugates of \(K\) by \(t^{-1}\) and the \(t^{-1}g_i\).
There is a reduced word \(d_0\) beginning and ending on the \(J\) side such that
\[
         K\cap d_0 K d_0^{-1}=N',\qquad d_0\in C_G(N').             \tag{8}
\]
For each conjugating element \(g\) in this list outside \(K\), use a segment \(g u g^{-1}\) with \(u=a\) or \(b\) beginning and ending opposite the last side of \(g\).
Join the segments into a reduced word with the prescribed end sides using \(a,b,ab,ba\) as in [C2017](../claims/Yin_C_A2017_v1.md#an-embedded-copy-and-a-free-cyclic-subgroup).
If there are no segments take \(a\).
An element \(k\in K\) passing through a segment stays in \(K\) only if \(g^{-1} k g\in K\), by the prefix observation.
Conversely when \(g^{-1} k g\in K\) the segment fixes \(k\), as do all the joining words.
This proves both assertions of (8).

Take
\[
       y=t^{-1} c_0 t,\qquad
       x=t d_0 y d_0^{-1}t^{-1}.
\]
Each nonzero power of \(y\) has a reduced expression beginning and ending on the \(H\) side by the same coset choice, since \(c_0\) begins on the \(H\) side and ends on the \(J\) side.
Also \(y\) centralizes \(N'\) as \(N_0\le K\), so \(x\) centralizes \(N_0\).
We claim \(P,x\) generate \(P*_{N_0}(N_0\times\mathbb Z)\).
Between two powers of \(y\) in a reduced word one finds \(d_0^{-1}t^{-1}p t d_0\) for \(p\in P\setminus N_0\).
If \(t^{-1} p t\notin K\), this middle word starts and ends on the \(J\) side by the preceding normal form argument, also when \(p\in K\).
If \(t^{-1} p t\in K\), then \(p\in K\) and \(t^{-1} p t\notin N'\).
By (8) it exits \(K\) at a prefix of \(d_0\), leaving a reduced word beginning and ending on the \(J\) side.
Thus the powers of \(y\) survive.
At the outer ends \(p t\) always ends on the \(H\) side, and \(t^{-1}p\) always begins there, for \(p\in P\), so no further cancellation removes these powers.
This proves the claim.

Finally \(p_0=\psi(c_0)\in P\) centralizes \(K\) and has no nonzero power in \(K\), by injectivity and the reduced powers of \(c_0\).
Take the letters \(x^j p_0 x^{-j}\) for distinct positive integers \(j\).
Each centralizes \(N_0\).
In a reduced word of these letters and \(P\), a nonidentity free word expands by combining consecutive powers at equal indices.
Powers at different indices leave nonzero intermediate powers of \(x\), and separators from \(P\setminus N_0\) persist between such words.
The normal form just proved gives \(P*_{N_0}(N_0\times F)\).

### Transport back to the input matrix

Write \(B=A^{\oplus d}\).
We recall exactly which variations from C2010 and C2017 are used.
In the first setting with \(d\ge2\) take \(l=d\).
The [determinant-preserving path of C2010](../claims/Yin_C_A2010_v1.md#deforming-to-powers-with-the-same-determinant) substitutes for \(t\) a polynomial matrix in \(\lambda\), with polynomial inverse, joining \(t I_d\) to \(\operatorname{diag}(t^{d^2},t^{-d},\ldots,t^{-d})\), commuting with \(K\).
For \(d=1\) take \(l=2\) and substitute \(t(1-\lambda+\lambda t)\).
In the second setting use the [commutator path of C2017](../claims/Yin_C_A2017_v1.md#the-two-endpoints) conjugating the \(H\) side by matrices from \(I_d\) to \(c_0 I_d\).
For \(d\ge2\) both matrices and inverses are polynomial along this path, since each diagonal commutator is obtained using a pair of positions.
For \(d=1\) use \(1-\lambda+\lambda c_0\).
Both scalar paths have bounded inverses on \([0,1]\setminus\{1/2\}\) by geometric series.

Denote the evaluated matrices by \(A_\lambda\).
The rank estimates [C2010 (1)](../claims/Yin_C_A2010_v1.md#substituting-for-the-stable-letter) and [C2017 (5)](../claims/Yin_C_A2017_v1.md#an-upper-bound-throughout-the-conjugation) apply without a trivial-intersection hypothesis.
Both estimate the two vertex ranks on the original optimal edge projection, with the conjugator or the substitution commuting with \(K\).
Hence
\[
                  A_0=B,\qquad
           \operatorname{rk} A_\lambda\le dr,\qquad
           \operatorname{rk} A_1=dr .
\]
At the last endpoint the entries are over \(\mathbb CP\) and each diagonal copy comes from an injective homomorphism, so ranks are preserved by coset decomposition.
Apply (6) and (7) there, using the letters constructed in \(G\), to obtain \(V\) over \(\mathbb CG\) with \(\operatorname{rk}(A_1 V)=\min(dr,k)\).

The two inequalities
\[
        \operatorname{rk}(A_\lambda V)\ge\min(dr,k),\qquad
                  \operatorname{rk}(B^* A_\lambda)\ge dr
\]
hold simultaneously outside a countable exceptional set of permitted parameters by [C22](../claims/Yin_C_A0022_v1.md#simultaneous-generic-rank-and-degeneration), using the endpoint \(1\) for the first and \(0\) for the second.
In the scalar case use [the triangular linearizations of C2009](../claims/Yin_C_A2009_v1.md#one-copy-by-scalar-conjugation) to clear the inverse in both tests at fixed additive rank cost.
Thus \(B^*\) is injective on the image of \(A_\lambda\) by equality of the dimensions, and \(B\) is injective on the image of \(B^*\).
Taking \(Y=B^* A_\lambda V\) proves (3).
For a finite list choose a common \(\lambda\), then interpolate successively between the resulting \(Y\)'s using C22.
The one scalar inverse is common to the list.

If \(\operatorname{rk} A=r\) is a positive integer, take \(d=2,\ k=2r\).
Then \(Z=B Y\) has zero kernel and the same image as \(B\), so
\[
                         Z(Z^*Z)^{-1}Z^*
\]
is the range projection of \(B\) over \(D_G\) by [Gram elimination in C1985](../claims/Yin_C_A1985_v1.md#linear-operations-and-rank-arithmetic).
A diagonal block gives the range projection of \(A\), and applying this to \(A^*\) and taking the complement gives the kernel projection.
The rank-zero case is immediate.
Now [C1985 (6)](../claims/Yin_C_A1985_v1.md#integer-rank-kernels-and-transfer) gives (4) by adjoining a matrix of opposite residue and clearing rational expressions with square pivots.
Conversely a rational kernel projection supplies that residue by its own rank.
For a rational numerical rank the negative residue is a nonnegative multiple of the rank residue.
The [rational comparison proof of C2009](../claims/Yin_C_A2009_v1.md#comparison-of-rational-matrices) also applies by taking adjoints in (3) at \(d=1\).
In particular \(\operatorname{rk}(X W \pi_{\ker C})=\min(\operatorname{rk}X,\nu C)\) for some rational \(W\) for each pair of rational matrices \(X,C\), without assuming rationality of the displayed projection.

### Lifting a nontrivial kernel of the outer action

Under (5) let \(\pi:G\rightarrow Q\) be the quotient and put \(J=\pi^{-1}(Q_1)\), \(H=\pi^{-1}(Q_2)\).
Interchange the factors if needed so that \(|Q_2|\ge3\).
Then \(G=J*_N H\).
Indeed the natural map of the amalgam onto \(G\) is surjective since its image contains \(N\) and maps onto \(Q\).
A reduced expression outside \(N\) projects to a nonempty reduced word in \(Q_1*Q_2\), and the map is injective on \(N\).

Let \(W=\ker(Q\rightarrow\operatorname{Out}(N))\ne1\).
We need a word in \(W\) beginning and ending on the \(Q_2\) side.
If some nonidentity word in \(W\) has both ends on that side, take it.
If both ends lie on the \(Q_1\) side, conjugate by any nonidentity element of \(Q_2\).
In the remaining case use the word or its inverse to begin in \(Q_1\) and end with \(h\in Q_2\setminus\{1\}\).
Conjugating by \(h'\in Q_2\setminus\{1,h\}\) joins \(h\) with \(h'^{-1}\) into a nonidentity syllable, as required.
All conjugations preserve \(W\) by normality.
Call the word obtained \(w\).
Conjugating \(w\) by any nonidentity element of \(Q_1\) gives another word of \(W\), now beginning and ending in \(Q_1\).

Lift both words to \(G\) syllable by syllable.
For each lift \(v\), conjugation on \(N\) is inner, implemented by some \(n_v\in N\).
Thus \(n_v^{-1}v\) centralizes \(N\), with the very same projected word and the same two end sides.
This gives \(b,a\) respectively for the second setting with \(K=N\).
Taking the empty list of conjugates gives the required inclusion, proving the transfer.

### A nonsplit extension with a noncentral abelian normal subgroup

Let \(\Lambda\) be any finitely generated torsion-free group.
Use the integral Heisenberg group \(T\) of upper unitriangular three-by-three matrices over \(\mathbb Z\).
Put \(x=I+e_{12}\), \(y=I+e_{23}\) and \(z=xyx^{-1}y^{-1}=I+e_{13}\), where \(e_{ij}\) are the matrix units.
The map to the first superdiagonal is onto \(\mathbb Z^2\) with central kernel \(\langle z\rangle\simeq\mathbb Z\), so \(T\) is torsion-free.
Set
\[
  N=\langle z\rangle\times\langle z'\rangle\simeq\mathbb Z^2,\qquad
  J=T\times\langle z'\rangle\times\Lambda,\qquad
  H=N\rtimes F(u,v),\qquad G=J*_N H .
\]
On \(N\) in the indicated basis let \(u,v\) act respectively by
\[
                 U=\begin{pmatrix}1&1\\0&1\end{pmatrix},\qquad
                 V=\begin{pmatrix}1&0\\1&1\end{pmatrix}.
\]
The two embeddings of \(N\) are the given inclusions.
This subgroup is normal in \(G\), since both vertex groups normalize it.
The quotient is
\[
                     Q=(\mathbb Z^2\times\Lambda)*F(u,v)
\]
by the presentation, and its entire first factor acts trivially on \(N\).
The group \(G\) is finitely generated and torsion-free by projection to \(Q\) and the free product normal form.
The extension admits no section over any finite-index subgroup of \(Q\).
Such a subgroup contains positive powers \(\pi(x)^i,\pi(y)^j\), which commute.
Every pair of lifts of those powers has commutator \(z^{ij}\ne1\), since all lifts differ from \(x^i,y^j\) by elements of \(N\) central in \(J\).

Condition (2) holds with \(B=\{1\}\) because a nonzero Laurent polynomial vanishes on a Haar null set of the two-torus, by one-variable root counting and Fubini.

For (1), partition \(\mathbb Z^2\setminus\{0\}\) into \(C=\{(x,y):|x|\ge |y|\}\) and its complement \(D\) there.
The two images \(V^{\pm3} C\) are disjoint subsets of \(D\), by the two resulting ranges of \(y/x\).
Likewise \(U^{\pm3}D\) are disjoint subsets of \(C\).
For a unit vector on this set, let \(\mu\) be its squared modulus distribution and \(\delta\) its largest displacement by \(u^{\pm3},v^{\pm3}\).
Each of these elements changes the mass of any set by at most \(2\delta\), by the difference of the squared norms of restrictions.
Thus \(2\mu(C)-4\delta\le\mu(D)\) and \(2\mu(D)-4\delta\le\mu(C)\), whence \(\delta\ge1/8\).
This gives (1) for the stated action.
By contrast a single shear fixes nonzero vectors on its invariant axis and would give no such bound.
The transfer gives (3) and (4) for \(G\) independently of \(\Lambda\).

#### Why the earlier splittings do not apply

We give details to separate this application from the free product and direct product results, even after passage to finite index.
Use the [coset trees of amalgams as in C377 v4](../claims/Yin_C_A0377_v4.md#the-specified-finite-index-kernel-is-free-of-finite-rank) and the [axis calculation of C424](../claims/Yin_C_A0424_v1.md#grouping-the-denominators).
A proper amalgam with an index at least three has a minimal tree which is not a line.
Indeed each edge is on the axis of a conjugate of a cyclically reduced two-syllable word, by following its successive reduced powers, and every invariant subtree contains each such axis by taking paths between iterates.
This also proves minimality for any finite-index subgroup by taking powers.

Every finite-index subgroup \(G'\le G\) has the normal subgroup \(N'=G'\cap N\) of finite index in \(\mathbb Z^2\).
In any minimal tree action without inversions on a tree other than a line, \(N'\) acts trivially.
If one of its elements translated, every other translation in \(N'\) would have the same axis by commutation, giving an invariant line by normality.
Otherwise the two commuting generators have a common fixed vertex by projecting a fixed vertex of one to the fixed subtree of the other.
Their common fixed subtree is invariant under \(G'\), hence the whole tree.
Thus \(G'\) cannot even be isomorphic to a finite-index subgroup of a group with either splitting of C2010 or C2017 under the earlier trivial-intersection assumptions.
The action kernel on the full tree lies in every conjugate of the edge group, hence would be trivial.
The same reasoning excludes nontrivial free products other than the infinite dihedral group, which is virtually cyclic and cannot contain a copy of \(\mathbb Z^2\).

Nor can \(G'\) split as a product of two nontrivial groups.
Its image \(Q'\) has finite index in \(Q=(\mathbb Z^2\times\Lambda)*F(u,v)\).
On this free product tree the edge stabilizers are trivial, and \(Q'\) acts minimally.
Every nontrivial normal subgroup of \(Q'\) has trivial centralizer in \(Q'\).
Indeed a nonidentity element fixing a vertex fixes a unique one, so centralizing all its conjugates forces fixation of at least two distinct vertices.
If a normal subgroup contains a translation, a nonidentity element of its centralizer would have to translate on that axis since it cannot fix an edge.
It would then have that same axis for every conjugate translation, contradicting minimality on a tree other than a line.
Consequently in a product decomposition of \(G'\) one of the factors maps trivially to \(Q'\).
It lies in \(N'\) and commutes with the other factor, hence is central since \(N'\) is abelian.
But \(Q'\) contains positive powers of both \(u\) and \(v\), whose common fixed subgroup in \(N\) is zero.
This also excludes commensurability with the products in C2009 having two infinite factors, since a finite-index subgroup in a direct product contains the product of its intersections with the factors as a finite-index subgroup.
A finite second factor would give commensurability with a free product already excluded.

The argument obtains actual projections in the original group.
It gives no sign change for arbitrary irrational residues and uses no assertion about equality of the two closures on \(\Lambda\).

## Current assessment

[Selected decision](#decision-reviewed-normalizer-comparison)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T05:58 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact comparison (3), kernel criterion (4), transfer (5), the example and the obstructions to the earlier splittings. |
| argument | [Argument](#argument) | All parts including (6)–(8), the size of the exceptional set in rank interpolation, the lifted words and the tree actions. |
| dependency | [C2009](Yin_C_A2009_v1.md#decision-reviewed-direct-comparison) | Expansion of conditional supports, scalar conjugation using one inverse and comparison of rational matrices. |
| dependency | [C2010](Yin_C_A2010_v1.md#decision-reviewed-centralizer-comparison) | Powers of a commuting stable letter, upper rank bound, disjoint sites and determinant-preserving path. |
| dependency | [C2017](Yin_C_A2017_v1.md#decision-reviewed-amalgam-conjugation) | Choice of the embedded subgroup and commutator path in an amalgam, including the upper rank bound without an intersection assumption. |
| dependency | [C1985](Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Rational realizations, integer-rank kernels, the negative residue test and the finite-rank equation. |
| dependency | [C981](Yin_C_A0981_v1.md#decision-reviewed-incidence) | Single loop variation over an edge algebra with a centered symmetry. |
| dependency | [C976](Yin_C_A0976_v1.md#decision-reviewed-free-factor-rank) | Vanishing of the derivative between kernel and cokernel at constant rank. |
| dependency | [C134](Yin_C_A0134_v1.md#decision-coamenable-annihilators) | Traced compression to finitely many cosets. |
| dependency | [C377 v3](Yin_C_A0377_v3.md#decision-reviewed-compatible-hnn) | Normal forms for amalgams and torsion control. |
| dependency | [C22](Yin_C_A0022_v1.md#decision-exposed-coefficients) | Simultaneous generic rank outside a countable exceptional set for polynomial and linearized paths. |
| dependency | [C377 v4](Yin_C_A0377_v4.md#decision-reviewed-compatible-finite-graphs) | Coset tree and edge stabilizers in the application. |
| dependency | [C424](Yin_C_A0424_v1.md#decision-reviewed-formal-vertex-localization) | Axes of tree translations and their behavior under commutation. |

### Decision reviewed-normalizer-comparison

| Field | Value |
| --- | --- |
| date | 2026-12-27T06:04 |
| status | proved |
| reason | I accept the comparison, the kernel and transfer conclusions and the nonsplit example after R1999. No decision on arbitrary opposite residues follows from these comparison results. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact comparison (3), kernel criterion (4), transfer (5), the example and the obstructions to the earlier splittings. |
| argument | [Argument](#argument) | All parts including (6)–(8), the size of the exceptional set in rank interpolation, the lifted words and the tree actions. |
| dependency | [C2009](Yin_C_A2009_v1.md#decision-reviewed-direct-comparison) | Expansion of conditional supports, scalar conjugation using one inverse and comparison of rational matrices. |
| dependency | [C2010](Yin_C_A2010_v1.md#decision-reviewed-centralizer-comparison) | Powers of a commuting stable letter, upper rank bound, disjoint sites and determinant-preserving path. |
| dependency | [C2017](Yin_C_A2017_v1.md#decision-reviewed-amalgam-conjugation) | Choice of the embedded subgroup and commutator path in an amalgam, including the upper rank bound without an intersection assumption. |
| dependency | [C1985](Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Rational realizations, integer-rank kernels, the negative residue test and the finite-rank equation. |
| dependency | [C981](Yin_C_A0981_v1.md#decision-reviewed-incidence) | Single loop variation over an edge algebra with a centered symmetry. |
| dependency | [C976](Yin_C_A0976_v1.md#decision-reviewed-free-factor-rank) | Vanishing of the derivative between kernel and cokernel at constant rank. |
| dependency | [C134](Yin_C_A0134_v1.md#decision-coamenable-annihilators) | Traced compression to finitely many cosets. |
| dependency | [C377 v3](Yin_C_A0377_v3.md#decision-reviewed-compatible-hnn) | Normal forms for amalgams and torsion control. |
| dependency | [C22](Yin_C_A0022_v1.md#decision-exposed-coefficients) | Simultaneous generic rank outside a countable exceptional set for polynomial and linearized paths. |
| dependency | [C377 v4](Yin_C_A0377_v4.md#decision-reviewed-compatible-finite-graphs) | Coset tree and edge stabilizers in the application. |
| dependency | [C424](Yin_C_A0424_v1.md#decision-reviewed-formal-vertex-localization) | Axes of tree translations and their behavior under commutation. |
| review | [R1999](../audits/reviews/Yin_R_A1999_v1.md#finding) | Independent verification of the full statement and argument, including the two embeddings, the action and all direct dependencies. |
