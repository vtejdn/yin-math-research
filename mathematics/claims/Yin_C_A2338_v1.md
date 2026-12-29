---
author: Yin
---

# Two successive inverse differences with a spectral gap on the first directions

On 29 December 2026 UTC for Yin I continued [S49](../strategies/Yin_S_A0049.md#route) for the torsion-free case of [A0006](../tasks/Yin_T_A0006_v2.md#contract).
A delegated researcher suggested applying the cyclic system in [C2251](Yin_C_A2251_v1.md#closure-under-solving-a-system-of-cyclic-differences) to several first directions at once.
I extend this to fixed affiliated coefficients on the right, allowing the two directions of each product to be noncommuting.
One must now track infinitely many Fourier coefficients even at a single leading pole.

## Statement

### Relations with fixed right coefficients

Use the regular trace and affiliated algebra \(U_G\) of any discrete group \(G\) as in [C764](Yin_C_A0764_v1.md#linear-relations-with-cyclic-functions).
Fix a subgroup \(H\), a finite list of coefficients \(\eta\in U_H\), and a format for
\[
          T(c)=\sum_{i=1}^r A_i^{-1} X_i(c)-X_0(c),\qquad
                  A_i=(1-u_i)^{p_i},\quad p_i\ge1 .                  \tag{1}
\]
Here \(r\ge1\), and the \(X_i\), including \(X_0\), are finite sums of terms
\[
                         c_j x\eta,\qquad
                         c_j x(1-v)^{-d}\eta,\quad d\ge1 .
\]
The exponents are integers, \(c\) is the vector of complex scalar weights, \(x\) is any group label, and the \(u_i,v\) are labels of infinite order.
The second directions \(v\) and the \(x\)'s may vary between terms.
Assume the following in the group under test.

* For \(i\ne j\), \(u_i\) and \(u_j\) have no common nonidentity power, allowing signed exponents.
  For some \(\lambda>0\) the following column operator on \(\ell^2(G)^r\) satisfies
  \[
                 D z=((A_i z_i)_{i=1}^r,\ \sum_i z_i),\qquad
                              D^* D\ge\lambda I.                     \tag{2}
  \]
* For each second direction \(v\), either a nonzero power belongs to \(H\), or there is a positive integer \(N\) such that
  \[
     h v^a h^{-1}=v^b,\quad h\in H,\quad ab\ne0
                  \quad\Longrightarrow\quad
     h v^N h^{-1}=v^{\pm N}.                                        \tag{3}
  \]
  The sign may depend on \(h\).
  The exponents \(a,b\) range over the integers.

If \(T(c)=0\), finitely many word equalities **true** on these labels and named constants in \(H\) imply this relation in every overgroup of the same \(H\) where the designated orders are still infinite.
The target can lose (2), (3) and the separation between first directions.

### Uniform bounds

Fix a positive rational lower bound in (2) and a positive integer \(N\) in (3), this time imposing (3) on every second direction.
Then parts 1–3 of [C2334](Yin_C_A2334_v1.md#uniformity) hold for (1), including the matrix and fixed rational substitution versions.

* Finitely many lists of positive word equalities with associated subspaces determine the complex weight kernel \(K\).
  It is the sum of the subspaces whose lists hold.
* There is a uniform rational \(\gamma>0\) such that, for \(c\notin K\),
  \[
            \tau\mathbf1_{[\gamma\,\operatorname{dist}(c,K),\,\infty)}
                             (|T(c)|)\ge\gamma.                       \tag{4}
  \]
  Use Euclidean distance and the summed trace for matrices.
* With \(H=\{1\}\) and all \(\eta=1\) the lists, rational bases for the subspaces and \(\gamma\) are computable.
  For integral \(c\notin K\) one can replace the threshold in (4) and its lower bound by a fixed computable positive rational.

One can instead impose that for each pair of distinct indices specified positive powers of their first directions freely generate a free group on that pair.
This gives the same uniform conclusions without specifying \(\lambda\).
The entire tuple need not be free, as witnessed by \(a,b,ab\) in the free group on \(a,b\), where each pair is a free basis.
For \(r=1\) the last coordinate of \(D\) already gives a gap.

### Divided residuals

For a combined format satisfying the uniform hypotheses, apply (1) to \(T(n)-Y(m)/q\) with integral weights \(n,m\) and a positive integer \(q\).
If \(Y(m)\ne0\) and the difference has rank less than a fixed \(\rho>0\), it vanishes and \(q\) divides a nonzero value of one of finitely many fixed integral linear forms on \(m\).

In particular fix a nonzero matrix \(P\) over \(U_H\).
In the two tests
\[
           \operatorname{rk}((Z-I/q)P)<\rho,\qquad
           \operatorname{rk}((Z-(1-b)I/q)P)<\rho,\quad |b|=\infty,     \tag{5}
\]
either one forces a uniform bound on \(q\) for the following square \(Z\), with a suitable \(\rho>0\).
Use a bounded number per entry of integrally weighted terms
\[
            S_l(u_i)\,x\, S_m(v),\qquad S_l(g)=\sum_{j=0}^{l-1}g^j,
                  \quad l,m\ge1,                                     \tag{6}
\]
also allowing either sum or both to be omitted.
Use the uniform hypotheses with \(p_i=1\), a fixed bound on \(r\) and common parameters, after moving any outside translations into \(x\) by conjugating the corresponding direction.
The lengths, prefactors, labels and overgroup can all vary.
The bound and tolerance can depend on \(P\), the format bounds and the uniform parameters.
This applies to the kernel projection of a fixed deficient square in the [modular test of C2334](Yin_C_A2334_v1.md#the-arithmetic-consequence).
It does not cover arbitrary products of two geometric sums.

## Argument

### Common cyclic subgroups

It suffices to work on the subgroup generated by the labels and \(H\), using coset copies of regular representations and trace preservation.
In particular any auxiliary group element used there is a word in the allowed constants and labels.
All the Hilbert space calculations also work with arbitrary index sets, since individual square summable vectors have countable support.

First absorb any second direction with \(v^a=h\in H\), \(a>0\), into the right coefficient, using the geometric numerator and \((1-h)^{-d}\).
Among the remaining directions group two together if some \(H\)-conjugate of one has a nonzero power equal to a nonzero power of the other.
This is an equivalence relation by further powering.
In a class conjugate each direction by a member of \(H\) so that all have a common power \(k\), allowing signed exponents.
A conjugation changes the adjacent \(x\) and the coefficient on its right by the corresponding group factors.
Take a further power so that
\[
        J=\langle k\rangle,\qquad
        R=\{h\in H:h k^a h^{-1}=k^b\text{ for some }ab\ne0\}
\]
satisfy
\[
            J\cap H=\{1\},\qquad
                  r k r^{-1}=k^{\sigma(r)}\quad(r\in R).
\]
Indeed the set of elements commensurating an infinite cyclic subgroup is a subgroup, unchanged on taking a nonzero power, by the same transitivity.
Use (3) on the reference direction of the class, so that \(\sigma\) is a homomorphism to \(\{1,-1\}\).
Write \(M=JR=J\rtimes R\).
All of \(J,R,M,\sigma\) can depend on the class.
Rewrite each corresponding term with denominator \((1-k)^d\), expanding the finite Laurent numerator supplied by the geometric sum, also for negative powers.

Use one bounded right multiplier in \(\mathcal N(H)\) invertible in \(U_H\) to make all the resulting right coefficients bounded, as in [C764](Yin_C_A0764_v1.md#reduction-to-disjoint-cyclic-subgroups).
For positive word tests we can undo it in every overgroup.
Denote by \(X\) the resulting column with last component \(X_0\).
By the relation in (1), \(X=D z\) over \(U_G\), with \(z_i=A_i^{-1}X_i\).
By (2) put
\[
                      B=(D^*D)^{-1}D^*,\qquad (DB-I)X=0.              \tag{7}
\]
The entries of \(B\) lie in the reduced group \(C^*\)-algebra, by polynomial approximation on a compact positive interval.

### A leading coefficient space

Suppose \(d\) is the highest remaining order among the second directions.
For a fixed class \(k\) form a Hilbert space with one copy of \(\ell^2(H)\) for each left coset in \(G/M\).
Use the notation \([x,\eta]\) for a vector at \(xM\), linear in \(\eta\), with identifications
\[
            [x k^a r,\eta]=[x,\sigma(r)^d r\eta]\qquad(r\in R).      \tag{8}
\]
These are consistent unitary changes of coordinates since \(k^a r\mapsto\sigma(r)^d r\) is a unitary representation of \(M\).
Left translation on the first variable defines a representation \(\Pi\) of \(G\).
Call the sum of \([x,\eta]\) from the order \(d\) terms \(x(1-k)^{-d}\eta\) the leading vector, including their scalar weights.
Use this definition componentwise for a column and denote the vector for \(X\) by \(b_k\).

Choose a representative \(h_0\) for each right coset \(R h_0\) in \(R\backslash H\).
On the summands of the fibers corresponding to \(\ell^2(R h_0)\), the representation is a copy of the action \(\pi_1\) on \(\ell^2(G/J)\).
Explicitly use
\[
                 [x,\delta_{r h_0}]\longmapsto
                          \sigma(r)^d\delta_{x r J}.                 \tag{9}
\]
Formula (8) makes this consistent, and for fixed representatives of \(G/M\) this maps an orthonormal basis onto a signed orthonormal basis.
Here \(J\) is normal in \(M\).
Thus \(\Pi\) extends to the reduced group \(C^*\)-algebra by the [circle representations of C2251](Yin_C_A2251_v1.md#recovering-a-continuous-vector-on-the-cosets).
Recall that in Fourier coordinates along \(xJ\), left translation acts by \(\pi_z\), using weight \(z^a\) when the change of representatives uses \(k^a\).
It is strongly continuous in \(z\) on the circle, first on finite vectors and then on all vectors.
The group-ring norm bound holds at every point by the direct integral norm and continuity.
These facts apply also to any norm limit of group-ring elements.

### Testing a single pole without truncating its aligned coefficients

We claim that (7) gives
\[
                           \Pi(DB-I)b_k=0.                            \tag{10}
\]
More generally, in a vanishing sum of \(L(1-k')^{-e}\eta\), \(1\le e\le d\), plus bounded terms, take \(L\) in the reduced group \(C^*\)-algebra, \(\eta\in\mathcal N(H)\) and \(k'\) from the normalized classes.
The order \(d\) terms at \(k\) must give zero on summing \(\Pi(L)[1,\eta]\).
This implies (10) on expanding each row, taking \(L\) to include \(x\).

To test (9), right multiply by \(h_0^{-1}\).
In each term at \(k\), keep the Fourier part of \(\eta h_0^{-1}\) on \(R\) exactly and split it by the sign \(\sigma\).
Both parts are bounded by subgroup conditional expectation and translation, since each nonempty sign set is a coset of \(\ker\sigma\).
Write these parts as \(\theta_+,\theta_-\).
The positive part commutes with \(k\), and moving the negative part to the left of the inverse replaces \(k\) by \(k^{-1}\).
This follows first on each group element and then by the bounded intertwining identities in Fourier coordinates, followed by inversion in \(U_G\).
Thus their total contribution in this term is
\[
                L(\theta_+ + (-1)^e\theta_- k^e)(1-k)^{-e}.
\]
The bounded left coefficient has a continuous coset vector along \(J\).
Indeed the Fourier supports in \(R\) use distinct \(J\)-cosets, so we can take those elements as representatives and use \(\pi_z(L)\) on the corresponding constant vectors, with the extra factor \(z^e\).
At \(z=1\) and \(e=d\) this gives exactly (9) applied to \(\Pi(L)[1,\eta]\) in the chosen copy.

Put \(p=\mathbf1_{(\epsilon,2\epsilon]}(|1-k|)\) and scale all \(L^2\) norms by \(\epsilon^{d-1/2}\).
If the sum of those order \(d\) vectors at one is nonzero, the scaled norm of the corresponding aligned terms restricted on the right to \(p\) stays bounded below by a positive constant.
This follows by continuity and \(\tau(p)\asymp\epsilon\) from Haar measure.
The aligned lower orders and the bounded terms tend to zero in this test.

For clarity we give both approximations needed to handle the rest.
Approximate each remaining coefficient on the right by a finite Fourier sum on its support, with \(L^2\) error \(\theta\).
Here the remainder at \(k\) has support outside \(R\), and at all other classes we approximate the entire right coefficient after translation by \(h_0^{-1}\).
For an error term cut the inverse at \(|1-k'|\le\delta\epsilon\), where \(0<\delta<1/2\).
The discarded part of the product has rank \(O(\delta\epsilon)\) by its left spectral cut before applying \(L\).
The retained part, even before right restriction to \(p\), has scaled norm at most
\[
           C\epsilon^{d-1/2}(\delta\epsilon)^{1/2-e}\|\theta\|_2.
\]
Indeed \(J'=\langle k'\rangle\) intersects \(H\) trivially, so the \(L^2\) norm of the truncated function of \(k'\) times \(\theta\) is the product of the norms, by Fourier orthogonality.
The first norm is bounded by the circle integral.

For each monomial \(h\) in the finite approximations move \(h\) to the left, giving \(w=h^{-1}k'h\) with \(\langle w\rangle\cap J=\{1\}\).
This uses the distinct classes or \(h\notin R\) at the tested class.
Use a second cutoff \(|1-w|\le\delta'\epsilon\) on each such term.
The discarded ranks total \(O_{\mathrm{fin}}(\delta'\epsilon)\), with a constant depending on the approximations.
For the retained inverse \(f(w)\),
\[
             \|f(w)p\|_2=\|f(w)\|_2\sqrt{\tau(p)}
                   =O((\delta'\epsilon)^{1/2-e}\sqrt\epsilon)
\]
by the trivial intersection, as in [C2251](Yin_C_A2251_v1.md#separating-the-top-order).
The scaled norms therefore tend to zero for fixed choices.

Intersect \(p\) with the right kernels of all discarded parts.
The trace lost is at most \(C_1\delta\epsilon+C_2\delta'\epsilon\), where only \(C_2\) depends on the finite approximations.
The order \(d\) aligned part has operator norm \(O(\epsilon^{-d})\) on \(p\), with no dependence on the approximations.
Its scaled loss is at most \(C_3\sqrt{C_1\delta+C_2\delta'}\).
First choose \(\delta\) sufficiently small, then the approximation errors sufficiently small for this \(\delta\), then \(\delta'\) sufficiently small for those approximations.
The aligned lower bound survives with room for all the errors as \(\epsilon\) tends to zero, contradicting cancellation.
This proves (10) in each copy of (9).

### Finitely many cosets and removal of the pole

Set \(\xi=\Pi(B)b_k\).
By (10),
\[
                            \Pi(D)\xi=b_k.                             \tag{11}
\]
Every component of \(b_k\) is supported on only finitely many \(M\)-cosets.
On an infinite \(u_i\)-orbit of these cosets remove the unitary changes of fiber coordinates by transport along the orbit.
The \(i\)-th equation is then an ordinary \(p_i\)-th difference with finitely supported right side in a Hilbert space.
On each tail the solution is polynomial by successive summation, and square summability forces both tails to vanish.
On orbits missing the right side this kills the whole solution on any infinite orbit.
The finite orbits meeting the right side also account for only finitely many cosets.

On the other finite orbits the restriction of \(\xi_i\) is invariant under \(\Pi(u_i)\) by normality of \(1-\Pi(u_i)\).
The union of these orbits is invariant, so under (9) this part is supported on finite \(u_i\)-orbits in \(G/J\) in each copy.
No point \(xJ\) can be on finite orbits of two different \(u_i\)'s.
Otherwise nonidentity powers of both belong to the same infinite cyclic group \(xJx^{-1}\), contrary to separation.
Away from the finitely many \(M\)-cosets already accounted for in all components, and those supporting the last row of \(b_k\), these parts sum to zero by the last row of (11).
Their supports in (9) are disjoint there, so they all vanish there.
This proves finite support over \(G/M\).

All resulting fiber coefficients belong to \(\mathcal N(H)\).
Indeed each entry of \(\Pi(B)\) between two such fibers is a norm limit of finite group sums over \(R\) by (8), and it acts on bounded coefficients of \(b_k\).
Choose representatives and lift \(\xi\) to a finite column \(W\) of terms \(x(1-k)^{-d}\eta'\) with those coefficients.
Then \(X-DW\) has zero leading vector at \(k\).
This subtraction preserves (7) and the original relation, since \(BD=I\) and the last row of \(D\) is summation.

In fact vanishing of the leading vector allows an algebraic reduction to smaller order.
At a common representative \(x\), rewrite each \(x k^a r(1-k)^{-d}\eta\) as
\[
                       x k^a (1-k^{\sigma(r)})^{-d} r\eta .
\]
Over the denominator \((1-k)^d\), the numerator between \(x\) and \(r\eta\) is a Laurent monomial with sign, of value \(\sigma(r)^d\) at one.
Replace that monomial by its value there and a multiple of \(1-k\).
The terms of full order cancel by (8), using only an equality of coefficients in \(\mathcal N(H)\).
Repeat over the finitely many classes and orders until all entries of the remaining column are sums of \(x\eta'\).

For this final relation apply [C2333 (4)](Yin_C_A2333_v1.md#positive-word-tests) to the first inverse differences, repeated within each term.
Keep the finitely many true word equalities from that proof.
In earlier steps keep the power equalities, conjugations, coset identifications and individual sign relations used in the actual finite rewritings.
The coefficient equalities are between fixed elements of \(U_H\).
Neither the equations selecting \(B\) nor the Hilbert space argument for existence of the lifts has to be transferred.
Each subtraction of \(DW\) contributes zero identically to (1), and the common right multiplier is invertible.
Reversing the finite steps thus proves the asserted persistence.

### Compact families and effective tests

In the marked group coordinates of [C2334](Yin_C_A2334_v1.md#lists-that-determine-the-relation-space), infinite order, separation and (3) for fixed \(N\) are closed conditions given by individual word tests.
Condition (2) for fixed \(\lambda\) is closed too.
Test on tuples of finite group sums with rational real and imaginary parts.
Each inequality uses only finitely many word answers, and density gives the full lower bound.
For uncountable \(H\), first right multiply by a fixed bounded contraction with affiliated inverse to bound the original right coefficients, retaining the spectral comparison of [C764](Yin_C_A0764_v1.md#uniformity-as-the-group-varies).
Use the countable subgroup generated by their Fourier supports.
All the hypotheses for uniformity pass to this subgroup and the group generated with the labels, including (3) because it is imposed for every \(v\).

For the free pair alternative freeness on the designated powers is also closed by individual word tests.
We verify (2) at each such marking.
Otherwise there exist unit tuples \(z^{(n)}\) with \(D z^{(n)}\to0\).
Each component becomes invariant in norm difference under its generator and hence under every fixed power, by spectral calculus for the first assertion and telescoping for the second.
For a pair of components use their specified powers \(a,b\).
Choose representatives for \(\langle a,b\rangle\backslash G\), and let \(E_a,E_b\) be the disjoint sets where the reduced prefix in this free group begins with \(a^{\pm1},b^{\pm1}\), respectively.
The sets \(a^j(G\setminus E_a)\), \(1\le j\le L\), are disjoint by their initial runs.
Consequently the limsup of the norm of the first component off \(E_a\) is at most \(1/\sqrt L\) for each \(L\), by the stated near invariance.
The same reasoning applies to the second component and \(E_b\).
Every pairwise inner product thus tends to zero.
The squared norm of the last row tends to one, a contradiction.

Apply the compactness and moment proof of [C2334 (5)–(7)](Yin_C_A2334_v1.md#a-lower-spectral-count-from-ordinary-moments) on the indicated closed sets.
Its triangular equations take the successive inverse differences in their actual order and use no commutations.
The finite positive lists proved above keep a basis of the kernel valid in a neighborhood of each point.
The strict moment tests on the unit sphere perpendicular to that kernel give the reverse inclusion and a positive spectral count on a smaller neighborhood.
A finite subcover gives the lists and (4), including the matrix version by taking the entry kernels and comparing with the largest entry distance as in C2334.

For the effective assertion, absorption into \(H\) never occurs and (8) uses just the \(k\)-cosets.
All finite rewritings up to the last application of C2333 use group words and integral linear operations on weights and on the additional coefficients of the lifts.
In the last step one may also solve directly for the remaining column.
Indeed (7) now gives a solution \(z=BX\) in \(L^2\) with group-ring right sides.
Every \(u_i\)-orbit in \(G\) is infinite, so the two-tail argument gives \(z_i\in\mathbb CG\).
The condition \(D z=X\) is checked by finite word equalities and integral linear equations.
Thus every relation lies in a subspace certified by a homogeneous rational linear system with finitely many extra variables, projecting to the original weights.
Every such projected subspace has a rational basis and lies in the actual kernel whenever its positive list holds.

Enumerate these sufficient certificates by guessing words, powers, lifts, collections at common representatives and final group sums, checking each Laurent identity by clearing its one denominator and retaining the group equalities used.
Require every auxiliary inverted direction to be certified as a conjugate of a nonzero power of a designated label.
Guess rational solutions for the extra variables for each rational basis vector, possible by linear elimination.
The finite systems above for a complex basis together give a rational basis of the kernel with such certificates, taking the sum of their projected spaces.
The additional closed constraints on the markings are effectively enumerable for the rational bound or for the specified free pairs.
This is all that changes in the [effective cover and distance argument of C2334](Yin_C_A2334_v1.md#effective-data).

Finally the [rational coordinate argument of C2334](Yin_C_A2334_v1.md#the-arithmetic-consequence) applies to the finite kernels of the combined format.
A small rank forces equality by (4).
Clearing a common denominator in coordinates on the rational span of the images of the weights modulo each kernel gives \(q A n=B' m\ne0\) for fixed integral matrices.
Use all the rows of the finitely many \(B'\).
In (6) expand each sum using \(1-u_i^l\) or \(1-v^m\) and the corresponding inverse.
Move these numerator monomials next to \(x\), producing at most four terms per product, with unchanged inner and outer directions.
For (5) the target is nonzero by the hypothesis on \(P\) and invertibility of \(1-b\) when present.
Its weights are fixed, and only finitely many formats occur, so the claimed bound follows.

## Current assessment

[Selected decision](#decision-reviewed-two-directions)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T13:42 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Persistence, uniform spectral counts, effective tests and the application to integral weights and geometric products. |
| argument | [Argument](#argument) | Cyclic reduction, the leading vector with right coefficients, finite supports, lifting and compactness. |
| dependency | [C2251](Yin_C_A2251_v1.md#decision-reviewed-cyclic-gap) | Circle representations, projection tests and the orbit argument for differences. |
| dependency | [C764](Yin_C_A0764_v1.md#decision-reviewed-cyclic-functions) | Subgroup calculus, Fourier expectations and bounding the fixed right coefficients. |
| dependency | [C2333](Yin_C_A2333_v1.md#decision-reviewed-retained-directions) | Preservation of the last relation with first differences only. |
| dependency | [C2334](Yin_C_A2334_v1.md#decision-reviewed-uniform-fractions) | Moment inequality, effective finite cover, matrix bounds and rational coordinates for the modulus. |

### Decision reviewed-two-directions

| Field | Value |
| --- | --- |
| date | 2026-12-29T13:47 |
| status | proved |
| reason | The two cutoffs in the leading coefficient test keep the whole aligned part before approximation. The sum row and separation of the first directions then give finite lifts. R2307 confirms the signed action, finite word transfer and the uniform and arithmetic consequences with the stated second direction hypotheses. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Persistence, uniform spectral counts, effective tests and the application to integral weights and geometric products. |
| argument | [Argument](#argument) | Cyclic reduction, the leading vector with right coefficients, finite supports, lifting and compactness. |
| dependency | [C2251](Yin_C_A2251_v1.md#decision-reviewed-cyclic-gap) | Circle representations, projection tests and the orbit argument for differences. |
| dependency | [C764](Yin_C_A0764_v1.md#decision-reviewed-cyclic-functions) | Subgroup calculus, Fourier expectations and bounding the fixed right coefficients. |
| dependency | [C2333](Yin_C_A2333_v1.md#decision-reviewed-retained-directions) | Preservation of the last relation with first differences only. |
| dependency | [C2334](Yin_C_A2334_v1.md#decision-reviewed-uniform-fractions) | Moment inequality, effective finite cover, matrix bounds and rational coordinates for the modulus. |
| review | [R2307](../audits/reviews/Yin_R_A2307_v1.md#finding) | Independent inspection of the full proof including the effective and matrix cases and the interfaces of all declared inputs. |
