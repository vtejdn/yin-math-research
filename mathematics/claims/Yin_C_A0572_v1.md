---
author: Yin
---

# A determinant comparison when the normalizer acting trivially on the jump is cyclic modulo the upper subgroup

The main agent for Yin developed this extension of [C568](Yin_C_A0568_v1.md#statement) on 14 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [S31](../strategies/Yin_S_A0031.md#mechanism).
The [translation action](Yin_C_A0568_v1.md#scope-of-the-action-hypothesis) allows unbounded multiplicities, and [C569](Yin_C_A0569_v1.md#statement) rules out replacing the integer count by a real additive length on the whole category used in the earlier orbit proof.
Here we average multiplicities over a finite cyclic extension and keep the maps between the actual elimination systems.
The [coefficient comparison in C571](Yin_C_A0571_v1.md#statement) then controls these maps even with unbounded multiplicities.

## Statement

Use the extension, order, regular traces and first determinant coefficient in [C568](Yin_C_A0568_v1.md#statement),
\[
         1\longrightarrow K\longrightarrow G
             \xrightarrow{\pi} B\longrightarrow 1,\qquad
                   E=\mathbb C(K),
\]
with \(K\) torsion-free abelian and \(B\) bi-ordered.
For a convex jump \(N_0<H_0\) of \(B\) put
\[
  \Lambda=H_0/N_0\ \subseteq\ \mathbb R,\qquad
  J_0=\{b\in N_B(H_0): b\text{ acts identically on }\Lambda\}.
\]
In the hypothesis of C568, allow **a third alternative** at any jump, independently of the action on \(K\),
\[
                              J_0/H_0\text{ is cyclic}.              \tag{1}
\]
This includes the trivial quotient.
Thus the other alternatives are separation of \(\Lambda\) by integer characters or a common multiple of the finite periods of elements of \(J_0\) acting individually on \(K\).
The three alternatives can be mixed among the jumps, and the same approximation by equivariant torsion-free quotients of \(K\) as in C568 is allowed.
It even suffices to have these hypotheses for the extension restricted to each finitely generated subgroup of \(G\), using its induced quotient and order.

Then for every full square matrix \(A\) over \(E*B\) one has
\[
                              \ell_G(A)\ge\ell_K(c(A)).              \tag{2}
\]
For every rectangular integral group-ring matrix \(T\) of positive rank \(r\) and every full submatrix \(A\) of size \(r\), with the omitted-zero convention and [residue ranks of C567](Yin_C_A0567_v1.md#statement),
\[
          \mathcal P_G(T)\ \ge\ \ell_K(c(A))
                  \ \ge\ \sum_{p\ \mathrm{prime}}(r-r_p(T))\log p
                  \ \ge\ 0 .                                        \tag{3}
\]
The bound \(\mathcal P\ge0\) holds also at rank zero and on finite extensions, with the matrix trace summed over the diagonal.
When applying the proof to a countable group, at a jump treated by (1) it is enough that the subgroup of \(J_0/H_0\) stabilizing each relevant orbit of a simple class be cyclic, as specified in (4).

## Argument

### Multiplicities measured at a fixed cyclic subgroup

First take \(G\) countable and impose the jump conditions on \(K\) itself.
At a jump not requiring (1) use the proof of [C568](Yin_C_A0568_v1.md#division-rings-along-a-jump-of-the-quotient).
Fix one of the other jumps.
Set \(H=\pi^{-1}H_0,\ N=\pi^{-1}N_0,\ J=N_G(H)\) and \(\widehat J_0=\pi^{-1}J_0\).
Use the map \(\chi:H\to\Lambda\) and \(D_U=D_{\mathbb C}(U)\) for subgroup division rings.
By C568 the rings \(D_N,D_H\) exist and all logarithms on their nonzero elements are finite.
Put \(F=D_H\).
For \(L\le\Lambda\) finitely generated put \(H_L=\chi^{-1}L,\ S_L=D_N*L,\ F_L=D_{H_L}\).
We use the [finite lattices of C550](Yin_C_A0550_v1.md#statement) with the hypotheses checked in C568, before the use of any period bound.
In particular we have the additive divisors \(\partial_L\) on \(F_L^\times\), simple classes \(\mathscr P_L\) modulo modules vanishing in all the cyclic localizations, positive widths and nonnegative logarithmic weights.
The latter compute
\[
                d(x)=\ell_H(x)-\ell_H(\operatorname{in}_\chi x)
\]
on \(F^\times=\bigcup_L F_L^\times\), where the initial term is for the ordered degrees in \(\Lambda\).
Induction of simple classes to a larger finite lattice preserves the ratio \(a\) of the logarithmic weight to the width on all factors.
Conjugation \(\beta_j\) by \(j\in J\) divides this ratio by the dilation \(r_j\) of \(\Lambda\).

Fix a simple class \(P\in\mathscr P_L\) with \(a(P)>0\).
The weaker stabilizer assumption announced in the statement is that
\[
                J_{[P]}/H \ \text{is cyclic},\qquad
  J_{[P]}=\{j\in\widehat J_0:\beta_jP\in H\cdot P\},                  \tag{4}
\]
for every such \(L,P\) at the jump.
Here the action is transport of right modules as in C550.
In fact \(\widehat J_0/H\simeq J_0/H_0\), so (1) suffices.
Use the direction of [C551, (6)](Yin_C_A0551_v1.md#an-integer-count-detecting-a-given-class).
Thus choose a primitive \(\psi:L\to\mathbb Z\) where \(P\) survives and extend it rationally to \(\varphi:\Lambda\to\mathbb Q\).
Write
\[
   \phi=\varphi\chi,\quad M=\ker\phi,\quad D'=D_M,\quad\Xi=\phi(H),
                    \qquad T_C=D'*C\quad(C\le\Xi).
\]
For a nonzero cyclic \(C\) this is a skew Laurent polynomial ring with a lift of the positive generator as variable.
For every finitely generated \(L'\supseteq L\) use the maps
\[
                  S_{L'}\to D_{H_{L'}\cap M}*\varphi(L')
                            \to T_{\varphi(L')}.
\]
The first is cyclic localization, the second extension of division coefficients.
Their composite is exact on the modules in question, kills negligible modules and gives finite-dimensional right \(D'\)-spaces by [C568](Yin_C_A0568_v1.md#from-the-count-to-the-logarithm).
Choose a simple constituent \(P^*\) of the image of \(P\) at \(C_0=\varphi(L)=\mathbb Z\).

For every cyclic \(C\) containing \(C_0\) and every finite-dimensional right \(D'\)-space \(Y\) with right \(T_C\)-module structure extending the scalars define
\[
  w_C(Y)=\frac{1}{[C:C_0]}
       \sum_{U\in H\cdot P^*}
          [\operatorname{Res}_{T_{C_0}}Y:U].                        \tag{5}
\]
The orbit consists of distinct isomorphism classes.
The restriction has finite length by finite dimension, so this sum has finite support.
These nonnegative rational weights are additive and invariant under \(H\).
For \(C'\supset C\) cyclic,
\[
                     w_{C'}(Y\otimes_{T_C}T_{C'})=w_C(Y)
\]
because restriction of the induced module back to \(T_C\) is the sum of \([C':C]\) transports of \(Y\) by group lifts.
The same decomposition used for simple modules in [C549](Yin_C_A0549_v1.md#cyclic-stages-and-induction) uses only the homogeneous coset basis and holds for arbitrary modules here.

On \(T_\Xi\setminus\{0\}\) put \(v(p)=w_C(T_C/p T_C)\) at any stage containing \(C_0\) and \(p\).
Every finite set lies in one such stage since \(\Xi\subseteq\mathbb Q\).
Compatibility and the exact sequence for a product in [C549](Yin_C_A0549_v1.md#an-increasing-sequence-of-stages) make this well defined and additive under multiplication.
The same right fractions therefore give a homomorphism
\[
                               v:F^\times\to\mathbb Q ,
\]
zero on \(H\) and \(D'^\times\).
Indeed the finite cyclic stages have common denominators and their fractions generate \(F\).
Reduction by elementary columns over \(T_C\) as in C549 gives
\(v(\operatorname{Det}_F D)=w_C(\operatorname{coker}D)\) for a full square \(D\) there.
Localizing from \(S_{L'}\) and applying (5) gives weights \(v_{L'}\) on \(\mathscr P_{L'}\), compatible with induction and satisfying \(v=v_{L'}\partial_{L'}\) on \(F_{L'}^\times\).
This follows first on principal cyclic quotients, which generate by [C550](Yin_C_A0550_v1.md#generating-all-classes-by-principal-cyclic-quotients).
In particular \(v_L(P)>0\).

### Which classes the weight detects

For \(Q\in\mathscr P_{L'}\) with \(v_{L'}(Q)>0\), we claim
\[
 Q\ \text{is an }H\text{-translate of a constituent of }
                    \operatorname{Ind}_L^{L'}P .                    \tag{6}
\]
In fact set \(C=\varphi(L')\).
Among the simple constituents of the image of \(Q\) at \(T_C\) is one whose restriction to \(T_{C_0}\) contains \(hP^*\) as a composition factor for some \(h\in H\).
Restriction of that simple is semisimple.
To see this take a simple \(T_{C_0}\)-submodule, possible by finite dimension.
Its translates by representatives of \(C/C_0\) are simple submodules for the smaller ring and their sum is invariant under \(T_C\), hence exhausts the simple.
In particular there is an embedding of \(hP^*\) on restriction.
Extending the embedding by module multiplication gives a surjection from the induction of \(hP^*\) onto the simple at \(T_C\).
It is therefore a constituent also in the image of \(\operatorname{Ind}_L^{L'}(hP)\), by exactness of induction and associativity of the extensions of scalars.
Choose a simple class there with this common constituent.

The [finite descent in C551](Yin_C_A0551_v1.md#descent-of-a-common-composition-factor) applies to these two classes at \(L'\), using \(C\) for the common stage.
In detail, in the two finite-dimensional spaces choose flags describing the common factor and an isomorphism on the quotients.
The basis changes, isomorphism and inverses involve finitely many coefficients of \(D'\).
Adjoining the \(\chi\)-degrees in their rational expressions over \(M\) to \(L'\) leaves \(\varphi(L')\) unchanged.
A fixed lift in \(H_{L'}\) of the cyclic generator normalizes the new coefficient ring.
Thus both semilinear invariant flags and the intertwining equations descend to the cyclic localization at the larger finite lattice.
The [common factor criterion of C550](Yin_C_A0550_v1.md#common-factors) gives conjugacy by \(H\).
Induction commutes with the transport by \(h\), proving (6).
In particular \(v_L\) detects precisely \(H\cdot P\) with one common positive value there.
At every larger lattice all detected classes have ratio \(a(P)\).

Put \(J_v=\{j\in\widehat J_0:v\beta_j=v\}\).
Then
\[
                  H\le J_v\le J_{[P]},\qquad [J_{[P]}:J_v]<\infty.  \tag{7}
\]
The first inclusion follows by inner invariance and the second from the support at \(L\), since the principal classes generate the divisor group.
The stabilizer of \(P\) in \(\widehat J_0\) permutes the finite list of constituents of its image at \(C_0\).
The subgroup fixing \(P^*\) preserves (5) at all stages, since \(\widehat J_0\) acts identically on \(\Xi\).
Thus the intersection with \(J_v\) has finite index in the stabilizer of \(P\).
Multiplying by \(H\) proves (7).
In particular \(\Gamma=J_v/H\) is trivial or infinite cyclic by (4) and the quotient order.

For every \(x\in F^\times\),
\[
          v(\beta_j x)\ne0\quad\text{on only finitely many }
                          J_v j\in J_v\backslash J.                 \tag{8}
\]
As in [C551, (8)](Yin_C_A0551_v1.md#only-finitely-many-cosets-can-contribute), the finite signed divisor for \(x\) gives only finitely many possible dilations by comparing ratios with \(a(P)>0\).
At a fixed dilation pass to a common finite lattice containing \(L\) and the transported degrees.
The remaining transports act trivially on degrees.
By (6) only finitely many \(H\)-orbits at this lattice can be detected.
The stabilizer in \(\widehat J_0\) of any such orbit lies in \(J_{[P]}\).
Indeed if \(k\) preserves the orbit, then induction of \(\beta_k P\) has a common constituent with induction of \(hP\) for some \(h\in H\), by (6) and transport.
The common factor criterion gives \(\beta_kP\in H\cdot P\).
For each source class the set of transformations carrying it into that fixed orbit is consequently contained in one orbit of left multiplication by \(J_{[P]}\).
Now (7) proves (8).
This argument allows more than one detected orbit at the larger lattice.

### Positive matrices and their reductions

Invert the nonzero elements of \(T_\Xi\) having \(v=0\) and denote the resulting subring of \(F\) by \(S'\).
The [denominator proof in C549](Yin_C_A0549_v1.md#the-ring-where-zero-counts-are-inverted) through the assertion on finitely generated ideals works with (5).
For a nonzero numerator \(a\) and denominator \(b\) take a common cyclic stage and write \(aT_C\cap bT_C=ar T_C\).
The injection \(T_C/rT_C\to T_C/bT_C\) by multiplication by \(a\) gives \(v(r)=0\) by nonnegativity and additivity of (5).
Thus the right denominator condition holds.
Finitely many right ideal generators in \(S'\) can be replaced by their numerators, since the right denominators are units.
The numerators generate a principal right ideal in a common stage, hence also in \(S'\).
Nonzero elements of \(S'\) have common nonzero right multiples by first removing the denominators.
The right fraction division ring is \(F\).
The ring \(S'\) is invariant under \(J_v\) and contains \(H,D_N\) and \(S=\bigcup_L S_L\).

For every square \(D\) over \(S'\) full over \(F\) one has
\[
           v(\operatorname{Det}_F D)\ge0,\qquad
       v(\operatorname{Det}_F D)=0\ \Longleftrightarrow\
                                      D\text{ is invertible over }S'. \tag{9}
\]
As in C549, clear the right denominators in each column by a common denominator of count zero, and triangularize at a finite cyclic stage.
The diagonal values are nonnegative and their sum can vanish only if they are all zero, in which case every diagonal entry has an inverse in \(S'\).
This proves (9) including the converse by applying the inequality to the inverse.
In particular \(S'\) satisfies the hypotheses of [C571](Yin_C_A0571_v1.md#statement).
This argument does not assert that every right ideal of \(S'\) is principal.

Use the series rings \(R\subseteq\mathcal E\) on \(\Gamma\) over \(S'\subseteq F\), respectively.
If \(\Gamma\ne1\), choose the lift \(u\in J_v\) of its positive generator and representatives \(u^i\), giving precisely the skew series of C571 for conjugation by \(u\).
If \(\Gamma=1\) take the constant case there.
On the ordered set \(\Omega=G/H=B/H_0\) take \(W\) to be the series with well-ordered set of occupied sites and coefficients in \(F\) on the right of lifts in \(G\).
Take \(V\subseteq W\) with coefficients in \(S'\).
These are the right \(\mathcal E\)-space and right \(R\)-module of [C568](Yin_C_A0568_v1.md#from-the-count-to-the-logarithm), with the new coefficient domain.
Specifically right translation by \(\Gamma\) preserves the order on \(\Omega\), acts freely, and is increasing in the \(\Gamma\)-argument at each site.
Consequently multiplication by these series is defined by the support calculation of [C525](Yin_C_A0525_v1.md#the-modules-on-ordered-cosets).
Conjugation by the chosen lifts preserves both domains and the representative factors are group elements of \(H\).
Left multiplication by \(E*B\) preserves \(V\), since coefficients in \(E\) act by conjugate elements of \(E\subseteq S'\) and group elements permute the sites with factors in \(H\).

Consider a polynomial matrix \(L_+\) over \(E*B\) with nonnegative quotient support and invertible constant over \(E\).
Nonnegative means degrees at least the identity in the bi-order on \(B\).
Use \(L_+(sH)\) for its diagonal block at \(sH\) in coordinates given by \(s\).
It is the matrix retaining just the terms in \(sHs^{-1}\), conjugated back by \(s^{-1}\), and is invertible over \(F\) by the invertible constant.
The matrix acts invertibly on \(W\) in its given size by [the ordered path inverse of C525](Yin_C_A0525_v1.md#solving-away-the-other-cosets).
By (9) the individual inverse blocks are over \(S'\) except on finitely many right \(\Gamma\)-orbits.
Indeed outside the finitely many \(J/H\)-orbits met by a positive letter at this jump the diagonal is over \(D_N\) with inverse there.
Within such an orbit use representatives \(s j^{-1}\) and apply (8) to the determinant at \(sH\), just as for (8) in C568.

We claim that \(L_+\) admits reduction (2) of C571 with
\[
                    w(L_+)=
           \sum_{sJ_v\in G/J_v}v(\operatorname{Det}_F L_+(sH)).       \tag{10}
\]
The summands are independent of representatives by \(J_v\)-invariance.
To see the reduction, let \(\mathcal B\subset\Omega\) be the exceptional union of finitely many right \(\Gamma\)-orbits and \(\mathcal U=\Omega\setminus\mathcal B\).
The compressed \(\mathcal U\)-block is invertible on \(W_{\mathcal U}\) and on \(V_{\mathcal U}\) by eliminating the diagonal and using the same ordered paths avoiding \(\mathcal B\).
The inverse preserves both modules because all diagonal inverses on \(\mathcal U\) are over \(S'\).
The row and column eliminations are therefore isomorphisms of pairs.
They leave an identity on these complementary modules and a finite square matrix on \(\mathcal B\), using one copy of \((\mathcal E,R)\) per orbit per coordinate.
This Schur complement has the original blocks at individual sites and otherwise moves only strictly forward.
Indeed the eliminated paths between distinct sites contain a strict step and no backward step.

In the constant case the remaining matrix is triangular by the order of the finite set of sites.
In the infinite cyclic case group the finitely many remaining orbits by the following equivalence.
Two sites are equivalent if one is between two translates of the other by powers of \(u\).
This is symmetric by translating the inequalities back and transitive by composing them, since right translation preserves order.
The classes are convex in \(\mathcal B\).
The matrix is block triangular in their order.
Within a class choose a site \(\omega\) and one representative of each orbit in \([\omega,\omega u)\).
Such a representative is unique by discreteness of the exponents and the bounding translates in the definition of the class.
For any two representatives a move of negative \(u\)-degree goes strictly backward, so the matrix for the class has no negative degrees.
Its constant is triangular over \(S'\) with diagonal the indicated site blocks and is invertible over \(F\).
Thus the [triangular and constant rules in C571](Yin_C_A0571_v1.md#reduction-and-changes-of-variables) give (10).
This uses the actual ordered action on \(\Omega\), without assuming that single orbits are convex.

### Applying the comparison only to the required maps

Each nonzero pivot \(x\) in [C567, (1)](Yin_C_A0567_v1.md#series-ranks-and-positive-letters) has a presentation \(x=g a L_+^{-1}b\), with a group lift \(g\), a row \(a\), a column \(b\), and \(ab\ne0\) over \(E\).
The ambient actions by these expressions on \(W\) are the actions by the corresponding elements of \(D_G\).
Indeed the series on sites embed in the series on \(B\) by the convex intervals, and each required inverse acts there by the ordered path formula.
Thus rational operations preserve \(W\) by (1) of C567, also for the inverse of any nonzero expression.

Use the two systems
\[
            P_x=L_+,\qquad
            Q_x=\begin{pmatrix}L_+&b\\-g a&0\end{pmatrix}.
\]
Their Schur complement is \(x\).
Multiplying the last row of \(Q_x\) by \(g^{-1}\) is an isomorphism of pairs.
The resulting matrix has nonnegative quotient support and invertible constant over \(E\).
At every site, eliminating the block \(L_+(sH)\) as in [C525](Yin_C_A0525_v1.md#the-relative-index-of-a-full-matrix) computes the determinant difference in (10).
It gives
\[
         w(Q_x)-w(P_x)=
          \sum_{sJ_v\in G/J_v}v\big(s^{-1} x[\pi(s)H_0\pi(s)^{-1}]s\big).
                                                                       \tag{11}
\]
Here \(x[L_0]\) is the restriction to \(L_0\) of \(g^{-1}x\) in quotient degrees, using the normalizing lift \(g\).
For a convex \(L_0\) this just deletes all positive letters of \(L_+\) outside \(L_0\).
The conjugate endpoint weights in the diagonal block calculation are \(s^{-1}a s\) and \(s^{-1}b s\), so the constant coefficient convention is the same on both sides.

For an elementary shear \(I+e_{ij}x\), \(i\ne j\), use \(P_x\) and enlarge its system by inserting the column \(b\) at input \(j\), the row \(-g a\) at output \(i\) and the identity as the external block.
This gives a block triangular system in the order \(j\), auxiliary block, \(i\), up to the other identity blocks, since the only extra dependencies go from \(j\) to the auxiliary variables and then to \(i\).
Both system sizes are \(w(P_x)\).
A zero shear and permutations contribute zero with no auxiliary variables.
For a pivot on a single diagonal coordinate use the two systems in (11) together with identity blocks on the other coordinates.

Factor \(A\) by Gaussian elimination over \(D_G\) into such factors using the pivots \(x_i\) themselves on the diagonal and inverses of elementary operations on either side.
All blocks of the systems preserve the specified modules.
The full product \(A\) preserves \(V\) in matrix size even though the separate rational transformations may fail to do so.
Consequently [C571, (5)](Yin_C_A0571_v1.md#combining-the-systems) and (11) give
\[
                 \sum_{J_v j\in J_v\backslash J}v(\beta_j X)\ge0,     \tag{12}
\]
where \(X\) is the product in [C568, (7)](Yin_C_A0568_v1.md#from-the-count-to-the-logarithm).
Indeed take representatives \(s j^{-1}\) of the smaller orbits in each \(sJ\).
The normalized pivot terms in the other original orbits are in \(D_N^\times\) and have count zero.
Equation (8) proves finiteness.
In particular no assumption about arbitrary subquotients of a series module has entered the comparison.
The direction of the map in [C571, (10)](Yin_C_A0571_v1.md#a-comparison-without-a-length-on-the-whole-category) is essential.

### Summation and the example

Use [C551, (11)–(12)](Yin_C_A0551_v1.md#summing-the-integer-inequalities) on the signed divisor of \(X\).
The argument takes each dilation class of positive ratios to a single ratio by conjugation and induction to a common finite lattice.
For each class \(P\) of the resulting signed support choose (5) at **that** lattice, so that exactly \(H\cdot P\) is detected at the lattice in use.
Terms from a different ratio in the original divisor cannot contribute except under the prescribed dilation by (6).
As a result the left side of (12) equals the signed multiplicity of the entire \(\widehat J_0\)-orbit of \(P\) in the transported sum, multiplied by \(v_L(P)[J_{[P]}:J_v]\), where \(L\) now denotes the common lattice.
This factor is finite and strictly positive by (5) and (7).
Contributions in a common orbit have the same nonnegative logarithmic weight.
It follows that \(d(X)\ge0\), without any integer lower bound on the positive values of \(v\).

This gives the required comparison for the jump orbit.
The [telescoping argument of C568](Yin_C_A0568_v1.md#from-the-count-to-the-logarithm) proves (2) by summing on the finitely many contributing orbits.
For the passage to a finitely generated subgroup of \(G\), at a restricted jump the group acting trivially on the jump quotient maps into the original \(J_0\) as in C568, with intersection with \(H_0\) the new upper subgroup.
Its quotient thus embeds into \(J_0/H_0\), preserving condition (1).
The subgroup and [equivariant approximation arguments of C568](Yin_C_A0568_v1.md#equivariant-quotients-of-the-kernel) give the full assertions (2) and (3), including all cardinalities and finite extensions.
For the weaker condition (4) it suffices to assume it directly at the jumps of the countable groups to which the proof is applied.
We do not require a statement about inheritance of (4) for arbitrary subgroup restrictions.

Here is a finitely generated example in which (1) removes an obstruction in the hypotheses of C568 for the specified order.
Let \(B=(\mathbb Z[1/2]\rtimes_2\mathbb Z)\times\mathbb Z\), with the first integer generator acting by doubling, and denote the translations by \(t_a\), \(a\in\mathbb Z[1/2]\).
Order first by the exponent of doubling, then by the last integer coordinate, then by the position in \(\mathbb Z[1/2]\).
This is a bi-order since the two integer coordinates are homomorphisms and conjugation on the translation group acts by positive powers of two.
Let \(C=\langle t_1\rangle\), \(K=\mathbb Z^{(B/C)}\) with the left permutation action, and \(G=K\rtimes B\).
The three generators of \(B\) and the vector \(e_C\) generate \(G\).
The three indicated quotients are Archimedean, so these are all jumps.
The two integer ones are separated by integer characters.
For the bottom jump \(\Lambda=\mathbb Z[1/2]\) there is no nonzero integer character, and \(J_0=\mathbb Z[1/2]\times\mathbb Z\) with quotient by the translations infinite cyclic.
The period of \(e_C\) under \(t_{2^{-i}}\) is \(2^i\).

In any equivariant quotient satisfying (1) **of C568** at this jump, all \(t_{m2^{-i}}\) fix the image of \(e_C\) with the same \(m>0\).
Indeed the original periods are finite.
Writing \(m=2^j d\) with \(d\) odd and using \(i=j+1\) shows that \(t_{1/2}\) fixes that image, since \(t_1\) already does.
Hence the quotient cannot distinguish \(e_C\) from \(e_{t_{1/2}C}\).
This excludes even the equivariant approximation in C568 for this extension and order.
Our new comparison applies.
This example tests the action hypotheses and does not assert a failure of any integral determinant inequality.

## Current assessment

[Selected decision](#decision-reviewed-cyclic-normalizer)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-14T07:18 |
| status | open |
| reason | The restriction weights, finite support argument, two elimination systems, comparison and extra hypothesis await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both determinant bounds, the extra alternative at individual jumps, approximation, the countable stabilizer version and finite extensions. |
| argument | [Argument](#argument) | Whole proof including (4)–(12), the nonintegral weights and the dyadic example. |
| dependency | [C568](Yin_C_A0568_v1.md#decision-reviewed-abelian-kernel) | Quotient series, jump inputs, contributions at the other jumps, telescoping, subgroups, equivariant quotients and final bounds. |
| dependency | [C567](Yin_C_A0567_v1.md#statement) | Positive presentations and actual division rings with a bi-ordered quotient. |
| dependency | [C549](Yin_C_A0549_v1.md#cyclic-stages-and-induction) | Coset basis, cyclic stages, denominator and [localization calculations](Yin_C_A0549_v1.md#the-ring-where-zero-counts-are-inverted) through the conclusions used in (9). |
| dependency | [C550](Yin_C_A0550_v1.md#statement) | Divisors, simple classes, induction, ratios and common factors at finite lattices. |
| dependency | [C551](Yin_C_A0551_v1.md#argument) | Cyclic localization and coefficient extension, finite descent, the dilation test and the final signed divisor sum. |
| dependency | [C525](Yin_C_A0525_v1.md#the-modules-on-ordered-cosets) | Ordered site modules, positive paths and [elimination of the complementary sites](Yin_C_A0525_v1.md#solving-away-the-other-cosets). |
| dependency | [C571](Yin_C_A0571_v1.md#statement) | Reductions of positive systems and the inequality for products of Schur complements with only the final product required to preserve the module. |
| support | [C569](Yin_C_A0569_v1.md#statement) | Obstruction to a length finite and positive on the specified quotient and additive for arbitrary short exact sequences of finitely presented modules. |

### Decision reviewed-cyclic-normalizer

| Field | Value |
| --- | --- |
| date | 2026-12-14T07:33 |
| status | proved |
| reason | The normalized restriction multiplicities remain compatible through all larger cyclic stages. At a fixed lattice they detect one orbit, and only finitely many orbits can contribute at an enlargement. The filtered comparison applies to the actual product systems. This proves both inequalities under the extra alternative. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both determinant bounds, the extra alternative at individual jumps, approximation, the countable stabilizer version and finite extensions. |
| argument | [Argument](#argument) | Whole proof including (4)–(12), the nonintegral weights and the dyadic example. |
| dependency | [C568](Yin_C_A0568_v1.md#decision-reviewed-abelian-kernel) | Quotient series, jump inputs, contributions at the other jumps, telescoping, subgroups, equivariant quotients and final bounds. |
| dependency | [C567](Yin_C_A0567_v1.md#statement) | Positive presentations and actual division rings with a bi-ordered quotient. |
| dependency | [C549](Yin_C_A0549_v1.md#cyclic-stages-and-induction) | Coset basis, cyclic stages, denominator and [localization calculations](Yin_C_A0549_v1.md#the-ring-where-zero-counts-are-inverted) through the conclusions used in (9). |
| dependency | [C550](Yin_C_A0550_v1.md#statement) | Divisors, simple classes, induction, ratios and common factors at finite lattices. |
| dependency | [C551](Yin_C_A0551_v1.md#argument) | Cyclic localization and coefficient extension, finite descent, the dilation test and the final signed divisor sum. |
| dependency | [C525](Yin_C_A0525_v1.md#the-modules-on-ordered-cosets) | Ordered site modules, positive paths and [elimination of the complementary sites](Yin_C_A0525_v1.md#solving-away-the-other-cosets). |
| dependency | [C571](Yin_C_A0571_v1.md#statement) | Reductions of positive systems and the inequality for products of Schur complements with only the final product required to preserve the module. |
| support | [C569](Yin_C_A0569_v1.md#statement) | Obstruction to a length finite and positive on the specified quotient and additive for arbitrary short exact sequences of finitely presented modules. |
| review | [Independent finding R517](../audits/reviews/Yin_R_A0517_v1.md#finding) | Full argument including finite support, all maps used from C571, the subgroup and countable stabilizer qualifications and the dyadic example. |
