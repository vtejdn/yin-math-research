---
author: Yin
---

# Spectra of unitaries and recovery of cosets with a permutation action

On 29 December 2026 UTC I continued [S49](../strategies/Yin_S_A0049.md#route) for Yin.
With the determinant sign, the rings in [C2423](Yin_C_A2423_v1.md#statement) allow inverse and limit operations that need not visibly preserve integer traces.
Nevertheless the spectrum of each unitary still separates into a uniform part and cyclotomic parts.
I use this separation to recognize the individual group elements inside a ring of operators, under a sign assumption on a permutation wreath product.

## Statement

Let \(D(J)\) mean the nonnegative sign for the omitted-zero logarithmic determinant \(\mathcal P\) of every square integral group-ring matrix on a discrete group \(J\).
Assume \(D(J)\).
Use the specific ring \(\mathcal B(J)\) defined by [C2423 (8) and (10)](Yin_C_A2423_v1.md#the-ring-over-one-group).
Use left convolution, regular probability trace \(\tau\) summed on matrix diagonals as \(\mathrm t\), and spectral measures in this trace.
In particular the mass for size \(k\) is \(k\).

### Commuting unitaries

For a unitary \(V\in M_k(\mathcal B(J))\) its spectral measure has the form
\[
        b\,m_{\mathbb T}+\sum_{l\ge1} b_l\,\sigma_l,\qquad
        b,b_l\ge0,\quad b+\sum_l b_l=k,                               \tag{1}
\]
where the probabilities are Haar measure and the uniform measures on the primitive roots of order \(l\), respectively.
On the orders with \(b_l>0\) join two different orders when the larger divided by the smaller is a power of a prime.
The spectral projections for the Haar part and for **each connected component** belong to \(M_k(\mathcal B(J))\).
Here the Haar part means the complement of all roots of unity.

More generally take commuting unitaries \(V_1,\ldots,V_d\) in this matrix ring.
For \(z\in\mathbb T^d\), set \(L(z)=\{a\in\mathbb Z^d:z^a\text{ is a root of unity}\}\).
The joint law is a countable sum
\[
   \sum_{L,\chi} w_{L,\chi}\,m_{L,\chi},\qquad
   m_{L,\chi}=\text{Haar probability on }
        \{z:z^a=\chi(a)\ (a\in L)\}.                                   \tag{2}
\]
Use subgroups \(L\le\mathbb Z^d\) with torsion-free quotient and characters \(\chi:L\to\mathbb T\) of finite order.
The weights are unique and constant under cyclotomic conjugation of the character.
The spectral projections for **whole subgroups**, selecting \(L(z)=L\), belong to \(M_k(\mathcal B(J))\).

If \(J\) is torsion-free all the specified projections are coordinate projections.
Thus in the scalar case there is just one subgroup, and for each monomial its law is Haar or is concentrated on a single connected component of orders.
No finiteness of the set of orders is assumed.

### Permutation actions

Let a discrete group \(G\) act on any nonempty set \(X\) with kernel \(K\), and now take
\[
             J=\mathbb Z^{(X)}\rtimes G
\]
with this permutation action.
The only sign assumption needed here is \(D(J)\).

* Every scalar projection in \(\mathcal B(J)\) has Fourier support in the finite-order elements of \(K\).
* Take any contraction \(T\) over \(\mathcal B(J)\) whose entries belong to \(\mathcal N(G)\), allowing rectangular matrices.
  It is a partial isometry.
  Its restrictions \(T_C\) to the individual cosets \(C\) of \(K\) in \(G\), keeping just these Fourier coefficients, are partial isometries over \(\mathcal B(J)\).
  The initial projections are pairwise orthogonal, as are the final projections.
* If \(K\) is torsion-free, every nonzero entry is unitary and supported in one coset, with at most one nonzero entry per row and per column.
  In particular for **any faithful action** the contractions over \(\mathcal B(G)\) are exactly the matrices of this form with every nonzero entry a signed group element.
  The action of \(G\) on itself always gives such a test.

The last conclusion uses the sign on the indicated larger group, with no hypothesis of soficity or of integral ranks.
Compare [C2416](Yin_C_A2416_v1.md#statement) for a Gram determinant estimate using a free extension and a height.

## Argument

### Atoms and the remaining Fourier coefficients

All matrices in the ring are real under coefficient conjugation.
This holds for the integral inputs, is preserved by all expression operations and passes to (10) of C2423 since conjugation preserves singular counts and the limit in measure is unique.
Thus the law of \(V\) is invariant under complex conjugation.

An atom \(\zeta\) which is not a root of unity would give too small a value to an integer polynomial.
There is an integer \(j\ge1\) such that the \(2^n\) sums of arbitrary subsets of
\[
                  1,\zeta^j,\ldots,\zeta^{(n-1)j}
\]
are distinct for every \(n\).
If \(\zeta\) is not an algebraic integer take \(j=1\), since a relation of this type gives a monic polynomial up to sign.
Otherwise a conjugate has modulus greater than one by [the unit disk argument in C2401](Yin_C_A2401_v1.md#algebraic-eigenvalues-of-a-contraction).
Choose \(j\) so its \(j\)-th power has modulus greater than two and use the leading term at this conjugate.
Subdivision of the square of side \(2n\) containing the sums now gives a difference polynomial \(f\) with
\[
            0<|f(\zeta)|\le Cn2^{-n/2},\qquad
            \sup_{\mathbb T}|f|\le n .
\]
This violates \(\mathcal P(f(V))\ge0\) from C2423 for large \(n\), since a fixed positive mass contributes a negative term of linear size.

Let \(\rho\) be the remaining atomless measure.
For every nonzero integer polynomial \(f\),
\[
                       \int\log|f|\,d\rho\ge0.                       \tag{3}
\]
Indeed apply the sign to \(f(V)^r(I-V^{n!})\).
The integral from \(\rho\) of \(\log|f|\) is finite by the sign on \(f(V)\), and the additional factor has logarithm at most \(\log2\).
Atoms of order dividing \(n!\) contribute nothing.
The remaining atoms have total mass \(\delta_n\to0\) and contribute at most \(k\log 2+r\delta_n\log^+\|f\|_\infty\), with the norm taken on the circle.
Divide by \(r\), then let \(r\) and next \(n\) tend to infinity.

For every \(a\ge1\) apply (3) to \(f(z^a)\) with [the integral polynomials of C2401 (9)](Yin_C_A2401_v1.md#an-integral-polynomial-on-the-disk).
They have \(\log|f(z^a)|\le\pm N\operatorname{Re}(z^a)+O(\log N)\) on the circle for either sign and every large integer \(N\).
Division by \(N\) shows that the real parts of all positive Fourier moments vanish.
Conjugation invariance gives the imaginary parts, so \(\rho=b\,m_{\mathbb T}\).

### Limits of kernel projections

We will use the following consequence of the construction of the ring.
If \(A_n\) are square matrices of fixed size over \(\mathcal B(J)\) with \(\mathcal P(A_n)\to0\), and their kernel projections converge in measure to a projection \(P\), then \(P\) is over \(\mathcal B(J)\).

Indeed for fixed \(n\), approximate \(A_n\) by expressions \(B_i\) as in C2423 (10).
Divide traces, costs and logarithms by the number of copies in this approximation.
By [C2423 (9)–(11)](Yin_C_A2423_v1.md#the-ring-over-one-group) the normalized costs tend to zero, \(\limsup_i\mathcal P(B_i)\le\mathcal P(A_n)\), and ranks converge.
The kernel projections \(I-B_i^\dagger B_i\) converge in measure to the repeated kernel projection.
To see this directly, regularize by
\[
                     \eta(B_i^*B_i+\eta I)^{-1}
\]
and use the resolvent identity for fixed \(\eta>0\) as in C2423.
The error away from singular values in \((0,t)\) is at most \(\eta/t^2\).
The excluded ranks are uniformly small as \(t\downarrow0\) by weak singular convergence and convergence of the zero masses.
Boundedness upgrades the projection convergence to convergence for the trace of \(\log(I+|\cdot|)\) on differences.
By C2423 (8) the normalized cost of the kernel projection expression is at most \(6a(B_i)+4\mathcal P(B_i)\) with the same normalization.
For each \(n\) choose a term with error below \(1/n\) and cost at most \(4\mathcal P(A_n)+1/n\).
These expressions give C2423 (10) for \(P\), using its sum estimate (6) and boundedness again.

Apply this to \(I-V^{n!}\).
On Haar measure the logarithm integrates to zero, by the circle mean of \(\log|1-z|\).
This mean follows also by taking radial limits of the power series, using the integrable logarithm of angular distance at \(1\) for domination.
Thus \(0\le\mathcal P(I-V^{n!})\le\delta_n\log 2\).
The projections increase to the spectral projection \(P_{\rm tor}\) of all roots of unity, so \(P_{\rm tor}\) belongs to the matrix ring.

### Equal weights and the separation of orders

Write \(\Phi_l\) for the cyclotomic polynomial of order \(l\).
For \(m\ge1\) let \(w_\zeta\) be the mass at each primitive \(m\)-th root \(\zeta\), allowing zero.
For an integer polynomial \(f\) nonvanishing at all those roots we have
\[
                     \sum_{\zeta}w_\zeta\log|f(\zeta)|\ge0.            \tag{4}
\]
For \(n\ge m\) apply the sign to
\[
     P_{\rm tor}\, f(V)^r
                    \prod_{l\mid n!,\ l\ne m}\Phi_l(V).
\]
The product excluding \(f\) has bounded norm for fixed \(n\), is nonzero on the primitive \(m\)-th roots and eliminates every other order dividing \(n!\) on the torsion part.
The same limits as for (3) prove (4).

Take arbitrary real \(x_\zeta=x_{\bar\zeta}\) of sum zero over the primitive roots.
For every \(R>0\) we can choose a nonzero integer polynomial \(f\) of degree smaller than \(\deg\Phi_m\) with
\[
                            |f(\zeta)|\le C_m e^{R x_\zeta}.
\]
Indeed evaluation of real coefficient vectors at all the roots is a real linear isomorphism onto the space of conjugation-symmetric lists by interpolation.
Scale each value by \(e^{-R x_\zeta}\), an operation with real determinant one, counting a conjugate pair twice.
The transformed lattice has constant covolume, so a cube of fixed volume greater than this covolume gives a nonzero lattice difference by integration over a fundamental region.
By irreducibility \(f\) does not vanish at a primitive root.
Now (4) and \(R\to\infty\) give \(\sum_\zeta w_\zeta x_\zeta\ge0\), also for \(-x\).
Conjugation symmetry of the weights proves equality of all of them.
This proves (1).

For \(l\ne m\) the mean of \(\log|\Phi_l|\) on primitive \(m\)-th roots is nonnegative, since the product before taking absolute values is a nonzero integral resultant.
It is zero unless the orders have ratio a prime power in one direction.
Indeed a prime \(p\) dividing the resultant would give a common root modulo \(p\).
Writing \(l=p^a u\) with \(p\nmid u\), all roots of \(\Phi_l\) in characteristic \(p\) have order \(u\).
For \(a=0\) this follows by the factorization of \(z^u-1\) and separability, and for \(a>0\) by
\(\Phi_{p^a u}(z)=\Phi_u(z^{p^a})/\Phi_u(z^{p^{a-1}})\).
Thus the two orders would have the same part prime to \(p\).

For a component \(E\) of supported orders take
\[
                        A_n=\prod_{l\in E,\ l\mid n!}\Phi_l(V).
\]
The Haar contribution is zero by the same circle mean applied to each linear factor.
The included orders give zero by omission, and supported orders outside \(E\) give zero by the resultant argument.
For an order \(m\) not dividing \(n!\) all the means are nonnegative, so their sum is bounded by the mean for the full product \(z^{n!}-1\), at most \(\log2\).
Thus again \(\mathcal P(A_n)\le\delta_n\log2\), and the kernel limit gives the specified projection.

### The joint law

For \(a\in\mathbb Z^d\), use (1) on the unitary monomial \(V^a\).
The projection for \(a\in L(z)\) is in the matrix ring.
These projections commute, and countable intersections are again in the ring by bounded convergence and the limit property of C2423.
So are the projections \(P_L\) for the exact subgroup \(L(z)=L\), by intersecting the appropriate events and complements.
There are countably many possible subgroups, each saturated because a complex number with a nonzero power of finite order itself has finite order here.

For a fixed \(L\) apply (1) to \(P_L V^a+I-P_L\).
Subtracting the added mass at \(1\), the restriction to \(P_L\) has zero moment in direction \(a\notin L\), by the absence of torsion values there.
For \(a\in L\) the moments come from the law of the random character \(a\mapsto z^a\) on \(L\).
This character has finite order since \(L\) is finitely generated.
Its law is invariant under every simultaneous cyclotomic conjugation, since for each \(a\) the value has that invariance by (1), and the individual moments for all \(a\) determine a finite measure on the dual of \(L\).
For example a prescribed power coprime to one character order extends to simultaneous conjugation by using that power on the primary parts for primes dividing the order, and the identity on the other primary parts.

Each such character extends to the torus coordinates since \(L\) is a direct summand.
Haar probability on its translate has exactly these conditional moments on \(L\) and zero moments off \(L\).
Thus mixing the Haar probabilities using the character masses gives the restriction to \(P_L\) by Fourier uniqueness.
For this representation \(L(z)=L\) almost everywhere on each translate, since each monomial outside \(L\) has Haar distribution there.
This proves uniqueness and (2).
For torsion-free \(J\), the assertion on coordinates follows from [C2423, part 4](Yin_C_A2423_v1.md#statement) applied to projections, whose omitted-zero logarithm vanishes.

### Where a projection can have Fourier coefficients

Now let \(J=\mathbb Z^{(X)}\rtimes G\) and denote the generator at \(x\) by \(u_x\).
Every contraction over the ring is a partial isometry by the sign, since all its nonzero singular values must be one in spectral measure.
Every matrix projection over the ring is diagonal, since its diagonal entries are positive contractions and hence projections, which forces the other entries in their rows to vanish.
Any two scalar projections \(p,q\) in the ring commute.
Indeed \(pqp\) is again a positive contraction and so is a projection, giving \(pq(1-p)qp=0\).

Expand a scalar projection as \(p=\sum_{g\in G}p_g g\) in trace \(L^2\), with coefficients in the lamp algebra, identified with functions on \(\mathbb T^X\) under product Haar measure.
Fix \(x\), put \(u=u_x\), and commute \(p\) with \(u^n p u^{-n}\).
Taking the conditional expectation onto the lamps gives
\[
           \sum_g |p_g|^2 (u_{gx}/u)^n
                    =\sum_g |p_g|^2 (u/u_{gx})^n.                   \tag{5}
\]
Indeed use \(p=p^*\) for the factor on the right of each product and pair equal group indices.
The sums converge in trace norm by square summability, which also justifies the computation by finite sums.

For \(y\ne x\) multiply by \((u/u_y)^n\) and integrate.
As \(n\to\infty\), only \(gx=y\) on the left contributes.
All other characters, including those on the right, are powers of nontrivial characters, whose integrals against each fixed integrable coefficient tend to zero by approximation by trigonometric polynomials.
The summable norms give passage through the sums.
Thus \(p_g=0\) whenever \(gx\ne x\), and this holds for every \(x\).
Only labels in \(\mathbb Z^{(X)}\times K\) can occur.
The [infinite-order coefficient argument of C2423](Yin_C_A2423_v1.md#zero-logarithm-in-a-torsion-free-group) applies before assuming torsion-freeness there.
It leaves only finite-order labels, which in this direct product belong to \(K\).

### The commutator with one lamp

Let \(U\in M_k(\mathcal N(G))\) be unitary and \(u=u_x\), acting diagonally in size \(k\).
First, without any sign hypothesis,
\[
              V=UuU^*u^{-1}
                  \quad\text{has no eigenvalue }\lambda\ne1.         \tag{6}
\]
We can pass to the countable subgroup generated by the Fourier support of the entries and to its orbit of \(x\), since all traces of these operators are preserved by subgroup inclusion.
Use the block matrix
\[
                 A=\begin{pmatrix}
                    0&U&-\lambda u\\
                    -u&I&0\\
                    -U&0&I
                   \end{pmatrix}.
\]
It is invertible when the lamp is set to one, by the Schur complement \((1-\lambda)U\).

Apply [C468 (1)](Yin_C_A0468_v1.md#statement) with all lamps specialized to one and with regularization \(\epsilon>0\).
The row degree sum is at most \(2k\), independent of how many group terms occur in place of \(U\).
For bounded \(U\) the estimate passes from complex group-ring matrices by trace \(L^2\) approximation with a common norm bound.
In detail, take finite Fourier approximants \(B_i\) to \(U\) and truncate singular values to one to get \(D_i\).
Then \(\|B_i-D_i\|_2\le\|B_i-U\|_2\), by expansion of the square and
\(\operatorname{Re}\mathrm t((B_i-D_i)^*U)\le\mathrm t|B_i-D_i|=\mathrm t((B_i-D_i)^*D_i)\).
Approximate the continuous function multiplying \(B_i\) on the right in \(D_i=B_i/\max(1,|B_i|)\) uniformly on the relevant compact interval by polynomials in \(|B_i|^2\), to operator error tending to zero for the products.
This gives the required bounded group-ring sequence.
At fixed \(\epsilon\) polynomial approximation of the regularized logarithm on a common compact interval gives trace convergence on both sides.

Consequently as \(\epsilon\downarrow0\) the trace logarithm including zeros upstairs stays bounded below, with loss at most \(2k\log 2\) from specialization.
The kernel of \(A\) is zero.
Its Schur complement is \(Uu-\lambda uU=(V-\lambda I)uU\), proving (6).

### Recovering all cosets

Suppose now that \(U\) also has entries in \(\mathcal B(J)\).
Then \(V\) is a unitary over the ring.
By (1) and (6) its measure consists of Haar measure with a coefficient and possibly an atom at \(1\).
Thus the kernel projection \(P\) of \(V-I\) is over the ring and
\[
         \mathrm t(P)=\mathrm t(V)
                =\|E_{G_x}(U^*)\|_2^2,                               \tag{7}
\]
where \(G_x\) is the stabilizer and \(E_H\) keeps the Fourier coefficients in a subgroup \(H\).
The last equality follows by pairing equal group labels in the trace and using independence of the lamp coordinates for \(gx\ne x\).

By the projection result \(P\) is diagonal over \(\mathcal N(K)\) and commutes with the lamp.
From \(VP=P\) one gets \(U^*u^{-1}P=u^{-1}U^*P\), so \(U^*P\) commutes with \(u\).
As this matrix belongs to \(M_k(\mathcal N(G))\), comparison of Fourier coefficients forces support in \(G_x\).
Therefore
\[
               E_{G_x}(U^*)P=U^*P,\qquad
               E_{G_x}(U^*)=U^*P,
\]
where the second identity follows since the squared norms in the first are already the full squared norm of \(E_{G_x}(U^*)\) by (7).

Put \(W=U^*\).
Applying the same result to \(h^{-1}W\) in place of \(W\) gives the restriction of \(W\) to \(hG_x\) in the form \(W P_{h,x}\) for a diagonal projection over \(\mathcal B(J)\cap\mathcal N(K)\).
Restrictions to these cosets commute with right multiplication by matrices over \(\mathcal N(K)\) by the conditional expectation identity.
Consequently the restriction to \(hK\) is \(W P_h\), with \(P_h\) the intersection of the \(P_{h,x}\).
Indeed finite intersections use products of commuting projections.
A countable list of points suffices to exclude every unwanted label in the countable support of \(W\).
Using that list gives the desired restriction by trace \(L^2\) convergence and yields a projection in the ring by bounded convergence.
Any further points give the same projection by unitarity.
Cosets with disjoint Fourier supports give orthogonal projections, by taking the trace inner product and using commutativity.

For a rectangular contraction \(T\), use the unitary
\[
                    W=\begin{pmatrix}
                         T&I-TT^*\\
                         I-T^*T&-T^*
                       \end{pmatrix},
\]
which is unitary by partial isometry of \(T\).
The upper left block of each restriction is over the ring and contractive, hence a partial isometry.
Since the \(P_h\) are diagonal and orthogonal, these blocks have pairwise orthogonal initial projections.
Applying the result to \(T^*\) gives orthogonality also for the final projections, since \(K\) is normal.

If \(K\) is torsion-free all the scalar projections are trivial.
Apply the result entrywise to see that a nonzero entry is unitary with support in just one coset.
The row and column bounds of a contraction then force all its neighbors in the same row or column to vanish.
Finally \(D(J)\) implies \(D(G)\) by subgroup inclusion and \(\mathcal B(G)\) embeds in \(\mathcal B(J)\) by C2423.
For \(K=\{1\}\) the single coefficient of a nonzero entry is real and of modulus one, as claimed.

## Current assessment

[Selected decision](#decision-reviewed-unitary-laws)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T20:25 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Unitary laws and projections in general, support of projections and recovery of contractions using permutation actions. |
| argument | [Argument](#argument) | Polynomial tests, projection costs, cyclotomic evaluation and separation, monomials, and commutation with a lamp. |
| dependency | [C2423](Yin_C_A2423_v1.md#decision-reviewed-fourier-restriction) | The specific ring, its approximation argument through (11), subgroup inclusion and the vanishing of infinite-order coefficients of scalar projections. |
| dependency | [C2401](Yin_C_A2401_v1.md#decision-reviewed-two-nullities) | The unit disk argument and the two polynomial bounds in (9). |
| dependency | [C468](Yin_C_A0468_v1.md#decision-reviewed-lamp-comparison) | Regularized comparison (1) with a constant field on a transitive set. |
| support | [C2416](Yin_C_A2416_v1.md#decision-reviewed-gram-area) | Comparison with the Gram estimate under the sign on a free extension. |

### Decision reviewed-unitary-laws

| Field | Value |
| --- | --- |
| date | 2026-12-29T20:28 |
| status | proved |
| reason | Factorial powers isolate the torsion part with vanishing cost, and cyclotomic resultants control each component uniformly. The projection of the lamp commutator at one exhausts the squared norm of the stabilizer restriction. R2415 checks both arguments including the countable reductions and rectangular case. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Unitary laws and projections in general, support of projections and recovery of contractions using permutation actions. |
| argument | [Argument](#argument) | Polynomial tests, projection costs, cyclotomic evaluation and separation, monomials, and commutation with a lamp. |
| dependency | [C2423](Yin_C_A2423_v1.md#decision-reviewed-fourier-restriction) | The specific ring, its approximation argument through (11), subgroup inclusion and the vanishing of infinite-order coefficients of scalar projections. |
| dependency | [C2401](Yin_C_A2401_v1.md#decision-reviewed-two-nullities) | The unit disk argument and the two polynomial bounds in (9). |
| dependency | [C468](Yin_C_A0468_v1.md#decision-reviewed-lamp-comparison) | Regularized comparison (1) with a constant field on a transitive set. |
| support | [C2416](Yin_C_A2416_v1.md#decision-reviewed-gram-area) | Comparison with the Gram estimate under the sign on a free extension. |
| review | [R2415](../audits/reviews/Yin_R_A2415_v1.md#finding) | Independent inspection of the full statement and proof, with the three direct inputs at their uses and the comparison with C2416. |
