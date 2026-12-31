---
author: Yin
---

# Bounded support after removing unit binomials from an integral multiaffine polynomial

For [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions), I ask what an upper bound on the ordinary Mahler measure of a determinant with independent phases says about the number of terms.
Arbitrarily many independent factors \(1+x_i\) cost nothing in logarithmic measure.
The statement below removes these and their monomial versions.
The proof does not require the polynomial to be a determinant.

## Statement

Let \(f\ne0\) be an integral Laurent polynomial in any finite number of variables with exponent width at most one in **each** variable.
Thus after multiplying by a monomial it is multiaffine.
Write \(m(f)\) for the integral of \(\log|f|\) on the unit torus with Haar probability.
Use the word reciprocal when reflection of the exponents sends \(f\) to \(f\) up to a sign and a monomial.

For each integer \(B\ge1\) there is a computable positive integer \(N(B)\) with the following property.
If \(m(f)\le B\), discard monomial units and every factor of the form
\[
                          1\pm x^\alpha,\qquad 0\ne\alpha\in\mathbb Z^n .
\]
Then the remaining polynomial has at most \(N(B)\) monomials with nonzero coefficient.
All its coefficients have modulus at most \(e^B\).
Its exponent differences span a space of dimension at most \(N(B)-1\).
In particular these bounds are uniform over dimension, and the number of **distinct possible logarithmic measures** in \([0,B]\) is finite.

The proof gives the following recursion, intended only for finiteness.
Put
\[
 \delta=2^{-8B-4},\quad R=B/\delta,\quad K=2^{14+16B} B^2,\quad
 L=3^{24(B+1)},\qquad H(0)=1.
\]

For \(1\le j\le R\) set
\[
        S_j=2^K H(j-1),\qquad
        U_j=2^{\sum_{t=1}^{S_j} t!\,L^t},\qquad
        H(j)=(2U_j^R)^R.
\]
We may take \(N(B)=H(R)\).
No efficiency of enumeration or bound for arbitrary exponent widths is claimed.

## Argument

### Splitting a variable

We normalize by a monomial so each occurring variable ranges from exponent zero to one.
Call such a variable active.
We factor over the integers, ignoring monomial units in the Laurent ring.
A primitive nonconstant irreducible factor remains irreducible over the rational Laurent ring by content and factorization in polynomial rings.
Widths in each variable add under multiplication, since the two extreme coefficients multiply without cancellation in a domain.
Thus nonconstant factors after normalization use disjoint sets of active variables.
A binomial as in the statement occurring as a factor has primitive exponent difference and is irreducible, by solving for any variable with exponent difference one up to sign.
Each such binomial has \(m=0\) by the uniform circle law.

For any nonzero Laurent polynomial \(A\), \(\log|A|\) is square integrable on the torus.
For the multiaffine case, split into \(A=a+zb\), holding the other variables fixed.
Its conditional log mean is \(\log\max(|a|,|b|)\).
The centered logarithm as a function of \(z\) has variance at most
\[
                              \tfrac12\sum_{j\ge1}j^{-2}\le1 .
\]
Indeed factor out the larger term and use the real part of the logarithm series.
For the boundary ratio of modulus one the same formula holds by radial passage in \(L^2\), since the coefficient squares are summable and the pointwise limit holds except at one point.
In particular the first Fourier coefficient, using integration against \(\bar z\), is
\[
             \tfrac12\,\rho(a,b),\qquad
          \rho(a,b)=
            \begin{cases}
              b/a& |a|\ge |b|,\\
              \bar a/\bar b& |b|>|a| .
            \end{cases}                                             \tag{1}
\]
Use either value in a tie away from simultaneous zeros.

More generally, after shifting the powers of \(z\), factor the one-variable polynomial at each choice of the other variables for which its leading coefficient is nonzero.
The centered log has conditional \(L^2\)-norm at most the degree by summing the linear estimates.
The conditional mean is at least the log modulus of the leading coefficient and is bounded above by a constant depending on the polynomial.
This proves the square integrability by induction on the variable count, with the null exceptional sets justified by the same induction or by the univariate root bound and Fubini.
It also shows that \(m\ge0\) on every nonzero integral Laurent polynomial by following successive leading coefficients.
The measure \(m\) adds under multiplication.
For width at most one, taking either nonzero coefficient at each split never increases \(m\).
Thus the modulus of any individual coefficient of \(f\) is at most \(e^{m(f)}\).

