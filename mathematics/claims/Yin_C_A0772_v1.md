---
author: Yin
---

# A single relation and dyadic projective classes in a formal localization

This project deduction by a delegated researcher for Yin concerns the passage from [finitely presented torsion-free groups](../tasks/Yin_T_A0004_v1.md#contract) to [all torsion-free groups](../tasks/Yin_T_A0001_v1.md#contract).
Suppose complex strong Atiyah holds in the first class and fails in the second.
We show that one can then impose one scalar idempotent relation in a formal localization and obtain projective classes whose orders modulo the old classes run through all powers of two.
An integral matrix recording that very relation loses exactly one unit of rank in a marked limit.
A faithful representation with a noncanonical trace exhibits the same obstruction even when its trace agrees with the group trace on an arbitrarily large prescribed ball.

## Statement

Write \(\mathsf A_{\rm fp}\) and \(\mathsf A\) for the two assertions of complex strong Atiyah above, in that order.
They require integral ranks for all finite matrices over the complex group ring acting by left convolution.
The matrix trace is unnormalized.

Let \(H\) be a finitely generated torsion-free group and \(k\in\{\mathbb Q,\mathbb C\}\).
We use a unitary representation \(\rho\) of \(H\) in a finite von Neumann algebra \(M\) with faithful normal tracial state \(\tau\), also writing \(\rho\) for its linear extension.
Except in the comparison example, use the left regular representation, \(M:=\mathcal N(H)\) and its canonical trace.
Put \(U:=L^0(M)\).
Let \(\Sigma\) consist of all square matrices over \(kH\) whose images are invertible over \(U\).
Define
\[
 B:= (kH)_\Sigma,\qquad D:=\operatorname{Div}_{U}(\rho(kH)),\qquad
 \theta:B\longrightarrow U,\qquad J:=\ker\theta .
\]
Here \(B\) is the [formal universal localization](../audits/literature/Lin06/Yin_U001.md#matrix-localization-and-fixed-ambient-closures) adjoining two-sided matrix inverses for \(\Sigma\).
The homomorphism \(\theta\) evaluates these inverses in the affiliated algebra.
The [scalar division closure](../audits/literature/MSY23/Yin_U003.md#definitions-47-and-410-two-closures-in-one-ambient-algebra) \(D\) uses the ring operations and inversion of elements that are units of \(U\).

For a unital ring \(S\), use the [Grothendieck group](../audits/literature/KLS17/Yin_U001.md#theorem-37-three-verified-formulations-and-the-unresolved-g-theory-branch) \(K_0(S)\) of finitely generated projective right modules under direct sum.
The actual rank \(\operatorname{rk}X\) of a matrix over \(U\) is the trace of its left support, and we write \(\operatorname{rk}_\rho Y:=\operatorname{rk}\rho(Y)\) on group-ring matrices.
For \(S\) mapping to \(U\), actual rank on \(K_0(S)\) sends the class of an idempotent matrix to the actual rank of its image.
For an ideal \(L\subseteq J\) put
\[
 T(L):=\operatorname{coker}\big(K_0(B)\longrightarrow K_0(B/L)\big).
\]

1. The map \(\theta\) has image \(D\) and \(J\subseteq\operatorname{Jac}(B)\), the Jacobson radical.
   For every two-sided ideal \(L\subseteq J\), the maps on \(K_0\) induced by \(B\rightarrow B/L\rightarrow D\) are injective.
   In the canonical representation, \(\mathsf A_{\rm fp}\) implies that actual rank on \(K_0(B)\) is integer valued for every such \(H\).
   If \(\mathsf A\) holds, then in the canonical representation \(T(L)=0\) for all these groups and ideals.

2. Assume \(\mathsf A_{\rm fp}\) and failure of \(\mathsf A\).
   There is a finitely generated torsion-free group \(G\) for which the single group
   \[
                     W:=(G*\langle v\rangle)\wr\mathbb Z
   \]
   with \(\langle v\rangle\) infinite cyclic has the following property.
   For \(H=W\) there is a selfadjoint \(a\in B\), given for both fields by the same rational-coefficient expression in the copy of \(G\) at site zero.
   The element \(\theta(a)\) is a projection of trace \(1/2\).
   With
   \[
                  d:=a^2-a,\qquad I:=BdB\subseteq J ,
   \]
   we have injections
   \[
        \mathbb Z[1/2]/\mathbb Z\ \longrightarrow\ T(I)
                   \ \longrightarrow\ T(J).                         \tag{1}
   \]
   The first group is the Prüfer \(2\)-group.
   Actual rank modulo \(\mathbb Z\) on either cokernel restricts to the usual inclusion of this group in \(\mathbb R/\mathbb Z\).
   In particular \(d\ne0\) in \(B\).
   For every \(l\ge1\) the same classes lift compatibly to \(T(I^l)\).

   Fix a finite marking of \(W\).
   There are three square integral word matrices, obtained by bordering denominators for \(a,1-a,d\) and clearing rational scalar denominators.
   Along any sequence of torsion-free markings converging to this marking of \(W\) and having integral ranks on all rational group-ring matrices, all three matrices eventually have full rank.
   Their respective nullities on \(W\) are \(1/2,1/2,1\).
   Such a sequence exists with recursively presented groups.

3. For every integer \(R\ge1\), take the same group
   \[
                          H:=F(s,v)\wr\mathbb Z
   \]
   with the two free generators at zero and the shift as marking.
   There is a representation faithful on \(\mathbb CH\) with trace agreeing with the canonical trace on the ball of radius \(R\) and differing on a longer word.
   Actual ranks on its \(K_0(B)\) are integral.
   For both fields there is a selfadjoint lift of a projection of trace \(1/2\) with the principal ideal \(I\) and the injections (1) as in part 2, including the lifts to \(T(I^l)\).
   For the three corresponding integral matrices the same rank losses occur along representations of this group converging in trace moments.
   This example requires no conjectural assumption.

All wreath products here use the restricted direct sum of the lamps.
The example uses the represented trace in defining the localization and the actual division closure.

## Argument

### Evaluation and the radical

We use [affiliated rank and inversion](Yin_C_A0001_v2.md#actual-realizations-and-affiliated-domains) and [right affiliated column modules](Yin_C_A0399_v4.md#dimension-groups-for-regular-closures).
Products and sums in \(U\) use affiliated closures.
The image of an affiliated matrix on columns over \(U\) is the module of its left support, by the affiliated generalized inverse.
Isomorphic images have equal rank since the isomorphism and its inverse factor each supporting idempotent through the other.
Direct sums add ranks, so evaluation gives the indicated homomorphism on \(K_0\).
An idempotent and its complement in size \(n\) have ranks summing to \(n\), including for idempotents that are not selfadjoint.

Every rectangular matrix \(X\) over \(B\) has a presentation
\[
 X=A+P Q^{-1} C,\qquad
 Y:=\begin{pmatrix}Q&C\\-P&A\end{pmatrix},\qquad Q\in\Sigma,          \tag{2}
\]
where \(A,P,C\) and \(Q\) are over \(kH\).
Indeed this holds for group-ring entries and for every entry of a formal inverse.
Block sums handle addition and assembly of entries by coordinate selection.
For a product of two such expressions in the indicated order use the denominator
\[
 \begin{pmatrix}Q_1&-C_1P_2\\0&Q_2\end{pmatrix},
\]
with outside factors \([P_1,A_1P_2]\) and \(\begin{pmatrix}C_1A_2\\C_2\end{pmatrix}\).
The constant term is \(A_1A_2\).
The formula follows by triangular inversion.
The localization inherits the involution since \(\Sigma\) is closed under adjoints, with \((Q^{-1})^*=(Q^*)^{-1}\).

Elimination over \(B\) takes \(Y\) to \(\operatorname{diag}(Q,X)\) by invertible row and column operations.
Consequently for \(q\) the size of \(Q\),
\[
               \operatorname{rk}_\rho Y=q+\operatorname{rk}\theta(X). \tag{3}
\]
If \(\theta(X)\) is a square unit, then \(Y\in\Sigma\), so the same elimination makes \(X\) a unit over \(B\).
In particular the image contains \(D\).
For the reverse inclusion, every inverse of \(\rho(Q)\) has entries in \(D\) by [scalar Gram elimination](Yin_C_A0131_v2.md#linear-pencils-for-scalar-rational-operations).
Indeed each initial set of columns is injective, so the corresponding leading Gram block is invertible over \(U\).
Its successive scalar Schur pivots are units, and the inverse Gram matrix times the adjoint gives the required inverse over either field.
Thus \(\theta(B)=D\).
For \(x\in J\) and \(y\in B\), the element \(1-yx\) evaluates to \(1\) and hence is a unit.
This puts \(x\) in the Jacobson radical.
Indeed if a maximal left ideal omitted \(x\), it would contain \(1-yx\) for a suitable \(y\), which is impossible for a unit.

To see the \(K_0\) injections, any matrix over \(B\) invertible after reduction to \(B/L\) or to \(D\) is already invertible by the same argument.
In particular every matrix over \(B/L\) that becomes invertible over \(D\) is already invertible over \(B/L\), by lifting entries to \(B\).
For each of the surjections in question an isomorphism between reductions of projectives lifts to an isomorphism.
Represent the projectives by idempotents \(e,f\), and lift the map and its inverse to rectangular matrices \(x=fxe\) and \(y=eyf\) by multiplying arbitrary lifts by these idempotents.
Both \(yx+1-e\) and \(xy+1-f\) reduce to identity matrices and are units.
Thus \(x\) has both a left and a right inverse on the indicated summands.
Equality of two projective classes after reduction gives an isomorphism after adding a common projective summand there.
Adding its complement makes this common summand finite free, which lifts.
This proves injectivity and hence the injection \(T(L)\rightarrow T(J)\).

### Integer ranks before imposing the relation

Use a fixed finite marking for \(H\) and fix words for the entries of group-ring matrices.
Suppose a sequence of marked groups \(H_j\) with unitary representations \(\rho_j\) in finite tracial von Neumann algebras satisfies the following conditions.

* Each true word relation of \(H\) holds in \(H_j\) for all sufficiently large \(j\), with the index allowed to depend on the relation.
* The traces of all words converge to those for \(\rho\).
* Every matrix over \(kH_j\) has integral rank under \(\rho_j\).

For each fixed word matrix \(Z\) with \(n\) columns, write \(Z_j\) for its evaluation under \(\rho_j\).
Choose \(c>0\) larger than the square of the sum of the absolute values of all the word coefficients of \(Z\).
This bounds all the squared operator norms, including at the limit, because the word values are unitary.
For each \(h\ge1\) the traces of \((1-Z_j^*Z_j/c)^h\) converge to the corresponding trace at the limit.
They bound the respective nullities from above.
For \(\rho\) the analogous traces decrease to the nullity of \(\rho(Z)\) as \(h\rightarrow\infty\) by spectral calculus.
Subtracting from \(n\) gives
\[
                   \operatorname{rk}_\rho Z
                     \le\liminf_j\operatorname{rk}Z_j.                \tag{4}
\]
Thus every fixed denominator from \(\Sigma\) eventually has invertible evaluations, by integrality and finiteness of the trace.

One may now evaluate any fixed finite list of expressions over \(B\) for all sufficiently large \(j\).
Every fixed identity in \(B\) between such expressions holds eventually as well.
Indeed present \(B\) over the free group algebra of the marking by the word relations of \(H\) and the two inverse equations for each formal matrix inverse, using fixed word representatives.
Each equality uses a finite sum of multiples of these defining relations, involving only finitely many representatives and inverse symbols.
The preceding conditions make all of them valid simultaneously on a tail.
This procedure uses no homomorphism \(H\rightarrow H_j\).

Given an idempotent \(E\in M_n(B)\), the resulting matrices \(E_j\) are eventually idempotents.
By (2)–(4), \(\operatorname{rk} \theta(E)\le\liminf_j\operatorname{rk} E_j\), and likewise for \(1-E\).
The two ranks sum to \(n\) at every such stage and at the limit.
It follows that \(\operatorname{rk}E_j\rightarrow\operatorname{rk}\theta(E)\).
By (3) the ranks on the left are integers, proving the asserted integrality.

For the canonical representation, [the recursive approximants in C413](Yin_C_A0413_v1.md#a-dominating-integer-rank) supply the first two conditions.
One can impose successively the first \(j\) true relators of \(H\) and take the universal torsion-free quotient.
Each group is recursively presented and maps onto \(H\), so every fixed word eventually has the right identity test.
By [the embedding in C413](Yin_C_A0413_v1.md#recursive-torsion-free-quotients-and-two-fixed-words), each embeds in a finitely presented torsion-free group.
Subgroup inclusion preserves regular ranks by [decomposition over right cosets](Yin_C_A0158_v3.md#subgroup-and-cyclic-coordinates).
Thus \(\mathsf A_{\rm fp}\) gives the third condition, also over \(\mathbb Q\).

If \(\mathsf A\) holds, the [torsion-free division criterion](../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) gives a division ring for the actual complex division closure.
The division closure of \(\mathbb QH\) inside \(U\) lies in this ring, so each of its nonzero elements is a unit in \(U\) and has inverse in the same rational-coefficient closure.
Thus \(K_0(D)\) is generated by the unit class by linear algebra over a division ring.
This class comes from \(B\), so \(T(J)=0\), and the preceding injection gives \(T(L)=0\).

### A half projection and one scalar relation

Under failure of \(\mathsf A\), [C248 v2](Yin_C_A0248_v2.md#exact-projections-and-matrix-units) gives a finitely generated torsion-free group \(G\) and a projection \(\pi\) of trace \(1/2\) in the actual rational-coefficient division closure of \(\mathbb QG\).
This input allows the initial failure to involve complex coefficients and an irrational rank.
Form \(W\) as in part 2.
The free product is torsion-free by reduced words and the wreath product is torsion-free by projection onto the shift and then restriction to the direct sum.
It is finitely generated by the generators at zero and the shift.
Use the same \(\pi\) in the copy of \(G\) at zero.
The new letter \(v\) is a Haar unitary free from \(\mathcal N(G)\) by free product normal form.

Lift any scalar expression for \(\pi\) using the same operations in \(B\).
All inversions are legal by the unit test following (3).
Averaging the lift with its adjoint gives \(a=a^*\) still involving only the group labels from \(G\) at zero and rational coefficients.
The same choices work over both fields.
Only \(a^2-a\in J\) is automatic at this stage.

The construction of matrix units only requires the trace \(1/2\), freeness of the Haar unitary \(\rho(v)\) from \(\pi\), and expressions for \(a\) and \(v\) at a single lamp.
In \(B\) put
\[
                    b:=av(1-a)+(1-a)v^{-1}a .
\]
In \(M\) the element \(z:=\pi\rho(v)(1-\pi)\) has right support \(1-\pi\) and left support \(\pi\).
Indeed the free half projections \(1-\pi\) and \(\rho(v)^*(1-\pi)\rho(v)\) have zero meet by [the free projection calculation in C389](Yin_C_A0389_v1.md#freeness-of-the-two-kernel-projections).
This gives injectivity of \(z\) on the first projection's range.
Its left support is dominated by \(\pi\) and has equal trace by polar decomposition.
Consequently \(\theta(b)=z+z^*\) is an affiliated unit since its square is \(zz^*+z^*z\) with full support.
It follows that \(b\) is a unit of \(B\).

In \(B/I\) put \(e:=a+I\) and write \(b\) also for its image.
Here \(e^2=e\), \(eb=b(1-e)\) and \((1-e)b=be\).
Thus the four entries
\[
               e_{11}:=e,\qquad e_{22}:=1-e,\qquad
               e_{12}:=eb,\qquad e_{21}:=(1-e)b^{-1}                \tag{5}
\]
are unital matrix units.
For instance the last two are in the opposite off-diagonal corners and their products in the two orders are \(e\) and \(1-e\).
No adjoint relation between them is needed.

Let \(t\) be the shift, with conjugation by \(t\) moving site zero to site one.
Conjugating (5) by \(t^j\) gives the same matrix relations at every site \(j\), since \(I\) is two-sided.
In \(B\) the chosen lifts of the entries commute across different sites.
Indeed the group elements at different sites commute, and commutation with a unit passes to its inverse.
This applies successively to the scalar inversions defining \(a\) and to \(b^{-1}\).
Consequently the first \(n\) sites, numbered \(0,\ldots,n-1\), supply commuting copies of \(M_2(k)\) and hence a unital homomorphism \(M_{2^n}(k)\rightarrow B/I\).
It is injective since the matrix algebra is simple and the quotient maps unitally to \(D\).
These inclusions agree under \(X\mapsto X\otimes 1_2\).

### The classes and the marked rank losses

Write \(q_0:=1\) and let \(q_n\) be the product of the first \(n\) copies of \(e_{11}\).
Splitting by the two diagonal units at the next site and using the off-diagonal units gives
\[
       [q_n]=2[q_{n+1}]\quad\text{in }K_0(B/I),\qquad
             \operatorname{rk}\theta(q_n)=2^{-n},                    \tag{6}
\]
where \(\theta\) denotes also the induced evaluation on this quotient.
The rank follows from the class identity and \(\operatorname{rk}(1)=1\).
The map \(m/2^n\mapsto m[q_n]\) therefore descends to the first arrow of (1), since \([1]\) comes from \(B\).
When the actual ranks of idempotents over \(B\) are integers, actual rank modulo \(\mathbb Z\) on both cokernels sends this image to \(m/2^n+\mathbb Z\).
This proves (1) and the assertion \(d\ne0\).

For the powers of the ideal, set \(f(X):=3X^2-2X^3\).
The polynomial \(f(X)-X\) is divisible by \(X^2-X\), and \(f(X)^2-f(X)\) is divisible by \((X^2-X)^2\).
If \(2^h\ge l\), the \(h\)-fold iterate \(f^{\circ h}(a)\) is idempotent modulo \(I^l\), and later iterates give the same element there.
It still evaluates to \(\pi\).
Using this iterate in the formula for \(b\) again gives a unit in \(B\).
Equations (5)–(6) now give compatible classes in each quotient, with the same ranks.

Finally choose (2) separately for \(a,1-a,d\) over \(\mathbb Q\).
At the limit these three scalars have ranks \(1/2,1/2,0\).
For any sequence satisfying the three conditions above over \(\mathbb Q\), (3)–(4) force the first two scalar ranks eventually to be one, since the ranks are integers bounded by one.
The expressions still sum to one and \(d=-a(1-a)\) still holds there.
Thus \(d\) too eventually evaluates to a unit.
The three bordered matrices \(Y\) in (2) have the required nullities by (3).
Multiplying each by a nonzero integer clears all denominators of its scalar coefficients without changing these ranks.
For a convergent sequence of canonical markings, convergence means eventual agreement on each fixed finite set of word tests, so the first two conditions hold.
The recursive approximants supply such a sequence under \(\mathsf A_{\rm fp}\).

### A faithful representation with a noncanonical trace

Let \(m>R\) be an integer.
Use \(M:=\mathcal N(F(c,v)\wr\mathbb Z)\) with its canonical trace and use the canonical group unitaries in the formulas below.
In the lamp at zero, choose \(u:=g(c)\) with law
\[
           \frac12 m_{\mathbb T}
            +\frac1{2m}\sum_{\zeta^m=1}\delta_\zeta ,
\]
where \(m_{\mathbb T}\) is normalized Haar measure on the circle.
For example, map one semicircle onto the circle by squaring, and partition the other into \(m\) arcs of equal length, each sent to a different \(m\)-th root of unity.
Define \(\rho\) by \(s\mapsto u\), \(v\mapsto v\), and send the shift to the canonical shift.
The assignment extends to the wreath product since translations to distinct sites commute.

This adapts [the faithful free product representation in C389](Yin_C_A0389_v1.md#the-abstract-free-group-algebra-nevertheless-embeds-faithfully).
The Haar part of the law of \(u\) makes its Laurent algebra faithful, and \(u,v\) are free since \(u\in W^*(c)\).
The two Laurent algebras therefore generate their algebraic free product faithfully.
Indeed alternating products of centered orthonormal factor vectors from the two algebras are orthonormal by freeness, and such products together with the unit span each finite collection of words after taking sufficiently many factor vectors.
Tensor products at distinct sites remain faithful by the product trace.
Different shift exponents give orthogonal subspaces in \(L^2(M,\tau)\), by the group basis.
These facts prove faithfulness on \(\mathbb CH\).

A word with nonzero total shift has zero trace.
When the total shift is zero, move the shifts to the end and separate the resulting lamp words by site.
At length at most \(R\), all nonzero powers of \(u\) in the reduced lamp words have exponent of absolute value less than \(m\), so their traces vanish.
The same holds for every nonzero power of \(v\).
Freeness gives zero trace for each nontrivial reduced lamp word, and the product trace gives exactly the canonical identity test for the original word.
The longer word \(s^m\) satisfies \(\tau(\rho(s^m))=1/2\).

Put \(x:=1-u^m\) and \(\pi:=\pi_{\ker x}\).
Then \(\tau(\pi)=1/2\) and \(v\) is a Haar unitary free from \(\pi\).
The [Gram formula in C389](Yin_C_A0389_v1.md#one-actual-affiliated-inverse-recovers-the-missing-atom) gives
\[
       C:=xx^*+vxx^*v^*,\qquad
                   \pi=1-x^* C^{-1}x .                              \tag{7}
\]
Indeed \(C\) is injective since \(\pi\wedge v\pi v^*=0\), using normality of \(x\).
The row \([x,vx]\) has rank one, so its kernel projection has trace one.
It dominates \(\operatorname{diag}(\pi,\pi)\) of the same trace and hence equals it.
The upper left entry of the row kernel projection is the right side of (7).
Thus this projection has a selfadjoint lift over \(\mathbb Q\) given by the same formula with \(u\) replaced by \(s\) and the inverse taken formally.
Here the expression for the lift itself uses \(v\).
Its image lies in \(W^*(u)\), so freeness used in (5) still holds, and different sites still commute.

### Integral ranks in the approximating representations

To check integrality on \(K_0(B)\) we approximate just the unitary \(u\) in each lamp.
Choose \(\lambda\in\mathbb T\) such that \(-\lambda\) is not one of the indicated roots.
The inverse Cayley transform writes
\[
                   g=\lambda(1+ih)(1-ih)^{-1}
\]
almost everywhere for a finite real measurable function \(h\), since \(g=-\lambda\) on a null set.
Approximate the truncation of \(h\) to \([-j,j]\) within \(1/j\) in \(L^2(m_{\mathbb T})\) by a real-valued trigonometric polynomial \(h_j\), using the Fourier basis.
Then \(h_j\rightarrow h\) in measure.
The unitaries
\[
          u_j:=\lambda(1+ih_j(c))(1-ih_j(c))^{-1}
\]
converge to \(u\) in \(L^2\) by continuity of the transform and boundedness of its values.
Each lies in the actual complex division closure of the ambient group ring, since \(1-ih_j(c)\) has bounded inverse.

Use \(H_j:=H\) and replace \(u\) by \(u_j\) in \(\rho\), keeping \(v\) and the shift.
This gives representations \(\rho_j\) since distinct lamp sites commute as before.
Telescoping products of unitaries shows convergence in \(L^2\) on all words and hence convergence of the traces.
The ambient group \(F(c,v)\wr\mathbb Z\) is locally indicable.
A finitely generated subgroup with nonzero shift image maps onto an infinite cyclic group.
A nontrivial subgroup inside the base has a nontrivial image \(K\) in some free group factor.
To see that \(K\) maps onto \(\mathbb Z\), take the graph with vertices \(Kg\) and labeled edges \(Kg\rightarrow Kgc\) and \(Kg\rightarrow Kgv\), retaining loops and parallel edges.
A reduced word in \(K\) other than the identity gives a nonempty closed path without backtracking, so there is a simple cycle.
The signed traversal count of one edge of this cycle on closed paths based at \(K\) defines a homomorphism from \(K\) to \(\mathbb Z\), since cancellations preserve the count.
Going to the cycle, traversing it once and returning along the original path realizes a generator.
Thus the ambient complex division closure is a division ring by [Jaikin-Zapirain and López-Álvarez, Corollary 6.2](../audits/literature/JZLA20/Yin_U001.md#atiyah-proof).
Every represented matrix at stage \(j\) has entries in that division ring, so row and column elimination gives integral actual rank.
This works for both ground fields, even though the approximating unitaries use complex constants.
The three conditions for (4) hold.
It follows that all actual ranks on \(K_0(B)\) are integral, and the arguments for (1) and the three rank losses apply.

## Scope of the obstruction

The [formal localization comparison of C424](Yin_C_A0424_v1.md#universal-matrix-localization) studies the cokernel from the original ring to a formal localization.
Here the relevant map starts at the localization and imposes one further relation, before evaluation in \(D\).
Excluding (1) for the canonical representation under \(\mathsf A_{\rm fp}\) would suffice for \(\mathsf A\).
Part 3 rules out a general exclusion based on faithfulness, agreement on any prescribed finite ball and integrality on formal projectives alone.
The example changes the trace and its witnessing words depend on the prescribed radius.

For [A0003](../tasks/Yin_T_A0003_v3.md#contract), the [unrestricted equation](Yin_C_A0131_v1.md#which-rationality-is-detected) concerns passage from the actual complex division closure to the actual regular closure.
Here \(\pi\) already belongs to the actual rational-coefficient division closure.
It fails to lift as an idempotent to \(B\), even at the level of its projective class.
This is a different lifting problem from [lifting to a power series in C147](Yin_C_A0147_v1.md#statement).
Under the hypotheses of part 2, [C447](Yin_C_A0447_v1.md#statement) separately forces failure of complete deletion on some torsion-free group.
The obstruction (1) alone gives no witness outside the actual division closure on \(W\).

## Current assessment

[Selected decision](#decision-reviewed-dyadic-classes)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-16T11:40 |
| status | open |
| reason | The proposed argument for the principal relation, its projective classes, the three rank losses and the comparison representation awaits review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Evaluation, formal projective ranks, the conditional obstruction, lifts for powers of the ideal, marked rank losses and the faithful noncanonical example. |
| argument | [Argument](#argument) | All three parts, including both ground fields, rank comparison, the single relation, the compatible matrix units and the approximating representations. |
| dependency | [C1 v2](Yin_C_A0001_v2.md#actual-realizations-and-affiliated-domains) | Rank calculus and invertibility of injective square matrices in the finite tracial affiliated algebra. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) | Right affiliated column images and supports in the rank map. |
| dependency | [C131 v2](Yin_C_A0131_v2.md#linear-pencils-for-scalar-rational-operations) | Gram elimination for the actual scalar division closure over both fields. |
| dependency | [C413](Yin_C_A0413_v1.md#a-dominating-integer-rank) | Recursive torsion-free approximants, their embedding in a finitely presented torsion-free group and the comparison by moments. |
| dependency | [C158 v3](Yin_C_A0158_v3.md#subgroup-and-cyclic-coordinates) | Preservation of canonical ranks and affiliated inverses under subgroup inclusion. |
| dependency | [Division criterion](../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) | Lück and Linnell, Theorem 2.3(3), for the vanishing of the cokernels under complex strong Atiyah. |
| dependency | [C248 v2](Yin_C_A0248_v2.md#exact-projections-and-matrix-units) | A projection of trace one half over the rational-coefficient division closure from arbitrary complex failure in the torsion-free class. |
| dependency | [C389](Yin_C_A0389_v1.md#freeness-of-the-two-kernel-projections) | Zero meet for free half projections, including those used to invert the off-diagonal sum. |
| dependency | [C389](Yin_C_A0389_v1.md#one-actual-affiliated-inverse-recovers-the-missing-atom) | One Gram inverse for the atom of the indicated power. |
| dependency | [C389](Yin_C_A0389_v1.md#the-abstract-free-group-algebra-nevertheless-embeds-faithfully) | Faithfulness of the Laurent free product in the comparison representation. |
| dependency | [JZLA20](../audits/literature/JZLA20/Yin_U001.md#atiyah-proof) | Corollary 6.2 for the ambient locally indicable wreath product in the comparison example. |
| support | [C424](Yin_C_A0424_v1.md#universal-matrix-localization) | Comparison with the preceding map on projective classes. |
| support | [C131 v1](Yin_C_A0131_v1.md#which-rationality-is-detected) | Scope of the unrestricted commutator equation in A0003. |
| support | [C147](Yin_C_A0147_v1.md#statement) | The separate constant coefficient lifting problem. |
| dependency | [C447](Yin_C_A0447_v1.md#statement) | The separate implication for complete deletion in the discussion of scope. |

### Decision reviewed-dyadic-classes

| Field | Value |
| --- | --- |
| date | 2026-12-16T12:00 |
| status | proved |
| reason | The unit test lifts projective isomorphisms, and approximation gives integral ranks before the relation. Under the stated failure of integrality in marked limits, one relation creates all the displayed dyadic classes. The faithful comparison representation changes the trace beyond each prescribed finite ball. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Evaluation, formal projective ranks, the conditional obstruction, lifts for powers of the ideal, marked rank losses and the faithful noncanonical example. |
| argument | [Argument](#argument) | All three parts, including both ground fields, rank comparison, the single relation, the compatible matrix units and the approximating representations. |
| dependency | [C1 v2](Yin_C_A0001_v2.md#actual-realizations-and-affiliated-domains) | Rank calculus and invertibility of injective square matrices in the finite tracial affiliated algebra. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) | Right affiliated column images and supports in the rank map. |
| dependency | [C131 v2](Yin_C_A0131_v2.md#linear-pencils-for-scalar-rational-operations) | Gram elimination for the actual scalar division closure over both fields. |
| dependency | [C413](Yin_C_A0413_v1.md#a-dominating-integer-rank) | Recursive torsion-free approximants, their embedding in a finitely presented torsion-free group and the comparison by moments. |
| dependency | [C158 v3](Yin_C_A0158_v3.md#subgroup-and-cyclic-coordinates) | Preservation of canonical ranks and affiliated inverses under subgroup inclusion. |
| dependency | [Division criterion](../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) | Lück and Linnell, Theorem 2.3(3), for the vanishing of the cokernels under complex strong Atiyah. |
| dependency | [C248 v2](Yin_C_A0248_v2.md#exact-projections-and-matrix-units) | A projection of trace one half over the rational-coefficient division closure from arbitrary complex failure in the torsion-free class. |
| dependency | [C389](Yin_C_A0389_v1.md#freeness-of-the-two-kernel-projections) | Zero meet for free half projections, including those used to invert the off-diagonal sum. |
| dependency | [C389](Yin_C_A0389_v1.md#one-actual-affiliated-inverse-recovers-the-missing-atom) | One Gram inverse for the atom of the indicated power. |
| dependency | [C389](Yin_C_A0389_v1.md#the-abstract-free-group-algebra-nevertheless-embeds-faithfully) | Faithfulness of the Laurent free product in the comparison representation. |
| dependency | [JZLA20](../audits/literature/JZLA20/Yin_U001.md#atiyah-proof) | Corollary 6.2 for the ambient locally indicable wreath product in the comparison example. |
| support | [C424](Yin_C_A0424_v1.md#universal-matrix-localization) | Comparison with the preceding map on projective classes. |
| support | [C131 v1](Yin_C_A0131_v1.md#which-rationality-is-detected) | Scope of the unrestricted commutator equation in A0003. |
| support | [C147](Yin_C_A0147_v1.md#statement) | The separate constant coefficient lifting problem. |
| dependency | [C447](Yin_C_A0447_v1.md#statement) | The separate implication for complete deletion in the discussion of scope. |
| review | [R724](../audits/reviews/Yin_R_A0724_v1.md#single-relation) | Independent review of the three assertions, the exact class maps, marked losses and the scope of the comparison trace. |
