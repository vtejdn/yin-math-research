---
author: Yin
---

# Rationality on torsion-free abelian subgroups from individual determinant class

On 16 December 2026 UTC I combined the [sparse projection construction](Yin_C_A0732_v2.md#arbitrary-sparse-subsets) with a family of rectangular tests at several scales on each finite orbit.
The delegated researcher who found the projection construction gave a second argument by translating a smaller rectangle many times.
Both arguments address [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) and [A0003](../tasks/Yin_T_A0003_v3.md#contract) at the [interval question in S39](../strategies/Yin_S_A0039.md#intervals-for-powers-of-one-function).
The first proof uses just a single interval at each test.
The second uses one finite field for the auxiliary orbit at each period and works with periods growing quadratically.

## Statement

Assume individual determinant class for every square integral matrix over every discrete group, in the [omitted-zero convention](../tasks/Yin_T_A0006_v2.md#contract).
Use the left regular representation, the group von Neumann algebra \(M_G\) with canonical trace \(\tau\) summed over matrix diagonals, its affiliated algebra \(U_G\), the actual regular closure \(R_K(G)\) of \(KG\) and its closure \(E_K(G)\) in rank distance.
For every torsion-free abelian subgroup \(A\le G\), writing \(k=\overline{\mathbb Q}\),
\[
             E_k(G)\cap U_A=\operatorname{Frac}(kA),\qquad
             E_{\mathbb C}(G)\cap U_A=\operatorname{Frac}(\mathbb C A).
                                                                         \tag{1}
\]
The [complex filtrations of C417](Yin_C_A0417_v1.md#comparing-two-projection-lattices) agree at every such inclusion.
There is no sign condition on any logarithm and no further hypothesis on the cost of selecting intervals.
Conversely a single failure of one of these conclusions implies that some finitely generated group carries an injective positive integral Gram matrix whose omitted-zero logarithm is \(-\infty\).

The qualification on torsion concerns the subgroup \(A\).
Both arguments use auxiliary groups with torsion.
Neither derives (1) from determinant class on torsion-free groups alone.

## A family of nested periods

Start with the eight odd integers \(a_j=10001+2j\) for \(0\le j<8\).
In each round double each of the eight exponents once, in this order, and record the list before each single doubling.
For one such list \(m_j\) let
\[
  N=2^{\sum m_j},\qquad q=\operatorname{lcm}_{j}(2^{m_j}-1).
\]
Index these pairs consecutively by \(i\), and use a prime to denote the next pair.
We have
\[
                      q\mid q',\qquad N^{9/10}\le q\le N,
                         \qquad q'\le q^{6/5}.                      \tag{2}
\]
In fact write the exponents in one round as \(a_j2^{l+\delta_j}\), \(\delta_j\in\{0,1\}\).
For distinct indices their gcd is at most \(28\cdot2^l\), since the odd gcd divides the difference of the original odd integers and at most one extra factor of two occurs.
By the Euclidean algorithm the gcd of \(2^u-1\) and \(2^v-1\) is \(2^{\gcd(u,v)}-1\).
The product of a list divided by its least common multiple is bounded above by the product of all pairwise gcds, by comparing the exponents of each prime with a largest one.
Consequently
\[
    \log_2 q\ge\sum_j m_j-8-28^2\,2^l\ge79000\,2^l .
\]
This gives the first size bound relative to \(N\).
A doubling increases the least common multiple by a factor dividing \(2^{m_j}+1\), with \(m_j\le10015\cdot 2^l\) at that step.
This proves (2).

Use the direct sum of the eight additive fields of orders \(2^{m_j}\) as a binary character space of size \(N\).
Multiply each coordinate by a generator of the corresponding multiplicative group.
Every tuple with all coordinates nonzero has orbit length \(q\), and the combined mass \(\prod_j(1-2^{-m_j})\) tends to one.
The [orbit construction in C732 v2](Yin_C_A0732_v2.md#application-to-the-period-of-a-multiplicative-generator) with one starting point on each of these orbits gives the projections \(P_j\) and infinite-order label \(h\) of [C706 (6)](Yin_C_A0706_v1.md#cost-of-the-interval-projection), with \(\alpha=1/2\) eventually.

For each period separately take all powers of two \(d\) between \(q^{1/8}\) and \(q^{3/8}\), inclusive of either endpoint when available, and put
\[
                         n=\lfloor q/(16d)\rfloor .
\]
Uniformly along this family we have \(nd\ge q/32\) eventually, \(\log q=o(d)\) and \(d=o(n)\).
Selecting the first \(n\) positions on every chosen orbit uses at most
\[
                      Nn/q\le N/(16d)\le N^{1-1/10}
\]
points by (2).
Thus a single fixed rational regular expression with varying group labels gives the exact \(Q=\sum_{0\le j<n}P_j\) by C732.
The same expression works at every scale and every sufficiently late period, with no error term.

## Independence and the determinant comparison

Use the [reduction of C705](Yin_C_A0705_v1.md#a-uniform-support-bound) for the class of all groups.
As in [the proof of C706 (9)](Yin_C_A0706_v1.md#conditional-descent-for-torsion-free-abelian-subgroups), it suffices to treat a unitary \(f\in R_k(G)\cap U_A\) for \(A\) free abelian of finite positive rank and prove directional rationality with a common degree bound for almost every slice in each fixed direction.
Write \(A=N_0\times\langle h\rangle\) for that direction, with \(\theta\in\widehat {N_0}\).
The name \(h\) denotes the group element to be identified with the infinite cyclic generator of the orbit construction.
Use the [rotation field of C706](Yin_C_A0706_v1.md#independence-along-a-subsequence), with the extra parameter there.
The field assertion at each required amalgam follows from [C699](Yin_C_A0699_v1.md#the-gap-on-a-virtually-abelian-subgroup) under the present determinant hypothesis.
Thus one field \(F\) of measurable functions contains \(f\), the base characters and the indicated rotations of \(f\).
It is stable under every rotation in \(\bigcup_i\mu_{q_i}\), where \(\mu_q\) denotes the \(q\)-th roots of unity.
For \(F_q=F^{\mu_q}\) the powers \(1,h,\ldots,h^{q-1}\) form a basis over \(F_q\).

If infinitely many periods have some scale with independent monomials \(h^a f^b\) for \(0\le a<n,\ 0\le b<d\) over \(F_q\), choose one such scale per period.
The Fourier matrix of C706 (2) then has full column rank for almost every \((\lambda,\theta)\) on that subsequence.
Only the [concentration estimate](Yin_C_A0706_v1.md#singular-values-from-concentration-of-the-graph) and [cost calculation](Yin_C_A0706_v1.md#cost-of-the-interval-projection) of C706 are needed now.
They use \(c=1/32\), \(\log q=o(d)\), \(d=o(n)\) and the orbit conditions, independently of any relation between successive scales.
Indeed for each fixed \(B>0\) the positive counts at \(e^{-Bd}\) divided by \(q\) have lower limit at least \(c/100\) after integrating in the wrap variable \(\lambda\), for almost every \(\theta\).
Fatou's lemma gives at least \(c/200\) eventually after also integrating in \(\theta\).
Use \(G*_{A}(N_0\times J)\), where \(J\) is the group with the selected orbits and the expression for \(Q\).
The row \([Q,f Q,\ldots,f^{d-1}Q]\) has positive count at least \(c/400\) at that threshold, since the total orbit mass is at least \(1/2\).
The cyclic power calculation, with \(d\) already a power of two, costs a factor \(1/(2d)\) in trace.
It produces a fixed regular expression with algebraic coefficients whose omitted-zero negative logarithmic integral is at least \(Bc/800\) eventually, for every \(B>0\).
The [integral comparison in C698 (13)](Yin_C_A0698_v1.md#cost-of-a-single-approximation-in-rank) and [uniform bound of C482 (3)](Yin_C_A0482_v1.md#statement) forbid this.
The choice of expression and of the subsequence preceded the choice of \(B\).

It follows that at every sufficiently late period there is dependence at every scale.
As in C706 choose a normalized irreducible factor \(P_{q,d}(X,Y)\in F_q[X,Y]\) of a relation that vanishes at \((h,f)\), choosing a factor that itself vanishes there.
The degrees are below \(n,d\) respectively and the \(Y\)-degree is positive.
Two successive scales \(d,2d\) at this same period have
\[
             n(d)\,2d+n(2d)\,d\le (2+1/2)q/16<q.
\]
The resultant argument of C706 forces one irreducible polynomial to divide the other over this single field, hence they coincide after normalization.
By traversing all the scales we obtain one \(P_q\) satisfying simultaneously
\[
                      \deg_X P_q\le q^{5/8}/8,\qquad
                      \deg_Y P_q<2q^{1/8}.                          \tag{3}
\]
Here the largest scale gives the first bound and the smallest gives the second.

Now \(F_{q'}\subseteq F_q\).
The degree bound on the resultant in \(Y\) between \(P_q\) and \(P_{q'}\) is
\[
               O\big(q^{5/8}(q')^{1/8}+(q')^{5/8}q^{1/8}\big)
                                =O(q^{7/8})<q
\]
eventually by (2).
Thus \(P_q\) divides \(P_{q'}\) over \(F_q\), by the same determinant proof of C706.
No irreducibility of the later factor after scalar extension is needed.
Fix one sufficiently late index \(j\).
In \(F_{q_j}[X,Y]\) all the normalized coefficient translates of \(P_{q_j}\) under \(\mu_{q_i}\) for \(i\ge j\) divide \(P_{q_i}\).
The rotations act on the earlier field because they commute with the earlier rotations.
The translates are irreducible in that ring and distinct ones are nonassociate.
Their number is at most \(2q_i^{1/8}\) by (3), so the stabilizer orders tend to infinity.
By the [Fourier support argument in C706](Yin_C_A0706_v1.md#independence-along-a-subsequence), the coefficients of \(P_{q_j}\) lie in \(F\cap U_{N_0}\).

This is exactly the second alternative in [the directional proof of C706](Yin_C_A0706_v1.md#conditional-descent-for-torsion-free-abelian-subgroups).
There a separable equation gives holomorphic branches on almost every slice.
The separate periods, intervals and logarithmic cost of [C698](Yin_C_A0698_v1.md#intervals-in-group-extensions) apply in that alternative independently of the extra hypothesis of C706.
They give the common degree bound, and [C552](Yin_C_A0552_v1.md#directional-rationality) gives rationality by finite-dimensional interpolation.
This proves (1) by C705.
The same argument on the countable amalgam of copies over \(A\) gives equality of the complex filtrations by [C417 (2)](Yin_C_A0417_v1.md#conclusions), since \(E_{\mathbb C}(A)=\operatorname{Frac}(\mathbb C A)\).
The converse assertion follows by contraposition and [C461](Yin_C_A0461_v1.md#any-jump-and-an-injective-matrix-of-determinant-zero), using the finitely generated support subgroup of a resulting integral Gram matrix.

## An average intersection estimate

Let \(W\) be the column space of a complex \(q\) by \(r\) matrix \(B\) of full column rank, with rows indexed by \(0,\ldots,q-1\).
Suppose some nonzero maximal row minor remains nonzero after any cyclic translation of its row set.
With \(\omega\) a primitive \(q\)-th root of unity and \(Z=\operatorname{diag}(\omega^j)_{j=0}^{q-1}\), every subspace \(U\subseteq\mathbb C^q\) satisfies
\[
             \frac1q\sum_{t=0}^{q-1}\dim(U\cap Z^t W)
                        \le \frac rq\dim U .                         \tag{4}
\]
We verify the required complex diagonal scaling directly.
For attribution, the negative of the real version of the objective below is Barthe's logarithmic determinant objective in [Hardt and Moitra, PMLR 30 (2013), Theorem 18, PDF p. 11](../literature/pdf/HM13.pdf#page=11), inspected on 16 December 2026 UTC.
We do not use their real isotropic position assertion.

For \(x\in\mathbb R^q\) set \(D_x=\operatorname{diag}(e^{x_j/2})\) and
\[
             \Phi(x)=\log\det(B^*D_x^2 B)-\frac rq\sum_j x_j.
\]
Expanding the determinant gives the sum of \(|\det B_J|^2 e^{\sum_{j\in J}x_j}\) over the \(r\)-element row sets \(J\).
Indeed in the expansion by multilinearity all repeated rows give zero and grouping the distinct row choices in all orders gives the two conjugate determinants.
Over the cyclic translates of the specified row set the average of the exponents equals \((r/q)\sum_jx_j\).
Taking a translate at or above the average and the minimum squared minor over these translates gives a finite lower bound on \(\Phi\).
For \(\epsilon>0\) minimize \(\Phi(x)+\epsilon\|x\|_2^2\), which is continuous and tends to infinity at infinity.
The minimizers \(x_\epsilon\) satisfy \(\epsilon\|x_\epsilon\|_2^2=O(1)\) by comparison at zero, so \(\nabla\Phi(x_\epsilon)=-2\epsilon x_\epsilon\to0\).
Expansion by cofactors gives
\[
         \partial_{x_j}\Phi(x)=
          \big[D_x B(B^*D_x^2B)^{-1}B^*D_x\big]_{jj}-r/q .
\]
The matrix in brackets is the orthogonal projection onto \(D_xW\).
Thus its diagonal approaches the constant \(r/q\).
Multiplication by \(D_x\) preserves the intersection dimensions on the left of (4), with \(D_xU,D_xW\) in place of \(U,W\), since \(D_x\) commutes with \(Z\).
Each intersection dimension is bounded above by the ordinary trace of the product of the two projections, by taking an orthonormal basis of the first space starting in the intersection.
Averaging the second projection over the powers of \(Z\) retains just its diagonal.
For \(x=x_\epsilon\), the difference from \((r/q)I\) tends to zero in norm while the first projection has trace \(\dim U\).
This proves (4).

## Many translates at nested periods

Assume individual determinant class for integral matrices on all discrete groups, in the [omitted-zero convention](../tasks/Yin_T_A0006_v2.md#contract).
Use \(k=\overline{\mathbb Q}\), the actual regular closure \(R_k(G)\), the rank closures \(E_k(G),E_{\mathbb C}(G)\) and the affiliated algebra \(U_G\) as in [C706](Yin_C_A0706_v1.md#statement).
For any torsion-free abelian subgroup \(A\le G\) this gives
\[
                 E_k(G)\cap U_A=\operatorname{Frac}(kA),\qquad
                 E_{\mathbb C}(G)\cap U_A=\operatorname{Frac}(\mathbb CA).
                                                                         \tag{5}
\]
Here \(A\) denotes the subgroup under investigation, independent of the auxiliary binary group used for the auxiliary orbits.
We explain the changes to the [argument for C706 (9)](Yin_C_A0706_v1.md#conditional-descent-for-torsion-free-abelian-subgroups).
The reduction by [C705](Yin_C_A0705_v1.md#a-uniform-support-bound) to a unitary \(f\in R_k(G)\cap U_A\) on a finitely generated free abelian subgroup and the final interpolation by [C552](Yin_C_A0552_v1.md#directional-rationality) require no additional interval hypothesis.
Fix a primitive integer direction and write \(A=N_0\times\langle h\rangle\) with \(N_0\) the kernel and \(h\) mapping to one.
Use \(\theta\in\widehat {N_0}\) as the extra parameter, with Haar probability throughout.

Take
\[
       q_i=2^{2^i}-1,\qquad
       n_i=\lfloor q_i^{1/4}\rfloor,\qquad
       d_i=\lfloor q_i^{1/8}\rfloor.
\]
The periods divide one another, \(q_{i+1}=q_i(q_i+2)\), and \(n_i d_{i+1}+n_{i+1}d_i=O(q_i^{5/8})<q_i\) eventually.
Also \(\log q_i=o(d_i)\), \(d_i=o(n_i)\) and \(q_i/d_i\to\infty\).
The [independence argument in C706](Yin_C_A0706_v1.md#independence-along-a-subsequence), with the extra parameter as there, uses only these upper degree bounds, nesting and divergence of \(q_i/d_i\).
Indeed the resultant has degree below \(q_i\), and the stabilizers of the normalized factors have size at least \(q_i/d_i\).
It gives either an infinite subsequence of full-column-rank rectangles or a nonzero polynomial relation of positive degree in \(f\) over \(F\cap U_{N_0}\), with \(F\) the field of rotated functions of C706.
The latter alternative gives the desired uniform directional degree bound by [the second case in C706](Yin_C_A0706_v1.md#conditional-descent-for-torsion-free-abelian-subgroups).
That case uses the holomorphic branches, the separated intervals of C698 and the logarithmic trace cost there, independently of (6) and (7) of C706.

Consider the full-rank alternative and suppress the subsequence index.
Put \(r=nd\), fix \(\rho=1/256\) and take \(M=\lfloor \rho q/r\rfloor\).
On each fiber \((\lambda,\theta)\) the matrix \(B\) has entries
\[
        q^{-1/2}\xi^a f(\xi,\theta)^b,\qquad
            \xi^q=\lambda,\quad 0\le a<n,\quad 0\le b<d .
\]
It has full column rank almost everywhere.
Write the rows as \(\xi=\omega^j x\), \(x^q=\lambda\).
Every minor is a member of the field \(F\) of functions in \(x,\theta\).
Hence each minor is zero almost everywhere or nonzero almost everywhere.
Rotation by \(\omega\) acts on \(F\) and translates the row indices, so the hypotheses of (4) hold almost everywhere.
The same field argument shows that the rank of any concatenation of copies of \(B\) multiplied on the left by \(\operatorname{diag}(\xi^t)\) is constant almost everywhere.
In fact there are only finitely many lists of the required length for each period, and all their ranks can be tested at one common point, with the same ranks for almost all \((\lambda,\theta)\) by Haar pushforward.
On the chosen fiber these diagonal multipliers act on subspaces by \(Z^t\) since the scalar \(x^t\) has modulus one.

Choose \(t_1,\ldots,t_M\) successively in \(\{0,\ldots,q-1\}\).
At step \(j\) use (4) with \(U\) the span of the preceding translates of the columns.
Some choice loses at most \((j-1)r^2/q\) in the dimension added at that step.
Consequently the concatenated matrix \(B_*\) of all \(M\) translates satisfies
\[
            \dim\ker B_* \le M(M-1)r^2/(2q)\le \rho^2 q/2           \tag{6}
\]
for almost every fiber.
In particular this choice precedes the choice of a small singular value threshold.
All diagonal scalings in the proof of (6) are used solely to select the translates by their ranks.

Fix \(A_0>0\) and almost any \(\theta\).
Apply the [compact set construction of C706](Yin_C_A0706_v1.md#singular-values-from-concentration-of-the-graph) to the slice \(f(\,\cdot\,,\theta)\) with threshold parameter \(A_0\) and the total excess measure of the open sets less than \(\rho/1000\).
Before imposing zeros at the bad roots, its estimates (3)–(5) give a subspace of dimension at least \(3r/80\) on which the absolute value of every evaluation off those excess sets is bounded by \(C e^{-2A_0 d}\) times coefficient norm.
The constant \(C\) can depend on the compacts and the slice.
Only \(d=o(n)\) and \(\log(nd)=o(d)\) are needed in these estimates.
Take the direct sum of \(M\) copies of this space in the domain of \(B_*\).
Impose zero at each bad root only on the sum of the \(M\) translated evaluations.
For a set of \(\lambda\) of measure at least \(1/2\) there are at most \(\rho q/100\) such equations by averaging the bad root count.
On the remaining roots the absolute value of the sum is bounded by \(C\sqrt M e^{-2A_0d}\) times the norm of the full input, since all the translation multipliers have modulus one.
The normalized output norm is at most \(e^{-A_0d}\) times the input norm eventually, since \(\log M=O(\log q)=o(d)\).
After subtracting the kernel bound (6), the number of positive singular values below or at this threshold is at least
\[
                 3Mr/80-\rho q/100-\rho^2 q/2\ge \rho q/100
\]
eventually, using \(Mr/q\to\rho\).
The count divided by \(q\), integrated over \(\lambda\), is at least \(\rho/200\) eventually for almost every \(\theta\).
Fatou's lemma gives at least \(\rho/400\) eventually also after integration over \(\theta\).

Form the set \(I=\bigcup_{j=1}^M(t_j+\{0,\ldots,n-1\})\) modulo \(q\).
Keeping only one copy of each exponent in \(I\) for each power of \(f\) preserves the rank of \(B_*\), since the columns removed differ from retained ones only by powers of \(\lambda\).
The product of the matrix with its adjoint decreases in positive order, with the same support, so the positive count at the threshold cannot decrease.
Now \(|I|\le Mn\le\rho q/d\le(q+1)^{1-1/8}\) eventually.
Use the [binary construction](Yin_C_A0732_v2.md#arbitrary-sparse-subsets) for exactly these positions on the nonzero orbit of length \(q\).
The resulting projection \(Q_I\) is one fixed expression over the rationals, with the group and labels varying.

Amalgamate \(G\) over \(A\) with the direct product of \(N_0\) and this orbit group containing \(h\).
For the row with blocks \(f^b Q_I\), \(0\le b<d\), the cyclic model of [C698](Yin_C_A0698_v1.md#intervals-in-group-extensions) is the matrix just obtained with repetitions removed.
Indeed the inputs at positions \(a\in I\) contribute \(\xi^a/\sqrt q\) on a root \(\xi\), and left multiplication by \(f^b\) multiplies that evaluation by \(f(\xi,\theta)^b\).
The nonzero orbit has trace \(q/(q+1)\ge1/2\), so the row has positive singular count at least \(\rho/800\) at \(e^{-A_0d}\).
The [cyclic power construction of C706](Yin_C_A0706_v1.md#cost-of-the-interval-projection) uses only a fixed expression for the input projection, and loses a factor of at most \(4d\) in this count.
It gives a fixed regular expression with algebraic coefficients whose omitted-zero negative logarithmic integral is at least \(\rho A_0/3200\) eventually for every \(A_0>0\).
The [number field comparison of C698 (13)](Yin_C_A0698_v1.md#cost-of-a-single-approximation-in-rank) and [C482 (3)](Yin_C_A0482_v1.md#statement) bound those integrals uniformly under the determinant class assumption, a contradiction.
This excludes the full-rank alternative and proves (5) by the stated reductions.
The [criterion by copies in C417](Yin_C_A0417_v1.md#conclusions) now gives the same equality of complex rank-closure filtrations as in C706.
This is a consequence of individual determinant class on all groups and does not establish that assumption.

## Current assessment

[Selected decision](#decision-reviewed-descent)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-16T02:10 |
| status | open |
| reason | The two proofs use different features of the sparse selectors. Check the family of scales, the common ranks for the translates, removal of repeated columns and both uses of the directional argument without the former interval hypothesis. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both intersections and the filtration comparison under individual determinant class throughout all groups, and the contrapositive for a single injective Gram matrix. |
| argument | [Periods](#a-family-of-nested-periods) | Product of eight binary fields, nested periods (2), and uniform exact selections at all the indicated scales. |
| argument | [Scales](#independence-and-the-determinant-comparison) | Independence contradiction, resultants at a fixed period and between periods, the two degree bounds (3), rotation invariance and final deductions. |
| argument | [Scaling](#an-average-intersection-estimate) | Complex diagonal scaling by a regularized minimum and intersection estimate (4). |
| argument | [Translates](#many-translates-at-nested-periods) | Second proof of (1) using translated small rectangles, the common rank bound (6), the loss on the exceptional roots and the cost of the expression. |
| dependency | [C732 v2](Yin_C_A0732_v2.md#arbitrary-sparse-subsets) | Exact selections of sparse sets on the [auxiliary orbits](Yin_C_A0732_v2.md#application-to-the-period-of-a-multiplicative-generator) with the mixed trace identities. |
| dependency | [C705](Yin_C_A0705_v1.md#a-uniform-support-bound) | Both field reductions, real and imaginary parts and finitely generated free abelian tests for the class of all groups. |
| dependency | [C699](Yin_C_A0699_v1.md#the-gap-on-a-virtually-abelian-subgroup) | The field property on the torsion-free abelian subgroup in every amalgam used. |
| dependency | [C706](Yin_C_A0706_v1.md#independence-along-a-subsequence) | Construction of the rotation field, the basis, determinant and stabilizer arguments, the [concentration estimates](Yin_C_A0706_v1.md#singular-values-from-concentration-of-the-graph), [power implementation](Yin_C_A0706_v1.md#cost-of-the-interval-projection) and [directional argument](Yin_C_A0706_v1.md#conditional-descent-for-torsion-free-abelian-subgroups) under their indicated individual hypotheses. |
| dependency | [C698](Yin_C_A0698_v1.md#intervals-in-group-extensions) | Cyclic model, separated intervals for holomorphic branches and the [number field comparison](Yin_C_A0698_v1.md#cost-of-a-single-approximation-in-rank). |
| dependency | [C482](Yin_C_A0482_v1.md#statement) | Uniform bound at fixed complexity under individual determinant class. |
| dependency | [C552](Yin_C_A0552_v1.md#directional-rationality) | Directional interpolation and the [intrinsic rational field](Yin_C_A0552_v1.md#intersections-and-countable-groups). |
| dependency | [C417](Yin_C_A0417_v1.md#conclusions) | Criterion for equality by countably many copies. |
| dependency | [C461](Yin_C_A0461_v1.md#any-jump-and-an-injective-matrix-of-determinant-zero) | Passage from a failure of individual determinant class to an injective Gram witness. |
| dependency | [Tao](../literature/pdf/Tao11--author-preliminary.pdf#page=126) | Corollary 1.4.47 and [Theorem 1.7.15 and Corollary 1.7.17](../literature/pdf/Tao11--author-preliminary.pdf#page=216) for Fatou's lemma and the slices as in C706. |
| support | [Hardt and Moitra](../literature/pdf/HM13.pdf#page=11) | Theorem 18 for the real objective due to Barthe, only for attribution. |

### Decision reviewed-descent

| Field | Value |
| --- | --- |
| date | 2026-12-16T02:29 |
| status | proved |
| reason | Both independent degree arguments remove the interval hypothesis by the sparse projection theorem. They give both intersections and the filtration comparison under individual determinant class throughout all groups. The proof with translates needs only approximate balancing of the diagonal. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both intersections and the filtration comparison under individual determinant class throughout all groups, and the contrapositive for a single injective Gram matrix. |
| argument | [Periods](#a-family-of-nested-periods) | Product of eight binary fields, nested periods (2), and uniform exact selections at all the indicated scales. |
| argument | [Scales](#independence-and-the-determinant-comparison) | Independence contradiction, resultants at a fixed period and between periods, the two degree bounds (3), rotation invariance and final deductions. |
| argument | [Scaling](#an-average-intersection-estimate) | Complex diagonal scaling by a regularized minimum and intersection estimate (4). |
| argument | [Translates](#many-translates-at-nested-periods) | Second proof of (1) using translated small rectangles, the common rank bound (6), the loss on the exceptional roots and the cost of the expression. |
| dependency | [C732 v2](Yin_C_A0732_v2.md#arbitrary-sparse-subsets) | Exact selections of sparse sets on the [auxiliary orbits](Yin_C_A0732_v2.md#application-to-the-period-of-a-multiplicative-generator) with the mixed trace identities. |
| dependency | [C705](Yin_C_A0705_v1.md#a-uniform-support-bound) | Both field reductions, real and imaginary parts and finitely generated free abelian tests for the class of all groups. |
| dependency | [C699](Yin_C_A0699_v1.md#the-gap-on-a-virtually-abelian-subgroup) | The field property on the torsion-free abelian subgroup in every amalgam used. |
| dependency | [C706](Yin_C_A0706_v1.md#independence-along-a-subsequence) | Construction of the rotation field, the basis, determinant and stabilizer arguments, the [concentration estimates](Yin_C_A0706_v1.md#singular-values-from-concentration-of-the-graph), [power implementation](Yin_C_A0706_v1.md#cost-of-the-interval-projection) and [directional argument](Yin_C_A0706_v1.md#conditional-descent-for-torsion-free-abelian-subgroups) under their indicated individual hypotheses. |
| dependency | [C698](Yin_C_A0698_v1.md#intervals-in-group-extensions) | Cyclic model, separated intervals for holomorphic branches and the [number field comparison](Yin_C_A0698_v1.md#cost-of-a-single-approximation-in-rank). |
| dependency | [C482](Yin_C_A0482_v1.md#statement) | Uniform bound at fixed complexity under individual determinant class. |
| dependency | [C552](Yin_C_A0552_v1.md#directional-rationality) | Directional interpolation and the [intrinsic rational field](Yin_C_A0552_v1.md#intersections-and-countable-groups). |
| dependency | [C417](Yin_C_A0417_v1.md#conclusions) | Criterion for equality by countably many copies. |
| dependency | [C461](Yin_C_A0461_v1.md#any-jump-and-an-injective-matrix-of-determinant-zero) | Passage from a failure of individual determinant class to an injective Gram witness. |
| dependency | [Tao](../literature/pdf/Tao11--author-preliminary.pdf#page=126) | Corollary 1.4.47 and [Theorem 1.7.15 and Corollary 1.7.17](../literature/pdf/Tao11--author-preliminary.pdf#page=216) for Fatou's lemma and the slices as in C706. |
| support | [Hardt and Moitra](../literature/pdf/HM13.pdf#page=11) | Theorem 18 for the real objective due to Barthe, only for attribution. |
| support | [Boundary case](../audits/literature/HM13/Yin_U001.md#hm13-u001) | Why the proof uses only a regularized minimum and the gradient formulas, without assuming attainment in exact radial isotropic position. |
| review | [R684](../audits/reviews/Yin_R_A0684_v1.md#finding) | Independent check of both proofs, field and degree reductions, the simultaneous counts and the injective implication. |
