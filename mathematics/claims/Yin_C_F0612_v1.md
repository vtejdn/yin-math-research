---
author: Yin
---

# A finite test for the smallest nullity at odd sizes

A [last-site rank witness](Yin_C_F0607_v1.md#statement) for an affine pencil need not be sought over unbounded sizes.
The ordered support restrictions permit a finite test even when the real and imaginary parts of the entries are dependent.
The test concerns algebraic substitutions in the specified real spaces, as needed for the [rational denominator problem](../tasks/Yin_T_F0012_v4.md#axis-b-operators).

<a id="statement"></a>
## Size bounds including the last site

Use a fixed nonshrunk pencil \(P=P_0+\sum_jP_j X_j\) of order \(p\) and the admissible Hermitian substitutions of the last-site result.
In particular the upper entries vary independently over their real spans, with reflection below, and the allowed diagonals are either real or fixed at zero per color.
Let \(k\) be the minimum nullity over all positive odd sizes and these substitutions.
Fix any positive even size \(a\) at which some admissible \(T\) with all diagonals zero gives an invertible \(P(T)\).
Such sizes exist by [the fixed-law affine theorem](Yin_C_F0385_v17.md#statement) with all diagonals set to zero.
Use
\[
             d=4p^2,\qquad b=a(2da+1),\qquad B=1+2p^2 b .
\]

The minimum \(k\) is attained at a size at most \(B\), with the last site having all diagonals zero and the preceding even principal matrix invertible.
Here an empty old matrix is allowed.
Consequently \(k\) is given by finite real polynomial tests.
It can also be attained with a nonempty even prefix at size at most \(B+a\), and at all sufficiently large odd sizes with a regular even prefix and zero last diagonal.
Neither the minimum nor this assertion changes if the real-axis colors with zero diagonal law are also allowed arbitrary real diagonals in the substitutions.

More precisely let \(\mathcal E_b\) be the real span of all increments \(S-P_0\) in (1) of the last-site result, with last diagonal zero and arbitrary regular admissible prefixes of positive even sizes at most \(b\).
Use the full real coordinate spaces of the new edges.
Then
\[
                     p-k=\max_{X\in\mathcal E_b}\operatorname{rank}(P_0+X).
                                                                         \tag{1}
\]
These algebraic substitutions need not be near any point of the probabilistic supports.

<a id="argument"></a>
## Schur complements at odd sizes

Use the real span \(\mathcal E\) when the prefix can have any positive even size.
All star coordinates at an algebraic substitution range freely in their allowed spaces, so the scalar normalization can be absorbed in them.
The attainable increments are closed under addition by taking the direct sum of the two regular old matrices and concatenating their stars.
They are closed under multiplication by nonnegative scalars by multiplying a star by a real square root.
They therefore include the positive cone of any basis of \(\mathcal E\) taken from the list of attainable increments.
This cone has nonempty relative interior in \(\mathcal E\), including the case \(\mathcal E=0\).
A nonzero minor polynomial on \(P_0+\mathcal E\) cannot vanish on that whole cone.

On a regular prefix the full nullity is \(p-\operatorname{rank}S\) by elimination.
Conversely choose an odd tuple of nullity \(k\), which exists by well-ordering.
Append a large regular even direct summand with all diagonals zero.
This preserves the nullity and makes the last diagonal zero.
At every sufficiently large resulting size an even prefix is regular somewhere on the same admissible space with last diagonal zero, by the even-size result.
Nonvanishing of the prefix determinant and of a full minor giving nullity at most \(k\) are polynomial open conditions there.
Their product is nonzero somewhere, since these are nonzero polynomials on the same real coordinate space.
This proves attainability with the last-site condition for all sufficiently large odd sizes, and proves (1) with \(\mathcal E\) for now.

<a id="pairing"></a>
## Detecting a linear functional by a chain of copies

We prove \(\mathcal E=\mathcal E_b\).
Take a real linear functional \(\theta\) on the real space of complex \(p\)-square matrices vanishing on \(\mathcal E_b\).
By polarization of the star variables this says that for every pair of exterior directions \(j,l\) all entries of the [paired matrix](Yin_C_F0607_v1.md#symbols)
\[
      f(W)_{uv}=\theta\big(\bar\gamma_j\gamma_l P_j G_{uv}P_l+
                                \bar\gamma_l\gamma_j P_l G_{vu}P_j\big),
                        \qquad G=P(W)^{-1}                             \tag{2}
\]
vanish on those prefixes.
A repeated star coordinate just gives twice its quadratic coefficient up to the common factor.
We will show that each such \(f\) vanishes at every admissible regular substitution.

Use the [two formal families](Yin_C_F0607_v1.md#gsymbols).
Represent \(f\) by \(c\mathcal M^{-1}u\) using \(p\) copies of each of the four symbols, of total channel order \(d\), **before** adding any polynomial summands or making any row reduction.
Here \(u\) is a fixed channel column, with \(c\) the corresponding observation row.
The two families share the real and the zero-diagonal imaginary-axis letters, with signs absorbed in the second family.
They use private letters \(X_j,Y_j\) in the oblique and plane colors.
For a purely imaginary upper color with a real variable diagonal use \(X_j=W_j,\ Y_j=-\bar W_j\), also absorbing the minus sign.
Call these last colors marked colors and specialize by identifying \(Y_j=X_j\) there only.
On real-axis colors the shared letter applies whether or not a real diagonal is allowed.

Write \(A\) for the specialized affine system, \(A_j\) for each of its distinct noise coefficients and \(R=A(T)^{-1}\), using the chosen zero-diagonal tuple and its actual reflected letters.
All four original symbols are regular there.
For a letter \(j\) and a site matrix unit \(E_{rs}\) of size \(a\), put \(L=A_j\otimes E_{rs}\), calling these matrices the letters of the expansion.
Use \(c_a=c\otimes I_a,\ u_a=u\otimes I_a\).
We claim
\[
                 c_a R L_1 R \cdots L_e R u_a=0
                                   \qquad(0\le e\le 2da).             \tag{3}
\]
For \(e=0\) this means \(c_a R u_a=0\).
Use \(e+1\) copies of \(T\), with one independent real link variable between consecutive copies along the path.
The link for \(E_{rs}\) goes from row site \(r\) of one copy to column site \(s\) of the next, with the reverse block fixed by Hermitian reflection.
Each chosen orientation of these links can be realized by ordering the copies since a path with prescribed edge orientations has no directed cycle.
Internal orders are unchanged.
All matrices near the direct sum have regular denominators, and the total size is even and at most \(b\).

Read the mixed coefficient of all link variables in the observation from the first to the last path copy.
There is just one possible walk using all of them once, in path order.
In the specialization an axial direction gives a nonzero phase times its single noise coefficient.
For an oblique color the two orientations give coefficient pairs \((\gamma_j,\bar\gamma_j)\) and \((\bar\gamma_j,\gamma_j)\) with determinant \(\gamma_j^2-\bar\gamma_j^2\ne0\).
For a plane the two upper directions give \((1,1)\) and \((\mathrm i,-\mathrm i)\).
Thus their complex span gives the individual private directions.
Taking combinations separately at every link, the vanishing mixed coefficient gives (3) after removing \((-1)^e\).
All combinations here are made after writing (2) as the four-symbol expression, so no complex linearity of \(\theta\) is required.

<a id="mark"></a>
## A diagonal insertion at one vertex

For a marked color \(j\), write \(A_{X_j},A_{Y_j}\) for the two separate coefficients before specialization.
Their sum is the specialized coefficient.
Their difference \(D_j=A_{X_j}-A_{Y_j}\) multiplies the actual real diagonal increment at a site.
For any \(e_1,e_2\ge0\), \(e_1+e_2\le2da\), insert one such diagonal increment at site \(r\) of path copy \(e_1+1\) along a chain of \(e_1+e_2+1\) copies.
Read the mixed coefficient once more, with the extra variable also used once.
The walk must use the diagonal in the indicated copy, so we obtain
\[
 c_a R L_1R\cdots L_{e_1}R
       (D_j\otimes E_{rr})
       R L'_1R\cdots L'_{e_2}R u_a=0 .                                \tag{4}
\]
An empty left or right list gives \(c_aR\) or \(Ru_a\) respectively.
The link variables still supply all specialized letters independently before taking complex combinations.
The diagonal increment at this step is in the old prefix, where the marked color allows one.

Let \(\mathscr W\) be the complex span of the rows of all left factors in (4) and \(\mathscr V\) the complex span of the columns of all right factors, now allowing lists of arbitrary length.
Both spaces are generated by lists of length at most \(da\).
Indeed the row spaces generated up to a given length increase by closing under right multiplication by \(L R\) for the next length.
Equality at one step implies stability, and the ambient dimension is \(da\).
Use left multiplication by \(R L\) for the columns.
Thus (3) holds for all lengths, and (4) says precisely that every \(D_j\otimes E_{rr}\) pairs these two spaces to zero.

For completeness the spaces have the forms
\[
            \mathscr W=W_0\otimes\mathbb C^{1\times a},
                  \qquad \mathscr V=V_0\otimes\mathbb C^a .           \tag{5}
\]
Use the [last-letter calculation](Yin_C_F0607_v1.md#independence) without minimality.
If \(W_0\) is the span of channel slices of the rows in \(\mathscr W\), the recurrence gives
\[
      \mathscr W A(T)=
              \left(\mathbb C c+\sum_j W_0 A_j\right)
                              \otimes\mathbb C^{1\times a}.
\]
In fact the constant term gives all rows of \(c_a\), and the matrix units place any slice multiplied by \(A_j\) in any site.
Denote the row space in parentheses by \(U_0\).
Subtracting the noise part gives \(W_0 A_0\subseteq U_0\) also for the drift \(A_0\).
Hence \(A(T)\) maps \(W_0\otimes\mathbb C^{1\times a}\) on the right into \(U_0\otimes\mathbb C^{1\times a}\).
Its invertibility gives \(\dim W_0\le\dim U_0\).
Since \(\mathscr W\subseteq W_0\otimes\mathbb C^{1\times a}\) and \(\dim\mathscr W=a\dim U_0\), equality proves the first assertion.
Transposing the entire recurrence, including the matrix units which range over all pairs, proves the second with the column \(u\) in place of the row \(c\).
By (5), vanishing in (4) for a diagonal matrix unit forces \(W_0 D_j V_0=0\).
It thus holds with **arbitrary** \(E_{rs}\) at that position, regardless of the two neighboring increments.

<a id="formal"></a>
## Removing the specialization

At the common matrix base \(T\), expand with independent noncommuting increments in each letter and each site matrix unit of size \(a\).
The specialized series of the observation is zero by (3), including its constant term.
For each marked color the series with a specified occurrence of a marked increment using \(D_j\) is zero by (4) and (5).
Replacing that coefficient by \(A_{X_j}+A_{Y_j}\) also gives zero by (3).
Taking half the difference shows that the term with \(A_{Y_j}\) at that specified position vanishes, with all the other letters specialized.

The original direct sum separates the two families throughout the inverse expansion.
A term containing the marked \(Y_j\) therefore sees only the second family, and other specialized coefficients there are exactly their second-family coefficients.
It follows that every word of the second-family expansion containing any such marked letter has zero coefficient by testing one occurrence.
The second-family series is unchanged by identifying or separating the marked letters.
The first family uses \(X\) throughout.
The zero specialized sum consequently gives a zero series on the entire original alphabet.

This implies vanishing at all regular finite formal substitutions.
At each amplification, put matrices of that new size into the increments.
The series gives zero near zero, and clearing scalar determinants gives a polynomial identity, valid also at every regular evaluation of the increments.
In particular one may take for each letter the increments making its total matrix \(I_a\otimes X\) for any desired substitution \(X\) of that letter, by subtracting the base blocks.
This gives repeated copies of the desired rational observation, hence zero.
Thus (2) vanishes on all admissible regular prefixes.
The argument used no variation of real-axis diagonals and proves the same vanishing even when these are all allowed to vary.

Every real linear functional killing \(\mathcal E_b\) therefore kills \(\mathcal E\), also for the potentially enlarged real-axis diagonal space.
This proves the equality and the assertion about the two diagonal conventions.
Choose a basis of the span from at most \(2p^2\) attainable increments at sizes at most \(b\).
The positive cone argument now attains the maximum in (1) with a prefix of total size at most \(2p^2 b\).
For a zero span use the empty prefix and the zero increment.
Prepending a disconnected copy of \(T\) if needed supplies a nonempty prefix.
One can find \(a\) by testing the even zero-diagonal determinant polynomials successively until a nonzero polynomial is reached.
At sizes through \(B\), nonvanishing of a minor on the admissible real spaces is a finite coefficient test in the defining directions and the fixed pencil.
This proves the stated finite test for \(k\).

## Current assessment

[Selected decision](#decision-odd-reviewed)

## Assessment history

### Decision odd-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T13:42 |
| status | open |
| reason | The asserted bound uses a regular matrix base, one diagonal insertion, and a real span of attainable Schur increments. Independent verification is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Odd minimum](#statement) | Finite real test, explicit bound given a regular even base, last-site witness and invariance for the additional real diagonals. |
| argument | [Cone](#argument) | Whole proof starting from addition of Schur increments and the two polynomial open conditions. |
| support | [Ordered copies](#pairing) | Four symbols, directional independence and realization of the ordered chains. |
| support | [One diagonal](#mark) | One inserted real diagonal, length bounds, both amplified spaces and arbitrary matrix units. |
| support | [All letters](#formal) | Removing the specialization, regular finite substitutions and the dimension cost of a basis. |
| dependency | [last-site rank witness](Yin_C_F0607_v1.md#statement) | Admissible substitutions and the rank witness setting. |
| support | [rational denominator problem](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Motivation concerning exact denominators at odd sizes. |
| dependency | [the fixed-law affine theorem](Yin_C_F0385_v17.md#statement) | Existence of even regular zero-diagonal substitutions. |
| dependency | [paired matrix](Yin_C_F0607_v1.md#symbols) | Pairing convention and polarization on actual samples. |
| dependency | [two formal families](Yin_C_F0607_v1.md#gsymbols) | Formal alphabets, ordered links and unreduced four-symbol representation. |
| dependency | [last-letter calculation](Yin_C_F0607_v1.md#independence) | Matrix recurrence without minimality and substitution at a regular matrix base. |

### Decision odd-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T13:51 |
| status | proved |
| reason | The independent review verifies the ordering of each path, the repeated marked letters and the two amplified spans. The positive orthant argument recovers the maximum rank on the span and gives a witness of the stated size. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Odd minimum](#statement) | Finite real test, explicit bound given a regular even base, last-site witness and invariance for the additional real diagonals. |
| argument | [Cone](#argument) | Whole proof starting from addition of Schur increments and the two polynomial open conditions. |
| support | [Ordered copies](#pairing) | Four symbols, directional independence and realization of the ordered chains. |
| support | [One diagonal](#mark) | One inserted real diagonal, length bounds, both amplified spaces and arbitrary matrix units. |
| support | [All letters](#formal) | Removing the specialization, regular finite substitutions and the dimension cost of a basis. |
| dependency | [last-site rank witness](Yin_C_F0607_v1.md#statement) | Admissible substitutions and the rank witness setting. |
| support | [rational denominator problem](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Motivation concerning exact denominators at odd sizes. |
| dependency | [the fixed-law affine theorem](Yin_C_F0385_v17.md#statement) | Existence of even regular zero-diagonal substitutions. |
| dependency | [paired matrix](Yin_C_F0607_v1.md#symbols) | Pairing convention and polarization on actual samples. |
| dependency | [two formal families](Yin_C_F0607_v1.md#gsymbols) | Formal alphabets, ordered links and unreduced four-symbol representation. |
| dependency | [last-letter calculation](Yin_C_F0607_v1.md#independence) | Matrix recurrence without minimality and substitution at a regular matrix base. |
| review | [Independent review](../audits/reviews/Yin_R_F0614_v1.md#finding) | Independent review of the finite algebraic test for the smallest odd nullity. |
