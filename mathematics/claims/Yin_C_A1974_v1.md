---
author: Yin
---

# Comparing a rational kernel with rational kernels in repeated copies

A delegated researcher for Yin derived the formulas for the regular representation on 26 December 2026 UTC.
I checked the argument and added the exact gap for a faithful representation with a different trace, including simultaneous prescribed subgroup restrictions.
For [A0003 v3](../tasks/Yin_T_A0003_v3.md#contract) on [S13](../strategies/Yin_S_A0013.md#route), we considered the two suprema in [C1970](Yin_C_A1970_v1.md#statement).
Products of rational matrices give simultaneous improvement at all central points.
The remaining issue is whether a single matrix can realize a bound given by probability measures on the maximal points and their limits.
A rank comparison gives an exact test when the scalar nilpotence index is one.
We have neither ruled it out nor realized it for a group with its regular trace.

## Statement

### The two formulas

Use \(\kappa_G(p)\) for the supremum of trace dimensions of kernels of matrices over \(D\) contained in the image of \(p\), and \(\bar\kappa_G(p)\) for the limit of \(\kappa_G(p^{\oplus k})/k\) as in C1970.
First let \(G\) be finitely generated, possibly with torsion.
Use the group trace summed on matrix diagonals, and the division closure \(D\) and star-regular closure \(R\) of \(\mathbb CG\) in the affiliated algebra of the left regular representation.
Assume a uniform finite bound \(B\) on the indices of scalar nilpotents of \(R\).
Use the [space \(X\) of Boolean homomorphisms on the central projections of \(R\)](Yin_C_A0788_v1.md#statement) with probability \(\mu\), so \(\mu([e])=\tau(e)\).
Write \(r_x\) for the normalized rank on the simple Artinian quotient \(R/Q_x\), with matrix diagonals summed.
Here \(Q_x\) consists of the elements vanishing on some clopen neighborhood of \(x\), and \(P_x=D\cap Q_x\).
Put
\[
  K_x=\{w:P_x\subseteq P_w\},\qquad
  Y_x=\{y\in K_x:P_y\text{ is a maximal two-sided ideal of }D\}.
\]
The first set is compact and the second is nonempty by C788.
For \(d_w\) the matrix size of the simple Artinian quotient \(R/Q_w\), the rank of a minimal nonzero right ideal is \(1/d_w\).
For any rational matrix \(A\in M_{m,n}(D)\) put \(a(w)=r_w(A)\) and \(p=\operatorname{lp}(A)\).

For \(k\ge1\) let \(h_k(x)\) be the largest \(r_x\)-dimension of a rational kernel contained globally in \(p^{\oplus k}\).
Here a rational kernel means the kernel of a matrix over \(D\).
The maximum exists since the ranks are bounded and their reduced denominators are at most \(B\) by [C420](Yin_C_A0420_v1.md#central-ranks-and-points).
Set \(h(x)=\sup_k h_k(x)/k\).
Then
\[
 \kappa_G(p^{\oplus k})=\int_X h_k(x)\,d\mu(x),\qquad
 \bar\kappa_G(p)=\int_X h(x)\,d\mu(x).                                  \tag{1}
\]
For \(C\) ranging over rational matrices of arbitrary finite sizes,
\[
 km-h_k(x)=
 \min\bigl\{r_x(C):r_y(C)\ge k(m-a(y))\text{ for every }y\in Y_x\bigr\}.
                                                                         \tag{2}
\]
For Borel probabilities \(\nu\) on the compact space \(\overline{Y_x}\), define
\[
 \mathcal P_x=\left\{\nu:\int r_y(C)\,d\nu(y)\le r_x(C)
                            \text{ for all rational matrices }C\right\}.
\]
Then \(\mathcal P_x\) is nonempty and
\[
                     h(x)=\min_{\nu\in\mathcal P_x}\int a\,d\nu.         \tag{3}
\]
In the definition of \(\mathcal P_x\) one may restrict \(C\) to matrices over \(\mathbb CG\).
Indeed the [Schur realization in C412](Yin_C_A0412_v1.md#from-comparison-to-a-strict-minimum) expresses each rational rank as the rank of one group-ring matrix minus a constant.
The elimination is valid on every central cut, hence at every point by the clopen partitions of C420.

Consequently equality of the two suprema holds exactly when, for \(\mu\)-almost every \(x\), a single rational \(C\) satisfies
\[
 r_y(C)\ge m-a(y)\quad(y\in Y_x),\qquad
 r_x(C)\le\max_{\nu\in\mathcal P_x}\int(m-a)\,d\nu .                     \tag{4}
\]
In particular a value on the right outside the rank lattice of \(R/Q_x\) on a set of positive measure forces strict inequality.
Even a value on the lattice needs a matrix with the simultaneous lower bounds in (4).

If \(d_x=1\), equality \(h_1(x)=h(x)\) for every \(A\) is equivalent to requiring that all \(y\in Y_x\) have \(d_y=1\) and satisfy
\[
           r_y(C)\le r_x(C)\quad\text{for every group-ring matrix }C.
\]
For \(B=1\), equality of the two suprema for every \(A\) is equivalent to these rank comparisons almost everywhere.
The proof gives related one-sided conditions for other matrix sizes and reduces the existence of a gap on a countable group to the finitely generated case.

### An exact gap for a different trace

In a tracial unitary representation use the same definitions of \(D,R,p,\kappa,\bar\kappa\) with the represented group algebra and the given trace.
Choose **any** rational \(0<\lambda<1\) and positive real numbers \(\beta_x,\beta_y,\beta_z\) summing to one.
There is a free group of finite rank and a representation faithful on its complex group algebra with
\[
  \iota(R)=1,\qquad
  \boxed{\quad\kappa(p^{\oplus k})=\beta_z k+
                 \beta_x \lfloor (1-\lambda) k\rfloor
    \quad(k\ge1),\qquad \bar\kappa(p)=\beta_z+\beta_x(1-\lambda).\quad} \tag{8}
\]
Here \(p\) is the central support projection of a scalar of \(D\) with both supports equal to \(p\).
All finite optima are attained.
In particular the gap can be arbitrarily close to one, and the first exact occurrence of the limiting rate can be arbitrarily late.
Each of the three tracial representations combined with these weights has integral complex matrix ranks.

Given any finite list of finitely generated infinite-index subgroups of this free group, one can give each representation the regular trace on each listed subgroup by a single change of marking, retaining (8).
This includes the cyclic subgroups of all nonidentity words in any prescribed ball.
The trace is not the regular trace globally.
The construction tests the role of that trace in (4), without giving a counterexample for the group in its regular representation.

## Argument

### Proof of the formulas

By [C1970 (1) and (5)](Yin_C_A1970_v1.md#recovering-a-rational-approximation-and-a-constraint-from-one-kernel), for each \(r_x\) we may compute \(h_k(x)\) using just kernels of
\[
                T_Z=I_{km}-A_k Z,\qquad A_k=A^{\oplus k}
\]
with \(Z\) rational.
Each such kernel lies globally in \(p^{\oplus k}\).
The product \(T_ZT_V\) is \(T_{Z+V-ZA_kV}\) and its rank at every point is at most the smaller of the two ranks.
Thus a finite list of tests can be replaced by one whose kernel has dimension at least the largest of theirs at every point.
The functions \(x\mapsto r_x(T_Z)\) are locally constant.
There are only countably many such functions since \(X\) has countably many clopens by [C788](Yin_C_A0788_v1.md#countability-and-the-trace) and the ranks have finite rational range.
Taking successive products along a list representing these functions gives increasing kernel dimensions converging pointwise to \(h_k\).
Integration proves the first equality of (1).
Superadditivity by direct sums gives \(h_k/k\rightarrow h\) by the same block division as in C1970.
These functions lie in \([0,m]\), giving the second equality.

We use the following minimum property for any rational matrix \(L\).
\[
                     \min_{w\in K_x}r_w(L)=\min_{y\in Y_x}r_y(L).        \tag{5}
\]
Let \(c\) be the minimum on the left.
The clopen set where \(r_w(L)<c\) is disjoint from \(K_x\).
By the [separation argument in C1954](Yin_C_A1954_v1.md#recovering-a-projection-on-a-set-of-minima) there is a rational \(t\) zero at \(x\) and invertible on that clopen set.
This argument uses only finite generation and the nilpotence bound, since [C420 (2)](Yin_C_A0420_v1.md#central-ranks-and-points) applies also with torsion.
The element \(t\) vanishes throughout \(K_x\) by inclusion of ideals.
For \(l\) the row count of \(L\), the matrix \(L\oplus tI_l\) therefore has global minimum rank \(c\) at some \(w\in K_x\).
By the [minimum construction in C788](Yin_C_A0788_v1.md#detecting-units-and-the-radical), every maximal point \(y\) with \(P_w\subseteq P_y\) has this same minimum.
Indeed after clearing denominators by repetitions and projecting onto a full set of rows of the minimum size, the rational remainder vanishes exactly at the minimum.
Its entries vanish at \(w\), hence at \(y\).
This gives (5) since \(t\) vanishes there.

For (2), a defining matrix of a maximizing kernel has \(km\) columns, rank \(km-h_k(x)\) at \(x\) and rank at least \(k(m-a(w))\) everywhere.
Conversely take any rational \(C\) and any positive integer \(j\) with \(k a(y)+r_y(C)\ge j\) on \(Y_x\).
By (5) applied to \(A_k\oplus C\) the same bound holds throughout \(K_x\).
Using the preceding separation argument, enlarge \(C\) to \(C'=C\oplus t I_j\) with \(t\) zero at \(x\) and invertible wherever the bound fails.
Then \(r_x(C')=r_x(C)\) and \(A_k\oplus C'\) has rank at least \(j\) at every point.

By [C420 (3)](Yin_C_A0420_v1.md#central-ranks-and-points) take a group-ring matrix \(V\) such that \(W=(A_k\oplus C')V\) has \(j\) columns and full column rank throughout.
The projection \(E=W(W^*W)^{-1}W^*\) is rational by [Gram inversion](Yin_C_A0131_v2.md#linear-pencils-for-scalar-rational-operations).
It has rank \(j\) throughout.
For the inclusion \(J\) of the first \(km\) coordinates, the rational kernel of \((I-E)J\) lies in \(p^{\oplus k}\), since \(E\) has image in the image of \(A_k\oplus C'\).
Projection to the remaining coordinates maps the image of \(E\) into the image of \(C'\).
Its kernel is the image under \(J\) of the stated rational kernel.
At \(x\) this gives dimension at least \(j-r_x(C')\) for that kernel.
Thus \(h_k(x)\ge j-r_x(C)\), with the same bound trivial for \(j=0\).
Taking \(j=km\) proves (2).

Every \(\nu\in\mathcal P_x\) gives \(h_k(x)\le k\int a\,d\nu\) by (2), since the constraints there hold on \(\overline{Y_x}\) by continuity.
To obtain the converse we first deduce, for every rational \(C\) and every integer \(k\ge1\),
\[
             \min_{y\in Y_x}\bigl(k a(y)+r_y(C)\bigr)
                                      \le k h(x)+r_x(C).               \tag{6}
\]
Write \(c\) for the left side.
Repeat \(A_k\oplus C\) a total of \(N\) times and put \(j=\lfloor Nc\rfloor\).
The preceding construction with \(Nk\) copies of \(A\) and \(C^{\oplus N}\) gives \(h_{Nk}(x)\ge j-Nr_x(C)\).
Dividing by \(N\) and passing to the limit proves (6).

Take any finite list \(C_1,\ldots,C_s\).
The convex hull of the vectors
\[
           \big((r_y(C_i)-r_x(C_i))_{i=1}^s,\ a(y)-h(x)\big),
                     \qquad y\in\overline{Y_x},
\]
meets the nonpositive orthant.
Indeed these vectors take finitely many values.
If the two sets were disjoint, the sum of the hull and the nonnegative orthant would be a closed convex set missing zero.
Its closest point to zero would have nonnegative coordinates and strictly positive inner product with all the displayed vectors, by testing line segments.
Perturb to nonnegative rational coordinates with last coordinate positive and clear denominators.
Taking the indicated direct sums of the \(C_i\) and using the last coordinate as \(k\) contradicts (6).

Thus every finite list permits a probability on \(\overline{Y_x}\) satisfying those rank inequalities and \(\int a\,d\nu\le h(x)\).
Enumerate the countably many rank functions and take such probabilities for growing initial lists.
Pass to a diagonal subsequence along which all clopen masses converge.
The limiting masses give a probability on \(\overline{Y_x}\) by the [nested interval construction of C788](Yin_C_A0788_v1.md#countability-and-the-trace), since they are consistent on the finite refining clopen partitions.
Each constraint survives by local constancy.
This proves (3), and (1) now gives (4).

### Rank comparison and the sizes of simple quotients

Write \(d_w\) for the matrix size of the simple Artinian quotient \(R/Q_w\) over its division ring.
The rank of a minimal nonzero right ideal is \(1/d_w\) since the \(d_w\) summands of the regular module are isomorphic.
Matrix ranks thus belong to \(d_w^{-1}\mathbb Z\).
Lifting a generator of a minimal right ideal to \(R\) and applying C420 gives \(d_w\le B\).
Fix \(x\) and first suppose
\[
        r_y(C)\le r_x(C)
         \quad\text{for all }y\in Y_x\text{ and all group-ring matrices }C.
                                                                        \tag{7}
\]
Then each point mass at \(y\in Y_x\) belongs to \(\mathcal P_x\).
For \(c=\min_{y\in Y_x}a(y)\) we have \(h(x)=c\) by (3), whereas (2) with \(C=I_{m-\lfloor c\rfloor}\) gives \(h_1(x)\ge\lfloor c\rfloor\).
Use a zero matrix if the size is zero.
Thus \(h_1(x)=h(x)\) whenever \(c\) is integral, in particular when every \(d_y\) for \(y\in Y_x\) is one.

Still under (7), equality for all \(A\) requires \(d_y\mid d_x\) for every \(y\in Y_x\).
Indeed choose a scalar \(u\in D\) of rank \(1/d_y\) at \(y\) by [surjectivity at maximal points](Yin_C_A0788_v1.md#maximal-ideals-and-inverses-on-a-single-fiber).
The compact set where \(r_w(u)<1/d_y\) contains no point whose ideal contains \(P_y\), by maximality and uniqueness of the point over a maximal ideal in C788.
Choose \(t\in D\) vanishing at \(y\) and invertible on that compact set by the separation construction of C1954.
For \(A=u\oplus t\) the minimum is exactly \(1/d_y\) on \(Y_x\).
Equality would put this number in \(d_x^{-1}\mathbb Z\), as claimed.

Now suppose \(d_x=1\).
If (7) fails, choose \(y\in Y_x\) and \(C\) with \(r_y(C)>r_x(C)\).
There is a rational scalar \(b\) with both supports equal to a central projection \(e\), zero at \(y\) and invertible on the compact set \(\{w:r_w(C)\le r_x(C)\}\).
Indeed no point in this set has ideal containing \(P_y\), by maximality and uniqueness of the point over a maximal ideal in C788.
Apply the separation construction of C1954 with the singleton \(\{y\}\) as zero set requirement.
For \(A=b\), the rank function is \(\mathbf 1_{[e]}\).
At \(x\) we have \(h_1(x)=0\), since a positive value would give a rational \(T_Z=1-bZ\) vanishing at \(x\), hence at \(y\), where it equals one.
On the other hand \(h(x)>0\).
Otherwise a minimizing probability in (3) would be supported off \([e]\), where \(r_w(C)>r_x(C)\), contradicting its defining inequality.

Consequently at each \(x\) with \(d_x=1\), equality \(h_1(x)=h(x)\) for all \(A\) is equivalent to (7) and \(d_y=1\) for every \(y\in Y_x\).
In particular when \(B=1\), the equality of the two suprema for every rational \(A\) is equivalent to (7) almost everywhere.
In this assertion the exceptional set can be chosen independently of \(A\).
Indeed the functions in (2) and (3) depend on \(A\) only through its rank function and row count, with countably many possibilities.
The set of division ring quotients is measurable since it is characterized by every scalar in \(R\) having rank zero or one, again with countably many rank functions.
The failure mechanism requires information beyond inclusion of the ideals \(P_x\subseteq P_y\).
That inclusion only transfers vanishing of rational entries directly.
It does not in the above argument transfer all rank inequalities (7).

### Countable groups and remaining question

For a countable \(G\) with the same bound on nilpotence, take a finitely generated subgroup \(J_0\) containing all group labels in rational expressions for \(A\).
Each inverse used in these expressions exists already over the smaller affiliated algebra, by [preservation of supports and relative inverses](Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems).
The same applies to the finitely many entries of any individual test, on enlarging \(J_0\) to a finitely generated \(J\).
Kernel inclusions and ranks are preserved and reflected, and the nilpotence bound passes to \(R_J\subseteq R_G\).
Thus the single and repeated suprema for \(G\) are respectively the suprema of the corresponding quantities over these \(J\).
In particular strict inequality for any countable group would already occur for a finitely generated subgroup, by taking a repeated test strictly better per copy than the single supremum for \(G\).

I do not know whether (4) always holds for the regular group trace under the stated nilpotence bound.
Clearing denominators in a finite convex comparison gives repeated copies in (6).
It does not give a single matrix at the cost in (4), since the projected subspace can require more than one copy of the range of \(A\).
The argument supplies no regular group representation with a violation of (4) on a set of positive measure and makes no inference of attainment of the original supremum from equality in (1).

### Rank comparison in a free product

We give details of the rank inequality needed to construct (8).
In a finite tracial algebra always normalize the state at one and sum it on matrix diagonals.
For two bounded tuples use algebraic expressions in the entries and their adjoints.
A matrix of such expressions can be reduced to the stack of two matrices, one on each tuple, with a fixed rank adjustment.
Use [the bordering in C1330](Yin_C_A1330_v1.md#ranks-under-free-products-and-inversion) to separate products and then replace a sum \(M_1+M_2\) by the stack of \((M_1,-I),(M_2,I)\).
Each identity border adds its size by elimination, valid for any coupling of the tuples.

For the resulting rows of blocks \(L_i\) of width \(n\), the rank of the stack is at most
\[
      \min_{w=w^*=w^2\in M_n(\mathbb C)}
          \left(n-\operatorname{Tr} w+\sum_{i=1}^2\operatorname{rk}(L_i w)\right).
                                                                       \tag{9}
\]
Restrict to \(w\) and allow the remaining columns their whole dimension.
Equality holds in the tracial free product by [C515 (2)](Yin_C_A0515_v1.md#the-logarithm-of-a-free-sum) applied to \(L_i^* L_i\) free over scalar matrices, since entrywise centering gives freeness with this base.
Consequently a free family of diffuse selfadjoints, for instance the real parts of free Haar generators, has integral ranks on all complex polynomial matrices and dominates the ranks from **every** bounded selfadjoint substitution of the variables in any finite tracial algebra.
Indeed for one variable the generic ordinary rank is attained off a finite set by scalar minors, giving both assertions by spectral calculus.
Induct using (9) with the last variable in the second factor and the other variables in the first.

We also use (9) for three realizations of one tuple denoted \(x,y,z\).
Suppose for all polynomial matrices \(C\)
\[
           r_x(C)\ \ge\ \lambda r_y(C)+(1-\lambda)r_z(C).              \tag{10}
\]
Adjoining the same free Haar family by tracial free product in each realization preserves (10).
Indeed for any \(w\) the expression at \(x\) dominates the weighted average of the expressions at \(y,z\), which is at least the weighted average of their minima.
The fixed rank adjustment cancels.
The argument by bordering in C1330 also extends (10) through all scalar rational operations defined in all three realizations.
For sums and products combine realizations as a row times an inverse times a column.
An inverse is obtained by one more border with the original expression as Schur complement.
This represents each rank as a polynomial matrix rank minus a fixed size, including for whole matrices of scalar expressions by using a direct sum of realization matrices.
If the inputs have integral ranks, the ranks remain integral.
Thus the free product additions and the rational formulas in [the faithful realization of C1330](Yin_C_A1330_v1.md#recovering-unitaries) preserve (10) as well as integrality.

### Three evaluations and one rational scalar

Write \(\lambda=l/d\) in lowest terms.
For \(1\le j\le d\), put \(n_j=\lceil \lambda j\rceil\).
In realization \(x\) take rectangular matrices \(W_j\) of sizes \(j\) by \(n_j\) whose entries are independent formal variables evaluated as \(h+i h'\), using different members of one free family of bounded diffuse selfadjoints for every \(h,h'\).
Use as the tuple the entries of all
\[
                               F_j=W_j W_j^* .
\]
In \(y\) take \(F_j=I_j\), and in \(z\) take \(F_j=0\).
Each realization has integral ranks on the algebra of the tuple.
Moreover \(r_x(F_j)=n_j\), since the columns can specialize to \(n_j\) coordinate columns and the rank cannot exceed their number.
Both \(F_1\) and \(1-F_1\) are units in the affiliated algebra at \(x\), by their ranks at the substitutions \(W_1=1,0\), respectively.

For (10) let \(e\in M_d(\mathbb C)\) be the diagonal projection of rank \(l\).
Specialize the entries of \(W_j\) to \(d\)-square matrices making
\[
                          W_j W_j^*=I_j\otimes e .
\]
This is possible since \(d n_j\ge jl\), by taking a partial isometry with that range, and each required entry is the sum of a selfadjoint matrix and \(i\) times a selfadjoint matrix.
These choices can be made simultaneously for all \(j\).
In this substitution the trace-normalized rank is precisely the weighted average on the right of (10), by the common splitting into the \(e\) and \(1-e\) parts in the matrix coordinate.
The preceding free rank comparison proves (10).

Replace the real and imaginary selfadjoint parts \(h\) of all tuple entries by the unitaries
\[
                         (1+i h)(1-i h)^{-1}.
\]
All inverses exist in every evaluation, and recovering \(h\) uses only rational operations since one plus the unitary is \(2(1-i h)^{-1}\).
Apply C1330 to this same length of list in all three realizations.
We obtain representations of a common free group, each faithful on its complex group algebra, with the original \(F_j\) recoverable by the same rational operations.
For clarity, the construction adjoins free Haar letters, factors each unitary using four of them, adds more free letters \(s_i\) and uses the new generators \(s_i v_i,(s_i+1/2)(1+s_i/2)^{-1}\), with \(v_i\) the factors of the unitaries.
Thus it uses exactly the two operations preserving (10) above.
Finally adjoin two more free Haar generators \(a,b\) to all three by another free product.
Faithfulness persists by the algebraic free product injection of C1330.
Use the direct sum with the indicated positive weights as the tracial representation of this last free group.

Each individual division closure is a division ring by integral ranks and the same scalar bordering argument.
Their product contains \(R\), since all matrix relative inverses of a matrix over one of these division rings stay in that ring.
For instance factor through its rank by elimination, take the Gram inverses for the full column and full row factors and multiply the two relative inverses in reverse order.
The product of the division rings has no nonzero scalar nilpotents, so \(\iota(R)=1\).
Every matrix over \(D\) still satisfies (10) since each inversion used in the direct sum is defined on all three parts.

Take the rational scalar \(1-F_1\).
Its two supports agree and equal the projection \(p\) on the \(x,z\) parts.
For any rational kernel of width \(k\) contained in \(p^{\oplus k}\), the defining matrix has rank \(k\) at \(y\).
By (10) its rank at \(x\) is at least \(\lceil\lambda k\rceil\).
Thus the kernel dimension in the given trace is at most the right side of (8).
For \(k=q d+j,\ 0\le j<d\), use \(q\) copies of \(F_d\) in direct sum with \(F_j\), omitting the last term when \(j=0\).
This rational matrix has rank \(k\) at \(y\), zero at \(z\) and \(q l+\lceil\lambda j\rceil\) at \(x\).
It realizes the upper bound.
This proves (8) and the assertions about gaps and first attainment, since the floor loses nothing exactly when \(d\) divides \(k\).

The trace differs from the regular one already on a marked generator of the form \((s_i+1/2)(1+s_i/2)^{-1}\), with trace \(1/2\) by integration against Haar measure.
It is also clear from (10) that \(p\notin D\), since \(1-p\) would otherwise have rank zero at \(x\) and one at \(y\).

### Keeping prescribed subgroup traces

On the last free group project to the factor generated by \(a,b\), killing the other generators.
All three traces vanish outside this kernel in the sense that any group element with nonidentity image has trace zero.
Indeed expand products by centering the old coefficients and combining consecutive letters in \(a,b\).
Each surviving term has the same product in the free group on \(a,b\), since scalar terms from the old factor have degree zero and a free word in \(a,b\) can be replaced by its nonzero trace only for the identity.
Alternating centered products have trace zero.

We recall [the basis construction of C1331](Yin_C_A1331_v1.md#a-projection-injective-on-each-of-finitely-many-subgroups) and make the projection onto two letters at once.
For a finite list as in the statement, take a basis with member \(a'\) whose nonzero powers are not conjugate into any listed subgroup.
The finite coset subgraphs of C1331 in this basis give a bound \(K\) on lengths of runs of \(a'\) or its inverse in their reduced words.
Fix a second member \(b'\) and send each other member \(t_i\) to
\[
                           (a')^{D_i} b' (a')^{D_i}
\]
while fixing \(a',b'\), where \(D_i>K\) and \(|D_i-D_j|>K\) for distinct indices.
The resulting map is injective on each subgroup.
Indeed between two consecutive substituted occurrences, a word on \(a',b'\) containing \(b'\) or its inverse leaves both adjacent long runs nonempty.
If the intervening word is \((a')^h\), the exponent separating the two middle letters is \(\epsilon D_i+\epsilon' D_j+h\) for signs \(\epsilon,\epsilon'\).
It cannot vanish, since \(|h|\le K\) and opposite signs for the same index with \(h=0\) would contradict reduction.
The two exterior ends have the same protection.
Thus every substituted middle letter survives, and a word with no substitution is unchanged.

This is the projection onto a pair of basis letters killing the others in the basis obtained by replacing each \(t_i\) by \(t_i((a')^{D_i} b' (a')^{D_i})^{-1}\).
Use the automorphism taking that basis to the marking above with \(a',b'\) sent to \(a,b\).
Precomposition gives the announced trace restrictions.
All represented algebras and the rational scalar and tests are unchanged after substituting the inverse automorphism in their expressions.

## Current assessment

[Selected decision](#decision-reviewed-repeated-kernels)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-26T16:11 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Pointwise integer and probability formulas, division quotient criterion, countable reduction, and the sharp three-part model with prescribed subgroup traces. |
| argument | [Argument](#argument) | Products of rational tests, central separation and compression, convex separation, rank comparison under free products, and the simultaneous evaluation and marking construction. |
| dependency | [C1970](Yin_C_A1970_v1.md#decision-reviewed-rectangular-loss) | Rational kernel optimization by inner inverse tests at each Sylvester rank and the limit over repetitions. |
| dependency | [C788](Yin_C_A0788_v1.md#decision-reviewed-maximal-ideals) | Space of central points, quotient ranks, countability, maximal ideals, surjectivity and detection of a minimum. |
| dependency | [C420](Yin_C_A0420_v1.md#decision-reviewed-central-rank-tests) | Central rank denominators and generic compression on all central points at once. |
| dependency | [C1954](Yin_C_A1954_v1.md#decision-reviewed-positive-maxima) | Separating compact sets of points by a rational element with central supports. |
| dependency | [C412](Yin_C_A0412_v1.md#decision-reviewed-comparison-of-block-ranks) | Schur realization of rational ranks as a group-ring rank minus a fixed size. |
| dependency | [C131 v2](Yin_C_A0131_v2.md#decision-division-closure-criterion) | Gram inversion for rational matrices. |
| dependency | [C158 v2](Yin_C_A0158_v2.md#decision-reviewed-exact-subgroup-supports) | Restriction and inclusion of affiliated supports and relative inverses. |
| dependency | [C1330](Yin_C_A1330_v1.md#decision-reviewed-faithful-algebras) | Free product rank calculation, linearization, faithfulness and the common rational recovery formulas. |
| dependency | [C515](Yin_C_A0515_v1.md#decision-reviewed-finite-edge-logarithms) | Nullity formula (2) for free sums over scalar matrices. |
| dependency | [C1331](Yin_C_A1331_v1.md#decision-reviewed-prescribed-subgroups) | Choice of a basis with no power of one member conjugate into any of the prescribed subgroups. |

### Decision reviewed-repeated-kernels

| Field | Value |
| --- | --- |
| date | 2026-12-26T16:17 |
| status | proved |
| reason | I accept the pointwise formulas, the comparison at division quotients and the example after R1941, including its independent check of Gram elimination. The representation realizing the strict gap uses a different trace, leaving equality under the group trace undecided. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Pointwise integer and probability formulas, division quotient criterion, countable reduction, and the sharp three-part model with prescribed subgroup traces. |
| argument | [Argument](#argument) | Products of rational tests, central separation and compression, convex separation, rank comparison under free products, and the simultaneous evaluation and marking construction. |
| dependency | [C1970](Yin_C_A1970_v1.md#decision-reviewed-rectangular-loss) | Rational kernel optimization by inner inverse tests at each Sylvester rank and the limit over repetitions. |
| dependency | [C788](Yin_C_A0788_v1.md#decision-reviewed-maximal-ideals) | Space of central points, quotient ranks, countability, maximal ideals, surjectivity and detection of a minimum. |
| dependency | [C420](Yin_C_A0420_v1.md#decision-reviewed-central-rank-tests) | Central rank denominators and generic compression on all central points at once. |
| dependency | [C1954](Yin_C_A1954_v1.md#decision-reviewed-positive-maxima) | Separating compact sets of points by a rational element with central supports. |
| dependency | [C412](Yin_C_A0412_v1.md#decision-reviewed-comparison-of-block-ranks) | Schur realization of rational ranks as a group-ring rank minus a fixed size. |
| dependency | [C131 v2](Yin_C_A0131_v2.md#decision-division-closure-criterion) | Gram inversion for rational matrices. |
| dependency | [C158 v2](Yin_C_A0158_v2.md#decision-reviewed-exact-subgroup-supports) | Restriction and inclusion of affiliated supports and relative inverses. |
| dependency | [C1330](Yin_C_A1330_v1.md#decision-reviewed-faithful-algebras) | Free product rank calculation, linearization, faithfulness and the common rational recovery formulas. |
| dependency | [C515](Yin_C_A0515_v1.md#decision-reviewed-finite-edge-logarithms) | Nullity formula (2) for free sums over scalar matrices. |
| dependency | [C1331](Yin_C_A1331_v1.md#decision-reviewed-prescribed-subgroups) | Choice of a basis with no power of one member conjugate into any of the prescribed subgroups. |
| review | [R1941](../audits/reviews/Yin_R_A1941_v1.md#finding) | Independent verification of all formulas, the construction, prescribed subgroup traces, Gram elimination and direct inputs. |
