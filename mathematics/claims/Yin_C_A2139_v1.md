---
author: Yin
---

# Sparse columns and derivations of the rational centralizer

I obtained this argument as a delegated researcher for Yin on 27 December 2026 UTC for [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions).
It addresses the [single column question of C2120](Yin_C_A2120_v1.md#other-consequences-and-the-remaining-obstruction) left open in [C2127](Yin_C_A2127_v1.md#what-the-division-hypothesis-still-leaves-open).
The new condition concerns the highest coefficient of the operator.
It can apply even when the action on the quotient of lattices in C2127 is transcendental over the center.
A second argument forces transcendental commuting rational matrices at all sufficiently large gaps when the extreme coefficients are invertible.

## Statement

Use the [notation and fraction realizations of C2127](Yin_C_A2127_v1.md#statement).
Thus \(\chi:G\rightarrow\mathbb Z\) is onto, \(H=\ker\chi\), \(\chi(s)=1\), \(\sigma=\operatorname{Ad}_s\) and the division closure \(D=D_H\) of \(\mathbb CH\) in \(L^0(\mathcal N(H))\) is a division ring.
Write \(R=D[s,s^{-1};\sigma]\) and \(K=D_G\), the skew fraction division ring of \(R\).
For \(T=T^*\in M_k(\mathbb CG)\) and \(0\ne v\in(\mathbb CG)^k\), let \(V\) have columns \(v,Tv,\ldots,T^{l-1}v\) up to the first right dependence over \(K\).
The [projection calculation of C2127](Yin_C_A2127_v1.md#the-quotient-and-the-central-polynomial) gives
\[
           L=(V^*V)^{-1}V^*,\qquad LV=I_l,\qquad
           \pi=VL=\pi^*,\qquad [T,\pi]=0.
\]
We use the heights of a Laurent matrix after combining all terms of each degree, taking the union across entries.

Suppose that the highest term of \(T\) is \(A s^d\), where \(d>0\) and \(A\in\mathrm{GL}_k(D)\).
In particular its lowest term also has invertible coefficient by selfadjointness.
The following test uses just \(\mathbb C\) if one chooses \(F=\mathbb C I_k\).
More generally take any commutative field \(F\subset M_k(D)\) containing \(\mathbb C I_k\), closed under adjoints, and commuting with \(T,\pi\).
With \(s\) acting diagonally, suppose that for each \(0\le j<d\) the following space has finite dimension over \(F\) acting on the left,
\[
   \left\{B\in M_k(D):
      A\sigma^d(B)=B\sigma^j(A),\quad
      fB=B\sigma^j(f)\ \text{for all }f\in F
   \right\}.                                                        \tag{1}
\]
Then **all gaps between consecutive heights of \(T^n v\) are bounded by a constant independent of \(n\)**.
In particular the number of these heights, and therefore also the number of group labels, has strictly positive lower limit after division by \(n\).
The same gap conclusion holds for \(T^nV\).
For scalar \(T\) and \(F=\mathbb C\), it suffices that the fixed division ring of \(b\mapsto A\sigma^d(b)A^{-1}\) in \(D\) be scalar.
Indeed two nonzero solutions at the same \(j\) have left ratio fixed by this automorphism.

Without (1) but with the invertible extreme coefficients and \(d>0\), [the rational matrix \(X\) at any sufficiently large gap on the positive side](#the-rational-matrices-forced-by-unbounded-gaps) is normal and transcendental over \(\mathbb C(T)\), with a corresponding assertion on reversing the height.
Arbitrarily large such gaps would give a sequence of mutually commuting matrices and their adjoints.
Thus algebraicity of all the indicated normal commuting matrices also suffices to bound the gaps.
Even without invertible extreme coefficients the separation estimates (2)–(4) and the normality conclusion below hold.

## Argument

### Separation with a bounded loss from denominators

For a rational matrix \(B\), let \(u(B)\) be its upper degree in series bounded above and \(w(B)\) its upper degree with the height reversed.
Use the maximum over entries and put both degrees of zero equal to \(-\infty\).
Each degree is subadditive on products and bounded on sums by the maximum.
The adjoint exchanges the two degrees.

For \(B\in M_{p,q}(K)\) put
\[
  \mathcal D(B)=\{x\in R^q:Bx\in R^p\},\qquad
  e(B)=\dim_D R^q/\mathcal D(B).
\]
The dimension is finite by common right denominators and the endpoint divisions in [C2127](Yin_C_A2127_v1.md#the-quotient-and-the-central-polynomial).
It is zero on Laurent matrices.
For both sums and products the loss \(e\) is at most the sum of the two losses.
For sums intersect the two domains.
For \(BC\) first restrict to \(\mathcal D(C)\) and then take the kernel there of \(x\mapsto Cx\bmod\mathcal D(B)\).

Every nonzero \(B\) satisfies
\[
                       u(B)+w(B)\ge -e(B).                           \tag{2}
\]
Choose a nonzero column \(Be_i\).
The \(e(B)+1\) columns \(e_i s^j\) for \(0\le j\le e(B)\) are dependent in the quotient by \(\mathcal D(B)\).
Consequently \(Be_i b\) is nonzero Laurent for some nonzero \(b\) supported in those degrees.
Its two degrees sum to at least zero, whereas \(u(b)+w(b)\le e(B)\).
This proves (2).

Now suppose \((a,b)\) is a gap between consecutive heights of \(T^nV\).
Write \(Y\) for the part of \(T^n V\) in heights at least \(b\), and put
\[
          X=YL,\qquad Z=(T^nV-Y)L,\qquad X+Z=T^n\pi .
\]
Then
\[
 \begin{split}
         w(X)&\le -b+w(L),\qquad u(Z)\le a+u(L),\\
         e(X),\,e(Z)&\le e(L).
 \end{split}                                                        \tag{3}
\]
For every fixed \(C\in M_k(K)\) commuting with \(T^n\pi\), the identity \([X,C]=-[Z,C]\) and (2) give
\[
        [X,C]=0
        \quad\text{if}\quad
        b-a> w(L)+u(L)+w(C)+u(C)+2e(L)+2e(C) .                       \tag{4}
\]
Here the zero matrix needs no test.
Indeed use \(X\) to bound \(w\) of the commutator and \(Z\) to bound \(u\).
The estimate is uniform for \(C\) in a fixed finite set and for all nonzero \(C\in F\), whose degrees and loss are zero.
In particular sufficiently large gaps give \([X,T]=[X,\pi]=0\), and \(X\pi=\pi X=X\) since \(L\pi=L\).

There is an additional conclusion that needs neither (1) nor invertibility of the extreme coefficients of \(T\).
For sufficiently large gaps with \(a\ge0\), the rational matrix \(X\) is normal.
In fact put \(P=T^n\pi-X-X^*=P^*\).
Then \(u(P)=w(P)\le a+c\) for a fixed \(c\), by \(P=Z-X^*\) and (3).
Moreover \(e(X^*)\le e(L^*)\) and \(e(P)\le e(L)+e(L^*)\).
Since \(X\) commutes with \(T^n\pi\), we have
\[
                        [X,P]=-[X,X^*].
\]
The right side is selfadjoint.
The left side has reversed degree at most \(a-b+c+w(L)\) and bounded loss.
By selfadjointness both degrees obey this bound, so (2) gives \([X,P]=[X,X^*]=0\) for all sufficiently large gaps.
Also, (4) makes each later such \(X\) commute with any prescribed finite list of earlier ones and their adjoints once the gap is large enough.
These conclusions refer to rational matrices and require no trace of unbounded products.

### A finite dimensional centralizer over a rational function field

Now impose the hypotheses of (1), including invertibility at the two ends.
Put
\[
  \mathcal B=\{B\in M_k(K):[B,T]=[B,\pi]=0,\ [B,f]=0\ \text{for all }f\in F\}.
\]
It is a unital algebra closed under adjoints.
A nonzero \(p\in F[t]\) has \(p(T)\) invertible in \(M_k(K)\) since its extreme coefficients are invertible in either series realization.
Indeed a kernel column over \(K\) would also be a kernel column over the series division ring.
This embeds \(F(t)\) in the center of \(\mathcal B\) by \(t\mapsto T\).
For \(p\in F(t)^\times\) and nonzero \(B\), either degree of \(p(T)B\) equals the corresponding degree of \(B\) plus \(d\deg_\infty p\), where \(\deg_\infty\) is numerator degree minus denominator degree.

For any \(j\in\mathbb Z\), possible upper coefficients at degree \(j\) among \(B\in\mathcal B\) with \(u(B)\le j\) belong to the space in (1) at \(j\), by taking top coefficients of the commutations.
The dimension of the space in (1) is periodic in \(j\) with period \(d\).
Indeed \(B s^j\) commutes with \(A s^d\) and \(F\) precisely under those equations, and multiplication by \(A s^d\) is an invertible shift of the solutions.
Let \(m\) be the maximum of these dimensions over one period.

For a fixed \(0\ne q\in R\) consider the \(F[T]\)-module
\[
             \mathcal B_q=\{B\in\mathcal B:B(qI_k)\in M_k(R)\}.
\]
It is stable under left multiplication by \(F\) and \(T\).
The \(F\)-dimension of its part with \(u,w\le N\) is at most
\[
                 m\max(0,2N+u(q)+w(q)+1).                           \tag{5}
\]
Indeed a nonzero such \(B\) satisfies \(u(B)\ge -N-u(q)-w(q)\) by the Laurent product with \(qI_k\).
Filter by the upper degree between this lower bound and \(N\) and use (1) on every successive quotient.

For any finite list of \(r\) elements of \(\mathcal B\) independent over \(F(T)\), choose a common \(q\) and an upper bound \(N_0\) on both degrees.
Multiplying each by \(T^i\), \(0\le i\le h\), gives \(r(h+1)\) independent elements over \(F\) in the part of (5) at \(N_0+hd\).
It follows that \(\dim_{F(T)}\mathcal B\le 2md\).

Let \(\mathcal A\) be the center of \(\mathcal B\).
It is a commutative finite dimensional algebra over \(F(T)\), closed under adjoints.
It is reduced, since every element commutes with its adjoint and a normal nilpotent affiliated operator is zero by the spectral theorem.
Consequently \(\mathcal A\) is a product of finite separable field extensions of \(F(T)\).
For clarity, multiplication by any element has square-free minimal polynomial over \(F(T)\), since otherwise the product of its distinct monic irreducible factors would evaluate to a nonzero nilpotent.
Splitting by the idempotents of any reducible such minimal polynomial reduces the dimension of each remaining factor.
When all minimal polynomials in a factor are irreducible it is a field, and separability follows from characteristic zero.

Choose a finite \(F(T)\)-basis of \(\mathcal B\).
For any sufficiently large gap, apply (4) to that basis, \(T,\pi\) and all \(f\in F\).
We obtain \(X,Z\in\mathcal A\), since \(X\) now commutes with the coefficients \(F(T)\) and the whole basis.
Both belong to \(\mathcal A_q=\mathcal A\cap\mathcal B_q\) for a single fixed right denominator \(q\) for \(L\), by their definitions.

We also need finite generation of \(\mathcal A_q\) over \(F[T]\).
For integers \(N\) write \(E_N\) for the part of \(\mathcal A_q\) with \(u,w\le N\).
Each \(E_N\) has finite dimension by (5), and \(E_N=0\) for all sufficiently negative \(N\).
Multiplication by \(T\) injects \(E_N/E_{N-1}\) into \(E_{N+d}/E_{N+d-1}\) by exact growth of the two degrees.
The dimensions of these quotients are therefore nondecreasing along each residue class.
They are bounded there since an unbounded nondecreasing sequence would have partial sums growing faster than the linear bound (5).
Thus the injections are eventually onto, so \(E_{N+d}=T E_N+E_{N+d-1}\) for all large \(N\).
Induction gives finite generation.

### Differentiation at both ends

Let \(\delta\) be the extension to \(\mathcal A\) of \(t\,d/dt\) on \(F(t)\), identifying \(t=T\).
It exists uniquely on each finite separable extension.
Indeed for a generator with minimal polynomial \(f\), its derivative is prescribed by differentiating \(f\) and dividing by the nonzero derivative with respect to the polynomial variable.
This defines a derivation on the polynomial quotient since it kills the defining relation, and one can adjoin generators successively.
Idempotents have derivative zero, so the extension acts separately on the factors.

There are constants \(c_1,c_2\) independent of \(B\in\mathcal A\) with
\[
      u(\delta B)\le u(B)+c_1,\qquad
      w(\delta B)\le w(B)+c_2.                                      \tag{6}
\]
Here is a justification that allows different factors of the algebra to occur at the two ends.
For the upper degree use \(\widehat F=F((t^{-1}))\), with degree the largest exponent of \(t\).
Evaluation at \(T\) is defined by series bounded above in \(s\) since \(T^{-1}\) has upper degree \(-d\).
For nonzero \(p\in\widehat F\), multiplication by \(p(T)\) shifts upper degree exactly by \(d\deg_\infty p\) since its leading matrix is invertible.
The elements \(p(T)\) commute with the images of \(\mathcal A\) by coefficientwise limits.
Thus multiplication defines a homomorphism
\[
       \mathcal A\otimes_{F(t)}\widehat F
                \longrightarrow M_k(D((s^{-1};\sigma^{-1}))),
\]
where the target denotes the skew series bounded above in \(s\), with \(sa=\sigma(a)s\).
The source is again a finite product of fields.
Indeed adjoining a separable generator amounts after extension to factoring its square-free polynomial over the new field and taking the product of the resulting field quotients.
This works successively on each factor.
The kernel is therefore a sum of factors.
The derivation extending the termwise Euler derivation on \(\widehat F\) preserves the kernel, since it kills the factor idempotents.
It induces a derivation on the image agreeing with \(\delta\) on \(\mathcal A\) by uniqueness on the separable generators.

In a fixed \(\widehat F\)-basis \(B_1,\ldots,B_h\) of the image, the upper degree of \(\sum p_i B_i\) differs from \(\max_i d\deg_\infty p_i\) by at most a fixed constant for nonzero sums.
For the lower estimate, induct on the number of basis vectors.
The span of the preceding vectors is complete by induction and completeness of \(\widehat F\), hence closed in the topology of convergence of upper degrees to \(-\infty\) for differences.
The degrees of \(B_h\) minus an element of this span are bounded below since \(B_h\) is outside the closed span.
Scaling by \(p_h\) first bounds \(d\deg_\infty p_h\) above by the degree of the sum plus a constant when \(p_h\ne0\).
Subtract \(p_h B_h\) and apply induction to the other coefficients.
The opposite estimate is immediate from subadditivity.
Now the Leibniz rule in this basis proves the first inequality of (6), since the Euler derivation does not increase degree on \(\widehat F\) and the derivatives of the basis vectors are fixed.
The same reasoning with reversed height gives the second inequality.

The fixed module \(\mathcal A_q\) also admits a single right denominator \(q'\ne0\) in \(R\) for all \(B\) and \(\delta B\) with \(B\in\mathcal A_q\).
Choose it for finitely many \(F[T]\)-generators and their derivatives.
Left multiplication by \(F[T]\) preserves Laurent entries, and \(\delta\) preserves \(F[T]\), so the assertion follows by Leibniz.

### Excluding large gaps

Since \(\pi\) is a central idempotent of \(\mathcal B\), we have \(\delta\pi=0\).
For \(X,Z\) from a sufficiently large gap,
\[
                 (\delta-n)X=-(\delta-n)Z .
\]
This matrix has reversed degree at most \(-b+w(L)+c_2\) by (3) and (6), increasing \(c_2\) to be nonnegative if necessary.
Its upper degree is at most \(a+u(L)+c_1\) likewise.
Multiplication on the right by \(q'I_k\) makes it Laurent.
For \(b-a\) above a fixed bound the two degrees of that Laurent product would sum to a negative number, so \(\delta X=nX\).

It follows that \(X=T^n C\) with \(0\ne C\in\ker\delta\), using \(XV=Y\ne0\).
The space \(\ker\delta\) has finite dimension over \(F\).
Indeed any list of constants independent over \(F\) is independent over \(F(T)\).
In a shortest dependence over \(F(T)\), normalize one coefficient to the unit and differentiate.
By minimality every coefficient must be constant, hence in \(F\).
On the nonzero elements of this finite dimensional \(F\)-space, \(w\) has a uniform lower bound since the decreasing filtration by \(w\le -j\) has zero intersection.
Therefore \(w(X)\ge nd-c_3\) for a fixed \(c_3\).
Together with (3) this gives \(b\le -nd+c_3+w(L)\), while \(a\ge -nd-w(V)\) by the lowest possible height of \(T^nV\).
This bounds the gap \(b-a\) as required.

The height set of \(T^n V\) contains that of \(T^n v\) and lies in its \((l-1)d\)-neighborhood, by the choice of the columns.
Thus a gap of length \(g>2(l-1)d\) in the latter forces a gap of length at least \(g-2(l-1)d\) in the former.
Finally the extreme heights of \(T^n v\) are the extreme heights of \(v\) shifted outwards by \(nd\) since both extreme coefficients of \(T\) are invertible.
This proves the claimed linear lower bound.

### The rational matrices forced by unbounded gaps

Retain invertibility of the extreme coefficients and \(d>0\), but drop (1).
There is a different test involving only the rational matrices commuting with \(T,\pi\).
For a gap on the positive side with \(0\le a<b\), defined as in (3), **every sufficiently large gap forces \(X\) to be transcendental over \(\mathbb C(T)\)**.
Here the cut can use \(a=0\) even if zero is unoccupied, as long as \(Y\ne0\) and there are no heights in \((0,b)\).
The proof of (3)–(4) and normality uses only those support bounds.
One has the reversed assertion on the negative side by reversing the height.
In particular, if every normal rational matrix commuting with \(T,\pi\) is algebraic over \(\mathbb C(T)\), the gaps of \(T^n v\) are uniformly bounded.
Indeed any unbounded gaps in \(T^nV\) give unbounded gaps on one of the two sides, cutting at zero if necessary.
This test asks for algebraicity of commuting matrices over a function field and imposes no algebraicity of the action on the lattice quotient in C2127.

#### A finite matrix representation with central time variable

Make \(R^k\) a right \(D[t]\)-module by \(x t=Tx\), with \(t\) central over \(D\).
This module is free of rank \(r=2kd\), with basis
\[
              e_j s^i,\qquad 1\le j\le k,\quad 0\le i<2d .
\]
To span the next higher layer apply \(T\) to the layer \(d\) below it and subtract terms in layers already obtained.
The map to the highest layer is invertible over \(D\) in right coordinates by the leading matrix, with the change of coefficients by a power of \(\sigma\).
The lowest layer works in the same way.
For independence write a relation as \(\sum_{h=0}^N T^h x_h=0\) with all \(x_h\) in the basis strip and \(x_N\ne0\).
For \(N>0\), a lowest height of \(x_N\) below \(d\) gives a term strictly below the support of all earlier summands.
Otherwise the highest height of \(x_N\) is at least \(d\), giving a term strictly above them.
For \(N=0\) independence holds within the strip itself.

Let \(D(t)\) be the fraction division ring of \(D[t]\).
Common left and right denominators exist by the polynomial divisions, or by intersecting the principal ideals of finite codimension over \(D\).
Tensor the free module on the right with \(D(t)\).
Every \(B\in M_k(K)\) commuting with \(T\) acts on the result.
Indeed \(\mathcal D(B)\) is a \(D[t]\)-submodule of finite \(D\)-codimension.
For each vector of \(R^k\), its class in the quotient has iterates under \(t\) dependent over \(D\), so some nonzero right polynomial multiple belongs to \(\mathcal D(B)\).
Thus the domain spans after extending scalars.
The action on it is \(D[t]\)-linear and extends uniquely, since any relation over \(D(t)\) clears on the right to one over \(D[t]\).
The same common-domain argument as for (2) proves compatibility with sums and products.
This gives a faithful representation in \(M_r(D(t))\), since a matrix vanishing on \(\mathcal D(B)\) vanishes on a nonzero right multiple of every standard column.
The representation takes \(T\) to \(tI_r\).

#### Algebraic subalgebras and fixed denominators

Every commutative reduced subalgebra of \(M_r(D(t))\) algebraic over the central field \(\mathbb C(t)\) has dimension at most \(r\) over that field.
Here is the scalar extension argument.
If \(E/\mathbb C(t)\) is any finite extension, then \(D\otimes_{\mathbb C} E\) has no zero divisors.
Indeed in two nonzero tensors take linearly independent lists of \(D\)-coefficients in each and one nonzero scalar coefficient in each.
Specialize the finitely many \(E\)-coefficients simultaneously to complex numbers, preserving these two nonzero coefficients and all identities needed for the product.
To see that such a specialization exists, present the finite separable extension by a primitive element with monic minimal polynomial over \(\mathbb C(t)\).
One can obtain a primitive element by combining two generators with a scalar multiplier avoiding coincidences of their finitely many distinct conjugate pairs and then iterating.
Write the coefficients and the two required inverses as polynomials in this element with rational function coefficients.
Choose a complex value of \(t\) avoiding the finitely many poles, and a complex root of the specialized monic polynomial.
All these expressions belong to the ring obtained by inverting the chosen polynomial denominators and adjoining the root of the monic relation.
This ring embeds before specialization in \(E\) by monic division, so all identities there specialize.
A zero product would now give a zero product of nonzero elements in \(D\).

The same holds for \(D(t)\otimes_{\mathbb C(t)} E\).
The preceding tensor product embeds there, since elements of \(D\) independent over \(\mathbb C\) stay independent over \(\mathbb C(t)\) by clearing scalar denominators.
For any proposed zero product clear the first factor on the left and the second on the right by nonzero members of \(D[t]\), reducing to the preceding case.
Being finite dimensional over \(D(t)\), this larger tensor product is a division ring by injectivity and then surjectivity of left multiplication by a nonzero element.
Now any finitely generated part of the given commutative algebra is a product of finite field extensions \(E_i\), as in the argument for \(\mathcal A\).
Each factor idempotent acts on \(D(t)^r\) with nonzero range, and its range is a right space over \(D(t)\otimes_{\mathbb C(t)} E_i\) via \(x\cdot(d_0\otimes f)=f x d_0\).
Thus its dimension over \(D(t)\) is at least \([E_i:\mathbb C(t)]\).
Adding over the factors proves the bound, which also bounds every finite independent list in the whole algebra.

For any finite dimensional \(\mathbb C(T)\)-algebra \(\mathcal A\) commuting with \(T\), its part \(\mathcal A_q\) with one fixed right denominator \(qI_k\) is finitely generated over \(\mathbb C[T]\) even without (1).
Choose \(r\) vectors in \((qI_k)R^k\) forming a basis after passage to \(D(t)\).
They exist since that submodule over \(D\) has finite \(D\)-codimension, so its \(D[t]\)-span has full rank by the preceding argument.
Sending an element of \(\mathcal A\) to its values on those vectors in the strip coordinates gives an injective \(\mathbb C(t)\)-linear map to a finite list of entries of \(D(t)\).
On \(\mathcal A_q\) these entries belong to \(D[t]\).
Multiply the list on the right by a single nonzero polynomial in \(D[t]\) clearing its values on a fixed \(\mathbb C(T)\)-basis of \(\mathcal A\).
All resulting entries are linear combinations over \(\mathbb C(t)\) of the finitely many \(D\)-coefficients of these cleared basis lists.
Using a complex basis of their span gives rational scalar coordinates, and on \(\mathcal A_q\) the coordinates are polynomials since the resulting entries are polynomials and the chosen complex basis can be extended to a basis of \(D\).
Consequently \(\mathcal A_q\) embeds as a \(\mathbb C[t]\)-submodule of a finite free module.
It is finitely generated by the principal ideal property, using induction on the number of coordinates by projecting onto one coordinate.

#### Applying the representation

If arbitrarily large positive gaps gave algebraic \(X\), pass by (4) and the normality argument to a sequence with gaps tending to infinity such that all the chosen \(X\) and their adjoints commute with one another, \(T\) and \(\pi\).
Adjoining all of them and \(\pi\) to \(\mathbb C(T)\) gives a commutative reduced algebra, since it is closed under adjoints and its elements are normal.
The adjoints remain algebraic by taking adjoints of their equations.
By the representation and dimension bound this algebra is finite dimensional over \(\mathbb C(T)\).
It contains all the corresponding \(Z=T^n\pi-X\).
Choose the same common right denominator for \(L\) as before.
The finite generation just proved permits [differentiation at both ends](#differentiation-at-both-ends) with \(F=\mathbb C\) on this algebra and the identical [exclusion of large gaps](#excluding-large-gaps), a contradiction.

### A nonalgebraic action on the quotient

Let \(H\) be the free group on \(a\) and \(b_i\) for \(i\in\mathbb Z\), let \(\sigma\) fix \(a\) and shift \(b_i\) to \(b_{i+1}\), and put \(G=H\rtimes_\sigma\langle s\rangle\).
The group \(H\) is locally indicable, since its subgroups are free by the [tree argument in C377](Yin_C_A0377_v4.md#the-specified-finite-index-kernel-is-free-of-finite-rank).
Thus \(D\) is a division ring by [C513](Yin_C_A0513_v1.md#statement).
Put
\[
    h=s-1,\qquad v=h,\qquad \lambda=a+a^{-1},\qquad
    T=\lambda+h(b_0s+s^{-1}b_0^{-1})h^* .
\]
This scalar selfadjoint Laurent polynomial has highest term \(-s b_0 s=-b_1 s^2\).
Conjugation by \(s b_0 s\) on \(H\) sends \(x\) to \(b_1\sigma^2(x)b_1^{-1}\).
Its \(m\)-th iterate is conjugation of \(\sigma^{2m}(x)\) by the word \(b_1 b_3\cdots b_{2m-1}\).
For nontrivial \(x\) the resulting reduced lengths tend to infinity.
In fact the shifted word uses only \(a\) and generators with indices at least \(2m-c_x\) for a fixed \(c_x\).
After conjugation by the suffix of indices at least \(2m-c_x\) the word is still nontrivial and still uses only those generators and \(a\).
The remaining prefix of unbounded length cannot cancel against it.

A bounded fixed operator in \(\mathcal N(H)\) has square summable Fourier coefficients constant along these orbits, so it is scalar.
The same is true of a fixed affiliated operator \(z\), by applying the bounded transform \(z(1+z^*z)^{-1/2}\) and recovering \(z\) by functional calculus.
Thus (1) holds for \(F=\mathbb C\).
Also \(Z(D)=\mathbb C\), since a central element commutes with every member of \(H\), whose nonidentity conjugacy classes are infinite in a free group of this rank.
For instance one can conjugate any given nonidentity reduced word by powers of a generator absent from it and use the same Fourier argument.

On the other hand \(Th\in hR\) since \(\lambda\) commutes with \(s\).
The cyclic lattice in [C2127](Yin_C_A2127_v1.md#statement) is \(M=hR\), and \(M^\sharp/M\) contains the invariant subquotient \(R/hR\).
Constant representatives identify this last quotient with the right \(D\)-space \(D\), by eliminating both ends using \(s-1\).
Uniqueness follows since every nonzero right multiple of \(s-1\) has width at least one.
The induced action is left multiplication by \(\lambda\), since \(T-\lambda\in hR\).
It is transcendental over the center by the distinct highest powers of \(a\) in the powers of \(\lambda\).
Thus the test of C2127 by a central polynomial on the quotient need not hold in the new result.

### Remaining scope

The normality and separation conclusions (2)–(4) hold without (1).
The differentiation argument uses a finite dimensional commutative algebra over \(F(T)\) and uniform control of denominators after differentiation.
The general division hypothesis alone has not supplied those properties here.
In particular this does not settle the implication from sublinear group-label counts to bounded heights on arbitrary single columns, nor the unrestricted torsion-free bounds of A0006.

## Current assessment

[Selected decision](#decision-reviewed-centralizer-gaps)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T20:58 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform gaps and linear height counts under the leading coefficient condition, the second algebraicity test, normality and separation, and the example with nonalgebraic quotient action. |
| argument | [Argument](#argument) | All denominator estimates (2)–(4), finite dimensionality, Euler differentiation in both orientations, exclusion of gaps, faithful representation and algebraic dimension bounds and the example. |
| dependency | [C2127](Yin_C_A2127_v1.md#decision-reviewed-observed-columns) | Fraction division rings, the cyclic subspace and projection, finite denominator codimensions and the modules in the final example. |
| dependency | [C377 v4](Yin_C_A0377_v4.md#decision-reviewed-compatible-finite-graphs) | Freeness of subgroups by the action on the free tree. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | The division closure for the locally indicable kernel of the example. |
| support | [C2120](Yin_C_A2120_v1.md#other-consequences-and-the-remaining-obstruction) | The original single-column question following compression of powers. |

### Decision reviewed-centralizer-gaps

| Field | Value |
| --- | --- |
| date | 2026-12-27T21:05 |
| status | proved |
| reason | I accept the two gap criteria and the explicit example separating the leading coefficient test from algebraicity on the earlier lattice quotient. The cases without invertible extreme coefficients retain only the stated separation and normality assertions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform gaps and linear height counts under the leading coefficient condition, the second algebraicity test, normality and separation, and the example with nonalgebraic quotient action. |
| argument | [Argument](#argument) | All denominator estimates (2)–(4), finite dimensionality, Euler differentiation in both orientations, exclusion of gaps, faithful representation and algebraic dimension bounds and the example. |
| dependency | [C2127](Yin_C_A2127_v1.md#decision-reviewed-observed-columns) | Fraction division rings, the cyclic subspace and projection, finite denominator codimensions and the modules in the final example. |
| dependency | [C377 v4](Yin_C_A0377_v4.md#decision-reviewed-compatible-finite-graphs) | Freeness of subgroups by the action on the free tree. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | The division closure for the locally indicable kernel of the example. |
| support | [C2120](Yin_C_A2120_v1.md#other-consequences-and-the-remaining-obstruction) | The original single-column question following compression of powers. |
| review | [R2108](../audits/reviews/Yin_R_A2108_v1.md#finding) | Independent verification of both estimates with Euler derivatives, the matrix representation and scalar extension, the example and all application limits. |
