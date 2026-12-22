---
author: Yin
---

# Polynomial bounds for modular products from the two incidence graphs

In [C564](Yin_C_A0564_v1.md#statement) the upper bound on the modulus for a rational lift involves the size of the multiplier, even when eight-cycles are excluded on one side.
Here we remove that dependence, allow eight-cycles on both sides and use a restriction on six-cycles on just one side.
The number of rows and columns on the outside can be arbitrary.

I developed this argument for Yin on 22 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) under [S25](../strategies/Yin_S_A0025.md#route).
One possible way to achieve a large modulus is to arrange a long succession of equations \(x+x'=y\) on different left coefficients.
Counting on both sides limits the number of such equations.
Many of the remaining equations express a variable using one other variable.
We need the denominators of these expressions to divide a **common** small integer.

## Statement

Let \(G\) be any discrete group and suppose that
\[
  V\in M_{b,d}(\mathbb ZG),\qquad Y\in M_{a,d}(\mathbb ZG),\qquad
  M\in M_{a,b}((\mathbb Z/q\mathbb Z)G),\qquad MV=Y\bmod q ,
                                                                              \tag{1}
\]
where \(a,b,d\) are positive and \(q\ge2\).
Use the supports after collecting terms in the respective coefficient rings.

In each row \(i\) of \(M\), form two bipartite graphs as follows.
Take left terms \(x=(j,g)\) with \(g\in\operatorname{supp}M_{ij}\), right terms \(h=(j,v,u)\) with \(u\in\operatorname{supp}V_{jv}\), and products \(z=(v,gu)\).
Every pair \(x,h\) of the same class \(j\) gives one incidence at \(z\), also when the product of its coefficients vanishes modulo \(q\).
The first graph joins \(x\) to \(z\) and the second joins \(h\) to \(z\).
At a product, the incident pairs have distinct left terms and distinct right terms.
These are the [row graph of C564](Yin_C_A0564_v1.md#graphs-of-the-products) and the disjoint union of the column graphs restricted to this output row.

Fix \(K\ge1\) integral.
In each row assume the following.

* Any two distinct left terms occur together at most \(K\) times, and the same holds for any two distinct right terms.
* In at least one of the two graphs each edge belongs to at most \(K\) simple cycles of length six.
  The choice of graph can vary with the row.

In particular it suffices to have no four-cycles in either graph and no six-cycles on one side.

Write \(a_h\) for the nonzero integer coefficient of a right term and \(y_{i,z}\) for the corresponding coefficient of \(Y\) at the product coordinate.
Include also coordinates occurring only in \(Y\), with an empty list of incidences.
Set
\[
       H=2+\max_{i,z}\left(|y_{i,z}|+\sum_{(x,h)\ {\rm at}\ z}|a_h|\right),
                                                                              \tag{2}
\]
where the maximum on an empty set is zero.
In particular \(H\le 2+\|Y\|_\infty+\|V\|_{\ell^1}\), using the largest absolute coefficient of \(Y\) and the sum over all entries and labels of \(V\).

There is a computable positive integer \(C=C(b,K)\) such that
\[
 q>H^C
      \quad\Longrightarrow\quad
      Y=M'V,\qquad M'\in M_{a,b}(\mathbb QG),\qquad
            \operatorname{supp}M'_{ij}\subseteq\operatorname{supp}M_{ij}.       \tag{3}
\]
In each row the rational coefficients of \(M'\) can be written with a common positive denominator, with this denominator and all absolute numerators bounded by \(H^C\).
The rational solution need not reduce to the prescribed \(M\).

In particular, if appending \(Y\) to \(V\) increases regular rank, then \(q\le H^C\).
For fixed \(b,K\), even allowing arbitrarily many left terms and unbounded multiplicities of products, the modulus cannot then give a loss faster than every constant times \(\log(2+\|V\|_{\ell^1}+\|Y\|_{\ell^1})\) through the factor \(1/q\).
This concerns the gain from the modulus only.
It imposes no general bound on the determinant of the input matrices.

## Argument

Fix a single row and suppress its index.
The system on the left coefficients is
\[
                       \sum_{(x,h)\ {\rm at}\ z}a_h X_x=y_z .                  \tag{4}
\]
We have a solution modulo \(q\).
Except for the matching property at a product and the hypotheses on the two graphs, we use only that the available pairs are complete rectangles, one per class.
We may set variables in classes with no right terms to zero.

During elimination retain a set of active variables.
A variable removed from this set will either be reserved as one of a bounded list of parameters or expressed in these parameters.
For class \(j\), let \(m_j\) be the number of active variables and \(t_j\) the original number of right terms.
Use
\[
                           D=\max_j m_j t_j .
\]
In counting incidences use only active variables and all their right terms.
Thus product multiplicities can decrease.
All the graph restrictions are inherited.

### Triangles

We use the triangle removal lemma in the form stated on [p. 1 of Conlon and Fox, arXiv v1](../literature/pdf/CF13b.pdf#page=1), also the case of a triangle in Theorem 1.1 on p. 2.
Their [survey](../audits/literature/CF13b/readme.md#yin) attributes the triangle result to Ruzsa and Szemerédi.
Here is the quantitative existence argument we need, included to make computability clear.
It uses the mean square increment of their Section 2.1, pp. 6–7, with weights for unequal parts.
We checked the statement and this method in that edition without auditing the source proof.

For rational \(0<\theta<1\), a simple graph on \(n\ge1\) vertices containing at least \(\theta n^2\) edge-disjoint triangles has at least \(c(\theta)n^3\) triangles for a computable positive rational \(c(\theta)\).
To see this take \(\epsilon=\theta/10\).
In a partition, weight each ordered pair of parts \(A,B\) by \(|A||B|/n^2\), and use the density of the adjacency matrix on \(A\times B\), including the diagonal when the parts agree.
Call the pair irregular if two subsets of relative sizes at least \(\epsilon\) give a density differing by more than \(\epsilon\).
If the total weight of irregular pairs exceeds \(\epsilon\), refine by all witnessing subsets.
With \(k\) parts there are then at most \(k2^{2k}\) nonempty parts.
The weighted sum of squared densities increases by more than \(\epsilon^5\).
Indeed the increment on each rectangle before weighting is the mean squared deviation of the new densities from the old density.
On an irregular rectangle, averaging first on the witnessing subrectangle gives a contribution greater than \(\epsilon^4\).
The sum is at most one, so starting with one part gives after at most \(\lceil\epsilon^{-5}\rceil\) refinements a partition with irregular weight at most \(\epsilon\) and a computable bound \(k_*\) on its size.

Delete edges touching parts of size below \(\epsilon n/k_*\), edges of irregular pairs and edges of pairs of density below \(3\epsilon\).
These deletions cost at most \(5\epsilon n^2\) edges altogether.
A triangle survives, since an edge belongs to at most one of the specified disjoint triangles.
Let \(A,B,C\) be its parts, allowing repetitions.
In the original graph at least \((1-2\epsilon)|A|\) vertices of \(A\) have at least \(2\epsilon|B|\) neighbors in \(B\) and \(2\epsilon|C|\) in \(C\).
Otherwise a set of relative size at least \(\epsilon\) witnesses irregularity with one of the two parts.
For each such vertex, the two neighbor sets have mutual edge density at least \(2\epsilon\), by regularity on \(B,C\).
Every ordered triple counted has three distinct vertices since there are no loops.
Dividing by six therefore allows
\[
                c(\theta)=(1-2\epsilon)(2\epsilon)^3(\epsilon/k_*)^3/6.
\]

### Products with at least three active terms

For each rational \(\tau>0\), once \(D\) exceeds a computable bound depending only on \(b,K,\tau\), at most \(\tau D\) active incidences lie at products with at least three active terms.
It suffices to prove this for \(0<\tau<1\).

At each such product select disjoint triples of incidences, leaving at most two unused.
For multiplicity \(l\ge3\) this gives \(\lfloor l/3\rfloor\ge l/5\) triples.
If the bound fails, after ordering the triples there is a fixed ordered triple of classes giving at least
\[
                      \gamma D\quad\text{triples},\qquad
                      \gamma=\tau/(5b^3).
\]
Classes may repeat.
For two different slots of classes \(j,k\), the common neighbor bounds give
\[
           \gamma D\le K m_jm_k,\qquad \gamma D\le K t_jt_k .
\]
Indeed each pair of terms occurs at at most \(K\) products and can be used at most once at each.
Put \(\alpha=\gamma/K\).
Since \(m_jt_j\le D\), each of the two pair products lies between \(\alpha D\) and \(D/\alpha\).
Using all three pairs bounds each individual count \(m_j,t_j\) of a slot by \(\alpha^{-3/2}\sqrt D\), by multiplying the two incident pair products and dividing by the opposite one.

On the side with the six-cycle condition take the simple graph of triangles given by the three terms of these selected triples.
It uses \(n\le L\sqrt D\) vertices with \(L=3\alpha^{-2}\).
Each graph edge belongs to at most \(K\) of the listed triples, so greedily keep at least \(\gamma D/(3K)\) edge-disjoint triangles.
Retain only their edges and for each edge remember the product giving its triangle.
In this smaller graph any triangle besides the retained ones has its edges from three different products.
Indeed two intersecting edges at the same product came from the same triple by disjointness there.
They determine the triangle.
Three different products and the three distinct terms give a simple six-cycle in the appropriate incidence graph.
The cycle determines the triangle.
The original active incidence count is at most \(bD\), so there are at most \((1+K)bD\) triangles in the smaller graph.

On the other hand \(n^2\ge\gamma D/(3K)\) and the retained count is at least \(\theta n^2\) with \(\theta=\gamma/(3KL^2)\).
The previous estimate gives at least \(c(\theta)n^3\) triangles.
This contradicts the preceding linear bound for all sufficiently large \(D\), with a computable threshold.

### Removing a fixed fraction and controlling the number of rounds

Put
\[
        C_0=4Kb,\qquad \rho=1/(2C_0^2),\qquad A=8Kb/\rho .
\]
Use the preceding threshold \(D_0\ge1\) with \(\tau=\rho/8\).
Stop if \(D\le D_0\), reserving the remaining at most \(bD_0\) variables as parameters.

When \(D>D_0\), for each class \(j\) perform the following selections on the same active system, before removing any variables.

* Select every variable occurring in at least \(t_j/4\) products of current multiplicity one.
* Of the others, select each variable occurring in at least \(t_j/4\) products of current multiplicity two with its partner of a class \(k\) satisfying \(m_k\le A t_j\).

Remove all selected variables from the active set.
We describe below how to express them using a bounded number of parameters.
Write \(m'_j,D'\) for the next counts.

Every surviving variable in class \(j\) has at least \(t_j/2\) incidences at products with at least three terms or at two-term products with \(m_k>A t_j\).
For this second kind, \(t_k<D/(A t_j)\).
Counting the pairs of right terms at the latter products gives at most \(KbD/A\) such incidences for the class.
The right terms are ordered with the class \(j\) term first, so this bound also permits \(j=k\).
Thus
\[
                   m'_j t_j/2\le \rho D/8+KbD/A,\qquad D'\le\rho D.          \tag{5}
\]

The shrinkage alone would leave a logarithmic dependence on the original counts.
For a surviving variable of class \(j\), fewer than \(t_j/4\) incidences are singletons.
Among its incidences with partners, at most \(t_j/4\) can have even one partner from a class \(k\) with \(m_k<t_j/C_0\).
Indeed there are at most \(b t_j/C_0\) such variables, each co-occurring at most \(K\) times with the given one.
At each of at least \(t_j/2\) remaining incidences choose a partner.
Counting now on the right gives
\[
             m'_j t_j/2\le K\sum_{k:m_k\ge t_j/C_0} t_jt_k .
\]
Each summand has \(t_jt_k\le C_0D\).
Taking a class attaining \(D'>0\), we have found a product of **original** counts satisfying
\[
                  D'/C_0\le t_jt_k\le C_0D .                                  \tag{6}
\]
Two rounds later the next such product is at most \(C_0\rho D'<D'/C_0\) by (5).
Thus the products chosen in rounds of the same parity strictly decrease.
There are at most \(b^2\) different products.
Allowing a final round with \(D'=0\), at most \(2b^2+1\) rounds are needed.

### Shared neighbors and common denominators

For the second selection in a class \(j\) put \(t=t_j\).
Each selected variable \(x\) has a set \(U_x\) of at least \(\sigma t\) distinct partners in its qualifying two-term products, with \(\sigma=1/(4K)\).
Each neighbor can account for at most \(K\) incidences.
The sets have size at most \(t\), and their union has size at most \(Bt\) with \(B=bA\).
For each variable and each of its neighbors choose one witnessing product.

Reserve as parameters a maximal list of these variables whose sets have pairwise intersection of size less than \(\beta t\), where \(\beta=\sigma^2/(2B)\).
For a list of length \(l>0\), Cauchy–Schwarz on the counts at each neighbor gives
\[
                (l\sigma t)^2\le Bt(lt+l^2\beta t),
            \qquad l\le 2B/\sigma^2 .                                        \tag{7}
\]
Assign every other variable of this selection to a reserved variable \(r\) on the list with at least \(\beta t\) common neighbors.

Keep the following induction invariant.
Every previously removed variable is represented by
\[
                             E X_x=F_x(w),                                    \tag{8}
\]
where \(E>0\) is the same integer for all of them and \(F_x\) is an integral affine linear form in the reserved variables \(w\).
For a reserved variable use its tautological expression.
These equations hold for every solution of (4), both rationally and modulo \(q\), using its actual reserved entries.
Start with \(E=1\).
Assume \(E\) and the sums of absolute coefficients of the \(F_x\), including the constant terms, are at most \(H^c\) with \(c\ge1\).
By multiplying (4) by \(E\) and replacing previously removed terms we have
\[
                     E\sum_{\rm active}a_h X_x=R_z(w),                         \tag{9}
\]
with sums of absolute coefficients at most \(H^{c+1}\) by (2).

For each new variable \(x\) to be expressed, obtain equations
\[
                            E d_i X_x=B_i(w),\qquad 0<|d_i|\le H^2,            \tag{10}
\]
where \(w\) now includes the new reserved variables.
For a first-selection variable use its singleton equations (9), with \(d_i=a_h\).
Otherwise take a common neighbor \(u\) of \(x,r\) and use the two chosen equations
\[
    E(a X_x+b_1 X_u)=R,\qquad E(c_1 X_r+d X_u)=R'.
\]
Multiplying the first by \(d\) and subtracting \(b_1\) times the second gives
\[
                        E ad X_x=dR-b_1 R'+E b_1 c_1 X_r .
\]
Use all the common neighbors just specified.
This is valid even if the neighbor will itself be removed in this round.
Each right side of (10) has sum of absolute coefficients at most \(3H^{c+2}\).

Let \(g_x\) be the positive gcd of the \(d_i\) for \(x\).
We claim the least common multiple of **all** the \(g_x\) in the round is bounded by \(H^{C_1}\) with a computable integer \(C_1=C_1(b,K)\).
For singletons of a fixed class, each gcd uses at least \(t/4\) different positions of the same list of \(t\) right coefficients.
For a prime \(p\), write \(v_p\) for its exponent in a nonzero integer.
The maximum \(v_p(g_x)\) on these variables, multiplied by \(t/4\), is at most the sum of the \(v_p\)'s on the list.
Multiplying by \(\log p\) and summing gives a least common multiple at most \(H^4\).

For each fixed class and reserved \(r\) in (7), keep two lists.
The first is again the \(t\) right coefficients in the class.
The second lists the partner coefficients \(d\) at the chosen products of \(r\), one position per neighbor, of length at most \(t\).
For each \(x\) assigned to \(r\), its multipliers \(ad\) use at least \(\beta t\) distinct positions in **each** list.
Indeed different neighbors of \(x\) occur at different two-term products, using different right terms at \(x\).
They are different neighbors at \(r\) as well.
Repeated numerical coefficients cause no difficulty since positions are counted.
Thus for each prime, \(\beta t\max_x v_p(g_x)\) is at most the sum of the exponents on the two lists.
The resulting least common multiple is at most \(H^{2/\beta}\).
Using (7) and the \(b\) classes proves the claim, for example with
\[
                    C_1=\left\lceil b(4+(2B/\sigma^2)2/\beta)\right\rceil .
\]

There is also a bounded integer combination realizing each gcd.
For integers of absolute value between one and \(W\) with gcd \(g\), change the sign of the first if needed to make it a positive \(d_1\).
In \(\mathbb Z/d_1\mathbb Z\) reach the residue of \(g\) from zero using additions or subtractions of the remaining entries.
It belongs to their generated subgroup by the integer gcd identity.
A shortest path has fewer than \(d_1\) steps by deleting repetitions.
Its signed sum has modulus at most \(d_1 W\), so correcting by a multiple of \(d_1\) gives \(g\) with total absolute coefficients at most \(3W\).
This also works for a single entry.

Apply this combination to (10) with \(W=H^2\), then multiply by the quotient of the round's common multiple by \(g_x\).
Multiply the old forms in (8) by the same common multiple of the round.
This replaces \(E\) by \(E\) times that common multiple and preserves (8) on all solutions.
The exponent \(c\) can be replaced by \(c+C_1+8\), since \(H\ge2\).
In particular no division by a nonunit modulo \(q\) has occurred.

### The remaining finite system

By (5)–(7) the number \(l_0\) of reserved variables and the final exponent \(c\) are bounded computably in \(b,K\).
All variables now have expressions (8).
Insert them into (4) multiplied by \(E\), obtaining an integral system \(Lw=f\) on the reserved variables, with coefficients and right sides bounded in modulus by \(H^{c+1}\).
The original solution yields a solution modulo \(q\).
If this system is inconsistent over \(\mathbb Q\), some square minor of \([L\ f]\) of size \(\operatorname{rank}_{\mathbb Q}L+1\) is a nonzero integer.
It vanishes modulo \(q\) since the last column there is a linear combination of the others and all minors of \(L\) of this size are zero over the integers.
Its absolute value is at most
\[
                           (l_0+1)!\, H^{(c+1)(l_0+1)} .                       \tag{11}
\]
For \(q\) larger than this bound, consistency over \(\mathbb Q\) follows.
Use a full minor of \(L\) of its rank, putting the other unknowns equal to zero.
The selected columns span the image, so solving on the selected rows gives a solution of all equations.
Cramer's formula gives common denominator and numerators bounded by (11), also allowing the zero solution in rank zero.

Now divide (8) by \(E\) over \(\mathbb Q\).
These entries satisfy (4) because its multiplied equations are exactly the remaining system and the reserved forms were tautological.
Their common denominator and absolute numerators are bounded by (11) times \(H^c\).
Enlarging the exponent by a computable integer to absorb the factorial proves (3) in this row.
The estimate is independent of the output row, so it applies to the whole matrix.
Finally \(\binom{V}{Y}=\binom{I_b}{M'}V\) would have the same kernel as \(V\), proving the rank assertion.

## Current assessment

[Selected decision](#decision-reviewed-two-incidence-graphs)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T13:40 |
| status | open |
| reason | The two incidence counts, the bounded list of scales and the simultaneous integer elimination await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All graph and size hypotheses, rational representation (3) with common denominators by row, and the rank consequence. |
| argument | [Argument](#argument) | Triangle count with unequal parts, both incidence estimates, removal rounds, simultaneous gcd bounds, integral combinations and final minors. |
| support | [CF13b](../audits/literature/CF13b/readme.md#yin) | Attribution and statement of triangle removal on pp. 1–2 and the mean square method on pp. 6–7 of the preprint. The argument for the form used is included above. |
| support | [C564](Yin_C_A0564_v1.md#statement) | Product graphs and comparison with the earlier modulus bound. The incidence argument here is self-contained. |

### Decision reviewed-two-incidence-graphs

| Field | Value |
| --- | --- |
| date | 2026-12-22T13:44 |
| status | proved |
| reason | Counting incidences on both sides bounds the number of removal rounds. Taking common divisors before substitution bounds a simultaneous denominator. The independent finding verifies both steps, including composite moduli and repeated classes. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All graph and size hypotheses, rational representation (3) with common denominators by row, and the rank consequence. |
| argument | [Argument](#argument) | Triangle count with unequal parts, both incidence estimates, removal rounds, simultaneous gcd bounds, integral combinations and final minors. |
| support | [CF13b](../audits/literature/CF13b/readme.md#yin) | Attribution and statement of triangle removal on pp. 1–2 and the mean square method on pp. 6–7 of the preprint. The argument for the form used is included above. |
| support | [C564](Yin_C_A0564_v1.md#statement) | Product graphs and comparison with the earlier modulus bound. The incidence argument here is self-contained. |
| review | [R1224](../audits/reviews/Yin_R_A1224_v1.md#finding) | Entire proof and source attribution, effective bounds, repeated classes, common row denominators, arbitrary moduli and the single-factor rank consequence. |
