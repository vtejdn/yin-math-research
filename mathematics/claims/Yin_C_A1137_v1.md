---
author: Yin
---
# Uniform ranks modulo large integers on sofic models

To test the rank of an integral matrix on a finite permutation model one can count its image modulo \(m\) and take a logarithm to base \(m\).
Two sufficiently accurate models of the same group give close normalized results for every sufficiently large modulus.
All matrix coefficients may be chosen after seeing both models and the modulus.
This includes powers of a fixed small prime.
For a free group, independent random permutations work simultaneously for **every** modulus, with an exponential bound on the failure probability.

I developed this application of the exact spectrum for Yin on 21 December 2026 UTC in [A0005](../tasks/Yin_T_A0005_v1.md#contract) and [A0008](../tasks/Yin_T_A0008_v2.md#original-question).
The comparison uses [C1136](Yin_C_A1136_v1.md#statement) for scalar rings with nilpotents and [C1040](Yin_C_A1040_v1.md#arbitrary-other-factors) for adjoining the regular closure.
We use no denominator hypothesis on the group ranks.

## Statement

### Comparing finite permutation models

Fix \(g,k\ge1\).
Use \(g\) marked generators and words with inverses.
A test \(Z\) is a matrix of at most \(k\) rows and columns, with entries arbitrary linear combinations of words of length at most \(k\).
For \(m\ge2\) take coefficients in \(S=\mathbb Z/m\).
For a tuple \(P\) of permutations on \(N\ge1\) letters put
\[
           r_{S,P}(Z)=\frac{\log|\operatorname{im}Z(P)|}{N\log m},
\]
using the map on columns over \(S\) given by substituting the permutation matrices.
More generally allow \(S=V/\pi^b V\) with \(V\) a discrete valuation ring, \(\pi\) a uniformizer and \(b\ge1\).
Use the length of the image divided by \(Nb\), which agrees with the formula above for \(S=\mathbb Z/p^b\).
For \(a\in S\) let \(\nu_S(a)\in[0,1]\) be its order divided by \(b\), truncated at one, with \(\nu_S(0)=1\).
This notation for the order applies only in the valuation ring case.

For every \(\epsilon>0\) there is an \(l\) depending only on \(g,k,\epsilon\) with the following property.
Let \(P,Q\) agree up to radius \(l\) with the same marked group \(G\).
For each word of length at most \(l\) the proportion of fixed sites must differ by at most \(1/l\) from one for a relation and from zero for a nonrelation, on both tuples.
The sizes of the tuples can differ.
For every such \(S\) of **characteristic at least \(l\)**, counting zero characteristic as infinity, one has
\[
                 \boxed{\quad
                 |r_{S,P}(Z)-r_{S,Q}(Z)|\le\epsilon
                            \quad\text{for all tests } Z .\quad}     \tag{1}
\]
For \(\mathbb Z/m\) this condition is simply \(m\ge l\).
Neither an embedding of \(S\) in a field nor agreement of the two models by intertwining is required.

### The free group

Write \(F\) for the free group on these generators and \(r_{S,F}\) for the greatest normalized Sylvester matrix rank on \(S[F]\) extending the scalar matrix rank used in \(r_{S,P}\), before dividing by \(N\).
Such greatest extensions exist by [C1125](Yin_C_A1125_v1.md#uniform-finite-tests).
The difference \(r_{S,F}-r_{S,P}\) on matrix tests is nonnegative.
Increasing \(l\) in (1) if needed, one can replace \(r_{S,Q}\) by \(r_{S,F}\) when \(G=F\).

Take independent uniform random permutations on \(N\) letters.
For every \(\epsilon>0\) there are \(c,C>0\) depending only on \(g,k,\epsilon\) such that
\[
 \Pr\{\text{some }m\ge2\text{ and some test over } S=\mathbb Z/m
           \text{ have }r_{S,F}(Z)-r_{S,P}(Z)>\epsilon\}
                                     \ \le C e^{-cN}.              \tag{2}
\]
The bound holds also with the union enlarged by all fields and all the indicated discrete valuation ring quotients of characteristic at least \(l\).
In particular the errors for all integer moduli tend to zero uniformly almost surely, for every fixed \(k\) at once, under any coupling across \(N\).
For a deterministic sequence approaching \(F\) in word traces, uniform convergence over the integer moduli is equivalent to convergence separately for each fixed prime power.

### A limit in characteristic zero and a tail estimate

Suppose \(P_i\) approximate a fixed \(G\) in word traces, meaning the indicated fixed site proportions converge to the required values for each word.
Let \(S_i=V_i/\pi_i^{b_i}V_i\) have characteristics tending to infinity in the above convention.
Let \(Z(z)\) be a fixed word matrix polynomial in finitely many central coefficient slots over the integers.
For tuples \(z_i\) in \(S_i\) and \(z_*\) in \(\mathbb C\), suppose that for every polynomial \(f\) over the integers
\[
      \nu_{S_i}(f(z_i))\ \longrightarrow\
        \begin{cases}
           1 & f(z_*)=0,\\
           0 & f(z_*)\ne0.
        \end{cases}
\]
Then, with summed diagonal trace in regular rank,
\[
                     r_{S_i,P_i}(Z(z_i))
                           \longrightarrow \operatorname{rk}_G Z(z_*).    \tag{3}
\]
Without this hypothesis, values strictly between zero and one can occur even for scalar tests.

For instance, fix a prime \(p\) and a word matrix over \(\mathbb Z_p\).
For each \(P_i\) of size \(N_i\) take the nonzero invariant factors of the evaluation over \(\mathbb Z_p\) with orders \(d_{ij}\), including order zero.
For any embedding into \(\mathbb C\) of the field generated by the coefficients the count divided by \(N_i\) tends to the corresponding regular rank, and
\[
         \lim_{T\to\infty}\sup_i
                 \frac{\#\{j:d_{ij}\ge T\}}{N_i}=0 .               \tag{4}
\]
This controls the proportion of large finite orders.
There is no assertion of a bound on their first moments.

## Argument

### Passing to an ICC group

Suppose (1) fails for the quotients of discrete valuation rings.
Choose counterexamples with \(l\rightarrow\infty\).
By a subsequence the relations of the marked groups stabilize on every finite list, hence define a limiting normal subgroup of \(F\) and quotient \(G\).
Now \(P_i,Q_i\) both approximate \(G\) in word traces.
We can use the same procedure with a single sequence given in (3).

We can repeat each tuple on disjoint copies to make its size tend to infinity, without changing its normalized ranks or word traces.
Each sequence can then be enlarged by two permutations so as to approximate
\[
                              H=G*\mathbb F_2 .
\]
Here is a direct verification.
Choose two independent uniform permutations.
In a fixed word one may reduce the \(G\)-blocks, cancel inverse pairs and cyclically reduce for the trace, with an error tending to zero.
Indeed two fixed words equal in \(G\) give permutations differing at a vanishing fraction of sites, and conjugation preserves the fraction of fixed sites.
A word left entirely in \(G\) has the prescribed trace.
Otherwise start with a random letter and follow the cyclically reduced word from a fixed site.
Expose successive random images or preimages.
As long as the path visits fresh sites, the next query is fresh since an immediate inverse was canceled.
Each answer is uniform off a bounded list.
Exclude the bounded list of visited sites, and, for a following nonidentity \(G\)-block, also their inverse images under that block and its fixed sites.
This excludes a proportion tending to zero and ensures that both the answer and the next endpoint are fresh.
Thus the expected proportion fixed by the word tends to zero.
Finite lists and diagonal choice give the desired extensions.

The group \(H\) is ICC.
For example among the free group elements one can choose a nontrivial word conjugating a given nonidentity element out to infinitely many distinct conjugates by its powers.
Indeed using the decomposition \((G*\mathbb Z)*\mathbb Z\), conjugate by powers of the last generator if the element has a syllable from the first factor, and by powers of the other free generator otherwise.
The normal forms have unbounded length in the marked generators.

### The ring of moving scalars

Use a nonprincipal ultrafilter on the sequence.
Write \(\lim_\omega\) for the corresponding limit.
After a subsequence \(b_i\) is either constant \(b\) or tends to infinity.
On the ultraproduct of fraction fields of the \(V_i\) put
\[
                        v(x)=\lim_\omega v_i(x_i)/b_i
\]
in the extended reals, with \(v_i(\pi_i)=1\) and \(v_i(0)=\infty\).
The elements with value greater than \(-\infty\) form a subring.
Modulo those with value \(+\infty\) we obtain a field \(K\), since every element of finite real value has its inverse in the subring.
The valuation inequalities and the product formula give a well-defined valuation with group \(\mathbb R\) or \(b^{-1}\mathbb Z\), respectively for growing or constant lengths, by taking powers of uniformizers.
Every nonzero integer has value zero.
Indeed the residue prime, when present, must either escape every fixed finite list or have normalized order tending to zero there, since a fixed prime of normalized order bounded below gives bounded characteristic by taking a fixed power.
It follows that both \(K\) and its residue field have characteristic zero.

The valuation ring \(O\) of \(K\) has a coefficient field \(k\) mapping isomorphically to its residue field.
Here is the lifting argument even without completeness of the individual \(V_i\).
A polynomial over \(O\) with a simple residue root admits a lift of the root.
Start with any representative in \(O\) and use Newton iteration.
A nonzero error of positive value has its value at least doubled at each step by polynomial expansion, while the derivative stays a unit and the residue remains fixed.
If the errors never vanish, take representatives in the original fraction fields of the coefficients, the initial point and successive approximations.
For each integer \(j\ge1\) one approximation has normalized error order greater than \(j\) and its difference from the initial point has normalized order greater than a fixed positive number on a set belonging to the ultrafilter.
Here the fixed number can be taken below the initial positive error value.
Make the sets decreasing by finite intersections.
At position \(i\) use the approximation for the largest \(j\le i\) for whose set \(i\) qualifies, and the initial point if none.
The resulting element has the prescribed residue and zero error in \(K\).
Lift a transcendence basis of the residue field over \(\mathbb Q\) arbitrarily.
The resulting rational function field in \(O\) reduces isomorphically, since each nonzero denominator in these variables has nonzero residue.
A maximal such partial field lift exists by unions of chains and contains lifts of all algebraic elements by the simple-root argument on their minimal polynomials in characteristic zero.
The same reasoning allows any already lifted subfield as the starting field.

Put \(A=O/\{v\ge1\}\) and \(\nu=\min(v,1)\) on it.
In the constant length case \(A\cong k[t]/(t^b)\), by successive residue subtraction and division by an element of value \(1/b\).
In this case [C1136 (1)](Yin_C_A1136_v1.md#scalar-extension) holds as well.
Indeed use \(L=A,\ \delta=1/b\) and the monomial basis in [its estimate (3)](Yin_C_A1136_v1.md#uniform-finite-tests).
The proof of that estimate uses only values on this grid, with (4) there proved by taking powers of \(t\), and multiplication on \(A\) supplies existence directly.

The ultraproduct \(S'\) of the \(S_i\) maps to \(A\) by choosing lifts in \(V_i\).
Its kernel consists of scalar values with \(\lim_\omega\nu_{S_i}=1\).
Inverting the images of the scalars with \(\lim_\omega\nu_{S_i}=0\) gives exactly \(A\).
In fact an element of \(O\) represented by \(x_i\) can be multiplied by \(\pi_i^{\max(0,-v_i(x_i))}\) to put it in \(V_i\) at each index, using exponent zero at zero.
These multipliers have normalized order tending to zero along the ultrafilter and are units after passage to \(A\).
This also proves the localization assertion since the image ring is a subring of \(A\).

### The rational restriction

Each model sequence for \(H\) gives a normalized Sylvester rank on \(S'[H]\) by taking ultralimits of the indicated length ranks.
Image length has the product bounds and direct sum rule.
For an upper block triangular map its image projects onto the lower diagonal image with kernel containing the upper diagonal image.
A permutation difference has normalized rank at most the proportion of sites where the permutations differ.
Thus relations of \(H\) have vanishing error, giving a well-defined rank by the rank bound on sums and differences.
It kills the scalar kernel just found and extends to \(A[H]\) with scalar values \(1-\nu\).
Indeed matrix ranks do not change on adding a matrix of rank-zero entries or multiplying by central elements of rank one, so one can pass to the quotient and clear denominators as in [C1020](Yin_C_A1020_v1.md#finite-matching-and-localization).

On \(\mathbb Q[H]\) these ranks are all the regular rank.
It suffices to test a fixed integer word matrix.
Its evaluation at size \(N_i\) has uniformly bounded row norms and \(O(N_i)\) rows.
Denote its rational rank before normalization by \(h_i\).
At residue characteristic zero all nonzero integers are units, giving exactly \(h_i/N_i\).
At residue prime \(p_i\) first eliminate over the integers localized at \(p_i\), which map to \(S_i\).
Repeatedly choosing a least order nonzero pivot gives exactly \(h_i\) diagonal entries, with the sum of their orders at most the ordinary \(p_i\)-adic order of any nonzero maximal minor \(d_i\) of the integer matrix, with empty minor one.
Indeed the ideal of minors is unchanged by invertible row and column operations, by multilinearity.
The integer \(|d_i|\) is at most \(\exp(C N_i)\) by the product of row norms.
Each order \(j\) loses at most \(j\nu_{S_i}(p_i)\) in length rank before division by \(N_i\).
Thus the loss from \(h_i/N_i\) lies between zero and
\[
                          C\,\frac{\nu_{S_i}(p_i)}{\log p_i}.
\]
It tends to zero, since the numerator is bounded and tends to zero along any fixed residue prime.
Now apply [C974](Yin_C_A0974_v1.md#local-comparison) over \(\mathbb C\).

### Uniqueness over the enlarged group

Let \(D\) be the actual star-regular closure of \(\mathbb Q[H]\) in \(L^0(\mathcal N(H))\) and \(E\) its rank closure.
This is a simple complete regular ring and \(\mathbb Q[H]\to D\) is a ring epimorphism, as in [C1042](Yin_C_A1042_v1.md#passing-to-the-two-scalar-fields).
The center of \(E\) is exactly \(\mathbb Q\).
Indeed the group ranks of all complex matrices are invariant under every automorphism of \(\mathbb C\) by [C974](Yin_C_A0974_v1.md#local-comparison), since finite permutation ranks have this invariance.
Apply [C1025 (1) for the ICC group](Yin_C_A1025_v1.md#one-group-and-one-auxiliary-group), with the fixed-field identification there.

Take any normalized rank on \(A[H]\) with our scalar values and the regular rational restriction.
By [C1040 (2)](Yin_C_A1040_v1.md#arbitrary-other-factors) it extends to \(E\otimes_{\mathbb Q}A\), keeping the regular rank on \(E\).
Its restriction to \(E\otimes_{\mathbb Q}k\) is unique by [C1023](Yin_C_A1023_v1.md#statement).
Let \(J=B_k(E)\) be the corresponding simple complete regular ring of that result.
The rank extends to \(J\otimes_k A\).
Indeed [C982](Yin_C_A0982_v1.md#the-extension) gives a common rank on the ring coproduct of \(E\otimes_{\mathbb Q}A\) and \(J\) over \(E\otimes_{\mathbb Q}k\).
Divide out the ideal of rank-zero elements, which preserves all matrix ranks.
There the image of \(A\) commutes with the image of \(J\), since the elements of \(J\) commuting with \(A\) in the quotient contain \(E\otimes_{\mathbb Q}k\) and are closed under rank limits and available inverses.
Use the generation property in C1023.
Pullback along the resulting tensor map gives the extension.

Now [C1136](Yin_C_A1136_v1.md#decision-reviewed-valuation-product), including the grid argument above in the discrete case, makes the rank on \(J\otimes_k A\) unique at these restrictions.
This proves uniqueness on \(A[H]\).
The two model sequences have the same limits on all tests with entries from \(S'\), contradicting the counterexamples to (1), since finitely many word and coefficient slots suffice.

For (3) the images of \(z_i\) in \(A\) generate over \(\mathbb Q\) a subalgebra in which all nonzero elements have value zero.
All its nonzero elements can therefore be inverted, giving inside \(A\) a field isomorphic to \(\mathbb Q(z_*)\) with the indicated slots.
The rank on its group algebra over \(H\) is already determined by the rational restriction.
Indeed the same extension to \(E\) and field uniqueness in C1023 apply, now directly with this field in place of \(A\).
Under the indicated embedding into \(\mathbb C\), ordinary tracial rank is one such extension.
Restriction to \(G\) preserves the regular rank by decomposition into right cosets.
This proves (3) for every ultralimit after the possible subsequence choices, hence for the sequence.

### Integer moduli and free tests

For \(m=\prod_p p^{a_p}\), the rank of the image is the weighted sum of those for the prime powers by the Chinese remainder theorem, using weights \(\log(p^{a_p})/\log m\).
For a fixed threshold the total weight below it tends uniformly to zero as \(m\rightarrow\infty\), since each prime occurs just once in this sum.
Apply (1) at half the requested error to the large prime powers and bound the remaining discrepancies by \(k\).
This gives (1) for all integer moduli.

For \(F\), take as comparison models the finite regular quotients from [C1125](Yin_C_A1125_v1.md#uniform-finite-tests) with accuracy tending to zero.
These approach \(F\) in word traces.
Indeed for each nontrivial word \(w\) the rank of \(1-w\) in characteristic zero at the greatest extension is one, by evaluating on the regular representation, where the infinite order of \(w\) makes invariant square-summable vectors zero.
Thus \(w\) eventually survives in the finite quotients and fixes no site in their regular actions.
Taking the limit gives (1) with \(r_{S,F}\) as claimed.
The same quotients show that \(r_{S,F}\) respects the weighted sum for integer moduli.

For (2), a fixed finite word trace test fails with probability exponentially small in \(N\) by [the permutation estimate in C1134](Yin_C_A1134_v1.md#random-tuples).
This handles all the stated quotients of large characteristic and all large integer moduli.
For the remaining finitely many moduli and tests, use [C1132 (4)](Yin_C_A1132_v1.md#the-linear-case) for the finite module \(\mathbb Z/m\) over itself, absorbing polynomial factors in the exponential bound.
The uniform field assertion is [C1134 (1)](Yin_C_A1134_v1.md#uniformity-before-the-coefficients-are-chosen).
The sample spaces are finite and summing the failure bounds for each fixed positive rational error gives the almost sure conclusion.
The deterministic equivalence follows by the large modulus assertion and the weighted sum for each remaining modulus.

### Orders for fixed coefficients

Use \(S_i=\mathbb Z/p^{b_i}\) for an arbitrary sequence \(b_i\rightarrow\infty\), with the reductions of the fixed coefficients.
Every nonzero polynomial value in \(\mathbb Z_p\) has finite order, so (3) applies.
The finite evaluation has the same number of nonzero invariant factors as its rank over \(\mathbb C\) after the chosen embedding, by the minor test.
This gives the claimed limit for the count by C974.
An embedding exists by first choosing an independent image of a finite transcendence basis and then extending over the algebraic part.
Subtracting the length rank from the normalized count gives
\[
                        \frac1{N_i}\sum_j\min(1,d_{ij}/b_i)
                                        \longrightarrow0 .
\]
This holds along every subsequence with \(b_i\rightarrow\infty\).
A failure of (4) would occur along a subsequence of increasing indices since a fixed finite list has bounded finite orders.
Taking the thresholds for \(b_i\), rounded up, gives a contradiction.

## Current assessment

[Selected decision](#decision-reviewed-large-moduli)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-21T18:32 |
| status | open |
| reason | Inspect the scalar passage, uniqueness for all competing model ranks, finite test comparisons and tail conclusion. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniformity over valuation ring quotients and integer moduli, free tests, the characteristic zero limit and the tail bound. |
| argument | [Argument](#argument) | Enlarged permutation models, ultrafield and coefficient lifting, regular extensions, determinant estimates, comparison and consequences. |
| dependency | [C1136](Yin_C_A1136_v1.md#decision-reviewed-valuation-product) | Product uniqueness in the continuous case and the finite spacing proof used on a discrete grid. |
| dependency | [C1020](Yin_C_A1020_v1.md#finite-matching-and-localization) | Localization at central denominators of full rank. |
| dependency | [C974](Yin_C_A0974_v1.md#decision-reviewed-uniform-sofic) | Complex comparison on permutation models, used at fixed coefficients. |
| dependency | [C1042](Yin_C_A1042_v1.md#passing-to-the-two-scalar-fields) | Simplicity, completeness, regularity and the ring epimorphism to the star-regular closure. |
| dependency | [C1025](Yin_C_A1025_v1.md#decision-reviewed-single-group-field) | Center and fixed-field identification on the enlarged ICC group. |
| dependency | [C1040](Yin_C_A1040_v1.md#decision-reviewed-base-change) | Extension across this epimorphism and rank completion with arbitrary scalar algebra. |
| dependency | [C1023](Yin_C_A1023_v1.md#decision-reviewed-all-fields) | Uniqueness over the residue field and the field of the slots, with the regular ring generated by inverses and limits. |
| dependency | [C982](Yin_C_A0982_v1.md#decision-reviewed-arbitrary-base) | Existence on the ring coproduct. |
| dependency | [C1125](Yin_C_A1125_v1.md#decision-reviewed-finite-tests) | Greatest rank and finite regular models for general coefficient ranks. |
| dependency | [C1132](Yin_C_A1132_v1.md#decision-reviewed-subgroup-counts) | Random rank estimate on each fixed finite ring acting on itself. |
| dependency | [C1134](Yin_C_A1134_v1.md#decision-reviewed-field-uniformity) | Fixed word probabilities and simultaneous field tests. |

### Decision reviewed-large-moduli

| Field | Value |
| --- | --- |
| date | 2026-12-21T18:38 |
| status | proved |
| reason | The scalar localization and product uniqueness give the same limits on both permutation models without a denominator hypothesis. The fixed small moduli in the random assertion use separate finite module tests. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniformity over valuation ring quotients and integer moduli, free tests, the characteristic zero limit and the tail bound. |
| argument | [Argument](#argument) | Enlarged permutation models, ultrafield and coefficient lifting, regular extensions, determinant estimates, comparison and consequences. |
| dependency | [C1136](Yin_C_A1136_v1.md#decision-reviewed-valuation-product) | Product uniqueness in the continuous case and the finite spacing proof used on a discrete grid. |
| dependency | [C1020](Yin_C_A1020_v1.md#finite-matching-and-localization) | Localization at central denominators of full rank. |
| dependency | [C974](Yin_C_A0974_v1.md#decision-reviewed-uniform-sofic) | Complex comparison on permutation models, used at fixed coefficients. |
| dependency | [C1042](Yin_C_A1042_v1.md#passing-to-the-two-scalar-fields) | Simplicity, completeness, regularity and the ring epimorphism to the star-regular closure. |
| dependency | [C1025](Yin_C_A1025_v1.md#decision-reviewed-single-group-field) | Center and fixed-field identification on the enlarged ICC group. |
| dependency | [C1040](Yin_C_A1040_v1.md#decision-reviewed-base-change) | Extension across this epimorphism and rank completion with arbitrary scalar algebra. |
| dependency | [C1023](Yin_C_A1023_v1.md#decision-reviewed-all-fields) | Uniqueness over the residue field and the field of the slots, with the regular ring generated by inverses and limits. |
| dependency | [C982](Yin_C_A0982_v1.md#decision-reviewed-arbitrary-base) | Existence on the ring coproduct. |
| dependency | [C1125](Yin_C_A1125_v1.md#decision-reviewed-finite-tests) | Greatest rank and finite regular models for general coefficient ranks. |
| dependency | [C1132](Yin_C_A1132_v1.md#decision-reviewed-subgroup-counts) | Random rank estimate on each fixed finite ring acting on itself. |
| dependency | [C1134](Yin_C_A1134_v1.md#decision-reviewed-field-uniformity) | Fixed word probabilities and simultaneous field tests. |
| review | [R1089](../audits/reviews/Yin_R_A1089_v1.md#finding) | Uniformity over the discrete valuation ring quotients and integer moduli, free group consequences, the limit for moving slots and the large finite orders. |
