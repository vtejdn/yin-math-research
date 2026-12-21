---
author: Yin
---
# Deleting one product from a minimal zero-divisor table

The grading of a minimal multiplication table is finite by [C103](Yin_C_A0103_v1.md#statement).
What happens if we discard the equations at one product?
At a double occurrence the remaining equations still force all real weights to be constant on each side.
The same is true on a support and its inverse when we discard the identity, regardless of its multiplicity.
This includes the half-rank sign case of [C1092](Yin_C_A1092_v1.md#consequences-of-least-support).

I developed this project deduction as a delegated researcher for Yin on 21 December 2026 UTC for [A0002](../tasks/Yin_T_A0002_v2.md#contract) along [S10](../strategies/Yin_S_A0010.md#current-allocation).
We first test the linear variation of a zero product in the regular representation.
For the identity product on inverse supports we also need the reverse multiplication table.
There, a change of weight can occur only in a two-term cancellation that exchanges the two levels.

## Statement

### Variations of a zero product

Let \(H\) be a countable torsion-free discrete group, \(R=\mathbb C[H]\) and \(C=C_r^*(H)\).
Write \(e\) for the identity.
Take
\[
           A=\sum_{s\in S}a_s s^{-1},\qquad B=\sum_{t\in T}b_t t,
           \qquad A B=0
\]
with \(S,T\) finite nonempty and all displayed coefficients nonzero.
For \(n\ge1\) set \(A_n=I_n\otimes A,\ B_n=I_n\otimes B\).
Then
\[
  A_n M_n(R)+ M_n(R)B_n
            \quad\text{contains no invertible element of }M_n(R).   \tag{1}
\]
If \(H\) is amenable, (1) holds with \(C\) in place of \(R\).
For every unitary \(W\in M_n(C)\) in this case there are unit vectors in \(\ell^2(H)^n\) on which both \(A_n^*\) and \(B_n W^*\) tend to zero.

For complex weights \(u_s,v_t\) write
\[
          D_g(u,v)=
           \sum_{s^{-1}t=g} a_s b_t (u_s+v_t).
\]
No choice of weights makes \(D\) nonzero at just one product.
In the amenable case, for each \(h\in S^{-1}T\) there exists a normalized positive definite function \(\varphi_h\) on \(H\) such that
\[
       D_h=-\sum_{g\ne h}\varphi_h(gh^{-1}) D_g
                  \qquad\text{for all weights}.                     \tag{2}
\]
In particular \(|D_h|\le\sum_{g\ne h}|D_g|\).
The same identity holds for matrix weights of any one size, giving the inequality in any matrix norm.

### Real weights after deleting a product

Assume now that the rectangle is inclusion-minimal.
This means that no pair of nonzero elements supported on subsets of \(S^{-1},T\) has product zero with at least one inclusion proper, even with new coefficients.
Fix \(h\in S^{-1}T\).
Consider real weights \(u:S\rightarrow\mathbb R,\ v:T\rightarrow\mathbb R\) satisfying
\[
             u_s+v_t\text{ depends only on }s^{-1}t
                              \quad\text{when }s^{-1}t\ne h.        \tag{3}
\]
Equivalently, the positive weights \(\exp(u_s),\exp(v_t)\) have constant product in each retained fiber.
Constants on the two sides can be chosen independently.
Modulo these constants the following hold.

* The space of weights has dimension at most one.
  For any nonzero class, the function
  \[
                 c(z)=\sum_{s^{-1}t=h} a_s b_t e^{z(u_s+v_t)}        \tag{4}
  \]
  is nonzero as an entire function, and every zero is multiple.
  The existence of a nonzero class implies \(B h^{-1} A=0\).
* At a double occurrence of \(h\) the space is zero.
  At a triple occurrence a nonzero class requires the three weight sums to be distinct and in arithmetic progression.
  In that order the three products of coefficients must be \(d,-2d,d\) for a nonzero \(d\).
* If \(T=S\) and \(h=e\), the space is zero without a restriction on the multiplicities of any products.

If every fiber has size two except possibly one of size three, all ratios of coefficients within either factor are roots of unity.
The same conclusion holds when \(S=T\) and every nonidentity difference occurs twice, with no bound on \(|S|\).

For a least-support scalar zero divisor \(x\) in the exceptional case of C1092, take
\[
              A=(x^\chi)^*,\qquad B=x,\qquad
              a_s=\chi(s)\overline{x_s},\quad b_s=x_s.
\]
Here \(\chi\) is the sign character and \(S=T=\operatorname{supp}x\).
Thus the **off-diagonal** equations (3) at \(h=e\) force constant weights.
In particular, when every nonidentity difference occurs twice and \(x_e=1\), all the \(x_s\) are roots of unity and the two parities have equal cardinality.

The [example below](#an-example-without-real-characters) has no unique differences and no nonconstant real weights for the full table, yet deletion of the identity admits a nonconstant weight.
Its group is torsion-free and virtually abelian with finite abelianization.
Thus the deletion test can exclude supports passing both of those preliminary tests.

## Argument

### Why a first variation cannot be invertible

Use the group von Neumann algebra of \(H\) acting by left convolution, with the group trace at \(e\) summed on matrix diagonals.
Write \(r(X)\) for the trace of the projection onto the closure of the range.
By polar decomposition the initial projection has the same trace.
Consequently \(r(XY)\le\min(r(X),r(Y))\), since the range is contained in the range of \(X\) and the kernel contains that of \(Y\).
Also \(r(A)+r(B)\le1\) by \(AB=0\), and both ranks are positive.

We use the absence of nontrivial scalar idempotents in \(R\) by [OpenAI, Corollary 1.2(ii)](../audits/literature/Ope26g/Yin_U001.md#scalar-idempotents-and-inspection-limits) for the characteristic zero domain \(\mathbb C\).
The cited inspection records the supporting proof and the scope of its review for the 24 September 2026 preprint.
For countable torsion-free amenable \(H\) we also have this absence in \(C\) by [the integral assembly trace in C1098](Yin_C_A1098_v1.md#recovering-a-projection-on-cyclic-cosets).
Indeed, as in [C1098](Yin_C_A1098_v1.md#involutions-and-common-denominators), the orthogonal projection onto the range of any idempotent \(P\) belongs to the same \(C^*\)-algebra.
The operator \(PP^*\) is zero on the orthogonal complement and bounded below by the identity on the range, since \(P\) is the identity there.
A scalar idempotent with range zero or the whole Hilbert space is itself zero or one.

In either ring suppose \(D=A_n X+YB_n\) is invertible there.
Set
\[
                P=A_n X D^{-1},\qquad Q=Y B_n D^{-1}.
\]
As \(P+Q=I_n\), the kernel of \(P\) is contained in the range of \(Q\).
Thus
\[
             n\le r(P)+r(Q)\le n(r(A)+r(B))\le n .
\]
Equality and faithfulness give \(\ker P=\overline{\operatorname{ran}Q}\).
Hence \(PQ=0,\ P=P^2\), and its range is exactly the range closure of \(A_n\), again by equality of ranks.
In particular the first diagonal entry \(P_{11}\) maps into \(\overline{\operatorname{ran}A}\) and is the identity on this subspace.
It is a scalar idempotent with rank strictly between zero and one, a contradiction.
This proves (1).

In the amenable case
\[
             A_n A_n^*+W B_n^* B_n W^*
\]
is singular, since multiplication on the right by \(W\) puts it in (1) over \(C\).
Positivity in the faithful regular representation gives the stated simultaneous approximate zeros.
For \(n=1,\ W=h\), take a sequence of these unit vectors \(\xi_j\) and pass to a subsequence so that
\(\varphi_h(k)=\lim_j\langle \xi_j,k\xi_j\rangle\) exists for every \(k\in H\), using countability and the inner product linear in the second variable.
The function is normalized positive definite.
The functional sending \(g\) to \(\varphi_h(gh^{-1})\) annihilates \(AR+RB\) since \(A^*\xi_j\) and \(B h^{-1}\xi_j\) tend to zero.
Now \(\sum_g D_g g\) is the product variation
\[
        \left(\sum_s u_s a_s s^{-1}\right)B+
                  A\left(\sum_t v_t b_t t\right).
\]
This gives (2) entrywise and proves the norm bound since \(|\varphi_h(k)|\le1\).
Even without amenability the variation cannot be a nonzero multiple of a single group element by (1).

### One deleted equation

With (3) let \(A(z),B(z)\) multiply the respective coefficients by \(e^{zu_s},e^{zv_t}\).
Then
\[
                        A(z)B(z)=c(z)h .
\]
If one weight list is nonconstant, the product of the restrictions to the greatest weights on each side is nonzero by minimality.
It is the coefficient at the largest exponent, so \(c\) cannot vanish identically.
At a zero \(z_0\) the two factors retain every term.
Differentiating there yields a variation equal to \(c'(z_0)h\), forcing \(c'(z_0)=0\) by (1).

Whenever \(c(z)\ne0\) we have
\[
                        B(z)h^{-1} A(z)=c(z)1.                      \tag{5}
\]
Indeed \(A(z)\) has a right inverse and hence full regular rank, so its kernel is zero and that inverse is two-sided.
By continuity (5) holds for every \(z\), giving the asserted reverse product at zero.

To bound the dimension, normalize one weight to zero on each side.
The space is cut out by integer equations.
If its dimension were at least two, choose independent integer solutions \((u,v),(u',v')\).
Replace the exponential factors by \(t^{u_s}w^{u'_s}\) and \(t^{v_j}w^{v'_j}\) for \(t,w\in\mathbb C^\times\).
Their product is again supported at most on \(h\), with a Laurent polynomial coefficient \(p(t,w)\).
At \(w=1\) this coefficient vanishes at \(t=1\) and is nonzero as a polynomial by the preceding argument.
Thus it has at least two different powers of \(t\), and these persist for all but finitely many \(w\).
For each such \(w\) a nonzero root in \(t\) exists after factoring out the lowest power.
This gives infinitely many distinct normalized zero products.
Indeed two independent rows of the two weight columns give a pair of monomials whose values determine some fixed nonzero powers of both \(t,w\) by the adjugate formula.
The coefficients at the two normalized sites never change.
This contradicts [the finiteness of the projective coefficient set in C103 (1)](Yin_C_A0103_v1.md#statement), applicable by complex inclusion-minimality.

Since the normalized weight space is rational and has dimension at most one, a nonzero class can now be scaled to an integer one.
At a double or triple occurrence (4) must have at least three distinct exponents.
A single exponential cannot vanish at zero and the difference of two exponentials with distinct exponents has a simple zero there.
This proves the double assertion.
In the triple case subtract the least exponent and divide the differences by their greatest common divisor.
The polynomial
\[
                         p(t)=d_0+d_1 t^j+d_2 t^k
              \quad (0<j<k,\ \gcd(j,k)=1)
\]
has only multiple roots since all its roots are nonzero and the exponential substitution has nonzero derivative.
At a multiple root, the two equations \(p(t)=t p'(t)=0\) fix \(t^j,t^k\), hence \(t\) itself.
The root is \(1\), and it has order exactly two since the determinant on the exponents \(0,j,k\) for \(1,t\partial_t,(t\partial_t)^2\) is nonzero at \(1\).
Thus \(k=2,\ j=1\) and the coefficients are as asserted.

### The two orders of multiplication on inverse supports

Let \(S=T,\ h=e\).
Interchanging \(s,t\) in (3) inverts the difference.
Subtracting the two conditions shows that for \(d_s=u_s-v_s\), the difference \(d_s-d_t\) depends only on \(s^{-1}t\), including at the identity.
Weight \(A,B\) by \(e^{zd_s},e^{-zd_t}\) respectively.
The product remains zero, so the greatest-weight argument forces \(d\) constant.
After subtracting constants it therefore suffices to treat the same weight \(\omega(s)\) on both sides.

Suppose it is nonconstant, and let \(A_i,B_i\) be the restrictions to the common level \(\omega(s)=i\).
For \(r\ne e\) write \(F_r=\{s\in S:rs\in S\}\).
For distinct \(s,t\in F_r\), the pairs \((s,t),(rs,rt)\) have the same nonidentity difference.
Hence
\[
                   (\omega(rs)-\omega(s))+(\omega(rt)-\omega(t))=0 .                  \tag{6}
\]
The coefficient at \(r\) in (5) is
\[
             \sum_{s\in F_r} b_{rs} a_s
                            e^{z(\omega(rs)+\omega(s))}=0,                   \tag{7}
\]
where \(b_{rs}\) is the original coefficient of \(B\).

If some \(s\in F_r\) changes level, (6) precludes three or more sites and (7) precludes just one.
For the two sites \(s,t\), (7) forces equal sums of weights, while (6) gives opposite increments.
Thus
\[
                         \omega(rs)=\omega(t),\qquad \omega(rt)=\omega(s).
\]
Their contributions cancel between the same two levels in opposite order.
If no site changes level, (7) gives separate cancellation at each level by the linear independence of exponentials with distinct real exponents, or successively taking the largest exponent.
At \(e\) only equal levels can contribute.
It follows that
\[
                     B_i A_i=c_i1,\qquad
                     B_j A_i+B_i A_j=0\quad(i\ne j).               \tag{8}
\]
Choose \(i\) greatest and \(j\) least.
Then \(c_i,c_j\ne0\) because the largest and smallest exponent coefficients of \(A(z)B(z)\) are nonzero by minimality, and (5) has the same scalar coefficient.
Thus \(B_i,B_j\) are units with \(A_i=c_i B_i^{-1},\ A_j=c_j B_j^{-1}\), by the one-sided inverse argument above.
Setting \(V=B_j B_i^{-1}\) in (8) gives
\[
                               V^2=-c_j/c_i .
\]
This is impossible.
The supports of \(B_i,B_j\) are disjoint, so \(V\) is nonscalar.
For either square root \(\lambda\) of \(-c_j/c_i\), the element \((1+V/\lambda)/2\) is a nontrivial scalar idempotent in \(R\).
This contradiction proves the assertion.

### Coefficients and the sign case

First consider a table of double occurrences with at most one triple.
If the triple exists, delete its product.
In every remaining fiber the two products of coefficients are negatives of one another.
Hence \(u_s=\log |a_s|,\ v_t=\log |b_t|\) satisfy (3).
A nonconstant class at the triple would require the first and last products of coefficients in increasing order of the weight sums to coincide.
But these weight sums are the logarithms of the respective moduli, so this is impossible.
They are therefore constant on each side.
For a table of doubles alone we have the same conclusion by deleting any one product.

In the triple case the three products of coefficients now have equal modulus and sum to zero.
The ratio of any two is a nontrivial cube root of unity, as follows by squaring the modulus of their sum.
For any homomorphism from the multiplicative group generated by the coefficients to the additive reals, the images on the two lists therefore give weights constant in sum on every product fiber, including the triple.
Such weights are constant on each side by the greatest-weight argument.
In the inverse-support case with only doubles off the identity, the same homomorphism gives (3) at \(e\), so the conclusion again holds.
An element of infinite order in a finitely generated abelian group is detected by some real homomorphism, by passage to the rational vector space modulo torsion.
This proves all the root-of-unity assertions for ratios.

For the exceptional \(x\), every nonzero scalar with smaller support has full rank by [C1092](Yin_C_A1092_v1.md#densities-of-finite-solutions-and-outputs) and least support.
Such a scalar cannot occur on either side of a zero product with both factors nonzero.
Thus the rectangle is inclusion-minimal.
In the real symmetric deformation, if \(x(z)=\sum_s e^{z\omega(s)} x_s s\), the first factor is \((x(z)^\chi)^*\).
For complex \(z\) it is \((x(\bar z)^\chi)^*\), as required for holomorphic dependence.
When \(x_e=1\) and every nonidentity difference occurs twice, the assertion on ratios gives \(|x_s|=1\) for all \(s\).
The identity coefficient \(\sum_s\chi(s)|x_s|^2=0\) gives equal parity sizes.

### An example without real characters

We construct a support \(S\) for which every difference has at least two representations and the only real sums \(u_s+v_t\) depending on \(s^{-1}t\) for **all** pairs are constant.
After deleting \(e\), (3) will have a nonconstant solution.
This construction tests the distinction between necessary conditions on supports.
It supplies no coefficients with zero product.

Let \(P\) be the torsion-free virtually abelian group and \(D\) the fourteen-element subset from [C776, (6)–(7)](Yin_C_A0776_v1.md#the-fourteen-labels).
Every product in \(D D\) occurs at least twice.
Use
\[
                       K=(P\times P)\rtimes P
\]
where the acting copy swaps the two factors according to the sign sending the generator \(b\) of (7) there to \(-1\) and \(c\) to \(1\).
The relations in that presentation give this sign.
The group is torsion-free by projection to the acting copy and torsion-freeness of the base, and virtually abelian by taking translation subgroups in the first two copies and a translation subgroup in the kernel of the sign in the third.
Each copy has finite abelianization since the two generator images have order dividing four.
Thus \(K\) has finite abelianization.

Take \(g=b\) in the acting copy and \(E=D\times D^{-1}\) in the base.
Every right difference of \(E\cup gE\) occurs twice or more.
Differences within a copy repeat in the other, and
\[
                      E^{-1}gE=(D^{-1}D^{-1}\times D D)g
\]
has the required multiplicities by the property of \(D\).
Inversion handles the other order.
Right translate \(E\cup gE\) to a set \(B_0\) containing \(e\).
Use the six generators and their inverses from the three copies of \(P\).
Choose a fixed word ball \(U\) of radius at least six containing \(B_0\) and a translation \(z\) by \((2,0,0)\) in the first copy.
For large positive integers \(N\) let
\[
              V=U\cup\{z^j:-N\le j\le N\},\qquad B=B_0 V .
\]
Each difference of \(B\) still occurs at least twice, by retaining the two chosen right multipliers from \(V\) and varying the pair from \(B_0\).

Any \(f:B\rightarrow\mathbb R\) for which \(f(t)-f(s)\) depends only on \(s^{-1}t\) is constant.
Indeed subtract \(f(e)\).
Then \(f(su)=f(s)+f(u)\) whenever the three arguments lie in \(B\), by comparison with the pair \((e,u)\).
On the prefixes of the length-six defining relators of each copy this kills four times the value on each generator.
Hence \(f=0\) throughout \(U\) by word prefixes, then on the indicated powers of \(z\) by successive multiplication, and finally on \(B_0V\).

There is a finite quotient \(K\rightarrow F\) injective on \(B\) in which \(r=z^{2N}\) has order two in the image.
Indeed reduce the three translation coordinate triples of [C776 (6)](Yin_C_A0776_v1.md#the-fourteen-labels) modulo \(8N\), retaining the three Klein group coordinates.
This respects the finite signs and the swap action, and we take the image as \(F\).
All translation coordinates on \(B\) have absolute value at most \(2N+C_0\) for a fixed \(C_0\), since the actions are signed permutations.
For large \(N\) the reduction is injective there, and the coordinate \(4N\) of \(r\) gives the claimed order.

Use bars for images in \(F\) and let \(h=\delta_e-\delta_{\bar r}\) in the additive group \(\mathbb Z[F]\) with its left translation action.
Let \(M\) be generated additively by all its translates, and put
\[
                    H=M\rtimes K,\qquad S=B\cup B h .
\]
Here we use multiplicative notation for \(h\) as a group element of \(H\).
This group is torsion-free, virtually abelian and generated by \(S\).
Indeed \(B\) generates \(K\), \(e\in B\), and the action on the free abelian \(M\) factors through \(F\), so a finite-index abelian subgroup of \(K\) in its kernel centralizes \(M\).
Since \(r h r^{-1}=h^{-1}\), the image of \(M\) in the abelianization is generated by one element of order at most two.
Thus \(H\) too has finite abelianization.

Each difference in \(S\) repeats by varying its \(B\)-pair with both choices of right multiplier fixed.
A weight \(f\) with \(f(t)-f(s)\) depending on \(s^{-1}t\) is constant on \(B\) and on \(B h\) separately, by the result for \(B\) and conjugation.
Taking \(s=z^{-N},\ t=z^N\) gives
\[
                          s^{-1}(t h)=(s h)^{-1}t
\]
by the inversion relation, so the two constants agree.
For sums \(u_s+v_t\) constant on every fiber, the identity fiber gives \(u_s+v_s\) constant in \(s\), reducing to this difference test.

Finally take \(u=v=\mathbf1_{Bh}\).
Over a fixed \(d\in B^{-1}B\) the four possible differences in \(H\) have \(M\)-coordinates
\[
                       0,\qquad \bar d h-h,\qquad
                       \bar d h,\qquad -h
\]
in additive notation, respectively within \(B\), within \(Bh\) and in the two crossing directions.
The last two correspond to the same weight sum and cannot equal either of the first two.
The first two coincide only when \(d=e\), since the stabilizer of \(h\) in \(F\) is trivial and the quotient separates \(B\).
Then their common difference is \(e\).
Thus (3) holds after this deletion.
For the sign pulled back from the swapping action on \(K\), this weight fails [C1098 (5)](Yin_C_A1098_v1.md#weights-on-the-actual-difference-table).
The two pairs in the displayed inversion relation have the same positive-sign difference and opposite increments.

## Scope for the zero-divisor question

The tests use finite multiplication tables and the actual coefficients, or just tables when applying the vanishing of the space (3).
They give no reason that a hypothetical least-support example must admit a nonconstant weight after a deletion.
In particular the sign case with only constant weights and the invertible diagonal compression case of C1092 remain open here.
The positive definite functions in (2) may depend on the product \(h\).
No common function over all \(h\) is asserted.

## Current assessment

[Selected decision](#decision-reviewed-deleted-fiber)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-21T18:13 |
| status | open |
| reason | The variation obstruction, deletion tests, coefficient restrictions and separating example await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Matrix and positive definite tests, dimension and multiplicity bounds, inverse supports, coefficients and example. |
| argument | [Argument](#argument) | Range splitting, scalar variation, integer weights, reversal, level exchanges, torsion coefficients and the example. |
| argument | [Limits](#scope-for-the-zero-divisor-question) | Surviving cases of A0002. |
| dependency | [Ope26g, Corollary 1.2(ii)](../audits/literature/Ope26g/Yin_U001.md#scalar-idempotents-and-inspection-limits) | No nontrivial scalar idempotent in the algebraic complex group ring for torsion-free groups. |
| dependency | [C1098](Yin_C_A1098_v1.md#decision-reviewed-sign-cosets) | Integral trace on projections of the reduced algebra of a countable torsion-free amenable group and the range projection of an idempotent. |
| dependency | [C103](Yin_C_A0103_v1.md#decision-minimal-support-degree) | Finiteness of the normalized coefficient set on an inclusion-minimal complex rectangle. |
| dependency | [C1092](Yin_C_A1092_v1.md#decision-reviewed-exact-products) | Sign alternative for a least-support witness and full rank at every smaller nonzero support. |
| dependency | [C776](Yin_C_A0776_v1.md#decision-reviewed-path-ratios) | The group, its coordinates and presentation, and the repeated products on the fourteen labels. |

### Decision reviewed-deleted-fiber

| Field | Value |
| --- | --- |
| date | 2026-12-21T18:27 |
| status | proved |
| reason | The variation and level restrictions survive the omission of a single fiber. The positive definite identities can depend on that fiber, and tables with only constant surviving weights remain possible. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Matrix and positive definite tests, dimension and multiplicity bounds, inverse supports, coefficients and example. |
| argument | [Argument](#argument) | Range splitting, scalar variation, integer weights, reversal, level exchanges, torsion coefficients and the example. |
| argument | [Limits](#scope-for-the-zero-divisor-question) | Surviving cases of A0002. |
| dependency | [Ope26g, Corollary 1.2(ii)](../audits/literature/Ope26g/Yin_U001.md#scalar-idempotents-and-inspection-limits) | No nontrivial scalar idempotent in the algebraic complex group ring for torsion-free groups. |
| dependency | [C1098](Yin_C_A1098_v1.md#decision-reviewed-sign-cosets) | Integral trace on projections of the reduced algebra of a countable torsion-free amenable group and the range projection of an idempotent. |
| dependency | [C103](Yin_C_A0103_v1.md#decision-minimal-support-degree) | Finiteness of the normalized coefficient set on an inclusion-minimal complex rectangle. |
| dependency | [C1092](Yin_C_A1092_v1.md#decision-reviewed-exact-products) | Sign alternative for a least-support witness and full rank at every smaller nonzero support. |
| dependency | [C776](Yin_C_A0776_v1.md#decision-reviewed-path-ratios) | The group, its coordinates and presentation, and the repeated products on the fourteen labels. |
| review | [R1086](../audits/reviews/Yin_R_A1086_v1.md#finding) | All first variations, deletion and coefficient restrictions, separating example and limits. |
