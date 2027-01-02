---
author: Yin
---

# An odd period on the finite cycles suffices for full polar loss

For Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S117](../strategies/Yin_S_A0117.md#route), I returned on 2 January 2027 UTC to the exact identity with \(c=b a^{-1}\) fixing the original Gram.
The translates by \(c^2\) can be compared in the ordinary logarithmic integral.
Averaging them gives the weight needed in C3052 for a change by \(c\), even when the moved lamps do not commute.
The other changes need only a weaker estimate, obtained by separating whole supports.

## Statement

### Permutation actions

Let \(\Gamma=\langle a,b\rangle\) permute \(\Omega\), with
\[
           D=\bigoplus_\Omega B_0,\qquad G=D\rtimes J
\]
for any lamp group \(B_0\) and any group \(J\) acting by automorphisms of \(D\) commuting with \(\Gamma\).
Let \(\Gamma\) shift the sites and fix \(J\) pointwise.
Put \(K=\{x\in G:|\Gamma x|<\infty\}\).
Use regular left convolution with the summed matrix trace divided by \(k\), written \(\tau\).
For \(m,k,w\ge1\) set
\[
        X=A A^*,\qquad A=\sum_{i=1}^m A_i g_i,\qquad
                  A_i\in M_{k,w}(\mathcal N(K)).
\]
Require a finite \(\Gamma\)-orbit of the coefficient tuple.
Take distinct \(g_i\in D\) supported on the sites of infinite \(\Gamma\)-orbit.
As in C2985, these are the representatives of distinct right \(K\)-cosets.
The representation includes all finite group ring inputs by collecting the coefficients.

Suppose \(X\) is injective and for \(d>0\) we have
\[
           X=e^d U V^*,\qquad UU^*=aX,\qquad VV^*=bX ,                \tag{1}
\]
with \(U,V\) bounded over the group von Neumann algebra, with \(k\) rows and the same arbitrary finite width.
Put
\[
    c=b a^{-1},\qquad K'=\{g\in G:|\langle c\rangle g|<\infty\},
       \qquad Y=E_{K'}(aX),
\]
using subgroup expectation.
Assume
\[
             cX=X,\qquad c^h Y=Y\quad
                            \text{for some odd integer }h\ge1 .       \tag{2}
\]
The second condition is automatic if every finite \(c\)-cycle on sites has odd length.
No bound on these lengths or restriction on the stabilizers under \(\Gamma\) is required.

Then the polar loss in (1) satisfies
\[
                            \eta=d .                                  \tag{3}
\]
As in C3048, \(\eta=-\tau\log|W_U W_V^*|\) for the polar coisometries of \(U,V\).
In particular (1) is impossible for square factors or equal initial projections of the polar factors.

Here are additional moment conclusions.
Use the invariant normalization of C2980 v2 with one inverse word per element of the coefficient tuple orbit to write \(X=R P R\), \(R\) injective over \(K\), \(P\) a positive contraction.
With \(\mathcal G_\alpha\) of C3052 we have
\[
  (aP)^{1/2}P^{-1/2},\ (bP)^{1/2}P^{-1/2}\in\mathcal G_1,\qquad
                           P\in\mathcal G_3 .                        \tag{4}
\]
In particular the negative logarithms of \(X,E_K X\) have finite moments of the same orders in \(0<q<1\).
We do not infer an ordinary finite logarithmic integral from (4).

### The action on the line and the cosets

In the action of C3049 v2 with \(H_+\), allow arbitrary lamp values on the line and at any nonpositive heights in the coset orbit.
Take no entries on any additional infinite orbits, and use coefficients over \(J\).
For injective \(X\) satisfying (1) we have (3), and also
\[
       \int_0^\infty \frac{\tau\mathbf1_{[0,e^{-t}]}(P)}
                              {(\log(e+t))^2}\,dt\le C(k,w,m,d).     \tag{5}
\]
Neither torsion nor failure of commutativity of the lamps requires any change of the constants.
There is no bound required on the number of sites or on their heights below zero.

## Argument

### Exponential estimates for selected images

For a nonidentity finitely supported lamp function \(x\) and \(n\) images \(x_j\), put \(Z=n^{-1}\sum_j z_j x_j\), \(|z_j|=1\).
We use the following two cases.

1. The supports of the \(x_j\) are pairwise disjoint.
2. The images are obtained by applying distinct powers of one permutation to \(x\), and the support of \(x\) meets an infinite cycle of that permutation.

In case 2 the powers are understood to have distinct integer exponents.
For every \(0<\delta<1\) both cases satisfy
\[
          \tau_G\mathbf1_{(\delta,\infty)}(|Z|)
                      \le C_\delta\exp(-c_\delta n),                  \tag{6}
\]
where \(\tau_G\) is the scalar regular trace.
To sharpen the count of C3049 v2 (6), record the weak order of the \(2q\) displacements in a contributing word of \((Z^*Z)^q\) for \(1\le q\le n/2\).
Use any fixed order of the images in case 1.
There are at most \((2q)^{2q}\) records.

For a fixed record there are \(r\le q\) classes of multiplicity at least two.
Their displacements can be assigned in at most \(\binom n r\le\binom n q\) ways since their order is already prescribed.
In case 1 a singleton is impossible, by examining its support.
In case 2 restrict the product to one infinite cycle meeting the support of \(x\), and identify it with the integers in the direction of the permutation.
In decreasing order of displacement every singleton is forced by the displacements already processed.
Its last occupied coordinate must be the last nonidentity coordinate of their product in the original order, with the original signs.
Indeed all smaller translates vanish there and above, in the sense of having identity entries.
At that coordinate inserting the singleton into a product equal to the identity would give a conjugate of a nonidentity element.
An empty preceding support therefore precludes a singleton.
This argument uses no commutation within any lamp.

On taking absolute values of phases the upper spectral mass is thus at most
\[
   \frac{(2q)^{2q}\binom n q}{\delta^{2q} n^{2q}}
            \le\left(\frac{4e q}{\delta^2 n}\right)^q ,
\]
using \(\binom n q\le(en/q)^q\) from the binomial expansion at \(q/n\).
Taking \(q=\lfloor\delta^2 n/(8e)\rfloor\) when positive proves (6), after increasing the constant for small \(n\).

Suppose now that \(F=\sum_{i=1}^{r_0} C_i x_i\) is a \(k\) by \(w\) matrix sum with \(r_0\le m\),
\[
                 \kappa I\le \sum_i C_i C_i^*\le I,\qquad \kappa>0.
\]
Let \(h_j\), \(1\le j\le n\), fix the tuple and give (6) on every \(x_i x_l^{-1}\), \(i\ne l\).
Then
\[
   \tau\mathbf1_{[0,\kappa/2]}
            \left(n^{-1}\sum_{j=1}^n h_j(F F^*)\right)
                                \le C\exp(-c_1 n)                     \tag{7}
\]
with positive constants depending only on \(k,w,m,\kappa\).
Indeed the diagonal is \(\sum_i C_i C_i^*\).
Each other term has the form \(C_i Z C_l^*\) with \(Z\) from (6) with all phases one, amplified to \(w\) copies.
Split at \(\delta=\kappa/(4m^2)\).
The low part has norm at most \(\delta\), since the coefficient norms are at most one.
The high part has rank at most \((w/k) C_\delta\exp(-c_\delta n)\) with divisor \(k\).
On the intersection of the kernels of the high parts the quadratic form is at least \(3\kappa/4\) on unit vectors.
This proves (7) by codimension.

### Normalizing first on the finite orbits of the full group

A lamp function has finite orbit precisely when each of its finitely many occupied sites has finite orbit, by taking the union of supports.
This works for any subgroup of permutations.
It gives \(K=(\bigoplus_{\Omega_f} B_0)\rtimes J\) for the finite-orbit sites \(\Omega_f\), since the \(J\)-action commutes with the permutations.
Multiplication on the left first removes \(J\), then the finite-orbit coordinates, giving the representatives in the statement.
The same reasoning applies to \(K'\).
In particular \(K\le K'\).

Use the proof of C2980 v2 for its last normalization, up to cancellation of the invariant factor.
Let \(I_0\) be a list of inverse words averaging the coefficient tuple orbit uniformly and containing the empty word.
Take one inverse word per image, possible by finiteness of the permutation image.
Take
\[
         R^2=m\sum_{u\in I_0}u(E_K X),\qquad R\ge0 .
\]
This is an invariant injective normalizer, with
\[
     X=R P R,\qquad P=B B^*\le I,\qquad B=\sum_i B_i g_i,
          \qquad B_i\in M_{k,w}(\mathcal N(K)).
\]
The bounded factorization and cancellation in C2980 v2 give the same finite tuple property, the exact identity for \(P\) with the same \(d,\eta\) and
\[
                         E_K P=\sum_i B_i B_i^*\ge\kappa I
\]
for some \(\kappa>0\).
For this last step the inverse word average of \(E_K P\) equals \(I/(m|I_0|)\).
The quadratic inequality passes to \(E_K P\), and the inverse step as in C2987 (5)–(6) gives the bound using the maximum length in \(I_0\).
Injectivity of \(P\) follows as well from \(X=R P R\), since \(X,R\) are units of the affiliated algebra.
No ratio tests of C2980 v2 are used for these assertions.
Since \(R\) is invariant and over \(K'\), (2) also holds for \(P\) with \(Y_1=E_{K'}(aP)\) in place of \(Y\), by cancellation on the two sides.

The original \(Y\) has finite \(\langle c\rangle\)-orbit.
Indeed split each \(a g_i\) into the product of its parts on the finite and infinite \(c\)-cycles.
Group terms of \(aA\) by the latter parts, absorbing the finite parts into the coefficients on their left.
These new coefficients are over \(K'\) and have finite tuple orbit under \(c\), by the original finite tuple orbit and finite support on the finite cycles.
Expectation retains exactly the pairs with the same infinite part.
If every finite cycle on sites is odd, every group element of \(K'\) has odd period.
For a period \(2^l h\) of \(Y\), \(h\) odd, the Fourier coefficients are constant along the \(c^{2^l h}\)-orbits there.
These coincide with the \(c^h\)-orbits, proving the automatic second condition in (2).

### Normalizing again for the even powers

Apply the same grouping to \(aB\), obtaining
\[
        aB=\sum_{i=1}^{r_0} E_i z_i,\qquad
          Y_1=\sum_i E_i E_i^*,\qquad aP\le mY_1.
\]
Here \(r_0\le m\), the \(z_i\) are distinct positions on infinite \(c\)-cycles and \(E_i\) are over \(K'\).
Choose a positive integer \(l\) such that \(\rho=c^{2l}\) fixes the \(E_i\).
This also fixes \(Y_1\).
The matrix \(Y_1\) is injective by the displayed comparison.
Set
\[
    C_i=m^{-1/2}Y_1^{-1/2}E_i,\qquad F=\sum_i C_i z_i,\qquad
         A_0=F F^*=\tfrac1m Y_1^{-1/2}(aP)Y_1^{-1/2}.
\]
The products are in the affiliated algebra, and the sums give \(\sum_i C_i C_i^*=I/m\) and \(0<A_0\le I\), where strict positivity means injectivity.
The upper bounds follow by congruence, or by the bounded factorization of C2986.
Thus the coefficients are bounded and fixed by \(\rho\).
Each nonidentity ratio of the \(z_i\) meets an infinite cycle of \(\rho\), so its successive images give case 2 of (6).
Now (7) gives C3051 (1) for \(A_0,\rho\) with exponent one.

For the other input use the unitary \(W\) in
\[
           (aP)^{1/2}Y_1^{-1/2}=\sqrt m\,W A_0^{1/2}.
\]
All square factors here are affiliated units.
As \(Y_1\) is fixed by \(\rho\), cancellation gives
\[
    (\rho(aP))^{1/2}(aP)^{-1/2}
          =(\rho W)(\rho A_0)^{1/2} A_0^{-1/2}W^* .
\]
The absolute logarithmic integral for the left side is at most \(2l\eta\le2ld\) by C3048 (3), since \(cP=P\).
C3051 (2) with \(\alpha=0\) therefore gives \(A_0\in\mathcal G_1\).
It follows by the polar formula that \(Z=(aP)^{1/2}Y_1^{-1/2}\in\mathcal G_1\).

By the odd period in (2),
\[
         (c^h(aP))^{1/2}(aP)^{-1/2}=(c^h Z)Z^{-1}\in\mathcal G_1 .
\]
The change from \(c^h(aP)\) to \(c(aP)\) is a translate of a change by an even power, in \(\mathcal G_0\) by C3048 (3).
Thus
\[
                    (bP)^{1/2}(aP)^{-1/2}\in\mathcal G_1 .            \tag{8}
\]
The polar product calculation in the proof of C3052 now gives the first two memberships in (4), before using any moment hypothesis on \(P\).

### Finding disjoint translates along one path

Let \(E\) be the union of the supports of the \(g_i\), and \(b_0\) the size of the tuple orbit of the \(B_i\).
If \(E\) is empty then \(P=E_K P\ge\kappa I\) and its moments are immediate.
Otherwise each site in \(E\) has infinite \(\Gamma\)-orbit.
For any \(n\ge1\) there is a path
\[
  w_0=e,\qquad w_{j+1}=w_j d_j,\qquad d_j\in\{e,a^{-1},b^{-1}\},
                        \qquad 0\le j<L,\qquad L\le C_0 n^2
\]
having \(n\) selected times with pairwise disjoint sets \(w_j E\) and a common translated tuple \((w_j B_i)_i\).
Here \(C_0\) need depend only on \(|E|,b_0\).

To see this take independent uniform letters as in C2983 (8).
At times \(2i,2j\) with \(0\le i<j<N\), intersection of the images of \(E\) implies that the intervening product sends some member of \(E\) to another.
Its distribution is the same in either multiplication order by reversal of the independent letters.
C2983 (8) bounds the probability by \(|E|^2(1+(j-i)/18)^{-1/2}\).
Thus the expected number of intersecting pairs is at most \(C_2 |E|^2 N^{3/2}\) with an absolute constant.
Select each of these \(N\) times independently with probability \(p=\lambda/\sqrt N\), for \(\lambda>0\) at most one with \(C_2 |E|^2\lambda\le1/2\).
The expected number selected minus the expected number of intersecting selected pairs is at least \(\lambda\sqrt N/2\).
In some realization, deleting at most one time per such pair gives at least that many pairwise disjoint images.
Take \(N=\lceil(2n b_0/\lambda)^2\rceil\).
A common tuple image occurs at least \(n\) times, proving the assertion.

On these selected translates of \(P\) the diagonal sum is a translate of \(E_K P\), hence at least \(\kappa I\).
For each ratio the selected images have disjoint supports.
Thus the average \(S\) over just these times satisfies (7), with the common translated coefficients used for every term.

### A weaker weight on the original Gram

In C3051's column argument take all \(L+1\) rows
\[
                       (w_j P)^{1/2}P^{-1/2}
\]
and write \(B_*\) for the column.
The Gram after right multiplication by \(P^{1/2}\) dominates \(n S\) since all selected times occur.
The proof of C3051 (4) therefore gives, for large \(t\),
\[
          \tau\mathbf1_{[0,e^{-t}]}(P)
              \le C\exp(-c_1 n)
                    +\tau\mathbf1_{(t/4,\infty)}(\log|B_*|).         \tag{9}
\]
Each next row is obtained by left multiplication by the \(w_j\)-translate of
\[
               D_u=(uP)^{1/2}P^{-1/2},\qquad u=d_j.
\]
The three possible \(D_u\) lie in \(\mathcal G_1\) by (4) for the generators, inversion and translation.
Set
\[
       F_*(v)=\sum_{u=e,a^{-1},b^{-1}}
               \tau\mathbf1_{(v,\infty)}
                      \left(\tfrac12\log(I+|D_u|^2)\right) .
\]
This is integrable with weight \(1/\log(e+v)\) as in C3051.
The proof of C3051 (5) with \(M=L+1\) gives
\[
          \int_r^b\tau\mathbf1_{(t/4,\infty)}(\log|B_*|)\,dt
                  \le 6M\int_{r/(8M)}^b F_*(v)\,dv .
\]
Indeed each adjoining factor can be clipped separately.
Its rank cost is bounded by \(F_*(b)\), and its compressed logarithmic increment above \(r/(8M)\) costs at most the integral of \(F_*\) over the displayed interval.
No identity of the laws of consecutive changes is needed.

Now on \(r=\exp(2^j)\le t\le b=\exp(2^{j+1})\) choose \(n=\lceil 3\log b/c_1\rceil\) and the associated path.
The integral of the first term of (9) is at most \(C b^{-2}\).
In the second \(M\le C_3 2^{2j}\), and \(r/(8M)\ge\exp(2^{j-1})\) for large \(j\).
Multiplying by the weight \(1/(\log(e+t))^3\) thus costs at most
\[
          C_4\,2^{-j}\int_{\exp(2^{j-1})}^{\exp(2^{j+1})} F_*(v)\,dv .
\]
These bounds sum by the weighted integrability of \(F_*\) and bounded overlap.
This proves \(P\in\mathcal G_3\) and completes (4).
C3052 applies by (8), proving (3).
For the comparison of the original moments use C2986 (4) with \(X\le m E_K X\), the common zero kernel, \(E_K P\ge\kappa I\) and all positive moments below one of \(-\log P\).

### The case of the nonnegative lamp stabilizer

For the stated positions in the action of C3049 v2, \(c\) fixes \(X\) and moves the height-one sites of \(aA\) in infinite cycles.
It fixes the other occupied sites in \(aA\), the line and \(J\).
Hence (2) holds with \(h=1\), and one can use \(l=1\) at the second normalization.
The coefficient tuple is invariant under \(\Gamma\), so use just \(I_0=\{e\}\) and \(\kappa=1/m\).
In particular all constants through the bound for \(A_0\) in \(\mathcal G_1\) depend only on \(k,w,m,d\).
The weighted tail integrals for (8) and the two generator changes are then bounded with the same dependence.
Indeed inversion and translation preserve the absolute logarithmic tail, a two-factor product costs at most twice the sum by C3052, and the polar product has ordinary cost \(\eta\le d\).
The scalar \(e^d\), fixed scalar rescalings in the two normalizations of the relative factors and taking the square root in the proof of C3052 have bounded costs with these parameters.

Finally every nontrivial ratio of the original positions meets an infinite cycle of \(a\), since the shift increases the height on both orbits by one.
Use case 2 of (6) for the powers of \(a\) to get (7) for consecutive translates of \(P\) with uniform constants.
C3051 (2) with \(\rho=a,\alpha=1,\epsilon=1\) now gives (5) directly.

The proof uses the fixed relative trace and average estimates, the inverse walk bound and the order count on one cycle.
It needs no condition that the additional automorphisms preserve the parts of the site set used in grouping the rows.

## Current assessment

[Selected decision](#decision-reviewed-odd-period)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-02T08:26 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Full polar loss for a Gram fixed by the displacement and an odd period after restriction of its successor. Weighted integrability for arbitrary permutation actions and a stronger uniform estimate at nonpositive heights in the action with the nonnegative lamp stabilizer. |
| argument | [Argument](#argument) | Exponential estimates by ordered subsets of displacements, normalization on the finite cycles, comparison at even powers, packing along one path and the weighted trace rule. |
| dependency | [C3048](Yin_C_A3048_v1.md#decision-reviewed-successor-swap) | Change of square roots along the even powers and the equality cases for the polar factors. |
| dependency | [C3049 v2](Yin_C_A3049_v2.md#decision-reviewed-even-powers) | Singleton count on one line and the action on the coset orbit. |
| dependency | [C3051](Yin_C_A3051_v1.md#decision-reviewed-successive-averages) | Moment estimate (2) and the column argument for (4) and (5), applied also to paths with several types of steps. |
| dependency | [C3052](Yin_C_A3052_v1.md#decision-reviewed-common-cuts) | Groups of relative changes with weighted integrals, the two generator estimates and full polar loss at the critical weight. |
| dependency | [C2980 v2](Yin_C_A2980_v2.md#decision-reviewed-coset-count) | Invariant normalization, the two polar factors and the bound on their loss. |
| dependency | [C2983](Yin_C_A2983_v1.md#decision-reviewed-inverse-word) | Estimate (8) on transition probabilities for the inverse walk. |
| dependency | [C2986](Yin_C_A2986_v1.md#decision-reviewed-relative-formula) | Bounded comparison and the transfer of logarithmic moments below one. |
| dependency | [C2987](Yin_C_A2987_v1.md#decision-reviewed-orbit-loss) | The inverse step applied to the finite-orbit restriction after normalization. |
| support | [C2985](Yin_C_A2985_v1.md#decision-reviewed-site-tail) | Description of the subgroup and representatives on finite and infinite site orbits. |

### Decision reviewed-odd-period

| Field | Value |
| --- | --- |
| date | 2027-01-02T08:31 |
| status | proved |
| reason | Counting ordered subsets gives exponential concentration for the powers on an infinite cycle. The two normalizations give the critical weight for the relative change, and the path of disjoint images supplies a weaker weight for the original Gram. R3048 verifies the polar conclusion and the uniform special case including arbitrary noncommuting lamp values. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Full polar loss for a Gram fixed by the displacement and an odd period after restriction of its successor. Weighted integrability for arbitrary permutation actions and a stronger uniform estimate at nonpositive heights in the action with the nonnegative lamp stabilizer. |
| argument | [Argument](#argument) | Exponential estimates by ordered subsets of displacements, normalization on the finite cycles, comparison at even powers, packing along one path and the weighted trace rule. |
| dependency | [C3048](Yin_C_A3048_v1.md#decision-reviewed-successor-swap) | Change of square roots along the even powers and the equality cases for the polar factors. |
| dependency | [C3049 v2](Yin_C_A3049_v2.md#decision-reviewed-even-powers) | Singleton count on one line and the action on the coset orbit. |
| dependency | [C3051](Yin_C_A3051_v1.md#decision-reviewed-successive-averages) | Moment estimate (2) and the column argument for (4) and (5), applied also to paths with several types of steps. |
| dependency | [C3052](Yin_C_A3052_v1.md#decision-reviewed-common-cuts) | Groups of relative changes with weighted integrals, the two generator estimates and full polar loss at the critical weight. |
| dependency | [C2980 v2](Yin_C_A2980_v2.md#decision-reviewed-coset-count) | Invariant normalization, the two polar factors and the bound on their loss. |
| dependency | [C2983](Yin_C_A2983_v1.md#decision-reviewed-inverse-word) | Estimate (8) on transition probabilities for the inverse walk. |
| dependency | [C2986](Yin_C_A2986_v1.md#decision-reviewed-relative-formula) | Bounded comparison and the transfer of logarithmic moments below one. |
| dependency | [C2987](Yin_C_A2987_v1.md#decision-reviewed-orbit-loss) | The inverse step applied to the finite-orbit restriction after normalization. |
| support | [C2985](Yin_C_A2985_v1.md#decision-reviewed-site-tail) | Description of the subgroup and representatives on finite and infinite site orbits. |
| review | [R3048](../audits/reviews/Yin_R_A3048_v1.md#finding) | Independent review of both normalizations, the rank and path bounds, the odd period, the weighted conclusions and their limits. |
