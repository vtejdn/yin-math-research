---
author: Yin
---

# Four translates in a virtually abelian marking with distant involutions

For A0006 v2 on S49, can the positive kernels needed in C2660 occur on virtually abelian groups?
They would have to survive outside the series of C2659.
In particular the orders of the finite subgroups must be unbounded, by the rank denominators on virtually abelian groups and upper semicontinuity of nullity.

## A finite section

I test
\[
                         X=1+b-a-c
\]
on a vector given by a finite set \(V\) with all coefficients one, where \(a,b,c\) are the three marks.
The required identity is equality of the two multisets \(V\sqcup bV=aV\sqcup cV\).
If the group is virtually abelian with a free abelian normal subgroup and finite quotient \(P\), one candidate is exactly one representative at each point of \(P\).
Let \(A,B,C\in P\) be the marked images.
Use the affine action with translation vectors \(\alpha,\beta,\gamma\) on a Euclidean space and orthogonal linear parts \(A,B,C\), respectively.
Allow also a finite factor recording labels if needed.
For a section with translations \(v_s\) the identity requires
\[
       \{v_s,\beta+Bv_{B^{-1}s}\}
        =\{\alpha+Av_{A^{-1}s},\gamma+Cv_{C^{-1}s}\}
                      \qquad (s\in P)
\]
as multisets.
Given a choice of one of two pairings at every \(s\) these are linear systems.
After centering at the mean of the \(v_s\), summing and then summing squared norms gives
\[
                       \beta=\alpha+\gamma,\qquad
                       \langle\alpha,\gamma\rangle=0.
\]
The same identities hold after projection to every invariant summand.
One must arrange nonzero drift of every short nonidentity word along the fixed subspace of its linear part, and allow only involutions among the nonidentity elements without drift.
The extreme case of an element acting by minus the identity cannot by itself supply a skew-symmetry argument on all short differences, since the elementary skew matrix \(g-g^{-1}\) is injective for every infinite-order \(g\).

## The linear calculation

For a fixed pairing \(e:P\to\{0,1\}\), write
\[
 u_A(s)=s^{-1}(\alpha+A v_{A^{-1}s}-v_s),\qquad
 u_C(s)=s^{-1}(\gamma+C v_{C^{-1}s}-v_s)
\]
using the linear \(P\)-action.
Then \(u_A\) vanishes on \(e^{-1}(0)\), \(u_C\) on \(e^{-1}(1)\), and \(u_B=u_A+u_C\).
For \(Y(s)=s^{-1}v_s\) and \(\partial_D Y(s)=Y(s)-Y(D^{-1}s)\) the centering identity gives
\[
           (1+B-A-C)Y=0
\]
where the capital letters in this expression denote left translations.
On this kernel \(W\) the image under \((\partial_A,\partial_C)\) is totally isotropic for the symmetric form with quadratic value \(\langle f,g\rangle\) on scalar pairs \((f,g)\).
Indeed \(\partial_B=\partial_A+\partial_C\) here and \(\|\partial_D Y\|^2=2\langle \partial_D Y,Y\rangle\).
This also holds for all right translates.
For every linear functional on the translation space the scalar coefficient functions obtained from \(s^{-1}\alpha,s^{-1}\gamma\) belong to the sum of that image and the coordinate subspace given by the two prescribed supports.
Their span is right-invariant because right translation just changes the functional.
Thus one can test every possible Euclidean realization simultaneously by finding the largest right-invariant subspace in this sum.
If \(A\) fixes a direction along which \(a\) has nonzero drift, the corresponding scalar projection of the equation before untwisting requires \(e^{-1}(1)\) to meet every \(A\)-cycle.
Similarly \(e^{-1}(0)\) meets every \(C\)-cycle.

## A more general obstruction via reduction modulo the torsion prime