For an active variable \(x\) of \(f=A+xB_1\) use \(\mathbb E\) for Haar averaging over the other variables.
The exact identity
\[
  2m(f)=m(A)+m(B_1)+\mathbb E\big|\log|A|-\log|B_1|\big|               \tag{2}
\]
follows by integrating the maximum.
Here \(B_1\) is a polynomial and \(B\) remains the fixed integer budget.

### A uniform drop for a nonreciprocal irreducible factor

Assume \(f\) is primitive, irreducible and nonreciprocal, with \(m(f)\le B\).
For **each** active variable \(x\) the split in (2) satisfies
\[
                         \min(m(A),m(B_1))\le m(f)-\delta .            \tag{3}
\]
To see this take another active variable \(z\), if any, and write \(A=a+zb,\ B_1=c+zd\).
The letters \(a,b,c,d\) here denote polynomials in the remaining variables.
Use a bar for reflection and coefficient conjugation, which gives ordinary conjugation on the torus.
Consider
\[
                             P=bc-ad,\qquad Q=b\bar d-a\bar c .
\]

We have \(P\ne0\).
Otherwise the array with rows \((a,b),(c,d)\) has rank one over the rational function field in the other variables.
The resulting product of a factor in \(x\) and a factor in \(z\) uses both variables nontrivially by activity.
Clearing contents over the polynomial ring in the other variables contradicts irreducibility by Gauss's lemma.

Suppose \(Q\ne0\) for at least one choice of \(z\).
Put \(U=\max(|a|,|b|)\) and \(V=\max(|c|,|d|)\).
The numerator in the difference of the two ratios in (1), after using the indicated denominators, equals \(P\) or \(Q\) up to sign and conjugation.
Its denominator has modulus \(UV\).
Hence
\[
  \mathbb E\big|\log|A|-\log|B_1|\big|
                      \ge \tfrac12\mathbb E\frac{\min(|P|,|Q|)}{UV} .
\]
This follows by integrating the difference against \(\bar z\) first, with the right integrand independent of \(z\).
Both numerators are nonzero integral Laurent polynomials.
Moreover \(\max(|P|,|Q|)\le2UV\) and \(\mathbb E\log(UV)=m(A)+m(B_1)\le2B\).
Taking the log of the minimum as the sum of the two logs minus the log of the maximum gives
\[
     \mathbb E\log\frac{\min(|P|,|Q|)}{UV}
                      \ge -\log 2-4B .
\]
Jensen thus bounds the left side of the preceding absolute difference inequality below by \(e^{-4B}/4\).
By (2) the drop is at least \(e^{-4B}/8\), which is at least \(\delta\).

If \(Q=0\) for every other active variable, then \((a,b)\) is proportional to \((\bar d,\bar c)\) on almost every such fiber.
Since \(z\overline{B_1}=\bar d+z\bar c\) on the circle, the ratio \(|A|/|B_1|\) is independent of \(z\) there.
The log of the ratio is integrable and unchanged almost everywhere by averaging separately in each other coordinate.
These averages together give its full mean, so the ratio equals a constant \(\lambda>0\) almost everywhere.
This includes the case with no other active variable.

The identity \(A\bar A=\lambda^2 B_1\bar B_1\) holds as Laurent polynomials by equality on the torus.
The constant \(\lambda^2\) is rational by comparing the coefficients at zero.
Since \(A,B_1\) are coprime over the rational Laurent ring, \(A\) divides \(\bar B_1\) and \(B_1\) divides \(\bar A\).
Thus \(A\) equals \(\bar B_1\) times a rational scalar and a Laurent monomial.
The scalar has modulus \(\lambda\).
If \(\lambda=1\), writing \(A=\pm y^\alpha\bar B_1\) gives \(f=\pm xy^\alpha\bar f\), where \(y\) denotes the other variables.
This contradicts nonreciprocity.
Otherwise \(\lambda\) is the ratio of two different positive integer coefficient moduli at most \(e^B\).
It follows that \(|\log\lambda|\ge e^{-B}\) by integrating \(1/t\) between them.
This proves (3) by (2).

