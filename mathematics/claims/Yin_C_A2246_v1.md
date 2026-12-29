---
author: Yin
---

# Detecting identities of affiliated operators by series for a quasimorphism

I obtained this comparison for Yin on 29 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for the torsion-free part of [A0006](../tasks/Yin_T_A0006_v2.md#contract).
The intended test is \(PQ=\lambda QP\) with \(|\lambda|\ne1\).
We can test **whole products** containing inverses in a ring of formal sums even when the height function is only additive up to a bounded error.
The main comparison uses a compatible order.
For a sum of abelian fractions the implication from operators to series needs no order on the group.

## Statement

### Two evaluations

Let \(G\) be a countable discrete group.
Use left convolution, regular trace \(\mathrm t\) summed over matrix diagonals, affiliated operators with the usual closed operations and \(\ell(X)=\mathrm t\log|X|\) including the kernel.
In particular \(\ell(X)=-\infty\) for a square matrix with nonzero kernel and integrable positive logarithm.
Use \(\phi:G\to\mathbb R\) a homogeneous quasimorphism with defect \(D\), including homomorphisms.
Use the [Novikov ring of HK26](../audits/literature/HK26/Yin_U001.md#hk26-u001) with complex coefficients.
Thus \(\phi(x^n)=n\phi(x)\) for all integers \(n\), \(|\phi(xy)-\phi(x)-\phi(y)|\le D\) and a formal sum has just finitely many labels below each fixed height.
Use
\[
            v(F)=\min_{x\in\operatorname{supp}F}\phi(x),\qquad
            v(0)=+\infty
\]
for a series or a finite matrix of series.
This minimum need not be additive.

Take finite sums and products of finite complex group-ring matrices and blocks
\[
                          (I-V)^{-1}                                 \tag{1}
\]
of compatible sizes.
Here each \(V\) is a square group-ring matrix and for some \(a>0,\ b,d\ge0,\ C<\infty\),
\[
              v(V^j)\ge a j-b,\qquad
                   \|V^j\|\le C(1+j)^d\quad(j\ge0).                 \tag{2}
\]
The norm is the regular operator norm.
One may take entries and assemble blocks.
For such an expression \(F\), let \(F_{\rm s}\) use \(\sum_{j\ge0}V^j\) in (1), and \(F_{\rm a}\) the affiliated inverse.
Both exist, with integrable positive logarithm in the operator evaluation.
In particular one can use **arbitrary products** of the inverses of \(1-g\) with \(\phi(g)\ne0\), since for negative height we can write
\[
                   (1-g)^{-1}=-(1-g^{-1})^{-1}g^{-1}.
\]

Suppose there is a random total order on \(G\) with law invariant under simultaneous right translations and a fixed \(h\ge0\) such that almost surely
\[
                 \phi(x)>h \ \Longrightarrow\ xy\succ y
                                  \quad\text{for all }y .            \tag{3}
\]
The individual orders need not be invariant.
Then
\[
                  \boxed{\quad F_{\rm s}=0
                             \quad\Longleftrightarrow\quad
                                  F_{\rm a}=0 .\quad}                \tag{4}
\]
In fact for a square expression with \(v(F_{\rm s})>h\),
\[
                              \ell(I-F_{\rm a})\ge0 .                 \tag{5}
\]
No torsion restriction on \(G\) is needed here.

A total preorder invariant under right translations and satisfying (3) with strict comparisons suffices.
Break ties with independent uniform priorities.
In particular additive heights work.
Another example is an action \(\rho\) by increasing homeomorphisms of the real line such that \(\rho(x)\) moves every point strictly to the right for \(\phi(x)>h\).
Order by **decreasing** \(\rho(x^{-1})(0)\) before breaking ties, so a smaller real coordinate places a label later.

### An order-free implication for sums of abelian fractions

Suppose \(G\) is torsion-free.
Take a finite sum of terms \(f_i s_i\), with \(s_i\in G\) and \(f_i\in\operatorname{Frac}\mathbb C H_i\) for finitely generated abelian \(H_i\le G\).
Require that in each fraction the denominator has a unique label of minimum height.
Use ordinary expansion at that label in the series ring and the affiliated inverse in the operator evaluation.
Then
\[
                  F_{\rm a}=0\quad\Longrightarrow\quad F_{\rm s}=0   \tag{6}
\]
without (3) or (2).
It is not necessary that \(\phi\) be injective on the lattices.
This statement also applies entrywise.

In particular, take \(P=A^{-1}B,\ Q=C^{-1}E\) with square finite matrices of one size, where \(A,C\) are scalar diagonal matrices given by nonzero abelian group-ring elements, each having a unique minimum as above.
The two abelian subgroups may be different.
Suppose \(AC=CA\).
For every complex \(\lambda\), the identity \(P Q=\lambda Q P\) for operators implies the same identity for series.
Here \(B,E\) can be arbitrary group-ring matrices, and \(C=I\) is allowed.
No condition (3) is needed.

### Minimum heights forced by scaling

Take any two expressions of one square size from (1)–(2) with the operator values affiliated units.
Suppose (4) applies and
\[
                            P Q=\lambda Q P,\qquad
                          0<|\lambda|\ne1 .                         \tag{7}
\]
Use the series evaluations below.
There are constants \(c,C>0\) depending on the data such that for every \(n,m\ge1\),
\[
       +\infty>v(P^n Q^m)=v(Q^m P^n)\ge c n m-C(n+m).               \tag{8}
\]
If all the inverse blocks used are inverses of \(1-g\) as above, \(\lambda\) is algebraic and the lower bound improves to
\[
             v(P^n Q^m)\ \ge\
                 (n+m)\left(c\exp\!\left(c\frac{nm}{n+m}\right)-C\right).
                                                                        \tag{9}
\]
This covers denominators factored into such binomials and group elements, including arbitrary orders of cyclotomic poles by multiplication by Laurent polynomials.
All the constant coefficients of the expressions may be complex.

In fact the height bounds and algebraicity assertion need only the **series identity** (7) with these same expressions and \(P^n Q^m\ne0\) for all positive \(n,m\).
There is no need for (3) in that formulation.

Assume (3) and take affiliated units as above.
Each of the following conditions on **one** of \(P,Q\), denoted by \(P\) after switching them if needed, rules out (7) under the two-evaluation hypotheses.

1. \(P\) is a unit over the series ring.
2. \(P\) is a product of square factors of the same size, each either a unit in the series ring or a finite matrix supported on \(L s\) for a subgroup \(L\) on which \(\phi\) is additive and a label \(s\in G\).
   For the latter factors write \(B s\) with \(B\) over \(L\).
   Require the part of \(B\) of minimum height to act injectively by ordinary group-ring multiplication on finite columns.
3. Suppose a deterministic right invariant total preorder as above exists.
   Let \(H\) be the class of the identity.
   The support of \(P\) in the series ring has a first class \(H x\) and the part \(P_0\) on it is finite.
   It suffices that \(P_0\) act injectively by group-ring multiplication on finite columns.

Consequently, in case 3, at scalar size even one solution in the two-evaluation setting forces **ordinary nonzero zero divisors in \(\mathbb C H\)**.
For torsion-free \(G\) this would give a nonintegral complex rank over \(H\), hence a torsion-free divergence example by [C1114](Yin_C_A1114_v1.md#statement).
This locates a necessary additional failure specifically in the tie subgroup.

For affiliated units with the commuting denominators of (6), if \(A,C\) are products of the indicated binomials, monomials and nonzero constants, conditions 1 or 2 still exclude the affiliated identity (7) **without (3)** provided \(Q_{\rm s}^m\ne0\) for every \(m\ge1\).
In particular this last proviso is automatic for an integral member \(Q=E\) that is an affiliated unit.
There is no separation condition on the translated cosets of the coefficients, including the case \(P=(1-g)^{-1}B\) with an integral member.

These are restrictions on counterexample constructions.
They do not give an order satisfying (3) for arbitrary quasimorphisms, resolve all fractions or decide the full determinant questions.

## Argument

### Truncating the inverses while retaining initial coefficients

We have
\[
                            v(U W)\ge v(U)+v(W)-D                    \tag{10}
\]
for nonzero factors by the defect bound.
All formal geometric series in (1) therefore exist and are two-sided inverses by telescoping.
For an affiliated matrix \(Z\), write \(F_Z(t)=\mathrm t\,\mathbf1_{(t,\infty)}(|Z|)\).
Use the measure convergence and upper semicontinuity of [C1504 (2)](Yin_C_A1504_v1.md#truncating-the-positive-logarithm).
In particular, convergence in measure with uniformly integrable \(\log^+\) gives
\[
                         \ell(Z)\ge\limsup_i\ell(Z_i)               \tag{11}
\]
for square matrices with limit \(Z\).

We recall why this type of convergence is preserved by finite sums and products.
For \(r>0\), truncating to singular values at most \(r\) leaves a bounded matrix of norm at most \(r\) and an error of rank \(F_Z(r)\).
Thus \(F_{U+W}(2r)\) and \(F_{UW}(r^2)\) are bounded by \(F_U(r)+F_W(r)\), since the product difference can be written with just two errors, one on each side.
Integrate in \(\log r\) on the upper tail, also counting the threshold times the mass above it for uniform integrability.
The same reasoning applies to blocks by the constant coordinate inclusions and projections.
Products and sums are continuous in measure by C1504.

For \(0\le r<1\), the norm convergent series for \((I-rV)^{-1}\) and its trace derivative give
\[
               \ell(I-rV)=-\sum_{j\ge1}
                               \frac{r^j}{j}\Re\mathrm t(V^j).
\]
Indeed for a differentiable invertible path \(W\) the derivative of \(\ell(W)\) is \(\Re\mathrm t(W^{-1}W')\).
For \(W^*W\) expand the logarithm about a scalar larger than its local upper bound, differentiate the series under the trace using cyclicity and divide by two.
The local positive lower bound ensures uniform geometric convergence of the differentiated series.
Now \(\mathrm t(V^j)=0\) for large \(j\) by (2).
By (11) in the norm limit, \(I-V\) has finite full logarithm.
This implies injectivity and integrable positive logarithm of its affiliated inverse by polar decomposition and finiteness of the trace.

Choose an integer \(l>d\).
With a positive integer \(N\) let
\[
      E_N=\left(\frac1N\sum_{j=N}^{2N-1}V^j\right)^l,\qquad
                S_N=(I-V)^{-1}(I-E_N).
\]
The second expression is a **polynomial** in \(V\), by divisibility at one in a scalar variable.
Also
\[
             (I-V)^l E_N=N^{-l}(V^N-V^{2N})^l .
\]
Expanding the right side uses a fixed number of powers of indices between \(lN\) and \(2lN\).
Its norm is \(O(N^{d-l})\), tending to zero.
Hence \(E_N\to0\) in measure with uniformly integrable positive logarithms, by multiplying by the fixed \((I-V)^{-l}\).
This proves the required convergence of \(S_N\) to the inverse with the same tail control.
Formally \(v(E_N)\ge a l N-b\), so \(S_N\) agrees with the geometric series to heights tending to infinity by (10).

Use the same \(N\) for every occurrence of (1) with its own choice of \(l\).
The resulting polynomials \(F_N\) satisfy
\[
      v(F_N-F_{\rm s})\longrightarrow+\infty,\qquad
      F_N\longrightarrow F_{\rm a}\text{ in measure with uniformly
                              integrable positive logarithms}.      \tag{12}
\]
For the first assertion use (10) in each product difference, since all other factors have a common lower height bound.
The second follows from the preceding singular tail estimates.

### Detecting a nonzero value on either side

If a finite square \(Y\) has \(v(Y)>h\), set \(W=I-Y\).
Stack \(\epsilon I\) under \(W\), \(\epsilon>0\), and apply the [distance formula of C1414](Yin_C_A1414_v1.md#distances) after scaling to a contraction.
Order columns by **reversing** the given random order on \(G\), breaking ties between column types in a fixed order.
The unscaled column at a site \(x\) and type \(i\) has coefficient one on row \((x,i)\) of the upper block.
Each preceding column is zero there, by (3) and the form of the identity term.
The selected column therefore has distance at least one from the preceding columns.
Undoing the scaling gives \(\tfrac12\mathrm t\log(W^*W+\epsilon^2 I)\ge0\).
Letting \(\epsilon\downarrow0\) proves \(\ell(I-Y)\ge0\).
This use of the order avoids an inference from vanishing traces of positive powers alone.

Applying this bound to (12) and then (11) proves (5).
If \(F_{\rm s}=0\), then for every finite group-ring matrix \(Z\) making \(ZF\) square, (5) gives \(\ell(I-ZF_{\rm a})\ge0\).
This inequality persists for any bounded matrix \(Z\) over the group von Neumann algebra.
Indeed approximate \(Z\) in trace square norm by finite group-ring matrices using Fourier truncation.
The bounded square norms give uniform integrability of the positive logarithms, so the product and sum estimates and (11) apply again.
If \(F_{\rm a}\ne0\), write \(F_{\rm a}=U|F_{\rm a}|\) and take a nonzero spectral projection \(p\) of the modulus on a compact interval in \((0,\infty)\).
The bounded \(Z=p|F_{\rm a}|^\dagger U^*\), with inverse set to zero on the kernel, gives \(ZF_{\rm a}=p\).
This contradicts the inequality because \(\ell(I-p)=-\infty\).

Conversely suppose \(F_{\rm a}=0\).
Fix a label \(x\), a row \(i\) and a column \(j\).
Retain in \(F_{\rm s}\) the finite part \(H\) of heights at most \(R\), where \(R>\phi(x)+D+h\).
For the rectangular numerical matrix unit \(e_{ji}\) put \(Z=e_{ji}x^{-1}\).
Then \(v(Z(F_{\rm s}-H))>h\) by (10).
Apply (5) to \(z Z(F-H)\) for every complex \(z\).
This gives
\[
                             \ell(I+z Z H)\ge0.
\]
At zero the left side vanishes and its real derivative in any direction \(w\in\mathbb C\) is \(\Re(w\,\mathrm t(ZH))\).
Consequently \(\mathrm t(ZH)=0\), exactly the specified coefficient at \(x\).
This proves (4).

### Expanding abelian fractions without an ambient order

The restriction of \(\phi\) to an abelian subgroup is additive, by applying the defect bound to \(x^n y^n=(xy)^n\) and dividing by \(n\).
For a finitely generated abelian \(H\), put \(H_0=\ker(\phi|_H)\).
Expand a rational function on \(H\) first along \(H/H_0\) with coefficients in the fraction field of \(\mathbb C H_0\).
More explicitly, split a Laurent polynomial into terms on single cosets of \(H_0\).
Divide a denominator by the term of least height, inverting its coefficient in that field.
Expand the remaining inverse by a geometric series in strictly positive heights.
Below any fixed height there are only finitely many terms, since the finite list of positive increments has a positive minimum if nonempty.
Products are convolution, with the representative of each coset carried along, so this gives a field embedding by inversion of all nonzero Laurent polynomials.
This construction is compatible with subgroup inclusions.
Indeed a subgroup \(J\le H\) has zero-height subgroup \(J\cap H_0\), the cosets of which remain distinct inside \(H/H_0\).
The same expansions can be used in both groups.
With a unique least denominator label, each coefficient is an ordinary Laurent polynomial times its representative.
The resulting series on \(G\) is the stated formal one.

Fix a label \(y\in G\).
There is a complex linear functional on the span in the affiliated algebra of all abelian coset fractions that is one on \(y\) and zero on every term carried by a coset missing \(y\).
Indeed the span of those latter terms cannot contain \(y\), by [C2041, part 1](Yin_C_A2041_v1.md#statement).
In a putative relation include the singleton \(\{y\}\).
The transfers on actual intersections cannot affect that singleton, as it meets none of the other cosets.
Extend linearly by choosing a vector space complement.

For a term on \(H s\) keep only the coefficient on \(H_0 y\) in the preceding coset expansion if \(y\in Hs\), and use zero otherwise.
Apply this functional to the retained term, interpreted in the affiliated algebra.
The resulting number respects transfers from smaller cosets.
In fact if a smaller coset contains \(y\), its coefficient there embeds unchanged.
If it misses \(y\), any contribution over \(H_0 y\) is supported on the intersection with that smaller coset, itself an abelian coset missing \(y\).
The functional kills this contribution.
Translation between representatives in one coset also preserves the construction.

Thus by C2041 every additive operator identity on the original cosets persists on applying these numbers.
For the given denominators the number is exactly the ordinary coefficient at \(y\), because all retained terms are finite and the functional kills the other singletons.
This proves (6).
For the two fractions multiply the operator equation on the left by \(AC=CA\).
The resulting equation
\[
                        C B C^{-1} E=\lambda A E A^{-1} B
\]
is of this additive kind entrywise, by moving each left group label across one inverse using conjugation.
Conjugation preserves \(\phi\), by applying the defect bound twice to \(s x^n s^{-1}\) and dividing by \(n\).
Consequently the minimum-label expansion is preserved as well.
After (6) cancel the formal units \(AC\) on the left to get the series equation.

### Counting coefficients at a fixed height

Work now with series.
Under (4), all products \(P^n Q^m\) are nonzero since their affiliated evaluations are units, and (7) holds formally.
It suffices below to assume these formal properties directly.
The identity at powers is
\[
                        P^n Q^m=\lambda^{nm} Q^m P^n .              \tag{13}
\]
Put \(l=n+m\) and \(H=\max(0,v(P^n Q^m))\).
Consider one nonzero entry coefficient at a label of minimum height in (13).

To keep track of the scalar arithmetic, let \(K\subset\mathbb C\) be the field generated over \(\mathbb Q\) by the finite list of coefficients and \(\lambda\).
If \(\lambda\) is algebraic, let \(k=\mathbb Q(\lambda)\) and choose a transcendence basis \(t\) of \(K\) over \(k\).
Otherwise take \(k=\mathbb Q\) and a transcendence basis over it with \(t_1=\lambda\).
In both cases the extension of \(k(t)\) is finite since the field is finitely generated.
Represent \(K\) by its multiplication matrices in a basis over \(k(t)\).
The multiplier \(\lambda\) acts as a scalar.
Choose one nonzero polynomial \(\Delta(t)\) over the integers of \(k\) clearing the denominators of the matrices for all the finitely many scalar coefficients, including the identity.
This is possible by ordinary common denominators and integer scaling of finitely many algebraic numbers.
For a polynomial matrix count the sum of absolute coefficients over its entries at each embedding of \(k\) into \(\mathbb C\).
The maximum of these sums is submultiplicative.

There is a constant \(C_0\ge1\) such that, after multiplication of **both** entry coefficients by the same \(\Delta^J\), the two representing matrices have algebraic integer polynomial entries with
\[
        J,\ \text{degrees},\ \log^+(\text{maximum coefficient sum})
                            \ \le C_0(l+H) .                         \tag{14}
\]
Indeed expand the fixed expressions into a finite list of products of group-ring blocks and geometric series.
In \(l\) copies the number of blocks is \(O(l)\) and the number of choices of lists at most exponential in \(l\).
Select an exponent \(j_i\ge0\) for each inverse occurrence.
Before expanding these powers into individual letters, discard products with zero contribution at the selected label.
By (2) and (10) the remaining products have
\[
                              \sum_i j_i\le C_1(l+H)
\]
for a fixed constant \(C_1\).
Here one uses the supports of the **collected** powers, so cancellation inside a power does not introduce any extra low terms.
There are at most exponentially many choices in \(l+H\), by counting compositions with zeros.
Expanding the selected powers now gives at most exponentially many products of at most \(C_2(l+H)\) individual coefficients, with all matrix dimensions fixed.
Pad by scalar identities to the same integral length \(J\) on both sides.
Submultiplicativity for the fixed polynomial matrices after clearing denominators gives (14).

If every inverse is a cyclic binomial as in (9), after orienting each generator positively, the unbounded exponents only move labels.
They insert no scalar factors.
We can use \(J=O(l)\) and degrees \(O(l)\).
There are at most \(C_3 l\) exponents and the preceding sum bound still holds.
Using \(\binom{u}{r}\le(eu/r)^r\) with the number of positions padded to \(\lceil C_3 l\rceil\) gives the sharper estimate
\[
        \log^+(\text{maximum coefficient sum})
                       \le C_4 l\big(1+\log(1+H/l)\big) .             \tag{15}
\]

If \(\lambda\) is transcendental, the degree shift \(nm\) in \(t_1\) forces \(nm\le C_0(l+H)\).
In the cyclic case this would force \(nm=O(l)\) for all powers, impossible.
This proves algebraicity there.

For algebraic \(\lambda\) switch the roles in (13) if necessary to take \(|\lambda|>1\).
Take corresponding nonzero polynomial coefficients \(\alpha,\beta\) in one entry of the cleared matrices, so \(\alpha=\lambda^{nm}\beta\).
For a common upper bound \(M\ge1\) on their absolute values at all embeddings, the nonzero integer norm of \(\beta\) gives
\[
                 1\le M^{[k:\mathbb Q]-1}|\beta|,\qquad
                  nm\log|\lambda|\le[k:\mathbb Q]\log M .
\]
This proves the asserted estimates for \(H\) by (14) or (15).
Finally \(v(P^n Q^m)\ge-C_5 l\) by (10).
Adjusting constants therefore gives (8) and (9) for the actual minimum height including negative values.

### When the minimum can increase only linearly

Each of the three exclusion conditions gives a constant \(K\) such that for any nonzero series column or matrix \(F\) of the required size,
\[
                        v(P F)\le v(F)+K .                          \tag{16}
\]
In particular \(P F\ne0\).
For a formal unit, multiply on the left by the inverse and apply (10).
For a factor \(B s\) in condition 2, the group translation has this property as a unit.
Decompose \(s F\) on the cosets \(L y\).
On one containing a term of minimum height, the relative heights in \(L\) differ from the ambient heights minus \(\phi(y)\) by at most \(D\).
Hence there is a least relative height, with a finite nonzero part.
Its product with the least part of \(B\) is nonzero by the assumed injectivity.
Additivity on \(L\) shows this is the leading product on that coset and no other coset enters.
Its ambient height is at most \(v(s F)+v(B)+2D\).
Compose the estimates for all factors.

For condition 3, right invariance makes the ties exactly the right cosets of the subgroup \(H\) tied to the identity.
Indeed \(x\) and \(y\) are tied precisely when \(x y^{-1}\in H\), and the class of the identity is closed under quotients.
If \(\phi(x)>\phi(y)+h+D\), then \(x\succ y\) by (3) applied to \(x y^{-1}\).
Thus every bounded-below series of the prescribed kind has a first occupied class with finite support there, since all terms tied with or preceding any selected label have a common upper height bound.

Take the first class of all products of one support label of \(P\) and one of \(F\), before collecting.
This exists by the same comparison and the finiteness of pairs below each height.
It can use only labels in the first class \(H x\) of \(P\), since for each right label right multiplication preserves strict inequalities.
If \(H x y\) is this first product class, all contributions there are exactly
\[
                      P_0\big(F|_{x^{-1} H x y}\big).
\]
The restricted part of \(F\) is finite since every pair with the fixed \(x\) there has bounded height.
It is nonempty and this product is nonzero.
Compare its heights with that of the product of \(x\) and a minimum-height label of \(F\).
This gives (16) with \(K=\phi(x)+h+2D\).
In scalar size failure of the required injectivity thus gives nonzero factors over \(\mathbb C H\) with zero product, by removing \(x\) from \(P_0\) and restricting the other finite factor after translation to a single right \(H\)-coset.
Such a nonzero scalar with nontrivial kernel has nullity strictly between zero and one for the regular trace.

Under (16), \(v(P^n Q^m)\le v(Q^m)+Kn\).
In (8) fix \(m\) so large that \(cm-C>K\) and let \(n\) tend to infinity.
This proves the contradiction as long as all \(Q^m\) are formally nonzero.
In the last application of (6), the estimates for \(P\) already ensure nonvanishing of \(P^n Q^m\) from that of \(Q^m\).
For an integral \(Q\) its powers are the very same finite matrices in both evaluations.
This proves all the exclusions.

## Current assessment

[Selected decision](#decision-reviewed-series-identities)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T04:33 |
| status | open |
| reason | Independent verification is pending for the comparison and height estimates. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two evaluations, the order-free implication, the height growth tests and all exclusions. |
| argument | [Argument](#argument) | Polynomial approximation, the order test, abelian coset transfers, coefficient arithmetic and the three upper bounds. |
| support | [HK26, Yin U001](../audits/literature/HK26/Yin_U001.md#hk26-u001) | Homogeneous quasimorphism, defect and Novikov ring conventions from Definition 2.6 and Section 4 with the indicated coefficient extension. |
| dependency | [C1504](Yin_C_A1504_v1.md#decision-reviewed-affiliated-similarity) | Convergence in measure and upper semicontinuity under control of the positive logarithms, specifically (2) there. |
| dependency | [C1414](Yin_C_A1414_v1.md#decision-reviewed-random-past) | Distance formula (1) for the scaled regularized matrix and an invariant random total order. |
| dependency | [C2041](Yin_C_A2041_v1.md#decision-reviewed-abelian-denominators) | Actual intersections for additive relations of abelian fractions in characteristic zero, part 1 there. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Conditional torsion-free construction from a complex nonintegral rank. |

### Decision reviewed-series-identities

| Field | Value |
| --- | --- |
| date | 2026-12-29T04:40 |
| status | proved |
| reason | The two evaluations detect the same identities under the order hypothesis. Abelian coset transfers give the stated implication without it. The coefficient bounds impose quadratic or exponential minimum heights and exclude all three linear upper tests after independent verification. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two evaluations, the order-free implication, the height growth tests and all exclusions. |
| argument | [Argument](#argument) | Polynomial approximation, the order test, abelian coset transfers, coefficient arithmetic and the three upper bounds. |
| support | [HK26, Yin U001](../audits/literature/HK26/Yin_U001.md#hk26-u001) | Homogeneous quasimorphism, defect and Novikov ring conventions from Definition 2.6 and Section 4 with the indicated coefficient extension. |
| dependency | [C1504](Yin_C_A1504_v1.md#decision-reviewed-affiliated-similarity) | Convergence in measure and upper semicontinuity under control of the positive logarithms, specifically (2) there. |
| dependency | [C1414](Yin_C_A1414_v1.md#decision-reviewed-random-past) | Distance formula (1) for the scaled regularized matrix and an invariant random total order. |
| dependency | [C2041](Yin_C_A2041_v1.md#decision-reviewed-abelian-denominators) | Actual intersections for additive relations of abelian fractions in characteristic zero, part 1 there. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Conditional torsion-free construction from a complex nonintegral rank. |
| review | [R2212](../audits/reviews/Yin_R_A2212_v1.md#finding) | Complete comparison, order-free implication, height estimates and exclusions for positive matrix sizes, with the cited interfaces. |
