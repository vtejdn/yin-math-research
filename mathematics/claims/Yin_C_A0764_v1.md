---
author: Yin
---

# Finite determination of relations among cyclic functions with fixed affiliated right coefficients

A delegated researcher for Yin began this investigation on 16 December 2026 UTC for [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract), [S25](../strategies/Yin_S_A0025.md#one-target-at-all-powers-of-a-prime) and [S39](../strategies/Yin_S_A0039.md#current-question).
The question is whether a fixed number of group labels and a fixed integral matrix can realize arbitrarily negative omitted-zero logarithms as the marked group varies.
For a first test, use the [central factorization of C756](Yin_C_A0756_v1.md#statement) and replace the long integral residual of [C642](Yin_C_A0642_v1.md#the-residual-and-its-positive-singular-values) by sums of the form \((1-u^m)(1-u)^{-1}\) for elements \(u\) of infinite order.
The issue is to obtain a large loss in the regular trace while keeping the number of these operations bounded.
The argument below gives an unconditional obstruction to this substitution, even if the right factor defining the kernel has no bounded right inverse.
It also gives a uniform result for sums of translates of arbitrary fixed measurable functions of one infinite-order label at a time.
The [affiliated coset theorem of C581](Yin_C_A0581_v1.md#affiliated-sums) handles sums of individual subgroup coefficients.
Here the additional right coefficients may have infinite Fourier support in a fixed subgroup, and different cyclic orbits can enter infinitely many of the same cosets of that subgroup.
We adapt the [overlap estimate of C581](Yin_C_A0581_v1.md#traces-of-intersections-of-large-spectral-subspaces) to this setting.

## Linear relations with cyclic functions

Let \(H\) be any discrete group and put \(U_H:=L^0(\mathcal N(H))\) for the ring of affiliated operators with the [usual affiliated sums and products](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions).
Use left convolution, the canonical group trace \(\tau\) and its unnormalized matrix extension.
An inclusion \(H\le G\) preserves the trace, spectral calculus and the affiliated operations by the [decomposition over right cosets](Yin_C_A0709_v1.md#comparing-groups-on-the-same-abelian-subgroup).
An element \(u\) of infinite order has Haar spectral measure on the circle, since all its nonzero powers have trace zero.
In particular \(f(u)\) is a well-defined element of \(U_G\) for every measurable \(f\) finite almost everywhere for Haar measure.

Fix \(s\) elements \(\xi_i\in U_H\) and \(s\) such functions \(f_i\).
In any overgroup \(G\) choose arbitrary \(x_i,u_i,y_i\in G\) with all \(u_i\) of infinite order.
For \(c\in\mathbb C^s\) put
\[
       T(c):=\sum_{i=1}^s c_i x_i f_i(u_i)y_i\xi_i,\qquad
       K:=\{c:T(c)=0\}.
                                                               \tag{1}
\]
One can also include terms \(c_i x_i\xi_i\) requiring no infinite-order label.
The following assertions hold with no assumption about determinant class, soficity or the Atiyah conjectures.

1. A fixed finite list of word equalities among the labels and constants in \(H\) determines the entire complex linear subspace \(K\).
   In particular there are only finitely many possible subspaces.
2. There is a constant \(\gamma>0\), depending only on the fixed data, such that
   \[
        \tau\mathbf1_{[\gamma,\infty)}(|T(c)|)\ge\gamma
             \quad\text{if}\quad \operatorname{dist}(c,K)=1.        \tag{2}
   \]
   Here the distance is Euclidean.
   In particular every nonzero value has rank at least \(\gamma\).

Both statements also hold for matrices of fixed sizes by taking entries.
For (2), one can use the minimum over the finitely many possible lists of entry kernels of the positive lower bound for the largest entry distance on the unit sphere perpendicular to their intersection.
This bound is positive by compactness, omitting lists with full intersection.
An entry with positive count above a threshold gives at least that count for the whole matrix at the same threshold.
Indeed on the indicated spectral subspace of the entry, insert the input into its column and project the output to its row.
The norm can only decrease on this last projection, and a vector in the spectral subspace of the whole operator strictly below that threshold cannot have such a lower bound.
Intersect first with bounded spectral cuts of all entries and of the matrix to work on a common domain, then increase the cuts to infinity.
The dimension lost tends to zero by the trace inequality for intersections of projections, which follows by restricting the complementary projections and using polar decomposition.

## What makes an exact relation persist

First work in one group \(G\) with given labels.
We show that for every \(c\in K\) some finite list of **true** word equalities suffices to keep \(T(c)=0\) in every other realization satisfying those equalities.
The same fixed subgroup \(H\) must be embedded and the designated infinite-order elements must still have infinite order.
The other realization can have new common powers between labels or can introduce new coincidences of cosets.

### Reduction to disjoint cyclic subgroups

Write \(v_i:=x_i u_i x_i^{-1}\), so the summand without \(c_i\) is \(f_i(v_i)x_i y_i\xi_i\).
Group these directions by having a common nonidentity power, allowing signed exponents.
This is an equivalence relation, since powers of the middle element can be raised to a common nonzero multiple.
In each finite class there is one common infinite-order element \(w_j\) with \(w_j=v_i^{a_i}\), \(a_i\ne0\), for each member.
Keep these finitely many word equalities.
Distinct \(w_j\) have cyclic subgroups meeting only at the identity in this realization.

For each signed nonzero \(a\), a measurable function \(f\) on the circle has the decomposition
\[
         f(t)=\sum_{b=0}^{|a|-1}t^b f_b(t^a),\qquad
         f_b(s):=\frac1{|a|}\sum_{t^a=s}t^{-b}f(t).                 \tag{3}
\]
Indeed the sum of the powers of a nonidentity \(|a|\)-th root is zero.
One can take measurable representatives using the angle coordinate, and null sets stay null under these finite coverings.
Thus each summand is a finite sum of terms \(F(w_j)x\xi\) with \(x\) a group word, \(\xi\in U_H\), and \(F\) a fixed measurable function.
All scalar coefficients can be absorbed into the functions.

If \(w_j^r x=xh\) for some \(r>0\) and \(h\in H\), keep one such equality.
Here \(h\) has infinite order.
Using (3) again gives
\[
              F(w_j)x\xi=\sum_{b=0}^{r-1} w_j^b x F_b(h)\xi .
\]
The right side only uses translates of fixed elements of \(U_H\).
For the remaining terms, group the cosets \(xH\) into orbits under the left translation by \(w_j\).
Within an orbit with chosen representative \(xH\), an endpoint \(x'\) has the form \(w_j^a xh\) for some \(a\in\mathbb Z\), \(h\in H\).
Keep this equality and replace its summand by \(F(w_j)w_j^a x(h\xi)\).
At each representative choose a complex basis of the span of the resulting right coefficients in \(U_H\), combining the functions accordingly.

Multiply the entire equation on the right by a single bounded element of \(\mathcal N(H)\) invertible in \(U_H\) so that all remaining right coefficients, including the translated terms from the returns, are bounded.
For the finite list \(\eta\) of all such coefficients one can use \((1+\sum_\eta\eta^*\eta)^{-1/2}\).
Indeed each product is a contraction by the positive form inequality, and injectivity gives an affiliated inverse.
The chosen bases remain independent.
The equation now has the form
\[
          B+\sum_{j=1}^J Y_j=0,\qquad
          B:=\sum_d b_d\beta_d,\qquad
          Y_j:=\sum_{r,l} F_{jrl}(w_j)x_{jr}\eta_{jrl}.           \tag{4}
\]
Here \(b_d,x_{jr}\) are group words, \(\beta_d,\eta_{jrl}\in\mathcal N(H)\), and for each \(j,r\) the list indexed by \(l\) is linearly independent.
For each fixed \(j\), the cosets
\[
                       w_j^n x_{jr}H \quad(n\in\mathbb Z,\ r)
                                                                  \tag{5}
\]
are all distinct.
The reduction to (4) required only the positive equalities kept above and identities between fixed operators in \(U_H\).
Conditions on distinctness will be used to analyze (4) in the given realization alone.

### No unbounded terms can remain

For bounded scalar functions \(g_{rl}\) the squared \(L^2\)-norm of \(\sum_{r,l}g_{rl}(w_j)x_{jr}\eta_{jrl}\) is
\[
            \sum_r\int_{\mathbb T}
                     \left\|\sum_l g_{rl}(t)\eta_{jrl}\right\|_2^2\,dt .
                                                                  \tag{6}
\]
This follows for Laurent polynomials by orthogonality of the Fourier supports (5).
Approximation in \(L^2\) of the circle gives the general identity because every right coefficient is bounded.
Thus it is between fixed positive multiples of \(\sum_{r,l}\|g_{rl}\|_2^2\) by the positive definite Gram matrices of the bases.
In addition, for \(j\ne k\) and bounded functions \(g,h\),
\[
              \tau(g(w_j)h(w_k))=\int_{\mathbb T}g\int_{\mathbb T}h .
                                                                  \tag{7}
\]
The same approximation proves this from the trivial intersection of the cyclic subgroups.
No independence for products of three or more functions is needed.

Put \(a_j(t):=(\sum_{r,l}|F_{jrl}(t)|^2)^{1/2}\).
Suppose one is essentially unbounded.
For \(M\rightarrow\infty\) use the projections \(E_j:=\mathbf1_{\{a_j>M\}}(w_j)\) and let \(\mu:=\max_j\tau E_j>0\).
Then \(\mu\rightarrow0\), and we may keep a maximizing index \(i\) fixed along a subsequence.
Write \(E:=E_i\), \(A:=E Y_i\), \(D_j:=(1-E_j)Y_j\).
The bounded operator
\[
          Z:=\big(\mathbf1_{\{a_i>M\}}/a_i\big)(w_i) A
\]
has \(\|Z\|\le C\) and \(\|Z\|_2^2\ge c_0\mu\) for fixed constants \(C,c_0>0\), by the normalized scalar coefficients and (6).
The scalar multiplier is set to zero off the indicated set.
On the other hand \(\|D_j\|\le CM\), and for \(j\ne i\)
\[
                         \|E D_j\|_2=o(M\sqrt\mu).                \tag{8}
\]
Indeed each truncated scalar coefficient \(g:=\mathbf1_{\{a_j\le M\}}F_{jrl}\) satisfies \(\|g\|_2=o(M)\) by dominated convergence applied to \(|g/M|^2\).
By (7), \(\|E g(w_j)\|_2^2=\mu\|g\|_2^2\), and the right multipliers have bounded norms.
For \(j=i\) we have \(E D_i=0\).

To remove the other unbounded parts on the left put
\[
                   P:=\bigvee_{j\ne i}E_j,\qquad S:=\sum_{j\ne i}E_j.
\]
Subadditivity of dimension gives \(\tau P\le\tau S\), and \(PS=S\).
Thus (7) gives
\[
       \|P-S\|_2^2=\tau P-2\tau S+\tau(S^2)
                  \le\sum_{\substack{j,k\ne i\\j\ne k}}\tau(E_j)\tau(E_k)
                  =O(\mu^2).
\]
It follows that
\[
     \|E P\|_2^2=\tau(E P)\le \tau(E S)+\sqrt\mu\,\|P-S\|_2
                    =O(\mu^{3/2})=o(\mu).                         \tag{9}
\]
Left multiplication of (4) by \(E(1-P)\) now yields
\[
        R A=-E(1-P)\big(B+\sum_j D_j\big),\qquad R:=E(1-P)E .
\]
The right side has \(L^2\)-norm \(o(M\sqrt\mu)\) by (8), (9), the operator norm bounds on \(D_j\) and boundedness of \(B\).
This argument never bounds an untruncated \(Y_j\) in \(L^2\).

Take \(Q:=\mathbf1_{[1/2,1]}(R)\le E\).
Since \(\tau(E-R)=\tau(E P)=o(\mu)\), we have \(\tau(E-Q)=o(\mu)\).
Inverting \(R\) on \(Q\) gives \(\|Q A\|_2\le2\|R A\|_2=o(M\sqrt\mu)\).
Let \(e\) be the kernel projection of \((E-Q)A\).
By polar decomposition, \(\tau(1-e)\le\tau(E-Q)=o(\mu)\).
We have \(A e=Q A e\), so
\[
          \|Z e\|_2\le M^{-1}\|Q A\|_2=o(\sqrt\mu),\qquad
          \|Z(1-e)\|_2\le C\sqrt{\tau(1-e)}=o(\sqrt\mu).
\]
This contradicts the lower bound on \(\|Z\|_2^2\).
Consequently all the functions in (4) are essentially bounded, irrespective of how slowly their original level measures decay.

### The bounded functions reduce to Laurent polynomials

Expand (4) in \(L^2\) by (6).
For a fixed \(j\), a coset of \(H\) receives at most one vector
\[
        w_j^n x_{jr}\sum_l \widehat F_{jrl}(n)\eta_{jrl}            \tag{10}
\]
from this expansion, by (5).
Suppose infinitely many cosets receive a nonzero vector.
Choose a sequence of distinct such cosets avoiding the finitely many cosets in \(B\).
By passing to a subsequence we may fix the nonempty list of contributing \(j\) and their respective \(r\).

For two distinct contributors \(j,k\), the relative labels
\[
                (w_j^n x_{jr})^{-1} w_k^m x_{kr'}\in H
\]
leave every finite subset of \(H\) on this sequence.
Indeed repetition of the same relative label would give \(w_j^{n'-n}=w_k^{m'-m}\), and distinct cosets require distinct indices in each sequence.
This would be a common nonidentity power.
Hence the Gram matrices in \(L^2\) of the translated lists \(w_j^n x_{jr}\eta_{jrl}\), taken together on one coset at a time, converge to the block diagonal sum of the fixed positive definite Gram matrices.
The off-diagonal entries go to zero by approximating the two fixed vectors by finitely supported vectors in \(\ell^2(H)\), as in the [fixed kernel argument of C642](Yin_C_A0642_v1.md#a-fixed-kernel-and-a-moving-central-term).
Thus the vectors from all the lists are eventually independent, contradicting the vanishing of the sum in that coset.
This includes the case of just one contributing list.

Only finitely many cosets therefore receive any nonzero vector.
Independence within each list in (10) shows that the \(F_{jrl}\) in (4) all have finite Fourier support.
Replace them by their Laurent polynomials, which have the same values almost everywhere and hence at every infinite-order group element in the affiliated calculus.
Equation (4) becomes a finite sum of translates of fixed bounded elements over \(H\).
Within each occupied coset choose one representative \(g\) from the sum and record the finitely many equalities \(g'=gh\) with \(h\in H\) for the other labels there.
After removal of \(g\) the sum in that coset is zero over \(H\).
These equalities therefore suffice to preserve (4), even if some of the cosets later coalesce.
Undoing the invertible right multiplication proves the asserted persistence for (1).

## Uniformity as the group varies

We include the compactness step because an estimate only for exact zero in a single group would give neither a finite list nor (2).
First choose a single bounded element of \(\mathcal N(H)\) with affiliated inverse as in (4), this time making just the original \(\xi_i\) bounded by right multiplication.
It can be taken to be a contraction.
This preserves \(K\), and a lower count for the modified expression implies the same lower count for the original one.
Indeed, on a subspace where the modified operator is bounded below by \(b>0\), the contraction is injective and its image satisfies the same lower bound for the original operator, with dimension preserved on taking closure by polar decomposition.
Equivalently, the inverse image under the contraction of the spectral subspace strictly below \(b\) has codimension at most the original count at or above \(b\).
The latter argument uses only the bounded projection onto the complementary spectral subspace composed with the contraction, and its kernel lies in the domain of the affiliated product.

With bounded coefficients we can assume \(H\) countable.
Take the subgroup generated by the Fourier supports of these finitely many elements, which are countable by square summability.
Each bounded coefficient belongs to the subgroup von Neumann algebra, by its [trace-preserving conditional expectation](Yin_C_A0158_v3.md#subgroup-and-cyclic-coordinates), which retains exactly the Fourier terms in the subgroup.
Thus it suffices to work with this subgroup and the varying labels, using the coset decomposition again.

As in the [compactness argument of C709](Yin_C_A0709_v1.md#finite-lists-of-rational-formulas), record the truth values of all words equaling the identity, here on the given labels together with named elements of \(H\).
On a subsequence of any sequence these countably many bits stabilize one by one.
The eventual relations form a normal subgroup of the free product of \(H\) and the free group on the labels.
The quotient contains \(H\) and preserves the designated infinite orders, since each fixed nontrivial element of \(H\) and each fixed nonzero power of a designated label is nonidentity throughout.
Call this quotient the limit group.
In particular no bound on a common exponent for the original groups is assumed.
Only the finitely many true equalities selected in the limit group are needed to return its relations to the original groups.

Suppose \(c_n\rightarrow c\) in \(\mathbb C^s\) on such a subsequence and that \(T_n(c_n)\) tends to zero in measure, meaning that the trace count above each fixed positive threshold tends to zero.
Then \(T(c)=0\) in the limit group.
Here are details, with the bounded right coefficients just arranged.
For \(A\) affiliated write \(d_A(b):=\tau\mathbf1_{(b,\infty)}(|A|)\).
The estimate \(d_{A+B}(a+b)\le d_A(a)+d_B(b)\) follows by intersecting the spectral subspaces at or below \(a,b\).
An error of rank at most \(\delta\) contributes at most \(\delta\) to the count, and an error of \(L^2\)-norm at most \(h\) contributes at most \(h^2/b^2\) at threshold \(b>0\).
For any \(b,\delta>0\) we may thus replace each summand by a fixed group polynomial in the labels and elements of \(H\), making the count of the total error above \(b\) at most \(\delta\) in every realization for all coefficient vectors in the bounded sequence and its limit.
Indeed first truncate each \(f_i\) at a large height, losing at most its Haar tail measure in rank by the left support.
Then approximate the truncated function in \(L^2\) by a Laurent polynomial and finally approximate the right coefficient in \(L^2(H)\) by a group polynomial, using the fixed norm of the Laurent polynomial at the last step.

For these approximating sums the operator norms are uniformly bounded and the traces of all powers of the squared absolute values converge by the word tests and coefficient convergence.
Polynomial approximation of continuous functions on a compact interval gives convergence of their spectral integrals for every continuous test function.
Take a test between zero and one on the absolute values, zero up to \(2b\) and one from \(3b\) onwards.
Its limiting integral is at most \(\delta\), by the error estimate and the assumption on \(T_n(c_n)\).
Thus \(d_{T(c)}(4b)\le2\delta\), proving the implication.

Apply persistence to a basis of \(K\) in the limit group.
It gives \(K\subseteq K_n\) eventually with exact equality of the corresponding operator relations.
If the inclusion were strict on a subsequence, unit vectors in \(K_n\cap K^\perp\) would have a convergent subsequence and the preceding implication would place their limit in \(K\), a contradiction.
Hence \(K_n=K\) eventually.
If no finite list determined the relation space, take pairs of realizations agreeing on successively longer prefixes of an enumeration of the words but having different spaces.
Pass to a common limit of the two sequences to contradict eventual equality.
Finally, failure of (2) would give coefficient vectors of distance one from \(K_n\) and values tending to zero in measure.
Subtract their orthogonal projections onto \(K_n\) and again pass to a limit of the markings and unit vectors.
The same contradiction proves (2).

## What survives on a subgroup

For any group \(G\) write \(\mathcal S(G)\) for the complex linear span of \(\mathbb CG\) and the \(x f(u)y\) with \(u\) of infinite order and \(f\) finite almost everywhere on the circle.
Write \(\mathcal S_{\rm rat}(G)\) for the version with \(f\in\mathbb C(t)\).
Then
\[
       \mathcal S(G)\cap U_H=\mathcal S(H),\qquad
       \mathcal S_{\rm rat}(G)\cap U_H=\mathcal S_{\rm rat}(H).
                                                                  \tag{11}
\]
Indeed, for \(T\) in the left side use the equation given by its expression minus its value in \(U_H\).
In the reduction to (4), the terms without a return have right coefficients given by actual group labels \(h\in H\) before common right multiplication.
Merge equal labels at each representative, since distinct ones are independent.
The Laurent reduction of (10) shows that the sum of all these terms is in \(\mathbb C G\), after undoing the common multiplier.
Every term with a return was already rewritten as a finite sum of translates of elements of \(\mathcal S(H)\).
Keeping the terms in the coset \(H\) itself now proves the first equality.
The coset separation here can be made with the bounded multiplier still in place.
For rational \(f\) the functions \(f_b\) in (3) are rational.
Indeed multiply numerator and denominator by the factors needed to replace a polynomial denominator \(q(t)\) by \(\prod_{\omega^{|a|}=1}q(\omega t)\), a polynomial in \(t^{|a|}\).
Separating the numerator by the residues of the exponents modulo \(|a|\) gives the assertion also for \(a<0\).
This proves the second equality, including poles on the circle.
Both reverse inclusions follow from subgroup inclusion.
The [cyclic Schur calculation of C581](Yin_C_A0581_v1.md#consequence-for-cyclic-schur-expressions) gives finite support when all the indicated intersections there are finite.
Here (11) also treats the other intersections, without asserting finite support in those cases or descent for arbitrary products.

## Exclusion of a fixed number of long sums in the integral residual

Let \(P\ne0\) be a fixed square matrix over \(U_H\), and let \(b\) vary over infinite-order elements of arbitrary overgroups of \(H\).
Suppose \(T\) of the same size has entries that are integer linear combinations of a bounded number of terms
\[
                    x,\qquad x f(u)y
                                                                  \tag{12}
\]
as in (1), with the functions taken from one fixed finite list.
The labels and integer coefficients are unrestricted.
Then the positive integer \(q\) in
\[
                        T P=q^{-1}(1-b)P                           \tag{13}
\]
is bounded in terms of the fixed data.
In fact there is a uniform \(\rho>0\) such that the same bound holds if the difference of the two sides has rank less than \(\rho\).

To see this, include the two translates of \(P\) on the right in the list defining the linear map (1), using the matrix version.
There are just finitely many choices of the term types and positions, so by (2) a sufficiently small rank forces equality.
Use now the finite list of possible kernels \(K\).
For one such kernel, take the image \(v\) of the prescribed coefficient vector for \((1-b)P\) in \(\mathbb C^s/K\).
It is nonzero because \(1-b\) has an affiliated inverse.
If \(e_i\) are the images of the coefficient vectors for the terms of \(T P\), then \(v/q\) belongs to their integer span.
On the finite-dimensional **rational** span of \(v,e_i\) take a rational linear functional carrying \(v\) to one.
A common denominator for its values on the \(e_i\) must be divisible by \(q\).
There are only finitely many \(K\) and choices of term types and positions, giving the bound.
No rationality of the Fourier coefficients of \(P\) or of the complex equations defining \(K\) is required.

In particular (12) covers arbitrary translates of the long sums
\[
                   S_m(u):=\sum_{l=0}^{m-1}u^l
                           =(1-u^m)(1-u)^{-1}
\]
by counting two single translates of the one fixed inverse function, even when \(u^m\) is supplied as a separate group label.
It covers also any fixed upper bound on the number of such factors in a product **on the same variable** \(u\), by expansion using \((1-u)^{-r}\) for bounded \(r\).
The small cost in the logarithm is genuine.
On the circle the logarithm of \(|1-t|\) is integrable since its singularity is logarithmic, and the same integral for \(|1-t^m|\) is identical by Haar invariance under the power map.
Thus the logarithm of \(S_m(u)\) is zero.

For [C642 (i)](Yin_C_A0642_v1.md#the-residual-and-its-positive-singular-values) take \(P\) to be the nonzero projection onto the kernel of the fixed right factor \(V\), \(b=s^{p^l}\), and \(q=p^a\).
Any integral \(T_a\) satisfying \(p^a T_a=(1-b)I-M_a V\) satisfies (13).
Consequently no such residuals at unbounded precision have a representation (12) with bounded term count.
The same applies to the [central factorization of C756](Yin_C_A0756_v1.md#matrix-tests-in-positive-characteristic) after representing the field coefficients over the prime field and choosing fixed integral lifts.
Indeed its inner width is strictly smaller than its target size, so the kernel has positive trace.
The [binomial argument of C642](Yin_C_A0642_v1.md#raising-the-precision) uses only centrality to take powers and the congruence modulo \(p\), so applies with \(s=z\) there.
The [group of C757](Yin_C_A0757_v1.md#all-the-modular-ranks-vanish-on-the-central-difference) provides many such tests at the same element.
This proof works for each fixed right factor in them and gives no bound independent of that factor.

The conclusion excludes this compression of the residual itself.
It leaves open expressions involving successive products on different cyclic directions, variation of both factors, and small singular values obtained without (13).
In particular (2) gives no lower bound for the logarithmic integral of the rest of the nonzero spectrum.
The unrestricted and torsion-free questions of A0006 v2 remain open here.

## Source scope

The [affiliated ring conventions of JZ19](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions), [subgroup inclusion and common denominators of C158 v3](Yin_C_A0158_v3.md#subgroup-and-cyclic-coordinates) and the cited fixed arguments supply the background used above.
The proof of persistence uses the spectral and Fourier arguments here, without assuming the conditional continuity statements of C709.
On 16 December 2026 UTC the delegated researcher compared the local modular and coset arguments with bounded literature searches on determinant class for integral group rings and on rank and cyclic rational expressions in affiliated group algebras.
The [audited finite negative example](../audits/literature/Ope26b/Yin_U001.md#ope26b-u001) concerns a rationally invertible matrix.
The searches supplied no additional input for the uniform assertions (1)–(2) or the fixed projection obstruction.

## Current assessment

[Selected decision](#decision-reviewed-cyclic-functions)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-16T07:33 |
| status | open |
| reason | Check persistence against all changes of the overgroup, including unbounded functions, the reduction to finite word tests and the small-rank version of the fixed residual obstruction. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Cyclic functions](#linear-relations-with-cyclic-functions) | Finite determination of complex relation spaces and a uniform positive tail bound, also for matrices. |
| statement | [Subgroup](#what-survives-on-a-subgroup) | The two intersections for the linear spans in (11). |
| statement | [Residual](#exclusion-of-a-fixed-number-of-long-sums-in-the-integral-residual) | Bound on the integer in (13) for every fixed nonzero right factor, allowing a small error in rank. |
| argument | [Reduction](#reduction-to-disjoint-cyclic-subgroups) | Common powers, return cosets, coefficient bases and a single right multiplier. |
| argument | [Unbounded functions](#no-unbounded-terms-can-remain) | The large level projections, pairwise overlap bounds and removal of the final small subspace. |
| argument | [Fourier terms](#the-bounded-functions-reduce-to-laurent-polynomials) | Escape of the relative labels, independence and persistence. |
| argument | [Limits](#uniformity-as-the-group-varies) | Countable restriction, passage to the limit in measure and exact equality of relation spaces. |
| argument | [Integer span](#exclusion-of-a-fixed-number-of-long-sums-in-the-integral-residual) | Rational functional on finitely many vectors in a complex quotient, with no rationality hypothesis on those vectors. |
| dependency | [JZ19](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions) | Affiliated operations. |
| dependency | [C158 v3](Yin_C_A0158_v3.md#subgroup-and-cyclic-coordinates) | Common multipliers, subgroup inclusions and Fourier restriction. |
| dependency | [C642](Yin_C_A0642_v1.md#the-residual-and-its-positive-singular-values) | The residual and the fixed right factor in the application. |
| dependency | [C756](Yin_C_A0756_v1.md#one-central-generator-for-all-the-faces) | The infinite central example and its modular factorization. |
| dependency | [C757](Yin_C_A0757_v1.md#all-the-modular-ranks-vanish-on-the-central-difference) | Multiple inputs at one element. |
| support | [C581](Yin_C_A0581_v1.md#traces-of-intersections-of-large-spectral-subspaces) | Spectral overlap estimates and earlier descent on subgroup coefficients. |
| support | [C709](Yin_C_A0709_v1.md#finite-lists-of-rational-formulas) | Compactness of word tests, without the conditional continuity premise. |
| support | [Ope26b](../audits/literature/Ope26b/Yin_U001.md#ope26b-u001) | Scope of the finite negative example. |

### Decision reviewed-cyclic-functions

| Field | Value |
| --- | --- |
| date | 2026-12-16T07:51 |
| status | proved |
| reason | R716 verifies finite determination, the normalized tail bound, both subgroup equalities and the residual obstruction. The subgroup, functions, number of terms and right coefficients stay fixed. Products of geometric sums on one variable allow an exterior translate without arbitrary intervening noncommuting factors. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Cyclic functions](#linear-relations-with-cyclic-functions) | Finite determination of complex relation spaces and a uniform positive tail bound, also for matrices. |
| statement | [Subgroup](#what-survives-on-a-subgroup) | The two intersections for the linear spans in (11). |
| statement | [Residual](#exclusion-of-a-fixed-number-of-long-sums-in-the-integral-residual) | Bound on the integer in (13) for every fixed nonzero right factor, allowing a small error in rank. |
| argument | [Reduction](#reduction-to-disjoint-cyclic-subgroups) | Common powers, return cosets, coefficient bases and a single right multiplier. |
| argument | [Unbounded functions](#no-unbounded-terms-can-remain) | The large level projections, pairwise overlap bounds and removal of the final small subspace. |
| argument | [Fourier terms](#the-bounded-functions-reduce-to-laurent-polynomials) | Escape of the relative labels, independence and persistence. |
| argument | [Limits](#uniformity-as-the-group-varies) | Countable restriction, passage to the limit in measure and exact equality of relation spaces. |
| argument | [Integer span](#exclusion-of-a-fixed-number-of-long-sums-in-the-integral-residual) | Rational functional on finitely many vectors in a complex quotient, with no rationality hypothesis on those vectors. |
| dependency | [JZ19](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions) | Affiliated operations. |
| dependency | [C158 v3](Yin_C_A0158_v3.md#subgroup-and-cyclic-coordinates) | Common multipliers, subgroup inclusions and Fourier restriction. |
| dependency | [C642](Yin_C_A0642_v1.md#the-residual-and-its-positive-singular-values) | The residual and the fixed right factor in the application. |
| dependency | [C756](Yin_C_A0756_v1.md#one-central-generator-for-all-the-faces) | The infinite central example and its modular factorization. |
| dependency | [C757](Yin_C_A0757_v1.md#all-the-modular-ranks-vanish-on-the-central-difference) | Multiple inputs at one element. |
| support | [C581](Yin_C_A0581_v1.md#traces-of-intersections-of-large-spectral-subspaces) | Spectral overlap estimates and earlier descent on subgroup coefficients. |
| support | [C709](Yin_C_A0709_v1.md#finite-lists-of-rational-formulas) | Compactness of word tests, without the conditional continuity premise. |
| support | [Ope26b](../audits/literature/Ope26b/Yin_U001.md#ope26b-u001) | Scope of the finite negative example. |
| review | [R716](../audits/reviews/Yin_R_A0716_v1.md#finding) | All assertions and applications, including the sources for arbitrary groups and the precise product restriction. |
| dependency | [AP18](../audits/literature/Miy26/Yin_U004.md#miy26-u004) | Theorems 7.2.8 and 7.3.2 at the cited draft pages for arbitrary tracial algebras. |
| dependency | [MSY23](../audits/literature/MSY23/Yin_U004.md#msy23-u004) | Matrix amplification and polar supports. |
| support | [Lin93](../audits/literature/Lin93/Yin_U001.md#routine-lemmas-and-induction) | The subgroup embeddings in the stated convention. |
