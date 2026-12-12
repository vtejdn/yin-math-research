---
author: Yin
---

# Scalar kernel dimensions with finite annihilators if the zero-divisor conjecture fails

## Statement

For a discrete group \(G\) use the left regular representation, the group trace and its unnormalized matrix extension.
Write \(\nu_G(a)\) for kernel dimension.
Call an element of \(\mathbb ZG\) signed if all its nonzero coefficients are \(1\) or \(-1\).
Define a subset of \((0,1)\) by
\[
 \mathcal S=\{\nu_G(a):\ G\text{ finitely generated torsion-free},
       \quad 0\ne a\in\mathbb ZG,\quad 0\ne b\in\mathbb ZG,\quad ab=0\}.
\]
Then \(\mathcal S\) is either empty or the whole of \((0,1)\).
The same dichotomy holds within the torsion-free amenable class, with the alternative chosen separately.
In each class emptiness is equivalent to the [complex zero-divisor conjecture](../tasks/Yin_T_A0002_v1.md#contract) in that class.
In the amenable class it is therefore also equivalent to [complex strong Atiyah](../tasks/Yin_T_A0001_v1.md#contract) in that class.

In the nonempty alternative the following hold.

1. For any prescribed countable set of numbers in \((0,1)\), one two-generator torsion-free group in the chosen class realizes all of them.
   The elements \(a\) can be positive sums of hermitian squares of signed scalars, with nonzero signed finite annihilators \(b\).
2. For every closed interval \([l,h]\subset(0,1)\), there are fixed integral group-ring expressions for \(a_k\) and a single nonzero signed \(b\) in two group generators, with just one additional word \(s^k\) allowed in \(a_k\), where \(s\) is fixed in the two generators.
   Every sequence \((r_k)_{k\ge0}\) in \([l,h]\) can be obtained as \(\nu_G(a_k)=r_k\), \(a_k b=0\) for all \(k\), in one group as in 1 chosen for the sequence.
   The positive and signed-summand conclusions of 1 hold.
3. Without the amenability restriction one can require instead that \(a\) itself be **signed and selfadjoint**, of augmentation zero and with zero identity coefficient.
   This also holds with the uniform expressions and common annihilator in 2.
   Moreover in both constructions, for both the positive and the signed choices, one can arrange that the kernel projection belongs to the rational-coefficient division closure in the realizing group, using just **one scalar inverse of an integral group-ring element**.
   The last two assertions use free extensions and do not claim preservation of amenability.

In particular the universal complex zero-divisor conjecture is equivalent to excluding even a single fixed nullity \(r\in(0,1)\), such as \(1/2\), for the signed selfadjoint scalars in 3 with a nonzero signed annihilator.
The corresponding test on the positive scalars in 1 suffices within the amenable class.
The annihilator condition matters.
A failure of complex strong Atiyah on a general torsion-free group supplies the [matrix alternative in v2](Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities), which does not by itself give the hypothesis here.

## Argument

### Two disjoint tests in a single lamp

Starting from a complex zero product with both factors nonzero, first restrict to the finitely generated subgroup of their supports.
By [coefficient alternation, C96 part 1](Yin_C_A0096_v1.md#decision-alternating-coefficients), some finite direct power \(K\) of this subgroup has nonzero signed \(x,y\in\mathbb ZK\) with \(xy=0\).
The construction preserves torsion-freeness and also amenability when required.
Conversely such a pair is a complex counterexample, and the nonzero subspace \(\overline{\operatorname{ran}y}\) lies in the kernel of \(x\), whose trace therefore belongs to \((0,1)\) by faithfulness.
The [amenable equivalence](Yin_C_A0001_v2.md#finite-scalar-descent-and-a-complete-conditional-kernel-witness) gives the further statement about strong Atiyah.

Use \(x,y^*\) as two possible tests on a lamp.
Their squared moduli \(x^*x, yy^*\) are positive, with product zero, so their support projections are orthogonal.
Denote the two corresponding events by \(A,B\), with probabilities \(\alpha,\beta>0\), \(\alpha+\beta\le1\).
Neither support is assumed to belong to a division closure.
We allow a third event where both tests vanish.

Take the restricted wreath product
\[
           W=K^4\wr\mathbb Z
\]
with shift \(t\), and use a further direct factor \(L\) to be specified below.
The four copies at each position are independent.
Write \(x_{j,c}=t^{-j}x_{0,c}t^j,\ y_{j,c}=t^{-j}y_{0,c}t^j\) for the lamp at offset \(j\) in copy \(c=1,2,3,4\).
The copy at offset zero is the origin lamp.
Our equations have the form \(D V f=0\) for a scalar unknown \(f\), where \(D\) is a product of the indicated tests on distinct lamps and \(V\) uses only \(t\) and elements of \(L\).
Since \(D^*D\) is the product of the corresponding squared moduli, this kernel is unchanged by replacing \(D\) by the product of the associated support projections.
Crucially we use the signed **tests** in the group ring and only use those projections to compute the kernel.

In this computation one can use independent coordinates indexed by physical positions \(j\in\mathbb Z\) and copies \(c\), with \(t\) acting by \((t f)_j=f_{j-1}\).
At position \(j\) a test at offset \(a\) reads position \(j+a\).
The additional group acts by left convolution on every \(\ell^2(L)\) coordinate.
This is the [independent lamp representation](Yin_C_A0248_v2.md#a-finite-system-with-two-endpoint-conditions).
Indeed finite products at distinct lamps have product trace, and a nonzero net shift has trace zero by the height cosets.
Within a lamp the two projections give the three indicated probabilities.
These rules identify the trace Hilbert spaces of the algebras generated by the projections, shifts and extra group and hence their regular actions.
The trace of a kernel projection is calculated by averaging the diagonal group trace at physical position zero.

### Four consecutive positions and a solvable group

Define at offset zero the signed products
\[
 \begin{split}
       M&=y_{0,1}^* x_{1,1} x_{2,1} x_{3,1},\\
       D&=y_{0,2}^*,\\
       O_1&=x_{0,2} x_{0,3} y_{0,4}^*,\qquad
       O_2=x_{0,2} y_{0,3}^* x_{0,4}.
 \end{split}                                                     \tag{1}
\]
Use \(M_a=t^{-a}Mt^a,\ D_a=t^{-a}Dt^a\) for their translates.
We use the same letters for the corresponding events in the kernel calculation.
A start at \(j\) means occurrence of \(M\), of probability
\[
                       p=\beta\alpha^3 .
\]
It marks positions \(j,j+1,j+2,j+3\).
A second start cannot occur inside, by incompatibility of \(A\) and \(B\).
The positions thus marked at different starts are disjoint.
At spacing four the start events are independent, since they use disjoint lamps.

At position \(j\) the events \(D,O_1,O_2\) are pairwise disjoint and independent of all starts.
Their probabilities are \(\beta,\alpha^2\beta,\alpha^2\beta\), respectively.
Put \(\omega=2\alpha^2\beta\).
All three events can fail simultaneously.
The resulting triples of events are independent at distinct positions.

For a set \(\Lambda\subseteq\mathbb Z^3\) take the [solvable group construction of C177](Yin_C_A0177_v2.md#the-solvable-direct-factor-for-a-prescribed-set) in three directions.
Explicitly, on two copies of \(\mathbb Z^{(\mathbb Z^3)}\) and a central integer define
\[
  (a,b,c)(a',b',c')=
       \Big(a+a',b+b',c+c'+
            \sum_{i,j}a_i b_j'\mathbf 1_\Lambda(i-j)\Big).
\]
The cross term is bilinear, giving an associative group law with the evident zero identity and with inverse obtained by negating the arrays and correcting the central coordinate.
The quotient by the central copy is free abelian, so this group is torsion-free nilpotent of class at most two.
The simultaneous translations of the arrays preserve the cross term.
Let \(L\) be its semidirect product by \(\mathbb Z^3\), with the three positive shifts \(v_1,v_2,s\), the two origin entries \(y_0',z\) and the central generator \(d\).
These six elements generate \(L\), which is solvable and torsion-free by its base and quotient.
With \(y_k'=s^k y_0's^{-k}\) and \(v=v_1^a v_2^b\) for integers \(a,b\), the law gives
\[
                   [v y_k' v^{-1},z]=d^{\mathbf 1_\Lambda(a,b,k)}
                                                                    \tag{2}
\]
for the commutator \(g h g^{-1}h^{-1}\).
The operator \(d-1\) has zero kernel since every orbit of \(d\) is infinite.

Set \(G_\Lambda=W\times L\).
This is finitely generated and torsion-free, and is amenable if \(K\) is.
Indeed the restricted base of \(W\) is the increasing union of finite direct products of the lamps, and the shift quotient is infinite cyclic.
We use closure of amenability under subgroups, finite products, directed unions and extensions throughout.

### A system with just one scalar input

With \(f\) the sole input, impose four equations for each \(i=1,2\), and four endpoint equations as follows.
\[
 \begin{aligned}
       M M_4 O_i (t^{-4-j}-v_i t^{-j}) f&=0
                                      &&(j=0,1,2,3),\\
       M D_{-4}(t^{-1}-y_k') f&=0,&
       M D_{-4}(t^{-3}-y_k't^{-2}) f&=0,\\
       M D(t^{-2}-z) f&=0,&
       M D(t^{-3}-zt^{-1}) f&=0 .
 \end{aligned}                                                     \tag{3}
\]
Write \(B_k\) for this twelve-row column over \(\mathbb ZG_\Lambda\), and \(a_k=B_k^*B_k\).
Each entry of the column is signed with augmentation zero.
Within a product of tests the lamp positions and copies are distinct, so each tuple of terms gives a different group element.
The two terms after those tests have different shift heights, and hence stay distinct.
Thus \(a_k\) is a positive **scalar** with kernel precisely the common kernel in (3).
There is a common signed right annihilator
\[
                            b_*=\prod_{j=-3}^{0} x_{j,1}^*\ne0 .        \tag{4}
\]
Indeed every term of every row uses \(t^{-j}\) with \(0\le j\le7\).
For \(j\le3\), moving \(b_*\) left across \(t^{-j}\) places a factor \(x_{0,1}^*\) against \(y_{0,1}^*\) in \(M\).
For \(4\le j\le7\), a factor \(x_{4,1}^*\) meets \(y_{4,1}^*\) in \(M_4\).
All other lamps commute with the two factors at that site, and \(y^*x^*=(xy)^*=0\).

### Counting all free coordinates

In the random representation, read the four consecutive coordinates at a start \(j\) as a column
\[
                    (A_{1j},B_{1j},A_{2j},B_{2j})^{\mathsf T}.
\]
Connect two starts at \(j,j+4\) if \(O_1\) or \(O_2\) occurs at \(j\).
Along this edge the first eight equations propagate all four entries by the corresponding \(v_i\).
There is at most one edge in either direction.
All components are finite intervals of starts almost surely, since the probability of \(n\) successive connections from any one position is \(p(p\omega)^n\), and the same bound holds in the reverse direction.
The endpoint equations act at a start \(j\) only for \(D\) at \(j-4\) on the left or \(D\) at \(j\) on the right.
These events prevent the corresponding incoming or outgoing connection.
A missing connection need not supply an endpoint condition.

The equations split over the resulting disjoint marked intervals and the remaining unmarked positions.
Each unmarked position gives one free coordinate over \(\ell^2(L)\).
On a component of starts, before the endpoint conditions, the four initial entries are free.
Each single active end leaves two free entries, as all propagation maps are invertible.
If both ends are active, transport the left condition to the right end by \(v=v_1^a v_2^b\), with \(a,b\) the numbers of edges of the two kinds.
Suppressing the right site index the two conditions there read
\[
        B_j=Y A_j\ (j=1,2),\qquad A_2=zA_1,\quad B_2=zB_1,
                    \qquad Y=v y_k' v^{-1}.
\]
Thus \((Yz-zY)A_1=0\).
By (2) this imposes no condition for \((a,b,k)\notin\Lambda\) and forces \(A_1=0\) otherwise.
Consequently the dimension on each component over \(L\) is
\[
        4-2\mathbf 1_{\rm left}-2\mathbf 1_{\rm right}
             +\mathbf 1_{\rm both}\mathbf 1_{\{(a,b,k)\notin\Lambda\}} .
                                                                    \tag{5}
\]
This holds also for a single start.
The coordinate parametrizations are bounded graphs with bounded inverse onto the chosen coordinates on each fixed finite component.
Their dimensions follow from polar decomposition.
The kernel is computed after replacing the tests by support projections, so no inverse bounds for the original nonzero lamp values enter.

The trace per position of a component contribution is the expected sum of its diagonal traces at components beginning at position zero.
Indeed sum over all possible locations of zero in its component and translate each summand so the leftmost start is at zero, using stationarity.
The full diagonal sum of the orthogonal projection on a component is its unnormalized kernel dimension.
This computation is measurable by the countably many finite patterns, or by taking strong limits of resolvents for the positive matrix of equations.
The nonnegative sums are finite in expectation since a component of \(n\) connections from a fixed start has probability at most \(p(p\omega)^n\).

The probability of an unmarked position is \(1-4p\), by disjointness.
The density of components is \(p-p^2\omega\), counting starts with no incoming connection.
The densities of active left and right ends are each \(p\beta\) by independence of \(D\) from the start tests.
For both ends active and \(n=a+b\) connections, there are \(n+1\) required starts, \(n\) specified open tests and two closed tests.
These use disjoint lamps, and the closed tests already ensure termination on both sides.
All orderings with these counts give the same transported group element.
It follows from (5) that
\[
 \begin{split}
 \nu_{G_\Lambda}(a_k)
     &=c_0+\sum_{\substack{a,b\ge0\\ (a,b,k)\notin\Lambda}} w_{a,b},\\
 c_0&=(1-4p)+4(p-p^2\omega)-4p\beta,\\
 w_{a,b}&=p\beta^2\binom{a+b}{a}\big(p\omega/2\big)^{a+b}.
 \end{split}                                                       \tag{6}
\]
In particular the unmarked positions and the ends without a test contribute to the answer.
The first line uses a scalar in the original group ring, with no auxiliary column to eliminate.

### A nondegenerate interval and arbitrary sequences

At level \(n=a+b\) the total mass in (6) is \(p\beta^2(p\omega)^n\).
The largest fraction of this mass in one term tends to zero, since
\[
           4^{-m}\binom{2m}{m}=\prod_{j=1}^m(1-1/(2j))\longrightarrow0
\]
by divergence of the harmonic sum, and the odd-level maximum is no greater than the preceding even one.
Thus from some level \(n_0\) on, every term is bounded by the total mass of all **later levels**, which is \(p\omega/(1-p\omega)\) times its own level mass.
Order the terms from \(n_0\) on by increasing level.
They give every sum from zero to the entire tail, by the [positive subsum argument of v2](Yin_C_A0248_v2.md#integer-matrices-and-countable-simultaneous-choices).
At each step retain the term exactly when the remainder exceeds the later total.
The remainder stays between zero and that later total and tends to zero.

Taking all smaller levels inside \(\Lambda\) gives the whole interval
\[
               [c_0,c_1],\qquad
          c_1=c_0+\frac{p\beta^2(p\omega)^{n_0}}{1-p\omega}.
\]
We have \(0<c_0<c_1<1\).
Indeed the two endpoints are realized, (4) gives positive nullity, and the rows in (3) are nonzero by their disjoint signed supports within each difference, so the scalar has positive rank.
Each column \(k\) of the set \(\Lambda\) can be chosen independently, giving any sequence in this interval with one fixed expression depending on \(s^k\).

For positive integers \(m,n\) use \(mn\) independent copies in the ordinary direct product, in \(n\) blocks of size \(m\).
Sum the positive scalars in each block and multiply the \(n\) sums.
Within a block the kernel is the intersection of the individual kernels, so the common nullity \(r\) becomes \(r^m\) by the product trace.
Between blocks the support of the product is the tensor product of the supports by spectral calculus.
Thus the resulting scalar has nullity
\[
                              1-(1-r^m)^n .                       \tag{7}
\]
It is again a sum of hermitian squares of signed entries.
Indeed expand the product of the sums of squares and combine each choice from the disjoint blocks into the square of a product, which stays signed because the coordinates are distinct.
Each such entry has augmentation zero.
A common nonzero signed right annihilator is the product of the elements (4) in the \(m\) copies of the first block.
In fact each resulting row kills this product.
All instances of \(s^k\) in the conjugations defining \(y_k'\) can use the single \(k\)-th power of the diagonal copy of \(s\) in the finite product.

For fixed \(0<l\le h<1\), choose \(m\) sufficiently large and an integer \(n\) satisfying
\[
       \frac{\log(1-h)}{\log(1-c_1^m)}\le n
                    \le\frac{\log(1-l)}{\log(1-c_0^m)} .
\]
This is possible since the lower endpoint tends to infinity and its ratio to the upper endpoint tends to zero, using \(-\log(1-t)\sim t\) at zero and \(c_0<c_1\).
Now (7) maps \([c_0,c_1]\) onto an interval containing \([l,h]\).
Choosing the inverse values in (6) gives the uniform sequence assertion, so far in a group with a fixed finite marking.

For any countable list in \((0,1)\) the same calculation allows \(m,n\) to vary with the index.
First choose the desired column values of (6), and then use the restricted wreath product \(G_\Lambda\wr\mathbb Z\).
Its base contains all the finite direct powers needed, with the original traces and group identities on each such subgroup.
All resulting scalars and annihilators belong to this one finitely generated group.
It is torsion-free and preserves amenability in the amenable case.

### Signed selfadjoint scalars and a single inverse

In this section allow nonamenable groups.
In either realization just obtained, write the positive scalar as \(B^*B\) for the column \(B\) of signed entries.
Take one fresh infinite cyclic direct factor with generator \(w\).
Multiply entry number \(i\) of \(B\) on the left by \(w^i\), getting a column \(C\).
This preserves the kernel and makes the supports of the entries disjoint, even as the column size varies over a countable list.
Denote the current group by \(J\).
Take a fresh free generator \(h_0\) in \(J*\langle h_0\rangle\) and put
\[
                        a'=C^*(h_0+h_0^{-1})C .                  \tag{8}
\]
The two group elements act on all the input coordinates of \(C^*\).
Here \(a'\) is selfadjoint and signed.
Indeed each word \(g^{-1}h_0^{\pm1}g'\) determines \(g,g'\in J\) and the sign of the intervening letter by free product normal form.
The support tags determine the row, so no coefficients collide.
The identity is absent and the augmentation is zero because every row has augmentation zero.

Write \(q=\operatorname{lp}(C)\) over \(\mathcal N(J)\) and \(D=h_0+h_0^{-1}\).
We claim \(qDq\) is injective on the range of \(q\).
Use the two rows on equal-size columns \(x,y\)
\[
                 ((1-q)x,qy),\qquad y-Dx .
\]
They are over the free factors \(J,\langle h_0\rangle\).
For every constant subspace \(V\) of their common input, the rank of the second row on \(V\) is at least that of \(y-x\) there.
Indeed Fourier transformation gives the fibers \(y-2\cos(\theta)x\), whose ranks are generically maximal by the polynomial minors and zero Lebesgue measure of each finite set of angles.
One angle gives \(2\cos(\theta)=1\).
The first row together with \(y-x\) is injective on the entire input since \(x=qx,\ qy=0,\ y=x\) imply zero.
The two original restricted ranks therefore sum to at least \(\dim V\), by the rank bound for stacking and the rank comparison.
By the [two-row identity](Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) at the actual support of the expectation onto constants the common kernel is zero.
This proves the claim by setting \(y=Dx\).

Now \(C^* D C f=0\) implies \(qD C f=0\) since \(\ker C^*=\operatorname{ran}(1-q)\).
The claim gives \(C f=0\), and the reverse implication is immediate.
Thus (8) preserves the entire kernel and all the indicated right annihilators.
The two new letters may be shared over the countable list.

To obtain rational kernel projections, include the complementary list \(1-r_k\) at the same time.
For the compact interval use a closed interval inside \((0,1)\) containing both that interval and its reflection, with the original and reflected values at indices \(2k,2k+1\).
These indices still use only \(s^k\) and fixed words.
For a corresponding pair let \(a\) be either choice of scalar of nullity \(r\), and let \(b'\) be the positive choice of nullity \(1-r\).
With a further free letter \(v_0\), the subgroup carrying \(a\) and the conjugate by \(v_0\) of the old group are free by normal forms.
Then
\[
            L=a^2+v_0(b')^2 v_0^{-1},\qquad
                   \pi_{\ker a}=1-aL^{-1}a .                    \tag{9}
\]
In fact the two positive summands have ranks \(1-r,r\), so their common kernel is zero by the same two-row identity with scalar input.
Positivity makes \(L\) an affiliated unit.
The second formula follows by the [two eliminations of v2](Yin_C_A0248_v2.md#exact-projections-and-matrix-units).
For clarity, the block matrix with first row \((L,a)\) and second row \((a,1)\) has rank \(1+r\) by eliminating the bottom right corner.
Eliminating \(L\) gives rank \(1+\operatorname{rk}(1-aL^{-1}a)\).
The latter complement is selfadjoint and fixes \(\ker a\), of dimension \(r\), hence has exactly that range support and equals its projection.
This uses a single inverse, with \(L\) integral.
All free extensions used here preserve finite generation and torsion-freeness by normal forms.

### A uniform two-generator embedding

For any group \(J\) above with a finite generating list \(g_1,\ldots,g_m\), we give fixed words in two letters representing that list in a torsion-free two-generator overgroup.
When \(J\) is amenable the overgroup will be amenable.
This is the wreath product method of the Neumanns and Hall, as discussed by [Olshanskii and Osin, arXiv v4, pp. 1, 3, 6 and 10](../literature/pdf/OO13--arxiv-v4.pdf#page=1).
We use only finite lists and give the construction to check uniformity and the amenable subgroup.

Let \(E\) consist of functions \(\mathbb Z\to J\) constant on each of the two tails, possibly with different tail values.
It is a directed union of finite products of \(J\), obtained by specifying the two tails outside larger and larger finite intervals.
Let \(q\) shift the indices to the right, with \((q f q^{-1})(j)=f(j-1)\).
In \(E\rtimes\langle q\rangle\) put \(f_i(j)=g_i\) for \(j\ge0\), with identity values elsewhere.
Then \([f_i,q]\) is supported at zero with value \(g_i\).
This embeds \(J\) at position zero of the first base.

In the restricted wreath product of this semidirect product by another shift \(b\), use one function \(a\) supported on the finite list of positions \(1,2,\ldots,2^m\) that are powers of two.
Give it the value \(q\) at \(1\) and \(f_i\) at \(2^i\) for \(1\le i\le m\).
For \(d_i=2^i-1\), the support lists of \(a\) and \(b^{d_i}a b^{-d_i}\) meet only at \(2^i\).
Indeed the positive difference \(d_i\) is odd, so the smaller of the two powers of two must be one.
The commutator there is \([f_i,q]\) and the other positions have identity value.
Conjugating back by \(b^{-2^i}\) places the copied \(g_i\) at zero in the second base.
Thus the subgroup generated by \(a,b\) contains the indicated copy of \(J\), by words depending only on the list length and the index.
Every step preserves torsion-freeness and, when present, amenability by the description of the bases and the cyclic quotients.
This proof does not require the unrestricted product of infinitely many amenable groups to be amenable.

These embeddings preserve the group supports, all kernel traces and the actual inverse in (9) by [subgroup inclusion](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients).
The number of generators before the embedding in the fixed-interval construction is independent of the sequence.
The interval assertion therefore uses two fixed generator letters and just one varying power even for the common witness and the optional projection formula.

### Scope of the scalar conclusion

The compact interval qualification in the uniform assertion reflects a support restriction.
A nonzero scalar \(z\) on \(N\) group elements has
\[
              \|z\|_2^2\le\operatorname{rk}(z)\|z\|^2
                         \le N\operatorname{rk}(z)\|z\|_2^2
\]
by its support projection, the coefficient sum bound and Cauchy–Schwarz.
Thus a uniform support bound on nonzero \(a\) keeps the nullities away from one, and such a bound on nonzero \(b\) with \(ab=0\) keeps them away from zero.
In the countable-set assertion neither bound is imposed.

This project deduction for Yin on 2026-12-12 UTC transfers the endpoint method of v2 to four disjoint scalar positions per start.
The extra letter choice on each connection supplies enough distinct multiplicities for the subsum argument when the probability of continuing is small.
The proof of (6) does not assume that the two initial supports exhaust a lamp, or that the projections onto those supports are rational.
The search for arbitrary scalar nullities with finite annihilators and torsion-free two-generator embeddings led to the [matrix comparisons in v2](Yin_C_A0248_v2.md#statement) and the indicated wreath product method.
No universal rank or group-ring conjecture is decided here.

## Assessment history

### Decision scalar-dichotomy

| Field | Value |
| --- | --- |
| date | 2026-12-12T20:58 |
| status | open |
| reason | These conditional constructions of actual integral scalars with finite annihilators await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both classes, the scalar dichotomies, two-generator countable and ordered realizations, signed witnesses and optional single inverse. |
| argument | [Argument](#argument) | Equations (1)–(9), the four-site system and every boundary case, the support calculation, simultaneous expressions, free compression and embeddings. |
| dependency | [Signed witnesses](Yin_C_A0096_v1.md#decision-alternating-coefficients) | Part 1 for two nonzero signed factors on a finite direct power. |
| dependency | [Amenable equivalence](Yin_C_A0001_v2.md#finite-scalar-descent-and-a-complete-conditional-kernel-witness) | Complex strong Atiyah versus the domain question within the amenable class. |
| dependency | [Matrix construction](Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) | Independent lamp action, endpoint calculation, positive subsum argument and complementary ranks, with the scalar changes proved here. |
| dependency | [Two-row identity](Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) | Equation (4) over the trivial edge group in the signed compression and the inverse formula. |
| dependency | [Subgroup representation](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Preservation of trace, support and actual affiliated inverses after embeddings. |
| support | [Wreath product method](../literature/pdf/OO13--arxiv-v4.pdf#page=3) | Historical comparison of the constructions of the Neumanns and Hall, with the two-generator argument given here. |

### Decision reviewed-scalar-dichotomy

| Field | Value |
| --- | --- |
| date | 2026-12-12T21:05 |
| status | proved |
| reason | I accept both dichotomies and the stated strengthenings. The initial range containment explicitly uses the closure of the range, as checked in the review. The free compression and the single inverse are used only in the unrestricted class. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both classes, the scalar dichotomies, two-generator countable and ordered realizations, signed witnesses and optional single inverse. |
| argument | [Argument](#argument) | Equations (1)–(9), the four-site system and every boundary case, the support calculation, simultaneous expressions, free compression and embeddings. |
| dependency | [Signed witnesses](Yin_C_A0096_v1.md#decision-alternating-coefficients) | Part 1 for two nonzero signed factors on a finite direct power. |
| dependency | [Amenable equivalence](Yin_C_A0001_v2.md#finite-scalar-descent-and-a-complete-conditional-kernel-witness) | Complex strong Atiyah versus the domain question within the amenable class. |
| dependency | [Matrix construction](Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) | Independent lamp action, endpoint calculation, positive subsum argument and complementary ranks, with the scalar changes proved here. |
| dependency | [Solvable factor](Yin_C_A0177_v2.md#the-solvable-direct-factor-for-a-prescribed-set) | The bilinear law and translation action extended directly to three directions. |
| dependency | [Two-row identity](Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) | Equation (4) over the trivial edge group in the signed compression and the inverse formula. |
| dependency | [Subgroup representation](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Preservation of trace, support and actual affiliated inverses after embeddings. |
| support | [Wreath product method](../literature/pdf/OO13--arxiv-v4.pdf#page=3) | Historical comparison of the constructions of the Neumanns and Hall, with the two-generator argument given here. |
| review | [Whole independent finding](../audits/reviews/Yin_R_A0201_v3.md#scalar-dichotomy) | Complete proof and both alternatives, including all supports, probabilities, matrices, group changes and source checks. |

## Current assessment

[Selected decision](#decision-reviewed-scalar-dichotomy)