There is a way around the choice of a particular translation representation in the finite section.
Suppose \(G_i\to G_\infty\), all finite orders divide a fixed prime \(p\) and \(G_\infty\) is torsion-free elementary amenable.
First assume the \(G_i\) are metabelian, with no bound on their holonomy or the orders of finite subgroups.
Set \(E_i=\operatorname{Tor}([G_i,G_i])\).
This is a normal locally finite elementary abelian \(p\)-group.
The quotient \(Q_i=G_i/E_i\) has torsion-free abelian derived subgroup and its finite subgroups embed in the \(p\)-torsion of the abelianization.
Thus their orders divide \(p^m\) at marking length \(m\).
The \(Q_i\) have torsion-free finite-index subgroups, by lifting free abelian subgroups of finite index in the abelianizations.
They converge to the same limit, since fixed nonidentity words cannot have \(p\)-th power one at arbitrarily late stages.

For any fixed finite word support I expect every nonzero scalar on it over \(\mathbb C G_i\) to be an affiliated unit at all sufficiently late stages.
Otherwise finite kernel localization on amenable groups gives a nonzero finite annihilator.
Reduce an annihilation in characteristic zero to characteristic \(p\), keeping both elements nonzero by separate rescaling.
The fixed support still projects injectively to \(Q_i\).
Take the first nonzero homogeneous part of the annihilator in the augmentation ideal filtration for \(E_i\).
It gives a nonzero finite annihilator of the projected scalar over a field \(k\) of characteristic \(p\).
On \(Q_i\), use KLM88 Lemma 4.1 with the torsion-free finite-index subgroup and measure rank in its division ring.
Induction from finite subgroups forces every positive nullity to be at least \(p^{-m}\).
But a Følner set of the limit localizes a kernel of that size on a fixed set of words, contradicting KLM88 Theorem 1.4 for the limit in characteristic \(p\).
This last contradiction is uniform over all nonzero coefficient choices.

Once this holds, every ordinary word matrix has exactly its limiting regular rank uniformly in all complex parameters.
Use elimination over the domain at the amenable limit.
The Ore relations \(c b=d a\) in each step can be solved with supports of \(c,d\) in a single sufficiently invariant finite set, since there are twice its size unknowns.
Finite word tests preserve every equation on those supports and the scalar result makes all pivots invertible at late stages.
Induct with the enlarged finite supports.
This gives simultaneous rank stabilization in particular on all metabelian markings, and C1582–C1583 then apply as in C2659.
The approach applies more generally to elementary amenable stages admitting normal locally finite \(p\)-kernels with bounded finite subgroup orders and torsion-free finite-index subgroups after quotient.
For the limit it suffices to have amenability and the scalar domain property in both characteristics.

## Removing the finite-index assumption from the modular step

Take \(E_i\) to be the largest locally finite normal subgroup of \(G_i\), with all finite orders in \(G_i\) dividing \(p\).
Then \(Q_i\) has no nontrivial finite normal subgroup.
If all finite subgroups of \(Q_i\) have order at most \(b\), KLM88 Lemma 4.1 applies with \(H=G=Q_i,\ R=k\) in characteristic \(p\).
It gives a simple Artinian right quotient \(A=M_m(D)\).
The relations in \(G_0(kF)\) for any finite \(F\le Q_i\) read \([kF]=|F|[k]\), since \(F\) is a \(p\)-group and the only simple module is trivial.
Thus the induced images are multiples of \(m/|F|\) in \(G_0(A)=\mathbb Z\).
Surjectivity gives \(m\) equal to the largest such \(|F|\) and in particular \(m\le b\).

Suppose \(y\in kQ_i\) is nonzero with \(xy=0\).
The right ideals \(g y A\) span \(A\) additively over all \(g\in Q_i\).
Their sum is a nonzero right ideal invariant by left multiplication from the group ring and therefore by its regular inverses, since an injective endomorphism of an Artinian module of finite length is onto.
By simplicity the sum is all, using at most \(m\) of the ideals by the length bound.
Thus sums of at most \(m\) fixed left translates of \(y kQ_i\) contain \(d kQ_i\) for a regular element \(d\), by clearing common right denominators.
The latter ideal projects onto the full coordinate space on every finite set.
Otherwise a finite linear functional annihilating the right translates of \(d\) yields a nonzero left annihilator of \(d\).

