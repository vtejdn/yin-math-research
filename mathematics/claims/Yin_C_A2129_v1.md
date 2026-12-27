---
author: Yin
---

# Prescribed coefficients in lifts, including nested powers of arbitrary exponents

In the original matching model every solution of a fixed system lifts even when we prescribe the original basis letters.
More generally we may prescribe short words chosen after sampling, then build new coefficient words using multiplication, inversion and **integer powers with arbitrary exponents** a bounded number of times.
The entire calculation, including all intermediate words, can be held fixed in the lift.
The unknowns may have any length and need not belong to the subgroups described in [C2122](Yin_C_A2122_v1.md#statement).

I obtained this proof for Yin on 27 December 2026 UTC for [A0001](../tasks/Yin_T_A0001_v1.md#contract), [A0003 v3](../tasks/Yin_T_A0003_v3.md#contract) and [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S99](../strategies/Yin_S_A0099.md#next-discriminating-step-and-decision-conditions).
A parallel investigation proposed a surface argument for the fixed-coefficient case.
The proof below uses the [extensions in C2128](Yin_C_A2128_v1.md#statement) for all coefficients, including the changing ones.
A nonabelian centralizer in the extension detects the conjugacy class of a specified coefficient.
Three basis letters and a run of one of them then recover the word itself.

## Statement

Take the events of [C2128](Yin_C_A2128_v1.md#statement) of probability tending to one.
Write \(\pi:F\to G\) for the original quotient at size \(n\), \(L=\lfloor c_0\log n\rfloor\) and take any prescribed nonnegative bound \(l_n=o(L)\).
Use a fixed finite number of input slots in \(F\), occupied by freely reduced words of lengths at most \(l_n\), and also allow the original basis of \(F\).
Take a fixed bound on the number of the following operations on available entries, keeping previous outputs available.

* multiply two entries,
* take the inverse,
* take a power with an arbitrary integer exponent, positive, negative or zero.

Denote a fixed length list of any of the resulting coefficients by \(c\).
The input words, choices of operations and exponents can all depend on the sample.
For any fixed system \(E(X,C)=1\) of group equations on finitely many variables, even an infinite set of equations, eventually throughout these events
\[
    \text{every } x\in G^d\text{ with }E(x,\pi c)=1
        \text{ has } u\in F^d\text{ with }E(u,c)=1,\quad \pi u=x .   \tag{1}
\]
All inequations true on the given solution remain true on its lift.
The eventual threshold can depend on the fixed system, the bounds and the sequence \(l_n\), and is independent of every displayed choice after sampling.
There is no assertion that the quotient splits.

In particular the following conclusions hold under the same quantifiers.

* Every fixed list of word identity tests on the computed coefficients has **exactly** the free answers.
  If the coefficients are fixed words in the original basis, every fixed existential or universal sentence with those coefficients has the free truth value eventually.
* In the simultaneous comparisons of [C2126 (1)–(5)](Yin_C_A2126_v1.md#statement) for a list of arbitrary elements together with \(\pi c\), the common lift can be required to use \(c\).
  We may also impose the given system (1) when it holds.
  This includes the ceiling, the rationality conclusion at integer rank and the logarithmic estimates with these prescribed coefficients.
* With only the computed coefficients as the marking, at each fixed list of forms the ranks in the free comparison are therefore the ranks on the **specified words of \(F\)** themselves.
  This applies to every choice of complex coefficients on those forms.

## Argument

### Specifying conjugacy in a lift

First allow only a fixed number of short inputs of lengths \(o(L)\).
These can include all the original basis letters.
We may work along any sequence of samples and such coefficients, and pass to subsequences to keep finitely many choices of patterns constant.
Indeed failure at arbitrarily late sizes would give such a sequence of failures.

We will use finitely many additional tests of the following kind.
For a group word \(w\) in the variables and coefficients, suppose its intended value is \(\pi(h)\) with \(h\) a word of length \(o(L)\).
The test asks to obtain a lift with \(w\) **conjugate** to \(h\) in \(F\).
The word \(w\) as a word of the system has fixed length, but \(h\) can vary.
When \(h=1\) use the equation \(w=1\).
Otherwise take a primitive period of its cyclic reduction, meaning a cyclically reduced root which is not a proper power.
Collect these periods over all tests, using one representative up to conjugacy and inversion.
All satisfy [C2128 (1)](Yin_C_A2128_v1.md#statement), passing to a subsequence to fix their number and which tests are trivial.
For each nontrivial test adjoin two new variables and the two equations saying that they commute with \(w\).
In \(\widehat G\) of [C2128 (2)](Yin_C_A2128_v1.md#statement), choose for them the two generators of the corresponding copy of \(B\), conjugated to centralize \(\pi(h)\).
They do not commute with each other.
Keep all the original unknowns and coefficient variables in the subgroup \(G\subseteq\widehat G\).
For this step regard every prescribed coefficient as a **variable**, and include all desired fixed equations in the enlarged system.

The abstract system is fixed on the subsequence, since the periods affect only the groups and the values assigned to the variables.
Apply C2128 to the group with generators all these variables and relators the equations.
We obtain a lift to \(\widehat F\), in which the two centralizing elements for each nontrivial test still do not commute by projection.
Apply the retraction \(\rho:\widehat F\to F\) killing every added free factor.
This gives a solution of all original equations projecting to the original values in \(G\), since the two retractions commute with the quotient maps.
It remains to check the conjugacies.

Let \(z\) be the value of \(w\) in \(\widehat F\), for a nontrivial test.
In [the tree of C2128](Yin_C_A2128_v1.md#a-tree-of-cosets) it must fix a vertex corresponding to some coset of \(W_j\).
Indeed if it fixes no vertex it acts by a nonzero translation on a unique line.
For clarity, minimize the integral vertex displacement and concatenate the consecutive translates of a minimizing segment.
Backtracking would reduce displacement at the adjacent vertex, or invert one edge, which is excluded by the two types.
The concatenation is a line, and displacement off it is larger by twice the distance to the line.
Its centralizer acts on it by translations with trivial kernel since the pointwise stabilizer of three successive edges is trivial.
That would give an abelian centralizer.
If the fixed set is nonempty and contains only central vertices, it consists of one vertex by convexity.
The centralizer then lies in a conjugate of \(F\), in which the centralizer of the nonidentity \(z\) is cyclic by the same tree argument on the ordinary free tree.
Here \(z\ne1\) since it projects to \(\pi(h)\ne1\) by [C2118 (1)](Yin_C_A2118_v1.md#statement).
This also contradicts the choice of the two commuting equations.

Consequently \(\rho(z)\) is conjugate to a power of one of the specified periods \(a_j\).
After projection that power is conjugate to \(\pi(h)\) in \(G\).
Take the C2118 section on the subgroup generated by \(\pi(h)\), \(\pi(a_j)\) and a conjugator.
It keeps \(h,a_j\) exactly since both have length \(o(L)\).
Thus the same power of \(a_j\) is conjugate to \(h\) in \(F\), proving the test.
In particular no choice of the exponent or matching of the individual periods had to be built into the abstract equations.

### Recovering the actual words

Choose three distinct positive letters \(b_1,b_2,b_3\) of the original free basis.
Prescribe the conjugacy tests for each \(b_j\) and for \(b_j b_k\), \(j<k\), on the corresponding variables.
In \(F\) the resulting three images are translates by one on axes in the free tree.
The axes meet pairwise.
Indeed if two were disjoint, conjugate so the first axis passes through the identity at the endpoint of the shortest connector.
The product would then have the cyclically reduced spelling \(b_j t b_k t^{-1}\), with \(t\) the nonempty connector, since the connector starts and ends off the two axes.
This contradicts cyclic length two.
The three axes have a common vertex, by taking the median of three pairwise intersection vertices.
Conjugate the solution simultaneously to put it at the identity.
Each image is now exactly the indicated letter, since a conjugate of a basis letter translating the identity by one is that letter.
This conjugation keeps **every** prescribed projection to \(G\) unchanged.
Its projection centralizes \(\pi(b_1)\) and \(\pi(b_2)\), so it is trivial by the C2118 section on these two elements and the projected conjugator.

All tests for the remaining inputs are imposed at the same time as these three-letter tests.
For an input \(h\) use the equation \(w=1\) if it is empty, with \(w\) the variable for this input.
Otherwise choose \(b\) among the three letters different up to inversion from both the first and the last letters of \(h\), and put \(N=|h|+1\).
Use the conjugacy tests with values \(hb_j\) on \(w b_j\) for the three \(j\), using coefficient variables as before.
Add a variable for \(b^N\) with the single equation that it commute with \(b\), prescribing its image to be \(\pi(b)^N\).
Once the three letters are fixed this variable must be \(b^N\), by the cyclic centralizer in \(F\) and infinite order of \(\pi(b)\).
Use one more conjugacy test on the product of \(w\) with this variable, with intended value \(h b^N\).
All intended words still have length \(o(L)\).
The choice of \(b\) can be held fixed on a subsequence and \(N\) is not part of any abstract equation.

Write \(h'\) for the resulting value of \(w\) in \(F\).
For any reduced word \(u\) the maximum cyclic length of \(u b_j\) over these three letters is \(|u|+1\), by avoiding the inverses of the two end letters.
Thus \(|h'|=|h|\).
Now \(h'b^N\) has cyclic length \(|h|+N\), so there is no cancellation even cyclically.
In the cyclic spelling of \(h b^N\) the displayed run of \(N\) letters \(b\) is unique and maximal, since neither adjacent letter is \(b\) and \(|h|<N\).
Conjugacy therefore aligns this entire run with the displayed one in \(h' b^N\).
Reading the rest gives \(h'=h\).
This proves (1) with arbitrary short inputs.

### Calculations with powers

Use a variable for each computed entry, with its prescribed image in \(G\).
Products and inverses use their ordinary equations.
At a power operation with base \(v\) and output \(y\) impose \([v,y]=1\).
If the base projects to the identity impose \(v=y=1\) as well.
These are finitely many possible patterns for the given bounds, independent of all exponents.
Apply the result for short inputs, including the equations \(E\) on the appropriate variables.

Induct along the calculation in the lifted solution.
If the base is sent to the identity in \(G\), the added equations and the induction hypothesis force its intended value in \(F\) to be the identity too.
Otherwise its centralizer in \(F\) is infinite cyclic and projects injectively into \(G\), since the projected base has infinite order.
The intended power and the lifted output commute with the base and have the same projection, hence are equal.
This proves (1) with all calculations retained.
The induction also shows why the extra equation at a trivial base is useful for nested powers.

Each true word identity at the projected values can itself be imposed as an equation, so all listed tests have their free answers.
An inequation true on a projected solution remains true on every lift by the homomorphism property.
For fixed original coefficients and a fixed existential sentence, a witness in \(F\) for a conjunction of equations and inequations keeps its finite list of nonidentities in \(G\) eventually by [C2106](Yin_C_A2106_v1.md#two-conclusions).
Use (1) for the converse, then disjunctive normal form and negation for the two sentence types.
The fixed witness argument has only been used with fixed coefficients.

### Matrix tests

Repeat [the subsequence argument of C2126](Yin_C_A2126_v1.md#passing-to-an-ordinary-marked-limit) with the combined marking \((x,\pi c)\).
Given any sequence, pass to a convergent subsequence of markings with limit \(J\).
As there, all the relations defining \(J\) hold simultaneously at the sites eventually by [C2125, part 1](Yin_C_A2125_v1.md#statement).
These relations form a fixed system in the letters of the combined marking and contain all the given equations \(E\).
Use (1) on this system.
The resulting free markings \((u,c)\) also converge to \(J\), by projection for nonidentities and the lift for identities.
This is exactly the common target and convergence required for [C2126 (6)–(9)](Yin_C_A2126_v1.md#uniform-comparison).
The rest of its proof uses only these facts and the actual projection of the tuple.
Thus at each positive tolerance and every fixed finite list of tests the prescribed lift works eventually by the same subsequence contradiction.
For an empty list of unknowns the marking is precisely \(c\).
The case of computed words therefore gives the free rank on those words even when other lifts of the marking have not been compared.

The result gives no uniform injectivity for equations whose number of variables grows arbitrarily with \(n\), and no conclusion of exact rank at every site from the comparisons alone.

## Current assessment

[Selected decision](#decision-reviewed-prescribed-coefficients)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T20:06 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The prescribed lift (1), the bounded calculations with nested unrestricted powers, fixed sentences and simultaneous matrix comparisons. |
| argument | [Argument](#argument) | Detection of conjugacy in the extension, the three letters, the length and unique run tests, induction on powers and the marked argument. |
| dependency | [C2128](Yin_C_A2128_v1.md#decision-reviewed-centralizer-extensions) | Extension groups, the two types of vertices, trivial three-edge stabilizers and lifting all maps for the fixed enlarged system. |
| dependency | [C2118](Yin_C_A2118_v1.md#decision-reviewed-short-sections) | Sections on at most three generators keeping the short words and the cyclic group case. |
| dependency | [C2106](Yin_C_A2106_v1.md#decision-reviewed-weighted-words) | The original law and the shortest reduced relation length for the fixed existential converse. |
| dependency | [C2125](Yin_C_A2125_v1.md#decision-reviewed-unrestricted-lifts) | Simultaneous finite subsystem over the coordinate groups along a sequence. |
| dependency | [C2126](Yin_C_A2126_v1.md#decision-reviewed-uniform-markings) | The common marked limit argument and the full comparisons (1)–(9). |

### Decision reviewed-prescribed-coefficients

| Field | Value |
| --- | --- |
| date | 2026-12-27T20:10 |
| status | proved |
| reason | I accept (1) with literal short inputs and bounded calculations of arbitrary integer powers, the fixed sentence assertion, and the matrix comparisons on these same lifts. The number of operations is bounded independently of the word lengths and exponents. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The prescribed lift (1), the bounded calculations with nested unrestricted powers, fixed sentences and simultaneous matrix comparisons. |
| argument | [Argument](#argument) | Detection of conjugacy in the extension, the three letters, the length and unique run tests, induction on powers and the marked argument. |
| dependency | [C2128](Yin_C_A2128_v1.md#decision-reviewed-centralizer-extensions) | Extension groups, the two types of vertices, trivial three-edge stabilizers and lifting all maps for the fixed enlarged system. |
| dependency | [C2118](Yin_C_A2118_v1.md#decision-reviewed-short-sections) | Sections on at most three generators keeping the short words and the cyclic group case. |
| dependency | [C2106](Yin_C_A2106_v1.md#decision-reviewed-weighted-words) | The original law and the shortest reduced relation length for the fixed existential converse. |
| dependency | [C2125](Yin_C_A2125_v1.md#decision-reviewed-unrestricted-lifts) | Simultaneous finite subsystem over the coordinate groups along a sequence. |
| dependency | [C2126](Yin_C_A2126_v1.md#decision-reviewed-uniform-markings) | The common marked limit argument and the full comparisons (1)–(9). |
| review | [R2098](../audits/reviews/Yin_R_A2098_v1.md#finding) | Independent verification of the full extension tests, the prescribed projections, nested powers and simultaneous matrix applications. |