Now let \(f\) be primitive irreducible and reciprocal, with more than two terms.
At each split its two faces are reflections of each other up to sign and monomials by comparing exponents in \(x\).
Thus they have equal log modulus and \(m(A)=m(B_1)=m(f)\).
There is a nonconstant factor of \(A\) up to monomials, and each such irreducible factor is nonreciprocal.
A reciprocal one would divide both faces, contradicting coprimality.

It follows from (3) and nonnegativity that every nonconstant irreducible factor other than the discarded binomials has measure at least \(\delta\) within this budget.
Indeed a reciprocal primitive binomial has coefficients of equal modulus and hence is one of the discarded factors.
The claim for a reciprocal polynomial with more terms follows from its nonreciprocal face factors.
Thus there are at most \(R\) nonconstant factors left in any polynomial under consideration.

### Unit binomials in one face

Even a face with a smaller budget might contain many factors of zero measure.
Suppose again that \(f=A+xB_1\) is primitive irreducible, with \(m(f)\le B\).
We claim that \(A\) has at most \(K\) of the discarded binomial factors.
Suppose it has \(k\ge1\) of them.
They use disjoint sets of variables, so choose one coordinate from each and replace it by the corresponding signed Laurent monomial, leaving all unchosen coordinates fixed.
Each pivot exponent is \(1\) or \(-1\), so this is an invertible monomial change with signs, preserving Haar measure, integral Laurent coefficients and coprimality.
It preserves the width bound on each chosen coordinate since no other substitution uses it.
Write these coordinates as \(z_j=e^{i\theta_j}\), \(1\le j\le k\).
Up to a monomial the part of \(A\) depending on them is precisely \(\prod_j(1+z_j)\).

Put \(X=\log|A|-\log|B_1|\), \(Y=\sum_{j=1}^k\cos\theta_j\), with expectation now over all the coordinates other than \(x\).
Split \(B_1\) at \(z_j\) as \(c+z_j d\) up to a monomial.
One may take \(d=0\) for an inactive variable.
The integral Laurent polynomial \(c-d\) is nonzero, since \(1+z_j\) cannot divide \(B_1\).
By (1) the mean in this coordinate alone satisfies
\[
            \mathbb E_{z_j}(X\cos\theta_j)
             =\tfrac12(1-\operatorname{Re}\rho(c,d))
             \ge \frac{|c-d|^2}{4\max(|c|,|d|)^2}.
\]

Indeed \(|\rho|\le1\) and \(|1-\rho|=|c-d|/\max(|c|,|d|)\).
By nonnegativity of \(m(c-d)\), and \(m(B_1)\le B\), taking the geometric mean of the right side gives
\[
                            \mathbb E(XY)\ge k e^{-2B}/4 .            \tag{4}
\]