Write \(V=y kQ_i\), and \(r(S)=\dim_k \pi_S V\) for finite restrictions.
On a left Følner sequence \(T\) for \(Q_i\) the translates yield \(|T|\le m r(T)+o(|T|)\).
For any finite nonempty \(S\),
\[
                         |S|r(T)\le |S^{-1}T|r(S).
\]
Indeed select independent coordinate functionals on \(T\) for \(V\), and count them in the covering by \(S h\) for \(h\in S^{-1} T\).
Hence \(r(S)\ge |S|/b\).
For a sufficiently invariant fixed \(S\) of the amenable limit, imposing all boundary equations costs less than this.
The same is true eventually at the stages, so a zero divisor would already give one with a witness supported there, contradicting the scalar domain at the limit.

At metabelian stages the larger choice of \(E_i\) does not spoil the bound from the torsion of the derived subgroup.
The latter torsion is contained in \(E_i\), and any additional elements removed in that derived subgroup are torsion by local finiteness.
The same reasoning applies to groups with a metabelian subgroup of bounded index, using a normal core with a bounded number of generators.

## Direct source and effective local tests

KLM88 Theorem 1.3 on p. 676 supplies the precise matrix size for any coefficient field directly when \(\Delta^+(Q)=1\).
Thus the localization proof needs no separate calculation in \(G_0\).
It works with an arbitrary locally finite normal \(p\)-group in the first reduction, using only finitely many twisting entries at once in the augmentation argument.
For complex coefficients choose a maximal subring of \(\mathbb C\) in which \(p\) is not a unit.
It is local by localization at any maximal ideal containing \(p\).
If \(z\) lies outside, the relation \(1=p\sum a_j z^j\) shows \(z^{-1}\) integral over the subring after dividing by \(1-p a_0\).
The finite module argument ensures \(p\) remains a nonunit there, so \(z^{-1}\) belongs to the subring.
This gives simultaneous reductions after separate scalar rescalings.

For marks with a metabelian subgroup of index at most \(k\), take a normal core of index at most \(k!\).
If finite orders divide a prescribed power \(p^a\), the maximum finite subgroup order in the quotient by the locally finite radical is bounded in terms of \(k,p^a\) and the marking length.
The space of all such virtually metabelian markings is effectively compact using bits for the finite quotient and the metabelian law on its kernel.
On its torsion-free part the local certificates for each finite list of supports are affirmative finite word patterns.
For every support size one searches over finite Følner sets that give strictly fewer boundary equations than the modular rank fraction.
For the remaining finite coefficient test it suffices to search for exclusion of nonzero annihilating vectors in characteristic \(p\) using polynomial ideals or to use that every limit pattern can be extended to a torsion-free elementary amenable group.
For effectivity one may enumerate inconsistency by formal polynomial identities, or simpler by the finite tables for fields and compactness as in C1584.
Use a similar search for the enlargements of support required by elimination.
The union of these good open sets and certificates of short torsion covers the whole compact family.
A finite subcover therefore gives a computable radius.

## A test beyond the series with a locally indicable quotient

To check the gain over C2659 take \(P_i=(\mathbb Z/i)^2\) and \(K_i\) the kernel of the free group on \(a,b\) mapping to the standard basis.
In \(F/[K_i,K_i]\) identify \(K_i^{\rm ab}\) with integral cycles on the square Cayley graph of \(P_i\).
Quotient by the invariant cycles, constant along all directed edges of either type, and call the result \(H_i\).
Their sublattice is saturated in the cycle lattice, so its quotient is free abelian.
If \(w\) has nonzero image in \(P_i\), its \(i\)-th power has exponent vector \(i\,{\rm exp}(w)\) outside \(i^2\mathbb Z^2\), the exponent vectors of invariant cycles.
This proves \(H_i\) torsion-free.
Its abelianization is finite because the exponent vectors killed are exactly \(i^2\mathbb Z^2\).

