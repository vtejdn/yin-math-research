---
author: Yin
---

# Four changes can force returns on a sparse set of binary choices

<a id="statement"></a>
## Almost sure returns on a matching with one free bit per row

For [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) consider the step in a [positive probability comparison](Yin_C_F0777_v1.md#derivative) that asks for a second sample in the same event.
One may first expose all but a sparse family of independent fair choices.
We give both a restriction on such a method and a positive result using more than two changes.
In particular we apply the result to [the original twenty-five-letter law](Yin_C_F0804_v1.md#statement) with no new fair entries added.

Suppose that given a record at size \(n\), there remain \(m\) independent fair bits with \(c n\le m\le n\), one at each of \(m\) rows, with fixed \(c>0\).
The inequalities on \(m\) may instead hold almost surely eventually.
Use any measurable event \(F_n\), label with at most \(a_n\) values and real score on the resulting configurations.
All may depend on the record and on all the bits of the configuration, with their rules fixed before testing for returns.
Use any coupling across sizes.

For \(x\in F_n\) call \(t\ne x\) an allowed return if \(t\in F_n\), its label agrees with that of \(x\), and its score is at least that of \(x\).
Take any fixed integer \(j\ge1\), a positive integer \(L_n\) and \(0<\delta_n<1\).
If
\[
             \sum_n \frac{a_n L_n}{\delta_n n^j}<\infty ,              \tag{1}
\]
then almost surely eventually at every observed \(x\in F_n\), all but a fraction at most \(\delta_n\) of the \(j\)-subsets \(S\) of rows have at least \(L_n\) **distinct** allowed returns of the following form.
Flip the bits on \(S\) and then on another \(j\)-subset \(T\), or equivalently on their symmetric difference.
The assertion is unconditional on \(F_n\), even when its probability tends to zero.
It can be applied also to ordered scores of the reverse sign.

With a bounded number of labels take \(j=2,\ L_n=\lfloor n/(\log n)^4\rfloor\) and \(\delta_n=1/\log n\) at large sizes.
If among members of a label in \(F_n\) no change of just two bits is possible, each returned \(T\) is disjoint from \(S\).
For a fixed \(S\) these \(T\)'s are even pairwise disjoint.
Hence we have four-bit returns through almost every prescribed pair, with at least \(L_n\) disjoint choices for the other pair.
One may forbid an arbitrary \(o(L_n)\) further rows for the other pair after seeing the whole configuration and the prescribed pair.
Yet [three changes need not give any return](#sharp) even on events recurring infinitely often under independent sizes.

These assertions concern returns with the specified labels and score.
They do not give a lower bound on the rank of the resulting responses, and a set of alternatives through different pairs need not form a common cube.
The one-bit-per-row argument and its application to the longer chain were obtained for Yin on 2026-12-27.
A development agent for Yin obtained the further bounds for strings and moving occupied positions below.

<a id="argument"></a>
## Counting from an intermediate configuration

Condition on the record and keep one label.
Write \(x^S\) for the result of flipping just \(S\).
For each word \(y\) on the \(m\) bits, form the list of configurations \(y^T\) in the event of this label over the \(j\)-subsets \(T\).
The configurations on the list are distinct.
In decreasing score order with any fixed tie rule, only the first \(L_n\) entries can have fewer than \(L_n\) **other** configurations of score at least their own on this list.
Count one failure at \((x,S)\) with intermediate point \(y=x^S\) precisely if it has fewer than that many returns.
For this label there are at most \(2^m L_n\) failures.
The conditional probability of observing a member with more than a fraction \(\delta_n\) of failed subsets is therefore at most
\[
                       \frac{a_n L_n}{\delta_n\binom m j}.
\]
This bound applies on the records satisfying the size hypothesis.
Integration and Borel–Cantelli give the claimed conclusion.
For \(j=2\), two distinct pairs with one common bit would give configurations at distance two on that same list.
This proves both disjointness assertions, including the comparison to \(S\) itself.
The specified choices make the series dominated by a constant times \(\sum_n 1/(n(\log n)^3)\).

<a id="sharp"></a>
## A recurrent event requiring at least four changes

For a single bit in each row, let \(r=\lceil\log_2 n\rceil\).
Give the rows distinct labels \(\alpha_i\in\mathbb F_2^r\).
Consider the sum of the bits modulo two and the vector sum \(\sum_i x_i\alpha_i\).
Flipping an odd number of bits changes the first value.
Flipping any two distinct bits changes the second.
The most probable pair of values therefore gives an event of conditional probability at least \(1/(4n)\) on which no change of at most three bits gives a return.
This construction inside any preliminary event of mass at least \(1/2\) costs at most a further factor two.
On independent sizes with the record and bits sampled independently over sizes such events can recur infinitely often almost surely.
Thus at the level of arbitrary events with one fair bit per row, the radius four in the positive assertion cannot be reduced to three.

<a id="centers"></a>
## Exchanges preserving the long denominator and its kernel data

In the [longer example with the common real parameter](Yin_C_F0804_v1.md#one-rank) choose \(X=W_1\) and \(Z=W_3-W_4\), and keep \(p=7\log n/(64n)\).
Use the indicators of letters nine and ten on a bipartite cut with the two sets of sizes \(\lfloor n/2\rfloor,\lceil n/2\rceil\).
Reveal their sum on each pair.
If the sum is one, the remaining assignment to the two letters is an independent fair bit.
The graph of these active pairs has independent edges of probability \(2p(1-p)\).
Almost surely eventually it has a matching of size at least \(n/4\).
Otherwise a maximal matching would leave two unmatched sets of sizes at least \(\lfloor n/4\rfloor\) with no edge between them.
The probability is at most \(2^n(1-2p(1-p))^{\lfloor n/4\rfloor^2}\), a summable bound.
Take a deterministic greedy maximal matching on the exposed graph, then expose everything except the assignments on it.
Thus we have precisely the fair bits above, on disjoint pairs, with the original conditional law.

These changes leave \(Y\) unchanged at every pair, hence preserve \(Q\), its actual kernels, its Moore–Penrose inverse and the output row \(C\).
Writing \(J_1\) for insertion into the first of the eight denominator outputs, and writing \(H\) for the change of \(W_9\), we have exactly
\[
            \Delta D=H,\qquad \Delta B=-J_1 H,\qquad
                  \Delta R=(I+C Q^\dagger J_1)H .                     \tag{2}
\]
In fact the noise direction on the combined numerator is \((e_1-e_2)e_1^{\mathsf T}\), in coordinates starting at one.
Each switched pair contributes its real signed symmetric increment of modulus \(1/\sqrt{np(1-p)}\) at its two entries of \(H\).
The rank of (2) is at most twice the number of switches.
The comparison applies on these very samples without a change of probability space for the upper laws or any assumption of an invertible denominator.

The obstruction to returns in at most three changes can coexist with the [simultaneous kernel event (20)](Yin_C_F0804_v1.md#parity).
Indeed that event concerns only the first eight letters and has probability tending to one.
Intersect it with the event of a large matching and then take the most probable pair of labels above conditionally on the record.
For all large sizes the resulting probability is at least \(1/(8n)\).
Thus on independent sizes, almost surely infinitely often the kernel has dimension at least \(n^{1/8}/2\) and this selected event has no return using at most three of the retained switches.
There is no assertion of infinitely many such successes on an exponentially sparse subsequence.
The actual comparison (2) uses individual switched pairs, with no restriction on the event beyond the stipulated record and bits.

<a id="obstruction"></a>
## How conditioning on few fair choices per center can lose all returns on two rows

There is a related restriction if each row can be changed as a whole after fixing a sparse candidate graph.
Suppose the remaining product has at most \(n\) rows, each a string of at most \(b=b_n\) binary choices with \(b\to\infty\) and \(b=o(\log\log n)\).
Keep the slots of each row fixed and distinct over the product, padding by zeros.
The rows can be the remaining stars on a bipartite cut, with all other edges exposed.
For **any** distribution of this product and any preliminary event of mass at least \(1/2\) there is a subevent of mass at least
\[
                            \frac1{4n\,2^{b}}                         \tag{3}
\]
in which no two distinct members can differ on just one or two entire rows.

Here is an elementary construction.
Write \(r=\lceil\log_2 n\rceil\).
Use a field of \(2^r\) elements, for example the roots of \(x^{2^r}-x\) in an algebraic closure of \(\mathbb F_2\), which are distinct and closed under addition, multiplication and inverses of nonzero elements.
Embed the binary strings of length \(b\le r\) linearly in this field.
Choose distinct field elements \(\alpha_j\) for the rows.
For a row configuration \(x=(x_j)_j\) use the pair of labels
\[
                       \sum_j x_j,\qquad \sum_j\alpha_j x_j .
\]
Choose the most probable joint label inside the preliminary event.
There are at most \(2^{r+b}\) pairs, giving (3).
One changed row violates the first equality of labels.
Two changed rows would have the same nonzero difference by the first equality, and the second would kill this difference by multiplication by a nonzero field element.

The bound (3) is nonsummable, even restricted to the odd sizes.
One may take independent products over sizes so that such events recur infinitely often almost surely.
At the other extreme for \(n\) independent uniform rows of length \(b\), an event with this exclusion has probability at most \(1/(1+n(2^b-1))\).
Indeed the sets of all configurations within one changed row of each of its members are disjoint.
This matches (3) up to a constant factor.

There is a related restriction even when the occupied slots can be changed arbitrarily.
Use a covering by full strings, proposed for the one-row comparison and extended here to two rows.
Take rows that are partial binary assignments on at most \(b\) of \(n\) possible positions, with any additional data allowed.
Use now \(b\to\infty\), \(b=o(\log\log\log n)\).
There is a list of
\[
                  M=\left\lceil 2^b (b+2)\log(2n)\right\rceil
\]
full binary strings of length \(n\) such that each partial assignment extends to one of them.
Indeed for independent uniform full strings each partial assignment is missed with probability at most \(\exp(-M2^{-b})\), and there are at most \((2n)^{b+1}\) partial assignments.
Encode each row by the first index extending it, in \(b'=\lceil\log_2 M\rceil\le r\) bits.
Apply the two labels with \(b'\) in place of \(b\).
Any two members of the resulting event that differ in at most two rows must have the same index on each of them.
Thus they cannot have conflicting bits at even one common occupied position of a changed row, no matter how the other positions were replaced.
This event has mass at least \(c/(n\,2^b b\log n)\) for an absolute \(c>0\), again nonsummable even on odd sizes since \(2^b b=(\log\log n)^{o(1)}\).
The one-row restriction alone follows from just the first label at cost at most \(2M\) in probability.

The second obstruction permits changes of slots that respect all the common bits.
Neither obstruction excludes returns on larger families of rows.
None of these constructions identifies such an event with a failure of a derivative estimate on a nonconstant strict type.

<a id="minimum"></a>
## A necessary number of replaced positions for the weighted rectangle

Even the original twenty-five-letter example with **all** Bernoulli parameters \(7\log n/(64n)\) is outside the [rectangle test](Yin_C_F0817_v1.md#statement).
Indeed for any fixed \(\delta>0\) the gap of its two raw values is of order \(\sqrt{n/\log n}\).
The upper bound \(\eta_n=O(1)\) follows in (1) of the rectangle test from orthogonality to the offset and the variance lower bound.
It also follows from (22) by taking uniform weights and averaging the raw second moments.
Thus the gap eventually exceeds \(2C\eta_n n^{(1-\delta)/2}\).
A conditional offset cannot leave both raw values possible, and all the conditional fluctuations would be zero.
More generally suppose just some of these laws are replaced, retaining the second moment.
With a fixed \(\delta\) in [the weighted version (22)](Yin_C_F0818_v1.md#design) at least \(c' n^{1+\delta}\) pairs in the selected letter must then be replaced.
Indeed on all but \(o(n)\) rows of \(I_*\) the sum of the \(s_{il}\) over \(J_*\) is at least \(c|J_*|\) by taking uniform weights.
The unreplaced positions still give zero, and each summand is bounded by \(C^2 n^{1-\delta}\).
This gives a lower bound specifically for the rectangle argument.
On the original homogeneous arrays the argument supplies no positive power of \(n\) for [the gain in (19)](Yin_C_F0817_v1.md#tables).
The unrestricted almost sure question, including signed letters with only the qualitative conditions, remains open here.

## Current assessment

[Selected decision](#decision-four-switches-reviewed)

## Assessment history

### Decision four-switches-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T20:17 |
| status | open |
| reason | The proposed return estimate uses one fair assignment per matched row of two of the original letters. Its exceptional probability, the exclusion for fewer changes, the two row descriptions and the scope of the comparison with the rectangle hypothesis require independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Ordered returns](#statement) | Unconditional summable exceptional bounds for observations in arbitrary events, almost all prescribed pairs and disjoint alternatives when two-bit returns are absent. |
| argument | [Conditional count](#argument) | Intermediates, directed scores, labels and the almost sure conclusion. |
| argument | [Sharp radius](#sharp) | A two-label restriction eliminating every change of at most three bits on a recurrent event. |
| support | [The actual indicator law](#centers) | A large matching in two original letters, the fixed denominator, the exact output variation and coexistence with a growing kernel. |
| argument | [Whole rows](#obstruction) | Fixed binary strings and partial assignments under changes of two rows, including the scope of the exclusions. |
| support | [Limit of the rectangle test](#minimum) | A necessary number of replaced positions for a fixed positive exponent of the conditional fluctuation bound. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Control of rare events at singular sizes. |
| support | [positive probability comparison](Yin_C_F0777_v1.md#derivative) | Role of event returns in the original comparison. |
| dependency | [the original twenty-five-letter law](Yin_C_F0804_v1.md#statement) | Homogeneous signed Bernoulli example. |
| dependency | [longer example with the common real parameter](Yin_C_F0804_v1.md#one-rank) | Choices of denominator and marked coefficients for the switches. |
| dependency | [simultaneous kernel event (20)](Yin_C_F0804_v1.md#parity) | Isolation and actual kernel lower bound for the first eight letters. |
| dependency | [rectangle test](Yin_C_F0817_v1.md#statement) | Conditional fluctuation representation and bounds being tested. |
| support | [the weighted version (22)](Yin_C_F0818_v1.md#design) | Weighted version of the variance assumptions. |
| dependency | [the gain in (19)](Yin_C_F0817_v1.md#tables) | Counting surplus available at a fixed power. |

### Decision four-switches-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T20:33 |
| status | proved |
| reason | The independent review verifies the unconditional count, the sharp obstruction for one bit in each row, and the precise effect on the original letters. I verified the standard coding identifications separately in AF26. No inference about derivatives or almost sure spectral convergence is needed for these conclusions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Ordered returns](#statement) | Unconditional summable exceptional bounds for observations in arbitrary events, almost all prescribed pairs and disjoint alternatives when two-bit returns are absent. |
| argument | [Conditional count](#argument) | Intermediates, directed scores, labels and the almost sure conclusion. |
| argument | [Sharp radius](#sharp) | A two-label restriction eliminating every change of at most three bits on a recurrent event. |
| support | [The actual indicator law](#centers) | A large matching in two original letters, the fixed denominator, the exact output variation and coexistence with a growing kernel. |
| argument | [Whole rows](#obstruction) | Fixed binary strings and partial assignments under changes of two rows, including the scope of the exclusions. |
| support | [Limit of the rectangle test](#minimum) | A necessary number of replaced positions for a fixed positive exponent of the conditional fluctuation bound. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Control of rare events at singular sizes. |
| support | [positive probability comparison](Yin_C_F0777_v1.md#derivative) | Role of event returns in the original comparison. |
| dependency | [the original twenty-five-letter law](Yin_C_F0804_v1.md#statement) | Homogeneous signed Bernoulli example. |
| dependency | [longer example with the common real parameter](Yin_C_F0804_v1.md#one-rank) | Choices of denominator and marked coefficients for the switches. |
| dependency | [simultaneous kernel event (20)](Yin_C_F0804_v1.md#parity) | Isolation and actual kernel lower bound for the first eight letters. |
| dependency | [rectangle test](Yin_C_F0817_v1.md#statement) | Conditional fluctuation representation and bounds being tested. |
| support | [the weighted version (22)](Yin_C_F0818_v1.md#design) | Weighted version of the variance assumptions. |
| support | [AF26 on Hamming checks and packing](../audits/literature/AF26/readme.md#yin-returns) | Secondary attribution checked after review for the parity extension and radius-one counting bound proved locally. |
| dependency | [the gain in (19)](Yin_C_F0817_v1.md#tables) | Counting surplus available at a fixed power. |
| review | [Independent review](../audits/reviews/Yin_R_F0823_v1.md#finding) | Independent review of prescribed returns, the four-change obstruction, the original switches and the cost of a fluctuation rectangle. |
