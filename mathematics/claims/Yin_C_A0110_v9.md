---
author: Yin
---

# Three-term scalar annihilators and two regular rank bounds in Gardam's group

## Statement

Let \(\Gamma\) be the group in [C108](Yin_C_A0108_v1.md#statement) with presentation
\[
  \Gamma=\langle a,b,c,d,e,f,g\mid acb,add,afg,bbf,cef,cdg,eeg\rangle .
\]
Use the additive characters \(d:\Gamma\to C_3\) and \(\psi:\Gamma\to C_7\) of C108.
Each positive generator has type \(d=1\), and their \(\psi\)-values in the displayed order are \(6,1,0,4,2,5,3\).
For a complex scalar \(\alpha\) let \(\operatorname{rk}_\Gamma(\alpha)\) be the von Neumann dimension of the closure of the image of left convolution on \(\ell^2(\Gamma)\), with the canonical trace normalized by \(\operatorname{rk}_\Gamma(1)=1\).

1. Over every field \(k\) of characteristic zero or two, every nonzero \(\alpha\in k[\Gamma]\) with \(|\operatorname{supp}\alpha|\le3\) satisfies
   \[
     \alpha\beta=0\ \text{or}\ \beta\alpha=0
           \quad\Longrightarrow\quad \beta=0
           \qquad(\beta\in k[\Gamma]).
   \]
   There is no bound on the opposite support or on word lengths.

2. For arbitrary \(0\ne\alpha=\sum_g a_g g\in\mathbb C[\Gamma]\), embed the field generated over \(\mathbb Q\) by the coefficients and the twenty-first roots of unity into \(\overline{\mathbb Q}_2\).
   Divide by any coefficient of minimum valuation and reduce the resulting coefficients to \(c_g\in\overline{\mathbb F}_2\), allowing zeros.
   In this residue field put \(\mu_j=\{z:z^j=1\}\) and
   \[
    P_c(\tau,\eta)=\sum_g c_g\,\tau^{d(g)}\eta^{\psi(g)},\qquad
                   (\tau,\eta)\in\mu_3\times\mu_7 .
   \]
   Then
   \[
     \operatorname{rk}_\Gamma(\alpha)\ \ge\ R(c):=
     \max\left\{
       \max_{\eta\in\mu_7}
          \frac{\#\{\tau\in\mu_3:P_c(\tau,\eta)\ne0\}}{3},
       \ \max_{\tau\in\mu_3}
          \frac{\#\{\eta\in\mu_7:P_c(\tau,\eta)\ne0\}}{7}
     \right\}.
     \tag{1}
   \]
   In particular the two lower bounds \(R(c)\) for any two nonzero complex factors with zero product must sum to at most one.
   Over a field of characteristic two define \(R(c)\) with the actual coefficients and roots of unity in an algebraic closure.
   In that case \(R(c)=1\) excludes a nonzero finitely supported annihilator on either side for any support size.

3. Every nonzero complex scalar supported on at most three labels with \((d,\psi)\) nonconstant on its support has regular rank one.
   Its convolution is injective with dense range and has an affiliated inverse.
   More generally, for constant \(\psi\) on an arbitrary finite support, a nonzero sum of the reduced coefficients in at least one type suffices for regular rank one.

The first assertion includes triples on which both characters are constant.
After translation these lie in \(\ker(d,\psi)\).
For these triples the first assertion concerns only finitely supported annihilators.
It does not establish full regular rank for all their complex coefficients.
The arbitrary-support domain question of [A0002](../tasks/Yin_T_A0002_v1.md#contract) and the matrix integrality question of [A0001](../tasks/Yin_T_A0001_v1.md#contract) remain outside these conclusions.

## Argument

### Two families of finite quotients

Use the [faithful projective model of C108](Yin_C_A0108_v1.md#decision-skew-triangle-model),
\[
 E=\mathbb F_2[\theta]/(\theta^3+\theta+1),\qquad
 \sigma(c)=c^2\ (c\in E),\qquad Xc=\sigma(c)X,\qquad
 s=X^3,\quad K=\mathbb F_2(s),\quad
 \mathcal D=\operatorname{Frac}(E[X;\sigma]).
\]
The center of \(\mathcal D\) is \(K\), and the class of \(X+c_p\) with \(c_p=\theta^{3\psi(p)}\) represents each positive generator \(p\) in \(\mathcal D^\times/K^\times\).
The \(c_p\) run through \(E^\times\).
Write \(H=\ker d\).
By [C108's construction at infinity](Yin_C_A0108_v1.md#explicit-separating-quotients), \(\Gamma\) has a separating descending family of finite quotients over \(C_3\) with 2-group kernels, using \(d\) as projection.

For the other family, work in the [skew series model at zero](Yin_C_A0383_v1.md#the-actual-faithful-model-and-torsion-freeness).
There is a central \(b_0\in1+X^3\mathbb F_2[[X^3]]\) with \(b_0^3=1+X^3\).
At each positive degree in \(X^3\) the new coefficient occurs in the cube with multiplier \(3=1\) in characteristic two, giving the recursion.
For every positive generator set
\[
                       p\longmapsto (X+c_p)b_0^{-1}
                  \in E[[X;\sigma]]^\times .
\]
The three factors in every defining relation multiply to 1 by the [exact triangle identity](Yin_C_A0108_v1.md#the-skew-division-ring-and-the-triangular-products).
If a word maps to 1, its unnormalized product is a central series, hence commutes with the original division ring and belongs to \(K\).
Projective faithfulness proves faithfulness of this ordinary representation of the whole group.
No embedding of a group algebra is asserted.

The constant term at \(g\) is \(\theta^{3\psi(g)}\).
For \(m\ge1\) reducing modulo \(X^m\) gives a finite quotient over \(C_7\) with projection \(\psi\), identifying 1 in \(C_7\) with \(\theta^3\).
The kernel in that finite quotient is a 2-group, since the successive positive-degree layers of units with constant term 1 are additive copies of \(E\).
The kernels of the reductions from \(\Gamma\) descend to the identity.
In particular \(\ker\psi\) is residually 2.

### Regular rank from the two cyclic quotients

Apply [C109's finite quotient comparison](Yin_C_A0109_v1.md#argument) first with \(D=C_3\) and coefficient twist \(\eta^\psi\), then with \(D=C_7\) and twist \(\tau^d\).
In each case \(\Gamma\) is finitely generated and the preceding quotients \(Q_m\) have normal 2-group kernels \(N_m\) over \(D\).
Twist before passing to the quotient.
Over the algebraically closed characteristic-two coefficient field the rank of the twisted image on \(D\) is respectively the number of nonzero evaluations over \(\mu_3\) or \(\mu_7\), because the cyclic orders are odd and all roots simple.

If this rank is \(j>0\), choose a nonsingular \(j\)-by-\(j\) submatrix.
Use coset representatives as a right module basis over the group algebra of \(N_m\).
The corresponding block of the twisted left multiplication on \(Q_m\) augments to that submatrix by normality of \(N_m\).
The augmentation ideal of the finite 2-group algebra is nilpotent, by the central-involution induction in C109.
After multiplication by the inverse of the augmented submatrix the block differs from the identity by a matrix over this nilpotent ideal.
A finite geometric series therefore inverts it and the ordinary rank on \(Q_m\) is at least \(j|N_m|\), a bound also valid for \(j=0\).
In particular \(j=|D|\) gives an invertible image at every level.
A nonzero left or right annihilator would survive the same character twist and projection at a level separating its support, proving the characteristic-two assertion.

For the complex rank use the [coefficient embedding and character lifts of C109](Yin_C_A0109_v1.md#complex-rank-and-the-lift-of-a-character) with \(p=2\), \(e=21\).
A finite transcendence basis can be embedded in \(\mathbb Q_2\) by uncountability and the remaining finite algebraic extension embeds in \(\overline{\mathbb Q}_2\).
Reduction bijects the twenty-first roots of unity because their reductions give a splitting of a polynomial with simple roots.
Thus each twist used above lifts to a unitary complex character \(\chi\).
The finite quotient complex ranks after twisting dominate the residue ranks, by reduction of minors for the scaled coefficients.
The unitary \(\delta_h\mapsto\chi(h)\delta_h\) preserves the identity-vector trace and intertwines the original and twisted regular operators.
The regular actions on either family of quotients form a sofic approximation since every fixed word ball eventually separates.
Apply [Jaikin-Zapirain's Theorem 1.3, journal p. 470](../audits/literature/JZ19/Yin_U001.md#rank-and-approximation-definitions) at the same scope as C109 to obtain convergence of normalized complex ranks.
The source's right multiplication convention is converted to left convolution by inversion on the group basis and inversion of the labels in the scalar.
Each character therefore gives the lower bound \(j/|D|\).
Taking the two maxima proves (1).
For a complex zero product the image closure of the right factor lies in the kernel of the left factor, proving the sum bound.

### Supports distinguished by the two characters

For constant \(\psi\), after removing the common seventh-root factor, \(P_c(\tau,\eta)\) is a polynomial in \(\tau\) of degree at most two.
If the sum of the reduced coefficients in at least one type is nonzero, this polynomial is nonzero at some cube root, simultaneously for all seven choices of \(\eta\).
The second half of (1) gives one.

For three labels with constant \(\psi\) and nonconstant \(d\) at least one type occurs exactly once.
The preceding argument applies when all three coefficients survive and also works directly for original characteristic-two coefficients.
For one or two surviving coefficients after reduction of a complex scalar, use the [single term or long-cycle estimate](Yin_C_A0109_v1.md#when-reduction-removes-a-label).
A single term has full rank on every quotient.
Two surviving terms reduce up to units to \(1+c w\) with \(c\ne0\), \(w\ne1\).
By [C383](Yin_C_A0383_v1.md#decision-reviewed-class-trace-matching), \(w\) has infinite order, so its orders in the separating quotients tend to infinity.
Each cycle of translation by \(w\) contributes at most one kernel dimension in the residue field.
The normalized finite ranks tend to one, and comparison with the complex ranks and the same approximation theorem give regular rank one.
This also covers all original supports of size at most two.
For three labels with nonconstant \(\psi\) in the original support, use the [full-rank and finite-annihilator conclusion of C109](Yin_C_A0109_v1.md#decision-modular-twist-rank).
For a scalar, regular rank one gives zero kernel and dense range by the canonical trace dimension formula.
The inverse on this range is closed because the convolution operator is bounded and its graph is closed.
Each commutant unitary preserves that range and commutes with the inverse there, proving affiliation.

### Reduction and the necessary natural and dual tests

A single nonzero group term is a unit.
Two distinct terms cannot have a finite annihilator on either side, since after translation a nonzero coefficient at one label of an annihilator would propagate along an infinite orbit of a nonidentity group element.
For a characteristic-zero finite zero product, embed the finitely generated coefficient field into \(\overline{\mathbb Q}_2\) by [C109's embedding argument](Yin_C_A0109_v1.md#complex-rank-and-the-lift-of-a-character).
Scale each factor separately by a coefficient of minimum valuation and reduce both.
The reduced factors are both nonzero, and the factor on at most three labels must retain all three by the preceding observation.
It suffices to exclude a characteristic-two finite zero product.

By the preceding characteristic-two exclusion for triples distinguished by the characters, we need only consider a support of constant \(d,\psi\).
Translate it to \(\{1,u,v\}\), where \(u,v\in H=\ker d\) and \(1,u,v\) are distinct.
Translation by a group unit preserves the existence of a nonzero annihilator on the given side, changing that annihilator by the inverse unit when necessary.
One can also pass to \(H\), since a nonzero component of a right annihilator on a coset \(Ht\) can be multiplied on the right by \(t^{-1}\), and a left annihilator uses \(tH\) and multiplication on the left.
Write \(k\) for the characteristic-two coefficient field.

By [C110 v1's twisting argument](Yin_C_A0110_v1.md#finite-annihilators-and-reduction-of-coefficients), every finite-dimensional representation of \(H\) over any extension of \(k\) makes the row singular.
Indeed for a representation \(\pi:H\to GL_n(L)\), \(L/k\) a field extension, the twist \(h\mapsto\pi(h)h\) gives an algebra homomorphism into \(M_n(L[H])\).
Choose a finite 2-group quotient of \(H\) separating the support of the annihilator, possible by C108.
The twisted annihilator remains nonzero after projection since each coefficient matrix at its distinct labels is nonzero.
An invertible evaluation under \(\pi\) would lift to an invertible twisted matrix over that quotient by nilpotence of its augmentation ideal, a contradiction.
The trivial representation gives zero augmentation.
Scaling by the coefficient at \(v\), write the row as
\[
                        r(u-1)+(v-1),\qquad r\ne0,1.
\]
Use the faithful lift \(U=\rho(u)\), \(V=\rho(v)\) in \(\mathcal D\) from [C108](Yin_C_A0108_v1.md#statement), and let
\[
        Z=(U-1)^{-1}(V-1),\qquad W=(U-1)^{-1}.
\]
This lift divides the ordered product of the signed factors \(X+c_p\) and their inverses by \((1+s)^{e/3}\), where \(e\) is the total signed exponent of the word.
It has reduced norm one since each \(X+c_p\) has reduced norm \(1+s\).
Write \(M\) for the splitting of \(\mathcal D\) over \(E(s)\) given in [C110 v1](Yin_C_A0110_v1.md#the-splitting-matrices-and-the-norm-at-infinity),
\[
 M(c)=\operatorname{diag}(c,c^4,c^2)\quad(c\in E),\qquad
 M(X)=\begin{pmatrix}0&0&s\\1&0&0\\0&1&0\end{pmatrix}.
\]
It realizes the reduced norm by the determinant.
The indeterminate \(s\) is taken transcendental over an algebraic closure \(\bar k\) containing \(E\).
By [C110 v1](Yin_C_A0110_v1.md#the-constant-eigenvalue), \(r\in E=\mathbb F_8\) in a chosen algebraic closure of \(k\) and the reduced characteristic polynomial of \(Z\) has distinct roots \(r,r^2,r^4\).
Indeed the singular natural evaluation has matrix \(M(U-1)(rI+M(Z))\).
Its first factor is invertible, so \(r\) is a constant root of the reduced characteristic polynomial.
Clearing denominators in \(s\) shows that \(r\) is algebraic over \(\mathbb F_2\).
The minimal polynomial of \(Z\) over \(K\) is irreducible since \(K[Z]\) is a field.
Each eigenvalue is a root of that minimal polynomial, so the reduced characteristic polynomial over \(K\) is a power of it.
The constant \(r\notin\mathbb F_2\) cannot be in \(K=\mathbb F_2(s)\), so this cubic is irreducible.
The minimal polynomial of \(r\) over \(\mathbb F_2\) remains irreducible over \(K\), giving the asserted roots.

By [C110 v2](Yin_C_A0110_v2.md#a-common-cubic-for-the-natural-and-dual-representations) the two homogeneous cubics agree identically,
\[
 \operatorname{Nrd}\big(x(U^{-1}-1)+y(V^{-1}-1)\big)
      =\operatorname{Nrd}\big(x(U-1)+y(V-1)\big).
 \tag{2}
\]
Here the contragredient representation uses inverse transposes, so transposing its evaluated row gives the left pencil at \((r,1)\).
The reduced characteristic polynomial of \((U^{-1}-1)^{-1}(V^{-1}-1)\) must be the same irreducible cubic by the same root argument.
The coefficients of \(x^3\) in (2) coincide because \(N(U)=1\) and the characteristic is two, where \(N=\operatorname{Nrd}\).
This gives equality without any remaining scalar factor.

Conjugate the representation in \(\mathcal D^\times\) so that \(Z=r\) as an element of the constant subfield \(E\).
Indeed the \(K\)-linear map \(B\mapsto ZB-Br\) has a nonzero kernel after extension to \(E(s)\) because the two splitting matrices are similar there.
Its rank is unchanged by extension, and any nonzero element \(B_0\) of its original kernel is invertible in \(\mathcal D\).
Conjugating by \(B_0^{-1}\) gives \(B_0^{-1}ZB_0=r\).
We keep the same notation for the conjugated lift.
No preservation of an integral matrix order under this conjugation is needed.
In the [fixed splitting basis](Yin_C_A0110_v1.md#the-splitting-matrices-and-the-norm-at-infinity), \(Z\) now has matrix \(\Lambda=\operatorname{diag}(r,r^4,r^2)\).
The coefficient \(r\) of the row acts as the scalar \(rI\), distinct from \(\Lambda\).

### The first nonzero coefficient at a second independent parameter

Write
\[
                 W=P+hX+gX^2,\qquad P,h,g\in E(s).
\]
Its first diagonal splitting entry is \(P\).
For a second evaluation take an independent formal parameter \(z\) and use
\[
  C=\begin{pmatrix}0&0&1\\1&0&0\\0&1&0\end{pmatrix},
  \qquad X\longmapsto z^{-1}C,\qquad
  c\longmapsto\operatorname{diag}(c,c^4,c^2)\quad(c\in E).
\]
Conjugation by \(C\) implements \(\sigma\) on these diagonal matrices and \(X^3\) maps to \(z^{-3}I\), so this gives a second representation over \(\bar k(s)((z))\), evaluating the center of the second copy independently of \(s\).

Before conjugation \(U-1\) has positive order at \(X^{-1}=0\) by the [principal-unit calculation](Yin_C_A0110_v1.md#the-splitting-matrices-and-the-norm-at-infinity).
The order of a product of nonzero skew Laurent series is the sum of their orders, since its leading coefficient is a product of nonzero coefficients with one twisted by a field automorphism.
Thus conjugation preserves this order \(m>0\).
The second splitting matrices have expansions
\[
 U'=I+z^m B+O(z^{m+1}),\qquad
 V'=I+z^m B\Lambda+O(z^{m+1})
\]
with \(B\) invertible.
Indeed the leading term of \(U-1\) is \(cX^{-m}\) with \(c\in E^\times\), so \(B=\operatorname{diag}(c,c^4,c^2)C^{-m}\), and \(V-1=(U-1)Z\).
These series expansions agree with the displayed second evaluation by substitution of \(X^{-1}=zC^{-1}\) and inversion of the nonzero central denominators.

Take the tensor product of the two representations of \(H\).
In the next calculation \(U,V,W\) also denote the matrices of the first evaluation.
The nine-dimensional evaluation
\[
             r(U\otimes U'-I)+(V\otimes V'-I)
\]
must be singular.
Multiply it on the left by \(W\otimes I\).
Since \(W(U-I)=I,\ W(V-I)=\Lambda\), the resulting matrix is
\[
 (rI+\Lambda)\otimes I
   +z^m\big(r(W+I)\otimes B+(W+\Lambda)\otimes B\Lambda\big)
   +O(z^{m+1}).
 \tag{3}
\]
The bottom six-by-six diagonal block is invertible at \(z=0\).
The two rectangular off-diagonal blocks have order at least \(m\), so their contribution to the Schur complement has order at least \(2m>m\).
The constant term of the upper left block vanishes because the characteristic is two.
The degree-\(m\) coefficient of this three-by-three Schur complement must be singular, since otherwise the whole matrix would be invertible over the Laurent series field.
That coefficient is
\[
                     B\big(r(P+1)I+(P+r)\Lambda\big).
\]
Thus \(P\ne r,1\) and
\[
                     r'=\frac{r(P+1)}{P+r}\in\{r^2,r^4\}.
 \tag{4}
\]
If \(P=r\) or \(P=1\), exactly one of the two terms in the parentheses is nonzero and invertible.
For the remaining values, singularity requires \(r'\) to be an eigenvalue of \(\Lambda\).
The eigenvalue \(r\) would give \(r=1\).
Solving for \(P\) gives \(P=r(1+r')/(r+r')\in E^\times\).
In particular \(P,P+1,P+r\) are distinct nonzero constants.

### The dual identity determines the form of the inverse difference

On \(E(s)\) the reduced norm \(N\) restricts to the field norm.
Write \(\operatorname{Tr}\) for the field trace of \(E(s)/K\), extending these operations over a further central indeterminate \(t\).
We have
\[
 U=W^{-1}(W+1),\quad V=W^{-1}(W+Z),\quad
 N(W+1)=N(W+Z)=N(W).
\]
Consequently \(U^{-1}-1=(W+1)^{-1}\) and \(V^{-1}-1=(W+Z)^{-1}Z\) in characteristic two.
The left side of (2) at \((x,y)=(t,1)\) becomes
\[
\begin{aligned}
 &N(W)^{-1}N\big(t+(W+1)(W+Z)^{-1}Z\big)\\
 &\qquad=N(W)^{-1}N\big(t+Z(W+1)(W+Z)^{-1}\big)\\
 &\qquad=N(W)^{-2}N\big((t+Z)W+(t+1)Z\big).
\end{aligned}
\]
Factoring \((W+1)^{-1}\) on the left gives the first line.
Conjugating by \(Z\) inside the norm gives the second line, and clearing the right denominator gives the third.
The right side of (2) is \(N(W)^{-1}N(t+Z)\).
Canceling the nonzero factors over \(K(t)\) gives
\[
            N(W+C_t)=N(W),\qquad
            C_t=\frac{(t+1)r}{t+r}\in E(t).
 \tag{5}
\]
Here \(r\) in \(C_t\) represents the field element \(Z\) after conjugation.

For \(Q\in E(s,t)\), the splitting determinant gives
\[
 N(Q+hX+gX^2)
 = N(Q)+sN(h)+s^2N(g)
       +s\operatorname{Tr}\big(Q\,\sigma(h)\sigma^2(g)\big).
 \tag{6}
\]
Indeed the rows of the splitting matrix are \((Q,sg,sh)\), \((\sigma^2(h),\sigma^2(Q),s\sigma^2(g))\), and \((\sigma(g),\sigma(h),\sigma(Q))\).
Here \(\sigma\) fixes \(s,t\) and squares constants in \(E\).
By (4),
\[
 N(P+C_t)
     =N(P+r)\frac{N(t+r')}{N(t+r)}=1=N(P).
\]
Here \(P+C_t=(P+r)(t+r')/(t+r)\), the numerator and denominator norms agree since \(r'\) is a Frobenius conjugate of \(r\), and every member of \(E^\times\) has norm one.
Subtracting the formulas (6) in (5) now gives
\[
             \operatorname{Tr}\big(C_t\,\sigma(h)\sigma^2(g)\big)=0.
\]
After expanding this field trace in \(E(s,t)\), only the term with \(C_t\) itself can have a pole at \(t=r\), since the other denominators are \(t+r^2,t+r^4\).
Its residue is \(r(r+1)\sigma(h)\sigma^2(g)\), forcing \(hg=0\).
Both cannot vanish because then \(U=W^{-1}(W+1)\) would be a nonidentity element of the finite field \(E^\times\), contrary to faithfulness and torsion-freeness.
Thus \(W=P+Y\) with \(Y=fX^j\), \(f\in E(s)^\times\), and \(j=1\) or \(2\).

### Returning to three positive generators

We obtain exactly
\[
 U=(Y+P)^{-1}(Y+P+1),\qquad
 V=(Y+P)^{-1}(Y+P+r).
 \tag{7}
\]
The substitution of \(Y\) for \(X\) fixing \(E\) defines an injective homomorphism of \(\mathcal D\) when \(j=1\), and an injective antihomomorphism when \(j=2\).
Indeed \(Ya=\sigma^j(a)Y\) for \(a\in E\).
For \(j=1\) this preserves the defining skew relation, and for \(j=2\) it gives \(aY=Y\sigma(a)\), preserving the relation with multiplication reversed.
Also \(Y^3=s^j N(f)\) is a nonconstant rational function.
Its valuation at \(s=0\) is congruent to \(j\) modulo three because the conjugates of \(f\) have the same order there.
It is transcendental over \(\mathbb F_2\), so every nonzero central polynomial denominator remains invertible.
The [central localization of C108](Yin_C_A0108_v1.md#the-skew-division-ring-and-the-triangular-products) therefore gives the stated maps.
They are injective because the domain is a division ring and the maps preserve the unit.

Choose distinct positive letters \(p_0,p_1,p_2\) with \(c_{p_0}=P,\ c_{p_1}=P+1,\ c_{p_2}=P+r\), possible by [C108](Yin_C_A0108_v1.md#statement).
For \(j=1\) the preimages in (7) are exactly the original type-kernel lifts of \(p_0^{-1}p_1,p_0^{-1}p_2\).
For \(j=2\) they are the lifts of \(p_1p_0^{-1},p_2p_0^{-1}\), since the substitution reverses multiplication.
All these words have total signed exponent zero, so their lifts require no central normalization.
By faithfulness on the source and on the target, (7) identifies the subgroup generated by the indicated two words with \(\langle u,v\rangle\), by an isomorphism or an anti-isomorphism carrying the ordered generators to \(u,v\).
The map on these subgroups is the original lift followed by the substitution and the inverse of the conjugated lift on its indicated image.
Thus the conjugating element and the substitution need only identify these generated subgroups.
The [failure of unrestricted preservation of the localized matrix order in C110 v7](Yin_C_A0110_v7.md#statement) has no effect on this subgroup identification.

Pass any finite annihilator to \(\langle u,v\rangle\) by the same coset argument used above.
Transport it by the induced group-algebra isomorphism or anti-isomorphism, exchanging sides in the latter case.
For \(j=1\) multiply the transported row on the left by \(p_0\).
For \(j=2\) multiply it on the right by \(p_0\).
Either gives a nonzero combination of the three distinct positive letters with a finite annihilator on one side.
This contradicts [C109's two-sided finite-annihilator exclusion](Yin_C_A0109_v1.md#decision-modular-twist-rank) in characteristic two.
This completes the proof for all triples.

The two independent parameters in (3) test a necessary condition for a finite annihilator.
The positive-letter comparison applies to the actual subgroup in (7), without any bound on the opposite support or word lengths.
We have not inferred that a characteristic-two matrix twist lifts to a complex representation.
Consequently the finite-annihilator argument alone does not exclude arbitrary square-summable kernel vectors in the common character case, nor does the three-point conclusion settle arbitrary supports.

## Relation to the preceding tests

This version records a project deduction developed for Yin on 12 December 2026 UTC.
The [earlier natural and dual tests](Yin_C_A0110_v2.md#decision-reviewed-coupled-cubics) imposed necessary conditions on three-term scalars in the type kernel with a nonzero finite annihilator.
The [first-residue tests of v8](Yin_C_A0110_v8.md#decision-reviewed-primitive-residues) concerned short chains for the adjoint pencil and did not decide every pair.
The tensor representation in (3) and the use of (2) as an identity in an independent indeterminate bypass the need to classify those chains.
The resulting exclusion does not assert that the adjoint determinant is always nonzero or classify its possible chains.
The version also uses (1) to cover the other character classes and distinguish the regular-rank result from the finite-annihilator conclusion.

The external approximation input is the statement of Jaikin-Zapirain's Theorem 1.3, as adopted in C109, for the two separating families of finite quotients.
The [journal source inspection](../audits/literature/JZ19/Yin_U001.md#jz19-u001) retains its reading depth and qualifications.
No independent re-audit of the external proof or assumption about lifting general modular representations is involved.
The C110 v7 and v8 comparisons are contextual.
The [independent review](../audits/reviews/Yin_R_A0335_v1.md#whole-finding) checks the full proof, including the attribution of the conjugacy argument to the Skolem–Noether theorem.

## Assessment history

### Decision tensor-triples-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-12T18:39 |
| status | open |
| reason | The two regular rank bounds and the proposed exclusion of every finite annihilator for supports of size at most three in the actual group await independent whole-proof review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All three assertions, with the specified group, coefficient fields, regular dimension normalization, arbitrary finite opposite supports and limits on analytic conclusions. |
| argument | [Argument](#argument) | The second separating family, rank comparison, character cases, reduction to characteristic two, independent tensor evaluation, dual norm identity and transport to three positive generators. |
| dependency | [C108](Yin_C_A0108_v1.md#decision-skew-triangle-model) | The two characters and letter constants, faithful projective model, central localization, triangle products, faithful normalized lift on the type kernel and separating 2-group quotients there. |
| dependency | [C383](Yin_C_A0383_v1.md#decision-reviewed-class-trace-matching) | Torsion-freeness of the entire group and the skew expansion with central cube-root recursion at zero. No class-sum theorem is needed. |
| dependency | [C109](Yin_C_A0109_v1.md#decision-modular-twist-rank) | Modular rank comparison, coefficient reduction, unitary character lifting, long-cycle estimate, nonconstant seven-character triples and both finite-annihilator exclusions for positive generators. |
| dependency | [Jaikin-Zapirain, Theorem 1.3](../audits/literature/JZ19/Yin_U001.md#rank-and-approximation-definitions) | Complex normalized rank convergence for sofic approximations, journal page 470, applied to each fixed twisted scalar along the two separating quotient families. |
| dependency | [C110 v1](Yin_C_A0110_v1.md#decision-norm-tests) | The fixed splitting, reduced norms, positive order at infinity, necessary singularity under arbitrary characteristic-two finite-dimensional twists and the irreducible cubic of the normalized ratio. |
| dependency | [C110 v2](Yin_C_A0110_v2.md#decision-reviewed-coupled-cubics) | The same cubic for the natural and contragredient representations of the actual type kernel under a finite annihilator, giving the full homogeneous identity (2). |

### Decision reviewed-tensor-triples

| Field | Value |
| --- | --- |
| date | 2026-12-12T18:48 |
| status | proved |
| reason | Independent whole-proof review verifies the two cyclic rank bounds and the exclusion of finite annihilators in either order for all three-term inputs in characteristic zero or two. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All three assertions, with the specified group, coefficient fields, regular dimension normalization, arbitrary finite opposite supports and limits on analytic conclusions. |
| argument | [Argument](#argument) | The second separating family, rank comparison, character cases, reduction to characteristic two, independent tensor evaluation, dual norm identity and transport to three positive generators. |
| dependency | [C108](Yin_C_A0108_v1.md#decision-skew-triangle-model) | The two characters and letter constants, faithful projective model, central localization, triangle products, faithful normalized lift on the type kernel and separating 2-group quotients there. |
| dependency | [C383](Yin_C_A0383_v1.md#decision-reviewed-class-trace-matching) | Torsion-freeness of the entire group and the skew expansion with central cube-root recursion at zero. No class-sum theorem is needed. |
| dependency | [C109](Yin_C_A0109_v1.md#decision-modular-twist-rank) | Modular rank comparison, coefficient reduction, unitary character lifting, long-cycle estimate, nonconstant seven-character triples and both finite-annihilator exclusions for positive generators. |
| dependency | [Jaikin-Zapirain, Theorem 1.3](../audits/literature/JZ19/Yin_U001.md#rank-and-approximation-definitions) | Complex normalized rank convergence for sofic approximations, journal page 470, applied to each fixed twisted scalar along the two separating quotient families. |
| dependency | [C110 v1](Yin_C_A0110_v1.md#decision-norm-tests) | The fixed splitting, reduced norms, positive order at infinity, necessary singularity under arbitrary characteristic-two finite-dimensional twists and the irreducible cubic of the normalized ratio. |
| dependency | [C110 v2](Yin_C_A0110_v2.md#decision-reviewed-coupled-cubics) | The same cubic for the natural and contragredient representations of the actual type kernel under a finite annihilator, giving the full homogeneous identity (2). |
| review | [Whole independent finding](../audits/reviews/Yin_R_A0335_v1.md#whole-finding) | All three assertions, direct inputs, the tensor and dual norm equations, transport on both sides and limitations of the regular rank conclusions. |

## Current assessment

[Selected decision](#decision-reviewed-tensor-triples)
