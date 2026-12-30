---
author: Yin
---

# Exact lower ranks on reduced words and a stably finite algebra with properly infinite tensor square

I compared the free and commuting extensions of the ranks in [C2489](Yin_C_A2489_v1.md#statement) for Yin on 30 December 2026 UTC.
The comparison on [S49](../strategies/Yin_S_A0049.md#route) concerns the use of these coefficients in regular group rank tests.
A scalar lower bound passes without loss through arbitrarily long reduced words.
This also gives a two-generated example separating stable finiteness of one algebra from the tensor hypothesis of [C650](Yin_C_A0650_v1.md#statement).

## Statement

### Lower ranks on reduced words

Let \(k\) be a field and \(A_i\) a nonempty family of unital \(k\)-algebras, with normalized Sylvester matrix ranks \(r_i\) as in C650.
Use \(r\) for the [greatest extending rank of C820](Yin_C_A0820_v1.md#decision-reviewed-coproduct-ranks) on the unital free product \(A=*_{k,i} A_i\).
The \(r_i\) agree with ordinary rank on \(k\) by elimination.
For each \(i\) take a subspace \(V_i=k1\oplus L_i\subseteq A_i\) with a chosen complement \(L_i\) to the scalar line.
Let \(W\) be the \(k\)-span of the empty product and all products of letters from the **\(L_i\)** with neighboring indices distinct.
Then
\[
           \inf_{0\ne f\in W} r(f)
             =\inf_i\ \inf_{0\ne a\in V_i}r_i(a).                    \tag{1}
\]
For a single nonzero \(f\), one can restrict the right side for its lower bound to the finitely many spaces spanned by one and the letters occurring from each factor in a reduced basis expansion.
For a nonzero constant take lower bound one.
In particular \(r\) is faithful if all \(r_i\) are faithful.

For regular ranks on complex group rings this gives (1) on the free product of the groups.
For example choose \(V_i\) spanned by \(1\) and a finite list of nonidentity group elements.
Every nonzero linear combination of reduced words in those nonidentity letters has rank bounded below by the infimum of the single-list bounds, regardless of word length or the number of terms.
A nonzero element of rank less than one forces a nonzero combination of rank less than one on one of its syllable lists with the identity allowed.

### A tensor square

There is a **two-generated prime** unital complex algebra \(P\) with center \(\mathbb C\), with a faithful normalized Sylvester matrix rank and hence stably finite, for which \(P\otimes_{\mathbb C}P\) has properly infinite unit.
Every algebraic tensor power of order at least two consequently fails the rank condition and has no normalized Sylvester matrix rank.
No finite presentation of \(P\) is asserted.

## Argument

### A first dependent word

In each \(A_i\) choose a basis consisting of one and letters, including a basis of \(L_i\) among the letters.
The empty word and words in the letters with consecutive factors distinct form a basis for \(A\).
For completeness, they span by multiplication within each factor.
On the vector space of formal reduced words the summands for a fixed \(i\) are copies of \(A_i\) indexed by suffixes empty or starting outside \(i\), with the empty prefix representing the identity in each copy.
Use the left regular action in each copy.
The resulting simultaneous action of the free product takes the basis vector of the empty word to the corresponding basis vector under each reduced word.
This proves independence.
Thus \(W\) is spanned by the reduced basis words using only the chosen bases of the \(L_i\).
The distinction about scalars matters.
For example in \(A_1=\mathbb C^3\) with equal weights and \(t=(1,2,3)\), the space \(\operatorname{span}(1,t)\) has minimum nonzero rank \(2/3\).
If one could insert the identity of a second factor between two \(t\)'s, the span would include \(t^2\) and thus all coordinate projections, of rank \(1/3\).

For nonzero \(f\) take the finite set of reduced words of its support and all their suffixes, including the empty word.
Use one coordinate \(x_w\) for each, ordered by increasing length with arbitrary tie breaking.
There is one input \(x_{\varnothing}\).
Each nonempty word with first letter \(a\) from factor \(i\) has equation
\[
                        x_{aw}-a x_w=0
\]
in the block \(Z_i\).
Let \(F\) be the nonzero scalar row of the coefficients of \(f\) on this list.
By [the computation formula of C820 (2)](Yin_C_A0820_v1.md#right-submodules-and-the-value-of-a-system),
\[
                1-r(f)=\sup_{V\subseteq\ker F}
                   \left(\dim_k V-\sum_i r_i(Z_i|_V)\right).          \tag{2}
\]
Here \(V\) is a scalar subspace of the coordinate space and restriction uses any basis of \(V\) as columns.
Write \(\delta\) for the right side of (1) with just the occurring factors and their actual letter spans together with one.
We show the expression in (2) is at most \(1-\delta\).

For a given \(V\), scan the coordinate functionals on it in order.
Call one a pivot when independent of the preceding ones.
Use all the pivot coordinates as free coordinates on \(V\).
For each nonempty pivot the associated row in its own block has coefficient one there and other entries only in preceding pivot coordinates.
Consequently \(r_i(Z_i|_V)\) is at least the number of such pivots from factor \(i\) by triangularity.
If the input is not a pivot, this suffices.

Otherwise let \(x_{aw}\) be the first nonpivot, which exists since \(F\ne0\).
All preceding coordinates are free.
In factor \(i\) retain the pivot rows and this one extra row, with the pivot columns from that block and one extra column \(x_w\).
Indeed the suffix \(w\) is empty or starts in a different factor.
In the extra row substitute the scalar expression for \(x_{aw}\) in preceding coordinates.
Eliminate its coefficients on earlier pivot columns of factor \(i\) using the corresponding rows.
Each such row has only one entry on these columns since its suffix starts outside \(i\) or is empty.
The residual entry on \(x_w\) is
\[
                   -a+c1+\sum_{b} c_b b,\qquad c,c_b\in k ,
\]
where the sum uses earlier words \(bw\) from that same factor.
In particular \(b\ne a\) and the entry is nonzero by basis independence.
Every such earlier letter occurs in the expansion or its suffixes.
The residual entry therefore has rank at least \(\delta\).
Indeed the earlier pivot block is invertible, the extra row after elimination has no entry in later columns, and the later pivot block is triangular with diagonal one.
The Sylvester triangular inequality, first separating the later block and then the extra row, gives the stated gain.
Summing the factor ranks gives at least \(\dim_k V-1+\delta\).
This proves the bound in (2), and the reverse bound on infima follows from \(V_i\subseteq W\).

On a finite dimensional subspace a faithful rank is bounded below away from zero on nonzero elements.
Otherwise the spans of elements of rank less than \(1/n\) stabilize to a nonzero space by finite dimension.
It has bases of such elements for arbitrarily large \(n\), forcing rank zero on the whole space by subadditivity.
Thus the finite-list estimate gives faithfulness on elements of the free product, hence on matrices by the product bound for each entry.
The group assertion uses [C820, part 3](Yin_C_A0820_v1.md#analytic-rank-on-a-free-product), taking the complements spanned by the nonidentity letters in the list.

### Two generators

Use \(A=M_b(R)\) and \(D=D_{-1}\) in [C2489](Yin_C_A2489_v1.md#decision-reviewed-incompatible-coefficients).
The first has its faithful matrix rank, normalized by \(b\).
For \(D\) restrict the regular rank of \(\mathbb C[H/\langle\zeta^2\rangle]\) to the indicated direct factor and divide by the trace \(1/2\) of its central idempotent.
This is faithful and normalized.
Choose finitely generated unital subalgebras \(A_0,D_0\) generated by the coefficients in finite tensor expressions for the four elements of \(A\otimes_{\mathbb C}D\) satisfying \(x_i y_j=\delta_{ij}1\) for \(1\le i,j\le2\).
They retain those equations in \(A_0\otimes_{\mathbb C}D_0\) by injectivity of tensoring vector space inclusions over a field.

Take the complex algebra
\[
             T=(A_0*_{\mathbb C}D_0)*_{\mathbb C}
                          \mathbb C[X]*_{\mathbb C}\mathbb C[Y].
\]
The two polynomial rings have faithful ranks by their fraction fields.
By the first part, \(T\) has a faithful rank.
The factors embed unitally and \(T\otimes T\) has the above four elements by using \(A_0\) in the first copy and \(D_0\) in the second.

Use a basis of \(A_0*_{\mathbb C}D_0\) containing one.
A basis of \(T\) consists of words in its nonscalar basis letters and \(X,Y\), with no adjacent letters of the first kind.
Here powers of \(X\) or \(Y\) are written as repeated letters, including each repetition in the length.
For nonzero \(f,g\in T\), \(fXg\ne0\).
Indeed the maximal-length terms from the two expansions concatenate around \(X\) without reductions, and the known lengths identify the two words separately.
This proves primeness.
A central element \(f\) commutes with \(X^l\) for \(l\) larger than its longest basis word if \(f\ne0\).
Comparing \(X^l f=fX^l\) in this basis forces every word in its support to use only \(X\), since a word of length below \(l\) with any other letter cannot precede \(X^l\) and start with \(l\) consecutive \(X\)'s.
Using \(Y\) as well gives scalar center.

Choose \(d\) large enough for a generating list of \(T\) to fit in the positions remaining in a \(d\)-square matrix after reserving the two diagonals immediately above and below the main diagonal.
Use \(P=M_d(T)\), generated by two elements as follows.
Take a diagonal matrix with distinct complex numbers, giving its diagonal matrix units by polynomial interpolation.
For the second matrix put ones on the two reserved diagonals, the generators at separate remaining positions and zeros elsewhere.
The diagonal units isolate the adjacent matrix units and their products give all matrix units.
Isolating and moving each generator now gives \(P\).
The ideals of \(P\) are matrices over ideals of \(T\) by the matrix units, and central elements are scalar diagonal matrices over the center of \(T\).
Thus \(P\) is prime with scalar center.
Its matrix rank divided by \(d\) is faithful and normalized, hence gives stable finiteness by [C2489](Yin_C_A2489_v1.md#regularity-and-triangularity).
The diagonal inclusion \(T\to P\) gives the four products in \(P\otimes P\) and then in all higher tensor powers.
They factor \(I_2\) through one column, which excludes a normalized Sylvester rank.

### Scope

The free extension preserves the factor ranks and is faithful on the full free product.
The resulting algebra need not have **any** rank on its tensor square.
Thus passing from arbitrary faithful algebraic ranks to commuting copies requires additional hypotheses.
This does not contradict the tracial product construction for regular group ranks.
I used [C820](Yin_C_A0820_v1.md#statement) for the existing free extension and [C650](Yin_C_A0650_v1.md#statement) for the distinction between the single ring and the family of powers.
A bounded comparison search on free products of Sylvester ranks and tensor squares of stably finite algebras gave no further input for the reduced word estimate or the example.
No priority claim is intended.

## Current assessment

[Selected decision](#decision-reviewed-reduced-words)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T00:24 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact infimum on alternating words, preservation of faithfulness and the group application, and a two-generated prime stably finite algebra with every higher tensor power properly infinite. |
| argument | [Argument](#argument) | First nonpivot in a suffix computation, the uniform finite dimensional bound, embedding the two coefficient algebras freely, adjoining letters and passing to two generators. |
| dependency | [C820](Yin_C_A0820_v1.md#decision-reviewed-coproduct-ranks) | Existence of the greatest extension and the computation formula with a scalar output row, including its identification for regular complex ranks of free products of groups. |
| dependency | [C2489](Yin_C_A2489_v1.md#decision-reviewed-incompatible-coefficients) | Faithful ranks of the regular coefficient ring and the central direct factor, products witnessing proper infiniteness, and stable finiteness from a faithful rank. |
| support | [C650](Yin_C_A0650_v1.md#statement) | Rank and tensor conventions and scope of the comparison. |

### Decision reviewed-reduced-words

| Field | Value |
| --- | --- |
| date | 2026-12-30T00:27 |
| status | proved |
| reason | I accept the proof after R2465. A first dependent coordinate leaves a nonzero combination on its own letter list. The free extension retains faithfulness, while separate copies in the tensor square give the forbidden split products. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact infimum on alternating words, preservation of faithfulness and the group application, and a two-generated prime stably finite algebra with every higher tensor power properly infinite. |
| argument | [Argument](#argument) | First nonpivot in a suffix computation, the uniform finite dimensional bound, embedding the two coefficient algebras freely, adjoining letters and passing to two generators. |
| dependency | [C820](Yin_C_A0820_v1.md#decision-reviewed-coproduct-ranks) | Existence of the greatest extension and the computation formula with a scalar output row, including its identification for regular complex ranks of free products of groups. |
| dependency | [C2489](Yin_C_A2489_v1.md#decision-reviewed-incompatible-coefficients) | Faithful ranks of the regular coefficient ring and the central direct factor, products witnessing proper infiniteness, and stable finiteness from a faithful rank. |
| support | [C650](Yin_C_A0650_v1.md#statement) | Rank and tensor conventions and scope of the comparison. |
| review | [R2465](../audits/reviews/Yin_R_A2465_v1.md#finding) | Independent inspection of the computation formula, free product estimate, example and cited interfaces. |
