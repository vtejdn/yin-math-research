---
author: Yin
---

# Algebraic functions on any torsion-free abelian subgroup

The delegated researcher for Yin developed this extension of the [cyclic algebraic test of C698](Yin_C_A0698_v1.md#statement) on 15 December 2026 UTC for [A0003](../tasks/Yin_T_A0003_v3.md#contract) and [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract).
The subgroup can be divisible and need not have finite rank.
We keep one polynomial throughout a finite approximation of the measurable choice of its roots.
A Wronskian in one of the resulting circle variables excludes rational roots on almost all parallel circles.
A separate finite extension of the initial coefficient lattice controls specialization of the polynomial.

## Statement

Let \(\mathcal G\) be either of the following classes.

* All discrete groups.
* All torsion-free discrete groups, under the additional assumption that [complex strong Atiyah for torsion-free groups](../tasks/Yin_T_A0001_v1.md#contract) fails.

Assume individual determinant class throughout \(\mathcal G\) in the [omitted-zero convention](../tasks/Yin_T_A0006_v2.md#contract).
Use left convolution, the group trace summed on matrix diagonals as \(\operatorname{tr}\), and \(\operatorname{rk}\) for the trace of the range projection.
For a group \(J\), write \(U_J\) for the affiliated algebra and \(R_K(J), E_K(J)\) for the actual \(*\)-regular closure of \(KJ\) and its rank closure there, as in [C699](Yin_C_A0699_v1.md#statement).
Put \(k=\overline{\mathbb Q}\).
For a torsion-free abelian subgroup \(H\le G\in\mathcal G\), put \(C_H=\operatorname{Frac}(\mathbb C H)\).
Then
\[
           C_H\ \text{is relatively algebraically closed in}\,
                              E_{\mathbb C}(G)\cap U_H.                \tag{1}
\]
In other words, every member of this intersection algebraic over \(C_H\) lies in \(C_H\).
In particular, if the whole intersection is algebraic over \(C_H\), it equals \(C_H\).
We do not exclude transcendental elements.

There is also a quantitative exclusion for approximations over \(k\).
Let \(c_0>0\) be the smaller of \(1/2\) and the [positive product used in C491](Yin_C_A0491_v1.md#recording-the-times-by-permutations-of-independent-bits).
For every \(P\in\mathbb C H[Y]\) irreducible over \(C_H\) of \(Y\)-degree \(r\ge2\) and every \(v\in U_H\) with \(P(v)=0\),
\[
                \operatorname{rk}(g-v)>\varepsilon_r,\qquad
                \varepsilon_r=\frac{c_0}{10000(r+1)}
                              \quad(g\in R_k(G)).                    \tag{2}
\]
The root \(v\) need not be in any rank closure.
There is no bound on the number of group elements or the complex coefficients in \(P\).

We use Fourier transformation on \(H\), so its affiliated algebra consists of the measurable functions on the compact character group \(\widehat H\), finite almost everywhere and identified up to null sets for Haar probability.
The restriction to any finitely generated subgroup is a Haar marginal, by extension of characters as in [C552](Yin_C_A0552_v1.md#intersections-and-countable-groups).
A nonzero member of \(\mathbb C H\) is nonzero almost everywhere, since it is a Laurent polynomial on some finite torus and the zero set assertion there follows by induction and Fubini.
This realizes \(C_H\) in \(U_H\).
The full intersection in (1) is a field by [C699](Yin_C_A0699_v1.md#the-gap-on-a-virtually-abelian-subgroup).

## Argument

### Choosing a direction on a finite torus

Let \(P(z_1,\ldots,z_s,Y)\) be a polynomial irreducible over \(\mathbb C(z_1,\ldots,z_s)\) in \(Y\) of degree \(r\ge2\).
Use \(s\ge1\).
We show that for some coordinate \(z_j=t\), on almost every choice of the other \(s-1\) unit-circle coordinates the resulting polynomial has no root in \(\mathbb C(t)\).
Its leading coefficient and discriminant in \(Y\) also remain nonzero as polynomials in \(t\).

Write \(D_j=\deg_{z_j} P\).
In the field obtained by adjoining a root \(y\) to \(\mathbb C(z_1,\ldots,z_s)\), extend each partial derivative by
\[
                        \partial_j y=-P_{z_j}(z,y)/P_Y(z,y).
\]
This respects the defining relation and the denominator is nonzero by separability.
Form the Wronskian \(W_j\) of the \(2D_j+2\) functions
\[
                        t^a,\quad t^a y\qquad(0\le a\le D_j)
\]
using successive derivatives \(\partial_j^b\) for \(0\le b\le 2D_j+1\) as the rows.
Its entries have polynomial numerators and powers of \(P_Y\) as denominators.

If \(W_j\ne0\), take a polynomial numerator \(T(z,Y)\) after clearing such denominators.
There is an identity
\[
                        U P+V T=\Delta(z)
\]
with polynomial coefficients and \(\Delta\ne0\), by coprimality over the rational function field and clearing denominators.
Exclude the null set of remaining coordinates where \(\Delta\), the constant or leading coefficient in \(Y\), or the discriminant becomes identically zero in \(t\).
A reduced rational root \(A(t)/B(t)\) on such a circle has numerator dividing the specialized constant coefficient and denominator dividing the leading coefficient.
Indeed these divisibilities follow by clearing \(B^r\) and using coprimality.
Thus both degrees are at most \(D_j\).
The listed functions evaluated at the root are linearly dependent over \(\mathbb C\), by the equation \(B y-A=0\).
The specialized derivative formula is ordinary rational differentiation by the nonzero discriminant.
Hence the Wronskian vanishes, forcing \(T\) to vanish at the root, contrary to the identity with \(\Delta\).
This gives the desired direction.

To see that some \(W_j\ne0\), suppose all vanish.
Choose a complex polydisk away from the zero sets of the leading coefficient and discriminant with a holomorphic root \(u(z)\).
For example isolate one simple root by a small circle in the \(Y\)-plane.
The contour formula with numerator \(Y P_Y\) and denominator \(P\) as in [C698](Yin_C_A0698_v1.md#functions-permitting-the-approximation) is holomorphic in all the variables by the locally uniformly convergent power series.
On each coordinate disk with all other variables fixed, the above Wronskian for \(u\) vanishes identically.
Indeed the polynomial numerator is a multiple of \(P\) over the fraction field, giving the identity away from denominator zeros and hence on the polydisk by continuity.

For holomorphic functions of one variable an identically vanishing Wronskian implies dependence over the constants.
We give the argument of [Bostan and Dumas, Theorem 1 and Lemmas 1–3, pp. 1–3](../literature/pdf/BD10--arxiv.pdf#page=1) for the complex field, as checked on 15 December 2026 UTC.
Otherwise take a basis of their span with distinct orders of vanishing at a point, by eliminating successive leading Taylor terms.
No nonzero germ vanishes to infinite order.
The coefficient of the Wronskian at the sum of those orders minus the sum of the derivative orders is the product of the leading coefficients times the Vandermonde determinant on the distinct orders, up to sign.
Indeed the derivatives of the leading monomials give the monic falling factorials as the rows.
This coefficient is nonzero, a contradiction.
Thus on every such disk \(u\) is rational of degree at most \(D_j\), since a relation using only powers of \(t\) is impossible.

For completeness these uniform separate degree bounds give joint rationality.
Use induction on \(s\), the one-variable assertion being immediate.
In the first disk take \(2D_1+1\) distinct values \(t_\ell\).
Each \(u(t_\ell,z')\), with \(z'\) the remaining variables, is rational in \(z'\) by induction.
Over \(\mathbb C(z')\), impose
\[
                     A(t_\ell)=u(t_\ell,z') B(t_\ell)
\]
on two polynomials in \(t\) of degrees at most \(D_1\).
There are fewer equations than unknowns and any nonzero solution has \(B\ne0\).
For \(z'\) avoiding the zero sets of the finitely many denominators and with the specialized \(B\) nonzero, cross multiplication with the one-variable formula for \(u\) gives a polynomial of degree at most \(2D_1\) vanishing at all the \(t_\ell\).
A reduced denominator of the one-variable formula has no zeros in the disk since \(u\) is holomorphic there.
Thus \(u=A/B\) on an open set.
Substitution gives a rational root of \(P\) in all variables, impossible.
This proves the assertion about the Wronskians.

### Approximating a measurable choice of roots

To prove (2), choose a finitely generated \(A\le H\) supporting all coefficients of \(P\).
The constant and leading coefficients and discriminant in \(Y\) are nonzero and hence nonzero almost everywhere on \(\widehat A\).
Outside the exceptional set the \(r\) distinct roots admit a measurable enumeration there.
Indeed use a countable cover by neighborhoods with holomorphic branches as above and at each point take the first applicable neighborhood with its fixed enumeration.
The given \(v\) selects one of these roots almost everywhere, with an index which may depend on the whole character of \(H\).

Approximate the \(r\) indicators of that index in \(L^2(\widehat H)\) by finite Fourier sums.
Pick the index whose coordinate vector in \(\mathbb C^r\) is closest to the vector of the approximating values, breaking ties by the least index.
A wrong choice requires Euclidean error at least \(1/\sqrt2\), so the probability of a wrong choice can be made less than \(\varepsilon_r\).
All the Fourier sums and \(A\) are supported on a single finitely generated \(A'\le H\).
The newly selected root \(v'\) then satisfies
\[
                    v'\in U_{A'},\qquad P(v')=0,\qquad
                            \operatorname{rk}(v'-v)<\varepsilon_r.   \tag{3}
\]
This step approximates a finite-valued index in measure even if the characters used for the approximation introduce additional roots of elements of \(A\).

The group \(A'\) is free abelian of some finite rank \(s\ge1\), since a polynomial of degree at least two over \(\mathbb C\) could not be irreducible.
Choose a basis and clear Laurent powers by a monomial.
The polynomial remains irreducible over \(C_{A'}\) since any factorization there would persist over \(C_H\).
By the preceding direction test we may write
\[
                         A'=\langle h\rangle\times L
\]
with the following property.
For almost every \(\theta\in\widehat L\) the slice \(v'(\,\cdot\,,\theta)\) satisfies a polynomial of degree \(r\) in the unknown, with no rational root over \(\mathbb C(h)\) and with nonzero discriminant there.

### The uniform rank cost

Apply the [finite-orbit construction of C698](Yin_C_A0698_v1.md#intervals-in-group-extensions) with this \(h\) and its respective sequence of periods \(q\) in the two classes.
Use the amalgam
\[
               G*_{A'}\big((K_q\rtimes\langle h\rangle)\times L\big),
\]
where \(K_q\) is the group there carrying the partition into bit strings permuted by \(h\).
This keeps the other variables independent on the second factor.
The normal forms, the list extension selecting the positions and the extra direct factor of C698 all preserve the relevant class.
All comparisons for operators already constructed are preserved by subgroup inclusion.
On every orbit of length \(q\) the model for \(h\) is the shift with a Haar wrap coordinate, now with the independent extra Haar variable \(\theta\).
Such orbits have total trace at least \(c_0\).

Take the projection \(Q\) selecting the first \(\lfloor q/(r+1)\rfloor\) positions in each such orbit.
For almost every fixed \(\theta\) the [algebraic calculation of C698](Yin_C_A0698_v1.md#a-measurable-algebraic-function) gives injectivity of \((1-Q)v' Q\) on \(Q\) in the shift model for almost every wrap, for large \(q\).
Here one can use \(\beta=1/(2(r+1))\) for the selected fraction.
The [holomorphic branch approximation there](Yin_C_A0698_v1.md#functions-permitting-the-approximation) applies with compact sets of total measure \(b\ge1/2\) on each such slice, irrespective of how the roots are chosen.

Write \(b_T(u)=\operatorname{tr}\mathbf1_{(0,u]}(|T|)\) and \(L_-(T)=\int_0^1 b_T(u)\,du/u\).
Use \(H_0(q)=\log q\) in the unrestricted case and \(H_0(q)=(\log q)^3\) in the torsion-free case.
Fix any \(M>0\).
By [C698, (5)](Yin_C_A0698_v1.md#small-singular-values-on-many-directions), the singular count of \((1-Q)v'Q\) up to \(\exp(-M H_0(q))\), normalized on the orbit and averaged over the wrap coordinate, is eventually at least
\[
                         b\beta/40\ \ge\ 1/(160(r+1))
\]
for almost every \(\theta\).
How late the estimate starts can depend on \(\theta\).
The count is measurable by the finite matrices in the shift model.
Fatou's lemma in \(\theta\) and the full orbit proportion therefore give
\[
                 b_{(1-Q)v'Q}(\exp(-M H_0(q)))\ge \frac{c_0}{320(r+1)}
                                                                        \tag{4}
\]
for all sufficiently large \(q\) in this sequence.

If (2) fails for some \(g\), then \(\operatorname{rk}(g-v')<2\varepsilon_r\) by (3).
Replacing \(v'\) by \(g\) in (4) costs at most \(4\varepsilon_r\) by the [positive count comparison of C698](Yin_C_A0698_v1.md#cost-of-a-single-approximation-in-rank), leaving at least \(c_0/(400(r+1))\).
Use the projection \(E\) of that proof on the extra direct factor.
It has trace \(1/(2m)\) with \(m=O(\log q)\) in the unrestricted case, and \(E=1\) in the torsion-free case.
By [C698, (13)](Yin_C_A0698_v1.md#cost-of-a-single-approximation-in-rank) applied to \(E(1-Q)g Q\), there are integral matrices \(B_q\) independent of \(M\) and a threshold dilation \(C_1\ge1\) independent of \(M,q\), with
\[
              L_-(B_q)\ge (M H_0(q)-\log C_1)\frac{c_0\operatorname{tr}E}{400(r+1)}
\]
eventually for each fixed \(M\).
The expression for \(g\) is fixed.
The same graph construction and the circuit bounds in that proof give \(L_-(B_q)=O(1)\) in the unrestricted case and
\[
       L_-(B_q)=O\big(N\log^2(2+N)(1+\log\log(4+N))^4\big),
                         \qquad N=O((\log q)^2)
\]
in the torsion-free case.
These bounds are independent of \(M\), contradicting the lower bound first by taking \(M\) large in the unrestricted case and already with \(M=1\) in the torsion-free case.
This proves (2).

### A finitely generated subgroup for testing factorization

Fix a finitely generated \(A\le H\), a positive integer \(r\), and set
\[
                        B=\{h\in H:h^{r!}\in A\}.
\]
This is a finitely generated subgroup containing \(A\), since the power map is injective on \(H\) and embeds \(B\) into the finitely generated free abelian group \(A\).
For a polynomial \(P\in\mathbb C A[Y]\) of degree \(r\), reducibility over \(C_H\) is equivalent to reducibility over \(C_B\).

Indeed every character \(\chi\) of \(H\) trivial on \(A\) acts by the automorphism \(h\mapsto\chi(h)h\) of \(C_H\), and hence permutes the monic irreducible factors over \(C_H\) after normalization by the leading coefficient.
There are at most \(r\) distinct factors.
Thus the twist by \(\chi^{r!}\) fixes every coefficient of each factor.
The elements of \(C_H\) fixed under all these twists are exactly \(C_B\).
To see this write a fixed element as \(a/b\) with \(a,b\in\mathbb C H,\ b\ne0\).
Split the two group-ring sums into parts \(a_j,b_j\) on finitely many distinct cosets \(h_j B\).
Then
\[
                    \sum_j \chi(h_j^{r!})\big(a_j-(a/b)b_j\big)=0
\]
for every \(\chi\) as above.
The \(h_j^{r!}\) represent distinct elements of \(H/A\), whose characters separate them by extension from cyclic subgroups.
The displayed characters of \(\widehat{H/A}\) are linearly independent by Haar orthogonality, also with coefficients in the complex vector space \(C_H\) by choosing a basis for their finite coefficient span.
For any \(j\) with \(b_j\ne0\), \(a/b=a_j/b_j\in C_B\) by canceling the common coset representative.
The reverse inclusion is immediate.
This proves the equivalence on factorization.

Consequently, for fixed finite coefficient supports in \(A\) and nonzero leading coefficient, irreducibility over \(C_H\) is open in the usual complex coefficient topology.
Choose a basis of \(B\) and multiply by a fixed monomial clearing the negative powers for all those supports.
The question becomes irreducibility in \(Y\) over the fraction field of a polynomial ring.
By [Gauss's lemma and its consequences](../literature/pdf/Hun74.pdf#page=188) any factorization with both \(Y\)-degrees positive can be taken in that polynomial ring, absorbing the content into a factor.
Indeed [Hungerford, III, Theorem 6.14, p. 164](../literature/pdf/Hun74.pdf#page=190) gives unique factorization of the coefficient ring, and Lemmas 6.11–6.13 on pp. 162–164 give the passage for the primitive part.
We checked these statements and the clearing of factors on those pages on 15 December 2026 UTC.
The degree in each coordinate of either factor is at most the corresponding degree of the product.
If reducible polynomials approach one of degree \(r\) in \(Y\), take a subsequence with fixed positive \(Y\)-degrees of the two factors, summing to \(r\).
Normalize both coefficient vectors to length one and take convergent subsequences in the fixed degree bounds.
The product of the limits is nonzero, so the scalar removed in normalizing the product converges to a nonzero scalar along a further subsequence.
The limiting product still has degree \(r\) in \(Y\), so neither factor can have lost any \(Y\)-degree.
This proves the claimed openness.

### Passage from complex coefficients

Suppose (1) fails for \(f\).
Take its minimal polynomial over \(C_H\) and clear denominators, obtaining an irreducible \(P\in\mathbb C A[Y]\) over \(C_H\) of degree \(r\ge2\) for some finitely generated \(A\le H\).
Choose \(\delta>0\) with \((4r+4)\delta\le\varepsilon_r\), and \(a\in R_{\mathbb C}(G)\) with \(\operatorname{rk}(a-f)\le\delta\).
In \(\Omega=G*_{H}G\), the two copies satisfy
\[
                   \operatorname{rk}(a_1-a_2)\le2\delta,\qquad
                   \operatorname{rk}(P(a))\le r\delta .
\]
The common \(f\) gives the first inequality.
For the second use Horner's rule with the coefficients on the left, paying at most \(\delta\) in rank at each multiplication.

Apply [the real parameter specialization of C698](Yin_C_A0698_v1.md#real-parameters-and-specialization) to these two expressions, now with the finitely many coefficient labels in \(A\).
It uses [C489](Yin_C_A0489_v1.md#statement) or [C491, part 3](Yin_C_A0491_v1.md#statement) on \(G,\Omega\), with no assumption that the amalgamating subgroup is cyclic.
More explicitly, ranks of the regular expressions are differences of ranks of polynomial graph systems up to constants.
Those matrix ranks converge along nearby real algebraic tuples satisfying the original relations over \(k\), by their simultaneous maximality there at the original tuple and lower semicontinuity.
The construction of such tuples by specializing a real transcendence basis and a simple real root applies to this finite list of coefficients.
Use the openness proved above for \(P\).
We obtain \(g\in R_k(G)\) and \(P'\in k A[Y]\), still irreducible over \(C_H\) of degree \(r\), with
\[
            d=\operatorname{rk}(g_1-g_2)\le3\delta,\qquad
                       \operatorname{rk}(P'(g))\le(r+1)\delta .       \tag{5}
\]

The [graph correction of C698](Yin_C_A0698_v1.md#recovering-a-measurable-algebraic-function-after-specialization) gives \(u\in U_H\) with \(\operatorname{rk}(g-u)\le d\).
For clarity the graph projection \(D\) of \(g\) has trace one, and its two copies have meet of trace \(1-d\).
For \(V=s(\mathbb E_H(D_1\wedge D_2))\), [C417, (13)](Yin_C_A0417_v1.md#two-copies-give-the-closest-subgroup-subspace) gives \(\operatorname{rk}(D-V)=d\).
If \(s_0\) is the dimension of the first-coordinate image of \(V\), then \(s_0\ge\operatorname{tr}(D\wedge V)\).
Removing its vertical part and filling the missing domain by the horizontal graph costs at most
\[
                           \operatorname{tr}V+1-2s_0\le d
\]
in rank distance.
These measurable operations on two-dimensional fibers over \(\widehat H\) give the graph of \(u\).
The distance of the two graphs is twice the rank of the operator difference as in [C699](Yin_C_A0699_v1.md#the-formula-with-three-copies), proving the estimate.

By (5) and Horner's rule, \(\operatorname{rk}(P'(u))\le(4r+1)\delta\).
Change \(u\) on the set where that equation fails to a measurable root of \(P'\), available over \(\widehat A\) by the earlier enumeration.
The resulting \(v\in U_H\) satisfies \(P'(v)=0\) and \(\operatorname{rk}(g-v)\le(4r+4)\delta\le\varepsilon_r\), contrary to (2).
This proves (1).

In particular, failure of (1) or of (2) under the other class assumptions gives a finitely generated group in that class with an injective positive integral Gram matrix of determinant zero by [C461](Yin_C_A0461_v1.md#any-jump-and-an-injective-matrix-of-determinant-zero).
The proof of (1) uses the measurable choice of roots only after specialization.
It requires no finite-rank or direct-summand assumption on the initial coefficient subgroup \(A\).

## Current assessment

[Selected decision](#decision-reviewed-abelian-algebraic-functions)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-15T23:06 |
| status | open |
| reason | The slice and factorization arguments remove finite generation and a chosen free basis of the ambient subgroup. The two class assumptions, rank error and finite subgroup reduction need review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Relative algebraic closure and uniform separation of any measurable root, including nonfree torsion-free abelian subgroups. |
| argument | [Argument](#argument) | Slice selection by Wronskians, approximation in measure of the index of a branch, passage to one estimate on the torus, and the two changes of coefficients. |
| argument | [Rank cost](#the-uniform-rank-cost) | The quantitative inequality and the order of the measure, period and complexity comparisons. |
| argument | [Specialization](#passage-from-complex-coefficients) | Specializing finite data and two rank bounds while retaining irreducibility over the entire fraction field. |
| dependency | [C698](Yin_C_A0698_v1.md#statement) | The cyclic construction, injectivity on intervals, rates for algebraic branches, costs and the two graph and specialization arguments. |
| dependency | [C699](Yin_C_A0699_v1.md#the-gap-on-a-virtually-abelian-subgroup) | The field property and the [rank distance of graphs](Yin_C_A0699_v1.md#the-formula-with-three-copies). |
| dependency | [C491](Yin_C_A0491_v1.md#statement) | Torsion-free orbit weights, circuits and maximality of parameter ranks under both hypotheses there. |
| dependency | [C552](Yin_C_A0552_v1.md#intersections-and-countable-groups) | Extension of characters from subgroups. |
| dependency | [Hungerford](../literature/pdf/Hun74.pdf#page=188) | III, Lemmas 6.11–6.13 and Theorem 6.14, for the primitive factors and unique factorization over a polynomial ring. |
| dependency | [C489](Yin_C_A0489_v1.md#statement) | Parameter ranks in the unrestricted case. |
| dependency | [C417](Yin_C_A0417_v1.md#two-copies-give-the-closest-subgroup-subspace) | Numerical identity (13) for the correction. |
| dependency | [C461](Yin_C_A0461_v1.md#statement) | Injective positive integral Gram test on a finitely generated group. |
| support | [Bostan and Dumas](../literature/pdf/BD10--arxiv.pdf#page=1) | Theorem 1 and Lemmas 1–3 for the Wronskian argument, given in the case needed here. |

### Decision reviewed-abelian-algebraic-functions

| Field | Value |
| --- | --- |
| date | 2026-12-15T23:18 |
| status | proved |
| reason | The twists permute finitely many monic irreducible factors, which bounds the roots of group elements needed in the coefficient field. The positive spectral proportion is uniform in the measurable root and survives averaging in the other variables. I accept the result with the additional hypothesis on the torsion-free class. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Relative algebraic closure and uniform separation of any measurable root, including nonfree torsion-free abelian subgroups. |
| argument | [Argument](#argument) | Slice selection by Wronskians, approximation in measure of the index of a branch, passage to one estimate on the torus, and the two changes of coefficients. |
| argument | [Rank cost](#the-uniform-rank-cost) | The quantitative inequality and the order of the measure, period and complexity comparisons. |
| argument | [Specialization](#passage-from-complex-coefficients) | Specializing finite data and two rank bounds while retaining irreducibility over the entire fraction field. |
| dependency | [C698](Yin_C_A0698_v1.md#statement) | The cyclic construction, injectivity on intervals, rates for algebraic branches, costs and the two graph and specialization arguments. |
| dependency | [C699](Yin_C_A0699_v1.md#the-gap-on-a-virtually-abelian-subgroup) | The field property and the [rank distance of graphs](Yin_C_A0699_v1.md#the-formula-with-three-copies). |
| dependency | [C491](Yin_C_A0491_v1.md#statement) | Torsion-free orbit weights, circuits and maximality of parameter ranks under both hypotheses there. |
| dependency | [C552](Yin_C_A0552_v1.md#intersections-and-countable-groups) | Extension of characters from subgroups. |
| dependency | [Hungerford](../literature/pdf/Hun74.pdf#page=188) | III, Lemmas 6.11–6.13 and Theorem 6.14, for the primitive factors and unique factorization over a polynomial ring. |
| dependency | [C489](Yin_C_A0489_v1.md#statement) | Parameter ranks in the unrestricted case. |
| dependency | [C417](Yin_C_A0417_v1.md#two-copies-give-the-closest-subgroup-subspace) | Numerical identity (13) for the correction. |
| dependency | [C461](Yin_C_A0461_v1.md#statement) | Injective positive integral Gram test on a finitely generated group. |
| support | [Bostan and Dumas](../literature/pdf/BD10--arxiv.pdf#page=1) | Theorem 1 and Lemmas 1–3 for the Wronskian argument, given in the case needed here. |
| support | [BD10](../audits/literature/BD10/Yin_U001.md#bd10-u001) | Additive remainder for a vanishing falling factorial in the proof of Lemma 3. |
| support | [C419](Yin_C_A0419_v1.md#random-rows-and-rational-functions) | Earlier separate rationality comparison by interpolation, with the direct holomorphic calculation here. |
| review | [R654](../audits/reviews/Yin_R_A0654_v1.md#finding) | Independent review of both assertions and the conditional divergence, including the use of original sources. |
