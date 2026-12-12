---
author: Yin
---

# One central conditional expectation for the Atiyah and zero-divisor problems

We extract a single Laurent coefficient from a scalar resolvent over a wreath product with an extra central generator.
A unitary built from two successive lamps gives a test for [complex strong Atiyah](../tasks/Yin_T_A0001_v1.md#contract).
A second operator uses only finite group-ring coefficients to test [Kaplansky's zero-divisor conjecture](../tasks/Yin_T_A0002_v1.md#contract).
Both constructions preserve amenability.

## Statement

For a discrete group \(J\), use \(M_J=\mathcal N(J)\) in the left regular representation, its group trace \(\tau_J\) and the affiliated algebra \(U_J=L^0(M_J)\).
The rank of a rectangular matrix is the trace of its range projection, with the unnormalized matrix trace.
For \(k=\mathbb Q,\mathbb C\), write \(D_k(J),R_k(J)\) for the [division closure](../audits/literature/MSY23/Yin_U003.md#definitions-47-and-410-two-closures-in-one-ambient-algebra) and [\(*\)-regular closure](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions) of \(kJ\) in \(U_J\).
Inverses of units and relative inverses are taken in the actual affiliated algebra.

Let \(H\) be a finitely generated discrete group.
Use the restricted wreath product
\[
  B=\bigoplus_{\mathbb Z}H,\qquad
  W=H\wr\mathbb Z=B\rtimes\langle y\rangle,\qquad
  G=W\times\langle x\rangle ,
\]
where \(y\) shifts the lamps and both cyclic groups are infinite.
Regard \(M_H\) as the lamp at the origin and use \(f_j=y^{-j}fy^j\) for its copies.
Let \(E_x:M_G\to M_W\) be the trace-preserving conditional expectation retaining just the coefficient of \(x^0\).
For \(J=W,G\), let \(K_J\) be the kernel of the \(y\)-height on \(J\), so \(K_W=B\) and \(K_G=B\times\langle x\rangle\).
Set
\[
 \mathcal S_J=\operatorname{Reg}_{U_J}
       \left(\left\{\sum_{|k|\le m} y^k d_k:
                m\ge0,\ d_k\in M_{K_J}\right\}\right),
\]
using \(*\)-regular closure with arbitrary bounded coefficients \(d_k\).
In particular \(R_{\mathbb C}(J)\subseteq\mathcal S_J\).
Fix \(r=1/8\) and put \(X(c)=E_x[(1-rc)^{-1}]\) for the operators below.

### Two scalar tests

Let \(p\in M_H\) be an orthogonal projection with trace \(\theta\).
Then
\[
 c_p=y(1-p+xp)y(1-p+x^{-1}p)
\]
is unitary, and
\[
                X(c_p)\in\mathcal S_G
               \quad\Longleftrightarrow\quad \theta\in\{0,1\}.       \tag{1}
\]
For \(0<\theta<1\), the nonzero height coefficients of \(1-X(c_p)^{-1}\) have pairwise orthogonal initial supports and pairwise orthogonal final supports.
The traces of their initial supports give the law of twice a first return time with infinite moment of order \(1/2\).

Let \(a,b\in M_H\) be positive contractions with \(ab=0\).
Then
\[
 c_{a,b}=y(1+xa+x^{-1}b),\qquad
                 X(c_{a,b})\in\mathcal S_G
                  \quad\Longleftrightarrow\quad a=0\ \text{or}\ b=0 .
                                                                    \tag{2}
\]
Write \(\alpha=\operatorname{rk}_H a,\ \beta=\operatorname{rk}_H b\).
For \(X=X(c_{a,b})\), the block from input heights \(-N,\ldots,0\) to output heights \(0,\ldots,N\) has \(B\)-rank
\[
       1+2\,\mathbb E\min(U_N,V_N),
 \qquad U_N\sim\operatorname{Bin}(N,\alpha),\quad
        V_N\sim\operatorname{Bin}(N,\beta),                         \tag{3}
\]
where the two random variables are independent.
After division by \(N\) this rank tends to \(2\min(\alpha,\beta)\).

In (1) and (2) one may replace \(\mathcal S_G\) by \(\mathcal S_W\) or any of \(D_{\mathbb Q}(J),D_{\mathbb C}(J),R_{\mathbb C}(J)\) for \(J=W,G\).
The conclusions about \(X\) concern the operator after expectation.
Before expectation the resolvent belongs to \(D_{\mathbb Q}(G)\), \(D_{\mathbb C}(G)\) or \(R_{\mathbb C}(G)\) whenever the respective lamp inputs belong to the corresponding ring for \(H\).

### Consequences for torsion-free groups

* For a fixed finitely generated torsion-free \(H\), complex strong Atiyah on \(H\) is equivalent to membership in (1) for every \(p\in R_{\mathbb C}(H)\).
  One can instead use (2) for \(a=p,\ b=1-p\) with the same quantifier.
* Universal complex strong Atiyah is equivalent to membership in (1) for all finitely generated torsion-free \(H\) and \(p\in D_{\mathbb Q}(H)\).
  Even the restriction to projections of trace \(1/2\) suffices.
  These rational projections may require a change of group.
* For a fixed finitely generated torsion-free \(H\), the domain property of \(\mathbb CH\) is equivalent to membership in (2) for the following inputs.
  Take all \(u,v\in\mathbb CH\) with \(uv=0\) and put
  \[
                 a=m^{-2}u^*u,\qquad b=m^{-2}vv^*,                  \tag{4}
  \]
  with any positive integer \(m\ge\max(\|u\|_1,\|v\|_1)\).
  Here \(c_{a,b}\in\mathbb CG\) and both the resolvent and its expectation are absolutely summable.
  Across all such groups one may restrict \(u,v\) to integral group-ring elements with all nonzero coefficients in \(\{1,-1\}\).
* For amenable \(H\), the fixed-group tests for complex strong Atiyah and for the domain property are equivalent.
  Within the class of torsion-free amenable groups the signed version of (4) therefore also tests universal complex strong Atiyah in that class.
  This statement uses no rational projection supplied by a free product.

When membership fails, \(X\) cannot satisfy the unrestricted finite-rank equation of [A0003](../tasks/Yin_T_A0003_v3.md#contract) on \(W\) or \(G\).
These tests leave open the existence of the stated obstructions for torsion-free groups.

### Comparison with unrestricted resolvents

For a finite matrix \(A\in M_{m,d}(\mathbb CH)\), put \(a=A^*A\).
Here use the direct product \(H\times\langle x\rangle\times\langle y\rangle\), both cyclic generators central, and take \(0<s<(2+\|a\|)^{-1}\).
For
\[
     Z_A=E_x\left[(I-sy(I+xa+x^{-1}I))^{-1}\right]
\]
the same block of \(y\)-heights as in (3) has \(H\)-rank exactly
\[
                              d+N\operatorname{rk}_H A .             \tag{5}
\]
Thus even for trivial \(H\) a scalar group-ring resolvent can leave the regular closure after this expectation.
The special forms and hypotheses in (1) and (2) matter.

## Argument

### Passing from a cyclic height to a central variable

This step also applies to the direct product in (5).
For \(J=K\rtimes\langle y\rangle\) let \(\phi\) be the \(y\)-height.
Represent \(L^2(M_J)\) by the orthogonal sum of \(y^j L^2(M_K)\), \(j\in\mathbb Z\), as a right \(M_K\)-module.
For \(T\in M_d(M_J)\) write \(T=\sum_n y^n f_n\) in trace \(L^2\), with \(f_n\in M_d(M_K)\).
Write \(H_N(T)\) for its block from heights \(-N,\ldots,0\) to \(0,\ldots,N\).
We order the input positions as \(-i\) and the outputs as \(j\), with \(0\le i,j\le N\), and set every missing Fourier coefficient to zero.
Its entries are
\[
             H_N(T)_{ji}=y^i f_{i+j}y^{-i}.                         \tag{6}
\]
Indeed \(y^{i+j}f_{i+j}y^{-i}=y^j(y^i f_{i+j}y^{-i})\).
The \(K\)-rank of the block means the trace rank of this finite matrix over \(M_K\).

Adjoin a central infinite cyclic generator \(z\).
The inclusion into \(J\times\langle z\rangle\) followed by the group automorphism
\[
                        (g,z^k)\longmapsto(g,z^{k+\phi(g)})
\]
induces a trace-preserving embedding \(\iota\) on the von Neumann algebras and on affiliated operators.
It preserves supports and relative inverses by [subgroup inclusion](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) and unitary equivalence.
Thus \(\iota(\mathcal S_J)\) lies in the \(*\)-regular closure of \(M_J[z,z^{-1}]\) inside \(U_{J\times\langle z\rangle}\).
The \(n\)-th Fourier coefficient of \(\iota(T)\) in \(z\) is \(y^n f_n\), by trace \(L^2\) approximation.

We use two parts of the [Laurent argument](Yin_C_A0402_v1.md#necessity-from-a-system-with-auxiliary-variables).
First, if all entries of \(T\) belong to \(\mathcal S_J\), then
\[
                       \sup_N\operatorname{rk}_K H_N(T)<\infty .    \tag{7}
\]
In fact the central block of \(\iota(T)\) has entries \(y^{i+j}f_{i+j}\).
Multiplying on the left by the diagonal with entries \(y^{-j}\) and on the right by that with entries \(y^{-i}\) gives (6).
These transformations preserve \(J\)-rank, which on (6) agrees with \(K\)-rank.
For input heights \(-N,\ldots,0\), equation (6) of the cited argument, translated in the central variable, gives a closed input subspace of \(M_J\)-dimension at least \(d(N+1)-C\) whose outputs stay in that interval.
Here \(C\) is independent of \(N\), and the cited bound precedes the use of any orthogonality of coefficients.
Consequently the block to output heights \(1,\ldots,N\) has rank at most \(C\).
Adding the output at height zero costs at most \(d\), proving (7).

Second, if the initial supports of the \(y^n f_n\) are pairwise orthogonal and their final supports are pairwise orthogonal, the [first moment test](Yin_C_A0402_v1.md#first-moment-test) applied to \(\iota(T)\) at the central projection \(1\) gives the necessary bound
\[
                  \sum_n |n|\operatorname{rk}_J(y^n f_n)<\infty .    \tag{8}
\]
Both tests apply with \(J=G\) even if \(T\) is supported on \(W\).
In that case (6) is over \(M_B\) and the extra \(x\) coordinate leaves its rank unchanged.
Also \(\mathcal S_W\) maps into \(\mathcal S_G\) by the same preservation of relative inverses.

### First returns of a walk on the integers

Each of \(1-p+x^{\pm1}p\) acts by the unitary \(x^{\pm1}\) on \(p\) and by the identity on \(1-p\).
Hence \(c_p\) is unitary.
The projections \(p_j\) on distinct lamps commute and have product trace by [the lamp calculation](Yin_C_A0164_v1.md#independent-projections-at-the-lamps).
We use their joint spectral law as independent Bernoulli variables of parameter \(\theta\).
For a finite sum \(D\) of these commuting variables with integer coefficients, \(x^D\) denotes \(\sum_l x^l\mathbf1_{\{D=l\}}\).
Put
\[
 D_j=p_{2j+1}-p_{2j},\qquad S_n=\sum_{j=0}^{n-1}D_j,\quad S_0=0,
 \qquad q=\theta(1-\theta).
\]
The increments have probabilities \(q,1-2q,q\) at \(-1,0,1\).
Moving powers of \(y\) to the left gives
\[
 c_p=y^2x^{D_0},\qquad c_p^n=y^{2n}x^{S_n},\qquad
 X(c_p)=\sum_{n\ge0} r^n y^{2n} Q_n,\qquad
 Q_n=\mathbf1_{\{S_n=0\}} .                                         \tag{9}
\]
All operator series here converge in norm.

Let \(P_n\) be the projection of the event that the first positive return of \(S\) to zero is at time \(n\), and set
\[
                         F=\sum_{n\ge1} r^n y^{2n} P_n .
\]
Splitting at the first return gives, for \(n>0\),
\[
                  Q_n=\sum_{k=1}^n
                       (y^{-2k}Q_{n-k}y^{2k})P_k .
\]
The shifted factor uses precisely the increments after that return.
It follows that \(X(c_p)=1+X(c_p)F\), in the indicated order.
Since \(\|F\|\le r/(1-r)<1\), this proves \(F=1-X(c_p)^{-1}\).
This is the [bounded renewal identity](../ledger/Yin_L_A0017_v1.md#first-return-functions) for compression to \(x\)-height zero, with the factor \(r\) included in the first-return series.

The initial supports of the nonzero coefficients of \(F\) are \(P_n\) and are disjoint.
The final supports \(y^{2n}P_ny^{-2n}\) require the increments with indices \(-n,\ldots,-1\) to sum to zero and every nonempty proper prefix to have nonzero sum.
Under the zero total this is equivalent to every nonempty proper suffix having nonzero sum.
The events are disjoint for different \(n\), since a shorter zero sum would be a forbidden suffix of the longer one.

Write \(f_n=\tau_B(P_n)\).
Taking traces of the first-return decomposition factors each summand by independence.
For \(0\le t<1\) this gives
\[
 \begin{aligned}
 \left(1-\sum_{n\ge1} f_n t^n\right)^{-1}
   &=\sum_{n\ge0}\tau_B(Q_n)t^n\\
   &=[w^0]\frac{1}{1-(1-2q)t-qt(w+w^{-1})}\\
   &=\big[(1-t)(1-(1-4q)t)\big]^{-1/2}.                             \tag{10}
 \end{aligned}
\]
Here \([w^0]\) selects the constant coefficient.
For the last equality set \(h=1-(1-2q)t>2qt\).
Expanding gives \(h^{-1}\sum_{l\ge0}\binom{2l}l(qt/h)^{2l}=(h^2-4q^2t^2)^{-1/2}\).

When \(q>0\) the \(f_n\) sum to one by (10).
For every integer \(N\ge1\), using \(t=1-1/N\) and \(1-t^n\le\min(1,n/N)\), we obtain
\[
          \sum_{n\ge1}\min(N,n) f_n
              \ \ge\ N\sqrt{(1-t)(1-(1-4q)t)}
              \ \ge\ 2\sqrt{qN}.                                   \tag{11}
\]
If \(\sum_n\sqrt n f_n\) were finite, division of the left side by \(\sqrt N\) would give a limit of zero by dominated convergence.
Thus the moment of order \(1/2\) and in particular the first moment diverge.
The coefficient at height \(2n\) has rank \(f_n\), unaffected by the nonzero factor \(r^n\).
By (8), \(F\notin\mathcal S_G\), whence \(X(c_p)\notin\mathcal S_G\) by inverse closure.
For \(q=0\), faithfulness gives \(p=0\) or \(1\), so \(c_p=y^2\) and \(X(c_p)=(1-r y^2)^{-1}\).
This proves (1).

### Two orthogonal positive elements

Since \(ab=0\) and \(a,b\) are selfadjoint, \(ba=0\), so the two elements commute.
In their joint spectral law they are nonnegative and at most one is nonzero.
The corresponding pairs \((a_k,b_k)\) on different lamps commute and are independent for the product trace.
Indeed the trace factors on every finite direct product, including for spectral projections.
The norm of \(c_{a,b}\) is at most \(3\).
Writing \(g_k(w)=1+w a_k+w^{-1}b_k\), expansion and (6) give
\[
   H_N(X(c_{a,b}))_{ji}
       =r^{i+j}[w^0]
          \left(\prod_{k=-i}^{-1}g_k(w)\right)
          \left(\prod_{k=0}^{j-1}g_k(w)\right).                     \tag{12}
\]
Empty products equal one.
In fact the input at height \(-i\) uses the lamp indices \(-i,\ldots,j-1\) on the way to \(j\).
Remove the nonzero row and column factors \(r^j,r^i\).

Evaluate (12) in the joint spectrum of the finitely many lamps.
The trace rank is the expectation of the ordinary rank there.
Indeed the matrix entries lie in an abelian von Neumann algebra, where its range projection is computed pointwise by spectral calculus.
On the left interval \([-N,-1]\) let \(A_-,B_-\) count the sites where \(a_k,b_k\), respectively, are nonzero.
Define \(A_+,B_+\) on \([0,N-1]\) in the same way.
The left products as \(i\) varies span exactly the Laurent monomials of degrees \(-B_-,\ldots,A_-\).
Starting from \(1\), multiplying the current product by a new factor \(1+w a_k\) with \(a_k>0\) adds one highest degree with nonzero coefficient and all other terms in the previous span.
A factor \(1+w^{-1}b_k\) with \(b_k>0\) adds one lowest degree in the same way.
A factor \(1\) changes nothing.
This proves the assertion by induction and gives the corresponding interval \([-B_+,A_+]\) for the right products.

The constant-term pairing of the two spans has rank
\[
                    1+\min(A_-,B_+)+\min(B_-,A_+) .
\]
Indeed each monomial pairs only with its opposite, and replacing bases by spanning lists preserves the pairing rank.
For each minimum the two counts come from disjoint sets of lamps.
Their distributions are the indicated binomial laws in either order, proving (3).
The rescaled counts converge in \(L^1\) to their parameters because the variances after division by \(N\) are at most \(1/(4N)\).
The minimum is Lipschitz for the sum of the coordinate distances, giving the asserted slope.

If \(a,b\ne0\), the slope is strictly positive by faithfulness, contradicting (7) under membership.
If \(a=0\) or \(b=0\), each product has only nonpositive powers of \(x\) or only nonnegative powers, and the constant term is one.
Thus \(X(c_{a,b})=(1-r y)^{-1}\), proving (2).
In both tests the exceptional outputs belong to \(D_{\mathbb Q}(W)\).
The subgroup inclusions and \(D_{\mathbb Q}(J)\subseteq D_{\mathbb C}(J)\subseteq R_{\mathbb C}(J)\subseteq\mathcal S_J\) give all the claimed replacements.
Before expectation, the two expressions use the lamp inputs, group elements, rational scalars and one inverse of a bounded unit, so they have the stated membership.

### Consequences and limits

The group \(G\) is generated by a finite generating set in one lamp together with \(x,y\).
Torsion-freeness passes from \(H\) to \(B\) by finite support and then to \(W,G\) by projection to the cyclic quotients.
Amenability passes by finite products, directed unions and extensions by cyclic groups, as in the [wreath construction](Yin_C_A0248_v2.md#a-group-recording-a-set-of-lengths).

For fixed torsion-free \(H\), complex strong Atiyah is equivalent to \(D_{\mathbb C}(H)\) being a division ring by [Linnell and Lück, Theorem 2.3(3)](../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface).
In that case this adjoint-closed division ring is already \(*\)-regular and has only the projections \(0,1\).
Otherwise a nonzero element \(d\) of \(D_{\mathbb C}(H)\) without an inverse there is singular in \(U_H\) by division closure.
Its kernel projection \(1-d^{[-1]}d\) belongs to \(R_{\mathbb C}(H)\) and has trace strictly between zero and one by [affiliated rank calculus](../audits/literature/MSY23/Yin_U004.md#msy23-u004).
Thus (1), or (2) with the complementary pair, gives the fixed-group assertion.

Universal integrality also forces every projection from \(D_{\mathbb Q}(H)\) to be trivial.
If integrality fails anywhere, the [range theorem](Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities), part 2 for the singleton \(\{1/2\}\), supplies a finitely generated torsion-free group with a projection of that trace in its rational division closure.
Using that group for \(H\) contradicts the restricted test by (1).
The free extensions in the exact-projection part of that theorem provide no amenability conclusion.

For (4) the norm bounds follow from the \(\ell^1\)-bounds and \(ab=m^{-4}u^*(uv)v^*=0\).
Moreover \(a=0\) exactly for \(u=0\), and \(b=0\) exactly for \(v=0\).
Thus the domain assertion on the original group is exactly the membership assertion by (2).
The bound \(\|r c_{a,b}\|_1\le 3/8\) gives absolute summability of the resolvent and hence of its restriction to \(W\).
If two nonzero elements of \(\mathbb CH\) have zero product, [coefficient alternation](Yin_C_A0096_v1.md#decision-alternating-coefficients), part 1, gives such a pair with signed coefficients on a finite direct power.
The power preserves torsion-freeness, finite generation and amenability when required.
The [amenable equivalence](Yin_C_A0001_v2.md#decision-reviewed-complete-localization) identifies the domain assertion with matrix integrality on each amenable \(H\).
This explains the two different scopes of the signed test.
Finally the [finite-rank criterion](Yin_C_A0131_v1.md#decision-group-algebra-criterion) identifies solvability of the unrestricted equation with membership in \(R_{\mathbb C}(J)\) for either finitely generated \(J\).
An output outside this ring cannot be a counterexample to deletion of the local condition.

For comparison, take \(H=C_2=\langle h\rangle\) with \(p=(1+h)/2\).
Then \(c_p\in\mathbb QG\), \(\theta=1/2\) and \(\|c_p\|_1\le4\), so both the resolvent and its expectation are absolutely summable.
Taking \(H=\mathbb Z\) and the Fourier indicator of a semicircle instead gives the same return law for a torsion-free amenable group.
As in the [arc example](Yin_C_A0402_v1.md#examples-and-coefficient-restrictions), this lamp is outside \(R_{\mathbb C}(\mathbb Z)\), since the Laurent fraction field is \(*\)-regular and has no such projection.

### The two central variables

For (5) the resolvent series converges by the choice of \(s\).
After removing the nonzero factors \(s^{i+j}\), the \(ji\)-block is the spectral function of \(a\) given at \(\lambda\ge0\) by
\[
       [w^0]\,(1+w\lambda+w^{-1})^{i+j}
          =\int_0^{2\pi}(1+2\sqrt\lambda\cos t)^{i+j}
                              \,\frac{dt}{2\pi}.                    \tag{13}
\]
In each constant term the positive and negative powers occur equally often, so replacing both coefficients by \(\sqrt\lambda\) leaves it unchanged.
For \(\lambda>0\) the matrix is the Gram matrix of the first \(N+1\) powers starting at degree zero of a continuous function whose range is an interval of positive length.
These powers are linearly independent since a polynomial vanishing almost everywhere on these values vanishes by continuity on that interval.
At \(\lambda=0\) the matrix consists of ones and has rank one.
Integrating the two ranks against the unnormalized spectral measure of \(a\), of mass \(d\) and positive-spectrum mass \(\operatorname{rk}_H A\), proves (5).
For \(H\) trivial and \(A=[1]\), (7) therefore excludes membership even with arbitrary bounded \(x\)-coefficients.
In particular no unconditional preservation of regular closure under \(E_x\) can be used to settle the two tests.

### Provenance and source scope

This is a project deduction for Yin.
The [tree construction](Yin_C_A0402_v1.md#tree-tests) uses a free translation group and a separate central variable.
The present tests retain one cyclic shift and discard one central coordinate.
A strategy delegate proposed studying first returns to a column of planar contours for two independent walks with alternating signs.
The scalar unitary uses just one of these walks and records its cumulative displacement by powers of \(x\).
The second test uses the constant-term pairing instead of a return permutation.

The related source is Pete, [arXiv:math/0507457v5](../literature/pdf/Pet08--arxiv-v5.pdf), Theorem 1.1, equation (1.1), Section 2 and the first biased-coin model on reprint page 30.
That model has alternating biases in its two generating walks.
Pairing adjacent steps of one such walk and dividing by two gives the law in (9).
The source concerns planar contours, and we use no theorem on their diameters, finiteness or exponents.
The renewal relation follows the convention of Grünbaum and Velázquez, Definition 2.2 and Theorem 2.5 in [the bounded specialization](../ledger/Yin_L_A0017_v1.md#first-return-functions).
The elementary coefficient computations in (9)–(13) supply the return distribution and all ranks used here.

## Assessment history

### Decision cyclic-tests

| Field | Value |
| --- | --- |
| date | 2026-12-12T23:12 |
| status | open |
| reason | The two scalar tests, the finite-window ranks and their consequences await independent review, including the use of the first moment and auxiliary-system bounds. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both tests, the closure and group quantifiers, the exact ranks, the domain and integrality criteria and the finite-rank limitation. |
| argument | [Argument](#argument) | Cyclic embedding, (6)–(13), both directions of the tests, coefficient restrictions and comparisons. |
| dependency | [Central first moment](Yin_C_A0402_v1.md#first-moment-test) | Only necessity at the identity central projection in (8), for the bounded first-return series. |
| dependency | [Window estimate](Yin_C_A0402_v1.md#necessity-from-a-system-with-auxiliary-variables) | Equation (6) before the use of orthogonality, translated to the input interval in (7). |
| dependency | [Affiliated rank](../audits/literature/MSY23/Yin_U004.md#msy23-u004) | Rank invariance, supports and the affiliated invertibility criterion in the finite tracial algebra. |
| dependency | [Relative inverses](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions) | Generation of the regular closure by adjoining inverses between supports. |
| dependency | [Subgroup inclusion](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Preservation of trace and spectral supports for the lamps and the cyclic embedding. |
| dependency | [Independent lamps](Yin_C_A0164_v1.md#independent-projections-at-the-lamps) | Product trace of spectral projections in distinct lamp factors in (9) and (12). |
| dependency | [Division criterion](../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) | Linnell and Lück, Theorem 2.3(3) for complex integrality on the original torsion-free group. |
| dependency | [Projection range](Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) | Part 2 in the unrestricted class at trace one half, allowing a new group. |
| dependency | [Signed witnesses](Yin_C_A0096_v1.md#decision-alternating-coefficients) | Part 1 for the signed two-sided transfer of a zero product to a finite direct power. |
| dependency | [Amenable equivalence](Yin_C_A0001_v2.md#decision-reviewed-complete-localization) | Matrix integrality if and only if the complex group algebra is a domain on the given amenable group. |
| dependency | [Finite-rank criterion](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Solvability of the unrestricted equation is equivalent to membership in the complex regular closure. |

### Decision reviewed-cyclic-tests

| Field | Value |
| --- | --- |
| date | 2026-12-12T23:19 |
| status | proved |
| reason | Independent review confirms the first-return law, exact crossing ranks and the group tests. The small-scale probability bound noted in the source comparison is unused. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both tests, the closure and group quantifiers, the exact ranks, the domain and integrality criteria and the finite-rank limitation. |
| argument | [Argument](#argument) | Cyclic embedding, (6)–(13), both directions of the tests, coefficient restrictions and comparisons. |
| dependency | [Central first moment](Yin_C_A0402_v1.md#first-moment-test) | Only necessity at the identity central projection in (8), for the bounded first-return series. |
| dependency | [Window estimate](Yin_C_A0402_v1.md#necessity-from-a-system-with-auxiliary-variables) | Equation (6) before the use of orthogonality, translated to the input interval in (7). |
| dependency | [Affiliated rank](../audits/literature/MSY23/Yin_U004.md#msy23-u004) | Rank invariance, supports and the affiliated invertibility criterion in the finite tracial algebra. |
| dependency | [Relative inverses](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions) | Generation of the regular closure by adjoining inverses between supports. |
| dependency | [Subgroup inclusion](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Preservation of trace and spectral supports for the lamps and the cyclic embedding. |
| dependency | [Independent lamps](Yin_C_A0164_v1.md#independent-projections-at-the-lamps) | Product trace of spectral projections in distinct lamp factors in (9) and (12). |
| dependency | [Division criterion](../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) | Linnell and Lück, Theorem 2.3(3) for complex integrality on the original torsion-free group. |
| dependency | [Projection range](Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) | Part 2 in the unrestricted class at trace one half, allowing a new group. |
| dependency | [Signed witnesses](Yin_C_A0096_v1.md#decision-alternating-coefficients) | Part 1 for the signed two-sided transfer of a zero product to a finite direct power. |
| dependency | [Amenable equivalence](Yin_C_A0001_v2.md#decision-reviewed-complete-localization) | Matrix integrality if and only if the complex group algebra is a domain on the given amenable group. |
| dependency | [Finite-rank criterion](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Solvability of the unrestricted equation is equivalent to membership in the complex regular closure. |
| review | [Whole independent finding](../audits/reviews/Yin_R_A0345_v1.md#cyclic-tests) | Both scalar tests and all consequences, including the precise use of the first moment theorem and the separate support and coefficient restrictions. |

## Current assessment

[Selected decision](#decision-reviewed-cyclic-tests)