Let \(G_i=(C_2)^{P_i}\rtimes H_i\), with the action by the quotient, and use \(a,b,y=e_0[a,b]^i\), where \(e_0\) is the lamp at the origin.
These generate and give finite abelianization, and finite subgroup orders reach \(2^{i^2}\).
The groups are metabelian since their kernels over \(P_i\) are abelian.
For a fixed word the paths from the old letters contribute a bounded edge flow.
Each occurrence of \(y\) adds \(i\) copies of the plaquette at the current vertex and the negative occurrences subtract them.
Finite supported plaquette sums in the infinite square grid are independent by looking at an outermost edge.
At large \(i\) the required finite patch embeds and unused edges exclude any nonzero invariant flow.
A torsion element thus requires zero projection to \(H_i\), which on these words forces all signed lamp counts to vanish as integers.
This gives a torsion-free limit with an extra infinite cyclic lamp over each site of \(\mathbb Z^2\).

There is no uniform series of the type in C2659.
Finite abelianization rules out every nontrivial locally indicable top quotient.
The bottom index bound would leave bounded finite subgroup orders in a fixed number of generators.
Even without lamps the order of the holonomy tends to infinity, since the nonidentity translations of the plaquette are distinct in the cycle quotient.

## A two-generator version without an extra lamp

Take \(n=2^j\ge4,\ P=(\mathbb Z/n)^2\), and \(D=\langle(1,0),(0,n/2)\rangle\) of order \(2n\).
In the cycle lattice \(L\) of the grid let \(I=L^P\) and \(W=L^D\).
Both are saturated sublattices.
The ranks are \(2\) and \(n/2+1\), by the graph of \(D\)-orbits.
For any prime \(p\) form the quotient of the free two-generator path group by \(I+pW\) and the further quotient by \(W\).
An element of nonzero image in \(P\), of order \(m\) there, has \(m\)-th power with exponent vector in \(n\mathbb Z^2\setminus2n\mathbb Z^2\), since \(n\) is a power of two.
Every element of \(W\) has exponent vector in \(2n\mathbb Z^2\).
Thus the further quotient is torsion-free and all nontrivial torsion in the first is in \(W/(I+pW)\), an elementary abelian group of rank \(n/2-1\).
Every nonzero such flow costs at least \(2n\) letters because it has a whole \(D\)-orbit of equal nonzero coefficients.
The word \(a^n b^{n/2} a^n b^{-n/2}\) of length \(3n\) gives the two horizontal traversals and has nonzero class.
Both sequences converge to the free metabelian pair by flow equality on growing patches of the plane.
The abelianization in the first sequence is finite, since \(I\) already kills the exponent vectors \(n^2 e_1,n^2 e_2\).
There is no uniform series from C2659.
The construction is elementary even if one defines the initial group directly as the subgroup of the semidirect product of the edge lattice by \(P\) generated by the two edge steps.

## Linear size and radius in the explicit example

In fact the shortest nonidentity torsion word has length \(3n\).
A \(D\)-invariant cycle has constant horizontal coefficient on each row, equal on opposite rows, and its vertical coefficients are constant everywhere by the cycle condition.
A nonzero vertical flow costs at least \(n^2\) steps.
Otherwise a nontrivial torsion representative uses two opposite full rows and a closed trip between them.

Let \(r\) be the smaller dimension of a word matrix with entries of word length at most \(l\) over the free metabelian pair.
There is an absolute \(C\) such that \(n>Crl\) suffices for exact rank transfer to \(G_n\).
Indeed the action on the plane gives a free abelian normal subgroup of cycles, and a section \(\widehat u=a^{u_1}b^{u_2}\) of \(\mathbb Z^2\).
Use the field of fractions of the complex group ring of cycles as coefficient field on the left.
In this form all \(X\) entries use translates of length at most \(l\), with coefficient cycles in the radius \(l\) box.

