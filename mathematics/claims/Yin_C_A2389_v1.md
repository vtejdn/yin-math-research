---
author: Yin
---

# Testing changes of exponent in the subgroup seen by a double coset

On 29 December 2026 UTC for Yin on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) I considered successive differences with fixed right coefficients as in [C2345](Yin_C_A2345_v1.md#statement).
A coefficient subgroup can conjugate unequal absolute powers even when the offending conjugators play no part in the relation.
A Gram matrix reduces the test to a subgroup intersection.
I also allow commuting first products and overlapping cyclic returns by a support argument for the leading equations.

## Statement

### Exact equations

Fix a subgroup \(H\) of a discrete group \(G\), using the regular trace and affiliated algebra \(U_H\) as in [C764](Yin_C_A0764_v1.md#linear-relations-with-cyclic-functions).
Use first products and an integral matrix \(R\) as in [C2387](Yin_C_A2387_v1.md#several-output-rows).
Thus
\[
  A_i=\prod_j(1-u_{ij})^{p_{ij}},\qquad
  D z=((A_i z_i)_i,Rz),\qquad D^*D\ge\lambda I,\quad\lambda>0 .         \tag{1}
\]
Here \(1\le i\le r\), all directions have infinite order, \(p_{ij}\) are positive integers and the first directions commute within each nonempty list.
Use the position condition of C2387 for several rows, with \(V=\langle v\rangle\) for each second direction \(v\) below.
In particular for \(R=(1,\ldots,1)\) at each conjugate of such a cyclic subgroup allow at most two lists with a power in it and, when there are two, only one direction in each, with arbitrary multiplicity.

Take a column \(X\) with entries \(X_i\) and a final block \(X_0\) the size of the output of \(R\).
Use finite sums of terms
\[
                  c_j x\eta,\qquad c_j x(1-v)^{-d}\eta,
                  \qquad d\ge1,\quad x\in G,\quad\eta\in U_H ,          \tag{2}
\]
with scalar weights \(c_j\) and positive integral orders.
Set
\[
             L=\langle u_{ij}\rangle,\qquad
             K=\langle L,\ x v x^{-1}\text{ from all second terms}\rangle .
\]
For a subgroup \(J\) and an infinite-order element \(w\), use the condition
\[
   \mathcal E(J,w):\quad
     h w^a h^{-1}=w^b,\ h\in J,\ ab\ne0
                     \quad\Longrightarrow\quad |a|=|b|                 \tag{3}
\]
for integer \(a,b\).
Require for each second term at least one of
\[
  \boxed{\quad \mathcal E(L,xvx^{-1}),\qquad
          \mathcal E(H\cap x^{-1}Kx,v).\quad}                           \tag{4}
\]
Then every equality
\[
              T(c)=R(A_i^{-1}X_i(c))_i-X_0(c)=0                        \tag{5}
\]
is implied by finitely many true word equalities on the labels and constants in \(H\).
The destination must retain the same \(H\), its coefficients, the infinite orders and the within-list commutations.
The gap, the position condition and (4) are only needed in the starting group.
For this exact implication one may also allow a return \(v^a\in H\), \(a\ne0\), as a third alternative for each term.

One can first expand any second denominator to a positive power of its direction, using its geometric numerator and absorbing all numerator powers next to \(x\).
Test (4) on the expanded list with the resulting \(K\).
One can also split off any blocks of terms lying in disjoint unions of the double cosets \(KxH\), then recompute \(K\) and apply the tests within each block.
For clarity, here a term is assigned to the double coset of its \(x\), with or without a second denominator.
These options can be iterated finitely many times.

### Uniform and arithmetic conclusions

Fix the formats and all \(\eta\), allowing the other labels, overgroups and weights to vary.
Use a fixed rational gap bound in (1), the position condition and (4) throughout.
One may use a fixed finite set of permitted expansions and block decompositions, requiring one to work at each marking, and using the first lists unchanged.
Do not use the third alternative of a return for this uniform claim.
Then finitely many lists of positive word equalities with associated subspaces determine the complex weight kernel as in [C2334](Yin_C_A2334_v1.md#uniformity).
There is a uniform rational \(\gamma>0\) with
\[
    \mathrm t\mathbf1_{[\gamma\,\operatorname{dist}(c,\ker T),\infty)}
                             (|T(c)|)\ge\gamma\quad(c\notin\ker T),    \tag{6}
\]
using summed trace and Euclidean distance.
These assertions include finitely many systems stacked as a matrix with common weights and fixed rational substitutions.
For trivial \(H\) and \(\eta=1\) throughout one can compute the word tests, rational bases and \(\gamma\).
In a combined format for \(T(n)-Y(m)/q\) with integer weights and positive integer \(q\), a sufficiently small rank forces equality, and for \(Y(m)\ne0\) forces
\[
                    q\mid L_j(m)\ne0
\]
for one of finitely many fixed integral linear forms.

For a sum row with at most two singleton first lists with arbitrary multiplicities, the [small-rank subspaces and divisibility assertions of C2340](Yin_C_A2340_v1.md#statement) hold under the same test (4) without (1)'s gap.
In particular its denominator bound against a target of rank at least a fixed \(\delta>0\) holds with a small rank tolerance.
These tests can be applied to products of geometric sums after expansion, with the position and subgroup hypotheses tested on the resulting format.
This does not treat every case of simultaneous scaling on the two sides.

## Argument

### Restriction to an intersection

Work first without the optional expansions.
In the fixed equation (5) write each contribution as \(f_j x_j\eta_j\) with \(f_j\) a column over \(U_K\).
Indeed the inverse of the second difference goes to the left of \(x_j\) using \(x_j v_j x_j^{-1}\), and all first inverses are over \(L\).
The column includes the scalar weight, sign and its prescribed output entries.

The relation splits over \(Kx_jH\).
To see this take a common bounded left multiplier in \(\mathcal N(K)\) invertible in \(U_K\) making all entries of the \(f_j\) bounded, and similarly a common right multiplier over \(H\) for the \(\eta_j\).
For a finite family \(a\) the left multiplier can be taken to be \((1+\sum a a^*)^{-1/2}\), using the adjoint form of the [bounded reduction in C158 v3](Yin_C_A0158_v3.md#subgroup-and-cyclic-coordinates).
Take the corresponding right multiplier with the products reversed.
Each bounded product has Fourier support in its double coset, by the subgroup representations or successive approximation in Hilbert norm.
For the latter, approximate the left factor first keeping the bounded right factor, then approximate the right one with the finite left factor fixed.
Disjoint supports give separate equations and the multipliers can be canceled.

Fix one such coset \(KxH\), write \(x_j=a_j x h_j\) with \(a_j\in K,\ h_j\in H\), and set
\[
           F_j=f_j a_j x,\qquad Y_j=h_j\eta_j,\qquad
           M=x^{-1}Kx\cap H .
\]
Regard \(F\) as the matrix of columns \(F_j\) and \(Y\) as the column of entries \(Y_j\).
There is a projection \(Q\) over \(\mathcal N(M)\) with
\[
                          FQ=0,\qquad QY=Y.                            \tag{7}
\]
Indeed use the multipliers above to obtain bounded \(F',Y'\) with \(F'Y'=0\).
The Gram matrix \(F'^* F'\) has entries in the von Neumann algebra of \(x^{-1}Kx\).
Its entrywise subgroup expectation onto \(H\) is a positive matrix \(B\) over \(\mathcal N(M)\), since it retains just the labels in \(H\).
Let \(Q\) be its kernel projection.
The bimodule property gives \(Y'^* B Y'=0\), hence \(QY'=Y'\).
Also \(Q F'^*F' Q\) is positive with trace zero by the same expectation, so \(F'Q=0\).
Cancel the multipliers to obtain (7).

We apply the fixed coefficient assertion with subgroup \(M\) to each column of \(FQ=0\).
The part corresponding to \(j\) in \(F\) is the original term stripped of \(\eta_j\) and multiplied on the right by \(h_j^{-1}\).
Its endpoint is \(x'_j=x_j h_j^{-1}=a_j x\), and any second direction becomes \(v'_j=h_j v_j h_j^{-1}\).
The left direction is unchanged.
Moreover
\[
                   h_j(H\cap x_j^{-1}K x_j)h_j^{-1}=M.
\]
Thus (4) becomes exactly the alternative using \(L\) or the entire new coefficient subgroup.
The position condition persists since the tested cyclic groups are only conjugated.
A return to \(H\) gives a return to \(M\), because \(v'_j\in x^{-1}Kx\).
All \(h_j\) and the constants in \(M\) can be named in \(H\).
The second equality in (7) remains an identity in \(U_H\), and \(F\) can be written at any destination using the original terms and \(h_j^{-1}\).
Consequently the finite tests for \(FQ=0\) suffice, without transferring any subgroup expectation, double coset separation or spectral projection.

An expansion uses a Laurent polynomial identity in a single infinite-order direction, and a block split is justified by exactly the disjoint-support argument above.
After a split each block gives a separate equation using the original first lists and its own terms.
It can use a smaller generated subgroup in the next step.
Reversal only adds the resulting identities, so it needs no negative word tests.
This proves all the asserted reductions to the case with \(\mathcal E(H,v)\) or \(\mathcal E(L,xvx^{-1})\) for each term, allowing returns.

### Finite support in the leading equations

We first prove the common support argument needed in four representations below.
Suppose \(L\) acts by unitaries between Hilbert fibers over positions \(y\), via a representation \(\Pi\) contractive on \(C_r^*(L)\).
Use a cyclic subgroup \(J(y)\) at each position, equivariant up to commensurability by conjugation under the action, such that

* a direction \(u\) having a nonzero power in \(J(y)\) has a finite orbit at \(y\),
* the component at \(y\) of any \(u\)-invariant vector vanishes unless such a power exists.

Having a nonzero power in the subgroup depends only on its commensurability class.
All \(J(y)\) will be conjugates of cyclic subgroups of a tested second direction.
Suppose
\[
                            \Pi(D)\xi=b                                \tag{8}
\]
with \(b\) supported on finitely many positions.
Then \(\xi\) is supported on finitely many positions.

Indeed for each component \(i\) partition by the set of its directions having finite orbits.
This set is invariant under the list, by commutation.
First remove all infinite-orbit factors in \(\Pi(A_i)\) by the square summable two-tail argument in [C2387](Yin_C_A2387_v1.md#a-finite-bound-independent-of-the-fibers).
This leaves a product of differences on finite orbits with finitely supported right side.
Where no factor remains, \(\xi_i\) is thus zero except at finitely many positions.
On each other part, the remaining directions together have finite orbits, since they commute and each has a finite orbit at every point there.
Keep aside the finitely many such joint orbits meeting the recovered right side.

On every other joint orbit the restriction of \(\xi_i\), extended by zero, is a sum of vectors invariant under individual remaining directions.
For a product of commuting unitary differences this follows by partitioning the joint spectral set where the product vanishes according to the first coordinate equal to one.
Powers do not affect that set.
By the second property above, only directions with powers in \(J(y)\) can contribute at \(y\).
For \(i\) the set of such directions is invariant along the whole list by equivariance and commutation.
Thus where there is exactly one, the corresponding value is transported unchanged along that direction, on the joint orbit under consideration.

Put into a finite exceptional set all positions kept aside, the possible support with no remaining factor, and the support of the last rows of \(b\).
Off this set apply the position condition with \(J(y)\).
Inactive entries vanish, the remaining entries satisfy \(R_I\xi_I(y)=0\), and hence only the specified signed supports can contribute.
This follows also for vector values by applying continuous functionals in the fiber.
Every used index has exactly one direction with a power in \(J(y)\).

Connect the vertices \((i,y)\) within each signed support at \(y\), and also along the orbit of the unique direction for every index with just one such direction there.
These connections have finite degree.
Delete connections incident to exceptional positions.
Away from the exceptional positions the norms agree along all remaining connections by the two preceding paragraphs.
Infinite components vanish by square summability.
Among finite components, those meeting exceptional positions or neighbors of those positions involve only finitely many vertices in total.
For any other finite component keep the values there and put zero elsewhere.
The last rows vanish since whole signed supports are kept together.
For each index the nonzero part consists of invariant values on whole orbits of one direction at a time.
Indeed all vertices on a connected such orbit have the same unique direction, even if a particular value is zero.
Grouping by this direction and using commutation shows that \(\Pi(A_i)\) kills the restriction.
Thus the restriction lies in the kernel of \(\Pi(D)\), zero by (1).
Here \(D\) is over \(L\) and its regular bound passes to \(\Pi\) by restriction to \(L\) and the representation of the reduced algebra.
This proves finite support.

### Applying the two circle tests

We verify the interfaces of [C2345](Yin_C_A2345_v1.md#choosing-a-side) with the larger \(D\).
Absorb returns by geometric expansion.
Right multiply by one bounded contraction with affiliated inverse in \(U_H\) so that all remaining right coefficients are bounded.
Equation (5) gives \(X=D z\) over \(U_G\) and in particular
\[
                       P X=0,\qquad P=D(D^*D)^{-1}D^*-1 .
\]
All entries of \(P\) and of \(B_D=(D^*D)^{-1}D^*\) are in \(C_r^*(L)\) by (1).

At a highest order handle first any right class satisfying \(\mathcal E(H,v)\), classified by commensurability up to \(H\)-conjugacy.
It is homogeneous for this test by powering and conjugation.
At that order, if no such class remains, use a left class satisfying \(\mathcal E(L,xvx^{-1})\), classified by commensurability up to \(L\)-conjugacy.
In either case take one common cyclic direction \(k\) by powering, expanding the geometric numerators and translating endpoints, as in C2345.
Use the notation \(J_m=\langle k^m\rangle\) with \(m\) increasing through factorials.

* For a right class, [the circle test in C2343](Yin_C_A2343_v1.md#what-the-circle-tests-recover) gives vanishing of the image of the leading column under \(P\) in the limit.
  It uses only bounded left coefficients from the reduced algebra, bounded right coefficients, transversality after absorbing returns and the right test in the selected class.
  Contributions from other classes at that or lower order need only the nonalignment used there, and lower orders at the same direction vanish in the scaled test.
* For a left class use [the left circle estimate in C2345](Yin_C_A2345_v1.md#the-circle-estimate).
  Every left coefficient to be approximated there still belongs to \(C_r^*(L)\).
  The choice of class and its exponent condition again give exactly the aligned signs for each finite approximation at large stages.
  Terms from other classes need no exponent condition at this step.

In both arguments one uses finitely many output rows, so replacing the sum row by \(R\) changes neither estimate.
The stabilized inner products in C2343 and C2345 give the leading equation (8) in the limit by applying the represented \(B_D\).
The right side has finite support at the positions specified below.
We check the two conditions of the support argument and contractivity in the four applications.
All the cyclic groups \(J_m\) are generated by powers of conjugates of input directions, so the position tests hold throughout.

1. For the [right limit](Yin_C_A2343_v1.md#support-in-the-limiting-representation) take positions \(xK_*\) with \(K_*=\bigcup_m K_m\) and \(K_m\) the normalizer of \(J_m\) in \(G\).
   Use \(J(xK_*)=xJ_1x^{-1}\) up to commensurability.
   A power there fixes the position.
   For a finite orbit with return \(w=x^{-1}u^a x\) having no nonzero power in \(J_1\), the fiber averages of powers of \(w\) tend strongly to zero by the calculation in C2343.
   It takes a stage containing the return and finitely many approximating prefixes, where the averages preserve their norms from the limit and the coordinate orbits are infinite.
   This kills the component of an invariant vector.
   Infinite position orbits give zero by square summability.
2. At a finite right stage \(s\), use \(G/M_s\) with \(M_s=J_s(K_s\cap H)\) and groups \(xJ_sx^{-1}\).
   In the [copies of \(G/J_s\) from C2338 (9)](Yin_C_A2338_v1.md#a-leading-coefficient-space), every coordinate over \(xM_s\) has stabilizer \(xJ_sx^{-1}\) before restriction to \(L\), since \(M_s\) normalizes \(J_s\).
   Invariant vectors vanish on infinite coordinate orbits.
3. For the [left limit](Yin_C_A2345_v1.md#stabilization-and-the-finite-stage) use the positions \(lR_*\) where \(R_*=\bigcup_m R_m\) and \(R_m=L\cap K_m\).
   Use \(lJ_1l^{-1}\) up to commensurability.
   Again a power there fixes the position and the return averages of C2345 vanish if the return has no power in \(J_1\) after transport back.
   The proof uses the same stabilization, now for left multiplication on \(J_s\backslash G\).
4. At the [finite left stage](Yin_C_A2345_v1.md#lifting-at-the-finite-stage) use positions over \(lR_s\) refined by the transverse right orbits \(J_s yH\), with groups \(lJ_sl^{-1}\).
   The signed coordinate permutations have point stabilizer \(L\cap lJ_sl^{-1}\), with trivial sign there.
   This gives both conditions as on the finite right stage.
   The transverse positions form a reducing set containing the right side, and hence the solution given by \(B_D\).

Contractivity in all four cases is the regular norm bound in those constructions, by the coset representations with cyclic or trivial coordinate stabilizers and passage to the limit.
In particular the argument for (8) yields finite support first at the limiting positions.
To pass to one finite stage, keep all positions of the solution, all their translates by entries of \(D\), and every position in the leading right side before cancellation.
Only finitely many changes of representatives occur.
They belong to the relevant normalizers at one sufficiently divisible stage.
As in [C2343](Yin_C_A2343_v1.md#realizing-the-solution-at-a-finite-stage) and C2345, the resulting smaller spaces of prefixes contain the right side and are respected by the restricted column and its adjoint.
The inverse Gram on the finite set of source fibers is approximable by polynomials by the gap, so its unique solution is in the smaller spaces.
Stabilization embeds them isometrically at that stage and intertwines the required transitions.
This argument uses finite propagation of \(D\) and (1) only.
On the stage itself apply the support result again to obtain finite support on the finer positions of cases 2 or 4.

At either finite stage each fiber coefficient is bounded in \(\mathcal N(H)\) because the corresponding blocks of the represented \(B_D\) are norm limits of signed translation sums over \(H\).
Use the lift of [C2338](Yin_C_A2338_v1.md#finitely-many-cosets-and-removal-of-the-pole) or [C2345](Yin_C_A2345_v1.md#lifting-at-the-finite-stage) with this finite solution, multiplied by \(s^{d-1/2}\) at order \(d\).
Subtract its image under \(D\) from \(X\).
The leading numerators cancel at one by (8), and Laurent division by \(1-k^s\) lowers the order in the chosen class.
The subtraction has zero contribution to (5) since \(R\) is the same in (1) and (5).
It creates only lower orders in that class with the corresponding exponent test still valid.
Thus finitely many steps remove every second pole.
What remains is covered entrywise by [C2333 (4)](Yin_C_A2333_v1.md#positive-word-tests) since each first product uses commuting factors.
Reversing the finite word identifications and equalities in \(U_H\) proves the desired persistence, without needing the existence argument for (8) in the target.

### Uniformity and an example

Work in the compact space of markings with all constants of \(H\), using the argument of [C2340](Yin_C_A2340_v1.md#selecting-the-subspace-at-each-marking) also for uncountable \(H\).
The condition in (4) is closed.
Failure on either specified side has a finite witness, using a word for the conjugator in \(L\) or an element \(h\) of \(H\) and a word expressing \(x h x^{-1}\) in \(K\).
The position test is closed too, since its validity passes to smaller sets of indices and each membership in a conjugate cyclic subgroup has a finite witness.
Failure of (1)'s bound has a finitely supported rational witness over \(L\).
For a proposed block decomposition, the required disjointness of double cosets across blocks is closed, again using words in the current generated subgroup.
The finite choices and the fixed expansions therefore preserve closedness.

The [strict moment and finite cover proof of C2334](Yin_C_A2334_v1.md#a-lower-spectral-count-from-ordinary-moments) now applies, using the triangular equations for successive inverses in order.
A basis of the kernel at a marking persists by positive word tests.
On its orthogonal complement the strict estimates persist locally by compactness of the unit sphere, after bounding all right coefficients by a common right multiplier as in C2340.
This gives the kernel lists and (6), and [the rational coordinate argument](Yin_C_A2334_v1.md#the-arithmetic-consequence) gives divisibility after the rank gap forces equality.
In the trivial coefficient case (4) is automatic on the right, and C2387 gives the rational certificates by the shorter representation also for the several-row equations.
The closed restrictions involving (1) and the position tests are effectively enumerable as excluded patterns.
The cover search works there without imposing optional block tests, so it also works on the restricted family.

For the last assertion of the statement take at most two singleton lists in a sum row.
The position test is automatic.
At a nonamenable first subgroup the gap follows by [C2340](Yin_C_A2340_v1.md#why-two-first-directions-suffice) from near invariance of the first component if the gap failed.
There is no need to separate powers.
At an amenable first subgroup use [the common multipliers of C2340 (7)](Yin_C_A2340_v1.md#clearing-with-arbitrarily-small-loss-of-rank).
These two local arguments give exactly the hypotheses for its small-rank cover, effective version for trivial coefficients and divisibility proof.
An entry with no first list uses C2333 directly.

For a strict example take the group
\[
           G=\big(\mathbb Z[1/2]\rtimes F(h,g)\big)*\langle w\rangle ,
\]
where both free generators act by doubling and \(w\) has infinite order.
It is torsion-free by projection to the free group in the first factor and by cyclic reduction in the free product.
Let \(v\) be the translation by one, set \(H=\langle g\rangle\), take singleton first lists \(h,w\) with sum row and use only \(x=1\) and this \(v\) for the second terms.
The first pair is free, giving (1) by [C2338](Yin_C_A2338_v1.md#compact-families-and-effective-tests).
There is no return of \(v\) to \(H\).
Both \(L\) and \(H\) contain a conjugator sending \(v\) to \(v^2\).
Yet \(K=\langle h,w,v\rangle\) intersects \(H\) trivially by the homomorphism to \(\mathbb Z\) recording the exponent of \(g\).
Hence (4) applies where neither test of C2345 applies.

## Current assessment

[Selected decision](#decision-reviewed-intersection-test)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T16:59 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact word persistence, optional decompositions, uniform spectral counts, arithmetic and the two-list small-rank version. |
| argument | [Argument](#argument) | Restriction by Gram matrices, finite support in four representations, circle tests, lifting and compactness. |
| dependency | [C158 v3](Yin_C_A0158_v3.md#decision-reviewed-locally-indicable-quotients) | Bounded multipliers and subgroup Fourier coordinates only. |
| dependency | [C764](Yin_C_A0764_v1.md#decision-reviewed-cyclic-functions) | Regular trace and affiliated subgroup conventions. |
| dependency | [C2387](Yin_C_A2387_v1.md#decision-reviewed-orbit-intersections) | Local condition, infinite orbit summation and rational certificates with trivial coefficients. |
| dependency | [C2338](Yin_C_A2338_v1.md#decision-reviewed-two-directions) | Normalization, cyclic coordinates, lifting, gap tests and free pairs. |
| dependency | [C2343](Yin_C_A2343_v1.md#decision-reviewed-varying-powers) | Right circle test, stabilization, return averages and finite-stage realization. |
| dependency | [C2345](Yin_C_A2345_v1.md#decision-reviewed-two-sides) | Separation of classes, left circle test, both left representations and lifting. |
| dependency | [C2333](Yin_C_A2333_v1.md#decision-reviewed-retained-directions) | Final equations over abelian fractions with fixed coefficients. |
| dependency | [C2334](Yin_C_A2334_v1.md#decision-reviewed-uniform-fractions) | Strict moment estimates, finite cover search and rational coordinate argument. |
| dependency | [C2340](Yin_C_A2340_v1.md#decision-reviewed-small-rank-divisibility) | Arbitrary fixed subgroups, the two-direction alternative and small-rank divisibility proof. |

### Decision reviewed-intersection-test

| Field | Value |
| --- | --- |
| date | 2026-12-29T17:07 |
| status | proved |
| reason | Subgroup expectation splits the equation through the smaller intersection. Propagation and the gap give finite support in all four leading representations. R2359 verifies the transfer through the projection, the lifting steps and the uniform assertions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact word persistence, optional decompositions, uniform spectral counts, arithmetic and the two-list small-rank version. |
| argument | [Argument](#argument) | Restriction by Gram matrices, finite support in four representations, circle tests, lifting and compactness. |
| dependency | [C158 v3](Yin_C_A0158_v3.md#decision-reviewed-locally-indicable-quotients) | Bounded multipliers and subgroup Fourier coordinates only. |
| dependency | [C764](Yin_C_A0764_v1.md#decision-reviewed-cyclic-functions) | Regular trace and affiliated subgroup conventions. |
| dependency | [C2387](Yin_C_A2387_v1.md#decision-reviewed-orbit-intersections) | Local condition, infinite orbit summation and rational certificates with trivial coefficients. |
| dependency | [C2338](Yin_C_A2338_v1.md#decision-reviewed-two-directions) | Normalization, cyclic coordinates, lifting, gap tests and free pairs. |
| dependency | [C2343](Yin_C_A2343_v1.md#decision-reviewed-varying-powers) | Right circle test, stabilization, return averages and finite-stage realization. |
| dependency | [C2345](Yin_C_A2345_v1.md#decision-reviewed-two-sides) | Separation of classes, left circle test, both left representations and lifting. |
| dependency | [C2333](Yin_C_A2333_v1.md#decision-reviewed-retained-directions) | Final equations over abelian fractions with fixed coefficients. |
| dependency | [C2334](Yin_C_A2334_v1.md#decision-reviewed-uniform-fractions) | Strict moment estimates, finite cover search and rational coordinate argument. |
| dependency | [C2340](Yin_C_A2340_v1.md#decision-reviewed-small-rank-divisibility) | Arbitrary fixed subgroups, the two-direction alternative and small-rank divisibility proof. |
| review | [R2359](../audits/reviews/Yin_R_A2359_v1.md#finding) | Independent inspection of the full statement, both reductions and all nine direct input interfaces. |
