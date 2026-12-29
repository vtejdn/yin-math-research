---
author: Yin
---

# Two independent ordered directions on generating pairs of universal torsion-free groups

I obtained this construction for Yin on 29 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).
One can have both cocycles of [C2250](Yin_C_A2250_v1.md#comparing-the-extreme-matrices) on a generating pair even when the group has no nontrivial linear images in any finite dimension.
The construction preserves enough rank information to give tests for [A0004](../tasks/Yin_T_A0004_v2.md#contract), [A0001](../tasks/Yin_T_A0001_v1.md#contract) and [A0003](../tasks/Yin_T_A0003_v3.md#contract).

## Statement

### Two generators

Every countable torsion-free group \(Q\) embeds in a torsion-free group \(G=\langle g,h\rangle\) with the following simultaneous properties.

1. Every homomorphism \(G\to\mathrm{GL}_m(F)\) for any field \(F\) and positive integer \(m\) is trivial.
2. There is a real Hilbert space, an orthogonal representation \(\pi\) of \(G\) and a cocycle \(z\) with
   \[
        z(xy)=z(x)+\pi(x)z(y),\qquad z(g)=0,\qquad
                          0\ne z(h)=\pi(h)z(h).                       \tag{1}
   \]
   There is another such choice with \(g,h\) interchanged.
   Thus the matrix comparisons of [C2250 (2)–(3)](Yin_C_A2250_v1.md#ordered-products-of-letters) apply in both orders.
   In particular, with regular group trace \(\tau\) counting zero in the logarithmic integral,
   \[
        \tau\log\left|\alpha(2-g-g^{-1})+\beta(2-h-h^{-1})\right|
                 \ \ge\ \log\max(|\alpha|,|\beta|)
                               \qquad(\alpha,\beta\in\mathbb C).       \tag{2}
   \]
3. For each group \(K\) let \(U_K\) be the algebra of affiliated operators of the group von Neumann algebra, \(D_K,R_K\) the division and star-regular closures of \(\mathbb CK\) there.
   Call matrices over \(D_K\) rational on \(K\).
   Let \(\mathcal S_K\subseteq\mathbb R/\mathbb Z\) be the additive monoid of residues \([\operatorname{rk}L]\) for all finite matrices over \(\mathbb CK\), with summed traces on the diagonals.
   The filtrations of [C417](Yin_C_A0417_v1.md#comparing-two-projection-lattices) agree for \(Q\le G\), and
   \[
   \begin{split}
         \mathcal S_G&=\mathcal S_Q,\qquad
         R_G\cap U_Q=R_Q,\qquad D_G\cap U_Q=D_{Q*\mathbb Z}\cap U_Q,\\
         L^\dagger\text{ rational on } G
           &\ \Longleftrightarrow\ \pi_{\ker L}\text{ rational on } G
            \ \Longleftrightarrow\ [-\operatorname{rk}L]\in\mathcal S_Q
                               \qquad(L\text{ rational on }G).
   \end{split}                                                       \tag{3}
   \]
   Here \(L^\dagger\) is the inverse between supports extended by zero.
   In particular \(D_G=R_G\) exactly when \(\mathcal S_Q\) is a group.
4. For a finite ordered marking generating \(Q\), the construction preserves finite or recursive presentability.
   The marked elements have fixed words in \(g,h\) depending only on the length of the marking.

### Universal tests

One can take a **single finitely presented** \(G\) of this kind for the following two tests together.

* Complex regular ranks are integral on all finitely presented torsion-free groups if and only if they are integral on \(G\).
* For every integral square word matrix \(Y\) on \(r\) letters, the infimum of \(\mathcal P(Y)\) over all \(r\)-tuples on all torsion-free groups equals its infimum over all \(r\)-tuples on \(G\).
  Here \(\mathcal P\) omits zero as in A0006.
  No attainment is asserted.

For individual finiteness in torsion-free A0006 one may test **all** the constructed groups on finite markings, also if injectivity is imposed.
Universal integrality in A0001 is equivalent to \(D_G=R_G\) on all those groups, or even on one further fixed such group, by the test below.
The latter two assertions are also equivalent to universal complete deletion in A0003.
There is no finite presentation assertion for that further group.
These tests allow arbitrary words in the two generators.
In particular (2) only covers a special family of elements on the resulting groups.

## Argument

### Passing to a double

Suppose a countable group \(J\) satisfies the kernel criterion in the second line of (3) with its own monoid.
Suppose \(H\le J\) has integral complex ranks and the filtrations agree for this inclusion.
Then \(W=J*_H J\) has the same monoid and satisfies the same criterion, with
\[
             R_W\cap U_J=R_J,\qquad D_W\cap U_J=D_J                  \tag{4}
\]
on either vertex, and the filtrations agree there.

Here is the change to [C2095 v2, passing one edge](Yin_C_A2095_v2.md#passing-one-edge) when **neither** vertex is assumed to have integral ranks.
As in that argument, [C1985](Yin_C_A1985_v1.md#linear-operations-and-rank-arithmetic) gives the same rank residues for rational and group-ring matrices by Schur realization.
Rationality of the kernel projection is equivalent to that of the relative inverse by the Gram formula, and implies availability of the negative residue by taking the projection rank.
The edge has \(D_H=R_H\) a division ring, closed in rank.
By [C417, parts 1–2](Yin_C_A0417_v1.md#conclusions) we have the asserted agreement, and supports of edge expectations of projections over \(R_W\) are over \(D_H\).
This gives the regular intersection by [C158 v2](Yin_C_A0158_v2.md#statement).

For a group-ring matrix \(M\) over \(W\) split words by new variables and identity pivots, then write the equation with coefficient \(Z_1+Z_2\) as the stack of \(L_1=[Z_1,-I]\) and \(L_2=[Z_2,I]\) over the respective vertices.
Let \(p\) be the kernel projection of the stack and \(P=s(\mathbb E_H p)\) the support of its entrywise edge expectation.
Then \(p\le P\), and \(P\) has entries in \(D_H\) and integer trace.
By [C398 (6)](Yin_C_A0398_v1.md#factoring-a-matrix-across-a-cut), with \(b_0\) the total number of identity pivots and \(\mathrm t\) the summed trace,
\[
           \operatorname{rk}M+b_0=\mathrm t(1-P)
                   +\operatorname{rk}(L_1P)+\operatorname{rk}(L_2P).
\]
Each of the last two residues \(r_1,r_2\) belongs to \(\mathcal S_J\).
Thus the monoids agree by addition and subgroup inclusion.
If \(-[\operatorname{rk}M]\) belongs to this monoid, adding \(r_2\) gives \(-r_1\) and adding \(r_1\) gives \(-r_2\).
Consequently \(e_i=P-\operatorname{lp}((L_iP)^*)\) is rational on its own vertex for each \(i\), with \(\operatorname{lp}\) denoting range projection.
These projections have meet \(p\) and join \(P\) by the displayed rank identity and the dimension formula.
For \(V_0=[e_1,e_2]\) the rational projection
\[
   \operatorname{diag}(e_1,e_2)-V_0^*(e_1+e_2+I-P)^{-1}V_0
\]
is the projection onto \(\{(x,-x):px=x\}\), since the subtracted term is the initial projection of \(V_0\).
Its first diagonal block is \(p/2\).
Undoing the identity pivots and invertible operations gives the claim for \(M\), then Schur realization gives it for rational matrices by the same C1985 invariances.

For \(y\in D_W\cap U_J\) on the first vertex, write \(y=\alpha L^{-1}\beta\) with constant selectors and an affiliated unit \(L\) over the group ring of \(W\).
Apply the argument to \(Lz=\beta x,\ v=\alpha z\), with scalar coordinates \(x,v\).
The system has nullity one, so \(e_1\) is rational on the first vertex.
By [C158 v2 (7)](Yin_C_A0158_v2.md#one-cut-between-free-subalgebras) it is the support of the expectation of \(p\) on that vertex.
For the coordinate selector \(F\) of \(x,v\), [C158 v2 (4)](Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems) gives
\[
               \operatorname{lp}(F e_1)=s\big(\mathbb E_J(\operatorname{lp}(Fp))\big)
                                          =\operatorname{lp}(Fp)
\]
since the graph projection of \(y\) is already over that vertex.
Now \(F e_1\) has rank one, hence rational range projection there by the criterion on \(J\).
Its first column as a graph projection is \((1,y)^{\mathsf T}(1+y^*y)^{-1}\), recovering \(y\) by right division.
This proves (4).

### A pair before doubling

First give \(Q\) a finite ordered marking \(q_1,\ldots,q_n\).
We adapt [the two lists of C561](Yin_C_A0561_v1.md#the-two-lists).
Use
\[
 P=\langle j,s,x\mid sjs^{-1}=j^2,\ xj^2x^{-1}=j^2\rangle,\qquad
                   c=xjx^{-1}j^{-1}
\]
and a primed copy \(P'\) with \(c'\).
By [C561 (3)](Yin_C_A0561_v1.md#an-infinite-order-element-killed-by-linear-representations) these groups are torsion-free, \(c,c'\) have infinite order and both vanish in every finite-dimensional linear representation.
Indeed the matrices representing \(j,j^2\) have nested centralizer spaces of equal dimension.
Let \(T\) be free on \(t_1,\ldots,t_n\), and set
\[
 A_0=P*\langle a\rangle,\qquad A=(P*T*Q)*\langle a\rangle,\qquad
 B=P'*\langle b\rangle
\]
using infinite cyclic factors.
Put \(d=20+6n,\ M=8d,\ (p_1,p_2,p_3)=(j,s,x)\).
Identify the two columns in the following table, row by row.
\[
\begin{array}{c|c|c}
       A & B & \text{indices}\\ \hline
       a^M & c' &\\
       c & b^M &\\
       a^4 c a^{-3} & b^d c' b^{-d} &\\
       a^d c a^{-d} & b^4 c' b^{-3} &\\
       a^{kd}p_{k-1}a^{-kd} & b^{kd}c'b^{-kd} & 2\le k\le4\\
       a^{kd}ca^{-kd} & b^{kd}p'_{k-4}b^{-kd} & 5\le k\le7\\ \hline
       a^i w_l a^{-i} & b^i c' b^{-i} & i=8+3l,\quad 0\le l<2n
\end{array}                                                         \tag{5}
\]
Here \(w_{2j_0-2}=t_{j_0}\) and \(w_{2j_0-1}=q_{j_0}t_{j_0}\) for \(1\le j_0\le n\).
Write \(C\) for the group freely generated by the rows and \(C_0\) for the free factor obtained by omitting the last family.
A bar will denote the construction with the same marking length and **all** \(q_{j_0}=1\), keeping the \(t_{j_0}\).

Each column freely generates its image even in the barred construction.
For example in \(A\), call a factor \(a^i z a^{-k}\) with \(z\in P*T*Q\) a piece with ends \(i,k\).
Except for the pure power, the column uses loops with \(i=k\) and a single piece with ends \(4,3\).
The sets of ends are disjoint modulo \(M\) across different rows of this column.
After collecting consecutive powers of the same loop in a freely reduced word and collecting pure powers, two successive pieces are separated by a nonzero power of \(a\).
Indeed disappearance would require matching ends with no intervening pure power, forcing either a collected loop run or adjacent inverse pieces.
The labels of collected runs are nontrivial since all labels have infinite order.
This is free product normal form, up to possible absence of an outer power.
The check in \(B\) is the same.
Every occurrence of a collected last-family run on the left has nonzero exponent in a \(t_{j_0}\) in that syllable, also after passing to \(\bar A\).
Consequently \(C\cap A_0=C_0\) and \(\bar C\cap A_0=C_0\), identifying the lists on their common rows.

Set \(V=A*_C B\).
Here and below we use the [amalgam normal form](Yin_C_A0377_v3.md#normal-form-source) and the [tree action](Yin_C_A0377_v5.md#the-algebraic-finite-graph-interfaces-and-their-applicability).
Each amalgam is torsion-free since finite subgroups fix a vertex in the tree.
The pair \(a,b\) generates \(V\).
Indeed \(c,c'\) are the indicated pure powers, so the \(kd\) rows give all \(p_i,p'_i\), and the last rows give both \(t_{j_0}\) and \(q_{j_0}t_{j_0}\).
In a finite-dimensional linear representation the two unequal-end rows now give \(a=b=1\).

The groups \(B,\bar A,P*T*\langle a\rangle,\bar V\) belong to the class \(\mathcal A\) of [C417 (6)](Yin_C_A0417_v1.md#conclusions) by successive graphs with earlier vertices, starting with cyclic groups.
They have integral complex ranks, by [the filtration argument in C561](Yin_C_A0561_v1.md#the-subgroup-filtrations) and C417 (5) for the extra free factors and the free edge.
The map \(A\to\bar A\) has kernel meeting \(C\) trivially, so C417 (6) gives equality of the filtrations there, and the other incidence has equality since \(B\) belongs to that class.
As in [C2095 v2 (4)](Yin_C_A2095_v2.md#passing-one-edge), the first vertex is a free product of \(Q\) with a nontrivial integral supplement.
[C1985 (3)–(4) and the intersection criterion](Yin_C_A1985_v1.md#the-intersection) give the monoid and kernel criterion on \(A\) and \(D_A\cap U_Q=D_{Q*\mathbb Z}\cap U_Q\), since the supplement and \(\mathbb Z\) have identical monoids.
For trivial \(Q\) these conclusions follow directly from integrality.
The regular intersection follows from C158 v2.
Thus the one-edge result with integral second vertex gives (3) for \(V\).
We have agreement of filtrations for \(Q\le A\le V\) by C417, part 2.
All these agreements compose by equality almost everywhere on each projection.

### The two subgroups

In \(V\) take
\[
 T_B=\langle B,a^{-1}Ba,a^d\rangle,\qquad
 T_A=\langle A_0,b^{-1}A_0 b,b^d\rangle .
\]
We need
\[
 \begin{gathered}
     a\notin T_B,\qquad b\notin T_A,\\
     T_B\simeq\bar T_B,\quad T_A\simeq\bar T_A,\qquad
              T_A\cap T_B\simeq\bar T_A\cap\bar T_B                 \tag{6}
 \end{gathered}
\]
by the natural map \(V\to\bar V\), including surjectivity on the last intersection.
Use first the subgroups
\[
 K_A=\langle a^d,C,a^{-1}Ca\rangle\le A,\qquad
 K_B=\langle b^d,C_0,b^{-1}C_0 b\rangle\le B .
\]

In \(K_A\) take ends now modulo \(d\), since multiplication on either side by powers of \(a^d\) allows any representatives.
The old loops at multiples of \(d\) and their shifts give loops at \(0,-1\) with labels in \(P\).
The two unequal-end pieces are \(4\to3,\ 3\to2\) with label \(c\), together with their inverses.
The last family adds loops at \(i,i-1\) with labels powers of \(w_l\).
All these latter positions are distinct and avoid \(0,-1,2,3,4\) modulo \(d\).
In \(K_B\) there is the same description using \(b,P',c'\), without any last-family loops.

For precision, expand any word in these generators, taking intervening multiples of \(d\) into account.
Whenever two successive labels have intervening exponent zero, their adjoining ends agree modulo \(d\).
Then loops at one position combine, or two paths on \(\{2,3,4\}\) concatenate.
A path from residue \(i\) to \(k\) on this latter set has label \(c^{i-k}\), using representatives \(2,3,4\).
The parallel formula on the other side uses \(c'\).
A trivial label can only occur with equal end residues, so deletion leaves just a multiple of \(d\) at that place.
Iterating gives either a pure multiple of \(d\) or a free product reduced expression with one nonidentity syllable for each remaining piece.
Conversely all allowed combined pieces occur, since the paths are built from the two steps and the loops at \(0,-1\) include generators of \(P\) or \(P'\).
In particular \(a\notin K_A,\ b\notin K_B\), and the surviving syllables on the left stay nontrivial under projection.
The last-family syllables still involve \(T\).
Thus
\[
       K_A\simeq\bar K_A,\qquad K_A\cap A_0=\bar K_A\cap A_0 .         \tag{7}
\]
For the second assertion one can read the entire reduced expression in the common old pieces once the last-family syllables are absent.

For \(y\in C\) written in the right column and \(\epsilon,\eta\in\{0,1\}\) we claim
\[
           b^{-\epsilon} y b^\eta\in K_B
              \quad\Longleftrightarrow\quad
                    \epsilon=\eta,\quad y\in C_0 .                   \tag{8}
\]
The reverse follows from the generators.
For a pure power \(b^{mM}\) this follows by reduction modulo \(d\).
Otherwise read the free product normal form of the right column as above, one syllable per collected loop run or individual unequal-end step.
The first starting residue read from the initial power of \(b\) has shifted by \(-\epsilon\).
In an expression for \(K_B\) the starting residue and actual \(P'\) syllable uniquely determine the terminal residue.
At a loop it stays fixed, and on \(\{2,3,4\}\) it is determined by the exponent of \(c'\), of infinite order.
For every old piece the corresponding shift of both ends by \(-\epsilon\) is allowed, so this must be the terminal residue until a last-family label occurs.
The intervening exponent of \(b\) propagates exactly the same shift to the next start.
A last-family loop would now have a forbidden starting residue \(i\) or \(i-1\).
Thus there is none, and the final power of \(b\) forces \(\eta=\epsilon\).
This proves (8).
On the left, \(a^{-\epsilon}y a^\eta\in K_A\) for \(y\in C\) holds exactly when \(\epsilon=\eta\), since both conjugates are included and \(a\notin K_A\).
These arguments hold in the barred groups too.

Write words of \(T_A\) as
\[
 k_0 b^{-\epsilon_1}d_1b^{\epsilon_1} k_1\cdots
           b^{-\epsilon_m}d_m b^{\epsilon_m} k_m ,
        \qquad k_i\in K_B,\quad d_i\in A_0,\quad\epsilon_i\in\{0,1\}.
\]
Absorb terms with \(d_i\in C_0\) in the \(K_B\) factors.
If \(b^{\epsilon_i} k_i b^{-\epsilon_{i+1}}\in C\) at an internal position, (8) gives equal shifts and membership of this intervening element in \(C_0\).
Combine the two adjacent \(A_0\) letters through that element.
Each move decreases \(m\).
The resulting expression when \(m>0\) is reduced in the amalgam, allowing outer factors in \(C\).
It stays reduced in \(\bar V\) since \(A_0\cap\bar C=C_0\) and the edge in \(B\) is unchanged.
Hence \(T_A\cap B=K_B\), \(b\notin T_A\) and \(T_A\to\bar T_A\) is injective.
Moreover these words can be read with **all** their \(A\) factors in \(A_0\).

For \(T_B\) use the identical reduction with \(K_A,a,B,C\) replacing \(K_B,b,A_0,C_0\).
An internal term \(a^\epsilon k a^{-\eta}\), \(k\in K_A\), outside \(C\) stays outside \(\bar C\).
Otherwise the barred left-column test forces \(\epsilon=\eta\), and \(\bar k\) belongs to \(a^{-\epsilon}\bar C a^\epsilon\).
By (7) the corresponding lift in \(a^{-\epsilon} C a^\epsilon\) must be \(k\), a contradiction.
This proves \(T_B\cap A=K_A\), \(a\notin T_B\) and injectivity on \(T_B\).

Finally a reduced expression \(u_0 y_1 u_1\cdots y_m u_m\) with \(y_i\in B\setminus C,\ u_i\in A\), allowing outer factors in \(C\), belongs to \(T_B\) precisely if
\[
        a^{-\epsilon_i}u_i a^{\epsilon_{i+1}}\in K_A
           \quad(0\le i\le m),\qquad \epsilon_0=\epsilon_{m+1}=0       \tag{9}
\]
for some \(\epsilon_1,\ldots,\epsilon_m\in\{0,1\}\).
Sufficiency follows by inserting the powers at the \(B\) factors.
For necessity compare with a reduced expression from the preceding reduction.
Two reduced expressions of this form differ only by transferring \(C\) factors at the junctions, by amalgam normal form.
Equivalently, on multiplying the inverse of one by the other, cancellation must begin with a pair whose product lies in the edge, and one repeats after transferring that element.
Such transfers on either side of \(u_i\) only multiply the tested element on that side by an element of \(a^{-\epsilon} C a^\epsilon\) with the corresponding shift, hence preserve the test.
For \(m=0\) use \(T_B\cap A=K_A\).
In applying (9) to the reduced \(T_A\) expression, an outer \(B\) term in \(C\) would have to be in \(C_0\) by (8) with one shift zero, so it too is absorbed within \(A_0\).
Thus the same reduced word with the same \(u_i\in A_0\) serves before and after projection, including the case of just a \(K_B\) term.
By (7) every test in (9) agrees.
This proves the last assertion of (6), since every barred \(T_A\) word lifts to such a word.

### Two successive doubles

Form
\[
       J=V^{(1)}*_{T_B}V^{(2)},\qquad
       H=\langle T_A^{(1)},T_A^{(2)}\rangle\le J,\qquad
       G=J^{(1)}*_H J^{(2)} .
\]
Keep the first vertex at each step as the given subgroup.
Use \(a_1=a,a_2\) for the two copies of \(a\) in \(J\), where \(b\) is common.
Put \(u=a_2 a_1^{-1}\).
The fold \(J\to V\) maps \(H\) onto \(T_A\), so \(b\notin H\).
Moreover \(H\) embeds in \(\bar J\).
Indeed a reduced word alternating between the two \(T_A\)'s outside their intersection with \(T_B\) stays reduced after projection by (6).
A word in the intersection alone also survives if nonidentity.

Now \(T_B\) embeds in \(\bar V\), so has integral ranks, and the incidence in \(V\) has equality of filtrations by C417 (6).
This also holds for \(\bar T_B\le\bar V\), hence \(\bar J\) belongs to \(\mathcal A\) and has integral ranks by C417 (5).
Consequently \(H\) has integral ranks and equality of filtrations in \(J\) by the same quotient argument.
Applying (4) and the double criterion twice proves all assertions in (3) and equality of filtrations for the finite marking.
The equivalence for \(D_G=R_G\) follows since rational ranks have residues in \(\mathcal S_G\) and a division closure closed under all relative inverses is regular.
The converse uses the kernel projections.
The two doubling subgroups are finitely generated by the displayed lists, so giving the identifications on generators suffices to preserve either kind of presentation.
Every finite-dimensional linear representation of \(G\) is trivial by restriction to all four copies of \(V\).

Write \(b_1=b,b_2\) for the copies of \(b\) in the second double, and \(v=b_2 b_1^{-1}\).
The elements \(a,u\) are common there.
In any double, \(t_2t_1^{-1}\) commutes with \(k\) whenever both \(k\) and \(t^{-1}kt\) lie in the doubling subgroup, by conjugating back in the second copy.
Thus \(u\) commutes with \(b,a^d\), and \(v\) commutes with \(a,b^d,u\) since \(H\) contains \(a,b^d,u,b^{-1}a b,b^{-1}u b\).
Take
\[
                               g=v a,\qquad h=u b .                 \tag{10}
\]
To recover the generators of the first vertex, observe that \(u,v\) commute with each other and both commute with \(a^d,b^d\).
For \(2\le k\le4\) the word
\[
                 a^{-kd} b^{kd} a^M b^{-kd} a^{kd}
\]
equals \(p_{k-1}\), which therefore commutes with \(u,v\).
Evaluated at \(g,h\) it gives \(v^M p_{k-1}\).
The exchanged word for \(5\le k\le7\) gives \(u^M p'_{k-4}\).
Taking the defining commutators recovers \(c,c'\) without extra powers.
The unequal-end rows now give
\[
         (g^4 c g^{-3})(h^d c'h^{-d})^{-1}=v,\qquad
         (h^4 c'h^{-3})(g^d c g^{-d})^{-1}=u .
\]
Thus we recover \(a,b\), all of \(V\), then \(J\) using \(u\), then \(G\) using \(v\).
All recoveries are fixed words depending on \(n\) alone.

### The two affine actions

In \(J\) use the left permutation representation on \(\ell^2(V/T_B;\mathbb R)\) via the fold.
Use translation zero on \(V^{(1)}\), and on \(V^{(2)}\) the cocycle \(x\mapsto\delta_{T_B}-\delta_{xT_B}\).
The affine actions agree on \(T_B\) and thus define an affine action on \(J\).
The translation of \(u\) equals \(\delta_{T_B}-\delta_{aT_B}\ne0\) by (6).
It is fixed by \(b\), since \(b,a^{-1}ba\in T_B\), and the linear action of \(u\) is trivial.
Pull back via the second fold \(G\to J\).
This gives (1), since \(v\) goes to the identity.
Use the same construction at the second double on \(\ell^2(J/H;\mathbb R)\).
Now \(h\) lies in the first copy, and \(v\) has translation \(\delta_H-\delta_{bH}\ne0\) fixed by \(a\) since \(a,b^{-1}a b\in H\).
This gives the exchanged condition.
Both letters have infinite order by their nonzero fixed translations in the respective actions.
Neither action can have finite dimension by the linear representation assertion, since an affine action in finite dimension has a faithful encoding by linear maps in one more dimension.
[C2250 (1)–(4)](Yin_C_A2250_v1.md#the-pencil-and-marker-comparisons) gives the comparisons and (2).

### Countable inputs and the tests

For a countable input first use the numbered embedding in [C2095 v2 (1)](Yin_C_A2095_v2.md#applying-the-two-embeddings) to obtain a two-generator input \(Q_1\).
The filtrations agree along that embedding by C417, part 2 on its free product and HNN steps with the incidences verified there.
Apply the finite construction above.
The monoid and regular intersections compose, and \(D_{Q_1*\mathbb Z}\cap U_{Q_1}=D_{Q_1}\) by [C1985 (3)](Yin_C_A1985_v1.md#the-intersection), since integer-rank kernel projections are rational on \(Q_1\).
Intersecting again with \(U_Q\) gives the remaining assertion of (3).

For the common finitely presented test take \(Q=V_*\) of [C561 (2)](Yin_C_A0561_v1.md#the-two-universal-groups), which contains the [universal group of C413](Yin_C_A0413_v1.md#recursive-torsion-free-quotients-and-two-fixed-words).
Every finitely presented torsion-free input embeds there, and the infimum on \(V_*\) for each fixed template already equals the unrestricted torsion-free infimum.
The two tests follow by inclusion since regular spectral measures of subgroup matrices are unchanged, by decomposition over right cosets.
The same reasoning on the subgroup generated by the support proves the individual test, preserving injectivity.
For the final fixed test take \(Q\) from [C2095 v2 (2)](Yin_C_A2095_v2.md#two-tests-for-the-universal-assertions).
Its monoid is a group exactly under universal integrality, so (3) gives the fixed test.
Conversely universal integrality makes the monoid trivial in every example.
Finally [C2090 (1)](Yin_C_A2090_v1.md#statement) gives the universal deletion equivalence.

## Current assessment

[Selected decision](#decision-reviewed-two-actions)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T05:22 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Embedding, two cocycles, comparisons, closure and presentation assertions and universal tests. |
| argument | [Argument](#argument) | Residues on a double, coding and the two subgroup tests, reconstruction of the generating pair and the applications. |
| dependency | [C2250](Yin_C_A2250_v1.md#decision-reviewed-random-extremes) | Comparisons from the two cocycles. |
| dependency | [C2095 v2](Yin_C_A2095_v2.md#decision-reviewed-numbered-embedding) | One edge with an integral second vertex, numbered embedding and the fixed monoid test. |
| dependency | [C1985](Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Schur and Gram operations, free product ranks, intersections and rational kernels. |
| dependency | [C417](Yin_C_A0417_v1.md#decision-reviewed-rank-filtrations) | Subgroup supports, filtration agreement, quotient and graph assertions. |
| dependency | [C158 v2](Yin_C_A0158_v2.md#decision-reviewed-exact-subgroup-supports) | Regular intersections and support identities for cuts and coordinates. |
| dependency | [C398](Yin_C_A0398_v1.md#decision-reviewed-graph-localization) | Splitting and rank identity (6). |
| dependency | [C561](Yin_C_A0561_v1.md#decision-reviewed-linear-representations) | Auxiliary groups, integral supplements and the template infimum on the fixed group. |
| dependency | [Normal forms](Yin_C_A0377_v3.md#normal-form-source) | Amalgam reductions and embeddings. |
| dependency | [Tree action](Yin_C_A0377_v5.md#the-algebraic-finite-graph-interfaces-and-their-applicability) | Vertex stabilizers and conjugacy of finite subgroups. |
| dependency | [C413](Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | Fixed finitely presented torsion-free group containing all finitely presented torsion-free groups. |
| dependency | [C2090](Yin_C_A2090_v1.md#decision-reviewed-universal-deletion) | Equivalence of the two universal assertions. |

### Decision reviewed-two-actions

| Field | Value |
| --- | --- |
| date | 2026-12-29T05:25 |
| status | proved |
| reason | I accept (1)–(10) after R2218. The two shifted subgroup tests are preserved together on killing the marked input. This permits both doubles with the original monoid, and the two affine actions give the claimed comparisons on a generating pair. The fixed infimum and the individual tests have different scopes. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Embedding, two cocycles, comparisons, closure and presentation assertions and universal tests. |
| argument | [Argument](#argument) | Residues on a double, coding and the two subgroup tests, reconstruction of the generating pair and the applications. |
| dependency | [C2250](Yin_C_A2250_v1.md#decision-reviewed-random-extremes) | Comparisons from the two cocycles. |
| dependency | [C2095 v2](Yin_C_A2095_v2.md#decision-reviewed-numbered-embedding) | One edge with an integral second vertex, numbered embedding and the fixed monoid test. |
| dependency | [C1985](Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Schur and Gram operations, free product ranks, intersections and rational kernels. |
| dependency | [C417](Yin_C_A0417_v1.md#decision-reviewed-rank-filtrations) | Subgroup supports, filtration agreement, quotient and graph assertions. |
| dependency | [C158 v2](Yin_C_A0158_v2.md#decision-reviewed-exact-subgroup-supports) | Regular intersections and support identities for cuts and coordinates. |
| dependency | [C398](Yin_C_A0398_v1.md#decision-reviewed-graph-localization) | Splitting and rank identity (6). |
| dependency | [C561](Yin_C_A0561_v1.md#decision-reviewed-linear-representations) | Auxiliary groups, integral supplements and the template infimum on the fixed group. |
| dependency | [Normal forms](Yin_C_A0377_v3.md#normal-form-source) | Amalgam reductions and embeddings. |
| dependency | [Tree action](Yin_C_A0377_v5.md#the-algebraic-finite-graph-interfaces-and-their-applicability) | Vertex stabilizers and conjugacy of finite subgroups. |
| dependency | [C413](Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | Fixed finitely presented torsion-free group containing all finitely presented torsion-free groups. |
| dependency | [C2090](Yin_C_A2090_v1.md#decision-reviewed-universal-deletion) | Equivalence of the two universal assertions. |
| review | [R2218](../audits/reviews/Yin_R_A2218_v1.md#finding) | Independent inspection of the full construction and tests, including the intersection on the two subgroups, and of the direct dependencies at their uses. |