Let \(Z=X-\mathbb E_{z_1,\ldots,z_k}X\), averaging over just the chosen coordinates in the subtracted term.
Then \(\mathbb E(ZY)=\mathbb E(XY)\) and \(\|Z\|_1\le 4B\) by (2).
Also
\[
               \|Z\|_2^2\le\sum_{j=1}^k
                            \|X-\mathbb E_{z_j}X\|_2^2\le 4k .
\]
The first inequality is the conditional variance bound of Efron and Stein, in the form of [BBLM05, Proposition 1, PDF p. 4](../literature/pdf/BBLM05--arxiv-v1.pdf#page=4).
A replacement by an independent coordinate in that formula gives twice the squared distance to the coordinate average.
Directly, subtract the successive averages over the first \(j\) coordinates.
The differences are orthogonal since the new difference has zero average over those coordinates and all later differences are independent of them.
Each squared norm is at most \(\|X-\mathbb E_{z_j}X\|_2^2\) by contractivity of the preceding averages.
For the second inequality bound the norm from each of the two log moduli by one using the conditional variance calculation at (1).

Independence gives
\(\mathbb E Y^4=3k/8+3k(k-1)/4\le k^2\).
Consequently
\[
 \frac{k e^{-2B}}4\le\|Z\|_{4/3}\|Y\|_4
        \le \sqrt{\|Z\|_1\|Z\|_2}\sqrt{k}
        \le\sqrt{8B}\,k^{3/4}.
\]
It follows that \(k\le2^{14} B^2 e^{8B}\le K\), proving the claim on either face.

### Many disjoint sets of terms force large measure

For independent uniform circle variables \(x_1,\ldots,x_s\) and nonzero complex scalars \(a_i\), if \(s=3^l\) then
\[
        \mathbb E\log\left|\sum_i a_i x_i\right|
                     \ge \frac1s\sum_i\log|a_i|+l/24 .                \tag{5}
\]
For context, [RTW25, arXiv v2, pp. 2–4](../literature/pdf/RTW25--arxiv-v2.pdf#page=2) discuss the sharper geometric mean bound for these sums.
We give a direct weaker estimate.
For three terms let \(M\) be the largest modulus.
If the smallest is at most \(3M/4\), the log of \(M\) exceeds the average of the three logs by at least \(\log(4/3)/3>1/24\).
It is a lower bound for the mean by integration in its own circle.
Otherwise the two other terms have sum of modulus at least \(3\sqrt3 M/4>5M/4\) whenever their angles differ by at most \(\pi/3\).
This has probability \(1/3\), and integration in the largest term gives a gain over \(\log M\) of at least \(\log(5/4)/3>1/24\).
For \(s=3^l\) group the terms in three equal lists.
Multiplying the three sums by three fresh independent phases preserves the law and allows the three-term inequality conditionally.
The sums are nonzero almost surely and their logarithms integrable by the initial calculation.
Induct from \(l=0\) to obtain (5).

If the coefficients are nonzero integral Laurent polynomials in the other variables, integrate their logs afterwards to get a lower bound \(l/24\).
Any added term independent of these \(s\) variables cannot decrease this mean.
Indeed rotate the whole linear sum by a common independent phase and use the circle maximum formula.
In particular a polynomial with \(L\) such linear terms, plus a possible constant in these variables, has \(m>B\).

### Induction on the measure budget

We show that after the prescribed removals a polynomial with \(m\le j\delta\) has at most \(H(j)\) terms.
For \(j=0\) the gap above leaves just one term.
Fix \(1\le j\le R\) and assume the result at \(j-1\).

First consider a primitive irreducible nonreciprocal polynomial in this budget.
In each active variable a nonempty face has \(m\le (j-1)\delta\) by (3).
By induction after removal of unit binomials that face has at most \(H(j-1)\) terms.
There were at most \(K\) of those binomials in the face by (4) and its consequence.
So the face before removal has at most \(S_j\) terms.
Invert individual variables and shift by a monomial as needed so that each selected face corresponds to exponent one.
These operations act on the term list by bijection and preserve the log mean.
For each variable let its set be the subset of the term list carrying exponent one.

For any \(t\) between one and \(S_j\), there are at most \(t! L^t\) distinct such sets of size \(t\).
Otherwise there are \(L+1\) different sets of size \(t\) with all pairwise intersections equal to the same set.
This is the distinct-set sunflower bound of Erdős and Rado, as in [the proof of Theorem III on p. 90](../literature/pdf/ER60.pdf#page=6).
For clarity, induct on \(t\) with at most one empty set.
Take a maximal disjoint family.
If it has size at least \(L+1\), use empty intersection.
Otherwise its union has at most \(Lt\) elements and meets every set.
Some element belongs to more than \((t-1)!L^{t-1}\) sets.
Deleting that element within this subfamily gives distinct sets to which induction applies, and restoring it adds it to the common intersection.

Now set one of the \(L+1\) corresponding variables to zero.
This deletes its entire subset of terms and in particular the common intersection.
The other \(L\) variables each still occur, since the sets were distinct of the same size, and their surviving term sets are pairwise disjoint.
The remaining polynomial is nonzero and has exactly the linear form just excluded by (5), since a surviving term cannot use two of these variables.
Taking this coefficient face does not increase \(m\).
This contradiction proves the count for \(t\).

The number of distinct incidence columns on the term list is therefore at most \(\sum_{t=1}^{S_j} t! L^t\).
The full list of terms consists of distinct rows of the binary incidence array.
Equal columns may be omitted except for one copy, so there are at most \(U_j\) terms.

Next take a primitive irreducible reciprocal polynomial with more than two terms.
At one active split the factors of its first face, apart from constants and monomials, are nonreciprocal as proved above.
Each has measure at most \(j\delta\), and there are at most \(R\).
The preceding paragraph at the **current** budget gives at most \(U_j^R\) terms in this face and just as many in the reflected face.
This gives \(2U_j^R\) for the reciprocal polynomial.
It covers all irreducibles to be retained, together with the preceding nonreciprocal bound.
Finally, at most \(R\) such factors occur in the general case.
Multiplying their counts and allowing integer content gives \(H(j)\) as claimed.

The exponent dimension bound follows by taking differences from one of the supported points.
To see the last finiteness assertion, use the same binary term array for the reduced polynomial.
Replace variables with identical incidence columns by a single variable equal to their product.
The new variables are still independent uniform circles, and this preserves the logarithmic measure.
The number of different incidence columns is at most \(2^{N(B)}\).
Together with the coefficient bound and preservation of \(m\) under the discarded factors, this leaves a finite list.

### Source scope

On 31 December 2026 UTC I compared the fixed-support questions in [AV19](../audits/literature/AV19/readme.md#unaudited-discovery-overview) and C1799, the public ACME discovery results and external searches for bounds involving sparsity, multiaffine polynomials, irreducibility, degree in each variable and Mahler measure.
Those comparisons did not supply the reduced support bound used here.
I checked the [ER60 original](../audits/literature/ER60/readme.md#yin), especially pp. 85–86 and 89–90, the independent-coordinate statement of BBLM05, arXiv v1, §2.2, and the geometric mean convention in RTW25, arXiv v2, pp. 2–4.
The distinct-set induction above uses a common upper bound \(t! L^t\) for sets of size \(t\), sufficient here without the sharper recurrence in the proof of ER60.
All probabilistic estimates used have been proved above.
The result makes no priority claim.

## Current assessment

[Selected decision](#decision-reviewed-multiaffine-support)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T01:26 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | An explicit dimension-independent support bound and finiteness of the set of bounded logarithmic measures for width at most one after removing the stated unit factors. |
| argument | [Argument](#argument) | Logarithm series, drop at a variable, reflection, unit binomial count by covariance, three-term averaging, set intersection argument and the recursion. |
| support | [ER60, Theorem III](../literature/pdf/ER60.pdf#page=6) | The disjoint-family proof on p. 90 for distinct sets, with a weaker factorial bound proved here. |
| support | [BBLM05, Proposition 1](../literature/pdf/BBLM05--arxiv-v1.pdf#page=4) | Efron and Stein variance inequality, here proved by conditional orthogonal differences. |
| support | [RTW25](../audits/literature/RTW25/readme.md#yin) | Geometric mean comparison for Steinhaus sums. The three-term estimate is proved directly. |
| support | [C1799](Yin_C_A1799_v1.md#decision-reviewed-mahler-power) | Logarithmic Mahler measure convention and a different problem at bounded term count. |

### Decision reviewed-multiaffine-support

| Field | Value |
| --- | --- |
| date | 2026-12-31T01:37 |
| status | proved |
| reason | The drop in each nonreciprocal split and the binomial count control the support by induction. The geometric mean comparison uses the limit at zero as explained in the [source note](../audits/literature/RTW25/readme.md#yin). Estimate (5) is proved separately. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | An explicit dimension-independent support bound and finiteness of the set of bounded logarithmic measures for width at most one after removing the stated unit factors. |
| argument | [Argument](#argument) | Logarithm series, drop at a variable, reflection, unit binomial count by covariance, three-term averaging, set intersection argument and the recursion. |
| support | [ER60, Theorem III](../literature/pdf/ER60.pdf#page=6) | The disjoint-family proof on p. 90 for distinct sets, with a weaker factorial bound proved here. |
| support | [BBLM05, Proposition 1](../literature/pdf/BBLM05--arxiv-v1.pdf#page=4) | Efron and Stein variance inequality, here proved by conditional orthogonal differences. |
| support | [RTW25](../audits/literature/RTW25/readme.md#yin) | Geometric mean comparison for Steinhaus sums. The three-term estimate is proved directly. |
| support | [C1799](Yin_C_A1799_v1.md#decision-reviewed-mahler-power) | Logarithmic Mahler measure convention and a different problem at bounded term count. |
| review | [R2629](../audits/reviews/Yin_R_A2629_v1.md#finding) | Independent review of the full statement and proof, recursion, logarithmic means and source scope, including the print issue on p. 2 of RTW25. |
