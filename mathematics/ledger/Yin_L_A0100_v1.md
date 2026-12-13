---
author: Yin
---
# Limits on encoding small rational eigenvalues by integral group-ring matrices

The [lower-bound question in A0006](../tasks/Yin_T_A0006_v2.md#contract) asks in particular whether a fixed matrix size and a bounded sum of absolute coefficients allow logarithmic determinants tending to \(-\infty\).
One way this could happen is for a fixed positive amount of spectral mass to occur at strictly positive singular values tending to zero.
The [modular comparison of projections](../claims/Yin_C_A0464_v1.md#statement) and the [torsion-free construction](../claims/Yin_C_A0465_v1.md#statement) suggest using the eigenvalue \(1/q\) on the kernel of an integral matrix congruent to the identity modulo \(q\).
For example, the latter construction gives \(q=3\) and a kernel of dimension one in size two.
Taking powers preserves that space but increases the coefficient norm.

This exploration tests whether one can keep the norm bounded by changing the formula on the same space, varying the lifts, or adjoining a symbolic system with finite components of unbounded sizes.
The last test gives a uniform lower bound on the contribution of the rational eigenspace even for polynomials of unbounded degree at bounded operator norm.
The other spectral subspaces remain uncontrolled.
Yin's delegated research agent derived these arguments on 13 December 2026 and checked them at `2026-12-13T17:23` UTC.
They have not received independent review.
The applications use the stated inputs from C464 and C465 and do not assess the underlying group constructions.

Use left convolution, the group trace summed on the matrix diagonal, denoted by \(\operatorname{tr}\), and the omitted-zero logarithm \(\mathcal P\) of A0006.
Write \(\|\cdot\|\) for operator norm, \(\|B\|_2^2=\operatorname{tr}(B^*B)\) for matrices and \(\|B\|_{\ell^1}\) for the sum of absolute coefficients in all entries.
For integral matrices with \(d\) columns,
\[
    \|B\|\le\|B\|_{\ell^1}\le\|B\|_2^2\le d\|B\|^2 .
\]
The middle inequality holds coefficient by coefficient.

## Keeping the same projection

Fix a nonzero orthogonal projection \(\pi\in M_d(\mathcal N(K))\) for a discrete group \(K\), and \(C>0\).
For every overgroup \(G\supset K\) and every integral group-ring matrix \(B\) over \(G\) with \(d\) columns and \(\|B\|\le C\), one has
\[
             B\pi=0\quad\text{or}\quad
             \|B\pi\|_2\ge\delta(\pi,C)>0 .                       \tag{1}
\]
In particular only finitely many complex scalars \(\lambda\) can occur in \(B\pi=\lambda\pi\) for square matrices under these bounds.

To prove (1), separate each row of \(B\) into parts supported on individual left cosets \(gK\).
Right multiplication by \(\pi\) keeps their Fourier supports in the same cosets, by approximation in the tracial Hilbert space norm \(\|\cdot\|_2\) by finite sums supported in \(K\).
Thus the squared norms add, both over rows and over cosets.
In any sequence contradicting (1), keep one row part with nonzero product and translate its support into \(K\).
The resulting rows \(b_n\) have uniformly bounded coefficient sums and \(0<\|b_n\pi\|_2\rightarrow0\).

Apply the [separation of translates used for integral powers](Yin_L_A0098_v1.md#integral-powers).
After taking a subsequence the lists of nonzero integer coefficients and their column indices are fixed.
For each pair of labels \(h_{i,n},h_{j,n}\in K\), arrange that \(h_{i,n}^{-1}h_{j,n}\) is constant or leaves every finite subset of \(K\).
This is possible successively for the finitely many pairs.
The constant differences define equivalence classes.
Factoring one left translation from each class gives
\[
                 b_n\pi=\sum_c h_{c,n} \xi_c
\]
with fixed rows \(\xi_c\) of square-summable coefficients.
Distinct classes have relative translations escaping every finite subset.
Their cross inner products tend to zero, first for finitely supported rows by disjointness and then for square-summable rows by density.
Consequently \(\|b_n\pi\|_2^2\rightarrow\sum_c\|\xi_c\|_2^2\).
Every \(\xi_c\) must vanish, contradicting the nonzero products.

For the scalar assertion, the part of \(B\) supported in \(K\) already acts by \(\lambda\) on \(\pi\) by the same coset separation.
It has norm at most \(C\) by compression to \(\ell^2(K)^d\).
Apply (1) to differences of these parts with bound \(2C\).
The distinct scalars have separation at least \(\delta(\pi,2C)/\|\pi\|_2\) in the disk of radius \(C\).

There is also a restriction when the small spectral projections vary inside a single group.
For integral square \(B_n\) of fixed size and bounded norm, let \(\pi_n=\mathbf1_{(0,\epsilon_n]}(|B_n|)\), with \(\epsilon_n\rightarrow0\).
No subsequence can converge in \(\|\cdot\|_2\) to a nonzero projection \(\pi\).
Indeed \(\|B_n\pi\|_2\le C\|\pi-\pi_n\|_2+\epsilon_n\|\pi_n\|_2\) along that subsequence.
By (1), eventually \(B_n\pi=0\), whence \(\pi_n\pi=0\), contradicting convergence.

## Varying the two lifts

Let \(q\ge2\) be an integer and \(S\) an integral square matrix of deficient regular rank with \(S\equiv I\bmod q\).
The [Gram construction](../claims/Yin_C_A0464_v1.md#integral-elimination) always satisfies
\[
               \left\|(I-S^*S)/q\right\|\ge q-2 .                 \tag{2}
\]
Indeed \(S-I\ne0\) has a coefficient of magnitude at least \(q\), so \(\|S\|\ge q-1\).
Now use \(\|I-S^*S\|\ge\|S\|^2-1\).

One could try \((I-S)/q\) instead.
For the [relator matrix \(W\)](../claims/Yin_C_A0465_v1.md#a-rank-one-matrix-with-augmentation-four-times-the-identity) take
\[
               S=UWV,\qquad U=M(I+E),\qquad V=N(I+F),
\]
where \(M,N\) are positive multiples of \(q\) and
\(\|E\|_{\ell^1},\|F\|_{\ell^1}\le1\).
This includes the [choice of integral lifts in C465](../claims/Yin_C_A0465_v1.md#a-rank-one-matrix-congruent-to-the-identity) at \(q=3\).
For varying \(q\) the following is conditional on obtaining such lifts, in any overgroup of the Promislow group.
Even without taking a Gram matrix,
\[
    \|S\|\ge MN/9216,\qquad
    \|(I-S)/q\|\ge q/9216-1/q .                                   \tag{3}
\]

All four entries of \(W\) are nonzero integral elements by its displayed formula and the affine action in C465.
Thus each entry has norm at least one, and \(\|W\|\le\|W\|_{\ell^1}\le12\).
Put \(\eta=1/48\).
If all entrywise coefficient sums of \(E\) are below \(1-\eta\), the sum of their squares is at most \(1-\eta\).
The operator norm is bounded by the square root of that sum, by applying Cauchy–Schwarz to each output row.
Hence \(I+E\) is invertible with inverse norm at most \(1/(1-\sqrt{1-\eta})\le96\).
Otherwise there is a row of \(E\) with coefficient sum at most \(\eta\), namely the row avoiding an entry of mass at least \(1-\eta\).
The same alternatives for \(F\) give an inverse bound or a column of mass at most \(\eta\).

With both inverse bounds, \(\|(I+E)W(I+F)\|\ge1/96^2\).
With just one inverse bound, remove that factor at cost at most 96 and retain the indicated row or column on the other side.
Its norm before perturbation is at least one, and the change is at most \(12\eta\), giving a lower bound \((1-12\eta)/96\) for the full product.
With a small row and a small column, use their intersection in the product.
The three changes from the corresponding entry of \(W\) have total norm at most \(12(2\eta+\eta^2)\).
These estimates imply (3).
They allow arbitrary sizes of the supports of the lifts.

### Other matrices acting on the moving kernel

When the right lift is close to a scalar, a short vector tests even matrices unrelated to the two formulas above.
Use \(a,b\) of C465 and set \(y=b^2\), \(d_0=b^{-1}a^2\).
The column
\[
        v=\binom{(1-d_0)(1-a)}{-y^{-1}a(y^{-1}-a)(1-a)}
              \in\ker W,\qquad \|v\|_{\ell^2}^2=8                  \tag{4}
\]
is viewed as a vector on the group.
Indeed \(d_0^2=y^{-1}\), since \(b\) inverts \(a^2\) by conjugation.
Therefore
\[
  W_{11}v_1=(1+a)(1-y^{-1})(1-a)
        =(y-1)(y^{-1}-a)(1-a)=-W_{12}v_2 .
\]
The row relation \((a-1,b-1)W=0\) and injectivity of \(b-1\) give the second component of \(Wv=0\).
The first component of \(v\) has four distinct labels by the four linear parts in the affine action.
In the second, before the common left factor, \(y^{-1},y^{-1}a,a,a^2\) are distinct since \(y\) and \(a^2\) are independent translations and \(a\) has nontrivial linear part.
All eight coefficients have magnitude one.

Write \(\pi\) for the kernel projection of \(UWV\), allowing arbitrary \(U\) of size two and \(V=N(I+F)\) with \(N\ne0\) and \(\rho=\|F\|<1/2\).
Put \(\alpha=\rho/(1-\rho)<1\).
Since \((I+F)^{-1}v\in\operatorname{ran}\pi\), the geometric series gives
\[
               \|(I-\pi)v\|_{\ell^2}\le\alpha\sqrt8,
               \qquad \pi v\ne0 .
\]
For any integral matrix \(B\) of size two on the same overgroup, with \(\|B\|\le C\), this implies
\[
 \begin{aligned}
 \pi\le\mathbf1_{(0,\epsilon]}(|B|)
       &\ \Longrightarrow\quad \epsilon+C\alpha\ge1/\sqrt8,\\
 B=B^*,\quad B\pi=\lambda\pi,\quad \lambda\notin\mathbb Z
       &\ \Longrightarrow\quad 2C\alpha\ge1/8 .
 \end{aligned}                                                      \tag{5}
\]
In the first case \(Bv\ne0\) because the spectral band excludes the kernel.
Its integer coordinates give norm at least one, whereas splitting \(v\) by \(\pi\) gives the upper bound \((\epsilon+C\alpha)\sqrt8\).
In the second case \(Bv\) cannot be proportional to \(v\).
Any such scalar is an integer by a unit coordinate of \(v\), and selfadjointness would force \(v\perp\operatorname{ran}\pi\).
Some two-row minor of \((v,Bv)\) is therefore a nonzero integer.
Subtracting \(\lambda v\) from the second column preserves this minor and bounds its magnitude by
\[
          \sqrt8\,\|(B-\lambda)v\|_{\ell^2}
                   \le 8\cdot 2C\alpha ,
\]
using \(|\lambda|\le C\) and \((B-\lambda)\pi=0\).
This proves (5) without a congruence assumption.

## The cost of the modular factorization

Even if the scalar shifts are dropped, bounded supports in a factorization impose an arithmetic restriction.
Let \(W\in M_{r,t}(\mathbb ZG)\) have regular rank less than \(m\), with \(w\) nonzero coefficients counted across all entries, each of magnitude at most \(H\ge1\).
Suppose \(U\in M_{m,r}((\mathbb Z/q\mathbb Z)G)\) and \(V\in M_{t,m}((\mathbb Z/q\mathbb Z)G)\) have \(a_0,b_0\) nonzero coefficients respectively and
\[
                            UWV=I_m\bmod q .
\]
Put \(n=a_0+b_0\) and \(s=a_0b_0w+m\).
For \(q\ge2\) one has
\[
    \log q\le 4n(n+1)2^n
    \bigl(\log H+\log s+2(n+7)\log(2(n+1))\bigr).                    \tag{6}
\]

As in the [coefficient equations of C94](../claims/Yin_C_A0094_v1.md#the-integral-coefficient-scheme), retain the actual group labels.
Replace the \(a_0+b_0\) coefficients in the two outer matrices by distinct commuting indeterminates.
The coefficients of \(UWV-I_m\) give at most \(s\) nonzero integral equations of degree at most two.
For any monomial using one variable from each side, the two positions fix the intervening entry of \(W\).
The output label and the two outer labels then determine at most one label of that entry by group cancellation.
Thus the coefficient height is at most \(\log H\).

There is no complex solution because the regular rank of a product through \(W\) is at most the rank of \(W\), by range inclusion and polar decomposition.
Apply [Krick, Pardo and Sombra, Theorem 1, p. 2](../literature/pdf/KPS01--arxiv.pdf#page=2) with these bounds.
As in C94 we enlarge the logarithmic term.
The theorem supplies a nonzero integer in the ideal of the equations over the integral polynomial ring whose logarithmic magnitude is at most the right hand side of (6).
Evaluation at the modular coefficients makes this integer zero modulo \(q\), proving (6) also for composite \(q\).
For the fixed \(W\) of C465, unbounded \(q\) thus requires unbounded support in the outer matrices.
This estimate alone gives no bound on the support remaining after multiplication and division by \(q\).

## Finite components in a symbolic system

An alternative is to use the rational eigenvalue at every step of a computation of unbounded duration.
For computations giving finite components almost surely, the determinant cost on that eigenspace can be bounded independently of the distribution of their sizes.

Let \(J=A\rtimes\Gamma\) with \(A\) countable discrete abelian and \(\Gamma\) countable discrete.
For \(B\in M_k(\mathbb QJ)\) choose a positive integer \(D\) with
\[
           C=DB=\sum_{a,g}C_{a,g}\,a g\in M_k(\mathbb ZJ).
\]
Use additive notation within \(A\), and write \(g a\) in the argument of a character for the action of \(g\) on \(a\).
For a Haar character \(\chi\in\widehat A\), put
\[
         (C_\chi\xi)(r)=\sum_{a,g}C_{a,g}\chi(r^{-1}a)\xi(g^{-1}r)
                       \qquad(r\in\Gamma).
\]
On the vertex set \(\Gamma\) join two distinct vertices whenever a \(k\times k\) block of \(C_\chi\) between them in either direction is nonzero.
Let \(F_\chi\) be the component of the identity \(e\).
If \(F_\chi\) is finite almost surely, then
\[
           \mathcal P_J(B)\ge-\operatorname{rk}_J(B)\log D,
           \qquad
           D\lambda\ \text{is an algebraic integer for every eigenvalue }
           \lambda\ \text{of }B .                                   \tag{7}
\]
Here \(\operatorname{rk}_J\) uses the summed trace on the range projection.
No soficity hypothesis on \(\Gamma\) enters this test.

### Trace on the actual group coordinates

Compare the finite-component trace in [Grabowski, arXiv:1409.3212v3, Lemma 5 and (8), pp. 6–7](../literature/pdf/Gra15--arxiv-v3.pdf#page=6).
We work on \(\Gamma\) itself so that stabilizers of characters cause no identifications.
The Fourier map sends the basis vector at \(b h\in J\) to the function \(\chi\mapsto\chi(h^{-1}b)\delta_h\).
This is unitary by character orthogonality and completeness on each coordinate \(h\).
The multiplication law \((a g)(b h)=(a+g b)(gh)\) gives the displayed \(C_\chi\).
In particular the canonical trace of a bounded positive spectral test of \(|C|\), summed on the matrix diagonal, is the expectation of the trace of the block at \((e,e)\).
The same holds for the kernel projection of \(C-zI\) for any \(z\), by spectral calculus on \(|C-zI|\).

Write \(u_\chi(r)\) for the diagonal block trace of any such test.
Rerooting by \(r\mapsto rh\) replaces \(\chi\) by \(h\chi\) defined by \((h\chi)(a)=\chi(h^{-1}a)\).
In particular \(u_\chi(h)=u_{h\chi}(e)\), and \(h\in F_\chi\) exactly when \(h^{-1}\in F_{h\chi}\).
On this event \(F_{h\chi}=F_\chi h^{-1}\).
Haar measure is invariant under the change \(\chi\mapsto h\chi\), so
\[
 \mathbb E\frac{\sum_{h\in F_\chi}u_\chi(h)}{|F_\chi|}
    =\sum_{h\in\Gamma}\mathbb E
       \frac{\mathbf1_{\{h^{-1}\in F_\chi\}}\,u_\chi(e)}{|F_\chi|}
    =\mathbb E u_\chi(e) .                                           \tag{8}
\]
The finite component reduces both \(C_\chi\) and its adjoint.
Thus the numerator on the left is the ordinary matrix trace of the test on \(C_\chi[F_\chi]\).
Apply (8) separately to the positive part of the logarithm and to increasing bounded truncations of its negative part, assigning value zero at zero.

### Arithmetic on a component

Fix a finite set \(F\subset\Gamma\) containing \(e\).
The event \(F_\chi=F\) is determined by the internal blocks and the finitely many possible boundary blocks in both directions.
Connectivity inside and the vanishing of every boundary block are the required tests.
All the involved characters are evaluated on a finitely generated subgroup \(A_F\) of \(A\), isomorphic to \(\mathbb Z^\ell\oplus L\) with \(L\) finite.
The restrictions have Haar law on \(\widehat A_F\), since their Fourier integrals vanish on each nonzero element of \(A_F\).

At each \(\theta\in\widehat L\) the entries are Laurent polynomials in the torus coordinates, with coefficients in \(\mathbb Z[\zeta]\) for a root of unity \(\zeta\) of order the exponent of \(L\).
A nonzero Laurent polynomial vanishes only on a Haar null set.
Consequently the event selects whole tori up to null sets.
This selection is invariant under the Galois group of \(\mathbb Q(\zeta)\) over \(\mathbb Q\), which permutes the \(\theta\)'s by acting on their values and preserves all polynomial identities.

If \(C_\chi[F]\) vanishes identically on a selected torus, its entire orbit contributes zero.
Otherwise choose a minor \(p\) of largest size \(s_0\) among those which do not vanish identically on this torus.
The same minor works throughout the orbit, with conjugate coefficients, and the rank is \(s_0\) almost everywhere.
The product of the \(s_0\) positive singular values dominates \(|p|\), since it is the norm of the \(s_0\)-th exterior power and the minors are entries of that power.
For the lexicographically leading coefficient \(c\) of \(p\), the [Laurent polynomial logarithm and one-variable circle formula](../audits/literature/Luc22/Yin_U001.md#the-determinant-excludes-the-kernel) give
\[
                           \int\log|p|\ge\log|c| .
\]
Indeed integrate in the first variable using its leading coefficient polynomial, then repeat in order.
At each step integrability holds for a nonzero Laurent polynomial, and the exceptional parameters where the leading coefficient vanishes form a null set.
With no free variable the inequality is equality.

Average over the Galois group, which counts every torus in the orbit equally.
The product of all conjugates of \(c\), with these multiplicities, is a nonzero rational integer since \(c\) is an algebraic integer.
Thus the orbit average of the omitted-zero logarithm of \(C_\chi[F]\) is nonnegative.
The factor \(1/|F|\) in (8) is constant throughout the event.
After this division the positive part is bounded by \(k\log\max(1,\|C\|_{\ell^1})\) on every component.
Summing over the countably many \(F\) therefore bounds the total negative part by the total positive part and proves \(\mathcal P_J(C)\ge0\).
Scaling by \(D\) changes the logarithm by \(\operatorname{rk}_J(B)\log D\).

If \(B\) has an eigenvalue \(\lambda\), the kernel test in (8) at \(z=D\lambda\) has positive trace.
On some selected torus the polynomial \(\det(C_\chi[F]-D\lambda I)\) vanishes on a set of positive measure and hence identically.
Setting the free coordinates to one gives a matrix of algebraic integers with eigenvalue \(D\lambda\).
Its monic characteristic equation implies the remaining assertion of (7).

### Application to the rational eigenspace

Here \(K\) may be any discrete group.
Let \(T\in M_2(\mathbb ZK)\) be selfadjoint and let \(\pi=\mathbf1_{\{1/3\}}(T)\) have trace one as in C465.
For arbitrary integral \(B_j\in M_k(\mathbb ZJ)\), consider the single finite matrix
\[
     X=\sum_{j=0}^l T^j\otimes B_j
                   \in M_{2k}(\mathbb Z[K\times J]),\qquad
     B=\sum_{j=0}^l 3^{-j}B_j .
\]
The projection \(\pi\otimes I_k\) reduces \(X\).
The restriction acts by \(B\) on the second factor and its trace contribution is exactly \(\mathcal P_J(B)\) by the product trace and \(\operatorname{tr}\pi=1\).
Under the finite-component hypothesis for \(B\), equation (7) with \(D=3^l\) gives a lower bound \(-kl\log3\) and excludes transcendental eigenvalues on this subspace.

If \(\|X\|\le C_0\) and \(T\) is fixed, there is a uniform bound even when \(l\) varies.
For each pair of matrix indices in the \(k\) coordinates and each \(h\in J\), extract the corresponding \(2\times2\) coefficient of \(X\) over \(K\).
Its norm is at most \(C_0\), by restricting input to the identity coordinate of \(J\) and output to \(h\).
It acts on \(\pi\) by the rational coefficient of \(B\) at the same indices and label.
By (1) only finitely many such rational values occur, independently of \(J\) and \(l\).
Take a common denominator \(D_0\) of these values in (7).
This bounds the logarithmic contribution below by \(-k\log D_0\).
The argument gives existence of \(D_0\) without a numerical estimate.

The finite-component hypothesis concerns the actual nonzero blocks after substitution.
Long finite orbits with an infinite mean length still obey the estimate.
A construction using infinite components, a different moving subspace, or interaction with the complementary spectrum needs a separate analysis.
In particular these tests neither prove individual determinant class for arbitrary integral matrices nor settle the uniform bounds of A0006.
