---
author: Yin
---

# A fixed finitely presented acting group for the finite coloring test

The research delegate investigating finite presentations for Yin developed this argument on 14 December 2026 UTC for [S32](../strategies/Yin_S_A0032.md#mechanism) and [A0006](../tasks/Yin_T_A0006_v2.md#contract), [A0001](../tasks/Yin_T_A0001_v1.md#contract) and [A0004](../tasks/Yin_T_A0004_v1.md#contract).
The [coloring in C558](Yin_C_A0558_v1.md#one-choice-of-the-vector-length) uses a finitely presented Kazhdan cover in one direction and a residually finite elementary group in the other.
Here we use one finitely presented group in both directions.
Only a specified subgroup has to expand in the converse.
Its generators multiply a free generator by a conjugate of another, so a substitution on a finite group realizes the row operations of [C494](Yin_C_A0494_v1.md#words-to-be-used-in-the-coloring-rules).

## Statement

### Nielsen transformations with conjugated multipliers

**Definition.**
For \(r\ge 2\) take the free group with basis \(x_1,\ldots,x_r,c,d\) and its automorphism group \(A_r:=\operatorname{Aut}(F_{r+2})\), with composition from right to left.
For \(i\ne j\) and \(u\in D:=\{1,c,d\}\) define
\[
 R_{ij}(u)\colon x_i\longmapsto x_i u x_j u^{-1},
 \qquad
 L_{ij}(u)\colon x_i\longmapsto u x_j u^{-1}x_i ,
\]
fixing the other basis elements.
Call \(i\) the target and \(j\) the source.
Write \(S_r\) for the set of all these automorphisms and their inverses and \(H_r:=\langle S_r\rangle\le A_r\).
For \(u=1\) these are the ordinary Nielsen transvections.
We use the [Kazhdan constant convention of C493](Yin_C_A0493_v1.md#statement), with the maximum displacement over the given symmetric set.

### Conclusions

1. For all sufficiently large \(r\), \(H_r\) has Kazhdan constant at least \(r^{-2}\) for \(S_r\).
   One can compute a single even \(r\) with this bound and
   \[
                   \frac{2}{2^r-1}<\frac{r^{-4}}4 .                 \tag{1}
   \]
   No finite presentation of \(H_r\) is required.
2. With this fixed \(r\), put
   \[
       \Lambda:=F(p,q)\times A_r,\qquad
       \Lambda':=\ker\big(\Lambda\longrightarrow
                          \operatorname{GL}_{r+2}(\mathbb F_3)\big),
                                                                    \tag{2}
   \]
   using the action on the abelianization modulo three in the second factor.
   The group \(\Lambda\) has a computable finite presentation, a deterministic polynomial-time word problem and separating finite quotients.
   The kernel \(\Lambda'\) is torsion-free.
   There are homomorphisms from \(\Lambda'\) to groups \(I+3M_k(\mathbb Z_3)\) of varying size, eventually injective on every prescribed finite subset.
3. Given an empty-input Turing machine, one can compute a finite coloring test on words in a finite set \(S\) of distinct nonidentity elements of \(\Lambda\).
   It uses the alphabet \(B=\{b_0,\ldots,b_{m-1}\}\) of the [permutation test of C495](Yin_C_A0495_v1.md#a-computable-test-of-the-action-on-a-finite-set), realized as \(b_j:=p^{-j}qp^j\), and one element from each inverse pair of \(S_r\).
   It consists of a finite color set, a finite free word ball \(W\) in these letters and a list of allowed patterns on \(W\), with the pattern at \(z\) evaluated at \(wz\) for \(w\in W\).
   It has the following properties.
   * If the machine halts, there is an exact coloring on a nonempty finite \(\Lambda\)-set.
   * Conversely suppose that on a sequence of nonempty finite sets the letters act by permutations, the patterns are allowed on a fraction tending to one and every \(B\)-letter commutes with every \(S_r\)-letter up to vanishing normalized Hamming error.
     Suppose also that the permutations of \(S_r\) give a sofic approximation of some quotient \(H_0\) of \(H_r\), possibly finite.
     Thus every fixed word fixes a fraction tending to one or zero according as it is or is not the identity in this quotient.
     Then the machine halts.

One may instead take \(F(B)\) as the first factor of (2) and the \(b_j\) as its basis.
In either case the word problem bound on words of length \(N\) in the ambient generators and the chosen letters has the form \(C_e(N+1)^a\), with absolute integer \(a\) and a positive integer \(C_e\) computable from the machine index \(e\).

## Argument

### Finite tests for the Kazhdan bound

We adapt the limiting affine action in [Sauer and Schesler, SS26, arXiv v2, Sections 3–4](../literature/pdf/SS26.pdf#page=6) and their [Nielsen calculation in Section 5.2](../literature/pdf/SS26.pdf#page=18).
Their local commutator condition in Definition 2.5 does not hold here.
For example \(R_{12}(1)\) and \(R_{13}(c)\) use different right multipliers of \(x_1\).
Even after either inversion their commutator changes \(x_1\) by free reduction, whereas a word supported on the indices \(2,3,4\) fixes \(x_1\).
We will only need certain pairs of the limiting projections to commute.
An average over all right multipliers will then eliminate a cross term in the distance calculation.

For a finite set \(I\) of positive indices let \(H(I)\) be the group on the indicated generators with source and target in \(I\), acting on the free group on \(c,d\) and all the \(x_i\) by fixing the unused letters.
Thus the groups \(H_r\) increase and have union \(H_\infty\).
Let \(W_r\) be the group of signed permutations of \(x_1,\ldots,x_r\), fixing \(c,d\).
It acts on \(H_r\) by conjugation and preserves \(S_r\).
Inverting the source inverts the transvection.
Inverting the target interchanges left and right and inverts the transvection.
For an unordered pair \(P\) of indices let \(T_P\) denote all generators in \(S_r\) on this pair, including inverses.
The sets for different pairs are disjoint, all of the same size \(M:=24\), by their words on the basis.
Elements supported on disjoint pairs commute.

On the word ball of radius \(r\) in \(H_r\), measured in \(S_r\), ask for real Euclidean vectors \(v_g\) with \(v_1=0\) such that their pairwise distances are invariant under \(W_r\) and under every left translation wherever tested.
For the latter condition take equal distances for \((g,h)\) and \((g',h')\) whenever \(g^{-1}h=(g')^{-1}h'\).
Require
\[
 \frac1{|S_r|}\sum_{s\in S_r}\|v_s\|^2=1,\qquad
 \left\|\frac1{|S_r|}\sum_{s\in S_r}v_s\right\|^2\le r^{-4}.        \tag{3}
\]
The mean square on each \(T_P\) is one by symmetry.
Consequently \(\|v_s\|\le\sqrt M\) and \(\|v_g\|\le r\sqrt M\) by the triangle inequality along the word.
Take ambient dimension equal to the ball cardinality, sufficient by linear span.

Infeasibility can be detected by an algorithm that need not terminate on feasible tests.
All comparisons in the ball can be computed by free reduction after composing the automorphisms.
Use squared distances and list the resulting polynomial constraints on the box with each coordinate in \([-rM,rM]\).
Subdivide the box repeatedly into equal dyadic subdivisions and evaluate the polynomials by rational interval arithmetic.
Discard a box if some constraint is impossible on its intervals.
If there is no solution, all boxes are eventually discarded.
Otherwise arbitrarily fine surviving boxes would have a sequence of centers converging to a point satisfying every constraint, since the widths of the finitely many polynomial intervals tend uniformly to zero.

Infeasibility implies the asserted Kazhdan bound.
Indeed, in a unitary representation \(\rho\) without invariant vectors take
\[
                   D_\rho:=I-\frac1{|S_r|}\sum_{s\in S_r}\rho(s).
\]
This is positive with zero kernel, since twice its quadratic form is the mean squared displacement.
A unit vector with all displacements below \(r^{-2}\) would give a nonzero spectral subspace for \((0,r^{-4}]\).
Take a nonzero vector \(\xi\) in this subspace.
The vectors
\[
            \frac{\rho(g)\xi-\xi}{\sqrt{2\langle D_\rho\xi,\xi\rangle}}
\]
in the underlying real Hilbert space have left invariant distances and satisfy (3), since \(\|D_\rho\xi\|^2\le r^{-4}\langle D_\rho\xi,\xi\rangle\).
Average their Gram matrices over the action of \(W_r\) on the indices.
The averaged positive semidefinite matrix still satisfies (3) and gives all the required symmetries.
This would provide a solution.

### The limiting displacement vectors

Assume for contradiction that (3) with the distance conditions is feasible for arbitrarily large \(r\).
Take a sequence of such \(r\) tending to infinity.
Each fixed element of \(H_\infty\) lies in the tested balls eventually and the corresponding norms are bounded by \(\sqrt M\) times the length of one fixed word for it.
By diagonal selection all the inner products have limits.
Their positive semidefinite matrix gives vectors in a real Hilbert space by quotienting out zero length and completing the span.
Write \(o:=0\) for the vector at the identity and \(go\) for the vector at \(g\).
The distance identities give a left action of \(H_\infty\) by affine isometries.
Indeed, for each \(h\) the vectors \(hgo-ho\) have the Gram matrix of the \(go\), hence give the linear part \(U_h\) of the action \(y\mapsto U_hy+ho\).
The inverse and multiplication identities follow on the orbit and therefore on its closed affine span.
Finitely supported signed permutations act orthogonally with the indicated action on the labels, since they preserve distances and fix \(o\).

For each pair \(P\) let \(q_P\) be the mean of the vectors with labels in \(T_P\), first on each finite ball.
By symmetry the inner products of two such means are \(A_r^*,B_r^*,C_r^*\) according as the pairs are disjoint, meet in one point, or agree.
All three have absolute value at most one.
Writing the squared norm of the overall mean by averaging the row of any one pair gives
\[
    0\le C_r^*+2(r-2)B_r^*+\binom{r-2}{2}A_r^*
                       \le\binom r2 r^{-4}.                         \tag{4}
\]
This is the variant of [SS26, (3.2)](../literature/pdf/SS26.pdf#page=8) for the small mean in (3).

For \(s,t\) on disjoint pairs, the quadrilateral with vertices \(0,v_s,v_{st},v_t\) has equal opposite sides by commutation and left invariance.
The diagonals have equal length since inverting the source of \(s\) fixes \(t\), and
\(\|v_s-v_t\|=\|v_{s^{-1}}-v_t\|=\|v_{st}\|\).
Expanding the squares gives
\[
          \langle v_s,v_t\rangle
                       =\tfrac14\|v_s+v_t-v_{st}\|^2\ge 0 .
\]
Thus \(A_r^*\ge0\), and (4) gives \(A_r^*=O(1/r)\) and \(\limsup B_r^*\le0\).
Each individual nonnegative term is at most \(M^2 A_r^*\).
In the limit we obtain
\[
  so\perp to,\qquad sto=so+to,\qquad
  \langle q_{\{1,a\}},q_{\{1,b\}}\rangle\le0
                    \quad(a,b,1\ \text{distinct}),                  \tag{5}
\]
now using \(q_P\) for the limiting means.

For a finite \(I\) let \(\mathcal H_I\) be the closed linear span of \(go\) for \(g\in H(I)\) and \(\pi_I\) its orthogonal projection.
If \(I,J\) are disjoint and \(h\in H(J)\), then
\[
                 \pi_I h=\pi_I,\qquad U_h|_{\mathcal H_I}=I_{\mathcal H_I}.
                                                                    \tag{6}
\]
Indeed for disjoint generators (5) gives \(U_s to=to\) and \(so\perp to\).
These two properties for a fixed \(t\) are preserved by composition in \(s\), since the linear parts also preserve the orthogonal complement of \(to\).
Commutation then gives \(U_t go=go\) and \(to\perp go\) for every \(g\in H(I)\) and every generator \(t\) on \(J\).
Composing in \(t\) proves (6).
The union of the \(\mathcal H_I\) is dense.

### The projections and the pairs that commute

For \(t\in T_{\{1,2\}}\) denote by \(t_a\) the same transvection with \(2\) replaced by \(a\ne1\).
As \(a\rightarrow\infty\), these affine transformations converge weakly on every vector to an affine map \(E_t\), with linear part \(P_t\) of norm at most one.
In fact the scalar products \(\langle t_a y,z\rangle\) for \(y,z\in\mathcal H_I\) are independent of \(a\) outside \(I\cup\{1\}\), by permuting the unused indices.
Density and the bound \(\|t_a y\|\le\sqrt M+\|y\|\) give weak convergence for general \(y\).
The same reasoning applies to \(U_{t_a}\).

For distinct \(a,b\ne1\) there is a \(\gamma_{a,b}\in H(\{a,b\})\), with bounded displacement of \(o\), such that
\[
           \gamma_{a,b}t_a t_b\gamma_{a,b}^{-1}=t_b .               \tag{7}
\]
For \(t=R_{12}(u)\) take \(\gamma_{a,b}:=L_{ba}(1)^{-1}\).
It changes the product \(u x_a x_b u^{-1}\) into \(u x_b u^{-1}\).
For \(t=R_{21}(u)\) take \(\gamma_{a,b}:=R_{ab}(1)\).
Here \(t_a t_b\) multiplies \(x_a,x_b\) on the right by the same \(u x_1u^{-1}\), which cancels on \(x_a x_b^{-1}\).
These calculations give (7) on the whole basis.
Inverting index \(1\), or simultaneously \(a,b\), yields all remaining cases by conjugation.

We give the projection argument of [SS26, Proposition 4.5](../literature/pdf/SS26.pdf#page=10) for this limit.
Write \(U_a:=U_{t_a}\).
By (6) and (7), for \(y,z\in\mathcal H_I\) and \(a,b\notin I\cup\{1\}\) distinct,
\[
                     \langle U_a U_b y,z\rangle
                             =\langle U_b y,z\rangle .
\]
Taking \(b\rightarrow\infty\) first and then \(a\rightarrow\infty\) gives \(P_t^2=P_t\) by density.
A contractive idempotent is an orthogonal projection, since the norm of a vector in its image cannot decrease on adding any real multiple of a vector in its kernel.

Put \(\zeta:=P_t E_t(o)\).
The adjoints \(U_a^*\) converge weakly to \(P_t\), so \(U_a^*\zeta\rightarrow\zeta\) in norm by equality of the norms.
Also \(U_{\gamma_{a,b}}^*\zeta\rightarrow\zeta\) in norm by (6) and density as both indices tend to infinity.
From \(t_a t_b o=t_a o+U_a t_b o\) we obtain
\[
        \langle t_a t_b o,\zeta\rangle\longrightarrow
                                   2\langle E_t(o),\zeta\rangle .
\]
But \(\gamma_{a,b}t_a t_b=t_b\gamma_{a,b}\) gives
\[
 \langle t_a t_b o-t_b o,\zeta\rangle
 =\langle t_a t_b o,(I-U_{\gamma_{a,b}}^*)\zeta\rangle
   +\langle\gamma_{a,b}o,(U_b^*-I)\zeta\rangle
 \longrightarrow 0 .
\]
The displacement bounds in (3) and the bounded choice in (7) keep both first arguments uniformly bounded.
Consequently \(\|\zeta\|^2=\langle E_t(o),\zeta\rangle=0\).
Thus \(E_t\) is the orthogonal projection onto the affine space \(E_t(o)+\operatorname{ran}P_t\).

The projections for \(t\) and \(t^{-1}\) coincide.
Their linear parts agree by taking adjoints.
If \(t\) changes \(x_1\), inversion of \(x_a\) interchanges \(t_a\) with \(t_a^{-1}\) and fixes \(\mathcal H_I\) pointwise whenever \(a\notin I\).
This gives equal weak limits of the translation vectors.
If \(t\) fixes \(x_1\), then \(t_a\) and \(t_b^{-1}\) commute for distinct \(a,b\).
Taking the two weak limits successively shows that the two affine projections commute, since each fixed affine map in the compositions is weakly continuous.
Commuting affine projections with the same linear part coincide, as can be seen by composing them in both orders.

Every \(E_t\) with source \(1\) commutes with **all** the \(E_s\).
Indeed generators with common source and distinct targets commute.
For a pair with one target \(1\) and one source \(1\), we may replace either generator by its inverse for the calculation.
With \([g,h]:=ghg^{-1}h^{-1}\), the two identities needed are
\[
 \begin{aligned}
 [R_{1a}(u),R_{b1}(v)^{-1}]&=R_{ba}(vu)^{-1},\\
 [L_{1a}(u),R_{b1}(v)]&=R_{ba}(vu).
 \end{aligned}                                                       \tag{8}
\]
Here the notation on the right uses the same formula also for the word \(vu\).
For the first identity \(x_b\) is successively sent to
\(x_b v x_1 v^{-1}\), then \(x_b v x_1 u x_a^{-1}u^{-1}v^{-1}\), then \(x_b v u x_a^{-1}u^{-1}v^{-1}\), unchanged by the last step.
For the second, the first two images are
\(x_b v x_1^{-1}v^{-1}\) and \(x_b v x_1^{-1}u x_a u^{-1}v^{-1}\).
The third image is \(x_b v u x_a u^{-1}v^{-1}\), again fixed in the last step.
The other basis elements are fixed by both commutators.
Conjugating by inversion of \(x_b\) gives the cases with left multiplication at \(b\).

For another index \(k\) distinct from \(1,a,b\), applying the first identity in (8) with \(k\) in place of \(1\) expresses \(R_{ba}(vu)^{-1}\) in \(H(\{a,b,k\})\).
Thus for any fixed \(I\) we can choose \(k\notin I\cup\{1,a,b\}\), and when \(a,b\notin I\cup\{1\}\) the commutator disappears after applying \(\pi_I\) by (6).
In detail if \(g,h\) are the chosen signed generators then \(\pi_I gh=\pi_I [g,h]hg=\pi_I hg\).
Taking the successive weak limits and using the equality for inverse projections proves the commutation on projecting to every \(\mathcal H_I\), hence on the entire space.
Also a projection with target \(1\) and right multiplication commutes with every projection with target \(1\) and left multiplication, since these transformations commute on distinct moving indices.
No commutation between different right multipliers at the same target has been used.

### The remaining cross term

Write \(z_t:=E_t(o)\).
Taking successive weak limits in the last inequality of (5) gives
\[
                  \left\|\frac1M\sum_t z_t\right\|^2\le0 .           \tag{9}
\]
For commuting affine orthogonal projections \(E_s,E_t\),
\[
             (I-P_s)z_t=(I-P_t)z_s,\qquad
             \langle z_s,z_t\rangle=\|(I-P_t)z_s\|^2\ge0 .
\]
The first equality follows from the two compositions on \(o\).
For the second use \(P_sz_s=0\) in the inner product and then the first equality.
Taking the inner product of the vanishing sum in (9) with each \(z_t\) of source \(1\) therefore gives \(z_t=0\) for every such \(t\).
The two remaining sums in (9), over right and left multipliers with target \(1\), have nonnegative inner product with one another.
As their sum vanishes, each sum vanishes.

In particular for \(X\) a generator with target \(i\) and source \(j\), one has
\[
              Xo\perp\mathcal H_I\qquad\text{if }i\notin I .       \tag{10}
\]
Indeed move the target to infinity while keeping the source and \(I\) fixed.
The projections of the resulting vectors on \(\mathcal H_I\) are constant by symmetry and their weak limit is zero, using the source \(1\) result after a permutation.
If instead \(i\in I\) and \(j\notin I\), the same reasoning with the source moving gives
\[
                 \sum_{u\in D,\ \epsilon=\pm1}
                     R_{ij}(u)^\epsilon o\ \perp\mathcal H_I .      \tag{11}
\]
Here we used precisely the vanishing sum over the right multipliers.

Take \(X:=R_{21}(u)^\epsilon\), \(Y:=R_{31}(u)^\epsilon\) and \(K:=R_{23}(1)^{-1}\).
We have \(XY=YX\) and \(KYK^{-1}=XY\) by the second calculation for (7), for both signs.
Equation (10) gives \(X^{\pm1}o\perp Yo\).
The quadrilateral \(o,Xo,XYo,Yo\) has equal opposite sides and both diagonal lengths squared are \(\|Xo\|^2+\|Yo\|^2\).
Expanding the squares as in (5) gives \(XYo=Xo+Yo\).
Also \(Y^{\pm1}o\perp K^{\pm1}o\) by (10), since the target of \(K\) is \(2\) and \(Y\) only involves \(1,3\).
We retain the term involving \(X\) and \(K\), both of target \(2\).
By invariance of distance and \((XY)^{-1}K=KY^{-1}\),
\[
 \begin{aligned}
 \|Xo\|^2+\|Yo\|^2+\|Ko\|^2-2\langle Xo,Ko\rangle
   &=\|XYo-Ko\|^2\\
   &=\|Y^{-1}o-K^{-1}o\|^2=\|Yo\|^2+\|Ko\|^2 .
 \end{aligned}
\]
Thus \(\|Xo\|^2=2\langle Xo,Ko\rangle\).
The same \(K\) works for every \(u,\epsilon\).
Summing and applying (11) with \(I=\{2,3\}\) gives \(\sum_{u,\epsilon}\|Xo\|^2=0\).
All right transvections therefore fix \(o\) by permutation symmetry and the left ones do as well by inversion of the target.
This contradicts the limiting mean square one on \(T_{\{1,2\}}\).

We have proved infeasibility for all sufficiently large \(r\).
Run the finite tests in parallel on the even \(r\ge4\) satisfying (1), stopping upon the first certificate of infeasibility.
The exponential in (1) ensures there are arbitrarily large candidates.
This supplies the claimed computation, with no numerical search needed to prove its termination.

### The ambient group and its congruence kernel

Use [Armstrong, Forrest and Vogtmann, AFV08, arXiv v4, Theorem 1, p. 2](../literature/pdf/AFV08--arxiv-v4.pdf#page=2) with \(n=r+2\ge4\).
The generators consist of signed basis permutations and the involution sending the first two basis elements to \(x_2^{-1}x_1,x_2^{-1}\), fixing the others.
Use the finite multiplication table for the entire signed permutation group in clause (9), so no separate presentation of that finite group is needed.
Together with clauses (1)–(8) this gives a presentation uniform in \(n\).
Every indicated transvection can be written in the generators, for instance by enumerating words and comparing their actions on the finite basis by free reduction.
Adjoining the generators of the first free factor and imposing cross commutations gives the presentation of (2).

The polynomial word problem follows from [Schleimer, Sch08, arXiv v1, Theorem 5.2, p. 9](../literature/pdf/Sch08--arxiv-v1.pdf#page=9).
For clarity the same algorithm applies to the present generating tuple.
For a product \(\phi_1\cdots\phi_l\), at step \(h\) give each signed basis letter a rule for its image under the prefix through \(\phi_h\).
Use the word given by \(\phi_h\) on this letter with each symbol replaced by its rule at step \(h-1\).
Thus the final images are given by straight line programs with \(O(l+1)\) rules of bounded length for the fixed rank and generators.
Append the inverse of each original letter to its output and test triviality by [Sch08, Theorem 3.5, p. 7](../literature/pdf/Sch08--arxiv-v1.pdf#page=7).
The auxiliary generators in \(S_r\) are fixed.
The words \(b_j\) increase the input length in the first factor by at most \(2m+1\), and free reduction on either first factor takes polynomial time also when indices are written in binary.
Consequently a fixed polynomial bound for the automorphism algorithm and one for free reduction give the asserted common exponent and a computable factor depending on \(m\).
This concerns the word problem after the data are produced and gives no running time estimate for computing \(r\).

We record the separating representations explicitly.
Use the truncated [Magnus expansion of C393](Yin_C_A0393_v1.md#the-passage-to-free-groups-and-other-separated-groups) on the \(r+2\) basis elements, now written \(y_i\).
In the free associative algebra over \(\mathbb Z\) with all words of degree greater than \(k\) set to zero, send \(y_i\) to \(1+X_i\).
Write this group map as \(\mu_k\).
It separates each nontrivial word eventually, by the nonzero coefficient at the word with one variable for each successive syllable in C393.
For \(\phi\in A_r\) substitute
\[
                        X_i\longmapsto\mu_k(\phi y_i)-1 .
\]
This respects the truncation since the images have zero constant terms.
It sends \(\mu_k(w)\) to \(\mu_k(\phi w)\) for every group word, so the substitutions compose in the required order, have inverses and yield integral matrix representations on the finite word modules.
Every nonidentity automorphism changes some \(y_i\), hence survives for all large \(k\).
Reduction modulo a sufficiently large integer gives a single finite image separating any prescribed finite set.
The free factor has the same separation by left multiplication on its own truncated module and reduction, proving residual finiteness of \(\Lambda\).

On the rational word module use the basis \(3^{-s}w\) for words \(w\) of degree \(s\).
An entry from degree \(s\) to degree \(t\ge s\) is now multiplied by \(3^{t-s}\), and entries to lower degree vanish.
The degree-preserving block is the \(s\)-th tensor power of the matrix on the abelianization, since only the linear terms can contribute, with the trivial action on the constants.
Thus on the automorphism component of \(\Lambda'\) every matrix is integral and congruent to the identity modulo three.
The same rescaling works for left multiplication by the Magnus expansion of the free factor, whose degree-preserving blocks are identities.
Take the direct sum.
This gives the homomorphisms claimed in part 2, using differences of two elements for separation.
The target groups are torsion-free by [the level-three argument in C557](Yin_C_A0557_v1.md#the-specified-acting-group), so \(\Lambda'\) is torsion-free as well.

### The coloring words

Apply the [finite permutation test in C495](Yin_C_A0495_v1.md#a-computable-test-of-the-action-on-a-finite-set) as in [C558](Yin_C_A0558_v1.md#one-choice-of-the-vector-length), with its weak nonhalting bound sufficient.
The alphabet \(B\) includes \(J\), hence \(m\ge1\).
In \(F(p,q)\) the prescribed \(b_j\) freely generate a subgroup, since between successive nonzero powers of \(q\) in the image of a reduced syllable word there is a nonzero power of \(p\).
In particular all letters in \(S\) are distinct and nonidentity in \(\Lambda\).
We now give the words for the rules of [C494](Yin_C_A0494_v1.md#the-finite-list-at-each-pair-of-indices), with \(r\) coordinates and the single target coordinate as the allowed change for each \(S_r\)-generator.

To explain the prescriptions use symbols \(U,V\) for invertible linear maps on a binary vector space, and specialize \(R_{ij}(1),R_{ij}(c),R_{ij}(d)\) and the corresponding left transformations to elementary additions with multipliers \(I,U,V\), respectively.
Only their behavior in the finite model below is needed.
For distinct indices \(i,k,j\) and arbitrary linear multipliers, direct multiplication gives
\[
                  [e_{ik}(P),e_{kj}(Q)]=e_{ij}(PQ).
\]
Thus using \(I,U,V\) one can write an addition with multiplier any prescribed nonempty product of these symbols, by induction on its length for any target and source.
Scalar additions give a word \(t_M\) for each \(M\in\operatorname{GL}_r(\mathbb F_2)\) by elimination as in C494.
For \(0\le j<m\) use the positive product
\[
                       T_j:=U^{m-j} V U^j .                         \tag{12}
\]
In the exact model \(U^m=I\) and \(V^2=I\), so \(T_j=T_j^{-1}\).
Pair the \(r\) coordinates and on each pair apply the two-coordinate diagonal formula of C494 with multiplier \(T_j\) in both positions.
This gives a word \(h_{b_j}\) acting in that model by \(T_j\) on every coordinate.
For the opposite signed letter take the inverse word.

More explicitly take colors \((\eta,F)\) with \(\eta\) a member of the finite list \(\mathcal L\) of alternatives and \(F\in\mathbb F_2^r\).
For a point \(z\) require all of the following.

* For every \(s\in S_r\), \(\eta(sz)=\eta(z)\) and \(F(sz)\) agrees with \(F(z)\) off the target of \(s\).
* For every \(M\) as above, \(F(t_M z)=M F(z)\).
* For every signed \(b\in B^{\pm1}\), \(F(bz)=F(h_b z)\).
* For \(w\in\eta(z)\), \(F(wz)=F(z)\), and \(F(Jz)\ne F(z)\) always.

Take the ball of the largest length used or one, whichever is larger, and enumerate all patterns satisfying these conditions at the root.

### An exact model on a finite quotient

Suppose the machine halts.
Use the nonempty finite permutation model \(X\) of C495, in which each \(b_j\) acts by a permutation \(\beta_j\) of square one and \(J\) acts by a fixed-point-free involution \(\iota\) commuting with them all.
Use
\[
 \widetilde X:=X\times\mathbb Z/m\mathbb Z,\qquad
 P(x,j):=(x,j+1),\qquad Q(x,j):=(\beta_j x,j).
\]
Both \(P,Q\) commute with \(\widetilde\iota(x,j):=(\iota x,j)\).
Let \(U,V\) be their pullbacks by inverse on \(\mathbb F_2^{\widetilde X}\).
Then (12) is the pullback by the inverse of \(P^{-j}QP^j\), acting on slot zero by \(\beta_j\).
This works also when \(m=1\).

As in [the binary table of C494](Yin_C_A0494_v1.md#the-table-of-binary-functions), let \(V_0\) consist of all binary functions \(f\) on \(\widetilde X\) with \(f(\widetilde\iota z)+f(z)\) a constant \(\partial f\).
The map \(\partial\) to \(\mathbb F_2\) is linear and surjective by choosing opposite values on each free pair.
The maps \(U,V\) preserve \(V_0\) and \(\partial\).
Use the nonempty finite set
\[
        Y:=\{(f_i)\in V_0^r:(\partial f_1,\ldots,\partial f_r)\ne0\}.
\]

Put \(\Pi:=\langle P,Q\rangle\le\operatorname{Sym}(\widetilde X)\).
To see that the prescribed action on \(Y\) factors through a finite quotient of **the full ambient automorphism group**, form the finite group
\[
                    U_0:=\mathbb F_2^{\widetilde X}\rtimes\Pi
\]
using pullback by inverse.
Let \(A_r\) act on the whole finite set \(\operatorname{Hom}(F_{r+2},U_0)\) by \(\phi\cdot\psi:=\psi\circ\phi^{-1}\), as in [C483](Yin_C_A0483_v1.md#conjugation-and-finite-actions).
Embed \(Y\) in this set by giving \(x_i\) the value \((f_i,1)\) and \(c,d\) the values \((0,P),(0,Q)\), respectively.
The subgroup \(H_r\) fixes \(c,d\) in the free group.
Each generator or inverse adds to \(f_i\) one of \(f_j,Uf_j,Vf_j\), because the conjugated multiplier acts in the elementary abelian normal subgroup and has order dividing two.
Thus the vectors of differences transform by invertible binary additions, preserving \(Y\).
This gives exactly the specializations used in (12).

On \(X\times Y\) let the \(b_j\) act on the first coordinate by \(\beta_j\), and \(H_r\) on the second coordinate as above.
Use any passing alternative at \(x\) for the value of \(\eta\) and take
\[
                         F(x,f):=(f_i(x,0))_{i=1}^r .
\]
The target condition and all the scalar row rules hold by construction.
Evaluation of (12) in slot zero gives \(F(b_j z)=F(h_{b_j}z)\), also for the inverse because \(\beta_j^2=1\) and \(T_j^2=I\).
The positive loops fix \(x\), and the difference for \(J\) is the nonzero vector \((\partial f_i)\).

Let \(\Pi_A\) be the permutation image of \(A_r\) on the whole homomorphism set and \(\Pi_H\) the image of \(H_r\) there.
For the first factor use the quotient \(F(p,q)\to\Pi\) taking \(p,q\) to \(P,Q\), and let \(\Pi_B\) be the image of the \(b_j\) subgroup.
It acts on slot zero as the given permutations on \(X\).
Now \(\Pi_B\times\Pi_H\) acts on \(X\times Y\).
There is an equivariant map for this subgroup from the left regular set of \(\Pi\times\Pi_A\) to \(X\times Y\).
Indeed each subgroup orbit in the regular set is free, so send one representative to any point and extend by the action.
Pulling the colors back along this map respects every test word, since they use only the indicated subgroup.
This proves the exact assertion on a finite \(\Lambda\)-set even though \(Y\) need not be invariant under all of \(A_r\).
For \(F(B)\) as the first factor simply use its image acting on \(X\).

### The converse on approximations

The group \(H_r\) is infinite since \(R_{12}(1)\) has infinite order.
It is residually finite by (2) and the separating representations above.
On the permutations in the converse use the diagonal construction of [C558](Yin_C_A0558_v1.md#a-finite-presentation-and-the-converse-for-its-quotients).
Take the product with the left regular set of a finite quotient of \(H_r\) separating the ball of radius \(l\) on the \(l\)-th term.
Let \(S_r\) act diagonally, let \(B\) fix the second coordinate and pull back all colors.
Each fixed identity word of \(H_r\) fixes a fraction tending to one on the first coordinate by the hypothesis for \(H_0\), and acts trivially on the second.
A nonidentity word eventually fixes no point on the second.
Thus these permutations give a sofic approximation of \(H_r\) itself, with unchanged commutation and color errors.

Apply [C493](Yin_C_A0493_v1.md#statement) with \(\kappa=r^{-2}\), \(a=1\), the prescribed scalar and multiplier words, positive lists \(L\in\mathcal L\) and the sole forbidden word \(J\).
Inequality (1) gives its strict numerical hypothesis.
We obtain permutation actions on nonempty finite sets with passing fractions tending to one.
The [recovery implication of C495](Yin_C_A0495_v1.md#recovering-a-quantum-strategy-in-the-limit) forces halting.

### Sources and limits

The search of 14 December 2026 UTC concerned finite presentation of elementary groups on free rings, property (T) for Nielsen transformations with coefficients, and polynomial word problems for free group automorphisms.
The [compression in C483](Yin_C_A0483_v1.md#compression-of-the-nielsen-laplacian) treats a different subgroup and its property (T) conclusion assumes property (T) of the coefficient group.
The [Sauer–Schesler criterion, SS26, Theorem 2.7](../literature/pdf/SS26.pdf#page=6) suggested the limit argument.
I checked the generator conditions, Lemma 3.4, Propositions 4.5, 4.8 and 4.9 and the Nielsen calculations in Lemmas 5.6–5.8 in arXiv v2.
The proof here adapts their method with finite distance tests and uses (11) in place of full commutation.
The proof of part 1 is given above independently of the conclusion of their criterion.
I checked the presentation in AFV08 and the statements and automorphism algorithm in Sch08 in the cited editions.
I use the presentation theorem and polynomial complexity of compressed free word testing at statement level, without a full source-proof audit.
The game and row-extraction inputs have the inspection limits of C495, C558 and C493.

## Current assessment

[Selected decision](#decision-reviewed-nielsen-action)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-14T09:12 |
| status | open |
| reason | The Kazhdan bound with conjugated multipliers, the effective choice of the fixed rank and the two coloring implications await review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All three parts, the two choices of the free factor and the uniform word problem bound. |
| argument | [Argument](#argument) | Whole argument, including (1)–(12), finite tests, the limiting projections, the ambient group and both coloring implications. |
| dependency | [AFV08](../literature/pdf/AFV08--arxiv-v4.pdf#page=2) | ArXiv v4, Theorem 1 on the full automorphism group in rank at least four. |
| dependency | [Sch08](../literature/pdf/Sch08--arxiv-v1.pdf#page=7) | ArXiv v1, Theorems 3.5 and 5.2 on compressed free words and the automorphism group. |
| dependency | [C393](Yin_C_A0393_v1.md#the-passage-to-free-groups-and-other-separated-groups) | Truncated Magnus maps separating every fixed nonidentity free word. |
| dependency | [C557](Yin_C_A0557_v1.md#the-specified-acting-group) | Torsion-freeness of the three-adic matrix groups at level three. |
| dependency | [C494](Yin_C_A0494_v1.md#words-to-be-used-in-the-coloring-rules) | Scalar additions, paired diagonal words and the [binary table](Yin_C_A0494_v1.md#the-table-of-binary-functions) with the prescribed differences. |
| dependency | [C495](Yin_C_A0495_v1.md#a-computable-test-of-the-action-on-a-finite-set) | Machine-dependent test, exact permutation model and the [recovery implication](Yin_C_A0495_v1.md#recovering-a-quantum-strategy-in-the-limit). |
| dependency | [C558](Yin_C_A0558_v1.md#one-choice-of-the-vector-length) | Sufficient weak nonhalting bound and the [diagonal action](Yin_C_A0558_v1.md#a-finite-presentation-and-the-converse-for-its-quotients) preserving the color errors. |
| dependency | [C493](Yin_C_A0493_v1.md#statement) | Row separation for \(a=1\), giving passing fractions tending to one. |
| support | [SS26](../literature/pdf/SS26.pdf#page=8) | ArXiv v2, Lemma 3.4, Propositions 4.5, 4.8 and 4.9 and Lemmas 5.6–5.8 for the affine limit method and the ordinary Nielsen calculations. |
| support | [C483](Yin_C_A0483_v1.md#conjugation-and-finite-actions) | Convention for actions on finite tuples via the inverse automorphism. |

### Decision reviewed-nielsen-action

| Field | Value |
| --- | --- |
| date | 2026-12-14T09:39 |
| status | proved |
| reason | The specified projection commutations and the sum over all generators with a common target remove the affine cross term. Infeasibility of a finite test certifies the required constant, and the two enlargements preserve the exact and approximate color tests. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All three parts, the two choices of the free factor and the uniform word problem bound. |
| argument | [Argument](#argument) | Whole argument, including (1)–(12), finite tests, the limiting projections, the ambient group and both coloring implications. |
| dependency | [AFV08](../literature/pdf/AFV08--arxiv-v4.pdf#page=2) | ArXiv v4, Theorem 1 on the full automorphism group in rank at least four. |
| dependency | [Sch08](../literature/pdf/Sch08--arxiv-v1.pdf#page=7) | ArXiv v1, Theorems 3.5 and 5.2 on compressed free words and the automorphism group. |
| dependency | [C393](Yin_C_A0393_v1.md#the-passage-to-free-groups-and-other-separated-groups) | Truncated Magnus maps separating every fixed nonidentity free word. |
| dependency | [C557](Yin_C_A0557_v1.md#the-specified-acting-group) | Torsion-freeness of the three-adic matrix groups at level three. |
| dependency | [C494](Yin_C_A0494_v1.md#words-to-be-used-in-the-coloring-rules) | Scalar additions, paired diagonal words and the [binary table](Yin_C_A0494_v1.md#the-table-of-binary-functions) with the prescribed differences. |
| dependency | [C495](Yin_C_A0495_v1.md#a-computable-test-of-the-action-on-a-finite-set) | Machine-dependent test, exact permutation model and the [recovery implication](Yin_C_A0495_v1.md#recovering-a-quantum-strategy-in-the-limit). |
| dependency | [C558](Yin_C_A0558_v1.md#one-choice-of-the-vector-length) | Sufficient weak nonhalting bound and the [diagonal action](Yin_C_A0558_v1.md#a-finite-presentation-and-the-converse-for-its-quotients) preserving the color errors. |
| dependency | [C493](Yin_C_A0493_v1.md#statement) | Row separation for \(a=1\), giving passing fractions tending to one. |
| support | [SS26](../literature/pdf/SS26.pdf#page=8) | ArXiv v2, Lemma 3.4, Propositions 4.5, 4.8 and 4.9 and Lemmas 5.6–5.8 for the affine limit method and the ordinary Nielsen calculations. |
| support | [C483](Yin_C_A0483_v1.md#conjugation-and-finite-actions) | Convention for actions on finite tuples via the inverse automorphism. |
| review | [Independent finding R531](../audits/reviews/Yin_R_A0531_v1.md#finding) | Both choices of ambient group and the full argument, including the finite search, the uniform complexity bound and the stated external inputs. |
