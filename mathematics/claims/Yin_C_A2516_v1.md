---
author: Yin
---

# Separating a sum of translates at a given singular value

For [A0006](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#route) I want to allow an error with integrable positive logarithm in [C2164](Yin_C_A2164_v1.md#statement).
It is then the sum of the translates that is controlled.
Assigning every shared coefficient to its first occurrence can be costly.
For instance on the circle, removing the constant coefficient from the indicator of an arc can turn a function of arbitrarily small support into a function of full support.
Here the shared coefficients are chosen anew at each threshold.

## Statement

Let \(K,H_1,\ldots,H_h\) be subgroups of a discrete group \(G\).
For \(1\le i\le h\) let \(\Omega_i\) be a union of double cosets \(H_i xK\).
Use the following bounds \(d,b,j\ge1\).

* On each \(\Omega_i\) assume the coloring of [C2159](Yin_C_A2159_v1.md#statement) with bound \(d\).
  The edges join \(H_i x\) to \(K y\) when \(xy^{-1}\in\Omega_i\), with at most \(d\) red edges at each first vertex and \(d\) blue ones at each second vertex.
* For \(i\ne l\), the pair \(H_i,H_l\) has the coloring of [C2156 (1)](Yin_C_A2156_v1.md#statement) with bound \(d\), and \(|H_i\cap H_l|\le j\).
* Each \(\Omega_i\cap\Omega_l\), \(i\ne l\), contains at most \(b\) left \(K\)-cosets.
  For \(x\) in this intersection assume \(|H_i\cap xKx^{-1}|\le j\).
  The latter bound is needed only on the overlaps.

Write \(M_H\) for the left group von Neumann algebra of \(H\), \(E_H\) for the expectation obtained by Fourier restriction, and \(\mathrm t\) for regular trace summed on matrix diagonals.
Use
\[
           N_Y(r)=\mathrm t\mathbf1_{(r,\infty)}(|Y|),
           \qquad \|Y\|_2^2=\mathrm t(Y^*Y).
\]
Suppose \(F=\sum_{i=1}^h X_i\), where \(X_i\) are \(m\)-by-\(n\) matrices over \(\mathbb CG\) supported on \(\Omega_i\).
For every \(r>0\) one can write \(F=\sum_i Z_i\), with \(Z_i\) bounded and supported on \(\Omega_i\), such that
\[
  \boxed{\quad\sum_i N_{Z_i}(C r)\le C N_F(r).\quad}                  \tag{1}
\]
Here \(C\) depends only on \(h,m,n,d,b,j\).
Every change \(Z_i-X_i\) is a sum of \(xY_{ix}\) on the shared cosets \(xK\) of \(\Omega_i\), with the matrices \(Y_{ix}\) over \(M_K\) summing to zero at each such coset.

I use the finite trace measure topology, in which convergence of a difference to zero means its count above each fixed positive level tends to zero.
The same assertions hold for \(X_i\) in the entrywise measure closures of the indicated group sums, with \(Z_i\) in the same closures and \(Y_{ix}\) affiliated to \(M_K\).
One need only increase \(C\) by an absolute factor.
This does not choose a splitting independent of \(r\).

## Argument

### Choosing the shared coefficients

Work first with polynomial data.
Write \(A=\operatorname{diag}(A_i)\) for positive contractions \(A_i\in M_m(M_{H_i})\) and put \(\rho(A)=\sum_i\mathrm t(I-A_i)\).
In the proof \(c\) denotes positive bounds depending only on the fixed parameters, allowed to increase.

Let \(V\) insert the possible changes into the stack \(X=\operatorname{col}_i X_i\).
For each shared \(xK\) take an orthonormal scalar basis of the zero-sum subspace on the indices containing that coset.
Use the corresponding block columns with entries the basis coefficients times \(x I_m\), zero elsewhere.
Thus \(E_K(V^*V)=I\), by orthogonality on distinct cosets.
If \(A\) is close to \(I\) in the sense \(\rho(A)\le\alpha\), then
\[
           \|I-E_K(V^* A V)\|\le c\alpha.                            \tag{2}
\]
Indeed, for any labels \(x,y\) with \(xK\) shared in \(\Omega_i\), the expression \(E_K(x^{-1}(I-A_i)y)\) involves only coefficients at \(H_i\cap x K y^{-1}\).
This set has at most \(j\) elements, since quotients by a fixed one on the right belong to \(H_i\cap xKx^{-1}\).
Each scalar entry at a label has modulus at most \(\mathrm t(I-A_i)\) by positivity and trace duality.
The number of columns is bounded in terms of \(h,b,m\), giving (2).

Choose \(\alpha>0\) small enough to make (2) at most \(1/2\), subject to further decreases below.
With \(0\le u\le1\) set
\[
    Z=\operatorname{col}_i Z_i
     =u\left(X-V E_K(V^* A V)^{-1}E_K(V^* A X)\right).
                                                                    \tag{3}
\]
Omit the subtracted term for the empty list.
Then \(\sum_i Z_i=uF\), and \(E_K(V^* A Z)=0\).
In particular, on each shared \(xK\) the coefficients \(E_K(x^{-1}A_i Z_i)\) agree at every index containing the coset.
The matrices in (3) have the required supports, since right multiplication over \(K\) preserves the cosets.
The same is true after left multiplication of block \(i\) over \(H_i\).

### Simultaneous scaling and a scalar parameter

For any given bounded stack \(Z\) choose weights \(A'_i\in M_m(M_{H_i})\), \(B\in M_n(M_K)\) satisfying
\[
   A'_i=(I+E_{H_i}(Z_i B Z_i^*))^{-1},\qquad
   B=\left(I+\sum_i E_K(Z_i^* A'_i Z_i)\right)^{-1}.                 \tag{4}
\]
The output weights must eventually agree with the \(A_i\) used in (3).
We include the continuity argument for (4).

On a norm bounded set of stacks, each of the two assignments in (4) maps positive contractions to the interval \([\beta I,I]\) for a common \(\beta>0\).
If two inputs there are bounded above by \(\lambda\) times each other in both orders with \(\lambda\ge1\), the corresponding outputs are bounded above by \(1+(1-\beta)(\lambda-1)\) times each other.
In fact for the positive linear map \(\Phi\) before the shift and inversion, \(D_1\le\lambda D_2\) gives
\[
   I+\Phi(D_1)\le\lambda(I+\Phi(D_2))-(\lambda-1)I
              \le(1+(1-\beta)(\lambda-1))(I+\Phi(D_2)).
\]
Inversion reverses the order.
Consequently iterating both assignments starting at identities gives norm convergence, since the distances of successive iterates are bounded by a geometric sequence starting with \(\beta^{-1}-1\).
The limit is unique and continuous in \(Z\) for operator norm by local uniform convergence.

We can solve (3)–(4) with \(A'=A\), \(\rho(A)\le\alpha\), and with \(u=1\) whenever \(\rho(A)<\alpha\).
Here is a finite-dimensional fixed point argument.
Use as coordinates the needed Fourier coefficients of \(A_i\) in the two expectations of (3), together with \(\rho(A)\).
There are only finitely many by the observation preceding (2), since \(X\) has finite support.
The coordinate image of all positive contractions is convex and compact.
Indeed we may apply the expectation onto the subgroup generated by the required labels in each \(H_i\), retaining these coefficients and the trace.
On these countable groups a diagonal subsequence gives convergence of all matrix entries in the regular basis.
The limit represents positive contractions by testing on finitely supported vectors, and belongs to the same von Neumann algebras by weak operator closure.
For a point of this image replace \(A\) by
\[
    I-\min(1,\alpha/\rho(A))(I-A)
\]
in (3), taking the multiplier to be one at \(\rho(A)=0\).
Its required coordinates depend continuously on the given ones.
Together with \(u\) they determine the stack (3) continuously in norm, hence also the weights in (4).
Return the coordinates of \(A'\) and the number
\[
            \max(0,\min(1,u+\alpha-\rho(A'))).
\]
This is a continuous self map of the compact convex coordinate image times \([0,1]\), so it has a fixed point by Brouwer's theorem.
Use the actual \(A'\) from (4) as the representative at that point.
The case \(\rho(A')>\alpha\) would require \(u=0\), which gives \(Z=0\) and \(A'=I\).
Thus the replacement is inactive, and a strict inequality \(\rho(A')<\alpha\) forces \(u=1\).

For this step I accept [BL00](../audits/literature/BL00/readme.md#yin), Theorem 8.1.3, printed and PDF p. 205 of the UCF typescript, with Euclidean space as on p. 7.
I checked the statement for a nonempty compact convex set in finite real dimension, using real and imaginary parts here.
I did not review the proof.

### Separating the exceptional ranges

Use a solution as above and suppress the prime on \(A'\).
Put
\[
 S_i=A_i^{1/2}Z_iB^{1/2},\quad
 p_i=\mathbf1_{[0,1/2)}(A_i),\quad q=\mathbf1_{[0,1/2)}(B),
 \qquad \rho=\rho(A).
\]
By (4) and the bimodule property,
\[
   E_{H_i}(S_i S_i^*)=I-A_i,\qquad
   \sum_i E_K(S_i^*S_i)=I-B,\qquad
   \sum_i\|S_i\|_2^2=\rho=\mathrm t(I-B).                            \tag{5}
\]
Thus \(\|S_i\|\le2\sqrt d\) by [C2159 (1)](Yin_C_A2159_v1.md#conditional-norms-and-the-converse).
Split off the two parts
\[
   D_i=p_i S_i,\qquad L_i=(I-p_i) Z_i B^{1/2},\qquad
   D=\sum_i D_i,\quad L=\sum_i L_i,\quad e=\sum_i\|D_i\|_2^2 .
\]
Then \(\sum_i\mathrm t p_i\le2e\) by (5), \(e\le\rho\le\alpha\), and \(\|L_i\|\le2\sqrt{2d}\), \(\|L_i\|_2\le\sqrt2\|S_i\|_2\).

For \(i\ne l\),
\[
                     \|p_i p_l\|\le c\sqrt e.                       \tag{6}
\]
Apply [C2156 (6)](Yin_C_A2156_v1.md#two-conditional-expectations-and-one-norm-bound) to this product.
Its first conditional square is \(p_i E_{H_i\cap H_l}(p_l)p_i\), and the other is obtained by interchanging the indices.
The middle expectation has norm at most \(c\mathrm t p_l\) by the finite intersection and the coefficient bound of (2).

Let \(J\) add the ranges of the \(p_i\) from their Hilbert direct sum into the common output.
By (6) the matrix \(J^*J\) differs from the identity by at most \(c\sqrt e\) in norm.
Decrease \(\alpha\) so this is at most \(1/2\).
Consequently \(J\) is bounded below, with closed range projection \(P=\bigvee_i p_i\), and
\[
                 \|D\|_2^2\ge e/2,\qquad \mathrm tP\le2e.
\]
Define \(R\) on this range by \(R J=J A^{1/2}\), using the restriction of the block diagonal operator, and take \(R=I\) on the orthogonal complement.
In matrix notation on the range the operator is \(J A^{1/2}(J^*J)^{-1}J^*\), with inverses taken in the direct sum corner.
In particular \(R\) belongs to the matrix algebra over \(M_G\), has bounded norm and
\[
           \|R^*-R\|\le c\sqrt e,\qquad
           W:=R uF B^{1/2}= D+R L .                                \tag{7}
\]
The adjoint estimate follows by subtracting the formulas with \((J^*J)^{-1}\) and \(A^{1/2}\) in opposite orders, since \(\|(J^*J)^{-1}-I\|\le c\sqrt e\).
The second identity follows by summing \(R p_i Z_i B^{1/2}=D_i\).
In particular \(\|W\|\le c\).

We claim
\[
                         |\langle D,R L\rangle_2|\le c\sqrt\rho\,e . \tag{8}
\]
Replacing \(R^*D\) by \(RD\) costs at most \(c\sqrt e\|D\|_2\|L\|_2\le c e\sqrt\rho\).
The \(i\)-th summand \(R D_i=A_i^{1/2}D_i\) is orthogonal to \(L_i\) on the left.
Its inner product with \(L_l\), \(l\ne i\), sees only the common cosets.
On each such \(xK\) its Hilbert norm after Fourier restriction is at most
\[
                   c\sqrt{\mathrm t p_i}\,\|D_i\|_2 .
\]
Indeed the projection onto \(xK\) in the coefficient Hilbert space, followed by \(p_i\), has norm squared bounded by \(\|E_K(x^{-1}p_i x)\|\le c\mathrm t p_i\) as in (2).
Take adjoints to restrict a vector in the range of \(p_i\), and apply this to all columns.
Summing the products with \(\|L_l\|_2\) gives (8) by \(\sum_i\mathrm t p_i\le2e\).
Decreasing \(\alpha\) again gives
\[
                      |\langle D,W\rangle_2|\ge e/4 .                \tag{9}
\]

### Counting the discarded parts

For \(0<\epsilon<1\) set \(a=N_F(\epsilon)\).
In (7), split \(F\) at \(\epsilon\) to write \(W=W_0+W_1\) with
\[
           \|W_0\|\le c\epsilon,\qquad
           \operatorname{rk}W_1\le a,\qquad \|W_1\|\le c .
\]
The last assertion uses the bound on \(W\).
Since \(D\) has norm bounded by \(c\) and rank at most \(2e\), (9) gives
\[
              e/4\le c\epsilon e+c a,\qquad e\le c a                \tag{10}
\]
for all sufficiently small \(\epsilon\).
Here each trace pairing is bounded by the two norms times the smaller rank.
Also \(I-R\) has range in \(P\), so by (7)
\[
      L=W_0+W_1-D+(I-R)L.
\]
The last three terms together have bounded norm and rank at most \(a+2e\).
For any input projection \(Q\) over \(M_K\) this gives
\[
                     \|L Q\|_2^2\le c(\epsilon^2\mathrm t Q+a).       \tag{11}
\]

It remains to prevent cancellation in \(LQ\).
Put \(U_i=A_i Z_i B^{1/2}\).
Their Fourier restrictions coincide on all common cosets by (3), also after right multiplication by \(Q\).
Take the single Hilbert space matrix \(U\) with these restrictions on the union, extending by zero outside.
It restricts to \(U_i\) on \(\Omega_i\), and \(UQ\) restricts to \(U_i Q\) there.
These assertions follow by decomposing the coefficient space into the left \(K\)-cosets, each preserved by right multiplication over \(K\).
Let \(\rho_Q=\sum_i\|S_iQ\|_2^2=\mathrm t(Q(I-B))\).
Then
\[
 \begin{split}
   \|UQ\|_2^2&\le\sum_i\|U_iQ\|_2^2\le\rho_Q,\\
   \langle UQ,LQ\rangle_2
      &=\sum_i\langle U_iQ,L_iQ\rangle_2
        =\sum_i\|(I-p_i)S_iQ\|_2^2\ge\rho_Q-e .
 \end{split}
\]
In the equality, \(A_i\) commutes with \(p_i\) and supplies the two square roots.
Thus \(\rho_Q\le 2e+\|LQ\|_2^2\).
For \(Q=q\) we have \(\rho_q\ge\mathrm t q/2\), so (10)–(11) imply \(\mathrm t q\le c a\) once \(\epsilon\) is sufficiently small.
For \(Q=I\) we obtain \(\rho\le c(n\epsilon^2+a)\).

Fix \(\alpha\) as above, then fix \(\epsilon\) small enough for all absorptions and \(c n\epsilon^2<\alpha/2\).
For \(a\) below a fixed positive threshold we now have \(\rho<\alpha\), so \(u=1\).
Off the two cuts \(p_i,q\), the norm of \((I-p_i) Z_i(I-q)\) is at most \(4\sqrt d\) by (5) and the bounds on the inverse square roots.
The difference from \(Z_i\) has rank at most \(\mathrm t p_i+\mathrm t q\).
Using [C1867](Yin_C_A1867_v1.md#logarithms-and-singular-values) and (10) gives \(\sum_i N_{Z_i}(4\sqrt d)\le c a\).
Above or at the threshold for \(a\), keep the original splitting and use the trivial count \(hn\), increasing \(c\).
Apply the result to \(\epsilon X_i/r\) and undo the scalar multiplication to obtain (1).

### Passage to the measure closures

Assume first that \(N_F(r)>0\).
Choose polynomial approximants \(X_i'\) with the given supports so that
\(\sum_i N_{X_i-X_i'}(r/h)\le N_F(r)\).
The count of \(F'=\sum_i X_i'\) above \(2r\) is then at most \(2N_F(r)\), by discarding the ranks above the specified thresholds.
Apply the polynomial assertion to \(F'\) at \(2r\) and add \(X_i-X_i'\) to the resulting \(i\)-th summand.
The changes still sum to zero on each shared coset.
The resulting count sum above \((2C+1)r\) is at most \((2C+1)N_F(r)\).
Bounded matrices on a coset are in its measure closure by approximation in trace Hilbert norm.

If \(N_F(r)=0\), then \(\|F\|\le r\).
Use [C2161 (5)](Yin_C_A2161_v1.md#argument) on each \(X_i\), taking the join \(q_0\) of the right cuts over \(K\).
With arbitrarily small total cost, we have left cuts \(p_i^0\) over \(H_i\) for which \((I-p_i^0)X_i(I-q_0)\) is bounded.
As in (6) the projections \(p_i^0\) have pairwise products small in norm, hence addition on their ranges has a bounded left inverse.
The sum of \(p_i^0 X_i(I-q_0)\) is bounded by subtraction from \(F(I-q_0)\).
Applying the left inverse shows that each \(X_i(I-q_0)\) is bounded.
It is supported in \(\Omega_i\) by the bounded member and right stability assertions following C2161 (5).
Thus \(F\) is supported on the union, since \(F(I-q_0)\) tends to \(F\) in trace Hilbert norm.

On every left \(K\)-coset of the union divide the coefficient of \(F\) equally between the sets containing that coset.
This gives a bounded \(Z_i\) of norm at most \((2\sqrt d+(h-1)b)r\).
Indeed the full restriction to \(\Omega_i\) costs \(2\sqrt d\) by C2159 (1), and the adjustments use at most \((h-1)b\) restrictions \(Y\mapsto xE_K(x^{-1}Y)\) with scalar factors of modulus at most one.
These restrictions commute with right multiplication over \(K\).
Consequently \((Z_i-X_i)(I-q_0)\) is supported on the shared cosets of \(\Omega_i\) and its coefficients sum to zero there across \(i\).
The same decomposition holds in the measure limit.
To see this, apply [C2159 (2)](Yin_C_A2159_v1.md#bounds-on-the-given-support) on the finite union of shared left cosets with first subgroup trivial, projecting onto one coset at a time.
The graph has bounded degree on the first side, and these projections are continuous in measure on the supported closure.
After multiplication by \(x^{-1}\) each coefficient limit belongs to the affiliated ring of \(M_K\).
This also proves the zero-sum condition.
The case of no shared coset needs no adjustments.

### Scope of the comparison

The fixed point is used only for the polynomial inputs, in a dimension that may depend on all their supports.
The estimates after taking it are independent of that dimension.
Using the scalar \(u\) avoids any bound on the sizes of coefficients of the initial splitting.
When the intersections with \(xKx^{-1}\) are infinite on a shared coset, neither the finite list of coordinates in (2) nor the small compression bound in (8) follows from this argument.

On 30 December 2026 UTC I checked the local double coset, inverse and Fourier multiplier records, the public ACME topic search and searched for double coset Fourier multipliers below \(L^1\), lacunary sets and noncommutative Khintchine inequalities in symmetric spaces.
The public topic returned only the framework repository.
The search results on sums of free variables and interpolation did not supply the required estimate with a threshold-dependent change on the shared cosets.
I used the conditional norm estimates in the project and the fixed point theorem identified above.

## Current assessment

[Selected decision](#decision-reviewed-threshold-splitting)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T06:27 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform upper singular counts after redistributing shared coefficients at each threshold, for finite group sums and for their closures in measure. |
| argument | [Argument](#argument) | The coefficient equations, existence and choice of weights, range separation, both spectral cuts and passage to the measure closures including vanishing counts. |
| dependency | [C2159](Yin_C_A2159_v1.md#decision-reviewed-double-coset-multipliers) | Conditional norm bound (1), continuity of single coset restrictions on finite unions from (2) and the measure topology. |
| dependency | [C2156](Yin_C_A2156_v1.md#decision-reviewed-coset-comparison) | Estimate (6) on products of the two left subgroup projections. |
| dependency | [C2161](Yin_C_A2161_v1.md#decision-reviewed-inverse-equations) | Bounded cuts (5), stability under right multiplication and actual support of bounded elements. |
| dependency | [C1867](Yin_C_A1867_v1.md#decision-reviewed-circle-powers) | Discarding the least possible rank at a given norm bound for an affiliated matrix. |
| dependency | [BL00](../audits/literature/BL00/readme.md#yin) | Theorem 8.1.3, p. 205 of the UCF typescript, applied to the coordinate image times a closed interval. |

### Decision reviewed-threshold-splitting

| Field | Value |
| --- | --- |
| date | 2026-12-30T06:31 |
| status | proved |
| reason | Matching the weighted coefficients costs only finitely many Fourier coordinates on each polynomial input. The estimates on both cuts are uniform in that number and the bounded case covers vanishing counts in the measure limit. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform upper singular counts after redistributing shared coefficients at each threshold, for finite group sums and for their closures in measure. |
| argument | [Argument](#argument) | The coefficient equations, existence and choice of weights, range separation, both spectral cuts and passage to the measure closures including vanishing counts. |
| dependency | [C2159](Yin_C_A2159_v1.md#decision-reviewed-double-coset-multipliers) | Conditional norm bound (1), continuity of single coset restrictions on finite unions from (2) and the measure topology. |
| dependency | [C2156](Yin_C_A2156_v1.md#decision-reviewed-coset-comparison) | Estimate (6) on products of the two left subgroup projections. |
| dependency | [C2161](Yin_C_A2161_v1.md#decision-reviewed-inverse-equations) | Bounded cuts (5), stability under right multiplication and actual support of bounded elements. |
| dependency | [C1867](Yin_C_A1867_v1.md#decision-reviewed-circle-powers) | Discarding the least possible rank at a given norm bound for an affiliated matrix. |
| dependency | [BL00](../audits/literature/BL00/readme.md#yin) | Theorem 8.1.3, p. 205 of the UCF typescript, applied to the coordinate image times a closed interval. |
| review | [R2489](../audits/reviews/Yin_R_A2489_v1.md#finding) | Independent verification of the full statement and argument, all direct interfaces, both limit cases and the fixed point theorem at statement level. |
