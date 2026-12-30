---
author: Yin
---

# Simultaneous coordinate choices for local rank tests over a complex division ring

I obtained this lemma for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#route) on 30 December 2026 UTC.
The incidence calculation in [C2504](Yin_C_A2504_v1.md#statement) counts edges on which two scalar variables determine each other.
For larger blocks I need to assign several coordinates to the ends of each edge.
The choice for an edge must work in every local equation in which it occurs.

## Statement

Let \(D\) be any division ring with \(\mathbb C\) in its center.
Use column vectors and right subspaces, with dimension and matrix rank over \(D\).
Fix a finite-dimensional complex subspace \(V\subset D\) containing one, and an integer \(b\ge1\).
In dimensions at most \(b\), call a subspace admissible for \(V\) if it has a basis matrix with entries in \(V\).
A coordinate set \(P(W)\) for \(W\le D^k\) is a set of \(\dim W\) indices on which projection gives an isomorphism \(W\to D^{\dim W}\).

Take a fixed finite list of tests.
A test specifies a direct sum of input blocks of sizes at most \(b\), a matrix \(M_0\) on this input, and finitely many matrices \(M_i\) of the same size, all over \(D\).
For a positive integer \(q\) it uses any matrix
\[
                     M=M_0+q\sum_i z_i M_i,\qquad z_i\in\mathbb Z .
\]
For all sufficiently large \(q\) one can choose \(P(W)\) for **every** subspace admissible for \(V\) in the indicated dimensions so that all tests satisfy
\[
  \boxed{\quad
   \dim M\Big(\bigoplus_j W_j\Big)
      \ \ge\ r(M_0)-r\big(M_0|_{P^c}\big),
       \qquad P=\bigsqcup_j P(W_j).
  \quad}                                                               \tag{1}
\]
Here the restriction on the right keeps the columns outside \(P\).
The \(W_j\) are arbitrary admissible subspaces of the respective blocks, repetitions allowed.
The same coordinate choice works independently of the test, the other subspaces and the integers \(z_i\).

We will also use the following closure property.
For any fixed bounds on the shapes there is a finite-dimensional complex subspace \(V'\subset D\) containing \(V\) such that every kernel of a matrix over \(V\) is admissible for \(V'\), using the relevant ambient dimension bound.
For every invertible square matrix over \(V\) of the bounded shapes, each entry of its inverse can be written \(a c^{-1}\) with \(a,c\in V'\), \(c\ne0\).
The same fraction assertion holds for all entries of the basis matrix of \(W\) normalized to the identity on **any** coordinate set for \(W\), for all the \(W\) admissible for \(V\) in bounded dimensions.

## Argument

### Fractions with scalar parameters

Use any ultrafilter and write \(K\) and \(E\) for the corresponding ultrapowers of \(\mathbb C\) and \(D\).
They are a field and a division ring by componentwise inversion on a set in the ultrafilter.
The field \(K\) is algebraically closed by componentwise root selection.
There is an embedding
\[
                    R=D\otimes_{\mathbb C}K\ \subset\ E.                \tag{2}
\]
Indeed a fixed finite complex linearly independent list in \(D\) stays independent over \(K\), by testing its scalar relations componentwise.

The nonzero elements of \(R\) have common nonzero right multiples in \(R\).
For \(a,c\ne0\) take all scalar coefficients in two finite tensor expressions for them.
Let \(L_j\) be the complex span of the monomials of degree at most \(j\) in these coefficients, including one.
Its dimension grows at most polynomially.
Left multiplication by \(a,c\) maps the right \(D\)-space \(D\otimes L_j\) injectively into \(D\otimes L_{j+1}\).
For some \(j\) one has \(2\dim_{\mathbb C} L_j>\dim_{\mathbb C}L_{j+1}\).
The two images intersect nontrivially.
Thus the elements \(a c^{-1}\) with \(a,c\in R,\ c\ne0\) form a division subring \(F\) of \(E\).
Indeed common right multiples give common denominators and rewrite \(c^{-1}a\) as a right fraction, and inversion of a nonzero fraction interchanges the entries.

This proves the closure assertion as follows.
If no \(V'\) works, index counterexamples by all finite-dimensional complex enlargements of \(V\), taking an ultrafilter containing every tail for inclusion.
One of the stated failures and a fixed shape persist along this ultrafilter, including a fixed pivot set in the normalization case.
All original bounded matrices over \(V\) now have entries in \(R\).
For a subspace take one basis over \(V\) in the sense of the statement before forming this matrix.
Gaussian elimination over \(F\) computes inverses, normalized bases and kernel bases, with the same ranks over \(E\).
For a kernel basis clear common right denominators separately on each column to get entries in \(R\).
For entries of inverses and normalized bases keep the two parts of the right fractions in \(R\).
Only finitely many fixed elements of \(D\) occur as tensor coefficients of all these data.
Their span together with \(V\) is contained in the indexing enlargements on a tail.
The required identities, nonzero denominators and basis assertions hold componentwise on a set in the ultrafilter, since ranks in fixed sizes are tested by finitely many elimination steps.
This contradicts the selected failures.

### An auxiliary valuation

For each \(q\ge2\) take a prime power \(p^e\) dividing \(q\) of largest numerical value, with \(e\) the exponent at that prime.
Use a valuation \(v_q\) on \(\mathbb C\) extending the ordinary additive \(p\)-adic valuation divided by \(e\).
Use one fixed transcendence basis over \(\mathbb Q\) and on the rational function field in that basis give a polynomial the minimum value of its coefficients.
This is multiplicative by reduction of polynomials of minimum value zero and extends by quotients.

For clarity, to extend to \(\mathbb C\) take a maximal local subring dominating this valuation ring, ordered by inclusion with contraction of maximal ideals.
It exists by unions of chains.
For such a ring \(B\) with maximal ideal \(\mathfrak m\), if \(t\in\mathbb C^\times\) is outside \(B\), then \(\mathfrak m B[t]=B[t]\) since otherwise localization at a maximal ideal above \(\mathfrak m\) enlarges it.
Writing one as a polynomial in \(t\) with coefficients in \(\mathfrak m\) and dividing by its highest power of \(t\) gives a monic equation for \(t^{-1}\) after division by a unit.
Thus \(B[t^{-1}]\) is module finite and its ideal generated by \(\mathfrak m\) is proper.
Indeed if generators were obtained from themselves by a matrix over \(\mathfrak m\), subtracting this matrix from the identity would give an invertible matrix killing the generators.
Maximality now gives \(t^{-1}\in B\).
So \(B\) is a valuation ring, inducing the original valuation ring on the rational function field because the inverses of excluded elements there remain nonunits.
The ordered group of values can be taken in \(\mathbb Q\) with the chosen normalization, since a polynomial relation for each nonzero algebraic element forces the minimum term value to occur at least twice.
This identifies an integral multiple of its value with a difference of base values.

We have
\[
       v_q(q)=1,\qquad v_q(z)\ge0\ (z\in\mathbb Z),\qquad
       v_q(c)\longrightarrow0\quad(c\in\mathbb C^\times\text{ fixed}).  \tag{3}
\]
Use \(+\infty\) at zero.
In fact the chosen \(p^e\) tends to infinity since only finitely many integers have all prime power divisors bounded by a fixed constant.
The last assertion first follows for a fixed rational function, since its finitely many nonzero rational coefficients have nonzero valuations at only finitely many primes, where division by \(e\) gives convergence to zero.
Use the same minimum term argument on a fixed algebraic equation for the general case.

On any sequence \(q\to\infty\) take a nonprincipal ultrafilter on the sequence.
On \(K^\times\) take the ultraproduct of the \(v_q\) modulo the convex subgroup of values tending to zero along the ultrafilter.
The resulting valuation \(v\) is trivial on the fixed \(\mathbb C^\times\) and gives value one to the sequence of moduli.
Denote its residue field by \(k\).
There is a \(\mathbb C\)-embedding \(k\to K\).
Lift a transcendence basis to the valuation ring, where its lifts are still algebraically independent by reduction.
Extend the resulting embedding of rational function fields by algebraic closedness of \(K\), adjoining algebraic elements by root selection and taking a maximal partial extension.
In particular \(D\otimes_{\mathbb C} k\) is a domain by (2).

For \(a\in R\) expand in a fixed complex basis of \(D\) and take the minimum \(v\) of the scalar coefficients.
This value is unchanged by switching the basis, since the finite coordinate conversions use fixed complex numbers.
It satisfies the ultrametric inequality and is multiplicative.
Indeed for two nonzero elements first scale each by a central coefficient inverse to minimum value zero and reduce in \(D\otimes k\).
Their reductions and hence their product are nonzero.
This extends \(v\) to \(F\) by
\[
                         v(a c^{-1})=v(a)-v(c).
\]
Common right denominators give well-definedness and the ultrametric inequality, and rewriting the middle pair in a product by a common right multiple gives additivity for products.
The elements of nonnegative value modulo those of positive value form a division ring, since every element of value zero has inverse of value zero.
This residue division ring contains \(D\) with its original ranks.
For matrices over the valuation ring, rank after reduction cannot increase, as one can lift each nonzero elimination pivot of the reduction by a unit and perform the same elimination there and upstairs.

### Choosing coordinates before the test

Choose one \(V'\) from the closure assertion for all required normalized bases and fix its complex basis.
For each admissible \(W\) and each possible coordinate set \(P\), write \(B_P(W)\) for its basis matrix with the identity in the rows of \(P\), in increasing order.
Represent each entry as \(a c^{-1}\) as above, choosing any such representation once.
For \(d\in V'\) let \(\ell_q(d)\) be the minimum \(v_q\) of its coordinates in the chosen complex basis.
Give \(P\) the score
\[
           \min\big(\{0\}\cup
              \{\ell_q(a)-\ell_q(c): a c^{-1}
                     \text{ a chosen entry of }B_P(W)\}\big).
\]
Choose \(P(W)\) of highest score, resolving ties arbitrarily.

For every sequence of admissible subspaces of fixed ambient size and dimension along \(q\to\infty\), the chosen normalized bases have entries of nonnegative value in \(F\) in the preceding construction.
Indeed for any coordinate set valid along the ultrafilter the score sequence modulo infinitesimals equals the minimum of zero and the entry values in \(F\).
This follows from the fixed finite space \(V'\), (2) and the very definition of the valuation on fractions.
The initial bases over \(V\) give a matrix over \(F\) of full column rank.
It has at least one normalized basis with nonnegative entry values.
To see this, choose a nonzero entry of minimum value as a pivot, scale its column on the right to make this entry one, and subtract multiples of the column to clear that row in the other columns.
The scaled column is integral for the valuation.
Repeat on the remaining columns away from the pivot row.
The later scaled columns are zero on earlier pivot rows and have nonnegative entry values, so clearing their rows in the earlier scaled columns preserves integrality.
The final pivot set is available on a set in the ultrafilter by fixed-size elimination, and the basis on this set is precisely its normalization by uniqueness, up to column order.
Its score is therefore zero modulo infinitesimals.
The maximizing choice has the same property.

If (1) fails for arbitrarily large \(q\), take a sequence of failures of one test, with fixed block dimensions, subspace dimensions and chosen coordinate sets by passage to a subsequence.
Form the preceding ultrapowers.
Let \(B\) be the block sum of the chosen normalized bases.
All entries of \(M,B\) belong to the valuation ring in \(F\), and (3) gives reduction \(M_0\) for \(M\).
The reduction \(\bar B\) still has identity rows at \(P\).
Its columns together with the coordinate columns at \(P^c\) span the entire input over the residue division ring.
Hence
\[
 r_F(MB)\ \ge\ r(M_0\bar B)\
          \ge\ r(M_0)-r\big(M_0|_{P^c}\big).
\]
The rightmost ranks are the original ranks over \(D\).
The leftmost rank is also the rank over \(E\) and agrees with the component ranks on a set in the ultrafilter.
This contradicts failure of (1).

## Current assessment

[Selected decision](#decision-reviewed-simultaneous-pivots)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T01:36 |
| status | open |
| reason | Independent verification is pending for uniform bounded presentations and the simultaneous coordinate choice. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All quantifiers in (1), including simultaneous tests, and the three closure assertions for fixed shapes. |
| argument | [Argument](#argument) | Scalar extension, fractions, uniform presentations, valuations, selection and the reduction of the rank tests. |

### Decision reviewed-simultaneous-pivots

| Field | Value |
| --- | --- |
| date | 2026-12-30T01:39 |
| status | proved |
| reason | I accept the proof because the bounded numerator and denominator spaces make the scores compatible with reduction along every sequence, so the coordinate choice precedes the local test. The review verifies the division ring arguments and the varying moduli. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All quantifiers in (1), including simultaneous tests, and the three closure assertions for fixed shapes. |
| argument | [Argument](#argument) | Scalar extension, fractions, uniform presentations, valuations, selection and the reduction of the rank tests. |
| review | [R2480](../audits/reviews/Yin_R_A2480_v1.md#finding) | Independent verification of the full statement and argument, including all closure assertions and the simultaneous quantifiers. |
