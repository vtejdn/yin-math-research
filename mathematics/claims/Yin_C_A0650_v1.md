---
author: Yin
---

# The rank condition on tensor powers and multiplicative Sylvester ranks

A delegated researcher and the main researcher for Yin developed this argument on 15 December 2026 UTC for [A0008](../tasks/Yin_T_A0008_v2.md#contract) and [S37](../strategies/Yin_S_A0037.md#direct-powers-before-the-finite-attachments).
The question was whether stable finiteness of every finite direct power gives rank information beyond the augmentation.
The delegate obtained the estimate for a projective module mapping onto a two-sided ideal, the comparison by tensor layers and the extension of a family of projective states.
Both researchers considered conditioning on the early tensor coordinates.
The main researcher supplied the example explaining the need for complements, and the argument with compactness for arbitrary cardinalities.

## Statement

Let \(R\ne0\) be an associative unital algebra over a field \(k\) and put \(A_n=R^{\otimes_k n}\) for \(n\ge1\).
No assumption on cardinality is needed.
The rank condition on \(A\) excludes a factorization \(I_a=UV\) through \(b<a\) columns with \(U,V\) over \(A\).
Stable finiteness means that in every square size \(UV=I\) implies \(VU=I\).
It implies the rank condition by padding a shorter factorization with zeros.

Use the Grothendieck group \(K_0(A)\) of finitely generated projective right modules with addition by direct sum.
A state is an additive real function on this group, nonnegative on actual projective classes and equal to one on the class of \(A\).
For a matrix idempotent take the image on columns.
Write \(\boxtimes\) for the external tensor product over \(k\) on modules and for the corresponding Kronecker product on rectangular matrices in disjoint tensor coordinates.
A family of states \(\rho_n\) is symmetric if it is invariant under permutations of tensor coordinates.
It is consistent if adjoining unit coordinates preserves values, using a free module of rank one on each added factor.
It is multiplicative if
\[
           \rho_{b+r}(P\boxtimes Q)=\rho_b(P)\rho_r(Q)
        \quad(P\text{ over }A_b,\ Q\text{ over }A_r).
\]

A Sylvester matrix rank takes nonnegative real values on finite rectangular matrices.
It vanishes at zero, gives the scalar identity value one, is additive on block direct sums, is bounded on products by the smaller rank of the two factors, and on an upper block triangular matrix is at least the sum of the two diagonal ranks.
The two diagonal blocks may be rectangular.
For a family of such ranks use the same meanings of symmetry and consistency, and require multiplicativity in the form
\[
                 r_{n+m}(X\boxtimes Y)=r_n(X)r_m(Y)                    \tag{11}
\]
for **all** rectangular matrices over the two indicated powers.

1. The rank condition on every \(A_n\) is equivalent to the existence of a consistent symmetric family of Sylvester matrix ranks satisfying (11).
2. Every given consistent symmetric multiplicative family of states on \(K_0(A_n)\) extends to such a family of ranks, with exactly the prescribed values on every matrix idempotent.
3. If all \(A_n\) are stably finite, let \(I\) be a nonzero two-sided ideal of \(R\) and \(E\) a finitely generated projective right module with \(E=EI\) admitting a surjection \(E\to I\).
   The ranks can be chosen so that the value of an idempotent presenting \(E\) is at least one.
   The choice concerns one specified \(I,E\).

The numbers (3), (4) and (11)–(14) identify the stages also used in the group application.
The conclusion under the tensor hypotheses addresses the simultaneous form of [Hung and Li, Questions 3.4 and 3.5](../literature/pdf/HL23--arxiv-v4.pdf#page=9).
We do not deduce existence from the hypothesis on \(R\) alone, or faithfulness of the rank on \(R\).

## Argument

### Choice and compactness

We use [Zorn's lemma](../literature/pdf/Hun74.pdf#page=39) in the form that a nonempty partially ordered set in which every chain has an upper bound has a maximal element.
In applying the product compactness argument, as in [BHV08, proof of Lemma 1.4.1](../literature/pdf/BHV08--draft-2007.pdf#page=52), all real coordinates lie in closed bounded intervals.
For clarity, any family of closed conditions with the finite intersection property extends to an ultrafilter on the product containing their solution sets.
Indeed close the finite intersections upwards and take a maximal proper filter by unions of chains.
If neither a set nor its complement belongs to this filter, adjoining the set must destroy properness, which would place its complement in the filter.
Each coordinate thus has a limit, by bisecting the corresponding interval and choosing a closed half whose inverse image is in the ultrafilter at every step.
Finite intersections of coordinate neighborhoods then give convergence in the product and every closed condition holds at the limit.
We also use cluster points of sequences in these products by imposing the closures of all tails.
In particular, equations or closed inequalities valid eventually pass to every such cluster point.

In a nonempty compact convex set of such families one can maximize a chosen coordinate and take an extreme point attaining that maximum.
The maximizers form a nonempty compact face.
Among its nonempty compact faces take one minimal by inclusion, using compactness on chains and Zorn's lemma.
If two points in it differ, maximizing a separating coordinate gives a proper smaller face.
Thus the minimal face is a singleton, an extreme point of the original set.
This argument applies also to the value on any fixed idempotent.

### A state with a lower bound

Let \(A\ne0\) be a unital stably finite algebra and \(I\triangleleft A\) a nonzero two-sided ideal.
Suppose that a projective \(E\) which is a direct summand of \(A^d\) satisfies \(E=EI\) and admits a right module surjection \(E\to I\).
Then there exists a state \(\varphi\) with
\[
                              \varphi(E)\ge1.                               \tag{3}
\]

Write \(u=[A]\), \(x=[E]\) in \(K_0(A)\) with the cone of actual projective classes.
An inequality \(ax\le bu\) for integers \(a>b\ge0\) would give a split inclusion
\[
               E^{\oplus a}\oplus A^t \longrightarrow A^{b+t}
\]
for some \(t\ge0\).
Indeed the inequality is equality after adding a projective complement on the left and a common stabilizing projective on both sides by the group completion definition.
A complement to that common module makes the stabilization free.
Using the same \(t\) free summands successively gives split inclusions
\[
             E^{\oplus as}\oplus A^t\longrightarrow A^{bs+t}
                   \qquad (s\ge1).
\]
At each step retain the preceding \(bs\) free summands, applying the first split inclusion to \(a\) new copies of \(E\) and the remaining \(t\) summands.
The image of \(E^{\oplus as}\) lies in \(I^{\oplus(bs+t)}\) since \(E=EI\).
Lift its inclusion through \(E^{\oplus(bs+t)}\twoheadrightarrow I^{\oplus(bs+t)}\) by projectivity.
The lift has a left inverse obtained by composing this surjection with the inclusion into \(A^{bs+t}\) and the original retraction onto \(E^{\oplus as}\).
For \(s\) large this splits more copies of \(E\) into fewer.
It is impossible since \(E\ne0\) and after adjoining a complement to the smaller module this would realize a finite free module as a proper summand of itself.
Projection to such a summand and an isomorphism onto it yield a one-sided inverse failure.

For clarity, we give the state extension step.
Use \(V=K_0(A)\otimes_{\mathbb Z}\mathbb Q\) with cone of nonnegative rational multiples of actual projective classes.
Every vector lies between \(-ru\) and \(ru\) for some positive integer \(r\), since each projective is a summand of a finite free module.
No negative multiple of \(u\) belongs to this cone, by the same stable finiteness argument after clearing denominators and any torsion.
Likewise
\[
                 \alpha=\inf\{c\in\mathbb Q:x\le cu\}\in[1,d].
\]
Indeed a rational bound below one would give the excluded integer inequality after multiplying also by the order of the possible torsion difference.
On the span of \(u,x\) prescribe values \(1,\alpha\).
This is well defined and positive since every lower bound \(c u\le x\) gives \(c\le\alpha\), and every upper bound gives the reverse inequality.
To extend a positive rational-linear functional \(\varphi\) on a subspace \(W\) containing \(u\) to one more independent vector \(z\), take any real value between
\[
      \sup_{w\in W,\ w\le z}\varphi(w)
           \quad\text{and}\quad
      \inf_{w\in W,\ z\le w}\varphi(w).
\]
These bounds are finite and ordered by the order unit and positivity.
Dividing by the nonzero coefficient of \(z\) in each order constraint proves positivity of the extension.
Take a maximal extension by unions of chains and Zorn's lemma.
The preceding interval shows it is defined everywhere, proving (3).

### Simultaneous multiplicativity

Let \(R\) now be any unital algebra over a field \(k\), with all \(A_n=R^{\otimes_k n}\) stably finite.
Suppose \(I,E,d\) satisfy the preceding hypotheses over \(R\).
The ideal \(I^{\otimes_k n}\subset A_n\) is nonzero and \(E^{\boxtimes n}\) is a summand of \(A_n^{d^n}\).
The tensor powers preserve the surjection and \(E=EI\).
Thus (3) gives a state \(\varphi_n\) on \(K_0(A_n)\) with \(\varphi_n(E^{\boxtimes n})\ge1\).
Average over coordinate permutations, which preserve the indicated class.

For \(0\le j\le n\) set
\[
      a_j=\varphi_n(E^{\boxtimes j}\boxtimes R^{\boxtimes(n-j)}).
\]
We have \(a_0=1,\ a_n\ge1,\ a_{j+1}\le d a_j\), so all are positive.
For \(n\ge 2\) take \(h=\lfloor\sqrt n\rfloor\).
Since \(a_{n-h}\ge d^{-h}\), some \(0\le j<n-h\) satisfies
\[
                     a_{j+1}/a_j\ge d^{-h/(n-h)}.
\]
For \(1\le r\le n-j\) the formula
\[
    \rho^{(n)}_r(P)
       =a_j^{-1}\varphi_n(E^{\boxtimes j}\boxtimes P
                            \boxtimes R^{\boxtimes(n-j-r)})
\]
defines consistent permutation invariant states, and \(\rho^{(n)}_1(E)\ge d^{-h/(n-h)}\).
Each fixed matrix idempotent of size \(l\) has value in \([0,l]\).
Taking a cluster point over all idempotents in all powers, padding the not yet defined coordinates by zero, therefore gives a consistent symmetric family of states with \(\rho_1(E)\ge1\).
All identities of additivity and isomorphism invariance pass to these pointwise limits.

The set of all consistent symmetric families without the lower bound is compact and convex by the closed state constraints.
Take an extreme point \(\rho\) maximizing \(\rho_1(E)\) as above.

For a summand \(P\) of \(A_b^l\) with \(\rho_b(P)>0\), conditioning on \(P\) gives another such family
\[
                    Q\longmapsto
            \rho_{b+r}(P\boxtimes Q)/\rho_b(P)
                  \quad (Q\text{ over }A_r).
\]
Conditioning on the complementary summand, when its value is positive, gives the other term in a convex decomposition of \(\rho\) with coefficients \(\rho_b(P)/l\) and \(1-\rho_b(P)/l\).
This follows from additivity, symmetry and consistency.
A summand \(P\) of value zero has \(\rho_{b+r}(P\boxtimes Q)=0\), since \(Q\) is a summand of a finite free module.
The same reasoning applies to a complement of value zero.
The choice of \(\rho\) consequently gives
\[
           \rho_{b+r}(P\boxtimes Q)=\rho_b(P)\rho_r(Q)                     \tag{4}
\]
for arbitrary projectives on the two blocks, while retaining \(\rho_1(E)\ge1\).
Taking \(E=R\), \(I=R\) always gives a family.
The extra lower bound will allow one to require detection of a specified ideal in applications.

### The matrix comparison

Now fix any family satisfying (4), without assuming stable finiteness or any lower bound at a prescribed module.

Use the [matrix Malcolmson preorder of Hung and Li, Definition 3.1](../literature/pdf/HL23--arxiv-v4.pdf#page=8).
For finite rectangular matrices over the same ring, \(X\preceq Y\) means a finite chain of the two steps
\[
       X=UYV
       \qquad\text{or}\qquad
       X=\begin{pmatrix} C&0\\0&D\end{pmatrix},
       \quad Y=\begin{pmatrix}C&Z\\0&D\end{pmatrix}.
\]
Order the equivalence classes for mutual comparison by this preorder, and add by block direct sum.
Appending a fixed direct summand preserves each step, using row and column permutations when needed.
The zero matrix gives the least class, and a matrix with \(l\) columns is bounded by the identity of size \(l\).
A nonnegative additive monotone function equal to one on the scalar identity is exactly a Sylvester matrix rank.
Indeed these are the normalization, product, block sum and block triangular axioms.
Conversely monotonicity on the first step follows from the rank bound on products and on the second from the triangular axiom.
Tensoring a step externally with any fixed matrix preserves the comparison, by multiplying on the other tensor factor with matching identities for the first step and regrouping the rows and columns for the second.

If \(X\preceq Y\) via a fixed chain with \(h\) triangular steps over \(A_n\), then for every \(s\ge1\)
\[
     X^{\boxtimes s}=U_s
       \left(\bigoplus_{j=1}^{(s+1)^h}Y^{\boxtimes s}\right)V_s
                \quad\text{over } A_{ns}.                               \tag{12}
\]
For a factorization step take tensor powers of both multipliers.
For a triangular step label the row and column blocks of \(Y^{\boxtimes s}\) by binary words according to the choices of the two diagonal positions in the factors.
A block is zero unless every row bit is at most the corresponding column bit.
Among words of the same weight this allows only equal row and column words.
The submatrix obtained by keeping all row and column words of one weight therefore consists exactly of the diagonal blocks for that weight in \(X^{\boxtimes s}\).
Selecting one weight from each of \(s+1\) copies and reordering rows and columns gives the desired factorization.
Zero-size blocks, if used, may simply be omitted.
Composition of two such factorizations takes the product of their numbers of copies by taking a direct sum of the second factorization.
This proves (12) with no symmetry assumption on the intermediate matrices.

If \(X=P\) and \(Y=Q\) are idempotents, (12) gives an actual split inclusion of the first image into the direct sum of the other images, by composing \(V_s,U_s\) with the two idempotents.
It follows from (4) that
\[
               \rho_n(P)^s\le (s+1)^h\rho_n(Q)^s.
\]
Taking \(s\)-th roots and letting \(s\) grow proves \(\rho_n(P)\le\rho_n(Q)\), including when the right side is zero.

### Extending through the group completion

Take the Grothendieck group of the additive monoid of matrix classes over \(A_n\).
Use the cone of differences \([Y]-[X]\) for \(X\preceq Y\), which is closed under addition.
In this paragraph brackets denote matrix classes in the group completion.
Its order may be treated as a preorder.
If \([P]\le[Q]\) for two idempotents, some matrix \(Z\), possibly nonprojective, satisfies
\[
                           P\oplus Z\preceq Q\oplus Z.
\]
Indeed write \([Q]-[P]=[Y]-[X]\) with \(X\preceq Y\).
Adding a common matrix \(W\) gives equivalence of \(Q\oplus X\oplus W\) with \(P\oplus Y\oplus W\), so use \(Z=X\oplus W\).
Reusing this \(Z\) successively and then bounding it by \(I_l\) for its column count gives
\[
                    P^{\oplus t}\preceq Q^{\oplus t}\oplus I_l
                               \qquad (t\ge1).
\]
Here one first compares \(P^{\oplus t}\oplus Z\) with \(Q^{\oplus t}\oplus Z\) and then drops the left occurrence of \(Z\).
Both endpoints of the displayed comparison are idempotents.
Apply the previous paragraph at each fixed \(t\) to obtain \(t\rho_n(P)\le t\rho_n(Q)+l\).
Only then divide by \(t\) and let \(t\rightarrow\infty\), proving \(\rho_n(P)\le\rho_n(Q)\).
In particular no bound uniform in \(t\) on the length of a Malcolmson chain was used.

It follows that \(\rho_n\) gives a well-defined positive functional on the subgroup generated by all idempotent classes.
It remains well defined and positive on their rational span in the rationalized group with rational cone.
Indeed each comparison there reduces to an integer comparison of block sums after clearing denominators and multiplying by an integer killing the possible torsion difference.
This span contains the order unit \([1]\).
The interval extension argument of (3) therefore gives a state on the whole group with this restriction.
Composition with the map on matrices gives a Sylvester rank extending \(\rho_n\).

Perform this independently at every \(n\), average each rank over its coordinate permutations and restrict to smaller powers by adjoining unit factors.
The restricted ranks still extend the prescribed projective states by symmetry and consistency of \(\rho\).
The uniform size bounds and a cluster point with unused coordinates padded by zero again give a symmetric consistent family extending \(\rho\) on all powers.
We now need multiplicativity on arbitrary matrices.

### First condition on idempotents

For a family of ranks \(f=(f_n)\) write \(f(X)\) at the degree of \(X\), and write \(XY\) in this subsection and the next for \(X\boxtimes Y\) on disjoint coordinates.
By consistency, padding either factor by additional unit coordinates has no effect on a value, and by symmetry one may permute entire coordinate blocks and reorder the corresponding rows and columns.
The expression \(a=1\oplus X\) always uses the scalar unit over the degree of \(X\).

Among symmetric consistent families of Sylvester ranks extending \(\rho\), take an extreme point \(f\) by the compact face argument above.
For a matrix idempotent \(P\) of size \(d\), conditioning by \(f(PY)/\rho(P)\) for \(\rho(P)>0\) gives another such family.
Indeed tensoring preserves matrix comparisons and direct sums, and (4) ensures the prescribed projective values.
The complementary idempotent \(1-P\) gives the other term in a convex decomposition because
\[
                       f(PY)+f((1-P)Y)=d f(Y).
\]
For this equality the block matrix with first row \(P,1-P\) and second row \(1-P,P\) is its own inverse and conjugates \(\operatorname{diag}(P,1-P)\) to \(\operatorname{diag}(I_d,0)\).
Tensor with \(Y\) and use row and column equivalence.
A term of zero conditioning weight vanishes since \(PY\) is bounded by a finite direct sum of copies of \(P\).
Extremality thus implies
\[
                       f(PY)=\rho(P) f(Y)                                 \tag{13}
\]
for all idempotents \(P\) and arbitrary matrices \(Y\).
Consequently the compact convex family \(\mathcal K\) of symmetric consistent rank extensions satisfying (13) is nonempty.

### Simultaneous eigenvectors

For \(a=1\oplus X\) let
\[
                (T_a f)(Y)=\frac{f(aY)}{f(a)}.
\]
This map preserves \(\mathcal K\) because \(1\le f(a)\), tensoring preserves the rank inequalities, and \(f(aPY)=f(PaY)=\rho(P)f(aY)\).
The maps \(T_a\) commute by symmetry, and all are continuous for pointwise convergence.
No subtraction of the conditioned rank for an arbitrary \(X\) is needed.

Consider any nonempty compact convex subset \(\mathcal L\subseteq\mathcal K\) invariant under all \(T_a\), and fix one \(a\).
We show that some \(\lambda\ge1\) gives a nonempty compact convex subset of \(\mathcal L\) cut out by
\[
                            f(aY)=\lambda f(Y)\quad\text{for all }Y.        \tag{14}
\]
This subset is again invariant under all \(T_{a'}\), by interchanging \(a,a'\) on disjoint blocks.

Write \(a^j\) for the \(j\)-fold external product and \(a^0\) for one.
Put \(M_j=\max_{f\in\mathcal L}f(a^j)\) and \(\lambda=\inf_{j\ge1} M_j^{1/j}\).
Each \(f(a^j)\ge1\) since \(a\) contains the identity block.
The relation \(f(a^{j+l})=f(a^j)(T_a^j f)(a^l)\) gives \(M_{j+l}\le M_j M_l\), whence \(1\le\lambda\le M_1<\infty\).
For \(t>\lambda\), the series \(\sum_{j\ge0} M_j/t^j\) converges since \(M_s<t^s\) for some \(s\), and grouping by residues modulo \(s\) gives geometric bounds.

We claim that
\[
                 \sup_{f\in\mathcal L}\sum_{j\ge0} f(a^j)/t^j
                       \longrightarrow\infty\quad(t\downarrow\lambda).
\]
Otherwise at \(t=\lambda\) all such sums are bounded by one finite \(C>1\), by taking limits of the partial sums.
For each fixed \(f\), its tail \(D_n=\sum_{j\ge n} f(a^j)/\lambda^j\) then satisfies
\[
        D_n\le C f(a^n)/\lambda^n,\qquad
        D_{n+1}\le(1-1/C)D_n
\]
by applying the sum bound to \(T_a^n f\).
This gives \(M_n/\lambda^n\le C(1-1/C)^n\), contradicting \(M_n\ge\lambda^n\) for large \(n\).

Choose \(t\downarrow\lambda\) and \(f_t\in\mathcal L\) such that \(Z_t=\sum_j f_t(a^j)/t^j\rightarrow\infty\).
Set
\[
           g_t(Y)=Z_t^{-1}\sum_{j\ge0} f_t(a^jY)/t^j .
\]
This belongs to \(\mathcal L\) as the limit of normalized convex combinations of \(T_a^j f_t\) with weights proportional to \(f_t(a^j)/t^j\).
The series converges for each \(Y\) by its column bound times \(Z_t\).
Shifting the summation gives \(g_t(aY)=t g_t(Y)-t f_t(Y)/Z_t\).
Every cluster point along a sequence with these choices belongs to \(\mathcal L\) and satisfies (14), proving the claim.

Take a maximal partial assignment of eigenvalues for the equations (14) with a nonempty common solution set in \(\mathcal K\).
Such an assignment exists by Zorn's lemma since a chain has a consistent union and the corresponding closed solution sets have nonempty intersection by compactness.
Its solution set is compact, convex and invariant under all \(T_{a'}\).
Any missing \(a=1\oplus X\) would admit one more eigenvalue by the preceding argument.
Thus there is a simultaneous solution \(r\).
Taking \(Y=1\) in (14) gives \(\lambda=r(a)\) for each equation.
Since \(r(aY)=r(Y)+r(XY)\) and \(r(a)=1+r(X)\), subtraction of real numbers gives (11).
This proof uses no cancellation in a matrix monoid.

### Why complementation is restricted to idempotents

An example supplied by the main researcher explains the order of the argument.
Here powers of a ring element again mean ordinary products in the same ring.
For \(A=k[x]/(x^2)\), represent both factors of \(A\otimes_k A\) on \(A\) by multiplication and normalize the ordinary matrix rank by two.
The restriction \(f\) to one factor has \(f(1)=1,\ f(x)=1/2\).
Subtracting the rank of the external product with \(x\) on the second factor gives values \(1/2\) at both \(1\) and \(x\), and zero at \(x^2\).
These violate the Sylvester product lower bound \(r(x^2)\ge2r(x)-r(1)\), which follows by comparing the block triangular matrix with diagonal \(x,x\) and upper right block \(1\) to \(\operatorname{diag}(1,-x^2)\) by elementary elimination.
Thus a difference of this kind need not be a positive multiple of a Sylvester rank.
The conditioning in (13) uses genuine idempotent complements, while (14) uses only positive sums.

### The rank condition on every tensor power

For the algebras in the statement the existence of a family as in (11), with no lower bound on a prescribed \(E\), is equivalent to the rank condition on every \(A_n\).
Here the rank condition rules out any factorization \(I_a=UV\) through \(b<a\) columns.
This is the condition in [Hung and Li, Proposition 3.3 and Question 3.4](../literature/pdf/HL23--arxiv-v4.pdf#page=9), since such a factorization gives a generating list of length \(b\) for the free left module of rank \(a\) by using the rows of \(V\), and conversely.
A normalized Sylvester rank rules out the factorization by the product bound.
Conversely the rank condition on \(A_n\) excludes a comparison \(a[A_n]\le b[A_n]\) in its projective group for \(a>b\), since the comparison splits \(A_n^{a+t}\) into \(A_n^{b+t}\) for some \(t\).
Thus the interval extension proof of (3) works on each \(A_n\) with \(E=I=A_n\), since it only needs the exclusion of a negative multiple of the unit class from the rational cone in this case.
The subsequent construction of (4) and (11) applies without change.
In particular this addresses the simultaneous tensor power form of the rank condition question and does not infer a conclusion for a ring from its rank condition alone.

### An alternative proof by extension of semiring homomorphisms

The previous proof of the extension uses the matrix comparisons and choice argument directly.
An alternative after (12) uses [Vra22, published version, Proposition 3, p. 222](../literature/pdf/Vra22--published.pdf#page=14).

Put \(B_n=A_n\rtimes k\mathfrak S_n\), the skew group algebra of the permutation action.
It contains \(A_n\) and units \(u_\pi\) with \(u_\pi a u_\pi^{-1}=\pi(a)\), and is free as a right \(A_n\)-module on these units.
Allow \(B_0=k\) and embed \(B_n\) into larger stages by adjoining trivial coordinates and fixing the added positions.
Use the union \(B_\infty\).
Every finite chain of Malcolmson comparisons over the union is defined over some \(B_N\).

Form the ordered additive monoid of matrix Malcolmson classes over the union.
For multiplication, place the two matrices over disjoint finite blocks of coordinates and use the external Kronecker product there.
Indeed \(B_n\otimes_k B_m\) maps to \(B_{n+m}\) using the two commuting block algebras and the permutations preserving the two blocks.
Changing the placement of either block, after enlarging the stage if necessary, only conjugates all entries of the product by a permutation unit.
This conjugation can be implemented by invertible matrices on the row and column sides.
Unused positions introduced by enlargement do not affect any entry.
To change one representative by a comparison, first include its entire finite witness chain in the first block and place the second matrix on a disjoint block.
External multiplication preserves each comparison as in (12), so the operation is well defined and monotone.
Associativity and commutativity follow by placing all factors on disjoint blocks and, for the interchange, permuting both the coordinate blocks and matrix indices.
For distributivity, place a direct sum over one block and the remaining factor on a disjoint block.
After reordering matrix indices its product is the direct sum of the two products with this same remaining factor.
Each summand has the same class as if its coordinates had been placed independently, because block diagonal row and column operations can perform two different conjugations in a direct sum.
Thus this is a commutative ordered semiring \(S\) with unit \([1]\) and zero \([0]\).
It is important that the permutation conjugations here can be applied separately on different matrix summands.

Consider only those classes represented by idempotents over some \(A_n\).
They form a subsemiring \(P\).
The given projective states define a monotone homomorphism on \(P\).
To verify this, take a comparison between such representatives over \(B_N\), enlarging both to \(A_N\) first.
Apply the right \(A_N\)-linear matrix representation by left multiplication on \(B_N\) to each entry of the entire comparison.
This preserves products and both kinds of steps.
For an endpoint over \(A_N\) the resulting matrix is the direct sum over \(\pi\in\mathfrak S_N\) of the endpoint with entries acted on by \(\pi^{-1}\), since \(a u_\pi=u_\pi\pi^{-1}(a)\).
The two endpoint values are therefore multiplied by exactly \(N!\) by symmetry and consistency, regardless of how many unused positions there are.
The real-valued projective comparison following (12) cancels this common factor.
No division by \(N!\) in \(k\) is involved.
This proves monotonicity and well-definedness, while additivity and multiplicativity follow directly from the hypotheses on the states.

Let \(S'=\{0\}\cup\{1+x:x\in S\}\) and \(P'=\{0\}\cup\{1+x:x\in P\}\).
They are subsemirings by distributivity.
The order on integers is the ordinary one by monotonicity of the projective values.
Every nonzero \(s\in S'\) satisfies \(1\le s\le l\) for some integer \(l\) by the matrix size bound.
Thus \(2\) is power universal in the sense of [Vra22, Definitions 1–2, p. 213](../literature/pdf/Vra22--published.pdf#page=5), and the condition \(1\le rs\le q\) of Proposition 3 holds with \(r=1,\ q=l\) in \(P'\).
Consequently the restriction of the given homomorphism to \(P'\) extends to a monotone semiring homomorphism \(\varphi:S'\to\mathbb R_{\ge0}\).
This use of the published spectral extension theorem accepts it at the stated scope without a full review of its proof.

As in the construction of [Vra22, Lemma 13(ii), p. 223](../literature/pdf/Vra22--published.pdf#page=15), put \(F(x)=\varphi(1+x)-1\).
Then \(F(0)=0,\ F(1)=1\) and \(F\) is nonnegative and monotone.
For addition evaluate \((1+x)+(1+y)=1+(1+x+y)\).
For multiplication evaluate
\[
             (1+x)+(1+y)+(1+xy)=2+(1+x)(1+y).
\]
Subtracting the constants in \(\mathbb R\) gives \(F(x+y)=F(x)+F(y)\) and \(F(xy)=F(x)F(y)\).
This calculation uses the value \(1-1=0\) at zero and subtracts one from both sides of the comparison for monotonicity.
The resulting ranks extend the given projective states and satisfy (11).

### Attribution and limits

For the order on the projective group of a stably finite ring see [Goodearl and Handelman, Proposition 2.1, p. 198](../literature/pdf/GH76.pdf#page=4).
For extending a state on a subgroup containing the order unit and for ordinary state existence see [Theorem 3.2 and Corollary 3.3, p. 202](../literature/pdf/GH76.pdf#page=8).
We checked the statements and extension argument, following the reference in [Steinberg, Proposition 7.10 and Theorem 7.11](../literature/pdf/Ste26.pdf#page=45).
We prove the estimate (3) and its use on tensor powers directly.
We checked and use the choice principle in [Hungerford, printed p. 13](../literature/pdf/Hun74.pdf#page=39).
The compactness argument has been given above.

For the extension of ranks on 15 December 2026 UTC, searches for tensor powers and Sylvester ranks, the rank condition and Malcolmson comparison led to [HL23, Section 3, pp. 8–9](../literature/pdf/HL23--arxiv-v4.pdf#page=8).
The matrix order and the existence question are taken from that source.
The external tensor factorization (12), order extension and simultaneous eigenvector proof use the stated axioms directly.
Searches for the asymptotic spectrum of preordered semirings led to [Zuiddam, definitions and results in Sections 2–3](../literature/pdf/Zui19--arxiv-v2.pdf#page=3) and [Vra22, published spectral extension](../literature/pdf/Vra22--published.pdf#page=14).
Zui19 was compared for the rank interpretation of the spectrum, with no proof input from it.
The alternative derivation uses the published statement of [Vrana, Proposition 3](../literature/pdf/Vra22--published.pdf#page=14), including the restriction to nonzero elements in Definition 2.
In the notation of Lemma 13(ii) on p. 223, the definition gives \(\widetilde f(0)=0\), and the expressions involving \(f(1+x)\) and \(f(1+y)\) in (50) both need a subtraction of one.
These local corrections follow by substitution and are independent of Proposition 3.
No external spectral theorem is needed for the proof by (13)–(14).
Neither proof compares the resulting ranks to arbitrary matricial regular ranks in characteristic zero.

## Current assessment

[Selected decision](#decision-reviewed-tensor-ranks)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-15T16:10 |
| status | open |
| reason | The tensor layer comparison makes the projective states monotone for the full matrix comparison. Two proofs of multiplicative extension are included. The rank condition and ideal conclusions await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All unital algebras over fields as specified, the rank condition equivalence, extension of prescribed projective values and detection of a chosen ideal. |
| argument | [Argument](#argument) | State bound, compactness, symmetric conditioning, tensor layers, order extension, simultaneous eigenvectors and the alternative using a permutation action. |
| dependency | [Hungerford, p. 13](../literature/pdf/Hun74.pdf#page=39) | Choice and Zorn's lemma for the extensions, compactness and maximal eigenvalue assignments. |
| dependency | [Vrana, Proposition 3](../literature/pdf/Vra22--published.pdf#page=14) | For the alternative proof alone, the published spectral extension with polynomial growth and the specified subsemiring condition. |
| support | [Hung and Li, §3](../literature/pdf/HL23--arxiv-v4.pdf#page=8) | Definition 3.1, Propositions 3.2–3 and Questions 3.4–5 for the comparison, normalization and scope of the problem. |
| support | [Goodearl and Handelman, Proposition 2.1](../literature/pdf/GH76.pdf#page=4) | Order on the projective group under stable finiteness. |
| support | [Goodearl and Handelman, Theorem 3.2 and Corollary 3.3](../literature/pdf/GH76.pdf#page=8) | Extension and existence of a normalized state, reproduced with the extra estimate for the specified module. |
| support | [Steinberg, Proposition 7.10 and Theorem 7.11](../literature/pdf/Ste26.pdf#page=45) | Ordered group and state formulations used for the comparison. |
| support | [BHV08, Lemma 1.4.1](../literature/pdf/BHV08--draft-2007.pdf#page=52) | Product compactness in the coordinate argument. |
| support | [Zuiddam, §§2–3](../literature/pdf/Zui19--arxiv-v2.pdf#page=3) | Asymptotic spectrum and rank comparison for semirings. |
| support | [Vrana, Lemma 13(ii)](../literature/pdf/Vra22--published.pdf#page=15) | Extension by adding a scalar unit, with the identities checked separately here. |

### Decision reviewed-tensor-ranks

| Field | Value |
| --- | --- |
| date | 2026-12-15T16:20 |
| status | proved |
| reason | The independent review verifies the tensor layer comparison, both extension arguments, all cardinalities and the bound for a single chosen ideal. The first proof needs no spectral extension theorem. Use the absorbing zero convention and the local corrections recorded below in the alternative proof. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All unital algebras over fields as specified, the rank condition equivalence, extension of prescribed projective values and detection of a chosen ideal. |
| argument | [Argument](#argument) | State bound, compactness, symmetric conditioning, tensor layers, order extension, simultaneous eigenvectors and the alternative using a permutation action. |
| dependency | [Hungerford, p. 13](../literature/pdf/Hun74.pdf#page=39) | Choice and Zorn's lemma for the extensions, compactness and maximal eigenvalue assignments. |
| dependency | [Vrana, Proposition 3](../literature/pdf/Vra22--published.pdf#page=14) | For the alternative proof alone, the published spectral extension with polynomial growth and the specified subsemiring condition. |
| support | [Hung and Li, §3](../literature/pdf/HL23--arxiv-v4.pdf#page=8) | Definition 3.1, Propositions 3.2–3 and Questions 3.4–5 for the comparison, normalization and scope of the problem. |
| support | [Goodearl and Handelman, Proposition 2.1](../literature/pdf/GH76.pdf#page=4) | Order on the projective group under stable finiteness. |
| support | [Goodearl and Handelman, Theorem 3.2 and Corollary 3.3](../literature/pdf/GH76.pdf#page=8) | Extension and existence of a normalized state, reproduced with the extra estimate for the specified module. |
| support | [Steinberg, Proposition 7.10 and Theorem 7.11](../literature/pdf/Ste26.pdf#page=45) | Ordered group and state formulations used for the comparison. |
| support | [BHV08, Lemma 1.4.1](../literature/pdf/BHV08--draft-2007.pdf#page=52) | Product compactness in the coordinate argument. |
| support | [Zuiddam, §§2–3](../literature/pdf/Zui19--arxiv-v2.pdf#page=3) | Asymptotic spectrum and rank comparison for semirings. |
| support | [Vrana, Lemma 13(ii)](../literature/pdf/Vra22--published.pdf#page=15) | Extension by adding a scalar unit, with the identities checked separately here. |
| support | [Hung and Li, Lemmas 2.1–2.2](../literature/pdf/HL23--arxiv-v4.pdf#page=4) | Order in the completed group and passage to a state. |
| support | [Hung and Li, Theorem A.2](../literature/pdf/HL23--arxiv-v4.pdf#page=33) | The known extension at one fixed degree once monotonicity on idempotent classes is available. |
| support | [Goodearl and Handelman, Lemma 3.1](../literature/pdf/GH76.pdf#page=7) | The interval for extending a state by one element. |
| support | [Kehle, Theorem 1.22](../literature/pdf/Keh25.pdf#page=8) | Compactness of products applied to closed bounded intervals. |
| support | [Hanche-Olsen, Theorem 21](../literature/pdf/Han04--v1-6.pdf#page=6) | Existence part of Krein–Milman on a nonempty compact face, pp. 12–13. |
| support | [Vra22 U001](../audits/literature/Vra22/Yin_U001.md#vra22-u001) | Scope and corrections for the subsemiring argument, including the absorbing zero convention. |
| review | [R601](../audits/reviews/Yin_R_A0601_v1.md#finding) | Independent assessment of all three assertions and both proofs, including the scope of the prior results. |
