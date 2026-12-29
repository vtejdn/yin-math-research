---
author: Yin
---

# Cyclic pole transitions and a simultaneous drop of two power sequences at a prime

I obtained this result for Yin on 29 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).
Under \(P Q=2^{-6} Q P\) the \(2\)-adic absolute value of the multiplier is \(64\).
On successive spaces of powers this would give unbounded eigenvalues for a bounded right multiplication.
There is an extra term from powers of \(Q\).
I show that a surviving row with a nonzero multiplier for \(P\) must be matched by an increasingly close row for \(Q\).
This forces a finite test on the poles of \(Q\), with no growth hypothesis on the group.

## Statement

Use the hypotheses and residue coordinates of [C2283](Yin_C_A2283_v1.md#statement).
Thus \(H=\langle g\rangle\) is malnormal infinite cyclic in a countable discrete group \(G\), \(h=xgx^{-1}\) with \(x\notin H\), and \(\langle g,h\rangle\) is torsion-free.
Take units \(P=a(g)^{-1}b,\ Q=c(h)^{-1}d\) in the affiliated algebra for regular convolution, with \(b,d\in R=\mathbb C G\).
The denominators are nonzero polynomials with simple roots, all roots of unity.
Suppose
\[
           S=P Q=\lambda Q P,\qquad \lambda=s/t,\qquad
           s,t\in\mathbb Z,\quad t>1,\quad \gcd(s,t)=1,\quad
           0<|\lambda|\ne1.                                         \tag{1}
\]
Keep the indicated order, in particular for \(\lambda=1/64\).

Use actual poles after separate cancellation.
By C2283 the ordinary cases are excluded and the identity holds in the formal ring adjoining \((1-g^l)^{-1}\) to \(R\) for any common multiple \(l\) of the root orders.
All spans, identities and levels below refer to that ring.
Write \(M_j\) for the words with at most \(j\) inverses and their linear span.
Use principal parts modulo \(R\) indexed by \(G/H,H\backslash G\) at each phase \(\alpha\), with \((g-\alpha)^{-1}\) and first representatives \(1,x\) as in C2283 (2).
A paired phase has nonzero proportional rows for \(P,Q\) on \(H,xH\), respectively.
At all other phases use \(u_\alpha,v_\alpha\) for the scalar multipliers of those rows in \(S\), using zero at a missing pole.
Set both to zero at paired phases as in [C2473 (2)](Yin_C_A2473_v1.md#statement).

For an actual pole \(\alpha\) of \(P\), write \(P_\alpha=e_\alpha(g)P\) using the polynomial selector for this root modulo \(a\).
Likewise \(Q_\beta=f_\beta(h)Q\) uses \(c\).
Use the zero selector for missing poles.
Define a directed graph on the **unpaired actual poles of \(Q\)**, with loops allowed, by
\[
                     \beta\longrightarrow\eta
                 \quad\Longleftrightarrow\quad Q_\beta Q_\eta\notin M_1 .
                                                                        \tag{2}
\]
Thus only the second level of a product of two simple fractions is needed.
A path may repeat vertices.
Define the graph for \(P\) in the same manner.

Under (1), the following are necessary.

1. The graph for \(Q\) has a vertex with **no outgoing edge**.
   More precisely, either there is such a vertex with \(v_\beta\ne0\), or there is a phase \(\alpha\) with \(u_\alpha\ne0\) which is an unpaired actual pole of both members and from which no directed cycle can be reached in the graph for \(Q\).
2. If \(|s|>1\) as well, at least one phase is an unpaired actual pole of both members, with a nonzero row multiplier for at least one member.
   In particular the scaling is excluded then if the two rows are proportional at every shared pole.

Here are stronger conditions giving these tests.
For \(n\ge1\) use the left \(R\)-modules and classes
\[
 \begin{aligned}
    T_n&=R+\sum_{j=1}^n(R P^j+R Q^j),\qquad T_0=R,\\
    w_{n,\alpha}&=[e_\alpha(g)P^n],\qquad
    y_{n,\alpha}=[x^{-1}f_\alpha(h)Q^n]\qquad\bmod T_{n-1}.
 \end{aligned}                                                       \tag{3}
\]
The translation by \(x^{-1}\) puts both vectors at \(H\).
Call a sequence in (3) persistent if it is nonzero for every \(n\).

* At least one of the sequences with its respective multiplier \(u_\alpha\) or \(v_\alpha\) nonzero is persistent.
* If \(w_{n,\alpha}\) is persistent and \(u_\alpha\ne0\), then \(y_{n,\alpha}\) is persistent too.
  At this shared unpaired phase there is no path to a directed cycle in **either** graph.
  For every prime \(p\mid t\) the quotient norms constructed below satisfy, for all large \(n\), with a fixed \(C_0>0\) and nonzero scalars \(k_n\),
  \[
  \begin{aligned}
    \|w_{n,\alpha}-k_n y_{n,\alpha}\|
       &\le C_0|\lambda|_p^{-n}\|w_{n,\alpha}\|,\\
    \max(\|w_{n,\alpha}\|,\|y_{n,\alpha}\|)
       &\le C_0^n|\lambda|_p^{-n(n-1)/2}.                            \tag{4}
  \end{aligned}
  \]
  The norms separate these finite expressions modulo the actual algebraic spans in (3).

This does not exclude all instances of (1) or settle the determinant bounds.

## Argument

### The two spaces of leading powers

Write \(u=u(g),v=v(h)\) for the interpolating polynomials and take all paired phases for \(\Gamma\) in [C2473 (2)](Yin_C_A2473_v1.md#statement).
We use only the principal part construction there,
\[
                 S=uP+V Q+L=U P+v Q+L',\qquad V,U,L,L'\in R.          \tag{5}
\]
It follows from C2283 and the interpolation in [C2305](Yin_C_A2305_v1.md#three-inputs) independently of the order of the moduli in (1).

Right multiplication by either \(P\) or \(Q\) sends \(T_j\) into \(T_{j+1}\).
In fact \(P^n Q,Q^n P\in T_n\), and for \(n\ge2\)
\[
      P^n Q\equiv\lambda^{n-1}u P^n,\qquad
      Q^n P\equiv\lambda^{-n} v Q^n
                       \pmod{T_{n-1}} .                              \tag{6}
\]
For the first identity write \(\lambda^{n-1} S P^{n-1}\), using the first expression in (5) and induction.
For the second use \(\lambda^{-n}S Q^{n-1}\) and the other expression.
The base \(n=1\) for membership is (5).
Consequently each sequence in (3) stays zero once it has vanished, by right multiplication by its own member.
At a paired phase the selectors give \(P_\alpha\in R+R Q,\ Q_\alpha\in R+R P\) by proportionality.
Both sequences therefore vanish from \(n=2\) by the same membership.

If no sequence with nonzero multiplier persists, then for a sufficiently large \(m\),
\[
                                 T_m S\subset T_m .
\]
Indeed \(P^m S=P^{m+1}Q\) and \(Q^m S=\lambda^{-m} P Q^{m+1}\) reduce by (6) and the vanishing at \(m+1\).
Smaller indices use membership alone.
For the row list \(\mathcal L=(1,P,Q,\ldots,P^m,Q^m)\), every entry times \(S\) is then a fixed left \(R\)-combination of the entries.
Hence \(\mathcal L S^n\) stays in \(M_m\).
Use the least level \(j\) containing all sufficiently late lists.
Infinitely often there is a nonzero coordinate in \(M_j/M_{j-1}\), taking \(M_{-1}=0\), since \(S\) is a unit after evaluation.

For clarity apply the integral basis of [C2281 (9)](Yin_C_A2281_v1.md#an-integral-basis-and-the-lengths-of-its-labels) and the specialization argument of [C2283](Yin_C_A2283_v1.md#a-monic-recurrence-for-one-member).
On this quotient left group translations permute the basis, so iterating the fixed matrix gives at most exponential growth on every specialization disk and every branch there.
For \(|\lambda|<1\) take \(\mathcal L P^n Q^n=\lambda^{n(n-1)/2}\mathcal L S^n\).
For \(|\lambda|>1\) use \(\mathcal L Q^n P^n=\lambda^{-n(n+1)/2}\mathcal L S^n\).
The coordinates thus decay faster than every exponential, since the multiplier is rational.
The original words have \(2n+O(1)\) fixed factors.
In a power basis over a purely transcendental extension of \(\mathbb Q\) for the fixed data, their multiplication matrices therefore clear by a fixed polynomial denominator to that power, giving integer polynomials of degree \(O(n+1)\) by integral reduction.
As in C2283, the disks avoid the fixed poles and the discriminant, and denominators, branch inversion and coefficient recovery by Cauchy estimates cost at most exponentially in \(n\).
This forces every cleared coefficient on that level to vanish eventually, a contradiction.
This proves the first assertion about persistence.

### A norm on the formal ring

Take a finitely generated coefficient field over \(\mathbb Q\) containing the fixed data of (1), (3), (5) and all \(l\)-th roots of unity.
Use an embedding into a finite extension \(K\) of \(\mathbb Q_p\).
For existence, send a transcendence basis to algebraically independent elements of \(\mathbb Q_p\), possible by uncountability and successive countable algebraic closures, then adjoin the required algebraic roots.
Use the absolute value extending \(|p|_p=1/p\).
For example the absolute field norm to \(\mathbb Q_p\) raised to the reciprocal extension degree gives it.
Indeed that multiplicative function is comparable to the maximum coordinate norm by compactness of the coordinate unit sphere and homogeneity.
Applying this comparison to the binomial expansion of high powers of a sum and taking roots gives the ultrametric inequality.
The same comparison gives completeness.
All original span tests on finite vectors are unchanged by extension from the coefficient field to \(K\) or to \(\mathbb C\).
Any expression uses only finitely many translates, so this follows from ordinary linear systems over the coefficient field.

Over \(K\) take the simple basis of [C2303 (5)](Yin_C_A2303_v1.md#keeping-the-pole-sets-separate), using arbitrary fixed representatives,
\[
            z_0 (g-\xi_1)^{-1} z_1\cdots(g-\xi_j)^{-1} z_j .
\]
Its construction works over the indicated field since the roots are present and distinct.
Here \(z_0\) represents \(G/H\), the interior labels represent \(H\backslash G/H\) and \(z_j\) represents \(H\backslash G\).
A trivial interior label requires equal adjacent phases.
Use ordinary group labels in level zero.
Put
\[
       D=\max\big(\{1\}\cup\{|\xi-\eta|_p^{-1}:
                       \xi\ne\eta,\ \xi^l=\eta^l=1\}\big).
\]
Fix a real \(\rho>D^2\).
Use the maximum over coordinates of the coefficient absolute value times \(\rho^j\) at level \(j\).

A group translation has norm one.
On the positive levels its part preserving the level permutes first cosets for a left translation, with scalar factors of absolute value one, and similarly for the last cosets on the right.
The terms lowering the level have norm at most \(\epsilon=D/\rho\) relative to the input.
Indeed moving powers through a simple inverse gives a unit phase and an ordinary correction with integral sums of phases.
Meeting distinct phases costs at most \(D\) per deleted inverse by partial fractions.
During normalization each such correction or division deletes at least one inverse.
The ultrametric inequality removes any dependence on the number of terms.
The same calculation on concatenating two words, starting at their combined level, makes the norm submultiplicative.
In particular right \(P,Q\) have fixed finite operator norms.

### Algebraic separation in the quotients

Use the quotient norm modulo \(T_i\) over \(K\), equivalently the norm after completing and dividing by its closure.
We first verify that an algebraic vector of distance zero belongs to \(T_i\).
This step alone gives no uniform estimate in \(i\).

Start by removing \(R\), now with coefficients in \(K\).
Obtain \(T_i/R\) by adjoining the left translates of one vector at a time in increasing order of the powers, using all the selected vectors in (3).
The selectors sum to one modulo the denominator, and multiplying a power by that denominator on the left gives a left multiple of the preceding power.
Each new vector \(z\) thus satisfies \((g-\beta)z=0\) modulo the earlier submodule \(B\), where \(\beta\) is its phase.
The \(x^{-1}\) in (3) is used here.

Filter the algebraic quotient by the images of the \(M_j\).
On each successive level before any adjunction we have direct sums of spaces of finitely supported vectors on \(G/H\), with a multiplicity space of remaining labels for each first phase \(\xi\).
Translation permutes cosets with phase weights, and \(g\) acts at \(H\) by \(\xi\).
Inductively, adjunctions only remove a finite dimensional subspace in each multiplicity space, the same at every coset.
In fact if \(z\ne0\) modulo \(B\), take the least level \(j\) representing its class.
On that quotient level, annihilation by \(g-\beta\) forces support on \(H\) with first phase \(\beta\).
All other \(g\)-orbits are infinite by malnormality.
Its translates by coset representatives are independent there and span all translates of the class already in the algebraic quotient, since \(g z=\beta z\) there.
Thus adjoining them removes exactly the one indicated multiplicity direction at that level, with no new elements on lower levels.

In particular on each original level the subspace removed by all these steps is closed relative to finite vectors.
It consists of a fixed finite dimensional space of finite rows at each coset, separately for each first phase.
Moreover a vector in it has a lift in the final submodule on that and lower levels with norm at most a fixed multiple of its norm.
Choose lifts of a basis at \(H\), translate them, and use the bounded coordinate maps for that finite basis and the ultrametric inequality.
These lifts exist by the description of successive quotient levels.

If a finite vector is approximated by the submodule, start at a level containing that vector and the submodule, which exists since there are finitely many generators.
Its top coordinates belong to the removed space.
Subtract a fixed lift from the vector and the approximants, then remove the remaining top coordinates of the approximants by lifts tending to zero.
Descending proves membership as claimed.

### A uniform estimate on primitive vectors

We next give an estimate independent of the number of adjunctions.
The completed quotient after any finite number of them can be represented isometrically by a space of coordinates tending to zero in the weighted norm, obtained by deleting whole copies of \(G/H\) from the starting basis modulo \(R\).
In these coordinates every left group translation differs by at most \(\epsilon\) in operator norm from the original permutation with phase weights on the remaining copies.

To prove this, start with the norm computation above.
In the current quotient let \(z\ne0\) satisfy \(g z=\beta z\).
Call such a vector primitive at \(\beta\).
Away from \(H\) the norm of its coordinates is at most \(\epsilon\|z\|\).
Indeed a bilateral shift with unit weights minus \(\beta\) preserves the maximum norm on vectors tending to zero, by taking a boundary of the set where the maximum is attained.
At \(H\) the coordinates for phases different from \(\beta\) have norm at most \(D\epsilon\|z\|\) by the diagonal action there.
Hence some coordinate at \(H\) of phase \(\beta\) attains \(\|z\|\).

Delete the entire copy of \(G/H\) of this coordinate.
For each coset use its chosen representative to translate \(z\).
On the copy being deleted these translates have the chosen coefficient on the corresponding diagonal up to unit factors and errors of weighted norm at most \(\epsilon\|z\|\).
Indeed all terms of \(z\) away from \(H\) and the errors of the action have this bound.
Thus the matrix from coefficients of these translates to the deleted coordinates is invertible on sequences tending to zero, by the geometric series after normalizing the diagonal.
The series of translates for such coefficients converges, with norm exactly \(\|z\|\) times the maximum coefficient norm, as seen on the deleted copy.
Its image is the closed span of the orbit, using \(g z=\beta z\).
Subtracting a series of translates to clear the copy is a projection of norm at most one onto the remaining coordinates.
The quotient norm there is the original norm since the projection is contractive and fixes those vectors.
The permutation part of every translation preserves the remaining coordinates, so the error after projection is still at most \(\epsilon\).
This proves the assertion by induction, skipping zero classes.

In particular, for a list of nonzero primitive vectors \(z_\beta\) at distinct phases in the same quotient, the norm of
\[
                             \sum_{\beta,r}d_{\beta,r} r z_\beta
\]
is \(\max_{\beta,r}|d_{\beta,r}|_p\|z_\beta\|\), with \(r\) distinct coset representatives for each \(\beta\).
Indeed the norm of each translated vector is attained on its own coset and phase, with the complement bounded by \(D\epsilon\|z_\beta\|<\|z_\beta\|\).
Thus if a primitive vector \(w\) at \(\alpha\) is approximated by this sum within \(\eta\|w\|\) for \(0<\eta<1/D\), then
\[
                       \|w-d_{\alpha,1}z_\alpha\|
                                      \le D\eta\|w\| .                \tag{7}
\]
To see this apply \(g-\alpha\) to the error.
On coefficients off \(H\) it acts by bilateral shifts with unit weights minus \(\alpha\), and at \(H\) by \(\beta-\alpha\).
Here the orbit formulas are exact by primitivity.
The norm formula bounds all coefficients times their vector norms except the indicated one by \(D\eta\|w\|\).
In particular for \(w\ne0\) the indicated vector must occur, and its multiple has norm \(\|w\|\).

### Comparing the two powers

Suppose \(w=w_{n,\alpha}\) is persistent with \(u_\alpha\ne0\).
Choose an algebraic representative modulo \(T_{n-1}\) of norm at most \(2\|w\|\).
The norm is positive by algebraic separation.
Multiply the representative on the right by \(Q\).
By (6) and \(T_{n-1}Q\subset T_{n-1}+R Q^n\), the class of this product is
\[
                     \lambda^{n-1}u_\alpha w+\text{a left multiple of }Q^n .
\]
The extra multiple is a finite sum of translates of the \(y_{n,\beta}\) by (3), with scalars, since all these classes are primitive when nonzero.
The product class has norm at most \(2\|Q\|\|w\|\).
Divide by the displayed scalar and apply (7) with
\[
                     \eta=\frac{2\|Q\|}{|u_\alpha|_p|\lambda|_p^{n-1}} .
\]
It tends to zero.
This proves the first inequality of (4), including \(\|w\|=|k_n|_p\|y_{n,\alpha}\|\), and persistence of the latter sequence.
In particular \(\alpha\) is shared and unpaired.

Multiply the small difference in (4) on the right by \(P\) and by \(Q\) in turn, passing to the quotient by \(T_n\).
Both maps have norms bounded independently of \(n\), since they take \(T_{n-1}\) into \(T_n\).
The mixed terms vanish by (6) and membership.
The two outputs are \(w_{n+1,\alpha}\) and \(-k_n y_{n+1,\alpha}\), respectively.
Each sequence therefore gains a factor at most a fixed constant times \(|\lambda|_p^{-n}\) at every sufficiently large step.
Iteration proves the second inequality of (4).

### The finite graphs

At level \(n\), a product \(Q_{\beta_1}\cdots Q_{\beta_n}\) has a particularly simple expansion.
Write each simple row at phase \(\beta\) as \(x(g-\beta)^{-1}r_\beta\) modulo \(R\).
The first label is \(x\), the last vector is \(r_{\beta_n}\) in its row coordinates, and each interior vector is obtained separately from \(r_{\beta_i} x\) by reduction to double cosets at phases \(\beta_i,\beta_{i+1}\).
Indeed ordinary corrections drop the level, the two moved powers at a nontrivial double coset contribute just their two phase factors, and on the trivial double coset unequal phases give zero at this level.
The coefficients are products of the entries of these vectors.
An interior vector is nonzero exactly when the corresponding two factors have nonzero second level, since the final row is nonzero.
Distinct phase lists occupy disjoint coordinates.
The same description applies to \(P\), using first label \(1\).

Any directed path from \(\alpha\) with \(n\) vertices in (2) therefore gives a level \(n\) coordinate of \(x^{-1}f_\alpha(h)Q^n\) of absolute value at least \(c_0^n\) for some fixed \(c_0>0\).
Use the least nonzero absolute value in the finite collections of interior and terminal vectors, reduced to at most one.
Here the decomposition into selectors is valid modulo ordinary terms, which cannot reach this level.
Since \(T_{n-1}\subset M_{n-1}\), this bounds \(\|y_{n,\alpha}\|\) below by \(\rho^n c_0^n\).
The same holds for \(w_{n,\alpha}\) with paths in the other graph.
Inequality (4) consequently forbids paths to cycles in both graphs at that phase.

Finally every edge in (2) satisfies
\[
                               v_\beta=\lambda v_\eta .              \tag{8}
\]
Compare \(P Q^2=\lambda Q S\) at level two.
By (5) the left side has the same second level as \(v Q^2\).
On the right use the arrays of \(S\) at the unpaired phase \(\eta\).
The term with \(P_\eta\) gives no second level, since \(Q a(g)^{-1}\in M_1\) by [C2305 (5)](Yin_C_A2305_v1.md#three-inputs), and \(P_\eta=a(g)^{-1}e_\eta(g)b\).
Thus the two coefficients of the nonzero part of \(Q_\beta Q_\eta\) give (8).

If any \(v_\beta\ne0\), following successors keeps the values nonzero and cannot revisit a vertex by (8).
This gives a terminal vertex with nonzero value.
If all vanish, persistence forces some \(w_{n,\alpha}\) with \(u_\alpha\ne0\), so the second alternative of assertion 1 holds and also gives a terminal vertex.
For assertion 2, persistence with nonzero \(u_\alpha\) already gives a shared unpaired phase.
For persistence with nonzero \(v_\alpha\) use the same proof with members interchanged and multiplier \(\lambda^{-1}\), which now has a denominator prime.
The row scalars are interchanged and scaled by \(\lambda^{-1}\), and the change of first representative does not affect persistence.
This proves both assertions.

## Current assessment

[Selected decision](#decision-reviewed-prime-power-comparison)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T22:57 |
| status | open |
| reason | Independent verification is pending for the algebraic and uniform quotient estimates, the comparison at a denominator prime and both finite tests. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Necessary pole transitions, persistence, simultaneous estimates at a prime and the test for the reciprocal multiplier. |
| argument | [Argument](#argument) | Power modules, separation on finite expressions, uniform norms after successive orbit quotients, comparison and detection by paths. |
| dependency | [C2283](Yin_C_A2283_v1.md#decision-reviewed-conjugate-residues) | Ordinary case, formal lift, residue arrays and specialization of a fixed list on a highest surviving level. |
| dependency | [C2473](Yin_C_A2473_v1.md#decision-reviewed-finite-paired-lists) | Row multipliers with all paired phases selected and the principal part identities independent of the order of the moduli. |
| dependency | [C2305](Yin_C_A2305_v1.md#decision-reviewed-conjugate-inverse-counts) | Interpolation for the two expressions of the product and the single inverse formula for the opposite denominator. |
| dependency | [C2281](Yin_C_A2281_v1.md#decision-reviewed-double-coset-lengths) | Integral basis of the formal ring, its quotient action and integral reduction of fixed words. |
| dependency | [C2303](Yin_C_A2303_v1.md#decision-reviewed-separate-pole-sets) | Simple basis, malnormal orbit structure and normalization including trivial interior cosets. |

### Decision reviewed-prime-power-comparison

| Field | Value |
| --- | --- |
| date | 2026-12-29T23:00 |
| status | proved |
| reason | The uniform quotient estimate forces a second persistent sequence and simultaneous decay at a denominator prime. Independent review confirms the separation of algebraic classes and both graph consequences. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Necessary pole transitions, persistence, simultaneous estimates at a prime and the test for the reciprocal multiplier. |
| argument | [Argument](#argument) | Power modules, separation on finite expressions, uniform norms after successive orbit quotients, comparison and detection by paths. |
| dependency | [C2283](Yin_C_A2283_v1.md#decision-reviewed-conjugate-residues) | Ordinary case, formal lift, residue arrays and specialization of a fixed list on a highest surviving level. |
| dependency | [C2473](Yin_C_A2473_v1.md#decision-reviewed-finite-paired-lists) | Row multipliers with all paired phases selected and the principal part identities independent of the order of the moduli. |
| dependency | [C2305](Yin_C_A2305_v1.md#decision-reviewed-conjugate-inverse-counts) | Interpolation for the two expressions of the product and the single inverse formula for the opposite denominator. |
| dependency | [C2281](Yin_C_A2281_v1.md#decision-reviewed-double-coset-lengths) | Integral basis of the formal ring, its quotient action and integral reduction of fixed words. |
| dependency | [C2303](Yin_C_A2303_v1.md#decision-reviewed-separate-pole-sets) | Simple basis, malnormal orbit structure and normalization including trivial interior cosets. |
| review | [R2447](../audits/reviews/Yin_R_A2447_v1.md#finding) | All power spaces, quotient estimates, persistence and paths, with the reciprocal case. |
