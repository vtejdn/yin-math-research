---
author: Yin
---

# Realizing the regular trace for finite-rank changes of a permutation action

This project deduction was developed for Yin by the delegated researcher on 14 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [S24](../strategies/Yin_S_A0024.md#route).
A linear map of rank one can change infinitely many basis vectors.
For the [graded construction of C532](Yin_C_A0532_v1.md#statement) the exceptional set of columns has to be finite.
We replace a change of columns by a translation determined by a finite list of linear functionals.
The resulting representation retains the regular trace and the grading by the acting group.
We do not require a grading by the whole semidirect product.

## Statement

Fix a prime \(p\) and use countable discrete groups.
Use left convolution, the group trace \(\tau\) summed on matrix diagonals and the [division closure](../audits/literature/MSY23/Yin_U003.md#definitions-47-and-410-two-closures-in-one-ambient-algebra) \(D_{\mathbb Q}(J)\) of \(\mathbb QJ\) in the affiliated operators of \(\mathcal N(J)\).
A grading used as an input below consists of [data as in C529, (2) and (2a)](Yin_C_A0529_v1.md#statement) for a group \(L\).
Thus there is a surjection \(\rho_0:J_0\to L\) from a torsion-free group and a representation by corner unitaries \(Y_l^0\) with unit \(e_0\) of trace \(s>0\), such that
\[
           Y_l^0 j^{-1}\in D_{\mathbb Q}(\ker\rho_0)
                                  \qquad(\rho_0(j)=l).               \tag{1}
\]
For torsion-free \(L\) one may take the identity quotient, \(s=1\) and the group letters.

Let \(W=\mathbb F_p^{(I)}\) for a countable set \(I\) with permutation action of \(\Gamma\).
Write \(P_g e_i=e_{gi}\) for the action on the basis.
For any linear action \(Q\) write \(Q_g^\vee x=x\circ Q_g^{-1}\) on the algebraic dual.
We consider two groups \(G\) below, each with projection \(\pi:G\to\Gamma\).

### Finite-rank differences

Take \(G=W\rtimes_A\Gamma\) with linear action \(A\) and
\[
                       \operatorname{rank}(A_g-P_g)<\infty
                                      \qquad(g\in\Gamma).            \tag{2}
\]
The following additional input suffices.

* Take a countable \(\mathbb F_p\)-vector space \(D\) with linear action \(Q\) of \(\Gamma\), and a linear map \(R:W\to D^*\) with \(R P_g=Q_g^\vee R\).
  Assume data (1) for \(L=D\rtimes_Q\Gamma\).
* Take maps \(F_g:D^*\to W\) of the form \(F_g(x)=\sum_{j=1}^{m_g}x(d_{g,j})v_{g,j}\), where \(m_g\) is finite, \(d_{g,j}\in D\) and \(v_{g,j}\in W\), with
  \[
               F_g R=A_gP_g^{-1}-I_W,\qquad
               F_{gh}=F_g+A_g F_h (Q_g^\vee)^{-1}.                  \tag{3}
  \]

For arbitrary \(\Gamma\), the linear data in (3) exist with \(D\) a countable \(P^\vee\)-invariant subspace of \(W^*\) and \(R\) given by evaluation.
This still leaves (1) for \(D\rtimes_Q\Gamma\).
For a free group \(\Gamma\) the data in (3) always exist with \(D\) a permutation module, so [C529](Yin_C_A0529_v1.md#statement) gives (1) under the failure hypothesis below.
Thus for a free acting group **all** actions satisfying (2) are included.

### A finite invariant subspace

Alternatively take \(G=(W\oplus U)\rtimes_A\Gamma\), where \(U\) is a finite-dimensional \(\mathbb F_p\)-space and the action has the form
\[
                 A_g(w,u)=(P_gw,\ C_g w+L_g u).                     \tag{4}
\]
Here \(L_g\) acts invertibly on \(U\), and \(C_g:W\to U\) is any linear map compatible with the action law.
In this case assume only data (1) for \(L=\Gamma\).
In particular all torsion-free acting groups are included, without restrictions on the rows of the \(C_g\).

### The common conclusion

Assume failure of [complex strong Atiyah for torsion-free groups](../tasks/Yin_T_A0001_v1.md#contract).
In either case there are a torsion-free group \(J\), a surjection \(\rho:J\to\Gamma\), a projection \(e\in D_{\mathbb Q}(J)\) of trace \(t=s(p-1)/(4p)\) and a representation \(a\mapsto U_a\) by unitaries of \(e\mathcal N(J)e\) such that
\[
      U_1=e,\qquad U_a\in D_{\mathbb Q}(J),\qquad
      \operatorname{supp}\widehat U_a\subseteq\rho^{-1}(\pi(a)),
      \qquad \tau(U_a)=t\,\mathbf1_{\{a=1\}} .                        \tag{5}
\]
It induces a normal embedding preserving the normalized trace on the corner.
All the determinant and coefficient implications in [C529, parts 1–3](Yin_C_A0529_v1.md#statement) hold at this trace factor under their respective hypotheses, also on subgroups.
The [eigenvalue conclusion of C532](Yin_C_A0532_v1.md#statement) holds as well.

For example, for the free group case fix \(p\), the number of marked elements \((w,g)\), a uniform bound on the sizes of the supports of \(w\), and a uniform bound on the number of output coordinates supporting \((A_g-P_g)W\) for marked \(g\) in a free basis.
Here all the marked \(g\)'s are taken from the chosen free basis or are the identity.
No bound on the number of changed input coordinates is required.
For (4) with torsion-free acting group fix \(p\), the dimension of \(U\), the marking length and a bound on the support sizes of the marked \(W\)-entries.
In both families the fixed-formula comparison applies.
Under individual integral determinant class on torsion-free groups, each fixed integral word matrix then has a uniform lower bound for its omitted-zero logarithmic determinant, and along convergent sequences of markings ranks of each fixed complex word matrix converge.

The [examples below](#two-actions-with-infinite-rows) distinguish the free group case from (1) of C532 on any decomposition of that lamp group into finite factors, and exhibit a torsion-free acting group in (4) for which (3) on \(W\oplus U\) with its indicated permutation action has no solution with permutation module \(D\).
These two distinctions are unconditional.

## Argument

### Obtaining the row maps

Put \(M_g=A_g P_g^{-1}-I_W\).
Then \(M_{gh}=M_g+A_g M_h P_g^{-1}\).
By (2) each \(M_g\) is a finite sum of vectors times linear functionals on \(W\), for example using the finitely many output coordinates of its image.
Let \(D\) be the span in \(W^*\) of all their translates by \(P^\vee\), let \(Q=P^\vee|_D\) and put \((Rw)(d)=d(w)\).
Replace each functional \(d\) in \(M_g\) by evaluation \(x\mapsto x(d)\) to obtain \(F_g\).
The second identity in (3) holds on \(R(W)\) by the identity for \(M_g\).
It holds on all of \(D^*\) since the two sides use only finitely many members of \(D\), and on the span of any such list every functional comes from \(W\).
Indeed for a basis of that span the corresponding map from \(W\) to a finite-dimensional coordinate space is onto by linear independence.

For free \(\Gamma\) choose such decompositions only on free generators.
Take \(D\) free as a vector space on the pairs \((h,j)\) of a group element \(h\) and a row occurrence \(j\) in these decompositions, with \(Q_g(h,j)=(gh,j)\) on basis labels.
Send each basis vector to \(P_h^\vee d_j\in W^*\) for the corresponding row \(d_j\), giving an equivariant map \(f\).
Take \((Rw)(d)=f(d)(w)\).
Use the labels \((1,j)\) to define \(F_g\) for each free generator \(g\).
On maps of the specified finite-sum form, \(F\mapsto A_g F (Q_g^\vee)^{-1}\) is a linear action.
The prescribed values on the free basis extend to a cocycle for this action by mapping each generator to \((F_g,g)\) in the semidirect product and using freeness.
Composition with \(R\) respects the actions, so \(F_g R=M_g\) holds on all of \(\Gamma\) since it holds on the generators.
This proves (3).
Under the failure hypothesis a single [C529 lamp step](Yin_C_A0529_v1.md#permutation-actions-and-iteration) with elementary abelian sites and free acting group supplies (1) with \(s=1/4\).

### Digits, a cyclic matrix and a torsion-free ambient group

We give a common construction for either input group \(L\).
We need independent uniform \(\mathbb F_p\)-valued coordinates on a countable set, with \(L\) acting by permutations of the coordinates followed by prescribed translations, possibly at infinitely many coordinates.
We also need separate finite matrix algebras fixed by this action.
All these algebras will have a common unit \(q\) of trace \(1/4\) and normalized product trace.

Use the [prime-length lines of C529, (4)–(5)](Yin_C_A0529_v1.md#a-common-corner-and-first-returns) with that common reserved pair.
Each coordinate is the orientation of the first strictly positive nonconstant block in its line.
A translation by an element of \(\mathbb F_p\) rotates each positive block by the indicated amount, keeping the zero and negative blocks unchanged.
Thus the affine permutations act on the bit positions, and conjugation takes the event for a tuple of coordinates to the event for the transformed tuple.
Keep extra lines for the [matrix units of C529, (6)](Yin_C_A0529_v1.md#matrix-units-and-the-degrees-of-the-lamps) fixed.
More precisely let \(K\) be the semidirect product of the direct sum of the bit groups by the free product of two groups.
The first is the direct sum of the groups \(F_i\) of C529 for the extra matrix algebras.
The second is a free group on the bit permutations consisting of all shifts and their conjugates by \(L\).
The latter generators act by the indicated permutations.
Then \(L\) acts on \(K\) by permuting the copies of the bit groups and the shift symbols, fixing the \(F_i\).
This is compatible with their rotation actions, which use only extra lines.
As in C529, \(K\) is torsion-free and all the digit projections and matrix units belong to \(D_{\mathbb Q}(K)\).
The extra matrix units commute with the coordinate projections by the strictly positive block formula.
Their normalized joint trace is the product trace, since the diagonal digit events on disjoint lines are independent and an off-diagonal matrix unit has zero trace against any commuting operator.

Form \(J=K\rtimes_{\rho_0}J_0\) using (1) and the indicated \(L\)-action, and let \(\rho\) be the projection to \(J_0\) followed by \(\rho_0\) and \(L\to\Gamma\).
The group \(J\) is torsion-free since both \(J_0\) and \(K\) are.
The group \(\ker\rho_0\) commutes with \(K\), so \(e_0\) commutes with the algebra of \(K\), and the trace on \(K\times\ker\rho_0\) is the product trace.
A unitary \(Y_l^0\) from (1) implements the \(l\)-action on the digit and matrix algebras multiplied by \(e_0\).
Indeed writing \(Y_l^0=d j\) for a lift of \(l\), the coefficient \(d\) is bounded in \(\mathcal N(\ker\rho_0)\), and \(d d^*=e_0\).
All uses of the subgroup algebras and their actual inverses here are justified by [C373](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients).

To perform character calculations over the rationals take a cyclic permutation matrix \(Z_0\) of size \(p\) in one extra matrix algebra and put
\[
      q_*=q-p^{-1}\sum_{a=0}^{p-1}Z_0^a,\qquad e=q_* e_0,\qquad Z=Z_0 e ,
\]
where \(Z_0^0=q\).
This gives \(\tau(e)=s(p-1)/(4p)\) by the normalized matrix trace and the product trace.
In the corner of unit \(e\), \(Z^p=e\) and
\[
        \sum_{j=0}^{p-1}Z^{a j}=0\qquad(0\ne a\in\mathbb F_p).        \tag{6}
\]
The operator \(Z\) commutes with all the unitaries and projections used below.
Use the digit projections and the remaining extra matrix units multiplied by \(e\), and put \(Y_l=q_*Y_l^0\).
The projections \(q,q_*\) are fixed under the action, so the \(Y_l\) form a representation on \(e\) implementing the stated action.
All these operators lie in \(D_{\mathbb Q}(J)\).
For a finite-coordinate function \(r\) of the digits with values in \(\mathbb F_p\), write \(Z^{r}\) for the sum of the powers \(Z^a\) multiplied by the event projections for \(r=a\).
This convention needs only rational operations.

### Computing a finite translation from the rows

In the first case use digit tuples \(y\in W^*=\mathbb F_p^I\).
Take the action of \((d,g)\in D\rtimes_Q\Gamma\) on these tuples to be
\[
              y\longmapsto P_g^\vee y+f(d),
                       \qquad f(d)(w)=(Rw)(d).
\]
It is an action by \(R P_g=Q_g^\vee R\).
Write \(Y_d=Y_{(d,1)}\), \(Y_g=Y_{(0,g)}\), distinguishing the factors by their arguments.
For \(w\in W\) put \(X_w=Z^{y(w)}\).
These unitaries represent \(W\), with
\[
       Y_g X_w Y_g^*=X_{P_g w},\qquad
       Y_d X_w Y_d^*= Z^{-(Rw)(d)} X_w .                            \tag{7}
\]
Indeed conjugation sends an event to its image and thus composes a function with the inverse transformation of its variable.

We use the variable \(x\in D^*\) to describe projections in the commuting algebra of \(Z\) and the \(Y_d\).
For a single evaluation use
\[
                  [x(d)=a]=p^{-1}\sum_{j=0}^{p-1} Z^{aj}Y_d^j .
                                                                         \tag{8}
\]
For fixed \(d\) these are the averaging projections for the unitaries \(Z^aY_d\), mutually orthogonal and summing to \(e\) by (6).
On the projection for \(a\), \(Y_d\) acts as \(Z^{-a}\).
Taking products for a basis of a finite-dimensional subspace of \(D\) gives a partition by its dual.
The projections for all linear combinations agree with this partition, by multiplying the powers of \(Z\) and using (6).
Thus the brackets for any event determined by finitely many evaluations are well defined, including events with zero projection.
Every functional on the finite subspace extends to \(D\) by extending its basis.
Equations (7) and (8) show that conjugation by \(X_w\) acts on these events by \(x\mapsto x+Rw\), and by \(Y_g\) it acts by \(x\mapsto Q_g^\vee x\).

For any map \(F\) of the finite-sum form in (3) put
\[
                       T_F=\sum_{v\in F(D^*)} X_v[F(x)=v].
                                                                         \tag{9}
\]
The sum is finite.
For two such maps \(F,K'\), the covariance just proved gives
\[
 \begin{split}
      T_F X_w &= X_{(I_W+FR)w} T_F,\\
      T_F T_{K'} &= T_{F+(I_W+FR)K'},\\
      Y_g T_F Y_g^*&=T_{P_g F (Q_g^\vee)^{-1}} .
 \end{split}                                                           \tag{10}
\]
For the first identity move \(X_w\) through the brackets on the right, replacing \(F(x)\) by \(F(x+Rw)\).
For the second, on \([K'(x)=v]\) the translation \(X_v\) similarly replaces \(F(x)\) by \(F(x)+FRv\), and the total translation is by \(F(x)+(I_W+FR)v\).
The last identity follows by conjugating each summand.

When \(I_W+FR\) is invertible, \(x\mapsto x+RF(x)\) is a bijection of \(D^*\), with inverse \(x\mapsto x-R(I_W+FR)^{-1}F(x)\).
The range projections of the summands in (9) are the event projections of the images of their respective events by this bijection, since on each event it is just translation by \(Rv\).
They therefore partition \(e\), as do the initial projections, proving unitarity.
This applies to \(F_g\) since \(I_W+F_gR=A_gP_g^{-1}\).

Now \(T_{F_g}Y_g\) conjugates \(X_w\) to \(X_{A_g w}\).
By (10),
\[
     T_{F_g}Y_g T_{F_h}Y_h
         = T_{F_g+A_g F_h (Q_g^\vee)^{-1}}Y_{gh}
         = T_{F_{gh}} Y_{gh}.
\]
Thus \(U_{(w,g)}=X_w T_{F_g}Y_g\) is a unitary representation.
It is rational by (8) and (9).
All letters except \(Y_g\) have Fourier support over the identity under \(\rho:J\to\Gamma\), and \(Y_g\) has support over \(g\).
When \(g\ne1\) the trace vanishes by this support.
When \(g=1\), \(F_1=0\) by (3), and for \(w\ne0\) the uniform distribution of \(y(w)\), independent of the extra cyclic matrix, gives \(\tau(X_w)=0\) by (6).
This proves (5) in the first case.

### The construction with a finite invariant subspace

For (4) take an independent copy of the digit tuples \(y_a\in W^*\) for each \(a\in U^*\).
Write \(ga=L_g^\vee a\).
The dual action of \(g\) on \(W^*\oplus U^*\) is
\[
             (y,a)\longmapsto
             \left((y-(ga)\circ C_g)\circ P_g^{-1},\,ga\right).
                                                                         \tag{11}
\]
Indeed the resulting functional on \(A_g(w,u)\) has value \(y(w)+a(u)\).
Use this action on all copies simultaneously, sending the tuple at index \(a\) to the indicated tuple at \(ga\).
It acts by a permutation of the coordinates \((a,i)\) followed by translations, exactly as allowed in the construction of \(K\).
Let \((E_{a,b})_{a,b\in U^*}\) be extra matrix units with unit \(e\) fixed by this action.
Take
\[
        X_{w,u}=\sum_{a\in U^*} E_{a,a} Z^{y_a(w)+a(u)},
        \qquad V_g=\left(\sum_{a\in U^*}E_{ga,a}\right)Y_g .
\]
The \(X_{w,u}\) represent the additive group and the \(V_g\) represent \(\Gamma\), since the permutation matrices commute with all \(Y_g\).
By (11), \(V_g X_{w,u} V_g^*=X_{A_g(w,u)}\).
Thus \(U_{((w,u),g)}=X_{w,u}V_g\) is a rational unitary representation with support over \(g\).
For \(w\ne0\) the exponent on every diagonal entry is uniform and independent of the cyclic matrix.
When \(w=0\) and \(u\ne0\), \(a(u)\) is uniform as \(a\) ranges over \(U^*\), and the diagonal projections have equal trace against each power of \(Z\) by the product trace.
In either case (6) gives \(\tau(X_{w,u})=0\).
The support gives zero trace when \(g\ne1\), proving (5).

### What the regular trace suffices to transfer

By (5) the map \(\delta_a\mapsto U_a\) is a unitary onto the trace Hilbert space of the generated algebra with trace \(\tau/t\), intertwining left multiplication.
Here the span of the \(U_a\) is dense in that space since it is a unital star algebra in the corner generating the von Neumann algebra.
This gives the normal embedding as in the [trace representation argument of C164](Yin_C_A0164_v1.md#independent-projections-at-the-lamps).
It applies on restriction to subgroups, and taking tensor products gives the same conclusion for all finite direct powers.

For clarity, the rational comparisons also follow directly by ranks.
The spectral measures of the absolute values of bounded group-ring matrices inside the corner are multiplied by \(t\), by their moments and polynomial approximation.
Thus so are their ranks.
For a rational expression with bounded input matrices, the [Schur realization of C12](Yin_C_A0012_v1.md#rational-expressions-and-explicit-polynomial-schur-realizations) writes the output rank as the rank of the bordered matrix minus the rank of the invertible pivot.
Apply this successively to the operands of inverse gates.
The full rank of each square operand gives full rank inside the corner, hence an actual affiliated inverse there.
The same bordered rank formula then gives the factor \(t\) for the final rank.
In the ambient algebra a corner inverse of a square matrix \(a\) of size \(l\) is realized by \((a+I_l(1-e))^{-1} I_l e\).

These are precisely the comparisons needed for [C529, the determinant and coefficient transfers](Yin_C_A0529_v1.md#the-regular-representation-and-the-two-transfers).
In particular the negative logarithmic integral of any finite integral matrix multiplied by \(t\) is bounded above by that of some finite integral matrix on a finitely generated torsion-free group.
A scalar in \(D_{\mathbb Q}(G)\) belongs to the field \(F_{\rm tf}\) of [C497, (1)](Yin_C_A0497_v1.md#statement).
For any field \(k\subseteq\mathbb C\), using sums, products and actual inverses, an eigenvalue of a square rational expression over \(kG\) gives a nonzero kernel inside the corner after subtracting that parameter, by the rank comparison.
It is algebraic over \(k F_{\rm tf}\) by part 2 of C497.
Thus an integral matrix with divergent omitted-zero logarithm, or a transcendental eigenvalue with algebraic coefficients, gives an injective positive integral Gram matrix of determinant zero over a finitely generated torsion-free group by C529 and part 3 of C497.

The [fixed-formula comparison of C529](Yin_C_A0529_v1.md#fixed-formulas-and-marked-convergence) uses the grading at the last trace comparison only to identify each normalized word trace with the indicator of the word being trivial.
Equation (5) gives this identity.
In the stated free group families choose the generator decompositions of \(M_g\) on the bounded set of output coordinates, so each \(v_{g,j}\) is a single basis vector.
The corresponding \(d_{g,j}\) are single basis labels of the permutation module \(D\).
Thus (1) from C529 uses fixed formulas on those labels and the free generators, while (8) and (9) use only a bounded number of evaluations, sums and products for the fixed \(p\).
The independent digit formula also has fixed size, and the supports required to evaluate each displayed \(X_w\) are bounded.
For (4) the number of copies and matrix entries is bounded, and translations in (11) enter only through the group action.
In that family the \(Y_g\) come from ordinary group letters multiplied by the fixed projection.
Thus in both cases finitely many formula patterns suffice with fixed positive trace.
Applying the comparison on each pattern and taking a constant pattern on a further subsequence of every subsequence gives the stated uniformity and convergence.

The support in (5) is over \(\Gamma\).
For example in (9) the translations \(X_v\) can be different in different summands, with the projections depending on the rows.
No coefficients over the kernel of a quotient onto all of \(G\) have been produced here.
The obstruction in [C533, (1)–(2)](Yin_C_A0533_v1.md#statement) requires support over the group being represented and the stated factorization of its cocycle.

### Two actions with infinite rows

For the first example start with the shift \(S\), adjacent swap and elementary transvection on \(W=\mathbb F_2^{(\mathbb Z)}\) in [C532](Yin_C_A0532_v1.md#an-action-transitive-on-nonzero-vectors).
Use a free group on these three generators and one more acting by
\[
            T w=w+d(w)e_0,\qquad
            d(e_n)=\mathbf1_{\{2^k:k\ge0\}}(n).
\]
Since \(d(e_0)=0\), \(T^2=I_W\).
Keep the shift for \(P\) and use the identity for the other three generators.
The difference has finite rank on the generators and hence throughout the group by composition and inversion.
The semidirect product is still generated by one basis vector and the four acting generators.
The free group case applies.
The original three generators are already transitive on nonzero vectors, so the [obstruction to C531 in C532](Yin_C_A0532_v1.md#an-action-transitive-on-nonzero-vectors) still applies.

Suppose this fixed action admitted a decomposition of \(W\) into finite site groups as in (1) of C532.
All these groups are elementary abelian, and we may discard trivial factors.
Let \(P_T'\) denote the comparison action of \(T\) on that decomposition.
Since \(T-P_T'\) vanishes outside finitely many sites and \(T-I_W\) has finite rank, \(P_T'-I_W\) has finite rank.
Its image lies in a fixed finite set of sites.
At each outside site \(P_T'\) must therefore fix every vector there, since moving the site or changing a vector at it would produce a nonzero difference at the original site.
Consequently \(T-I_W\) vanishes on all but finitely many sites, so \(d\) depends on only finitely many sites.

Write \(P_S'\) for the comparison action of \(S\).
Take the finite set of sites containing the support of \(e_0\), the sites read by \(d\), the exceptional sites of \(S\), and the supports of the image of \(S-P_S'\).
Enlarge it along each site orbit of \(P_S'\) that it meets.
Include the entire orbit when finite and the finite segment from the first to the last selected site when infinite, using the order in the direction of \(P_S'\).
Call the resulting finite set \(Z_*\) and let \(P_*\) project onto these factors.
Any coordinate leaving \(Z_*\) in a forward step from \(Z_*\) travels along an outgoing ray of the permutation and never returns, since all exceptional sites and all outputs of the difference are inside \(Z_*\).
It follows by induction that \(P_*S^n e_0\) is obtained by iterating \(P_* S\) on \(e_0\).
This is a finite state space, so \(d(S^n e_0)\) is eventually periodic.
But this sequence is the indicator of the powers of two, with unbounded gaps and infinitely many ones.
This proves the first distinction.

For the second example set \(B=\mathfrak{sl}_3(\mathbb F_2[t])\), \(E=\operatorname{EL}_3(\mathbb F_2[t])\) and take
\[
            \Gamma=\ker\!\left(\operatorname{EL}_3(\mathbb Z[t,z])
                         \xrightarrow{\,t,z\mapsto0,\ \bmod\,3\,}
                                    \operatorname{SL}_3(\mathbb F_3)\right).
\]
As in [the Kazhdan example of C533](Yin_C_A0533_v1.md#a-kazhdan-semidirect-product-with-only-involutions-as-nontrivial-torsion), this group is torsion-free.
After specialization a torsion element must have constant term the identity.
The first nonzero homogeneous part of positive total degree in its difference from the identity is multiplied by \(n\) on taking the \(n\)-th power, and remains nonzero over \(\mathbb Z\).
The ring \(\mathbb Z[t,z]\) is again finitely generated, associative and unital, so [EJZ10, Theorem 1.1, p. 1](../literature/pdf/EJZ10--arxiv-v2.pdf#page=1) and the [finite-index argument of C121](Yin_C_A0121_v1.md#the-obstruction-to-an-amenable-action) give property (T) for \(\Gamma\).
We use the statement checked in C533, without a new review of the external proof.

There is a surjection \(\Gamma\to B\rtimes E\) obtained by reducing modulo two and sending \(z\) to \(\varepsilon\) with \(\varepsilon^2=0\).
Indeed each elementary parameter lifts to \(3\mathbb Z[t,z]\), and the identification with the elementary group over dual numbers is proved in C533.
Write the image of \(g\) as \((b_g,l_g)\), so \(b_{gh}=b_g+l_g b_h\), with \(E\) acting by conjugation.

Choose a countable \(E\)-invariant set \(I\subset B^*\) separating points, by taking the orbits of coordinate functionals on a basis.
On \(W=\mathbb F_2^{(I)}\) let \(P_g\) permute the basis by the dual action of \(l_g\).
Write \(j:B\to W^*\) for the injection given by \(j(b)(e_i)=i(b)\).
Then \(j(l_g b)=P_g^\vee j(b)\).
Use \(U=\mathbb F_2\) and
\[
         A_g(w,u)=\big(P_g w,\ u+j(b_g)(P_g w)\big).
\]
The cocycle law for \(b_g\) proves the action law, so (4) applies.

We show that on \(W'=W\oplus U\), with \(P_g'=P_g\oplus I_U\), (3) cannot hold with a permutation module \(D=\mathbb F_2^{(J')}\).
Suppose such maps existed.
Each \(F_g\) is uniquely a finitely supported family \(a_g\in\bigoplus_{i\in J'}W'\) of coefficients of the coordinate evaluations on \(D^*\).
The second law of (3) means
\[
                   a_{gh}(i)=a_g(i)+A_g a_h(g^{-1}i).
\]
Use the action on \(J'\times W'\) taking \((i,w)\) to \((gi,A_g w+a_g(gi))\).
The set of zero vectors is commensurated by finite support.
By [C531, the property FW argument](Yin_C_A0531_v1.md#property-fw-and-torsion), property (T) supplies an invariant subset differing from it by a finite set.
Outside a finite invariant set \(J_0'\) of indices this subset is a graph, with values zero except at finitely many places.
Writing these values as \(u(i)\) gives \(a_g(i)=u(i)-A_g u(g^{-1}i)\) off \(J_0'\).

It follows that, on \(N_0=\ker(g\mapsto l_g)\), all rows of \(F_g R\) belong to a single finite-dimensional subspace of \((W')^*\).
Indeed the coefficients on \(J_0'\) use only the finitely many functionals \(w\mapsto (Rw)(e_i)\) there.
The family \(u(i)\) extended by zero on \(J_0'\) uses only finitely many more, and for \(g\in N_0\) the permuted family \(u(g^{-1}i)\) gives the same map after composition with \(R\), since \(Q_g^\vee R=RP_g'=R\).
Postcomposition by \(A_g\) does not enlarge the span of input functionals.
But for \(g\in N_0\) the last row of \(A_g(P_g')^{-1}-I_{W'}\) is \(j(b_g)\) on \(W\), and \(b_g\) ranges over all of \(B\) by surjectivity.
Its span is infinite-dimensional, a contradiction.

For this example the invariant span of the actual rows is the copy \(j(B)\) extended by zero on \(U\).
A grading as in (1) for \(B\rtimes\Gamma\) would itself have to avoid the covers excluded in C533.
Indeed \(\Gamma\to E\) is onto, and the fixed-vector argument in the [same Kazhdan example](Yin_C_A0533_v1.md#a-kazhdan-semidirect-product-with-only-involutions-as-nontrivial-torsion) gives property (T) for \(B\rtimes\Gamma\) and infinite orbits on the nonzero vectors of \(B\).
Thus passing to the actual row space removes the linear obstruction to (3), but a general way of obtaining (1) for that space remains open.

The search on 14 December 2026 UTC covered finitary automorphisms, permutation modules, finite-field translations and characters, and semidirect products with free groups.
It supplied no external transfer theorem for these actions.
The construction uses the finite character sums displayed above and the cited rational projections.
It does not settle the existence of the representations (5) for arbitrary acting groups in (2) or arbitrary actions on elementary abelian groups.

## Current assessment

[Selected decision](#decision-reviewed-row-translations)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-14T01:24 |
| status | open |
| reason | The two representations, the regular-trace transfers, uniformity and the examples separating the action hypotheses await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both sufficient conditions, the free group application, transfers, bounded families and the two unconditional distinctions. |
| argument | [Argument](#argument) | Whole proof including (3), the ambient action, rational character projections, (9)–(11), regular trace and both examples. |
| dependency | [C529](Yin_C_A0529_v1.md#argument) | Common corner, orientations, matrix units, permutation lifts, determinant and coefficient transfers and fixed-formula comparison. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Subgroup inclusion, reflection of units and preservation of affiliated inverses. |
| dependency | [C164](Yin_C_A0164_v1.md#independent-projections-at-the-lamps) | Trace representation argument for the normal embedding. |
| dependency | [C12](Yin_C_A0012_v1.md#rational-expressions-and-explicit-polynomial-schur-realizations) | Rank differences for rational expressions and their inverse operands. |
| dependency | [C497](Yin_C_A0497_v1.md#statement) | Eigenvalue and common-field implications at the torsion-free scope. |
| dependency | [C531](Yin_C_A0531_v1.md#property-fw-and-torsion) | Property FW from property (T) and the graph outside finitely many sites. |
| dependency | [C532](Yin_C_A0532_v1.md#an-action-transitive-on-nonzero-vectors) | Transitivity on nonzero vectors and its obstruction to a detecting permutation cocycle. |
| dependency | [C533](Yin_C_A0533_v1.md#a-kazhdan-semidirect-product-with-only-involutions-as-nontrivial-torsion) | Dual numbers, the torsion-free specialization test, property (T) argument and scope of the obstruction. |
| dependency | [C121](Yin_C_A0121_v1.md#the-obstruction-to-an-amenable-action) | Property (T) on a finite-index subgroup. |
| dependency | [EJZ10](../literature/pdf/EJZ10--arxiv-v2.pdf#page=1) | ArXiv v2, Theorem 1.1 for the elementary group over the two-variable integral polynomial ring. |

### Decision reviewed-row-translations

| Field | Value |
| --- | --- |
| date | 2026-12-14T01:43 |
| status | proved |
| reason | The row maps give a genuine action on the digit variables. The finite translation and the invariant-subspace construction recover the scaled regular trace with grading over the acting group. The transfers only require this trace. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both sufficient conditions, the free group application, transfers, bounded families and the two unconditional distinctions. |
| argument | [Argument](#argument) | Whole proof including (3), the ambient action, rational character projections, (9)–(11), regular trace and both examples. |
| dependency | [C529](Yin_C_A0529_v1.md#argument) | Common corner, orientations, matrix units, permutation lifts, determinant and coefficient transfers and fixed-formula comparison. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Subgroup inclusion, reflection of units and preservation of affiliated inverses. |
| dependency | [C164](Yin_C_A0164_v1.md#independent-projections-at-the-lamps) | Trace representation argument for the normal embedding. |
| dependency | [C12](Yin_C_A0012_v1.md#rational-expressions-and-explicit-polynomial-schur-realizations) | Rank differences for rational expressions and their inverse operands. |
| dependency | [C497](Yin_C_A0497_v1.md#statement) | Eigenvalue and common-field implications at the torsion-free scope. |
| dependency | [C531](Yin_C_A0531_v1.md#property-fw-and-torsion) | Property FW from property (T) and the graph outside finitely many sites. |
| dependency | [C532](Yin_C_A0532_v1.md#an-action-transitive-on-nonzero-vectors) | Transitivity on nonzero vectors and its obstruction to a detecting permutation cocycle. |
| dependency | [C533](Yin_C_A0533_v1.md#a-kazhdan-semidirect-product-with-only-involutions-as-nontrivial-torsion) | Dual numbers, the torsion-free specialization test, property (T) argument and scope of the obstruction. |
| dependency | [C121](Yin_C_A0121_v1.md#the-obstruction-to-an-amenable-action) | Property (T) on a finite-index subgroup. |
| dependency | [EJZ10](../literature/pdf/EJZ10--arxiv-v2.pdf#page=1) | ArXiv v2, Theorem 1.1 for the elementary group over the two-variable integral polynomial ring. |
| review | [Independent finding R478](../audits/reviews/Yin_R_A0478_v1.md#finding) | Both constructions, family bounds, coefficient and determinant transfers, examples and grading scope. |
