---
author: Yin
---

# Comparing denominators on finitely generated subgroups with finite periods at a jump

The main researcher for Yin developed this argument on 14 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [S31](../strategies/Yin_S_A0031.md#finite-matrices-over-the-right-group).
A test on a finitely generated subgroup in [C624](Yin_C_A0624_v1.md#statement) can put all the coefficients at a single cyclic stage.
Here the stage can itself have infinitely many denominators.
We apply the [twist estimate of C626](Yin_C_A0626_v1.md#induction-and-twisting) only to this part of the degree group.
We have to extend the resulting counts to the whole division ring for the comparison of the two systems.
The extensions are rational valued, but after restriction their limit is discrete.

## Statement

Let \(K\) be torsion-free abelian, \(B\) bi-ordered and
\[
                        1\to K\to G\xrightarrow{\pi}B\to1
\]
a group extension with the action \(\beta\) of \(B\) on \(K\).
Use the jump notation of [C626](Yin_C_A0626_v1.md#statement),
\[
  N_0<H_0,\qquad
  \chi_0:H_0\to\Lambda=H_0/N_0\subseteq\mathbb R,\qquad
  J_0=\{b\in N_B(H_0): b\text{ induces the identity on }\Lambda\}.
\]
Write \(\mathcal S\) for the set of all least finite periods of elements of \(K\) under individual \(b\in H_0\).
For \(a\in\mathbb Q\) write \(\operatorname{den}(a)\) for its positive reduced denominator, taking one at zero.

In the [tower criterion of C625](Yin_C_A0625_v1.md#statement) replace its condition (1) on the convex subgroup \(W\ge H_0\) by the following.
For each finitely generated subgroup \(\Delta\le W\) put \(A_\Delta=\chi_0(\Delta\cap H_0)\).
Require that the homomorphisms \(\rho:A_\Delta\to\mathbb Q\) with
\[
            \sup_{a\in A_\Delta,\ s\in\mathcal S}
                     \gcd(\operatorname{den}(\rho(a)),s)<\infty        \tag{1}
\]
separate the points of \(A_\Delta\).
The bound may depend on both \(\Delta\) and \(\rho\).
The periods are tested on \(H_0\), even when \(\Delta\) does not contain \(H_0\).
Keep the tower from \((W\cap J_0)/H_0\) to \(J_0/H_0\) as in C625 (2), allowing length zero.
In particular one can take \(W\) to be the convex hull of \(J_0\) with **no** condition on the order of the right group.
The countable comparison also allows the individual stabilizers of C625.

Keep all other jump alternatives of [C627](Yin_C_A0627_v1.md#consequence-for-group-rings) and its provisions on restrictions to finitely generated subgroups and equivariant quotients of \(K\).
With the conventions of [C568](Yin_C_A0568_v1.md#statement), including left convolution and the regular trace summed on matrix diagonals, one has
\[
    \ell_G(A)\ge\ell_K(c(A)),\qquad
    \mathcal P_G(T)\ge\ell_K(c(A))
                 \ge\sum_{p\ \mathrm{prime}}(r-r_p(T))\log p\ge0.     \tag{2}
\]
Here the first bound uses any full square \(A\) over the finite crossed sums \(\mathbb C(K)*B\), with first determinant coefficient \(c(A)\) in the ordered series.
The second uses any integral rectangular group-ring matrix \(T\) of positive rank \(r\), any full submatrix \(A\) of size \(r\) and the [residue ranks of C567](Yin_C_A0567_v1.md#statement).
Nonnegativity of the omitted-zero logarithm includes rank zero and holds on every finite extension of \(G\).

We give a more precise sufficient condition in the proof for an individual countable comparison.
In particular a nonzero stable factor count at a single initial constituent can suffice without any period bound.
The example has a free group in the jump stabilizer, and the common divisors for every nonzero direction on the full jump are unbounded.
The general lower bound for arbitrary actions and orders remains open here.

## Argument

### Fixing a subgroup and a direction

Work first in a countable group.
Use the finite list, lattice \(L\le\Lambda\), positive ratio class \(P\) and primitive direction \(\psi:L\to\mathbb Z\) at which \(P\) survives from [C624 (4)](Yin_C_A0624_v1.md#a-weight-and-a-finite-list-independent-of-the-direction).
Write
\[
 H=\pi^{-1}H_0,\quad F=D_{\mathbb C}(H),\quad
 J_*=J_{[P]},\quad U=\pi(J_*),\quad
 \Gamma=J_*/H=U/H_0,\quad \Pi=(U\cap W)/H_0 .
\]
Thus \(J_*\) preserves the \(H\)-orbit of \(P\) and acts trivially on the jump quotient.
The tower restricts to this \(\Gamma\) as in [C625](Yin_C_A0625_v1.md#fixing-the-comparisons).

Fix one \(\Delta\) in (1).
Choose an extension \(\varphi:\Lambda\to\mathbb Q\) of \(\psi\) such that
\[
        A_*=\mathbb Z+\varphi(A_\Delta),\qquad
           \sup_{a\in A_*,\ s\in\mathcal S}
                     \gcd(\operatorname{den}(a),s)<\infty .           \tag{3}
\]
Indeed on the finite dimensional space \(\mathbb Q A_\Delta\cap\mathbb Q L\) the rational extensions of the maps in (1) separate points, by taking a multiple of each nonzero vector in \(A_\Delta\).
Thus they span the dual of the intersection.
Take a finite rational combination giving the prescribed extension of \(\psi\) there.
Condition (1) is preserved under such combinations by the [denominator calculation of C626](Yin_C_A0626_v1.md#choosing-the-direction).
Extend jointly with \(\psi\) to the rational span of \(\Lambda\) as in [C624](Yin_C_A0624_v1.md#choosing-the-direction-after-the-power).
Adding integers does not increase denominators.
This proves (3).

Put
\[
      \phi=\varphi\chi_0\pi|_H,\quad \Xi=\phi(H),\quad M=\ker\phi,
         \quad D'=D_{\mathbb C}(M),\quad T_C=D'*C,\quad
                              F_C=\operatorname{Frac}T_C
\]
for subgroups \(C\le\Xi\) containing \(\mathbb Z\).
These last subscripts refer to \(\phi\).
The rings are the directed unions of those for cyclic \(C\) inside the specified subgroup.
Indeed any finite list of degrees is contained in one cyclic subgroup and common right denominators exist at every such stage by [C549](Yin_C_A0549_v1.md#cyclic-stages-and-induction).
In particular \(F_\Xi=F\).
Take a sequence of nested cyclic groups \(C_i\) with \(C_0=\mathbb Z\) and union \(A_*\), allowing repetitions.
Take a simple constituent \(P_0\) of the image of \(P\) at \(T_{C_0}\) as in [C572](Yin_C_A0572_v1.md#multiplicities-measured-at-a-fixed-cyclic-subgroup).
Take \(P_{i+1}\) to be a simple constituent of induction of \(P_i\) to \(T_{C_{i+1}}\).
By exactness \(P_j\) occurs on induction from \(P_i\) whenever \(j\ge i\).

### Extending from a later cyclic subgroup

Let \(\mathcal O_i=J_*\cdot P_i\) be an orbit of isomorphism classes.
For cyclic \(D\le\Xi\) containing \(C_i\), and a right \(T_D\)-module \(Z\) of finite \(D'\)-dimension, define
\[
          u_{i,D}(Z)=\frac{1}{[D:C_i]}
                    \sum_{R\in\mathcal O_i}
                         [\operatorname{Res}_{T_{C_i}}Z:R] .          \tag{4}
\]
The brackets are composition multiplicities.
Even an infinite orbit has only finitely many nonzero terms.
For cyclic subgroups not containing \(C_i\), induce first to a common cyclic enlargement.
This is well defined by the restriction of induction into a direct sum of transports by group lifts in \(H\), since \(H\le J_*\).
It gives \(J_*\)-invariant additive nonnegative weights compatible with induction exactly as in [C572 (5)](Yin_C_A0572_v1.md#multiplicities-measured-at-a-fixed-cyclic-subgroup).
In particular it gives a homomorphism \(u_i:F^\times\to\mathbb Q\) on right fractions via cyclic cokernels.
It vanishes on \(H,D'^\times\).
On simple classes of every finite lattice \(L'\supseteq L\) use the weights given by localization, compatible with the divisor map by the same calculation in C572.
We also write \(u_i\) for these weights, specifying the stage by the argument.

We check precisely which properties of C624 are retained.
The weight \(u_i(P)\) is a positive integer because after induction to \(T_{C_i}\) the image of \(P\) contains \(P_i\) as a constituent.
At \(L'\) every class of positive value is an \(H\)-translate of a constituent of the induction of \(P\).
Indeed if (4) detects a module, further restriction to \(T_{C_0}\) contains \(jP_0\) as a factor for some \(j\in J_*\), since the restriction of \(P_i\) contains \(P_0\) by [C549](Yin_C_A0549_v1.md#cyclic-stages-and-induction).
Thus the original count of [C572 (5)](Yin_C_A0572_v1.md#multiplicities-measured-at-a-fixed-cyclic-subgroup) for \(jP_0\) is positive on the same induced module.
By compatibility it is positive before that induction.
This is a count for \(jP\), an \(H\)-translate of \(P\), so the assertion follows from [C572 (6)](Yin_C_A0572_v1.md#which-classes-the-weight-detects).
Consequently
\[
                              v_i=u_i/u_i(P)
\]
is the indicator of \(H\cdot P\) at \(L\), and every detected class at a larger lattice has the prescribed ratio.
It satisfies the pointwise bound on \(F^\times\) in [C625 (6)](Yin_C_A0625_v1.md#a-convergent-sequence-of-weights) uniformly over all these choices.
That bound uses only detection, invariance under \(H\), nonnegativity on classes and value one on \(P\).

Let \(S_i\) be the subring of \(F\) obtained by inverting elements of \(T_\Xi\) of value zero for \(v_i\).
The denominator proof, matrix criterion and both equalities of [C624 (3)](Yin_C_A0624_v1.md#one-coefficient-stage) hold for this ring.
Indeed the weights (4) are nonnegative on finite length modules and give the value on full polynomial matrices by triangular reduction.
In particular the injection of cokernels used in [C572 (9)](Yin_C_A0572_v1.md#positive-matrices-and-their-reductions) gives the right denominator condition.
The coset decomposition of a denominator in C624 (3) uses only nonnegativity on polynomials and the right ideal calculation at a cyclic stage.
This proves the assertion even for a cyclic stage not containing \(C_i\).

We therefore have precisely the same exceptional orbits and the same costs \(w_P,w_Q\) as in [C624 (4)–(6)](Yin_C_A0624_v1.md#testing-one-power).
The finite list there sees just the prescribed indicator at \(L\) after transport, and zero when the dilation is wrong.
The list is fixed before choosing \(\Delta,\varphi,i\) or any of the cyclic constituents.
The matrix criterion identifies the exceptional orbits from the nonzero values on this list.
All the actual comparison maps use the fixed larger division ring, and are admissible for each \(S_i\) by the same orbit calculation.
In particular the fixed matrices \(D_m\) are over \(S_i((\Gamma))\), are full over \(F((\Gamma))\) and satisfy
\[
                    \widehat v_i(\operatorname{Det}D_m)
                                    =w_P+m(w_Q-w_P) .                \tag{5}
\]
The hat denotes taking the first coefficient as in C624.
The full supports over \(B\) satisfy [C624 (7)](Yin_C_A0624_v1.md#supports-before-grouping-into-sites).

### A discrete limit on the restricted subgroup

We show that on \(F_{A_*}^\times\) the \(u_i\) eventually stabilize at an integer on each fixed argument.
For this consider first any fixed stage \(C_j\) and a finite length module \(Z\) there.
For \(i\ge j\), its weight \(u_i(Z)\) is the number of composition factors in \(\mathcal O_i\) on induction to \(C_i\), counting multiplicities.
These integers are nondecreasing, since induction is exact and each \(j'P_i\) with \(j'\in J_*\) induces to a module containing \(j'P_{i+1}\).

It suffices to bound \(u_i(P_0)\), with \(P_0\) the chosen simple at \(T_{C_0}\).
Indeed if a simple \(R\) at \(T_{C_j}\) contributes at a stage \(i\ge j\), some \(j'P_i\) occurs on induction from \(R\).
The same constituent occurs on induction from \(j'P_j\).
Hence \(R\) is a transport of \(j'P_j\) by a lift over \(C_i\), by [the common constituent criterion of C549](Yin_C_A0549_v1.md#cyclic-stages-and-induction).
In particular \(R\in\mathcal O_j\).
It follows by invariance and induction from \(P_0\) that
\[
                        u_i(R)=u_i(P_j)\le u_i(P_0)
\]
in this case.
The estimate by \(u_i(P_0)\) holds also for zero contribution.

On inducing \(P_0\) to \(C_i\), the counted constituents are exactly the orbit of \(P_i\) under the stabilizer of \(P_0\) in \(J_*\).
For if \(j'P_i\) occurs, \(P_0\) and \(j'P_0\) have a common constituent on induction.
Thus some lift \(h\) over \(C_i\) satisfies \(hj'P_0=P_0\).
Its transport on \(T_{C_i}\) is inner, so \(hj'P_i=j'P_i\).
The converse follows by transport of the induction.
Consequently
\[
          u_i(P_0)=e_i\,
             \big|\operatorname{Stab}_{J_*}(P_0)\cdot P_i\big|,       \tag{6}
\]
where \(e_i\) is the common multiplicity in that induction.

Apply [C626 (7)–(8)](Yin_C_A0626_v1.md#induction-and-twisting) with upper group
\[
             H_*=\phi^{-1}(A_*)\le H,\qquad
                          H_{*,0}=\pi(H_*)\le H_0 .
\]
For clarity, that calculation does not require \(H_{*,0}\) itself to be convex.
The kernel of the direction on \(H_*\) is still \(M\), the field of first coefficients is still \(\mathbb C(K)\), and \(J_*\) normalizes \(H_*\) and preserves \(\phi\).
Thus the two functions of [C626 (5)](Yin_C_A0626_v1.md#the-two-functions-on-the-coefficient-field) are formed on the orbits for \(H_{*,0}\), with its own subgroup of roots of unity and conditional invariance under the image of \(J_*\).
The leading coefficient calculation uses the order on \(\pi(M)\) inherited from \(B\).
All lift changes and conjugations used for the semilinear action of a cyclic generator are covered by these groups.
The indices \([C_i:\mathbb Z]\) satisfy the uniform bound of C626 (4) by (3), since the periods for \(H_{*,0}\) form a subset of \(\mathcal S\).
If the stable factor count \(d_{C_0}(P_0)\) of C626 is nonzero, a nonzero coordinate bounds the product of \(e_i\) and the total number of constituent classes.
Otherwise the twist estimate C626 (8) bounds (6) by twice the dimension of \(P_0\) times the bound of C626 (4).
This proves the required uniform bound.

The preceding argument also shows a more precise sufficient condition for the countable comparison.
For every \(\Delta\) under consideration one may instead choose an extension of \(\psi\) and a constituent \(P_0\) for which either (3) holds with just the periods for \(H_{*,0}\), or \(d_{C_0}(P_0)\ne0\) for this same \(H_{*,0}\).
In the latter case no common divisor bound is needed.
The group \(A_*\) is always \(\mathbb Z+\varphi(A_\Delta)\).
These choices are made separately for each \(P\).

All weights \(u_i(Z)\) at each fixed \(C_j\) therefore stabilize.
This includes the positive integers \(u_i(P)\) by applying the result to its finite length image at \(C_0\).
On \(F_{A_*}^\times\) take cyclic cokernels and then right fractions.
The eventual values of \(v_i\) form a \(J_*\)-invariant homomorphism
\[
             v_*:F_{A_*}^\times\longrightarrow b^{-1}\mathbb Z,
                       \qquad b=\lim_i u_i(P)\ge1 .                  \tag{7}
\]
It vanishes on \(H_*\).
No eventual constancy on all of \(F^\times\) is needed.

### Controlling the ring at the limit

Let \(S_*\) be the subring of \(F_{A_*}\) obtained by inverting the nonzero elements of \(T_{A_*}\) with \(v_*=0\).
The stabilized weights on finite length modules are nonnegative, additive and compatible under induction by taking eventual values in the identities (4).
Thus the same right denominator, matrix and ideal calculations as in [C624](Yin_C_A0624_v1.md#one-coefficient-stage) apply to \(S_*\).
For a common right multiple, or the generators of a finitely generated right ideal, first use one containing cyclic stage for all numerators and denominators.
The injection for the denominator calculation uses the stabilized module weight there.
After the unit denominators are removed a finite list generates a principal right ideal in that stage, hence also in \(S_*\).
The right fraction ring is \(F_{A_*}\).
A full polynomial matrix has determinant value the weight of its cokernel at a common stage.
For a full matrix over \(S_*\) clear the denominators on the right column by column and reduce the polynomial matrix to triangular form at a common stage.
All its diagonal values are nonnegative, and if their sum is zero then all diagonal entries are units in \(S_*\).
The converse follows by applying nonnegativity also to the inverse.
In particular (7) permits the [discrete comparison of C624](Yin_C_A0624_v1.md#a-discrete-coefficient-calculation).

We need the inclusion
\[
                       F_{A_*}\cap\bigcap_i S_i\ \subseteq\ S_* .      \tag{8}
\]
For \(x\) on the left fix \(C_j\) with \(x\in F_{C_j}\).
Choose a generator \(z\ne0\) of the right ideal
\[
                         \{d\in T_{C_j}:xd\in T_{C_j}\}.
\]
It depends only on \(x\) and this stage.
By the denominator argument of C624 (3) we have \(v_i(z)=0\) for every \(i\) since \(x\in S_i\).
Indeed the coefficients of a denominator at the cosets of \(C_j\) in \(\Xi\) are right multiples of \(z\), so the entire denominator is a right multiple and both factors have nonnegative value.
Thus \(v_*(z)=0\) and \(x=(xz)z^{-1}\in S_*\).
It is essential here that one can use the same generator \(z\) before taking the limit.

### A common weight for the outer quotients

Return to the tower with starting group \(\Pi\).
As in [C625 (8)](Yin_C_A0625_v1.md#a-convergent-sequence-of-weights) fix one countable division subring \(F_0\le F\) containing \(H\) and all the coefficients of the \(D_m\) with the chosen lifts, and invariant under \(J_*\).
Exhaust \(W\) by finitely generated subgroups \(\Delta_l\) increasing with \(l\).
For each \(l\) make the preceding choices, denoting the resulting weights and rings on the large field by \(v_{l,i},S_{l,i}\).
All \(v_{l,i}(x)\) for any fixed \(x\in F^\times\) have a common bound as proved after (4).
On \(F_0^\times\) first take a pointwise convergent subsequence in \(i\) for each fixed \(l\), with limit \(v_l\), and then a pointwise convergent subsequence in \(l\) of these limits, with limit \(v\).
Countability and diagonal subsequences suffice in both steps.
Use the invariant subring
\[
                             S_0=F_0\cap\bigcap_{l,i}S_{l,i}
\]
with all indices before extraction.
The weights vanish on \(H\), and \(S_0\) contains it in its units.
The value for any fixed determinant over \(F_0((Y))\) for \(Y\le\Gamma\) passes to both limits by using fixed pivots and their fixed first coefficients as in C625 (8).
In particular (5) holds for \(v\).

Use the subrings \(R_Y\) over \(S_0\) of [C625 (9)](Yin_C_A0625_v1.md#positivity-over-the-starting-subgroup), with the full supports bounded by finite unions of \(P_1^* b'\cap U\) for finite positive alphabets in \(B\).
Consider one square \(D\) over \(R_\Pi\) full over \(F_0((\Pi))\).
Its full supports lie in \(\Delta_l\cap U\) for all sufficiently large \(l\), by the [finite itinerary calculation of C624](Yin_C_A0624_v1.md#supports-before-grouping-into-sites) applied with \(W\).
Fix such an \(l\), and for this paragraph suppress \(l\) in the directional notation.

Take the outer group to be the image of \(\Delta_l\cap U\) in \(\Pi\), lifting it in \(J_*\) with \(B\)-degrees in \(\Delta_l\cap U\).
All factors are in \(H_*\), hence units of \(S_*\), and conjugation preserves \(T_{A_*},v_*,S_*\) by construction.
After removing each new lift the inner supports are in \(\Delta_l\cap H_0\), so have \(\phi\)-degrees in \(A_*\).
Thus each coefficient is in \(F_{A_*}\).
For this last assertion take an expression \(xd=a\) over \(T_\Xi\), making the denominator contain a term of degree zero by a homogeneous right translation.
Restriction to the \(A_*\)-part yields a nonzero denominator in \(T_{A_*}\) exactly as in C624 (3), using the finite coset decompositions in the original order.
The new coefficients also belong to all \(S_{l,i}\), since changes of lifts use elements of \(H\).
Consequently (8) puts every coefficient in \(S_*\).

By elimination the matrix is full over the new series division ring with coefficients in \(F_{A_*}\).
In that calculation each first coefficient of a pivot is in \(F_{A_*}\cap F_0\), since the original entries also use \(F_0\) and all lift changes are in \(H\).
The same finite elimination can be made in both coefficient rings inside \(F\).
Hence the determinant value for \(v_l\) is the one for \(v_*\) by (7), with the changes of lifts costing zero.
The discrete comparison gives nonnegativity.
Passing to the limit in \(l\) proves C625 (9) at \(\Pi\) for \(v\).

The [tower argument of C625](Yin_C_A0625_v1.md#passing-through-the-tower) applies without change to these rings and \(v\).
It uses the same full supports, the starting matrix inequality, invariance and zero values on \(H\).
Therefore the left side in (5) for \(v\) is nonnegative for every \(m\), giving \(w_Q-w_P\ge0\).
The [signed orbit sum in C624](Yin_C_A0624_v1.md#choosing-the-direction-after-the-power) proves the jump comparison.
In the general alternative, on restriction to subgroups the jump quotient embeds in the previous one, \(W\) is intersected with the subgroup, and only fewer periods need testing.
Thus (1) passes to the restriction, with tower inheritance as in C625.
The [concluding steps of C626](Yin_C_A0626_v1.md#the-integer-count-and-the-regular-determinant) give (2) including the stated approximation and finite extensions.

### A free group and a dilation

Put \(D_*=\mathbb Z[1/6]\), and use free abelian groups \(X,Y\) with bases \(x_{i,k}\) for \(i,k\in\mathbb Z\) and \(y_j\) for \(j\in\mathbb Z\), respectively.
As in [C625](Yin_C_A0625_v1.md#a-central-extension-and-a-shift), give \(V=X\times Y\times D_*\) the product
\[
  (a,b,c)(a',b',c')=(a+a',b+b',c+c'+\omega(a,b')),\qquad
                   \omega(x_{i,k},y_j)=3^k2^{i-j},
\]
using the bilinear extension.
Write \(z_c=(0,0,c)\).
Let \(t\) shift both \(i\) and \(j\) up by one and fix the other coordinates.
Let \(s\) shift \(k\) up by one, fix \(Y\) and multiply the central coordinate by three.
These are commuting automorphisms by the formula for \(\omega\).
With \(F_2\) a free group of rank two take
\[
              B=\big((V\rtimes\langle t\rangle)\times F_2\big)
                                                \rtimes\langle s\rangle
\]
where \(s\) fixes \(t,F_2\).
The group is finitely generated by \(x_{0,0},y_0,t,s\) and the two free generators, since the shifts give all basis elements and their commutators give every \(z_{3^k2^{i-j}}\), generating the stated central copy of \(D_*\).

Determine signs first by the exponent of \(s\), then by a Magnus order of \(F_2\) as in [C624](Yin_C_A0624_v1.md#a-free-group-in-the-normalizer), then by the exponent of \(t\), the vector in \(X\), the vector in \(Y\) and finally the coordinate in \(D_*\) with its ordinary order.
For the vectors use the first nonzero coefficient at the least index, ordering \((i,k)\) lexicographically.
The vectors have finite support and the shifts preserve these comparisons.
The central coordinate is acted on by positive scaling, and the free factor has a bi-order and commutes with the other factors.
Thus each order on the successive kernels or their quotients is invariant under ambient conjugation, giving a bi-order.
All jumps except \(1<D_*\) have cyclic quotient by their first nonzero exponent, vector position or Magnus coefficient, as in C624–C625.
At the bottom jump,
\[
                 H_0=D_*,\qquad W=J_0=(V\rtimes\langle t\rangle)
                                                        \times F_2 .
\]
This is convex since it is the kernel of the exponent of \(s\).

Take the subgroup \(C=\mathbb Z[1/2]\le D_*\), the kernel \(K=\mathbb Z^{(B/C)}\) with the left permutation action and \(G=K\rtimes B\).
Every site period under an element of \(D_*\) is a power of three since conjugation preserves \(D_*\) and \(D_*/C\) is a union of cyclic groups of order a power of three.
The same is true for vector periods by the finite support argument of [C626](Yin_C_A0626_v1.md#an-example-with-unbounded-periods-and-dyadic-denominators).
For each finitely generated \(\Delta\le W\) the \(k\)-indices appearing in \(X\) are bounded below, since \(t\) preserves \(k\).
The denominators of the central coordinates of the generators have bounded powers of three.
The product formula, also applied to inverses, and the \(t\)-shifts then place all central coordinates in \(3^{-b}\mathbb Z[1/2]\) for a fixed \(b\ge0\).
Thus the inclusion of \(A_\Delta\) in \(\mathbb Q\) satisfies (1) with bound \(3^b\).
The tower can have length zero and (2) follows.

For comparison the period of \(e_C\) under \(z_{3^{-i}}\) is \(3^i\) for every \(i\ge1\).
Every nonzero rational direction on the full \(D_*\) is multiplication by a fixed nonzero rational and has arbitrarily high powers of three in its denominators.
Thus the [global condition of C626](Yin_C_A0626_v1.md#statement) fails.
On any equivariant quotient satisfying that condition at this jump, all periods of the images of this vector under the same elements must divide one \(3^b\).
Applying this at \(i=b+1\) forces \(z_{1/3}\) to fix the image of \(e_C\), so such quotients cannot separate this vector from \(e_{z_{1/3}C}\).

We record also why the earlier order and hull conditions do not account for the example.
The class \(\mathcal C\) of [C627](Yin_C_A0627_v1.md#statement) contains no group admitting a subgroup free of rank two.
For an elementary verification, a nontrivial normal subgroup of \(F_2\) contains such a free pair.
Take a cyclically reduced nonempty word \(w\) in it by conjugation.
Choose a letter \(a\) different from the first letter of \(w\) and the inverse of the last, and choose a letter \(b'\) distinct from \(a,a^{-1}\).
With \(h=a b' a^{-1}\), alternating nonzero powers of \(w\) and \(hwh^{-1}\) remain reduced after expanding each conjugated power.
The choices exclude cancellation between either sign of a power of \(w\) and either adjacent \(h\) or \(h^{-1}\).
Thus these two words freely generate.

In an order on \(F_2\) with well-ordered convex subgroups, take a smallest convex subgroup containing a free pair.
The larger of the two jumps of the pair contains both elements in its upper subgroup, which is contained in the chosen subgroup.
The lower subgroup contains their nontrivial commutator and meets the group they generate in a normal subgroup since the quotient is abelian.
It therefore contains a free pair, a contradiction.
This excludes \(F_2\) in every initial group of C627 by applying its local hypothesis to \(F_2\) itself.
The exclusion passes to subgroups, directed unions and quotients, since free generators lift from a quotient.
It passes to extensions by the normal subgroup observation, and to finite-index overgroups by taking nonzero powers of the two free generators in the subgroup.
This proves the assertion about \(\mathcal C\).

In the original [tower test of C625](Yin_C_A0625_v1.md#statement), a starting convex subgroup projecting nontrivially to \(F_2\) contains the entire lower \(V\rtimes\langle t\rangle\).
Already \(\langle x_{0,0},y_0,t\rangle\) meets \(D_*\) in a subgroup containing \(\mathbb Z[1/2]\) by commutators, so integer characters cannot separate that intersection.
If the starting subgroup has zero projection to \(F_2\), intersect each stage of the tower with the copy of \(F_2\) in \(J_0/H_0\).
The intersections start at the identity, form a continuous tower and each successor quotient embeds in a group with the initial local order condition.
By successive extensions and unions this would exclude a free pair from the final \(F_2\), which is impossible.
Also [C627 (4)](Yin_C_A0627_v1.md#consequence-for-group-rings) cannot hold here since its upper subgroup contains this \(F_2\) and its lower subgroup lies in \(H_0\).

These comparisons apply also to the individual stabilizer of the positive class of \(1-2z_1\) at the lattice generated by \(z_1\).
Indeed the [linear calculation of C623 v2](Yin_C_A0623_v2.md#an-example-with-an-infinite-decreasing-chain-in-every-order) gives weight \(\log 2\).
Every element of the copy of \(J_0\) preserves the coefficient ring and fixes \(z_1\), also on equivariant quotients.
This gives the entire right group for that class.
The distinctions concern the criteria with this order and do not rule out other approaches to this example.

## Current assessment

[Selected decision](#decision-reviewed-local-period-divisors)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-14T16:42 |
| status | open |
| reason | The restriction count based at a later cyclic subgroup extends to the full group of degrees. On the subgroup required by the support calculation the counts stabilize at integers by a bound for one initial simple. The proof awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Local condition (1), bounds (2), tower, individual stabilizers, subgroups, equivariant quotients and finite extensions. |
| argument | [Argument](#argument) | Whole proof including (3)–(8), the condition on one constituent, localization at the limit, both subsequences, the example and the exclusion of a free pair. |
| dependency | [C624](Yin_C_A0624_v1.md#one-coefficient-stage) | Denominator restriction, discrete comparison, fixed list, power identity, full supports, finite itineraries, jump sum and Magnus order. |
| dependency | [C572](Yin_C_A0572_v1.md#multiplicities-measured-at-a-fixed-cyclic-subgroup) | Initial restriction count, detection (6), localization (9) and finite lattice inputs. |
| dependency | [C549](Yin_C_A0549_v1.md#cyclic-stages-and-induction) | Induction at a cyclic stage, conjugacy criterion, restriction and determinant calculation. |
| dependency | [C626](Yin_C_A0626_v1.md#induction-and-twisting) | Denominator and period comparison, stable factor count, bounds (7)–(8) and passage to the integral estimates. |
| dependency | [C625](Yin_C_A0625_v1.md#a-convergent-sequence-of-weights) | Pointwise bound, subrings, tower, restricted order, example of the pairing and application to logarithms. |
| dependency | [C568](Yin_C_A0568_v1.md#from-the-count-to-the-logarithm) | Finite lattices, jump restriction and ensuing approximation and finite extensions. |
| dependency | [C567](Yin_C_A0567_v1.md#statement) | Rank and arithmetic bounds. |
| dependency | [C627](Yin_C_A0627_v1.md#statement) | The class and alternative (4) compared in the example. |
| dependency | [C623 v2](Yin_C_A0623_v2.md#an-example-with-an-infinite-decreasing-chain-in-every-order) | Scalar skew Laurent class and its logarithm in the example. |

### Decision reviewed-local-period-divisors

| Field | Value |
| --- | --- |
| date | 2026-12-14T16:51 |
| status | proved |
| reason | A restriction count from each later cyclic subgroup preserves the indicator at the original lattice. Its values on the required subgroup stabilize by a bound for one simple constituent. Two successive limits give a common weight for the tower without changing the costs of the comparisons. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Local condition (1), bounds (2), tower, individual stabilizers, subgroups, equivariant quotients and finite extensions. |
| argument | [Argument](#argument) | Whole proof including (3)–(8), the condition on one constituent, localization at the limit, both subsequences, the example and the exclusion of a free pair. |
| dependency | [C624](Yin_C_A0624_v1.md#one-coefficient-stage) | Denominator restriction, discrete comparison, fixed list, power identity, full supports, finite itineraries, jump sum and Magnus order. |
| dependency | [C572](Yin_C_A0572_v1.md#multiplicities-measured-at-a-fixed-cyclic-subgroup) | Initial restriction count, detection (6), localization (9) and finite lattice inputs. |
| dependency | [C549](Yin_C_A0549_v1.md#cyclic-stages-and-induction) | Induction at a cyclic stage, conjugacy criterion, restriction and determinant calculation. |
| dependency | [C626](Yin_C_A0626_v1.md#induction-and-twisting) | Denominator and period comparison, stable factor count, bounds (7)–(8) and passage to the integral estimates. |
| dependency | [C625](Yin_C_A0625_v1.md#a-convergent-sequence-of-weights) | Pointwise bound, subrings, tower, restricted order, example of the pairing and application to logarithms. |
| dependency | [C568](Yin_C_A0568_v1.md#from-the-count-to-the-logarithm) | Finite lattices, jump restriction and ensuing approximation and finite extensions. |
| dependency | [C567](Yin_C_A0567_v1.md#statement) | Rank and arithmetic bounds. |
| dependency | [C627](Yin_C_A0627_v1.md#statement) | The class and alternative (4) compared in the example. |
| dependency | [C623 v2](Yin_C_A0623_v2.md#an-example-with-an-infinite-decreasing-chain-in-every-order) | Scalar skew Laurent class and its logarithm in the example. |
| review | [Independent finding R579](../audits/reviews/Yin_R_A0579_v1.md#finding) | Full proof of (1)–(8), including the condition on a single constituent, the localization calculation, both subsequences, the tower, individual stabilizers, subgroups, equivariant quotients, finite extensions and the example. |
