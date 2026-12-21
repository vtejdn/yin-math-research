---
author: Yin
---
# Uniform modular ranks from the determinant bound without finite models

The determinant bound supplies ranks modulo prime powers.
Their construction need not specify unique ranks at a fixed modulus.
Nevertheless, as the modulus grows, all choices agree to vanishing error at every fixed matrix size and word bound.
The coefficients can be selected after the ranks, in arbitrary finite commutative chain rings of the given characteristic.
In particular one can test the complex rank lattice of a group satisfying the determinant bound by ranks over finite fields of increasing characteristic.

I developed this comparison for Yin on 21 December 2026 UTC for [A0001](../tasks/Yin_T_A0001_v1.md#contract), [A0005](../tasks/Yin_T_A0005_v1.md#contract) and [A0008](../tasks/Yin_T_A0008_v2.md#original-question).
It uses [C1140](Yin_C_A1140_v1.md#statement) for the group tests and [C1136](Yin_C_A1136_v1.md#scalar-extension) for the scalar ring.
The argument on an abelian subgroup uses a lattice of multiples as in [C680](Yin_C_A0680_v1.md#the-first-rank-in-nilpotency-class-at-most-two), here at just one precision.
On a finite cyclic subgroup a small polynomial bounds the weight on each separate field factor.
To handle ramification I use the Galois action on a residue field in characteristic zero and the approximation estimate of [Ax70](../audits/literature/Ax70/readme.md#unaudited-discovery-overview).

## Statement

### Ranks at one modulus

Use regular rank \(r_G\) with the summed group trace and logarithmic Fuglede–Kadison determinant \(\mathcal P_G\) omitting zero, with zero padding for rectangles.
Assume \(D(G)\), meaning nonnegativity of \(\mathcal P_G(H)\) on every integral group matrix \(H\).
For \(q=p^a\) with \(p\) prime and \(a\ge1\) set \(S=\mathbb Z/q\).
Use any normalized Sylvester matrix rank \(\rho\) on \(S[G]\) satisfying
\[
       0\le r_G(H)-\rho(H\bmod q)
                         \le\frac{\mathcal P_G(H)}{\log q}
                     \qquad(H\text{ over }\mathbb Z[G]).           \tag{1}
\]
Such ranks exist by [C663 (1)–(2)](Yin_C_A0663_v1.md#decision-full-reviewed-scope), by averaging the first \(a\) increments.
We require no compatibility with a rank at any other modulus.

Let \(T\) be any finite commutative chain ring of characteristic \(q\), so its ideals form a chain.
Write \(\mathfrak m\) for the maximal ideal and \(b\) for the length, so \(\mathfrak m^b=0\ne\mathfrak m^{b-1}\).
Write \(\nu_T(x)=j/b\) for \(x\in\mathfrak m^j\setminus\mathfrak m^{j+1}\) and \(\nu_T(0)=1\).
This includes \(S\), all finite fields, truncated polynomial rings over them and quotients of rings of integers in finite extensions of \(\mathbb Q_p\).

Here is the normalized rank \(\rho_T\) used over \(T[G]\).
Choose an \(S\)-module presentation \(S^u\xrightarrow{Q} S^r\rightarrow T\rightarrow0\).
For \(X\) of size \(m\)-by-\(n\) lift its action by multiplication on the coefficient module to an \(mr\)-by-\(nr\) matrix \(Y\) over \(S[G]\), using \(r\) coordinates for each copy.
Use the relation matrix \(Q_m\) consisting of \(m\) copies of \(Q\).
Put
\[
            \rho_T(X)=
       \frac{\rho([\,Y\ \ Q_m\,])-\rho(Q_m)}{r-\rho(Q)}.
\]
We prove independence of choices below.
For \(T\) free of rank \(d\) over \(S\) this just uses multiplication matrices and division by \(d\).
On scalar matrices the resulting rank is image length divided by \(b\), in particular \(1-\nu_T(x)\) on single elements.
For nonfree \(T\) its restriction to \(S[G]\) can involve lower precisions.

### Comparison at moving coefficients

For any positive integers \(g,k\) and any \(\epsilon>0\) there is an \(l\) with the following property.
Let \(G_1,G_2\) be groups satisfying \(D\), with \(g\) marked generators, and with the same relations through word length \(l\).
Take \(q\ge l\), a common \(T\) as above of **any cardinality**, and any two choices \(\rho_j\) in (1) on the respective groups.
For every matrix \(X\) of at most \(k\) rows and columns over \(T\) with word labels of length at most \(k\), allowing inverses, one has
\[
              \boxed{\quad |(\rho_1)_T(X)-(\rho_2)_T(X)|
                                    \le\epsilon .\quad}             \tag{2}
\]
In particular this holds on a single group with different choices in (1).

Suppose that \(G_i\) satisfying \(D\) converge as marked groups to \(G\), so each word relation eventually has the same truth value as in \(G\).
Take \(q_i\rightarrow\infty\), ranks and extensions as above, and tuples \(z_i\) of scalar coefficients in \(T_i\).
Let \(Z(z)\) be a fixed word matrix polynomial over the integers in the scalar slots.
If \(z_*\) is a complex tuple such that for every integer polynomial \(f\)
\[
                 \nu_{T_i}(f(z_i))\ \longrightarrow\
                             1_{\{f(z_*)=0\}},
\]
then
\[
                  (\rho_i)_{T_i}(Z(z_i))
                           \longrightarrow r_G(Z(z_*)).             \tag{3}
\]
This gives convergence for fixed \(p\)-adic integral coefficients at growing precision to the rank at any complex embedding of their coefficient field.
The assumption on polynomial values is used only in (3).

### Testing the lattice

Let \(D(G)\) hold.
For a positive integer \(h\) the following are equivalent.

* The regular ranks of complex group matrices on \(G\) all lie in \(h^{-1}\mathbb Z\).
* At each bounded matrix size and fixed finite word support, the distances of the values \(\rho_T(X)\) to \(h^{-1}\mathbb Z\) tend uniformly to zero as the primes tend to infinity, with \(q=p\), all finite fields \(T\) in that characteristic, all coefficients and all choices in (1).

For the reverse implication it suffices to take one choice at each of any unbounded sequence of primes.
In particular the test includes \(h=1\) and, for bounded torsion, the least common multiple of the orders of finite subgroups.
The test does not assert discreteness at fixed primes or resolve the rank lattice question.

## Argument

### Chain rings and restriction of scalars

By [the block argument of C663](Yin_C_A0663_v1.md#changing-the-precision-without-a-new-choice-of-ranks), the ranks of \(p^j\) for \(0\le j\le a\) are convex in \(j\).
The chord joining one to zero is a lower bound as well by (1).
Thus \(\rho\) on scalar matrices over \(S\) is normalized image length, by pivoting at an entry of least order and repeating.
In particular \(r-\rho(Q)=\log_p|T|/a>0\).

The numerator in the definition is independent of the chosen lifts, since the columns together with the relations generate the same image, so each matrix factors through the other.
For two choices of generators of \(T\) use the combined generators.
After a scalar basis change the extra ones map to zero.
Adjoin their identity block to the relations and use zero lifts on the extra coordinates.
The two ranks being subtracted increase by the same amount, since the maps on the original coordinates and the identity on the extra coordinates use disjoint rows.
The same reasoning applies to the denominator, and it is immaterial which generators of the relation module are used.
This proves independence without a flatness hypothesis.

We give details of the local field facts used below.
On a finite extension \(L/\mathbb Q_p\) of degree \(d\), the absolute value given by the \(d\)-th root of the \(p\)-adic absolute value of the determinant of multiplication is multiplicative and equivalent up to constants to any coordinate maximum norm.
Indeed on the compact coordinate unit sphere the determinant is continuous and never zero, and one can rescale by \(\mathbb Q_p^\times\).
Compactness here follows by successive selection of digits.
The ultrametric inequality follows by expanding \((x+y)^n\), bounding the coordinate norm by the largest term, using the norm comparison and taking \(n\)-th roots.
This absolute value is compatible with towers by taking a basis over the intermediate field.
It is Galois invariant on an algebraic closure.
Write \(v_p(p)=1\) for the associated valuation, with \(v_p(0)=+\infty\).
In \(L\) the value group is \(e^{-1}\mathbb Z\) for some \(e\mid d\).
The valuation ring \(O_L\) is a free \(\mathbb Z_p\)-module of rank \(d\), since it lies between two full coordinate lattices, and is a discrete valuation ring by choosing an element \(\pi\) of value \(1/e\).
For a finite extension of \(L\) its ring of integers is likewise free over \(O_L\) of rank the extension degree.
Here finite generation follows already from the \(\mathbb Z_p\)-generators and freeness follows by elimination over a discrete valuation ring.
For instance one can clear denominators of finitely many generating columns in field coordinates and diagonalize at pivots of least order.

We can realize
\[
                    T=O_L/\pi^b O_L,\qquad
                   \lambda=\frac b{ea}\in[1/2,1].                 \tag{4}
\]
To see this directly, the maximal ideal of the finite chain ring is generated by a single element \(\varpi\), since it is a largest principal proper ideal.
Its powers decrease strictly until zero, since equality at a step would give \(\varpi^j(1-\varpi t)=0\) for some \(t\), and the parenthesis is a unit.
Lift a generator of the finite residue field over \(\mathbb F_p\) to a root in \(T\) of a monic lift of its minimal polynomial over \(\mathbb Z_p\).
For the generator one can take a generator of the multiplicative group, which is cyclic since its exponent is attained by multiplying its prime power parts and a polynomial of that degree bounds the group order.
The minimal polynomial is separable since Frobenius on the finite field is bijective, and Newton corrections with unit derivative square the error ideal.
The free quotient \(U\) of \(\mathbb Z_p[x]\) by this monic lift maps to \(T\).
It is a discrete valuation ring with uniformizer \(p\), since it is complete and separated for powers of \(p\), has field reduction and is free over \(\mathbb Z_p\).
After extracting the minimum order of the coordinates of a nonzero element, its residue is nonzero and the inverse lifts by a geometric series.
Every element of \(T\) can be written as a polynomial in \(\varpi\) with coefficients from \(U\), by successive residue subtraction.

If \(p\ne0\) in \(T\), write \(e<b\) for the order of \(p\) in \(\varpi\), so \(e(a-1)<b\le ea\).
We have \(\varpi^e=p h(\varpi)\) for a polynomial with unit constant coefficient.
One can take \(\deg h<e\), by replacing powers of degree at least \(e\) on the right using the original relation repeatedly, each step on a term gaining a factor \(p\), until \(p^a=0\).
When \(p=0\) take \(e=b\) and \(h=1\).
In each case \(U[x]/(x^e-p h(x))\) is a discrete valuation ring with uniformizer \(x\).
Indeed the quotient is free over \(U\), complete and separated for powers of \(p\), and its reduction modulo \(p\) is a truncated polynomial ring over the residue field.
Thus \(h(x)\) is a unit, \(x^e\) generates the same ideal as \(p\), and every nonzero element is a power of the non-zero-divisor \(x\) times a unit by extracting its order.
It is \(O_L\) in its fraction field, since its elements are integral by finite freeness, its units have valuation zero and \(v_p(x)=1/e\).
Reduction modulo \(x^b\) maps onto \(T\) with equal cardinalities by counting the successive residue layers.
This proves (4).

Write \(\rho_L\) for the rank using the free ring \(O_L/p^a O_L\) and normalized multiplication matrices.
This is a Sylvester rank by the defining axioms, compatible with towers by bases and invariant under isomorphisms over \(\mathbb Q_p\).
On a scalar \(y\in O_L\) its value is
\[
                  1-\min\{1,v_p(y)/a\},
\]
by counting the equal layers in the scalar module.
For a matrix \(X\) over \(T[G]\) and any lift \(\widetilde X\) to this free ring over the group, one has
\[
               \rho_T(X)=\lambda^{-1}
                  \rho_L(\pi^{ea-b}\widetilde X).                  \tag{5}
\]
Indeed use the presentation by multiplication by \(\pi^b\).
In the rank \(\rho_L\) put \(P=\pi^b I_m\) and \(J=\pi^{ea-b}I_m\), so \(JP=0\) and their ranks sum to \(m\).
For \(W=[\,\widetilde X\ \ P\,]\) the rank of \(JW\) is at least \(\rho_L(W)-\rho_L(P)\) by the product inequality.
The opposite bound follows by applying the triangular inequality to the block matrix with first row \((P,\widetilde X)\) and second row \((0,J\widetilde X)\), of rank \(\rho_L(W)\).
This proves (5), which is a normalized rank since the scalar multiplier is central, kills the ambiguity, and can be put on either factor in a product.
The block axioms follow by applying them before rescaling.
The same scalar computation and diagonalization give the assertion about image length.

### Passing to a single group and a scalar ring

We first take \(T_i=S_i\).
In a failure of (2) with \(l\rightarrow\infty\), pass to a common marked limit by stabilizing the relations on each ball, which gives a quotient of the marked free group.
Use the same notation as in (3) for either sequence.
For a single given sequence in (3) there is no need to extract the marked limit.
The argument will pass from the rings \(S_i\) to the full algebraic closures before returning to \(T_i\).
By [C476 (3)](Yin_C_A0476_v1.md#decision-reviewed-complex-ranks), \(D(G)\) holds and regular ranks converge on every fixed integral matrix.
We use nonprincipal ultralimits after passing as necessary to a subsequence of constant or increasing lengths \(a_i\).

Apply [the scalar construction of C1137](Yin_C_A1137_v1.md#the-ring-of-moving-scalars) to obtain the truncated valuation ring \(A\), value function \(\nu\) and coefficient field \(k\) in characteristic zero.
We recall the features needed below.
The ultraproduct of the scalar rings maps to \(A\) with kernel those elements of limiting value one.
Its image generates \(A\) by inverting elements of limiting value zero.
All nonzero elements of \(k\) have value zero, and this field has cardinality at most the continuum since the fraction fields used here do.

An ultralimit of the ranks defines a rank \(\sigma\) on \(A[G]\) with scalar values \(1-\nu\).
Indeed the finitely many relations in any matrix calculation hold eventually.
Pass to the scalar rank quotient and clear central denominators as in [C1137](Yin_C_A1137_v1.md#the-rational-restriction).
Its restriction to \(\mathbb Q[G]\) is \(r_G\) since the right side of (1) tends to zero on every fixed integral test.
The numerators are uniformly bounded above by the fixed size times the positive part of the logarithm of a fixed norm bound.

We next show that its restriction to \(k[G]\) is also \(r_G\) for the basic rings \(S_i\), using the tests of C1140 with an embedding of \(k\) into \(\mathbb C\).
Such an embedding exists by matching a transcendence basis with an independent subset and taking algebraic closures.


### Two tests over the ground field

Let \(B\le G\) be a finitely generated free abelian subgroup.
Represent basis elements by fixed words.
They commute eventually in \(G_i\), and each fixed finite set of labels in \(B\) embeds eventually.
Take a nonzero polynomial over \(k[B]\) supported on a finite set \(F\).
Clearing a scalar denominator of value zero in \(A\), represent it by polynomials \(f_i\) over \(S_i\) on this support.
At least one coefficient has limiting value zero.
Divide the representatives by the common minimum power \(p_i^{j_i}\) of the prime, so some coefficient of \(f'_i\) is a unit.
This does not change the limiting rank since \(j_i/a_i\longrightarrow0\) along the ultrafilter.
All such choices need be made only on a set belonging to the ultrafilter.

Fix a finite nonempty box \(Y\) in \(B\) and put \(n=|Y|\), \(m=|YF|\).
The \(n\) translates \(yf'_i\) for \(y\in Y\) are independent modulo \(p_i\) on these \(m\) coordinates since a Laurent polynomial ring over a field is a domain.
They have a unit minor of order \(n\), so their span modulo \(q_i\) has size \(q_i^n\).
The inverse image of this span in \(\mathbb Z^m\) has index \(q_i^{m-n}\).
Two of the integer vectors in the box from \(0\) to \(\lfloor q_i^{1-n/m}\rfloor\) in each coordinate agree modulo this lattice.
Their difference gives a nonzero integral group element \(c_i\) supported in \(YF\) of height at most \(q_i^{1-n/m}\) whose reduction is a left multiple of \(f'_i\).

For this fixed \(YF\) we have \(r_{G_i}(c_i)\longrightarrow 1\) even though \(c_i\) varies.
Indeed for each fixed large box \(Z\) in \(B\), the vectors \(c_i z\), \(z\in Z\), are independent for large \(i\) by the same domain argument in characteristic zero and injectivity on \(YFZ\).
The range projection of left convolution by \(c_i\) has constant diagonal \(r_{G_i}(c_i)\).
Its compression to \(YFZ\) therefore gives
\[
                        |YFZ|r_{G_i}(c_i)\ge |Z|.
\]
Increasing \(Z\) gives the assertion.
Since the operator norm of \(c_i\) is at most \(m q_i^{1-n/m}\), (1) yields
\[
           \lim_\omega \rho_i(f'_i)
                  \ \ge\ \lim_\omega \rho_i(c_i\bmod q_i)
                  \ \ge\ n/m .
\]
Increasing \(Y\) proves rank one.
The box ratios used here tend to one by taking consecutive integer intervals of equal increasing length in the basis directions.

Next let \(C_h\le G\) be cyclic of order \(h\) with generator represented by \(t\), of order \(h\) eventually in the approximating groups.
Let \(f\mid x^h-1\) be a rational monic irreducible factor of degree \(d\), with idempotent \(e_f\) selecting that factor.
Its rank is \(d/h\) by the rational restriction and the finite cyclic regular representation.
For a monic irreducible factor \(g\mid f\) over \(k\) of degree \(c\), let \(e_g\) be its idempotent over \(k\).
Form the \(c\)-by-\(d\) matrix of coordinates of \(1,x,\ldots,x^{d-1}\) in \(k[x]/g\).
Clear a common scalar denominator of value zero in \(A\) and take representatives over \(S_i\).
There is a nonzero integer polynomial \(u_i\) of degree less than \(d\) with coefficients bounded by \(q_i^{c/d}\) whose column is killed by this representative modulo \(q_i\).
Indeed the corresponding nonnegative box contains more than \(q_i^c\) vectors, so take a difference.
For the polynomial \(u\) of their coefficient classes in \(A\) we have \(u(t)e_g=0\), since the coordinate identity holds after clearing a unit.

Take an integer \(N\ge1\) clearing the fixed rational coefficients of \(e_f\).
The integral element \(H_i=N e_f u_i(t)\) has rank \(d/h\) since \(u_i\) cannot be divisible by \(f\).
The idempotent is an orthogonal projection in the regular complex representation.
Consequently
\[
      \mathcal P_{G_i}(H_i)\le \frac dh\log(N d q_i^{c/d}),
      \qquad
      \frac{d-c}h\le \sigma(N e_f u(t))
              \le \sigma(e_f-e_g)=\frac dh-\sigma(e_g).
\]
Here (1) gives the lower bound on \(\sigma\), and the last equality uses rank additivity on orthogonal idempotents, by splitting their direct sum.
Thus \(\sigma(e_g)\le c/h\), with equality by summing over the factors of \(f\).
This gives every required weight and proves the assertion on \(k[G]\) by [C1140](Yin_C_A1140_v1.md#decision-reviewed-subgroup-tests).

### Invariant residues

Use the valuation rings of the full algebraic closures \(\overline{\mathbb Q}_{p_i}\) modulo \(p_i^{a_i}\).
The ranks \((\rho_i)_L\) on finite subextensions give a single rank at each \(i\) by compatibility with towers.
The rank is invariant under every element of the absolute Galois group.
Repeat the scalar construction, again using \(v_{p_i}/a_i\), now writing \(O'\) for the limiting valuation ring, \(A'=O'/\{v\ge1\}\) and \(k'\) for the residue field.
The value group is \(\mathbb R\) even for bounded \(a_i\), since rational values with arbitrary denominators are available.
In clearing negative values use elements of exactly the required opposite valuation.
The Newton argument in C1137 uses neither discreteness nor completeness of the individual fields.
Thus \(A\) embeds in \(A'\), with the corresponding embedding of residue fields, and we may choose a section of \(k'\) extending the earlier field lift of \(k\).
The same cardinality bound holds.
The field \(k'\) is algebraically closed.
Indeed a monic polynomial over it can be lifted coefficientwise to monic polynomials in the algebraic closures, and any chosen roots have limiting order at least zero by the monic equations.
For a polynomial of degree \(n\), a nonzero root has order at least the minimum of the orders of its lower coefficients divided respectively by \(n-j\) in degree \(j\), by comparison of the leading term.
Reduction gives a root.

Let \(\Gamma\) be the group acting by all sequences of Galois automorphisms.
It acts on \(A'\) and on its residue field, and preserves the limiting rank \(\sigma'\) on \(A'[G]\).
The section need not be equivariant.
The fixed field in the residue field is exactly
\[
                              (k')^\Gamma=k.                       \tag{6}
\]
Indeed if \((z_i)\) represents a fixed residue, choose at each \(i\) a conjugate minimizing \(v_{p_i}(z_i-\gamma_i z_i)\).
These minima divided by \(a_i\) have strictly positive ultralimit, since the sequence of minimizers acts trivially on that residue.
By [Ax70, Proposition 1, p. 422](../literature/pdf/Ax70.pdf#page=6) we can approximate each \(z_i\) by an element of \(\mathbb Q_{p_i}\) with loss in unscaled precision at most \(p_i/(p_i-1)^2\).
This loss divided by \(a_i\) tends to zero since \(q_i\rightarrow\infty\), proving (6).

Here is the estimate in this application, following [Ax's divided derivative argument](../audits/literature/Ax70/readme.md#yin).
Suppose the minimum for \(z\) is \(c\) at prime \(p\), and \(z\) has degree \(n\) with \(v_p(n)=h\).
If \(h=0\), the average of its conjugates lies in \(\mathbb Q_p\) with error of order at least \(c\).
This includes the case \(z\in\mathbb Q_p\) directly.
Otherwise put \(j=(p-1)p^{h-1}\).
For the monic minimal polynomial take the coefficient of \(Y^{n-j}\) in its expansion at \(X+Y\).
As a polynomial in \(X\) this has degree \(j\) and leading coefficient \(\binom nj\) of valuation one, since \(v_p(n-l)=v_p(l)\) for \(1\le l<j\) and \(v_p(j)=h-1\).
Its value at \(z\) has order at least \(jc\) by expansion in the conjugate differences.
A root \(y\) therefore satisfies \(v_p(z-y)\ge c-1/j\), by the product of the distances from the roots.
All conjugates of \(y\) are within this same precision of \(y\) by the ultrametric inequality and Galois invariance.
The degree of \(y\) is at most \(j<p^h\), so the exponent of \(p\) in the degree decreases.
The total loss is bounded by \(\sum_{h\ge1}1/((p-1)p^{h-1})=p/(p-1)^2\).

### Descent from invariant measures

For a free abelian \(B\) as above, apply [C1139](Yin_C_A1139_v1.md#central-scalars-and-rank-distance) with regular ring \(\mathbb Q\) to the commutative ring \(A'[B]\).
Its primes correspond to those of \(k'[B]\), since the ideal of coefficients of positive value is nil, each finite list of such coefficients being nilpotent together.
The measure \(\mu\) of \(\sigma'\) on these primes is \(\Gamma\)-invariant by its values on principal opens.
For every nonzero \(f\in k[B]\),
\[
                \mu\{\mathfrak p:f\in\mathfrak p\}=0,
\]
because the lift of every power through the original section has rank one by the ground field test.

Suppose this probability were positive for some nonzero \(f\in k'[B]\).
In the coordinate space on its finite support take a subspace \(V\) of largest dimension among those with \(\mu\{\mathfrak p:V\subseteq\mathfrak p\}>0\).
Such events are measurable by using finite bases, and \(\dim V\ge1\).
Distinct translates of \(V\) have events with pairwise null intersections, since their sum is larger.
All these events have the same positive probability, so the orbit of \(V\) is finite.
Choose a nonzero row of its reduced row echelon basis in a fixed ordering of the support.
This polynomial has finite orbit too, by uniqueness of the basis.
The product of its distinct translates is nonzero and belongs to \(k[B]\) by (6).
It belongs to every prime containing \(V\), a contradiction.
It follows that any element of \(A'[B]\) whose reduction is nonzero has rank one, since its principal open has full measure and the limiting ranks of powers are at most the original rank.

In \(A'[C_h]\), idempotents lift uniquely from \(k'[C_h]\).
Existence follows from the section, and two commuting idempotents with the same reduction agree since their two cross differences \(e(1-f),f(1-e)\) are nilpotent idempotents.
The roots in \(k'\) of any irreducible factor of \(x^h-1\) over \(k\) form a single \(\Gamma\)-orbit, since the monic polynomial of any orbit has coefficients fixed by \(\Gamma\).
Thus the ranks of the lifted primitive idempotents are equal within each such factor.
Their sum has the ground field weight already proved, so every root has weight \(1/h\).

These arguments together with the rational restriction give
\[
                        \sigma'|_{k'[G]}=r_G                       \tag{7}
\]
by C1140, using any embedding of \(k'\) into \(\mathbb C\).
In particular no choice of residue section changes the calculation, since the two subgroup tests just obtained work for any section.

### Determination on the full ring

Choose an embedding of \(k'\) with image invariant under conjugation by matching a transcendence basis with an algebraically independent subset of the reals and using its relative algebraic closure in \(\mathbb C\).
There are enough real parameters since the field has cardinality at most the continuum and the transcendence degree of \(\mathbb R\) is the continuum, by counting finite expressions and algebraic roots.
Use the actual star-regular closure \(E\) of \(k'[G]\) inside \(L^0(\mathcal N(G))\).
The map from \(k'[G]\) is a ring epimorphism by [JZ19, Proposition 6.1](../audits/literature/JZ19/Yin_U001.md#epic-rank-linearization).
By [C1040 (2)](Yin_C_A1040_v1.md#arbitrary-other-factors) and (7), the rank \(\sigma'\) extends to \(E\otimes_{k'}A'\) with the actual rank on \(E\).
The latter restriction and the scalar values \(1-\nu\) determine a unique such rank by [C1136 (1)](Yin_C_A1136_v1.md#scalar-extension).
Thus the two limits in a failure of (2) agree on the entire ring \(A'[G]\).

For (2) take the same realizations (4) and lifts of coefficient slots for the two groups.
In (5) use the same scalar multipliers.
All resulting matrices have a fixed number of slots and bounded word lengths, and the factors \(\lambda_i^{-1}\) are at most two.
The two ranks therefore have equal ultralimits in (5), which precludes a fixed positive discrepancy.
This proves (2).

### Identifying the characteristic zero limit

Write \(\lambda=\lim_\omega\lambda_i\) and \(\gamma\in A'\) for the class of the multipliers in (5), of value \(1-\lambda\).
Equation (5) corresponds to the rank \(\lambda^{-1}\sigma'(\gamma X)\) on matrices over
\[
                    A'_\lambda[G],\qquad
                  A'_\lambda=O'/\{v\ge\lambda\}.
\]
It is well defined since multiplication by \(\gamma\) kills all lift differences, and is a normalized rank by the argument of (5).
For a matrix \(X\) over a section of \(k'\) we have
\[
                          \sigma'(\gamma X)=\lambda r_G(X).        \tag{8}
\]
Indeed use the extension to \(E\otimes_{k'}A'\) for this section.
Over the regular ring \(E\), \(X\) and the projection onto its image factor through each other by inner inverses, and the same holds after scalar multiplication.
For every projection \(P\) of size \(m\) over \(E\), the rank of \(\gamma P\) is at most \(\lambda r_G(P)\).
To see this, choose elements of valuation \(1/N\) in \(O'\) for increasing \(N\).
For each such element \(u\) the rank of \(u^jP\) is convex in \(j\) between \(0\) and \(N\) by the same block argument as for the powers of \(p\).
Use \(j=\lfloor N(1-\lambda)\rfloor\), so \(\gamma\) is divisible by \(u^j\), and take the limit.
The complementary projection satisfies the same estimate, and the two ranks sum to \(m\lambda\) by splitting the idempotents.
This proves (8).

Under the hypotheses of (3) the slots in \(A'_\lambda\) generate a subalgebra over \(\mathbb Q\) in which every nonzero element has value zero.
Indeed the order of a polynomial in the lifted slots, truncated at \(\lambda_i\) in the normalization by \(a_i\), is \(\lambda_i\) times its value \(\nu_{T_i}\).
Inverting the nonzero elements gives a subfield identified with \(\mathbb Q(z_*)\).
We can choose a section of \(k'\) whose image in \(A'_\lambda\) contains this subfield with its given representatives.
First lift a transcendence basis of this subfield arbitrarily to \(O'\).
In extending the field lift by a simple algebraic root, the Newton argument gives a root in \(O'\) of the lifted polynomial with the prescribed residue.
Its image in \(A'_\lambda\) must be the given root there, since the divided difference at the two roots is a unit by simplicity in the residue field.
This lifts the subfield, and the same construction extends it to a section of all of \(k'\).

Apply (8) to the slot matrix over this section.
The complex embedding there gives the same rank as the stipulated tuple by [C476](Yin_C_A0476_v1.md#decision-reviewed-complex-ranks).
This proves (3) on every ultralimit after the possible subsequence choices, hence for the sequence.

### Lattice comparison

Work on the finitely generated subgroup of each test.
Restriction preserves regular rank by right cosets, and preserves (1) since the spectral measures of the integral tests are unchanged.
If uniform convergence to the lattice fails, take tests bounded away from it with the primes tending to infinity.
After fixing matrix dimensions and word slots, stabilize the countably many integer polynomial zero tests on the coefficients by a subsequence.
The polynomials eventually zero give a prime ideal disjoint from the nonzero integers.
The fraction field of the quotient embeds into \(\mathbb C\), giving a tuple as in (3) since over fields \(\nu_T\) records exactly vanishing.
This contradicts the complex lattice hypothesis.

Conversely, for any complex tuple and any prescribed unbounded sequence of primes we can match its zero and nonzero tests over finite fields along a subsequence, by [the specialization argument of C1134](Yin_C_A1134_v1.md#identifying-the-limit-at-moving-slots).
For each finite list, use multiplication matrices over a rational function field for the coefficients and the inverses of all required nonzero values.
Avoiding finitely many denominator polynomials is possible over the algebraic closure for every sufficiently large prime.
Joint eigenvalues then give the required tests in a finite extension.
Apply this to increasing lists and use (3) and closedness of the lattice.

## Current assessment

[Selected decision](#decision-reviewed-chain-rings)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-21T19:08 |
| status | open |
| reason | Inspect the two ground field tests, passage to all ramification indices, descent of the invariant measure and identification of the moving limit. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Rank definition, comparison (2), limit (3) and both lattice implications. |
| argument | [Argument](#argument) | Restriction of scalars, the lattice arguments, Galois descent, regular extension and truncation. |
| dependency | [C663](Yin_C_A0663_v1.md#decision-full-reviewed-scope) | Existence in (1) and convexity for scalar powers. |
| dependency | [C476](Yin_C_A0476_v1.md#decision-reviewed-complex-ranks) | Marked limits under the determinant bound and independence of characteristic zero embeddings. |
| dependency | [C1137](Yin_C_A1137_v1.md#decision-reviewed-large-moduli) | Construction of the limiting valuation field, Newton lifts, scalar localization and passage to a rank on a marked limit. |
| dependency | [C1140](Yin_C_A1140_v1.md#decision-reviewed-subgroup-tests) | The three tests over characteristic zero fields. |
| dependency | [C1139](Yin_C_A1139_v1.md#decision-reviewed-central-rows) | Invariant probability on primes of a commutative ring from limits of powers. |
| dependency | [JZ19](../audits/literature/JZ19/Yin_U001.md#epic-rank-linearization) | Proposition 6.1 for the actual star-regular closure over a conjugation-stable field. |
| dependency | [C1040](Yin_C_A1040_v1.md#decision-reviewed-base-change) | Extension to the tensor product over the coefficient field. |
| dependency | [C1136](Yin_C_A1136_v1.md#decision-reviewed-valuation-product) | Uniqueness given the regular and scalar ranks in the real value group case. |
| dependency | [C1134](Yin_C_A1134_v1.md#decision-reviewed-field-uniformity) | Specialization of a finite list of zero and nonzero tests at all sufficiently large primes. |

### Decision reviewed-chain-rings

| Field | Value |
| --- | --- |
| date | 2026-12-21T19:16 |
| status | proved |
| reason | The independent inspection confirms (1)–(8), including arbitrary ramification and the two lattice implications. The direct presentation in (4) agrees with the [chain ring references](../audits/literature/Hon09/readme.md#yin), and the [local norm and lifting check](../audits/literature/Voi21/Yin_U002.md#voi21-u002) distinguishes the simple roots used here. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Rank definition, comparison (2), limit (3) and both lattice implications. |
| argument | [Argument](#argument) | Restriction of scalars, the lattice arguments, Galois descent, regular extension and truncation. |
| dependency | [C663](Yin_C_A0663_v1.md#decision-full-reviewed-scope) | Existence in (1) and convexity for scalar powers. |
| dependency | [C476](Yin_C_A0476_v1.md#decision-reviewed-complex-ranks) | Marked limits under the determinant bound and independence of characteristic zero embeddings. |
| dependency | [C1137](Yin_C_A1137_v1.md#decision-reviewed-large-moduli) | Construction of the limiting valuation field, Newton lifts, scalar localization and passage to a rank on a marked limit. |
| dependency | [C1140](Yin_C_A1140_v1.md#decision-reviewed-subgroup-tests) | The three tests over characteristic zero fields. |
| dependency | [C1139](Yin_C_A1139_v1.md#decision-reviewed-central-rows) | Invariant probability on primes of a commutative ring from limits of powers. |
| dependency | [JZ19](../audits/literature/JZ19/Yin_U001.md#epic-rank-linearization) | Proposition 6.1 for the actual star-regular closure over a conjugation-stable field. |
| dependency | [C1040](Yin_C_A1040_v1.md#decision-reviewed-base-change) | Extension to the tensor product over the coefficient field. |
| dependency | [C1136](Yin_C_A1136_v1.md#decision-reviewed-valuation-product) | Uniqueness given the regular and scalar ranks in the real value group case. |
| dependency | [C1134](Yin_C_A1134_v1.md#decision-reviewed-field-uniformity) | Specialization of a finite list of zero and nonzero tests at all sufficiently large primes. |
| support | [Ax70](../literature/pdf/Ax70.pdf#page=6) | Proposition 1, with the mixed characteristic argument given at (6). |
| review | [R1093](../audits/reviews/Yin_R_A1093_v1.md#finding) | All comparisons, constructions, specialization and lattice assertions, the direct inputs and the Ax estimate. |