Choose an invertible submatrix of the full rank \(j\le r\) on the limit, using the domain and amenability.
For each of its \(j\) columns, eliminate all other columns by a row of \(j\) multipliers with coefficients in the field and translation support a square \(S\) of radius \(4rl\).
Such a row exists because
\[
                 j|S|>(j-1)|S+[-l,l]^2| .
\]
The remaining scalar is nonzero.
All the equations only involve translations of input cycles by \(S\) and section defects at sums of points in \(S\) and \([-l,l]^2\).
Thus the scalar field may be taken on the enlarged box of radius \(4rl+l\), and clearing common coefficient denominators on the left gives actual group-ring entries without increasing that box.

The map to \(G_n\) is a homomorphism, and \(Q_n\) separates even the unbounded coefficients in the box.
Indeed a cycle confined there cannot project to \(W\) since an unused horizontal coordinate excludes a full row, and all vertical edges also have an unused coordinate.
Thus the remaining scalar maps to a nonzero scalar with support distinct in \(Q_n\).
C2664 with \(m=1\) and KLM88 on \(Q_n\) make it injective on \(G_n\).
This gives rank at least \(j\).
For each extra row, annihilate the selected \(j\) columns on \(j+1\) rows by the same construction.
The coefficient of the extra row is nonzero by injectivity of the minor and all other columns vanish in the relation since the minor has full rank on the limit.
The nonzero pivot transfers as before, giving the reverse inequality.
The same reasoning covers the adjoint, so all singular atoms compare by applying this to the smaller Gram matrix shifted by a scalar.
Sharpness up to constants follows from the length \(3n\) torsion word, or by writing the word as a cyclic product of pieces of length at most \(l\) and using the first-order propagation system.

Use \(S\) of radius \((2r-1)l\) in the maximum norm, so its enlargement through products has radius \(2rl\).
At rank \(j=r\) no upper relation is needed.
Otherwise \(j+1\le r\), so the same dimension comparison works for both kinds of multiplier, since \((2r/(2r-1))^2<r/(r-1)\) for \(r>1\).
Thus \(n>4rl\) suffices for rank transfer and \(n>8rl\) for all singular atoms.

For distribution functions take the tensor lift by the translations of \(P\) on itself at both markings.
The normalized laws do not change, since the identity coefficient forces identity permutation in that case.
Keep only the input positions with both coordinates between \(l\) and \(n-1-l\) inclusive.
All traced paths of arbitrary Gram powers in this restriction stay within the planar square, since each factor starts or ends in that interior.
No closed flow can be nonzero in \(W\) without a horizontal or vertical wrap edge, so both restricted laws coincide.
The two upper singular counts are then bounded below by the common count and above by it plus the lost input dimension.
This gives a bound \(4rl/n\) on the difference of distribution functions using the adjoint if needed.

## Eliminating the hidden series from the algorithm

Start with groups having a normal metabelian subgroup of bounded finite index and finite orders dividing \(p^a\).
Close under a fixed finite number of extensions with upper quotient families as in C2659, assuming effective enumerability of the forbidden patterns.
An intersection of the series with a test subgroup preserves every hypothesis.
The space of marked diagrams recording the membership bits of the subgroups is effectively compact.
At the bottom choose a normal core of index at most \(k\) and use the largest locally finite normal subgroup as the kernel of C2665.
It suffices to record the good patterns of C2665 with identical group and quotient answers, and forbid torsion to the maximum length of the words compared.
The finite patterns then work on the original group with no supplied quotient.

At higher steps apply C1582–C1583 with \(\delta=1\) and the shorter result on the tuples of kernel words.
A single radius for absence of torsion suffices in the original marking, by multiplying the radii below by upper bounds for the lengths of those words.
This gives a finite rank table on decorated groups, with algebraic tests on real and imaginary parts of the parameters.
Two possible formulas can be compared on the whole parameter space by real elimination.
The compact sets of underlying markings giving genuinely different rank functions are disjoint, since both compute the actual rank on every covered group.
One can search for disjoint finite word covers of these finitely many projected sets, using emptiness tests on the effectively closed tables.
Hence there is an algorithm using only the ordinary word pattern and parameter tests, even when no series is provided.
