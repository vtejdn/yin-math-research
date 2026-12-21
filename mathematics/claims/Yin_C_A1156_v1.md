---
author: Yin
---
# A first modular rank with a kernel after exact comparisons on pencils of bounded coefficient rank

The modular ranks obtained from a determinant bound satisfy a comparison on every integral matrix.
On a free group we can keep that comparison at every precision on an arbitrarily large prescribed class of matrices and still have nonzero elements of first rank zero.
Even agreement on all short supports, without a word length bound, allows this phenomenon.
This tests the scope of the [short support questions of C752](Yin_C_A0752_v1.md#statement).
The example distinguishes two operations on a relation.
All substitutions by group endomorphisms preserve the relation, but repeating each of its labels in several positions of an ordered product can destroy it.

A delegated researcher for Yin developed this project deduction on 21 December 2026 UTC for the [single-group question of A0008](../tasks/Yin_T_A0008_v2.md#original-question) in [S37](../strategies/Yin_S_A0037.md#next-step-and-decision-conditions).
It compares the [successive positions of C1129 (4)](Yin_C_A1129_v1.md#linearization-at-the-identity) with the [diagonal copies of C591 v2](Yin_C_A0591_v2.md#interpolation-on-the-support).
The example has an explicit violation of the unrestricted determinant comparison.
It gives no failure of evaluation faithfulness or stable finiteness.

## Statement

### Computing the greatest rank over a truncated discrete valuation ring

Let \(V\) be a discrete valuation ring with uniformizer \(\pi\), normalized valuation \(v(\pi)=1\) and fraction field \(K\).
Let \(F\) be the free group on \(x_1,\ldots,x_g\), \(1\le g<\infty\).
For \(a\ge1\) use the [greatest normalized Sylvester matrix rank of C1125](Yin_C_A1125_v1.md#uniform-finite-tests) on \((V/\pi^a)[F]\) extending image length divided by \(a\) on the coefficient ring.
Denote it by \(c_{V,a}\), allowing integral lifts as arguments.
For a pencil
\[
             B=B_0+\sum_{i=1}^g B_i x_i,\qquad
                   B_i\in M_{n,m}(V)
\]
suppose \(\operatorname{rank}_K B_i\le d\) for \(i\ge1\), where \(d\) is any positive integer.
Take \(T_1,\ldots,T_g\) of size \(d\) with all their entries independent commuting variables.
Use the Gauss valuation on \(K(T)\), given on polynomials by the minimum coefficient valuation, and let \(O\) be its valuation ring.
Then
\[
              \boxed{\quad c_{V,a}(B)
                 =\frac{1}{ad}\operatorname{length}_O
                         \operatorname{im}\big(B(T)\bmod\pi^a\big).\quad}       \tag{1}
\]
The same size works at every precision, with arbitrary residue field and arbitrary \(B_0,n,m\).
Here \(B(T)=B_0\otimes I_d+\sum_{i=1}^g B_i\otimes T_i\).
The matrices \(T_i\) are units over \(O\), so the substitution also defines a rank on all words.

### A compatible family on one free group

Now let \(g\ge2\).
Use the [regular rank \(r\) and omitted-zero logarithm \(\mathcal P\)](../tasks/Yin_T_A0008_v2.md#original-question) on \(F\), with left convolution, canonical group trace summed on matrix diagonals and zero padding for rectangles.
At every prime \(q\) put \(c_{q,a}=c_{\mathbb Z_{(q)},a}\).
Fix a prime \(p\) and integers \(d\ge2,\ L\ge1\).

There are adjoint-invariant [Sylvester ranks](Yin_C_A0662_v1.md#statement) \(\rho_{q,a}\) on \((\mathbb Z/q^a)[F]\) at all primes and heights.
For any integral group matrix \(X\) put
\[
 \begin{split}
        D_{q,a}(X)&=a\rho_{q,a}(X\bmod q^a),\qquad D_{q,0}(X)=0,\\
        s_{q,a}(X)&=D_{q,a}(X)-D_{q,a-1}(X),\\
        h(X)&=\sum_{i,j}\sum_{w\in\operatorname{supp} X_{ij}}|w|,
 \end{split}
\]
where \(|w|\) is the reduced word length.
The following hold simultaneously.
\[
 \begin{split}
        D_{q,a+b}(q^b X)&=D_{q,a}(X),\\
        0\le s_{q,1}(X)&\le s_{q,2}(X)\le\cdots\ \longrightarrow\ r(X),\\
        0\le\sum_q\sum_{a\ge1}\big(r(X)-s_{q,a}(X)\big)\log q
                    &\le\mathcal P(X)+Lh(X)\log p.                         \tag{2}
 \end{split}
\]
The first formula uses \(a,b\ge1\).
In particular \(\rho_{q,a}(X)\le r(X)\) for every lift.

For \(q\ne p\) we have \(\rho_{q,a}=c_{q,a}\) everywhere.
At **all** primes and heights the ranks agree with \(c_{q,a}\) and (2) holds **without** the error \(Lh(X)\log p\) in each of the following classes.

* Pencils with every nonconstant coefficient of rational rank at most \(d\), and matrices equivalent to such pencils by adjoining identities and making invertible integral group-ring row and column changes.
* Scalars with at most \(d\) terms, regardless of word lengths.
* Matrices of any size over the group ring of a cyclic subgroup.

In particular any fixed bounds on the two matrix sizes and word lengths can be accommodated by taking \(d\) large enough, independently of the integer coefficients.
For a matrix \(X\) of [completed rational expressions of C587](Yin_C_A0587_v1.md#two-evaluations-of-an-inverse), use its reductions in the definition of \(s_{p,a}\) and write \(\theta_p(X)\) for evaluation in the affiliated algebra.
Then \(s_{p,a}(X)\) increases weakly to \(r(\theta_p(X))\), as for the original family of [C663](Yin_C_A0663_v1.md#completed-rational-evaluations).
In fact the common kernel of the \(\rho_{p,a}\) on the entire completion \(\varprojlim_a(\mathbb Z/p^a)[F]\) is zero.

Nevertheless there is an integral \(f\) with \(s=(d^2+1)!\) terms, each of coefficient \(1\) or \(-1\), such that
\[
                r(f)=1,\qquad \rho_{p,a}(f)=0\quad(1\le a\le L).
                                                                         \tag{3}
\]
For \(L\log p>\tfrac12\log s\) this violates [C663 (2)](Yin_C_A0663_v1.md#statement) on \(f\).
In fact the unrestricted bound fails for this family at **every** \(p,d,L\).
For
\[
             X_n=(x_1^j x_2^i x_1^{-j})_{0\le i,j<n}
\]
we have \(r(X_n)=n\), \(\mathcal P(X_n)\le(n/2)\log n\), and
\[
                \rho_{p,a}(X_n)\le d\lceil a/L\rceil .
\]
Thus \(n=2ad\) and \(p^a>2ad\) suffice for a violation.
In particular for **any** family satisfying the unrestricted estimate on \(F\), a representation inducing its rank at \(p,a\) in which \(x_2\) satisfies a monic polynomial with central coefficients must have polynomial degree at least
\[
                     \max_{n\ge1} n\left(1-\frac{\log n}{2a\log p}\right).
\]
Here the representation maps into an algebra carrying a normalized Sylvester rank, and the degree concerns the polynomial relation in that algebra.

### Repeating a label

Write \(J=\{u\in\mathbb F_p[F]:\rho_{p,1}(u)=0\}\).
It is a nonzero two-sided ideal stable under every group endomorphism of \(F\).
After extension to \(k=\overline{\mathbb F_p}\) by the same generic matrices, its kernel is \(k\otimes_{\mathbb F_p}J\).
Take a field containing \(k\) with valuation onto \(\mathbb R\), trivial on \(k\), and a coefficient field over \(k\) mapping isomorphically to the residue field.
For \(A\) equal to the valuation ring or its quotient by the elements of value at least \(t>0\), the greatest rank extending this rank from \(k[F]\) to \(A[F]\) has kernel exactly \(A\otimes_{\mathbb F_p}J\).
At a cutoff this includes the [single multiplier equality of C1151](Yin_C_A1151_v1.md#a-single-multiplier) over the greatest residue rank.

In the group algebra of \(F\) with any additional free letters, use block diagonal copies of \(F\) obtained by endomorphisms followed by the generic substitution.
Every evaluation of the new letters at invertible upper triangular block matrices kills the entire ideal generated by \(J\).
On the other hand for every nonzero \(u=\sum_w c_w w\) in \(J\), there are inner automorphisms \(\alpha_1,\ldots,\alpha_b\) of **the same group** \(F\), with \(b=|\operatorname{supp}u|-1\), such that
\[
                     \sum_w c_w\alpha_1(w)\cdots\alpha_b(w)\notin J.       \tag{4}
\]
Thus treating a relation as a factor in triangular tests does not justify propagating the relation to the sum in (4), even with the scalar extensions above.

## Argument

### Lengths and minors

For a matrix \(M\) over a discrete valuation ring write \(\ell_a(M)\) for the image length modulo \(\pi^a\), and \(\mu_j(M)\) for the minimum valuation of its size \(j\) minors.
Use \(\mu_0=0\) and value infinity for zero minors.
The rank \(\ell_a/a\) satisfies the Sylvester axioms by composing maps, adding images on direct sums and projecting the image of an upper triangular matrix onto its last output block.
The image on the first input lies in the kernel of this projection.
For Gauss valuations multiplicativity follows by reducing polynomials of minimum coefficient value zero modulo \(\pi\), where the polynomial ring is a domain.

Successive pivots of smallest valuation give invertible row and column operations reducing \(M\) to a diagonal with finite orders \(e_1\le\cdots\le e_r\) followed by zeros.
Indeed each pivot divides every remaining entry.
The ideals of minors are invariant under these operations by multilinearity in rows and columns, so \(\mu_j=\sum_{i\le j}e_i\) for \(j\le r\).
For \(n\) rows this gives
\[
     \ell_a(M)=\sum_{i=1}^r(a-e_i)_+
              =\max_j(aj-\mu_j(M))
              =an-\mu_n([\,M\ \ \pi^a I_n\,]).                        \tag{5}
\]
The last formula follows by expanding in the identity columns, which allow every size \(j\) minor.
In particular specialization of polynomial entries at integral values can only decrease this length from its Gauss value.

### A square completion of a pencil

The next step uses the scaling in [Hamada and Hirai, Section 4](../audits/literature/HH21/readme.md#yin), together with [Iwamasa's bound on the size of generic matrices](../audits/literature/Iwa26/Yin_U001.md#iwa26-u001).
We need a rectangular calculation at finite precision, including in mixed characteristic.

Complete the \(n\)-by-\((m+n)\) pencil \([\,B\ \ \pi^a I_n\,]\) to a square \(Z\) by adding \(m\) rows whose entries are distinct fresh letters.
For a generic substitution of size \(e\) for all letters denote the resulting matrix by \(Z_e\), using \(T^{(e)}\) for the original letters.
Then
\[
             v(\det Z_e)=ane-\ell_a(B(T^{(e)})).                      \tag{6}
\]
Indeed the bottom \(me\) expanded rows have independent entries.
Each monomial choosing one entry in each such row in distinct columns has as its coefficient, up to sign, the complementary minor of the top rows.
Every full row minor occurs.
Apply (5).
The valuation is finite, already by the \(\pi^a I_n\) columns.

Write \(N=n+m\) and let \(Z_i\) be the coefficients of the current pencil, including the constant.
If the reductions of these coefficients have a common pair of subspaces \(U,W\) of the residue \(N\)-space with
\[
          \overline Z_i U\subseteq W\quad\text{for all }i,\qquad
                        u=\dim U>w=\dim W ,
\]
make invertible changes of bases over \(V\) putting these spaces first.
Such changes lift residue changes since their determinants are units.
Divide the first \(u\) columns by \(\pi\) and multiply the first \(w\) rows by \(\pi\).
The lower left block was divisible by \(\pi\), so all coefficients remain integral.
This reduces \(v(\det Z_e)\) by \(e(u-w)\) simultaneously at every size \(e\).
At \(e=1\) the nonnegative integer valuation forces termination.

At termination the homogeneous residue pencil using a separate variable for the constant has full noncommutative rank by Iwamasa, [Theorem 2.2, p. 4](../literature/pdf/Iwa26--arxiv-v1.pdf#page=4).
The nonconstant coefficients still have rank at most \(d\).
Indeed the original ones had this bound over \(K\), each fresh letter had coefficient rank one, the changes are invertible over \(K\), and larger minors remain zero after reduction.
By [Theorem 1.1, p. 2](../literature/pdf/Iwa26--arxiv-v1.pdf#page=2) the homogeneous generic substitution of size \(d\) is nonsingular.
Multiplication on the right by the inverse of the matrix variable for the constant, repeated on the diagonal, shows that the corresponding affine determinant polynomial is nonzero.
Thus the terminal valuation at \(e=d\) is zero.
This argument uses generic variables over the residue field and needs no finite-field rational point.

It follows that the initial \(v(\det Z_e)/e\) is least at \(e=d\).
By (6) the normalized length there dominates every size, hence every finite regular permutation substitution by (5).
Those substitutions approximate \(c_{V,a}\) by [C1125 (1)](Yin_C_A1125_v1.md#uniform-finite-tests).
The reverse inequality follows from greatestness, since the rank at the generic matrices restricts to the prescribed coefficient rank by (5).
This proves (1).

### The greatest ranks on the free group

We first verify the sharp inequality in (2) for the \(c_{q,a}\).
Use a sequence of finite quotients \(P\) of \(F\) eventually factoring every finite quotient, for example by successively taking images in products.
Such a sequence exists by finite generation.
For every nonidentity reduced word there is a separating finite quotient.
In fact take its successive suffixes including the empty word, and extend the partial left translations by each generator on this finite set to permutations.
The word takes the empty suffix to the full word.
These assignments are allowed by freeness.

Write \(X_P\) for the ordinary matrix of left convolution over \(P\), and normalize its rank, lengths and logarithm by \(|P|\).
By [C1125](Yin_C_A1125_v1.md#uniform-finite-tests) the normalized lengths tend to \(a c_{q,a}(X)\), using \(\mathbb Z_{(q)}\) and \(\pi=q\).
With the complex numbers as coefficient ring, [C1128 (1)](Yin_C_A1128_v1.md#tensor-products-with-free-groups) identifies the limiting normalized matrix rank with \(r(X)\).
Both computations can use the same sequence.
The finite ranks preserve adjoints and satisfy compatibility in (2) by (5).
Their increments before division by \(|P|\) count the finite orders below \(a\), so are nonnegative, nondecreasing and bounded by the ordinary rank.

For any finite set of primes and heights \(a_q\), let \(R\) be the ordinary rank of \(X_P\) and \(D\) a nonzero minor of size \(R\), taking \(D=1\) if \(R=0\).
Formula (5) gives
\[
  \sum_q\big(a_q R-\ell_{a_q}(X_P)\big)\log q
              \le\sum_q v_q(D)\log q\le\log|D|
              \le\sum_{j=1}^R\log\sigma_j(X_P),
\]
where each length uses the indicated prime and \(\sigma_j\) are the positive singular values.
The last inequality follows by taking the norm of the \(R\)-th exterior power.
After normalization the upper limit of the right side is at most \(\mathcal P(X)\).
Indeed the normalized spectral measures of \(|X_P|\) converge weakly on a common bounded interval by the word traces of powers of \(X_P^*X_P\) and polynomial approximation.
The logarithm with zero omitted has continuous majorants decreasing to it, for instance \(t\mapsto\max(\log t,-jt)\) with value zero at zero for integers \(j\ge1\).
Integrate first for each \(j\), then decrease to the limit.

This proves \(D(F)\) and, by telescoping over arbitrary \(a_q\), the sharp sum bound for the \(c_{q,a}\).
The sum is finite, so the increments tend to \(r(X)\) at each prime.
This also gives the first two lines of (2) for these ranks.

### Modifying one prime

At \(p\) first use the rank \(\gamma_a\) given by the generic matrices \(T_i\) of size \(d\) at every height, whether or not (1) applies.
This rank preserves adjoints.
Indeed \(X^*(T)^{\mathsf t}=X((T_i^{-\mathsf t})_i)\), and \(T_i\mapsto T_i^{-\mathsf t}\) preserves the Gauss valuation.
It and its inverse express the entries by integral polynomials with denominators powers of unit determinants, inducing inverse substitutions also over the residue field.

Add one more commuting indeterminate \(z\) and use the Gauss ring \(O'\) of \(\mathbb Q(T,z)\) at \(p\).
On a second free group with generators \(y_1,\ldots,y_g\), substitute
\[
                        x_i\longmapsto T_i+p^L z y_i I_d.             \tag{7}
\]
At every height \(a\) these matrices are units over \((O'/p^a)[F_y]\), since the perturbation of \(T_i\) lies in a nilpotent ideal.
Define \(\tau_a(X)\) as \(c_{O',a}\) of the expanded matrix divided by \(d\).
It restricts to length divided by \(a\) on \(\mathbb Z/p^a\).
Set
\[
                  \rho_{p,a}(X)=\tfrac12\big(\tau_a(X)+\tau_a(X^*)\big)
\]
and use \(c_{q,a}\) elsewhere.
The adjoint reverses products and sends upper triangular matrices to lower triangular ones, which have the same rank inequality by block permutations.
Thus this average is again a Sylvester rank.
For \(a\le L\) we get \(\rho_{p,a}=\gamma_a\).

For every \(a\) we have
\[
                        \gamma_a\le\rho_{p,a}\le c_{p,a}.             \tag{8}
\]
For the lower bound evaluate \(y_i\) by finite regular permutations using C1125.
Setting \(z=0\) gives copies of the generic substitution.
This specialization decreases or preserves image length by (5), since even for inverse letters the denominators are unit determinants before and after specialization.
Pass to the limit and use adjoint invariance of \(\gamma_a\).
The upper bound follows from greatestness.
The same finite permutations can be used at all heights.
The substitutions (7) for any such finite group come from a single tuple of matrices invertible over \(O'\), by reduction modulo \(p\).
Consequently (5) gives compatibility and nonnegative nondecreasing increments for \(\tau_a\), also after taking the limit and averaging with the adjoint.
The increments cannot exceed \(r(X)\) since their averages are bounded by \(r(X)\) at all heights by (8).

For a general matrix \(X\) introduce an auxiliary coordinate at each letter of each nonconstant word in each entry, acting successively from the right.
Use \(u=x_i v\) at a positive letter and \(x_i u=v\) at an inverse letter.
The output equations use the final coordinates with their original coefficients.
The resulting pencil \(B\) is equivalent by invertible operations to \(X\oplus I_{h(X)}\), since the auxiliary triangular block has units on its diagonal.
Each nonconstant coefficient of \(B\) has at most \(h(X)\) nonzero entries.
In particular (1) and (8) prove equality at all heights for the pencil class of the statement and for any \(X\) with \(h(X)\le d\).
At fixed matrix sizes and word length there are only finitely many possible labels, so the latter condition holds for sufficiently large \(d\).

We bound the loss for this pencil even when \(h(X)>d\).
In a finite regular substitution \(y_i\mapsto P_i\) of dimension \(l\), every minor of the expanded \(B\) under (7) is polynomial in \(T,z\), of degree at most \(ldh(X)\) in \(z\).
Indeed the \(z\)-terms occur only in the auxiliary rows.
At \(T_i=0,\ z=p^{-L}\) the matrix becomes \(d\) copies of \(B(P)\), up to ordering of the indices.
This step uses just the pencil, with no inverse letters.
The valuation of each specialized minor is bounded below by the Gauss valuation minus \(Lldh(X)\), by the degree bound.
Thus (5) gives
\[
           \ell_a\big(B((T_i\otimes I_l+p^L z I_d\otimes P_i)_i)\big)
                   \ge d\,\ell_a(B(P))-Lldh(X).
\]
Divide by \(ld\), pass to the common limit of finite substitutions and subtract the auxiliary contribution.
Apply the result also to \(X^*\), for which \(h(X^*)=h(X)\).
We obtain
\[
                  0\le a\big(c_{p,a}(X)-\rho_{p,a}(X)\big)
                               \le Lh(X).                             \tag{9}
\]
Together with the sharp bound for the greatest ranks, telescoping proves (2) including convergence of the increments.
For completed rational expressions use the [bordered matrix of C663](Yin_C_A0663_v1.md#completed-rational-evaluations).
Its pivot is a unit at every precision and in the affiliated algebra by [C587](Yin_C_A0587_v1.md#two-evaluations-of-an-inverse) under \(D(F)\).
Elimination subtracts its size from both ranks, giving the asserted rank limit.

### Short supports in the generic matrices

We use two elementary facts about generic matrices over a field \(k_0\).
First, for every \(d\ge2\) distinct group words give pairwise nonproportional matrices.
Moreover any \(s\le d\) of them are linearly independent over \(k_0(T)\).

To see this take a field extension of \(k_0\) with \(2g\) distinct lines in two dimensions.
For each generator use its pair of lines as the two eigenspaces of a matrix with eigenvalues \(t,t^{-1}\), with \(t\) transcendental.
For either signed letter the leading coefficient in \(t\) is a projection onto one line along the other.
In a reduced word the product of those leading projections is nonzero of rank one, since consecutive retained lines never lie in the preceding kernels.
A nonempty reduced word therefore has nonscalar image.
For a finite list of distinct words choose a vector whose images have distinct lines.
The excluded vectors lie on the finitely many eigenlines of the nonscalar pairwise quotients, together with zero, and the field is infinite.

Act on the subspace of tensors of degree \(d-1\) fixed by permutations of the factors.
It has dimension \(d\) in every characteristic, with basis the sums over the distinct basis tensors having a given number of second coordinates.
In that basis the pure power of a vector \((u,v)\) has coordinates \(u^{d-1-j}v^j\), without binomial factors.
The chosen word images of that pure power are independent for a list of size at most \(d\), by the Vandermonde determinant after choosing a first coordinate nonzero on each line.
This gives a specialization witnessing the asserted independence of the generic word matrices, by a nonzero minor.

Second, a scalar group polynomial with nonzero generic value has invertible generic value.
We recall a direct argument for this use of the [generic division algebra observation of Amitsur](../audits/literature/DM18/readme.md#yin).
Put \(E=k_0(w_0,\ldots,w_{d-1})\) in independent variables and let \(\sigma\) cyclically permute them.
With one more variable \(t\), fixed by \(\sigma\), put
\[
  D(b)=\operatorname{diag}(b,\sigma b,\ldots,\sigma^{d-1}b),\qquad
  Ue_i=e_{i-1}\ (1\le i<d),\qquad Ue_0=t e_{d-1}.
\]
Thus \(U D(b)=D(\sigma b)U\) and \(U^d=t I_d\).
The sums \(\sum_{j<d}D(b_j)U^j\) for \(b_j\in E(t)\) form a division algebra over \(E^\sigma(t)\).
Indeed \(E\) is finite over \(E^\sigma\) since the \(w_i\) are roots of \(\prod_j(X-w_j)\).
Clear the denominators in \(t\) by multiplying by the products of their conjugates.
The remaining skew polynomials have a nonzero product for nonzero factors by their leading coefficients.
These polynomials embed since the different powers modulo \(d\) occupy disjoint cyclic diagonals and the powers of \(t\) are independent over \(E\).
Thus the finite-dimensional algebra has no zero divisors and is a division algebra.

The \(D(w_0)^iU^j\) for \(0\le i,j<d\) form a basis of \(M_d(E(t))\) over \(E(t)\) by Vandermonde on each cyclic diagonal.
Using these coordinates in every generic matrix is an invertible linear change.
If the evaluated polynomial is nonzero, specialize the coordinates to the infinite central field \(E^\sigma(t)\) keeping the generators invertible and one output entry nonzero.
This is possible by avoiding the zero set of a finite product of nonzero polynomials, by induction on the number of variables.
The result is a nonzero element of the division algebra, so the generic determinant is nonzero.

Consequently any nonzero reduction with at most \(d\) terms has \(\gamma_1=1\).
After lifting, its substituted determinant is a unit, giving rank one at every height.
Removing the common \(p\)-power by compatibility proves equality in (8) for all these scalars.

For a nonidentity \(w\in F\) every \(1-w^m\) with \(m\ge1\) has two terms since a nonempty cyclically reduced word has nonempty powers.
Every nonzero Laurent polynomial in \(w\) modulo \(p\) divides such a difference up to a unit.
Indeed after removal of a monomial the nonconstant case gives a polynomial with nonzero constant term, and the indeterminate is a unit in the finite quotient by this polynomial.
Thus every primitive Laurent polynomial gives a unit at the generic matrices modulo \(p\), and has full rank at every height for both ends of (8).

For a nonzero matrix over \((\mathbb Z/p^a)[w,w^{-1}]\) pick an entry \(p^j b\) of minimal coefficient valuation \(j<a\), with \(b\) primitive.
Put it in the first position and multiply all other rows by \(b\).
Subtract multiples of the first row to clear the first column.
Multiply the other columns by \(b\) and subtract multiples of the first column to clear the rest of the first row.
All these operations preserve both ranks since the square multipliers have full rank, by the [Sylvester product bound](Yin_C_A0673_v1.md#elementary-matrix-comparisons).
The pivot has rank \(1-j/a\) for both.
Induction on the remaining rectangle proves the cyclic assertion, with the trivial subgroup covered by the coefficient rank.

### Separation on the completion

The ranks \(c_{V,a}\) detect every nonzero element at each height.
Indeed after removal of a common \(\pi^j\) with \(j<a\), take a generic size at least two and at least the support size of the first nonzero reduction.
The two facts just proved give a unit there.
Thus the generic rank at height \(a\) is \(1-j/a>0\), a lower bound for \(c_{V,a}\) by greatestness.
This also gives positivity for any matrix with a nonzero entry by the product bound.

Take a nonzero element \(X\) of the completion at \(p\).
We can divide out the largest common \(p\)-power from its coefficients and use compatibility, since at each height only finitely many coefficients survive, also after division.
We may therefore suppose \(u=X\bmod p\ne0\).
The [Magnus expansion of C744 v2](Yin_C_A0744_v2.md#separated-powers) gives a nonzero coefficient at some word \(Y_{i_1}\cdots Y_{i_j}\) in the expansion of \(u\) at \(x_i=1+Y_i\), possibly with \(j=0\).
Use the same noncommuting variables in the matrix substitution \(x_i=T_i+Y_i I_d\) over \(\mathbb F_p(T)\), with variables commuting with the matrix coefficients.
The coefficient of that word is again nonzero, since it specializes at \(T_i=I_d\) to the previous coefficient times the identity.
Indeed the inverse letters expand as
\[
              \sum_{m\ge0}(-1)^m T_i^{-m-1}Y_i^m.
\]

Put \(a=Lj+1\) and take a finite integral lift of \(X\bmod p^a\).
In (7) the coefficient at the positive word \(y_{i_1}\cdots y_{i_j}\) is \((p^L z)^j\) times a matrix reducing to the nonzero coefficient above.
Only positive words appear even for inverse letters, so no other word can contribute by cancellation of group letters.
Thus the expanded matrix is nonzero at this height.
The positivity of \(c_{O',a}\) just proved gives \(\tau_a(X)>0\) and hence \(\rho_{p,a}(X)>0\).
This proves separation on the whole completion.

### Tests outside the prescribed classes

For \(m=d^2+1\), put \(\xi_i=x_1^i x_2 x_1^{-i}\) for \(1\le i\le m\) and let
\[
        f=\sum_{\sigma\in\mathfrak S_m}\operatorname{sgn}(\sigma)
                          \xi_{\sigma(1)}\cdots\xi_{\sigma(m)}.
\]
The reduced products record the initial exponent and all successive differences between the indices, so they are distinct.
The displayed alternating multilinear sum vanishes on \(m\) matrices of size \(d\) over any commutative ring.
Expand in matrix units and cancel by a transposition of two equal units, which always exist since \(m>d^2\).
Consequently \(\gamma_a(f)=0\) for all \(a\), giving the zero values in (3).
At generic size \(m!\) the reduction of \(f\) has full rank by the short support argument.
Thus \(c_{p,1}(f)=r(f)=1\).
Jensen's inequality on the singular values with the canonical trace gives
\[
                   \mathcal P(f)\le\tfrac12\log\tau(f^*f)
                                   =\tfrac12\log(m!).
\]
Here \(\tau\) denotes the group trace.
The contribution through height \(L\) at \(p\) to the left side in (2) is \(L\log p\).

For the matrix \(X_n\) use the cyclic shift of size \(n\) for \(x_1\) and a diagonal matrix of \(n\) distinct nonzero complex entries for \(x_2\), with all other generators sent to the identity.
After permuting coordinates the resulting matrix is the direct sum of \(n\) Vandermonde matrices, each using a cyclic ordering of the entries.
It is invertible.
Thus greatestness and [C1128](Yin_C_A1128_v1.md#tensor-products-with-free-groups) give \(r(X_n)=n\).
The summed trace of \(X_n^* X_n\) is \(n^2\), giving the asserted logarithm bound by Jensen after dividing the trace by \(n\).

By the characteristic polynomial identity the image \(W\) of \(x_2\) under (7) satisfies
\[
              \det(t I_d-T_2)\big|_{t=W}=0\pmod{p^L}.
\]
Here the determinant is taken in a central indeterminate before evaluation at \(W\).
Raising the polynomial to the power \(\lceil a/L\rceil\) gives a monic central relation at height \(a\).
It applies unchanged to all conjugates of \(W\).
Thus all block rows of the expanded \(X_n\) are central linear combinations of the first \(d\lceil a/L\rceil\) when there are that many rows.
For \(X_n^*\) use columns and the characteristic polynomial of \(T_2^{-1}\).
The product bound gives the stated upper bound on \(\rho_{p,a}(X_n)\) after normalization by \(d\).
At \(n=2ad\) the deficit through height \(a\) is at least \(an(\log p)/2\), greater than \(\mathcal P(X_n)\) if \(p^a>2ad\).

This last calculation also gives a necessary condition on **any** family satisfying the unrestricted [C663 (2)](Yin_C_A0663_v1.md#statement) on \(F\).
At each prime and height its rank \(r_{p,a}\) must satisfy
\[
                   r_{p,a}(X_n)\ge n\left(1-\frac{\log n}{2a\log p}\right).
\]
In particular a substitution into an algebra in which the image of \(x_2\) satisfies a monic central polynomial of degree \(b\) could realize this rank only if
\[
                       b\ge \max_{n\ge1} n\left(1-\frac{\log n}{2a\log p}\right).
\]
Indeed the same row argument applies to any normalized rank pulled back along that substitution.
This condition requires exponential growth with the height, already by taking \(n=\lfloor p^{2a}/2\rfloor\).
It uses centrality in the target algebra and gives no such constraint on lifting an arbitrary first rank without a central relation at higher precision.

### Endomorphisms and ordered products

Put \(A_w=w(T)\) over \(\mathbb F_p(T)\).
The ideal \(J\) is the kernel of this representation of the group algebra.
For \(u\in J\) the identity \(u(T)=0\) holds already over the localization of the polynomial ring at the generator determinants.
Every group endomorphism gives a substitution in this ring, since all word matrices have unit determinant there.
This proves invariance of \(J\) in the sense of inclusion of its image.
It also proves the triangular assertion.
With the old letters acting block diagonally by these substitutions, \(J\) maps to zero on every block, so products with the images of additional letters on either side still vanish.
In fact no triangularity of the additional letters is needed.
This observation concerns relations appearing as factors in different positions as in [C1129 (4)](Yin_C_A1129_v1.md#linearization-at-the-identity).

For nonzero \(u=\sum_w c_w w\in J\), let \(b=|\operatorname{supp}u|-1\), so \(b\ge2\) by the short support assertion.
Pairwise nonproportionality of the \(A_w\) gives
\[
                        \sum_w c_w A_w^{\otimes b}\ne0.
\]
Indeed fix one word in the support.
For each other word take a linear functional over \(\mathbb F_p(T)\) vanishing on its matrix and nonzero on that of the fixed word.
The tensor product of the functionals separates the sum.
This uses a repeated label as in the [diagonal interpolation in C591 v2](Yin_C_A0591_v2.md#interpolation-on-the-support).

Choose a nonzero entry with row indices \((i_1,\ldots,i_b)\) and column indices \((j_1,\ldots,j_b)\).
It is the \((i_1,j_b)\) entry of
\[
               \sum_w c_w A_w B_1 A_w B_2\cdots B_{b-1} A_w,
                    \qquad B_l=E_{j_l,i_{l+1}}.                     \tag{10}
\]
The word matrices span all matrices over \(\mathbb F_p(T)\).
In fact the \(T_1^i T_2 T_1^j\) for \(0\le i,j<d\) are a basis.
Specialize \(T_1\) to a diagonal with distinct nonzero entries over an infinite extension and \(T_2\) to an invertible matrix with no zero entries, for example a Vandermonde matrix at those entries.
After dividing each coordinate by the corresponding entry of the second matrix the assertion follows from the Vandermonde determinant on both indices.
The basis property at this specialization proves it generically.

By multilinearity (10) is therefore nonzero for some \(B_l=A_{g_l}\) with \(g_l\in F\).
Put \(h_1=1,\ h_{l+1}=h_l g_l\), and \(\alpha_l(w)=h_l w h_l^{-1}\).
The generic image of the sum in (4), multiplied on the right by \(A_{h_b}\), is exactly (10) with this choice.
This proves (4).

### Greatest scalar extensions

Extension to \(k\) by the same generic matrices preserves the rank of every original matrix, since \(\mathbb F_p(T)\) embeds in \(k(T)\).
Its kernel is \(J_k=k\otimes_{\mathbb F_p}J\), by exactness of tensoring over a field and the injection \(k\otimes_{\mathbb F_p}\mathbb F_p(T)\hookrightarrow k(T)\) obtained by clearing denominators.
Every extending rank on \(A[F]\) kills \(A\otimes_k J_k\) by the product bound and subadditivity.

For the converse let \(K_0\) be the valued field in the statement, with coefficient field \(l\) over \(k\).
Extend the valuation by the Gauss rule to \(K_0(T)\).
It still has value group \(\mathbb R\) and has coefficient field \(l(T)\).
Indeed after scaling numerator and denominator to minimum coefficient value zero a rational function of value zero reduces to a quotient of nonzero residue polynomials.
This also gives multiplicativity of the Gauss rule.

Write \(A'\) for the corresponding scalar ring in this field, using the same cutoff if present.
The map \(A\otimes_k k(T)\rightarrow A'\) is injective.
Clear denominators from \(k[T]\), which are units if nonzero.
A nonzero polynomial in \(A[T]\) survives by the Gauss rule, since in the truncated case some lifted coefficient has value less than \(t\).
Consequently the generic representation over \(A'\) has kernel exactly \(A\otimes_k J_k\).

On \(A'\) use field rank over \(K_0(T)\) in the untruncated case.
At a cutoff use [C1151 (1)](Yin_C_A1151_v1.md#a-single-multiplier) for the scalar algebra \(l(T)\).
This gives rank \(1-s/t\) to each nonzero scalar of order \(s<t\).
In both cases the induced rank on the generic representation divided by \(d\) extends the rank over \(k[F]\), since the coefficient field \(k(T)\) carries ordinary rank by elimination.
Every nonzero matrix in the image has positive rank by restricting to a nonzero entry.
Thus the greatest rank, which exists by [C1154 (1)](Yin_C_A1154_v1.md#statement), has the asserted kernel.
At the cutoff the same theorem and C1151 give
\[
                       \rho(u_{t/2}Y)=\tfrac12 r_l(Y)
\]
for the greatest rank \(\rho\), every scalar of order \(t/2\) and every matrix \(Y\) over \(l[F]\), with \(r_l\) the greatest residue field extension of the specified rank on \(k[F]\).

These scalar extensions have characteristic \(p\).
They preserve the first kernel and keep the sum in (4) outside it.
The family on \((\mathbb Z/p^a)[F]\) uses the separate construction (7).
The unrestricted estimate excludes that construction, and the argument leaves open whether every family satisfying the unrestricted estimate has faithful first rank.

### Sources and scope of inspection

On 21 December 2026 UTC I checked the statements of [Iwamasa, Theorems 1.1 and 2.2](../literature/pdf/Iwa26--arxiv-v1.pdf#page=2) against pp. 1–4 of arXiv v1 for the field, generic variables, the exception for the constant coefficient and the normalization.
For this argument I accept them as stated over arbitrary fields, including finite fields.
This extends the use over the complex numbers in the [earlier source record](../audits/literature/Iwa26/Yin_U001.md#iwa26-u001).
I also compared [Proposition 4.5 on pp. 20–21](../literature/pdf/Iwa26--arxiv-v1.pdf#page=20) on degree in a central variable.
I did not audit the complete proofs.

I checked [Hamada and Hirai, Section 4, pp. 19–21](../audits/literature/HH21/readme.md#yin), especially (4.3), the Val-Det scaling and Proposition 4.3, for the method used in applying (6).
The valuation calculation here proves the needed scaling argument directly.
For the division algebra attribution I checked [Derksen and Makam, Theorem 2.5 and pp. 6–7](../audits/literature/DM18/readme.md#yin).
The proof above uses an explicit division algebra over an auxiliary field.
The search for related arguments covered generic matrix identities, noncommutative Vandermonde matrices, valuation and determinant methods and stable finiteness of group algebras.
It makes no priority determination.

## Current assessment

[Selected decision](#decision-reviewed-first-kernel)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-21T20:57 |
| status | open |
| reason | The uniform size calculation, the compatible family, its exact comparisons and their limits await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The uniform size, all rank and completion assertions, the degree bound, scalar extension and propagation of relations. |
| argument | [Argument](#argument) | Whole argument including (1)–(10), the alternating sum, the Vandermonde tests at every height and the source qualifications. |
| dependency | [C1125](Yin_C_A1125_v1.md#decision-reviewed-finite-tests) | Greatest rank on free variables and cofinal finite quotient approximation for all coefficient rings. |
| dependency | [C1128](Yin_C_A1128_v1.md#decision-reviewed-relative-continuity) | Identification of the greatest extension of ordinary complex rank with regular rank on the free group. |
| dependency | [C587](Yin_C_A0587_v1.md#decision-reviewed-completed-ring-evaluations) | Completed rational expressions, invertibility of the pivot and evaluation under the determinant hypothesis. |
| dependency | [C663](Yin_C_A0663_v1.md#decision-full-reviewed-scope) | Bordered calculation for completed rational expressions and formulation of the unrestricted comparison. |
| dependency | [C673](Yin_C_A0673_v1.md#decision-reviewed-prime-contributions) | Sylvester product inequality for full-rank row and column changes. |
| dependency | [C744 v2](Yin_C_A0744_v2.md#decision-reviewed-power-tests) | Magnus expansion of a group polynomial over a finite field. |
| dependency | [C1151](Yin_C_A1151_v1.md#decision-reviewed-abstract-orders) | Rank on the truncated valued scalars and single multiplier equality over the residue field. |
| dependency | [C1154](Yin_C_A1154_v1.md#decision-reviewed-greatest-valued-extensions) | Greatest rank on a valuation ring and at a cutoff. |
| dependency | [Iwa26](../literature/pdf/Iwa26--arxiv-v1.pdf#page=2) | Theorems 1.1 and 2.2, over arbitrary fields as specified [above](#sources-and-scope-of-inspection). |
| support | [HH21](../audits/literature/HH21/readme.md#yin) | Section 4, minimum coefficient valuation and the scaling of the deficient block. |
| support | [DM18](../audits/literature/DM18/readme.md#yin) | Attribution of the generic division algebra argument. |
| support | [C1129](Yin_C_A1129_v1.md#linearization-at-the-identity) | Ordered positions in triangular evaluations. |
| support | [C591 v2](Yin_C_A0591_v2.md#interpolation-on-the-support) | Diagonal copies of one label and interpolation. |
| support | [C752](Yin_C_A0752_v1.md#statement) | Earlier tests for short supports. |

### Decision reviewed-first-kernel

| Field | Value |
| --- | --- |
| date | 2026-12-21T21:06 |
| status | proved |
| reason | The independent inspection confirms the generic pencil formula, the simultaneous restricted comparisons and the explicit violations of the unrestricted comparison. The first-level kernel is an obstruction to the restricted tests. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The uniform size, all rank and completion assertions, the degree bound, scalar extension and propagation of relations. |
| argument | [Argument](#argument) | Whole argument including (1)–(10), the alternating sum, the Vandermonde tests at every height and the source qualifications. |
| dependency | [C1125](Yin_C_A1125_v1.md#decision-reviewed-finite-tests) | Greatest rank on free variables and cofinal finite quotient approximation for all coefficient rings. |
| dependency | [C1128](Yin_C_A1128_v1.md#decision-reviewed-relative-continuity) | Identification of the greatest extension of ordinary complex rank with regular rank on the free group. |
| dependency | [C587](Yin_C_A0587_v1.md#decision-reviewed-completed-ring-evaluations) | Completed rational expressions, invertibility of the pivot and evaluation under the determinant hypothesis. |
| dependency | [C663](Yin_C_A0663_v1.md#decision-full-reviewed-scope) | Bordered calculation for completed rational expressions and formulation of the unrestricted comparison. |
| dependency | [C673](Yin_C_A0673_v1.md#decision-reviewed-prime-contributions) | Sylvester product inequality for full-rank row and column changes. |
| dependency | [C744 v2](Yin_C_A0744_v2.md#decision-reviewed-power-tests) | Magnus expansion of a group polynomial over a finite field. |
| dependency | [C1151](Yin_C_A1151_v1.md#decision-reviewed-abstract-orders) | Rank on the truncated valued scalars and single multiplier equality over the residue field. |
| dependency | [C1154](Yin_C_A1154_v1.md#decision-reviewed-greatest-valued-extensions) | Greatest rank on a valuation ring and at a cutoff. |
| dependency | [Iwa26](../literature/pdf/Iwa26--arxiv-v1.pdf#page=2) | Theorems 1.1 and 2.2, over arbitrary fields as specified [above](#sources-and-scope-of-inspection). |
| support | [HH21](../audits/literature/HH21/readme.md#yin) | Section 4, minimum coefficient valuation and the scaling of the deficient block. |
| support | [DM18](../audits/literature/DM18/readme.md#yin) | Attribution of the generic division algebra argument. |
| support | [C1129](Yin_C_A1129_v1.md#linearization-at-the-identity) | Ordered positions in triangular evaluations. |
| support | [C591 v2](Yin_C_A0591_v2.md#interpolation-on-the-support) | Diagonal copies of one label and interpolation. |
| support | [C752](Yin_C_A0752_v1.md#statement) | Earlier tests for short supports. |
| review | [R1109](../audits/reviews/Yin_R_A1109_v1.md#finding) | All statements and proofs, source comparisons and the lower degree bound under the unrestricted comparison. |
