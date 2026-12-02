---
author: Yin
---

# Support rigidity and the finite-orbit boundary for cubic witnesses

<a id="scope"></a>
## Question and exact task boundary

The [A0002 contract](../tasks/Yin_T_A0002_v1.md#contract) concerns zero divisors in the scalar complex group algebra of every torsion-free discrete group.
The [fixed-group equivalence](../claims/Yin_C_A0095_v1.md#statement) permits either nonnormal cubic solutions or nonzero square-zero elements as witnesses, without restricting their finite supports.
The [accepted transformation theorem](../claims/Yin_C_A0378_v1.md#decision-reviewed-transformations) gives a finite rank test for a polynomial current to reduce a specified support.
This investigation determines obstructions to that test, an additional operation for square-zero witnesses, and the precise finite-orbit spectral boundary.
It produces no torsion-free counterexample and does not establish the domain assertion.

Throughout, for \(D\in\mathbb C[G]\), put
\[
 H:=[D,D^*],\qquad T:=\tfrac12\operatorname{ad}_H,\qquad
 E_n:=T^nD,\qquad \Lambda:=\langle\operatorname{supp}D\rangle.
\]
Every current belongs to \(\mathbb C[\Lambda]\).
When invoking C378, assume \([D,[D,[D,D^*]]]=0\), use the usual adjoint, and use the canonical faithful trace on \(L(\Lambda)\).
This exploration was developed for Yin on 2 December 2026.
The deductions are retained as method comparisons and precise research boundaries, not as a selected Claim argument or Task-completion finding.
The [independent whole review](../audits/reviews/Yin_R_A0305_v1.md#whole-finding) supports all deductions at their actual unconditional and conditional scopes.
That finding does not audit or adopt the external support theorem used only conditionally below.

<a id="universal-descent"></a>
## Universal descent is already the whole problem

Fix a torsion-free group \(G\).
Consider the assertion that every nonnormal cubic \(D\in\mathbb C[G]\) admits a polynomial \(p\) and a proper subset \(R\subsetneq\operatorname{supp}D\) such that \(p(T)D\) is nonnormal and supported in \(R\).
Its output is again cubic by C378.
If any nonnormal cubic solution exists, choose one with the least finite support cardinality.
The asserted decrease contradicts that minimum.
Conversely, if every cubic solution is normal, the support-descent assertion is vacuously true.
By C95, universal support descent is therefore equivalent to the domain assertion for this fixed \(G\).

The same is true with the quantifier restricted to nonzero square-zero witnesses.
Their polynomial currents are again square-zero, as proved below.
C95 supplies a nonzero square-zero element from any zero-divisor pair in the same torsion-free group.
Thus universal square-zero support descent is also equivalent to the original fixed-group question.
The rank test makes a specified instance exact; it does not supply the universal existence statement.

<a id="abelianization"></a>
## Abelianization obstructs polynomial support reduction

Let \(\pi:\mathbb C[\Lambda]\to\mathbb C[\Lambda_{\mathrm{ab}}]\) be induced by abelianization.
Its target is commutative, so
\[
 \pi(H)=0,\qquad \pi(E_n)=0\ (n\ge1),\qquad
                   \pi(p(T)D)=p(0)\pi(D).                     \tag{1}
\]
This needs neither the cubic equation nor torsion-freeness.

Suppose the labels in \(S:=\operatorname{supp}D\) have pairwise distinct images in \(\Lambda_{\mathrm{ab}}\).
Then \(\pi\) is injective on \(\operatorname{span}_{\mathbb C}S\).
If \(F:=p(T)D\) has support contained in \(S\), then \(F-p(0)D\) lies in that span and has zero image under \(\pi\).
Consequently
\[
                         F=p(0)D.                            \tag{2}
\]
For support contained in a proper subset of \(S\), this forces \(F=0\).
Thus no polynomial current gives a genuine support decrease on these supports.
This is a scalar group-algebra obstruction, rather than a matrix analogy.
Abelianization is taken in the actual support subgroup; a larger perfect ambient group does not remove the conclusion.

For general \(S\), whenever \(\operatorname{supp}F\subseteq S\), equation (1) gives, in each occupied abelianized fiber \(a\),
\[
 \sum_{\substack{g\in S\\\pi(g)=a}}[F]_g
   =p(0)\sum_{\substack{g\in S\\\pi(g)=a}}[D]_g.                \tag{3}
\]
If a target removes an entire fiber with nonzero coefficient sum for \(D\), then \(p(0)=0\).
All remaining fiber sums must then vanish, so a nonzero output cannot have at most one label in every remaining fiber.
These are necessary conditions only and do not resolve the case \(\pi(D)=0\).

If the current orbit is infinite dimensional, \(E_0,\ldots,E_N\) are linearly independent for every \(N\).
Under the pairwise distinct abelianization condition, (2) gives the exact C378 exterior ranks
\[
 \operatorname{rank}B_{N,S}=N,\qquad
 \operatorname{rank}B_{N,R}=N+1\quad(R\subsetneq S).            \tag{4}
\]
The first kernel is exactly the constant-polynomial coefficient line; the second kernel is zero.
For a finite-dimensional orbit, (2) still rules out a nonzero proper-subset output, without asserting (4).

<a id="square-zero-abelianization"></a>
### Why the square-zero search already lies in the zero-image class

If \(D^2=0\), then \(\pi(D)^2=0\).
In its faithful regular representation every element of the abelian group algebra is normal.
A normal square-zero operator is zero, so
\[
                              \pi(D)=0.                       \tag{5}
\]
The coefficients sum to zero in each occupied abelianized fiber.
Each such fiber of a nonzero witness contains at least two support labels.
Thus pairwise distinct abelianization supports contain no nonzero square-zero witness at all.
They must not be presented as torsion-free nonnormal examples.
Because C95 permits the original zero-divisor search to focus on square-zero witnesses, the decisive remaining class already satisfies (5).

<a id="character-extraction"></a>
## Character extraction for square-zero elements

Assume \(0\ne D\in\mathbb C[G]\) and \(D^2=0\).
Let \(\chi:\Lambda\to\mathbb R\), and decompose \(D=\sum_\alpha D_\alpha\) into its finitely many occurring degrees.
If \(h\) is highest, the degree \(2h\) component of \(D^2\) is exactly \(D_h^2\).
Every other pair of degrees has smaller sum.
Therefore
\[
                         D_h\ne0,\qquad D_h^2=0.              \tag{6}
\]
If at least two degrees occur, this strictly decreases support.
The lowest-degree component works as well.
No singleton layer, separation gap, order on \(G\), or domain premise is needed.
This is an additional operation, not a polynomial-current identity.
Extraction of a character layer from a general cubic solution is not asserted to preserve its cubic equation.

If \(D\) has minimum support among all nonzero square-zero elements in the fixed ambient \(\mathbb C[G]\), every real character on \(\Lambda\) is constant on its support.
Real linear functionals separate points of \(\Lambda_{\mathrm{ab}}\otimes_{\mathbb Z}\mathbb R\), so all support labels have the same image there.
Those labels generate \(\Lambda\), and hence
\[
       \operatorname{rank}
       (\Lambda_{\mathrm{ab}}/\operatorname{torsion})\le1.    \tag{7}
\]
In rank one the common image generates the free quotient.
It can be chosen as its integer generator, giving
\[
                     \chi(g)=1\quad(g\in\operatorname{supp}D).
                                                               \tag{8}
\]
In rank zero there is no nonzero real character.
Both possibilities retain the zero sums in every full abelianized fiber from (5).

In the rank-one case choose \(g\in\operatorname{supp}D\) and set \(P:=g^{-1}D\in\mathbb C[\ker\chi]\).
Then
\[
       0=D^2=g^2(g^{-1}Pg)P,\qquad (g^{-1}Pg)P=0.             \tag{9}
\]
Both factors are nonzero and lie in the same kernel group algebra.
Their combined support generates a finitely generated torsion-free subgroup when \(G\) is torsion-free.
This does not guarantee fewer group generators, smaller factor supports, or termination of repeated kernel passage.

<a id="minimality-comparison"></a>
### Comparison with the stronger existing pair normalization

[C103 v1](../claims/Yin_C_A0103_v1.md#statement) already treats geometrically inclusion-minimal zero-product pairs over all coefficient choices.
After separate left and right translations it makes both supports contain the identity and proves that they generate the same subgroup.
That subgroup has finite abelianization of order at most \(\binom{a+b-2}{a-1}\).
[C103 v2](../claims/Yin_C_A0103_v2.md#statement) sharpens that bound using the actual product set and socle deficit.
Thus (7) is not a first reduction of the original Task to groups with restricted abelianization and does not improve the existing zero-product-pair reduction.

The minimalities differ.
Minimum support among square-zero elements controls the same element on both sides of \(D^2=0\) and justifies (6).
Geometric inclusion-minimality in C103 permits independent factors, all coefficient choices and separate translations.
Those translations preserve their zero product but need not leave the factors equal or preserve a genuine-adjoint cubic equation.
Minimum support among nonnormal cubic solutions is a third condition.
None of these minimality assumptions is substituted for another here.
The purpose of (6)--(9) is to locate the square-zero/current question inside the already stronger original-task reductions.

<a id="square-zero-currents"></a>
## Square-zero current orbits and finite-support matrix units

Assume \(0\ne D\in\mathbb C[G]\) and \(D^2=0\), and put \(B:=D^*D\), \(C:=DD^*\).
The identities \(BC=CB=0\), \(BD=DC=0\) and \(CD=DB\) give
\[
       TD=\tfrac12[(C-B),D]=CD=DB,\qquad
                     E_n=C^nD=DB^n\quad(n\ge0).              \tag{10}
\]
The induction uses \(T(DB^n)=DB^{n+1}\) and the same products.
Thus \(p(T)D=Dp(B)\).
Since \(BD=0\), one has \(p(B)D=p(0)D\), and
\[
                             (Dp(B))^2=0.                    \tag{11}
\]
Every nonzero current output is therefore nonnormal.

If \(\nu_B\) is the tracial spectral measure of \(B\), then
\[
 \langle T^nD,D\rangle_2=\tau(B^{n+1}),\qquad
                         d\mu_D(t)=t\,d\nu_B(t).              \tag{12}
\]
The measure identity follows from moments and polynomial density on a common compact interval containing the supports.
In particular \(\mu_D(\{0\})=0\); this does not assert a gap above zero.

<a id="finite-orbit"></a>
### Exact finite-orbit equivalence

The following are equivalent: the span of the \(E_n\) is finite dimensional; some nonzero polynomial \(q\) satisfies \(Dq(B)=0\); and the positive spectrum of \(B\) is finite.
The first equivalence follows from (10) and the cyclic recurrence.
For the second, faithfulness gives
\[
 0=\|Dq(B)\|_2^2=\tau(B|q(B)|^2)
                  \quad\Longrightarrow\quad B|q(B)|^2=0.
\]
Functional calculus then puts \(\sigma(B)\) inside zero together with the finitely many roots of \(q\).
Conversely, a polynomial vanishing at every positive spectral value annihilates \(D\) on the right, since \(D\mathbf1_{\{0\}}(B)=0\).

Suppose the nonempty set of positive spectral values is the finite set \(\mathcal F\).
For \(\lambda\in\mathcal F\), put
\[
 p_\lambda(t):=\frac t\lambda
          \prod_{\nu\in\mathcal F\setminus\{\lambda\}}
                 \frac{t-\nu}{\lambda-\nu},
 \qquad P_\lambda:=p_\lambda(B),
\]
\[
 W_\lambda:=\lambda^{-1/2}DP_\lambda,\qquad
                         Q_\lambda:=W_\lambda W_\lambda^*.   \tag{13}
\]
All are in the original scalar group algebra with finite support.
The polynomial vanishes at zero and takes value one at \(\lambda\), zero at the other positive spectral values.
Thus \(P_\lambda\) is the nonzero orthogonal spectral projection at \(\lambda\).
Since \(P_\lambda D=0\), direct multiplication gives
\[
 W_\lambda^*W_\lambda=P_\lambda,\quad
 W_\lambda^2=0,\quad
 P_\lambda Q_\lambda=Q_\lambda P_\lambda=0.                    \tag{14}
\]
The element \(Q_\lambda\) is a nonzero orthogonal projection.
The ordered family \(Q_\lambda,W_\lambda,W_\lambda^*,P_\lambda\) is a system of \(2\times2\) star matrix units in a corner of \(\mathbb C[G]\), with
\[
                     \tau(P_\lambda)=\tau(Q_\lambda)>0.
\]
For augmentation \(\varepsilon\), the equations \(D^2=0\) and \(p_\lambda(0)=0\) give
\[
             \varepsilon(P_\lambda)=\varepsilon(Q_\lambda)=0.
                                                               \tag{15}
\]
For \(Q_\lambda\), use also \(\varepsilon(W_\lambda)=0\).
Consequently \(P_\lambda+Q_\lambda\ne1\).
Faithfulness and orthogonality yield
\[
                         0<\tau(P_\lambda)<\tfrac12.          \tag{16}
\]

Conversely, any nonzero system of \(2\times2\) star matrix units in \(\mathbb C[G]\) supplies a square-zero \(D=e_{12}\) with \(TD=D\).
Existence of a nonzero square-zero element with finite current orbit is therefore equivalent to existence of such a finite-support star matrix-unit system.
This does not assert that a nontrivial idempotent automatically yields these matrix units in the original scalar algebra.

<a id="conditional-trace"></a>
### The precise external trace boundary

If a torsion-free \(G\) satisfies
\[
       \tau(e)=\operatorname{rank}\varepsilon(e)
                   \quad(e^2=e\in M_q(\mathbb C[G])),         \tag{17}
\]
then (15)--(16) exclude its finite-current-orbit square-zero branch.
This is a conditional corollary; the contradiction already uses a scalar orthogonal projection.

The earlier [Ope26g inspection](../audits/literature/Ope26g/Yin_U001.md#ope26g-u001) checked the implication from its Theorem 1.1 to Corollary 1.2(i), including the exact normalization in (17).
The source support theorem's proof in Sections 2--9 was outside that earlier inspection.
The later [independent full support-proof finding](../audits/reviews/Yin_R_A0308_v1.md#support-theorem) supplies separate new evidence for that exact original theorem.
It is not retroactively included in this ledger's conditional argument or its R305 review.
The subsequent [C378 v2 adoption](../claims/Yin_C_A0378_v2.md#decision-reviewed-infinite-square-zero-orbits) supplies the full consumer proof and its own independent review for the torsion-free finite-orbit exclusion.
This development does not automatically promote that source theorem to a fully examined result or assert (17) for every torsion-free group.
The construction (13)--(16) is unconditional; universal exclusion via this particular preprint retains that source-evidence boundary.
It is distinct from projections in a completed group \(C^*\)-algebra or in the full affiliated division closure.

<a id="infinite-orbit"></a>
### The infinite-orbit alternative

For an infinite-dimensional orbit, the \(E_n\) are linearly independent.
A nonzero polynomial of degree at most \(N\) gives a nonzero square-zero output, so the C378 matrix satisfies
\[
                         \operatorname{rank}C_N=N+1.
\]
The exact support-reduction test becomes
\[
                         \operatorname{rank}B_{N,R}<N+1.     \tag{18}
\]
The missing issue is a dependence among all exterior coefficient columns.
Neither (5), finite support, nor the positive spectral measure proves that dependence.
The cubic relation's finite-dimensional orbit of \(D^*\) under \(\operatorname{ad}_D\) is a different orbit from this \(T\)-orbit.

<a id="leading-coefficients"></a>
## Character-leading tests: an empty premise and a conditional obstruction

A tempting special case was a single monomial in a nonzero character layer of \(H\).
It cannot occur, since
\[
            H_\delta
                 =\sum_{\alpha-\beta=\delta}[D_\alpha,D_\beta^*]
\]
has augmentation zero term by term.
A nonzero single monomial has nonzero augmentation.
That proposed singleton-layer test has an empty premise for every actual self-commutator and is discarded.

A more general leading-coefficient test is valid.
Suppose the highest degree of \(H\) under a character \(\chi\) is \(\delta>0\), its coefficient \(A:=H_\delta\) is normal, and \(P:=D_h\) is the highest component of \(D\), with \([A,P]\ne0\).
Then
\[
 \deg_\chi E_n=h+n\delta,\qquad
          (E_n)_{h+n\delta}
                =2^{-n}\operatorname{ad}_A^n(P)\ne0.         \tag{19}
\]
Degree addition supplies the candidate top coefficient inductively.
For normal \(A\), the bounded operator \(L_A-R_A\) on \(L^2(\Lambda)\) is normal: the left and right actions commute with each other and their adjoints, and each action is normal.
The spectral theorem gives \(\ker(\operatorname{ad}_A)^n=\ker\operatorname{ad}_A\), proving the indicated nonvanishing.

For a polynomial of degree \(N\ge1\), this top term has degree \(h+N\delta\), greater than every lower-current term and every label of \(D\).
It cannot cancel.
Every current supported inside \(\operatorname{supp}D\) is therefore a scalar multiple of \(D\), and every proper-subset exterior matrix has full column rank.
The cubic equation does not establish the test's extra hypotheses.
If \(P\) is also normal and the cubic equation holds, its degree \(2h+\delta\) component gives \(\operatorname{ad}_P^2(A)=0\).
Normality of this derivation forces \([P,A]=0\), contrary to the premise.
In particular both leading coefficients cannot be normal in an application to a cubic solution satisfying this test.

<a id="torsion-free-control"></a>
### An actual torsion-free scalar control

Use the group \(\mathbb Z^3\) with multiplication
\[
 (a,b,c)(a',b',c'):=(a+a',b+b',c+c'+ab').
\]
Associativity follows by expanding the third coordinate.
The identity is zero and the inverse is \((-a,-b,-c+ab)\).
A finite-order element first has \(a=b=0\), then \(c=0\), so the group is torsion-free.
Put \(u:=(1,0,0)\), \(v:=(0,1,0)\), \(z:=(0,0,1)\).
Then \(z\) is central of infinite order, \(uv=zvu\), and the forms \(z^c v^b u^a\) are distinct.
Take
\[
                  D:=(1+z)u+v,\qquad \chi(a,b,c):=a.
\]
The labels \(u,zu\) have the same abelianized image, so this control is not covered by the pairwise distinct abelianization condition.
For \(f:=1+z\), the highest components are
\[
 P=fu,\qquad A=H_1=f(z^{-1}-1)v^{-1}u,
\]
\[
                 [A,P]=-f^2(z^{-1}-1)^2v^{-1}u^2\ne0.
\]
Normality of \(A\) follows because it is a central Laurent polynomial in \(z\) times a unitary commuting with that polynomial and its adjoint.
The nonzero Laurent polynomial and distinct normal forms give the last nonvanishing.
Thus (19) proves an infinite current orbit for an actual scalar element of a torsion-free group with only three support labels.

This element is not cubic.
The degree-three part of its cubic expression is
\[
       \operatorname{ad}_P^3(v^{-1})
            =f^3(z^{-1}-1)^3v^{-1}u^3\ne0.
\]
The control disproves a finite-orbit inference from finite scalar support alone and gives nonempty actual premises for the conditional exterior-rank obstruction.
It does not refute a finite-orbit assertion restricted to hypothetical nonnormal cubic solutions.

<a id="research-consequence"></a>
## Consequence for the next investigation

Universal success of the current rank test is equivalent to the original fixed-group domain question.
Abelianization and the leading-coefficient test give structural reasons why that operation cannot shrink certain supports, without producing a torsion-free nonnormal cubic example.
The square-zero search already lies in (5); character extraction places its minimum-support form in (7), with the separate and stronger pair normalization of C103 retained.

Within the residual square-zero/current problem, finite orbit gives explicit finite-support matrix units and the precise conditional trace exclusion (17).
Infinite orbit leaves exterior-column dependence (18) as the exact missing step.
A useful next advance must prove such a dependence in a genuine residual support class, exclude that class by another actual group-ring argument, or resolve and appropriately adopt the stated source input for the finite-orbit branch.
Increasing current degree without one of these inputs is not justified by these deductions.
