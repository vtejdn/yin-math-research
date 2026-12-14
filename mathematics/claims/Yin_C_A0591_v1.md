---
author: Yin
---

# Determinant bounds on direct powers imply stable finiteness in positive characteristic

A delegated researcher for Yin developed this project deduction on 14 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract), [A0001](../tasks/Yin_T_A0001_v1.md#contract), [S25](../strategies/Yin_S_A0025.md#comparing-the-two-evaluations) and [S13](../strategies/Yin_S_A0013.md#route).
The main agent proposed testing the kernel in [C587](Yin_C_A0587_v1.md#two-evaluations-of-an-inverse) on direct powers and supplied the expansion that recovers the augmentation below.
The argument uses a weakly invertible matrix in the [kernel test of C469](Yin_C_A0469_v1.md#an-integral-test-confined-to-a-kernel).
We can then use differences of group elements of infinite relative order without needing their conjugates to commute.
For the remaining factors we use augmentation ideals and the injectivity criterion for locally \(p\)-indicable groups.

## Statement

Let \(G\) be any discrete group and \(p\) a prime.
Use left convolution, the regular trace summed on matrix diagonals, affiliated algebra \(U_G\), regular rank and nullity \(\nu_G\).
Write \(\mathcal P_G\) for the [logarithmic determinant omitting zero](../tasks/Yin_T_A0006_v2.md#contract) and \(D(G)\) for its nonnegativity on every integral square group-ring matrix.
A weak isomorphism here is an injective square matrix with dense range.
For square matrices injectivity already gives dense range by finiteness.

**If \(D(G^m)\) holds for every \(m\ge1\), then \(kG\) is stably finite for every field \(k\) of positive characteristic.**
Thus \(XY=I_n\) implies \(YX=I_n\) in all matrix sizes.
In fact if \(XY=I_n\ne YX\) over \(kG\) and \(s\) is the largest support size of an entry of \(I_n-YX\), then
\[
             D(G^{b(s)})\ \text{fails},\qquad
             b(s)=\max\{1,\lfloor s^2/4\rfloor\}.                         \tag{1}
\]
The support counts the nonzero collected coefficients.

### A bound for one group

Assume \(D(G)\).
For a square integral group-ring matrix \(T\) and a weak isomorphism \(H\) of the same size over \(\mathbb ZG\),
\[
                  T\equiv H\pmod p
       \quad\Longrightarrow\quad
                  \nu_G(T)\log p\le\mathcal P_G(H).                      \tag{2}
\]
Use the [completion and evaluation of C587](Yin_C_A0587_v1.md#two-evaluations-of-an-inverse).
Specifically let \(R_p(G)\) be the subring of \(\mathcal B_p(G)=\varprojlim_a(\mathbb Z/p^a\mathbb Z)G\) of the values
\[
                   x=B A^{-1} C
\]
for integral group-ring matrices with \(A\) square invertible modulo \(p\), \(B\) a row and \(C\) a column.
Let \(\theta_G:R_p(G)\longrightarrow U_G\) be evaluation of the same expressions in the affiliated algebra.
Put
\[
          I_p(G)=\{\bar x:x\in\ker\theta_G\}\ \subseteq\ \mathbb F_pG,
\]
where a bar denotes reduction modulo \(p\).

For any \(n\)-square \(X\) over \(R_p(G)\) and weak isomorphism \(H\) over \(\mathbb ZG\) of the same size we have
\[
          \bar X-\bar H\in M_n(I_p(G))
          \quad\Longrightarrow\quad
          \nu_G(\theta_G X)\log p\le\mathcal P_G(H).                     \tag{3}
\]
In particular \(I_p(G)\) cannot contain \(1-g\) for an element \(g\) of infinite order.
These bounds require only \(D(G)\).

### Residues and the evaluation map

**Definition.**
A group is locally \(p\)-indicable if each of its nontrivial finitely generated subgroups maps onto the cyclic group of order \(p\).
We use the mod-\(p\) convention in the [injectivity criterion below](#injectivity-over-a-locally-p-indicable-subgroup).
Write \(N_p(G)\) for the largest normal torsion subgroup of \(G\) that is locally \(p\)-indicable.
We verify existence below.
All its elements have \(p\)-power order.
Let \(S\) be the [sofic radical](Yin_C_A0580_v1.md#statement), the intersection of kernels of homomorphisms from \(G\) to sofic groups.

Take \(0\ne f\in I_p(G)\) with support of size \(s\).
Then
\[
   D(G^{m(s)})\quad\Longrightarrow\quad
        f\ \text{has zero image in }\ \mathbb F_p[G/(N_p(G)\cap S)],
           \qquad m(s)=\max\{s,\lfloor s^2/4\rfloor\}.                 \tag{4}
\]
In particular each sum of coefficients in one coset of \(N_p(G)\cap S\) must vanish.
For the image in \(\mathbb F_p[G/N_p(G)]\) alone, \(D(G^{b(s)})\) suffices when \(f\) has augmentation zero.

Under \(D(G^m)\) for all \(m\), no matrix over \(I_p(G)\) or over \(\ker\theta_G\) can be a nonzero idempotent.
If \(N_p(G)\cap S\) is trivial, then \(\theta_G\) is **injective** and [C582 (3)](Yin_C_A0582_v1.md#the-two-conditions-used-for-modular-reduction) holds at \(p\).
This applies in particular if \(G\) has no element of order \(p\).
For a torsion-free \(G\) it gives the coefficient and congruence conclusions of [C582 (5)](Yin_C_A0582_v1.md#the-two-conditions-used-for-modular-reduction) for all moduli.

For a quantitative assertion take \(x\in R_p(G)\) with \(f=\bar x\ne0\) of support size \(s\).
If one support element \(t\) has \(t^{-1}g\) of infinite order for every other support element \(g\), then
\[
                 D(G^s)\quad\Longrightarrow\quad
                      \operatorname{rk}_G(\theta_G x)\ge 2^{1-s}.       \tag{5}
\]
This gives the same lower bound for the excess over the pivot size in the bordered test.
For \(s=2\) under this order assumption, \(D(G)\) alone already implies full rank.

The argument leaves open general injectivity when \(N_p(G)\cap S\) is nontrivial and stable finiteness under \(D(G)\) alone.
A failure in (1) means that some logarithmic determinant is negative.
It need not be \(-\infty\).

## Argument

### An integral matrix for powers of a fraction

Assume \(D(G)\) and write \(T=H-pQ\) as in (2), with matrices of size \(k\).
Let \(Y=T^*T\), \(E=\ker T\), \(e\) its projection and \(F=E^\perp\).
Put \(K=H^{-1}Q\) in the affiliated algebra.
Then \(K e=p^{-1}e\), by left multiplication of \(He=pQe\) by the affiliated inverse.
In particular \(K^j e=p^{-j}e\) for every \(j\ge1\).

Let \(H_j\) be the \(j\)-by-\(j\) lower bidiagonal block matrix with diagonal \(H\) and subdiagonal \(-Q\).
Put \(L=(0,\ldots,0,I_k)\), \(R=(Q,0,\ldots,0)^{\mathsf t}\) in block notation, and
\[
              W_j=\begin{pmatrix}
                      Y&L&0\\
                      0&H_j&R\\
                      0&0&Y
                    \end{pmatrix}.
\]
Successive solution of the \(j\) equations gives \(LH_j^{-1}R=K^j\).
We claim the exact formula
\[
         \mathcal P_G(W_j)=2\mathcal P_G(Y)+j\mathcal P_G(H)
                                   -j\nu_G(T)\log p.                    \tag{6}
\]

Here are the support and determinant details.
Use the [logarithmic ring and multiplicativity of HS07](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms), with the sum trace in each size.
Both \(H^{-1}\) and the inverse of \(Y|_F\) have integrable positive logarithm, since \(D(G)\) gives finite omitted-zero logarithms for the bounded matrices \(H,Y\).
In particular \(H_j\) is a unit of that ring, with logarithmic determinant \(j\mathcal P_G(H)\) by triangular elimination.
Each shear in this ring has determinant one, since a diagonal sign change conjugates it to its inverse and multiplicativity applies to both.
Use the same argument on corners, rescaling normalized logarithms to inherited traces.
A zero corner is omitted.

The first input copy of \(E\) is killed by \(W_j\), and the last output lies in \(F\).
Delete that input and the last output copy of \(E\).
The remaining map is square after identifying its domain and target by the permutation moving the remaining copy of \(E\) from last to first and keeping all other summands.
Such identifications are isometries of the summands and preserve their traces.
Eliminate the middle block \(H_j\) on this map.
The row shear subtracts \(LH_j^{-1}\) times the middle output from the first, and the column shear removes the remaining \(R\) using \(H_j^{-1}R\).
These operations are in the logarithmic ring on the indicated domain and target, with no restriction of \(L\) or \(R\) needed on the deleted summands.
Besides \(H_j\), the resulting map has input and output order \(F,E,F\) and matrix
\[
                 \begin{pmatrix}
                    Y|_F&0&-(1-e)K^j|_F\\
                    0&-p^{-j}I_E&-eK^j|_F\\
                    0&0&Y|_F
                 \end{pmatrix}.
\]
The vanishing in the top middle follows from \(K^j e=p^{-j}e\).
All three diagonal blocks are units in their logarithmic corners.
Thus the remaining map is a unit, so precisely the omitted kernel and cokernel were deleted.
Triangular elimination and the scalar logarithm on \(E\) give (6).
The original \(W_j\) is integral.
Divide its nonnegative logarithm by \(j\) and let \(j\) grow to prove (2).

### Residues of analytic zeroes

By [C587](Yin_C_A0587_v1.md#rational-operations-and-powers-of-a-prime), \(\theta_G\) is a homomorphism, and reduction of \(R_p(G)\) is onto \(\mathbb F_pG\) because it contains \(\mathbb ZG\).
Hence \(I_p(G)\) is a two-sided ideal.
For any injection \(G\to J\) with \(D(J)\), the induced map of group algebras sends \(I_p(G)\) into \(I_p(J)\).
Indeed the integral expressions use the same inverses on the subgroup by [affiliated inclusion](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients).
The completion map preserves these inverses as well.
Such inclusions preserve ranks, spectral measures and logarithms, so a bound on a power also gives the bounds on all smaller positive powers.

To prove (3), first subtract from \(X\) a matrix over \(\ker\theta_G\) with residue \(\bar X-\bar H\).
The resulting matrix has the same analytic value and can be written \(BA^{-1}C\) with \(\bar A=I_d\) by [normalization in C587](Yin_C_A0587_v1.md#rational-operations-and-powers-of-a-prime).
Use one diagonal pivot block for each entry, putting its row and column in the appropriate output row and input column and inserting zeros elsewhere.
Thus \(\bar B\bar C=\bar H\).
The integral matrix
\[
             \begin{pmatrix} A&C\\-B&0\end{pmatrix}
\]
has nullity \(\nu_G(\theta_G X)\) by elimination with the affiliated inverse of \(A\).
Multiplying on the left by the lower shear with entry \(B\), then on the right by the upper shear with entry \(-C\), gives an integral matrix with the same nullity and reduction \(\operatorname{diag}(I_d,\bar H)\).
Apply (2) with the lift \(\operatorname{diag}(I_d,H)\).
This proves (3).

For \(g\) of infinite order, \(1-g\) is a weak isomorphism with logarithmic determinant zero, by the [circle integral in C434](Yin_C_A0434_v1.md#infinite-cyclic-coordinates-and-a-weak-isomorphism).
Use (3) with \(X=0\) to exclude \(1-g\) from \(I_p(G)\).
More generally any element of \(R_p(G)\) with the same residue as a weak isomorphism of logarithmic determinant zero has full analytic rank.
If \(f\) has two terms at infinite relative order, translate and rescale by an integer prime to \(p\) to get residue \(1-a g\) for \(a\in\mathbb F_p^\times\).
Multiply on the right by a lift of \(\sum_{j=0}^{p-2}(a g)^j\).
The new residue is \(1-g^{p-1}\), since \(a^{p-1}=1\).
Full rank of the product forces full rank of \(\theta_G x\).

### Products of differences in separate coordinates

A subgroup of a locally \(p\)-indicable group has the same property.
In an extension with locally \(p\)-indicable kernel and quotient, a nontrivial finitely generated subgroup either has nontrivial image, which maps onto the cyclic group of order \(p\), or lies in the kernel.
Torsion groups also pass through extensions, since some positive power of each element lies in the kernel.
It follows by taking successive products of normal subgroups, and then the directed union of finite products, that \(N=N_p(G)\) exists.
A cyclic subgroup of prime order different from \(p\) is excluded, giving the assertion on element orders.

Let \(r\ge1\), write \(u^{(i)}\) for \(u\) in coordinate \(i\) of \(G^r\), and take \(a_i,b_i\in G\) with \(a_i^{-1}b_i\notin N\) for \(1\le i\le r\).
We also allow an auxiliary group \(J\) and a nonzero projection \(P\in\mathbb Q J\) with denominators prime to \(p\).
The trivial auxiliary choice is \(J=\{1\}, P=1\).
We show that for \(L=G^r\times J\),
\[
               D(L)\quad\Longrightarrow\quad
         \bar P\prod_{i=1}^r(a_i^{(i)}-b_i^{(i)})\notin I_p(L).         \tag{7}
\]
The same conclusion holds for the empty product when the ambient group is \(J\), or with extra unused coordinates.

Suppose the product belongs to the ideal.
After left translation its factors are \(1-u_i^{(i)}\) for \(u_i=a_i^{-1}b_i\).
In each coordinate the two-sided ideal generated by \(1-u_i\) contains \(1-v\) for all \(v\) in its normal closure \(K_i\) in \(G\).
This follows from conjugation and the identities \(1-vw=(1-v)+v(1-w)\) and \(1-v^{-1}=-v^{-1}(1-v)\).
Thus we may replace each factor independently by any such difference, taking sums of two-sided multiples in that coordinate alone.
The other coordinates commute with those multipliers.

Since \(K_i\) is normal and contains \(u_i\notin N\), either \(K_i\) contains an element \(v_i\) of infinite order or it contains a nontrivial finitely generated subgroup \(B_i\) with no quotient of order \(p\).
Choose the first option whenever available and put
\[
                   h=\prod_{\text{first option }i}(1-v_i^{(i)}).
\]
This is an integral weak isomorphism with logarithmic determinant zero by the circle integral and multiplicativity, including \(h=1\) for the empty product.
For the remaining coordinates let \(\mathfrak a_i\) be the augmentation ideal of \(\mathbb Z B_i\), the kernel of the sum of coefficients.
We have obtained
\[
                    \bar P\,\bar h\prod_{\text{remaining }i}\bar z_i^{(i)}
                          \in I_p(L) \qquad(z_i\in\mathfrak a_i),        \tag{8}
\]
since every \(z_i\) is an integral sum of such differences.

Fix a finite generating set of nonidentity elements in each \(B_i\) and let \(y_i\) be the column listing \(1-b\) for those generators.
These entries generate \(\mathfrak a_i\) as a left ideal by the two product identities above.
We have
\[
          y_i=(M_i+pT_i)y_i,\qquad
             M_i\in M_{d_i}(\mathfrak a_i),\quad
             T_i\in M_{d_i}(\mathbb Z B_i),\qquad d_i=\operatorname{size}(y_i).
                                                                         \tag{9}
\]
Indeed \(b\mapsto 1-b\) modulo \(\mathfrak a_i^2+p\mathfrak a_i\) is an additive homomorphism onto this elementary abelian group, by the product identity.
A nonzero image would have a quotient of order \(p\), so \(\mathfrak a_i=\mathfrak a_i^2+p\mathfrak a_i\).
Expanding the second factor of each product in \(\mathfrak a_i^2\) in the chosen left generators gives (9).
This is the needed direction of the [augmentation calculation of Milne, II, Lemma 2.6, pp. 76–77](../literature/pdf/Mil96--v4.03.pdf#page=85).
It gives an exact integral equation without assuming that arbitrary modular idempotents lift to integral ones.

Take the tensor product of the columns \(y_i\) and of the matrices \(M_i+pT_i\) in (9) over the remaining coordinates, writing them as \(y\) and \(V\) in the product group.
The empty tensor products are the scalar one.
Then \(Vy=y\), and \(y\ne0\) since any tuple of the nonidentity generators gives a nonzero product of differences on independent coordinates.
Choose a positive integer \(c\equiv1\bmod p\) clearing the denominators of \(P\), by multiplying a common denominator prime to \(p\) by an inverse modulo \(p\).
Set \(P_0=cP\), so \(P_0^2=cP_0\).
If \(d\) is the length of \(y\), put
\[
                 T=h(c I_d-P_0V).
\]
This matrix kills the nonzero integral column \(P_0y\), since the auxiliary coordinate commutes with the others.
Hence its regular kernel contains the nonzero vector obtained by applying that column to the identity basis vector.
But \(\bar T-\bar h I_d\) has all entries in \(I_p(L)\) by (8) and the tensor formula for \(\bar V\).
This contradicts (3) with \(H=h I_d\).
The argument includes \(r=0\), taking \(h=y=V=1\).
This proves (7).

### Interpolation on the support

Take \(J,P\) as in (7).
Write \(f=\sum_{t\in F}c_t t\) in \(\mathbb F_pG\) with all \(c_t\ne0\) and \(s=|F|\ge1\).
Suppose \(\bar P f\in I_p(G\times J)\) and \(D(G^{m(s)}\times J)\).
For \(1\le r\le m(s)\) and any nonempty subset \(U\subseteq\{1,\ldots,r\}\), we have
\[
           \bar P\sum_{t\in F} c_t\prod_{i\in U}t^{(i)}
                          \in I_p(G^r\times J),                          \tag{10}
\]
by the diagonal embedding on the indicated coordinates, keeping \(J\) unchanged.

First enumerate \(F=\{t_1,\ldots,t_s\}\).
In \(\mathbb F_p[G^s\times J]\) expand
\[
                 \bar P\sum_{t\in F} c_t
                               \prod_{i=1}^s(t^{(i)}-t_i^{(i)})=0 .
\]
Each summand in \(t\) vanishes by a zero factor.
Every term in the expansion using a nonempty set of the variable coordinates belongs to the ideal by (10), after multiplication by the fixed remaining factors.
Hence \((-1)^s(\sum c_t)\bar P\prod_i t_i^{(i)}\) belongs as well.
The product of group elements is a unit.
By the empty-product case of (7), \(\sum c_t=0\).
Thus (10) holds also for the empty set.
If this augmentation equality is already known, this step can be skipped and \(b(s)\) replaces \(m(s)\).

Now let \(A\) be the intersection of \(F\) with a single coset of \(N\) and \(B=F\setminus A\).
Assume both are nonempty, since the cases \(A=\varnothing,F\) are settled.
Use \(r=|A||B|\le\lfloor s^2/4\rfloor\) coordinates indexed by pairs \((a,b)\in A\times B\).
Define
\[
     Z_a(t)=\prod_{b\in B}\big(t^{(a,b)}-b^{(a,b)}\big),\qquad h_a=Z_a(a),
       \qquad
     Z(t)=\prod_{a\in A} h_a-\prod_{a\in A}\big(h_a-Z_a(t)\big).
\]
For \(t\in B\) all \(Z_a(t)\) vanish.
For \(t\in A\) the second product in \(Z(t)\) has a zero factor.
Each monomial of the expansion uses each variable coordinate at most once.
Indeed in each row \(a\) it uses either the fixed \(h_a\) or the expansion of \(Z_a(t)\), with a single choice in each distinct coordinate.
By (10), including its empty-set case,
\[
           \bar P\sum_{t\in F}c_t Z(t)
                =\Big(\sum_{a\in A}c_a\Big)\bar P
                          \prod_{(a,b)\in A\times B}(a^{(a,b)}-b^{(a,b)})
                \in I_p(G^r\times J).
\]
All \(a^{-1}b\) are outside \(N\).
By (7) the sum of coefficients on \(A\) vanishes.
This proves the assertion for \(G/N\) with \(J\) trivial, including the smaller power for augmentation zero.

### Intersecting with the sofic radical

Assume \(D(G^{m(s)})\) and \(f\in I_p(G)\) as in (4).
Fix a coset of \(N\cap S\) meeting the support.
Left translate \(f\) by the inverse of an element there so that this coset becomes \(N\cap S\).
Choose a homomorphism \(\pi:G\to Q\) to a sofic group with
\[
                         F\cap\ker\pi=F\cap S .
\]
It suffices to take the product of one separating homomorphism for each \(t\in F\setminus S\), using the trivial group for an empty list.
Finite products of sofic groups are sofic by products of their finite permutation models.

For \(l\ge2\) prime to \(p\) put \(J=(\mathbb Z/l\mathbb Z)\wr Q\), with left translation on the sites.
This is sofic by the [finite permutation construction of C587](Yin_C_A0587_v1.md#finite-cyclic-coordinates), so \(D(G^{m(s)}\times J)\) by the [product argument of C559](Yin_C_A0559_v1.md#polynomial-tests-for-the-two-assertions).
For \(v\in Q\) let \(e_v\) average the lamp subgroup at \(v\).
With \(1_Q\) the identity of \(Q\), take
\[
                    P=e_{1_Q}\prod_{v\in\pi(F)\setminus\{1_Q\}}(1-e_v).
\]
It is a projection with denominators prime to \(p\).
It is nonzero since the factors are nonzero and involve distinct coordinates of the base.
For \(t\in F\setminus\ker\pi\), the conjugate of \(P\) by \(\pi(t)\) has factor \(e_{\pi(t)}\), so \(P\pi(t)P=0\).
For \(t\in\ker\pi\) this product equals \(P\).
Embed \(G\) into \(G\times J\) by \(t\mapsto(t,\pi(t))\).
Multiplying the embedded residue by \(\bar P\) on both sides gives
\[
                      \bar P\sum_{t\in F\cap S}c_t t\in I_p(G\times J).
\]
The support of this new sum in \(G\) has at most \(s\) elements.
Apply the preceding interpolation with this \(J,P\) to the coset \(N\), using monotonicity of \(m(s)\).
The resulting equality is the required vanishing on \(N\cap S\).
This proves (4).

### Quantitative rank and injectivity

For (5) translate and rescale to put the chosen term at the identity with coefficient one, preserving analytic rank.
Enumerate the other terms as \(g_1,\ldots,g_{s-1}\).
In \(G^s\) use coordinates \(0,\ldots,s-1\).
For each \(U\subseteq\{1,\ldots,s-1\}\) embed \(G\) diagonally on \(\{0\}\cup U\), extending the embedding to the rational expressions by \(\iota_U\).
Form
\[
        z=\sum_U\left(\prod_{\substack{1\le i\le s-1\\ i\notin U}}
                                   (-g_i^{(i)})\right)\iota_U(x).
\]
All maps are injective on the group, even when \(U\) is empty.
The contribution of a label \(t\) to the residue, apart from its scalar coefficient, is
\[
                          t^{(0)}\prod_{i=1}^{s-1}(t^{(i)}-g_i^{(i)}).
\]
Thus \(\bar z\) is the reduction of \(\prod_i(1-g_i^{(i)})\), a weak isomorphism of logarithmic determinant zero.
By (3) the analytic value of \(z\) has rank one.
Each summand has rank \(\operatorname{rk}_G(\theta_G x)\), giving (5) by subadditivity.
For \(s=1\) the empty product equals one.

Under the hypotheses of (4) for all powers and \(N\cap S=\{1\}\), we have \(I_p(G)=0\).
A nonzero \(x\in\ker\theta_G\) would yield a nonzero residue in this ideal after dividing by its largest common power of \(p\).
Indeed the coefficients have a finite minimum valuation and the division step preserves the rational expressions and analytic zero by [C587 (6)](Yin_C_A0587_v1.md#rational-operations-and-powers-of-a-prime).
This proves injectivity.
For \(A\equiv I\bmod p\) and \(BC\not\equiv0\bmod p\), the residue of \(BA^{-1}C\) is \(\bar B\bar C\).
The bordered rank equals \(\operatorname{size}(A)+\operatorname{rk}_G(\theta_G x)\) by [C587](Yin_C_A0587_v1.md#the-bordered-test-and-stable-finiteness), proving the assertions for [C582 (3)](Yin_C_A0582_v1.md#the-two-conditions-used-for-modular-reduction).
For a torsion-free \(G\) apply this at every prime divisor of the modulus, together with the rationality conclusion of [C582](Yin_C_A0582_v1.md#decision-reviewed-rank-closure-coefficients) under \(D(G)\), to obtain the stated finite-support comparison.

### Injectivity over a locally p-indicable subgroup

We spell out the algebraic injectivity result needed for idempotents.
It is the free-module case of the mod-\(p\) criterion attributed to Howie and Schneebeli in [Cochran–Harvey, Proposition 4.11 and its following remark, p. 689](../literature/pdf/CH08.pdf#page=13).
There the proposition itself concerns finite \(p\)-groups and the remark identifies the general class.
A search on 14 December 2026 UTC for Strebel's class and local \(p\)-indicability led to that passage and to [Howie–Schneebeli, publisher's abstract](https://doi.org/10.1007/BF01166075), which announces the corresponding equivalence.
The original proof was not inspected.
These sources give attribution, and we give a direct finite-support proof for the precise use here.

Let \(N_0\) be locally \(p\)-indicable and \(k=\mathbb F_p\).
For a matrix \(A\) over \(kN_0\), if the augmentation matrix is injective on columns over \(k\), then \(A\) is injective on columns over \(kN_0\).
Suppose \(Ay=0\) with \(y\ne0\).
Discard zero components and their columns, retaining augmented injectivity.
Left translate each component \(y_i\) so its support contains the identity, multiplying the corresponding column of \(A\) on the right by the inverse translation.
Use the nonnegative integer
\[
                             \sum_i (|\operatorname{supp}y_i|-1)
\]
for descent.
If it is zero, the now scalar vector contradicts augmented injectivity.

Otherwise the supports generate a nontrivial finitely generated subgroup \(B\le N_0\).
Split each row of \(A\) according to left cosets \(uB\), removing the representative \(u\) on the left in each new row.
Only finitely many rows occur.
Since the \(y_i\) lie over \(B\), each new row kills \(y\), and summing their augmentations recovers each old augmented row.
The new matrix over \(kB\) therefore still has injective augmentation.

Choose a surjection \(B\to C_p\) with kernel \(B_0\).
Over \(kC_p\) the image of the new matrix is left invertible.
Indeed a scalar left inverse of its augmentation gives a product differing from the identity by entries in the augmentation ideal of \(kC_p\).
That ideal is generated by \(u-1\) for a generator \(u\) of \(C_p\) and its \(p\)-th power is zero, so a finite geometric sum corrects the left inverse.
Now write the input and output copies of \(kB\) as free right \(kB_0\)-modules on representatives of the \(p\) left cosets.
In these bases the matrix has injective augmentation over \(B_0\), since that augmentation is exactly the \(k\)-linear map just obtained on copies of \(kC_p\).
The components of the new kernel vector partition the old supports, preserving the total support size.
At least one component splits into two or more nonzero parts, since the normalized supports contain the identity and together generate \(B\).
After dropping zero components the descent integer has decreased.
The new group \(B_0\) remains locally \(p\)-indicable.
This proves the assertion by finite descent.

If \(N_0\lhd G\), a matrix over \(kG\) inducing an injective map on columns over \(k[G/N_0]\) is likewise injective over \(kG\).
Use the same right-module bases for the cosets \(uN_0\).
A putative finite kernel vector involves finitely many input basis vectors and their matrix columns involve only finitely many output basis vectors.
Restrict to these inputs and all those outputs.
Augmenting the \(kN_0\) coefficients gives the corresponding restriction of the injective quotient map.
The preceding assertion excludes that kernel vector.
In particular an idempotent matrix whose image in \(k[G/N_0]\) is zero must vanish, by applying this to its complement.

### Idempotents and one-sided inverses

Under the bounds on all powers, (4) implies that every matrix over \(I_p(G)\) vanishes after passing to \(\mathbb F_p[G/N]\).
Since \(N=N_p(G)\) is locally \(p\)-indicable, such a matrix cannot be a nonzero idempotent.
For an idempotent over \(\ker\theta_G\) this gives reduction zero.
Squaring repeatedly shows divisibility by arbitrarily high powers of \(p\) in the completion, hence vanishing.

To see the finite power in (1), first take a failure over \(\mathbb F_p\), and write \(E=I_n-YX\).
Each entry of \(E\) has augmentation zero since square matrices over \(\mathbb F_p\) are directly finite.
Assume \(D(G^{b(s)})\), hence \(D(G)\).
Choose integral lifts \(X_0,Y_0\) and put \(A=X_0Y_0\equiv I_n\bmod p\).
Then \(A\) is invertible in the completion and in \(U_G\) by [C587](Yin_C_A0587_v1.md#rational-operations-and-powers-of-a-prime).
In the affiliated matrix algebra \(Y_0 A^{-1}X_0=I_n\) by finiteness, since \(X_0(Y_0 A^{-1})=I_n\).
Consequently \(E\) is the residue of a matrix over \(\ker\theta_G\), using \(I_n-Y_0 A^{-1}X_0\) in the completion.
Apply the augmentation-zero version of (4) to each nonzero entry.
The idempotent \(E\) vanishes in \(\mathbb F_p[G/N]\), so it is zero by the preceding injectivity argument.
This contradiction proves (1).

For an arbitrary field of characteristic \(p\) use the [specialization of C587](Yin_C_A0587_v1.md#the-bordered-test-and-stable-finiteness).
Impose the collected equations for \(XY=I_n\) and also for all coefficients of \(I_n-YX\) originally zero on the finite list of possible product labels and the identity.
Use an extra variable to invert one specified nonzero coefficient of that defect.
The system has a solution in a finite extension of \(\mathbb F_p\) by the finite-type field argument there.
Its defect is still nonzero and the support of each entry can only shrink.
The representation of this finite extension by scalar multiplication matrices over \(\mathbb F_p\) preserves the failure and introduces no new group labels in any entry of a block.
Thus the prime field case with the same upper bound \(s\) proves (1).

## Current assessment

[Selected decision](#decision-initial)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-14T09:55 |
| status | open |
| reason | The integral matrix for powers of a fraction, residue comparison, finite-power interpolation and stable finiteness argument await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Bounds (1)–(5), the two idempotent assertions, evaluation injectivity and the finite-support comparison in the stated cases. |
| argument | [Argument](#argument) | Whole proof including (6)–(10), the sofic projection, finite-support descent and field specialization. |
| dependency | [C587](Yin_C_A0587_v1.md#decision-reviewed-completed-ring-evaluations) | The evaluation map, normalization, division by a prime, finite cyclic wreath products of sofic groups, bordered rank and finite-type specialization. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Ring operations, inverses with integrable positive logarithm and multiplicativity for the compressed matrix in (6). |
| dependency | [C373 v3](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Affiliated embeddings under injective group maps and preservation of ranks and spectral measures. |
| dependency | [C434](Yin_C_A0434_v1.md#infinite-cyclic-coordinates-and-a-weak-isomorphism) | The circle logarithm for an infinite-order difference, independently of the conditional constructions there. |
| dependency | [C559](Yin_C_A0559_v1.md#polynomial-tests-for-the-two-assertions) | Passage of the determinant bound to a direct product with a sofic group. |
| dependency | [C582](Yin_C_A0582_v1.md#decision-reviewed-rank-closure-coefficients) | Finite-support rationality and the comparison at composite moduli from the bordered tests. |
| support | [C469](Yin_C_A0469_v1.md#an-integral-test-confined-to-a-kernel) | Integral off-diagonal power test generalized in (6). |
| support | [C580](Yin_C_A0580_v1.md#statement) | Convention for the sofic radical. |
| support | [Milne](../literature/pdf/Mil96--v4.03.pdf#page=85) | Chapter II, Lemma 2.6, for the augmentation calculation proved directly in (9). |
| support | [Cochran–Harvey](../literature/pdf/CH08.pdf#page=13) | Proposition 4.11 and the following remark on p. 689 give attribution for the algebraic injectivity step proved here. |
