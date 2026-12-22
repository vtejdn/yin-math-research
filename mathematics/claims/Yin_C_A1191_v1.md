---
author: Yin
---
# A valuation at a loss of rank

Suppose logarithmic singular values of every scalar rational expression have bounded mean deviation, allowing the center to move.
If ranks fail to converge, a nonzero part of a matrix can disappear at zero.
We show that this can happen only in whole units of trace.
In particular one need not assume any rank lattice to obtain a division ring in the case of loss.
Both the rates of loss and a tracial law of leading coefficients are then intrinsic to the limiting process, with a choice of representatives for the rates when forming the coefficients.

I developed this argument for Yin on 22 December 2026 UTC for [the uniform determinant problem](../tasks/Yin_T_A0006_v2.md#contract) and [the approximation strategy](../strategies/Yin_S_A0003.md#route).
It uses [bounded transforms of the quadratic points](Yin_C_A1077_v1.md#coordinates-on-the-generators).
Compare [places determined by vertical dimensions](Yin_C_A1121_v1.md#places-and-graph-laws), which start with a division ring and need not have an invariant valuation ring.

## Statement

### Scalar hypothesis

Fix a subfield \(k\subseteq\mathbb C\) closed under conjugation and a family of tuples of the same type in finite von Neumann algebras with faithful normal tracial states.
The entries may be affiliated.
For a family of unbounded tuples we require each generator to be uniformly tight, that is, the supremum of its singular mass above \(u\) tends to zero as \(u\rightarrow\infty\).
All operations use affiliated closures and all matrix traces \(\mathrm t\) sum the diagonal traces.

Allow matrices of fixed finite expressions over \(k\) with arithmetic, blocks, adjoints and relative inverses \(x^\dagger\) taken to be zero off the range closure.
Call these regular expressions.
Use the function
\[
           \ell(s)=\log s\quad(s>0),\qquad \ell(0)=0
\]
and, for a scalar expression \(x\) at a member of the family, write
\[
           m(x)=\tau\ell(|x|),\qquad
           d(x)=\tau|\ell(|x|)-m(x)|.
\]
Assume the following for **each** fixed scalar regular expression.
\[
 \boxed{\quad \ell(|x|)\text{ is integrable at every evaluation},
                          \qquad\sup d(x)<\infty .\quad}              \tag{1}
\]
Equivalently require a uniform bound on the mean absolute deviation from a median of \(\log(1+|x|^2)\) for each such \(x\).
Here and below constants may depend on the expression.
For \(k=\mathbb Q\) and group markings by the regular unitaries, testing just the entries of relative inverses of integral word matrices suffices in either version.

### Two alternatives

Take any sequence in the family and any nonprincipal ultrafilter \(\omega\) on the indices.
Use the tracial limit law of the generators along \(\omega\), defined by the joint moments of their bounded transforms.
Write \(E\) for the ring of scalar regular expressions identified when the rank of their difference tends to zero along \(\omega\).
Its matrix rank is the ultralimit of actual ranks, where rank means the trace of the range projection.
For \(x\) given by one expression write \(x_j\) for its values.
Boundedness along \(\omega\) means a common bound on a set belonging to \(\omega\).

Exactly one of the following occurs.

1. Every \(m(x_j)\) is bounded along \(\omega\).
   The ring \(E\) is the actual regular closure over \(k\) of the limit tuple, by evaluation of the same expressions, with all matrix ranks preserved.
   For every fixed regular matrix both its positive and its omitted-zero negative logarithmic moments are bounded along \(\omega\).

2. Some \(|m(x_j)|\) tends to infinity along \(\omega\).
   The ring \(E\) is a division ring with a nontrivial star invariant valuation
   \[
        v:E^\times\longrightarrow
               \Gamma={}^*\mathbb R/\operatorname{Fin},\qquad
        v(x)=[-m(x_j)],\qquad v(0)=\infty,                          \tag{2}
   \]
   where \({}^*\mathbb R\) is the ordered ultrapower for \(\omega\) and \(\operatorname{Fin}\) its convex subgroup of bounded elements.
   The valuation ring \(O=\{x:v(x)\ge0\}\) contains the generators.
   Its residue division ring embeds by a unital star homomorphism in a finite tracial affiliated algebra, with the residues of the generators realizing the limit law.
   In particular the regular closure of the limiting tuple is a division ring, possibly smaller than the residue ring.

   For any fixed matrix \(M\) of regular expressions with entries in \(O\), write in \(E\)
   \[
          U M V=\operatorname{diag}(a_1,\ldots,a_r,0,\ldots),
               \qquad 0\le v(a_1)\le\cdots\le v(a_r)<\infty ,         \tag{3}
   \]
   with rectangular padding and \(U,V\) invertible over \(O\).
   Such a reduction always exists.
   Then
   \[
      \lim_\omega\operatorname{rk}M_j=r,\qquad
      \operatorname{rk}\bar M=\#\{i:v(a_i)=0\}.                      \tag{4}
   \]
   Here \(\bar M\) is the residue, which agrees with ordinary evaluation in the limit for polynomial matrices.
   For some polynomial matrix the first number is strictly larger than the second.
   For a general regular expression one must distinguish reduction of its value from forming relative inverses after passage to the limit.

In either case, failure of rank convergence to the limiting law for at least one polynomial matrix is equivalent to the second alternative.
In the group case the limit is the marked group obtained by testing words along \(\omega\).
In the second alternative the valuation is zero on every nonzero element of its group algebra over \(k\).
In particular, under (1), at a marked limit with even one nonintegral matrix rank there can be no rank loss, and no unbounded logarithmic moment along that limit for a fixed expression.
This statement concerns the given family only.

### Leading coefficients

In the second alternative choose an additive section \(\sigma:\Gamma\rightarrow{}^*\mathbb R\) of the quotient map.
With one common tracial realization \(L^0(\mathcal M)\), the graded ring
\[
           \operatorname{gr}_v E
           =\bigoplus_{\gamma\in\Gamma}
              \{x:v(x)\ge\gamma\}/\{x:v(x)>\gamma\}
\]
embeds as a graded star ring in the group ring \(L^0(\mathcal M)[\Gamma]\), with commuting monomials fixed by the involution.
The coefficient of a nonzero class of degree \(\gamma\) represented by \(x\) is given by the joint limit law of
\[
                         \exp(\sigma(\gamma)_j)\,x_j .               \tag{5}
\]
It is invertible in the affiliated algebra and has integrable absolute logarithm.
This includes the residue representation in degree zero.
Only the joint tracial law is specified by the construction.

## Argument

### Testing scalar expressions

For a real law, finiteness of the first absolute moment about any real center gives integrability.
The mean gives at most twice the minimum absolute deviation, which is attained at any median by integrating the masses on the two sides.
The map \(a\mapsto 2a^+\) is Lipschitz and
\[
           0\le \log(1+s^2)-2\ell(s)^+\le\log 2\qquad(s\ge0).
\]
In the opposite direction
\[
   \ell(s)=\tfrac12\big(\log(1+s^2)-\log(1+(s^\dagger)^2)\big)
\]
where \(s^\dagger=1/s\) for \(s>0\) and \(0^\dagger=0\).
The second law on the right is the one for the relative inverse, by polar decomposition.
Both can be put on the original singular variable.
Taking the difference of the two centers thus works for (1).

In fact **any** regular matrix is a submatrix of the relative inverse of a polynomial matrix, uniformly over evaluations.
Use the [finite graph system](Yin_C_A0516_v1.md#a-single-graph-for-both-tails) on affiliated right columns, which uses only algebraic equations.
For a map \(X\) it gives a polynomial matrix \(D\) with solution coordinates \(a,b\) projecting its kernel exactly onto \(b=Xa\).
For a matrix inverse step \(w=Y^\dagger z\) the equations are \(w=Y^*q,\ Y^*(Yw-z)=0\), using the previously constructed systems for each application of \(Y,Y^*\).
Auxiliary coordinates are separate and need not be unique.
The construction uses only the relative inverse identities, so works for unbounded variables too.
With \(J_a,J_b\) the coordinate selectors put
\[
                 H=\binom{J_a}{D},\qquad
                 X=J_b H^\dagger\binom{I}{0}.                       \tag{6}
\]
Indeed every indicated right hand side is in the image of \(H\), so its relative inverse gives a solution, with prescribed \(b\).
For rational group words one clears denominators in \(D\) only.
This proves the assertion about the test list.

The same systems express the rank of \(X\) as
\[
                  \operatorname{rk}\binom{D}{J_b}
                          -\operatorname{rk}D .                     \tag{7}
\]
The right side is the dimension of the image of \(\ker D\) in its \(b\) coordinates.
Additivity here follows by restricting a map to a projection module and applying polar decomposition to the map precomposed with that projection.
Taking a finite intersection of subspaces of given codimensions therefore costs at most their sum.
We use this dimension inequality throughout.

### Taking limits

Sum and product inequalities for matrix ranks show that equality modulo rank tending to zero defines a star ring with the asserted matrix rank.
A rectangular relative inverse passes to the quotient by its four defining equations, since equality of matrices there is entrywise.
These equations give uniqueness in any star ring where a solution exists.
Indeed the two selfadjoint image idempotents must fix each other on the left, so are equal by adjunction, and likewise for the initial idempotents.
Multiplying once more gives equality of the inverses.

We will use several families of coordinates on the same sequence of tracial spaces.
Suppose each coordinate \(Y_j\) is tight along \(\omega\), meaning
\[
                  \lim_{u\rightarrow\infty}
                       \lim_\omega\tau_j\mathbf1_{(u,\infty)}(|Y_j|)=0.
\]
Take the ultralimits of all joint moments of their bounded transforms.
By [C1077](Yin_C_A1077_v1.md#decision-reviewed-bounded-transforms) this gives a common affiliated realization.
Indeed tightness excludes mass at \(1\) for the absolute values of the limiting contractions, by continuous cutoffs there.
For every polynomial matrix in these coordinates its singular laws converge weakly along \(\omega\) to the realized law.
One can add the polynomial as a coordinate using continuity of polynomial substitution in the topology of quadratic observations, since the substituted tests are again tests.
Then use the bounded transform and the inverse continuous change of singular variable off the endpoint of zero mass.
In particular equations holding up to errors tending to zero in measure hold exactly in this realization.
This includes errors of rank tending to zero.

For a matrix \(Y\) with \(h>0\) entries,
\[
     \mathrm t\mathbf1_{(s,\infty)}(|Y|)
      \le\sum_{a,b}\tau\mathbf1_{(s/h,\infty)}(|Y_{ab}|).            \tag{8}
\]
Intersect the low subspaces in each input coordinate and take their direct sum.
On it the matrix norm is at most \(s\) by addition.
Intersecting with the high subspace on the left gives zero, proving the bound.
These arguments for affiliated operators use bounded restrictions to the indicated low spaces.
For an upper-tail comparison by a lower bound on an unbounded operator one may first cut the high subspace at a finite upper threshold and let this threshold increase.

If all centers are bounded along \(\omega\), (1) gives bounded absolute logarithmic moments for every scalar there.
Integrate (8) for \(s>1\) against \(ds/s\), with cost at most \(h\log h\) in addition to the entry moments.
Apply the result also to \(Y^\dagger\) to control the negative moment on the support of \(Y\).
All regular coordinates are tight.
In their common realization all the regular operations agree with those on the limiting tuple, by the algebraic identities just discussed.
The positive singular mass in \((0,e^{-T}]\) is \(O(1/T)\) along \(\omega\) for every fixed matrix.
Weak convergence and continuous cutoffs at zero therefore give rank convergence, as required in the first alternative.

### Consequences of a moving center

In the other case fix an expression \(y\) with \(M_j=m(y_j)\rightarrow+\infty\) along \(\omega\), using \(y^\dagger\) if necessary.
For any scalar expression \(z\) the convention at zero gives
\[
          (1-\operatorname{rk}z_j)|m(z_j)|\le d(z_j).               \tag{9}
\]
Thus \(y\) has rank one in \(E\).
In fact the following estimate holds for every scalar projection expression \(p\) of limiting trace less than one.
\[
                        M_j\,\tau_j(p_j)=O_\omega(1).                \tag{10}
\]
Here \(O_\omega(1)\) means bounded along \(\omega\).
By (9) the centers for \(yp\) are bounded and hence so are its positive logarithmic moments.
For \(0\le t\le M_j\) intersect the range of \(p_j\) with the high space of \(|y_j|\) above \(e^t\).
On this intersection \(y_j p_j\) has the same lower bound, giving
\[
   \tau_j(p_j)\le
      \tau_j\mathbf1_{(e^t,\infty)}(|y_jp_j|)
       +\tau_j\mathbf1_{[0,e^t]}(|y_j|).
\]
Integrating to \(M_j\) costs at most the positive moment of \(y_jp_j\) plus \(d(y_j)\), counting the zero atom with cost \(M_j\).
This proves (10).

Apply (10) to the support of any scalar of limiting rank less than one.
That rank must be zero.
Every nonzero element of \(E\) consequently has a two-sided inverse supplied by its relative inverse.
Its matrix rank is the ordinary division ring rank by reduction and normalization.
For later use, (10) holds with **any** scalar center in absolute value in place of \(M_j\), allowing bounded centers and using relative inverses for negative centers.

For \(x\ne0\) the scaled variables \(e^{-m(x_j)}x_j\) and their relative inverses are tight along \(\omega\), and their singular mass near zero tends uniformly to zero in the limit.
Indeed outside the zero atom the mass at logarithmic distance greater than \(T\) from the center is bounded by \(d(x_j)/T\), and the zero mass tends to zero.
Two representatives of the same nonzero \(x\) have centers differing by \(O_\omega(1)\).
Otherwise, on an \(\omega\)-large set their singular values on subspaces of trace above \(3/4\) would lie in disjoint, strictly ordered positive intervals, by the preceding estimate.
Their intersection with the kernel of the difference has positive trace, a contradiction.

For two such scaled variables their product stays tight and bounded away from zero in measure.
For clarity choose a common interval \([c,C]\subset(0,\infty)\) whose two good spaces have codimension at most \(\epsilon\) each.
On the good space of the right factor impose that its image belongs to the good space of the left factor, losing at most another \(\epsilon\) by the dimension of the discarded target.
On this intersection the product has upper bound \(C^2\) and lower bound \(c^2\) on norms of unit vectors.
Intersecting with the good space for the scaled product expression shows that
\[
                m((xy)_j)=m(x_j)+m(y_j)+O_\omega(1).
\]
Using just upper bounds for the sum on a common good space and the lower bound for the scaled sum when \(x+y\ne0\) gives
\[
                m((x+y)_j)\le\max(m(x_j),m(y_j))+O_\omega(1).
\]
The involution preserves the center.
These facts prove (2), and tightness excludes a negative valuation for a generator.

### Realizing the residue and the other degrees

An additive section exists by choosing a complement over \(\mathbb Q\) to the subspace of bounded elements.
Use representatives in real sequences for its values.
Additivity for any fixed pair holds on an \(\omega\)-large set.
For all \(x\) of value at least \(\gamma\), the coordinates (5) are tight along \(\omega\).
For a strictly larger value they tend to zero in measure, by (1) when \(x\ne0\) in \(E\) and by rank when \(x=0\).
For equality of values we estimate the shifted logarithm on the nonzero part.
There it is
\[
          \ell(|x_j|)-m(x_j)+\big(m(x_j)+\sigma(\gamma)_j\big),
\]
with the parentheses bounded along \(\omega\).
Its absolute integral there is uniformly bounded along \(\omega\).
The zero mass tends to zero.
Thus in the limiting realization the absolute value has zero kernel and integrable absolute logarithm.
Indeed the mass near zero is controlled as before, and one passes first to bounded continuous truncations of the absolute logarithm, constant at the truncation level near zero.
The discrepancy from the convention at the zero atom tends to zero for each fixed truncation.

Taking all these coordinates together gives the asserted leading coefficients.
Sums at a common degree, products with the degrees added and adjoints satisfy the corresponding identities in their joint law, by additivity of the section and the limiting argument above.
Here the identities can be checked on the actual expressions before identifying representatives, since any discrepancy of rank tending to zero still has this property after rescaling.
The maps therefore descend to the indicated quotients and are injective there by the zero-kernel assertion.
Taking formal monomials separates the degrees.
The coefficient law in degree zero gives the stated representation of the residue with the original generator law.
The residue is a division ring because the elements of value zero have their inverses in \(O\).

### Which ranks are lost

A matrix over \(E\) can be reduced by taking an entry of smallest value as pivot.
After permutations eliminate its column and row by transvections with coefficients of nonnegative value.
The entries remaining have value at least that of the pivot, by the valuation inequality and the order of multiplication in elimination.
Iteration gives (3), even with negative initial values if the input is outside \(O\).
For a matrix over \(O\), reducing the two invertible multipliers and the diagonal form modulo strictly positive values proves (4).

The division subring generated by the tuple over \(k\) in \(E\) contains all its regular expressions.
Indeed for matrices \(Z\) in \(E\) one has \(\operatorname{rk}Z^*Z=\operatorname{rk}Z\) by passage to the rank limit.
For a matrix over the subring write \(Z=AB\) with \(A\) of full column rank and \(B\) of full row rank, by elimination over that division subring.
Their ranks remain full over \(E\) and thus the Gram matrices are invertible, also over the subring by elimination.
The relative inverse
\[
                   B^*(BB^*)^{-1}(A^*A)^{-1}A^*
\]
lies in it, with the zero case immediate.
The involution preserves the generated division subring because we include the adjoints among the generators.
The same reasoning applies to the residue inside the affiliated realization, using the zero-kernel property of full columns with a left inverse.
In particular the regular closure of the limiting tuple is a division ring.

If no polynomial rank were lost, (7) would give equality of ranks for the evaluations of **all** regular expressions in \(E\) and on the limiting tuple, using the same syntax.
Every element of \(E\) is obtained from generators and their adjoints by scalar arithmetic and inversions of nonzero elements, as just proved.
Inductively each such expression lies in \(O\) and its residue agrees with ordinary evaluation on the limit.
For an inversion step the operand has nonzero residue by the asserted rank equality applied to the preceding expression, writing scalar inversions as relative inverses.
Hence its inverse is in \(O\) too.
This gives \(E=O\), contrary to the nontrivial valuation.
This proves the claimed loss for a polynomial matrix.

Finally, joint moments of marked regular unitaries are the tests for trivial words.
The ultralimit is exactly the law of the regular unitaries for the quotient of the free group by the words trivial along \(\omega\).
Its group algebra embeds in \(E\) by the marked elements, since word relations hold there and the residue of any nonzero group-ring element acts nontrivially in the limit.
The last assertion follows by applying it to the identity vector.
Its valuation is therefore zero.
If a sequence approaching such a marked group were to have an unbounded logarithmic moment, one could take a subsequence along which the moment tends to infinity and apply the two alternatives.
A rank bounded away from its limiting value is treated in the same way.

## Current assessment

[Selected decision](#decision-reviewed-valuation-at-rank-loss)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T01:10 |
| status | open |
| reason | I submit the dichotomy, including the absence of a lattice hypothesis, the graded realization and the criterion detecting nontrivial values by polynomial matrices. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Scalar tests, the two alternatives, loss of rank and leading coefficients. |
| argument | [Argument](#argument) | Projection estimate, valuation, joint law after scaling and reduction of matrices. |
| dependency | [C1077](Yin_C_A1077_v1.md#decision-reviewed-bounded-transforms) | Joint limits of tight variables with convergence of polynomial singular laws by bounded transforms. |
| dependency | [C516](Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | Finite systems for graphs, with the selection of entries and rank calculation given here. |

### Decision reviewed-valuation-at-rank-loss

| Field | Value |
| --- | --- |
| date | 2026-12-22T01:15 |
| status | proved |
| reason | The projection estimate forces every limiting scalar rank to be zero or one in the presence of drift. The bounded transforms give the graded representation, and the graph systems detect a loss on polynomial matrices. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Scalar tests, the two alternatives, loss of rank and leading coefficients. |
| argument | [Argument](#argument) | Projection estimate, valuation, joint law after scaling and reduction of matrices. |
| dependency | [C1077](Yin_C_A1077_v1.md#decision-reviewed-bounded-transforms) | Joint limits of tight variables with convergence of polynomial singular laws by bounded transforms. |
| dependency | [C516](Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | Finite systems for graphs, with the selection of entries and rank calculation given here. |
| review | [R1142](../audits/reviews/Yin_R_A1142_v1.md#finding) | Both alternatives, the projection bound, graded realization and tests on polynomial matrices, with C1077 and C516. |
