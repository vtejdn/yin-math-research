---
author: Yin
---
# Sums of rational functions on abelian cosets of a right-ordered group

An entry of a Schur complement may involve many unrelated abelian subgroups.
We expand each fraction only in its own abelian subgroup.
The resulting functions can be added on the whole group.
Their cancellations decide whether the affiliated sum is zero or invertible, and a finite calculation at its largest surviving term gives a determinant bound.

I developed this argument on 23 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It uses the [ordered comparison of C1418](Yin_C_A1418_v1.md#keeping-only-terms-at-equal-levels).
The [cyclic sums of C510](Yin_C_A0510_v1.md#cyclic-inverses) motivated the question of simultaneous cancellation.
Here denominators may vanish on the torus and there is no assumption of absolute summability.

## Statement

Fix a group \(G\) with a total order invariant under right multiplication, and a subfield \(K\subseteq\mathbb C\).
Use the [logarithmic ring and ordinary logarithm](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) of the finite group von Neumann algebra, with left convolution and summed diagonal trace.
Thus \(\ell_G(X)=\mathrm t\log |X|\) includes the kernel, and its finiteness on a member of the ring means that the inverse belongs to the ring.

### Definition of the expansion on each coset

For a finitely generated abelian subgroup \(H\) write \(K(H)=\operatorname{Frac}(KH)\).
Interpret an element \(f\) of this field both as an affiliated operator on \(G\) and as its [Malcev–Neumann expansion](Yin_C_A0517_v1.md#statement) for the **reverse** of the restricted order.
This restriction is two-sided since \(H\) is abelian.
Thus each nonempty subset of the support has a largest element in the given order.
For \(s\in G\) expand \(fs\) by translating this function to \(Hs\) on the right, and extending by zero elsewhere.

For any finite expression
\[
             S=\sum_{i=1}^m f_i s_i,\qquad
             f_i\in K(H_i),\quad s_i\in G,                          \tag{1}
\]
write \(F\) for the sum of these functions on \(G\).
No multiplication of arbitrary series on \(G\) is used.

### The dichotomy and the bound

1. If \(F=0\) then \(S=0\).
   Every such relation between the summands of (1) follows by finite linear operations from identities within the individual fields, translating coset representatives, and identifying fractions on common subgroups at the same coset representative.
   These operations may use intersections of the original subgroups.

2. Otherwise \(S\) is a unit of the logarithmic ring.
   Write \(z=\max\operatorname{supp}F\), \(a=F(z)\).
   There is a finite identity
   \[
        S=a z+\sum_{j=1}^l p_j^{-1}b_j,\qquad
        p_j\in K H_{i(j)},\quad b_j\in KG,                         \tag{2}
   \]
   where \(p_j\) has largest label \(1\) with coefficient one and all labels of \(b_j\) are strictly below \(z\).
   Each \(b_j\) lies on the corresponding translated coset.
   In particular
   \[
          \ell_G(S)\ \ge\ \log|a|-\sum_j\ell_G(p_j)
                     \ \ge\ \log|a|-\sum_j\log\|p_j\|_1 .          \tag{3}
   \]
   The last norm is the sum of the absolute coefficients.
   The identities used to obtain (2) are of the same kinds as in part 1.

3. Suppose every \(f_i\) is a Laurent polynomial over \(\mathbb Z\) on \(H_i\) divided by a product of factors \(1-h\) with \(1\ne h\in H_i\).
   If \(F\ne0\) then
   \[
                          \ell_G(S)\ge\log|a|\ge0 .                 \tag{4}
   \]
   This includes denominators \(1+h\) for nonidentity \(h\) by multiplying by \(1-h\).

The two alternatives are exclusive.
In particular the expansion determines an injective linear map from the span of (1) inside the affiliated algebra into the space of functions on \(G\), independently of the choice of expressions for a given sum.
The map uses the chosen right order.

## Argument

### Passing from a formal relation to a finite identity

Use the [series field on a two-sided order](../audits/literature/DR97/Yin_U005.md#malcev-neumann-foundation-and-optional-free-field-identification) only for the abelian subgroups.
Write \(E_H\) for the field of all such series for the reverse order on \(H\).
For \(J\le H\), the inclusions on finite sums give compatible field embeddings on fractions and series, using the same convolution coefficients.
For the analytic interpretation each nonzero denominator in \(KH\) has finite ordinary logarithm, for instance by [C1418, (2)](Yin_C_A1418_v1.md#statement) for a single entry.
The group is torsion-free by the order, so the finitely generated abelian groups used here are free abelian.
The fraction fields therefore embed in the logarithmic ring by [the inverse criterion and multiplicativity](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms).
Their embeddings agree on common subgroups.

Close the finite family of \(H_i\) under intersections and include the trivial group.
For each member construct a \(K(H)\)-linear retraction
\[
                        P_H:E_H\longrightarrow K(H)
\]
which restricts to \(P_J\) on \(E_J\) whenever \(J\) is a smaller member inside \(H\).
Start with the identity for the trivial group and proceed by inclusion.

At the step for \(H\), prescribe the map on
\[
           V_H=\sum_{\substack{J\text{ in the family}\\J<H}}
                           \sum_{u\in H} E_J u\subset E_H
\]
by sending \(x u\) to \(P_J(x)u\).
Here and below sums of spaces mean finite linear combinations.
To see that the prescription is well defined, consider any finite relation among such translates.
Partition the union of the finitely many cosets by the list of cosets to which a point belongs.
Restriction of a series to any part is again a series, since a subset of its support retains the order property.
For a nonempty part choose \(t\) in the part and let \(L\) be the intersection of its listed subgroups.
The part lies in \(Lt\), as cosets \(Ju\) through \(t\) are \(Jt\).
Each restricted summand has the form \(y t\) with \(y\in E_L\).
In its original \(Ju\) the same summand is \((y t u^{-1})u\).
Compatibility and \(K(J)\)-linearity give
\[
                    P_J(y t u^{-1})u=P_L(y)t .
\]
Thus the images of the restricted summands sum to zero on applying the prescription, by \(K\)-linearity of \(P_L\).
Summing over the parts proves the assertion.

The map on \(V_H\) is \(KH\)-linear by translating the representatives and is the identity on \(KH\).
It extends to the \(K(H)\)-span in \(E_H\) by division, since any finite relation with fraction coefficients can be cleared by a common nonzero element of \(KH\).
It is then the identity on \(K(H)\), and a vector space complement in \(E_H\) completes the extension.
This proves the induction.

Now if \(F=0\), use the same finite partition on the original cosets \(H_i s_i\) in \(G\).
Right translation preserves the order, so each piece pulled back to a subgroup is a series as before.
For a part through \(t\) let its pieces be \(y_i t\), with \(\sum_i y_i=0\) in \(E_L\) over the listed indices.
After projection the pieces give \(P_L(y_i)t\), with sum zero.
Reassembling each summand gives \(f_i s_i\), since \(P_{H_i}\) fixes the fraction \(f_i\).
This gives a finite identity of the asserted kind.
Indeed the pieces used in the identity are the finitely many rational functions \(P_L(y_i)\), with equalities after reassembly inside \(K(H_i)\) and equalities of sums inside \(K(L)\).
The proof uses no compatibility between left translation and the ambient order.

### Truncating a fraction at an arbitrary cut

Fix a fraction on \(Hs\) and a downward closed subset \(D\) of \(G\).
Its expansion restricted to \(D\) is again given by a fraction on \(Hs\).
We prove the additional assertion that its denominator can have largest label \(1\) with coefficient one, and that its numerator has support after translation contained in \(D\).

Normalize the original denominator at its largest term.
Treat one numerator monomial \(c u\), \(u\in H\), at a time, so that before translation the fraction is
\[
             \frac{c u}{1-\sum_{j=1}^v c_j h_j},\qquad h_j<1 .
\]
Expand geometrically, as a sum over finite words in the \(v\) letters with the indicated weights.
The test for membership in \(D\) is a test on the count vector \(\nu\in\mathbb N^v\), namely
\[
                        u h_1^{\nu_1}\cdots h_v^{\nu_v}s\in D.
\]
It is upward closed in the coordinatewise order because the elements of \(H\) commute and the final translation is on the right.

Every infinite sequence in \(\mathbb N^v\) has an infinite coordinatewise nondecreasing subsequence by successive extractions, since a sequence of natural numbers either has an infinitely repeated value or has a strictly increasing subsequence.
Thus every upward closed set has finitely many minimal vectors and is the union of their upper orthants.
This argument also proves that the expansion by words is valid.
For a fixed label its count vectors form an antichain, hence are finite in number, and an infinite strictly increasing sequence of labels would contradict the subsequence property.
Multiplication by the denominator cancels every nonempty word against its first letter followed by the remaining word.
These arguments include the case of no letters, with the single empty word.

Choose a cap in each coordinate dominating that coordinate of each minimal vector, using zero if the test is empty.
Read the word while keeping each count only up to its cap.
Acceptance is determined by the final state.
On removing all steps that preserve the state, only finitely many state paths with specified advancing letters remain possible, since each advance increases the sum of the capped counts by one.
At a state, arbitrary consecutive steps preserving it contribute the geometric factor
\[
                     \left(1-\sum_{j\text{ capped at the state}}
                                      c_j h_j\right)^{-1},
\]
where a capped coordinate is one already at its cap.
Multiplication along the path and summation over the accepting paths therefore give a rational function with normalized denominator.
All these operations take place in the commutative series field.

When the original denominator is a product of \(1-h\), invert the label of each factor with \(h>1\), absorbing the sign and monomial in the numerator.
For the resulting list of labels below \(1\), repetitions allowed, expand by one exponent per factor.
The same upper orthants describe the truncation.
Use finite inclusion-exclusion, since each nonempty intersection of orthants is itself an orthant and summing over it just shifts the numerator.
Thus the denominator can still be taken to be a product of such factors and integral coefficients stay integral.

In all cases take a common normalized denominator for the numerator monomials.
Multiplying the restricted series by this denominator gives the numerator, so after translation its support lies in \(D\).
In fact left multiplication by any of the denominator labels cannot raise a point of \(Hs\), by right invariance.
This finishes the truncation proof.

### From the first surviving coefficient to a square matrix

A finite union of the translated supports has a largest member in each nonempty subset.
For \(F\ne0\) take \(z,a\) as in part 2 and truncate each summand to the labels strictly below \(z\).
The difference between (1) and the right side of (2) now has zero expansion.
Part 1 applies to that difference, giving (2) inside the logarithmic ring.

Let \(P\) be the diagonal of the \(p_j\), \(b\) the column of the \(b_j\), and \(\mathbf 1\) the column of ones of the same length.
The bounded matrix
\[
                          M=\begin{pmatrix}
                                P&b\\ -\mathbf 1^t&a z
                              \end{pmatrix}
\]
has Schur complement \(S\).
Assign row levels \(u\) at all row sites of group coordinate \(u\).
Use the same column levels except for the last column, with level \(z u\).
Every entry connects to a row at or below its column level, and the comparisons are unchanged by simultaneous right translation.
One may restrict to the countable subgroup generated by the labels, with unchanged trace by the coset decomposition, and embed its countable linear order in the real line by successive insertions.
The [equal-level comparison (3) of C1418](Yin_C_A1418_v1.md#keeping-only-terms-at-equal-levels) keeps the matrix
\[
                          M_0=\begin{pmatrix}
                                I&0\\ -\mathbf 1^t&a z
                              \end{pmatrix}.
\]
It gives \(\mathrm t\log(I+t M^*M)\ge\mathrm t\log(I+t M_0^*M_0)\) for all \(t>0\).
Subtract the size times \(\log t\) and let \(t\) increase to infinity.
Monotone convergence after subtracting from a constant gives \(\ell_G(M)\ge\ell_G(M_0)=\log|a|\), with the factor two on both sides cancelled.
Elementary shears over the logarithmic ring have logarithm zero by sign conjugation to the inverse and multiplicativity.
Eliminating \(P\) gives
\[
                         \ell_G(M)=\sum_j\ell_G(p_j)+\ell_G(S).
\]
The coefficient norm bounds the operator norm of each \(p_j\), proving (3).

For the integral case each \(1-h\) in the denominator has logarithm zero.
Indeed \(h\) has infinite order, so its trace distribution is uniform on the circle by its moments.
The integral of \(\log|1-e^{it}|\) against normalized arc length is zero, for instance by integrating the absolutely convergent logarithm series at radius \(r<1\) and letting \(r\) increase to one.
For \(r\ge1/2\), the identity \(|1-r e^{it}|^2=(1-r)^2+r|1-e^{it}|^2\) gives an integrable logarithmic majorant near zero.
Multiplicativity and the integral expansion at every coset prove (4).
Finally, additivity of expansions and the dichotomy applied to differences give the linear injection claimed above.

## Current assessment

[Selected decision](#decision-reviewed-coset-expansions)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T14:09 |
| status | open |
| reason | The compatibility, truncation and determinant arguments await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Expansions on abelian cosets, finite identities for all cancellations, the logarithmic dichotomy and the integral sign under the denominator hypothesis. |
| argument | [Argument](#argument) | Compatible retractions on subgroup intersections, truncation by capped counts, the equal-level estimate and elimination. |
| dependency | [DR97, U005](../audits/literature/DR97/Yin_U005.md#malcev-neumann-foundation-and-optional-free-field-identification) | Series fields only on the reversed two-sided orders inside the abelian subgroups. |
| dependency | [HS07, U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Ring, ordinary determinant with the kernel counted, unit criterion and multiplicativity. |
| dependency | [C513](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) | Passage to summed matrix traces and elementary shears in the logarithmic ring. |
| dependency | [C1418](Yin_C_A1418_v1.md#decision-reviewed-ordered-matchings) | Individual nonzero group-ring elements and the ordered deletion estimate (3) for bounded matrices. |
| support | [C517](Yin_C_A0517_v1.md#statement) | Convention for series, with order reversed here. |
| support | [C510](Yin_C_A0510_v1.md#cyclic-inverses) | Earlier question about coefficients of translated cyclic inverses. |

### Decision reviewed-coset-expansions

| Field | Value |
| --- | --- |
| date | 2026-12-23T14:14 |
| status | proved |
| reason | I accept the proof after R1375. The retractions establish finite identities without prescribing how to find a retraction. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Expansions on abelian cosets, finite identities for all cancellations, the logarithmic dichotomy and the integral sign under the denominator hypothesis. |
| argument | [Argument](#argument) | Compatible retractions on subgroup intersections, truncation by capped counts, the equal-level estimate and elimination. |
| dependency | [DR97, U005](../audits/literature/DR97/Yin_U005.md#malcev-neumann-foundation-and-optional-free-field-identification) | Series fields only on the reversed two-sided orders inside the abelian subgroups. |
| dependency | [HS07, U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Ring, ordinary determinant with the kernel counted, unit criterion and multiplicativity. |
| dependency | [C513](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) | Passage to summed matrix traces and elementary shears in the logarithmic ring. |
| dependency | [C1418](Yin_C_A1418_v1.md#decision-reviewed-ordered-matchings) | Individual nonzero group-ring elements and the ordered deletion estimate (3) for bounded matrices. |
| support | [C517](Yin_C_A0517_v1.md#statement) | Convention for series, with order reversed here. |
| support | [C510](Yin_C_A0510_v1.md#cyclic-inverses) | Earlier question about coefficients of translated cyclic inverses. |
| support | [NR17](../literature/pdf/NR17--arxiv-v2.pdf#page=3) | Nagel and Römer, arXiv v2, Remark 3.1(i), p. 3, for Dickson's lemma with the coordinatewise order. The subsequence argument here proves the needed form directly. See also [AA20, arXiv v1, Theorem 1.1(1)](https://arxiv.org/pdf/1812.03024v1#page=1) as checked in R1375. |
| review | [R1375](../audits/reviews/Yin_R_A1375_v1.md#finding) | Independent inspection of the full statement and argument including the inverse criterion, cancellation, truncation and the two logarithmic bounds. |
