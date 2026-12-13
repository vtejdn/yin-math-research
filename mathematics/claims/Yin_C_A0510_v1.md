---
author: Yin
---

# Denominators and distance from integral coefficients for sums of cyclic inverses

The delegated researcher developed this project deduction for Yin on 13 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [S25](../strategies/Yin_S_A0025.md#route).
The main agent proposed testing \(2-g\) in place of the [prime pivots in C478](Yin_C_A0478_v1.md#combining-the-congruences).
For \(g\) of order \(n\),
\[
     (2-g)^{-1}=\frac{\sum_{a=0}^{n-1}2^{n-1-a}g^a}{2^n-1},
     \qquad \|(2-g)^{-1}\|_{\ell^1}=1 .
\]
The large denominator comes with many nonintegral coefficients.
We bound how far translates of such inverses can cancel each other, even when the cyclic groups, their intersections and the ambient group vary.
This tests the choice of Schur complement itself, complementing the [augmentation test for subsequent elimination](Yin_C_A0506_v1.md#statement).

## Statement

Use the coefficients of left convolution over an arbitrary discrete group \(G\).
For a complex coefficient function \(X\) put
\[
       d_{\mathbb Z}(X)=\sup_{x\in G}\operatorname{dist}(X(x),\mathbb Z).
\]
The coefficient functions \(X\) on \(G\) below vanish at infinity, so \(d_{\mathbb Z}(X)=0\) means \(X\in\mathbb ZG\).
The width of a nonzero Laurent polynomial is the difference of the largest and smallest exponents in its support.
It is primitive over \(\mathbb Z\) if its coefficients have greatest common divisor one.

### Cyclic inverses

Let \(s,D\ge1\) be integers and put
\[
     X=\sum_{i=1}^{s} c_i z_i p_i(h_i)^{-1},
     \qquad c_i\in\mathbb Z,\quad z_i,h_i\in G,                       \tag{1}
\]
where \(p_i\in\mathbb Z[t,t^{-1}]\) is primitive of width at most \(D\) and \(p_i(h_i)\) is invertible in \(\ell^1(\langle h_i\rangle)\).
There is no commutation hypothesis between different terms.

1. If at most \(r\) coefficients of \(X\) are nonintegral, for an integer \(r\ge1\), put
   \[
                N_*=2rsD(2s^2D)^{s-1}.                             \tag{2}
   \]
   Modulo \(\mathbb ZG\), \(X\) is the sum of a subcollection of (1) with \(\operatorname{ord}(h_i)\le N_*\).
   In particular its coefficients are rational with a common denominator at most \(\prod_i\|p_i\|_{\ell^1}^{N_*}\), irrespective of the sizes of the \(c_i\).
   For \(p_i=2-t\) one can use \(\operatorname{lcm}_{1\le n\le N_*}(2^n-1)\) as a common denominator.
   On a torsion-free group only the terms with \(h_i=1\) are needed modulo \(\mathbb ZG\).
2. With no restriction on the number of nonintegral coefficients, fix a finite list \(\mathcal F\) of primitive Laurent polynomials of width at most \(D\), each invertible in \(\ell^1(\mathbb Z)\) with \(t\) the generator.
   Suppose \(p_i\in\mathcal F\) and \(\sum_i|c_i|\le C\), \(C\ge1\).
   There is an explicit \(K_0\) depending only on \(s,D,\mathcal F\) such that
   \[
       X\notin\mathbb ZG \quad\Longrightarrow\quad
       d_{\mathbb Z}(X)\ge \exp\big(-K_0(1+\log C)^s\big).          \tag{3}
   \]
   The proof gives a choice in terms of finite truncations witnessing the inverses.
   In particular (3) holds for the single polynomial \(2-t\), allowing arbitrary finite or infinite orders.

### Translated images of fixed functions

Here is a qualitative variant that also allows products of inverses in commuting directions.
Fix groups \(H_1,\ldots,H_s\) in which every subgroup is finitely generated and functions \(a_i\) on them.
For homomorphisms \(\varphi_i:H_i\to G\) and \(z_i\in G\) form
\[
         X_i(x)=\sum_{u:\ z_i\varphi_i(u)=x}a_i(u).
                                                                    \tag{4}
\]
For each \(i\) assume either \(a_i\in\ell^1(H_i)\), or \(a_i\in c_0(H_i)\) and \(|\ker\varphi_i|\) is bounded by a fixed integer.
The latter case includes square-summable functions with this bound on the fibers.

As \(G,z_i,\varphi_i\) vary, only finitely many linear subspaces
\[
         \mathcal R=\{c\in\mathbb C^s:\textstyle\sum_i c_i X_i=0\}
\]
occur.
For a uniform \(\delta>0\) one has
\[
           \big\|\textstyle\sum_i c_i X_i\big\|_\infty
                         \ge\delta\operatorname{dist}(c,\mathcal R)  \tag{5}
\]
with Euclidean distance.
Consequently for bounded integers \(c_i\), the nonzero values of \(d_{\mathbb Z}(\sum_i c_iX_i)\) are bounded away from zero.
With arbitrary integers \(c_i\), if the sum has at most \(r\) nonzero coefficients, the rational ones have a common denominator depending only on the fixed data and \(r\).
This last assertion concerns the full support.
Part 1 for cyclic inverses requires only a bound on the support modulo integers.

For example, let \(\pi\in M_k(\mathcal N(G))\) be a nonzero orthogonal projection whose entries have Fourier coefficients given by fixed finite sums of (4), with \(k\) fixed.
The group and the projection may vary with those data.
For integral \(B\in M_k(\mathbb ZG)\) with a fixed bound on the number of nonzero coefficients,
\[
        B\pi=\lambda\pi,\quad \lambda\in\mathbb Q
        \quad\Longrightarrow\quad D_0\lambda\in\mathbb Z           \tag{6}
\]
for a uniform positive integer \(D_0\).
If the integral coefficients are bounded as well, only finitely many complex \(\lambda\) can occur, and \(\operatorname{ran}\pi\) cannot be contained in the spectral subspace of \(|B|\) for \((0,\epsilon]\) for sufficiently small uniform \(\epsilon>0\).
The same fixed functions and fiber bounds are required throughout.

### Consequences for Schur complements

An entry of \(LJ^{-1}R\) with integral \(L,R\) and diagonal cyclic pivots \(p_j(g_j)\) as above expands as in (1), allowing repetitions.
Indeed
\[
       u\,p_j(g_j)^{-1}v=(uv)\,p_j(v^{-1}g_jv)^{-1}.
\]
Fixed matrix blocks over one cyclic group per block also have this form by expanding the adjugate against the inverse of the determinant, when the determinant polynomial is primitive and its evaluation invertible in the cyclic \(\ell^1\) algebra.
The bounds apply to the number of terms after expansion in the entry under consideration.
Integral changes to that entry leave the distances and denominators unchanged.

For the [target of C478 before packing](Yin_C_A0478_v1.md#combining-the-congruences) and the [target of C480](Yin_C_A0480_v1.md#the-integral-matrix-and-its-inverse), one cannot realize all the required entries modulo integers as (1) with bounded \(s,D\) and polynomially bounded \(\|p_i\|_{\ell^1}\) in the parameter \(N\).
This holds even with arbitrary integer multipliers and arbitrary overgroups.
For this assertion the polynomials may also have nontrivial content.

For a fixed list as in part 2 and bounded \(s,C\), an entire Schur complement obtained this way cannot be nonzero and tend to zero in the supremum of its coefficient magnitudes.
The same obstruction applies after subtracting a prescribed matrix with uniformly bounded common denominator.
In particular this rules out the [two-corner target of C464](Yin_C_A0464_v1.md#integral-elimination) with \(q\) tending to infinity and nonzero \(Q\) of uniformly bounded common denominator.
All these tests concern actual coefficient identities or the indicated spectral subspaces.
They give no general lower bound for the logarithmic determinant of a matrix with a cyclic pivot.

## Argument

### Transferring a recurrence from a generator to a power

Let \(p(t)\) be primitive of width at most \(D\) and let \(a\ne0\) be an integer.
There is a primitive Laurent polynomial \(P\) of width at most \(D\) such that
\[
       P(t^a)=p(t)q(t),\qquad q\in\mathbb Z[t,t^{-1}],
       \qquad \|P\|_{\ell^1}\le\|p\|_{\ell^1}^{|a|}.                \tag{7}
\]
Moreover \(P\) is invertible in \(\ell^1(\mathbb Z)\) if \(p\) is.

For \(a>0\) write \(w=t^a\) and take the matrix of multiplication by \(p\) on the basis \(1,t,\ldots,t^{a-1}\) over \(\mathbb Z[w,w^{-1}]\).
Use its determinant as \(P(w)\).
The adjugate applied to the first basis vector gives \(q\).
Each column has total coefficient norm \(\|p\|_{\ell^1}\), giving the norm bound by expansion.
A term with exponent \(j\) in \(p\) sends basis index \(b\) to \(c\) with power \((j+b-c)/a\) of \(w\).
In a determinant product the sums of \(b\) and \(c\) agree, so the resulting exponent is an average of \(a\) exponents of \(p\).
For every prime the reduced multiplication map is injective over the Laurent polynomial ring over the prime field, since \(p\) stays nonzero and the ring is a domain.
Its determinant stays nonzero, as a kernel vector over the fraction field could be cleared of denominators.
This proves primitivity.
Splitting an absolutely summable inverse into the same \(a\) residue classes gives the inverse multiplication matrix over the commutative algebra \(\ell^1(\mathbb Z)\) in \(w\).
Taking determinants gives the last assertion.
For negative \(a\) replace \(w\) by \(w^{-1}\) in the construction for \(|a|\).

For a set \(S\) of indices in (1) write \(X_S\) for its partial sum.
Suppose \(w=h_i^{a_i}\) for all \(i\in S\), with nonzero signed exponents.
Let \(T_w f(x)=f(xw^{-1})\).
This is the effect on coefficients of right multiplication by \(w\).
For the \(i\)-th summand the polynomial \(P_i\) of (7) gives an integral output under \(P_i(T_w)\), by cancellation of \(p_i(h_i)\).
The shifts commute, so
\[
      P_S(T_w)X_S\in\mathbb ZG,\qquad P_S=\prod_{i\in S}P_i .        \tag{8}
\]
This polynomial is primitive since its reduction modulo each prime is a product of nonzero polynomials.
Its width is at most \(|S|D\).
We may multiply by a monomial so that its lowest exponent is zero.
The recurrence modulo integers in (8) holds separately on every left coset of \(\langle w\rangle\).

### A bound from the number of nonintegral coefficients

Remove nonempty subcollections summing to an integral element until no such subcollection remains.
If there is nothing left we are done.
Among the remaining indices start \(S\) with one of largest order \(N\), allowing infinity, and let \(H\) be its cyclic group.
For finite \(N\) repeat the following step as long as possible.
If another remaining index \(j\notin S\) has
\[
                 [H:H\cap\langle h_j\rangle]\le 2s^2D ,
\]
adjoin \(j\) to \(S\) and replace \(H\) by this intersection.
At termination in this case \(H\) has index at most \((2s^2D)^{s-1}\) in the starting group.
When \(N\) is infinite, perform the same operation for every finite index, without the numerical bound.
Then \(H\) remains infinite.
For a generator \(w\) of \(H\), including \(w=1\) if \(H\) is trivial, (8) applies with nonzero exponents.
Indeed an infinite starting group remains infinite, and a finite starting group means every remaining order is finite.

Choose a coset \(yH\) where \(X_S\) has a nonintegral coefficient.
Every term outside \(S\) meets this coset only in a subset of a coset of \(H\cap\langle h_j\rangle\), by its support in \(z_j\langle h_j\rangle\).
If \(H\) is infinite this intersection subgroup is trivial, because every nontrivial subgroup of an infinite cyclic group has finite index.
Thus \(X_S\) has only finitely many nonintegral coefficients on \(yH\) in this case.
This is also true if \(H\) is finite.

The coefficients of \(X_S\) on this coset are rational.
For finite \(H\) all the retained \(h_i\) have finite order, and inversion of the integral cyclic multiplication matrix gives rational coefficients.
For infinite \(H\) the restriction has finite support, since it vanishes at infinity and is integral off a finite set.
Use coordinates \(yw^{-b}\), \(b\in\mathbb Z\).
In (8) the term with exponent zero has a nonzero integer coefficient and the other terms use larger indices.
Solving from the largest occupied index down gives rationality.

Let \(m>1\) be the least common denominator on the coset and take a prime dividing \(m\).
Reduction of \(mX_S\) on that coset gives a nonzero function over the prime field by minimality of \(m\).
It is annihilated by \(P_S(T_w)\) modulo the prime by (8).
After reduction and removal of a monomial the annihilator has nonzero constant and leading coefficients, with degree at most \(sD\).
On an infinite orbit no nonzero finitely supported function can satisfy this recurrence, by using its largest occupied index.
This rules out \(N=\infty\).
On a finite orbit there cannot be \(sD\) consecutive zeros in the periodic sequence, since the recurrence would propagate them forward indefinitely.
Degree zero would already force the zero function.
Counting the \(|H|\) cyclic windows of length \(sD\) with multiplicity gives at least \(|H|/(sD)\) nonzero positions, all nonintegral for \(X_S\).
Every remaining term outside \(S\) covers fewer than \(|H|/(2s^2D)\) positions.
Thus
\[
           r\ge |H|/(2sD),\qquad N\le |H|(2s^2D)^{s-1}.
\]
This proves (2).
For order \(n\), the absolute determinant of multiplication by \(p_i(h_i)\) on the integral cyclic group ring is nonzero and at most \(\|p_i\|_{\ell^1}^{n}\) by the column sums.
The adjugate clears its inverse with this denominator.
Taking the product over the retained terms proves the stated bound.
For \(2-t\) the initial geometric sum gives the least common multiple bound directly.

### A quantitative consequence of primitivity on an interval

We next prove (3).
Put \(d=sD\), \(A=\max(2,\max_{p\in\mathcal F}\|p\|_{\ell^1})\) and define
\[
        k_*=2sd+1,\qquad
        H(M)=2^{k_*+d+1}k_* A^{sM(2k_*+1)}
                      \qquad(M\ge1).                                \tag{9}
\]
Suppose \(S\) satisfies the common power condition of (8) with \(|a_i|\le M\) and \(X_S\notin\mathbb ZG\).
Set \(B=A^{sM}\), so \(\|P_S\|_{\ell^1}\le B\).
The polynomial \(P_S\) has an absolutely summable inverse in the infinite cyclic group by (7), hence also after evaluation at \(w\) by summing coefficients on the fibers.
Subtract from \(X_S\) the nearest integer at each position, resolving ties arbitrarily.
The integers form a finitely supported function and the difference is nonzero.
Its image under \(P_S(T_w)\) is nonzero and integral by (8) and invertibility.
Thus some \(x\) satisfies
\[
           \operatorname{dist}(X_S(x),\mathbb Z)\ge B^{-1}.         \tag{10}
\]

Write \(f(b)=X_S(xw^{-b})\) modulo \(\mathbb Z\) and denote distance to zero in \(\mathbb C/\mathbb Z\) by \(|\cdot|_{\mathbb Z}\).
The polynomial \(P_S\), with exponents between zero and \(d\), annihilates this sequence under forward shift.
For each \(j=0,\ldots,s\), we claim there is an integer \(b_j\) such that
\[
             jd<|b_j|\le(j+1)d,\qquad
             |f(b_j)|_{\mathbb Z}\ge H(M)^{-1}.                    \tag{11}
\]
The two sides of the interval are used together because neither endpoint coefficient of \(P_S\) need be a unit.

Take the interval \(I=[-jd,jd]\cap\mathbb Z\) of length \(k=2jd+1\) and use the recurrence rows at indices \(-jd-d,\ldots,jd\).
Let \(U\) be their integral matrix on the \(k\) columns in \(I\).
The other columns lie in the two intervals in (11).
In every full row the sum of absolute values is at most \(B\).
Over every prime field \(U\) is injective, since extending an input by zero gives a finitely supported sequence and these rows cover every possible nonzero output.
The reduced polynomial is nonzero, so a nonzero finite sequence cannot be annihilated, by the same extremal index argument as before.

The \(m=\binom{k+d}{k}\) maximal minors \(u_l\) therefore have greatest common divisor one.
Each has absolute value at most \(B^k\).
Choose a nonzero \(u_1\) by reordering and write \(\sum_l t_l u_l=1\) with integral \(t_l\).
Reducing \(t_l\) for \(l>1\) into \([0,|u_1|)\) and adjusting \(t_1\) gives \(|t_1|\le1+(m-1)B^k\), hence \(\sum_l|t_l|\le2mB^k\).
For each minor, row selection followed by its adjugate gives a matrix multiplying \(U\) on the left to \(u_l I_k\).
Every row of this matrix has sum of absolute values at most \(k B^{k-1}\).
Combining with the \(t_l\) gives an integral left inverse with sum of absolute values at most \(2mkB^{2k-1}\) in each row.

Apply this left inverse to the recurrence modulo \(\mathbb Z\).
The terms outside \(I\) give the bound
\[
      |f(0)|_{\mathbb Z}
          \le 2mk B^{2k}\max_{jd<|b|\le(j+1)d}|f(b)|_{\mathbb Z}.
\]
Now \(m\le 2^{k+d}\), \(k\le k_*\), and (10) proves (11).
Periodicity of the orbit causes no difficulty since the recurrence was applied on the integer indices.

### Merging sets of indices with a common power

For \(p\in\mathcal F\) write \(\gamma_p=p^{-1}\in\ell^1(\mathbb Z)\).
Choose common \(L_0\ge1\) and \(\kappa>0\) such that
\[
          \sum_{|a|>L}|\gamma_p(a)|\le L_0 e^{-\kappa L}
                            \qquad(L\ge0).                          \tag{12}
\]
Indeed for each \(p\) take a finitely supported truncation \(v\) with \(\|1-pv\|_{\ell^1}\le1/2\), possible by convergence in \(\ell^1\).
Take \(R\ge1\) bounding the absolute exponents of all these \(v\) and \(1-pv\).
In \(v\sum_{b\ge0}(1-pv)^b\) only \(b\) with \((b+1)R>L\) can contribute.
Thus one can take \(\kappa=(\log 2)/R\) and \(L_0=\max(1,4\max_v\|v\|_{\ell^1})\).

Use the constants
\[
 \begin{split}
     L(M)&=\left\lceil\kappa^{-1}\log(4CL_0 H(M))\right\rceil,\\
     Q&=2\max\left((s+1)d,1+\kappa^{-1}\big(1+\log(4L_0 H(1))\big)\right),\\
     M_*&=\big(Q(1+\log C)\big)^s .
 \end{split}                                                       \tag{13}
\]
Since \(\log H(M)\le M\log H(1)\), both \(2(s+1)dM\) and \(2L(M)\) are at most \(Q(1+\log C)M\).
We show that \(d_{\mathbb Z}(X)<1/(2H(M_*))\) implies \(X\in\mathbb ZG\).
This yields (3) with \(K_0=Q^s\log(2H(1))\).

Start with singleton classes of the indices, adjoining a formal index \(0\) with \(h_0=1\) and zero summand.
Each class \(S\) has a common \(w_S=h_i^{a_i}\) for its members, initially with \(a_i=1\).
Set \(M_S=\max_{i\in S}|a_i|\).
We preserve
\[
           M_S\le\big(Q(1+\log C)\big)^{|S|-1}\le M_* .            \tag{14}
\]
The class containing \(0\) always has common power \(1\).

Suppose some class \(S\) avoiding \(0\) has a nonintegral partial sum.
Apply (11) with \(M=M_S\), \(w=w_S\).
At each of the \(s+1\) points \(xw^{-b_j}\), counted with repetitions, there must be a term \(i\notin S\), \(i\ne0\), with
\[
                xw^{-b_j}=z_i h_i^{e_j},\qquad |e_j|\le L(M_S).
                                                                    \tag{15}
\]
Otherwise the total absolute contribution from outside \(S\) there is at most \(CL_0 e^{-\kappa L(M_S)}\le1/(4H(M_S))\) by (12).
Together with the assumed bound on \(d_{\mathbb Z}(X)\) this contradicts (11).

Two indices \(j\ne l\) in (15) use the same \(i\).
Cancelling the common left translates gives
\[
               w^{b_j-b_l}=h_i^{e_l-e_j},\qquad b_j-b_l\ne0 .       \tag{16}
\]
If \(e_l=e_j\), merge \(S\) with the class containing \(0\), multiplying the exponents in \(S\) by \(b_j-b_l\) and keeping the others.
The new common power is \(1\).
Otherwise let \(S'\) be the class of \(i\) and merge it with \(S\).
Multiply the exponents in \(S\) by \((b_j-b_l)a_i\) and those in \(S'\) by \(e_l-e_j\).
The two powers agree by (16) raised to \(a_i\).
In either case, denoting the other class by \(S'\), the new maximum is at most
\[
           \max\big(2(s+1)d M_S,2L(M_S)\big)M_{S'}
              \le Q(1+\log C)M_S M_{S'} .
\]
This proves (14) for the merged class and keeps all exponents nonzero.

Each merger reduces the number of classes.
Once every class avoiding \(0\) has integral sum, the class containing \(0\) accounts for all residues.
If its sum were nonintegral, (10) for its actual indices would give a residue at least \(A^{-sM_*}\), contradicting our assumption.
This proves (3).

### Coincidences between translated images

We prove (5) by keeping track of all coincidences of the labels in (4).
Each \(H_i\) is itself finitely generated, hence countable.
On the countable disjoint union of the \(H_i\), partition the elements according to equality of their labels \(z_i\varphi_i(u)\).
The coefficient functions (4) are the sums on its classes, extended by zero off the set of labels.
They vanish at infinity.
In fact, finite truncation of \(a_i\) changes each coefficient by at most the \(\ell^1\) norm of the tail in the first case, or the fiber bound times the supremum of the tail in the second.

Given a sequence of such partitions, pass to a subsequence on which each pairwise coincidence is eventually constant, by successive selection and taking the diagonal.
These eventual values define a limiting equivalence relation.
The same truncation bounds hold for its classes, since the finite fiber bounds pass to the limit by testing finite subsets.
In particular, at each fixed representative the vectors of coefficient values converge to the sums on the limiting class.

In fact every coincidence of the limit holds simultaneously in all sufficiently late partitions.
To see this, for each \(i,j\) the set of coincident pairs in \(H_i\times H_j\) is empty or a left coset of a subgroup.
Given a coincident pair \((u_0,v_0)\), multiply it on the right by pairs \((u,v)\) with \(\varphi_i(u)=\varphi_j(v)\) to obtain the whole set.
For a nonempty limiting set take a pair in it.
This pair belongs to every sufficiently late set, and translating it to the identity gives subgroups with a limiting subgroup, by testing products and inverses.
Every subgroup of \(H_i\times H_j\) is finitely generated.
Indeed lift generators for its projection on the first factor and add generators for the kernel, a subgroup of the second factor.
Thus finitely many generators of the limiting subgroup belong to every sufficiently late translated set.
Translating back proves the inclusion for all pairs at once, as there are only finitely many \(i,j\).

Consequently each late partition is obtained by uniting classes of the limit.
Such grouping preserves every linear relation among the limiting coefficient functions.
The sums can be grouped by absolute convergence for \(\ell^1\) functions and by the fiber bound for the other functions.
Conversely, if the limiting functions have rank \(b>0\), some \(b\) functions on some \(b\) representative classes have nonzero determinant.
Indeed the evaluation rows span a space of dimension \(b\) since their common kernel is the space of relations.
The same determinant stays nonzero by convergence.
The inclusion of the limiting relation space in the late ones is therefore equality, also immediate for rank zero.
An infinite sequence of distinct relation spaces is impossible.

If (5) failed, one could use unit coefficient vectors orthogonal to the respective relation spaces with functions tending uniformly to zero.
Take the preceding subsequence and a further subsequence on which the vectors converge.
The limit is a unit vector orthogonal to the limiting relation space, yet convergence at each representative places it in that space.
This proves (5).

### Integral combinations and varying projections

Point masses at arbitrary labels fit (4) with the trivial group.
For bounded integer \(c_i\), round \(\sum_i c_i X_i\) to nearest integers at every position.
Only boundedly many rounded values are nonzero, by the uniform truncation estimates with total error less than \(1/2\).
Their magnitudes are also bounded.
Adjoin the corresponding point masses to the list and subtract the rounded function.
Only finitely many coefficient vectors and relation spaces are possible, so (5) bounds every nonzero distance from below.
For a nonintegral sum the same lower bound applies to the norm of the difference from any integral function, in coefficient \(\ell^2\) or any other norm dominating the coefficient supremum, whenever defined.

For the assertion about at most \(r\) nonzero coefficients, adjoin one point mass at each of those distinct labels.
The equation expressing \(\sum_i c_i X_i\) in these masses has one of finitely many solution spaces in the variables \(c\) and the coefficients on the masses.
Each space is the graph over a subspace of the \(c\)-coordinates of a linear map, by independence of the point masses.
Extend each map linearly to all \(c\).
Thus the output coefficients for integral \(c\) are integer linear combinations of a fixed finite list of complex numbers.
As in [L104](../ledger/Yin_L_A0104_v1.md#bounded-support-on-a-fixed-projection), take a rational linear functional on the rational span of this list and \(1\), equal to one at \(1\), by extending \(1\) to a basis.
It fixes each rational output coefficient and expresses it as an integer linear combination of a fixed list of rationals.
Clearing their denominators gives the assertion.

For (6), the entries of \(B\pi-\lambda\pi\) are again linear combinations of (4), since left translation changes just \(z_i\).
For a fixed arrangement of the occupied matrix positions in \(B\), their coefficients in these combinations are fixed linear forms in the integral coefficients of \(B\) and in \(\lambda\).
Taking inverse images of the finitely many relation spaces and intersecting over the entries gives only finitely many solution spaces.
There are only finitely many arrangements to consider.
Since \(\pi\ne0\), the coordinate \(\lambda\) is unique for fixed coefficients of \(B\) in each such space.
The same graph argument proves (6) and finiteness of the possible complex values for bounded integral coefficients.

In that bounded case (5) also gives a uniform positive lower bound for the supremum of the coefficients of a nonzero \(B\pi\), by the finite lists of possible coefficient vectors and relation spaces.
Each Fourier coefficient is a matrix coefficient between unit vectors in the left regular representation, hence bounded by the operator norm.
If \(\operatorname{ran}\pi\) lies in the spectral subspace for \((0,\epsilon]\), then \(0<\|B\pi\|\le\epsilon\) by the spectral theorem and \(\pi\ne0\).
This proves the exclusion.
The [fixed subspace test of L100](../ledger/Yin_L_A0100_v1.md#keeping-the-same-projection) allows arbitrary fixed projections, whereas here (4) controls variation of the projection.

For products in commuting directions, take \(H_i=\mathbb Z^{b_i}\), which has the subgroup property by the product argument above and cyclicity of subgroups of \(\mathbb Z\).
Map the generators to the commuting elements.
The product of fixed cyclic inverses in \(\ell^1(\mathbb Z)\) has coefficients given by (4) with the product of their coefficient functions on the separate integer coordinates, by absolute convergence.
The commutation condition is only within each product.

### The targets with many prime divisors

For polynomials \(p_i=m_i\widetilde p_i\) with positive contents \(m_i\), apply part 1 to \((\prod_i m_i) X\) with the primitive \(\widetilde p_i\).
Multiplication by this integer cannot increase the number of nonintegral coefficients.
The common denominator of \(X\) is at most
\[
        \prod_i m_i\prod_i\|\widetilde p_i\|_{\ell^1}^{N_*}
                    \le \prod_i\|p_i\|_{\ell^1}^{N_*}.              \tag{17}
\]
Thus for bounded \(s,D\) and polynomially bounded norms in \(N\), the logarithm of the denominator is \(O(r\log N)\).

Both constructions use odd \(q\ge\exp(N/2)\) for sufficiently large even \(N\), by [C478](Yin_C_A0478_v1.md#one-involution-for-all-primes).
In [C478](Yin_C_A0478_v1.md#combining-the-congruences) a diagonal target entry is \(F=(1-e)+q^{-1}e\), \(e=(1-a)/2\) for an involution \(a\).
The coefficient at \(a\) is \((q-1)/(2q)\), of reduced denominator \(q\), and \(r=2\) suffices.

In [C480](Yin_C_A0480_v1.md#the-integral-matrix-and-its-inverse) the target is \(F\otimes I_t\) with \(F=S+q^{-1}y\).
Here \(S,y\) are integral and, writing \(d_N\) for the size of \(S\), one has \(y=d_N^4 I_{d_N}-S\).
The [rank and norm computation there](Yin_C_A0480_v1.md#an-integral-matrix-with-zero-augmentation) gives rank one for \(S\) and \(\|S\|_{\ell^1}\le d_N^8\).
Thus \(y\ne0\) for \(d_N>1\), and \(\|y\|_{\ell^1}\le d_N^5+d_N^8\le2\sqrt N\) by \(d_N=2^{\lfloor(\log_2 N)/16\rfloor}\).
Choose a nonzero coefficient \(b\) of \(y\).
The corresponding coefficient in \(F\) has reduced denominator \(q/\gcd(q,b)\ge q/(2\sqrt N)\), while \(r=\lceil 2\sqrt N\rceil\) suffices for the entry.
In each construction the resulting lower bound on the logarithm contradicts (17) for large \(N\).

Finally let \(W\) be integral and suppose \(X-W-Z\) has nonzero coefficient supremum tending to zero, with \(m Z\) integral for some bounded positive integer \(m\).
For large indices \(m(X-W-Z)\) is nonzero with every coefficient of magnitude less than \(1/2\).
Its supremum is exactly \(d_{\mathbb Z}(m X)\), contrary to (3) for fixed \(\mathcal F\) and bounded \(s,C\).
For matrices choose a nonzero entry of the difference at every index.
The [complement of C464](Yin_C_A0464_v1.md#integral-elimination) is \(-(I-Q)-q^{-1}Q\).
The first term has the same common denominator bound as \(Q\), and the second is nonzero with coefficient supremum at most \(q^{-1}\) since \(Q\) is a nonzero orthogonal projection.
Changing the overall sign does not affect the argument.
This proves the stated limitations on the proposed replacement.

## Current assessment

[Selected decision](#decision-reviewed-cyclic-pivots)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-13T22:55 |
| status | open |
| reason | The cyclic denominator bound, quantitative separation, translated functions and applications await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Bounds for cyclic inverses, varying translated functions and projections, and the specified Schur complements. |
| argument | [Argument](#argument) | Transfer of primitive recurrences, coset intersections, integral left inverses, common powers, limiting coincidences and denominator comparisons. |
| dependency | [C478](Yin_C_A0478_v1.md#combining-the-congruences) | The actual diagonal target with a common involution in the matrix before packing. |
| dependency | [C478 prime product](Yin_C_A0478_v1.md#one-involution-for-all-primes) | The lower bound on the product used for both comparisons. |
| dependency | [C480](Yin_C_A0480_v1.md#the-integral-matrix-and-its-inverse) | The Schur complement on the tensor product. |
| dependency | [C480 tensor matrix](Yin_C_A0480_v1.md#an-integral-matrix-with-zero-augmentation) | The rank, size and coefficient sum giving a nonzero entry of large denominator. |
| dependency | [C464](Yin_C_A0464_v1.md#integral-elimination) | The two-corner complement used in the last application. |
| support | [L104](../ledger/Yin_L_A0104_v1.md#bounded-support-on-a-fixed-projection) | The rational linear functional for clearing denominators from a finite span. |
| support | [L100](../ledger/Yin_L_A0100_v1.md#keeping-the-same-projection) | The earlier spectral test with a fixed projection. |

### Decision reviewed-cyclic-pivots

| Field | Value |
| --- | --- |
| date | 2026-12-13T23:05 |
| status | proved |
| reason | Short recurrences over the common cyclic subgroup bound the orders needed for a sparse residue. Primitive interval relations give a quantitative gap for dense residues, while finite generation of the coincidence relations gives the separate compactness assertion. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Bounds for cyclic inverses, varying translated functions and projections, and the specified Schur complements. |
| argument | [Argument](#argument) | Transfer of primitive recurrences, coset intersections, integral left inverses, common powers, limiting coincidences and denominator comparisons. |
| dependency | [C478](Yin_C_A0478_v1.md#combining-the-congruences) | The actual diagonal target with a common involution in the matrix before packing. |
| dependency | [C478 prime product](Yin_C_A0478_v1.md#one-involution-for-all-primes) | The lower bound on the product used for both comparisons. |
| dependency | [C480](Yin_C_A0480_v1.md#the-integral-matrix-and-its-inverse) | The Schur complement on the tensor product. |
| dependency | [C480 tensor matrix](Yin_C_A0480_v1.md#an-integral-matrix-with-zero-augmentation) | The rank, size and coefficient sum giving a nonzero entry of large denominator. |
| dependency | [C464](Yin_C_A0464_v1.md#integral-elimination) | The two-corner complement used in the last application. |
| support | [L104](../ledger/Yin_L_A0104_v1.md#bounded-support-on-a-fixed-projection) | The rational linear functional for clearing denominators from a finite span. |
| support | [L100](../ledger/Yin_L_A0100_v1.md#keeping-the-same-projection) | The earlier spectral test with a fixed projection. |
| review | [Independent finding R453](../audits/reviews/Yin_R_A0453_v1.md#finding) | The estimates for all allowed orders and coefficients, translated functions, variable projections and the exact applications to proposed Schur complements. |
