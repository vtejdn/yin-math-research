---
author: Yin
---

# One positive matrix in two letters per determinant budget under a fixed finite set of relators

On 1 January 2027 UTC for Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions), I combined the two fixed words of C2964 with the positive identity-augmentation test of C560.
Every exact ordinary unitary solution of just the initial relators evaluates the test matrix to the identity.
There is also a quantitative obstruction at every regularization.
The same initial relators allow the original determinant problems on their torsion-free quotients.
For uniform bounds one extra relation between a fixed word and powers of another fixed word suffices.

## Statement

### One relation and one matrix per budget

Use [the fixed finite presentation](Yin_C_A2964_v1.md#a-single-presentation)
\(V=\langle a,b\mid R_1,\ldots,R_h\rangle\) with the two words \(u_1,u_2\) of C2964.
One can fix two further words \(z,s\) in its generators so that
\[
             W_j=V/\langle\!\langle z s^{-j}\rangle\!\rangle
                                    \quad(j>0\text{ odd})
\]
are distinct as marked groups, finitely presented and torsion-free.
Every \(W_j\) contains the universal subgroup \(U\) of C413.
Let \(\mathcal K\) be the set of limits of these marked groups along strictly increasing subsequences, using convergence of every fixed word test on the generators.
They too are torsion-free quotients of \(V\).

Let \(k,c\ge1\) be integers and put
\[
             F_{k,c}=8\cdot2^{64}(k+8k^2c)^2,\qquad
             E_{k,c}=2k\log 8+80k\log(4(k+8c)).
\]
There is one integral \(2k\)-square matrix \(P_{k,c}\) of words in \(a,b\), a sum of two squares \(D^*D+E^*E\), with augmentation \(I_{2k}\) and total absolute coefficient sum at most \(F_{k,c}\).
Its words have length \(O(k^2c)\) with a constant depending only on the fixed setup.

Use the regular trace summed on matrix diagonals, nullity \(\nu\) and logarithm \(\mathcal P\) of the positive singular values omitting the kernel.
For any torsion-free group \(G\) and integral \(k\)-square \(T\) over \(G\) with total absolute coefficient sum at most \(c\), there is a \(W\in\mathcal K\) such that at its two given generators
\[
 \begin{split}
       \nu_W(P_{k,c})&=\nu_G(T),\\
       2\mathcal P_G(T)-E_{k,c}
               &\le\mathcal P_W(P_{k,c})\le2\mathcal P_G(T)+E_{k,c}.
 \end{split}                                                         \tag{1}
\]
A bounded regular inverse exists on one side if and only if it exists on the other.
If \(G\) is finitely presented, (1) with the same nullity and inverse conclusions also holds on infinitely many of the \(W_j\), with the original group embedded.
For arbitrary \(G\) one can retain at least its input support subgroup in the realization on \(W\).

### Finite matrix evaluations

For every ordinary unitary pair \(A,B\) of size \(d\) and \(\delta>0\), let \(s_i\) be the singular values of \(P_{k,c}(A,B)\).
For a constant \(C_{k,c}<\infty\),
\[
     \frac1d\sum_{i=1}^{2kd}
           \left|\log\frac{\sqrt{\delta^2+s_i^2}}
                                 {\sqrt{\delta^2+1}}\right|
       \le C_{k,c}\sum_j\frac1d\operatorname{Tr}
                \log\left(I+\frac{|R_j(A,B)-I|}{\delta}\right).      \tag{2}
\]
Only the same fixed relators occur on the right, with no additional relations of \(W\).
An exact pair gives \(P_{k,c}(A,B)=I_{2kd}\).
Likewise on arbitrary invertible pairs over any field of fixed characteristic, the normalized rank of \(P_{k,c}(A,B)-I_{2kd}\) is bounded by a constant times the sum of the normalized ranks of \(R_j(A,B)-I\).
Use \(d\) as divisor on both sides and evaluate inverse letters by inverses also in the definition of the formal squares.
The rank constant may depend on \(k,c\) and the characteristic.

### Restrictions for the two questions

Individual finiteness on arbitrary torsion-free groups is equivalent to individual finiteness of these matrices over the groups in \(\mathcal K\).
Individual finiteness on finitely presented torsion-free groups is equivalent to individual finiteness of these matrices on the sequence \(W_j\).
In either case it suffices to test just the injective evaluations.

For the uniform question on **all** torsion-free groups, one can restrict to the injective evaluations on the sequence \(W_j\).
Even a bound valid for all sufficiently large positive odd \(j\) among the injective evaluations at each budget suffices.
Alternatively one can restrict to injective evaluations at pairs in \(V\) itself satisfying the fixed relators.
In both versions a lower bound \(-D(k,c)\) on these tests for every \(k,c\), with \(D\) finite and nonnegative, gives for the original inputs at size at most \(k\) and budget at most \(c\)
\[
                 \mathcal P_G(T)\ge
                      -\frac12\max_{1\le j\le k}
                                     (D(j,c)+E_{j,c}).               \tag{3}
\]
Conversely use the original bound at size \(2k\) and budget \(F_{k,c}\).

### Varying just one power inside the original group

There is also a fixed three-letter version \(\widehat P_{k,c}(a,b;Z)\) of the same size, length and coefficient bounds, with the same sum of squares form.
It satisfies
\[
           \widehat P_{k,c}(a,b;z(a,b))=P_{k,c}(a,b),\qquad
           \widehat P_{k,c}(1,1;Z)=I_{2k}
\]
as free expressions.
Both finite matrix comparisons above apply to this version with **arbitrary** unitary \(Z\), respectively arbitrary invertible \(Z\) in the rank comparison, with no \(Z\) on the right or in the constants.
Take \(a,b\) to be the original generators of \(V\).
The full regular laws of
\[
             \widehat P_{k,c}(a,b;s^j)\quad\text{on }V,\qquad
             P_{k,c}(a,b)\quad\text{on }W_j
\]
agree for every positive odd \(j\).
Consequently the uniform and finitely presented tests on the sequence can both use just these powers **in one group**.
For this sequence even the finite matrix bounds with only \(A,B\) as inputs are independent of \(j\), by substituting \(s(A,B)^j\) for \(Z\).
They supply no regular lower bound in (1).

## Argument

### Making the sequence of quotients

Use the [two free lists in C2964 (4)](Yin_C_A2964_v1.md#two-generators-with-a-fixed-input-pair).
To avoid ambiguity, use \(h_*\) for the element called \(h\) there, and \(P_*\) for its vertex factor \(P\).
Inside the embedded \(U\le P_*\) take \(b_0,s\) for the elements \(b,s\) of [C413](Yin_C_A0413_v1.md#two-elements-of-a-finitely-presented-group).
The element \(s\) has infinite order since the even-indexed conjugates of \(b_0\) generate freely.
Take
\[
                            z=g_1 h_* = u_1(a,b)h_* .
\]
Thus \(z\) is the penultimate label \(d_{m-1}\) in C2964 (4).
All three elements \(b_0,s,z\) are fixed words in \(a,b\).

Add the relation \(z=s^j\).
In the first vertex this eliminates the free generator \(g_1\) by setting \(g_1=s^j h_*^{-1}\).
The remaining vertex is the free product of \(P_*\) and the two cyclic factors generated by \(g_2,a\).
The affected loop now has label \(s^j\) in the part before adjoining \(a\).
It still has infinite order.
The proof of freeness of the two lists in C2964 uses only the distinct residues of the loops and infinite order of their labels, without any requirement that those labels be distinct.
It therefore applies to the two lists after substitution.
The amalgam still embeds its vertex groups and is torsion-free by the same normal form and tree argument.
This amalgam presentation is precisely the quotient by the single new relation, since the free generator was eliminated in the full vertex and edge presentation.
In particular \(s\) keeps its infinite order.
Hence no two of the displayed relations with different \(j\) hold on the same marked pair in this sequence.

Let \(w_1,w_2\) be the words of C413 (6).
Use in all the groups the two fixed words
\[
                   v_i=w_i(b_0,z^{-1}b_0z),\qquad i=1,2.
\]
At \(W_j\) these give exactly C413's marked pair at distance \(j\), since \(U\) embeds.
They generate every recursively presentable torsion-free two-marked group infinitely often, with its given marks.

For any torsion-free two-marked group \(Q\), choose increasing odd \(j\) along which this pair converges to the given marking by the density and repetitions in C413.
Pass to a further subsequence where all word tests of the ambient pair in \(W_j\) converge, by diagonal extraction.
The limiting kernel is normal, contains the relators of \(V\) and is closed under taking positive roots by torsion-freeness at every stage.
It defines a group of \(\mathcal K\) containing the marked \(Q\) at \(v_1,v_2\), since every test on those two words is a test on the ambient pair.
This also proves the stated properties of every limit in \(\mathcal K\).

We will place an arbitrary finite generating list \(q_1,\ldots,q_n\) of a torsion-free group into those two marks.
Use [C1394's two-generator embedding](Yin_C_A1394_v1.md#pairs-of-generators-with-a-shared-center) for trivial central subgroup, equivalently [C413 (6)](Yin_C_A0413_v1.md#recursive-torsion-free-quotients-and-two-fixed-words) with every index up to \(n\).
The words
\[
           w_i(x,y)=y^{-1}a_0^{-i}x a_0^i y\, x^{-i}a_0^{-1}x^i,
                \qquad a_0=y^{-1}xy,\qquad 1\le i\le n ,
\]
give the respective \(q_i\) in an embedded copy, keeping torsion-freeness and finite presentation when given.
Repeated and trivial marked elements are allowed by the projection to the two free generators in that construction.
Thus use \(w_i(v_1,v_2)\) for these marks, at word length \(O(i+1)\) independent of any marks at later indices.
Extra generators can always be placed last.

### Encoding all inputs by one list of occurrences

Restrict \(G\) to the support of \(T\) if necessary, taking the subgroup generated by that finite set.
Keep the whole group when it is finitely presented.
Adjoin two independent direct factors.
The first is free on \(l_1,l_2\) and supplies
\[
                        \Lambda=4-l_1-l_1^{-1}-l_2-l_2^{-1}.
\]
The second is the torsion-free triangle lift \(\Gamma\) on two generators of [C560](Yin_C_A0560_v1.md#a-relator-matrix-with-unimodular-augmentation).

For the matrix \(A=T\Lambda\) use the signed positions of [C2955](Yin_C_A2955_v1.md#fixing-the-signed-positions).
At each matrix entry take \(c\) groups of four positive and four negative occurrences with separate formal labels.
For a positive term \(x\) fill the positives by \(x\) and the negatives by the four products of \(x\) with the free letters and inverses, swapping lists for a negative term.
Fill empty groups by canceling pairs.
The formal coefficient sum is at most \(8k^2c\), the actual one at most \(8c\).
By the direct product law and the bounds of C2955 the original singular values are multiplied in distribution by an independent variable in \([1/2,8]\) with nonnegative log integral.
Consequently
\[
              \nu(A)=\nu(T),\qquad
       \mathcal P(T)\le\mathcal P(A)\le\mathcal P(T)+k\log 8 ,
\]
and bounded invertibility is equivalent.

Take \(S\) from C560 (2) on the last two generators.
Use [C560 (4)](Yin_C_A0560_v1.md#the-reducing-summands) at \(t=2\), writing
\[
       D=A\otimes(I_2-S)+I_k\otimes S,\qquad
       E=I_k\otimes S(I_2-S),\qquad
       P_{k,c}=D^*D+E^*E.                                           \tag{4}
\]
As a free expression put the occurrence label first in each product in \(D\).
The entries in \(S=W^*W\) are the fixed words in the two triangle generators given there, with \(\|W\|_1\le170\) even before imposing the triangle relations by the two row counts of C560.
Thus \(\|S\|_1\le2^{16}\) and its augmentation is \(I_2\).
This gives identity augmentation and positivity in all unitary evaluations before any quotient.
The coefficient count of C560 (4) uses only these coefficient bounds and gives \(F_{k,c}\) on the formal expression.
Indeed with \(L=k+8k^2c\) the two squares have combined count at most \(4L^2 2^{32}+4k\,2^{64}\).

For fixed words in the two letters replace the \(8k^2c\) formal labels and then the two triangle generators by the corresponding \(w_i(v_1,v_2)\).
This keeps the count bound and gives length \(O(k^2c)\).
For a given input, use the actual labels and triangle generators in exactly that order in the generating list of the product group.
Include any additional necessary generators afterwards.
The two-generator construction and then the pair \(v_1,v_2\) in a group of \(\mathcal K\) realize the specified positions simultaneously.
For finitely presented input, the product and its two-generator enlargement are finitely presented.
The required pair therefore already occurs infinitely often on the sequence \(W_j\).
On these realizations (4) has the actual direct product meaning, with all regular spectral data preserved by subgroup inclusion.
Now C560 (1) at \(t=2\) and \(L=k+\|A\|_1\le k+8c\) gives (1).
The reducing summand carrying the full singular law of \(A^*A\) supplies necessity of bounded invertibility of \(A\), and C560 gives sufficiency.

### A free letter for conjugation

Construct \(\widehat P_{k,c}\) by writing \(w_i(b_0,Z^{-1}b_0Z)\) in place of \(v_i\) throughout.
Here the substitution is made before free reduction and it leaves all the length and coefficient estimates valid.
Substituting \(z(a,b)\) recovers the original formal matrix.
Setting \(a=b=1\) sends \(b_0\) and its conjugate to the identity for every \(Z\), giving the second stated identity.
In \(W_j\) all entries of the original matrix therefore come from \(U\), since \(z=s^j\) and \(b_0,s\) belong to \(U\).
They are the very same entries over \(U\) as those in the matrix on \(V\) with \(Z=s^j\).
The two embeddings of \(U\) preserve the full regular law by right-coset decomposition.

### Ordinary matrices

Apply [C2963 (4)](Yin_C_A2963_v1.md#word-matrices) to \(\widehat P_{k,c}\) and \(I_{2k}\) on \(V*\langle Z\rangle\), where \(Z\) generates a free cyclic factor and the only presentation relators are \(R_j(a,b)\).
The subgroup \(V\) has trivial abelianization and is killed by all tracial matrix ultraproduct representations by [C2964](Yin_C_A2964_v1.md#a-single-presentation) and restriction.
Killing it makes the matrices agree.
This gives (2) with the free letter allowed, hence also the original assertion by substitution.
For exact unitary solutions \(A=B=I\) by C2964, giving the asserted identity as a matrix.
Over any field of fixed characteristic, expand each entry of the difference from the augmentation into integer multiples of differences of a word and its specialization at \(A=B=I\) leaving \(Z\) fixed.
Each costs at most its length times \(r(A-I)+r(B-I)\) in normalized rank, by telescoping, with no change under inversion.
Adding these estimates over entries and using C2964 (2) proves the stated comparison over fields.

### Passing the quantifiers

With all evaluations allowed, (1) gives both individual implications from the restricted tests to the original questions.
The reverse implications hold by inclusion.
For the injective versions, take the normal subgroup order one in [C1397, parts 1 and 2](Yin_C_A1397_v1.md#statement).
Every injective integral Gram input in that reduction has zero nullity, so its realization by (1) is one of the injective tests.
Thus the individual restricted assertion implies finiteness for those Gram inputs and hence for all the original inputs.
The finitely presented assertion uses only the realizations on the sequence itself.

For the uniform question, take an injective \(T\) over the single universal group \(U\).
At its budget the infinitely many realizations on \(W_j\) are injective, so an eventual lower bound gives
\[
                        2\mathcal P_U(T)\ge-D(k,c)-E_{k,c}
\]
by the upper estimate of (1).
The same deduction works with the second restriction to pairs in \(V\), since each \(W_j\) embeds in \(V\) by finite presentability and torsion-freeness.
The images of its two generators satisfy the relators of \(V\) and preserve the regular law of the test.
In fact one can fix these embeddings once for the whole sequence and use only these pairs in \(V\), independently of the budget.

We first deduce the integer rank property **only for finitely presented torsion-free groups**, which is exactly the scope of [A0004](../tasks/Yin_T_A0004_v1.md#original-question), by rank plus nullity.
If that assertion fails, [C1396](Yin_C_A1396_v1.md#statement) at normal subgroup order one gives an injective integral Gram matrix with logarithm \(-\infty\) on a finitely presented torsion-free group.
This group embeds in \(U\), preserving injectivity and the logarithm, contrary to the preceding estimate at that witness's finite size and budget.

Now apply [C1397 (2)](Yin_C_A1397_v1.md#no-size-loss-for-the-torsion-free-uniform-question).
Finite marked patterns and upper semicontinuity transfer the infimum over arbitrary torsion-free groups at size at most \(k\) and coefficient sum at most \(c\) to all inputs with these constraints on \(U\).
Selecting an injective submatrix of the same rank then uses integer ranks only on \(U\) itself, which is finitely presented.
The rank-zero value is covered by the scalar identity.
The resulting infimum is therefore the infimum over injective matrices on \(U\) at the same bounds, without requiring that any infimum be attained.
Taking the maximum over sizes gives (3).
Conversely, evaluation in any of the stated groups can only decrease the formal coefficient sum, so an original bound gives the indicated restricted bounds with the displayed budget change.

## Current assessment

[Selected decision](#decision-reviewed-power-tests)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-01T21:54 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | One positive identity-augmentation matrix per budget, one additional relation per marked quotient, ordinary matrix comparisons uniform in the conjugating input and the separate determinant quantifiers. |
| argument | [Argument](#argument) | Eliminating a free vertex generator, placing a list at a pair of conjugates, using the free tree and the triangle lift, adjoining a free factor for the matrix comparisons and distinguishing attained witnesses from infima. |
| dependency | [C2964](Yin_C_A2964_v1.md#decision-reviewed-universal-matrix-tests) | The finite presentation, free lists, vertex subgroups, rank bounds and tracial matrix ultraproduct obstruction. |
| dependency | [C413](Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | The universal subgroup, conjugate pair and dense sequence with repetitions. |
| dependency | [C1394](Yin_C_A1394_v1.md#decision-reviewed-shared-center) | Single two-generator HNN extension for a finite generating list, with trivial designated central subgroup. |
| dependency | [C2955](Yin_C_A2955_v1.md#decision-reviewed-tree-extension) | The fixed signed positions and free Laplacian determinant estimate. |
| dependency | [C560](Yin_C_A0560_v1.md#decision-reviewed-identity-augmentation) | Positive sum of squares, nullity, reducing summands, coefficients, inverse and additive logarithmic bounds for the triangle lift at two. |
| dependency | [C2963](Yin_C_A2963_v1.md#decision-reviewed-all-scales) | Shifted singular list estimate for word matrices on a finite presentation with a specified subgroup. |
| dependency | [C1397](Yin_C_A1397_v1.md#decision-reviewed-injective-reduction) | Injective reduction in the two individual classes and the full uniform infimum comparison. |
| dependency | [C1396](Yin_C_A1396_v1.md#decision-reviewed-endpoint-circuits) | The attained divergent witness from failure of integer ranks for finitely presented torsion-free groups, at normal subgroup order one. |
| support | [A0004](../tasks/Yin_T_A0004_v1.md#original-question) | Scope of the rank condition in C1397 (2). |
| support | [C2965 v1](Yin_C_A2965_v1.md#decision-rank-scope-gap) | Previous version with the overstatement in the final quantifier argument and its review. |

### Decision reviewed-power-tests

| Field | Value |
| --- | --- |
| date | 2027-01-01T22:00 |
| status | proved |
| reason | The revised proof invokes the existence of a single divergent witness under rank failure only for finitely presented torsion-free groups. The infimum comparison then applies to all groups in the torsion-free class. R2956 checks this scope, both fixed words and the uniform comparisons before specialization of the free letter. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | One positive identity-augmentation matrix per budget, one additional relation per marked quotient, ordinary matrix comparisons uniform in the conjugating input and the separate determinant quantifiers. |
| argument | [Argument](#argument) | Eliminating a free vertex generator, placing a list at a pair of conjugates, using the free tree and the triangle lift, adjoining a free factor for the matrix comparisons and distinguishing attained witnesses from infima. |
| dependency | [C2964](Yin_C_A2964_v1.md#decision-reviewed-universal-matrix-tests) | The finite presentation, free lists, vertex subgroups, rank bounds and tracial matrix ultraproduct obstruction. |
| dependency | [C413](Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | The universal subgroup, conjugate pair and dense sequence with repetitions. |
| dependency | [C1394](Yin_C_A1394_v1.md#decision-reviewed-shared-center) | Single two-generator HNN extension for a finite generating list, with trivial designated central subgroup. |
| dependency | [C2955](Yin_C_A2955_v1.md#decision-reviewed-tree-extension) | The fixed signed positions and free Laplacian determinant estimate. |
| dependency | [C560](Yin_C_A0560_v1.md#decision-reviewed-identity-augmentation) | Positive sum of squares, nullity, reducing summands, coefficients, inverse and additive logarithmic bounds for the triangle lift at two. |
| dependency | [C2963](Yin_C_A2963_v1.md#decision-reviewed-all-scales) | Shifted singular list estimate for word matrices on a finite presentation with a specified subgroup. |
| dependency | [C1397](Yin_C_A1397_v1.md#decision-reviewed-injective-reduction) | Injective reduction in the two individual classes and the full uniform infimum comparison. |
| dependency | [C1396](Yin_C_A1396_v1.md#decision-reviewed-endpoint-circuits) | The attained divergent witness from failure of integer ranks for finitely presented torsion-free groups, at normal subgroup order one. |
| support | [A0004](../tasks/Yin_T_A0004_v1.md#original-question) | Scope of the rank condition in C1397 (2). |
| support | [C2965 v1](Yin_C_A2965_v1.md#decision-rank-scope-gap) | Previous version with the overstatement in the final quantifier argument and its review. |
| review | [R2956](../audits/reviews/Yin_R_A2956_v1.md#finding) | Independent review of the entire revised statement and argument, including the corrected use of C1396 and C1397 against the precise A0004 and A0006 contracts. |
