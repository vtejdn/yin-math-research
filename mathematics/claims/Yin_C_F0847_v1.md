---
author: Yin
---

# Four moments detect all sufficiently small losses with three squares of each sign

<a id="statement"></a>
## Local estimate and the remaining compact range

For [Axis A.1](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) take any nonconstant selfadjoint scalar quadratic on its active letters,
\[
       P=c+\sum_j L_j x_j+\sum_{j,k}B_{jk}x_jx_k,
                \qquad c,L_j\in\mathbb R,\qquad B=B^* .
\]
Assume at most **three** strictly positive and at most **three** strictly negative entries on the diagonal of \(B\).
Use the [paired moments, total deficit and convex sets](Yin_C_F0846_v1.md#statement).
For some \(a,\eta>0\) depending on the polynomial, every finite symmetric variance model satisfies
\[
           0\le\delta\le\eta\quad\Longrightarrow\quad
                 \max_{1\le k\le4}|M_k(P;J)-M_k(P;S)|\ge a\delta .    \tag{1}
\]
Three moments cannot replace four for this whole class.
The obstruction already occurs for
\[
                 P=x_1^2+x_2^2+x_3^2-x_4^2-x_5^2-x_6^2 .              \tag{2}
\]
There are no restrictions on linear or mixed terms in (1).

In this class the mean weak Lindeberg converse on every active letter is therefore equivalent to a uniform linear estimate at **some** finite moment order over all deficits.
The [finite search](Yin_C_F0846_v1.md#certificate) terminates on every affirmative case for algebraic coefficients.
For the remaining three and three case, a counterexample to the converse would require tables with \(\delta\) bounded away from zero.
This conclusion leaves open whether such a counterexample exists.
The restriction to small \(\delta\) in (1) is essential to the scope of the proof.

<a id="directions"></a>
## The only possible directions left by the second moment

Use the [star polynomials](Yin_C_F0846_v1.md#stars) on \(\Theta\).
Write \(\beta_j=B_{jj}\) and \(m=c+\sum_j\beta_j\), the mean at full tables.
Use as coordinates of the error the difference in first moments and the difference in second moments about \(m\), with full minus tested throughout.
At a direction \((\theta,t)\) the first coordinate is \(\sum_j\beta_j\theta_j\), and the second is
\[
 \begin{split}
    D(\theta,t)={}&\sum_j L_j^2\theta_j+
       \sum_{j,k}|B_{jk}|^2\left(\theta_j+\theta_k
                                  -\tfrac t2\theta_j\theta_k\right)
                    -\tfrac t2\left(\sum_j\beta_j\theta_j\right)^2 .    \tag{3}
 \end{split}
\]
Indeed the [paired second moment calculation](Yin_C_F0845_v1.md#reduction) applies also on the same list, since cross products of a linear and a quadratic word have odd length.
In that identity the linear loss is \(\sum_j L_j^2 m_j\) on the present list.
Single missing edges give \(\theta_j\) and two incident missing edges give \(t\theta_j\theta_k/2\), yielding (3).
Equivalently substitute the realizing models for the individual directions into the finite moment identity.

For \(t=0\) we have \(D>0\), since every listed letter is active.
For \(t>0\) put \(s_j=t\theta_j\in[0,1]\).
The diagonal and final terms of \(2tD\) together are
\[
                  \sum_j\beta_j^2(4s_j-s_j^2)
                                  -\left(\sum_j\beta_j s_j\right)^2 .
\]
This is nonnegative.
In fact the square is bounded by the larger of the two squared sign sums, hence by \(3\sum_j\beta_j^2s_j\) by Cauchy–Schwarz and the number of terms.
Every off-diagonal term of (3) is nonnegative and strictly positive when its coefficient is nonzero and either corresponding \(s_j\) is positive.

It follows that \(D=0\) requires a set of exactly three indices of one sign, with **equal** nonzero diagonal coefficient \(\beta\), with \(s_j=1\) there and zero everywhere else.
No linear or mixed term can involve these three letters.
Indeed any \(s_j>0\) at zero diagonal would give a positive contribution by activity.
Equality in \(4s_j-s_j^2\ge3s_j\) forces the nonzero \(s_j\) to be one, and equality in the sign and Cauchy–Schwarz bounds forces the rest.
Thus \(t=3\) and \(\theta\) is uniform on the three indices.
The first coordinate at such a point is \(\beta\).
A convex combination giving zero in the first two coordinates could only use one such triple of each sign.

<a id="fourth"></a>
## The fourth coefficient at an exceptional triple

Write \(M_i\) for the first four raw moments of a scalar output.
Use the four polynomials \(\kappa_i\) in them given by
\[
 \begin{split}
 M_1&=\kappa_1,\qquad M_2=\kappa_2+\kappa_1^2,\\
 M_3&=\kappa_3+3\kappa_2\kappa_1+\kappa_1^3,\\
 M_4&=\kappa_4+4\kappa_3\kappa_1+2\kappa_2^2
                         +6\kappa_2\kappa_1^2+\kappa_1^4 .
 \end{split}                                                         \tag{4}
\]
These are the first four free cumulants.
Their differential at the full moment vector is a fixed invertible triangular transformation.
Thus it preserves whether the convex hull of the normalized moment differences contains zero.
Indeed the differences are \(O(\delta)\) at each fixed order by (2) of the star expansion, and the nonlinear remainders after division by \(\delta\) are \(O(\delta)\).

For a triple as above take variance tables equal to one inside a common block of site fraction \(q<1\) tending to one, and zero off its square for those three letters.
Keep all other tables full.
Then \(\delta=3(1-q^2)\).
This gives the indicated star direction since the degrees of the missing tables on the excluded sites are one, while those on the large block are \(1-q\).
In a product of at least two such degrees only the excluded sites contribute at first order.
Write \(P=\beta T+Y\) with \(T\) the sum of the three unweighted squares and \(Y\) the polynomial in the other letters including any constant.

In these models the four quantities in (4) add across \(\beta T\) and \(Y\).
Here is a direct check at the needed orders.
Denote the paired averages by \(\varphi\).
A product \(T^iY^j\) has average \(\varphi(T^i)\varphi(Y^j)\) since the two groups of steps pair separately and the weights for the full-table group are constant.
Cyclic rearrangement does not change averages by the unrooted tree weights, or by the [bounded sign realization of the moments](Yin_C_F0824_v1.md#argument).
For two copies of each factor in alternating order we have
\[
  \varphi(TYTY)
       =\varphi(T^2)\varphi(Y)^2
                  +\varphi(T)^2\big(\varphi(Y^2)-\varphi(Y)^2\big).
\]
Indeed if no pair joins the two \(Y\) groups, removing them leaves the \(T^2\) average.
If there is a joining pair, it separates the two groups of \(T\) steps so they must pair internally.
The joining edge has weight one and introduces an independent uniform site, so the two groups give the product of their averages.
The same reasoning applies to shifts by scalars.
Thus for centered factors the alternating fourth moment vanishes and the four cyclic arrangements of adjacent pairs give the product of the centered second moments.
The centered second and third moments add, and the centered fourth moment minus twice the square of the centered second moment adds as well.
These are exactly \(\kappa_2,\kappa_3,\kappa_4\) by (4).

The first four moments of \(T\) at full tables are \(3,12,57,300\).
For instance the [reciprocal series for squares](Yin_C_F0840_v1.md#formal) reads \(z=1/t+3/(1-t)\), giving these coefficients by recursion.
In the model at fraction \(q\) its moment of order \(k\ge1\) is the corresponding full moment times \(q^{k+1}\), since every vertex of a contributing tree on \(k\) edges must be in the block.
The differences of the four raw moments divided by \(1-q\) tend to \(6,36,228,1500\).
At the full moments the four cumulants equal three.
Successive substitution in the differential of (4) gives the differences in the four cumulants divided by \(1-q\) tending to
\[
                                  6,\quad 0,\quad 12,\quad -12 .
\]
For example, the last coordinate is
\(1500-4(12\cdot3+3\cdot6)-12\cdot3\cdot3\cdot6-4\cdot27\cdot6=-12\).
Thus the direction for the whole output after the triangular transformation, with denominator \(\delta\), is
\[
                      \big(\beta,0,2\beta^3,-2\beta^4\big) .          \tag{5}
\]
Every such fourth coordinate is negative.
This excludes zero from the convex hull at order four.
By the [uniform small deficit estimate](Yin_C_F0846_v1.md#upper), the positive distance of that compact hull from zero gives (1).
The [finite search and equivalence](Yin_C_F0846_v1.md#certificate) give the asserted consequences.

For (2), take the half-and-half mixture of the two triple directions.
The first three coordinates in (5) cancel and so do the original first three coordinates by the triangular differential.
The [realization of convex combinations](Yin_C_F0846_v1.md#realization) therefore gives positive deficits tending to zero with every error through order three \(o(\delta)\).
This proves the claimed sharpness of the local order, without matching the full limiting laws at a fixed positive deficit.

## Current assessment

[Selected decision](#decision-four-moments-reviewed)

## Assessment history

### Decision four-moments-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T23:17 |
| status | open |
| reason | Only isolated equal triples can cause first order equality in the second moment. Their fourth cumulant differences have one strict sign. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Four moments](#statement) | Local lower bound with at most three squares of each sign and sharpness for the class. |
| argument | [Directions](#directions) | Nonnegative second difference and identification of all exceptional triples. |
| argument | [Fourth coefficient](#fourth) | Triangular transformation, addition for a separate full-table polynomial, exact signs, sharpness and search implication. |
| support | [Axis A.1](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Per-letter necessity. |
| dependency | [paired moments, total deficit and convex sets](Yin_C_F0846_v1.md#statement) | Table definitions and infinitesimal test. |
| dependency | [finite search and equivalence](Yin_C_F0846_v1.md#certificate) | Equivalence and search under exclusion of zero. |
| dependency | [star polynomials](Yin_C_F0846_v1.md#stars) | Explicit signed sums for star directions. |
| dependency | [paired second moment calculation](Yin_C_F0845_v1.md#reduction) | Second moment with linear and mixed terms. |
| dependency | [bounded sign realization of the moments](Yin_C_F0824_v1.md#argument) | Trace interpretation of paired averages. |
| dependency | [reciprocal series for squares](Yin_C_F0840_v1.md#formal) | Four initial moments at the free tuple. |
| dependency | [uniform small deficit estimate](Yin_C_F0846_v1.md#upper) | Passage from a positive distance to a uniform local lower bound. |
| dependency | [realization of convex combinations](Yin_C_F0846_v1.md#realization) | Realizing the cancelling mixture through order three. |

### Decision four-moments-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T23:20 |
| status | proved |
| reason | The independent review verifies the exceptional triples, addition through the fourth cumulant and the strict fourth sign, and checks sharpness at small positive deficits and the scope of the search. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Four moments](#statement) | Local lower bound with at most three squares of each sign and sharpness for the class. |
| argument | [Directions](#directions) | Nonnegative second difference and identification of all exceptional triples. |
| argument | [Fourth coefficient](#fourth) | Triangular transformation, addition for a separate full-table polynomial, exact signs, sharpness and search implication. |
| support | [Axis A.1](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Per-letter necessity. |
| dependency | [paired moments, total deficit and convex sets](Yin_C_F0846_v1.md#statement) | Table definitions and infinitesimal test. |
| dependency | [finite search and equivalence](Yin_C_F0846_v1.md#certificate) | Equivalence and search under exclusion of zero. |
| dependency | [star polynomials](Yin_C_F0846_v1.md#stars) | Explicit signed sums for star directions. |
| dependency | [paired second moment calculation](Yin_C_F0845_v1.md#reduction) | Second moment with linear and mixed terms. |
| dependency | [bounded sign realization of the moments](Yin_C_F0824_v1.md#argument) | Trace interpretation of paired averages. |
| dependency | [reciprocal series for squares](Yin_C_F0840_v1.md#formal) | Four initial moments at the free tuple. |
| dependency | [uniform small deficit estimate](Yin_C_F0846_v1.md#upper) | Passage from a positive distance to a uniform local lower bound. |
| dependency | [realization of convex combinations](Yin_C_F0846_v1.md#realization) | Realizing the cancelling mixture through order three. |
| review | [Independent review](../audits/reviews/Yin_R_F0851_v1.md#finding) | Independent review of the local four-moment estimate with three squares of each sign and the failure of every smaller order for the class. |
