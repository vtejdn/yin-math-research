---
author: Yin
---

# Ore vertex comparison and finite cyclic-coset primitives

This bounded investigation continues [C370](../claims/Yin_C_A0370_v1.md#statement) for [S_A0002](../strategies/Yin_S_A0002.md#current-allocation) and the original [A0001](../tasks/Yin_T_A0001_v1.md#contract).
It proves a sufficient condition for pulling a vertex boundary back to the finite-coset subspace, and isolates the step not supplied by a division closure alone.
The Ore conventions and ordinary fraction construction are reused from the [selected Lin06 source audit](../audits/literature/Lin06/Yin_U001.md#crossed-product-and-ore-conventions).
The result is a method calibration, not a claim of a new group class or unrestricted Tor vanishing.

## Statement

Let \(G=A*_C B\), with \(C=\langle b\rangle\cong\mathbb Z\), and use
\[
 H=\ell^2(G),\qquad U=L^0(\mathcal N(G)),\qquad
 \Lambda=\mathbb C[C].
\]
Let \(X=X_C\), \(Y=Y_C\), and \(\mathcal E=\mathcal F_C^{\mathrm{alg}}\) be the actual modules and finite-rank subspace of C370:
\[
 X=\ell^2(C)\otimes_\Lambda\mathbb CG\subset H,\qquad
 Y=\mathbb CG\otimes_\Lambda\ell^2(C)\subset H,\qquad
 \mathcal E=\Theta(X\otimes_{\mathbb C}Y).
 \tag{1}
\]
The right-coset and left-coset embeddings in (1) are those already proved in C370.

Fix one vertex, called \(A\), and put \(R=\mathbb C[A]\).
Assume that \(R\) is a two-sided Ore domain and every nonzero element of \(R\) acts injectively in the regular representation of \(A\).
Let \(D_A\) be its actual division closure in \(U(A)\), embedded in \(U\).
Then \(D_A\) is the embedded classical Ore division ring, and both canonical maps
\[
 \begin{split}
 j_A &: X\otimes_R Y\longrightarrow H\otimes_R H,\\
 k_A &: X\otimes_R Y\longrightarrow U\otimes_R U
                                  \cong U\otimes_{D_A}U
 \end{split}
 \tag{2}
\]
are injective.
All tensors in (2) are algebraic; the second map uses the canonical \(L^2\)-to-affiliated inclusions.

Consequently, for the right conjugation action on finite-rank operators,
\[
                \mathcal E\cap
                    \bigl(\mathcal F(H)I_{\mathbb C[A]}\bigr)
                         =\mathcal E I_{\mathbb C[A]}.
 \tag{3}
\]
If both vertices meet the stated Ore and regular-injectivity conditions, then
\[
 \mathcal E\cap\mathcal F(H)I_{\mathbb C[A]}
            \cap\mathcal F(H)I_{\mathbb C[B]}
                         =\mathcal E I_{\mathbb C[C]}.
 \tag{4}
\]
Thus an operator \(T\in\mathcal E\) may be supplied with unrestricted finite-rank vertex primitives; it still has the unique edge primitive in \(\mathcal E\) provided by C370.
Condition \(T\in\mathcal E\) remains essential to the proved scope.
Equation (4) is not the intersection assertion on all of \(\mathcal F(H)\).

The accompanying free-ideal calculation shows that flatness of an embedded module and division of the vertex closure alone do not ensure injectivity after scalar extension.
It is not a counterexample for the specific modules in (1).
Under the separate hypothesis \(\operatorname{Cent}_{D_A}(b)=\mathbb C(b)\), multiplication \(U(C)\otimes_{\mathbb C(b)}D_A\to U(A)\) is injective for the single cyclic leg.
That assertion is not promoted to the complete finite-coset comparison without its additional relation descent.

## Argument

### Proof of the Ore comparison

#### The vertex division ring is an actual affiliated localization

A nonzero \(r\in R\) has zero regular kernel by hypothesis.
In the finite group von Neumann algebra the initial and final support projections of an operator have equal trace.
Its range is therefore dense as well, so \(r\) is a unit of \(U(A)\).
The canonical subgroup embedding preserves these supports and inverses in \(U\).

By the two-sided Ore construction, \(R\) has a classical division ring \(D\) whose elements have both forms
\[
                             as^{-1},\qquad t^{-1}c,
                  \qquad 0\ne s,t\in R,\quad a,c\in R.
 \tag{5}
\]
Its universal property extends the canonical map \(R\to U(A)\), since all denominators are actual affiliated units.
The resulting unital map \(D\to U(A)\) is injective because its source is a division ring.
We henceforth regard \(D\) as this subring, not as an abstract replacement for the regular representation.

Every fraction in (5) lies in \(D_A\).
Conversely the image of \(D\) is a division ring containing \(R\), and the inverse of each nonzero image is its actual inverse in \(U(A)\).
It is closed under the scalar inversions defining \(D_A\).
Thus
\[
                                  D=D_A.
 \tag{6}
\]
This is the same analytic distinction retained in the [Ore applicability boundary](../audits/literature/Bar19/Yin_U001.md#affiliated-applicability-boundary): an algebraic domain and Ore fractions alone would not have supplied the regular-injectivity hypothesis.

#### The restricted modules remain flat over the vertex ring

C370 proves that \(X\) is flat as a right \(\mathbb CG\)-module and \(Y\) is flat as a left \(\mathbb CG\)-module.
The group ring \(\mathbb CG\) is free as both a left and a right \(R\)-module, using right and left \(A\)-coset representatives, respectively.
For an injection \(N\to N'\) of left \(R\)-modules, first apply the free right \(R\)-module \(\mathbb CG\), then the flat right \(\mathbb CG\)-module \(X\).
The associativity identification
\[
 X\otimes_R N
       \cong X\otimes_{\mathbb CG}
                         (\mathbb CG\otimes_R N)
 \tag{7}
\]
shows that \(X\) is flat as a right \(R\)-module.
The corresponding two operations on the other side show that \(Y\) is flat as a left \(R\)-module.
This restriction argument does not assert flatness of \(H\) over \(R\).

#### Each localized leg embeds in the affiliated ring

Define
\[
                         X_D=X\otimes_R D,\qquad
                         {}_D Y=D\otimes_R Y.
 \tag{8}
\]
There are multiplication maps
\[
 \mu_X:X_D\longrightarrow U,\quad x\otimes d\longmapsto xd,
 \qquad
 \mu_Y:{}_D Y\longrightarrow U,\quad d\otimes y\longmapsto dy.
 \tag{9}
\]
They are well-defined right and left \(D\)-module maps, respectively, in the affiliated ring.

The right Ore condition supplies a common right denominator for finitely many \(d_i\in D\).
Write \(d_i=a_i s_i^{-1}\), and choose a nonzero common right multiple \(q=s_i t_i\) of the \(s_i\)'s.
The multiplication order gives \(s_i^{-1}=t_iq^{-1}\), so
\[
                \sum_i x_i\otimes d_i
                  =\left(\sum_i x_i a_i t_i\right)\otimes q^{-1}
                  =x\otimes q^{-1}
                  \quad\text{for some }x\in X.
 \tag{10}
\]
If its image in \(U\) is zero, then \(xq^{-1}=0\).
Right multiplication by the actual unit \(q\) gives \(x=0\).
The tensor in (10) is therefore zero, proving injectivity of \(\mu_X\).

For the left leg write \(d_i=s_i^{-1}a_i\) and choose a common nonzero left multiple \(q=t_i s_i\).
Then \(s_i^{-1}=q^{-1}t_i\), and the left Ore condition writes the finite sum in \(D\otimes_RY\) as
\[
                   \sum_i d_i\otimes y_i
                      =q^{-1}\otimes\left(\sum_i t_i a_i y_i\right)
                      =q^{-1}\otimes y
                                  \quad(y\in Y,\ 0\ne q\in R).
 \tag{11}
\]
Its image vanishes only if \(q^{-1}y=0\), hence \(y=0\) after multiplication by \(q\) on the left.
This proves injectivity of \(\mu_Y\).
The right-leg and left-leg arguments use different denominator directions.
For an ordinary group algebra the involution interchanges the two Ore conditions, but no such interchange is being silently used for a general ring.

Products \(xd\) and \(dy\) in (9) need not lie in \(H\).
For example, even on a cyclic subgroup the reciprocal of \(b-1\) is affiliated but is not square-integrable.
Equations (8)--(11) construct subspaces of \(U\), not Hilbert-space localizations.

#### The tensor of the localized legs is still embedded

The map \(X\to X_D\), \(x\mapsto x\otimes1\), is injective: its composite with \(\mu_X\) is the given inclusion \(X\subset U\).
It is a map of right \(R\)-modules.
Tensoring it with the flat left \(R\)-module \(Y\) gives an injection
\[
                 X\otimes_RY\longrightarrow X_D\otimes_RY.
 \tag{12}
\]
There is a canonical associativity isomorphism
\[
             X_D\otimes_RY
                  \cong X_D\otimes_D(D\otimes_RY)
                  =X_D\otimes_D{}_D Y.
 \tag{13}
\]
It sends \(u\otimes y\) to \(u\otimes(1\otimes y)\); its inverse sends \(u\otimes(d\otimes y)\) to \(ud\otimes y\).
These formulas check the sides and all balancing relations directly.

Every module over a division ring is a vector space and is flat on its indicated side.
Thus the two injections in (9) give an injection
\[
                     X_D\otimes_D{}_D Y
                              \longrightarrow U\otimes_DU.
 \tag{14}
\]
For example, first tensor \(\mu_X\) with the left \(D\)-module \({}_D Y\), then tensor \(\mu_Y\) with the right \(D\)-module \(U\).
Combining (12)--(14) proves that the natural map
\[
                            X\otimes_RY\longrightarrow U\otimes_DU
 \tag{15}
\]
is injective.
The proof uses flatness of the already specified modules and of vector spaces over \(D\).
It does not replace a general division closure by a flat \(R\)-localization.

#### Balancing over \(R\) and \(D\)

The two ambient \(U\) factors are genuine left and right \(D\)-modules.
In \(U\otimes_RU\), balancing an \(r\in R\setminus\{0\}\) on \(ur^{-1}\otimes r^{-1}v\) gives
\[
                          u\otimes r^{-1}v
                                 =ur^{-1}\otimes v.
 \tag{16}
\]
Hence every inverse of a nonzero \(r\in R\), and then every fraction in \(D\), is already balanced.
The canonical quotient map is consequently an isomorphism
\[
                             U\otimes_RU\cong U\otimes_DU.
 \tag{17}
\]
No corresponding assertion \(H\otimes_RH=H\otimes_DH\) is available: the latter notation is not supplied with a \(D\)-module structure on \(H\).

The composite
\[
 X\otimes_RY\longrightarrow H\otimes_RH
          \longrightarrow U\otimes_RU
          \xrightarrow{\ (17)\ } U\otimes_DU
 \tag{18}
\]
is precisely (15).
It is injective, so its first map is injective.
This proves both comparisons in (2).
The argument does not assert that the middle map in (18) is injective on the entire Hilbert balanced tensor product.

#### Pulling back an actual vertex boundary

Under the exact tensor-to-operator identification in [C370](../claims/Yin_C_A0370_v1.md#the-operator-action-and-balanced-quotients),
\[
 \mathcal E/\mathcal EI_{\mathbb C[A]}
        \cong X\otimes_RY,\qquad
 \mathcal F(H)/\mathcal F(H)I_{\mathbb C[A]}
        \cong H\otimes_RH.
 \tag{19}
\]
The comparison \(j_A\) is the map induced by \(\mathcal E\subset\mathcal F(H)\).
Its injectivity is exactly (3).

If \(T\in\mathcal E\) has full finite-rank boundary representations at both Ore vertices, (3) for each vertex supplies restricted representations with primitives in \(\mathcal E\).
C370 then gives (4) and its unique finite-rank edge primitive.
In fact the stronger comparison \(k_A\) already pulls back vanishing in the corresponding affiliated balanced tensor.
Throughout this step the tensor representing \(T\) starts in \(X\otimes_{\mathbb C}Y\).
No pullback for an arbitrary element of \(H\otimes_{\mathbb C}H\) has been proved.

### What survives without Ore

Suppose only that the actual \(D_A\) is a division ring.
The final balancing identification still holds.
Indeed, in \(U\otimes_RU\), the set of coefficients \(d\) balanced for all two outer factors is closed under sums and products.
If a balanced coefficient \(d\) is an actual unit, the calculation (16), with \(d\) in place of \(r\), balances \(d^{-1}\).
Thus the scalar inverse construction of \(D_A\) makes every \(d\in D_A\) balanced, proving (17) at this scope as well.

Also \(X\) and \(Y\) remain flat over \(R\), independently of any Ore property.
The natural map \(X\to X\otimes_R D_A\) is injective because multiplication into \(U\) sends \(x\otimes1\) to \(x\).
Thus the injection (12), and the identification (13), remain available.

The missing step is different:
\[
 X\otimes_RD_A\longrightarrow U,\qquad
 D_A\otimes_RY\longrightarrow U
 \tag{20}
\]
have not been proved injective without Ore.
For a finite equality
\[
                              \sum_i x_i d_i=0\quad\text{in }U,
 \tag{21}
\]
one needs to prove that \(\sum_i x_i\otimes d_i=0\) already in the first module of (20), and analogously on the other side.
In (10) this was achieved by a single denominator in the original group ring.
A non-Ore division closure may require matrix or nested rational inverses, and membership of all coefficients in \(U\) does not by itself clear the relation.

If both maps in (20) are independently injective for a given vertex, the rest of (12)--(19) proves the same affiliated and Hilbert comparison without Ore.
This is a sufficient relation-descent interface on the actual finite-coset modules.
No implication from the mere division property to (20) is asserted.

### A flat module can lose injectivity on extension to the actual division ring

The following actual free-group example rules out a tempting general argument for (20).
It is not a counterexample for the special \(X,Y\) of C370.

Let \(F=F(u,v)\), \(S=\mathbb CF\), and let \(D_F\subset U(F)\) be its known actual division closure, using the [free-group division-ring result](../audits/literature/Lin00/Yin_U004.md#the-division-ring-and-free-field-assertions-are-separate).
Put \(p=u-1\), \(q=v-1\), and take the right ideal
\[
                               I=pS+qS\subset S.
 \tag{22}
\]
The free-pair tree argument in [L_A0081 v2](../ledger/Yin_L_A0081_v2.md#the-free-face-condition-forbids-a-finite-scalar-row-elimination), after taking adjoints, gives
\[
                          pr+qs=0\ \Longrightarrow\ r=s=0.
 \tag{23}
\]
Thus \(p,q\) are a free right \(S\)-basis of \(I\), and \(I\) is flat.
Nevertheless the multiplication map
\[
                               I\otimes_SD_F\longrightarrow D_F
 \tag{24}
\]
has the nonzero kernel tensor
\[
                         p\otimes(-p^{-1}q)+q\otimes1.
 \tag{25}
\]
It is nonzero because, in the basis \(p,q\), its coordinates are \((-p^{-1}q,1)\in D_F^2\).
Its product is \(-q+q=0\).

Hence even a free right submodule of the original group ring need not remain embedded by multiplication after scalar extension to the actual division closure.
Flatness of that submodule, its original inclusion into \(U(F)\), and division of \(D_F\) do not imply the needed multiplication injection.
The example does not identify \(I\) with \(X_C\), does not refute (2) under a weaker hypothesis for \(X_C,Y_C\), and does not refute Atiyah integrality for a free group.
It isolates the unsupported general module principle.
The failure of scalar Ore clearing here is already the [Lin06 free-subgroup obstruction](../audits/literature/Lin06/Yin_U001.md#free-subgroup-obstruction).

### A conditional test for one actual cyclic leg

There is a stronger sufficient condition for the single edge leg inside one vertex, separate from the complete maps (20).
Assume \(D=D_A\) is a division ring and, for the actual edge generator \(b\in A\),
\[
                              \operatorname{Cent}_D(b)=K,
                              \qquad K=\mathbb C(b).
 \tag{26}
\]
Then multiplication is injective on
\[
                              U(C)\otimes_KD\longrightarrow U(A).
 \tag{27}
\]
Here \(U(C)\) is a right vector space over \(K\), since every nonzero rational function of the Haar unitary \(b\) is an actual unit.
The nonzero elements of \(U(C)\) are not assumed to be units.

To prove (27), suppose a finite list \(f_1,\ldots,f_n\in U(C)\), linearly independent over \(K\), has a nonzero right dependence over \(D\).
Choose a dependent sublist of least size and omit zero coefficients.
A one-term relation is impossible because its nonzero coefficient in \(D\) is an actual unit.
Normalize the last coefficient on the right to obtain
\[
                         f_1d_1+\cdots+f_{n-1}d_{n-1}+f_n=0.
 \tag{28}
\]
Each \(f_i\) commutes with \(b\).
Subtract the product of (28) by \(b\) on the right from its product by \(b\) on the left:
\[
                         \sum_{i<n}f_i(bd_i-d_i b)=0.
 \tag{29}
\]
Minimality makes the shorter list right-linearly independent over \(D\).
Thus every coefficient in (29) is zero, and (26) gives \(d_i\in K\).
Equation (28) then contradicts the original \(K\)-independence.
Every finite tensor can be written using a \(K\)-independent list of first factors, so this proves (27).
All products here are affiliated-ring products; no Hilbert-domain cancellation is used.

In particular (26) gives the single-leg injection
\[
                      \ell^2(C)\otimes_\Lambda D
                                      \longrightarrow U(A).
 \tag{30}
\]
For clarity, first localize the cyclic factor:
\[
                  Z=\ell^2(C)\otimes_\Lambda K\subset U(C).
 \tag{31}
\]
The inclusion in (31) follows from the elementary cyclic common-denominator argument: a finite tensor is \(f\otimes s^{-1}\), and \(fs^{-1}=0\) forces \(f=0\).
Tensoring this inclusion over the field \(K\) with the left \(K\)-vector space \(D\) preserves injection, and
\[
                  \ell^2(C)\otimes_\Lambda D\cong Z\otimes_K D.
 \tag{32}
\]
Now apply (27).
The actual group division closure is stable under adjoints, so taking adjoints and reversing the two factors gives the corresponding left-leg assertion.

Condition (26) is not automatic from division of \(D_A\), and is not necessary for the Ore proof.
For example an abelian vertex has a much larger centralizer.
No claim that (26) holds for the congruence vertex in C370 is made.
Moreover (30) treats the one component with the group translate equal to the identity.
The full \(X\) has tensors with factors \(f_i g_i\) for different translates \(g_i\), and their localized relations can mix different cyclic-subgroup positions.
This unit does not extend the minimal-dependence argument to those double-coset components or claim the full comparison from (26).

### Scope and the next missing interface

For the central-edge example \(A=C\times\langle a\rangle\), \(B=C\times\langle c\rangle\), both group rings are commutative Laurent domains with the required regular injectivity, and the proof applies.
Its amalgam \(C\times F(a,c)\) is already a free-by-cyclic group with known complex Atiyah integrality by the [retained Linnell theorem](../audits/literature/Lin93/Yin_U001.md#group-class-and-exact-theorems).
Thus this verifies the mechanism on an actual group without claiming new coverage.
The earlier [Ore/kernel-generation comparison](../claims/Yin_C_A0161_v1.md#statement) likewise separates classical fractions from the broader rational-closure problem.

The first genuine extension question is the multiplication comparison (20) for the actual finite-coset modules when the vertex division closure is a division ring but scalar Ore denominators are unavailable.
The free-ideal calculation shows why the generic flat-module argument cannot supply it.
The centralizer calculation gives a possible independent input on a single cyclic leg, and identifies precisely what it proves.
A further investigation would have to retain the actual conjugated cyclic subgroups and show that the finite relations among their legs descend over the original vertex ring, or exhibit a concrete failure of that descent for the special modules \(X,Y\).
It must not substitute a generic flat ideal for those modules.

Even a successful vertex comparison on all elements of \(\mathcal E\) leaves operators with no finite-coset-leg presentation outside (4).
The unrestricted finite-rank vertex intersection, its transfer to the amalgam of regular closures, and arbitrary torsion-free matrix ranks remain separate obligations.

## Assessment history

### Decision candidate

| Field | Value |
| --- | --- |
| date | 2026-12-01T20:52 |
| status | open |
| reason | The Ore vertex comparison, exact generic-flat-module obstruction and single-leg centralizer condition await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both vertex tensor injections under Ore and regular injectivity, the operator intersection with unrestricted vertex primitives, and the precise additional comparison controls. |
| argument | [Argument](#argument) | Whole actual localization, module-side and operator-quotient proof, free-ideal counterexample and single-leg minimal-dependence argument. |

### Decision reviewed-ore-comparison

| Field | Value |
| --- | --- |
| date | 2026-12-01T21:00 |
| status | proved |
| reason | Independent whole-proof review verifies the Ore tensor comparison and operator pullback, both precise non-Ore controls and the single-leg centralizer assertion. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Entire vertex comparison with unrestricted primitives and a finite-coset target, plus the generic flat-module and single-leg controls. |
| argument | [Argument](#argument) | Whole actual localization and tensor proof, operator quotient, free ideal, centralizer condition and exact calibration limits. |
| review | [Independent whole finding](../audits/reviews/Yin_R_A0272_v1.md#ore-comparison-with-unrestricted-vertex-primitives-and-a-restricted-target) | Complete statement, argument and needed source interfaces, with the original analytic and Ore hypotheses retained. |

## Current assessment

[Selected decision](#decision-reviewed-ore-comparison)
