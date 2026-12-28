---
author: Yin
---

# The trace modulo commutators after inverting central elements of a torsion-free group algebra

On 28 December 2026 UTC I developed this project deduction for Yin on [S13](../strategies/Yin_S_A0013.md#next-discriminating-step-and-decision-conditions), [S3](../strategies/Yin_S_A0003.md#next-discriminating-step-and-decision-conditions) and [S10](../strategies/Yin_S_A0010.md#next-discriminating-step-and-decision-conditions).
It concerns the ranks in [A0001](../tasks/Yin_T_A0001_v1.md#contract) and [A0004](../tasks/Yin_T_A0004_v2.md#contract) and the two-kernel test for [A0002](../tasks/Yin_T_A0002_v2.md#contract).

[C2047 (6)](Yin_C_A2047_v1.md#the-central-trace-for-unbounded-idempotents) already gives a rational regular dimension and [finite-dimensional tests](Yin_C_A2047_v1.md#two-specializations) when the denominator is supported in a central subgroup.
Here a central denominator can also involve noncentral labels.
We give an identity in the ordinary group ring which compares all finite tracial representations.
We use the finite-order argument of [C457](Yin_C_A0457_v1.md#the-finite-order-classes) on a quotient lattice **with** its finite torsion part and apply the ordinary Bass support theorem on groups retaining a finite image of the lattice.

## Statement

### One commutator identity

Let \(G\) be torsion-free, \(R=\mathbb CG\), \(D\) a nonzero central element of \(R\), and
\[
           Y\in M_k(R),\qquad Y^2=D Y .
\]
Write \([R,R]\) for the complex linear span of additive commutators and \(\operatorname{Tr}\) for the sum on a matrix diagonal.
Then \(D\) is invertible in the regular affiliated algebra, and for
\(r=\operatorname{rk}_G Y\) with unnormalized matrix trace we have
\[
          \boxed{\quad r\in\mathbb Q,\qquad
             D\big(\operatorname{Tr}Y-rD\big)\in [R,R].\quad}        \tag{1}
\]
In particular every matrix idempotent \(P\) over the localization at the nonzero elements of the center has trace modulo commutators equal to its regular dimension times the identity in that localization.
Indeed \(P=D^{-1}Y\) after taking a common denominator.
No selfadjointness or boundedness of \(P\) is required.

Let \(\pi\) be **any** unitary representation of \(G\) in a finite von Neumann algebra with a tracial state \(\tau\), taken faithful and normal, and put \(e=\mathbf1_{(0,\infty)}(|\pi(D)|)\).
Take ranks using \(\tau\) summed on matrix diagonals.
Then
\[
            \operatorname{rk}_\tau(e\,\pi(Y))=r\,\tau(e).            \tag{2}
\]
On \(1-e\) the matrix is square-zero, with rank at most \(k\tau(1-e)/2\).
Also for every linear representation \(G\to GL_s(\mathbb C)\) in which \(D\) acts invertibly, the numerical rank of \(Y\) is \(sr\).
This assertion requires no unitarity.

### Rank transfer and two kernels

Suppose \(A,B\) are rectangular over \(R\) with \(A B A=D A\).
With \(Y=A B\), equation (2) holds for \(A\) in place of \(Y\), as does the numerical rank formula when the denominator acts invertibly.
In particular
\[
        \operatorname{rk}_{J}\phi(A)=\operatorname{rk}_G A
        \quad\text{for every homomorphism }\phi:G\longrightarrow J
        \text{ into a torsion-free group with }\phi(D)\ne0.           \tag{3}
\]
No approximation of \(G\) by the target groups is assumed.
The conclusion includes relative inverses with entries over the central localization after clearing denominators.
It also allows fractions on any finitely generated abelian normal subgroup with finite conjugation action, by multiplying a denominator by its other conjugates.
Such an \(A\) has integer rank if its denominator survives under a one-dimensional character, or more generally if the dimensions of linear representations inverting that denominator have greatest common divisor one.

For the scalar plane of [C2177](Yin_C_A2177_v1.md#the-four-point-bound), take \(g\ne1\) having finite conjugacy class, \(X\in R,\ m=2+|\operatorname{supp}X|\).
Then all pairs
\[
             \nu_G(X+z+w g)>\tfrac12-2^{-m^2}                       \tag{4}
\]
have the same \(z+w\), and there are at most two.
If \(g\) has nontrivial image in the abelianization there is at most one.
Here \(\nu_G\) is the regular nullity.
There is no hypothesis on resolutions over the commensurator in [C2178](Yin_C_A2178_v1.md#two-kernels-and-a-rank-gap).
These statements require no amenability and in particular apply in the amenable case.
They do not exclude an isolated scalar zero divisor.

## Argument

### The lattice and the identity coset

The support of \(D\) is a finite union of finite conjugacy classes.
It generates a normal finitely generated free abelian subgroup \(A_0\) on which conjugation has finite image.
Indeed the action on the generating set has finite image, so \(A_0\) has center of finite index and is abelian by torsion-freeness and the [transfer calculation of C2172 v2](Yin_C_A2172_v2.md#hopf-defect-commutators-torsion-vs-klein-bottle-examples-and-trace-slicing).
Torus Fourier transformation over \(A_0\) gives the affiliated inverse of \(D\), by restriction to right cosets.
In particular central localization embeds in the affiliated algebra.

Put \(Q=G/A_0\), \(K=C_G(A_0)\), and let \(s_0=[G:K]\).
For a finite sum \(W\in R\) write \(W|_{A_0}\) for its part on the lattice.
We claim
\[
         s_0^{-1}\sum_{xK\in G/K}
          x^{-1}\big((\operatorname{Tr}Y)|_{A_0}\big)x=rD,
                    \qquad r\in\mathbb Q .                           \tag{5}
\]
Use the \(s_0\)-by-\(s_0\) block representation over \(\mathbb CK\) of left multiplication in the basis \(x\) of the free right \(\mathbb CK\)-module \(\mathbb CG\).
It sends \(D\) to \(D I\).
The trace of the part of the block matrix on \(A_0\) is the sum in (5), since \(A_0\) is normal.
Regular rank over \(K\) of the resulting matrix for \(Y\) is \(s_0 r\).
Indeed the kernel projection in the coset coordinates has diagonal trace obtained by summing the original diagonal coefficients at the \(s_0\) representatives, which are equal by right invariance.
Localizing at the central subgroup \(A_0\) in \(K\) now gives an idempotent for \(D^{-1}Y\).
Its identity-coset trace is its rational regular dimension by [C2047 (6) and the first specialization](Yin_C_A2047_v1.md#the-central-trace-for-unbounded-idempotents).
This proves (5), including when the lattice is trivial.

Modulo \([R,R]\), finite sums are determined by their coefficient sums on conjugacy classes.
Indeed cyclically interchanging two group factors preserves their product up to conjugacy, and each difference of conjugate elements is a commutator.
Thus (5) proves (1) on the classes projecting to the identity in \(Q\), since conjugating the lattice part and averaging preserves each class sum and \(D\) is invariant.

### Keeping the conjugacy classes apart

Use additive notation on \(A_0\) and denote its group elements by \(z^v\).
Fix a conjugacy class in \(Q\), with representative \(q\) and lift \(x\).
Write \(\theta\) for conjugation by \(x\) on the lattice and put
\[
                        L=A_0/(1-\theta)A_0 .
\]
Transport any label above the class by conjugation so that it becomes \(z^v x\).
Conjugation by \(A_0\) changes \(v\) by \((1-\theta)A_0\).
The remaining choices are exactly the action on \(L\) of the preimage of \(C_Q(q)\).
Each such conjugator \(b\), with action \(\beta\) on \(A_0\) and \(bxb^{-1}=z^c x\), acts by
\[
                              v\longmapsto\beta v+c
\]
on \(L\), since \(\beta\) commutes with \(\theta\).
The linear parts form a finite group.
The translations with trivial linear part form a subgroup of \(L\), so each orbit is a finite union of cosets of that subgroup.

In particular any finite list of distinct conjugacy classes in \(G\) stays distinct in some quotient \(G/nA_0\).
For labels over distinct classes in \(Q\) this is automatic.
For labels over the class of \(q\), passing to the quotient just permits the addition of \(nL\) to the orbit, since the transporters in \(Q\) are the same and all lift.
Outside each orbit the required separations follow by taking \(n\) sufficiently divisible, using that in a finitely generated abelian group every nonzero element survives modulo some positive integer multiple of the group.
Apply this to \(L\) modulo the subgroup of translations.

### Infinite order in the quotient

Put bars for the images in \(\mathbb C[G/nA_0]\).
In the algebra of the finite normal abelian subgroup \(A_0/nA_0\), invert \(\bar D\) on its nonzero character values and set the result to zero at the other characters.
The resulting element \(W\) is invariant under conjugation, and
\[
               P_n=W\bar Y,\qquad P_n^2=P_n,\qquad
                  \bar D^{\,2}P_n=\bar D\,\bar Y .
\]
By [Ope26g, Theorem 1.1](../audits/literature/Ope26g/Yin_U001.md#ope26g-u001) at the [adopted scope in C378 v2](Yin_C_A0378_v2.md#accepted-external-support-theorem), the trace of \(P_n\) is supported modulo commutators on finite-order classes.
This uses the theorem on the actual quotient group, which may have torsion.
Multiplication by the central \(\bar D^{\,2}\) respects commutators and preserves the part above each class in \(Q\).
Thus the class sums of \(\operatorname{Tr}(\bar D\,\bar Y)\) vanish above all infinite-order classes of \(Q\).
Apply the separation just proved to the finite support of \(D\operatorname{Tr}Y\).
It follows that the same vanishings hold in \(G\).

### Nonidentity finite order in the quotient

Now let \(q\) have order \(d>1\), and write \(x^d=z^a\).
Let \(N_\theta=1+\theta+\cdots+\theta^{d-1}\).
We need both the lattice obstruction of [C457](Yin_C_A0457_v1.md#the-quotient-relevant-to-the-class) and control of the finite part of \(L\).
The image of \(a\) in \(L_{\rm free}=L/L_{\rm tors}\) does **not** belong to \(d L_{\rm free}\).
Indeed if it were \(d\) times the image of \(v\), then applying \(N_\theta\), which kills \((1-\theta)A_0\) and descends through torsion, would give \(da=d N_\theta v\).
Thus \((z^{-v}x)^d=1\), contradicting torsion-freeness.

In this case the affine transformation group \(\Omega\) on \(L\) above is finite.
For each conjugator \(b\), taking \(d\)-th powers gives \(N_\theta c=\beta a-a\).
Thus the image of \(dc\) in \(L\) is determined by the finite choice of \(\beta\), and multiplication by \(d\) has finite kernel on \(L\).

Define \(\mathcal F:R\to\mathbb C L\) on labels above the class of \(q\) by transporting to \(z^v x\) and averaging the basis element with exponent \(v\) in \(L\) over \(\Omega\).
Use zero on all other labels.
This is well defined and constant on conjugacy classes.
Its value on a sum records all the class sums above the chosen class, since distinct orbits are disjoint.
Put
\[
          f=\mathcal F(\operatorname{Tr}Y),\qquad
          \Delta=\text{image of }D\text{ in }\mathbb C L .
\]
We have \(\mathcal F(DW)=\Delta\mathcal F(W)\) for every \(W\in R\).
Indeed transport leaves \(D\) invariant, and each affine map sends a shifted exponent to the transformed exponent shifted by the linear action alone, which also leaves \(\Delta\) invariant.

We show \(\Delta f=0\).
Split \(L\) as a free abelian group of finite rank and its finite torsion subgroup, and take character components on the latter.
If \(\Delta f\ne0\), some component has both \(\Delta\) and \(f\) nonzero as Laurent polynomials.
As in [the reduction for C457 (4)](Yin_C_A0457_v1.md#the-finite-order-classes), reduce the finite scalar data, including the character values, to characteristic \(p\) keeping both of these polynomials nonzero.
Exclude primes dividing \(|\Omega|,d\) or any order of a finite-order label in the image in \(Q\) of the support of \(Y\).
The reduction is possible by including inverses of the required nonzero coefficients before number field specialization and then avoiding the finitely many bad primes.

Choose \(N=p^l>1\) congruent to one modulo \(d\) and all those finite orders.
Write \(Z^v\) for the element of \(\mathbb C L\) with exponent the image of \(v\).
Over the reduced coefficient ring we obtain
\[
                       \Delta^{N-1}f=Z^{(N-1)a/d}\, f^N .           \tag{6}
\]
To see this apply \(\mathcal F\operatorname{Tr}\) to \(D^{N-1}Y=Y^N\).
As in C457, cyclically rotate the closed words in matrix indices and group labels.
All nonconstant orbits have size divisible by \(p\), and the transported coefficient is unchanged since cyclic products are conjugate.
Only constant words from diagonal entries survive.
An infinite-order label in \(Q\) cannot acquire finite order, and finite-order labels in the support return to themselves in \(Q\).
For each transported label \(z^v x\) and each of its conjugate choices above \(q\), the \(N\)-th power has exponent
\[
                          N v+(N-1)a/d
\]
in \(L\) relative to \(x\), since \(\theta\) acts trivially there.
Averaging these powers therefore gives \(Z^{(N-1)a/d}\) times the \(N\)-th power of the original average, by Frobenius and the prime-field averaging factor.
This proves (6).

In the selected character component divide by \(\Delta^N\).
Taking the order of \(f/\Delta\) at each free variable equal to zero gives minus the corresponding coordinate of \(a\) in \(L_{\rm free}\) divided by \(d\).
The torsion component only contributes a nonzero scalar.
These orders are integers, contradicting the nondivisibility already proved.
Thus \(\Delta f=0\), which gives precisely the remaining class sums of \(D\operatorname{Tr}Y\).
This completes (1).

### Evaluation

Dividing (1) by \(D^2\) in the central localization preserves additive commutators.
For a finite tracial representation work inside the von Neumann algebra generated by its image, with the given trace.
Here \(\pi(D)\) is central.
On \(e_n=\mathbf1_{[1/n,\infty)}(|\pi(D)|)\) divide (1) by its square, using only bounded central multipliers.
Cyclicity gives the trace \(r\tau(e_n)\) for the resulting idempotent \(e_n\pi(D)^{-1}\pi(Y)\), with inverse taken on the cut.
This trace equals the trace of its orthogonal range projection, since the two products of the idempotent and that projection give the two operators in opposite orders.
The range there is the range of \(e_n\pi(Y)\).
Increasing \(n\) gives (2) by normality.
On \(1-e\) the image lies in the kernel.
In an ordinary linear representation with invertible denominator, the inverse commutes with the image of the whole group ring, so the same division and ordinary trace calculation give the rank \(sr\).

For \(ABA=D A\), after division on each invertible part the idempotent \(D^{-1}A B\) has the same image as \(A\), by the identity on the image and the factorization through \(A\).
This works in the regular affiliated algebra, on each cut just used, and for the numerical test.
For (3) work on \(\phi(G)\) and then pass to \(J\) by right cosets.
The nonzero image of \(D\) is central on \(\phi(G)\), hence has full support there by the same lattice argument.
The common denominator and greatest common divisor assertions now follow by clearing a finite list of fractions and taking integer linear combinations of the dimensions.

### The scalar plane

For two distinct points write \(Y_0,Y_0-F\) for the values and \(F=\alpha+\beta g\) for their nonzero difference.
If either value vanishes, the other is a unit in the affiliated algebra, so the two cannot both satisfy (4).
Otherwise set \(Q_0=Y_0 F^{-1}\).
By [the two-kernel calculation of C2178](Yin_C_A2178_v1.md#from-a-relative-inverse-to-a-split-module),
\[
      \operatorname{rk}_G(Y_0 F^{-1}(Y_0-F))=
                           1-\nu_G(Y_0)-\nu_G(Y_0-F).
\]
The product is a sum of at most \(m^2\) translated cyclic fractions.
If nonzero its rank is at least \(2^{1-m^2}\) by [C2178](Yin_C_A2178_v1.md#two-kernels-and-a-rank-gap).
Thus (4) at both points would give an idempotent \(Q_0\) different from zero and one.

The distinct conjugates of \(F\) have a nonzero central product \(D\), since the normal subgroup generated by the finite class of \(g\) is free abelian as above.
Then \(D Q_0\in R\).
Any one-dimensional character not killing \(F\) survives on all its conjugates, forcing integer rank by (1).
A scalar idempotent of rank zero or one in the regular affiliated algebra is zero or one, a contradiction.
The trivial character therefore gives \(\alpha+\beta=0\).
If \(g\) has nontrivial image in the abelianization another character detects it, since we may restrict to the finitely generated group generated by \(g\) and the support of \(X\) and use the cyclic factors of its abelianization.
Thus only the asserted line remains in the other case.
Along it three distinct points satisfying (4) would have total nullity greater than one, contrary to [the line bound of C2177](Yin_C_A2177_v1.md#an-almost-commuting-cross-ratio) for the unit direction \(1-g\).

The trace identity does not assert integrality for an arbitrary central denominator.
In particular it allows every one-dimensional character to annihilate \(D\).
In (2) the cutoff to \(e\) is needed, since the commutator identity has a factor \(D\).

## Current assessment

[Selected decision](#decision-reviewed-central-commutators)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-28T10:42 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Identity (1), central localization, all stated evaluation and rank tests, and the plane consequence. |
| argument | [Argument](#argument) | Lattice class sums, separation in finite lattice quotients, affine orbits, prime powers, specialization and the two-kernel application. |
| dependency | [C2172 v2](Yin_C_A2172_v2.md#decision-reviewed-hopf-twopole-pencils) | The transfer for torsion-free groups with center of finite index. |
| dependency | [C2047](Yin_C_A2047_v1.md#decision-reviewed-central-field) | Central-subgroup identity-coset trace and its rationality, used after finite-index restriction. |
| dependency | [C457](Yin_C_A0457_v1.md#decision-reviewed-abelian-denominators) | Lattice obstruction, reduction of finite coefficients and prime-power method, adapted to the affine orbits retaining the torsion coordinates. |
| dependency | [C378 v2](Yin_C_A0378_v2.md#decision-reviewed-infinite-square-zero-orbits) | Its adoption of Ope26g Theorem 1.1 at all infinite-order conjugacy classes, used on ordinary group algebras with torsion. |
| dependency | [C2178](Yin_C_A2178_v1.md#decision-reviewed-commensurator-resolutions) | Two-kernel equality and degree-independent rank gap, without the resolution hypothesis. |
| dependency | [C2177](Yin_C_A2177_v1.md#decision-reviewed-plane-nullities) | Sum of nullities on a line of unit direction. |

### Decision reviewed-central-commutators

| Field | Value |
| --- | --- |
| date | 2026-12-28T10:46 |
| status | proved |
| reason | The ordinary commutator identity, rational dimension and stated rank comparisons follow. Integer rank needs an additional test here, and a single scalar zero divisor is not excluded. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Identity (1), central localization, all stated evaluation and rank tests, and the plane consequence. |
| argument | [Argument](#argument) | Lattice class sums, separation in finite lattice quotients, affine orbits, prime powers, specialization and the two-kernel application. |
| dependency | [C2172 v2](Yin_C_A2172_v2.md#decision-reviewed-hopf-twopole-pencils) | The transfer for torsion-free groups with center of finite index. |
| dependency | [C2047](Yin_C_A2047_v1.md#decision-reviewed-central-field) | Central-subgroup identity-coset trace and its rationality, used after finite-index restriction. |
| dependency | [C457](Yin_C_A0457_v1.md#decision-reviewed-abelian-denominators) | Lattice obstruction, reduction of finite coefficients and prime-power method, adapted to the affine orbits retaining the torsion coordinates. |
| dependency | [C378 v2](Yin_C_A0378_v2.md#decision-reviewed-infinite-square-zero-orbits) | Its adoption of Ope26g Theorem 1.1 at all infinite-order conjugacy classes, used on ordinary group algebras with torsion. |
| dependency | [C2178](Yin_C_A2178_v1.md#decision-reviewed-commensurator-resolutions) | Two-kernel equality and degree-independent rank gap, without the resolution hypothesis. |
| dependency | [C2177](Yin_C_A2177_v1.md#decision-reviewed-plane-nullities) | Sum of nullities on a line of unit direction. |
| review | [R2148](../audits/reviews/Yin_R_A2148_v1.md#finding) | Independent inspection of the three class computations, evaluation in all stated settings and the scalar consequences, including all six input interfaces. |
