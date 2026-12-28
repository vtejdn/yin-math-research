---
author: Yin
---

# Integer ranks from abelian denominators and resolutions over their commensurators

I developed this argument for Yin on 28 December 2026 UTC on [S13](../strategies/Yin_S_A0013.md#next-discriminating-step-and-decision-conditions) and [S10](../strategies/Yin_S_A0010.md#next-discriminating-step-and-decision-conditions).
It applies to the ranks in [A0001](../tasks/Yin_T_A0001_v1.md#contract) and [A0004](../tasks/Yin_T_A0004_v2.md#contract) and to the scalar test for [A0002](../tasks/Yin_T_A0002_v2.md#contract).
The question arose from equality for two of the [kernels in C2177](Yin_C_A2177_v1.md#the-four-point-bound).
Even a single cyclic denominator in an affiliated idempotent need not give a continuous function of the generating unitary.
The proof finds a module on which the idempotent acts and which becomes free after evaluation.
This avoids having to control all projective classes of a universal localization.

## Statement

Let \(G\) be torsion-free, \(R=\mathbb CG\) and \(U\) the algebra of affiliated operators for the group von Neumann algebra in left convolution.
Use the regular trace summed on matrix diagonals for rank and nullity.
Work on columns of right modules.
For a nontrivial finitely generated abelian \(H\le G\) write
\[
  R_H=\mathbb CH,\qquad K_H=\operatorname{Frac} R_H,\qquad
  N(H)=\{x\in G:H\text{ and }xHx^{-1}\text{ are commensurable}\}.
\]
Commensurability means finite index of the intersection on both sides.
Nonzero Laurent polynomials in \(R_H\) are units of \(U\) by torus Fourier transformation and restriction to cosets.

Use the following two conditions.

* For a fraction in \(K_H\) require every nonunit irreducible factor of its reduced denominator to have support whose pairwise quotients generate a finite-index subgroup of \(H\).
  This is automatic for cyclic \(H\).
* For each \(H\) used as a denominator group require every finite subset of \(N(H)\) to lie in a subgroup
  \[
                 H\le K\le N(H)
  \]
  over which the kernel of every map of finite free right \(\mathbb CK\)-modules admits a finite resolution by finitely generated projectives.
  In particular it suffices that every finitely generated subgroup of \(N(H)\) be virtually polycyclic.

Let \(D^{-1}\) be any block diagonal matrix with invertible square blocks over such \(K_H\), allowing different groups on different blocks, subject to the fraction condition on the **entries of \(D^{-1}\)**.
One may also use scalar constant blocks.
For \(X\in M_n(R)\) of the same size,
\[
       P=XD^{-1},\qquad P^2=P
       \quad\Longrightarrow\quad
            [P U^n]\in\operatorname{im}\big(K_0(R)\to K_0(U)\big),
            \qquad \operatorname{rk}P\in\mathbb Z .                    \tag{1}
\]
There is no selfadjointness assumption.
The same applies to \(D^{-1}X\) by conjugation.

### Relative inverses

Suppose \(A\) is a rectangular matrix over \(R\) and \(B\) a matrix over \(U\) with
\[
                           A B A=A .                                  \tag{2}
\]
If each entry of \(B\) is a finite sum of \(x f y\) for \(x,y\in G\) and \(f\) a fraction as above, including constants, then the class of the image of \(A\) over \(U\) comes from \(K_0(R)\).
In particular its rank is an integer.
For sums of cyclic fractions this needs no hypothesis on how different commensurators intersect.
In contrast the [cyclic alternative of C656](Yin_C_A0656_v1.md#statement) for a surjection on **all** projective classes places conditions on the stabilizers of larger families of directions.

For example, consider the row test \(CAA^*=A^*\) of [C2067](Yin_C_A2067_v1.md#consequences-for-the-original-problems).
Its approximate version on a bounded number of cyclic cosets with the indicated commensurator condition already forces integer rank.
Indeed the test gives an exact \(C\) on the same list in rational fractions.
The equality says that \(CA\) acts identically on the image of \(A^*\).
Also \(CA\) kills the orthogonal complement of this image over \(U\), by polar decomposition.
Thus \(ACA=A\).
The positive small singular mass and determinant conclusions of C2067 apply in their original scopes.

### Two kernels and a rank gap

Independently of either condition, a nonzero sum of \(m\ge1\) translated fractions \(x_i f_i y_i\) on finitely generated torsion-free abelian subgroups has rank at least \(2^{1-m}\).
Here and in this bound alone the ambient group may have torsion.
There is no term bound on the individual numerators or denominators.

Now take \(G\) torsion-free again, a nonzero \(D\in R_H\) with \(1/D\) satisfying both conditions, or a nonzero scalar \(D\).
For \(Y\in R\) with \(Y,Y-D\ne0\) put \(a=|\operatorname{supp}Y|\), \(b=|\operatorname{supp}(Y-D)|\).
Then
\[
                    \nu(Y)+\nu(Y-D)\le 1-2^{1-ab}.                    \tag{3}
\]
In particular, for \(g\ne1\) with the commensurator condition on \(\langle g\rangle\), on the plane \(X+z+w g\) of [C2177](Yin_C_A2177_v1.md#statement) there is **at most one** point with
\[
        \nu(X+z+w g)>\tfrac12-2^{-m^2},
                  \qquad m=2+|\operatorname{supp}X| .
\]
This excludes two half-dimensional kernels in this case, with no amenability or support assumption on annihilators.
For large \(m\) the numerical neighborhood is smaller than the one in the four-point bound of C2177.

## Argument

### Separating directions

We use [C2041](Yin_C_A2041_v1.md#isolating-one-summand) for two consequences of the same calculation with independent cyclic lamps.
It suffices to work on countable groups containing the data by the coset decomposition.
The calculation uses only that the individual abelian groups are torsion-free.
In particular its rank comparison comes from [C1905 (4)](Yin_C_A1905_v1.md#cyclic-letters) for the action of the individual abelian subgroup, irrespective of torsion elsewhere.

First write a sum as \(\sum_i g_i f_i\) by moving right translates to the left and conjugating subgroups.
Suppose the rank of the sum is below \(2^{1-m}\).
For one index \(i\) apply the \(m-1\) differences \(1-T_j\) in C2041 (5), \(j\ne i\), and left multiply by \(g_i^{-1}\).
Each difference costs at most a factor two in rank, since \(T_j\) multiplies on the two sides by unitaries.
All terms except the \(i\)-th disappear.
Thus the element on the left of (5) there has rank strictly less than one.
Under each character specialization in that proof the same diagonal pivot comparison bounds the specialized rank by the original rank.
The specialized value is a nonzero scalar multiple of the expression on the left of (6) there, which lies in \(K_{H_i}\).
The acting subgroup retains its regular trace, so the value vanishes.
The [series and retraction step of C2041](Yin_C_A2041_v1.md#passing-to-actual-intersections) now writes the \(i\)-th term on the intersections with the other cosets, in their fraction fields.
Absorb these pieces into those other terms and continue by induction.
A single nonzero fraction has rank one.
This proves the claimed rank gap, including constants by use of the trivial subgroup.

Second, suppose a finite sum of translated fractions satisfying the condition on irreducible factors lies in \(R\).
Group the terms \(x_i f_i y_i\) by the commensurability classes of the actual **left** subgroups \(x_i H_i x_i^{-1}\), keeping constants apart.
Then every class contributes an element of \(R\).

Indeed write each term as a fraction on the left subgroup times the group label \(x_i y_i\).
Within each class pass to the common finite-index subgroup \(L\) of those left subgroups given by their intersection.
To do so, in a term over \(H'\supseteq L\) multiply the denominator by all its twists by nonidentity characters of \(H'/L\) and multiply the numerator by the same factors.
The new denominator belongs to \(\mathbb CL\) by invariance.
Every irreducible factor there still has support spanning the full rank by differences.
Otherwise a nonzero homomorphism \(L\to\mathbb Z\) is constant on its support and extends to \(H'\) with rational values.
The difference of maximum and minimum of this homomorphism on a nonzero Laurent polynomial's support adds under multiplication, since the two extreme parts multiply without vanishing.
A nonunit factor on \(L\) remains a nonunit on \(H'\), so its factorization there would give a nonunit factor of width zero among the twists, which is impossible.
Split the new numerator over cosets of \(L\) and combine all terms on each right coset of \(L\).
The resulting reduced denominators inherit the same property.

Take a class of maximum rank.
For its collected terms the [character argument of C2041](Yin_C_A2041_v1.md#keeping-the-original-list-of-denominators) shows that each coefficient is a Laurent polynomial.
Here are the details of the separation needed there.
Take adjoints to work with left cosets, including individual group terms of the asserted sum on the other side.
Distinct cosets of the same subgroup are disjoint.
Every subgroup in another class meets \(L\) in smaller rank, by maximality and noncommensurability.
In the product of character differences in C2041 (6), restrict each character attached to a nonempty intersection to be trivial on the saturation in \(L\) of the corresponding subgroup intersection.
For any irreducible denominator factor \(d\) of the term being tested, generic choices leave all the terms from nonempty subsets with denominators prime to \(d\).
Indeed an association of a twisted factor with \(d\) fixes a translation of its finite support and then prescribes a ratio of two coefficients at labels whose difference is outside the chosen saturation.
Such labels exist by the support condition, and the constraint has Haar measure zero in the corresponding character torus with the other characters fixed.
There are only finitely many constraints.
Thus a pole in the empty-subset term could not cancel.
This proves polynomiality, also when the product has no factors.
Subtract this class and descend in rank.
The contributions of each class are therefore in \(R\), as claimed.

### The module on which the idempotent acts

We prove (1).
First group the nonconstant blocks by **conjugacy orbits** of commensurability classes.
Conjugating \(P\) by a diagonal group matrix, with one group element per block repeated across that block, conjugates the subgroups as desired and keeps \(X\) in \(M_n(R)\).
Thus within each orbit \(b\) all the subgroups used there are commensurable with one chosen \(H_b\) in the list.
Their commensurators coincide with \(N_b=N(H_b)\) and contain the subgroups themselves.
Write \(F_b\) for the corresponding block of \(D^{-1}\) and \(X_b\) for the group of columns in \(X\).
Keep the constant part separate.

Decompose
\[
             X_b=\sum_x x A_{bx},\qquad A_{bx}\in M_{n,n_b}(\mathbb C N_b),
\]
using distinct left cosets \(xN_b\), where \(n_b\) is the size of \(F_b\).
Only finitely many representatives are needed.
Take \(K_b\) as in the commensurator condition containing all the labels of the \(A_{bx}\) and generators of every subgroup used in \(F_b\), as well as \(H_b\).

Consider the right \(R\)-module
\[
                 J=\{v\in R^n:Pv\in R^n\}.
\]
It is preserved by \(P\) since \(P^2=P\).
In the product \(Pv\) the terms for \((b,x)\) have left subgroups commensurable with \(xH_b x^{-1}\).
Different pairs have noncommensurable subgroups, by the definition of the orbits and the coset representatives.
By the second separation above, membership in \(J\) is equivalent to
\[
                      A_{bx} F_b v_b\in R^n
                               \quad\text{for every }b,x.             \tag{4}
\]
Polynomial terms always contribute integral vectors and so do not affect this equivalence.
The constant block imposes no conditions.

Put \(R_b=\mathbb C K_b\) and
\[
            J_b=\{v\in R_b^{n_b}: A_{bx} F_b v\in R_b^n
                                       \text{ for every }x\}.
\]
Each condition on \(v_b\) in (4) holds separately on every right coset \(K_b y\) in \(R\).
Indeed the corresponding result is a finite sum of elements of \(U_{K_b}\) times distinct right representatives.
Such a sum lies in \(R\) exactly when all the coefficients lie in \(R_b\).
For a proof subtract a putative group-ring value and clear the finite list of affiliated coefficients \(a\) on the left with the bounded injective \((1+\sum a a^*)^{-1/2}\) in \(\mathcal N(K_b)\).
The bounded coefficients on distinct right cosets are orthogonal in \(L^2\), so all vanish and we may undo the multiplier.
We obtain
\[
           J=R^{n_0}\oplus\bigoplus_b J_b\otimes_{R_b}R ,            \tag{5}
\]
where \(n_0\) counts the constant coordinates.

### Finite resolutions and evaluation

Fix \(b\), write \(H=H_b\), \(K=K_b\) and let \(S\) be the nonzero elements of \(\mathbb CH\).
Inside \(U_K\) the ring obtained by inverting \(S\) has the description
\[
                 \Lambda=\bigcup_{s\in S}R_b s^{-1}
                         =\bigcup_{s\in S}s^{-1} R_b .               \tag{6}
\]
Indeed for \(k\in K\) the subgroup \(H\cap kHk^{-1}\) has finite index in both.
Any nonzero polynomial on either group divides a nonzero one on the intersection in its own group ring, by the finite product of twists used above.
It follows that \(k s^{-1}\) admits a left denominator in \(S\), by first conjugating \(s\) and then taking that multiple.
The identical argument on the other side handles \(s^{-1}k\).
Within \(S\) denominators can be multiplied to obtain a common one.
This proves the two descriptions agree and also closure under products by moving an inverse past a numerator.
The same finite-index argument puts every \(F_b\) entry in \(\Lambda\).
As a left \(R_b\)-module this is a directed union of free modules \(R_b s^{-1}\), so tensoring with it is exact.
Indeed all finite tensor relations hold at a common stage.

Clear the finitely many \(A_{bx}F_b\) on the left by one \(s\in S\).
Writing \(L_x=s A_{bx}F_b\), the equations
\[
                         L_x v=s w_x\qquad(\text{all }x)
\]
on finite free right \(R_b\)-modules have kernel isomorphic to \(J_b\) by forgetting the uniquely determined \(w_x\).
Thus \(J_b\) has the required finite projective resolution.
Also the inclusion \(J_b\to R_b^{n_b}\) becomes an isomorphism over \(\Lambda\).
Injectivity follows by flatness.
Surjectivity follows by clearing all \(A_{bx}F_b\) on the right, which puts the standard columns times a common right denominator in \(J_b\).
The localized resolution is split exact with its resolved free module included, by splitting from the free end.
Consequently tensoring the original resolution with \(U\) still gives a resolution of \(U^{n_b}\) via the actual inclusion.

Induce these resolutions to \(R\), which is free as a left \(R_b\)-module, and use (5).
This gives a finite resolution of \(J\) by finitely generated projectives which after tensoring with \(U\) resolves \(U^n\) via the inclusion.
Both direct summands \(P J\) and \((1-P)J\) have finite resolutions by finitely generated projectives.
For clarity, the property of admitting such a resolution of length at most \(d\) is closed under summands by induction.
For \(d=0\) this is projectivity with finite generation.
For positive \(d\) take finite free covers of both summands.
Their combined kernel plus the old degree-zero projective is isomorphic to the old kernel plus the new free module by splitting the pullback of the two covers.
Each new kernel is therefore covered by the induction hypothesis.
Higher Tor with \(U\) vanishes for each summand by additivity, since it vanishes for \(J\).
Under the inclusion isomorphism the action of the restricted idempotent becomes exactly \(P\), by multiplication on the generating columns.
Thus the alternating class of the resolution of \(P J\) maps to \([P U^n]\).
The [integer trace argument of C2041](Yin_C_A2041_v1.md#the-integer-trace) gives integer dimension for the image of \(K_0(R)\).
It uses the adopted infinite-order class vanishing of Ope26g for algebraic matrix idempotents.
This proves (1).

### An explicit sufficient group condition

Here is a verification for the locally virtually polycyclic case.
Take the subgroup generated by the finite set and the given lattice.
A virtually polycyclic group \(K\) has a finite-index subgroup \(K'\) built from the trivial group by successive extensions by infinite cyclic quotients.
Indeed in a polycyclic series one can discard a final finite quotient by passage to finite index.
At a final infinite cyclic quotient choose a lift of the generator.
Some positive power normalizes a previously chosen subgroup of finite index in the kernel, since a finitely generated group has only finitely many subgroups of a fixed finite index by the permutation actions.
Use this power with that subgroup.

The group ring of \(K'\) is right Noetherian by induction.
For the step from a right Noetherian ring \(B\) to \(B[t,t^{-1};\alpha]\), \(t b=\alpha(b)t\), first work in nonnegative degrees.
The leading coefficients in degree \(j\) of elements of a right ideal of degree at most \(j\), including zero, form right ideals of \(B\) increasing with \(j\).
Here one uses surjectivity of \(\alpha^j\) for right scalar multiplication and multiplication by \(t\) for the increase.
After stabilization, finite choices through the stabilization degree reduce every leading coefficient by right multiples, proving finite generation by descent.
Multiplying on the right by a power of \(t\) reduces Laurent elements of an ideal to its polynomial part.
The same Noetherian conclusion for \(\mathbb CK\) follows by module finiteness over \(\mathbb CK'\).

There is also a finite uniform bound on projective dimensions at each step.
For a right module \(M\) over \(T=B[t,t^{-1};\alpha]\) the induction \(M\otimes_B T\) maps onto \(M\) by multiplication.
Its kernel is isomorphic to \(M\otimes_B T\) by the map
\[
           m\otimes u\longmapsto m t^{-1}\otimes t u-m\otimes u .
\]
This respects balancing since \(b t^{-1}=t^{-1}\alpha(b)\).
In the direct sum indexed by the powers of \(t\) a highest nonzero component proves injectivity, and the relations reduce every tensor to degree zero in the quotient.
Inducing a projective resolution over \(B\) is exact by freeness.
The displayed short exact sequence therefore increases an upper bound on projective dimensions by at most one, by taking the cone of a lift between the induced resolutions.
For the finite-index step every right module over \(\mathbb CK\) is a summand of its induction after restriction to \(K'\).
A section of multiplication sends \(m\) to the average of \(m x^{-1}\otimes x\) over right cosets \(K'x\).
It is independent of representatives and right equivariant.
Hence the bound remains finite.
Together with the Noetherian conclusion this gives finite resolutions by finitely generated projectives for kernels of finite free maps, by successive finite free covers up to the dimension bound.

### From a relative inverse to a split module

Write the indicated sum for \(B\) as \(B=V D^{-1} W\) with \(V,W\) rectangular over \(R\).
Use one diagonal position per nonzero summand in all entries, putting its left and right labels in the respective column of \(V\) and row of \(W\).
An empty sum forces \(A=0\).
The matrix
\[
                        W A V D^{-1}
\]
is an idempotent by \(ABA=A\).
Its image is \(W\operatorname{im}A\), since it takes values there and acts identically there.
On \(\operatorname{im}A\) the map \(W\) has left inverse \(A V D^{-1}\).
This proves the assertion for (2) by (1).

Finally \(Q=Y D^{-1}\) and \(Q-1=(Y-D)D^{-1}\) have the respective nullities of \(Y\) and \(Y-D\).
The kernel of \(Q(Q-1)\) is the direct sum of their kernels by the relatively prime factors.
Consequently
\[
              \operatorname{rk}(Y D^{-1}(Y-D))
                                 =1-\nu(Y)-\nu(Y-D).
\]
If this vanishes, \(Q\) is an idempotent and (1) gives integer rank.
A scalar idempotent of rank zero or one in \(U\) is zero or one, contrary to the two nonvanishing assumptions.
The rank gap for the \(ab\) terms now proves (3).
Two plane values at distinct points differ by a nonzero polynomial in \(g\) with at most two terms.
If one value is zero the other is a unit of \(U\).
Otherwise \(ab\le m^2\) and (3) gives the asserted exclusion.

### Remaining limitation

The decomposition (5) depends on separating the full denominator directions of the *columns* of \(P\).
For a general sum of fractions in an idempotent, a column can contain several directions.
The factorization in (2) resolves that issue for a relative inverse.
No existence of such an inverse with the indicated denominators is asserted for an arbitrary group-ring matrix.
Also, cyclicity of a denominator by itself gives no finite resolution over its commensurator.

## Current assessment

[Selected decision](#decision-reviewed-commensurator-resolutions)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-28T09:43 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Descent for the evaluated idempotent and rectangular image classes, the sufficient commensurator condition, the cyclic row test, the rank gap, the two-point defect and the plane consequence. |
| argument | [Relative inverses](#relative-inverses) | Integer rank from a relative inverse and the approximate cyclic row application. |
| argument | [Two kernels](#two-kernels-and-a-rank-gap) | A bound independent of denominator complexity, the two-point defect and the plane consequence. |
| argument | [Argument](#argument) | Direction separation, invariant module, localized resolutions, the virtually polycyclic case, stabilization and scalar application. |
| dependency | [C2041](Yin_C_A2041_v1.md#decision-reviewed-abelian-denominators) | Lamp separation, series retractions, comparison after character twists and the integer trace on the image of the algebraic projective classes. |
| dependency | [C1905](Yin_C_A1905_v1.md#decision-reviewed-orbit-logarithms) | Its (4) for the lamp specialization used in C2041, including when the original ambient group has torsion. |
| dependency | [C2067](Yin_C_A2067_v1.md#decision-reviewed-uniform-row-gap) | Recovery of a relative inverse from the approximate cyclic row test and the accompanying spectral conclusions. |

### Decision reviewed-commensurator-resolutions

| Field | Value |
| --- | --- |
| date | 2026-12-28T09:49 |
| status | proved |
| reason | I accept (1)–(3) after R2143, including the distinction between the column condition and a general sum in an idempotent. For attribution I checked [Kropholler, Linnell and Moody, p. 675](../literature/pdf/KLM88.pdf#page=1), in the paragraph immediately before Theorem 1.1 in the 1988 publication. Their right Noetherian assertion for crossed products by polycyclic-by-finite groups includes the ordinary complex group algebra by taking the coefficient field and the untwisted product. The proof here is self-contained for that step. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Descent for the evaluated idempotent and rectangular image classes, the sufficient commensurator condition, the cyclic row test, the rank gap, the two-point defect and the plane consequence. |
| argument | [Relative inverses](#relative-inverses) | Integer rank from a relative inverse and the approximate cyclic row application. |
| argument | [Two kernels](#two-kernels-and-a-rank-gap) | A bound independent of denominator complexity, the two-point defect and the plane consequence. |
| argument | [Argument](#argument) | Direction separation, invariant module, localized resolutions, the virtually polycyclic case, stabilization and scalar application. |
| dependency | [C2041](Yin_C_A2041_v1.md#decision-reviewed-abelian-denominators) | Lamp separation, series retractions, comparison after character twists and the integer trace on the image of the algebraic projective classes. |
| dependency | [C1905](Yin_C_A1905_v1.md#decision-reviewed-orbit-logarithms) | Its (4) for the lamp specialization used in C2041, including when the original ambient group has torsion. |
| dependency | [C2067](Yin_C_A2067_v1.md#decision-reviewed-uniform-row-gap) | Recovery of a relative inverse from the approximate cyclic row test and the accompanying spectral conclusions. |
| review | [R2143](../audits/reviews/Yin_R_A2143_v1.md#finding) | Whole independent proof review at the stated input interfaces. The subsequent source check supplies attribution for the local proof. |
